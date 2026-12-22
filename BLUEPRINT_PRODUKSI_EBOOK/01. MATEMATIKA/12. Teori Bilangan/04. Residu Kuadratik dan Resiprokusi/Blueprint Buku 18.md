<h1>Simbol Jacobi dan Karakter Kuadratik Komposit</h1>
<p>Cetak biru ini merancang buku <strong>Simbol Jacobi dan Karakter Kuadratik Komposit</strong> (Buku 18, Bidang 01. Matematika, Cabang 12. Teori Bilangan, Rumpun 04. Residu Kuadratik dan Resiprokusi). Fokus buku ini adalah perluasan simbol Legendre ke modulus bilangan bulat ganjil komposit: definisi formal melalui faktorisasi prima modulus, sifat multiplikatif ganda, hubungan satu arah dengan residu kuadratik beserta pseudoresidu, algoritma evaluasi cepat Euclid-Jacobi dengan hukum tambahan dan resiprokusi kuadratik Jacobi, modulus pangkat prima dan komposit, struktur karakter Dirichlet real beserta kernelnya, kriteria Euler-Jacobi (pengantar matematis menuju uji Solovay-Strassen), pembacaan tabel dan pola periodik, katalog kesalahan umum, serta latihan penyaringan bilangan dan kajian kasus terpadu.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Residu kuadratik dasar dan kriteria Euler modulo prima menjadi milik Buku 15. Simbol Legendre untuk modulus prima ganjil dan hukum kuadrat tambahan menjadi milik Buku 17. Bukti lengkap Lemma Gauss, rantai bukti teorema resiprokusi kuadratik, dan penerapannya pada kongruensi bersyarat menjadi milik Buku 19. Rekayasa perangkat lunak uji primasitas, optimasi aritmetika bit besar, dan protokol kriptografi produksi menjadi milik cabang Ilmu Komputer. Buku 18 menjaga batas ketat pada simbol Jacobi klasik (<em>n</em> ganjil positif), sifat komposisinya, serta kriteria kuadratik berbasis Jacobi.</p>
<h2>Daftar Bab Buku 18</h2>
<ol>
<li>Bab 1: Motivasi dan Ruang Lingkup Simbol Jacobi (5 subbab)</li>
<li>Bab 2: Definisi Formal melalui Faktorisasi Prima Modulus (6 subbab)</li>
<li>Bab 3: Sifat Multiplikatif Ganda Simbol Jacobi (5 subbab)</li>
<li>Bab 4: Simbol Jacobi dan Sisa Kuadratik Modulo Komposit (6 subbab)</li>
<li>Bab 5: Algoritma Evaluasi Simbol Jacobi dengan Aturan Kesebandingan (5 subbab)</li>
<li>Bab 6: Simbol Jacobi untuk Modulus Pangkat Prima dan Pangkat Komposit (6 subbab)</li>
<li>Bab 7: Karakter Kuadratik Komposit dan Struktur Kernel (5 subbab)</li>
<li>Bab 8: Pemakaian Simbol Jacobi untuk Menyaring Calon Prima (5 subbab)</li>
<li>Bab 9: Membandingkan Simbol Legendre dan Simbol Jacobi Secara Sistematis (5 subbab)</li>
<li>Bab 10: Tafsiran Hasil Simbol Jacobi Secara Hati-Hati (5 subbab)</li>
<li>Bab 11: Tabel Simbol Jacobi dan Pembacaan Polanya (6 subbab)</li>
<li>Bab 12: Katalog Kesalahan Umum dalam Simbol Jacobi (5 subbab)</li>
<li>Bab 13: Latihan Terstruktur Menghitung Simbol Jacobi (6 subbab)</li>
<li>Bab 14: Latihan Penyaringan Bilangan dan Kongruensi Kuadratik (5 subbab)</li>
<li>Bab 15: Soal Cerita Penyaringan Bilangan Besar Secara Manual (5 subbab)</li>
<li>Bab 16: Menaksir Efektivitas Penyaringan Secara Kuantitatif (5 subbab)</li>
<li>Bab 17: Simbol Jacobi dan Posisinya dalam Uji Prima Modern (5 subbab)</li>
<li>Bab 18: Kajian Kasus Integratif: Penyaringan Daftar Calon Prima (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Motivasi dan Ruang Lingkup Simbol Jacobi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan alasan matematis di balik perluasan simbol Legendre ke modulus ganjil komposit, syarat keabsahan domain, dan batasan ketat terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Dari modulus prima ke modulus ganjil komposit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan simbol Legendre ketika modulus tidak lagi diketahui prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan kebutuhan definisi simbol Jacobi pada bilangan bulat ganjil positif komposit.</p>
  <h4>Poin bahasan</h4><ul><li>Simbol Legendre (<em>a</em>/<em>p</em>) hanya terdefinisi jika <em>p</em> prima ganjil.</li><li>Perluasan ke <em>n</em> = <em>p</em><sub>1</sub><sup><em>e</em><sub>1</sub></sup> &middot; &hellip; &middot; <em>p<sub>k</sub></em><sup><em>e<sub>k</sub></em></sup> mempertahankan sifat aljabar karakter kuadratik.</li><li>Motivasi komputasional: menghindari faktorisasi prima <em>n</em> saat menghitung nilai karakter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Simbol Jacobi</strong> (<em>a</em>/<em>n</em>) didefinisikan untuk <em>a</em> &isin; &#8484; dan <em>n</em> &gt; 0 ganjil melalui hasil kali simbol Legendre terhadap faktor prima <em>n</em> beserta multiplisitasnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <em>n</em> = 1, ditetapkan konvensi (<em>a</em>/1) = 1 untuk semua <em>a</em> &isin; &#8484;. Jika <em>n</em> &gt; 1 ganjil dengan faktorisasi prima unik, (<em>a</em>/<em>n</em>) = &prod;<sub><em>i</em>=1</sub><sup><em>k</em></sup> (<em>a</em>/<em>p<sub>i</sub></em>)<sup><em>e<sub>i</sub></em></sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15 = 3 &middot; 5 dan <em>a</em> = 2: (2/3) = &minus;1 dan (2/5) = &minus;1, sehingga (2/15) = (&minus;1)(&minus;1) = 1 meskipun 2 bukan residu kuadratik mod 15. Latihan: tentukan (2/21) dan periksa apakah kongruensi <em>x</em><sup>2</sup> &equiv; 2 (mod 21) punya solusi.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas motivasi perluasan dan syarat domain; sifat multiplikatif lengkap dikaji di Bab 3 dan tafsiran pseudoresidu di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Bertumpu pada simbol Legendre dari Buku 17 serta Teorema Dasar Aritmetika; mengarah ke definisi formal di Bab 2. Sumber: Rosen (2011) §9.3; Burton (2011) §9.2 &amp; §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (<em>a</em>/<em>n</em>) = 1 otomatis menjamin <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>) terpecahkan untuk <em>n</em> komposit.</p>
  </details>
  <details>
  <summary><h3>B. Syarat keabsahan domain bilangan bulat ganjil positif</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan mengapa penyebut genap, nol, dan negatif tidak termasuk definisi klasik simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah pasangan (<em>a</em>, <em>n</em>) valid untuk simbol Jacobi klasik.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat mutlak penyebut <em>n</em>: bilangan bulat positif dan ganjil (<em>n</em> &equiv; 1 mod 2, <em>n</em> &ge; 1).</li><li>Pembilang <em>a</em> boleh sembarang bilangan bulat (positif, nol, maupun negatif).</li><li>Peran kasus FPB(<em>a</em>, <em>n</em>) &gt; 1 yang menghasilkan nilai 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain klasik simbol Jacobi adalah &#8484; &times; {2<em>m</em> + 1 : <em>m</em> &isin; &#8484;<sub>&ge;0</sub>} dengan kodomain {&minus;1, 0, 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji validitas pasangan (<em>a</em>, <em>n</em>): (1) pastikan <em>a</em> &isin; &#8484;; (2) pastikan <em>n</em> &ge; 1; (3) pastikan <em>n</em> mod 2 = 1; (4) jika FPB(<em>a</em>, <em>n</em>) &gt; 1 maka (<em>a</em>/<em>n</em>) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan (&minus;7, 15) valid dan bernilai 1 karena FPB(&minus;7, 15) = 1, sedangkan (5, 14) dan (3, &minus;9) berada di luar domain klasik Jacobi. Latihan: klasifikasikan (0/9), (12/18), (6/15), dan (&minus;1/1) ke dalam valid atau tidak valid beserta nilainya.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke simbol Kronecker untuk penyebut genap atau negatif; hanya domain klasik Jacobi ganjil positif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk semua rumus evaluasi di Bab 2 sampai Bab 18. Sumber: Rosen (2011) §9.3; Burton (2011) §9.2 &amp; §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Memakai definisi Jacobi langsung pada modulus genap seperti (3/8) atau (5/12) tanpa beralih ke simbol Kronecker.</p>
  </details>
  <details>
  <summary><h3>C. Posisi simbol Jacobi terhadap simbol Legendre dan teorema resiprokusi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pembagian wilayah konsep di rumpun 04 agar tidak terjadi tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara tepat peran Buku 17, Buku 18, dan Buku 19.</p>
  <h4>Poin bahasan</h4><ul><li>Buku 17: simbol Legendre (<em>a</em>/<em>p</em>) dengan <em>p</em> prima ganjil dan hukum tambahan.</li><li>Buku 18: simbol Jacobi (<em>a</em>/<em>n</em>) dengan <em>n</em> ganjil komposit, sifat komposisi, serta kriteria kuadratik berbasis Jacobi.</li><li>Buku 19: bukti penuh Lemma Gauss dan teorema resiprokusi kuadratik beserta rantai pembuktiannya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Kesesuaian reduksi</strong>: apabila <em>n</em> = <em>p</em> prima ganjil, nilai simbol Jacobi berimpit identik dengan simbol Legendre.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagram alur: Residu kuadratik dasar (Buku 15) &rarr; Simbol Legendre &amp; hukum tambahan (Buku 17) &rarr; Simbol Jacobi &amp; modul komposit (Buku 18) &rarr; Bukti Lemma Gauss &amp; resiprokusi (Buku 19).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengevaluasi (19/45), 45 = 3<sup>2</sup> &middot; 5 adalah komposit sehingga ini ranah Buku 18; komponen (19/3) dan (19/5) adalah simbol Legendre dari Buku 17. Latihan: pilah lima pernyataan tentang residu kuadratik mod 11, 27, 35, dan bukti Lemma Gauss ke buku pemiliknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti Lemma Gauss atau rincian kriteria Euler modulo prima yang menjadi cakupan buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menjadi kompas ruang lingkup bagi seluruh bab berikutnya di Buku 18. Sumber: Rosen (2011) §9.3; Burton (2011) §9.2 &amp; §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simbol Jacobi selalu membutuhkan pengetahuan tentang bukti lengkap resiprokusi kuadratik untuk dipakai secara operasional.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi (a/1) = 1 sebagai elemen identitas perkalian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa nilai 1 untuk modulus <em>n</em> = 1 mutlak diperlukan demi konsistensi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar keharusan konvensi (<em>a</em>/1) = 1.</p>
  <h4>Poin bahasan</h4><ul><li>Perkalian kosong pada faktorisasi prima <em>n</em> = 1 bernilai 1.</li><li>Konsistensi sifat multiplikatif (<em>a</em>/<em>n</em>) = (<em>a</em>/<em>n</em>)(<em>a</em>/1).</li><li>Peran (<em>a</em>/1) = 1 sebagai kondisi berhenti (basis rekursi) pada algoritma evaluasi Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Produk kosong</strong> (&prod;<sub><em>i</em>=1</sub><sup>0</sup>) dalam ring &#8484; ditetapkan bernilai 1, sehingga (<em>a</em>/1) = 1 bahkan untuk <em>a</em> = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari (<em>a</em>/<em>mn</em>) = (<em>a</em>/<em>m</em>)(<em>a</em>/<em>n</em>), substitusi <em>m</em> = 1 menghasilkan (<em>a</em>/<em>n</em>) = (<em>a</em>/1)(<em>a</em>/<em>n</em>). Memilih <em>a</em> = 1 dan <em>n</em> = 3 memberi 1 = (1/1) &middot; 1, sehingga (1/1) = 1; konvensi produk kosong menetapkannya untuk semua <em>a</em> &isin; &#8484;.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>a</em> = 0: FPB(0, 1) = 1 sehingga (0/1) = 1, berbeda dengan (0/<em>n</em>) = 0 untuk <em>n</em> &gt; 1 ganjil. Latihan: periksa langkah akhir reduksi Jacobi untuk (111/203) ketika penyebut akhirnya mencapai 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori kategori atau monoid abstrak; cukup konsistensi aritmetika produk kosong.</p>
  <h4>Keterkaitan</h4><p>Terpakai langsung pada kondisi henti algoritma Euclid-Jacobi di Bab 5. Sumber: Rosen (2011) §9.3; Burton (2011) §9.2 &amp; §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis (0/1) = 0 karena menyamakan kasus <em>n</em> = 1 dengan kasus <em>n</em> &gt; 1 yang memiliki pembagi prima.</p>
  </details>
  <details>
  <summary><h3>E. Nilai historis dan peran modern dalam aritmetika modular</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan simbol Jacobi yang diperkenalkan Carl Gustav Jacob Jacobi (1837) dalam perkembangan teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan teoretis dan praktis simbol Jacobi dalam perhitungan manual maupun pengantar uji primasitas.</p>
  <h4>Poin bahasan</h4><ul><li>Asal-usul gagasan Jacobi (1837) untuk menyederhanakan perhitungan hukum resiprokusi.</li><li>Penggunaan simbol Jacobi sebagai alat hitung cepat simbol Legendre tanpa memfaktorkan pembilang.</li><li>Peran konseptual pada kriteria Euler-Jacobi (pengantar matematis menuju uji Solovay-Strassen).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Kegunaan ganda</strong>: (1) sebagai perluasan formal karakter kuadratik ke modulus ganjil komposit; (2) sebagai mesin komputasi berkecepatan logaritmik bagi simbol Legendre.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam menghitung (<em>a</em>/<em>p</em>) dengan <em>p</em> prima besar, kita dapat membalik langsung (<em>a</em>/<em>p</em>) meskipun <em>a</em> komposit ganjil karena aturan resiprokusi Jacobi bekerja identik pada keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (219/383), nilai 219 = 3 &middot; 73 tidak perlu difaktorkan saat menggunakan resiprokusi Jacobi; hasilnya langsung diperoleh bernilai 1. Latihan: jelaskan secara singkat mengapa tanpa simbol Jacobi kita harus memfaktorkan 219 terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang implementasi kriptografi atau benchmark mesin yang menjadi wilayah cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks motivasi menuju Bab 5 (evaluasi cepat) dan Bab 17 (hubungannya dengan uji prima). Sumber: Rosen (2011) §9.3; Burton (2011) §9.2 &amp; §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan kontribusi historis Jacobi sebagai penemu uji primasitas probabilistik modern.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Definisi Formal melalui Faktorisasi Prima Modulus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan definisi resmi simbol Jacobi sebagai hasil kali simbol Legendre atas faktor prima modulus ganjil, sifat dasar FPB, serta konsekuensi langsung bagi eksponen genap.</p>
  <details>
  <summary><h3>A. Representasi kanonik modulus ganjil dan ekspansi hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan faktorisasi prima unik menjadi bentuk produk simbol Legendre yang terdefinisi baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi simbol Jacobi secara eksak untuk sembarang <em>n</em> ganjil &gt; 1.</p>
  <h4>Poin bahasan</h4><ul><li>Faktorisasi unik <em>n</em> = <em>p</em><sub>1</sub><sup><em>e</em><sub>1</sub></sup> <em>p</em><sub>2</sub><sup><em>e</em><sub>2</sub></sup> &hellip; <em>p<sub>k</sub></em><sup><em>e<sub>k</sub></em></sup> dengan semua <em>p<sub>i</sub></em> prima ganjil berbeda dan <em>e<sub>i</sub></em> &ge; 1.</li><li>Setiap faktor (<em>a</em>/<em>p<sub>i</sub></em>) adalah simbol Legendre baku yang bernilai &minus;1, 0, atau 1.</li><li>Sifat terdefinisi baik (<em>well-defined</em>) dijamin oleh ketunggalan faktorisasi prima.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi (<em>a</em>/<em>n</em>) menggunakan garis pecahan dalam tanda kurung; secara tipografi sering ditulis sebagai pecahan bertingkat tanpa garis miring agar tidak tertukar dengan pembagian rasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung melalui definisi: (1) faktorkan <em>n</em> menjadi prima ganjil; (2) hitung simbol Legendre (<em>a</em>/<em>p<sub>i</sub></em>) untuk tiap <em>i</em>; (3) pangkatkan dengan <em>e<sub>i</sub></em> dan kalikan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 45 = 3<sup>2</sup> &middot; 5 dan <em>a</em> = 19: (19/45) = (19/3)<sup>2</sup>(19/5) = (1)<sup>2</sup>(4/5) = 1 &middot; 1 = 1 (karena 19 &equiv; 1 mod 3 dan 19 &equiv; 4 mod 5). Latihan: hitung (29/45) melalui definisi faktorisasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik faktorisasi bilangan besar; diasumsikan faktorisasi tersedia atau kecil untuk keperluan definisi.</p>
  <h4>Keterkaitan</h4><p>Mengandalkan Teorema Dasar Aritmetika dan simbol Legendre dari Buku 17; menjadi landasan bukti sifat multiplikatif di Bab 3. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pangkat <em>e<sub>i</sub></em> saat menuliskan hasil kali, sehingga untuk <em>n</em> = 45 hanya menghitung (<em>a</em>/3)(<em>a</em>/5).</p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan nilai nol dengan faktor persekutuan terbesar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan antara (<em>a</em>/<em>n</em>) = 0 dan FPB(<em>a</em>, <em>n</em>) &gt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan kriteria (<em>a</em>/<em>n</em>) = 0 &hArr; FPB(<em>a</em>, <em>n</em>) &gt; 1.</p>
  <h4>Poin bahasan</h4><ul><li>Arah (&rArr;): jika produk nol, setidaknya satu (<em>a</em>/<em>p<sub>i</sub></em>) = 0, sehingga <em>p<sub>i</sub></em> | <em>a</em> dan <em>p<sub>i</sub></em> | <em>n</em>.</li><li>Arah (&lArr;): jika FPB(<em>a</em>, <em>n</em>) &gt; 1, ada prima ganjil <em>p</em> yang membagi <em>a</em> dan <em>n</em>, sehingga (<em>a</em>/<em>p</em>) = 0.</li><li>Konsekuensi: jika FPB(<em>a</em>, <em>n</em>) = 1 maka (<em>a</em>/<em>n</em>) &isin; {&minus;1, 1}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>FPB(<em>a</em>, <em>n</em>) menyatakan faktor persekutuan terbesar positif dari <em>a</em> dan <em>n</em>; untuk <em>a</em> = 0 dan <em>n</em> &gt; 1, FPB(0, <em>n</em>) = <em>n</em> &gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: hitung FPB(<em>a</em>, <em>n</em>) dengan algoritma Euclid sebelum manipulasi lanjut; jika hasilnya &gt; 1, segera kembalikan nilai 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (6/15): FPB(6, 15) = 3 &gt; 1, maka (6/15) = 0. Untuk (5/35): FPB(5, 35) = 5 &gt; 1, maka (5/35) = 0. Latihan: tentukan nilai (15/35), (77/105), dan (17/105) dengan memeriksa FPB terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma Euclid biner; cukup konsep FPB baku.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai pengaman pada seluruh contoh evaluasi di Bab 5 dan Bab 13. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembalikan resiprokusi pada (6/15) tanpa menyadari nilainya sudah 0 karena FPB(6, 15) = 3.</p>
  </details>
  <details>
  <summary><h3>C. Periodisitas dan invariansi terhadap kelas kongruensi pembilang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika <em>a</em> &equiv; <em>b</em> (mod <em>n</em>), maka (<em>a</em>/<em>n</em>) = (<em>b</em>/<em>n</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi pembilang besar atau negatif ke residu terkecil modulo <em>n</em> secara sah.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>a</em> &equiv; <em>b</em> (mod <em>n</em>) dan <em>p<sub>i</sub></em> | <em>n</em>, maka <em>a</em> &equiv; <em>b</em> (mod <em>p<sub>i</sub></em>).</li><li>Periodisitas Legendre (<em>a</em>/<em>p<sub>i</sub></em>) = (<em>b</em>/<em>p<sub>i</sub></em>) menurun ke hasil kali Jacobi.</li><li>Periodisitas berlaku pula pada sistem residu lengkap maupun tereduksi mod <em>n</em>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua bilangan bulat <em>a</em> dan <em>b</em> kongruen modulo <em>n</em> jika <em>n</em> membagi (<em>a</em> &minus; <em>b</em>), ditulis <em>a</em> &equiv; <em>b</em> (mod <em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembilang <em>a</em> sebarang, cari <em>r</em> = <em>a</em> mod <em>n</em> dengan 0 &le; <em>r</em> &lt; <em>n</em>; maka (<em>a</em>/<em>n</em>) = (<em>r</em>/<em>n</em>). Nilai negatif dapat digeser dengan menambahkan kelipatan <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (1001/9907), sudah tereduksi; untuk (88/135) dapat tetap 88 atau digeser ke (&minus;47/135). Pada (47/15), 47 &equiv; 2 (mod 15) sehingga (47/15) = (2/15) = 1. Latihan: reduksi (&minus;100/21) dan (256/45) lalu evaluasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya invariansi pembilang modulo <em>n</em>; penyebut <em>n</em> tidak boleh direduksi modulo pembilang sembarangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah awal wajib di setiap siklus algoritma evaluasi cepat di Bab 5. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (<em>a</em>/<em>n</em>) periodik terhadap penyebut <em>n</em> modulo <em>a</em> tanpa syarat paritas dan tanda resiprokusi.</p>
  </details>
  <details>
  <summary><h3>D. Efek kuadrat sempurna pada pembilang dan penyebut</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus khusus ketika pembilang atau penyebut berupa bilangan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai (<em>a</em><sup>2</sup>/<em>n</em>) dan (<em>a</em>/<em>n</em><sup>2</sup>) secara instan dengan memperhatikan syarat koprima.</p>
  <h4>Poin bahasan</h4><ul><li>Jika FPB(<em>a</em>, <em>n</em>) = 1, maka (<em>a</em><sup>2</sup>/<em>n</em>) = 1 dan (<em>a</em>/<em>n</em><sup>2</sup>) = 1.</li><li>Jika FPB(<em>a</em>, <em>n</em>) &gt; 1, kedua simbol bernilai 0, bukan 1.</li><li>Pemisahan faktor kuadrat <em>a</em> = <em>s</em><sup>2</sup><em>t</em> hanya valid jika FPB(<em>s</em>, <em>n</em>) = 1 sebelum dicoret.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah bilangan bulat positif <em>m</em> disebut kuadrat sempurna jika <em>m</em> = <em>r</em><sup>2</sup> untuk suatu <em>r</em> &isin; &#8484;.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <em>n</em> = <em>m</em><sup>2</sup> ganjil, maka setiap eksponen <em>e<sub>i</sub></em> genap, sehingga (&plusmn;1)<sup>2<em>f<sub>i</sub></em></sup> = 1 saat FPB(<em>a</em>, <em>m</em>) = 1, dan 0 saat FPB(<em>a</em>, <em>m</em>) &gt; 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (2/9): 9 = 3<sup>2</sup> dan FPB(2, 9) = 1, jadi (2/9) = (2/3)<sup>2</sup> = (&minus;1)<sup>2</sup> = 1. Sebaliknya, (9/15) = 0 meskipun 9 = 3<sup>2</sup>, sebab FPB(3, 15) = 3 &gt; 1. Latihan: evaluasi (2/25), (3/25), (28/75), dan (6/9).</p>
  <h4>Batas Cakupan</h4><p>Menjadi landasan untuk pembahasan modulus pangkat umum di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi penghindaran galat di Bab 12. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti (<em>a</em><sup>2</sup>/<em>n</em>) = 1 tanpa memeriksa syarat FPB(<em>a</em>, <em>n</em>) = 1.</p>
  </details>
  <details>
  <summary><h3>E. Kesesuaian dengan simbol Legendre pada modulus prima</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa perluasan Jacobi merupakan generalisasi konservatif dari simbol Legendre.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat kompatibilitas dan mengenali kapan kriteria residu kembali menjadi dua arah.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk <em>n</em> = <em>p</em> prima ganjil, faktorisasi hanya memuat satu suku <em>p</em><sup>1</sup>.</li><li>Oleh sebab itu (<em>a</em>/<em>p</em>)<sub>Jacobi</sub> = (<em>a</em>/<em>p</em>)<sub>Legendre</sub> untuk semua <em>a</em> &isin; &#8484;.</li><li>Implikasi bolak-balik (<em>a</em>/<em>p</em>) = 1 &hArr; <em>a</em> residu kuadratik mod <em>p</em> berlaku khusus saat FPB(<em>a</em>, <em>p</em>) = 1 dan <em>p</em> prima.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Generalisasi konservatif</strong> berarti definisi baru tidak mengubah nilai objek lama pada domain irisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan notasi tunggal (<em>a</em>/<em>n</em>) sambil selalu mencatat status prima/komposit dari <em>n</em> sebelum menarik kesimpulan eksistensi akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 997 (prima), (331/997) = 1 memang membuktikan 331 adalah residu kuadratik mod 997; namun pada <em>n</em> = 15 (komposit), (2/15) = 1 tidak membuktikan 2 residu kuadratik mod 15. Latihan: bandingkan makna (5/11) dan (5/21) yang keduanya bernilai 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian kriteria Euler untuk prima; cukup gunakan hasilnya dari Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi di Bab 2 ke perbandingan sistematis Legendre versus Jacobi di Bab 9. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa verifikasi prima pada modulus wajib dilakukan sebelum menafsirkan nilai +1.</p>
  </details>
  <details>
  <summary><h3>F. Struktur pohon faktorisasi versus karakterisasi langsung</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sudut pandang definisional (berbasis faktorisasi) dengan sudut pandang aljabar karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca simbol Jacobi baik sebagai produk Legendre maupun sebagai fungsi aritmetika pada dua argumen.</p>
  <h4>Poin bahasan</h4><ul><li>Pandangan lokal: perkalian kontribusi masing-masing faktor prima <em>p<sub>i</sub></em>.</li><li>Pandangan global: fungsi bilangan bulat bernilai {&minus;1, 0, 1} pada dua variabel.</li><li>Keduanya ekuivalen namun pandangan global jauh lebih efisien untuk perhitungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk <em>n</em> tetap, pemetaan &chi;<sub><em>n</em></sub>(<em>a</em>) = (<em>a</em>/<em>n</em>) membentuk homomorfisme grup dari (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> ke {&minus;1, 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa &chi;<sub><em>n</em></sub>(1) = 1 dan &chi;<sub><em>n</em></sub>(<em>ab</em>) = &chi;<sub><em>n</em></sub>(<em>a</em>)&chi;<sub><em>n</em></sub>(<em>b</em>); detail karakter kuadratik komposit dikupas tuntas di Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15, unitnya adalah {1, 2, 4, 7, 8, 11, 13, 14}; &chi;<sub>15</sub> memetakan {1, 2, 4, 8} ke 1 dan {7, 11, 13, 14} ke &minus;1. Latihan: susun tabel nilai &chi;<sub>9</sub> untuk seluruh unit mod 9.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar sudut pandang homomorfisme; struktur kernel dan subgrup dikaji penuh di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani definisi Bab 2 ke Bab 3 (sifat multiplikatif) dan Bab 7 (karakter kuadratik). Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan himpunan &chi;<sub><em>n</em></sub><sup>&minus;1</sup>(1) dengan himpunan residu kuadratik sejati mod <em>n</em>.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Sifat Multiplikatif Ganda Simbol Jacobi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dan menerapkan sifat multiplikatif lengkap pada argumen atas (pembilang) maupun argumen bawah (penyebut), termasuk konsekuensi untuk hasil kali dua bilangan komposit.</p>
  <details>
  <summary><h3>A. Multiplikativitas lengkap pada pembilang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan (<em>ab</em>/<em>n</em>) = (<em>a</em>/<em>n</em>)(<em>b</em>/<em>n</em>) untuk semua <em>a</em>, <em>b</em> &isin; &#8484; dan <em>n</em> ganjil positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai sifat multiplikatif pembilang termasuk ketika terdapat faktor persekutuan.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti melalui ekspansi produk simbol Legendre atas faktorisasi prima <em>n</em>.</li><li>Penggunaan multiplikativitas Legendre (<em>ab</em>/<em>p<sub>i</sub></em>) = (<em>a</em>/<em>p<sub>i</sub></em>)(<em>b</em>/<em>p<sub>i</sub></em>).</li><li>Keabsahan saat <em>a</em> atau <em>b</em> tidak koprima terhadap <em>n</em> (kedua ruas sama-sama 0).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi aritmetika <em>f</em> disebut <strong>multiplikatif lengkap</strong> (<em>completely multiplicative</em>) jika <em>f</em>(<em>ab</em>) = <em>f</em>(<em>a</em>)<em>f</em>(<em>b</em>) untuk semua bilangan bulat <em>a</em>, <em>b</em> tanpa syarat koprima.</p>
  <h4>Rumus &amp; prosedur</h4><p>(<em>ab</em>/<em>n</em>) = &prod;<sub><em>i</em></sub> (<em>ab</em>/<em>p<sub>i</sub></em>)<sup><em>e<sub>i</sub></em></sup> = &prod;<sub><em>i</em></sub> (<em>a</em>/<em>p<sub>i</sub></em>)<sup><em>e<sub>i</sub></em></sup> &prod;<sub><em>i</em></sub> (<em>b</em>/<em>p<sub>i</sub></em>)<sup><em>e<sub>i</sub></em></sup> = (<em>a</em>/<em>n</em>)(<em>b</em>/<em>n</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15: (2 &middot; 7 / 15) = (14/15) = &minus;1, cocok dengan (2/15)(7/15) = (1)(&minus;1) = &minus;1. Latihan: verifikasi (55/119) = (5/119)(11/119) dan periksa pula kasus (6/15) = (2/15)(3/15).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti multiplikativitas Legendre untuk prima; cukup merujuk Buku 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi pencabutan faktor 2 dan kuadrat pada pembilang di Bab 5. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat multiplikatif pembilang hanya berlaku apabila FPB(<em>a</em>, <em>b</em>) = 1.</p>
  </details>
  <details>
  <summary><h3>B. Multiplikativitas lengkap pada penyebut</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan (<em>a</em>/<em>mn</em>) = (<em>a</em>/<em>m</em>)(<em>a</em>/<em>n</em>) untuk semua <em>m</em>, <em>n</em> ganjil positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah modulus ganjil komposit menjadi perkalian modulus yang lebih kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti melalui penggabungan faktorisasi prima <em>m</em> dan <em>n</em>.</li><li>Penjumlahan eksponen pada faktor prima bersama tetap sah karena (<em>a</em>/<em>p</em>)<sup><em>u</em>+<em>v</em></sup> = (<em>a</em>/<em>p</em>)<sup><em>u</em></sup>(<em>a</em>/<em>p</em>)<sup><em>v</em></sup>.</li><li>Keabsahan bahkan ketika FPB(<em>m</em>, <em>n</em>) &gt; 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Multiplikativitas lengkap pada penyebut berlaku atas seluruh pasangan bilangan bulat ganjil positif (<em>m</em>, <em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis <em>m</em> = &prod; <em>p<sub>i</sub></em><sup><em>u<sub>i</sub></em></sup> dan <em>n</em> = &prod; <em>p<sub>i</sub></em><sup><em>v<sub>i</sub></em></sup> (eksponen boleh 0). Maka (<em>a</em>/<em>mn</em>) = &prod; (<em>a</em>/<em>p<sub>i</sub></em>)<sup><em>u<sub>i</sub></em>+<em>v<sub>i</sub></em></sup> = (<em>a</em>/<em>m</em>)(<em>a</em>/<em>n</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 45 = 9 &middot; 5 (atau 3 &middot; 15): (19/45) = (19/3)(19/15) = (1)(1) = 1. Latihan: tunjukkan bahwa (17/105) = (17/3)(17/5)(17/7) = &minus;1, serta uji (2/9) = (2/3)(2/3) = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk <em>m</em> dan <em>n</em> ganjil positif; tidak berlaku jika salah satunya genap.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan pemecahan modulus komposit besar bila sebagian faktornya diketahui. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (<em>a</em>/<em>mn</em>) = (<em>a</em>/<em>m</em>)(<em>a</em>/<em>n</em>) hanya sah jika FPB(<em>m</em>, <em>n</em>) = 1.</p>
  </details>
  <details>
  <summary><h3>C. Pemfaktoran faktor kuadrat dari pembilang dan penyebut</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan multiplikativitas ganda untuk mengeliminasi faktor kuadrat secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan simbol Jacobi dengan menghilangkan bagian kuadrat pembilang maupun penyebut.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk pembilang: (<em>as</em><sup>2</sup>/<em>n</em>) = (<em>a</em>/<em>n</em>) jika FPB(<em>s</em>, <em>n</em>) = 1, dan 0 jika FPB(<em>s</em>, <em>n</em>) &gt; 1.</li><li>Untuk penyebut: (<em>a</em>/<em>nt</em><sup>2</sup>) = (<em>a</em>/<em>n</em>) jika FPB(<em>a</em>, <em>t</em>) = 1, dan 0 jika FPB(<em>a</em>, <em>t</em>) &gt; 1.</li><li>Dampak terhadap struktur tabel nilai Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bagian bebas kuadrat (<em>square-free part</em>) dari bilangan positif adalah hasil kali faktor-faktor primanya yang bereksponen ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan <em>a</em> = <em>s</em><sup>2</sup><em>a</em><sub>0</sub> dan <em>n</em> = <em>t</em><sup>2</sup><em>n</em><sub>0</sub>. Periksa FPB(<em>s</em>, <em>n</em>) dan FPB(<em>a</em>, <em>t</em>); jika keduanya 1, maka (<em>a</em>/<em>n</em>) = (<em>a</em><sub>0</sub>/<em>n</em><sub>0</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (28/75): 28 = 2<sup>2</sup> &middot; 7 dan 75 = 5<sup>2</sup> &middot; 3. FPB(2, 75) = 1 dan FPB(7, 5) = 1, sehingga (28/75) = (7/3) = (1/3) = 1. Latihan: sederhanakan (36/49), (12/45), dan (50/63).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik algoritma cepat mencari bagian bebas kuadrat bilangan raksasa.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penyederhanaan efisien sebelum hukum tambahan di Bab 5. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoret faktor kuadrat <em>s</em><sup>2</sup> pada (<em>as</em><sup>2</sup>/<em>n</em>) padahal <em>s</em> dan <em>n</em> berbagi faktor prima (misal (9/15) dicoret menjadi (1/15) = 1).</p>
  </details>
  <details>
  <summary><h3>D. Sifat perkalian untuk hasil kali negatif dan tanda minus</h3></summary>
  <p><strong>Catatan:</strong> Menangani tanda negatif di pembilang melalui pemisahan faktor (&minus;1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi (&minus;<em>a</em>/<em>n</em>) melalui hukum tambahan pertama simbol Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan (&minus;<em>a</em>/<em>n</em>) = (&minus;1/<em>n</em>)(<em>a</em>/<em>n</em>).</li><li>Bukti hukum tambahan pertama Jacobi: (&minus;1/<em>n</em>) = (&minus;1)<sup>(<em>n</em>&minus;1)/2</sup>.</li><li>Peran kongruensi (<em>uv</em> &minus; 1)/2 &equiv; (<em>u</em> &minus; 1)/2 + (<em>v</em> &minus; 1)/2 (mod 2) untuk <em>u</em>, <em>v</em> ganjil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hukum tambahan pertama Jacobi: (&minus;1/<em>n</em>) = 1 jika <em>n</em> &equiv; 1 (mod 4), dan &minus;1 jika <em>n</em> &equiv; 3 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua bilangan ganjil <em>u</em>, <em>v</em>, (<em>u</em>&minus;1)(<em>v</em>&minus;1) habis dibagi 4, sehingga (<em>uv</em>&minus;1)/2 &equiv; (<em>u</em>&minus;1)/2 + (<em>v</em>&minus;1)/2 (mod 2). Dengan induksi pada jumlah faktor prima, (&minus;1/<em>n</em>) = (&minus;1)<sup>(<em>n</em>&minus;1)/2</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15 &equiv; 3 (mod 4): (&minus;1/15) = &minus;1, cocok dengan (&minus;1/3)(&minus;1/5) = (&minus;1)(1) = &minus;1. Jadi (&minus;2/15) = (&minus;1)(1) = &minus;1. Latihan: hitung (&minus;3/35), (&minus;5/21), dan (&minus;19/45).</p>
  <h4>Batas Cakupan</h4><p>Hanya hukum tanda untuk &minus;1 pada Jacobi; bukti dasar Legendre untuk &minus;1 ada di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan resmi saat pembilang tereduksi menjadi negatif di Bab 5. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (&minus;1/<em>n</em>) = 1 hanya karena <em>n</em> adalah hasil kali dua prima kongruen 3 mod 4 tanpa melihat paritas totalnya.</p>
  </details>
  <details>
  <summary><h3>E. Sifat bimultiplikatif dan contoh perhitungan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sifat multiplikatif pembilang dan penyebut untuk mempercepat analisis pasangan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan bimultiplikativitas secara teratur pada latihan multi-faktor.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk umum: (<em>ab</em>/<em>mn</em>) = (<em>a</em>/<em>m</em>)(<em>a</em>/<em>n</em>)(<em>b</em>/<em>m</em>)(<em>b</em>/<em>n</em>).</li><li>Kapan pemecahan faktor menguntungkan vs kapan langsung memakai resiprokusi.</li><li>Pemeriksaan konsistensi nilai hasil melalui dua jalur berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi dua argumen disebut <strong>bimultiplikatif</strong> jika multiplikatif pada masing-masing argumen secara independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi perhitungan (<em>ab</em>/<em>mn</em>), hitung sisi kiri langsung dengan algoritma reduksi dan sisi kanan sebagai hasil kali empat suku terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (6/35) = (2/5)(2/7)(3/5)(3/7): (2/5) = &minus;1, (2/7) = 1, (3/5) = &minus;1, (3/7) = &minus;1; hasil kali = &minus;1. Verifikasi: (6/5)(6/7) = (1)(&minus;1) = &minus;1. Latihan: verifikasi (10/21) dan (23/143) dengan bimultiplikativitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke bentuk bilinear atas ruang vektor; istilah bimultiplikatif murni merujuk pada operasi perkalian bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan integrasi di Bab 13. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan nilai simbol Jacobi alih-alih mengalikannya saat memecah faktor.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Simbol Jacobi dan Sisa Kuadratik Modulo Komposit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji hubungan satu arah antara residu kuadratik sejati dan nilai simbol Jacobi, serta menampilkan contoh penyangkal klasik yang menjadi inti kehati-hatian pembaca.</p>
  <details>
  <summary><h3>A. Implikasi satu arah: residu kuadratik menjamin Jacobi bernilai satu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa setiap residu kuadratik yang koprima dengan <em>n</em> pasti memiliki (<em>a</em>/<em>n</em>) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan implikasi satu arah dari residu kuadratik ke nilai simbol Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>) dan FPB(<em>a</em>, <em>n</em>) = 1, maka <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>p<sub>i</sub></em>) untuk setiap <em>p<sub>i</sub></em> | <em>n</em>.</li><li>Akibatnya setiap simbol Legendre (<em>a</em>/<em>p<sub>i</sub></em>) = 1.</li><li>Hasil kali seluruh faktor pangkat (+1)<sup><em>e<sub>i</sub></em></sup> pasti bernilai 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan <em>a</em> dengan FPB(<em>a</em>, <em>n</em>) = 1 adalah <strong>residu kuadratik modulo <em>n</em></strong> jika terdapat <em>x</em> &isin; &#8484; sehingga <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema uji negatif: jika FPB(<em>a</em>, <em>n</em>) = 1 dan (<em>a</em>/<em>n</em>) = &minus;1, maka kongruensi <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>) <strong>pasti tidak memiliki solusi</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena (2/21) = &minus;1, dapat dipastikan tanpa mencoba 21 nilai <em>x</em> bahwa <em>x</em><sup>2</sup> &equiv; 2 (mod 21) tidak terpecahkan. Latihan: buktikan <em>x</em><sup>2</sup> &equiv; 14 (mod 15) dan <em>x</em><sup>2</sup> &equiv; 10 (mod 21) tidak memiliki solusi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada implikasi satu arah; konvers yang gagal dikaji pada subbab B dan C.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan definisi Bab 2 dengan residu kuadratik dasar dari Buku 15. Sumber: Burton (2011) §9.4; Rosen (2011) §9.1 &amp; §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai (<em>a</em>/<em>n</em>) = 0 juga membuktikan kongruensi <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>) tidak punya solusi (contoh penyangkal: <em>x</em><sup>2</sup> &equiv; 9 mod 15 punya solusi <em>x</em> = 3).</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan konvers pada modulus komposit: contoh penyangkal klasik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa dua faktor bernilai &minus;1 saling meniadakan sehingga Jacobi tetap +1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan contoh eksplisit <em>a</em> dengan (<em>a</em>/<em>n</em>) = 1 tetapi bukan residu kuadratik mod <em>n</em>.</p>
  <h4>Poin bahasan</h4><ul><li>Mekanisme pembatalan tanda: (&minus;1)(&minus;1) = +1.</li><li>Contoh terkecil dengan dua prima berbeda: (2/15) = (2/3)(2/5) = (&minus;1)(&minus;1) = 1.</li><li>Contoh pada kuadrat prima: (2/9) = (2/3)<sup>2</sup> = (&minus;1)<sup>2</sup> = 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Pseudoresidu kuadratik</strong> (atau residu kuadratik palsu) modulo <em>n</em> adalah unit <em>a</em> yang memenuhi (<em>a</em>/<em>n</em>) = 1 tetapi tidak memiliki akar kuadrat modulo <em>n</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan <em>a</em> adalah residu kuadratik sejati mod <em>n</em> (<em>n</em> ganjil), Teorema Sisa Tiongkok mensyaratkan (<em>a</em>/<em>p<sub>i</sub></em>) = 1 untuk <strong>setiap</strong> faktor prima <em>p<sub>i</sub></em> | <em>n</em>, bukan hanya hasil kalinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 15, residu kuadratik sejati hanyalah {1, 4}, sedangkan {2, 8} adalah pseudoresidu karena (2/15) = (8/15) = 1 padahal keduanya nonresidu mod 3 dan mod 5. Latihan: daftar seluruh pseudoresidu mod 21 dan mod 35.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik mencari akar kuadrat modulo prima (algoritma Tonelli-Shanks milik ranah komputasional).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembedaan tajam di Bab 9 dan Bab 10. Sumber: Burton (2011) §9.4; Rosen (2011) §9.1 &amp; §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan <em>x</em><sup>2</sup> &equiv; 2 (mod 15) punya solusi hanya karena (2/15) = 1.</p>
  </details>
  <details>
  <summary><h3>C. Proporsi residu sejati dibanding nilai Jacobi satu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara eksak berapa besar bagian dari himpunan {<em>a</em> : (<em>a</em>/<em>n</em>) = 1} yang benar-benar merupakan residu kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kardinalitas residu sejati dan pseudoresidu untuk <em>n</em> ganjil dengan <em>k</em> faktor prima berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>n</em> memiliki <em>k</em> faktor prima ganjil berbeda, peluang unit acak menjadi residu sejati adalah 1/2<sup><em>k</em></sup>.</li><li>Untuk <em>k</em> &ge; 1, proporsi unit dengan (<em>a</em>/<em>n</em>) = 1 adalah tepat 1/2.</li><li>Rasio residu sejati terhadap total nilai Jacobi +1 adalah 1/2<sup><em>k</em>&minus;1</sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika <em>Q<sub>n</sub></em> adalah himpunan residu kuadratik sejati dalam (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> dan <em>J<sub>n</sub></em> = {<em>a</em> &isin; (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> : (<em>a</em>/<em>n</em>) = 1}, maka <em>Q<sub>n</sub></em> &sube; <em>J<sub>n</sub></em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>|<em>Q<sub>n</sub></em>| = &phi;(<em>n</em>)/2<sup><em>k</em></sup>, sedangkan |<em>J<sub>n</sub></em>| = &phi;(<em>n</em>)/2 (selama <em>n</em> bukan kuadrat sempurna). Jika <em>n</em> kuadrat sempurna, <em>J<sub>n</sub></em> = (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> sehingga |<em>J<sub>n</sub></em>| = &phi;(<em>n</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15 (<em>k</em> = 2): &phi;(15) = 8, |<em>J</em><sub>15</sub>| = 4, |<em>Q</em><sub>15</sub>| = 2, sehingga tepat setengahnya palsu. Untuk <em>n</em> = 105 = 3 &middot; 5 &middot; 7 (<em>k</em> = 3): &phi;(105) = 48, |<em>J</em><sub>105</sub>| = 24, |<em>Q</em><sub>105</sub>| = 6, artinya 18 dari 24 (75%) palsu! Latihan: hitung |<em>Q</em><sub>45</sub>| dan |<em>J</em><sub>45</sub>|.</p>
  <h4>Batas Cakupan</h4><p>Bukti sifat surjektif karakter Jacobi dibahas lebih mendalam di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa nilai Jacobi +1 makin lemah saat faktor prima <em>n</em> bertambah. Sumber: Burton (2011) §9.4; Rosen (2011) §9.1 &amp; §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa kasus khusus ketika <em>n</em> kuadrat sempurna, yang membuat |<em>J<sub>n</sub></em>| = &phi;(<em>n</em>) bukan &phi;(<em>n</em>)/2.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi cukup non-residu berbasis faktorisasi parsial</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simbol Jacobi sebagai uji penyaring cepat untuk menggugurkan solvabilitas kongruensi kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan (<em>a</em>/<em>n</em>) = &minus;1 dan faktorisasi parsial untuk memastikan non-solvabilitas.</p>
  <h4>Poin bahasan</h4><ul><li>Jika (<em>a</em>/<em>n</em>) = &minus;1, kongruensi langsung gugur tanpa faktorisasi.</li><li>Jika (<em>a</em>/<em>n</em>) = 1 dan diketahui faktor ganjil <em>d</em> | <em>n</em> dengan (<em>a</em>/<em>d</em>) = &minus;1, kongruensi tetap gugur.</li><li>Peran Teorema Sisa Tiongkok dalam merakit solusi saat semua faktor prima bernilai +1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor ganjil <em>d</em> &gt; 1 dari <em>n</em> berfungsi sebagai penguji lokal: solusi mod <em>n</em> otomatis merupakan solusi mod <em>d</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saring: (1) cek FPB(<em>a</em>, <em>n</em>); (2) hitung (<em>a</em>/<em>n</em>), jika &minus;1 berhenti (tidak ada solusi); (3) jika 1 dan ada faktor ganjil <em>d</em> | <em>n</em>, cek (<em>a</em>/<em>d</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>x</em><sup>2</sup> &equiv; 29 (mod 45): (29/45) = 1, tetapi untuk faktor <em>d</em> = 3, (29/3) = (2/3) = &minus;1, sehingga <em>x</em><sup>2</sup> &equiv; 29 (mod 45) tidak memiliki solusi. Latihan: uji solvabilitas <em>x</em><sup>2</sup> &equiv; 31 (mod 221) diketahui 221 = 13 &middot; 17.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci prosedur Hensel lifting untuk pangkat prima tinggi di sini (dibahas ringkas di Bab 6).</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung pada aplikasi penyaringan kandidat di Bab 8 dan Bab 14. Sumber: Burton (2011) §9.4; Rosen (2011) §9.1 &amp; §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada hasil (29/45) = 1 lalu menyimpulkan kongruensi pasti punya solusi.</p>
  </details>
  <details>
  <summary><h3>E. Kasus FPB(a, n) &gt; 1 pada kongruensi kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku kongruensi kuadratik saat pembilang dan penyebut memiliki faktor bersama sehingga (<em>a</em>/<em>n</em>) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan solvabilitas kongruensi saat (<em>a</em>/<em>n</em>) = 0 dengan memeriksa valusi <em>p</em>-adik.</p>
  <h4>Poin bahasan</h4><ul><li>Simbol Jacobi bernilai 0 tidak membedakan kasus terpecahkan vs tak terpecahkan.</li><li>Peran kelipatan eksponen <em>p</em> dalam <em>a</em> dibanding dalam <em>n</em>.</li><li>Contoh terpecahkan: <em>x</em><sup>2</sup> &equiv; 9 (mod 15) memiliki solusi <em>x</em> &equiv; 3, 12 (mod 15).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk prima <em>p</em>, jika <em>p<sup>v</sup></em> &parallel; <em>a</em> dan <em>p<sup>e</sup></em> &parallel; <em>n</em> dengan <em>v</em> &ge; 1, kondisi solusi mod <em>p<sup>e</sup></em> mensyaratkan <em>v</em> &ge; <em>e</em> atau (<em>v</em> genap dan <em>a</em>/<em>p<sup>v</sup></em> residu mod <em>p</em><sup><em>e</em>&minus;<em>v</em></sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kongruensi mod <em>n</em> ke masing-masing pangkat prima <em>p<sup>e</sup></em>; terapkan kriteria residu pada faktor yang bebas dari <em>a</em> dan kriteria valusi pada faktor yang membagi <em>a</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan <em>x</em><sup>2</sup> &equiv; 6 (mod 15) dan <em>x</em><sup>2</sup> &equiv; 9 (mod 15). Keduanya memiliki simbol Jacobi 0; namun mod 3 keduanya terpecahkan (<em>x</em> &equiv; 0), sedangkan mod 5, (6/5) = 1 (solusi <em>x</em> &equiv; 1, 4) dan (9/5) = 1 (solusi <em>x</em> &equiv; 2, 3). Ternyata keduanya punya solusi! Latihan: uji <em>x</em><sup>2</sup> &equiv; 3 (mod 15).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan ambiguitas nilai Jacobi 0; pembahasan valusi lengkap tidak diperluas ke bilangan <em>p</em>-adik umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi materi koreksi kesalahan umum di Bab 12. Sumber: Burton (2011) §9.4; Rosen (2011) §9.1 &amp; §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan (<em>a</em>/<em>n</em>) = 0 dengan pernyataan tidak ada solusi kuadratik modulo <em>n</em>.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan peta keputusan untuk kongruensi x^2 = a (mod n)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bagan logika ringkas untuk menafsirkan nilai simbol Jacobi pada kongruensi kuadratik komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pohon keputusan tiga cabang ({&minus;1, 0, 1}) secara akurat.</p>
  <h4>Poin bahasan</h4><ul><li>Cabang &minus;1: kesimpulan definitif (tidak ada solusi).</li><li>Cabang +1: kesimpulan belum definitif untuk <em>n</em> komposit (perlu uji per faktor prima).</li><li>Cabang 0: kesimpulan belum definitif (perlu uji valusi per faktor prima bersama).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Peta keputusan asimetris</strong> menegaskan bahwa simbol Jacobi komposit memiliki daya tolak pasti pada nilai &minus;1, tetapi bukan daya terima pasti pada nilai +1 atau 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan <em>n</em> ganjil &ge; 1; (2) hitung (<em>a</em>/<em>n</em>); (3) terapkan tiga cabang di atas tanpa melompati verifikasi faktor prima bila <em>n</em> komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga kongruensi mod 15: <em>x</em><sup>2</sup> &equiv; 7 (Jacobi &minus;1 &rarr; tidak ada solusi), <em>x</em><sup>2</sup> &equiv; 2 (Jacobi +1 &rarr; cek mod 3: nonresidu &rarr; tidak ada solusi), <em>x</em><sup>2</sup> &equiv; 4 (Jacobi +1 &rarr; cek mod 3 dan mod 5: residu &rarr; ada solusi). Latihan: klasifikasikan <em>x</em><sup>2</sup> &equiv; 23, 31, 101 (mod 143).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus modulus genap 2<sup><em>e</em></sup>.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat menuju Bab 10 (tafsiran hati-hati) dan Bab 14 (latihan penyaringan). Sumber: Burton (2011) §9.4; Rosen (2011) §9.1 &amp; §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan peta keputusan ini seolah simetris antara &minus;1 dan +1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Algoritma Evaluasi Simbol Jacobi dengan Aturan Kesebandingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan hukum resiprokusi kuadratik versi Jacobi serta hukum tambahan untuk &minus;1 dan 2, lalu merangkainya menjadi algoritma evaluasi cepat tanpa faktorisasi.</p>
  <details>
  <summary><h3>A. Hukum tambahan kedua untuk faktor dua</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus tertutup (2/<em>n</em>) = (&minus;1)<sup>(<em>n</em><sup>2</sup>&minus;1)/8</sup> untuk semua <em>n</em> ganjil positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tanda pencabutan faktor 2 dari pembilang berdasarkan residu <em>n</em> modulo 8.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum tambahan kedua Legendre (Buku 17): (2/<em>p</em>) = (&minus;1)<sup>(<em>p</em><sup>2</sup>&minus;1)/8</sup>.</li><li>Identitas kongruensi untuk <em>u</em>, <em>v</em> ganjil: (<em>u</em><sup>2</sup><em>v</em><sup>2</sup> &minus; 1)/8 &equiv; (<em>u</em><sup>2</sup> &minus; 1)/8 + (<em>v</em><sup>2</sup> &minus; 1)/8 (mod 2).</li><li>Aturan praktis: bernilai +1 jika <em>n</em> &equiv; 1, 7 (mod 8) dan &minus;1 jika <em>n</em> &equiv; 3, 5 (mod 8).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena <em>u</em><sup>2</sup> &minus; 1 dan <em>v</em><sup>2</sup> &minus; 1 masing-masing habis dibagi 8 untuk <em>u</em>, <em>v</em> ganjil, hasil kalinya habis dibagi 64, sehingga selisih kuadratik mod 16 lenyap saat dibagi 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembilang ditulis <em>a</em> = 2<sup><em>r</em></sup> <em>a</em><sub>1</sub> dengan <em>a</em><sub>1</sub> ganjil. Maka (<em>a</em>/<em>n</em>) = (2/<em>n</em>)<sup><em>r</em></sup> (<em>a</em><sub>1</sub>/<em>n</em>). Cukup periksa apakah <em>r</em> ganjil dan <em>n</em> &equiv; 3 atau 5 (mod 8) untuk membalik tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (88/135): 88 = 2<sup>3</sup> &middot; 11. Karena 135 &equiv; 7 (mod 8), maka (2/135) = 1, sehingga (88/135) = (11/135). Latihan: evaluasi (2/15), (2/21), (8/27), dan (16/33).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti dasar (2/<em>p</em>) untuk prima (milik Buku 17); fokus pada ekstensi induktif ke <em>n</em> komposit.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang kali pada langkah eliminasi faktor genap di dalam algoritma Euclid-Jacobi. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai residu modulo 4 alih-alih modulo 8 ketika mengevaluasi (2/<em>n</em>).</p>
  </details>
  <details>
  <summary><h3>B. Hukum resiprokusi kuadratik versi Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa aturan pembalikan (<em>m</em>/<em>n</em>)(<em>n</em>/<em>m</em>) = (&minus;1)<sup>(<em>m</em>&minus;1)(<em>n</em>&minus;1)/4</sup> tetap sah untuk <em>m</em>, <em>n</em> ganjil koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik pasangan bilangan ganjil koprima komposit tanpa memfaktorkan keduanya.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi wajib: <em>m</em> &gt; 0, <em>n</em> &gt; 0, keduanya ganjil, dan FPB(<em>m</em>, <em>n</em>) = 1.</li><li>Ekspansi ganda atas faktorisasi prima <em>m</em> = &prod; <em>p<sub>i</sub></em> dan <em>n</em> = &prod; <em>q<sub>j</sub></em> (dengan pengulangan).</li><li>Penyederhanaan eksponen jumlah modulo 2 memakai kongruensi (<em>uv</em>&minus;1)/2 &equiv; (<em>u</em>&minus;1)/2 + (<em>v</em>&minus;1)/2 (mod 2).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Aturan tanda pembalikan</strong>: tanda berubah menjadi minus hanya jika <em>m</em> &equiv; 3 (mod 4) <strong>dan</strong> <em>n</em> &equiv; 3 (mod 4); selain itu tanda tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>(<em>m</em>/<em>n</em>)(<em>n</em>/<em>m</em>) = &prod;<sub><em>i,j</em></sub> (<em>p<sub>i</sub></em>/<em>q<sub>j</sub></em>)(<em>q<sub>j</sub></em>/<em>p<sub>i</sub></em>) = (&minus;1)<sup>&sum;<sub><em>i,j</em></sub> (<em>p<sub>i</sub></em>&minus;1)(<em>q<sub>j</sub></em>&minus;1)/4</sup> = (&minus;1)<sup>(<em>m</em>&minus;1)(<em>n</em>&minus;1)/4</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (1001/9907): 1001 &equiv; 1 (mod 4), maka tanda tetap: (1001/9907) = (9907/1001) = (898/1001). Pada (219/383): keduanya &equiv; 3 (mod 4), maka (219/383) = &minus;(383/219) = &minus;(164/219). Latihan: selesaikan evaluasi penuh kedua contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menganggap hukum resiprokusi untuk prima (Buku 17/19) sudah diketahui; fokus pada perluasannya ke komposit.</p>
  <h4>Keterkaitan</h4><p>Inti komputasional utama di seluruh Buku 18. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Membalik (<em>m</em>/<em>n</em>) saat <em>m</em> masih genap atau sebelum memeriksa tanda modulo 4.</p>
  </details>
  <details>
  <summary><h3>C. Langkah baku algoritma reduksi berulang Euclid-Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan reduksi modulo, pencabutan faktor 2, pembalikan resiprokusi, dan penghentian menjadi prosedur deterministik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan algoritma Euclid-Jacobi dari awal hingga akhir tanpa kesalahan tanda.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: reduksi <em>a</em> &larr; <em>a</em> mod <em>n</em>; jika <em>a</em> = 0 kembalikan (1 jika <em>n</em> = 1, selain itu 0).</li><li>Langkah 2: keluarkan seluruh faktor 2 dari <em>a</em> sambil membalik tanda bila <em>n</em> &equiv; 3, 5 (mod 8).</li><li>Langkah 3: tukar <em>a</em> dan <em>n</em> sambil membalik tanda bila <em>a</em> &equiv; 3 (mod 4) dan <em>n</em> &equiv; 3 (mod 4), lalu ulangi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Variabel tanda akumulasi <em>t</em> &isin; {&minus;1, 1} diinisialisasi <em>t</em> = 1 dan diperbarui setiap kali faktor 2 dikeluarkan atau pasangan ganjil dibalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Loop berakhir tepat saat <em>a</em> = 0 karena setiap iterasi menurunkan ukuran argumen bawah secara ketat (identik dengan algoritma Euclid).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penuh (1236/20003): 1236 = 4 &middot; 309 (keluarkan 2<sup>2</sup>, tanda tetap) &rarr; (309/20003). Karena 309 &equiv; 1 (mod 4), balik tanpa ubah tanda: (20003/309) = (227/309). Balik tanpa ubah tanda (309 &equiv; 1 mod 4): (309/227) = (82/227). Keluarkan 2 (227 &equiv; 3 mod 8, tanda jadi &minus;1): &minus;(41/227). Balik (41 &equiv; 1 mod 4): &minus;(227/41) = &minus;(22/41). Keluarkan 2 (41 &equiv; 1 mod 8, tanda tetap): &minus;(11/41). Balik (41 &equiv; 1 mod 4): &minus;(41/11) = &minus;(8/11). Keluarkan 2<sup>3</sup> (11 &equiv; 3 mod 8, tanda berbalik): +(1/11) = 1. Latihan: jalankan algoritma penuh pada (111/203).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pseudokode teroptimasi tingkat bit-shift; fokus pada kebenaran langkah matematis.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode standar di Bab 11, Bab 13, dan seluruh soal hitungan. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa pangkat 2 genap (seperti 2<sup>2</sup> = 4) selalu memberi tanda +1 sehingga membalik tanda dua kali atau sekali.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa algoritma bekerja tanpa memeriksa koprimalitas di awal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat deteksi FPB otomatis ketika residu mencapai 0 pada modulus &gt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana FPB(<em>a</em>, <em>n</em>) &gt; 1 tertangkap otomatis di akhir algoritma.</p>
  <h4>Poin bahasan</h4><ul><li>Reduksi modulo <em>a</em> mod <em>n</em> dan pencabutan faktor 2 (karena <em>n</em> ganjil) menjaga nilai FPB(<em>a</em>, <em>n</em>).</li><li>Penukaran (<em>a</em>, <em>n</em>) &rarr; (<em>n</em>, <em>a</em>) menjaga FPB(<em>a</em>, <em>n</em>).</li><li>Oleh sebab itu saat <em>a</em> menjadi 0, nilai <em>n</em> yang tersisa persis sama dengan FPB awal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Invarian algoritma</strong>: sepanjang eksekusi loop, besaran FPB(<em>a</em>, <em>n</em>) tidak pernah berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <em>n</em> akhir = 1 maka FPB awal = 1 dan nilai simbol adalah <em>t</em>; jika <em>n</em> akhir &gt; 1 maka FPB awal = <em>n</em> &gt; 1 dan nilai simbol adalah 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (77/105): (77/105) &rarr; (105/77) = (28/77) &rarr; (7/77) &rarr; (77/7) = (0/7), dan <em>n</em> akhir = 7 = FPB(77, 105), maka hasilnya 0. Latihan: lacak nilai <em>n</em> akhir untuk (15/35) dan (28/49).</p>
  <h4>Batas Cakupan</h4><p>Hanya pembuktian invarian FPB; tidak membahas kasus FPB biner Stein.</p>
  <h4>Keterkaitan</h4><p>Menjamin efisiensi prosedur di Bab 5C. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai <em>t</em> tetap dikembalikan meskipun <em>n</em> akhir lebih besar dari 1.</p>
  </details>
  <details>
  <summary><h3>E. Analisis jumlah langkah dan efisiensi komparatif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa jumlah langkah algoritma Euclid-Jacobi proporsional dengan logaritma ukuran modulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan batas atas jumlah iterasi algoritma tanpa melakukan faktorisasi prima.</p>
  <h4>Poin bahasan</h4><ul><li>Analog batas Lam&eacute; pada algoritma Euclid: jumlah langkah sebanding dengan digit desimal/biner <em>n</em>.</li><li>Perbandingan langsung dengan metode faktorisasi prima di Bab 2.</li><li>Biaya aritmetika hanya melibatkan modulo, pembagian oleh 2, dan pemeriksaan mod 4 serta mod 8.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas aritmetika algoritma Euclid-Jacobi adalah <em>O</em>((log <em>n</em>)<sup>2</sup>) untuk operasi bit baku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>n</em> berukuran 100 digit desimal, faktorisasi naif mustahil secara manual/praktis, sedangkan evaluasi Jacobi selesai dalam kurang dari beberapa ratus iterasi modulo.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (331/997), hanya butuh beberapa langkah reduksi untuk menghasilkan 1, jauh lebih cepat daripada menguji pembagi prima. Latihan: bandingkan jumlah langkah evaluasi (219/383) menggunakan algoritma Euclid-Jacobi versus faktorisasi 219 = 3 &middot; 73.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompleksitas subkuadratik FFT/Half-GCD tingkat lanjut (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa simbol Jacobi layak dipakai pada penyaringan bilangan besar di Bab 15 dan Bab 17. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira algoritma ini menghasilkan faktor prima <em>n</em> selain FPB(<em>a</em>, <em>n</em>).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Simbol Jacobi untuk Modulus Pangkat Prima dan Pangkat Komposit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku khusus simbol Jacobi saat modulus berbentuk <em>p<sup>e</sup></em> atau <em>m<sup>k</sup></em>, perbedaan paritas eksponen genap versus ganjil, serta kaitannya dengan Hensel lifting.</p>
  <details>
  <summary><h3>A. Pangkat prima ganjil bereksponen genap vs ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penyederhanaan drastis (<em>a</em>/<em>p<sup>e</sup></em>) berdasarkan paritas eksponen <em>e</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi (<em>a</em>/<em>p<sup>e</sup></em>) untuk semua bilangan bulat <em>a</em> dan <em>e</em> &ge; 1.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>p</em> | <em>a</em>, maka (<em>a</em>/<em>p<sup>e</sup></em>) = 0 untuk semua <em>e</em> &ge; 1.</li><li>Jika <em>p</em> &nmid; <em>a</em> dan <em>e</em> genap, maka (<em>a</em>/<em>p<sup>e</sup></em>) = 1 (tidak bergantung pada apakah <em>a</em> residu mod <em>p</em>).</li><li>Jika <em>p</em> &nmid; <em>a</em> dan <em>e</em> ganjil, maka (<em>a</em>/<em>p<sup>e</sup></em>) = (<em>a</em>/<em>p</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Eksponen genap <em>e</em> = 2<em>j</em> mematikan informasi tanda karena (&minus;1)<sup>2<em>j</em></sup> = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>(<em>a</em>/<em>p<sup>e</sup></em>) = (<em>a</em>/<em>p</em>)<sup><em>e</em></sup> = (<em>a</em>/<em>p</em>)<sup><em>e</em> mod 2</sup> asalkan FPB(<em>a</em>, <em>p</em>) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>p</em> = 3: (2/3<sup>2</sup>) = (2/9) = 1, tetapi (2/3<sup>3</sup>) = (2/27) = &minus;1. Untuk <em>p</em> = 5: (2/25) = 1 dan (3/25) = 1. Latihan: evaluasi (13/27), (5/9), (7/125), dan (6/27).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas nilai simbol Jacobi; syarat pengangkatan akar modulo <em>p<sup>e</sup></em> hanya diringkas di subbab D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat multiplikatif Bab 3 ke struktur pangkat umum. Sumber: Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §2.6 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (2/9) = 1 berarti <em>x</em><sup>2</sup> &equiv; 2 (mod 9) mempunyai solusi.</p>
  </details>
  <details>
  <summary><h3>B. Modulus berbentuk pangkat bilangan komposit ganjil</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis paritas eksponen ke (<em>a</em>/<em>m<sup>k</sup></em>) untuk <em>m</em> ganjil komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung (<em>a</em>/<em>m<sup>k</sup></em>) langsung dari (<em>a</em>/<em>m</em>) dan paritas <em>k</em>.</p>
  <h4>Poin bahasan</h4><ul><li>Jika FPB(<em>a</em>, <em>m</em>) &gt; 1, maka (<em>a</em>/<em>m<sup>k</sup></em>) = 0.</li><li>Jika FPB(<em>a</em>, <em>m</em>) = 1 dan <em>k</em> genap, maka (<em>a</em>/<em>m<sup>k</sup></em>) = 1.</li><li>Jika FPB(<em>a</em>, <em>m</em>) = 1 dan <em>k</em> ganjil, maka (<em>a</em>/<em>m<sup>k</sup></em>) = (<em>a</em>/<em>m</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Identitas umum: (<em>a</em>/<em>m<sup>k</sup></em>) = (<em>a</em>/<em>m</em>)<sup><em>k</em></sup> untuk semua <em>m</em> ganjil positif dan <em>k</em> &ge; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup hitung (<em>a</em>/<em>m</em>) sekali menggunakan algoritma Euclid-Jacobi, lalu pangkatkan dengan <em>k</em> (atau cukup <em>k</em> mod 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (2/15<sup>3</sup>) = (2/15)<sup>3</sup> = 1<sup>3</sup> = 1. Untuk (7/15<sup>3</sup>) = (7/15)<sup>3</sup> = (&minus;1)<sup>3</sup> = &minus;1, sedangkan (7/15<sup>2</sup>) = (&minus;1)<sup>2</sup> = 1. Latihan: tentukan (11/21<sup>4</sup>), (11/21<sup>5</sup>), dan (6/15<sup>2</sup>).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk <em>k</em> bilangan bulat positif; tidak memperluas ke eksponen nol selain konvensi <em>m</em><sup>0</sup> = 1.</p>
  <h4>Keterkaitan</h4><p>Mengeneralisasi hasil subbab A ke modulus komposit. Sumber: Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §2.6 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ulang nilai (<em>a</em>/<em>m</em>) sebanyak <em>k</em> kali tanpa menyadari hasilnya bergantung pada paritas <em>k</em> saja.</p>
  </details>
  <details>
  <summary><h3>C. Karakter kuadratik trivial pada modulus kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika <em>n</em> = <em>m</em><sup>2</sup> ganjil, maka (<em>a</em>/<em>n</em>) hanya bernilai 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali modulus kuadrat sempurna dari sifat degenerasi karakter Jacobi-nya.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk <em>n</em> = <em>m</em><sup>2</sup> ganjil, tidak ada satu pun bilangan bulat <em>a</em> yang memberi (<em>a</em>/<em>n</em>) = &minus;1.</li><li>Karakter &chi;<sub><em>n</em></sub> menjadi karakter trivial pada grup unit (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup>.</li><li>Aplikasi: bila ada satu saja <em>a</em> dengan (<em>a</em>/<em>n</em>) = &minus;1, maka <em>n</em> pasti bukan kuadrat sempurna.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Karakter trivial</strong> memetakan seluruh elemen grup unit (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> ke identitas 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema deteksi: <em>n</em> ganjil adalah kuadrat sempurna &hArr; &chi;<sub><em>n</em></sub>(<em>a</em>) = 1 untuk seluruh unit <em>a</em> mod <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 49 = 7<sup>2</sup>, semua unit memiliki (<em>a</em>/49) = 1. Sebaliknya, pada <em>n</em> = 45, (7/45) = (7/5) = &minus;1 langsung membuktikan 45 bukan kuadrat sempurna. Latihan: buktikan 135 bukan kuadrat sempurna hanya dengan satu nilai Jacobi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma akar kuadrat integer Newton; cukup sifat karakter kuadratik.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembeda kasus khusus pada Bab 7 (karakter kuadratik komposit). Sumber: Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §2.6 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari dua atau tiga uji (<em>a</em>/<em>n</em>) = 1 bahwa <em>n</em> pasti kuadrat sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa residu kuadratik mod pangkat prima ditentukan oleh basis prima</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan eksistensi akar kuadrat modulo <em>p<sup>e</sup></em> dengan modulo <em>p</em> (Hensel lifting untuk <em>p</em> ganjil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai Jacobi (<em>a</em>/<em>p<sup>e</sup></em>) dari solvabilitas <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>p<sup>e</sup></em>).</p>
  <h4>Poin bahasan</h4><ul><li>Untuk prima ganjil <em>p</em> dan FPB(<em>a</em>, <em>p</em>) = 1: <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>p<sup>e</sup></em>) terpecahkan &hArr; (<em>a</em>/<em>p</em>) = 1.</li><li>Perbedaan tajam untuk <em>e</em> genap: (<em>a</em>/<em>p</em><sup>2</sup>) = 1 selalu benar meski (<em>a</em>/<em>p</em>) = &minus;1.</li><li>Langkah pengangkatan solusi tunggal mod <em>p</em> ke mod <em>p</em><sup>2</sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika <em>f</em>(<em>x</em>) = <em>x</em><sup>2</sup> &minus; <em>a</em> dan <em>p</em> ganjil dengan <em>p</em> &nmid; <em>x</em><sub>0</sub>, maka turunan <em>f'</em>(<em>x</em><sub>0</sub>) = 2<em>x</em><sub>0</sub> &nequiv; 0 (mod <em>p</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <em>x</em><sub>0</sub><sup>2</sup> &equiv; <em>a</em> (mod <em>p</em>), angkat menjadi <em>x</em><sub>1</sub> = <em>x</em><sub>0</sub> + <em>kp</em> dengan memilih <em>k</em> &equiv; &minus;(<em>x</em><sub>0</sub><sup>2</sup> &minus; <em>a</em>)/<em>p</em> &middot; (2<em>x</em><sub>0</sub>)<sup>&minus;1</sup> (mod <em>p</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>x</em><sup>2</sup> &equiv; 13 (mod 27): (13/3) = (1/3) = 1, <em>x</em><sub>0</sub> = 1; angkat ke mod 9: <em>x</em><sub>1</sub> = 2 (karena 2<sup>2</sup> = 4 &equiv; 13 mod 9); angkat ke mod 27: <em>x</em> = 11 (karena 11<sup>2</sup> = 121 &equiv; 13 mod 27). Jadi ada solusi <em>x</em> &equiv; 11, 16 (mod 27). Latihan: angkat solusi <em>x</em><sup>2</sup> &equiv; 19 (mod 25).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kasus prima ganjil; anomali <em>p</em> = 2 berada di luar domain simbol Jacobi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kontras antara simbol Jacobi dan residu kuadratik di Bab 4. Sumber: Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §2.6 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>x</em><sup>2</sup> &equiv; 2 (mod 9) terpecahkan karena (2/9) = 1.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan faktor pangkat pada perhitungan komposit</h3></summary>
  <p><strong>Catatan:</strong> Melatih dekomposisi cepat untuk modulus berbentuk <em>p</em><sup>2</sup><em>q</em> atau <em>p</em><sup>3</sup><em>q</em><sup>2</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung simbol Jacobi atas modulus dengan pangkat tinggi tanpa memperpanjang faktorisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi: abaikan faktor kuadrat <em>p</em><sup>2<em>j</em></sup> setelah memverifikasi FPB(<em>a</em>, <em>p</em>) = 1.</li><li>Pengurangan eksponen menjadi 0 atau 1 secara efisien.</li><li>Perbandingan hasil dengan algoritma Euclid-Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap bilangan ganjil <em>n</em> dapat ditulis unik sebagai <em>n</em> = <em>s</em><sup>2</sup><em>r</em> dengan <em>r</em> bebas kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Maka (<em>a</em>/<em>n</em>) = (<em>a</em>/<em>r</em>) asalkan FPB(<em>a</em>, <em>s</em>) = 1; bila FPB(<em>a</em>, <em>s</em>) &gt; 1, nilainya langsung 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (19/45): 45 = 3<sup>2</sup> &middot; 5, FPB(19, 3) = 1, sehingga (19/45) = (19/5) = (4/5) = 1. Untuk (28/75): 75 = 5<sup>2</sup> &middot; 3, FPB(28, 5) = 1, sehingga (28/75) = (28/3) = (1/3) = 1. Latihan: evaluasi (23/175) dan (35/175).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian apakah suatu bilangan besar memiliki faktor kuadrat (masalah sulit dalam teori bilangan komputasional).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan praktis ke struktur karakter kuadratik di Bab 7. Sumber: Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §2.6 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa FPB(<em>a</em>, <em>s</em>) = 1 sebelum membuang faktor kuadrat <em>s</em><sup>2</sup>.</p>
  </details>
  <details>
  <summary><h3>F. Latihan verifikasi silang eksponen dan koprimalitas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket latihan singkat untuk memantapkan penguasaan modulus berpangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi lima kasus modulus berpangkat dengan dua metode berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Evaluasi menggunakan paritas eksponen.</li><li>Verifikasi silang memakai algoritma Euclid-Jacobi penuh.</li><li>Penentuan status solvabilitas kongruensi kuadratik terkait.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua metode independen menghasilkan nilai identik untuk setiap input valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat untuk tiap pasangan (<em>a</em>, <em>n</em>): (1) FPB(<em>a</em>, <em>n</em>); (2) nilai (<em>a</em>/<em>n</em>); (3) status residu kuadratik sejati mod <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpecahkan untuk (13, 27): (1) FPB(13, 27) = 1; (2) (13/27) = (13/3)<sup>3</sup> = (1/3)<sup>3</sup> = 1 (cocok dengan Euclid-Jacobi: (27/13) = (1/13) = 1); (3) karena 13 residu kuadratik mod 3, kongruensi <em>x</em><sup>2</sup> &equiv; 13 (mod 27) terpecahkan (<em>x</em> &equiv; 11, 16 mod 27). Latihan terpadu: uji keempat pasangan tersisa (2, 25), (3, 25), (5, 25), dan (14, 49) untuk ketiga metrik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke pangkat prima genap 2<sup><em>e</em></sup>.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian fondasi dan komputasi Bab 1 hingga Bab 6 menuju Bab 7. Sumber: Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §2.6 &amp; §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan status residu kuadratik sejati hanya dari baris kedua (nilai Jacobi).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Karakter Kuadratik Komposit dan Struktur Kernel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat simbol Jacobi sebagai homomorfisme grup karakter Dirichlet real pada grup unit modulo <em>n</em>, mengidentifikasi kernelnya, dan membedakannya dari subgrup residu kuadratik.</p>
  <details>
  <summary><h3>A. Simbol Jacobi sebagai karakter Dirichlet real modulo n</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat homomorfisme &chi;<sub><em>n</em></sub> : &#8484; &rarr; {&minus;1, 0, 1} dan posisinya dalam teori karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi tiga aksioma karakter Dirichlet untuk fungsi Jacobi &chi;<sub><em>n</em></sub>(<em>a</em>) = (<em>a</em>/<em>n</em>).</p>
  <h4>Poin bahasan</h4><ul><li>Periodisitas: &chi;<sub><em>n</em></sub>(<em>a</em> + <em>n</em>) = &chi;<sub><em>n</em></sub>(<em>a</em>).</li><li>Multiplikativitas lengkap: &chi;<sub><em>n</em></sub>(<em>ab</em>) = &chi;<sub><em>n</em></sub>(<em>a</em>)&chi;<sub><em>n</em></sub>(<em>b</em>).</li><li>Syarat dukungan: &chi;<sub><em>n</em></sub>(<em>a</em>) = 0 jika dan hanya jika FPB(<em>a</em>, <em>n</em>) &gt; 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Karakter Dirichlet modulo <em>n</em></strong> yang hanya mengambil nilai dalam {&minus;1, 0, 1} disebut karakter real atau karakter kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>n</em> ganjil &ge; 1, fungsi &chi;<sub><em>n</em></sub> memenuhi ketiga aksioma karakter Dirichlet; apabila <em>n</em> bebas kuadrat, ia bahkan merupakan karakter primitif modulo <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15, &chi;<sub>15</sub> memetakan {1, 2, 4, 8} &rarr; 1, {7, 11, 13, 14} &rarr; &minus;1, dan sisanya &rarr; 0. Latihan: periksa apakah &chi;<sub>9</sub> bersifat primitif atau diinduksi oleh karakter modulo 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi-<em>L</em> Dirichlet atau distribusi bilangan prima dalam barisan aritmetika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan gagasan homomorfisme dari Bab 2F ke tingkat struktural penuh. Sumber: Ireland &amp; Rosen (1990) Ch. 5 &amp; Ch. 16; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh karakter kuadratik modulo <em>n</em> komposit selalu primitif (contoh penyangkal: &chi;<sub>9</sub> bernilai 1 pada semua unit mod 9).</p>
  </details>
  <details>
  <summary><h3>B. Surjektivitas dan indeks kernel karakter Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa selama <em>n</em> bukan kuadrat sempurna, tepat setengah unit modulo <em>n</em> dipetakan ke +1 dan setengahnya ke &minus;1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dikotomi 50:50 dari &chi;<sub><em>n</em></sub> pada (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup>.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>n</em> bukan kuadrat sempurna, ada faktor prima ganjil <em>p</em> dengan eksponen ganjil dalam <em>n</em>.</li><li>Pilih nonresidu kuadratik <em>u</em> mod <em>p</em> dan gunakan Teorema Sisa Tiongkok untuk membangun <em>a</em> dengan <em>a</em> &equiv; <em>u</em> (mod <em>p</em>) dan <em>a</em> &equiv; 1 (mod <em>q</em>) untuk prima <em>q</em> lainnya.</li><li>Hasilnya &chi;<sub><em>n</em></sub>(<em>a</em>) = &minus;1, sehingga menurut Teorema Isomorfisme Pertama indeks [<em>G</em> : ker(&chi;<sub><em>n</em></sub>)] = 2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Kernel</strong> ker(&chi;<sub><em>n</em></sub>) = {<em>a</em> &isin; (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> : (<em>a</em>/<em>n</em>) = 1} merupakan subgrup dari <em>G</em> = (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <em>n</em> bukan kuadrat sempurna, |ker(&chi;<sub><em>n</em></sub>)| = &phi;(<em>n</em>)/2 dan koset lainnya berisikan tepat &phi;(<em>n</em>)/2 elemen bernilai &minus;1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 21: &phi;(21) = 12. Konstruksi CRT untuk <em>a</em> &equiv; 2 (mod 3) dan <em>a</em> &equiv; 1 (mod 7) memberi <em>a</em> = 8 dengan (8/21) = &minus;1. Sehingga ada 6 unit bernilai +1 dan 6 unit bernilai &minus;1. Latihan: konstruksikan satu <em>a</em> bernilai &minus;1 untuk <em>n</em> = 45.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk <em>n</em> ganjil positif; karakter real modulo genap berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar fakta proporsi yang ditemukan secara numerik di Bab 4C. Sumber: Ireland &amp; Rosen (1990) Ch. 5 &amp; Ch. 16; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengonstruksi <em>a</em> dengan (<em>a</em>/<em>n</em>) = &minus;1 untuk <em>n</em> = 9 atau <em>n</em> = 25.</p>
  </details>
  <details>
  <summary><h3>C. Rantai subgrup Q_n di dalam ker(chi_n) di dalam G</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan hirarki tiga himpunan unit dan mengaitkan indeksnya dengan jumlah faktor prima berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran dan indeks ketiga subgrup pada rantai <em>Q<sub>n</sub></em> &le; ker(&chi;<sub><em>n</em></sub>) &le; (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup>.</p>
  <h4>Poin bahasan</h4><ul><li><em>Q<sub>n</sub></em> = {<em>x</em><sup>2</sup> mod <em>n</em> : FPB(<em>x</em>, <em>n</em>) = 1} selalu terkandung dalam ker(&chi;<sub><em>n</em></sub>).</li><li>Indeks [<em>G</em> : <em>Q<sub>n</sub></em>] = 2<sup><em>k</em></sup> di mana <em>k</em> = &omega;(<em>n</em>) adalah jumlah faktor prima berbeda.</li><li>Oleh sebab itu [ker(&chi;<sub><em>n</em></sub>) : <em>Q<sub>n</sub></em>] = 2<sup><em>k</em>&minus;1</sup> untuk <em>n</em> bukan kuadrat sempurna, dan 2<sup><em>k</em></sup> untuk <em>n</em> kuadrat sempurna.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi &omega;(<em>n</em>) menyatakan banyaknya pembagi prima berbeda dari <em>n</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat teleskop indeks grup: [<em>G</em> : <em>Q<sub>n</sub></em>] = [<em>G</em> : ker(&chi;<sub><em>n</em></sub>)] &middot; [ker(&chi;<sub><em>n</em></sub>) : <em>Q<sub>n</sub></em>].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15 (&omega;(15) = 2): <em>Q</em><sub>15</sub> = {1, 4} (orde 2), ker(&chi;<sub>15</sub>) = {1, 2, 4, 8} (orde 4), <em>G</em> (orde 8). Indeks bertingkat 2 dan 2. Latihan: hitung orde dan indeks ketiga subgrup untuk <em>n</em> = 105 dan <em>n</em> = 225.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori grup Galois atau kelas lapangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep sentral pembedaan Legendre (<em>Q<sub>p</sub></em> = ker(&chi;<sub><em>p</em></sub>)) dan Jacobi komposit. Sumber: Ireland &amp; Rosen (1990) Ch. 5 &amp; Ch. 16; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk <em>n</em> kuadrat sempurna, indeks [ker(&chi;<sub><em>n</em></sub>) : <em>Q<sub>n</sub></em>] sama dengan 2<sup><em>k</em></sup> bukan 2<sup><em>k</em>&minus;1</sup>.</p>
  </details>
  <details>
  <summary><h3>D. Grup faktor dan karakter kuadratik komponen lokal</h3></summary>
  <p><strong>Catatan:</strong> Melihat grup unit mod <em>n</em> sebagai hasil kali langsung grup unit mod <em>p<sub>i</sub></em><sup><em>e<sub>i</sub></em></sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merepresentasikan tanda Jacobi sebagai perkalian tanda lokal vektor biner.</p>
  <h4>Poin bahasan</h4><ul><li>Isomorfisme CRT: (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> &cong; &prod;<sub><em>i</em>=1</sub><sup><em>k</em></sup> (&#8484;/<em>p<sub>i</sub></em><sup><em>e<sub>i</sub></em></sup>&#8484;)<sup>&times;</sup>.</li><li>Setiap residu unit memiliki tanda lokal <em>s<sub>i</sub></em> = (<em>a</em>/<em>p<sub>i</sub></em>) &isin; {&minus;1, 1}.</li><li>Nilai Jacobi hanya mencatat paritas jumlah tanda negatif berdasar eksponen ganjil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Vektor tanda lokal</strong> dari <em>a</em> terhadap faktorisasi <em>n</em> adalah <em>s</em>(<em>a</em>) = ((<em>a</em>/<em>p</em><sub>1</sub>), &hellip;, (<em>a</em>/<em>p<sub>k</sub></em>)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai (<em>a</em>/<em>n</em>) = &prod; <em>s<sub>i</sub></em><sup><em>e<sub>i</sub></em></sup>; residu sejati mensyaratkan seluruh <em>s<sub>i</sub></em> = +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15: <em>a</em> = 2 memberi vektor tanda (&minus;1, &minus;1) &rarr; produk +1; <em>a</em> = 7 memberi (+1, &minus;1) &rarr; produk &minus;1; <em>a</em> = 4 memberi (+1, +1) &rarr; produk +1. Latihan: susun vektor tanda untuk semua unit mod 21.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi karakter kompleks pada grup siklik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan intuisi mengapa pembatalan tanda terjadi pada Bab 4 dan Bab 10. Sumber: Ireland &amp; Rosen (1990) Ch. 5 &amp; Ch. 16; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap vektor tanda (+1, &minus;1) dan (&minus;1, +1) menghasilkan status residu yang berbeda padahal keduanya nonresidu mod 15.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi jumlah karakter Jacobi pada satu periode</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat ortogonalitas dasar &sum;<sub><em>a</em>=1</sub><sup><em>n</em></sup> (<em>a</em>/<em>n</em>) = 0 untuk <em>n</em> bukan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menghitung jumlah seluruh nilai simbol Jacobi atas satu periode penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>n</em> bukan kuadrat sempurna, jumlah nilai bernilai +1 dan &minus;1 tepat sama sehingga totalnya 0.</li><li>Jika <em>n</em> = <em>m</em><sup>2</sup> kuadrat sempurna ganjil, totalnya sama dengan &phi;(<em>n</em>).</li><li>Bukti cepat menggunakan pengalihan indeks <em>a</em> &rarr; <em>ca</em> dengan (<em>c</em>/<em>n</em>) = &minus;1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan <em>S</em> = &sum;<sub><em>a</em>=1</sub><sup><em>n</em></sup> (<em>a</em>/<em>n</em>). Mengalikan dengan (<em>c</em>/<em>n</em>) = &minus;1 memberi &minus;<em>S</em> = <em>S</em>, sehingga <em>S</em> = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa status kuadrat sempurna dari <em>n</em> terlebih dahulu: jika ya, jawab &phi;(<em>n</em>); jika tidak, jawab 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 9 = 3<sup>2</sup>: nilai Jacobi untuk 1..9 adalah 1, 1, 0, 1, 1, 0, 1, 1, 0; jumlah = 6 = &phi;(9). Untuk <em>n</em> = 15: jumlah = 0. Latihan: hitung &sum;<sub><em>a</em>=1</sub><sup>45</sup> (<em>a</em>/45) dan &sum;<sub><em>a</em>=1</sub><sup>25</sup> (<em>a</em>/25).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jumlah parsial atau batas P&oacute;lya-Vinogradov.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memeriksa kebenaran tabel nilai Jacobi di Bab 11. Sumber: Ireland &amp; Rosen (1990) Ch. 5 &amp; Ch. 16; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus jumlah nol pada modulus kuadrat sempurna seperti <em>n</em> = 9 atau <em>n</em> = 25.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Pemakaian Simbol Jacobi untuk Menyaring Calon Prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan teoretis penyaringan komposit menggunakan kriteria Euler-Jacobi: <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>), tanpa masuk ke rekayasa algoritma kriptografi.</p>
  <details>
  <summary><h3>A. Kriteria Euler-Jacobi sebagai syarat perlu keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kesamaan <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>) bagi setiap bilangan prima ganjil <em>n</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria Euler-Jacobi untuk menolak bilangan komposit dengan satu basis saksi.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>n</em> prima ganjil dan FPB(<em>a</em>, <em>n</em>) = 1, maka kriteria Euler memberi <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>).</li><li>Kontraposisi: jika FPB(<em>a</em>, <em>n</em>) = 1 dan <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &nequiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>), maka <em>n</em> <strong>pasti komposit</strong>.</li><li>Perbandingan langsung dengan uji Fermat biasa <em>a</em><sup><em>n</em>&minus;1</sup> &equiv; 1 (mod <em>n</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Saksi Euler</strong> (<em>Euler witness</em>) untuk bilangan ganjil komposit <em>n</em> adalah basis <em>a</em> koprima terhadap <em>n</em> yang gagal memenuhi kongruensi Euler-Jacobi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji kandidat ganjil <em>n</em> dengan basis <em>a</em>: (1) cek FPB(<em>a</em>, <em>n</em>); (2) hitung <em>L</em> = <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em>; (3) hitung <em>J</em> = (<em>a</em>/<em>n</em>) mod <em>n</em>; (4) jika <em>L</em> &ne; <em>J</em>, maka <em>n</em> pasti komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji <em>n</em> = 91 dengan basis <em>a</em> = 10: 10<sup>45</sup> &equiv; 90 &equiv; &minus;1 (mod 91), tetapi (10/91) = &minus;1 sehingga 10 bukan saksi. Coba <em>a</em> = 2: 2<sup>45</sup> mod 91 = 57 &ne; &plusmn;1, maka 2 saksi Euler bagi 91. Latihan: uji <em>n</em> = 35 dengan <em>a</em> = 2 dan <em>a</em> = 3.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji aspek teori bilangan; implementasi perangkat lunak dan manajemen entropi acak milik cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi cepat Bab 5 ke aplikasi penyaringan di Bab 14 dan Bab 17. Sumber: Solovay &amp; Strassen (1977), hlm. 84&ndash;85; Rosen (2011) §9.3 &amp; §6.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika kongruensi Euler-Jacobi terpenuhi untuk satu basis <em>a</em>, maka <em>n</em> pasti prima.</p>
  </details>
  <details>
  <summary><h3>B. Definisi pseudoprima Euler-Jacobi dan pembohong Euler</h3></summary>
  <p><strong>Catatan:</strong> Memahami bilangan komposit yang lolos kriteria Euler-Jacobi pada suatu basis tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan memverifikasi pasangan (<em>n</em>, <em>a</em>) pseudoprima Euler-Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan ganjil komposit <em>n</em> disebut <strong>pseudoprima Euler-Jacobi basis <em>a</em></strong> jika <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>).</li><li>Basis <em>a</em> tersebut disebut <strong>pembohong Euler</strong> (<em>Euler liar</em>).</li><li>Himpunan pembohong Euler selalu membentuk subgrup dari (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Subgrup pembohong Euler</strong>: <em>E</em>(<em>n</em>) = {<em>a</em> &isin; (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup> : <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti sifat subgrup: 1 &isin; <em>E</em>(<em>n</em>), dan jika <em>a</em>, <em>b</em> &isin; <em>E</em>(<em>n</em>) maka (<em>ab</em>)<sup>(<em>n</em>&minus;1)/2</sup> = <em>a</em><sup>(<em>n</em>&minus;1)/2</sup><em>b</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>)(<em>b</em>/<em>n</em>) = (<em>ab</em>/<em>n</em>) (mod <em>n</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 65: &phi;(65) = 48 dan <em>E</em>(65) = {1, 8, 14, 18, 47, 51, 57, 64} (orde 8). Untuk <em>n</em> = 221: <em>a</em> = 47 memberi 47<sup>110</sup> &equiv; &minus;1 (mod 221) dan (47/221) = &minus;1, sehingga 221 pseudoprima Euler-Jacobi basis 47. Latihan: periksa bahwa 1 dan <em>n</em> &minus; 1 tidak selalu sama-sama ada di <em>E</em>(<em>n</em>); cek kapan &minus;1 &isin; <em>E</em>(<em>n</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pseudoprima kuat Miller-Rabin secara mendalam (hanya disebut sebagai pembanding di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pembuktian batas 1/2 di subbab C. Sumber: Solovay &amp; Strassen (1977), hlm. 84&ndash;85; Rosen (2011) §9.3 &amp; §6.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap basis <em>a</em> yang lolos uji Fermat otomatis lolos uji Euler-Jacobi.</p>
  </details>
  <details>
  <summary><h3>C. Subgrup sejati: mengapa paling sedikit setengah basis menjadi saksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema inti Solovay-Strassen bahwa untuk setiap bilangan ganjil komposit <em>n</em>, |<em>E</em>(<em>n</em>)| &le; &phi;(<em>n</em>)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami mekanisme mengapa tidak ada bilangan Carmichael untuk kriteria Euler-Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Jika <em>E</em>(<em>n</em>) subgrup sejati dari <em>G</em> = (&#8484;/<em>n</em>&#8484;)<sup>&times;</sup>, Teorema Lagrange menjamin |<em>E</em>(<em>n</em>)| membagi |<em>G</em>|, sehingga |<em>E</em>(<em>n</em>)| &le; |<em>G</em>|/2.</li><li>Kasus 1: <em>n</em> habis dibagi kuadrat prima <em>p</em><sup>2</sup> (pilih <em>a</em> = 1 + <em>n</em>/<em>p</em> yang tidak mungkin lolos uji).</li><li>Kasus 2: <em>n</em> bebas kuadrat komposit (gunakan CRT untuk menemukan <em>a</em> dengan <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; &minus;1 mod <em>p</em> tetapi &equiv; +1 mod <em>q</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena untuk setiap <em>n</em> ganjil komposit selalu terdapat setidaknya satu saksi Euler, <em>E</em>(<em>n</em>) tidak pernah sama dengan seluruh grup unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibatnya rasio pembohong |<em>E</em>(<em>n</em>)|/&phi;(<em>n</em>) &le; 1/2 untuk semua <em>n</em> ganjil komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bilangan Carmichael terkecil <em>n</em> = 561 = 3 &middot; 11 &middot; 17: &phi;(561) = 320, tetapi |<em>E</em>(561)| = 80 (rasio tepat 80/320 = 0,25). Pada <em>n</em> = 91: |<em>E</em>(91)| = 18 dari 72 (0,25). Latihan: periksa apakah <em>n</em> = 9 memiliki |<em>E</em>(9)| = 2 dari 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian batas rata-rata error Erd&odblac;s-Pomerance (ranah penelitian lanjut).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan mendasar kriteria Euler-Jacobi dibanding uji Fermat pada bilangan Carmichael. Sumber: Solovay &amp; Strassen (1977), hlm. 84&ndash;85; Rosen (2011) §9.3 &amp; §6.2.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ada bilangan komposit ganjil yang menjadi pembohong Euler bagi seluruh basis koprima.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa bilangan Carmichael tetap tertangkap oleh uji Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku spesifik <em>n</em> = 561 dan menunjukkan saksi Euler sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kelemahan uji Fermat terhadap bilangan Carmichael dengan ketangguhan kriteria Euler-Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan Carmichael <em>n</em> memenuhi <em>a</em><sup><em>n</em>&minus;1</sup> &equiv; 1 (mod <em>n</em>) untuk semua FPB(<em>a</em>, <em>n</em>) = 1.</li><li>Akibatnya <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; &plusmn;1 (mod <em>p<sub>i</sub></em>) pada tiap faktor prima <em>p<sub>i</sub></em>.</li><li>Uji Jacobi mendeteksi ketidaksesuaian tanda antara <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> dan (<em>a</em>/<em>n</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Bilangan Carmichael</strong> adalah bilangan komposit yang merupakan pseudoprima Fermat untuk setiap basis koprima terhadapnya; yang terkecil adalah 561 = 3 &middot; 11 &middot; 17.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup uji basis kecil hingga ditemukan <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> &ne; (<em>a</em>/<em>n</em>) mod <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 561: basis <em>a</em> = 2 memberi 2<sup>280</sup> &equiv; 1 (mod 561) dan (2/561) = 1 (pembohong); basis <em>a</em> = 50 juga pembohong. Namun karena |<em>E</em>(561)| = 80 dari 320, tiga perempat basis acak yang koprima terhadap 561 menjadi saksi Euler yang menggugurkan 561. Latihan: uji secara manual apakah <em>a</em> = 7 merupakan saksi Euler untuk <em>n</em> = 561.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi Alford-Granville-Pomerance mengenai tak hingga banyaknya bilangan Carmichael.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan teori di Bab 8 ke studi kasus penyaringan Bab 15. Sumber: Solovay &amp; Strassen (1977), hlm. 84&ndash;85; Rosen (2011) §9.3 &amp; §6.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena 2<sup>280</sup> &equiv; 1 (mod 561) dan (2/561) = 1, maka 561 juga lolos untuk basis lain secara keseluruhan.</p>
  </details>
  <details>
  <summary><h3>E. Alur penyaringan kandidat secara berurutan dengan basis tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur penyaringan manual untuk sekelompok kecil bilangan ganjil calon prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring daftar 10 sampai 20 bilangan ganjil menggunakan beberapa basis kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Pra-saring pembagi prima kecil (3, 5, 7, 11) sebelum menghitung Jacobi.</li><li>Gunakan basis tetap <em>a</em> = 2, 3, 5 secara berurutan untuk menyingkirkan komposit yang tersisa.</li><li>Catat status akhir sebagai pasti komposit atau mungkin prima.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Pasti komposit</strong> berarti ditemukan saksi Euler atau pembagi sejati; <strong>mungkin prima</strong> berarti lolos seluruh basis yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor keyakinan heuristik: jika kandidat lolos <em>k</em> basis independen, peluang komposit tidak lebih dari (1/2)<sup><em>k</em></sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat {91, 97, 119, 121}: 91 gugur pada basis 2 (2<sup>45</sup> mod 91 = 57); 119 gugur oleh FPB(7, 119) = 7; 121 gugur oleh FPB(11, 121) = 11; hanya 97 yang lolos. Latihan: saring daftar {65, 67, 77, 83, 89, 95}.</p>
  <h4>Batas Cakupan</h4><p>Hanya penyaringan skala kecil; rekayasa pembangkitan prima acak untuk RSA/ECC milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan terarah di Bab 14 dan kajian kasus di Bab 18. Sumber: Solovay &amp; Strassen (1977), hlm. 84&ndash;85; Rosen (2011) §9.3 &amp; §6.2.</p>
  <h4>Kesalahan umum</h4><p>Melabeli bilangan yang lolos uji basis 2 dan 3 sebagai terbukti prima.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Membandingkan Simbol Legendre dan Simbol Jacobi Secara Sistematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan matriks perbandingan lengkap antara kedua simbol dari sisi domain, nilai, sifat aljabar, kemudahan hitung, dan daya simpulan.</p>
  <details>
  <summary><h3>A. Perbandingan domain, definisi, dan sifat reduksi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbedaan struktural mendasar antara kedua simbol tanpa mengaburkan persamaan aljabarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan persamaan dan perbedaan domain serta definisi kedua simbol.</p>
  <h4>Poin bahasan</h4><ul><li>Legendre mensyaratkan <em>p</em> prima ganjil; Jacobi hanya mensyaratkan <em>n</em> ganjil positif.</li><li>Legendre didefinisikan lewat eksistensi akar kuadrat mod <em>p</em>; Jacobi didefinisikan lewat hasil kali simbol Legendre.</li><li>Pada irisan domain (<em>n</em> = <em>p</em> prima ganjil), keduanya identik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Tabel kontras domain</strong>: Legendre &sub; Jacobi sebagai fungsi, tetapi tidak ekuivalen dalam daya kesimpulan eksistensi residu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sifat penyebut terlebih dahulu sebelum memilih kalimat kesimpulan untuk hasil perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (5/11) = 1 (Legendre), 5 pasti residu kuadratik mod 11 (4<sup>2</sup> &equiv; 5). Untuk (5/21) = 1 (Jacobi), 5 bukan residu kuadratik mod 21 (karena (5/3) = (2/3) = &minus;1). Latihan: buat tiga pasangan bilangan dengan nilai Legendre dan Jacobi yang sama-sama +1 tetapi status residunya berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi penuh simbol Legendre dari Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1 sampai Bab 4 dalam format komparatif. Sumber: Rosen (2011) §9.2 &amp; §9.3; Burton (2011) §9.2 &amp; §9.4; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simbol Jacobi hanya sekadar nama lain dari simbol Legendre.</p>
  </details>
  <details>
  <summary><h3>B. Kesamaan sifat aljabar: multiplikatif, periodisitas, dan hukum tambahan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan daftar sifat aljabar yang tetap utuh setelah diperluas ke modulus komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan sifat mana saja yang terwariskan utuh tanpa modifikasi rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Multiplikatif pada pembilang: (<em>ab</em>/<em>n</em>) = (<em>a</em>/<em>n</em>)(<em>b</em>/<em>n</em>).</li><li>Periodisitas: jika <em>a</em> &equiv; <em>b</em> (mod <em>n</em>) maka (<em>a</em>/<em>n</em>) = (<em>b</em>/<em>n</em>).</li><li>Hukum tambahan pertama (&minus;1/<em>n</em>), kedua (2/<em>n</em>), dan hukum resiprokusi kuadratik memiliki rumus identik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Pewarisan hukum</strong> memungkinkan perhitungan simbol Legendre dikerjakan seakan-akan seluruh faktor sementara di tengah jalan adalah prima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa seluruh rumus tidak memuat syarat prima pada tahap komputasi, hanya syarat ganjil positif dan koprima.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menghitung simbol Legendre (219/383), kita tidak perlu tahu apakah 219 prima; hukum Jacobi memberi (219/383) = 1 secara langsung. Latihan: sebutkan satu sifat yang berlaku pada Legendre tetapi GAGAL pada Jacobi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat aljabar baru dari simbol Kronecker.</p>
  <h4>Keterkaitan</h4><p>Memperkuat alasan komputasional di Bab 5. Sumber: Rosen (2011) §9.2 &amp; §9.3; Burton (2011) §9.2 &amp; §9.4; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Berhenti membalik pecahan pada algoritma karena ragu apakah pembilang saat itu bilangan prima atau komposit.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan kritis pada kriteria Euler</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan <em>a</em><sup>(<em>p</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>p</em>) (mod <em>p</em>) dengan <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sifat selalu benar pada prima dari sifat bersyarat pada komposit.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk <em>p</em> prima ganjil, kriteria Euler berlaku untuk semua <em>a</em> &isin; &#8484;.</li><li>Untuk <em>n</em> komposit ganjil, kriteria Euler-Jacobi gagal untuk paling sedikit separuh unit <em>a</em>.</li><li>Uji Euler-Jacobi justru memanfaatkan kegagalan inilah untuk menolak bilangan komposit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria Euler berubah peran: dari <strong>identitas perhitungan</strong> (pada prima) menjadi <strong>uji penyaring keprimaan</strong> (pada komposit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua ruas mod <em>n</em>; bila tidak kongruen, <em>n</em> dipastikan komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15 dan <em>a</em> = 2: 2<sup>7</sup> = 128 &equiv; 8 (mod 15), sedangkan (2/15) = 1; ketidaksesuaian 8 &ne; 1 langsung membuktikan 15 komposit. Latihan: uji ketidaksesuaian Euler-Jacobi untuk <em>n</em> = 21 dengan <em>a</em> = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bukti batas 1/2 dari Bab 8C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 ke tabel perbandingan menyeluruh di subbab E. Sumber: Rosen (2011) §9.2 &amp; §9.3; Burton (2011) §9.2 &amp; §9.4; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung nilai simbol Jacobi (<em>a</em>/<em>n</em>) dengan cara menghitung <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> ketika <em>n</em> komposit!</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan pada syarat perlu dan cukup residu kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan antara kesetaraan dua arah (&hArr;) pada prima dan implikasi satu arah (&rArr;) pada komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tepat kapan kesimpulan boleh ditarik untuk soal eksistensi akar kuadrat.</p>
  <h4>Poin bahasan</h4><ul><li>Prima: (<em>a</em>/<em>p</em>) = 1 &hArr; <em>a</em> residu kuadratik mod <em>p</em> (dengan FPB(<em>a</em>, <em>p</em>) = 1).</li><li>Komposit: <em>a</em> residu kuadratik mod <em>n</em> &rArr; (<em>a</em>/<em>n</em>) = 1, tetapi tidak sebaliknya.</li><li>Nilai &minus;1 pada kedua simbol sama-sama menjamin nonresidu kuadratik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Asimetri informasi</strong>: pada modulus komposit, nilai &minus;1 memberi kepastian penuh sedangkan nilai +1 bersifat ambigu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram Venn: <em>Q<sub>n</sub></em> = <em>J<sub>n</sub></em> jika <em>n</em> prima; <em>Q<sub>n</sub></em> &sub; <em>J<sub>n</sub></em> (subhimpunan sejati) jika <em>n</em> komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 21: (5/21) = 1 tetapi 5 &notin; <em>Q</em><sub>21</sub>; pada <em>n</em> = 23 (prima): (3/23) = &minus;(23/3) = &minus;(2/3) = 1 dan memang 3 &isin; <em>Q</em><sub>23</sub> (karena 7<sup>2</sup> = 49 &equiv; 3 mod 23), sedangkan pada <em>n</em> = 35 (komposit), (3/35) = 1 tetapi 3 &notin; <em>Q</em><sub>35</sub>. Latihan: bandingkan (2/7) dengan (2/15) dan (2/21).</p>
  <h4>Batas Cakupan</h4><p>Menekankan verifikasi numerik setiap klaim residu.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan inferensi paling umum sebelum masuk ke Bab 10. Sumber: Rosen (2011) §9.2 &amp; §9.3; Burton (2011) §9.2 &amp; §9.4; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa verifikasi keprimaan penyebut adalah syarat wajib sebelum memakai kesetaraan Legendre.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memakai simbol Jacobi sebagai alat bantu menghitung Legendre</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan alur kerja hibrida terbaik ketika target sebenarnya adalah simbol Legendre.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung simbol Legendre untuk prima besar dengan memanfaatkan hukum Jacobi di langkah perantara.</p>
  <h4>Poin bahasan</h4><ul><li>Selama penyebut akhir <em>p</em> terbukti prima, hasil akhir yang diperoleh dari prosedur Jacobi persis sama dengan simbol Legendre (<em>a</em>/<em>p</em>).</li><li>Keunggulan: tidak perlu memfaktorkan pembilang di tengah algoritma.</li><li>Validasi akhir melalui dua contoh berturut-turut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Prinsip ekivalensi keluaran</strong>: hasil numerik simbol Jacobi selalu benar untuk simbol Legendre asalkan modulus awal prima ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan algoritma Euclid-Jacobi (Bab 5C) pada input (<em>a</em>, <em>p</em>) tanpa memeriksa apakah residu perantara prima atau komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung simbol Legendre (219/383) = 1 atau (331/997) = 1 menggunakan algoritma Jacobi jauh lebih cepat daripada memfaktorkan setiap pembilang ganjil perantara. Latihan: hitung simbol Legendre (101/317) (317 prima) menggunakan algoritma Euclid-Jacobi tanpa memfaktorkan pembilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi kode komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan Legendre vs Jacobi dan menyiapkan tafsir hati-hati di Bab 10. Sumber: Rosen (2011) §9.2 &amp; §9.3; Burton (2011) §9.2 &amp; §9.4; Ireland &amp; Rosen (1990) Ch. 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil langkah perantara (seperti 219 pada (219/383)) ikut harus prima agar metode sah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Tafsiran Hasil Simbol Jacobi Secara Hati-Hati</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih disiplin penarikan kesimpulan dari nilai simbol Jacobi {&minus;1, 0, 1} agar pembaca tidak terjerumus dalam kesesatan logika konvers maupun tafsir berlebihan.</p>
  <details>
  <summary><h3>A. Mengapa nilai +1 tidak pernah cukup bagi modulus komposit</h3></summary>
  <p><strong>Catatan:</strong> Membedah kasus-kasus salah tafsir paling sering terhadap nilai (<em>a</em>/<em>n</em>) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan secara logis mengapa (<em>a</em>/<em>n</em>) = 1 hanya bernilai syarat perlu.</p>
  <h4>Poin bahasan</h4><ul><li>Konvers yang keliru: dari <em>P</em> &rArr; <em>Q</em> disimpulkan <em>Q</em> &rArr; <em>P</em>.</li><li>Distribusi nilai tanda genap dari faktor prima menghasilkan produk +1.</li><li>Cara paling aman menyampaikan kesimpulan: belum dapat dipastikan residu sebelum cek per faktor prima.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Kesalahan konvers</strong> terjadi ketika pembaca menganggap kondisi (<em>a</em>/<em>n</em>) = 1 menjamin keberadaan <em>x</em> sehingga <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kalimat kesimpulan baku: "Karena <em>n</em> komposit dan (<em>a</em>/<em>n</em>) = 1, <em>a</em> mungkin residu kuadratik atau mungkin pseudoresidu modulo <em>n</em>."</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 35 = 5 &middot; 7 dan <em>a</em> = 3: (3/35) = 1, namun (3/5) = &minus;1 dan (3/7) = &minus;1, sehingga 3 nonresidu. Sebaliknya, (4/35) = 1 dan 4 residu sejati (2<sup>2</sup> = 4). Latihan: tulis kesimpulan baku yang benar untuk (31/221) = 1 dan (23/143) = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan penafsiran logis; perhitungan teknisnya sudah tuntas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Meneruskan kehati-hatian dari Bab 4 dan Bab 9 ke praktik pelaporan jawaban. Sumber: Burton (2011) §9.4; Rosen (2011) §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Menulis "terbukti residu kuadratik" tepat setelah memperoleh (<em>a</em>/<em>n</em>) = 1 untuk <em>n</em> komposit.</p>
  </details>
  <details>
  <summary><h3>B. Kepastian mutlak pada nilai minus satu</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kekuatan argumen kontraposisi saat ditemukan (<em>a</em>/<em>n</em>) = &minus;1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membenarkan penolakan eksistensi akar kuadrat mod <em>n</em> secara lengkap saat (<em>a</em>/<em>n</em>) = &minus;1.</p>
  <h4>Poin bahasan</h4><ul><li>Agar produk simbol Legendre bernilai &minus;1, harus ada ganjil (setidaknya satu) faktor prima <em>p<sub>i</sub></em> dengan (<em>a</em>/<em>p<sub>i</sub></em>) = &minus;1.</li><li>Oleh sebab itu kongruensi <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>p<sub>i</sub></em>) tidak punya solusi.</li><li>Konsekuensinya kongruensi <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>) tidak mungkin punya solusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai (<em>a</em>/<em>n</em>) = &minus;1 adalah <strong>sertifikat nonresidu</strong> yang valid tanpa perlu memfaktorkan <em>n</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalimat kesimpulan baku: "Karena (<em>a</em>/<em>n</em>) = &minus;1, terdapat minimal satu faktor prima <em>p</em> | <em>n</em> sehingga <em>a</em> nonresidu mod <em>p</em>; maka <em>a</em> pasti nonresidu kuadratik mod <em>n</em>."</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (55/119) = &minus;1, kita langsung tahu <em>x</em><sup>2</sup> &equiv; 55 (mod 119) tidak memiliki solusi tanpa harus memfaktorkan 119 = 7 &middot; 17. Latihan: berikan sertifikat nonresidu untuk <em>x</em><sup>2</sup> &equiv; 88 (mod 135) dan <em>x</em><sup>2</sup> &equiv; 17 (mod 105).</p>
  <h4>Batas Cakupan</h4><p>Sertifikat nonresidu ini tidak memberi tahu faktor prima mana yang menyebabkan tanda minus.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna dalam penyaringan soal dan latihan di Bab 14. Sumber: Burton (2011) §9.4; Rosen (2011) §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Tetap ragu-ragu menolak solvabilitas ketika (<em>a</em>/<em>n</em>) sudah terbukti bernilai &minus;1.</p>
  </details>
  <details>
  <summary><h3>C. Tafsiran tepat atas nilai nol sebagai informasi pembagi bersama</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan fokus nilai (<em>a</em>/<em>n</em>) = 0 pada fakta FPB(<em>a</em>, <em>n</em>) &gt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan hasil (<em>a</em>/<em>n</em>) = 0 untuk memicu pemfaktoran parsial atau penentuan keprimaan.</p>
  <h4>Poin bahasan</h4><ul><li>Jika 0 &lt; <em>a</em> &lt; <em>n</em> dan (<em>a</em>/<em>n</em>) = 0, maka <em>d</em> = FPB(<em>a</em>, <em>n</em>) adalah pembagi sejati dari <em>n</em>.</li><li>Dalam penyaringan calon prima, hasil 0 adalah bukti paling kuat bahwa <em>n</em> komposit.</li><li>Dalam analisis residu kuadratik, hasil 0 menuntut pemeriksaan lanjutan per pangkat prima.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Pembagi sejati</strong> <em>d</em> memenuhi 1 &lt; <em>d</em> &lt; <em>n</em> dan <em>d</em> | <em>n</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika algoritma Jacobi menemukan (<em>a</em>/<em>n</em>) = 0 dengan 0 &lt; <em>a</em> &lt; <em>n</em>, segera keluarkan <em>d</em> = FPB(<em>a</em>, <em>n</em>) sebagai faktor nontrivialnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (77/105) = 0, kita memperoleh pembagi sejati 7, sehingga 105 = 7 &middot; 15 langsung terurai dan 105 pasti komposit. Latihan: tentukan informasi yang didapat dari (15/35) = 0 dan (28/49) = 0.</p>
  <h4>Batas Cakupan</h4><p>Untuk <em>a</em> = 0, FPB(0, <em>n</em>) = <em>n</em> bukan pembagi sejati.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman FPB dari Bab 2B dengan penyaringan prima Bab 8. Sumber: Burton (2011) §9.4; Rosen (2011) §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa kasus <em>a</em> = 0 atau kelipatan <em>n</em> tidak membuktikan <em>n</em> komposit.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan bukti keprimaan dari kegagalan menemukan saksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih disiplin bahasa ilmiah dalam melaporkan hasil uji Euler-Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari klaim prematur tentang keprimaan suatu bilangan ganjil.</p>
  <h4>Poin bahasan</h4><ul><li>Menemukan 1 saksi Euler = bukti deduktif pasti bahwa <em>n</em> komposit.</li><li>Tidak menemukan saksi dalam <em>k</em> percobaan = bukti probabilistik bahwa <em>n</em> kemungkinan besar prima.</li><li>Batas atas kesalahan teoretis (1/2)<sup><em>k</em></sup> hanya berlaku untuk basis acak independen seragam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Ketidaksimetrian bukti</strong>: dalam uji probabilistik Solovay-Strassen, keluaran "komposit" 100% pasti, sedangkan keluaran "mungkin prima" membawa peluang salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sebutkan daftar atau jumlah basis <em>k</em> yang digunakan setiap kali melaporkan bilangan sebagai mungkin prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan <em>n</em> = 221 lolos basis <em>a</em> = 47; jika seseorang berhenti setelah satu basis dan menulis "221 prima", ia keliru karena 221 = 13 &middot; 17. Latihan: perbaiki tiga kalimat laporan uji primasitas yang terlalu mengklaim.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma bukti keprimaan deterministik seperti AKS atau ECPP (hanya disebut sekilas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan bahasa ilmiah pada Bab 15, Bab 16, dan Bab 18. Sumber: Burton (2011) §9.4; Rosen (2011) §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>k</em> basis berurutan (2, 3, 5, 7) selalu memberi jaminan acak independen yang sama dengan pemilihan acak seragam.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa tafsiran akhir sebelum menulis kesimpulan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 4 pertanyaan kendali mutu singkat untuk setiap soal simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit sendiri kesimpulannya menggunakan daftar periksa 4 langkah.</p>
  <h4>Poin bahasan</h4><ul><li>Apakah <em>n</em> sudah dipastikan positif dan ganjil?</li><li>Apakah nilai (<em>a</em>/<em>n</em>) sudah diverifikasi lewat dua jalur atau cek tanda?</li><li>Apakah status prima atau komposit <em>n</em> sudah diketahui?</li><li>Apakah kalimat kesimpulan tidak melebihi apa yang diizinkan nilai {&minus;1, 0, 1}?</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa ini mencegah kesalahan logika paling mahal dalam teori residu kuadratik komposit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jawab keempat butir dengan ya/tidak sebelum mengunci hasil evaluasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menerapkan daftar periksa pada klaim: "Karena (2/15) = 1 dan 2<sup>7</sup> &equiv; 8 (mod 15), maka 2 residu kuadratik mod 15 dan 15 prima" &rarr; gugur pada butir 3 dan 4! Latihan: audit dua klaim serupa mengenai <em>n</em> = 45 dan <em>n</em> = 65.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa khusus untuk ranah teori simbol Jacobi dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis konseptual sebelum beralih ke tabel (Bab 11) dan katalog kesalahan (Bab 12). Sumber: Burton (2011) §9.4; Rosen (2011) §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengambil kesimpulan tanpa mengecek butir status prima/komposit dari modulus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel Simbol Jacobi dan Pembacaan Polanya</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan, pemeriksaan integritas, dan pembacaan pola simetri serta periodisitas pada tabel nilai simbol Jacobi untuk modulus ganjil kecil.</p>
  <details>
  <summary><h3>A. Menyusun tabel Jacobi baris demi baris untuk n = 3 sampai 21</h3></summary>
  <p><strong>Catatan:</strong> Membangun tabel acuan akurat yang membedakan modulus prima dan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun baris tabel simbol Jacobi lengkap untuk modulus ganjil kecil secara sistematis.</p>
  <h4>Poin bahasan</h4><ul><li>Baris menyatakan modulus <em>n</em> ganjil; kolom menyatakan residu <em>a</em>.</li><li>Pengisian sel menggunakan sifat multiplikatif dari faktor prima kecil.</li><li>Penandaan khusus pada kolom/baris kuadrat sempurna seperti <em>n</em> = 9 dan <em>n</em> = 15.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Tabel Jacobi</strong> menampilkan fungsi (<em>a</em>/<em>n</em>) untuk rentang modulus ganjil <em>n</em> dan residu <em>a</em> &isin; {1, &hellip;, <em>N</em>}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi baris prima (3, 5, 7, 11, 13, 17, 19) terlebih dahulu, lalu bentuk baris komposit (9, 15, 21) dengan perkalian entri per kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kolom <em>a</em> = 2: <em>n</em> = 3 (&minus;1), 5 (&minus;1), 7 (1), 9 (1), 15 (1), 21 (&minus;1). Untuk kolom <em>a</em> = 5: <em>n</em> = 3 (&minus;1), 7 (&minus;1), 9 (1), 15 (0), 21 (1). Latihan: lengkapi baris <em>n</em> = 21 untuk <em>a</em> = 1 sampai 10.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk modulus kecil yang bisa diverifikasi manual; bukan tabel referensi raksasa.</p>
  <h4>Keterkaitan</h4><p>Memakai sifat multiplikatif Bab 3 dan sifat jumlah nol Bab 7E untuk verifikasi. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengisi baris komposit <em>n</em> = 9 dengan nilai (&minus;1) karena lupa faktor pangkat 2.</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan silang baris menggunakan jumlah nol dan simetri tanda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan invariants jumlah dan simetri (<em>n</em> &minus; <em>a</em> / <em>n</em>) = (&minus;1/<em>n</em>)(<em>a</em>/<em>n</em>) untuk mendeteksi salah tulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan satu kesalahan tanda di dalam baris tabel tanpa menghitung ulang semua sel.</p>
  <h4>Poin bahasan</h4><ul><li>Simetri cermin: jika <em>n</em> &equiv; 1 (mod 4) baris simetris; jika <em>n</em> &equiv; 3 (mod 4) baris antisimetris.</li><li>Jumlah seluruh sel dalam satu baris nonkuadrat selalu tepat 0.</li><li>Banyaknya entri 0 sama dengan <em>n</em> &minus; &phi;(<em>n</em>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Aturan antisimetri</strong> untuk <em>n</em> &equiv; 3 (mod 4): (<em>n</em> &minus; <em>a</em> / <em>n</em>) = &minus;(<em>a</em>/<em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit baris <em>n</em>: (1) hitung entri 0 harus sama dengan <em>n</em> &minus; &phi;(<em>n</em>); (2) cek simetri/antisimetri pasangan (<em>a</em>, <em>n</em> &minus; <em>a</em>); (3) jumlahkan seluruh entri baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 15 &equiv; 3 (mod 4), pasangan (2, 13): (2/15) = 1 dan (13/15) = &minus;1 (antisimetris!); jumlah total baris = 0; entri nol pada {3, 5, 6, 9, 10, 12, 15} berjumlah 7 = 15 &minus; 8. Latihan: temukan sel salah pada baris buatan untuk <em>n</em> = 21.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini menjamin konsistensi internal baris terhadap sifat karakter.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat Bab 3D dan Bab 7E secara operasional. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan uji jumlah nol pada baris <em>n</em> = 9 atau <em>n</em> = 25 yang seharusnya berjumlah &phi;(<em>n</em>).</p>
  </details>
  <details>
  <summary><h3>C. Periodisitas kolom (a/n) sebagai fungsi dari penyebut n</h3></summary>
  <p><strong>Catatan:</strong> Mengamati keteraturan nilai simbol Jacobi ke arah vertikal ketika pembilang <em>a</em> tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan periode vertikal (<em>a</em>/<em>n</em>) untuk <em>a</em> = 2, 3, 5, dan &minus;1.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk <em>a</em> = &minus;1: periodik modulo 4.</li><li>Untuk <em>a</em> = 2: periodik modulo 8.</li><li>Untuk <em>a</em> prima ganjil <em>q</em>: periodik modulo 4<em>q</em>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Akibat hukum resiprokusi Jacobi, untuk <em>a</em> tetap tak nol, nilai (<em>a</em>/<em>n</em>) sebagai fungsi dari bilangan ganjil <em>n</em> bersifat periodik dengan periode paling besar 4|<em>a</em>|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan periode <em>a</em> = <em>s</em><sup>2</sup><em>a</em><sub>0</sub> (bebas kuadrat): jika <em>a</em><sub>0</sub> &equiv; 1 (mod 4), periode cukup <em>a</em><sub>0</sub> (atau |<em>a</em><sub>0</sub>|); jika <em>a</em><sub>0</sub> &equiv; 2, 3 (mod 4), periode adalah 4|<em>a</em><sub>0</sub>|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>a</em> = 5 &equiv; 1 (mod 4), (5/<em>n</em>) periodik modulo 5: bernilai 1 untuk <em>n</em> &equiv; 1, 4 (mod 5) dan &minus;1 untuk <em>n</em> &equiv; 2, 3 (mod 5)! Misalnya (5/21) = (5/1) = 1. Untuk <em>a</em> = 3 &equiv; 3 (mod 4), periodik mod 12: +1 saat <em>n</em> &equiv; 1, 11 (mod 12) dan &minus;1 saat <em>n</em> &equiv; 5, 7 (mod 12). Latihan: tentukan aturan modulo untuk (7/<em>n</em>) dan (&minus;3/<em>n</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian umum teorema konduktor karakter kuadratik lapangan kuadratik.</p>
  <h4>Keterkaitan</h4><p>Sangat mempercepat pembacaan tabel maupun soal evaluasi cepat di Bab 13. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira periode vertikal (3/<em>n</em>) hanya modulo 3 tanpa menyertakan faktor 4.</p>
  </details>
  <details>
  <summary><h3>D. Membaca sel tabel untuk membedakan residu sejati vs pseudoresidu</h3></summary>
  <p><strong>Catatan:</strong> Menandai sel bernilai +1 pada baris komposit menjadi dua kategori: sejati dan palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi label pada setiap sel +1 di baris <em>n</em> = 15, 21, dan 35.</p>
  <h4>Poin bahasan</h4><ul><li>Residu sejati: sel bernilai +1 pada semua baris faktor prima penyusun <em>n</em>.</li><li>Pseudoresidu: sel bernilai +1 pada baris komposit namun &minus;1 pada sejumlah genap baris faktor prima.</li><li>Verifikasi visual langsung dengan membandingkan baris 3, 5, dan 15.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah sel (<em>a</em>/15) = +1 sejati &hArr; (<em>a</em>/3) = +1 <strong>dan</strong> (<em>a</em>/5) = +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sorot kolom <em>a</em> yang bernilai +1 di baris komposit <em>n</em>; periksa ke atas pada baris prima <em>p<sub>i</sub></em> pembaginya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kolom <em>a</em> = 1, 2, 4, 8 terhadap <em>n</em> = 15: di baris 3 dan 5, kolom 1 dan 4 bernilai (+1, +1) sehingga sejati; kolom 2 dan 8 bernilai (&minus;1, &minus;1) sehingga pseudoresidu. Latihan: tandai seluruh sel +1 pada baris <em>n</em> = 35 memakai baris 5 dan 7.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada modulus kecil yang faktor primanya sudah tampil di tabel.</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsep Bab 4B secara visual dan konkret. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa faktor eksponen ganjil/genap saat membandingkan baris 3 dengan baris 9.</p>
  </details>
  <details>
  <summary><h3>E. Pola kolom kuadrat sempurna dan kolom nol berulang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemunculan baris penuh nol atau plus satu pada kolom khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi isi seluruh kolom untuk <em>a</em> = 1, 4, 9, dan 16 tanpa menghitung satu per satu.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom <em>a</em> = 1 berisi +1 untuk seluruh <em>n</em> ganjil positif.</li><li>Kolom <em>a</em> = <em>k</em><sup>2</sup> berisi 0 saat FPB(<em>k</em>, <em>n</em>) &gt; 1 dan +1 selainnya.</li><li>Hubungan keteraturan periodik kolom 0 dengan kelipatan faktor prima <em>a</em>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk <em>a</em> = <em>k</em><sup>2</sup>, kolom hanya gagal bernilai +1 tepat pada baris <em>n</em> yang berbagi faktor prima dengan <em>k</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai sel 0 pada semua <em>n</em> kelipatan prima pembagi <em>k</em>, lalu isi seluruh sisa kolom dengan +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kolom <em>a</em> = 9 = 3<sup>2</sup>: seluruh baris ganjil bernilai +1 kecuali kelipatan 3 (<em>n</em> = 3, 9, 15, 21, &hellip;) yang bernilai 0. Latihan: deskripsikan pola kolom <em>a</em> = 25 dan <em>a</em> = 36.</p>
  <h4>Batas Cakupan</h4><p>Hanya pola kolom bilangan kuadrat sempurna.</p>
  <h4>Keterkaitan</h4><p>Membantu verifikasi cepat tabel Jacobi dan pencegahan kesalahan pada Bab 12. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom <em>a</em> = 9 dengan +1 pada baris <em>n</em> = 15 tanpa memeriksa FPB(9, 15) = 3.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan pembacaan tabel untuk pemecahan soal cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan periodisitas vertikal untuk menyelesaikan simbol Jacobi dengan pembilang kecil dan penyebut besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung (<em>a</em>/<em>n</em>) untuk <em>a</em> &isin; {&minus;1, 2, 3, 5, 7} dan <em>n</em> besar secara mental.</p>
  <h4>Poin bahasan</h4><ul><li>Kombinasi pemecahan pembilang kecil dengan aturan kongruensi penyebut.</li><li>Contoh aplikasi mental untuk <em>n</em> lima atau enam digit.</li><li>Perbandingan kecepatan terhadap algoritma Euclid-Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Mengingat pola periodik pembilang kecil menghindari langkah pembalikan berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi <em>n</em> modulo 4 (untuk &minus;1), modulo 8 (untuk 2), modulo 12 (untuk 3), modulo 5 (untuk 5), atau modulo 28 (untuk 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (10/100003): 10 = 2 &middot; 5. 100003 &equiv; 3 (mod 8) &rarr; (2/100003) = &minus;1; 100003 &equiv; 3 (mod 5) &rarr; (5/100003) = &minus;1; sehingga (10/100003) = (&minus;1)(&minus;1) = 1. Latihan: hitung mental (6/10007) dan (15/10009).</p>
  <h4>Batas Cakupan</h4><p>Hanya efisien bila faktor prima pembilang sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perangkat hitung dari Bab 5 menuju latihan intensif Bab 13. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Salah menghafal kelas residu modulo 5 atau modulo 12 untuk (5/<em>n</em>) dan (3/<em>n</em>).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Katalog Kesalahan Umum dalam Simbol Jacobi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan lima jenis kesalahan paling sering terjadi dalam teori dan perhitungan simbol Jacobi lengkap dengan contoh penyangkal dan prosedur koreksinya.</p>
  <details>
  <summary><h3>A. Kesalahan konvers: menganggap (a/n) = 1 membuktikan residu kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Membedah akar kekeliruan konvers serta cara memperbaiki argumen secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan memperbaiki klaim konvers keliru pada soal komposit.</p>
  <h4>Poin bahasan</h4><ul><li>Pemicu kesalahan: terbiasa dengan sifat dua arah simbol Legendre di Buku 17.</li><li>Bukti sanggahan standar: (2/15) = 1 dan (2/9) = 1.</li><li>Koreksi: selalu cek status prima <em>n</em> sebelum menyimpulkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan ini bersifat <strong>logis</strong>, bukan kesalahan hitung; nilai simbolnya benar, tetapi kesimpulannya tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila <em>n</em> tidak diketahui prima, tambahkan langkah wajib pemeriksaan faktor prima atau nyatakan bahwa (<em>a</em>/<em>n</em>) = 1 belum cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim salah: "Karena (3/35) = 1, ada <em>x</em> sehingga <em>x</em><sup>2</sup> &equiv; 3 (mod 35)." Perbaikan: "Karena 35 = 5 &middot; 7 komposit dan (3/5) = &minus;1, justru tidak ada solusi." Latihan: perbaiki klaim serupa untuk (2/25) = 1 dan (29/45) = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada kesalahan inferensi konvers.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali peringatan utama dari Bab 4 dan Bab 10. Sumber: Rosen (2011) §9.3; Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengulang contoh penyangkal tanpa memeriksa nilai Legendre per faktor prima.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan tanda pada pembalikan dan pencabutan faktor dua</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tiga kesalahan tanda paling sering pada algoritma Euclid-Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melokalisasi dan mengoreksi kesalahan tanda pada perhitungan berantai.</p>
  <h4>Poin bahasan</h4><ul><li>Keliru aturan mod 4: membalik tanda ketika hanya salah satu dari (<em>m</em>, <em>n</em>) yang &equiv; 3 (mod 4).</li><li>Keliru aturan mod 8: memakai residu mod 4 saat mengeluarkan faktor 2.</li><li>Lupa paritas pangkat 2: membalik tanda pada 2<sup>2</sup> atau 2<sup>4</sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan tanda tunggal membalik hasil akhir dari +1 menjadi &minus;1 atau sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tanda secara eksplisit di depan setiap langkah sebagai faktor (&minus;1)<sup><em>k</em></sup> dan periksa residu mod 4 atau mod 8 tepat sebelum mengubah tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (88/135): salah jika menulis 88 = 2<sup>3</sup> &middot; 11 lalu memakai 135 &equiv; 3 (mod 4) sebagai pembalik; yang benar adalah 135 &equiv; 7 (mod 8) sehingga (2/135) = +1 dan tanda tidak berubah! Latihan: cari letak satu kesalahan tanda pada derivasi buatan untuk (219/383).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada audit tanda manual.</p>
  <h4>Keterkaitan</h4><p>Melindungi akurasi algoritma Bab 5. Sumber: Rosen (2011) §9.3; Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tanda secara mental tanpa menuliskan sisa mod 4 atau mod 8 di sampingnya.</p>
  </details>
  <details>
  <summary><h3>C. Menerapkan rumus Jacobi pada penyebut genap, nol, atau negatif</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas domain klasik agar mahasiswa tidak melakukan evaluasi ilegal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak input di luar domain dan mencegah penggunaan aturan resiprokusi ilegal.</p>
  <h4>Poin bahasan</h4><ul><li>Penyebut genap seperti (3/8) atau (5/14) tidak memiliki definisi Jacobi klasik.</li><li>Penyebut nol atau negatif seperti (2/0) atau (3/&minus;7) berada di luar cakupan.</li><li>Pembilang masih boleh genap atau negatif selama penyebut ganjil positif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Memakai resiprokusi saat argumen bawah masih genap akan menghasilkan rumus tidak bermakna karena (<em>n</em>&minus;1)/2 bukan bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu jalankan uji validitas domain: pastikan penyebut &gt; 0 dan ganjil di awal dan sebelum tiap pembalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim salah: "(3/14) = &minus;(14/3)" adalah ilegal karena 14 genap. Sebaliknya, (14/3) = (2/3) = &minus;1 legal karena penyebut 3 ganjil positif. Latihan: pisahkan 6 ekspresi antara yang legal dan ilegal dalam Jacobi klasik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke simbol Kronecker (hanya menyebut batas domain).</p>
  <h4>Keterkaitan</h4><p>Mengacu langsung ke Bab 1B. Sumber: Rosen (2011) §9.3; Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan faktor 2 dari argumen bawah menggunakan aturan modulo 8 (yang hanya sah untuk argumen atas).</p>
  </details>
  <details>
  <summary><h3>D. Mencoret faktor kuadrat atau mengabaikan FPB lebih dari satu</h3></summary>
  <p><strong>Catatan:</strong> Menangani jebakan klasik pada (<em>a</em><sup>2</sup>/<em>n</em>) dan (<em>a</em>/<em>n</em>) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari penyederhanaan tergesa-gesa yang mengubah nilai 0 menjadi +1.</p>
  <h4>Poin bahasan</h4><ul><li>Salah mencoret (9/15) menjadi 1 karena menganggap 9 = 3<sup>2</sup>.</li><li>Salah mencoret (<em>s</em><sup>2</sup><em>a</em>/<em>n</em>) menjadi (<em>a</em>/<em>n</em>) tanpa cek FPB(<em>s</em>, <em>n</em>) = 1.</li><li>Salah mengartikan (<em>a</em>/<em>n</em>) = 0 sebagai bukti tidak adanya akar kuadrat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali suatu faktor kuadrat dibagi bersama dengan modulus, nilai simbol yang benar adalah <strong>0</strong>, bukan <strong>1</strong>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji FPB(<em>s</em>, <em>n</em>) = 1 wajib dicatat sebelum menulis (<em>s</em><sup>2</sup><em>a</em>/<em>n</em>) = (<em>a</em>/<em>n</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (28/75), kita boleh mencoret 2<sup>2</sup> dari 28 karena FPB(2, 75) = 1; tetapi pada (75/105), kita tidak boleh mencoret 5<sup>2</sup> dari 75 karena FPB(5, 105) = 5 &gt; 1 (hasilnya 0). Latihan: periksa keabsahan pencoretan kuadrat pada (36/45), (49/21), dan (25/33).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji kesalahan manipulasi kuadrat pada pembilang dan penyebut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Bab 2D dan Bab 3C. Sumber: Rosen (2011) §9.3; Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan (0/<em>n</em>) = 0 dengan (0/1) = 0 padahal (0/1) = 1.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung nilai simbol Jacobi dengan eksponensiasi kriteria Euler pada komposit</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan fatal memakai <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> untuk mencari nilai (<em>a</em>/<em>n</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa rumus kriteria Euler tidak boleh dipakai untuk mengevaluasi simbol Jacobi modulus komposit.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk <em>n</em> komposit, <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> sering kali bukan +1 maupun &minus;1.</li><li>Sekalipun hasilnya &plusmn;1, nilainya bisa berlawanan dengan nilai (<em>a</em>/<em>n</em>) yang benar.</li><li>Ketidaksesuaian justru dipakai untuk mendeteksi keprimaan (Bab 8), bukan menghitung Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Metode yang benar untuk menghitung (<em>a</em>/<em>n</em>) adalah algoritma Euclid-Jacobi (Bab 5) atau faktorisasi definisional (Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika seseorang menggunakan eksponensiasi modular untuk menghitung (<em>a</em>/<em>n</em>), wajib pastikan dulu bahwa <em>n</em> adalah bilangan prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (2/15): 2<sup>7</sup> mod 15 = 8 (bukan &plusmn;1), padahal (2/15) = 1. Pada (10/91): kebetulan cocok (&minus;1), namun pada (2/91): 2<sup>45</sup> mod 91 = 57. Latihan: tunjukkan satu contoh di mana <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; &minus;1 (mod <em>n</em>) tetapi (<em>a</em>/<em>n</em>) = +1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji Miller-Rabin atau Fermat tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menegaskan pemisahan peran dari Bab 8 dan Bab 9C. Sumber: Rosen (2011) §9.3; Burton (2011) §9.4; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; 1 (mod <em>n</em>), pasti (<em>a</em>/<em>n</em>) = 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan Terstruktur Menghitung Simbol Jacobi</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi paket latihan berjenjang untuk mengasah kecepatan dan ketepatan evaluasi simbol Jacobi melalui faktorisasi, hukum tambahan, periodisitas, dan algoritma Euclid-Jacobi.</p>
  <details>
  <summary><h3>A. Tingkat dasar: pembilang kecil dan modulus komposit dua faktor</h3></summary>
  <p><strong>Catatan:</strong> Latihan evaluasi cepat tanpa kesalahan pada pasangan dua dan tiga digit kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara tepat sepuluh soal simbol Jacobi tingkat dasar dengan dua metode.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan langsung definisi faktorisasi untuk <em>n</em> = 15, 21, 35, 45.</li><li>Penggunaan aturan hukum tambahan untuk pembilang &minus;1, 2, dan faktor kuadrat.</li><li>Verifikasi silang memakai algoritma Euclid-Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Standar akurasi tingkat dasar: 100% benar dalam identifikasi nilai {&minus;1, 0, 1} dan langkah tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap soal: (1) periksa validitas domain; (2) jalankan Euclid-Jacobi; (3) verifikasi lewat faktorisasi prima modulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpecahkan: (14/15) = (&minus;1/15) = &minus;1; (17/105) = (17/3)(17/5)(17/7) = (&minus;1)(&minus;1)(&minus;1) = &minus;1. Latihan: evaluasi (7/15), (11/15), (5/21), (10/21), (3/35), dan (29/45).</p>
  <h4>Batas Cakupan</h4><p>Belum melibatkan bilangan empat atau lima digit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Bab 2, Bab 3, dan Bab 5. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Terburu-buru menganggap bilangan kecil seperti 21 atau 35 sebagai prima.</p>
  </details>
  <details>
  <summary><h3>B. Tingkat menengah: modulus tiga digit dan pembilang komposit</h3></summary>
  <p><strong>Catatan:</strong> Latihan evaluasi berantai yang menggabungkan pencabutan faktor 2 berulang dan pembalikan mod 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan rantai lima sampai delapan langkah reduksi tanpa salah tanda.</p>
  <h4>Poin bahasan</h4><ul><li>Pengolahan pembilang genap berfaktor 2<sup><em>k</em></sup>.</li><li>Pengolahan pembilang ganjil komposit tanpa memfaktorkannya.</li><li>Penangkapan otomatis kasus bernilai nol.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap langkah wajib menyertakan catatan tanda eksplisit (<em>t</em> = +1 atau &minus;1) dan residu mod 4 atau mod 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun perhitungan dalam format tabel empat kolom: Langkah, Pasangan (<em>a</em>, <em>n</em>), Operasi, dan Tanda Akumulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpecahkan: (111/203). Balik (keduanya &equiv; 3 mod 4): &minus;(203/111) = &minus;(92/111). Keluarkan 2<sup>2</sup>: &minus;(23/111). Balik (keduanya &equiv; 3 mod 4): +(111/23) = (19/23). Balik (keduanya &equiv; 3 mod 4): &minus;(23/19) = &minus;(4/19) = &minus;1. Latihan: evaluasi (219/383), (88/135), (55/119), (23/143), dan (31/221).</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan kalkulator komputer untuk tiga digit.</p>
  <h4>Keterkaitan</h4><p>Memantapkan penguasaan algoritma Bab 5C. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa (4/19) = 1 tanpa harus membalik lagi ke (19/4).</p>
  </details>
  <details>
  <summary><h3>C. Tingkat lanjut: bilangan empat sampai lima digit</h3></summary>
  <p><strong>Catatan:</strong> Latihan ketahanan aritmetika modular pada kasus klasik buku teks teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pasangan besar seperti (1001/9907) dan (1236/20003) dengan rapi.</p>
  <h4>Poin bahasan</h4><ul><li>Pembagian bulat akurat saat mereduksi <em>n</em> mod <em>a</em>.</li><li>Pemisahan faktor 2 yang cepat pada sisa genap besar.</li><li>Pengendalian kesalahan tanda sepanjang rantai panjang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Contoh klasik dari Rosen (2011) dan Niven-Zuckerman-Montgomery (1991) dipakai sebagai tolok ukur keakuratan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa ulang hasil bagi <em>n</em> = <em>qa</em> + <em>r</em> dengan perkalian balik sebelum melanjutkan iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpecahkan: (1001/9907) = (9907/1001) = (898/1001). Keluarkan 2 (1001 &equiv; 1 mod 8): (449/1001). Balik (449 &equiv; 1 mod 4): (1001/449) = (103/449). Balik (449 &equiv; 1 mod 4): (449/103) = (37/103). Balik (37 &equiv; 1 mod 4): (103/37) = (29/37). Balik (29 &equiv; 1 mod 4): (37/29) = (8/29). Keluarkan 2<sup>3</sup> (29 &equiv; 5 mod 8): &minus;(1/29) = &minus;1. Latihan: evaluasi penuh (1236/20003) dan (331/997).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan aljabar; bukan lomba kecepatan kalkulator.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan penuh seluruh aturan Bab 5. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pengurangan sederhana saat menghitung sisa 9907 mod 1001 atau 1001 mod 449.</p>
  </details>
  <details>
  <summary><h3>D. Soal pembuktian sifat identitas berbasis simbol Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Latihan membuktikan identitas aljabar sederhana dan sifat periodisitas simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun bukti singkat yang sah menggunakan hukum multiplikatif dan resiprokusi.</p>
  <h4>Poin bahasan</h4><ul><li>Membuktikan (<em>n</em>&minus;1/<em>n</em>) = (&minus;1)<sup>(<em>n</em>&minus;1)/2</sup>.</li><li>Membuktikan (2/<em>n</em>) = 1 untuk <em>n</em> &equiv; &plusmn;1 (mod 8).</li><li>Membuktikan bahwa jika <em>n</em> &equiv; 3 (mod 4) dan FPB(<em>a</em>, <em>n</em>) = 1, maka salah satu dari <em>a</em> atau &minus;<em>a</em> bernilai Jacobi +1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap langkah pembuktian wajib mencantumkan syarat domain (ganjil positif, koprima) yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan struktur bukti langsung atau induksi atas jumlah faktor prima modulus <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh bukti: untuk (<em>n</em>&minus;1/<em>n</em>), gunakan periodisitas <em>n</em> &minus; 1 &equiv; &minus;1 (mod <em>n</em>) sehingga (<em>n</em>&minus;1/<em>n</em>) = (&minus;1/<em>n</em>) = (&minus;1)<sup>(<em>n</em>&minus;1)/2</sup>. Latihan: buktikan bahwa jika <em>a</em> ganjil &gt; 1 dan <em>n</em> &equiv; 1 (mod 4<em>a</em>), maka (<em>a</em>/<em>n</em>) = 1.</p>
  <h4>Batas Cakupan</h4><p>Bukan bukti teorema resiprokusi kuadratik penuh (cakupan Buku 19).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kemampuan deduktif bagi mahasiswa S1 matematika. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi bahwa <em>n</em> prima di dalam bukti sifat umum simbol Jacobi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan penentuan nilai parameter a atau n dari syarat Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Membalik masalah: menentukan kelas kongruensi <em>n</em> agar (<em>a</em>/<em>n</em>) = +1 atau &minus;1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan himpunan residu <em>n</em> modulo 4<em>a</em> dari target nilai simbol Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Penentuan kelas residu <em>n</em> untuk (3/<em>n</em>) = 1 dan (&minus;3/<em>n</em>) = 1.</li><li>Penentuan kelas residu <em>n</em> untuk (5/<em>n</em>) = &minus;1.</li><li>Penggabungan dua syarat sekaligus menggunakan Teorema Sisa Tiongkok.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hasil dinyatakan dalam himpunan kelas kongruensi ganjil modulo 4|<em>a</em>| atau KPK beberapa periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum resiprokusi Jacobi dengan memisahkan kasus <em>n</em> &equiv; 1, 3 (mod 4), lalu evaluasi nilai Legendre (<em>n</em>/<em>q</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (3/<em>n</em>) = 1: jika <em>n</em> &equiv; 1 (mod 4), butuh (<em>n</em>/3) = 1 &rarr; <em>n</em> &equiv; 1 (mod 12); jika <em>n</em> &equiv; 3 (mod 4), butuh (<em>n</em>/3) = &minus;1 &rarr; <em>n</em> &equiv; 11 (mod 12). Jadi <em>n</em> &equiv; 1, 11 (mod 12). Latihan: tentukan semua kelas <em>n</em> ganjil sehingga (5/<em>n</em>) = 1 sekaligus (2/<em>n</em>) = &minus;1.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke hukum resiprokusi kubik atau bikudratik.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan pola periodisitas Bab 11C pada pemecahan masalah. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuang kelas residu genap ketika menggabungkan kongruensi dengan CRT.</p>
  </details>
  <details>
  <summary><h3>F. Audit mandiri dan kunci verifikasi dua arah</h3></summary>
  <p><strong>Catatan:</strong> Melatih kebiasaan verifikasi silang agar tidak ada kesalahan hitung terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi seluruh jawaban latihan Bab 13 dengan konsistensi sifat aljabar.</p>
  <h4>Poin bahasan</h4><ul><li>Pengecekan ulang tanda menggunakan sifat (<em>ab</em>/<em>n</em>) = (<em>a</em>/<em>n</em>)(<em>b</em>/<em>n</em>).</li><li>Pengecekan ulang untuk pasangan modulus kecil memakai faktorisasi definisional.</li><li>Pemeriksaan ulang batas residu dan koprimalitas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua perhitungan independen (faktorisasi vs resiprokusi atau pemecahan faktor vs langsung) wajib menghasilkan nilai identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kedua metode berbeda tanda, cari baris langkah pertama di mana modulo 4, modulo 8, atau pembagian bulat dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji silang (101/323) = 1: faktorisasi 323 = 17 &middot; 19 memberi (101/17) = (16/17) = 1 dan (101/19) = (6/19) = (2/19)(3/19) = (&minus;1)(&minus;(1/3)) = 1, sehingga produk = 1. Latihan: uji silang (23/143) = 1 dengan faktorisasi 143 = 11 &middot; 13.</p>
  <h4>Batas Cakupan</h4><p>Prosedur verifikasi manual untuk mahasiswa.</p>
  <h4>Keterkaitan</h4><p>Menutup paket latihan hitung murni menuju latihan penyaringan di Bab 14. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3.</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil antara tanpa menguji ulang pembagian bulat saat terjadi perbedaan tanda.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan Penyaringan Bilangan dan Kongruensi Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan simbol Jacobi pada dua tugas penyaringan praktis: menolak kongruensi kuadratik yang tidak terpecahkan dan menolak bilangan ganjil komposit.</p>
  <details>
  <summary><h3>A. Menyaring kongruensi x^2 = a (mod n) tanpa solusi</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengidentifikasi kongruensi yang langsung gugur oleh nilai (<em>a</em>/<em>n</em>) = &minus;1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyeleksi secara cepat himpunan kongruensi mana yang pasti tidak memiliki solusi.</p>
  <h4>Poin bahasan</h4><ul><li>Evaluasi simbol Jacobi pada tiap kongruensi.</li><li>Penolakan langsung untuk hasil &minus;1.</li><li>Penandaan "perlu cek lanjutan" untuk hasil +1 dan 0.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ingat prinsip asimetri Bab 10: gugur pasti hanya pada hasil &minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan kongruensi ke tiga keranjang: Pasti Tidak Ada Solusi (<em>J</em> = &minus;1), Perlu Cek Faktor Prima (<em>J</em> = +1), dan Perlu Cek Valusi (<em>J</em> = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 105: <em>x</em><sup>2</sup> &equiv; 17 (<em>J</em> = &minus;1 &rarr; gugur), <em>x</em><sup>2</sup> &equiv; 77 (<em>J</em> = 0 &rarr; cek FPB 7), <em>x</em><sup>2</sup> &equiv; 4 (<em>J</em> = +1 &rarr; cek mod 3, 5, 7 &rarr; ada solusi). Latihan: pilah lima kongruensi mod 143 untuk <em>a</em> = 3, 10, 11, 23, 30.</p>
  <h4>Batas Cakupan</h4><p>Hanya sampai tahap klasifikasi penyaringan; tidak menyelesaikan akar kuadrat besar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan peta keputusan Bab 4F. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3; Burton (2011) §9.4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kasus <em>J</em> = +1 pada modulus komposit ke keranjang "pasti ada solusi".</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi residu palsu melalui faktorisasi parsial</h3></summary>
  <p><strong>Catatan:</strong> Latihan membedakan residu sejati dari pseudoresidu ketika <em>J</em> = +1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan non-solvabilitas kongruensi dengan (<em>a</em>/<em>n</em>) = +1 memakai satu faktor prima ganjil.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan faktor prima <em>p</em> | <em>n</em> untuk menguji (<em>a</em>/<em>p</em>).</li><li>Satu nilai (<em>a</em>/<em>p</em>) = &minus;1 cukup menggugurkan seluruh kongruensi mod <em>n</em>.</li><li>Jika seluruh (<em>a</em>/<em>p<sub>i</sub></em>) = +1, kongruensi terpecahkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk <em>n</em> = <em>p</em><sub>1</sub><sup><em>e</em><sub>1</sub></sup> &hellip; <em>p<sub>k</sub></em><sup><em>e<sub>k</sub></em></sup> ganjil dan FPB(<em>a</em>, <em>n</em>) = 1, solusi ada &hArr; &forall;<em>i</em>, (<em>a</em>/<em>p<sub>i</sub></em>) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji simbol Legendre per faktor prima dari yang terkecil agar penolakan terjadi secepat mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>x</em><sup>2</sup> &equiv; 31 (mod 221): (31/221) = 1, tetapi untuk <em>p</em> = 13, (31/13) = (5/13) = (13/5) = (3/5) = &minus;1, maka tidak ada solusi! Latihan: uji apakah <em>x</em><sup>2</sup> &equiv; 23 (mod 143) dan <em>x</em><sup>2</sup> &equiv; 101 (mod 323) memiliki solusi.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada modulus yang faktor primanya diberikan atau mudah ditemukan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4D ke skenario latihan penuh. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3; Burton (2011) §9.4.</p>
  <h4>Kesalahan umum</h4><p>Berhenti mengecek setelah faktor pertama menghasilkan +1 tanpa memeriksa faktor prima sisanya.</p>
  </details>
  <details>
  <summary><h3>C. Mencari saksi Euler untuk bilangan komposit ganjil kecil</h3></summary>
  <p><strong>Catatan:</strong> Latihan menemukan basis <em>a</em> yang membuktikan kompositeness <em>n</em> melalui uji Euler-Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedua ruas kriteria Euler-Jacobi menggunakan eksponensiasi modular biner.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung <em>L</em> = <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> dengan pemangkatan biner.</li><li>Hitung <em>J</em> = (<em>a</em>/<em>n</em>) mod <em>n</em> dengan Euclid-Jacobi.</li><li>Bandingkan <em>L</em> dan <em>J</em>: ketidaksesuaian membuktikan <em>n</em> komposit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Basis <em>a</em> dengan FPB(<em>a</em>, <em>n</em>) = 1 disebut saksi Euler jika <em>L</em> &ne; <em>J</em> (mod <em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari basis kecil <em>a</em> = 2; jika kebetulan pembohong Euler, naikkan ke <em>a</em> = 3, 5, atau 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 45: dengan <em>a</em> = 2, 2<sup>22</sup> mod 45 = 34, sementara (2/45) = (2/5) = &minus;1 &equiv; 44 (mod 45). Karena 34 &ne; 44, <em>a</em> = 2 adalah saksi Euler bagi 45. Latihan: temukan saksi Euler terkecil untuk <em>n</em> = 65, 91, dan 221.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengacakan kriptografis untuk pemilihan basis <em>a</em>.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan teori Bab 8A dan Bab 8B. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3; Burton (2011) §9.4.</p>
  <h4>Kesalahan umum</h4><p>Salah membandingkan nilai <em>J</em> = &minus;1 secara harfiah terhadap <em>n</em> &minus; 1 tanpa reduksi mod <em>n</em>.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi pembohong Euler yang menyelinap</h3></summary>
  <p><strong>Catatan:</strong> Latihan khusus memeriksa kasus <em>n</em> komposit yang justru lolos kriteria Euler-Jacobi untuk basis tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi pasangan pseudoprima Euler-Jacobi tanpa salah menilai <em>n</em> sebagai prima.</p>
  <h4>Poin bahasan</h4><ul><li>Verifikasi contoh terkenal: (<em>n</em> = 65, <em>a</em> = 8), (<em>n</em> = 91, <em>a</em> = 10), (<em>n</em> = 221, <em>a</em> = 47).</li><li>Periksa bahwa pasangan tersebut lolos uji Euler-Jacobi padahal <em>n</em> jelas komposit.</li><li>Temukan basis kedua yang berhasil membongkar ke-komposit-annya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keberhasilan satu basis pembohong tidak mengurangi daya saring multi-basis karena |<em>E</em>(<em>n</em>)| &le; &phi;(<em>n</em>)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pasangan (<em>n</em>, <em>a</em>) pembohong, hitung <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em> dan (<em>a</em>/<em>n</em>) lalu buktikan kesamaannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 91 = 7 &middot; 13 dengan <em>a</em> = 10: 10<sup>45</sup> &equiv; &minus;1 (mod 91) dan (10/91) = &minus;1 (lolos!). Namun dengan <em>a</em> = 2, 2<sup>45</sup> &equiv; 57 (mod 91) sementara (2/91) = &minus;1 (tertangkap komposit!). Latihan: buktikan <em>a</em> = 14 adalah pembohong Euler untuk <em>n</em> = 65, lalu tangkap dengan <em>a</em> = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke tabel pseudoprima absolut untuk basis sangat besar.</p>
  <h4>Keterkaitan</h4><p>Melatih kejelian terhadap batas metode Bab 8. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3; Burton (2011) §9.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira pasangan yang lolos uji Euler-Jacobi tidak mungkin lolos uji Fermat.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan efisiensi pra-saring pembagian vs uji Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan pembagian percobaan cukup dan kapan uji Euler-Jacobi lebih hemat langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi penyaringan berurutan yang tepat sesuai ukuran kandidat.</p>
  <h4>Poin bahasan</h4><ul><li>Pembagian percobaan oleh 3, 5, 7, 11 langsung menangkap sebagian besar bilangan ganjil acak.</li><li>Uji Euler-Jacobi mengambil alih bagi kandidat yang tidak punya faktor prima kecil.</li><li>Sintesis alur hibrida dua tahap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan ganjil acak besar, lebih dari 70% gugur hanya oleh pembagi prima di bawah 100.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proporsi bilangan ganjil yang bebas dari pembagi 3, 5, 7: (2/3)(4/5)(6/7) = 48/105 &approx; 45,7%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 105 bilangan ganjil berurutan, 57 langsung gugur oleh 3, 5, atau 7, menyisakan hanya 48 kandidat untuk uji Euler-Jacobi. Latihan: hitung sisa proporsi jika pra-saring diperluas hingga prima 11 dan 13.</p>
  <h4>Batas Cakupan</h4><p>Hanya perhitungan peluang dasar di teori bilangan elementer.</p>
  <h4>Keterkaitan</h4><p>Menjembatani latihan Bab 14 ke penaksiran efektivitas di Bab 16. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3; Burton (2011) §9.4.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan uji Euler-Jacobi pada bilangan kelipatan 3 atau 5 seperti 95 atau 135.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal Cerita Penyaringan Bilangan Besar Secara Manual</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan skenario kontekstual mengenai penyaringan kandidat bilangan ganjil besar, analisis penolakan saksi Euler, dan kehati-hatian pelaporan.</p>
  <details>
  <summary><h3>A. Skenario seleksi kunci matematis: menyaring lima kandidat lima digit</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan uji Euler-Jacobi dalam konteks memilih bilangan kandidat prima secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan dan mengeksekusi penyaringan berurutan terhadap sekumpulan bilangan ganjil.</p>
  <h4>Poin bahasan</h4><ul><li>Pra-saring keterbagian oleh 3, 5, 7, 11 (jumlah digit, digit akhir, aturan selang-seling).</li><li>Uji Euler-Jacobi basis 2 pada kandidat tersisa.</li><li>Pelaporan status dengan label ilmiah yang akurat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skenario ini bersifat edukatif teori bilangan, bukan panduan merancang sistem kriptografi produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan keterbagian cepat sebelum masuk ke pemangkatan biner modular dan evaluasi Jacobi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat ilustrasi: 10005 (habis dibagi 3 dan 5), 10007 (lolos pra-saring kecil; cek 2<sup>5003</sup> mod 10007 dan (2/10007) = 1), 10009 (lolos pra-saring kecil; (2/10009) = 1). Latihan: lakukan pra-saring aturan digit pada {12345, 12347, 12349, 12353, 12359}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan kunci RSA nyata atau proteksi serangan saluran samping.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 8 dan Bab 14 ke konteks masalah nyata. Sumber: Rosen (2011) §6.2 &amp; §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pra-saring aturan jumlah digit habis dibagi 3 untuk 12345.</p>
  </details>
  <details>
  <summary><h3>B. Skenario audit klaim: menguji bilangan Carmichael klasik</h3></summary>
  <p><strong>Catatan:</strong> Membongkar klaim keliru sebuah program sederhana yang hanya memakai uji Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendemonstrasikan kegagalan uji Fermat dan keberhasilan uji Euler-Jacobi pada <em>n</em> = 561.</p>
  <h4>Poin bahasan</h4><ul><li>Menunjukkan <em>a</em><sup>560</sup> &equiv; 1 (mod 561) untuk FPB(<em>a</em>, 561) = 1.</li><li>Mencari basis saksi Euler yang menggugurkan 561.</li><li>Menulis laporan audit singkat yang berbasis bukti perhitungan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kasus <em>n</em> = 561 adalah demonstrasi standar mengapa uji Fermat murni tidak memadai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung FPB(<em>a</em>, 561), nilai <em>a</em><sup>280</sup> mod 561, dan nilai (<em>a</em>/561) secara berdampingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Basis <em>a</em> = 2 dan <em>a</em> = 50 kebetulan sama-sama pembohong Euler bagi 561 (keduanya memberi 1 &equiv; 1). Namun karena |<em>E</em>(561)| = 80 dari 320, tiga perempat basis acak langsung menangkap 561 sebagai komposit. Latihan: sajikan satu saksi Euler untuk <em>n</em> = 561 (selain kelipatan 3, 11, 17).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke bilangan Carmichael ratusan digit.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8D secara langsung. Sumber: Rosen (2011) §6.2 &amp; §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Mengira karena dua basis berturut-turut menjadi pembohong bagi 561, maka uji Euler-Jacobi juga gagal.</p>
  </details>
  <details>
  <summary><h3>C. Skenario kongruensi bersyarat dalam masalah penomoran modular</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal cerita pencarian kode atau residu yang melibatkan solvabilitas kuadratik mod komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan masalah penjadwalan/kode modular ke dalam kongruensi <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>).</p>
  <h4>Poin bahasan</h4><ul><li>Penerjemahan pernyataan verbal ke model kongruensi kuadratik.</li><li>Penyaringan cepat menggunakan simbol Jacobi.</li><li>Verifikasi akar bila mungkin ada solusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model matematis hanya berlaku bila semua variabel berada pada sistem residu modulo <em>n</em> ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk kongruensi <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>), hitung (<em>a</em>/<em>n</em>), dan ambil keputusan sesuai Bab 4F.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem pengkodean checksum mensyaratkan bilangan <em>x</em> sehingga <em>x</em><sup>2</sup> &equiv; 17 (mod 105). Karena (17/105) = &minus;1, kita langsung dapat memastikan arsitektur checksum tersebut mustahil memiliki kunci <em>x</em> yang valid. Latihan: modelkan kasus serupa untuk <em>x</em><sup>2</sup> &equiv; 88 (mod 135).</p>
  <h4>Batas Cakupan</h4><p>Hanya aplikasi aritmetika modular ilustratif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10B pada konteks pemodelan. Sumber: Rosen (2011) §6.2 &amp; §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem valid jika nilai target memberikan simbol Jacobi +1 tanpa menguji faktor primanya.</p>
  </details>
  <details>
  <summary><h3>D. Skenario verifikasi klaim rekan: mendeteksi kekeliruan residu palsu</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan tinjauan sejawat terhadap laporan perhitungan simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca langkah perhitungan orang lain, menemukan kesalahan konseptual, dan merumuskan koreksinya.</p>
  <h4>Poin bahasan</h4><ul><li>Memeriksa keabsahan domain dan tanda di tiap baris.</li><li>Memeriksa konsistensi antara nilai Jacobi dan klaim residu.</li><li>Memberikan umpan balik yang ringkas dan berdasar rumus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Audit perhitungan mengutamakan identifikasi baris pertama terjadinya kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan audit ke dua bagian: (1) kebenaran nilai numerik Jacobi; (2) kebenaran kesimpulan logis.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekam jejak rekan: menghitung (19/45) = 1 (benar) dan (29/45) = 1 (benar), lalu menyatakan keduanya punya akar kuadrat mod 45. Audit: 19 memang residu sejati (8<sup>2</sup> = 64 &equiv; 19 mod 45), namun 29 adalah residu palsu karena (29/3) = &minus;1. Latihan: audit laporan yang mengklaim (2/15) = 1 dan (7/15) = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan teori bilangan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 10 dan Bab 12. Sumber: Rosen (2011) §6.2 &amp; §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Menolak seluruh perhitungan rekan hanya karena kesimpulan akhirnya keliru.</p>
  </details>
  <details>
  <summary><h3>E. Skenario perbandingan sumber daya uji tunggal vs ganda</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertukaran praktis antara jumlah basis uji dan batas peluang salah pada penyaringan manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jumlah basis <em>k</em> yang sesuai dengan tingkat risiko kesalahan yang ditoleransi.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap tambahan 1 basis independen memangkas batas atas peluang komposit lolos paling sedikit separuh.</li><li>Contoh target peluang salah di bawah 1/1000 membutuhkan minimal <em>k</em> = 10 basis independen.</li><li>Batas efisiensi waktu hitung manual dibanding manfaat keamanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas atas deterministik Solovay-Strassen adalah <em>p</em><sub>salah</sub> &le; (1/2)<sup><em>k</em></sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan (1/2)<sup><em>k</em></sup> &lt; &epsilon; sehingga <em>k</em> &gt; log<sub>2</sub>(1/&epsilon;).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk &epsilon; = 0,01 (peluang salah &lt; 1%), dibutuhkan <em>k</em> &ge; 7 basis karena 2<sup>7</sup> = 128 &gt; 100. Untuk &epsilon; = 0,001, dibutuhkan <em>k</em> &ge; 10 basis. Latihan: hitung <em>k</em> minimum untuk &epsilon; = 10<sup>&minus;6</sup>.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan batas terburuk 1/2; batas rata-rata dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke analisis efektivitas Bab 16. Sumber: Rosen (2011) §6.2 &amp; §9.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus (1/2)<sup><em>k</em></sup> untuk basis yang sengaja dipilih berkelipatan atau tidak independen.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir Efektivitas Penyaringan Secara Kuantitatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji ukuran efektivitas simbol Jacobi dalam dua ranah: probabilitas penolakan pada kongruensi kuadratik dan batas kesalahan pada uji Euler-Jacobi.</p>
  <details>
  <summary><h3>A. Peluang penyaringan langsung pada kongruensi kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase nonresidu yang langsung tertangkap oleh (<em>a</em>/<em>n</em>) = &minus;1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung proporsi nonresidu yang lolos (menjadi pseudoresidu) untuk sembarang <em>n</em> ganjil.</p>
  <h4>Poin bahasan</h4><ul><li>Total unit: &phi;(<em>n</em>); residu sejati: &phi;(<em>n</em>)/2<sup><em>k</em></sup>; nonresidu sejati: &phi;(<em>n</em>)(1 &minus; 1/2<sup><em>k</em></sup>).</li><li>Nonresidu yang tertangkap oleh <em>J</em> = &minus;1: &phi;(<em>n</em>)/2 (untuk <em>n</em> bukan kuadrat sempurna).</li><li>Persentase nonresidu yang berhasil ditolak: 1 / (2 &minus; 2<sup>1&minus;<em>k</em></sup>).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Daya tangkap nonresidu</strong> mengukur proporsi dari seluruh nonresidu kuadratik unit yang menghasilkan (<em>a</em>/<em>n</em>) = &minus;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi <em>k</em> = &omega;(<em>n</em>): untuk <em>k</em> = 1 (prima), daya tangkap 100%; untuk <em>k</em> = 2, daya tangkap 2/3 (66,7%); untuk <em>k</em> = 3, daya tangkap 4/7 (57,1%); limit <em>k</em> &rarr; &infin; adalah 50%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 15 (<em>k</em> = 2): ada 6 nonresidu unit; 4 di antaranya bernilai &minus;1 dan 2 bernilai +1 (pseudoresidu). Jadi tepat 4/6 = 66,7% langsung gugur! Latihan: hitung daya tangkap untuk <em>n</em> = 105 (<em>k</em> = 3) dan <em>n</em> = 21 (<em>k</em> = 2).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur unit dengan FPB(<em>a</em>, <em>n</em>) = 1 dan <em>n</em> bukan kuadrat sempurna.</p>
  <h4>Keterkaitan</h4><p>Memperdalam hitungan kardinalitas Bab 4C dan Bab 7C. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya tangkap nonresidu membaik saat faktor prima <em>n</em> makin banyak (kenyataannya menurun menuju 50%).</p>
  </details>
  <details>
  <summary><h3>B. Kasus khusus penurunan efektivitas pada modulus kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa simbol Jacobi gagal total menolak nonresidu bila <em>n</em> = <em>m</em><sup>2</sup>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya tangkap 0% untuk <em>n</em> = <em>m</em><sup>2</sup> dan mengusulkan tindakan pencegahan.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk <em>n</em> = <em>m</em><sup>2</sup> ganjil, tidak ada satu pun unit yang bernilai &minus;1.</li><li>Seluruh nonresidu kuadratik unit menyamar sebagai pseudoresidu.</li><li>Tindakan pencegahan: cek dulu apakah <em>n</em> kuadrat sempurna sebelum menyaring.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Daya tangkap 0%</strong> menandakan simbol Jacobi kehilangan seluruh daya tolak nonresidu pada modulus kuadrat sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <em>m</em> = &lfloor;&radic;<em>n</em>&rfloor;; jika <em>m</em><sup>2</sup> = <em>n</em>, segera berhenti menggunakan (<em>a</em>/<em>n</em>) dan evaluasi (<em>a</em>/<em>m</em>) saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 9: nonresidu unit adalah {2, 5, 7, 8}, semuanya memberi (<em>a</em>/9) = +1 sehingga 0% tertangkap. Namun begitu beralih ke <em>m</em> = 3, (2/3) = &minus;1 langsung menangkapnya. Latihan: evaluasi persentase tertangkap untuk <em>n</em> = 25 dan <em>n</em> = 49.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik mencari akar ke-<em>r</em> bilangan sangat besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peringatan Bab 6C dengan angka efektivitas. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus daya tangkap 1/(2 &minus; 2<sup>1&minus;<em>k</em></sup>) tanpa memeriksa syarat bukan kuadrat sempurna.</p>
  </details>
  <details>
  <summary><h3>C. Batas kesalahan terburuk pada uji Euler-Jacobi berulang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan batas atas kesalahan terburuk (1/2)<sup><em>k</em></sup> dengan performa aktual pada bilangan komposit kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan batas teoretis terburuk (<em>worst-case</em>) dari rasio aktual |<em>E</em>(<em>n</em>)|/&phi;(<em>n</em>).</p>
  <h4>Poin bahasan</h4><ul><li>Batas teoretis terburuk: |<em>E</em>(<em>n</em>)|/&phi;(<em>n</em>) &le; 1/2 untuk semua <em>n</em> ganjil komposit.</li><li>Realitas empiris pada komposit kecil: rasio sering jauh di bawah 1/2 (misal 1/4, 1/6, 1/12, 1/24).</li><li>Pengulangan <em>k</em> putaran menekan batas atas secara eksponensial menjadi 2<sup>&minus;<em>k</em></sup>.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Rasio pembohong aktual</strong> didefinisikan sebagai &rho;(<em>n</em>) = |<em>E</em>(<em>n</em>)| / &phi;(<em>n</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung &rho;(<em>n</em>) dengan mendata seluruh unit <em>a</em> yang lolos uji Euler-Jacobi, lalu bandingkan dengan 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari verifikasi numerik: &rho;(9) = 2/6 = 0,333; &rho;(15) = 2/8 = 0,250; &rho;(21) = 2/12 = 0,167; &rho;(35) = 2/24 = 0,083; &rho;(65) = 8/48 = 0,167; &rho;(221) = 8/192 = 0,042; &rho;(561) = 80/320 = 0,250. Semua jauh di bawah 0,5! Latihan: hitung rasio komposit untuk 10 basis independen pada <em>n</em> = 91 (&rho; = 0,25) dibandingkan batas terburuk 0,5.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak terbatas pada bilangan kecil; tidak membahas teorema distribusi asimtotik Erd&odblac;s-Pomerance secara teknis.</p>
  <h4>Keterkaitan</h4><p>Memperkaya intuisi di balik teorema batas 1/2 Bab 8C. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa rasio 1/2 sering tercapai untuk bilangan komposit biasa.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa peluang kesalahan sesungguhnya lebih kecil untuk bilangan acak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara intuitif perbedaan peluang bersyarat <em>P</em>(komposit | lolos <em>k</em> uji) vs <em>P</em>(lolos <em>k</em> uji | komposit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kekeliruan dasar dalam membaca probabilitas bersyarat pada uji primasitas.</p>
  <h4>Poin bahasan</h4><ul><li>Peluang awal (<em>prior</em>) bilangan ganjil acak berukuran <em>N</em> menjadi prima sekitar 2 / ln(<em>N</em>) menurut Teorema Bilangan Prima.</li><li>Peran Teorema Bayes untuk memperkirakan peluang benar-benar prima setelah lolos <em>k</em> uji.</li><li>Kebanyakan komposit memiliki rasio pembohong sangat kecil, jauh di bawah 1/2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan umum statistik: menyamakan <em>P</em>(lolos | komposit) &le; 2<sup>&minus;<em>k</em></sup> dengan <em>P</em>(komposit | lolos) &le; 2<sup>&minus;<em>k</em></sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Bayes sederhana dengan peluang prior <em>p</em><sub>0</sub> &approx; 2 / ln(<em>N</em>) dan batas konservatif <em>q</em> = 2<sup>&minus;<em>k</em></sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila <em>p</em><sub>0</sub> = 0,01 (1 dari 100 kandidat prima) dan <em>k</em> = 7 (<em>q</em> &approx; 1/128), maka rasio posterior komposit masih cukup signifikan: sekitar (0,99/128) / (0,01 + 0,99/128) &approx; 43,6%! Dengan <em>k</em> = 15, peluang salah turun drastis ke sekitar 0,3%. Latihan: hitung peluang posterior untuk <em>p</em><sub>0</sub> = 0,05 dan <em>k</em> = 10.</p>
  <h4>Batas Cakupan</h4><p>Hanya ilustrasi konsep Bayes dasar; tidak membahas batas eksak Damg&aring;rd-Landrock-Pomerance.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan ketajaman analisis Bab 15E. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan setelah 7 putaran bahwa peluang bilangan tersebut komposit pasti kurang dari 1% tanpa memperhitungkan <em>prior</em>.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan biaya hitung dan akurasi penyaringan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum matriks keputusan kapan menambah putaran uji dibanding beralih ke metode deterministik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan batas pragmatis penggunaan uji berbasis simbol Jacobi.</p>
  <h4>Poin bahasan</h4><ul><li>Tambahan biaya hitung linier terhadap <em>k</em>.</li><li>Penurunan peluang salah eksponensial terhadap <em>k</em>.</li><li>Transisi alami menuju topik perbandingan uji prima di Bab 17.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva biaya-akurasi bersifat sangat menguntungkan pada rentang <em>k</em> kecil hingga sedang karena biaya tumbuh linier sementara galat turun eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan ambang <em>k</em> dengan membandingkan biaya evaluasi satu putaran <em>O</em>((log <em>n</em>)<sup>3</sup>) terhadap toleransi risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggandakan <em>k</em> dari 10 menjadi 20 hanya menggandakan waktu hitung, namun menekan batas peluang salah dari &approx; 10<sup>&minus;3</sup> menjadi &approx; 10<sup>&minus;6</sup>. Latihan: berapa kali lipat pengurangan batas atas peluang salah ketika <em>k</em> dinaikkan dari 8 ke 16?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi arsitektur CPU/GPU.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis kuantitatif sebelum Bab 17. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §9.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah 10 putaran uji meningkatkan waktu hitung secara eksponensial.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Simbol Jacobi dan Posisinya dalam Uji Prima Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan kriteria Euler-Jacobi (Solovay-Strassen) secara historis dan teoretis di antara uji Fermat, uji kuat Miller-Rabin, dan uji deterministik modern sebagai batas akhir cakupan buku.</p>
  <details>
  <summary><h3>A. Uji Fermat versus uji Euler-Jacobi (Solovay-Strassen)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan struktural antara uji berbasis teorema kecil Fermat dan uji berbasis simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kelemahan fatal uji Fermat dengan jaminan subgrup uji Solovay-Strassen.</p>
  <h4>Poin bahasan</h4><ul><li>Uji Fermat gagal penuh pada bilangan Carmichael.</li><li>Uji Solovay-Strassen (1977) menambahkan syarat tanda Jacobi sehingga tidak ada bilangan komposit absolut yang lolos semua basis.</li><li>Dampak sejarah: membuktikan secara praktis bahwa pembangkitan prima besar mungkin dilakukan dalam waktu polinomial acak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Makalah rujukan primer: Solovay &amp; Strassen (1977), <em>A fast Monte-Carlo test for primality</em>, SIAM Journal on Computing, 6(1): 84&ndash;85.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kondisi penerimaan: Fermat memeriksa <em>a</em><sup><em>n</em>&minus;1</sup> &equiv; 1 (mod <em>n</em>); Solovay-Strassen memeriksa <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> &equiv; (<em>a</em>/<em>n</em>) (mod <em>n</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 561, seluruh 320 unit adalah pembohong Fermat (100% gagal), sementara hanya 80 unit (25%) yang menjadi pembohong Euler-Jacobi. Latihan: jelaskan mengapa setiap pembohong Euler-Jacobi otomatis menjadi pembohong Fermat.</p>
  <h4>Batas Cakupan</h4><p>Hanya kajian teoretis dan sejarah; rekayasa algoritma kompleksitas komputasi berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil Bab 8 dan Bab 16 ke peta sejarah teori bilangan. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §6.2 &amp; §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uji Solovay-Strassen dan uji Fermat memiliki batas kesalahan yang sama untuk bilangan Carmichael.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan teoretis terhadap uji kuat Miller-Rabin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa Miller-Rabin menggantikan Solovay-Strassen dalam praktik komputasi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan batas atas rasio pembohong 1/2 (Solovay-Strassen) versus 1/4 (Miller-Rabin).</p>
  <h4>Poin bahasan</h4><ul><li>Setiap pseudoprima kuat basis <em>a</em> otomatis merupakan pseudoprima Euler-Jacobi basis <em>a</em>.</li><li>Batas pembohong Miller-Rabin adalah paling banyak &phi;(<em>n</em>)/4, lebih ketat dari batas &phi;(<em>n</em>)/2 milik Euler-Jacobi.</li><li>Miller-Rabin tidak perlu menghitung simbol Jacobi, sehingga sedikit lebih cepat per putaran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Secara himpunan: <em>S</em>(<em>n</em>) &sube; <em>E</em>(<em>n</em>) &sube; <em>F</em>(<em>n</em>), berturut-turut pembohong kuat, Euler-Jacobi, dan Fermat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena |<em>S</em>(<em>n</em>)| &le; &phi;(<em>n</em>)/4 dan |<em>E</em>(<em>n</em>)| &le; &phi;(<em>n</em>)/2, untuk mencapai batas risiko yang sama Miller-Rabin membutuhkan kira-kira separuh jumlah putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 221: |<em>E</em>(221)| = 8 dari 192. Pada <em>n</em> = 561: |<em>E</em>(561)| = 80 (25%), sedangkan pembohong kuatnya jauh lebih sedikit. Latihan: tunjukkan apakah <em>a</em> = 2 adalah pembohong Euler-Jacobi bagi <em>n</em> = 561 sekaligus pembohong kuatnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian batas 1/4 Miller-Rabin secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks jujur mengenai mengapa uji Jacobi bernilai historis dan pedagogis besar. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §6.2 &amp; §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uji Solovay-Strassen selalu lebih cepat dan lebih kuat daripada Miller-Rabin.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar batas ke arah uji deterministik dan sertifikat keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan perbedaan kelas uji probabilistik terhadap pembuktian keprimaan deterministik (seperti Baillie-PSW, ECPP, dan AKS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan mendasar antara "mungkin prima" dan "terbukti prima".</p>
  <h4>Poin bahasan</h4><ul><li>Baillie-PSW memadukan uji kuat Miller-Rabin dan uji Lucas yang juga memanfaatkan simbol Jacobi (<em>D</em>/<em>n</em>) = &minus;1.</li><li>Uji deterministik seperti AKS membuktikan PRIMES berada di kelas kompleksitas P.</li><li>ECPP menghasilkan sertifikat prima yang dapat diverifikasi cepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Simbol Jacobi masih hidup</strong> dalam algoritma modern terutama untuk memilih parameter diskriminan <em>D</em> pada uji Lucas (bagian dari Baillie-PSW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan konseptual: jika (<em>D</em>/<em>n</em>) = &minus;1 dipilih untuk barisan Lucas, tidak ditemukan bilangan komposit yang lolos gabungan Miller-Rabin basis 2 dan Lucas kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjelaskan secara konseptual bahwa simbol Jacobi berperan sebagai penyaring dan pemilih parameter, bukan lagi satu-satunya uji utama. Latihan: pilah keempat uji (Fermat, Solovay-Strassen, Miller-Rabin, AKS) ke dalam probabilistik vs deterministik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi kurva eliptik, barisan Lucas, atau teorema AKS secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesinambungan teori bilangan klasik ke penelitian modern. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §6.2 &amp; §9.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak ada lagi manfaat praktis simbol Jacobi setelah ditemukannya uji Miller-Rabin.</p>
  </details>
  <details>
  <summary><h3>D. Batas cakupan ke cabang Ilmu Komputer dan Kriptografi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas disiplin agar buku tetap fokus sebagai buku teori bilangan (Bidang 01).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan konsep matematika murni dari isu implementasi keamanan sistem.</p>
  <h4>Poin bahasan</h4><ul><li>Cakupan Buku 18: definisi, sifat aljabar, algoritma manual, kriteria Euler-Jacobi, dan tafsiran matematis.</li><li>Di luar cakupan (Ilmu Komputer): implementasi <em>big-integer</em>, optimasi Half-GCD, manajemen keacakan CSPRNG, dan serangan saluran samping.</li><li>Peran dokumentasi prasyarat sebelum masuk ke studi kriptografi kunci publik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas disiplin menjaga kedalaman matematis tanpa beralih menjadi buku pemrograman sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan notasi <em>O</em>((log <em>n</em>)<sup>2</sup>) hanya sebagai ukuran efisiensi konseptual, bukan tolok ukur waktu CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem RSA sungguhan memerlukan perlindungan waktu konstan (<em>constant-time</em>) dan pemilihan acak kriptografis yang berada di luar ranah teori bilangan dasar. Latihan: sebutkan dua topik lanjutan Ilmu Komputer yang memanfaatkan simbol Jacobi.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan ulang Batas Cakupan dari halaman depan Blueprint.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan transisi ke kajian kasus penutup Bab 18. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §6.2 &amp; §9.3.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rancangan protokol kriptografi siap pakai hanya berdasarkan uji Euler-Jacobi dasar.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa pemahaman simbol Jacobi tetap esensial bagi mahasiswa matematika</h3></summary>
  <p><strong>Catatan:</strong> Menutup kajian posisi dengan memetakan manfaat pedagogis dan teoretis simbol Jacobi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum minimal tiga peran sentral simbol Jacobi di luar uji primasitas.</p>
  <h4>Poin bahasan</h4><ul><li>Alat tercepat untuk mengevaluasi simbol Legendre secara manual maupun teoretis.</li><li>Contoh konkret pertama dari karakter Dirichlet real non-prima.</li><li>Prasyarat konseptual untuk bentuk kuadrat biner dan resiprokusi lanjut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Simbol Jacobi bukan sekadar alat bantu sementara, melainkan jembatan antara aritmetika modular elementer dan teori karakter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitkan kembali ke Bab 1 (motivasi), Bab 5 (evaluasi), dan Bab 7 (karakter kuadratik).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melanjutkan ke studi bentuk kuadrat biner atau persamaan Pell (Cabang Teori Bilangan lanjutan), simbol Jacobi dipakai berulang kali untuk menguji solvabilitas diskriminan. Latihan: tulis satu paragraf ringkasan peran ganda simbol Jacobi dalam teori bilangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengurai materi bentuk kuadrat biner yang di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca menuju kajian kasus integratif akhir di Bab 18. Sumber: Solovay &amp; Strassen (1977); Rosen (2011) §6.2 &amp; §9.3.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari simbol Jacobi hanya sebagai hafalan prosedur tanpa memahami sifat karakter dan batas konversnya.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian Kasus Integratif: Penyaringan Daftar Calon Prima</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memadukan seluruh keterampilan Buku 18 dalam satu kajian kasus menyeluruh: pra-saring, evaluasi Jacobi, uji Euler-Jacobi, audit residu palsu, dan pelaporan berdisiplin.</p>
  <details>
  <summary><h3>A. Perancangan lembar kerja dan kriteria penyaringan</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan daftar kandidat campuran (prima, komposit kecil, kuadrat sempurna, dan Carmichael) beserta protokol uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur penyaringan berlapis yang transparan dan mudah diaudit.</p>
  <h4>Poin bahasan</h4><ul><li>Daftar kandidat uji: campuran bilangan ganjil 2 hingga 3 digit (misal {65, 91, 97, 121, 143, 199, 221, 561}).</li><li>Tahap 1: uji kuadrat sempurna dan pembagi prima kecil (3, 5, 7, 11).</li><li>Tahap 2: uji Euler-Jacobi basis 2 dan basis 3 atau 5.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap keputusan penolakan wajib menyertakan <strong>sertifikat alasan</strong> (pembagi sejati, akar kuadrat, atau saksi Euler).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat status dalam tabel 5 kolom: Kandidat, FPB/Pembagi Kecil, Nilai (<em>a</em>/<em>n</em>), Nilai <em>a</em><sup>(<em>n</em>&minus;1)/2</sup> mod <em>n</em>, dan Putusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 8 kandidat di atas, Tahap 1 langsung memisahkan 65 (5), 91 (7), 121 (11<sup>2</sup>), 143 (11), dan 561 (3). Tersisa {97, 199, 221} untuk Tahap 2. Latihan: perluas daftar menjadi 12 kandidat dengan menambahkan 3 bilangan tiga digit baru.</p>
  <h4>Batas Cakupan</h4><p>Kajian kasus berfokus pada alur manual yang dapat diverifikasi sepenuhnya.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, Bab 6, Bab 8, dan Bab 14. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pemangkatan modular pada 121 atau 561 sebelum mengecek pembagi prima kecilnya.</p>
  </details>
  <details>
  <summary><h3>B. Eksekusi uji Euler-Jacobi pada kandidat yang tersisa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perhitungan berurutan lengkap hingga seluruh komposit tertangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan dan memverifikasi setiap langkah evaluasi Jacobi serta eksponensiasi modular.</p>
  <h4>Poin bahasan</h4><ul><li>Pengujian <em>n</em> = 221 (13 &middot; 17) dengan basis <em>a</em> = 2 dan pembanding basis pembohong <em>a</em> = 47.</li><li>Pengujian <em>n</em> = 97 dan <em>n</em> = 199 (keduanya lolos beberapa basis).</li><li>Dokumentasi semua langkah reduksi tanda Jacobi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksesuaian satu basis saja sudah cukup untuk menolak kandidat secara definitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pemangkatan biner mod <em>n</em> dan Euclid-Jacobi secara terpisah, lalu bandingkan hasilnya modulo <em>n</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>n</em> = 221 dengan <em>a</em> = 2: (2/221) = &minus;1 (karena 221 &equiv; 5 mod 8). Sementara karena 221 = 13 &middot; 17, 2<sup>110</sup> &equiv; 2<sup>2</sup> = 4 (mod 13) dan 2<sup>110</sup> &equiv; 2<sup>6</sup> = 64 &equiv; 13 (mod 17), sehingga CRT memberi 2<sup>110</sup> &equiv; 30 (mod 221). Karena 30 &ne; 220 (&equiv; &minus;1 mod 221), 221 langsung tertolak sebagai komposit meskipun basis 47 sempat membohongi uji. Latihan: verifikasi hasil (2/97) = 1 dan 2<sup>48</sup> &equiv; 1 (mod 97).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim 97 atau 199 terbukti prima hanya dari dua basis (harus disebut mungkin prima atau dibuktikan lewat uji pembagi hingga &radic;<em>n</em>).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5 dan Bab 8 secara utuh. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Berhenti di basis 47 untuk <em>n</em> = 221 sehingga melewatkan saksi Euler.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan silang kongruensi kuadratik pada hasil saring</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pengetahuan residu kuadratik komposit untuk menilai solvabilitas <em>x</em><sup>2</sup> &equiv; <em>a</em> (mod <em>n</em>) bagi kandidat komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kandidat yang gagal uji prima dari sifat residu kuadratiknya.</p>
  <h4>Poin bahasan</h4><ul><li>Analisis <em>x</em><sup>2</sup> &equiv; 2 (mod <em>n</em>) untuk <em>n</em> = 91, 143, 221.</li><li>Pencarian contoh residu palsu di antara bilangan komposit yang tertolak.</li><li>Penerapan sertifikat nonresidu pada kasus bernilai &minus;1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Analisis ini menggabungkan dua peran simbol Jacobi dalam satu tabel ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap <em>n</em> komposit dengan (2/<em>n</em>) = +1, cek (2/<em>p</em>) bagi faktor primanya untuk membuktikan sejati atau palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada <em>n</em> = 143 = 11 &middot; 13: (2/143) = &minus;1 (pasti nonresidu). Pada <em>n</em> = 221 = 13 &middot; 17: (2/221) = &minus;1 (pasti nonresidu). Sementara untuk <em>a</em> = 23 pada <em>n</em> = 143: (23/143) = 1 dan (23/11) = (1/11) = 1, (23/13) = (10/13) = 1 sehingga 23 residu sejati mod 143. Latihan: uji status <em>a</em> = 31 pada <em>n</em> = 221.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai faktor prima yang sudah ditemukan di Tahap 1.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 4, Bab 10, dan Bab 14. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa faktor kedua setelah menemukan (23/11) = 1.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan laporan akhir berdisiplin dan audit bebas halusinasi</h3></summary>
  <p><strong>Catatan:</strong> Menutup kajian kasus dengan format pelaporan yang jujur, terukur, dan bebas klaim berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan penyaringan yang memisahkan fakta pasti dari peluang.</p>
  <h4>Poin bahasan</h4><ul><li>Pembedaan label: "Terbukti Komposit", "Mungkin Prima (lolos <em>k</em> basis)", dan "Terbukti Prima (dengan uji pembagi hingga &radic;<em>n</em>)".</li><li>Pencantuman sertifikat penolakan bagi tiap bilangan komposit.</li><li>Audit ulang daftar periksa Bab 10E pada seluruh kesimpulan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laporan akhir wajib dapat diverifikasi ulang oleh pembaca lain tanpa menebak langkah yang hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan tiga unsur per bilangan: (1) nilai hitung; (2) metode pembuktian; (3) tingkat kepastian kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris laporan sempurna: "221: Terbukti Komposit; saksi Euler <em>a</em> = 2 karena 2<sup>110</sup> &equiv; 30 (mod 221) &ne; 220 (&equiv; (2/221) = &minus;1 mod 221); bukan kuadrat sempurna; 31 merupakan pseudoresidu kuadratik mod 221." Latihan: tulis baris laporan lengkap untuk <em>n</em> = 97 dan <em>n</em> = 561.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan perangkat lunak khusus untuk format laporan.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 18 dengan standar ketelitian akademik yang konsisten. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Melabeli 97 sebagai "Terbukti Prima" hanya karena lolos basis 2 tanpa verifikasi pembagi &le; &radic;97 = 9.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan penutup menuju Buku 19 dan kajian lanjut teori bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterkaitan hasil seluruh 18 bab dengan pembuktian penuh resiprokusi kuadratik di Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan bekal yang telah dikuasai untuk melangkah ke Buku 19 tanpa mengulang materi.</p>
  <h4>Poin bahasan</h4><ul><li>Bekal yang tuntas di Buku 18: definisi Jacobi, multiplikativitas ganda, algoritma Euclid-Jacobi, karakter komposit, serta kriteria Euler-Jacobi.</li><li>Agenda Buku 19: bukti lengkap Lemma Gauss, bukti teorema resiprokusi kuadratik, dan penerapannya pada kongruensi bersyarat.</li><li>Daftar bacaan primer untuk pendalaman mandiri.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Buku 18 tuntas pada ranah simbol Jacobi dan karakter kuadratik komposit; pembuktian rantai resiprokusi kuadratik diserahkan sepenuhnya ke Buku 19.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang ketiga larangan utama sebelum melanjutkan: hindari konvers palsu nilai +1, hindari salah tanda mod 4/8, dan patuhi domain penyebut ganjil positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah tuntas menguasai perhitungan cepat (1236/20003) = 1 dan mendeteksi pseudoresidu seperti (2/15) = 1, pembaca siap mempelajari mengapa hukum resiprokusi kuadratik benar secara menyeluruh melalui Lemma Gauss di Buku 19. Latihan refleksi: catat satu konsep di Buku 18 yang masih memerlukan latihan tambahan sebelum beralih.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas ketat dengan Buku 19 dalam rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Penutup keseluruhan alur 18 bab Blueprint Buku 18. Sumber: Rosen (2011) §9.3; Niven, Zuckerman &amp; Montgomery (1991) §3.3; Solovay &amp; Strassen (1977).</p>
  <h4>Kesalahan umum</h4><p>Mengulang pembahasan simbol Legendre atau bukti Lemma Gauss di akhir buku ini.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). New York: McGraw-Hill. ISBN 978-0-07-338314-9. Khususnya Bab 9 (<em>The Quadratic Reciprocity Law</em>, §9.2 dan §9.4).</li>
<li>Ireland, K., &amp; Rosen, M. (1990). <em>A Classical Introduction to Modern Number Theory</em> (2nd ed.). New York: Springer. ISBN 978-1-4419-3094-1. Khususnya Bab 5 (<em>Quadratic Reciprocity</em>) dan pengantar karakter Dirichlet.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). New York: John Wiley &amp; Sons. ISBN 978-0-471-62546-9. Khususnya §2.6 (Hensel) dan §3.3 (<em>The Jacobi Symbol</em>, hlm. 142&ndash;149).</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Boston: Addison-Wesley / Pearson. ISBN 978-0-321-50031-1. Khususnya §6.2 (<em>Pseudoprimes</em>) dan §9.3 (<em>The Jacobi Symbol</em>).</li>
<li>Solovay, R. M., &amp; Strassen, V. (1977). A fast Monte-Carlo test for primality. <em>SIAM Journal on Computing</em>, 6(1), 84&ndash;85. DOI: https://doi.org/10.1137/0206006.</li>
</ol>
