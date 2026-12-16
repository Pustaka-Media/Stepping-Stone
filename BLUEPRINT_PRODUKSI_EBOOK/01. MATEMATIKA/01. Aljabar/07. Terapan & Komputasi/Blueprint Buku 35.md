<h1>Kriptografi Kunci Publik: RSA dan Keamanan Berbasis Faktorisasi</h1>


<h2>Identitas dan rancangan buku</h2>
<ul>
<li><strong>Bidang:</strong> 01 — Matematika.</li>
<li><strong>Cabang:</strong> Aljabar.</li>
<li><strong>Rumpun:</strong> 07. Terapan &amp; Komputasi.</li>
<li><strong>Objek utama:</strong> sistem kriptografi kunci publik RSA dan hubungan antara inversi fungsi RSA, pemfaktoran bilangan bulat, serta keamanan skema dan implementasinya.</li>
<li><strong>Sasaran pembaca:</strong> mahasiswa tingkat awal–menengah matematika, ilmu komputer, keamanan informasi, dan pembaca mandiri yang telah menguasai aritmetika modular.</li>
<li><strong>Prasyarat:</strong> bilangan prima dan komposit, FPB, kongruensi, invers modulo, fungsi, pembuktian dasar, algoritma, dan notasi kompleksitas. Pengetahuan dasar pemrograman membantu, tetapi tidak wajib.</li>
<li><strong>Tujuan umum:</strong> menjelaskan konstruksi dan pembuktian kebenaran RSA, menilai asumsi keamanan berbasis faktorisasi, membedakan primitif mentah dari skema terstandar, serta mengidentifikasi batas keamanan matematis, implementasi, dan transisi pascakuantum.</li>
<li><strong>Hasil belajar:</strong> pembaca dapat menghitung dan memeriksa pasangan kunci edukatif; menjelaskan CRT dan invers modular; menguraikan keluarga algoritma faktorisasi; membedakan OAEP dan PSS; menilai serangan klasik dan saluran samping pada tingkat konseptual; serta membaca pedoman NIST tanpa menyamakan status standar dengan jaminan keamanan mutlak.</li>
<li><strong>Batas cakupan:</strong> fokus pada RSA dua-prima dan skema yang relevan dalam PKCS #1. RSA multi-prima hanya diperkenalkan sebagai varian. Pembahasan implementasi produksi, TLS, PKI, dan PQC bersifat pengantar; buku ini bukan panduan implementasi kriptografi siap produksi.</li>
<li><strong>Prinsip keselamatan:</strong> semua angka kecil adalah contoh pedagogis dan tidak boleh dipakai untuk melindungi data. Jangan menulis implementasi RSA produksi sendiri berdasarkan contoh buku; gunakan pustaka kriptografi yang diaudit dan konfigurasi standar yang berlaku.</li>
<li><strong>Status rujukan:</strong> kebijakan dan standar ditinjau hingga 14 Desember 2026. Angka RSA-2048 pada contoh OAEP/PSS dipakai untuk menghitung panjang encoding, bukan sebagai rekomendasi masa perlindungan jangka panjang. Setiap perubahan standar setelah tanggal tersebut harus diverifikasi kembali sebelum penerbitan.</li>
</ul>
<p><strong>Catatan editorial:</strong> istilah “aman” selalu harus dikaitkan dengan model ancaman, skema, parameter, implementasi, dan masa perlindungan. Kesulitan faktorisasi tidak dengan sendirinya membuktikan keamanan setiap penggunaan RSA.</p>





<h2>Daftar Bab Buku 35</h2>



<details>
<summary><h2>Bab 1: Model kunci publik RSA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan komponen kunci publik (n, e) dan kunci privat (n, d) pada RSA buku teks beserta domain residunya. Seluruh pembahasan dibatasi pada model aljabar dasar, belum mencakup bantalan acak produksi.</p>
<details>
<summary><h3>A. Modulus semiprima n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan struktur dasar modulus RSA sebagai hasil kali dua bilangan prima ganjil berbeda, p dan q, beserta peran aljabarnya dalam ruang aritmetika modular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membentuk modulus semiprima n = p × q dari dua bilangan prima berbeda dan memeriksa keabsahan faktornya untuk konstruksi kunci RSA.</p>
<h4>Poin bahasan</h4>
  <p>• Pengertian bilangan semiprima n = p × q; • syarat ketidaksamaan p ≠ q untuk mencegah pemfaktoran Fermat; • ukuran bit modulus sebagai batas ruang residu.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Modulus RSA n didefinisikan sebagai bilangan bulat komposit n = p × q dengan p dan q adalah bilangan prima berbeda (p ≠ q). Himpunan residu modulo n ditulis ℤ<sub>n</sub> = {0, 1, …, n − 1}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih dua bilangan prima ganjil p dan q yang memenuhi p ≠ q. 2) Hitung n = p × q. 3) Verifikasi bahwa n memiliki tepat dua faktor prima sejati dan tidak berbentuk kuadrat sempurna p<sup>2</sup>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dengan p = 11 dan q = 17, diperoleh n = 11 × 17 = 187, sehingga ruang residu mencakup 187 bilangan bulat dari 0 sampai 186. Latihan: hitung modulus n untuk p = 13 dan q = 19, lalu tentukan residu terbesarnya. Kunci: n = 247, residu terbesar 246.</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada struktur aljabar modulus dua prima (RSA standar); RSA multiprima dan teknik uji keprimaan probabilistik (Miller–Rabin) diserahkan ke buku teori bilangan komputasional.</p>
<h4>Keterkaitan</h4>
  <p>Prasyarat dasar teori bilangan; menjadi fondasi bagi Subbab 1.B (Eksponen publik e) dan Bab 3 (Fungsi totien φ(pq)). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
<h4>Kesalahan umum</h4>
  <p>Menganggap p = q masih sah dipakai sebagai modulus RSA; padahal jika n = p<sup>2</sup>, maka φ(n) = p(p − 1) dan akar kuadrat √n langsung membongkar p.</p>
</details>
<details>
<summary><h3>B. Eksponen publik e</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa syarat pemilihan eksponen publik e agar pemetaan enkripsi mentah bersifat bijektif pada unit modulo n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memilih eksponen publik e yang memenuhi syarat 1 &lt; e &lt; φ(n) serta relatif prima terhadap φ(n).</p>
<h4>Poin bahasan</h4>
  <p>• Rentang nilai eksponen publik e; • fungsi e sebagai pangkat pemetaan publik c ≡ m<sup>e</sup> (mod n); • alasan praktis pemilihan e kecil seperti 3, 5, atau 65537.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Eksponen publik e adalah bilangan bulat positif yang memenuhi 1 &lt; e &lt; φ(n) dan gcd(e, φ(n)) = 1, di mana φ(n) = (p − 1)(q − 1) adalah fungsi totien Euler dari modulus n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung φ(n) = (p − 1)(q − 1). 2) Pilih kandidat ganjil e pada selang 1 &lt; e &lt; φ(n). 3) Periksa gcd(e, φ(n)) = 1 menggunakan algoritma Euklides; jika tidak bernilai 1, ganti kandidat e.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 11 dan q = 13, diperoleh n = 143 dan φ(143) = 10 × 12 = 120. Kandidat e = 5 ditolak karena gcd(5, 120) = 5 ≠ 1, sedangkan e = 7 sah karena gcd(7, 120) = 1. Latihan: uji apakah e = 3 dan e = 5 sah untuk φ(221) = 192. Kunci: e = 3 tidak sah (gcd = 3), e = 5 sah (gcd = 1).</p>
<h4>Batas Cakupan</h4>
  <p>Pemilihan e untuk efisiensi perangkat keras dan serangan eksponen publik kecil (seperti serangan Håstad pada pesan identik tanpa bantalan) dibahas terpisah pada bab analisis serangan.</p>
<h4>Keterkaitan</h4>
  <p>Menggunakan modulus n dari Subbab 1.A; mengantar langsung ke Subbab 1.C (Eksponen privat d) dan Bab 5. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>C. Eksponen privat d</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan eksponen privat d sebagai invers perkalian dari e modulo φ(n) yang membalikkan perpangkatan publik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menentukan eksponen privat d yang unik dalam rentang 1 &lt; d &lt; φ(n) dari pasangan (e, φ(n)).</p>
<h4>Poin bahasan</h4>
  <p>• Definisi eksponen privat d; • syarat kekongruenan e × d ≡ 1 (mod φ(n)); • kerahasiaan mutlak d bersama faktor p dan q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Eksponen privat d adalah bilangan bulat unik pada selang 1 &lt; d &lt; φ(n) yang memenuhi relasi kongruensi e · d ≡ 1 (mod φ(n)), ditulis pula d ≡ e<sup>−1</sup> (mod φ(n)).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan gcd(e, φ(n)) = 1. 2) Jalankan algoritma Euklides Diperluas pada (e, φ(n)) untuk memperoleh koefisien Bézout (x, y) dengan e·x + φ(n)·y = 1. 3) Tetapkan d = x mod φ(n) agar bernilai positif.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 143 dengan φ(143) = 120 dan e = 7, diperoleh d = 103 karena 7 × 103 = 721 = 6 × 120 + 1 ≡ 1 (mod 120). Latihan: tentukan d untuk φ(247) = 216 dan e = 5. Kunci: d = 173 (karena 5 × 173 = 865 = 4 × 216 + 1).</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menetapkan definisi dan perhitungan d dari φ(n); optimasi dekripsi cepat memakai d<sub>p</sub> = d mod (p − 1) dan d<sub>q</sub> = d mod (q − 1) dibahas pada topik Teorema Sisa Tiongkok.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.B; menjadi prasyarat bagi Subbab 1.D dan Bab 5 (Pemilihan eksponen dan relasi kunci). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>D. Residu pesan modulo n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan bagaimana pesan harus dipetakan menjadi bilangan bulat nonnegatif di dalam himpunan residu ℤ<sub>n</sub> sebelum operasi perpangkatan dilakukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi batas domain residu pesan 0 ≤ m &lt; n dan menjelaskan akibat jika nilai pesan melampaui modulus n.</p>
<h4>Poin bahasan</h4>
  <p>• Domain residu ℤ<sub>n</sub> = {0, 1, …, n − 1}; • ambiguitas akibat reduksi modulo n bila m ≥ n; • pemisahan representasi pesan dari operasi matematis RSA.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam RSA buku teks, sebuah pesan direpresentasikan sebagai bilangan bulat m ∈ ℤ<sub>n</sub> yang memenuhi 0 ≤ m &lt; n. Nilai m ≥ n tidak dapat dipulihkan secara unik karena operasi dekripsi selalu menghasilkan residu di dalam [0, n − 1].</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa masukan m berupa bilangan bulat taknegatif. 2) Bandingkan m terhadap modulus n; tolak atau pecah menjadi blok lebih kecil bila m ≥ n. 3) Simpan m dalam rentang kanonik 0 ≤ m &lt; n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk modulus n = 221 (13 × 17), residu pesan m = 42 sah karena 0 ≤ 42 &lt; 221. Jika m = 263 dikirim tanpa pemecahan blok, maka 263 ≡ 42 (mod 221) sehingga dekripsi hanya mengembalikan 42, bukan 263. Latihan: tentukan nilai kembalian dekripsi untuk n = 299 dan pesan berlebih m = 315. Kunci: 16.</p>
<h4>Batas Cakupan</h4>
  <p>Pengodean bita berstruktur (seperti konversi oktet OS2IP dan skema bantalan OAEP) tidak dibahas di sini dan diserahkan ke Bab 13 serta Bab 14.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi komponen kunci dari Subbab 1.A–1.C; menjadi dasar Subbab 1.E (Fungsi RSA buku teks) dan Bab 2. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §4; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>E. Fungsi RSA buku teks</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pasangan fungsi publik dan privat RSA mentah beserta batasan mendasar mengapa bentuk buku teks tidak aman untuk produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi enkripsi mentah E(m) dan dekripsi mentah D(c) serta membedakan fungsi aljabar dari skema enkripsi aman.</p>
<h4>Poin bahasan</h4>
  <p>• Pasangan kunci publik (n, e) dan privat (n, d); • pemetaan E(m) = m<sup>e</sup> mod n dan D(c) = c<sup>d</sup> mod n; • status RSA mentah sebagai permutasi jebakan (trapdoor), bukan skema produksi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSA buku teks mendefinisikan fungsi publik E<sub>n,e</sub>(m) = m<sup>e</sup> mod n dan fungsi privat D<sub>n,d</sub>(c) = c<sup>d</sup> mod n untuk setiap m, c ∈ ℤ<sub>n</sub>. Kedua fungsi saling invers: D<sub>n,d</sub>(E<sub>n,e</sub>(m)) = m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bangkitkan (n, e, d) sesuai Subbab 1.A–1.C. 2) Untuk mengenkripsi m ∈ ℤ<sub>n</sub>, hitung c = m<sup>e</sup> mod n. 3) Untuk mendekripsi c ∈ ℤ<sub>n</sub>, hitung m' = c<sup>d</sup> mod n dan periksa m' = m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dengan (n, e, d) = (187, 7, 23) dan m = 42, diperoleh c = 42<sup>7</sup> mod 187 = 15, lalu dekripsi menghasilkan 15<sup>23</sup> mod 187 = 42. Latihan: hitung c dan verifikasi m' untuk (n, e, d) = (143, 7, 103) dengan m = 9. Kunci: c = 48, m' = 9.</p>
<h4>Batas Cakupan</h4>
  <p>Bukti kebenaran matematis untuk unit maupun bukan unit ditunda ke Bab 6 dan Bab 7; kelemahan determinisme serta multiplikativitas dibahas pada Bab 11 dan Bab 12.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan menyatukan Subbab 1.A–1.D; menjadi titik tolak Bab 2 dan Bab 9. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
<h4>Kesalahan umum</h4>
  <p>Menganggap pemetaan m<sup>e</sup> mod n sudah memenuhi keamanan semantik (IND-CPA); sifat deterministiknya justru membocorkan kesamaan dua pesan.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Residu dan unit modulo n</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur gelanggang residu ℤ_n dan grup unit ℤ_n^× agar pembaca memahami perbedaan elemen yang dapat dibalik dan pembagi nol sebelum memasuki teori totien serta bukti kebenaran RSA.</p>
<details>
<summary><h3>A. Kelas residu</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendefinisikan partisi bilangan bulat menjadi kelas-kelas kongruensi modulo n sebagai ruang kerja aritmetika RSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan himpunan kelas residu ℤ<sub>n</sub> beserta operasi penjumlahan dan perkaliannya modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Relasi kongruensi a ≡ b (mod n); • perwakilan kanonik {0, 1, …, n − 1}; • sifat ketertutupan gelanggang komutatif ℤ<sub>n</sub>.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kelas residu dari bilangan bulat a modulo n adalah himpunan [a]<sub>n</sub> = {a + kn : k ∈ ℤ}. Gelanggang residu ℤ<sub>n</sub> berisi tepat n kelas yang diwakili oleh sisa pembagian {0, 1, …, n − 1}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk sebarang bilangan bulat x, bagi x dengan n sehingga x = qn + r dengan 0 ≤ r &lt; n. 2) Tetapkan r sebagai wakil kanonik kelas [x]<sub>n</sub>. 3) Lakukan penjumlahan atau perkalian pada wakil, lalu reduksi ulang modulo n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Modulo n = 221, bilangan 450 dan 8 terletak pada kelas residu yang sama karena 450 − 8 = 442 = 2 × 221, sehingga [450]<sub>221</sub> = [8]<sub>221</sub>. Latihan: tentukan wakil kanonik untuk hasil kali 19 × 25 modulo 221. Kunci: 19 × 25 = 475 ≡ 33 (mod 221).</p>
<h4>Batas Cakupan</h4>
  <p>Struktur grup siklik abstrak dan gelanggang polinomial di luar ℤ<sub>n</sub> tidak dibahas dalam buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Memperdalam domain pesan dari Subbab 1.D; menjadi dasar bagi Subbab 2.B (Uji PBB dan unit). Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4.1–§2.4.2.</p>
</details>
<details>
<summary><h3>B. Uji PBB dan unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan elemen ℤ<sub>n</sub> yang dapat dibalik secara perkalian (unit) menggunakan pembagi bersama terbesar (PBB / gcd).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu residu a ∈ ℤ<sub>n</sub> merupakan unit di ℤ<sub>n</sub><sup>×</sup> menggunakan algoritma Euklides.</p>
<h4>Poin bahasan</h4>
  <p>• Definisi grup unit ℤ<sub>n</sub><sup>×</sup>; • syarat perlu dan cukup gcd(a, n) = 1; • penelusuran sisa pembagian algoritma Euklides.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Elemen a ∈ ℤ<sub>n</sub> disebut unit apabila terdapat b ∈ ℤ<sub>n</sub> sehingga a · b ≡ 1 (mod n). Himpunan seluruh unit membentuk grup perkalian ℤ<sub>n</sub><sup>×</sup> = {a ∈ ℤ<sub>n</sub> : gcd(a, n) = 1}.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pasangkan (r<sub>0</sub>, r<sub>1</sub>) = (n, a). 2) Ulangi r<sub>i+1</sub> = r<sub>i−1</sub> mod r<sub>i</sub> hingga sisa bernilai 0. 3) Sisa taknol terakhir adalah gcd(a, n); jika bernilai 1, maka a ∈ ℤ<sub>n</sub><sup>×</sup>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 247 (13 × 19) dan a = 30, algoritma Euklides memberi: 247 = 8×30 + 7, 30 = 4×7 + 2, 7 = 3×2 + 1, sehingga gcd(30, 247) = 1 (unit). Sebaliknya untuk a = 39, gcd(39, 247) = 13 ≠ 1 (bukan unit). Latihan: uji apakah a = 35 merupakan unit modulo 247. Kunci: gcd(35, 247) = 1, jadi merupakan unit.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas waktu O((log n)<sup>2</sup>) atau varian Euklides biner dibahas di buku algoritma bilangan.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 2.A; menjadi gerbang langsung ke Subbab 2.C (Invers perkalian modulo n). Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4.1–§2.4.2.</p>
</details>
<details>
<summary><h3>C. Invers perkalian modulo n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan cara konstruktif menemukan invers perkalian bagi setiap unit di ℤ<sub>n</sub><sup>×</sup> melalui algoritma Euklides Diperluas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung invers perkalian a<sup>−1</sup> mod n secara eksak ketika gcd(a, n) = 1.</p>
<h4>Poin bahasan</h4>
  <p>• Identitas Bézout a·x + n·y = gcd(a, n); • penurunan invers dari koefisien Bézout; • keunikan invers dalam ℤ<sub>n</sub><sup>×</sup>.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, n) = 1, terdapat pasangan bilangan bulat (x, y) sehingga a·x + n·y = 1. Reduksi modulo n menghasilkan a·x ≡ 1 (mod n), sehingga invers perkaliannya adalah a<sup>−1</sup> = x mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan algoritma Euklides sambil mencatat hasil bagi q<sub>i</sub> = ⌊r<sub>i−1</sub> / r<sub>i</sub>⌋. 2) Perbarui koefisien s<sub>i+1</sub> = s<sub>i−1</sub> − q<sub>i</sub>·s<sub>i</sub> dengan s<sub>0</sub> = 1, s<sub>1</sub> = 0 (atau jalur balik). 3) Saat r<sub>k</sub> = 1, ambil s<sub>k</sub> mod n sebagai invers.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 30 dan n = 247: 1 = 7 − 3×2 = 7 − 3×(30 − 4×7) = 13×7 − 3×30 = 13×(247 − 8×30) − 3×30 = 13×247 − 107×30. Maka inversnya adalah −107 mod 247 = 140. Verifikasi: 30 × 140 = 4200 = 17 × 247 + 1. Latihan: hitung invers 17 modulo 299. Kunci: 88.</p>
<h4>Batas Cakupan</h4>
  <p>Penggunaan teorema Euler a<sup>φ(n)−1</sup> mod n untuk menghitung invers tidak dipakai di sini karena membutuhkan faktorisasi n.</p>
<h4>Keterkaitan</h4>
  <p>Menindaklanjuti uji unit Subbab 2.B; teknik ini dipakai ulang pada Subbab 5.B untuk menghitung eksponen privat d. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4.1–§2.4.2.</p>
</details>
<details>
<summary><h3>D. Residu bukan unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengkaji elemen ℤ<sub>n</sub> yang memiliki faktor bersama dengan modulus semiprima n = p × q dan tidak memiliki invers perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi seluruh residu bukan unit di ℤ<sub>pq</sub> sebagai kelipatan p atau kelipatan q serta menghitung jumlahnya.</p>
<h4>Poin bahasan</h4>
  <p>• Pembagi nol (zero divisor) di ℤ<sub>n</sub>; • karakterisasi gcd(m, pq) ∈ {p, q, pq}; • cacah elemen bukan unit berjumlah p + q − 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Residu m ∈ ℤ<sub>n</sub> disebut bukan unit jika gcd(m, n) &gt; 1. Untuk n = p × q dengan p, q prima berbeda, residu bukan unit tepat berupa 0, kelipatan taknol dari p (sebanyak q − 1), dan kelipatan taknol dari q (sebanyak p − 1).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan kelipatan p: {0, p, 2p, …, (q − 1)p}. 2) Daftarkan kelipatan q: {0, q, 2q, …, (p − 1)q}. 3) Gabungkan keduanya dengan memperhatikan bahwa 0 terhitung sekali, sehingga total bukan unit = (q − 1) + (p − 1) + 1 = p + q − 1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 143 = 11 × 13, residu bukan unit terdiri atas 0, 12 kelipatan taknol dari 11 (11, 22, …, 132), dan 10 kelipatan taknol dari 13 (13, 26, …, 130), berjumlah 11 + 13 − 1 = 23 elemen. Latihan: berapa banyak residu bukan unit pada modulus n = 323 = 17 × 19? Kunci: 17 + 19 − 1 = 35.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis peluang kemunculan residu bukan unit secara acak pada modulus besar (sekitar 1/p + 1/q) serta implikasinya terhadap pemfaktoran dibahas pada Subbab 2.E dan Bab 7.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi pembagian partisi dari Subbab 2.B–2.C; menjadi jembatan menuju Subbab 2.E dan Bab 3. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4.1–§2.4.2.</p>
</details>
<details>
<summary><h3>E. Pemisahan kasus unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa pembuktian aljabar RSA harus memisahkan kasus residu unit (gcd(m, n) = 1) dari kasus bukan unit (gcd(m, n) &gt; 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memetakan suatu residu m ∈ ℤ<sub>n</sub> ke dalam salah satu dari empat partisi (unit, kelipatan p saja, kelipatan q saja, atau nol) sebelum membuktikan kebenaran RSA.</p>
<h4>Poin bahasan</h4>
  <p>• Partisi lengkap ℤ<sub>pq</sub> menjadi 4 himpunan saling lepas; • batas berlakunya Teorema Euler hanya pada ℤ<sub>n</sub><sup>×</sup>; • perlunya Teorema Sisa Tiongkok untuk residu bukan unit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Setiap m ∈ ℤ<sub>pq</sub> jatuh ke tepat satu dari empat kondisi: (1) gcd(m, pq) = 1 (unit), (2) p ∣ m dan q ∤ m, (3) q ∣ m dan p ∤ m, atau (4) pq ∣ m (yakni m = 0).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung g = gcd(m, n). 2) Jika g = 1, gunakan jalur Teorema Euler pada grup unit. 3) Jika g = p, g = q, atau g = n, tandai m sebagai bukan unit dan siapkan jalur pembuktian per faktor prima via CRT.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 391 = 17 × 23: m = 25 masuk kasus (1) karena gcd(25, 391) = 1; m = 51 masuk kasus (2) karena 51 = 3 × 17; m = 46 masuk kasus (3) karena 46 = 2 × 23; dan m = 0 masuk kasus (4). Latihan: klasifikasikan m = 119 pada n = 391. Kunci: gcd(119, 391) = 17, termasuk kasus (2) kelipatan p = 17 saja.</p>
<h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap kebenaran m<sup>ed</sup> ≡ m (mod n) tidak dijalankan di sini, melainkan dipisah rapi ke Bab 6 (khusus unit) dan Bab 7 (seluruh residu).</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan menyatukan Subbab 2.B–2.D; menjadi peta jalan langsung menuju Bab 6 dan Bab 7. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Fungsi totien untuk dua bilangan prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus φ(pq) = (p − 1)(q − 1), menegaskan pentingnya p ≠ q, dan menetapkan pemeriksaan konsistensi faktor modulus.</p>
<details>
<summary><h3>A. Unit modulo bilangan prima</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cacah unit pada modulus prima tunggal p sebagai langkah awal menurunkan rumus totien semiprima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung bahwa setiap bilangan taknol di ℤ<sub>p</sub> merupakan unit sehingga φ(p) = p − 1.</p>
<h4>Poin bahasan</h4>
  <p>• Sifat lapangan berhingga ℤ<sub>p</sub>; • ketiadaan pembagi nol taknol modulo prima p; • nilai φ(p) = p − 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan prima p, seluruh elemen {1, 2, …, p − 1} relatif prima terhadap p, sehingga ℤ<sub>p</sub><sup>×</sup> = ℤ<sub>p</sub> \ {0} dan fungsi totien Euler memenuhi φ(p) = p − 1.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sebarang a dengan 1 ≤ a ≤ p − 1. 2) Karena pembagi positif dari p hanyalah 1 dan p, sedangkan a &lt; p, maka gcd(a, p) = 1. 3) Hitung kardinalitas himpunan {1, …, p − 1}, yakni p − 1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 29, terdapat tepat 28 unit modulo 29 (yaitu 1 hingga 28), dan satu-satunya elemen bukan unit adalah 0. Latihan: tentukan φ(37) dan sebutkan satu-satunya residu di ℤ<sub>37</sub> yang tidak punya invers. Kunci: φ(37) = 36; residu tanpa invers adalah 0.</p>
<h4>Batas Cakupan</h4>
  <p>Rumus totien untuk pangkat prima φ(p<sup>k</sup>) = p<sup>k</sup> − p<sup>k−1</sup> tidak digunakan karena modulus RSA standar bebas kuadrat.</p>
<h4>Keterkaitan</h4>
  <p>Menggunakan konsep unit dari Bab 2; menjadi blok pembangun bagi Subbab 3.B (Perkalian faktor totien). Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7.</p>
</details>
<details>
<summary><h3>B. Perkalian faktor totien</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan sifat multiplikatif fungsi totien Euler untuk dua bilangan yang saling koprima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sifat multiplikatif φ(a × b) = φ(a) × φ(b) beserta syarat kekoprimaannya.</p>
<h4>Poin bahasan</h4>
  <p>• Definisi fungsi multiplikatif dalam teori bilangan; • syarat mutlak gcd(a, b) = 1; • kegagalan rumus bila a dan b berbagi faktor.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fungsi totien Euler bersifat multiplikatif: apabila gcd(a, b) = 1, maka φ(a · b) = φ(a) · φ(b). Sifat ini lahir dari isomorfisma gelanggang ℤ<sub>ab</sub> ≅ ℤ<sub>a</sub> × ℤ<sub>b</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa gcd(a, b) = 1. 2) Hitung φ(a) dan φ(b) secara terpisah. 3) Kalikan kedua nilai tersebut untuk memperoleh φ(a · b).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 11 dan b = 13 yang koprima, φ(11 × 13) = φ(11) × φ(13) = 10 × 12 = 120. Sebaliknya untuk a = 4 dan b = 6 (gcd = 2 ≠ 1), φ(24) = 8, bukan φ(4) × φ(6) = 2 × 2 = 4. Latihan: hitung φ(15 × 17) menggunakan sifat multiplikatif, diketahui φ(15) = 8. Kunci: gcd(15, 17) = 1, sehingga φ(255) = 8 × 16 = 128.</p>
<h4>Batas Cakupan</h4>
  <p>Pembuktian umum sifat multiplikatif untuk sembarang bilangan komposit dengan lebih dari dua faktor diserahkan ke buku teks teori bilangan dasar.</p>
<h4>Keterkaitan</h4>
  <p>Menyambung Subbab 3.A; menjadi landasan formal bagi penurunan rumus φ(pq) di Subbab 3.C. Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7.</p>
</details>
<details>
<summary><h3>C. Rumus φ(pq)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan hasil Subbab 3.A dan 3.B untuk menurunkan rumus tertutup φ(n) = (p − 1)(q − 1) secara analitis maupun kombinatorik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung φ(pq) secara langsung maupun memverifikasinya dengan mengurangkan jumlah residu bukan unit dari n.</p>
<h4>Poin bahasan</h4>
  <p>• Rumus φ(pq) = (p − 1)(q − 1); • derivasi kombinatorik n − (p + q − 1); • hubungan aljabar φ(n) = n − (p + q) + 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk dua bilangan prima berbeda p dan q dengan n = p × q, jumlah unit modulo n adalah φ(n) = (p − 1)(q − 1) = pq − p − q + 1.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan p dan q prima serta p ≠ q. 2) Kurangkan masing-masing prima dengan 1: (p − 1) dan (q − 1). 3) Kalikan kedua selisih, atau hitung n − (p + q − 1) untuk verifikasi silang.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dengan p = 19 dan q = 23 (n = 437), rumus memberi φ(437) = 18 × 22 = 396. Secara kombinatorik: 437 − (19 + 23 − 1) = 437 − 41 = 396. Latihan: hitung φ(551) untuk p = 19 dan q = 29 dengan kedua cara. Kunci: 18 × 28 = 504 dan 551 − (19 + 29 − 1) = 504.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini mengasumsikan p dan q diketahui oleh pembangkit kunci; pemulihan p dan q dari (n, φ(n)) lewat persamaan kuadrat dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 2.D dan Subbab 3.B; mengantar ke Subbab 3.D (Pengaruh bilangan prima berbeda). Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7.</p>
</details>
<details>
<summary><h3>D. Pengaruh bilangan prima berbeda</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengontraskan rumus φ(pq) ketika p ≠ q dengan kasus degenerasi p = q agar syarat keprimaan berbeda tidak dianggap sekadar formalitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perubahan rumus totien saat p = q dan membuktikan ketidakabsahan kunci RSA yang memakai rumus keliru.</p>
<h4>Poin bahasan</h4>
  <p>• Nilai φ(p<sup>2</sup>) = p(p − 1); • selisih terhadap rumus keliru (p − 1)<sup>2</sup>; • keruntuhan keamanan dan dekripsi bila p = q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika p = q sehingga n = p<sup>2</sup>, maka elemen bukan unit hanyalah kelipatan p yang berjumlah p buah, sehingga φ(p<sup>2</sup>) = p<sup>2</sup> − p = p(p − 1), bukan (p − 1)<sup>2</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan p(p − 1) dengan (p − 1)<sup>2</sup>; selisihnya adalah p − 1. 2) Apabila pembangkit kunci keliru memakai (p − 1)<sup>2</sup> pada n = p<sup>2</sup>, maka ed ≡ 1 (mod (p − 1)<sup>2</sup>) tidak menjamin ed ≡ 1 (mod p(p − 1)). 3) Tolak modulus jika p = q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Misal p = q = 13, sehingga n = 169. Nilai totien sejati adalah φ(169) = 13 × 12 = 156, sedangkan rumus keliru menghasilkan 12 × 12 = 144. Jika dipilih e = 5 dan dihitung d ≡ 5<sup>−1</sup> (mod 144) = 29, maka untuk m = 2: c = 2<sup>5</sup> = 32, tetapi 32<sup>29</sup> mod 169 = 93 ≠ 2. Latihan: hitung φ(17<sup>2</sup>) sejati dan bandingkan dengan 16<sup>2</sup>. Kunci: φ(289) = 272, sedangkan 16<sup>2</sup> = 256.</p>
<h4>Batas Cakupan</h4>
  <p>Serangan pemfaktoran Fermat untuk p dan q yang terlalu berdekatan (|p − q| kecil) hanya disinggung sebagai motivasi; analisisnya dibahas di buku kriptanalisis.</p>
<h4>Keterkaitan</h4>
  <p>Memperkuat syarat Subbab 1.A dan 3.C; berkaitan erat dengan Subbab 21.B (Ketidakidentikan p dan q). Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan faktor modulus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan prosedur pemeriksaan awal atas pasangan (p, q, n, φ(n)) guna memastikan integritas struktur kunci sebelum pemilihan eksponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit keabsahan faktor prima dan nilai totien dari sebuah berkas parameter kunci RSA.</p>
<h4>Poin bahasan</h4>
  <p>• Verifikasi perkalian n = p × q; • pemeriksaan p ≠ q dan ganjil; • konfirmasi persamaan φ(n) = n − (p + q) + 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Sebuah himpunan parameter pembangkitan kunci (p, q, n, φ) dinyatakan konsisten secara aljabar apabila memenuhi: p, q prima ganjil, p ≠ q, p × q = n, dan φ = (p − 1)(q − 1).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek p &gt; 2, q &gt; 2, dan p ≠ q. 2) Pastikan p dan q keduanya bilangan prima. 3) Verifikasi n == p × q. 4) Verifikasi φ == (p − 1) × (q − 1).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Diketahui klaim parameter (p, q, n, φ) = (23, 29, 667, 616). Pemeriksaan: 23 dan 29 prima ganjil berbeda; 23 × 29 = 667; dan 22 × 28 = 616, sehingga seluruhnya konsisten. Latihan: temukan kecacatan pada klaim (p, q, n, φ) = (21, 29, 609, 560). Kunci: 21 bukan bilangan prima (21 = 3 × 7), sehingga φ(609) sejati adalah φ(3)×φ(7)×φ(29) = 2×6×28 = 336 ≠ 560.</p>
<h4>Batas Cakupan</h4>
  <p>Algoritma uji keprimaan untuk bilangan ratusan bit (seperti Miller–Rabin atau AKS) tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 3; hasilnya menjadi input langsung bagi Bab 5 dan Bab 21 (Pemeriksaan kunci). Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Teorema Sisa Tiongkok untuk modulus semiprima</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dekomposisi residu modulo pq ke pasangan residu modulo p dan q beserta rekonstruksi dan keunikannya sebagai instrumen pembuktian RSA.</p>
