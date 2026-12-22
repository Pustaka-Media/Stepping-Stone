<h1>Persamaan Diophantine Linear dan Penyelesaian Parametrik</h1>
<p>Cetak biru ini merancang buku <strong>Persamaan Diophantine Linear dan Penyelesaian Parametrik</strong> (Buku 20, Bidang 01. Matematika, Cabang 12. Teori Bilangan, Rumpun 05. Persamaan Diophantine). Fokus buku ini adalah teori lengkap, prosedur konstruktif, dan penerapan persamaan Diophantine linear dua hingga banyak variabel: gagasan domain bilangan bulat dan sejarah klasik (Diophantus, Aryabhata, Bachet, B&eacute;zout), bentuk standar dua peubah dan kasus degenerat, pembuktian teorema eksistensi FPB(<em>a</em>, <em>b</em>) | <em>c</em>, pencarian solusi khusus via algoritma Euclid diperluas dan kongruensi modulo kecil, pembuktian rumus solusi umum parametrik, tafsiran geometris dan pertukaran parameter, eliminasi bertahap tiga dan banyak peubah, kendala tak negatif serta rentang bersyarat, aplikasi penukaran uang dan teorema Frobenius dua denominasi, tabel langkah audit 6 kolom, katalog kesalahan umum, bank latihan bertingkat, pencacahan cepat banyak solusi, jembatan ke kongruensi linear, serta kajian kasus logistik pembagian beban angkut dua kendaraan.</p>
<p><strong>Batas Cakupan:</strong> persamaan Diophantine linear dua dan banyak variabel, eksistensi solusi, bentuk parametrik, kendala tak negatif/rentang, masalah Frobenius dua peubah, dan penerapannya; teori kongruensi linear umum dan sistem CRT penuh menjadi milik Buku 07, tripel Pythagoras serta bentuk kuadrat ternari menjadi milik Buku 21, jumlah dua hingga empat kuadrat menjadi milik Buku 22, metode turun tak hingga menjadi milik Buku 23, dan perhitungan FPB/KPK tingkat sekolah menjadi milik cabang Aritmatika.</p>
<p><strong>Profil Pembaca &amp; Prasyarat:</strong> mahasiswa S1 matematika/pendidikan matematika/ilmu komputer, guru pembina olimpiade, serta pembelajar mandiri yang sudah memahami operasi pembagian bulat, keterbagian dasar, dan FPB.</p>
<h2>Daftar Bab Buku 20</h2>
<ol>
<li>Bab 1: Gagasan persamaan Diophantine (5 subbab)</li>
<li>Bab 2: Bentuk dua peubah (6 subbab)</li>
<li>Bab 3: Syarat keberadaan solusi (5 subbab)</li>
<li>Bab 4: Solusi khusus pertama (6 subbab)</li>
<li>Bab 5: Solusi umum parametrik (5 subbab)</li>
<li>Bab 6: Tafsiran parameter (5 subbab)</li>
<li>Bab 7: Penyelesaian dengan tiga peubah (6 subbab)</li>
<li>Bab 8: Penyelesaian tak negatif (5 subbab)</li>
<li>Bab 9: Membatasi solusi pada rentang (5 subbab)</li>
<li>Bab 10: Penerapan pada penukaran uang (6 subbab)</li>
<li>Bab 11: Tabel langkah penyelesaian (5 subbab)</li>
<li>Bab 12: Kesalahan umum Diophantine linear (5 subbab)</li>
<li>Bab 13: Latihan dua peubah (5 subbab)</li>
<li>Bab 14: Latihan banyak peubah (5 subbab)</li>
<li>Bab 15: Soal cerita pembelian dua jenis barang (5 subbab)</li>
<li>Bab 16: Menaksir banyak solusi sah (5 subbab)</li>
<li>Bab 17: Diophantine dan kongruensi (5 subbab)</li>
<li>Bab 18: Kajian kasus pembagian beban angkut dua kendaraan (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan persamaan Diophantine</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memperkenalkan makna persamaan Diophantine, perbedaan antara domain bilangan bulat dan bilangan real, sejarah klasik dari Diophantus hingga Bezout, serta batas cakupan buku terhadap kongruensi linear dan bentuk kuadrat.</p>
  <details>
  <summary><h3>A. Penyelesaian bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Definisi dasar persamaan Diophantine sebagai persamaan polinomial berkoefisien bulat yang hanya mencari akar bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan himpunan solusi bilangan bulat Z dari solusi rasional Q atau real R untuk persamaan aljabar sederhana, serta menuliskan syarat keanggotaan domain pada setiap langkah.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi persamaan Diophantine polinomial atas Z.</li><li>Perbandingan ruang solusi 2x + 3y = 6 di R (garis kontinu) dan di Z (titik kisi diskret).</li><li>Peran konteks diskret: jumlah unit barang, koin, wadah, atau jadwal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Diophantine adalah persamaan F(x1, ..., xn) = 0 dengan koefisien bulat yang dicari solusinya pada Z^n (atau subhimpunan Z_{&ge;0}^n, Z_{&gt;0}^n). Notasi himpunan solusi: S = {(x1, ..., xn) &isin; Z^n : F(x1, ..., xn) = 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi kandidat (x0, y0), periksa dua syarat terpisah: (1) substitusi aljabar memenuhi ruas kiri = ruas kanan; (2) semua komponen berupa bilangan bulat dan memenuhi batasan tanda soal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + 4y = 5 punya solusi real (0, 5/4) tetapi S = &empty; di Z^2 karena ruas kiri selalu genap sementara 5 ganjil. Latihan: tentukan apakah 6x - 9y = 14 dan 6x - 9y = 15 mungkin memiliki solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan konsep solusi bulat; pembuktian syarat FPB formal dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual untuk bentuk dua peubah pada Bab 2 dan seluruh buku ini. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi pecahan yang rapi seperti x = 1,5 atau y = 5/4 sah sebagai solusi persamaan Diophantine.</p>
  </details>
  <details>
  <summary><h3>B. Sejarah ringkas Diophantus, Aryabhata, dan Bezout</h3></summary>
  <p><strong>Catatan:</strong> Perkembangan historis penyelesaian persamaan linear bulat dari Yunani Kuno, India, hingga Eropa modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan metode modern algoritma Euclid diperluas dan identitas Bezout dalam linimasa sejarah matematika yang akurat.</p>
  <h4>Poin bahasan</h4><ul><li>Diophantus dari Aleksandria (abad ke-3 M) dalam karya Arithmetica.</li><li>Metode kuttaka oleh Aryabhata (499 M) dan pengembangan Brahmagupta (628 M).</li><li>Algoritma Euclid dan perumusan formal identitas Bezout oleh Etienne Bezout (1779) serta Claude Gaspard Bachet (1612).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Identitas Bezout menyatakan bahwa untuk setiap pasangan bulat (a, b) tidak keduanya nol dengan d = FPB(a, b), terdapat bilangan bulat s, t sedemikian sehingga a&middot;s + b&middot;t = d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan konsep historis yang relevan secara komputasional: pembagian berulang Euclid menghitung FPB(a, b), kemudian substitusi mundur (kuttaka/Bachet) mengekstrak koefisien Bezout (s, t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh historis: mencari pasangan (s, t) untuk 17s + 13t = 1 melalui substitusi mundur: 17 = 1&middot;13 + 4, 13 = 3&middot;4 + 1, sehingga 1 = 13 - 3(17 - 13) = 4&middot;13 - 3&middot;17, jadi (s, t) = (-3, 4). Latihan: lakukan langkah serupa untuk 23s + 19t = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada lintasan teknis metode linear; biografi lengkap matematikawan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tradisi historis dengan prosedur solusi khusus pada Bab 4. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menyangka Diophantus sendiri hanya mencari solusi bulat; dalam Arithmetica ia sering menerima solusi rasional positif.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi linear dan non-linear</h3></summary>
  <p><strong>Catatan:</strong> Pembedaan derajat total suku persamaan Diophantine untuk mengarahkan strategi penyelesaian yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan persamaan ke kategori linear, kuadrat, atau derajat tinggi dan memilih buku atau metode rujukan yang sesuai.</p>
  <h4>Poin bahasan</h4><ul><li>Ciri persamaan Diophantine linear: derajat total setiap suku variabel maksimum 1.</li><li>Contoh kontras persamaan non-linear: x^2 + y^2 = z^2, x^2 - Dy^2 = 1, dan x^3 + y^3 = z^3.</li><li>Alasan metode parametrik linear gagal pada persamaan derajat dua atau lebih.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk linear umum dalam n variabel: a1&middot;x1 + a2&middot;x2 + ... + an&middot;xn = c dengan a_i, c &isin; Z. Tidak ada suku perkalian antarvariabel seperti x&middot;y atau pangkat lebih dari 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji derajat: hitung jumlah eksponen variabel pada tiap suku. Jika semua suku non-konstan berderajat tepat 1, persamaan bersifat linear. Jika ada suku berderajat &ge; 2 (misalnya x&middot;y = 12), klasifikasikan sebagai non-linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5x - 7y + 2z = 11 adalah linear; 3x + xy = 10 adalah non-linear (dapat difaktorkan sebagai x(3 + y) = 10); x^2 + y^2 = 25 adalah kuadrat. Latihan: klasifikasikan 4x + 5y = 20, x/y + 1 = 3, dan x^2 - 2y^2 = 1.</p>
  <h4>Batas Cakupan</h4><p>Buku ini hanya menyelesaikan kategori linear; persamaan kuadrat seperti Pythagoras diserahkan ke Buku 21.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas buku dibandingkan cabang Diophantine kuadrat dan kongruensi. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan xy = k bersifat linear karena masing-masing variabel berpangkat 1.</p>
  </details>
  <details>
  <summary><h3>D. Representasi geometris titik kisi pada garis</h3></summary>
  <p><strong>Catatan:</strong> Tafsiran visual solusi persamaan linear dua variabel sebagai titik koordinat bulat yang dilewati garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan himpunan solusi ax + by = c sebagai titik kisi teratur pada bidang Kartesius dengan vektor langkah tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Garis ax + by = c pada R^2 dan himpunan kisi Z^2.</li><li>Vektor arah minimal titik kisi: v = (b/d, -a/d) dengan d = FPB(a, b).</li><li>Jarak tetap antartitik solusi berurutan sepanjang garis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik kisi (lattice point) adalah titik (x, y) &isin; Z^2. Jika d = FPB(a, b) membagi c, maka himpunan solusi membentuk barisan aritmetika titik: P_t = (x0, y0) + t&middot;(b/d, -a/d) untuk t &isin; Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menggambar: (1) bagi persamaan dengan d; (2) temukan satu titik kisi awal P0; (3) tentukan vektor langkah minimal v = (b/d, -a/d); (4) plot titik P0 + t&middot;v untuk beberapa nilai t negatif, nol, dan positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + 3y = 12 (d = 1) melewati P0 = (6, 0) dengan vektor v = (3, -2), menghasilkan ..., (0, 4), (3, 2), (6, 0), (9, -2), ... Latihan: gambar titik kisi pada garis 4x - 6y = 8 untuk -10 &le; x &le; 10.</p>
  <h4>Batas Cakupan</h4><p>Geometri titik kisi tingkat lanjut seperti teorema Pick atau geometri bilangan Minkowski berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi visual untuk parameter t yang dibahas formal pada Bab 5 dan Bab 6. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan vektor langkah (b, -a) padahal d = FPB(a, b) &gt; 1, sehingga melompati titik solusi sah di antaranya.</p>
  </details>
  <details>
  <summary><h3>E. Peta cakupan terhadap buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Penegasan batas peran Buku 20 dibanding Buku 07 (kongruensi linear), Buku 21 (Pythagoras), dan Buku 11 (FPB/KPK sekolah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menavigasi seri Teori Bilangan tanpa kebingungan mana materi prasyarat, materi inti, dan materi lanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Prasyarat dari cabang Aritmatika dan Buku 01&ndash;04: pembagian bulat, algoritma Euclid dasar.</li><li>Kesetaraan teknis dengan kongruensi linear Buku 07 sebagai alat bantu, bukan pengganti fokus utama.</li><li>Transisi ke Buku 21 (tripel Pythagoras), Buku 22 (jumlah kuadrat), dan Buku 23 (turun tak hingga).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ax + by = c setara dengan sistem kongruensi ax &equiv; c (mod |b|) bila b &ne; 0. Namun pada Buku 20 titik beratnya adalah struktur parametrik Z^n dan batasan rentang/tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta belajar: kuasai syarat FPB dan Euclid diperluas (Bab 2&ndash;4) &rarr; kuasai parametrisasi umum (Bab 5&ndash;6) &rarr; perluas ke banyak variabel dan kendala (Bab 7&ndash;10) &rarr; terapkan pada soal dan jembatan kongruensi (Bab 11&ndash;18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembeda: menyelesaikan 15x &equiv; 9 (mod 24) adalah fokus Buku 07 (himpunan kelas sisa mod 24); menuliskan semua pasangan (x, y) &isin; Z_{&ge;0}^2 yang memenuhi 15x + 24y = 9 adalah fokus Buku 20. Latihan: sebutkan perbedaan bentuk jawaban untuk keduanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori sistem kongruensi Tiongkok penuh atau pembuktian teorema Fermat-Euler.</p>
  <h4>Keterkaitan</h4><p>Melengkapi orientasi awal sebelum memasuki pembahasan teknis bentuk dua peubah pada Bab 2. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat y &isin; Z saat menyalin solusi kongruensi x &equiv; x0 (mod m) menjadi pasangan Diophantine.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Bentuk dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah anatomi persamaan linear dua variabel ax + by = c secara menyeluruh, termasuk kasus degenerat ketika salah satu atau kedua koefisien bernilai nol, normalisasi tanda, dan penyederhanaan dengan FPB.</p>
  <details>
  <summary><h3>A. Anatomi koefisien a, b, dan konstanta c</h3></summary>
  <p><strong>Catatan:</strong> Peran masing-masing parameter dalam persamaan ax + by = c serta konvensi domain koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi koefisien variabel, konstanta ruas kanan, dan implikasi langsung jika koefisien bernilai negatif atau besar.</p>
  <h4>Poin bahasan</h4><ul><li>Peran koefisien a, b sebagai bobot linear terhadap x, y.</li><li>Peran konstanta c sebagai target kombinasi linear.</li><li>Konvensi penulisan standar dengan memindahkan semua variabel ke ruas kiri dan konstanta ke ruas kanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk standar dua peubah: ax + by = c dengan a, b, c &isin; Z. Himpunan semua nilai yang dapat dicapai ruas kiri saat (x, y) menjelajah Z^2 adalah ideal aZ + bZ = dZ, dengan d = FPB(|a|, |b|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah normalisasi: (1) pindahkan suku x dan y ke ruas kiri, konstanta ke ruas kanan; (2) bila semua koefisien pecahan atau desimal berhingga, kalikan kedua ruas dengan KPK penyebut agar seluruh koefisien bulat; (3) catat nilai a, b, c asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 0,5x - (2/3)y = 4 dikalikan 6 menjadi 3x - 4y = 24 dengan a = 3, b = -4, c = 24. Latihan: ubah (3/4)x = 5 - (1/2)y ke bentuk standar berkoefisien bulat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menerima koefisien irasional seperti &radic;2&middot;x + y = 3 sebagai Diophantine linear standar atas Z.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input bersih bagi uji kasus degenerat pada Subbab 2B dan uji FPB pada Bab 3. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda konstanta atau koefisien ketika memindahkan suku melewati tanda sama dengan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus degenerat: a = 0 atau b = 0</h3></summary>
  <p><strong>Catatan:</strong> Analisis tuntas persamaan ketika salah satu koefisien variabel bernilai nol sehingga garis sejajar sumbu koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan semua kemungkinan degenerat tanpa membagi dengan nol dalam rumus umum.</p>
  <h4>Poin bahasan</h4><ul><li>Subkasus a = 0, b &ne; 0: persamaan tereduksi menjadi by = c.</li><li>Subkasus a &ne; 0, b = 0: persamaan tereduksi menjadi ax = c.</li><li>Subkasus a = 0, b = 0: kontradiksi (c &ne; 0) atau identitas trivial (c = 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila a = b = 0 dan c = 0, maka S = Z^2. Bila a = b = 0 dan c &ne; 0, maka S = &empty;. Bila a = 0 dan b &ne; 0, maka S = {(x, c/b) : x &isin; Z} jika b | c, dan S = &empty; jika b &nmid; c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa degenerasi sebelum memanggil algoritma Euclid: cek apakah a = 0 atau b = 0. Jangan menerapkan rumus langkah (b/d, -a/d) tanpa memeriksa apakah keduanya tak nol karena pembagian dengan FPB(0, 0) = 0 tidak terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 0x + 5y = 20 memiliki solusi S = {(x, 4) : x &isin; Z}; 0x + 5y = 12 tidak memiliki solusi bulat; 0x + 0y = 0 memiliki solusi seluruh Z^2. Latihan: tentukan himpunan solusi untuk 7x + 0y = -21 dan 0x + 0y = 3.</p>
  <h4>Batas Cakupan</h4><p>Hanya kasus degenerat dua variabel; sistem linear degenerat lebih dari dua persamaan dibahas secara singkat pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan celah domain sebelum memasuki algoritma utama non-degenerat. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Membagi persamaan dengan a = 0 atau menganggap variabel yang koefisiennya nol harus bernilai 0.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi tanda negatif pada koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menangani a &lt; 0, b &lt; 0, atau c &lt; 0 dengan substitusi variabel bantu agar algoritma Euclid selalu bekerja pada bilangan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah persamaan bertanda negatif ke persamaan ekuivalen berkoefisien positif lalu mengembalikan solusi ke variabel asli.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi u = -x jika a &lt; 0 dan v = -y jika b &lt; 0.</li><li>Mengalikan seluruh persamaan dengan -1 bila c &lt; 0 atau a &lt; 0.</li><li>Konvensi FPB positif: FPB(a, b) selalu didefinisikan sebagai FPB(|a|, |b|) &ge; 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika ax + by = c dengan a &lt; 0 atau b &lt; 0, tetapkan a' = |a| &gt; 0, b' = |b| &gt; 0, dan u = sgn(a)&middot;x, v = sgn(b)&middot;y, sehingga a'u + b'v = c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tandai tanda asli sgn(a) dan sgn(b); (2) selesaikan a'u + b'v = c dalam variabel u, v; (3) kembalikan x = sgn(a)&middot;u dan y = sgn(b)&middot;v; (4) uji substitusi kembali ke persamaan asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: -12x + 18y = -30. Misal u = -x, v = y, diperoleh 12u + 18v = -30, bagi 6 menjadi 2u + 3v = -5. Solusi khusus (u0, v0) = (-1, -1), jadi (x0, y0) = (1, -1). Cek: -12(1) + 18(-1) = -30. Latihan: normalisasi dan cari satu solusi untuk -9x - 15y = 21.</p>
  <h4>Batas Cakupan</h4><p>Konvensi tanda hanya untuk memudahkan eksekusi algoritma; himpunan solusi akhir tetap identik.</p>
  <h4>Keterkaitan</h4><p>Sangat membantu mengurangi kesalahan tanda saat substitusi mundur pada Bab 4. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik kembali tanda variabel bantu u menjadi x = -u pada jawaban akhir.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi persamaan ke bentuk primitif</h3></summary>
  <p><strong>Catatan:</strong> Membagi seluruh persamaan dengan d = FPB(|a|, |b|) agar koefisien baru saling koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi persamaan tak primitif ke bentuk primitif a'x + b'y = c' dengan FPB(a', b') = 1.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi persamaan primitif: FPB(|a'|, |b'|) = 1.</li><li>Teorema ekuivalensi solusi: jika d | c, himpunan solusi ax + by = c persis sama dengan a'x + b'y = c'.</li><li>Keuntungan komputasi: angka lebih kecil dan vektor langkah minimal langsung terbaca sebagai (b', -a').</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan d = FPB(|a|, |b|) &gt; 0 dan d | c, tulis a' = a/d, b' = b/d, c' = c/d. Maka FPB(|a'|, |b'|) = 1 dan ax + by = c &hArr; a'x + b'y = c'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung d = FPB(|a|, |b|); (2) uji apakah c mod d = 0; (3) jika tidak, berhenti dengan S = &empty;; (4) jika ya, bagi a, b, dan c dengan d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 24x + 36y = 60 memiliki d = FPB(24, 36) = 12. Karena 12 | 60, bagi seluruh persamaan dengan 12 menjadi 2x + 3y = 5 (primitif, FPB(2, 3) = 1). Solusi (x, y) = (1, 1) memenuhi kedua persamaan. Latihan: reduksi 42x - 70y = 112 dan 18x + 30y = 40.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal mengapa FPB(a/d, b/d) = 1 diulas ulang ringkas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjamin rumus parametrik pada Bab 5 tidak menghasilkan solusi terlewat. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Membagi a dan b dengan d tetapi lupa membagi ruas kanan c dengan d.</p>
  </details>
  <details>
  <summary><h3>E. Kesimetrian persamaan dan penukaran variabel</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat komutatif penjumlahan dan penskalaan agar bentuk hitungan menjadi paling ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan variabel yang memperkecil langkah algoritma Euclid dan mengenali solusi simetris ketika a = b.</p>
  <h4>Poin bahasan</h4><ul><li>Penukaran (x, y) &harr; (y, x) mengubah ax + by = c menjadi by + ax = c tanpa mengubah pasangan nilai.</li><li>Kasus khusus a = b: x + y = c/a memiliki solusi simetris sederhana.</li><li>Kasus khusus a = -b: x - y = c/a.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika a = b &ne; 0 dan a | c, maka x + y = c' sehingga (x, y) = (t, c' - t). Jika a = -b &ne; 0 dan a | c, maka x - y = c' sehingga (x, y) = (c' + t, t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menerapkan Euclid, selalu tempatkan |koefisien| lebih besar sebagai bilangan yang dibagi pertama agar tidak membuang satu langkah pembagian dengan hasil bagi 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5x + 123y = 19 lebih efisien disusun sebagai 123y + 5x = 19 karena 123 = 24&middot;5 + 3, 5 = 1&middot;3 + 2, 3 = 1&middot;2 + 1. Latihan: selesaikan 7x - 7y = 35 dan 9x + 9y = 81.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simetri sistem persamaan banyak variabel yang ditangani oleh matriks.</p>
  <h4>Keterkaitan</h4><p>Mempercepat praktik manual pada Bab 4 dan latihan dua peubah pada Bab 13. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan a dan b dalam perhitungan Euclid tetapi lupa menukar kembali label x dan y.</p>
  </details>
  <details>
  <summary><h3>F. Substitusi linear dan penyederhanaan koefisien besar</h3></summary>
  <p><strong>Catatan:</strong> Teknik pergeseran variabel x = x1 + k&middot;y untuk mereduksi ukuran koefisien tanpa langsung menjalankan substitusi mundur panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode Euler (reduksi bertahap dengan substitusi variabel bantu) pada persamaan berkoefisien sedang.</p>
  <h4>Poin bahasan</h4><ul><li>Ide reduksi Euler: nyatakan variabel berkoefisien terkecil dalam variabel lain.</li><li>Memisahkan hasil bagi bulat dan sisa pembagian.</li><li>Kapan metode Euler lebih cepat dibanding tabel Euclid diperluas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika 3x + 5y = 11, maka x = (11 - 5y)/3 = 3 - y + (2 - 2y)/3. Misalkan t = (2 - 2y)/3 &isin; Z sehingga 2y + 3t = 2, yang lebih kecil dari persamaan awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) isolasi variabel dengan |koefisien| terkecil; (2) bagi setiap suku ruas kanan oleh koefisien itu untuk memisahkan bagian bulat dan sisa; (3) namai pecahan sisa sebagai variabel bulat baru; (4) ulangi hingga ada variabel berkoefisien 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5x + 13y = 29 &rArr; x = (29 - 13y)/5 = 5 - 2y + (4 - 3y)/5. Set u = (4 - 3y)/5 &rArr; 3y + 5u = 4 &rArr; y = (4 - 5u)/3 = 1 - u + (1 - 2u)/3. Set v = (1 - 2u)/3 &rArr; 2u + 3v = 1 &rArr; v = -1, u = 2 &rArr; y = 1 - 2 - 1 = -2? Cek ulang: 4 - 5(2) = -6, y = -6/3 = -2; x = (29 - 13(-2))/5 = 55/5 = 11. Cek: 5(11) + 13(-2) = 55 - 26 = 29. Latihan: gunakan reduksi Euler pada 7x + 11y = 50.</p>
  <h4>Batas Cakupan</h4><p>Untuk koefisien sangat besar (lebih dari 4 digit), algoritma Euclid diperluas iteratif tetap disarankan.</p>
  <h4>Keterkaitan</h4><p>Memberi alternatif intuitif terhadap algoritma Euclid diperluas di Bab 4. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menulis sisa pembagian negatif secara tidak konsisten sehingga koefisien baru bukannya mengecil malah membesar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Syarat keberadaan solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat kriteria perlu dan cukup ax + by = c memiliki solusi bulat, yakni d | c dengan d = FPB(a, b), lengkap dengan contoh tandingan dan kaitannya dengan pembuktian kontradiksi.</p>
  <details>
  <summary><h3>A. Teorema eksistensi FPB(a, b) membagi c</h3></summary>
  <p><strong>Catatan:</strong> Pernyataan dan pembuktian dua arah (perlu dan cukup) teorema fundamental persamaan Diophantine linear dua variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kedua arah teorema eksistensi secara lengkap menggunakan sifat keterbagian dan identitas Bezout.</p>
  <h4>Poin bahasan</h4><ul><li>Arah perlu (&rArr;): jika ada (x0, y0) bulat maka d | a dan d | b mengakibatkan d | (ax0 + by0) = c.</li><li>Arah cukup (&lArr;): jika d | c, tulis c = d&middot;k; dari identitas Bezout as + bt = d diperoleh a(sk) + b(tk) = c.</li><li>Interpretasi ideal: {ax + by : x, y &isin; Z} = dZ.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema: Untuk a, b, c &isin; Z dengan (a, b) &ne; (0, 0) dan d = FPB(|a|, |b|), persamaan ax + by = c memiliki solusi di Z^2 jika dan hanya jika d | c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti formal terdiri dari 2 bagian wajib: (1) Asumsikan (x0, y0) &isin; Z^2 memenuhi ax0 + by0 = c, lalu gunakan sifat kombinasi linear keterbagian; (2) Asumsikan c = kd untuk suatu k &isin; Z, terapkan Bezout as + bt = d, kalikan k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 15x + 25y = 100 punya d = FPB(15, 25) = 5 dan 5 | 100 (k = 20), pasti ada solusi. Sebaliknya 15x + 25y = 98 tidak ada solusi karena 5 &nmid; 98. Latihan: uji eksistensi 21x - 14y = 35 dan 21x - 14y = 30.</p>
  <h4>Batas Cakupan</h4><p>Bukti keberadaan di sini mengasumsikan identitas Bezout; penurunan Bezout via prinsip urutan baik (well-ordering) dirujuk ringkas.</p>
  <h4>Keterkaitan</h4><p>Merupakan gerbang wajib sebelum mencari solusi khusus pada Bab 4. Sumber: Burton (2011) §2.3 &amp; §2.5; Niven, Zuckerman &amp; Montgomery (1991) §1.2 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira c | FPB(a, b) alih-alih FPB(a, b) | c sebagai syarat keberadaan solusi.</p>
  </details>
  <details>
  <summary><h3>B. Bukti ketiadaan solusi dengan paritas dan modulo</h3></summary>
  <p><strong>Catatan:</strong> Cara cepat menggugurkan persamaan tanpa solusi menggunakan argumen keterbagian atau residu modulo kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan ketidakberadaan solusi secara elegan hanya dalam satu baris bukti kontradiksi.</p>
  <h4>Poin bahasan</h4><ul><li>Argumen genap-ganjil (mod 2) sebagai kasus khusus d = 2.</li><li>Argumen kelipatan 3, 5, atau pembagi persekutuan lain (mod d).</li><li>Pemisahan antara syarat cukup ketiadaan solusi dan uji FPB penuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat m &ge; 2 sehingga m | a dan m | b tetapi m &nmid; c, maka ax + by &equiv; 0 (mod m) sedangkan c &not;&equiv; 0 (mod m), suatu kontradiksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: cek faktor prima kecil (2, 3, 5, 7) yang membagi kedua koefisien a dan b; jika salah satu gagal membagi c, persamaan langsung dinyatakan tanpa solusi bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 14x + 21y = 50 tidak memiliki solusi karena 7 | 14 dan 7 | 21, sehingga 7 | (14x + 21y), padahal 50 = 7&middot;7 + 1 tidak habis dibagi 7. Latihan: berikan bukti modulo singkat bahwa 18x + 24y = 45 tidak memiliki solusi.</p>
  <h4>Batas Cakupan</h4><p>Metode modulo cepat tidak selalu cukup untuk membuktikan ada solusi; untuk eksistensi tetap wajib FPB penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan deteksi dini sebelum mengerjakan komputasi Euclid panjang. Sumber: Burton (2011) §2.3 &amp; §2.5; Niven, Zuckerman &amp; Montgomery (1991) §1.2 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ada solusi hanya karena uji mod 2 lulus, padahal FPB sebenarnya ganjil dan tidak membagi c.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur FPB dengan algoritma Euclid</h3></summary>
  <p><strong>Catatan:</strong> Prosedur standar menghitung d = FPB(|a|, |b|) dengan pembagian berulang dan pembuktian terminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FPB secara akurat dan membuktikan mengapa algoritma Euclid selalu berakhir dalam langkah hingga.</p>
  <h4>Poin bahasan</h4><ul><li>Invarian dasar: FPB(a, b) = FPB(b, a mod b).</li><li>Barisan sisa menurun tegas a &gt; b &gt; r1 &gt; r2 &gt; ... &ge; 0.</li><li>Sisa tak nol terakhir sebagai FPB.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Algoritma pembagian: a = q&middot;b + r dengan 0 &le; r &lt; |b|. Barisan sisa dihentikan saat r_n = 0; maka d = r_{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel langkah (a_i, b_i, q_i, r_i). Pastikan setiap langkah memenuhi 0 &le; r_i &lt; b_i. Karena sisa adalah bilangan bulat tak negatif yang turun tegas, algoritma pasti berhenti (prinsip urutan baik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FPB(252, 105): 252 = 2&middot;105 + 42; 105 = 2&middot;42 + 21; 42 = 2&middot;21 + 0. Jadi d = 21. Latihan: hitung FPB(391, 299) dan FPB(1071, 462).</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas waktu Lame (O(log min(a, b))) hanya disinggung singkat sebagai catatan.</p>
  <h4>Keterkaitan</h4><p>Hasil bagi q_i pada tabel ini langsung dipakai ulang pada Bab 4 untuk substitusi mundur. Sumber: Burton (2011) §2.3 &amp; §2.5; Niven, Zuckerman &amp; Montgomery (1991) §1.2 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hasil bagi terakhir q_n atau 0 sebagai FPB, bukan sisa tak nol terakhir.</p>
  </details>
  <details>
  <summary><h3>D. Kasus koefisien saling koprima</h3></summary>
  <p><strong>Catatan:</strong> Konsekuensi kuat ketika FPB(a, b) = 1: solusi bulat selalu ada untuk setiap konstanta c &isin; Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menjamin eksistensi solusi untuk persamaan berkoefisien koprima dan memanfaatkan sifat dua bilangan berurutan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi koprima: FPB(|a|, |b|) = 1.</li><li>Pasangan selalu koprima: bilangan berurutan (n, n+1), bilangan prima berbeda (p, q), dan suku Fibonacci berurutan.</li><li>Akibat: ax + by = c selalu dapat dipecahkan untuk c berapa pun.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika FPB(a, b) = 1, maka 1 | c berlaku untuk seluruh c &isin; Z, sehingga S &ne; &empty; selalu dijamin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua bilangan prima berbeda atau pasangan n dan n + 1, lewati uji ketiadaan solusi dan langsung masuk ke pencarian solusi khusus (untuk n&middot;x + (n+1)&middot;y = 1, solusi Bezout langsung x = -1, y = 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 17x + 18y = 100 pasti punya solusi karena FPB(17, 18) = 1; dengan Bezout 17(-1) + 18(1) = 1, kalikan 100 diperoleh (-100, 100). Latihan: berikan solusi khusus cepat untuk 99x + 100y = 73.</p>
  <h4>Batas Cakupan</h4><p>Fakta koprima hanya menjamin solusi di Z^2, bukan di Z_{&ge;0}^2 (lihat masalah Frobenius pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjembatani kondisi keberadaan menuju masalah keterwakilan tak negatif pada Bab 8 dan Bab 10. Sumber: Burton (2011) §2.3 &amp; §2.5; Niven, Zuckerman &amp; Montgomery (1991) §1.2 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira FPB(a, b) = 1 otomatis menjamin adanya solusi positif x &gt; 0, y &gt; 0 untuk setiap c &gt; 0.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan kriteria ke n peubah</h3></summary>
  <p><strong>Catatan:</strong> Pratinjau teorema eksistensi untuk a1&middot;x1 + ... + an&middot;xn = c menggunakan FPB bersama dari seluruh koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa eksistensi solusi persamaan linear banyak variabel sebelum menjalankan reduksi bertahap.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi FPB(a1, ..., an) = FPB(FPB(a1, a2), a3, ..., an).</li><li>Kriteria eksistensi: d = FPB(a1, ..., an) membagi c.</li><li>Contoh koprima bersama tanpa koprima berpasangan: (6, 10, 15).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan a1&middot;x1 + ... + an&middot;xn = c memiliki solusi di Z^n jika dan hanya jika FPB(|a1|, ..., |an|) | c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d secara berantai: d2 = FPB(a1, a2), d3 = FPB(d2, a3), ..., dn = FPB(d_{n-1}, an). Bandingkan c mod dn dengan 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6x + 10y + 15z = 1 memiliki solusi karena FPB(6, 10) = 2 dan FPB(2, 15) = 1, lalu 1 | 1; meskipun tidak ada sepasang koefisien pun yang koprima. Solusi: (1, 1, -1) karena 6 + 10 - 15 = 1. Latihan: uji eksistensi 6x + 9y + 15z = 21 dan 6x + 9y + 15z = 20.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi parameter lengkap untuk n &ge; 3 variabel dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memberi transisi mulus ke persamaan tiga peubah dan banyak peubah. Sumber: Burton (2011) §2.3 &amp; §2.5; Niven, Zuckerman &amp; Montgomery (1991) §1.2 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ketiga koefisien harus saling koprima berpasangan agar solusi ada.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Solusi khusus pertama</h2></summary>
<p><strong>Catatan:</strong> Setelah eksistensi terjamin, bab ini menyajikan berbagai jalur terpercaya untuk memperoleh satu pasangan solusi khusus (x0, y0) yang valid, mulai dari substitusi mundur Euclid, tabel iteratif, kongruensi invers, hingga tebakan terkendali untuk koefisien kecil.</p>
  <details>
  <summary><h3>A. Substitusi mundur algoritma Euclid</h3></summary>
  <p><strong>Catatan:</strong> Metode klasik mengekspresikan FPB sebagai kombinasi linear a&middot;s + b&middot;t = d dengan membalik persamaan pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan substitusi mundur langkah demi langkah tanpa kesalahan tanda atau pengelompokan suku.</p>
  <h4>Poin bahasan</h4><ul><li>Menyusun ulang tiap baris r_i = a_i - q_i&middot;b_i.</li><li>Mengganti sisa terbesar terlebih dahulu dengan ekspresi baris sebelumnya.</li><li>Mengumpulkan koefisien dari angka asli a dan b tanpa menghitung perkalian antara.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika d = r_k = a&middot;s + b&middot;t diperoleh, dan c = m&middot;d dengan m = c/d, maka solusi khusus adalah x0 = s&middot;m dan y0 = t&middot;m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah disiplin: beri tanda kurung pada setiap angka yang merupakan sisa sementara agar tidak tercampur dengan angka asli a dan b. Gabungkan suku sejenis hanya terhadap a dan b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 56x + 15y = 2. Euclid: 56 = 3&middot;15 + 11; 15 = 1&middot;11 + 4; 11 = 2&middot;4 + 3; 4 = 1&middot;3 + 1. Substitusi mundur: 1 = 4 - 3 = 4 - (11 - 2&middot;4) = 3&middot;4 - 11 = 3(15 - 11) - 11 = 3&middot;15 - 4&middot;11 = 3&middot;15 - 4(56 - 3&middot;15) = 15&middot;15 - 4&middot;56. Jadi (s, t) = (-4, 15). Kali c = 2 diperoleh (x0, y0) = (-8, 30). Cek: 56(-8) + 15(30) = -448 + 450 = 2. Latihan: cari solusi khusus 35x + 13y = 4.</p>
  <h4>Batas Cakupan</h4><p>Metode ini paling rawan salah tanda bila persamaan lebih dari 5 langkah pembagian; bandingkan dengan tabel iteratif di Subbab 4B.</p>
  <h4>Keterkaitan</h4><p>Mengubah hasil Euclid dari Bab 3 menjadi solusi khusus pertama. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan angka antara saat substitusi mundur sehingga struktur a dan b hilang.</p>
  </details>
  <details>
  <summary><h3>B. Tabel algoritma Euclid diperluas iteratif</h3></summary>
  <p><strong>Catatan:</strong> Metode matriks/tabel maju yang jauh lebih tahan kesalahan untuk angka besar maupun implementasi komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi tabel iteratif (r, s, t) dari baris awal ke baris akhir untuk langsung membaca koefisien Bezout.</p>
  <h4>Poin bahasan</h4><ul><li>Inisialisasi baris 0: (r0, s0, t0) = (a, 1, 0) dan baris 1: (r1, s1, t1) = (b, 0, 1).</li><li>Aturan pembaruan: r_{i+1} = r_{i-1} - q_i&middot;r_i, s_{i+1} = s_{i-1} - q_i&middot;s_i, t_{i+1} = t_{i-1} - q_i&middot;t_i.</li><li>Invarian setiap baris: a&middot;s_i + b&middot;t_i = r_i.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Baris terakhir sebelum r_i = 0 memuat (d, s, t) dengan a&middot;s + b&middot;t = d. Verifikasi invarian bisa dilakukan pada setiap baris tanpa menunggu selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan q_i = floor(r_{i-1} / r_i). Terapkan rumus pengurangan yang persis sama pada ketiga kolom r, s, dan t. Hentikan tepat saat kolom r menjadi 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 56s + 15t = 1. Baris awal: (56, 1, 0), (15, 0, 1). q=3: (11, 1, -3); q=1: (4, -1, 4); q=2: (3, 3, -11); q=1: (1, -4, 15). Verifikasi: 56(-4) + 15(15) = -224 + 225 = 1. Latihan: bangun tabel iteratif untuk 73s + 29t = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biner Euclid (algoritma Stein) yang berfokus pada operasi bit.</p>
  <h4>Keterkaitan</h4><p>Menjadi format rekomendasi pada tabel langkah kerja Bab 11. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis q_i sebagai pembulatan terdekat alih-alih hasil bagi bulat bawah, atau mencampur baris r_{i-1} dan r_i.</p>
  </details>
  <details>
  <summary><h3>C. Mencari solusi khusus dengan kongruensi linear</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ax + by = c menjadi ax &equiv; c (mod b) atau by &equiv; c (mod a) untuk mempercepat pencarian x0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari x0 lewat invers modulo terkecil lalu menghitung y0 = (c - a&middot;x0)/b.</p>
  <h4>Poin bahasan</h4><ul><li>Reduksi persamaan ke modulus dengan nilai absolut terkecil.</li><li>Penyederhanaan koefisien modulo b sebelum mencari invers.</li><li>Substitusi balik untuk mendapatkan pasangan y0 bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan a'x + b'y = c' primitif, pilih modulus m = min(|a'|, |b'|). Jika m = |b'|, selesaikan a'x &equiv; c' (mod |b'|) untuk x0, lalu y0 = (c' - a'x0)/b'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih modulus terkecil agar tabel residu pendek. Reduksi koefisien a' dan c' terhadap modulus m. Jika c' - a'x0 tidak habis dibagi b', pasti terjadi kesalahan hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 17x + 5y = 23. Ambil mod 5: 2x &equiv; 3 &equiv; 8 (mod 5) &rArr; x0 = 4. Substitusi: 5y = 23 - 17(4) = 23 - 68 = -45 &rArr; y0 = -9. Cek: 17(4) + 5(-9) = 68 - 45 = 23. Latihan: gunakan mod terkecil untuk 23x + 7y = 40.</p>
  <h4>Batas Cakupan</h4><p>Teori invers modulo umum dan pembuktiannya dibahas mendalam pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan komputasional awal menuju Bab 17 (Diophantine dan kongruensi). Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa pembagian kongruensi 2x &equiv; 8 (mod 5) hanya sah karena FPB(2, 5) = 1.</p>
  </details>
  <details>
  <summary><h3>D. Penskalaan dari persamaan Bezout ke target c</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan linier antara solusi dasar as + bt = d dengan solusi target a(sk) + b(tk) = c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menskalakan solusi Bezout secara tepat dengan k = c/d termasuk ketika c negatif atau nol.</p>
  <h4>Poin bahasan</h4><ul><li>Faktor pengali k = c / d.</li><li>Sifat: (x0, y0) = (k&middot;s, k&middot;t) selalu valid meskipun besar secara nilai absolut.</li><li>Kasus khusus c = 0: solusi khusus trivial (0, 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika a&middot;s + b&middot;t = d dan c = k&middot;d, maka a(ks) + b(kt) = k(as + bt) = kd = c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah mendapat (s, t), hitung k = c/d (bukan c saja bila d &gt; 1!). Kalikan s dan t dengan k. Bila hasilnya sangat besar, segera geser memakai vektor langkah pada Bab 5 agar mudah diverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6x + 15y = 33. d = FPB(6, 15) = 3, sehingga k = 33/3 = 11. Bezout: 6(-2) + 15(1) = 3. Kalikan k = 11: (x0, y0) = (-22, 11). Cek: 6(-22) + 15(11) = -132 + 165 = 33. Latihan: skalakan 8s + 12t = 4 menjadi solusi 8x + 12y = -28.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk satu target linear; tidak berlaku untuk persamaan kuadrat.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali pentingnya membagi c dengan d sebelum penskalaan. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan (s, t) dengan c alih-alih c/d ketika d &gt; 1, sehingga hasil substitusi menjadi d kali lipat target.</p>
  </details>
  <details>
  <summary><h3>E. Heuristik pemeriksaan cepat untuk koefisien kecil</h3></summary>
  <p><strong>Catatan:</strong> Strategi penemuan x0 dalam hitungan detik ketika min(|a'|, |b'|) &le; 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kelipatan dekat dan memecahkan persamaan kecil secara mental dengan verifikasi wajib.</p>
  <h4>Poin bahasan</h4><ul><li>Menguji nilai 0, &plusmn;1, &plusmn;2 pada variabel berkoefisien besar.</li><li>Membaca kelipatan c mod m secara langsung.</li><li>Disiplin verifikasi akhir: tebakan mental harus selalu diuji substitusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a'x + b'y = c', jika y &isin; {0, &plusmn;1, &plusmn;2} membuat c' - b'y habis dibagi a', maka (x0, y0) langsung ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil koefisien lebih kecil sebagai pembagi. Uji berturut-turut nilai variabel koefisien besar dari 0, 1, -1, 2, -2 sampai selisih habis dibagi pembagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4x + 11y = 31. Uji y = 1: 31 - 11 = 20, habis dibagi 4, sehingga x0 = 5. Cek: 4(5) + 11(1) = 31. Latihan: cari satu solusi cepat untuk 3x + 17y = 40 dan 5x + 19y = 43.</p>
  <h4>Batas Cakupan</h4><p>Hanya efisien untuk koefisien kecil; untuk soal ujian berangka besar tetap wajib memakai tabel Euclid.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pengerjaan soal cerita sederhana pada Bab 10 dan Bab 15. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di tebakan yang hampir benar tanpa melakukan substitusi verifikasi lengkap.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi dan penyederhanaan solusi khusus awal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keabsahan (x0, y0) dan menggesernya menjadi titik dengan |x0| atau |y0| sekecil mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan merapikan solusi khusus agar nyaman digunakan dalam parametrisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Uji dua syarat: bilangan bulat dan kesamaan ruas kiri = ruas kanan.</li><li>Pergeseran sementara dengan kelipatan (b/d, -a/d) untuk memperkecil angka.</li><li>Alasan dua orang bisa memiliki (x0, y0) berbeda namun himpunan solusi identik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika (x0, y0) dan (x1, y1) keduanya solusi, maka (x1 - x0, y1 - y0) merupakan kelipatan bulat dari (b/d, -a/d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih bilangan bulat t sehingga x0 + t(b/d) berada dalam interval [0, |b/d| - 1]. Hasil titik baru ini merupakan wakil kanonis dengan komponen x tak negatif terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 6x + 15y = 33, dari (-22, 11) dan vektor langkah (5, -2), geser t = 5 menghasilkan (-22 + 25, 11 - 10) = (3, 1). Cek: 6(3) + 15(1) = 18 + 15 = 33. Latihan: geser solusi (-100, 100) dari 17x + 18y = 100 menjadi titik dengan 0 &le; x &lt; 18.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran wakil kanonis bukan prasyarat wajib sahnya solusi, namun sangat dianjurkan demi keterbacaan.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung ke perumusan himpunan solusi umum pada Bab 5. Sumber: Burton (2011) §2.4 &amp; §2.5; Rosen (2011) §3.4 &amp; §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi (-22, 11) dan (3, 1) tidak konsisten padahal keduanya berada pada garis solusi yang sama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Solusi umum parametrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara formal bahwa seluruh solusi bulat ax + by = c diperoleh dengan menambahkan kelipatan vektor langkah minimal pada satu solusi khusus (x0, y0).</p>
  <details>
  <summary><h3>A. Pembuktian rumus solusi umum lengkap</h3></summary>
  <p><strong>Catatan:</strong> Derivasi ketat x = x0 + (b/d)t dan y = y0 - (a/d)t menggunakan lema Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa rumus parametrik memuat semua solusi tanpa ada satu pun yang terlewat atau berlebih.</p>
  <h4>Poin bahasan</h4><ul><li>Pengurangan dua persamaan: a(x - x0) + b(y - y0) = 0.</li><li>Pembagian dengan d: a'(x - x0) = -b'(y - y0) dengan FPB(a', b') = 1.</li><li>Penerapan lema Euclid: b' | (x - x0) &rArr; x - x0 = b't, lalu substitusi menghasilkan y - y0 = -a't.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema: Jika (x0, y0) adalah satu solusi khusus ax + by = c (dengan d = FPB(a, b) &gt; 0), maka seluruh solusi di Z^2 adalah {(x0 + (b/d)t, y0 - (a/d)t) : t &isin; Z}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti dua arah: (1) Kecukupan: substitusi x, y ke persamaan asli menghasilkan ax0 + by0 + t(ab/d - ba/d) = c; (2) Keperluan: kurangkan ax + by = c dengan ax0 + by0 = c dan pakai lema Euclid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6x + 15y = 33 (d = 3, a' = 2, b' = 5, titik awal (3, 1)) memiliki solusi umum x = 3 + 5t, y = 1 - 2t untuk t &isin; Z. Untuk t = -1: (-2, 3), t = 0: (3, 1), t = 1: (8, -1). Latihan: buktikan tidak ada solusi dengan x = 4 untuk 6x + 15y = 33.</p>
  <h4>Batas Cakupan</h4><p>Rumus tidak berlaku jika a = b = 0; tangani kasus degenerat terlebih dahulu (Bab 2B).</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema inti yang dipakai dari Bab 6 hingga Bab 18. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus x = x0 + (b/d)t dan y = y0 + (a/d)t (tanda sama), sehingga kedua suku bertambah bersama dan gagal saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi tanda plus-minus pada parameter t</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan antara pasangan tanda (+, -) dan (-, +) saat t menjelajah seluruh Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan bahwa tanda parameter pada x dan y selalu saling meniadakan ketika koefisien a, b positif.</p>
  <h4>Poin bahasan</h4><ul><li>Jika a, b &gt; 0: tanda koefisien t pada x dan y berlawanan.</li><li>Jika a dan b berbeda tanda (misalnya ax - by = c): x dan y bergerak searah saat t berubah.</li><li>Substitusi t' = -t membalik kedua arah tanpa mengubah himpunan solusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada a'x + b'y = c', selalu periksa identitas a'&middot;&Delta;x + b'&middot;&Delta;y = 0. Jika a' = 3 dan b' = -5, maka &Delta;x = -5t dan &Delta;y = -3t (atau &Delta;x = 5t dan &Delta;y = 3t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menghafal tanda tanpa cek: masukkan koefisien t dari x dan y ke persamaan homogen a&middot;dx + b&middot;dy = 0. Hasil wajib tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x - 5y = 1 dengan solusi khusus (2, 1). Cek homogen: 3(5) - 5(3) = 0, jadi x = 2 + 5t, y = 1 + 3t. Cek t = 1: (7, 4), 21 - 20 = 1. Latihan: tuliskan solusi umum 4x - 7y = 5 dengan tanda terverifikasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsistensi tanda satu parameter pada persamaan dua variabel.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan paling umum dalam pengerjaan ujian Diophantine linear (Bab 12). Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda berlawanan secara membabi buta pada persamaan ax - by = c tanpa mengecek persamaan homogen.</p>
  </details>
  <details>
  <summary><h3>C. Kebebasan memilih titik awal (x0, y0)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa berbagai bentuk rumus parametrik dengan titik awal berbeda mendefinisikan himpunan solusi yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ekuivalensi dua jawaban parametrik yang tampak berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Uji ekuivalensi: apakah titik awal rumus kedua dapat dihasilkan oleh rumus pertama?</li><li>Hubungan pergeseran parameter t = u + k.</li><li>Memilih titik awal paling kecil untuk memudahkan pembaca.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus (x0 + b't, y0 - a't) dan (x1 + b'u, y1 - a'u) ekuivalen jika dan hanya jika terdapat k &isin; Z sehingga x1 = x0 + b'k dan y1 = y0 - a'k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek kesetaraan: hitung selisih &Delta;x = x1 - x0 dan &Delta;y = y1 - y0. Pastikan &Delta;x / b' adalah bilangan bulat k dan &Delta;y / (-a') sama dengan k yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 2x + 3y = 12, jawaban A: (6 + 3t, -2t) dan jawaban B: (0 + 3u, 4 - 2u). Selisih (0 - 6)/3 = -2 dan (4 - 0)/(-2) = -2 (k = -2 sama). Jadi keduanya ekuivalen. Latihan: periksa apakah (1 + 5t, 2 - 3t) dan (11 + 5u, -4 - 3u) adalah himpunan solusi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila vektor langkah salah satu rumus bukan vektor minimal (misalnya belum dibagi FPB).</p>
  <h4>Keterkaitan</h4><p>Penting saat membandingkan hasil kerja mahasiswa atau kunci jawaban buku berbeda. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua bentuk parametrik yang memiliki angka awal berbeda pasti salah satu keliru.</p>
  </details>
  <details>
  <summary><h3>D. Peran penting pembagian FPB pada vektor langkah</h3></summary>
  <p><strong>Catatan:</strong> Contoh tandingan konkret mengapa memakai (b, -a) alih-alih (b/d, -a/d) kehilangan solusi sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan akibat melewatkan pembagian FPB d &gt; 1 pada koefisien parameter t.</p>
  <h4>Poin bahasan</h4><ul><li>Vektor (b, -a) = d&middot;(b/d, -a/d) hanya menangkap 1 dari setiap d solusi.</li><li>Kerapatan solusi pada garis: jarak titik berurutan mengecil sebesar faktor d.</li><li>Contoh solusi yang terlewat akibat tidak membagi d.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika d = FPB(a, b) &gt; 1, himpunan {(x0 + bt, y0 - at)} adalah subhimpunan sejati dari himpunan solusi lengkap S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menulis jawaban akhir, selalu cek FPB antara koefisien t pada x dan koefisien t pada y. Wajib bernilai tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4x + 6y = 10 memiliki d = 2, (x0, y0) = (1, 1). Rumus benar: (1 + 3t, 1 - 2t) menghasilkan (-2, 3), (1, 1), (4, -1), (7, -3). Rumus salah (1 + 6t, 1 - 4t) melewatkan (-2, 3) dan (4, -1)! Latihan: temukan dua solusi yang hilang jika seseorang menulis (2 + 12t, 1 - 8t) untuk 8x + 12y = 28.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada persamaan dua variabel; versi determinan/indeks subkisi n-variabel dirujuk pada teori kisi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kehilangan poin kritis pada penghitungan banyak solusi rentang di Bab 9. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Sudah membagi FPB saat mencari eksistensi, tetapi kembali memakai a dan b asli saat menulis koefisien t.</p>
  </details>
  <details>
  <summary><h3>E. Menuliskan himpunan solusi dalam notasi formal</h3></summary>
  <p><strong>Catatan:</strong> Standar editorial penulisan jawaban akhir persamaan Diophantine linear agar tidak ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan jawaban akhir lengkap beserta domain parameter t &isin; Z.</p>
  <h4>Poin bahasan</h4><ul><li>Format himpunan pembentuk: S = {(x0 + b't, y0 - a't) : t &isin; Z}.</li><li>Kewajiban mencantumkan domain t &isin; Z (bukan dibiarkan tersirat).</li><li>Daftar beberapa sampel titik konkret untuk verifikasi cepat pembaca.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penulisan lengkap: "Jadi, seluruh solusi bulat persamaan ax + by = c adalah x = x0 + b't dan y = y0 - a't dengan t &isin; Z."</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu akhiri setiap penyelesaian dengan tiga elemen: rumus x(t), rumus y(t), dan domain t (serta syarat batas jika diminta solusi tak negatif/rentang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 3x + 4y = 10, S = {(2 + 4t, 1 - 3t) : t &isin; Z}. Untuk sampel t = -1, 0, 1 diperoleh (-2, 4), (2, 1), (6, -2). Latihan: rapikan solusi 9x - 12y = 15 dalam notasi himpunan formal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penulisan ruang kolom matriks umum yang dibahas ringkas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyediakan format baku untuk seluruh bab latihan (Bab 13&ndash;15). Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menulis x = 2 + 4t, y = 1 - 3t tanpa menyebut t &isin; Z sehingga secara literal mengizinkan t pecahan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Tafsiran parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaknai parameter t secara geometris, aritmetis, dan fisik dalam pemodelan: pergerakan titik sepanjang garis, urutan solusi monotoonik, hubungan kongruensi, serta titik potong sumbu.</p>
  <details>
  <summary><h3>A. Parameter sebagai indeks langkah kisi</h3></summary>
  <p><strong>Catatan:</strong> Makna geometris t sebagai jumlah lompatan vektor primitif v = (b', -a') dari titik pangkal P0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak Euklides antar solusi berurutan dan mengartikan tanda perubahan t.</p>
  <h4>Poin bahasan</h4><ul><li>Pergerakan t &rarr; t + 1 menggeser titik sebesar vektor v = (b', -a').</li><li>Panjang satu lompatan titik kisi: ||v|| = &radic;(a'^2 + b'^2).</li><li>Arah perubahan x dan y bergantung pada tanda a' dan b'.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak antara P_t dan P_{t+1} adalah konstan, yaitu &radic;((b')^2 + (a')^2), tidak bergantung pada nilai t maupun c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memprediksi sifat baris solusi: jika b' &gt; 0, maka x naik tegas saat t naik; jika a' &gt; 0, maka y turun tegas saat t naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 4y = 24 (a' = 3, b' = 4, P0 = (0, 6)) memiliki vektor v = (4, -3) dengan jarak tetap &radic;(16 + 9) = 5 satuan antar solusi berturutan: (0, 6), (4, 3), (8, 0), (12, -3). Latihan: hitung jarak antartitik solusi berurutan untuk 5x + 12y = 60.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur jarak Euklides standar; metrik Manhattan dibahas sepintas pada contoh kota.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman visual dari Bab 1D dengan kuantifikasi tepat. Sumber: Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira konstanta c memengaruhi jarak antartitik solusi pada garis.</p>
  </details>
  <details>
  <summary><h3>B. Kemonotonan dan pertukaran (trade-off) x terhadap y</h3></summary>
  <p><strong>Catatan:</strong> Analisis bagaimana menaikkan satu peubah memaksa peubah lain naik atau turun dalam perbandingan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan koefisien langkah dalam konteks dunia nyata (tukar barang, beban, atau koin).</p>
  <h4>Poin bahasan</h4><ul><li>Pada a'x + b'y = c' (a', b' &gt; 0): menaikkan x sebanyak b' unit tepat menurunkan y sebanyak a' unit.</li><li>Pertukaran rasio nilai: a'&middot;b' = b'&middot;a'.</li><li>Pada ax - by = c (a, b &gt; 0): x dan y sama-sama naik seiring t.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap kenaikan &Delta;x = b', perubahan yang dipaksakan pada y adalah &Delta;y = -(a'/b')&middot;&Delta;x = -a'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan interpretasi pertukaran untuk mengecek apakah semua solusi valid telah ditemukan: bila ada solusi baru tanpa menukar kelipatan minimal (b', a'), pasti ada kontradiksi FPB.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: harga barang A = Rp3.000 dan barang B = Rp5.000 (total Rp30.000): 3x + 5y = 30. Menukar 3 unit barang B (Rp15.000) tepat setara 5 unit barang A (Rp15.000). Dari (0, 6) geser ke (5, 3) lalu (10, 0). Latihan: tafsirkan pertukaran unit untuk 4x + 7y = 56.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi linear mengasumsikan tidak ada diskon volume atau biaya tetap tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi langsung untuk bab penukaran uang (Bab 10) dan pembelian barang (Bab 15). Sumber: Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pertukaran 1 unit A dengan sejumlah unit B selalu menghasilkan bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>C. Meminimalkan kuantitas |x| + |y| atau |x - y|</h3></summary>
  <p><strong>Catatan:</strong> Mencari nilai parameter t yang membuat solusi paling seimbang atau paling dekat dengan titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih t optimal tanpa mencoba secara acak menggunakan estimasi titik real.</p>
  <h4>Poin bahasan</h4><ul><li>Mencari x &approx; y: selesaikan x0 + b't = y0 - a't secara real lalu bulatkan t ke bilangan bulat terdekat.</li><li>Meminimalkan jarak ke titik asal: proyeksi tegak lurus (0, 0) ke garis a'x + b'y = c'.</li><li>Uji dua bilangan bulat terdekat floor(t*) dan ceil(t*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik x = y terjadi pada t* = (y0 - x0) / (a' + b') (bila a' + b' &ne; 0). Minimum |x - y| di Z pasti dicapai pada t = floor(t*) atau t = ceil(t*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis fungsi objektif f(t) yang ingin diminimalkan; (2) temukan nilai real t* pembuat f minimum atau x(t*) = y(t*); (3) uji kedua bilangan bulat mengapit t* dan bandingkan nilainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5x + 7y = 100 dengan x0 = 20, y0 = 0 &rArr; x = 20 + 7t, y = -5t. Agar x &approx; y: 20 + 7t = -5t &rArr; 12t = -20 &rArr; t* = -1,67. Uji t = -2: (6, 10), |x - y| = 4; uji t = -1: (13, 5), |x - y| = 8. Minimum di (6, 10). Latihan: cari solusi paling seimbang (|x - y| minimum) untuk 3x + 8y = 95.</p>
  <h4>Batas Cakupan</h4><p>Optimasi linear dengan banyak variabel dan kendala ketaksamaan (pemrograman linear bulat umum) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik pembatasan parameter pada Bab 8 dan Bab 9. Sumber: Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Hanya membulatkan t* ke satu arah tanpa memeriksa bilangan bulat terdekat di sisi sebaliknya.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan parameter t dengan kelas residu modulo</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pergeseran t dengan periodisitas solusi x modulo b' dan y modulo a'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kelas sisa x dan y langsung dari persamaan parametrik.</p>
  <h4>Poin bahasan</h4><ul><li>Semua solusi x kongruen satu sama lain modulo b'.</li><li>Semua solusi y kongruen satu sama lain modulo a'.</li><li>Pemetaan satu-satu antara t &isin; Z dan titik kisi solusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dari x = x0 + b't diperoleh x &equiv; x0 (mod |b'|). Dari y = y0 - a't diperoleh y &equiv; y0 (mod |a'|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menemukan apakah suatu nilai target x_target muncul dalam solusi, cukup uji apakah (x_target - x0) habis dibagi b'. Tidak perlu menguji satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 3x + 5y = 26 dengan (x, y) = (2 + 5t, 4 - 3t), apakah ada solusi dengan x = 102? Cek: (102 - 2)/5 = 100/5 = 20 (bulat), maka t = 20 dan y = 4 - 60 = -56. Cek: 3(102) + 5(-56) = 306 - 280 = 26. Latihan: tentukan apakah y = -20 muncul dalam solusi 4x + 7y = 30.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman teorema sisa Tiongkok untuk sistem kongruensi tetap menjadi bagian Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar aljabar untuk Bab 17 (Diophantine dan kongruensi). Sumber: Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menguji x_target modulo b asli bukan b' = b/d, sehingga salah menolak nilai x yang sebenarnya sah.</p>
  </details>
  <details>
  <summary><h3>E. Pergeseran awal dan efek perubahan konstanta c</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana mengubah c menggeser seluruh garis kisi secara sejajar tanpa mengubah vektor langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi solusi ax + by = c + &Delta;c dari solusi ax + by = c apabila d | &Delta;c.</p>
  <h4>Poin bahasan</h4><ul><li>Garis ax + by = c1 dan ax + by = c2 sejajar sehingga berbagi vektor langkah v = (b', -a').</li><li>Jika c2 = c1 + d&middot;k, maka solusi baru diperoleh dengan menambah k&middot;(s, t) pada solusi lama.</li><li>Jika d &nmid; &Delta;c, seluruh garis bergeser di antara titik kisi sehingga tidak punya solusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika (x1, y1) memenuhi ax + by = c1 dan (s, t) memenuhi as + bt = d, maka (x1 + ks, y1 + kt) memenuhi ax + by = c1 + kd.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menghadapi deret target c (misalnya c = 100, 102, 104, ...), hitung (s, t) sekali saja untuk d, lalu perbarui titik awal secara inkremental.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + 3y = 10 punya solusi (5, 0) dan 2( -1) + 3(1) = 1. Untuk c = 11, geser menjadi (4, 1); untuk c = 12, geser menjadi (3, 2); untuk c = 13, geser menjadi (2, 3). Latihan: gunakan (s, t) untuk menyusun satu solusi masing-masing bagi 5x + 8y = 20, 21, 22, 23.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila koefisien a dan b tetap.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemikiran masalah Frobenius (bilangan c yang dapat diwakili) pada Bab 10. Sumber: Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengubah c juga akan mengubah koefisien parameter t.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Penyelesaian dengan tiga peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kerangka dua peubah menuju persamaan linear tiga peubah ax + by + cz = e dengan metode eliminasi bertahap dua parameter bebas, termasuk contoh koefisien koprima bersama namun tidak koprima berpasangan.</p>
  <details>
  <summary><h3>A. Kriteria eksistensi tiga peubah</h3></summary>
  <p><strong>Catatan:</strong> Uji perlu dan cukup FPB(a, b, c) membagi e sebelum melakukan reduksi bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ada tidaknya solusi bulat pada ax + by + cz = e dan membedakan koprima bersama dari koprima berpasangan.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat asosiatif: FPB(a, b, c) = FPB(FPB(a, b), c).</li><li>Bukti dua arah eksistensi dengan perantaraan variabel bantu u.</li><li>Contoh klasik (6, 10, 15) yang koprima bersama tetapi tidak koprima berpasangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan ax + by + cz = e memiliki solusi di Z^3 jika dan hanya jika d = FPB(|a|, |b|, |c|) | e.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung g = FPB(|a|, |b|); (2) hitung d = FPB(g, |c|); (3) periksa apakah d | e. Jika ya, bagi seluruh persamaan dengan d agar primitif bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6x + 10y + 15z = 7 punya g = FPB(6, 10) = 2 dan d = FPB(2, 15) = 1. Karena 1 | 7, solusi bulat pasti ada. Sebaliknya 6x + 10y + 14z = 7 tidak punya solusi karena d = 2 dan 2 &nmid; 7. Latihan: uji eksistensi 12x + 18y + 30z = 42 dan 12x + 18y + 30z = 40.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem matriks berukuran besar (bentuk normal Smith) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas teorema Bab 3E menjadi prosedur penuh pada Subbab 7B&ndash;7D. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pemeriksaan hanya karena FPB(a, b) = 2 tidak membagi e, padahal FPB(a, b, c) = 1.</p>
  </details>
  <details>
  <summary><h3>B. Metode substitusi variabel bantu g&middot;u = ax + by</h3></summary>
  <p><strong>Catatan:</strong> Reduksi sistematis persamaan tiga peubah menjadi dua persamaan dua peubah berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan ax + by + cz = e menjadi sistem dua tahap dan menggabungkan parameternya dengan benar.</p>
  <h4>Poin bahasan</h4><ul><li>Tahap 1: tulis g&middot;u + c&middot;z = e dengan g = FPB(a, b).</li><li>Tahap 2: selesaikan g&middot;u + c&middot;z = e dalam parameter pertama s.</li><li>Tahap 3: selesaikan (a/g)x + (b/g)y = u(s) dalam parameter kedua t.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Substitusi utama: misal g = FPB(a, b) dan ax + by = g&middot;u. Karena g = FPB(a, b), setiap u &isin; Z menghasilkan tepat satu kelas parametrik (x, y) dalam t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pasangan dua koefisien dengan FPB terkecil (ideal g = 1) sebagai tahap awal agar substitusi lebih ringkas. Setelah mendapat u = u0 + c's dan z = z0 - g's, cari (x_p, y_p) untuk (a/g)x + (b/g)y = 1, kalikan u(s), lalu tambah (b/g)t dan -(a/g)t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6x + 10y + 15z = 1. Ambil g = FPB(6, 10) = 2, set 2u + 15z = 1 &rArr; u = 8 + 15s, z = -1 - 2s. Lalu 3x + 5y = u = 8 + 15s. Solusi 3x + 5y = 1 adalah (2, -1). Maka x = 2(8 + 15s) + 5t = 16 + 30s + 5t, y = -1(8 + 15s) - 3t = -8 - 15s - 3t. Cek: 6(16+30s+5t) + 10(-8-15s-3t) + 15(-1-2s) = (96-80-15) + (180-150-30)s + (30-30)t = 1. Latihan: selesaikan 4x + 6y + 9z = 5.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan dua tahap eliminasi dasar; pemilihan urutan variabel optimal diulas pada Subbab 7C.</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma utama penyelesaian soal banyak peubah pada Bab 14. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan huruf parameter yang sama t untuk kedua tahap sehingga kehilangan satu derajat kebebasan.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan pasangan koefisien optimal untuk reduksi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi jika kita memasangkan (a, b), (a, c), atau (b, c) terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih urutan reduksi yang menghasilkan angka antara paling kecil dan rumus akhir paling sederhana.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi 1: pilih pasangan dengan FPB = 1 langsung di tahap awal.</li><li>Strategi 2: isolasi variabel berkoefisien 1 atau -1 jika tersedia.</li><li>Menghindari pasangan yang menimbulkan perkalian angka besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika salah satu koefisien bernilai &plusmn;1 (misal a = 1), maka x = e - by - cz dengan y = s, z = t adalah solusi umum langsung tanpa Euclid sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai ketiga koefisien: (1) adakah yang &plusmn;1? Jika ya, isolasi langsung; (2) jika tidak, pilih pasangan dua koefisien yang memiliki FPB terbesar atau membuat sisa g&middot;u + cz = e memiliki koefisien paling kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x + 17y + 29z = 100 langsung selesai: x = 100 - 17s - 29t, y = s, z = t untuk s, t &isin; Z. Pada 12x + 15y + 20z = 7, pasangan (12, 15) memberi g = 3 &rArr; 3u + 20z = 7 (angka sangat kecil). Latihan: pilih urutan terbaik dan selesaikan 2x - 7y + 11z = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak semua bentuk tiga variabel punya koefisien 1; namun strategi ini sering menghemat separuh waktu hitung.</p>
  <h4>Keterkaitan</h4><p>Menjadi heuristik cepat sebelum masuk ke soal cerita tiga jenis barang. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Tetap menjalankan Euclid dua tingkat ketika sudah ada variabel berkoefisien 1.</p>
  </details>
  <details>
  <summary><h3>D. Tafsiran geometris bidang kisi tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memaknai solusi dua parameter (s, t) sebagai titik kisi pada bidang datar di ruang R^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membayangkan mengapa persamaan tiga variabel membutuhkan tepat dua parameter bebas.</p>
  <h4>Poin bahasan</h4><ul><li>Satu persamaan linear di R^3 mendefinisikan sebuah bidang.</li><li>Dua vektor arah bebas v1, v2 merentang kisi dua dimensi pada bidang tersebut.</li><li>Verifikasi bahwa titik pangkal + s&middot;v1 + t&middot;v2 memenuhi persamaan homogen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk vektor: (x, y, z) = P0 + s&middot;v1 + t&middot;v2 dengan v1, v2 &isin; Z^3 bebas linear dan keduanya tegak lurus vektor normal n = (a, b, c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi hasil akhir tiga peubah tanpa ragu, uji tiga titik terpisah: (1) s = 0, t = 0; (2) s = 1, t = 0; (3) s = 0, t = 1. Jika ketiganya memenuhi persamaan asli, maka seluruh bidang (s, t) pasti memenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari solusi 6x + 10y + 15z = 1 di Subbab 7B, P0 = (16, -8, -1), v1 = (30, -15, -2), v2 = (5, -3, 0). Cek dot product: n&middot;v1 = 180 - 150 - 30 = 0; n&middot;v2 = 30 - 30 + 0 = 0. Latihan: uji tiga titik basis untuk solusi 4x + 6y + 9z = 5.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formal basis kisi minimal (determinan subkisi) berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memberi uji verifikasi cepat tiga-titik yang jauh lebih aman dibanding aljabar ulang panjang. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap v1 dan v2 yang saling kelipatan cukup untuk menangkap semua solusi bulat pada bidang.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan ke n peubah (empat atau lebih)</h3></summary>
  <p><strong>Catatan:</strong> Skema induktif reduksi bertahap dari n peubah menjadi n - 1 peubah dengan n - 1 parameter bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rantai variabel bantu untuk persamaan linear empat peubah dan mengecek kelengkapan parameter.</p>
  <h4>Poin bahasan</h4><ul><li>Teorema umum: persamaan primitif dalam n peubah memiliki n - 1 parameter bulat bebas.</li><li>Rantai substitusi u1, u2, ..., u_{n-2}.</li><li>Pratinjau bentuk normal Smith untuk sistem banyak persamaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a1&middot;x1 + ... + an&middot;xn = e, didefinisikan g_k = FPB(a1, ..., a_k) dan rantai persamaan g_{k-1}&middot;u_{k-1} + a_k&middot;x_k = g_k&middot;u_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan notasi berindeks rapi (t1, t2, ..., t_{n-1}) untuk n - 1 parameter bebas. Selesaikan dari persamaan teratas (dua variabel) turun hingga x1 dan x2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + 3y + 5z + 7w = 1. Karena koefisien x adalah 2 dan y adalah 3 (FPB = 1), langsung isolasi: 2x + 3y = 1 - 5s - 7t. Gunakan 2(-1) + 3(1) = 1: x = -(1 - 5s - 7t) + 3r = -1 + 3r + 5s + 7t, y = (1 - 5s - 7t) - 2r = 1 - 2r - 5s - 7t, z = s, w = t. Cek: 2x + 3y + 5z + 7w = 1. Latihan: parametrisasi 3x + 5y + 8z + 11w = 4.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem m persamaan linear dengan n variabel (m &ge; 2), buku ini hanya memberi pengantar pada Subbab 7F.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan menghadapi Bab 14 (latihan banyak peubah). Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menulis parameter kurang dari n - 1 untuk satu persamaan linear primitif ber-n variabel.</p>
  </details>
  <details>
  <summary><h3>F. Sistem dua persamaan linear tiga peubah</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan dua persamaan linear Diophantine menjadi satu persamaan dua peubah dengan eliminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem 2 persamaan 3 peubah yang membentuk garis titik kisi di ruang R^3.</p>
  <h4>Poin bahasan</h4><ul><li>Eliminasi satu variabel (misal x) sehingga tersisa satu persamaan Diophantine dalam (y, z).</li><li>Substitusi balik solusi parametrik (y(t), z(t)) ke persamaan pertama untuk memperoleh x(t).</li><li>Uji syarat bulat untuk x(t) (bisa mempersempit nilai parameter t!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sistem {a1x + b1y + c1z = e1; a2x + b2y + c2z = e2} dapat memiliki nol solusi atau himpunan solusi satu parameter {(x(t), y(t), z(t)) : t &isin; Z} bila persamaan tidak sejajar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) eliminasi x dengan KPK koefisiennya; (2) selesaikan persamaan Diophantine (y, z) dalam parameter t; (3) substitusi y(t), z(t) ke persamaan awal lalu uji apakah pembagian oleh a1 menghasilkan bilangan bulat (bila tidak, ubah menjadi persamaan Diophantine baru antara t dan k).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x + y + z = 100 dan 5x + 3y + z/3 = 100 (teka-teki klasik seratus unggas, kalikan kedua: 15x + 9y + z = 300). Kurangkan: 14x + 8y = 200 &rArr; 7x + 4y = 100. Solusi: x = 4t, y = 25 - 7t. Substitusi ke pertama: z = 100 - 4t - (25 - 7t) = 75 + 3t. Dengan x, y, z &ge; 0: t &isin; {0, 1, 2, 3}. Contoh t = 1: (4, 18, 78), cek 4+18+78=100 dan 20+54+26=100. Latihan: selesaikan x + y + z = 20 dan 2x + 5y + 10z = 60 untuk x, y, z &ge; 0.</p>
  <h4>Batas Cakupan</h4><p>Sistem linear besar m x n dengan eliminasi matriks Hermite/Smith berada di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju soal cerita campuran tiga jenis barang pada Bab 14 dan Bab 15. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap nilai t dari persamaan hasil eliminasi otomatis membuat variabel x yang dieliminasi bernilai bulat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Penyelesaian tak negatif</h2></summary>
<p><strong>Catatan:</strong> Banyak masalah nyata hanya menerima solusi bulat tak negatif (x &ge; 0, y &ge; 0) atau bulat positif (x &gt; 0, y &gt; 0). Bab ini memformulasikan sistem pertidaksamaan parameter t serta rumus batas lantai dan langit-langit.</p>
  <details>
  <summary><h3>A. Menerjemahkan syarat x &ge; 0 dan y &ge; 0 ke parameter t</h3></summary>
  <p><strong>Catatan:</strong> Mengubah dua pertidaksamaan pada variabel asli menjadi satu interval tertutup untuk parameter t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan batas bawah dan batas atas bilangan bulat untuk t secara presisi.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi x = x0 + b't &ge; 0 dan y = y0 - a't &ge; 0.</li><li>Perubahan arah tanda pertidaksamaan saat membagi dengan bilangan negatif.</li><li>Penggunaan fungsi lantai floor(.) dan langit-langit ceil(.).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a' &gt; 0, b' &gt; 0: x0 + b't &ge; 0 &hArr; t &ge; ceil(-x0 / b'); y0 - a't &ge; 0 &hArr; t &le; floor(y0 / a'). Maka t &isin; [ceil(-x0/b'), floor(y0/a')] &cap; Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis kedua pertidaksamaan terpisah; (2) isolasi t pada masing-masing pertidaksamaan dalam bentuk pecahan eksak (jangan dibulatkan dulu!); (3) bulatkan batas bawah ke ATAS (ceil) dan batas atas ke BAWAH (floor); (4) daftarkan seluruh t bulat di dalam interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 50. Solusi umum (x, y) = (5t, 10 - 3t). Syarat x &ge; 0 &rArr; t &ge; 0; syarat y &ge; 0 &rArr; t &le; 10/3 = 3,33 &rArr; t &le; 3. Jadi t &isin; {0, 1, 2, 3}, menghasilkan (0, 10), (5, 7), (10, 4), (15, 1). Latihan: tentukan semua solusi tak negatif 4x + 7y = 60.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua variabel dengan koefisien positif; kasus koefisien berbeda tanda dibahas pada Subbab 8D.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi Bab 9 (membatasi rentang) dan Bab 16 (menghitung banyak solusi). Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan batas bawah ke bawah atau batas atas ke atas sehingga menyertakan solusi bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Solusi bulat positif tegas (x &gt; 0 dan y &gt; 0)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan kritis antara kendala tak negatif (&ge; 0) dan positif tegas (&ge; 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan pertidaksamaan untuk soal yang melarang jumlah nol.</p>
  <h4>Poin bahasan</h4><ul><li>x &gt; 0 pada Z ekuivalen dengan x &ge; 1.</li><li>Pengurangan titik potong sumbu (0, c/b) atau (c/a, 0) bila ada.</li><li>Kasus ketika solusi tak negatif ada namun solusi positif tegas kosong.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat x &ge; 1, y &ge; 1 untuk a', b' &gt; 0: ceil((1 - x0)/b') &le; t &le; floor((y0 - 1)/a').</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti angka 0 di ruas kanan dengan 1 sebelum membagi. Cara alternatif: cari solusi tak negatif lalu buang pasangan yang mengandung angka 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 50 di Subbab 8A punya 4 solusi tak negatif, tetapi jika wajib x &ge; 1, y &ge; 1 maka (0, 10) dibuang sehingga tersisa 3 solusi: (5, 7), (10, 4), (15, 1). Untuk 3x + 5y = 6, hanya (2, 0) yang tak negatif, sehingga solusi positif tegas = &empty;. Latihan: cari seluruh solusi positif tegas 5x + 8y = 77.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan redaksi soal cerita: 'minimal satu masing-masing' berarti &ge; 1, bukan &ge; 0.</p>
  <h4>Keterkaitan</h4><p>Menghindari jebakan off-by-one yang paling sering muncul pada soal cerita Bab 10 dan Bab 15. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menulis x &gt; 0 lalu langsung menyamakan ceil(-x0/b') tanpa mengecek apakah x = 0 ikut masuk.</p>
  </details>
  <details>
  <summary><h3>C. Kapan tidak ada solusi tak negatif sama sekali</h3></summary>
  <p><strong>Catatan:</strong> Kondisi interval kosong (t_min &gt; t_max) meskipun persamaan memiliki solusi bulat di Z^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi secara tepat bila himpunan solusi tak negatif kosong karena c terlalu kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai c &lt; a + b selalu gagal memiliki solusi positif tegas (a, b &gt; 0).</li><li>Contoh c &gt; 0 yang tetap gagal memiliki solusi tak negatif: 3x + 5y = 7.</li><li>Transisi alami menuju bilangan Frobenius ab - a - b.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Interval [L, U] &cap; Z kosong jika dan hanya jika L &gt; U, yakni ceil(-x0/b') &gt; floor(y0/a').</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan panik saat memperoleh t &ge; 1 dan t &le; 0 secara bersamaan; itu bukan salah hitung, melainkan bukti sah bahwa S &cap; Z_{&ge;0}^2 = &empty;.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 7 (FPB = 1). Solusi umum: x = 4 + 5t, y = -1 - 3t. Syarat x &ge; 0 &rArr; t &ge; -0,8 &rArr; t &ge; 0. Syarat y &ge; 0 &rArr; t &le; -1/3 &rArr; t &le; -1. Karena 0 &gt; -1, tidak ada solusi tak negatif! Latihan: buktikan 4x + 7y = 10 tidak memiliki solusi tak negatif.</p>
  <h4>Batas Cakupan</h4><p>Formula batas eksak bilangan tak terwakili terbesar dibahas khusus pada Bab 10C (teorema Frobenius).</p>
  <h4>Keterkaitan</h4><p>Menjembatani aljabar pertidaksamaan menuju teori masalah koin Frobenius. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap FPB(a, b) | c menjamin adanya solusi tak negatif ketika c positif.</p>
  </details>
  <details>
  <summary><h3>D. Kasus koefisien berlawanan tanda (tak hingga solusi)</h3></summary>
  <p><strong>Catatan:</strong> Analisis ax - by = c dengan a, b &gt; 0 di kuadran pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan persamaan dengan banyak solusi hingga dari persamaan yang memiliki tak hingga solusi tak negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Pada a'x - b'y = c', kedua variabel x dan y sama-sama naik saat t naik.</li><li>Batas t hanya memiliki batas bawah (t &ge; t_min), tanpa batas atas.</li><li>Solusi minimal tak negatif (x_min, y_min) dicapai tepat pada t = t_min.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a'x - b'y = c' (a', b' &gt; 0): x = x0 + b't &ge; 0 dan y = y0 + a't &ge; 0 &hArr; t &ge; max(ceil(-x0/b'), ceil(-y0/a')).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai maksimum dari kedua batas bawah parameter t. Himpunan solusi kuadran pertama selalu tak hingga banyaknya selama FPB(a, b) | c.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5x - 3y = 4. Solusi khusus (2, 2), umum (x, y) = (2 + 3t, 2 + 5t). Syarat x &ge; 0 &rArr; t &ge; 0; y &ge; 0 &rArr; t &ge; 0. Jadi t &ge; 0: (2, 2), (5, 7), (8, 12), ... tak hingga banyaknya. Latihan: tuliskan syarat t dan 3 solusi terkecil untuk 7x - 4y = 5.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas tanpa batas atas tambahan; bila soal memberi batas atas (misal x &le; 100), gabungkan dengan metode Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah kesimpulan saat memodelkan soal selisih (misal untung-rugi atau timbangan dua lengan). Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan jumlah solusi tak negatif selalu terbatas pada semua persamaan linear.</p>
  </details>
  <details>
  <summary><h3>E. Reduksi kendala tak negatif pada tiga peubah</h3></summary>
  <p><strong>Catatan:</strong> Cara menyusun irisan rentang s dan t ketika ax + by + cz = e memiliki syarat x, y, z &ge; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan batas luar pada variabel berkoefisien terbesar untuk mencacah seluruh solusi tak negatif secara tuntas.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi iterasi terluar: pilih variabel dengan koefisien terbesar (misal z) sehingga 0 &le; z &le; floor(e/c).</li><li>Untuk setiap nilai z bulat sah, selesaikan persamaan dua peubah sisa ax + by = e - cz.</li><li>Jumlahkan banyaknya solusi tak negatif dari tiap irisan z.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas luar: 0 &le; z &le; floor(e / c) dengan a, b, c &gt; 0. Setiap submasalah dua peubah memiliki target c_z = e - cz &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) urutkan koefisien dan pilih variabel berkoefisien terbesar sebagai pengindeks luar; (2) iterasi nilai variabel tersebut dari 0 sampai floor(e/c); (3) periksa eksistensi FPB(a, b) | (e - cz); (4) hitung solusi tak negatif sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + 3y + 7z = 16, x, y, z &ge; 0. Batas z &isin; {0, 1, 2}. z = 0: 2x + 3y = 16 &rArr; (8,0), (5,2), (2,4) [3 solusi]; z = 1: 2x + 3y = 9 &rArr; (3,1), (0,3) [2 solusi]; z = 2: 2x + 3y = 2 &rArr; (1,0) [1 solusi]. Total 6 solusi. Latihan: cacah semua solusi tak negatif 2x + 5y + 9z = 22.</p>
  <h4>Batas Cakupan</h4><p>Hanya efisien untuk e kecil hingga sedang; metode fungsi pembangkit hanya disebut sebagai pengayaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi dua parameter Bab 7 dengan kendala domain praktis Bab 14. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa z = 0 atau berhenti pada z &lt; floor(e/c) saat e habis dibagi c.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Membatasi solusi pada rentang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi syarat tak negatif menjadi interval sembarang L_x &le; x &le; U_x dan L_y &le; y &le; U_y, termasuk kendala relasi seperti x &le; y atau jumlah x + y &le; M.</p>
  <details>
  <summary><h3>A. Irisan interval dari batas x dan batas y</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hingga empat pertidaksamaan batas menjadi satu rentang parameter t tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung irisan [t1, t2] &cap; [t3, t4] secara akurat untuk rentang tertutup maupun setengah terbuka.</p>
  <h4>Poin bahasan</h4><ul><li>Konversi L_x &le; x0 + b't &le; U_x ke rentang t.</li><li>Konversi L_y &le; y0 - a't &le; U_y (membalik arah pertidaksamaan karena -a' &lt; 0).</li><li>Rumus irisan: t_min = max(batas bawah), t_max = min(batas atas).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang t sah adalah [max(t1, t3), min(t2, t4)] &cap; Z. Jika t_min &gt; t_max, himpunan solusi dalam rentang tersebut kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tiap pertidaksamaan pada baris terpisah dalam bentuk pecahan eksak, bulatkan semua batas bawah dengan ceil dan batas atas dengan floor, lalu ambil max dari batas bawah dan min dari batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 4y = 100 dengan 5 &le; x &le; 25 dan 10 &le; y &le; 22. Solusi umum (4t, 25 - 3t). Dari x: 5/4 &le; t &le; 25/4 &rArr; 2 &le; t &le; 6. Dari y: 10 &le; 25 - 3t &le; 22 &rArr; 1 &le; t &le; 5. Irisan: max(2, 1) = 2 dan min(6, 5) = 5 &rArr; t &isin; {2, 3, 4, 5}, yakni (8,19), (12,16), (16,13), (20,10). Latihan: cari solusi 2x + 5y = 80 untuk 10 &le; x &le; 30 dan 5 &le; y &le; 15.</p>
  <h4>Batas Cakupan</h4><p>Bila batas menggunakan tanda &lt; atau &gt; tegas, ubah terlebih dahulu ke &le; atau &ge; dalam Z (x &lt; U &hArr; x &le; U - 1).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan rumus pencacahan banyak solusi pada Bab 16. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda pertidaksamaan saat membagi dengan koefisien negatif -a'.</p>
  </details>
  <details>
  <summary><h3>B. Kendala ketaksamaan perbandingan (x &lt; y atau x &le; k&middot;y)</h3></summary>
  <p><strong>Catatan:</strong> Menangani syarat proporsi atau urutan antar dua variabel dengan substitusi parametrik langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan syarat x &le; y atau y &ge; 2x ke dalam perhitungan batas parameter t.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi x(t) dan y(t) ke ketaksamaan perbandingan.</li><li>Menyederhanakan ketaksamaan linear satu variabel dalam t.</li><li>Menggabungkan dengan batas non-negatif sebelumnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Contoh: x &le; y &hArr; x0 + b't &le; y0 - a't &hArr; (a' + b')t &le; y0 - x0 &hArr; t &le; floor((y0 - x0)/(a' + b')) untuk a' + b' &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan ketaksamaan perbandingan sebagai satu kendala tambahan atas t, kemudian iriskan bersama batas x dan y yang sudah ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 3x + 5y = 50 ((5t, 10 - 3t)), syarat x &ge; 0, y &ge; 0, dan x &le; y: 5t &le; 10 - 3t &rArr; 8t &le; 10 &rArr; t &le; 1. Irisan dengan {0, 1, 2, 3} memberi t &isin; {0, 1}, yaitu (0, 10) dan (5, 7). Latihan: tambahkan syarat x &ge; 2y pada solusi tak negatif 4x + 7y = 60.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kendala perbandingan linear; kendala kuadrat seperti x^2 + y^2 &le; R^2 dibahas terpisah sebagai latihan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna pada soal cerita komposisi dan rasio produksi (Bab 15). Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan x &le; y dengan menebak lalu lupa mengecek apakah ada nilai t ekstrem lain.</p>
  </details>
  <details>
  <summary><h3>C. Kendala jumlah total (x + y = N atau x + y &le; M)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kasus batas kapasitas (x + y &le; M) dari sistem dua persamaan (x + y = N).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring solusi berdasarkan kapasitas wadah, gudang, atau kuota unit maksimum.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk a' &ne; b': x(t) + y(t) = (x0 + y0) + (b' - a')t adalah fungsi linear non-konstan dari t.</li><li>Kendala kapasitas x + y &le; M membatasi t dari satu sisi saja.</li><li>Jika x + y = N tepat, persamaan menjadi sistem dua persamaan ber-solusi tunggal atau kosong.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat x + y &le; M &hArr; (b' - a')t &le; M - (x0 + y0). Jika b' &gt; a' maka t dibatasi dari atas; jika b' &lt; a' maka t dibatasi dari bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda (b' - a') dengan teliti sebelum membagi agar arah pertidaksamaan tidak terbalik. Jika b' = a', jumlah x + y selalu konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 50 ((5t, 10 - 3t)), b' - a' = 5 - 3 = 2. Jumlah unit x + y = 10 + 2t. Jika kapasitas maksimum 14 unit (x + y &le; 14), maka 10 + 2t &le; 14 &rArr; t &le; 2, sehingga hanya (0, 10), (5, 7), (10, 4) yang muat. Latihan: cari kapasitas maksimum M sehingga semua solusi tak negatif 4x + 7y = 60 memenuhi x + y &le; M.</p>
  <h4>Batas Cakupan</h4><p>Menjadi landasan kasus pembagian beban angkut dua kendaraan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Membuktikan bahwa b' - a' = 0 membuat jumlah unit tidak bisa dioptimalkan lagi. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menambah x selalu menaikkan atau menurunkan x + y tanpa mengecek tanda b' - a'.</p>
  </details>
  <details>
  <summary><h3>D. Solusi dengan nilai x dan y sama-sama genap atau ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menyaring parameter t dengan syarat paritas atau keterbagian tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan persamaan Diophantine linear dengan kendala paritas atau kelipatan tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Cek paritas x(t) = x0 + b't dan y(t) = y0 - a't.</li><li>Mengganti parameter t = 2k atau t = 2k + 1 bila hanya setengah nilai t yang memenuhi paritas.</li><li>Kasus tidak mungkin ketika x0 genap dan b' genap sementara syarat meminta x ganjil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika syarat meminta x &equiv; 0 (mod m), selesaikan kongruensi x0 + b't &equiv; 0 (mod m) lalu substitusi kembali t baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mencoret t satu per satu pada rentang lebar; selesaikan syarat paritas sebagai kongruensi atas t lalu sesuaikan langkah parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 50 ((5t, 10 - 3t)), cari solusi tak negatif dengan x dan y sama-sama genap. x = 5t genap &hArr; t genap; y = 10 - 3t genap &hArr; t genap. Dari t &isin; {0, 1, 2, 3}, yang genap adalah t = 0: (0, 10) dan t = 2: (10, 4). Latihan: cari solusi tak negatif 2x + 3y = 30 dengan y kelipatan 4.</p>
  <h4>Batas Cakupan</h4><p>Kasus kendala modulo majemuk diteruskan ke Buku 07 (Teorema Sisa Tiongkok).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 17 yang mengaitkan Diophantine dan kongruensi. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengubah syarat paritas tetap mempertahankan semua nilai t bulat.</p>
  </details>
  <details>
  <summary><h3>E. Menangani batas negatif atau simetris (|x| &le; K, |y| &le; K)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan nilai absolut ke dalam dua batas linier -K &le; x &le; K dan -K &le; y &le; K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak solusi di dalam persegi simetris [-K, K]^2.</p>
  <h4>Poin bahasan</h4><ul><li>Membuka |x| &le; K menjadi -K &le; x &le; K.</li><li>Irisan rentang parameter dalam kotak persegi simetris.</li><li>Visualisasi ruas garis yang terpotong persegi [-K, K]^2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat |x| &le; K, |y| &le; K memberi rentang t: [ceil((-K - x0)/b'), floor((K - x0)/b')] &cap; [ceil((y0 - K)/a'), floor((y0 + K)/a')].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah setiap tanda nilai absolut menjadi ketaksamaan ganda, lalu terapkan persis prosedur irisan Subbab 9A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x - 2y = 1 dengan |x| &le; 5 dan |y| &le; 5. Solusi umum (1 + 2t, 1 + 3t). Dari |x| &le; 5: -3 &le; t &le; 2. Dari |y| &le; 5: -6 &le; 3t &le; 4 &rArr; -2 &le; t &le; 1. Irisan: t &isin; {-2, -1, 0, 1}, yakni (-3,-5), (-1,-2), (1,1), (3,4). Latihan: cari semua solusi 4x + 5y = 2 dengan |x| &le; 10 dan |y| &le; 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pertidaksamaan lingkaran x^2 + y^2 &le; K^2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh varian batas kotak pada kisi dua dimensi. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa |y| &le; K mencakup nilai negatif sehingga salah membuang t = -2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Penerapan pada penukaran uang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan persamaan Diophantine linear tak negatif pada masalah koin, pecahan mata uang, perangko, dan teorema Frobenius untuk dua denominasi koprima (masalah Chicken McNugget).</p>
  <details>
  <summary><h3>A. Model penukaran uang dengan dua denominasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan dari nilai nominal koin/uang kertas dan syarat jumlah lembar tak negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan masalah penukaran uang, termasuk menyederhanakan satuan (ribuan/ratusan) agar koefisien kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Skala satuan: membagi semua nominal dengan faktor persekutuan seperti 1.000 atau 500.</li><li>SyaratDomain: x, y &isin; Z_{&ge;0}.</li><li>Membaca daftar kombinasi sah dan menentukan kombinasi jumlah lembar paling sedikit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan nilai: v1&middot;x + v2&middot;y = V dengan v1, v2 &gt; 0. Minimalkan total lembar x + y dengan menggeser t ke arah variabel berkoefisien lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bagi seluruh nominal dan target V dengan satuan bersama (misal Rp5.000 atau Rp1.000); (2) pastikan FPB baru membagi target; (3) cari solusi tak negatif; (4) untuk jumlah lembar minimum, maksimalkan lembar bernominal besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menukar Rp50.000 dengan lembar Rp2.000 dan Rp5.000. Bagi Rp1.000: 2x + 5y = 50. Solusi (5t, 10 - 2t) dengan 0 &le; t &le; 5 (6 cara). Jumlah lembar minimum di t = 0: 0 lembar Rp2.000 dan 10 lembar Rp5.000 (total 10 lembar). Latihan: hitung semua cara menukar Rp100.000 dengan pecahan Rp5.000 dan Rp20.000 (atau pecahan Rp3.000 dan Rp7.000 untuk kasus koprima).</p>
  <h4>Batas Cakupan</h4><p>Model tidak memperhitungkan stok kasir terbatas kecuali ditambahkan kendala Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus konkret pertama dari teori Bab 8. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa koin pecahan terbesar belum tentu memberi solusi sah jika sisa tidak habis dibagi pecahan terkecil.</p>
  </details>
  <details>
  <summary><h3>B. Perangko dan kupon bernilai tetap</h3></summary>
  <p><strong>Catatan:</strong> Masalah klasik prangko a-sen dan b-sen (atau voucher) untuk mencapai tarif pengiriman tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tarif mana yang dapat dibayar tepat dan menyusun kombinasi paling sedikit perangko.</p>
  <h4>Poin bahasan</h4><ul><li>Model linear dua nilai perangko a, b dengan a, b &gt; 0.</li><li>Menguji nominal target kecil yang mustahil dibentuk.</li><li>Peran FPB(a, b) &gt; 1: semua kelipatan bukan-FPB selamanya mustahil dibentuk.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika FPB(a, b) = 1, hanya ada sejumlah hingga nilai bulat positif yang tidak dapat ditulis sebagai ax + by dengan x, y &isin; Z_{&ge;0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tarif sedang, terapkan prosedur solusi tak negatif Bab 8. Untuk menguji tarif sangat kecil, susun tabel residu sederhana atau bandingkan terhadap batas Frobenius pada Subbab 10C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perangko 5 sen dan 7 sen. Dapatkah membayar 17 sen? 5x + 7y = 17 &rArr; (2, 1) ya. Dapatkah 23 sen? 5x + 7y = 23 tidak ada solusi tak negatif karena 23 = 5&middot;7 - 5 - 7 adalah nilai tak terwakili terbesar! Latihan: uji nilai 16, 17, 18, 19, dan 20 dengan perangko 4 dan 9.</p>
  <h4>Batas Cakupan</h4><p>Hanya dua nilai perangko; masalah tiga perangko atau lebih tidak memiliki rumus tertutup sederhana (Ramirez Alfonsin, 2005).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi untuk pembuktian teorema Frobenius dua peubah di Subbab 10C. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua nilai di atas a + b pasti bisa dibentuk dengan perangko a dan b.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Frobenius untuk dua denominasi (g(a, b) = ab - a - b)</h3></summary>
  <p><strong>Catatan:</strong> Rumus eksak bilangan bulat terbesar yang tidak dapat dinyatakan sebagai ax + by dengan x, y &ge; 0 untuk FPB(a, b) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan, membuktikan, dan menggunakan teorema Frobenius (Sylvester 1882/1884) untuk dua bilangan koprima.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan: jika a, b &gt; 0 koprima, maka bilangan terbesar yang tak terwakili adalah g(a, b) = ab - a - b.</li><li>Bukti bagian 1: ab - a - b tidak dapat direpresentasikan (kontradiksi via x &le; b - 1).</li><li>Bukti bagian 2: setiap n &ge; (a - 1)(b - 1) memiliki solusi tak negatif (ambil x0 &isin; [0, b - 1]).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema Sylvester-Frobenius: Untuk a, b &isin; Z_{&gt;0} dengan FPB(a, b) = 1, g(a, b) = ab - a - b, dan konduktor c(a, b) = (a - 1)(b - 1). Catatan: g(a, b) juga populer sebagai teorema Chicken McNugget (a = 6, b = 9? Tidak, itu FPB=3; versi koprima 6, 11 atau 4, 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti singkat: tulis n = ax0 + by0 dengan memilih wakil unik 0 &le; x0 &le; b - 1. Jika n &gt; ab - a - b, maka by0 = n - ax0 &gt; (ab - a - b) - a(b - 1) = -b, jadi y0 &gt; -1 sehingga y0 &ge; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk a = 5, b = 7 (FPB = 1), g(5, 7) = 35 - 5 - 7 = 23, dan setiap n &ge; 4&middot;6 = 24 pasti terwakili (24=5&middot;2+7&middot;2, 25=5&middot;5, 26=5&middot;1+7&middot;3, dst.). Latihan: hitung g(8, 13) dan buktikan bahwa 89, 90, 91, ..., 96 semuanya terwakili.</p>
  <h4>Batas Cakupan</h4><p>Untuk tiga atau lebih variabel, tidak ada rumus polinomial tertutup sederhana untuk g(a1, ..., ak) (Ramirez Alfonsin, 2005).</p>
  <h4>Keterkaitan</h4><p>Merupakan puncak teoretis penerapan persamaan linear tak negatif. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus ab - a - b pada pasangan yang tidak koprima (seperti a = 6, b = 9).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung banyak bilangan yang tak terwakili</h3></summary>
  <p><strong>Catatan:</strong> Rumus elegan Sylvester: tepat (a - 1)(b - 1)/2 bilangan bulat positif yang tidak dapat dibentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat pasangkan simetri n &harr; (ab - a - b - n) untuk menghitung bilangan tak terwakili.</p>
  <h4>Poin bahasan</h4><ul><li>Simetri: untuk setiap n &isin; [0, g(a, b)], tepat satu dari n dan g(a, b) - n yang terwakili.</li><li>Jumlah bilangan tak terwakili: N(a, b) = (a - 1)(b - 1) / 2.</li><li>Daftar konkret seluruh bilangan tak terwakili untuk kasus kecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema Sylvester (1884): Jika a, b &gt; 0 koprima, maka |{n &isin; Z_{&ge;0} : n tak terwakili}| = (a - 1)(b - 1) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena pasangan (n, g - n) selalu terdiri dari tepat satu bilangan terwakili dan satu tak terwakili, separuh dari total (ab - a - b + 1) bilangan pada [0, g] adalah tak terwakili, yaitu (a - 1)(b - 1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk a = 3, b = 5: g = 15 - 3 - 5 = 7. N(3, 5) = (2&middot;4)/2 = 4. Daftar tak terwakili: {1, 2, 4, 7}. Daftar terwakili pada [0, 7]: {0, 3, 5, 6}. Pasangan jumlah 7: (0,7), (3,4), (5,2), (6,1). Latihan: hitung N(5, 7) dan daftarkan seluruh 12 bilangan tak terwakilinya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk dua bilangan koprima; varian tiga bilangan membutuhkan algoritma grafik atau residu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 10C dengan ukuran kuantitatif celah keterwakilan. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa bilangan 0 terwakili (x = 0, y = 0) saat memasangkan (0, g(a, b)).</p>
  </details>
  <details>
  <summary><h3>E. Tiga denominasi mata uang dan batas uang kembalian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cara menukar nominal dengan tiga pecahan koin/uang kertas secara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaplikasikan metode irisan terluar Bab 8E pada soal penukaran uang tiga denominasi.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi memilih pecahan terbesar sebagai variabel pengindeks luar.</li><li>Varian masalah dengan kembalian (koefisien negatif).</li><li>Verifikasi contoh nyata Rupiah (misal pecahan Rp10.000, Rp20.000, Rp50.000).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan 10x + 20y + 50z = V (satuan Rp1.000). Bagi 10 menjadi x + 2y + 5z = V/10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bagi dengan FPB seluruh nominal; (2) isolasi variabel berkoefisien 1 (x = V' - 2y - 5z); (3) untuk setiap z &isin; [0, floor(V'/5)], banyaknya y yang membuat x &ge; 0 adalah floor((V' - 5z)/2) + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menukar Rp50.000 dengan pecahan Rp10.000, Rp20.000, Rp50.000: x + 2y + 5z = 5. z = 0: x + 2y = 5 &rArr; y &isin; {0, 1, 2} (3 cara); z = 1: x + 2y = 0 &rArr; y = 0 (1 cara). Total 4 cara: (5,0,0), (3,1,0), (1,2,0), (0,0,1). Latihan: hitung banyak cara menukar Rp100.000 dengan pecahan Rp10.000, Rp20.000, Rp50.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah koin tamak (greedy optimality) umum pada teori algoritma.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode Bab 8E dengan skala praktis dunia nyata. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira pecahan Rp20.000 bisa dipakai 3 kali saat target Rp50.000 tanpa memeriksa sisa negatif.</p>
  </details>
  <details>
  <summary><h3>F. Variasi dengan syarat wajib memakai tiap pecahan minimal sekali</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian batas domain x, y, z &ge; 1 dengan teknik pergeseran variabel u = x - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi syarat minimal k unit per variabel menjadi masalah tak negatif standar.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi x' = x - 1, y' = y - 1, z' = z - 1.</li><li>Target baru berkurang sebesar jumlah seluruh nominal wajib: V_baru = V - (v1 + v2 + v3).</li><li>Kapan V_baru negatif sehingga solusi mustahil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>v1&middot;x + v2&middot;y + v3&middot;z = V dengan x, y, z &ge; 1 &hArr; v1&middot;x' + v2&middot;y' + v3&middot;z' = V - (v1 + v2 + v3) dengan x', y', z' &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: kurangkan dulu satu unit dari tiap variabel dari target V. Selesaikan sisanya dengan aturan tak negatif biasa, lalu tambahkan kembali 1 pada tiap komponen di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menukar Rp100.000 dengan pecahan Rp10.000, Rp20.000, Rp50.000 dengan masing-masing minimal 1 lembar. Target baru: 100 - (10 + 20 + 50) = Rp20.000 &rArr; x' + 2y' + 5z' = 2. Hanya (x', y', z') = (2, 0, 0) dan (0, 1, 0), jadi (x, y, z) = (3, 1, 1) atau (1, 2, 1). Latihan: selesaikan kasus Rp120.000 dengan syarat minimal 1 lembar tiap pecahan.</p>
  <h4>Batas Cakupan</h4><p>Hanya pergeseran linear batas bawah; batas atas tetap menggunakan irisan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Merupakan teknik paling bersih untuk soal penukaran dan pembagian bersyarat di Bab 15. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali angka 1 saat menuliskan jumlah lembar asli (x, y, z).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel langkah penyelesaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh alur kerja menjadi templat tabel audit-mandiri yang tahan kesalahan untuk ujian, penulisan naskah, maupun verifikasi skrip komputer.</p>
  <details>
  <summary><h3>A. Templat tabel Euclid diperluas 6 kolom</h3></summary>
  <p><strong>Catatan:</strong> Desain kolom standar (Langkah, r, q, s, t, Cek) yang membuat setiap baris dapat diverifikasi seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan tabel 6 kolom untuk menyelesaikan ax + by = c berangka besar tanpa satu pun kesalahan tanda.</p>
  <h4>Poin bahasan</h4><ul><li>Header kolom: i, r_i, q_i, s_i, t_i, dan kolom uji a&middot;s_i + b&middot;t_i = r_i.</li><li>Baris inisialisasi i = 0 dan i = 1.</li><li>Pembacaan jawaban langsung pada baris tepat sebelum r = 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Invarian baris ke-i: a&middot;s_i + b&middot;t_i = r_i selalu benar di setiap baris jika rumus pengurangan konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q_i = r_{i-1} // r_i, r_{i+1} = r_{i-1} - q_i&middot;r_i, lalu perbarui s dan t dengan q_i yang sama. Isi kolom Cek segera sebelum pindah ke baris berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 97s + 37t = 1. Baris 0: (97, -, 1, 0); Baris 1: (37, 2, 0, 1); Baris 2: (23, 1, 1, -2); Baris 3: (14, 1, -1, 3); Baris 4: (9, 1, 2, -5); Baris 5: (5, 1, -3, 8); Baris 6: (4, 1, 5, -13); Baris 7: (1, 4, -8, 21). Cek baris 7: 97(-8) + 37(21) = -776 + 777 = 1. Latihan: bangun tabel 6 kolom untuk 101s + 39t = 1.</p>
  <h4>Batas Cakupan</h4><p>Untuk koefisien ratusan digit, implementasikan persis algoritma tabel ini dalam bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori Bab 3C dan Bab 4B ke dalam alat kerja harian. Sumber: Rosen (2011) §3.4 &amp; §3.7; Burton (2011) §2.4 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4><p>Menunggu sampai seluruh tabel selesai baru mengecek hasil, sehingga satu salah tanda merusak semua baris bawah.</p>
  </details>
  <details>
  <summary><h3>B. Checklist 7 langkah penyelesaian standar</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa berurutan dari normalisasi bentuk awal sampai uji tiga titik akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan soal Diophantine linear secara sistematis tanpa melewati satu pun prasyarat penting.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: Bentuk standar ax + by = c dan cek degenerat.</li><li>Langkah 2&ndash;3: Hitung d = FPB(|a|, |b|), cek d | c, lalu reduksi primitif.</li><li>Langkah 4&ndash;7: Cari (x0, y0), tulis parametrik + domain t &isin; Z, terapkan batas rentang, verifikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan baku: Standar &rarr; Degenerat &rarr; FPB &rarr; Reduksi &rarr; Solusi khusus &rarr; Parametrik &rarr; Batas &amp; Uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist ini setiap kali menulis kunci jawaban atau mengerjakan soal ujian. Beri tanda centang eksplisit setelah uji d | c dan setelah uji substitusi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penerapan: pada 14x - 21y = 35: (1) standar, tak degenerat; (2) d = 7, 7 | 35; (3) reduksi: 2x - 3y = 5; (4) (x0, y0) = (4, 1); (5) umum: (4 + 3t, 1 + 2t), t &isin; Z; (6) batas jika ada; (7) uji t = -1: (1, -1), 14 + 21 = 35. Latihan: jalankan 7 langkah untuk 18x + 30y = 42.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur khusus persamaan kuadrat atau non-linear.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja penghubung bagi seluruh latihan Bab 13&ndash;15. Sumber: Rosen (2011) §3.4 &amp; §3.7; Burton (2011) §2.4 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke Langkah 4 (Euclid) sebelum memeriksa apakah d | c.</p>
  </details>
  <details>
  <summary><h3>C. Matriks keputusan pemilihan metode solusi khusus</h3></summary>
  <p><strong>Catatan:</strong> Panduan cepat memilih metode terbaik berdasarkan ukuran koefisien dan konteks soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara heuristik mental, kongruensi mod kecil, reduksi Euler, dan tabel Euclid iteratif.</p>
  <h4>Poin bahasan</h4><ul><li>min(|a'|, |b'|) &le; 5: uji langsung/mental.</li><li>6 &le; min(|a'|, |b'|) &le; 20: kongruensi modulo terkecil.</li><li>min(|a'|, |b'|) &gt; 20: tabel Euclid diperluas iteratif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas Euclid: jumlah pembagian maksimum &le; 5 &times; jumlah digit desimal bilangan terkecil (teorema Lame).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi min(|a'|, |b'|) setelah reduksi primitif. Jangan membuang waktu membuat tabel Euclid 7 baris untuk 2x + 7y = 19, dan jangan menebak mental untuk 137x + 93y = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh keputusan: 3x + 41y = 50 cukup mod 3 (2y &equiv; 2 &rArr; y0 = 1, x0 = 3); 17x + 53y = 100 cocok Euclid diperluas; 2x + 3y = 11 cukup tebakan langsung (4, 1). Latihan: tentukan metode paling efisien untuk 5x + 89y = 12, 13x + 19y = 5, dan 233x + 144y = 1.</p>
  <h4>Batas Cakupan</h4><p>Ambang ukuran angka bersifat panduan praktis bagi perhitungan tangan, bukan batas mutlak.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu pengerjaan ujian dan mengurangi risiko salah hitung manual. Sumber: Rosen (2011) §3.4 &amp; §3.7; Burton (2011) §2.4 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai tebakan acak saat koefisien sudah di atas 30.</p>
  </details>
  <details>
  <summary><h3>D. Protokol verifikasi ganda (dua titik dan homogen)</h3></summary>
  <p><strong>Catatan:</strong> Metode cepat memastikan tidak ada kesalahan aljabar maupun salah tanda pada rumus parametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji keabsahan seluruh himpunan solusi hanya dalam dua substitusi singkat.</p>
  <h4>Poin bahasan</h4><ul><li>Uji 1 (t = 0): pastikan a&middot;x0 + b&middot;y0 = c.</li><li>Uji 2 (t = 1): pastikan a&middot;x(1) + b&middot;y(1) = c.</li><li>Uji 3 (kelengkapan): pastikan FPB(&Delta;x, &Delta;y) = 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena fungsi f(t) = a&middot;x(t) + b&middot;y(t) bersifat linear, f(0) = c dan f(1) = c menjamin f(t) = c untuk seluruh t &isin; Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan cek FPB(koefisien t di x, koefisien t di y) = 1 agar dipastikan tidak ada solusi yang terlewat di antara t = 0 dan t = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji klaim solusi 6x + 9y = 15 adalah x = 1 + 3t, y = 1 - 2t. t = 0: 6(1) + 9(1) = 15 (benar). t = 1: 6(4) + 9(-1) = 15 (benar). FPB(3, -2) = 1 (lengkap). Uji klaim salah (1 + 6t, 1 - 4t): t = 0 dan t = 1 benar, tetapi FPB(6, -4) = 2 &ne; 1 (tidak lengkap!). Latihan: terapkan protokol 3 uji untuk 10x - 15y = 25.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini hanya memvalidasi solusi Z^2, belum memvalidasi ketepatan batas rentang.</p>
  <h4>Keterkaitan</h4><p>Menjadi jaring pengaman wajib sebelum melangkah ke Bab 12 (katalog kesalahan). Sumber: Rosen (2011) §3.4 &amp; §3.7; Burton (2011) §2.4 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji t = 0 sehingga salah tanda pada vektor langkah t tidak pernah terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Pseudokode singkat untuk verifikasi komputasi</h3></summary>
  <p><strong>Catatan:</strong> Terjemahan tabel Euclid diperluas dan solusi batas tak negatif ke pseudokode yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis atau membaca skrip Python/pseudokode singkat untuk memeriksa hasil kerja manual.</p>
  <h4>Poin bahasan</h4><ul><li>Fungsi egcd(a, b) rekursif atau iteratif.</li><li>Fungsi solve_diophantine(a, b, c) mengembalikan (x0, y0, dx, dy) atau None.</li><li>Fungsi count_nonneg(a, b, c) memakai ceil dan floor eksak bilangan bulat (tanpa float!).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aritmetika bulat eksak: untuk q &gt; 0, ceil(p/q) = -((-p) // q) dan floor(p/q) = p // q pada Python, menghindari galat pembulatan float untuk angka besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tangani kasus a = 0 atau b = 0 di baris pertama fungsi. Gunakan integer division murni agar akurat untuk bilangan ratusan digit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pseudokode: hitung d, s, t = egcd(|a|, |b|). Jika c % d != 0 return None. x0 = s * (c // d) * sgn(a), y0 = t * (c // d) * sgn(b), dx = b // d, dy = -a // d. Untuk uji pada 56x + 15y = 2 diperoleh (-8, 30, 15, -56). Latihan: rancang logika serupa untuk menampilkan seluruh solusi di [L, U].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi pedagogis, bukan pustaka kriptografi produksi (seperti GMP).</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca mengecek jawaban seluruh latihan pada Bab 13&ndash;16. Sumber: Rosen (2011) §3.4 &amp; §3.7; Burton (2011) §2.4 &amp; §2.5.</p>
  <h4>Kesalahan umum</h4><p>Memakai math.ceil(-x0 / b') dengan float yang dapat meleset untuk integer di atas 2^53.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum Diophantine linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun katalog kesalahan paling sering terjadi dari hasil ujian dan pemodelan, lengkap dengan contoh salah, diagnosis penyebab, dan cara perbaikan instan.</p>
  <details>
  <summary><h3>A. Terbalik syarat FPB | c menjadi c | FPB</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan logika paling awal dalam menguji keberadaan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan arah keterbagian dengan cepat lewat contoh tandingan ekstrem.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh salah: menyimpulkan 2x + 3y = 100 tidak punya solusi karena 100 tidak membagi 1.</li><li>Contoh salah kedua: menyimpulkan 6x + 9y = 3 tidak punya solusi karena 6 tidak membagi 3.</li><li>Aturan pengingat: FPB membagi konstanta (d | c).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d | c berarti c = k&middot;d untuk suatu k &isin; Z. Notasi | dibaca 'membagi habis' dari kiri ke kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti soal secara mental dengan 2x + 2y = 100: jelas punya solusi (50, 0) karena 2 membagi 100, bukan 100 membagi 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh diagnosis: pada 6x + 9y = 3, d = FPB(6, 9) = 3 dan 3 | 3 (benar, ada solusi (2, -1)). Justru 6x + 9y = 4 yang gagal karena 3 &nmid; 4. Latihan: perbaiki klaim salah tentang 10x + 15y = 5 dan 10x + 15y = 2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arah notasi keterbagian.</p>
  <h4>Keterkaitan</h4><p>Memperkuat akurasi gerbang eksistensi dari Bab 3A. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Membaca notasi a | b sebagai 'a dibagi b' alih-alih 'a membagi habis b'.</p>
  </details>
  <details>
  <summary><h3>B. Lupa membagi c atau vektor langkah dengan d = FPB</h3></summary>
  <p><strong>Catatan:</strong> Dua bentuk kesalahan penskalaan ketika d &gt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangkap dua kekeliruan FPB yang berbeda namun sama-sama fatal.</p>
  <h4>Poin bahasan</h4><ul><li>Kesalahan 1: mengalikan solusi Bezout (s, t) dengan c, bukan c/d.</li><li>Kesalahan 2: memakai vektor langkah (b, -a), bukan (b/d, -a/d).</li><li>Efek pada soal cacah solusi: hasil terhitung hanya 1/d dari jumlah sebenarnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setelah FPB(a, b) = d &gt; 1 ditemukan, segera reduksi seluruh persamaan menjadi a'x + b'y = c' dan simpan hanya a', b', c' untuk langkah berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Coret persamaan lama secara visual begitu bentuk primitif didapat supaya angka lama tidak terambil ulang secara tidak sengaja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 4x + 6y = 14 (d = 2). Jika seseorang memakai Bezout 4(-1) + 6(1) = 2 lalu mengalikan 14, diperoleh (-14, 14) dengan nilai 4(-14)+6(14)=28 (dua kali lipat 14!). Perbaikan: kalikan c/d = 7, diperoleh (-7, 7). Latihan: temukan kedua kesalahan FPB pada klaim solusi 10x + 15y = 25: (-25 + 15t, 25 - 10t).</p>
  <h4>Batas Cakupan</h4><p>Hanya terjadi pada persamaan tak primitif (d &gt; 1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2D, 4D, dan 5D dalam satu peringatan praktis. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Melakukan reduksi di awal namun lupa menggunakan koefisien hasil reduksi pada baris jawaban akhir.</p>
  </details>
  <details>
  <summary><h3>C. Salah tanda pada vektor langkah parameter t</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan menaruh (+, +) padahal harus (+, -), atau sebaliknya ketika koefisien b negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan tanda parameter dalam lima detik.</p>
  <h4>Poin bahasan</h4><ul><li>Menghafal rumus (x0 + b't, y0 - a't) dengan benar tetapi salah memasukkan nilai negatif b' atau a'.</li><li>Memasukkan a' = 3, b' = -5 tanpa menjaga tanda: x = x0 - 5t, y = y0 - 3t (sah) vs y = y0 + 3t (salah!).</li><li>Uji homogen a'&middot;&Delta;x + b'&middot;&Delta;y = 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada a'x + b'y = c', pasangan koefisien parameter (&Delta;x, &Delta;y) wajib memenuhi a'&middot;&Delta;x + b'&middot;&Delta;y = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika b' negatif, tuliskan tanda kurung saat substitusi: x = x0 + (-5)t dan y = y0 - (3)t, lalu uji t = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: 3x - 5y = 7, solusi khusus (4, 1), ditulis (4 + 5t, 1 - 3t). Cek t = 1: (9, -2) &rArr; 27 + 10 = 37 &ne; 7! Perbaikan: karena 3(5) - 5(3) = 0, harusnya (4 + 5t, 1 + 3t). Cek t = 1: (9, 4) &rArr; 27 - 20 = 7. Latihan: deteksi salah tanda pada 4x - 7y = 1: (2 + 7t, 1 - 4t).</p>
  <h4>Batas Cakupan</h4><p>Merupakan kasus tunggal paling sering tertangkap oleh Uji 2 pada Bab 11D.</p>
  <h4>Keterkaitan</h4><p>Menjadi cek wajib sebelum melanjutkan ke pembatasan rentang. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda koefisien t pada x dan y selalu berbeda untuk setiap persamaan.</p>
  </details>
  <details>
  <summary><h3>D. Salah pembulatan lantai dan langit-langit pada batas t</h3></summary>
  <p><strong>Catatan:</strong> Membulatkan batas bawah ke bawah atau batas atas ke atas terutama ketika t bernilai negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan floor dan ceil pada bilangan negatif tanpa tertukar arah garis bilangan.</p>
  <h4>Poin bahasan</h4><ul><li>Jebakan bilangan negatif: floor(-2,3) = -3 (bukan -2!), dan ceil(-2,3) = -2 (bukan -3!).</li><li>Selalu cek apakah bilangan bulat hasil pembulatan benar-benar memenuhi pertidaksamaan awal.</li><li>Kesalahan membuang nilai t = 0 secara tidak sengaja.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Definisi tegas: floor(z) adalah bilangan bulat terbesar &le; z; ceil(z) adalah bilangan bulat terkecil &ge; z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan garis bilangan atau langsung uji substitusi angka bulat terpilih: jika t = -2 membuat x = -1 (&lt; 0), maka -2 gugur dan batas bawah harus naik ke -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh jebakan: syarat t &ge; -7/3 = -2,33. Orang yang salah menulis t &ge; -3 karena melihat angka '2,33'. Padahal -3 &lt; -2,33 sehingga melanggar pertidaksamaan! Nilai sah terkecil adalah t = -2. Latihan: tentukan ceil(-11/4), floor(-11/4), ceil(11/4), dan floor(11/4).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada seluruh soal rentang Bab 8, 9, dan 16.</p>
  <h4>Keterkaitan</h4><p>Mencegah meleset satu solusi (off-by-one) pada soal cacah banyak solusi. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus bagian desimal (truncation) sebagai ganti floor untuk bilangan negatif.</p>
  </details>
  <details>
  <summary><h3>E. Menerima solusi pecahan atau lupa mengembalikan substitusi</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan domain dan penutup saat menggunakan variabel bantu u = -x atau x' = x - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun kebiasaan pemeriksaan domain akhir pada setiap soal.</p>
  <h4>Poin bahasan</h4><ul><li>Lupa mengembalikan x = -u saat normalisasi tanda negatif (Bab 2C).</li><li>Lupa mengembalikan x = x' + 1 saat syarat wajib minimal 1 unit (Bab 10F).</li><li>Berhenti di variabel antara pada persamaan 3 peubah tanpa menuliskan x, y, z lengkap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jawaban akhir harus selalu dalam variabel asli soal (x, y, z) dan diverifikasi langsung ke teks asli soal, bukan hanya persamaan hasil reduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan sampel jawaban akhir kembali ke kalimat pertama soal cerita (bukan ke persamaan modifikasi milik sendiri).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal meminta 'uang Rp50.000 dengan minimal 1 lembar masing-masing Rp5.000 dan Rp10.000'. Setelah geser x' = x - 1, y' = y - 1 didapat 5x' + 10y' = 35. Solusi (x', y') = (1, 3) wajib dikembalikan menjadi (x, y) = (2, 4). Cek kalimat asli: 2(5.000) + 4(10.000) = 50.000. Latihan: temukan kesalahan pemulihan substitusi pada penyelesaian -3x + 5y = 11.</p>
  <h4>Batas Cakupan</h4><p>Juga berlaku pada masalah penukaran variabel x dan y.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori (Bab 1&ndash;12) sebelum masuk ke blok latihan dan studi kasus (Bab 13&ndash;18). Sumber: Burton (2011) §2.5; Rosen (2011) §3.7; Niven, Zuckerman &amp; Montgomery (1991) §5.1.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji hasil akhir ke persamaan yang sudah dinormalisasi sehingga kesalahan transformasi awal tidak ketahuan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank latihan bertingkat untuk persamaan linear dua peubah: mulai dari uji eksistensi dasar, koefisien negatif, angka besar yang memerlukan Euclid diperluas, hingga penentuan wakil kanonis.</p>
  <details>
  <summary><h3>A. Latihan identifikasi eksistensi dan reduksi</h3></summary>
  <p><strong>Catatan:</strong> Paket soal singkat untuk melatih kepekaan FPB | c dan penyederhanaan bentuk primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah mana persamaan yang layak dilanjutkan dan mereduksinya ke bentuk primitif dalam waktu kurang dari satu menit per soal.</p>
  <h4>Poin bahasan</h4><ul><li>Soal dengan d = 1, d &gt; 1 membagi c, dan d &gt; 1 gagal membagi c.</li><li>Soal berbentuk belum standar (pecahan dan konstanta di ruas kiri).</li><li>Kunci verifikasi cepat berbasis modulo d.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: benar mengidentifikasi d = FPB(|a|, |b|), status d | c, dan koefisien primitif (a', b', c') bila ada solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan tanpa kalkulator: hitung FPB lebih dulu, catat alasan 'ada/tidak ada solusi' dalam satu kalimat formal, lalu reduksi persamaan yang lolos.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal &amp; solusi: (1) 18x + 42y = 50: d = 6, 6 &nmid; 50, S = &empty;. (2) 18x + 42y = 48: d = 6, 6 | 48, bentuk primitif 3x + 7y = 8. (3) 0,25x - 0,5y = 3 &rArr; x - 2y = 12. Latihan: uji 24x + 56y = 40, 35x - 49y = 20, dan 26x + 39y = 65.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji eksistensi dan reduksi; pencarian solusi umum berada pada Subbab 13B&ndash;13C.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemanasan terukur sebelum soal Euclid penuh di Subbab 13B. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi FPB(a, b) tanpa mengecek apakah c habis dibagi d.</p>
  </details>
  <details>
  <summary><h3>B. Latihan koefisien sedang dengan kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Latihan dua peubah dengan min(|a'|, |b'|) antara 6 dan 19 menggunakan invers modulo terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan lima persamaan koefisien sedang secara runtut dan memverifikasinya dengan protokol dua titik.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan bertanda (+, +) dan (+, -).</li><li>Persamaan dengan c negatif atau c = 0.</li><li>Pembuktian bahwa y0 hasil substitusi selalu bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi target: S = {(x0 + b't, y0 - a't) : t &isin; Z} dengan 0 &le; x0 &lt; |b'|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil mod min(|a'|, |b'|), cari solusi khusus x0 atau y0, hitung pasangannya, tulis parametrik, lalu uji t = 0 dan t = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 11x + 17y = 25. Mod 11: 6y &equiv; 3 (mod 11) &rArr; 2y &equiv; 1 &equiv; 12 (mod 11) &rArr; y0 = 6. Maka 11x = 25 - 102 = -77 &rArr; x0 = -7. Geser t = 1 (v = (17, -11)): (10, -5). Cek: 11(10) + 17(-5) = 110 - 85 = 25. Jadi S = {(10 + 17t, -5 - 11t) : t &isin; Z}. Latihan: selesaikan 9x + 16y = 31, 13x - 19y = 8, dan 7x + 18y = -11.</p>
  <h4>Batas Cakupan</h4><p>Kunci jawaban disajikan terpisah dari perhitungan panjang untuk mendorong latihan mandiri.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan metode Bab 4C dan uji protokol Bab 11D. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa FPB = 1 sebelum membagi kedua ruas kongruensi dengan faktor persekutuan.</p>
  </details>
  <details>
  <summary><h3>C. Latihan koefisien besar dengan tabel Euclid 6 kolom</h3></summary>
  <p><strong>Catatan:</strong> Soal dua peubah dengan koefisien dua hingga tiga digit yang menguji ketelitian tabel Euclid diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel iteratif 6 kolom hingga tuntas tanpa kesalahan tanda maupun selisih.</p>
  <h4>Poin bahasan</h4><ul><li>Pasangan koprima bernilai besar seperti (89, 55) atau (143, 97).</li><li>Pasangan dengan d &gt; 1 tersembunyi seperti (161, 115) dengan d = 23.</li><li>Verifikasi invarian di tiap baris.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan invarian baris a&middot;s_i + b&middot;t_i = r_i dan pastikan c habis dibagi r_terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan ruang tabel 6 kolom rapi. Hitung nilai c/d sebelum mengalikan (s, t). Geser titik awal ke wakil dengan |x0| kecil bila angka terlalu panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 161x + 115y = 46. Euclid: 161 = 1&middot;115 + 46; 115 = 2&middot;46 + 23; 46 = 2&middot;23 + 0. Jadi d = 23. Karena 23 | 46, bagi 23: 7x + 5y = 2. Bezout: 7(-2) + 5(3) = 1 &rArr; (x0, y0) = (-4, 6). Umum: (-4 + 5t, 6 - 7t). Cek t = 1: (1, -1), 161 - 115 = 46. Latihan: selesaikan 143x + 97y = 1 dan 221x - 153y = 34.</p>
  <h4>Batas Cakupan</h4><p>Koefisien di atas 1.000 tidak diwajibkan dikerjakan tangan penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 4B dan Bab 11A. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan substitusi setelah menemukan d &gt; 1 tanpa langsung mereduksi persamaan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan solusi berbatasan dan minimal</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan soal penentuan solusi tak negatif, positif tegas, dan solusi paling seimbang (|x - y| minimum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan irisan interval Bab 8&ndash;9 untuk menjawab pertanyaan ekstrem secara pasti.</p>
  <h4>Poin bahasan</h4><ul><li>Solusi tak negatif dari 2 variabel.</li><li>Solusi positif tegas dengan hasil kosong atau tunggal.</li><li>Solusi dengan |x - y| terkecil atau x + y terbesar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tulis interval t dengan ceil dan floor eksak sebelum mencacah nilai t bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membedakan kalimat 'tidak negatif' (&ge; 0) dari 'positif' (&ge; 1). Verifikasi kedua ujung interval t_min dan t_max secara langsung ke persamaan asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: cari semua solusi positif tegas 7x + 9y = 100. Solusi khusus: 7(10) + 9(30) tidak; cek mod 7: 2y &equiv; 2 &rArr; y0 = 1, 7x = 91 &rArr; x0 = 13. Umum: (13 + 9t, 1 - 7t). Syarat x &ge; 1: t &ge; -12/9 &rArr; t &ge; -1. Syarat y &ge; 1: t &le; 0. Maka t &isin; {-1, 0}, yaitu (4, 8) dan (13, 1). Latihan: cari solusi positif tegas 5x + 11y = 100 dan solusi |x - y| minimum dari 4x + 7y = 100.</p>
  <h4>Batas Cakupan</h4><p>Seluruh soal bersifat dua variabel dengan batas linear.</p>
  <h4>Keterkaitan</h4><p>Menjembatani latihan mekanis menuju soal cerita Bab 15. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan solusi dengan nilai 0 ketika soal tegas meminta bilangan bulat positif.</p>
  </details>
  <details>
  <summary><h3>E. Soal tantangan dua peubah bergaya olimpiade</h3></summary>
  <p><strong>Catatan:</strong> Latihan pembuktian dan perumusan umum ax + by = c dengan parameter simbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani soal yang meminta pembuktian keterwakilan atau nilai c ekstrem alih-alih sekadar menghitung satu persamaan.</p>
  <h4>Poin bahasan</h4><ul><li>Membuktikan ada tepat k solusi tak negatif untuk nilai c tertentu.</li><li>Menentukan jumlah solusi positif 3x + 5y = 1000 tanpa mendaftar satu per satu.</li><li>Persamaan berparameter k: (k + 1)x + ky = 2k + 3.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk persamaan parametrik simbolik, cek FPB(a(k), b(k)) terlebih dahulu menggunakan algoritma Euclid polinomial/linier: FPB(k + 1, k) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kombinasi rumus solusi umum Bab 5 dan batas lantai/langit-langit Bab 8, serta verifikasi pola dengan memasukkan 2 nilai k kecil konkret.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: buktikan FPB(k + 1, k) = 1 dan cari solusi bulat umum (k + 1)x + ky = 2k + 3. Karena (k + 1)(1) + k(-1) = 1, FPB(k + 1, k) = 1. Kalikan 2k + 3 menghasilkan solusi khusus (2k + 3, -(2k + 3)), dan solusi umum (x, y) = (2k + 3 + kt, -(2k + 3) - (k + 1)t) untuk t &isin; Z. Untuk t = -2 diperoleh (3, -1); cek: (k + 1)(3) + k(-1) = 2k + 3. Untuk c = 2k + 1, pasangan (1, 1) langsung menjadi solusi positif. Latihan: cari banyak solusi bulat positif 3x + 5y = 1000.</p>
  <h4>Batas Cakupan</h4><p>Tingkat kesulitan setara seleksi olimpiade tingkat kota/provinsi dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kemampuan hitung dengan penalaran aljabar simbolik. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menebak pola dari k = 1 tanpa memeriksa kembali identitas aljabar untuk k umum.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan banyak peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguasaan persamaan linear tiga dan empat peubah serta sistem dua persamaan tiga peubah, baik untuk himpunan solusi umum berparameter maupun pencacahan solusi tak negatif.</p>
  <details>
  <summary><h3>A. Latihan eksistensi dan FPB berantai</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan menentukan ada tidaknya solusi untuk 3 dan 4 variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kasus koprima bersama dari koprima berpasangan pada kumpulan persamaan banyak variabel.</p>
  <h4>Poin bahasan</h4><ul><li>Soal 3 variabel dengan FPB(a, b, c) = 1 namun FPB berpasangan &gt; 1.</li><li>Soal 4 variabel dengan faktor persekutuan bersama d &gt; 1.</li><li>Soal dengan d &nmid; e sebagai bukti cepat S = &empty;.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FPB(a1, a2, ..., an) = FPB(FPB(a1, a2), a3, ..., an).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi pasangan demi pasangan dari kiri ke kanan (atau mulai dari pasangan dengan FPB terkecil) lalu uji keterbagian terhadap konstanta e.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 10x + 15y + 21z = 1 punya FPB(10, 15) = 5 dan FPB(5, 21) = 1, sehingga solusi bulat ada (meski tak ada pasangan koprima kecuali (10,21)). Sebaliknya 12x + 18y + 30z = 22 gagal karena d = 6 dan 6 &nmid; 22. Latihan: uji eksistensi 6x + 10y + 14z + 21w = 3 dan 14x + 21y + 35z = 50.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup konstruksi vektor parametrik yang dibahas pada Subbab 14B.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang cepat sebelum pengerjaan substitusi variabel bantu Bab 7B. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada solusi karena dua koefisien pertama sama-sama genap sementara ruas kanan ganjil.</p>
  </details>
  <details>
  <summary><h3>B. Latihan parametrisasi tiga peubah dua parameter</h3></summary>
  <p><strong>Catatan:</strong> Penyelesaian penuh ax + by + cz = e dengan metode substitusi g&middot;u = ax + by.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan x(s, t), y(s, t), z(s, t) dan memverifikasinya dengan uji tiga titik basis.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus satu koefisien bernilai &plusmn;1 (isolasi langsung).</li><li>Kasus tidak ada koefisien &plusmn;1 namun ada pasangan koprima.</li><li>Kasus umum tanpa pasangan koprima seperti 6x + 10y + 15z = e.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk hasil akhir wajib memuat dua parameter bebas s, t &isin; Z untuk satu persamaan tiga variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah mendapat (x, y, z), lakukan uji tiga titik: (s, t) = (0, 0), (1, 0), dan (0, 1). Pastikan ketiga titik memenuhi persamaan asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 2x + 3y + 5z = 11. Tulis 2x + 3y = 11 - 5s. Dari 2(-1) + 3(1) = 1: x = -(11 - 5s) + 3t = -11 + 5s + 3t, y = (11 - 5s) - 2t = 11 - 5s - 2t, z = s. Uji (0,0): -22+33+0=11; (1,0): -12+18+5=11; (0,1): -16+27+0=11. Latihan: selesaikan 3x + 4y + 6z = 1 dan 6x + 10y + 15z = 11.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian minimalitas subkisi vektor arah tidak diwajibkan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung teknik Bab 7B dan uji Bab 7D. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan koefisien s atau t lalu lupa menyesuaikan suku konstanta atau variabel z.</p>
  </details>
  <details>
  <summary><h3>C. Latihan empat peubah tiga parameter</h3></summary>
  <p><strong>Catatan:</strong> Skema rantai substitusi untuk persamaan linear empat variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempertahankan kerapian indeks parameter (r, s, t) tanpa kehilangan derajat kebebasan.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan pasangan koefisien awal paling kecil.</li><li>Penyatuan tiga parameter bebas r, s, t &isin; Z.</li><li>Verifikasi empat titik basis: (0,0,0), (1,0,0), (0,1,0), (0,0,1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Satu persamaan linear primitif 4 peubah selalu menghasilkan tepat 3 parameter bulat bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah dua variabel berkoefisien terbesar menjadi parameter bebas s dan t di sisi kanan apabila dua variabel sisanya sudah koprima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 3x + 5y + 7z + 9w = 2. Karena FPB(3, 5) = 1, set z = s, w = t &rArr; 3x + 5y = 2 - 7s - 9t. Dari 3(2) + 5(-1) = 1: x = 2(2 - 7s - 9t) + 5r, y = -(2 - 7s - 9t) - 3r, z = s, w = t. Uji (0,0,0): (4, -2, 0, 0) &rArr; 12 - 10 = 2. Latihan: selesaikan 4x + 7y + 10z + 13w = 5.</p>
  <h4>Batas Cakupan</h4><p>Jika tidak ada dua variabel koprima, gunakan satu variabel bantu tambahan u sesuai Bab 7E.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsistensi metode reduksi ke dimensi lebih tinggi. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa pasangan koefisien koprima langsung memungkinkan dua variabel lainnya menjadi parameter bebas.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pencacahan solusi tak negatif tiga peubah</h3></summary>
  <p><strong>Catatan:</strong> Latihan iterasi terluar variabel koefisien terbesar untuk soal bertipe x, y, z &ge; 0 atau x, y, z &ge; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencacah seluruh tripel (x, y, z) secara sistematis tanpa duplikasi atau terlewat.</p>
  <h4>Poin bahasan</h4><ul><li>Menetapkan batas atas variabel terbesar: z_max = floor(e / c).</li><li>Menghitung solusi dua peubah sisa per irisan z.</li><li>Varian syarat positif tegas dengan pergeseran x' = x - 1, y' = y - 1, z' = z - 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total solusi = &Sigma;_{z=0}^{floor(e/c)} N_2(a, b; e - cz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan hasil dalam tabel tiga kolom (z, persamaan sisa, daftar/banyak solusi) agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: 3x + 4y + 5z = 17, x, y, z &ge; 0. z &isin; {0, 1, 2, 3}. z=0: 3x+4y=17 &rArr; (3,2) [1]; z=1: 3x+4y=12 &rArr; (4,0), (0,3) [2]; z=2: 3x+4y=7 &rArr; (1,1) [1]; z=3: 3x+4y=2 [0]. Total 4 solusi. Latihan: cacah solusi tak negatif 2x + 3y + 5z = 16 dan solusi positif tegas 2x + 3y + 5z = 21.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk target e berukuran kecil hingga sedang agar enumerasi tabel tetap ringkas.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan Bab 8E dan Bab 10E pada soal abstrak. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ganda satu tripel saat lupa menaikkan z secara berurutan ketat.</p>
  </details>
  <details>
  <summary><h3>E. Latihan sistem dua persamaan tiga peubah</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dua persamaan serentak yang membentuk teka-teki klasik seperti seratus unggas atau campuran bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeliminasi satu variabel, menyelesaikan persamaan dua variabel sisa, lalu menguji keabsahan bulat variabel ketiga.</p>
  <h4>Poin bahasan</h4><ul><li>Eliminasi rapi menggunakan KPK koefisien variabel yang dihapus.</li><li>Penggabungan ketiga variabel dalam satu parameter t tunggal.</li><li>Penerapan batas tak negatif serentak x &ge; 0, y &ge; 0, z &ge; 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem tiga peubah dua persamaan, solusi akhir berwujud {(x(t), y(t), z(t)) : t &isin; [t_min, t_max] &cap; Z}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji ketiga pertidaksamaan x(t) &ge; 0, y(t) &ge; 0, z(t) &ge; 0 secara bersamaan; jangan hanya menguji dua variabel hasil eliminasi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh selesai: x + y + z = 30 dan 2x + 3y + 7z = 100, x, y, z &ge; 0. Kali pertama dengan 2 lalu kurangkan: y + 5z = 40 &rArr; y = 40 - 5t, z = t. Substitusi ke pertama: x = 30 - (40 - 5t) - t = 4t - 10. Syarat: x &ge; 0 &rArr; t &ge; 3; y &ge; 0 &rArr; t &le; 8; z &ge; 0 &rArr; t &ge; 0. Jadi t &isin; {3, 4, 5, 6, 7, 8} (6 solusi). Latihan: selesaikan x + y + z = 40 dan 5x + 2y + z = 100 untuk x, y, z &ge; 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan tiga persamaan tiga peubah berdeterminan nol umum.</p>
  <h4>Keterkaitan</h4><p>Memantapkan pemahaman sebelum studi kasus logistik pada Bab 18. Sumber: Niven, Zuckerman &amp; Montgomery (1991) §5.1; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa syarat x(t) &ge; 0 pada variabel yang dieliminasi di awal.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita pembelian dua jenis barang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penerjemahan soal cerita berbahasa alami (belanja, tiket, paket, atau kuota) menjadi persamaan Diophantine linear, lengkap dengan uji satuan dan penafsiran jawaban.</p>
  <details>
  <summary><h3>A. Menerjemahkan kalimat soal ke model ax + by = c</h3></summary>
  <p><strong>Catatan:</strong> Langkah terstruktur mengekstrak variabel, satuan harga, kendala tersembunyi, dan target total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan variabel tak diketahui dari konstanta dan menuliskan domain eksplisit.</p>
  <h4>Poin bahasan</h4><ul><li>Mendefinisikan variabel beserta satuan (misal x = banyak buku paket A, bukan 'buku').</li><li>Menyamakan satuan harga (rupiah, ribu rupiah, atau sen).</li><li>Menangkap kendala tersirat: 'membeli keduanya' berarti x &ge; 1, y &ge; 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format model: Misalkan x, y &isin; Z_{&ge;0} (atau Z_{&gt;0}) masing-masing adalah banyak unit A dan B. Persamaan anggaran: p_A&middot;x + p_B&middot;y = Anggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Garis bawahi setiap angka dalam soal dan labeli sebagai harga satuan atau total biaya. Bagi seluruh angka dengan FPB satuan (misal 1.000) agar tidak menghitung nol berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Andi membelanjakan tepat Rp120.000 untuk membeli buku seharga Rp15.000 dan pena seharga Rp6.000 (minimal satu masing-masing). Bagi Rp3.000: 5x + 2y = 40 dengan x, y &ge; 1. Solusi (2t, 20 - 5t), 1 &le; t &le; 3: (2,15), (4,10), (6,5). Latihan: modelkan dan selesaikan pembelian tiket dewasa Rp35.000 dan anak Rp20.000 dengan total tepat Rp250.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model dengan pajak persentase pecahan atau diskon bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan normalisasi Bab 2 dengan pemodelan kontekstual. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyamakan satuan ketika satu harga tertulis dalam ribu rupiah dan total tertulis dalam juta rupiah.</p>
  </details>
  <details>
  <summary><h3>B. Soal anggaran dengan sisa kembalian atau kupon</h3></summary>
  <p><strong>Catatan:</strong> Variasi soal ketika anggaran tidak habis terpakai atau ada voucher potongan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan ruas kanan target V sebelum menyelesaikan persamaan.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus diskon/voucher tetap: belanja bersih = total barang - voucher = bayar.</li><li>Kasus uang kembalian tepat: total barang = uang dibayar - kembalian.</li><li>Kasus pembelian dengan selisih biaya: a&middot;x - b&middot;y = &Delta;.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika seseorang membayar U dan mendapat kembalian K, maka persamaan belanja tepat adalah p_A&middot;x + p_B&middot;y = U - K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu target bersih c = U - K (atau U + voucher). Pastikan memeriksa syarat K &ge; 0 jika soal hanya menyebut 'maksimal RpU'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Budi membawa Rp100.000 membeli barang Rp12.000 dan Rp17.000, lalu menerima kembalian tepat Rp6.000. Target bersih: 100 - 6 = Rp94.000 &rArr; 12x + 17y = 94. Uji y = 2: 94 - 34 = 60, habis dibagi 12 &rArr; x = 5. Cek: 12(5) + 17(2) = 60 + 34 = 94. Solusi tunggal tak negatif: (5, 2). Latihan: selesaikan jika uang Rp150.000 dan kembalian Rp11.000 untuk harga Rp13.000 dan Rp19.000.</p>
  <h4>Batas Cakupan</h4><p>Bila kembalian tidak diketahui pasti (hanya 'sisa minimal'), soal berubah menjadi pertidaksamaan linear bulat.</p>
  <h4>Keterkaitan</h4><p>Memperluas fleksibilitas pemodelan soal belanja di luar anggaran habis tepat. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan kembalian ke uang yang dibawa alih-alih mengurangkannya.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi jumlah barang maksimum dan minimum</h3></summary>
  <p><strong>Catatan:</strong> Memilih satu kombinasi belanja terbaik dari himpunan solusi tak negatif berdasarkan tujuan soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kombinasi unit terbanyak atau tersedikit dengan menganalisis kemiringan x + y.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk memaksimalkan x + y: pilih sebanyak mungkin barang berharga lebih murah.</li><li>Untuk meminimalkan x + y: pilih sebanyak mungkin barang berharga lebih mahal.</li><li>Membuktikan pilihan ekstrem melalui fungsi linear T(t) = x(t) + y(t).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika p_A &lt; p_B, maka T(t) = (x0 + y0) + (b' - a')t meningkat seiring kenaikan unit barang A (murah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh interval t &isin; [t_min, t_max], cukup evaluasi x(t) + y(t) di kedua ujung t_min dan t_max; tidak perlu menghitung nilai tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 5x + 2y = 40 (buku Rp15.000, pena Rp6.000), solusi positif (2, 15), (4, 10), (6, 5). Total barang terbanyak adalah 2 + 15 = 17 unit (maksimalkan pena murah); tersedikit adalah 6 + 5 = 11 unit (maksimalkan buku mahal). Latihan: tentukan jumlah barang maksimum dan minimum untuk 7x + 11y = 132 dengan x, y &ge; 0.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tujuan hanya mengoptimalkan total unit x + y; optimasi keuntungan berbeda menggunakan fungsi objektif baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis parameter Bab 6C dan Bab 9C ke keputusan praktis. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan jumlah barang maksimum selalu didapat dengan membagi anggaran dengan harga termurah saja, lupa bahwa sisa mungkin tak terbagi habis.</p>
  </details>
  <details>
  <summary><h3>D. Soal pembelian dengan kendala stok atau perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan batas stok toko (x &le; S_A) atau syarat 'jumlah A lebih banyak dari B' (x &gt; y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan semua kendala cerita sebagai irisan pertidaksamaan atas t.</p>
  <h4>Poin bahasan</h4><ul><li>Batas stok toko: 0 &le; x &le; stok_A dan 0 &le; y &le; stok_B.</li><li>Syarat lebih banyak: 'A lebih banyak dari B' berarti x &gt; y &hArr; x &ge; y + 1.</li><li>Syarat 'tidak kurang dari': x &ge; y.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa kalimat akhir apakah solusi menjadi unik (hanya 1 nilai t tersisa) setelah seluruh kendala diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan setiap kendala soal cerita dalam daftar bernomor sebelum menghitung irisan t.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membeli kaus Rp40.000 dan topi Rp25.000 seharga tepat Rp295.000, dengan stok topi maksimal 6 dan kaus lebih banyak dari topi. Bagi Rp5.000: 8x + 5y = 59. Solusi umum (3 + 5t, 7 - 8t). Syarat x, y &ge; 0 &rArr; t = 0: (3, 7). Cek x &gt; y: 3 &gt; 7 salah! Cek t = 1: (8, -1) gagal y &ge; 0. Tidak ada solusi memenuhi semua syarat. Latihan: ubah anggaran menjadi Rp320.000 dan cek solusi yang memenuhi x &gt; y dan y &le; 6.</p>
  <h4>Batas Cakupan</h4><p>Jika jawaban akhir kosong karena kendala bertentangan, wajib jelaskan kendala mana yang saling meniadakan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9A dan Bab 9B dalam konteks nyata. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan 'lebih banyak' sebagai &ge; alih-alih &gt; tegas.</p>
  </details>
  <details>
  <summary><h3>E. Menulis kesimpulan verbal yang menjawab pertanyaan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil matematis (x, y) diterjemahkan kembali menjadi kalimat utuh bersatuan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis laporan jawaban singkat yang tidak salah menukar label barang A dan barang B.</p>
  <h4>Poin bahasan</h4><ul><li>Selalu cek ulang definisi x dan y di awal sebelum menulis kesimpulan.</li><li>Sertakan verifikasi uang dalam kalimat penutup (misal 6&middot;15.000 + 5&middot;6.000 = 120.000).</li><li>Jangan lupa mengembalikan skala ribuan yang disederhanakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format penutup: "Jadi, kombinasi yang mungkin adalah x unit [barang A] dan y unit [barang B], dengan total biaya Rp[cek]."</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan angka yang diucapkan pada kesimpulan terhadap teks soal asli satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada soal buku Rp15.000 dan pena Rp6.000, jawaban bukan sekadar 't = 3 atau (6, 5)', melainkan '6 buku (Rp90.000) dan 5 pena (Rp30.000), total Rp120.000 dan 11 unit'. Latihan: periksa apakah jawaban '5 buku dan 2 pena' memenuhi syarat total Rp120.000.</p>
  <h4>Batas Cakupan</h4><p>Menjaga standar komunikasi akademik untuk soal terapan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh siklus pemodelan sebelum masuk ke bab pencacahan Bab 16. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menjawab dalam satuan 't = 2' tanpa menerjemahkannya kembali ke jumlah barang nyata.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir banyak solusi sah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjawab pertanyaan tanpa mendaftar satu per satu: berapa banyak solusi tak negatif atau dalam rentang tertentu yang dimiliki ax + by = c, serta taksiran cepatnya c/(ab/d).</p>
  <details>
  <summary><h3>A. Rumus eksak cacah solusi dari rentang t</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kardinalitas interval bilangan bulat [t_min, t_max] secara tepat tanpa off-by-one.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak solusi pada interval apa pun dalam satu langkah aritmetika.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus kardinalitas: max(0, t_max - t_min + 1).</li><li>Alasan tanda +1: kedua ujung t_min dan t_max ikut dihitung.</li><li>Hasil otomatis 0 bila t_min &gt; t_max.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya bilangan bulat pada [L, U] (dengan L, U &isin; Z) adalah N = U - L + 1 bila L &le; U, dan N = 0 bila L &gt; U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah mendapat interval parametrik t_min &le; t &le; t_max, kurangkan ujung atas dengan ujung bawah lalu tambah 1. Jangan lupa nilai max(0, ...) bila selisih negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika -3 &le; t &le; 4, banyak solusi = 4 - (-3) + 1 = 8 (bukan 7!). Cek daftar: {-3, -2, -1, 0, 1, 2, 3, 4} memang 8 elemen. Latihan: hitung banyak bilangan bulat pada [-5, 12] dan [4, 3].</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya berlaku jika parameter t memiliki langkah 1 (semua t bulat sah).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh rumus taksiran dan pencacahan cepat pada Subbab 16B&ndash;16E. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung U - L tanpa +1 sehingga selalu kurang satu solusi.</p>
  </details>
  <details>
  <summary><h3>B. Taksiran cepat banyak solusi tak negatif c / (a'b'd)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jumlah solusi tak negatif ax + by = c hampir selalu sama dengan floor(c / KPK(a, b)) atau ditambah 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir jumlah solusi persamaan berangka besar dalam hitungan detik tanpa menjalankan Euclid.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk bentuk primitif a'x + b'y = c' (a', b' &gt; 0): panjang interval real t adalah c' / (a'b').</li><li>Teorema batas ketat: N &isin; {floor(c'/(a'b')), floor(c'/(a'b')) + 1}.</li><li>Kapan nilai tepatnya adalah floor + 1 (misal jika a'b' | c').</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Taksiran untuk d | c: N &approx; c / KPK(a, b) = c' / (a'b'). Lebih tepat lagi: N = floor(y0/a') - ceil(-x0/b') + 1 selalu berada di antara floor(c'/(a'b')) dan floor(c'/(a'b')) + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti singkat: y0/a' - (-x0/b') = (b'y0 + a'x0)/(a'b') = c'/(a'b'). Panjang interval real L_real = c'/(a'b'), sehingga banyak titik bulat di dalamnya selalu floor(L_real) atau floor(L_real) + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berapa banyak solusi tak negatif 3x + 5y = 1000? KPK(3, 5) = 15, c/(ab) = 1000/15 = 66,67. Maka jumlah solusi pasti 66 atau 67! Cek eksak: (x, y) = (5t, 200 - 3t), 0 &le; t &le; floor(200/3) = 66 &rArr; tepat 67 solusi! Latihan: taksir lalu hitung eksak banyak solusi tak negatif 4x + 7y = 500.</p>
  <h4>Batas Cakupan</h4><p>Taksiran ini berlaku khusus untuk solusi tak negatif a, b &gt; 0; untuk solusi positif tegas, kurangkan 1 bila a | c atau b | c.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan panjang geometri garis kuadran pertama dengan aritmetika parametrik. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap N selalu persis sama dengan round(c'/(a'b')) tanpa memeriksa ujung interval.</p>
  </details>
  <details>
  <summary><h3>C. Kapan banyak solusi tepat sama dengan floor(c'/(a'b')) + 1</h3></summary>
  <p><strong>Catatan:</strong> Membedakan selisih +0 dan +1 menggunakan nilai residu c' modulo a' dan b'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah eksak tanpa ragu menggunakan nilai c' = a'x0 + b'y0 dengan 0 &le; x0 &lt; b'.</p>
  <h4>Poin bahasan</h4><ul><li>Tetapkan wakil kanonis 0 &le; x0 &lt; b'.</li><li>Syarat solusi tak negatif ada: y0 &ge; 0.</li><li>Jumlah eksak: N = floor(y0 / a') + 1 (atau 0 jika y0 &lt; 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika 0 &le; x0 &lt; b' memenuhi a'x0 &equiv; c' (mod b'), maka t_min = 0 dan t_max = floor((c' - a'x0)/(a'b')). Jadi N = max(0, floor((c' - a'x0)/(a'b')) + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan: rumus ini memberi tahu eksak +0 atau +1 dibanding c'/(a'b') karena a'x0 adalah sisa yang menggeser ujung kiri ke titik bulat 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 1000. Wakil 0 &le; x0 &lt; 5: 3x0 &equiv; 1000 &equiv; 0 (mod 5) &rArr; x0 = 0. Maka N = floor((1000 - 0)/15) + 1 = 66 + 1 = 67. Cek 3x + 5y = 23: 3x0 &equiv; 3 (mod 5) &rArr; x0 = 1, (23 - 3)/15 = 1,33 &rArr; floor(1,33) + 1 = 2 solusi: (1, 4) dan (6, 1). Latihan: gunakan rumus eksak untuk 5x + 7y = 1000.</p>
  <h4>Batas Cakupan</h4><p>Tetap memerlukan pencarian wakil terkecil x0 mod b', yang sangat cepat bila b' kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode tercepat untuk soal pilihan ganda dan verifikasi olimpiade. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Mengira y0 &lt; 0 masih menghasilkan floor(y0/a') + 1 = 0 padahal untuk y0 = -6, a' = 3 menghasilkan -1.</p>
  </details>
  <details>
  <summary><h3>D. Taksiran solusi pada persegi panjang berbatas</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan banyak titik kisi garis a'x + b'y = c' yang jatuh di dalam kotak [L_x, U_x] &times; [L_y, U_y].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang proyeksi segmen garis terpotong kotak lalu membaginya dengan b' atau a'.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung irisan real [x_min, x_max] dari segmen garis di dalam kotak.</li><li>Panjang proyeksi horizontal &Delta;x = x_max - x_min.</li><li>Taksiran jumlah titik kisi: &Delta;x / b' (&plusmn;1).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena jarak horizontal antar dua solusi berurutan tepat b', banyaknya titik kisi dalam segmen berproyeksi &Delta;x berada di antara floor(&Delta;x/b') dan floor(&Delta;x/b') + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) temukan batas horizontal dari [L_x, U_x]; (2) ubah batas y menjadi batas horizontal [(c' - b'U_y)/a', (c' - b'L_y)/a']; (3) ambil irisan &Delta;x; (4) bagi dengan b'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 2x + 3y = 100 di dalam kotak [0, 30] &times; [0, 30]. Dari x: [0, 30]. Dari y: 0 &le; (100 - 2x)/3 &le; 30 &rArr; 5 &le; x &le; 50. Irisan: [5, 30], &Delta;x = 25. Taksiran: 25/3 = 8,33 (jadi 8 atau 9 solusi). Latihan: cek eksak berapa banyak solusi 2x + 3y = 100 di dalam kotak tersebut.</p>
  <h4>Batas Cakupan</h4><p>Taksiran berlaku untuk verifikasi kewajaran; bila ditanya angka eksak, tetap hitung irisan parameter t (Bab 9A).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk mendeteksi kesalahan hitung ekstrem dalam soal rentang. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Membagi &Delta;x dengan b asli alih-alih b' = b/d.</p>
  </details>
  <details>
  <summary><h3>E. Pertumbuhan kuadratik banyak solusi tiga peubah</h3></summary>
  <p><strong>Catatan:</strong> Pengantar orde besaran banyak solusi tak negatif ax + by + cz = n saat n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara intuitif mengapa cacah solusi tiga peubah tumbuh proporsional terhadap n^2.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan dimensi: 2 peubah &sim; O(n) (panjang garis), 3 peubah &sim; O(n^2) (luas segitiga).</li><li>Taksiran asimtotik Popoviciu / Ehrhart: N(n) &approx; n^2 / (2abc) untuk koefisien koprima berpasangan.</li><li>Penggunaan praktis: mengecek kewajaran angka jawaban soal tiga peubah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b, c &gt; 0 saling koprima berpasangan dan n besar: N_3(a, b, c; n) ~ n^2 / (2abc).</p>
  <h4>Rumus &amp; prosedur</h4><p>Intuisi geometris: luas segitiga di oktan pertama dengan titik potong sumbu n/a, n/b, n/c menghasilkan volume/luas terproyeksi berorde n^2 / (2abc).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 1x + 2y + 5z = 100 (koprima berpasangan), taksiran utama adalah 100^2 / (2&middot;1&middot;2&middot;5) = 10000 / 20 = 500 solusi (nilai eksaknya sedikit di atas 500 karena suku koreksi linier dan konstan). Latihan: hitung taksiran orde besar untuk x + 2y + 3z = 60 dan bandingkan dengan perhitungan eksak.</p>
  <h4>Batas Cakupan</h4><p>Teori polinomial kuasi-Ehrhart lengkap dan perhitungan suku koreksi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis pencacahan dengan perspektif asimtotik yang kaya. Sumber: Ram&iacute;rez Alfons&iacute;n (2005); Rosen (2011) §3.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap banyak solusi tiga peubah tumbuh linear seperti dua peubah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Diophantine dan kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jembatan eksplisit menuju Buku 07: kesetaraan ax + by = c dengan ax &equiv; c (mod b), peran invers modulo, serta kaitan sistem dua kongruensi dengan persamaan Diophantine linear.</p>
  <details>
  <summary><h3>A. Kesetaraan langsung ax + by = c dan ax &equiv; c (mod b)</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian bahwa definisi keterbagian b | (c - ax) persis menyatukan dua cabang bahasa teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan soal kongruensi linear ke Diophantine linear dan sebaliknya tanpa kehilangan satu solusi pun.</p>
  <h4>Poin bahasan</h4><ul><li>a&middot;x &equiv; c (mod b) &hArr; terdapat y &isin; Z sehingga c - ax = by &hArr; ax + by = c.</li><li>Jumlah solusi kongruensi mod b adalah tepat d = FPB(a, b) bila d | c.</li><li>Satu kelas sisa x mod b' memuat tepat d kelas sisa berbeda mod b.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika b &gt; 0 dan d = FPB(a, b) | c, solusi kongruensi ax &equiv; c (mod b) terdiri dari d solusi tak kongruen modulo b: x0 + k&middot;(b/d) untuk k = 0, 1, ..., d - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengubah solusi Diophantine (x0 + b't, y0 - a't) menjadi solusi kongruensi mod b, ambil t = 0, 1, ..., d - 1 lalu reduksi masing-masing x mod b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6x &equiv; 10 (mod 14) &hArr; 6x + 14y = 10. d = FPB(6, 14) = 2, reduksi 3x + 7y = 5 &rArr; x = 4 + 7t. Ambil t = 0, 1: x &equiv; 4 (mod 14) dan x &equiv; 11 (mod 14). Cek: 6(4)=24&equiv;10, 6(11)=66&equiv;10 (mod 14). Latihan: temukan seluruh solusi tak kongruen dari 12x &equiv; 18 (mod 30) menggunakan Diophantine.</p>
  <h4>Batas Cakupan</h4><p>Teori kongruensi derajat tinggi (kuadrat/polinomial) merupakan ranah Buku 07&ndash;08 dan Buku 17&ndash;19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung Bab 4C dan Bab 6D ke struktur formal kongruensi. Sumber: Rosen (2011) §4.1&ndash;§4.3; Burton (2011) §4.4.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya satu solusi x &equiv; 4 (mod 14) dan melupakan d - 1 solusi tak kongruen sisanya.</p>
  </details>
  <details>
  <summary><h3>B. Mencari invers modulo dengan algoritma Euclid diperluas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan invers modulo a^{-1} mod m sebagai kasus khusus persamaan Diophantine ax + my = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung invers modulo untuk modulus prima maupun komposit yang koprima dengan a.</p>
  <h4>Poin bahasan</h4><ul><li>a memiliki invers modulo m jika dan hanya jika FPB(a, m) = 1.</li><li>Jika ax + my = 1, maka x mod m adalah invers dari a.</li><li>Normalisasi invers agar berada pada rentang [1, m - 1].</li></ul>
  <h4>Definisi &amp; notasi</h4><p>a&middot;x &equiv; 1 (mod m) &hArr; a&middot;x + m&middot;y = 1. Jika x &lt; 0 dari Euclid, tambahkan kelipatan m hingga 0 &lt; x &lt; m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel Euclid diperluas untuk (m, a). Baca koefisien di depan a, lalu ambil nilai mod m positif sebagai a^{-1} mod m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari invers 17 mod 43. 43 = 2&middot;17 + 9; 17 = 1&middot;9 + 8; 9 = 1&middot;8 + 1. Substitusi mundur: 1 = 9 - (17 - 9) = 2&middot;9 - 17 = 2(43 - 2&middot;17) - 17 = 2&middot;43 - 5&middot;17. Jadi x = -5 &equiv; 38 (mod 43). Cek: 17&middot;38 = 646 = 15&middot;43 + 1 &equiv; 1 (mod 43). Latihan: cari 23^{-1} mod 60.</p>
  <h4>Batas Cakupan</h4><p>Penerapan invers modulo pada kriptografi RSA dibahas pada cabang Kriptografi/Buku khusus.</p>
  <h4>Keterkaitan</h4><p>Merupakan jembatan terpenting antara teori bilangan dasar dan komputasi modern. Sumber: Rosen (2011) §4.1&ndash;§4.3; Burton (2011) §4.4.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jawaban invers modulo sebagai bilangan negatif atau tidak memeriksa FPB(a, m) = 1.</p>
  </details>
  <details>
  <summary><h3>C. Sistem dua kongruensi dan Diophantine</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan x &equiv; r1 (mod m1) dan x &equiv; r2 (mod m2) tanpa menghafal rumus CRT dengan menyusun persamaan m1&middot;u - m2&middot;v = r2 - r1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem dua kongruensi baik saat modulus koprima maupun tidak koprima.</p>
  <h4>Poin bahasan</h4><ul><li>Ubah x = r1 + m1&middot;u = r2 + m2&middot;v menjadi m1&middot;u - m2&middot;v = r2 - r1.</li><li>Syarat konsistensi otomatis terdeteksi: FPB(m1, m2) | (r2 - r1).</li><li>Solusi akhir berbentuk satu kelas residu modulo KPK(m1, m2).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika FPB(m1, m2) | (r2 - r1), maka seluruh solusi kongruensi memiliki bentuk x &equiv; x0 (mod KPK(m1, m2)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara ini bekerja seragam meskipun m1 dan m2 tidak koprima (kasus CRT diperumum)! Setelah mendapat u = u0 + (m2/d)t, substitusi ke x = r1 + m1&middot;u untuk memperoleh modulus KPK(m1, m2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x &equiv; 2 (mod 6) dan x &equiv; 5 (mod 9). Tulis 6u - 9v = 3. d = FPB(6, 9) = 3, 3 | 3 (konsisten!). Reduksi: 2u - 3v = 1 &rArr; u = 2 + 3t. Substitusi: x = 2 + 6(2 + 3t) = 14 + 18t &rArr; x &equiv; 14 (mod 18). Cek: 14 mod 6 = 2, 14 mod 9 = 5. Latihan: selesaikan x &equiv; 3 (mod 8) dan x &equiv; 7 (mod 12).</p>
  <h4>Batas Cakupan</h4><p>Sistem lebih dari dua kongruensi tetap dapat diselesaikan berantai, namun teori lengkapnya adalah ranah Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan betapa kuatnya alat Diophantine linear sebagai pengganti hafalan CRT dua modulus. Sumber: Rosen (2011) §4.1&ndash;§4.3; Burton (2011) §4.4.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggunakan modulus m1&middot;m2 = 54 alih-alih KPK(6, 9) = 18 sehingga tidak menangkap x = 14.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan kongruensi dengan solusi dua peubah</h3></summary>
  <p><strong>Catatan:</strong> Memakai substitusi balik saat salah satu solusi Diophantine diberi syarat kongruensi tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan kendala sisa pembagian pada variabel x dan y secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi x = x0 + b't ke syarat x &equiv; r (mod m).</li><li>Reduksi menjadi satu persamaan Diophantine atau kongruensi atas t.</li><li>Penggabungan kembali ke pasangan (x, y).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat x &equiv; r (mod m) menjadi b't &equiv; r - x0 (mod m), yang memiliki solusi jika dan hanya jika FPB(b', m) | (r - x0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan syarat atas t terlebih dahulu, baru tulis t = t0 + m'k dan substitusikan ke (x(t), y(t)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3x + 5y = 100 dengan x &equiv; 2 (mod 7). Solusi umum: x = 5t, y = 20 - 3t. Syarat: 5t &equiv; 2 (mod 7) &rArr; 5t &equiv; 9 &equiv; 16 &equiv; 23 &equiv; 30 &rArr; t &equiv; 6 (mod 7). Jadi t = 6 + 7k. Cek k = 0: t = 6 &rArr; x = 30, y = 2; cek 30 mod 7 = 2 dan 90 + 10 = 100. Latihan: tambahkan syarat y &equiv; 1 (mod 4) pada 2x + 3y = 50.</p>
  <h4>Batas Cakupan</h4><p>Hanya satu lapis syarat tambahan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi jembatan antara Bab 9D dan teori kongruensi. Sumber: Rosen (2011) §4.1&ndash;§4.3; Burton (2011) §4.4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor FPB(b', m) saat menguji keterpecahan kongruensi atas t.</p>
  </details>
  <details>
  <summary><h3>E. Peta lanjut ke Buku 07 dan Buku 21</h3></summary>
  <p><strong>Catatan:</strong> Penjelasan mengenai konsep mana yang diteruskan ke teori kongruensi dan mana yang beralih ke Diophantine kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi strategis buku ini dalam rangkaian Teori Bilangan secara utuh.</p>
  <h4>Poin bahasan</h4><ul><li>Menuju Buku 07: sistem kongruensi linear banyak modulus dan CRT umum.</li><li>Menuju Buku 21: persamaan Pythagoras x^2 + y^2 = z^2 yang juga punya parametrisasi bulat.</li><li>Menuju Buku 22&ndash;23: jumlah kuadrat dan metode turun tak hingga.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Transisi metodologis: dari struktur aditif (linear) ax + by = c menuju struktur multiplikatif (kongruensi) dan struktur kuadrat (norma).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buku ini sebagai rujukan cek cepat setiap kali sebuah langkah di buku lanjut membutuhkan penyelesaian identitas Bezout atau parametrisasi linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan transisi: pada Buku 21, solusi tripel Pythagoras primitif (m^2 - n^2, 2mn, m^2 + n^2) masih memanfaatkan syarat FPB(m, n) = 1 dari buku ini. Latihan: tinjau kembali satu soal dari Buku 07 dan selesaikan ulang sepenuhnya dengan metode Diophantine linear.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian dari Buku 07 maupun Buku 21.</p>
  <h4>Keterkaitan</h4><p>Memberi penutup teoretis sebelum bab studi kasus akhir (Bab 18). Sumber: Rosen (2011) §4.1&ndash;§4.3; Burton (2011) §4.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode parametrisasi linear tidak terpakai lagi di cabang teori bilangan lanjut.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus pembagian beban angkut dua kendaraan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mengintegrasikan seluruh konsep buku dalam satu proyek pemodelan lengkap: membagi beban angkut tepat menggunakan dua jenis kendaraan (truk dan pikap), lengkap dengan batas muatan, kuota armada, perbandingan biaya, dan audit akhir.</p>
  <details>
  <summary><h3>A. Perumusan masalah dan parameter kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kapasitas angkut, total beban, batas jumlah unit armada, dan asumsi operasional tanpa sisa muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kasus logistik dua kendaraan ke dalam persamaan Diophantine linear bersyarat penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Truk besar berkapasitas 7 ton, pikap berkapasitas 3 ton, total beban tepat 100 ton.</li><li>Kendala armada: x, y &isin; Z_{&ge;0}, maksimal 12 truk (x &le; 12), maksimal 25 pikap (y &le; 25).</li><li>Asumsi muatan tidak dipecah (wajib penuh per ritase/unit).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model: 7x + 3y = 100 dengan 0 &le; x &le; 12 dan 0 &le; y &le; 25, x, y &isin; Z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal: identifikasi koefisien (7, 3), konstanta target (100), dan seluruh batas domain. Pastikan satuan seluruh besaran seragam (ton).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh data kasus: d = FPB(7, 3) = 1 | 100 sehingga solusi Z^2 pasti ada. Sebagai cek kewajaran awal, kapasitas maksimum armada 12&middot;7 + 25&middot;3 = 84 + 75 = 159 ton &ge; 100 ton, jadi kasus layak dianalisis. Latihan: rumuskan model serupa bila kapasitas truk 8 ton, pikap 5 ton, total 130 ton.</p>
  <h4>Batas Cakupan</h4><p>Model bersifat deterministik dan tidak memperhitungkan jadwal jalan, waktu tempuh, atau muatan berdimensi volume.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kerangka pemodelan Bab 1, Bab 2, dan Bab 15. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7 &amp; §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cek kapasitas maksimum armada sebelum menjalankan Euclid.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian parametrik dan tabel verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menemukan solusi khusus 7x + 3y = 100 dengan kongruensi mod 3, menulis bentuk parametrik, dan memverifikasi tiga uji Bab 11D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan seluruh solusi umum dan memastikan kelengkapan parametrisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Reduksi mod 3: x &equiv; 1 (mod 3) &rArr; x0 = 1.</li><li>Substitusi balik: 3y = 100 - 7 = 93 &rArr; y0 = 31.</li><li>Solusi umum: x = 1 + 3t, y = 31 - 7t untuk t &isin; Z.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan solusi Z^2: S = {(1 + 3t, 31 - 7t) : t &isin; Z}. Cek homogen: 7(3) + 3(-7) = 0 dan FPB(3, -7) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji t = 0: 7(1) + 3(31) = 7 + 93 = 100. Uji t = 1: (4, 24), 28 + 72 = 100. Uji FPB(3, -7) = 1. Ketiga uji lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pergeseran sampel: t = 0 memberi (1, 31); t = 1 memberi (4, 24); t = 2 memberi (7, 17); t = 3 memberi (10, 10); t = 4 memberi (13, 3). Latihan: lakukan hal yang sama untuk model cadangan 8x + 5y = 130.</p>
  <h4>Batas Cakupan</h4><p>Solusi masih tanpa batasan kuota armada; penyaringan dilakukan pada Subbab 18C.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 4C, Bab 5, dan protokol Bab 11D. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7 &amp; §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis x = 1 + 3t, y = 31 + 7t karena lupa arah pengurangan pada y.</p>
  </details>
  <details>
  <summary><h3>C. Penyaringan dengan kendala armada dan total ritase</h3></summary>
  <p><strong>Catatan:</strong> Mengiris semua pertidaksamaan 0 &le; x &le; 12 dan 0 &le; y &le; 25 untuk menemukan daftar opsi pengiriman sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring parameter t secara presisi dan menyajikan seluruh opsi sah dalam tabel rapi.</p>
  <h4>Poin bahasan</h4><ul><li>Dari 0 &le; 1 + 3t &le; 12: -1/3 &le; t &le; 11/3 &rArr; 0 &le; t &le; 3.</li><li>Dari 0 &le; 31 - 7t &le; 25: 6/7 &le; t &le; 31/7 &rArr; 1 &le; t &le; 4.</li><li>Irisan: t &isin; {1, 2, 3} (3 opsi pengiriman sah).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar opsi sah: t = 1: (4 truk, 24 pikap, 28 ritase); t = 2: (7 truk, 17 pikap, 24 ritase); t = 3: (10 truk, 10 pikap, 20 ritase).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan: t = 0 (1, 31) gugur karena melanggar y &le; 25; t = 4 (13, 3) gugur karena melanggar x &le; 12. Total solusi sah tepat 3 kombinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh cek kapasitas total: t = 1: 28+72=100; t = 2: 49+51=100; t = 3: 70+30=100. Latihan: tambahkan kendala tambahan 'total ritase x + y &le; 25' dan lihat opsi mana yang tersisa.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kendala waktu tunggu bongkar-muat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8A dan Bab 9A secara utuh. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7 &amp; §4.2.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan t = 0 atau t = 4 karena lupa memeriksa kedua ujung atas x &le; 12 dan y &le; 25.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi biaya sewa dan keputusan akhir</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total biaya untuk setiap opsi sah guna memilih kombinasi pengiriman paling ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan solusi Diophantine dengan pengambilan keputusan kuantitatif berbasis biaya.</p>
  <h4>Poin bahasan</h4><ul><li>Misalkan biaya sewa truk Rp700.000/rit dan pikap Rp350.000/rit.</li><li>Rumus fungsi biaya: C(t) = 700.000&middot;(1 + 3t) + 350.000&middot;(31 - 7t) = 11.550.000 - 350.000t.</li><li>Karena koefisien t negatif, biaya minimum dicapai pada t terbesar yang sah (t = 3).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan biaya: t = 1: 4(700)+24(350) = Rp11.200.000; t = 2: 7(700)+17(350) = Rp10.850.000; t = 3: 10(700)+10(350) = Rp10.500.000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi biaya ke rumus parametrik langsung menunjukkan gradien biaya -Rp350.000 per kenaikan 1 langkah t, sehingga keputusan optimal terbukti analitis dan numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan akhir: gunakan 10 ritase truk dan 10 ritase pikap (total 20 ritase, 100 ton tepat, biaya Rp10.500.000). Latihan: bagaimana keputusan berubah jika biaya truk naik menjadi Rp850.000/rit sementara pikap tetap Rp350.000/rit?</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas biaya tingkat lanjut (program linear kontinu) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus dengan nilai guna praktis bagi pembaca umum maupun mahasiswa. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7 &amp; §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira opsi dengan total ritase terkecil selalu paling murah tanpa menghitung gradien biaya relatif per ton.</p>
  </details>
  <details>
  <summary><h3>E. Audit akhir dan variasi masalah lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa penutup studi kasus serta ide pengembangan untuk tiga jenis kendaraan atau target beban baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit seluruh alur pemodelan sendiri dan mengembangkan kasus baru secara mandiri.</p>
  <h4>Poin bahasan</h4><ul><li>Uji ulang 3 syarat: bulat, batas kuota, dan total beban = 100 ton.</li><li>Perubahan target menjadi 101 ton: solusi (x, y) langsung bergeser sebesar Bezout (s, t) = (-2, 5)? Cek 7(-2)+3(5)=1.</li><li>Pengayaan: menambah kendaraan ketiga (tronton 12 ton) &rarr; 7x + 3y + 12z = 100.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran target +1 ton: (10, 10) + (-2, 5) = (8, 15). Cek: 7(8) + 3(15) = 56 + 45 = 101 ton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teknik Bab 6E untuk menjawab pertanyaan 'bagaimana jika target naik 1 ton?' tanpa mengulang algoritma Euclid dari awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh variasi: untuk 101 ton dengan kuota sama, solusi (8, 15) memenuhi 0 &le; 8 &le; 12 dan 0 &le; 15 &le; 25 sehingga langsung sah! Latihan: selidiki seluruh solusi sah untuk 101 ton, dan susun daftar 3 variasi soal serupa untuk evaluasi akhir buku.</p>
  <h4>Batas Cakupan</h4><p>Menandai selesainya seluruh cakupan Buku 20 dan kesiapan melangkah ke Buku 21 (Tripel Pythagoras).</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan keterpaduan teori, verifikasi, dan aplikasi di seluruh 18 bab buku. Sumber: Burton (2011) §2.5; Rosen (2011) §3.7 &amp; §4.2.</p>
  <h4>Kesalahan umum</h4><p>Mengulang seluruh algoritma dari awal padahal hanya terjadi perubahan target c sebesar +1.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). New York: McGraw-Hill. ISBN 978-0-07-338314-9. Khususnya §2.3&ndash;§2.5 (<em>The Euclidean Algorithm</em> dan <em>The Diophantine Equation ax + by = c</em>) serta §4.4.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). New York: John Wiley &amp; Sons. ISBN 978-0-471-62546-9. Khususnya §1.2 dan §5.1 (<em>Linear Diophantine Equations</em>).</li>
<li>Ram&iacute;rez Alfons&iacute;n, J. L. (2005). <em>The Diophantine Frobenius Problem</em> (Oxford Lecture Series in Mathematics and Its Applications, Vol. 30). Oxford: Oxford University Press. ISBN 978-0-19-856820-9.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Boston: Addison-Wesley / Pearson. ISBN 978-0-321-50031-1. Khususnya §3.4 (<em>The Euclidean Algorithm</em>), §3.7 (<em>Linear Diophantine Equations</em>), serta §4.1&ndash;§4.3 (<em>Congruences &amp; CRT</em>).</li>
</ol>
