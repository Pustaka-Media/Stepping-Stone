<h1>Teknik Olimpiade Bilangan: Faktorisasi, Modular, dan Konstruksi</h1>

<h2>Identitas dan Peta Buku</h2>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Rumpun:</strong> Teori Bilangan | <strong>Cabang:</strong> 08. Aplikasi, Metode Olimpiade, dan Masalah Terbuka | <strong>Berkas:</strong> Blueprint Buku 37.md</p>
<p><strong>Cakupan Struktur:</strong> 19 bab, 100 subbab (variasi 5–6 subbab per bab), tingkat pembaca: siswa menengah peminat olimpiade matematika dan mahasiswa tahap awal yang telah menguasai keterbagian dasar serta kongruensi elementer.</p>
<p><strong>Batas Cakupan:</strong> faktorisasi kreatif, argumen modular, invarian, serta konstruksi olimpiade; metode turun-tak-hingga lanjutannya menjadi milik Buku 23, teknik LTE serta pangkatnya menjadi milik Buku 36, logika pembuktian umumnya menjadi milik cabang Logika Matematika, dan kumpulan soal resmi menjadi milik cabang Aritmatika Buku 42.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Andreescu, T., Andrica, D., &amp; Feng, Z. (2007). <em>104 Number Theory Problems: From the Training of the USA IMO Team</em>. Birkh&auml;user. ISBN 978-0-8176-4527-4 (0-8176-4527-6).</li>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (ed. ke-7). McGraw-Hill. ISBN 978-0-07-338314-9 (0-07-338314-7). URL: https://www.mheducation.com/highered/product/elementary-number-theory-burton.html</li>
  <li>Larson, L. C. (1983). <em>Problem-Solving Through Problems</em>. Problem Books in Mathematics. Springer. ISBN 0-387-90803-X. URL: https://www.cambridge.org/core/journals/mathematical-gazette/article/problem-solving-through-problems-by-loren-c-larson-pp-332-3420-1983-isbn-038790803x-springer/E997A969F24A3F38B1C884CA2609E406</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (ed. ke-5). Wiley. ISBN 0-471-54600-3. URL: https://books.google.com/books/about/An_Introduction_to_the_Theory_of_Numbers.html?id=V52HIcKguJ4C</li>
</ul>

<h2>Daftar Bab Buku 37</h2>