<details>
<summary><h3>A. Reduksi modulo p</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan pemetaan proyeksi dari ℤ<sub>pq</sub> ke ℤ<sub>p</sub> sebagai komponen pertama dekomposisi Teorema Sisa Tiongkok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi sebarang residu m ∈ ℤ<sub>pq</sub> ke perwakilan kanoniknya m<sub>p</sub> = m mod p dan mempertahankan operasi penjumlahan serta perkalian.</p>
<h4>Poin bahasan</h4>
  <p>• Homomorfisma π<sub>p</sub>(m) = m mod p; • pelestarian operasi aljabar modulo faktor p; • penyederhanaan pangkat besar dengan sifat modulo p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemetaan reduksi modulo p adalah fungsi π<sub>p</sub> : ℤ<sub>pq</sub> → ℤ<sub>p</sub> yang didefinisikan oleh m<sub>p</sub> = m mod p. Karena p ∣ pq, berlaku (a + b) mod p ≡ (a mod p) + (b mod p) dan (a · b) mod p ≡ (a mod p) · (b mod p).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil residu m ∈ ℤ<sub>pq</sub>. 2) Hitung sisa pembagian m dibagi p, yaitu m<sub>p</sub> = m − ⌊m/p⌋·p. 3) Operasikan nilai di ℤ<sub>p</sub> sebelum menggabungkannya kembali.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 437 = 19 × 23, residu m = 300 direduksi modulo p = 19 menjadi m<sub>p</sub> = 300 mod 19 = 15. Maka m<sup>2</sup> mod 19 = 16, sama dengan 15<sup>2</sup> mod 19 = 225 mod 19 = 16. Latihan: hitung reduksi modulo p = 23 untuk m = 400 pada n = 713 = 23 × 31. Kunci: 9.</p>
<h4>Batas Cakupan</h4>
  <p>Reduksi modulo p saja belum cukup memulihkan m ∈ ℤ<sub>pq</sub> karena p − 1 buah nilai berbeda di ℤ<sub>pq</sub> memiliki residu modulo p yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Menggunakan konsep kelas residu Bab 2; berpasangan simetris dengan Subbab 4.B (Reduksi modulo q). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Fakta 2.120; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>B. Reduksi modulo q</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melengkapi proyeksi ke faktor prima kedua q guna membentuk representasi koordinat ganda bagi setiap residu modulo n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung m<sub>q</sub> = m mod q dan menganalisis distribusi pasangan (m<sub>p</sub>, m<sub>q</sub>) di atas ℤ<sub>p</sub> × ℤ<sub>q</sub>.</p>
<h4>Poin bahasan</h4>
  <p>• Homomorfisma π<sub>q</sub>(m) = m mod q; • independensi sisa terhadap p dan q; • penyederhanaan perhitungan pangkat c<sup>d</sup> mod q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemetaan reduksi modulo q adalah fungsi π<sub>q</sub> : ℤ<sub>pq</sub> → ℤ<sub>q</sub> dengan m<sub>q</sub> = m mod q. Bersama π<sub>p</sub>, keduanya membentuk pemetaan gabungan Φ(m) = (m mod p, m mod q).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung m<sub>q</sub> = m mod q untuk m ∈ ℤ<sub>pq</sub>. 2) Untuk perpangkatan c<sup>d</sup> mod q, reduksi pula eksponen menjadi d<sub>q</sub> = d mod (q − 1) apabila gcd(c, q) = 1. 3) Pasangkan hasil dengan m<sub>p</sub> dari Subbab 4.A.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan n = 437 = 19 × 23 dan m = 300: reduksi modulo q = 23 menghasilkan m<sub>q</sub> = 300 mod 23 = 1. Jadi pasangan koordinatnya adalah (15, 1). Latihan: tentukan pasangan koordinat (m<sub>p</sub>, m<sub>q</sub>) untuk m = 500 pada n = 713 = 23 × 31. Kunci: (17, 4).</p>
<h4>Batas Cakupan</h4>
  <p>Detail algoritmik dekripsi cepat RSA-CRT menggunakan Garner's formula dibahas sebagai aplikasi di akhir Bab 4 dan tidak diulang pada bab keamanan.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.A; menjadi bahan utama bagi Subbab 4.C (Pasangan residu CRT). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Fakta 2.120; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>C. Pasangan residu CRT</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan rekonstruksi balik dari pasangan residu (a, b) ∈ ℤ<sub>p</sub> × ℤ<sub>q</sub> menuju residu tunggal m ∈ ℤ<sub>pq</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi m ∈ ℤ<sub>pq</sub> secara eksak dari pasangan (a, b) menggunakan invers q modulo p atau p modulo q.</p>
<h4>Poin bahasan</h4>
  <p>• Persamaan sistem kongruensi m ≡ a (mod p) dan m ≡ b (mod q); • rumus rekonstruksi Garner dan koefisien q<sub>inv</sub> = q<sup>−1</sup> mod p; • verifikasi hasil di rentang [0, pq − 1].</p>
<h4>Definisi &amp; notasi</h4>
  <p>Diberikan sistem m ≡ a (mod p) dan m ≡ b (mod q) dengan gcd(p, q) = 1. Jika q<sub>inv</sub> = q<sup>−1</sup> mod p, maka solusi di ℤ<sub>pq</sub> diberikan oleh rumus Garner: h = q<sub>inv</sub> · (a − b) mod p, lalu m = b + h · q.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung q<sub>inv</sub> = q<sup>−1</sup> mod p dengan Euklides Diperluas. 2) Hitung selisih tereduksi h = (q<sub>inv</sub> · (a − b)) mod p. 3) Hitung m = b + h · q; pastikan 0 ≤ m &lt; pq.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada p = 19, q = 23 (n = 437), invers q<sub>inv</sub> = 23<sup>−1</sup> mod 19 = 4<sup>−1</sup> mod 19 = 5. Untuk pasangan (a, b) = (15, 1): h = (5 × (15 − 1)) mod 19 = 70 mod 19 = 13, sehingga m = 1 + 13 × 23 = 300. Latihan: rekonstruksi m untuk p = 17, q = 19, dan (a, b) = (5, 12). Kunci: q<sub>inv</sub> = 9, h = 5, m = 107.</p>
<h4>Batas Cakupan</h4>
  <p>Implementasi proteksi serangan kesalahan (Bellcore fault attack pada RSA-CRT) tidak dicakup dalam buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 4.A dan 4.B; membuktikan keunikan pemetaan ini pada Subbab 4.D. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Fakta 2.120; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>D. Keunikan kelas modulo pq</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan bahwa pemetaan Φ : ℤ<sub>pq</sub> → ℤ<sub>p</sub> × ℤ<sub>q</sub> bersifat bijektif sehingga setiap pasangan residu berkorespondensi satu-satu dengan satu elemen ℤ<sub>pq</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keunikan solusi sistem kongruensi modulo p dan q dalam ℤ<sub>pq</sub>.</p>
<h4>Poin bahasan</h4>
  <p>• Bukti sifat injektif dari selisih dua solusi; • argumen kardinalitas himpunan berukuran p × q; • korespondensi bijektif gelanggang ℤ<sub>pq</sub> ≅ ℤ<sub>p</sub> × ℤ<sub>q</sub>.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika m<sub>1</sub> dan m<sub>2</sub> keduanya memenuhi m<sub>1</sub> ≡ m<sub>2</sub> (mod p) serta m<sub>1</sub> ≡ m<sub>2</sub> (mod q) dengan gcd(p, q) = 1, maka pq ∣ (m<sub>1</sub> − m<sub>2</sub>), sehingga m<sub>1</sub> ≡ m<sub>2</sub> (mod pq).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan m<sub>1</sub>, m<sub>2</sub> ∈ ℤ<sub>pq</sub> memiliki pasangan sisa sama (a, b). 2) Maka p ∣ (m<sub>1</sub> − m<sub>2</sub>) dan q ∣ (m<sub>1</sub> − m<sub>2</sub>). 3) Karena gcd(p, q) = 1, kelipatan persekutuan terkecilnya adalah pq, sehingga m<sub>1</sub> − m<sub>2</sub> = 0 di ℤ<sub>pq</sub>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Karena p = 13 dan q = 17 memiliki |ℤ<sub>13</sub> × ℤ<sub>17</sub>| = 13 × 17 = 221 pasangan dan |ℤ<sub>221</sub>| = 221, pemetaan injektif antar dua himpunan berhingga berukuran sama otomatis bersifat bijektif. Latihan: jika m ≡ 4 (mod 11) dan m ≡ 4 (mod 13), sebutkan satu-satunya m ∈ [0, 142] yang memenuhi. Kunci: 4.</p>
<h4>Batas Cakupan</h4>
  <p>Generalisasi Teorema Sisa Tiongkok untuk k modulus berpasangan koprima (k &gt; 2) tidak dibutuhkan di sini.</p>
<h4>Keterkaitan</h4>
  <p>Memperkokoh rekonstruksi Subbab 4.C; menjadi alat bukti utama pada Bab 7 (Kebenaran RSA untuk seluruh residu). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Fakta 2.120; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>E. Syarat kekoprimaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan mengapa Teorema Sisa Tiongkok gagal menjamin keberadaan maupun keunikan solusi ketika kedua modulus tidak saling koprima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis syarat gcd(m<sub>1</sub>, m<sub>2</sub>) = 1 pada CRT dan mendeteksi sistem kongruensi yang tak konsisten atau berakar ganda.</p>
<h4>Poin bahasan</h4>
  <p>• Kegagalan eksistensi saat a ≢ b (mod gcd(m<sub>1</sub>, m<sub>2</sub>)); • reduksi jumlah solusi menjadi modulo kpk(m<sub>1</sub>, m<sub>2</sub>); • relevansi langsung dengan syarat p ≠ q pada RSA.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Sistem kongruensi x ≡ a (mod m<sub>1</sub>) dan x ≡ b (mod m<sub>2</sub>) memiliki solusi jika dan hanya jika gcd(m<sub>1</sub>, m<sub>2</sub>) ∣ (a − b), dan solusinya hanya unik modulo kpk(m<sub>1</sub>, m<sub>2</sub>).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung g = gcd(m<sub>1</sub>, m<sub>2</sub>). 2) Periksa apakah (a − b) mod g == 0; jika tidak, sistem tidak punya solusi. 3) Bila g &gt; 1 dan habis membagi, solusi berulang setiap kpk(m<sub>1</sub>, m<sub>2</sub>) &lt; m<sub>1</sub>·m<sub>2</sub>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Sistem x ≡ 3 (mod 6) dan x ≡ 4 (mod 10) tidak memiliki solusi karena gcd(6, 10) = 2 tidak membagi 3 − 4 = −1. Sementara x ≡ 3 (mod 6) dan x ≡ 5 (mod 10) memiliki solusi unik modulo kpk(6, 10) = 30, yaitu x = 15. Latihan: apakah x ≡ 2 (mod 12) dan x ≡ 8 (mod 18) memiliki solusi? Kunci: gcd(12, 18) = 6 membagi 8 − 2 = 6, sehingga ada solusi x ≡ 26 (mod 36).</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada dua modulus; penyelesaian sistem kongruensi linear umum dengan modulus komposit diserahkan ke buku aljabar abstrak.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 4; menegaskan kembali syarat p ≠ q dari Subbab 3.D dan mempersiapkan pemilihan eksponen di Bab 5. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Fakta 2.120; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Pemilihan eksponen dan relasi kunci</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci syarat kekoprimaan eksponen publik, prosedur Euklides Diperluas untuk menghitung eksponen privat, persamaan relasi ed = 1 + kφ(n), serta batas kunci edukatif.</p>
<details>
<summary><h3>A. Syarat gcd(e, φ(n)) = 1</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan mengapa syarat kekoprimaan antara eksponen publik e dan φ(n) mutlak diperlukan agar fungsi enkripsi memiliki invers dekripsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kegagalan injektivitas pemetaan m<sup>e</sup> mod n bila gcd(e, φ(n)) &gt; 1 dan melakukan penyaringan kandidat e.</p>
<h4>Poin bahasan</h4>
  <p>• Eksistensi invers modulo φ(n); • tabrakan ciphertext (collision) saat gcd(e, φ(n)) &gt; 1; • pemilihan e koprima terhadap (p − 1) dan (q − 1) sekaligus.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Eksponen e memiliki invers d modulo φ(n) jika dan hanya jika gcd(e, φ(n)) = 1, yang ekuivalen dengan gcd(e, p − 1) = 1 dan gcd(e, q − 1) = 1.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung faktor φ(n) = (p − 1)(q − 1). 2) Uji gcd(e, p − 1) = 1 dan gcd(e, q − 1) = 1. 3) Tolak e jika salah satu PBB bernilai lebih dari 1 karena pemetaan m ↦ m<sup>e</sup> mod n tidak lagi satu-ke-satu.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada p = 13, q = 19 (φ(247) = 216), kandidat e = 3 ditolak karena gcd(3, 216) = 3. Akibatnya pemetaan x ↦ x<sup>3</sup> mod 247 tidak injektif: dua pesan berbeda m = 1 dan m = 68 sama-sama menghasilkan 1<sup>3</sup> ≡ 68<sup>3</sup> ≡ 1 (mod 247) sehingga dekripsi tidak mungkin membedakannya. Latihan: uji e = 9 pada φ(299) = 264. Kunci: gcd(9, 264) = 3 ≠ 1, ditolak.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis variasi fungsi Carmichael λ(n) = kpk(p − 1, q − 1) sebagai pengganti φ(n) disinggung singkat di Subbab 5.D.</p>
<h4>Keterkaitan</h4>
  <p>Mengacu pada rumus φ(n) Bab 3; menjadi syarat masuk bagi Subbab 5.B (Algoritma Euklides Diperluas untuk d). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Algoritma 8.1; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>B. Algoritma Euklides Diperluas untuk d</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memaparkan algoritma iteratif dan tabel pelacakan untuk menghitung eksponen privat d dari e dan φ(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan algoritma Euklides Diperluas langkah demi langkah untuk memperoleh d dan memverifikasi hasilnya.</p>
<h4>Poin bahasan</h4>
  <p>• Inisialisasi baris tabel (r, s, t); • aturan pembaruan hasil bagi dan koefisien; • normalisasi nilai d negatif ke rentang [1, φ(n) − 1].</p>
<h4>Definisi &amp; notasi</h4>
  <p>Algoritma Euklides Diperluas menghitung gcd(e, φ(n)) = 1 beserta bilangan bulat d dan k yang memenuhi e·d + φ(n)·k = 1.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dengan (r<sub>0</sub>, r<sub>1</sub>) = (φ(n), e) dan (t<sub>0</sub>, t<sub>1</sub>) = (0, 1). 2) Selama r<sub>1</sub> &gt; 0, hitung q = ⌊r<sub>0</sub> / r<sub>1</sub>⌋, r<sub>2</sub> = r<sub>0</sub> − q·r<sub>1</sub>, dan t<sub>2</sub> = t<sub>0</sub> − q·t<sub>1</sub>, lalu geser. 3) Ketika r<sub>0</sub> = 1, tetapkan d = t<sub>0</sub> mod φ(n).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk φ(323) = 288 dan e = 5: langkah 1: 288 = 57×5 + 3 (t = 0 − 57×1 = −57); langkah 2: 5 = 1×3 + 2 (t = 1 − 1×(−57) = 58); langkah 3: 3 = 1×2 + 1 (t = −57 − 1×58 = −115); langkah 4: 2 = 2×1 + 0. Diperoleh d = −115 mod 288 = 173. Latihan: hitung d untuk φ(391) = 352 dan e = 3. Kunci: d = 235.</p>
<h4>Batas Cakupan</h4>
  <p>Implementasi waktu-konstan, blinding, penanganan kesalahan yang seragam, dan pemeriksaan hasil CRT diperkenalkan pada Bab 20; analisis laboratorium atas kebocoran daya atau elektromagnetik pada perangkat tertentu tetap berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 5.A dan menerapkan kembali teknik Subbab 2.C; menghasilkan persamaan relasi kunci pada Subbab 5.C. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Algoritma 8.1; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>C. Persamaan ed = 1 + kφ(n)</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah bentuk kongruensi e·d ≡ 1 (mod φ(n)) menjadi persamaan bilangan bulat eksplisit e·d = 1 + k·φ(n) untuk keperluan substitusi aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pengali bulat k dari pasangan (e, d, φ(n)) serta memahami tanda dan batas nilainya.</p>
<h4>Poin bahasan</h4>
  <p>• Penulisan ulang kongruensi menjadi persamaan Diophantine; • syarat k ≥ 1 untuk e, d &gt; 1; • nilai k sebagai jembatan menuju Teorema Euler.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Relasi e·d ≡ 1 (mod φ(n)) dengan e, d &gt; 1 berarti terdapat bilangan bulat positif k ≥ 1 sehingga berlaku identitas bilangan bulat e · d = 1 + k · φ(n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung hasil kali e × d. 2) Kurangkan dengan 1, lalu bagi dengan φ(n) untuk memperoleh k = (e·d − 1) / φ(n). 3) Pastikan k berupa bilangan bulat positif tanpa sisa.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, φ(n), e, d) = (187, 160, 7, 23), diperoleh e·d = 7 × 23 = 161 = 1 + 1 × 160, sehingga k = 1. Pada (143, 120, 7, 103), diperoleh 7 × 103 = 721 = 1 + 6 × 120, sehingga k = 6. Latihan: tentukan nilai k untuk (n, φ(n), e, d) = (551, 504, 5, 101). Kunci: 5 × 101 = 505 = 1 + 1 × 504, jadi k = 1.</p>
<h4>Batas Cakupan</h4>
  <p>Persamaan ini digunakan sebagai identitas aljabar murni pada Bab 6 dan Bab 7; serangan Wiener terhadap nilai d kecil yang memanfaatkan pecahan berlanjut e/n dibahas pada studi lanjutan.</p>
<h4>Keterkaitan</h4>
  <p>Menurunkan bentuk eksplisit dari hasil Subbab 5.B; dipakai langsung pada Subbab 6.D (Substitusi kφ(n) + 1). Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>D. Makna invers eksponen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengklarifikasi perbedaan fundamental antara invers di ruang eksponen (modulo φ(n)) dengan invers di ruang basis pesan (modulo n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran modulus φ(n) untuk operasi kunci dengan modulus n untuk operasi pesan.</p>
<h4>Poin bahasan</h4>
  <p>• Ruang eksponen ℤ<sub>φ(n)</sub><sup>×</sup> vs ruang basis ℤ<sub>n</sub>; • perbandingan φ(n) dengan fungsi Carmichael λ(n) = kpk(p − 1, q − 1); • mengapa d mod n keliru.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Operasi eksponensial m<sup>e</sup> mod n bekerja pada grup berorde φ(n), sehingga membalikkan pangkat e menuntut invers d di ℤ<sub>φ(n)</sub><sup>×</sup> (atau ℤ<sub>λ(n)</sub><sup>×</sup>), bukan di ℤ<sub>n</sub><sup>×</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi basis m sebagai elemen ℤ<sub>n</sub>. 2) Identifikasi eksponen e dan d sebagai elemen ℤ<sub>φ(n)</sub>. 3) Gunakan λ(n) = kpk(p − 1, q − 1) bila ingin mencari eksponen privat terkecil yang tetap sah.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 11, q = 17 (n = 187, φ = 160), λ(187) = kpk(10, 16) = 80. Dengan e = 7, invers modulo φ memberi d = 23, sedangkan invers modulo n = 187 adalah 107 yang gagal mendekripsi c = 2<sup>7</sup> = 128 karena 128<sup>107</sup> mod 187 = 83 ≠ 2. Latihan: hitung λ(143) untuk p = 11, q = 13. Kunci: kpk(10, 12) = 60.</p>
<h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap mengapa λ(n) memadai sebagai pengganti φ(n) diserahkan ke kajian struktur grup siklik per faktor.</p>
<h4>Keterkaitan</h4>
  <p>Memperdalam makna Subbab 5.C; mencegah kesalahan konseptual sebelum memasuki pembuktian Bab 6. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Algoritma 8.1; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
<h4>Kesalahan umum</h4>
  <p>Menghitung eksponen privat d menggunakan invers e modulo n alih-alih modulo φ(n).</p>
</details>
<details>
<summary><h3>E. Batas pemilihan kunci edukatif</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan batas ukuran kunci edukatif (toy key) yang aman dipakai untuk latihan berhitung manual namun sama sekali tidak aman untuk perlindungan data nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter kunci edukatif (n &lt; 10<sup>4</sup>) dari ukuran modulus produksi yang dinilai menurut kekuatan keamanan klasik, tujuan penggunaan, masa perlindungan data, dan jadwal migrasi.</p>
<h4>Poin bahasan</h4>
  <p>• Tujuan pedagogis kunci edukatif; • kerentanan faktorisasi langsung pada n kecil; • pemetaan ukuran modulus ke kekuatan keamanan klasik (misalnya RSA-2048 sekitar 112 bit dan RSA-3072 sekitar 128 bit pada tabel NIST), serta batas masa pakainya.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kunci edukatif memakai bilangan prima kecil agar perhitungan dapat diaudit dengan tangan. Ukuran modulus produksi tidak ditentukan oleh satu angka universal: RSA-2048 dipetakan sekitar 112 bit kekuatan klasik dan RSA-3072 sekitar 128 bit pada panduan NIST; NIST IR 8547 (2026) kemudian menetapkan jadwal transisi untuk seluruh RSA yang rentan kuantum.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan kunci edukatif hanya untuk memverifikasi kebenaran aljabar rumus. 2) Cantumkan penafian eksplisit bahwa kunci contoh dapat difaktorkan dalam milidetik. 3) Jangan pernah memakai modulus kecil pada aplikasi nyata.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Modulus n = 899 = 29 × 31 hanya memerlukan paling banyak √899 ≈ 29 langkah pembagian coba untuk membongkar faktornya. Latihan: tentukan batas atas pembagian coba bilangan prima untuk memfaktorkan n = 1147. Kunci: √1147 ≈ 33,8, sehingga cukup menguji prima ≤ 31.</p>
<h4>Batas Cakupan</h4>
  <p>Estimasi kompleksitas sub-eksponensial Number Field Sieve (GNFS) untuk kunci ribuan bit dibahas pada referensi kriptografi terapan.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 5; menjadi pengingat etis dan teknis sebelum Bab 6–9 yang memakai contoh bilangan kecil. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Kebenaran RSA pada unit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan kebenaran RSA untuk seluruh residu di grup unit ℤ_n^× melalui Teorema Euler dan sekaligus menegaskan mengapa argumen tersebut tidak berlaku bagi residu bukan unit.</p>
<details>
<summary><h3>A. Hipotesis unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan asumsi awal pembuktian jalur pertama, yaitu bahwa pesan m berada di grup unit ℤ<sub>n</sub><sup>×</sup>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat hipotesis gcd(m, n) = 1 dan mengidentifikasi kondisi kapan hipotesis tersebut terpenuhi.</p>
<h4>Poin bahasan</h4>
  <p>• Pernyataan hipotesis m ∈ ℤ<sub>n</sub><sup>×</sup>; • konsekuensi keberadaan invers perkalian bagi m; • posisi hipotesis sebagai kasus mayoritas residu.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pembuktian kebenaran RSA melalui Teorema Euler mensyaratkan hipotesis unit: gcd(m, n) = 1, yang berarti m ∈ ℤ<sub>n</sub><sup>×</sup> dan tidak habis dibagi p maupun q.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan premis: misal n = pq (p ≠ q prima) dan m ∈ ℤ<sub>n</sub> memenuhi gcd(m, n) = 1. 2) Catat bahwa dari total n residu, sebanyak φ(n) residu memenuhi hipotesis ini. 3) Pisahkan residu dengan gcd(m, n) &gt; 1 untuk Bab 7.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 221 = 13 × 17, terdapat φ(221) = 192 residu yang memenuhi hipotesis unit, contohnya m = 15 karena gcd(15, 221) = 1. Sebaliknya m = 34 melanggar hipotesis karena gcd(34, 221) = 17. Latihan: periksa apakah m = 45 memenuhi hipotesis unit pada n = 221. Kunci: gcd(45, 221) = 1, memenuhi.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menetapkan prasyarat bukti; langkah perpangkatan dan substitusi dilakukan pada Subbab 6.B–6.E.</p>
<h4>Keterkaitan</h4>
  <p>Mengambil klasifikasi dari Subbab 2.E; menjadi titik awal bagi Subbab 6.B (Perpangkatan ed). Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>B. Perpangkatan ed</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun komposisi fungsi enkripsi dan dekripsi (m<sup>e</sup>)<sup>d</sup> mod n menjadi bentuk tunggal m<sup>ed</sup> mod n menggunakan hukum eksponen pada gelanggang ℤ<sub>n</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjustifikasi kesetaraan (m<sup>e</sup> mod n)<sup>d</sup> mod n ≡ m<sup>ed</sup> (mod n) dalam aritmetika modular.</p>
<h4>Poin bahasan</h4>
  <p>• Komposisi fungsi D(E(m)); • sifat kompatibilitas kongruensi terhadap perpangkatan; • transformasi ke eksponen tunggal e·d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap m ∈ ℤ<sub>n</sub> dan bilangan bulat positif e, d, operasi beruntun c = m<sup>e</sup> mod n diikuti m' = c<sup>d</sup> mod n memenuhi m' ≡ (m<sup>e</sup>)<sup>d</sup> ≡ m<sup>ed</sup> (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis c = m<sup>e</sup> − t·n untuk suatu bilangan bulat t. 2) Pangkatkan kedua ruas dengan d sehingga c<sup>d</sup> ≡ (m<sup>e</sup>)<sup>d</sup> (mod n). 3) Gunakan hukum eksponen bilangan bulat (m<sup>e</sup>)<sup>d</sup> = m<sup>ed</sup>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 143, e = 7, d = 103, dan m = 5: c = 5<sup>7</sup> mod 143 = 47, lalu c<sup>103</sup> mod 143 = 5, sama persis dengan menghitung 5<sup>721</sup> mod 143 = 5. Latihan: verifikasi kesetaraan (4<sup>5</sup> mod 221)<sup>77</sup> mod 221 dengan 4<sup>385</sup> mod 221. Kunci: keduanya bernilai 4.</p>
<h4>Batas Cakupan</h4>
  <p>Efisiensi komputasi eksponen besar e·d dibahas pada Bab 8 (penguadratan berulang), bukan di tahap pembuktian aljabar ini.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 6.A; hasilnya disederhanakan memakai Teorema Euler pada Subbab 6.C dan 6.D. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>C. Penerapan Teorema Euler</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan Teorema Euler m<sup>φ(n)</sup> ≡ 1 (mod n) pada unit m ∈ ℤ<sub>n</sub><sup>×</sup> dan memverifikasinya secara numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan atau menerapkan m<sup>φ(n)</sup> ≡ 1 (mod n) untuk setiap m yang memenuhi gcd(m, n) = 1.</p>
<h4>Poin bahasan</h4>
  <p>• Pernyataan Teorema Euler; • garis besar bukti melalui permutasi koset perkalian di ℤ<sub>n</sub><sup>×</sup>; • reduksi pangkat m<sup>k·φ(n)</sup> ≡ 1 (mod n).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Teorema Euler menyatakan bahwa untuk setiap bilangan bulat positif n dan setiap a dengan gcd(a, n) = 1, berlaku a<sup>φ(n)</sup> ≡ 1 (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan hipotesis gcd(m, n) = 1 terpenuhi. 2) Terapkan m<sup>φ(n)</sup> ≡ 1 (mod n). 3) Pangkatkan kedua ruas dengan bilangan bulat k ≥ 1 sehingga (m<sup>φ(n)</sup>)<sup>k</sup> ≡ 1<sup>k</sup> ≡ 1 (mod n).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 143 (φ(143) = 120) dan m = 3 (gcd(3, 143) = 1), berlaku 3<sup>120</sup> mod 143 = 1. Sebaliknya untuk m = 11 (bukan unit), 11<sup>120</sup> mod 143 = 66 ≠ 1. Latihan: hitung 7<sup>160</sup> mod 187 tanpa menghitung pangkat penuh. Kunci: karena gcd(7, 187) = 1 dan φ(187) = 160, hasilnya 1.</p>
<h4>Batas Cakupan</h4>
  <p>Pembuktian Teorema Lagrange pada teori grup umum tidak diuraikan penuh dan dirujuk ke buku aljabar abstrak.</p>
<h4>Keterkaitan</h4>
  <p>Menggunakan hipotesis Subbab 6.A; digabungkan dengan Subbab 6.B pada Subbab 6.D. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>D. Substitusi kφ(n) + 1</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan persamaan relasi kunci ed = 1 + kφ(n) dengan Teorema Euler untuk mereduksi m<sup>ed</sup> modulo n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rantai kongruensi m<sup>ed</sup> = m<sup>1 + kφ(n)</sup> = m · (m<sup>φ(n)</sup>)<sup>k</sup> ≡ m · 1<sup>k</sup> ≡ m (mod n).</p>
<h4>Poin bahasan</h4>
  <p>• Substitusi eksponen ed = 1 + kφ(n); • pemecahan pangkat m<sup>1 + kφ(n)</sup>; • reduksi faktor (m<sup>φ(n)</sup>)<sup>k</sup> menjadi 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dengan mensubstitusikan identitas ed = 1 + k·φ(n) dari Subbab 5.C ke dalam m<sup>ed</sup>, diperoleh m<sup>ed</sup> ≡ m · (m<sup>φ(n)</sup>)<sup>k</sup> ≡ m · 1<sup>k</sup> ≡ m (mod n) untuk setiap unit m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti ed menjadi 1 + k·φ(n). 2) Pisahkan faktor m<sup>1</sup> dari m<sup>k·φ(n)</sup>. 3) Ganti m<sup>φ(n)</sup> dengan 1 mod n sesuai Teorema Euler sehingga tersisa m mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 187, φ = 160, e = 7, d = 23 (k = 1), dan m = 6: 6<sup>7×23</sup> = 6<sup>161</sup> = 6 · 6<sup>160</sup> ≡ 6 · 1 = 6 (mod 187). Cek langsung: 6<sup>7</sup> mod 187 = 184, lalu 184<sup>23</sup> mod 187 = 6. Latihan: uraikan 5<sup>5×173</sup> mod 247 (φ = 216, k = 4) memakai substitusi 1 + 4×216. Kunci: 5 · (5<sup>216</sup>)<sup>4</sup> ≡ 5 · 1<sup>4</sup> ≡ 5 (mod 247).</p>
<h4>Batas Cakupan</h4>
  <p>Langkah substitusi ini mutlak bergantung pada m<sup>φ(n)</sup> ≡ 1 (mod n); pembuktian untuk m bukan unit ditangani terpisah pada Bab 7.</p>
<h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 5.C, 6.B, dan 6.C; menyimpulkan bukti unit di Subbab 6.E. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>E. Kesimpulan untuk unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan teorema kebenaran RSA pada grup unit ℤ<sub>n</sub><sup>×</sup> beserta bukti bahwa enkripsi mentah merupakan permutasi pada ℤ<sub>n</sub><sup>×</sup>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan menyimpulkan kebenaran dekripsi RSA untuk seluruh elemen unit sekaligus menjelaskan sifat bijektifnya.</p>
<h4>Poin bahasan</h4>
  <p>• Pernyataan lengkap teorema kebenaran pada ℤ<sub>n</sub><sup>×</sup>; • implikasi dua arah D(E(m)) = m dan E(D(m)) = m; • cakupan proporsi φ(n)/n dari ruang pesan.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap m ∈ ℤ<sub>n</sub><sup>×</sup>, berlaku D<sub>n,d</sub>(E<sub>n,e</sub>(m)) = E<sub>n,e</sub>(D<sub>n,d</sub>(m)) = m, sehingga E<sub>n,e</sub> merupakan bijeksi (permutasi) pada grup unit ℤ<sub>n</sub><sup>×</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Rangkai Subbab 6.A–6.D menjadi bukti formal untuk arah D(E(m)) = m. 2) Catat bahwa komutativitas perkalian e·d = d·e otomatis memberi E(D(m)) = m. 3) Simpulkan sifat bijeksi pada ℤ<sub>n</sub><sup>×</sup>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 323 = 17 × 19, proporsi residu yang sudah terbukti benar melalui Bab 6 adalah φ(323)/323 = 288/323 ≈ 89,16%, sedangkan 35 residu sisanya (kelipatan 17 atau 19) menunggu bukti Bab 7. Latihan: hitung proporsi residu unit untuk n = 143 = 11 × 13. Kunci: 120/143 ≈ 83,92%.</p>
<h4>Batas Cakupan</h4>
  <p>Kebenaran E(D(m)) = m di sini bersifat aljabar; penggunaan operasi D untuk tanda tangan digital mentah beserta risikonya dibahas di Bab 15.</p>
<h4>Keterkaitan</h4>
  <p>Menyelesaikan jalur pembuktian unit dari Subbab 6.A–6.D; diikuti analisis batasnya pada Subbab 6.F. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>F. Batas penerapan argumen Euler pada residu bukan unit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan secara eksplisit di mana argumen Teorema Euler gagal pada residu bukan unit meskipun RSA nyatanya tetap benar untuk residu tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketidakberlakuan m<sup>φ(n)</sup> ≡ 1 (mod n) saat gcd(m, n) &gt; 1 dan menghindari kesalahan logika dalam pembuktian.</p>
<h4>Poin bahasan</h4>
  <p>• Contoh penyangkal m<sup>φ(n)</sup> ≢ 1 (mod n) pada bukan unit; • alasan aljabar (faktor bersama tak terhapus); • perlunya pendekatan faktor prima di Bab 7.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Apabila gcd(m, n) = p &gt; 1, maka setiap pangkat positif m<sup>t</sup> juga habis dibagi p sehingga m<sup>φ(n)</sup> ≡ 0 (mod p) ≠ 1 (mod p), yang membuktikan m<sup>φ(n)</sup> ≢ 1 (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil residu bukan unit m = k·p dengan 1 ≤ k &lt; q. 2) Tunjukkan p ∣ m<sup>φ(n)</sup>, padahal jika m<sup>φ(n)</sup> ≡ 1 (mod pq) maka harus berlaku p ∣ (m<sup>φ(n)</sup> − 1), suatu kontradiksi. 3) Simpulkan bahwa bukti Bab 6 tidak dapat diperluas secara naif.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 187 = 11 × 17 (φ = 160, e = 7, d = 23), ambil m = 22 (kelipatan 11). Teorema Euler gagal: 22<sup>160</sup> mod 187 = 154 ≠ 1! Namun m<sup>ed</sup> = 22<sup>161</sup> mod 187 = 22 = 22 tetap benar! Latihan: hitung 13<sup>192</sup> mod 221 dan bandingkan dengan 13<sup>385</sup> mod 221 (e=5, d=77). Kunci: 13<sup>192</sup> mod 221 = 52 ≠ 1, tetapi 13<sup>385</sup> mod 221 = 13.</p>
