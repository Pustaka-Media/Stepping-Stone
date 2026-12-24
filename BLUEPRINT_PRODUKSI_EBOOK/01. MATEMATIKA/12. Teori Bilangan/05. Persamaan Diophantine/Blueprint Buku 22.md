<h1>Jumlah Dua, Tiga, dan Empat Kuadrat</h1>
<p>Cetak biru ini merancang buku <strong>Jumlah Dua, Tiga, dan Empat Kuadrat</strong> (Buku 22, Bidang 01. Matematika, Cabang 12. Teori Bilangan, Rumpun 05. Persamaan Diophantine). Fokus buku ini adalah teori lengkap keterwakilan bilangan bulat sebagai jumlah kuadrat: gagasan dasar dan sejarah (Diophantus, Fermat, Euler, Legendre, Gauss, Lagrange), identitas Brahmagupta-Fibonacci, teorema dua kuadrat Fermat-Euler beserta bukti Thue, Cornacchia, dan catatan Zagier, pembuktian kegagalan faktor prima <em>q</em> &equiv; 3 (mod 4) ber-eksponen ganjil, teorema tiga kuadrat Legendre-Gauss dan penghalang 4<sup><em>a</em></sup>(8<em>b</em> + 7), teorema empat kuadrat Lagrange dengan identitas Euler dan turun tak hingga, kaitan jumlah kuadrat dengan faktorisasi Euler, tafsiran bentuk kuadrat biner, tabel keterwakilan, katalog kesalahan umum, bank latihan bertingkat, rumus pencacahan Jacobi <em>r</em><sub>2</sub>(<em>n</em>) dan <em>r</em><sub>4</sub>(<em>n</em>), jembatan ke gelanggang bilangan bulat Gauss <strong>Z</strong>[<em>i</em>], serta kajian kasus audit daftar bilangan 1&ndash;100 dan deret tahun.</p>
<p><strong>Batas Cakupan:</strong> jumlah dua kuadrat, jumlah tiga serta empat kuadrat, kriteria pembentukan, pembuktian turun tak hingga khusus jumlah kuadrat, rumus pencacahan Jacobi, dan keterkaitannya dengan faktorisasi; tripel Pythagoras sebagai kasus khusus menjadi milik Buku 21, metode turun tak hingga lanjutan menjadi milik Buku 23, bilangan bulat Gauss penuh menjadi milik Buku 29, dan simbol kuadratik serta resiprokusi penopangnya menjadi milik rumpun 04.</p>
<p><strong>Profil Pembaca &amp; Prasyarat:</strong> mahasiswa S1 matematika/pendidikan matematika, pembina dan peserta olimpiade, serta pembelajar mandiri yang sudah menguasai kongruensi dasar, teorema kecil Fermat, dan residu kuadratik awal.</p>
<h2>Daftar Bab Buku 22</h2>
<ol>
<li>Bab 1: Gagasan keterwakilan sebagai jumlah kuadrat (5 subbab)</li>
<li>Bab 2: Jumlah dua kuadrat (6 subbab)</li>
<li>Bab 3: Syarat prima bersisa satu modulo empat (5 subbab)</li>
<li>Bab 4: Penyebab kegagalan keterwakilan (5 subbab)</li>
<li>Bab 5: Jumlah tiga kuadrat (5 subbab)</li>
<li>Bab 6: Bentuk yang menghalangi tiga kuadrat (5 subbab)</li>
<li>Bab 7: Jumlah empat kuadrat (5 subbab)</li>
<li>Bab 8: Membuktikan lewat turun-tak-hingga (5 subbab)</li>
<li>Bab 9: Jumlah kuadrat dan faktorisasi (5 subbab)</li>
<li>Bab 10: Tafsiran pada bentuk kuadrat (5 subbab)</li>
<li>Bab 11: Tabel keterwakilan (5 subbab)</li>
<li>Bab 12: Kesalahan umum jumlah kuadrat (5 subbab)</li>
<li>Bab 13: Latihan dua kuadrat (6 subbab)</li>
<li>Bab 14: Latihan tiga dan empat kuadrat (5 subbab)</li>
<li>Bab 15: Soal cerita menyatakan luas sebagai jumlah kuadrat (5 subbab)</li>
<li>Bab 16: Menaksir banyak wakil (6 subbab)</li>
<li>Bab 17: Jumlah kuadrat dan bilangan Gauss (5 subbab)</li>
<li>Bab 18: Kajian kasus daftar bilangan sebagai jumlah dua kuadrat (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan keterwakilan sebagai jumlah kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memperkenalkan masalah representasi bilangan bulat sebagai jumlah dua, tiga, dan empat kuadrat, perbedaan jumlah terurut dan tak terurut, sejarah Fermat hingga Lagrange, serta batas cakupan buku.</p>
  <details>
  <summary><h3>A. Kapan bilangan bulat dapat ditulis sebagai jumlah kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pertanyaan eksistensi dasar n = x1^2 + ... + xk^2 atas domain bilangan bulat Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keterwakilan sebagai jumlah 2, 3, dan 4 kuadrat untuk bilangan bulat positif kecil dan mengenali peran angka nol.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi keterwakilan jumlah k kuadrat: n = sum(x_i^2) dengan x_i &isin; Z.</li><li>Peran angka 0: membolehkan kuadrat sempurna seperti 9 = 3^2 + 0^2 masuk ke kelas jumlah dua kuadrat.</li><li>Kontras bilangan 1 sampai 15: 3 dan 6 gagal dua kuadrat, 7 dan 15 gagal tiga kuadrat, semua lulus empat kuadrat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan S_k = {n &isin; Z_{&ge;0} : terdapat x1, ..., xk &isin; Z sehingga n = x1^2 + ... + xk^2}. Jelas S_1 &sub; S_2 &sub; S_3 &sub; S_4 = Z_{&ge;0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa n kecil, susun daftar kuadrat &le; n lalu uji apakah sisa n - x^2 berada pada himpunan S_{k-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 = 1^2 + 2^2 &isin; S_2; 6 = 2^2 + 1^2 + 1^2 &isin; S_3 (gagal S_2); 7 = 2^2 + 1^2 + 1^2 + 1^2 &isin; S_4 (gagal S_3). Latihan: klasifikasikan bilangan 12, 13, 14, 15, dan 18 ke himpunan S_k terkecil yang memuatnya.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan tanda nol diizinkan sesuai standar teori bilangan klasik; varian kuadrat positif tegas disinggung khusus bila disebut.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan konseptual bagi Bab 2 (S_2), Bab 5 (S_3), dan Bab 7 (S_4). Sumber: Burton (2011) §13.1&ndash;§13.3; Grosswald (1985) Ch. 1.</p>
  <h4>Kesalahan umum</h4><p>Menolak 4 = 2^2 + 0^2 atau 9 = 3^2 + 0^2 dari himpunan jumlah dua kuadrat.</p>
  </details>
  <details>
  <summary><h3>B. Representasi terurut r_k(n) versus tak terurut</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jumlah pasangan dengan tanda dan urutan dari cara penulisan esensial sebagai partisi kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung r_2(n) untuk bilangan kecil dan membedakannya dari jumlah representasi tak negatif tak terurut.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi r_k(n): banyaknya tupel (x1, ..., xk) &isin; Z^k sehingga x1^2 + ... + xk^2 = n.</li><li>Peran permutasi posisi dan tanda (&plusmn;x, &plusmn;y).</li><li>Faktor pengali 8 untuk pasangan positif berbeda (0 &lt; x &lt; y).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_2(n) = |{(x, y) &isin; Z^2 : x^2 + y^2 = n}|. Setiap solusi positif berbeda x &lt; y menyumbang 8 tupel: (&plusmn;x, &plusmn;y) dan (&plusmn;y, &plusmn;x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung r_2(n) secara manual, cari dulu seluruh pasangan tak negatif x &le; y. Beri bobot: 1 untuk (0, 0), 4 untuk (x, 0) atau (x, x) dengan x &gt; 0, dan 8 untuk 0 &lt; x &lt; y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 5 hanya ada (1, 2) sehingga r_2(5) = 8. Untuk n = 25 ada (0, 5) [bobot 4] dan (3, 4) [bobot 8], sehingga r_2(25) = 12. Latihan: hitung r_2(1), r_2(2), r_2(10), dan r_2(50).</p>
  <h4>Batas Cakupan</h4><p>Rumus analitik r_2(n) dan r_4(n) Jacobi dibahas lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghindari kerancuan ketika membandingkan jawaban soal hitung 'berapa cara' di Bab 13 dan Bab 16. Sumber: Burton (2011) §13.1&ndash;§13.3; Grosswald (1985) Ch. 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah cara penulisan 25 = 5^2 + 0^2 = 3^2 + 4^2 (2 cara esensial) dengan r_2(25) = 12.</p>
  </details>
  <details>
  <summary><h3>C. Lintasan sejarah: Diophantus, Fermat, Euler, Legendre, Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Kronologi pembuktian tiga teorema besar jumlah kuadrat dari abad ke-3 hingga ke-19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan masing-masing teorema keterwakilan kuadrat dengan matematikawan pembuktinya dan metode kunci.</p>
  <h4>Poin bahasan</h4><ul><li>Diophantus &amp; Brahmagupta-Fibonacci: identitas perkalian jumlah dua kuadrat.</li><li>Fermat (1640) dan bukti pertama Euler (1749) untuk teorema dua kuadrat.</li><li>Lagrange (1770) untuk empat kuadrat; Legendre (1797&ndash;1798) dan Gauss (1801) untuk tiga kuadrat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan kekuatan hasil: Teorema Dua Kuadrat (Fermat-Euler) &rarr; Teorema Empat Kuadrat (Lagrange, memakai identitas empat kuadrat Euler 1748) &rarr; Teorema Tiga Kuadrat (Legendre-Gauss).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa pembuktian tidak harus berurutan secara dimensi: teorema 4 kuadrat justru terbukti secara elementer sebelum teorema 3 kuadrat yang lebih halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tonggak: identitas Euler untuk perkalian dua bilangan jumlah empat kuadrat muncul 1748 dan menjadi kunci bukti Lagrange 1770 (lalu disederhanakan oleh Euler sendiri). Latihan: susun tabel perbandingan syarat perlu-cukup untuk S_2, S_3, dan S_4.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan sejarah berfokus pada struktur bukti, bukan biografi terperinci.</p>
  <h4>Keterkaitan</h4><p>Menempatkan bab-bab selanjutnya dalam kerangka historis yang akurat. Sumber: Burton (2011) §13.1&ndash;§13.3; Grosswald (1985) Ch. 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira teorema tiga kuadrat lebih mudah dibuktikan dibanding teorema empat kuadrat karena angkanya lebih kecil.</p>
  </details>
  <details>
  <summary><h3>D. Identitas kuadrat dasar dan residu modulo 4 serta modulo 8</h3></summary>
  <p><strong>Catatan:</strong> Mengapa bilangan kuadrat sangat terbatas ketika dilihat modulo 4 dan modulo 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu segera menggunakan tabel residu kuadrat mod 4 dan mod 8 sebagai saringan utama penolakan.</p>
  <h4>Poin bahasan</h4><ul><li>Kuadrat modulo 4 hanya bernilai 0 atau 1.</li><li>Kuadrat modulo 8 hanya bernilai 0, 1, atau 4.</li><li>Akibat langsung pada jumlah 2 dan 3 kuadrat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x &isin; Z: x^2 &equiv; 0 atau 1 (mod 4); x^2 &equiv; 0, 1, atau 4 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel seluruh kombinasi penjumlahan k elemen dari {0, 1} mod 4 atau dari {0, 1, 4} mod 8. Nilai yang tidak pernah muncul langsung menjadi syarat penghalang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jumlah 2 kuadrat mod 4 hanya bisa 0+0=0, 0+1=1, atau 1+1=2; maka 3 (mod 4) mustahil! Jumlah 3 kuadrat mod 8 hanya bisa {0, 1, 2, 3, 4, 5, 6}; maka 7 (mod 8) mustahil! Latihan: tentukan residu kuadrat mod 3 dan mod 5 serta cek apakah ada nilai terlarang untuk dua kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan simbol Legendre penuh merujuk ke rumpun 04 (Buku 17&ndash;19).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan komputasional bagi Bab 4 (kegagalan S_2) dan Bab 6 (penghalang S_3). Sumber: Burton (2011) §13.1&ndash;§13.3; Grosswald (1985) Ch. 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap n &equiv; 1 (mod 4) sudah cukup menjamin n dapat ditulis sebagai jumlah dua kuadrat (salah untuk n = 21!).</p>
  </details>
  <details>
  <summary><h3>E. Peta cakupan terhadap Buku 21, 23, dan 29</h3></summary>
  <p><strong>Catatan:</strong> Penjelasan tegas batas buku ini agar tidak tumpang tindih dengan tripel Pythagoras, turun tak hingga umum, dan bilangan bulat Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi Buku 22 sebagai panduan keterwakilan kuadrat dan ke mana harus merujuk untuk pendalaman khusus.</p>
  <h4>Poin bahasan</h4><ul><li>Buku 21 menangani persamaan ternari x^2 + y^2 = z^2 (kasus khusus S_2 bernilai kuadrat).</li><li>Buku 23 menangani metode turun tak hingga secara umum termasuk kasus FLT n = 4.</li><li>Buku 29 membahas aritmetika gelanggang bilangan Gauss Z[i] secara penuh (di sini hanya pengantar jembatan di Bab 17).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fokus Buku 22: karakterisasi lengkap S_2, S_3, S_4, algoritma konstruksi dasar, penghitungan r_2/r_4, dan keterkaitannya dengan faktorisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat membaca Bab 8 (turun tak hingga) dan Bab 17 (bilangan Gauss), catat bahwa keduanya digunakan secara fungsional untuk membuktikan dan memahami jumlah kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh batas: membuktikan x^4 + y^4 = z^2 tidak punya solusi positif adalah materi Buku 23, sementara membuktikan prima p &equiv; 1 (mod 4) adalah jumlah dua kuadrat memakai turun tak hingga adalah materi Buku 22 Bab 8. Latihan: bedakan fokus Buku 21 dan Buku 22 terhadap persamaan x^2 + y^2 = 25.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup masalah Waring umum (jumlah pangkat k &ge; 3) selain sekilas catatan konteks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi orientasi awal sebelum memasuki teori inti jumlah dua kuadrat di Bab 2. Sumber: Burton (2011) §13.1&ndash;§13.3; Grosswald (1985) Ch. 1.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan pembuktian faktorisasi unik Z[i] secara penuh dengan kriteria dasar jumlah dua kuadrat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Jumlah dua kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat aljabar dasar S_2: ketertutupan terhadap perkalian lewat identitas Brahmagupta-Fibonacci, bentuk prima kecil p = 2 dan p = 5, serta penyusunan teorema karakterisasi lengkap Fermat-Euler.</p>
  <details>
  <summary><h3>A. Identitas Brahmagupta-Fibonacci (ketertutupan perkalian)</h3></summary>
  <p><strong>Catatan:</strong> Rumus aljabar fundamental yang menjamin hasil kali dua bilangan jumlah dua kuadrat tetap merupakan jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan, memverifikasi, dan memakai identitas Brahmagupta-Fibonacci dalam dua arah tanda.</p>
  <h4>Poin bahasan</h4><ul><li>Identitas dasar: (a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2 = (ac + bd)^2 + (ad - bc)^2.</li><li>Interpretasi sebagai norma bilangan kompleks: |a + bi|^2 &middot; |c + di|^2 = |(a + bi)(c + di)|^2.</li><li>Menghasilkan hingga dua representasi berbeda ketika faktor bukan kelipatan satu sama lain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika m = a^2 + b^2 dan n = c^2 + d^2, maka mn = (ac - bd)^2 + (ad + bc)^2 = (ac + bd)^2 + (ad - bc)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kebenaran dengan menjabarkan ruas kanan: suku silang -2abcd dan +2abcd saling meniadakan. Untuk hasil dua cara berbeda, pakai kedua kombinasi tanda sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 = 2^2 + 1^2 dan 13 = 3^2 + 2^2 memberi 65 = (6 - 2)^2 + (4 + 3)^2 = 4^2 + 7^2 = 16 + 49 = 65, serta (6 + 2)^2 + (4 - 3)^2 = 8^2 + 1^2 = 64 + 1 = 65. Latihan: nyatakan 85 = 5&middot;17 dan 145 = 5&middot;29 masing-masing sebagai jumlah dua kuadrat dalam dua cara berbeda.</p>
  <h4>Batas Cakupan</h4><p>Identitas ini tidak menjamin seluruh representasi ditemukan jika m atau n adalah bilangan kuadrat faktor lain.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin utama untuk membangun representasi bilangan komposit di Bab 3 dan faktorisasi di Bab 9. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis suku silang sehingga kedua pasang tidak saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan lengkap teorema jumlah dua kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Teorema Fermat-Euler tentang karakterisasi eksak seluruh bilangan bulat positif n &isin; S_2 dari faktorisasi primanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat perlu dan cukup n = x^2 + y^2 dengan tepat dan menerapkannya pada sembarang bilangan berfaktorisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan: n &ge; 1 adalah jumlah dua kuadrat jika dan hanya jika setiap faktor prima q &equiv; 3 (mod 4) memiliki eksponen genap dalam faktorisasi prima n.</li><li>Peran prima 2 dan prima p &equiv; 1 (mod 4): boleh memiliki eksponen ganjil maupun genap.</li><li>Ekuivalensi bentuk: n = m^2 &middot; k di mana k bebas kuadrat tanpa faktor prima q &equiv; 3 (mod 4).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tulis n = 2^a &middot; &Pi; p_i^{b_i} &middot; &Pi; q_j^{c_j} (p_i &equiv; 1 mod 4, q_j &equiv; 3 mod 4). Maka n &isin; S_2 &hArr; semua c_j genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) faktorkan n secara lengkap; (2) pisahkan semua faktor prima yang bersisa 3 mod 4; (3) periksa eksponen tiap faktor tersebut; (4) jika ada satu saja yang ganjil, n &notin; S_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 45 = 3^2 &middot; 5 (q = 3 punya eksponen 2 genap) &rArr; 45 &isin; S_2 (6^2 + 3^2). Sebaliknya 21 = 3^1 &middot; 7^1 (eksponen ganjil) &rArr; 21 &notin; S_2. Juga 18 = 2 &middot; 3^2 = 3^2 + 3^2 &isin; S_2. Latihan: uji 63, 98, 99, 108, dan 130.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian arah cukup untuk prima p &equiv; 1 (mod 4) diberikan bertahap di Bab 3 dan Bab 8; arah perlu di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Merupakan teorema inti pertama di seluruh buku. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menolak n = 9 atau n = 18 hanya karena memiliki faktor prima 3, padahal eksponennya genap (3^2).</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi untuk bilangan komposit dari faktor-faktornya</h3></summary>
  <p><strong>Catatan:</strong> Prosedur menggabungkan 2 = 1^2 + 1^2, faktor prima p &equiv; 1 (mod 4), dan kuadrat q^{2k} menjadi x^2 + y^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun representasi eksplisit bilangan komposit besar dari blok pembangun primanya.</p>
  <h4>Poin bahasan</h4><ul><li>Jika p = a^2 + b^2, maka 2p = (a + b)^2 + (a - b)^2.</li><li>Jika m = a^2 + b^2 dan q adalah faktor prima 3 mod 4 ber-eksponen 2k, maka m&middot;q^{2k} = (a&middot;q^k)^2 + (b&middot;q^k)^2.</li><li>Penggabungan berulang dengan Brahmagupta-Fibonacci.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skala kuadrat: m = x^2 + y^2 &rArr; m&middot;s^2 = (sx)^2 + (sy)^2. Penggandaan oleh 2: 2(x^2 + y^2) = (x + y)^2 + (x - y)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tarik keluar faktor kuadrat terbesar s^2 dari faktor 3 mod 4; (2) nyatakan tiap prima p_i = a_i^2 + b_i^2; (3) kalikan berantai via identitas Brahmagupta; (4) terapkan penggandaan 2 bila eksponen 2 ganjil; (5) kalikan kembali s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 90 = 2 &middot; 3^2 &middot; 5. Faktor 3^2 ditarik keluar (s = 3), tersisa 2&middot;5. Dari 5 = 2^2 + 1^2, 2&middot;5 = (2+1)^2 + (2-1)^2 = 3^2 + 1^2 = 10. Kalikan s = 3: 90 = 9^2 + 3^2 = 81 + 9 = 90. Latihan: bangun representasi eksplisit untuk 1170 = 2 &middot; 3^2 &middot; 5 &middot; 13.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan representasi tak negatif; untuk mencari semua representasi lihat Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan karakterisasi eksistensi dengan keterampilan konstruksi manual. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan balik faktor s pada kedua komponen x dan y.</p>
  </details>
  <details>
  <summary><h3>D. Representasi primitif versus tak primitif</h3></summary>
  <p><strong>Catatan:</strong> Definisi FPB(x, y) = 1 pada n = x^2 + y^2 dan dampaknya terhadap faktorisasi prima n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan suatu bilangan memiliki representasi primitif (tidak hanya representasi biasa).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi primitif: n = x^2 + y^2 dengan FPB(x, y) = 1.</li><li>Teorema: n &gt; 1 punya representasi primitif jika dan hanya jika 4 &nmid; n dan tidak ada prima q &equiv; 3 (mod 4) yang membagi n.</li><li>Alasan 4 &nmid; n: jika 4 | x^2 + y^2 maka x dan y harus keduanya genap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n &isin; S_2^{prim} &hArr; n = 2^a &middot; &Pi; p_i^{b_i} dengan a &isin; {0, 1} dan semua p_i &equiv; 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga syarat: (1) tidak ada faktor q &equiv; 3 (mod 4) sama sekali (meski eksponen genap!); (2) pangkat 2 paling tinggi 1; (3) semua faktor ganjil &equiv; 1 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 25 = 5^2 memiliki (3, 4) yang primitif dan (0, 5) yang tak primitif (FPB = 5). Sebaliknya 9 = 3^2 hanya punya (0, 3) tak primitif; 20 = 4&middot;5 hanya punya (2, 4) tak primitif. Latihan: uji mana di antara 10, 20, 45, 50, dan 65 yang punya representasi primitif.</p>
  <h4>Batas Cakupan</h4><p>Digunakan langsung pada pembuktian ketunggalan representasi prima dan penghitungan primitif Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke tripel Pythagoras primitif (Buku 21). Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka 45 = 3^2 &middot; 5 punya representasi primitif karena 45 &isin; S_2.</p>
  </details>
  <details>
  <summary><h3>E. Kasus khusus prima p = 2 dan ketunggalan untuk prima</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa 2 = 1^2 + 1^2 dan setiap prima p &equiv; 1 (mod 4) memiliki tepat satu cara tak terurut x^2 + y^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketunggalan representasi prima p = a^2 + b^2 (0 &lt; a &lt; b) tanpa memakai bilangan Gauss.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsikan p = a^2 + b^2 = c^2 + d^2 dengan a, b, c, d &gt; 0 berbeda.</li><li>Gunakan identitas p^2 = (ac + bd)^2 + (ad - bc)^2 = (ac - bd)^2 + (ad + bc)^2.</li><li>Tunjukkan p membagi salah satu dari (ac + bd) atau (ac - bd), lalu simpulkan {a, b} = {c, d}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Identitas kunci: (ad + bc)(ad - bc) = a^2d^2 - b^2c^2 = a^2(p - c^2) - (p - a^2)c^2 = p(a^2 - c^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti elementer: karena p prima membagi (ad + bc)(ad - bc), maka p | (ad + bc) atau p | (ad - bc). Dari persamaan p^2 = (ac &mp; bd)^2 + (ad &pm; bc)^2, suku yang terbagi p harus 0 atau p; bila p maka pasangan {a,b}={c,d} tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 13 hanya punya 2^2 + 3^2 (r_2(13) = 8). Jika seseorang mengklaim 13 punya dua representasi primitif berbeda, otomatis 13 harus bilangan komposit (metode faktorisasi Euler di Bab 9!). Latihan: buktikan secara ringkas bahwa jika n = 4^2 + 7^2 = 8^2 + 1^2, maka n pasti komposit (n = 65).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk prima; bilangan komposit seperti 65 = 5&middot;13 sengaja memiliki lebih dari satu representasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar metode faktorisasi Euler pada Bab 9. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketunggalan berarti hanya ada 1 pasangan berurutan (a, b), padahal r_2(p) = 8.</p>
  </details>
  <details>
  <summary><h3>F. Representasi ganda dan kriteria komposit Euler</h3></summary>
  <p><strong>Catatan:</strong> Konsekuensi langsung dari ketunggalan: dua representasi tak terurut berbeda menjamin n komposit dan mengungkap faktor nontrivianya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa dua pasangan berbeda (a, b) dan (c, d) langsung mematahkan keprimaan n.</p>
  <h4>Poin bahasan</h4><ul><li>Jika n = a^2 + b^2 = c^2 + d^2 dengan a &gt; c &gt; 0 dan b &lt; d, maka n pasti komposit.</li><li>Pengantar rumus faktorisasi Euler memakai FPB(a - c, d - b) dan FPB(a + c, d + b).</li><li>Kontras dengan 50 = 1^2 + 7^2 = 5^2 + 5^2 (satu primitif, satu tak primitif).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dari a^2 - c^2 = d^2 - b^2 &rArr; (a - c)(a + c) = (d - b)(d + b), faktorisasi n dapat ditarik langsung melalui FPB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah a^2 + b^2 = c^2 + d^2 benar-benar dua pasangan berbeda (bukan sekadar menukar x dan y atau tanda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 50 = 7^2 + 1^2 = 5^2 + 5^2 &rArr; 7^2 - 5^2 = 5^2 - 1^2 &rArr; 24 = 24; jelas 50 komposit. Pada 1000009 = 1000^2 + 3^2 = 972^2 + 235^2 (contoh klasik Euler!), langsung membuktikan 1000009 komposit! Latihan: gunakan 65 = 8^2 + 1^2 = 7^2 + 4^2 untuk memverifikasi 65 komposit.</p>
  <h4>Batas Cakupan</h4><p>Ekstraksi faktor eksplisit secara penuh dibahas pada Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Menjembatani sifat aljabar dasar menuju aplikasi faktorisasi di Bab 9. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 5^2 + 1^2 dan 1^2 + 5^2 sebagai dua representasi berbeda untuk membuktikan keprimaan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Syarat prima bersisa satu modulo empat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara lengkap mengapa -1 adalah residu kuadratik modulo prima p &equiv; 1 (mod 4) dan bagaimana fakta tersebut menghasilkan x^2 + y^2 = p melalui prinsip rumah merpati Thue.</p>
  <details>
  <summary><h3>A. Kekongruenan x^2 &equiv; -1 (mod p) untuk p &equiv; 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Jembatan utama dari teori residu kuadratik (rumpun 04) menuju jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan eksistensi akar -1 modulo p menggunakan teorema Wilson atau kriteria Euler.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti via teorema Wilson: untuk p = 4k + 1, ((p - 1)/2)! adalah solusi dari x^2 &equiv; -1 (mod p).</li><li>Bukti via kriteria Euler: (-1)^{(p-1)/2} = (-1)^{2k} = 1.</li><li>Penggunaan simbol Legendre (-1/p) = (-1)^{(p-1)/2}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema: Untuk prima ganjil p, kongruensi x^2 &equiv; -1 (mod p) memiliki solusi jika dan hanya jika p &equiv; 1 (mod 4). Solusi eksplisit: x = ((p - 1)/2)! mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan Wilson: (p - 1)! &equiv; -1 (mod p). Pasangkan faktor j dengan p - j &equiv; -j; ada (p - 1)/2 pasangan sehingga (p - 1)! &equiv; (-1)^{(p-1)/2} (((p-1)/2)!)^2 (mod p). Untuk p = 4k + 1 tanda menjadi +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 5, (5-1)/2 = 2, 2! = 2, dan 2^2 = 4 &equiv; -1 (mod 5). Untuk p = 13, 6! = 720 = 55&middot;13 + 5 &equiv; 5 (mod 13), dan 5^2 = 25 &equiv; -1 (mod 13). Latihan: hitung ((p-1)/2)! mod p untuk p = 17 dan verifikasi kuadratnya.</p>
  <h4>Batas Cakupan</h4><p>Detail sifat simbol Legendre lainnya tetap merujuk ke rumpun 04 (Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi bukti Thue pada Subbab 3B dan bukti turun tak hingga Bab 8. Sumber: Burton (2011) §13.2; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus faktorial x = ((p - 1)/2)! untuk p &equiv; 3 (mod 4) (justru memberi x^2 &equiv; +1 mod p).</p>
  </details>
  <details>
  <summary><h3>B. Bukti Thue (prinsip rumah merpati) untuk p = a^2 + b^2</h3></summary>
  <p><strong>Catatan:</strong> Bukti paling singkat, elegan, dan konstruktif bahwa setiap prima p &equiv; 1 (mod 4) adalah jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan seluruh langkah bukti Thue dari solusi s^2 &equiv; -1 (mod p) hingga a^2 + b^2 = p.</p>
  <h4>Poin bahasan</h4><ul><li>Tetapkan m = floor(&radic;p), sehingga (m + 1)^2 &gt; p.</li><li>Bangun himpunan (m + 1)^2 pasangan (u, v) dengan 0 &le; u, v &le; m dan evaluasi u + s&middot;v (mod p).</li><li>Pigeonhole: dua pasangan berbeda memberi residu sama &rArr; a = u1 - u2, b = v2 - v1 memenuhi a &equiv; s&middot;b (mod p).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena 0 &lt; a^2 + b^2 &le; m^2 + m^2 = 2m^2 &lt; 2p dan p | (a^2 + b^2), wajib a^2 + b^2 = p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiga titik kritis: (1) banyaknya pasangan (m + 1)^2 melebihi p kelas sisa; (2) pasangan (a, b) tak nol karena (u1, v1) &ne; (u2, v2); (3) a^2 + b^2 &equiv; (s^2 + 1)b^2 &equiv; 0 (mod p) dan 0 &lt; a^2 + b^2 &lt; 2p memaksa nilai tepat p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 13, s = 5, m = 3 (0 &le; u, v &le; 3). Evaluasi u + 5v mod 13: (2, 0) &rarr; 2 dan (0, 3) &rarr; 15 &equiv; 2. Maka a = 2 - 0 = 2, b = 3 - 0 = 3. Cek: 2^2 + 3^2 = 4 + 9 = 13! Latihan: jalankan bukti Thue dengan s = 4 untuk p = 17.</p>
  <h4>Batas Cakupan</h4><p>Bandingkan dengan bukti turun tak hingga Fermat-Euler pada Bab 8 yang bersifat algoritmis iteratif.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan pembuktian arah cukup Teorema Dua Kuadrat di Bab 2B. Sumber: Burton (2011) §13.2; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa batas ketat 0 &lt; a^2 + b^2 &lt; 2p (jika menggunakan m = ceil(&radic;p), bisa muncul 2p!).</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi melalui contoh prima kecil (p = 5, 13, 17, 29, 37, 41)</h3></summary>
  <p><strong>Catatan:</strong> Katalog dasar prima Pythagorean pertama beserta akar s modulo p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghafal dan memverifikasi tabel enam prima 1 mod 4 pertama beserta representasinya.</p>
  <h4>Poin bahasan</h4><ul><li>5 = 1^2 + 2^2 (s = 2), 13 = 2^2 + 3^2 (s = 5), 17 = 1^2 + 4^2 (s = 4).</li><li>29 = 2^2 + 5^2 (s = 12), 37 = 1^2 + 6^2 (s = 6), 41 = 4^2 + 5^2 (s = 9).</li><li>Hubungan a &equiv; &plusmn;s&middot;b (mod p).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap prima p &equiv; 1 (mod 4) mempunyai pasangan tunggal (a, b) dengan 0 &lt; a &lt; b dan satu di antaranya genap, satu ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk prima kecil, segera periksa nilai p - 1^2, p - 2^2, dst.; untuk prima besar gunakan metode Cornacchia (Subbab 3D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 41, s = 9 (9^2 = 81 = 2&middot;41 - 1 &equiv; -1). Cek dari 4^2 + 5^2 = 41: 4 &equiv; 9&middot;5 = 45 &equiv; 4 (mod 41). Latihan: lengkapi nilai s dan (a, b) untuk p = 53, 61, 73, 89, dan 97.</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi cepat yang sering muncul kembali pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan bakar latihan penggabungan bilangan komposit Bab 13. Sumber: Burton (2011) §13.2; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan 9, 21, atau 33 sebagai prima bersisa 1 modulo 4.</p>
  </details>
  <details>
  <summary><h3>D. Algoritma Euclid terpotong (metode Cornacchia)</h3></summary>
  <p><strong>Catatan:</strong> Metode praktis super cepat untuk mencari a dan b dari s^2 &equiv; -1 (mod p) bagi prima besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan algoritma Cornacchia (Euclid dihentikan saat sisa pertama &lt; &radic;p) secara akurat.</p>
  <h4>Poin bahasan</h4><ul><li>Mulai algoritma Euclid pada pasangan (p, s) dengan s &le; (p - 1)/2.</li><li>Hentikan tepat saat sisa pertama r_k memenuhi r_k &lt; &radic;p.</li><li>Maka a = r_k dan b = &radic;(p - r_k^2) adalah bilangan bulat eksak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk x^2 + y^2 = p dengan s^2 &equiv; -1 (mod p): jalankan r_{i+1} = r_{i-1} mod r_i mulai r0 = p, r1 = s. Ambil sisa pertama r_k &lt; &radic;p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan memakai akar s yang memenuhi 1 &le; s &lt; p/2 (jika s &gt; p/2, ganti dengan p - s). Hentikan segera pada sisa pertama di bawah &radic;p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 97 (&radic;97 &approx; 9,85), s = 22 (22^2 = 484 = 5&middot;97 - 1 &equiv; -1 mod 97). Euclid: 97 mod 22 = 9. Karena 9 &lt; 9,85, berhenti! a = 9, b = &radic;(97 - 81) = &radic;16 = 4. Jadi 97 = 9^2 + 4^2 = 81 + 16 = 97! Latihan: gunakan algoritma Cornacchia untuk p = 101 dengan s = 10 dan p = 257 dengan s = 16 (atau p = 89 dengan s = 34).</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan umum x^2 + d&middot;y^2 = p diperlukan syarat tambahan; di sini khusus d = 1.</p>
  <h4>Keterkaitan</h4><p>Sangat efisien dibanding turun tak hingga penuh untuk prima tiga hingga lima digit. Sumber: Burton (2011) §13.2; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sisa r_k sebelum atau sesudah sisa pertama di bawah &radic;p, sehingga p - r_k^2 bukan kuadrat sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Catatan ringkas bukti kincir angin Zagier (1990)</h3></summary>
  <p><strong>Catatan:</strong> Sekilas intuisi involusi satu kalimat Don Zagier sebagai pengayaan teoretis tanpa rumus rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghargai keunikan bukti kombinatorial Zagier atas himpunan tripel (x, y, z) dengan x^2 + 4yz = p.</p>
  <h4>Poin bahasan</h4><ul><li>Himpunan hingga S = {(x, y, z) &isin; Z_{&gt;0}^3 : x^2 + 4yz = p}.</li><li>Dua involusi pada S: involusi tak trivial Zagier (1 titik tetap) dan involusi sederhana (x, y, z) &rarr; (x, z, y).</li><li>Karena |S| ganjil dari involusi pertama, involusi kedua wajib punya titik tetap y = z &rArr; p = x^2 + (2y)^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Involusi f pada himpunan hingga S memenuhi f(f(u)) = u; paritas jumlah titik tetap selalu sama dengan paritas |S|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup pahami gagasan inti 'dua involusi pada himpunan sama' sebagai pelengkap wawasan di samping bukti konstruktif Thue dan Cornacchia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 13, S = {(1,1,3), (1,3,1), (3,1,1)} memiliki |S| = 3 (ganjil). Titik tetap involusi kedua adalah (3, 1, 1) &rArr; 13 = 3^2 + 4(1)^2 = 3^2 + 2^2! Latihan: daftarkan seluruh elemen S untuk p = 17 dan temukan titik tetap y = z.</p>
  <h4>Batas Cakupan</h4><p>Bukti Zagier bersifat eksistensial (tidak memberi algoritma langsung seperti Cornacchia).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekayaan metode bukti dalam teori bilangan modern (Zagier, 1990). Sumber: Burton (2011) §13.2; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik tetap (1, (p-1)/4, 1) adalah titik tetap y = z (kecuali p = 5).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Penyebab kegagalan keterwakilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara lengkap arah perlu teorema jumlah dua kuadrat: mengapa prima q &equiv; 3 (mod 4) dan kelipatannya ber-eksponen ganjil tidak pernah dapat dinyatakan sebagai x^2 + y^2.</p>
  <details>
  <summary><h3>A. Lema pembagi prima q &equiv; 3 (mod 4) dari x^2 + y^2</h3></summary>
  <p><strong>Catatan:</strong> Sifat kunci: jika prima q &equiv; 3 (mod 4) membagi x^2 + y^2, maka q wajib membagi x dan y sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan lema ini melalui kontradiksi dan teorema kecil Fermat.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsikan q | (x^2 + y^2) tetapi q &nmid; y.</li><li>Kalikan dengan invers y mod q diperoleh (xy^{-1})^2 &equiv; -1 (mod q).</li><li>Kontradiksi dengan teorema kecil Fermat karena q = 4k + 3 membuat (-1)^{2k+1} = -1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lema: Untuk prima q &equiv; 3 (mod 4) dan x, y &isin; Z, berlaku q | (x^2 + y^2) &rArr; q | x dan q | y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bukti langsung: jika q &nmid; x dan q &nmid; y, maka x^{q-1} &equiv; 1 dan y^{q-1} &equiv; 1 (mod q). Dari x^2 &equiv; -y^2, pangkatkan (q-1)/2 = 2k+1: x^{q-1} &equiv; (-1)^{2k+1} y^{q-1} = -y^{q-1} &rArr; 1 &equiv; -1 (mod q), kontradiksi karena q ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cek apakah 7 | (x^2 + y^2) mungkin terjadi untuk x, y koprima: tidak! Hanya 7 | 7^2 + 0^2 atau 7 | 7^2 + 14^2 yang mungkin. Latihan: buktikan bahwa jika 11 | (x^2 + y^2), maka 121 | (x^2 + y^2).</p>
  <h4>Batas Cakupan</h4><p>Lema ini gagal untuk q = 2 (contoh 2 | 1^2 + 1^2) dan untuk q &equiv; 1 (mod 4) (contoh 5 | 1^2 + 2^2).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi mutlak bagi pembuktian arah perlu Bab 4B. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada q | (x^2 + y^2) &rArr; q | x tanpa menyimpulkan q^2 | (x^2 + y^2).</p>
  </details>
  <details>
  <summary><h3>B. Bukti arah perlu via penurunan pangkat eksponen ganjil</h3></summary>
  <p><strong>Catatan:</strong> Mengapa eksponen v_q(n) harus genap untuk setiap prima q &equiv; 3 (mod 4) bila n = x^2 + y^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan arah perlu teorema dua kuadrat secara utuh dalam lima baris aljabar.</p>
  <h4>Poin bahasan</h4><ul><li>Jika n = x^2 + y^2 dan q | n dengan q &equiv; 3 (mod 4), maka q | x dan q | y.</li><li>Tulis x = qx1, y = qy1 sehingga n / q^2 = x1^2 + y1^2.</li><li>Ulangi pembagian q^2 hingga q tidak membagi hasil bagi; eksponen total q wajib genap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi p-adik v_q(n): eksponen tertinggi sehingga q^{v_q(n)} | n. Jika n &isin; S_2 dan q &equiv; 3 (mod 4), maka v_q(n) genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti formal memakai turun eksponen atau FPB: bagi x dan y dengan g = FPB(x, y), tulis n = g^2(x0^2 + y0^2). Karena FPB(x0, y0) = 1, lema Bab 4A melarang q | (x0^2 + y0^2), sehingga semua faktor q wajib terkumpul di g^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada n = 189 = 3^3 &middot; 7, v_3(189) = 3 (ganjil) dan v_7(189) = 1 (ganjil). Cukup satu saja yang ganjil sudah menggugurkan n &notin; S_2! Pada n = 196 = 2^2 &middot; 7^2, v_7(196) = 2 (genap), maka 196 = 14^2 + 0^2 &isin; S_2. Latihan: uji eksponen semua prima 3 mod 4 pada 245, 315, dan 441.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji penolakan S_2; tidak memberi informasi apakah n &isin; S_3 atau S_4.</p>
  <h4>Keterkaitan</h4><p>Menutup lengkap kedua arah Teorema Fermat-Euler dari Bab 2B. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktorisasi prima 3 mod 4 berjumlah dua buah (misal 3 &middot; 7 = 21) saling meniadakan karena 21 &equiv; 1 (mod 4)!</p>
  </details>
  <details>
  <summary><h3>C. Jebakan klasik n &equiv; 1 (mod 4) tetapi gagal S_2 (contoh 21, 33, 57)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam perbedaan antara 'n &equiv; 1 (mod 4)' dan 'semua faktor prima n &equiv; 1 (mod 4)'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan contoh tandingan instan bagi kekeliruan konvers mod 4.</p>
  <h4>Poin bahasan</h4><ul><li>Perkalian dua prima 3 mod 4 menghasilkan bilangan bersisa 1 mod 4: (4a+3)(4b+3) &equiv; 1 (mod 4).</li><li>Daftar contoh tandingan terkecil: 21 = 3&middot;7, 33 = 3&middot;11, 57 = 3&middot;19, 69 = 3&middot;23, 77 = 7&middot;11.</li><li>Pengingat kritis: residu 1 mod 4 cukup hanya bila n PRIMA.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat n &equiv; 1 (mod 4) adalah syarat perlu bagi prima ganjil p &isin; S_2, tetapi bukan syarat cukup bagi bilangan komposit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menguji bilangan n &equiv; 1 (mod 4) yang lebih besar dari 5, selalu faktorkan dulu sebelum menyimpulkan n &isin; S_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 21 &equiv; 1 (mod 4), tetapi 21 = 3 &middot; 7 tidak bisa ditulis sebagai jumlah dua kuadrat (kuadrat &le; 21: 0, 1, 4, 9, 16; selisih dengan 21: 21, 20, 17, 12, 5 &mdash; tidak ada kuadrat!). Latihan: buktikan 33 dan 77 gagal S_2 baik dengan faktorisasi maupun cek tabel selisih.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan kesalahan logika konvers pada bilangan komposit.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan utama katalog kesalahan umum pada Bab 12. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 2025? (itu kuadrat) atau 2021 = 43&middot;47 (gagal!) dapat ditulis sebagai jumlah dua kuadrat hanya karena bersisa 1 mod 4.</p>
  </details>
  <details>
  <summary><h3>D. Saringan cepat modulo 4, 8, dan 3 untuk penolakan awal</h3></summary>
  <p><strong>Catatan:</strong> Daftar saringan cepat sebelum melakukan faktorisasi bilangan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggugurkan sekitar separuh bilangan secara mental dalam satu detik.</p>
  <h4>Poin bahasan</h4><ul><li>Jika n &equiv; 3 (mod 4), langsung gugur (n &notin; S_2).</li><li>Jika n = 4^a(8b + 7), langsung gugur baik dari S_2 maupun S_3.</li><li>Cek v_3(n) ganjil lewat uji jumlah digit habis dibagi 3 tapi tidak 9.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Saringan mod 4: n &equiv; 3 (mod 4) &rArr; n &notin; S_2. Saringan v_3: 3 | n dan 9 &nmid; n &rArr; n &notin; S_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan saringan tercepat: (1) cek 2 digit terakhir mod 4; (2) cek v_3(n) dengan jumlah digit; (3) faktorkan sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 12345 punya jumlah digit 15 (habis dibagi 3, tidak habis dibagi 9), sehingga v_3(12345) = 1 (ganjil) &rArr; langsung tolak tanpa faktorisasi penuh! Latihan: saring daftar {43, 45, 51, 52, 57, 63, 75, 91} secara mental.</p>
  <h4>Batas Cakupan</h4><p>Saringan yang lolos tidak menjamin n &isin; S_2 (seperti 21 lolos mod 4 dan tidak habis dibagi 9, tapi v_3 = 1 menggugurkannya).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan saringan cepat S_2 ke saringan penghalang S_3 di Bab 6. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa v_3 = 1 untuk bilangan yang berakhiran 1 atau 5 seperti 15, 21, 33, 57.</p>
  </details>
  <details>
  <summary><h3>E. Kepadatan asimtotik bilangan jumlah dua kuadrat (Landau-Ramanujan)</h3></summary>
  <p><strong>Catatan:</strong> Pengayaan teoretis tentang betapa jarangnya anggota S_2 saat n membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa semakin besar batas X, proporsi bilangan di [1, X] yang merupakan jumlah dua kuadrat justru menuju nol.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi B(X) = |{n &le; X : n &isin; S_2}|.</li><li>Teorema Landau-Ramanujan (1908): B(X) ~ K &middot; X / &radic;(ln X), dengan K &approx; 0,7642236.</li><li>Kontras dengan S_3 (densitas positif 5/6) dan S_4 (densitas penuh 1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Landau-Ramanujan: K = (1/&radic;2) &Pi;_{q &equiv; 3 (mod 4)} (1 - q^{-2})^{-1/2} &approx; 0,7642236.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus K &middot; X / &radic;(ln X) hanya sebagai taksiran makro untuk melihat tren; untuk X kecil (seperti X = 100) hitung manual atau dari daftar Bab 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan: dari 1 sampai 10, ada 7 anggota S_2 (0 tidak dihitung: 1, 2, 4, 5, 8, 9, 10 = 70%). Untuk X = 100, terdapat tepat 43 bilangan di S_2 (dirinci pada Bab 11E dan Bab 18B). Saat X = 10^6, proporsinya turun di bawah 21%. Latihan: jelaskan secara intuitif mengapa bertambahnya jumlah faktor prima q &equiv; 3 (mod 4) menekan kepadatan S_2.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian analitik teorema Landau-Ramanujan memakai fungsi zeta Dedekind dan berada jauh di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks besar sebelum beralih ke jumlah tiga kuadrat pada Bab 5. Sumber: Burton (2011) §13.2; Niven, Zuckerman &amp; Montgomery (1991) §6.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena banyak bilangan prima 1 mod 4 tak hingga, maka proporsi S_2 tetap konstan seperti 50%.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Jumlah tiga kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teorema tiga kuadrat Legendre-Gauss (1797&ndash;1801): pernyataan eksak n &notin; {4^a(8b + 7)}, intuisi pembuktian, penurunan dari bilangan kuadrat, serta konstruksi sistematis untuk n kecil hingga sedang.</p>
  <details>
  <summary><h3>A. Pernyataan lengkap teorema Legendre-Gauss</h3></summary>
  <p><strong>Catatan:</strong> Karakterisasi penuh kapan bilangan bulat tak negatif n dapat ditulis sebagai x^2 + y^2 + z^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria tunggal 4^a(8b + 7) untuk memutuskan n &isin; S_3 secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan: n &isin; Z_{&ge;0} adalah jumlah tiga kuadrat jika dan hanya jika n tidak berbentuk 4^a(8b + 7) untuk a, b &isin; Z_{&ge;0}.</li><li>Peran faktor 4^a: membagi habis oleh 4 tidak mengubah status keterwakilan tiga kuadrat.</li><li>Perbandingan dramatis dengan S_2: faktor prima 3 mod 4 tidak lagi menjadi penghalang!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n &isin; S_3 &hArr; n &ne; 4^a(8b + 7) untuk semua bilangan bulat tak negatif a, b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) selama n genap dan habis dibagi 4, bagi n dengan 4 berulang-ulang; (2) periksa sisa hasil bagi terakhir m terhadap 8; (3) jika m &equiv; 7 (mod 8) maka n &notin; S_3; selain itu n &isin; S_3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji n = 112. Bagi 4: 112 &rarr; 28 &rarr; 7. Karena 7 &equiv; 7 (mod 8), maka 112 = 4^2(8&middot;0 + 7) &notin; S_3! Uji n = 12: 12 / 4 = 3 &not;&equiv; 7 (mod 8), maka 12 = 2^2 + 2^2 + 2^2 &isin; S_3. Latihan: uji 28, 30, 31, 60, 92, 120, dan 240.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap teorema tiga kuadrat (via bentuk kuadrat ternari Gauss) di luar cakupan buku elementer; di sini dijelaskan arah perlu (Bab 6) dan strategi konstruksi.</p>
  <h4>Keterkaitan</h4><p>Merupakan jembatan antara teorema dua kuadrat (Bab 2) dan empat kuadrat (Bab 7). Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa n mod 8 = 7 dan melupakan kelipatan 4^a seperti 28 = 4&middot;7 atau 60 = 4&middot;15.</p>
  </details>
  <details>
  <summary><h3>B. Catatan khusus: ketiadaan identitas perkalian tiga kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa metode Brahmagupta-Fibonacci gagal diperluas ke tiga kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan contoh tandingan bahwa himpunan S_3 tidak tertutup terhadap perkalian.</p>
  <h4>Poin bahasan</h4><ul><li>3 = 1^2 + 1^2 + 1^2 &isin; S_3 dan 5 = 2^2 + 1^2 + 0^2 &isin; S_3.</li><li>Namun hasil kalinya 3 &middot; 5 = 15 &equiv; 7 (mod 8) tidak berada di S_3!</li><li>Fakta aljabar (Hurwitz): identitas komposisi kuadrat hanya ada di dimensi 1, 2, 4, dan 8.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_3 tidak tertutup terhadap operasi perkalian: terdapat m, n &isin; S_3 dengan m&middot;n &notin; S_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mencoba mencari rumus umum (a^2+b^2+c^2)(d^2+e^2+f^2) = x^2+y^2+z^2; gunakan contoh tandingan 3&middot;5 = 15 untuk mematahkan dugaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lain: 3 &middot; 21 = 63 (keduanya di S_3: 3=1+1+1, 21=16+4+1; tetapi 63 &equiv; 7 mod 8 gagal S_3!). Latihan: temukan dua pasangan (m, n) berbeda dengan m, n &isin; S_3 tetapi mn = 28 atau mn = 60.</p>
  <h4>Batas Cakupan</h4><p>Teorema Hurwitz tentang aljabar komposisi norm hanya dikutip sebagai konteks sejarah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa bukti S_3 jauh lebih sulit dibanding S_2 maupun S_4. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena S_2 dan S_4 tertutup terhadap perkalian, S_3 pasti juga tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi sistematis n = x^2 + y^2 + z^2 via S_2</h3></summary>
  <p><strong>Catatan:</strong> Strategi praktis mencari tiga kuadrat dengan mengurangkan satu kuadrat z^2 agar sisa n - z^2 &isin; S_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan representasi tiga kuadrat untuk bilangan 2&ndash;3 digit secara efisien.</p>
  <h4>Poin bahasan</h4><ul><li>Pilih nilai z sedemikian sehingga n - z^2 memenuhi kriteria S_2 (terutama prima p &equiv; 1 mod 4).</li><li>Manfaatkan kongruensi: untuk n ganjil gunakan z genap atau ganjil agar sisa n - z^2 &equiv; 1 atau 2 (mod 4).</li><li>Kaitkan sisa n - z^2 dengan tabel S_2 Bab 3C.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n &isin; S_3 &hArr; terdapat z &isin; Z dengan 0 &le; z &le; floor(&radic;n) sehingga n - z^2 &isin; S_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) uji apakah n sendiri sudah di S_2 (ambil z = 0); (2) jika belum, coba z = 1, 2, 3, ... (atau mundur dari floor(&radic;n)); (3) hentikan begitu n - z^2 adalah prima 1 mod 4 atau 2 kali prima 1 mod 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 35. z = 0: 35 (gagal); z = 1: 34 = 2&middot;17 &isin; S_2! Karena 34 = 5^2 + 3^2, diperoleh 35 = 5^2 + 3^2 + 1^2. Atau z = 3: 35 - 9 = 26 = 5^2 + 1^2 &rArr; 35 = 5^2 + 3^2 + 1^2. Latihan: cari representasi tiga kuadrat untuk 43, 59, 66, dan 83.</p>
  <h4>Batas Cakupan</h4><p>Algoritma ini bersifat heuristik untuk tangan; tetap dijamin berhasil oleh teorema Legendre-Gauss bila n &ne; 4^a(8b + 7).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keterampilan S_2 Bab 2&ndash;3 ke konstruksi S_3. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Mencoba z yang membuat n - z^2 &equiv; 3 (mod 4) sehingga langsung gagal S_2.</p>
  </details>
  <details>
  <summary><h3>D. Variasi tiga kuadrat positif tegas (x, y, z &ge; 1)</h3></summary>
  <p><strong>Catatan:</strong> Kapan bilangan bisa dinyatakan dengan tiga kuadrat tanpa memakai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pengecualian tambahan seperti 1, 2, 5, 10, dan kelipatan 4^a.</p>
  <h4>Poin bahasan</h4><ul><li>Jelas n = 1, 2, 4, 5, 10 gagal positif tegas (sedangkan 6 = 2^2 + 1^2 + 1^2 berhasil).</li><li>Peran n &equiv; 0 (mod 4): jika 4 | x^2+y^2+z^2 maka x, y, z genap sehingga bisa dibagi 4.</li><li>Contoh bilangan yang di S_3 tapi hanya punya solusi ber-nol: 5 = 2^2 + 1^2 + 0^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat x, y, z &ge; 1 mengharuskan n &ge; 3 dan menyingkirkan bilangan yang semua representasinya mengandung 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji selalu secara terpisah bila soal tegas meminta 'bilangan asli' atau 'bulat positif'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 25 = 4^2 + 3^2 + 0^2 hanya punya (0, 3, 4) yang mengandung 0; tidak ada tiga kuadrat positif berjumlah 25! Cek: kuadrat &le; 24 adalah {1, 4, 9, 16}; tidak ada jumlah 3 elemen yang tepat 25. Latihan: periksa apakah 10, 14, 18, dan 26 dapat ditulis sebagai jumlah tiga kuadrat positif tegas.</p>
  <h4>Batas Cakupan</h4><p>Teorema karakterisasi lengkap S_3 positif tegas (daftar pengecualian 4^a&middot;m dengan m &isin; {1, 2, 5, 10, 13, 25, 37, 58, 85, 130, ...}) hanya disinggung sebagai catatan lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kewaspadaan off-by-one antara domain Z_{&ge;0} dan Z_{&gt;0}. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 4^a(8b + 7) adalah satu-satunya pengecualian untuk tiga kuadrat positif tegas.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi cepat: setiap bilangan n = 8k + 3 adalah jumlah 3 kuadrat ganjil</h3></summary>
  <p><strong>Catatan:</strong> Akibat elegan teorema Legendre-Gauss yang mendasari bukti teorema bilangan segitiga Gauss (Eureka!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan fakta 8k + 3 &rArr; tiga kuadrat ganjil dan menghubungkannya dengan jumlah tiga bilangan segitiga.</p>
  <h4>Poin bahasan</h4><ul><li>Karena 8k + 3 &not;&equiv; 7 (mod 8), selalu ada x, y, z dengan x^2 + y^2 + z^2 = 8k + 3.</li><li>Uji mod 8: satu-satunya cara tiga kuadrat berjumlah 3 mod 8 adalah 1 + 1 + 1, sehingga x, y, z wajib ketiganya ganjil!</li><li>Tulis x = 2a+1, y = 2b+1, z = 2c+1 &rArr; k = a(a+1)/2 + b(b+1)/2 + c(c+1)/2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema Bilangan Segitiga Gauss (1796): Setiap bilangan bulat tak negatif k adalah jumlah tiga bilangan segitiga T_a + T_b + T_c, dengan T_a = a(a + 1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyatakan k sebagai jumlah 3 bilangan segitiga, nyatakan 8k + 3 sebagai jumlah 3 kuadrat ganjil (2a+1)^2 + (2b+1)^2 + (2c+1)^2 lalu baca a, b, c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: k = 10 &rArr; 8(10) + 3 = 83 = 9^2 + 1^2 + 1^2 = (2&middot;4+1)^2 + (2&middot;0+1)^2 + (2&middot;0+1)^2 &rArr; 10 = T_4 + T_0 + T_0 = 10 + 0 + 0. Atau 83 = 7^2 + 5^2 + 3^2 &rArr; 10 = T_3 + T_2 + T_1 = 6 + 3 + 1! Latihan: nyatakan k = 15 dan k = 25 sebagai jumlah tiga bilangan segitiga.</p>
  <h4>Batas Cakupan</h4><p>Menjadi contoh mahakarya hubungan aljabar antara S_3 dan bilangan figuratif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman aplikasi teorema tiga kuadrat sebelum menganalisis penghalangnya di Bab 6. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan 4 + 1 + 1 = 6 mod 8 dan mengira 8k + 3 bisa dibangun oleh kuadrat genap.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Bentuk yang menghalangi tiga kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat arah perlu teorema Legendre-Gauss: mengapa n = 4^a(8b + 7) mustahil ditulis sebagai jumlah tiga kuadrat menggunakan analisis paritas dan modulo 8.</p>
  <details>
  <summary><h3>A. Mengapa 8b + 7 mustahil menjadi jumlah tiga kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Analisis lengkap seluruh kombinasi tiga residu kuadrat modulo 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dalam satu tabel kecil bahwa 7 mod 8 tidak pernah tercapai dari tiga kuadrat.</p>
  <h4>Poin bahasan</h4><ul><li>Himpunan kuadrat mod 8 adalah Q_8 = {0, 1, 4}.</li><li>Semua jumlah 3 elemen (dengan pengulangan) dari {0, 1, 4} mod 8.</li><li>Hasil union: {0, 1, 2, 3, 4, 5, 6}; angka 7 absen!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel penjumlahan mod 8: 0+0+0=0, 0+0+1=1, 0+1+1=2, 1+1+1=3, 0+0+4=4, 0+1+4=5, 1+1+4=6, 0+4+4=0, 1+4+4=1, 4+4+4=4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ada tepat C(3+3-1, 3) = 10 kombinasi tak terurut tiga elemen dari {0, 1, 4}. Periksa kesepuluhnya satu per satu untuk menjamin bukti tuntas tanpa celah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 7, 15, 23, 31, 39, 47 semuanya bersisa 7 mod 8 sehingga mustahil di S_3. Latihan: gunakan argumen tabel serupa untuk membuktikan bahwa tidak ada bilangan 15 mod 16 yang terhindar dari kasus 7 mod 8.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani a = 0; kasus umum 4^a dibuktikan via penurunan pada Subbab 6B.</p>
  <h4>Keterkaitan</h4><p>Memperluas pengenalan mod 8 dari Bab 1D menjadi bukti tuntas. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'ada 3 bilangan ganjil' lalu lupa memeriksa kasus 1 ganjil + 2 genap (misal 1 + 4 + 4 = 9 &equiv; 1).</p>
  </details>
  <details>
  <summary><h3>B. Invariansi pembagian 4 pada persamaan x^2 + y^2 + z^2 = 4m</h3></summary>
  <p><strong>Catatan:</strong> Bukti kunci bahwa jika jumlah tiga kuadrat habis dibagi 4, maka ketiga bilangan pembentuknya wajib genap semua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara induksi bahwa 4^a(8b + 7) &notin; S_3 untuk setiap a &ge; 0.</p>
  <h4>Poin bahasan</h4><ul><li>Modulo 4, kuadrat hanya 0 atau 1.</li><li>Satu-satunya kombinasi tiga elemen dari {0, 1} yang berjumlah 0 (mod 4) adalah 0 + 0 + 0 = 0.</li><li>Jadi x, y, z genap &rArr; (x/2)^2 + (y/2)^2 + (z/2)^2 = m.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Implikasi penurunan: x^2 + y^2 + z^2 = 4m &rArr; x, y, z genap &rArr; m &isin; S_3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Induksi pada eksponen a: basis a = 0 adalah Subbab 6A (8b + 7 &notin; S_3). Langkah induksi: andaikan 4^a(8b + 7) = x^2 + y^2 + z^2 untuk a &ge; 1; maka ruas kiri habis dibagi 4, memaksa x, y, z genap sehingga 4^{a-1}(8b + 7) &isin; S_3, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji 60 = 4^1 &middot; 15. Jika 60 = x^2 + y^2 + z^2, wajib x, y, z genap, sehingga 15 = (x/2)^2 + (y/2)^2 + (z/2)^2; kontradiksi karena 15 &equiv; 7 (mod 8)! Latihan: buktikan 112 dan 240 gagal S_3 dengan induksi penurunan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk tiga kuadrat; untuk empat kuadrat, 1 + 1 + 1 + 1 = 4 &equiv; 0 (mod 4) sehingga empat bilangan ganjil BISA berjumlah kelipatan 4!</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara mendalam kontras antara S_3 dan S_4 di Bab 7. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan lema 'habis dibagi 4 maka semua genap' pada jumlah empat kuadrat (salah untuk 4 = 1+1+1+1!).</p>
  </details>
  <details>
  <summary><h3>C. Daftar sistematis bilangan terlarang di bawah 200</h3></summary>
  <p><strong>Catatan:</strong> Menyusun dan mengenali seluruh anggota barisan OEIS A004215 pada rentang 1 sampai 200.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangkitkan semua bilangan penghalang S_3 hingga batas tertentu secara berurutan tanpa ada yang terlewat.</p>
  <h4>Poin bahasan</h4><ul><li>a = 0: 7, 15, 23, 31, 39, 47, 55, 63, 71, 79, 87, 95, 103, 111, 119, 127, 135, 143, 151, 159, 167, 175, 183, 191, 199.</li><li>a = 1 (4&middot;(8b+7)): 28, 60, 92, 124, 156, 188.</li><li>a = 2 (16&middot;(8b+7)): 112.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas asimtotik penghalang: 1/8 + 1/32 + 1/128 + ... = (1/8) / (1 - 1/4) = 1/6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan terpisah per nilai a (a = 0, 1, 2, ...) lalu gabungkan dan urutkan menaik. Karena setiap bilangan memiliki valuasi 4-adik unik, tidak ada satu pun angka yang muncul di dua daftar a berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh awal terurut: 7, 15, 23, 28, 31, 39, 47, 55, 60, 63, ... (25 + 6 + 1 = 32 bilangan terlarang di bawah 200, mendekati 200/6 &approx; 33,3). Latihan: tentukan semua bilangan terlarang S_3 antara 200 dan 250.</p>
  <h4>Batas Cakupan</h4><p>Digunakan ulang sebagai referensi cepat pada Bab 11 dan latihan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara intuitif mengapa tepat 5/6 bilangan bulat positif berada di S_3. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan 112 = 16 &middot; 7 saat mendaftar bilangan terlarang di bawah 200.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung densitas asimtotik 5/6 dengan deret geometri</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian sederhana bahwa tepat 1/6 bilangan bulat positif gagal S_3 dan 5/6 berhasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan angka 1/6 menggunakan deret geometri tak hingga dan sifat saling lepas himpunan 4^a(8b + 7).</p>
  <h4>Poin bahasan</h4><ul><li>Himpunan A_a = {4^a(8b + 7) : b &ge; 0} saling lepas berpasangan.</li><li>Kepadatan A_a adalah 1 / (8 &middot; 4^a).</li><li>Jumlah deret geometri: &Sigma;_{a=0}^{&infin;} 1/(8&middot;4^a) = (1/8)/(3/4) = 1/6.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Densitas(Z_{&ge;0} \ S_3) = 1/6, sehingga Densitas(S_3) = 1 - 1/6 = 5/6 &approx; 83,33%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi saling lepas: 4^{a1}(8b1 + 7) = 4^{a2}(8b2 + 7) memaksa a1 = a2 karena 8b + 7 selalu ganjil (valuasi 2-adik tepat 2a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 1 sampai 1000, taksiran bilangan terlarang = 1000/6 &approx; 166,7 (sangat dekat dengan hitungan eksak per lapisan a: 125 + 31 + 7 + 2 = 165 bilangan (untuk a = 3: 448 dan 960)). Latihan: hitung hitungan eksak bilangan terlarang S_3 di [1, 500].</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan kepadatan S_3; tidak memberi rumus banyak representasi r_3(n).</p>
  <h4>Keterkaitan</h4><p>Memberi kontras mencolok terhadap kepadatan 0 milik S_2 (Bab 4E) dan kepadatan 1 milik S_4 (Bab 7). Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan prinsip inklusi-eksklusi padahal himpunan A_a sudah saling lepas murni.</p>
  </details>
  <details>
  <summary><h3>E. Mencari selisih terkecil: mengapa setiap penghalang jadi jumlah 4 kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kegagalan S_3 langsung ke keberhasilan S_4 melalui pengurangan 1^2 = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara instan bahwa jika n gagal S_3, maka n - 1 wajib lulus S_3!</p>
  <h4>Poin bahasan</h4><ul><li>Jika n = 4^a(8b + 7), kurangkan 1^2 = 1.</li><li>Untuk a = 0: n - 1 = 8b + 6 &equiv; 6 (mod 8) &rArr; lulus S_3!</li><li>Untuk a &ge; 1: n - 1 &equiv; 3 (mod 4) &rArr; tidak habis dibagi 4 dan tidak 7 mod 8 &rArr; lulus S_3!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Korolari: n = 4^a(8b + 7) &rArr; n - 1 &isin; S_3 &rArr; n = (n - 1) + 1^2 &isin; S_4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan: fakta ini menunjukkan bahwa Teorema Tiga Kuadrat Legendre-Gauss secara otomatis langsung mengimplikasikan Teorema Empat Kuadrat Lagrange!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 7 = (7 - 1) + 1^2 = 6 + 1^2 = (2^2 + 1^2 + 1^2) + 1^2; 28 = (27) + 1^2 = (5^2 + 1^2 + 1^2) + 1^2. Latihan: nyatakan 15, 31, dan 60 sebagai jumlah 4 kuadrat dengan cara mengurangi 1^2 terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Bukti mandiri Lagrange yang tidak bergantung pada teorema tiga kuadrat (lebih elementer!) diberikan pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju Bab 7 (Jumlah empat kuadrat). Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira untuk a &ge; 1, nilai 4^a(8b + 7) - 1 masih mungkin berbentuk 4^c(8d + 7) (mustahil karena ia ganjil bersisa 3 mod 4!).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Jumlah empat kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan teorema empat kuadrat Lagrange (1770) secara lengkap melalui identitas empat kuadrat Euler (1748), reduksi ke bilangan prima ganjil, dan lema kotak-sarang merpati Euler x^2 + y^2 + 1 &equiv; 0 (mod p).</p>
  <details>
  <summary><h3>A. Pernyataan teorema empat kuadrat Lagrange (1770)</h3></summary>
  <p><strong>Catatan:</strong> Setiap bilangan bulat tak negatif n dapat ditulis sebagai jumlah empat kuadrat bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan teorema Lagrange secara akurat dan membedakan struktur pembuktiannya dari S_2 dan S_3.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan: untuk setiap n &isin; Z_{&ge;0}, terdapat x, y, z, w &isin; Z sehingga n = x^2 + y^2 + z^2 + w^2.</li><li>Tidak ada pengecualian residu modulo apa pun (densitas penuh = 1).</li><li>Cukup membuktikan teorema ini untuk semua bilangan prima ganjil p (karena 0, 1, 2 trivial dan identitas Euler menjamin ketertutupan perkalian).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_4 = Z_{&ge;0}. Catatan: 0 = 0^2+0^2+0^2+0^2, 1 = 1^2+0^2+0^2+0^2, 2 = 1^2+1^2+0^2+0^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pembuktian Lagrange: (1) identitas empat kuadrat Euler (Subbab 7B); (2) lema x^2 + y^2 + 1 &equiv; 0 (mod p) (Subbab 7C); (3) penurunan m dari m &lt; p ke m = 1 (Bab 8D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kecil: 7 = 2^2 + 1^2 + 1^2 + 1^2; 15 = 3^2 + 2^2 + 1^2 + 1^2; 23 = 3^2 + 3^2 + 2^2 + 1^2; 28 = 5^2 + 1^2 + 1^2 + 1^2. Latihan: nyatakan 31, 39, 47, 55, dan 60 masing-masing sebagai jumlah empat kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian versi kuaternion Hurwitz berada di luar cakupan buku elementer.</p>
  <h4>Keterkaitan</h4><p>Menjawab seluruh bilangan penghalang S_3 yang dibahas pada Bab 6. Sumber: Burton (2011) §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.4; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira teorema Lagrange menjamin empat kuadrat positif tegas untuk setiap n &ge; 4 (gagal misalnya untuk n = 1, 2, 3, 5, 6, 8, 9, 11, 14, 17, 29, 41).</p>
  </details>
  <details>
  <summary><h3>B. Identitas empat kuadrat Euler (1748)</h3></summary>
  <p><strong>Catatan:</strong> Rumus komposisi norm kuaternion yang membuat S_4 tertutup terhadap perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan identitas Euler untuk mengalikan dua bilangan jumlah empat kuadrat.</p>
  <h4>Poin bahasan</h4><ul><li>Identitas Euler: (a1^2+a2^2+a3^2+a4^2)(b1^2+b2^2+b3^2+b4^2) = c1^2+c2^2+c3^2+c4^2.</li><li>Rumus eksplisit keempat komponen c1, c2, c3, c4.</li><li>Tafsiran modern: sifat multiplikatif norma kuaternion Hamilton N(q1&middot;q2) = N(q1)N(q2).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>c1 = a1b1 - a2b2 - a3b3 - a4b4; c2 = a1b2 + a2b1 + a3b4 - a4b3; c3 = a1b3 - a2b4 + a3b1 + a4b2; c4 = a1b4 + a2b3 - a3b2 + a4b1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi identitas tanpa menjabarkan 16 suku secara manual, pastikan tiap baris b_i dan b_j saling ortogonal dan bernorma sama, atau uji secara numerik pada contoh konkret.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 = 1^2+1^2+1^2+0^2 dan 5 = 2^2+1^2+0^2+0^2. Substitusi: c1 = 2 - 1 = 1; c2 = 1 + 2 = 3; c3 = 2; c4 = -1. Cek: 1^2 + 3^2 + 2^2 + (-1)^2 = 1 + 9 + 4 + 1 = 15 = 3&middot;5! Latihan: gunakan identitas Euler untuk mengalikan 7 = 2^2+1^2+1^2+1^2 dengan 3 = 1^2+1^2+1^2+0^2 membentuk 21.</p>
  <h4>Batas Cakupan</h4><p>Aljabar non-komutatif kuaternion hanya disebutkan sebagai intuisi konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin perkalian bagi bukti reduksi ke prima ganjil dan bukti turun tak hingga di Bab 8D. Sumber: Burton (2011) §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.4; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda plus/minus pada suku silang c2, c3, atau c4 sehingga hasil penjumlahan meleset.</p>
  </details>
  <details>
  <summary><h3>C. Lema Euler: x^2 + y^2 + 1 &equiv; 0 (mod p) selalu punya solusi</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan prinsip rumah merpati untuk menemukan kelipatan awal m&middot;p = x^2 + y^2 + 1^2 + 0^2 dengan 1 &le; m &lt; p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan eksistensi (x, y) sehingga p | (x^2 + y^2 + 1) untuk setiap prima ganjil p.</p>
  <h4>Poin bahasan</h4><ul><li>Himpunan A = {x^2 mod p : 0 &le; x &le; (p-1)/2} memiliki (p + 1)/2 elemen berbeda.</li><li>Himpunan B = {(-1 - y^2) mod p : 0 &le; y &le; (p-1)/2} juga memiliki (p + 1)/2 elemen berbeda.</li><li>Karena |A| + |B| = p + 1 &gt; p, wajib A &cap; B &ne; &empty; &rArr; ada x, y dengan x^2 + y^2 + 1 = m&middot;p.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas m: karena 0 &le; x, y &le; (p - 1)/2, maka 0 &lt; x^2 + y^2 + 1 &le; 2((p-1)/2)^2 + 1 &lt; p^2, sehingga 1 &le; m &lt; p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kekongruenan berbeda di A: jika x1^2 &equiv; x2^2 (mod p) dengan 0 &le; x1, x2 &le; (p-1)/2, maka p | (x1 - x2)(x1 + x2). Karena x1 + x2 &le; p - 1 &lt; p, wajib x1 = x2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 7, (p-1)/2 = 3. A = {0, 1, 4, 2} mod 7; B = {-1, -2, -5, -10} &equiv; {6, 5, 2, 4} mod 7. Irisan memuat 2 (dari x=3, y=2) dan 4 (dari x=2, y=3). Cek: 2^2 + 3^2 + 1 = 14 = 2&middot;7 (m = 2 &lt; 7). Latihan: bangun himpunan A dan B untuk p = 11 dan p = 19.</p>
  <h4>Batas Cakupan</h4><p>Lema ini juga memberi awal bagi bukti jumlah dua kuadrat bila digabung dengan syarat p &equiv; 1 (mod 4).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah awal wajib sebelum penurunan m &rarr; 1 pada Bab 8D. Sumber: Burton (2011) §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.4; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi 0 &le; x, y &le; (p - 1)/2 sehingga m bisa sama atau lebih besar dari p.</p>
  </details>
  <details>
  <summary><h3>D. Representasi prima ganjil lewat empat kuadrat dan contoh</h3></summary>
  <p><strong>Catatan:</strong> Merangkai langkah m&middot;p &rarr; m'&middot;p &rarr; ... &rarr; p pada beberapa bilangan prima konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh proses penurunan Lagrange secara langsung pada prima p = 7, 11, dan 23.</p>
  <h4>Poin bahasan</h4><ul><li>Jika m genap: pasangkan keempat variabel menjadi dua pasang berparitas sama, lalu bagi 2.</li><li>Jika m ganjil (&gt; 1): geser setiap variabel ke residu terkecil (-m/2 &lt; b_i &lt; m/2) lalu gunakan identitas Euler.</li><li>Ulangi sampai m = 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap langkah penurunan, m' selalu memenuhi 1 &le; m' &lt; m, sehingga proses pasti berhenti di m = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kasus m ganjil, pastikan tidak semua b_i = 0 (kalau semua 0 maka m^2 | m&middot;p &rArr; m | p, mustahil karena 1 &lt; m &lt; p dan p prima!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 7, mulai dari 2&middot;7 = 3^2 + 2^2 + 1^2 + 0^2 (m = 2 genap). Pasangkan paritas sama: (3, 1) ganjil dan (2, 0) genap. Hitung: ((3+1)/2)^2 + ((3-1)/2)^2 + ((2+0)/2)^2 + ((2-0)/2)^2 = 2^2 + 1^2 + 1^2 + 1^2 = 7! Latihan: jalankan langkah serupa untuk p = 11 mulai dari 2&middot;11 = 4^2 + 2^2 + 1^2 + 1^2.</p>
  <h4>Batas Cakupan</h4><p>Bukti formal umum kasus m ganjil disajikan mendalam pada Bab 8D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori eksistensi Bab 7C dengan praktik penurunan Bab 8. Sumber: Burton (2011) §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.4; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Memasangkan bilangan genap dengan ganjil pada kasus m genap sehingga (x+y)/2 tidak bulat.</p>
  </details>
  <details>
  <summary><h3>E. Variasi empat kuadrat positif tegas</h3></summary>
  <p><strong>Catatan:</strong> Pengantar kapan suatu bilangan bulat positif dapat ditulis sebagai jumlah empat kuadrat tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui daftar pengecualian klasik dan bukti konstruktif untuk seluruh n &ge; 170.</p>
  <h4>Poin bahasan</h4><ul><li>Fakta klasik: setiap bilangan bulat positif n kecuali 1, 3, 5, 9, 11, 17, 29, 41, dan 2&middot;4^a, 6&middot;4^a, 14&middot;4^a dapat ditulis sebagai jumlah 4 kuadrat positif tegas.</li><li>Cara cepat untuk n besar: kurangkan 169 = 13^2 atau 1^2 + 2^2 + 3^2 + 4^2 sesuai residu.</li><li>Kontras 17: 17 = 16 + 1 = 9 + 4 + 4 (maksimal 3 kuadrat positif, tidak bisa 4 kuadrat positif!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar bilangan yang gagal empat kuadrat positif tegas adalah tepat {1, 3, 5, 9, 11, 17, 29, 41} &cup; {2&middot;4^a, 6&middot;4^a, 14&middot;4^a : a &ge; 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n kecil, uji dengan mengurangkan kuadrat positif 1^2, 2^2, 3^2, dan seterusnya secara berurutan hingga sisanya dapat ditulis sebagai jumlah tiga kuadrat positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 18 = 4^2 + 1^2 + 1^2 hanya memakai 3 kuadrat, sedangkan representasi 4 kuadrat positif tegasnya adalah 3^2 + 2^2 + 2^2 + 1^2 = 9 + 4 + 4 + 1 = 18. Cek 17: kuadrat &le; 14 adalah {1, 4, 9}, maksimum jumlah 4 buah selain 9+4+4=17(3) adalah 4+4+4+4=16 &lt; 17, atau 9+1+1+1=12, 9+4+1+1=15; gagal! Latihan: cari 4 kuadrat positif tegas untuk 20, 21, 22, dan 23.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap seluruh daftar pengecualian tidak diwajibkan pada buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan S_2, S_3, dan S_4 pada domain Z_{&ge;0} vs Z_{&gt;0}. Sumber: Burton (2011) §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.4; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teorema Lagrange otomatis menjamin 4 kuadrat positif untuk semua n &ge; 4.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Membuktikan lewat turun-tak-hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada teknik turun tak hingga Fermat untuk membuktikan teorema dua kuadrat (prima p &equiv; 1 mod 4) dan teorema empat kuadrat Lagrange secara runtut dan ketat.</p>
  <details>
  <summary><h3>A. Kerangka logika turun tak hingga Fermat</h3></summary>
  <p><strong>Catatan:</strong> Struktur baku bukti kontradiksi menggunakan prinsip urutan baik pada bilangan bulat positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan tiga komponen wajib pada setiap bukti turun tak hingga.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen 1: eksistensi satu solusi awal berindeks m &gt; 0 (biasanya dari kongruensi).</li><li>Komponen 2: pilih solusi dengan indeks minimal m_0 (berdasarkan prinsip urutan baik).</li><li>Komponen 3: konstruksi solusi baru berindeks 0 &lt; m_1 &lt; m_0, kontradiksi!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip urutan baik (Well-Ordering Principle): setiap subhimpunan tak kosong dari Z_{&gt;0} selalu memiliki elemen terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam konteks jumlah kuadrat, indeks m adalah pengali pada x^2 + y^2 (+ z^2 + w^2) = m&middot;p; target minimal adalah membuktikan m_0 = 1 (mengandaikan m_0 &gt; 1 memunculkan kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pola: pada S_2, kita tidak berhenti pada kontradiksi semu melainkan membuktikan kontradiksi terhadap asumsi m_0 &gt; 1 sehingga wajib m_0 = 1. Latihan: identifikasi ketiga komponen prinsip turun pada bukti irasionalitas &radic;2.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi turun tak hingga pada persamaan Fermat x^4 + y^4 = z^2 menjadi fokus Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru umum untuk Subbab 8B, 8C, dan 8D. Sumber: Burton (2011) §13.2 &amp; §13.3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan uji batas ketat m_1 &gt; 0 (bila m_1 = 0, turun tak hingga justru gagal membentuk kontradiksi!).</p>
  </details>
  <details>
  <summary><h3>B. Turun tak hingga Euler-Fermat untuk S_2 (kasus p &equiv; 1 mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Bukti klasik bahwa setiap kelipatan m&middot;p = x^2 + y^2 dengan 1 &lt; m &lt; p dapat diturunkan menjadi m'&middot;p = u^2 + v^2 dengan 1 &le; m' &lt; m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan langkah reduksi m &rarr; m' pada jumlah dua kuadrat tanpa melompati pembagian oleh m.</p>
  <h4>Poin bahasan</h4><ul><li>Ambil m terkecil &ge; 1 sehingga m&middot;p = x^2 + y^2 (m &lt; p didapat dari s^2 + 1 = m&middot;p dengan |s| &lt; p/2).</li><li>Pilih residu terkecil u &equiv; x (mod m) dan v &equiv; y (mod m) dengan |u|, |v| &le; m/2.</li><li>Kalikan (x^2 + y^2)(u^2 + v^2) = (xu + yv)^2 + (xv - yu)^2 dan bagi kedua ruas dengan m^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena u^2 + v^2 = m'&middot;m &le; 2(m/2)^2 = m^2/2, diperoleh m' &le; m/2 &lt; m. Dari identitas Brahmagupta, (xu+yv)/m dan (xv-yu)/m bulat dan kuadrat jumlahnya tepat m'&middot;p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kasus u = v = 0 disingkirkan: jika keduanya 0 maka m | x dan m | y, sehingga m^2 | m&middot;p &rArr; m | p, mustahil karena 1 &lt; m &lt; p dan p prima!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh konkret: p = 29. Ambil s = 12 (12^2 + 1 = 145 = 5&middot;29, m = 5). Residu terkecil mod 5: x=12&rarr;u=2, y=1&rarr;v=1. Cek u^2+v^2 = 5 = 1&middot;5 (m' = 1!). Hitung: (12&middot;2 + 1&middot;1)/5 = 25/5 = 5; (12&middot;1 - 1&middot;2)/5 = 10/5 = 2. Jadi 29 = 5^2 + 2^2! Latihan: lakukan penurunan Euler pada p = 37 mulai dari s = 6 (6^2 + 1 = 1&middot;37 langsung!). Coba p = 41 mulai dari s = 9 (9^2 + 1 = 82 = 2&middot;41, m = 2).</p>
  <h4>Batas Cakupan</h4><p>Bandingkan efisiensi: contoh di atas menunjukkan metode ini juga berfungsi sebagai algoritma nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alternatif kedua di samping bukti Thue Bab 3B. Sumber: Burton (2011) §13.2 &amp; §13.3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa xu + yv &equiv; x^2 + y^2 &equiv; 0 (mod m) sehingga pembagian oleh m tidak selalu tampak jelas.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan paritas pada m genap untuk empat kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa jika m genap dan m&middot;p = x1^2 + x2^2 + x3^2 + x4^2, maka (m/2)&middot;p juga merupakan jumlah empat kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan empat bilangan berdasarkan paritasnya untuk membelah m menjadi m/2.</p>
  <h4>Poin bahasan</h4><ul><li>Jika x1^2 + x2^2 + x3^2 + x4^2 genap, banyaknya bilangan ganjil adalah 0, 2, atau 4.</li><li>Dalam ketiga kasus, keempat bilangan selalu bisa disusun ulang menjadi dua pasang berparitas sama: (x1, x2) dan (x3, x4).</li><li>Identitas pembelah: ((x1+x2)/2)^2 + ((x1-x2)/2)^2 + ((x3+x4)/2)^2 + ((x3-x4)/2)^2 = (m/2)&middot;p.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aljabar pembelah: (u + v)^2/4 + (u - v)^2/4 = (2u^2 + 2v^2)/4 = (u^2 + v^2)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ulang x_i terlebih dahulu: semua ganjil di depan, semua genap di belakang. Maka pasangan (x1, x2) dan (x3, x4) otomatis memiliki paritas yang sama sehingga penjumlahan dan pengurangannya selalu genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2&middot;13 = 26 = 5^2 + 1^2 + 0^2 + 0^2. Pasangan paritas sama: (5, 1) dan (0, 0). Hasil: ((5+1)/2)^2 + ((5-1)/2)^2 + 0^2 + 0^2 = 3^2 + 2^2 = 13! Latihan: turunkan 4&middot;19 = 76 = 7^2 + 5^2 + 1^2 + 1^2 menjadi 19 sebagai jumlah empat kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan dua kali penurunan jika m kelipatan 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi separuh pertama bukti Lagrange penuh di Subbab 8D. Sumber: Burton (2011) §13.2 &amp; §13.3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Mencoba identitas pembelah ini pada jumlah tiga kuadrat (gagal karena satu variabel tersisa tanpa pasangan!).</p>
  </details>
  <details>
  <summary><h3>D. Penanganan m ganjil pada bukti Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Langkah inti dan tersulit dari bukti Lagrange: menurunkan m ganjil &gt; 1 ke m' &lt; m menggunakan residu terkecil dan identitas Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mengapa seluruh komponen c_i pada hasil perkalian Euler habis dibagi m.</p>
  <h4>Poin bahasan</h4><ul><li>Pilih y_i &equiv; x_i (mod m) dengan |y_i| &le; (m - 1)/2.</li><li>Jumlah kuadrat: &Sigma; y_i^2 = m'&middot;m dengan 0 &lt; m' &lt; m (bahkan m' &lt; m).</li><li>Terapkan identitas Euler pada (x1^2+...+x4^2)(y1^2+...+y4^2) = m&middot;m'&middot;m&middot;p = m^2&middot;(m'p).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Uji keterbagian modulo m pada c_1..c_4 menggunakan tanda Euler: c_1 = a_1b_1+a_2b_2+a_3b_3+a_4b_4, c_2 = a_1b_2-a_2b_1+a_3b_4-a_4b_3, c_3 = a_1b_3-a_2b_4-a_3b_1+a_4b_2, c_4 = a_1b_4+a_2b_3-a_3b_2-a_4b_1; ketika b_i &equiv; a_i (mod m), diperoleh c_1 &equiv; &Sigma; a_i^2 &equiv; 0 (mod m) dan c_2, c_3, c_4 &equiv; 0 (mod m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi setiap c_k dengan m sehingga (c1/m)^2 + (c2/m)^2 + (c3/m)^2 + (c4/m)^2 = m'&middot;p. Karena |y_i| &le; (m-1)/2, maka &Sigma; y_i^2 &le; 4((m-1)/2)^2 = (m-1)^2 &lt; m^2, sehingga m' &lt; m.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi m' &gt; 0: jika semua y_i = 0 maka m | x_i untuk semua i, sehingga m^2 | m&middot;p &rArr; m | p, kontradiksi karena 1 &lt; m &lt; p. Jadi 1 &le; m' &lt; m, dan proses turun tak hingga memaksa m_min = 1. Contoh terhitung: untuk 3&middot;7 = 21 = 4^2 + 2^2 + 1^2 + 0^2 (m = 3), pilih residu terkecil b = (1, -1, 1, 0) modulo 3 (1^2 + (-1)^2 + 1^2 + 0^2 = 3 = 1&middot;3, sehingga m' = 1). Rumus Euler menghasilkan c_1 = 3, c_2 = -6, c_3 = 3, c_4 = 3; dibagi m = 3 diperoleh (1, -2, 1, 1) dan 1^2 + (-2)^2 + 1^2 + 1^2 = 1 + 4 + 1 + 1 = 7. Latihan: uji langkah m = 3 ganjil pada 3&middot;17 = 51 = 5^2 + 5^2 + 1^2 + 0^2.</p>
  <h4>Batas Cakupan</h4><p>Bentuk tanda identitas Euler wajib dipilih konsisten dengan c1 = &Sigma; a_i b_i agar c1, c2, c3, c4 semuanya 0 (mod m).</p>
  <h4>Keterkaitan</h4><p>Menutup secara tuntas bukti Teorema Empat Kuadrat Lagrange dari Bab 7. Sumber: Burton (2011) §13.2 &amp; §13.3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai identitas Euler versi Bab 7B dengan b_i = +x_i tanpa mengganti tanda b2, b3, b4 menjadi -x2, -x3, -x4.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan efisiensi bukti turun tak hingga vs konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Sintesis pedagogis antara bukti Thue, bukti Cornacchia, bukti Zagier, dan bukti turun tak hingga Fermat-Lagrange.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih bukti yang paling cocok untuk tujuan mengajar, menulis naskah, atau implementasi kode.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk S_2: Thue paling singkat secara teoretis; Cornacchia paling cepat secara komputasi.</li><li>Untuk S_4: turun tak hingga Lagrange paling elementer dan langsung dapat diprogram.</li><li>Pengingat penting: semua bukti turun di atas menjamin terminasi karena m bilangan bulat positif yang turun tegas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan langkah: Thue O(1) eksistensi, Cornacchia O(log p) iterasi, Lagrange O(log p) penurunan setelah akar awal ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pengajaran S1, ajarkan bukti Thue dulu untuk S_2 karena lebih pendek, baru tunjukkan turun tak hingga untuk S_4 agar mahasiswa menguasai kedua teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rangkuman: untuk prima p = 97, Cornacchia langsung selesai dalam 1 langkah pembagian (97 mod 22 = 9 &rArr; 9^2 + 4^2). Latihan: bandingkan jumlah langkah manual menemukan 41 = a^2 + b^2 lewat Thue dan turun tak hingga Euler.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma probabilistik Rabin-Shallit untuk S_4.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pembuktian utama (Bab 1&ndash;8) sebelum masuk ke aplikasi faktorisasi di Bab 9. Sumber: Burton (2011) §13.2 &amp; §13.3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bukti turun tak hingga hanya berguna untuk membuktikan ketiadaan solusi (padahal sangat ampuh untuk bukti eksistensi!).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Jumlah kuadrat dan faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memanfaatkan representasi ganda jumlah dua kuadrat untuk memfaktorkan bilangan komposit (metode faktorisasi Euler) serta mengaitkannya dengan faktorisasi prima Gauss.</p>
  <details>
  <summary><h3>A. Kaitan jumlah representasi r_2(n) dengan jumlah faktor prima</h3></summary>
  <p><strong>Catatan:</strong> Mengapa bilangan dengan banyak faktor prima p &equiv; 1 (mod 4) memiliki banyak cara penulisan sebagai jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi banyaknya cara penulisan tak terurut bagi produk beberapa prima 1 mod 4 berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Satu prima p &equiv; 1 (mod 4): tepat 1 cara tak terurut.</li><li>Produk 2 prima berbeda p1&middot;p2: tepat 2 cara tak terurut.</li><li>Produk k prima berbeda p1&middot;...&middot;pk: tepat 2^{k-1} cara tak terurut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika n = p1 &middot; p2 &middot; ... &middot; pk (semua p_i &equiv; 1 mod 4 berbeda), maka r_2(n) = 4 &middot; 2^k, sehingga jumlah representasi tak terurut adalah 2^{k-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap penambahan satu faktor prima baru p &equiv; 1 (mod 4) menggandakan jumlah cara melalui dua pilihan tanda dalam identitas Brahmagupta-Fibonacci.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1105 = 5 &middot; 13 &middot; 17 (k = 3 prima 1 mod 4 berbeda) memiliki tepat 2^{3-1} = 4 cara tak terurut: 33^2 + 4^2 = 32^2 + 9^2 = 31^2 + 12^2 = 24^2 + 23^2! Latihan: berapa banyak representasi tak terurut dimiliki 325 = 5^2 &middot; 13 dan 425 = 5^2 &middot; 17?</p>
  <h4>Batas Cakupan</h4><p>Rumus umum untuk pangkat prima b_i &gt; 1 (melibatkan fungsi pembagi d_1(n) - d_3(n)) dibahas lengkap di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi mengapa dua representasi berbeda langsung membuka jalan faktorisasi. Sumber: Burton (2011) §13.2; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira n = 5^2 = 25 hanya punya 1 representasi (lupa 5^2 + 0^2 = 3^2 + 4^2 ada 2 cara!).</p>
  </details>
  <details>
  <summary><h3>B. Algoritma faktorisasi Euler dari dua representasi</h3></summary>
  <p><strong>Catatan:</strong> Rumus eksplisit mengekstrak faktor nontrivial n dari n = a^2 + b^2 = c^2 + d^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan bilangan komposit seperti 1000009 menggunakan metode klasik Euler.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat: a &gt; c &ge; 0, b &lt; d, dan kedua pasangan merupakan representasi berbeda dari n.</li><li>Kurangkan: (a - c)(a + c) = (d - b)(d + b).</li><li>Tarik faktor melalui g1 = FPB(a - c, d - b) dan g2 = FPB(a + c, d + b).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus Euler: letakkan k = FPB(a - c, d - b), l = FPB(a + c, d + b), s = (a - c)/k, t = (d - b)/k (sehingga FPB(s, t) = 1). Dari (a - c)(a + c) = (d - b)(d + b), diperoleh identitas eksak 4n = (k^2 + l^2)(s^2 + t^2) dengan k = FPB(a - c, d - b), l = FPB(a + c, d + b), s = (a - c)/k, dan t = (d - b)/k. Jika k dan l genap, maka n = ((k/2)^2 + (l/2)^2)(s^2 + t^2); jika k dan l ganjil (sehingga s dan t juga ganjil), maka n = ((k^2 + l^2)/2)((s^2 + t^2)/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur paling aman tanpa kesalahan faktor 2: hitung g = FPB(a - c, d - b), h = FPB(a + c, d + b), lalu hitung p_faktor = g^2 + h^2 (bila keduanya ganjil, bagi 2 atau 4). Lebih mudah lagi: tulis k = (a-c)/FPB(a-c, d-b), l = (d-b)/FPB(a-c, d-b), lalu faktor n = k^2 + l^2 pasti membagi n!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 65 = 8^2 + 1^2 = 7^2 + 4^2 (a=8, b=1, c=7, d=4). a - c = 1, d - b = 3. g = FPB(1, 3) = 1. Rasio (a-c)/g = 1, (d-b)/g = 3 &rArr; 1^2 + 3^2 = 10; bagi 2 menjadi 5! Dan FPB(65, 5) = 5, sehingga 65 = 5 &middot; 13! Pada 1000009 = 1000^2 + 3^2 = 972^2 + 235^2: a - c = 28, d - b = 232, g = 4, rasio 7 dan 58, 7^2 + 58^2 = 3413; cek 1000009 / 3413 = 293 (keduanya prima!). Latihan: faktorkan 221 = 14^2 + 5^2 = 11^2 + 10^2 dan 377 = 16^2 + 11^2 = 19^2 + 4^2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfungsi untuk bilangan yang dapat ditulis dalam dua cara sebagai jumlah dua kuadrat.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan kriteria komposit Euler yang diperkenalkan di Bab 2F. Sumber: Burton (2011) §13.2; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor 2 saat kedua rasio sama-sama ganjil sehingga hasil kuadrat bernilai 2 kali faktor prima.</p>
  </details>
  <details>
  <summary><h3>C. Faktorisasi selisih dua kuadrat Fermat sebagai pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan n = a^2 + b^2 = c^2 + d^2 (Euler) dengan n = x^2 - y^2 = (x - y)(x + y) (Fermat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode mana yang lebih cocok bergantung pada bentuk bilangan n.</p>
  <h4>Poin bahasan</h4><ul><li>Metode Fermat bekerja untuk semua bilangan ganjil komposit (termasuk q &equiv; 3 mod 4).</li><li>Metode Euler khusus n = a^2 + b^2 yang memiliki dua representasi.</li><li>Penggunaan praktis bersama pada soal kompetisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fermat: n = x^2 - y^2 &rArr; faktor (x - y) dan (x + y). Euler: n = a^2 + b^2 = c^2 + d^2 &rArr; faktor berasal dari k^2 + l^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fermat paling cepat bila faktor-faktor n berdekatan dengan &radic;n; Euler efektif bila n jelas dekat dengan dua kuadrat sempurna yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada 221 = 13 &middot; 17: Fermat menemukan 15^2 - 2^2 = 225 - 4 = 221 &rArr; (15 - 2)(15 + 2) = 13 &middot; 17. Euler dari 14^2+5^2 = 11^2+10^2 memberi a-c=3, d-b=5, 3^2+5^2=34, bagi 2 jadi 17 &rArr; 13 &middot; 17. Latihan: bandingkan langkah Fermat dan Euler untuk memfaktorkan 145 dan 481.</p>
  <h4>Batas Cakupan</h4><p>Metode Fermat penuh dibahas di cabang Faktorisasi (Buku 03/04).</p>
  <h4>Keterkaitan</h4><p>Memberi perspektif komparatif agar pembaca tidak salah mengira Euler berlaku untuk semua komposit. Sumber: Burton (2011) §13.2; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan Euler pada 35 = 5&middot;7 yang tidak punya representasi jumlah dua kuadrat sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan faktor prima dengan dekomposisi norma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara aljabar mengapa setiap faktor (k^2 + l^2) selalu muncul dalam bentuk jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa faktorisasi bilangan komposit S_2 bersifat seragam: setiap faktor ganjil primitif pasti berasal dari S_2.</p>
  <h4>Poin bahasan</h4><ul><li>Jika n = p1&middot;p2 dengan p1 = x1^2+y1^2, p2 = x2^2+y2^2.</li><li>Identitas Euler muncul karena a + bi = (x1 + iy1)(x2 + iy2) dan c + di = (x1 + iy1)(x2 - iy2).</li><li>Pratinjau langsung gelanggang Z[i] di Bab 17.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua representasi berbeda muncul dengan mengkonjugasikan salah satu faktor prima Gauss.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas ini untuk merancang soal faktorisasi: kalikan dua prima 1 mod 4 dalam Z[i] dengan dua pilihan tanda lalu ambil bagian real dan imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (2 + i)(3 + 2i) = 4 + 7i (4^2 + 7^2 = 65); (2 + i)(3 - 2i) = 8 - i (8^2 + 1^2 = 65). Keduanya berbagi faktor (2 + i) yang bernorma 5! Latihan: gunakan metode konjugasi untuk membentuk dua representasi dari 85 = 5 &middot; 17.</p>
  <h4>Batas Cakupan</h4><p>Teori pembagian dan faktorisasi unik dalam Z[i] dibahas tuntas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi menuju Bab 17 (Jumlah kuadrat dan bilangan Gauss). Sumber: Burton (2011) §13.2; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengkonjugasikan kedua faktor sekaligus memberi representasi baru (justru hanya membalik tanda y).</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi pada identifikasi bilangan prima kecil-sedang</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan praktis ketunggalan S_2 untuk membuktikan sebuah bilangan p &equiv; 1 (mod 4) benar-benar prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji keprimaan dengan memeriksa semua pasangan a^2 + b^2 = n.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat perlu: jika n &equiv; 1 (mod 4) prima, maka n tepat punya 1 representasi primitif.</li><li>Peringatan: tepat 1 representasi S_2 saja belum cukup untuk menjamin n prima, karena misalnya p&middot;q^2 (dengan p &equiv; 1 (mod 4) dan q &equiv; 3 (mod 4)) juga memiliki tepat 1 representasi tak primitif, sedangkan p^2 memiliki representasi tak primitif (0, p) selain representasi primitifnya.</li><li>Peringatan: tepat satu representasi primitif pun belum cukup menjamin n prima, karena misalnya p^3 (dengan p &equiv; 1 (mod 4)) juga memiliki representasi primitif selain representasi tak primitifnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria aman: uji eksistensi dua representasi berbeda segera menggugurkan keprimaan (uji komposit). Untuk prima, harus dibuktikan tepat satu representasi dan bebas faktor kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dengan mendaftar seluruh a dari 1 sampai floor(&radic;(n/2)) dan cek apakah n - a^2 merupakan kuadrat sempurna. Bila ditemukan &ge; 2 solusi, n pasti komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 85 = 9^2 + 2^2 = 7^2 + 6^2 (2 solusi &rArr; pasti komposit). 89: cek a = 1..6; hanya a = 5 memberi 89 - 25 = 64 = 8^2 (1 solusi primitif; 89 prima). Latihan: gunakan uji ini pada 137 dan 185.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti uji prima modern (Miller-Rabin/AKS) untuk angka kriptografi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi praktis antara sifat jumlah kuadrat dan pengujian bilangan prima. Sumber: Burton (2011) §13.2; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 45 = 6^2 + 3^2 adalah prima karena hanya punya 1 representasi (padahal FPB(6,3)=3 &gt; 1!).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Tafsiran pada bentuk kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat jumlah dua kuadrat ke dalam keluarga besar bentuk kuadrat biner a x^2 + b xy + c y^2, membahas diskriminan, substitusi unimodular, dan sekilas bentuk x^2 + 2y^2 serta x^2 + 3y^2.</p>
  <details>
  <summary><h3>A. Jumlah dua kuadrat sebagai bentuk kuadrat biner khusus</h3></summary>
  <p><strong>Catatan:</strong> Memahami f(x, y) = x^2 + y^2 sebagai bentuk definit positif berdiskriminan D = -4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diskriminan bentuk kuadrat biner dan mengaitkan representasi kuadrat dengan teori bentuk Gauss.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk umum biner: f(x, y) = a x^2 + b xy + c y^2 dengan diskriminan D = b^2 - 4ac.</li><li>Untuk f(x, y) = x^2 + y^2: a = 1, b = 0, c = 1 sehingga D = -4.</li><li>Makna bilangan kelas h(-4) = 1: hanya ada satu kelas bentuk tereduksi berdiskriminan -4.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diskriminan D = b^2 - 4ac. Bentuk dikatakan definit positif bila D &lt; 0 dan a &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan D = -8 (x^2 + 2y^2) dan D = -12 / -3 (x^2 + 3y^2 dan x^2 + xy + y^2) yang juga memiliki jumlah kelas 1 sehingga kriteria primanya sangat sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: D untuk x^2 + y^2 adalah 0 - 4(1)(1) = -4. Semua bilangan yang diwakili bentuk ini hanya bergantung pada prima mod 4. Latihan: hitung diskriminan untuk x^2 + 2y^2, x^2 + 3y^2, dan x^2 + 5y^2.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh reduksi Gauss dan bilangan kelas h(D) berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks struktural mengapa kriteria S_2 begitu bersih dibanding bentuk seperti x^2 + 5y^2. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tanda diskriminan D = b^2 - 4ac dengan bentuk negatif -D.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan x^2 + y^2 dengan x^2 + 2y^2 dan x^2 + 3y^2</h3></summary>
  <p><strong>Catatan:</strong> Tiga teorema klasik Fermat tentang bilangan prima yang diwakili oleh x^2 + ny^2 untuk n = 1, 2, 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat modulo untuk ketiga bentuk klasik Fermat dan menguji prima kecil.</p>
  <h4>Poin bahasan</h4><ul><li>p = x^2 + y^2 &hArr; p = 2 atau p &equiv; 1 (mod 4).</li><li>p = x^2 + 2y^2 &hArr; p = 2 atau p &equiv; 1, 3 (mod 8).</li><li>p = x^2 + 3y^2 &hArr; p = 3 atau p &equiv; 1 (mod 3).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kaitan langsung dengan residu kuadratik: (-1/p) = 1 &hArr; p &equiv; 1 (mod 4); (-2/p) = 1 &hArr; p &equiv; 1, 3 (mod 8); (-3/p) = 1 &hArr; p &equiv; 1 (mod 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hukum tambahan simbol Legendre dari rumpun 04 untuk langsung memprediksi bentuk mana yang dapat mewakili suatu prima p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh untuk p = 11: mod 4 = 3 (gagal x^2+y^2); mod 8 = 3 (lulus x^2+2y^2: 11 = 3^2 + 2&middot;1^2!); mod 3 = 2 (gagal x^2+3y^2). Untuk p = 19: mod 3 = 1 (lulus x^2+3y^2: 19 = 4^2 + 3&middot;1^2!). Latihan: uji prima 17, 23, 29, 31, dan 43 terhadap ketiga bentuk Fermat.</p>
  <h4>Batas Cakupan</h4><p>Pengantar perbandingan; pembuktian penuh x^2 + 2y^2 dan x^2 + 3y^2 hanya dirujuk ke literatur (Grosswald, 1985; Ireland &amp; Rosen, 1990).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan indah antara residu kuadratik (rumpun 04) dan bentuk kuadrat. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat (-5/p) = 1 juga cukup untuk p = x^2 + 5y^2 (salah karena h(-20) = 2; contoh p = 3 atau p = 7!).</p>
  </details>
  <details>
  <summary><h3>C. Transformasi unimodular dan pelestarian keterwakilan</h3></summary>
  <p><strong>Catatan:</strong> Perubahan variabel linear berdeterminan &plusmn;1 yang mengubah tampilan rumus tanpa mengubah himpunan bilangan yang diwakili.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan transformasi unimodular sederhana pada x^2 + y^2 untuk memeriksa kesetaraan bentuk.</p>
  <h4>Poin bahasan</h4><ul><li>Matriks unimodular M &isin; GL_2(Z) memiliki det(M) = &plusmn;1.</li><li>Contoh rotasi/refleksi kisi: (x, y) &rarr; (-y, x) atau (x, -y) menjaga x^2 + y^2.</li><li>Contoh transformasi miring: (x, y) &rarr; (x + y, y) mengubah x^2 + y^2 menjadi x^2 + 2xy + 2y^2 yang tetap mewakili himpunan S_2 yang persis sama!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika det(M) = &plusmn;1, maka M memetakan Z^2 secara bijektif ke Z^2, sehingga f(M(x, y)) memiliki himpunan nilai dan diskriminan yang sama dengan f(x, y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah bentuk ax^2 + bxy + cy^2 ekuivalen dengan x^2 + y^2, periksa determinannya (wajib D = -4) dan lihat apakah ia dapat diselesaikan menjadi kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x^2 + 2xy + 2y^2 = (x + y)^2 + y^2. Diskriminan: 2^2 - 4(1)(2) = -4. Maka 13 = (x+y)^2 + y^2 punya solusi x + y = 3, y = 2 &rArr; (x, y) = (1, 2). Cek: 1 + 4 + 8 = 13! Latihan: ubah 5x^2 + 6xy + 2y^2 menjadi jumlah dua kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Algoritma reduksi bentuk umum Lagrange-Gauss berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperjelas mengapa beberapa soal olimpiade menyamarkan jumlah dua kuadrat sebagai bentuk x^2 + 2xy + 2y^2. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai transformasi dengan det(M) = 2 yang justru menghilangkan sebagian solusi bulat.</p>
  </details>
  <details>
  <summary><h3>D. Melengkapi kuadrat pada bentuk kuadrat biner dan ternari</h3></summary>
  <p><strong>Catatan:</strong> Teknik aljabar sederhana untuk mengenali apakah ekspresi kuadrat multivariabel sebenarnya adalah jumlah dua atau tiga kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang bentuk seperti x^2 + xy + y^2 atau 2x^2 + 2xy + 2y^2 ke jumlah kuadrat.</p>
  <h4>Poin bahasan</h4><ul><li>2(x^2 + y^2) = (x + y)^2 + (x - y)^2.</li><li>2(x^2 + xy + y^2) = (x + y)^2 + x^2 + y^2.</li><li>Kapan pengali 4 menghilangkan pecahan saat melengkapi kuadrat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>4a(ax^2 + bxy + cy^2) = (2ax + by)^2 + (-D)y^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan ekspresi dengan 2 atau 4 terlebih dahulu agar seluruh koefisien suku silang genap, lalu kelompokkan menjadi kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 + y^2 + z^2 - xy - yz - zx &ge; 0. Kalikan 2: (x - y)^2 + (y - z)^2 + (z - x)^2 &ge; 0! Latihan: nyatakan 2(x^2 + 3xy + 3y^2) sebagai jumlah dua kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai teknik aljabar pendukung identifikasi keterwakilan.</p>
  <h4>Keterkaitan</h4><p>Berguna bagi soal cerita luas dan ketaksamaan pada Bab 15. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kembali dengan pengali 2 atau 4 setelah menemukan solusi bilangan asli.</p>
  </details>
  <details>
  <summary><h3>E. Tafsiran geometris bola dan lingkaran kisi</h3></summary>
  <p><strong>Catatan:</strong> Visualisasi r_2(n) sebagai banyaknya titik kisi pada lingkaran x^2 + y^2 = n dan r_3(n) pada bola x^2 + y^2 + z^2 = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan jumlah kuadrat dengan jarak Euklides titik kisi dari titik asal (0, 0) atau (0, 0, 0).</p>
  <h4>Poin bahasan</h4><ul><li>Lingkaran berjari-jari &radic;n di bidang Kartesius Z^2.</li><li>Bola berjari-jari &radic;n di ruang Z^3 dan bola dimensi 4 di Z^4.</li><li>Mengapa rata-rata r_2(n) untuk n &le; X mendekati &pi; (masalah lingkaran Gauss!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah total titik kisi dalam cakram x^2 + y^2 &le; X adalah &Sigma;_{n=0}^{X} r_2(n) = &pi;X + O(&radic;X).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan interpretasi luas lingkaran &pi;R^2 dengan R = &radic;X untuk memprediksi rata-rata r_2(n) di sekitar angka &pi; &approx; 3,14159.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 0..10, r_2(n) bernilai 1,4,4,0,4,8,0,0,4,4,8 (jumlah = 37 titik kisi; dibanding &pi;&middot;10 &approx; 31,4, sangat dekat!). Latihan: daftar semua titik kisi pada lingkaran x^2 + y^2 = 50.</p>
  <h4>Batas Cakupan</h4><p>Masalah lingkaran Gauss (batas eksak suku galat O(X^&theta;)) tetap menjadi masalah terbuka modern.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi geometris untuk Bab 15 dan penaksiran banyak wakil Bab 16. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung r_2(n) dengan menyamakan jari-jari lingkaran &radic;n sebagai jumlah titik kisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel keterwakilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan templat tabel referensi dan audit keterwakilan bilangan bulat 1 sampai 50 (serta prosedur perluasan ke 100) untuk S_2, S_3, S_4, dan r_2(n).</p>
  <details>
  <summary><h3>A. Tabel referensi n = 1 sampai 25</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan lengkap status S_2, S_3, S_4, bentuk eksplisit, dan nilai r_2(n) untuk dua puluh lima bilangan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki tabel cek instan tanpa salah hitung untuk seluruh bilangan dasar 1&ndash;25.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom: n, faktorisasi, S_2 (ya/tidak + contoh), S_3 (ya/tidak + contoh), S_4 (contoh jika gagal S_3), r_2(n).</li><li>Penanda khusus bilangan prima 1 mod 4: 5, 13, 17.</li><li>Penanda khusus penghalang S_3: 7, 15, 23.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada rentang [1, 25]: r_2(n) = 0 tepat saat n &isin; {3, 6, 7, 11, 12, 14, 15, 19, 21, 22, 23, 24}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi tiap baris dengan rumus: untuk n gagal S_2, r_2(n) = 0; untuk n gagal S_3, n mod 8 = 7 (atau 4^a(8b+7)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris pilihan: 13 (13; 2^2+3^2; r_2=8), 15 (3&middot;5; gagal S_2; gagal S_3; 3^2+2^2+1^2+1^2; r_2=0), 21 (3&middot;7; gagal S_2; 4^2+2^2+1^2; r_2=0), 25 (5^2; 5^2+0^2 &amp; 4^2+3^2; r_2=12). Latihan: lengkapi baris 26 sampai 35 memakai aturan faktorisasi.</p>
  <h4>Batas Cakupan</h4><p>Tabel dicetak untuk verifikasi cepat manual saat mengerjakan Bab 13&ndash;15.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan audit bagi seluruh latihan keterwakilan buku ini. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis r_2(25) = 8 karena melupakan pasangan (0, 5) dan permutasinya.</p>
  </details>
  <details>
  <summary><h3>B. Tabel referensi n = 26 sampai 50</h3></summary>
  <p><strong>Catatan:</strong> Melanjutkan pemetaan hingga n = 50 yang memuat bilangan dua representasi pertama seperti 50 = 7^2+1^2 = 5^2+5^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola munculnya faktor 4^a(8b + 7) pertama (n = 28) dan bilangan komposit bersisa 1 mod 4 (n = 33).</p>
  <h4>Poin bahasan</h4><ul><li>Sorotan n = 28 = 4&middot;7 (penghalang S_3 pertama dengan a = 1).</li><li>Sorotan n = 33 = 3&middot;11 (lolos mod 4 tapi gagal S_2).</li><li>Sorotan n = 50 = 2&middot;5^2 (memiliki representasi primitif dan tak primitif sekaligus).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Di rentang [26, 50], bilangan terlarang S_3 adalah {28, 31, 39, 47}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konstruksi S_2 dari Bab 2C untuk mengisi kolom S_2 (misal 34 = 2&middot;17, 45 = 3^2&middot;5, 50 = 2&middot;5^2) dan S_3 dengan mengurangkan 1^2 atau 2^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: 28 (4&middot;7; gagal S_2; gagal S_3; 5^2+1^2+1^2+1^2), 29 (prima; 5^2+2^2; r_2=8), 37 (prima; 6^2+1^2; r_2=8), 41 (prima; 5^2+4^2; r_2=8), 45 (3^2&middot;5; 6^2+3^2; r_2=8), 50 (2&middot;5^2; 7^2+1^2 &amp; 5^2+5^2; r_2=12). Latihan: hitung jumlah bilangan S_2 di dalam [1, 50].</p>
  <h4>Batas Cakupan</h4><p>Menjaga keterbacaan tabel manual tanpa harus menghafal seluruh angka di atas 50.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi utama studi kasus Bab 18. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira 49 = 7^2 gagal S_2 (sebenarnya 49 = 7^2 + 0^2 dengan eksponen genap v_7 = 2, jadi r_2(49) = 4!).</p>
  </details>
  <details>
  <summary><h3>C. Alur keputusan diagnostik 1 bilangan sembarang</h3></summary>
  <p><strong>Catatan:</strong> Bagan alir tekstual berurutan untuk mengklasifikasikan sembarang n &ge; 1 ke S_2, S_3, atau S_4 saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan bilangan hingga jutaan secara disiplin dalam maksimal 4 langkah.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: cek bentuk 4^a(8b + 7) &rarr; jika ya, pasti hanya S_4.</li><li>Langkah 2: faktorkan n &rarr; cek semua eksponen prima q &equiv; 3 (mod 4).</li><li>Langkah 3: jika semua genap &rarr; S_2 (dan otomatis S_3, S_4); jika ada ganjil &rarr; tepat S_3 (dan S_4).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Partisi disjoint Z_{&ge;0}: (i) S_2; (ii) S_3 \ S_2; (iii) S_4 \ S_3 = {4^a(8b + 7)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan selalu cek 4^a(8b + 7) lebih dulu karena tidak membutuhkan faktorisasi prima sama sekali!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 1000. Bukan 4^a(8b+7) (1000/4=250, 250 mod 8=2). Faktorisasi 2^3&middot;5^3 (tanpa faktor 3 mod 4) &rArr; masuk kelas S_2 (misal 30^2 + 10^2 = 1000). Latihan: klasifikasikan 120, 125, 132, 140, dan 156 dengan alur 3 langkah ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup cara mencari seluruh pasangan jika diminta daftar lengkap.</p>
  <h4>Keterkaitan</h4><p>Merangkum secara operasional Bab 2, Bab 4, Bab 5, Bab 6, dan Bab 7. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mencari apakah n masuk S_2 dengan mencoba kuadrat satu per satu padahal n jelas habis dibagi 8b + 7.</p>
  </details>
  <details>
  <summary><h3>D. Daftar 15 prima Pythagorean pertama (p &equiv; 1 mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Katalog prima 1 mod 4 pertama beserta dekomposisi tunggal a^2 + b^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki bank blok pembangun prima untuk menyusun contoh komposit cepat.</p>
  <h4>Poin bahasan</h4><ul><li>5(1,2), 13(2,3), 17(1,4), 29(2,5), 37(1,6), 41(4,5).</li><li>53(2,7), 61(5,6), 73(3,8), 89(5,8), 97(4,9).</li><li>101(1,10), 109(3,10), 113(7,8), 137(4,11).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap pasangan (a, b) pada daftar di atas berlaku a^2 + b^2 = p dan r_2(p) = 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan pola: salah satu dari a, b selalu genap dan satunya ganjil karena p &equiv; 1 (mod 4) = 0 + 1 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penggunaan: untuk membentuk 13&middot;17 = 221, langsung ambil (2,3) dan (1,4) lalu terapkan Brahmagupta: (2-12)^2+(8+3)^2 = 10^2+11^2 = 221 dan (2+12)^2+(8-3)^2 = 14^2+5^2 = 221. Latihan: gunakan tabel prima ini untuk menyatakan 113 &middot; 5 = 565 dalam dua cara.</p>
  <h4>Batas Cakupan</h4><p>Daftar berhenti pada 137; untuk prima lebih besar gunakan algoritma Cornacchia (Bab 3D).</p>
  <h4>Keterkaitan</h4><p>Mempercepat seluruh pengerjaan latihan Bab 13 dan Bab 18. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis pasangan untuk 61 atau 73 karena lupa memeriksa jumlah kuadratnya kembali.</p>
  </details>
  <details>
  <summary><h3>E. Pseudokode singkat pembangkit tabel keterwakilan</h3></summary>
  <p><strong>Catatan:</strong> Kerangka skrip Python untuk membangun dan memverifikasi tabel S_2, S_3, S_4, dan r_2(n) secara eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis program cek cepat untuk rentang 1 sampai N.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi is_s2(n) via faktorisasi coba (trial division) cek eksponen q % 4 == 3.</li><li>Fungsi is_s3(n) via loop while n % 4 == 0: n //= 4; return n % 8 != 7.</li><li>Fungsi count_r2(n) via iterasi x dari 0 hingga isqrt(n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan math.isqrt(n) (bilangan bulat eksak) untuk menghindari galat float pada batas atas iterasi x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk r_2(n), hitung jumlah pasangan tak negatif dengan bobot 1 (0,0), 4 (x=0 atau x=y), 8 (0 &lt; x &lt; y), atau loop x dari -isqrt(n) hingga isqrt(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi Python pada rentang n = 1..100 menghasilkan tepat 43 bilangan di S_2, 42 bilangan di S_3\S_2, dan 15 bilangan gagal S_3 yaitu: 7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92, 95 (tepat 15 bilangan). Latihan: rancang fungsi Python untuk menampilkan seluruh representasi S_4 dari 4^a(8b+7) pertama.</p>
  <h4>Batas Cakupan</h4><p>Skrip bersifat edukatif untuk verifikasi; bukan pustaka faktorisasi kriptografi.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi mandiri seluruh soal di Bab 13, 14, 16, dan 18. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis n // 4 sekali saja pada fungsi is_s3(n) alih-alih loop while n % 4 == 0.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum jumlah kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan konseptual dan aritmetika yang paling sering muncul saat mempelajari jumlah dua, tiga, dan empat kuadrat beserta contoh tandingan langsungnya.</p>
  <details>
  <summary><h3>A. Mengira n &equiv; 1 (mod 4) otomatis menjamin S_2</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan paling populer dalam seluruh teori jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung membantah klaim tersebut dengan minimal tiga contoh tandingan komposit.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh tandingan terkecil: 21 = 3&middot;7, 33 = 3&middot;11, 57 = 3&middot;19.</li><li>Akar masalah: dua faktor prima 3 mod 4 memiliki hasil kali 1 mod 4.</li><li>Syarat benar: setiap faktor prima q &equiv; 3 (mod 4) harus ber-eksponen genap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan salah: n &equiv; 1 (mod 4) &rArr; n &isin; S_2. Pernyataan benar: p prima dan p &equiv; 1 (mod 4) &rArr; p &isin; S_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali melihat klaim tanpa kata 'prima', uji segera dengan perkalian dua prima 3 mod 4 terkecil (3 &middot; 7 = 21).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh koreksi: 77 &equiv; 1 (mod 4) tetapi 77 = 7&middot;11 memiliki eksponen ganjil untuk 7 dan 11, jadi 77 &notin; S_2. Latihan: berikan dua contoh tandingan di atas 100 yang bersisa 1 mod 4 namun gagal S_2.</p>
  <h4>Batas Cakupan</h4><p>Berulang secara sengaja di sini sebagai pengingat ringkas dari Bab 4C.</p>
  <h4>Keterkaitan</h4><p>Melindungi akurasi jawaban saat mengerjakan ujian dan Bab 13. Sumber: Burton (2011) §13.2 &amp; §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.2&ndash;§6.4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu bilangan komposit besar bersisa 1 mod 4 pasti bisa ditulis sebagai x^2 + y^2 tanpa memfaktorkannya.</p>
  </details>
  <details>
  <summary><h3>B. Menolak faktor prima q &equiv; 3 (mod 4) ber-eksponen genap</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan kebalikan: terlalu ketat sehingga membuang 9, 18, 45, 49, atau 90 dari S_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengingat peran skala kuadrat q^{2k} dalam S_2.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh sah: 9 = 3^2 + 0^2; 18 = 3^2 + 3^2; 45 = 6^2 + 3^2; 49 = 7^2 + 0^2.</li><li>Faktor q^{2k} selalu bisa ditarik keluar sebagai pengali q^k di depan x dan y.</li><li>Hanya eksponen GANJIL dari q &equiv; 3 (mod 4) yang menghalangi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika n = m^2 &middot; k dengan k &isin; S_2, maka n &isin; S_2 tanpa memandang faktor prima apa pun yang ada di dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat membaca faktorisasi, lingkari hanya prima q &equiv; 3 (mod 4) yang eksponennya ganjil (1, 3, 5, ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 441 = 3^2 &middot; 7^2, keduanya bersisa 3 mod 4 tetapi keduanya ber-eksponen 2 (genap), sehingga 441 = 21^2 + 0^2 &isin; S_2! Latihan: tentukan apakah 245, 294, dan 450 berada di S_2.</p>
  <h4>Batas Cakupan</h4><p>Untuk representasi primitif, barulah faktor q &equiv; 3 (mod 4) dilarang total (Bab 2D).</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan syarat S_2 biasa (Bab 2B) dan S_2 primitif (Bab 2D). Sumber: Burton (2011) §13.2 &amp; §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.2&ndash;§6.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 9 = 3^2 tidak punya solusi karena tidak boleh memakai 0^2.</p>
  </details>
  <details>
  <summary><h3>C. Melupakan pengali 4^a pada penghalang tiga kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Hanya memeriksa n mod 8 = 7 sehingga salah menerima 28, 60, 92, 112, atau 124 sebagai anggota S_3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu disiplin melakukan pembagian berulang oleh 4 sebelum mengecek mod 8.</p>
  <h4>Poin bahasan</h4><ul><li>28 mod 8 = 4 (terlihat aman!), padahal 28 = 4&middot;7 gagal S_3.</li><li>112 mod 8 = 0 (terlihat aman!), padahal 112 = 16&middot;7 gagal S_3.</li><li>Penggunaan loop bagi-4 sampai hasil bagi tidak lagi habis dibagi 4.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat penghalang lengkap: n = 4^a(8b + 7), bukan sekadar n &equiv; 7 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Biasakan selalu melakukan langkah 'keluarkan semua pangkat 4' terlebih dahulu sebelum menghitung residu modulo 8.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji 240. 240/4 = 60; 60/4 = 15; 15 mod 8 = 7. Jadi 240 = 4^2(8&middot;1 + 7) &notin; S_3! Latihan: temukan mana di antara 48, 56, 60, 72, dan 92 yang gagal S_3.</p>
  <h4>Batas Cakupan</h4><p>Ingat: hanya faktor 4^a, bukan faktor 2^1! Contoh 14 = 2&middot;7 = 3^2 + 2^2 + 1^2 justru LULUS S_3.</p>
  <h4>Keterkaitan</h4><p>Menghindari jebakan nomor satu pada soal S_3 Bab 14. Sumber: Burton (2011) §13.2 &amp; §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.2&ndash;§6.4.</p>
  <h4>Kesalahan umum</h4><p>Membagi habis oleh 2 (bukan 4) lalu menolak 14 = 2&middot;7 padahal 14 = 9 + 4 + 1 sah!</p>
  </details>
  <details>
  <summary><h3>D. Salah menghitung jumlah representasi r_2(n) (urutan, tanda, nol)</h3></summary>
  <p><strong>Catatan:</strong> Mencampuradukkan banyaknya pasangan tak negatif tak terurut dengan r_2(n) penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi bobot 1, 4, atau 8 dengan tepat untuk setiap jenis pasangan (x, y).</p>
  <h4>Poin bahasan</h4><ul><li>(0, 0) &rarr; bobot 1.</li><li>(a, 0) atau (a, a) dengan a &gt; 0 &rarr; bobot 4.</li><li>(a, b) dengan 0 &lt; a &lt; b &rarr; bobot 8.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi: untuk prima p &equiv; 1 (mod 4), r_2(p) = 8; untuk p = 2, r_2(2) = 4; untuk kuadrat p^2 (p &equiv; 3 mod 4), r_2(p^2) = 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan selalu jumlah manual dengan rumus Jacobi Bab 16A: r_2(n) = 4(d_1(n) - d_3(n)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 50 = 1^2 + 7^2 (bobot 8) dan 5^2 + 5^2 (bobot 4), total r_2(50) = 12. Cek Jacobi: pembagi ganjil 50 adalah {1, 5, 25} (semuanya 1 mod 4), jadi d_1 = 3, d_3 = 0 &rArr; r_2(50) = 4(3 - 0) = 12! Latihan: cek manual dan dengan Jacobi nilai r_2(45) dan r_2(65).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk r_2(n); rumus r_4(n) memakai bobot lain.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan cek silang menuju Bab 16. Sumber: Burton (2011) §13.2 &amp; §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.2&ndash;§6.4.</p>
  <h4>Kesalahan umum</h4><p>Memberi bobot 8 pada pasangan kembar (5, 5) sehingga memperoleh r_2(50) = 16 (salah!).</p>
  </details>
  <details>
  <summary><h3>E. Mencampuradukkan domain tak negatif dan positif tegas</h3></summary>
  <p><strong>Catatan:</strong> Lupa memeriksa apakah angka 0 diperbolehkan sesuai redaksi soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat 'bulat', 'cacah/tak negatif', atau 'asli/positif' sebelum menjawab.</p>
  <h4>Poin bahasan</h4><ul><li>S_2 klasik membolehkan 0: 9 = 3^2 + 0^2.</li><li>S_3 klasik membolehkan 0: 5 = 2^2 + 1^2 + 0^2.</li><li>S_4 klasik membolehkan 0: 7 = 2^2 + 1^2 + 1^2 + 1^2 (kebetulan positif), 1 = 1+0+0+0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Saat soal menulis 'jumlah dua kuadrat bilangan bulat positif', pasangan (a, 0) wajib dibuang!</p>
  <h4>Rumus &amp; prosedur</h4><p>Garis bawahi kata 'positif' vs 'tak negatif' pada soal cerita sebelum memulai perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dapatkah 25 ditulis sebagai jumlah 2 kuadrat bilangan bulat positif? Ya, 3^2 + 4^2 = 25. Dapatkah 9 ditulis sebagai jumlah 2 kuadrat bilangan bulat positif? Tidak! (hanya 3^2 + 0^2). Latihan: uji 4, 5, 9, 10, dan 25 terhadap syarat positif tegas untuk S_2 dan S_3.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok teori &amp; audit (Bab 1&ndash;12) sebelum masuk ke bank latihan dan studi kasus (Bab 13&ndash;18).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah jawaban pada soal pilihan ganda maupun pembuktian. Sumber: Burton (2011) §13.2 &amp; §13.3; Niven, Zuckerman &amp; Montgomery (1991) §6.2&ndash;§6.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 0 adalah bilangan bulat positif ketika menjawab soal S_2 atau S_3 positif tegas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan dua kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank latihan bertingkat untuk jumlah dua kuadrat: uji eksistensi cepat, konstruksi komposit via identitas Brahmagupta, prima besar dengan Cornacchia, penghitungan r_2(n), serta faktorisasi Euler.</p>
  <details>
  <summary><h3>A. Latihan klasifikasi S_2 dan eksponen prima 3 mod 4</h3></summary>
  <p><strong>Catatan:</strong> Soal cepat memilah bilangan masuk S_2 atau gagal S_2 dari faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan keanggotaan S_2 dengan alasan eksponen prima q &equiv; 3 (mod 4) secara presisi.</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan prima 1 mod 4 vs 3 mod 4.</li><li>Bilangan komposit bersisa 1 mod 4 (seperti 21, 57, 77, 133).</li><li>Bilangan dengan faktor kuadrat 3 mod 4 (seperti 18, 45, 98, 147).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format jawaban: tuliskan faktorisasi prima lengkap, daftar semua v_q(n) untuk q &equiv; 3 (mod 4), lalu simpulkan ya/tidak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring dulu modulo 4 bila n &equiv; 3 (mod 4) agar langsung selesai tanpa faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: (1) 133 = 7 &middot; 19 (keduanya 3 mod 4 eksponen 1 ganjil) &rArr; gagal S_2. (2) 147 = 3 &middot; 7^2 (v_3 = 1 ganjil meski v_7 = 2 genap) &rArr; gagal S_2. (3) 180 = 2^2 &middot; 3^2 &middot; 5 (v_3 = 2 genap) &rArr; lulus S_2 (12^2 + 6^2). Latihan: klasifikasikan 162, 165, 169, 175, dan 196.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji status S_2; konstruksi pasangan ada di Subbab 13B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Teorema Fermat-Euler Bab 2B dan saringan Bab 4D. Sumber: Burton (2011) §13.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat 7^2 pada 147 = 3&middot;7^2 lalu lupa memeriksa v_3 = 1.</p>
  </details>
  <details>
  <summary><h3>B. Latihan konstruksi komposit dengan Brahmagupta-Fibonacci</h3></summary>
  <p><strong>Catatan:</strong> Membangun seluruh representasi bilangan hasil perkalian 2&ndash;3 prima 1 mod 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan minimal dua representasi berbeda dari setiap produk dua prima 1 mod 4 berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Produk 2 prima berbeda: 5&middot;17 = 85, 5&middot;29 = 145, 13&middot;17 = 221.</li><li>Produk dengan faktor 2: 2&middot;5&middot;13 = 130.</li><li>Produk dengan faktor q^2: 9&middot;65 = 585.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus dua arah: (ac &mp; bd)^2 + (ad &pm; bc)^2 = (a^2 + b^2)(c^2 + d^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel prima Bab 11D untuk mengambil pasangan dasar lalu terapkan kedua tanda sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 145 = 5 &middot; 29 = (2^2 + 1^2)(5^2 + 2^2). Cara 1: (10 - 2)^2 + (4 + 5)^2 = 8^2 + 9^2 = 145. Cara 2: (10 + 2)^2 + (4 - 5)^2 = 12^2 + 1^2 = 145. Latihan: cari dua cara masing-masing untuk 205 = 5&middot;41 dan 377 = 13&middot;29.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi positif tak terurut.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 2A dan 2C secara intensif. Sumber: Burton (2011) §13.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Hanya menggunakan satu kombinasi tanda sehingga kehilangan separuh representasi.</p>
  </details>
  <details>
  <summary><h3>C. Latihan algoritma Cornacchia pada prima 1 mod 4</h3></summary>
  <p><strong>Catatan:</strong> Mencari a^2 + b^2 = p dari akar kuadrat s^2 &equiv; -1 (mod p) dengan Euclid terpotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan prima 2&ndash;4 digit dalam beberapa langkah pembagian saja.</p>
  <h4>Poin bahasan</h4><ul><li>Normalisasi 1 &le; s &le; (p - 1)/2.</li><li>Hentikan tepat saat r_k &lt; &radic;p.</li><li>Verifikasi kuadrat sempurna p - r_k^2 = b^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat berhenti: r_k^2 &lt; p &le; r_{k-1}^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika p - r_k^2 bukan kuadrat sempurna, periksa ulang apakah s^2 mod p benar-benar -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: p = 137 (&radic;137 &approx; 11,7), s = 37 (37^2 = 1369 = 10&middot;137 - 1 &equiv; -1). Euclid: 137 mod 37 = 26; 37 mod 26 = 11. Karena 11 &lt; 11,7, berhenti! a = 11, b = &radic;(137 - 121) = &radic;16 = 4. Cek: 11^2 + 4^2 = 137! Latihan: cari a, b untuk p = 149 (s = 44) dan p = 229 (s = 107).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup cara mencari s mod p untuk prima besar (merujuk ke rumpun 04 / algoritma Tonelli-Shanks).</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan metode Cornacchia Bab 3D. Sumber: Burton (2011) §13.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sisa 26 pada contoh p = 137 padahal 26 &gt; &radic;137.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menghitung r_2(n) secara manual dan dengan rumus Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Memadukan pencacahan langsung berbobot (1, 4, 8) dengan cek silang pembagi d_1(n) - d_3(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketepatan hitungan r_2(n) dua arah tanpa meleset.</p>
  <h4>Poin bahasan</h4><ul><li>Pencacahan manual dari 0 &le; x &le; floor(&radic;(n/2)).</li><li>Pengecekan memakai d_1(n) dan d_3(n).</li><li>Kasus kuadrat sempurna seperti n = 25 dan n = 50.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>r_2(n) = 4(d_1(n) - d_3(n)) untuk setiap n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan semua pembagi di d_1 dan d_3 adalah pembagi POSITIF ganjil (abaikan pembagi genap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: n = 65 = 5&middot;13. Manual: (1,8) bobot 8, (4,7) bobot 8 &rArr; r_2(65) = 16. Jacobi: pembagi ganjil {1, 5, 13, 65}, semua 1 mod 4 &rArr; d_1 = 4, d_3 = 0 &rArr; 4(4 - 0) = 16! Latihan: hitung r_2(90), r_2(100), dan r_2(125) dengan kedua metode.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara langsung Bab 1B, Bab 12D, dan Bab 16A.</p>
  <h4>Keterkaitan</h4><p>Melatih keakuratan verifikasi ganda pada masalah pencacahan. Sumber: Burton (2011) §13.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembagi genap seperti 2 atau 10 ke dalam hitungan d_1(n) dan d_3(n).</p>
  </details>
  <details>
  <summary><h3>E. Latihan faktorisasi Euler dari dua representasi</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan bilangan komposit dari dua pasang (a, b) dan (c, d) yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak kedua faktor prima dari bilangan seperti 221, 377, dan 689.</p>
  <h4>Poin bahasan</h4><ul><li>Susun a &gt; c &ge; 0 dan b &lt; d.</li><li>Hitung selisih a - c dan d - b, sederhanakan rasio dengan FPB-nya.</li><li>Hitung jumlah kuadrat rasio (bagi 2 bila genap) lalu ambil FPB dengan n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembagi n diperoleh dari FPB(n, s^2 + t^2) di mana s/t = (a - c)/(d - b) dalam bentuk paling sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji hasil pembagian n / p_faktor untuk memastikan kedua faktor bulat dan &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: n = 689 = 25^2 + 8^2 = 20^2 + 17^2 (a=25, b=8, c=20, d=17). a - c = 5, d - b = 9. FPB(5, 9) = 1. 5^2 + 9^2 = 106. Bagi 2: 53! Cek: 689 / 53 = 13. Jadi 689 = 13 &middot; 53! Latihan: faktorkan 305 = 17^2 + 4^2 = 16^2 + 7^2 dan 565 = 23^2 + 6^2 = 22^2 + 9^2.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji metode Euler, bukan faktorisasi Fermat atau Pollard rho.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 9B. Sumber: Burton (2011) §13.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Salah memasangkan (a - c) dengan (d + b) yang memang valid juga, lalu salah menulis b dan d.</p>
  </details>
  <details>
  <summary><h3>F. Soal pembuktian S_2 tingkat olimpiade dasar</h3></summary>
  <p><strong>Catatan:</strong> Latihan argumentasi singkat mengenai sifat ketertutupan, kongruensi, dan bilangan berurutan di S_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun bukti 4&ndash;6 baris yang ketat mengenai anggota S_2.</p>
  <h4>Poin bahasan</h4><ul><li>Buktikan jika n &isin; S_2 maka 2n &isin; S_2 dan 5n &isin; S_2.</li><li>Buktikan tidak ada dua bilangan bulat berurutan keduanya &equiv; 3 (mod 4), tetapi bisa ada tiga bilangan berurutan di S_2 (contoh 0, 1, 2 atau 8, 9, 10) namun tidak pernah empat bilangan berurutan!</li><li>Perhatikan bahwa pernyataan n = a^2 + b^2 + c^2 termasuk kriteria S_3, bukan S_2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena satu dari empat bilangan bulat berurutan selalu &equiv; 3 (mod 4), maksimal hanya ada 3 bilangan bulat berurutan yang seluruhnya berada di S_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan residu mod 4 untuk batas atas panjang barisan berurutan, dan berikan satu contoh eksplisit untuk membuktikan panjang 3 memang tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: buktikan maksimal 3 bilangan berurutan berada di S_2. Bukti: dalam 4 bilangan bulat berurutan n, n+1, n+2, n+3, tepat satu bersisa 3 (mod 4) sehingga gagal S_2. Contoh panjang 3: 8 = 2^2+2^2, 9 = 3^2+0^2, 10 = 3^2+1^2. Latihan: buktikan bahwa kuadrat setiap bilangan bulat positif yang habis dibagi 5 selalu dapat ditulis sebagai jumlah dua kuadrat positif tegas!</p>
  <h4>Batas Cakupan</h4><p>Tingkat kesulitan setara olimpiade tingkat kota/provinsi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi transisi dari latihan hitung menuju pembuktian matematis. Sumber: Burton (2011) §13.2; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memberikan contoh konkret saat membuktikan nilai 'maksimal' adalah 3 (bukan 2).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan tiga dan empat kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguasaan teorema Legendre-Gauss dan Lagrange: uji cepat 4^a(8b + 7), konstruksi eksplisit via pengurangan kuadrat, bilangan segitiga Gauss, serta pembuktian penurunan.</p>
  <details>
  <summary><h3>A. Latihan klasifikasi S_3 terhadap 4^a(8b + 7)</h3></summary>
  <p><strong>Catatan:</strong> Uji ketelitian membagi faktor 4 secara tuntas sebelum mengecek residu mod 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bilangan yang benar-benar gagal S_3 dari kelipatan 2^1(8b + 7) atau 4^a(8b + 3).</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan murni 8b + 7: 39, 55, 79, 103.</li><li>Bilangan berfaktor 4^a: 60, 92, 112, 124, 240, 448.</li><li>Pengecoh lulus S_3: 14, 30, 56, 70, 110.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat gagal S_3: setelah semua faktor 4 dikeluarkan, sisa ganjil atau 2 mod 4 harus tepat 7 mod 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai eksponen a dan b secara eksplisit untuk setiap bilangan yang gagal S_3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 448 / 4 = 112; 112 / 4 = 28; 28 / 4 = 7. Jadi 448 = 4^3(8&middot;0 + 7) &rArr; gagal S_3. Sementara 56 / 4 = 14 (mod 8 = 6 &ne; 7) &rArr; lulus S_3 (6^2 + 4^2 + 2^2 = 56). Latihan: uji 92, 120, 156, 184, 248, dan 252.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji status S_3.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5A dan Bab 6. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Menerima 92 = 4&middot;23 karena 92 mod 8 = 4, atau menolak 56 karena 56 = 8&middot;7.</p>
  </details>
  <details>
  <summary><h3>B. Latihan konstruksi x^2 + y^2 + z^2 = n</h3></summary>
  <p><strong>Catatan:</strong> Mencari representasi tiga kuadrat eksplisit dengan mengurangi satu kuadrat agar sisa masuk S_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun representasi tiga kuadrat untuk bilangan 2&ndash;3 digit secara sistematis.</p>
  <h4>Poin bahasan</h4><ul><li>Coba z mulai dari floor(&radic;n) turun agar sisa kecil dan cepat dikenali di tabel S_2.</li><li>Untuk n genap, uji residu z agar sisa mod 4 tidak menjadi 3.</li><li>Verifikasi penjumlahan akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cari z sehingga n - z^2 &isin; S_2, lalu pecah n - z^2 = x^2 + y^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n ganjil dan n &equiv; 1 (mod 4), z genap memberi sisa n - z^2 &equiv; 1 (mod 4) dan z ganjil memberi sisa n - z^2 &equiv; 0 (mod 4); keduanya berpotensi berada di S_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: n = 107 (mod 8 = 3, lulus S_3!). Kurangi 9^2 = 81: sisa 26 = 5^2 + 1^2. Jadi 107 = 9^2 + 5^2 + 1^2! Cek: 81 + 25 + 1 = 107. Latihan: nyatakan 78, 86, 99, 115, dan 134 sebagai jumlah tiga kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Satu representasi sah sudah cukup untuk menuntaskan soal konstruksi.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 5C. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih z sehingga sisa n - z^2 &equiv; 3 (mod 4) dan membuang waktu mencari x^2 + y^2.</p>
  </details>
  <details>
  <summary><h3>C. Latihan bilangan segitiga Gauss (k = T_a + T_b + T_c)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bilangan bulat k menjadi tiga kuadrat ganjil pada 8k + 3 lalu membaca indeks segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan sembarang k &le; 100 sebagai jumlah tiga bilangan segitiga.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung target M = 8k + 3.</li><li>Temukan tiga bilangan ganjil x, y, z dengan x^2 + y^2 + z^2 = M.</li><li>Hitung a = (x - 1)/2, b = (y - 1)/2, c = (z - 1)/2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi: a(a+1)/2 + b(b+1)/2 + c(c+1)/2 = k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat untuk selalu memilih x, y, z yang ketiganya ganjil agar pembagian oleh 2 menghasilkan bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: k = 20 &rArr; M = 163. Kurangi 11^2 = 121: sisa 42 (gagal); kurangi 9^2 = 81: sisa 82 = 9^2 + 1^2! Jadi 163 = 9^2 + 9^2 + 1^2 &rArr; a = 4, b = 4, c = 0. Cek: T_4 + T_4 + T_0 = 10 + 10 + 0 = 20! Latihan: nyatakan k = 17, 23, dan 30 sebagai jumlah tiga bilangan segitiga.</p>
  <h4>Batas Cakupan</h4><p>Boleh memakai T_0 = 0.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung akibat teorema Legendre-Gauss Bab 5E. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung 8k + 3 menjadi 8k + 1.</p>
  </details>
  <details>
  <summary><h3>D. Latihan konstruksi empat kuadrat untuk penghalang S_3</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan bilangan berbentuk 4^a(8b + 7) sebagai jumlah empat kuadrat (bahkan empat kuadrat positif tegas!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan trik pengurangan 1^2 atau 2^2 untuk menyelesaikan seluruh kasus 4^a(8b + 7).</p>
  <h4>Poin bahasan</h4><ul><li>Kurangkan 1^2 = 1 agar sisa n - 1 lulus S_3 (Bab 6E).</li><li>Pecah n - 1 = x^2 + y^2 + z^2.</li><li>Cek apakah ada versi positif tegas x, y, z, w &ge; 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n = 4^a(8b + 7) &rArr; n = x^2 + y^2 + z^2 + 1^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah mendapat n - 1 = x^2 + y^2 + z^2, tambahkan kembali 1^2 sebagai suku keempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: n = 112 (gagal S_3 karena 112 = 4^2 &middot; 7). Mengurangkan 1^2 memberi 111 &equiv; 7 (mod 8) yang juga gagal S_3; mengurangkan 2^2 = 4 memberi 108, lalu 108 - 6^2 = 72 = 6^2 + 6^2. Jadi diperoleh dekomposisi 4 kuadrat positif tegas 112 = 6^2 + 6^2 + 6^2 + 2^2 = 36 + 36 + 36 + 4 = 112. Latihan: nyatakan 63, 71, 92, dan 124 sebagai jumlah 4 kuadrat positif tegas.</p>
  <h4>Batas Cakupan</h4><p>Trik mengurangi 1^2 atau 2^2 selalu menjamin minimal salah satu berhasil cepat.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 6E dan Bab 7A. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku 1^2 atau 2^2 yang tadi dikurangkan pada jawaban akhir.</p>
  </details>
  <details>
  <summary><h3>E. Latihan penurunan m&middot;p &rarr; p pada empat kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Latihan menjalankan satu hingga dua langkah penurunan Lagrange secara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pembelah paritas (m genap) dan residu terkecil Euler (m ganjil) tanpa salah tanda.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus m = 2 genap (pasangkan dua pasang paritas sama).</li><li>Kasus m = 4 genap (belah dua kali berturut-turut).</li><li>Kasus m = 3 ganjil (ambil residu {-1, 0, 1} dan kalikan Euler).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pastikan memakai bentuk Euler bertanda c1 = &Sigma; a_i b_i dari Bab 8D untuk kasus m ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek invarian jumlah kuadrat tepat sama dengan m'&middot;p setelah tiap langkah pembagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 2&middot;23 = 46 = 6^2 + 3^2 + 1^2 + 0^2. Pasangan paritas sama: (6, 0) genap dan (3, 1) ganjil. Hasil: 3^2 + 3^2 + 2^2 + 1^2 = 9 + 9 + 4 + 1 = 23! Latihan: turunkan 2&middot;31 = 62 = 7^2 + 3^2 + 2^2 + 0^2 menjadi 31 sebagai jumlah 4 kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mensyaratkan bilangan prima p di atas 50.</p>
  <h4>Keterkaitan</h4><p>Memantapkan pemahaman mekanisme bukti Lagrange Bab 8C&ndash;8D. Sumber: Burton (2011) §13.3; Grosswald (1985) Ch. 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil b_i sembarang tanpa memenuhi |b_i| &lt; m/2 sehingga m' bukannya mengecil malah membesar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita menyatakan luas sebagai jumlah kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah kontekstual geometri diskret dan bidang datar (menggabungkan luas dua persegi, lantai ubin persegi, jarak diagonal kisi, dan luas permukaan balok) ke representasi jumlah kuadrat.</p>
  <details>
  <summary><h3>A. Menggabungkan dua persegi menjadi satu persegi besar atau luas target</h3></summary>
  <p><strong>Catatan:</strong> Model luas total L = x^2 + y^2 dengan sisi bulat x, y &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan masalah penggabungan dua lahan/papan persegi berluas total L dan menentukan semua kombinasi sisi sah.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat domain fisik: panjang sisi wajib positif tegas (x, y &ge; 1).</li><li>Menguji apakah luas target L mungkin diwujudkan dari faktorisasi primanya.</li><li>Menghitung keliling total atau selisih sisi dari tiap opsi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Luas gabungan L = x^2 + y^2 dengan x, y &isin; Z_{&gt;0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan L &isin; S_2 terlebih dahulu, lalu buang pasangan yang mengandung 0 (karena persegi bersisi 0 tidak ada secara fisik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang arsitek merancang dua taman persegi bersisi bulat dengan total luas 130 m^2. Karena 130 = 2&middot;5&middot;13, ada tepat 2 cara: 11^2 + 3^2 (121 + 9 = 130) dan 9^2 + 7^2 (81 + 49 = 130). Tidak ada sisi 0. Latihan: cari seluruh pasangan sisi bulat untuk dua kolam persegi berluas total 85 m^2 dan 221 m^2.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan sisi terukur dalam bilangan bulat meter (bukan rasional/real).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2B, Bab 9A, dan syarat positif Bab 12E. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan solusi (10, 0) untuk luas 100 m^2 padahal soal jelas menyebut dua taman persegi.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan titik kisi pada lingkaran berjari-jari &radic;L</h3></summary>
  <p><strong>Catatan:</strong> Masalah jarak Euklides bulat antara menara/sensor dan titik pusat pada peta koordinat grid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar seluruh posisi koordinat bulat yang tepat berjarak d dari titik pusat.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan lingkaran grid: (x - x0)^2 + (y - y0)^2 = d^2.</li><li>Peran r_2(d^2): bila d hanya punya faktor 3 mod 4, hanya 4 titik sumbu yang ada!</li><li>Bila d = 5 (memiliki faktor 1 mod 4), muncul 12 titik kisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya titik kisi berjarak tepat d dari asal adalah r_2(d^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Jacobi pada d^2 untuk langsung mengetahui jumlah total titik kisi tanpa takut melewatkan satu kuadran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berapa banyak titik kisi berjarak tepat 13 dari (0, 0)? Karena 13 prima 1 mod 4, pembagi ganjil 13^2 = 169 adalah {1, 13, 169} (semua 1 mod 4) &rArr; r_2(169) = 4(3 - 0) = 12 titik: (&plusmn;13,0), (0,&plusmn;13), (&plusmn;12,&plusmn;5), (&plusmn;5,&plusmn;12). Latihan: hitung banyak titik kisi berjarak tepat 15 dan tepat 25 dari (0, 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya titik pada keliling lingkaran tepat, bukan di dalam cakram.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri titik kisi Bab 10E dengan tripel Pythagoras Buku 21. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung 4 titik pada sumbu koordinat (&plusmn;d, 0) dan (0, &plusmn;d).</p>
  </details>
  <details>
  <summary><h3>C. Tiga ruangan kubus/persegi dengan luas total L</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan L = x^2 + y^2 + z^2 untuk memilih ukuran tiga lantai persegi yang memenuhi luas tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu luas target mustahil diwujudkan oleh tiga persegi bulat.</p>
  <h4>Poin bahasan</h4><ul><li>Cek apakah L berbentuk 4^a(8b + 7).</li><li>Cek syarat positif tegas x, y, z &ge; 1.</li><li>Pemilihan opsi paling seimbang (selisih sisi terbesar dan terkecil minimum).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Luas tiga lantai persegi: L = x^2 + y^2 + z^2 dengan x, y, z &isin; Z_{&gt;0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika L = 4^a(8b + 7), langsung nyatakan tidak mungkin dan sarankan menambah 1 m^2 agar menjadi S_3 (atau menambah lantai keempat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klien meminta 3 ruang persegi bersisi bulat dengan total luas tepat 60 m^2. Karena 60 = 4&middot;15 = 4^1(8&middot;1 + 7), mustahil! Jika anggaran luas ditambah menjadi 61 m^2: 6^2 + 4^2 + 3^2 = 36 + 16 + 9 = 61 m^2 langsung berhasil! Latihan: selesaikan masalah serupa untuk target 28 m^2 (tunjukkan gagal) dan 29 m^2 (cari solusi positif tegas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemotongan/penataan persegi secara geometris (packing problem).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teorema tiga kuadrat Bab 5 dan penghalang Bab 6 dalam narasi nyata. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari 3 persegi untuk 60 m^2 berlama-lama tanpa mengecek kriteria 4^a(8b + 7).</p>
  </details>
  <details>
  <summary><h3>D. Optimasi keliling dari beberapa pasangan luas L yang sama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keliling total 4(x + y) dari beberapa opsi x^2 + y^2 = L menggunakan ketaksamaan Cauchy-Schwarz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pasangan paling hemat pagar (x + y minimum) atau paling luas jangkauan (x + y maksimum).</p>
  <h4>Poin bahasan</h4><ul><li>Karena x^2 + y^2 = L tetap, berlaku (x + y)^2 = L + 2xy.</li><li>x + y maksimum saat x &approx; y (xy terbesar).</li><li>x + y minimum saat x dan y paling jauh berbeda (xy terkecil).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan L tetap: memaksimalkan x + y ekuivalen dengan meminimalkan |x - y|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai |x - y| untuk setiap representasi positif dari L agar langsung tahu mana yang memberi keliling terbesar dan terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada L = 65 m^2, opsi (8, 1) memberi x + y = 9 (keliling 36 m, minimum) dan opsi (7, 4) memberi x + y = 11 (keliling 44 m, maksimum). Latihan: tentukan opsi keliling minimum dan maksimum untuk L = 1105 m^2 (4 opsi dari Bab 9A).</p>
  <h4>Batas Cakupan</h4><p>Asumsi biaya pagar proporsional terhadap total keliling terpisah 4(x + y).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kuadrat dengan optimasi elementer. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena luas total sama, keliling kedua pasangan persegi pasti juga sama.</p>
  </details>
  <details>
  <summary><h3>E. Ubin dan kisi persegi 3D (diagonal ruang balok bulat)</h3></summary>
  <p><strong>Catatan:</strong> Jembatan ringan ke diagonal ruang balok d^2 = x^2 + y^2 + z^2 (Brick Euler / kotak kisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan S_3 untuk menguji apakah suatu jarak d dapat menjadi diagonal ruang balok bersisi bulat.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan diagonal ruang: x^2 + y^2 + z^2 = d^2.</li><li>Untuk d = 3: 2^2 + 2^2 + 1^2 = 9 = 3^2 (balok 1 &times; 2 &times; 2!).</li><li>Untuk d = 7: 6^2 + 3^2 + 2^2 = 49 = 7^2 (balok 2 &times; 3 &times; 6!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena d^2 &equiv; 0 atau 1 (mod 4) untuk setiap bulat d, maka d^2 tidak pernah berbentuk 4^a(8b + 7), sehingga selalu di S_3!</p>
  <h4>Rumus &amp; prosedur</h4><p>Hati-hati membedakan: d^2 selalu di S_3 (membolehkan 0), tetapi apakah d^2 bisa ditulis dengan 3 kuadrat POSITIF tegas memerlukan cek khusus (misal d = 1, 2, 4, 5 tidak punya balok bersisi positif!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: balok 2 &times; 3 &times; 6 memiliki diagonal ruang &radic;(4 + 9 + 36) = &radic;49 = 7. Cek untuk d = 5: 25 tidak bisa ditulis sebagai 3 kuadrat positif tegas (Bab 5D), jadi tak ada balok bulat berdiagonal ruang 5! Latihan: temukan balok bersisi bulat positif dengan diagonal ruang 9 dan 11.</p>
  <h4>Batas Cakupan</h4><p>Masalah balok Euler sempurna (diagonal muka dan ruang sekaligus bulat) merupakan masalah terbuka terkenal.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan S_3 positif tegas Bab 5D ke geometri ruang nyata. Sumber: Burton (2011) §13.2 &amp; §13.3; Rosen (2011) §13.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bilangan ganjil d memiliki balok positif berdiagonal ruang d (salah untuk d = 5!).</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir banyak wakil</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan rumus tertutup Jacobi untuk r_2(n) dan r_4(n) beserta interpretasi rata-rata asimtotiknya agar pembaca dapat menghitung dan memverifikasi banyaknya representasi tanpa enumerasi penuh.</p>
  <details>
  <summary><h3>A. Teorema dua kuadrat Jacobi: r_2(n) = 4(d_1(n) - d_3(n))</h3></summary>
  <p><strong>Catatan:</strong> Rumus eksak berbasis jumlah pembagi positif bersisa 1 dan 3 modulo 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung r_2(n) untuk sembarang n &ge; 1 langsung dari faktorisasi primanya.</p>
  <h4>Poin bahasan</h4><ul><li>d_1(n) = banyaknya pembagi positif n yang &equiv; 1 (mod 4).</li><li>d_3(n) = banyaknya pembagi positif n yang &equiv; 3 (mod 4).</li><li>Rumus multiplikatif alternatif dari eksponen: jika semua c_j genap, r_2(n) = 4 &Pi; (b_i + 1), selain itu 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema Jacobi: untuk n &ge; 1, r_2(n) = 4(d_1(n) - d_3(n)). Perhatikan bahwa n yang gagal S_2 selalu memiliki d_1(n) = d_3(n)!</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara tercepat dari faktorisasi n = 2^a &Pi; p_i^{b_i} &Pi; q_j^{c_j}: cek semua c_j genap; jika ya, kalikan 4 dengan semua (b_i + 1). (Pangkat 2 dan pangkat genap q_j tidak mengubah nilai r_2(n)!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 180 = 2^2 &middot; 3^2 &middot; 5^1. Semua c_j genap (c_1 = 2), satu prima 1 mod 4 dengan b_1 = 1. Maka r_2(180) = 4(1 + 1) = 8! Cek manual: hanya 12^2 + 6^2 = 180 (bobot 8). Latihan: hitung r_2(250), r_2(325), dan r_2(1105) dengan rumus eksponen.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian penuh rumus Jacobi memakai deret theta/karakter Dirichlet dan berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1B, Bab 9A, dan Bab 12D dalam satu rumus tertutup. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor 2^a memengaruhi r_2(n) (sebenarnya 2 hanya memutar titik 45&deg; dan menskalakan &radic;2!).</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan kesetaraan rumus pembagi dan rumus eksponen</h3></summary>
  <p><strong>Catatan:</strong> Derivasi aljabar sederhana mengapa 4(d_1(n) - d_3(n)) sama dengan 4 &Pi; (b_i + 1) jika semua c_j genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat multiplikatif &chi;(n) = d_1(n) - d_3(n) menggunakan karakter modulo 4.</p>
  <h4>Poin bahasan</h4><ul><li>Definisikan karakter Dirichlet non-utama mod 4: &chi;(d) = 0 jika d genap, +1 jika d &equiv; 1 (mod 4), -1 jika d &equiv; 3 (mod 4).</li><li>Maka d_1(n) - d_3(n) = &Sigma;_{d | n} &chi;(d).</li><li>Karena &chi; multiplikatif, jumlah pembaginya multiplikatif: &Pi; (1 + &chi;(p) + ... + &chi;(p^e)).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor Euler: untuk p = 2 &rarr; 1; untuk p &equiv; 1 (mod 4) &rarr; e + 1; untuk q &equiv; 3 (mod 4) &rarr; 1 - 1 + 1 - ... = 1 (jika e genap) atau 0 (jika e ganjil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan keajaiban aljabar: begitu satu saja prima q &equiv; 3 (mod 4) memiliki eksponen ganjil, faktor (1 - 1 + ... - 1) bernilai 0 dan meniadakan seluruh perkalian!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 45 = 3^2 &middot; 5^1: faktor 3^2 memberi (1 - 1 + 1) = 1; faktor 5^1 memberi (1 + 1) = 2; maka r_2(45) = 4 &middot; 1 &middot; 2 = 8. Untuk n = 21 = 3^1 &middot; 7^1: faktor 3^1 memberi 1 - 1 = 0, jadi r_2(21) = 0! Latihan: jabarkan faktor Euler untuk 189 = 3^3 &middot; 7 dan 585 = 3^2 &middot; 5 &middot; 13.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan istilah 'karakter Dirichlet' selaras langsung dengan Buku 18.</p>
  <h4>Keterkaitan</h4><p>Membuktikan keselarasan antara teori jumlah kuadrat dan fungsi aritmetik multiplikatif. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung jumlah deret berganti 1 - 1 + 1 untuk eksponen genap e = 2 sebagai 0.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung banyak representasi tak terurut dari r_2(n)</h3></summary>
  <p><strong>Catatan:</strong> Rumus eksak mengubah r_2(n) menjadi jumlah cara penulisan esensial 0 &le; x &le; y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani penyesuaian untuk n kuadrat sempurna atau 2 kali kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><ul><li>Jika n bukan kuadrat dan bukan 2 kali kuadrat: semua pasangan ber-bobot 8 &rArr; U_2(n) = r_2(n) / 8.</li><li>Jika n = m^2 (atau n = 2m^2): ada tepat satu pasangan ber-bobot 4 yaitu (0, m) atau (m, m).</li><li>Rumus gabungan seragam: U_2(n) = ceil(r_2(n) / 8).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena r_2(n) selalu kelipatan 8 kecuali n berbentuk m^2 atau 2m^2 (yang bersisa 4 mod 8), maka U_2(n) = ceil(r_2(n) / 8) berlaku untuk semua n &ge; 1!</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: untuk n = 25 = 5^2, r_2(25) = 12 &rArr; ceil(12/8) = ceil(1,5) = 2 cara ((0, 5) dan (3, 4)). Untuk n = 50 = 2&middot;5^2, r_2(50) = 12 &rArr; ceil(12/8) = 2 cara ((1, 7) dan (5, 5)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berapa banyak cara tak terurut menulis 1105 = 5&middot;13&middot;17? r_2(1105) = 4&middot;2&middot;2&middot;2 = 32 &rArr; U_2(1105) = 32/8 = 4 cara. Untuk 325 = 5^2&middot;13: r_2 = 4&middot;3&middot;2 = 24 &rArr; 3 cara! (18^2+1^2, 17^2+6^2, 15^2+10^2). Latihan: hitung U_2(100), U_2(200), dan U_2(625).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk domain tak negatif Z_{&ge;0}.</p>
  <h4>Keterkaitan</h4><p>Menutup secara sempurna masalah pencacahan dua kuadrat dari Bab 1B dan Bab 9A. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung r_2(25)/8 = 1,5 lalu membulatkannya ke bawah menjadi 1 cara.</p>
  </details>
  <details>
  <summary><h3>D. Teorema empat kuadrat Jacobi: r_4(n) = 8 &Sigma;_{d | n, 4 &nmid; d} d</h3></summary>
  <p><strong>Catatan:</strong> Rumus menakjubkan Jacobi untuk jumlah total tupel (x, y, z, w) &isin; Z^4 berjumlah kuadrat n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan jumlah pembagi tak habis dibagi 4 untuk menghitung r_4(n) dan membuktikan ulang teorema Lagrange!</p>
  <h4>Poin bahasan</h4><ul><li>Untuk n ganjil: r_4(n) = 8 &middot; &sigma;(n) (jumlah seluruh pembagi positif n).</li><li>Untuk n genap: r_4(n) = 24 &middot; &sigma;_{ganjil}(n) (24 kali jumlah pembagi ganjil n).</li><li>Akibat langsung: karena &sigma;(n) &ge; 1 untuk semua n &ge; 1, selalu r_4(n) &ge; 8 &gt; 0 &rArr; Teorema Lagrange!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema Empat Kuadrat Jacobi (1834): r_4(n) = 8 &Sigma;_{d | n, 4 &nmid; d} d untuk semua n &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r_4(n) paling cepat dengan memisahkan n = 2^a &middot; m (m ganjil): jika a = 0 maka 8&sigma;(m); jika a &ge; 1 maka 24&sigma;(m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 1 (ganjil): r_4(1) = 8&middot;1 = 8 (tupel (&plusmn;1,0,0,0) dan permutasi). n = 2 (genap, m=1): r_4(2) = 24&middot;1 = 24. n = 3 (ganjil): r_4(3) = 8(1 + 3) = 32 (dari (&plusmn;1,&plusmn;1,&plusmn;1,0): 4 posisi nol &times; 8 tanda = 32!). Latihan: hitung r_4(4), r_4(5), dan r_4(7).</p>
  <h4>Batas Cakupan</h4><p>Rumus Jacobi disajikan sebagai teorema besar untuk verifikasi; pembuktiannya memakai bentuk modular.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa representasi 4 kuadrat selalu berlimpah ruah. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 8&sigma;(n) untuk bilangan genap n = 2 atau n = 4 (lupa faktor 24 untuk pembagi 2!).</p>
  </details>
  <details>
  <summary><h3>E. Menaksir orde besaran rata-rata r_2(n), r_3(n), dan r_4(n)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan geometris volume bola dimensi k untuk memahami pertumbuhan jumlah wakil saat n membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan rata-rata banyaknya representasi menggunakan volume bola satuan berdimensi 2, 3, dan 4.</p>
  <h4>Poin bahasan</h4><ul><li>Dimensi 2: luas cakram &pi;R^2 &rArr; rata-rata r_2(n) &approx; &pi; &approx; 3,14.</li><li>Dimensi 3: volume bola (4/3)&pi;R^3 &rArr; rata-rata r_3(n) &approx; 2&pi;&radic;n (tumbuh seperti &radic;n).</li><li>Dimensi 4: volume bola 4D (&pi;^2/2)R^4 &rArr; rata-rata r_4(n) &approx; &pi;^2 &middot; n (tumbuh linear terhadap n!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip turunan volume terhadap n = R^2: d/dn (V_k &middot; n^{k/2}) = (k/2) V_k &middot; n^{k/2 - 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat rumus luas/volume bola: V_2 = &pi;, V_3 = 4&pi;/3, V_4 = &pi;^2/2. Turunkan n^{k/2} terhadap n untuk langsung membaca rata-rata r_k(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh cek dimensi 4: rata-rata r_4(n) sekitar &pi;^2 n &approx; 9,87 n; bandingkan dengan nilai eksak Jacobi untuk n = 100 (r_4(100) = 24&middot;&sigma;(25) = 24&middot;31 = 744; nilai rata-rata sangat dekat!). Latihan: bandingkan rata-rata teoretis r_3(n) untuk n = 100.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kesatuan indah antara geometri analitik multivariabel dan teori bilangan aditif.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi makro sebelum pengantar bilangan Gauss di Bab 17. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata r_2(n) juga tumbuh membesar seiring n (padahal tetap konstan di sekitar &pi;!).</p>
  </details>
  <details>
  <summary><h3>F. Latihan verifikasi perbandingan n = 50, 65, dan 100</h3></summary>
  <p><strong>Catatan:</strong> Paket audit menyeluruh menggabungkan perhitungan S_2, r_2, U_2, dan r_4 pada tiga bilangan jangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek konsistensi seluruh rumus pencacahan buku pada tiga bilangan uji standar.</p>
  <h4>Poin bahasan</h4><ul><li>Uji 50 = 2&middot;5^2: r_2(50) = 12, U_2(50) = 2, r_4(50) = 24&middot;&sigma;(25) = 744.</li><li>Uji 65 = 5&middot;13: r_2(65) = 16, U_2(65) = 2, r_4(65) = 8&middot;&sigma;(65) = 8(1+5+13+65) = 672.</li><li>Uji 100 = 2^2&middot;5^2: r_2(100) = 12, U_2(100) = 2, r_4(100) = 24&middot;&sigma;(25) = 744.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Catatan mengejutkan: r_4(50) = r_4(100) = 744 karena keduanya memiliki bagian ganjil yang persis sama (25)!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kenyataan bahwa r_2(2n) = r_2(n) dan r_4(2^a m) = r_4(2m) (untuk a &ge; 1) sebagai pengecekan silang cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rangkuman: untuk n = 100, dua representasi S_2 tak terurut adalah 10^2 + 0^2 dan 8^2 + 6^2 (bobot 4 + 8 = 12 = r_2(100)). Latihan: susun audit serupa untuk n = 85 dan n = 170.</p>
  <h4>Batas Cakupan</h4><p>Menutup bab pencacahan dengan kesadaran pola pangkat dua.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar komputasi cepat bagi Bab 18. Sumber: Grosswald (1985) Ch. 2 &amp; Ch. 3; Ireland &amp; Rosen (1990) Ch. 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira n = 100 memiliki dua kali lebih banyak representasi empat kuadrat dibanding n = 50.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Jumlah kuadrat dan bilangan Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi jembatan konseptual menuju Buku 29: bagaimana gelanggang bilangan bulat Gauss Z[i] menjelaskan seluruh teorema jumlah dua kuadrat dalam bahasa faktorisasi prima yang jernih.</p>
  <details>
  <summary><h3>A. Definisi gelanggang Z[i] dan fungsi norma N(a + bi) = a^2 + b^2</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan bilangan bulat Gauss sebagai titik kisi di bidang kompleks dan norma sebagai penghubung ke S_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung norma, konjugat, dan membuktikan sifat multiplikatif N(&alpha;&beta;) = N(&alpha;)N(&beta;).</p>
  <h4>Poin bahasan</h4><ul><li>Z[i] = {a + bi : a, b &isin; Z}.</li><li>Konjugat kompleks: &alpha;_bar = a - bi, sehingga N(&alpha;) = &alpha;&middot;&alpha;_bar = a^2 + b^2.</li><li>Empat unit di Z[i]: {1, -1, i, -i} (persis elemen bernorma 1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi norma N: Z[i] &rarr; Z_{&ge;0} memenuhi N(&alpha;&beta;) = N(&alpha;)N(&beta;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menulis n = x^2 + y^2 kini persis setara dengan mencari &alpha; = x + yi &isin; Z[i] sehingga N(&alpha;) = n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N(3 + 2i) = 9 + 4 = 13. Hasil kali (2 + i)(3 + 2i) = 4 + 7i memiliki N(4 + 7i) = 16 + 49 = 65 = 5&middot;13 = N(2 + i)N(3 + 2i). Latihan: hitung norma (5 + 4i)(2 - i) dan bandingkan dengan perkalian norma masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian algoritma pembagian Euklides dan faktorisasi unik dalam Z[i] menjadi materi penuh Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menyatukan identitas Brahmagupta-Fibonacci (Bab 2A) ke dalam satu kalimat norma. Sumber: Rosen (2011) Ch. 14; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa dalam Z[i], dua elemen berbeda seperti 2 + i dan -1 + 2i = i(2 + i) adalah asosiasi (bukan faktor berbeda!).</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi prima rasional di dalam Z[i] (ramifikasi, pecah, inert)</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perilaku setiap prima Z biasa saat dipandang di gelanggang yang lebih besar Z[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tiga nasib bilangan prima rasional di dalam Z[i].</p>
  <h4>Poin bahasan</h4><ul><li>p = 2 (ramifikasi): 2 = -i(1 + i)^2 (bernorma 2).</li><li>p &equiv; 1 (mod 4) (pecah/split): p = &pi;&middot;&pi;_bar = (a + bi)(a - bi) menjadi dua prima Gauss tak asosiasi.</li><li>q &equiv; 3 (mod 4) (inert/tetap prima): tidak dapat difaktorkan nontrivial di Z[i].</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Norma prima Gauss: N(1 + i) = 2; N(&pi;) = p untuk p &equiv; 1 (mod 4); N(q) = q^2 untuk q &equiv; 3 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitan langsung dengan Teorema Fermat-Euler: karena faktorisasi unik di Z[i], n = &alpha;&alpha;_bar ada jika dan hanya jika tiap faktor inert q &equiv; 3 (mod 4) muncul ber-eksponen genap di n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 = (2 + i)(2 - i) pecah; 3 tetap prima di Z[i]; 2 = -i(1 + i)^2. Maka 13 = (3 + 2i)(3 - 2i) otomatis merupakan jumlah dua kuadrat. Latihan: faktorkan 10, 26, dan 45 menjadi produk prima Gauss.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formal hukum pemisahan prima pada medan bilangan kuadrat umum berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti konseptual paling elegan mengapa Teorema Fermat-Euler berlaku. Sumber: Rosen (2011) Ch. 14; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 5 masih berupa bilangan prima di dalam gelanggang Z[i].</p>
  </details>
  <details>
  <summary><h3>C. Mengapa p &equiv; 1 (mod 4) selalu pecah di Z[i]</h3></summary>
  <p><strong>Catatan:</strong> Kaitan langsung s^2 &equiv; -1 (mod p) dengan keterbagian p | (s + i)(s - i) di Z[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa jika p tidak prima di Z[i], ia wajib terfaktor sebagai a^2 + b^2.</p>
  <h4>Poin bahasan</h4><ul><li>Dari p | (s^2 + 1) = (s + i)(s - i) di Z[i].</li><li>p tidak membagi (s + i) maupun (s - i) karena 1/p bukan bilangan bulat.</li><li>Dengan sifat faktorisasi unik di Z[i], p bukan prima Gauss &rArr; p = &alpha;&beta; dengan N(&alpha;) = p &rArr; a^2 + b^2 = p.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika p = &alpha;&beta; dan keduanya bukan unit, maka p^2 = N(&alpha;)N(&beta;) memaksa N(&alpha;) = N(&beta;) = p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inilah inti bukti Teorema Dua Kuadrat versi aljabar modern (yang melengkapi bukti Thue Bab 3B dan turun tak hingga Bab 8B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p = 13, s = 5: 13 | (5 + i)(5 - i). Hitung FPB Gauss(13, 5 + i) = 2 + 3i (atau 3 + 2i)! Norma 2^2 + 3^2 = 13! Latihan: gunakan fakta 17 | (4 + i)(4 - i) untuk melihat pemecahan 17 = (4 + i)(4 - i).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai jembatan wawasan; algoritma GCD Gauss lengkap dibahas di Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara erat Bab 3A dengan Bab 17B. Sumber: Rosen (2011) Ch. 14; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena p | (s + i)(s - i), maka p wajib membagi salah satunya seperti di Z (itulah justru bukti p bukan prima Gauss!).</p>
  </details>
  <details>
  <summary><h3>D. Asal-usul rumus Jacobi r_2(n) dari faktorisasi unik Z[i]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung langsung banyaknya pilihan faktor &alpha; dengan N(&alpha;) = n dari faktorisasi prima Gauss n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus r_2(n) = 4 &Pi; (b_i + 1) hanya dalam tiga baris kombinatorika.</p>
  <h4>Poin bahasan</h4><ul><li>Tulis n = u &middot; (1 + i)^{2a} &middot; &Pi; (&pi;_i &pi;_i_bar)^{b_i} &middot; &Pi; q_j^{c_j}.</li><li>Jika c_j ganjil, tidak mungkin membagi q_j secara simetris ke &alpha; dan &alpha;_bar &rArr; r_2(n) = 0.</li><li>Untuk tiap i, pilih k_i &isin; {0, 1, ..., b_i} (ada b_i + 1 pilihan!) untuk eksponen &pi;_i di &alpha;, lalu kalikan 4 unit {&plusmn;1, &plusmn;i}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total pilihan &alpha; = (banyak unit) &times; &Pi; (b_i + 1) = 4 &Pi; (b_i + 1)!</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali memilih eksponen k_i untuk &pi;_i di &alpha;, eksponen &pi;_i_bar di &alpha; otomatis dipaksa menjadi b_i - k_i agar hasil kali &alpha;&alpha;_bar tepat bernilai n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 25 = 5^2 = (2 + i)^2 (2 - i)^2 (b_1 = 2). Tiga pilihan: (2+i)^2 = 3+4i, (2+i)(2-i) = 5+0i, (2-i)^2 = 3-4i. Kali 4 unit: 4 &times; 3 = 12 = r_2(25)! Latihan: turunkan r_2(65) = 16 dengan mendaftar keempat pilihan faktor &alpha; (sebelum dikali 4 unit).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kekuatan besar sudut pandang aljabar dibanding hitungan murni.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tuntas asal rumus eksponen Bab 16A. Sumber: Rosen (2011) Ch. 14; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor 4 dari keempat unit Z[i] saat menghitung r_2(n).</p>
  </details>
  <details>
  <summary><h3>E. Catatan jembatan ke kuaternion Hurwitz dan Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung bahwa peran Z[i] bagi dua kuadrat persis sejajar dengan peran kuaternion Lipschitz/Hurwitz bagi empat kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui jalur lanjut menuju teori bilangan aljabar setelah menuntaskan buku ini.</p>
  <h4>Poin bahasan</h4><ul><li>2 kuadrat &harr; bilangan bulat Gauss Z[i] (komutatif).</li><li>4 kuadrat &harr; kuaternion Hurwitz (non-komutatif).</li><li>Lanjut ke Buku 29 untuk aritmetika Z[i], algoritma pembagian, dan prima Gauss penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Struktur norm: N_2(a+bi) = a^2+b^2; N_4(a+bi+cj+dk) = a^2+b^2+c^2+d^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan paralel ini sebagai motivasi membaca cabang Bilangan Aljabar (rumpun 07).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh analogi: pada kuaternion Hurwitz juga terdapat sifat faktorisasi hampir unik yang menghasilkan bukti alternatif teorema Lagrange dan rumus r_4(n) Jacobi. Latihan: rangkum 3 manfaat utama memandang S_2 melalui Z[i].</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan definisi perkalian kuaternion Hurwitz secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup teoretis sebelum kajian kasus akhir Bab 18. Sumber: Rosen (2011) Ch. 14; Ireland &amp; Rosen (1990) Ch. 17; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Menyangka Z[i] juga bisa digunakan langsung untuk membuktikan teorema empat kuadrat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus daftar bilangan sebagai jumlah dua kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mengintegrasikan seluruh metode buku dalam satu audit menyeluruh atas daftar bilangan target (misalnya rentang 1&ndash;100 serta deret bilangan tahun/proyek): klasifikasi, konstruksi eksplisit, hitung r_2 dan U_2, dan verifikasi akhir.</p>
  <details>
  <summary><h3>A. Merumuskan protokol audit daftar bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan langkah baku, kolom tabel audit, dan metrik ringkasan untuk mengevaluasi sekumpulan bilangan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang lembar audit jumlah dua kuadrat yang lengkap dan dapat diverifikasi ulang.</p>
  <h4>Poin bahasan</h4><ul><li>Daftar uji utama: rentang 1 sampai 100 dan deret khusus {2020, 2021, 2024, 2025, 2026}.</li><li>Kolom tabel: n, faktorisasi prima, status S_2, r_2(n), U_2(n), contoh eksplisit.</li><li>Validasi statistik terhadap taksiran Landau-Ramanujan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cek ringkasan rentang [1, 100]: berapa persen bilangan yang lulus S_2 dibanding taksiran K / &radic;(ln 100)?</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan berurutan: (1) saring mod 4; (2) faktorkan yang tersisa; (3) hitung r_2(n) via eksponen; (4) konstruksi pasangan eksplisit; (5) audit silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh awal pada deret tahun: 2020 = 2^2&middot;5&middot;101 &isin; S_2; 2021 = 43&middot;47 &notin; S_2; 2024 = 2^3&middot;11&middot;23 &notin; S_2; 2025 = 45^2 &isin; S_2; 2026 = 2&middot;1013 &isin; S_2! Latihan: susun protokol audit serupa untuk rentang 101&ndash;120.</p>
  <h4>Batas Cakupan</h4><p>Audit berfokus pada S_2; bilangan yang gagal S_2 dicatat apakah gagal S_3 atau tidak.</p>
  <h4>Keterkaitan</h4><p>Menyatukan alur Bab 4D, Bab 11, dan Bab 16 dalam satu proyek utuh. Sumber: Burton (2011) §13.2 &amp; §13.3; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan bilangan kuadrat murni q^2 atau 2q^2 ketika menandai status S_2.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan statistik rentang 1 sampai 100</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan distribusi eksak anggota S_2, S_3 \ S_2, dan S_4 \ S_3 pada seratus bilangan asli pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan proporsi aktual ketiga kelas pada [1, 100].</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan gagal S_3 di [1, 100]: tepat 15 bilangan (7, 15, 23, 28, 31, 39, 47, 55, 60, 63, 71, 79, 87, 92, 95).</li><li>Bilangan S_2 di [1, 100]: tepat 43 bilangan (43%).</li><li>Bilangan tepat S_3 (bukan S_2) di [1, 100]: tepat 42 bilangan (42%).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cek jumlah partisi: 43 + 42 + 15 = 100! Bandingkan S_2 aktual (43) terhadap taksiran Landau-Ramanujan K&middot;100/&radic;(ln 100) &approx; 0,764&middot;100/2,146 &approx; 35,6 (lebih besar untuk X kecil karena konstanta suku galat positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pula bilangan dengan r_2(n) tertinggi di [1, 100]: n = 50, 65, 85, dan 100 memiliki tepat 2 representasi tak terurut (U_2 = 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pengecekan: 85 = 5&middot;17 = 9^2+2^2 = 7^2+6^2 (r_2 = 16, terbesar tunggal di [1, 100]!). Latihan: cari bilangan pertama di atas 100 yang memiliki U_2(n) = 3 (petunjuk: 5^2 &middot; 13 = 325).</p>
  <h4>Batas Cakupan</h4><p>Angka statistik 43/42/15 wajib selalu dihitung dan diverifikasi lewat skrip Python.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti empiris konkret bagi pembahasan densitas Bab 4E dan Bab 6D. Sumber: Burton (2011) §13.2 &amp; §13.3; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan 1 = 1^2 + 0^2 atau kuadrat murni sehingga jumlah S_2 meleset dari 43.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi eksplisit studi kasus tahun 2020, 2025, dan 2026</h3></summary>
  <p><strong>Catatan:</strong> Membangun representasi dua kuadrat eksplisit untuk tiga tahun yang lulus S_2 menggunakan Brahmagupta dan Cornacchia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seluruh alat konstruksi buku pada bilangan empat digit nyata.</p>
  <h4>Poin bahasan</h4><ul><li>2020 = 4 &middot; 5 &middot; 101: dari 5 = 2^2+1^2 dan 101 = 10^2+1^2, diperoleh 2020 = 42^2 + 16^2 = 38^2 + 24^2.</li><li>2025 = 45^2: selain 45^2 + 0^2, faktor 5^2 memberi 2025 = 36^2 + 27^2!</li><li>2026 = 2 &middot; 1013 (1013 prima 1 mod 4): 1013 = 23^2 + 22^2, sehingga 2026 = (23+22)^2 + (23-22)^2 = 45^2 + 1^2!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cek aljabar: 42^2+16^2 = 1764+256 = 2020; 38^2+24^2 = 1444+576 = 2020; 36^2+27^2 = 1296+729 = 2025; 45^2+1^2 = 2025+1 = 2026.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas penggandaan oleh 2 dari Bab 2C untuk memperoleh 2026 = 45^2 + 1^2 langsung dari 1013 = 23^2 + 22^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh nilai r_2: r_2(2020) = 4&middot;2&middot;2 = 16 (U_2 = 2); r_2(2025) = 4&middot;3 = 12 (U_2 = 2); r_2(2026) = 4&middot;2 = 8 (U_2 = 1). Latihan: cari dua cara menulis 2029 (prima?) atau 2030 (cek apakah lulus S_2).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan betapa cepatnya metode konstruksi buku bahkan untuk angka empat digit.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan seluruh bab konstruksi (Bab 2&ndash;3) dan pencacahan (Bab 16). Sumber: Burton (2011) §13.2 &amp; §13.3; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 2025 = 45^2 hanya punya 1 representasi (0, 45) dan melupakan 36^2 + 27^2 (dari 9&middot;(4,3)).</p>
  </details>
  <details>
  <summary><h3>D. Analisis kegagalan tahun 2021, 2023, dan 2024</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan penyebab pasti kegagalan S_2 dan S_3 serta memberi dekomposisi tiga/empat kuadrat untuk tahun yang gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan penjelasan diagnostik utuh dan representasi alternatif S_3/S_4.</p>
  <h4>Poin bahasan</h4><ul><li>2021 = 43&middot;47 (lolos mod 4 karena 2021 &equiv; 1 mod 4, namun v_43 = v_47 = 1 ganjil &rArr; gagal S_2!).</li><li>2023 = 7 &middot; 17^2 (mod 8 = 7 &rArr; gagal S_2 dan gagal S_3!).</li><li>2024 = 2^3 &middot; 11 &middot; 23 (mod 4 = 0, v_11 = v_23 = 1 ganjil &rArr; gagal S_2, lulus S_3).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi tahun terverifikasi: 2021 = 44^2 + 9^2 + 2^2 (1936 + 81 + 4 = 2021, berada di S_3\S_2); 2023 &equiv; 7 (mod 8) sehingga gagal S_3 dan memiliki representasi 4 kuadrat positif tegas 2023 = 43^2 + 13^2 + 2^2 + 1^2 (1849 + 169 + 4 + 1 = 2023).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tahun 2021 sebagai contoh tandingan modern paling mengesankan untuk jebakan n &equiv; 1 (mod 4)!</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan penting: selalu cek setiap contoh tahun yang gagal S_2 secara eksak dengan substitusi penjumlahan kuadrat. Latihan: uji status S_2, S_3, dan S_4 untuk tahun 2027, 2028, dan 2029.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara konkret Bab 4C (jebakan 1 mod 4), Bab 6A (penghalang 7 mod 8), dan Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Memantapkan kebiasaan verifikasi penjumlahan sebelum memublikasikan contoh. Sumber: Burton (2011) §13.2 &amp; §13.3; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira tahun 2021 dapat ditulis sebagai jumlah dua kuadrat hanya karena digit terakhirnya 21 &equiv; 1 (mod 4).</p>
  </details>
  <details>
  <summary><h3>E. Audit akhir dan ringkasan kesiapan menuju Buku 23</h3></summary>
  <p><strong>Catatan:</strong> Checklist penutup proyek audit daftar bilangan dan pengantar ke buku berikutnya (turun tak hingga umum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan setiap baris laporan audit dan memahami arah studi lanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Cek 1: faktorisasi prima seluruh elemen benar.</li><li>Cek 2: jumlah kelas S_2 + (S_3\S_2) + (S_4\S_3) tepat sama dengan panjang daftar.</li><li>Cek 3: nilai U_2(n) cocok dengan ceil(r_2(n)/8) dan seluruh penjumlahan kuadrat diverifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Standar buku: seluruh contoh terhitung telah lulus verifikasi aritmetika ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menuntaskan buku ini, pembaca siap melangkah ke Buku 23 (Metode Turun Tak Hingga dan Persamaan Diophantine Non-Linear) atau Buku 29 (Bilangan Bulat Gauss).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit silang: 1001 = 7&middot;11&middot;13 bukan bentuk 4^a(8b+7) dan memiliki v_7 = v_11 = 1 (ganjil) sehingga masuk S_3 \ S_2 dengan representasi 31^2 + 6^2 + 2^2 = 961 + 36 + 4 = 1001; sedangkan 1009 adalah prima 1 mod 4 sehingga masuk S_2 dengan representasi 28^2 + 15^2 = 784 + 225 = 1009 (r_2(1009) = 8, U_2(1009) = 1). Latihan: susun audit lengkap serupa untuk rentang 1001&ndash;1010.</p>
  <h4>Batas Cakupan</h4><p>Menandai selesainya seluruh cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup utuh rangkaian 18 bab Jumlah Dua, Tiga, dan Empat Kuadrat. Sumber: Burton (2011) §13.2 &amp; §13.3; Grosswald (1985) Ch. 2.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan daftar klasifikasi tanpa mencocokkan total hitungan kelas terhadap total ukuran daftar.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). New York: McGraw-Hill. ISBN 978-0-07-338314-9. Khususnya Bab 13 (<em>Representation of Integers as Sums of Squares</em>, §13.1&ndash;§13.3).</li>
<li>Grosswald, E. (1985). <em>Representations of Integers as Sums of Squares</em>. New York: Springer-Verlag. ISBN 978-0-387-96126-2.</li>
<li>Ireland, K., &amp; Rosen, M. (1990). <em>A Classical Introduction to Modern Number Theory</em> (2nd ed.). New York: Springer. ISBN 978-1-4419-3094-1. Khususnya Bab 17 (<em>Diophantine Equations</em>, <em>Sums of Squares</em>).</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). New York: John Wiley &amp; Sons. ISBN 978-0-471-62546-9. Khususnya §6.2&ndash;§6.4.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Boston: Addison-Wesley / Pearson. ISBN 978-0-321-50031-1. Khususnya §13.3 (<em>Sums of Squares</em>) dan Bab 14 (<em>The Gaussian Integers</em>).</li>
</ol>
