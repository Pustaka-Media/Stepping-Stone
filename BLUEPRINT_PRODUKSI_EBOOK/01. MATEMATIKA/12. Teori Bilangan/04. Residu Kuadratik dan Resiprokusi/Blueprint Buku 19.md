<h1>Teorema Resiprokusi Kuadratik: Lemma Gauss dan Penerapannya</h1>

<p>Cetak biru ini merancang buku <strong>Teorema Resiprokusi Kuadratik: Lemma Gauss dan Penerapannya</strong> (Buku 19, Bidang 01. Matematika, Cabang 12. Teori Bilangan, Rumpun 04. Residu Kuadratik dan Resiprokusi). Fokus buku ini meliputi Lemma Gauss, geometri titik kisi persegi panjang Eisenstein, bukti lengkap hukum resiprokusi kuadratik beserta kedua hukum tambahannya, perluasan ringkas ke modulus ganjil komposit (simbol Jacobi), klasifikasi karakter kuadratik, aplikasi kongruensi dan bentuk kuadrat biner, tinjauan jumlah Gauss, katalog kesalahan umum, analisis efisiensi, dan kajian kasus terpadu.</p>

<p><strong>Batas Cakupan:</strong> Lemma Gauss, teorema resiprokusi kuadratik beserta rantai buktinya, serta penerapan pada kongruensi bersyarat; residu kuadratik dasar menjadi milik Buku 15, sifat dasar simbol Legendre menjadi milik Buku 16&ndash;17, simbol Jacobi formal dan uji Solovay-Strassen menjadi milik Buku 18, jumlah dua serta empat kuadrat sebagai hasil bangunannya menjadi milik Buku 22, teknik olimpiadenya menjadi milik Buku 36&ndash;37.</p>

<h2>Daftar Bab Buku 19</h2>
<ol>
  <li>Bab 1: Intuisi dan Motivasi Pertukaran Modulus Prima</li>
  <li>Bab 2: Sistem Residu Setengah dan Perumusan Lemma Gauss</li>
  <li>Bab 3: Perhitungan Eksplisit Lemma Gauss dan Hukum Tambahan Kedua</li>
  <li>Bab 4: Pernyataan Formal dan Geometri Titik Kisi Eisenstein</li>
  <li>Bab 5: Bukti Utama Teorema Resiprokusi Kuadratik (Eisenstein)</li>
  <li>Bab 6: Algoritma Evaluasi dan Rantai Penerapan Berulang</li>
  <li>Bab 7: Resiprokusi dengan Modulus Ganjil Komposit (Tinjauan Jacobi)</li>
  <li>Bab 8: Klasifikasi Nilai (a/p) sebagai Fungsi dari Kelas Prima p</li>
  <li>Bab 9: Menentukan Keterjadian Akar Kuadratik dan Sistem Kongruensi</li>
  <li>Bab 10: Resiprokusi dan Bentuk Kuadrat Biner</li>
  <li>Bab 11: Interpretasi Hasil, Tabel Langkah, dan Katalog Pola</li>
  <li>Bab 12: Sekilas Bukti Aljabar (Jumlah Gauss) dan Koneksi Lanjut</li>
  <li>Bab 13: Katalog Kesalahan Umum dalam Resiprokusi Kuadratik</li>
  <li>Bab 14: Paket Latihan Terstruktur Lemma Gauss</li>
  <li>Bab 15: Paket Latihan Terstruktur Teorema Resiprokusi</li>
  <li>Bab 16: Soal Cerita dan Aplikasi Kongruensi Kuadratik</li>
  <li>Bab 17: Analisis Kerja Hitung dan Efisiensi Resiprokusi</li>
  <li>Bab 18: Kajian Kasus Terpadu: Penentuan Sisa Kuadratik Besar</li>
  <li>Bab 19: Sintesis Teoretis dan Persiapan ke Materi Lanjutan</li>
  <li>Bab 20: Refleksi, Ringkasan Rumus Inti, dan Daftar Pustaka</li>
</ol>