<h4>Batas Cakupan</h4>
  <p>Penjelasan mengapa 22<sup>161</sup> ≡ 22 (mod 187) tetap berlaku diserahkan sepenuhnya ke Bab 7 melalui Teorema Kecil Fermat dan CRT.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan menegaskan batas argumen Euler; memotivasi langsung pembuktian Bab 7. Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
<h4>Kesalahan umum</h4>
  <p>Menggunakan Teorema Euler secara membabi buta untuk seluruh m ∈ ℤ<sub>n</sub> tanpa memeriksa syarat gcd(m, n) = 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Kebenaran RSA untuk seluruh residu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntaskan bukti kebenaran RSA tidak hanya pada unit, melainkan pada seluruh himpunan residu ℤ_n melalui pemisahan keterbagian per faktor prima dan penggabungan Teorema Sisa Tiongkok.</p>
<details>
<summary><h3>A. Pemisahan p membagi m dan p tidak membagi m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan kongruensi m<sup>ed</sup> ≡ m (mod p) secara terpisah untuk faktor prima pertama p dengan membagi dua kasus keterbagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan m<sup>ed</sup> ≡ m (mod p) baik ketika p ∣ m maupun ketika p ∤ m menggunakan Teorema Kecil Fermat.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus p ∣ m (yakni m ≡ 0 mod p); • kasus p ∤ m dengan m<sup>p−1</sup> ≡ 1 (mod p); • peran faktor (p − 1) dalam ed − 1 = k(p − 1)(q − 1).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan prima p, karena ed = 1 + k(p − 1)(q − 1), berlaku m<sup>ed</sup> ≡ m (mod p) untuk setiap bilangan bulat m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jika p ∣ m, maka m ≡ 0 (mod p) sehingga m<sup>ed</sup> ≡ 0<sup>ed</sup> = 0 ≡ m (mod p). 2) Jika p ∤ m, Teorema Kecil Fermat memberi m<sup>p−1</sup> ≡ 1 (mod p). 3) Tulis m<sup>ed</sup> = m · (m<sup>p−1</sup>)<sup>k(q−1)</sup> ≡ m · 1 ≡ m (mod p).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 143 = 11 × 13 (e = 7, d = 103, ed = 721): ambil m = 22 (11 ∣ 22), maka 22<sup>721</sup> ≡ 0 ≡ 22 (mod 11). Ambil m = 26 (11 ∤ 26, 13 ∣ 26), maka 26 ≡ 4 (mod 11) dan 4<sup>721</sup> = 4 · (4<sup>10</sup>)<sup>72</sup> ≡ 4 · 1 = 4 ≡ 26 (mod 11). Latihan: buktikan 17<sup>385</sup> ≡ 17 (mod 13) untuk n = 221 = 13 × 17 (ed = 385). Kunci: 13 ∤ 17, 17 ≡ 4 (mod 13), dan 4<sup>385</sup> = 4 · (4<sup>12</sup>)<sup>32</sup> ≡ 4 (mod 13).</p>
<h4>Batas Cakupan</h4>
  <p>Kongruensi terhadap faktor kedua q ditangani secara simetris pada Subbab 7.B.</p>
<h4>Keterkaitan</h4>
  <p>Menggunakan struktur faktor dari Bab 3 dan batas Bab 6.F; berpasangan dengan Subbab 7.B. Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>B. Pemisahan q membagi m dan q tidak membagi m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melengkapi pembuktian per faktor prima dengan membuktikan kongruensi m<sup>ed</sup> ≡ m (mod q) untuk seluruh m ∈ ℤ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan m<sup>ed</sup> ≡ m (mod q) pada kasus q ∣ m maupun q ∤ m secara simetris.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus q ∣ m (m ≡ 0 mod q); • kasus q ∤ m dengan m<sup>q−1</sup> ≡ 1 (mod q); • faktorisasi eksponen ed − 1 = k(q − 1)(p − 1).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk faktor prima kedua q, identitas ed = 1 + k(p − 1)(q − 1) menjamin m<sup>ed</sup> ≡ m (mod q) untuk seluruh m ∈ ℤ.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jika q ∣ m, kedua ruas m<sup>ed</sup> dan m kongruen dengan 0 modulo q. 2) Jika q ∤ m, terapkan Teorema Kecil Fermat m<sup>q−1</sup> ≡ 1 (mod q). 3) Reduksi m<sup>ed</sup> = m · (m<sup>q−1</sup>)<sup>k(p−1)</sup> ≡ m · 1 ≡ m (mod q).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh n = 143 = 11 × 13 (ed = 721): untuk m = 26 (13 ∣ 26), langsung diperoleh 26<sup>721</sup> ≡ 0 ≡ 26 (mod 13). Untuk m = 22 (13 ∤ 22), 22 ≡ 9 (mod 13) dan 9<sup>721</sup> = 9 · (9<sup>12</sup>)<sup>60</sup> ≡ 9 ≡ 22 (mod 13). Latihan: verifikasi 17<sup>385</sup> ≡ 17 (mod 17) pada n = 221. Kunci: karena 17 ∣ 17, 17<sup>385</sup> ≡ 0 ≡ 17 (mod 17).</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini belum menggabungkan hasil modulo p dan modulo q menjadi modulo pq; penggabungan dilakukan di Subbab 7.E.</p>
<h4>Keterkaitan</h4>
  <p>Simetris dengan Subbab 7.A; menjadi bagian kedua sebelum penggabungan CRT. Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>C. Kasus residu nol</h3></summary>
<p><strong>Catatan:</strong> Subbab ini meninjau kasus khusus m = 0 (serta residu m ≡ 0 mod pq) sebagai verifikasi batas nol pada operasi enkripsi dan dekripsi RSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kebenaran m<sup>ed</sup> ≡ m (mod n) untuk m = 0 dan menjelaskan alasan teknis mengapa m = 0 maupun m = 1 harus dihindari dalam praktik.</p>
<h4>Poin bahasan</h4>
  <p>• Titik tetap (fixed point) E(0) = 0 dan E(1) = 1; • berlakunya 0<sup>e</sup> = 0 untuk e ≥ 1; • risiko kebocoran titik tetap pada RSA mentah.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Untuk m = 0 dan eksponen positif e, d ≥ 1, berlaku 0<sup>e</sup> mod n = 0 dan 0<sup>d</sup> mod n = 0, sehingga D(E(0)) = 0 terpenuhi secara trivial. Hal serupa terjadi pada m = 1 karena 1<sup>e</sup> ≡ 1 (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek syarat e ≥ 1 dan d ≥ 1 agar bentuk tak tentu 0<sup>0</sup> tidak muncul. 2) Hitung 0<sup>ed</sup> mod n = 0. 3) Catat bahwa titik tetap (m = 0, m = 1, dan m = n − 1) menghasilkan ciphertext identik dengan plaintext.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 299, e = 5, d = 53, ketiga titik tetap dasar adalah m = 0 (0<sup>5</sup> = 0), m = 1 (1<sup>5</sup> = 1), dan m = 298 ≡ −1 (298<sup>5</sup> ≡ (−1)<sup>5</sup> = −1 ≡ 298 mod 299). Latihan: hitung jumlah total titik tetap m<sup>5</sup> ≡ m (mod 221) atau uji apakah m = 220 merupakan titik tetap pada n = 221, e = 5. Kunci: 220 ≡ −1 (mod 221), sehingga 220<sup>5</sup> ≡ −1 ≡ 220 (mod 221) adalah titik tetap.</p>
<h4>Batas Cakupan</h4>
  <p>Penghitungan jumlah pasti seluruh titik tetap pada ℤ<sub>n</sub> melalui rumus (1 + gcd(e − 1, p − 1))(1 + gcd(e − 1, q − 1)) tidak diwajibkan di sini.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi kasus ekstrem dari Subbab 7.A–7.B; berlanjut ke generalisasi eksponen pada Subbab 7.D. Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>D. Kesesuaian eksponen modulo faktor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperjelas struktur aljabar bahwa syarat e·d ≡ 1 (mod φ(n)) secara otomatis menjamin e·d ≡ 1 (mod p − 1) dan e·d ≡ 1 (mod q − 1) sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat penurunan kongruensi dari modulus φ(n) ke pembagi-pembaginya (p − 1) dan (q − 1).</p>
<h4>Poin bahasan</h4>
  <p>• Sifat keterbagian modulus: jika a ∣ b dan x ≡ y (mod b), maka x ≡ y (mod a); • penerapan ke d<sub>p</sub> = d mod (p − 1) dan d<sub>q</sub> = d mod (q − 1); • dasar matematis percepatan dekripsi RSA-CRT.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Karena (p − 1) ∣ φ(n) dan (q − 1) ∣ φ(n), setiap pasangan (e, d) yang memenuhi e·d ≡ 1 (mod φ(n)) otomatis memenuhi e·d ≡ 1 (mod p − 1) dan e·d ≡ 1 (mod q − 1).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis e·d − 1 = k·(p − 1)(q − 1). 2) Kelompokkan sebagai [k(q − 1)]·(p − 1) untuk melihat bahwa (p − 1) ∣ (ed − 1). 3) Kelompokkan pula sebagai [k(p − 1)]·(q − 1) untuk menyimpulkan (q − 1) ∣ (ed − 1).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada p = 17, q = 23 (φ = 352, e = 3, d = 235), diperoleh ed = 705. Eksponen tereduksi adalah d<sub>p</sub> = 235 mod 16 = 11 dan d<sub>q</sub> = 235 mod 22 = 15. Cek: 3 × 11 = 33 ≡ 1 (mod 16) dan 3 × 15 = 45 ≡ 1 (mod 22). Latihan: hitung d<sub>p</sub> dan d<sub>q</sub> untuk p = 19, q = 29, d = 101. Kunci: d<sub>p</sub> = 11, d<sub>q</sub> = 17.</p>
<h4>Batas Cakupan</h4>
  <p>Kesesuaian eksponen ini pula yang membenarkan penggunaan λ(n) = kpk(p − 1, q − 1), namun pembahasan teknis implementasi CRT berhenti pada tingkat konsep.</p>
<h4>Keterkaitan</h4>
  <p>Memperjelas mekanisme eksponen pada Subbab 7.A–7.B; menjadi kunci penggabungan di Subbab 7.E. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Fakta 2.120; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>E. Penggabungan CRT</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyatukan hasil Subbab 7.A dan 7.B menggunakan Teorema Sisa Tiongkok untuk menuntaskan bukti kebenaran RSA bagi seluruh ℤ<sub>n</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu merangkai bukti lengkap bahwa D<sub>n,d</sub>(E<sub>n,e</sub>(m)) = m berlaku untuk setiap m ∈ ℤ<sub>n</sub> tanpa pengecualian.</p>
<h4>Poin bahasan</h4>
  <p>• Premis p ∣ (m<sup>ed</sup> − m) dan q ∣ (m<sup>ed</sup> − m); • penggunaan syarat p ≠ q sehingga gcd(p, q) = 1; • kesimpulan n = pq ∣ (m<sup>ed</sup> − m) untuk seluruh m ∈ ℤ<sub>n</sub>.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Karena m<sup>ed</sup> − m habis dibagi p (Subbab 7.A) dan habis dibagi q (Subbab 7.B), serta gcd(p, q) = 1 (p ≠ q), maka hasil kalinya n = pq pasti membagi m<sup>ed</sup> − m, yakni m<sup>ed</sup> ≡ m (mod n) untuk seluruh m ∈ ℤ<sub>n</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan p ∣ (m<sup>ed</sup> − m) dan q ∣ (m<sup>ed</sup> − m). 2) Gunakan sifat bilangan prima berbeda gcd(p, q) = 1. 3) Simpulkan pq ∣ (m<sup>ed</sup> − m), sehingga E<sub>n,e</sub> merupakan permutasi menyeluruh pada ℤ<sub>n</sub>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh n = 187 = 11 × 17 (e = 7, d = 23) dan bukan unit m = 22: modulo 11 diperoleh 22<sup>161</sup> ≡ 0 ≡ 22 (mod 11), dan modulo 17 diperoleh 22 ≡ 5, 5<sup>161</sup> = 5·(5<sup>16</sup>)<sup>10</sup> ≡ 5 ≡ 22 (mod 17). Karena 11 dan 17 membagi (22<sup>161</sup> − 22), maka 187 ∣ (22<sup>161</sup> − 22) sehingga hasilnya tepat 22. Latihan: verifikasi secara langsung bahwa 19<sup>317</sup> mod 437 untuk c = 19<sup>5</sup> mod 437 (n = 437 = 19 × 23) mengembalikan 19. Kunci: c = 57, c<sup>317</sup> mod 437 = 19.</p>
<h4>Batas Cakupan</h4>
  <p>Bukti kebenaran kini selesai untuk seluruh residu ℤ<sub>n</sub>; bab berikutnya beralih ke algoritma komputasi perpangkatan modular.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan menyatukan Bab 4, 6, dan 7.A–7.D; menjadi fondasi komputasi di Bab 8 dan Bab 9. Sumber: Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Eksponensiasi modular dan penguadratan berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghitung pangkat modular besar secara efisien dan teraudit melalui ekspansi biner, algoritma kuadrat-dan-kali, reduksi bertahap, serta verifikasi hasil.</p>
<details>
<summary><h3>A. Ekspansi eksponen biner</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengubah eksponen desimal e atau d menjadi deret bit biner agar perpangkatan modular dapat dihitung dalam O(log e) langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan sembarang eksponen bilangan bulat positif dalam representasi biner dan membaca panjang bitnya.</p>
<h4>Poin bahasan</h4>
  <p>• Representasi basis 2 eksponen k = ∑ b<sub>i</sub>·2<sup>i</sup>; • penentuan bit paling signifikan (MSB) hingga bit paling tidak signifikan (LSB); • jumlah operasi kuadrat dan kali.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Setiap eksponen bilangan bulat positif E memiliki ekspansi biner unik E = b<sub>t−1</sub>·2<sup>t−1</sup> + … + b<sub>1</sub>·2 + b<sub>0</sub> dengan b<sub>i</sub> ∈ {0, 1} dan t = ⌊log<sub>2</sub> E⌋ + 1 bit.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi E berulang dengan 2 dan catat sisanya dari bawah ke atas (atau baca dari MSB ke LSB). 2) Hitung jumlah bit t dan banyaknya bit bernilai 1 (bobot Hamming). 3) Siapkan urutan bit tersebut sebagai kendali iterasi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Eksponen privat d = 23 (pada n = 187) memiliki ekspansi biner 23 = 16 + 4 + 2 + 1 = 10111<sub>2</sub> (5 bit, empat bit bernilai 1). Eksponen d = 103 (pada n = 143) adalah 103 = 64 + 32 + 4 + 2 + 1 = 1100111<sub>2</sub> (7 bit). Latihan: nyatakan d = 53 dalam basis 2 dan hitung bobot Hamming-nya. Kunci: 53 = 110101<sub>2</sub>, bobot Hamming = 4.</p>
<h4>Batas Cakupan</h4>
  <p>Teknik pengkodean jendela geser (sliding window) atau representasi NAF (Non-Adjacent Form) untuk percepatan lanjut diserahkan ke buku implementasi kriptografi.</p>
<h4>Keterkaitan</h4>
  <p>Menjadi langkah persiapan bagi Subbab 8.B (Kuadrat berulang). Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4 &amp; §14.6.</p>
</details>
<details>
<summary><h3>B. Kuadrat berulang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan mekanisme algoritma kuadrat-dan-kali (square-and-multiply) kiri-ke-kanan untuk menghitung m<sup>E</sup> mod n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi algoritma kuadrat-dan-kali dari bit teratas ke bit terbawah secara sistematis.</p>
<h4>Poin bahasan</h4>
  <p>• Inisialisasi akumulator r = 1; • langkah kuadrat r ← r<sup>2</sup> mod n pada setiap bit; • langkah kali bersyarat r ← r·m mod n hanya saat bit = 1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Algoritma kuadrat-dan-kali kiri-ke-kanan memindai bit b<sub>t−1</sub>, …, b<sub>0</sub> dari eksponen E dengan selalu mengkuadratkan akumulator pada tiap iterasi dan mengalikan basis m ketika b<sub>i</sub> = 1.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan akumulator r = 1. 2) Untuk setiap bit b<sub>i</sub> dari i = t − 1 turun ke 0: hitung r = r<sup>2</sup> mod n. 3) Jika b<sub>i</sub> == 1, hitung lagi r = (r × m) mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Menghitung 5<sup>23</sup> mod 187 (23 = 10111<sub>2</sub>): bit 1: kuadrat lalu kali 5 ≡ 5; bit 0: kuadrat ≡ 25; bit 1: kuadrat lalu kali 5 ≡ 133; bit 1: kuadrat lalu kali 5 ≡ 181; bit 1: kuadrat lalu kali 5 ≡ 180. Hasil akhir = 180. Latihan: telusuri jumlah total operasi kuadrat dan kali untuk menghitung m<sup>77</sup> mod 221 (77 = 1001101<sub>2</sub>). Kunci: 7 kuadrat (atau 6 bila mulai dari bit-1 kedua) dan 4 kali (sesuai 4 bit bernilai 1).</p>
<h4>Batas Cakupan</h4>
  <p>Varian kanan-ke-kiri maupun kewaspadaan terhadap serangan analisis daya sederhana (SPA) akibat percabangan bit = 1 tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
  <p>Memakai ekspansi biner Subbab 8.A; setiap langkahnya wajib disertai reduksi Subbab 8.C. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4 &amp; §14.6.</p>
</details>
<details>
<summary><h3>C. Reduksi modulo n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menekankan pentingnya melakukan operasi sisa pembagian (mod n) di setiap langkah perkalian agar ukuran angka antara tidak meledak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesetaraan reduksi bertahap terhadap reduksi di akhir sekaligus membatasi ukuran bit hasil antara.</p>
<h4>Poin bahasan</h4>
  <p>• Sifat (a·b) mod n = ((a mod n)(b mod n)) mod n; • batas atas hasil antara sebelum reduksi &lt; n<sup>2</sup>; • pencegahan luapan memori bilangan bulat.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam aritmetika modular, operasi reduksi mod n bersifat distributif terhadap perkalian: setiap hasil kali dua residu di [0, n − 1] bernilai kurang dari n<sup>2</sup> dan segera direduksi kembali ke [0, n − 1].</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Setelah setiap operasi kuadrat r × r, segera ambil sisa pembagian oleh n. 2) Setelah setiap perkalian r × m, segera ambil sisa pembagian oleh n. 3) Pastikan tidak ada variabel antara yang melampaui (n − 1)<sup>2</sup>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 247, menghitung 12<sup>5</sup> tanpa reduksi menghasilkan 248.832 sebelum dibagi 247. Dengan reduksi bertahap: 12<sup>2</sup> = 144, 144<sup>2</sup> = 20.736 ≡ 235 (mod 247), lalu 235 × 12 = 2820 ≡ 103 (mod 247), selalu di bawah 247<sup>2</sup> = 61.009. Latihan: hitung 15<sup>4</sup> mod 221 dengan reduksi di tiap kuadrat. Kunci: 15<sup>2</sup> = 225 ≡ 4, lalu 4<sup>2</sup> = 16.</p>
<h4>Batas Cakupan</h4>
  <p>Algoritma reduksi Montgomery dan reduksi Barrett untuk arsitektur prosesor 64-bit berada di luar lingkup buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 8.B; hasilnya didokumentasikan lewat tabel jejak Subbab 8.D. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4 &amp; §14.6.</p>
</details>
<details>
<summary><h3>D. Jejak residu antara</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membakukan format pencatatan tabel jejak langkah demi langkah agar perhitungan manual maupun skrip audit dapat diperiksa ulang secara transparan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel jejak residu antara (indeks bit, nilai bit, hasil kuadrat, hasil kali) dan mendeteksi kesalahan hitung di tengah proses.</p>
<h4>Poin bahasan</h4>
  <p>• Kolom wajib tabel jejak eksponensiasi; • pelacakan pergeseran eksponen biner; • audit silang baris demi baris.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jejak residu antara adalah rekaman berurutan pasangan (i, b<sub>i</sub>, r<sub>kuadrat</sub>, r<sub>akhir</sub>) untuk setiap bit i dari eksponen biner, yang menjadi bukti audit proses eksponensiasi.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel berisi kolom: Langkah, Bit b<sub>i</sub>, Kuadrat (r<sup>2</sup> mod n), dan Kali (jika b<sub>i</sub> = 1). 2) Isi satu baris per bit dari MSB ke LSB. 3) Periksa konsistensi setiap baris sebelum lanjut ke baris berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jejak 7<sup>11</sup> mod 221 (11 = 1011<sub>2</sub>): bit 1 → kuadrat 1, kali 7 = 7; bit 0 → kuadrat 49; bit 1 → kuadrat 49<sup>2</sup> = 2401 ≡ 191, kali 7 = 1337 ≡ 11; bit 1 → kuadrat 11<sup>2</sup> mod 221 = 121, kali 7 mod 221 = 184. Latihan: tuliskan nilai akhir setelah bit ketiga dari jejak 3<sup>13</sup> mod 143 (13 = 1101<sub>2</sub>, setelah 3 bit pertama = 110<sub>2</sub> = 6). Kunci: 3<sup>6</sup> mod 143 = 14.</p>
<h4>Batas Cakupan</h4>
  <p>Pelacakan jejak hanya ditujukan untuk audit verifikasi contoh edukatif, bukan pencatatan log produksi yang justru membocorkan kunci.</p>
<h4>Keterkaitan</h4>
  <p>Mengorganisasi perhitungan Subbab 8.B–8.C; berlanjut ke pemeriksaan hasil akhir pada Subbab 8.E. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4 &amp; §14.6.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan hasil akhir</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyediakan teknik verifikasi silang atas hasil eksponensiasi modular menggunakan reduksi faktor prima dan inversi balik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menguji kebenaran hasil komputasi c = m<sup>e</sup> mod n tanpa mengulang jalur kuadrat-dan-kali yang sama.</p>
<h4>Poin bahasan</h4>
  <p>• Uji balik c<sup>d</sup> mod n == m; • uji konsistensi modulo faktor prima p dan q; • deteksi kesalahan hitung satu bit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir komputasi r = m<sup>E</sup> mod n dinyatakan terverifikasi apabila memenuhi r ∈ [0, n − 1], konsisten dengan r mod p ≡ (m mod p)<sup>E mod (p−1)</sup> (mod p) (untuk m unit mod p), dan lolos uji balik bila pasangan eksponennya diketahui.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan 0 ≤ r &lt; n. 2) Untuk verifikasi cepat jika p diketahui, hitung r mod p dan bandingkan dengan perhitungan kecil di ℤ<sub>p</sub>. 3) Jika pasangan (e, d) lengkap, uji pemulihan (m<sup>e</sup>)<sup>d</sup> mod n = m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Klaim 10<sup>7</sup> mod 187 = 148 diuji terhadap p = 11: 148 mod 11 = 5, sedangkan 10 ≡ −1 (mod 11) memberi (−1)<sup>7</sup> = −1 ≡ 10 (mod 11). Karena 5 ≠ 10, klaim 148 pasti salah! Nilai benar ialah 10<sup>7</sup> mod 187 = 175 (10 ≡ 10 mod 11). Latihan: uji dengan p = 13 apakah klaim 5<sup>5</sup> mod 221 = 100 mungkin benar. Kunci: 100 mod 13 = 9, padahal 5<sup>5</sup> = 3125 ≡ 5 (mod 13), jadi klaim 100 salah (benar: 31).</p>
<h4>Batas Cakupan</h4>
  <p>Uji faktor prima hanya berlaku ketika p diketahui oleh auditor atau pembangun contoh; pada verifikasi publik hanya uji rentang dan pengulangan independen yang tersedia.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 8; seluruh mekanisme ini dipakai langsung pada simulasi penuh di Bab 9. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §2.4 &amp; §14.6.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Enkripsi dan dekripsi RSA edukatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri satu siklus lengkap enkripsi dan dekripsi RSA dengan bilangan kecil dari pemilihan pesan m hingga verifikasi kesamaan m' dan m.</p>
<details>
<summary><h3>A. Pemilihan residu m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memulai simulasi penuh enkripsi–dekripsi RSA edukatif dengan memilih pesan uji m yang valid di dalam domain ℤ<sub>n</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan memvalidasi residu pesan uji m agar memenuhi syarat 0 ≤ m &lt; n dan terhindar dari titik tetap trivial.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan batas 0 ≤ m &lt; n; • penghindaran nilai trivial 0, 1, dan n − 1 dalam uji fungsi; • pencatatan status unit atau bukan unit dari m.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemilihan residu pesan m pada simulasi RSA edukatif menuntut 0 ≤ m &lt; n; untuk keperluan demonstrasi yang informatif dipilih m ∉ {0, 1, n − 1} agar ciphertext c tidak identik dengan m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan modulus n dari pasangan kunci yang dipakai. 2) Pilih bilangan bulat m dengan 2 ≤ m ≤ n − 2. 3) Catat nilai gcd(m, n) untuk mengetahui apakah m termasuk unit atau bukan unit.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk kunci (n, e, d) = (299, 5, 53), dipilih m = 42 (2 ≤ 42 ≤ 297, gcd(42, 299) = 1). Jika keliru memilih m = 310, nilainya melampaui 299 sehingga harus ditolak atau dipecah. Latihan: periksa apakah m = 298 cocok sebagai contoh uji non-trivial pada n = 299, e = 5. Kunci: tidak cocok karena 298 ≡ −1 (mod 299) menghasilkan c = 298<sup>5</sup> mod 299 = 298 (titik tetap).</p>
<h4>Batas Cakupan</h4>
  <p>Konversi teks ASCII atau UTF-8 ke bilangan bulat m dibahas terpisah pada Bab 13 (Representasi pesan).</p>
<h4>Keterkaitan</h4>
  <p>Memulai rangkaian simulasi Bab 9; nilai m diteruskan ke Subbab 9.B (Pangkat publik). Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>B. Pangkat publik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjalankan operasi perpangkatan publik c = m<sup>e</sup> mod n secara eksplisit memakai algoritma kuadrat-dan-kali dari Bab 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung m<sup>e</sup> mod n menggunakan kunci publik (n, e) dan mencatat langkah reduksinya.</p>
<h4>Poin bahasan</h4>
  <p>• Penerapan fungsi publik E(m) = m<sup>e</sup> mod n; • penggunaan hanya komponen publik (n, e); • independensi proses enkripsi dari faktor p, q, maupun d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Operasi pangkat publik memetakan residu m ∈ ℤ<sub>n</sub> menjadi c = m<sup>e</sup> mod n hanya dengan bermodalkan pasangan kunci publik (n, e).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah eksponen publik e ke bentuk biner. 2) Jalankan kuadrat-dan-kali pada basis m modulo n. 3) Catat hasil antara sebelum membentuk keluaran akhir.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan kunci (n, e) = (299, 5) dengan m = 42: e = 5 = 101<sub>2</sub>. Langkah: 42<sup>2</sup> = 1764 ≡ 269 (mod 299); kuadrat lagi 269<sup>2</sup> = 72361 ≡ 3 (mod 299); kali 42 → 126 ≡ 126 (mod 299). Latihan: hitung pangkat publik untuk (n, e) = (323, 5) dan m = 12. Kunci: 12<sup>5</sup> mod 323 = 122.</p>
<h4>Batas Cakupan</h4>
  <p>Pengirim hanya membutuhkan (n, e); pengetahuan tentang d atau faktorisasi n tidak pernah dipakai pada tahap ini.</p>
<h4>Keterkaitan</h4>
  <p>Menerima m dari Subbab 9.A dan algoritma dari Bab 8; menghasilkan residu teks sandi pada Subbab 9.C. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>C. Residu teks sandi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa bentuk kanonik dan sifat residu teks sandi (ciphertext) c yang dikirimkan melalui saluran publik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi bahwa keluaran c berada pada ℤ<sub>n</sub> dan menjelaskan mengapa c tidak boleh direduksi atau dipotong bitnya.</p>
<h4>Poin bahasan</h4>
  <p>• Rentang sah teks sandi 0 ≤ c &lt; n; • ketiadaan informasi tambahan selain c di saluran publik pada RSA mentah; • keutuhan c untuk dekripsi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Residu teks sandi c = m<sup>e</sup> mod n adalah elemen tunggal dalam ℤ<sub>n</sub> = {0, 1, …, n − 1} yang mewakili hasil transformasi publik atas pesan m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan 0 ≤ c &lt; n. 2) Jangan memotong digit/bit nol di depan maupun mengubah nilai c saat transmisi. 3) Teruskan c utuh ke pemegang kunci privat.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari Subbab 9.B diperoleh teks sandi c = 126 ∈ [0, 298]. Jika selama transmisi satu digit berubah (misalnya menjadi 127), hasil dekripsi berubah total menjadi 4 alih-alih 42. Latihan: periksa apakah c = 350 merupakan residu teks sandi yang sah untuk n = 323. Kunci: tidak sah karena 350 ≥ 323.</p>
<h4>Batas Cakupan</h4>
  <p>Pembungkusan ciphertext menjadi string oktet panjang tetap (I2OSP) sesuai standar RFC 8017 dibahas pada Bab 13–14.</p>
<h4>Keterkaitan</h4>
  <p>Menyambung Subbab 9.B; menjadi masukan bagi Subbab 9.D (Pangkat privat). Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>D. Pangkat privat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjalankan operasi dekripsi m' = c<sup>d</sup> mod n oleh pemilik kunci privat (n, d) untuk memulihkan pesan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung c<sup>d</sup> mod n menggunakan kuadrat-dan-kali pada eksponen privat d yang lebih besar.</p>
<h4>Poin bahasan</h4>
  <p>• Penerapan fungsi privat D(c) = c<sup>d</sup> mod n; • ekspansi biner eksponen d; • kerahasiaan mutlak proses dekripsi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Operasi pangkat privat memetakan residu teks sandi c ∈ ℤ<sub>n</sub> kembali menjadi m' = c<sup>d</sup> mod n menggunakan eksponen privat d yang hanya diketahui penerima.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah eksponen privat d ke representasi biner. 2) Jalankan kuadrat-dan-kali pada basis c modulo n. 3) Simpan hasil akhir sebagai m' ∈ [0, n − 1].</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, d) = (299, 53) dan c = 126: d = 53 = 110101<sub>2</sub>. Menjalankan kuadrat-dan-kali menghasilkan m' = 126<sup>53</sup> mod 299 = 42. Latihan: hitung m' untuk (n, d) = (323, 173) dari c = 122 (hasil latihan Subbab 9.B). Kunci: m' = 12.</p>
<h4>Batas Cakupan</h4>
  <p>Percepatan dekripsi memakai CRT (menghitung c<sup>d<sub>p</sub></sup> mod p dan c<sup>d<sub>q</sub></sup> mod q lalu digabung via Garner) telah dibahas di Bab 4 dan Bab 7.D.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 9.C; mengantar ke tahap akhir verifikasi di Subbab 9.E. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
<details>
<summary><h3>E. Perbandingan m' dan m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menutup siklus simulasi enkripsi–dekripsi dengan membandingkan hasil pemulihan m' terhadap pesan awal m beserta prosedur pelacakan bila terjadi ketidaksesuaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kesamaan m' == m dan mendiagnosis penyebab kegagalan apabila m' ≠ m.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan kesamaan m' == m; • daftar periksa kesalahan (n keliru, gcd(e, φ) ≠ 1, kesalahan hitung ed mod φ, atau m ≥ n); • batas kesimpulan dari simulasi berhasil.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Siklus simulasi RSA edukatif dinyatakan berhasil apabila residu terdekripsi m' = (m<sup>e</sup> mod n)<sup>d</sup> mod n tepat sama dengan residu asal m ∈ [0, n − 1].</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan m' terhadap m secara eksak. 2) Jika m' ≠ m, periksa secara berurutan: apakah 0 ≤ m &lt; n, apakah ed ≡ 1 (mod φ(n)), dan apakah ada kesalahan reduksi pada kuadrat-dan-kali. 3) Catat bahwa m' == m membuktikan kebenaran fungsional, bukan keamanan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 9 (n = 299, e = 5, d = 53), m = 42 menghasilkan c = 126 dan m' = 42, sehingga m' == m terpenuhi. Sebaliknya jika dekripsi keliru memakai d = 51, diperoleh 53 ≠ 42. Latihan: simulasikan penuh untuk (n, e, d) = (391, 3, 235) dan m = 100. Kunci: c = 213, m' = 100 == 100.</p>
<h4>Batas Cakupan</h4>
  <p>Keberhasilan m' == m pada kunci edukatif tidak menyiratkan keamanan terhadap penyadapan; aspek keamanan mulai dibedah pada Bab 10 hingga Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 9; menjadi transisi dari kebenaran fungsional menuju analisis keamanan di Bab 10. Sumber: Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 3.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pemfaktoran dan perolehan kunci privat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan jalur serangan dari pemfaktoran modulus n menuju perolehan φ(n) dan d, sekaligus memisahkan secara jernih apa yang ekuivalen dengan pemfaktoran dan apa yang tidak.</p>
