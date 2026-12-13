<h1>Aplikasi Integral pada Luas, Volume, dan Panjang Kurva: Potongan, Benda Putar, Busur, dan Permukaan</h1>

<p><strong>Catatan:</strong> Batas: buku ini menerapkan integral tentu pada geometri datar dan benda putar, yaitu luas daerah, volume benda putar, panjang busur, dan luas permukaan. Kerja, massa, pusat massa, dan nilai rata-rata menjadi milik Buku 14, ukuran bangun ruang beserta penampangnya menjadi milik Buku 15, integral lipat menjadi milik Buku 19, integral tak wajar menjadi milik Buku 12, dan teknik integrasi yang dipakai menjadi milik Buku 11. Rumus-rumus di sini dipakai sebagai alat, bukan diturunkan dari awal.</p>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku “Aplikasi Integral pada Luas, Volume, dan Panjang Kurva” menguraikan 21 bab berikut: Bab 1 Luas Daerah antara Dua Kurva; Bab 2 Volume Benda Putar dengan Metode Cakram; Bab 3 Volume Benda Putar dengan Metode Cincin; Bab 4 Volume Benda Putar dengan Metode Selimut Silinder; Bab 5 Volume dengan Penampang Melintang; Bab 6 Pemilihan Metode Volume dan Peta Keputusan; Bab 7 Panjang Busur Kurva Kartesius; Bab 8 Panjang Busur Kurva Parametrik dan Polar; Bab 9 Luas Permukaan Benda Putar; Bab 10 Luas Daerah pada Kurva Parametrik dan Polar; Bab 11 Aplikasi Luas pada Denah dan Penampang Nyata; Bab 12 Aplikasi Volume pada Tangki dan Galian; Bab 13 Verifikasi Hasil: Uji Dimensi dan Uji Skala; Bab 14 Pendahuluan Integrasi Numerik untuk Luas dan Volume; Bab 15 Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah; Bab 16 Kesalahan Umum Batas Integral dan Arah Rotasi; Bab 17 Latihan Memilih Cakram, Cincin, Selimut, atau Penampang; Bab 18 Aplikasi Terpadu dalam Satu Masalah Perancangan; Bab 19 Tinjauan Terpadu Luas, Volume, dan Panjang; Bab 20 Studi Kasus: Proyek Perancangan Benda Putar; Bab 21 Latihan Terpadu Bangun Gabungan. Kedua puluh satu bab itu seluruhnya menjadi cakupan buku ini. Buku lain dalam rumpun 02. Kalkulus Integral — Buku 09 Integral Tak Tentu dan Antiturunan, Buku 10 Integral Tentu dan Teorema Dasar Kalkulus, Buku 11 Teknik Integrasi, Buku 12 Integral Tak Wajar, Buku 14 Aplikasi Integral pada Kerja, Massa, dan Nilai Rata-Rata — membahas pokoknya masing-masing dan tidak diulang di sini. Buku 06 pada rumpun 01 memuat grafik fungsi yang menjadi prasyarat pembacaan daerah.</p>

<details>
<summary><h2>Bab 1: Luas Daerah antara Dua Kurva</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuka penerapan integral pada geometri dengan daerah yang dibatasi dua kurva. Luasnya dibaca sebagai jumlah potongan tegak, dan selisih tinggi potongan itu menjadi integrannya.</p>

<details>
<summary><h3>A. Gagasan potongan tegak dan selisih tinggi</h3></summary>

<p><strong>Catatan:</strong> Tinggi potongan tegak selalu f(x) − g(x) pada selang tempat kurva atas tidak bertukar posisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan luas antara dua kurva sebagai jumlah potongan tegak, lalu menuliskan integrannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Potongan tegak dengan lebar dx</li>
<li>Selisih tinggi sebagai panjang potongan</li>
<li>Contoh y = x dan y = x² pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah antara dua kurva dipecah menjadi potongan tegak selebar dx. Panjang setiap potongan adalah selisih tinggi kedua kurva pada posisi x, sehingga luasnya menjadi integral selisih itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫ₐᵇ (f(x) − g(x)) dx untuk f(x) ≥ g(x) pada [a, b]. Tentukan kurva atas dan bawah, tulis integran f(x) − g(x), lalu hitung antiturunannya dari a ke b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas daerah antara y = x dan y = x² pada [0, 1] adalah ∫₀¹ (x − x²) dx = [½x² − ⅓x³]₀¹ = 1/6. Latihan: hitung luas antara y = x² dan y = x pada [0, 1] dengan urutan kurva yang benar.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daerah yang kurvanya berpotongan di dalam selang; dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Memakai Buku 10 Bab 1 dan menjadi pola dasar bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan kurva bawah dari kurva atas tanpa memeriksa mana yang lebih tinggi pada selang itu.</p>

</details>

<details>
<summary><h3>B. Menentukan batas melalui titik potong</h3></summary>

<p><strong>Catatan:</strong> Batas pengintegralan diperoleh dari penyelesaian persamaan f(x) = g(x) sebelum menyusun integran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menentukan batas integrasi melalui titik potong kedua kurva, lalu memakai batas itu pada integralnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyelesaian persamaan titik potong</li>
<li>Batas dari titik potong terkecil dan terbesar</li>
<li>Contoh y = x dan y = x²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila batas tidak diberikan, titik potong kedua kurva menjadi batasnya. Titik potong dicari dengan menyamakan kedua persamaan, lalu batasnya diambil dari nilai terkecil dan terbesar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan f(x) = g(x) untuk memperoleh titik potong x = a dan x = b, pastikan f(x) ≥ g(x) di antara keduanya, lalu hitung L = ∫ₐᵇ (f(x) − g(x)) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: y = x dan y = x² berpotongan di x = 0 dan x = 1 sehingga batasnya [0, 1]. Latihan: tentukan batas untuk y = x² dan y = 2x.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas titik potong yang lebih dari dua; bentuk itu memerlukan pemecahan selang.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi keterampilan batas. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas yang diberikan soal sebagai batas titik potong, padahal keduanya berbeda.</p>

</details>

<details>
<summary><h3>C. Kurva yang berganti posisi di dalam selang</h3></summary>