<details>
<summary><h2>Bab 1: Prinsip Dasar Faktorisasi Kreatif dan Strategi Dekomposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi berpikir faktorisasi pada soal teori bilangan kompetitif: mengenali struktur perkalian tersembunyi, mengubah persamaan aditif menjadi hasil kali faktor bulat, serta memeriksa kelengkapan seluruh pasangan faktor positif maupun negatif. Batas bab berhenti pada prinsip dekomposisi umum; teknik SFFT dan Sophie Germain dibahas pada Bab 2, sedangkan argumen modular penyangkalan diserahkan ke Bab 6.</p>
  <details>
  <summary><h3>A. Mengenali struktur perkalian di balik persamaan aditif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A adalah mengenali struktur perkalian di balik persamaan aditif dalam kerangka prinsip dasar faktorisasi kreatif dan strategi dekomposisi. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memindai sebuah persamaan bulat untuk mengidentifikasi suku-suku yang dapat dikelompokkan menjadi hasil kali faktor bulat sehingga ruang solusi menciut menjadi berhingga.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan suku menurut variabel bersama; pendeteksian konstanta penyeimbang; perbedaan antara persamaan berhingga solusi dan tak berhingga; peran sifat keterbagian dalam Z.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat Z; faktor d yang habis membagi n; dekomposisi n = u * v dengan u, v bulat; himpunan pembagi D(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ulang seluruh suku variabel ke satu ruas. Ekstrak faktor bersama parsial pada dua suku pertama, lalu tambahkan konstanta penyeimbang di kedua ruas agar faktor yang sama muncul lagi. Daftarkan semua pasangan (u, v) dengan u * v = k dan uji syarat domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada xy - 3x - 2y = 5, tambahkan 6 ke kedua ruas sehingga (x - 2)(y - 3) = 11. Pasangan (u, v) di Z adalah (1, 11), (11, 1), (-1, -11), (-11, -1) yang menghasilkan (3, 14), (13, 6), (1, -8), (-9, 2). Latihan: tentukan semua pasangan bulat (x, y) yang memenuhi xy + 4x - 5y = 23.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup dekomposisi aljabar elementer di Z; faktorisasi bilangan bulat besar secara algoritmik dan aljabar Z[i] di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat dasar keterbagian di Z (Burton, 2011, Bab 2). Menjadi dasar bagi teknik SFFT di Bab 2 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pasangan faktor negatif (-u, -v) ketika soal meminta solusi bulat, bukan hanya bulat positif.</p>
  </details>
  <details>
  <summary><h3>B. Menambah dan mengurangkan suku penyeimbang secara sistematis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B adalah menambah dan mengurangkan suku penyeimbang secara sistematis dalam kerangka prinsip dasar faktorisasi kreatif dan strategi dekomposisi. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih suku penyeimbang monomial atau konstanta yang tepat ketika bentuk awal belum langsung dapat difaktorkan menjadi dua kurung.</p>
  <h4>Poin bahasan</h4><p>Penyeimbangan ruas dengan konstanta; penyeimbangan dengan suku tengah kuadrat; verifikasi ekuivalensi sebelum dan sesudah manipulasi; pemeriksaan solusi tambahan.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ekuivalen E1 &lt;=&gt; E2; suku penyeimbang c; koefisien utama a, b pada bentuk axy + bx + cy + d = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk axy + bx + cy = k dengan a != 0, kalikan kedua ruas dengan a sehingga menjadi (ax + c)(ay + b) = ak + bc. Selesaikan setiap pasangan faktor dari ak + bc lalu saring pasangan yang membuat x = (u - c)/a dan y = (v - b)/a bernilai bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan 2xy + 3x - 4y = 14. Kalikan 2: 4xy + 6x - 8y = 28, lalu tambahkan -12 sehingga (2x - 4)(2y + 3) = 16. Karena 2y + 3 selalu ganjil, faktor ganjil 16 hanya 1 dan -1, sehingga (2y + 3, 2x - 4) = (1, 16) atau (-1, -16), menghasilkan (x, y) = (10, -1) dan (-6, -2). Latihan: cari semua solusi bulat positif 3xy - 5x + 6y = 25.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas faktorisasi kuadrat dua variabel umum yang diskriminannya positif non-kuadrat (persamaan Pell).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A; menjadi landasan formal SFFT pada Bab 2 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan kedua ruas dengan koefisien a atau lupa menyaring hasil pecahan (u - c)/a.</p>
  </details>
  <details>
  <summary><h3>C. Memanfaatkan kendala paritas dan tanda untuk memangkas daftar faktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C adalah memanfaatkan kendala paritas dan tanda untuk memangkas daftar faktor dalam kerangka prinsip dasar faktorisasi kreatif dan strategi dekomposisi. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memangkas jumlah pasangan faktor yang perlu diuji secara drastis dengan memeriksa paritas, tanda positif/negatif, serta pengurutan u &lt;= v.</p>
  <h4>Poin bahasan</h4><p>Kaidah simetri pasangan faktor; kendala paritas dari selisih atau jumlah dua faktor; penggunaan asumsi tanpa mengurangi keumuman pada variabel simetris.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagi positif d | n; selisih v - u; syarat paritas u ≡ v (mod 2) bila u + v genap; urutan u &lt;= v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika diketahui u * v = n dan u + v atau v - u bernilai genap, maka u dan v wajib berparitas sama. Jika kedua faktor pasti positif dan urutan simetris berlaku, cukup uji pasangan dengan 1 &lt;= u &lt;= sqrt(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencari solusi bulat positif x^2 - y^2 = 84 memberi (x - y)(x + y) = 84 dengan kedua faktor positif, berparitas sama, dan x - y &lt; x + y. Faktorisasi 84 yang sepasang genap hanya (2, 42) dan (6, 14), memberi (x, y) = (22, 20) dan (10, 4). Latihan: cari semua solusi bulat positif x^2 - y^2 = 120.</p>
  <h4>Batas Cakupan</h4><p>Pemangkasan berlaku khusus pada himpunan faktor di Z; tidak menggantikan uji residu modulo p untuk p &gt;= 3 yang dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 1B; dipakai luas pada Bab 2 Subbab B dan Bab 3 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan x - y &lt; x + y pada bilangan bulat negatif, padahal y negatif membalik urutan tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga kelengkapan kasus saat membagi kedua ruas oleh faktor variabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D adalah menjaga kelengkapan kasus saat membagi kedua ruas oleh faktor variabel dalam kerangka prinsip dasar faktorisasi kreatif dan strategi dekomposisi. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan bahwa pembatalan faktor bersama f(x, y) pada kedua ruas tidak menghilangkan solusi khusus ketika f(x, y) = 0.</p>
  <h4>Poin bahasan</h4><p>Sifat domain integral Z (ab = ac berimplikasi a = 0 atau b = c); pemisahan kasus nol sebelum pencoretan; pencatatan solusi batas secara terpisah.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor persekutuan f(x, y); implikasi f * g = f * h &lt;=&gt; f = 0 atau g = h dalam Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membagi kedua ruas dengan f(x, y), selalu pecah menjadi Kasus 1: f(x, y) = 0 dan Kasus 2: f(x, y) != 0. Selesaikan Kasus 1 secara langsung, baru lakukan penyederhanaan pada Kasus 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persamaan x(x^2 - 4) = x(y + 1) di Z, memecah Kasus 1 (x = 0, y bebas) dan Kasus 2 (x != 0, y = x^2 - 5) mencegah hilangnya seluruh keluarga solusi (0, y). Latihan: selesaikan semua (x, y) bulat yang memenuhi (x - y)(x^2 + y) = (x - y)(2x + 3).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada sifat domain integral Z; tidak masuk ke ring dengan pembagi nol.</p>
  <h4>Keterkaitan</h4><p>Prasyarat aljabar dasar (Larson, 1983, Bab 1); menjadi aturan verifikasi wajib pada seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoret faktor variabel seperti x atau (x - y) tanpa memeriksa apakah faktor itu bisa bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kembali solusi ke persamaan awal dan domain soal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E adalah memeriksa kembali solusi ke persamaan awal dan domain soal dalam kerangka prinsip dasar faktorisasi kreatif dan strategi dekomposisi. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun protokol audit akhir setelah memperoleh daftar kandidat solusi dari faktorisasi agar tidak ada solusi palsu yang lolos maupun solusi sah yang tertinggal.</p>
  <h4>Poin bahasan</h4><p>Substitusi balik tiap kandidat; penyaringan domain (asli, cacah, bulat, prima); deteksi duplikasi akibat permutasi variabel; penulisan himpunan solusi akhir.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain N, Z_+, Z; himpunan kandidat S_kand dan himpunan solusi sah S.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh kandidat tanpa membuang terlalu dini. 2. Uji setiap kandidat ke persamaan asli. 3. Pastikan domain (misalnya x, y &gt;= 1 atau x prima) terpenuhi. 4. Urutkan dan nyatakan jumlah total solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari (2x - 1)(y + 2) = 15 dengan x, y bulat positif, faktor (1, 15), (3, 5), (5, 3), (15, 1) memberi kandidat (1, 13), (2, 3), (3, 1), (8, -1). Setelah uji domain, (8, -1) gugur sehingga tersisa 3 solusi. Latihan: periksa apakah ada solusi bulat positif pada (x + 1)(2y - 3) = 18.</p>
  <h4>Batas Cakupan</h4><p>Protokol pemeriksaan terbatas pada verifikasi aljabar; pembuktian ketunggalan atau ketiadaan solusi menggunakan modular dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 (Andreescu dkk., 2007, Pengantar); dirujuk pada kajian kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerima kandidat dengan y = 0 ketika soal mendefinisikan bilangan bulat positif (y &gt;= 1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Faktorisasi Bentuk Aljabar, SFFT, dan Identitas Sophie Germain</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas secara mendalam tiga senjata faktorisasi olimpiade yang paling sering muncul: Simon's Favorite Factoring Trick (SFFT), pelengkapan kuadrat untuk menyusun selisih dua kuadrat, serta identitas Sophie Germain beserta generalisasinya. Selisih pangkat n dan bentuk siklotomik dibahas pada Bab 3.</p>
  <details>
  <summary><h3>A. Simon's Favorite Factoring Trick (SFFT) satu dan dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A adalah simon's favorite factoring trick (sfft) satu dan dua variabel dalam kerangka faktorisasi bentuk aljabar, sfft, dan identitas sophie germain. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfaktorkan bentuk bilinear axy + bx + cy + d beserta varian pecahan 1/x + 1/y = 1/n secara cepat menggunakan SFFT.</p>
  <h4>Poin bahasan</h4><p>Transformasi persamaan pecahan satuan ke bentuk bilinear; sifat jumlah pembagi n^2 pada 1/x + 1/y = 1/n; perluasan ke tiga suku dengan satu variabel terkunci.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk axy + bx + cy = d; identitas 1/x + 1/y = 1/n &lt;=&gt; (x - n)(y - n) = n^2 untuk x, y, n != 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah 1/x + 1/y = 1/n dengan mengalikan nxy sehingga menjadi n(x + y) = xy, lalu pindahkan ke satu ruas dan tambahkan n^2 untuk memperoleh (x - n)(y - n) = n^2. Banyaknya pasangan bulat positif (x, y) sama dengan banyaknya pembagi positif dari n^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 1/x + 1/y = 1/6 dengan x, y bulat positif, (x - 6)(y - 6) = 36 = 2^2 * 3^2. Jumlah pembagi positif 36 adalah (2+1)(2+1) = 9, sehingga ada 9 pasangan terurut (x, y) (atau 5 pasangan tak terurut). Latihan: hitung banyak pasangan bulat positif (x, y) untuk 1/x + 1/y = 1/12.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan pecahan Mesir tiga suku 1/x + 1/y + 1/z = 1/n kecuali diselesaikan lewat bounding di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Membangun langsung dari Bab 1 Subbab B (Andreescu dkk., 2007, Bab 1.1); dipakai kembali pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung faktor negatif pada (x - n)(y - n) = n^2 untuk solusi positif tanpa memeriksa syarat x - n &gt; -n (yang hanya memungkinkan pasangan negatif (-n, -n) namun menghasilkan x = y = 0, tidak sah).</p>
  </details>
  <details>
  <summary><h3>B. Melengkapi kuadrat untuk membentuk selisih dua kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B adalah melengkapi kuadrat untuk membentuk selisih dua kuadrat dalam kerangka faktorisasi bentuk aljabar, sfft, dan identitas sophie germain. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodifikasi polinomial kuadratik seperti n^2 + bn + c menjadi bentuk (n + k)^2 - r sehingga persoalan beralih ke faktorisasi r.</p>
  <h4>Poin bahasan</h4><p>Teknik melengkapi kuadrat; kasus koefisien n^2 bukan kuadrat sempurna lewat perkalian 4a; penentuan seluruh nilai bulat n agar ekspresi kuadratik menjadi kuadrat sempurna.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk ax^2 + bx + c = y^2; diskriminan Delta = b^2 - 4a(c - y^2); transformasi (2ax + b)^2 - 4ay^2 = b^2 - 4ac.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari semua n bulat agar n^2 + 6n + 20 = k^2, lengkapi kuadrat menjadi (n + 3)^2 + 11 = k^2 sehingga (k - n - 3)(k + n + 3) = 11. Karena 11 prima, seluruh nilai k dan n diperoleh dari 4 pasangan faktor 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari (k - n - 3)(k + n + 3) = 11 dengan k &gt;= 0, pasangan (1, 11) memberi k = 6, n = 2; pasangan (-11, -1) memberi k = -6 (ditolak) atau selisih memberi n = 2; pasangan (-1, -11) memberi k = -6; dari k = 6 juga diperoleh n + 3 = 5 atau -5, yakni n = 2 dan n = -8. Cek: 2^2 + 12 + 20 = 36 = 6^2, (-8)^2 - 48 + 20 = 36 = 6^2. Latihan: cari semua bulat n sehingga n^2 + 5n + 13 adalah kuadrat sempurna.</p>
  <h4>Batas Cakupan</h4><p>Jika koefisien utama dan koefisien y^2 keduanya bertanda sama dengan tanda positif, metode yang dipakai adalah apitan kuadrat (Bab 5), bukan selisih dua kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menggunakan pemangkasan paritas Bab 1 Subbab C; dirujuk pada Bab 5 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan solusi n negatif ketika soal mengizinkan seluruh bilangan bulat n di Z.</p>
  </details>
  <details>
  <summary><h3>C. Identitas Sophie Germain dan pembuktian bilangan komposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C adalah identitas sophie germain dan pembuktian bilangan komposit dalam kerangka faktorisasi bentuk aljabar, sfft, dan identitas sophie germain. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali dan menerapkan identitas a^4 + 4b^4 = (a^2 + 2b^2 - 2ab)(a^2 + 2b^2 + 2ab) untuk membuktikan keprimaan tunggal atau sifat komposit suatu barisan.</p>
  <h4>Poin bahasan</h4><p>Penurunan identitas Sophie Germain melalui penambahan dan pengurangan 4a^2 b^2; uji keprimaan untuk n^4 + 4; perluasan ke bentuk 4k^4 + m^4 dan n^4 + 4^(2j+1).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas a^4 + 4b^4 = ((a - b)^2 + b^2)((a + b)^2 + b^2); syarat faktor &gt; 1 agar hasil kali komposit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis ulang bentuk target ke dalam a^4 + 4b^4 (perhatikan eksponen 4k + 1 pada basis 4). 2. Terapkan identitas. 3. Buktikan bahwa faktor terkecil (a - b)^2 + b^2 &gt; 1 untuk seluruh domain yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan 545^4 + 4^545 komposit. Karena 545 ganjil, 4^545 = 4 * 4^544 = 4 * (4^136)^4. Dengan a = 545 dan b = 4^136, identitas Sophie Germain memfaktorkannya menjadi dua bilangan bulat yang masing-masing jauh lebih besar dari 1. Latihan: tentukan semua bilangan asli n sehingga n^4 + 4 bernilai prima (jawaban tunggal n = 1, hasil 5).</p>
  <h4>Batas Cakupan</h4><p>Identitas Sophie Germain hanya berlaku bila rasio suku memiliki koefisien 4 kali pangkat empat; untuk pangkat enam atau pangkat ganjil gunakan Bab 3.</p>
  <h4>Keterkaitan</h4><p>Merujuk pada literatur olimpiade (Andreescu dkk., 2007, Bab 1.2); berkaitan erat dengan Bab 15 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan a^4 + 4b^4 komposit tanpa membuktikan secara eksplisit bahwa kedua faktornya lebih besar dari 1 (kasus gagal: a = 1, b = 1 memberi 1^4 + 4 = 5 prima).</p>
  </details>
  <details>
  <summary><h3>D. Varian lanjutan identitas Sophie Germain (bentuk x^4 + x^2 + 1 dan serupa)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D adalah varian lanjutan identitas sophie germain (bentuk x^4 + x^2 + 1 dan serupa) dalam kerangka faktorisasi bentuk aljabar, sfft, dan identitas sophie germain. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfaktorkan bentuk bikudratik x^4 + x^2 + 1 dan x^4 + 4x^2 + 16 melalui penambahan suku kuadrat tengah.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi x^4 + x^2 + 1 = (x^2 + x + 1)(x^2 - x + 1); faktorisasi x^4 + a^2 x^2 + a^4; iterasi pembagian faktorisasi pada x^(2^k) + x^(2^(k-1)) + 1.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas x^4 + a^2 x^2 + a^4 = (x^2 + ax + a^2)(x^2 - ax + a^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan dan kurangkan a^2 x^2 sehingga menjadi (x^2 + a^2)^2 - (ax)^2, lalu pecah sebagai selisih dua kuadrat. Periksa apakah faktor yang dihasilkan masih dapat difaktorkan lagi bila x adalah kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 10, n^4 + n^2 + 1 = 10101 = (100 + 10 + 1)(100 - 10 + 1) = 111 * 91. Perhatikan kedua faktor &gt; 1 untuk setiap n &gt;= 2. Latihan: buktikan tidak ada bilangan bulat n &gt;= 2 yang membuat n^4 + n^2 + 1 bernilai prima, dan faktorkan 2^8 + 2^4 + 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani bentuk bikuadratik berkoefisien positif; faktorisasi polinomial atas Q secara umum (kriteria Eisenstein) bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 2C; menjembatani faktor siklotomik di Bab 3 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek kasus n = 1 (yang menghasilkan 3, prima) saat mengklaim n^4 + n^2 + 1 selalu komposit.</p>
  </details>
  <details>
  <summary><h3>E. Faktorisasi dengan mengubah pangkat menjadi faktor selisih atau jumlah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E adalah faktorisasi dengan mengubah pangkat menjadi faktor selisih atau jumlah dalam kerangka faktorisasi bentuk aljabar, sfft, dan identitas sophie germain. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memecah bentuk seperti ab + a + b + 1 dan variasi tiga variabel abc + ab + bc + ca + a + b + c + 1 menjadi hasil kali binomial.</p>
  <h4>Poin bahasan</h4><p>Identitas (a + 1)(b + 1) dan perluasannya ke 3 dan k variabel; penerapan pada masalah papan tulis (mengganti a, b dengan a + b + ab).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas multivariabel prod_{i=1}^k (x_i + 1) - 1; asosiasi operasi a * b = a + b + ab dengan perkalian biasa pada x_i + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah soal memuat operasi x, y -&gt; xy + x + y, geser setiap elemen menjadi z = x + 1 sehingga operasi berubah menjadi perkalian biasa z_1 * z_2. Hasil akhir selalu invarian terhadap urutan penggabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pada papan tertulis 1, 2, 3 dan setiap langkah mengganti dua angka a, b dengan a + b + ab, maka hasil akhir selalu (1+1)(2+1)(3+1) - 1 = 24 - 1 = 23. Latihan: tentukan nilai akhir bila dimulai dari 1/2, 1/3, 1/4, ..., 1/10 dengan operasi a + b + ab.</p>
  <h4>Batas Cakupan</h4><p>Contoh invarian penuh dibahas pada Bab 13; subbab ini berfokus pada trik aljabar faktorisasi penggeseran (+1).</p>
  <h4>Keterkaitan</h4><p>Dasar dari Bab 1 Subbab A; terhubung langsung ke invarian perkalian Bab 13 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan 1 kembali setelah menghitung hasil kali seluruh (x_i + 1).</p>
  </details>
  <details>
  <summary><h3>F. Mengenali faktorisasi parsial dan pemecahan konstanta strategis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2F adalah mengenali faktorisasi parsial dan pemecahan konstanta strategis dalam kerangka faktorisasi bentuk aljabar, sfft, dan identitas sophie germain. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfaktorkan ekspresi yang tampak tidak simetris dengan memecah sebuah konstanta atau suku linear menjadi dua bagian yang membuka faktor bersama.</p>
  <h4>Poin bahasan</h4><p>Strategi uji akar rasional pada variabel utama; penulisan konstanta sebagai selisih dua bilangan (misal 7 = 8 - 1); pemanfaatan substitusi variabel pembantu u = x + y.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial P(x) dengan akar r =&gt; (x - r) | P(x); koefisien pembentuk faktor linear (ax - b).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu variabel utama dan pandang variabel lain sebagai konstanta. 2. Uji substitusi sederhana (seperti x = 1, -1, y, -y) untuk mendeteksi faktor linear. 3. Bagi polinomial dengan faktor tersebut untuk menemukan faktor sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x^3 + y^3 + 3xy - 1, substitusi x + y = 1 menghasilkan 1 - 3xy + 3xy - 1 = 0, sehingga (x + y - 1) pasti faktor. Hasil bagi menghasilkan (x + y - 1)(x^2 + y^2 + 1 - xy + x + y). Latihan: faktorkan x^2 - y^2 + 2x + 4y - 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma faktorisasi polinomial multivariabel di atas lapangan hingga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 2A-2E; menjadi jembatan menuju identitas simetris pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyerah saat melihat tiga suku berbeda derajat sebelum mencoba uji substitusi sederhana seperti x = -y atau x + y = 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Selisih Pangkat, Penjumlahan Pangkat Ganjil, dan Faktor Siklotomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas faktorisasi pangkat ke-n sebagai alat utama pembuktian keterbagian dan keprimaan bilangan berbentuk a^n ± b^n. Sifat pangkat tinggi lanjutan seperti Lifting the Exponent (LTE) dan ordo bilangan tidak dibahas di sini karena merupakan cakupan Buku 36.</p>
  <details>
  <summary><h3>A. Identitas selisih dua pangkat ke-n (a^n - b^n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A adalah identitas selisih dua pangkat ke-n (a^n - b^n) dalam kerangka selisih pangkat, penjumlahan pangkat ganjil, dan faktor siklotomik. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menurunkan dan menerapkan keterbagian (a - b) | (a^n - b^n) serta perluasannya untuk pembagi d | n.</p>
  <h4>Poin bahasan</h4><p>Identitas deret geometri hingga; sifat (a^d - b^d) | (a^n - b^n) bila d | n; akibat pada bilangan Mersenne M_n = 2^n - 1 (n komposit = lebih besar dari M_n komposit).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>a^n - b^n = (a - b)(a^(n-1) + a^(n-2)b + ... + b^(n-1)); untuk n &gt;= 1, a, b bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah eksponen n komposit (n = d * k dengan d, k &gt; 1). 2. Tulis ulang a^n - b^n = (a^d)^k - (b^d)^k. 3. Faktorkan (a^d - b^d) dan tunjukkan kedua faktor &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2^12 - 1 habis dibagi 2^1 - 1 = 1, 2^2 - 1 = 3, 2^3 - 1 = 7, 2^4 - 1 = 15, dan 2^6 - 1 = 63. Secara khusus gcd(a^m - 1, a^n - 1) = a^(gcd(m,n)) - 1; contoh gcd(2^12 - 1, 2^8 - 1) = 2^4 - 1 = 15. Latihan: buktikan bahwa jika 2^n - 1 prima maka n wajib prima.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji Lucas-Lehmer untuk keprimaan Mersenne maupun valuasi LTE (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Rujukan klasik (Burton, 2011, Bab 11.3; Niven dkk., 1991, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira kebalikan teorema Mersenne berlaku (contoh penyangkal: n = 11 prima, namun 2^11 - 1 = 2047 = 23 * 89 komposit).</p>
  </details>
  <details>
  <summary><h3>B. Identitas penjumlahan dua pangkat ganjil (a^n + b^n)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B adalah identitas penjumlahan dua pangkat ganjil (a^n + b^n) dalam kerangka selisih pangkat, penjumlahan pangkat ganjil, dan faktor siklotomik. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan (a + b) | (a^n + b^n) untuk n ganjil serta menggunakannya untuk menunjukkan syarat eksponen bilangan Fermat.</p>
  <h4>Poin bahasan</h4><p>Deret tanda berselang pada n ganjil; syarat F_k = 2^n + 1 prima = lebih besar dari n wajib perpangkatan dari 2; ketiadaan faktorisasi serupa untuk n = 2^k.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>a^n + b^n = (a + b)(a^(n-1) - a^(n-2)b + ... + b^(n-1)) untuk n ganjil &gt;= 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah a^n + 1 dapat difaktorkan, faktorkan n = 2^k * m dengan m ganjil. Jika m &gt; 1, tulis a^n + 1 = (a^(2^k))^m + 1 lalu ekstrak faktor (a^(2^k) + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan 2^30 + 1 komposit. Tulis 30 = 2 * 15, sehingga 2^30 + 1 = (2^2)^15 + 1 = 4^15 + 1 habis dibagi 4 + 1 = 5 (dan juga 2^6 + 1 = 65 serta 2^10 + 1 = 1025). Latihan: buktikan jika 3^n + 2^n prima dengan n &gt;= 2, maka n tidak boleh punya faktor prima ganjil.</p>
  <h4>Batas Cakupan</h4><p>Faktorisasi khusus F_5 = 2^32 + 1 oleh Euler (pembagi 641) tidak dibahas lewat identitas pangkat ganjil melainkan pembuktian modular (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 3A; digunakan pada Bab 15 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan (a + b) | (a^n + b^n) pada n genap (contoh salah: 2^2 + 1 = 5 tidak habis dibagi 2 + 1 = 3).</p>
  </details>
  <details>
  <summary><h3>C. Faktorisasi siklotomik elementer Phi_n(x) untuk olimpiade</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C adalah faktorisasi siklotomik elementer phi_n(x) untuk olimpiade dalam kerangka selisih pangkat, penjumlahan pangkat ganjil, dan faktor siklotomik. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memecah x^n - 1 menjadi faktor-faktor tak tereduksi dasar seperti Phi_1, Phi_2, Phi_3, Phi_4, Phi_6, Phi_12 tanpa memakai teori Galois.</p>
  <h4>Poin bahasan</h4><p>Definisi rekursif x^n - 1 = prod_{d|n} Phi_d(x); bentuk eksplisit Phi_p(x) = x^(p-1) + ... + 1; Phi_6(x) = x^2 - x + 1 dan Phi_12(x) = x^4 - x^2 + 1.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial siklotomik ke-n Phi_n(x) berderajat phi(n); identitas Phi_{p^k}(x) = Phi_p(x^(p^(k-1))).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memfaktorkan x^12 - 1, daftarkan semua pembagi 12 (1, 2, 3, 4, 6, 12), lalu hitung secara bertahap: Phi_1 = x-1, Phi_2 = x+1, Phi_3 = x^2+x+1, Phi_4 = x^2+1, Phi_6 = x^2-x+1, dan Phi_12 = x^4 - x^2 + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: substitusi x = 2 pada x^12 - 1 = 4095 menghasilkan Phi_1(2)=1, Phi_2(2)=3, Phi_3(2)=7, Phi_4(2)=5, Phi_6(2)=3, Phi_12(2)=13; hasil kali 1*3*7*5*3*13 = 4095. Latihan: faktorkan 3^6 - 1 menggunakan faktor siklotomik dan periksa nilainya (= 728).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketaktereduksian Phi_n(x) atas Q dan sifat pembagi prima primitif (Teorema Zsigmondy) berada di luar cakupan bab ini (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep fungsi phi (Buku 10) dan memperdalam Subbab 3A-3B.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan faktorisasi x^n - 1 menjadi hasil kali Phi_d tanpa memeriksa apakah faktor tersebut sudah dikurangi pembagi yang berulang.</p>
  </details>
  <details>
  <summary><h3>D. Identitas FPB pada barisan a^m - b^m</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D adalah identitas fpb pada barisan a^m - b^m dalam kerangka selisih pangkat, penjumlahan pangkat ganjil, dan faktor siklotomik. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan algoritma Euclidean langsung pada eksponen untuk membuktikan gcd(a^m - 1, a^n - 1) = a^(gcd(m,n)) - 1.</p>
  <h4>Poin bahasan</h4><p>Bukti langkah reduksi eksponen a^m - 1 ≡ a^(m mod n) - 1 (mod a^n - 1); perluasan ke gcd(a^m - b^m, a^n - b^n) saat gcd(a, b) = 1.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>gcd(a^m - 1, a^n - 1) = a^(gcd(m, n)) - 1 untuk a &gt;= 2, m, n &gt;= 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika m = qn + r dengan 0 &lt;= r &lt; n, tulis a^m - 1 = a^r (a^(qn) - 1) + (a^r - 1). Karena (a^n - 1) | (a^(qn) - 1), diperoleh gcd(a^m - 1, a^n - 1) = gcd(a^n - 1, a^r - 1). Ulangi seperti algoritma Euclidean.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung gcd(3^15 - 1, 3^10 - 1). Karena gcd(15, 10) = 5, nilainya tepat 3^5 - 1 = 242. Latihan: buktikan gcd(2^21 - 1, 2^14 - 1) = 127 dan periksa kasus a = 3 pada gcd(a^9 - 1, a^6 - 1).</p>
  <h4>Batas Cakupan</h4><p>Variasi tanda plus seperti gcd(a^m + 1, a^n + 1) mensyaratkan pemisahan kasus paritas m/gcd(m,n) dan n/gcd(m,n).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: algoritma Euclidean (Burton, 2011, Bab 2.4). Dipakai pada konstruksi barisan koprima di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan gcd(a^m + 1, a^n + 1) = a^(gcd(m,n)) + 1 secara membabi buta (contoh salah: gcd(2^4 + 1, 2^2 + 1) = gcd(17, 5) = 1 != 5).</p>
  </details>
  <details>
  <summary><h3>E. Strategi mereduksi persamaan eksponensial ke faktor selisih pangkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E adalah strategi mereduksi persamaan eksponensial ke faktor selisih pangkat dalam kerangka selisih pangkat, penjumlahan pangkat ganjil, dan faktor siklotomik. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memindahkan suku pangkat ke satu ruas sehingga faktorisasi a^k - 1 atau a^k + 1 segera memunculkan syarat pembagi eksponen.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan 2^a - 2^b = 2^b (2^(a-b) - 1); perbandingan faktor ganjil dan pangkat dua; penyelesaian persamaan Catalan sederhana seperti 3^x - 2^y = 1 (dengan paritas dan modular).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen positif a &gt;= b; faktorisasi 2^b * (ganjil) saat memisahkan bagian genap dan ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada a^x - a^y = b^z - b^w, anggap x &gt;= y dan faktorkan a^y (a^(x-y) - 1). Bandingkan valuasi prima kecil di kedua ruas untuk mengunci nilai y dan x - y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan 2^x - 2^y = 2016 dengan x &gt; y &gt;= 0. Faktorkan 2^y (2^(x-y) - 1) = 2016 = 32 * 63 = 2^5 * (2^6 - 1). Dari ketunggalan bagian genap dan ganjil diperoleh y = 5 dan x - y = 6, sehingga x = 11. Latihan: selesaikan 3^x - 3^y = 2106.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemisahan faktor langsung; kasus umum yang memerlukan LTE atau ordo diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3; terhubung ke Bab 10 Subbab B (valuasi 2-adik).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan x = y saat soal mengizinkan ruas kanan bernilai nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Faktorisasi Polinomial Simetris dan Trik Substitusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas identitas aljabar simetris dua dan tiga variabel yang kerap menyamar sebagai soal keterbagian atau persamaan Diophantine. Pembahasan terpusat pada identitas Gauss a^3+b^3+c^3-3abc, polinomial simetris elementer, dan substitusi penyingkap faktor.</p>
  <details>
  <summary><h3>A. Identitas Gauss a^3 + b^3 + c^3 - 3abc dan akibat ketaksamaannya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A adalah identitas gauss a^3 + b^3 + c^3 - 3abc dan akibat ketaksamaannya dalam kerangka faktorisasi polinomial simetris dan trik substitusi. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfaktorkan a^3 + b^3 + c^3 - 3abc serta memanfaatkan bentuk jumlah kuadrat pada faktor keduanya untuk menyimpulkan a + b + c = 0 atau a = b = c.</p>
  <h4>Poin bahasan</h4><p>Bukti faktorisasi Gauss; bentuk non-negatif 1/2 * ((a-b)^2 + (b-c)^2 + (c-a)^2); akibat jika a^3 + b^3 + c^3 = 3abc di R atau Z.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) = 1/2 (a + b + c)((a-b)^2 + (b-c)^2 + (c-a)^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan ke bentuk a^3 + b^3 + c^3 - 3abc = k. Jika k = 0, langsung simpulkan a + b + c = 0 atau a = b = c. Jika k != 0 dan prima/kecil, faktorkan k menjadi s * t dengan s = a + b + c dan t &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari semua bulat positif (x, y, z) sehingga x^3 + y^3 + z^3 - 3xyz = 3. Karena s = x + y + z &gt;= 3 dan t &gt;= 0, satu-satunya faktorisasi 3 dengan s &gt;= 3 adalah (s, t) = (3, 1). Dari s = 3, (x, y, z) = (1, 1, 1) memberi t = 0 (gugur), sedangkan permutasi (1, 1, 2) memberi s = 4 (gugur); jadi tidak ada solusi bulat positif! Cek (0, 1, 2): 0+1+8-0=9; (0, 0, 1): 1; (1, 1, 0): 2. Latihan: cari semua bulat non-negatif (x, y, z) untuk x^3 + y^3 + z^3 - 3xyz = 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk eksponen kubik tiga variabel; tidak digeneralisasi ke teorema AM-GM penuh.</p>
  <h4>Keterkaitan</h4><p>Rujukan strategi problem-solving (Larson, 1983, Bab 5); dipakai pada kasus non-negatif Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat a + b + c = 0 ketika a, b, c diizinkan bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Polinomial simetris elementer e_1, e_2, e_3 sebagai substitusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B adalah polinomial simetris elementer e_1, e_2, e_3 sebagai substitusi dalam kerangka faktorisasi polinomial simetris dan trik substitusi. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mereduksi persamaan simetris tiga variabel menjadi persamaan sederhana dalam e_1 = x + y + z, e_2 = xy + yz + zx, dan e_3 = xyz.</p>
  <h4>Poin bahasan</h4><p>Ekspresi x^2 + y^2 + z^2 = e_1^2 - 2e_2; ekspresi x^3 + y^3 + z^3 = e_1^3 - 3e_1 e_2 + 3e_3; identitas (x+y)(y+z)(z+x) = e_1 e_2 - e_3.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>e_1 = x + y + z, e_2 = xy + yz + zx, e_3 = xyz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan simetris terhadap seluruh permutasi (x, y, z). 2. Ganti setiap jumlah pangkat dengan e_1, e_2, e_3. 3. Manfaatkan sifat keterbagian atau ketaksamaan e_1^2 &gt;= 3e_2 untuk mengunci nilai e_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x + y + z = 0, maka x^3 + y^3 + z^3 = 3xyz dan (x + y)(y + z)(z + x) = -xyz. Selain itu x^2 + y^2 + z^2 = -2e_2 selalu genap bila x, y, z bulat. Latihan: buktikan bahwa jika x, y, z bulat dan x + y + z = 0, maka x^3 + y^3 + z^3 habis dibagi 3.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada 2 dan 3 variabel dengan derajat maksimum 3–4 (identitas Newton tingkat tinggi tidak diperlukan).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4A; terhubung ke konstruksi identitas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada identitas (x+y)(y+z)(z+x) = e_1 e_2 - e_3 (sering tertukar menjadi + e_3).</p>
  </details>
  <details>
  <summary><h3>C. Faktorisasi bentuk siklik (a-b)(b-c)(c-a) dengan substitusi akar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C adalah faktorisasi bentuk siklik (a-b)(b-c)(c-a) dengan substitusi akar dalam kerangka faktorisasi polinomial simetris dan trik substitusi. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan keterbagian suatu ekspresi antisimetris oleh (a - b)(b - c)(c - a) melalui teorema faktor pada variabel satu per satu.</p>
  <h4>Poin bahasan</h4><p>Deteksi sifat antisimetris (bertukar dua variabel membalik tanda); uji P(a, a, c) = 0; penentuan faktor sisa simetris berderajat rendah.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial antisimetris: P(b, a, c) = -P(a, b, c); faktor dasar Delta = (a - b)(b - c)(c - a).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan a = b untuk membuktikan (a - b) membagi P. 2. Karena siklik, (b - c) dan (c - a) juga membagi P. 3. Bandingkan derajat total P dengan derajat 3 milik Delta untuk menebak faktor sisa (konstanta atau c*(a+b+c)). 4. Uji satu titik numerik untuk mengunci konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: faktorkan a^2(b - c) + b^2(c - a) + c^2(a - b). Substitusi a = b memberi 0; karena derajat total 3, ekspresi = k(a - b)(b - c)(c - a). Substitusi (a, b, c) = (2, 1, 0): kiri = 4(1) + 1(-2) + 0 = 2, kanan = k(1)(1)(-2) = -2k, jadi k = -1. Latihan: faktorkan a^3(b - c) + b^3(c - a) + c^3(a - b).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup polinomial homogen berderajat &lt;= 5; tidak membahas determinan Vandermonde ukuran n umum.</p>
  <h4>Keterkaitan</h4><p>Menggunakan uji akar pada Bab 2 Subbab F (Larson, 1983, Bab 5.2).</p>
  <h4>Kesalahan umum</h4><p>Keliru menentukan tanda konstanta k karena tergesa-gesa saat substitusi nilai uji.</p>
  </details>
  <details>
  <summary><h3>D. Substitusi simetris u = x + y dan v = xy pada dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D adalah substitusi simetris u = x + y dan v = xy pada dua variabel dalam kerangka faktorisasi polinomial simetris dan trik substitusi. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengubah persamaan dua variabel simetris berderajat tinggi menjadi sistem dalam (u, v) dengan syarat diskriminan u^2 - 4v merupakan kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Transformasi x^n + y^n ke dalam u, v; syarat keberadaan x, y bulat yaitu u^2 - 4v = d^2; pengurutan ukuran v paling besar u^2/4.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>u = x + y, v = xy; akar kuadratik t^2 - ut + v = 0 dengan Delta = u^2 - 4v.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan persamaan dalam u dan v. 2. Cari pasangan (u, v) bulat yang memenuhi persamaan dan ketaksamaan u^2 &gt;= 4v. 3. Periksa pasangan mana yang membuat u^2 - 4v berupa kuadrat sempurna di Z. 4. Hitung x, y = (u ± d)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x^2 + y^2 + xy = 7 di Z, tulis u^2 - v = 7 sehingga v = u^2 - 7. Syarat u^2 - 4v &gt;= 0 memberi u^2 - 4(u^2 - 7) &gt;= 0 &lt;=&gt; 3u^2 &lt;= 28 &lt;=&gt; |u| &lt;= 3. Uji u in {-3, -2, -1, 0, 1, 2, 3}: nilai (u, v, Delta) memberi Delta = 28 - 3u^2 yang kuadrat sempurna hanya pada u = ±2 (Delta = 16, v = -3) dan u = ±3 (Delta = 1, v = 2). Latihan: temukan seluruh pasangan bulat (x, y) dari hasil tersebut (6 pasangan).</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan derajat &gt; 4 atau asimetris, substitusi (u, v) tidak berlaku dan harus beralih ke Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 4B; menjadi jembatan langsung ke teknik diskriminan di Bab 5 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah d = sqrt(u^2 - 4v) dan u memiliki paritas sama (walau otomatis sama karena d^2 ≡ u^2 mod 4).</p>
  </details>
  <details>
  <summary><h3>E. Rekursi sederhana untuk pangkat simetris x^n + y^n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E adalah rekursi sederhana untuk pangkat simetris x^n + y^n dalam kerangka faktorisasi polinomial simetris dan trik substitusi. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung dan membuktikan sifat keterbagian barisan S_n = x^n + y^n menggunakan relasi rekursi S_n = u S_{n-1} - v S_{n-2}.</p>
  <h4>Poin bahasan</h4><p>Penurunan rekursi dari persamaan kuadrat t^2 - ut + v = 0; pembuktian S_n bulat untuk seluruh n bila u, v bulat walau x, y irasional; keterkaitan dengan barisan Lucas.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>S_n = x^n + y^n; S_0 = 2, S_1 = u; S_n = u S_{n-1} - v S_{n-2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bentuk u = x + y dan v = xy dan pastikan keduanya bilangan bulat. 2. Gunakan induksi kuat untuk membuktikan S_n bulat untuk setiap n &gt;= 0. 3. Manfaatkan sifat kongruensi atau paritas rekursi untuk membuktikan keterbagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk x = 2 + sqrt(3) dan y = 2 - sqrt(3), diperoleh u = 4, v = 1 sehingga S_n = 4 S_{n-1} - S_{n-2} dengan S_0 = 2, S_1 = 4, S_2 = 14, S_3 = 52. Ini membuktikan (2 + sqrt(3))^n + (2 - sqrt(3))^n selalu bilangan bulat genap. Latihan: hitung nilai S_4 dan buktikan bahwa untuk n &gt;= 1 nilainya selalu habis dibagi 2.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada rekursi orde 2 untuk pembuktian bulat/keterbagian; teori fungsi pembangkit penuh merupakan cakupan cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Subbab 4D; terhubung dengan analisis modular periodik di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Salah menginisialisasi S_0 = 1 alih-alih S_0 = x^0 + y^0 = 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Ketaksamaan Pembagian, Apitan Ukuran, dan Reduksi Kasus Berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menggabungkan estimasi ukuran dengan sifat keutuhan bilangan bulat: ketika suatu ekspresi tidak dapat difaktorkan tepat, mengapitnya di antara dua bilangan bulat berurutan (terutama dua kuadrat atau dua kubik berurutan) langsung memaksa satu atau beberapa persamaan tepat.</p>
  <details>
  <summary><h3>A. Prinsip tidak adanya bilangan bulat di antara dua bilangan berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A adalah prinsip tidak adanya bilangan bulat di antara dua bilangan berurutan dalam kerangka ketaksamaan pembagian, apitan ukuran, dan reduksi kasus berhingga. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan tidak adanya solusi bulat dengan mengapit suatu kuantitas bulat strictly di antara k dan k + 1.</p>
  <h4>Poin bahasan</h4><p>Argumen celah bilangan bulat; pemanfaatan 0 kurang dari x kurang dari 1 mustahil di Z; pengubahan pertaksamaan lemah menjadi ketat pada bilangan bulat.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika m, k bulat dan k &lt; m &lt; k + 1, maka himpunan solusi kosong. Ekuivalensi m &gt; k &lt;=&gt; m &gt;= k + 1 di Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan batas bawah ketat m &gt; k. 2. Buktikan batas atas ketat m &lt; k + 1. 3. Simpulkan kontradiksi langsung karena m bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 + 3x + 2 = y^2 tidak punya solusi bulat positif. Tulis (x + 1)^2 = x^2 + 2x + 1 &lt; x^2 + 3x + 2 &lt; x^2 + 4x + 4 = (x + 2)^2 untuk setiap x &gt;= 1. Karena terletak ketat di antara dua kuadrat berurutan, x^2 + 3x + 2 tak pernah kuadrat sempurna untuk x &gt;= 1. Latihan: periksa apakah x^2 + 5x + 7 bisa menjadi kuadrat sempurna untuk x bulat positif.</p>
  <h4>Batas Cakupan</h4><p>Metode apitan hanya meniadakan solusi pada rentang asimtotik tertentu; nilai kecil di luar rentang apitan tetap wajib diuji manual satu per satu.</p>
  <h4>Keterkaitan</h4><p>Rujukan klasik (Andreescu dkk., 2007, Bab 1.3; Larson, 1983, Bab 3.3).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus kecil (misal x = 0 atau x negatif) tempat ketaksamaan apitan belum berlaku.</p>
  </details>
  <details>
  <summary><h3>B. Mengapit ekspresi di antara dua kuadrat atau kubik berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B adalah mengapit ekspresi di antara dua kuadrat atau kubik berurutan dalam kerangka ketaksamaan pembagian, apitan ukuran, dan reduksi kasus berhingga. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan persamaan Diophantine polinomial berderajat genap atau ganjil dengan membandingkan ekspresi terhadap (f(n))^2 dan (f(n) + k)^2.</p>
  <h4>Poin bahasan</h4><p>Apitan kuadrat dengan celah k = 1, 2, 3; penyelesaian persamaan sisa ketika hanya satu nilai tengah yang mungkin; penerapan pada x^3 + ax^2 + bx + c = y^3.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A^2 &lt; E &lt; (A + 2)^2 dan E = y^2 (A, y &gt;= 0), maka satu-satunya kemungkinan adalah y = A + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari polinomial A(n) sehingga A(n)^2 &lt; E(n) untuk n &gt;= N_0. 2. Cari konstanta k kecil sehingga E(n) &lt; (A(n) + k)^2 untuk n &gt;= N_0. 3. Uji setiap persamaan E(n) = (A(n) + j)^2 untuk 1 &lt;= j &lt; k. 4. Uji terpisah seluruh n &lt; N_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan n^4 + 2n^3 + 2n^2 + 2n + 1 = y^2 di bilangan asli. Perhatikan (n^2 + n)^2 = n^4 + 2n^3 + n^2 &lt; E &lt; n^4 + 2n^3 + 3n^2 + 2n + 1 = (n^2 + n + 1)^2 untuk n &gt;= 1. Tidak ada kuadrat di antaranya sehingga tidak ada solusi bulat positif! Latihan: cari semua bulat positif n agar n^2 + 7n + 10 adalah kuadrat sempurna (apit antara (n+3)^2 dan (n+5)^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan eliptik y^2 = x^3 + k yang tak memiliki apitan derajat sama.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5A; berpasangan dengan melengkapi kuadrat di Bab 2 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat membandingkan E(n) terhadap (A(n) + k)^2 sehingga batas N_0 terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Metode diskriminan non-negatif untuk mengunci variabel bulat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C adalah metode diskriminan non-negatif untuk mengunci variabel bulat dalam kerangka ketaksamaan pembagian, apitan ukuran, dan reduksi kasus berhingga. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memandang sebuah persamaan polinomial sebagai persamaan kuadrat pada satu variabel dan memakai syarat Delta &gt;= 0 serta Delta = d^2 untuk mempersempit ruang solusi.</p>
  <h4>Poin bahasan</h4><p>Syarat akar real Delta = b^2 - 4ac paling kecil 0; syarat akar bulat Delta adalah kuadrat sempurna; perbandingan efisiensi memilih variabel utama.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ax^2 + bx + c = 0 di Z membutuhkan Delta = b^2 - 4ac &gt;= 0 dan sqrt(Delta) di Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih variabel dengan derajat maksimum 2 yang koefisiennya paling sederhana. 2. Hitung diskriminan Delta sebagai fungsi variabel lainnya. 3. Selesaikan pertaksamaan Delta &gt;= 0 untuk memperoleh rentang berhingga. 4. Uji setiap nilai bulat dalam rentang untuk Delta berupa kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x^2 + 2y^2 - 2xy + 2x - 4y = 0 di Z, pandang sebagai kuadrat dalam x: x^2 + (2 - 2y)x + (2y^2 - 4y) = 0. Delta = (2 - 2y)^2 - 4(2y^2 - 4y) = -4y^2 + 8y + 4 &gt;= 0 &lt;=&gt; y^2 - 2y - 1 &lt;= 0 &lt;=&gt; 1 - sqrt(2) &lt;= y &lt;= 1 + sqrt(2). Nilai y bulat hanya 0, 1, 2. Uji: y=0 =&gt; x=0,-2; y=1 =&gt; x=±sqrt(2) (gugur); y=2 =&gt; x=0,2. Latihan: selesaikan 2x^2 + y^2 - 2xy + 4x - 2y = 0 di Z.</p>
  <h4>Batas Cakupan</h4><p>Jika koefisien x^2 dan y^2 menghasilkan Delta positif yang tumbuh kuadratik tak terbatas, diskriminan tidak membatasi rentang dan harus diganti faktorisasi atau modular.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 4 Subbab D; sangat sering dipadukan dengan analisis paritas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Berhenti setelah menemukan Delta &gt;= 0 tanpa menguji apakah nilai x = (-b ± sqrt(Delta))/(2a) benar-benar bulat.</p>
  </details>
  <details>
  <summary><h3>D. Batas ukuran pecahan dan asumsi pengurutan variabel simetris</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D adalah batas ukuran pecahan dan asumsi pengurutan variabel simetris dalam kerangka ketaksamaan pembagian, apitan ukuran, dan reduksi kasus berhingga. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan pengurutan tanpa mengurangi keumuman (x &lt;= y &lt;= z) pada persamaan simetris seperti 1/x + 1/y + 1/z = 1 untuk mengunci variabel terkecil.</p>
  <h4>Poin bahasan</h4><p>Klausa tanpa mengurangi keumuman (TNK/WLOG); batas bawah dan atas untuk variabel terkecil; pengulangan bertahap (peeling) untuk variabel kedua.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 1 &lt;= x &lt;= y &lt;= z dan 1/x + 1/y + 1/z = c, maka 1/x &lt;= c &lt;= 3/x sehingga 1/c &lt;= x &lt;= 3/c.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan variabel 1 &lt;= x &lt;= y &lt;= z. 2. Ganti variabel terbesar dengan x untuk mendapat batas atas x. 3. Daftarkan seluruh kemungkinan bulat x. 4. Untuk tiap x, ulangi cara yang sama pada y dan selesaikan z dengan SFFT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan 1/x + 1/y + 1/z = 1 dengan 1 &lt;= x &lt;= y &lt;= z. Karena 1 &lt;= 3/x, diperoleh x &lt;= 3; karena 1/x &lt; 1, x &gt;= 2. Kasus x = 2: 1/y + 1/z = 1/2 memberi y &lt;= 4, menghasilkan (2, 3, 6) dan (2, 4, 4). Kasus x = 3: 1/y + 1/z = 2/3 memberi y &lt;= 3, menghasilkan (3, 3, 3). Latihan: selesaikan 1/x + 1/y + 1/z = 1/2 dengan 1 &lt;= x &lt;= y &lt;= z.</p>
  <h4>Batas Cakupan</h4><p>Asumsi pengurutan WLOG hanya boleh dipakai bila persamaan benar-benar simetris terhadap semua variabel dan harus mengembalikan seluruh permutasi jika soal meminta tripel terurut.</p>
  <h4>Keterkaitan</h4><p>Memperluas SFFT dua variabel pada Bab 2 Subbab A (Andreescu dkk., 2007, Bab 1.3).</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung permutasi yang berbeda ketika soal menanyakan banyaknya tripel terurut (x, y, z).</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan laju pertumbuhan eksponensial terhadap polinomial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E adalah membandingkan laju pertumbuhan eksponensial terhadap polinomial dalam kerangka ketaksamaan pembagian, apitan ukuran, dan reduksi kasus berhingga. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan induksi matematika sederhana untuk membuktikan a^n &gt; P(n) mulai dari suatu N_0 sehingga persamaan eksponensial-polinomial hanya tersisa kasus berhingga.</p>
  <h4>Poin bahasan</h4><p>Pertaksamaan Bernoulli (1 + t)^n paling kecil 1 + nt; penentuan ambang N_0 di mana laju eksponensial menyalip polinomial; pemeriksaan sistematis untuk 1 paling besar n kurang dari N_0.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a &gt;= 2 dan setiap polinomial P(n), terdapat N_0 sehingga a^n &gt; P(n) untuk semua n &gt;= N_0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tebak ambang N_0 dengan menguji n = 1, 2, 3, ... sampai a^n jauh melampaui P(n). 2. Buktikan kasus dasar n = N_0. 3. Lakukan langkah induksi dengan membandingkan rasio pertumbuhan P(n+1)/P(n) terhadap a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tentukan semua n asli dengan 2^n = n^2. Uji n = 1 (2 &gt; 1), n = 2 (4 = 4), n = 3 (8 &lt; 9), n = 4 (16 = 16). Untuk n &gt;= 5, induksi membuktikan 2^n &gt; n^2 karena saat 2^k &gt; k^2 (k &gt;= 5), 2^(k+1) &gt; 2k^2 = k^2 + k^2 &gt; k^2 + 2k + 1 = (k+1)^2 (sebab k^2 - 2k - 1 = (k-1)^2 - 2 &gt; 0). Jadi solusinya n = 2 dan n = 4. Latihan: cari semua n bulat positif sehingga 2^n = n^3 + 1.</p>
  <h4>Batas Cakupan</h4><p>Batas asimtotik kalkulus tidak menggantikan bukti induksi eksplisit beserta angka ambang N_0 yang pasti.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: induksi matematika (Burton, 2011, Bab 1.1). Terhubung ke Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan solusi kecil seperti n = 2 atau n = 4 karena langsung fokus pada sifat asimtotik untuk n besar.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip keterbagian a | b =&gt; |a| &lt;= |b| untuk b != 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5F adalah prinsip keterbagian a | b =&gt; |a| &lt;= |b| untuk b != 0 dalam kerangka ketaksamaan pembagian, apitan ukuran, dan reduksi kasus berhingga. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membalik hubungan keterbagian polinomial f(n) | g(n) menjadi ketaksamaan ukuran |f(n)| &lt;= |g(n)| setelah mengeliminasi variabel pangkat tertinggi.</p>
  <h4>Poin bahasan</h4><p>Kombinasi linear keterbagian untuk menghilangkan suku berderajat sama; pembatasan nilai n saat derajat pembagi melebihi derajat terbagi; kasus khusus g(n) = 0.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a | b dan b != 0 di Z, maka |a| &lt;= |b|. Tidak berlaku bila b = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan f(n) | (c*g(n) - d*f(n)) untuk menurunkan derajat ruas kanan hingga lebih kecil dari derajat f(n). 2. Pisahkan kasus ketika ruas kanan = 0. 3. Untuk ruas kanan != 0, terapkan |f(n)| &lt;= |sisa(n)| agar diperoleh batas atas |n|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari semua bulat positif n agar (n^2 + 1) | (n + 1). Karena n + 1 &gt; 0, wajib n^2 + 1 &lt;= n + 1 &lt;=&gt; n(n - 1) &lt;= 0, sehingga satu-satunya solusi bulat positif adalah n = 1 (2 | 2). Contoh lebih lanjut: (n^2 - 2) | (n^2 + 2n) =&gt; (n^2 - 2) | (2n + 2). Untuk 2n + 2 != 0, n^2 - 2 &lt;= 2n + 2 &lt;=&gt; (n-1)^2 &lt;= 5, sehingga n &lt;= 3; uji n = 1, 2, 3. Latihan: cari semua n bulat positif agar (n^2 + 2) | (n^3 + 3).</p>
  <h4>Batas Cakupan</h4><p>Selalu wajib memisahkan kasus residu = 0 karena setiap bilangan bulat bukan nol membagi 0.</p>
  <h4>Keterkaitan</h4><p>Fundamental teori keterbagian (Burton, 2011, Bab 2.2); dipakai pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan |a| &lt;= |b| saat b = 0 sehingga kehilangan solusi akar dari polinomial sisa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Argumen Modular sebagai Alat Penyangkalan Persamaan Bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara paling ampuh untuk membuktikan sebuah persamaan Diophantine tidak memiliki solusi: memproyeksikan persamaan ke aritmetika modulo m dan menunjukkan ruas kiri serta ruas kanan tidak pernah bertemu pada residu yang sama. Strategi memilih modulus dibahas mendalam pada Bab 7.</p>
  <details>
  <summary><h3>A. Prinsip proyeksi kongruensi untuk membuktikan ketidakadaan solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A adalah prinsip proyeksi kongruensi untuk membuktikan ketidakadaan solusi dalam kerangka argumen modular sebagai alat penyangkalan persamaan bulat. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan klaim negatif 'tidak ada solusi bulat' dengan menunjukkan ada satu modulus m &gt;= 2 sehingga kongruensi hasil proyeksi mustahil.</p>
  <h4>Poin bahasan</h4><p>Implikasi logika (ada solusi di Z = lebih besar dari ada solusi di Z/mZ untuk setiap m); kontraposisinya untuk penyangkalan; fakta bahwa ketidaksamaan solusi lokal tidak menjamin solusi global.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>a ≡ b (mod m) artinya m | (a - b); himpunan residu kuadratik Q_m = {r^2 mod m : r in Z/mZ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil kedua ruas persamaan modulo m. 2. Hitung himpunan seluruh nilai residu yang mungkin dicapai ruas kiri. 3. Hitung nilai residu ruas kanan. 4. Jika irisannya kosong, nyatakan persamaan tidak punya solusi bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 - 3y^2 = 2 tidak punya solusi bulat. Ambil modulo 3: x^2 ≡ 2 (mod 3). Namun residu kuadrat modulo 3 hanya {0, 1}, sehingga mustahil. Latihan: buktikan x^2 - 5y^2 = 3 tidak punya solusi bulat dengan memilih modulus yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan ketiadaan solusi (non-eksistensi); tidak dapat digunakan untuk menyimpulkan keberadaan solusi bulat dari keberadaan solusi modulo m.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama (Burton, 2011, Bab 4.2–4.4; Niven dkk., 1991, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira ada solusi modulo m berarti pasti ada solusi bulat (contoh penyangkal: x^2 = 2 punya solusi mod 7 yakni 3 dan 4, tetapi tak punya solusi di Z).</p>
  </details>
  <details>
  <summary><h3>B. Residu kuadrat modulo 3, 4, 5, dan 8 sebagai penyaring pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B adalah residu kuadrat modulo 3, 4, 5, dan 8 sebagai penyaring pertama dalam kerangka argumen modular sebagai alat penyangkalan persamaan bulat. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghafal dan menerapkan tabel residu kuadrat kecil secara tepat untuk menyaring persamaan kuadratik dua dan tiga variabel.</p>
  <h4>Poin bahasan</h4><p>Tabel residu kuadrat: mod 3 - lebih besar dari {0, 1}; mod 4 - lebih besar dari {0, 1}; mod 5 - lebih besar dari {0, 1, 4}; mod 8 - lebih besar dari {0, 1, 4}; pengamatan x^2 ≡ 1 (mod 8) untuk x ganjil.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>n^2 mod 4 in {0, 1}; n^2 mod 8 in {0, 1, 4}; n^2 mod 3 in {0, 1}; n^2 mod 5 in {0, 1, 4}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika persamaan berbentuk jumlah kuadrat x^2 + y^2 + z^2 = k, langsung uji mod 8 dan mod 4. 2. Jika koefisien 3 atau kelipatannya muncul, uji mod 3. 3. Jika koefisien 5 muncul atau angka satuan disorot, uji mod 5 atau mod 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 + y^2 + z^2 = 8k + 7 tidak punya solusi bulat. Setiap kuadrat mod 8 adalah 0, 1, atau 4. Jumlah maksimum tiga nilai tersebut mod 8 adalah 4 + 1 + 1 = 6 atau 1 + 1 + 1 = 3 atau 4 + 4 + 1 ≡ 1; tidak ada kombinasi tiga elemen dari {0, 1, 4} yang berjumlah 7 mod 8. Latihan: buktikan a^2 + b^2 = 4k + 3 tidak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Daftar hanya mencakup modulus kecil elementer; hukum resiprositas kuadratik dibahas pada cabang Residu Kuadratik (Buku 15–17).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A; menjadi prasyarat Bab 7 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan residu 4 pada modulo 8 (hanya mengingat 0 dan 1) saat menyaring bilangan genap.</p>
  </details>
  <details>
  <summary><h3>C. Residu kubik modulo 7 dan 9</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C adalah residu kubik modulo 7 dan 9 dalam kerangka argumen modular sebagai alat penyangkalan persamaan bulat. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan sempitnya himpunan residu kubik modulo 7 dan modulo 9 untuk menyangkal persamaan yang memuat pangkat tiga.</p>
  <h4>Poin bahasan</h4><p>Tabel kubik mod 7: {0, 1, 6} (yakni 0, ±1); tabel kubik mod 9: {0, 1, 8} (yakni 0, ±1); akibat jumlah 3 kubik mod 9 tidak pernah 4 atau 5.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>n^3 mod 7 in {0, 1, 6}; n^3 mod 9 in {0, 1, 8}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa x^3 + y^3 + z^3 = k, proyeksikan ke mod 9. Jumlah 3 elemen dari {-1, 0, 1} selalu berada dalam rentang [-3, 3], sehingga residu 4 dan 5 modulo 9 mustahil dicapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^3 + y^3 + z^3 = 2020 tidak punya solusi bulat. Hitung 2020 mod 9 = 2 + 0 + 2 + 0 = 4. Karena residu kubik mod 9 hanya {-1, 0, 1}, jumlah tiga kubik mod 9 tidak mungkin kongruen 4. Latihan: buktikan x^3 + y^3 = 7k + 3 tidak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan penyangkalan pada kelas residu tertentu; masalah apakah setiap bilangan != ±4 (mod 9) adalah jumlah tiga kubik tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip proyeksi Subbab 6A (Andreescu dkk., 2007, Bab 1.4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan modulo 3 untuk kubik (yang tidak menyaring apa pun karena n^3 ≡ n mod 3).</p>
  </details>
  <details>
  <summary><h3>D. Menyaring digit satuan dan dua digit terakhir (mod 10 dan mod 100)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D adalah menyaring digit satuan dan dua digit terakhir (mod 10 dan mod 100) dalam kerangka argumen modular sebagai alat penyangkalan persamaan bulat. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca pola digit terakhir kuadrat, kubik, pangkat empat, dan faktorial untuk menggugurkan klaim bilangan bulat besar.</p>
  <h4>Poin bahasan</h4><p>Digit satuan n^2 in {0, 1, 4, 5, 6, 9}; n^4 mod 10 in {0, 1, 5, 6}; dua digit terakhir n^2 bila berakhir 5 selalu 25; faktorial n! ≡ 0 (mod 10) untuk n paling kecil 5.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>n^2 mod 10 in {0, 1, 4, 5, 6, 9}; n! ≡ 0 (mod 10^k) untuk semua n &gt;= 5k (estimasi kasar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Reduksi setiap suku ke mod 10 atau mod 100. 2. Manfaatkan sifat n! habis dibagi 10 untuk semua n &gt;= 5 sehingga jumlah faktorial stabil mod 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan 1! + 2! + 3! + ... + n! tidak pernah menjadi kuadrat sempurna untuk n &gt;= 4. Untuk n &gt;= 4, 1!+2!+3!+4! = 33 ≡ 3 (mod 10), dan setiap suku &gt;= 5! berakhir dengan 0. Jadi jumlah berakhir digit 3, padahal tidak ada kuadrat sempurna berakhir 3. Latihan: buktikan n^2 + n tidak pernah berakhir dengan digit 4 atau 8.</p>
  <h4>Batas Cakupan</h4><p>Analisis mod 10 sering gagal bila mod 4 atau mod 5 saja sudah cukup; prioritaskan modulus faktor prima jika memungkinkan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6B; terhubung dengan Bab 9 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa jumlah digit = jumlah modulo 9 tanpa memperhatikan bahwa itu tidak berlaku untuk modulo 10.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan kontradiksi modular pada pembuktian ketakterhinggaan prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E adalah menggunakan kontradiksi modular pada pembuktian ketakterhinggaan prima dalam kerangka argumen modular sebagai alat penyangkalan persamaan bulat. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memodifikasi argumen Euclid untuk membuktikan adanya tak berhingga banyaknya bilangan prima berbentuk 4k + 3 dan 6k + 5.</p>
  <h4>Poin bahasan</h4><p>Struktur bukti Euclid dengan konstruksi N = 4(p_1 ... p_r) - 1; mengapa bukti serupa gagal untuk 4k + 1 tanpa teori residu kuadratik.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p_i ≡ 1 (mod 4) semua, maka prod p_i ≡ 1 (mod 4). Karena N ≡ 3 (mod 4), N harus punya minimal satu faktor prima ≡ 3 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan hanya ada berhingga prima bentuk 4k + 3: p_1, ..., p_r. 2. Bentuk N = 4 p_1 ... p_r - 1. 3. Buktikan N &gt; 1 dan ganjil, serta tidak ada p_i yang membagi N. 4. Karena setiap faktor prima ganjil berbentuk 4k+1 atau 4k+3, tidak mungkin semuanya 4k+1 sehingga N punya faktor prima baru berbentuk 4k+3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari {3, 7}, bentuk N = 4*3*7 - 1 = 83 (prima, ≡ 3 mod 4). Dari {3, 7, 11}, N = 923 = 13 * 71; faktor 71 ≡ 3 (mod 4) adalah prima baru di luar daftar. Latihan: susun bukti analog untuk tak berhingga banyaknya bilangan prima berbentuk 6k + 5.</p>
  <h4>Batas Cakupan</h4><p>Bukti prima bentuk 4k + 1 dan teorema umum Dirichlet tidak termasuk di bab ini (lihat Buku 15 dan 30).</p>
  <h4>Keterkaitan</h4><p>Rujukan klasik (Burton, 2011, Bab 4.2; Niven dkk., 1991, Bab 1.3).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan N sendiri pasti prima; padahal yang dijamin hanyalah keberadaan faktor prima baru q | N yang berbentuk 4k + 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Memilih Modulus Optimal untuk Kuadrat, Kubik, dan Pangkat Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjawab pertanyaan taktis yang paling krusial saat bekerja dengan kongruensi: bagaimana memilih modulus m yang paling informatif dari sekian banyak pilihan, baik melalui teorema Fermat/Euler pada eksponen, maupun analisis periode residu pangkat.</p>
  <details>
  <summary><h3>A. Aturan praktis pemilihan modulus m dari koefisien dan eksponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A adalah aturan praktis pemilihan modulus m dari koefisien dan eksponen dalam kerangka memilih modulus optimal untuk kuadrat, kubik, dan pangkat tinggi. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan kandidat modulus pertama secara terarah berdasarkan koefisien terbesar, faktor konstanta, dan pangkat variabel.</p>
  <h4>Poin bahasan</h4><p>Heuristik koefisien (membunuh suku variabel lewat mod c); heuristik eksponen (memilih prima p sehingga (p-1) | k); perbandingan biaya uji beberapa modulus kecil.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku k*x menghilang mod d untuk setiap d | k; x^k mod p memiliki tepat 1 + (p-1)/gcd(k, p-1) nilai (termasuk 0) untuk p prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa koefisien di depan variabel yang paling sulit ditangani; uji faktor prima dari koefisien itu. 2. Jika terdapat eksponen k, cari prima p kecil sehingga p - 1 habis dibagi atau memiliki FPB besar dengan k. 3. Uji mod 2, 3, 4, 5, 7, 8, 9 secara berurutan bila belum terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x^4 + y^4 = 16z + 10, pangkat k = 4 dan prima p = 5 memiliki p - 1 = 4 sehingga x^4 mod 5 in {0, 1}. Namun 16z + 10 ≡ z (mod 5) masih mencakup semua residu, jadi beralihlah ke mod 16! Karena x^4 mod 16 in {0, 1}, x^4 + y^4 mod 16 in {0, 1, 2}, tak mungkin 10. Latihan: pilih modulus terbaik untuk menyangkal x^5 + y^5 = 11z + 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema kepadatan prima Chebotarev maupun algoritma pencarian modulus berbasis komputer.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 6 Subbab A; mendasari Bab 8 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Terpaku pada koefisien 16 tanpa memeriksa apakah 2^4 | x^4 atau x^4 ≡ 1 (mod 16) untuk semua x ganjil.</p>
  </details>
  <details>
  <summary><h3>B. Memanfaatkan Teorema Kecil Fermat untuk memampatkan pangkat ke-k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B adalah memanfaatkan teorema kecil fermat untuk memampatkan pangkat ke-k dalam kerangka memilih modulus optimal untuk kuadrat, kubik, dan pangkat tinggi. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai a^(p-1) ≡ 1 (mod p) (untuk p tidak membagi a) agar pangkat tinggi k menjadi residu tipis {0, 1} atau {0, ±1}.</p>
  <h4>Poin bahasan</h4><p>Himpunan residu pangkat ke-(p-1)/2 adalah {0, 1, -1} mod p; pemilihan p = k + 1 atau p = 2k + 1 bila prima.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima: a^(p-1) mod p in {0, 1}; a^((p-1)/2) mod p in {0, 1, -1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lihat eksponen k pada persamaan. 2. Periksa apakah k + 1 atau 2k + 1 bilangan prima. 3. Jika prima, proyeksikan persamaan ke modulo p tersebut agar suku pangkat menciut menjadi maksimal 3 nilai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persamaan x^6 + y^6 + z^6 = 13w + 5, karena 6 = (13-1)/2 dan 13 prima, maka a^6 mod 13 in {0, 1, -1}. Jumlah tiga nilai dari {-1, 0, 1} selalu berada dalam [-3, 3], tak pernah kongruen 5 mod 13. Latihan: buktikan x^10 + y^10 + z^10 = 11w + 6 tidak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal Teorema Kecil Fermat dan Teorema Euler menjadi milik Buku 09.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Teorema Kecil Fermat (Burton, 2011, Bab 5.2). Dipakai luas pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan a^(p-1) ≡ 1 (mod p) saat a bisa habis dibagi p (lupa mencantumkan residu 0).</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan modulus pangkat prima p^k untuk menyaring kasus nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C adalah menggunakan modulus pangkat prima p^k untuk menyaring kasus nol dalam kerangka memilih modulus optimal untuk kuadrat, kubik, dan pangkat tinggi. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menaikkan modulus dari p ke p^2 atau p^3 ketika modulo p hanya menyimpulkan bahwa seluruh variabel habis dibagi p.</p>
  <h4>Poin bahasan</h4><p>Lifting sederhana dari p | x ke p^k | x^k; kontradiksi ketidaksamaan valuasi; perbedaan mod 4 vs mod 8 dan mod 3 vs mod 9.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p | x maka p^2 | x^2 dan p^k | x^k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kongruensi mod p menghasilkan x ≡ y ≡ 0 (mod p), substitusi x = p*x_1, y = p*y_1 dan bagi persamaan dengan p atau p^2, atau naikkan langsung modulus menjadi p^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x^2 + y^2 = 3z^2, mod 3 memberi x ≡ y ≡ 0 (mod 3). Tulis x = 3x_1, y = 3y_1 sehingga 3(x_1^2 + y_1^2) = z^2, yang memaksa 3 | z. Untuk x^2 + 1 = 4y, mod 4 cukup; tetapi untuk x^2 + y^2 = 8z + 6, mod 4 masih mungkin (1+1 ≡ 2) sedangkan mod 8 menggugurkannya karena residu mod 8 hanya {0, 1, 4}. Latihan: selesaikan x^2 + 2y^2 = 5z^2 di Z dengan menguji mod 5 lalu mod 25.</p>
  <h4>Batas Cakupan</h4><p>Metode penurunan tak hingga penuh atas solusi x_1, y_1, z_1 dibahas secara lengkap pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6 Subbab B-C; terkait dengan Bab 10 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan modulus dari p ke p^2 selalu memberi hambatan baru tanpa memeriksa apakah variabel memang habis dibagi p.</p>
  </details>
  <details>
  <summary><h3>D. Menganalisis residu pangkat empat (mod 16) dan pangkat lima (mod 11)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D adalah menganalisis residu pangkat empat (mod 16) dan pangkat lima (mod 11) dalam kerangka memilih modulus optimal untuk kuadrat, kubik, dan pangkat tinggi. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai dua tabel pangkat tinggi favorit olimpiade: n^4 mod 16 in {0, 1} dan n^5 mod 11 in {0, 1, 10}.</p>
  <h4>Poin bahasan</h4><p>Bukti n^4 ≡ 1 (mod 16) untuk n ganjil via (n^2 - 1)(n^2 + 1); bukti n^5 mod 11 in {0, ±1} via Fermat.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>n^4 mod 16 in {0, 1}; n^5 mod 11 in {0, 1, 10}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jumlah paling banyak 14 pangkat empat x_1^4 + ... + x_k^4 = N, uji N mod 16. Jika N mod 16 &gt; k (terutama 15), tidak ada solusi bulat. Untuk pangkat lima, uji N mod 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x_1^4 + x_2^4 + ... + x_{14}^4 = 1599 tidak punya solusi bulat. Hitung 1599 mod 16 = 15 (karena 1600 habis dibagi 16). Jumlah 14 elemen dari {0, 1} maksimum 14 &lt; 15, kontradiksi! Latihan: buktikan jumlah 5 buah pangkat lima tidak pernah kongruen 6 mod 11.</p>
  <h4>Batas Cakupan</h4><p>Masalah Waring (apakah setiap bilangan asli cukup merupakan jumlah 19 pangkat empat) jauh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Contoh langsung dari Subbab 7B (Andreescu dkk., 2007, Bab 1.4).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa 16 | n^4 untuk semua n genap sehingga residu n^4 mod 16 benar-benar hanya 0 dan 1 (tanpa ada residu 4 atau 8).</p>
  </details>
  <details>
  <summary><h3>E. Strategi membuang faktor konstan sebelum memilih modulus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E adalah strategi membuang faktor konstan sebelum memilih modulus dalam kerangka memilih modulus optimal untuk kuadrat, kubik, dan pangkat tinggi. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyederhanakan persamaan dengan membagi FPB seluruh koefisien agar modulus optimal menjadi terlihat jelas.</p>
  <h4>Poin bahasan</h4><p>Normalisasi persamaan melalui pembagian d = gcd(a_1, ..., a_k); deteksi cepat syarat d | konstanta; efek pada pemilihan modulus.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d | a_i untuk semua i namun d tidak membagi c, persamaan langsung mustahil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memilih modulus apa pun, hitung FPB seluruh koefisien variabel. Jika tidak membagi konstanta, selesai. Jika membagi, bagi seluruh persamaan dengan FPB tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 6x^2 + 10y^2 = 2023, FPB(6, 10) = 2 tidak membagi 2023 (ganjil), langsung mustahil. Pada 12x^3 + 18y^3 = 24, bagi 6 menjadi 2x^3 + 3y^3 = 4. Latihan: periksa apakah 15x^2 + 21y^2 = 100 punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila seluruh suku di satu ruas berbagi faktor persekutuan.</p>
  <h4>Keterkaitan</h4><p>Dasar keterbagian (Burton, 2011, Bab 2.3); menjadi langkah pembuka Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji mod 3 dan mod 5 secara rumit sebelum memeriksa FPB sederhana seperti 2 atau 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pola Residu Prima Khusus dan Kombinasi Multi-Modulus</h2></summary>
<p><strong>Catatan:</strong> Bab ini naik satu tingkat dari penggunaan satu modulus tunggal menuju pemanfaatan sifat bilangan prima berbentuk 4k + 3 (yang tak dapat membagi a^2 + b^2 tanpa membagi keduanya) serta kombinasi dua modulus koprima untuk menyempitkan residu bersama.</p>
  <details>
  <summary><h3>A. Sifat prima p ≡ 3 (mod 4) membagi jumlah dua kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A adalah sifat prima p ≡ 3 (mod 4) membagi jumlah dua kuadrat dalam kerangka pola residu prima khusus dan kombinasi multi-modulus. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan lemma: jika prima p ≡ 3 (mod 4) membagi a^2 + b^2, maka p | a dan p | b (dan implikasinya p^2 | a^2 + b^2).</p>
  <h4>Poin bahasan</h4><p>Bukti via Teorema Kecil Fermat dan kontradiksi a^(p-1) ≡ -b^(p-1) ≡ 1 (mod p); akibat pada keterbagian a^2 + b^2.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>p prima, p ≡ 3 (mod 4): p | (a^2 + b^2) =&gt; p | a dan p | b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan p tidak membagi a; maka p tidak membagi b. Karena a^2 ≡ -b^2 (mod p), pangkatkan dengan (p-1)/2 (ganjil): a^(p-1) ≡ -b^(p-1) (mod p). Menurut Fermat, 1 ≡ -1 (mod p) =&gt; p | 2, kontradiksi karena p ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 + y^2 = 777 tidak punya solusi bulat. Faktorisasi 777 = 3 * 7 * 37. Karena 3 ≡ 3 (mod 4) membagi x^2 + y^2, wajib 3 | x dan 3 | y sehingga 9 | 777, kontradiksi! (Demikian juga faktor 7). Latihan: buktikan tidak ada solusi bulat untuk x^2 + y^2 = 3003.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk prima p ≡ 1 (mod 4) (contoh: 5 | 1^2 + 2^2) maupun p = 2 (2 | 1^2 + 1^2).</p>
  <h4>Keterkaitan</h4><p>Rujukan klasik (Niven dkk., 1991, Bab 2.2; Burton, 2011, Bab 13.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bilangan komposit k ≡ 3 (mod 4) punya sifat yang sama (salah: 21 = 3 * 7 tidak, tetapi 33? Jika p | n dengan p ≡ 3 mod 4 berexponen ganjil, barulah mustahil).</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan persamaan berbentuk y^2 + c = x^3 tidak punya solusi via p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B adalah membuktikan persamaan berbentuk y^2 + c = x^3 tidak punya solusi via p ≡ 3 (mod 4) dalam kerangka pola residu prima khusus dan kombinasi multi-modulus. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfaktorkan ekspresi kubik menjadi (x + k) dikalikan faktor kuadratik sehingga muncul faktor berbentuk 4m + 3 yang wajib membagi y^2 + 1.</p>
  <h4>Poin bahasan</h4><p>Trik menambah konstanta agar ruas kanan menjadi x^3 + 8 = (x+2)(x^2 - 2x + 4); pembuktian salah satu faktor pasti ≡ 3 (mod 4) dan tidak membagi faktor lain.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n ≡ 3 (mod 4) positif, n wajib memiliki setidaknya satu faktor prima p ≡ 3 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah persamaan ke y^2 + d^2 = (x + a)(x^2 - ax + a^2) atau bentuk (y^2 + 1) = (x + b) * M. 2. Tentukan paritas x dari mod 4. 3. Buktikan faktor M positif dan ≡ 3 (mod 4), sehingga memuat prima p ≡ 3 (mod 4). 4. Terapkan Subbab 8A pada p | (y^2 + d^2) dan dapatkan kontradiksi p | d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan y^2 = x^3 + 7 di Z. Tambahkan 1: y^2 + 1 = x^3 + 8 = (x + 2)(x^2 - 2x + 4). Uji x genap: y^2 ≡ 3 (mod 4), mustahil. Jadi x ganjil. Cek mod 4: x ≡ 1 =&gt; x^3 + 7 ≡ 0 (mod 4) =&gt; x + 2 ≡ 3 (mod 4). Cek x ≡ 3 =&gt; x^2 - 2x + 4 ≡ 9 - 6 + 4 ≡ 3 (mod 4) dan positif karena (x-1)^2 + 3 &gt; 0! Maka pada kedua kasus selalu ada prima p ≡ 3 (mod 4) yang membagi y^2 + 1, kontradiksi. Latihan: buktikan y^2 = x^3 + 23 tidak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk persamaan Mordell terpilih; tidak menggantikan teori bilangan aljabar di Z[sqrt(-7)] atau Z[sqrt(-5)].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Subbab 8A dengan faktorisasi kubik Bab 3 Subbab B (Andreescu dkk., 2007, Bab 1.4).</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan faktor yang ≡ 3 (mod 4) bernilai positif (bilangan negatif ≡ 3 mod 4 tidak wajib punya faktor prima ≡ 3 mod 4, misal -5).</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan sifat prima p ≡ 2 (mod 3) pada x^2 + xy + y^2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C adalah menggunakan sifat prima p ≡ 2 (mod 3) pada x^2 + xy + y^2 dalam kerangka pola residu prima khusus dan kombinasi multi-modulus. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan varian analog untuk bentuk kuadratik x^2 + xy + y^2 = (x + omega*y)(x + omega^2*y) tanpa bilangan kompleks.</p>
  <h4>Poin bahasan</h4><p>Hubungan p | (x^2 + xy + y^2) = lebih besar dari p | (x^3 - y^3); kontradiksi orde 3 ketika 3 tidak membagi (p - 1).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima dengan p ≡ 2 (mod 3): p | (x^2 + xy + y^2) =&gt; p | x dan p | y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika p | (x^2 + xy + y^2), maka p | (x - y)(x^2 + xy + y^2) = x^3 - y^3 sehingga x^3 ≡ y^3 (mod p). Karena p ≡ 2 (mod 3), gcd(3, p - 1) = 1 sehingga pemetaan t -&gt; t^3 bijektif mod p (atau pakai Bezout 3u - (p-1)v = 1), memaksa x ≡ y (mod p). Substitusi balik memberi p | 3y^2 =&gt; p | y =&gt; p | x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x^2 + xy + y^2 = 15 di Z. Karena 5 ≡ 2 (mod 3) membagi 15, wajib 5 | x dan 5 | y sehingga 25 | 15, kontradiksi! Latihan: buktikan tidak ada solusi bulat untuk x^2 + xy + y^2 = 22.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk p = 3 (3 | 1+1+1) atau p ≡ 1 (mod 3) (misal 7 | 1+2+4).</p>
  <h4>Keterkaitan</h4><p>Analog langsung Subbab 8A; terkait identitas x^3 - y^3 di Bab 3 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menangani kasus p = 2 secara khusus (untuk p = 2, x^2 + xy + y^2 ganjil bila salah satu ganjil, jadi 2 | x^2+xy+y^2 =&gt; x, y sama-sama genap).</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi dua modulus koprima untuk menyaring residu bersama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D adalah kombinasi dua modulus koprima untuk menyaring residu bersama dalam kerangka pola residu prima khusus dan kombinasi multi-modulus. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan informasi x ≡ r_1 (mod m_1) dan x ≡ r_2 (mod m_2) guna menyimpulkan residu tunggal modulo m_1 m_2.</p>
  <h4>Poin bahasan</h4><p>Teorema Dasar gabungan kongruensi saat gcd(m_1, m_2) = 1; pemisahan kasus berpasangan dari dua tabel residu kecil.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>m_1 | A dan m_2 | A dengan gcd(m_1, m_2) = 1 =&gt; m_1 m_2 | A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika analisis mod 3 memaksa kondisi pada eksponen dan analisis mod 4 memaksa kondisi lain pada variabel sama, gabungkan kedua syarat menjadi kongruensi mod 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk setiap prima p &gt;= 5, p ganjil sehingga p^2 ≡ 1 (mod 8) dan 3 tidak membagi p sehingga p^2 ≡ 1 (mod 3). Karena gcd(8, 3) = 1, p^2 ≡ 1 (mod 24), jadi 24 | (p^2 - 1). Latihan: buktikan untuk setiap prima p &gt;= 7, 240 | (p^4 - 1).</p>
  <h4>Batas Cakupan</h4><p>Untuk konstruksi eksplisit solusi sistem kongruensi umum, pembahasan lengkap berada di Bab 16 (CRT).</p>
  <h4>Keterkaitan</h4><p>Rujukan dasar (Burton, 2011, Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kongruensi mod 4 dan mod 6 menjadi mod 24 padahal gcd(4, 6) = 2 (yang sah hanya mod lcm(4, 6) = 12).</p>
  </details>
  <details>
  <summary><h3>E. Memanfaatkan faktor prima berbentuk 8k + 5 atau 8k + 7 pada bentuk x^2 ± 2y^2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E adalah memanfaatkan faktor prima berbentuk 8k + 5 atau 8k + 7 pada bentuk x^2 ± 2y^2 dalam kerangka pola residu prima khusus dan kombinasi multi-modulus. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan syarat keterbagian p | (x^2 + 2y^2) untuk prima p ≡ 5, 7 (mod 8) serta p | (x^2 - 2y^2) untuk p ≡ 3, 5 (mod 8).</p>
  <h4>Poin bahasan</h4><p>Ringkasan kriteria kuadratik untuk D = -2 dan D = 2; pemakaian untuk membuktikan ketiadaan solusi x^2 + 2y^2 = m.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p prima dan p ≡ 5 atau 7 (mod 8), maka p | (x^2 + 2y^2) =&gt; p | x dan p | y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa -2 adalah residu kuadrat mod p (ganjil) hanya jika p ≡ 1 atau 3 (mod 8). Untuk p ≡ 5 atau 7 (mod 8), p tidak bisa membagi x^2 + 2y^2 kecuali p | x dan p | y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 + 2y^2 = 35 tidak punya solusi bulat. Karena 5 ≡ 5 (mod 8) membagi 35, wajib 5 | x dan 5 | y sehingga 25 | 35, kontradiksi! (Juga 7 ≡ 7 mod 8 memberi 49 | 35). Latihan: periksa apakah x^2 + 2y^2 = 27 dan x^2 + 2y^2 = 21 memiliki solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap kriteria legenda (-2/p) merupakan cakupan cabang Residu Kuadratik (Buku 15–16); di sini dipakai sebagai perkakas olimpiade.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 8A dan 8C (Niven dkk., 1991, Bab 3.1).</p>
  <h4>Kesalahan umum</h4><p>Menukar aturan untuk x^2 + 2y^2 (p ≡ 5, 7 mod 8) dengan x^2 - 2y^2 (p ≡ 3, 5 mod 8).</p>
  </details>
  <details>
  <summary><h3>F. Argumentasi kontradiksi menggunakan siklus residu barisan rekursi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8F adalah argumentasi kontradiksi menggunakan siklus residu barisan rekursi dalam kerangka pola residu prima khusus dan kombinasi multi-modulus. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan suatu barisan rekursi linear tak pernah memuat bilangan tertentu (atau tak pernah habis dibagi p) dengan menemukan periode murni mod m.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan pasangan (a_n mod m, a_{n+1} mod m) sebanyak m^2; deteksi siklus periodik murni; pengecekan satu periode penuh untuk menyaring target.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada a_{n+2} = u a_{n+1} + v a_n (mod m), jika gcd(v, m) = 1 maka barisan selalu periodik murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih modulus m kecil. 2. Hitung suku demi suku mod m hingga pasangan (a_k, a_{k+1}) kembali sama dengan (a_0, a_1). 3. Periksa seluruh residu dalam satu periode; bila target tak muncul, target mustahil dicapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan tidak ada bilangan Fibonacci F_n yang kongruen 4 modulo 7? Cek F_n mod 7: 0, 1, 1, 2, 3, 5, 1, 6, 0, 6, 6, 5, 4, 2, 6, 1, 0, 1 (periode 16; ternyata 4 muncul di F_12!). Sebaliknya pada mod 11: F_n mod 11 memuat 0..10; cek mod 8: 0, 1, 1, 2, 3, 5, 0, 5, 5, 2, 7, 1, 0, 1 (periode 12) sehingga 4 dan 6 tak pernah muncul mod 8! Latihan: buktikan tidak ada bilangan Fibonacci yang kongruen 4 mod 8 maupun 6 mod 8.</p>
  <h4>Batas Cakupan</h4><p>Periode Pisano lengkap merupakan topik khusus barisan rekursi; subbab ini fokus pada pemakaian siklus mod kecil untuk penyangkalan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab E; berkaitan dengan argumen rumah merpati pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan perhitungan siklus mod m hanya karena satu suku a_k ≡ a_0 (padahal wajib dua suku berurutan (a_k, a_{k+1}) ≡ (a_0, a_1)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pembuktian Keterbagian melalui Sistem Residu dan Pengelompokan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengalihkan fokus dari menyangkal persamaan ke membuktikan klaim positif keterbagian menggunakan sistem residu lengkap, pengelompokan pasangan invers (Wilson), dan jumlah pangkat modulo prima.</p>
  <details>
  <summary><h3>A. Pembuktian keterbagian dengan memecah kasus pada sistem residu lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A adalah pembuktian keterbagian dengan memecah kasus pada sistem residu lengkap dalam kerangka pembuktian keterbagian melalui sistem residu dan pengelompokan. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan m | P(n) untuk seluruh bilangan bulat n dengan memverifikasi P(r) ≡ 0 (mod m) bagi setiap r in {0, 1, ..., m - 1}.</p>
  <h4>Poin bahasan</h4><p>Sistem residu lengkap (SRL) mod m; pengurangan kerja dengan menggabungkan SRL mod faktor prima koprima; pemakaian wakil residu simetris {-k, ..., k}.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>SRL mod m = {0, 1, ..., m - 1}; P(n) ≡ P(r) (mod m) bila n ≡ r (mod m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan m = m_1 m_2 ... m_t menjadi pangkat prima saling koprima. 2. Untuk tiap m_i, uji P(r) mod m_i pada wakil residu lengkap. 3. Jika seluruhnya 0, gabungkan kembali menjadi m | P(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan 30 | (n^5 - n) untuk semua n bulat. Karena 30 = 2 * 3 * 5: mod 2 (0, 1 -&gt; 0); mod 3 (0, 1, -1 -&gt; 0); mod 5 (0, ±1, ±2 -&gt; 0 karena 2^5 - 2 = 30 ≡ 0). Karena 2, 3, 5 koprima berpasangan, 30 | (n^5 - n). Latihan: buktikan 42 | (n^7 - n) untuk semua n bulat.</p>
  <h4>Batas Cakupan</h4><p>Metode kasus langsung tidak efisien untuk m besar tanpa bantuan Teorema Kecil Fermat.</p>
  <h4>Keterkaitan</h4><p>Rujukan dasar (Burton, 2011, Bab 4.2); terhubung langsung ke Bab 8 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup menguji n^5 - n ≡ 0 (mod 5) lalu menyimpulkan 30 | (n^5 - n) tanpa memeriksa mod 2 dan mod 3.</p>
  </details>
  <details>
  <summary><h3>B. Memanfaatkan perkalian m bilangan bulat berurutan dan sifat faktorial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B adalah memanfaatkan perkalian m bilangan bulat berurutan dan sifat faktorial dalam kerangka pembuktian keterbagian melalui sistem residu dan pengelompokan. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan keterbagian produk n(n+1)...(n+m-1) oleh m! serta menggunakan representasi koefisien binomial sebagai bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Sifat m! | prod_{i=0}^{m-1} (n + i); dekomposisi polinomial menjadi kombinasi linear bilangan berurutan; pemakaian untuk ekspresi pecahan yang harus bulat.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>C(n + m - 1, m) = n(n+1)...(n+m-1) / m! selalu bulat untuk semua n in Z, m &gt;= 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan polinomial target menjadi hasil kali beberapa bilangan berurutan. 2. Jika belum berurutan, pecah salah satu faktor menjadi jumlah dua suku agar membentuk produk berurutan (misal n(n-1)(n+1) = 3! * C(n+1, 3)). 3. Simpulkan keterbagian oleh m!.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan 24 | n(n^2 - 1)(n + 2)? Tulis n(n-1)(n+1)(n+2) = (n-1)n(n+1)(n+2) yaitu 4 bilangan bulat berurutan, sehingga habis dibagi 4! = 24. Untuk n(n^2 - 1)(3n + 2), tulis 3n + 2 = 3(n+2) - 4? Lebih rapi: (n-1)n(n+1)(n+2) + 2(n-1)n(n+1)... atau uji mod 8 dan mod 3. Latihan: buktikan 120 | (n^5 - 5n^3 + 4n) untuk semua n bulat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada identitas aljabar; bukti umum keutuhan koefisien binomial via rumus Legendre tidak diulang (Buku 04).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 9A; dipakai dalam Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan hasil kali 4 bilangan genap berurutan hanya habis dibagi 4! = 24, padahal nilainya habis dibagi 2^4 * 24 = 384.</p>
  </details>
  <details>
  <summary><h3>C. Pengelompokan pasangan invers modulo prima (gaya Teorema Wilson)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C adalah pengelompokan pasangan invers modulo prima (gaya teorema wilson) dalam kerangka pembuktian keterbagian melalui sistem residu dan pengelompokan. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasangkan elemen {2, 3, ..., p-2} dengan inversnya modulo p untuk membuktikan sifat pembilang jumlah pecahan harmonik dan kongruensi faktorial.</p>
  <h4>Poin bahasan</h4><p>Invers unik mod p; elemen swa-invers hanya 1 dan p - 1; identitas 1 + 1/2 + ... + 1/(p-1) ≡ 0 (mod p) untuk prima p paling kecil 3; Teorema Wolstenholme sebagai batas wawasan.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>(p - 1)! ≡ -1 (mod p); untuk setiap 1 &lt;= a &lt;= p - 1 terdapat tepat satu a^(-1) mod p sehingga a * a^(-1) ≡ 1 (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung prod atau sum atas Z_p^*, pasangkan setiap a dengan a^(-1) atau dengan p - a. Jika semua pasangan (a, p-a) dijumlahkan pada pecahan 1/a + 1/(p-a) = p / (a(p-a)), pembilang jelas habis dibagi p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan pembilang dari H_6 = 1 + 1/2 + 1/3 + 1/4 + 1/5 + 1/6 habis dibagi 7. Pasangkan (1 + 1/6) + (1/2 + 1/5) + (1/3 + 1/4) = 7/6 + 7/10 + 7/12 = 7 * (10 + 6 + 5) / 60 = 7 * 21 / 60 = 49/20. Pembilang 49 habis dibagi 7. Latihan: buktikan untuk setiap prima p &gt;= 3, p membagi pembilang dari 1 + 1/2 + ... + 1/(p-1) dalam bentuk paling sederhana.</p>
  <h4>Batas Cakupan</h4><p>Bukti Wolstenholme (p^2 membagi pembilang untuk p &gt;= 5) di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama (Burton, 2011, Bab 5.3; Andreescu dkk., 2007, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pasangan invers mod m pada m komposit tanpa mengecualikan elemen yang tidak koprima dengan m.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah pangkat 1^k + 2^k + ... + (p-1)^k modulo prima p</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D adalah jumlah pangkat 1^k + 2^k + ... + (p-1)^k modulo prima p dalam kerangka pembuktian keterbagian melalui sistem residu dan pengelompokan. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan jumlah pangkat k dari residu tak nol modulo p bernilai 0 jika (p - 1) tidak membagi k, dan -1 jika (p - 1) | k.</p>
  <h4>Poin bahasan</h4><p>Bukti penggeseran indeks a - lebih besar dari ga mod p menggunakan bilangan tak nol yang membuat g^k ≢ 1 (mod p); kasus khusus k = 1, 2, ..., p - 2.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>S_k = sum_{a=1}^{p-1} a^k mod p: bernilai -1 jika (p - 1) | k, dan 0 jika (p - 1) tidak membagi k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika (p-1) tidak membagi k, pilih g sehingga g^k ≢ 1 (mod p). Karena {ga mod p} adalah permutasi dari {a mod p}, g^k S_k ≡ S_k (mod p) =&gt; (g^k - 1) S_k ≡ 0 (mod p) =&gt; S_k ≡ 0 (mod p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk p = 7 dan k = 3, hitung 1^3+2^3+3^3+4^3+5^3+6^3 = 1+8+27+64+125+216 = 441 = 7 * 63 ≡ 0 (mod 7). Untuk k = 6, setiap suku ≡ 1 (mod 7), sehingga jumlah = 6 ≡ -1 (mod 7). Latihan: buktikan bahwa untuk prima p &gt;= 5, p membagi 1^2 + 2^2 + ... + (p-1)^2 dan periksa p = 3.</p>
  <h4>Batas Cakupan</h4><p>Keberadaan akar primitif g untuk setiap prima p diasumsikan sebagai fakta (bukti penuh di Buku 13).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 9C; sangat berguna untuk soal jumlah mod p pada olimpiade.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecualian p = 2 atau p = 3 (pada p = 3, k = 2 = p - 1 sehingga 1^2 + 2^2 = 5 ≡ -1 mod 3, bukan 0).</p>
  </details>
  <details>
  <summary><h3>E. Pengelompokan tanda dan kongruensi koefisien binomial (gaya Lucas sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E adalah pengelompokan tanda dan kongruensi koefisien binomial (gaya lucas sederhana) dalam kerangka pembuktian keterbagian melalui sistem residu dan pengelompokan. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan (a + b)^p ≡ a^p + b^p (mod p) dan memanfaatkannya untuk ekspansi serta keterbagian barisan berpangkat.</p>
  <h4>Poin bahasan</h4><p>Keterbagian p | C(p, k) untuk 1 paling besar k paling besar p - 1; identitas Freshman's Dream mod p; akibat C(p^m, k) ≡ 0 (mod p) untuk 1 paling besar k paling besar p^m - 1.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>(x + y)^p ≡ x^p + y^p (mod p) untuk p prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buktikan p membagi pembilang p! namun tidak membagi penyebut k!(p-k)! untuk 1 &lt;= k &lt;= p - 1. 2. Ekspansi (x + y)^p dengan binomial dan hilangkan semua suku tengah mod p. 3. Iterasi untuk pangkat p^m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung (a + b)^5 mod 5 = a^5 + b^5 (mod 5). Sebagai akibat, untuk p prima, C(2p, p) = 2 (mod p) karena (1 + x)^(2p) ≡ (1 + x^p)^2 = 1 + 2x^p + x^(2p) (mod p). Latihan: buktikan C(3p, p) ≡ 3 (mod p) untuk setiap prima p.</p>
  <h4>Batas Cakupan</h4><p>Teorema Lucas penuh untuk basis p sembarang berada pada cabang Kombinatorika/Teori Bilangan Lanjut (Buku 04).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: sifat prima membagi hasil kali (Burton, 2011, Bab 3.1). Dipakai pada konstruksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan (x + y)^m ≡ x^m + y^m (mod m) untuk m komposit (contoh gagal: (1+1)^4 = 16 ≡ 0 != 2 mod 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Paritas, Valuasi 2-Adik Ringkas, dan Penurunan Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan paritas (genap-ganjil), pengurutan jumlah pangkat dua v_2(n), serta argumen penurunan (descent) paling sederhana untuk menutup persamaan bulat. Pembahasan metode turun-tak-hingga lanjutan dan LTE berada di luar cakupan buku ini (masing-masing milik Buku 23 dan Buku 36).</p>
  <details>
  <summary><h3>A. Analisis paritas untuk melumpuhkan persamaan dan masalah papan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A adalah analisis paritas untuk melumpuhkan persamaan dan masalah papan dalam kerangka paritas, valuasi 2-adik ringkas, dan penurunan awal. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan aturan penjumlahan dan perkalian genap-ganjil untuk menggugurkan persamaan Diophantine maupun mengunci jumlah langkah genap pada operasi.</p>
  <h4>Poin bahasan</h4><p>Aritmetika Z/2Z; paritas jumlah ganjil; paritas inversi pada permutasi sederhana; kombinasi paritas dengan mod 4.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>genap ± genap = genap, ganjil ± ganjil = genap, genap ± ganjil = ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ganti setiap variabel dengan 0 (genap) atau 1 (ganjil). 2. Periksa kombinasi paritas yang membuat ruas kiri sama dengan ruas kanan. 3. Jika tak ada yang cocok, persamaan mustahil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinjau persamaan x^2 + y^2 + z^2 = 2xyz untuk bilangan bulat x, y, z. Karena ruas kanan genap, banyaknya variabel ganjil di antara x, y, z harus 0 atau 2. Jika tepat dua variabel ganjil, ruas kiri kongruen 1 + 1 + 0 = 2 (mod 4), sedangkan ruas kanan memuat faktor 2 kali bilangan genap sehingga kongruen 0 (mod 4), terjadi kontradiksi. Dengan demikian ketiga variabel wajib genap. Latihan: gunakan paritas dan residu kuadrat mod 4 untuk membuktikan persamaan x^2 + y^2 = 2022 tidak memiliki solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Paritas hanya merupakan penyaring terkasar; sering kali harus segera ditingkatkan ke mod 4 atau mod 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung Bab 6 Subbab B; menyiapkan langkah penurunan pada Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di paritas padahal mod 4 langsung membongkar kontradiksi.</p>
  </details>
  <details>
  <summary><h3>B. Notasi ringkas valuasi 2-adik v_2(n) dan perbandingan pangkat 2</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B adalah notasi ringkas valuasi 2-adik v_2(n) dan perbandingan pangkat 2 dalam kerangka paritas, valuasi 2-adik ringkas, dan penurunan awal. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai notasi v_2(n) (pangkat tertinggi 2 yang membagi n) secara konsisten untuk menyeimbangkan kedua ruas persamaan.</p>
  <h4>Poin bahasan</h4><p>Definisi v_2(n) untuk n != 0; sifat v_2(ab) = v_2(a) + v_2(b); sifat ultra-metrik v_2(a + b) paling kecil min(v_2(a), v_2(b)) dengan kesamaan bila v_2(a) != v_2(b).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>v_2(n) = k &lt;=&gt; 2^k | n dan 2^(k+1) tidak membagi n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung v_2 dari setiap suku di kedua ruas. 2. Gunakan sifat kesamaan saat dua valuasi berbeda untuk menyederhanakan v_2 jumlah. 3. Bandingkan paritas v_2(LHS) dan v_2(RHS) (misal v_2(a^2) selalu genap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan sqrt(2) irasional dengan v_2: jika a^2 = 2b^2 (a, b &gt;= 1), maka v_2(a^2) = 2 v_2(a) (genap) sedangkan v_2(2b^2) = 1 + 2 v_2(b) (ganjil), kontradiksi! Contoh lain: pada 1/2 + 1/3 + ... + 1/n, suku dengan v_2(k) tunggal tertinggi mendominasi sehingga jumlah tak pernah bulat untuk n &gt;= 2. Latihan: buktikan v_2(1 + 1/2 + ... + 1/10) = -3 (yakni penyebut paling sederhana habis dibagi 8).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada v_2 dan perbandingan v_p dasar; teorema Lifting the Exponent (LTE) untuk v_p(x^n ± y^n) adalah cakupan Buku 36.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Bab 3 Subbab E dan Bab 7 Subbab C (Andreescu dkk., 2007, Bab 1.5).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan v_2(a + b) = min(v_2(a), v_2(b)) ketika v_2(a) = v_2(b) (contoh gagal: v_2(3) = v_2(5) = 0, tetapi v_2(3+5) = 3 &gt; 0).</p>
  </details>
  <details>
  <summary><h3>C. Skema penurunan awal (basic descent) dari solusi positif terkecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C adalah skema penurunan awal (basic descent) dari solusi positif terkecil dalam kerangka paritas, valuasi 2-adik ringkas, dan penurunan awal. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang argumen kontradiksi dengan memilih solusi bulat positif yang meminimalkan satu kuantitas (x atau x + y + z) lalu memproduksi solusi lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Prinsip keterurutan baik (Well-Ordering Principle) pada N; konstruksi tripel baru (x/2, y/2, z/2) dari solusi semula; penutup bahwa tak ada solusi positif.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika himpunan solusi positif S tak kosong, maka terdapat elemen minimal s_0 in S.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan himpunan solusi bulat positif tak kosong. 2. Pilih solusi dengan nilai x + y + z (atau |x|) paling kecil. 3. Buktikan lewat paritas atau mod p bahwa semua variabel habis dibagi p. 4. Bagi semua variabel dengan p dan tunjukkan hasilnya tetap solusi yang jauh lebih kecil — kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan x^2 + y^2 = 3z^2 tidak memiliki solusi bulat selain (0, 0, 0). Andaikan ada solusi bulat tak nol, lalu pilih solusi dengan nilai |x| + |y| + |z| &gt; 0 terkecil. Karena kuadrat mod 3 hanya bernilai 0 atau 1, persamaan x^2 + y^2 ≡ 0 (mod 3) memaksa 3 | x dan 3 | y. Tulis x = 3x_1 dan y = 3y_1 sehingga 9(x_1^2 + y_1^2) = 3z^2, atau 3(x_1^2 + y_1^2) = z^2, yang memaksa 3 | z. Dengan menulis z = 3z_1 diperoleh x_1^2 + y_1^2 = 3z_1^2 dengan |x_1| + |y_1| + |z_1| = (|x| + |y| + |z|)/3 &lt; |x| + |y| + |z|, kontradiksi. Latihan: terapkan penurunan serupa mod 7 untuk membuktikan x^3 + 2y^3 + 4z^3 = 0 hanya memiliki solusi bulat (0, 0, 0).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas penurunan pembagian langsung (linear scaling); Vieta jumping dan Fermat descent untuk pangkat empat merupakan cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Merujuk prinsip keterurutan baik (Burton, 2011, Bab 1.1) dan menyiapkan jembatan ke Bab 12 (Ekstremal).</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan solusi trivial (0, 0, 0) sebelum memilih solusi positif terkecil (karena 0/2 = 0 bukan bilangan yang lebih kecil).</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan pangkat prima ganjil v_p pada persamaan produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D adalah menyeimbangkan pangkat prima ganjil v_p pada persamaan produk dalam kerangka paritas, valuasi 2-adik ringkas, dan penurunan awal. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan ketunggalan faktorisasi prima pada produk koprima A * B = k^m untuk menyimpulkan A dan B masing-masing berpangkat m.</p>
  <h4>Poin bahasan</h4><p>Lemma jika gcd(A, B) = 1 dan A * B = k^m (di N), maka A = u^m dan B = v^m; penerapan pada persamaan x^2 + 1 = 2y^n dan tripel Pythagoras primitif.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>gcd(A, B) = 1, A &gt; 0, B &gt; 0, A * B = k^m =&gt; terdapat u, v &gt; 0 sehingga A = u^m dan B = v^m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan persamaan menjadi A * B = k^m. 2. Hitung d = gcd(A, B) dan pastikan d kecil atau 1. 3. Jika d = 1, simpulkan langsung A = u^m dan B = v^m lalu selesaikan sistem baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x(x + 1) = y^2 di bulat positif, karena gcd(x, x + 1) = 1 dan keduanya positif, wajib x = u^2 dan x + 1 = v^2. Selisih v^2 - u^2 = 1 tak punya solusi bulat positif (v - u = v + u = 1 memberi u = 0). Latihan: gunakan lemma ini untuk membuktikan x(x + 2) = y^2 tidak punya solusi bulat positif.</p>
  <h4>Batas Cakupan</h4><p>Wajib memeriksa syarat tanda positif (jika A, B boleh negatif dan m genap, -1 * -1 = 1 bukan kuadrat masing-masing) dan syarat gcd(A, B) = 1.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 1 Subbab A dengan prinsip v_p pada Subbab 10B (Niven dkk., 1991, Bab 1.3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan A dan B masing-masing kuadrat ketika gcd(A, B) = 2 (contoh gagal: 2 * 8 = 16 = 4^2, tetapi 2 dan 8 bukan kuadrat).</p>
  </details>
  <details>
  <summary><h3>E. Paritas bertingkat pada koefisien binomial dan barisan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E adalah paritas bertingkat pada koefisien binomial dan barisan sederhana dalam kerangka paritas, valuasi 2-adik ringkas, dan penurunan awal. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan paritas nilai C(n, k) untuk kasus dasar (n = 2^m - 1, k = 1, 2) memakai valuasi 2-adik.</p>
  <h4>Poin bahasan</h4><p>Fakta C(2^m - 1, k) selalu ganjil untuk setiap 0 paling besar k paling besar 2^m - 1; perhitungan v_2(n!) lewat jumlah floor n / 2^i.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>v_2(n!) = floor(n/2) + floor(n/4) + floor(n/8) + ... = n - s_2(n), dengan s_2(n) jumlah digit 1 biner dari n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah C(n, k) ganjil, hitung v_2(C(n, k)) = s_2(k) + s_2(n - k) - s_2(n). Bernilai 0 tepat jika tidak ada 'carry' (penyimpanan) saat menjumlahkan k dan n - k dalam basis 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 7 = (111)_2, s_2(7) = 3. Untuk setiap 0 &lt;= k &lt;= 7, biner k dan 7 - k selalu komplemen tanpa carry sehingga C(7, k) semuanya ganjil (1, 7, 21, 35, 35, 21, 7, 1). Latihan: tentukan banyaknya bilangan ganjil pada baris ke-12 segitiga Pascal (n = 12 = 1100_2).</p>
  <h4>Batas Cakupan</h4><p>Rumus penuh Legendre untuk prima p ganjil dan ekspansi p-adik umum menjadi cakupan Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 10B dan Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira n = 2^m membuat seluruh C(2^m, k) ganjil (justru seluruhnya genap kecuali k = 0 dan k = 2^m).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Prinsip Rumah Merpati pada Residu dan Keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menggabungkan Prinsip Rumah Merpati (Pigeonhole Principle) dengan kelas residu modulo n untuk membuktikan klaim eksistensi bilangan yang habis dibagi n atau dua elemen berselisih kelipatan n tanpa perlu mengonstruksinya secara eksplisit.</p>
  <details>
  <summary><h3>A. Merpati pada kelas residu: dua bilangan berselisih kelipatan n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A adalah merpati pada kelas residu: dua bilangan berselisih kelipatan n dalam kerangka prinsip rumah merpati pada residu dan keterbagian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa dari n + 1 bilangan bulat sembarang pasti terdapat dua bilangan yang selisihnya habis dibagi n.</p>
  <h4>Poin bahasan</h4><p>Pemetaan setiap bilangan ke sisa pembagian mod n (n kotak); pengidentifikasian n + 1 merpati; perluasan ke kasus k*n + 1 merpati untuk k + 1 bilangan seragam.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak: Z/nZ = {0, 1, ..., n - 1} sebanyak n; merpati: n + 1 bilangan; kesimpulan: terdapat a_i, a_j (i != j) dengan n | (a_i - a_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kotak sebagai kelas residu modulo n. 2. Identifikasi minimal n + 1 objek (merpati). 3. Simpulkan dua objek jatuh di kotak sama sehingga selisihnya kelipatan n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 6 bilangan bulat sembarang, selalu ada dua yang selisihnya habis dibagi 5. Bahkan dari 6 bilangan bulat, jika 5 bukan prima pun tetap berlaku. Latihan: buktikan dari 10 bilangan bulat sembarang terdapat dua bilangan yang selisih kuadratnya habis dibagi 16 (petunjuk: hitung banyaknya residu kuadrat mod 16).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjamin eksistensi dua bilangan dengan selisih kelipatan n; tidak menentukan posisi indeks keduanya.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama (Larson, 1983, Bab 2.1; Andreescu dkk., 2007, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Salah memilih jumlah kotak (misal menganggap residu kuadrat mod 8 ada 8 kotak, padahal hanya 3 kotak {0, 1, 4}).</p>
  </details>
  <details>
  <summary><h3>B. Jumlah parsial barisan (subarray sum) yang habis dibagi n</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B adalah jumlah parsial barisan (subarray sum) yang habis dibagi n dalam kerangka prinsip rumah merpati pada residu dan keterbagian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan dari n bilangan bulat sembarang terdapat sub-barisan berurutan tak kosong yang jumlahnya habis dibagi n.</p>
  <h4>Poin bahasan</h4><p>Konstruksi n jumlah parsial S_1, S_2, ..., S_n; kasus 0 masuk di salah satu S_k vs dua S_i ≡ S_j (mod n); penyesuaian jika jumlah harus tidak nol.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>S_k = a_1 + a_2 + ... + a_k untuk 1 &lt;= k &lt;= n; S_j - S_i = a_{i+1} + ... + a_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan S_0 = 0 dan S_k = a_1 + ... + a_k (1 &lt;= k &lt;= n), total n + 1 bilangan. 2. Masukkan ke n kotak residu mod n. 3. Ada 0 &lt;= i &lt; j &lt;= n dengan S_i ≡ S_j (mod n), sehingga jumlah sub-barisan a_{i+1} + ... + a_j habis dibagi n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada barisan (3, 1, 4, 2, 7) dengan n = 5, S_0=0, S_1=3, S_2=4, S_3=8≡3 (mod 5). Karena S_1 ≡ S_3 (mod 5), sub-barisan a_2 + a_3 = 1 + 4 = 5 habis dibagi 5. Latihan: terapkan pada barisan (2, 5, 1, 6, 3, 4) dengan n = 6.</p>
  <h4>Batas Cakupan</h4><p>Hasil hanya berupa sub-barisan yang berurutan (contiguous); untuk himpunan bagian tak berurutan hasilnya bahkan bisa lebih kuat namun memerlukan argumen berbeda.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 11A; sering dipadukan dengan konstruksi bilangan repunit (Subbab 11C).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan S_0 = 0 sehingga hanya memiliki n merpati untuk n kotak dan argumen gagal saat tak ada S_k ≡ 0.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan eksistensi kelipatan berbentuk 111...1000...0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C adalah membuktikan eksistensi kelipatan berbentuk 111...1000...0 dalam kerangka prinsip rumah merpati pada residu dan keterbagian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa untuk setiap bilangan asli n terdapat kelipatan positif n yang hanya tersusun dari digit 0 dan 1 (atau hanya digit 1 bila gcd(n, 10) = 1).</p>
  <h4>Poin bahasan</h4><p>Barisan repunit R_k = (10^k - 1)/9; penerapan rumah merpati pada R_1, ..., R_{n+1} mod n; pembatalan faktor 10^i bila gcd(n, 10) = 1.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>R_k = 11...1 (k buah digit 1); selisih R_j - R_i = 11...100...0 = 10^i * R_{j-i}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tinjau n + 1 bilangan repunit R_1, R_2, ..., R_{n+1}. 2. Menurut rumah merpati, ada 1 &lt;= i &lt; j &lt;= n + 1 dengan R_i ≡ R_j (mod n). 3. Maka n | (R_j - R_i) = 10^i R_{j-i}, yang hanya berisi digit 1 dan 0. Jika gcd(n, 10) = 1, coret 10^i untuk mendapat kelipatan berisi digit 1 saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 7, R_1..R_7 mod 7 memberi 1, 4, 6, 5, 2, 0, 1. Didapat R_6 = 111111 = 7 * 15873 (berisi digit 1 saja). Untuk n = 12, gcd(12, 10) = 2 sehingga perlu digit 0 di ekor: 11100 = 12 * 925. Latihan: buktikan untuk setiap n yang koprima dengan 10 terdapat kelipatan n yang terdiri atas digit 7 saja? (Cek: bila n = 7 cukup 7; secara umum 7 * R_k).</p>
  <h4>Batas Cakupan</h4><p>Tidak menentukan panjang repunit terkecil (yang merupakan ordo 10 modulo 9n, dibahas pada Buku 36).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Subbab 11A-11B (Larson, 1983, Bab 2.1).</p>
  <h4>Kesalahan umum</h4><p>Mencoret faktor 10^i saat n habis dibagi 2 atau 5 (contoh gagal: tak ada kelipatan 2 yang hanya berdigit 1).</p>
  </details>
  <details>
  <summary><h3>D. Rumah merpati pada pasangan komplemen (jumlah atau selisih tetap)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D adalah rumah merpati pada pasangan komplemen (jumlah atau selisih tetap) dalam kerangka prinsip rumah merpati pada residu dan keterbagian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendesain kotak pasangan seperti {r, m - r} sehingga dua merpati pada kotak yang sama menjamin m | (a_i - a_j) atau m | (a_i + a_j).</p>
  <h4>Poin bahasan</h4><p>Pembentukan kotak tunggal {0} dan {m/2} (bila m genap) serta kotak pasangan {1, m-1}, {2, m-2}, ...; penghitungan tepat jumlah kotak floor(m/2) + 1.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak kotak residu simetris mod m adalah floor(m/2) + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan residu mod m menjadi pasangan yang berjumlah 0 mod m. 2. Hitung banyaknya kotak C = floor(m/2) + 1. 3. Dari C + 1 bilangan bulat, pasti ada dua bilangan di kotak sama; jika residu sama maka selisihnya kelipatan m, jika komplemen maka jumlahnya kelipatan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 52 bilangan bulat sembarang, selalu ada dua yang jumlah atau selisihnya habis dibagi 100. Kotak: {0}, {50}, dan {k, 100 - k} untuk k = 1..49, total 1 + 1 + 49 = 51 kotak. Karena 52 &gt; 51, terbukti! Latihan: berapa minimum banyaknya bilangan bulat yang menjamin adanya dua bilangan berjumlah atau berselisih kelipatan 15?</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan disjungsi (jumlah ATAU selisih kelipatan m), tidak bisa menentukan yang mana tanpa syarat tambahan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 11A (Andreescu dkk., 2007, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan kotak tunggal {0} dan {m/2} sehingga salah menghitung jumlah kotak menjadi m/2.</p>
  </details>
  <details>
  <summary><h3>E. Rumah merpati pada pangkat prima dan penjamin bilangan koprima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E adalah rumah merpati pada pangkat prima dan penjamin bilangan koprima dalam kerangka prinsip rumah merpati pada residu dan keterbagian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan kotak pasangan bilangan berurutan {2k-1, 2k} atau bagian ganjil m = n / 2^v untuk membuktikan keberadaan elemen yang saling membagi atau saling koprima.</p>
  <h4>Poin bahasan</h4><p>Dari n + 1 bilangan di {1, ..., 2n} pasti ada dua yang berurutan (jadi koprima) dan dua yang satu membagi yang lain (kotak bagian ganjil).. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap x in {1, ..., 2n} ditulis unik sebagai x = 2^a * b dengan b ganjil in {1, 3, ..., 2n - 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan satu membagi lainnya, tetapkan kotak berdasarkan bagian ganjil b (tepat n kotak). Karena ada n + 1 bilangan, dua bilangan memiliki b sama: 2^(a_1) b dan 2^(a_2) b; yang berpangkat lebih kecil pasti membagi yang lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 5, dari 6 bilangan dalam {1, ..., 10}, kotak bagian ganjilnya {1}, {3}, {5}, {7}, {9} (5 kotak). Contoh pilihan {2, 3, 5, 7, 9, 10}: 5 dan 10 berbagi b = 5 sehingga 5 | 10. Latihan: buktikan bahwa himpunan {1, 3, 5, ..., 2n - 1} menunjukkan batas n bilangan adalah tajam (tidak bisa diturunkan menjadi n).</p>
  <h4>Batas Cakupan</h4><p>Metode kotak bagian ganjil hanya berlaku untuk rentang [1, 2n] (atau secara umum batas dengan pemisahan faktor 2).</p>
  <h4>Keterkaitan</h4><p>Menyambung valuasi 2-adik Bab 10 Subbab B; menyiapkan contoh ketajaman batas untuk Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Keliru menyimpulkan dua bilangan di kotak {2k-1, 2k} saling membagi (sebenarnya mereka saling koprima).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Prinsip Ekstremal pada Konfigurasi Bilangan Bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi memilih elemen ekstrem (terkecil, terbesar, terdekat, atau berjarak minimum) dari sebuah konfigurasi bilangan bulat berhingga untuk membongkar struktur tersembunyi atau melahirkan kontradiksi.</p>
  <details>
  <summary><h3>A. Memilih nilai minimum atau maksimum dari himpunan solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A adalah memilih nilai minimum atau maksimum dari himpunan solusi dalam kerangka prinsip ekstremal pada konfigurasi bilangan bulat. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan pilihan elemen ekstrem yang tepat sehingga seluruh elemen tetangga harus memenuhi ketaksamaan satu arah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan prinsip keterurutan baik pada N vs himpunan berhingga; memilih max(a_i) vs min(a_i) sesuai tanda pertaksamaan; kasus rata-rata yang memaksa seluruh elemen sama.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika S subset Z berhingga tak kosong, maka min(S) dan max(S) keduanya ada dan termuat dalam S.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih a_max = max(S) (atau a_min = min(S)). 2. Terapkan syarat soal pada a_max. 3. Tunjukkan bahwa syarat memaksa elemen lain lebih besar dari a_max (kontradiksi) atau sama persis dengannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika setiap bilangan asli dalam sebuah kelompok berhingga sama dengan rata-rata seluruh tetangganya, pilih angka terbesar M. Karena M = rata-rata tetangga yang semuanya &lt;= M, setiap tetangga wajib bernilai M. Dengan konektivitas, seluruh angka sama. Latihan: buktikan tidak ada himpunan berhingga tak kosong dari bilangan bulat positif yang setiap elemennya habis membagi jumlah dua elemen terbesar lainnya dalam bentuk ketat? (Atau: buktikan tidak ada bilangan bulat positif a_1 &lt; ... &lt; a_n dengan semua rata-rata dua elemen selalu di luar rentang kecuali tunggal).</p>
  <h4>Batas Cakupan</h4><p>Pada himpunan tak berhingga di Z (dengan anggota negatif), elemen maksimum/minimum belum tentu ada sehingga harus diuji apakah himpunan terbatas.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan prinsip keterurutan baik Bab 10 Subbab C (Larson, 1983, Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Memakai elemen minimum pada himpunan bilangan rasional positif yang tidak memiliki elemen terkecil.</p>
  </details>
  <details>
  <summary><h3>B. Memilih pasangan bilangan dengan selisih atau hasil bagi terkecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B adalah memilih pasangan bilangan dengan selisih atau hasil bagi terkecil dalam kerangka prinsip ekstremal pada konfigurasi bilangan bulat. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan soal yang melibatkan syarat antar-semua-pasangan dengan memfokuskan argumen pada dua elemen yang paling dekat satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Pengurutan a_1 kurang dari a_2 kurang dari ... kurang dari a_n; pengamatan selisih terkecil terjadi di antara elemen berurutan; kombinasi dengan syarat keterbagian.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a_1 &lt;= a_2 &lt;= ... &lt;= a_n, maka min_{i&lt;j} (a_j - a_i) = min_{1&lt;=i&lt;n} (a_{i+1} - a_i).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan seluruh elemen a_1 &lt; a_2 &lt; ... &lt; a_n. 2. Pilih dua elemen dengan selisih positif terkecil d = a_{k+1} - a_k. 3. Terapkan operasi soal pada pasangan itu untuk memperoleh elemen baru dengan selisih lebih kecil dari d (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah himpunan S berisi bilangan bulat positif dan tertutup terhadap selisih positif |x - y| (untuk x != y), pilih d = elemen positif terkecil di S. Setiap elemen x di S harus habis dibagi d (jika x = qd + r dengan 0 &lt; r &lt; d, pengurangan berulang menghasilkan r in S dengan r &lt; d, kontradiksi!). Jadi S terdiri dari kelipatan d. Latihan: buktikan hal serupa untuk himpunan terbatas bilangan bulat dengan syarat |a - b| in S.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konstruksi barisan padat (dense) pada bilangan real irasional.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 12A; terhubung langsung ke algoritma Euclidean (Burton, 2011, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecualikan kasus x = y sehingga menghasilkan 0 sebagai 'elemen positif terkecil'.</p>
  </details>
  <details>
  <summary><h3>C. Mengoptimalkan nilai gcd atau lcm ekstrem antar-pasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C adalah mengoptimalkan nilai gcd atau lcm ekstrem antar-pasangan dalam kerangka prinsip ekstremal pada konfigurasi bilangan bulat. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis konfigurasi dengan memilih pasangan yang menghasilkan nilai gcd(a, b) terbesar atau terkecil.</p>
  <h4>Poin bahasan</h4><p>Kaidah jika gcd(a, b) = d dan d | (a - b), maka d paling besar a - b untuk a lebih besar dari b; batas maksimum gcd atas dua elemen dari himpunan {1, ..., n}.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 1 &lt;= a &lt; b &lt;= n, selalu berlaku gcd(a, b) &lt;= b - a &lt;= floor(n/2) bila a, b bukan kelipatan sama? (Lebih akurat: karena a, b kelipatan d dan b &gt;= 2d, maka d &lt;= b/2 &lt;= floor(n/2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Misalkan d = max gcd(a_i, a_j) untuk i != j. 2. Karena keduanya kelipatan d yang berbeda, yang lebih besar &gt;= 2d sehingga d &lt;= n/2. 3. Periksa kasus kesamaan ketika (a, b) = (d, 2d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk setiap dua bilangan berbeda a, b di {1, 2, ..., 100}, nilai maksimum gcd(a, b) adalah 50 (dicapai oleh pasangan 50 dan 100). Jika harus memilih 3 bilangan berbeda, bilangan terbesar &gt;= 3d sehingga max gcd &lt;= floor(100/3) = 33 (dicapai oleh 33, 66, 99). Latihan: tentukan nilai maksimum gcd dari k bilangan bulat berbeda dalam {1, ..., n}.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada FPB antar-elemen dalam rentang terbatas; estimasi asimtotik rata-rata gcd bukan cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat keterbagian Bab 5 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengira maksimum gcd dua bilangan berbeda di {1..100} adalah 100 (lupa syarat berbeda memaksa b &gt;= 2d).</p>
  </details>
  <details>
  <summary><h3>D. Menutup ketaksamaan siklik dengan memilih variabel terbesar/terkecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D adalah menutup ketaksamaan siklik dengan memilih variabel terbesar/terkecil dalam kerangka prinsip ekstremal pada konfigurasi bilangan bulat. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan bahwa pada sistem keterbagian siklik seperti a | (b + 1), b | (c + 1), c | (a + 1), penguncian elemen terbesar memaksa seluruh solusi menjadi kecil.</p>
  <h4>Poin bahasan</h4><p>Memecah kasus a paling besar b paling besar c; substitusi batas atas c paling besar a + 1 atau c | (a + 1); pemeriksaan lengkap beberapa tripel kecil.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika c = max(a, b, c) &gt;= 1 dan c | (a + 1), maka c &lt;= a + 1 &lt;= c + 1 sehingga c = a atau c = a + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tanpa mengurangi keumuman (siklik), pilih c sebagai variabel terbesar. 2. Gunakan sifat c | (a + 1) =&gt; c &lt;= a + 1. 3. Karena a &lt;= c, hanya ada dua kasus: c = a atau c = a + 1. 4. Selesaikan kedua kasus secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan sistem a | (b + 1), b | (c + 1), c | (a + 1) untuk bulat positif dengan c terbesar. Jika c = a + 1, maka a &lt;= b &lt;= a + 1: subkasus b = a memberi a | (a + 1) =&gt; a = 1 =&gt; (1, 1, 2); subkasus b = a + 1 memberi (a+1) | (a+2) =&gt; a = 0 (gugur). Jika c = a, maka a = b = c (tidak mungkin bila diminta berbeda; bila boleh sama, a | (a+1) =&gt; a = 1 =&gt; (1, 1, 1)). Latihan: selesaikan a | b, b | (c + 1), c | (a + 1) untuk a, b, c bulat positif.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan asumsi c terbesar boleh dilakukan pada sistem siklik, namun dilarang pada sistem yang tidak simetris/siklik tanpa memeriksa semua 3 kemungkinan elemen terbesar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 5 Subbab F dengan Subbab 12A (Andreescu dkk., 2007, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan a &lt;= b &lt;= c pada sistem siklik 3 variabel (yang sah hanya memilih satu elemen terbesar c, lalu membiarkan urutan a dan b bebas).</p>
  </details>
  <details>
  <summary><h3>E. Ekstremal pada jumlah faktor prima atau indeks proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E adalah ekstremal pada jumlah faktor prima atau indeks proses dalam kerangka prinsip ekstremal pada konfigurasi bilangan bulat. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih objek yang meminimalkan Omega(n) (banyak faktor prima dengan multiplisitas) atau indeks langkah pertama munculnya sifat baru.</p>
  <h4>Poin bahasan</h4><p>Indeks pertama k dimana sifat berubah (first switch); objek dengan faktorisasi terpendek; penggunaan dalam pembuktian ketunggalan atau penyangkalan.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Omega(n) = sum e_i untuk n = prod p_i^{e_i}; elemen minimal menurut Omega(n) tak dapat dipecah menjadi faktor lebih sederhana yang mempertahankan sifat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Andaikan terdapat contoh penyangkal terhadap teorema. 2. Pilih contoh penyangkal dengan nilai n (atau Omega(n)) paling kecil. 3. Pecah menjadi bagian lebih kecil dan buktikan salah satu bagian tetap menjadi contoh penyangkal — kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bukti keberadaan faktorisasi prima: andaikan ada bilangan bulat &gt;= 2 yang bukan prima dan tak dapat difaktorkan menjadi prima. Pilih yang terkecil m. Karena m komposit, m = ab dengan 2 &lt;= a, b &lt; m. Karena minimal, a dan b masing-masing produk prima sehingga m = ab juga produk prima, kontradiksi! Latihan: gunakan prinsip ekstremal untuk membuktikan bahwa setiap bilangan bulat &gt;= 2 memiliki faktor prima terkecil p &lt;= sqrt(n) bila ia komposit.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan eksistensi faktorisasi; pembuktian ketunggalan memerlukan Lemma Euclid (Burton, 2011, Bab 3.1).</p>
  <h4>Keterkaitan</h4><p>Dasar logika dari seluruh Bab 10 Subbab C dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan minimalitas n tanpa memastikan bahwa pecahan a dan b benar-benar masih berada di domain (&gt;= 2).</p>
  </details>
  <details>
  <summary><h3>F. Ekstremal dalam pemilihan subhimpunan bilangan dengan jumlah tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12F adalah ekstremal dalam pemilihan subhimpunan bilangan dengan jumlah tertentu dalam kerangka prinsip ekstremal pada konfigurasi bilangan bulat. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan sifat kepadatan atau cakupan jumlah subhimpunan dengan membuang elemen terbesar dan menerapkan induksi/ekstremal.</p>
  <h4>Poin bahasan</h4><p>Kriteria bilangan praktis (k paling besar 1 + S_{k-1}); pemilihan elemen terkecil yang tidak bisa direpresentasikan; penjumlahan parsial maksimal.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 1 = a_1 &lt;= a_2 &lt;= ... &lt;= a_n dan a_{k+1} &lt;= 1 + sum_{i=1}^k a_i untuk tiap k, maka seluruh bilangan 1..sum a_i dapat dibentuk sebagai jumlah subhimpunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan barisan. 2. Andaikan ada bilangan bulat positif yang gagal dibentuk; pilih yang terkecil M. 3. Karena a_j &lt;= M &lt; a_{j+1}, gunakan M - a_j &lt; M yang dapat dibentuk tanpa a_j (periksa ketaksamaan) untuk mendapat kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan beban {1, 2, 4, 8, 16}, setiap bilangan dari 1 sampai 31 dapat dibentuk karena setiap beban tepat 1 + jumlah beban sebelumnya (16 = 1 + 15). Latihan: buktikan bahwa himpunan {1, 2, 4, 6} dapat membentuk seluruh bilangan bulat dari 1 sampai 13.</p>
  <h4>Batas Cakupan</h4><p>Representasi biner unik adalah kasus khusus batas ketat; subbab ini membahas syarat umum untuk barisan non-eksponensial.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke konstruksi barisan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa elemen a_j yang dikurangkan belum terpakai di representasi M - a_j (dicegah dengan membatasi rentang sum_{i=1}^{j-1} a_i &gt;= M - a_j).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Invarian Aritmetik pada Proses dan Permainan Bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep invarian: suatu kuantitas aritmetik (biasanya residu modulo m, paritas, atau hasil kali yang digeser) yang nilainya sama persis sebelum dan sesudah setiap langkah operasi yang diizinkan.</p>
  <details>
  <summary><h3>A. Definisi invarian dan pola baku pembuktian ketidaktercapaian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A adalah definisi invarian dan pola baku pembuktian ketidaktercapaian dalam kerangka invarian aritmetik pada proses dan permainan bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang bukti 3 langkah untuk menyatakan sebuah kondisi akhir mustahil dicapai dari kondisi awal melalui operasi yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Ruang keadaan S; fungsi invarian I: S - lebih besar dari V; bukti I(T(s)) = I(s) untuk setiap transisi; perbandingan I(s_awal) != I(s_akhir).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>I invarian &lt;=&gt; untuk setiap transisi legal s -&gt; s', berlaku I(s') = I(s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rumuskan kuantitas I(s) secara eksplisit. 2. Buktikan secara aljabar bahwa setiap langkah operasi menjaga nilai I tetap (baik karena pembatalan langsung maupun mod m). 3. Hitung I(s_awal) dan I(s_akhir), tunjukkan keduanya berbeda, lalu simpulkan kondisi akhir mustahil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada papan tertulis 1, 2, ..., 10. Setiap langkah pilih dua angka a, b dan ganti dengan |a - b|. Bisakah angka terakhir 0? Invarian I = paritas jumlah seluruh angka di papan (karena |a - b| ≡ a + b mod 2). Awalnya 1+2+...+10 = 55 (ganjil). Akhirnya 0 (genap). Karena 1 != 0 (mod 2), mustahil! Latihan: bisakah angka terakhir bernilai 0 jika dimulai dari 1, 2, ..., 11?</p>
  <h4>Batas Cakupan</h4><p>Invarian hanya membuktikan ketidaktercapaian (keadaan yang berbeda nilai I pasti mustahil); kesamaan nilai I tidak otomatis membuktikan keadaan akhir dapat dicapai.</p>
  <h4>Keterkaitan</h4><p>Rujukan utama (Larson, 1983, Bab 2.3; Andreescu dkk., 2007, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kondisi akhir 'pasti tercapai' semata-mata karena I(s_awal) = I(s_akhir).</p>
  </details>
  <details>
  <summary><h3>B. Invarian residu modulo 3, 4, dan 9 pada penggantian bilangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B adalah invarian residu modulo 3, 4, dan 9 pada penggantian bilangan dalam kerangka invarian aritmetik pada proses dan permainan bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih modulus yang tepat untuk mendeteksi invarian ketika operasi mengalikan, membagi, atau menambahkan konstanta tetap.</p>
  <h4>Poin bahasan</h4><p>Operasi mengganti a dengan jumlah digitnya (invarian mod 9); operasi mengubah dua vektor/tumpukan dengan (+1, +1) dan (-2, 0) (invarian mod 3); operasi membalik tanda.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>S(n) ≡ n (mod 9) untuk setiap bilangan bulat non-negatif n.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung perubahan total sum(s') - sum(s) pada satu langkah. 2. Jika perubahan selalu kelipatan d, maka sum(s) mod d adalah invarian. 3. Jika operasi berupa pergantian digit ke jumlah digit, gunakan mod 9 (atau mod 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang siswa menulis angka 2021^2021, lalu menggantinya berulang kali dengan jumlah digitnya hingga tersisa satu digit. Nilai akhirnya adalah 2021^2021 mod 9 = 5^2021 mod 9. Karena 5^6 ≡ 1 (mod 9) dan 2021 ≡ 5 (mod 6), diperoleh 5^5 = 3125 ≡ 2 (mod 9). Jadi digit terakhir adalah 2. Latihan: tentukan satu digit terakhir bila dimulai dari 2^100 + 3^100.</p>
  <h4>Batas Cakupan</h4><p>Pada mod 9, hasil 0 harus diartikan sebagai digit 9 (bukan 0) bila bilangan awal positif.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kongruensi mod 9 dari Bab 6 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil akhir digit = 0 untuk kelipatan 9 positif (misal 99 -&gt; 18 -&gt; 9, bukan 0).</p>
  </details>
  <details>
  <summary><h3>C. Invarian perkalian dan pergeseran (+1 atau -1) pada papan tulis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C adalah invarian perkalian dan pergeseran (+1 atau -1) pada papan tulis dalam kerangka invarian aritmetik pada proses dan permainan bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan trik penggeseran x -&gt; x + c agar operasi nonlinear seperti (a, b) -&gt; a + b + ab berubah menjadi perkalian biasa yang invarian.</p>
  <h4>Poin bahasan</h4><p>Penggeseran z = x + 1 untuk ab + a + b; penggeseran z = x - 1 untuk ab - a - b + 2; invarian tanda (+1/-1) pada pembalikan genap.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk f(a, b) = ab + a + b, berlaku f(a, b) + 1 = (a + 1)(b + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari konstanta c sehingga operasi pada elemen tergeser z = x + c berbentuk produk murni z_1 z_2. 2. Tetapkan I = prod (x_i + c). 3. Buktikan I tidak berubah di setiap langkah. 4. Hitung x_akhir = I_awal - c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di papan tertulis 1/2, 1/3, ..., 1/10. Operasi: hapus a, b dan tulis ab + a + b. Karena (a+1)(b+1) = (ab+a+b)+1, produk awal prod_{k=2}^{10} (1 + 1/k) = prod_{k=2}^{10} (k+1)/k = 11/2 (teleskopis!). Jadi angka terakhir selalu 11/2 - 1 = 9/2. Latihan: tentukan angka terakhir jika papan mulai dari 2, 3, 4, 5 dengan operasi a, b -&gt; ab - a - b + 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila operasi asosiatif dan dapat difaktorkan menjadi produk tergeser (terkait erat dengan Bab 2 Subbab E).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 Subbab E dengan metodologi invarian Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Salah menggeser tanda c sehingga gagal mengembalikan nilai akhir (menulis 11/2 alih-alih 9/2).</p>
  </details>
  <details>
  <summary><h3>D. Invarian jumlah pangkat dan pewarnaan grid/papan bilangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D adalah invarian jumlah pangkat dan pewarnaan grid/papan bilangan dalam kerangka invarian aritmetik pada proses dan permainan bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai pewarnaan bergantian (papan catur) atau bobot 1, omega, omega^2 untuk menangkap invarian posisi pada operasi bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Penggunaan bobot +1 dan -1 untuk operasi pada sel bertetangga; pewarnaan baris-kolom mod 3; penjumlahan berbobot mod m.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Sel (i, j) diberi bobot (-1)^(i+j) atau w = (i + j) mod 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri bobot c(i, j) pada setiap posisi. 2. Pastikan jumlah bobot dari setiap wilayah operasi (misal blok 2x2 atau 1x3) bernilai 0 (atau kelipatan m). 3. Jumlah berbobot seluruh papan menjadi invarian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada papan 3x3 berisi angka 0, setiap langkah menambah 1 pada dua sel bertetangga secara sisi. Bisakah seluruh sel bernilai sama dan ganjil (misal semua 1)? Tidak perlu pewarnaan khusus: jumlah total awal 0 (genap), setiap langkah menambah 2 (genap), sehingga jumlah 9 sel tak pernah menjadi 9 (ganjil). Dengan pewarnaan papan catur (5 hitam, 4 putih), selisih jumlah hitam minus putih selalu 0! Latihan: gunakan pewarnaan mod 3 pada baris 1x9 untuk menentukan apakah blok 1x3 penambah +1 bisa mengubah [1,0,...,0] menjadi semua 0.</p>
  <h4>Batas Cakupan</h4><p>Fokus buku tetap pada bobot aritmetik dan residu bilangan; teori graf dan tiling geometri kompleks di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 13B; memperluas teknik ke dimensi dua.</p>
  <h4>Kesalahan umum</h4><p>Memilih pewarnaan papan catur 2 warna untuk ubin 1x3 yang tidak menyeimbangkan jumlah bobot.</p>
  </details>
  <details>
  <summary><h3>E. Membuat invarian untuk membuktikan ketakterhinggaan atau keunikan hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E adalah membuat invarian untuk membuktikan ketakterhinggaan atau keunikan hasil dalam kerangka invarian aritmetik pada proses dan permainan bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan invarian untuk membuktikan bahwa suatu proses tak akan pernah berhenti di keadaan target, maupun bahwa hasil akhir independen dari urutan langkah.</p>
  <h4>Poin bahasan</h4><p>Peran ganda invarian: pembuktian ketidaktercapaian vs penentuan nilai akhir unik; pemeriksaan independensi urutan pada operasi komutatif-asosiatif.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap proses berakhir di satu nilai tunggal x dan I(x) ditentukan secara bijektif oleh x, maka nilai akhir x unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi invarian I yang bersifat satu-satu terhadap keadaan akhir. 2. Jika proses pasti berhenti (dibuktikan lewat monovarian Bab 14), nilai akhir tunggal langsung ditentukan oleh nilai I awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada papan tertulis 20 buah angka 1 dan 21 buah angka -1. Setiap langkah hapus dua angka a, b dan tulis ab. Karena hasil kali seluruh angka selalu invarian (1^20 * (-1)^21 = -1), angka terakhir yang tersisa wajib -1 terlepas dari urutan pemilihan. Latihan: tentukan nilai akhir jika ada 10 buah angka 1 dan 11 buah angka 0 dengan operasi menghapus dua angka sama diganti 1, dan dua berbeda diganti 0.</p>
  <h4>Batas Cakupan</h4><p>Invarian sendiri tidak membuktikan proses pasti berhenti; terminasi wajib dibuktikan terpisah menggunakan monovarian (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 13A-13C; pengantar langsung menuju Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proses pasti berakhir di 1 angka tanpa memeriksa apakah ukuran papan benar-benar menyusut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Monovarian, Fungsi Potensial, dan Jaminan Penghentian</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi invarian dengan monovarian (semi-invarian): sebuah kuantitas numerik yang selalu berubah satu arah secara ketat (selalu turun atau selalu naik) pada setiap langkah operasi sehingga menjamin proses berakhir dalam waktu berhingga.</p>
  <details>
  <summary><h3>A. Definisi monovarian dan bukti terminasi proses bilangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A adalah definisi monovarian dan bukti terminasi proses bilangan dalam kerangka monovarian, fungsi potensial, dan jaminan penghentian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang fungsi monovarian bernilai bulat non-negatif (atau terbatas) untuk membuktikan sebuah proses akan berhenti setelah berhingga langkah.</p>
  <h4>Poin bahasan</h4><p>Syarat semi-invarian: M(s') kurang dari M(s) ketat dan M(s) in N (atau terbatas bawah); contoh paling sederhana: banyak elemen, jumlah elemen, atau jumlah inversi.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>M: S -&gt; Z_{&gt;=0} adalah monovarian turun jika setiap transisi legal s -&gt; s' memenuhi M(s') &lt;= M(s) - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Definisikan M(s) &gt;= 0 yang bernilai bulat. 2. Buktikan setiap langkah mengurangi M minimal 1 (M(s') &lt; M(s)). 3. Simpulkan proses berhenti maksimal dalam M(s_awal) langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada papan tertulis n bilangan bulat positif. Setiap langkah, pilih dua bilangan berbeda a &lt; b lalu ganti pasangan (a, b) menjadi (a, b - a). Definisikan monovarian M sebagai jumlah seluruh bilangan di papan. Setiap langkah mengurangi M sebesar a &gt;= 1 sementara seluruh elemen tetap bilangan bulat positif, sehingga proses pasti berhenti ketika semua bilangan di papan bernilai sama (yakni sama dengan FPB bilangan awal). Latihan: tentukan batas atas jumlah langkah jika papan awalnya berisi 12, 18, dan 30.</p>
  <h4>Batas Cakupan</h4><p>Monovarian bilangan real yang hanya turun tanpa batas langkah minimum (misal 1/2^k) tidak menjamin penghentian!</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung Bab 13 (Larson, 1983, Bab 2.3; Andreescu dkk., 2007, Bab 2.4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan monovarian real turun seperti jumlah invers tanpa membuktikan bahwa langkah penurunan memiliki batas bawah epsilon &gt; 0.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah kuadrat sebagai monovarian untuk proses perataan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B adalah jumlah kuadrat sebagai monovarian untuk proses perataan dalam kerangka monovarian, fungsi potensial, dan jaminan penghentian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai fungsi potensial M = sum x_i^2 untuk membuktikan penghentian operasi yang mempertahankan jumlah tetap sum x_i sambil mendekatkan dua bilangan.</p>
  <h4>Poin bahasan</h4><p>Identitas (a - 1)^2 + (b + 1)^2 = a^2 + b^2 - 2(a - b - 1); syarat penurunan ketat bila a - b paling kecil 2; pencapaian keadaan merata.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a &gt;= b + 2, maka (a - 1)^2 + (b + 1)^2 &lt; a^2 + b^2 (turun sebesar 2(a - b - 1) &gt;= 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika jumlah sum x_i tetap, uji perubahan sum x_i^2. 2. Buktikan sum x_i^2 turun (atau naik) secara ketat pada setiap transisi. 3. Karena nilainya bulat dan terbatas bawah oleh 0 (atau atas oleh (sum x_i)^2), proses harus berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: terdapat 5 wadah berisi kelereng. Setiap langkah, ambil 1 kelereng dari wadah yang berisi minimal 2 kelereng lebih banyak dari wadah lain, lalu pindahkan ke wadah lebih sedikit itu. Invarian: jumlah total kelereng. Monovarian: M = sum x_i^2 selalu turun minimal 2 tiap langkah dan &gt;= 0. Jadi proses berhenti saat selisih maksimum antar-wadah &lt;= 1. Latihan: buktikan hal serupa untuk operasi mengganti (a, b) dengan (a - 2, b + 2) bila a - b &gt;= 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak menentukan jumlah langkah paling sedikit secara eksak, hanya batas atas berhingga.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 14A; sering dipadukan dengan kondisi akhir ekstremal (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kasus a = b + 1 yang justru membuat (a-1)^2 + (b+1)^2 = b^2 + a^2 (nilai tetap, tidak turun).</p>
  </details>
  <details>
  <summary><h3>C. Mengukur batas maksimum langkah melalui potensial biner atau bobot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C adalah mengukur batas maksimum langkah melalui potensial biner atau bobot dalam kerangka monovarian, fungsi potensial, dan jaminan penghentian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai bobot eksponensial sum 2^i x_i atau pembacaan string sebagai bilangan biner untuk membuktikan penghentian operasi penyebaran atau penggabungan.</p>
  <h4>Poin bahasan</h4><p>Operasi chip-firing (1, 1) - lebih besar dari (0, 2) atau (2, 0) - lebih besar dari (0, 1); monovarian jumlah kuadrat indeks atau bobot 2^k; interpretasi aritmetik nilai biner.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk transisi x_i -&gt; x_i - 2 dan x_{i+1} -&gt; x_{i+1} + 1, potensial P = sum 2^i x_i adalah invarian, sedangkan jumlah koin N = sum x_i adalah monovarian turun (berkurang 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasangkan setiap koin di posisi i dengan nilai 2^i (invarian). 2. Hitung perubahan total banyak koin pada tiap langkah. 3. Karena banyak koin selalu berkurang 1 dan positif, proses berhenti tepat pada representasi biner unik dari P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mulai dari 13 koin di posisi 0. Setiap langkah, ganti 2 koin di posisi i menjadi 1 koin di posisi i + 1. Karena invarian = 13 dan 13 = (1101)_2, proses wajib berhenti di keadaan akhir: 1 koin di pos 0, 1 koin di pos 2, 1 koin di pos 3 (total 3 koin). Latihan: tentukan keadaan akhir jika dimulai dari 25 koin di posisi 0 dengan aturan penggantian 3 koin di posisi i menjadi 1 koin di posisi i + 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk aturan penggabungan dengan rasio konstan (basis b); sistem chip-firing dua arah pada graf umum di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan invarian Bab 13 dengan monovarian Bab 14 dan representasi basis b.</p>
  <h4>Kesalahan umum</h4><p>Salah arah saat menandai indeks posisi (menulis 1011 alih-alih 1101 untuk representasi 13).</p>
  </details>
  <details>
  <summary><h3>D. Monovarian pada angka-angka yang ditulis berderet (inversi dan bobot)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D adalah monovarian pada angka-angka yang ditulis berderet (inversi dan bobot) dalam kerangka monovarian, fungsi potensial, dan jaminan penghentian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung banyaknya inversi atau hasil kali terbobot sum i * a_i untuk membuktikan penghentian proses pertukaran pasangan angka.</p>
  <h4>Poin bahasan</h4><p>Definisi inversi: pasangan (i, j) dengan i kurang dari j dan a_i lebih besar dari a_j; setiap penukaran dua angka bersebelahan tak urut mengurangi inversi tepat 1.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Inv(a) = #{(i, j) : 1 &lt;= i &lt; j &lt;= n, a_i &gt; a_j}; 0 &lt;= Inv(a) &lt;= C(n, 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika operasi menukar elemen bersebelahan a_i &gt; a_{i+1}, gunakan M = Inv(a). 2. Setiap penukaran mengurangi Inv(a) sebesar 1 tanpa memengaruhi inversi pasangan lain. 3. Berhenti di Inv = 0 (terurut naik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada barisan (4, 2, 3, 1), jumlah inversinya adalah (4,2), (4,3), (4,1), (2,1), (3,1) = 5. Setiap penukaran elemen bersebelahan yang terbalik mengurangi inversi tepat 1, jadi pengurutan selesai dalam tepat 5 langkah. Latihan: hitung jumlah inversi barisan (5, 3, 1, 4, 2) dan buktikan nilai minimum langkah penukaran bersebelahan sama dengan 7.</p>
  <h4>Batas Cakupan</h4><p>Jika penukaran boleh dilakukan pada dua elemen yang tidak bersebelahan, jumlah inversi berkurang ganjil (&gt;= 1) sehingga batas atas berubah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 14A; bermanfaat untuk permainan angka.</p>
  <h4>Kesalahan umum</h4><p>Mengira penukaran elemen bersebelahan yang tidak terbalik mengurangi inversi (justru menambah 1).</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan invarian dan monovarian untuk menemukan keadaan akhir unik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E adalah menggabungkan invarian dan monovarian untuk menemukan keadaan akhir unik dalam kerangka monovarian, fungsi potensial, dan jaminan penghentian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memadukan bukti terminasi (monovarian) dengan bukti kekekalan (invarian) sehingga masalah permainan/proses bilangan tuntas secara utuh.</p>
  <h4>Poin bahasan</h4><p>Kerangka ganda: (1) Monovarian menjamin proses berhenti; (2) Pada keadaan berhenti, invarian menentukan konfigurasi atau pemenang secara pasti.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Berhenti &lt;=&gt; tidak ada lagi langkah legal; nilai akhir ditentukan oleh I(s_awal) = I(s_akhir).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rumuskan I (invarian) dan M (monovarian). 2. Buktikan M terbatas dan monoton ketat agar proses pasti berhenti. 3. Deskripsikan seluruh keadaan terminal (tidak bisa bergerak lagi). 4. Saring keadaan terminal memakai I(s_awal).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di papan tertulis n angka. Selama ada dua angka a, b tidak sama, ganti keduanya dengan floor((a+b)/2) dan ceil((a+b)/2). Invarian: jumlah total S. Monovarian: M = sum x_i^2 turun ketat bila |a - b| &gt;= 2. Berhenti saat semua angka berselisih &lt;= 1. Berdasarkan S = qn + r (0 &lt;= r &lt; n), keadaan akhir selalu unik: r buah angka (q + 1) dan (n - r) buah angka q. Latihan: tentukan keadaan akhir unik jika papan awal adalah (1, 2, 3, 4, 15).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup permainan dua pemain penuh dengan pohon strategi minimax kompleks (itu merupakan cakupan Teori Permainan Kombinatorial).</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir Bab 13 dan Bab 14; dipakai pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan keadaan akhir unik tanpa terlebih dahulu membuktikan proses pasti berhenti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Konstruksi Eksplisit Berbasis Faktorisasi Prima dan Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari pembuktian sifat menjadi teknik konstruksi: bagaimana merancang secara eksplisit bilangan bulat, barisan koprima, atau himpunan dengan syarat keterbagian tertentu yang langsung terbukti benar melalui rumus konstruksinya.</p>
  <details>
  <summary><h3>A. Konstruksi n bilangan komposit berurutan menggunakan faktorial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A adalah konstruksi n bilangan komposit berurutan menggunakan faktorial dalam kerangka konstruksi eksplisit berbasis faktorisasi prima dan blok. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun barisan k bilangan bulat berurutan yang seluruhnya komposit (maupun memiliki sifat keterbagian khusus) melalui (k + 1)! + j.</p>
  <h4>Poin bahasan</h4><p>Barisan (k+1)! + 2, (k+1)! + 3, ..., (k+1)! + (k+1); pembuktian j membagi suku ke-j dan hasil bagi paling kecil 2; penggantian (k+1)! dengan lcm(1..k+1).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk 2 &lt;= j &lt;= k + 1, j | ((k+1)! + j) dan (k+1)! + j &gt; j, sehingga semuanya komposit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan panjang blok k yang diminta. 2. Gunakan N = (k + 1)! (atau lcm(1, ..., k+1) untuk bilangan yang jauh lebih kecil). 3. Bentuk barisan N + 2, N + 3, ..., N + (k + 1). 4. Verifikasi setiap suku punya pembagi sejati j.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk k = 5 bilangan komposit berurutan, gunakan 6! = 720 untuk menghasilkan 722, 723, 724, 725, 726 (atau lcm(1..6) = 60 untuk 62, 63, 64, 65, 66). Latihan: gunakan lcm untuk mengonstruksi 6 bilangan komposit berurutan terkecil dengan metode ini.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ini membuktikan ada celah prima sebarang panjang; tidak menemukan celah prima pertama yang terkecil (misal celah 5 pertama sebenarnya 24..28).</p>
  <h4>Keterkaitan</h4><p>Rujukan klasik (Burton, 2011, Bab 3.2; Larson, 1983, Bab 3.1).</p>
  <h4>Kesalahan umum</h4><p>Memulai barisan dari (k+1)! + 1 (yang belum tentu komposit, misal 4! + 1 = 25 kebetulan komposit tetapi 5! + 1 = 121 komposit, 3! + 1 = 7 prima!).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi bilangan pangkat sempurna dengan mengalikan faktor penyeimbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B adalah konstruksi bilangan pangkat sempurna dengan mengalikan faktor penyeimbang dalam kerangka konstruksi eksplisit berbasis faktorisasi prima dan blok. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun bilangan bulat n agar n^a menjadi kuadrat, 2n menjadi kubik, dan 3n menjadi pangkat lima secara serentak.</p>
  <h4>Poin bahasan</h4><p>Formulasi n = 2^x * 3^y * 5^z; pengubahan syarat pangkat menjadi sistem kongruensi eksponen; pemilihan solusi eksponen minimal non-negatif.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat k*n = m^r &lt;=&gt; v_p(k) + v_p(n) ≡ 0 (mod r) untuk setiap prima p.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hanya sertakan faktor prima yang muncul pada konstanta pengali. 2. Tulis sistem kongruensi untuk setiap eksponen x_p terhadap modulus pangkat masing-masing. 3. Pilih solusi x_p &gt;= 0 terkecil agar n minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari bilangan asli terkecil n sehingga n/2 kuadrat, n/3 kubik, dan n/5 pangkat lima. Tulis n = 2^a 3^b 5^c. Syarat pada a: a-1 ≡ 0 (mod 2), a ≡ 0 (mod 3), a ≡ 0 (mod 5) =&gt; a ≡ 15 (mod 30), min a = 15. Syarat pada b: b ≡ 0 (mod 2), b-1 ≡ 0 (mod 3), b ≡ 0 (mod 5) =&gt; min b = 10. Syarat pada c: c ≡ 0 (mod 2), c ≡ 0 (mod 3), c-1 ≡ 0 (mod 5) =&gt; min c = 6. Jadi n = 2^15 * 3^10 * 5^6. Latihan: cari n bulat positif terkecil agar 2n kuadrat dan 3n kubik.</p>
  <h4>Batas Cakupan</h4><p>Jika terdapat dua pangkat berbeda pada basis sama, penyelesaian sistem eksponen memakai CRT (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan faktorisasi prima unik dan valuasi (Bab 10 Subbab B).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan syarat 'n/2 kuadrat' sebagai a + 1 ≡ 0 (mod 2) (kebetulan sama mod 2, namun keliru pada mod 3 dan mod 5: n/3 kubik adalah b - 1 ≡ 0 mod 3, yaitu b ≡ 1 mod 3, bukan b ≡ 2 mod 3).</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi barisan bilangan yang saling koprima berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C adalah konstruksi barisan bilangan yang saling koprima berpasangan dalam kerangka konstruksi eksplisit berbasis faktorisasi prima dan blok. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun barisan tak berhingga bilangan bulat yang saling koprima berpasangan (seperti bilangan Fermat) untuk pembuktian maupun soal eksistensi.</p>
  <h4>Poin bahasan</h4><p>Barisan Fermat F_n = 2^(2^n) + 1; konstruksi rekursif a_{n+1} = a_1 ... a_n + 1 (Sylvester); bukti gcd(a_i, a_j) = 1.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>F_n - 2 = F_0 F_1 ... F_{n-1}; untuk i &lt; j, gcd(F_i, F_j) | 2, dan karena F_i ganjil maka gcd(F_i, F_j) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih konstruksi F_n = 2^(2^n) + 1 atau rekursif a_{n+1} = a_1 a_2 ... a_n + 1. 2. Buktikan dengan induksi bahwa setiap suku baru tidak berbagi faktor prima dengan semua suku sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan Sylvester dimulai dari a_1 = 2: a_2 = 3, a_3 = 7, a_4 = 43, a_5 = 1807 (= 13 * 139). Seluruhnya koprima berpasangan! Untuk bilangan Fermat: F_0=3, F_1=5, F_2=17, F_3=257, F_4=65537. Latihan: buktikan bahwa jika gcd(a_i, a_j) = 1 untuk barisan tak berhingga, maka dapat diturunkan bukti alternatif tak berhingga banyaknya bilangan prima.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup keprimaan F_n secara lanjut (F_5 komposit).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 Subbab E dan identitas faktorisasi Bab 3 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh suku barisan Sylvester maupun Fermat harus bernilai prima (yang wajib hanyalah koprima berpasangan).</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi bilangan yang memiliki tepat k buah pembagi positif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D adalah konstruksi bilangan yang memiliki tepat k buah pembagi positif dalam kerangka konstruksi eksplisit berbasis faktorisasi prima dan blok. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang bilangan asli dengan jumlah pembagi tertentu maupun mengoptimalkan nilai terkecilnya melalui urutan prima terkecil.</p>
  <h4>Poin bahasan</h4><p>Rumus jumlah pembagi tau(n) = prod (e_i + 1); faktorisasi k menjadi faktor lebih besar dari 1; pengurutan eksponen menurun pada prima 2, 3, 5, 7, .... Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>tau(prod p_i^{e_i}) = prod (e_i + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan k = d_1 d_2 ... d_r dengan d_1 &gt;= d_2 &gt;= ... &gt;= d_r &gt;= 2. 2. Pasangkan eksponen e_i = d_i - 1 dengan prima terkecil p_1 = 2, p_2 = 3, ... 3. Bandingkan beberapa cara pemfaktoran k untuk menemukan nilai n terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari bilangan asli terkecil dengan tepat 12 pembagi positif. Faktorisasi 12: (12) -&gt; 2^11 = 2048; (6, 2) -&gt; 2^5 * 3 = 96; (4, 3) -&gt; 2^3 * 3^2 = 72; (3, 2, 2) -&gt; 2^2 * 3 * 5 = 60. Jadi nilai terkecilnya adalah 60! Latihan: cari bilangan asli terkecil dengan tepat 16 pembagi positif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teorema jumlah pembagi rata-rata atau fungsi pembagi sigma(n) secara rinci (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: teorema dasar aritmetika (Burton, 2011, Bab 3.1). Menjadi pasangan ideal Bab 15 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membandingkan faktorisasi 3x2x2 (60) terhadap 4x3 (72) dan langsung berhenti pada 72.</p>
  </details>
  <details>
  <summary><h3>E. Konstruksi contoh penyangkal untuk menguji ketajaman batas teorema</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E adalah konstruksi contoh penyangkal untuk menguji ketajaman batas teorema dalam kerangka konstruksi eksplisit berbasis faktorisasi prima dan blok. Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang contoh penyangkal minimal ketika hipotesis suatu teorema dilanggar satu per satu.</p>
  <h4>Poin bahasan</h4><p>Prinsip ketajaman batas (sharpness); menguji n = m - 1 ketika teorema menuntut n paling kecil m; menguji bilangan komposit saat teorema menuntut prima.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh penyangkal sah: memenuhi semua premis kecuali tepat satu yang diuji, namun menggagalkan kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap syarat pada pernyataan (seperti 'prima', 'koprima', 'n &gt;= 3'). 2. Rancang nilai kecil yang melanggar hanya satu syarat. 3. Hitung nilai ruas kiri dan kanan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menunjukkan batas n + 1 pada prinsip rumah merpati tajam, berikan himpunan {0, 1, ..., n - 1} (tepat n bilangan) yang tidak memiliki dua bilangan berselisih kelipatan n. Untuk menunjukkan syarat 'a, b koprima' perlu pada A * B = k^2 =&gt; A, B kuadrat, berikan 2 * 8 = 16. Latihan: bangun satu contoh penyangkal untuk menunjukkan teorema 'n^2 + n + 41 prima untuk semua n asli' gagal.</p>
  <h4>Batas Cakupan</h4><p>Contoh penyangkal tidak boleh menyamarkan kegagalan beberapa premis sekaligus.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh keterampilan dari Bab 1 hingga Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memberikan contoh penyangkal yang tidak memenuhi domain soal (misal x = 0 padahal soal membatasi x bulat positif).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Konstruksi Berbasis Teorema Sisa Tiongkok (CRT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan Teorema Sisa Tiongkok sebagai mesin konstruksi utama dalam olimpiade untuk menyatukan syarat-syarat keterbagian independen pada bilangan berurutan maupun kisi titik (lattice points) dua dimensi.</p>
  <details>
  <summary><h3>A. Pengingat operasional Teorema Sisa Tiongkok (CRT) untuk konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A adalah pengingat operasional teorema sisa tiongkok (crt) untuk konstruksi dalam kerangka konstruksi berbasis teorema sisa tiongkok (crt). Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun sistem kongruensi x ≡ r_i (mod m_i) dengan modulus koprima berpasangan dan membangun solusi eksplisitnya.</p>
  <h4>Poin bahasan</h4><p>Rumus konstruktif x = sum r_i M_i y_i (mod M) dengan M_i = M/m_i dan M_i y_i ≡ 1 (mod m_i); syarat tunggal ketunggalan mod M; syarat eksistensi bila modulus tidak koprima.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>M = prod m_i; x ≡ r_i (mod m_i) memiliki solusi tunggal mod M jika gcd(m_i, m_j) = 1 untuk i != j.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan modulus saling koprima (bila belum, pecah ke pangkat prima dan periksa konsistensi). 2. Hitung M_i dan invers y_i mod m_i. 3. Jumlahkan r_i M_i y_i mod M. 4. Verifikasi kembali ke setiap kongruensi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7). M = 105; M_1=35 (y_1=2), M_2=21 (y_2=1), M_3=15 (y_3=1). Maka x ≡ 2*35*2 + 3*21*1 + 2*15*1 = 140 + 63 + 30 = 233 ≡ 23 (mod 105). Cek: 23 mod 3 = 2, mod 5 = 3, mod 7 = 2. Latihan: selesaikan x ≡ 1 (mod 4), x ≡ 2 (mod 5), x ≡ 3 (mod 9).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal CRT di Z dan algoritma Extended Euclid lengkap menjadi milik cabang Kongruensi (Buku 06–07).</p>
  <h4>Keterkaitan</h4><p>Rujukan klasik (Burton, 2011, Bab 4.4; Niven dkk., 1991, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus CRT langsung pada modulus tidak koprima seperti mod 4 dan mod 6.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi k bilangan bulat berurutan yang masing-masing habis dibagi kuadrat prima</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B adalah konstruksi k bilangan bulat berurutan yang masing-masing habis dibagi kuadrat prima dalam kerangka konstruksi berbasis teorema sisa tiongkok (crt). Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan CRT untuk membuktikan bahwa terdapat k bilangan bulat berurutan yang semuanya tidak bebas kuadrat (square-free).</p>
  <h4>Poin bahasan</h4><p>Pemilihan k prima berbeda p_1, ..., p_k; sistem kongruensi x + i ≡ 0 (mod p_i^2) untuk i = 1..k; verifikasi koprima berpasangan.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus m_i = p_i^2 saling koprima berpasangan untuk prima p_i berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih k prima berbeda (misal k prima pertama). 2. Tetapkan sistem x ≡ -i (mod p_i^2) untuk i = 1, 2, ..., k. 3. Menurut CRT, ada tak berhingga solusi positif x. 4. Maka x + 1, x + 2, ..., x + k semuanya habis dibagi kuadrat prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bangun 3 bilangan berurutan yang masing-masing habis dibagi kuadrat prima. Pilih p_1 = 2, p_2 = 3, p_3 = 5 sehingga x ≡ -1 (mod 4), x ≡ -2 (mod 9), dan x ≡ -3 (mod 25). Dari x ≡ 3 (mod 4) dan x ≡ 7 (mod 9) diperoleh x ≡ 7 (mod 36). Substitusi x = 7 + 36t ke x ≡ 22 (mod 25) memberi 11t ≡ 15 (mod 25); karena 11 * 15 = 165 ≡ 15 (mod 25), diperoleh t ≡ 15 (mod 25) sehingga x = 7 + 36 * 15 = 547. Verifikasi: 548 = 4 * 137, 549 = 9 * 61, dan 550 = 25 * 22. Latihan: gunakan CRT untuk membangun 2 bilangan berurutan yang masing-masing habis dibagi kubik prima (2^3 dan 3^3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencari blok terkecil (contoh terkecil 3 bilangan tak bebas kuadrat sebenarnya 48, 49, 50).</p>
  <h4>Keterkaitan</h4><p>Mengembangkan Bab 15 Subbab A (Andreescu dkk., 2007, Bab 2.5).</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai angka p_i tanpa menguadratkannya atau lupa melakukan uji substitusi akhir.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi blok k × k titik kisi (lattice points) tak terlihat dari titik asal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C adalah konstruksi blok k × k titik kisi (lattice points) tak terlihat dari titik asal dalam kerangka konstruksi berbasis teorema sisa tiongkok (crt). Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan keberadaan persegi k × k titik kisi (x, y) di Z^2 yang seluruhnya memenuhi gcd(x, y) &gt; 1 menggunakan CRT dua arah.</p>
  <h4>Poin bahasan</h4><p>Definisi titik terlihat: gcd(x, y) = 1; penempatan k^2 prima berbeda dalam matriks P = (p_{ij}); CRT terpisah untuk baris (x) dan kolom (y).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>x + i ≡ 0 (mod P_i) dengan P_i = prod_j p_{ij}; y + j ≡ 0 (mod Q_j) dengan Q_j = prod_i p_{ij}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi kisi k × k dengan k^2 prima yang semuanya berbeda. 2. Definisikan P_i sebagai hasil kali seluruh prima pada baris ke-i (saling koprima). 3. Definisikan Q_j sebagai hasil kali seluruh prima pada kolom ke-j (saling koprima). 4. Terapkan CRT pada x + i ≡ 0 (mod P_i) dan pada y + j ≡ 0 (mod Q_j). 5. Maka gcd(x + i, y + j) habis dibagi p_{ij} &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk blok 2 × 2, susun matriks prima [[2, 3], [5, 7]]. Syarat baris: x + 1 ≡ 0 (mod 6) dan x + 2 ≡ 0 (mod 35). Tulis x = 5 + 6t, lalu substitusi ke x ≡ 33 (mod 35) memberi 6t ≡ 28 (mod 35). Karena 6 * 28 = 168 ≡ 28 (mod 35), diperoleh t ≡ 28 (mod 35) sehingga x = 5 + 6 * 28 = 173 (174 = 6 * 29 dan 175 = 35 * 5). Syarat kolom: y + 1 ≡ 0 (mod 10) dan y + 2 ≡ 0 (mod 21), yang dipenuhi oleh y = 19 (20 = 10 * 2 dan 21 = 21 * 1). Pada blok {174, 175} × {20, 21}, berlaku gcd(174, 20) = 2, gcd(174, 21) = 3, gcd(175, 20) = 5, dan gcd(175, 21) = 7. Latihan: rancang sistem CRT untuk blok 2 × 3 dengan 6 prima berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada eksistensi blok tak terlihat; densitas global titik terlihat (6/pi^2) menjadi cakupan teori bilangan analitik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi CRT dua dimensi klasik (Larson, 1983, Bab 3.4).</p>
  <h4>Kesalahan umum</h4><p>Memakai prima yang sama dua kali di matriks p_{ij} sehingga P_i dan P_{i'} atau Q_j dan Q_{j'} tidak lagi koprima.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi bilangan dengan syarat residu pada beberapa basis sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D adalah konstruksi bilangan dengan syarat residu pada beberapa basis sekaligus dalam kerangka konstruksi berbasis teorema sisa tiongkok (crt). Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang solusi bilangan asli n yang memenuhi syarat digit akhir khusus sekaligus syarat keterbagian oleh prima-prima kecil.</p>
  <h4>Poin bahasan</h4><p>Penerjemahan syarat 'k digit terakhir adalah d' menjadi n ≡ d (mod 10^k); pemisahan 10^k menjadi 2^k dan 5^k saat digabung dengan mod 3, 7, 11.. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>n berakhir dengan 37 &lt;=&gt; n ≡ 37 (mod 100) &lt;=&gt; n ≡ 1 (mod 4) dan n ≡ 12 (mod 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah seluruh syarat digit menjadi kongruensi mod 10^k (pecah ke mod 2^k dan 5^k). 2. Periksa konsistensi bila modulus lain berbagi faktor 2 atau 5. 3. Selesaikan dengan CRT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari bilangan bulat positif terkecil kelipatan 7 dan 9 yang berakhir dengan digit 13. Syarat: n ≡ 0 (mod 7), n ≡ 0 (mod 9), n ≡ 13 (mod 100). Gabung mod 7 dan 9: n ≡ 0 (mod 63). Cari 63t ≡ 13 (mod 100). Invers 63 mod 100 adalah 27 (sebab 63 * 27 = 1701 ≡ 1 mod 100). Jadi t ≡ 27*13 = 351 ≡ 51 (mod 100) -&gt; n = 63 * 51 = 3213. Cek: 3213/7 = 459, 3213/9 = 357, akhir 13! Latihan: cari bilangan asli terkecil kelipatan 11 yang berakhir dengan digit 27.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pencarian bilangan kuadrat dengan digit akhir tertentu yang mensyaratkan residu kuadratik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 16A; terhubung ke Bab 6 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek apakah invers dari a mod m benar-benar memberi hasil 1 (wajib uji perkalian a*y mod m = 1).</p>
  </details>
  <details>
  <summary><h3>E. Mengonstruksi n bilangan berurutan agar masing-masing koprima dengan M atau tidak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E adalah mengonstruksi n bilangan berurutan agar masing-masing koprima dengan m atau tidak dalam kerangka konstruksi berbasis teorema sisa tiongkok (crt). Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan CRT untuk membangun blok angka yang berbagi faktor prima dengan pola yang telah ditentukan sebelumnya (misal blok berfaktor ganda).</p>
  <h4>Poin bahasan</h4><p>Pemilihan prima berbeda untuk tiap entri yang wajib berbagi faktor; pengaturan syarat x + i ≡ 0 (mod p).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika syarat menuntut p membagi sekaligus x + i dan x + j, wajib dipenuhi p | (j - i) karena p membagi selisih (x + j) - (x + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan kendala mendasar: agar p membagi x + i sekaligus x + j, syaratnya p | (j - i). Karena itu, konstruksi CRT hanya bisa memaksa x + i ≡ 0 (mod p) secara bebas bila prima p dipakai untuk tepat satu posisi x + i (atau untuk posisi yang selisih indeksnya kelipatan p).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membangun bilangan bulat n agar n, n+1, n+2 masing-masing punya paling sedikit 2 faktor prima berbeda, gunakan n ≡ 0 (mod 2*3), n+1 ≡ 0 (mod 5*7), n+2 ≡ 0 (mod 11*13). Sebaliknya untuk memaksa gcd(n, n+2) = 2 dan gcd(n, n+3) = 3, cukup n ≡ 0 (mod 6). Latihan: rancang sistem CRT agar n habis dibagi 2 dan 3, n+1 habis dibagi 5, dan n+2 habis dibagi 7.</p>
  <h4>Batas Cakupan</h4><p>Membahas keterbatasan indeks: mustahil memaksa gcd(n, n+1) &gt; 1 dengan CRT karena dua bilangan berurutan selalu koprima.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Subbab 16B-16C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasang x + 1 ≡ 0 (mod 5) dan x + 2 ≡ 0 (mod 5) secara bersamaan tanpa menyadari kedua kongruensi itu saling bertentangan.</p>
  </details>
  <details>
  <summary><h3>F. CRT dalam pembuktian eksistensi himpunan berhingga dengan sifat khusus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16F adalah crt dalam pembuktian eksistensi himpunan berhingga dengan sifat khusus dalam kerangka konstruksi berbasis teorema sisa tiongkok (crt). Rujukan utama: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membalik peran CRT: bukannya mencari satu angka eksplisit, gunakan CRT untuk membuktikan adanya polinomial atau parameter a yang membuat seluruh elemen himpunan memenuhi sifat prima/komposit.</p>
  <h4>Poin bahasan</h4><p>Konstruksi nilai f(x_i) agar habis dibagi prima berbeda; jaminan tak ada yang kebetulan bernilai sama dengan prima (dengan menaikkan solusi mod M sebesar +M).. Rujukan: Burton (2011), ISBN 978-0-07-338314-9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x_0 solusi CRT mod M, maka x_0 + kM juga solusi untuk setiap k &gt;= 0 sehingga dapat dibuat melampaui batas mana pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rancang sistem CRT agar nilai P(x_i) ≡ 0 (mod p_i). 2. Ambil solusi x_0 + kM dengan k cukup besar sehingga P(x_i) &gt; p_i. 3. Simpulkan seluruh P(x_i) adalah bilangan komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan bahwa untuk setiap k &gt;= 1 ada bilangan bulat positif a sehingga barisan a + 1, a + 2, ..., a + k dan juga 2a + 1, ..., 2a + k semuanya komposit. Cukup pilih 2k prima berbeda p_1..p_k dan q_1..q_k, selesaikan a ≡ -i (mod p_i) dan 2a ≡ -i (mod q_i) (gunakan q_i ganjil agar invers 2 ada), lalu tambahkan kelipatan M hingga seluruh suku lebih besar dari prima pembaginya. Latihan: buktikan ada bilangan asli a sehingga seluruh suku a + 1, 2a + 1, ..., ka + 1 komposit.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian terbatas pada komposit; memaksa seluruh suku bernilai prima jauh lebih sulit (terkait teorema Green-Tao).</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir Bab 16; menjadi bekal untuk Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +kM sehingga tidak dapat menjamin bahwa P(x_i) tidak sama persis dengan p_i sendiri (yang mana prima).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir Kekuatan Argumen dan Memilih Metode Pembuktian</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan metakognitif olimpiade: membaca struktur soal baru dan dalam 2 menit pertama mampu memperkirakan apakah soal tersebut cocok diserang dengan faktorisasi, modular, ekstremal, rumah merpati, invarian, atau konstruksi.</p>
  <details>
  <summary><h3>A. Pohon keputusan diagnostik untuk soal teori bilangan kompetitif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A adalah pohon keputusan diagnostik untuk soal teori bilangan kompetitif dalam kerangka menaksir kekuatan argumen dan memilih metode pembuktian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan sebuah soal berdasarkan kata kunci dan bentuk aljabar ke dalam rute serangan utama yang paling efisien.</p>
  <h4>Poin bahasan</h4><p>Tipe soal: 'cari semua' (faktorisasi + bounding), 'buktikan tidak ada' (modular + descent), 'buktikan ada' (rumah merpati + CRT/konstruksi), 'mungkinkah berakhir di' (invarian/monovarian).. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan kata kunci -&gt; kelas metode: persamaan bulat eksplisit -&gt; faktorisasi/mod; klaim mustahil -&gt; mod/invarian; klaim eksistensi -&gt; PHP/CRT/ekstremal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis kesimpulan yang diminta (semua, tidak ada, ada, nilai akhir). 2. Cek apakah derajat kecil dan dapat difaktorkan. 3. Jika tidak, uji modular kecil. 4. Jika bentuknya proses berulang, cari invarian lalu monovarian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal 'tentukan semua bulat positif (x, y) sehingga x^2 - y^2 = 100' segera masuk jalur faktorisasi. Soal 'buktikan x^2 + 3y^2 = 100002 tidak punya solusi' langsung masuk jalur mod 4 atau mod 3. Soal 'buktikan dari 11 bilangan asli ada dua berselisih kelipatan 10' masuk PHP. Latihan: klasifikasikan 4 soal berbeda ke dalam metode utama dan sebutkan alasan singkatnya.</p>
  <h4>Batas Cakupan</h4><p>Pohon keputusan bersifat heuristik; soal tingkat tinggi (IMO) hampir selalu memadukan 2–3 jalur secara berurutan.</p>
  <h4>Keterkaitan</h4><p>Merangkum pengalaman Bab 1 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoba aljabar berat sebelum meluangkan 1 menit menguji kasus kecil dan mod 3, 4, 8.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi kapan suatu argumen modular terlalu lemah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B adalah mendeteksi kapan suatu argumen modular terlalu lemah dalam kerangka menaksir kekuatan argumen dan memilih metode pembuktian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali tanda bahwa kongruensi modulo m tidak akan berhasil membunuh persamaan (misalnya karena ada solusi lokal p-adik) dan segera berpindah ke faktorisasi atau ekstremal.</p>
  <h4>Poin bahasan</h4><p>Tanda kegagalan mod: semua residu tercapai; persamaan memiliki solusi kecil di Z namun soal menanyakan 'semua solusi'; koefisien saling koprima dengan suku linear bebas.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku linear z dengan gcd(koefisien z, m) = 1 dapat mencapai seluruh residu mod m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah terdapat variabel linear bebas tanpa pangkat. 2. Jika ada, mod m yang tidak membagi koefisien variabel itu tidak akan pernah memberi kontradiksi. 3. Pindah ke faktorisasi, pembatasan ukuran, atau pilih m yang membagi koefisien variabel linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persamaan x^2 + 1 = 3y, menguji mod 5 atau mod 7 tidak berguna karena 3y mencakup semua residu mod 5 dan mod 7. Hanya mod 3 (yang membunuh 3y) yang efektif: x^2 + 1 ≡ 0 (mod 3) mustahil. Latihan: jelaskan mengapa mod 3 dan mod 4 tidak cukup untuk menyangkal x^2 - 7y^2 = 3, dan tentukan modulus yang benar.</p>
  <h4>Batas Cakupan</h4><p>Mengetahui keterbatasan mod 3, 4, 8 tidak otomatis menggantikan uji faktor prima p ≡ 3 (mod 4) (Bab 8).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu menguji mod 5, 7, 11 pada persamaan yang memuat suku +y bebas.</p>
  </details>
  <details>
  <summary><h3>C. Menguji kasus kecil untuk memancing pola faktorisasi atau invarian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C adalah menguji kasus kecil untuk memancing pola faktorisasi atau invarian dalam kerangka menaksir kekuatan argumen dan memilih metode pembuktian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan eksperimen numerik terkendali pada n = 1, 2, 3, 4 untuk menemukan faktor bersama tersembunyi, dugaan jawaban, maupun hipotesis ekstremal.</p>
  <h4>Poin bahasan</h4><p>Tabel eksperimen (n, nilai, faktorisasi prima); mendeteksi faktor konstan yang selalu muncul; memeriksa apakah daftar solusi berhenti di angka kecil.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel pengamatan untuk n = 1, 2, 3, 4, 5 beserta dekomposisi primanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan 4–5 nilai kecil secara rapi ke dalam tabel. 2. Faktorkan tiap keluaran ke prima. 3. Periksa pola gcd antar-keluaran atau sisa bagi mod 3, 4, 8. 4. Rumuskan konjektur yang kemudian dibuktikan secara ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji ekspresi n^4 + n^2 + 1 untuk n = 1..4: (1, 3), (2, 21 = 3*7), (3, 91 = 7*13), (4, 273 = 13*21). Terlihat faktor berantai 3, 7, 13, 21 = n^2 + n + 1 yang langsung membuka identitas (n^2+n+1)(n^2-n+1). Latihan: uji n = 1..4 pada n^5 + n + 1 untuk menebak faktor kuadratiknya (n^2 + n + 1).</p>
  <h4>Batas Cakupan</h4><p>Pola yang teramati pada 4 kasus kecil bukan bukti; tetap wajib dibuktikan untuk seluruh n.</p>
  <h4>Keterkaitan</h4><p>Rujukan strategi umum (Larson, 1983, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira pola dari 3 nilai kecil selalu bertahan (contoh penyangkal klasik: n^2 + n + 41 prima sampai n = 39, gagal di n = 40).</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan ketidaksamaan bukti dan langkah tak terjustifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D adalah menghindari jebakan ketidaksamaan bukti dan langkah tak terjustifikasi dalam kerangka menaksir kekuatan argumen dan memilih metode pembuktian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaudit draf pembuktian sendiri untuk menangkap celah logika klasik seperti pembagian oleh nol, asumsi tanpa bukti, dan konversi 'jika' menjadi 'jika dan hanya jika'.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa audit mandiri: domain, kasus batas (0, 1, negatif), pembagian oleh faktor variabel, pernyataan WLOG yang benar, dan substitusi balik solusi.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>P =&gt; Q tidak otomatis sama dengan Q =&gt; P; setiap klaim 'cari semua' wajib memuat pembuktian cukup dan perlu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca ulang setiap baris bukti dari atas ke bawah dengan pertanyaan: 'apakah ada kasus ketika baris ini gagal?'. 2. Tandai setiap pembagian (pastikan penyebut != 0) dan setiap akar kuadrat (pastikan &gt;= 0). 3. Periksa kelengkapan solusi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika menyelesaikan x^2 - 1 = k(x - 1), jangan lupa kasus x = 1. Ketika menyatakan 'satu-satunya solusi adalah (2, 3)', pastikan sudah membuktikan (2, 3) benar-benar memenuhi persamaan awal. Latihan: temukan celah logika pada argumen salah: 'karena x^2 ≡ 1 (mod 4) untuk x ganjil, maka x^2 + y^2 tidak bisa habis dibagi 4, sehingga x, y genap'.</p>
  <h4>Batas Cakupan</h4><p>Audit mandiri terbatas pada kebenaran matematis; kerapian bahasa mengikuti konvensi penulisan bukti olimpiade.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh aturan kehati-hatian Bab 1 Subbab D sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap langkah 'jelas' atau 'mudah dilihat' sebagai pengganti bukti eksistensi atau ketunggalan yang hilang.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan efisiensi dua bukti berbeda untuk satu klaim yang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E adalah membandingkan efisiensi dua bukti berbeda untuk satu klaim yang sama dalam kerangka menaksir kekuatan argumen dan memilih metode pembuktian. Rujukan utama: Larson (1983), ISBN 0-387-90803-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi kelebihan dan kekurangan dua metode berbeda (misal faktorisasi vs modular, atau ekstremal vs induksi) pada soal yang sama.</p>
  <h4>Poin bahasan</h4><p>Kriteria efisiensi: panjang bukti, risiko kesalahan kasus kecil, kemudahan generalisasi, dan ketergantungan pada lemma berat.. Rujukan: Larson (1983), ISBN 0-387-90803-X.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti langsung (konstruktif) vs bukti kontradiksi (non-konstruktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan satu soal dengan dua pendekatan berbeda, lalu bandingkan: apakah salah satu menghilangkan lebih banyak pembagian kasus dan lebih mudah diverifikasi oleh juri?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuktikan 3 | (n^3 - n) lewat faktorisasi (n-1)n(n+1) (1 baris) jauh lebih ringkas daripada menguji 3 kasus residu mod 3 (3 baris) maupun induksi (8 baris). Sebaliknya untuk 5 | (n^5 - n), residu mod 5 atau Fermat jauh lebih efisien daripada faktorisasi panjang. Latihan: bandingkan bukti faktorisasi dan bukti modular untuk membuktikan 6 | n(n+1)(2n+1).</p>
  <h4>Batas Cakupan</h4><p>Kedua bukti sama sahnya selama lengkap dan tanpa celah; pemilihan efisiensi lebih ditujukan pada kejelasan komunikasi dan penghematan waktu.</p>
  <h4>Keterkaitan</h4><p>Persiapan akhir menuju integrasi metode di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan faktorisasi rumit pada soal yang selesai dalam dua baris lewat kongruensi modular.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Metode: Faktorisasi, Modular, dan Invarian</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penggabungan dua atau lebih senjata dari Bab 1–16 dalam satu rangkaian bukti utuh: faktorisasi yang diikuti analisis modular, modular yang diikuti ekstremal/penurunan, serta pemanfaatan PHP bersama CRT.</p>
  <details>
  <summary><h3>A. Integrasi faktorisasi kreatif dan analisis modular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A adalah integrasi faktorisasi kreatif dan analisis modular dalam kerangka integrasi metode: faktorisasi, modular, dan invarian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memfaktorkan persamaan terlebih dahulu menjadi produk dua faktor, lalu menggunakan kongruensi modular untuk mengunci nilai FPB atau menggugurkan salah satu faktor.</p>
  <h4>Poin bahasan</h4><p>Pola: faktorisasi - lebih besar dari hitung gcd(faktor 1, faktor 2) - lebih besar dari terapkan mod p - lebih besar dari selesaikan kasus tersisa.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p | A dan p | B, maka p | (cA + dB) untuk setiap c, d bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan persamaan menjadi A * B = k^m. 2. Gunakan kombinasi linear untuk membatasi d = gcd(A, B). 3. Bila p | A mengunci A mod p, pakai info itu untuk menentukan apakah A dan B bisa menjadi perpangkatan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x^2 + 1 = y^3 di Z (kasus klasik ringan: untuk x genap). Tulis x^2 + 1 = y^3: cek mod 4 memaksa y ganjil dan x genap (karena x^2 ≡ 0, y^3 ≡ 1 mod 4). Dengan faktorisasi di Z[i] di luar cakupan, gunakan contoh di Z: buktikan y^2 = x^3 + 7 (Bab 8B) dengan faktorisasi (x+2)(x^2 - 2x + 4) diikuti mod 4 untuk mengunci paritas dan p ≡ 3 (mod 4). Latihan: selesaikan 2^x + 1 = y^2 di bulat positif dengan faktorisasi y^2 - 1 = (y-1)(y+1) = 2^x dan mod 4.</p>
  <h4>Batas Cakupan</h4><p>Tetap berada dalam Z; faktorisasi bilangan aljabar Z[i] atau Z[sqrt(-d)] bukan bagian buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2–3 dengan Bab 6–8 (Andreescu dkk., 2007, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Melupakan kasus y - 1 dan y + 1 keduanya genap dengan gcd tepat 2 saat menyelesaikan (y-1)(y+1) = 2^x.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi bounding ukuran dengan pemangkasan paritas dan modular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B adalah integrasi bounding ukuran dengan pemangkasan paritas dan modular dalam kerangka integrasi metode: faktorisasi, modular, dan invarian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai ketaksamaan ukuran untuk memangkas rentang hingga tersisa 5–10 kandidat, lalu memakai modular untuk menyaring kandidat secara instan tanpa menghitung nilai besar.</p>
  <h4>Poin bahasan</h4><p>Reduksi dua lapis: lapis 1 (ukuran/diskriminan - lebih besar dari rentang [a, b]); lapis 2 (mod 3, 4, 8 - lebih besar dari buang 80% kandidat); lapis 3 (uji nilai tersisa).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi himpunan solusi: S = S_batas irisan S_mod.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dapatkan batas atas/bawah dengan Bab 5. 2. Hitung residu mod 3, 4, atau 8 yang sah dari persamaan asli. 3. Hanya substitusi nilai di rentang yang memenuhi residu sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan n^2 + 3n + 10 = y^2 di bulat positif dengan cepat. Apit: (n+1)^2 &lt; E &lt; (n+3)^2 untuk n &gt;= 1 sehingga wajib y = n + 2, atau perhatikan n = 6 memberi 64 = 8^2 (satu-satunya!). Dengan mod 4: n^2 + 3n + 2 ≡ (n+1)(n+2) ≡ 0 atau 2 (mod 4). Karena kuadrat tak mungkin 2 (mod 4), n ≡ 2 atau 3 (mod 4) langsung membuang setengah kandidat. Latihan: gabungkan bounding dan mod 3 untuk mencari semua bulat positif (x, y) pada 2^x + 3^y = z^2? (Atau pada x^2 + 5x + 12 = y^2).</p>
  <h4>Batas Cakupan</h4><p>Pastikan rentang pengecualian N_0 tetap diperiksa terpisah agar solusi kecil tidak terbuang.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 5 dengan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menguji mod pada nilai yang tidak memenuhi persamaan asli setelah salah mereduksi tanda.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi rumah merpati dengan sifat keterbagian dan CRT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C adalah integrasi rumah merpati dengan sifat keterbagian dan crt dalam kerangka integrasi metode: faktorisasi, modular, dan invarian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuktikan klaim eksistensi konfigurasi berstruktur dengan memilih merpati dari hasil konstruksi CRT atau mengombinasikan dua lapisan kotak.</p>
  <h4>Poin bahasan</h4><p>Lapisan 1: bangun n objek berstruktur; Lapisan 2: terapkan PHP untuk menemukan dua objek dengan selisih terkendali; Lapisan 3: gabungkan hasil memakai FPB/CRT.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan berantai CRT -&gt; PHP atau PHP -&gt; FPB.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika perlu satu objek yang memenuhi syarat jamak, bangun lewat CRT. 2. Jika perlu dua objek yang terkait dalam himpunan terbatas, saring dengan PHP sesuai kelas residu yang dibangun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: buktikan bahwa untuk setiap himpunan berisi n bilangan asli selalu terdapat subhimpunan tak kosong yang jumlahnya habis dibagi n, dan bila setiap bilangan coprime dengan n maka terdapat subhimpunan yang tidak mengandung kelipatan n tunggal. Latihan: gunakan PHP bersama sifat p | (a - b) untuk membuktikan bahwa dalam setiap himpunan 7 bilangan bulat, ada dua bilangan yang jumlahnya atau selisihnya habis dibagi 10.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integrasi elementer tanpa menggunakan teorema kombinatorika aditif (Erdős-Ginzburg-Ziv).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 11 dengan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan himpunan kotak dengan himpunan objek sehingga terjadi salah hitung batas n vs n + 1.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi prinsip ekstremal dengan paritas dan valuasi 2-adik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D adalah integrasi prinsip ekstremal dengan paritas dan valuasi 2-adik dalam kerangka integrasi metode: faktorisasi, modular, dan invarian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai pemilihan elemen ekstrem (min x + y + z atau min v_2) pada persamaan homogen untuk melahirkan kontradiksi dalam dua atau tiga langkah.</p>
  <h4>Poin bahasan</h4><p>Memilih solusi dengan sum x_i minimum; membuktikan semua elemen habis dibagi 2 atau p via mod; menskalakan turun untuk mendapatkan kontradiksi.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>x, y, z &gt; 0, solusi minimal =&gt; gcd(x, y, z) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari homogenitas, bagi solusi minimal dengan gcd sehingga langsung diasumsikan gcd(x, y, z) = 1. 2. Gunakan paritas atau mod p untuk membuktikan p | x, p | y, p | z. 3. Kontradiksi langsung dengan gcd = 1 (lebih ringkas dari penurunan berulang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan x^2 + y^2 = 3z^2 hanya memiliki solusi bulat (0, 0, 0), asumsikan terdapat solusi bulat tak nol dengan gcd(x, y, z) = 1. Mod 3 memaksa 3 | x dan 3 | y. Substitusi x=3a, y=3b memberi 3(a^2+b^2) = z^2 =&gt; 3 | z. Jadi 3 | gcd(x, y, z) = 1, kontradiksi! Latihan: gunakan gcd(x, y, z) = 1 dan mod 7 untuk membuktikan x^3 + 2y^3 + 4z^3 = 0 hanya punya solusi (0, 0, 0).</p>
  <h4>Batas Cakupan</h4><p>Trik gcd(x, y, z) = 1 hanya berlaku pada persamaan homogen (semua suku berderajat sama).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 10 Subbab C dengan Bab 12 (Andreescu dkk., 2007, Bab 1.5).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengasumsikan gcd(x, y, z) = 1 pada persamaan tak homogen seperti x^2 + y^2 = 3z^2 + 1.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi konstruksi eksplisit dengan uji batas invarian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E adalah integrasi konstruksi eksplisit dengan uji batas invarian dalam kerangka integrasi metode: faktorisasi, modular, dan invarian. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelesaikan soal optimasi ('tentukan nilai minimum/maksimum k sehingga...') melalui pola wajib: (1) bukti batas lewat invarian/PHP, dan (2) konstruksi eksplisit yang mencapai batas.</p>
  <h4>Poin bahasan</h4><p>Struktur jawaban 2 bagian: bukti batas (tidak bisa lebih baik dari k) dan contoh konstruksi (k benar-benar tercapai).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai optimal = k &lt;=&gt; (untuk semua konfigurasi valid, nilai &lt;= k) DAN (ada satu konfigurasi valid dengan nilai = k).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan eksperimen kecil untuk menebak nilai optimal k. 2. Buktikan batas bahwa k + 1 mustahil (memakai invarian, mod, atau PHP). 3. Berikan satu contoh konkret eksplisit untuk k dan verifikasi seluruh syarat soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berapa banyak bilangan bulat paling banyak yang dapat dipilih dari {1, 2, ..., 20} sehingga tidak ada dua bilangan yang berselisih 3? Bagi menjadi 3 kelas mod 3: mod 0 (6 angka: 3,6,9,12,15,18), mod 1 (7 angka: 1,4,7,10,13,16,19), mod 2 (7 angka: 2,5,8,11,14,17,20). Pada tiap rantai panjang L, maksimum yang bisa dipilih adalah ceil(L/2). Total batas atas: 3 + 4 + 4 = 11. Konstruksi eksplisit mencapai 11: {3,9,15} gabung {1,7,13,19} gabung {2,8,14,20}. Latihan: tentukan maksimum banyak bilangan di {1..20} tanpa dua bilangan berselisih 4.</p>
  <h4>Batas Cakupan</h4><p>Kedua bagian wajib ada; bukti batas saja atau konstruksi saja hanya bernilai separuh dalam penilaian olimpiade.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 11, 13, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya memberikan contoh konstruksi 11 angka lalu berhenti tanpa membuktikan 12 angka mustahil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Menyeluruh Dua Klaim Olimpiade Bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan bedah tuntas dua kajian kasus autentik berformat pembuktian olimpiade penuh, dari tahap pembacaan masalah, eksplorasi awal, kegagalan rute naif, hingga penulisan bukti final yang rapat dan verifikasi akhir.</p>
  <details>
  <summary><h3>A. Kajian Kasus 1 — Pemetaan awal dan eksplorasi persamaan faktorisasi-modular</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19A adalah kajian kasus 1 — pemetaan awal dan eksplorasi persamaan faktorisasi-modular dalam kerangka kajian kasus menyeluruh dua klaim olimpiade bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memecah klaim 'tentukan seluruh pasangan bilangan bulat positif (x, y) sehingga 2^x + 1 = y^2' (beserta varian pangkat lebih tinggi) secara bertahap.</p>
  <h4>Poin bahasan</h4><p>Eksplorasi kasus kecil (x=1,2,3,4); identifikasi satu solusi (3, 3); merancang hipotesis ketunggalan.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan target: 2^x + 1 = y^2 untuk x, y bulat positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji x = 1..5: (1, 3 bukan kuadrat), (2, 5 bukan), (3, 9 = 3^2 sah!), (4, 17 bukan), (5, 33 bukan). 2. Ajukan konjektur bahwa hanya (x, y) = (3, 3) yang memenuhi. 3. Pilih rute faktorisasi y^2 - 1 = 2^x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemetaan awal mencatat bahwa y pasti ganjil (sebab 2^x + 1 ganjil), sehingga kedua faktor y - 1 dan y + 1 adalah bilangan genap berurutan. Latihan: lakukan eksplorasi serupa untuk 3^x + 1 = y^2.</p>
  <h4>Batas Cakupan</h4><p>Tidak memanggil Teorema Mihăilescu (Catalan) sebagai kotak hitam karena tujuan buku adalah pembuktian elementer mandiri.</p>
  <h4>Keterkaitan</h4><p>Menggunakan alur diagnostik Bab 17 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan konjektur sebagai fakta sebelum bukti umum selesai disusun.</p>
  </details>
  <details>
  <summary><h3>B. Kajian Kasus 1 — Bukti final, penyaringan FPB, dan verifikasi akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19B adalah kajian kasus 1 — bukti final, penyaringan fpb, dan verifikasi akhir dalam kerangka kajian kasus menyeluruh dua klaim olimpiade bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun bukti lengkap, memeriksa seluruh kasus batas, serta memastikan tidak ada solusi tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Faktorisasi (y - 1)(y + 1) = 2^x; batas gcd(y - 1, y + 1) = 2; penguncian salah satu faktor tepat 2.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>y - 1 = 2^a dan y + 1 = 2^b dengan 0 &lt;= a &lt; b, a + b = x.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Dari y - 1 = 2^a dan y + 1 = 2^b, kurangkan: 2^b - 2^a = 2 &lt;=&gt; 2^a (2^(b-a) - 1) = 2. 2. Karena 2^(b-a) - 1 ganjil dan positif, wajib 2^a = 2 (a = 1) dan 2^(b-a) - 1 = 1 (b - a = 1, b = 2). 3. Jadi x = a + b = 3 dan y = 2^1 + 1 = 3. 4. Uji balik: 2^3 + 1 = 9 = 3^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan bukti 4 baris tersebut, seluruh bilangan bulat positif terjamin tercakup. Bandingkan dengan varian 3^x - 1 = y^2 (uji mod 4 memaksa x genap; faktorisasi (3^(x/2) - y)(3^(x/2) + y) = 1 memberi 0 solusi positif!). Latihan: susun bukti lengkap untuk 2^x - 1 = y^2 di bulat positif (jawaban: hanya (1, 1)).</p>
  <h4>Batas Cakupan</h4><p>Untuk kasus pangkat umum a^x ± b^y = 1 (Catalan), pendekatan elementer hanya mencakup kasus kecil terpilih.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 3 Subbab E, Bab 10 Subbab D, dan Bab 18 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecualikan kemungkinan y = 1 (yang memberi y - 1 = 0, sehingga 2^x = 0 mustahil).</p>
  </details>
  <details>
  <summary><h3>C. Kajian Kasus 2 — Pemetaan klaim eksistensi-konstruksi dan eksperimen kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19C adalah kajian kasus 2 — pemetaan klaim eksistensi-konstruksi dan eksperimen kecil dalam kerangka kajian kasus menyeluruh dua klaim olimpiade bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedah klaim optimasi dan konstruksi: 'untuk setiap bilangan asli n &gt;= 1, buktikan ada n bilangan bulat positif berurutan yang setiap unsurnya habis dibagi suatu bilangan p^2 dengan p prima, dan konstruksikan contoh eksplisit untuk n = 2'.</p>
  <h4>Poin bahasan</h4><p>Identifikasi jenis klaim (eksistensi konstruktif); pemilihan alat utama (CRT pada p_i^2); perumusan strategi untuk contoh eksplisit terkecil.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: blok x + 1, x + 2, ..., x + n sehingga tiap x + i memuat faktor p_i^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih n bilangan prima berbeda p_1 &lt; p_2 &lt; ... &lt; p_n. 2. Pastikan modulus m_i = p_i^2 saling koprima berpasangan. 3. Rancang sistem x + i ≡ 0 (mod p_i^2). 4. Uji secara manual untuk n = 2 dengan p_1 = 2, p_2 = 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk n = 2 dengan m_1 = 4 dan m_2 = 9, sistemnya x ≡ -1 ≡ 3 (mod 4) dan x ≡ -2 ≡ 7 (mod 9). Solusi terkecil positif adalah x = 7 (karena 7 mod 4 = 3 dan 7 mod 9 = 7). Bloknya adalah (8, 9), dengan 4 | 8 dan 9 | 9! Latihan: cari solusi terkecil untuk urutan terbalik x ≡ -1 (mod 9) dan x ≡ -2 (mod 4) lalu periksa kedua bilangannya.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi CRT tidak selalu menghasilkan blok terkecil global untuk n &gt;= 3 (sebagai contoh untuk n = 3 blok 48, 49, 50 jauh lebih kecil dari solusi CRT p = 2, 3, 5 yaitu 548, 549, 550).</p>
  <h4>Keterkaitan</h4><p>Menggunakan alur konstruksi Bab 16 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua solusi kongruensi x ≡ 3 (mod 4) dan x ≡ 7 (mod 9) memberikan x = 3 * 7 = 21 alih-alih menyelesaikannya secara benar.</p>
  </details>
  <details>
  <summary><h3>D. Kajian Kasus 2 — Verifikasi bukti lengkap dan audit kebenaran setiap langkah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19D adalah kajian kasus 2 — verifikasi bukti lengkap dan audit kebenaran setiap langkah dalam kerangka kajian kasus menyeluruh dua klaim olimpiade bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menuliskan bukti formal yang kebal terhadap sanggahan juri, mencakup sifat koprima, jaminan solusi positif, serta bukti tiap elemen tidak prima.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan syarat CRT; penulisan bukti eksistensi x lebih besar dari 0; bukti setiap x + i memiliki pembagi sejati p_i dan p_i^2.. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i = 1..n: p_i^2 | (x + i) dan x + i &gt;= p_i^2 &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan pemilihan prima p_1, ..., p_n berbeda. 2. Buktikan gcd(p_i^2, p_j^2) = 1 untuk i != j. 3. Panggil CRT untuk menjamin eksistensi solusi x_0 (mod M), lalu pilih x = x_0 dengan x &gt;= 0 agar x + i &gt;= 1. 4. Verifikasi tiap x + i komposit dan tak bebas kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari x &gt;= 0, diperoleh x + i &gt;= p_i^2 (karena x + i positif dan habis dibagi p_i^2). Karena p_i &gt;= 2, maka p_i^2 &gt;= 4, sehingga tiap bilangan dalam blok berurutan tersebut jelas komposit dan tak bebas kuadrat. Latihan: adaptasi bukti audit yang sama untuk klaim 'ada n bilangan berurutan yang masing-masing habis dibagi kubik prima'.</p>
  <h4>Batas Cakupan</h4><p>Penulisan tidak boleh melewati langkah pembuktian bahwa gcd(p_i^2, p_j^2) = 1.</p>
  <h4>Keterkaitan</h4><p>Menerapkan daftar periksa audit mandiri Bab 17 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil solusi x negatif dari CRT lalu lupa menambahkan kelipatan M agar seluruh x + i bernilai positif.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman peta penguasaan buku dan transisi ke cabang lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19E adalah rangkuman peta penguasaan buku dan transisi ke cabang lanjutan dalam kerangka kajian kasus menyeluruh dua klaim olimpiade bilangan. Rujukan utama: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan seluruh 19 bab yang telah dipelajari dalam Buku 37 dengan peta buku tetangga pada rumpun Teori Bilangan.</p>
  <h4>Poin bahasan</h4><p>Sintesis 4 pilar: faktorisasi, modular, invarian/ekstremal, konstruksi CRT; penegasan batas terhadap Buku 23 (turun-tak-hingga lanjut), Buku 36 (LTE dan ordo), serta Buku 38–39 (masalah terbuka prima dan terkaan klasik).. Rujukan: Andreescu, Andrica, &amp; Feng (2007), ISBN 978-0-8176-4527-4.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kelanjutan: Buku 37 -&gt; Buku 23 (metode turun-tak-hingga lanjutan), Buku 36 (LTE &amp; ordo), Buku 38 (masalah terbuka prima).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit penguasaan empat pilar: (1) dapat menyelesaikan persamaan bilinear/pangkat lewat faktorisasi, (2) dapat memilih modulus optimal untuk penyangkalan, (3) dapat merancang invarian/monovarian/PHP/ekstremal, (4) dapat membangun konstruksi CRT secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rancang satu set latihan campuran berisi 4 soal (masing-masing mewakili 1 pilar) dan tentukan metode mana yang paling efisien sebelum mengerjakannya. Latihan: evaluasi dua soal dari Buku 37 lalu petakan prasyaratnya jika ingin melanjutkannya ke Buku 36 (LTE dan pangkat).</p>
  <h4>Batas Cakupan</h4><p>Buku 37 berhenti pada metode olimpiade elementer di Z; masalah terbuka bilangan prima menjadi cakupan Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 37 secara utuh dan menghubungkan secara rapi ke Buku 23, 36, 38, dan 39.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke LTE (Buku 36) atau terkaan terbuka (Buku 38) tanpa menguasai verifikasi dasar faktorisasi, paritas, dan modulus kecil.</p>
  </details>
</details>

<h2>Referensi dan Keterlacakan Sumber</h2>
<ol>
  <li>Andreescu, T., Andrica, D., &amp; Feng, Z. (2007). <em>104 Number Theory Problems: From the Training of the USA IMO Team</em>. Birkh&auml;user. ISBN 978-0-8176-4527-4. Dipakai pada Bab 1, 2, 5, 10, 12, 13, 14, 18, dan 19.</li>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (ed. ke-7). McGraw-Hill. ISBN 978-0-07-338314-9. Dipakai pada Bab 3, 6, 7, 8, 9, 15, dan 16.</li>
  <li>Larson, L. C. (1983). <em>Problem-Solving Through Problems</em>. Springer. ISBN 0-387-90803-X. Dipakai pada Bab 4, 11, dan 17.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (ed. ke-5). Wiley. ISBN 0-471-54600-3. Dipakai sebagai rujukan pendamping pada Bab 3, 6, 8, 10, dan 16.</li>
</ol>