<details>
<summary><h3>A. Faktor menjadi totien</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan langkah pertama serangan pemfaktoran: begitu p dan q ditemukan dari n, nilai rahasia φ(n) langsung terhitung dalam waktu konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung φ(n) seketika setelah faktor prima p dan q dari modulus publik n berhasil ditemukan.</p>
<h4>Poin bahasan</h4>
  <p>• Penyerahan faktor (p, q) → φ(n) = (p − 1)(q − 1); • hilangnya kerahasiaan totien pasca-pemfaktoran; • sifat satu arah perkalian vs pemfaktoran.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Apabila penyerang berhasil memfaktorkan modulus publik n menjadi p × q, maka nilai fungsi totien Euler segera diperoleh melalui satu perkalian: φ(n) = (p − 1)(q − 1).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Terima faktor prima p dan q hasil pemfaktoran n. 2) Hitung p − 1 dan q − 1. 3) Kalikan keduanya untuk memperoleh φ(n) tanpa memerlukan informasi tambahan dari pemilik kunci.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika penyerang memfaktorkan modulus publik n = 667 menjadi 23 × 29, ia seketika menghitung φ(667) = 22 × 28 = 616. Latihan: modulus publik n = 713 berhasil difaktorkan menjadi 23 × 31; tentukan φ(713) yang jatuh ke tangan penyerang. Kunci: 22 × 30 = 660.</p>
<h4>Batas Cakupan</h4>
  <p>Algoritma pemfaktoran itu sendiri (seperti Pollard rho, saringan kuadrat, atau GNFS) dibahas pada buku kriptanalisis dan tidak diuraikan langkahnya di sini.</p>
<h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan analisis ancaman; diteruskan langsung ke Subbab 10.B. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; Bab 9; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2.</p>
</details>
<details>
<summary><h3>B. Totien menjadi invers</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan arah sebaliknya: mengetahui φ(n) dan n sudah cukup untuk memfaktorkan n secara deterministik lewat persamaan kuadrat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kembali faktor prima p dan q dari pasangan (n, φ(n)) menggunakan rumus akar persamaan kuadrat.</p>
<h4>Poin bahasan</h4>
  <p>• Relasi p + q = n − φ(n) + 1 dan p·q = n; • pembentukan persamaan kuadrat t<sup>2</sup> − (p + q)t + n = 0; • bukti kesetaraan komputasional antara mencari φ(n) dan memfaktorkan n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Diketahui n = pq dan φ(n) = (p − 1)(q − 1), jumlah kedua faktor prima adalah s = p + q = n − φ(n) + 1, sehingga p dan q merupakan akar-akar dari t<sup>2</sup> − s·t + n = 0.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung s = n − φ(n) + 1. 2) Hitung diskriminan Δ = s<sup>2</sup> − 4n. 3) Hitung p = (s − √Δ)/2 dan q = (s + √Δ)/2.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Diketahui n = 437 dan bocorannya φ(437) = 396. Maka s = 437 − 396 + 1 = 42, Δ = 42<sup>2</sup> − 4×437 = 1764 − 1748 = 16, √Δ = 4, sehingga p = (42 − 4)/2 = 19 dan q = (42 + 4)/2 = 23. Latihan: pulihkan p dan q dari n = 551 dan φ(551) = 504. Kunci: s = 551 − 504 + 1 = 48, Δ = 2304 − 2204 = 100 (√Δ = 10), sehingga p = 19, q = 29.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pemulihan faktor dari (n, φ(n)); pemulihan faktor dari (n, e, d) melalui algoritma acak kelipatan ed − 1 disinggung batasnya di Subbab 10.E.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 10.A menjadi kesetaraan dua arah antara faktorisasi dan φ(n); mengantar ke Subbab 10.C. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; Bab 9; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2.</p>
</details>
<details>
<summary><h3>C. Euklides Diperluas setelah pemfaktoran n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendemonstrasikan bagaimana penyerang melengkapi serangan pemfaktoran dengan menjalankan Euklides Diperluas untuk merebut eksponen privat d.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi kunci privat d secara penuh dari kunci publik (n, e) setelah n berhasil difaktorkan.</p>
<h4>Poin bahasan</h4>
  <p>• Rantai lengkap (n, e) + faktorisasi → φ(n) → d; • penggunaan ulang algoritma Euklides Diperluas pada (e, φ(n)); • verifikasi kunci curian dengan dekripsi uji.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Setelah φ(n) diperoleh dari pemfaktoran n, eksponen privat d dihitung dalam waktu polinomial menggunakan algoritma Euklides Diperluas untuk menyelesaikan e·d ≡ 1 (mod φ(n)).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil eksponen publik e dan nilai φ(n) hasil Subbab 10.A. 2) Jalankan Euklides Diperluas pada (e, φ(n)) untuk memperoleh d = e<sup>−1</sup> mod φ(n). 3) Uji kunci hasil rekonstruksi pada sembarang pasangan (m, c = m<sup>e</sup> mod n).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Penyerang menyadap kunci publik (n, e) = (899, 11) dan teks sandi c = 671. Setelah memfaktorkan 899 = 29 × 31, ia memperoleh φ(899) = 28 × 30 = 840, lalu menghitung d = 11<sup>−1</sup> mod 840 = 611. Dekripsi memberi m = 100. Latihan: rekonstruksi d dari kunci publik (n, e) = (1147, 7) setelah memfaktorkan 1147 = 31 × 37. Kunci: φ = 30 × 36 = 1080, d = 463.</p>
<h4>Batas Cakupan</h4>
  <p>Prosedur ini mengasumsikan pemfaktoran n telah selesai dilakukan di luar lingkup algoritma Euklides.</p>
<h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 5.B dan 10.A; berlanjut ke analisis logika implikasi pada Subbab 10.D. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; Bab 9; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2.</p>
</details>
<details>
<summary><h3>D. Arah implikasi pemfaktoran</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan dengan tegas arah implikasi logis: mudah memfaktorkan n berarti mudah memecahkan RSA, namun kebalikannya belum tentu terbukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan arah implikasi reduksi keamanan RSA terhadap masalah pemfaktoran bilangan bulat secara tepat.</p>
<h4>Poin bahasan</h4>
  <p>• Implikasi (Pemfaktoran mudah) ⇒ (Pemecahan RSA mudah); • kontrapositif (RSA aman) ⇒ (Pemfaktoran sulit); • status terbuka arah sebaliknya (RSA → Pemfaktoran).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam logika keamanan komputasional, kesulitan memecahkan fungsi RSA menyiratkan kesulitan memfaktorkan modulus n (kontrapositif dari fakta bahwa pemfaktoran membongkar d), sedangkan implikasi sebaliknya masih merupakan pertanyaan terbuka.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan proposisi A: 'Memfaktorkan n mudah' dan proposisi B: 'Menghitung d atau membalikkan m<sup>e</sup> mod n mudah'. 2) Catat bukti konstruktif untuk A ⇒ B (Subbab 10.A–10.C). 3) Tandai bahwa B ⇒ A untuk pembalikan m<sup>e</sup> mod n tanpa membocorkan d belum memiliki bukti reduksi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika suatu algoritma mampu menemukan faktor (23, 31) dari n = 713, maka algoritma itu otomatis menyelesaikan dekripsi c<sup>d</sup> mod 713. Namun, andaikan ada orakel ajaib yang hanya mengembalikan m dari c = m<sup>7</sup> mod 713 tanpa membocorkan d = 283, kita belum memiliki bukti umum bahwa orakel tersebut pasti bisa memfaktorkan 713 (berbeda dengan orakel yang membocorkan d). Latihan: nyatakan kontrapositif dari implikasi 'Jika pemfaktoran n mudah, maka menghitung φ(n) mudah'. Kunci: 'Jika menghitung φ(n) sulit, maka pemfaktoran n sulit'.</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan formal model serangan dan reduksi probabilistik diperdalam lebih lanjut pada Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Menganalisis implikasi dari Subbab 10.A–10.C; diperjelas batas ekuivalensinya di Subbab 10.E. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; Bab 9; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2.</p>
</details>
<details>
<summary><h3>E. Batas klaim ekuivalensi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mencegah penyederhanaan keliru yang menyamakan pemecahan RSA secara umum dengan pemfaktoran bilangan bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua masalah yang memang ekuivalen dengan pemfaktoran (mencari φ(n) dan mencari d) dari masalah RSA (membalikkan m<sup>e</sup> mod n).</p>
<h4>Poin bahasan</h4>
  <p>• Ekuivalensi (Pemfaktoran n ≡ mencari φ(n) ≡ mencari d); • perbedaan Masalah RSA (RSAP) dengan masalah pemfaktoran; • hasil teoretis terkait keterpisahan aljabar (mis. Boneh–Venkatesan).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Menemukan φ(n) maupun menemukan pasangan eksponen privat d terbukti ekuivalen secara waktu polinomial acak dengan memfaktorkan n, tetapi membalikkan satu teks sandi m<sup>e</sup> mod n (Masalah RSA) belum terbukti ekuivalen dengan memfaktorkan n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan tiga masalah yang setara: memfaktorkan n, menghitung φ(n), dan menghitung d dari (n, e). 2) Pisahkan Masalah RSA: diberikan (n, e, c), temukan m sehingga m<sup>e</sup> ≡ c (mod n). 3) Hindari klaim berlebihan bahwa 'keamanan RSA terbukti setara 100% dengan pemfaktoran'.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e, d) = (143, 7, 103), mengetahui ed − 1 = 720 = 2<sup>4</sup> × 45 memungkinkan algoritma acak menguji akar tak-trivial dari 1 mod 143 (misalnya 12<sup>45</sup> mod 143 = 12, yang kuadratnya 12<sup>2</sup> ≡ 1 (mod 143) sedangkan 12 ≢ ±1 (mod 143), sehingga gcd(12 − 1, 143) = 11 dan gcd(12 + 1, 143) = 13 langsung memfaktorkan 143). Sebaliknya, hanya mengetahui satu pasang (m = 2, c = 128) belum membongkar 11 dan 13. Latihan: sebutkan dua besaran kunci yang ekuivalen komputasional dengan memfaktorkan n. Kunci: φ(n) dan eksponen privat d.</p>
<h4>Batas Cakupan</h4>
  <p>Bukti probabilistik lengkap algoritma pemfaktoran dari ed − 1 dengan peluang sukses minimal 1/2 per iterasi dirujuk ke buku Katz &amp; Lindell Bab 9.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 10; mempersiapkan pembaca untuk melihat kelemahan struktural RSA mentah pada Bab 11 dan Bab 12. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; Bab 9; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: RSA mentah bersifat deterministik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sifat deterministik RSA mentah, membuktikan kegagalannya dalam permainan IND-CPA, serta membatasinya secara tegas sebagai model pedagogis dan primitif aljabar.</p>
<details>
<summary><h3>A. Fungsi teks sandi mentah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini meninjau kembali pemetaan E<sub>raw</sub>(m) = m<sup>e</sup> mod n sebagai fungsi deterministik murni tanpa parameter acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan RSA mentah sebagai fungsi matematika deterministik berdomain ℤ<sub>n</sub> dan menjelaskan konsekuensinya pada ruang teks sandi.</p>
<h4>Poin bahasan</h4>
  <p>• Definisi fungsi f(m) = m<sup>e</sup> mod n; • tidak adanya masukan benih acak (salt/seed); • pemetaan satu-ke-satu tanpa ekspansi ukuran blok.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fungsi teks sandi RSA mentah didefinisikan sebagai pemetaan deterministik E<sub>raw</sub> : ℤ<sub>n</sub> → ℤ<sub>n</sub> dengan E<sub>raw</sub>(m) = m<sup>e</sup> mod n yang hanya bergantung pada kunci publik (n, e) dan residu m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa tanda tangan fungsi E<sub>raw</sub>(n, e, m): tidak terdapat parameter keacakan r. 2) Evaluasi nilai m<sup>e</sup> mod n. 3) Amati bahwa himpunan keluaran memiliki ukuran sama persis dengan himpunan masukan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e) = (221, 5), masukan m = 10 selalu dipetakan ke 10<sup>5</sup> mod 221 = 108, sedangkan m = 11 dipetakan ke 11<sup>5</sup> mod 221 = 163. Latihan: evaluasi E<sub>raw</sub>(187, 7, 15). Kunci: 15<sup>7</sup> mod 187 = 93.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menetapkan definisi fungsi mentah; sifat pengulangan keluaran dan perbandingan dengan OAEP dibahas pada Subbab 11.B–11.D.</p>
<h4>Keterkaitan</h4>
  <p>Mengambil kembali definisi Subbab 1.E untuk diaudit dari sisi keamanan; berlanjut ke Subbab 11.B. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>B. Masukan sama dan keluaran sama</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan keruntuhan kerahasiaan semantik pada RSA mentah akibat pengiriman pesan identik yang selalu menghasilkan teks sandi identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana penyadap pasif mendeteksi kesamaan pesan maupun menebak pesan dari ruang teks terang kecil pada RSA mentah.</p>
<h4>Poin bahasan</h4>
  <p>• Kebocoran kesamaan pesan (c<sub>1</sub> = c<sub>2</sub> ⇔ m<sub>1</sub> = m<sub>2</sub>); • serangan uji coba langsung (dictionary attack) pada domain pesan terbatas; • kegagalan uji ketakterbedakan CPA.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Karena E<sub>raw</sub> bersifat deterministik dan injektif pada ℤ<sub>n</sub>, dua enkripsi atas pesan yang sama selalu menghasilkan teks sandi identik: m<sub>1</sub> = m<sub>2</sub> ⇒ E<sub>raw</sub>(m<sub>1</sub>) = E<sub>raw</sub>(m<sub>2</sub>).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan pesan hanya berasal dari himpunan kecil (misalnya 'YA' = 10 atau 'TIDAK' = 20). 2) Penyerang menghitung E<sub>raw</sub>(10) dan E<sub>raw</sub>(20) memakai kunci publik (n, e). 3) Penyerang membandingkan teks sandi sadapan c dengan daftar hasil tersebut untuk menebak pesan tanpa kunci privat.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada kunci publik (n, e) = (323, 5), pesan rahasia hanya mungkin m ∈ {10 ('SETUJU'), 20 ('TOLAK')}. Penyerang menyadap c = 39. Tanpa mengetahui d = 173, penyerang cukup menghitung 10<sup>5</sup> mod 323 = 193 dan 20<sup>5</sup> mod 323 = 39, lalu langsung tahu pesannya 'TOLAK'. Latihan: jika sadapan pada (n, e) = (247, 5) bernilai c = 105 dan kandidat pesan adalah m ∈ {12, 14}, tentukan pesan aslinya. Kunci: 12<sup>5</sup> mod 247 = 103, 14<sup>5</sup> mod 247 = 105, jadi pesannya 14.</p>
<h4>Batas Cakupan</h4>
  <p>Serangan eksponen kecil e = 3 pada pesan m &lt; n<sup>1/3</sup> (akar kubik langsung) adalah kelemahan lain dari RSA mentah tanpa bantalan yang sejalan dengan bab ini.</p>
<h4>Keterkaitan</h4>
  <p>Menurunkan konsekuensi langsung dari Subbab 11.A; mengarah ke diagnosis akar masalah di Subbab 11.C. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>C. Ketiadaan keacakan pada pemetaan mentah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan secara formal mengapa skema enkripsi kunci publik yang aman terhadap serangan teks terang terpilih (IND-CPA) mustahil bersifat deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap skema enkripsi kunci publik deterministik pasti gagal dalam permainan keamanan IND-CPA.</p>
<h4>Poin bahasan</h4>
  <p>• Definisi skema enkripsi probabilistik; • strategi penyerang dalam permainan IND-CPA melawan skema deterministik; • kebutuhan injeksi bit acak sebelum perpangkatan.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam model kunci publik, penyerang selalu memiliki akses ke algoritma enkripsi E<sub>pk</sub>. Jika E<sub>pk</sub> deterministik, penyerang dalam permainan IND-CPA cukup meminta enkripsi m<sub>0</sub> atau m<sub>1</sub>, lalu mengenkripsi sendiri m<sub>0</sub> untuk membandingkan hasilnya.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Penyerang memilih dua pesan berbeda m<sub>0</sub> ≠ m<sub>1</sub>. 2) Penantang mengembalikan c<sup>*</sup> = E<sub>pk</sub>(m<sub>b</sub>) untuk b ∈ {0, 1}. 3) Penyerang menghitung c<sub>0</sub> = E<sub>pk</sub>(m<sub>0</sub>); jika c<sup>*</sup> == c<sub>0</sub> maka ia menebak b = 0, jika tidak b = 1, dengan peluang benar 100%.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e) = (299, 5), penyerang memilih m<sub>0</sub> = 33 dan m<sub>1</sub> = 77. Penantang mengembalikan c<sup>*</sup> = 246. Penyerang menghitung 33<sup>5</sup> mod 299 = 180 ≠ c<sup>*</sup>, sehingga langsung memenangkan permainan dengan keyakinan 100%. Latihan: berapa peluang menang penyerang dalam permainan IND-CPA terhadap skema enkripsi kunci publik deterministik? Kunci: 1 (100%), jauh melampaui batas acak 1/2.</p>
<h4>Batas Cakupan</h4>
  <p>Konstruksi formal generator bilangan acak kriptografis (CSPRNG) tidak dibahas di buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Menjelaskan akar teoretis Subbab 11.B; menjadi jembatan menuju pengenalan OAEP pada Subbab 11.D dan Bab 14. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>D. Batas perbandingan dengan OAEP</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memposisikan perbandingan antara RSA mentah dan RSA-OAEP secara jujur: menunjukkan peran keacakan pada OAEP tanpa mengklaim rincian teknis penuh sebelum Bab 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan tingkat konseptual antara pemetaan deterministik m<sup>e</sup> mod n dengan enkripsi berbantalan acak OAEP.</p>
<h4>Poin bahasan</h4>
  <p>• Keacakan r pada setiap eksekusi OAEP; • hasil dua ciphertext berbeda untuk pesan identik; • pemisahan tahap ini dari spesifikasi bit-level RFC 8017 di Bab 14.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari RSA mentah yang langsung memangkatkan m, skema RSA-OAEP terlebih dahulu mencampurkan pesan m dengan benih acak r melalui fungsi hash dan operasi XOR sebelum dipangkatkan dengan e modulo n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan masukan: RSA mentah hanya memakai m, sedangkan OAEP memakai (m, r<sub>acak</sub>). 2) Bandingkan keluaran: pesan m sama menghasilkan dua ciphertext berbeda pada dua panggilan OAEP. 3) Tunda detail jaringan Feistel MGF1 ke Bab 14.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika pesan m = 42 dienkripsi dua kali dengan RSA mentah pada (187, 7), kedua hasilnya sama-sama 15. Dalam model OAEP (secara konseptual), dua pemanggilan memakai benih acak berbeda r<sub>1</sub> ≠ r<sub>2</sub> sehingga menghasilkan dua wakil integer berbeda y<sub>1</sub> ≠ y<sub>2</sub> sebelum dipangkatkan e, dan menghasilkan dua ciphertext berbeda pula. Latihan: mengapa enkripsi dua kali pesan identik di RSA-OAEP menghasilkan ciphertext berbeda? Kunci: karena setiap pemanggilan membangkitkan benih acak baru r.</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan di sini bersifat pembandingan konseptual; rumus pengodean EME-OAEP dan batas panjang pesan k − 2·hLen − 2 ditempatkan pada Bab 14.</p>
<h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 11.C dengan Bab 14 (OAEP sebagai skema enkripsi). Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
<details>
<summary><h3>E. Contoh buku teks bukan skema produksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan pagar pengaman rekayasa agar contoh numerik RSA mentah dalam buku teks tidak pernah disalin langsung menjadi kode enkripsi aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa alasan mengapa RSA mentah ditolak dalam standar protokol modern.</p>
<h4>Poin bahasan</h4>
  <p>• Tiga cacat utama RSA mentah (deterministik, multiplikatif, rentan pesan kecil); • fungsi pedagogis contoh buku teks; • keharusan memakai skema terstandar (OAEP untuk enkripsi, PSS untuk tanda tangan).</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSA buku teks m<sup>e</sup> mod n hanyalah primitif matematika (RSAEP/RSADP), bukan skema enkripsi yang aman untuk produksi karena gagal memenuhi keamanan semantik dan rentan terhadap manipulasi aljabar teks sandi.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Audit setiap implementasi yang langsung memanggil pow(m, e, n) tanpa bantalan. 2) Tandai sebagai tidak layak produksi untuk enkripsi pesan maupun tanda tangan. 3) Arahkan ke skema standar RFC 8017 (RSAES-OAEP atau RSASSA-PSS) atau enkripsi hibrida.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Sebuah aplikasi yang mengenkripsi kunci simetris pendek K = 5 memakai (n, e) = (437, 5) menghasilkan c = 5<sup>5</sup> mod 437 = 3125 mod 437 = 66; pada modulus besar n (mis. 2048 bit), 5<sup>5</sup> = 3125 &lt; n sehingga penyerang cukup mengambil akar pangkat 5 bilangan bulat <sup>5</sup>√3125 = 5 tanpa perlu memfaktorkan n! Latihan: jika e = 3, m = 4, dan n = 1147, mengapa c = 4<sup>3</sup> = 64 mudah dibongkar meski n tidak difaktorkan? Kunci: karena 64 &lt; 1147, reduksi modulo tidak terjadi dan <sup>3</sup>√64 = 4.</p>
<h4>Batas Cakupan</h4>
  <p>Mekanisme enkripsi hibrida (membungkus kunci AES/ChaCha20 dengan RSA-OAEP) hanya disebut sebagai rujukan praktik standar, bukan dibangun di buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan penegasan batas; berlanjut ke cacat aljabar kedua RSA mentah di Bab 12. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Multiplikativitas RSA mentah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat homomorfisma perkalian pada RSA mentah, mendemonstrasikan serangan manipulasi teks sandi, dan menjelaskan bagaimana pengodean terstruktur mematahkannya.</p>
<details>
<summary><h3>A. Homomorfisme perkalian mentah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan bahwa fungsi enkripsi RSA mentah merupakan homomorfisma perkalian pada ℤ<sub>n</sub> sehingga bersifat lunak (malleable) terhadap manipulasi penyerang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan identitas E<sub>raw</sub>(m<sub>1</sub> · m<sub>2</sub> mod n) = E<sub>raw</sub>(m<sub>1</sub>) · E<sub>raw</sub>(m<sub>2</sub>) mod n.</p>
<h4>Poin bahasan</h4>
  <p>• Definisi homomorfisma perkalian; • bukti aljabar melalui hukum eksponen (m<sub>1</sub>·m<sub>2</sub>)<sup>e</sup> = m<sub>1</sub><sup>e</sup>·m<sub>2</sub><sup>e</sup>; • implikasi kelunakan (malleability) teks sandi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSA mentah memenuhi sifat homomorfisma perkalian: untuk setiap m<sub>1</sub>, m<sub>2</sub> ∈ ℤ<sub>n</sub>, berlaku E<sub>raw</sub>(m<sub>1</sub> · m<sub>2</sub> mod n) ≡ E<sub>raw</sub>(m<sub>1</sub>) · E<sub>raw</sub>(m<sub>2</sub>) (mod n).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil dua residu m<sub>1</sub>, m<sub>2</sub> ∈ ℤ<sub>n</sub>. 2) Hitung E<sub>raw</sub>(m<sub>1</sub>·m<sub>2</sub> mod n) = (m<sub>1</sub>·m<sub>2</sub>)<sup>e</sup> mod n. 3) Uraikan menjadi (m<sub>1</sub><sup>e</sup> mod n)(m<sub>2</sub><sup>e</sup> mod n) mod n = E<sub>raw</sub>(m<sub>1</sub>)·E<sub>raw</sub>(m<sub>2</sub>) mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e) = (143, 7), ambil m<sub>1</sub> = 3 dan m<sub>2</sub> = 5 sehingga m<sub>1</sub>·m<sub>2</sub> = 15. Dihitung terpisah: E(3) = 3<sup>7</sup> mod 143 = 42 dan E(5) = 5<sup>7</sup> mod 143 = 47. Hasil kalinya: (42 × 47) mod 143 = 115, tepat sama dengan E(15) = 15<sup>7</sup> mod 143 = 115. Latihan: verifikasi sifat homomorfisma untuk (n, e) = (187, 7) dengan m<sub>1</sub> = 4, m<sub>2</sub> = 6. Kunci: E(4)=115, E(6)=184, produk mod 187 = 29 == E(24).</p>
<h4>Batas Cakupan</h4>
  <p>Pemanfaatan sifat homomorfik pada komputasi rahasia atau pemungutan suara elektronik berada di luar ruang lingkup buku ini; fokus di sini ialah risiko keamanannya pada RSA mentah.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan audit kelemahan RSA mentah setelah Bab 11; dampaknya dirinci pada Subbab 12.B–12.C. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>B. Produk teks sandi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana penyerang aktif dapat memodifikasi teks sandi c menjadi c' = c · k<sup>e</sup> mod n tanpa mengetahui pesan asli m maupun kunci privat d.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membentuk teks sandi modifikasi c' dari c yang hasilnya mendekripsi ke kelipatan m · k mod n.</p>
<h4>Poin bahasan</h4>
  <p>• Pengalian teks sandi dengan faktor terkendali k<sup>e</sup> mod n; • serangan teks sandi terpilih (CCA) untuk membongkar pesan; • kebutaan penyerang terhadap isi m saat memodifikasi c.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Jika penyerang menyadap c = m<sup>e</sup> mod n dan memilih faktor skala k ∈ ℤ<sub>n</sub><sup>×</sup>, ia dapat membentuk teks sandi sah c' = (c · k<sup>e</sup>) mod n yang akan didekripsi penerima menjadi (m · k) mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Sadap c = m<sup>e</sup> mod n. 2) Pilih pengali k ∈ ℤ<sub>n</sub><sup>×</sup> dan hitung c' = (c · k<sup>e</sup>) mod n memakai kunci publik (n, e). 3) Jika korban bersedia mendekripsi c' menjadi m' = m·k mod n, penyerang memulihkan m = (m' · k<sup>−1</sup>) mod n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e, d) = (221, 5, 77), pesan rahasia m = 19 dienkripsi menjadi c = 19<sup>5</sup> mod 221 = 15. Penyerang memilih k = 2, menghitung c' = (15 × 2<sup>5</sup>) mod 221 = 38. Korban mendekripsi c' menjadi 38 = 38 = 2 × 19. Penyerang membagi 38 dengan 2 dan memperoleh m = 19! Latihan: jika c = 7 pada (n, e) = (247, 5) dan penyerang mengalikan c dengan 3<sup>5</sup> mod 247, ke nilai berapakah c' terdekripsi? Kunci: (11 × 3) mod 247 = 33.</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan mekanisme blinding pada tanda tangan RSA (memakai teknik serupa oleh penanda tangan sah) tidak dibahas detail di sini.</p>
<h4>Keterkaitan</h4>
  <p>Menerapkan identitas Subbab 12.A ke skenario serangan; sisi teks terangnya dianalisis pada Subbab 12.C. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>C. Produk teks terang</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa perilaku perkalian dua teks terang m<sub>1</sub> · m<sub>2</sub> mod n serta dampak reduksi modulo n saat hasil kali melebihi n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung produk teks terang yang dihasilkan dari perkalian dua teks sandi beserta efek pembungkusan modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Pemulihan (m<sub>1</sub> · m<sub>2</sub>) mod n dari c<sub>1</sub> · c<sub>2</sub> mod n; • perbedaan hasil ketika m<sub>1</sub> · m<sub>2</sub> ≥ n; • manipulasi nilai nominal dalam pesan numerik tanpa autentikasi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Perkalian dua teks sandi c<sub>1</sub> · c<sub>2</sub> mod n selalu terdekripsi menjadi residu (m<sub>1</sub> · m<sub>2</sub>) mod n, bukan perkalian bilangan bulat biasa m<sub>1</sub> · m<sub>2</sub> apabila m<sub>1</sub> · m<sub>2</sub> ≥ n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung m<sub>12</sub> = (m<sub>1</sub> × m<sub>2</sub>) mod n. 2) Verifikasi bahwa (c<sub>1</sub> × c<sub>2</sub>)<sup>d</sup> mod n == m<sub>12</sub>. 3) Amati pergeseran nilai ketika m<sub>1</sub> × m<sub>2</sub> melampaui modulus n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e, d) = (299, 5, 53), ambil m<sub>1</sub> = 20 dan m<sub>2</sub> = 18 sehingga m<sub>1</sub>·m<sub>2</sub> = 360 ≥ 299, yang tereduksi menjadi 360 mod 299 = 61. Teks sandi c<sub>1</sub> = 102 dan c<sub>2</sub> = 187 bila dikalikan memberi c<sub>prod</sub> = 237, yang saat didekripsi menghasilkan 61 == 61. Latihan: pada n = 323, jika m<sub>1</sub> = 25 dan m<sub>2</sub> = 15, nilai apa yang dihasilkan oleh dekripsi (c<sub>1</sub>·c<sub>2</sub>) mod 323? Kunci: (25 × 15) mod 323 = 375 mod 323 = 52.</p>
<h4>Batas Cakupan</h4>
  <p>Serangan pemalsuan tanda tangan eksistensial melalui perkalian dua tanda tangan sah (s<sub>1</sub>·s<sub>2</sub> mod n) diperdalam pada Bab 15.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 12.B; memerlukan ketelitian reduksi modulo n seperti dibahas di Subbab 12.D. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan modulo n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan protokol verifikasi numerik untuk memastikan setiap klaim multiplikativitas diperiksa dengan reduksi modulo n yang tepat pada kedua sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit kebenaran identitas multiplikatif dengan memeriksa reduksi modulo n sebelum dan sesudah perpangkatan.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan sisi kiri (m<sub>1</sub>·m<sub>2</sub> mod n)<sup>e</sup> mod n; • pemeriksaan sisi kanan (c<sub>1</sub>·c<sub>2</sub>) mod n; • deteksi kesalahan lupa reduksi modulo n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam mengaudit identitas multiplikatif RSA mentah, kedua sisi wajib direduksi modulo n secara konsisten: ((m<sub>1</sub>·m<sub>2</sub>) mod n)<sup>e</sup> mod n == ((m<sub>1</sub><sup>e</sup> mod n)·(m<sub>2</sub><sup>e</sup> mod n)) mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung LHS = pow((m1 * m2) % n, e, n). 2) Hitung c1 = pow(m1, e, n), c2 = pow(m2, e, n), dan RHS = (c1 * c2) % n. 3) Pastikan LHS == RHS dan keduanya berada dalam [0, n − 1].</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (n, e) = (391, 3), m<sub>1</sub> = 15, m<sub>2</sub> = 30: m<sub>1</sub>·m<sub>2</sub> = 450 ≡ 59 (mod 391), dan 59<sup>3</sup> mod 391 = 104. Di sisi kanan, c<sub>1</sub> = 247 dan c<sub>2</sub> = 21, hasil kalinya (247 × 21) mod 391 = 104, cocok persis! Latihan: audit kesamaan kedua sisi untuk (n, e) = (143, 7), m<sub>1</sub> = 12, m<sub>2</sub> = 13. Kunci: (12×13) mod 143 = 13, 13<sup>7</sup> mod 143 = 117; c<sub>1</sub>=12, c<sub>2</sub>=117, produk mod 143 = 117.</p>
<h4>Batas Cakupan</h4>
  <p>Kesalahan lupa mereduksi hasil kali c<sub>1</sub>·c<sub>2</sub> oleh n sering muncul pada skrip uji tanpa pembungkus aritmetika modular.</p>
<h4>Keterkaitan</h4>
  <p>Mengunci ketepatan hitungan Subbab 12.A–12.C; dilanjutkan dengan cara pengodean mematahkan sifat ini di Subbab 12.E. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>E. Perbandingan dengan pengodean acak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa penerapan pengodean acak berstruktur (seperti OAEP) menghancurkan struktur homomorfik perkalian yang berbahaya pada RSA mentah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan aljabar mengapa produk dua ciphertext berbantalan tidak lagi terdekripsi menjadi produk dua pesan asalnya.</p>
<h4>Poin bahasan</h4>
  <p>• Kehancuran struktur perkalian akibat bantalan non-linear; • penolakan dekripsi atas ciphertext hasil manipulasi (IND-CCA2); • peran verifikasi integritas padding saat dekripsi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Ketika pesan m terlebih dahulu dikodekan melalui transformasi acak non-linear Y = Encode(m, r) sebelum dipangkatkan e, hasil perkalian Y<sub>1</sub>·Y<sub>2</sub> mod n hampir pasti bukan merupakan hasil Encode yang valid, sehingga dekripsi menolaknya dengan galat.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Enkripsi menghasilkan c<sub>1</sub> = Y<sub>1</sub><sup>e</sup> mod n dan c<sub>2</sub> = Y<sub>2</sub><sup>e</sup> mod n. 2) Produk c<sub>1</sub>·c<sub>2</sub> mod n didekripsi menjadi Y' = Y<sub>1</sub>·Y<sub>2</sub> mod n. 3) Tahap dekode memeriksa struktur bantalan/hash pada Y' dan menolak Y' sebagai teks sandi rusak.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Misalkan skema pengodean sederhana menuntut wakil Y selalu bernilai ganjil dan diawali pola bita tetap, misalnya pada n = 437 hanya menerima Y dalam rentang [200, 219]. Jika Y<sub>1</sub> = 203 dan Y<sub>2</sub> = 205, produknya (203 × 205) mod 437 = 100 jatuh di luar rentang valid [200, 219] dan langsung ditolak dekoder! Latihan: pada n = 551 dengan syarat wakil valid Y ∈ [100, 120], apakah produk dua wakil valid Y<sub>1</sub> = 105 dan Y<sub>2</sub> = 110 menghasilkan wakil valid? Kunci: (105 × 110) mod 551 = 530, berada di luar [100, 120] sehingga ditolak.</p>
<h4>Batas Cakupan</h4>
  <p>Contoh rentang di atas hanya ilustrasi struktur penolakan; spesifikasi keamanan IND-CCA2 sejati milik OAEP memakai fungsi hash dan MGF1 yang dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 12; mengantar ke pembahasan formal representasi pesan di Bab 13 dan OAEP di Bab 14. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Representasi pesan dan domain teks terang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konversi string oktet ke residu modulo n (OS2IP/I2OSP), syarat batas rentang dan sifat injektif, pemisahan lapisan pengodean dari eksponensiasi, serta batas klaim keamanan representasi.</p>