<details>
<summary><h2>Bab 1: Intuisi dan Motivasi Pertukaran Modulus Prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengamati pola empiris antara (p/q) dan (q/p) pada prima ganjil kecil serta merumuskan dugaan Euler dan simbolisasi Legendre.</p>

  <details>
  <summary><h3>A. Observasi Tabel Residu untuk Pasangan Prima Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel tanda (p/q) dan (q/p) untuk prima ganjil p, q &le; 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan prima yang bertanda sama dan berlawanan pada tabel residu kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menghitung keterjadian x&sup2; &equiv; p (mod q) dan x&sup2; &equiv; q (mod p) untuk p, q &isin; {3,5,7,11,13,17,19}.</li>
    <li>Mengelompokkan pasangan menurut kelas p mod 4 dan q mod 4 (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
    <li>Mencatat bahwa perbedaan tanda hanya muncul saat p &equiv; q &equiv; 3 (mod 4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pasangan prima ganjil berbeda (p, q); simbol Legendre (a/p) bernilai 1 untuk residu dan &minus;1 untuk non-residu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sel (p, q) dan (q, p) dalam matriks 7&times;7; tandai pasangan dengan (p/q)(q/p) = &minus;1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (3, 7): (3/7) = &minus;1 dan (7/3) = (1/3) = 1 sehingga produknya &minus;1. Latihan: periksa pasangan (11, 13).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengamatan induktif; bukti formal dibahas di Bab 4&ndash;5, sedangkan sifat dasar Legendre milik Buku 17.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari residu kuadratik Buku 15 dan mendahului pengelompokan mod 4 pada Subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pola pada tabel kecil sudah cukup menjadi bukti umum.</p>
  </details>

  <details>
  <summary><h3>B. Kelas Residu Modulo 4 dan Paritas ((p&minus;1)/2)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kelas p mod 4 dengan paritas bilangan bulat (p&minus;1)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kondisi tanda (&minus;1)<sup>((p&minus;1)/2)((q&minus;1)/2)</sup> dari kelas mod 4.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menulis prima ganjil sebagai 4k+1 atau 4k+3 sehingga (p&minus;1)/2 berturut-turut genap atau ganjil.</li>
    <li>Membuktikan produk ((p&minus;1)/2)((q&minus;1)/2) ganjil &hArr; p &equiv; q &equiv; 3 (mod 4) (Niven dkk., 1991, Bab 3, &sect;3.1).</li>
    <li>Menautkan ekspresi ini ke hukum tambahan pertama (&minus;1/p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&epsilon;(p) = (p&minus;1)/2; paritas produk dua bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>(&minus;1)<sup>(p&minus;1)(q&minus;1)/4</sup> = &minus;1 &hArr; kedua faktor (p&minus;1)/2 dan (q&minus;1)/2 ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (13, 19): &epsilon;(13)=6 (genap), &epsilon;(19)=9 (ganjil), produk 54 (genap) &rArr; tanda +. Latihan: hitung untuk (7, 23).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembagian prima dalam &Zopf;[i] atau jumlah dua kuadrat (milik Buku 22).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan 1A menuju formulasi dugaan Euler di 1C.</p>
  <h4>Kesalahan umum</h4><p>Menukar syarat p &equiv; q &equiv; 3 (mod 4) dengan p &equiv; q (mod 4).</p>
  </details>

  <details>
  <summary><h3>C. Dugaan Awal Euler tentang Periodisitas mod 4|a|</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana Euler merumuskan syarat (a/p) = 1 sebagai sifat kelas prima p mod 4|a|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan dugaan Euler menjadi daftar kelas residu mod 4|a| pada contoh kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Merumuskan bahwa nilai (a/p) hanya bergantung pada kelas p mod 4|a| (Lemmermeyer, 2000, Bab 1).</li>
    <li>Menjelaskan kasus a = &minus;1, 2, dan 3 dari pengamatan empiris Euler.</li>
    <li>Menunjukkan perlunya pembuktian formal karena pola dapat mengecoh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Periodisitas modulus 4|a| pada fungsi p &rarr; (a/p) untuk p &nmid; 2a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a = 3, periksa p &equiv; &plusmn;1 (mod 12) memberi +1, sedangkan p &equiv; &plusmn;5 (mod 12) memberi &minus;1.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji p = 11 (&equiv; &minus;1 mod 12): 5&sup2; &equiv; 3 (mod 11). Uji p = 17 (&equiv; 5 mod 12): (3/17) = &minus;1. Latihan: daftar kelas p mod 20 sehingga (5/p) = 1.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan historis singkat; bukti klasifikasi penuh berada di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 1B ke notasi simbolik Legendre di 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira periodisitas selalu cukup modulo |a| tanpa faktor 4.</p>
  </details>

  <details>
  <summary><h3>D. Formulasi Simbolik Legendre dan Notasi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan rumusan klasik Legendre (1798) dan bentuk modern Theorema Aureum Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dua bentuk ekuivalen hukum resiprokusi kuadratik secara akurat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menuliskan bentuk hasil kali (p/q)(q/p) = (&minus;1)<sup>(p&minus;1)(q&minus;1)/4</sup> (Burton, 2011, Bab 9, &sect;9.2).</li>
    <li>Menuliskan bentuk terpecah (p/q) = (q/p)&middot;(&minus;1)<sup>(p&minus;1)(q&minus;1)/4</sup>.</li>
    <li>Membedakan status bukti tak lengkap Legendre dan bukti lengkap pertama Gauss (1801).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p &ne; q prima ganjil; (q/p)&sup2; = 1 karena q &nmid; p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan kedua ruas bentuk hasil kali dengan (q/p) untuk memperoleh bentuk terpecah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (11, 17): (11/17) = (17/11) = (6/11) = (2/11)(3/11) = (&minus;1)(1) = &minus;1. Latihan: ubah kedua bentuk untuk (13, 23).</p>
  <h4>Batas Cakupan</h4><p>Delapan bukti historis Gauss tidak diuraikan penuh; buku ini berfokus pada bukti Eisenstein dan tinjauan jumlah Gauss.</p>
  <h4>Keterkaitan</h4><p>Menetapkan notasi baku untuk Bab 2&ndash;20.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus pertukaran ketika p = q sehingga menghasilkan (p/p) = 0.</p>
  </details>

  <details>
  <summary><h3>E. Posisi Teorema dalam Peta Teori Bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan resiprokusi kuadratik di antara prasyarat dan aplikasi lintas-buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan ketergantungan searah antara Kriteria Euler, Lemma Gauss, dan Resiprokusi Kuadratik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Memetakan rantai: Kriteria Euler &rarr; Lemma Gauss &rarr; Eisenstein &rarr; Resiprokusi (Hardy &amp; Wright, 2008, Bab 6).</li>
    <li>Menegaskan pembagian cakupan Buku 15&ndash;18 (alat dasar), Buku 19 (teorema &amp; bukti), Buku 22 (jumlah kuadrat), dan Buku 36&ndash;37 (olimpiade).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi implikasi A &rArr; B pada teori bilangan elementer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar terurut lima langkah pembuktian tanpa membuat siklus logika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (10/101) selesai dalam tiga reduksi dengan resiprokusi tanpa menghitung 10<sup>50</sup> mod 101. Latihan: petakan prasyarat kongruensi ax&sup2;+bx+c&equiv;0 (mod n).</p>
  <h4>Batas Cakupan</h4><p>Hanya peta konseptual; uji prima Solovay-Strassen tetap di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar masuk ke Lemma Gauss pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai resiprokusi kuadratik untuk membuktikan kriteria Euler (sirkular).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Residu Setengah dan Perumusan Lemma Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun sistem residu absolut terkecil, membuktikan bijeksi nilai mutlak pada aP, dan menurunkan Lemma Gauss secara ketat.</p>

  <details>
  <summary><h3>A. Sistem Residu Absolut Terkecil Modulo Prima Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Mempartisi residu tak nol modulo p menjadi paruh positif P dan paruh negatif &minus;P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan wakil residu absolut terkecil setiap bilangan tak nol modulo prima ganjil p.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mendefinisikan S<sub>p</sub> = {&minus;m,&hellip;,&minus;1,0,1,&hellip;,m} dengan m = (p&minus;1)/2 (Niven dkk., 1991, Bab 3, &sect;3.2).</li>
    <li>Membuktikan bahwa P dan &minus;P saling lepas dan berukuran sama |P| = m.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m = (p&minus;1)/2; P = {1,&hellip;,m}; &minus;P = {&minus;1,&hellip;,&minus;m}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk r = x mod p &isin; {1,&hellip;,p&minus;1}: bila r &le; m ambil r &isin; P; bila r &gt; m ambil r &minus; p &isin; &minus;P.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 11 (m = 5), angka 8 memberi r = 8 &gt; 5 sehingga wakilnya &minus;3 &isin; &minus;P. Latihan: tentukan wakil 14, 25, dan 31 mod 17.</p>
  <h4>Batas Cakupan</h4><p>Khusus modulus prima ganjil; tidak berlaku untuk p = 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konstruksi himpunan a&middot;P pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengira r = m + 1 masih berada di P.</p>
  </details>

  <details>
  <summary><h3>B. Aksi Perkalian aP dan Ketiadaan Tanda Ganda</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa {|r<sub>1</sub>|,&hellip;,|r<sub>m</sub>|} adalah permutasi tepat dari P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan tidak ada dua elemen a&middot;j dan a&middot;k berbeda di a&middot;P yang berimpit atau saling menegasikan mod p.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menyingkirkan a&middot;j &equiv; a&middot;k (mod p) dengan pembatalan a (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
    <li>Menyingkirkan a&middot;j &equiv; &minus;a&middot;k (mod p) karena 2 &le; j + k &le; p &minus; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>gcd(a, p) = 1; r<sub>k</sub> wakil unik a&middot;k dalam P &cup; (&minus;P).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji r<sub>j</sub> = r<sub>k</sub> &rArr; j = k; uji r<sub>j</sub> = &minus;r<sub>k</sub> &rArr; p | (j+k), mustahil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 11, a = 3: 3&middot;{1,2,3,4,5} &equiv; {3,&minus;5,&minus;2,1,4} (mod 11); nilai mutlaknya {3,5,2,1,4}=P. Latihan: uji a = 5, p = 13.</p>
  <h4>Batas Cakupan</h4><p>Wajib mengasumsikan gcd(a, p) = 1.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada perkalian beruntun di Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kemungkinan r<sub>j</sub> = &minus;r<sub>k</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Derivasi Formal Lemma Gauss dari Kriteria Euler</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan seluruh wakil a&middot;P dan membatalkan m! untuk mendapatkan (a/p) = (&minus;1)<sup>&mu;</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan Lemma Gauss langkah demi langkah beserta justifikasi pembatalan m!.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menulis &Pi;<sub>k=1</sub><sup>m</sup>(a&middot;k) = a<sup>m</sup>m! dan &Pi;<sub>k=1</sub><sup>m</sup>r<sub>k</sub> = (&minus;1)<sup>&mu;</sup>m! (Burton, 2011, Bab 9, &sect;9.2).</li>
    <li>Membatalkan m! karena gcd(m!, p) = 1 lalu menerapkan kriteria Euler.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&mu; = |{k &isin; P : (a&middot;k mod p) &gt; m}|; (a/p) &equiv; a<sup>m</sup> (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>a<sup>m</sup>m! &equiv; (&minus;1)<sup>&mu;</sup>m! (mod p) &rArr; a<sup>m</sup> &equiv; (&minus;1)<sup>&mu;</sup> (mod p) &rArr; (a/p) = (&minus;1)<sup>&mu;</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji a = 3, p = 11: 3<sup>5</sup> = 243 &equiv; 1 (mod 11) dan &mu; = 2 memberi (&minus;1)<sup>2</sup> = 1. Latihan: turunkan untuk a = 5, p = 17.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti kriteria Euler (milik Buku 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema sentral bagi Bab 3&ndash;5.</p>
  <h4>Kesalahan umum</h4><p>Membatalkan m! tanpa menyebut syarat gcd(m!, p) = 1.</p>
  </details>

  <details>
  <summary><h3>D. Paritas &mu; dengan Notasi Fungsi Lantai</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pencacahan &mu; ke paritas jumlah lantai &Sigma;&lfloor;ak/p&rfloor; untuk a ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan &mu; &equiv; &Sigma;<sub>k=1</sub><sup>m</sup> &lfloor;ak/p&rfloor; (mod 2) saat a ganjil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menulis ak = p&lfloor;ak/p&rfloor; + s<sub>k</sub> dan memisahkan sisa kecil u<sub>i</sub> serta besar v<sub>j</sub> (Niven dkk., 1991, Bab 3, &sect;3.2).</li>
    <li>Mengurangkan jumlah wakil absolut dari jumlah ak untuk memperoleh (a&minus;1)&Sigma;k = p(t&minus;&mu;) + 2&Sigma;v<sub>j</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t = S(a, p) = &Sigma;<sub>k=1</sub><sup>m</sup> &lfloor;ak/p&rfloor;; v<sub>j</sub> &gt; m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a ganjil, a&minus;1 genap dan p ganjil &rArr; t &minus; &mu; &equiv; 0 (mod 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji a=3, p=11: S(3,11)=0+0+0+1+1=2 &equiv; &mu;=2 (mod 2). Latihan: uji a=5, p=13.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk a ganjil; tidak berlaku langsung untuk a = 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke geometri Eisenstein Bab 4&ndash;5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus ini pada a = 2.</p>
  </details>

  <details>
  <summary><h3>E. Kasus Khusus a = &minus;1 (Hukum Tambahan Pertama)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung &mu; secara langsung untuk a = &minus;1 guna menurunkan (&minus;1/p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan (&minus;1/p) = (&minus;1)<sup>(p&minus;1)/2</sup> dari Lemma Gauss.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Seluruh elemen (&minus;1)&middot;P berada di &minus;P sehingga &mu; = m = (p&minus;1)/2 (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
    <li>Menyimpulkan &minus;1 residu kuadratik mod p &hArr; p &equiv; 1 (mod 4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a = &minus;1; &mu; = (p&minus;1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi langsung &mu; = (p&minus;1)/2 ke dalam (a/p) = (&minus;1)<sup>&mu;</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 13: m = 6 &rArr; (&minus;1/13) = 1 (5&sup2; &equiv; &minus;1 mod 13). Latihan: cek p = 37, 43, 59, 61.</p>
  <h4>Batas Cakupan</h4><p>Bukti memakai teorema Wilson berada di luar bahasan ini (Buku 15).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pasangan hukum tambahan sebelum a = 2 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis &mu; = p &minus; 1 alih-alih (p&minus;1)/2.</p>
  </details>

  <details>
  <summary><h3>F. Visualisasi Lompatan Tanda pada aP</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perpindahan elemen P ke &minus;P untuk membandingkan p &equiv; 1 dan p &equiv; 3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat tabel dua baris lompatan tanda untuk sembarang a dan prima kecil p.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menandai tanda + untuk r<sub>k</sub> &le; m dan &minus; untuk r<sub>k</sub> &gt; m (Niven dkk., 1991, Bab 3).</li>
    <li>Menghubungkan cacah tanda &minus; langsung dengan nilai &mu;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&epsilon;(k) = +1 bila r<sub>k</sub> &le; m; &minus;1 bila r<sub>k</sub> &gt; m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total tanda &minus; pada baris k = 1..m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a=2, p=13 (m=6): {1,2,3} tetap (+), {4,5,6} pindah ke &minus;P (&minus;), sehingga &mu;=3. Latihan: buat peta untuk a=3, p=13.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi konseptual sebelum hitungan penuh Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan intuisi visual.</p>
  <h4>Kesalahan umum</h4><p>Mengira &mu; selalu kurang dari setengah m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perhitungan Eksplisit Lemma Gauss dan Hukum Tambahan Kedua</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan Lemma Gauss pada contoh kanonik serta menurunkan hukum tambahan kedua untuk (2/p).</p>

  <details>
  <summary><h3>A. Pengerjaan Lengkap (3/11) dan (2/13)</h3></summary>
  <p><strong>Catatan:</strong> Membedah dua contoh penuh yang memperlihatkan kasus &mu; genap dan &mu; ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan Lemma Gauss dari awal sampai akhir tanpa satu pun kesalahan hitung.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mencantumkan seluruh produk ak mod p untuk k = 1..m (Burton, 2011, Bab 9, &sect;9.2).</li>
    <li>Memastikan kesesuaian nilai (&minus;1)<sup>&mu;</sup> dengan pencarian kuadrat langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m = (p&minus;1)/2; sisa positif r<sub>k</sub> &isin; {1,&hellip;,p&minus;1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis daftar lengkap produk, lingkari yang &gt; m, cacah &mu;, lalu hitung (&minus;1)<sup>&mu;</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11, a=3, m=5: 3&middot;1&equiv;3, 3&middot;2&equiv;6, 3&middot;3&equiv;9, 3&middot;4&equiv;1, 3&middot;5&equiv;4 (mod 11); sisa &gt;5: 6(&equiv;-5), 9(&equiv;-2), &mu;=2, (3/11)=(&minus;1)<sup>2</sup>=1. p=13, a=2, m=6: 2&middot;1&equiv;2, 2&middot;2&equiv;4, 2&middot;3&equiv;6, 2&middot;4&equiv;8, 2&middot;5&equiv;10, 2&middot;6&equiv;12 (mod 13); sisa &gt;6: 8(&equiv;-5), 10(&equiv;-3), 12(&equiv;-1), &mu;=3, (2/13)=(&minus;1)<sup>3</sup>=-1. Latihan: buktikan (3/13) = 1.</p>
  <h4>Batas Cakupan</h4><p>Dikhususkan untuk prima kecil agar seluruh anggota himpunan dapat ditulis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 sebelum pembuktian pola mod 8 di Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mereduksi hasil kali ke rentang [1, p&minus;1].</p>
  </details>

  <details>
  <summary><h3>B. Penerapan pada (5/17), (3/19), dan (7/23)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas latihan pencacahan &mu; dan verifikasi silang paritas S(a, p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa paritas S(a, p) identik dengan &mu; untuk a ganjil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menyusun tabel (k, ak mod p, tanda) untuk tiga pasangan prima sedang (Niven dkk., 1991, Bab 3, &sect;3.2).</li>
    <li>Mengamati kenaikan beban hitung manual ketika p membesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S(a, p) = &Sigma;<sub>k=1</sub><sup>m</sup> &lfloor;ak/p&rfloor; untuk a ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil bagi q<sub>k</sub> = &lfloor;ak/p&rfloor; dan sisa r<sub>k</sub> secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>p=17, a=5, m=8: 5&middot;1&equiv;5, 5&middot;2&equiv;10, 5&middot;3&equiv;15, 5&middot;4&equiv;3, 5&middot;5&equiv;8, 5&middot;6&equiv;13, 5&middot;7&equiv;1, 5&middot;8&equiv;6 (mod 17); sisa &gt;8: 10(&equiv;-7), 15(&equiv;-2), 13(&equiv;-4), &mu;=3, (5/17)=(&minus;1)<sup>3</sup>=-1. p=19, a=3, m=9: 3&middot;1&equiv;3, 3&middot;2&equiv;6, 3&middot;3&equiv;9, 3&middot;4&equiv;12, 3&middot;5&equiv;15, 3&middot;6&equiv;18, 3&middot;7&equiv;2, 3&middot;8&equiv;5, 3&middot;9&equiv;8 (mod 19); sisa &gt;9: 12(&equiv;-7), 15(&equiv;-4), 18(&equiv;-1), &mu;=3, (3/19)=(&minus;1)<sup>3</sup>=-1. p=23, a=7, m=11: 7&middot;1&equiv;7, 7&middot;2&equiv;14, 7&middot;3&equiv;21, 7&middot;4&equiv;5, 7&middot;5&equiv;12, 7&middot;6&equiv;19, 7&middot;7&equiv;3, 7&middot;8&equiv;10, 7&middot;9&equiv;17, 7&middot;10&equiv;1, 7&middot;11&equiv;8 (mod 23); sisa &gt;11: 14(&equiv;-9), 21(&equiv;-2), 12(&equiv;-11), 19(&equiv;-4), 17(&equiv;-6), &mu;=5, (7/23)=(&minus;1)<sup>5</sup>=-1. Latihan: cek S(7,23)=15 (ganjil) &equiv; &mu;=5 (mod 2).</p>
  <h4>Batas Cakupan</h4><p>Belum menggunakan pertukaran resiprokusi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kebutuhan algoritma cepat pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Salah hitung satu nilai ak mod p sehingga membalik paritas &mu;.</p>
  </details>

  <details>
  <summary><h3>C. Penurunan Hukum Tambahan Kedua untuk (2/p)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan (2/p) = (&minus;1)<sup>(p&sup2;&minus;1)/8</sup> dari pencacahan 2k &gt; (p&minus;1)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus karakter kuadratik 2 untuk keempat kelas p mod 8.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menemukan bahwa 2k &gt; (p&minus;1)/2 &hArr; k &gt; p/4 (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
    <li>Menghitung &mu; = &lfloor;(p&minus;1)/2&rfloor; &minus; &lfloor;p/4&rfloor; pada p = 8t+1, 8t+3, 8t+5, 8t+7.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks (p&sup2;&minus;1)/8 selalu bulat untuk p ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi p = 8t+r: r=1 (&mu;=2t, +1); r=3 (&mu;=2t+1, &minus;1); r=5 (&mu;=2t+1, &minus;1); r=7 (&mu;=2t+2, +1).</p>
  <h4>Contoh &amp; latihan</h4><p>p=7, a=2, m=3: 2&middot;1&equiv;2, 2&middot;2&equiv;4, 2&middot;3&equiv;6 (mod 7); sisa &gt;3: 4(&equiv;-3), 6(&equiv;-1), &mu;=2, (2/7)=(&minus;1)<sup>2</sup>=1. p=17, a=2, m=8: 2&middot;1&equiv;2, 2&middot;2&equiv;4, 2&middot;3&equiv;6, 2&middot;4&equiv;8, 2&middot;5&equiv;10, 2&middot;6&equiv;12, 2&middot;7&equiv;14, 2&middot;8&equiv;16 (mod 17); sisa &gt;8: 10(&equiv;-7), 12(&equiv;-5), 14(&equiv;-3), 16(&equiv;-1), &mu;=4, (2/17)=(&minus;1)<sup>4</sup>=1. Latihan: buktikan kasus p = 8t+5 dengan contoh p = 13.</p>
  <h4>Batas Cakupan</h4><p>Khusus a = 2; kasus a = 3 dan 5 memakai resiprokusi pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Syarat wajib sebelum mereduksi faktor 2 pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kondisi p &equiv; &plusmn;1 (mod 8) dengan p &equiv; 1 (mod 4).</p>
  </details>

  <details>
  <summary><h3>D. Tabel Ringkas Karakter a = &minus;1, 2, dan &minus;2</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedua hukum tambahan lewat sifat multiplikatif untuk memperoleh (&minus;2/p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tanda (&minus;1/p), (2/p), dan (&minus;2/p) langsung dari kelas p mod 8.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menerapkan (&minus;2/p) = (&minus;1/p)(2/p) pada kelas 1, 3, 5, 7 (mod 8) (Niven dkk., 1991, Bab 3, &sect;3.1).</li>
    <li>Mencatat (&minus;2/p) = 1 &hArr; p &equiv; 1, 3 (mod 8).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Multiplikativitas: (&minus;2/p) = (&minus;1/p)(2/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mod 8: 1&rarr;+1, 3&rarr;+1, 5&rarr;&minus;1, 7&rarr;&minus;1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 19 (&equiv; 3 mod 8): (&minus;1/19)=&minus;1, (2/19)=&minus;1 &rArr; (&minus;2/19)=+1 (6&sup2;=36&equiv;&minus;2 mod 19). Latihan: uji p = 29, 31, 41, 43.</p>
  <h4>Batas Cakupan</h4><p>Keterwakilan prima x&sup2;+2y&sup2; dibuktikan pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Mempercepat reduksi faktor negatif dan faktor 2 di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira (&minus;2/p) = &minus;(2/p) untuk semua prima p.</p>
  </details>

  <details>
  <summary><h3>E. Validasi Nilai Kecil melalui Audit Tiga Arah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil Lemma Gauss, kriteria Euler, dan daftar kuadrat langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi nilai (a/p) secara independen dari tiga metode berbeda.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menjalankan v<sub>1</sub> = (&minus;1)<sup>&mu;</sup>, v<sub>2</sub> = a<sup>(p&minus;1)/2</sup> mod p, dan pencarian kuadrat x&sup2; &equiv; a (Burton, 2011, Bab 9).</li>
    <li>Menyoroti biaya O(p) pada Lemma Gauss.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga jalur verifikasi independen harus menghasilkan nilai identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga indikator; jika salah satu berbeda, periksa langkah hitung terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>p=13, a=3, m=6: 3&middot;1&equiv;3, 3&middot;2&equiv;6, 3&middot;3&equiv;9, 3&middot;4&equiv;12, 3&middot;5&equiv;2, 3&middot;6&equiv;5 (mod 13); sisa &gt;6: 9(&equiv;-4), 12(&equiv;-1), &mu;=2, (3/13)=(&minus;1)<sup>2</sup>=1. Euler: 3<sup>6</sup>=729&equiv;1 (mod 13); kuadrat langsung: 4&sup2;=16&equiv;3 (mod 13). Latihan: audit 3 arah untuk (2, 23).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup bab perhitungan Lemma Gauss sebelum geometri titik kisi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menguji pasangan dengan p | a tanpa menetapkan nilai 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pernyataan Formal dan Geometri Titik Kisi Eisenstein</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan teorema resiprokusi kuadratik beserta persegi panjang titik kisi terbuka (0, p/2) &times; (0, q/2) sebagai landasan bukti Eisenstein.</p>

  <details>
  <summary><h3>A. Pernyataan Lengkap Teorema Resiprokusi Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hukum utama dan kedua hukum tambahan ke dalam satu pernyataan teorema formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan hipotesis, simpulan, dan hukum tambahan secara akurat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Syarat p, q prima ganjil berbeda (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
    <li>Menyatukan (p/q)(q/p) = (&minus;1)<sup>((p&minus;1)/2)((q&minus;1)/2)</sup> dengan (&minus;1/p) dan (2/p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&sigma;(p, q) = (&minus;1)<sup>((p&minus;1)/2)((q&minus;1)/2)</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda berubah menjadi &minus; hanya jika p &equiv; 3 (mod 4) dan q &equiv; 3 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji (19, 103): keduanya &equiv; 3 (mod 4), maka (19/103) = &minus;(103/19) = &minus;(8/19) = &minus;(2/19) = +1. Latihan: nyatakan untuk (29, 31).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk prima ganjil berbeda; komposit dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Target utama pembuktian di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memberi tanda minus saat p &equiv; q &equiv; 1 (mod 4).</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Persegi Panjang Titik Kisi (0, p/2) &times; (0, q/2)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan S(q, p) dan S(p, q) sebagai cacah titik bulat pada dua segitiga di dalam persegi panjang R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran |R|, |T<sub>1</sub>|, dan |T<sub>2</sub>| dari koordinat titik kisi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mendefinisikan R = {(x, y) &isin; &Zopf;&sup2; : 1 &le; x &le; (p&minus;1)/2, 1 &le; y &le; (q&minus;1)/2} (Hardy &amp; Wright, 2008, Bab 6, &sect;6.13).</li>
    <li>Membagi R oleh diagonal y = (q/p)x menjadi T<sub>1</sub> (bawah) dan T<sub>2</sub> (atas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>|R| = ((p&minus;1)/2)((q&minus;1)/2); |T<sub>1</sub>| = S(q, p); |T<sub>2</sub>| = S(p, q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap x tetap, cacah y bulat dengan 1 &le; y &lt; qx/p adalah &lfloor;qx/p&rfloor;; jumlahkan atas x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (3, 11): |R| = 1&times;5 = 5; T<sub>1</sub> berisi {(1,1),(1,2),(1,3)} (3 titik), T<sub>2</sub> berisi {(1,4),(1,5)} (2 titik). Latihan: daftar titik untuk (5, 7).</p>
  <h4>Batas Cakupan</h4><p>Geometri koordinat elementer; tidak memakai teorema Minkowski.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan diagonal di Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan batas x = p/2 atau y = q/2 ke dalam R.</p>
  </details>

  <details>
  <summary><h3>C. Ketiadaan Titik Kisi pada Diagonal Utama</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa garis qx = py tidak melewati titik bulat di dalam R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara ketat bahwa R = T<sub>1</sub> &cup; T<sub>2</sub> adalah partisi saling lepas.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengandaikan qx = py dengan (x, y) &isin; R (Niven dkk., 1991, Bab 3, &sect;3.2).</li>
    <li>Memakai gcd(p, q) = 1 &rArr; p | x, kontradiksi dengan 1 &le; x &lt; p/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>T<sub>1</sub> &cap; T<sub>2</sub> = &empty; &rArr; |R| = |T<sub>1</sub>| + |T<sub>2</sub>|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti langsung 3 baris menggunakan sifat prima berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus gagal bila tidak koprima: untuk (6, 9), titik (2, 3) tepat berada di diagonal y = (3/2)x. Latihan: cek (5, 13).</p>
  <h4>Batas Cakupan</h4><p>Titik asal (0, 0) berada di luar R terbuka.</p>
  <h4>Keterkaitan</h4><p>Menjamin sahnya identitas penjumlahan di Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyebut syarat p &ne; q.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Numerik Identitas Jumlah Eisenstein</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa identitas S(q, p) + S(p, q) = ((p&minus;1)/2)((q&minus;1)/2) pada beberapa pasangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan memverifikasi identitas Eisenstein dengan tepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menghitung S(q, p) dan S(p, q) menggunakan fungsi lantai (Burton, 2011, Bab 9, &sect;9.2).</li>
    <li>Membandingkan jumlahnya dengan |R|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S(q, p) = &Sigma;<sub>k=1</sub><sup>(p&minus;1)/2</sup> &lfloor;kq/p&rfloor;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan kedua nilai terpisah dan cocokkan dengan ((p&minus;1)/2)((q&minus;1)/2).</p>
  <h4>Contoh &amp; latihan</h4><p>(3,11): S(11,3)=3, S(3,11)=2, jumlah 3+2=5=1&middot;5=((p&minus;1)/2)((q&minus;1)/2). (5,13): S(13,5)=7, S(5,13)=5, jumlah 7+5=12=2&middot;6=((p&minus;1)/2)((q&minus;1)/2). Latihan: verifikasi (7, 19) dan (11, 17).</p>
  <h4>Batas Cakupan</h4><p>Paritas S(q,p) sama dengan &mu;(q,p), tetapi nilai bulatnya dapat berbeda.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung untuk bukti lengkap Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai eksak S(q,p) dengan &mu;(q,p).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Notasi Persegi Panjang dan Segitiga Alternatif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penyajian persegi panjang terbuka versus paruh persegi di berbagai buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu berpindah antar-notasi bukti titik kisi tanpa kebingungan batas indeks.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Membandingkan batas indeks (Niven/Burton) dengan (Hardy &amp; Wright) (Lemmermeyer, 2000, Bab 1).</li>
    <li>Menunjukkan simetri x &harr; y pada versi persegi panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>1 &le; x &le; (p&minus;1)/2 &hArr; 0 &lt; x &lt; p/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persegi panjang penuh (0,p)&times;(0,q) berisi (p&minus;1)(q&minus;1) titik; paruh persegi panjang menyederhanakannya langsung menjadi |R|.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (7,19): S(19,7)=15, S(7,19)=12, jumlah 15+12=27=3&middot;9=((p&minus;1)/2)((q&minus;1)/2). Latihan: jelaskan keabsahan untuk kasus p &gt; q dan p &lt; q.</p>
  <h4>Batas Cakupan</h4><p>Bukti trigonometri Eisenstein tidak diuraikan di sini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persiapan menuju bukti Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik batas x = p/2 ikut dihitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Bukti Utama Teorema Resiprokusi Kuadratik (Eisenstein)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkai bukti lengkap teorema resiprokusi kuadratik dari Lemma Gauss melalui identitas titik kisi Eisenstein serta membandingkannya dengan bukti Zolotarev.</p>

  <details>
  <summary><h3>A. Lemma Paritas Eisenstein untuk Bilangan Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ulang (a/p) = (&minus;1)<sup>S(a,p)</sup> untuk setiap a ganjil coprime p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kesamaan paritas S(a, p) dan &mu;(a, p) secara mandiri.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menuliskan pembagian ak = p&lfloor;ak/p&rfloor; + r<sub>k</sub> (Niven dkk., 1991, Bab 3, &sect;3.2).</li>
    <li>Mengurangkan dua ekspresi jumlah dan mereduksi modulo 2 ketika a ganjil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a ganjil, gcd(a, p) = 1; S(a, p) = &Sigma;&lfloor;ak/p&rfloor;.</p>
  <h4>Rumus &amp; prosedur</h4><p>(a&minus;1)&Sigma;k = p(S &minus; &mu;) + 2&Sigma;B &rArr; S &equiv; &mu; (mod 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a=11, p=17: S(11,17)=19 (ganjil), &mu;(11,17)=5 (ganjil) &rArr; (11/17)=&minus;1. Latihan: uji a=7, p=13.</p>
  <h4>Batas Cakupan</h4><p>Khusus a ganjil; a genap memerlukan hukum tambahan kedua.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 ke Subbab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan lemma untuk a genap.</p>
  </details>

  <details>
  <summary><h3>B. Rantai Lengkap Bukti Resiprokusi Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan Lemma Eisenstein untuk (p, q) dan (q, p) dengan partisi titik kisi R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis seluruh bukti lengkap dalam 8&ndash;10 baris ketat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menulis (q/p) = (&minus;1)<sup>S(q,p)</sup> dan (p/q) = (&minus;1)<sup>S(p,q)</sup> (Hardy &amp; Wright, 2008, Bab 6, &sect;6.13).</li>
    <li>Mengalikan keduanya dan menyubstitusi S(q,p)+S(p,q) = ((p&minus;1)/2)((q&minus;1)/2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p, q prima ganjil berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>(p/q)(q/p) = (&minus;1)<sup>S(q,p)+S(p,q)</sup> = (&minus;1)<sup>((p&minus;1)/2)((q&minus;1)/2)</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi (11,17): S(17,11)=21, S(11,17)=19, jumlah 21+19=40=5&middot;8=((p&minus;1)/2)((q&minus;1)/2). &rArr; (11/17)(17/11) = (&minus;1)<sup>40</sup> = +1. Latihan: tulis ulang bukti penuh tanpa melihat catatan.</p>
  <h4>Batas Cakupan</h4><p>Bukti elementer bebas bilangan kompleks; jalur jumlah Gauss dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Puncak teoretis paruh pertama buku.</p>
  <h4>Kesalahan umum</h4><p>Melupakan justifikasi mengapa tidak ada titik kisi di diagonal.</p>
  </details>

  <details>
  <summary><h3>C. Uji Ketat terhadap Seluruh Asumsi Bukti</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit tempat persis di mana asumsi prima, ganjil, dan berbeda digunakan dalam bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan contoh tandingan ketika satu asumsi dicabut.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Prima: dipakai pada kriteria Euler dan pembatalan m! (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
    <li>Ganjil: dipakai pada S(q,p)&equiv;&mu;(q,p) mod 2.</li>
    <li>Berbeda: dipakai untuk ketiadaan titik kisi pada diagonal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta asumsi &hArr; langkah pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 3 kolom: Asumsi, Langkah pemakai, Contoh tandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa q ganjil: ambil q = 2, p = 13 &rArr; S(2,13) = 0 tetapi (2/13) = &minus;1. Latihan: berikan contoh tandingan jika p = q.</p>
  <h4>Batas Cakupan</h4><p>Perumuman ke komposit ganjil (Jacobi) dikaji pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mempertajam ketelitian bukti sebelum membandingkan metode Zolotarev di 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengira bukti langsung berlaku untuk semua bilangan bulat ganjil.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan Strategi Bukti: Eisenstein vs Zolotarev</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metode titik kisi dengan tanda permutasi perkalian &pi;<sub>a</sub>(x) = ax mod p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah inversi permutasi &pi;<sub>a</sub> dan mencocokkan tandanya dengan (a/p).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mendefinisikan &pi;<sub>a</sub> &isin; S<sub>p&minus;1</sub> oleh &pi;<sub>a</sub>(x) = ax mod p (Lemmermeyer, 2000, Bab 1, &sect;1.4).</li>
    <li>Menyatakan Lemma Zolotarev: sgn(&pi;<sub>a</sub>) = (a/p).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Inv(&pi;) = |{(i,j) : i &lt; j dan &pi;(i) &gt; &pi;(j)}|; sgn(&pi;) = (&minus;1)<sup>Inv(&pi;)</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun barisan &pi;<sub>a</sub>(1),&hellip;,&pi;<sub>a</sub>(p&minus;1), hitung pasangan terbalik, ambil (&minus;1)<sup>Inv</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>a=3, p=7: &pi;=[3, 6, 2, 5, 1, 4], Inv=9, sgn=-1=(3/7). a=5, p=11: Inv=30, sgn=1=(5/11). Latihan: hitung Inv(&pi;<sub>2</sub>) pada p=5.</p>
  <h4>Batas Cakupan</h4><p>Bukti matriks CRT Zolotarev tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Memberikan sudut pandang struktural kedua dari teori grup.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan elemen 0 ke dalam permutasi.</p>
  </details>

  <details>
  <summary><h3>E. Peta Empat Pendekatan Bukti Historis</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan bukti Eisenstein di antara ragam bukti Gauss dan penerusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan prasyarat dari empat keluarga bukti utama resiprokusi kuadratik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gauss ke-1 (induksi kuat), Eisenstein (titik kisi), Zolotarev (permutasi), dan jumlah Gauss (aljabar siklotomik) (Lemmermeyer, 2000, Bab 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi bukti berdasarkan alat utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan prasyarat aljabar, panjang relatif, dan kemampuan generalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah Gauss lebih mudah diperluas ke resiprokusi kubik daripada metode titik kisi. Latihan: sebutkan perbedaan utama bukti Eisenstein dan Zolotarev.</p>
  <h4>Batas Cakupan</h4><p>Hanya pemetaan; resiprokusi pangkat tinggi di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi teoretis Bab 1&ndash;5 menuju algoritma Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bukti pertama Gauss paling ringkas.</p>
  </details>

  <details>
  <summary><h3>F. Refleksi Simetri Persegi Panjang Titik Kisi</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis mengapa pencerminan diagonal langsung menukar peran p dan q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara ringkas inti geometris dari bukti Eisenstein.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pencerminan (x, y) &harr; (y, x) memetakan T<sub>1</sub>(p, q) ke T<sub>2</sub>(q, p) (Hardy &amp; Wright, 2008, Bab 6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Simetri diagonal y = (q/p)x.</p>
  <h4>Rumus &amp; prosedur</h4><p>|T<sub>1</sub>| + |T<sub>2</sub>| = |R| &rArr; (q/p)(p/q) = (&minus;1)<sup>|R|</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (3,11), 3 + 2 = 5 (ganjil &rArr; minus). Latihan: cek (5, 7) dengan cara serupa.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan kualitatif pelengkap bukti formal 5B.</p>
  <h4>Keterkaitan</h4><p>Mengukuhkan pemahaman geometris sebelum masuk ke aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira besarnya S(q,p) sendiri menentukan tanda (q/p).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Algoritma Evaluasi dan Rantai Penerapan Berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah resiprokusi kuadratik menjadi empat aturan evaluasi cepat yang bebas salah tanda.</p>

  <details>
  <summary><h3>A. Empat Aturan Baku Rantai Reduksi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan urutan baku: reduksi modulo, keluarkan faktor 2, tukar resiprokusi, dan berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan keempat aturan secara berurutan pada sebarang pasangan prima.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aturan 1: reduksi a &larr; a mod n; Aturan 2: keluarkan 2<sup>e</sup>; Aturan 3: tukar bila ganjil &gt; 1; Aturan 4: berhenti saat 0 atau 1 (Burton, 2011, Bab 9, &sect;9.2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Invarian: tanda akumulasi s &times; (a/n) tetap konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat perubahan s hanya saat e ganjil bertemu n &equiv; 3,5 (mod 8) atau saat tukar a &equiv; n &equiv; 3 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>tukar (37/101)=+(101/37) (s=1); reduksi (101/37)=(27/37); tukar (27/37)=+(37/27) (s=1); reduksi (37/27)=(10/27); faktor 2<sup>1</sup> mod 27 (n&equiv;3 mod 8, s=-1)&rarr;(5/27); tukar (5/27)=+(27/5) (s=-1); reduksi (27/5)=(2/5); faktor 2<sup>1</sup> mod 5 (n&equiv;5 mod 8, s=1)&rarr;(1/5); hasil (37/101)=1. Latihan: evaluasi (19/103).</p>
  <h4>Batas Cakupan</h4><p>Penyebut prima pada bab ini; komposit di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memakai Bab 3 dan Bab 5 dalam bentuk prosedural.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi (a/p) sebelum mengeluarkan faktor 2.</p>
  </details>

  <details>
  <summary><h3>B. Penanganan Bilangan Negatif dan Pembilang Majemuk</h3></summary>
  <p><strong>Catatan:</strong> Mengatur evaluasi untuk a &lt; 0 dan a ganjil komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara reduksi langsung a mod p atau mengeluarkan (&minus;1/p).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengeluarkan (&minus;1/p) untuk a &lt; 0 dan membandingkan faktorisasi pembilang versus pertukaran Jacobi (Niven dkk., 1991, Bab 3, &sect;3.3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>a &lt; 0 &rArr; (a/p) = (&minus;1/p)(|a|/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila a &lt; 0, perbarui s dengan (&minus;1)<sup>(p&minus;1)/2</sup> lalu lanjutkan dengan |a|.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi (&minus;46/101): (&minus;1/101)=1, (2/101)=&minus;1, (23/101)=(101/23)=(9/23)=1 &rArr; hasil &minus;1. Latihan: cek lewat (55/101).</p>
  <h4>Batas Cakupan</h4><p>Uji keprimaan besar berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi penukaran Jacobi pada Bab 7 (Niven dkk., 1991, Bab 3, &sect;3.3).</p>
  <h4>Kesalahan umum</h4><p>Mengira (&minus;1/p) selalu bernilai &minus;1.</p>
  </details>

  <details>
  <summary><h3>C. Studi Rantai Panjang: (219/383) dan (113/127)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan evaluasi 4&ndash;6 langkah secara rapi dengan pencatatan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan rantai panjang tanpa kehilangan jejak tanda s.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menuliskan tabel jejak langkah demi langkah dan melakukan cek ulang lewat faktorisasi (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Format baris: Langkah | Operasi | s | (a/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan a &lt; n setelah setiap reduksi sebelum melangkah ke baris berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>tukar (219/383)=&minus;(383/219) (s=-1); reduksi (383/219)=(164/219); faktor 2<sup>2</sup> mod 219 (s=-1)&rarr;(41/219); tukar (41/219)=+(219/41) (s=-1); reduksi (219/41)=(14/41); faktor 2<sup>1</sup> mod 41 (s=-1)&rarr;(7/41); tukar (7/41)=+(41/7) (s=-1); reduksi (41/7)=(6/7); faktor 2<sup>1</sup> mod 7 (s=-1)&rarr;(3/7); tukar (3/7)=&minus;(7/3) (s=1); reduksi (7/3)=(1/3); hasil (219/383)=1. tukar (113/127)=+(127/113) (s=1); reduksi (127/113)=(14/113); faktor 2<sup>1</sup> mod 113 (s=1)&rarr;(7/113); tukar (7/113)=+(113/7) (s=1); reduksi (113/7)=(1/7); hasil (113/127)=1. Latihan: cek (219/383) lewat 219=3&middot;73.</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai pangkat modular manual.</p>
  <h4>Keterkaitan</h4><p>Melatih ketahanan hitung menuju Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis (1/n) = n alih-alih 1 pada baris akhir.</p>
  </details>

  <details>
  <summary><h3>D. Ketelitian Tanda pada Pengeluaran 2<sup>e</sup></h3></summary>
  <p><strong>Catatan:</strong> Membedakan perlakuan pangkat e genap dan ganjil pada faktor 2<sup>e</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghilangkan kesalahan tanda akibat faktor 2<sup>2</sup>, 2<sup>3</sup>, dan 2<sup>4</sup>.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Memakai (2<sup>e</sup>/n) = (2<sup>e mod 2</sup>/n) karena (4/n) = 1 untuk n ganjil (Niven dkk., 1991, Bab 3, &sect;3.1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>e = v<sub>2</sub>(a); tabel kilat mod 8: {1,7}&rarr;+1, {3,5}&rarr;&minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang pasangan 2<sup>2</sup> dulu; periksa n mod 8 hanya bila e ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>tukar (209/311)=+(311/209) (s=1); reduksi (311/209)=(102/209); faktor 2<sup>1</sup> mod 209 (s=1)&rarr;(51/209); tukar (51/209)=+(209/51) (s=1); reduksi (209/51)=(5/51); tukar (5/51)=+(51/5) (s=1); reduksi (51/5)=(1/5); hasil (209/311)=1. Latihan: hitung (48/103) dan (64/103).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas valuasi p-adik umum.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Aturan 2 dari Subbab 6A.</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda berulang-ulang tanpa menyederhanakan e mod 2.</p>
  </details>

  <details>
  <summary><h3>E. Rekonstruksi Mundur untuk Memeriksa Rantai</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan faktorisasi titik tengah untuk melacak satu kesalahan tanda di rantai panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit hasil evaluasi sendiri melalui jalur pemecahan faktor.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Memecah bilangan tengah memakai multiplikativitas (ab/n)=(a/n)(b/n) (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Invarian titik tengah: bila (a<sub>k</sub>/n<sub>k</sub>) valid, galat hanya berada sebelum atau sesudah k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua jalur berbeda pada angka antara yang mudah difaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>tukar (341/503)=+(503/341) (s=1); reduksi (503/341)=(162/341); faktor 2<sup>1</sup> mod 341 (n&equiv;5 mod 8, s=-1)&rarr;(81/341); tukar (81/341)=+(341/81) (s=-1); reduksi (341/81)=(17/81); tukar (17/81)=+(81/17) (s=-1); reduksi (81/17)=(13/17); tukar (13/17)=+(17/13) (s=-1); reduksi (17/13)=(4/13); faktor 2<sup>2</sup> mod 13 (s=-1)&rarr;(1/13); hasil (341/503)=-1. Verifikasi cabang tengah memakai pemfaktoran 341 = 11 &times; 31: (11/503) dan (31/503) harus menghasilkan produk yang sama. Latihan: cek ulang (19/103) dengan kriteria Euler.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kendali mutu manual.</p>
  <h4>Keterkaitan</h4><p>Menutup rantai evaluasi prima menuju modulus komposit Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengulang jalur hitung identik sehingga mengulang kesalahan yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Latihan Sintesis Rantai Evaluasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan refleks keempat aturan baku lewat dua soal latihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengerjakan evaluasi tiga digit tanpa melihat daftar aturan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mengerjakan (41/103) dan (59/127) menggunakan urutan reduksi baku (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Empat aturan baku tanpa jalan pintas berisiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan kondisi mod 4/mod 8 di setiap baris perubahan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji (41/103): +(103/41)=(21/41)=+(41/21)=(20/21)=(5/21)=+(21/5)=(1/5)=+1. Latihan: evaluasi (59/127).</p>
  <h4>Batas Cakupan</h4><p>Penyebut dijamin prima.</p>
  <h4>Keterkaitan</h4><p>Transisi mulus ke Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa (4/21)=1 saat mereduksi 20.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Resiprokusi dengan Modulus Ganjil Komposit (Tinjauan Jacobi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana resiprokusi kuadratik tetap berlaku untuk penyebut ganjil komposit melalui simbol Jacobi beserta batas tafsirannya.</p>

  <details>
  <summary><h3>A. Motivasi Menghindari Faktorisasi Pembilang</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan efisiensi pertukaran langsung tanpa memfaktorkan pembilang komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa resiprokusi Jacobi mempercepat algoritma Euclid-Jacobi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Meninjau ringkas (a/n) = &Pi;(a/p<sub>i</sub>)<sup>e<sub>i</sub></sup> (detail penuh milik Buku 18) (Niven dkk., 1991, Bab 3, &sect;3.3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m, n ganjil positif, gcd(m, n) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hukum tambahan dan resiprokusi berlaku identik dengan simbol Legendre.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (1001/9907), tukar langsung +(9907/1001) menghindari faktorisasi 1001=7&middot;11&middot;13. Latihan: evaluasi (45/101) tanpa memfaktorkan 45.</p>
  <h4>Batas Cakupan</h4><p>Karakter Dirichlet dan uji Solovay-Strassen tetap di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Langsung menjawab kebutuhan efisiensi dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira (a/n) = 1 menjamin akar kuadrat mod n untuk n komposit.</p>
  </details>

  <details>
  <summary><h3>B. Sketsa Bukti Resiprokusi untuk Dua Bilangan Ganjil Koprima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat aditivitas paritas f(ab) &equiv; f(a)+f(b) dan g(ab) &equiv; g(a)+g(b) mod 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mewariskan hukum resiprokusi dari prima ke bilangan ganjil komposit.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Membuktikan f(n)=(n&minus;1)/2 dan g(n)=(n&sup2;&minus;1)/8 bersifat aditif mod 2 (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ab&minus;1 = (a&minus;1)(b&minus;1)+(a&minus;1)+(b&minus;1), suku pertama habis dibagi 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kedua ruas dengan 2 lalu reduksi mod 2 untuk f; ulangi untuk a&sup2;b&sup2;&minus;1 pada g.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji a=3, b=5: f(15)=7 &equiv; 1+2=3 (mod 2); g(15)=28 &equiv; 1+3=4 (mod 2). Latihan: perluas dengan induksi untuk r faktor.</p>
  <h4>Batas Cakupan</h4><p>Hanya bagian yang mengaitkan resiprokusi ke komposit.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi langkah pertukaran Bab 6 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis f(ab)=f(a)+f(b) sebagai kesamaan eksak.</p>
  </details>

  <details>
  <summary><h3>C. Peringatan Interpretasi: Pseudoresidu Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan contoh klasik di mana (a/n) = 1 tetapi x&sup2; &equiv; a (mod n) tak bersolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan contoh tandingan pseudoresidu dan menjelaskan penyebabnya.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Produk (&minus;1)(&minus;1) = +1 menutupi dua faktor prima non-residu (Burton, 2011, Bab 9, &sect;9.4).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pseudoresidu: (a/n) = 1 namun &exist; p | n dengan (a/p) = &minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa (a/p) pada setiap faktor prima p | n sebelum menyatakan ada akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil a=2, n=15=3&middot;5: (2/3)=&minus;1 dan (2/5)=&minus;1 &rArr; (2/15)=+1, padahal kuadrat mod 15 hanya {0,1,4,6,9,10}. Latihan: cari contoh dengan n=21.</p>
  <h4>Batas Cakupan</h4><p>Katalog lengkap pseudoresidu menjadi milik Buku 18.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah tafsir di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai implikasi dua arah dari modulus prima pada modulus komposit.</p>
  </details>

  <details>
  <summary><h3>D. Kasus Nilai 0 dan Faktor Persekutuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penghentian dini ketika gcd(a, n) &gt; 1 selama reduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai simbol (a/n) = 0 dari ketiadaan solusi kongruensi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Menegaskan gcd(a, n) &gt; 1 &rArr; (a/n) = 0 (Niven dkk., 1991, Bab 3, &sect;3.3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>x&sup2; &equiv; 0 (mod p&sup2;) bersolusi walau (0/p&sup2;) = 0; x&sup2; &equiv; p (mod p&sup2;) tidak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan rantai Jacobi segera bila ditemukan FPB &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (21/35), FPB=7 &gt; 1 &rArr; (21/35)=0. Latihan: uji eksistensi x&sup2; &equiv; 21 (mod 35) lewat CRT.</p>
  <h4>Batas Cakupan</h4><p>Solusi kasus tak koprima dibahas lewat CRT dan Hensel di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan penghentian dengan syarat eksistensi solusi.</p>
  <h4>Kesalahan umum</h4><p>Mengira (a/n) = 0 berarti tidak pernah ada solusi.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Sifat Bertahan vs Gugur (Legendre vs Jacobi)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas pasti saat berpindah dari prima p ke ganjil komposit n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lima sifat yang bertahan dan dua sifat yang gugur.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bertahan: periodisitas, multiplikativitas ganda, hukum tambahan 1&ndash;2, resiprokusi. Gugur: uji akar dua arah dan kriteria Euler (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan 2 kolom Legendre vs Jacobi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri tanda &lsquo;Berlaku&rsquo; atau &lsquo;Gugur + contoh tandingan&rsquo;.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a=2, n=9: 2<sup>4</sup>=16&equiv;7&ne;&plusmn;1 (mod 9) padahal (2/9)=1. Latihan: cari satu pasangan bohong Euler.</p>
  <h4>Batas Cakupan</h4><p>Bilangan Carmichael dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menutup tinjauan komposit menuju klasifikasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira kriteria Euler selalu benar untuk simbol Jacobi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Klasifikasi Nilai (a/p) sebagai Fungsi dari Kelas Prima p</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah pertanyaan: menentukan semua kelas residu prima p mod 4|a| sehingga (a/p) = 1.</p>

  <details>
  <summary><h3>A. Metode Umum Menentukan Kelas Prima p mod 4|a|</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prosedur CRT untuk mengubah (a/p) = 1 menjadi syarat kongruensi pada p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kriteria kelas prima untuk sebarang a bebas kuadrat kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Faktorkan a, balik tiap faktor ganjil memakai resiprokusi, gabungkan dengan CRT (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Modulus M = 4|a| (dapat diringkas ke |a| bila a &equiv; 1 mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh kombinasi tanda yang menghasilkan produk +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 5 (&equiv; 1 mod 4): (5/p) = (p/5), sehingga (5/p) = 1 &hArr; p &equiv; 1, 4 (mod 5). Latihan: ubah ke kelas mod 20.</p>
  <h4>Batas Cakupan</h4><p>Teori umum konduktor karakter Dirichlet berada di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menjawab tuntas dugaan Euler dari Bab 1 Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Memakai modulus 4|a| tanpa menyederhanakan saat a &equiv; 1 (mod 4).</p>
  </details>

  <details>
  <summary><h3>B. Karakter Kuadratik untuk a = 3 dan a = &minus;3</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kriteria lengkap bagi (3/p) dan (&minus;3/p) modulo 12 dan modulo 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan (3/p)=1 &hArr; p&equiv;&plusmn;1 (mod 12) dan (&minus;3/p)=1 &hArr; p&equiv;1 (mod 3).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Evaluasi (&minus;1)<sup>(p&minus;1)/2</sup>(p/3) pada empat kelas mod 12 (Burton, 2011, Bab 9, &sect;9.2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kelas koprima mod 12: {1, 5, 7, 11}.</p>
  <h4>Rumus &amp; prosedur</h4><p>1&rarr;+1, 5&rarr;&minus;1, 7&rarr;&minus;1, 11&rarr;+1; untuk &minus;3 faktor (&minus;1/p) saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek p=13 (4&sup2;&equiv;3), p=11 (5&sup2;&equiv;3), p=7 (2&sup2;&equiv;&minus;3). Latihan: uji p=23, 29, 31.</p>
  <h4>Batas Cakupan</h4><p>Keterwakilan x&sup2;+3y&sup2; menjadi milik Buku 22.</p>
  <h4>Keterkaitan</h4><p>Pola kerja bagi Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengira (&minus;3/p) bergantung pada kelas p mod 4.</p>
  </details>

  <details>
  <summary><h3>C. Karakter Kuadratik untuk a = &minus;5, 7, dan &minus;7</h3></summary>
  <p><strong>Catatan:</strong> Merakit kelas prima mod 20 dan mod 28 dengan CRT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan seluruh kelas p mod 28 untuk (7/p)=1 dan (&minus;7/p)=1.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(&minus;7/p)=(p/7) karena &minus;7&equiv;1 (mod 4); (7/p)=1 &hArr; p&equiv;&plusmn;1,&plusmn;3,&plusmn;9 (mod 28) (Niven dkk., 1991, Bab 3, &sect;3.1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Residu mod 7: {1,2,4}; non-residu: {3,5,6}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan (1 mod 4 &amp; {1,2,4} mod 7) dan (3 mod 4 &amp; {3,5,6} mod 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji p=19 (8&sup2;&equiv;7 mod 19) dan p=29 (6&sup2;&equiv;7 mod 29). Latihan: turunkan semua kelas p mod 20 untuk (&minus;5/p)=1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seri L Dirichlet.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis simetri 8D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cabang tanda (&minus;, &minus;) pada CRT.</p>
  </details>

  <details>
  <summary><h3>D. Simetri Kelas Residu: a &gt; 0 vs a &lt; 0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa daftar kelas p solusi selalu berpasangan &plusmn;r saat a &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi simetri daftar kelas residu hanya dari tanda a.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk a &gt; 0, (a/4a&minus;p)=(a/p); untuk a &lt; 0, himpunan solusi asimetris (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S(a) = &minus;S(a) mod 4|a| bila a &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi p &rarr; 4|a| &minus; p dan periksa perubahan tanda faktor (&minus;1/p) dan (p/q<sub>i</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan a=3 (&plusmn;1 mod 12, simetris) vs a=&minus;3 (1,7 mod 12, tidak simetris). Latihan: uji a=6 dan a=&minus;6 mod 24.</p>
  <h4>Batas Cakupan</h4><p>Untuk a bebas kuadrat kecil.</p>
  <h4>Keterkaitan</h4><p>Mempermudah cek cepat tabel Bab 11 (Ireland &amp; Rosen, 1990, Bab 5, &sect;2).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua himpunan solusi selalu simetris &plusmn;r.</p>
  </details>

  <details>
  <summary><h3>E. Tak Hingga Banyak Prima pada Deret Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan (&minus;1/p), (&minus;3/p), dan (5/p) dalam bukti gaya Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketakhinggaan prima berbentuk 4k+1, 3k+1, dan 5k&plusmn;1.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pakai N=(2M)&sup2;+1 untuk 4k+1; N=(2M)&sup2;+3 untuk 3k+1; N=5M&sup2;&minus;1 untuk 5k&plusmn;1 (Hardy &amp; Wright, 2008, Bab 2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p | (x&sup2;&minus;a) dengan p &nmid; x &rArr; (a/p) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan berhingga, bentuk N yang tak habis dibagi prima terdaftar, ambil faktor prima p dari N.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4M&sup2;+1, setiap pembagi prima p memenuhi (&minus;1/p)=1 &rArr; p&equiv;1 (mod 4). Latihan: buktikan tak hingga prima 8k&plusmn;1 memakai 2M&sup2;&minus;1.</p>
  <h4>Batas Cakupan</h4><p>Teorema Dirichlet penuh berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Memperluas kegunaan resiprokusi melampaui kongruensi.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecualikan faktor prima pembagi 2a.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi Empiris Rumus Karakter pada Prima &lt; 100</h3></summary>
  <p><strong>Catatan:</strong> Menguji rumus kelas Bab 8 terhadap daftar prima awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan batas kelas menggunakan sampel prima kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji (3/p), (5/p), (7/p), (&minus;7/p) pada {11,13,17,19,23} (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Validasi silang tabel kelas vs perhitungan langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan p ke rumus mod 4|a|, lalu cek nilai (a/p).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a=7, p=23 (&equiv;23 mod 28): prediksi &minus;1; cek (7/23)=&minus;(23/7)=&minus;(2/7)=&minus;1. Latihan: uji p=29, 31, 37, 41.</p>
  <h4>Batas Cakupan</h4><p>Sampel penguat, bukan pengganti bukti.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecualikan p | a.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menentukan Keterjadian Akar Kuadratik dan Sistem Kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan resiprokusi kuadratik untuk menyelesaikan ax&sup2;+bx+c&equiv;0 (mod n), pengangkatan Hensel, dan pengantar Tonelli-Shanks.</p>

  <details>
  <summary><h3>A. Persamaan Kuadrat Umum Modulo Prima Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Melengkapkan kuadrat untuk mereduksi ax&sup2;+bx+c&equiv;0 (mod p) menjadi y&sup2;&equiv;&Delta; (mod p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah solusi (0, 1, atau 2) menggunakan diskriminan &Delta;.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kalikan 4a (p &nmid; 2a) untuk mendapat (2ax+b)&sup2;&equiv;b&sup2;&minus;4ac=&Delta; (mod p) (Burton, 2011, Bab 9, &sect;9.1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta; = b&sup2;&minus;4ac; jumlah solusi N = 1 + (&Delta;/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung &Delta; mod p lalu evaluasi (&Delta;/p) dengan resiprokusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji x&sup2;+x+5&equiv;0 (mod 31): &Delta;=&minus;19&equiv;12; (12/31)=(3/31)=&minus;(31/3)=&minus;1 &rArr; 0 solusi. Latihan: uji 2x&sup2;+7x+1&equiv;0 (mod 43).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus p=2 atau p|a.</p>
  <h4>Keterkaitan</h4><p>Menggunakan Bab 6 sebagai subrutin.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat p &nmid; a sebelum memakai diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Eksistensi Akar Modulo Komposit Bebas Kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan uji resiprokusi tiap faktor prima dengan CRT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah solusi pasti x&sup2;&equiv;a (mod p<sub>1</sub>&hellip;p<sub>k</sub>).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pecah ke tiap prima ganjil, hitung N<sub>i</sub>=1+(a/p<sub>i</sub>), lalu kalikan (Niven dkk., 1991, Bab 2, &sect;2.3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N = &Pi;<sub>i=1</sub><sup>k</sup>(1 + (a/p<sub>i</sub>)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Berhenti dengan 0 solusi begitu satu faktor prima memberi (a/p<sub>i</sub>) = &minus;1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x&sup2;&equiv;11 (mod 105), 105=3&middot;5&middot;7 dan (11/3)=(2/3)=&minus;1 &rArr; 0 solusi. Pada x&sup2;&equiv;16 (mod 105), ada 2<sup>3</sup>=8 solusi. Latihan: cek x&sup2;&equiv;29 (mod 77).</p>
  <h4>Batas Cakupan</h4><p>Kasus berpangkat p<sup>e</sup> ditangani di 9C.</p>
  <h4>Keterkaitan</h4><p>Koreksi langsung atas jebakan pseudoresidu Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan N<sub>i</sub> alih-alih mengalikannya.</p>
  </details>

  <details>
  <summary><h3>C. Pengangkatan Akar ke Modulus Pangkat Prima (Hensel)</h3></summary>
  <p><strong>Catatan:</strong> Mengangkat solusi x<sub>1</sub> mod p ke mod p<sup>2</sup> dan p<sup>3</sup> menggunakan turunan f'(x)=2x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan iterasi Newton-Hensel untuk prima ganjil p.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk p ganjil dan p &nmid; a, f'(x<sub>1</sub>)=2x<sub>1</sub>&not;&equiv;0 (mod p) sehingga angkatan unik (Niven dkk., 1991, Bab 2, &sect;2.6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>x<sub>k+1</sub> = x<sub>k</sub> + t&middot;p<sup>k</sup> dengan t &equiv; &minus;[(x<sub>k</sub>&sup2;&minus;a)/p<sup>k</sup>](2x<sub>k</sub>)<sup>&minus;1</sup> (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji (a/p)=1, cari x<sub>1</sub>, lalu terapkan rumus pengangkatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Angkat x&sup2;&equiv;2 (mod 7) dari x<sub>1</sub>=3: t&equiv;&minus;1&middot;6<sup>&minus;1</sup>&equiv;1 (mod 7) &rArr; x<sub>2</sub>=10 (mod 49), lalu x<sub>3</sub>=108 (mod 343). Latihan: angkat x<sub>1</sub>=4 ke mod 49.</p>
  <h4>Batas Cakupan</h4><p>Kasus p=2 dibahas di 9D.</p>
  <h4>Keterkaitan</h4><p>Mengubah uji eksistensi menjadi akar nyata mod p<sup>e</sup>.</p>
  <h4>Kesalahan umum</h4><p>Mengambil invers terhadap p<sup>k</sup> bukan p.</p>
  </details>

  <details>
  <summary><h3>D. Kasus Khusus Modulus Pangkat Dua (2<sup>e</sup>)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat solusi x&sup2;&equiv;a (mod 2<sup>e</sup>) untuk a ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung N(2<sup>e</sup>) dan menggabungkannya dengan faktor ganjil lewat CRT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>e=1: 1 solusi; e=2: 2 solusi &hArr; a&equiv;1 (mod 4); e&ge;3: 4 solusi &hArr; a&equiv;1 (mod 8) (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N(2<sup>e</sup>) &isin; {0, 1, 2, 4}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek a mod 8 terlebih dahulu untuk e &ge; 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x&sup2;&equiv;17 (mod 40): 17&equiv;1 (mod 8) memberi 4 solusi, (17/5)=&minus;1 memberi 0 &rArr; total 0. Pada x&sup2;&equiv;1 (mod 40), ada 8 solusi. Latihan: cek x&sup2;&equiv;9 (mod 56).</p>
  <h4>Batas Cakupan</h4><p>Struktur grup unit mod 2<sup>e</sup> berada di Buku 13&ndash;14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh bilangan bulat positif n.</p>
  <h4>Kesalahan umum</h4><p>Mengira x&sup2;&equiv;a (mod 2<sup>e</sup>) hanya punya 2 solusi.</p>
  </details>

  <details>
  <summary><h3>E. Algoritma Tonelli-Shanks Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penarikan akar langsung saat p&equiv;3 (mod 4) dan iterasi Tonelli-Shanks saat p&equiv;1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung akar x&sup2;&equiv;a (mod p) pada kedua kelas prima.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Untuk p&equiv;3 (mod 4): x=&plusmn;a<sup>(p+1)/4</sup> mod p; untuk p&equiv;1 (mod 4): faktorisasi p&minus;1=Q&middot;2<sup>S</sup> (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Invarian r&sup2;&equiv;a&middot;t (mod p); z non-residu kuadratik mod p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inisialisasi c=z<sup>Q</sup>, r=a<sup>(Q+1)/2</sup>, t=a<sup>Q</sup>, m=S; iterasi sampai t=1.</p>
  <h4>Contoh &amp; latihan</h4><p>a=10, p=13: z=2, Q=3, S=2, akar &plusmn;7. a=5, p=41: akar &plusmn;28. Latihan: hitung akar x&sup2;&equiv;7 (mod 19).</p>
  <h4>Batas Cakupan</h4><p>Algoritma Cipolla dan analisis probabilistik penuh di Buku 38.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju komputasi kriptografi.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus a<sup>(p+1)/4</sup> pada p&equiv;1 (mod 4).</p>
  </details>

  <details>
  <summary><h3>F. Biaya Deterministik Uji Eksistensi vs Hitung Akar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat deterministik uji resiprokusi dari pencarian non-residu z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa uji (a/p) selalu dijalankan sebelum Tonelli-Shanks.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pencarian z berjalan cepat secara probabilistik (rata-rata 2 percobaan) (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Uji (a/p): deterministik O(log&sup2; p); cari z: Las Vegas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan (a/p) = 1 dulu sebelum menjalankan iterasi akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada a=5, p=41: uji (5/41)=+1 tuntas dalam 2 langkah, baru cari z=3. Latihan: jelaskan mengapa z=2 selalu bekerja saat p&equiv;3,5 (mod 8).</p>
  <h4>Batas Cakupan</h4><p>Hipotesis Riemann Umum (GRH) di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 menuju Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Tonelli-Shanks pada non-residu kuadratik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Resiprokusi dan Bentuk Kuadrat Biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan resiprokusi untuk menyaring pembagi prima dari bentuk kuadrat ax&sup2;+bxy+cy&sup2;.</p>

  <details>
  <summary><h3>A. Diskriminan dan Syarat Pembagi Prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan p | (x&sup2;&minus;dy&sup2;) dengan p &nmid; 2dy &rArr; (d/p) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat perlu kelas prima pembagi x&sup2;+ny&sup2;.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kalikan x&sup2;&equiv;dy&sup2; (mod p) dengan y<sup>&minus;2</sup> sehingga (d/p)=1 (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diskriminan D = b&sup2;&minus;4ac.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika p &nmid; 2aD membagi f(x, y) secara primitif, maka (D/p) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x&sup2;+2y&sup2;, D=&minus;8 &rArr; (&minus;2/p)=1 &hArr; p&equiv;1,3 (mod 8). Latihan: tentukan syarat perlu p mod 20 untuk x&sup2;+5y&sup2;.</p>
  <h4>Batas Cakupan</h4><p>Kecukupan keterwakilan prima adalah topik Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menerapkan klasifikasi Bab 8 ke bentuk kuadrat.</p>
  <h4>Kesalahan umum</h4><p>Mengira (D/p)=1 selalu cukup untuk keterwakilan p = x&sup2;+ny&sup2;.</p>
  </details>

  <details>
  <summary><h3>B. Pembagi Prima x&sup2;+y&sup2; dan x&sup2;+xy+y&sup2;</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan tidak ada prima 4k+3 membagi x&sup2;+y&sup2; secara primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan syarat pembagi prima untuk D=&minus;4 dan D=&minus;3.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pakai (&minus;1/p)=1 &hArr; p&equiv;1 (mod 4) dan (&minus;3/p)=1 &hArr; p&equiv;1 (mod 3) (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>x&sup2;+xy+y&sup2; &rArr; (2x+y)&sup2; &equiv; &minus;3y&sup2; (mod p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji p mod 4 atau mod 3 untuk menyaring pembagi.</p>
  <h4>Contoh &amp; latihan</h4><p>19 &equiv; 1 (mod 3) dapat membagi (2&sup2;+2&middot;3+3&sup2;=19), sedangkan 17 &equiv; 2 (mod 3) mustahil. Latihan: uji p = 23 pada x&sup2;+y&sup2;.</p>
  <h4>Batas Cakupan</h4><p>Teorema dua kuadrat Fermat utuh berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Dasar menuju Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kasus trivial p | x dan p | y.</p>
  </details>

  <details>
  <summary><h3>C. Batas Resiprokusi pada n = 5 (Pengantar Class Number)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa p=3 dan 7 membagi x&sup2;+5y&sup2; namun tak terwakili olehnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan syarat keterbagian dari syarat keterwakilan langsung.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dua kelas bentuk tereduksi pada D=&minus;20: x&sup2;+5y&sup2; dan 2x&sup2;+2xy+3y&sup2; (Lemmermeyer, 2000, Bab 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>(&minus;5/p)=1 &hArr; p&equiv;1,3,7,9 (mod 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y &ge; 1, x&sup2;+5y&sup2; &ge; 5 sehingga 3 tak terwakili.</p>
  <h4>Contoh &amp; latihan</h4><p>29 = 3&sup2;+5&middot;2&sup2;, sedangkan 23 = 2(&minus;1)&sup2;+2(&minus;1)(3)+3(3)&sup2;. Latihan: buktikan 13 bukan pembagi primitif x&sup2;+5y&sup2;.</p>
  <h4>Batas Cakupan</h4><p>Teori genus penuh di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas alamiah alat resiprokusi.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim setiap p dengan (&minus;5/p)=1 berbentuk x&sup2;+5y&sup2;.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk Indefinit x&sup2;&minus;2y&sup2; dan x&sup2;&minus;3y&sup2;</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan karakter (2/p) dan (3/p) pada diskriminan positif D=8 dan D=12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring pembagi prima bentuk indefinit.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(2/p)=1 &hArr; p&equiv;&plusmn;1 (mod 8); (3/p)=1 &hArr; p&equiv;&plusmn;1 (mod 12) (Hardy &amp; Wright, 2008, Bab 14).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>D=+8 dan D=+12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sama seperti bentuk definit: p | (x&sup2;&minus;dy&sup2;) &rArr; (d/p)=1.</p>
  <h4>Contoh &amp; latihan</h4><p>17 = 5&sup2;&minus;2&middot;2&sup2; (17&equiv;1 mod 8); 13 = 4&sup2;&minus;3&middot;1&sup2; (13&equiv;1 mod 12). Latihan: uji p=19 pada x&sup2;&minus;3y&sup2;.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Pell berada di rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menerapkan simetri Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa bentuk indefinit dapat bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Penyaring Prima Bentuk Kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun tabel cepat untuk 6 bentuk kuadrat standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempercepat pemeriksaan faktor prima barisan n&sup2;+d.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tabel penyaring untuk d &isin; {1,2,3,&minus;2,&minus;3,5} (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Calon faktor ganjil p dari n&sup2;+d memenuhi (&minus;d/p)=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lewati setiap prima uji dengan (&minus;d/p)=&minus;1.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 10&sup2;+1=101: hanya uji prima 4k+1 &le; &radic;101 (hanya p=5) &rArr; 101 prima! Latihan: periksa 11&sup2;+2=123.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti GNFS/ECM.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi bentuk kuadrat menuju tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguji prima pembagi diskriminan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Interpretasi Hasil, Tabel Langkah, dan Katalog Pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan matriks tanda, templat tabel 5 kolom, katalog karakter kecil, dan daftar periksa 5 butir.</p>

  <details>
  <summary><h3>A. Matriks Tanda (p/q) untuk Prima p, q &le; 29</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel silang 9&times;9 guna memvalidasi simetri dan asimetri tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca blok asimetris 4k+3 pada tabel prima kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mencantumkan {3,5,7,11,13,17,19,23,29} dengan diagonal bernilai 0 (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>M<sub>p,q</sub> = (p/q) &isin; {&minus;1,0,1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi segitiga atas lalu cerminkan ke segitiga bawah memakai tanda mod 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Subblok {3,7,11,19}: (3/7)=&minus;(7/3), (7/11)=&minus;(11/7), (11/19)=&minus;(19/11). Latihan: lengkapi baris p=29.</p>
  <h4>Batas Cakupan</h4><p>Khusus prima kecil sebagai rujukan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan tabel intuisi Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Membaca indeks (p/q) terbalik pada entri asimetris.</p>
  </details>

  <details>
  <summary><h3>B. Templat Tabel Langkah 5 Kolom</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format audit konsisten untuk evaluasi simbol panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun jejak 5 kolom tanpa menggabungkan dua aturan dalam satu baris.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kolom: No, Aturan, Kondisi mod 4/8, s, Simbol tersisa (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Invarian baris: s<sub>i</sub>(a<sub>i</sub>/n<sub>i</sub>)=(a<sub>0</sub>/n<sub>0</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Satu aturan tunggal per baris agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh pada (103/19): Reduksi | 103 mod 19=8 | s=&minus;1 | (8/19). Latihan: buat tabel 5 kolom untuk (211/317).</p>
  <h4>Batas Cakupan</h4><p>Tidak wajib pada soal 2 langkah.</p>
  <h4>Keterkaitan</h4><p>Menopang disiplin kerja Bab 14&ndash;18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan reduksi dan penukaran pada satu baris.</p>
  </details>

  <details>
  <summary><h3>C. Katalog Karakter Periodik |a| &le; 10</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun kriteria (a/p)=1 untuk bilangan bebas kuadrat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk kondisi mod 4, 8, 12, 20, 24, 28, dan 40.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Mencakup a=&minus;1, 2, &minus;2, 3, &minus;3, 5, &minus;5, 6, &minus;6, 7, &minus;7, 10, &minus;10 (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (a, M, himpunan kelas residu p mod M).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan tanda faktor primanya pada KPK modulus masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a=6: (6/p)=1 &hArr; p&equiv;&plusmn;1,&plusmn;5 (mod 24); uji p=29 (8&sup2;&equiv;6 mod 29). Latihan: verifikasi a=10 mod 40.</p>
  <h4>Batas Cakupan</h4><p>Bilangan kuadrat dilewati karena trivial.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat untuk Bab 14&ndash;16.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat p &nmid; 2a pada prima kecil.</p>
  </details>

  <details>
  <summary><h3>D. Distribusi Residu pada Interval Setengah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cacah residu di (0, p/2) vs (p/2, p) untuk p&equiv;1 dan p&equiv;3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan simetri residu kuadratik dari nilai (&minus;1/p).</p>
  <h4>Poin bahasan</h4><ul>
    <li>p&equiv;1 (mod 4): simetris (R<sub>1</sub>=R<sub>2</sub>); p&equiv;3 (mod 4): anti-simetris (R<sub>1</sub>&gt;R<sub>2</sub>) (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R<sub>1</sub> = |Q(p) &cap; (0, p/2)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan mendaftar himpunan {x&sup2; mod p : 1 &le; x &le; (p&minus;1)/2}.</p>
  <h4>Contoh &amp; latihan</h4><p>p=11: R<sub>1</sub>=4 ({1,3,4,5}), R<sub>2</sub>=1 ({9}). p=13: R<sub>1</sub>=3, R<sub>2</sub>=3. Latihan: hitung untuk p=17 dan 19.</p>
  <h4>Batas Cakupan</h4><p>Rumus bilangan kelas Dirichlet berada di luar buku.</p>
  <h4>Keterkaitan</h4><p>Penafsiran struktural atas Lemma Gauss.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebaran residu selalu 50-50.</p>
  </details>

  <details>
  <summary><h3>E. Checklist Verifikasi 5 Butir Pra-Klaim</h3></summary>
  <p><strong>Catatan:</strong> Merangkum 5 pengecekan wajib sebelum menyatakan hasil akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit jawaban sendiri dalam 30 detik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cek penyebut ganjil positif, FPB awal, faktor 2, tanda s, dan batas tafsir Jacobi (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lima cek wajib sebelum kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan terbitkan hasil bila satu butir belum tercentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (2/15)=+1, mengklaim akar ada adalah gagal cek ke-5. Latihan: terapkan 5 cek pada (&minus;15/97).</p>
  <h4>Batas Cakupan</h4><p>Alat disiplin pengerjaan manual.</p>
  <h4>Keterkaitan</h4><p>Menjembatani katalog kesalahan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai angka akhir tanpa cek konvensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sekilas Bukti Aljabar (Jumlah Gauss) dan Koneksi Lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan bukti alternatif berbasis jumlah Gauss g<sub>a</sub> dan menjembatani pembaca menuju resiprokusi pangkat tinggi.</p>

  <details>
  <summary><h3>A. Definisi Jumlah Gauss Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan g<sub>a</sub> = &Sigma;<sub>t=0</sub><sup>p&minus;1</sup>(t/p)&zeta;<sup>at</sup> dengan akar satuan ke-p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan g<sub>a</sub> = (a/p)g<sub>1</sub> untuk p &nmid; a.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Gunakan &zeta;=e<sup>2&pi;i/p</sup> dan substitusi u=at mod p (Ireland &amp; Rosen, 1990, Bab 6, &sect;3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>g = g<sub>1</sub>; g<sub>0</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>g<sub>a</sub> = (a<sup>&minus;1</sup>/p)g = (a/p)g.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=3: g=&zeta;&minus;&zeta;&sup2;=i&radic;3 &rArr; g&sup2;=&minus;3. Latihan: hitung g dan g&sup2; untuk p=5.</p>
  <h4>Batas Cakupan</h4><p>Tanda eksak g tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Dasar menuju teorema g&sup2;=p* di 12B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku t=0 atau mengira &zeta; real.</p>
  </details>

  <details>
  <summary><h3>B. Kuadrat Jumlah Gauss: g&sup2; = (&minus;1)<sup>(p&minus;1)/2</sup>p</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas g&sup2; = p* lewat ortogonalitas akar satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti bukti penjumlahan &Sigma;g<sub>a</sub>g<sub>&minus;a</sub>.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pakai &Sigma;<sub>a=0</sub><sup>p&minus;1</sup>&zeta;<sup>a(x+y)</sup>=p bila x&equiv;&minus;y mod p (Ireland &amp; Rosen, 1990, Bab 6, &sect;3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p* = (&minus;1)<sup>(p&minus;1)/2</sup>p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan (p&minus;1)(&minus;1/p)g&sup2; = p(p&minus;1) lalu coret (p&minus;1).</p>
  <h4>Contoh &amp; latihan</h4><p>p=7 &rArr; g&sup2;=&minus;7; p=13 &rArr; g&sup2;=+13. Latihan: verifikasi p=11.</p>
  <h4>Batas Cakupan</h4><p>Penentuan tanda Gauss berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada kongruensi g<sup>q</sup> mod q di 12C.</p>
  <h4>Kesalahan umum</h4><p>Menulis g&sup2;=p tanpa faktor tanda.</p>
  </details>

  <details>
  <summary><h3>C. Sketsa Bukti Resiprokusi dari g<sup>q</sup> mod q</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kongruensi Frobenius (x+y)<sup>q</sup>&equiv;x<sup>q</sup>+y<sup>q</sup> (mod q) di &Zopf;[&zeta;].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan 5 baris inti bukti resiprokusi via jumlah Gauss.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Samakan g<sup>q</sup>&equiv;(q/p)g dan g<sup>q</sup>=(p*)<sup>(q&minus;1)/2</sup>g&equiv;(p*/q)g (mod q) (Ireland &amp; Rosen, 1990, Bab 6, &sect;3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kongruensi dalam gelanggang &Zopf;[&zeta;].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan dengan g untuk mencoret g&sup2;=p* yang koprima terhadap q, lalu simpulkan (q/p)=(p*/q).</p>
  <h4>Contoh &amp; latihan</h4><p>p=7, q=11: p*=&minus;7, (&minus;7/11)=(4/11)=1 dan (11/7)=(4/7)=1. Latihan: uji p=5, q=13.</p>
  <h4>Batas Cakupan</h4><p>Detail teori ideal di &Zopf;[&zeta;] di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa p* begitu fundamental.</p>
  <h4>Kesalahan umum</h4><p>Mencoret g langsung tanpa mengalikan g terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Bukti Cepat (2/p) Lewat Akar Satuan ke-8</h3></summary>
  <p><strong>Catatan:</strong> Memakai &tau;=&alpha;+&alpha;<sup>&minus;1</sup>=&radic;2 dengan &alpha;=e<sup>&pi;i/4</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan (2/p)=(&minus;1)<sup>(p&sup2;&minus;1)/8</sup> dalam 4 baris.</p>
  <h4>Poin bahasan</h4><ul>
    <li>&tau;&sup2;=2 &rArr; &tau;<sup>p</sup>&equiv;(2/p)&tau; dan &tau;<sup>p</sup>&equiv;&alpha;<sup>p</sup>+&alpha;<sup>&minus;p</sup> (mod p) (Ireland &amp; Rosen, 1990, Bab 6, &sect;2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&alpha;<sup>4</sup>=&minus;1; &alpha;<sup>8</sup>=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tanda &alpha;<sup>p</sup>+&alpha;<sup>&minus;p</sup> untuk p&equiv;&plusmn;1 vs &plusmn;3 (mod 8).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p&equiv;3 (mod 8): &alpha;<sup>3</sup>+&alpha;<sup>5</sup>=&minus;&tau; &rArr; (2/p)=&minus;1. Latihan: cek p&equiv;5 (mod 8).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti titik kisi Bab 3.</p>
  <h4>Keterkaitan</h4><p>Paralel aljabar atas hukum tambahan kedua.</p>
  <h4>Kesalahan umum</h4><p>Mengira &alpha;<sup>4</sup> = +1.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan ke Resiprokusi Kubik dan Bikuadratik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan gelanggang alamiah resiprokusi pangkat lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut &Zopf;[&omega;] untuk kubik dan &Zopf;[i] untuk bikuadratik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pangkat 3 hidup di bilangan Eisenstein &Zopf;[&omega;], pangkat 4 di bilangan Gauss &Zopf;[i] (Lemmermeyer, 2000, Bab 5&ndash;7).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>2&rarr;&Zopf;; 3&rarr;&Zopf;[&omega;]; 4&rarr;&Zopf;[i].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakter bernilai akar satuan ke-n menggantikan {&plusmn;1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Di &Zopf;[i], bilangan 2 beramifikasi sebagai &minus;i(1+i)&sup2;. Latihan: bandingkan p&equiv;1 (mod 4) dengan p=a&sup2;+b&sup2;.</p>
  <h4>Batas Cakupan</h4><p>Resiprokusi Artin berada di luar lingkup seri elementer.</p>
  <h4>Keterkaitan</h4><p>Menutup bab teoretis menuju katalog kesalahan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira resiprokusi kubik berbentuk sederhana di &Zopf;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Katalog Kesalahan Umum dalam Resiprokusi Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima jebakan utama dalam perhitungan dan pembuktian resiprokusi kuadratik beserta cara mencegahnya.</p>

  <details>
  <summary><h3>A. Salah Tanda pada Pertukaran Prima (3 mod 4 vs 1 mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan memberi tanda minus hanya karena kedua prima kongruen mod 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan tanda resiprokusi secara cepat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tanda berubah HANYA bila keduanya &equiv; 3 (mod 4) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi (1,1), (1,3), (3,1) &rarr; +; hanya (3,3) &rarr; &minus;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan (a mod 4, n mod 4) secara eksplisit sebelum menukar.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah: (5/13)=&minus;(13/5). Benar: +(13/5)=(3/5)=&minus;1. Latihan: perbaiki tanda pada (17/29), (11/23), (7/13).</p>
  <h4>Batas Cakupan</h4><p>Khusus kesalahan aturan utama.</p>
  <h4>Keterkaitan</h4><p>Pencegahan bagi latihan Bab 14&ndash;15.</p>
  <h4>Kesalahan umum</h4><p>Menaksir mod 4 secara sepintas pada bilangan multi-digit.</p>
  </details>

  <details>
  <summary><h3>B. Menukar Pembilang Genap Sebelum Mengeluarkan 2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa (6/19)=&minus;(19/6) tidak sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu selalu mengecek paritas pembilang setelah tiap reduksi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Simbol dengan penyebut genap tidak terdefinisi pada Legendre maupun Jacobi (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat penyebut wajib: ganjil positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika a genap, wajib jalankan Aturan 2 sampai a ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Benar: (14/19)=(2/19)(7/19)=(&minus;1)[&minus;(19/7)]=+(5/7)=+(7/5)=(2/5)=&minus;1. Latihan: perbaiki (22/37)=+(37/22).</p>
  <h4>Batas Cakupan</h4><p>Disiplin urutan algoritma.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Aturan 2 dari Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Tergesa-gesa membalik karena pembilang lebih kecil.</p>
  </details>

  <details>
  <summary><h3>C. Salah Menghitung Kelas mod 8 pada (2/p)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesalahan menukar kelas 3, 5, dan 7 mod 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan (2/p) tanpa ragu memakai patokan prima kecil.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Patokan cepat: (2/3)=&minus;1, (2/5)=&minus;1, (2/7)=+1 (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p&equiv;1,7 (mod 8) &rarr; +1; p&equiv;3,5 (mod 8) &rarr; &minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi p dengan kelipatan 8 terdekat sebelum menentukan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>37=32+5&equiv;5 (mod 8) &rArr; (2/37)=&minus;1 (sering keliru dikira 1 mod 8). Latihan: uji p=53, 59, 67, 73.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula pada simbol Jacobi.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat berantai Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai kelas mod 4 untuk menentukan (2/p).</p>
  </details>

  <details>
  <summary><h3>D. Salah Tafsir (a/n) = 1 untuk Modulus Komposit</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi anggapan bahwa nilai Jacobi +1 menjamin eksistensi akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntut pemeriksaan tiap faktor prima p | n.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji eksistensi akar &hArr; &forall; p | n, (a/p) = 1 (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pseudoresidu: (a/n)=1 tetapi ada p|n dengan (a/p)=&minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan modulus sebelum menyimpulkan ada solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>(2/15)=1 namun tidak ada akar karena (2/3)=&minus;1. Latihan: uji x&sup2;&equiv;3 (mod 35).</p>
  <h4>Batas Cakupan</h4><p>Pseudoprima Euler dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Konsistensi batas Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung menarik kesimpulan akar ada dari nilai Jacobi.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan Konvensi Nilai 0 Saat p | a</h3></summary>
  <p><strong>Catatan:</strong> Membedakan (a/p) = 0 dari ketiadaan solusi kongruensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghentikan rantai segera setelah a mod p = 0.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Konvensi baku: a&equiv;0 (mod p) &rArr; (a/p)=0 walau x=0 adalah solusi (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>(0/p) = 0 (bukan 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek a = 0 tepat setelah setiap langkah reduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>(102/17)=0 karena 102=6&middot;17. Latihan: hitung (91/13) dan banyaknya solusi x&sup2;&equiv;91 (mod 13).</p>
  <h4>Batas Cakupan</h4><p>Khusus definisi nilai batas 0.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai simbol 0 dengan 0 solusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Paket Latihan Terstruktur Lemma Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pencacahan &mu;, paritas jumlah lantai S(a, p), dan bukti mini langsung dari Lemma Gauss.</p>

  <details>
  <summary><h3>A. Latihan Dasar Pencacahan &mu; (p &le; 17)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun himpunan produk mod p untuk enam pasangan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung &mu; dengan ketelitian 100% pada p &le; 17.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kerjakan (2/7), (3/7), (2/11), (5/11), (3/13), dan (5/17) murni dengan Lemma Gauss (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>m=(p&minus;1)/2; tandai sisa &gt; m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan baris k, baris ak mod p, dan total tanda bintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel (5/11): produk {5,10,4,9,3}, sisa &gt;5 adalah {10,9}, &mu;=2, nilai +1. Latihan: kerjakan 5 pasangan lain.</p>
  <h4>Batas Cakupan</h4><p>Tanpa memakai resiprokusi.</p>
  <h4>Keterkaitan</h4><p>Mengokohkan Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di k=m&minus;1 atau memasukkan k=m+1.</p>
  </details>

  <details>
  <summary><h3>B. Latihan Paritas Jumlah Lantai S(a, p)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung S(a, p) untuk lima pasangan dengan a ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi S(a, p) &equiv; &mu;(a, p) (mod 2).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung S(3,13), S(5,19), S(7,17), S(3,23), dan S(11,13) (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S(a,p) = &Sigma;<sub>k=1</sub><sup>(p&minus;1)/2</sup> &lfloor;ak/p&rfloor;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan hasil bagi bulat ak // p lalu ambil paritas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel S(3,13)=0+0+0+0+1+1=2 (genap &rArr; +1). Latihan: selesaikan 4 soal sisanya.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk a ganjil.</p>
  <h4>Keterkaitan</h4><p>Mengukuhkan Lemma Eisenstein Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Memakai S(a,p) untuk a genap.</p>
  </details>

  <details>
  <summary><h3>C. Latihan Bukti Mini (3/p) dari Lemma Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan karakter p mod 12 secara langsung tanpa resiprokusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi interval [1, (p&minus;1)/2] dengan batas p/6 dan p/3.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Subinterval (p/6, p/3] dan (p/3, p/2] menentukan elemen penyumbang &mu;(3,p) (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas p/6 dan p/3 untuk a=3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah integer k pada subinterval tempat 3k mod p &gt; (p&minus;1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=13: (2,17; 4,33] memuat {3,4} &rArr; &mu;=2, nilai +1. Latihan: buktikan kasus p=12t+5 dan 12t+11.</p>
  <h4>Batas Cakupan</h4><p>Khusus a kecil seperti 3 dan 5.</p>
  <h4>Keterkaitan</h4><p>Memperdalam intuisi asli Gauss.</p>
  <h4>Kesalahan umum</h4><p>Salah membulatkan ujung interval.</p>
  </details>

  <details>
  <summary><h3>D. Latihan Komplemen &mu;(&minus;a, p) + &mu;(a, p) = m</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pemetaan r<sub>k</sub>(&minus;a)=&minus;r<sub>k</sub>(a) untuk menghitung karakter negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan (&minus;a/p) langsung dari nilai &mu;(a, p).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bila r<sub>k</sub> &isin; P maka &minus;r<sub>k</sub> &isin; &minus;P (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&mu;(&minus;a, p) = m &minus; &mu;(a, p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung &mu;(a, p), lalu kurangkan dari m=(p&minus;1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada a=3, p=11: &mu;(3,11)=2, m=5 &rArr; &mu;(&minus;3,11)=3 &rArr; (&minus;3/11)=&minus;1. Latihan: uji p=17 dan 19 untuk a=&minus;2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah syarat p &nmid; a.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2E ke multiplikativitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira &mu;(&minus;a, p) = &minus;&mu;(a, p).</p>
  </details>

  <details>
  <summary><h3>E. Latihan Mandiri Berpenilaian Diri</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan empat soal Lemma Gauss dengan verifikasi silang memakai resiprokusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketepatan pengerjaan sendiri tanpa kunci lengkap.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Soal: (7/19), (5/23), (2/29), dan (&minus;3/17) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cek silang: hasil Gauss harus identik dengan resiprokusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan dengan Lemma Gauss lebih dulu baru verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Target cek (7/19)=&minus;(19/7)=&minus;(5/7)=&minus;(7/5)=&minus;(2/5)=+1. Latihan: cek tiga soal lainnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai kalkulator pangkat besar.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan Gauss menuju Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke resiprokusi sebelum berlatih &mu;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Paket Latihan Terstruktur Teorema Resiprokusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan soal latihan resiprokusi berjenjang dari prima dua digit hingga perbandingan jalur Jacobi.</p>

  <details>
  <summary><h3>A. Evaluasi Dua Langkah (Prima Dua Digit)</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan hitung pada enam pasangan prima dua digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan tiap soal dalam kurang dari 45 detik.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kerjakan (13/29), (17/31), (19/41), (23/47), (29/53), (31/59) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Cek mod 4 pada setiap pertukaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis alasan perubahan tanda di tepi baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel: (19/41)=+(41/19)=(3/19)=&minus;(19/3)=&minus;(1/3)=&minus;1. Latihan: kerjakan lima pasangan lain.</p>
  <h4>Batas Cakupan</h4><p>Seluruh penyebut prima.</p>
  <h4>Keterkaitan</h4><p>Persiapan ke prima tiga digit Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Salah mereduksi 41 mod 19.</p>
  </details>

  <details>
  <summary><h3>B. Evaluasi Multi-Langkah (Prima Tiga Digit)</h3></summary>
  <p><strong>Catatan:</strong> Melatih rantai panjang 4&ndash;6 langkah memakai tabel 5 kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak tanda s tanpa galat pada lima soal tiga digit.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kerjakan (103/211), (127/307), (151/257), (193/401), (229/389) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Templat tabel 5 kolom dari Bab 11B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi minimal dua soal memakai jalur faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (103/211)=&minus;(211/103)=&minus;(5/103)=&minus;(103/5)=&minus;(3/5)=+1. Latihan: kerjakan empat soal tersisa.</p>
  <h4>Batas Cakupan</h4><p>Masih dalam jangkauan hitung kertas.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui s pada langkah pertengahan.</p>
  </details>

  <details>
  <summary><h3>C. Pembilang Negatif dan Faktor 2 Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memangkas faktor kuadrat sempurna sebelum memproses tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi (&minus;48/127), (&minus;72/191), (&minus;96/223), dan (&minus;160/311).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Tulis a=(&minus;1)&middot;2<sup>e</sup>&middot;b&sup2;&middot;c dan buang faktor b&sup2; coprime p (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>gcd(b, p)=1 &rArr; (b&sup2;/p)=1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluarkan tanda negatif lalu faktorkan kuadrat terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>(&minus;48/127)=(&minus;3/127)=(&minus;1/127)(3/127)=(&minus;1)(&minus;1)=+1. Latihan: selesaikan tiga soal sisanya.</p>
  <h4>Batas Cakupan</h4><p>Wajib cek gcd(b, p)=1.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan kecepatan hitung manual.</p>
  <h4>Kesalahan umum</h4><p>Membuang faktor kuadrat yang habis dibagi p.</p>
  </details>

  <details>
  <summary><h3>D. Mencari Parameter Tak Diketahui pada (a/p)</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan sistem dua kondisi simbol kuadratik secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengambil irisan kelas prima menggunakan CRT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Cari prima p &lt; 100 dengan (5/p)=(7/p)=1 (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Irisan kongruensi modulo KPK.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah tiap simbol ke daftar kelas residu lalu ambil irisannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: p=19, 29, 31 memenuhi (5/p)=(7/p)=1. Latihan: cari semua prima p &lt; 100 dengan (3/p)=1 dan (&minus;1/p)=&minus;1.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada rentang yang diminta.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 8 dan Bab 11 (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengambil gabungan alih-alih irisan.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Jalur Faktorisasi vs Jalur Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih langkah pada evaluasi (357/1009) lewat dua cara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan konsistensi hasil pada kedua jalur.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jalur 1: faktorkan 357=3&middot;7&middot;17; Jalur 2: tukar langsung Jacobi (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Metrik efisiensi: jumlah reduksi dan pertukaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dan cocokkan hasil akhir kedua jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur 2: +(1009/357)=(295/357)=+(357/295)=(62/295)=(2/295)(31/295)=(+1)(&minus;(295/31))=&minus;(16/31)=&minus;1. Latihan: konfirmasi lewat Jalur 1: (3/1009)(7/1009)(17/1009)=(+1)(+1)(&minus;1)=&minus;1.</p>
  <h4>Batas Cakupan</h4><p>Analisis asimtotik lengkap berada di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan murni menuju soal cerita Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda di salah satu faktor kecil Jalur 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita dan Aplikasi Kongruensi Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan masalah kontekstual ke bentuk x&sup2;&equiv;a (mod n) untuk diputuskan lewat resiprokusi kuadratik.</p>

  <details>
  <summary><h3>A. Pemodelan Keterbagian Persegi dan Pola Ubin</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan sisa pembagian luas persegi menjadi uji (r/p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kelayakan suatu sisa kuadrat modulo prima.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Modelkan n&sup2;&equiv;r (mod p) lalu uji (r/p) (Burton, 2011, Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ada solusi &hArr; (r/p) &isin; {0, 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi modulus prima lalu evaluasi simbol Legendre.</p>
  <h4>Contoh &amp; latihan</h4><p>Mungkinkah n&sup2; bersisa 17 mod 103? (17/103)=+(103/17)=(1/17)=+1 &rArr; mungkin. Latihan: uji sisa 19 mod 107.</p>
  <h4>Batas Cakupan</h4><p>Eksistensi mod p belum memberi n terkecil secara otomatis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kasus trivial r = 0.</p>
  </details>

  <details>
  <summary><h3>B. Diskriminan Bilangan Segitiga T<sub>n</sub></h3></summary>
  <p><strong>Catatan:</strong> Mengubah n(n+1)/2&equiv;c (mod p) menjadi (2n+1)&sup2;&equiv;8c+1 (mod p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kemunculan suatu sisa pada barisan bilangan segitiga.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kalikan 8 lalu tambah 1 untuk p ganjil (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>&Delta; = 8c + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ((8c+1)/p) dengan resiprokusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c=15, p=101: &Delta;=121=11&sup2; &rArr; pasti muncul. Latihan: cek c=7 mod 43.</p>
  <h4>Batas Cakupan</h4><p>Khusus p ganjil.</p>
  <h4>Keterkaitan</h4><p>Perluasan Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor 2 pada pecahan.</p>
  </details>

  <details>
  <summary><h3>C. Uji Sisa pada Barisan Polinomial Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan suatu prima tidak pernah membagi suku P(n)=an&sup2;+bn+c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketidakmungkinan keterbagian memakai (&Delta;/p)=&minus;1.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Hitung &Delta;=b&sup2;&minus;4ac dan periksa kelas p (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p | P(n) &rArr; (&Delta;/p) &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan (&Delta;/p) = &minus;1 untuk menyimpulkan tidak pernah terbagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Prima 199&equiv;3 (mod 4) memberi (&minus;1/199)=&minus;1 sehingga tak pernah membagi n&sup2;+1. Latihan: daftar prima p&lt;30 pembagi n&sup2;+n+2.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pembagi prima tunggal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek kasus p | &Delta;.</p>
  </details>

  <details>
  <summary><h3>D. Ilustrasi Pengodean Satu Bit (Goldwasser-Micali)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemanfaatan pseudoresidu dalam pembedaan bit 0 dan bit 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara pemilik faktor p, q mendekripsi ciphertext memakai (c/p).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bit 0 disandikan sebagai x&sup2; mod n; bit 1 sebagai z&middot;x&sup2; mod n dengan (z/p)=(z/q)=&minus;1 (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>n=pq; (z/n)=+1 tetapi (z/p)=&minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penerima menghitung (c/p): +1 &rarr; bit 0, &minus;1 &rarr; bit 1.</p>
  <h4>Contoh &amp; latihan</h4><p>n=33, z=2: kirim bit 1 dengan x=4 &rarr; c=32 mod 33; cek (32/3)=(2/3)=&minus;1 &rArr; bit 1. Latihan: sandikan bit 0 dengan x=5.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi matematis dasar; keamanan kriptografi di bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Aplikasi positif dari peringatan pseudoresidu Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih z dengan (z/n)=&minus;1 sehingga langsung terbaca publik.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Soal Cerita Dua Modulus (CRT)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyaknya residu x mod pq yang memenuhi dua kendala kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan eksistensi dan jumlah solusi simultan.</p>
  <h4>Poin bahasan</h4><ul>
    <li>N<sub>pq</sub>=(1+(a/p))(1+(b/q)) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dua syarat independen modulo p dan q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiap modulus secara terpisah lalu kalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>x&sup2;&equiv;2 (mod 7) dan x&sup2;&equiv;4 (mod 11) memberi 2&times;2=4 solusi mod 77. Latihan: ubah syarat kedua menjadi 6 mod 11.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eksistensi dan pencacahan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 menuju efisiensi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa nilai gabungan (a/pq).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Kerja Hitung dan Efisiensi Resiprokusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kompleksitas Lemma Gauss, kriteria Euler, dan algoritma Euclid-Jacobi.</p>

  <details>
  <summary><h3>A. Biaya Eksponensial Lemma Gauss</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya &Theta;(p)=&Theta;(2<sup>k</sup>) dalam panjang bit k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa Lemma Gauss mustahil dipakai untuk prima besar.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jumlah suku (p&minus;1)/2 tumbuh eksponensial terhadap digit biner k (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k = log<sub>2</sub> p; biaya = &Theta;(2<sup>k</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai (p&minus;1)/2 untuk p=1009 vs p&approx;10<sup>100</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=1009, Lemma Gauss memeriksa 504 suku; resiprokusi hanya ~4 reduksi. Latihan: taksir langkah untuk prima 15 digit.</p>
  <h4>Batas Cakupan</h4><p>Analisis diskret pengantar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan motivasi historis pencarian algoritma cepat.</p>
  <h4>Kesalahan umum</h4><p>Mengira biaya Lemma Gauss linear terhadap jumlah digit.</p>
  </details>

  <details>
  <summary><h3>B. Batas O(log n) Pertukaran Euclid-Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tiap dua langkah memangkas argumen minimal setengahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan batas bit O((log n)&sup2;) untuk algoritma resiprokusi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Invarian penyusutan n<sub>i+2</sub> &lt; n<sub>i</sub>/2 (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas pertukaran O(k); bit O(k&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan log<sub>2</sub> n dengan 2 sebagai batas atas kasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Prima 300 digit selesai dalam ratusan reduksi saja. Latihan: catat jumlah pertukaran pada (89, 144) setelah mengeluarkan faktor 2.</p>
  <h4>Batas Cakupan</h4><p>Algoritma sub-kuadratik di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Dasar kuantitatif kecepatan Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pergeseran bit 2<sup>e</sup> sebagai pertukaran baru.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan Resiprokusi vs Eksponensiasi Modular Euler</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan O(k&sup2;) algoritma resiprokusi melawan O(k&sup3;) pangkat modular naif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan resiprokusi lebih hemat dibanding kriteria Euler.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Eksponensiasi biner perlu ~1,5 k perkalian penuh k-bit (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Euler: O(k&sup3;); Resiprokusi: O(k&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah perkalian besar pada (37/101).</p>
  <h4>Contoh &amp; latihan</h4><p>Manual: 37<sup>50</sup> mod 101 butuh ~7 kuadratisasi, resiprokusi hanya 4 reduksi. Latihan: bandingkan pada (11/107).</p>
  <h4>Batas Cakupan</h4><p>Untuk angka sangat kecil keduanya instan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan tiga metode utama.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus satu baris berarti lebih cepat dihitung.</p>
  </details>

  <details>
  <summary><h3>D. Heuristik Manual Tercepat: Wakil Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan (p&minus;k/p)=(&minus;k/p) ketika pembilang dekat dengan penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memangkas panjang rantai evaluasi manual.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Buang kuadrat kecil dan ganti angka dekat p dengan &minus;k (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>(p&minus;k/p) = (&minus;1/p)(k/p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bila k &le; 5 agar selesai dalam satu langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (98/101): lihat 98&equiv;&minus;3 (mod 101), jadi (&minus;3/101)=(101/3)=(2/3)=&minus;1. Latihan: hitung (124/127) dan (208/211).</p>
  <h4>Batas Cakupan</h4><p>Optimasi khusus kerja manual.</p>
  <h4>Keterkaitan</h4><p>Membantu kecepatan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memfaktorkan bilangan 4 digit sebelum menukar.</p>
  </details>

  <details>
  <summary><h3>E. Taksiran Peluang Salah Tanda pada Rantai Panjang</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan penurunan keandalan (1&minus;r)<sup>L</sup> dan manfaat cek silang dua jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memitigasi risiko salah tanda tunggal lewat verifikasi independen.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Dua jalur independen menurunkan peluang salah dari r menjadi ~r&sup2; (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>P(benar tanpa cek) = (1 &minus; r)<sup>L</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan jalur utama Jacobi lalu cek memakai jalur faktorisasi/wakil negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila r=0,05 dan L=8, peluang benar turun ke 0,663. Latihan: verifikasi (1001/9907) lewat dua jalur.</p>
  <h4>Batas Cakupan</h4><p>Model probabilistik ilustratif.</p>
  <h4>Keterkaitan</h4><p>Disiplin mutu menuju Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua salah tanda selalu saling menghapus secara kebetulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Penentuan Sisa Kuadratik Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan tiga kajian kasus utuh dengan verifikasi silang dua jalur dan audit checklist 5 butir.</p>

  <details>
  <summary><h3>A. Kajian Kasus 1: Evaluasi (1001/9907) Dua Jalur</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi simbol empat digit melalui jalur Jacobi dan jalur faktorisasi 7&middot;11&middot;13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil evaluasi empat digit tanpa celah.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Jalur 1: reduksi-tukar langsung; Jalur 2: (7/9907)(11/9907)(13/9907) (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>1001=7&middot;11&middot;13; 9907&equiv;3 (mod 4) &amp; (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tanda akhir kedua jalur.</p>
  <h4>Contoh &amp; latihan</h4><p>tukar (1001/9907)=+(9907/1001) (s=1); reduksi (9907/1001)=(898/1001); faktor 2<sup>1</sup> mod 1001 (s=1)&rarr;(449/1001); tukar (449/1001)=+(1001/449) (s=1); reduksi (1001/449)=(103/449); tukar (103/449)=+(449/103) (s=1); reduksi (449/103)=(37/103); tukar (37/103)=+(103/37) (s=1); reduksi (103/37)=(29/37); tukar (29/37)=+(37/29) (s=1); reduksi (37/29)=(8/29); faktor 2<sup>3</sup> mod 29 (n&equiv;5 mod 8, s=-1)&rarr;(1/29); hasil (1001/9907)=-1. Jalur 2: (&minus;1)(+1)(+1)=&minus;1. Latihan: ganti 9907 dengan 9901.</p>
  <h4>Batas Cakupan</h4><p>Keprimaan 9907 tidak memengaruhi nilai Jacobi.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 6, 7, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Salah hitung 9907 mod 13 (benar: 1).</p>
  </details>

  <details>
  <summary><h3>B. Kajian Kasus 2: Pseudoresidu x&sup2;&equiv;29 (mod 1463)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah solusi eksak pada modulus komposit 1463=7&middot;11&middot;19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan kasus (29/1463)=+1 namun memiliki 0 solusi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Uji (29/7)=+1, (29/11)=&minus;1, (29/19)=&minus;1 (Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N = &Pi;(1+(29/p<sub>i</sub>)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan berhenti pada nilai Jacobi +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk Jacobi = (+1)(&minus;1)(&minus;1)=+1, tetapi <strong>jumlah solusi = 0</strong>. Latihan: ganti 29 menjadi 43.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eksistensi dan pencacahan.</p>
  <h4>Keterkaitan</h4><p>Ilustrasi paling jelas dari Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ada 8 solusi karena (29/1463)=+1.</p>
  </details>

  <details>
  <summary><h3>C. Kajian Kasus 3: Kelas Prima untuk 5x&sup2;+4x+2&equiv;0 (mod p)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan diskriminan &Delta;=&minus;24 dan CRT mod 24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari seluruh kelas prima p mod 24 yang memberi dua solusi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>&Delta;=16&minus;40=&minus;24=&minus;4&middot;6 &rArr; syarat (&minus;6/p)=1 (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pengecualian prima p | 2a&Delta; (yaitu 2, 3, 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tanda mod 24 pada {1,5,7,11,13,17,19,23}.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: p&equiv;1,5,7,11 (mod 24); cek p=11: &minus;6&equiv;5&equiv;4&sup2; (mod 11). Latihan: uji 2x&sup2;+6x+7&equiv;0 (mod p).</p>
  <h4>Batas Cakupan</h4><p>Periksa p=5 secara terpisah (linear).</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecualikan p pembagi koefisien utama.</p>
  </details>

  <details>
  <summary><h3>D. Audit Mandiri Studi Kasus dengan Checklist 5 Butir</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa ketiga kajian kasus memakai daftar periksa Bab 11E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat catatan audit ringkas atas setiap kasus.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Format: Kasus | Nilai Akhir | Jalur Verifikasi | Status Cek (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lima cek: penyebut, FPB, faktor 2, tanda s, batas Jacobi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai lulus hanya bila kelima cek terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 2 LULUS karena nilai Jacobi (+1) dipisahkan dari jumlah solusi (0). Latihan: audit x&sup2;&equiv;13 (mod 357).</p>
  <h4>Batas Cakupan</h4><p>Kendali mutu prosedural.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek kasus batas p | a.</p>
  </details>

  <details>
  <summary><h3>E. Soal Evaluasi Mandiri Skala Penuh</h3></summary>
  <p><strong>Catatan:</strong> Tiga soal setara kajian kasus sebagai ujian penguasaan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kesiapan menyeluruhnya atas seluruh metode buku.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Soal A: (1234/9973) dua jalur; Soal B: jumlah solusi x&sup2;&equiv;37 (mod 1155); Soal C: buktikan tak ada p&equiv;5,7 (mod 12) membagi n&sup2;&minus;3 (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Standar lulus: tiga soal benar beserta cek silang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai tabel 5 kolom untuk Soal A dan faktorkan 1155=3&middot;5&middot;7&middot;11 untuk Soal B.</p>
  <h4>Contoh &amp; latihan</h4><p>Petunjuk Soal C: gunakan karakter (3/p) dari Bab 8. Latihan: selesaikan ketiganya tanpa kalkulator.</p>
  <h4>Batas Cakupan</h4><p>Tanpa kunci penuh agar berfungsi sebagai ujian mandiri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menuju sintesis Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 3 saat memfaktorkan 1155.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Teoretis dan Persiapan ke Materi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merajut rantai bukti utuh serta menghubungkan Buku 19 ke rumpun dan buku lanjutan.</p>

  <details>
  <summary><h3>A. Rantai Bukti Penuh (DAG Teorema)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau ketergantungan searah dari kriteria Euler hingga simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan alur bukti utuh tanpa siklus logika.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kriteria Euler &rarr; Lemma Gauss &rarr; Hukum Tambahan &rarr; Eisenstein &rarr; Resiprokusi &rarr; Jacobi (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Graf berarah asiklik (DAG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebutkan satu alasan formal pada tiap panah ketergantungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Panah Gauss&rarr;Eisenstein memakai pengurangan jumlah untuk a ganjil. Latihan: gambar ulang tanpa catatan.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual tanpa ulang bukti penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis internal Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan Jacobi sebelum bukti prima.</p>
  </details>

  <details>
  <summary><h3>B. Keterkaitan dengan Persamaan Diophantine (Rumpun 05)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemakaian resiprokusi untuk menyaring kontradiksi modular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan simbol Legendre dalam analisis awal persamaan Mordell.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Contoh klasik: y&sup2;=x&sup3;&minus;5 disaring lewat kelas mod 4 dan (&minus;4/p) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat perlu solusi bulat: bersolusi di setiap mod m &ge; 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi ke modulus tepat lalu evaluasi simbol Legendre.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x&equiv;1 (mod 4), y&sup2;+4=(x&minus;1)(x&sup2;+x+1) memicu kontradiksi faktor prima 4k+3. Latihan: cari kontradiksi pada y&sup2;=x&sup3;+7.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh berada di Buku 20&ndash;23.</p>
  <h4>Keterkaitan</h4><p>Jembatan rumpun 04 ke rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa semua kelas paritas x.</p>
  </details>

  <details>
  <summary><h3>C. Keterkaitan dengan Jumlah Dua dan Empat Kuadrat (Buku 22)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana (&minus;1/p)=1 dan (&minus;3/p)=1 menjadi langkah awal teorema Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut prasyarat dari Buku 19 yang dipakai Buku 22.</p>
  <h4>Poin bahasan</h4><ul>
    <li>(&minus;1/p)=1 menjamin s dengan p|(s&sup2;+1) untuk p&equiv;1 (mod 4) (Hardy &amp; Wright, 2008, Bab 20).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Langkah awal eksistensi sebelum descent/Minkowski.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan s&sup2;&equiv;&minus;1 (mod p) lalu teruskan ke metode Buku 22.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=29: s=12 memberi 145=5&middot;29 &rarr; 29=5&sup2;+2&sup2;. Latihan: cari s terkecil untuk p=37.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap jumlah dua dan empat kuadrat milik Buku 22.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung ke Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mengira s&sup2;&equiv;&minus;1 (mod p) sudah membuktikan p=x&sup2;+y&sup2;.</p>
  </details>

  <details>
  <summary><h3>D. Keterkaitan dengan Teknik Olimpiade (Buku 36&ndash;37)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fondasi sistematis Buku 19 dari strategi kompetisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gabungan resiprokusi dengan orden dan LTE pada soal kompetisi.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aplikasi khas pada pembagi prima bilangan Fermat F<sub>n</sub> dan Mersenne M<sub>p</sub> (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>F<sub>n</sub>=2<sup>2<sup>n</sup></sup>+1; M<sub>p</sub>=2<sup>p</sup>&minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat orden untuk membatasi q mod 8 sehingga (2/q)=1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n&ge;2, pembagi prima q | F<sub>n</sub> memenuhi q&equiv;1 (mod 8) &rArr; (2/q)=1. Latihan: cek calon faktor prima F<sub>5</sub>.</p>
  <h4>Batas Cakupan</h4><p>Trik ekstrem dan soal IMO milik Buku 36&ndash;37.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas rumpun 04.</p>
  <h4>Kesalahan umum</h4><p>Memakai trik kompetisi tanpa bukti dasar.</p>
  </details>

  <details>
  <summary><h3>E. Rute Bacaan Primer Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca memilih bab lanjutan dari lima rujukan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jalur bacaan sesuai minat (aljabar, sejarah, klasik).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Aljabar: Ireland &amp; Rosen (1990, Bab 8&ndash;9); Sejarah: Lemmermeyer (2000, Bab 1&ndash;4); Klasik: Hardy &amp; Wright (2008, Bab 12&ndash;15).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lima rujukan primer terverifikasi ISBN/DOI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu jalur dan kerjakan latihan akhir bab sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi peminat komputasi, pelajari Niven dkk. (1991, Bab 2&ndash;3). Latihan: rangkum satu bukti alternatif dari Lemmermeyer.</p>
  <h4>Batas Cakupan</h4><p>Tanpa sumber sekunder tak terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis menuju Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke teori medan kelas sebelum menguasai Bab 6&ndash;9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Refleksi, Ringkasan Rumus Inti, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menghimpun rumus inti, alur keputusan, ujian komprehensif, glosarium, dan bibliografi terverifikasi.</p>

  <details>
  <summary><h3>A. Lembar Referensi Cepat Teorema dan Hukum Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh persamaan formal Buku 19 tanpa duplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengakses rumus utama dari satu lembar referensi padat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Kriteria Euler, Lemma Gauss, Lemma Eisenstein, Hukum Tambahan 1&ndash;2, dan Resiprokusi Utama (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p, q prima ganjil berbeda; m, n ganjil positif koprima untuk Jacobi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan untuk pengecekan cepat setelah penurunan formal.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek cepat: (3/p)=1 &hArr; p&equiv;&plusmn;1 (mod 12); (5/p)=1 &hArr; p&equiv;&plusmn;1 (mod 5). Latihan: verifikasi untuk p=47.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1&ndash;12.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa memeriksa syarat keberlakuan.</p>
  </details>

  <details>
  <summary><h3>B. Alur Keputusan Kongruensi Kuadratik Umum</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur end-to-end penyelesaian ax&sup2;+bx+c&equiv;0 (mod n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi langkah dari faktorisasi hingga CRT.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Faktorkan n &rarr; selesaikan tiap pangkat prima (2<sup>e</sup> atau Hensel) &rarr; kalikan N<sub>i</sub> (Niven dkk., 1991, Bab 2&ndash;3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Alur deterministik bebas tebakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan segera dengan 0 solusi jika satu faktor prima memberi N<sub>i</sub>=0.</p>
  <h4>Contoh &amp; latihan</h4><p>x&sup2;&equiv;1 (mod 24) &rarr; mod 8 (4 solusi) &times; mod 3 (2 solusi) = 8 solusi. Latihan: jalankan pada 2x&sup2;+3x+1&equiv;0 (mod 35).</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat kode program.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 6, 7, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa kasus p = 2 atau p | a.</p>
  </details>

  <details>
  <summary><h3>C. Ujian Komprehensif Akhir (5 Butir)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi sumatif berimbang teori, bukti, hitung, klasifikasi, dan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur penguasaan utuh atas seluruh bab.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Bukti Gauss, bukti Eisenstein, evaluasi (239/571), kelas (7/p)=1 mod 28, analisis x&sup2;&equiv;17 (mod 105) (Burton, 2011, Bab 9; Niven dkk., 1991, Bab 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lima butir berimbang dalam 60 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa hasil akhir memakai checklist Bab 11E.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek cepat butir 5: 105=3&middot;5&middot;7; (17/3)=(2/3)=&minus;1 &rArr; 0 solusi. Latihan: kerjakan butir 1&ndash;4.</p>
  <h4>Batas Cakupan</h4><p>Tanpa kunci lengkap untuk evaluasi mandiri.</p>
  <h4>Keterkaitan</h4><p>Menguji integrasi Bab 1&ndash;19.</p>
  <h4>Kesalahan umum</h4><p>Lupa justifikasi gcd(m!, p)=1 pada butir 1.</p>
  </details>

  <details>
  <summary><h3>D. Glosarium Ringkas Istilah dan Notasi Baku</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi terminologi Bahasa Indonesia baku di seluruh naskah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai istilah dan notasi baku secara seragam.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Residu kuadratik, simbol Legendre/Jacobi, Lemma Gauss, jumlah Eisenstein, pseudoresidu, jumlah Gauss (Ireland &amp; Rosen, 1990, Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi baku: (a/p), (a/n), &mu;, S(a,p), p*, &zeta;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan padanan Inggris dalam kurung pada kemunculan pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan &lsquo;teorema resiprokusi kuadratik&rsquo; selaras nama folder rumpun. Latihan: audit tiga bukti sendiri untuk definisi simbol.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada istilah inti Buku 19.</p>
  <h4>Keterkaitan</h4><p>Kerapian editorial akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan &lsquo;sisa kuadratik&rsquo; dengan &lsquo;akar kuadrat mod p&rsquo;.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Pustaka dan Panduan Sitasi Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keterlacakan bibliografis seluruh klaim ke lima sumber primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri tiap teorema dengan ISBN/DOI akurat.</p>
  <h4>Poin bahasan</h4><ul>
    <li>Burton (2011), Hardy &amp; Wright (2008), Ireland &amp; Rosen (1990), Lemmermeyer (2000), Niven dkk. (1991).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Format sitasi dalam teks: (Penulis, Tahun, Bab/Bagian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan setiap sitasi Brief dengan entri Daftar Pustaka Utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (Ireland &amp; Rosen, 1990, Bab 5, &sect;2) merujuk bukti utama GTM 84. Latihan: telusuri satu teorema Bab 5 ke sumber aslinya.</p>
  <h4>Batas Cakupan</h4><p>Tanpa sumber daring tak terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup berkas Blueprint Buku 19 siap produksi.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan edisi atau ISBN keliru.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). New York: McGraw-Hill. ISBN 978-0-07-338314-9. Khususnya Bab 9 (<em>The Quadratic Reciprocity Law</em>, &sect;9.1&ndash;&sect;9.4).</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed., disunting oleh D. R. Heath-Brown, J. H. Silverman, dan A. Wiles). Oxford: Oxford University Press. ISBN 978-0-19-921986-5. Khususnya Bab 6, Bab 14, dan Bab 20.</li>
  <li>Ireland, K., &amp; Rosen, M. (1990). <em>A Classical Introduction to Modern Number Theory</em> (2nd ed., Graduate Texts in Mathematics 84). New York: Springer-Verlag. ISBN 978-1-4419-3094-1 (eBook ISBN 978-1-4757-2103-4; DOI: https://doi.org/10.1007/978-1-4757-2103-4). Khususnya Bab 5 dan Bab 6.</li>
  <li>Lemmermeyer, F. (2000). <em>Reciprocity Laws: From Euler to Eisenstein</em>. Springer Monographs in Mathematics. Berlin: Springer-Verlag. ISBN 3-540-66957-4 (ISBN-13: 978-3-540-66957-9). Khususnya Bab 1 serta pengantar resiprokusi lanjut.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). New York: John Wiley &amp; Sons. ISBN 0-471-62546-9. Khususnya &sect;2.3, &sect;2.6 (Hensel), dan Bab 3 (&sect;3.1&ndash;&sect;3.3).</li>
</ol>
