<h1>Teori Kode Aljabar: Kode Linear, Kode Siklik, dan Koreksi Kesalahan</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Buku &quot;Teori Kode Aljabar: Kode Linear, Kode Siklik, dan Koreksi Kesalahan&quot; (Bidang Matematika, Cabang Aljabar, Rumpun 07. Terapan &amp; Komputasi) menguraikan fondasi aljabar dan kombinatorial kode koreksi kesalahan dalam 19 bab (97 subbab): alfabet berhingga dan kata kode, parameter kode blok, bobot dan jarak Hamming, deteksi serta koreksi error dari jarak minimum, kode linear sebagai subruang, matriks generator G dan encoding, bentuk sistematik, matriks pemeriksa paritas H, syndrome sebagai kelas error, coset dan decoding, batas packing Hamming, kode Hamming biner, dual code dan ortogonalitas, pergeseran siklik dan gelanggang kuosien polinomial, generator polynomial kode siklik, check polynomial dan akar, encoding/decoding kode siklik, kode Generalized Reed-Solomon (GRS) sebagai pembanding MDS, hingga audit batas ruang lingkup kode aljabar. Model kanal probabilistik (BSC, entropi, kapasitas Shannon), kode LDPC/turbo iteratif, dan kode kuantum berada di luar batas buku ini. Buku tetangga pada rumpun yang sama (Buku 35, 36, 37, dan 38) membahas pokok bahasannya masing-masing dan tidak diulang di sini.</p>
<details>
<summary><h2>Bab 1: Alfabet berhingga dan kata kode</h2></summary>
<p><strong>Catatan:</strong> Bab 1 membangun fondasi himpunan alfabet berhingga F_q, ruang ambien F_q^n, keanggotaan kata kode, sifat injektif pemetaan pesan, serta pemisahan tegas teori kode aljabar dari model kanal probabilistik.</p>
<details>
<summary><h3>A. Alfabet simbol dan panjang kata</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan alfabet simbol berhingga F_q berorde q dan vektor kata berpanjang n di ruang ambien F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendefinisikan alfabet simbol F_q, menentukan panjang kata n, dan menghitung kardinalitas ruang ambien F_q^n = q^n.</p>
<h4>Poin bahasan</h4><ul><li>pengertian alfabet simbol berhingga berorde q (biner q = 2, terner q = 3, maupun lapangan prima q = p)</li><li>pengertian kata (word) sebagai tupel terurut sepanjang n atas alfabet A</li><li>perhitungan jumlah seluruh kata yang mungkin di ruang ambien A^n</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alfabet berhingga F_q dengan |F_q| = q, panjang blok n (bilangan bulat positif), kata x = (x_1, x_2, ..., x_n) di F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan ukuran alfabet q = |F_q|.
2. Tentukan panjang blok n.
3. Hitung kardinalitas ruang ambien dengan rumus |F_q^n| = q^n.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Atas alfabet terner F_3 = {0, 1, 2} (q = 3) dengan panjang kata n = 4, ruang ambien F_3^4 memuat |F_3^4| = 3^4 = 81 kata berbeda, misalnya x = (2, 0, 1, 2).<br><strong>Latihan Mandiri:</strong> Atas alfabet F_5 = {0, 1, 2, 3, 4}, hitung banyaknya kata berbeda yang memiliki panjang n = 3! <em>Kunci:</em> |F_5^3| = 5^3 = 125 kata.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas ruang kata berpanjang tetap (block length konstan); kode panjang variabel seperti Huffman berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan himpunan semesta bagi keanggotaan kode pada Subbab 1B. Sumber: Huffman &amp; Pless (2003), Bab 1.1 (Introduction to Codes).</p>
<h4>Kesalahan umum</h4><p>Menghitung banyaknya kata dengan mengalikan q dan n (q * n), bukan memangkatkan q^n.</p>
</details>
<details>
<summary><h3>B. Keanggotaan kata pada C⊆F_q^n</h3></summary>
<p><strong>Catatan:</strong> Membedakan kata ambien sembarang dengan kata kode (codeword) yang tergolong dalam himpunan bagian C dari F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu vektor x di F_q^n merupakan anggota sah dari kode C berdasarkan aturan pembentukannya.</p>
<h4>Poin bahasan</h4><ul><li>definisi kode blok C sebagai himpunan bagian tak kosong dari ruang ambien F_q^n</li><li>syarat keanggotaan berdasarkan aturan paritas atau daftar enumerasi kata kode</li><li>perbedaan kata diterima (received word) di F_q^n dengan kata kode (codeword) di C</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode blok C ⊆ F_q^n, elemen sah c ∈ C (kata kode), dan vektor uji r ∈ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah r memiliki panjang tepat n dan setiap entri r_i ∈ F_q.
2. Periksa apakah r memenuhi aturan keanggotaan C (misalnya jumlah entri mod q sama dengan 0).
3. Simpulkan r ∈ C (sah) atau r ∉ C (bukan kata kode).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan kode paritas genap biner C = {c ∈ F_2^4 : c_1 + c_2 + c_3 + c_4 ≡ 0 (mod 2)}. Kata r_1 = (1, 0, 1, 0) memiliki jumlah 1 + 0 + 1 + 0 = 2 ≡ 0 (mod 2), sehingga r_1 ∈ C. Sementara r_2 = (1, 1, 1, 0) berjumlah 3 ≡ 1 (mod 2), sehingga r_2 ∉ C.<br><strong>Latihan Mandiri:</strong> Diberikan kode jumlah nol C ⊆ F_3^3 dengan aturan c_1 + c_2 + c_3 ≡ 0 (mod 3). Tentukan apakah (2, 2, 1) merupakan anggota C! <em>Kunci:</em> 2 + 2 + 1 = 5 ≡ 2 ≠ 0 (mod 3), sehingga (2, 2, 1) ∉ C.</p>
<h4>Batas Cakupan</h4><p>Fokus pada uji keanggotaan kata langsung; uji memakai matriks pemeriksa paritas H dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A dan menjadi syarat fungsi encoder pada Subbab 1C. Sumber: Ling &amp; Xing (2004), Bab 2.3–2.5 (Block Codes and Membership).</p>
<h4>Kesalahan umum</h4><p>Menganggap semua vektor yang panjangnya n dan berasal dari alfabet F_q otomatis merupakan kata kode sah.</p>
</details>
<details>
<summary><h3>C. Encoder injektif dari pesan</h3></summary>
<p><strong>Catatan:</strong> Memahami encoder sebagai pemetaan injektif (satu-satu) dari ruang pesan M menuju ruang ambien F_q^n dengan citra tepat C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi sifat injektif suatu fungsi encoder E : M → F_q^n sehingga dua pesan berbeda tidak pernah menghasilkan kata kode yang sama.</p>
<h4>Poin bahasan</h4><ul><li>definisi fungsi encoder E : F_q^k → F_q^n dengan Im(E) = C</li><li>kriteria injektif: E(m_1) = E(m_2) ⇒ m_1 = m_2</li><li>konsekuensi bila encoder gagal injektif (ambiguitas pemulihan pesan)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ruang pesan M = F_q^k, fungsi encoder E : M → C ⊆ F_q^n, dan dua pesan berbeda m_1 ≠ m_2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang m_1, m_2 ∈ M dengan asumsi E(m_1) = E(m_2).
2. Bandingkan koordinat pesan pada hasil pemetaan.
3. Jika terbukti m_1 = m_2 maka E injektif; jika ada m_1 ≠ m_2 dengan E(m_1) = E(m_2) maka E tidak injektif.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pertimbangkan pemetaan pengulangan E : F_2^2 → F_2^4 dengan E(a, b) = (a, b, a, b). Jika E(a_1, b_1) = E(a_2, b_2), dua koordinat pertama langsung memberi a_1 = a_2 dan b_1 = b_2, jadi E injektif. Sebaliknya, F(a, b) = (a + b, a + b) mod 2 tidak injektif karena F(1, 0) = (1, 1) = F(0, 1).<br><strong>Latihan Mandiri:</strong> Periksa apakah E : F_3^2 → F_3^3 dengan E(a, b) = (a, b, 2a + b mod 3) bersifat injektif! <em>Kunci:</em> Ya, karena dua koordinat pertama memuat a dan b secara langsung sehingga (a_1, b_1) = (a_2, b_2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada sifat injektif aljabar pemetaan; perancangan encoder linear berbasis matriks dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Mengaitkan himpunan kata kode Subbab 1B dengan perbandingan ukuran ruang pada Subbab 1D. Sumber: Ling &amp; Xing (2004), Bab 4.1 (Encoding Maps).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan syarat injektif sehingga ada dua pesan berbeda yang memetakan ke kata kode identik dan mustahil dibedakan penerima.</p>
</details>
<details>
<summary><h3>D. Ukuran codeword dan ruang pesan</h3></summary>
<p><strong>Catatan:</strong> Menganalisis hubungan kardinalitas antara ruang pesan, ukuran kode M = |C|, ruang ambien q^n, dan laju informasi (code rate).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah bit/simbol redundansi (n - k) serta laju kode R = (log_q M) / n.</p>
<h4>Poin bahasan</h4><ul><li>ketaksamaan dasar |M| = |C| ≤ q^n karena encoder bersifat injektif</li><li>definisi laju kode (information rate) R = (log_q |C|) / n dalam rentang 0 ≤ R ≤ 1</li><li>makna redundansi sebagai selisih panjang kata kode terhadap panjang informasi efektif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran kode M = |C|, panjang blok n, ukuran alfabet q, dan laju kode R = (log_q M) / n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan |C| = |ruang pesan|.
2. Hitung k efektif = log_q |C|.
3. Hitung laju kode R = k_efektif / n dan redundansi r = n - k_efektif.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode pengulangan biner 3 kali (q = 2, n = 3) hanya memuat C = {(0,0,0), (1,1,1)}, sehingga M = 2, k = log_2(2) = 1, laju kode R = 1/3 ≈ 0,333, dan redundansi r = 3 - 1 = 2 bit. Sebagai perbandingan, kode paritas genap C ⊆ F_2^4 memiliki M = 8, k = 3, sehingga R = 3/4 = 0,75.<br><strong>Latihan Mandiri:</strong> Sebuah kode terner (q = 3) memiliki panjang n = 5 dan memuat M = 27 kata kode. Hitung nilai k efektif, laju kode R, dan redundansi r! <em>Kunci:</em> k = log_3(27) = 3; R = 3/5 = 0,60; redundansi r = 5 - 3 = 2 simbol terner.</p>
<h4>Batas Cakupan</h4><p>Hanya mengukur efisiensi ukuran ruang diskrit tanpa mengaitkannya dengan kapasitas kanal Shannon.</p>
<h4>Keterkaitan</h4><p>Menutup perhitungan ukuran ruang pada Subbab 1C dan menyiapkan parameter penuh kode pada Bab 2. Sumber: van Lint (1999), Bab 3.1 (Parameters and Rate).</p>
<h4>Kesalahan umum</h4><p>Membagi M / q^n sebagai laju kode alih-alih (log_q M) / n.</p>
</details>
<details>
<summary><h3>E. Pemisahan code dari model kanal</h3></summary>
<p><strong>Catatan:</strong> Menegaskan batas disiplin antara teori kode aljabar (sifat kombinatorial dan aljabar C di F_q^n) dengan teori informasi kanal probabilistik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pertanyaan aljabar (jarak, koreksi radius t, struktur subruang) dari pertanyaan probabilistik (peluang bit-flip p, kapasitas kanal).</p>
<h4>Poin bahasan</h4><ul><li>objek kajian teori kode aljabar: ruang vektor, jarak Hamming, polinomial, dan batas kombinatorial</li><li>objek di luar cakupan buku ini: kanal simetris biner (BSC) probabilistik, entropi, dan pengkodean sumber</li><li>mengapa jaminan koreksi terburuk (worst-case) tidak bergantung pada peluang error p</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cakupan aljabar (n, M, d, t) dibandingkan cakupan probabilistik (p, kapasitas C_SH, peluang galat blok P_e).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi klaim yang sedang ditinjau.
2. Periksa apakah klaim hanya memakai struktur F_q^n dan jarak Hamming (masuk cakupan Buku 34).
3. Jika klaim memerlukan distribusi peluang p atau hukum Shannon, tandai di luar cakupan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pernyataan 'kode biner [7, 4, 3]_2 mampu mengoreksi pasti setiap pola error berbobot 1' adalah klaim aljabar murni yang sah di Buku 34. Sebaliknya, pernyataan 'pada BSC dengan p = 0,01 peluang gagal dekode adalah 0,00203' memerlukan model peluang binomial dan berada di luar lingkup buku ini.<br><strong>Latihan Mandiri:</strong> Klasifikasikan pernyataan berikut: (a) 'Kardinalitas ruang F_2^5 adalah 32'; (b) 'Kapasitas kanal biner adalah 1 - H(p)'. Mana yang masuk ruang lingkup teori kode aljabar Buku 34? <em>Kunci:</em> Pernyataan (a) masuk ruang lingkup aljabar; pernyataan (b) termasuk teori informasi kanal probabilistik.</p>
<h4>Batas Cakupan</h4><p>Batas tegas agar seluruh 18 bab berikutnya tetap berfokus pada struktur aljabar dan kombinatorial eksak.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantarkan pembahasan parameter formal kode blok di Bab 2. Sumber: Huffman &amp; Pless (2003), Bab 1.1–1.2 (Algebraic vs Probabilistic View).</p>
<h4>Kesalahan umum</h4><p>Mencampurkan parameter peluang error kanal p ke dalam definisi jarak minimum d atau dimensi kode k.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Kode blok dan parameter</h2></summary>
<p><strong>Catatan:</strong> Bab 2 merumuskan tiga parameter utama kode blok (panjang blok n, ukuran kode M, dan jarak minimum d), notasi linear [n, k, d]_q, serta perbandingan dengan kode nonlinear.</p>
<details>
<summary><h3>A. Panjang blok n</h3></summary>
<p><strong>Catatan:</strong> Menetapkan panjang blok n sebagai jumlah koordinat seragam setiap kata kode pada ruang F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi panjang blok n dari daftar kata kode, matriks generator, maupun deskripsi simbolik kode.</p>
<h4>Poin bahasan</h4><ul><li>definisi n sebagai dimensi ruang vektor ambien F_q^n</li><li>keseragaman panjang koordinat pada setiap elemen c ∈ C</li><li>hubungan panjang blok n dengan banyaknya posisi yang rentan mengalami perubahan simbol</li></ul>
<h4>Definisi &amp; notasi</h4><p>Panjang blok n ∈ Z^+, vektor c = (c_1, c_2, ..., c_n) ∈ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang kata kode c ∈ C.
2. Hitung jumlah komponen simbol pada c.
3. Pastikan seluruh kata kode lain di C memiliki panjang yang sama persis.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan kode biner C = {(0,0,0), (1,1,0), (1,0,1), (0,1,1)} ⊆ F_2^3. Setiap kata kode memiliki tepat 3 komponen bit sehingga panjang bloknya adalah n = 3.<br><strong>Latihan Mandiri:</strong> Sebuah kode terner memiliki kata kode (0,1,2,1,0), (1,2,0,2,1), dan (2,0,1,0,2). Berapakah ukuran alfabet q dan panjang blok n kode tersebut? <em>Kunci:</em> q = 3 dan n = 5.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kode blok berpanjang tetap n; tidak membahas kode konvolusional aliran tak terhingga.</p>
<h4>Keterkaitan</h4><p>Melanjutkan panjang kata Bab 1A sebagai parameter pertama dalam notasi (n, M, d)_q. Sumber: Ling &amp; Xing (2004), Bab 2.5 (Block Code Parameters).</p>
<h4>Kesalahan umum</h4><p>Menukar panjang blok n dengan ukuran kode M atau banyaknya koordinat pesan k.</p>
</details>
<details>
<summary><h3>B. Ukuran code M</h3></summary>
<p><strong>Catatan:</strong> Menghitung ukuran kode M = |C| sebagai banyaknya kata kode berbeda yang sah dalam kode blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan M = |C| baik untuk kode umum melalui pencacahan maupun kode linear melalui q^k.</p>
<h4>Poin bahasan</h4><ul><li>definisi M = |C| sebagai kardinalitas himpunan kata kode</li><li>perbedaan M pada kode nonlinear (tidak harus perpangkatan q) vs kode linear (wajib M = q^k)</li><li>penggunaan notasi triple (n, M, d)_q untuk kode blok umum</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ukuran kode M = |C| ∈ Z^+, notasi kode umum (n, M, d)_q.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hapus duplikat jika ada dalam daftar kata.
2. Hitung total elemen unik dalam C sebagai M.
3. Uji apakah M merupakan perpangkatan q (M = q^k untuk suatu bilangan bulat k).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode C = {(0,0,0), (1,1,0), (1,0,1), (0,1,1)} ⊆ F_2^3, terdapat 4 kata kode berbeda sehingga M = |C| = 4 = 2^2 (memenuhi syarat perpangkatan dua).<br><strong>Latihan Mandiri:</strong> Suatu kode biner C ⊆ F_2^4 memuat 5 kata kode unik. Berapakah nilai M dan mungkinkah C merupakan kode linear atas F_2? <em>Kunci:</em> M = 5; tidak mungkin merupakan kode linear karena 5 bukan perpangkatan 2 (2^k).</p>
<h4>Batas Cakupan</h4><p>Fokus pada penentuan ukuran kode M; pembuktian lengkap sifat subruang linear dibahas pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Melengkapi panjang blok n (Subbab 2A) sebelum menghitung jarak minimum pada Subbab 2C. Sumber: Huffman &amp; Pless (2003), Bab 1.3 (Parameters of a Code).</p>
<h4>Kesalahan umum</h4><p>Menganggap ukuran kode selalu sama dengan q^n (ukuran ruang ambien) padahal C umumnya merupakan himpunan bagian sejati.</p>
</details>
<details>
<summary><h3>C. Jarak minimum d</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan jarak minimum d(C) sebagai jarak Hamming terkecil di antara dua kata kode yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung d(C) secara tepat melalui pemeriksaan semua pasangan berbeda pada kode kecil maupun bobot nonnol pada kode linear.</p>
<h4>Poin bahasan</h4><ul><li>definisi formal d(C) = min { d_H(x, y) : x, y ∈ C, x ≠ y }</li><li>perhitungan jumlah pasangan berbeda C(M, 2) = M(M - 1)/2 untuk enumerasi kode umum</li><li>syarat M ≥ 2 agar jarak minimum terdefinisi secara bermakna</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak minimum d = d_min(C), jumlah posisi berbeda d_H(x, y).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh pasangan (x, y) dengan x ≠ y di C.
2. Hitung banyaknya koordinat di mana x_i ≠ y_i.
3. Ambil nilai terkecil dari seluruh jarak pasangan tersebut sebagai d(C).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada C = {(0,0,0), (1,1,0), (1,0,1), (0,1,1)}, terdapat C(4, 2) = 6 pasangan berbeda: jarak (000,110) = 2, (000,101) = 2, (000,011) = 2, (110,101) = 2, (110,011) = 2, dan (101,011) = 2. Nilai terkecilnya adalah d_min = 2.<br><strong>Latihan Mandiri:</strong> Hitung jarak minimum kode C = {(0,0,0,0), (1,1,1,0), (0,0,1,1)} ⊆ F_2^4! <em>Kunci:</em> d(0000,1110) = 3, d(0000,0011) = 2, d(1110,0011) = 3, sehingga d_min = 2.</p>
<h4>Batas Cakupan</h4><p>Perhitungan penuh pasangan dibatasi untuk kode kecil; sifat jarak sama dengan bobot minimum untuk kode linear diperdalam pada Bab 3 dan 5.</p>
<h4>Keterkaitan</h4><p>Menyatukan parameter n, M, dan d ke notasi kode linear pada Subbab 2D. Sumber: Ling &amp; Xing (2004), Bab 2.5 (Minimum Distance of a Code).</p>
<h4>Kesalahan umum</h4><p>Memasukkan pasangan identik (x, x) sehingga jarak minimum keliru terhitung sebagai 0.</p>
</details>
<details>
<summary><h3>D. Parameter linear [n,k,d]_q</h3></summary>
<p><strong>Catatan:</strong> Membedakan notasi kurung siku [n, k, d]_q khusus kode linear dengan notasi kurung biasa (n, M, d)_q untuk kode blok umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan parameter [n, k, d]_q menjadi panjang blok, dimensi, ukuran M = q^k, dan jarak minimum.</p>
<h4>Poin bahasan</h4><ul><li>arti setiap indeks pada [n, k, d]_q: panjang n, dimensi k, jarak minimum d, dan orde lapangan q</li><li>konversi bolak-balik antara [n, k, d]_q dan (n, q^k, d)_q</li><li>kepatuhan batas Singleton dasar d ≤ n - k + 1 untuk uji kewajaran parameter</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode linear C dengan parameter [n, k, d]_q, ukuran M = q^k, dan laju R = k/n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi C merupakan subruang linear F_q^n.
2. Tentukan dimensi k = dim(C) sehingga M = q^k.
3. Tuliskan sebagai [n, k, d]_q dan uji d ≤ n - k + 1.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode C = {(0,0,0), (1,1,0), (1,0,1), (0,1,1)} adalah subruang berdimensi k = 2 di F_2^3 dengan jarak minimum d = 2, sehingga notasinya adalah [3, 2, 2]_2 (setara dengan kode umum (3, 4, 2)_2). Laju kodenya R = 2/3.<br><strong>Latihan Mandiri:</strong> Sebuah kode linear terner berparameter [4, 2, 3]_3. Tentukan ukuran alfabet q, panjang blok n, dimensi k, jumlah kata kode M, dan cek apakah memenuhi d ≤ n - k + 1! <em>Kunci:</em> q = 3, n = 4, k = 2, M = 3^2 = 9, dan 3 ≤ 4 - 2 + 1 = 3 (memenuhi batas Singleton).</p>
<h4>Batas Cakupan</h4><p>Belum membahas konstruksi kode berjarak maksimum (MDS); kode GRS dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar perbandingan antara kode linear dan nonlinear pada Subbab 2E. Sumber: Huffman &amp; Pless (2003), Bab 1.4 (Linear Codes Notation).</p>
<h4>Kesalahan umum</h4><p>Menggunakan kurung siku [n, k, d]_q untuk kode yang bukan subruang linear.</p>
</details>
<details>
<summary><h3>E. Perbandingan nonlinear dan linear</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kelebihan ukuran kode nonlinear terhadap kemudahan struktur aljabar pada kode linear untuk ruang F_q^n yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberikan contoh kode nonlinear yang berukuran lebih besar daripada kode linear dengan panjang n dan jarak minimum d yang sama.</p>
<h4>Poin bahasan</h4><ul><li>perbandingan ukuran maksimum kode umum A_q(n, d) dengan batas perpangkatan q^k pada kode linear</li><li>contoh kode nonlinear M = 5 atas F_2^3 dengan d = 1 atau kode Nordstrom-Robinson sebagai ilustrasi klasik</li><li>pertukaran antara fleksibilitas ukuran (nonlinear) dan efisiensi encoding/decoding (linear)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode nonlinear (n, M, d)_q dibandingkan kode linear [n, k, d]_q pada ruang F_q^n yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan n, q, dan d target.
2. Periksa nilai M pada kode nonlinear.
3. Bandingkan apakah M dapat lebih besar daripada q^k untuk kode linear terbaik pada (n, d) tersebut.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_2^3 (8 kata), kode linear [3, 2, 2]_2 hanya memuat M = 4 kata kode. Jika syarat jarak minimum dilonggarkan ke d = 1, kode nonlinear dapat memilih M = 5 kata kode, misalnya C_nl = {000, 001, 010, 100, 111}, yang tidak mungkin membentuk subruang linear karena 5 bukan perpangkatan 2. Contoh klasik lain yang sangat terkenal adalah kode biner nonlinear Nordstrom-Robinson (16, 256, 6)_2 yang melampaui kode linear terbaik berjarak 6 pada panjang 16 (hanya M = 128).<br><strong>Latihan Mandiri:</strong> Jika sebuah kode biner memiliki parameter (5, 6, 2)_2, jelaskan mengapa ia pasti nonlinear dan hitung berapa kata kode yang masih kurang agar setara dengan ukuran kode linear 2^3! <em>Kunci:</em> Karena M = 6 bukan perpangkatan 2, kode tersebut pasti nonlinear; kurang 8 - 6 = 2 kata kode dari 2^3 = 8.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan struktur dan ukuran parameter; konstruksi eksplisit kode nonlinear besar seperti Kerdock/Preparata berada di luar lingkup buku ini.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan menyiapkan kajian metrik jarak Hamming di Bab 3. Sumber: MacWilliams &amp; Sloane (1977), Bab 2.1 &amp; Bab 15 (Nonlinear Codes vs Linear Codes).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap kode terbaik untuk parameter (n, d) tertentu pasti selalu berupa kode linear.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Bobot dan jarak Hamming</h2></summary>
<p><strong>Catatan:</strong> Bab 3 merumuskan bobot Hamming (biner maupun q-ary), membuktikan kesamaan jarak Hamming dengan bobot selisih, invariansi translasi, dan aksioma ketaksamaan segitiga.</p>
<details>
<summary><h3>A. Bobot kata biner</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan bobot Hamming wt_H(x) untuk vektor biner di F_2^n sebagai banyaknya koordinat bernilai 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung bobot Hamming vektor biner dan memahami sifat dasarnya 0 ≤ wt_H(x) ≤ n.</p>
<h4>Poin bahasan</h4><ul><li>definisi wt_H(x) = |{ i ∈ {1,...,n} : x_i ≠ 0 }|</li><li>kasus khusus biner: jumlah bit bernilai 1</li><li>nilai ekstrem wt_H(x) = 0 jika dan hanya jika x = 0</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor biner x = (x_1, ..., x_n) ∈ F_2^n, bobot Hamming wt_H(x) ∈ {0, 1, ..., n}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap koordinat x_i untuk i = 1, ..., n.
2. Tambahkan 1 ke pencacah setiap kali x_i = 1.
3. Laporkan total sebagai wt_H(x).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk vektor biner x = (1, 0, 1, 1, 0, 1, 0) ∈ F_2^7, koordinat tak nol berada pada posisi 1, 3, 4, dan 6, sehingga wt_H(x) = 4.<br><strong>Latihan Mandiri:</strong> Hitung bobot Hamming vektor biner y = (0, 1, 0, 1, 1, 0, 1, 1) ∈ F_2^8 dan hitung komplemennya wt_H(1 + y mod 2)! <em>Kunci:</em> wt_H(y) = 5; komplemennya (1,0,1,0,0,1,0,0) memiliki bobot 8 - 5 = 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bobot Hamming kata biner; generalisasi ke alfabet q-ary dibahas di Subbab 3B.</p>
<h4>Keterkaitan</h4><p>Mengawali Bab 3 sebelum perluasan ke alfabet q-ary pada Subbab 3B. Sumber: Huffman &amp; Pless (2003), Bab 1.4 (Hamming Weight).</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai bulat bit tanpa memperhatikan definisi umum koordinat tak nol saat nanti berpindah ke F_q.</p>
</details>
<details>
<summary><h3>B. Bobot kata q-ary</h3></summary>
<p><strong>Catatan:</strong> Memperluas konsep bobot Hamming ke alfabet q-ary (seperti F_3 atau F_5) di mana setiap simbol tak nol dihitung berbobot 1, bukan sebesar nilai numeriknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung bobot Hamming vektor q-ary secara tepat dan membedakannya dari bobot Lee.</p>
<h4>Poin bahasan</h4><ul><li>definisi umum wt_H(x) = |{ i : x_i ≠ 0 }| atas F_q</li><li>perbedaan dengan jumlah aritmetika entri (misalnya simbol '4' di F_5 tetap menyumbang bobot 1)</li><li>rentang bobot tetap 0 ≤ wt_H(x) ≤ n untuk sembarang q ≥ 2</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor q-ary x ∈ F_q^n, bobot Hamming wt_H(x).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Telusuri setiap komponen x_i ∈ F_q.
2. Tandai setiap posisi dengan x_i ≠ 0 tanpa melihat besar simbol.
3. Hitung banyaknya posisi bertanda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_5^6, vektor x = (4, 0, 3, 2, 0, 1) memiliki 4 koordinat tak nol (posisi 1, 3, 4, dan 6). Meskipun jumlah numeriknya 10, bobot Hamming-nya tetap wt_H(x) = 4.<br><strong>Latihan Mandiri:</strong> Hitung bobot Hamming vektor z = (2, 2, 0, 1, 0, 2) ∈ F_3^6! <em>Kunci:</em> Posisi tak nol adalah 1, 2, 4, dan 6, sehingga wt_H(z) = 4 (bukan 7).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bobot Lee maupun metrik rank yang dipakai di kode ruang-waktu.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi Subbab 3A dan dipakai membuktikan hubungan jarak-bobot pada Subbab 3C. Sumber: Ling &amp; Xing (2004), Bab 2.3 (Hamming Weight over Finite Fields).</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan angka simbol secara biasa (misal 2+2+1+2 = 7) alih-alih menghitung banyaknya simbol yang bukan nol.</p>
</details>
<details>
<summary><h3>C. Jarak sebagai bobot selisih</h3></summary>
<p><strong>Catatan:</strong> Membuktikan dan menggunakan identitas mendasar d_H(x, y) = wt_H(x - y) untuk sebarang vektor x, y ∈ F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jarak Hamming antara dua vektor q-ary sebagai bobot Hamming dari selisih vektor modulo q.</p>
<h4>Poin bahasan</h4><ul><li>perumusan selisih komponen z_i = x_i - y_i (mod q)</li><li>ekuivalensi logis: x_i ≠ y_i ⇔ x_i - y_i ≠ 0</li><li>implikasi pada kode linear: d_min(C) = min { wt_H(c) : c ∈ C, c ≠ 0 }</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua vektor x, y ∈ F_q^n, vektor selisih x - y ∈ F_q^n, jarak d_H(x, y) = wt_H(x - y).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung z = x - y (pengurangan per koordinat di F_q; di F_2 sama dengan penjumlahan XOR).
2. Hitung bobot wt_H(z).
3. Bandingkan dengan hitungan langsung koordinat berbeda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_3^5, misal x = (1, 2, 0, 2, 1) dan y = (1, 1, 2, 2, 0). Selisihnya di F_3 adalah x - y = (0, 1, 1, 0, 1) (karena 0 - 2 ≡ 1 mod 3). Bobotnya wt_H(x - y) = 3, tepat sama dengan tiga koordinat yang berbeda (posisi 2, 3, dan 5).<br><strong>Latihan Mandiri:</strong> Di ruang F_2^6, hitung d_H(x, y) melalui bobot x + y (mod 2) untuk x = (1, 0, 1, 1, 0, 1) dan y = (1, 1, 1, 0, 0, 0)! <em>Kunci:</em> x + y = (0, 1, 0, 1, 0, 1), sehingga d_H(x, y) = wt_H(x + y) = 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada lapangan berhingga F_q (atau grup aditif abelian); tidak membahas jarak edit (Levenshtein).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 3B ke sifat invariansi translasi pada Subbab 3D. Sumber: Huffman &amp; Pless (2003), Bab 1.4 (Distance and Weight Relation).</p>
<h4>Kesalahan umum</h4><p>Melakukan pengurangan bilangan bulat biasa tanpa reduksi modulo q pada vektor atas F_q (q > 2).</p>
</details>
<details>
<summary><h3>D. Invariansi translasi jarak</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat invariansi translasi d_H(x + a, y + a) = d_H(x, y) untuk setiap vektor geser a ∈ F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan invariansi translasi untuk menyederhanakan analisis jarak kode linear ke sekitar vektor nol.</p>
<h4>Poin bahasan</h4><ul><li>bukti aljabar: d_H(x + a, y + a) = wt_H((x + a) - (y + a)) = wt_H(x - y) = d_H(x, y)</li><li>arti geometris: menggeser semua titik kode dengan vektor tetap a tidak mengubah struktur jarak</li><li>konsekuensi: distribusi jarak dari kata kode c manapun sama dengan distribusi bobot C</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor translasi a ∈ F_q^n, pasangan x, y ∈ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung x' = x + a dan y' = y + a di F_q^n.
2. Hitung d_H(x', y').
3. Konfirmasi kesamaan nilai dengan d_H(x, y).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_3^4, ambil x = (1, 0, 2, 1), y = (2, 0, 1, 1) (jarak d_H(x, y) = 2), dan vektor geser a = (1, 2, 1, 0). Hasil translasi adalah x + a = (2, 2, 0, 1) dan y + a = (0, 2, 2, 1). Posisi berbeda tetap pada koordinat 1 dan 3 sehingga d_H(x + a, y + a) = 2 = d_H(x, y).<br><strong>Latihan Mandiri:</strong> Buktikan bahwa bila semua kata kode dalam kode linear digeser oleh kata kode c ∈ C, himpunan kode C tidak berubah dan seluruh jarak antar-pasangan tetap sama! <em>Kunci:</em> Karena C tertutup penjumlahan, C + c = C; oleh invariansi translasi, d_H(x + c, y + c) = d_H(x, y).</p>
<h4>Batas Cakupan</h4><p>Invariansi berlaku terhadap penjumlahan vektor (translasi) dan permutasi koordinat; tidak berlaku terhadap operasi non-bijectif.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 3C dan menyiapkan aksioma metrik segitiga pada Subbab 3E. Sumber: van Lint (1999), Bab 3.1 (Translation Invariance).</p>
<h4>Kesalahan umum</h4><p>Mengira sifat invariansi translasi tetap membuat bobot Hamming wt_H(x + a) = wt_H(x), padahal yang tetap adalah selisih jarak.</p>
</details>
<details>
<summary><h3>E. Segitiga untuk jarak Hamming</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa d_H merupakan metrik sejati pada F_q^n melalui aksioma positif-definit, simetri, dan ketaksamaan segitiga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketaksamaan segitiga d_H(x, z) ≤ d_H(x, y) + d_H(y, z) dan menentukan syarat kesamaan.</p>
<h4>Poin bahasan</h4><ul><li>tiga aksioma metrik: d_H(x,y) ≥ 0 (= 0 ⇔ x = y), simetri d_H(x,y) = d_H(y,x), dan segitiga</li><li>bukti ketaksamaan segitiga koordinat demi koordinat: jika x_i ≠ z_i maka harus x_i ≠ y_i atau y_i ≠ z_i</li><li>peran ketaksamaan segitiga dalam membuktikan keterpisahan bola Hamming pada Bab 4</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tiga vektor x, y, z ∈ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung d_H(x, y), d_H(y, z), dan d_H(x, z).
2. Uji apakah d_H(x, z) ≤ d_H(x, y) + d_H(y, z).
3. Catat posisi koordinat yang berbeda sekaligus pada kedua transisi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di F_2^5, ambil x = (1,0,0,1,0), y = (1,1,0,1,1), dan z = (0,1,0,0,1). Terhitung d_H(x, y) = 2 (posisi 2,5), d_H(y, z) = 3 (posisi 1,4,5), dan d_H(x, z) = 3 (posisi 1,2,4). Terbukti 3 ≤ 2 + 3 = 5. Kesalahan ganda pada posisi 5 saling meniadakan saat berpindah dari x ke y lalu ke z.<br><strong>Latihan Mandiri:</strong> Berikan satu contoh tiga vektor x, y, z ∈ F_2^4 sehingga ketaksamaan segitiga menjadi kesamaan ketat d_H(x, z) = d_H(x, y) + d_H(y, z) = 3! <em>Kunci:</em> x = (0,0,0,0), y = (1,0,0,0), z = (1,1,1,0): d_H(x,y) = 1, d_H(y,z) = 2, d_H(x,z) = 3 (1 + 2 = 3).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada bukti dan verifikasi ruang metrik diskrit F_q^n.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dan langsung dipakai membuktikan keterpisahan bola Hamming di Bab 4. Sumber: Ling &amp; Xing (2004), Bab 2.3 (Theorem 2.3.1: Metric Axioms).</p>
<h4>Kesalahan umum</h4><p>Menganggap kesamaan d_H(x, z) = d_H(x, y) + d_H(y, z) selalu terjadi pada setiap tripel vektor.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Deteksi dan koreksi dari jarak minimum</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menghubungkan jarak minimum d_min dengan kemampuan deteksi error radius s, koreksi error radius t, keterpisahan bola Hamming, dekode tetangga terdekat (nearest-neighbor), serta batas koreksi unik t_max.</p>
<details>
<summary><h3>A. Syarat koreksi radius t</h3></summary>
<p><strong>Catatan:</strong> Menurunkan syarat d_min ≥ 2t + 1 agar kode mampu mengoreksi secara unik setiap pola error berbobot paling banyak t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu kode dengan d_min tertentu mampu mengoreksi error radius t.</p>
<h4>Poin bahasan</h4><ul><li>hubungan formal: kode mengoreksi sampai t error ⇔ d_min ≥ 2t + 1</li><li>pembuktian memakai ketaksamaan segitiga untuk dua kata kode berbeda c_1 ≠ c_2</li><li>tabel cepat nilai d_min terhadap kemampuan koreksi t</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jarak minimum d_min, radius koreksi error t ∈ Z_≥0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Diberikan t, hitung nilai ambang 2t + 1.
2. Bandingkan d_min dengan 2t + 1.
3. Jika d_min ≥ 2t + 1, semua pola error wt_H(e) ≤ t dapat dikoreksi secara unik.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode pengulangan biner 5 kali [5, 1, 5]_2 memiliki d_min = 5. Untuk t = 2, ambangnya 2(2) + 1 = 5 ≤ d_min, sehingga kode mampu mengoreksi semua pola error hingga 2 bit (misalnya (1,0,1,0,0) tetap lebih dekat ke (0,0,0,0,0) berjarak 2 dibanding (1,1,1,1,1) berjarak 3).<br><strong>Latihan Mandiri:</strong> Berapa jarak minimum terkecil yang wajib dimiliki sebuah kode agar mampu mengoreksi secara unik hingga t = 3 error? <em>Kunci:</em> d_min ≥ 2(3) + 1 = 7.</p>
<h4>Batas Cakupan</h4><p>Fokus pada jaminan koreksi terburuk (bounded-distance decoding); tidak membahas list decoding.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan ketaksamaan segitiga Bab 3E dan disandingkan dengan deteksi error di Subbab 4B. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Theorem 1.11.1).</p>
<h4>Kesalahan umum</h4><p>Menggunakan syarat d_min ≥ 2t (alih-alih 2t + 1) sehingga lupa kasus seri di tengah jalan antar dua kata kode.</p>
</details>
<details>
<summary><h3>B. Syarat deteksi radius s</h3></summary>
<p><strong>Catatan:</strong> Menurunkan syarat d_min ≥ s + 1 agar kode mampu mendeteksi setiap pola error tak nol berbobot paling banyak s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas deteksi error maksimum s_max = d_min - 1 dan membedakannya dari koreksi.</p>
<h4>Poin bahasan</h4><ul><li>hubungan formal: kode mendeteksi sampai s error ⇔ d_min ≥ s + 1</li><li>alasan intuitif: error berbobot 1 ≤ wt_H(e) ≤ d_min - 1 tidak mungkin memindahkan kata kode c_1 ke kata kode lain c_2</li><li>perbandingan mode deteksi murni (s = d_min - 1) vs koreksi murni (t = floor((d_min - 1)/2))</li></ul>
<h4>Definisi &amp; notasi</h4><p>Radius deteksi error s, jarak minimum d_min, dan batas s_max = d_min - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Diberikan d_min, hitung s_max = d_min - 1.
2. Pastikan setiap vektor e dengan 1 ≤ wt_H(e) ≤ s menghasilkan c + e ∉ C.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode paritas genap [4, 3, 2]_2 memiliki d_min = 2. Nilai s_max = 2 - 1 = 1, sehingga kode mendeteksi pasti 1 error bit, tetapi tidak mampu mengoreksi (t_max = floor(1/2) = 0). Untuk kode [7, 4, 3]_2, deteksi murni mencapai s_max = 2 error.<br><strong>Latihan Mandiri:</strong> Sebuah kode memiliki jarak minimum d_min = 6. Hitung maksimum error yang dapat dideteksi (s_max) jika dijalankan dalam mode deteksi murni! <em>Kunci:</em> s_max = 6 - 1 = 5 error.</p>
<h4>Batas Cakupan</h4><p>Batas deteksi berlaku untuk mode tanpa koreksi simultan; mode gabungan mensyaratkan d_min ≥ t + s + 1 (s ≥ t).</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 4A dan digambarkan geometris sebagai bola Hamming pada Subbab 4C. Sumber: Ling &amp; Xing (2004), Bab 2.5 (Error Detection Capability).</p>
<h4>Kesalahan umum</h4><p>Mengira sebuah kode dapat mendeteksi s = d_min error padahal error berbobot tepat d_min dapat mengubah satu kata kode menjadi kata kode sah lainnya.</p>
</details>
<details>
<summary><h3>C. Bola Hamming yang terpisah</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan bola Hamming B_t(c) berpusat di kata kode c berjari-jari t dan membuktikan keterpisahan antarbola jika d_min ≥ 2t + 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi keterpisahan B_t(c_1) ∩ B_t(c_2) = ∅ untuk dua kata kode berbeda c_1 ≠ c_2.</p>
<h4>Poin bahasan</h4><ul><li>definisi bola tertutup B_t(c) = { x ∈ F_q^n : d_H(x, c) ≤ t }</li><li>bukti kontradiksi: andaikan x ∈ B_t(c_1) ∩ B_t(c_2), maka d_H(c_1, c_2) ≤ d_H(c_1, x) + d_H(x, c_2) ≤ 2t < d_min</li><li>ilustrasi keterpisahan bola pada kode pengulangan [3, 1, 3]_2</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bola Hamming B_t(c), pusat c ∈ C, radius t.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jarak d_H(c_1, c_2) antar-dua pusat.
2. Periksa apakah 2t < d_H(c_1, c_2).
3. Jika ya, maka tidak ada vektor x yang bisa masuk ke kedua bola sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode pengulangan [3, 1, 3]_2 dengan c_1 = 000 dan c_2 = 111 serta radius t = 1: bola B_1(000) = {000, 100, 010, 001} dan B_1(111) = {111, 011, 101, 110}. Terlihat B_1(000) ∩ B_1(111) = ∅ dan gabungan keduanya tepat menutupi seluruh 8 kata di F_2^3.<br><strong>Latihan Mandiri:</strong> Jika dua kata kode biner berjarak d_H(c_1, c_2) = 4, dapatkah bola Hamming berjari-jari t = 2 di sekitar keduanya saling lepas? Tunjukkan satu vektor di irisannya! <em>Kunci:</em> Tidak lepas; misal c_1 = 0000 dan c_2 = 1111, vektor x = 1100 berjarak 2 dari keduanya sehingga x ∈ B_2(c_1) ∩ B_2(c_2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada keterpisahan bola; perhitungan volume numerik bola V_q(n, t) dibahas lengkap di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan geometris bagi aturan dekode tetangga terdekat di Subbab 4D. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Hamming Spheres).</p>
<h4>Kesalahan umum</h4><p>Menganggap bola berjari-jari t = d_min/2 selalu saling lepas pada kasus d_min genap.</p>
</details>
<details>
<summary><h3>D. Nearest-neighbor dan tie</h3></summary>
<p><strong>Catatan:</strong> Menerapkan aturan dekode tetangga terdekat (nearest-neighbor decoding) serta menganalisis kasus seri (tie) ketika dua kata kode berjarak sama dari kata diterima r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan dekode jarak minimum untuk vektor r dan mengenali kapan terjadi ambiguitas seri.</p>
<h4>Poin bahasan</h4><ul><li>definisi dekode tetangga terdekat: pilih ĉ ∈ C yang meminimalkan d_H(r, c)</li><li>penanganan kasus unik vs kasus seri (tie) saat lebih dari satu kata kode mencapai jarak minimum</li><li>hubungannya dengan bounded-distance decoding</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kata diterima r ∈ F_q^n, hasil dekode ĉ ∈ C, jarak d_H(r, ĉ).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung d_H(r, c) untuk semua c ∈ C.
2. Tentukan nilai minimum m = min_c d_H(r, c).
3. Jika hanya satu c mencapai m, dekode unik ke ĉ = c; jika ≥ 2 kata kode mencapai m, tandai sebagai tie (kegagalan dekode unik).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode C = {0000, 1111} (d_min = 4): bila r = 1000, maka d_H(r, 0000) = 1 dan d_H(r, 1111) = 3, sehingga dekode unik ke 0000. Namun bila r = 1100, d_H(r, 0000) = 2 dan d_H(r, 1111) = 2, terjadi seri (tie) dan tidak dapat dikoreksi secara unik.<br><strong>Latihan Mandiri:</strong> Diberikan C = {00000, 11100, 00111, 11011} (d_min = 3). Tentukan hasil dekode tetangga terdekat untuk r = 10100! <em>Kunci:</em> d(r, 00000)=2, d(r, 11100)=1, d(r, 00111)=3, d(r, 11011)=4. Hasil unik: 11100.</p>
<h4>Batas Cakupan</h4><p>Hanya memakai kriteria jarak Hamming tanpa bobot probabilitas apriori pesan (MAP).</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 4C dan dilanjutkan dengan sertifikasi jarak pada Subbab 4E. Sumber: Ling &amp; Xing (2004), Bab 2.4 (Nearest Neighbour Decoding).</p>
<h4>Kesalahan umum</h4><p>Memilih salah satu kata kode secara acak pada kasus seri lalu mengklaim koreksi dijamin benar.</p>
</details>
<details>
<summary><h3>E. Sertifikat jarak minimum</h3></summary>
<p><strong>Catatan:</strong> Menyusun bukti/sertifikat bahwa suatu kode benar-benar memiliki jarak minimum tepat d_min = d (batas bawah dan batas atas sekaligus).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi d_min melalui dua bukti wajib: tidak ada pasangan berbeda berjarak < d, dan ada minimal satu pasangan berjarak tepat d.</p>
<h4>Poin bahasan</h4><ul><li>syarat bukti dua arah: (1) ∀ x ≠ y ∈ C, d_H(x, y) ≥ d dan (2) ∃ x_0 ≠ y_0 ∈ C, d_H(x_0, y_0) = d</li><li>pada kode linear cukup mencari bobot minimum kata kode tak nol</li><li>penolakan klaim jarak jika hanya memberi satu contoh pasangan tanpa memeriksa semua pasangan lain</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saksi pasangan jarak minimum (x_0, y_0), nilai sertifikat d_min.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tunjukkan secara menyeluruh (atau melalui struktur aljabar/rank H) bahwa semua jarak ≥ d.
2. Tampilkan secara eksplisit satu pasangan x_0 ≠ y_0 dengan d_H(x_0, y_0) = d.
3. Simpulkan d_min = d.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode linear C = {0000, 1100, 0011, 1111} ⊆ F_2^4: bobot semua kata kode tak nol adalah wt(1100)=2, wt(0011)=2, wt(1111)=4. Tidak ada kata tak nol berbobot 1 (batas bawah ≥ 2) dan terdapat saksi c_0 = 1100 berbobot tepat 2 (batas atas ≤ 2). Jadi tersertifikasi d_min = 2.<br><strong>Latihan Mandiri:</strong> Mengapa menemukan pasangan kata kode berjarak 4 hanya membuktikan d_min ≤ 4, bukan d_min = 4? <em>Kunci:</em> Karena mungkin masih ada pasangan kata kode berbeda lain yang jaraknya 3, 2, atau 1.</p>
<h4>Batas Cakupan</h4><p>Sertifikasi melalui kombinasi kolom matriks H dibahas lebih efisien pada Bab 8 dan Bab 12.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis batas koreksi unik t_max pada Subbab 4F. Sumber: Huffman &amp; Pless (2003), Bab 1.4 (Minimum Weight as Distance Certificate).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan d_min hanya dari satu sampel pasangan tanpa membuktikan ketiadaan pasangan yang lebih dekat.</p>
</details>
<details>
<summary><h3>F. Batas radius koreksi unik t_max=floor((d_min−1)/2)</h3></summary>
<p><strong>Catatan:</strong> Menghitung secara eksak radius koreksi unik maksimum t_max = floor((d_min - 1)/2) dan mendemonstrasikan kegagalan koreksi unik bila bobot error melampaui t_max.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung t_max untuk d_min ganjil maupun genap serta menyusun contoh tandingan error berbobot t_max + 1.</p>
<h4>Poin bahasan</h4><ul><li>penurunan rumus t_max = ⌊(d_min - 1)/2⌋ dari ketaksamaan 2t + 1 ≤ d_min</li><li>perbandingan d_min = 3 (t_max = 1) dan d_min = 4 (t_max = 1): tambahan 1 jarak hanya menambah deteksi, bukan koreksi unik</li><li>konstruksi pola error berbobot t_max + 1 = 2 yang menyebabkan seri atau salah koreksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas radius koreksi unik t_max = ⌊(d_min - 1)/2⌋.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Substitusi d_min ke (d_min - 1)/2.
2. Bulatkan ke bawah (fungsi floor) ke bilangan bulat terdekat.
3. Untuk menguji batas, bangun vektor error e berbobot t_max + 1 pada pasangan berjarak d_min.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk d_min = 3, t_max = ⌊(3 - 1)/2⌋ = ⌊1⌋ = 1. Untuk d_min = 4, t_max = ⌊(4 - 1)/2⌋ = ⌊1,5⌋ = 1 (nilai koreksi unik tidak naik). Pada kode d_min = 3 dengan c_1 = 000 dan c_2 = 111, error e = 110 berbobot 2 (> t_max) mengubah c_1 menjadi r = 110 yang berjarak 1 ke c_2 = 111 dan berjarak 2 ke c_1 = 000, sehingga dekode justru salah mengembalikan c_2.<br><strong>Latihan Mandiri:</strong> Hitung t_max untuk kode dengan d_min = 7 dan d_min = 8, lalu jelaskan keuntungan ekstra d_min = 8 dibanding d_min = 7! <em>Kunci:</em> Keduanya memiliki t_max = 3 (⌊6/2⌋ = 3 dan ⌊7/2⌋ = 3). Keuntungan d_min = 8 adalah mampu mendeteksi sekaligus pola error berbobot 4 saat dijalankan pada mode koreksi 3 bit (karena 3 + 4 + 1 = 8).</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas atas koreksi unik deterministik (hard-decision).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar struktur subruang aljabar linear pada Bab 5. Sumber: Ling &amp; Xing (2004), Bab 2.5 (Theorem 2.5.6: Unique Error-Correction Radius).</p>
<h4>Kesalahan umum</h4><p>Membulatkan ke atas menjadi ⌈(d_min - 1)/2⌉ sehingga salah mengira kode d_min = 4 mampu mengoreksi 2 error secara unik.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kode linear sebagai subruang</h2></summary>
<p><strong>Catatan:</strong> Bab 5 merumuskan kode linear sebagai subruang vektor di F_q^n melalui uji penutupan penjumlahan dan perkalian skalar, menentukan dimensi k, kardinalitas q^k, dan membedakannya dari himpunan bagian sembarang.</p>
<details>
<summary><h3>A. Uji penutupan penjumlahan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah jumlah setiap pasang kata kode x, y ∈ C selalu kembali berada di dalam himpunan C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi penutupan penjumlahan vektor atas F_q dan membangun contoh tandingan bila gagal.</p>
<h4>Poin bahasan</h4><ul><li>syarat penutupan aditif: ∀ x, y ∈ C, x + y ∈ C (operasi per koordinat mod q)</li><li>kehadiran vektor nol 0 ∈ C sebagai konsekuensi penutupan di F_q</li><li>penerapan uji pada kode biner maupun terner</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode C ⊆ F_q^n, pasangan x, y ∈ C, penjumlahan x + y di F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan C tak kosong.
2. Uji semua pasang (x, y) di C (atau gunakan definisi linier homogennya).
3. Jika ada satu pasang dengan x + y ∉ C, maka C gagal uji penutupan aditif.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode paritas genap C = {000, 110, 101, 011} ⊆ F_2^3: jumlah dua kata berjumlah bit genap selalu genap, misalnya 110 + 101 = 011 ∈ C, jadi tertutup penjumlahan. Sebaliknya, kode paritas ganjil C_g = {100, 010, 001, 111} gagal karena 100 + 010 = 110 ∉ C_g.<br><strong>Latihan Mandiri:</strong> Periksa apakah C = {(0,0,0), (1,1,1), (2,2,2)} ⊆ F_3^3 tertutup terhadap penjumlahan modulo 3! <em>Kunci:</em> Ya, karena (1,1,1) + (1,1,1) = (2,2,2) ∈ C, (1,1,1) + (2,2,2) = (0,0,0) ∈ C, dan (2,2,2) + (2,2,2) = (1,1,1) ∈ C.</p>
<h4>Batas Cakupan</h4><p>Fokus pada syarat penjumlahan vektor; perkalian skalar diuji pada Subbab 5B.</p>
<h4>Keterkaitan</h4><p>Menyiapkan syarat lengkap subruang bersama Subbab 5B. Sumber: Huffman &amp; Pless (2003), Bab 1.4 (Linear Codes as Subspaces).</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa vektor nol 0 harus termuat dalam setiap kode linear.</p>
</details>
<details>
<summary><h3>B. Uji penutupan skalar</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penutupan perkalian skalar α·x ∈ C untuk setiap skalar α ∈ F_q dan setiap kata kode x ∈ C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi penutupan skalar dan menjelaskan mengapa atas F_2 syarat ini otomatis terpenuhi bila 0 ∈ C.</p>
<h4>Poin bahasan</h4><ul><li>syarat penutupan skalar: ∀ α ∈ F_q, ∀ x ∈ C, αx ∈ C</li><li>kasus khusus F_2 = {0, 1}: hanya perlu memastikan 0 ∈ C</li><li>kasus F_3, F_5, dst.: wajib memeriksa kelipatan skalar non-trivial (seperti 2x mod 3)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Skalar α ∈ F_q, vektor x ∈ C, hasil skalar αx ∈ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil setiap elemen α ∈ F_q dan generator/elemen x ∈ C.
2. Hitung αx dengan perkalian per koordinat di F_q.
3. Periksa apakah αx ∈ C.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_3^2, misal himpunan S = {(0,0), (1,1)}. Meskipun S tertutup terhadap α = 0 dan α = 1, untuk α = 2 diperoleh 2·(1,1) = (2,2) ∉ S. Jadi S bukan subruang linear atas F_3 (harus dilengkapi dengan (2,2)).<br><strong>Latihan Mandiri:</strong> Diberikan C = {(0,0,0), (1,2,0), (2,1,0)} ⊆ F_3^3. Periksa apakah C tertutup terhadap perkalian skalar atas F_3! <em>Kunci:</em> 0·x = (0,0,0) ∈ C, 2·(1,2,0) = (2,1,0) ∈ C, dan 2·(2,1,0) = (1,2,0) ∈ C; jadi tertutup skalar.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada lapangan berhingga F_q; kode linear atas gelanggang Z_4 berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 5A dan mendasari konsep dimensi pada Subbab 5C. Sumber: Ling &amp; Xing (2004), Bab 4.1 (Subspace Criterion).</p>
<h4>Kesalahan umum</h4><p>Menganggap penutupan skalar atas F_3 dan F_5 sama trivialnya dengan F_2.</p>
</details>
<details>
<summary><h3>C. Dimensi code linear</h3></summary>
<p><strong>Catatan:</strong> Menentukan dimensi k = dim(C) sebagai banyaknya vektor dalam suatu basis bebas linear yang merentang C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dimensi k dari himpunan perentang dengan mengeliminasi vektor bergantung linear.</p>
<h4>Poin bahasan</h4><ul><li>definisi basis kode linear: himpunan vektor bebas linear yang merentang C</li><li>teorema keunikan jumlah elemen basis sebagai dimensi k</li><li>hubungan 0 ≤ k ≤ n dan kode trivial (k = 0) vs kode penuh (k = n)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Basis B = {v_1, ..., v_k}, dimensi k = dim(C), panjang n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Susun vektor perentang sebagai baris matriks.
2. Lakukan eliminasi Gauss (OBE) atas F_q menuju bentuk eselon baris.
3. Hitung jumlah baris tak nol sebagai dimensi k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan perentang S = {(1,0,1,1), (0,1,1,0), (1,1,0,1)} di F_2^4. Perhatikan baris ketiga adalah jumlah baris pertama dan kedua mod 2: (1,0,1,1) + (0,1,1,0) = (1,1,0,1). Jadi baris ketiga bergantung linear dan dimensi kode adalah k = 2 dengan basis {(1,0,1,1), (0,1,1,0)}.<br><strong>Latihan Mandiri:</strong> Tentukan dimensi subruang C di F_2^4 yang direntang oleh {(1,0,0,1), (0,1,1,0), (1,1,1,1)}! <em>Kunci:</em> Karena v_3 = v_1 + v_2 mod 2, dua vektor pertama bebas linear sehingga k = 2.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dimensi ruang vektor berhingga atas F_q.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 5A-5B dan langsung menentukan kardinalitas q^k pada Subbab 5D. Sumber: van Lint (1999), Bab 3.1 (Dimension of a Linear Code).</p>
<h4>Kesalahan umum</h4><p>Menghitung jumlah semua vektor perentang sebagai dimensi k tanpa mengecek kebebasan linearnya terlebih dahulu.</p>
</details>
<details>
<summary><h3>D. Kardinalitas q^k</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah tepat kata kode M = |C| = q^k dari dimensi k dan orde lapangan q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran kode linear secara langsung tanpa enumerasi penuh serta memverifikasi korespondensi satu-satu dengan F_q^k.</p>
<h4>Poin bahasan</h4><ul><li>teorema: setiap kode linear berdimensi k atas F_q memiliki tepat M = q^k kata kode</li><li>bukti melalui korespondensi kombinasi linear unik a_1 v_1 + ... + a_k v_k dengan a_i ∈ F_q</li><li>penghitungan dimensi k balik dari kardinalitas: k = log_q |C|</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dimensi k, orde lapangan q, kardinalitas M = |C| = q^k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan C subruang linear dan tentukan k = dim(C).
2. Hitung M = q^k.
3. Jika enumerasi kecil dilakukan, verifikasi banyaknya vektor tepat sama dengan q^k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode linear biner berdimensi k = 4 (misal Hamming [7, 4, 3]_2) memuat tepat M = 2^4 = 16 kata kode. Kode terner berdimensi k = 3 memuat M = 3^3 = 27 kata kode.<br><strong>Latihan Mandiri:</strong> Sebuah kode linear atas F_5 diketahui memuat tepat 625 kata kode. Tentukan dimensi k kode tersebut! <em>Kunci:</em> 5^k = 625 ⇒ 5^4 = 625, sehingga k = 4.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bagi kode nonlinear (misalnya kode dengan M = 5 di F_2^3).</p>
<h4>Keterkaitan</h4><p>Menghubungkan dimensi Subbab 5C dengan keunggulan kode linear dibanding subset umum di Subbab 5E. Sumber: Huffman &amp; Pless (2003), Bab 1.4 (Cardinality Theorem).</p>
<h4>Kesalahan umum</h4><p>Menghitung kardinalitas sebagai k^q alih-alih q^k.</p>
</details>
<details>
<summary><h3>E. Kode linear dibanding subset umum</h3></summary>
<p><strong>Catatan:</strong> Membandingkan efisiensi representasi, uji keanggotaan, dan perhitungan jarak minimum antara kode linear dan himpunan bagian umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan mendemonstrasikan mengapa perhitungan d_min jauh lebih cepat pada kode linear (O(M)) dibanding kode umum (O(M^2)).</p>
<h4>Poin bahasan</h4><ul><li>penyimpanan kompak kode linear: cukup k vektor basis (matriks k × n), bukan q^k vektor</li><li>penyederhanaan jarak minimum: pada kode linear d_min = min_{c ≠ 0} wt_H(c)</li><li>pengurangan jumlah pengecekan dari M(M-1)/2 pasangan menjadi M - 1 bobot kata</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah uji kode umum C(M, 2) = M(M-1)/2 vs uji kode linear M - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk kode linear dengan M = q^k, hitung M - 1 bobot tak nol.
2. Bandingkan dengan C(M, 2) untuk kode umum berukuran sama.
3. Hitung faktor penghematan C(M,2)/(M-1) = M/2.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode biner berdimensi k = 10 (M = 1.024 kata kode), mencari d_min secara langsung sebagai subset umum memerlukan C(1024, 2) = 523.776 perhitungan jarak pasangan. Karena kode linear bersifat invarian translasi, cukup memeriksa M - 1 = 1.023 bobot kata tak nol (penghematan 512 kali lipat).<br><strong>Latihan Mandiri:</strong> Berapa perbandingan jumlah pengujian jarak untuk mencari d_min pada kode linear [12, 8, d]_2 (M = 256) dibanding jika diperlakukan sebagai subset umum? <em>Kunci:</em> Linear: 255 uji; umum: C(256, 2) = 32.640 uji; penghematan 32.640 / 255 = 128 kali.</p>
<h4>Batas Cakupan</h4><p>Fokus pada efisiensi kombinatorial struktur subruang; implementasi encoding matriks dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantar representasi matriks generator pada Bab 6. Sumber: Ling &amp; Xing (2004), Bab 4.1–4.2 (Advantages of Linear Codes).</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus d_min = min wt_H(c) untuk kode nonlinear yang tidak memuat vektor nol atau tidak tertutup penjumlahan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Matriks generator dan encoding</h2></summary>
<p><strong>Catatan:</strong> Bab 6 merumuskan matriks generator G berukuran k × n sebagai basis baris kode linear, mekanisme encoding c = mG, syarat peringkat penuh untuk kernel encoder trivial, serta perubahan basis melalui operasi baris elementer.</p>
<details>
<summary><h3>A. Ruang baris generator</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan matriks generator G berukuran k × n atas F_q yang baris-barisnya membentuk basis ruang kode linear C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk kode linear C sebagai ruang baris row(G) dan memverifikasi bahwa setiap kata kode merupakan kombinasi linear baris G.</p>
<h4>Poin bahasan</h4><ul><li>definisi G ∈ F_q^{k × n} dengan baris g_1, g_2, ..., g_k membentuk basis C</li><li>representasi C = { mG : m ∈ F_q^k } = row(G)</li><li>verifikasi seluruh baris G berada di dalam C dan bebas linear</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks generator G (k × n) atas F_q, baris-baris g_1, ..., g_k ∈ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan k vektor basis kode linear C.
2. Susun vektor-vektor tersebut sebagai baris matriks G.
3. Hasilkan seluruh kata kode melalui kombinasi linear sum(m_i g_i) untuk setiap m ∈ F_q^k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan G = [[1, 0, 1, 1], [0, 1, 1, 0]] atas F_2 (k = 2, n = 4). Kombinasi linear baris-barisnya menghasilkan 4 kata kode: (0,0)G = (0,0,0,0), (1,0)G = (1,0,1,1), (0,1)G = (0,1,1,0), dan (1,1)G = (1,1,0,1). Jadi row(G) tepat membentuk kode [4, 2, 2]_2.<br><strong>Latihan Mandiri:</strong> Bentuk ruang baris (seluruh kata kode) dari matriks generator G = [[1, 1, 0], [0, 1, 1]] atas F_2! <em>Kunci:</em> {(0,0,0), (1,1,0), (0,1,1), (1,0,1)}.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas representasi matriks generator G untuk kode linear; matriks pemeriksa paritas H dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan konsep basis Bab 5C dan dilanjutkan uji peringkat pada Subbab 6B. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Generator Matrices).</p>
<h4>Kesalahan umum</h4><p>Menulis vektor basis sebagai kolom matriks padahal konvensi encoding c = mG meletakkan basis pada baris.</p>
</details>
<details>
<summary><h3>B. Peringkat dan dimensi</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa matriks generator G memiliki peringkat baris penuh rank(G) = k agar dimensi kode tepat k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung peringkat matriks G atas F_q menggunakan eliminasi Gauss dan mendeteksi baris redundan.</p>
<h4>Poin bahasan</h4><ul><li>teorema peringkat-dimensi: dim(row(G)) = rank(G)</li><li>syarat matriks generator minimal (tanpa baris redundan): rank(G) = k</li><li>prosedur eliminasi Gauss atas F_q untuk menemukan baris bebas linear</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks G berukuran k × n, peringkat matriks rank(G).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan operasi baris elementer atas F_q pada G hingga bentuk eselon baris.
2. Hitung banyaknya baris tak nol sebagai rank(G).
3. Jika rank(G) < k, buang baris nol setelah reduksi untuk memperoleh matriks generator sejati.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pertimbangkan matriks G = [[1, 0, 1, 0, 1], [0, 1, 0, 1, 1], [1, 1, 1, 1, 0]] atas F_2. Dengan operasi baris R_3 ← R_3 + R_1 + R_2 (mod 2), baris ketiga menjadi (0, 0, 0, 0, 0). Jadi rank(G) = 2 < 3; matriks generator minimalnya berukuran 2 × 5 dari dua baris pertama saja.<br><strong>Latihan Mandiri:</strong> Hitung peringkat matriks G = [[1, 2, 0, 1], [2, 1, 0, 2]] atas F_3! <em>Kunci:</em> Karena R_2 = 2·R_1 (mod 3), baris kedua menjadi nol setelah R_2 ← R_2 + R_1, sehingga rank(G) = 1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada rank baris matriks generator G; rank H dibahas pada Bab 8C.</p>
<h4>Keterkaitan</h4><p>Memastikan kevalidan dimensi sebelum melakukan encoding c = mG pada Subbab 6C. Sumber: Ling &amp; Xing (2004), Bab 4.2 (Rank and Dimension).</p>
<h4>Kesalahan umum</h4><p>Menyamakan jumlah baris tertulis pada G dengan dimensi k tanpa memeriksa apakah semua barisnya bebas linear.</p>
</details>
<details>
<summary><h3>C. Encoding mG</h3></summary>
<p><strong>Catatan:</strong> Melaksanakan perkalian vektor pesan m dengan matriks generator G (c = mG) atas F_q untuk menghasilkan kata kode sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kata kode c = mG untuk sembarang vektor pesan m ∈ F_q^k baik biner maupun non-biner.</p>
<h4>Poin bahasan</h4><ul><li>aturan perkalian baris-matriks c_j = sum_{i=1}^k m_i G_{ij} (mod q)</li><li>pengecekan ukuran dimensi (1 × k) · (k × n) = (1 × n)</li><li>contoh encoding pada kode Hamming [7, 4, 3]_2</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor pesan m ∈ F_q^{1 × k}, matriks generator G ∈ F_q^{k × n}, kata kode c = mG ∈ F_q^{1 × n}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi panjang m sama dengan jumlah baris G (k).
2. Untuk setiap kolom j = 1, ..., n, hitung hasil kali titik m dengan kolom ke-j matriks G modulo q.
3. Susun (c_1, ..., c_n) sebagai kata kode c.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Ambil matriks generator kode Hamming [7, 4, 3]_2: G = [[1,0,0,0,1,1,0], [0,1,0,0,1,0,1], [0,0,1,0,0,1,1], [0,0,0,1,1,1,1]] atas F_2. Untuk pesan m = (1, 0, 1, 1), kata kode adalah jumlah baris 1, 3, dan 4 mod 2: c = mG = (1,0,0,0,1,1,0) + (0,0,1,0,0,1,1) + (0,0,0,1,1,1,1) = (1, 0, 1, 1, 0, 1, 0).<br><strong>Latihan Mandiri:</strong> Menggunakan matriks G Hamming [7, 4, 3]_2 yang sama, hitung kata kode c untuk pesan m = (1, 1, 0, 1)! <em>Kunci:</em> Jumlah baris 1, 2, dan 4 mod 2: c = (1, 1, 0, 1, 1, 0, 0).</p>
<h4>Batas Cakupan</h4><p>Fokus pada proses encoding c = mG; pemulihan pesan dan bentuk sistematik dibahas khusus di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menggunakan G yang telah diverifikasi pada Subbab 6B dan memverifikasi kernel pada Subbab 6D. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Encoding with a Generator Matrix).</p>
<h4>Kesalahan umum</h4><p>Mengalikan pesan dari kanan (Gm) tanpa menyesuaikan dimensi atau lupa mereduksi hasil ke modulo q.</p>
</details>
<details>
<summary><h3>D. Kernel encoder</h3></summary>
<p><strong>Catatan:</strong> Menganalisis ruang nol kiri (left kernel) pemetaan encoder E(m) = mG sebagai syarat mutlak agar encoder bersifat injektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kernel kiri { m ∈ F_q^k : mG = 0 } dan membuktikan encoder injektif jika dan hanya jika kernel = {0}.</p>
<h4>Poin bahasan</h4><ul><li>definisi ker(E) = { m ∈ F_q^k : mG = 0 }</li><li>teorema injektivitas: E(m) = mG injektif ⇔ ker(E) = {0} ⇔ rank(G) = k</li><li>identifikasi pasangan pesan berbeda yang bertabrakan saat ker(E) ≠ {0}</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kernel kiri ker(E) = { m ∈ F_q^k : mG = 0 }.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selesaikan sistem linear homogen mG = 0 atas F_q (setara G^T m^T = 0).
2. Jika solusi satu-satunya adalah m = 0, encoder injektif.
3. Jika ada m_0 ≠ 0 dengan m_0 G = 0, maka E(m + m_0) = E(m) (terjadi tabrakan).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk matriks tidak penuh G = [[1, 0, 1], [0, 1, 1], [1, 1, 0]] atas F_2, pesan tak nol m_0 = (1, 1, 1) menghasilkan m_0 G = (1+1, 1+1, 1+1) = (0, 0, 0) mod 2. Jadi m_0 ∈ ker(E) sehingga dua pesan berbeda seperti (1,0,0) dan (0,1,1) sama-sama dikodekan menjadi (1,0,1).<br><strong>Latihan Mandiri:</strong> Tentukan apakah encoder mG dengan G = [[1, 0, 1, 1], [0, 1, 1, 0]] atas F_2 memiliki kernel trivial! <em>Kunci:</em> Ya, karena m_1(1,0,1,1) + m_2(0,1,1,0) = (m_1, m_2, m_1+m_2, m_1) = 0 memaksa m_1 = 0 dan m_2 = 0, sehingga ker(E) = {(0,0)}.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kernel matriks pemeriksa paritas H (yang justru adalah kode C itu sendiri di Bab 8).</p>
<h4>Keterkaitan</h4><p>Mempertegas syarat peringkat Subbab 6B dan dilanjutkan transformasi basis pada Subbab 6E. Sumber: Ling &amp; Xing (2004), Bab 4.2 (Injectivity of Linear Encoders).</p>
<h4>Kesalahan umum</h4><p>Menukar kernel kiri mG = 0 dengan kernel kanan Gx^T = 0 saat menguji sifat injektif encoder.</p>
</details>
<details>
<summary><h3>E. Perubahan basis baris</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa mengalikan G dari kiri dengan matriks invertibel S ∈ GL_k(F_q) (setara operasi baris elementer) menghasilkan matriks generator G' = SG bagi kode C yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah matriks generator G ke bentuk baris lain yang ekuivalen tanpa mengubah himpunan kata kode row(G).</p>
<h4>Poin bahasan</h4><ul><li>teorema: jika S ∈ GL_k(F_q) (invertibel, det(S) ≠ 0), maka row(SG) = row(G) = C</li><li>tiga operasi baris elementer: tukar baris, kali skalar tak nol, tambah kelipatan baris</li><li>perbedaan himpunan kode C (tetap) dengan pemetaan pesan m → mG' (berubah)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks invertibel S ∈ GL_k(F_q), matriks generator baru G' = SG.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih S invertibel (atau terapkan urutan operasi baris elementer).
2. Hitung G' = SG atas F_q.
3. Periksa bahwa setiap baris G' masih di row(G) dan rank(G') = k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan G = [[1, 0, 1, 1], [0, 1, 1, 0]] atas F_2 dan S = [[1, 1], [0, 1]] (det(S) = 1 ≠ 0). Maka G' = SG = [[1, 1, 0, 1], [0, 1, 1, 0]]. Kedua matriks menghasilkan kode yang sama persis: {(0,0,0,0), (1,0,1,1), (0,1,1,0), (1,1,0,1)}, meskipun pesan (1,0) kini dipetakan ke (1,1,0,1).<br><strong>Latihan Mandiri:</strong> Jika S = [[1, 1], [1, 1]] atas F_2 diterapkan pada G di atas, apakah row(SG) tetap sama dengan row(G)? <em>Kunci:</em> Tidak, karena det(S) = 0 (S tidak invertibel), sehingga rank(SG) turun menjadi 1.</p>
<h4>Batas Cakupan</h4><p>Operasi hanya pada baris (perubahan basis); permutasi kolom yang menghasilkan kode ekuivalen dibahas pada Bab 7D.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan langsung menjadi alat utama menyusun bentuk sistematik pada Bab 7. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Elementary Row Operations).</p>
<h4>Kesalahan umum</h4><p>Menganggap perubahan basis baris tidak mengubah pasangan pesan-ke-kata kode padahal hanya himpunan C yang tetap.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Bentuk sistematik dan pemulihan pesan</h2></summary>
<p><strong>Catatan:</strong> Bab 7 menguraikan bentuk standar/sistematik G = [I_k | A] yang menempatkan simbol pesan asli secara langsung di koordinat awal kata kode sehingga pemulihan pesan menjadi trivial.</p>
<details>
<summary><h3>A. Blok identitas pada G</h3></summary>
<p><strong>Catatan:</strong> Mengenal struktur matriks generator sistematik (bentuk standar) G = [I_k | A] dengan I_k matriks identitas k × k dan A matriks paritas k × (n - k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali dan menyusun matriks generator sistematik G = [I_k | A] serta membaca ukuran blok redundansi r = n - k.</p>
<h4>Poin bahasan</h4><ul><li>struktur blok G = [I_k | A] dengan I_k ∈ F_q^{k × k} dan A ∈ F_q^{k × (n-k)}</li><li>arti koordinat informasi (k posisi pertama) dan koordinat paritas (n - k posisi terakhir)</li><li>kemudahan konstruksi matriks pemeriksa paritas H = [-A^T | I_{n-k}]</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bentuk standar G = [I_k | A], matriks identitas I_k, matriks paritas A berukuran k × (n - k).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa k kolom pertama matriks G.
2. Jika membentuk matriks identitas I_k, pisahkan sisa n - k kolom sebagai blok A.
3. Catat dimensi k dan redundansi r = n - k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Matriks G = [[1, 0, 0, 1, 1], [0, 1, 0, 1, 0], [0, 0, 1, 0, 1]] atas F_2 sudah dalam bentuk sistematik [I_3 | A] dengan k = 3, n = 5, redundansi r = 2, dan blok A = [[1, 1], [1, 0], [0, 1]].<br><strong>Latihan Mandiri:</strong> Untuk kode terner [6, 2, d]_3 dalam bentuk sistematik G = [I_2 | A], berapakah ukuran matriks identitas I_2 dan matriks paritas A? <em>Kunci:</em> I_2 berukuran 2 × 2 dan A berukuran 2 × 4.</p>
<h4>Batas Cakupan</h4><p>Membatasi pada bentuk standar kiri [I_k | A]; posisi identitas tersebar dibahas pada Subbab 7B dan 7D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan perubahan basis Bab 6E dan menyiapkan pemulihan pesan pada Subbab 7B. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Standard Form).</p>
<h4>Kesalahan umum</h4><p>Menulis dimensi matriks A sebagai k × n alih-alih k × (n - k).</p>
</details>
<details>
<summary><h3>B. Penyusunan koordinat pesan</h3></summary>
<p><strong>Catatan:</strong> Melihat secara langsung bagaimana encoding sistematik c = m[I_k | A] = [m | mA] menempatkan simbol pesan asli tanpa distorsi di dalam kata kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan encoding dan pemulihan pesan (un-encoding) langsung dengan membaca koordinat informasi dari kata kode sah.</p>
<h4>Poin bahasan</h4><ul><li>identitas perkalian blok: c = m[I_k | A] = (m_1, ..., m_k, p_1, ..., p_{n-k})</li><li>setiap bit paritas p_j adalah kombinasi linear koordinat pesan dari kolom ke-j blok A</li><li>pemulihan pesan langsung: cukup baca himpunan indeks informasi I</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pesan m ∈ F_q^k, vektor paritas p = mA ∈ F_q^{n-k}, himpunan indeks informasi I = {1, ..., k}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung p = mA (mod q).
2. Gabungkan m dan p menjadi c = (m | p).
3. Untuk memulihkan pesan dari c yang sah, ekstrak koordinat pada indeks I.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Dengan G = [I_3 | A] dari Subbab 7A dan pesan m = (1, 0, 1), paritas p = mA = (1·1 + 0·1 + 1·0, 1·1 + 0·0 + 1·1) = (1, 0) mod 2. Kata kode adalah c = (1, 0, 1, 1, 0). Pemulihan pesan cukup membaca 3 bit pertama: (1, 0, 1).<br><strong>Latihan Mandiri:</strong> Jika diterima kata kode sah c = (0, 1, 1, 1, 1) dari encoder sistematik [I_3 | A] di atas, apakah pesan aslinya? Verifikasi paritasnya! <em>Kunci:</em> Pesan m = (0, 1, 1). Cek paritas: (0,1,1)A = (1+0, 0+1) = (1, 1) cocok dengan 2 bit terakhir.</p>
<h4>Batas Cakupan</h4><p>Pemulihan pesan langsung hanya sah apabila c bebas error atau sudah dikoreksi oleh decoder.</p>
<h4>Keterkaitan</h4><p>Mengikuti Subbab 7A dan dilanjutkan teknik reduksi Gauss penuh pada Subbab 7C. Sumber: Ling &amp; Xing (2004), Bab 4.3 (Systematic Encoding).</p>
<h4>Kesalahan umum</h4><p>Langsung mengambil k bit pertama dari kata diterima r yang belum dikoreksi error-nya dan menganggapnya pesan benar.</p>
</details>
<details>
<summary><h3>C. Reduksi baris ekuivalen</h3></summary>
<p><strong>Catatan:</strong> Mengubah matriks generator sembarang G (rank k) menjadi bentuk eselon baris tereduksi (RREF) atas F_q menggunakan eliminasi Gauss-Jordan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi matriks generator tak sistematik menjadi RREF yang memunculkan k kolom pivot satuan.</p>
<h4>Poin bahasan</h4><ul><li>prosedur eliminasi Gauss-Jordan atas F_q: normalisasi pivot menjadi 1 lalu nolkan atas-bawah pivot</li><li>identifikasi himpunan k kolom pivot sebagai himpunan informasi</li><li>pemastian bahwa seluruh baris kode asli tetap terjaga setelah reduksi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks eselon baris tereduksi RREF(G), himpunan indeks kolom pivot P = {j_1, ..., j_k}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih pivot tak nol di kolom paling kiri yang belum diproses dan normalkan dengan inversnya di F_q.
2. Eliminasi seluruh entri lain di kolom pivot menjadi 0.
3. Ulangi hingga seluruh k baris memiliki pivot 1.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan G = [[1, 1, 0, 1], [1, 0, 1, 0]] atas F_2. Lakukan R_2 ← R_2 + R_1: diperoleh [[1, 1, 0, 1], [0, 1, 1, 1]]. Lakukan R_1 ← R_1 + R_2: diperoleh RREF(G) = [[1, 0, 1, 0], [0, 1, 1, 1]], yang langsung berbentuk sistematik [I_2 | A] dengan A = [[1, 0], [1, 1]].<br><strong>Latihan Mandiri:</strong> Reduksi matriks G = [[1, 2, 1], [1, 0, 2]] atas F_3 menjadi bentuk sistematik [I_2 | A]! <em>Kunci:</em> R_2 ← R_2 - R_1 = (0, 1, 1); R_1 ← R_1 - 2R_2 = (1, 0, 2). Hasil: [[1, 0, 2], [0, 1, 1]].</p>
<h4>Batas Cakupan</h4><p>Jika kolom pivot tidak berada di k posisi pertama, diperlukan permutasi kolom (Subbab 7D).</p>
<h4>Keterkaitan</h4><p>Menjalankan prosedur perubahan basis Bab 6E untuk kasus umum sebelum permutasi di Subbab 7D. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (RREF Reduction).</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan baris pivot dengan invers perkalian di F_q (misalnya invers 2 mod 3 adalah 2) saat q > 2.</p>
</details>
<details>
<summary><h3>D. Permutasi koordinat</h3></summary>
<p><strong>Catatan:</strong> Menerapkan permutasi kolom pada RREF(G) agar k kolom pivot berpindah ke posisi kiri sehingga terbentuk kode ekuivalen dalam bentuk standar [I_k | A].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan permutasi kolom σ untuk memindahkan kolom pivot ke depan dan menjaga catatan permutasi invers σ^{-1}.</p>
<h4>Poin bahasan</h4><ul><li>definisi dua kode ekuivalen secara permutasi: C' = σ(C)</li><li>sifat invarian: permutasi koordinat mempertahankan n, k, dan d_min (serta distribusi bobot)</li><li>keharusan menyimpan permutasi invers σ^{-1} bila ingin kembali ke urutan koordinat kode asli</li></ul>
<h4>Definisi &amp; notasi</h4><p>Permutasi kolom σ ∈ S_n, matriks permutasi P_σ, kode ekuivalen C' = { c P_σ : c ∈ C }.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Temukan posisi k kolom pivot pada RREF(G).
2. Susun permutasi kolom σ yang memindahkan kolom pivot ke indeks 1, ..., k.
3. Terapkan permutasi yang sama pada kolom G dan catat σ^{-1}.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan RREF(G) = [[1, 1, 0, 1], [0, 0, 1, 1]] atas F_2. Kolom pivotnya berada di indeks 1 dan 3 (bukan 1 dan 2). Tukar kolom 2 dan kolom 3 (permutasi σ = (2 3)) sehingga diperoleh G' = [[1, 0, 1, 1], [0, 1, 0, 1]] = [I_2 | A]. Kedua kode C dan C' sama-sama berparameter [4, 2, 2]_2.<br><strong>Latihan Mandiri:</strong> Jika RREF(G) berukuran 2 × 5 memiliki kolom pivot di posisi 2 dan 5, sebutkan urutan kolom baru (i_1, i_2, i_3, i_4, i_5) untuk membentuk [I_2 | A]! <em>Kunci:</em> (2, 5, 1, 3, 4).</p>
<h4>Batas Cakupan</h4><p>Hanya membahas permutasi koordinat (isometri permutasi); ekuivalensi monomial (skalar kolom) dibahas pada kajian lanjutan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 7C dan menyiapkan batas penerapan bentuk sistematik pada Subbab 7E. Sumber: Ling &amp; Xing (2004), Bab 4.3 (Equivalent Codes and Standard Form).</p>
<h4>Kesalahan umum</h4><p>Menukar kolom matriks generator secara bebas lalu mengklaim himpunan vektor C tidak berubah, padahal C berubah menjadi kode ekuivalen C'.</p>
</details>
<details>
<summary><h3>E. Batas bentuk sistematik</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa tidak setiap kode linear langsung memiliki I_k di k posisi pertama tanpa permutasi kolom, serta memilih himpunan informasi yang tepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan contoh kode linear yang tidak memiliki blok I_k pada posisi awal dan menjelaskan akibat ketergantungan kolom.</p>
<h4>Poin bahasan</h4><ul><li>syarat keberadaan bentuk [I_k | A] tanpa permutasi: k kolom pertama dari G harus bebas linear</li><li>contoh kegagalan saat ada koordinat selalu nol (zero coordinate) di posisi awal</li><li>pentingnya fleksibilitas memilih information set (himpunan informasi) non-konsekutif</li></ul>
<h4>Definisi &amp; notasi</h4><p>Submatriks kiri k × k dari G yaitu G_L, determinan det(G_L).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil k kolom pertama dari G sebagai submatriks G_L.
2. Hitung det(G_L) atas F_q.
3. Jika det(G_L) = 0, bentuk standar [I_k | A] tidak ada tanpa permutasi kolom.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode linear C direntang oleh G = [[0, 1, 1], [0, 0, 1]] atas F_2. Dua kolom pertamanya adalah [[0, 1], [0, 0]] dengan determinan 0 (kolom pertama selalu 0). Tidak mungkin melakukan operasi baris apa pun agar G berubah menjadi [I_2 | A] tanpa memindahkan kolom 1 ke belakang.<br><strong>Latihan Mandiri:</strong> Diberikan G = [[1, 1, 0, 1], [1, 1, 1, 0]] atas F_2. Apakah bentuk [I_2 | A] bisa dicapai tanpa permutasi kolom? Jelaskan! <em>Kunci:</em> Tidak bisa, karena submatriks dua kolom pertamanya [[1, 1], [1, 1]] berdeterminan 0 (kolom 1 dan 2 identik).</p>
<h4>Batas Cakupan</h4><p>Menutup analisis bentuk sistematik generator sebelum beralih ke representasi ganda menggunakan matriks pemeriksa paritas H.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantarkan konsep matriks pemeriksa paritas H pada Bab 8. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Information Sets).</p>
<h4>Kesalahan umum</h4><p>Memaksakan eliminasi baris berkali-kali pada matriks dengan kolom awal bergantung linear berharap muncul matriks identitas.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Matriks pemeriksa paritas</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mendefinisikan kode linear C sebagai ruang nol (kernel) matriks pemeriksa paritas H berukuran (n - k) × n, memverifikasi syarat ortogonalitas GH^T = 0, serta menghubungkan kolom-kolom H dengan jarak minimum kode.</p>
<details>
<summary><h3>A. Kernel matriks H</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan kode linear C sebagai himpunan seluruh vektor x ∈ F_q^n yang memenuhi Hx^T = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan keanggotaan dan menyusun daftar kata kode dari persamaan sistem linear homogen Hx^T = 0.</p>
<h4>Poin bahasan</h4><ul><li>definisi C = ker(H) = { x ∈ F_q^n : Hx^T = 0 }</li><li>peran setiap baris H sebagai persamaan kendala paritas linear</li><li>perbedaan kernel kanan Hx^T = 0 dengan ruang baris row(G)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks pemeriksa paritas H ∈ F_q^{(n-k) × n}, vektor uji x ∈ F_q^n, kernel ker(H).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalikan H dengan vektor kolom x^T atas F_q.
2. Uji apakah setiap entri hasil sama dengan 0 (mod q).
3. Himpunan semua solusi x adalah kode linear C.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan H = [[1, 1, 1, 0], [0, 1, 1, 1]] atas F_2. Persamaan paritasnya: x_1 + x_2 + x_3 = 0 dan x_2 + x_3 + x_4 = 0 (mod 2). Vektor x = (1, 1, 0, 1) menghasilkan Hx^T = (1+1+0, 1+0+1)^T = (0, 0)^T mod 2, jadi x ∈ C. Total terdapat 2^{4-2} = 4 kata kode: {(0,0,0,0), (1,1,0,1), (1,0,1,1), (0,1,1,0)}.<br><strong>Latihan Mandiri:</strong> Diberikan H = [[1, 2, 1]] atas F_3. Tentukan apakah x = (2, 1, 2) anggota ker(H)! <em>Kunci:</em> Hx^T = 1·2 + 2·1 + 1·2 = 6 ≡ 0 (mod 3), ya x ∈ C.</p>
<h4>Batas Cakupan</h4><p>Fokus pada definisi kernel H; pembuatan tabel syndrome untuk error dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Melengkapi representasi matriks generator Bab 6 dan berpasangan dengan uji GH^T = 0 di Subbab 8B. Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Parity-Check Matrices).</p>
<h4>Kesalahan umum</h4><p>Menganggap C adalah ruang baris row(H), padahal row(H) adalah kode dual C^⊥ (Bab 13).</p>
</details>
<details>
<summary><h3>B. Pemeriksaan GH^T=0</h3></summary>
<p><strong>Catatan:</strong> Membuktikan dan menggunakan identitas GH^T = 0 untuk memastikan H merupakan matriks pemeriksa paritas yang sah bagi kode ber-generator G.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan H = [-A^T | I_{n-k}] dari G = [I_k | A] dan memverifikasi GH^T = 0.</p>
<h4>Poin bahasan</h4><ul><li>teorema konstruksi sistematik: jika G = [I_k | A] maka H = [-A^T | I_{n-k}]</li><li>pembuktian aljabar: GH^T = [I_k | A] [ -A ; I_{n-k} ] = -A + A = 0</li><li>pengecekan dua syarat: GH^T = 0 dan rank(H) = n - k</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks generator G (k × n), matriks pemeriksa paritas H ((n-k) × n), matriks nol 0_{k × (n-k)}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Dari G = [I_k | A], bentuk transpos -A^T (di F_2 tanda minus hilang karena -1 = 1).
2. Tempelkan blok identitas I_{n-k} di kanan: H = [-A^T | I_{n-k}].
3. Kalikan GH^T atas F_q dan pastikan seluruh entri bernilai 0.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Dari G = [[1, 0, 1, 1], [0, 1, 1, 2]] atas F_3 (di mana A = [[1, 1], [1, 2]]), hitung -A^T = [[2, 2], [2, 1]] mod 3, sehingga H = [[2, 2, 1, 0], [2, 1, 0, 1]]. Verifikasi GH^T: baris 1 · baris 1 H = 2 + 0 + 1 + 0 = 3 ≡ 0; baris 1 · baris 2 H = 2 + 0 + 0 + 1 = 3 ≡ 0; baris 2 · baris 1 H = 0 + 2 + 1 + 0 = 3 ≡ 0; baris 2 · baris 2 H = 0 + 1 + 0 + 2 = 3 ≡ 0 (mod 3). Terbukti GH^T = 0.<br><strong>Latihan Mandiri:</strong> Bentuk H dari G = [[1, 0, 0, 1, 1], [0, 1, 0, 1, 0], [0, 0, 1, 0, 1]] atas F_2 dan periksa GH^T = 0! <em>Kunci:</em> H = [[1, 1, 0, 1, 0], [1, 0, 1, 0, 1]]; perkalian setiap baris G dengan setiap baris H menghasilkan 0 mod 2.</p>
<h4>Batas Cakupan</h4><p>Tidak cukup hanya GH^T = 0; harus disertai rank(H) = n - k agar ker(H) tidak lebih besar daripada C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A dan diperdalam analisis rank pada Subbab 8C. Sumber: Ling &amp; Xing (2004), Bab 4.4 (Theorem 4.4.1: Standard Parity-Check Matrix).</p>
<h4>Kesalahan umum</h4><p>Lupa memberi tanda negatif (-A^T) saat bekerja di lapangan selain biner seperti F_3 atau F_5.</p>
</details>
<details>
<summary><h3>C. Rank H dan redundansi</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan peringkat matriks H dengan dimensi kode k dan jumlah simbol redundansi r = n - k melalui teorema peringkat-nulitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dimensi kode k = n - rank(H) dan mendeteksi persamaan paritas yang redundan (bergantung linear).</p>
<h4>Poin bahasan</h4><ul><li>teorema peringkat-nulitas: dim(ker(H)) = n - rank(H) = k</li><li>definisi redundansi r = n - k = rank(H)</li><li>penghapusan baris bergantung linear pada H tanpa mengubah kode C = ker(H)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peringkat rank(H), panjang blok n, dimensi kode k = n - rank(H), redundansi r = n - k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Reduksi baris H atas F_q ke bentuk eselon baris.
2. Hitung banyaknya baris tak nol sebagai rank(H).
3. Hitung dimensi kode k = n - rank(H).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Matriks H = [[1, 0, 1, 0], [0, 1, 0, 1], [1, 1, 1, 1]] atas F_2 memiliki 3 baris tertulis, tetapi R_3 = R_1 + R_2 mod 2. Jadi rank(H) = 2 (bukan 3), redundansi sejati r = 2, dan dimensi kode C adalah k = 4 - 2 = 2 (4 kata kode, bukan 2).<br><strong>Latihan Mandiri:</strong> Sebuah matriks pemeriksa paritas berukuran 5 × 9 atas F_2 ternyata memiliki rank(H) = 4. Berapakah dimensi k dan banyaknya kata kode M = |C|? <em>Kunci:</em> k = 9 - 4 = 5; M = 2^5 = 32 kata kode.</p>
<h4>Batas Cakupan</h4><p>Fokus pada hubungan rank dan dimensi untuk kode linear atas lapangan F_q.</p>
<h4>Keterkaitan</h4><p>Menjaga konsistensi dimensi Subbab 8B dan mendasari uji jarak kolom di Subbab 8D. Sumber: van Lint (1999), Bab 3.2 (Rank-Nullity for Parity Checks).</p>
<h4>Kesalahan umum</h4><p>Menulis k = n - (jumlah baris tertulis pada H) tanpa membuang baris yang bergantung linear.</p>
</details>
<details>
<summary><h3>D. Kolom pemeriksa paritas</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan jarak minimum d_min kode linear dengan kebebasan linear kolom-kolom matriks pemeriksa paritas H.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan jarak minimum d_min langsung dari himpunan terkecil kolom-kolom H yang bergantung linear.</p>
<h4>Poin bahasan</h4><ul><li>teorema utama: C = ker(H) memiliki jarak minimum d ⇔ setiap d - 1 kolom H bebas linear dan terdapat d kolom H yang bergantung linear</li><li>syarat d ≥ 2: tidak ada kolom nol pada H</li><li>syarat d ≥ 3 (koreksi 1 error): tidak ada kolom nol dan tidak ada dua kolom yang merupakan kelipatan skalar satu sama lain</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kolom-kolom h_1, h_2, ..., h_n ∈ F_q^{n-k} dari matriks H.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa ada tidaknya kolom nol (jika ada, d = 1).
2. Periksa ada tidaknya dua kolom berkelipatan skalar (jika ada, d = 2).
3. Lanjutkan memeriksa kombinasi 3 kolom, 4 kolom, dst. sampai ditemukan jumlah terkecil kolom yang bergantung linear.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada matriks H = [[1, 1, 0, 1, 0], [1, 0, 1, 0, 1]] atas F_2 (n = 5, r = 2): tidak ada kolom nol dan tidak ada kolom kembar di 3 kolom pertama? Perhatikan kolom 1 = (1,1)^T, kolom 2 = (1,0)^T, kolom 3 = (0,1)^T, kolom 4 = (1,0)^T. Karena kolom 2 = kolom 4, maka h_2 + h_4 = 0, sehingga terdapat kata kode berbobot 2 yaitu (0,1,0,1,0) dan d_min = 2.<br><strong>Latihan Mandiri:</strong> Berapa jarak minimum kode biner dengan H = [[1,0,1,1], [0,1,1,1]] atas F_2? <em>Kunci:</em> Kolom 3 dan kolom 4 identik (h_3 + h_4 = 0), tidak ada kolom nol, jadi d_min = 2.</p>
<h4>Batas Cakupan</h4><p>Sangat efektif untuk d_min kecil (d = 2, 3, 4); untuk n dan d besar pencarian eksak menjadi masalah NP-hard.</p>
<h4>Keterkaitan</h4><p>Mengaitkan H dengan sertifikasi jarak minimum (Bab 4E) dan langsung dipakai pada kode Hamming (Bab 12). Sumber: Huffman &amp; Pless (2003), Bab 1.5 (Theorem 1.5.5: Minimum Distance from Columns of H).</p>
<h4>Kesalahan umum</h4><p>Pada kode non-biner (seperti F_3), lupa memeriksa apakah dua kolom merupakan kelipatan skalar (misal (1,2)^T dan (2,1)^T = 2(1,2)^T mod 3).</p>
</details>
<details>
<summary><h3>E. Membership sebagai sertifikat</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan persamaan Hc^T = 0 sebagai sertifikat ringkas dan cepat untuk memverifikasi keanggotaan sebuah kata kode tanpa menelusuri seluruh M = q^k elemen C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Hc^T sebagai bukti positif (anggota sah) atau saksi penolakan (bukan anggota) beserta kompleksitas hitungnya.</p>
<h4>Poin bahasan</h4><ul><li>perbandingan kompleksitas uji keanggotaan: enumerasi O(q^k · n) vs perkalian Hc^T sebesar O((n-k) · n)</li><li>sertifikat positif: Hc^T = 0 menjamin c ∈ C</li><li>sertifikat negatif: satu saja baris h_i dengan h_i · c ≠ 0 sudah cukup membuktikan c ∉ C</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor uji r ∈ F_q^n, baris pemeriksa ke-i yaitu h_i, produk titik h_i · r.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalikan baris demi baris matriks H dengan vektor kolom r^T mod q.
2. Segera hentikan dengan kesimpulan r ∉ C bila ditemukan satu baris dengan hasil ≠ 0.
3. Bila semua n - k baris bernilai 0, r tersertifikasi sebagai anggota C.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode Hamming [7, 4, 3]_2 dengan H berukuran 3 × 7 (H = [[1,0,0,1,1,0,1], [0,1,0,1,0,1,1], [0,0,1,0,1,1,1]] atas F_2), menguji apakah r = (1, 0, 1, 0, 1, 0, 1) sah hanya perlu 3 hasil kali titik: baris 1 memberi 1+0+1 = 0, baris 2 memberi 0+1 = 1 ≠ 0. Baris kedua langsung menjadi sertifikat penolakan r ∉ C tanpa perlu memeriksa 16 kata kode.<br><strong>Latihan Mandiri:</strong> Berapa banyak perkalian baris-kolom yang cukup untuk membuktikan sebuah vektor bukan anggota kode [63, 57, 3]_2 (M = 2^57)? <em>Kunci:</em> Paling banyak n - k = 6 baris pemeriksa paritas (dan bisa berhenti di baris pertama yang tidak nol).</p>
<h4>Batas Cakupan</h4><p>Sertifikat Hc^T = 0 membuktikan keanggotaan sah, bukan bahwa pesan tidak mengalami error berbobot besar (error yang kebetulan berupa kata kode lain).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar konsep syndrome H r^T sebagai penanda kelas error pada Bab 9. Sumber: Ling &amp; Xing (2004), Bab 4.4 (Parity-Check Certification).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa jika Hr^T = 0 maka pasti tidak ada error transmisi, padahal vektor error e ∈ C tetap menghasilkan syndrome nol.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Syndrome sebagai kelas error</h2></summary>
<p><strong>Catatan:</strong> Bab 9 memformalkan syndrome s = Hr^T sebagai hasil proyeksi yang hanya bergantung pada vektor error e, memetakan error satu bit ke kolom matriks H, serta mengkaji tabrakan syndrome dan makna syndrome nol.</p>
<details>
<summary><h3>A. Syndrome sebuah kata diterima</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan syndrome s(r) = Hr^T ∈ F_q^{n-k} untuk setiap vektor diterima r = c + e di F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung syndrome s = Hr^T atas F_q dari matriks pemeriksa paritas H dan vektor diterima r.</p>
<h4>Poin bahasan</h4><ul><li>definisi syndrome s = Hr^T sebagai vektor kolom sepanjang r_par = n - k</li><li>banyaknya kemungkinan syndrome berbeda adalah q^{n-k}</li><li>pengecekan dimensi: (n - k) × n dikali n × 1 menghasilkan (n - k) × 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syndrome s ∈ F_q^{n-k}, kata diterima r = c + e ∈ F_q^n, matriks H ∈ F_q^{(n-k) × n}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis vektor diterima r sebagai vektor kolom r^T.
2. Hitung setiap entri s_i = sum_j H_{ij} r_j (mod q).
3. Laporkan s = (s_1, ..., s_{n-k})^T.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Diberikan H = [[1, 1, 0, 1, 0], [1, 0, 1, 0, 1]] atas F_2 dan kata diterima r = (1, 0, 1, 1, 0). Hasil s_1 = 1·1 + 1·0 + 0·1 + 1·1 + 0·0 = 2 ≡ 0 (mod 2), s_2 = 1·1 + 0·0 + 1·1 + 0·1 + 1·0 = 2 ≡ 0 (mod 2). Jadi s(r) = (0, 0)^T. Untuk r' = (1, 1, 1, 1, 0), s(r') = (1, 0)^T.<br><strong>Latihan Mandiri:</strong> Dengan H yang sama atas F_2, hitung syndrome untuk r = (0, 1, 1, 0, 0)! <em>Kunci:</em> s_1 = 1 mod 2, s_2 = 1 mod 2, sehingga s(r) = (1, 1)^T.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas perhitungan nilai syndrome; pemetaan ke coset leader dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4><p>Melanjutkan sertifikat Bab 8E dan menyiapkan sifat invariansi pada Subbab 9B. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Syndromes).</p>
<h4>Kesalahan umum</h4><p>Menulis syndrome sebagai vektor panjang n (bukan panjang redundansi n - k) atau salah mengurangkan modulo q.</p>
</details>
<details>
<summary><h3>B. Invariansi terhadap codeword</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sifat kunci bahwa syndrome hanya bergantung pada vektor error e dan tidak berubah terhadap kata kode pengirim c: H(c + e)^T = He^T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa s(r) = s(e) untuk semua c ∈ C dan memanfaatkannya dalam analisis error.</p>
<h4>Poin bahasan</h4><ul><li>derivasi: s(r) = H(c + e)^T = Hc^T + He^T = 0 + He^T = s(e)</li><li>arti: dua kata diterima r_1 dan r_2 memiliki syndrome sama jika dan hanya jika r_1 - r_2 ∈ C</li><li>peran invariansi dalam mereduksi ruang pencarian decoder dari q^n menjadi q^{n-k} syndrome</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kata kode c ∈ C, pola error e ∈ F_q^n, kata diterima r = c + e.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil sembarang c ∈ C dan pola error e.
2. Hitung s(c + e) dan s(e).
3. Konfirmasi keduanya identik karena Hc^T = 0.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Menggunakan H = [[1, 1, 0, 1, 0], [1, 0, 1, 0, 1]] atas F_2, ambil kata kode sah c = (1, 1, 0, 0, 1) (cek Hc^T = (1+1, 1+1)^T = (2, 2)^T ≡ (0, 0)^T mod 2) dan error e = (0, 0, 1, 0, 0). Kata diterima adalah r = c + e = (1, 1, 1, 0, 1). Syndrome-nya: s_1 = 1·1 + 1·1 + 0·1 + 1·0 + 0·1 = 2 ≡ 0 mod 2 dan s_2 = 1·1 + 0·1 + 1·1 + 0·0 + 1·1 = 3 ≡ 1 mod 2, sehingga s(r) = (0, 1)^T = s(e).<br><strong>Latihan Mandiri:</strong> Buktikan bahwa s(r_1) = s(r_2) ⇔ r_1 - r_2 ∈ C! <em>Kunci:</em> Hr_1^T = Hr_2^T ⇔ H(r_1 - r_2)^T = 0 ⇔ r_1 - r_2 ∈ ker(H) = C.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada saluran aditif di F_q^n; tidak berlaku bila error bersifat multiplikatif atau penghapusan panjang (insertion/deletion).</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa error satu bit langsung terbaca sebagai kolom H pada Subbab 9C. Sumber: Ling &amp; Xing (2004), Bab 4.6 (Syndrome Properties).</p>
<h4>Kesalahan umum</h4><p>Menganggap syndrome berubah bila pesan pengirim c diganti meskipun pola error e sama persis.</p>
</details>
<details>
<summary><h3>C. Kolom H sebagai single-error label</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa untuk error tunggal e = α·u_j (error besar α pada koordinat ke-j), syndrome tepat berupa kelipatan kolom ke-j dari H: s = α·h_j.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melokalisasi posisi error tunggal (dan nilai error α pada kode q-ary) dengan mencocokkan s terhadap kolom-kolom H.</p>
<h4>Poin bahasan</h4><ul><li>persamaan H(α·u_j)^T = α·h_j dengan u_j vektor basis standar ke-j</li><li>kasus biner (α = 1): syndrome s tepat sama dengan kolom ke-j dari H</li><li>syarat kelayakan label unik: tidak ada dua kolom H yang merupakan kelipatan skalar satu sama lain (d_min ≥ 3)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor basis standar u_j, magnitudo error α ∈ F_q \ {0}, kolom ke-j dari H yaitu h_j.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung syndrome s = Hr^T.
2. Bila s ≠ 0, cari pasangan (j, α) sehingga α·h_j = s.
3. Koreksi kata diterima dengan mengurangkan e = α·u_j: ĉ = r - α·u_j.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada matriks H kode Hamming [7, 4, 3]_2 dengan kolom-kolom biner dari 1 sampai 7: H = [[0,0,0,1,1,1,1], [0,1,1,0,0,1,1], [1,0,1,0,1,0,1]]. Jika syndrome yang terbaca adalah s = (1, 0, 1)^T (desimal 5), s tepat cocok dengan kolom ke-5 dari H, sehingga posisi error berada pada bit ke-5 (e = u_5).<br><strong>Latihan Mandiri:</strong> Atas F_3 dengan H = [[1, 0, 1, 1], [0, 1, 1, 2]], bila terbaca syndrome s = (2, 1)^T, temukan posisi j dan besar error α sehingga s = α·h_j mod 3! <em>Kunci:</em> Cek kolom 4: h_4 = (1, 2)^T, dan 2·(1, 2)^T = (2, 4)^T ≡ (2, 1)^T (mod 3). Jadi j = 4 dan α = 2.</p>
<h4>Batas Cakupan</h4><p>Berlaku hanya apabila diasumsikan paling banyak satu error terjadi (bobot error 1).</p>
<h4>Keterkaitan</h4><p>Menerapkan sifat invariansi Subbab 9B dan mendasari diskusi tabrakan syndrome di Subbab 9D. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Single-Error Syndromes).</p>
<h4>Kesalahan umum</h4><p>Pada kode non-biner, hanya mencari kolom H yang persis sama dengan s tanpa memeriksa kelipatan skalar α·h_j.</p>
</details>
<details>
<summary><h3>D. Tabrakan syndrome</h3></summary>
<p><strong>Catatan:</strong> Menganalisis fenomena tabrakan syndrome (syndrome collision): dua pola error berbeda e_1 ≠ e_2 menghasilkan syndrome yang identik jika dan hanya jika e_1 - e_2 ∈ C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun pasangan pola error berbeda yang memiliki syndrome sama dan menjelaskan batas identifikasi unik oleh syndrome.</p>
<h4>Poin bahasan</h4><ul><li>syarat tabrakan: s(e_1) = s(e_2) ⇔ e_1 - e_2 ∈ C</li><li>akibat pada kode biner d_min = 3: setiap error berbobot 2 pasti bertabrakan dengan salah satu error berbobot 1</li><li>mengapa decoder selalu memilih pola error berbobot terkecil di kelas tabrakan (coset leader)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua pola error berbeda e_1 ≠ e_2 dengan He_1^T = He_2^T.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil kata kode tak nol c ∈ C.
2. Pecah c menjadi c = e_1 - e_2 dengan bobot kecil (misal wt(e_1) = 1 dan wt(e_2) = 2).
3. Tunjukkan s(e_1) = s(e_2) sehingga keduanya tidak dapat dibedakan oleh H saja.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode Hamming [7, 4, 3]_2 dengan H = [[0,0,0,1,1,1,1], [0,1,1,0,0,1,1], [1,0,1,0,1,0,1]], kolom 1 + kolom 2 = (0,0,1)^T + (0,1,0)^T = (0,1,1)^T = kolom 3. Jadi pola error ganda e_2 = u_1 + u_2 memiliki syndrome (0,1,1)^T, bertabrakan persis dengan error tunggal e_1 = u_3.<br><strong>Latihan Mandiri:</strong> Jika sebuah kode linear memiliki n = 7 dan k = 4 (q = 2), mengapa secara prinsip sarang merpati (pigeonhole) tabrakan syndrome wajib terjadi untuk error berbobot ≥ 2? <em>Kunci:</em> Karena hanya ada 2^{7-4} = 8 nilai syndrome berbeda, yang sudah habis dipakai oleh 1 vektor nol dan 7 vektor error berbobot 1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada tabrakan aljabar dalam satu kode; pembuatan tabel coset leader dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9C dan membuka pemahaman makna syndrome nol di Subbab 9E. Sumber: Ling &amp; Xing (2004), Bab 4.6 (Syndrome Collisions).</p>
<h4>Kesalahan umum</h4><p>Mengira setiap pola error berbeda memiliki nilai syndrome yang unik.</p>
</details>
<details>
<summary><h3>E. Makna syndrome nol</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan secara cermat bahwa s(r) = 0 berarti r ∈ C, yang mencakup dua kemungkinan: tidak ada error (e = 0) atau terjadi error yang kebetulan berupa kata kode tak nol (e ∈ C \ {0}).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kepastian aljabar (r ∈ C) dari asumsi transmisi (e = 0) saat menerima syndrome nol.</p>
<h4>Poin bahasan</h4><ul><li>ekuivalensi eksak: Hr^T = 0 ⇔ r ∈ C ⇔ e ∈ C</li><li>error tak terdeteksi (undetected error): terjadi ketika e ∈ C dan e ≠ 0</li><li>batas bawah bobot error tak terdeteksi: wt_H(e) ≥ d_min</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syndrome nol s = 0, himpunan error tak terdeteksi C \ {0}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung s = Hr^T.
2. Jika s = 0, simpulkan r ∈ C.
3. Nyatakan bahwa tidak ada error berbobot < d_min yang terdeteksi; error berbobot ≥ d_min yang merupakan anggota C tidak dapat terdeteksi oleh H.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode pengulangan [3, 1, 3]_2 (C = {000, 111}), jika pengirim mengirim c = 000 dan terjadi 3 bit-flip sekaligus (e = 111), kata diterima r = 111 tetap memberi syndrome s = (0, 0)^T karena 111 ∈ C. Ini adalah error tak terdeteksi dengan bobot tepat d_min = 3.<br><strong>Latihan Mandiri:</strong> Berapakah bobot minimum yang harus dimiliki sebuah pola error agar tidak terdeteksi oleh kode [7, 4, 3]_2? <em>Kunci:</em> Karena d_min = 3, error tak terdeteksi terkecil harus memiliki bobot minimal 3 (karena harus merupakan kata kode tak nol di C).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan peluang error tak terdeteksi P_u(E) berbasis kanal BSC.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan menjadi dasar pengelompokan coset pada Bab 10. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Zero Syndrome and Undetected Errors).</p>
<h4>Kesalahan umum</h4><p>Menyatakan s(r) = 0 sebagai bukti mutlak bahwa transmisi bebas error 100% tanpa menyebut syarat e ∉ C \ {0}.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Coset, coset leader, dan decoding</h2></summary>
<p><strong>Catatan:</strong> Bab 10 merumuskan partisi ruang F_q^n menjadi q^{n-k} coset a + C, mengaitkan satu-ke-satu tiap coset dengan satu syndrome, menetapkan coset leader berbobot minimum, dan menguraikan prosedur serta batas tabel decoding syndrome.</p>
<details>
<summary><h3>A. Kesamaan coset dan selisih</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan coset a + C = { a + c : c ∈ C } sebagai kelas ekuivalensi dan memverifikasi kesamaan coset melalui syarat selisih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun elemen sebuah coset dan menguji apakah dua vektor a dan b berada pada coset yang sama.</p>
<h4>Poin bahasan</h4><ul><li>definisi coset a + C = { a + c : c ∈ C } dengan ukuran selalu tepat |C| = q^k</li><li>teorema kesamaan coset: a + C = b + C ⇔ a - b ∈ C</li><li>partisi ruang F_q^n menjadi tepat [F_q^n : C] = q^{n-k} coset saling lepas</li></ul>
<h4>Definisi &amp; notasi</h4><p>Coset a + C, perwakilan coset a ∈ F_q^n, jumlah coset q^{n-k}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Untuk dua vektor a dan b, hitung selisih d = a - b (mod q).
2. Uji apakah d ∈ C (cek Hd^T = 0).
3. Jika ya, maka a + C = b + C; jika tidak, keduanya berada di coset yang saling lepas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_2^4 dengan kode C = {0000, 1100, 0011, 1111} (M = 4), terdapat 2^4 / 4 = 4 coset. Coset dari a = 1000 adalah 1000 + C = {1000, 0100, 1011, 0111}. Vektor b = 0100 berada di coset yang sama karena a - b = 1100 ∈ C.<br><strong>Latihan Mandiri:</strong> Berapa banyak coset berbeda yang mempartisi ruang F_3^5 jika kode linear C berdimensi k = 3? <em>Kunci:</em> q^{n-k} = 3^{5-3} = 3^2 = 9 coset, masing-masing berisi 3^3 = 27 vektor.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur partisi grup aditif F_q^n/C; konstruksi tabel lookup penuh dibahas pada Subbab 10B–10E.</p>
<h4>Keterkaitan</h4><p>Menerapkan sifat invariansi syndrome Bab 9B ke bahasa coset pada Subbab 10B. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Cosets and Partitions).</p>
<h4>Kesalahan umum</h4><p>Menganggap coset non-trivial a + C juga merupakan subruang vektor, padahal a + C tidak memuat vektor nol.</p>
</details>
<details>
<summary><h3>B. Pemetaan syndrome ke coset</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bijeksi antara himpunan coset F_q^n / C dan himpunan seluruh vektor syndrome F_q^{n-k}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa dua vektor berada di coset yang sama jika dan hanya jika keduanya memiliki syndrome yang sama.</p>
<h4>Poin bahasan</h4><ul><li>teorema bijeksi: s(a) = s(b) ⇔ a - b ∈ C ⇔ a + C = b + C</li><li>semua vektor dalam satu coset a + C berbagi syndrome tunggal s = Ha^T</li><li>indeksasi tabel dekode syndrome berukuran q^{n-k} baris</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta bijeksi Φ : (F_q^n / C) → F_q^{n-k}, Φ(a + C) = Ha^T.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil vektor perwakilan tiap coset.
2. Hitung syndrome Ha^T untuk setiap coset.
3. Susun pemetaan satu-ke-satu syndrome s ↔ coset a + C.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Melanjutkan C = {0000, 1100, 0011, 1111} atas F_2 dengan H = [[1,1,0,0], [0,0,1,1]]: coset 0000+C memiliki syndrome (0,0)^T; coset 1000+C memiliki syndrome (1,0)^T; coset 0010+C memiliki syndrome (0,1)^T; coset 1010+C memiliki syndrome (1,1)^T. Keempat syndrome berbeda membentuk bijeksi lengkap.<br><strong>Latihan Mandiri:</strong> Jika sebuah kode linear [6, 3, 3]_2 memiliki syndrome s = (1, 0, 1)^T untuk r_1, dan vector r_2 juga berada di coset yang sama dengan r_1, berapa nilai syndrome r_2? <em>Kunci:</em> Tepat sama, yaitu s(r_2) = (1, 0, 1)^T.</p>
<h4>Batas Cakupan</h4><p>Bijeksi hanya berlaku penuh apabila H memiliki rank penuh n - k.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 10A ke pemilihan wakil berbobot minimum pada Subbab 10C. Sumber: Ling &amp; Xing (2004), Bab 4.6 (Theorem 4.6.2: Syndrome-Coset Bijection).</p>
<h4>Kesalahan umum</h4><p>Menyusun tabel syndrome yang mencantumkan seluruh q^n kata alih-alih satu wakil per coset (q^{n-k} baris).</p>
</details>
<details>
<summary><h3>C. Pemilihan leader minimum</h3></summary>
<p><strong>Catatan:</strong> Memilih coset leader e* dari setiap coset sebagai vektor dengan bobot Hamming paling kecil di dalam coset tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan bobot minimum suatu coset dan menentukan coset leader untuk kode-kode kecil.</p>
<h4>Poin bahasan</h4><ul><li>definisi coset leader: e* ∈ (a + C) dengan wt_H(e*) = min_{x ∈ a + C} wt_H(x)</li><li>leader untuk coset kode C itu sendiri selalu vektor nol 0</li><li>jaminan keunikan leader apabila bobot ≤ t_max = ⌊(d_min - 1)/2⌋</li></ul>
<h4>Definisi &amp; notasi</h4><p>Coset leader e*, bobot minimum coset wt_H(e*).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftar elemen coset a + C (untuk kode kecil) atau cari solusi bobot terkecil dari He^T = s.
2. Hitung bobot Hamming tiap elemen.
3. Pilih elemen dengan bobot minimum sebagai e*.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada coset 1000 + C = {1000, 0100, 1011, 0111} dari contoh Subbab 10A, bobotnya masing-masing 1, 1, 3, dan 3. Nilai bobot minimumnya adalah 1, sehingga coset leader dapat dipilih e* = 1000 (atau 0100; terjadi seri karena d_min = 2).<br><strong>Latihan Mandiri:</strong> Tentukan coset leader dan bobotnya untuk coset (1,1,0) + C dengan C = {(0,0,0), (1,1,1)} atas F_2! <em>Kunci:</em> Elemen coset = {(1,1,0), (0,0,1)} berbobot 2 dan 1; leader uniknya adalah (0,0,1) berbobot 1.</p>
<h4>Batas Cakupan</h4><p>Penentuan coset leader secara umum merupakan masalah sulit (NP-hard) untuk kode linear besar tanpa struktur tambahan.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemetaan Subbab 10B dan langsung digunakan untuk koreksi di Subbab 10D. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Coset Leaders).</p>
<h4>Kesalahan umum</h4><p>Memilih sembarang vektor pertama dari coset sebagai leader tanpa mengecek apakah ada vektor lain di coset yang bobotnya lebih kecil.</p>
</details>
<details>
<summary><h3>D. Koreksi setelah menemukan leader</h3></summary>
<p><strong>Catatan:</strong> Melaksanakan algoritma decoding syndrome lengkap: hitung s = Hr^T, cari leader e* untuk syndrome s, lalu hitung kata kode terkoreksi ĉ = r - e*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh langkah dekode syndrome dan memverifikasi bahwa ĉ ∈ C.</p>
<h4>Poin bahasan</h4><ul><li>prosedur 3 langkah syndrome decoding: (1) s = Hr^T, (2) cari e* dari tabel (s, e*), (3) ĉ = r - e*</li><li>bukti keabsahan: Hĉ^T = Hr^T - He*^T = s - s = 0 ⇒ ĉ ∈ C</li><li>kesetaraan hasil dengan nearest-neighbor decoding (meminimalkan d_H(r, c) = wt_H(r - c))</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kata diterima r, syndrome s, leader e*, kata kode hasil koreksi ĉ = r - e*.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung s = Hr^T mod q.
2. Cari baris tabel decoding berindeks s untuk membaca e*.
3. Kurangkan e* dari r (ĉ = r - e* mod q) dan pastikan Hĉ^T = 0.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode Hamming [7, 4, 3]_2 dengan H standar (kolom = representasi biner 1..7), diterima r = (1, 1, 0, 1, 1, 0, 1). Syndrome s = Hr^T = (1, 0, 1)^T (kolom 5), sehingga leader e* = (0, 0, 0, 0, 1, 0, 0). Koreksi: ĉ = r + e* = (1, 1, 0, 1, 0, 0, 1) mod 2. Cek: Hĉ^T = (0, 0, 0)^T.<br><strong>Latihan Mandiri:</strong> Atas F_3 dengan H = [[1, 0, 1, 1], [0, 1, 1, 2]] diterima r = (1, 0, 1, 0). Hitung syndrome s = Hr^T mod 3 dan kata kode terkoreksi ĉ = r - e* mod 3 jika leader-nya adalah e* = (0, 0, 0, 2)! <em>Kunci:</em> s = Hr^T = (1+1, 0+1)^T = (2, 1)^T (mod 3), sehingga ĉ = (1, 0, 1, 0) - (0, 0, 0, 2) = (1, 0, 1, 1) mod 3 (cek Hĉ^T = (1+1+1, 1+2)^T ≡ (0, 0)^T mod 3).</p>
<h4>Batas Cakupan</h4><p>Jika error sesungguhnya bukan leader cosetnya, dekode syndrome tetap menghasilkan kata kode sah namun salah (miscorrection).</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Subbab 10A–10C sebelum membahas batas ukuran tabel pada Subbab 10E. Sumber: Ling &amp; Xing (2004), Bab 4.6 (Syndrome Decoding Algorithm).</p>
<h4>Kesalahan umum</h4><p>Menambahkan e* alih-alih mengurangkan e* pada kode non-biner (F_3, F_5, dll.).</p>
</details>
<details>
<summary><h3>E. Batas tabel decoding</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pertumbuhan eksponensial ukuran tabel syndrome q^{n-k} yang membatasi penerapan tabel lookup pada kode ber-redundansi besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran tabel syndrome q^{n-k} dan menilai kapan metode tabel lookup tidak praktis lagi.</p>
<h4>Poin bahasan</h4><ul><li>jumlah baris tabel syndrome: q^{n-k}</li><li>kebutuhan memori praktis: jumlah baris dikali panjang n simbol</li><li>alasan perlunya algoritma dekode terstruktur (Hamming, siklik, Berlekamp-Massey, dll.) saat n - k besar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jumlah entri tabel N_tabel = q^{n-k}, ukuran memori n · q^{n-k} simbol.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung redundansi r = n - k.
2. Hitung N_tabel = q^r.
3. Bandingkan dengan batas memori komputasi praktis.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode Hamming [7, 4, 3]_2 memiliki r = 3, sehingga tabel syndrome hanya butuh 2^3 = 8 baris (sangat kecil). Kode Golay biner [23, 12, 7]_2 memiliki r = 11, sehingga tabel membutuhkan 2^{11} = 2.048 baris. Namun kode [127, 92, 11]_2 memiliki r = 35, sehingga tabel membutuhkan 2^{35} ≈ 3,43 × 10^{10} baris (tidak praktis disimpan).<br><strong>Latihan Mandiri:</strong> Bandingkan ukuran tabel syndrome (jumlah baris) antara kode biner [15, 11, 3]_2 dan kode terner [13, 10, 3]_3! <em>Kunci:</em> Biner: 2^{15-11} = 2^4 = 16 baris; terner: 3^{13-10} = 3^3 = 27 baris.</p>
<h4>Batas Cakupan</h4><p>Hanya mengukur ukuran memori tabel lookup syndrome penuh tanpa teknik kompresi.</p>
<h4>Keterkaitan</h4><p>Menutup analisis tabel dan membuka kasus khusus seri coset leader pada Subbab 10F. Sumber: Huffman &amp; Pless (2003), Bab 1.11 (Complexity of Syndrome Tables).</p>
<h4>Kesalahan umum</h4><p>Mengira ukuran tabel syndrome ditentukan oleh q^k (dimensi) bukan q^{n-k} (redundansi).</p>
</details>
<details>
<summary><h3>F. Tie coset leader dan decoding tidak unik</h3></summary>
<p><strong>Catatan:</strong> Mengkaji kasus seri (tie) ketika suatu coset memiliki lebih dari satu vektor berbobot minimum sehingga decoding tidak lagi unik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali coset yang memiliki tie leader dan menjelaskan hubungannya dengan ketidaksempurnaan kode (non-perfect code).</p>
<h4>Poin bahasan</h4><ul><li>contoh coset dengan ≥ 2 leader berbobot sama</li><li>kondisi pasti bebas tie untuk bobot ≤ t_max: d_min ≥ 2t_max + 1</li><li>mengapa kode sempurna (seperti Hamming) bebas tie sama sekali sedangkan kode umum sering mengalami tie pada bobot > t_max</li></ul>
<h4>Definisi &amp; notasi</h4><p>Himpunan kandidat leader minimum L(a + C) = argmin_{x ∈ a+C} wt_H(x), kasus tie |L| ≥ 2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Daftar semua vektor berbobot minimum dalam suatu coset.
2. Jika terdapat lebih dari satu vektor, tandai terjadi tie.
3. Dalam bounded-distance decoding, pilih mode tolak koreksi (erasure/failure) saat tie terjadi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode biner C = {0000, 1100, 0011, 1111} (d_min = 2), coset 1010 + C = {1010, 0110, 1001, 0101} memiliki keempat elemen berbobot 2 (tie empat arah). Di sisi lain, pada kode Hamming [7, 4, 3]_2, seluruh 7 coset nonnol memiliki tepat 1 leader berbobot 1 sehingga bebas tie.<br><strong>Latihan Mandiri:</strong> Sebuah kode linear biner [6, 3, 3]_2 memiliki 8 coset: 1 coset ber-leader nol, 6 coset ber-leader tunggal berbobot 1. Berapa bobot minimum leader pada 1 coset tersisa, dan apakah mungkin terjadi tie di coset ke-8 tersebut? <em>Kunci:</em> Karena semua vektor berbobot 0 dan 1 (total 7 vektor) sudah terpakai, leader coset ke-8 pasti berbobot ≥ 2 (umumnya terjadi tie di bobot 2).</p>
<h4>Batas Cakupan</h4><p>Menutup kajian decoding coset sebelum menghitung batas kepadatan ruang pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan menghubungkan keunikan leader dengan volume bola Hamming pada Bab 11. Sumber: Ling &amp; Xing (2004), Bab 4.6 (Non-unique Coset Leaders).</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap coset di semua kode linear selalu memiliki tepat satu coset leader yang unik.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Batas packing Hamming</h2></summary>
<p><strong>Catatan:</strong> Bab 11 menurunkan batas atas kombinatorial volume bola Hamming (sphere-packing bound), membedakan syarat perlu vs syarat cukup, serta mengkarakterisasi kode sempurna (perfect codes).</p>
<details>
<summary><h3>A. Ukuran bola radius t</h3></summary>
<p><strong>Catatan:</strong> Menghitung volume bola Hamming tertutup V_q(n, t) = |B_t(x)| sebagai jumlah banyaknya kata di F_q^n yang berjarak paling banyak t dari x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung secara tepat V_q(n, t) = sum_{i=0}^t C(n, i) (q - 1)^i untuk sembarang q, n, dan t.</p>
<h4>Poin bahasan</h4><ul><li>banyaknya kata berjarak tepat i dari x: pilih i dari n posisi C(n, i), lalu isi tiap posisi dengan q - 1 simbol lain</li><li>rumus volume bola: V_q(n, t) = sum_{i=0}^t C(n, i) (q - 1)^i</li><li>sifat independensi pusat bola akibat invariansi translasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume bola Hamming V_q(n, t), koefisien binomial C(n, i), orde alfabet q.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung C(n, i) · (q - 1)^i untuk setiap i = 0, 1, ..., t.
2. Jumlahkan seluruh suku tersebut dari i = 0 hingga i = t.
3. Catat hasil sebagai V_q(n, t).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk q = 2, n = 7, t = 1: V_2(7, 1) = C(7, 0)·1^0 + C(7, 1)·1^1 = 1 + 7 = 8. Untuk q = 3, n = 4, t = 1: V_3(4, 1) = C(4, 0)·2^0 + C(4, 1)·2^1 = 1 + 8 = 9.<br><strong>Latihan Mandiri:</strong> Hitung volume bola Hamming V_2(5, 2) dan V_3(3, 1)! <em>Kunci:</em> V_2(5, 2) = 1 + 5 + 10 = 16; V_3(3, 1) = 1 + 3·2 = 7.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada bola metrik Hamming; bola metrik Lee memiliki rumus volume yang berbeda.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perhitungan total volume gabungan bola pada Subbab 11B. Sumber: Huffman &amp; Pless (2003), Bab 1.12 (Hamming Sphere Volume).</p>
<h4>Kesalahan umum</h4><p>Lupa faktor (q - 1)^i ketika menghitung volume bola pada alfabet non-biner (q ≥ 3).</p>
</details>
<details>
<summary><h3>B. Bola di sekitar codeword</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan M bola Hamming saling lepas berjari-jari t = ⌊(d - 1)/2⌋ di sekitar seluruh kata kode C ⊆ F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung total banyaknya vektor yang tercakup oleh seluruh bola dekode unik M · V_q(n, t).</p>
<h4>Poin bahasan</h4><ul><li>keterpisahan bola B_t(c) untuk semua c ∈ C ketika t = ⌊(d - 1)/2⌋</li><li>luas cakupan total = |⋃_{c ∈ C} B_t(c)| = M · V_q(n, t)</li><li>vektor yang tidak tercakup (sisa ruang q^n - M·V_q(n, t))</li></ul>
<h4>Definisi &amp; notasi</h4><p>Total volume terpakai M · V_q(n, t), sisa ruang ambien q^n - M · V_q(n, t).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan t = ⌊(d - 1)/2⌋.
2. Hitung V_q(n, t).
3. Kalikan dengan M = |C| untuk memperoleh total ruang yang tertutup bola.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode pengulangan biner [5, 1, 5]_2 (M = 2, t = 2): V_2(5, 2) = 1 + 5 + 10 = 16, sehingga total cakupan bola adalah 2 × 16 = 32 = 2^5 (tidak ada sisa ruang). Untuk kode [6, 3, 3]_2 (M = 8, t = 1): V_2(6, 1) = 7, sehingga cakupan total 8 × 7 = 56 dari 64 vektor (sisa 8 vektor tak tercakup).<br><strong>Latihan Mandiri:</strong> Berapa vektor di F_2^4 yang tidak tercakup oleh bola berjari-jari t = 1 di sekitar kode pengulangan [4, 1, 4]_2? <em>Kunci:</em> M = 2, V_2(4, 1) = 5, tercakup = 10, sisa = 16 - 10 = 6 vektor.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup bola tumpang tindih untuk radius > t_max.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 11A dan menghasilkan ketaksamaan packing pada Subbab 11C. Sumber: Ling &amp; Xing (2004), Bab 5.2 (Disjoint Balls Around Codewords).</p>
<h4>Kesalahan umum</h4><p>Mengambil radius t = d - 1 (radius deteksi) alih-alih t = ⌊(d - 1)/2⌋ (radius koreksi) dalam perhitungan packing.</p>
</details>
<details>
<summary><h3>C. Inequality packing</h3></summary>
<p><strong>Catatan:</strong> Merumuskan ketaksamaan Hamming (sphere-packing bound): M · V_q(n, t) ≤ q^n sebagai batas atas mutlak bagi ukuran kode M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji kemustahilan eksistensi suatu kode (n, M, d)_q menggunakan ketaksamaan packing Hamming.</p>
<h4>Poin bahasan</h4><ul><li>pernyataan teorema: setiap kode (n, M, d)_q dengan t = ⌊(d - 1)/2⌋ memenuhi M ≤ q^n / V_q(n, t)</li><li>bentuk khusus kode linear [n, k, d]_q: V_q(n, t) ≤ q^{n-k}</li><li>penggunaan untuk menolak parameter kode yang mustahil ada</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas atas Hamming A_q(n, d) ≤ ⌊q^n / V_q(n, t)⌋.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung t = ⌊(d - 1)/2⌋ dan V_q(n, t).
2. Hitung batas atas M_max = ⌊q^n / V_q(n, t)⌋.
3. Bila M yang diklaim > M_max, pastikan kode tersebut mustahil ada.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Mungkinkah terdapat kode linear biner [6, 4, 3]_2? Di sini t = 1, V_2(6, 1) = 7, M = 2^4 = 16, dan q^n = 2^6 = 64. Uji packing: M · V_2(6, 1) = 16 × 7 = 112 > 64. Karena melanggar batas packing, kode [6, 4, 3]_2 mustahil ada.<br><strong>Latihan Mandiri:</strong> Gunakan batas packing Hamming untuk menguji apakah kode biner (8, 32, 3)_2 mungkin ada! <em>Kunci:</em> t = 1, V_2(8, 1) = 9, M · V = 32 × 9 = 288 > 2^8 = 256, jadi mustahil ada.</p>
<h4>Batas Cakupan</h4><p>Batas packing adalah salah satu dari beberapa batas klasik (Singleton, Plotkin, Griesmer, Gilbert-Varshamov).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti Subbab 11B dan mendefinisikan kasus kesamaan pada Subbab 11D. Sumber: van Lint (1999), Bab 5.2 (Theorem 5.2.3: Hamming Bound).</p>
<h4>Kesalahan umum</h4><p>Menerapkan batas packing untuk membuktikan eksistensi suatu kode hanya karena M · V ≤ q^n (lihat Subbab 11E).</p>
</details>
<details>
<summary><h3>D. Kasus kesamaan dan perfect code</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan kode sempurna (perfect code) sebagai kode yang mencapai kesamaan ketat M · V_q(n, t) = q^n dan mengenali contoh klasiknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu kode merupakan kode sempurna melalui uji kesamaan ketat pada batas packing.</p>
<h4>Poin bahasan</h4><ul><li>definisi perfect code: setiap vektor di F_q^n berada dalam tepat satu bola B_t(c) (M · V_q(n, t) = q^n)</li><li>daftar lengkap kode sempurna atas lapangan F_q (Teorema Tietäväinen–van Lint): trivial, pengulangan biner n ganjil, Hamming q-ary, serta Golay [23, 12, 7]_2 dan [11, 6, 5]_3</li><li>uji kesamaan numerik cepat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat kesamaan ketat M · sum_{i=0}^t C(n, i)(q-1)^i = q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung V_q(n, t) dengan t = ⌊(d - 1)/2⌋.
2. Uji apakah M · V_q(n, t) = q^n.
3. Jika sama persis, kode adalah kode sempurna.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Uji kode Golay biner [23, 12, 7]_2 (t = 3): V_2(23, 3) = C(23,0) + C(23,1) + C(23,2) + C(23,3) = 1 + 23 + 253 + 1771 = 2.048 = 2^{11}. Maka M · V = 2^{12} · 2^{11} = 2^{23} = q^n (sempurna). Demikian pula kode Golay terner [11, 6, 5]_3 (t = 2): V_3(11, 2) = 1 + 22 + 220 = 243 = 3^5, sehingga 3^6 · 3^5 = 3^{11} (sempurna).<br><strong>Latihan Mandiri:</strong> Buktikan kode Hamming terner [4, 2, 3]_3 merupakan kode sempurna! <em>Kunci:</em> t = 1, V_3(4, 1) = 1 + 4·2 = 9 = 3^2, M = 3^2, sehingga M · V = 3^4 = 81 = q^n.</p>
<h4>Batas Cakupan</h4><p>Teorema klasifikasi penuh Tietäväinen–van Lint disebut sebagai fakta konteks tanpa pembuktian panjang di luar tingkat pengantar.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 11C dan menjadi dasar pembuktian kode Hamming pada Bab 12. Sumber: Huffman &amp; Pless (2003), Bab 1.12 &amp; Bab 1.9 (Perfect Codes).</p>
<h4>Kesalahan umum</h4><p>Menganggap kode [7, 4, 3]_2 tidak sempurna atau salah menghitung kode pengulangan genap [4, 1, 4]_2 sebagai kode sempurna.</p>
</details>
<details>
<summary><h3>E. Keterbatasan bound sebagai perlu-syarat</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa batas packing Hamming hanyalah syarat perlu (necessary condition), bukan syarat cukup untuk menjamin eksistensi suatu kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberikan contoh tandingan parameter yang memenuhi ketaksamaan packing namun tetap tidak dapat dibangun sebagai kode.</p>
<h4>Poin bahasan</h4><ul><li>perbedaan logika: (kode ada ⇒ M·V ≤ q^n), bukan sebaliknya</li><li>contoh tandingan terkenal: kode biner (7, 16, 4)_2 atau kode (90, 2, ...); khususnya V_2(90, 2) = 4096 = 2^{12} memenuhi kesamaan tetapi kode sempurna [90, 78, 5]_2 tidak ada</li><li>pentingnya batas lain (Plotkin, Griesmer) untuk menyaring kandidat</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat perlu (necessary) vs syarat cukup (sufficient).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah parameter lolos packing bound.
2. Jangan langsung menyatakan kode ada; cari konstruksi eksplisit atau periksa batas tambahan (Singleton/Plotkin).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk q = 2, n = 90, t = 2: V_2(90, 2) = 1 + 90 + C(90, 2) = 1 + 90 + 4.005 = 4.096 = 2^{12}, sehingga persamaan packing 2^{78} · 2^{12} = 2^{90} tepat terpenuhi! Namun terbukti secara aljabar bahwa kode biner sempurna [90, 78, 5]_2 TIDAK ADA (karena syarat integritas akar polinomial Lloyd gagal).<br><strong>Latihan Mandiri:</strong> Periksa apakah kode biner [5, 3, 3]_2 memenuhi packing bound, lalu cek apakah kode tersebut ada secara nyata! <em>Kunci:</em> t = 1, V_2(5, 1) = 6, M·V = 8 × 6 = 48 > 32 (gagal). Untuk contoh yang lolos tetapi tidak ada: kode [4, 2, 3]_2 gagal (4×5=20>16); kode [5, 2, 4]_2: t=1, M·V=4×6=24≤32 (lolos packing), tetapi melanggar batas Plotkin/konstruksi (jarak maks untuk 4 kata panjang 5 adalah 3).</p>
<h4>Batas Cakupan</h4><p>Menutup analisis batas packing sebelum membangun keluarga kode Hamming biner di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan langsung diterapkan memverifikasi kesempurnaan kode Hamming di Bab 12. Sumber: van Lint (1999), Bab 5.2 &amp; Bab 7.1 (Non-existence Despite Packing Equality).</p>
<h4>Kesalahan umum</h4><p>Menyatakan sebuah kode 'terbukti ada' semata-mata karena lolos ketaksamaan packing Hamming.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kode Hamming biner sebagai sertifikat</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mengonstruksi dan mensertifikasi keluarga kode Hamming biner [2^r - 1, 2^r - 1 - r, 3]_2 dari kolom matriks pemeriksa paritas H, membuktikan dimensi, jarak minimum 3, koreksi 1 bit, dan kesamaan batas packing.</p>
<details>
<summary><h3>A. Kolom H sebagai label posisi</h3></summary>
<p><strong>Catatan:</strong> Membangun matriks pemeriksa paritas H untuk kode Hamming biner Ham(r, 2) berukuran r × (2^r - 1) dengan memuat seluruh vektor biner tak nol panjang r sebagai kolomnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun matriks H bagi kode Hamming biner untuk r = 2, 3, 4 dan membaca label posisi setiap kolom.</p>
<h4>Poin bahasan</h4><ul><li>banyaknya vektor tak nol di F_2^r tepat 2^r - 1</li><li>penyusunan kolom H berurutan menurut representasi biner 1 sampai 2^r - 1 agar syndrome langsung menunjuk indeks bit</li><li>urutan kolom lain hanya menghasilkan kode ekuivalen permutasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter redundansi r ≥ 2, panjang n = 2^r - 1, matriks H ∈ F_2^{r × (2^r - 1)}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih r ≥ 2.
2. Daftar seluruh 2^r - 1 vektor kolom biner tak nol panjang r.
3. Susun berdampingan membentuk matriks H.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk r = 3, panjang n = 2^3 - 1 = 7. Kolom H berupa biner 1 sampai 7: H = [[0,0,0,1,1,1,1], [0,1,1,0,0,1,1], [1,0,1,0,1,0,1]]. Kolom ke-6 adalah (1, 1, 0)^T (biner dari 6).<br><strong>Latihan Mandiri:</strong> Tuliskan matriks H kode Hamming biner untuk r = 2 (panjang n = 3) dan sebutkan nama familiar kode tersebut! <em>Kunci:</em> H = [[0, 1, 1], [1, 0, 1]]; ini adalah kode pengulangan [3, 1, 3]_2.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kode Hamming biner standar; versi Hamming diperluas (extended [2^r, 2^r - 1 - r, 4]_2) hanya sebagai catatan banding.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan teorema kolom H dari Bab 8D dan menyiapkan perhitungan dimensi pada Subbab 12B. Sumber: Huffman &amp; Pless (2003), Bab 1.8 (Binary Hamming Codes).</p>
<h4>Kesalahan umum</h4><p>Memasukkan vektor kolom nol (0,...,0)^T ke dalam matriks H sehingga jarak minimumnya jatuh ke d = 1.</p>
</details>
<details>
<summary><h3>B. Dimensi kernel H</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa rank(H) = r sehingga dimensi kode Hamming biner tepat k = 2^r - 1 - r dan jumlah kata kodenya M = 2^{2^r - 1 - r}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rank(H), dimensi k, dan laju kode R untuk sembarang r ≥ 2.</p>
<h4>Poin bahasan</h4><ul><li>bukti rank(H) = r: di antara kolom-kolom H selalu termuat r vektor basis standar u_1, ..., u_r (indeks 2^0, 2^1, ..., 2^{r-1})</li><li>dimensi kernel k = n - rank(H) = (2^r - 1) - r</li><li>pertumbuhan laju kode R = (2^r - 1 - r)/(2^r - 1) mendekati 1 saat r membesar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peringkat rank(H) = r, dimensi k = 2^r - 1 - r, laju R = k/n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi r kolom berpangkat dua (1, 2, 4, ...) yang membentuk matriks identitas I_r.
2. Simpulkan rank(H) = r.
3. Hitung k = n - r dan M = 2^k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk r = 4: panjang n = 15, rank(H) = 4 (dijamin kolom 1, 2, 4, 8), dimensi k = 15 - 4 = 11, ukuran M = 2^{11} = 2.048 kata kode, dan laju kode R = 11/15 ≈ 0,733.<br><strong>Latihan Mandiri:</strong> Hitung parameter n, k, M, dan laju R dari kode Hamming biner untuk r = 5! <em>Kunci:</em> n = 31, k = 26, M = 2^{26}, dan R = 26/31 ≈ 0,839.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada keluarga Hamming biner; kasus q-ary memiliki n = (q^r - 1)/(q - 1).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 12A dan menyiapkan bukti jarak minimum di Subbab 12C. Sumber: Ling &amp; Xing (2004), Bab 5.3.1 (Hamming Code Parameters).</p>
<h4>Kesalahan umum</h4><p>Menulis jumlah redundansi sebagai r + 1 atau lupa mengurangkan r dari 2^r - 1.</p>
</details>
<details>
<summary><h3>C. Jarak minimum dari bobot nonnol</h3></summary>
<p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa jarak minimum kode Hamming biner tepat d_min = 3 melalui independensi dua kolom dan keberadaan tiga kolom bergantung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberikan sertifikat eksak d_min = 3 untuk sembarang Ham(r, 2) (r ≥ 2).</p>
<h4>Poin bahasan</h4><ul><li>tidak ada kata kode berbobot 1 karena H tidak memiliki kolom nol</li><li>tidak ada kata kode berbobot 2 karena seluruh kolom H berbeda (h_i + h_j ≠ 0 mod 2)</li><li>terdapat kata kode berbobot 3 karena untuk sembarang h_1 ≠ h_2, vektor h_3 = h_1 + h_2 juga tak nol sehingga pasti ada di H</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trio kolom (h_i, h_j, h_k) dengan h_i + h_j + h_k = 0 mod 2.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi ketiadaan kolom nol (d ≥ 2).
2. Verifikasi ketiadaan kolom kembar (d ≥ 3).
3. Tunjukkan satu trio kolom berjumlah nol mod 2 (d ≤ 3) sehingga d_min = 3.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada Ham(3, 2) [7, 4, 3]_2, ambil h_1 = (0,0,1)^T, h_2 = (0,1,0)^T, dan h_3 = (0,1,1)^T. Jumlah ketiganya = (0,0,0)^T mod 2, sehingga vektor (1,1,1,0,0,0,0) adalah kata kode sah berbobot 3. Karena tidak ada bobot 1 atau 2, tersertifikasi d_min = 3.<br><strong>Latihan Mandiri:</strong> Berikan satu contoh kata kode berbobot 3 pada kode Hamming biner [15, 11, 3]_2! <em>Kunci:</em> Pilih kolom 1 (0001), kolom 2 (0010), dan kolom 3 (0011): jumlahnya 0, jadi kata kode berbobot 3 adalah e_1 + e_2 + e_3.</p>
<h4>Batas Cakupan</h4><p>Bukti d_min = 3 hanya berlaku untuk r ≥ 2 (bila r = 1 hanya tersisa [1, 0, ∞] trivial).</p>
<h4>Keterkaitan</h4><p>Menjamin kapasitas koreksi satu bit pada Subbab 12D. Sumber: van Lint (1999), Bab 3.3 (Hamming Codes Distance Proof).</p>
<h4>Kesalahan umum</h4><p>Hanya menunjukkan satu kata kode berbobot 3 tanpa membuktikan ketiadaan kata kode berbobot 1 dan 2.</p>
</details>
<details>
<summary><h3>D. Radius koreksi satu bit</h3></summary>
<p><strong>Catatan:</strong> Menerapkan algoritma koreksi satu bit yang sangat cepat (O(r·n)) pada kode Hamming biner menggunakan syndrome sebagai indeks posisi biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi error 1 bit secara langsung tanpa tabel lookup dengan membaca nilai desimal syndrome.</p>
<h4>Poin bahasan</h4><ul><li>perhitungan t_max = ⌊(3 - 1)/2⌋ = 1</li><li>jika kolom H diurutkan sebagai angka biner 1 sampai 2^r - 1, nilai desimal syndrome s langsung adalah indeks posisi bit yang salah</li><li>pembalikan bit ke-p: ĉ_p = r_p ⊕ 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syndrome biner s, indeks posisi error p = desimal(s).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung s = Hr^T mod 2.
2. Jika s = 0, tidak ada koreksi.
3. Jika s ≠ 0, konversi biner s ke desimal p dan balik bit ke-p pada r.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada Ham(3, 2) berurutan biner 1..7, diterima r = (1, 0, 1, 0, 1, 0, 1). Hitung s_1 (baris bobot 4, posisi 4,5,6,7): 0+1+0+1 = 0; s_2 (baris bobot 2, posisi 2,3,6,7): 0+1+0+1 = 0; s_3 (baris bobot 1, posisi 1,3,5,7): 1+1+1+1 = 0 mod 2, sehingga r sudah merupakan kata kode sah! Uji r' = (1, 0, 1, 1, 1, 0, 1) (bit 4 dibalik): s = (1, 0, 0)^T = 4 dalam desimal. Balik bit ke-4 → kembali ke r = (1, 0, 1, 0, 1, 0, 1).<br><strong>Latihan Mandiri:</strong> Pada Ham(4, 2) [15, 11, 3]_2 berurutan biner 1..15, terbaca syndrome s = (1, 0, 1, 1)^T. Di posisi bit ke berapa error tunggal terjadi? <em>Kunci:</em> Biner 1011 = 8 + 0 + 2 + 1 = posisi bit ke-11.</p>
<h4>Batas Cakupan</h4><p>Terbatas untuk error tunggal; bila terjadi 2 bit error, prosedur ini justru membalik bit ke-3 yang semula benar (miscorrection).</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 12C dan ditutup dengan pembuktian kesempurnaan pada Subbab 12E. Sumber: Huffman &amp; Pless (2003), Bab 1.8 (Decoding Binary Hamming Codes).</p>
<h4>Kesalahan umum</h4><p>Lupa urutan kolom H saat membaca desimal syndrome (urutan sistematik [I_r | A] tidak otomatis memberi indeks desimal langsung).</p>
</details>
<details>
<summary><h3>E. Kesamaan packing bound</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap kode Hamming biner Ham(r, 2) mencapai kesamaan ketat pada batas packing Hamming sehingga tergolong kode sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi identitas M · V_2(n, 1) = 2^n untuk sebarang r ≥ 2.</p>
<h4>Poin bahasan</h4><ul><li>perhitungan V_2(2^r - 1, 1) = 1 + (2^r - 1) = 2^r</li><li>perkalian M · V_2(n, 1) = 2^{2^r - 1 - r} · 2^r = 2^{2^r - 1} = 2^n</li><li>makna struktural: tidak ada vektor terbuang di luar bola Hamming berjari-jari 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>Volume V_2(n, 1) = 2^r, ukuran M = 2^{n-r}, ruang ambien 2^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Substitusi n = 2^r - 1 ke rumus V_2(n, 1) = 1 + n.
2. Kalikan dengan M = 2^{n-r}.
3. Buktikan hasilnya tepat sama dengan 2^n.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk r = 3 (kode [7, 4, 3]_2): M = 2^4 = 16, V_2(7, 1) = 1 + 7 = 8, dan M · V = 16 × 8 = 128 = 2^7. Untuk r = 4 (kode [15, 11, 3]_2): M = 2^{11} = 2.048, V_2(15, 1) = 16, dan 2.048 × 16 = 32.768 = 2^{15}.<br><strong>Latihan Mandiri:</strong> Buktikan secara aljabar bahwa kesamaan packing V_q(n, 1) = q^r juga terpenuhi untuk kode Hamming q-ary dengan n = (q^r - 1)/(q - 1) dan k = n - r! <em>Kunci:</em> V_q(n, 1) = 1 + n(q - 1) = 1 + (q^r - 1) = q^r, sehingga M · V_q(n, 1) = q^{n-r} · q^r = q^n.</p>
<h4>Batas Cakupan</h4><p>Menutup kajian kode Hamming; dual kode Hamming (kode Simplex) diperkenalkan pada Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar konsep dual code serta ortogonalitas pada Bab 13. Sumber: Ling &amp; Xing (2004), Bab 5.3.1 (Perfectness of Hamming Codes).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa penambahan 1 bit paritas menjadi [8, 4, 4]_2 masih sempurna, padahal [8, 4, 4]_2 tidak sempurna (16 × 9 = 144 < 256).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Dual code dan ortogonalitas</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mendefinisikan komplemen ortogonal (dual code) C^⊥ terhadap hasil kali titik standar atas F_q, menunjukkan bahwa baris H berada di C^⊥, menghitung dimensi n - k, mengulas self-orthogonal code, serta membedakannya dari komplemen himpunan.</p>
<details>
<summary><h3>A. Definisi orthogonal complement</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan dual code C^⊥ = { x ∈ F_q^n : x · c = 0 untuk semua c ∈ C } terhadap hasil kali dalam standar F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji keanggotaan vektor di C^⊥ dan membangun basis C^⊥ atas F_q.</p>
<h4>Poin bahasan</h4><ul><li>definisi hasil kali titik standar: x · y = sum_{i=1}^n x_i y_i (mod q)</li><li>definisi dual code C^⊥ = { x ∈ F_q^n : x · c = 0, ∀ c ∈ C }</li><li>verifikasi bahwa C^⊥ selalu merupakan subruang linear F_q^n (bahkan jika C bukan subruang)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hasil kali titik x · y ∈ F_q, dual code C^⊥ ⊆ F_q^n.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil basis {g_1, ..., g_k} dari C.
2. Susun sistem persamaan x · g_i = 0 (mod q) untuk i = 1, ..., k.
3. Selesaikan untuk memperoleh seluruh elemen atau basis C^⊥.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode pengulangan biner C = {(0,0,0), (1,1,1)} di F_2^3, syarat x ∈ C^⊥ adalah x_1 + x_2 + x_3 ≡ 0 (mod 2). Jadi C^⊥ = {(0,0,0), (1,1,0), (1,0,1), (0,1,1)}, yaitu kode paritas genap [3, 2, 2]_2.<br><strong>Latihan Mandiri:</strong> Tentukan dual code C^⊥ dari C = span{(1, 1)} di F_3^2! <em>Kunci:</em> x_1 + x_2 ≡ 0 (mod 3) ⇒ x_2 = -x_1 = 2x_1, sehingga C^⊥ = {(0,0), (1,2), (2,1)} = span{(1, 2)}.</p>
<h4>Batas Cakupan</h4><p>Menggunakan hasil kali titik Euclidean standar (bukan Hermitian atas F_{q^2}).</p>
<h4>Keterkaitan</h4><p>Melengkapi konsep matriks H (Bab 8) dan mendasari sifat row(H) = C^⊥ pada Subbab 13B. Sumber: Huffman &amp; Pless (2003), Bab 1.6 (Dual Codes).</p>
<h4>Kesalahan umum</h4><p>Mengira sifat ortogonal di F_q^n mengharuskan C ∩ C^⊥ = {0} seperti pada ruang Euclidean real.</p>
</details>
<details>
<summary><h3>B. Baris H berada di C^⊥</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kesetaraan penuh row(H) = C^⊥ dan (C^⊥)^⊥ = C sehingga matriks pemeriksa paritas H dari C sekaligus menjadi matriks generator bagi C^⊥.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan matriks generator dual code dari H dan matriks pemeriksa paritas dual code dari G.</p>
<h4>Poin bahasan</h4><ul><li>teorema: jika G adalah generator C dan H pemeriksa paritas C, maka H adalah generator C^⊥ dan G adalah pemeriksa paritas C^⊥</li><li>bukti dua arah: setiap baris H memenuhi H_i · c = 0 sehingga row(H) ⊆ C^⊥, dan keduanya berdimensi n - k</li><li>identitas involusi: (C^⊥)^⊥ = C</li></ul>
<h4>Definisi &amp; notasi</h4><p>Generator C^⊥ = H, pemeriksa paritas C^⊥ = G.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil matriks pemeriksa paritas H dari C.
2. Periksa rank(H) = n - k.
3. Gunakan H sebagai matriks generator bagi C^⊥.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode Hamming [7, 4, 3]_2 memiliki H berukuran 3 × 7 (rank 3). Maka kode dualnya C^⊥ = row(H) adalah kode Simplex biner [7, 3, 4]_2 yang memiliki 2^3 = 8 kata kode (1 vektor nol dan 7 kata kode masing-masing berbobot 4).<br><strong>Latihan Mandiri:</strong> Jika sebuah kode linear memiliki generator G = [[1, 0, 1, 1], [0, 1, 1, 0]] atas F_2, tuliskan matriks pemeriksa paritas bagi kode dual C^⊥! <em>Kunci:</em> Matriks pemeriksa paritas bagi C^⊥ tepat sama dengan G = [[1, 0, 1, 1], [0, 1, 1, 0]].</p>
<h4>Batas Cakupan</h4><p>Fokus pada kode linear atas lapangan F_q.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 13A dan menghitung dimensi dual pada Subbab 13C. Sumber: Ling &amp; Xing (2004), Bab 4.4 (Dual Code Generator and Parity-Check).</p>
<h4>Kesalahan umum</h4><p>Menghitung dual dari H dengan mentransposnya secara keliru menjadi H^T (yang ukurannya n × (n-k), bukan generator C^⊥).</p>
</details>
<details>
<summary><h3>C. Dimensi dual</h3></summary>
<p><strong>Catatan:</strong> Membuktikan identitas dimensi dim(C) + dim(C^⊥) = n dan menggunakannya untuk menurunkan parameter dimensi serta ukuran kode dual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dim(C^⊥) = n - k dan |C^⊥| = q^{n-k} untuk sembarang kode linear [n, k, d]_q.</p>
<h4>Poin bahasan</h4><ul><li>teorema peringkat-nulitas: dim(C) + dim(C^⊥) = n</li><li>konsekuensi kardinalitas: |C| · |C^⊥| = q^n</li><li>syarat perlu untuk kode self-dual (C = C^⊥): n harus genap dan k = n/2</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dimensi C yaitu k, dimensi dual dim(C^⊥) = n - k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi n dan k.
2. Hitung k^⊥ = n - k.
3. Verifikasi k + k^⊥ = n dan |C^⊥| = q^{n-k}.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode Golay biner [23, 12, 7]_2 memiliki kode dual berdimensi k^⊥ = 23 - 12 = 11 (2.048 kata kode). Kode Golay terner diperluas [12, 6, 6]_3 memiliki k^⊥ = 12 - 6 = 6 (potensi self-dual).<br><strong>Latihan Mandiri:</strong> Mungkinkah terdapat kode linear self-dual (C = C^⊥) atas F_2 dengan panjang blok n = 9? Jelaskan! <em>Kunci:</em> Tidak mungkin, karena self-dual menuntut k = n - k ⇒ 2k = 9, tidak ada bilangan bulat k yang memenuhi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup hubungan penuh identitas MacWilliams untuk distribusi bobot dual code.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 13B dan menjadi prasyarat bagi definisi self-orthogonal pada Subbab 13D. Sumber: van Lint (1999), Bab 3.2 (Dimension of the Dual Code).</p>
<h4>Kesalahan umum</h4><p>Menganggap dim(C) + dim(C^⊥) = n menjamin C ⊕ C^⊥ = F_q^n (gagal bila C ∩ C^⊥ ≠ {0}).</p>
</details>
<details>
<summary><h3>D. Self-orthogonal code</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan kode self-orthogonal (C ⊆ C^⊥) dan kode self-dual (C = C^⊥), serta membuktikan mengapa fenomena aneh x · x = 0 dengan x ≠ 0 dapat terjadi di F_q^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu kode linear bersifat self-orthogonal melalui uji GG^T = 0.</p>
<h4>Poin bahasan</h4><ul><li>definisi self-orthogonal: C ⊆ C^⊥ ⇔ GG^T = 0</li><li>definisi self-dual: C = C^⊥ (syarat: C ⊆ C^⊥ dan k = n/2)</li><li>contoh klasik: di F_2^n, vektor berbobot genap selalu memenuhi x · x = 0</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat self-orthogonal: GG^T = 0 (mod q); syarat self-dual: GG^T = 0 dan n = 2k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalikan matriks generator G dengan transposnya G^T atas F_q.
2. Jika GG^T = 0, maka C self-orthogonal.
3. Bila juga k = n/2, maka C self-dual.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pertimbangkan kode biner diperluas [8, 4, 4]_2 dengan G = [[1,0,0,0,1,1,1,0], [0,1,0,0,1,1,0,1], [0,0,1,0,1,0,1,1], [0,0,0,1,0,1,1,1]]. Setiap baris memiliki bobot 4 (genap, jadi g_i · g_i = 0 mod 2) dan setiap dua baris berbeda berbagi tepat 2 posisi bernilai 1 (jadi g_i · g_j = 0 mod 2). Karena GG^T = 0 dan k = 4 = 8/2, kode ini self-dual.<br><strong>Latihan Mandiri:</strong> Periksa apakah kode pengulangan biner C = {(0,0), (1,1)} di F_2^2 bersifat self-dual! <em>Kunci:</em> G = [1, 1], GG^T = [1 + 1] = [0] mod 2, dan k = 1 = 2/2; ya, kode ini self-dual.</p>
<h4>Batas Cakupan</h4><p>Fokus pada uji GG^T = 0 dan self-dualitas dasar; klasifikasi kode doubly-even Type II dibahas di literatur lanjut.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 13C dan mengkontraskan C^⊥ dengan komplemen himpunan di Subbab 13E. Sumber: Huffman &amp; Pless (2003), Bab 1.6 &amp; Bab 9 (Self-Orthogonal and Self-Dual Codes).</p>
<h4>Kesalahan umum</h4><p>Menganggap jika suatu vektor v ≠ 0 maka v · v tidak mungkin bernilai 0 (itu hanya benar di ruang real/kompleks, tidak di F_q).</p>
</details>
<details>
<summary><h3>E. Beda dual dan set complement</h3></summary>
<p><strong>Catatan:</strong> Membedakan secara tegas dual code C^⊥ (komplemen ortogonal) dengan komplemen himpunan F_q^n \ C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa C^⊥ ≠ F_q^n \ C baik dari ukuran, keberadaan vektor nol, maupun irisan C ∩ C^⊥.</p>
<h4>Poin bahasan</h4><ul><li>perbandingan ukuran: |C^⊥| = q^{n-k} sedangkan |F_q^n \ C| = q^n - q^k</li><li>kehadiran vektor nol: 0 ∈ C^⊥ selalu benar, sedangkan 0 ∉ F_q^n \ C</li><li>struktur aljabar: C^⊥ selalu subruang linear, sedangkan F_q^n \ C tidak pernah menjadi subruang linear</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dual code C^⊥ vs komplemen himpunan F_q^n \ C.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan ukuran q^{n-k} dengan q^n - q^k.
2. Periksa keanggotaan vektor 0.
3. Periksa irisan C ∩ C^⊥ (dapat tak trivial).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode pengulangan [2, 1, 2]_2 (C = {00, 11} di F_2^2): dual code C^⊥ = {00, 11} (ukuran 2, memuat 00, beririsan penuh dengan C). Komplemen himpunannya F_2^2 \ C = {01, 10} (ukuran 2, tidak memuat 00, bukan subruang). Pada [7, 4, 3]_2: |C^⊥| = 8 sedangkan |F_2^7 \ C| = 128 - 16 = 112.<br><strong>Latihan Mandiri:</strong> Untuk kode linear [5, 2, 3]_2, hitung |C^⊥| dan |F_2^5 \ C| lalu simpulkan mengapa keduanya tidak mungkin sama! <em>Kunci:</em> |C^⊥| = 2^3 = 8, sedangkan |F_2^5 \ C| = 32 - 4 = 28; ukurannya saja sudah berbeda jauh.</p>
<h4>Batas Cakupan</h4><p>Menutup bagian kode linear umum sebelum beralih ke struktur aljabar polinomial kode siklik di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka kajian kode siklik serta gelanggang kuosien polinomial pada Bab 14. Sumber: Huffman &amp; Pless (2003), Bab 1.6 (Remarks on Dual Codes).</p>
<h4>Kesalahan umum</h4><p>Menafsirkan tanda pangkat ⊥ pada C^⊥ sebagai 'semua vektor yang bukan anggota C'.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Cyclic shift dan quotient polynomial ring</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menjembatani ruang vektor F_q^n dengan gelanggang polinomial kuosien R_n = F_q[x]/(x^n - 1), memetakan pergeseran siklik ke perkalian x, dan menandai batas asumsi akar tunggal (simple-root).</p>
<details>
<summary><h3>A. Pemetaan kata ke polinomial</h3></summary>
<p><strong>Catatan:</strong> Membangun isomorfisme ruang vektor F_q^n ≅ F_q[x]/(x^n - 1) melalui pemetaan vektor c = (c_0, c_1, ..., c_{n-1}) menjadi polinomial c(x) = sum c_i x^i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi bolak-balik kata kode sepanjang n ke dalam representasi polinomial berderajat ≤ n - 1 atas F_q.</p>
<h4>Poin bahasan</h4><ul><li>definisi peta linear π(c_0, c_1, ..., c_{n-1}) = c_0 + c_1 x + ... + c_{n-1} x^{n-1}</li><li>konvensi pengindeksan mulai dari 0 (bukan 1) agar pangkat x cocok dengan indeks</li><li>pelestarian penjumlahan vektor dan perkalian skalar di F_q</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor c = (c_0, ..., c_{n-1}) ∈ F_q^n, polinomial c(x) ∈ R_n = F_q[x]/(x^n - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasangkan entri c_i dengan suku x^i untuk i = 0, ..., n - 1.
2. Abaikan suku berkoefisien 0.
3. Untuk kembali ke vektor, baca koefisien mulai x^0 hingga x^{n-1} termasuk angka nol yang hilang.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di ruang F_2^5, vektor c = (1, 0, 1, 1, 0) dipetakan menjadi polinomial c(x) = 1 + x^2 + x^3. Sebaliknya, polinomial p(x) = x + x^4 di F_2[x]/(x^5 - 1) kembali ke vektor (0, 1, 0, 0, 1).<br><strong>Latihan Mandiri:</strong> Petakan polinomial f(x) = 2 + x^3 ∈ F_3[x]/(x^5 - 1) menjadi vektor panjang 5 di F_3^5! <em>Kunci:</em> (2, 0, 0, 1, 0).</p>
<h4>Batas Cakupan</h4><p>Fokus pada korespondensi vektor-polinomial; sifat perkalian x dibahas di Subbab 14B.</p>
<h4>Keterkaitan</h4><p>Mengawali bagian kode siklik setelah kode linear Bab 5–13. Sumber: Huffman &amp; Pless (2003), Bab 4.1 (Cyclic Codes and Polynomials).</p>
<h4>Kesalahan umum</h4><p>Menulis koefisien polinomial dari pangkat tertinggi ke terendah saat mengonversi ke vektor tanpa mencatat konvensi urutan.</p>
</details>
<details>
<summary><h3>B. Perkalian x modulo x^n−1</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa perkalian polinomial c(x) dengan x di dalam gelanggang kuosien F_q[x]/(x^n - 1) tepat menghasilkan pergeseran siklik satu posisi ke kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung x·c(x) mod (x^n - 1) dan memverifikasi kesesuaiannya dengan pergeseran siklik kanan vektor.</p>
<h4>Poin bahasan</h4><ul><li>relasi dasar di R_n: x^n ≡ 1 (mod x^n - 1)</li><li>penurunan x·c(x) = c_0 x + ... + c_{n-2} x^{n-1} + c_{n-1} x^n ≡ c_{n-1} + c_0 x + ... + c_{n-2} x^{n-1}</li><li>korespondensi dengan pergeseran vektor (c_{n-1}, c_0, c_1, ..., c_{n-2})</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gelanggang kuosien R_n = F_q[x]/(x^n - 1), operator pergeseran siklik S(c) ↔ x·c(x) mod (x^n - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kalikan setiap suku c(x) dengan x (pangkat tiap suku naik 1).
2. Ganti setiap kemunculan x^n dengan 1.
3. Susun ulang dari pangkat terkecil ke terbesar.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di R_5 = F_2[x]/(x^5 - 1), ambil c = (1, 0, 1, 0, 1) ↔ c(x) = 1 + x^2 + x^4. Maka x·c(x) = x + x^3 + x^5 ≡ 1 + x + x^3 (mod x^5 - 1), yang berkorespondensi dengan vektor (1, 1, 0, 1, 0), yaitu tepat hasil geser siklik 1 langkah ke kanan dari c.<br><strong>Latihan Mandiri:</strong> Hitung x·p(x) mod (x^4 - 1) atas F_3 untuk p(x) = 1 + 2x + x^3! <em>Kunci:</em> x + 2x^2 + x^4 ≡ 1 + x + 2x^2 (vektor (1, 1, 2, 0)).</p>
<h4>Batas Cakupan</h4><p>Pergeseran ke kiri setara dengan perkalian x^{-1} = x^{n-1} modulo (x^n - 1).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti Subbab 14A dan menyiapkan uji sifat siklik pada Subbab 14C. Sumber: Ling &amp; Xing (2004), Bab 7.1 (Quotient Ring R_n).</p>
<h4>Kesalahan umum</h4><p>Melupakan substitusi x^n ≡ 1 sehingga derajat polinomial keluar dari batas n - 1.</p>
</details>
<details>
<summary><h3>C. Uji satu cyclic shift</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah sebuah kode linear C bersifat siklik dengan menguji penutupan terhadap satu pergeseran siklik S(c) ∈ C bagi seluruh basis kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan sebuah kode linear bersifat siklik atau menemukan satu vektor saksi tandingan bila bukan siklik.</p>
<h4>Poin bahasan</h4><ul><li>definisi kode siklik: kode linear C sehingga ∀ c = (c_0, ..., c_{n-1}) ∈ C, S(c) = (c_{n-1}, c_0, ..., c_{n-2}) ∈ C</li><li>efisiensi uji: karena C linear, cukup menguji S(g_i) ∈ C untuk setiap vektor basis g_i</li><li>saksi penyangkal: satu kata kode c ∈ C dengan S(c) ∉ C sudah membuktikan C bukan siklik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Operator shift S(c), himpunan basis {g_1, ..., g_k}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi C adalah subruang linear.
2. Geser siklik tiap elemen basis g_i menjadi S(g_i).
3. Periksa apakah setiap S(g_i) ∈ C (misal dengan uji Hs^T = 0).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode paritas genap C = {c ∈ F_2^4 : wt(c) genap} bersifat siklik karena menggeser posisi bit tidak mengubah jumlah bit 1. Sebaliknya, kode C_2 = {(0,0,0), (1,1,0)} di F_2^3 bukan siklik karena S(1,1,0) = (0,1,1) ∉ C_2.<br><strong>Latihan Mandiri:</strong> Periksa apakah C = {(0,0,0,0), (1,0,1,0), (0,1,0,1), (1,1,1,1)} di F_2^4 merupakan kode siklik! <em>Kunci:</em> Ya, karena S(1,0,1,0) = (0,1,0,1) ∈ C, S(0,1,0,1) = (1,0,1,0) ∈ C, dan S(1,1,1,1) = (1,1,1,1) ∈ C.</p>
<h4>Batas Cakupan</h4><p>Pengujian dilakukan pada satu kode tetap; pengubahan urutan kolom dapat membuat kode tak siklik menjadi ekuivalen siklik.</p>
<h4>Keterkaitan</h4><p>Menggunakan operator Subbab 14B dan memperluasnya ke iterasi berulang pada Subbab 14D. Sumber: van Lint (1999), Bab 6.1 (Definition of Cyclic Codes).</p>
<h4>Kesalahan umum</h4><p>Hanya menguji satu kata kode khusus (seperti 0 atau 111...1) lalu menyimpulkan seluruh kode bersifat siklik.</p>
</details>
<details>
<summary><h3>D. Iterasi shift dan penutupan</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kesetaraan antara sifat kode siklik (tertutup terhadap S^j untuk semua j) dengan sifat ideal di dalam gelanggang kuosien R_n = F_q[x]/(x^n - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa penutupan satu kali shift + linearitas menjamin penutupan terhadap perkalian sembarang polinomial a(x) ∈ R_n.</p>
<h4>Poin bahasan</h4><ul><li>teorema utama: himpunan C ⊆ F_q^n adalah kode siklik ⇔ citranya I ⊆ R_n adalah ideal di R_n</li><li>deret pembangkit: x^j c(x) ∈ I untuk semua j = 0, 1, ..., n - 1, sehingga sum a_j x^j c(x) = a(x)c(x) ∈ I</li><li>identitas periodik S^n(c) = c karena x^n ≡ 1 (mod x^n - 1)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ideal I ⊆ R_n, iterasi S^j(c) ↔ x^j c(x) mod (x^n - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil pembangkit c(x) ∈ I.
2. Hitung orbit pergeseran {c(x), xc(x), ..., x^{n-1}c(x)} mod (x^n - 1).
3. Bentuk span linear F_q dari orbit tersebut untuk memperoleh ideal yang dibangkitkan ⟨c(x)⟩.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di R_3 = F_2[x]/(x^3 - 1), ambil c(x) = 1 + x (vektor 110). Iterasi shift menghasilkan: x^0 c(x) = 1 + x (110), x^1 c(x) = x + x^2 (011), x^2 c(x) = 1 + x^2 (101). Span linear ketiganya menghasilkan ideal ⟨1 + x⟩ = {0, 1+x, x+x^2, 1+x^2} = kode paritas genap [3, 2, 2]_2.<br><strong>Latihan Mandiri:</strong> Berapa dimensi ideal ⟨1 + x + x^2⟩ di R_3 = F_2[x]/(x^3 - 1)? <em>Kunci:</em> x(1+x+x^2) = x+x^2+x^3 ≡ 1+x+x^2, sehingga orbitnya hanya 1 polinomial tak nol; dimensi ideal adalah 1 (kode pengulangan [3, 1, 3]_2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ideal di gelanggang polinomial kuosien univariat (bukan kode siklik multivariat).</p>
<h4>Keterkaitan</h4><p>Menjembatani definisi siklik Bab 14 langsung menuju polinomial generator g(x) pada Bab 15. Sumber: Huffman &amp; Pless (2003), Bab 4.1 (Theorem 4.1.2: Cyclic Codes as Ideals).</p>
<h4>Kesalahan umum</h4><p>Menganggap himpunan orbit shift murni tanpa mengambil kombinasi linear sudah merupakan kode siklik.</p>
</details>
<details>
<summary><h3>E. Batas asumsi single-root software</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi syarat gcd(n, q) = 1 (kode siklik simple-root) dan membedakannya dari kasus repeated-root di mana p | n (karakteristik lapangan membagi panjang blok).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah gcd(n, q) = 1 sehingga faktorisasi x^n - 1 bebas faktor kuadrat (square-free).</p>
<h4>Poin bahasan</h4><ul><li>uji turunan formal: (x^n - 1)' = n x^{n-1}; akar ganda terjadi jika dan hanya jika char(F_q) | n</li><li>akibat repeated-root (misal n = 4 atau 6 atas F_2): (x^4 - 1) = (x - 1)^4 atas F_2</li><li>mengapa banyak perangkat lunak dan buku pengantar hanya membahas simple-root (gcd(n, q) = 1)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syarat simple-root: gcd(n, q) = 1 (atau char(F_q) ∤ n); turunan formal (x^n - 1)' = n x^{n-1}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan karakteristik p = char(F_q) (faktor prima dari q).
2. Periksa apakah p membagi n.
3. Jika p ∤ n, x^n - 1 bebas akar ganda (simple-root); jika p | n, waspadai repeated-root.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk q = 2, panjang n = 7 memenuhi gcd(7, 2) = 1, sehingga x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1) atas F_2 memiliki 7 akar berbeda (simple-root). Sebaliknya, untuk q = 2 dan n = 6, karena 2 | 6, x^6 - 1 = (x^3 - 1)^2 = (x + 1)^2 (x^2 + x + 1)^2 memiliki akar berlipat dua (repeated-root).<br><strong>Latihan Mandiri:</strong> Periksa apakah panjang blok n = 9 atas F_3 dan n = 8 atas F_5 bersifat simple-root atau repeated-root! <em>Kunci:</em> n = 9 atas F_3 adalah repeated-root (3 | 9); n = 8 atas F_5 adalah simple-root (5 ∤ 8).</p>
<h4>Batas Cakupan</h4><p>Buku ini berfokus terutama pada teori simple-root; kode siklik repeated-root hanya ditandai sebagai batas asumsi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dan memberi peringatan prasyarat sebelum mempelajari akar ekstensi pada Bab 15 dan 16. Sumber: Huffman &amp; Pless (2003), Bab 4.1 &amp; Castagnoli dkk. (1991).</p>
<h4>Kesalahan umum</h4><p>Menerapkan rumus defining set atau batas BCH standar secara membabi buta pada panjang n genap di atas lapangan biner F_2.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Generator polynomial kode siklik</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membuktikan bahwa setiap ideal tak nol di R_n dibangkitkan oleh polinomial monik tunggal g(x) yang membagi x^n - 1, serta menurunkan dimensi kode k = n - deg(g).</p>
<details>
<summary><h3>A. Divisibilitas g terhadap x^n−1</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap polinomial pembangkit minimal g(x) dari kode siklik C wajib membagi tepat polinomial x^n - 1 di F_q[x].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu polinomial kandidat g(x) sah menjadi generator kode siklik berpanjang n atas F_q.</p>
<h4>Poin bahasan</h4><ul><li>teorema pembagian di F_q[x]: x^n - 1 = g(x)q(x) + r(x) dengan deg(r) < deg(g)</li><li>bukti kontradiksi: r(x) ∈ I dan berderajat lebih kecil memaksa r(x) = 0</li><li>akibat: banyaknya kode siklik panjang n atas F_q sama dengan jumlah faktor monik dari x^n - 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polinomial generator g(x) ∈ F_q[x], syarat pembagian g(x) | (x^n - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan pembagian panjang polinomial (x^n - 1) dibagi g(x) atas F_q.
2. Periksa sisa pembagian r(x).
3. Jika r(x) = 0, g(x) sah sebagai generator kode siklik panjang n.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di F_2[x], uji apakah g(x) = 1 + x + x^3 membagi x^7 - 1. Hasil bagi adalah q(x) = 1 + x + x^2 + x^4: cek (1+x+x^3)(1+x+x^2+x^4) = 1 + x^7 (mod 2) dengan sisa r(x) = 0. Jadi g(x) sah membangkitkan kode siklik panjang 7. Sebaliknya, g_2(x) = 1 + x^2 tidak membagi x^7 - 1 (sisa 1 + x ≠ 0).<br><strong>Latihan Mandiri:</strong> Diketahui faktorisasi x^7 - 1 = (x+1)(x^3+x+1)(x^3+x^2+1) atas F_2. Berapa banyak total kode siklik berbeda (termasuk kode trivial {0} dan F_2^7) yang berpanjang 7 atas F_2? <em>Kunci:</em> Ada 3 faktor tak tereduksi berbeda, sehingga terdapat 2^3 = 8 faktor monik = 8 kode siklik berbeda.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada polinomial univariat atas lapangan F_q.</p>
<h4>Keterkaitan</h4><p>Melanjutkan ideal R_n Bab 14D dan dilanjutkan normalisasi monik pada Subbab 15B. Sumber: Ling &amp; Xing (2004), Bab 7.2 (Theorem 7.2.1: Generator Polynomial).</p>
<h4>Kesalahan umum</h4><p>Memilih polinomial sembarang berderajat < n sebagai g(x) tanpa menguji apakah g(x) membagi habis x^n - 1.</p>
</details>
<details>
<summary><h3>B. Normalisasi generator monik</h3></summary>
<p><strong>Catatan:</strong> Menjamin keunikan polinomial generator g(x) dengan syarat koefisien pangkat tertingginya sama dengan 1 (monik).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menormalkan polinomial pembangkit non-monik atas F_q menjadi bentuk monik tunggalnya.</p>
<h4>Poin bahasan</h4><ul><li>definisi polinomial monik: koefisien suku berderajat tertinggi (leading coefficient) sama dengan 1</li><li>perkalian dengan skalar tak nol α^{-1} ∈ F_q tidak mengubah ideal yang dibangkitkan</li><li>keunikan g(x): setiap kode siklik tak nol memiliki tepat satu generator polinomial monik berderajat minimum</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien utama lc(g) ∈ F_q \ {0}, bentuk monik g_monik(x) = lc(g)^{-1} · g(x).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi suku berderajat tertinggi pada g(x) beserta koefisiennya α.
2. Cari invers perkalian α^{-1} di F_q.
3. Kalikan seluruh suku g(x) dengan α^{-1} modulo q.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di F_3[x], sebuah kode siklik panjang 4 dibangkitkan oleh f(x) = 2x^2 + 2 (faktor dari x^4 - 1). Koefisien utamanya α = 2, dan invers 2 di F_3 adalah 2 (karena 2·2 = 4 ≡ 1 mod 3). Normalisasi memberi g(x) = 2(2x^2 + 2) = x^2 + 1 (mod 3), polinomial monik uniknya.<br><strong>Latihan Mandiri:</strong> Normalkan polinomial f(x) = 3x^2 + 2x + 4 atas F_5 menjadi bentuk monik! <em>Kunci:</em> Invers 3 di F_5 adalah 2 (3·2 = 6 ≡ 1 mod 5). Maka g(x) = 2(3x^2 + 2x + 4) = x^2 + 4x + 3 (mod 5).</p>
<h4>Batas Cakupan</h4><p>Di lapangan biner F_2, setiap polinomial tak nol otomatis monik karena satu-satunya skalar tak nol adalah 1.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 15A dan dipakai langsung menghitung dimensi kode di Subbab 15C. Sumber: Huffman &amp; Pless (2003), Bab 4.2 (Uniqueness of Monic Generator).</p>
<h4>Kesalahan umum</h4><p>Membiarkan koefisien utama bukan 1 atas F_3 atau F_5 lalu mengklaim generator polinomial tidak unik.</p>
</details>
<details>
<summary><h3>C. Derajat g dan dimensi</h3></summary>
<p><strong>Catatan:</strong> Membuktikan rumus dimensi kode siklik k = n - deg(g) dan menyusun matriks generator G dari g(x), xg(x), ..., x^{k-1}g(x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan dimensi k, redundansi r = deg(g), dan menulis matriks generator siklik G dari g(x).</p>
<h4>Poin bahasan</h4><ul><li>basis kanonik kode siklik: { g(x), x g(x), ..., x^{n - r - 1} g(x) } dengan r = deg(g)</li><li>dimensi k = n - deg(g) dan ukuran kode M = q^{n - deg(g)}</li><li>pembentukan matriks generator Toeplitz/geser berukuran k × n dari koefisien g(x)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Derajat generator r = deg(g), dimensi k = n - r, matriks generator siklik G ∈ F_q^{k × n}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung r = deg(g).
2. Hitung k = n - r.
3. Susun baris ke-i matriks G sebagai vektor koefisien x^{i-1} g(x) untuk i = 1, ..., k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode siklik Hamming biner [7, 4, 3]_2 dengan g(x) = 1 + x + x^3 (deg(g) = 3): dimensi k = 7 - 3 = 4, redundansi r = 3. Baris matriks generator G adalah: [1,1,0,1,0,0,0], [0,1,1,0,1,0,0], [0,0,1,1,0,1,0], dan [0,0,0,1,1,0,1].<br><strong>Latihan Mandiri:</strong> Jika sebuah kode siklik panjang n = 15 atas F_2 dibangkitkan oleh g(x) berderajat 8, berapa dimensi k, jumlah kata kode M, dan jumlah baris matriks generator G? <em>Kunci:</em> k = 15 - 8 = 7; M = 2^7 = 128; G berukuran 7 × 15.</p>
<h4>Batas Cakupan</h4><p>Hanya menentukan dimensi k; penentuan jarak minimum d_min kode siklik umumnya memerlukan analisis akar (Bab 16).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 15 ke representasi ideal quotient di Subbab 15D. Sumber: Ling &amp; Xing (2004), Bab 7.2 (Dimension and Generator Matrix of Cyclic Codes).</p>
<h4>Kesalahan umum</h4><p>Menulis dimensi kode sebagai k = deg(g) alih-alih k = n - deg(g).</p>
</details>
<details>
<summary><h3>D. Representasi ideal quotient</h3></summary>
<p><strong>Catatan:</strong> Menuliskan kode siklik secara formal sebagai ideal utama C = ⟨g(x)⟩ di dalam R_n = F_q[x]/(x^n - 1) dan memetakan seluruh kata kode ke kelipatan m(x)g(x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan setiap anggota C memiliki representasi unik m(x)g(x) dengan deg(m) < k.</p>
<h4>Poin bahasan</h4><ul><li>teorema ideal utama: R_n adalah gelanggang ideal utama (principal ideal ring)</li><li>setiap kata kode c(x) ∈ ⟨g(x)⟩ dapat ditulis secara unik sebagai c(x) = m(x)g(x) dengan deg(m) ≤ k - 1</li><li>perbedaan perkalian di F_q[x] dengan perkalian modulo (x^n - 1)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ideal utama ⟨g(x)⟩ ⊆ R_n, polinomial pesan m(x) dengan deg(m) < k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil polinomial pesan m(x) berderajat ≤ k - 1.
2. Kalikan m(x)g(x) di F_q[x] (derajatnya otomatis ≤ (k-1)+r = n-1).
3. Tidak perlu reduksi modulo x^n - 1 karena derajat sudah < n.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada C = ⟨1 + x + x^3⟩ ⊆ F_2[x]/(x^7 - 1) (k = 4), pesan m(x) = 1 + x^3 (vektor (1,0,0,1)) menghasilkan kata kode c(x) = (1+x^3)(1+x+x^3) = 1 + x + x^4 + x^6 (mod 2), berderajat 6 < 7.<br><strong>Latihan Mandiri:</strong> Berapa derajat maksimum hasil kali m(x)g(x) bila n = 15 dan g(x) berderajat 4? <em>Kunci:</em> k = 11 sehingga deg(m) ≤ 10; derajat maksimum m(x)g(x) adalah 10 + 4 = 14 (< 15).</p>
<h4>Batas Cakupan</h4><p>Keunikan representasi m(x)g(x) berlaku hanya saat deg(m) < k.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan langsung bagi definisi encoding siklik pada Bab 17. Sumber: van Lint (1999), Bab 6.1 (Principal Ideals in R_n).</p>
<h4>Kesalahan umum</h4><p>Menganggap m_1(x)g(x) dan m_2(x)g(x) selalu berbeda jika deg(m) dibiarkan ≥ k.</p>
</details>
<details>
<summary><h3>E. Repeated-root sebagai batas</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan dampak faktor berulang pada x^n - 1 ketika char(F_q) | n, misalnya sifat orthogonality dan dekomposisi akar yang tidak lagi bebas kuadrat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberikan contoh kode siklik repeated-root dan membedakan faktorisasi x^n - 1-nya dari kasus simple-root.</p>
<h4>Poin bahasan</h4><ul><li>contoh n = 4 atas F_2: x^4 - 1 = (x + 1)^4</li><li>struktur ideal ⟨(x + 1)^j⟩ membentuk rantai bersarang tanpa komplemen langsung</li><li>alasan teori akar BCH standar memerlukan asumsi gcd(n, q) = 1</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktorisasi berulang (x^n - 1) = (x^{n_0} - 1)^{p^e} dengan n = p^e n_0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Faktorkan p^e terbesar dari n (p = char(F_q)).
2. Tulis x^n - 1 = (x^{n_0} - 1)^{p^e} (identitas Frobenius).
3. Catat multiplisitas setiap faktor tak tereduksi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Atas F_2 dengan n = 8, identitas Frobenius memberi x^8 - 1 = (x - 1)^8 = (x + 1)^8. Jadi setiap kode siklik panjang 8 atas F_2 dibangkitkan oleh g(x) = (x + 1)^j (0 ≤ j ≤ 8). Kode tersebut tidak dapat diurai menjadi jumlah langsung ideal-ideal saling lepas seperti kasus n = 7.<br><strong>Latihan Mandiri:</strong> Uraikan polinomial x^6 - 1 atas F_3 menggunakan identitas Frobenius! <em>Kunci:</em> Karena 3 | 6, x^6 - 1 = (x^2 - 1)^3 = (x - 1)^3 (x + 1)^3 (mod 3).</p>
<h4>Batas Cakupan</h4><p>Fokus pada identifikasi batas; teori kode repeated-root penuh (Castagnoli dkk.) berada di luar cakupan pengantar ini.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan menyiapkan definisi check polynomial h(x) serta defining set di Bab 16. Sumber: Huffman &amp; Pless (2003), Bab 4.1 (Repeated-Root Cyclic Codes).</p>
<h4>Kesalahan umum</h4><p>Mengira faktorisasi x^n - 1 selalu memiliki faktor-faktor berbeda tanpa memeriksa apakah char(F_q) membagi n.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Check polynomial, roots, dan syndrome siklik</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membahas polinomial pemeriksa paritas (check polynomial) h(x) = (x^n - 1)/g(x), akar g(x) di lapangan ekstensi F_{q^m}, defining set secara eksplisit, serta uji evaluasi akar kata kode.</p>
<details>
<summary><h3>A. Identitas generator dan check polynomial</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan check polynomial h(x) = (x^n - 1)/g(x) berderajat k dan membuktikan bahwa c(x) ∈ C jika dan hanya jika c(x)h(x) ≡ 0 (mod x^n - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung check polynomial h(x) dari g(x) dan memverifikasi keanggotaan kata kode melalui perkalian c(x)h(x).</p>
<h4>Poin bahasan</h4><ul><li>identitas fundamental: g(x) h(x) = x^n - 1 di F_q[x]</li><li>derajat h(x) = n - deg(g) = k (sama dengan dimensi kode)</li><li>syarat keanggotaan: c(x) ∈ C ⇔ c(x) h(x) ≡ 0 (mod x^n - 1)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Generator g(x), check polynomial h(x) = (x^n - 1)/g(x), deg(h) = k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi x^n - 1 dengan g(x) atas F_q untuk memperoleh h(x).
2. Verifikasi g(x)h(x) = x^n - 1 dan deg(h) = k.
3. Untuk menguji kata c(x), hitung c(x)h(x) mod (x^n - 1) dan cek apakah bernilai 0.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode siklik [7, 4, 3]_2 dengan g(x) = 1 + x + x^3, check polynomial-nya adalah h(x) = (x^7 - 1)/(1 + x + x^3) = 1 + x + x^2 + x^4 (berderajat k = 4). Ambil kata kode c(x) = g(x): c(x)h(x) = x^7 - 1 ≡ 0 (mod x^7 - 1).<br><strong>Latihan Mandiri:</strong> Tentukan check polynomial h(x) untuk kode pengulangan biner [5, 1, 5]_2 yang dibangkitkan oleh g(x) = 1 + x + x^2 + x^3 + x^4! <em>Kunci:</em> h(x) = (x^5 - 1)/g(x) = x - 1 = x + 1 (mod 2), berderajat k = 1.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk kode siklik; matriks pemeriksa paritas H juga dapat dibentuk dari koefisien balik (reciprocal) h*(x).</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti Bab 15 dan menyiapkan deskripsi akar di lapangan ekstensi pada Subbab 16B. Sumber: Huffman &amp; Pless (2003), Bab 4.2 (Check Polynomial).</p>
<h4>Kesalahan umum</h4><p>Menulis deg(h) = n - k alih-alih deg(h) = k (sebenarnya deg(g) = n - k dan deg(h) = k).</p>
</details>
<details>
<summary><h3>B. Akar di extension field</h3></summary>
<p><strong>Catatan:</strong> Menemukan lapangan ekstensi terkecil F_{q^m} (splitting field) yang memuat seluruh n akar ke-n dari satuan α^0, α^1, ..., α^{n-1} ketika gcd(n, q) = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan orde multiplikatif m dari q modulo n sehingga F_{q^m} memuat akar primitif ke-n dari satuan α.</p>
<h4>Poin bahasan</h4><ul><li>syarat keberadaan akar primitif ke-n di F_{q^m}: n | (q^m - 1)</li><li>m = ord_n(q) sebagai bilangan bulat positif terkecil sehingga q^m ≡ 1 (mod n)</li><li>setiap akar g(x) berupa perpangkatan α^i di F_{q^m}</li></ul>
<h4>Definisi &amp; notasi</h4><p>Akar primitif ke-n dari satuan α ∈ F_{q^m}, ekstensi derajat m = ord_n(q).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan gcd(n, q) = 1.
2. Hitung q^1, q^2, q^3, ... (mod n) hingga ditemukan q^m ≡ 1 (mod n).
3. Lapangan ekstensi terkecil yang memuat semua akar x^n - 1 adalah F_{q^m}.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk q = 2 dan n = 7: 2^1 = 2, 2^2 = 4, 2^3 = 8 ≡ 1 (mod 7). Jadi m = 3, dan seluruh akar x^7 - 1 berada di lapangan F_{2^3} = F_8. Untuk q = 2 dan n = 15: 2^4 = 16 ≡ 1 (mod 15), sehingga m = 4 (lapangan F_{16}).<br><strong>Latihan Mandiri:</strong> Tentukan derajat ekstensi terkecil m sehingga F_{2^m} memuat semua akar x^9 - 1 atas F_2! <em>Kunci:</em> 2^1=2, 2^2=4, 2^3=8, 2^4=7, 2^5=5, 2^6=1 (mod 9), sehingga m = 6 (lapangan F_{64}).</p>
<h4>Batas Cakupan</h4><p>Konstruksi tabel logaritma diskrit penuh lapangan ekstensi besar tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Mendasari pembentukan defining set eksplisit pada Subbab 16C. Sumber: Ling &amp; Xing (2004), Bab 3.3 &amp; Bab 7.3 (Splitting Field of x^n - 1).</p>
<h4>Kesalahan umum</h4><p>Menebak bahwa semua akar x^n - 1 selalu sudah berada di lapangan dasar F_q.</p>
</details>
<details>
<summary><h3>C. Defining set secara eksplisit</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan defining set T = { i ∈ Z_n : g(α^i) = 0 } sebagai himpunan eksponen akar yang tertutup terhadap cyclotomic coset q-ary.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun cyclotomic coset C_s = { s, sq, sq^2, ... mod n } dan membentuk defining set T dari polinomial g(x).</p>
<h4>Poin bahasan</h4><ul><li>definisi cyclotomic coset modulo n terhadap q: C_s = { s·q^j mod n : j ≥ 0 }</li><li>syarat ketertutupan: jika i ∈ T maka iq mod n ∈ T (karena g berkoefisien di F_q)</li><li>hubungan langsung: g(x) = ∏_{i ∈ T} (x - α^i) dan |T| = deg(g) = n - k</li></ul>
<h4>Definisi &amp; notasi</h4><p>Defining set T ⊆ {0, 1, ..., n-1}, q-ary cyclotomic coset C_s.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih eksponen akar i dan hitung seluruh orbit {i, iq, iq^2, ... mod n}.
2. Gabungkan coset yang menjadi akar g(x) membentuk himpunan T.
3. Periksa |T| = deg(g) = n - k.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk q = 2, n = 7, cyclotomic coset modulo 7 adalah C_0 = {0}, C_1 = {1, 2, 4}, dan C_3 = {3, 6, 5}. Jika g(x) = 1 + x + x^3 memiliki α sebagai akar, maka defining set-nya adalah T = C_1 = {1, 2, 4} dengan |T| = 3 = deg(g).<br><strong>Latihan Mandiri:</strong> Tuliskan seluruh cyclotomic coset 2-ary modulo n = 15 yang memuat elemen 1 dan 3! <em>Kunci:</em> C_1 = {1, 2, 4, 8} dan C_3 = {3, 6, 12, 9} (keduanya berukuran 4).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kode siklik simple-root (gcd(n, q) = 1).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 16B dan dipakai menguji kata kode dengan evaluasi di Subbab 16D. Sumber: Huffman &amp; Pless (2003), Bab 4.4 (Defining Sets and Cyclotomic Cosets).</p>
<h4>Kesalahan umum</h4><p>Memasukkan satu eksponen i ke T tanpa menyertakan seluruh anggota cyclotomic coset-nya, sehingga polinomial yang terbentuk tidak berkoefisien di F_q.</p>
</details>
<details>
<summary><h3>D. Evaluasi polynomial codeword</h3></summary>
<p><strong>Catatan:</strong> Membuktikan karakterisasi akar: c(x) ∈ C jika dan hanya jika c(α^i) = 0 untuk setiap i ∈ T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu kata c(x) merupakan kata kode sah dengan mengevaluasinya pada akar-akar α^i (i ∈ T).</p>
<h4>Poin bahasan</h4><ul><li>teorema karakterisasi: g(x) | c(x) ⇔ c(α^i) = 0 untuk semua i ∈ T</li><li>kaitan dengan matriks H berbasis Vandermonde pada akar α^i</li><li>penerapan pada evaluasi batas BCH (deretan akar berurutan)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai evaluasi c(α^i) ∈ F_{q^m} untuk i ∈ T.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil akar representatif setiap cyclotomic coset di T.
2. Substitusi x = α^i ke dalam polinomial c(x) menggunakan aritmetika F_{q^m}.
3. Jika seluruh evaluasi bernilai 0, maka c(x) ∈ C.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di F_8 = F_2[α]/(α^3 + α + 1) untuk kode [7, 4, 3]_2 (T = {1, 2, 4}), cukup uji c(α) = 0. Ambil c(x) = 1 + x + x^3: c(α) = 1 + α + α^3 = 0 di F_8, jadi sah. Sementara untuk r(x) = 1 + x^2: r(α) = 1 + α^2 ≠ 0, jadi bukan kata kode.<br><strong>Latihan Mandiri:</strong> Di F_8 (α^3 = α + 1), hitung r(α) untuk kata diterima r(x) = 1 + x + x^2 + x^3! <em>Kunci:</em> r(α) = (1 + α + α^3) + α^2 = 0 + α^2 = α^2 ≠ 0 (terdeteksi error di posisi x^2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi di lapangan ekstensi F_{q^m}; algoritma pencarian akar Chien tidak dibahas rinci.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 16C dan ditutup catatan multiplicity akar di Subbab 16E. Sumber: Ling &amp; Xing (2004), Bab 7.3 (Zeroes of Cyclic Codes).</p>
<h4>Kesalahan umum</h4><p>Hanya menguji satu akar dari satu coset padahal T terdiri dari beberapa cyclotomic coset berbeda.</p>
</details>
<details>
<summary><h3>E. Batas multiplicity akar</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa uji evaluasi sederhana c(α^i) = 0 gagal memadai bila g(x) memiliki akar berlipat (multiplicity > 1) pada kasus repeated-root.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan syarat keterbagian oleh (x - β) dengan syarat keterbagian oleh (x - β)^m menggunakan turunan Hasse.</p>
<h4>Poin bahasan</h4><ul><li>bila (x - β)^2 membagi g(x), maka c(β) = 0 saja belum cukup; perlu pula c'(β) = 0</li><li>kondisi simple-root (gcd(n, q) = 1) menjamin seluruh akar di T bermultiplicity tepat 1</li><li>mengapa kode BCH/RS selalu beroperasi pada simple-root</li></ul>
<h4>Definisi &amp; notasi</h4><p>Multiplisitas akar m_β ≥ 1, uji turunan formal c'(β) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa faktorisasi x^n - 1 untuk mendeteksi ada tidaknya akar berulang.
2. Bila ada akar berulang berorde m, wajib periksa c(β) = c'(β) = ... = c^{(m-1)}(β) = 0 (melalui turunan Hasse di karakteristik p).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di F_2[x]/(x^4 - 1), ambil g(x) = (x + 1)^2 = 1 + x^2. Polinomial c(x) = 1 + x memenuhi c(1) = 0, namun g(x) tidak membagi c(x) karena c'(1) = 1 ≠ 0. Jadi uji c(1) = 0 saja salah meloloskan c(x) bukan kata kode.<br><strong>Latihan Mandiri:</strong> Jika g(x) = (x - 1)^2 atas F_2, manakah di antara c_1(x) = 1 + x dan c_2(x) = 1 + x^2 yang merupakan kelipatan g(x)? <em>Kunci:</em> Hanya c_2(x) = (1 + x)^2 (karena c_2(1) = 0 dan c_2'(1) = 0).</p>
<h4>Batas Cakupan</h4><p>Menutup analisis akar kode siklik sebelum masuk ke teknik encoding dan decoding polinomial di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dan menyiapkan proses encoding/decoding kode siklik di Bab 17. Sumber: Huffman &amp; Pless (2003), Bab 4.1 (Simple vs Repeated Roots).</p>
<h4>Kesalahan umum</h4><p>Menganggap c(β) = 0 cukup untuk menjamin (x - β)^2 | c(x).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Encoding dan decoding kode siklik</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menguraikan langkah praktis encoding polinomial m(x)g(x), pembagian polinomial oleh g(x) maupun check polynomial h(x), pemeriksaan hasil encode, perhitungan syndrome polynomial s(x) = r(x) mod g(x), serta batas skema decoding yang dipilih.</p>
<details>
<summary><h3>A. Kelipatan m(x)g(x)</h3></summary>
<p><strong>Catatan:</strong> Melaksanakan encoding tak sistematik kode siklik melalui perkalian polinomial pesan m(x) dengan generator g(x) atas F_q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kata kode polinomial c(x) = m(x)g(x) dan membedakannya dari encoding sistematik x^{n-k}m(x) - (x^{n-k}m(x) mod g(x)).</p>
<h4>Poin bahasan</h4><ul><li>encoding tak sistematik: c(x) = m(x)g(x) dengan deg(m) < k</li><li>encoding sistematik: hitung sisa b(x) = x^{n-k}m(x) mod g(x), lalu c(x) = x^{n-k}m(x) - b(x)</li><li>keunggulan encoding sistematik: bit pesan asli langsung tampak pada k posisi tertinggi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polinomial pesan m(x) berderajat < k, sisa pembagian b(x) berderajat < n - k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. (Tak sistematik) Kalikan langsung m(x)·g(x) di F_q[x].
2. (Sistematik) Geser m(x) sebesar n - k menjadi x^{n-k}m(x), bagi dengan g(x) untuk memperoleh sisa b(x), lalu bentuk c(x) = x^{n-k}m(x) - b(x).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk kode siklik [7, 4, 3]_2 dengan g(x) = 1 + x + x^3 dan pesan m(x) = 1 + x^2: (1) Tak sistematik: c(x) = (1+x^2)(1+x+x^3) = 1 + x + x^2 + x^5 (mod 2). (2) Sistematik: x^3 m(x) = x^3 + x^5 dibagi (1 + x + x^3) menggunakan x^3 ≡ 1 + x dan x^5 ≡ x^2 + x^3 menghasilkan sisa b(x) = x^2, sehingga c_sys(x) = x^2 + x^3 + x^5 (cek: c_sys(x) mod (1 + x + x^3) = 0).<br><strong>Latihan Mandiri:</strong> Gunakan g(x) = 1 + x + x^3 atas F_2 untuk menghitung kata kode tak sistematik bagi pesan m(x) = 1 + x! <em>Kunci:</em> (1+x)(1+x+x^3) = 1 + x^2 + x^3 + x^4 (mod 2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada aritmetika polinomial; implementasi register geser (LFSR) hanya disebut sekilas sebagai konteks.</p>
<h4>Keterkaitan</h4><p>Menerapkan representasi ideal Bab 15D ke prosedur kerja konkret sebelum pemeriksaan pada Subbab 17B. Sumber: Ling &amp; Xing (2004), Bab 7.2 (Systematic vs Non-systematic Cyclic Encoding).</p>
<h4>Kesalahan umum</h4><p>Pada encoding sistematik atas F_q (q > 2), lupa mengurangkan sisa (-b(x)) dan malah menambahkannya (+b(x)).</p>
</details>
<details>
<summary><h3>B. Pembagian dengan check polynomial</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan relasi c(x)h(x) ≡ 0 (mod x^n - 1) dan pembagian polinomial untuk memverifikasi kelayakan kata kode secara cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi c(x) ∈ C baik melalui uji sisa c(x) mod g(x) = 0 maupun uji c(x)h(x) mod (x^n - 1) = 0.</p>
<h4>Poin bahasan</h4><ul><li>dua uji ekuivalen: g(x) | c(x) dan c(x)h(x) ≡ 0 (mod x^n - 1)</li><li>penurunan pesan asli dari encoding tak sistematik melalui hasil bagi c(x) / g(x) (sisa 0)</li><li>keuntungan membagi langsung oleh g(x) ketika deg(g) kecil</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hasil bagi q(x) = c(x)/g(x), sisa r(x) = c(x) mod g(x).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi c(x) dengan g(x) atas F_q.
2. Bila sisa r(x) = 0, c(x) sah dan hasil baginya tepat pesan m(x) (untuk tak sistematik).
3. Atau verifikasi c(x)h(x) mod (x^n - 1) = 0.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Verifikasi kata kode c(x) = 1 + x + x^2 + x^5 atas F_2 dengan g(x) = 1 + x + x^3: pembagian panjang memberi hasil bagi 1 + x^2 dan sisa 0, membuktikan c(x) sah dan pesan aslinya m(x) = 1 + x^2. Cek check polynomial h(x) = 1 + x + x^2 + x^4: c(x)h(x) ≡ 0 (mod x^7 - 1).<br><strong>Latihan Mandiri:</strong> Periksa apakah c(x) = 1 + x + x^4 merupakan kata kode sah bagi g(x) = 1 + x + x^3 atas F_2! <em>Kunci:</em> x^4 ≡ x^2 + x mod g(x), sehingga c(x) ≡ 1 + x + x^2 + x = 1 + x^2 ≠ 0 (bukan kata kode).</p>
<h4>Batas Cakupan</h4><p>Pembagian dilakukan di F_q[x] dengan aritmetika koefisien modulo q.</p>
<h4>Keterkaitan</h4><p>Mengonfirmasi keluaran Subbab 17A sebelum daftar periksa lengkap di Subbab 17C. Sumber: Huffman &amp; Pless (2003), Bab 4.2 (Encoding and Checking via g and h).</p>
<h4>Kesalahan umum</h4><p>Membagi dengan h(x) alih-alih g(x) saat menguji apakah g(x) | c(x).</p>
</details>
<details>
<summary><h3>C. Pemeriksaan codeword hasil encode</h3></summary>
<p><strong>Catatan:</strong> Melaksanakan verifikasi ganda terhadap kata kode hasil encode: batas derajat < n, koefisien di F_q, keterbagian oleh g(x), dan kecocokan blok pesan (untuk mode sistematik).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan daftar periksa validasi encoder sebelum data diproses ke tahap decoding.</p>
<h4>Poin bahasan</h4><ul><li>uji batas derajat: deg(c(x)) ≤ n - 1</li><li>uji validitas koefisien: semua koefisien berada di F_q</li><li>uji keterbagian: c(x) mod g(x) = 0 dan verifikasi posisi simbol pesan pada encoding sistematik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kata kode kandidat c(x), daftar uji 4 langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan panjang vektor n dan semua simbol di F_q.
2. Periksa c(x) mod g(x) = 0.
3. Untuk mode sistematik, pastikan k koefisien tertinggi cocok dengan m(x).
4. Tandai kata kode lolos sertifikasi encoder.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada Subbab 17A dihasilkan c_sys(x) = x^2 + x^3 + x^5 untuk n = 7, k = 4, m(x) = 1 + x^2, dan g(x) = 1 + x + x^3. Uji: (1) deg = 5 < 7; (2) koefisien di F_2; (3) c_sys mod g = (x^2 + x^3 + x^5) mod (x^3+x+1): x^3 ≡ x+1, x^5 ≡ x^3+x^2 ≡ x^2+x+1, jumlah dengan x^2 = (x^2) + (x+1) + (x^2+x+1) = 0 (mod 2); (4) koefisien x^3..x^6 adalah (1, 0, 1, 0) = m(x). Lolos!<br><strong>Latihan Mandiri:</strong> Sebuah encoder sistematik [7, 4, 3]_2 menghasilkan c(x) = x^7 + x^3 + x. Mengapa output ini langsung gagal uji pertama? <em>Kunci:</em> Karena derajatnya 7 ≥ n = 7 (keluar dari batas panjang blok 7).</p>
<h4>Batas Cakupan</h4><p>Hanya memvalidasi integritas keluaran encoder, bukan mendeteksi error transmisi.</p>
<h4>Keterkaitan</h4><p>Menjamin kata kode sah sebelum masuk ke syndrome polynomial pada Subbab 17D. Sumber: Ling &amp; Xing (2004), Bab 7.2 (Encoder Verification).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi koefisien x^k..x^{n-1} pada encoding sistematik ketika ada suku pangkat tertinggi yang kebetulan berkoefisien 0.</p>
</details>
<details>
<summary><h3>D. Syndrome polynomial</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan syndrome polynomial s(x) = r(x) mod g(x) berderajat < n - k dan membuktikan sifat invariansi s(x) = e(x) mod g(x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung syndrome polynomial s(x) untuk kata diterima r(x) dan memanfaatkannya untuk mendeteksi atau mengoreksi error siklik.</p>
<h4>Poin bahasan</h4><ul><li>definisi s(x) = r(x) mod g(x) dengan deg(s(x)) < n - k</li><li>bukti invariansi: r(x) = c(x) + e(x) = m(x)g(x) + e(x) ⇒ s(x) = e(x) mod g(x)</li><li>identitas pergeseran syndrome: syndrome dari xr(x) mod (x^n - 1) tepat sama dengan xs(x) mod g(x)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Syndrome polynomial s(x) ∈ F_q[x] dengan deg(s) < n - k.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bagi polinomial diterima r(x) dengan g(x) atas F_q.
2. Ambil sisanya sebagai s(x).
3. Bila s(x) = 0, r(x) ∈ C; bila s(x) ≠ 0, error terdeteksi dan dicocokkan ke pola error berbobot kecil.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada kode siklik [7, 4, 3]_2 (g(x) = 1 + x + x^3), misal diterima r(x) = 1 + x^2 + x^5. Reduksi mod g(x): x^3 ≡ 1 + x, sehingga x^5 ≡ x^2 + x^3 ≡ 1 + x + x^2. Maka s(x) = (1 + x^2) + (1 + x + x^2) = x (mod 2). Karena s(x) = x berderajat < 3 dan berbobot 1, pola error tunggalnya adalah e(x) = x, sehingga koreksi ĉ(x) = r(x) + x = 1 + x + x^2 + x^5.<br><strong>Latihan Mandiri:</strong> Menggunakan g(x) = 1 + x + x^3 atas F_2, hitung syndrome polynomial s(x) untuk error tunggal e(x) = x^4! <em>Kunci:</em> x^4 = x·x^3 ≡ x(1 + x) = x + x^2 (mod g(x)).</p>
<h4>Batas Cakupan</h4><p>Koreksi langsung memakai bobot s(x) ≤ t disebut error trapping; untuk kasus umum t ≥ 2 diperlukan dekoder seperti Meggitt atau Berlekamp-Massey.</p>
<h4>Keterkaitan</h4><p>Menghubungkan syndrome vektor Bab 9 ke bentuk polinomial siklik dan dibahas batasnya di Subbab 17E. Sumber: Huffman &amp; Pless (2003), Bab 4.2 &amp; Bab 4.5 (Cyclic Syndrome Decoding).</p>
<h4>Kesalahan umum</h4><p>Menganggap syndrome polynomial s(x) tidak perlu direduksi ulang modulo g(x) setelah dikalikan x.</p>
</details>
<details>
<summary><h3>E. Batas decoding yang dipilih</h3></summary>
<p><strong>Catatan:</strong> Menentukan batas kemampuan koreksi dari metode decoding yang dipilih (misal error-trapping, bounded-distance, atau syndrome lookup) terhadap jarak minimum kode siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih strategi decoding yang sepadan dengan parameter kode dan menyebutkan kegagalan yang mungkin terjadi.</p>
<h4>Poin bahasan</h4><ul><li>perbandingan bounded-distance decoding (koreksi ≤ t_max) vs error-trapping decoding</li><li>kapan error-trapping gagal: jika pola error tersebar lebih lebar daripada jendela n - k</li><li>batas komputasi dan risiko salah koreksi (miscorrection) bila bobot error > t_max</li></ul>
<h4>Definisi &amp; notasi</h4><p>Radius koreksi algoritma t_alg ≤ t_max = ⌊(d_min - 1)/2⌋.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi batas koreksi t_max dari jarak minimum kode.
2. Periksa apakah algoritma decoding yang dipilih mencapai penuh t_max atau lebih rendah.
3. Dokumentasikan jenis error di luar radius yang dapat memicu miscorrection atau penolakan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode siklik [7, 4, 3]_2 memiliki n - k = 3 dan t_max = 1, sehingga metode error-trapping berhasil penuh karena setiap error berbobot 1 pasti tertangkap pada jendela 3 bit setelah ≤ 6 kali shift. Namun pada kode Golay [23, 12, 7]_2 (t_max = 3, redundansi 11), error-trapping murni tidak menjamin seluruh 3 error berjarak rata tertangkap tanpa modifikasi tambahan.<br><strong>Latihan Mandiri:</strong> Sebuah kode siklik [15, 7, 5]_2 (t_max = 2) mendapat pola error 2 bit pada posisi 0 dan 8 (jarak siklik 7). Dengan panjang jendela redundansi n - k = 8, apakah masih bisa digeser masuk ke satu jendela 8 bit berurutan? <em>Kunci:</em> Ya, jarak dari posisi 0 ke 8 inklusif adalah 9, tetapi arah balik dari posisi 8 ke 0 (8,9,10,11,12,13,14,0) panjangnya 8 bit sehingga tetap tertangkap dalam satu jendela!</p>
<h4>Batas Cakupan</h4><p>Menutup bagian kode siklik sebelum membandingkannya dengan kode evaluasi Generalized Reed-Solomon (GRS) di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka perbandingan terhadap kode GRS (MDS) di Bab 18. Sumber: Ling &amp; Xing (2004), Bab 7.2 &amp; van Lint (1999), Bab 6.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan batas jarak teoretis t_max kode dengan jaminan semua algoritma decoding heuristik.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Generalized Reed–Solomon sebagai pembanding</h2></summary>
<p><strong>Catatan:</strong> Bab 18 memperkenalkan keluarga kode Generalized Reed–Solomon (GRS) berbasis evaluasi polinomial pada titik berbeda dengan pengali koordinat v_i, membuktikan pencapaian batas Singleton d = n - k + 1 (MDS), dan membandingkannya dengan kode siklik.</p>
<details>
<summary><h3>A. Titik evaluasi berbeda</h3></summary>
<p><strong>Catatan:</strong> Memilih n titik evaluasi yang saling berbeda a_1, a_2, ..., a_n ∈ F_q sebagai tulang punggung konstruksi kode evaluasi Reed–Solomon dan GRS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun himpunan titik evaluasi valid dan memahami batas panjang maksimum n ≤ q (atau q + 1 bila diperluas).</p>
<h4>Poin bahasan</h4><ul><li>syarat mutlak: a_i ∈ F_q dan a_i ≠ a_j untuk setiap i ≠ j</li><li>batas panjang blok RS/GRS primitif: n ≤ q (berbeda dari kode biner panjang besar)</li><li>peran akar primitif β ∈ F_q^* bila ingin memperoleh struktur siklik</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor titik evaluasi a = (a_1, a_2, ..., a_n) ∈ F_q^n dengan a_i berbeda semua.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pilih ukuran lapangan F_q.
2. Pilih n ≤ q elemen berbeda dari F_q.
3. Pastikan tidak ada dua koordinat yang memiliki nilai evaluasi sama.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Atas lapangan F_7 = {0, 1, 2, 3, 4, 5, 6}, kita dapat memilih n = 5 titik evaluasi berbeda misalnya a = (0, 1, 2, 3, 4) atau menggunakan seluruh elemen tak nol F_7^* yaitu n = 6 titik: (1, 2, 3, 4, 5, 6).<br><strong>Latihan Mandiri:</strong> Berapakah panjang blok maksimum n bagi kode Reed–Solomon standar (tanpa titik tak hingga) yang didefinisikan atas lapangan F_8? <em>Kunci:</em> Karena |F_8| = 8, panjang maksimumnya adalah n = 8 (atau n = 7 jika mengecualikan titik 0 agar bersifat siklik).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada evaluasi titik di F_q; ekstensi titik tak hingga ∞ hanya dicatat sebagai batas perbandingan.</p>
<h4>Keterkaitan</h4><p>Mengawali pembanding GRS terhadap kode siklik Bab 14–17 dan dilanjutkan pengali v_i pada Subbab 18B. Sumber: Huffman &amp; Pless (2003), Bab 5.3 (Generalized Reed-Solomon Codes).</p>
<h4>Kesalahan umum</h4><p>Memilih dua titik evaluasi sama (a_i = a_j) yang menyebabkan kode kehilangan jarak minimum.</p>
</details>
<details>
<summary><h3>B. Pengali koordinat v_i</h3></summary>
<p><strong>Catatan:</strong> Menambahkan vektor pengali skalar tak nol v = (v_1, v_2, ..., v_n) ∈ (F_q^*)^n sehingga setiap kata kode GRS berupa (v_1 f(a_1), ..., v_n f(a_n)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kode RS standar (semua v_i = 1) dari kode GRS umum serta memverifikasi bahwa v_i ≠ 0 menjaga bobot Hamming tetap.</p>
<h4>Poin bahasan</h4><ul><li>definisi GRS_k(a, v) = { (v_1 f(a_1), v_2 f(a_2), ..., v_n f(a_n)) : f ∈ F_q[x], deg(f) < k }</li><li>syarat v_i ∈ F_q \ {0} untuk seluruh i = 1, ..., n</li><li>alasan penting pengali v_i: dual dari kode GRS kembali merupakan kode GRS (dengan vektor v' baru)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vektor pengali v = (v_1, ..., v_n) dengan v_i ∈ F_q^*, kata kode (v_1 f(a_1), ..., v_n f(a_n)).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi polinomial pesan f(x) di setiap titik a_i.
2. Kalikan hasil evaluasi dengan pengali v_i modulo q.
3. Susun vektor kata kode GRS panjang n.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Atas F_7, ambil k = 2, n = 4, a = (1, 2, 3, 4), dan v = (1, 2, 3, 1). Untuk polinomial pesan f(x) = 2 + x (deg 1 < 2): f(a) = (3, 4, 5, 6). Kalikan koordinat demi koordinat dengan v mod 7: c = (1·3, 2·4, 3·5, 1·6) = (3, 1, 1, 6) mod 7.<br><strong>Latihan Mandiri:</strong> Dengan parameter a dan v yang sama di atas F_7, hitung kata kode GRS untuk polinomial konstan f(x) = 3! <em>Kunci:</em> f(a) = (3,3,3,3); c = (1·3, 2·3, 3·3, 1·3) = (3, 6, 2, 3) mod 7.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rumus Lagrange eksplisit untuk mencari vektor dual v'.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 18A dan menyiapkan pembatasan derajat polinomial pada Subbab 18C. Sumber: Roth (2006) &amp; Huffman &amp; Pless (2003), Bab 5.3 (Theorem 5.3.3).</p>
<h4>Kesalahan umum</h4><p>Mengizinkan ada entri v_i = 0, yang secara efektif memendekkan kode dan merusak jarak minimum d.</p>
</details>
<details>
<summary><h3>C. Batas derajat polinomial</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan hubungan langsung antara dimensi k kode GRS dan syarat batas derajat polinomial pesan deg(f(x)) < k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah akar maksimum polinomial pesan f(x) ≠ 0 dan menyusun matriks generator Vandermonde terboboti.</p>
<h4>Poin bahasan</h4><ul><li>ruang vektor P_{<k} = { f ∈ F_q[x] : deg(f) < k } berdimensi tepat k</li><li>teorema dasar aljabar di lapangan: polinomial tak nol f(x) berderajat ≤ k - 1 memiliki paling banyak k - 1 akar berbeda di F_q</li><li>bentuk matriks generator G = [ v_j · a_j^{i-1} ] berukuran k × n</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ruang polinomial P_{<k}, matriks Vandermonde terboboti G ∈ F_q^{k × n}.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Susun basis polinomial {1, x, x^2, ..., x^{k-1}}.
2. Evaluasi tiap basis di (a_1, ..., a_n) lalu kalikan kolom ke-j dengan v_j.
3. Pastikan rank(G) = k karena seluruh a_i berbeda.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Untuk k = 3, n = 5, a = (0, 1, 2, 3, 4), dan semua v_j = 1 atas F_5, baris matriks generator G adalah evaluasi 1, x, dan x^2: baris 1 = (1, 1, 1, 1, 1), baris 2 = (0, 1, 2, 3, 4), baris 3 = (0, 1, 4, 4, 1) mod 5. Determinan submatriks 3 × 3 manapun berupa determinan Vandermonde yang tak nol.<br><strong>Latihan Mandiri:</strong> Berapa banyak akar berbeda paling banyak yang dapat dimiliki oleh polinomial tak nol f(x) pada kode GRS berdimensi k = 4 atas F_{11}? <em>Kunci:</em> Karena deg(f) ≤ 3, paling banyak 3 akar berbeda.</p>
<h4>Batas Cakupan</h4><p>Syarat maksimal k - 1 akar bergantung pada sifat integral domain lapangan F_q (gagal pada gelanggang komposit seperti Z_6).</p>
<h4>Keterkaitan</h4><p>Menjadi bukti utama jarak minimum d = n - k + 1 pada Subbab 18D. Sumber: Ling &amp; Xing (2004), Bab 5.4 &amp; Bab 9.1 (Reed-Solomon Codes).</p>
<h4>Kesalahan umum</h4><p>Memasukkan suku x^k ke dalam polinomial pesan (deg(f) = k) sehingga menaikkan dimensi tanpa menjaga jarak d = n - k + 1.</p>
</details>
<details>
<summary><h3>D. Jarak n−k+1</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa setiap kode GRS_k(a, v) mencapai batas atas Singleton d_min = n - k + 1 sehingga merupakan kode MDS (Maximum Distance Separable).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan kedua arah pertidaksamaan: batas bawah d ≥ n - k + 1 (dari akar polinomial) dan batas atas d ≤ n - k + 1 (Singleton bound).</p>
<h4>Poin bahasan</h4><ul><li>batas Singleton untuk sembarang kode linear [n, k, d]_q: d ≤ n - k + 1</li><li>bukti batas bawah GRS: setiap f ≠ 0 punya ≤ k - 1 nol di {a_i}, dan v_i ≠ 0, jadi wt_H(c) ≥ n - (k - 1) = n - k + 1</li><li>kesimpulan: d_min = n - k + 1 dan radius koreksi unik t_max = ⌊(n - k)/2⌋</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter kode GRS/MDS: [n, k, n - k + 1]_q, radius koreksi t_max = ⌊(n - k)/2⌋.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi GRS memenuhi syarat a_i berbeda dan v_i ≠ 0.
2. Hitung d_min = n - k + 1.
3. Hitung kapasitas koreksi simbol t_max = ⌊(n - k)/2⌋.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Kode GRS atas F_7 dengan n = 6 dan k = 2 memiliki jarak minimum d_min = 6 - 2 + 1 = 5 dan mampu mengoreksi hingga t_max = ⌊(6 - 2)/2⌋ = 2 simbol salah. Saksi bobot tepat 5 dicapai oleh polinomial f(x) = x - a_1 yang tepat bernilai nol di satu titik a_1.<br><strong>Latihan Mandiri:</strong> Sebuah kode Reed–Solomon [255, 223, d]_{256} (dipakai pada standar telekomunikasi ruang angkasa) memiliki parameter n = 255 dan k = 223. Hitung jarak minimum d dan kapasitas koreksi simbol maksimum t_max! <em>Kunci:</em> d = 255 - 223 + 1 = 33; t_max = ⌊32/2⌋ = 16 simbol (16 byte).</p>
<h4>Batas Cakupan</h4><p>Pencapaian batas Singleton membutuhkan lapangan F_q cukup besar (n ≤ q); tidak berlaku untuk kode biner non-trivial.</p>
<h4>Keterkaitan</h4><p>Membandingkan keunggulan kode GRS terhadap kode siklik umum pada Subbab 18E. Sumber: Huffman &amp; Pless (2003), Bab 2.4 &amp; Bab 5.3 (MDS Codes &amp; GRS Distance).</p>
<h4>Kesalahan umum</h4><p>Mengharapkan kode biner (q = 2) dengan panjang n = 7 dan dimensi k = 4 dapat mencapai jarak Singleton 4 (padahal batas packing hanya mengizinkan d = 3).</p>
</details>
<details>
<summary><h3>E. GRS dibanding cyclic code</h3></summary>
<p><strong>Catatan:</strong> Membandingkan secara menyeluruh kode GRS dengan kode siklik: syarat alfabet, sifat siklik, jaminan jarak MDS, dan struktur dualitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan persamaan dan perbedaan GRS vs kode siklik serta mengenali kapan kode RS bertepatan dengan kode siklik.</p>
<h4>Poin bahasan</h4><ul><li>persamaan: kode RS dengan titik evaluasi F_q^* = {1, β, ..., β^{q-2}} dan v_i = 1 adalah kode siklik (sekaligus BCH primitif)</li><li>perbedaan 1: GRS umum tidak harus siklik (titik evaluasi bebas dan v_i sembarang)</li><li>perbedaan 2: kode siklik biner dapat berpanjang besar (misal n = 127 di F_2), sedangkan GRS dibatasi n ≤ q</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode GRS_k(a, v) vs kode siklik ⟨g(x)⟩.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah titik evaluasi berupa orbit {1, β, ..., β^{n-1}} dengan v_i = 1.
2. Bila ya, kode bersifat siklik sekaligus MDS.
3. Bila titik evaluasi menyertakan 0 atau v_i tak seragam, kode umumnya bukan siklik.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Di F_7, jika dipilih a = (1, 3, 2, 6, 4, 5) = (1, 3^1, 3^2, 3^3, 3^4, 3^5) (akar primitif β = 3) dan v = (1,1,1,1,1,1), kode RS [6, 2, 5]_7 sekaligus merupakan kode siklik dengan g(x) = (x - 3)(x - 3^2)(x - 3^3)(x - 3^4). Sebaliknya, jika a = (0, 1, 2, 3) atau v = (1, 2, 3, 1), kode tetap MDS tetapi bukan siklik.<br><strong>Latihan Mandiri:</strong> Berikan satu keunggulan utama kode siklik biner (misal Hamming [15, 11, 3]_2) dibandingkan kode GRS atas F_{16}! <em>Kunci:</em> Kode siklik biner bekerja langsung pada alfabet bit (q = 2) dengan panjang blok besar, sedangkan GRS memerlukan simbol lapangan besar (q ≥ n).</p>
<h4>Batas Cakupan</h4><p>Menutup perbandingan keluarga kode aljabar sebelum rangkuman audit batas buku di Bab 19.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 18 dan mengantar evaluasi menyeluruh seluruh hipotesis buku pada Bab 19. Sumber: Ling &amp; Xing (2004), Bab 9.1–9.2 &amp; Huffman &amp; Pless (2003), Bab 5.3.</p>
<h4>Kesalahan umum</h4><p>Menyatakan bahwa seluruh kode Reed–Solomon dan GRS otomatis bersifat siklik tanpa memeriksa himpunan titik evaluasi dan pengali v_i.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Batas ruang lingkup kode aljabar</h2></summary>
<p><strong>Catatan:</strong> Bab 19 menutup Buku 34 dengan mengaudit daftar hipotesis setiap teorema, memisahkan bukti umum dari contoh kecil (toy examples), menelaah batas sumber, menguji klaim terhadap metrik, dan merumuskan rencana verifikasi lanjutan.</p>
<details>
<summary><h3>A. Daftar hipotesis yang diperlukan</h3></summary>
<p><strong>Catatan:</strong> Menyusun inventaris hipotesis eksplisit yang menopang teorema utama buku ini (linearitas, rank penuh, lapangan F_q, gcd(n, q) = 1, dan v_i ≠ 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencocokkan setiap teorema utama dengan prasyarat mutlaknya agar tidak salah mengutip hasil di luar domain.</p>
<h4>Poin bahasan</h4><ul><li>hipotesis kode linear: penutupan penjumlahan dan skalar atas F_q (Bab 5)</li><li>hipotesis parameter/matriks: rank(G) = k, rank(H) = n - k, GH^T = 0 (Bab 6–8)</li><li>hipotesis kode siklik &amp; GRS: gcd(n, q) = 1 (simple-root), a_i berbeda, v_i ≠ 0 (Bab 14–18)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel pemetaan Teorema ↔ Hipotesis Wajib ↔ Konsekuensi Jika Dilanggar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Sebelum memakai suatu teorema kode aljabar, tuliskan semua hipotesisnya.
2. Periksa setiap hipotesis pada kode spesifik yang sedang diuji.
3. Bila satu hipotesis gagal, jangan gunakan kesimpulan teorema tanpa bukti baru.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Menguji rumus d_min = min_{c≠0} wt_H(c) pada kode nonlinear {100, 011, 111} atas F_2^3: bobot tak nol terkecil adalah 1 (dari 100), tetapi jarak antar-pasangan sebenarnya adalah d(100,011)=3, d(100,111)=2, d(011,111)=1 → kebetulan sama, namun pada {001, 110, 111} (bobot min 1) jarak min adalah 1; sementara pada {111, 110} (bobot min 2) jarak min adalah 1! Ini terjadi karena hipotesis linearitas gagal.<br><strong>Latihan Mandiri:</strong> Hipotesis apa yang dilanggar jika seseorang menyatakan x^6 - 1 atas F_2 hanya memiliki akar-akar sederhana untuk menyusun defining set BCH? <em>Kunci:</em> Hipotesis simple-root gcd(n, q) = 1 dilanggar karena gcd(6, 2) = 2 ≠ 1.</p>
<h4>Batas Cakupan</h4><p>Merangkum seluruh hipotesis yang dibahas pada Bab 1 hingga Bab 18.</p>
<h4>Keterkaitan</h4><p>Menjadi daftar kendali mutu sebelum memisahkan teorema umum dan contoh kecil di Subbab 19B. Sumber: Huffman &amp; Pless (2003), Bab 1, Bab 4, dan Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menghafal rumus akhir suatu teorema (misal d = n - k + 1 atau k = n - deg(g)) tanpa mengingat syarat berlakunya.</p>
</details>
<details>
<summary><h3>B. Pemisahan theorem dan contoh toy</h3></summary>
<p><strong>Catatan:</strong> Membedakan bukti teoretis umum yang berlaku untuk semua (n, k, d, q) dari verifikasi numerik contoh kecil (toy examples) seperti [3, 1, 3]_2 atau [7, 4, 3]_2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali keterbatasan generalisasi dari contoh kecil dan mengetahui kapan bukti aljabar penuh diperlukan.</p>
<h4>Poin bahasan</h4><ul><li>peran contoh toy: membangun intuisi, menguji rumus, dan menjadi saksi tandingan (counterexample)</li><li>keterbatasan contoh toy: kebenaran pada n = 7 tidak membuktikan kebenaran pada seluruh n</li><li>contoh kasus kebetulan di kode kecil: di F_2 semua polinomial otomatis monik, dan di kode [7, 4, 3]_2 tabel lookup hanya 8 baris</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti umum (∀ n, k, q) vs verifikasi kasus khusus (n = 7, q = 2).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah suatu pernyataan dibuktikan untuk parameter simbolik umum atau hanya satu angka contoh.
2. Bila hanya diuji pada F_2, periksa perilaku khusus pada q ≥ 3 (seperti tanda minus pada -A^T).
3. Hindari klaim universal yang hanya disokong satu tabel contoh.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Pada lapangan F_2, setiap kode linear memenuhi H = [A^T | I_{n-k}] (tanpa tanda minus) dan sifat penutupan skalar otomatis dari 0 ∈ C. Kedua penyederhanaan ini gagal ketika digeneralisasi ke F_3: di F_3, H harus ditulis [-A^T | I_{n-k}] dan penutupan skalar wajib diuji untuk skalar 2.<br><strong>Latihan Mandiri:</strong> Berikan satu contoh sifat yang kebetulan benar pada kode Hamming [7, 4, 3]_2 tetapi salah untuk kode linear umum lainnya! <em>Kunci:</em> Pada [7, 4, 3]_2, batas packing M·V = q^n terpenuhi tepat (perfect code) dan setiap coset leader unik; keduanya gagal pada mayoritas kode linear umum (seperti [6, 3, 3]_2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada metodologi pembuktian dalam teori kode aljabar.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 19A dan menyiapkan audit keterlacakan sumber pada Subbab 19C. Sumber: Ling &amp; Xing (2004), Bab 4 &amp; Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menganggap dua atau tiga contoh numerik yang cocok sudah cukup menggantikan pembuktian teorema.</p>
</details>
<details>
<summary><h3>C. Pembacaan source scope</h3></summary>
<p><strong>Catatan:</strong> Menelaah cakupan masing-masing pustaka utama (Huffman &amp; Pless, Ling &amp; Xing, van Lint, MacWilliams &amp; Sloane) serta batas topik yang sengaja dikecualikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menelusuri klaim atau teorema di Buku 34 ke bab rujukan spesifik yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>pemetaan topik ke rujukan primer: kode linear &amp; syndrome (Huffman &amp; Pless Bab 1), kode siklik (Bab 4), GRS (Bab 5)</li><li>batas topik di luar Buku 34: teori informasi kanal Shannon, kode turbo/LDPC iteratif, kode kuantum, dan kriptografi pasca-kuantum (McEliece)</li><li>kehati-hatian perbedaan konvensi notasi antar-buku teks (misal vektor baris vs kolom)</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks rujukan topik ↔ bab buku teks ↔ konvensi notasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi konvensi notasi buku sumber (misalnya c = mG baris vs c = Gm kolom).
2. Verifikasi apakah teorema di sumber berlaku untuk lapangan umum F_q atau khusus biner.
3. Catat kesesuaian nomor bab pada daftar pustaka.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Dalam Huffman &amp; Pless (2003), kata kode ditulis sebagai vektor baris c = mG dan syndrome sebagai Hc^T. Jika pembaca berpindah ke literatur teknik elektro yang memakai vektor kolom c = Gm, maka syarat ortogonalitas berubah dari GH^T = 0 menjadi HG = 0. Penyamaan konvensi mencegah kesalahan ukuran perkalian matriks.<br><strong>Latihan Mandiri:</strong> Jika sebuah buku rujukan mendefinisikan encoding dengan vektor kolom c = Gm (m ∈ F_q^k, c ∈ F_q^n), berapakah ukuran matriks generator G tersebut? <em>Kunci:</em> n × k (bukan k × n).</p>
<h4>Batas Cakupan</h4><p>Menjaga keterlacakan pustaka dan konsistensi konvensi di seluruh Buku 34.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 19B menuju audit klaim metrik pada Subbab 19D. Sumber: MacWilliams &amp; Sloane (1977), Bab 1–2; Huffman &amp; Pless (2003), Bab 1.</p>
<h4>Kesalahan umum</h4><p>Mencampur persamaan vektor baris dan vektor kolom dari dua buku teks berbeda dalam satu penurunan.</p>
</details>
<details>
<summary><h3>D. Audit klaim terhadap metric</h3></summary>
<p><strong>Catatan:</strong> Memeriksa seluruh klaim kemampuan kode (laju R, jarak d, radius koreksi t, dan ukuran tabel syndrome) secara numerik agar saling konsisten dan bebas kontradiksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan audit cepat konsistensi parameter [n, k, d]_q terhadap batas Singleton, packing Hamming, dan nilai t_max.</p>
<h4>Poin bahasan</h4><ul><li>audit 4 langkah: (1) M = q^k, (2) d ≤ n - k + 1 (Singleton), (3) M·V_q(n, t_max) ≤ q^n (Hamming), (4) t_max = ⌊(d-1)/2⌋</li><li>pemeriksaan konsistensi nilai laju kode R = k/n dan redundansi r = n - k</li><li>penolakan klaim marketing/naskah bila melanggar salah satu batas keras aljabar</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daftar parameter uji [n, k, d]_q, metrik R, t_max, s_max, dan status lolos/gagal batas.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung R = k/n, t_max = ⌊(d-1)/2⌋, dan s_max = d - 1.
2. Uji d ≤ n - k + 1.
3. Uji q^k · V_q(n, t_max) ≤ q^n.
4. Laporkan parameter sah atau kontradiktif.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Audit klaim kode biner [10, 6, 4]_2: (1) M = 2^6 = 64, R = 0,60; (2) Singleton: 4 ≤ 10 - 6 + 1 = 5 (lolos); (3) t_max = ⌊(4-1)/2⌋ = 1, V_2(10, 1) = 11, uji Hamming: 64 × 11 = 704 ≤ 1.024 (lolos); (4) s_max = 3. Hasil audit: parameter konsisten dengan batas dasar.<br><strong>Latihan Mandiri:</strong> Audit klaim sebuah artikel yang menyebut berhasil membuat kode linear biner [7, 5, 3]_2! <em>Kunci:</em> Cek Singleton: d = 3 ≤ 7 - 5 + 1 = 3 (lolos). Cek Hamming: t_max = 1, V_2(7, 1) = 8, M = 2^5 = 32, M · V = 32 × 8 = 256 > 2^7 = 128 (GAGAL!). Klaim tersebut mustahil secara matematis.</p>
<h4>Batas Cakupan</h4><p>Batas Singleton dan Hamming menyaring kontradiksi kasar; uji lebih ketat (Plotkin/Griesmer/LP) dibahas di rujukan lanjutan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 19C dan mengantar peta belajar lanjutan di Subbab 19E. Sumber: van Lint (1999), Bab 5 (Bounds on Codes) &amp; Huffman &amp; Pless (2003), Bab 2.</p>
<h4>Kesalahan umum</h4><p>Hanya memeriksa batas Singleton lalu meloloskan klaim parameter yang sebenarnya melanggar batas packing Hamming.</p>
</details>
<details>
<summary><h3>E. Rencana verifikasi lanjutan</h3></summary>
<p><strong>Catatan:</strong> Menyusun peta jalan kelanjutan studi dan verifikasi perangkat lunak komputasi (SageMath/Python) setelah menuntaskan seluruh fondasi Buku 34.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan langkah verifikasi komputasional dan menentukan topik lanjutan yang sesuai (BCH, decoding RS, LDPC, atau kode aljabar-geometrik).</p>
<h4>Poin bahasan</h4><ul><li>verifikasi komputasional mandiri di atas F_q (uji rank(G), GH^T = 0, enumerasi d_min untuk n kecil, cek akar g(x))</li><li>topik lanjutan tingkat sarjana/pascasarjana: algoritma decoding Berlekamp-Massey, kode BCH &amp; Golay, kode Reed-Muller</li><li>penghubung ke buku tetangga di rumpun 07. Terapan &amp; Komputasi</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daftar cek verifikasi skrip atas F_q, peta jalan studi lanjutan.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Implementasikan uji otomatis matriks G, H, dan jarak minimum untuk contoh kecil Buku 34.
2. Verifikasi hasil eksak pada kode [7, 4, 3]_2, [8, 4, 4]_2, dan GRS atas F_7.
3. Lanjutkan ke modul lanjutan (decoding aljabar RS/BCH atau kode modern LDPC).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh Terhitung:</strong> Rencana uji komputasi untuk memverifikasi kode Hamming [7, 4, 3]_2: (1) pastikan rank(G) = 4 dan rank(H) = 3; (2) pastikan GH^T mod 2 = 0_{4×3}; (3) enumerasi 15 kata kode tak nol dan pastikan bobot minimum = 3; (4) pastikan seluruh 7 pola error berbobot 1 memiliki syndrome unik dan ter-koreksi kembali ke kata kode awal; (5) verifikasi |C|·V_2(7, 1) = 16 × 8 = 128 = 2^7.<br><strong>Latihan Mandiri:</strong> Sebutkan tiga pemeriksaan otomatis utama yang wajib dijalankan perangkat lunak saat memverifikasi bahwa kode siklik yang dihasilkan oleh g(x) benar-benar sah dan berjarak minimum d! <em>Kunci:</em> (1) Pastikan (x^n - 1) mod g(x) = 0; (2) pastikan matriks G dari g(x) memiliki rank k = n - deg(g); (3) periksa bobot minimum seluruh q^k - 1 kata kode tak nol (atau buktikan melalui batas akar/BCH).</p>
<h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 19 bab Buku 34 dan menandai transisi ke topik lanjutan di rumpun 07. Terapan &amp; Komputasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 19 dan seluruh Blueprint Buku 34 (Teori Kode Aljabar). Sumber: Huffman &amp; Pless (2003), Bab 1, Bab 4, &amp; Bab 5; Ling &amp; Xing (2004), Bab 7 &amp; Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan pustaka komputasi tanpa memverifikasi konvensi indeks koefisien polinomial dan urutan lapangan ekstensi.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Buku teks akademik dan referensi klasik berikut digunakan untuk memverifikasi definisi, teorema, notasi matriks, identitas polinomial, serta contoh terhitung pada Bab 1 hingga Bab 19.</p>
<ul>
  <li>Huffman, W. C., &amp; Pless, V. (2003). <em>Fundamentals of Error-Correcting Codes</em>. Cambridge: Cambridge University Press. ISBN 978-0-521-78280-7. <a href="https://www.cambridge.org/core/books/fundamentals-of-errorcorrecting-codes/BF3AFDFB539C3C023BBD9DCBA4CDA761">https://www.cambridge.org/core/books/fundamentals-of-errorcorrecting-codes/BF3AFDFB539C3C023BBD9DCBA4CDA761</a></li>
  <li>Ling, S., &amp; Xing, C. (2004). <em>Coding Theory: A First Course</em>. Cambridge: Cambridge University Press. ISBN 978-0-521-52923-5. <a href="https://books.google.com/books/about/Coding_Theory.html?id=N1jiL8V3ISwC">https://books.google.com/books/about/Coding_Theory.html?id=N1jiL8V3ISwC</a></li>
  <li>van Lint, J. H. (1999). <em>Introduction to Coding Theory</em> (3rd rev. and expanded ed., Graduate Texts in Mathematics Vol. 86). Berlin: Springer. ISBN 978-3-540-64133-9. <a href="https://research.tue.nl/p/nl/publications/introduction-to-coding-theory">https://research.tue.nl/p/nl/publications/introduction-to-coding-theory</a></li>
  <li>MacWilliams, F. J., &amp; Sloane, N. J. A. (1977). <em>The Theory of Error-Correcting Codes</em> (North-Holland Mathematical Library Vol. 16). Amsterdam: North-Holland / Elsevier. ISBN 978-0-444-85193-2. <a href="https://shop.elsevier.com/books/the-theory-of-error-correcting-codes/macwilliams/978-0-444-85193-2">https://shop.elsevier.com/books/the-theory-of-error-correcting-codes/macwilliams/978-0-444-85193-2</a></li>
</ul>
</details>