<details>
<summary><h3>A. Pesan sebagai residu</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjembatani dunia bita (string oktet) dengan dunia bilangan bulat (residu modulo n) melalui primitif konversi baku I2OSP dan OS2IP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi string bita berurutan (big-endian) menjadi bilangan bulat nonnegatif dan mengembalikannya secara deterministik.</p>
<h4>Poin bahasan</h4>
  <p>• Primitif OS2IP (Octet String to Integer Primitive); • primitif I2OSP (Integer to Octet String Primitive); • kesepakatan urutan bita big-endian.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam standar RFC 8017, pesan berupa string oktet X = X<sub>k−1</sub> … X<sub>1</sub> X<sub>0</sub> sepanjang k oktet dipetakan menjadi bilangan bulat x = ∑<sub>i=0..k−1</sub> X<sub>i</sub> · 256<sup>i</sup> melalui OS2IP, dan dibalikkan oleh I2OSP.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Baca bita pesan dari kiri ke kanan sebagai digit basis 256 (OS2IP). 2) Pastikan panjang oktet keluaran I2OSP(x, k) selalu dipadatkan dengan nol di depan hingga tepat k oktet. 3) Tolak jika x ≥ 256<sup>k</sup>.</p>
<h4>Contoh &amp; latihan</h4>
  <p>String dua oktet [0x01, 0x2B] dikonversi oleh OS2IP menjadi 1 × 256 + 43 = 299. Sebaliknya, I2OSP(299, 2) menghasilkan [0x01, 0x2B], sedangkan I2OSP(42, 2) menghasilkan [0x00, 0x2A]. Latihan: hitung nilai integer OS2IP untuk tiga oktet [0x02, 0x00, 0x0F]. Kunci: 2 × 65536 + 0 × 256 + 15 = 131087.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas konversi oktet-ke-integer (OS2IP/I2OSP), bukan pengodean karakter UTF-8 atau kompresi data.</p>
<h4>Keterkaitan</h4>
  <p>Menghubungkan konsep residu Subbab 1.D dengan standar implementasi; diteruskan ke Subbab 13.B (Batas rentang m). Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §4; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>B. Batas rentang m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan syarat mutlak 0 ≤ m &lt; n (atau lebih ketat m &lt; 256<sup>k−1</sup> pada bantalan tertentu) agar konversi pesan ke residu bebas dari kehilangan informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas maksimum pesan dalam bit maupun oktet untuk suatu modulus RSA berukuran k oktet.</p>
<h4>Poin bahasan</h4>
  <p>• Batas matematis 0 ≤ m ≤ n − 1; • ukuran oktet modulus k = ⌈(panjang_bit(n)) / 8⌉; • alasan oktet paling atas pada skema bantalan bernilai nol atau dibatasi &lt; n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Agar representasi bilangan bulat m dapat dipulihkan tanpa ambiguitas setelah operasi modulo n, nilai m wajib memenuhi 0 ≤ m &lt; n; setiap nilai m ≥ n akan terlipat menjadi m mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan panjang oktet modulus k = ⌈log<sub>256</sub>(n + 1)⌉. 2) Pastikan representasi integer m hasil OS2IP memenuhi m &lt; n. 3) Jika pesan mentah lebih panjang daripada k oktet (atau batas skema), terapkan enkripsi hibrida atau penolakan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk modulus edukatif n = 1147 (bernilai di antara 2<sup>10</sup> = 1024 dan 2<sup>11</sup> = 2048, butuh k = 2 oktet = 16 bit), tidak semua nilai 2 oktet [0..65535] sah: hanya integer m ∈ [0, 1146] yang aman dari pelipatan modulo. Misalnya oktet [0x04, 0x7B] = 1147 terlipat menjadi 0! Latihan: untuk modulus RSA 2048-bit (k = 256 oktet) dengan bita teratas 0x80, apakah string 256 oktet yang diawali 0xFF memenuhi m &lt; n? Kunci: tidak, karena 0xFF… ≥ 0x80… sehingga m ≥ n.</p>
<h4>Batas Cakupan</h4>
  <p>Batas panjang spesifik muatan pesan pada RSAES-OAEP (k − 2·hLen − 2) dihitung pada Bab 14.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 13.A; menjadi syarat agar sifat injektif pada Subbab 13.C terpenuhi. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §4; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>C. Sifat injektif representasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan bahwa fungsi representasi Encode : RuangPesan → ℤ<sub>n</sub> harus bersifat injektif (satu-ke-satu) agar dekripsi diikuti dekode selalu mengembalikan pesan awal secara unik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menguji sifat injektif suatu aturan representasi pesan dan menemukan tabrakan pada representasi yang cacat.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat injektif: P<sub>1</sub> ≠ P<sub>2</sub> ⇒ Rep(P<sub>1</sub>) ≠ Rep(P<sub>2</sub>) dalam ℤ<sub>n</sub>; • bahaya pemangkasan nol di depan tanpa penanda panjang; • keunikan fungsi invers Decode.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Representasi pesan Rep : M → ℤ<sub>n</sub> disebut injektif apabila dua pesan berbeda P<sub>1</sub> ≠ P<sub>2</sub> selalu dipetakan ke dua residu berbeda di ℤ<sub>n</sub>, sehingga fungsi balik Decode(Rep(P)) terdefinisi tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah setiap bita nol di depan (leading zero) dapat dibedakan saat dikembalikan ke pesan asal. 2) Pastikan tidak ada dua string berbeda yang menghasilkan integer sama modulo n. 3) Sertakan penanda panjang atau panjang blok tetap k oktet.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Misalkan skema naif mengonversi string bita tanpa panjang tetap langsung via OS2IP pada n = 10000: maka pesan 1 bita [0x05] dan pesan 2 bita [0x00, 0x05] sama-sama dipetakan menjadi m = 5! Representasi ini gagal injektif karena Decode(5) ambigu. Latihan: pada n = 391, mengapa fungsi Rep(x) = x mod 391 untuk x ∈ [0, 500] tidak injektif? Kunci: Rep(10) = 10 dan Rep(401) = 401 mod 391 = 10 menghasilkan residu sama.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis injektivitas pada fungsi hash kriptografis (yang sengaja bersifat banyak-ke-satu namun tahan tabrakan) dibahas dalam konteks OAEP/PSS di Bab 14 dan 16.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 13.B; menggarisbawahi perlunya pemisahan tahap di Subbab 13.D. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §4; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>D. Pengodean terpisah dari eksponensiasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan arsitektur modular kriptografi modern yang memisahkan lapisan pengodean pesan (encoding) dari lapisan primitif matematika RSA (eksponensiasi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menggambar alur dua tahap Enkripsi = RSAEP(Encode(P)) dan Dekripsi = Decode(RSADP(c)) beserta tanggung jawab tiap lapisan.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan tanggung jawab: primitif aljabar vs skema pengodean; • keutuhan primitif RSAEP/RSADP yang tetap sama untuk berbagai skema; • kemudahan audit keamanan secara modular.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Arsitektur PKCS #1 memisahkan pemrosesan pesan menjadi dua lapisan independen: lapisan pengodean (EME untuk enkripsi, EMSA untuk tanda tangan) yang beroperasi di ruang oktet, dan lapisan primitif RSA (RSAEP/RSADP/RSASP1/RSAVP1) yang beroperasi di ℤ<sub>n</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Lapisan 1 (Pengodean): ubah pesan M menjadi blok oktet terstruktur EM sepanjang k oktet. 2) Lapisan 2 (Konversi &amp; Primitif): hitung m = OS2IP(EM), jalankan c = m<sup>e</sup> mod n, lalu C = I2OSP(c, k). 3) Balikkan urutan secara persis saat dekripsi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk modulus k = 2 oktet dengan n = 899, e = 11, d = 611: misal pengodean menghasilkan EM = [0x01, 0x20], maka m = OS2IP(EM) = 288 &lt; 899. Primitif RSAEP memberi c = 288<sup>11</sup> mod 899 = 417, lalu C = I2OSP(417, 2). Saat dekripsi, RSADP memulihkan 288 dan I2OSP mengembalikan [0x01, 0x20] ke lapisan Decode. Latihan: sebutkan dua kerugian jika pengodean digabung serampangan tanpa pemisahan primitif. Kunci: sulit diaudit ulang dan memaksa modifikasi primitif eksponensiasi yang rawan celah.</p>
<h4>Batas Cakupan</h4>
  <p>Detail konstruksi spesifik EME-OAEP dan EMSA-PSS diuraikan masing-masing pada Bab 14 dan Bab 16.</p>
<h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 13.A–13.C menjadi pola arsitektur; dilanjutkan batas klaim pada Subbab 13.E. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §4; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 9.</p>
</details>
<details>
<summary><h3>E. Klaim yang tidak dibuat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan batas klaim keamanan: sekadar menyandikan pesan ke residu ℤ<sub>n</sub> secara deterministik (seperti OS2IP saja atau PKCS #1 v1.5 lama tanpa verifikasi ketat) belum menjamin keamanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan klaim keabsahan representasi (domain valid dan injektif) dari klaim keamanan kriptografis (IND-CPA/IND-CCA2).</p>
<h4>Poin bahasan</h4>
  <p>• Representasi injektif ≠ enkripsi aman; • risiko bantalan deterministik atau dapat ditebak; • penolakan terhadap klaim keamanan implisit tanpa bukti reduksi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Memiliki representasi pesan yang injektif dan berada pada 0 ≤ m &lt; n hanyalah syarat kebenaran fungsional (correctness), sama sekali bukan jaminan keamanan terhadap serangan penyadapan maupun manipulasi.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa setiap klaim keamanan pada skema pengodean: apakah ia menyertakan keacakan dan fungsi hash? 2) Tolak klaim 'aman karena sudah di-padding' bila padding bersifat tetap/deterministik. 3) Rujuk hanya bukti keamanan formal seperti OAEP atau PSS.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pengodean deterministik sederhana yang menambahkan awalan bita tetap [0x01, pesan] sebelum OS2IP pada n = 1147 memang bersifat injektif dan lolos m &lt; 1147, tetapi dua pesan identik tetap menghasilkan ciphertext identik sehingga tetap gagal dalam uji IND-CPA. Latihan: jika suatu protokol hanya mengonversi teks UTF-8 ke integer via OS2IP lalu menjalankan m<sup>e</sup> mod n, apakah protokol tersebut aman terhadap uji tebakan pesan? Kunci: tidak, karena OS2IP maupun pemangkatan bersifat deterministik.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis kerentanan serangan Bleichenbacher terhadap PKCS #1 v1.5 tidak dibahas rinci di sini dan cukup dicatat sebagai alasan beralih ke OAEP.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan pagar batas; membuka jalan langsung menuju skema OAEP aman di Bab 14. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: OAEP sebagai skema enkripsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan skema enkripsi standar RSAES-OAEP (RFC 8017 §7.1), mencakup operasi enkripsi-dekripsi, jaringan penyamaran acak, peran hash/MGF1, dan batas dokumentasi.</p>
<details>
<summary><h3>A. Enkripsi dengan kunci publik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan alur operasi enkripsi RSAES-OAEP sesuai RFC 8017 §7.1.1 menggunakan kunci publik (n, e) dan label opsional L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri langkah pembangkitan blok terenkripsi RSAES-OAEP dan memeriksa batas panjang pesan masukan mLen.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter panjang modulus k oktet dan panjang hash hLen; • batas panjang pesan mLen ≤ k − 2·hLen − 2; • rangkaian EME-OAEP → OS2IP → RSAEP → I2OSP.</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSAES-OAEP-ENCRYPT((n, e), M, L) menerima kunci publik (n, e) dengan panjang modulus k oktet, pesan M sepanjang mLen ≤ k − 2·hLen − 2, serta label opsional L, lalu menghasilkan ciphertext C sepanjang tepat k oktet.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek mLen ≤ k − 2·hLen − 2; jika terlampaui, keluarkan galat 'pesan terlalu panjang'. 2) Bentuk blok data DB = lHash ∥ PS ∥ 0x01 ∥ M sepanjang k − hLen − 1 oktet. 3) Bangkitkan benih acak seed sepanjang hLen, lakukan dua tahap mask MGF1 untuk membentuk EM = 0x00 ∥ maskedSeed ∥ maskedDB, lalu jalankan C = I2OSP(RSAEP((n, e), OS2IP(EM)), k).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk kunci RSA 2048-bit (k = 256 oktet) dengan SHA-256 (hLen = 32 oktet), kapasitas maksimum pesan M ialah 256 − 2×32 − 2 = 190 oktet; panjang PS adalah k − mLen − 2·hLen − 2 oktet. Jika mLen = 32 oktet (misalnya kunci simetris AES-256), maka panjang bantalan nol PS ialah 158 oktet. Latihan: hitung batas maksimum mLen untuk RSA 1024-bit (k = 128 oktet) dengan SHA-256 (hLen = 32). Kunci: 128 − 2×32 − 2 = 62 oktet.</p>
<h4>Batas Cakupan</h4>
  <p>Enkripsi pesan berkapasitas lebih besar dari k − 2·hLen − 2 tidak dilakukan langsung dengan RSAES-OAEP, melainkan memakai skema enkripsi hibrida.</p>
<h4>Keterkaitan</h4>
  <p>Menerapkan arsitektur dua lapis Bab 13 ke skema standar; pasangannya dibahas pada Subbab 14.B. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
<details>
<summary><h3>B. Dekripsi dengan kunci privat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merinci langkah dekripsi RSAES-OAEP sesuai RFC 8017 §7.1.2 beserta pemeriksaan integritas waktu-konstan untuk mencegah serangan orakel bantalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pemulihan benih dan blok data DB pada dekripsi OAEP serta memahami syarat penolakan galat tunggal.</p>
<h4>Poin bahasan</h4>
  <p>• Pemulihan EM = I2OSP(RSADP(K, OS2IP(C)), k); • pemisahan bita awal Y, maskedSeed, dan maskedDB; • verifikasi serempak Y == 0x00, lHash' == lHash, dan pemisah 0x01.</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSAES-OAEP-DECRYPT(K, C, L) membalikkan mask MGF1 pada EM untuk memulihkan seed dan DB, lalu memverifikasi seluruh penanda integritas sebelum mengembalikan M.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek panjang C == k dan k ≥ 2·hLen + 2. 2) Hitung EM = I2OSP(RSADP(K, OS2IP(C)), k) dan pecah menjadi Y (1 oktet) ∥ maskedSeed (hLen) ∥ maskedDB. 3) Pulihkan seed = maskedSeed ⊕ MGF1(maskedDB, hLen) dan DB = maskedDB ⊕ MGF1(seed, k − hLen − 1). 4) Periksa Y == 0x00, lHash' == Hash(L), dan oktet pemisah 0x01 setelah nol PS; keluarkan satu pesan galat seragam 'kesalahan dekripsi' jika ada yang gagal.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada k = 256, hLen = 32, panjang maskedSeed = 32 oktet dan panjang maskedDB = 256 − 32 − 1 = 223 oktet. Jika satu bit pada ciphertext C dimodifikasi (atau dikalikan k<sup>e</sup> mod n seperti Bab 12), maka seed' hasil pemulihan berubah acak sehingga MGF1(seed') mengacak seluruh DB dan mematahkan lHash' maupun pola 0x00…0x01. Latihan: mengapa dekripsi OAEP dilarang membedakan pesan galat 'Y bukan 0x00' dengan 'lHash tidak cocok'? Kunci: agar penyerang tidak memperoleh orakel saluran samping (serangan Manger).</p>
<h4>Batas Cakupan</h4>
  <p>Implementasi waktu-konstan tingkat bahasa pemrograman (seperti penghindaran percabangan bersyarat berbasis data rahasia) dirujuk ke dokumentasi pustaka kriptografi.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 14.A; peran keacakan dan fungsi hash pada proses ini dibedah pada Subbab 14.C dan 14.D. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
<details>
<summary><h3>C. Peran pengodean teracak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menganalisis struktur jaringan Feistel dua-putaran pada EME-OAEP yang menjadikan enkripsi bersifat probabilistik dan tahan terhadap serangan teks sandi terpilih (IND-CCA2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi benih acak seed dan dua putaran penyamaran XOR dalam menjamin keamanan semantik OAEP.</p>
<h4>Poin bahasan</h4>
  <p>• Pembangkitan seed acak segar per enkripsi; • sifat dapat-balik (invertible) jaringan Feistel tanpa menyimpan seed terpisah; • pengikatan seluruh blok DB terhadap seed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>EME-OAEP menggunakan benih acak seragam seed ∈ {0, 1}<sup>8·hLen</sup> untuk menyamarkan DB melalui maskedDB = DB ⊕ MGF1(seed) dan selanjutnya menyamarkan seed sendiri melalui maskedSeed = seed ⊕ MGF1(maskedDB).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bangkitkan seed acak baru untuk setiap pesan M. 2) Sembunyikan pesan terstruktur DB dengan MGF1(seed). 3) Sembunyikan seed menggunakan maskedDB sehingga perubahan sekecil apa pun pada maskedDB merusak pemulihan seed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Misalkan pesan M sama dienkripsi dua kali dengan k = 256, hLen = 32: eksekusi pertama memakai seed<sub>1</sub> (32 oktet acak), sedangkan eksekusi kedua memakai seed<sub>2</sub> ≠ seed<sub>1</sub>. Peluang seed<sub>1</sub> == seed<sub>2</sub> adalah 2<sup>−256</sup> ≈ 10<sup>−77</sup>, sehingga EM<sub>1</sub> ≠ EM<sub>2</sub> dan ciphertext C<sub>1</sub> ≠ C<sub>2</sub>. Latihan: hitung panjang bit total ruang benih acak jika fungsi hash OAEP memakai SHA-256. Kunci: 32 × 8 = 256 bit.</p>
<h4>Batas Cakupan</h4>
  <p>Bukti reduksi keamanan OAEP dalam Model Orakel Acak (Fujisaki–Okamoto / Shoup untuk RSA-OAEP) dibahas secara konseptual pada Bab 17.</p>
<h4>Keterkaitan</h4>
  <p>Menjawab masalah determinisme Bab 11 dan multiplikativitas Bab 12; peran fungsi hash dirinci pada Subbab 14.D. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
<details>
<summary><h3>D. Fungsi hash sebagai bagian skema</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan dua peran fungsi hash kriptografis dalam RSAES-OAEP: membangkitkan lHash = Hash(L) sebagai pengikat label dan menggerakkan fungsi pembangkit topeng MGF1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi Hash(L) dengan MGF1(mgfSeed, maskLen) serta menghitung jumlah panggilan hash pada satu operasi OAEP.</p>
<h4>Poin bahasan</h4>
  <p>• Penetapan lHash = Hash(L) dengan L default string kosong; • konstruksi MGF1 berbasis pencacah 4-oktet big-endian; • konsistensi pilihan Hash dan MGF antara pengirim dan penerima.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam RFC 8017 §B.2.1, MGF1(mgfSeed, maskLen) membangkitkan aliran bita topeng sepanjang maskLen dengan menggabungkan Hash(mgfSeed ∥ I2OSP(counter, 4)) untuk counter = 0, 1, …, ⌈maskLen/hLen⌉ − 1.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung lHash = Hash(L) sekali. 2) Untuk membentuk topeng sepanjang maskLen, iterasikan counter dari 0 hingga ⌈maskLen/hLen⌉ − 1 dan gabungkan Hash(mgfSeed ∥ counter<sub>4B</sub>). 3) Potong hasil gabungan tepat sepanjang maskLen oktet.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk OAEP 2048-bit (k = 256) dengan SHA-256 (hLen = 32): topeng dbMask memiliki panjang maskLen = k − hLen − 1 = 223 oktet, sehingga MGF1 memanggil SHA-256 sebanyak ⌈223 / 32⌉ = 7 kali (counter 0..6, menghasilkan 224 oktet lalu dipotong ke 223 oktet). Topeng seedMask panjang 32 oktet cukup 1 panggilan (counter 0). Latihan: berapa kali SHA-256 dipanggil oleh MGF1 untuk membentuk dbMask pada RSA 4096-bit (k = 512, hLen = 32)? Kunci: maskLen = 512 − 32 − 1 = 479 oktet, sehingga ⌈479 / 32⌉ = 15 kali.</p>
<h4>Batas Cakupan</h4>
  <p>Detail keamanan tabrakan atau prapeta (preimage) fungsi hash SHA-2/SHA-3 diserahkan ke buku fungsi hash kriptografis.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi komponen teknis Subbab 14.A–14.C; dilanjutkan pembatasan sumber dokumentasi pada Subbab 14.E. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
<details>
<summary><h3>E. Batas sumber dokumentasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan batas antara deskripsi spesifikasi standar RFC 8017 dan detail implementasi pustaka perangkat lunak nyata agar pembaca tidak mencampuradukkan keduanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi parameter wajib yang harus disepakati dalam dokumentasi teknis saat mengintegrasikan RSA-OAEP tanpa menebak nilai bawaan.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter eksplisit skema (Hash, MGF, label L); • perbedaan bawaan pustaka (mis. SHA-1 historis vs SHA-256 modern); • larangan memakai satu pasang kunci RSA untuk OAEP dan PKCS #1 v1.5 sekaligus.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi spesifikasi RFC 8017 §7.1 mensyaratkan penetapan eksplisit pasangan fungsi Hash dan MGF untuk setiap kunci, serta melarang penggunaan ulang pasangan kunci yang sama pada RSAES-OAEP dan RSAES-PKCS1-v1_5.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Selalu nyatakan algoritma Hash (mis. SHA-256) dan MGF (MGF1-SHA256) secara eksplisit dalam profil protokol. 2) Pisahkan kunci enkripsi (OAEP) dari kunci skema lain. 3) Rujuk langsung nomor bagian RFC 8017 saat menulis spesifikasi teknis.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Sebagai contoh audit konfigurasi: jika pengirim memakai OAEP-SHA256 (hLen = 32, kapasitas k − 66 = 190 oktet pada k = 256) tetapi penerima keliru memakai bawaan lama OAEP-SHA1 (hLen = 20, kapasitas k − 42 = 214 oktet), maka lHash dan batas maskedSeed tidak akan pernah cocok sehingga 100% dekripsi gagal. Latihan: sebutkan alasan keamanan dari RFC 8017 §7 mengapa satu kunci RSA tidak boleh dipakai bersama oleh RSAES-OAEP dan RSAES-PKCS1-v1_5. Kunci: kelemahan implementasi pada PKCS #1 v1.5 dapat dimanfaatkan penyerang untuk mendekripsi pesan OAEP.</p>
<h4>Batas Cakupan</h4>
  <p>Pengujian antar-operasi (interoperability test vector) spesifik vendor seperti OpenSSL atau WebCrypto tidak disertakan dalam buku blueprint ini.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 14; membuka perbandingan kontras dengan tanda tangan digital pada Bab 15. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §7.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 10.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Tanda tangan berbeda dari enkripsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengontraskan tanda tangan digital dengan enkripsi dari segi kepemilikan kunci, format paket (M, s), tujuan keamanan, serta kelemahan tanda tangan RSA buku teks.</p>
<details>
<summary><h3>A. Kunci rahasia pada penandatanganan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membalik arah kepemilikan kunci dibanding enkripsi: pada tanda tangan digital, hanya pemegang kunci privat (rahasia) yang berhak menciptakan tanda tangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa operasi penandatanganan wajib menggunakan eksponen privat d dan tidak boleh dijalankan oleh pihak lain.</p>
<h4>Poin bahasan</h4>
  <p>• Primitif penandatanganan RSASP1: s = m<sup>d</sup> mod n; • otentikasi asal pesan dan nir-sangkal (non-repudiation); • kerahasiaan mutlak d saat menandatangani.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam tanda tangan RSA, penanda tangan menggunakan kunci privat (n, d) untuk menghasilkan tanda tangan s atas wakil pesan m ∈ ℤ<sub>n</sub> melalui perpangkatan privat s = m<sup>d</sup> mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan pesan telah diproses menjadi wakil integer m ∈ [0, n − 1] (pada praktik standar lewat hash dan pengodean). 2) Hitung s = m<sup>d</sup> mod n memakai kunci rahasia d. 3) Kirimkan pasangan (pesan, s) ke penerima.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dengan kunci (n, e, d) = (323, 5, 173), penanda tangan ingin menandatangani wakil pesan m = 45. Menggunakan kunci privat d = 173, ia menghitung s = 45<sup>173</sup> mod 323 = 296. Pihak lain yang hanya tahu (323, 5) tidak dapat menghitung 45<sup>173</sup> mod 323 tanpa memfaktorkan 323. Latihan: hitung tanda tangan mentah s untuk (n, d) = (221, 77) pada wakil m = 18. Kunci: 18<sup>77</sup> mod 221 = 18.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas peran kunci rahasia pada primitif penandatanganan; mengapa penandatanganan mentah s = m<sup>d</sup> mod n rawan pemalsuan dibahas pada Subbab 15.E.</p>
<h4>Keterkaitan</h4>
  <p>Membalik arah operasi Bab 9; berpasangan dengan verifikasi kunci publik pada Subbab 15.B. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.1; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 4.</p>
</details>
<details>
<summary><h3>B. Kunci publik pada verifikasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan proses verifikasi tanda tangan oleh siapa pun yang memiliki kunci publik (n, e) milik penanda tangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan primitif verifikasi RSAVP1: m' = s<sup>e</sup> mod n dan memeriksa kesesuaiannya dengan wakil pesan yang diharapkan.</p>
<h4>Poin bahasan</h4>
  <p>• Primitif verifikasi RSAVP1: m' = s<sup>e</sup> mod n; • sifat publik dan dapat diulang oleh banyak verifikator; • perbandingan m' terhadap wakil pesan asal m.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Setiap verifikator yang memegang kunci publik (n, e) memeriksa keabsahan tanda tangan s atas wakil pesan m dengan menghitung m' = s<sup>e</sup> mod n dan memastikan s ∈ [0, n − 1] serta m' == m.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa 0 ≤ s &lt; n; tolak segera bila di luar rentang. 2) Hitung m' = s<sup>e</sup> mod n menggunakan kunci publik (n, e). 3) Terima tanda tangan sebagai sah hanya jika m' == m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh Subbab 15.A dengan (n, e) = (323, 5), m = 45, dan s = 296: verifikator menghitung m' = 296<sup>5</sup> mod 323 = 45. Karena m' == 45, tanda tangan dinyatakan sah. Jika penyerang mengubah s menjadi 297, maka m' = 179 ≠ 45 sehingga ditolak. Latihan: verifikasi apakah s = 100 sah untuk m = 18 pada kunci publik (n, e) = (221, 5). Kunci: 100<sup>5</sup> mod 221 = 172 ≠ 18, tidak sah.</p>
<h4>Batas Cakupan</h4>
  <p>Pada skema dengan lampiran (seperti PSS), verifikator tidak memulihkan pesan dari s<sup>e</sup> mod n secara langsung, melainkan memeriksa kecocokan hash melalui fungsi verifikasi pengodean.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 15.A; format paket pesan dan tanda tangan dirinci pada Subbab 15.C. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.1; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 4.</p>
</details>
<details>
<summary><h3>C. Pesan dan tanda tangan sebagai pasangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggarisbawahi bahwa dalam tanda tangan digital dengan lampiran (signature with appendix), pesan asli M tetap dikirim bersama tanda tangannya (M, s), tidak disembunyikan di dalam s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda tangan sebagai bukti keaslian (autentikasi/integritas) yang menyertai pesan M dari ciphertext yang menggantikan M.</p>
<h4>Poin bahasan</h4>
  <p>• Pasangan (M, s) pada pengiriman publik; • tidak adanya jaminan kerahasiaan pesan oleh tanda tangan; • perbedaan ukuran pesan M yang bebas dari batas modulus n ketika memakai hash.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Tanda tangan digital berfungsi sebagai lampiran autentikasi bagi pesan M: pengirim mengirimkan pasangan (M, s) sehingga penerima membaca M secara langsung lalu memverifikasi apakah s cocok dengan Hash(M).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan menganggap tanda tangan s menyembunyikan isi M. 2) Kirimkan pesan M bersama tanda tangan s (atau enkripsikan seluruh paket jika kerahasiaan juga dibutuhkan). 3) Gunakan hash atas M agar pesan berukuran bebas tetap dapat ditandatangani dengan satu modulus n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dokumen kontrak berukuran 500 KB tidak mungkin dimasukkan utuh ke dalam modulus 2048-bit (256 oktet). Dengan tanda tangan berlampiran, penanda tangan menghitung ringkasan SHA-256 sepanjang 32 oktet, membentuk tanda tangan s sepanjang 256 oktet, lalu mengirim pasangan (Kontrak 500 KB, s 256 oktet). Latihan: mengapa mengirim s saja tanpa M pada skema berbasis hash (seperti PSS) tidak memungkinkan penerima membaca kontrak aslinya? Kunci: karena fungsi hash bersifat satu arah sehingga M tidak bisa dipulihkan dari s.</p>
<h4>Batas Cakupan</h4>
  <p>Skema tanda tangan dengan pemulihan pesan (signature with message recovery, seperti ISO/IEC 9796-2) tidak dibahas dalam buku ini.</p>
<h4>Keterkaitan</h4>
  <p>Menyambung Subbab 15.B; mengarah langsung ke perbandingan tujuan di Subbab 15.D. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.1; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 4.</p>
</details>
<details>
<summary><h3>D. Perbedaan tujuan enkripsi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membandingkan secara sistematis tujuan keamanan, arah kunci, dan skema standar antara enkripsi kunci publik dan tanda tangan digital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memetakan perbedaan enkripsi (kerahasiaan, kunci publik penerima) melawan tanda tangan digital (autentikasi &amp; integritas, kunci privat pengirim).</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan sifat keamanan: kerahasiaan vs keaslian/nir-sangkal; • pihak pemegang kunci (penerima vs pengirim); • larangan mencampur kunci yang sama untuk kedua fungsi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Enkripsi bertujuan menjaga kerahasiaan pesan (siapa pun bisa mengenkripsi dengan kunci publik penerima, hanya penerima yang bisa mendekripsi), sedangkan tanda tangan bertujuan menjamin keaslian dan integritas pesan (hanya pengirim yang bisa menandatangani dengan kunci privatnya, siapa pun bisa memverifikasi).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan kebutuhan keamanan: kerahasiaan (enkripsi) atau otentikasi (tanda tangan). 2) Pastikan arah kunci tepat: enkripsi memakai kunci publik penerima; tanda tangan memakai kunci privat pengirim. 3) Gunakan pasangan kunci terpisah bila kedua layanan dibutuhkan sekaligus.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika Alice ingin mengirim pesan rahasia sekaligus terotentikasi ke Bob, Alice TIDAK boleh hanya menjalankan (m<sup>d<sub>A</sub></sup>)<sup>e<sub>B</sub></sup> tanpa bantalan dengan satu kunci serbaguna; ia harus menandatangani memakai kunci tanda tangan privat Alice (PSS) dan mengenkripsi paketnya memakai kunci enkripsi publik Bob (OAEP). Latihan: jika seseorang mengirim c = m<sup>e<sub>Bob</sub></sup> mod n<sub>Bob</sub>, apakah Bob mendapat jaminan bahwa pesan pasti berasal dari Alice? Kunci: tidak, karena kunci publik Bob terbuka bagi siapa saja.</p>
<h4>Batas Cakupan</h4>
  <p>Komposisi aman sign-then-encrypt vs encrypt-then-sign pada protokol tingkat lanjut hanya disinggung sebagai penerapan pemisahan kunci.</p>
<h4>Keterkaitan</h4>
  <p>Menegaskan batas konseptual dari Subbab 15.A–15.C; dilanjutkan kritik model buku teks pada Subbab 15.E. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.1; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 4.</p>
</details>
<details>
<summary><h3>E. Batas model buku teks</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membuktikan mengapa tanda tangan RSA buku teks m<sup>d</sup> mod n (tanpa hash dan bantalan) sangat rentan terhadap pemalsuan eksistensial bahkan tanpa mengetahui kunci privat d.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mendemonstrasikan dua serangan pemalsuan tanda tangan RSA mentah: serangan s<sup>e</sup> mod n terbalik dan pemalsuan multiplikatif.</p>
<h4>Poin bahasan</h4>
  <p>• Pemalsuan acak (pilih s sembarang, hitung m = s<sup>e</sup> mod n); • pemalsuan multiplikatif dari dua tanda tangan sah (s<sub>1</sub>·s<sub>2</sub> mod n untuk m<sub>1</sub>·m<sub>2</sub> mod n); • keharusan hash + bantalan acak (PSS).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pada tanda tangan RSA mentah, penyerang dapat memalsukan pasangan sah (m, s) secara instan dengan memilih sebarang s ∈ ℤ<sub>n</sub> lalu menetapkan m = s<sup>e</sup> mod n, atau mengalikan dua tanda tangan sah s<sub>1</sub>, s<sub>2</sub> menjadi tanda tangan sah bagi (m<sub>1</sub>·m<sub>2</sub>) mod n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk pemalsuan bebas: pilih s sembarang di [2, n − 2], hitung m = s<sup>e</sup> mod n, lalu sajikan (m, s) sebagai pasangan sah. 2) Untuk pemalsuan multiplikatif: sadap (m<sub>1</sub>, s<sub>1</sub>) dan (m<sub>2</sub>, s<sub>2</sub>), lalu bentuk (m<sub>1</sub>·m<sub>2</sub> mod n, s<sub>1</sub>·s<sub>2</sub> mod n). 3) Tolak tanda tangan RSA tanpa hash dan pengodean terstandar.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada kunci publik (n, e) = (391, 3) tanpa mengetahui d = 235, penyerang memilih s = 17, lalu menghitung m = 17<sup>3</sup> mod 391 = 221. Pasangan (m = 221, s = 17) lolos verifikasi 17<sup>3</sup> mod 391 == 221 sebagai tanda tangan sah! Latihan: diketahui dua tanda tangan sah pada (n, e) = (299, 5) yaitu (m<sub>1</sub>=2, s<sub>1</sub>=6) dan (m<sub>2</sub>=3, s<sub>2</sub>=87). Hitung tanda tangan palsu sah untuk m = 6 tanpa mengetahui d = 53. Kunci: s = (6 × 87) mod 299 = 223.</p>