<p><strong>Catatan:</strong> Titik potong di dalam selang memaksa integral dipecah agar selisih tinggi tetap taknegatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memecah selang ketika kedua kurva berganti posisi, lalu menjumlahkan luas setiap bagian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik potong di dalam selang sebagai titik pemecah</li>
<li>Nilai mutlak selisih sebagai jalan ringkas</li>
<li>Contoh y = x dan y = x³ pada [−1, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila kedua kurva berganti posisi di dalam selang, integral tunggal selisihnya dapat menghasilkan selisih luas, bukan jumlah luas. Selang harus dipecah di titik potongnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫ₐᶜ (f(x) − g(x)) dx + ∫ᶜᵇ (g(x) − f(x)) dx saat f(x) = g(x) di c ∈ (a, b). Cari semua titik potong internal, tentukan kurva atas tiap subselang, lalu jumlahkan integralnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas antara y = x dan y = x³ pada [−1, 1] adalah 1/2. Latihan: hitung luas antara y = x² dan y = x⁴ pada [−1, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemecahan di lebih dari satu titik; polanya sama dan diulang.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk daerah yang kurvanya berpotongan. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.1 Using Definite Integrals to Find Area and Length. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.1 Areas and Volumes.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan selisih tanpa memecah selang, sehingga sebagian luas saling menghapus.</p>

</details>

<details>
<summary><h3>D. Daerah yang dibatasi kurva terhadap sumbu y</h3></summary>

<p><strong>Catatan:</strong> Mengubah arah irisan ke mendatar (dy) menghindari pemecahan daerah saat kurva lebih mudah ditulis sebagai x(y).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun integral terhadap y ketika potongan mendatar lebih sederhana, lalu menghitung luasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Potongan mendatar dengan lebar dy</li>
<li>Selisih absis sebagai panjang potongan</li>
<li>Contoh x = y² dan x = y + 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian daerah lebih mudah dipotong mendatar, sehingga peubah integrasinya y. Panjang potongan menjadi selisih absis kedua kurva pada ketinggian y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫_c^d (f(y) − g(y)) dy dengan f(y) kurva kanan dan g(y) kurva kiri pada [c, d]. Nyatakan x sebagai fungsi y, tentukan batas y, lalu integralkan terhadap y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas daerah antara x = y² dan x = y + 2 adalah 9/2. Latihan: hitung luas antara x = y² dan x = 4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daerah yang memerlukan pemecahan pada kedua arah; bentuk itu jarang dan dipilih yang lebih sederhana.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi pilihan arah. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Menyusun integral terhadap y tanpa membalik persamaan kurvanya menjadi x sebagai fungsi y.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil melalui taksiran geometri</h3></summary>

<p><strong>Catatan:</strong> Taksiran bangun datar pembatas mendeteksi kesalahan tanda atau batas sebelum hasil akhir dilaporkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menaksir luas daerah melalui bentuk geometrinya, lalu membandingkan hasil integral dengan taksiran itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Taksiran melalui persegi pembatas</li>
<li>Taksiran melalui segitiga atau trapesium</li>
<li>Contoh luas 1/6 pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Taksiran geometri memberi batas kasar atas luas daerah. Hasil integral yang jauh di luar batas itu menandakan kekeliruan pada batas atau pada urutan kurvanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan hasil L = ∫ₐᵇ (f(x) − g(x)) dx dengan luas persegi panjang atau segitiga pembatas [a, b] × [0, M]; jika L melampaui luas pembatas, periksa ulang integran atau batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas 1/6 pada [0, 1] masih masuk akal karena daerahnya berada di dalam segitiga pembatas berluas 0,5 (atau persegi satuan berluas 1). Latihan: taksir luas antara y = x² dan y = 4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penaksiran melalui integrasi numerik; dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai D dan menjadi pemeriksaan hasil. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.1. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil yang lebih besar daripada persegi pembatasnya tanpa memeriksa ulang.</p>

</details>

<details>
<summary><h3>F. Kasus batas: daerah yang tidak terbatas</h3></summary>

<p><strong>Catatan:</strong> Luas tak terbatas diuji melalui integral tak wajar lim_{t→∞} ∫ₐᵗ (f(x) − g(x)) dx.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali daerah yang tidak terbatas, lalu menyatakan bahwa luasnya memerlukan integral tak wajar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh daerah di bawah 1/x² pada [1, ∞)</li>
<li>Luas berhingga pada daerah tak terbatas</li>
<li>Arahan ke Buku 12</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian daerah yang dibatasi dua kurva memanjang tanpa batas. Luasnya hanya dapat dinyatakan melalui integral tak wajar, dan nilainya dapat berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = lim_{t→∞} ∫ₐᵗ (f(x) − g(x)) dx. Ganti batas ∞ dengan peubah t, hitung integral tentu pada [a, t], lalu ambil limit t → ∞ untuk menentukan konvergen atau divergen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas di bawah y = 1/x² pada [1, ∞) adalah lim_{t→∞} ∫₁ᵗ x⁻² dx = lim_{t→∞} (1 − 1/t) = 1, sedangkan pada y = 1/x memberi lim_{t→∞} ln t = ∞ (divergen). Latihan: hitung luas di bawah y = 1/x³ pada [1, ∞) (hasil = 1/2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penilaian integral tak wajar; cara itu sudah dibahas pada Buku 12 Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 1 dan menjadi jembatan ke Buku 12. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung luas daerah tak terbatas dengan integral biasa, sehingga hasilnya tidak sah.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Volume Benda Putar dengan Metode Cakram</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar daerah terhadap sumbu sehingga setiap potongannya berupa cakram. Volume dijumlahkan dari cakram tipis, dan jari-jari cakram itu ditentukan oleh jarak kurva ke sumbu putar.</p>

<details>
<summary><h3>A. Gagasan cakram tipis dan jari-jarinya</h3></summary>

<p><strong>Catatan:</strong> Setiap irisan tegak lurus sumbu putar membentuk cakram berjari-jari R(x) sehingga luas penampangnya πR(x)².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan pembentukan cakram dari potongan tegak yang diputar, lalu menuliskan jari-jarinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Potongan tegak yang diputar menjadi cakram</li>
<li>Jari-jari sebagai jarak kurva ke sumbu putar</li>
<li>Contoh y = √x pada [0, 4] diputar terhadap sumbu x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Potongan tegak setinggi kurva yang diputar terhadap sumbu menghasilkan cakram tipis. Jari-jarinya adalah jarak kurva ke sumbu putar, dan tebalnya adalah dx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus unsur volume: dV = πR(x)² dx dengan R(x) = |f(x)| jarak kurva ke sumbu x. Identifikasi sumbu putar, ukur R(x) tegak lurus sumbu, lalu jumlahkan πR(x)² dx sepanjang selang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memutar y = √x pada [0, 4] terhadap sumbu x memberi volume π∫₀⁴ (√x)² dx = π[½x²]₀⁴ = 8π. Latihan: tentukan jari-jari cakram untuk y = x² pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas benda putar dengan lubang; dibahas di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur jari-jari dari titik asal, bukan dari sumbu putarnya.</p>

</details>

<details>
<summary><h3>B. Rumus volume dan penerapannya</h3></summary>

<p><strong>Catatan:</strong> Integrasi cakram mengkuadratkan fungsi jari-jari terlebih dahulu sebelum dikalikan π dan diintegralkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menerapkan rumus volume cakram, lalu menghitungnya untuk beberapa kurva sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>V = π∫y² dx</li>
<li>Penguadratan yang wajib</li>
<li>Contoh y = x pada [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume cakram dijumlahkan dari luas cakram πy² dikali tebal dx. Penguadratan jari-jari wajib, karena yang dijumlahkan adalah luas penampang, bukan tingginya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫ₐᵇ [f(x)]² dx untuk daerah di bawah y = f(x) ≥ 0 pada [a, b] diputar terhadap sumbu x. Kuadratkan f(x), cari antiturunan, lalu kalikan selisihnya dengan π.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memutar y = x pada [0, 2] terhadap sumbu x memberi volume 8π/3. Latihan: hitung volume untuk y = 2x pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemutaran terhadap garis mendatar lain; dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan jari-jari tanpa menguadratkannya, sehingga volumenya terlalu kecil.</p>

</details>

<details>
<summary><h3>C. Pemutaran terhadap sumbu y dan penyesuaian peubah</h3></summary>

<p><strong>Catatan:</strong> Pemutaran terhadap sumbu y memakai cakram mendatar sehingga fungsi dan batas harus dinyatakan dalam y.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun integral volume ketika pemutaran dilakukan terhadap sumbu y, lalu menyesuaikan peubah integrasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penulisan kurva sebagai x fungsi y</li>
<li>Rumus V = π∫x² dy</li>
<li>Contoh x = y² pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemutaran terhadap sumbu y menuntut jari-jari dinyatakan sebagai fungsi y. Integralnya disusun terhadap y, dan batasnya juga dinyatakan dalam y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫_c^d [g(y)]² dy untuk kurva x = g(y) diputar terhadap sumbu y. Ubah persamaan ke bentuk x = g(y), tentukan batas [c, d] pada sumbu y, lalu integralkan π[g(y)]² terhadap y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memutar x = y² pada [0, 1] terhadap sumbu y memberi volume π/5. Latihan: hitung volume untuk x = √y pada [0, 4].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva yang tidak dapat ditulis sebagai x fungsi y; bentuk itu memerlukan pemecahan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk pemutaran terhadap sumbu y. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.2 Using Definite Integrals to Find Volume. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2 Applications to Geometry.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus dx padahal pemutarannya terhadap sumbu y, sehingga peubahnya tidak sesuai.</p>

</details>

<details>
<summary><h3>D. Pemutaran terhadap garis mendatar yang bukan sumbu</h3></summary>

<p><strong>Catatan:</strong> Jika sumbu putar digeser ke garis y = k, jari-jari cakram menjadi jarak |f(x) − k|.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung volume ketika sumbu putarnya garis mendatar lain, lalu menentukan jari-jari yang benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari sebagai selisih terhadap garis putar</li>
<li>Contoh y = √x diputar terhadap y = −1</li>
<li>Pemeriksaan tanda jari-jari</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila sumbu putarnya bukan sumbu x, jari-jarinya menjadi jarak kurva ke garis itu. Jarak tersebut adalah selisih ordinat, dan harus tetap positif sepanjang selang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫ₐᵇ [f(x) − k]² dx untuk pemutaran terhadap garis mendatar y = k. Tentukan posisi kurva terhadap y = k, tulis R(x) = |f(x) − k|, kuadratkan, lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah yang dibatasi y = √x, y = −1, dan x = 4 pada [0, 4] diputar terhadap y = −1 memberi V = π∫₀⁴ (√x + 1)² dx = 68π/3. Latihan: hitung volume daerah antara y = x², y = −2, x = 0, dan x = 1 terhadap y = −2 (hasil = 83π/15).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemutaran terhadap garis yang memotong daerah; dibahas di Bab 4 Subbab F dan Bab 20 Subbab F.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi perluasan jari-jari. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ordinat kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil melalui perbandingan volume bangun</h3></summary>

<p><strong>Catatan:</strong> Volume kerucut dan tabung pembatas menjadi tolok ukur cepat untuk memeriksa kewajaran hasil cakram.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu membandingkan volume hasil integral dengan volume bangun sederhana, lalu memeriksa kewajarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabung pembatas sebagai pembanding</li>
<li>Kerucut sebagai pembanding untuk kurva linear</li>
<li>Contoh y = x pada [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume benda putar dapat diperiksa dengan membandingkannya terhadap tabung atau kerucut pembatas. Hasil yang berada di luar batas itu menandakan kekeliruan pada jari-jari atau batasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan V = π∫ₐᵇ R(x)² dx dengan volume tabung πR_maks²(b − a) atau kerucut ⅓πR_maks²(b − a); pastikan 0 &lt; V ≤ V_tabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume 8π/3 untuk y = x pada [0, 2] adalah sepertiga volume tabung pembatas 8π, sesuai bentuk kerucutnya. Latihan: periksa hasil untuk y = 2x pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerima volume yang lebih besar daripada tabung pembatas tanpa memeriksa ulang jari-jarinya.</p>

</details>

<details>
<summary><h3>F. Kasus batas: daerah yang menyentuh sumbu putar</h3></summary>

<p><strong>Catatan:</strong> Sentuhan kurva pada sumbu putar di titik ujung hanya membuat R = 0 di titik itu tanpa mengubah rumus cakram.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani daerah yang sebagian sisinya berimpit dengan sumbu putar, lalu memastikan cakramnya tidak berlubang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sisi daerah yang berimpit dengan sumbu</li>
<li>Tidak adanya lubang pada cakram</li>
<li>Contoh daerah di antara y = x dan sumbu x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila salah satu sisi daerah berimpit dengan sumbu putar, cakramnya pejal tanpa lubang. Keadaan itu sesuai dengan rumus cakram sederhana, dan tidak memerlukan pengurangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan V = π∫ₐᵇ R(x)² dx meskipun R(a) = 0 atau R(b) = 0, asalkan daerah tidak terbelah dua sisi di dalam (a, b); periksa R(x) ≥ 0 pada seluruh [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah antara y = 1 − x² dan sumbu x pada [0, 1] menyentuh sumbu putar di x = 1 dan menghasilkan cakram pejal bervolume V = π∫₀¹ (1 − x²)² dx = 8π/15. Latihan: hitung volume daerah antara y = x² dan sumbu x pada [0, 2] terhadap sumbu x (hasil = 32π/5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daerah dengan sisi yang hanya menyinggung sumbu di satu titik; bentuk itu tetap pejal.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dan menjadi jembatan ke Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus cakram pada daerah berlubang, sehingga volumenya terlalu besar.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Volume Benda Putar dengan Metode Cincin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani daerah yang tidak menyentuh sumbu putar. Setiap potongan menjadi cincin berlubang, dan volumenya adalah selisih dua cakram.</p>

<details>
<summary><h3>A. Gagasan cincin dan dua jari-jarinya</h3></summary>

<p><strong>Catatan:</strong> Celah antara daerah dan sumbu putar memunculkan jari-jari dalam r dan jari-jari luar R pada setiap irisan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan pembentukan cincin dari daerah berlubang, lalu menuliskan kedua jari-jarinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari luar dan jari-jari dalam</li>
<li>Selisih luas dua cakram</li>
<li>Contoh daerah antara y = 2 dan y = 1 pada [0, 3]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah yang tidak menyentuh sumbu putar menghasilkan cincin berlubang. Volumenya adalah selisih volume cakram luar dan cakram dalam, sehingga jari-jari luar dan dalam harus ditentukan lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus luas cincin: A(x) = π(R(x)² − r(x)²) dengan R(x) jarak terjauh dan r(x) jarak terdekat ke sumbu putar. Tetapkan R &gt; r ≥ 0 pada [a, b], lalu integralkan V = π∫ₐᵇ (R² − r²) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah antara y = 2 dan y = 1 pada [0, 3] diputar terhadap sumbu x memberi R = 2, r = 1, sehingga V = π∫₀³ (2² − 1²) dx = 9π. Latihan: hitung volume jika y = 3 dan y = 1 pada [0, 2] (hasil = 16π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas cincin yang jari-jari dalamnya berubah perpotongan; dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jari-jari luar dan dalam dapat dipertukarkan, sehingga volumenya menjadi negatif.</p>

</details>

<details>
<summary><h3>B. Rumus dan penerapannya</h3></summary>

<p><strong>Catatan:</strong> Metode cincin mengurangkan kuadrat kedua jari-jari (R² − r²), bukan mengkuadratkan selisihnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menerapkan rumus cincin, lalu menghitung volume untuk beberapa daerah sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>V = π∫(R² − r²) dx</li>
<li>Penguadratan masing-masing jari-jari</li>
<li>Contoh daerah antara y = x dan y = x² pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume cincin dijumlahkan dari selisih luas kedua cakram. Setiap jari-jari dikuadratkan sendiri, karena selisih kuadrat tidak sama dengan kuadrat selisih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫ₐᵇ ([f(x)]² − [g(x)]²) dx untuk 0 ≤ g(x) ≤ f(x) diputar terhadap sumbu x. Cari batas [a, b], identifikasi R = f(x) dan r = g(x), hitung R² − r², lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume daerah antara y = x dan y = x² pada [0, 1] terhadap sumbu x adalah π∫₀¹ (x² − x⁴) dx = π(1/3 − 1/5) = 2π/15. Latihan: hitung volume untuk daerah antara y = x dan y = x³ pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemutaran terhadap garis tegak; dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung (R − r)² sebagai pengganti R² − r², sehingga volumenya terlalu kecil.</p>

</details>

<details>
<summary><h3>C. Pemutaran terhadap garis tegak</h3></summary>

<p><strong>Catatan:</strong> Pemutaran terhadap garis tegak x = k menuntut jari-jari mendatar R(y) = |kanan − k| dan r(y) = |kiri − k|.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyesuaikan metode cincin ketika pemutaran terhadap garis tegak, lalu menentukan jari-jari terhadap garis itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari sebagai jarak mendatar ke garis putar</li>
<li>Integral terhadap y</li>
<li>Contoh x = y² diputar terhadap x = −1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemutaran terhadap garis tegak menuntut jari-jari yang diukur mendatar, sehingga integralnya disusun terhadap y. Jarak diukur dari garis putar, bukan dari sumbu y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫_c^d (R(y)² − r(y)²) dy untuk sumbu putar tegak x = k. Nyatakan kedua kurva sebagai x(y), hitung jarak terjauh R(y) dan terdekat r(y) ke x = k, lalu integralkan terhadap y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memutar daerah antara x = y² dan sumbu y (x = 0) pada 0 ≤ y ≤ 1 terhadap x = −1 memberi cincin dengan R = 1 + y² dan r = 1, sehingga V = π∫₀¹ ((1 + y²)² − 1²) dy = π∫₀¹ (2y² + y⁴) dy = 13π/15. Latihan: tentukan kedua jari-jari untuk x = y² terhadap x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas garis putar yang memotong daerah; dibahas di Bab 4 Subbab F dan Bab 20 Subbab F.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk cincin pada garis tegak. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.2 Using Definite Integrals to Find Volume. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2 Applications to Geometry.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur jari-jari dari sumbu y walaupun garis putarnya x = −1.</p>

</details>

<details>
<summary><h3>D. Daerah yang kurvanya berpotongan di dalam selang</h3></summary>

<p><strong>Catatan:</strong> Perpotongan dua kurva di dalam selang menukar peran jari-jari luar R dan jari-jari dalam r.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memecah perhitungan cincin ketika kurvanya berpotongan, lalu memastikan jari-jari luar dan dalam tetap benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pertukaran posisi kurva di titik potong</li>
<li>Pemecahan selang pada titik itu</li>
<li>Contoh y = x² dan y = 2x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik potong di dalam selang menukar posisi kurva, sehingga jari-jari luar dan dalam berganti. Perhitungan harus dipecah pada titik potong itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫ₐᶜ (f² − g²) dx + π∫ᶜᵇ (g² − f²) dx bila f(c) = g(c) di c ∈ (a, b). Cari titik potong c, pisahkan integral pada [a, c] dan [c, b], lalu pastikan R ≥ r di tiap subselang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk daerah antara y = x dan y = x² pada [0, 2] diputar terhadap sumbu x, kurva berpotongan di x = 1 sehingga V = π∫₀¹ (x² − x⁴) dx + π∫₁² (x⁴ − x²) dx = 2π/15 + 58π/15 = 4π. Latihan: periksa apakah y = x² dan y = 2 − x berpotongan di dalam [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemecahan lebih dari satu titik; polanya sama dan diulang.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan Bab 1 Subbab C. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai urutan jari-jari yang sama di seluruh selang walaupun kurvanya bertukar posisi.</p>

</details>

<details>
<summary><h3>E. Perbandingan dengan metode cakram</h3></summary>

<p><strong>Catatan:</strong> Metode cakram adalah kasus khusus metode cincin ketika jarak kurva terdekat ke sumbu putar bernilai r = 0.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memilih antara cakram dan cincin berdasarkan letak daerah, lalu menjelaskan alasan pilihannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cakram untuk daerah yang menyentuh sumbu</li>
<li>Cincin untuk daerah berlubang</li>
<li>Contoh dua daerah yang mirip</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan metode bergantung pada apakah daerahnya menyentuh sumbu putar. Daerah yang menyentuh sumbu cukup memakai cakram, sedangkan daerah berlubang memerlukan cincin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan r(x) = 0 ke V = π∫ₐᵇ (R(x)² − r(x)²) dx sehingga langsung mereduksi menjadi rumus cakram V = π∫ₐᵇ R(x)² dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada [0, 1] terhadap sumbu x, daerah di bawah y = √x memakai cakram V = π∫₀¹ x dx = π/2, sedangkan daerah antara y = √x dan y = x memakai cincin V = π∫₀¹ (x − x²) dx = π/6. Latihan: hitung volume daerah antara y = x² dan y = 1 pada [−1, 1] terhadap sumbu x (cincin, hasil = 8π/5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan melalui metode selimut; perbandingan itu dibahas pada Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai D dan menjadi patokan pemilihan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai cincin pada daerah yang menyentuh sumbu, sehingga pekerjaannya lebih panjang tanpa manfaat.</p>

</details>

<details>
<summary><h3>F. Kasus batas: cincin yang jari-jari dalamnya nol di satu titik</h3></summary>

<p><strong>Catatan:</strong> Jika r(x) = 0 hanya di satu titik ujung atau titik potong, satu integral cincin tetap berlaku tanpa pemecahan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani cincin yang jari-jari dalamnya menyusut menjadi nol di satu titik, lalu menjelaskan akibatnya pada bentuk benda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah yang menyinggung sumbu di satu titik</li>
<li>Bentuk ujung yang meruncing</li>
<li>Contoh daerah antara y = x² dan y = 0 di titik nol</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila jari-jari dalam menyusut menjadi nol di satu titik, cincinnya menjadi cakram pejal di titik itu. Rumus cincin tetap berlaku, dan bentuk ujungnya menjadi meruncing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah r(x) ≥ 0 dan R(x) ≥ r(x) tetap konsisten di seluruh [a, b]; jika r = 0 hanya di titik batas, gunakan langsung V = π∫ₐᵇ (R(x)² − r(x)²) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah antara y = √x dan y = x² pada [0, 1] diputar terhadap sumbu x memiliki r(0) = R(0) = 0 di x = 0, namun volumenya tetap V = π∫₀¹ (x − x⁴) dx = 3π/10. Latihan: hitung volume antara y = 2 − x² dan y = x² pada [0, 1] terhadap sumbu x (hasil = 8π/3).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bentuk yang meruncing pada seluruh selang; bentuk itu menjadi kasus cakram.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 3 dan menjadi peringatan sebelum Bab 4 Subbab F. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan titik tempat jari-jari dalam nol, sehingga bentuk benda yang dilaporkan tidak sesuai.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Volume Benda Putar dengan Metode Selimut Silinder</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar potongan yang sejajar sumbu putar. Setiap potongan menjadi selimut tipis, dan volumenya adalah keliling selimut kali tingginya kali tebalnya.</p>

<details>
<summary><h3>A. Gagasan selimut tipis dan unsur-unsurnya</h3></summary>

<p><strong>Catatan:</strong> Selimut silinder tipis sejajar sumbu putar sehingga peubah integrasinya berlawanan dengan metode cakram.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan pembentukan selimut dari potongan yang sejajar sumbu putar, lalu menuliskan unsur-unsurnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Potongan sejajar sumbu putar</li>
<li>Jari-jari, tinggi, dan tebal selimut</li>
<li>Contoh y = x² pada [0, 1] terhadap sumbu y</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Potongan yang sejajar sumbu putar membentuk selimut tipis. Volumenya adalah keliling selimut dikali tingginya dikali tebalnya, sehingga tiga unsur itu harus ditentukan lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus unsur volume selimut: dV = 2π·r·h dx dengan r jarak ke sumbu putar dan h tinggi irisan sejajar sumbu putar. Identifikasi sumbu putar, ukur r(x) dan h(x), lalu susun integral 2π∫ₐᵇ r(x)h(x) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: persegi panjang 1 ≤ x ≤ 3 dan 0 ≤ y ≤ 2 diputar terhadap sumbu y memberi r(x) = x, h(x) = 2, sehingga V = 2π∫₁³ x·2 dx = 16π. Latihan: hitung volume jika tingginya y = 4 pada [1, 2] (hasil = 12π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas selimut dengan sumbu putar tegak terhadap potongan; bentuk itu justru kasus cakram.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab A dan menjadi pola dasar bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menukar jari-jari dengan tinggi selimut, sehingga volumenya salah secara sistematis.</p>

</details>

<details>
<summary><h3>B. Rumus volume selimut dan penerapannya</h3></summary>

<p><strong>Catatan:</strong> Pemutaran daerah terhadap sumbu y dengan irisan tegak memakai V = 2π∫ₐᵇ x(f(x) − g(x)) dx.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menerapkan rumus volume selimut, lalu menghitungnya untuk beberapa daerah sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>V = 2π∫(jari-jari)(tinggi) dx</li>
<li>Tidak ada penguadratan pada selimut</li>
<li>Contoh y = x² pada [0, 1] terhadap sumbu y</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume selimut dijumlahkan dari keliling 2πr dikali tinggi dan tebal. Tidak ada penguadratan, karena yang dijumlahkan adalah luas permukaan selimut, bukan luas penampang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = 2π∫ₐᵇ x(f(x) − g(x)) dx untuk 0 ≤ a &lt; b dan f(x) ≥ g(x) diputar terhadap sumbu y. Tentukan jari-jari x dan tinggi f(x) − g(x), kalikan, lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume y = x² pada [0, 1] terhadap sumbu y dengan selimut silinder adalah 2π∫₀¹ x·x² dx = 2π[¼x⁴]₀¹ = π/2. Latihan: hitung volume y = x² pada [0, 2] terhadap sumbu y.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas selimut yang tingginya berubah tanda; bentuk itu memerlukan pemeriksaan daerah.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Menguadratkan jari-jari selimut seperti pada cakram atau melupakan faktor 2π di depan integral.</p>

</details>

<details>
<summary><h3>C. Pemutaran terhadap garis tegak yang bukan sumbu y</h3></summary>

<p><strong>Catatan:</strong> Untuk garis putar x = k di luar daerah, jari-jari selimut ditulis r(x) = |x − k| agar tetap taknegatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung volume selimut ketika sumbu putarnya garis tegak lain, lalu menentukan jari-jari terhadap garis itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari sebagai jarak mendatar ke garis putar</li>
<li>Contoh y = x² pada [0, 1] terhadap x = 2</li>
<li>Pemeriksaan tanda jari-jari</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila garis putarnya bukan sumbu y, jari-jarinya menjadi jarak mendatar kurva ke garis itu. Jarak tersebut harus tetap positif sepanjang selang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = 2π∫ₐᵇ |x − k|(f(x) − g(x)) dx untuk pemutaran terhadap garis tegak x = k (dengan k ≤ a atau k ≥ b). Gunakan r(x) = x − k jika daerah di kanan x = k, atau k − x jika di kiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume y = x² pada [0, 1] terhadap x = 2 adalah 5π/6. Latihan: hitung volume y = x pada [0, 1] terhadap x = 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas garis putar yang memotong daerah; dibahas di Subbab F dan Bab 20 Subbab F.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk selimut pada garis putar x = k. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.3 Volumes by Cylindrical Shells. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.3 Volumes of Revolution: Cylindrical Shells.</p>
<h4>Kesalahan umum</h4>
<p>Memakai absis kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.</p>

</details>

<details>
<summary><h3>D. Memilih antara selimut dan cincin</h3></summary>

<p><strong>Catatan:</strong> Selimut unggul bila irisan sejajar sumbu putar membuat fungsi dan batas tidak perlu dibalik ke x(y).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memilih metode yang lebih sederhana untuk sebuah daerah, lalu menjelaskan alasan pilihannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selimut memerlukan satu integral, cincin memerlukan penguraian fungsi</li>
<li>Contoh y = x² dan y = 2 − x</li>
<li>Perbandingan panjang pekerjaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan metode ditentukan oleh kemudahan penulisan, bukan oleh kebiasaan. Selimut sering lebih singkat ketika fungsi mudah diselesaikan terhadap peubah yang dipakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan banyaknya pecahan integral dan kerumitan invers fungsi antara V_cincin = π∫_c^d (R(y)² − r(y)²) dy dan V_selimut = 2π∫ₐᵇ r(x)h(x) dx, lalu pilih yang satu integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah di bawah y = 2x − x² pada [0, 2] diputar terhadap sumbu y lebih mudah memakai selimut: V = 2π∫₀² x(2x − x²) dx = 2π[2x³/3 − x⁴/4]₀² = 8π/3. Latihan: hitung volume y = x − x² pada [0, 1] terhadap sumbu y (hasil = π/6).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan melalui gambar; gambar dipakai sebagai alat bantu, bukan patokan tunggal.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai C dan Bab 3 Subbab E. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.3. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih metode hanya karena lebih dikenal, sehingga pekerjaan menjadi jauh lebih panjang.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil melalui tabung pembatas</h3></summary>

<p><strong>Catatan:</strong> Tabung pembatas berjari-jari luar R_maks dan tinggi H_maks memberi batas atas cepat bagi volume selimut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa volume selimut melalui tabung pembatas, lalu menyimpulkan kewajaran hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabung dengan jari-jari terbesar dan tinggi terbesar</li>
<li>Batas atas volume</li>
<li>Contoh y = x² pada [0, 1] terhadap sumbu y</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume selimut selalu lebih kecil daripada tabung pembatas yang memakai jari-jari dan tinggi terbesar. Batas itu menangkap kekeliruan besar pada unsur selimutnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan V = 2π∫ₐᵇ r(x)h(x) dx dengan V_tabung = π(b² − a²)H_maks; pastikan hasil berada dalam 0 &lt; V ≤ V_tabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: hasil π/2 untuk y = x² pada [0, 1] masih di bawah tabung pembatas berjari-jari 1 dan tinggi 1 yang volumenya π. Latihan: periksa hasil untuk y = x² pada [0, 2].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menerima volume yang melebihi tabung pembatasnya tanpa memeriksa ulang unsur selimutnya.</p>

</details>

<details>
<summary><h3>F. Kasus batas: daerah yang seluruhnya berada di satu sisi garis putar</h3></summary>

<p><strong>Catatan:</strong> Garis putar harus tidak memotong bagian dalam daerah agar tidak terjadi perhitungan ganda pada volume selimut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memastikan daerah berada di satu sisi garis putar, lalu menangani daerah yang melintasinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Syarat jarak positif pada selimut</li>
<li>Contoh daerah yang melintasi garis putar</li>
<li>Pemecahan atau penggantian metode</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus selimut menuntut jarak yang positif, sehingga daerahnya harus berada di satu sisi garis putar. Daerah yang melintasi garis putar harus dipecah atau dihitung dengan metode lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan seluruh selang [a, b] memenuhi x ≥ k atau x ≤ k; jika garis x = k memotong [a, b], geser atau gunakan bagian tak saling tindih agar dV = 2π|x − k|h dx sah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah 0 ≤ y ≤ 1 pada [−1, 1] diputar terhadap x = 0 bukan V = 2π∫₋₁¹ |x|·1 dx = 2π (terhitung dua kali), melainkan cukup memakai [0, 1]: V = π·1²·1 = π. Latihan: tentukan volume [−2, 2] × [0, 1] diputar terhadap x = 0 (hasil = 4π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemecahan menjadi dua selimut berlawanan arah; bentuk itu jarang dan di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 dan menjadi pengingat bagi Bab 20 Subbab F. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus selimut pada daerah yang melintasi garis putar, sehingga sebagian volumenya terhitung dua kali.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Volume dengan Penampang Melintang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperumum metode volume. Yang dijumlahkan bukan lagi cakram atau cincin, melainkan luas penampang yang bentuknya diberikan, dan alasnya cukup berupa daerah datar sembarang.</p>

<details>
<summary><h3>A. Gagasan penampang melintang</h3></summary>

<p><strong>Catatan:</strong> Volume benda non-putar diperoleh dengan mengintegralkan fungsi luas penampang melintang A(x) sepanjang sumbu acuan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan volume sebagai jumlah luas penampang, lalu menyusun integralnya dari luas itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penampang tegak lurus sumbu tertentu</li>
<li>Luas penampang sebagai fungsi posisi</li>
<li>Contoh penampang persegi pada alas segitiga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Benda dengan penampang melintang dapat dihitung volumenya dengan menjumlahkan luas penampang sepanjang sumbu. Bentuk penampangnya bebas, asalkan luasnya dapat dinyatakan sebagai fungsi posisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = ∫ₐᵇ A(x) dx dengan A(x) luas penampang tegak lurus sumbu x di posisi x. Tentukan sisi alas w(x) pada bidang xy, nyatakan A(x) dalam w(x), lalu integralkan dari a ke b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas segitiga 0 ≤ x ≤ 1, 0 ≤ y ≤ 1 − x dengan penampang persegi bersisi s = 1 − x memiliki A(x) = (1 − x)², sehingga V = ∫₀¹ (1 − x)² dx = 1/3. Latihan: hitung volume alas segitiga 0 ≤ x ≤ 3, 0 ≤ y ≤ 3 − x berpenampang persegi (hasil = 9).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas benda dengan penampang yang berubah arah; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab A dan menjadi gagasan pokok bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan panjang sisi penampang, bukan luasnya, sehingga hasilnya bukan volume.</p>

</details>

<details>
<summary><h3>B. Penampang persegi dan persegi panjang</h3></summary>

<p><strong>Catatan:</strong> Penampang persegi bersisi w(x) = f(x) − g(x) menghasilkan integran A(x) = w(x)² sepanjang selang alas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun luas penampang persegi dari panjang sisi alas, lalu menghitung volumenya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sisi persegi sebagai panjang potongan alas</li>
<li>Luas penampang = s²</li>
<li>Contoh alas daerah antara y = x dan y = x²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang persegi memiliki luas sisi kuadrat, dan sisinya ditentukan oleh panjang potongan alas. Karena itu volumenya memuat kuadrat panjang potongan, bukan panjangnya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = ∫ₐᵇ [w(x)]² dx untuk persegi dan V = ∫ₐᵇ k[w(x)]² dx untuk persegi panjang bertinggi kw(x). Hitung lebar alas w(x) = f(x) − g(x), kuadratkan, lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas antara y = x dan y = x² dengan penampang persegi tegak lurus sumbu x memberi volume 1/30 satuan kubik. Latihan: hitung volume bila penampangnya persegi panjang dengan tinggi dua kali lebarnya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penampang yang bentuknya berubah sepanjang sumbu; bentuk itu jarang dan di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi penerapan pertama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan panjang sisi tanpa menguadratkannya, sehingga hasilnya bukan volume.</p>

</details>

<details>
<summary><h3>C. Penampang segitiga dan setengah lingkaran</h3></summary>

<p><strong>Catatan:</strong> Penampang segitiga sama sisi dan setengah lingkaran hanya mengubah konstanta pengali di depan w(x)².</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun luas penampang segitiga sama sisi dan setengah lingkaran, lalu menghitung volumenya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas segitiga sama sisi dari sisinya</li>
<li>Luas setengah lingkaran dari diameternya</li>
<li>Contoh alas yang sama dengan bentuk berbeda</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk penampang menentukan rumus luasnya. Segitiga sama sisi memakai faktor akar tiga, sedangkan setengah lingkaran memakai seperdelapan π kali kuadrat sisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: segitiga sama sisi A(x) = (√3/4)w(x)² dan setengah lingkaran berdiameter w(x) adalah A(x) = (π/8)w(x)². Substitusikan w(x) = f(x) − g(x), lalu hitung V = ∫ₐᵇ A(x) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada alas [0, 1] dengan w(x) = 1 − x, penampang segitiga sama sisi memberi V = (√3/4)∫₀¹ (1 − x)² dx = √3/12 ≈ 0,1443. Latihan: hitung volume pada alas yang sama untuk penampang setengah lingkaran berdiameter w(x) (hasil = π/24).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penampang yang tidak seragam sepanjang sumbu; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk penampang segitiga dan setengah lingkaran. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.2 Using Definite Integrals to Find Volume. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2 Applications to Geometry.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus luas segitiga sembarang, sehingga faktor akar tiganya hilang.</p>

</details>

<details>
<summary><h3>D. Penampang tegak lurus sumbu y</h3></summary>

<p><strong>Catatan:</strong> Jika sisi penampang sejajar sumbu x, panjang alasnya w(y) = kanan − kiri dan integrasinya memakai dy.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun integral volume ketika penampangnya tegak lurus sumbu y, lalu menyesuaikan peubahnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang potongan mendatar sebagai sisi penampang</li>
<li>Integral terhadap y</li>
<li>Contoh alas x = y² dan x = y + 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang yang tegak lurus sumbu y memiliki sisi berupa potongan mendatar alas. Integralnya disusun terhadap y, dan batasnya diambil dari rentang y alas itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = ∫_c^d A(y) dy dengan w(y) = f(y) − g(y). Nyatakan batas alas dalam y, hitung A(y) dari w(y), lalu integralkan dari c ke d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas dibatasi x = y² dan x = 1 pada [0, 1] dengan penampang persegi tegak lurus sumbu y memberi w(y) = 1 − y², sehingga V = ∫₀¹ (1 − y²)² dy = 8/15. Latihan: hitung volume jika [0, 1] diganti [−1, 1] (hasil = 16/15).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penampang yang miring terhadap sumbu; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan Bab 1 Subbab D. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan terhadap x padahal penampangnya tegak lurus sumbu y.</p>

</details>

<details>
<summary><h3>E. Membaca alas dari gambar dan dari pertidaksamaan</h3></summary>

<p><strong>Catatan:</strong> Mengubah pertidaksamaan batas alas ke bentuk x_kiri(y) ≤ x ≤ x_kanan(y) atau y_bawah(x) ≤ y ≤ y_atas(x) menentukan panjang sisi penampang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu membaca alas benda dari gambar maupun pertidaksamaan, lalu memastikan batas dan panjang potongannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembacaan batas dari gambar</li>
<li>Pembacaan batas dari pertidaksamaan</li>
<li>Contoh alas berbentuk daerah di antara dua kurva</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alas benda dapat dinyatakan melalui gambar atau pertidaksamaan. Keduanya harus memberi batas dan panjang potongan yang sama sebelum integralnya disusun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi variabel irisan dari gambar atau pertidaksamaan, hitung lebar alas w = batas_atas − batas_bawah, susun A(w), lalu integralkan V = ∫ A dw_var.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas 0 ≤ x ≤ 2 dan x²/2 ≤ y ≤ x memiliki lebar w(x) = x − x²/2; dengan penampang persegi, V = ∫₀² (x − x²/2)² dx = 4/15. Latihan: hitung volume alas 0 ≤ y ≤ 2 dan y²/2 ≤ x ≤ y berpenampang persegi tegak lurus sumbu y (hasil = 4/15).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas alas dengan batas yang berubah bentuk; bentuk itu dipecah lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai D dan menjadi keterampilan pembacaan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Membaca batas dari gambar tanpa mencocokkannya dengan pertidaksamaan, sehingga panjang potongannya salah.</p>

</details>

<details>
<summary><h3>F. Kasus batas: penampang yang luasnya nol di satu ujung</h3></summary>

<p><strong>Catatan:</strong> Luas penampang yang menyentuh nol di satu ujung tetap valid karena A(x) kontinu di batas integrasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani benda yang penampangnya menyusut menjadi nol di satu ujung, lalu menjelaskan bentuknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ujung yang meruncing</li>
<li>Luas penampang nol tanpa mengubah rumus</li>
<li>Contoh alas berbentuk segitiga</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Benda dengan penampang yang menyusut menjadi nol memiliki ujung meruncing. Rumus volume tetap berlaku, dan titik nol itu tidak menuntut penanganan khusus karena luasnya berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa w(x) ≥ 0 pada [a, b] meski w(a) = 0 atau w(b) = 0, lalu hitung langsung V = ∫ₐᵇ A(w(x)) dx tanpa memotong selang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas segitiga 0 ≤ x ≤ 2, 0 ≤ y ≤ 2 − x memiliki w(2) = 0, dan penampang persegi memberi V = ∫₀² (2 − x)² dx = 8/3. Latihan: hitung volume untuk alas 0 ≤ x ≤ 4, 0 ≤ y ≤ 4 − x berpenampang setengah lingkaran (hasil = 8π/3).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penampang yang luasnya nol di seluruh selang; bentuk itu berarti bendanya tidak ada.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 dan menjadi jembatan ke Bab 6. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap luas penampang nol di satu ujung membuat volumenya tak wajar, sehingga rumusnya ditinggalkan.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Pemilihan Metode Volume dan Peta Keputusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun keempat metode volume menjadi satu peta keputusan. Metode dipilih dari letak daerah terhadap sumbu putar dan dari kemudahan penulisan fungsinya.</p>

<details>
<summary><h3>A. Dua pertanyaan penentu pilihan</h3></summary>

<p><strong>Catatan:</strong> Arah irisan (dx atau dy) dan kesejajaran irisan terhadap sumbu putar langsung menentukan jenis metode volume.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menetapkan dua pertanyaan penentu pilihan metode, lalu memakainya pada satu contoh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Apakah daerah menyentuh sumbu putar</li>
<li>Apakah fungsi mudah ditulis terhadap peubah integrasi</li>
<li>Contoh daerah y = x², y = 0, x = 2</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan metode hanya bergantung pada dua pertanyaan: apakah daerah menyentuh sumbu putar, dan apakah fungsinya mudah ditulis terhadap peubah integrasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan dua hal: (1) peubah irisan termudah (dx vs dy), (2) hubungan irisan dengan sumbu putar: tegak lurus ⇒ cakram/cincin (π∫(R² − r²)), sejajar ⇒ selimut (2π∫rh).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah y = x², y = 0, x = 2 diputar terhadap sumbu y dengan irisan tegak dx sejajar sumbu y langsung memilih selimut: V = 2π∫₀² x·x² dx = 8π. Latihan: tentukan metode dan volume daerah yang sama diputar terhadap sumbu x (cakram, hasil = 32π/5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan melalui gambar berskala; gambar hanya alat bantu.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 sampai Bab 5 dan menjadi dasar bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih metode berdasarkan kebiasaan, bukan berdasarkan dua pertanyaan penentu itu.</p>

</details>

<details>
<summary><h3>B. Peta keputusan cakram, cincin, dan selimut</h3></summary>

<p><strong>Catatan:</strong> Peta keputusan menghubungkan ada-tidaknya celah ke sumbu putar serta arah irisan ke tiga rumus benda putar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memakai peta keputusan untuk memilih antara cakram, cincin, dan selimut, lalu menuliskan alasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cakram: daerah menyentuh sumbu putar dan potongan tegak lurus</li>
<li>Cincin: daerah berlubang dengan potongan tegak lurus</li>
<li>Selimut: potongan sejajar sumbu putar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Peta keputusan memetakan letak daerah dan arah potongan ke metode yang dipakai. Arah potongan menentukan apakah metode cakram-cincin atau selimut yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika irisan tegak lurus sumbu dan menempel sumbu ⇒ cakram V = π∫R²; jika ada celah ⇒ cincin V = π∫(R² − r²); jika irisan sejajar sumbu ⇒ selimut V = 2π∫rh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah 0 ≤ y ≤ 1 − x² pada [0, 1] diputar terhadap x = 2 (irisan dx sejajar sumbu x = 2) memakai selimut: V = 2π∫₀¹ (2 − x)(1 − x²) dx = 13π/6. Latihan: hitung volume jika diputar terhadap y = 0 (cakram, hasil = 8π/15).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode penampang melintang di dalam peta; metode itu dipakai bila bentuk penampangnya diberikan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Bab 3 Subbab E serta Bab 4 Subbab D. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih selimut pada potongan yang tegak lurus sumbu putar, sehingga unsur selimutnya tidak sesuai.</p>

</details>

<details>
<summary><h3>C. Peta keputusan untuk penampang melintang</h3></summary>

<p><strong>Catatan:</strong> Benda yang tidak dibentuk oleh rotasi terhadap sumbu selalu diarahkan ke metode penampang melintang A(x) atau A(y).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menempatkan metode penampang melintang pada peta, lalu memakainya ketika bentuk penampang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penampang diberikan bentuknya</li>
<li>Alas bebas, bukan daerah antara dua kurva</li>
<li>Contoh alas segitiga dengan penampang persegi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode penampang melintang dipakai ketika bentuk penampangnya diberikan, bukan ketika daerahnya diputar. Alasnya boleh berupa daerah apa pun yang batasnya jelas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = ∫ₐᵇ A(x) dx (atau ∫_c^d A(y) dy) saat bentuk irisan bukan lingkaran atau cincin; susun A dari lebar alas w = f − g.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas 0 ≤ x ≤ 2, 0 ≤ y ≤ √x dengan penampang persegi tegak lurus sumbu x memberi A(x) = (√x)² = x, sehingga V = ∫₀² x dx = 2. Latihan: hitung volume jika penampangnya segitiga sama sisi (hasil = √3/2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas benda yang penampangnya diberikan hanya melalui gambar tanpa ukuran; bentuk itu memerlukan pembacaan tambahan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan Bab 5 Subbab A untuk pemetaan penampang melintang. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.2 Using Definite Integrals to Find Volume. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2 Applications to Geometry.</p>
<h4>Kesalahan umum</h4>
<p>Memakai metode benda putar pada alas yang bentuk penampangnya diberikan, sehingga modelnya tidak sesuai.</p>

</details>

<details>
<summary><h3>D. Perbandingan panjang pekerjaan dua metode</h3></summary>

<p><strong>Catatan:</strong> Membandingkan jumlah suku dan kebutuhan invers fungsi membantu memilih metode dengan aljabar terpendek.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu membandingkan panjang pekerjaan dua metode pada satu daerah, lalu memilih yang lebih efisien.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh daerah antara y = x², y = 2 − x, dan sumbu y pada [0, 1]</li>
<li>Selimut dengan satu integral</li>
<li>Cincin dengan penguraian fungsi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian daerah dapat dihitung dengan dua metode, tetapi salah satunya jauh lebih panjang. Perbandingan dilakukan sebelum memulai, bukan setelah pekerjaan selesai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis kedua integral kandidat: V_cincin = π∫ (R² − r²) dan V_selimut = 2π∫ rh; pilih yang menghindari fungsi akar atau pemecahan subselang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah antara y = x², y = 2 − x, dan sumbu y di kuadran I (x ∈ [0, 1]) tidak melintasi sumbu putar x = 0 sehingga selimut memberi V = 2π∫₀¹ x(2 − x − x²) dx = 5π/6 dalam satu integral, sedangkan cincin perlu dipecah di y = 1. Latihan: hitung volume daerah antara y = √x dan y = x² pada [0, 1] terhadap sumbu y (hasil = 3π/10).</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengukur panjang pekerjaan secara kuantitatif; yang dibandingkan adalah jumlah langkah.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi latihan pemilihan. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Memulai dengan metode yang lebih panjang tanpa membandingkan, sehingga pekerjaan berlipat.</p>

</details>

<details>
<summary><h3>E. Kasus batas: dua metode yang sama panjangnya</h3></summary>

<p><strong>Catatan:</strong> Ketika cakram/cincin dan selimut sama-sama berbentuk satu integral sederhana, keduanya memberi angka identik sebagai cek silang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani keadaan ketika dua metode sama panjangnya, lalu memilih berdasarkan risiko keliru.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh daerah simetris</li>
<li>Risiko keliru pada masing-masing metode</li>
<li>Pilihan berdasarkan pemeriksaan yang tersedia</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika dua metode sama panjang, pilihan dijatuhkan pada metode dengan risiko keliru lebih kecil. Pemeriksaan yang tersedia, misalnya uji dimensi, ikut menentukan pilihan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung volume dengan V₁ = π∫ₐᵇ R² dx dan cek silang dengan V₂ = 2π∫_c^d yh dy; pastikan V₁ = V₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah y = x pada [0, 2] diputar terhadap sumbu x memberi V_cakram = π∫₀² x² dx = 8π/3 dan V_selimut = 2π∫₀² y(2 − y) dy = 8π/3. Latihan: uji kedua metode untuk daerah yang dibatasi y = 2x, y = 2, dan sumbu y pada [0, 1] diputar terhadap sumbu y (keduanya = 2π/3).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan melalui perangkat lunak; pilihan tetap dibuat oleh perancang soal.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 6 dan menjadi jembatan ke Bab 7. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih metode yang lebih rawan keliru hanya karena tampak lebih singkat pada awalnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Panjang Busur Kurva Kartesius</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan gagasan potongan dari luas ke panjang. Potongan kecil kurva lurus didekati oleh segitiga kecil, dan unsur panjangnya itu dijumlahkan sepanjang kurva.</p>

<details>
<summary><h3>A. Unsur panjang ds dan segitiga kecil</h3></summary>

<p><strong>Catatan:</strong> Unsur panjang busur ds = √(dx² + dy²) berasal dari teorema Pythagoras pada segitiga siku-siku kecil.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menurunkan unsur panjang busur dari segitiga kecil, lalu menuliskannya dalam bentuk diferensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Potongan dx dan dy pada kurva</li>
<li>Hubungan ds² = dx² + dy²</li>
<li>Contoh y = x pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Potongan kecil kurva mendekati garis lurus, sehingga unsurnya membentuk segitiga siku-siku dengan sisi dx dan dy. Unsur panjang busur adalah sisi miring segitiga itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: ds = √(1 + [f′(x)]²) dx. Turunkan f(x), kuadratkan f′(x), tambahkan 1, lalu tarik akar untuk membentuk integran panjang busur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada y = x berlaku ds = √2 dx sehingga panjang pada [0, 1] adalah √2. Latihan: susun ds untuk y = 2x.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian melalui jumlahan Riemann; gagasannya dipakai sebagai pendekatan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Buku 10 Bab 1 dan menjadi dasar bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan dx saja tanpa unsur dy, sehingga panjangnya selalu sama dengan lebar selang.</p>

</details>

<details>
<summary><h3>B. Rumus panjang busur dan penerapannya</h3></summary>

<p><strong>Catatan:</strong> Rumus panjang busur Kartesius L = ∫ₐᵇ √(1 + [f′(x)]²) dx mensyaratkan f′ kontinu pada [a, b].</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menerapkan rumus panjang busur pada kurva kartesius, lalu menghitung panjangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>L = ∫√(1 + (y′)²) dx</li>
<li>Penurunan y terhadap x sebagai langkah pertama</li>
<li>Contoh y = x^{3/2} pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang busur dihitung dari integral akar satu ditambah kuadrat turunan. Turunan itu harus dicari lebih dahulu, dan hasilnya sering menuntut penyederhanaan sebelum diintegralkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫ₐᵇ √(1 + [f′(x)]²) dx. Hitung f′(x), sederhanakan bentuk 1 + [f′(x)]², lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang y = x^{3/2} pada [0, 1] adalah ∫₀¹ √(1 + (9/4)x) dx = (1/27)(13√13 − 8) ≈ 1,4397. Latihan: hitung panjang y = x² pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bentuk yang menuntut substitusi trigonometri; teknik itu sudah dibahas pada Buku 11.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan akar pada rumus, sehingga panjangnya dihitung dari integral turunan saja.</p>

</details>

<details>
<summary><h3>C. Integran yang memerlukan penyederhanaan</h3></summary>

<p><strong>Catatan:</strong> Bentuk 1 + [f′(x)]² sering kali dapat difaktorkan menjadi kuadrat sempurna agar akar kuadratnya hilang.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyederhanakan integran panjang busur sebelum mengintegralkan, lalu memilih teknik yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk akar yang menjadi kuadrat sempurna</li>
<li>Penyederhanaan sebelum integrasi</li>
<li>Contoh kurva yang integran akarnya sederhana</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Integran panjang busur sering tampak rumit tetapi menyederhana menjadi bentuk kuadrat sempurna. Penyederhanaan lebih dahulu mengubahnya menjadi bentuk dasar yang mudah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis f′(x), jabarkan 1 + [f′(x)]², ubah menjadi bentuk kuadrat sempurna (A + B)², lalu ambil akarnya menjadi |A + B| sebelum diintegralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk y = x³/6 + 1/(2x) pada [1, 2], y′ = x²/2 − 1/(2x²) sehingga 1 + (y′)² = (x²/2 + 1/(2x²))² dan L = ∫₁² (x²/2 + 1/(2x²)) dx = 17/12. Latihan: hitung panjang y = x⁴/8 + 1/(4x²) pada [1, 2] (hasil = 33/16).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyederhanaan melalui substitusi; substitusi dipakai setelah penyederhanaan gagal.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi keterampilan aljabar. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.1. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan akar tanpa menyederhanakan isinya, sehingga bentuknya menjadi lebih rumit.</p>

</details>

<details>
<summary><h3>D. Panjang busur yang ditulis terhadap y</h3></summary>

<p><strong>Catatan:</strong> Membalik fungsi menjadi x = g(y) menghindarkan turunan tak terhingga di titik bergradien vertikal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun panjang busur terhadap y, lalu memilih peubah yang lebih sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>L = ∫√(1 + (x′)²) dy</li>
<li>Pemilihan peubah berdasarkan kemudahan</li>
<li>Contoh x = y² pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila kurvanya lebih mudah ditulis sebagai x fungsi y, integral panjangnya disusun terhadap y. Pemilihan peubah tidak mengubah panjangnya, hanya panjang pekerjaannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫_c^d √(1 + [g′(y)]²) dy. Nyatakan x sebagai g(y), hitung g′(y), sederhanakan 1 + [g′(y)]², lalu integralkan terhadap y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang x = y² pada [0, 1] adalah sekitar 1,4789. Latihan: hitung panjang x = y³ pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva yang memerlukan pemecahan pada kedua arah; bentuk itu jarang dan dipilih yang lebih sederhana.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi pilihan peubah. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus terhadap x pada kurva yang turunannya menuju tak hingga, sehingga integralnya tidak sah.</p>

</details>

<details>
<summary><h3>E. Pendekatan numerik ketika integral tidak tertutup</h3></summary>

<p><strong>Catatan:</strong> Sebagian besar integran panjang busur tidak memiliki antiturunan elementer sehingga ditaksir secara numerik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menaksir panjang busur melalui integrasi numerik, lalu menyatakan ketelitian taksirannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integran yang tidak memiliki antiturunan dasar</li>
<li>Aturan trapesium atau Simpson sebagai alat</li>
<li>Contoh y = sin x pada [0, π]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian integran panjang busur tidak memiliki antiturunan dasar. Pada keadaan itu, panjang busurnya ditaksir melalui integrasi numerik dengan ketelitian yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun integral L = ∫ₐᵇ √(1 + [f′(x)]²) dx, pastikan f′ terdefinisi pada [a, b], lalu terapkan aturan titik tengah atau Simpson dengan n subselang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang y = sin x pada [0, π] adalah ∫₀^π √(1 + cos²x) dx ≈ 3,8202 (dihampiri secara numerik karena integral eliptik tak elementer). Latihan: taksir panjang y = x³ pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas batas galat secara rinci; batas itu sudah dibahas pada Buku 10 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan Buku 10 Bab 16. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan taksiran tanpa menyebut ketelitiannya, sehingga angkanya tidak dapat dinilai.</p>

</details>

<details>
<summary><h3>F. Kasus batas: kurva dengan ujung yang tidak mulus</h3></summary>

<p><strong>Catatan:</strong> Kurva yang memiliki sudut atau ujung tak mulus dipecah di titik tak terdiferensialkannya sebelum dihitung panjangnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memecah kurva di titik yang tidak mulus, lalu menghitung panjang setiap bagiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik sudut pada kurva</li>
<li>Pemecahan pada titik itu</li>
<li>Contoh kurva bernilai mutlak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva yang memiliki titik sudut tidak memiliki turunan di titik itu, sehingga integralnya harus dipecah. Panjang keseluruhan adalah jumlah panjang setiap bagian yang mulus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik c ∈ (a, b) tempat f′(x) tidak terdefinisi atau meloncat, lalu hitung L = ∫ₐᶜ √(1 + [f′(x)]²) dx + ∫ᶜᵇ √(1 + [f′(x)]²) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang y = |x| pada [−1, 1] adalah 2√2, dihitung dari dua bagian lurus. Latihan: hitung panjang kurva yang terdiri atas dua segmen lurus.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas titik sudut yang tak terhingga jumlahnya; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 7 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan melewati titik sudut, sehingga turunan di titik itu dianggap ada padahal tidak.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Panjang Busur Kurva Parametrik dan Polar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas gagasan unsur panjang ke kurva yang bukan grafik fungsi. Parametrisasi dan koordinat polar mengubah bentuk unsur panjangnya, tetapi gagasan penjumlahannya tetap.</p>

<details>
<summary><h3>A. Unsur panjang pada kurva parametrik</h3></summary>

<p><strong>Catatan:</strong> Unsur panjang parametrik ds = √([x′(t)]² + [y′(t)]²) dt simetris terhadap x dan y sehingga kurva vertikal tetap mulus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun unsur panjang kurva parametrik, lalu menjelaskan asal bentuknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>dx = x′(t) dt dan dy = y′(t) dt</li>
<li>ds = √((x′)² + (y′)²) dt</li>
<li>Contoh lingkaran berjari-jari satu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada kurva parametrik, potongan kecil kurva ditentukan oleh perubahan kedua koordinat terhadap parameter. Unsur panjangnya adalah akar jumlah kuadrat kedua turunan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: ds = √([x′(t)]² + [y′(t)]²) dt. Turunkan x(t) dan y(t) terhadap t, jumlahkan kuadratnya, lalu tarik akarnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk (cos t, sin t) pada [0, 2π], ds = √(sin²t + cos²t) dt = dt sehingga L = ∫₀^{2π} 1 dt = 2π. Latihan: hitung panjang (3 cos t, 3 sin t) pada [0, π] (hasil = 3π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva parametrik yang menelusuri titik yang sama lebih dari sekali; bentuk itu dihitung dengan batas yang sesuai.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 Subbab A dan Buku 11 Bab 1. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus busur kartesius tanpa mengganti diferensialnya, sehingga parameternya hilang.</p>

</details>

<details>
<summary><h3>B. Menghitung panjang kurva parametrik</h3></summary>

<p><strong>Catatan:</strong> Panjang busur parametrik L = ∫ₐᵇ √([x′(t)]² + [y′(t)]²) dt mensyaratkan kurva hanya dilalui satu kali pada [a, b].</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung panjang kurva parametrik, lalu menyederhanakan integran sebelum mengintegralkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas parameter sebagai batas integral</li>
<li>Penyederhanaan integran yang sering muncul</li>
<li>Contoh (t, (2√2/3)t^{3/2}) pada [0, 4]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang kurva parametrik dihitung dengan mengintegralkan unsur panjangnya pada batas parameternya. Integrannya sering menyederhana sebelum diintegralkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫ₐᵇ √([x′(t)]² + [y′(t)]²) dt. Hitung x′(t) dan y′(t), sederhanakan [x′(t)]² + [y′(t)]², lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kurva (t, (2√2/3)t^{3/2}) pada [0, 4] memiliki ds = √(1 + 2t) dt sehingga panjangnya ∫₀⁴ √(1 + 2t) dt = [(1/3)(1 + 2t)^{3/2}]₀⁴ = 26/3 ≈ 8,6667. Latihan: hitung panjang (t, t²) pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva yang integran parametriknya tidak tertutup; bentuk itu ditaksir secara numerik.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi penerapan utama. Sumber: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas x sebagai batas integral, padahal batasnya adalah parameter t.</p>

</details>

<details>
<summary><h3>C. Unsur panjang pada koordinat polar</h3></summary>

<p><strong>Catatan:</strong> Pada koordinat polar r = f(θ), unsur panjangnya ds = √(r² + (dr/dθ)²) dθ hasil dari x = r cos θ dan y = r sin θ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun unsur panjang kurva polar, lalu menjelaskan peran kedua suku di dalamnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>ds = √(r² + (dr/dθ)²) dθ</li>
<li>Suku r sebagai akibat perubahan sudut</li>
<li>Contoh lingkaran r = 3</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada koordinat polar, perubahan sudut saja sudah menggerakkan titik sejauh r dθ. Unsur panjangnya karena itu memuat suku r selain suku turunan r terhadap sudut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: ds = √([r(θ)]² + [r′(θ)]²) dθ. Hitung r′(θ) = dr/dθ, substitusikan r² + (r′)², lalu sederhanakan akarnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada lingkaran r = 3, unsur panjangnya 3 dθ sehingga kelilingnya 6π. Latihan: susun unsur panjang untuk r = θ.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perubahan koordinat secara formal; bentuk unsur panjangnya dipakai sebagai hasil.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan transformasi polar. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.4 Areas and Lengths in Polar Coordinates. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.4 Area and Arc Length in Polar Coordinates.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan suku r di dalam akar, sehingga panjangnya hanya mengukur perubahan jari-jarinya.</p>

</details>

<details>
<summary><h3>D. Menghitung panjang kurva polar</h3></summary>

<p><strong>Catatan:</strong> Panjang busur polar L = ∫ₐᵇ √(r² + (dr/dθ)²) dθ kerap menyederhanakan suku trigonometri lewat identitas Pythagoras.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung panjang kurva polar pada satu putaran, lalu memeriksa kewajaran hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas θ pada satu putaran</li>
<li>Penyederhanaan isi akar</li>
<li>Contoh r = 1 + cos θ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang kurva polar dihitung dengan mengintegralkan unsur panjangnya pada batas sudut yang sesuai. Isi akarnya sering menyederhana melalui identitas trigonometri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫_α^β √([r(θ)]² + [r′(θ)]²) dθ. Hitung r′(θ), terapkan identitas trigonometri pada r² + (r′)², lalu integralkan dari α ke β.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang kardioida r = 1 + cos θ pada satu putaran adalah 8. Latihan: hitung panjang r = 2 + 2 cos θ.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva polar yang menutup diri lebih dari satu putaran; bentuk itu dipecah sesuai batas.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab C dan Bab 7 Subbab C. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.4. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas 0 sampai 2π pada kurva yang hanya menutup pada sebagian putaran.</p>

</details>

<details>
<summary><h3>E. Perbandingan ketiga bentuk unsur panjang</h3></summary>

<p><strong>Catatan:</strong> Bentuk ds Kartesius, parametrik, dan polar adalah satu rumus jarak yang ditulis dalam tiga sistem koordinat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu membandingkan ketiga bentuk unsur panjang, lalu memilih bentuk yang sesuai dengan penyajian kurvanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kartesius, parametrik, dan polar</li>
<li>Pemilihan berdasarkan penyajian kurva</li>
<li>Kesetaraan hasil pada kurva yang sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketiga bentuk unsur panjang menyatakan hal yang sama dengan penyajian berbeda. Pemilihan bentuknya mengikuti cara kurva disajikan, bukan preferensi pribadi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cocokkan sistem koordinat: Kartesius ds = √(1 + (y′)²) dx, parametrik ds = √((x′)² + (y′)²) dt, polar ds = √(r² + (r′)²) dθ; verifikasi ketiganya pada kurva uji yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lingkaran berjari-jari 2 memberi Kartesius 2∫₋₂² 2/√(4 − x²) dx = 4π, parametrik ∫₀^{2π} 2 dt = 4π, dan polar ∫₀^{2π} √(2² + 0²) dθ = 4π. Latihan: cek ketiga bentuk untuk garis dari (0, 0) ke (3, 4) (ketiganya = 5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perubahan bentuk secara formal; kesetaraannya dipakai sebagai hasil.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A sampai D dan menjadi patokan pemilihan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan bentuk kartesius pada kurva yang disajikan polar, sehingga batasnya sulit ditentukan.</p>

</details>

<details>
<summary><h3>F. Kasus batas: kurva yang berulang pada satu putaran</h3></summary>

<p><strong>Catatan:</strong> Jika kurva tertutup berulang dalam selang parameter, batas integrasi harus dipangkas tepat satu periode.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menentukan batas sudut yang tepat agar kurva tidak terhitung berulang, lalu menghitung panjangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penelusuran kurva polar yang berulang</li>
<li>Penentuan batas satu lintasan penuh</li>
<li>Contoh r = cos θ pada [0, π]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian kurva polar menelusuri bagian yang sama lebih dari sekali dalam satu putaran penuh. Batas sudutnya harus disesuaikan agar panjangnya tidak terhitung berulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari periode terkecil θ₁ − θ₀ atau t₁ − t₀ tempat kurva selesai satu putaran penuh tanpa mengulang lintasan, lalu integralkan hanya pada [t₀, t₁].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lingkaran r = cos θ menutup penuh pada [0, π] dengan panjang ∫₀^π √(cos²θ + (−sin θ)²) dθ = π (memakai [0, 2π] akan menggandakan panjang menjadi 2π). Latihan: tentukan batas untuk r = cos 3θ.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penentuan batas melalui analisis simetri; cara itu menjadi pilihan yang lebih singkat.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 8 dan menjadi peringatan bagi Bab 16. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.3. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas 0 sampai 2π pada kurva yang menutup lebih awal, sehingga panjangnya terhitung dua kali.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Luas Permukaan Benda Putar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutar kurva, bukan daerah, sehingga yang dijumlahkan adalah luas pita tipis. Pita itu mengikuti panjang busur, dan kelilingnya ditentukan jari-jari terhadap sumbu putar.</p>

<details>
<summary><h3>A. Gagasan pita tipis dan peran panjang busur</h3></summary>

<p><strong>Catatan:</strong> Luas permukaan benda putar dibentuk dari pita tipis miring berjari-jari r dan lebar miring ds, bukan dx.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan pembentukan pita tipis pada permukaan, lalu membedakannya dari cakram pada volume.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita dengan lebar ds, bukan dx</li>
<li>Keliling pita 2πr</li>
<li>Contoh y = x pada [0, 1] terhadap sumbu x</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Permukaan benda putar tersusun dari pita tipis yang lebarnya adalah unsur panjang busur. Keliling pita adalah 2πr, dengan r jarak ke sumbu putar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus unsur luas permukaan: dS = 2π·r·ds dengan r jarak kurva ke sumbu putar dan ds = √(1 + (f′)²) dx. Tentukan r dan ds, lalu integralkan S = 2π∫ r ds.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: garis y = x pada [0, 1] diputar terhadap sumbu x memiliki r = x dan ds = √2 dx, sehingga S = 2π∫₀¹ x√2 dx = π√2 ≈ 4,4429. Latihan: hitung luas kerucut dari y = 2x pada [0, 1] terhadap sumbu x (hasil = 2π√5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas permukaan tertutup yang dibentuk dua kurva; bentuk itu dijumlahkan dari dua bagian.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 Subbab A dan menjadi gagasan pokok bab ini. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai dx sebagai lebar pita, sehingga permukaan miring terhitung lebih kecil dari seharusnya.</p>

</details>

<details>
<summary><h3>B. Rumus luas permukaan dan penerapannya</h3></summary>

<p><strong>Catatan:</strong> Pemutaran y = f(x) ≥ 0 terhadap sumbu x memakai S = 2π∫ₐᵇ f(x)√(1 + [f′(x)]²) dx.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menerapkan rumus luas permukaan, lalu menghitungnya untuk kurva sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>S = 2π∫y√(1 + (y′)²) dx</li>
<li>Peran jari-jari terhadap sumbu putar</li>
<li>Contoh y = √x pada [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Luas permukaan dihitung dari integral keliling pita dikali unsur panjang busur. Jari-jarinya diukur terhadap sumbu putar, bukan terhadap titik asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: S = 2π∫ₐᵇ f(x)√(1 + [f′(x)]²) dx. Hitung f′(x), sederhanakan f(x)√(1 + [f′(x)]²), lalu integralkan pada [a, b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kurva y = √x pada [0, 2] diputar terhadap sumbu x memberi y√(1 + 1/(4x)) = ½√(4x + 1), sehingga S = 2π∫₀² ½√(4x + 1) dx = 13π/3 ≈ 13,6136. Latihan: hitung luas permukaan untuk y = √x pada [0, 6] terhadap sumbu x (hasil = 62π/3 ≈ 64,9262).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemutaran terhadap garis mendatar lain; bentuk itu memerlukan penyesuaian jari-jari.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan menjadi rumus utama. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan faktor 2π, sehingga hasilnya menjadi panjang busur dikali jari-jari saja.</p>

</details>

<details>
<summary><h3>C. Pemutaran terhadap sumbu y</h3></summary>

<p><strong>Catatan:</strong> Pemutaran terhadap sumbu y mengganti jari-jari pita menjadi x (atau g(y)) sementara unsur panjang ds tetap.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyesuaikan rumus luas permukaan ketika pemutaran terhadap sumbu y, lalu menentukan jari-jari yang benar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari sebagai absis kurva</li>
<li>Peubah integrasi yang menyesuaikan penyajian kurva</li>
<li>Contoh x = y² pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemutaran terhadap sumbu y menjadikan absis sebagai jari-jari pita. Integralnya disusun terhadap peubah yang sesuai dengan penyajian kurvanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: S = 2π∫ₐᵇ x√(1 + [f′(x)]²) dx atau S = 2π∫_c^d g(y)√(1 + [g′(y)]²) dy. Pilih bentuk yang paling mudah diintegralkan, lalu hitung hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kurva x = y² pada [0, 1] diputar terhadap sumbu y memiliki r = y² dan ds = √(1 + 4y²) dy, sehingga S = 2π∫₀¹ y²√(1 + 4y²) dy ≈ 3,8097. Latihan: hitung luas jika x = y³/3 pada [0, 1] diputar terhadap sumbu y (hasil = π(2√2 − 1)/9 ≈ 0,6382).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kurva yang tidak dapat ditulis sebagai satu fungsi peubah; bentuk itu dipecah lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk pemutaran terhadap sumbu y. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2 Area of a Surface of Revolution. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ordinat sebagai jari-jari padahal pemutarannya terhadap sumbu y.</p>

</details>

<details>
<summary><h3>D. Permukaan yang dibentuk dua kurva</h3></summary>

<p><strong>Catatan:</strong> Dua kurva yang membentuk benda berongga dihitung luas permukaannya satu per satu lalu dijumlahkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung luas permukaan yang dibentuk dua kurva berbeda, lalu menjumlahkan kedua bagiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua bagian permukaan yang berbeda jari-jarinya</li>
<li>Penjumlahan tanpa pengurangan</li>
<li>Contoh tabung berongga tinggi 3 (R = 2, r = 1)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila benda putar dibentuk dua kurva, permukaannya terdiri atas dua bagian dengan jari-jari berbeda. Kedua bagian dijumlahkan, bukan dikurangkan, karena keduanya permukaan luar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung S_luar = 2π∫ r_luar ds_luar dan S_dalam = 2π∫ r_dalam ds_dalam secara terpisah, tambahkan luas cincin penutup ujung jika ada, lalu jumlahkan S_total = S_luar + S_dalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung berongga tinggi 3 dengan jari-jari luar 2 dan dalam 1 memiliki S_luar = 2π(2)(3) = 12π, S_dalam = 2π(1)(3) = 6π, dan dua cincin 2·π(4 − 1) = 6π, sehingga S_total = 24π. Latihan: hitung luas selimut luar dan dalam saja untuk tinggi 4, R = 3, r = 2 (hasil = 40π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bagian permukaan yang saling menutupi; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan Bab 3 Subbab A. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan kedua bagian permukaan, sehingga hasilnya bukan luas permukaan luar.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil melalui uji skala</h3></summary>

<p><strong>Catatan:</strong> Luas permukaan berdimensi kuadrat sehingga penskalaan seluruh ukuran sebesar k kali melipatkan S sebesar k² kali.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa hasil luas permukaan melalui uji skala, lalu menjelaskan mengapa hasilnya berubah sebanding kuadrat faktor skala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan hasil bila kurva diperbesar</li>
<li>Satuan luas dan satuan panjang</li>
<li>Contoh y = x pada [0, 1] dan [0, 2]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila seluruh ukuran diperbesar dengan faktor k, luas permukaan berubah sebanding k². Uji skala menangkap kekeliruan yang membuat hasilnya berubah secara linear.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalikan semua jari-jari dan panjang batas dengan faktor k; periksa bahwa S_baru = k²·S_awal sebagai uji konsistensi dimensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memperbesar y = x dari [0, 1] ke [0, 2] menggandakan panjang dan jari-jari sehingga permukaannya menjadi empat kali. Latihan: periksa skala untuk y = 2x pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas uji skala untuk bentuk yang tidak sebangun; bentuk itu tidak memenuhi syarat uji.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan menjadi pemeriksaan hasil. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil yang berubah linear terhadap faktor skala, padahal luas seharusnya berubah kuadratik.</p>

</details>

<details>
<summary><h3>F. Kasus batas: kurva yang menyentuh sumbu putar</h3></summary>

<p><strong>Catatan:</strong> Kurva yang menyentuh sumbu putar di titik ujung hanya membuat r = 0 di ujung itu dan rumus S tetap berlaku.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani kurva yang menyentuh sumbu putar, lalu menjelaskan akibatnya pada bagian permukaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari nol di satu titik</li>
<li>Permukaan yang menutup di titik itu</li>
<li>Contoh y = x³ di titik nol</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kurva yang menyentuh sumbu putar memiliki jari-jari nol di titik itu. Permukaannya menutup di titik tersebut, dan rumusnya tetap berlaku tanpa penanganan khusus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan f(x) ≥ 0 pada [a, b] dan f′ kontinu (atau titik ujung ditangani limitnya), lalu hitung langsung S = 2π∫ₐᵇ f(x)√(1 + [f′(x)]²) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: setengah lingkaran y = √(1 − x²) pada [−1, 1] menyentuh sumbu x di ±1, namun y√(1 + (y′)²) = 1 sehingga S = 2π∫₋₁¹ 1 dx = 4π. Latihan: hitung luas permukaan bola berjari-jari R = 3 (hasil = 36π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas permukaan yang hanya menyinggung sumbu di sepanjang selang; bentuk itu berarti jari-jarinya nol di seluruh selang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 9 dan menjadi jembatan ke Bab 10. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.2. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jari-jari nol membuat rumusnya tidak berlaku, sehingga bagian permukaannya dilewati.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Luas Daerah pada Kurva Parametrik dan Polar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung luas daerah yang batasnya bukan grafik fungsi biasa. Bentuk integralnya berubah, tetapi gagasan penjumlahan potongan tetap sama.</p>

<details>
<summary><h3>A. Luas daerah di bawah kurva parametrik</h3></summary>

<p><strong>Catatan:</strong> Luas di bawah kurva parametrik mengganti y dx dengan y(t)x′(t) dt serta memperhatikan arah kenaikan x(t).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun integral luas untuk kurva parametrik, lalu menjelaskan perubahan diferensialnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan dx menjadi x′(t) dt</li>
<li>Tanda hasil dan arah penelusuran</li>
<li>Contoh (t, t²) pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Luas di bawah kurva parametrik dihitung dengan mengganti dx oleh x′(t) dt. Arah penelusuran menentukan tanda hasilnya, sehingga batasnya harus disusun menaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫_{t₁}^{t₂} y(t)x′(t) dt dengan batas disusun agar x(t) bergerak dari kiri ke kanan (atau ambil nilai mutlaknya). Substitusikan y(t) dan x′(t) lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas di bawah (t, t²) pada [0, 1] adalah 1/3, sama dengan luas di bawah y = x². Latihan: hitung luas di bawah (t², t) pada [0, 1].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daerah yang batasnya menelusuri kurva tertutup; dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 8 Subbab A dan Buku 10 Bab 1. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Menukar arah batas tanpa menyesuaikan tanda, sehingga luasnya menjadi negatif.</p>

</details>

<details>
<summary><h3>B. Luas daerah pada koordinat polar</h3></summary>

<p><strong>Catatan:</strong> Luas polar menjumlahkan juring segitiga tipis bersudut dθ sehingga integrannya ½r(θ)² dθ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun rumus luas daerah polar, lalu menjelaskan asal faktor setengah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>A = ½∫r² dθ</li>
<li>Potongan berupa juring kecil</li>
<li>Contoh r = 2 pada satu putaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah polar dipecah menjadi juring kecil dengan luas ½r² dθ. Faktor setengah berasal dari rumus luas segitiga juring, bukan dari kesepakatan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: A = ½∫_α^β [r(θ)]² dθ. Tentukan sudut batas α dan β yang menyapu daerah tepat satu kali, kuadratkan r(θ), lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas daerah r = 2 pada satu putaran adalah 4π. Latihan: hitung luas daerah r = 3 pada satu putaran.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daerah yang dibatasi dua kurva polar; dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Bab 8 Subbab C. Sumber: Hughes-Hallett dkk., <em>Calculus: Single Variable</em> 7e, Wiley (2017), §8.3. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan faktor setengah, sehingga luasnya menjadi dua kali lipat.</p>

</details>

<details>
<summary><h3>C. Daerah yang dibatasi dua kurva polar</h3></summary>

<p><strong>Catatan:</strong> Luas antara dua kurva polar mengurangkan kuadrat jari-jari juring ½(r_luar² − r_dalam²) dan kerap dipecah di sudut perpotongan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung luas daerah antara dua kurva polar, lalu menentukan batasnya dari titik potong.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Selisih dua juring</li>
<li>Batas dari titik potong kurva polar</li>
<li>Contoh r = 1 dan r = 2 cos θ</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Luas daerah antara dua kurva polar adalah selisih dua integral juring. Batasnya ditentukan oleh titik potong kedua kurva itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: A = ½∫_α^β ([r_luar(θ)]² − [r_dalam(θ)]²) dθ. Cari sudut potong r₁(θ) = r₂(θ), pisahkan selang sudut jika perlu, lalu integralkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah di dalam r = 1 dan di luar r = 2 cos θ berpotongan di θ = ±π/3; batas juringnya dari θ = π/3 sampai 5π/3 (atau 2 kali [π/3, π]), memberi A = ½∫_{π/3}^{5π/3} 1² dθ − 2·½∫_{π/3}^{π/2} (2 cos θ)² dθ = π/3 + √3/2 ≈ 1,9132. Latihan: hitung luas di dalam r = 2 dan di luar r = 1 pada [0, 2π] (hasil = 3π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daerah yang batasnya berganti kurva lebih dari sekali; bentuk itu dipecah lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk daerah antara dua kurva polar. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.4 Areas and Lengths in Polar Coordinates. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.4 Area and Arc Length in Polar Coordinates.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas 0 sampai 2π pada daerah yang hanya menutup di sebagian putaran.</p>

</details>

<details>
<summary><h3>D. Luas daerah yang ditelusuri kurva tertutup</h3></summary>

<p><strong>Catatan:</strong> Rumus orientasi A = ½∫ₐᵇ (x(t)y′(t) − y(t)x′(t)) dt memberi tanda positif bila kurva tertutup ditelusuri berlawanan arah jarum jam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung luas daerah yang ditelusuri kurva tertutup parametrik, lalu memeriksa tandanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penelusuran berlawanan arah jarum jam</li>
<li>Tanda hasil dan orientasi</li>
<li>Contoh elips (2 cos t, sin t)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kurva tertutup sederhana (x(t), y(t)) pada [a, b], rumus A = ½∫ₐᵇ (x(t)y′(t) − y(t)x′(t)) dt bernilai positif jika berlawanan arah jarum jam dan negatif jika searah jarum jam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: A = ½∫ₐᵇ (x(t)y′(t) − y(t)x′(t)) dt. Hitung x′(t) dan y′(t), evaluasi determinan x y′ − y x′, lalu periksa tanda positif untuk arah berlawanan jarum jam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan rumus orientasi berlawanan jarum jam A = ½∫₀^{2π} (x(t)y′(t) − y(t)x′(t)) dt, elips (2 cos t, sin t) memberi ½∫₀^{2π} (2 cos²t + 2 sin²t) dt = 2π. Latihan: hitung luas elips (3 cos t, 2 sin t).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rumus luas melalui integral garis; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan B dan menjadi pemeriksaan tanda. Sumber: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.2 Calculus of Parametric Curves. Pembanding: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan orientasi penelusuran, sehingga luas yang dilaporkan bertanda negatif.</p>

</details>

<details>
<summary><h3>E. Kasus batas: daerah yang sebagian batasnya bukan kurva polar</h3></summary>

<p><strong>Catatan:</strong> Daerah campuran kurva polar dan garis lurus dipecah di sudut pertemuan lalu dijumlahkan luas tiap bagiannya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani daerah yang batasnya bercampur, lalu memecahnya menjadi bagian polar dan bagian kartesius.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh daerah di dalam lingkaran dan di bawah garis</li>
<li>Pemecahan menjadi dua bagian</li>
<li>Penjumlahan luas kedua bagian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah dengan batas bercampur tidak dapat dihitung dengan satu rumus. Bagiannya dipecah menurut jenis batasnya, lalu luas setiap bagian dijumlahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik potong kurva polar r(θ) dengan garis batas, bagi daerah menjadi sektor polar (½∫ r² dθ) dan segitiga atau daerah Kartesius, lalu jumlahkan luasnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah di kuadran I di dalam r = 2 dan di atas garis y = 1 memiliki perpotongan di sin θ = 1/2 (θ = π/6), sehingga luasnya adalah sektor [π/6, π/2] dikurangi segitiga: A = ½∫_{π/6}^{π/2} 4 dθ − ½(√3)(1) = 2π/3 − √3/2 ≈ 1,2284. Latihan: hitung luas bagian di atas y = √3 pada lingkaran r = 2 (hasil = 2π/3 − √3).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemecahan lebih dari dua bagian; polanya sama dan diulang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 dan menjadi peringatan bagi Bab 16. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §10.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §7.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu rumus untuk batas bercampur, sehingga sebagian daerah tidak terhitung.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Luas pada Denah dan Penampang Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini membawa luas integral ke denah dan penampang nyata. Angka hasil integral diterjemahkan menjadi satuan lapangan, dan batas model diakui secara jujur.</p>

<details>
<summary><h3>A. Membaca denah sebagai daerah antara kurva</h3></summary>

<p><strong>Catatan:</strong> Denah lahan diterjemahkan ke sistem koordinat dengan memilih satu tepi lurus sebagai sumbu x dan garis tegak lurusnya sebagai acuan x = 0.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengubah gambar denah menjadi daerah antara dua kurva, lalu menyusun integral luasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumbu acuan pada denah</li>
<li>Batas nyata sebagai batas integral</li>
<li>Contoh denah berbentuk daerah antara dua jalan lurus</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Denah nyata diubah menjadi daerah antara dua kurva dengan menetapkan sumbu acuan dan satuan panjang. Batas nyata menjadi batas integral, dan lebar denah menjadi selisih kedua kurva.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan titik asal dan satuan meter, nyatakan tepi atas f(x) dan bawah g(x) pada [a, b], lalu hitung luas L = ∫ₐᵇ (f(x) − g(x)) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lahan sepanjang 60 m dengan lebar linear dari 20 m di x = 0 ke 32 m di x = 60 dimodelkan w(x) = 20 + 0,2x, sehingga L = ∫₀⁶⁰ (20 + 0,2x) dx = 1.560 m². Latihan: hitung luas jika lebarnya menyusut dari 30 m ke 18 m sepanjang 40 m (hasil = 960 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas denah dengan batas yang tidak dapat dinyatakan sebagai fungsi; bentuk itu dipecah menjadi beberapa bagian.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab A untuk pemodelan denah. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan sumbu acuan tanpa satuan, sehingga hasil integralnya tidak memiliki makna lapangan.</p>

</details>

<details>
<summary><h3>B. Satuan dan konversi pada hasil luas</h3></summary>

<p><strong>Catatan:</strong> Semua ukuran panjang denah harus diseragamkan ke satu satuan sebelum diintegralkan agar luas keluar dalam m² atau hektare.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengubah hasil integral menjadi satuan luas nyata, lalu memeriksa kewajarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan panjang pada sumbu sebagai penentu satuan luas</li>
<li>Konversi hektar dan meter persegi</li>
<li>Contoh luas 2.000 m²</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satuan hasil integral adalah kuadrat satuan pada sumbunya. Konversi ke satuan lapangan, misalnya hektar, memerlukan faktor yang tepat agar angkanya bermakna.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversikan seluruh panjang ke meter terlebih dahulu, integralkan L = ∫ₐᵇ w(x) dx dalam m², lalu ubah ke hektare dengan membagi 10.000.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: denah selebar 500 cm (= 5 m) dan panjang 400 m memberi L = ∫₀⁴⁰⁰ 5 dx = 2.000 m² = 0,2 ha. Latihan: konversikan hasil luas 45.000 m² ke hektare (hasil = 4,5 ha).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas satuan nonmetrik; konversinya mengikuti faktor yang sama.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A untuk konversi satuan luas. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan hasil dengan faktor konversi yang salah, sehingga luas lapangannya keliru sepuluh kali.</p>

</details>

<details>
<summary><h3>C. Penampang nyata yang menyusut</h3></summary>

<p><strong>Catatan:</strong> Penampang bidang yang menyusut linear atau kuadratik dimodelkan langsung sebagai fungsi lebar w(x) pada selang bentangnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memodelkan penampang yang menyusut, lalu menghitung luasnya dengan integral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lebar sebagai fungsi posisi</li>
<li>Model linear dan model kuadratik</li>
<li>Contoh lebar menyusut dari 40 m ke 20 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang yang menyusut dimodelkan dengan lebar sebagai fungsi posisi. Model linear memberi hasil yang setara lebar rata-rata dikali panjangnya, sedangkan model kuadratik memberi hasil lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun fungsi lebar w(x) dari data ujung (x₀, w₀) dan (x₁, w₁), pastikan w(x) ≥ 0 pada [x₀, x₁], lalu hitung L = ∫_{x₀}^{x₁} w(x) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lebar menyusut linear dari 40 m ke 20 m sepanjang 100 m memberi w(x) = 40 − 0,2x, sehingga L = ∫₀¹⁰⁰ (40 − 0,2x) dx = 3.000 m². Latihan: hitung luas jika lebarnya menyusut dari 50 m ke 10 m sepanjang 80 m (hasil = 2.400 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan model melalui data pengukuran; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan B untuk penampang menyusut. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.1 Areas and Volumes.</p>
<h4>Kesalahan umum</h4>
<p>Memakai lebar rata-rata tanpa integral, sehingga penampang yang menyusut dianggap persegi panjang.</p>

</details>

<details>
<summary><h3>D. Luas daerah yang dibatasi jalan dan sungai</h3></summary>

<p><strong>Catatan:</strong> Selisih persamaan tepi sungai dan jalan memberi integran luas lahan yang dibatasi keduanya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung luas lahan yang dibatasi dua batas nyata, lalu menyatakan asumsi modelnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas lurus dan batas melengkung</li>
<li>Asumsi bahwa batas dapat dimodelkan fungsi</li>
<li>Contoh lahan antara jalan lurus dan sungai melengkung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lahan nyata sering dibatasi satu batas lurus dan satu batas melengkung. Perhitungannya menuntut asumsi bahwa batas melengkung dapat dinyatakan sebagai fungsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan posisi sungai f(x) dan jalan g(x) pada selang [a, b], periksa f(x) ≥ g(x), lalu hitung L = ∫ₐᵇ (f(x) − g(x)) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lahan antara jalan y = 0 dan sungai y = 40 − x²/100 pada [0, 50] m tetap tak negatif dan berluas ∫₀⁵⁰ (40 − x²/100) dx = 2.000 − 1.250/3 ≈ 1.583,33 m². Latihan: susun integral untuk sungai y = 9 − x²/9 sepanjang 30 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pengukuran lapangan; bentuk itu menjadi bahan pekerjaan survei.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Bab 1 Subbab B untuk batas jalan dan sungai. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap batas melengkung sebagai garis lurus, sehingga luasnya menyimpang jauh pada lahan panjang.</p>

</details>

<details>
<summary><h3>E. Batas keberlakuan model luas</h3></summary>

<p><strong>Catatan:</strong> Model luas hanya sah pada selang tempat fungsi lebar tetap taknegatif dan sesuai kondisi batas fisik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyatakan batas keberlakuan model luas, lalu menjelaskan akibat melampaui batas itu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model yang hanya berlaku pada rentang terukur</li>
<li>Bahaya melampaui rentang data</li>
<li>Contoh penyusutan lebar yang berlanjut tanpa batas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model luas dibangun dari rentang pengukuran tertentu dan tidak otomatis berlaku di luar rentang itu. Melampaui batasnya dapat memberi hasil yang tidak masuk akal, misalnya lebar negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan w(x) = 0 untuk menemukan batas fisik x_maks; batasi integral hanya pada [0, b] dengan b ≤ x_maks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: model w(x) = 40 − 0,2x bernilai nol pada x = 200 m dan negatif untuk x &gt; 200 m, sehingga model hanya sah pada [0, 200] dengan luas maksimum ∫₀²⁰⁰ (40 − 0,2x) dx = 4.000 m². Latihan: tentukan batas sah model w(x) = 30 − 0,5x (sah pada [0, 60], luas maks = 900 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbaikan model melalui fungsi sepotong; dibahas di Buku 10 Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab C untuk batas keberlakuan model. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Memakai model di luar rentang pengukurannya, sehingga hasilnya tidak dapat dipertanggungjawabkan.</p>

</details>

<details>
<summary><h3>F. Kasus batas: denah yang tidak dapat dimodelkan fungsi tunggal</h3></summary>

<p><strong>Catatan:</strong> Denah bersudut atau bercabang dipecah di titik patah menjadi beberapa subdaerah fungsi tunggal lalu dijumlahkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memecah denah yang tidak dapat dimodelkan satu fungsi, lalu menghitung luas setiap bagiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas yang berbalik arah</li>
<li>Pemecahan menjadi beberapa bagian</li>
<li>Contoh denah berbentuk huruf L</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Denah yang batasnya berbalik arah tidak dapat dimodelkan satu fungsi. Denah semacam itu dipecah menjadi beberapa bagian yang masing-masing dapat dimodelkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan koordinat titik belok c ∈ (a, b), pecah integral menjadi L = ∫ₐᶜ w₁(x) dx + ∫ᶜᵇ w₂(x) dx, lalu jumlahkan hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: denah huruf L dengan sayap tegak [0, 10] × [0, 30] dan sayap datar [10, 40] × [0, 10] dihitung L = ∫₀¹⁰ 30 dx + ∫₁₀⁴⁰ 10 dx = 300 + 300 = 600 m². Latihan: hitung luas denah tangga selebar 20 m pada [0, 15] dan selebar 12 m pada [15, 35] (hasil = 540 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemecahan otomatis; pemecahan dilakukan berdasarkan bentuk denahnya.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 menuju aplikasi volume. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan satu fungsi pada denah yang berbalik arah, sehingga sebagian luasnya hilang.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi Volume pada Tangki dan Galian</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai volume integral pada tangki dan galian nyata. Bentuk benda menentukan metode, dan satuan menentukan makna angka yang diperoleh.</p>

<details>
<summary><h3>A. Tangki silinder dan kerucut terpancung</h3></summary>

<p><strong>Catatan:</strong> Tangki silinder dan kerucut terpancung menjadi jembatan langsung antara metode cakram dan rumus geometri klasik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memodelkan tangki silinder dan kerucut terpancung, lalu menghitung isinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cakram untuk tangki silinder</li>
<li>Cincin atau penampang untuk kerucut terpancung</li>
<li>Contoh tangki jari-jari 2 m dan tinggi 5 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki silinder dihitung dengan cakram berjari-jari tetap, sedangkan kerucut terpancung memerlukan jari-jari yang berubah terhadap ketinggian. Keduanya memakai prinsip penjumlahan penampang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = π∫₀ᴴ [r(y)]² dy dengan r(y) konstan untuk silinder atau linear r(y) = r₀ + (r₁ − r₀)y/H untuk kerucut terpancung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki silinder berjari-jari 2 m dan tinggi 5 m memberi V = π∫₀⁵ 2² dy = 20π ≈ 62,83 m³. Latihan: hitung isi tangki silinder berjari-jari 3 m dan tinggi 4 m (hasil = 36π ≈ 113,10 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tangki dengan sekat; bentuk itu dijumlahkan dari beberapa bagian.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab B untuk tangki putar. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Memakai jari-jari tetap pada tangki yang jari-jarinya berubah, sehingga isinya keliru.</p>

</details>

<details>
<summary><h3>B. Galian dengan penampang trapesium</h3></summary>

<p><strong>Catatan:</strong> Galian berpenampang trapesium sepanjang saluran dihitung sebagai integral luas penampang trapesium A(x) sepanjang galian.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memodelkan galian dengan penampang trapesium, lalu menghitung volumenya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas penampang trapesium sebagai fungsi posisi</li>
<li>Dinding miring pada galian</li>
<li>Contoh galian lebar atas 6 m, lebar dasar 4 m, dan dalam 2 m sepanjang 50 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Galian dengan dinding miring memiliki penampang trapesium yang tetap sepanjang saluran. Volumenya adalah luas penampang dikali panjangnya, dan hasilnya dapat diperiksa dengan rumus prisma.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V = ∫₀ᴸ ½(b_atas + b_bawah)h dx. Substitusikan lebar atas, lebar dasar, dan kedalaman h, lalu integralkan sepanjang L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: galian berlebar atas 6 m, dasar 4 m, dan dalam 2 m sepanjang 50 m memiliki A(x) = ½(6 + 4)(2) = 10 m², sehingga V = ∫₀⁵⁰ 10 dx = 500 m³. Latihan: hitung volume galian berlebar atas 8 m, dasar 4 m, dan dalam 3 m sepanjang 30 m (hasil = 540 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas galian dengan penampang yang berubah sepanjang saluran; bentuk itu memerlukan integral.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5 Subbab B untuk penampang trapesium. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Memakai lebar atas saja sebagai lebar galian, sehingga volumenya terlalu besar.</p>

</details>

<details>
<summary><h3>C. Tangki dengan penampang yang berubah</h3></summary>

<p><strong>Catatan:</strong> Tangki yang jari-jarinya berubah terhadap ketinggian y menuntut hubungan kesebangunan r(y) sebelum integrasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung isi tangki yang penampangnya berubah sepanjang ketinggian, lalu memilih metode yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari sebagai fungsi ketinggian</li>
<li>Integral terhadap ketinggian</li>
<li>Contoh tangki berbentuk kerucut terbalik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki yang penampangnya berubah sepanjang ketinggian menuntut integral terhadap ketinggian. Jari-jarinya dinyatakan sebagai fungsi ketinggian melalui kesebangunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun fungsi r(y) atau A(y) dari perbandingan segitiga sebangun atau profil tangki, lalu hitung V = ∫₀ᴴ A(y) dy (atau π∫₀ᴴ [r(y)]² dy).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kerucut terbalik berjari-jari puncak 3 m dan tinggi 6 m memiliki r(y) = y/2, sehingga V = π∫₀⁶ (y/2)² dy = π[y³/12]₀⁶ = 18π ≈ 56,55 m³. Latihan: hitung isi kerucut terbalik berjari-jari puncak 2 m dan tinggi 6 m (hasil = 8π ≈ 25,13 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas tangki dengan bentuk gabungan; bentuk itu dijumlahkan dari beberapa bagian.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Bab 2 Subbab D. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.1 Areas and Volumes.</p>
<h4>Kesalahan umum</h4>
<p>Memakai jari-jari puncak untuk seluruh ketinggian, sehingga isinya terlalu besar.</p>

</details>

<details>
<summary><h3>D. Konversi satuan volume</h3></summary>

<p><strong>Catatan:</strong> Konversi volume ke liter (1 m³ = 1.000 L) dilakukan setelah seluruh dimensi disatukan ke meter atau sentimeter.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengubah hasil volume ke satuan lapangan, lalu memeriksa kewajaran angkanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Meter kubik dan liter</li>
<li>Kubikasi pada pekerjaan galian</li>
<li>Contoh 500 m³ setara 500.000 liter</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satuan hasil integral volume adalah pangkat tiga satuan panjangnya. Konversi ke liter atau kubikasi pekerjaan memerlukan faktor yang tepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung V dalam m³ terlebih dahulu dari V = ∫ A(y) dy, lalu kalikan 1.000 untuk memperoleh liter (atau bagi 1.000 jika dimulai dari cm³).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume galian 500 m³ setara 500 × 1.000 = 500.000 liter. Latihan: konversikan volume tangki 20π ≈ 62,83 m³ ke liter (hasil ≈ 62.830 liter).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas satuan nonmetrik; konversinya mengikuti faktor yang sama.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan B untuk satuan volume. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan dengan faktor seratus, sehingga hasilnya meleset tiga orde besaran.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil melalui kubikasi kasar</h3></summary>

<p><strong>Catatan:</strong> Kubikasi balok atau tabung pembatas memberi batas atas cepat untuk menyaring kesalahan faktor π atau pangkat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa hasil volume melalui kubikasi kasar, lalu menafsirkan selisihnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Balok pembatas sebagai taksiran</li>
<li>Selisih sebagai akibat bentuk</li>
<li>Contoh kerucut dan tabung dengan ukuran sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume hasil integral dapat diperiksa dengan kubikasi kasar dari balok atau tabung pembatas. Selisih yang besar menandakan kekeliruan pada model atau batasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung V_kasar = A_maks · H untuk pembatas luar dan cek bahwa volume integral V memenuhi 0 &lt; V ≤ V_kasar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kerucut berjari-jari 3 m dan tinggi 6 m bervolume V = 18π m³, tepat sepertiga tabung pembatas V_tabung = π·3²·6 = 54π m³. Latihan: periksa apakah V = 16π/3 m³ pada tangki r = 2 m, H = 4 m lebih kecil dari tabung pembatasnya (ya, 16π/3 &lt; 16π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kubikasi melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab C dan Bab 2 Subbab E. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Menerima volume kerucut yang melebihi tabung pembatasnya tanpa memeriksa ulang.</p>

</details>

<details>
<summary><h3>F. Kasus batas: tangki yang tidak penuh</h3></summary>

<p><strong>Catatan:</strong> Tangki yang hanya terisi sampai ketinggian h &lt; H tetap memakai fungsi r(y) penuh, tetapi batas atas integralnya diganti menjadi h.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung isi tangki yang terisi sebagian, lalu menyesuaikan batas integralnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas integral dari dasar sampai tinggi isi</li>
<li>Perbandingan dengan isi penuh</li>
<li>Contoh kerucut terbalik terisi setengah tinggi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki yang terisi sebagian dihitung dengan batas integral dari dasar sampai tinggi isi. Isinya tidak sebanding dengan perbandingan tinggi, karena penampangnya berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: V(h) = ∫₀ʰ A(y) dy dengan 0 ≤ h ≤ H. Pertahankan fungsi penampang A(y) tangki penuh, lalu ubah hanya batas atas menjadi h.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kerucut terbalik berjari-jari puncak 3 m dan tinggi 6 m (r(y) = y/2) yang terisi sampai h = 3 m berisi V = π∫₀³ (y/2)² dy = 9π/4 = 2,25π ≈ 7,07 m³. Latihan: hitung isi jika terisi sampai h = 4 m (hasil = 16π/3 ≈ 16,76 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penyesuaian melalui perbandingan volume; cara itu sah tetapi memerlukan kesebangunan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 12 menuju verifikasi hasil. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap isi sebanding dengan tinggi isi, sehingga hasilnya terlalu besar pada tangki yang menyempit ke atas.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Verifikasi Hasil: Uji Dimensi dan Uji Skala</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji hasil, bukan menghitung ulang. Dua alat dipakai: uji dimensi memeriksa satuan, dan uji skala memeriksa perilaku hasil ketika ukuran benda diubah.</p>

<details>
<summary><h3>A. Uji dimensi pada luas dan volume</h3></summary>

<p><strong>Catatan:</strong> Uji dimensi memeriksa pangkat satuan panjang L: panjang busur harus L¹, luas L², dan volume L³.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa satuan hasil luas dan volume, lalu menemukan kekeliruan yang tertangkap olehnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan integran dikali satuan diferensial</li>
<li>Luas bersatuan kuadrat, volume bersatuan kubik</li>
<li>Contoh hasil yang bersatuan salah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji dimensi memeriksa apakah satuan hasil sesuai dengan besaran yang dicari. Hasil luas harus bersatuan kuadrat, dan hasil volume harus bersatuan kubik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ganti setiap suku panjang, jari-jari, dan unsur dx/dy/ds dengan satuan [L], lalu pastikan hasil perkalian integran dan diferensial menghasilkan [L]¹ (panjang), [L]² (luas), atau [L]³ (volume).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rumus V = π∫ₐᵇ R(x) dx memiliki dimensi [L]·[L] = [L]², bukan [L]³, sehingga langsung terdeteksi keliru karena R(x) lupa dikuadratkan. Latihan: periksa dimensi 2π∫ₐᵇ r(x) ds (hasil = [L]·[L] = [L]², cocok untuk luas permukaan).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas analisis dimensi secara formal; uji ini dipakai sebagai pemeriksaan praktis.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab A untuk uji dimensi. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2 Areas and Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil tanpa memeriksa satuannya, sehingga kekeliruan dimensi lolos.</p>

</details>

<details>
<summary><h3>B. Uji skala pada luas</h3></summary>

<p><strong>Catatan:</strong> Uji skala luas memverifikasi bahwa menggandakan semua ukuran panjang sebesar k harus melipatkan luas menjadi k² kali.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memakai uji skala pada luas, lalu menjelaskan mengapa hasilnya berubah kuadratik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbesaran dengan faktor k</li>
<li>Luas berubah sebanding k²</li>
<li>Contoh daerah yang diperbesar dua kali</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila seluruh ukuran diperbesar dengan faktor k, luas berubah sebanding k². Uji ini menangkap kekeliruan yang membuat luas berubah linear.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan x → kx dan y → ky pada fungsi serta batas; periksa apakah L_baru = k²·L_lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: persegi panjang [0, 2] × [0, 3] berluas L = ∫₀² 3 dx = 6; jika kedua sisi diperbesar k = 2 menjadi [0, 4] × [0, 6], luasnya L_baru = ∫₀⁴ 6 dx = 24 = 2²·6. Latihan: hitung rasio luas jika faktor skala k = 3 (hasil = 9 kali).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbesaran yang tidak seragam; bentuk itu tidak memenuhi syarat uji skala.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A untuk uji skala luas. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan luas berubah linear, sehingga hasil yang sebenarnya benar dituduh salah.</p>

</details>

<details>
<summary><h3>C. Uji skala pada volume dan panjang busur</h3></summary>

<p><strong>Catatan:</strong> Uji skala memisahkan perilaku kubik volume (k³) dari perilaku linear panjang busur (k¹).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memakai uji skala pada volume dan panjang busur, lalu membedakan pangkat perubahannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volume berubah sebanding k³</li>
<li>Panjang busur berubah sebanding k</li>
<li>Contoh tabung yang diperbesar dua kali</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume berubah sebanding k³ karena tiga arah ikut diperbesar, sedangkan panjang busur hanya sebanding k karena satu arah. Perbedaan pangkat itu menjadi pemeriksaan yang kuat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skalakan semua koordinat dengan faktor k: pastikan L_busur_baru = k·L_busur_lama dan V_baru = k³·V_lama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung r = 1, h = 2 bervolume V = 2π; bila diperbesar k = 2 (r = 2, h = 4), volumenya menjadi V_baru = π·2²·4 = 16π = 2³·(2π), sedangkan keliling alasnya naik 2 kali dari 2π menjadi 4π. Latihan: tentukan rasio panjang busur dan volume bila k = 3 (masing-masing 3 dan 27).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perbesaran sebagian arah; bentuk itu mengubah pangkat perubahannya.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B untuk uji skala volume dan panjang busur. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.1. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.1–8.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pangkat perubahan yang sama untuk luas dan volume, sehingga pemeriksaan menjadi tidak peka.</p>

</details>

<details>
<summary><h3>D. Membaca hasil yang gagal uji</h3></summary>

<p><strong>Catatan:</strong> Kegagalan uji dimensi atau skala langsung menunjuk jenis kesalahan penyusunan integran atau batas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu membaca tanda kegagalan uji, lalu menelusuri sumber kekeliruannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kegagalan uji sebagai petunjuk, bukan bukti</li>
<li>Penelusuran jari-jari, batas, atau penguadratan</li>
<li>Contoh hasil yang gagal uji dimensi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kegagalan uji menunjukkan adanya kekeliruan, tetapi kelulusan uji tidak membuktikan hasilnya benar. Penelusuran diarahkan pada unsur jari-jari, batas, dan penguadratan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cocokkan penyimpangan dimensi dengan penyebabnya: kurang pangkat [L] berarti jari-jari belum dikuadratkan atau dikali 2πr; berlebih [L] berarti faktor dx/ds terhitung ganda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika perhitungan luas menghasilkan 2π∫₀² x² dx = 16π/3 yang berdimensi [L]³, berarti luas selimut atau jari-jari terkuadratkan menjadi volume cakram, sedangkan luas permukaan semestinya 2π∫₀² x√2 dx = 4π√2 berdimensi [L]². Latihan: identifikasi penyebab hasil volume berdimensi [L]⁴ (ada faktor jari-jari berlebih).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penelusuran sistematis melalui tabel; urutan unsur di atas sudah cukup praktis.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A–C untuk membaca hasil gagal uji. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kelulusan satu uji sebagai bukti kebenaran, sehingga kekeliruan lain terlewat.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan melalui pendekatan sederhana</h3></summary>

<p><strong>Catatan:</strong> Pendekatan dengan poligon, tabung, atau kerucut sederhana memberi rentang nilai pembanding yang cepat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memakai pendekatan sederhana sebagai pemeriksaan, lalu membandingkan hasilnya dengan hasil integral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penggantian kurva melengkung oleh garis</li>
<li>Selisih hasil sebagai ukuran kewajaran</li>
<li>Contoh daerah lengkung dan pendekatan trapesium</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mengganti kurva melengkung oleh garis memberi nilai pendekatan yang mudah dihitung. Selisih yang wajar antara kedua hasil menandakan perhitungan integralnya berjalan benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Apit kurva di antara dua bangun elementer (dalam dan luar) sehingga V_dalam ≤ V_integral ≤ V_luar, lalu cek posisi angka hasil integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas di bawah y = x² pada [0, 1] (nilai tepat 1/3 ≈ 0,3333) lebih kecil daripada trapesium pembatas berujung (0, 0) dan (1, 1) yang berluas 0,5 karena parabola cekung ke atas. Latihan: bandingkan luas di bawah y = x³ pada [0, 1] (= 0,25) dengan trapesium ujungnya (= 0,5).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas besar selisih yang dianggap wajar; penilaiannya bergantung pada kelengkungan kurvanya.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A–D untuk pembanding sederhana. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerima selisih yang sangat besar tanpa memeriksa batas atau metode yang dipakai.</p>

</details>

<details>
<summary><h3>F. Kasus batas: uji yang tidak dapat dipakai</h3></summary>

<p><strong>Catatan:</strong> Uji dimensi dan uji skala tidak dapat berjalan bila konstanta model menyimpan satuan tersembunyi tanpa penyertaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali keadaan ketika uji dimensi dan uji skala tidak dapat dipakai, lalu memilih pemeriksaan lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model dengan satuan campuran</li>
<li>Benda yang tidak sebangun</li>
<li>Pilihan: pemeriksaan numerik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Uji dimensi dan uji skala memerlukan satuan yang seragam dan bentuk yang sebangun. Bila syarat itu tidak dipenuhi, pemeriksaan numerik menjadi pilihan yang lebih sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan konstanta berdimensi (misalnya kelengkungan a berdimensi [L]⁻¹ pada y = ax²) sebelum menerapkan uji skala x → kx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada y = 2x² dengan koefisien 2 berdimensi m⁻¹, mengganti x menjadi 2x tanpa mengubah koefisien menjadi 1 m⁻¹ membuat uji skala gagal; dengan skala seragam y/2 = (x/2)²·2, luas 0 ≤ x ≤ 1, 0 ≤ y ≤ 2x² = 2/3 naik 4 kali menjadi 8/3. Latihan: tentukan dimensi koefisien a pada y = ax³ (hasil = [L]⁻²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemeriksaan numerik secara rinci; cara itu akan dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 menuju integrasi numerik. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai uji skala pada benda yang tidak sebangun, sehingga kesimpulannya tidak sah.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Pendahuluan Integrasi Numerik untuk Luas dan Volume</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai integrasi numerik ketika antiturunannya tidak tersedia atau tidak praktis. Aturan titik tengah, trapesium, dan Simpson dipakai sebagai alat hitung, dan ketelitiannya dinyatakan.</p>

<details>
<summary><h3>A. Kapan integrasi numerik diperlukan</h3></summary>

<p><strong>Catatan:</strong> Integrasi numerik di buku ini dipakai khusus untuk integral geometri (panjang busur, luas permukaan, volume benda putar) yang integran akarnya atau eksponensial kuadratnya tak elementer.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memutuskan kapan integrasi numerik diperlukan, lalu memilih alasannya dengan tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integran tanpa antiturunan dasar</li>
<li>Integran yang antiturunannya terlalu rumit</li>
<li>Contoh panjang busur y = sin x pada [0, π]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Integrasi numerik diperlukan ketika antiturunannya tidak tersedia atau terlalu rumit untuk dipakai. Keputusan itu diambil setelah pemeriksaan ketersediaan antiturunan, bukan sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek apakah integran geometri seperti √(1 + (f′)²) atau [e^{−x²}]² tidak memiliki antiturunan elementer; jika tidak ada, pilih aturan titik tengah, trapesium, atau Simpson.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang busur y = sin x pada [0, π] menghasilkan integral eliptik ∫₀^π √(1 + cos²x) dx yang tak elementer, dengan nilai numerik ≈ 3,8202. Latihan: bandingkan mengapa luas permukaan y = eˣ pada [0, 1] dapat diselesaikan analitik dengan substitusi pada 2πeˣ√(1 + e^{2x}), sedangkan panjang busur y = x³ menghasilkan √(1 + 9x⁴) yang memerlukan metode numerik.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integrasi numerik adaptif; bentuk itu menjadi bahan cabang Analisis Numerik.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 Subbab E dan Buku 10 Bab 15–16 khusus untuk integran geometri tak elementer. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §7.7 Approximate Integration &amp; §8.1 Arc Length. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §3.6 Numerical Integration.</p>
<h4>Kesalahan umum</h4>
<p>Memakai numerik pada integran yang antiturunannya sederhana, sehingga ketelitiannya tidak perlu dikorbankan.</p>

</details>

<details>
<summary><h3>B. Aturan titik tengah dan trapesium pada luas</h3></summary>

<p><strong>Catatan:</strong> Aturan titik tengah Mₙ dan trapesium Tₙ menaksir panjang busur atau luas daerah tak elementer dengan galat berorde O(1/n²).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memakai aturan titik tengah dan trapesium pada luas daerah, lalu membandingkan ketelitiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Partisi selang menjadi n bagian</li>
<li>Selisih kedua aturan pada fungsi melengkung</li>
<li>Contoh panjang busur y = x³ pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan titik tengah dan trapesium mendekati luas dengan potongan sederhana. Pada fungsi melengkung, titik tengah dan trapesium memberi hasil dari sisi yang berlawanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: Mₙ = Δx Σ f(x̄ᵢ) dan Tₙ = (Δx/2)[f(x₀) + 2f(x₁) + … + 2f(xₙ₋₁) + f(xₙ)] dengan Δx = (b − a)/n pada integran geometri f(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang busur y = x³ pada [0, 1], ∫₀¹ √(1 + 9x⁴) dx (eksak ≈ 1,5479), memberi M₄ ≈ 1,5330 dan T₄ ≈ 1,5775. Latihan: hitung M₄ dan T₄ untuk panjang busur y = x⁴ pada [0, 1] (eksak ≈ 1,6002; M₄ ≈ 1,5700; T₄ ≈ 1,6608).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas batas galat kedua aturan; batas itu sudah dibahas pada Buku 10 Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A untuk aturan titik tengah dan trapesium pada integran geometri. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §7.7 Approximate Integration. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §3.6 Numerical Integration.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kedua aturan selalu memberi hasil yang sama, sehingga selisihnya tidak diperiksa.</p>

</details>

<details>
<summary><h3>C. Aturan Simpson pada volume</h3></summary>

<p><strong>Catatan:</strong> Aturan Simpson Sₙ memadukan bobot parabolik 1-4-2-…-4-1 untuk menaksir volume benda putar tak elementer secara jauh lebih teliti.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memakai aturan Simpson pada volume, lalu menjelaskan mengapa ketelitiannya lebih tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simpson memakai potongan parabola</li>
<li>Tepat untuk polinomial berderajat tiga</li>
<li>Contoh volume benda putar y = e^{−x²}</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan Simpson mendekati integran dengan potongan parabola sehingga jauh lebih teliti daripada trapesium. Aturan itu tepat untuk polinomial berderajat tiga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: Sₙ = (Δx/3)[g(x₀) + 4g(x₁) + 2g(x₂) + … + 4g(xₙ₋₁) + g(xₙ)] untuk n genap, dengan g(x) = π[R(x)]² atau 2πr(x)h(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume benda putar kurva y = e^{−x²} pada [0, 1] terhadap sumbu x adalah V = π∫₀¹ e^{−2x²} dx ≈ 1,8791 (tak elementer), dan aturan Simpson n = 4 memberi S₄ ≈ 1,8789. Latihan: hitung volume y = cos(x²) pada [0, 1] terhadap sumbu x dengan Simpson n = 4 (S₄ ≈ 2,6223).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas batas galat Simpson; batas itu sudah dibahas pada Buku 10 Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan Buku 10 Bab 16 untuk volume tak elementer. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §5.6 Numerical Integration. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §7.5 Approximating Definite Integrals.</p>
<h4>Kesalahan umum</h4>
<p>Memakai jumlah subselang ganjil pada Simpson, sehingga aturannya tidak dapat diterapkan.</p>

</details>

<details>
<summary><h3>D. Ketelitian taksiran dan penyajiannya</h3></summary>

<p><strong>Catatan:</strong> Nilai batas galat |E_M|, |E_T|, dan |E_S| menetapkan berapa banyak angka desimal hasil geometri numerik yang sah dilaporkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyatakan ketelitian taksiran numerik, lalu menyajikan hasilnya dengan angka yang wajar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Angka yang wajar sesuai ketelitian</li>
<li>Perbandingan dua nilai n</li>
<li>Contoh hasil 1,48 pada panjang busur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Taksiran numerik harus disajikan dengan jumlah angka yang sesuai ketelitiannya. Menuliskan banyak angka di luar ketelitian memberi kesan presisi yang tidak ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan batas galat dari Buku 10 Bab 15–16 atau selisih |S₂ₙ − Sₙ| sebagai batas ketelitian, lalu bulatkan sesuai angka signifikan yang terjamin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: busur y = eˣ pada [0, 1] memberi S₄ ≈ 2,0038 dan S₈ ≈ 2,0035 (selisih 0,0003 &lt; 0,0005), sehingga sah ditulis 2,004. Latihan: bulatkan 1,47897 dengan batas galat 0,001 ke dua desimal (hasil = 1,48).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas aturan pembulatan secara rinci; aturan itu menjadi bahan pelajaran umum.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B dan C untuk ketelitian taksiran geometri. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §7.7 Approximate Integration. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §3.6 Numerical Integration.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan delapan angka di belakang koma dari taksiran yang hanya teliti sampai dua angka.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil numerik melalui dua nilai n</h3></summary>

<p><strong>Catatan:</strong> Membandingkan taksiran untuk n dan 2n langsung menyingkap laju penyusutan galat di lapangan tanpa turunan tingkat tinggi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa kestabilan taksiran numerik melalui dua nilai n, lalu menyimpulkan kewajarannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan n kecil dan n besar</li>
<li>Kestabilan sebagai tanda kewajaran</li>
<li>Contoh panjang busur dengan n = 4 dan n = 8</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Taksiran numerik yang stabil antara dua nilai n menandakan hasilnya mendekati nilai sebenarnya. Perubahan besar menandakan n masih terlalu kecil atau integrannya berperilaku buruk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung taksiran Tₙ dan T₂ₙ (atau Mₙ dan M₂ₙ), periksa selisih |T₂ₙ − Tₙ| ≈ 3|E₂ₙ| untuk menentukan apakah pembagian selang perlu digandakan lagi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang busur y = x² pada [0, 1] memberi T₄ ≈ 1,4883 dan T₈ ≈ 1,4813 yang mendekati nilai eksak ≈ 1,4789 dengan selisih mengecil cepat. Latihan: cek kestabilan untuk panjang busur y = x³ pada [0, 1] dengan M₄ ≈ 1,5330 dan M₈ ≈ 1,5442 (eksak ≈ 1,5479).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas percepatan konvergensi; bentuk itu menjadi bahan cabang Analisis Numerik.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab D untuk cek konvergensi dua nilai n. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §7.7 Approximate Integration. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §3.6 Numerical Integration.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu nilai n saja, sehingga kestabilan taksirannya tidak diketahui.</p>

</details>

<details>
<summary><h3>F. Kasus batas: integran yang berperilaku buruk</h3></summary>

<p><strong>Catatan:</strong> Integran panjang busur atau luas permukaan dengan turunan tak terbatas di titik ujung harus dipecah atau disubstitusi sebelum numerik dijalankan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali integran yang berperilaku buruk, lalu memilih penanganan yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Integran yang berubah cepat di sebagian selang</li>
<li>Integran yang turunannya besar</li>
<li>Contoh akar yang hampir tegak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Integran yang berubah cepat menuntut pembagian selang yang lebih rapat. Tanpa itu, aturan numerik memberi taksiran yang jauh dari nilai sebenarnya walaupun n tampak besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa titik ujung [a, b] tempat f′(x) → ∞ (misalnya √x di x = 0); balik peubah ke y = g(x) agar integran terbatas, baru terapkan Mₙ atau Sₙ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: panjang busur y = √x pada [0, 1] memiliki y′ = 1/(2√x) → ∞ di x = 0 sehingga aturan trapesium gagal di x = 0; membalik menjadi x = y² pada [0, 1] memberi integran mulus √(1 + 4y²) dengan S₄ ≈ 1,4790 (mendekati nilai eksak ≈ 1,4789). Latihan: tentukan peubah yang mulus untuk busur y = x^{1/3} pada [0, 1] (gunakan x = y³ pada [0, 1], hasil ≈ 1,5479).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode adaptif; bentuk itu menjadi bahan cabang Analisis Numerik.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 menuju batas cakupan buku. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §7.7 &amp; §8.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §3.6–3.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pembagian seragam pada integran yang berubah cepat, sehingga taksirannya menyimpang.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menandai tepi buku. Sebagian persoalan geometri tampak cocok dengan integral satu peubah, tetapi sesungguhnya menuntut alat lain, dan pengakuan itu mencegah pemaksaan model.</p>

<details>
<summary><h3>A. Persoalan yang menuntut integral lipat</h3></summary>

<p><strong>Catatan:</strong> Jika tinggi benda z = f(x, y) berubah pada dua arah bebas di atas alas umum, integral tunggal tidak cukup dan menuntut integral lipat dua.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali persoalan yang menuntut integral lipat, lalu menyebutkan buku yang membahasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Volume benda dengan penampang yang berubah dua arah</li>
<li>Luas permukaan yang tidak dibentuk putaran</li>
<li>Contoh volume balok yang dipotong miring dua arah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persoalan yang berubah pada dua arah tidak dapat diselesaikan integral satu peubah. Alatnya adalah integral lipat yang menjadi bahan Buku 19.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji kebebasan peubah: jika z(x, y) tidak hanya bergantung pada satu peubah irisan, modelkan dengan V = ∬_D f(x, y) dA dan tandai di luar buku ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume di bawah z = x + y pada persegi [0, 1] × [0, 2] menuntut ∫₀¹ ∫₀² (x + y) dy dx = 3, bukan satu integral V = ∫ A(x) dx dari satu profil f(x). Latihan: jelaskan mengapa z = 2x + 3y pada [0, 1] × [0, 1] bukan benda putar (tinggi bergantung bebas pada x dan y sehingga butuh integral lipat dua di Buku 19, bernilai 5/2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas integral lipat; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5 Subbab A sebagai pembanding batas cakupan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §15.1 Double Integrals over Rectangles. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan integral satu peubah pada persoalan dua arah, sehingga sebagian perubahan diabaikan.</p>

</details>

<details>
<summary><h3>B. Persoalan yang menuntut geometri ruang</h3></summary>

<p><strong>Catatan:</strong> Bidang datar atau polihedron (prisma, limas) lebih efisien diselesaikan dengan geometri ruang langsung daripada memaksakan integral.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memilah persoalan yang menuntut geometri ruang, lalu menjelaskan alasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ukuran bangun ruang yang tidak dibentuk putaran</li>
<li>Luas permukaan bangun sembarang</li>
<li>Contoh luas permukaan limas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian persoalan geometri ruang tidak berasal dari putaran dan tidak memerlukan integral. Penyelesaiannya menjadi bahan Buku 15, dan integral hanya dipakai bila bentuknya memang dibentuk kurva.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah seluruh sisi benda berupa bidang datar; jika ya, gunakan V = ⅓A_alas·t (limas) atau A_alas·t (prisma) sebagai pembanding langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: luas permukaan limas persegi beralas sisi s = 4 dan tinggi sisi miring l = 5 adalah s² + 4·(½sl) = 16 + 40 = 56, tidak memerlukan S = 2π∫ r ds. Latihan: hitung volume limas persegi beralas 6 dan tinggi 4 tanpa integral (hasil = 48).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas geometri ruang secara rinci; bentuk itu menjadi bahan Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5 Subbab B untuk batas geometri ruang. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus permukaan putar pada bangun yang tidak dibentuk putaran.</p>

</details>

<details>
<summary><h3>C. Persoalan fisis yang menuntut besaran lain</h3></summary>

<p><strong>Catatan:</strong> Besaran fisis seperti kerja pemompaan, gaya hidrostatik, dan pusat massa menambah faktor rapat massa ρ atau berat jenis ke dalam integran geometri.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memisahkan persoalan fisis yang menuntut kerja, massa, atau rata-rata, lalu mengarahkannya ke Buku 14.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kerja, massa, dan pusat massa</li>
<li>Nilai rata-rata sebagai besaran tersendiri</li>
<li>Contoh kerja memompa air</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persoalan fisis yang menuntut kerja, massa, atau nilai rata-rata bukan cakupan buku ini. Pembahasannya ada pada Buku 14, walaupun alat integralnya sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan bagian geometri (dV = A(y) dy) dari faktor fisis (ρg·jarak angkat); soal fisika lengkap dV·ρg(H − y) diteruskan ke Buku 14.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memompa air (ρg = 9.800 N/m³) dari tangki silinder r = 1 m, tinggi 2 m ke bibir atas memakai W = ∫₀² 9.800·π(1)²(2 − y) dy = 19.600π ≈ 61.575 J, bukan sekadar V = 2π m³. Latihan: identifikasi faktor non-geometri pada pemompaan tangki tinggi 3 m, r = 1 m (butuh rapat berat ρg dan jarak angkat (3 − y), sehingga diteruskan ke Buku 14).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kerja dan massa; keduanya menjadi bahan Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Buku 14 untuk besaran fisis. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.3–6.4 Density, Mass, Center of Mass, and Work. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.4–8.5 Density and Applications to Physics.</p>
<h4>Kesalahan umum</h4>
<p>Menyelesaikan persoalan kerja dengan rumus volume, sehingga besarannya tidak sesuai.</p>

</details>

<details>
<summary><h3>D. Persoalan yang menuntut deret dan aproksimasi</h3></summary>

<p><strong>Catatan:</strong> Ketika integran tidak memiliki antiturunan tertutup dan dikehendaki bentuk analitik hampiran, teknik deret pangkat atau Taylor menggantikan integrasi elementer.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali persoalan yang menuntut deret, lalu mengarahkannya ke buku yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi yang dinyatakan melalui deret</li>
<li>Aproksimasi fungsi dengan polinomial</li>
<li>Contoh integran yang hanya diketahui melalui deret</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian integran hanya diketahui melalui deret, sehingga integrasinya menuntut alat dari Buku 32. Pengenalan dini mencegah pemaksaan teknik integrasi yang tidak berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekspansikan integran f(x) ke polinomial Taylor derajat n, lalu integralkan suku demi suku pada [a, b] untuk memperoleh taksiran polinomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume V = π∫₀¹ e^{−2x²} dx dapat dihampiri memakai e^{−2x²} ≈ 1 − 2x² + 2x⁴ sehingga V ≈ π∫₀¹ (1 − 2x² + 2x⁴) dx = 11π/15 ≈ 2,3038 (galat kecil pada 3 suku; 5 suku memberi ≈ 1,9381 dan 6 suku memberi ≈ 1,8620 mendekati 1,8791). Latihan: taksir ∫₀^{0,5} (1 − x² + x⁴/2) dx untuk e^{−x²} (hasil = 0,4615).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 14 Subbab A untuk aproksimasi deret. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §11.8–11.10 Power and Taylor Series. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §6.1 Power Series.</p>
<h4>Kesalahan umum</h4>
<p>Memakai teknik integrasi dasar pada integran yang hanya diketahui melalui deret, sehingga hasilnya tidak sah.</p>

</details>

<details>
<summary><h3>E. Kasus batas: persoalan yang tampak satu peubah tetapi bukan</h3></summary>

<p><strong>Catatan:</strong> Soal yang tampak memiliki satu profil kurva bisa tetap gagal dihitung dengan integral benda putar jika penampangnya tidak simetris radial.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali persoalan yang tampak satu peubah tetapi sebenarnya bukan, lalu menjelaskan sumber kekeliruannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Benda yang bentuknya berubah pada dua arah</li>
<li>Daerah yang batasnya bergantung pada dua peubah</li>
<li>Contoh permukaan yang tidak simetris</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian persoalan tampak satu peubah karena penyajiannya sederhana, padahal perubahannya terjadi pada dua arah. Pengenalan itu menuntut pemeriksaan batas dan bentuknya lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji simetri terhadap sumbu putar: jika jarak ke permukaan bergantung pada sudut θ selain r(x), maka rumus S = 2π∫ r ds tidak berlaku dan perlu integral lipat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung elips dengan sumbu panjang 3 dan sumbu pendek 2 setinggi 5 memiliki volume luas_alas × tinggi = (π·3·2)·5 = 30π, tetapi luas selimutnya menuntut integral keliling elips ∫₀^{2π} √(9 sin²t + 4 cos²t) dt ≈ 15,8654 kali 5 ≈ 79,33, bukan 2πr·5. Latihan: cek mengapa balok persegi panjang tidak bisa memakai S = 2π∫ r ds (tidak simetris putar).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas uji simetri secara formal; pemeriksaan dilakukan dengan membandingkan kedua sisi.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 menuju katalog kesalahan umum. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2 &amp; §15.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap persoalan geometri cocok dengan integral satu peubah karena bentuk rumusnya mirip.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Batas Integral dan Arah Rotasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan kekeliruan yang paling sering muncul pada aplikasi geometri. Setiap kekeliruan dikaitkan dengan pemeriksaan yang dapat menangkapnya.</p>

<details>
<summary><h3>A. Batas yang dipakai tanpa titik potong</h3></summary>

<p><strong>Catatan:</strong> Memakai batas dari dugaan gambar tanpa menyelesaikan f(x) = g(x) membuat sebagian daerah terpotong atau ruang kosong ikut terintegralkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mendeteksi batas yang dipakai tanpa memeriksa titik potong, lalu memperbaikinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas dari soal dan batas dari titik potong</li>
<li>Contoh daerah antara y = x dan y = x²</li>
<li>Pemeriksaan melalui gambar daerah</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas integral untuk luas daerah harus berasal dari titik potong bila batasnya tidak diberikan. Memakai batas sebarang membuat luasnya tidak sesuai daerah yang dimaksud.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu selesaikan f(x) = g(x) secara aljabar terlebih dahulu sebelum mengisi batas bawah a dan batas atas b pada ∫ₐᵇ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memakai batas salah [0, 2] untuk daerah antara y = x dan y = x² memberi ∫₀² (x − x²) dx = −2/3 (negatif/keliru), sedangkan batas titik potong [0, 1] memberi luas benar ∫₀¹ (x − x²) dx = 1/6. Latihan: hitung luas antara y = x² dan y = 4 pada batas titik potongnya [−2, 2] (hasil = 32/3).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas batas yang diberikan sebagian; bentuk itu dilengkapi dengan titik potong.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab B untuk ketepatan batas. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1 Areas between Curves. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1 Areas between Curves.</p>
<h4>Kesalahan umum</h4>
<p>Memakai batas dari soal tanpa memeriksa apakah kedua kurva berpotongan di dalamnya.</p>

</details>

<details>
<summary><h3>B. Jari-jari yang diukur dari sumbu yang salah</h3></summary>

<p><strong>Catatan:</strong> Mengukur jari-jari dari sumbu koordinat padahal benda diputar terhadap garis y = k atau x = k adalah sumber kesalahan terbesar pada soal sumbu bergeser.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mendeteksi jari-jari yang diukur dari sumbu yang salah, lalu memperbaikinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari diukur dari garis putar</li>
<li>Contoh pemutaran terhadap y = −1</li>
<li>Pemeriksaan melalui nilai jari-jari di ujung selang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jari-jari selalu diukur dari garis putar, bukan dari sumbu koordinat. Kekeliruan pada titik ini membuat volumenya salah secara sistematis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jari-jari selalu sebagai jarak tegak lurus ke garis putar: R = |kurva − k| (bukan |kurva|), lalu verifikasi bahwa R ≥ 0 pada seluruh selang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada pemutaran terhadap y = −1, jari-jari kurva y = √x adalah √x + 1, bukan √x. Latihan: tentukan jari-jari untuk pemutaran terhadap x = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemutaran terhadap garis miring; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab D dan Bab 4 Subbab C. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur jari-jari dari sumbu koordinat walaupun garis putarnya bukan sumbu itu.</p>

</details>

<details>
<summary><h3>C. Penguadratan yang salah tempat</h3></summary>

<p><strong>Catatan:</strong> Mengkuadratkan selisih (R − r)² pada metode cincin atau mengkuadratkan tinggi h² pada metode selimut merusak struktur geometri volume.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa letak penguadratan pada rumus cakram dan selimut, lalu memperbaikinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penguadratan pada cakram dan cincin</li>
<li>Tidak ada penguadratan pada selimut</li>
<li>Contoh hasil yang berbeda jauh</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rumus cakram dan cincin memuat kuadrat jari-jari, sedangkan rumus selimut tidak. Menempatkan penguadratan pada rumus yang salah mengubah hasil secara besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cocokkan bentuk aljabar: cincin memakai π(R² − r²), bukan π(R − r)²; selimut memakai 2πrh, bukan 2πrh² atau πr²h.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada y = 2 dan y = 1 di [0, 3] diputar terhadap sumbu x, rumus benar memberi π∫₀³ (2² − 1²) dx = 9π, sedangkan kekeliruan π∫₀³ (2 − 1)² dx memberi 3π (salah tiga kali lipat). Latihan: bandingkan hasil benar π∫₀¹ (x² − x⁴) dx = 2π/15 dengan versi keliru π∫₀¹ (x − x²)² dx (= π/30).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penurunan rumus; bentuk rumusnya dipakai sebagai hasil.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 3 Subbab B dan Bab 4 Subbab B. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan π(R − r)² alih-alih π(R² − r²) pada cincin atau lupa faktor 2π pada selimut.</p>

</details>

<details>
<summary><h3>D. Memakai dx sebagai lebar pita permukaan</h3></summary>

<p><strong>Catatan:</strong> Mengganti unsur miring ds dengan dx pada luas permukaan mengecilkan hasil secara sistematis karena kemiringan √(1 + (f′)²) terabaikan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mendeteksi pemakaian dx pada luas permukaan, lalu menggantinya dengan unsur panjang busur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lebar pita adalah ds</li>
<li>Akibat pada permukaan yang miring</li>
<li>Contoh y = x pada [0, 1]</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lebar pita permukaan adalah unsur panjang busur, bukan dx. Memakai dx membuat permukaan miring terhitung lebih kecil daripada seharusnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selalu sertakan faktor kemiringan ds = √(1 + [f′(x)]²) dx pada S = 2π∫ₐᵇ r(x) ds, kecuali garis mendatar murni (f′ = 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: memakai dx pada permukaan y = x memberi π alih-alih π√2. Latihan: periksa hasil permukaan y = 2x.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pita yang lebarnya sama dengan dx; keadaan itu hanya terjadi pada kurva mendatar.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 9 Subbab A untuk lebar pita miring. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2 Area of a Surface of Revolution. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Memakai dx pada luas permukaan, sehingga hasilnya hilang faktor akar dari turunannya.</p>

</details>

<details>
<summary><h3>E. Arah rotasi yang tidak memengaruhi hasil</h3></summary>

<p><strong>Catatan:</strong> Arah putar searah atau berlawanan jarum jam menghasilkan benda kongruen yang volumenya identik karena jari-jari selalu taknegatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan bahwa arah rotasi tidak memengaruhi volume, lalu membedakannya dari kesalahan yang benar-benar berpengaruh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arah putar tidak mengubah volume</li>
<li>Yang berpengaruh: letak sumbu dan daerah</li>
<li>Contoh dua arah pada daerah yang sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arah perputaran tidak mengubah volume maupun luas permukaan, karena benda yang terbentuk sama. Yang berpengaruh adalah letak sumbu putar dan bentuk daerahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan jarak ke sumbu putar ditulis dengan nilai jarak positif (kanan − kiri atau atas − bawah); tanda rotasi tidak masuk ke dalam ∫.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah y = √x pada [0, 4] diputar 360° searah maupun berlawanan arah jarum jam terhadap sumbu x sama-sama memberi V = π∫₀⁴ (√x)² dx = 8π. Latihan: cek volume y = 2x pada [0, 3] diputar terhadap sumbu x pada kedua arah (keduanya = 36π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas orientasi permukaan berarah; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab B untuk simetri rotasi. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arah putar mengubah volume, sehingga pekerjaan diulang tanpa manfaat.</p>

</details>

<details>
<summary><h3>F. Satuan yang tidak konsisten pada model nyata</h3></summary>

<p><strong>Catatan:</strong> Mencampurkan satuan sentimeter dan meter dalam satu integral merusak makna fisis hasil luas dan volume.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa konsistensi satuan pada model nyata, lalu menemukan sumber ketidaksesuaiannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satuan panjang dan satuan turunan luas</li>
<li>Contoh denah dengan satuan campuran</li>
<li>Pemeriksaan sebelum pelaporan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Model nyata sering mencampur satuan, misalnya panjang dalam meter dan lebar dalam sentimeter. Hasil integralnya hanya bermakna bila satuannya diseragamkan lebih dahulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversikan seluruh dimensi dan fungsi batas ke satu satuan dasar (misalnya meter) sebelum menyusun dan menghitung integral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat panjang 3 m dengan lebar 50 cm (= 0,5 m) berluas ∫₀³ 0,5 dx = 1,5 m², bukan ∫₀³ 50 dx = 150. Latihan: hitung volume balok panjang 2 m, lebar 40 cm, tinggi 25 cm dalam m³ (hasil = 0,2 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konversi satuan secara rinci; konversi mengikuti faktor baku.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 11 Subbab B dan Bab 12 Subbab D. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan sumbu dengan satuan berbeda, sehingga hasilnya keliru sebesar faktor konversi.</p>

</details>

<details>
<summary><h3>G. Kasus batas: kekeliruan yang saling menutupi</h3></summary>

<p><strong>Catatan:</strong> Dua kesalahan berlawanan (misalnya batas terlalu sempit dan jari-jari terlalu besar) dapat kebetulan memberi angka mirip sehingga lolos taksiran kasar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali dua kekeliruan yang saling menutupi, lalu memeriksa keduanya secara terpisah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh jari-jari salah dengan batas salah</li>
<li>Pemeriksaan terpisah setiap unsur</li>
<li>Bahaya hasil yang tampak wajar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua kekeliruan dapat saling menutupi sehingga hasilnya tampak wajar. Pemeriksaan terpisah pada setiap unsur, yaitu batas, jari-jari, dan metode, menemukan kekeliruan semacam itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan uji ganda: periksa batas, gambar irisan representatif, uji dimensi [L]³, dan uji skala k³ agar kesalahan ganda tidak saling menutupi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume V = π∫₀³ x² dx = 9π dengan kesalahan ganda V_salah = π∫₀¹ (3√3·x)² dx = 9π memberi angka sama meski batas dan fungsi keliru. Latihan: tunjukkan mengapa cek batas di x = 3 membongkarnya (9 ≠ 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemeriksaan otomatis; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 menuju latihan pemilihan metode. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil karena angkanya tampak wajar, tanpa memeriksa unsur-unsurnya secara terpisah.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Latihan Memilih Cakram, Cincin, Selimut, atau Penampang</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan pemilihan metode pada bentuk-bentuk yang mirip. Yang dilatih bukan perhitungan panjang, melainkan ketepatan memilih alat sebelum menghitung.</p>

<details>
<summary><h3>A. Empat bentuk yang mirip dan metodenya</h3></summary>

<p><strong>Catatan:</strong> Latihan membandingkan empat daerah mirip dengan sumbu putar berbeda menguji ketepatan memilih cakram, cincin, selimut, atau penampang dalam satu langkah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memilih metode untuk empat daerah yang mirip, lalu menuliskan alasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah yang menyentuh sumbu dan yang berlubang</li>
<li>Potongan tegak lurus dan potongan sejajar</li>
<li>Contoh empat daerah pada sumbu yang sama</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat daerah yang mirip dapat menuntut metode berbeda karena letaknya terhadap sumbu dan arah potongannya. Alasannya ditulis bersama pilihan metodenya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap pasangan daerah dan sumbu, tentukan arah irisan termudah (dx vs dy), cocokkan ke V = π∫(R² − r²), 2π∫rh, atau ∫A, lalu hitung nilainya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kuadran I: y = x di [0, 1] terhadap sumbu x memakai cakram V = π/3; antara y = x dan y = x² terhadap sumbu x memakai cincin V = 2π/15; yang sama terhadap sumbu y memakai selimut V = π/6; alasnya berpenampang persegi memakai V = 1/30. Latihan: hitung volume antara y = x² dan y = 4 − x² pada [0, √2] terhadap sumbu y (selimut, hasil = 4π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak memuat kunci jawaban terpisah; alasan pemilihan menjadi bagian penilaiannya.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 6 Subbab B sebagai latihan terapan pemilihan metode. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Memilih metode dari bentuk rumusnya, bukan dari letak daerah dan arah potongannya.</p>

</details>

<details>
<summary><h3>B. Daerah yang memerlukan penampang melintang</h3></summary>

<p><strong>Catatan:</strong> Latihan soal berpenampang non-putar melatih penyusunan A(x) = k·w(x)² dari geometri alas dan bentuk irisan tanpa memaksakan faktor π.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali soal yang menuntut penampang melintang, lalu menyusun luas penampangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk penampang disebutkan pada soal</li>
<li>Alas bebas dan bukan hasil putaran</li>
<li>Contoh alas lingkaran dengan penampang persegi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal dengan bentuk penampang yang disebutkan menuntut metode penampang melintang, bukan metode benda putar. Penentuan luas penampangnya menjadi inti pekerjaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan lebar alas w = f − g, pilih rumus penampang (persegi w², segitiga sama sisi (√3/4)w², setengah lingkaran (π/8)w²), lalu integralkan V = ∫ₐᵇ A dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: alas lingkaran x² + y² ≤ 4 dengan penampang persegi tegak lurus sumbu x memiliki sisi w(x) = 2√(4 − x²), sehingga A(x) = 4(4 − x²) dan V = ∫₋₂² 4(4 − x²) dx = 128/3 ≈ 42,67. Latihan: hitung volume jika penampangnya segitiga sama sisi pada alas yang sama (hasil = 32√3/3 ≈ 18,48).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penampang yang berubah bentuk sepanjang alas; bentuk itu jarang dan di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5 Subbab B–C untuk latihan penampang. Sumber: Boelkins dkk., <em>Active Calculus</em> 2e (2025), §6.2 Using Definite Integrals to Find Volume. Pembanding: Hughes-Hallett dkk., <em>Calculus</em> 7e (2017), §8.2 Applications to Geometry.</p>
<h4>Kesalahan umum</h4>
<p>Memakai metode benda putar pada soal penampang, sehingga unsur jari-jarinya tidak relevan.</p>

</details>

<details>
<summary><h3>C. Latihan dengan satu daerah dan dua sumbu</h3></summary>

<p><strong>Catatan:</strong> Memutar satu daerah yang sama terhadap dua sumbu berbeda membuktikan bagaimana pilihan metode bergeser antara cakram/cincin dan selimut.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung volume satu daerah terhadap dua sumbu berbeda, lalu membandingkan hasilnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sumbu putar berbeda memberi benda berbeda</li>
<li>Metode yang sesuai untuk setiap sumbu</li>
<li>Contoh daerah antara y = x² dan y = 1</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satu daerah yang diputar terhadap sumbu berbeda menghasilkan benda yang berbeda. Perbandingan itu memperlihatkan bahwa sumbu putar adalah bagian dari soal, bukan pilihan bebas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pertahankan daerah yang sama, tulis integral pertama (sumbu x: cakram/cincin dx), lalu tulis integral kedua (sumbu y: selimut dx) dan bandingkan nilainya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah antara y = x² dan y = 1 pada [−1, 1] diputar terhadap sumbu x memakai cincin V = π∫₋₁¹ (1 − x⁴) dx = 8π/5, sedangkan bagian kuadran I [0, 1] diputar terhadap sumbu y memakai selimut V = 2π∫₀¹ x(1 − x²) dx = π/2. Latihan: hitung volume daerah [−1, 1] yang sama diputar terhadap y = 2 (cincin, hasil = 56π/15).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas hasil numerik kedua volume; yang ditekankan adalah pemilihan metode.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan Bab 6 Subbab D. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kedua sumbu memberi volume yang sama, sehingga salah satu hasilnya tidak diperiksa.</p>

</details>

<details>
<summary><h3>D. Latihan membaca soal cerita</h3></summary>

<p><strong>Catatan:</strong> Soal cerita diterjemahkan menjadi integral dengan menetapkan sistem koordinat, sumbu putar, dan batas terlebih dahulu sebelum memilih rumus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menerjemahkan soal cerita menjadi model integral, lalu memilih metodenya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kata kunci pada soal cerita</li>
<li>Penetapan sumbu dan batas dari cerita</li>
<li>Contoh tangki dan galian</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal cerita menuntut penerjemahan kata kunci menjadi model: benda apa yang dibentuk, sumbu mana yang menjadi acuan, dan batas mana yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ekstrak kurva profil, sumbu simetri/acuan, dan selang batas dari narasi; nyatakan apakah irisan sejajar atau tegak lurus sumbu, lalu hitung integralnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki parabola y = x² pada [0, 2] diputar terhadap sumbu y berkapasitas V = π∫₀⁴ y dy = 8π ≈ 25,13 m³ (cakram dy) atau V = 2π∫₀² x(4 − x²) dx = 8π (selimut dx). Latihan: hitung volume jika tangki dibatasi y = x² dan y = 9 diputar terhadap sumbu y (hasil = 81π/2 ≈ 127,23 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas soal cerita yang datanya tidak lengkap; bentuk itu memerlukan asumsi yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 12 Subbab C untuk membaca soal cerita. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan sumbu tanpa dasar pada cerita, sehingga modelnya tidak sesuai benda yang dimaksud.</p>

</details>

<details>
<summary><h3>E. Kasus batas: soal yang menyebut metode tertentu</h3></summary>

<p><strong>Catatan:</strong> Jika soal menuntut satu metode tertentu pada daerah yang berpotongan atau melintasi sumbu, pemecahan subselang wajib dilakukan agar rumus tetap sah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani soal yang menyebut metode tertentu, lalu memeriksa apakah metodenya memang berlaku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permintaan metode pada soal</li>
<li>Pemeriksaan keberlakuan metode itu</li>
<li>Contoh permintaan selimut pada daerah berlubang</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Soal kadang menyebut metode tertentu. Metode itu tetap harus diperiksa keberlakuannya, karena permintaan pada soal tidak menjamin modelnya sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek apakah metode yang diminta memaksa pemecahan titik potong atau invers fungsi; pecah integral menjadi Σ∫ₐᶜ + ∫ᶜᵇ bila kurva berganti posisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah di antara y = x dan y = x² pada [0, 2] jika dipaksa memakai selimut terhadap sumbu y harus dipecah di x = 1: V = 2π∫₀¹ x(x − x²) dx + 2π∫₁² x(x² − x) dx = π/6 + 17π/6 = 3π. Latihan: hitung volume [0, 2] yang sama terhadap sumbu x dengan cincin terpecah (hasil = 2π/15 + 58π/15 = 4π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas penilaian soal yang keliru; yang dilatih adalah kejujuran memeriksa keberlakuan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 menuju aplikasi perancangan terpadu. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengerjakan metode yang diminta tanpa memeriksa apakah metode itu berlaku pada daerahnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Terpadu dalam Satu Masalah Perancangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan luas, volume, panjang busur, dan luas permukaan dalam satu masalah perancangan. Setiap besaran dihitung dengan alatnya sendiri, lalu hasilnya ditafsirkan bersama.</p>

<details>
<summary><h3>A. Menetapkan besaran yang diperlukan</h3></summary>

<p><strong>Catatan:</strong> Satu proyek perancangan wadah menuntut pemisahan jelas antara volume (kapasitas), luas permukaan (bahan), dan panjang busur (garis jahitan/rusuk).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menetapkan besaran yang diperlukan pada masalah perancangan, lalu memilih alat untuk masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daftar besaran: luas, volume, panjang, permukaan</li>
<li>Pemetaan besaran ke alat integral</li>
<li>Contoh wadah berbentuk kerucut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah perancangan menuntut daftar besaran lebih dahulu, baru pemilihan alat. Tanpa daftar itu, pekerjaan cenderung menghitung besaran yang tidak diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Petakan setiap kebutuhan desain ke integralnya: kapasitas → V = π∫R² dx, bahan dinding → S = 2π∫r ds, dan panjang sambungan → L = ∫ ds.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: wadah silinder r = 1 m, tinggi 2 m tanpa tutup memiliki kapasitas V = π∫₀² 1² dy = 2π ≈ 6,28 m³, bahan S = 2π(1)(2) + π(1)² = 5π ≈ 15,71 m², dan keliling bibir L = 2π ≈ 6,28 m. Latihan: hitung V, S tanpa tutup, dan L bibir untuk r = 2 m, tinggi 3 m (V = 12π m³, S = 16π m², L = 4π m).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi biaya; bentuk itu menjadi bahan buku lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 6, Bab 7, dan Bab 9 untuk memetakan besaran desain sebelum tinjauan Bab 19 Subbab A. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.1–8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung volume padahal yang diperlukan luas permukaan untuk bahan, sehingga pekerjaan tidak berguna.</p>

</details>

<details>
<summary><h3>B. Menghitung volume isi wadah</h3></summary>

<p><strong>Catatan:</strong> Kapasitas wadah benda putar dihitung dari profil dalam kurva menggunakan metode cakram atau selimut terhadap sumbu simetrinya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung volume isi wadah pada masalah perancangan, lalu memeriksa hasilnya dengan uji skala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metode cakram atau cincin sesuai bentuk</li>
<li>Uji skala sebagai pemeriksaan</li>
<li>Contoh wadah berbentuk dua kerucut terpancung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume isi wadah dihitung dengan metode yang sesuai bentuknya. Uji skala dipakai untuk memeriksa apakah hasilnya berubah secara kubik ketika ukurannya diperbesar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun V = π∫ₐᵇ [r(y)]² dy (atau 2π∫ r h dx), pastikan satuan seragam dalam meter, lalu konversikan ke liter jika dibutuhkan (×1.000).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: wadah kerucut terbalik berjari-jari atas 2 m dan tinggi 4 m (r(y) = y/2) memiliki isi V = π∫₀⁴ (y/2)² dy = 16π/3 ≈ 16,76 m³; jika digandakan k = 2 (r = 4, H = 8), V menjadi 8·(16π/3) = 128π/3 m³. Latihan: hitung kapasitas jika r_atas = 1 m, H = 3 m (hasil = π ≈ 3,14 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ketebalan dinding; bentuk itu diabaikan pada model sederhana.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 2 Subbab B dan Bab 12 Subbab C. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan isi tanpa memeriksa skalanya, sehingga kekeliruan pangkat tidak terdeteksi.</p>

</details>

<details>
<summary><h3>C. Menghitung bahan melalui luas permukaan</h3></summary>

<p><strong>Catatan:</strong> Luas bahan wadah menggabungkan luas permukaan selimut putar S = 2π∫ r ds dengan luas alas atau tutup yang benar-benar ada.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung bahan yang diperlukan melalui luas permukaan, lalu menambahkan bagian yang diperlukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas permukaan putar sebagai bahan</li>
<li>Bagian tambahan: tutup dan sambungan</li>
<li>Contoh wadah tanpa tutup</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahan wadah dihitung dari luas permukaan putarnya, ditambah bagian yang tidak termasuk putaran. Bagian tambahan itu harus disebut agar hasilnya tidak menyesatkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung S_selimut = 2π∫ₐᵇ r(y)√(1 + [r′(y)]²) dy, lalu tambahkan πr_alas² (dan πr_tutup² hanya bila wadah bertutup).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: wadah kerucut terbuka berjari-jari 3 m dan tinggi 4 m memiliki garis pelukis 5 m sehingga S_selimut = 2π∫₀⁴ (3y/4)·(5/4) dy = 15π ≈ 47,12 m². Latihan: tambahkan luas tutup datar berjari-jari 3 m pada wadah kerucut tertutup (S_total = 15π + 9π = 24π m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas toleransi pemotongan bahan; bentuk itu menjadi bahan pekerjaan teknik.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 9 Subbab B untuk kebutuhan bahan wadah. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2 Area of a Surface of Revolution. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan tutup atau sambungan, sehingga bahan yang dilaporkan terlalu sedikit.</p>

</details>

<details>
<summary><h3>D. Menghitung panjang garis pada permukaan</h3></summary>

<p><strong>Catatan:</strong> Panjang garis jahitan atau rangka pada dinding wadah benda putar dihitung langsung dengan rumus panjang busur profil pembentuknya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung panjang garis pada permukaan, lalu memakainya untuk keperluan jahitan atau potongan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang busur sebagai panjang garis</li>
<li>Garis miring pada permukaan putar</li>
<li>Contoh garis pelukis kerucut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang garis pada permukaan dihitung dengan rumus panjang busur bila garis itu berupa kurva pada permukaan. Untuk garis lurus pelukis, panjangnya dihitung langsung dari geometri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rumus: L = ∫ₐᵇ √(1 + [f′(x)]²) dx sepanjang profil sisi wadah; tambahkan panjang rusuk atau keliling bibir jika diminta panjang rangka total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: garis pelukis kerucut r = 3 m, tinggi 4 m memiliki f(x) = (4/3)x pada [0, 3] sehingga L = ∫₀³ √(1 + 16/9) dx = ∫₀³ (5/3) dx = 5 m. Latihan: hitung panjang garis pelukis kerucut r = 5 m, tinggi 12 m (hasil = 13 m).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas garis yang melilit permukaan; bentuk itu memerlukan perhitungan tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 Subbab B untuk panjang garis permukaan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1 Arc Length. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tinggi kerucut sebagai panjang garis pelukis, sehingga panjangnya terlalu pendek.</p>

</details>

<details>
<summary><h3>E. Menyusun laporan hasil perancangan</h3></summary>

<p><strong>Catatan:</strong> Laporan perancangan menyajikan hasil volume, luas bahan, panjang rusuk, satuan, serta asumsi ketebalan dinding dalam satu ringkasan terverifikasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun laporan hasil perancangan, lalu menyatakan asumsi dan ketelitian setiap besaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyajian besaran beserta satuannya</li>
<li>Pernyataan asumsi model</li>
<li>Contoh laporan singkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan perancangan menyajikan setiap besaran beserta satuannya, disertai asumsi model dan ketelitian hasilnya. Tanpa asumsi, angka pada laporan tidak dapat dinilai pembaca lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun tabel hasil V (m³ / L), S (m²), dan L (m), sertakan batas akurasi numerik serta asumsi dinding tipis sebelum diserahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kerucut berjari-jari 3 m dan tinggi 6 m melaporkan V = π∫₀⁶ (y/2)² dy = 18π ≈ 56,55 m³, S_selimut = 2π∫₀⁶ (y/2)(√5/2) dy = 9π√5 ≈ 63,22 m², dan garis pelukis L = 3√5 ≈ 6,71 m (asumsi dinding tipis). Latihan: susun tiga angka serupa untuk silinder r = 2 m, H = 5 m terbuka (V = 20π m³, S = 24π m², L = 5 m).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab B–D untuk menyusun laporan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.1–8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan angka tanpa satuan dan asumsi, sehingga hasilnya tidak dapat diperiksa.</p>

</details>

<details>
<summary><h3>F. Kasus batas: besaran yang saling bergantung</h3></summary>

<p><strong>Catatan:</strong> Mengubah satu parameter ukuran memengaruhi volume secara kubik atau kuadratik terhadap luas permukaan sehingga rasio V/S berubah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali besaran yang saling bergantung pada perancangan, lalu menjelaskan akibatnya pada keputusan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan ukuran memengaruhi beberapa besaran</li>
<li>Contoh tinggi yang menambah bahan dan isi sekaligus</li>
<li>Penjelasan tanpa optimasi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada perancangan, satu perubahan ukuran memengaruhi beberapa besaran sekaligus. Buku ini hanya menghitung besarannya, sedangkan pemilihan ukuran terbaik menjadi persoalan optimasi di buku lanjutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan V(H) dan S(H) sebagai fungsi parameter desain (misalnya tinggi H atau jari-jari R) untuk melihat laju perubahan rasio isi terhadap bahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tabung berjari-jari tetap R = 2 m dan tinggi H, menaikkan H dari 2 m ke 4 m menggandakan volume dari 8π menjadi 16π m³ (2×), sedangkan luas permukaan tertutup naik dari 16π menjadi 24π m² (1,5×). Latihan: cek perubahan V dan S bila R digandakan dari 1 ke 2 pada H = 3 tetap (V naik 4× dari 3π ke 12π, S_selimut naik 2× dari 6π ke 12π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi; bentuk itu menjadi bahan buku kalkulus lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 18 menuju tinjauan terpadu. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah satu ukuran tanpa memeriksa akibatnya pada besaran lain, sehingga laporannya tidak konsisten.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan Terpadu Luas, Volume, dan Panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alat buku menjadi satu pandangan. Yang dilatih adalah pembacaan bentuk, pemilihan alat, dan pemeriksaan hasil dalam satu alur.</p>

<details>
<summary><h3>A. Peta besaran dan alatnya</h3></summary>

<p><strong>Catatan:</strong> Peta terpadu menyandingkan empat rumus inti—luas (L¹·L¹), panjang (L¹), permukaan (L²), dan volume (L³)—beserta syarat pemakaiannya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memetakan setiap besaran geometri ke alat integralnya, lalu memakainya pada satu contoh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas, volume, panjang busur, dan luas permukaan</li>
<li>Alat untuk setiap besaran</li>
<li>Contoh satu daerah dengan empat besaran</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap besaran geometri memiliki alat integralnya sendiri. Peta besaran dan alat mencegah pemakaian rumus yang tidak sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cocokkan besaran sasaran: luas → ∫(f − g) dx atau ½∫r² dθ; panjang → ∫ds; permukaan → 2π∫r ds; volume → π∫(R² − r²) dx, 2π∫rh dx, atau ∫A(x) dx.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk garis y = x pada [0, 1] terhadap sumbu x, empat besarannya terukur lengkap: luas L = ∫₀¹ x dx = 1/2, volume cakram V = π∫₀¹ x² dx = π/3, panjang busur s = ∫₀¹ √2 dx = √2, dan luas permukaan S = 2π∫₀¹ x√2 dx = π√2. Latihan: hitung luas dan volume cakram terhadap sumbu x untuk y = 2x pada [0, 1] (L = 1, V = 4π/3).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas besaran lain di luar geometri; besaran fisis menjadi bahan Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 1–14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.3 &amp; §8.1–8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus volume untuk besaran luas, sehingga hasilnya tidak sesuai besaran yang diminta.</p>

</details>

<details>
<summary><h3>B. Pemeriksaan tiga tingkat</h3></summary>

<p><strong>Catatan:</strong> Pemeriksaan tiga tingkat—uji dimensi, uji tanda/batas, dan taksiran geometri—menangkap hampir seluruh kekeliruan sebelum hasil dipakai.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa hasil pada tiga tingkat, yaitu satuan, skala, dan kewajaran, lalu menyusun urutannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tingkat satuan, skala, dan kewajaran</li>
<li>Urutan dari cepat ke lambat</li>
<li>Contoh pemeriksaan volume</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemeriksaan hasil dilakukan bertingkat: satuan paling cepat, lalu skala, lalu kewajaran angka. Urutan itu menangkap sebagian besar kekeliruan dengan biaya kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan berurutan: (1) cek satuan [L]ⁿ, (2) pastikan integran ≥ 0 dan batas dari titik potong benar, (3) bandingkan dengan bangun pembatas sederhana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: V = π∫₀³ x dx = 9π/2 gagal di tingkat 1 karena berdimensi [L]², sedangkan V = π∫₀³ x² dx = 9π ≈ 28,27 berdimensi [L]³, positif, dan di bawah tabung pembatas 27π ≈ 84,82. Latihan: uji hasil luas permukaan S = 4π·3² = 36π pada bola r = 3 melalui tiga tingkat (dimensi [L]², positif, di bawah 6·6² = 216).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 13 Subbab A–E untuk pemeriksaan tiga tingkat. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa kewajaran angka lebih dahulu, sehingga kekeliruan satuan yang mudah terlewat.</p>

</details>

<details>
<summary><h3>C. Hubungan antar besaran pada satu benda</h3></summary>

<p><strong>Catatan:</strong> Pada satu benda putar, volume dan luas permukaan saling terikat lewat jari-jari dan kemiringan sehingga rasionya mengukur efisiensi bahan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan hubungan antar besaran pada satu benda, lalu memakainya sebagai pemeriksaan silang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas permukaan dan volume pada benda yang sama</li>
<li>Rasio sebagai pemeriksaan</li>
<li>Contoh tabung berjari-jari 2 m dan tinggi 5 m</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Besaran pada satu benda saling terkait, sehingga rasionya dapat dipakai sebagai pemeriksaan silang. Rasio yang janggal menandakan salah satu hasilnya keliru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung V dan S dari kurva profil yang sama, lalu evaluasi rasio V/S (berdimensi [L]) untuk memeriksa kewajaran proporsi benda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung r = 3 m, tinggi 4 m memiliki V = 36π m³ dan S_total = 2π(3)(4) + 2π(3²) = 42π m², sehingga V/S = 6/7 ≈ 0,857 m. Latihan: hitung rasio V/S untuk bola berjari-jari R = 3 m (V = 36π, S = 36π, rasio = 1 m).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas rasio untuk benda yang tidak sebangun; rasio itu bergantung pada ukurannya.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A dan B untuk hubungan antar besaran. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan rasio dua benda berbeda, sehingga selisihnya tidak bermakna.</p>

</details>

<details>
<summary><h3>D. Kesalahan yang paling mahal dan penangkalnya</h3></summary>

<p><strong>Catatan:</strong> Salah mengukur jari-jari dari sumbu koordinat alih-alih sumbu putar yang digeser adalah kekeliruan paling mahal karena merusak seluruh integran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu mengenali kekeliruan yang paling mahal, lalu menyebutkan penangkalnya masing-masing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas salah, jari-jari salah, dan lebar pita salah</li>
<li>Penangkal: gambar, uji ujung, dan pemeriksaan satuan</li>
<li>Contoh pekerjaan yang berputar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kekeliruan pada batas, jari-jari, dan lebar pita paling mahal karena mengubah hasil secara menyeluruh. Penangkalnya adalah gambar daerah, uji nilai di ujung, dan pemeriksaan satuan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai garis sumbu putar y = k atau x = k secara eksplisit pada sketsa, tulis rumus jarak |kurva − k| sebelum mengkuadratkan, lalu uji di satu titik ujung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah 0 ≤ y ≤ 1 pada [0, 2] diputar terhadap y = 3 berjari-jari luar R = 3 dan dalam r = 2, sehingga V = π∫₀² (3² − 2²) dx = 10π; kesalahan mengukur dari sumbu x memberi π∫₀² 1² dx = 2π (meleset 5 kali). Latihan: hitung volume daerah yang sama diputar terhadap y = −1 (R = 2, r = 1, hasil = 6π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas daftar lengkap kekeliruan; daftar itu sudah ada pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 16 Subbab B untuk penangkal kesalahan utama. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2–6.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2–2.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengulang perhitungan tanpa memperbaiki sumber kekeliruannya, sehingga hasilnya tetap salah.</p>

</details>

<details>
<summary><h3>E. Meninjau kembali daerah yang tampak sederhana</h3></summary>

<p><strong>Catatan:</strong> Daerah yang tampak sederhana sering menyembunyikan perpotongan kurva atau batas tak mulus yang menuntut pemecahan integral.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu meninjau kembali daerah sederhana, lalu menemukan hal yang terlewat pada pandangan pertama.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Contoh daerah di bawah y = x³ yang memotong sumbu pada [−1, 1]</li>
<li>Peran titik potong yang berimpit dengan batas</li>
<li>Pemeriksaan ulang yang menghasilkan koreksi</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daerah yang tampak sederhana sering menyimpan titik potong yang berimpit dengan batas atau perubahan posisi kurva. Peninjauan ulang dengan pertanyaan yang tepat menemukan hal itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan f(x) = g(x) pada seluruh selang tertutup [a, b] dan periksa kekontinuan f′ sebelum mengintegralkan satu rumus tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: daerah antara kurva y = x³ dan sumbu x pada [−1, 1] memotong sumbu di x = 0 dan berganti tanda, sehingga integral langsung memberi ∫₋₁¹ x³ dx = 0, padahal luas sebenarnya ∫₋₁⁰ (−x³) dx + ∫₀¹ x³ dx = 1/2. Latihan: tinjau luas antara y = x² dan y = x pada [0, 1] (hasil = 1/6).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas peninjauan melalui grafik berskala; gambar hanya alat bantu.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 1 Subbab C dan Bab 3 Subbab D. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.1–6.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.1–2.2.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil pandangan pertama tanpa meninjau letak titik potongnya.</p>

</details>

<details>
<summary><h3>F. Kasus batas: benda yang volumenya nol</h3></summary>

<p><strong>Catatan:</strong> Kurva tanpa luas daerah (sebuah segmen garis) menghasilkan volume 0 saat diputar, tetapi tetap memiliki panjang busur dan luas permukaan tak nol.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menjelaskan bagaimana benda putar dapat bervolume nol, lalu memeriksa model yang memberinya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah yang lebarnya nol</li>
<li>Kesalahan model yang menghasilkan volume nol</li>
<li>Contoh batas yang berimpit</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume nol muncul bila daerahnya tidak memiliki lebar atau bila batas integralnya berimpit. Hasil semacam itu hampir selalu menandakan kekeliruan model, bukan benda yang benar-benar kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bedakan benda padat (memiliki volume V &gt; 0 dan permukaan S &gt; 0) dari cangkang tipis atau kurva (V = 0, namun S = 2π∫ r ds &gt; 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ruas garis y = x pada [0, 2] yang diputar terhadap sumbu x membentuk cangkang kerucut bervolume V = 0, tetapi berluas permukaan S = 2π∫₀² x√2 dx = 4π√2 ≈ 17,77. Latihan: hitung luas permukaan cangkang dari y = 3 pada [0, 4] diputar terhadap sumbu x (V = 0, S = 24π).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas benda yang memang kosong; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 19 menuju studi kasus. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2 Area of a Surface of Revolution. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan volume nol sebagai hasil sah tanpa memeriksa batas dan lebar daerahnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Proyek Perancangan Benda Putar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup buku dengan satu proyek utuh. Proyek dimulai dari gambar penampang, dilanjutkan dengan pemilihan alat, dan ditutup dengan laporan besaran beserta pemeriksaannya.</p>

<details>
<summary><h3>A. Kasus 1: wadah berbentuk cekung</h3></summary>

<p><strong>Catatan:</strong> Kasus wadah cekung y = x² memadukan perhitungan volume cakram dan luas permukaan paraboloida putar dalam satu proyek utuh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu merancang wadah cekung sederhana, lalu menghitung isi dan bahannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penampang sebagai y = x² pada selang terbatas</li>
<li>Volume isi melalui cakram</li>
<li>Bahan melalui luas permukaan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penampang cekung dinyatakan sebagai fungsi sederhana, sehingga volume isinya dihitung dengan cakram. Bahannya dihitung dari luas permukaan yang dibentuk kurva itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung volume dari V = π∫₀ᴴ [r(y)]² dy dan luas bahan dari S = 2π∫₀ᴴ r(y)√(1 + [r′(y)]²) dy, lalu cek terhadap tabung pembatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: wadah y = x² dengan x ∈ [0, 1] (tinggi 1 m) diputar terhadap sumbu y memiliki V = π∫₀¹ y dy = π/2 ≈ 1,57 m³ dan luas permukaan S = 2π∫₀¹ x√(1 + 4x²) dx = π(5√5 − 1)/6 ≈ 5,33 m². Latihan: hitung volume dan luas permukaan untuk tinggi 4 m (x ∈ [0, 2]: V = 8π m³, S = π(17√17 − 1)/6 ≈ 36,18 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas ketebalan bahan; bentuk itu diabaikan pada model sederhana.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 18 Subbab B–C untuk studi kasus pertama. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung bahan dari volume, sehingga satuannya tidak sesuai.</p>

</details>

<details>
<summary><h3>B. Kasus 2: tangki dengan penampang berubah</h3></summary>

<p><strong>Catatan:</strong> Kasus tangki berpenampang berubah menuntut penurunan r(y) dari geometri wadah serta uji pengisian parsial hingga ketinggian h.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu merancang tangki dengan penampang berubah, lalu menghitung isi dan tinggi isi tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jari-jari sebagai fungsi ketinggian</li>
<li>Isi penuh dan isi sebagian</li>
<li>Pemeriksaan melalui uji skala</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tangki dengan penampang berubah menuntut jari-jari sebagai fungsi ketinggian. Isi sebagian dihitung dengan batas integral yang disesuaikan, dan hasilnya diperiksa melalui uji skala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan jari-jari r(y) pada ketinggian y ∈ [0, H], integralkan V(h) = π∫₀ʰ [r(y)]² dy, dan periksa bahwa V(H) lebih kecil dari tabung pembatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tangki kerucut terpancung berjari-jari r(y) = 1 + y/4 pada y ∈ [0, 4] berisi penuh V(4) = π∫₀⁴ (1 + y/4)² dy = 28π/3 ≈ 29,32 m³ dan terisi separuh tinggi (h = 2) sebanyak V(2) = π∫₀² (1 + y/4)² dy = 19π/6 ≈ 9,95 m³. Latihan: hitung isi jika terisi sampai h = 3 m (hasil = 93π/16 ≈ 18,26 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bentuk tangki yang tidak dapat dinyatakan fungsi tunggal; bentuk itu dipecah lebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 12 Subbab C dan F untuk kasus kedua. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap isi sebagian sebanding dengan tinggi isi, sehingga hasilnya terlalu besar.</p>

</details>

<details>
<summary><h3>C. Kasus 3: lengkung jembatan dan panjang bahannya</h3></summary>

<p><strong>Catatan:</strong> Kasus lengkung jembatan menghubungkan integral panjang busur tak elementer dengan pendekatan numerik Simpson atau titik tengah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu merancang lengkung jembatan sederhana, lalu menghitung panjang bahannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penampang lengkung sebagai parabola</li>
<li>Panjang busur sebagai panjang bahan</li>
<li>Pendekatan numerik bila perlu</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lengkung jembatan dinyatakan sebagai fungsi, sehingga panjang bahannya dihitung dengan rumus panjang busur. Bila integralnya tidak tertutup, taksiran numerik dipakai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun L = ∫ₐᵇ √(1 + [f′(x)]²) dx dari profil lengkung y = f(x), lalu taksir dengan aturan Simpson Sₙ atau titik tengah Mₙ bila integrannya tak elementer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lengkung y = 4 − x² pada [−2, 2] memiliki panjang sekitar 9,2936 satuan. Latihan: hitung panjang lengkung y = 9 − x² pada [−3, 3].</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas beban dan kekuatan bahan; bentuk itu menjadi bahan teknik sipil.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 Subbab B dan Bab 14 Subbab C untuk lengkung jembatan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §7.7 &amp; §8.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 &amp; §3.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai lebar mendatar sebagai panjang bahan, sehingga bahannya terlalu pendek.</p>

</details>

<details>
<summary><h3>D. Kasus 4: pelat berpenampang berubah</h3></summary>

<p><strong>Catatan:</strong> Kasus pelat berpenampang berubah menerapkan rumus penampang melintang V = ∫ₐᵇ A(x) dx di luar keluarga benda putar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu merancang pelat dengan penampang berubah, lalu menghitung volumenya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Luas penampang sebagai fungsi posisi</li>
<li>Alas berbentuk daerah sederhana</li>
<li>Pemeriksaan melalui kubikasi kasar</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pelat dengan penampang berubah dihitung dengan menjumlahkan luas penampang. Kubikasi kasar dari balok pembatas dipakai untuk memeriksa hasilnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan lebar atau tebal pelat w(x) pada posisi x, tulis luas penampang A(x), lalu integralkan V = ∫ₐᵇ A(x) dx dan cek dengan balok pembatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pelat beralas [0, 2] dengan lebar tetap 2 m dan tebal menyusut linear t(x) = 0,4 − 0,1x m memiliki A(x) = 2(0,4 − 0,1x), sehingga V = ∫₀² (0,8 − 0,2x) dx = 1,2 m³ (di bawah balok pembatas 2·2·0,4 = 1,6 m³). Latihan: hitung volume jika lebarnya ikut menyusut w(x) = 2 − 0,5x dengan tebal tetap 0,4 m (hasil = 1,2 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pelat yang penampangnya berubah dua arah; bentuk itu menjadi bahan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 5 Subbab B untuk kasus keempat. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Memakai luas penampang terbesar untuk seluruh panjang, sehingga volumenya terlalu besar.</p>

</details>

<details>
<summary><h3>E. Menyusun laporan proyek</h3></summary>

<p><strong>Catatan:</strong> Laporan proyek merangkum seluruh besaran terhitung, metode verifikasi, dan batasan asumsi fisik setiap kasus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menyusun laporan proyek lengkap, lalu menyatakan asumsi dan hasil pemeriksaan setiap besaran.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daftar besaran, satuan, dan asumsi</li>
<li>Hasil pemeriksaan satuan dan skala</li>
<li>Contoh laporan singkat</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Laporan proyek memuat daftar besaran, satuannya, asumsi modelnya, dan hasil pemeriksaan. Kelengkapan itu membuat laporan dapat diperiksa ulang oleh pembaca lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gabungkan hasil V, S, dan L setiap kasus dengan uji dimensi, uji pembatas, serta catatan galat numerik apabila memakai Mₙ atau Sₙ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: laporan ringkas kasus wadah cekung (20A) mencantumkan V = 1,57 m³, S = 5,33 m², rasio V/S = 0,295 m, dan status lolos uji dimensi [L]³ dan [L]². Latihan: susun baris ringkasan untuk kasus jembatan (20C) dengan bentang 20 m, tinggi 4 m, dan panjang busur S₄ ≈ 21,96 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 18 Subbab E untuk pelaporan proyek. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.1–8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan hasil tanpa pemeriksaan, sehingga kekeliruan yang sebenarnya mudah ditangkap tetap lolos.</p>

</details>

<details>
<summary><h3>F. Kasus batas: proyek yang berakhir dengan perubahan model</h3></summary>

<p><strong>Catatan:</strong> Jika profil benda ternyata melintasi sumbu putar atau tidak simetris radial, model harus diganti sebelum perhitungan dilanjutkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menutup proyek yang berakhir dengan perubahan model, lalu menjelaskan alasan perubahannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model awal yang gagal uji</li>
<li>Perubahan model dan akibatnya pada hasil</li>
<li>Penutupan proyek yang jujur</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian proyek berakhir dengan perubahan model karena model awal gagal pada pemeriksaan. Perubahan itu dinyatakan beserta akibatnya pada besaran yang sudah dihitung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa tanda jari-jari r(x) terhadap sumbu putar pada seluruh [a, b]; bila r(x) berganti tanda atau tidak simetris, batasi selang atau alihkan ke integral lipat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: profil tangki y = x² − 1 pada [0, 2] memotong sumbu putar y = 0 di x = 1, sehingga sumbu putar atau fungsi profil digeser menjadi y = x² + 1 agar tidak menembus sumbu. Latihan: periksa mengapa model volume V = π∫₀² (x + 1) dx = 4π gagal uji dimensi ([L]²) lalu perbaiki menjadi cakram V = π∫₀² (x + 1)² dx = 26π/3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemilihan model terbaik; bentuk itu menjadi bahan cabang Statistika.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 20 menuju latihan bangun gabungan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §15.1. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2.</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan model yang gagal uji agar hasil lama tetap dipakai, sehingga laporannya menyesatkan.</p>

</details>

</details>

<details>
<summary><h2>Bab 21: Latihan Terpadu Bangun Gabungan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memakai seluruh alat buku pada bangun yang tersusun dari beberapa bagian. Setiap bagian dihitung dengan alatnya sendiri, lalu hasilnya digabungkan dan diperiksa bersama.</p>

<details>
<summary><h3>A. Membaca bangun gabungan sebagai beberapa bagian</h3></summary>

<p><strong>Catatan:</strong> Bangun gabungan diurai menjadi komponen-komponen elementer (tabung, kerucut, bola, atau prisma) di titik sambungannya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memecah bangun gabungan menjadi bagian yang masing-masing dapat dihitung, lalu menetapkan alat setiap bagian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas antarbagian sebagai titik pemecah</li>
<li>Alat setiap bagian ditetapkan terpisah</li>
<li>Contoh bangun berbentuk tabung dengan kerucut di atasnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bangun gabungan dipecah pada batas antarbagian, dan setiap bagian memakai alatnya sendiri. Pemecahan itu mencegah pemaksaan satu rumus pada seluruh bangun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan bidang atau garis batas sambungan antarbagian, tetapkan metode paling ringkas untuk tiap komponen, lalu susun daftar integral atau rumusnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silo berbadan silinder r = 2 m, tinggi 5 m dan beratap kerucut tinggi 3 m dipecah menjadi silinder pada y ∈ [0, 5] (r = 2) dan kerucut pada y ∈ [5, 8] (r(y) = 2(8 − y)/3). Latihan: pecah tangki kapsul berjari-jari 1 m dan panjang silinder tengah 4 m (satu silinder + dua setengah bola).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bangun dengan bagian yang saling menembus; bentuk itu di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 6 Subbab C untuk dekomposisi bangun gabungan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Memakai satu rumus pada seluruh bangun gabungan, sehingga salah satu bagian terhitung keliru.</p>

</details>

<details>
<summary><h3>B. Volume bangun gabungan</h3></summary>

<p><strong>Catatan:</strong> Volume bangun gabungan bersifat aditif: total volume adalah jumlah volume masing-masing komponen tanpa pengurangan bidang sambungan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung volume bangun gabungan, lalu memastikan tidak ada bagian yang terhitung dua kali.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penjumlahan volume bagian</li>
<li>Pemeriksaan pada batas antarbagian</li>
<li>Contoh tabung dengan kerucut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Volume bangun gabungan adalah jumlah volume bagiannya. Pemeriksaan pada batas antarbagian memastikan tidak ada bagian yang terhitung dua kali atau terlewat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Vᵢ = ∫ Aᵢ(y) dy untuk tiap komponen pada subselangnya, lalu jumlahkan V_total = Σ Vᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: tabung r = 1 m, tinggi 3 m dengan kerucut setinggi 2 m di atasnya bervolume V = π∫₀³ 1² dy + π∫₀² (y/2)² dy = 3π + 2π/3 = 11π/3 ≈ 11,52 m³. Latihan: hitung volume kapsul r = 1 m dengan badan silinder panjang 4 m (hasil = 4π + 4π/3 = 16π/3 ≈ 16,76 m³).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bagian yang bertumpang tindih; bentuk itu memerlukan pengurangan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Subbab A untuk volume gabungan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 Volumes. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 Determining Volumes by Slicing.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan bagian tanpa memeriksa batasnya, sehingga bagian yang berimpit terhitung dua kali.</p>

</details>

<details>
<summary><h3>C. Luas permukaan bangun gabungan</h3></summary>

<p><strong>Catatan:</strong> Luas permukaan bangun gabungan hanya menjumlahkan sisi luar yang terbuka; bidang sambungan internal harus dikeluarkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung luas permukaan bangun gabungan, lalu mengecualikan bidang yang saling menempel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permukaan luar saja yang dihitung</li>
<li>Bidang tempel sebagai pengurang</li>
<li>Contoh tabung dengan kerucut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Luas permukaan bangun gabungan hanya menghitung permukaan luar. Bidang tempat dua bagian menempel tidak termasuk, dan pengurangan itu harus dilakukan secara sadar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung S_luar tiap komponen menggunakan S = 2π∫ r ds, jangan masukkan luas penampang bidang sambungan antara dua bagian, lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tabung r = 1 m, tinggi 3 m yang disambung kerucut r = 1 m, tinggi 2 m (garis pelukis √5 m), luas permukaan luarnya tanpa alas bawah adalah S_selimut_tabung + S_selimut_kerucut = 2π(1)(3) + π(1)(√5) = (6 + √5)π ≈ 25,87 m² (dua lingkaran sambungan π·1² tidak dihitung). Latihan: tambahkan luas alas bawah tabung jika benda berdiri bebas (hasil = (7 + √5)π ≈ 29,02 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas sambungan yang tidak rapat; bentuk itu menjadi bahan pekerjaan teknik.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 9 Subbab B untuk permukaan bangun gabungan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.2 Area of a Surface of Revolution. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan seluruh permukaan bagian, sehingga bidang tempel terhitung sebagai permukaan luar.</p>

</details>

<details>
<summary><h3>D. Panjang garis pada bangun gabungan</h3></summary>

<p><strong>Catatan:</strong> Panjang garis lintasan yang melintasi beberapa bagian bangun gabungan dihitung dengan menjumlahkan panjang busur di tiap bagian.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menghitung panjang garis pada bangun gabungan, lalu memecahnya menurut bagian yang dilalui.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis yang melintasi beberapa bagian</li>
<li>Pemecahan menurut batas bagian</li>
<li>Contoh garis pelukis kerucut dan sisi tabung</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis pada bangun gabungan dipecah menurut bagian yang dilaluinya. Setiap bagian dihitung dengan alatnya sendiri, dan hasilnya dijumlahkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Lᵢ = ∫ √(1 + [fᵢ′(x)]²) dx pada setiap segmen kurva yang mulus, lalu jumlahkan L_total = Σ Lᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: lintasan yang menuruni sisi kerucut r = 1 m, tinggi 2 m lalu menyusuri sisi tabung tinggi 3 m berpanjang L = √(1² + 2²) + 3 = √5 + 3 ≈ 5,236 m. Latihan: hitung panjang lintasan jika kerucut memiliki r = 3 m, tinggi 4 m dan tabung setinggi 5 m (hasil = 5 + 5 = 10 m).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas garis yang melilit permukaan; bentuk itu memerlukan perhitungan tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 7 Subbab B dan F untuk garis gabungan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §8.1 Arc Length. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.4 Arc Length of a Curve and Surface Area.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung garis lurus tanpa memecahnya, sehingga bagian yang melengkung terlewat.</p>

</details>

<details>
<summary><h3>E. Pemeriksaan hasil bangun gabungan</h3></summary>

<p><strong>Catatan:</strong> Pemeriksaan bangun gabungan memverifikasi aditivitas volume, pengeluaran bidang sambungan pada luas permukaan, serta pembatas luarnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu memeriksa hasil bangun gabungan melalui uji skala dan kubikasi kasar, lalu menafsirkan selisihnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji skala pada seluruh bangun</li>
<li>Kubikasi kasar dari balok pembatas</li>
<li>Contoh tabung dengan kerucut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hasil bangun gabungan diperiksa dengan uji skala dan kubikasi kasar. Kedua pemeriksaan itu menangkap kekeliruan yang berasal dari satu bagian saja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa V_total = Σ Vᵢ berdimensi [L]³, S_total &lt; Σ S_komponen_terpisah berdimensi [L]², dan kedua nilai lebih kecil dari pembatas luarnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume 11,52 m³ untuk tabung (tinggi 3 m) dan kerucut (tinggi 2 m) berjari-jari 1 m masih di bawah tabung pembatas berjari-jari 1 m dan tinggi total 5 m yang bervolume 5π ≈ 15,71 m³. Latihan: periksa hasil untuk tabung berjari-jari 2 m dengan kerucut setinggi 3 m.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.</p>
<h4>Keterkaitan</h4>
<p>Memakai Bab 13 Subbab A–E dan Bab 19 Subbab B. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.1–8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil yang melebihi balok pembatasnya tanpa memeriksa bagian yang keliru.</p>

</details>

<details>
<summary><h3>F. Kasus batas: bangun gabungan yang sebagian permukaannya tertutup</h3></summary>

<p><strong>Catatan:</strong> Bagian alas yang menempel di lantai atau dinding dikecualikan dari luas permukaan luar meskipun tetap berkontribusi pada volume.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mampu menangani bangun gabungan yang sebagian permukaannya tertutup, lalu menyatakan bagian yang tidak dihitung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Permukaan yang menempel pada bidang lain</li>
<li>Pernyataan batas pada laporan</li>
<li>Contoh bangun yang berdiri di atas alas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebagian permukaan bangun gabungan dapat tertutup oleh bidang lain, misalnya alas lantai. Bagian itu dinyatakan tidak dihitung, dan pernyataannya masuk ke laporan hasil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi permukaan yang tertutup oleh bidang tumpuan, kurangi luas bagian tersebut dari S_total = Σ Sᵢ, sambil tetap mempertahankan volume penuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: silo tabung r = 2 m, tinggi 5 m beratap kerucut tinggi 3 m (garis pelukis √13 m) yang berdiri di atas lantai beton memiliki luas permukaan luar terpapar S = 2π(2)(5) + π(2)√13 = (20 + 2√13)π ≈ 85,49 m² (alas bawah 4π m² dan sambungan tidak dihitung). Latihan: hitung pengurangan luas jika bangun berupa kubus bersisi 3 m yang menempel lantai di satu sisi (S_luar = 5·9 = 45 m²).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bangun yang tertanam sebagian; bentuk itu memerlukan perhitungan bagian yang tersembunyi.</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 13 sebagai rangkuman akhir aplikasi integral geometri. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> (2021), §6.2 &amp; §8.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 2</em> (2016), §2.2 &amp; §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung seluruh permukaan tanpa mengecualikan bagian yang tertutup, sehingga bahannya terlalu banyak.</p>

</details>

</details>
