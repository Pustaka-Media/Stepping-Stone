<h1>Teknik Olimpiade Bilangan: LTE, Ordo, dan Pangkat</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> teknik kenaikan pangkat (LTE), ordo bilangan, serta eksponensial tingkat olimpiade; dasar ordo serta akar primitifnya menjadi milik Buku 13, persamaan Diophantine dasarnya menjadi milik Buku 20–23, dan kumpulan soal olimpiade resmi menjadi milik cabang Aritmatika Buku 42. Blueprint ini mencakup 19 bab (102 subbab) dengan rujukan primer terverifikasi untuk seluruh klaim, definisi, dan contoh.</p>

<details>
<summary><h2>Bab 1: Valuasi p-Adik dan Fondasi Keterbagian Pangkat</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun bahasa valuasi p-adik v_p(n) beserta sifat aditif dan ultrametriknya sebelum melangkah ke Lemma Pengangkatan Eksponen.</p>
  <details>
  <summary><h3>A. Pengertian dan Eksistensi Valuasi p-Adik</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan v_p(n) melalui faktorisasi prima tunggal untuk bilangan bulat tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pangkat tertinggi suatu bilangan prima p yang membagi bilangan bulat n secara tepat.</p>
  <h4>Poin bahasan</h4><p>Teorema Dasar Aritmatika; notasi p^k || n; kasus n = 0 yang bernilai tak hingga; sifat simetri v_p(-n) = v_p(n).</p>
  <h4>Definisi &amp; notasi</h4><p>v_p(n) adalah bilangan bulat non-negatif terbesar k sehingga p^k | n dan p^{k+1} tak membagi n (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis n = p^k * m dengan gcd(m, p) = 1; maka v_p(n) = k dan p^k || n.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_3(405) = 4 karena 405 = 81 * 5 = 3^4 * 5; latihan: cari v_2(1792) dan v_5(3750).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk prima p dan domain bilangan bulat tak nol; ekstensi rasional dibahas di subbab E.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi seluruh Bab 2 sampai Bab 19; lanjutan langsung ke sifat perkalian subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira v_4(n) dapat didefinisikan dengan cara yang sama seperti v_2(n) padahal 4 bukan prima. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Sifat Aditif pada Perkalian dan Pangkat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konversi operasi kali menjadi jumlah dalam fungsi valuasi p-adik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah produk dan eksponen bulat menjadi penjumlahan serta perkalian skalar pada nilai v_p.</p>
  <h4>Poin bahasan</h4><p>Bukti v_p(ab) = v_p(a) + v_p(b); generalisasi v_p(a^k) = k * v_p(a); dampak terhadap bilangan kuadrat dan kubik sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b bulat tak nol dan k bulat non-negatif berlaku v_p(ab) = v_p(a) + v_p(b) serta v_p(a^k) = k*v_p(a) (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriterium pangkat ke-m: n = x^m jika dan hanya jika m | v_p(n) untuk semua prima p.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan 2^5 * 3^7 bukan kuadrat sempurna karena v_2 = 5 ganjil; latihan: uji syarat kubus pada 6^k * 12^{k+1}.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jumlah a + b yang memerlukan pertidaksamaan ultrametrik pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi subbab A dan dipakai pada pembuktian persamaan eksponensial di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis v_p(a + b) = v_p(a) + v_p(b) akibat analogi salah dari sifat perkalian. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>C. Pertidaksamaan Ultrametrik pada Jumlah dan Selisih</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas bawah v_p(a + b) serta kondisi kesamaan ketika valuasi kedua suku berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir secara ketat v_p(a ± b) dengan membandingkan v_p(a) dan v_p(b).</p>
  <h4>Poin bahasan</h4><p>Bukti v_p(a + b) ≥ min(v_p(a), v_p(b)); syarat kesamaan mutlak bila v_p(a) != v_p(b); contoh ketidaksamaan ketat saat v_p(a) = v_p(b).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika u = v_p(a) kurang dari v = v_p(b), maka v_p(a + b) = u karena a + b = p^u (a' + p^{v-u} b') (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan v_p(a) dan v_p(b); bila berbeda, langsung ambil nilai minimumnya; bila sama, periksa sisa modulo p.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi v_3(18 + 27) = 2 karena kedua suku berbagi v_3 ≥ 2, sedangkan v_3(6 + 27) = 1; latihan: tentukan v_5(25 + 100 + 2).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada dua atau beberapa suku berhingga; konvergensi deret p-adik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Bertumpu pada subbab B; sangat penting saat mendeteksi pengangkatan eksponen pada deret jumlah LTE di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan pembatalan faktor prima ketika v_p(a) = v_p(b), misal v_3(5 + 4) = 2 lebih dari 0. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Lemma Dasar: Kasus gcd(n, p) = 1 pada Selisih dan Jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan lemma pengantar sebelum rumus penuh LTE untuk eksponen yang relatif prima terhadap p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan v_p(x^n - y^n) = v_p(x - y) ketika p | x - y, p tak membagi x, y, dan gcd(n, p) = 1.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi x^n - y^n = (x - y) S; evaluasi S mod p menghasilkan n * x^{n-1} mod p; substitusi -y untuk x^n + y^n dengan n ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Lemma Parvardi: untuk prima p sembarang, jika p | x - y, p tak membagi x, y, dan p tak membagi n, maka v_p(x^n - y^n) = v_p(x - y) (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung S = sum_{i=0}^{n-1} x^{n-1-i} y^i === n * x^{n-1} (mod p); karena p tak membagi n dan x, v_p(S) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan v_5(11^7 - 6^7) = v_5(11 - 6) = 1 karena gcd(7, 5) = 1; latihan: buktikan v_7(9^5 - 2^5) = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjawab kasus p | n; kasus tersebut memerlukan LTE utama pada Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mendasari langkah reduksi eksponen pada Bab 2, Bab 3, dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai lemma ini pada x^n + y^n untuk n genap tanpa memeriksa apakah p | x + y dan n ganjil. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Valuasi Rasional dan Notasi Pembilang-Penyebut</h3></summary>
  <p><strong>Catatan:</strong> Memperluas v_p ke bilangan rasional tak nol guna mempermudah penyederhanaan pecahan olimpiade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_p(a/b) = v_p(a) - v_p(b) untuk menguji keterintegralan pecahan berbentuk (x^n - y^n)/d.</p>
  <h4>Poin bahasan</h4><p>Definisi v_p(q) untuk q dalam Q*; syarat q bulat ialah v_p(q) ≥ 0 bagi setiap prima p; hubungan dengan pembatalan faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b bulat tak nol didefinisikan v_p(a/b) = v_p(a) - v_p(b) yang bisa bernilai negatif (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bulatnya (x^n - y^n) / (p^k) dengan memverifikasi v_p(x^n - y^n) ≥ k.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek apakah (10^9 - 1)/81 bulat: v_3(10^9 - 1) - v_3(81) = 4 - 4 = 0 ≥ 0, ya bulat; latihan: uji (5^{12} - 1)/32.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas norma |q|_p = p^{-v_p(q)} secara topologis atau pelengkapan Q_p.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan dipakai langsung pada soal pecahan di Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan v_p(a - b) selalu non-negatif bila a, b rasional tanpa menyamakan penyebut terlebih dahulu. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Lemma Pengangkatan Eksponen (LTE) untuk Bilangan Prima Ganjil</h2></summary>
<p><strong>Catatan:</strong> Bab inti menyajikan Teorema LTE bentuk pertama untuk p ganjil, membuktikan kasus dasar n = p, serta memverifikasi seluruh prasyarat berlakunya rumus.</p>
  <details>
  <summary><h3>A. Pernyataan Formal Teorema LTE Pertama</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan persamaan eksak v_p(x^n - y^n) = v_p(x - y) + v_p(n) untuk p prima ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghafal dan menerapkan bentuk pertama LTE secara akurat lengkap dengan ketiga syarat hipotesisnya.</p>
  <h4>Poin bahasan</h4><p>Hipotesis p ganjil, p | x - y, dan p tak membagi x maupun y; catatan mengapa x, y boleh bernilai negatif; ketepatan tanda persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima ganjil, n bulat positif, p | x - y, serta gcd(p, xy) = 1 berlaku v_p(x^n - y^n) = v_p(x - y) + v_p(n) (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis n = p^k * m dengan gcd(p, m) = 1; terapkan lemma dasar pada m lalu naikkan pangkat p sebanyak k kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_5(11^{25} - 1) = v_5(10) + v_5(25) = 1 + 2 = 3; latihan: tentukan v_5(11^{15} - 6^{15}) = 2 dan v_7(10^{14} - 3^{14}) = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi p = 2 tanpa koreksi syarat 4 | x - y (Bab 3).</p>
  <h4>Keterkaitan</h4><p>Menyambung Lemma Dasar Bab 1 subbab D; menjadi pondasi Bab 3, Bab 4, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan p tak membagi x sehingga menulis v_3(3^3 - 0^3) dengan rumus LTE. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Langkah Inti n = p</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa faktor p tepat naik satu tingkat ketika eksponen dikalikan prima ganjil p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan v_p(x^p - y^p) = v_p(x - y) + 1 tanpa celah menggunakan substitusi x = y + kp.</p>
  <h4>Poin bahasan</h4><p>Tulis x = y + t dengan p | t; ekspansi binomial pada (y + t)^p - y^p; pembuktian p^2 | C(p, i) t^i untuk i ≥ 2 ketika p ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi menghasilkan sum_{i=1}^{p} C(p, i) y^{p-i} t^i; suku pertama adalah p t y^{p-1} dengan v_p = v_p(t) + 1 (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan valuasi setiap suku i ≥ 2: untuk i = 2, C(p, 2) = p(p-1)/2 bulat kelipatan p dan t^2 membawa v_p ≥ 2 v_p(t), total ≥ v_p(t) + 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji eksplisit p = 3, x = 4, y = 1: (1+3)^3 - 1 = 3*3 + 3*9 + 27 = 9 + 54 = 63, v_3(63) = 2 = 1 + 1; latihan: uji p = 5, x = 6, y = 1.</p>
  <h4>Batas Cakupan</h4><p>Langkah i = 2 gagal untuk p = 2 karena C(2, 2) = 1 dan v_2(t^2) = 2 v_2(t) bisa menyamai v_2(2t) bila v_2(t) = 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin utama pembuktian induksi subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tidak membuktikan secara tegas mengapa suku i = p tetap lebih besar daripada v_p(t) + 1 saat p = 3 dan v_3(t) = 1. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Induksi terhadap v_p(n) untuk Eksponen Umum</h3></summary>
  <p><strong>Catatan:</strong> Mengangkat hasil n = p menjadi n = p^k * m dengan induksi matematika pada k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai langkah reduksi gcd(m, p) = 1 dan langkah pangkat p^k dalam satu bukti utuh.</p>
  <h4>Poin bahasan</h4><p>Basis k = 0 dari Lemma Dasar; langkah induksi memisahkan (x^{p^{k-1}})^p - (y^{p^{k-1}})^p; kepastian syarat p tak membagi x^{p^{k-1}}.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memisalkan A = x^{p^{k-1}} dan B = y^{p^{k-1}}, diperoleh p | A - B dan v_p(A^p - B^p) = v_p(A - B) + 1 (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_p(x^{p^k m} - y^{p^k m}) = v_p(x^{p^k} - y^{p^k}) = v_p(x - y) + k = v_p(x - y) + v_p(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_3(5^6 - 2^6): m = 2, k = 1, maka v_3(5^6 - 2^6) = v_3(3) + v_3(6) = 1 + 1 = 2; latihan: jabarkan v_5(7^{20} - 2^{20}).</p>
  <h4>Batas Cakupan</h4><p>Menerapkan induksi hanya untuk eksponen bulat positif n ≥ 1; n = 0 trivial.</p>
  <h4>Keterkaitan</h4><p>Bergantung pada subbab B dan Lemma Dasar Bab 1; menyiapkan generalisasi p = 2 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis langkah induksi dari k ke k+1 tanpa mengecek kembali bahwa A === B (mod p). Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Ketat Syarat p | x - y dan gcd(p, xy) = 1</h3></summary>
  <p><strong>Catatan:</strong> Mengamati apa yang terjadi ketika salah satu prasyarat LTE sengaja dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi secara cepat kasus mana yang harus dihitung langsung tanpa memanggil LTE.</p>
  <h4>Poin bahasan</h4><p>Kasus p | x dan p | y (keluarkan faktor p^{n * min(v_p(x), v_p(y))}); kasus p | x tetapi p tak membagi y (hasil nol); kasus p tak membagi x - y.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p membagi x - y tetapi tidak membagi x, maka otomatis p juga tidak membagi y sehingga cukup memeriksa satu variabel (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagram cek cepat: (1) p ganjil? (2) p | x - y? (3) p tak membagi x? Bila (2) salah, v_p = 0 bila (3) benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji v_5(7^5 - 2^5) = 2 versus v_5(7^5 - 3^5) = 0 karena 5 tak membagi 4; latihan: tentukan v_3(6^{10} - 3^{10}).</p>
  <h4>Batas Cakupan</h4><p>Penanganan pembagi bersama gcd(x, y) dibahas sekadar mengeluarkan pangkatnya, bukan teori FPB lanjutan.</p>
  <h4>Keterkaitan</h4><p>Terhubung erat dengan Bab 16 tentang diagnosis kesalahan umum peserta olimpiade.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai rumus LTE pada v_3(6^9 - 3^9) sehingga kehilangan faktor n = 9 dari 3^9. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Contoh Tandingan Kegagalan LTE Saat Syarat Dilanggar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kasus konkret yang memperlihatkan selisih besar antara rumus salah dan nilai sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun intuisi defensif melalui pengujian numerik kecil pada nilai n dan p tertentu.</p>
  <h4>Poin bahasan</h4><p>Analisis v_3(2^6 - 1) tanpa menaikkan basis 2^2 = 4; jebakan x = 1, y = 2, p = 3, n = 6; perbandingan nilai eksak dengan prediksi keliru.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh tandingan adalah pasangan (x, y, n, p) yang melanggar hipotesis LTE dan menghasilkan ketidaksamaan nilai valuasi (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung langsung v_3(2^6 - 1) = v_3(63) = 2, sementara v_3(2 - 1) + v_3(6) = 0 + 1 = 1 (salah); perbaiki dengan (4^3 - 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa v_5(2^4 - 1) = 1 sedangkan v_5(2 - 1) + v_5(4) = 0; latihan: temukan d terkecil agar 7 | 3^d - 1 sebelum LTE dipakai.</p>
  <h4>Batas Cakupan</h4><p>Konsep ordo minimal d dibahas tuntas di Bab 6 dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke teknik reduksi basis memakai ordo d di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung v_3(2^{18} - 1) langsung dari v_3(2 - 1) padahal 3 tak membagi 1. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi Awal LTE pada Soal Keterbagian Pangkat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rumus LTE pertama dengan pembuktian keterbagian standar olimpiade nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan pernyataan berbentuk p^k | a^{p^m} - b^{p^m} secara ringkas dan ketat.</p>
  <h4>Poin bahasan</h4><p>Translasi soal ke bahasa valuasi; pembuktian 3^{n+2} | 10^{3^n} - 1; pemakaian berantai untuk dua prima berbeda secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan m | N ekuivalen dengan v_p(m) ≤ v_p(N) bagi setiap pembagi prima p dari m (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah modulus m menjadi faktor prima p_i^{e_i}, lalu terapkan LTE pada masing-masing prima yang memenuhi syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan 11^{n+1} | 12^{11^n} - 1 karena v_{11}(11) + v_{11}(11^n) = 1 + n; latihan: buktikan 7^{k+1} | 8^{7^k} - 1.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Diophantine non-linear dengan variabel di eksponen dan basis dibahas di Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 2 dan membuka jalan menuju kasus p = 2 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua prima berbeda p dan q ke dalam satu baris persamaan v_{pq}. Sumber acuan: (Khurmi, 2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kasus Khusus p = 2 pada Selisih dan Jumlah Pangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ketiga menuntaskan satu-satunya prima genap p = 2 yang memunculkan pengecualian klasik ketika v_2(x - y) = 1 dan n genap.</p>
  <details>
  <summary><h3>A. Mengapa p = 2 Menjadi Pengecualian</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kegagalan ekspansi binomial (y + t)^2 - y^2 saat t hanya habis dibagi 2 satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara aljabar mengapa 4 | x - y diperlukan agar bentuk pertama LTE berlaku untuk p = 2.</p>
  <h4>Poin bahasan</h4><p>Perhitungan v_2((y + 2u)^2 - y^2) = v_2(4u(y + u)); karena y dan u ganjil, y + u genap sehingga menyumbang faktor 2 ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x, y ganjil, salah satu dari x - y dan x + y habis dibagi 4, sedangkan yang lain tepat kongruen 2 modulo 4 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan x^2 - y^2 = (x - y)(x + y); jika v_2(x - y) = 1 maka v_2(x + y) ≥ 2 sehingga v_2 naik lebih dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan v_2(5^2 - 1^2) = 3 (selisih 4, naik 1) dengan v_2(3^2 - 1^2) = 3 (selisih 2, naik 2); latihan: cek v_2(7^2 - 1^2).</p>
  <h4>Batas Cakupan</h4><p>Membahas pangkat 2 saja; pangkat umum n genap dirumuskan di subbab C.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kegagalan Bab 2 subbab B menuju Teorema LTE khusus p = 2.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan v_2(3^2 - 1) = v_2(2) + v_2(2) = 2 padahal nilai benarnya 3. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk LTE untuk p = 2 dengan Syarat 4 | x - y</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika x dan y ganjil serta 4 | x - y, rumus LTE kembali normal untuk semua n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan v_2(x^n - y^n) = v_2(x - y) + v_2(n) secara sah ketika 4 | x - y.</p>
  <h4>Poin bahasan</h4><p>Bukti v_2(x^2 - y^2) = v_2(x - y) + 1 akibat x + y === 2 (mod 4); induksi terhadap v_2(n); peran suku 2-adic pada n ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x, y ganjil dan 4 | x - y, maka untuk setiap n bulat positif berlaku v_2(x^n - y^n) = v_2(x - y) + v_2(n) (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis n = 2^k * m (m ganjil); pakai Lemma Dasar pada m, lalu gunakan fakta 4 | x^{2^j} - y^{2^j} pada tiap langkah penggandaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_2(5^{12} - 1) = v_2(4) + v_2(12) = 2 + 2 = 4; latihan: tentukan v_2(9^{20} - 1) dan v_2(13^8 - 5^8).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus x === -y === ±1 (mod 4) ketika v_2(x - y) = 1.</p>
  <h4>Keterkaitan</h4><p>Langsung melengkapi kasus p ganjil di Bab 2; menjadi separuh dari rumus lengkap p = 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat bahwa x dan y harus ganjil sehingga keliru memakai rumus pada x = 6, y = 2. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Lengkap p = 2 untuk n Genap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan persamaan simetris v_2(x^n - y^n) = v_2(x - y) + v_2(x + y) + v_2(n) - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_2(x^n - y^n) untuk dua bilangan ganjil sembarang dan n genap tanpa membagi kasus mod 4.</p>
  <h4>Poin bahasan</h4><p>Reduksi x^n - y^n = (x^2)^{n/2} - (y^2)^{n/2}; bukti 4 | x^2 - y^2 untuk semua ganjil x, y; substitusi v_2(n/2) = v_2(n) - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x, y ganjil dan n genap positif, maka v_2(x^n - y^n) = v_2(x - y) + v_2(x + y) + v_2(n) - 1 (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena x^2 === y^2 === 1 (mod 8), selalu berlaku 4 | x^2 - y^2 sehingga subbab B langsung diterapkan pada basis kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_2(3^6 - 1) = v_2(2) + v_2(4) + v_2(6) - 1 = 1 + 2 + 1 - 1 = 3; latihan: verifikasi v_2(7^4 - 1) = 5 dan v_2(3^8 - 1) = 5.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini tidak valid untuk n ganjil; untuk n ganjil gunakan v_2(x^n - y^n) = v_2(x - y).</p>
  <h4>Keterkaitan</h4><p>Menyatukan subbab A dan B; paling sering dipakai pada soal bilangan Mersenne dan Fermat.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus -1 ini untuk n ganjil seperti v_2(3^3 - 1) sehingga mendapat hasil salah. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Valuasi 2-Adik dari Jumlah Pangkat x^n + y^n</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku v_2(x^n + y^n) antara n ganjil dan n genap untuk x, y ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara cepat pangkat 2 tertinggi dalam jumlah dua bilangan ganjil berpangkat sama.</p>
  <h4>Poin bahasan</h4><p>Untuk n genap: x^n === y^n === 1 (mod 4) sehingga x^n + y^n === 2 (mod 4) dan v_2 = 1; untuk n ganjil: v_2(x^n + y^n) = v_2(x + y).</p>
  <h4>Definisi &amp; notasi</h4><p>Lemma jumlah 2-adik menyatakan untuk x, y ganjil dan n genap selalu diperoleh v_2(x^n + y^n) = 1 (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek paritas n terlebih dahulu; bila genap langsung jawab 1; bila ganjil pakai Lemma Dasar dengan p = 2, gcd(n, 2) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan v_2(3^{100} + 5^{100}) = 1 dan v_2(3^5 + 5^5) = v_2(8) = 3; latihan: uji v_2(7^{14} + 1) dan v_2(7^7 + 1).</p>
  <h4>Batas Cakupan</h4><p>Kasus x dan y keduanya genap harus diselesaikan dengan mengeluarkan pangkat 2 terkecil terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum selisih dan jumlah pangkat untuk p = 2 sebelum masuk ke p ganjil di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus LTE jumlah pangkat pada 2^n + 1 atau 3^{2k} + 5^{2k}. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kasus p = 2 pada Bilangan Fermat dan Mersenne</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan valuasi 2-adik pada ekspresi klasik 2^n - 1, 3^n - 1, serta bilangan berbentuk a^{2^k} + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_2(a^{2^k} - 1) untuk menaksir besar faktorisasi bilangan khusus.</p>
  <h4>Poin bahasan</h4><p>Kenaikan tepat 1 per penggandaan eksponen setelah k ≥ 1; kaitan dengan bilangan Fermat F_k = 2^{2^k} + 1; keterbagian oleh pangkat 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ganjil dan k ≥ 1, v_2(a^{2^k} - 1) = v_2(a^2 - 1) + k - 1 (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis a^{2^k} - 1 = (a - 1)(a + 1)(a^2 + 1)(a^4 + 1)...(a^{2^{k-1}} + 1); tiap faktor a^{2^j} + 1 tepat berkontribusi v_2 = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_2(3^{10} - 1) = 1 + 2 + 1 - 1 = 3 dibandingkan v_2(3^8 - 1) = 1 + 2 + 3 - 1 = 5; latihan: cari v_2(5^{2^k} - 1).</p>
  <h4>Batas Cakupan</h4><p>Sifat primality dan faktorisasi bilangan Fermat di luar valuasi 2-adik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 3 dan menjadi jembatan ke analisis faktor prima di Bab 10 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap faktor a^{2^j} + 1 selalu memberi v_2 = 2 karena 2 | a + 1. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Varian LTE untuk Jumlah Pangkat Berpangkat Ganjil dan Kasus Koprima</h2></summary>
<p><strong>Catatan:</strong> Bab keempat memperluas LTE dari selisih x^n - y^n ke jumlah x^n + y^n untuk eksponen ganjil serta kasus koprima terhadap bilangan prima.</p>
  <details>
  <summary><h3>A. Substitusi y Menjadi -y untuk Menurunkan LTE Jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan Teorema LTE kedua hanya dalam dua baris melalui penggantian tanda pada y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan memverifikasi v_p(x^n + y^n) = v_p(x + y) + v_p(n) untuk p ganjil dan n ganjil.</p>
  <h4>Poin bahasan</h4><p>Syarat p ganjil, n ganjil positif, p | x + y, serta p tak membagi x dan y; penggunaan (-y)^n = -y^n khusus n ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima ganjil dan n bulat positif ganjil dengan p | x + y serta gcd(p, xy) = 1, berlaku v_p(x^n + y^n) = v_p(x + y) + v_p(n) (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis x^n + y^n = x^n - (-y)^n lalu terapkan Teorema LTE pertama karena p | x - (-y).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_5(2^5 + 3^5) = v_5(5) + v_5(5) = 1 + 1 = 2; latihan: tentukan v_7(3^{21} + 4^{21}) dan v_3(2^{27} + 1).</p>
  <h4>Batas Cakupan</h4><p>Gagal total untuk n genap karena (-y)^n = +y^n bukan -y^n.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2 subbab A dan Bab 3 subbab D dengan struktur tanda negatif simetris.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus jumlah masih berlaku saat n = 2p dengan menulis v_5(2^{10} + 3^{10}) = 2 padahal hasilnya 0. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Analisis Kegagalan Jumlah Pangkat untuk Eksponen Genap</h3></summary>
  <p><strong>Catatan:</strong> Memastikan alasan teoretis mengapa p | x + y tidak menular ke x^{2m} + y^{2m} saat p ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan v_p(x^n + y^n) = 0 ketika p ganjil, n genap, dan p | x + y.</p>
  <h4>Poin bahasan</h4><p>Substitusi x === -y (mod p) menghasilkan x^n + y^n === 2 y^n (mod p); karena p ganjil dan p tak membagi y, nilai kongruensi tak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila p prima ganjil membagi x + y dan tak membagi y, maka untuk setiap n genap berlaku x^n + y^n === 2 y^n !≡ 0 (mod p) (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langsung hitung residu modulo p dengan mengganti x = -y; hasil 2 y^n non-nol langsung mematikan faktor p.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi v_5(2^{10} + 3^{10}) = 0 karena 2^{10} + 3^{10} === 2 * 3^{10} !≡ 0 (mod 5); latihan: cek v_3(2^6 + 1) dan v_7(3^4 + 4^4).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kondisi p | x^2 + y^2 yang mungkin terjadi untuk p === 1 (mod 4).</p>
  <h4>Keterkaitan</h4><p>Menggunakan pemahaman residu kuadratik sederhana dan berkaitan erat dengan subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan faktor 2 dari n genap lalu menerapkan LTE jumlah pada x^{n/2} + y^{n/2}. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Trik Pemfaktoran n = 2^k * m pada Jumlah Pangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengakali eksponen genap dengan memindahkan 2^k ke dalam basis sehingga eksponen tersisa ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi v_p(x^{2^k m} + y^{2^k m}) dengan menguji apakah p | x^{2^k} + y^{2^k}.</p>
  <h4>Poin bahasan</h4><p>Penulisan ulang (x^{2^k})^m + (y^{2^k})^m dengan m ganjil; pengecekan ulang syarat pembagian terhadap basis baru; kasus tidak ada prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n = 2^k * m dengan m ganjil dan p ganjil membagi x^{2^k} + y^{2^k}, maka v_p(x^n + y^n) = v_p(x^{2^k} + y^{2^k}) + v_p(m) (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan faktor 2 dari n terlebih dahulu; definisikan X = x^{2^k}, Y = y^{2^k}; terapkan LTE jumlah pada X^m + Y^m.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_5(2^{10} + 1) = v_5((2^2)^5 + 1^5) = v_5(5) + v_5(5) = 2; latihan: evaluasi v_{17}(2^{2^{1}*17} + 1) dan v_{13}(3^{26} + 2^{26}).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan kapan p | x^{2^k} + y^{2^k} melalui simbol Legendre (dibahas ringkas di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan penting ke soal eksponen campuran di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek bahwa p harus membagi X + Y bukan x + y. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Kasus Koprima gcd(x, y) = 1 pada Ekspresi x^n ± y^n</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan syarat relatif prima untuk menjamin bahwa p | x ± y otomatis berimplikasi p tak membagi x maupun y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan verifikasi hipotesis LTE ketika diketahui gcd(x, y) = 1.</p>
  <h4>Poin bahasan</h4><p>Bukti singkat: bila p | x dan p | x ± y maka p | y, kontradiksi dengan gcd(x, y) = 1; dampak pada persamaan Diophantine x^n + y^n = p^k.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi gcd(x, y) = 1 menghilangkan keharusan menguji p tak membagi x dan p tak membagi y secara terpisah (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Begitu ditemukan prima p pembagi x + y pada pasangan koprima, langsung tuliskan v_p(x^n + y^n) = v_p(x + y) + v_p(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam soal 3^m = x^k + y^k dengan gcd(x, y) = 1 dan k ganjil, ambil p | x + y lalu simpulkan p = 3; latihan: terapkan pada 5^m = x^k - y^k.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila gcd(x, y) lebih dari 1 tanpa membagi keluar faktor persekutuan d = gcd(x, y) lebih dulu.</p>
  <h4>Keterkaitan</h4><p>Sangat sering muncul pada studi kasus persamaan eksponensial Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membuang syarat gcd(x, y) = 1 ketika menyimpulkan x + y harus berupa pangkat p. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan LTE pada Pasangan Bilangan yang Tidak Koprima</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus umum gcd(x, y) = d lebih dari 1 dengan normalisasi d^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung v_p(x^n ± y^n) secara akurat ketika p membagi kedua basis x dan y.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran d^n(x_1^n ± y_1^n) dengan gcd(x_1, y_1) = 1; formula v_p = n*v_p(d) + v_p(x_1^n ± y_1^n); contoh n besar mendominasi valuasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d = gcd(x, y), maka selalu berlaku v_p(x^n ± y^n) = n * v_p(d) + v_p((x/d)^n ± (y/d)^n) (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak d = gcd(x, y) atau cukup p^s dengan s = min(v_p(x), v_p(y)); periksa ulang sisa setelah dibagi p^s.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_3(6^9 - 3^9) = 9 + v_3(2^9 - 1) = 9 + 0 = 9; latihan: hitung v_5(15^{10} - 10^{10}) dan v_2(6^6 - 2^6).</p>
  <h4>Batas Cakupan</h4><p>Jika v_p(x) != v_p(y), tidak perlu LTE karena pertidaksamaan ultrametrik Bab 1 sudah memberi jawaban langsung.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan celah dari Bab 2 subbab D dan memperkokoh ketelitian di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan v_p(n) pada suku kedua padahal setelah dibagi p^s, salah satu basis masih habis dibagi p. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Menyeluruh Tabel Syarat LTE</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh empat varian LTE (p ganjil selisih, p ganjil jumlah, p=2 syarat 4, p=2 umum genap) dalam satu kerangka operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bentuk LTE yang tepat dalam hitungan detik untuk berbagai pola pangkat.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan berdasarkan paritas p, tanda operasi (±), paritas n, dan keterbagian mod 4; verifikasi batas kasus degenerat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekapitulasi Parvardi mencakup kondisi koprima, paritas n, serta p = 2 sebagai satu kesatuan tertutup (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti pohon keputusan: cek d = gcd(x,y) -&gt; cek p=2 atau ganjil -&gt; cek tanda (±) -&gt; cek mod p atau mod 4 -&gt; terapkan rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung enam ekspresi segar: v_3(7^{12}-1) = 1+1 = 2, v_2(9^{10}-1) = 3+1 = 4, v_7(3^7+4^7) = 1+1 = 2, v_2(5^8-1) = 2+3 = 5, v_5(4^{10}+1) = 0 (n genap, 4^{10}+1 === 2 mod 5), dan v_2(11^6+13^6) = 1; latihan: klasifikasikan v_{11}(13^{22}-2^{22}) = 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya meringkas varian klasik LTE; generalisasi ke bilangan bulat Eisenstein atau polinomial tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup aplikasi langsung LTE sebelum pembuktian alternatif Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara syarat 4 | x - y untuk selisih dengan syarat mod 4 pada jumlah. Sumber acuan: (Parvardi, 2011).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pembuktian Alternatif LTE melalui Ekspansi Binomial dan Induksi Kuat</h2></summary>
<p><strong>Catatan:</strong> Bab kelima memperkuat pemahaman teoretis dengan membedah bukti alternatif LTE melalui binomial, polinomial, dan lemma Hensel tingkat elementer.</p>
  <details>
  <summary><h3>A. Bukti Binomial Langsung Tanpa Reduksi Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ekspansi x^n = (y + (x - y))^n untuk mengekstrak suku dominan p-adik secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti satu-langkah v_p(x^n - y^n) = v_p(x - y) + v_p(n) untuk n sembarang.</p>
  <h4>Poin bahasan</h4><p>Ekspansi (y + t)^n - y^n = sum_{k=1}^{n} C(n, k) y^{n-k} t^k; identitas k C(n, k) = n C(n-1, k-1); perbandingan v_p(C(n, k) t^k) terhadap v_p(nt).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari identitas k C(n, k) = n C(n-1, k-1), diperoleh v_p(C(n, k) t^k) ≥ v_p(n) + k v_p(t) - v_p(k) (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan (k - 1) v_p(t) lebih dari v_p(k) untuk semua k ≥ 2 ketika p ganjil dan v_p(t) ≥ 1 (serta p = 2 bila v_2(t) ≥ 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada k = 3, p = 3 diperoleh k - 1 = 2 lebih dari 1 = v_3(3) dan pada k = 5, p = 5 diperoleh 4 lebih dari 1; sedangkan untuk p = 2, k = 2, v_2(t) = 1 diperoleh (2-1)*1 = 1 = v_2(2) (gagal ketat). Latihan: uji k = 6, 9 untuk p = 3.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan kehati-hatian pada kasus p = 3, k = 3, v_3(t) = 1 di mana (k - 1) = 2 lebih dari v_3(3) = 1 tetap berlaku ketat.</p>
  <h4>Keterkaitan</h4><p>Memberi perspektif alternatif atas bukti induksi Bab 2 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan v_p(C(n, k)) ≥ v_p(n) tanpa membagi keluar faktor v_p(k). Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Kaitan dengan Deret Geometri x^{n-1} + ... + y^{n-1}</h3></summary>
  <p><strong>Catatan:</strong> Mengukur secara terpisah valuasi p-adik dari faktor hasil bagi Q = (x^n - y^n)/(x - y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan v_p(sum_{i=0}^{n-1} x^{n-1-i} y^i) = v_p(n) dengan substitusi y = x - t.</p>
  <h4>Poin bahasan</h4><p>Representasi Q modulo p^2; penulisan x^{p-1-i} y^i === x^{p-1} - i t x^{p-2} (mod t^2); penjumlahan deret aritmatika p(p-1)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk prima ganjil p dan t = x - y yang dibagi p, jumlah i = 0..p-1 dari i t bernilai t*p(p-1)/2 sehingga habis dibagi p*t (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kongruensi modulo p*t untuk memisahkan suku p*x^{p-1} dari suku-suku kelipatan p*t.</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis Q untuk n = 3, x = 4, y = 1: 16 + 4 + 1 = 21 = 3 * 7; latihan: hitung Q mod 25 untuk n = 5, x = 6, y = 1.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kongruensi mod p*t pada bab ini dibatasi untuk n = p; kasus umum diturunkan lewat sifat multiplikatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemfaktoran aljabar Bab 1 subbab D dengan struktur kongruensi modulo p^2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor 1/2 pada p(p-1)/2 ketika mencoba menyalin bukti ke p = 2. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi melalui Lemma Hensel Elementer</h3></summary>
  <p><strong>Catatan:</strong> Melihat LTE sebagai manifestasi pengangkatan akar tunggal f(x) = x^n - y^n dari mod p ke mod p^k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hubungan antara turunan polinomial f'(y) = n y^{n-1} dan suku v_p(n) dalam LTE.</p>
  <h4>Poin bahasan</h4><p>Konsep f(a) === 0 (mod p^k); kondisi pengangkatan tunggal f'(a) !≡ 0 (mod p); modifikasi untuk kasus singular saat p | n.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f(x) polinomial bulat dan v_p(f'(a)) = s kurang dari v_p(f(a)), Lemma Hensel versi umum mengaitkan lifting akar dengan v_p(f'(a)) (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan v_p(f(x)) dengan v_p(x - y) + v_p(f'(y)) = v_p(x - y) + v_p(n y^{n-1}); karena p tak membagi y, v_p(f'(y)) = v_p(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek f(x) = x^3 - 1 pada p = 3, a = 1: f(1) = 0, f'(1) = 3 (v_3 = 1), bandingkan akar mod 9 yakni 1, 4, 7; latihan: uji x^5 - 1 mod 25.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif saja; teori penuh pengangkatan Hensel di cincin Z_p berada di luar cakupan olimpiade dasar.</p>
  <h4>Keterkaitan</h4><p>Memperkaya wawasan pembaca yang kelak mempelajari teori bilangan aljabar dan aritmatika p-adik.</p>
  <h4>Kesalahan umum</h4><p>Menyalin Lemma Hensel standar f'(a) !≡ 0 (mod p) pada kasus p | n tanpa memperhitungkan sifat singular. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>D. Perluasan ke Ekspresi Polinomial dan Turunan Formal</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah gagasan LTE dapat dipakai untuk f(x) - f(y) dengan f polinomial berkoefisien bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema dasar (x - y) | (f(x) - f(y)) serta kapan v_p naik lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor diskrit f(y + t) - f(y) = f'(y) t + (f''(y)/2!) t^2 + ...; syarat v_p(f(y+t) - f(y)) = v_p(t) + v_p(f'(y)).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap koefisien ekspansi Taylor diskrit f(y + t) merupakan bilangan bulat bagi f dalam Z[x] (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan t dari f(y+t)-f(y); periksa apakah suku kedua dan seterusnya memiliki valuasi p-adik strictly lebih besar dari v_p(f'(y)).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji f(x) = x^3 + 3x dengan p = 3, y = 1, t = 3: f'(1) = 6; latihan: bandingkan v_3(f(4) - f(1)) dengan v_3(3) + v_3(6).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup polinomial rasional atau deret kuasa tak hingga.</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan dari LTE monom ke polinomial bulat dalam soal olimpiade.</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien turunan kedua selalu bulat sebelum membagi dengan faktorial 2!. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>E. Latihan Komparasi Metode Bukti LTE</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi ketiga metode bukti (induksi, binomial, Hensel) pada berbagai soal variasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih argumen bukti yang paling singkat, bebas celah, dan mudah diverifikasi juri.</p>
  <h4>Poin bahasan</h4><p>Evaluasi panjang bukti, ketergantungan pada lemma tambahan, dan penanganan kasus tepi p = 2, p = 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti induksi dan binomial sama-sama elementer sehingga keduanya diterima penuh tanpa prasyarat kuliah (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tiga kolom membandingkan titik kritis setiap bukti untuk n = p dan n umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji v_5(6^{25} - 1) = 3: lewat induksi naik dua tahap v_5(6^5 - 1) = 2 lalu v_5(6^{25} - 1) = 3; lewat binomial (1+5)^{25} - 1 suku pertama 25*5 = 125 (v_5 = 3) mendominasi suku k ≥ 2 (v_5 ≥ 4). Latihan: terapkan kedua bukti pada v_3(4^9 - 1) = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penilaian rubrik lomba secara spesifik.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pertama buku (LTE) dan beralih ke bagian kedua (Ordo) pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengutip hasil LTE tingkat lanjut tanpa membuktikan ketika soal secara eksplisit meminta bukti dari prinsip dasar. Sumber acuan: (Parvardi, 2011).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ordo Multiplikatif Modulo n dalam Strategi Olimpiade</h2></summary>
<p><strong>Catatan:</strong> Bab keenam memperkenalkan konsep ordo multiplikatif ord_n(a) secara operasional untuk mengontrol siklus pangkat dan keterbagian.</p>
  <details>
  <summary><h3>A. Definisi Operasional ord_n(a) dan Eksistensinya</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan syarat gcd(a, n) = 1 sebagai prasyarat mutlak keberadaan ordo bilangan modulo n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai ord_n(a) untuk modulus kecil secara efisien dan menjelaskan mengapa ordo pasti berhingga.</p>
  <h4>Poin bahasan</h4><p>Notasi ord_n(a); jaminan eksistensi dari Teorema Euler a^{phi(n)} === 1 (mod n); definisi orde terkecil k ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Ordo bilangan bulat a modulo n (dengan gcd(a, n) = 1) adalah bilangan bulat positif terkecil k sehingga a^k === 1 (mod n) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembagi dari phi(n) secara berurutan dari kecil ke besar sampai ditemukan pangkat yang kongruen 1 modulo n.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan ord_7(2) = 3 karena 2^1=2, 2^2=4, 2^3=8===1 (mod 7), serta ord_{13}(2) = 12; latihan: cari ord_{11}(2) = 10 dan ord_{19}(2) = 18.</p>
  <h4>Batas Cakupan</h4><p>Teori lengkap akar primitif dan eksistensinya hanya disinggung sekadar konteks; inti tetap di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka bagian Ordo (Bab 6–9) dan dipakai pada Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan ord_n(a) ketika gcd(a, n) lebih dari 1 seperti ord_6(2). Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Dasar Keterbagian Ordo</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fakta kunci bahwa ord_n(a) | m jika dan hanya jika a^m === 1 (mod n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan algoritma pembagian pada eksponen untuk memaksa keterbagian oleh ordo.</p>
  <h4>Poin bahasan</h4><p>Bukti arah maju dan mundur memakai m = qk + r dengan 0 ≤ r kurang dari k; implikasi ord_n(a) | phi(n) dan ord_p(a) | p - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat fundamental ordo: a^m === 1 (mod n) jika dan hanya jika ord_n(a) | m (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali diketahui a^m === 1 (mod n), langsung tulis k | m dengan k = ord_n(a), lalu kombinasikan dengan k | p - 1 bila modulus prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui p | 2^7 - 1 (p prima); maka ord_p(2) | 7 sehingga ord_p(2) = 7 dan 7 | p - 1 (p === 1 mod 7); latihan: terapkan pada p | 2^{11} - 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila gcd(a, n) = 1.</p>
  <h4>Keterkaitan</h4><p>Fondasi utama untuk seluruh pembatasan faktor prima di Bab 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ord_p(a) = m langsung dari p | a^m - 1 tanpa mengecek pembagi sejati dari m. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>C. Ordo pada Bilangan Negatif dan Kongruensi a^k === -1</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kondisi p | a^k + 1 menjadi persamaan ordo yang eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai ord_p(a) secara tepat ketika diketahui p | a^k + 1 dengan p prima ganjil.</p>
  <h4>Poin bahasan</h4><p>Implikasi a^k === -1 =&gt; a^{2k} === 1 sehingga ord_p(a) | 2k tetapi ord_p(a) tak membagi k; implikasi v_2(ord_p(a)) = v_2(k) + 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima ganjil dan p | a^k + 1, maka ord_p(a) | 2k dan ord_p(a) tak membagi k sehingga 2^{v_2(k)+1} | p - 1 (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan v_2 dari kedua syarat: karena d | 2k dan d tak membagi k, tepat berlaku v_2(d) = v_2(k) + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan setiap pembagi prima ganjil p dari 2^{2^m} + 1 memenuhi p === 1 (mod 2^{m+1}); latihan: uji pada pembagi prima dari 3^6 + 1.</p>
  <h4>Batas Cakupan</h4><p>Kasus p = 2 dikecualikan karena -1 === 1 (mod 2).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk membuktikan sifat faktor bilangan Fermat dan soal IMO klasik.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat p ganjil sehingga menerapkan a^k === -1 != 1 pada p = 2. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Ordo untuk Modulus Prima Kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih kefasihan mengidentifikasi ordo basis 2 dan 3 modulo bilangan prima di bawah 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel cepat ordo untuk membantu eksperimen dan penemuan pola soal.</p>
  <h4>Poin bahasan</h4><p>Daftar nilai ord_p(2) untuk p = 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43; pengecekan sifat akar primitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan sifat subbab B, ord_p(2) selalu membagi p - 1 sehingga cukup menguji faktor sejati dari p - 1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan p - 1 menjadi prima q_i; uji 2^{(p-1)/q_i} mod p untuk mempersempit ordo secara sistematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa ord_{17}(2) = 8, ord_{31}(2) = 5, ord_{23}(2) = 11, ord_{43}(2) = 14; latihan: hitung ord_{13}(3) = 3, ord_{17}(3) = 16, ord_{41}(3) = 8.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan algoritma komputasi untuk prima besar; ditujukan untuk pengenalan pola tangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi bank contoh numerik bagi Bab 7 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung seluruh pangkat berurutan 2^1, 2^2, ..., 2^{42} padahal cukup memeriksa pembagi dari p - 1. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Ordo pada Produk dan Pangkat Bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bagaimana ord_n(a^m) berubah terhadap ord_n(a) serta hubungan ord_n(ab) pada kasus koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ord_n(a^m) = d / gcd(d, m) dan batas atas ord_n(ab).</p>
  <h4>Poin bahasan</h4><p>Bukti ord_n(a^m) = d / gcd(d, m); sifat ord_n(ab) = ord_n(a)*ord_n(b) ketika gcd(ord_n(a), ord_n(b)) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ord_n(a) = d dan m ≥ 1, maka ord_n(a^m) = d / gcd(d, m) (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari r sehingga m*r kelipatan d; r terkecil ialah d / gcd(d, m).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ord_{13}(2) = 12, hitung ord_{13}(2^4) = 12 / 4 = 3 dan ord_{13}(2^9) = 12 / 3 = 4; latihan: cek ord_{17}(3^6).</p>
  <h4>Batas Cakupan</h4><p>Bila gcd(ord_n(a), ord_n(b)) lebih dari 1, nilai ord_n(ab) hanya pasti membagi lcm keduanya, tidak selalu sama.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam konstruksi bukti komposit di Bab 8 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira ord_n(ab) = lcm(ord_n(a), ord_n(b)) selalu berlaku tanpa syarat koprima. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>F. Hubungan Ordo dengan Sisa Pangkat Periodik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan periode murni barisan a^0, a^1, a^2, ... mod n ketika gcd(a, n) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan periode barisan eksponensial ke bahasa ordo untuk mencari digit terakhir atau sisa besar.</p>
  <h4>Poin bahasan</h4><p>Pembuktian a^i === a^j (mod n) ≤&gt; ord_n(a) | i - j; perbedaan antara periode murni dan pra-periode saat gcd(a, n) lebih dari 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila gcd(a, n) = 1, barisan pangkat a^k mod n bersifat periodik murni dengan periode terkecil ord_n(a) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi eksponen modulo ord_n(a), bukan langsung modulo n.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari sisa 2^{2026} mod 13 memakai ord_{13}(2) = 12: 2026 = 12*168 + 10 =&gt; 2^{10} === 1024 === 10 (mod 13); latihan: hitung 3^{500} mod 41.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus menara pangkat tanpa reduksi Euler bertingkat.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Bab 6 dan mengantar analisis pembagi eksponen di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi eksponen modulo p alih-alih modulo ord_p(a) atau p - 1. Sumber acuan: (Burton, 2011).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sifat Keterbagian dan Pangkat-Pangkat dari Ordo Bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ketujuh mengeksplorasi bagaimana ordo berinteraksi dengan modulus gabungan, Teorema Sisa Tiongkok, dan faktor prima pembentuk n.</p>
  <details>
  <summary><h3>A. Ordo pada Modulus Gabungan lcm</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus ord_{mn}(a) = lcm(ord_m(a), ord_n(a)) untuk m dan n saling prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah masalah ordo modulus komposit besar menjadi potongan-potongan prima berpangkat.</p>
  <h4>Poin bahasan</h4><p>Bukti dua arah dari m | a^k - 1 dan n | a^k - 1 =&gt; lcm(m, n) | a^k - 1; generalisasi ke faktorisasi prima modulus.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika gcd(m, n) = 1 dan gcd(a, mn) = 1, maka ord_{mn}(a) = lcm(ord_m(a), ord_n(a)) (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan n = prod p_i^{e_i}, cari masing-masing ord_{p_i^{e_i}}(a), lalu ambil KPK seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung ord_{21}(2) = lcm(ord_3(2), ord_7(2)) = lcm(2, 3) = 6; latihan: cari ord_{91}(2) dan ord_{105}(2).</p>
  <h4>Batas Cakupan</h4><p>Rumus lcm tidak berlaku jika gcd(m, n) lebih dari 1.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat dasar Bab 6 dan menjadi dasar bagi subbab B tentang pangkat prima.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ord_m(a) * ord_n(a) alih-alih mengambil lcm ketika kedua ordo tidak koprima. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>B. Kenaikan Ordo pada Modulus Pangkat Prima p^k (Jembatan ke LTE)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ord_p(a) dengan ord_{p^k}(a) secara eksak menggunakan Lemma Pengangkatan Eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ord_{p^k}(a) untuk p prima ganjil langsung dari ord_p(a) dan v_p(a^d - 1).</p>
  <h4>Poin bahasan</h4><p>Misal d = ord_p(a) dan s = v_p(a^d - 1); untuk k ≤ s berlaku ord_{p^k}(a) = d; untuk k lebih dari s berlaku ord_{p^k}(a) = d * p^{k - s}.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan langsung ini merupakan gabungan sifat keterbagian ordo dan Teorema LTE pertama (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan v_p(a^{d*t} - 1) = v_p(a^d - 1) + v_p(t) = s + v_p(t) ≥ k =&gt; v_p(t) ≥ k - s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 2, p = 3: d = 2, s = v_3(3) = 1, sehingga ord_9(2) = 6 dan ord_{27}(2) = 18; latihan: hitung ord_{125}(2) dan ord_{49}(3).</p>
  <h4>Batas Cakupan</h4><p>Untuk p = 2, perlu penyesuaian kasus 4 | a^d - 1 sesuai Bab 3.</p>
  <h4>Keterkaitan</h4><p>Merupakan titik temu perdana antara paruh LTE dan paruh Ordo dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ord_{p^2}(a) selalu sama dengan p * ord_p(a) (gagal pada prima Wieferich seperti 2^{1092} === 1 mod 1093^2). Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Keterbagian Eksponen oleh Pembagi Prima Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan trik pembagi prima terkecil q | n untuk memaksa gcd(q - 1, n) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan pola klasik bahwa q | a^n - 1 dengan q prima terkecil memaksa q | a - 1.</p>
  <h4>Poin bahasan</h4><p>Pilih q = pembagi prima terkecil dari n; dari ord_q(a) | n dan ord_q(a) | q - 1, simpulkan ord_q(a) | gcd(n, q - 1) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi pembagi prima terkecil (smallest prime divisor) merupakan senjata utama olimpiade untuk meruntuhkan eksponen (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan q | n terkecil; tidak mungkin ada faktor prima q - 1 yang membagi n, maka gcd(n, q - 1) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan n | 2^n - 1 =&gt; n = 1; latihan: buktikan tidak ada n lebih dari 1 sehingga n | 3^n - 2^n atau cari semua n | 2^n + 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berhasil bila p | a^n - 1 memiliki faktor p yang sama dengan pembagi n.</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang pada Bab 9, Bab 11, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan kasus n = 1 atau pembagi prima genap q = 2 sebelum menyatakan kontradiksi. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Pembagi Prima dari n | a^n - b^n</h3></summary>
  <p><strong>Catatan:</strong> Memperluas argumen pembagi prima terkecil untuk kasus dua basis a dan b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keberadaan invers modulo q dan mereduksi (ab^{-1})^n === 1 (mod q).</p>
  <h4>Poin bahasan</h4><p>Pengamanan gcd(b, q) = 1; pemakaian invers modulo q; analisis kondisi b | n.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika gcd(a, b) = 1 dan q | a^n - b^n, otomatis q tak membagi b sehingga c === ab^{-1} (mod q) terdefinisi baik (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk c = ab^{-1} mod q, terapkan ord_q(c) | gcd(n, q - 1) = 1, sehingga q | a - b.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan tidak ada n lebih dari 1 sehingga n | 3^n - 2^n (pilih q prima terkecil dari n; karena gcd(2, q) = 1, c = 3*2^{-1} mod q memenuhi ord_q(c) | gcd(n, q-1) = 1 sehingga q | 3 - 2 = 1, kontradiksi); latihan: uji n | 5^n - 3^n untuk n ganjil.</p>
  <h4>Batas Cakupan</h4><p>Menuntut pengamanan awal bila a dan b tidak koprima.</p>
  <h4>Keterkaitan</h4><p>Meneruskan subbab C menuju masalah eksponensial dua basis di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan b^{-1} modulo q tanpa membuktikan q tak membagi b terlebih dahulu. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>E. Menyelesaikan Kondisi Ordo pada Bilangan Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batasan v_p(n) dari kedua ruas untuk membatasi kelipatan pembagi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus ketika d = ord_q(a) bukan 1 melainkan pembagi prima terkecil kedua.</p>
  <h4>Poin bahasan</h4><p>Pengurutan faktor prima n = q_1^{e_1} q_2^{e_2} ... q_r^{e_r}; eliminasi bertahap mulai dari q_1; analisis sisa kasus q_1 = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengurutkan q_1 kurang dari q_2 kurang dari ... kurang dari q_r, ord_{q_i}(a) hanya dapat menggunakan faktor prima berindeks kurang dari i (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuntaskan q_1 terlebih dahulu (sering kali memaksa q_1 = 2 atau 3), kemudian naik ke q_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n | 2^n + 1 (n lebih dari 1), prima terkecil q_1 harus 3 (misal n = 1, 3, 9, 27); sementara 7 tidak pernah membagi 2^n + 1 karena 2^n mod 7 in {1, 2, 4} untuk semua n. Jika n memuat prima kedua selain 3, kandidat terkecilnya adalah q_2 = 19, dan terbukti n = 171 = 9 * 19 memenuhi 171 | 2^{171} + 1; latihan: cek 9 | 2^9 + 1 = 513.</p>
  <h4>Batas Cakupan</h4><p>Pohon kasus bisa bercabang jika q_1 memiliki banyak kemungkinan kecil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mempersiapkan manipulasi FPB di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pembuktian setelah menemukan n = 3 tanpa mengecek apakah ada kelipatan 3 lain seperti n = 9 atau n = 27. Sumber acuan: (Khurmi, 2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kombinasi Ordo dan FPB pada Barisan a^n - 1 dan a^n + 1</h2></summary>
<p><strong>Catatan:</strong> Bab kedelapan membuktikan identitas FPB paling terkenal dalam teori bilangan olimpiade serta memakainya pada berbagai barisan eksponensial.</p>
  <details>
  <summary><h3>A. Identitas gcd(a^m - 1, a^n - 1) = a^{gcd(m,n)} - 1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas FPB klasik memakai algoritma Euclid pada eksponen maupun lewat ordo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan dan membuktikan gcd(a^m - 1, a^n - 1) = a^{gcd(m, n)} - 1 untuk semua a ≥ 2 dan m, n ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Bukti dengan algoritma Euclid (a^m - 1) mod (a^n - 1) = a^{m mod n} - 1; bukti alternatif melalui ord_d(a) untuk d pembagi bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat a ≥ 2 dan m, n bulat positif, berlaku gcd(a^m - 1, a^n - 1) = a^{gcd(m, n)} - 1 (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan a^m - a^n = a^n (a^{m-n} - 1); karena gcd(a, a^n - 1) = 1, FPB tidak berubah saat m diganti m - n.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung gcd(2^{12} - 1, 2^{18} - 1) = 2^6 - 1 = 63; latihan: cari gcd(3^{15} - 1, 3^{25} - 1) dan gcd(5^{14} - 1, 5^{21} - 1).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk basis bilangan bulat positif a ≥ 2; kasus a = 1 trivial (semua nol).</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat FPB dan ordo dari Bab 6; menjadi dasar subbab B–F.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus yang sama ke gcd(a^m + 1, a^n + 1) tanpa memperhatikan rasio paritas m / gcd(m,n). Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Identitas gcd(a^m + 1, a^n + 1) dan Rasio Ganjil-Genap</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai eksak gcd(a^m + 1, a^n + 1) berdasarkan paritas m/d dan n/d dengan d = gcd(m, n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapan FPB bernilai a^d + 1 dan kapan merosot menjadi 1 atau 2.</p>
  <h4>Poin bahasan</h4><p>Jika m/d dan n/d keduanya ganjil, FPB = a^d + 1; jika salah satu genap, FPB = 1 (a genap) atau 2 (a ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m, n positif dengan d = gcd(m, n), p pembagi prima ganjil bersama memaksa v_2(ord_p(a)) = v_2(m) + 1 = v_2(n) + 1 (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung v_2(m) dan v_2(n); jika berbeda, tidak ada prima ganjil yang membagi keduanya sehingga FPB hanya 1 atau 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi gcd(2^6 + 1, 2^{10} + 1) = 2^2 + 1 = 5 (rasio 3 dan 5 ganjil), sedangkan gcd(2^6 + 1, 2^4 + 1) = 1; latihan: cek gcd(3^6+1, 3^{10}+1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus FPB dua bilangan a^m - 1 dan a^n + 1 (subbab C).</p>
  <h4>Keterkaitan</h4><p>Melengkapi identitas subbab A dengan analisis paritas 2-adik.</p>
  <h4>Kesalahan umum</h4><p>Menjawab gcd(3^4 + 1, 3^6 + 1) = 1 padahal keduanya genap sehingga FPB sebenarnya 2. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Identitas Campuran gcd(a^m - 1, a^n + 1)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung FPB silang antara selisih dan jumlah pangkat melalui perbandingan v_2(ord_p(a)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kondisi eksak agar gcd(a^m - 1, a^n + 1) lebih dari 2.</p>
  <h4>Poin bahasan</h4><p>Bukti p | a^n + 1 =&gt; v_2(ord_p(a)) = v_2(n) + 1; syarat p | a^m - 1 =&gt; v_2(ord_p(a)) ≤ v_2(m); hasil a^d + 1 bila v_2(m) lebih dari v_2(n).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d = gcd(m, n), maka gcd(a^m - 1, a^n + 1) = a^d + 1 ketika v_2(m) lebih dari v_2(n), dan 1 atau 2 jika v_2(m) ≤ v_2(n) (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan v_2(m) dan v_2(n): bila v_2(m) ≤ v_2(n) mustahil ada prima ganjil bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek gcd(2^{12} - 1, 2^6 + 1) = 2^6 + 1 = 65 (karena v_2(12) = 2 lebih dari v_2(6) = 1); latihan: uji gcd(3^6 - 1, 3^4 + 1) = 2.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada basis bilangan bulat a yang sama di kedua bentuk.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh variasi FPB pangkat satu basis sebelum berpindah ke dua basis di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara syarat v_2(m) lebih dari v_2(n) dan v_2(m) ≥ v_2(n). Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Perluasan ke Dua Basis Koprima a^m - b^m</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi identitas FPB ke bentuk homogen a^m - b^m dengan gcd(a, b) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan gcd(a^m - b^m, a^n - b^n) = a^{gcd(m, n)} - b^{gcd(m, n)}.</p>
  <h4>Poin bahasan</h4><p>Reduksi algoritma Euclid homogen; pembuktian gcd(a, a^n - b^n) = 1; dampak pada bilangan bulat koprima.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika gcd(a, b) = 1 dan m, n ≥ 1, maka gcd(a^m - b^m, a^n - b^n) = a^{gcd(m,n)} - b^{gcd(m,n)} (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk m lebih dari n, kurangkan b^{m-n}(a^n - b^n) atau a^{m-n}(a^n - b^n) agar eksponen berkurang menjadi m - n.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung gcd(5^6 - 2^6, 5^9 - 2^9) = 5^3 - 2^3 = 117; latihan: hitung gcd(7^8 - 3^8, 7^{12} - 3^{12}).</p>
  <h4>Batas Cakupan</h4><p>Gagal bila gcd(a, b) lebih dari 1 kecuali faktor d^{min(m, n)} dikeluarkan terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Meneruskan subbab A dan dipakai pada pembuktian barisan Lucas di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan tanpa mengalikan faktor penyeimbang sehingga menyisakan suku tak homogen. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi FPB pada Syarat Keterbagian a^m - 1 | a^n - 1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa a^m - 1 membagi a^n - 1 jika dan hanya jika m membagi n untuk a ≥ 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai identitas FPB atau ordo untuk mengubah keterbagian eksponensial menjadi keterbagian linier.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi langsung: gcd(a^m - 1, a^n - 1) = a^m - 1 ≤&gt; a^{gcd(m,n)} - 1 = a^m - 1 ≤&gt; gcd(m, n) = m ≤&gt; m | n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ≥ 2, pernyataan (a^m - 1) | (a^n - 1) sepenuhnya ekuivalen dengan m | n (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Segera ganti syarat keterbagian dua bentuk pangkat berbasis sama menjadi syarat m | n.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan semua n sehingga (2^6 - 1) | (2^n - 1), yakni 6 | n; latihan: cari syarat m dan n agar (3^m + 1) | (3^n + 1).</p>
  <h4>Batas Cakupan</h4><p>Untuk a = 1 atau a = 0 tidak berlaku karena sifat ke-monotonan a^k rusak.</p>
  <h4>Keterkaitan</h4><p>Mempermudah reduksi syarat keterbagian dalam Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira (a^m + 1) | (a^n + 1) cukup memerlukan m | n tanpa syarat n/m ganjil. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>F. Soal Olimpiade: FPB Pasangan Bilangan Berpangkat Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah FPB berbentuk gcd(a^n + b, a^{n+1} + b) menggunakan eliminasi eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus ketergantungan pada variabel n untuk menemukan batas tetap FPB.</p>
  <h4>Poin bahasan</h4><p>Eliminasi a^n dengan kombinasi linier a(a^n + b) - (a^{n+1} + b) = b(a - 1); batas konstan untuk semua n.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam masalah FPB dinamis, setiap pembagi bersama d juga membagi kombinasi linier yang meniadakan suku eksponen (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan suku pertama dengan a lalu kurangkan suku kedua sehingga seluruh pangkat n lenyap.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan gcd(2^n + 3, 2^{n+1} + 3) membagi 3(2 - 1) = 3, sehingga hanya bernilai 1 atau 3; latihan: uji gcd(5^n + 7, 5^{n+1} + 7).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan barisan Fibonacci yang dibahas sekilas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengarah ke pembatasan faktor prima di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai teorema FPB satu basis pada bentuk a^n + b yang memiliki konstanta b != ±1. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Membatasi Faktor Prima Melalui Ordo dan Teorema Fermat-Euler</h2></summary>
<p><strong>Catatan:</strong> Bab kesembilan menggabungkan ordo dengan Teorema Fermat Kecil, Teorema Euler, dan kongruensi kuadratik ringan untuk menyaring kandidat faktor prima.</p>
  <details>
  <summary><h3>A. Penyaringan Faktor Prima dengan p === 1 (mod k)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pembatasan modulo terhadap setiap pembagi prima dari bilangan berpangkat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pembagi prima p dari a^q - 1 (q prima) hanya dapat berupa p | a - 1 atau p === 1 (mod q).</p>
  <h4>Poin bahasan</h4><p>Implikasi ord_p(a) | q =&gt; ord_p(a) in {1, q}; bila q, maka q | p - 1; kasus khusus bilangan Mersenne M_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pembagi prima p dari bilangan Mersenne 2^q - 1 (q prima ganjil) memenuhi p === 1 (mod 2q) karena p ganjil (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dulu gcd(a, p) = 1; ambil d = ord_p(a) pembagi q; simpulkan d = 1 atau d = q =&gt; p === 1 (mod q).</p>
  <h4>Contoh &amp; latihan</h4><p>Saring faktor prima 2^{11} - 1 = 2047: kandidat p === 1 (mod 22) hanya 23, 67, ... dan 23 | 2047 (23 * 89); latihan: faktorkan 2^{13} - 1 (prima) dan 2^{23} - 1.</p>
  <h4>Batas Cakupan</h4><p>Metode ini menyaring kandidat, bukan menentukan keprimaan secara deterministik untuk q raksasa.</p>
  <h4>Keterkaitan</h4><p>Berpangkal pada Bab 6 subbab B dan menjadi pengantar pembuktian infinitas prima subbab B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat p ganjil saat mengganti mod q menjadi mod 2q. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Bukti Infinitas Bilangan Prima Berbentuk nk + 1</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan argumen Euclid yang diperkuat ordo untuk membuktikan ada tak hingga prima di kelas kongruensi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan terdapat tak hingga banyak bilangan prima p === 1 (mod 2^m) dan p === 1 (mod q).</p>
  <h4>Poin bahasan</h4><p>Konstruksi bilangan uji N = (p_1 ... p_r)^{2^m} + 1 atau polinomial siklotomik sederhana Phi_q(x); pencarian faktor prima p | N.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti infinitas prima p === 1 (mod 2^m) tidak membutuhkan Teorema Dirichlet karena cukup memakai ordo pada x^{2^{m-1}} + 1 (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang pembagi prima ganjil p dari N; buktikan ord_p(x) = 2^m sehingga p === 1 (mod 2^m) dan p bukan salah satu p_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan tak hingga prima p === 1 (mod 4) melalui N = (2 p_1...p_r)^2 + 1 dan p === 1 (mod 8) melalui N = (2P)^4 + 1; latihan: kasus p === 1 (mod 3) dengan N = (3P)^2 + 3P + 1.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Dirichlet umum untuk semua gcd(a, d) = 1 memerlukan fungsi L-Dirichlet (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan sifat ordo Bab 6 subbab C ke teorema klasik teori bilangan.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencegah kemungkinan pembagi prima p | N membagi basis x saat mendefinisikan ord_p(x). Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>C. Menyingkirkan Faktor Prima dengan p === -1 (mod 4) atau mod 3</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kasus khusus p | a^2 + 1 dan p | a^2 + a + 1 untuk memotong ruang pencarian prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika p prima membagi a^2 + 1 (a bulat), maka p = 2 atau p === 1 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Bukti cepat via Teorema Fermat: a^{p-1} === (-1)^{(p-1)/2} === 1 (mod p) sehingga (p-1)/2 genap; analogi dengan p | a^2 + b^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima ganjil, p | a^2 + b^2 dengan gcd(a, b) = 1 memaksa ord_p(ab^{-1}) = 4 sehingga p === 1 (mod 4) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitkan langsung a^2 === -1 (mod p) dengan ord_p(a) = 4, lalu pakai ord_p(a) | p - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan setiap pembagi prima p != 3 dari a^2 + a + 1 memenuhi p === 1 (mod 3) karena ord_p(a) = 3; latihan: buktikan setiap pembagi prima ganjil dari a^4 + 1 memenuhi p === 1 (mod 8).</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan ordo dan Fermat Kecil tanpa mengembangkan seluruh hukum timbal balik kuadratik.</p>
  <h4>Keterkaitan</h4><p>Sangat sering digunakan bersama LTE untuk mengunci prima tunggal dalam Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus khusus p = 2 ketika menyatakan setiap pembagi prima a^2 + 1 kongruen 1 mod 4. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Batas Ordo untuk Ekspresi Bilangan Fermat dan Sierpinski</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembatasan modulo yang lebih tajam pada pembagi bilangan F_n = 2^{2^n} + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema Euler-Lucas bahwa setiap faktor prima F_n berbentuk k * 2^{n+2} + 1 untuk n ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Dari ord_p(2) = 2^{n+1} diperoleh p === 1 (mod 2^{n+1}); peningkatan p === 1 (mod 2^{n+2}) melalui (2^{(p-1)/2}) === 1 karena 2 adalah residu kuadratik mod p untuk p === 1 (mod 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Euler menghasilkan 2^{n+1} | p - 1, dan tambahan residu kuadratik 2 menaikkan pangkat 2 menjadi 2^{n+2} (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n ≥ 2, F_n memberi p === 1 (mod 8), sehingga 2 = r^2 (mod p), maka r^{2^{n+2}} === 2^{2^{n+1}} === 1 dengan ordo tepat 2^{n+2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Saring faktor prima F_5 = 2^{32} + 1: k * 128 + 1 memberi kandidat 641 (k = 5), dan 641 | F_5; latihan: verifikasi 274177 | F_6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji keprimaan Pepin secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Puncak aplikasi ordo pada keluarga bilangan khusus sebelum masuk Teorema Zsigmondy.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor 2^{n+2} pada F_1 = 5 yang hanya memenuhi p === 1 (mod 4), bukan mod 8. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Teorema Euler sebagai Batas Atas Ordo pada Modulus Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat ord_n(a) | phi(n) serta fungsi Carmichael ringan lambda(n) untuk menajamkan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi kemungkinan nilai k dalam kongruensi a^k === 1 (mod n) ketika n bukan bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Definisi phi(n); perbandingan ord_n(a) terhadap phi(n) dan lcm(phi(p_i^{e_i})); contoh nilai ketat di n = 8, 12, 15.</p>
  <h4>Definisi &amp; notasi</h4><p>Meski ord_n(a) | phi(n) selalu benar, nilai maksimum ord_n(a) untuk modulus komposit sering jauh lebih kecil daripada phi(n) (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ord_n(a) = lcm(ord_{p_i^{e_i}}(a)) agar batas atas langsung mengetat tanpa perlu menghafal fungsi Carmichael.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 15, phi(15) = 8 tetapi lcm(phi(3), phi(5)) = lcm(2, 4) = 4, sehingga a^4 === 1 (mod 15) untuk semua gcd(a, 15) = 1; latihan: cek n = 24.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai penyaring; tidak membangun teori grup siklik (Z/nZ)*.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan memberi latar mengapa pembagi prima primitif (Bab 10) istimewa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selalu ada elemen berordo phi(n) untuk setiap bilangan bulat n. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teorema Zsigmondy dan Pembagi Prima Primitif</h2></summary>
<p><strong>Catatan:</strong> Bab kesepuluh memperkenalkan Teorema Zsigmondy (Birkhoff-Vandiver) sebagai senjata eksistensi pembagi prima berordo tepat n.</p>
  <details>
  <summary><h3>A. Pengertian Pembagi Prima Primitif</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pembagi prima p dari a^n - b^n yang belum pernah membagi suku lebih awal a^k - b^k (1 ≤ k kurang dari n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah suatu prima p merupakan pembagi prima primitif dari pasangan (a, b, n).</p>
  <h4>Poin bahasan</h4><p>Hubungan ekuivalen: p primitif ≤&gt; ord_p(ab^{-1}) = n; konsekuensi otomatis p === 1 (mod n) serta p lebih dari n.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu bilangan prima p disebut pembagi prima primitif dari a^n - b^n bila p | a^n - b^n dan p tak membagi a^k - b^k untuk setiap 1 ≤ k kurang dari n (Birkhoff & Vandiver, 1904).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji semua pembagi sejati dari n: cukup verifikasi p tak membagi a^{n/q} - b^{n/q} untuk setiap pembagi prima q dari n.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa 2^5 - 1 = 31 (p = 31 primitif, ord = 5) dan 2^6 - 1 = 63 = 3^2 * 7 (tak ada primitif karena ord_3 = 2, ord_7 = 3); latihan: uji 2^{10} - 1.</p>
  <h4>Batas Cakupan</h4><p>Syarat dasar gcd(a, b) = 1 dan a lebih dari b lebih dari 0 selalu diasumsikan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung konsep ordo Bab 6–9 menuju Teorema Zsigmondy subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap pembagi prima terbesar dari a^n - 1 pasti primitif (gagal pada 2^6 - 1 = 63 di mana 7 tidak primitif). Sumber acuan: (Birkhoff & Vandiver, 1904).</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan Formal Teorema Zsigmondy</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk selisih a^n - b^n lengkap dengan tepat dua pengecualian klasiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan Teorema Zsigmondy secara persis beserta syarat pengecekan kedua kasus pengecualian.</p>
  <h4>Poin bahasan</h4><p>Pengecualian 1: (a, b, n) = (2, 1, 6); Pengecualian 2: n = 2 dan a + b merupakan pangkat dari 2; syarat a lebih dari b lebih dari 0 dan gcd(a, b) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Zsigmondy–Birkhoff–Vandiver menjamin keberadaan minimal satu pembagi prima primitif untuk a^n - b^n pada semua kasus kecuali (2, 1, 6) serta n = 2 dengan a + b = 2^k (Birkhoff & Vandiver, 1904).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memanggil teorema, tulis verifikasi eksplisit bahwa n != 6 (atau (a, b) != (2, 1)) dan bila n = 2, a + b bukan pangkat 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan 2^{12} - 1 memiliki primitif (yakni 13, ord = 12) dan 3^6 - 1 memiliki primitif (yakni 7, ord = 6); latihan: cek (a, b, n) = (3, 1, 2).</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh Zsigmondy memakai polinomial siklotomik dan disajikan secara kerangka saja di subbab E.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan utama pada subbab C, D, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan pengecekan kasus pengecualian n = 2 dan (2, 1, 6) sehingga bukti olimpiade terkena pemotongan nilai. Sumber acuan: (Birkhoff & Vandiver, 1904).</p>
  </details>
  <details>
  <summary><h3>C. Teorema Zsigmondy untuk Jumlah Pangkat a^n + b^n</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan versi jumlah a^n + b^n langsung dari versi selisih pada eksponen 2n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Zsigmondy pada a^n + b^n dengan satu-satunya pengecualian (a, b, n) = (2, 1, 3).</p>
  <h4>Poin bahasan</h4><p>Catatan pembagi primitif dari a^{2n} - b^{2n} pasti membagi a^n + b^n (karena tak membagi a^n - b^n); pengecualian 2n = 6 =&gt; (2, 1, 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a lebih dari b lebih dari 0, gcd(a, b) = 1, n ≥ 2, bilangan a^n + b^n memiliki pembagi prima p yang tak membagi a^k + b^k (1 ≤ k kurang dari n) kecuali (a, b, n) = (2, 1, 3) (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panggil Zsigmondy versi selisih pada a^{2n} - b^{2n}; karena 2n ≥ 4, pengecualian n = 2 otomatis gugur dan tersisa (2, 1, 6) yakni 2^3 + 1 = 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan 2^5 + 1 = 33 punya prima primitif 11 (ord = 10), sementara 2^3 + 1 = 9 gagal karena 3 | 2^1 + 1; latihan: temukan primitif 2^9 + 1 dan 3^3 + 1.</p>
  <h4>Batas Cakupan</h4><p>Kasus n = 1 trivial (a + b bisa berupa pangkat 2).</p>
  <h4>Keterkaitan</h4><p>Menutup celah untuk persamaan eksponensial berbentuk a^n + b^n = c^m.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pengecualian a + b = 2^k pada versi jumlah (yang justru hanya terjadi di versi selisih n = 2). Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Zsigmondy: Membuktikan a^n - 1 Tidak Sama dengan b^k</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pembagi prima primitif untuk menjamin nilai v_p = 1 atau ketidakcocokan eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan eksponensial seperti 2^n - 1 = 3^m atau a^n - b^n = c^k secara singkat.</p>
  <h4>Poin bahasan</h4><p>Kombinasi Zsigmondy + LTE: bila ada prima primitif p, bandingkan v_p yang harus genap/kelipatan k terhadap batas p.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak soal olimpiade yang sulit diselesaikan lewat modulo biasa langsung runtuh oleh eksistensi satu prima p dengan ord_p(a) = n (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klaim keberadaan p primitif, terapkan p === 1 (mod n), lalu gunakan informasi keterbagian atau pertidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan satu-satunya solusi 2^n - 1 = 3^m adalah (n, m) = (2, 1): untuk n ≥ 3 selain 6 ada p primitif != 3, cek n = 6 =&gt; 63 bukan pangkat 3; latihan: selesaikan 2^n + 1 = 3^m.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan Zsigmondy di olimpiade kadang dilarang oleh juri lokal bila soal memang dirancang untuk bukti elementer.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan Bab 14 tentang kapan memakai Zsigmondy versus LTE murni.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa solusi kecil n = 1, 2, 3, 6 secara manual sebelum menerapkan argumen umum. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Kerangka Pembuktian Zsigmondy via Polinomial Siklotomik</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran bagaimana polinomial siklotomik Phi_n(a, b) dan LTE saling menyokong di balik layar Teorema Zsigmondy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran Phi_n(x) dan faktor prima terbesar P(n) yang membagi n serta Phi_n.</p>
  <h4>Poin bahasan</h4><p>Definisi Phi_n(a, b) = prod_{d|n} (a^d - b^d)^{mu(n/d)}; fakta bahwa pembagi prima non-primitif dari Phi_n hanya dapat berupa pembagi prima terbesar P(n) dari n dengan v_{P(n)}(Phi_n) ≤ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Birkhoff dan Vandiver membuktikan bahwa jika p | Phi_n(a, b) tidak primitif, maka p = P(n) dan dengan LTE tepat v_p(Phi_n) = 1 untuk n ≥ 3 (Birkhoff & Vandiver, 1904).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ukuran bawah |Phi_n(a, b)| ≥ (a - b)^{phi(n)} terhadap P(n) untuk menghasilkan kontradiksi bagi n cukup besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji n = 6, a = 2, b = 1: Phi_6(2) = 2^2 - 2 + 1 = 3 = P(6) sehingga tidak ada prima primitif; latihan: hitung Phi_4(a) dan Phi_5(a).</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan kerangka konseptual; verifikasi semua kasus kecil numerik dirujuk ke makalah asli 1904.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keterkaitan mendalam antara LTE (Bab 2) dan Zsigmondy (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira Phi_n(a, b) sendiri selalu bebas dari faktor prima yang membagi n. Sumber acuan: (Birkhoff & Vandiver, 1904).</p>
  </details>
  <details>
  <summary><h3>F. Menangani Pengecualian (2, 1, 6) dan Etika Pemakaian Teorema</h3></summary>
  <p><strong>Catatan:</strong> Membahas kapan Teorema Zsigmondy sebaiknya dihindari dan diganti dengan bukti elementer yang lebih transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko pemakaian teorema besar dalam penilaian lomba dan menyajikan alternatif elementer saat tersedia.</p>
  <h4>Poin bahasan</h4><p>Daftar kompetisi yang menerima Zsigmondy tanpa bukti vs yang meminta bukti; latihan mengganti Zsigmondy dengan modulo sederhana atau LTE.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tingkat nasional dan IMO, memakai teorema seperti LTE atau Zsigmondy memerlukan kecermatan syarat dan kadang bukti singkat (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan terlebih dahulu: apakah cukup dengan p = pembagi prima ganjil dari a^n - 1 yang tak membagi a - 1? Bila ya, tak perlu Zsigmondy.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan 2^n - 1 = 5^m (n, m ≥ 1): cek mod 4 memberi 2^n === 1 (mod 4) yang mustahil untuk n ≥ 2, dan n = 1 memberi 1 = 5^m (mustahil), sehingga tak ada solusi tanpa perlu Zsigmondy; latihan: buktikan tidak ada solusi 2^n + 1 = 7^m lewat mod 3 atau mod 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan aturan resmi satu organisasi lomba tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mempersiapkan integrasi lintas-teknik di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'menurut Zsigmondy selesai' tanpa merinci variabel a, b, n, maupun pengecekan dua pengecualian. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Interaksi LTE dan Ordo pada Persamaan Eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab kesebelas memadukan dua senjata utama buku—LTE untuk mengukur v_p dan Ordo untuk mengunci eksponen—dalam menyelesaikan persamaan eksponensial.</p>
  <details>
  <summary><h3>A. Menentukan Solusi Bilangan Bulat p^a ± q^b = r^c</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pengecekan modulo kecil untuk menemukan paritas lalu LTE untuk mengunci pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan eksponensial tiga prima klasik secara lengkap dan sistematis.</p>
  <h4>Poin bahasan</h4><p>Analisis mod 3, mod 4, mod 8 untuk membatasi paritas a, b; penerapan LTE v_q(r^c - p^a) = v_q(r^{d} - p^{d}) + v_q(c/d); kasus kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada persamaan eksponensial tiga variabel, modulo kecil memaksa eksponen genap sehingga pemfaktoran selisih kuadrat dapat dijalankan (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji mod 2, 3, 4 terlebih dahulu; jika salah satu eksponen terkunci genap, faktorkan; jika tidak, cari prima pembagi selisih lalu pakai LTE.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan 3^x - 2^y = 1 (Catalan kasus khusus): untuk y ≥ 2 =&gt; 3^x === 1 (mod 4) =&gt; x = 2k, faktorkan (3^k-1)(3^k+1) = 2^y; latihan: cari semua solusi 2^x + 1 = y^2.</p>
  <h4>Batas Cakupan</h4><p>Konjektur Catalan umum (Teorema Mihailescu) tidak dipakai sebagai jalan pintas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2–4 (LTE) dan Bab 6–9 (Ordo) menjadi satu alur kerja nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan solusi tunggal hanya setelah mencoba x, y ≤ 4 tanpa bukti ketiadaan solusi besar. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>B. Menganalisis Bentuk x^n ± y^n = p^k dengan LTE</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika x^n + y^n = p^k (n ganjil, gcd(x, y) = 1, p prima ganjil), maka n harus berupa pangkat dari p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pengangkatan pangkat p pada jumlah eksponen ganjil untuk mereduksi n.</p>
  <h4>Poin bahasan</h4><p>Ambil sembarang pembagi prima q | x + y =&gt; q | p^k =&gt; q = p =&gt; x + y = p^s; terapkan LTE v_p(x^n + y^n) = s + v_p(n) = k; bandingkan ukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima ganjil, n ganjil, gcd(x, y) = 1, x^n + y^n = p^k memaksa n = p^t untuk suatu t ≥ 0 (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis n = p^t * m (m ganjil, gcd(m, p) = 1); tunjukkan m = 1 menggunakan pertidaksamaan (x^n + y^n) lebih dari p^s.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan jika 3^k = x^n + y^n (x, y ≥ 1, gcd(x,y) = 1, n lebih dari 1), maka n = 3^t; latihan: selesaikan kasus m = 3 dan periksa batas p^s ≥ x + y.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan n ganjil; untuk n genap, p | x^n + y^n tidak dapat disederhanakan lewat LTE jumlah.</p>
  <h4>Keterkaitan</h4><p>Contoh langsung dari Bab 4 subbab D yang ditingkatkan menjadi teknik penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus x + y = 1 yang hanya mungkin bila salah satu variabel 0 atau negatif. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Mereduksi Basis a^n - 1 dengan Ordo Sebelum Memakai LTE</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi situasi ketika p tak membagi a - 1 dengan mengangkat basis ke a^d di mana d = ord_p(a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi v_p(a^n - 1) untuk sebarang prima p (dengan gcd(a, p) = 1) dan eksponen n.</p>
  <h4>Poin bahasan</h4><p>Syarat p | a^n - 1 ≤&gt; d | n; tulis n = d * m; terapkan LTE pada (a^d)^m - 1^m =&gt; v_p(a^n - 1) = v_p(a^d - 1) + v_p(m).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus lengkap valuasi p-adik: jika d = ord_p(a) membagi n, maka v_p(a^n - 1) = v_p(a^d - 1) + v_p(n/d) = v_p(a^d - 1) + v_p(n) (untuk p ganjil, karena d | p - 1 sehingga v_p(d) = 0) (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) pastikan d | n, (2) faktorkan n = d*m, (3) terapkan LTE pada A = a^d, B = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_3(2^{18} - 1): ord_3(2) = 2 | 18, maka v_3((2^2)^9 - 1) = v_3(3) + v_3(9) = 1 + 2 = 3; latihan: hitung v_5(2^{100} - 1) dan v_7(3^{42} - 1).</p>
  <h4>Batas Cakupan</h4><p>Untuk p = 2, d = 1 sehingga langsung menggunakan aturan Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara eksplisit konsep Ordo Bab 6 dan LTE Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus v_p(a^d - 1) + v_p(n) sebelum memverifikasi bahwa d | n (jika d tak membagi n, v_p = 0). Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Mencari Solusi dari Persamaan Berbentuk a^n - 1 = b^m</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pasangan ordo dan valuasi p-adik untuk menekan pertumbuhan dua pangkat sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani persamaan berbentuk a^n - 1 | b^n - 1 atau a^n - 1 = p^k q^l.</p>
  <h4>Poin bahasan</h4><p>Pengambilan p pembagi a^n - 1; pemakaian v_p(a^n - 1) = v_p(a^d - 1) + v_p(n); pembatasan eksponen n oleh fungsi logaritmik/linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi v_p(a^n - 1) dan ukuran pertumbuhan eksponensial a^n - 1 membatasi n ke rentang kecil yang dapat diuji langsung (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pertumbuhan: bandingkan laju eksponensial a^n terhadap laju linier/polinomial n * C.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan 2^n - 1 = 7^m (n, m ≥ 1): mod 8 memaksa n = 3k karena ord_7(2) = 3, lalu v_7(2^{3k} - 1) = v_7(7) + v_7(k) = 1 + v_7(k) = m sehingga 7^{m-1} ≤ k, sementara 7^m = 8^k - 1 ≥ 7*k tumbuh jauh lebih cepat sehingga hanya k = 1, yakni (n, m) = (3, 1); latihan: uji 3^n - 1 = 2^m.</p>
  <h4>Batas Cakupan</h4><p>Persamaan umum a^x - b^y = 1 (Catalan) tidak diklaim selesai penuh di subbab ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan pertumbuhan di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira v_p(n) dapat tumbuh secepat n padahal p^{v_p(n)} ≤ n. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Keterbagian (a^n - 1) / (a - 1) Berbentuk Pangkat</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan trik bahwa faktor prima yang membagi dua buah kurung harus membagi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kapan repunit (a^n - 1)/(a - 1) dapat berupa pangkat sempurna atau kelipatan prima tertentu.</p>
  <h4>Poin bahasan</h4><p>Identitas gcd((a^n - 1)/(a - 1), a - 1) = gcd(n, a - 1); pemakaian LTE untuk menentukan v_p((a^n - 1)/(a - 1)) = v_p(n) ketika p | a - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari Teorema LTE, setiap prima ganjil p | a - 1 memenuhi v_p((a^n - 1)/(a - 1)) = v_p(n) (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi v_p(a^n - 1) - v_p(a - 1) langsung menghasilkan v_p(n) tanpa menghitung ekspansi polinomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan jika p ganjil membagi a - 1 dan (a^n - 1)/(a - 1) = p^k, maka p | n; latihan: periksa apakah (3^n - 1)/2 = 3^k punya solusi n lebih dari 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema Ljunggren atau Nagell mengenai persamaan repunit umum.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum metode eksponen menurun di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus p = 2 saat 4 tak membagi a - 1. Sumber acuan: (Khurmi, 2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Metode Eksponen Menurun (Infinite Descent pada Pangkat)</h2></summary>
<p><strong>Catatan:</strong> Bab kedua belas membahas strategi penurunan tak hingga—khususnya teknik Vieta Jumping yang tidak dibahas di sini melainkan penurunan valuasi dan eksponen pangkat.</p>
  <details>
  <summary><h3>A. Gagasan Penurunan pada Eksponen Bilangan Bulat Positif</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat keterurutan baik (well-ordering principle) pada eksponen bulat non-negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonstruksi solusi baru dengan eksponen strictly lebih kecil dari solusi minimal.</p>
  <h4>Poin bahasan</h4><p>Prinsip solusi minimal; perbandingan dengan penurunan pada basis; syarat eksponen tetap bulat non-negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode infinite descent membuktikan ketiadaan solusi positif dengan menghasilkan solusi lain yang memiliki nilai parameter positif lebih kecil (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Asumsikan ada solusi dengan n positif terkecil; gunakan keterbagian/LTE/ordo untuk menemukan n' dengan 0 kurang dari n' kurang dari n.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan jika x, y, z ≥ 1 dan 2^x + 2^y = 2^z maka selalu terjadi reduksi sampai x = y = z - 1; latihan: buktikan ketiadaan solusi positif x^3 + 2y^3 = 4z^3.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada penurunan eksponen dan valuasi, bukan Vieta Jumping.</p>
  <h4>Keterkaitan</h4><p>Meneruskan metode pembagi prima terkecil dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan nilai variabel namun lupa membuktikan variabel baru masih tetap bilangan bulat positif. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Ordo dalam Bukti Tidak Adanya Solusi a^n === 1</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan d = ord_p(a) kurang dari n untuk menggantikan eksponen besar n dengan bilangan lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah berbentuk 'berlaku untuk semua n ≥ 1' atau 'tidak ada n lebih dari 1'.</p>
  <h4>Poin bahasan</h4><p>Pemilihan pembagi prima p | n; penurunan n -&gt; ord_p(a) kurang dari p ≤ n; perolehan kontradiksi pada n minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p pembagi prima dari n dan p | a^n - 1, selalu berlaku ord_p(a) ≤ p - 1 kurang dari p ≤ n sehingga penurunan beruntun pasti berhenti di 1 (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil n lebih dari 1 terkecil yang memenuhi kondisi; temukan prima p | n sehingga d = ord_p(a) kurang dari n ikut memenuhi kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan untuk setiap n ganjil lebih dari 1, n tak pernah membagi 3^n - 1 (ambil prima terkecil q | n; maka q ≥ 3 dan ord_q(3) | gcd(n, q-1) = 1 sehingga q | 2, kontradiksi); latihan: cari apakah ada n genap lebih dari 1 dengan n | 3^n - 1.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan sifat agar syarat tetap bertahan saat n diganti menjadi d.</p>
  <h4>Keterkaitan</h4><p>Penerapan berantai dari Bab 7 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa apakah kondisi awal seperti n | a^n - 1 benar-benar ikut menurun ke d. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Valuasi 2-Adik dan p-Adik</h3></summary>
  <p><strong>Catatan:</strong> Membagi semua variabel dengan p hingga salah satu variabel menjadi tak habis dibagi p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus faktor prima bersama dengan memilih solusi ber-sum v_p terkecil.</p>
  <h4>Poin bahasan</h4><p>Kasus x^k + y^k = p z^k; pembuktian p | x, p | y, p | z; pembagian (x/p, y/p, z/p) yang menurunkan nilai v_p(z).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan solusi (x, y, z) dengan jumlah valuasi atau nilai z terkecil merupakan teknik baku Fermat dalam teori bilangan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan p membagi setiap suku lewat modulo p^2 atau p^k, lalu definisikan (x_1, y_1, z_1) = (x/p, y/p, z/p).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan persamaan x^3 + 3y^3 + 9z^3 = 0 hanya punya solusi trivial (0,0,0); latihan: buktikan x^3 + 2y^3 + 4z^3 = 0 hanya trivial.</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan homogen, solusi trivial (0,0,0) selalu dikecualikan sebelum descent.</p>
  <h4>Keterkaitan</h4><p>Melengkapi descent eksponen dengan descent valuasi pada persamaan pangkat.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan descent pada persamaan non-homogen seperti x^3 + 3y^3 = 9z^3 + 1 tanpa mengecek sisa konstan. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Teknik Turun-Eksponen pada Soal x | y^n + 1</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan soal terkenal dengan dua variabel yang saling membagi pangkat satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan langkah pengurangan nilai x dan y secara bergantian menggunakan faktor prima terbesar atau terkecil.</p>
  <h4>Poin bahasan</h4><p>Analisis n | (a^n - 1) dan variasi n^2 | 2^n + 1; penggunaan v_p(2^n + 1) untuk membatasi v_p(n) secara rekursif.</p>
  <h4>Definisi &amp; notasi</h4><p>Soal IMO klasik 1990/3 (menentukan semua n lebih dari 1 sehingga n^2 | 2^n + 1) dipecahkan tuntas lewat kombinasi ordo dan LTE pada pembagi prima terkecil (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan p pembagi prima terkecil n; tunjukkan p = 3, lalu periksa pembagi prima terkecil q dari n/3^a memakai v_3(2^n + 1) = 1 + v_3(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi n = 3 memenuhi 3^2 = 9 | 2^3 + 1 = 9, sementara untuk n = 9 diperoleh v_3(2^9 + 1) = 1 + 2 = 3 kurang dari 4 = v_3(9^2); latihan: cek apakah ada kelipatan 3 lain.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke persamaan umum k^m | a^n + 1 dengan k bebas.</p>
  <h4>Keterkaitan</h4><p>Salah satu mahkota buku ini yang memadukan Ordo, LTE, dan descent.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika n = 3 gagal di n = 9 maka otomatis semua kelipatan 3^k gagal tanpa mengecek faktor prima baru q. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>E. Membuktikan Ketunggalan Eksponen melalui Kontradiksi Valuasi</h3></summary>
  <p><strong>Catatan:</strong> Mengunci eksponen dalam bentuk n = p^k ketika setiap faktor prima q != p menyebabkan penurunan tak mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus faktor prima yang tidak diizinkan dengan satu argumen kontradiksi bersih.</p>
  <h4>Poin bahasan</h4><p>Tulis n = p^k * m dengan gcd(m, p) = 1; andaikan m lebih dari 1, pilih prima q | m, dan peroleh kontradiksi pada v_q atau ord_q.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan pangkat p dari bagian koprima m adalah teknik standar yang mempermudah pemakaian Lemma Dasar Bab 1 (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan m = 1 dengan kontradiksi; setelah itu tinggal menyelesaikan kasus bersih n = p^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kasus konkret a = 4, q = 3, m = 3: v_3(4^3 - 1) = v_3(63) = 2 = v_3(3) + v_3(3), sedangkan bila m = 9 diperoleh v_3(4^9 - 1) = 3 sementara v_3(9) = 2, dan untuk m = 27 diperoleh v_3(4^{27} - 1) = 4; latihan: uji kapan v_5(6^m - 1) = 1 + v_5(m) tidak dapat dibagi 5^m.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus ketika m memiliki tak hingga banyak kandidat yang tidak dibatasi pertidaksamaan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan bahan dari Bab 1 dan Bab 11; menyiapkan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan m = 1 atau n = 1 di awal bukti. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>F. Ciri-Ciri Soal yang Cocok untuk Metode Eksponen Menurun</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi kapan harus mencoba descent dibandingkan langsung memakai LTE atau Zsigmondy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi struktur simetris atau pembagian melingkar yang mengindikasikan solusi minimal.</p>
  <h4>Poin bahasan</h4><p>Indikator: eksponen muncul sekaligus sebagai pembagi; bentuk homogen x^n + y^n = k z^n; pertanyaan 'semua bilangan bulat positif n'.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengenalan pola awal mencegah pemborosan waktu pada metode yang tidak menyentuh inti hambatan soal (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek 3 pertanyaan sebelum descent: (1) ada solusi kecil? (2) sifat tetap invariant saat diturunkan? (3) ukuran turun ketat?</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasikan 4 soal nyata: (1) v_3(10^9 - 1) = 4 -&gt; LTE langsung; (2) x^3 + 3y^3 + 9z^3 = 0 -&gt; descent valuasi 3-adik; (3) n | 3^n - 1 (n ganjil) -&gt; descent ordo; (4) v_2(7^4 - 1) = 5 -&gt; LTE p = 2 langsung. Latihan: rancang satu contoh persamaan homogen untuk descent.</p>
  <h4>Batas Cakupan</h4><p>Bersifat heuristik strategis, bukan teorema formal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar Bab 13 tentang pertidaksamaan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan descent pada soal yang tidak memiliki sifat keterurutan baik pada variabel turunannya. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pertidaksamaan Eksponensial dan Penaksiran Besar v_p</h2></summary>
<p><strong>Catatan:</strong> Bab ketiga belas menghubungkan batas atas valuasi p-adik dengan ketaksamaan pertumbuhan pangkat untuk mematikan seluruh nilai n besar.</p>
  <details>
  <summary><h3>A. Pertidaksamaan Dasar p^{v_p(n)} ≤ n</h3></summary>
  <p><strong>Catatan:</strong> Memakai batas paling sederhana namun amat kuat: pangkat prima pembagi n tidak mungkin melebihi n sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi ruas pangkat eksponensial ketika nilai kanannya hanya mengandung v_p(n).</p>
  <h4>Poin bahasan</h4><p>Bukti trivial p^{v_p(n)} ≤ n untuk n ≥ 1; bentuk logaritmik v_p(n) ≤ log_p(n); penggabungan dengan hasil LTE.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas dasar p^{v_p(n)} ≤ n merupakan jembatan paling umum dari persamaan valuasi ke ketaksamaan bilangan real (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali muncul k = v_p(n) di eksponen, segera ganti dengan p^k ≤ n atau k ≤ log_p(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji numerik batas p^{v_p(n)} ≤ n untuk a = 3, p = 2: jika 3^k ≤ 1 + k, maka untuk k = 1 diperoleh 3 lebih dari 2 sehingga tidak ada k ≥ 1 yang memenuhi; hanya k = 0 (3^0 = 1 ≤ 1) yang lolos. Latihan: tentukan semua k ≥ 0 agar 2^k ≤ 3 + k (yakni k = 0, 1, 2).</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya untuk n bulat positif (bukan n = 0).</p>
  <h4>Keterkaitan</h4><p>Menjadi senjata penutup bagi banyak bukti LTE di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan p^{v_p(n)} kurang dari n padahal kesamaan tercapai saat n adalah pangkat murni dari p. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan Pertumbuhan a^n terhadap Polinomial n^k</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan fungsi eksponensial melampaui fungsi polinomial secara mutlak menggunakan induksi atau binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ketaksamaan akhir yang tersisa sesudah LTE mereduksi suatu persamaan menjadi bentuk n^k ≥ a^n.</p>
  <h4>Poin bahasan</h4><p>Induksi dasar 2^n lebih dari n^2 untuk n ≥ 5; pemakaian Teorema Binomial (1 + h)^n ≥ 1 + nh + n(n-1)h^2/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi binomial parsial memberikan batas bawah eksponensial yang sepenuhnya elementer tanpa kalkulus (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai n_0 di mana ruas kanan pertama kali menyalip ruas kiri, lalu buktikan rasio pertumbuhan f(n+1)/f(n) ≥ g(n+1)/g(n) untuk n ≥ n_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan 3^n lebih dari n^3 untuk semua n ≥ 4 dan 2^n lebih dari n^3 untuk n ≥ 10; latihan: cari n_0 terkecil agar 5^n lebih dari 100 n^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan turunan l'Hopital karena tujuan pembuktian olimpiade tetap elementer.</p>
  <h4>Keterkaitan</h4><p>Menyokong subbab C dan D dalam memangkas kandidat nilai n kecil.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketaksamaan berlaku untuk semua n ≥ 1 tanpa memeriksa satu per satu n kurang dari n_0. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>C. Menaksir v_p(a^n - 1) dari Atas untuk Bilangan Besar</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ukuran mutlak |a^n - 1| dan batas LTE untuk menaksir pangkat tertinggi suatu prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa v_p(a^n - 1) ≤ v_p(a^d - 1) + log_p(n) dengan ketaksamaan ketat.</p>
  <h4>Poin bahasan</h4><p>Kombinasi v_p(a^n - 1) = v_p(a^d - 1) + v_p(n) dan v_p(n) ≤ log_p(n); perbandingan antara n dan d.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertumbuhan v_p(a^n - 1) hanya logaritmik terhadap n sementara a^n - 1 sendiri tumbuh eksponensial (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan suku konstan C = v_p(a^d - 1) dari suku yang bergantung pada n yakni v_p(n) ≤ log_p(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan untuk a = 2, p = 3 dan n ≥ 6 tidak mungkin 2^n - 1 = 3^k karena 3^k ≤ 3 * n kurang dari 2^n - 1; latihan: cek batas serupa untuk 5^k = 3^n - 2^n.</p>
  <h4>Batas Cakupan</h4><p>Taksiran ini hanya valid untuk satu prima p tunggal, bukan hasil kali seluruh pembagi prima.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan mengapa banyak persamaan a^n - 1 = p^k hanya memiliki solusi kecil.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku awal v_p(a^d - 1) saat menaksir batas atas. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Besar v_p(n!) dengan Rumus Legendre</h3></summary>
  <p><strong>Catatan:</strong> Mengingat dan memanfaatkan batas atas v_p(n!) kurang dari n/(p - 1) ketika LTE bertemu faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan v_p(a^n - 1) terhadap v_p(n!) dalam soal olimpiade yang mencampur eksponen dan faktorial.</p>
  <h4>Poin bahasan</h4><p>Rumus Legendre v_p(n!) = sum_{k≥1} floor(n / p^k); identitas v_p(n!) = (n - s_p(n))/(p - 1); batas atas ketat kurang dari n/(p - 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Legendre menghubungkan valuasi p-adik faktorial dengan jumlah digit basis p, s_p(n) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan deret geometri tak hingga: sum_{k=1}^{inf} n/p^k = n/(p - 1), dan ketidaksamaan ketat selalu berlaku karena n ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan v_2(100!) = 97 kurang dari 100 dengan v_2(3^{100} - 1) = 4; latihan: buktikan tidak ada n ≥ 7 sehingga n! | 2^n - 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teorema Kummer untuk koefisien binomial secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap penting bagi soal campuran faktorial-eksponensial di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis v_p(n!) ≤ n/(p - 1) sebagai kesamaan saat n adalah kelipatan p. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Eliminasi Kasus Kecil dengan Tabel dan Modulo</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi pemeriksaan sisa kasus n kurang dari n_0 secara bersih tanpa ada nilai yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan uji enumerasi kasus kecil yang ringkas, terbaca, dan mudah diverifikasi juri.</p>
  <h4>Poin bahasan</h4><p>Strategi membuang n yang tidak lolos paritas/modulo sebelum menghitung nilai besar; penyusunan tabel ringkas n, nilai ekspresi, alasan gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan umum di olimpiade bukan pada argumen asimtotik melainkan terlewatnya satu kasus kecil n ≤ 6 (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel berurutan dari n = 1 hingga n_0 - 1; tandai setiap baris dengan alasan konkret (mis. mod 3, genap, atau hasil numerik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pertidaksamaan 2^n lebih dari n^3, verifikasi batas menunjukkan n = 8: 256 kurang dari 512 (gagal), n = 9: 512 kurang dari 729 (gagal), dan n = 10: 1024 lebih dari 1000 (pertama kali benar untuk semua n ≥ 10); latihan: periksa n = 1..5 pada 3^n - 1 = 2^m (solusi n = 1 -&gt; 2, n = 2 -&gt; 8).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan kalkulator atau komputer karena ditujukan untuk ujian tertulis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar Bab 14 tentang pemilihan strategi.</p>
  <h4>Kesalahan umum</h4><p>Melewati n = 1 atau menulis 'mudah dicek' untuk kasus tepi yang sebenarnya memuat solusi. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Menyusun Strategi Pemilihan Teknik (LTE, Ordo, Zsigmondy, Sisa)</h2></summary>
<p><strong>Catatan:</strong> Bab keempat belas menyediakan peta keputusan praktis agar pembaca tidak tersesat memilih teknik saat menghadapi soal olimpiade baru.</p>
  <details>
  <summary><h3>A. Pohon Keputusan Utama dari Gejala Soal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kata kunci dan struktur ekspresi langsung ke teknik paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dengan cepat di antara modulo dasar, LTE, Ordo, Zsigmondy, dan descent dalam lima menit pertama.</p>
  <h4>Poin bahasan</h4><p>Gejala 'pangkat tertinggi' -&gt; LTE; gejala 'pembagi prima p dari a^n ± 1' -&gt; Ordo; gejala 'a^n - 1 = b^m' -&gt; Zsigmondy/LTE; gejala 'n | a^n ± 1' -&gt; prima terkecil + Ordo.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi pemilihan metode berbasis struktur mengurangi percobaan buntu yang sering memakan waktu ujian (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa 4 lapis berurutan: (1) uji modulo kecil (2, 3, 4, 8), (2) cek pemfaktoran aljabar, (3) cek ordo/pembagi prima, (4) pakai LTE atau Zsigmondy.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: (1) 2^x + 3^y = z^2 -&gt; lapis 1 mod 4 (y genap); (2) 3^k - 1 = 2^m -&gt; lapis 2 pemfaktoran selisih kuadrat; (3) v_5(11^{25} - 1) = 3 -&gt; lapis 4 LTE langsung; (4) p | 2^{11} - 1 -&gt; lapis 3 ordo p === 1 (mod 22). Latihan: petakan dua soal dari Bab 17.</p>
  <h4>Batas Cakupan</h4><p>Bukan algoritma mekanis mutlak; soal sulit sering menggabungkan dua atau tiga lapisan.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–13 dalam satu kerangka operasional.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai Zsigmondy pada soal yang selesai dalam dua baris lewat modulo 4. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>B. Kapan Cukup Menggunakan Modulo Kecil Saja</h3></summary>
  <p><strong>Catatan:</strong> Menyadari kekuatan kongruensi mod 3, 4, 5, 7, 8, dan 9 untuk memangkas masalah eksponensial sebelum alat berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap soal sudah disaring dengan modulo kecil sebelum mengeluarkan LTE atau Ordo.</p>
  <h4>Poin bahasan</h4><p>Tabel kuadrat modulo 3, 4, 8; perilaku 2^n mod 3, 5, 7; perilaku 3^n mod 4, 8, 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Kongruensi modulo kecil mampu menyingkirkan separuh atau lebih kasus paritas eksponen secara instan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih modulus m di mana salah satu pangkat cepat menjadi 0 atau 1 (misal 2^k mod 8 = 0 untuk k ≥ 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan 2^x + 3^y = z^2 tak punya solusi bila y ganjil dan x ≥ 2 melalui mod 4; latihan: saring 5^x + 2^y = z^2 lewat mod 3.</p>
  <h4>Batas Cakupan</h4><p>Kongruensi modulo kecil jarang cukup untuk menuntaskan soal tanpa dipadukan dengan pemfaktoran atau LTE.</p>
  <h4>Keterkaitan</h4><p>Selalu menjadi langkah nomor 1 sebelum Bab 2–12 digunakan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan mod 4 dan mod 8 sehingga gagal melihat bahwa salah satu eksponen wajib genap. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Kapan Harus Menggabungkan Pemfaktoran Aljabar dengan LTE</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi bentuk selisih kuadrat, jumlah kubus, atau identitas Sophie Germain sebelum melangkah ke valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan ekspresi menjadi faktor-faktor hampir koprima agar valuasi dapat dianalisis per faktor.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran a^{2k} - b^{2k}, a^3 ± b^3, dan Sophie Germain a^4 + 4b^4; perhitungan gcd antar-faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika hasil kali dua faktor hampir koprima berupa pangkat murni c^m, masing-masing faktor wajib hampir berupa pangkat murni (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan dulu -&gt; hitung gcd kedua faktor (sering hanya 1 atau 2) -&gt; terapkan valuasi p-adik pada masing-masing bagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Faktorkan n^4 + 4 = (n^2 - 2n + 2)(n^2 + 2n + 2) untuk membuktikan komposit bagi n ≥ 2; latihan: kombinasikan selisih kuadrat dan v_2 pada 3^{2k} - 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup faktorisasi siklotomik derajat tinggi secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 11 subbab A.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai LTE pada x^{2k} - 1 tanpa mencoba memfaktorkan (x^k - 1)(x^k + 1) saat ruas kanan mudah dipecah. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Transisi Lancar dari Gagal-LTE ke Ordo</h3></summary>
  <p><strong>Catatan:</strong> Menangani kebuntuan ketika p tak membagi x - y dengan mengangkat eksponen memakai ord_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah syarat kongruensi yang tidak cocok menjadi bentuk (x^d)^m - y^m yang langsung siap bagi LTE.</p>
  <h4>Poin bahasan</h4><p>Uji apakah gcd(x, p) = 1; hitung d = ord_p(xy^{-1}); pastikan d | n sebelum memanggil LTE.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan utama LTE (p | x - y) hampir selalu diatasi oleh konsep ordo multiplikatif (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyerah saat p tak membagi x - y; ganti pasangan (x, y) menjadi (x^d, y^d) atau (x^{d/2}, -y^{d/2}).</p>
  <h4>Contoh &amp; latihan</h4><p>Ubah v_7(3^{18} - 1) dengan memeriksa ord_7(3) = 6 lalu evaluasi v_7((3^6)^3 - 1) = v_7(728) + v_7(3) = 1 + 0 = 1; latihan: ubah v_{11}(2^{30} - 1).</p>
  <h4>Batas Cakupan</h4><p>Jika ord_p(x) tak membagi n, langsung jawab v_p = 0.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara praktis alur Bab 2 dan Bab 11 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Terus mencoba memperluas LTE langsung ke d bukan pembagi n. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Pemakaian Zsigmondy Berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah sebuah argumen Zsigmondy dapat disederhanakan menjadi bukti murni modulo atau FPB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan solusi yang lebih mandiri, lebih aman di berbagai rubrik lomba, dan lebih mudah dipahami.</p>
  <h4>Poin bahasan</h4><p>Perbandingan panjang dan kekuatan asumsi; substitusi prima primitif dengan prima pembagi terbesar dari p - 1 atau n.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi paling elegan sering kali memakai teorema paling lemah yang masih cukup kuat menyelesaikan masalah (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah selesai dengan Zsigmondy, uji apakah pembuktian tetap jalan bila hanya mengambil p | a^n - 1 yang memenuhi p === 1 (mod n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung untuk (m, n) = (4, 6): gcd(2^4 - 1, 2^6 - 1) = gcd(15, 63) = 3 = 2^2 - 1 != 15, sehingga (2^4 - 1) tidak membagi (2^6 - 1) murni lewat identitas Bab 8 tanpa perlu Zsigmondy. Latihan: cek (m, n) = (6, 9).</p>
  <h4>Batas Cakupan</h4><p>Untuk beberapa soal IMO memang Zsigmondy adalah jalur paling bersih.</p>
  <h4>Keterkaitan</h4><p>Menguatkan etika bukti Bab 10 subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengorbankan kejelasan bukti hanya demi memamerkan nama teorema besar. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>F. Membuat Estimasi Waktu dan Rencana Cadangan Saat Buntu</h3></summary>
  <p><strong>Catatan:</strong> Mengelola proses eksplorasi matematis pada soal pangkat dengan menguji nilai numerik kecil secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan dugaan yang akurat dari n = 1, 2, 3, 4 sebelum berupaya membuktikan.</p>
  <h4>Poin bahasan</h4><p>Cara menulis tabel residu & valuasi dari kasus kecil; mendeteksi lonjakan v_p; merumuskan dugaan sementara untuk diuji.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksperimen kecil yang tertib menyingkapkan apakah sebuah pangkat menaikkan valuasi lewat LTE atau lewat faktor lain (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai untuk n = 1..5, faktorkan seluruh hasilnya, tandai prima baru yang muncul, dan cek polanya terhadap n.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel eksperimen 2^n + 3^n: n = 1 -&gt; 5, n = 2 -&gt; 13, n = 3 -&gt; 35 = 5*7, n = 4 -&gt; 97, n = 5 -&gt; 275 = 25*11 (tampak pola 5 | 2^n + 3^n tepat saat n ganjil, dan v_5 naik ke 2 saat n = 5); latihan: hitung 3^n + 5^n untuk n = 1..4.</p>
  <h4>Batas Cakupan</h4><p>Strategi penjelajahan ini melengkapi, bukan menggantikan, bukti deduktif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan memuluskan penyusunan bukti rapi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencoba langsung membuktikan secara abstrak selama 30 menit tanpa pernah mengecek n = 1, 2, 3. Sumber acuan: (Khurmi, 2020).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Struktur Bukti Olimpiade yang Ketat dan Pemeriksaan Kasus Tepi</h2></summary>
<p><strong>Catatan:</strong> Bab kelima belas menata cara menuliskan bukti berbasis LTE, ordo, dan pangkat agar juri memberikan nilai penuh tanpa celah logis.</p>
  <details>
  <summary><h3>A. Menulis Verifikasi Hipotesis LTE dalam Satu Baris Jelas</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pencantuman lengkap seluruh syarat sebelum tanda sama dengan LTE muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan kalimat pemanggilan LTE yang kebal dari pemotongan nilai teknis oleh juri.</p>
  <h4>Poin bahasan</h4><p>Template kalimat: 'Karena p ganjil, p | x - y, dan p tak membagi x, maka menurut LTE berlaku ...'; penulisan eksplisit kasus p = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap penggunaan teorema besar dalam lomba matematika wajib disertai verifikasi tertulis atas semua prasyaratnya (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek lima item: (1) p prima, (2) paritas p, (3) p | x ± y, (4) gcd(p, xy) = 1, (5) paritas n (jika jumlah atau p = 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penulisan ketat: 'Karena p = 5 ganjil, 5 | (11 - 6), dan gcd(5, 11*6) = 1, menurut LTE berlaku v_5(11^{15} - 6^{15}) = v_5(5) + v_5(15) = 1 + 1 = 2.' Latihan: tulis kalimat baku serupa untuk v_2(5^{12} - 1) = 4.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kualitas penulisan bukti, bukan penemuan ide baru.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2, 3, dan 4 dengan disiplin penulisan.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'dengan LTE, v_p(x^n - y^n) = v_p(x - y) + v_p(n)' tanpa memeriksa gcd(p, xy) = 1. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Menyatakan Alasan Pembuktian 'Jika dan Hanya Jika'</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan secara tegas arah 'perlu' dan arah 'cukup' pada soal pencarian semua nilai n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap kandidat solusi akhir benar-benar disubstitusikan kembali ke persamaan asal.</p>
  <h4>Poin bahasan</h4><p>Alur wajib dua arah: (1) membuktikan n harus berasal dari himpunan kandidat S, (2) memverifikasi setiap anggota S benar-benar memenuhi soal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam soal 'tentukan semua n', melupakan pemeriksaan balik mengakibatkan bukti dinilai tidak lengkap (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dua subjudul tegas: 'Bagian 1: Pencarian kandidat' dan 'Bagian 2: Verifikasi solusi'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi eksplisit pada n | 2^n + 1: n = 1 -&gt; 2^1 + 1 = 3 (1 | 3, valid); n = 3 -&gt; 2^3 + 1 = 9 (3 | 9, valid); n = 9 -&gt; 2^9 + 1 = 513 = 9*57 (9 | 513, valid). Latihan: verifikasi solusi (x, y) = (1, 1) dan (2, 3) pada 3^x - 2^y = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas soal pembuktian pernyataan tunggal tanpa variabel yang dicari.</p>
  <h4>Keterkaitan</h4><p>Penting untuk semua soal persamaan di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Berhenti begitu menulis 'sehingga n = 1 atau n = 3' tanpa menunjukkan bahwa n = 1 dan n = 3 benar-benar valid. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>C. Memisahkan Kasus Prima Genap p = 2 dan Prima Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur pembagian kasus yang rapi agar argumen p = 2 tidak tercampur dengan p ≥ 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah keruntuhan bukti akibat sifat unik 2 sebagai satu-satunya bilangan prima genap.</p>
  <h4>Poin bahasan</h4><p>Polanya: 'Kasus 1: p = 2 (cek langsung / gunakan rumus mod 4)'; 'Kasus 2: p ≥ 3 (terapkan LTE standar atau ord_p)'.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan awal p = 2 hampir selalu menyelamatkan bukti dari kesalahan tersembunyi mengenai tanda -1 dan pangkat 2 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuntaskan p = 2 segera di baris awal menggunakan substitusi langsung; baru kemudian asumsikan p ganjil untuk seluruh sisa bukti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh konkret: untuk a = 1 diperoleh a^2 + 1 = 2 (dibagi p = 2, bukan 1 mod 4); untuk a = 2 diperoleh 5 === 1 (mod 4); untuk a = 3 diperoleh 10 = 2 * 5 (p = 2 dan p = 5 === 1 mod 4). Latihan: uji a^2 + a + 1 untuk a = 1 (nilai 3, p = 3).</p>
  <h4>Batas Cakupan</h4><p>Untuk soal yang hanya melibatkan prima ≥ 5, pisahkan p = 2 dan p = 3 sekaligus.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 3 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pernyataan 'karena p prima maka p ganjil' tanpa mengeliminasi p = 2. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Menangani Kasus Batas n = 0, n = 1, dan x = y</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada pembagian oleh nol atau v_p(0) = tak hingga yang menyelinap ke tengah persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa secara sistematis nilai batas terkecil dari setiap variabel bulat.</p>
  <h4>Poin bahasan</h4><p>Kasus x = y =&gt; x^n - y^n = 0; kasus n = 1 =&gt; eksponen tidak mengangkat pangkat; kasus n = 0 =&gt; a^0 = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan v_p(x^n - y^n) = v_p(x - y) + v_p(n) tetap bernilai inf = inf saat x = y, tetapi operasi aljabar pengurangan v_p tidak terdefinisi pada inf (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kasus x = y di awal bila soal mengizinkannya; baru asumsikan x != y sehingga semua valuasi berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh batas pada 2^x - 1 = 3^y: saat x = 0 diperoleh 0 = 3^y (tak ada y bulat); saat y = 0 diperoleh 2^x = 2 =&gt; x = 1; saat x = y = 1 pada x^n - y^n diperoleh v_p(0) - v_p(0) = inf - inf (tak terdefinisi). Latihan: uji batas x = 0 pada 3^x - 2^y = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada nilai bulat non-negatif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar kewaspadaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan persamaan v_p(A) = v_p(B) menjadi A = B tanpa memeriksa tanda negatif atau faktor tak dibagi p. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Mandiri Sebelum Menyerahkan Bukti</h3></summary>
  <p><strong>Catatan:</strong> Merangkum daftar audit singkat untuk menguji ulang setiap klaim pangkat, ordo, dan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan celah kecil sendiri dalam lima menit terakhir ujian.</p>
  <h4>Poin bahasan</h4><p>Audit 6 titik: (1) definisi variabel jelas, (2) gcd/koprima terverifikasi, (3) syarat LTE/Zsigmondy tertulis, (4) kasus kecil dicek, (5) pembagian dengan nol dihindari, (6) kedua arah jawaban tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan mandiri terstruktur menaikkan konsistensi kualitas solusi tertulis secara signifikan (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca bukti dari bawah ke atas (reverse check) untuk setiap tanda implikasi '=&gt;' dan 'maka'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit balik pada v_3(4^3 - 1) = 2: (1) p = 3 prima ganjil (ya), (2) 3 | 4 - 1 (ya), (3) gcd(3, 4*1) = 1 (ya), (4) hasil 1 + 1 = 2 cocok dengan nilai langsung 4^3 - 1 = 63 = 9*7. Latihan: audit balik klaim v_5(2^{10} + 3^{10}) = 0.</p>
  <h4>Batas Cakupan</h4><p>Ditujukan untuk penulisan manual ujian maupun latihan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi pijakan langsung bagi Bab 16 tentang diagnosis kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca ulang bukti dengan mengikuti alur kepala sendiri sehingga kesalahan asumsi tak terlihat. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Diagnosis Kesalahan Umum dalam LTE, Ordo, dan Faktor Prima</h2></summary>
<p><strong>Catatan:</strong> Bab keenam belas membedah lima jebakan paling sering memakan korban di soal olimpiade beserta cara cepat mendeteksi dan memperbaikinya.</p>
  <details>
  <summary><h3>A. Jebakan 1: Melupakan Syarat p | x ± y</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus LTE pada pasangan yang bahkan tidak kongruen modulo p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi langsung kesalahan klasik v_3(2^6 - 1) != v_3(1) + v_3(6).</p>
  <h4>Poin bahasan</h4><p>Contoh kesalahan; diagnosis menggunakan evaluasi mod p langsung; perbaikan lewat pengelompokan basis memakai ordo d.</p>
  <h4>Definisi &amp; notasi</h4><p>Parvardi menegaskan secara khusus bahwa kesalahan nomor satu pengguna LTE adalah tidak memeriksa syarat p | x ± y (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap melihat v_p(x^n ± y^n), uji dulu apakah (x mod p) === (±y mod p); bila tidak sama, hentikan LTE.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi v_5(2^8 - 1): jangan pakai v_5(1)+v_5(8)=0, melainkan ord_5(2)=4 =&gt; v_5((16)^2 - 1) = v_5(15) + v_5(2) = 1; latihan: koreksi v_7(3^{18} - 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian ulang LTE yang sudah di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mengulas kembali contoh tandingan Bab 2 subbab E dari sudut pandang perbaikan.</p>
  <h4>Kesalahan umum</h4><p>Mengira v_p(x - y) = 0 cukup dimasukkan ke rumus sebagai angka 0. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Jebakan 2: Mengabaikan p = 2 Saat v_2(x - y) = 1</h3></summary>
  <p><strong>Catatan:</strong> Memakai rumus LTE standar untuk p = 2 tanpa memeriksa keterbagian oleh 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kasus 4 | x - y dari kasus x - y === 2 (mod 4) secara otomatis.</p>
  <h4>Poin bahasan</h4><p>Perbandingan v_2(3^4 - 1) = 4 terhadap rumus salah v_2(2) + v_2(4) = 3; pemulihan memakai v_2(x - y) + v_2(x + y) + v_2(n) - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x, y ganjil dengan v_2(x - y) = 1, faktor x + y pasti menyumbang minimal 4 sehingga rumus standar selalu meleset ke bawah (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selisih mod 4; bila hanya === 2 (mod 4), segera ganti rumus ke bentuk simetris dengan v_2(x + y) - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi klaim v_2(7^8 - 1) = v_2(6) + v_2(8) = 4 (salah), nilai benar 1 + 3 + 3 - 1 = 6; latihan: koreksi v_2(11^6 - 1).</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk n genap; untuk n ganjil tidak ada masalah pengangkatan.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke Bab 3 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus v_2(x - y) + v_2(x + y) + v_2(n) - 1 juga berlaku untuk n ganjil; faktanya rumus simetris tersebut berlaku untuk semua x, y ganjil hanya ketika n genap. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Jebakan 3: Memakai LTE Jumlah untuk Eksponen Genap</h3></summary>
  <p><strong>Catatan:</strong> Menyalin rumus v_p(x^n + y^n) = v_p(x + y) + v_p(n) saat n adalah bilangan genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara cepat mengapa tanda + pada pangkat genap memutus sifat keterbagian.</p>
  <h4>Poin bahasan</h4><p>Evaluasi x = -y pada x^{2m} + y^{2m} menghasilkan 2y^{2m}; contoh v_5(2^{10} + 3^{10}) = 0; strategi trik pemisahan 2^k dari Bab 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jumlah pangkat genap x^{2m} + y^{2m}, faktor x + y tidak pernah membagi secara aljabar (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai n sebagai 'wajib ganjil' di samping setiap penggunaan rumus jumlah pangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi perhitungan keliru v_3(2^6 + 1) = v_3(3) + v_3(6) = 2 (salah, nilai benar 0); latihan: perbaiki v_7(3^{14} + 4^{14}).</p>
  <h4>Batas Cakupan</h4><p>Bila 2^k dipindahkan ke basis sehingga tersisa m ganjil, barulah rumus jumlah berlaku.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 4 subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap p = 2 juga memberi nilai 0 pada x^{2m} + y^{2m}, padahal untuk x, y ganjil nilainya tepat 1. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>D. Jebakan 4: Mengira ord_p(a) = p - 1 Selalu Benar</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan ordo suatu elemen dengan fungsi totient phi(p) = p - 1 tanpa memeriksa pembagi sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari lompatan logika keliru dari p | a^n - 1 menjadi (p - 1) | n.</p>
  <h4>Poin bahasan</h4><p>Perbedaan akar primitif vs elemen umum; contoh ord_7(2) = 3 bukan 6; perbaikan memakai 'ord_p(a) membagi gcd(n, p - 1)'.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan (p - 1) | n hanya berlaku jika a adalah akar primitif modulo p, bukan untuk sembarang a (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tulis d = ord_p(a) terlebih dahulu, baru nyatakan dua hubungan terpisah: d | n dan d | p - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan kesalahan bukti yang menyimpulkan 12 | n dari 13 | 3^n - 1 (padahal ord_{13}(3) = 3 sehingga cukup 3 | n); latihan: cek untuk 17 | 2^n - 1.</p>
  <h4>Batas Cakupan</h4><p>Teori berapa banyak akar primitif yang ada (yakni phi(p - 1)) dibahas di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menekankan kembali disiplin Bab 6 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi pangkat hanya dengan ord = p - 1 pada saat mencari sisa terkecil. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Jebakan 5: Mengabaikan Kasus p | x dan p | y Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan LTE tanpa memeriksa syarat bahwa p tidak boleh membagi x maupun y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeluarkan faktor p^s bersama secara akurat sebelum menilai valuasi sisanya.</p>
  <h4>Poin bahasan</h4><p>Contoh kesalahan v_3(3^3 + 6^3) = v_3(9) + v_3(3) = 3 (nilai benar 3 + v_3(9) = 5); prosedur normalisasi d = gcd(x, y).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat p tak membagi x dan p tak membagi y sering tersembunyi bila kedua basis berupa ekspresi aljabar (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung s = min(v_p(x), v_p(y)); keluarkan p^{sn} di depan sebelum menguji apakah LTE masih dapat dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi v_5(10^5 - 5^5) dari 2 menjadi 5 + v_5(2^5 - 1) = 5; latihan: hitung v_2(6^4 - 2^4) dengan tepat.</p>
  <h4>Batas Cakupan</h4><p>Bila v_p(x) != v_p(y), pertidaksamaan ultrametrik Bab 1 sudah langsung memberikan jawaban s*n.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar latihan soal kontekstual di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa p tak membagi x ketika p membagi x - y tanpa sadar bahwa jika p | x maka p juga membagi y. Sumber acuan: (Parvardi, 2011).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal Kontekstual: Pangkat Tertinggi dan Bilangan Berpola</h2></summary>
<p><strong>Catatan:</strong> Bab ketujuh belas menerapkan seluruh alat LTE, Ordo, dan valuasi ke soal-soal bermakna kontekstual seperti jumlah nol di akhir bilangan, repunit, dan kode berpola.</p>
  <details>
  <summary><h3>A. Menghitung Pangkat Prima Pembagi Bilangan Repunit</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis R_n = (10^n - 1)/9 yang merupakan deret angka 1 sebanyak n buah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pangkat tertinggi suatu prima p (termasuk p = 3, 7, 11, 13, 37) yang membagi repunit R_n.</p>
  <h4>Poin bahasan</h4><p>Hubungan v_p(R_n) = v_p(10^n - 1) - v_p(9); kasus khusus p = 3 menghasilkan v_3(R_n) = v_3(n); peran ord_p(10) untuk p != 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Repunit R_n adalah kasus spesial deret geometri dengan a = 10, b = 1 sehingga langsung tunduk pada LTE dan Ordo (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan p = 2, 5 (hasil 0), p = 3 (v_3(R_n) = v_3(n)), dan p ≥ 7 (pakai d = ord_p(10) lalu LTE).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung v_3(R_{27}) = 3 dan v_{37}(R_9) = 1 (karena ord_{37}(10) = 3 | 9 dan 37 tak membagi 3); latihan: cari v_7(R_{42}) dan v_{11}(R_{22}).</p>
  <h4>Batas Cakupan</h4><p>Keprimaan repunit (seperti R_{19}, R_{23}) di luar cakupan valuasi p-adik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 11 subbab E ke bilangan desimal populer.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan v_3(9) = 2 saat menghitung v_3(R_n) sehingga menjawab v_3(n) + 2. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Banyak Angka Nol di Belakang Ekspresi Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Mencari min(v_2(N), v_5(N)) untuk bilangan raksasa berbentuk a^n ± b^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tepat jumlah digit nol di akhir ekspresi seperti 11^{100} - 1 atau 3^{20} - 1.</p>
  <h4>Poin bahasan</h4><p>Pembahasan v_2 dan v_5 secara terpisah; perbandingan mana yang lebih kecil; kasus 10 | x^n - y^n.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah angka nol berurutan di akhir suatu bilangan bulat positif N tepat sama dengan min(v_2(N), v_5(N)) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung v_2(N) memakai Bab 3 dan v_5(N) memakai Bab 2 (atau reduksi ord_5), lalu ambil nilai minimum keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari banyak nol di akhir 11^{100} - 1: v_2 = v_2(10) + v_2(12) + v_2(100) - 1 = 1 + 2 + 2 - 1 = 4, v_5 = v_5(10) + v_5(100) = 1 + 2 = 3 =&gt; tepat 3 nol; latihan: uji 7^{20} - 3^{20}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas banyak angka nol pada faktorial murni yang sudah menjadi materi aritmatika dasar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2 dan Bab 3 dalam satu masalah terapan yang konkret.</p>
  <h4>Kesalahan umum</h4><p>Menganggap v_5(N) selalu lebih kecil dari v_2(N) tanpa mengecek kasus 5 | x - y tetapi hanya 2 || x - y. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Pangkat Tertinggi pada Ekspresi Berbasis Basis Digit Umum</h3></summary>
  <p><strong>Catatan:</strong> Memperluas masalah repunit dari basis 10 ke basis b sembarang (misal biner b = 2 dan heksadesimal b = 16).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pembagi prima dan pangkat tertinggi dari bilangan penuh digit (b - 1) atau digit 1 dalam basis b.</p>
  <h4>Poin bahasan</h4><p>Konversi representasi 111...1_b = (b^n - 1)/(b - 1); pemakaian ordo mod p untuk menentukan panjang siklus desimal berulang 1/p.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang periode ekspansi desimal murni 1/p (dengan gcd(p, 10) = 1) tepat sama dengan ord_p(10) (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan panjang siklus 1/m, faktorkan m tanpa 2 dan 5 lalu ambil lcm dari ord_{p^e}(10).</p>
  <h4>Contoh &amp; latihan</h4><p>Periode 1/7 ialah ord_7(10) = ord_7(3) = 6 (0,142857...) dan periode 1/13 ialah ord_{13}(10) = 6; latihan: hitung periode 1/41 dan 1/37.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pecahan desimal berulang murni/campuran, bukan bilangan irasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ordo Bab 6 dengan aplikasi aritmatika desimal yang dikenal luas.</p>
  <h4>Kesalahan umum</h4><p>Mengira periode 1/p selalu sama dengan p - 1 padahal bisa pembagi sejati dari p - 1. Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>D. Soal Pembagian Faktor dalam Barisan a^n - 1</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah pembagi berbentuk d = p^a q^b dari suatu bilangan raksasa N = 1988 - 1 atau 10^{100} - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara eksak banyaknya pembagi yang hanya tersusun dari prima tertentu tanpa memfaktorkan N seluruhnya.</p>
  <h4>Poin bahasan</h4><p>Contoh langsung dari Parvardi: banyak pembagi d = 2^a 3^b dari N = 19^{88} - 1 adalah (v_2(N) + 1)(v_3(N) + 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menghitung v_2(19^{88} - 1) dan v_3(19^{88} - 1) lewat LTE, ukuran raksasa 19^{88} - 1 tidak menghalangi perhitungan eksak (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus LTE Bab 3 untuk v_2 dan Bab 2 untuk v_3, lalu kalikan (v_2 + 1)(v_3 + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung N = 19^{88} - 1: v_2 = v_2(18) + v_2(20) + v_2(88) - 1 = 1 + 2 + 3 - 1 = 5; v_3 = v_3(18) + v_3(88) = 2 + 0 = 2; total (5+1)(2+1) = 18 pembagi; latihan: uji N = 11^{60} - 1 untuk d = 2^a 5^b.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencari faktor prima besar di luar himpunan prima yang ditentukan soal.</p>
  <h4>Keterkaitan</h4><p>Menampilkan keampuhan langsung LTE terhadap angka ratusan digit.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 pada masing-masing valuasi (menjawab v_2 * v_3 alih-alih (v_2+1)(v_3+1)). Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>E. Penerapan Campuran LTE dan Rumus Legendre</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal yang membandingkan pangkat tertinggi pada a^n - 1 dengan pangkat tertinggi pada n!.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan semua n sehingga p^k | a^n - 1 sekaligus k ≥ v_p(n!).</p>
  <h4>Poin bahasan</h4><p>Penerapan Legendre v_p(n!) untuk ruas satu dan LTE untuk ruas lain; pembandingan pertumbuhan n/(p-1) terhadap log_p(n).</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan Legendre dan LTE mempertajam analisis ketika eksponen berinteraksi dengan produk berurutan 1*2*...*n (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua sisi sebagai fungsi dari v_p(n) dan n, lalu selesaikan ketaksamaan yang muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan n maksimum agar v_3(4^n - 1) ≥ v_3(n!): n = 1 (1 ≥ 0), n = 2 (1 ≥ 0), n = 3 (2 ≥ 1), n = 4 (1 ≥ 1), n = 5 (1 ≥ 1), n = 6 (2 ≥ 2), lalu n = 7 (1 kurang dari 2), n = 9 (3 kurang dari 4), dan untuk n ≥ 7 selalu v_3(4^n - 1) = 1 + v_3(n) kurang dari v_3(n!), sehingga n maksimum = 6; latihan: cek n = 1..4 pada v_2(3^n - 1) vs v_2(n!).</p>
  <h4>Batas Cakupan</h4><p>Pengolahan binomial nCk dengan pangkat prima besar berada di luar fokus bab.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan memanfaatkan kembali Legendre dari Bab 13 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan v_p(n!) dengan floor(n/p) saja dan melupakan suku floor(n/p^2), floor(n/p^3), dst. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Pembuktian Kompleks Berbasis LTE dan Ordo</h2></summary>
<p><strong>Catatan:</strong> Bab kedelapan belas membedah dua studi kasus olimpiade utuh langkah demi langkah mulai dari eksperimen awal, pemilihan teknik, hingga penulisan bukti akhir yang bersih.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Membuktikan 2^p + 3^p Bukan Kuadrat Sempurna</h3></summary>
  <p><strong>Catatan:</strong> Membahas klasifikasi penuh nilai n positif sehingga 2^p + 3^p bukan kuadrat sempurna dan variasi pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur bukti utuh mulai dari cek mod 4, identifikasi prima pembagi, sampai penerapan LTE dan verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>Bukti 2^p + 3^p bukan kuadrat sempurna untuk setiap prima p memakai v_5(2^p + 3^p) = 1 + v_5(p) ≤ 2 dan cek p = 2, 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh ini diambil langsung dari kumpulan latihan inti Parvardi yang memadukan paritas dan pengangkatan pangkat prima p = 5 (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan p = 2 (hasil 13); untuk p ganjil, hitung v_5(2^p + 3^p) = 1 + v_5(p); jika p != 5 maka v_5 = 1 ganjil sehingga mustahil kuadrat; cek p = 5 (hasil 275, v_5 = 2 namun 275 = 25*11).</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis ulang bukti lengkap kasus 2^p + 3^p beserta cek manual p = 2 dan p = 5; latihan: buktikan 2^n + 3^n bukan kuadrat sempurna untuk semua n ≥ 1 (cek n genap mod 4!).</p>
  <h4>Batas Cakupan</h4><p>Tidak memanjangkan kasus ke n genap yang memerlukan trik tambahan selain mod 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 1 subbab B (syarat kuadrat) dan Bab 4 subbab A (LTE jumlah).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan terpisah untuk p = 5 yang menghasilkan v_5 = 2 genap namun tetap bukan kuadrat karena faktor 11. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Mengunci Parameter lewat Pembagi Prima Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Membedah tuntas soal persamaan b^a | a^b atau p^k | x^n + y^n memakai pembagi prima terkecil dari eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan transisi presisi dari pemilihan p terkecil -&gt; ordo -&gt; kontradiksi ukuran.</p>
  <h4>Poin bahasan</h4><p>Strategi memilih p = pembagi prima terkecil dari b ketika p | a^m - 1; pemakaian sifat gcd(m, p - 1) = 1 untuk memaksa m = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola penurunan pembagi prima terkecil dari makalah Parvardi (kasus q = prima terkecil B, n = ord_q(3)) adalah cetak biru banyak soal IMO Shortlist (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan: (1) definisi q terkecil, (2) d = ord_q(a), (3) d | 2B dan d | q - 1, (4) akibatnya d in {1, 2}, (5) uji q | a - 1 atau q | a^2 - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuntaskan bagian akhir contoh Parvardi 2^b - 1 | 3^b - 1 atau analisis q pembagi prima terkecil dari B ganjil dengan q | 3^n - 1: dari ord_q(3) | 2B dan ord_q(3) | q - 1 diperoleh ord_q(3) in {1, 2}, sehingga q | 3 - 1 = 2 atau q | 3^2 - 1 = 8 (mustahil karena q ganjil), maka B = 1 dan b = 2 (dicek: 3^2 - 1 = 8); latihan: ulangi argumen serupa dengan basis 5.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur penalaran ordo, bukan menghafal satu soal kompetisi spesifik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 7 subbab C, Bab 12 subbab B, dan Bab 15 dalam satu studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan bahwa d membagi 2 selain membagi B ketika eksponen awalnya 2B. Sumber acuan: (Parvardi, 2011).</p>
  </details>
  <details>
  <summary><h3>C. Bedah Celah dan Revisi Bukti Mentah</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan draf bukti pertama yang tampak meyakinkan namun memuat dua kesalahan logis halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kepekaan mengkritisi bukti sendiri layaknya seorang koordinator/juri olimpiade.</p>
  <h4>Poin bahasan</h4><p>Kesalahan halus: mengasumsikan n ganjil tanpa pembuktian dan memakai LTE pada prima p yang membagi x; proses revisi kalimat per kalimat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan menemukan celah pada bukti hampir jadi merupakan kunci melompat dari nilai parsial 3–4 menjadi nilai penuh 7 (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap langkah yang tidak diikuti rujukan hipotesis, lalu perbaiki dengan pemisahan kasus eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh bedah draf pada 3^m = x^k + y^k (x = 1, y = 2, k = 3): nilai 1^3 + 2^3 = 9 = 3^2 (valid, m = 2); celah yang sering muncul ialah tidak membuktikan k ganjil (misal k = 2 memberi 1^2 + 2^2 = 5 bukan kelipatan 3) dan tidak memeriksa gcd(3, xy) = 1. Latihan: audit kasus k = 5.</p>
  <h4>Batas Cakupan</h4><p>Draf yang dibedah hanya menggunakan prinsip-prinsip Bab 1–16.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung daftar periksa mandiri Bab 15 subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kata 'jelas' untuk menutupi langkah penting yang sebenarnya membutuhkan pembuktian. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kemungkinan Generalisasi Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah bukti studi kasus 1 dan 2 dapat digeneralisasi dari basis (2, 3) ke pasangan (a, b) lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali syarat struktural (seperti a + b prima atau v_p = 1) yang memungkinkan suatu bukti digeneralisasi.</p>
  <h4>Poin bahasan</h4><p>Penggantian 2^p + 3^p dengan a^p + b^p di mana ada prima ganjil q || a + b; pengaruh syarat q != p dan p | a + b.</p>
  <h4>Definisi &amp; notasi</h4><p>Memahami alasan struktural sebuah bukti memungkinkan transfer teknik ke soal-soal baru yang hanya berubah konstanta (Khurmi, 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi mana langkah yang menggunakan angka spesifik (misal 5 = 2 + 3) dan mana yang murni sifat aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Generalisasi studi kasus 1 pada pasangan (3, 4) dengan p = 7: nilai 3^7 + 4^7 = 18571 = 7^2 * 379 (v_7 = 2 genap namun tetap bukan kuadrat karena faktor 379); sedangkan untuk p = 3 diperoleh 3^3 + 4^3 = 91 = 7 * 13 (v_7 = 1 ganjil). Latihan: uji pasangan (2, 5) dengan p = 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim generalisasi berlaku untuk semua pasangan (a, b) tanpa syarat v_q(a + b) ganjil.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca menuju topik perluasan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat p = 5 berlaku otomatis untuk semua prima q meski v_q(a + b) sudah genap sejak awal. Sumber acuan: (Khurmi, 2020).</p>
  </details>
  <details>
  <summary><h3>E. Latihan Sintesis Dua Soal Lengkap Tanpa Petunjuk</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan dua masalah utuh yang menuntut pembaca menggabungkan sendiri modulo, ordo, LTE, dan verifikasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesiapan penuh pembaca dalam memecahkan soal level olimpiade secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Soal A: pembuktian eksistensi atau keterbagian pangkat dengan dua prima; Soal B: penentuan semua n yang memenuhi kondisi v_p tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan tanpa petunjuk memaksa pengaktifan peta keputusan Bab 14 secara autentik (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan 45 menit per soal, tulis draf bersih, lalu periksa memakai daftar audit 6 titik Bab 15.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal A (uji titik awal a = 2, m = 3, n = 6): a^2 + 1 = 5 (prima ganjil) dan 4(2^6 + 1) = 260 = 4 * 5 * 13, sehingga v_5(4(2^6 + 1)) = 1 = v_5(5) + v_5(3); buktikan untuk semua a lebih dari 1, a^2 + 1 bukan pangkat 2 lalu gunakan m untuk mengatur v_p modulo 3. Soal B: uji n = 2 pada 2^2 + 3^2 = 13 (bukan pangkat k ≥ 2), lalu buktikan ketiadaan solusi pangkat untuk n genap.</p>
  <h4>Batas Cakupan</h4><p>Kunci jawaban ringkas disediakan pada tingkat kerangka petunjuk, bukan uraian penuh naskah.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan inti buku sebelum kajian lanjut dan daftar pustaka di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca petunjuk sebelum melakukan eksperimen kecil untuk n = 1, 2, 3. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kajian Masalah Lanjut, Variasi Barisan Lucas, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memberikan jembatan menuju perluasan LTE pada barisan rekursif (Fibonacci/Lucas), batas masalah terbuka terkait, dan daftar pustaka lengkap.</p>
  <details>
  <summary><h3>A. Pengantar Singkat Valuasi p-Adik pada Barisan Fibonacci dan Lucas</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kemiripan struktur F_n dan L_n terhadap a^n - b^n dan a^n + b^n melalui rumus Binet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa hukum pengangkatan eksponen pada barisan Fibonacci (F_n) menyerupai LTE klasik.</p>
  <h4>Poin bahasan</h4><p>Identitas Binet F_n = (alpha^n - beta^n)/sqrt(5); indeks kemunculan pertama alpha(p); sifat v_p(F_{kn}) = v_p(F_n) + v_p(k) untuk p != 2, 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterkaitan antara a^n - b^n dan barisan Lucas adalah perpanjangan alami dari teori Birkhoff–Vandiver (Birkhoff & Vandiver, 1904).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkai paralelisme antara ord_p(a) dengan periode Pisano/indeks kemunculan alpha(p) di barisan Fibonacci.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi v_3(F_4) = v_3(3) = 1 dan v_3(F_{12}) = v_3(144) = 2 = 1 + v_3(3); latihan: uji v_7(F_8) dan v_7(F_{56}).</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa jembatan pengantar; teori penuh barisan rekursif dan Fibonacci menjadi milik buku lain di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan masa depan materi LTE setelah buku ini selesai.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus v_p(F_{kn}) = v_p(F_n) + v_p(k) pada p = 2 tanpa memeriksa apakah v_2(F_n) ≥ 2 atau 4 | k. Sumber acuan: (Birkhoff & Vandiver, 1904).</p>
  </details>
  <details>
  <summary><h3>B. Sekilas Bilangan Prima Wieferich dan Batas v_p(a^{p-1} - 1)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fenomena langka ketika p^2 | 2^{p-1} - 1 beserta kaitan langsungnya ke ord_{p^2}(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa ord_{p^2}(a) hampir selalu p * ord_p(a) kecuali untuk prima sangat jarang.</p>
  <h4>Poin bahasan</h4><p>Definisi prima Wieferich (p^2 | 2^{p-1} - 1); dua contoh yang diketahui (1093 dan 3511); akibat v_p(2^{p-1} - 1) ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Prima Wieferich sangat relevan untuk menunjukkan batas atas alamiah ketaksamaan ord_{p^k}(a) yang dibahas pada Bab 7 subbab B (Niven, Zuckerman, & Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah s = v_p(a^d - 1) ≥ 2; bila ya, maka ord_{p^2}(a) = ord_p(a) tidak mengalami kenaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi pernyataan konseptual: apakah 1093 dan 3511 memenuhi 2^{p-1} === 1 (mod p^2); latihan: jelaskan mengapa bukti infinitas prima non-Wieferich tetap masalah terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat perhitungan tangan mod 1093^2 maupun sejarah pembuktian Teorema Terakhir Fermat.</p>
  <h4>Keterkaitan</h4><p>Menjawab pertanyaan lanjutan dari Bab 7 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tanpa bukti bahwa tidak pernah ada prima yang memenuhi ord_{p^2}(2) = ord_p(2). Sumber acuan: (Niven, Zuckerman, & Montgomery, 1991).</p>
  </details>
  <details>
  <summary><h3>C. Kaitan Ordo dengan Konjektur Akar Primitif Artin</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan secara singkat mengapa distribusi ord_p(2) masih menyimpan masalah terbuka besar di teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fakta yang sudah terbukti elementer dari pertanyaan riset terbuka tentang ordo bilangan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara ord_p(2) | p - 1 (terbukti elementer) dan apakah 2 menjadi akar primitif untuk tak hingga banyak prima p (masalah terbuka).</p>
  <h4>Definisi &amp; notasi</h4><p>Konjektur Artin menjadi konteks riset modern yang memperlihatkan kedalaman konsep ord_p(a) yang tampak sederhana (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat klaim yang sudah terbukti versus klaim yang masih bersifat konjektur bersyarat (misal di bawah GRH).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung proporsi prima di bawah 50 di mana 2 adalah akar primitif (3, 5, 11, 13, 19, 29, 37); latihan: bandingkan dengan nilai 3.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan konteks batas ilmu; tidak membuktikan hasil bersyarat GRH oleh Hooley.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan ordo dengan perspektif akademik yang jujur terhadap batas bukti.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan dalam buku ajar bahwa sudah terbukti ada tak hingga banyak prima dengan 2 sebagai akar primitif. Sumber acuan: (Burton, 2011).</p>
  </details>
  <details>
  <summary><h3>D. Peta Keterkaitan dengan Buku Tetangga dalam Rumpun 08</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 36 terhadap Buku 13, Buku 20–23, Buku 34–35, dan Buku 37–39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca dan penulis naskah memelihara kesinambungan tanpa mengulang materi milik buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Buku 13: dasar ordo & akar primitif; Buku 20–23: Diophantine dasar; Buku 36: LTE, ordo olimpiade, Zsigmondy; Aritmatika Buku 42: arsip soal resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta batas cakupan mencegah duplikasi isi lintas buku di dalam cabang Teori Bilangan (Andreescu, Andrica, & Feng, 2006).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap konsep di luar batas (seperti eksistensi akar primitif mod p^k) cukup dirujuk singkat tanpa penurunan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Buat pemetaan satu paragraf topik mana saja yang diserahkan ke Buku 13 dan Buku 20–23; latihan: periksa apakah ada overlap dengan judul Buku 35 dan Buku 37.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan isi rinci buku tetangga di luar identitas cakupan umum.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan arsitektur seri Stepping-Stone Bidang 01 Matematika.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang satu bab penuh bukti eksistensi akar primitif yang seharusnya menjadi milik Buku 13. Sumber acuan: (Andreescu, Andrica, & Feng, 2006).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Rumus dan Daftar Pustaka Otoritatif</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan rujukan primer yang melandasi seluruh 19 bab beserta ringkasan posisi tiap buku/makalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan bibliografi lengkap yang dapat dilacak penuh untuk setiap klaim, definisi, teorema, dan contoh dalam Blueprint.</p>
  <h4>Poin bahasan</h4><p>Enam rujukan terverifikasi: Parvardi (2011), Burton (2011), Niven-Zuckerman-Montgomery (1991), Andreescu-Andrica-Feng (2006), Khurmi (2020), dan Birkhoff-Vandiver (1904).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sitasi di dalam Brief bab 1 sampai 19 terhubung langsung dengan satu dari enam entri bibliografi di akhir berkas ini (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang rujukan dengan format konsisten (penulis, tahun, judul, edisi/volume, penerbit/jurnal, ISBN bila tersedia).</p>
  <h4>Contoh &amp; latihan</h4><p>Audit silang lima kutipan acak dari Bab 2, 6, 10, 13, dan 18 terhadap daftar pustaka; latihan: tandai sumber mana yang paling utama untuk masing-masing bagian buku.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan sumber yang belum terverifikasi atau belum dirujuk di dalam Brief.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Blueprint Buku 36 dengan keterlacakan penuh.</p>
  <h4>Kesalahan umum</h4><p>Menaruh entri buku di daftar pustaka yang tidak pernah dipakai di satu pun subbab, atau mengutip sumber tanpa mencantumkannya di akhir. Sumber acuan: (Parvardi, 2011).</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Andreescu, T., Andrica, D., &amp; Feng, Z. (2006). <em>104 Number Theory Problems: From the Training of the USA IMO Team</em>. Birkhäuser.</li>
<li>Birkhoff, G. D., &amp; Vandiver, H. S. (1904). On the Integral Divisors of a<sup>n</sup> − b<sup>n</sup>. <em>Annals of Mathematics</em>, Second Series, 5(4), 173–180.</li>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (ed. ke-7). McGraw-Hill. ISBN 978-0-07-338314-9.</li>
<li>Khurmi, A. (2020). <em>Modern Olympiad Number Theory</em> (edisi digital independen; tersedia melalui arsip pembelajaran matematika Universitas Lyon 1).</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (ed. ke-5). John Wiley &amp; Sons.</li>
<li>Parvardi, A. H. (2011). <em>Lifting The Exponent Lemma (LTE) — Version 6</em>. 7 April 2011.</li>
</ul>