<h4>Batas Cakupan</h4>
  <p>Kelemahan RSA-FDH (Full Domain Hash) deterministik dan keunggulan pengacakan garam (salt) pada PSS dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 15; menjadi motivasi langsung bagi konstruksi skema standar PSS di Bab 16. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.1; Hoffstein, Pipher, &amp; Silverman (2014), <i>An Introduction to Mathematical Cryptography</i>, Ed. ke-2, Bab 4.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: PSS sebagai skema tanda tangan digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan skema tanda tangan digital standar RSASSA-PSS (RFC 8017 §8.1 & §9.1.1), pemisahannya dari OAEP, parameter antarmuka, dan batas dokumentasi rekayasa.</p>
<details>
<summary><h3>A. Peran PSS untuk penandatanganan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan mekanisme penandatanganan RSASSA-PSS (RFC 8017 §8.1.1 &amp; §9.1.1) yang menggabungkan garam acak (salt) dan fungsi hash untuk menghasilkan tanda tangan tahan pemalsuan (EUF-CMA).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri alur EMSA-PSS-ENCODE dan RSASP1 untuk membentuk tanda tangan PSS sepanjang k oktet.</p>
<h4>Poin bahasan</h4>
  <p>• Masukan pesan M, fungsi Hash, MGF1, dan panjang garam sLen; • pembentukan mHash = Hash(M) dan blok H = Hash(0x00…00 ∥ mHash ∥ salt); • penyamaran DB = PS ∥ 0x01 ∥ salt dengan MGF1(H) dan pengisian bita penutup 0xBC.</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSASSA-PSS-SIGN(K, M) memanggil EMSA-PSS-ENCODE(M, modBits − 1) untuk menghasilkan blok EM sepanjang k oktet berakhiran 0xBC, lalu menghitung tanda tangan S = I2OSP(RSASP1(K, OS2IP(EM)), k).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung mHash = Hash(M). 2) Bangkitkan salt acak sepanjang sLen oktet, lalu bentuk M' = 0x00×8 ∥ mHash ∥ salt dan hitung H = Hash(M'). 3) Susun DB = PS ∥ 0x01 ∥ salt, samarkan maskedDB = DB ⊕ MGF1(H, k − hLen − 1) (dengan bit berlebih paling kiri dinolkan), gabungkan EM = maskedDB ∥ H ∥ 0xBC, lalu pangkatkan dengan d modulo n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk modulus RSA 2048-bit (modBits = 2048, k = 256 oktet), SHA-256 (hLen = 32), dan sLen = 32: emBits = 2047, panjang H = 32 oktet, bita penutup 0xBC = 1 oktet, sehingga panjang DB dan maskedDB ialah 256 − 32 − 1 = 223 oktet. Di dalam DB, panjang bantalan nol PS ialah 223 − 32 − 1 = 190 oktet sebelum penanda 0x01 dan 32 oktet salt. Latihan: berapa panjang oktet DB pada RSASSA-PSS dengan k = 512 oktet (4096-bit) dan hLen = 64 (SHA-512)? Kunci: 512 − 64 − 1 = 447 oktet.</p>
<h4>Batas Cakupan</h4>
  <p>Bukti reduksi keamanan ketat (tight security reduction) PSS terhadap masalah RSA dalam Model Orakel Acak dirujuk ke Katz &amp; Lindell §13.3.</p>
<h4>Keterkaitan</h4>
  <p>Menjawab kelemahan tanda tangan mentah Bab 15.E; pasangannya adalah tahap verifikasi pada Subbab 16.B. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §8.1 &amp; §9.1.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.2 &amp; §13.3.</p>
</details>
<details>
<summary><h3>B. Peran verifikasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan alur verifikasi RSASSA-PSS (RFC 8017 §8.1.2 &amp; §9.1.2) untuk memvalidasi pasangan (M, S) menggunakan kunci publik (n, e).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur RSAVP1 dan EMSA-PSS-VERIFY untuk menerima atau menolak tanda tangan PSS.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan panjang S == k dan nilai OS2IP(S) &lt; n; • pemulihan EM = I2OSP(RSAVP1((n, e), OS2IP(S)), k); • verifikasi bita 0xBC, bit teratas nol, pola PS ∥ 0x01, dan kesamaan H' == H.</p>
<h4>Definisi &amp; notasi</h4>
  <p>RSASSA-PSS-VERIFY((n, e), M, S) memulihkan EM = s<sup>e</sup> mod n dalam bentuk k oktet, mengekstrak H dan salt lewat pembukaan topeng MGF1(H), lalu menghitung ulang H' = Hash(0x00×8 ∥ Hash(M) ∥ salt) untuk dicocokkan dengan H.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cek panjang S == k; jalankan m = RSAVP1((n, e), OS2IP(S)) dan EM = I2OSP(m, k). 2) Pastikan oktet terakhir EM adalah 0xBC dan bit paling kiri nol sesuai emBits. 3) Buka DB = maskedDB ⊕ MGF1(H, k − hLen − 1), cek pola 0x00…0x01, ekstrak salt, hitung H' = Hash(0x00×8 ∥ Hash(M) ∥ salt), dan terima hanya jika H' == H.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada k = 256 dan hLen = 32, verifikator tidak perlu mengetahui salt sebelumnya karena salt sepanjang sLen = 32 oktet ikut pulih dari 32 oktet terakhir DB = maskedDB ⊕ MGF1(H, 223). Apabila pesan M diubah walau 1 bit, mHash berubah sehingga H' ≠ H dan tanda tangan ditolak. Latihan: mengapa bita paling akhir EM pada PSS selalu 0xBC (bukan 0x00 di depan seperti OAEP)? Kunci: sebagai penanda format EMSA-PSS yang ditetapkan standar RFC 8017 §9.1.1 sekaligus memastikan integritas struktur blok.</p>
<h4>Batas Cakupan</h4>
  <p>Variasi PSS dengan sLen = 0 (mode deterministik tanpa garam acak) diperbolehkan oleh standar dalam kondisi khusus, namun penggunaan sLen = hLen adalah praktik yang direkomendasikan.</p>
<h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 16.A; perbandingan struktural dengan OAEP dibahas pada Subbab 16.C. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §8.1 &amp; §9.1.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.2 &amp; §13.3.</p>
</details>
<details>
<summary><h3>C. Pemisahan PSS dan OAEP</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengontraskan struktur internal EMSA-PSS dan EME-OAEP agar pembaca memahami bahwa keduanya dirancang untuk dua masalah keamanan yang berbeda dan tidak boleh dipertukarkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan struktur blok, arah aliran informasi, dan penggunaan kunci antara PSS (tanda tangan) dan OAEP (enkripsi).</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan tujuan: EUF-CMA (PSS) vs IND-CCA2 (OAEP); • perbedaan komponen: H = Hash(…∥mHash∥salt) pada PSS vs lHash = Hash(L) + seed pada OAEP; • larangan memakai satu kunci RSA untuk keduanya.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Meskipun sama-sama memakai MGF1 dan operasi XOR, OAEP menyembunyikan isi pesan M (yang harus bisa didekode balik oleh penerima), sedangkan PSS hanya menyematkan ringkasan satu-arah mHash = Hash(M) bersama salt di dalam DB sehingga M tidak perlu dipulihkan dari S.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan masukan: OAEP dibatasi ukuran pesan mLen ≤ k − 2·hLen − 2, sedangkan PSS menerima pesan M berukuran bebas karena langsung di-hash menjadi mHash. 2) Bandingkan penutup: OAEP diawali 0x00, PSS diakhiri 0xBC. 3) Tetapkan kunci terpisah untuk PSS dan OAEP.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Jika suatu sistem keliru menyangka OAEP dan PSS hanya berbeda nama: pada k = 256, OAEP menolak pesan berukuran 300 oktet (melebihi batas 190 oktet), sedangkan PSS menandatangani pesan 300 oktet (bahkan 1 GB) tanpa kendala karena langkah pertama PSS adalah menghitung SHA-256(M) menjadi 32 oktet. Latihan: sebutkan dua perbedaan struktural mencolok antara blok EM pada OAEP dan PSS. Kunci: (1) OAEP membawa pesan M terbalikkan di DB sedangkan PSS hanya membawa Hash(M); (2) OAEP diawali oktet 0x00 sedangkan PSS diakhiri oktet 0xBC.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis interaksi lintas-skema (mis. Bleichenbacher/padding oracle bila kunci dibagi antara enkripsi dan tanda tangan) dirujuk ke RFC 8017 §7–§8.</p>
<h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 14 dengan Subbab 16.A–16.B; integrasi parameter pada antarmuka pemrograman dibahas pada Subbab 16.D. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §8.1 &amp; §9.1.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.2 &amp; §13.3.</p>
</details>
<details>
<summary><h3>D. Hash dan pengodean dalam antarmuka tanda tangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana antarmuka pemrograman (API) kriptografi membungkus fungsi hash dan pengodean PSS agar pemanggil tidak memanggil primitif mentah RSASP1 secara keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit parameter wajib pada antarmuka penandatanganan PSS (algoritma hash, MGF1, panjang garam sLen) dan mencocokkannya antara penanda tangan dan verifikator.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter antarmuka Sign(key, message, hashAlg, mgf1Hash, sLen); • kesepakatan nilai sLen (umumnya sLen = hLen); • bahaya pemisahan langkah hash di luar API tanpa pengidentifikasi algoritma (OID).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Antarmuka tanda tangan PSS modern menerima pesan mentah M (atau hash bertanda pengenal algoritma) bersama tiga parameter eksplisit: fungsi Hash, fungsi MGF (biasanya MGF1 dengan Hash yang sama), dan panjang garam sLen.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan fungsi Hash pada Sign dan Verify identik (mis. keduanya SHA-256). 2) Pastikan MGF1 memakai hash yang sama dan nilai sLen cocok (mis. 32 oktet). 3) Hindari antarmuka tingkat rendah yang hanya meminta integer mentah tanpa pengodean PSS.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dalam profil X.509/TLS modern untuk kunci RSA 2048-bit, parameter standar RSASSA-PSS menetapkan Hash = SHA-256, MGF = MGF1(SHA-256), sLen = 32, dan trailerField = 1 (oktet 0xBC). Pada suatu profil yang disepakati kedua pihak, jika verifikator menyetel sLen = 20 sementara penanda tangan memakai sLen = 32, maka pemeriksaan struktur encoding tidak cocok dan tanda tangan yang benar dapat ditolak. Nilai parameter tidak boleh diasumsikan universal untuk semua profil X.509 atau TLS. Latihan: apa yang terjadi jika penanda tangan memakai SHA-256 untuk mHash tetapi MGF1 memakai SHA-512, sementara verifikator menganggap keduanya SHA-256? Kunci: pembukaan topeng maskedDB gagal menghasilkan pola PS ∥ 0x01 yang valid dan verifikasi ditolak.</p>
<h4>Batas Cakupan</h4>
  <p>Sintaks ASN.1 spesifik (`RSASSA-PSS-params`) pada Lampiran A.2.3 RFC 8017 tidak ditulis rinci karena fokus buku adalah fondasi matematika dan arsitektur skema.</p>
<h4>Keterkaitan</h4>
  <p>Menindaklanjuti Subbab 16.C; batasan dokumentasi rekayasa dirangkum pada Subbab 16.E. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §8.1 &amp; §9.1.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.2 &amp; §13.3.</p>
</details>
<details>
<summary><h3>E. Batas dokumentasi rekayasa</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggariskan batas tanggung jawab antara spesifikasi matematika/standar skema dan keputusan rekayasa perangkat lunak (pengelolaan kunci, sertifikat X.509, serta rotasi kunci).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan hal yang dijamin oleh spesifikasi RSASSA-PSS dari hal yang harus disediakan oleh infrastruktur kunci publik dan operasional.</p>
<h4>Poin bahasan</h4>
  <p>• Jaminan PSS: integritas dan ketakterpalsuan terhadap kunci publik tertentu; • hal di luar PSS: validitas identitas pemilik kunci publik (PKI/sertifikat), pencabutan kunci, dan penyimpanan kunci privat (HSM); • larangan menyamakan 'lolos verifikasi PSS' dengan 'kepercayaan identitas otomatis'.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi RSASSA-PSS hanya menjamin bahwa tanda tangan S dibuat oleh pemegang kunci privat yang berpasangan dengan kunci publik (n, e); ia tidak memverifikasi siapa pemilik sah kunci (n, e) tersebut maupun apakah kunci tersebut sudah dicabut.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi keabsahan sertifikat/identitas kunci publik sebelum menjalankan RSASSA-PSS-VERIFY. 2) Simpan kunci privat di modul aman dan terapkan rotasi kunci berkala. 3) Catat dalam dokumentasi sistem mana batas tanggung jawab kriptografi dan mana tanggung jawab PKI.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Seorang penyerang dapat membangkitkan pasangan kunci PSS-2048 sendiri, menandatangani berkas palsu, dan menyertakan kunci publik miliknya sendiri: secara matematis RSASSA-PSS-VERIFY akan mengembalikan 'SAH' terhadap kunci publik penyerang itu, namun sistem wajib menolaknya karena kunci publik tersebut tidak tertaut ke sertifikat otoritas tepercaya. Latihan: sebutkan dua komponen di luar spesifikasi RFC 8017 §8.1 yang wajib ada agar tanda tangan PSS aman dipakai pada transaksi nyata. Kunci: (1) infrastruktur validasi kepemilikan/sertifikat kunci publik (PKI), (2) mekanisme penyimpanan aman kunci privat.</p>
<h4>Batas Cakupan</h4>
  <p>Pembahasan protokol TLS 1.3, X.509, dan manajemen kunci perusahaan diserahkan ke buku keamanan jaringan dan PKI.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengantar ke analisis teoretis asumsi keamanan dan reduksi pada Bab 17. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §8.1 &amp; §9.1.1; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, §12.4.2 &amp; §13.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Asumsi keamanan dan reduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan asumsi komputasional dari teorema, merumuskan permainan keamanan dan arah reduksi secara presisi, serta mencatat daftar klaim terbuka pada teori keamanan RSA.</p>
<details>
<summary><h3>A. Masalah pemfaktoran bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memformalkan Masalah Pemfaktoran (Factoring Problem) sebagai asumsi kekerasan komputasional yang mendasari pembangkitan modulus RSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi formal eksperimen pemfaktoran bilangan semiprima n = p × q dan arti dari 'dapat diabaikan' (negligible).</p>
<h4>Poin bahasan</h4>
  <p>• Eksperimen pemfaktoran Factor<sub>A,GenMod</sub>(1<sup>λ</sup>); • syarat peluang sukses penyerang waktu-polinomial ≤ negl(λ); • distribusi prima acak seimbang p, q berukuran λ bit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Asumsi pemfaktoran menyatakan bahwa untuk pembangkit modulus semiprima GenMod(1<sup>λ</sup>) yang memilih dua prima acak p, q berukuran sama, setiap algoritma waktu-polinomial probabilistik A hanya memiliki peluang yang dapat diabaikan (negligible) untuk menemukan p dan q dari n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan parameter keamanan λ (misalnya 112 bit keamanan setara modulus RSA 2048 bit). 2) Bangkitkan p, q prima acak berukuran λ<sub>p</sub> bit dan hitung n = p × q. 3) Nyatakan asumsi: Pr[A(n) = (p, q)] ≤ negl(λ).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Label kekuatan klasik 112 bit yang dipetakan NIST ke RSA-2048 adalah ukuran perbandingan keamanan, bukan klaim bahwa GNFS memerlukan tepat 2<sup>112</sup> operasi. Untuk bilangan besar, kompleksitas heuristik GNFS bersifat subeksponensial dan lazim ditulis L<sub>N</sub>[1/3, (64/9)<sup>1/3</sup>]; model biaya, konstanta, dan ukuran masukan harus disebutkan sebelum membuat estimasi. Sebaliknya, pada kunci edukatif n = 1147 (11 bit), pembagian coba selesai dengan sangat sedikit pembagi kandidat. Latihan: mengapa pemilihan dua prima p, q yang terlalu kecil atau terlalu berdekatan melanggar asumsi kekerasan GenMod? Kunci: pembagian coba maupun metode Fermat dapat memfaktorkan n jauh di bawah kompleksitas eksponensial/sub-eksponensial.</p>
<h4>Batas Cakupan</h4>
  <p>Dampak komputer kuantum (algoritma Shor dalam waktu polinomial) dicatat sebagai batas model penyerang klasik, bukan diuraikan sirkuit kuantumnya di sini.</p>
<h4>Keterkaitan</h4>
  <p>Memformalkan intuisi Bab 10; dibedakan dari pembuktian teorema pada Subbab 17.B. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; §13.1; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>B. Asumsi dan teorema berbeda</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menanamkan disiplin logika kriptografi modern: membedakan secara tegas antara asumsi (hipotesis yang belum terbukti secara mutlak) dan teorema bersyarat (implikasi berbasis asumsi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi mana pernyataan dalam kriptografi RSA yang berstatus asumsi dan mana yang berstatus teorema.</p>
<h4>Poin bahasan</h4>
  <p>• Status asumsi: Masalah Pemfaktoran dan Masalah RSA (RSAP); • status teorema: kebenaran aljabar m<sup>ed</sup> ≡ m (mod n) serta reduksi keamanan skema berbasis asumsi; • ketiadaan bukti P ≠ NP.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam kriptografi modern, kekerasan pemfaktoran dan kekerasan membalikkan RSA (RSAP) berstatus asumsi komputasional yang belum terbukti secara matematis tanpa syarat, sedangkan kebenaran dekripsi dan pembuktian reduksi berstatus teorema.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Klasifikasikan pernyataan kebenaran aljabar (Bab 6–7) sebagai teorema mutlak. 2) Klasifikasikan pernyataan 'pemfaktoran sulit' atau 'RSAP sulit' sebagai asumsi. 3) Nyatakan keamanan OAEP/PSS sebagai teorema bersyarat: 'Jika RSAP sulit (di Model Orakel Acak), maka skema aman'.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pernyataan 'Untuk n = 11 × 17, e = 7, d = 23, berlaku m<sup>161</sup> ≡ m (mod 187) bagi seluruh m ∈ ℤ<sub>187</sub>' adalah teorema mutlak yang terbukti oleh Bab 7. Sebaliknya pernyataan 'Tidak ada algoritma waktu-polinomial yang dapat membalikkan c = m<sup>65537</sup> mod n pada n 2048-bit acak' adalah asumsi RSAP. Latihan: termasuk asumsi atau teoremakah pernyataan 'Jika terdapat algoritma cepat untuk memfaktorkan n, maka terdapat algoritma cepat untuk menemukan eksponen privat d'? Kunci: teorema (terbukti konstruktif pada Bab 10.A–10.C).</p>
<h4>Batas Cakupan</h4>
  <p>Sejarah kompleksitas komputasi P vs NP dan kelas BPP tidak dibahas melampaui definisi waktu-polinomial probabilistik.</p>
<h4>Keterkaitan</h4>
  <p>Mengawal cara membaca permainan keamanan pada Subbab 17.C dan arah reduksi pada Subbab 17.D. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; §13.1; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>C. Permainan keamanan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan kerangka permainan keamanan (security game) antara Penantang (Challenger) dan Penyerang (Adversary) untuk mendefinisikan arti 'aman' secara eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan alur permainan keamanan untuk RSAP, IND-CPA, IND-CCA2, dan EUF-CMA beserta syarat kemenangannya.</p>
<h4>Poin bahasan</h4>
  <p>• Peran Penantang dan Penyerang dalam eksperimen probabilistik; • akses orakel (orakel dekripsi pada CCA2, orakel penandatanganan pada CMA); • definisi keunggulan (advantage) penyerang di atas tebakan acak.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Permainan keamanan mendefinisikan keamanan suatu skema sebagai batas atas peluang keberhasilan (atau keunggulan di atas 1/2 untuk permainan tebak-bit) setiap penyerang waktu-polinomial yang berinteraksi dengan Penantang.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Penantang membangkitkan kunci dan mengirim kunci publik ke Penyerang. 2) Pada permainan aktif, Penyerang boleh meminta kueri ke orakel (dekripsi atau tanda tangan) kecuali pada tantangan target. 3) Penyerang mengeluarkan jawaban/pemalsuan; skema dinyatakan aman jika keunggulan Adv ≤ negl(λ).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dalam permainan IND-CPA, tebakan acak murni memberi peluang menang 1/2 (50%), sehingga keunggulan didefinisikan sebagai |Pr[menang] − 1/2|. Pada RSA mentah (Bab 11.C), Pr[menang] = 1, jadi keunggulannya 1 − 1/2 = 1/2 (tidak dapat diabaikan, gagal total). Dalam permainan EUF-CMA, peluang tebakan acak mendekati 2<sup>−k</sup> ≈ 0 sehingga keunggulan langsung berupa Pr[pemalsuan sah]. Latihan: mengapa pada permainan IND-CCA2 Penyerang dilarang menanyakan ciphertext tantangan c<sup>*</sup> langsung ke orakel dekripsi? Kunci: karena jika diperbolehkan, Penyerang tinggal mendekripsi c<sup>*</sup> secara trivial untuk mengetahui bit b.</p>
<h4>Batas Cakupan</h4>
  <p>Variasi definisi keamanan seperti NM-CCA2 atau keamanan multi-pengguna (multi-user security) diserahkan ke literatur pascasarjana.</p>
<h4>Keterkaitan</h4>
  <p>Memberikan definisi presisi bagi analisis reduksi pada Subbab 17.D. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; §13.1; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>D. Arah reduction</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan teknik pembuktian dengan reduksi (proof by reduction) serta menjaga agar arah reduksi tidak pernah terbalik saat membaca literatur keamanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menyusun arah reduksi kontrapositif: mengubah pemecah skema (mis. pemalsu PSS) menjadi pemecah masalah dasar (mis. RSAP).</p>
<h4>Poin bahasan</h4>
  <p>• Prinsip reduksi: 'Jika ada penyerang A yang memecahkan skema S, maka kita dapat membangun B yang memecahkan asumsi P'; • posisi simulator/reduksi sebagai pembungkus A; • konsekuensi kontrapositif (P sulit ⇒ S aman).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Bukti dengan reduksi membangun sebuah algoritma perantara (reduksi) B yang menggunakan penyerang sukses A terhadap skema S sebagai subrutin untuk memecahkan masalah dasar P (seperti RSAP atau Pemfaktoran).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan ada penyerang A yang memenangkan permainan keamanan skema S dengan peluang tak terabaikan. 2) Bangun algoritma B yang menerima tantangan masalah dasar P, mensimulasikan lingkungan/orakel untuk A, lalu mengekstrak solusi P dari keluaran A. 3) Karena P diasumsikan sulit, keberadaan A mustahil sehingga S terbukti aman (secara bersyarat).</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan keamanan RSASSA-PSS terhadap EUF-CMA (di Model Orakel Acak), reduksi B menerima tantangan RSAP (n, e, y) dan harus mencari y<sup>1/e</sup> mod n. B menyamar sebagai penantang bagi pemalsu PSS A dan mengendalikan jawaban fungsi hash acak sehingga saat A berhasil memalsukan tanda tangan (M<sup>*</sup>, S<sup>*</sup>), B dapat mengekstrak akar ke-e dari y melalui S<sup>*</sup>. Latihan: jika B berhasil mengubah pemecah skema X menjadi pemecah Masalah Pemfaktoran, manakah yang lebih aman atau minimal sekuat yang lain: skema X atau Masalah Pemfaktoran? Kunci: keamanan X dijamin oleh kekerasan Pemfaktoran (Pemfaktoran sulit ⇒ X aman).</p>
<h4>Batas Cakupan</h4>
  <p>Perbedaan keketatan reduksi (tight vs loose reduction yang kehilangan faktor jumlah kueri q<sub>H</sub> atau q<sub>S</sub>) dicatat sebagai bahan evaluasi parameter panjang kunci lanjutan.</p>
<h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 17.A–17.C; dirangkum dalam peta klaim terbuka pada Subbab 17.E. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; §13.1; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
<details>
<summary><h3>E. Daftar klaim terbuka</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan inventaris jujur mengenai masalah-masalah terbuka dan batas klaim dalam teori keamanan RSA agar pembaca terhindar dari klaim berlebihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fakta yang sudah terbukti secara matematis dari pertanyaan terbuka maupun keterbatasan Model Orakel Acak.</p>
<h4>Poin bahasan</h4>
  <p>• Masalah terbuka Pemfaktoran vs RSAP; • status Model Orakel Acak (ROM) sebagai heuristik saat hash konkret (SHA-256) menggantikan orakel ideal; • ketidaksamaan kekuatan antar-asumsi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dalam teori kriptografi RSA, hingga kini masih terbuka apakah memecahkan RSAP sama sulitnya dengan memfaktorkan n, dan bukti keamanan OAEP maupun PSS bergantung pada Model Orakel Acak yang memperlakukan fungsi hash sebagai fungsi acak ideal.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Catat tiga klaim terbuka/bersyarat utama: (a) RSAP ≤ Pemfaktoran terbukti, tetapi Pemfaktoran ≤ RSAP masih terbuka; (b) OAEP/PSS terbukti aman di ROM, belum di model standar tanpa modifikasi; (c) RSA kuat (Strong RSA) adalah asumsi tambahan yang lebih kuat dari RSAP biasa. 2) Hindari menyatakan 'RSA terbukti aman mutlak'.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Sebagai contoh kehati-hatian klaim: kalimat 'Keamanan RSASSA-PSS terbukti setara dengan pemfaktoran bilangan bulat tanpa asumsi tambahan' adalah keliru karena dua hal: pertama, reduksi PSS mengarah ke RSAP (bukan langsung ke pemfaktoran); kedua, reduksi tersebut menggunakan Model Orakel Acak. Latihan: sebutkan dua syarat asumsi yang menopang bukti keamanan RSAES-OAEP. Kunci: (1) kekerasan masalah RSA (RSAP), dan (2) Model Orakel Acak (ROM).</p>
<h4>Batas Cakupan</h4>
  <p>Skema berbasis pemfaktoran yang memang memiliki reduksi dua arah langsung ke pemfaktoran (seperti skema Rabin m<sup>2</sup> mod n) disinggung hanya sebagai pembanding teoretis.</p>
<h4>Keterkaitan</h4>
  <p>Menutup kajian asumsi; berlanjut ke algoritma pemfaktoran (Bab 18), serangan matematis (Bab 19), dan standar/implementasi (Bab 20), lalu audit kunci dan contoh (Bab 21–22). Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3, Bab 7 &amp; §13.1; Boneh &amp; Shoup (2023), <i>A Graduate Course in Applied Cryptography</i>, Bagian II.</p>
</details>
</details>


<details>
<summary><h2>Bab 18: Algoritma pemfaktoran bilangan bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan metode pemfaktoran klasik dan modern yang relevan untuk memahami asumsi keamanan RSA. Fokusnya adalah prinsip matematis, prasyarat, dan batas kinerja; bukan instruksi untuk menyerang sistem nyata.</p>
<details>
<summary><h3>A. Pembagian coba dan metode Fermat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan pembagian coba sebagai metode dasar serta identitas selisih dua kuadrat yang menjadi dasar metode Fermat. Kedua metode efektif terutama untuk bilangan kecil atau faktor yang memiliki struktur tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan batas pembagian coba hingga akar kuadrat dan menerapkan identitas N = a² − b² untuk memperoleh faktor pada contoh semiprima kecil.</p>
<h4>Poin bahasan</h4><p>• Pembagi prima yang perlu diuji hanya sampai ⌊√N⌋; • identitas N = (a − b)(a + b); • pengaruh kedekatan dua faktor terhadap jumlah langkah Fermat; • perbedaan demonstrasi bilangan kecil dan keamanan modulus kriptografis.</p>
<h4>Definisi &amp; notasi</h4><p>N adalah bilangan komposit yang hendak difaktorkan; a dan b bilangan bulat dengan a² − b² = N. Pembagian coba menguji prima ℓ dengan 2 ≤ ℓ ≤ √N. Metode Fermat mencari a ≥ ⌈√N⌉ sehingga a² − N merupakan kuadrat sempurna b².</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk pembagian coba, uji kandidat prima ℓ secara berurutan hingga ℓ² &gt; N. 2) Untuk Fermat, mulai a = ⌈√N⌉; hitung Δ = a² − N. 3) Jika Δ = b², keluarkan faktor a − b dan a + b; jika bukan kuadrat, naikkan a satu satuan dan ulangi. 4) Verifikasi hasil dengan mengalikan kedua faktor.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 8051, √N sekitar 89,73. Metode Fermat mulai dari a = 90 dan memperoleh 90² − 8051 = 49 = 7²; faktor yang dihasilkan ialah 90 − 7 = 83 dan 90 + 7 = 97, sehingga 8051 = 83 × 97. Latihan: gunakan identitas yang sama untuk memeriksa apakah 595 dapat ditulis sebagai selisih dua kuadrat dengan a = 25. Kunci: 25² − 595 = 30 bukan kuadrat sempurna; lanjutkan pencarian a, jangan menyimpulkan tidak dapat difaktorkan hanya dari satu percobaan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas optimasi implementasi pembagian coba atau pembuktian lengkap kompleksitas metode faktorisasi. Metode Fermat tidak efisien secara umum bila faktor-faktor N berjauhan.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar intuitif sebelum Pollard rho dan p − 1 pada Subbab 18.B serta sebelum pembahasan GNFS pada Subbab 18.D. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Bab 3; Lenstra &amp; Verheul (2000), <i>Selecting Cryptographic Key Sizes</i>.</p>
</details>
<details>
<summary><h3>B. Algoritma Pollard rho dan Pollard p − 1</h3></summary>
<p><strong>Catatan:</strong> Dua metode ini memanfaatkan sifat siklus pada barisan modulo dan kelicinan faktor prima dikurangi satu. Keberhasilan bergantung pada struktur faktor, bukan semata-mata ukuran N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan ide Pollard rho dari Pollard p − 1 dan menjelaskan mengapa keduanya dapat menemukan faktor nontrivial tanpa menguji seluruh pembagi.</p>
<h4>Poin bahasan</h4><p>• Barisan iteratif modulo N dan deteksi siklus pada Pollard rho; • FPB selisih dua nilai barisan dengan N; • sifat p − 1 yang hanya memiliki faktor prima kecil pada Pollard p − 1; • parameter batas B dan kemungkinan hasil trivial gcd = 1 atau gcd = N.</p>
<h4>Definisi &amp; notasi</h4><p>Pollard rho membentuk barisan x<sub>i+1</sub> = f(x<sub>i</sub>) mod N dan memeriksa gcd(|x<sub>i</sub> − x<sub>j</sub>|, N). Pollard p − 1 menggunakan pangkat M yang dibangun dari pangkat prima hingga batas B, lalu menghitung gcd(a<sup>M</sup> − 1, N).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada rho, pilih fungsi iterasi dan titik awal; perbarui nilai modulo N; hitung FPB selisih terhadap nilai pembanding. 2) Pada p − 1, pilih basis a dan batas B; bentuk M sebagai kelipatan pangkat prima yang diperlukan; hitung g = gcd(a<sup>M</sup> − 1, N). 3) Jika 1 &lt; g &lt; N, g adalah faktor nontrivial; jika g = 1 atau N, ubah parameter atau gunakan metode lain.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 299 = 13 × 23, pilih a = 2 dan batas B = 4, sehingga M = lcm(1, 2, 3, 4) = 12. Karena 2<sup>12</sup> mod 299 = 209, diperoleh gcd(209 − 1, 299) = gcd(208, 299) = 13. Contoh ini menunjukkan kondisi ketika 13 − 1 = 12 memiliki faktor-faktor prima kecil. Latihan: jelaskan mengapa hasil gcd = N tidak boleh langsung dilaporkan sebagai faktor. Kunci: gcd = N hanya menunjukkan seluruh N membagi selisih; belum memisahkan faktor nontrivial.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan batas B universal atau menjanjikan keberhasilan untuk semua semiprima. Pemilihan parameter dan implementasi algoritma faktorisasi dibahas sebagai objek analisis, bukan sebagai metode untuk mengakses sistem pihak lain.</p>
<h4>Keterkaitan</h4><p>Mengembangkan konsep FPB pada Bab 2 dan memberi pembanding bagi quadratic sieve serta GNFS. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Bab 3; Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>.</p>
</details>
<details>
<summary><h3>C. Quadratic sieve dan relasi kuadrat</h3></summary>
<p><strong>Catatan:</strong> Quadratic sieve mencari kongruensi dua kuadrat modulo N melalui pengumpulan relasi yang faktornya berasal dari basis faktor kecil. Kekuatan metode ini berasal dari penggabungan banyak relasi secara aljabar linear modulo dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur basis faktor, relasi smooth, eliminasi paritas eksponen, dan pemulihan faktor melalui FPB.</p>
<h4>Poin bahasan</h4><p>• Nilai x² − N dan kelicinan terhadap basis faktor; • vektor paritas eksponen prima; • kombinasi relasi untuk membentuk hasil kali kuadrat; • penyelesaian sistem linear atas F₂; • pemeriksaan gcd dari selisih dan jumlah akar.</p>
<h4>Definisi &amp; notasi</h4><p>Bilangan disebut B-smooth bila seluruh faktor primanya tidak melebihi B. Basis faktor memuat prima yang dipakai untuk memfaktorkan nilai x² − N. Kombinasi relasi dengan jumlah eksponen genap menghasilkan kongruensi X² ≡ Y² (mod N).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan N dan basis faktor. 2) Kumpulkan pasangan (x, x² − N) yang nilai keduanya dapat difaktorkan atas basis tersebut. 3) Catat vektor eksponen modulo dua. 4) Cari kombinasi vektor yang jumlahnya nol di F₂. 5) Bentuk X dan Y sehingga X² ≡ Y² (mod N), lalu hitung gcd(X − Y, N) dan gcd(X + Y, N).</p>
<h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi inti kongruensi kuadrat, 2² = 4 dan 9² = 81 ≡ 4 (mod 77). Maka gcd(9 − 2, 77) = 7 dan gcd(9 + 2, 77) = 11, sehingga 77 = 7 × 11. Ini adalah ilustrasi tahap pemulihan faktor, bukan seluruh proses pengumpulan relasi quadratic sieve. Latihan: mengapa satu kongruensi kuadrat dapat menghasilkan gcd trivial? Kunci: jika X ≡ Y atau X ≡ −Y untuk semua faktor prima modulo N, salah satu gcd dapat sama dengan 1 atau N.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan seluruh optimasi large-prime variation atau implementasi sparse linear algebra. Contoh kecil hanya menerangkan mekanisme matematis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca memahami metode sieve yang lebih maju pada Subbab 18.D. Sumber: Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, Bab 3; Lenstra &amp; Verheul (2000), <i>Selecting Cryptographic Key Sizes</i>.</p>
</details>
<details>
<summary><h3>D. General Number Field Sieve (GNFS)</h3></summary>
<p><strong>Catatan:</strong> GNFS merupakan metode klasik umum paling efisien yang diketahui untuk memfaktorkan bilangan bulat sangat besar pada rentang yang relevan bagi modulus RSA. Prosesnya menggabungkan teori bilangan aljabar, pengumpulan relasi, dan aljabar linear berskala besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengurutkan tahap utama GNFS dan menjelaskan mengapa kompleksitasnya subeksponensial, bukan polinomial dalam panjang bit masukan.</p>
<h4>Poin bahasan</h4><p>• Pemilihan polinomial dan pasangan bilangan; • penyaringan relasi pada sisi rasional dan aljabar; • pengumpulan relasi smooth; • aljabar linear untuk menemukan ketergantungan; • konstruksi kongruensi kuadrat dan pemulihan faktor dengan FPB.</p>
<h4>Definisi &amp; notasi</h4><p>GNFS adalah General Number Field Sieve. Notasi L<sub>N</sub>[α,c] merangkum keluarga kompleksitas subeksponensial: L<sub>N</sub>[α,c] = exp((c + o(1))(ln N)<sup>α</sup>(ln ln N)<sup>1−α</sup>). Untuk GNFS, bentuk heuristik umumnya memakai α = 1/3 dan c = (64/9)<sup>1/3</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih polinomial yang cocok dengan representasi N. 2) Lakukan sieve untuk memperoleh pasangan yang normanya smooth pada kedua sisi. 3) Susun vektor eksponen dan selesaikan ketergantungan linear modulo dua. 4) Bentuk dua kuadrat yang kongruen modulo N. 5) Gunakan FPB untuk memperoleh faktor; ulangi dengan relasi berbeda bila hasilnya trivial.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam analisis sebuah modulus RSA besar, peneliti tidak cukup menghitung banyaknya digit N. Mereka harus memperhitungkan parameter GNFS, ukuran basis faktor, jumlah relasi, biaya sieve terdistribusi, dan biaya aljabar linear. Latihan: apakah bentuk L<sub>N</sub>[1/3,c] berarti algoritma GNFS berjalan dalam waktu polinomial terhadap log₂N? Kunci: tidak; eksponen 1/3 pada ln N menunjukkan pertumbuhan subeksponensial, bukan polinomial.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menyajikan implementasi GNFS, pemilihan polinomial numerik, atau estimasi biaya komputasi terkini untuk sebuah modulus tertentu. Nilai konstanta heuristik bukan prediksi waktu universal.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar penilaian kekuatan keamanan klasik pada Subbab 18.E dan menghubungkan teori pemfaktoran dengan asumsi RSA pada Bab 17. Sumber: Lenstra &amp; Verheul (2000), <i>Selecting Cryptographic Key Sizes</i>; Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>.</p>
</details>
<details>
<summary><h3>E. Kompleksitas, catatan faktorisasi, dan estimasi keamanan</h3></summary>
<p><strong>Catatan:</strong> Ukuran modulus, algoritma terbaik yang diketahui, biaya perangkat keras, dan kekuatan keamanan adalah konsep terkait tetapi tidak identik. Penilaian harus menyebut model komputasi, tanggal, dan asumsi yang digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan panjang modulus, kompleksitas algoritma faktorisasi, dan security strength serta menghindari klaim bahwa satu ukuran kunci menjamin keamanan tanpa batas waktu.</p>
<h4>Poin bahasan</h4><p>• Perbandingan waktu eksponensial, polinomial, dan subeksponensial; • estimasi keamanan klasik untuk ukuran modulus RSA; • pengaruh kemajuan algoritma dan perangkat keras; • perbedaan catatan faktorisasi publik dan kemampuan memecahkan modulus produksi; • keterbatasan model biaya dan proyeksi.</p>
<h4>Definisi &amp; notasi</h4><p>Security strength adalah estimasi tingkat kesulitan serangan dalam bit menurut model dan panduan tertentu. Ia bukan jumlah operasi literal yang harus dilakukan GNFS. Panjang modulus n diukur dalam bit, sedangkan biaya faktorisasi dipengaruhi struktur bilangan, algoritma, dan sumber daya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat panjang modulus dalam bit. 2) Gunakan tabel kekuatan keamanan dari versi panduan yang relevan. 3) Identifikasi algoritma faktorisasi terbaik yang berlaku untuk kelas bilangan tersebut. 4) Pisahkan estimasi asimtotik, benchmark empiris, dan biaya proyeksi. 5) Cantumkan tanggal serta batas model saat melaporkan hasil.</p>
<h4>Contoh &amp; latihan</h4><p>Panduan NIST SP 800-57 Part 1 Rev. 5 memetakan RSA-2048 sekitar 112 bit dan RSA-3072 sekitar 128 bit kekuatan klasik. Pemetaan ini tidak berarti GNFS harus menjalankan tepat 2<sup>112</sup> atau 2<sup>128</sup> operasi. Latihan: sebuah laporan menyebut “RSA-2048 memiliki keamanan 112 bit, jadi GNFS pasti memerlukan 2<sup>112</sup> operasi.” Apa koreksinya? Kunci: 112 bit adalah estimasi kekuatan keamanan komparatif, bukan hitungan operasi GNFS yang pasti.</p>
<h4>Batas Cakupan</h4><p>Nilai kekuatan keamanan harus diperiksa kembali pada publikasi resmi terbaru sebelum penerbitan atau penerapan. Subbab ini tidak memberi rekomendasi kunci untuk sistem tertentu.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian algoritma faktorisasi dan menjadi prasyarat bagi serangan matematis RSA pada Bab 19 serta jadwal transisi pada Bab 20. Sumber: NIST SP 800-57 Part 1 Rev. 5 (2020); Lenstra &amp; Verheul (2000), <i>Selecting Cryptographic Key Sizes</i>; NIST IR 8547 (2026).</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Serangan matematis terhadap RSA dan oracle bantalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan pemfaktoran modulus dari serangan yang mengeksploitasi eksponen, relasi pesan, atau perilaku skema. Serangan dijelaskan sebagai model analitis dan dasar mitigasi, bukan sebagai petunjuk menyerang layanan nyata.</p>
<details>
<summary><h3>A. Serangan broadcast pada eksponen publik kecil</h3></summary>
<p><strong>Catatan:</strong> Serangan broadcast Håstad memperlihatkan bahwa RSA mentah dengan eksponen publik kecil dan pesan representatif yang sama dapat gagal ketika pesan dikirim kepada beberapa penerima tanpa pengodean acak yang aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat serangan broadcast dan menjelaskan peran Teorema Sisa Tiongkok serta akar pangkat bulat.</p>
<h4>Poin bahasan</h4><p>• Penggunaan pesan representatif yang identik; • eksponen publik kecil e; • modulus penerima yang saling relatif prima; • rekonstruksi m<sup>e</sup> melalui CRT; • syarat m<sup>e</sup> lebih kecil daripada hasil kali modulus.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk e penerima, setiap ciphertext mentah c<sub>i</sub> = m<sup>e</sup> mod n<sub>i</sub>. Jika modulus n<sub>i</sub> saling relatif prima dan 0 ≤ m<sup>e</sup> &lt; ∏n<sub>i</sub>, CRT dapat merekonstruksi bilangan bulat m<sup>e</sup> secara utuh.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi bahwa pesan representatif yang sama dipakai pada beberapa modulus. 2) Terapkan CRT untuk memperoleh C yang kongruen dengan semua c<sub>i</sub>. 3) Periksa syarat C = m<sup>e</sup> sebagai bilangan bulat tanpa pelipatan modulo. 4) Ambil akar pangkat e bulat dan verifikasi dengan menaikkan kembali hasilnya ke pangkat e.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk e = 3 dan pesan edukatif m = 2, tiga modulus semiprima yang saling relatif prima dapat dipilih sebagai n₁ = 55, n₂ = 391, dan n₃ = 1189. Karena m³ = 8 lebih kecil daripada n₁n₂n₃, ciphertext mentah pada ketiga penerima memuat residu 8; CRT memulihkan 8 dan akar pangkat tiga bulat menghasilkan m = 2. Latihan: apakah argumen ini langsung berlaku bila setiap enkripsi memakai OAEP dengan seed acak yang berbeda? Kunci: tidak; representasi pesan yang dienkripsi tidak lagi identik sehingga syarat utama serangan broadcast gagal.</p>
<h4>Batas Cakupan</h4><p>Contoh ini hanya menerangkan kelemahan RSA mentah. Serangan tidak boleh digeneralisasi menjadi klaim bahwa semua penggunaan eksponen kecil atau semua skema RSA otomatis dapat dipatahkan.</p>
<h4>Keterkaitan</h4><p>Menerapkan CRT dari Bab 4 dan mengembangkan kelemahan RSA mentah pada Bab 11–13. Sumber: Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>; Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3.</p>
</details>
<details>
<summary><h3>B. Eksponen privat kecil dan serangan Wiener</h3></summary>
<p><strong>Catatan:</strong> Pemilihan eksponen privat yang terlalu kecil dapat membuka peluang pemulihan d melalui pendekatan pecahan berlanjut. Batas serangan bergantung pada asumsi tentang faktor p dan q serta bentuk parameter RSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa eksponen privat yang terlalu kecil berisiko dan mengidentifikasi peran pecahan berlanjut dalam serangan Wiener.</p>
<h4>Poin bahasan</h4><p>• Relasi ed ≡ 1 (mod φ(n)); • pendekatan rasional terhadap k/d; • pecahan berlanjut dari e/n; • syarat teoretis Wiener untuk modulus dengan faktor seimbang; • perbedaan nilai d yang sah dan d yang aman.</p>
<h4>Definisi &amp; notasi</h4><p>Karena ed − 1 = kφ(n), rasio e/n dapat mendekati k/d ketika n dan φ(n) berdekatan relatif terhadap ukurannya. Pecahan berlanjut menghasilkan kandidat konvergen k/d. Pada kondisi klasik Wiener, d yang lebih kecil dari kira-kira n<sup>1/4</sup>/3 dapat dipulihkan dengan asumsi faktor p dan q seimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tuliskan ed − kφ(n) = 1. 2) Hubungkan e/n dengan k/d menggunakan kedekatan φ(n) terhadap n. 3) Bentuk konvergen pecahan berlanjut e/n. 4) Uji kandidat d dengan memeriksa apakah ed − 1 habis dibagi oleh kandidat φ(n), lalu verifikasi faktor yang dihasilkan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan suatu rancangan memilih d jauh lebih kecil daripada batas sekitar n<sup>1/4</sup>/3 pada kondisi Wiener. Walaupun gcd(e, φ(n)) = 1 dan ed ≡ 1 (mod φ(n)) benar, kebenaran relasi tersebut tidak menjamin d aman. Latihan: apakah semua kunci RSA dengan d lebih kecil dari n<sup>1/4</sup>/3 pasti dapat dipulihkan? Kunci: tidak; batas Wiener adalah hasil bersyarat dengan asumsi tertentu, bukan klasifikasi universal untuk semua modulus.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan implementasi pemulihan kunci untuk sistem pihak ketiga atau memperluas batas Wiener ke varian serangan yang memiliki syarat berbeda.</p>
<h4>Keterkaitan</h4><p>Mengembangkan relasi kunci pada Bab 5 dan asumsi keamanan pada Bab 17. Sumber: Wiener (1990), <i>Cryptanalysis of Short RSA Secret Exponents</i>; Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>.</p>
</details>
<details>
<summary><h3>C. Modulus bersama, pesan terkait, dan akar kecil</h3></summary>
<p><strong>Catatan:</strong> Penggunaan ulang modulus atau struktur relasi pesan dapat membuka serangan aljabar yang tidak memerlukan pemfaktoran langsung. Coppersmith mengembangkan metode untuk menemukan akar kecil persamaan polinomial modulo bilangan komposit tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan serangan modulus bersama dari serangan pesan terkait dan menjelaskan mengapa struktur tambahan pada pesan dapat mengurangi keamanan RSA.</p>
<h4>Poin bahasan</h4><p>• Dua eksponen publik pada modulus yang sama; • identitas Bézout untuk eksponen yang relatif prima; • pesan yang memiliki relasi aljabar; • akar kecil modulo n; • syarat khusus dan batas hasil Coppersmith.</p>
<h4>Definisi &amp; notasi</h4><p>Serangan modulus bersama mempertimbangkan ciphertext c₁ = m<sup>e₁</sup> mod n dan c₂ = m<sup>e₂</sup> mod n dengan gcd(e₁,e₂) = 1. Identitas u e₁ + v e₂ = 1 dapat menghubungkan ciphertext dengan m jika m merupakan unit modulo n dan invers yang diperlukan tersedia. Metode Coppersmith menargetkan akar kecil dari persamaan polinomial dengan batas yang bergantung pada derajat dan struktur modulus.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat apakah modulus n dipakai ulang dan apakah pesan representatif sama. 2) Periksa gcd eksponen dan syarat invers modulo n. 3) Untuk pesan terkait, rumuskan polinomial yang menghubungkan pesan. 4) Nyatakan batas akar kecil dan asumsi metode sebelum menarik kesimpulan. 5) Jangan menyebut serangan berhasil bila syarat matematis belum dibuktikan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dua layanan memakai modulus n yang sama untuk pesan m yang sama, tetapi eksponennya e₁ dan e₂ relatif prima, hubungan Bézout dapat memungkinkan pemulihan m pada kondisi unit tertentu. Latihan: apakah dua ciphertext dengan modulus berbeda otomatis memenuhi kondisi serangan modulus bersama? Kunci: tidak; syarat modulus sama merupakan bagian inti model serangan tersebut.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan seluruh teorema Coppersmith atau membahas semua varian serangan pesan terkait. Setiap klaim harus menyebut asumsi ukuran akar, eksponen, dan struktur pesan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sifat aljabar RSA mentah pada Bab 12 dengan model serangan yang lebih khusus. Sumber: Coppersmith (1997), <i>Small Solutions to Polynomial Equations, and Low Exponent RSA Vulnerabilities</i>; Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>.</p>
</details>
<details>
<summary><h3>D. Oracle bantalan: Bleichenbacher dan Manger</h3></summary>
<p><strong>Catatan:</strong> Oracle bantalan muncul ketika perilaku dekripsi mengungkap apakah ciphertext memenuhi format encoding tertentu. Perbedaan pesan kesalahan, waktu respons, atau perilaku protokol dapat menjadi kanal informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan model oracle bantalan dan membedakan serangan Bleichenbacher pada PKCS #1 v1.5 dari serangan Manger terhadap RSA-OAEP.</p>
<h4>Poin bahasan</h4><p>• Validasi format encoding setelah dekripsi; • respons valid/tidak valid sebagai oracle; • serangan adaptive chosen-ciphertext; • risiko detail kesalahan dan perilaku berbeda; • alasan implementasi decoding menjadi bagian keamanan skema.</p>
<h4>Definisi &amp; notasi</h4><p>Oracle bantalan adalah antarmuka yang mengungkap satu bit atau kategori informasi tentang validitas hasil decoding. Dalam serangan adaptif, penyerang memilih ciphertext berikutnya berdasarkan respons sebelumnya. Bleichenbacher meneliti PKCS #1 v1.5; Manger menunjukkan serangan terhadap implementasi OAEP yang membocorkan informasi melalui perilaku decoding.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Definisikan keluaran oracle yang dapat diamati. 2) Identifikasi apakah respons bergantung pada kelas hasil dekripsi. 3) Analisis apakah respons tersebut dapat membatasi rentang plaintext. 4) Mitigasi dengan validasi menyeluruh, respons eksternal yang seragam, dan pustaka yang mengikuti spesifikasi; jangan mengungkap tahap kegagalan decoding.</p>
<h4>Contoh &amp; latihan</h4><p>Dua pesan kesalahan berbeda—“format bantalan salah” dan “label tidak cocok”—dapat memberi penyerang informasi yang seharusnya tidak tersedia. Latihan: mengapa menyamakan teks pesan kesalahan saja belum tentu cukup? Kunci: waktu respons, kode status, koneksi yang diputus, log yang dapat diamati, atau perilaku retry masih dapat membedakan jalur internal.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan urutan kueri atau skrip untuk menyerang endpoint nyata. Pembahasan dibatasi pada model ancaman, sejarah akademik, dan prinsip mitigasi.</p>
<h4>Keterkaitan</h4><p>Mengembangkan batas implementasi OAEP pada Bab 14 dan prinsip keamanan skema pada Bab 17. Sumber: Moriarty dkk. (2016), <i>RFC 8017</i>, §7 dan §10; Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>.</p>
</details>
<details>
<summary><h3>E. Model ancaman dan pertahanan berlapis</h3></summary>
<p><strong>Catatan:</strong> Serangan RSA tidak dapat dinilai hanya dari ukuran modulus. Model harus menjelaskan akses penyerang, penggunaan ulang kunci, skema encoding, karakteristik pesan, dan informasi samping yang tersedia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun matriks sederhana yang menghubungkan kondisi serangan RSA dengan kontrol pencegahan atau deteksi yang relevan.</p>
<h4>Poin bahasan</h4><p>• Serangan matematis terhadap parameter; • serangan terhadap skema dan padding; • serangan terhadap implementasi; • pemisahan kunci menurut fungsi; • penggunaan OAEP/PSS dan pustaka kriptografi yang dipelihara.</p>
<h4>Definisi &amp; notasi</h4><p>Model ancaman menyatakan aset, kemampuan penyerang, antarmuka yang dapat diamati, asumsi kriptografis, dan dampak. Pertahanan berlapis menggabungkan parameter yang sesuai, skema terstandar, implementasi tahan saluran samping, dan pengelolaan kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan apakah penyerang hanya melihat ciphertext, dapat memilih plaintext/ciphertext, atau dapat mengamati implementasi. 2) Catat apakah modulus atau pesan dipakai ulang. 3) Cocokkan kondisi itu dengan keluarga serangan. 4) Tetapkan mitigasi pada lapisan matematis, skema, implementasi, dan operasional. 5) Uji ulang dengan test vector serta evaluasi keamanan independen.</p>
<h4>Contoh &amp; latihan</h4><p>RSA mentah deterministik gagal memberikan kerahasiaan semantik; RSAES-OAEP mengatasi kelas kelemahan tersebut bila dipakai sesuai asumsi dan implementasinya tidak membocorkan oracle decoding. Latihan: apakah OAEP dapat memperbaiki kunci privat yang telah bocor? Kunci: tidak; encoding tidak menggantikan kerahasiaan kunci privat atau pengelolaan kunci yang benar.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menyatakan satu kontrol dapat menghapus semua risiko. Penilaian keamanan nyata memerlukan konteks sistem, pustaka, konfigurasi, dan pengujian independen.</p>
<h4>Keterkaitan</h4><p>Menutup kajian serangan dan menjadi dasar bab implementasi serta manajemen kunci. Sumber: Katz &amp; Lindell (2020), <i>Introduction to Modern Cryptography</i>, Ed. ke-3; Moriarty dkk. (2016), <i>RFC 8017</i>, §10.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Implementasi, manajemen kunci, dan transisi pascakuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan matematika RSA dengan standar, praktik implementasi, siklus hidup kunci, dan migrasi dari kriptografi kunci publik yang rentan terhadap algoritma Shor. Standar NIST dibahas sesuai yurisdiksi dan tanggal publikasinya, bukan sebagai hukum universal.</p>
<details>
<summary><h3>A. Pembangkitan kunci dan uji keprimaan</h3></summary>
<p><strong>Catatan:</strong> Kunci RSA yang sah memerlukan faktor prima yang dibangkitkan secara acak dan parameter yang memenuhi ketentuan skema. Keberhasilan uji aritmetika pada bilangan kecil tidak dapat menggantikan prosedur pembangkitan kunci kriptografis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguraikan tahapan pembangkitan pasangan kunci RSA dan menjelaskan fungsi sumber acak kriptografis serta uji keprimaan probabilistik.</p>
<h4>Poin bahasan</h4><p>• Sumber entropi dan generator bit acak kriptografis; • kandidat prima p dan q yang independen; • uji keprimaan probabilistik seperti Miller–Rabin; • syarat p ≠ q dan ukuran faktor; • pemeriksaan eksponen publik dan relasi privat.</p>
<h4>Definisi &amp; notasi</h4><p>CSPRNG adalah generator bit yang dirancang untuk menahan prediksi oleh penyerang. Uji Miller–Rabin memberikan hasil probable-prime dengan tingkat kesalahan yang bergantung pada jumlah basis uji dan asumsi pemilihannya. Untuk RSA dua-prima, n = pq dengan p dan q prima berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan generator acak kriptografis dari modul tepercaya. 2) Bangkitkan kandidat p dan q sesuai ukuran serta batas standar. 3) Jalankan uji keprimaan dan syarat tambahan yang diwajibkan skema. 4) Tolak p = q atau pasangan yang tidak memenuhi syarat eksponen. 5) Hitung n dan parameter privat; lakukan pemeriksaan konsistensi sebelum kunci dipakai.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk demonstrasi, p = 31 dan q = 37 menghasilkan n = 1147, tetapi ukuran ini hanya cocok untuk latihan. Latihan: apakah satu kali hasil probable-prime Miller–Rabin membuktikan prima secara deterministik untuk semua ukuran masukan? Kunci: tidak; jaminan uji probabilistik bergantung pada jumlah dan pemilihan basis, sedangkan standar pembangkitan kunci menentukan prosedur yang diterima.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan kode pembangkit kunci produksi atau parameter uji yang dapat menggantikan persyaratan versi standar terkini. Gunakan implementasi pustaka yang tervalidasi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan syarat kunci pada Bab 1–5 dengan kontrol operasional dan standar pada Bab 20.E. Sumber: NIST FIPS 186-5 (2023), §5; NIST SP 800-56B Rev. 2 (2019); Moriarty dkk. (2016), <i>RFC 8017</i>, §3.</p>
</details>
<details>
<summary><h3>B. Kunci privat, CRT, dan blinding</h3></summary>
<p><strong>Catatan:</strong> Representasi CRT dapat mempercepat operasi privat RSA, tetapi implementasinya menambah risiko bila hasil perhitungan antara tidak dilindungi dan tidak diverifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan representasi kunci privat sederhana (n,d) dari representasi CRT dan menjelaskan alasan penggunaan blinding serta verifikasi hasil.</p>
<h4>Poin bahasan</h4><p>• Parameter dP, dQ, dan qInv; • reduksi eksponen modulo p − 1 dan q − 1; • penggabungan hasil dengan CRT; • blinding untuk mengurangi kebocoran korelasi masukan-waktu; • pemeriksaan konsistensi hasil operasi privat.</p>
<h4>Definisi &amp; notasi</h4><p>dP = d mod (p − 1), dQ = d mod (q − 1), dan qInv adalah invers q modulo p pada konvensi RFC 8017. Blinding mengubah masukan operasi privat dengan faktor acak yang dapat dibalik setelah operasi, sehingga masukan yang terlihat oleh operasi eksponensiasi tidak langsung sama dengan masukan asli.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung operasi privat terpisah modulo p dan q. 2) Gabungkan residu menggunakan koefisien CRT yang benar. 3) Terapkan blinding sesuai skema pustaka. 4) Verifikasi hasil operasi privat, misalnya dengan pemeriksaan menggunakan eksponen publik bila sesuai. 5) Lindungi seluruh parameter CRT sebagai rahasia kunci privat.</p>
<h4>Contoh &amp; latihan</h4><p>Jika implementasi CRT memakai qInv yang salah, hasil dekripsi dapat tidak sama dengan operasi RSA yang benar meskipun p, q, dan d tampak valid. Latihan: apakah parameter dP dan dQ boleh dipublikasikan karena hanya berupa reduksi modulo faktor? Kunci: tidak; parameter CRT merupakan bagian representasi kunci privat dan dapat membantu pemulihan informasi rahasia.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kode blinding atau protokol hardware tertentu. Detail representasi dan langkah validasi harus mengikuti pustaka dan profil standar yang digunakan.</p>
<h4>Keterkaitan</h4><p>Menerapkan CRT pada Bab 4 ke representasi kunci privat yang dibahas RFC 8017 §3.2 dan NIST SP 800-56B. Sumber: Moriarty dkk. (2016), <i>RFC 8017</i>, §3.2 dan §5.1.2; NIST SP 800-56B Rev. 2 (2019).</p>
</details>
<details>
<summary><h3>C. Saluran samping dan serangan kesalahan</h3></summary>
<p><strong>Catatan:</strong> Algoritma yang benar secara matematis dapat bocor melalui waktu eksekusi, konsumsi daya, cache, atau respons kesalahan. Implementasi harus melindungi proses komputasi, bukan hanya rumusnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelompokkan saluran samping dan serangan kesalahan pada RSA serta menyebutkan kontrol mitigasi yang relevan.</p>
<h4>Poin bahasan</h4><p>• Timing, cache, dan konsumsi daya; • pola cabang dan akses memori yang bergantung pada bit rahasia; • serangan kesalahan pada operasi CRT; • kebocoran melalui respons decoding; • constant-time, blinding, pemeriksaan hasil, dan respons eksternal seragam.</p>
<h4>Definisi &amp; notasi</h4><p>Saluran samping adalah informasi tidak langsung yang muncul dari pelaksanaan fisik atau perangkat lunak, bukan keluaran matematis resmi. Serangan kesalahan memanfaatkan hasil komputasi yang sengaja atau tidak sengaja terganggu untuk menyimpulkan informasi tentang kunci.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi variabel rahasia yang memengaruhi waktu, cabang, cache, atau operasi CRT. 2) Pastikan jalur implementasi tidak bercabang berdasarkan bit privat secara bocor. 3) Gunakan blinding dan pemeriksaan hasil. 4) Samakan perilaku kesalahan yang terlihat dari luar. 5) Uji dengan evaluasi implementasi dan perangkat yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Jika hasil CRT yang salah akibat gangguan perangkat keras dikirim tanpa pemeriksaan, pasangan hasil itu dapat memberi informasi tentang faktor modulus. Latihan: mengapa pembuktian bahwa m<sup>ed</sup> ≡ m (mod n) tidak cukup untuk menyatakan perangkat aman? Kunci: pembuktian hanya menjamin relasi matematis; ia tidak menguji kebocoran waktu, daya, cache, atau kesalahan implementasi.</p>
<h4>Batas Cakupan</h4><p>Analisis laboratorium, pengukuran daya, elektromagnetik, dan eksploitasi perangkat tertentu berada di luar cakupan. Subbab ini hanya memberi model ancaman dan kontrol pertahanan.</p>
<h4>Keterkaitan</h4><p>Menutup batas model matematis pada Bab 17 dan memperluas pembahasan oracle pada Bab 19.D. Sumber: Kocher (1996), <i>Timing Attacks on Implementations of Diffie-Hellman, RSA, DSS, and Other Systems</i>; Boneh (1999), <i>Twenty Years of Attacks on the RSA Cryptosystem</i>; Moriarty dkk. (2016), <i>RFC 8017</i>, §10.</p>
</details>
<details>
<summary><h3>D. Siklus hidup kunci dan infrastruktur kunci publik</h3></summary>
<p><strong>Catatan:</strong> Keamanan RSA bergantung pada pembangkitan, penyimpanan, distribusi, penggunaan, rotasi, pencabutan, dan pemusnahan kunci. Sertifikat mengikat kunci publik ke identitas melalui kebijakan dan otoritas kepercayaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun tahapan siklus hidup kunci RSA dan menjelaskan peran sertifikat serta validasi rantai kepercayaan.</p>
<h4>Poin bahasan</h4><p>• Inventaris kunci dan pemilik; • penyimpanan serta pembatasan akses kunci privat; • masa berlaku, rotasi, backup, dan pemulihan; • sertifikat X.509 dan otoritas sertifikat; • pencabutan, penghentian, dan pemusnahan kunci.</p>
<h4>Definisi &amp; notasi</h4><p>PKI (Public Key Infrastructure) adalah kerangka kebijakan, peran, sertifikat, dan layanan yang mengelola hubungan antara identitas dan kunci publik. Sertifikat tidak membuktikan bahwa suatu algoritma aman; sertifikat menyatakan ikatan identitas-kunci yang ditandatangani otoritas sesuai kebijakan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat identitas, tujuan, algoritma, ukuran, pemilik, lokasi, dan tanggal kedaluwarsa kunci. 2) Batasi akses privat dan simpan dalam modul yang sesuai risiko. 3) Terbitkan serta validasi sertifikat menurut rantai kepercayaan dan kebijakan. 4) Rotasi atau cabut kunci ketika masa berlaku habis, kompromi terjadi, atau standar berubah. 5) Hancurkan salinan rahasia secara terkendali dan perbarui inventaris.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tanda tangan PSS dapat benar secara matematis terhadap kunci publik yang disediakan penyerang, tetapi aplikasi tetap harus memeriksa apakah sertifikat kunci itu diterbitkan untuk identitas yang diharapkan dan masih berlaku. Latihan: apakah sertifikat yang valid menjamin kunci privat tidak pernah bocor? Kunci: tidak; sertifikat mengikat identitas dan kunci publik, bukan membuktikan keamanan penyimpanan privat.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menggantikan kebijakan PKI organisasi, standar profil sertifikat, atau prosedur pemulihan bencana. Persyaratan bergantung pada yurisdiksi, aplikasi, dan kebijakan kepercayaan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 15–16 tentang tanda tangan dan menghubungkan penggunaan RSA ke standar manajemen kunci. Sumber: NIST SP 800-57 Part 1 Rev. 5 (2020); NIST FIPS 186-5 (2023); Moriarty dkk. (2016), <i>RFC 8017</i>.</p>
</details>
<details>
<summary><h3>E. Standar RSA dan pemisahan tujuan penggunaan</h3></summary>
<p><strong>Catatan:</strong> RSA digunakan dalam skema dan tujuan yang berbeda. Dokumen standar membedakan tanda tangan, key establishment, encoding, representasi kunci, dan pengelolaan kunci; satu pasangan kunci tidak boleh digunakan lintas tujuan tanpa dasar standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan RFC 8017, FIPS 186-5, NIST SP 800-56B, dan SP 800-57 ke fungsi RSA yang masing-masing diaturnya.</p>
<h4>Poin bahasan</h4><p>• RFC 8017: primitif, RSAES-OAEP, RSASSA-PSS, dan format kunci; • FIPS 186-5: pembangkitan dan verifikasi tanda tangan RSA; • SP 800-56B Rev. 2: key establishment berbasis faktorisasi; • SP 800-57: pengelolaan kunci dan kekuatan keamanan; • SP 800-131A: transisi algoritma dan panjang kunci.</p>
<h4>Definisi &amp; notasi</h4><p>RSAES-OAEP adalah skema enkripsi; RSASSA-PSS adalah skema tanda tangan. FIPS 186-5 mengatur tanda tangan digital dan menyatakan pasangan kunci tanda tangan RSA tidak boleh digunakan untuk tujuan lain seperti key establishment. NIST SP 800-56B mengatur skema key establishment berbasis RSA secara terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tentukan apakah kebutuhan adalah enkripsi/key transport atau tanda tangan. 2) Pilih skema yang ditetapkan standar untuk tujuan itu. 3) Periksa parameter, kekuatan keamanan, dan profil interoperabilitas. 4) Pisahkan pasangan kunci untuk tujuan yang berbeda. 5) Dokumentasikan versi standar, yurisdiksi, tanggal, dan batas penerapan.</p>
<h4>Contoh &amp; latihan</h4><p>RSAES-OAEP dan RSASSA-PSS sama-sama memakai primitif RSA tetapi tidak saling menggantikan: OAEP mengodekan pesan untuk enkripsi, sedangkan PSS mengodekan ringkasan untuk tanda tangan. Latihan: bolehkah pasangan kunci yang dibangkitkan untuk tanda tangan RSA menurut FIPS 186-5 digunakan kembali untuk key transport? Kunci: tidak; standar tersebut menetapkan pemisahan tujuan pasangan kunci tanda tangan.</p>
<h4>Batas Cakupan</h4><p>Ringkasan ini tidak menggantikan teks normatif standar. Status kepatuhan harus diperiksa terhadap versi resmi dan ruang lingkup yurisdiksi masing-masing.</p>
<h4>Keterkaitan</h4><p>Mengikat Bab 14 dan Bab 16 ke persyaratan key management serta menyiapkan pembahasan transisi pada Subbab 20.F. Sumber: Moriarty dkk. (2016), <i>RFC 8017</i>; NIST FIPS 186-5 (2023); NIST SP 800-56B Rev. 2 (2019); NIST SP 800-57 Part 1 Rev. 5 (2020).</p>
</details>
<details>
<summary><h3>F. Algoritma Shor dan migrasi pascakuantum</h3></summary>
<p><strong>Catatan:</strong> Algoritma Shor menunjukkan bahwa komputer kuantum berskala kriptografis yang toleran terhadap kesalahan dapat memfaktorkan bilangan besar secara efisien secara asimtotik. NIST telah menerbitkan jadwal transisi dari algoritma kunci publik yang rentan kuantum ke standar pascakuantum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan ancaman Shor terhadap RSA dan membedakan standar pascakuantum untuk key establishment dan tanda tangan digital.</p>
<h4>Poin bahasan</h4><p>• Perubahan kompleksitas faktorisasi pada model kuantum; • perbedaan kemampuan teoretis dan kemampuan perangkat aktual; • risiko harvest-now-decrypt-later untuk kerahasiaan jangka panjang; • FIPS 203 ML-KEM untuk key encapsulation; • FIPS 204 ML-DSA dan FIPS 205 SLH-DSA untuk tanda tangan; • inventaris kriptografi, hybrid, dan crypto agility.</p>
<h4>Definisi &amp; notasi</h4><p>Shor adalah algoritma kuantum yang mengubah faktorisasi menjadi masalah pencarian periode. PQC (post-quantum cryptography) adalah kriptografi yang dirancang untuk bertahan terhadap penyerang kuantum dan klasik. ML-KEM adalah key-encapsulation mechanism; ML-DSA dan SLH-DSA adalah algoritma tanda tangan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Inventaris semua penggunaan RSA, termasuk sertifikat, tanda tangan kode, transport kunci, dan arsip terenkripsi. 2) Kelompokkan data menurut masa kerahasiaan dan dampak kompromi. 3) Prioritaskan sistem sensitif serta risiko harvest-now-decrypt-later. 4) Rencanakan migrasi ke standar PQC yang sesuai fungsi, termasuk uji interoperabilitas dan mode hybrid bila profil mengaturnya. 5) Pertahankan crypto agility dan verifikasi jadwal standar resmi sebelum menetapkan tenggat internal.</p>
<h4>Contoh &amp; latihan</h4><p>NIST IR 8547 final (Oktober 2026) menetapkan bahwa algoritma kunci publik rentan kuantum seperti RSA didepresiasi setelah 2030 dan dilarang dalam standar/pedoman NIST setelah 2035; sistem federal berisiko tinggi memiliki tenggat lebih awal untuk key establishment dan tanda tangan. Ini adalah jadwal NIST/AS, bukan hukum universal bagi semua organisasi. Latihan: standar NIST mana yang menjadi kandidat pengganti untuk key establishment, tanda tangan berbasis kisi, dan tanda tangan berbasis hash? Kunci: FIPS 203 ML-KEM; FIPS 204 ML-DSA; FIPS 205 SLH-DSA.</p>
<h4>Batas Cakupan</h4><p>Buku ini tidak mengklaim komputer kuantum saat ini telah memfaktorkan RSA-2048 dan tidak mengajarkan implementasi ML-KEM/ML-DSA/SLH-DSA. Jadwal NIST dapat diperbarui; pembaca harus memeriksa versi final yang berlaku dan kebijakan yurisdiksi masing-masing.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan keamanan RSA dan menghubungkan asumsi faktorisasi pada Bab 17 dengan audit kunci pada Bab 21–22. Sumber: Moody dkk. (2026), <i>NIST IR 8547: Transition to Post-Quantum Cryptography Standards</i>; NIST FIPS 203, 204, dan 205 (2024); NIST SP 800-56B Rev. 2 (2019).</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Pemeriksaan kunci sebagai struktur aljabar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan daftar periksa sistematis untuk mengaudit konsistensi faktor modulus, ketidakidentikan prima, totien, validitas invers eksponen, serta batas pemeriksaan kunci edukatif.</p>
<details>
<summary><h3>A. Konsistensi faktor n</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memulai penyusunan daftar audit struktural atas sebuah himpunan kunci RSA (p, q, n, φ, e, d) dengan memeriksa keabsahan dan hasil kali faktor prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit apakah n benar-benar merupakan hasil kali dua bilangan prima ganjil p dan q.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan keprimaan p dan q; • verifikasi n == p × q; • penolakan faktor komposit atau faktor bernilai 1 maupun 2.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama audit struktur kunci adalah memverifikasi bahwa p &gt; 2, q &gt; 2, keduanya bilangan prima sejati, dan hasil kali p × q tepat sama dengan modulus n.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Uji keprimaan p dan q. 2) Pastikan p &gt; 2 dan q &gt; 2 (faktor genap p = 2 membuat kunci tidak layak dan mudah dipecahkan). 3) Hitung selisih |n − p × q| dan tolak jika tidak bernilai 0.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Klaim kunci (p, q, n) = (17, 23, 391) lolos karena 17 dan 23 keduanya prima ganjil serta 17 × 23 = 391. Sebaliknya klaim (p, q, n) = (15, 23, 345) gagal karena 15 = 3 × 5 bukan bilangan prima. Latihan: audit klaim (p, q, n) = (2, 31, 62). Kunci: ditolak karena p = 2 bukan prima ganjil (dan langsung terlihat n genap).</p>
<h4>Batas Cakupan</h4>
  <p>Pada kunci produksi ribuan bit, audit keprimaan memakai uji probabilistik Miller–Rabin atau uji deterministik bersyarat; pada buku ini audit difokuskan pada pemeriksaan struktur aljabar.</p>
<h4>Keterkaitan</h4>
  <p>Mengoperasionalkan syarat Bab 1.A dan Bab 3.E menjadi prosedur audit; berlanjut ke Subbab 21.B. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>B. Ketidakidentikan p dan q</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa syarat p ≠ q pada struktur kunci serta mendeteksi degenerasi kuadrat sempurna yang merusak rumus totien dan keamanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketidakidentikan p ≠ q dan menguji secara cepat apakah sebuah modulus n merupakan kuadrat sempurna.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan p ≠ q; • uji akar kuadrat bulat ⌊√n⌋<sup>2</sup> == n untuk mendeteksi p = q tanpa mengetahui faktor; • pengingat jarak |p − q| yang aman.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Struktur kunci RSA mensyaratkan p ≠ q; jika p = q, maka n = p<sup>2</sup> dapat langsung difaktorkan melalui satu operasi akar kuadrat p = √n dan rumus φ(n) = (p − 1)<sup>2</sup> menjadi salah.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jika p dan q tersedia, periksa p != q. 2) Jika hanya n yang tersedia pada audit publik awal, hitung r = ⌊√n⌋ dan tolak bila r<sup>2</sup> == n. 3) Catat peringatan jika |p − q| sangat kecil sehingga rentan metode Fermat.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada n = 529, audit publik segera mendeteksi ⌊√529⌋ = 23 dan 23<sup>2</sup> = 529, sehingga n bukan modulus RSA sah. Pada n = 551 (19 × 29), ⌊√551⌋ = 23 dan 23<sup>2</sup> = 529 ≠ 551, serta p = 19 ≠ q = 29 terpenuhi. Latihan: uji apakah modulus n = 841 lolos pemeriksaan ketidakidentikan faktor prima. Kunci: √841 = 29 (29<sup>2</sup> = 841), sehingga ditolak karena p = q = 29.</p>
<h4>Batas Cakupan</h4>
  <p>Batas jarak minimum |p − q| &gt; 2<sup>nlen/2 − 100</sup> sesuai standar FIPS 186-5 dicatat sebagai rujukan kepatuhan standar.</p>
<h4>Keterkaitan</h4>
  <p>Menyambung Subbab 3.D dan 21.A; menjadi syarat sebelum memeriksa totien pada Subbab 21.C. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>C. Konsistensi totien</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memverifikasi nilai fungsi totien φ(n) dan fungsi Carmichael λ(n) yang dicatat pada struktur kunci privat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit nilai φ(n) terhadap (p − 1)(q − 1) serta memverifikasi hubungan ekuivalen φ(n) = n − p − q + 1.</p>
<h4>Poin bahasan</h4>
  <p>• Verifikasi φ == (p − 1) × (q − 1); • pengecekan konsistensi λ = kpk(p − 1, q − 1); • deteksi kesalahan hitung rumus φ pada catatan kunci.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Nilai totien yang tercatat pada berkas kunci dinyatakan konsisten jika φ = (p − 1)(q − 1); untuk kunci yang memakai eksponen Carmichael, nilai privat d wajib memenuhi e·d ≡ 1 (mod λ(n)) dengan λ(n) = kpk(p − 1, q − 1).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung φ<sub>uji</sub> = (p − 1) × (q − 1) dari faktor yang sudah lolos Subbab 21.A–21.B. 2) Bandingkan dengan φ yang diklaim. 3) Hitung pula λ<sub>uji</sub> = ((p − 1) × (q − 1)) // gcd(p − 1, q − 1) bila audit mendukung format λ.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (p, q) = (23, 31), diperoleh φ<sub>uji</sub> = 22 × 30 = 660 dan λ<sub>uji</sub> = 660 / gcd(22, 30) = 660 / 2 = 330. Jika catatan kunci menuliskan φ = 650, audit langsung menolaknya. Latihan: hitung φ<sub>uji</sub> dan λ<sub>uji</sub> untuk (p, q) = (29, 31). Kunci: φ<sub>uji</sub> = 28 × 30 = 840, gcd(28, 30) = 2, sehingga λ<sub>uji</sub> = 420.</p>
<h4>Batas Cakupan</h4>
  <p>Format kunci privat PKCS #1 v2.2 (RFC 8017 §3.2) tidak menyimpan φ(n) secara eksplisit, melainkan menyimpan (p, q, d<sub>p</sub>, d<sub>q</sub>, q<sub>inv</sub>); namun nilai φ(n) tetap dipakai untuk mengaudit relasi kunci.</p>
<h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 21.B; hasilnya dipakai untuk menguji validitas e dan d pada Subbab 21.D. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>D. Validitas invers e</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa keabsahan eksponen publik e dan pasangan eksponen privat d (serta komponen CRT d<sub>p</sub>, d<sub>q</sub>, q<sub>inv</sub> jika ada).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi syarat rentang, kekoprimaan gcd(e, φ(n)) = 1, dan kongruensi e·d ≡ 1 (mod φ(n)) (atau mod λ(n)).</p>
<h4>Poin bahasan</h4>
  <p>• Syarat 1 &lt; e &lt; φ(n) dan e ganjil; • syarat gcd(e, φ(n)) == 1; • verifikasi (e × d) % φ(n) == 1 dan komponen CRT.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pasangan eksponen (e, d) dinyatakan valid secara aljabar apabila 1 &lt; e &lt; φ(n), 1 &lt; d &lt; φ(n), gcd(e, φ(n)) = 1, dan (e · d) mod φ(n) = 1 (atau minimal mod λ(n) = 1 sesuai konvensi pembangkitan).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa batas 1 &lt; e &lt; φ(n) dan e &gt; 2 (atau e = 3 untuk kunci uji). 2) Verifikasi gcd(e, φ(n)) == 1. 3) Cek (e × d) % φ(n) == 1; jika memakai format CRT, cek juga (e × d<sub>p</sub>) % (p − 1) == 1, (e × d<sub>q</sub>) % (q − 1) == 1, dan (q × q<sub>inv</sub>) % p == 1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada (p, q, n, φ, e, d) = (19, 29, 551, 504, 5, 101): gcd(5, 504) = 1, 5 × 101 = 505 ≡ 1 (mod 504). Untuk komponen CRT: d<sub>p</sub> = 101 mod 18 = 11 (5×11=55≡1 mod 18), d<sub>q</sub> = 101 mod 28 = 17 (5×17=85≡1 mod 28), q<sub>inv</sub> = 29<sup>−1</sup> mod 19 = 2 (29×2=58≡1 mod 19). Latihan: audit apakah (e, d) = (7, 100) sah untuk φ(143) = 120. Kunci: 7 × 100 = 700 ≡ 100 ≠ 1 (mod 120), tidak sah (seharusnya d = 103).</p>
<h4>Batas Cakupan</h4>
  <p>Pemeriksaan serangan kunci lemah spesifik (seperti d terlalu kecil pada serangan Wiener d &lt; n<sup>1/4</sup>/3) dicatat sebagai pemeriksaan tambahan opsional.</p>
<h4>Keterkaitan</h4>
  <p>Menuntaskan pemeriksaan struktur aljabar dari Subbab 21.A–21.C; batas pemeriksaan kunci edukatif dirangkum di Subbab 21.E. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
<details>
<summary><h3>E. Batas pemeriksaan toy key</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menegaskan bahwa lolosnya seluruh pemeriksaan struktur aljabar pada Bab 21.A–21.D untuk kunci edukatif (toy key) hanya membuktikan kebenaran aritmetika, bukan kelayakan produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan status pemeriksaan kunci yang memisahkan 'valid secara aljabar untuk edukasi' dari 'aman untuk produksi'.</p>
<h4>Poin bahasan</h4>
  <p>• Perbedaan validitas aljabar vs kekuatan kriptografis; • pemetaan ukuran modulus ke kekuatan keamanan klasik dan masa transisi yang berlaku; • pelabelan wajib kunci edukatif pada materi ajar.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan struktur aljabar (n = pq, p ≠ q, gcd(e, φ) = 1, ed ≡ 1 mod φ) bersifat perlu tetapi tidak cukup untuk keamanan produksi. Modulus di bawah 2048 bit berada di bawah baseline 112-bit yang dicantumkan NIST SP 800-131A Rev. 2 untuk penggunaan tertentu; modulus yang lebih besar pun tetap harus dinilai menurut skema, masa perlindungan, dan jadwal transisi.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan uji aljabar Subbab 21.A–21.D. 2) Hitung bit_length(n) dan cocokkan dengan tabel kekuatan keamanan yang berlaku. 3) Jika modulus di bawah baseline 112-bit yang dirujuk NIST SP 800-131A Rev. 2, beri label tidak memenuhi baseline tersebut; jika berada di atasnya, jangan otomatis menyebutnya aman—periksa skema, pengelolaan kunci, masa perlindungan, dan jadwal migrasi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci (p, q, n, e, d) = (31, 37, 1147, 7, 463) lolos 100% pemeriksaan Subbab 21.A–21.D, namun bit_length(1147) = 11 bit, sehingga statusnya wajib dicatat sebagai kunci edukatif belaka. Latihan: sebuah kunci RSA memiliki p dan q masing-masing sekitar 512 bit (n sekitar 1024 bit) dan lolos semua cek aljabar; apakah kunci ini layak untuk sertifikat produksi baru? Kunci: tidak; ukurannya berada di bawah baseline 112-bit yang tercantum dalam NIST SP 800-131A Rev. 2. Namun RSA-2048 pun tidak boleh diperlakukan sebagai pilihan jangka panjang tanpa memperhitungkan jadwal transisi NIST IR 8547 (2026).</p>
<h4>Batas Cakupan</h4>
  <p>Standar transisi panjang kunci oleh badan standardisasi (mis. NIST SP 800-57 atau ENISA) dijadikan rujukan eksternal.</p>
<h4>Keterkaitan</h4>
  <p>Menutup Bab 21; seluruh daftar periksa ini diterapkan pada audit contoh menyeluruh di Bab 22. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §3; Menezes, van Oorschot, &amp; Vanstone (1996), <i>Handbook of Applied Cryptography</i>, §8.2.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 22: Audit klaim contoh RSA</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membakukan tata cara pelaporan masukan, verifikasi relasi kunci dan contoh numerik, pengikatan hasil ke teks, pemisahan contoh dari klaim keamanan, serta status verifikasi yang jujur.</p>
<details>
<summary><h3>A. Daftar input contoh</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan aturan pencatatan eksplisit seluruh parameter masukan (p, q, n, e, d, m) sebelum suatu contoh numerik RSA diklaim kebenarannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu mendata enam komponen masukan contoh numerik secara lengkap dan mendeteksi parameter yang hilang atau tidak konsisten.</p>
<h4>Poin bahasan</h4>
  <p>• Daftar periksa masukan wajib: (p, q, n, e, d, m); • konsistensi tipe bilangan bulat dan rentang 0 ≤ m &lt; n; • pemisahan contoh enkripsi mentah dari contoh tanda tangan mentah.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Setiap contoh numerik RSA yang dapat diaudit ulang wajib mencantumkan secara eksplisit himpunan masukan (p, q, n, e, d, m) beserta keterangan operasi yang diuji (enkripsi/dekripsi atau tanda tangan/verifikasi).</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Catat nilai p, q, dan n = p × q. 2) Catat nilai φ(n), e, dan d. 3) Catat pesan masukan m beserta syarat 0 ≤ m &lt; n sebelum menghitung keluaran.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Daftar masukan lengkap: p = 23, q = 29, n = 667, φ(667) = 616, e = 3, d = 411, dan pesan uji m = 85 (0 ≤ 85 &lt; 667). Tanpa mencantumkan p, q, atau d, pembaca tidak dapat memverifikasi relasi kunci dari awal. Latihan: komponen apa yang kurang bila sebuah buku hanya menulis 'Misal n = 323, e = 5, c = 120, maka m = 12' tanpa menyebut d maupun faktornya? Kunci: eksponen privat d (173) dan/atau faktor (p = 17, q = 19) tidak dicantumkan sehingga klaim tidak dapat diaudit langsung.</p>
<h4>Batas Cakupan</h4>
  <p>Subbab ini hanya menata kelengkapan masukan; verifikasi hitung relasi kunci dilakukan pada Subbab 22.B.</p>
<h4>Keterkaitan</h4>
  <p>Memulai bab penutup audit; melanjutkan hasil Bab 21 ke tingkat contoh teks pada Subbab 22.B. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §5.1–§5.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>B. Pemeriksaan relasi kunci</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengaudit setiap persamaan penghubung pada contoh numerik (n = pq, φ = (p − 1)(q − 1), gcd(e, φ) = 1, ed mod φ = 1, dan pemulihan m' = m) sebelum contoh dipublikasikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan verifikasi aritmetika penuh atas contoh numerik buku teks dan menemukan kesalahan ketik atau kesalahan hitung pada contoh.</p>
<h4>Poin bahasan</h4>
  <p>• Uji 5 langkah: prima(p,q) &amp; p≠q, n=pq, φ=(p−1)(q−1), ed≡1 (mod φ), dan (m<sup>e</sup>)<sup>d</sup> ≡ m (mod n); • pelaporan nilai antara c dan m'; • koreksi langsung angka yang menyimpang.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Sebuah contoh numerik dinyatakan valid secara matematis hanya apabila seluruh lima relasi dasar—n = pq, p ≠ q prima, φ = (p − 1)(q − 1), ed ≡ 1 (mod φ), dan D(E(m)) = m—lolos verifikasi eksak.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan pengecekan kunci Subbab 21.A–21.D. 2) Hitung c = m<sup>e</sup> mod n dan catat nilai persisnya. 3) Hitung m' = c<sup>d</sup> mod n dan pastikan m' == m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Mengaudit daftar masukan Subbab 22.A (p = 23, q = 29, n = 667, φ = 616, e = 3, d = 411, m = 85): (1) 23, 29 prima berbeda; (2) 23×29 = 667; (3) 22×28 = 616; (4) 3×411 = 1233 = 2×616 + 1 ≡ 1 (mod 616); (5) c = 85<sup>3</sup> mod 667 = 485 dan m' = 485<sup>411</sup> mod 667 = 85 == 85. Latihan: audit contoh (n, e, d, m) = (187, 7, 23, 42) dengan klaim c = 15. Kunci: 42<sup>7</sup> mod 187 = 15 dan 15<sup>23</sup> mod 187 = 42, sehingga klaim c = 15 adalah BENAR.</p>
<h4>Batas Cakupan</h4>
  <p>Verifikasi numerik tidak menguji kekuatan algoritma hash OAEP/PSS pada contoh bilangan kecil yang modulusnya lebih pendek dari keluaran SHA-256.</p>
<h4>Keterkaitan</h4>
  <p>Menguji masukan Subbab 22.A; mengikat hasil terverifikasi ke dokumentasi pada Subbab 22.C. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §5.1–§5.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>C. Pengikatan hasil ke teks</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengatur cara menuliskan contoh numerik dan rujukan sumber ke dalam naskah buku agar tidak ada angka yang terputus dari asumsi maupun rujukannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyusun narasi contoh yang mengikat setiap angka keluaran pada parameter pembangkitnya beserta batasan berlakunya.</p>
<h4>Poin bahasan</h4>
  <p>• Penulisan eksplisit pasangan (n, e, d) di dekat setiap hasil c atau s; • larangan mengutip angka hasil tanpa mencantumkan modulus n; • penandaan rujukan bab/pasal buku teks yang diverifikasi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pengikatan hasil ke teks berarti setiap angka ciphertext c, tanda tangan s, atau residu terdekripsi m' yang disajikan dalam naskah wajib tertaut langsung ke parameter (n, e, d, m) yang menghasilkannya.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Cantumkan parameter sumber tepat sebelum atau di dalam kalimat hasil (mis. 'untuk (n, e) = (187, 7) dan m = 42, diperoleh c = 15'). 2) Hindari mengganti nilai n di tengah paragraf tanpa pemberitahuan. 3) Pastikan latihan soal menyertakan kunci jawaban yang dihitung dari parameter yang sama.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Penulisan buruk: 'Ciphertext yang dihasilkan adalah 15.' Penulisan terikat teks: 'Dengan modulus n = 187 (11 × 17), eksponen publik e = 7, dan residu m = 42, perpangkatan publik menghasilkan c = 42<sup>7</sup> mod 187 = 15, yang dipulihkan oleh d = 23 menjadi 15<sup>23</sup> mod 187 = 42.' Latihan: perbaiki kalimat berikut agar terikat konteks: 'Nilai inversnya adalah 103.' Kunci: 'Untuk e = 7 dan φ(143) = 120, invers perkalian e modulo φ(143) adalah d = 103.'</p>
<h4>Batas Cakupan</h4>
  <p>Format visualisasi tata letak buku jadi (tipografi, kotak sorotan) berada di luar cakupan blueprint kerangka ini.</p>
<h4>Keterkaitan</h4>
  <p>Menjaga keterlacakan hasil Subbab 22.B; dilanjutkan dengan pemisahan klaim keamanan pada Subbab 22.D. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §5.1–§5.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>D. Pemisahan contoh dan klaim keamanan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan garis pemisah tegas antara demonstrasi aritmetika contoh RSA (yang memakai bilangan kecil dan fungsi mentah) dengan klaim keamanan skema produksi (OAEP untuk enkripsi atau PSS untuk tanda tangan, dengan ukuran modulus, parameter, dan masa pakai yang sesuai panduan mutakhir).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan penafian yang tepat pada setiap contoh edukatif agar pembaca buku tidak menyalahartikan contoh yang berjalan benar sebagai sistem yang aman.</p>
<h4>Poin bahasan</h4>
  <p>• Perbedaan 'kode/hitungan berjalan benar' vs 'skema aman terhadap serangan'; • syarat produksi: ukuran modulus sesuai kekuatan keamanan dan masa perlindungan, OAEP/PSS sesuai tujuan, CSPRNG, blinding, implementasi waktu-konstan, dan pengelolaan kunci; • audit bahasa naskah terhadap klaim hiperbolik.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan sebuah contoh numerik RSA mentah dalam memulihkan m' = m hanya membuktikan kebenaran aljabar (correctness), sama sekali tidak membuktikan keamanan kerahasiaan maupun ketakterpalsuan skema tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa setiap simpulan bab atau kotak contoh: pastikan tidak ada frasa seperti 'data kini aman terenkripsi' pada contoh RSA mentah. 2) Tambahkan catatan eksplisit bahwa contoh hanya menguji primitif matematika. 3) Rujuk Bab 11–16 untuk syarat keamanan produksi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh dengan (n, e, d) = (1147, 7, 463) dan m = 50 menghasilkan c = 50<sup>7</sup> mod 1147 = 69 serta m' = 50 == 50. Meski 100% akurat secara aljabar, sistem ini tidak aman karena: (a) n hanya 11 bit (langsung terfaktor), (b) deterministik (gagal IND-CPA), dan (c) multiplikatif (lunak terhadap CCA). Latihan: sebutkan tiga syarat minimum agar implementasi RSA layak dipertimbangkan untuk produksi. Kunci: (1) ukuran modulus dan masa pakai sesuai panduan keamanan yang berlaku—bukan sekadar ambang tunggal 2048 bit; (2) RSAES-OAEP untuk enkripsi atau RSASSA-PSS untuk tanda tangan sesuai standar; (3) pembangkitan prima dengan sumber acak kriptografis, perlindungan kunci privat, blinding/implementasi tahan saluran samping, dan pemisahan kunci menurut fungsi.</p>
<h4>Batas Cakupan</h4>
  <p>Daftar lengkap kerentanan implementasi perangkat keras (seperti serangan timing Kocher atau Bleichenbacher pada server TLS lama) merupakan topik lanjutan.</p>
<h4>Keterkaitan</h4>
  <p>Menggabungkan pelajaran Bab 11–18 ke dalam aturan audit akhir; ditutup oleh Subbab 22.E. Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §5.1–§5.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
<details>
<summary><h3>E. Status verifikasi yang jujur</h3></summary>
<p><strong>Catatan:</strong> Subbab penutup ini merangkum protokol pelaporan status verifikasi yang jujur atas seluruh isi buku: membedakan hal yang terverifikasi eksak, hal yang bersifat kondisional terhadap asumsi, dan hal yang berada di luar cakupan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan status verifikasi akhir buku secara objektif tanpa melebih-lebihkan jaminan matematis maupun rekayasa.</p>
<h4>Poin bahasan</h4>
  <p>• Kategori 1: terverifikasi eksak (identitas aljabar, CRT, algoritma Euklides, seluruh contoh numerik); • Kategori 2: terbukti bersyarat (keamanan OAEP/PSS di bawah RSAP dan ROM); • Kategori 3: di luar cakupan (analisis laboratorium perangkat tertentu, audit implementasi protokol khusus, dan perancangan internal algoritma PQC).</p>
<h4>Definisi &amp; notasi</h4>
  <p>Status verifikasi yang jujur mengklasifikasikan setiap klaim dalam buku ke dalam tiga tingkat: (1) terbukti dan terhitung eksak, (2) terbukti bersyarat pada asumsi komputasional terbuka, dan (3) berada di luar batas cakupan buku.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>1) Audit seluruh contoh numerik (Bab 1–22) dengan skrip verifikasi eksak dan catat 100% kesesuaiannya. 2) Tandai seluruh klaim keamanan Bab 14, 16, dan 17 dengan asumsi eksplisitnya (Pemfaktoran, RSAP, ROM). 3) Dokumentasikan topik lanjutan yang sengaja tidak dibahas agar pembaca tahu langkah belajar berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Rekap audit buku ini: seluruh 22 bab dan 112 subbab mencakup model dan kebenaran RSA (Bab 1–9), pemfaktoran serta pemulihan kunci (Bab 10 dan 18), kelemahan RSA mentah (Bab 11–13), OAEP dan PSS (Bab 14–16), asumsi keamanan (Bab 17), algoritma faktorisasi (Bab 18), serangan matematis dan oracle (Bab 19), implementasi, pengelolaan kunci, standar, serta transisi pascakuantum (Bab 20), dan pemeriksaan kunci serta audit contoh (Bab 21–22). Setiap contoh numerik yang disebut terverifikasi harus diperiksa ulang secara eksplisit; keberadaan prosedur audit tidak berarti semua angka otomatis tervalidasi. Latihan: klasifikasikan (a) 42<sup>7</sup> mod 187 = 15; (b) jaminan OAEP berdasarkan asumsi dan model pembuktian; (c) klaim keberhasilan serangan daya pada perangkat tertentu tanpa data uji. Kunci: (a) terverifikasi eksak setelah perhitungan; (b) terbukti bersyarat; (c) belum terverifikasi dan di luar cakupan eksperimen buku.</p>
<h4>Batas Cakupan</h4>
  <p>Penutupan buku ini mengunci seluruh ruang lingkup Blueprint Buku 35 pada Kriptografi Kunci Publik RSA tanpa menyisakan klaim yang tidak berdasar.</p>
<h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Bab 1–22 Buku 35 dan menyambungkan pembaca ke buku lanjutan dalam rumpun Terapan &amp; Komputasi (kriptografi kurva eliptik dan kriptanalisis modern). Sumber: Moriarty dkk. (2016), <i>RFC 8017: PKCS #1 v2.2</i>, §5.1–§5.2; Paar &amp; Pelzl (2010), <i>Understanding Cryptography</i>, Bab 7.</p>
</details>
</details>


<h2>Daftar pustaka dan dokumen rujukan</h2>
<ol>
<li>Rivest, R. L., Shamir, A., &amp; Adleman, L. (1978). “A Method for Obtaining Digital Signatures and Public-Key Cryptosystems.” <i>Communications of the ACM</i>, 21(2), 120–126. <a href="https://doi.org/10.1145/359340.359342">https://doi.org/10.1145/359340.359342</a>.</li>
<li>Moriarty, K., Kaliski, B., Jonsson, J., &amp; Rusch, A. (2016). <i>PKCS #1: RSA Cryptography Specifications Version 2.2</i>. RFC 8017, Internet Engineering Task Force. <a href="https://www.rfc-editor.org/rfc/rfc8017">https://www.rfc-editor.org/rfc/rfc8017</a>.</li>
<li>Barker, E., Chen, L., Roginsky, A., Vassilev, A., Davis, R., &amp; Simon, S. (2019). <i>Recommendation for Pair-Wise Key Establishment Using Integer Factorization Cryptography</i>. NIST Special Publication 800-56B Revision 2. <a href="https://doi.org/10.6028/NIST.SP.800-56Br2">https://doi.org/10.6028/NIST.SP.800-56Br2</a>.</li>
<li>National Institute of Standards and Technology. (2023). <i>Digital Signature Standard (DSS)</i>. FIPS 186-5. <a href="https://doi.org/10.6028/NIST.FIPS.186-5">https://doi.org/10.6028/NIST.FIPS.186-5</a>.</li>
<li>Barker, E. (2020). <i>Recommendation for Key Management: Part 1 – General</i>. NIST Special Publication 800-57 Part 1 Revision 5. <a href="https://doi.org/10.6028/NIST.SP.800-57pt1r5">https://doi.org/10.6028/NIST.SP.800-57pt1r5</a>.</li>
<li>Barker, E., &amp; Roginsky, A. (2019). <i>Transitioning the Use of Cryptographic Algorithms and Key Lengths</i>. NIST Special Publication 800-131A Revision 2. <a href="https://doi.org/10.6028/NIST.SP.800-131Ar2">https://doi.org/10.6028/NIST.SP.800-131Ar2</a>.</li>
<li>Moody, D., Perlner, R., Regenscheid, A., Robinson, A., &amp; Cooper, D. (2026). <i>Transition to Post-Quantum Cryptography Standards</i>. NIST Internal Report 8547. <a href="https://doi.org/10.6028/NIST.IR.8547">https://doi.org/10.6028/NIST.IR.8547</a>.</li>
<li>National Institute of Standards and Technology. (2024). <i>Module-Lattice-Based Key-Encapsulation Mechanism Standard</i>. FIPS 203. <a href="https://csrc.nist.gov/pubs/fips/203/final">https://csrc.nist.gov/pubs/fips/203/final</a>.</li>
<li>National Institute of Standards and Technology. (2024). <i>Module-Lattice-Based Digital Signature Standard</i>. FIPS 204. <a href="https://csrc.nist.gov/pubs/fips/204/final">https://csrc.nist.gov/pubs/fips/204/final</a>.</li>
<li>National Institute of Standards and Technology. (2024). <i>Stateless Hash-Based Digital Signature Standard</i>. FIPS 205. <a href="https://csrc.nist.gov/pubs/fips/205/final">https://csrc.nist.gov/pubs/fips/205/final</a>.</li>
<li>Boneh, D. (1999). <i>Twenty Years of Attacks on the RSA Cryptosystem</i>. Survey manuscript, Stanford Applied Cryptography Group. <a href="https://crypto.stanford.edu/~dabo/papers/RSA-survey.pdf">https://crypto.stanford.edu/~dabo/papers/RSA-survey.pdf</a>.</li>
<li>Boneh, D., &amp; Shoup, V. (2023). <i>A Graduate Course in Applied Cryptography</i>. Materi kuliah daring, Stanford University. <a href="https://crypto.stanford.edu/~dabo/cryptobook/">https://crypto.stanford.edu/~dabo/cryptobook/</a>.</li>
<li>Kocher, P. C. (1996). “Timing Attacks on Implementations of Diffie-Hellman, RSA, DSS, and Other Systems.” In <i>Advances in Cryptology—CRYPTO ’96</i>, Lecture Notes in Computer Science 1109, 104–113. <a href="https://doi.org/10.1007/3-540-68697-5_9">https://doi.org/10.1007/3-540-68697-5_9</a>.</li>
<li>Lenstra, A. K., &amp; Verheul, E. R. (2000). “Selecting Cryptographic Key Sizes.” In <i>Public Key Cryptography</i> (PKC 2000), Lecture Notes in Computer Science 1751. <a href="https://doi.org/10.1007/978-3-540-46588-1_30">https://doi.org/10.1007/978-3-540-46588-1_30</a>.</li>
<li>Menezes, A. J., van Oorschot, P. C., &amp; Vanstone, S. A. (1996). <i>Handbook of Applied Cryptography</i>. CRC Press. <a href="https://cacr.uwaterloo.ca/hac/">https://cacr.uwaterloo.ca/hac/</a>.</li>
<li>Katz, J., &amp; Lindell, Y. (2020). <i>Introduction to Modern Cryptography</i> (3rd ed.). CRC Press.</li>
<li>Paar, C., &amp; Pelzl, J. (2010). <i>Understanding Cryptography: A Textbook for Students and Practitioners</i>. Springer.</li>
<li>Hoffstein, J., Pipher, J., &amp; Silverman, J. H. (2014). <i>An Introduction to Mathematical Cryptography</i> (2nd ed.). Springer.</li>
<li>Wiener, M. J. (1990). “Cryptanalysis of Short RSA Secret Exponents.” <i>IEEE Transactions on Information Theory</i>, 36(3), 553–558. <a href="https://doi.org/10.1109/18.54902">https://doi.org/10.1109/18.54902</a>.</li>
<li>Coppersmith, D. (1997). “Small Solutions to Polynomial Equations, and Low Exponent RSA Vulnerabilities.” <i>Journal of Cryptology</i>, 10, 233–260. <a href="https://doi.org/10.1007/s001459900030">https://doi.org/10.1007/s001459900030</a>.</li>
</ol>
<p><strong>Catatan penggunaan sumber:</strong> RFC 8017 adalah spesifikasi teknis IETF yang berstatus Informational; FIPS dan NIST SP adalah standar/pedoman NIST dengan ruang penerapan yang dinyatakan pada dokumen masing-masing. NIST IR 8547 final bertanggal Oktober 2026 dan menjadi rujukan jadwal transisi pascakuantum yang berlaku pada tanggal tinjauan buku ini. Buku teks dan survei akademik digunakan untuk penjelasan teori serta sejarah serangan, bukan untuk menggantikan persyaratan normatif terbaru.</p>

