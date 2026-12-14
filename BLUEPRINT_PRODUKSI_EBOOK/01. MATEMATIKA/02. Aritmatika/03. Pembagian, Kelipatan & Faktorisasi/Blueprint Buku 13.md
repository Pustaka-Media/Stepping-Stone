<h1>FPB dalam Pembagian Rata</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku "FPB dalam Pembagian Rata" (Bidang 01 Matematika, Cabang 02 Aritmatika, Rumpun 03. Pembagian, Kelipatan &amp; Faktorisasi) menguraikan secara sistematis 18 bab berikut: Bab 1 (Arti pembagian rata); Bab 2 (Mengelompokkan barang); Bab 3 (FPB untuk kelompok terbanyak); Bab 4 (Membagi bahan sama panjang); Bab 5 (FPB dua bilangan); Bab 6 (FPB tiga bilangan); Bab 7 (FPB dan sisa yang sama); Bab 8 (FPB ketika satu bilangan kelipatan yang lain); Bab 9 (FPB bilangan saling prima); Bab 10 (Euclid dalam soal cerita); Bab 11 (Memilih FPB atau KPK); Bab 12 (Pembagian rata dengan sisa); Bab 13 (FPB pada pecahan); Bab 14 (Taksiran dan pemeriksaan hasil); Bab 15 (Kesalahan lazim soal FPB); Bab 16 (Soal cerita FPB); Bab 17 (Proyek pembagian rata); Bab 18 (Menguji FPB). Buku-buku lain dalam rumpun yang sama — Buku 10 ("Keterbagian dan Sisa"), Buku 11 ("Kelipatan dan KPK dalam Jadwal"), dan Buku 12 ("Faktor dan Faktorisasi Prima") — membahas pokoknya masing-masing dan tidak diulang di sini. Operasi pecahan lanjutan dan teori bilangan lanjut (seperti persamaan Diophantine umum atau kongruensi modulo penuh) berada di luar cakupan buku ini.</p>

<details>
<summary><h2>Bab 1: Arti pembagian rata</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah makna matematis pembagian rata tanpa sisa pada kumpulan benda diskrit sebagai fondasi konsep Faktor Persekutuan Terbesar (FPB) dalam buku "FPB dalam Pembagian Rata".</p>

  <details>
  <summary><h3>A. Membagi sama banyak tanpa sisa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa syarat agar dua kumpulan benda berbeda jenis dapat dibagi ke dalam beberapa wadah dengan isi yang persis sama banyak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu ukuran kelompok membagi rata dua himpunan benda diskrit tanpa menyisakan satu pun anggota.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna pembagian rata sebagai partisi himpunan beranggotakan a dan b ke dalam k wadah identik</li>
    <li>Hubungan antara banyak wadah k dengan ukuran isi tiap wadah (a/k dan b/k harus bilangan bulat)</li>
    <li>Uji pembagian rata pada 72 apel dan 66 permen menuju kelompok terbesar berukuran 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat positif d disebut membagi rata bilangan bulat positif a (ditulis d | a) apabila terdapat bilangan bulat positif q sehingga a = d × q. Untuk dua kumpulan berukuran a, b ∈ Z+, ukuran d membagi rata keduanya bila d | a dan d | b secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan pembagi dari a dan b, atau uji pembagi kandidat d secara berurutan; 2) Hitung sisa pembagian a mod d dan b mod d; 3) Terima d hanya jika a mod d = 0 dan b mod d = 0; 4) Banyak paket untuk masing-masing jenis adalah q_a = a / d dan q_b = b / d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 72 apel dan 66 permen dibagikan rata ke beberapa kantong. Pembagi bersama 72 dan 66 adalah 1, 2, 3, dan 6. Dengan d = 6 kantong, setiap kantong berisi 72/6 = 12 apel dan 66/6 = 11 permen tanpa sisa. Latihan: Jika tersedia 54 buku tulis dan 36 pensil, berapa banyak paket terbanyak yang isinya seragam? (Kunci: 18 paket, masing-masing 3 buku dan 2 pensil).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada benda diskrit cacah positif dan belum memakai algoritma pembagian berulang Euclid maupun pohon faktor prima.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi pijakan awal seluruh buku dan terhubung langsung ke Subbab 1.B tentang sisa nol, dengan fondasi keterbagian merujuk Buku 10 serta konsep faktor pada Marecek dkk., Prealgebra 2e, OpenStax (2020), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pembagi terbesar dengan bilangan terkecil dari pasangan soal, misalnya menganggap 66 adalah ukuran paket untuk 72 apel dan 66 permen padahal 66 tidak membagi habis 72.</p>

  </details>

  <details>
  <summary><h3>B. Makna sisa nol dalam partisi kelompok</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menelaah peran sisa nol sebagai tolok ukur keabsahan pembagian rata dan membedakannya dari pembagian bersisa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara aritmetis bahwa pembagian rata menuntut sisa r = 0 pada seluruh jenis barang yang dibagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi algoritma pembagian a = k·q + r pada konteks pengemasan barang</li>
    <li>Konsekuensi matematis apabila r &gt; 0 pada salah satu jenis benda</li>
    <li>Verifikasi balik melalui perkalian k × q = a</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam algoritma pembagian bulat, untuk a ∈ Z+ dan pembagi d ∈ Z+, terdapat pasangan tunggal (q, r) dengan a = d·q + r dan 0 ≤ r &lt; d. Kondisi pembagian rata terjadi tepat ketika r = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji sisa nol: 1) Tentukan jumlah total a dan b; 2) Bagi a dan b dengan jumlah kelompok k yang diajukan; 3) Periksa r_a = a - k·⌊a/k⌋ dan r_b = b - k·⌊b/k⌋; 4) Nyatakan sah hanya jika r_a = 0 dan r_b = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengemas 48 kue bolu dan 36 kue lapis ke dalam 12 kotak menghasilkan 48 = 12×4 + 0 dan 36 = 12×3 + 0 (FPB = 12). Jika dicoba 8 kotak, 48 = 8×6 + 0 tetapi 36 = 8×4 + 4 (sisa 4, gagal). Latihan: Ujilah apakah 15 wadah dapat membagi rata 75 jeruk dan 50 mangga! (Kunci: Tidak, karena 50 = 15×3 + 5, bersisa 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian rata yang sengaja menyisakan residu seragam r &gt; 0 karena kasus tersebut ditangani pada Bab 7 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep partisi dari Subbab 1.A dan mempersiapkan syarat formal pembagi persekutuan di Subbab 1.C, selaras dengan David M. Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.2–2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa sisa nol pada bilangan pertama dan lupa memeriksa sisa pada jenis barang kedua.</p>

  </details>

  <details>
  <summary><h3>C. Syarat pembagi persekutuan dua himpunan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan himpunan semua pembagi persekutuan dan menimbang posisi pembagi terbesar di antara anggota himpunan tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun himpunan pembagi persekutuan D(a, b) dan mengidentifikasi elemen maksimumnya sebagai FPB(a, b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan himpunan faktor D(a) dan D(b) serta irisannya D(a) ∩ D(b)</li>
    <li>Sifat bahwa setiap pembagi persekutuan selalu membagi FPB(a, b)</li>
    <li>Perbandingan opsi ukuran kelompok yang layak (misalnya 2, 3, 4, 6, 12)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan D(n) = {d ∈ Z+ : d | n}. Himpunan pembagi persekutuan dari a dan b adalah D(a, b) = D(a) ∩ D(b). Faktor Persekutuan Terbesar didefinisikan sebagai FPB(a, b) = max(D(a, b)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun D(a) secara terurut naik; 2) Susun D(b) secara terurut naik; 3) Ambil irisan C = D(a) ∩ D(b); 4) Pilih elemen terakhir pada C sebagai FPB(a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 84 dan 60, D(84) = {1,2,3,4,6,7,12,14,21,28,42,84} dan D(60) = {1,2,3,4,5,6,10,12,15,20,30,60}. Irisannya D(84,60) = {1,2,3,4,6,12}, sehingga FPB(84,60) = 12. Latihan: Tentukan D(40, 56) dan FPB-nya! (Kunci: {1,2,4,8}, FPB = 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode daftar faktor penuh dibatasi untuk bilangan bulat positif berukuran kecil hingga menengah (≤ 200); bilangan besar dibahas pada Bab 5 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani syarat sisa nol (Subbab 1.B) ke definisi efisiensi pengelompokan di Subbab 1.D, merujuk Kenneth H. Rosen, Elementary Number Theory and Its Applications (Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pencarian pada pembagi persekutuan pertama yang ditemukan (seperti 2 atau 4) dan mengira itu sudah jawaban maksimal.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir jumlah kelompok dan isi per kelompok</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih kepekaan menukar peran antara banyak kelompok dan ukuran isi kelompok sesuai redaksi soal pembagian rata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan apakah nilai FPB menyatakan banyaknya wadah atau ukuran isi tiap wadah dalam suatu masalah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi ganda d = FPB(a, b): jumlah penerima/paket terbanyak versus ukuran satuan terbesar</li>
    <li>Penerjemahan hasil bagi a/d dan b/d menjadi komposisi isi setiap paket</li>
    <li>Taksiran batas atas FPB(a, b) ≤ min(a, b)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = FPB(a, b), maka a = d·x dan b = d·y dengan FPB(x, y) = 1. Dalam soal pengelompokan benda diskrit, d menyatakan jumlah kelompok terbanyak, sedangkan (x, y) menyatakan komposisi benda di tiap kelompok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kata tanya: 'sebanyak-banyaknya anak/paket' merujuk ke d; 2) Hitung d = FPB(a, b); 3) Hitung isi masing-masing: x = a / d dan y = b / d; 4) Uji apakah x + y masuk akal terhadap total a + b = d(x + y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 90 roti keju dan 54 roti cokelat dikemas identik. d = FPB(90, 54) = 18 kotak, masing-masing berisi 90/18 = 5 roti keju dan 54/18 = 3 roti cokelat (total 8 roti per kotak). Latihan: 105 bolpoin dan 70 penghapus dibagikan rata ke siswa; tentukan banyak siswa maksimal dan isi tiap paket! (Kunci: 35 siswa, 3 bolpoin + 2 penghapus).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup kasus panjang kontinu atau ukuran desimal yang memerlukan konversi satuan (dibahas pada Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan himpunan pembagi dari Subbab 1.C dan menyiapkan strategi pengelompokan barang bervariasi pada Bab 2, sejalan dengan Modul Pembelajaran FPB/KPK Kemendikdasmen RI (repositori.kemendikdasmen.go.id/15135) (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan 'berapa apel di tiap keranjang?' dengan nilai FPB-nya (jumlah keranjang), bukan hasil bagi a/FPB.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi balik hasil pembagian rata</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membiasakan pemeriksaan jawaban secara mandiri menggunakan sifat koprima hasil bagi dan penjumlahan total.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kebenaran nilai FPB dan komposisi paket melalui dua syarat verifikasi: perkalian ulang dan kekoprimaan hasil bagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kesamaan d·x = a dan d·y = b</li>
    <li>Uji maksimalitas: FPB(x, y) harus sama dengan 1</li>
    <li>Deteksi dini jika paket masih bisa dipecah lebih banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagi persekutuan d dari a dan b adalah FPB(a, b) jika dan hanya jika hasil baginya x = a/d dan y = b/d bersifat saling prima (koprima), yaitu FPB(x, y) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d, x = a/d, y = b/d; 2) Cek d·x == a dan d·y == b; 3) Periksa apakah x dan y masih punya faktor persekutuan &gt; 1; jika masih punya faktor p &gt; 1, perbaiki d_baru = d × p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang membagi 120 kelereng merah dan 96 kelereng biru ke 12 plastik (isi 10 merah, 8 biru). Karena FPB(10, 8) = 2 &gt; 1, 12 bukan FPB! Perbaikan: d = 12 × 2 = 24 plastik, berisi 5 merah dan 4 biru (FPB(5,4)=1). Latihan: Periksa apakah 9 kotak adalah pembagian terbanyak untuk 72 pensil dan 54 spidol! (Kunci: Bukan, karena 8 dan 6 masih punya faktor 2; FPB sebenarnya 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan sebagai prosedur kontrol dua atau tiga bilangan positif; analisis taksiran pembulatan dijelaskan pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan mekanisme kontrol mutu jawaban dan menjadi jembatan ke aplikasi pengelompokan barang pada Bab 2, merujuk Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Teorema 1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jawaban sudah pasti maksimal hanya karena perkalian d·x = a dan d·y = b benar, tanpa mengecek apakah x dan y masih bisa disederhanakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mengelompokkan barang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan pembagian rata ke dalam skenario pengemasan barang nyata (parsel, rak, kotak alat) dengan memperhatikan kendala wadah dan komposisi.</p>

  <details>
  <summary><h3>A. Menyusun paket parsel seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodelkan pengemasan dua hingga tiga jenis barang ke dalam parsel identik tanpa sisa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan masalah pengemasan parsel seragam menjadi pencarian FPB dan menentukan rincian isi tiap parsel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan jenis barang menjadi bilangan input a, b, c</li>
    <li>Penentuan jumlah parsel maksimal sebagai FPB</li>
    <li>Penyusunan tabel komposisi isi per parsel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket parsel seragam adalah partisi dari himpunan multijenis (a barang A, b barang B) menjadi k himpunan bagian identik sehingga tiap bagian memuat a/k barang A dan b/k barang B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat kuantitas setiap item (a, b); 2) Hitung k_maks = FPB(a, b); 3) Hitung isi item per parsel: i_A = a / k_maks, i_B = b / k_maks; 4) Verifikasi k_maks × (i_A + i_B) = a + b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panitia memiliki 80 botol sirup dan 64 kotak biskuit. k_maks = FPB(80, 64) = 16 parsel, masing-masing berisi 80/16 = 5 botol sirup dan 64/16 = 4 kotak biskuit. Latihan: Susun parsel maksimal dari 108 bungkus teh dan 72 toples kue! (Kunci: 36 parsel, isi 3 teh dan 2 kue).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh jenis barang harus habis terbagi dan tidak ada barang yang boleh tertinggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 1 ke konteks logistik sederhana, sebelum masuk ke aturan kapasitas minimum wadah di Subbab 2.B (Marecek dkk., OpenStax Prealgebra 2e, 2020, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 80 + 64 = 144 lalu membagi 144 dengan 16 tanpa merinci komposisi masing-masing jenis barang.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung isi tiap kelompok dan kendala wadah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pemilihan pembagi persekutuan yang bukan FPB ketika jumlah wadah dibatasi oleh kapasitas fisik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih faktor persekutuan yang sesuai apabila jumlah kelompok maksimum (FPB) melampaui kapasitas atau aturan wadah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami bahwa seluruh ukuran paket yang sah adalah faktor dari FPB(a, b)</li>
    <li>Menentukan pembagi persekutuan terdekat di bawah batas wadah W_maks</li>
    <li>Menghitung ulang isi tiap kelompok untuk pembagi terpilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = FPB(a, b) dan jumlah wadah dibatasi maksimal W (dengan W &lt; d), maka banyak wadah terbanyak yang memenuhi adalah pembagi terbesar k dari d yang memenuhi k ≤ W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari d = FPB(a, b); 2) Daftarkan semua faktor positif dari d; 3) Pilih faktor terbesar k yang memenuhi syarat kendala (mis. k ≤ W atau isi per wadah ≤ M); 4) Hitung isi a/k dan b/k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tersedia 96 buku dan 72 pena, FPB(96, 72) = 24. Namun panitia hanya punya maksimal 15 kardus. Faktor dari 24 adalah 1, 2, 3, 4, 6, 8, 12, 24. Faktor terbesar ≤ 15 adalah 12 kardus (isi 8 buku dan 6 pena per kardus). Latihan: Dengan 120 jeruk dan 90 apel (FPB=30) serta maksimal 20 kantong, berapa kantong terbanyak yang bisa dipakai? (Kunci: 15 kantong, isi 8 jeruk dan 6 apel).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kendala jumlah wadah atau batas isi per wadah, bukan kendala rasio harga.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam sifat himpunan pembagi persekutuan dari Subbab 1.C untuk pengambilan keputusan praktis di Subbab 2.C (Burton, Elementary Number Theory, 2011, Teorema 2.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan W (misalnya 15) langsung sebagai jumlah kardus padahal 15 tidak membagi habis 96 dan 72.</p>

  </details>

  <details>
  <summary><h3>C. Pengelompokan benda berbeda ukuran dalam rak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodelkan penataan stok barang ke dalam rak atau kotak penyimpan bersekat dengan kepadatan seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan banyak sekat rak maksimal agar tiap jenis produk tersusun rapi tanpa pencampuran jenis dalam satu sekat jika disyaratkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan skenario 'satu kotak berisi campuran seragam' vs 'satu rak khusus satu jenis barang dengan kapasitas sama'</li>
    <li>Menghitung jumlah kotak/rak total: (a/d) + (b/d)</li>
    <li>Interpretasi hasil bagi sebagai jumlah rak per jenis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penataan sejenis (tiap wadah hanya memuat satu jenis benda dengan jumlah sama banyak per wadah), d = FPB(a, b) menyatakan isi per wadah terbanyak, sedangkan total wadah yang dibutuhkan adalah (a + b) / d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung kapasitas maksimal tiap wadah d = FPB(a, b); 2) Hitung banyak wadah jenis A = a / d dan jenis B = b / d; 3) Jumlahkan total wadah N = (a + b) / d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gudang menyimpan 140 kaleng cat merah dan 98 kaleng cat putih ke dalam dus terpisah berkapasitas sama besar. Kapasitas maksimal per dus adalah FPB(140, 98) = 14 kaleng. Banyak dus yang diperlukan: 140/14 + 98/14 = 10 + 7 = 17 dus. Latihan: 132 botol madu dan 84 botol sirup dimasukkan ke peti terpisah berkapasitas sama. Berapa peti minimal yang dibutuhkan? (Kunci: kapasitas 12 botol/peti, total 11 + 7 = 18 peti).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan dimensi volume fisik botol yang berbeda; diasumsikan satuan unit wadah ekuivalen.</p>
  <h4>Keterkaitan</h4>
  <p>Membalik perspektif dari jumlah kelompok (Subbab 2.A) ke kapasitas per kelompok, mendasari Bab 3 tentang FPB untuk kelompok terbanyak (Rosen, 2011, Ch. 3 (§3.3)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan 'berapa jumlah dus yang dibutuhkan?' dengan angka FPB (14), padahal 14 adalah isi per dus dan jumlah dusnya adalah 17.</p>

  </details>

  <details>
  <summary><h3>D. Tabel perbandingan skenario pengelompokan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyusun matriks perbandingan pembagian rata untuk berbagai pembagi persekutuan guna melihat trade-off ukuran dan jumlah paket.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel lengkap opsi pembagian dari pembagi persekutuan 1 hingga FPB(a, b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan kolom: pembagi k, isi A (a/k), isi B (b/k), total isi per paket</li>
    <li>Hubungan berbanding terbalik antara jumlah paket k dan isi per paket</li>
    <li>Identifikasi baris optimal pada tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum partisi seragam pasangan (a, b) adalah himpunan tripel (k, a/k, b/k) untuk setiap k ∈ D(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari d = FPB(a, b); 2) Daftarkan seluruh pembagi d; 3) Untuk setiap pembagi k, hitung baris (k, a/k, b/k, (a+b)/k); 4) Pilih baris sesuai kriteria (paket terbanyak = baris k=d; paket terpadat = baris k=1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 60 kue dan 48 permen, FPB = 12. Pembagi 12 adalah {1, 2, 3, 4, 6, 12}. Untuk k=6 didapat (10 kue, 8 permen); untuk k=12 didapat (5 kue, 4 permen). Latihan: Buatlah daftar seluruh pasangan (k, a/k, b/k) untuk 45 bolu dan 30 donat! (Kunci: FPB=15, k ∈ {1,3,5,15}).</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis digunakan bila jumlah faktor dari FPB tidak melebihi 12 nilai; untuk FPB dengan banyak faktor gunakan penyaringan batas langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum spektrum solusi Bab 2 dan menjadi acuan cepat saat mengerjakan Bab 3 dan Bab 16 (Kemendikdasmen RI, Modul FPB/KPK) (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan k = 1 ke dalam daftar opsi pembagi persekutuan yang valid secara matematis.</p>

  </details>

  <details>
  <summary><h3>E. Audit komposisi barang dan penentuan kelayakan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan konsistensi data inventaris sebelum dan sesudah proses pengelompokan barang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketidakcocokan data stok atau kesalahan pembagian pada kasus pengelompokan barang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek konservasi jumlah total sebelum dan sesudah partisi</li>
    <li>Mengenali kasus stok saling prima (FPB = 1) yang tidak dapat dikelompokkan lebih dari 1 paket</li>
    <li>Penyesuaian jumlah barang bila dikehendaki minimal k kelompok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stok (a, b) dikatakan tak-dapat-dipartisi lebih lanjut jika FPB(a, b) = 1. Dalam hal ini, satu-satunya pengelompokan seragam tanpa sisa adalah 1 kelompok berisi seluruh barang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung FPB(a, b); 2) Jika FPB = 1, laporkan bahwa pengelompokan &gt; 1 paket mustahil tanpa menambah/mengurangi stok; 3) Jika diminta target k kelompok, hitung kekurangan/kelebihan minimal a mod k dan b mod k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toko memiliki 35 kaus dan 24 topi. Karena FPB(35, 24) = 1, barang tidak bisa dibagi rata ke lebih dari 1 paket. Jika ingin dibagi ke 5 paket, 35 sudah habis dibagi 5, sedangkan 24 harus ditambah 1 menjadi 25 (atau dikurangi 4 menjadi 20). Latihan: 49 mangga dan 30 jeruk ingin dibagi rata ke 7 keranjang; berapa penyesuaian minimal pada jeruk? (Kunci: dikurangi 2 menjadi 28, atau ditambah 5 menjadi 35).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian stok dengan sisa seragam dibahas khusus di Bab 7 dan Bab 12, sedangkan sifat koprima penuh di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan validasi praktis dan membuka bahasan maksimasi kelompok pada Bab 3 (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pembagian pada pasangan koprima seperti 35 dan 24 dengan mengorbankan keseragaman isi antar-paket.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: FPB untuk kelompok terbanyak</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan diri pada pola soal dan teknik optimasi untuk memaksimalkan jumlah kelompok atau penerima dalam berbagai konteks sosial dan logistik.</p>

  <details>
  <summary><h3>A. Mengenali kata kunci maksimasi kelompok</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah struktur kalimat soal yang menuntut nilai pembagi persekutuan terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi indikator linguistik dan matematis yang mengarah pada pencarian FPB untuk memaksimalkan jumlah kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frasa kunci: 'sebanyak-banyaknya', 'jumlah tim maksimal', 'penerima paling banyak dengan bagian sama'</li>
    <li>Membedakan maksimasi kelompok (FPB) dari pencapaian pertemuan bersama berikutnya (KPK)</li>
    <li>Pemetaan kata benda jamak ke variabel a, b, c</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan aritmetika, maksimasi partisi menyatakan pencarian k_maks = max{k ∈ Z+ : k | a_1, k | a_2, ..., k | a_n}, yang secara definisi ekuivalen dengan FPB(a_1, a_2, ..., a_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Garis bawahi objek yang dibagi; 2) Identifikasi target optimasi ('paling banyak kelompok/orang'); 3) Pastikan syarat 'tanpa sisa dan sama rata'; 4) Tetapkan model k_maks = FPB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sebanyak 63 siswa laki-laki dan 45 siswa perempuan dibagi menjadi regu sebanyak-banyaknya dengan komposisi identik.' Kata kunci 'regu sebanyak-banyaknya' → FPB(63, 45) = 9 regu (tiap regu 7 laki-laki dan 5 perempuan). Latihan: Identifikasi apakah soal '180 kue dan 135 permen dibagikan kepada anak sebanyak-banyaknya' menggunakan FPB, lalu hitung! (Kunci: Ya, FPB = 45 anak).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan sistematis antara FPB dan KPK baru akan dibahas mendalam pada Bab 11; di sini fokus pada pengenalan struktur masalah FPB.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan pemahaman Bab 2 ke klasifikasi soal maksimasi, merujuk Kemendikdasmen RI (Modul Pembelajaran FPB dan KPK) (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Terkecoh kata 'terbesar' atau 'terbanyak' pada soal kelipatan atau salah mengira kata 'bersama-sama' selalu berarti KPK.</p>

  </details>

  <details>
  <summary><h3>B. Pembagian bantuan sosial dan logistik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji penerapan FPB pada distribusi bantuan multi-komoditas berskala ratusan unit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah kepala keluarga penerima terbanyak dan jatah per keluarga pada distribusi bantuan tiga komoditas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanganan bilangan ratusan (misalnya 120, 180, 240)</li>
    <li>Menghitung jatah tiap komoditas per penerima</li>
    <li>Pengecekan kesesuaian total paket terhadap stok gudang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga komoditas berjumlah a, b, c ∈ Z+, jumlah penerima terbanyak yang mendapat komposisi identik adalah d = FPB(a, b, c) = FPB(FPB(a, b), c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d_1 = FPB(a, b); 2) Hitung d = FPB(d_1, c); 3) Hitung jatah per penerima: (a/d, b/d, c/d); 4) Verifikasi d·(a/d + b/d + c/d) = a + b + c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Posko menyalurkan 180 kg beras, 240 bungkus mi, dan 120 botol minyak. FPB(180, 240) = 60, lalu FPB(60, 120) = 60 kepala keluarga. Tiap keluarga menerima 3 kg beras, 4 bungkus mi, dan 2 botol minyak. Latihan: Hitung penerima maksimal untuk 144 selimut, 108 jaket, dan 180 handuk! (Kunci: 36 penerima, isi 4 selimut, 3 jaket, 5 handuk).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas algoritma faktorisasi prima penuh untuk bilangan ribuan yang diuraikan pada Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani soal dua bilangan menuju pengenalan tiga bilangan yang akan dikupas tuntas secara teoretis pada Bab 6 (Burton, 2011, §2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil FPB dari dua bilangan pertama (misalnya 60) tanpa mengujinya terhadap bilangan ketiga (jika bilangan ketiga misal 90, FPB seharusnya 30).</p>

  </details>

  <details>
  <summary><h3>C. Pembentukan tim proyek dan regu seimbang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pembagian peserta dari berbagai divisi atau kelas ke dalam tim-tim kerja dengan proporsi keahlian yang identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk jumlah tim maksimal dengan rasio anggota antar-divisi yang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi himpunan manusia berdasarkan kategori keahlian/kelas</li>
    <li>Hubungan rasio sederhana a/d : b/d sebagai komposisi tim</li>
    <li>Implikasi jika salah satu kategori berjumlah prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika peserta terdiri dari a anggota kelompok X dan b anggota kelompok Y, pembagian ke dalam k tim berimbang menuntut k | FPB(a, b) dengan rasio tetap x : y di setiap tim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a, b); 2) Tentukan banyak anggota X per tim = a/d dan anggota Y per tim = b/d; 3) Total anggota per tim = (a + b)/d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah lokakarya diikuti 56 programmer dan 42 desainer. FPB(56, 42) = 14 tim, masing-masing beranggotakan 4 programmer dan 3 desainer (total 7 orang/tim). Latihan: 75 siswa kelas VII dan 60 siswa kelas VIII dibentuk menjadi regu pramuka sebanyak-banyaknya. Berapa banyak regu dan anggota tiap regu? (Kunci: 15 regu, isi 5 siswa VII + 4 siswa VIII = 9 siswa/regu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatasan ukuran tim minimum/maksimum secara bersamaan dengan syarat jumlah tim ganjil/genap.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat makna rasio koprima x : y dari Subbab 1.E dan mempersiapkan aplikasi pecahan paling sederhana pada Bab 13 (Marecek dkk., OpenStax Prealgebra 2e, 2020, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 56 + 42 = 98 lalu membagi 98 dengan 7 dan melaporkan ada 7 regu (tertukar antara ukuran tim dan jumlah tim).</p>

  </details>

  <details>
  <summary><h3>D. Susunan baris dan kolom formasi seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengaitkan FPB dengan penataan spasial benda atau peserta dalam baris-baris homogen yang sama panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah baris maksimal atau panjang baris maksimal agar setiap baris hanya diisi satu jenis objek dengan panjang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Visualisasi persegi panjang dari faktor a = r × c</li>
    <li>Penataan objek berbeda jenis dalam baris terpisah dengan banyak kolom sama</li>
    <li>Menghitung jumlah baris total</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penataan grid seragam untuk a objek tipe 1 dan b objek tipe 2 dengan lebar kolom c yang sama menuntut c | FPB(a, b), menghasilkan a/c baris tipe 1 dan b/c baris tipe 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan panjang tiap baris maksimal c = FPB(a, b); 2) Hitung baris tipe 1 = a/c dan baris tipe 2 = b/c; 3) Jumlah total baris = (a + b)/c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 112 kursi biru dan 84 kursi merah disusun dalam baris-baris sewarna dengan jumlah kursi per baris sama banyak dan maksimal. Panjang baris = FPB(112, 84) = 28 kursi. Banyak baris biru = 4, merah = 3, total 7 baris. Latihan: 126 ubin putih dan 90 ubin abu-abu dipasang per baris sewarna dengan jumlah ubin per baris maksimal. Berapa ubin per baris dan total baris? (Kunci: 18 ubin/baris, total 7 + 5 = 12 baris).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada grid satu dimensi per baris; tidak membahas pengubinan bujur sangkar 2D (luas persegi) secara geometris penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan visual dari pembagian diskrit menuju pembagian panjang kontinu pada Bab 4 (Euclid's Elements, terj. Heath, 1956, Book VII, Prop. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur dua jenis kursi dalam satu baris ketika soal secara eksplisit mensyaratkan baris sewarna.</p>

  </details>

  <details>
  <summary><h3>E. Strategi penyederhanaan bilangan sebelum mencari FPB</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan sifat penskalaan FPB(k·a, k·b) = k·FPB(a, b) untuk mempercepat perhitungan kelompok terbanyak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeluarkan faktor persekutuan yang mudah terlihat (seperti 10, 5, atau 2) untuk menyederhanakan pencarian FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat homogenitas: FPB(m·a, m·b) = m·FPB(a, b) untuk m ∈ Z+</li>
    <li>Pemfaktoran bertahap untuk bilangan berakhiran nol atau genap</li>
    <li>Mengembalikan pengali m di akhir perhitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat positif m, berlaku identitas homogenitas FPB(m·a, m·b) = m · FPB(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Keluarkan faktor jelas m (mis. 10 atau 100) sehingga a = m·a', b = m·b'; 2) Hitung d' = FPB(a', b'); 3) Kalikan kembali: FPB(a, b) = m × d'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung FPB(3600, 2700). Keluarkan m = 100 → 100 × FPB(36, 27). Karena FPB(36, 27) = 9, maka FPB(3600, 2700) = 100 × 9 = 900. Latihan: Gunakan sifat homogenitas untuk mencari FPB(450, 750)! (Kunci: 50 × FPB(9, 15) = 50 × 3 = 150).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika pengali m membagi habis seluruh bilangan yang dibandingkan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan efisiensi komputasi untuk Bab 4 (konversi satuan 100 cm = 1 m) dan Bab 5 (FPB dua bilangan besar), merujuk Rosen (2011), Ch. 3 (§3.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali hasil FPB(a', b') dengan faktor m yang telah dikeluarkan di awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Membagi bahan sama panjang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan penerapan FPB dari benda diskrit ke besaran kontinu (panjang tali, kayu, pita, kain, volume cairan) melalui konversi satuan.</p>

  <details>
  <summary><h3>A. Konversi satuan ke bilangan bulat sebelum mencari FPB</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa besaran berbeda satuan atau desimal harus diubah ke satuan terkecil bulat terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan satuan panjang (m, cm, mm) menjadi bilangan bulat positif sebelum menerapkan FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan FPB bilangan bulat tidak langsung diterapkan pada angka desimal sebelum penyamaan skala</li>
    <li>Tangga konversi metrik (1 m = 100 cm = 1000 mm)</li>
    <li>Mengonversi hasil FPB kembali ke satuan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua panjang L_1, L_2 yang dapat dinyatakan dalam satuan dasar s sehingga L_1 = a·s dan L_2 = b·s dengan a, b ∈ Z+, panjang potongan seragam maksimal adalah FPB(a, b)·s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih satuan terkecil s agar seluruh panjang menjadi bilangan bulat (a, b); 2) Hitung d = FPB(a, b); 3) Hitung banyak potongan = a/d + b/d; 4) Nyatakan panjang potongan d·s dalam satuan yang diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pita masing-masing 2,4 m dan 1,8 m dipotong sama panjang maksimal. Ubah ke cm: 240 cm dan 180 cm. FPB(240, 180) = 60 cm = 0,6 m. Banyak potongan: 240/60 + 180/60 = 4 + 3 = 7 potong. Latihan: Pita 3,6 m dan 150 cm dipotong sama panjang maksimal; berapa panjang tiap potongan dalam cm? (Kunci: 360 cm dan 150 cm → FPB = 30 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk besaran yang sepadan (komensurabel) sehingga dapat diubah menjadi bilangan bulat pada skala satuan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat homogenitas dari Subbab 3.E pada konteks pengukuran dan menghubungkan konsep 'greatest common measure' klasik dalam Euclid's Elements (Heath, 1956, Book VII).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari FPB dari 3,6 dan 150 tanpa menyamakan satuan (mengira satuannya sama) atau salah menggeser koma saat mengonversi meter ke sentimeter.</p>

  </details>

  <details>
  <summary><h3>B. Memotong tali, kayu, dan pipa tanpa sisa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas perhitungan panjang potongan maksimal sekaligus jumlah potongan dan jumlah garis potong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan panjang potongan, banyak potongan, dan banyak irisan/pemotongan pada bahan memanjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan banyak potongan n dengan banyak pemotongan (n - 1) pada satu batang</li>
    <li>Menghitung total potongan dari dua atau tiga batang bahan</li>
    <li>Verifikasi total panjang sebelum dan sesudah pemotongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk batang sepanjang a yang dipotong menjadi n bagian sama panjang d = a/n, diperlukan tepat (n - 1) kali pemotongan (tidak termasuk ujung batang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Samakan satuan panjang a, b; 2) Hitung d = FPB(a, b); 3) Banyak potongan N_a = a/d, N_b = b/d; 4) Banyak irisan pada masing-masing batang = (N_a - 1) + (N_b - 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang besi 168 cm dan 120 cm dipotong sama panjang maksimal. d = FPB(168, 120) = 24 cm. Banyak potongan: 168/24 = 7 potong dan 120/24 = 5 potong (total 12 potong). Banyak pemotongan yang dilakukan = (7-1) + (5-1) = 10 kali potong. Latihan: Tali 140 cm dan 105 cm dipotong sama panjang maksimal; tentukan banyak potongan total! (Kunci: d=35 cm, total 4 + 3 = 7 potongan).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan lebar mata gergaji (kerf loss) pada pemotongan kayu/besi industri.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi Subbab 4.A dan mempersiapkan kasus batas panjang minimum potongan di Subbab 4.C (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 7 potongan memerlukan 7 kali pemotongan, bukan 6 kali pemotongan.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran cairan dan takaran kapasitas seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerapkan FPB pada besaran volume (liter, mililiter) untuk menentukan ukuran gelas ukur atau jeriken terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapasitas wadah penakar terbesar agar beberapa tangki cairan dapat dikosongkan tepat penuh tanpa sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi liter ke mililiter (1 L = 1.000 mL)</li>
    <li>Interpretasi FPB sebagai kapasitas maksimum wadah penakar tunggal</li>
    <li>Menghitung frekuensi penuangan untuk mengosongkan setiap tangki</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua wadah berisi V_1 dan V_2 satuan volume, ukuran takaran terbesar yang mengisi penuh berkali-kali hingga kedua wadah habis tepat adalah V_t = FPB(V_1, V_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konversi V_1, V_2 ke mL jika terdapat desimal; 2) Hitung V_t = FPB(V_1, V_2); 3) Hitung frekuensi tuang = V_1/V_t + V_2/V_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua drum berisi 4,2 liter dan 3,5 liter minyak. Dalam mL: 4200 mL dan 3500 mL. V_t = FPB(4200, 3500) = 700 mL = 0,7 liter. Drum pertama dituang 6 kali, kedua 5 kali. Latihan: Tangki 64 liter dan 48 liter dikuras dengan ember berkapasitas sama dan maksimal; berapa kapasitas ember dan total kali tuang? (Kunci: 16 liter, total 4 + 3 = 7 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kombinasi penakaran dua wadah berbeda ukuran (persamaan Diophantine ax + by = c).</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Subbab 4.A dalam hal konversi satuan metrik dan merujuk Burton (2011), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan banyak kali tuang (6 + 5 = 11) sebagai kapasitas ember, atau sebaliknya.</p>

  </details>

  <details>
  <summary><h3>D. Membagi luas persegi panjang menjadi petak persegi terbesar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan pembagian panjang dan lebar bidang dua dimensi dengan ukuran sisi persegi maksimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan panjang sisi persegi terbesar yang dapat menutup tepat suatu bidang persegi panjang p × l tanpa pemotongan ubin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sisi persegi s membagi panjang p dan lebar l sekaligus</li>
    <li>Penghitungan jumlah ubin persegi = (p/s) × (l/s)</li>
    <li>Kaitan geometris dengan metode pengurangan berulang Euclid</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah persegi panjang berukuran p × l (p, l ∈ Z+) dapat dipartisi tepat oleh ubin persegi berukuran s × s jika dan hanya jika s | p dan s | l. Ukuran s maksimal adalah FPB(p, l).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Samakan satuan p dan l; 2) Hitung s = FPB(p, l); 3) Hitung banyak persegi = (p / s) × (l / s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lantai berukuran 360 cm × 240 cm akan dipasang ubin persegi identik terbesar tanpa memotong ubin. Sisi ubin s = FPB(360, 240) = 120 cm. Banyak ubin yang diperlukan = (360/120) × (240/120) = 3 × 2 = 6 ubin. Latihan: Papan 105 cm × 75 cm dipotong menjadi petak persegi terbesar yang sama ukuran; berapa ukuran sisi dan banyak petaknya? (Kunci: sisi 15 cm, 7 × 5 = 35 petak).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ubin persegi (s × s) dengan orientasi sejajar sisi bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi geometris langsung bagi Algoritma Euclid yang dibahas pada Bab 5 dan Bab 10 (Knuth, TAOCP Vol. 2, 1997, §4.5.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung banyak ubin dengan (p + l)/s alih-alih (p/s) × (l/s).</p>

  </details>

  <details>
  <summary><h3>E. Kendala panjang minimum atau maksimum potongan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menangani kasus ketika panjang potongan terbesar (FPB) melanggar batas teknis panjang potongan yang diperbolehkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih faktor dari FPB sebagai panjang potongan pengganti jika FPB terlalu besar atau terlalu kecil terhadap spesifikasi teknis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangani batas atas panjang potongan (L ≤ L_maks)</li>
    <li>Mengecek kelayakan batas bawah panjang potongan (L ≥ L_min)</li>
    <li>Menentukan kondisi tidak ada solusi bila seluruh pembagi gagal memenuhi rentang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika potongan harus berukuran seragam dalam rentang [L_min, L_maks], maka ukuran k yang sah adalah k ∈ D(FPB(a, b)) dengan L_min ≤ k ≤ L_maks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a, b); 2) Daftarkan faktor dari d; 3) Saring faktor k yang memenuhi L_min ≤ k ≤ L_maks; 4) Ambil nilai k terbesar dalam rentang tersebut bila diminta potongan terpanjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kayu 180 cm dan 120 cm dipotong sama panjang, tetapi panjang maksimal tiap potongan harus ≤ 40 cm. FPB(180, 120) = 60 cm (melebihi 40 cm). Faktor dari 60 adalah 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60. Yang terbesar ≤ 40 cm adalah 30 cm (total 6 + 4 = 10 potong). Latihan: Untuk tali 144 cm dan 96 cm dengan syarat panjang potongan ≤ 30 cm, berapa panjang maksimalnya? (Kunci: FPB=48, faktor terbesar ≤ 30 adalah 24 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh bahan tetap harus habis tanpa sisa; jika sisa diperbolehkan, aturan berubah ke Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi ide kendala wadah dari Subbab 2.B ke domain panjang kontinu dan menutup Bab 4 sebelum masuk teknik hitung FPB dua bilangan di Bab 5 (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong sepanjang L_maks (40 cm) secara paksa sehingga menyisakan potongan pendek 20 cm dan 0 cm yang tidak seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: FPB dua bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga metode sistematis menghitung FPB dua bilangan—daftar faktor, faktorisasi prima, dan Algoritma Euclid—beserta efisiensi masing-masing.</p>

  <details>
  <summary><h3>A. Metode daftar faktor persekutuan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memformalkan cara sistematis mendaftar pasangan faktor hingga √n agar tidak ada pembagi yang terlewat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan seluruh faktor dari dua bilangan kecil menggunakan batas akar kuadrat √n dan mengambil irisannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik berpasangan (d, n/d) untuk d ≤ √n</li>
    <li>Mengurutkan faktor dan mencari irisan terbesar</li>
    <li>Batas efisiensi metode daftar faktor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d | n, maka n/d juga merupakan faktor dari n, dan salah satu dari keduanya pasti ≤ √n. Oleh karena itu, pencarian faktor cukup dilakukan untuk 1 ≤ d ≤ ⌊√n⌋.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji d = 1, 2, ..., ⌊√a⌋ untuk mencatat pasangan (d, a/d); 2) Lakukan hal yang sama pada b (atau cukup uji faktor dari min(a, b) yang lebih kecil); 3) Pilih bilangan terbesar yang muncul di kedua himpunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mencari FPB(72, 108) via daftar faktor 72 (√72 ≈ 8,48): pasangan (1,72), (2,36), (3,24), (4,18), (6,12), (8,9). Uji ke 108 dari yang terbesar: 72 ∤ 108, 36 | 108 (108 = 36×3). Jadi FPB(72, 108) = 36. Latihan: Cari FPB(56, 98) dengan uji faktor dari bilangan yang lebih kecil! (Kunci: faktor 56 dari atas: 56, 28, ...; 28 ∤ 98, 14 | 98 → FPB = 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Direkomendasikan untuk bilangan ≤ 200; tidak efisien untuk bilangan ribuan atau prima besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan metode intuitif Bab 1–4 sebelum beralih ke faktorisasi prima (Subbab 5.B), selaras dengan Marecek dkk. (2020), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti terlalu dini sebelum √n atau lupa mencatat pasangan kuosien n/d sehingga faktor besar terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Metode faktorisasi prima dan pangkat terkecil</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan faktorisasi prima (dari Buku 12) secara khusus untuk menghitung FPB dua bilangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FPB(a, b) dengan mengambil faktor prima persekutuan berpangkat terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi kanonik a = ∏ p_i^{α_i} dan b = ∏ p_i^{β_i}</li>
    <li>Aturan FPB: min(α_i, β_i) untuk setiap prima p_i</li>
    <li>Mengapa prima yang hanya muncul di satu bilangan bernilai p^0 = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = ∏ p_i^{α_i} dan b = ∏ p_i^{β_i} dengan α_i, β_i ≥ 0, maka FPB(a, b) = ∏ p_i^{min(α_i, β_i)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan a dan b ke bentuk pangkat prima; 2) Identifikasi bilangan prima yang muncul di keduanya; 3) Untuk tiap prima bersama, ambil pangkat terkecil min(α_i, β_i); 4) Kalikan seluruh hasil pangkat tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 252 = 2^2 × 3^2 × 7 dan 198 = 2^1 × 3^2 × 11. Prima bersama hanya 2 dan 3. Pangkat terkecil: 2^1 = 2^1 dan 3^2 = 3^2. Maka FPB(252, 198) = 2 × 9 = 18. Latihan: Hitung FPB dari 360 = 2^3 × 3^2 × 5 dan 540 = 2^2 × 3^3 × 5! (Kunci: 2^2 × 3^2 × 5 = 180).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teknik menyusun pohon faktor dari awal karena sudah dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 12 (Faktorisasi Prima) ke komputasi FPB dan menjadi pembanding terhadap Algoritma Euclid di Subbab 5.C (Rosen, 2011, Ch. 3 (§3.4)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil pangkat terbesar (max) yang seharusnya untuk KPK, atau ikut mengalikan prima yang tidak dimiliki kedua bilangan (seperti 7 dan 11).</p>

  </details>

  <details>
  <summary><h3>C. Metode pembagian tabel (sengkedan) dua kolom</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengajarkan metode pembagian bersama dalam format tabel paralel yang ringkas untuk perhitungan manual.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi pembagian bersusun tabel dua kolom hingga baris terakhir tidak lagi memiliki pembagi persekutuan &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan ketat tabel FPB: pembagi harus membagi habis kedua bilangan sekaligus</li>
    <li>Kondisi berhenti: baris terakhir bersifat koprima</li>
    <li>Mengalikan seluruh pembagi di kolom kiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian tabel adalah reduksi bertahap (a, b) → (a/p, b/p) untuk p | a dan p | b sampai tercapai pasangan (x, y) dengan FPB(x, y) = 1, sehingga FPB(a, b) = ∏ p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis a dan b bersebelahan; 2) Cari pembagi p &gt; 1 yang membagi habis keduanya (tidak harus prima, boleh faktor jelas seperti 10 atau 6); 3) Bagi keduanya dan tulis hasilnya di baris baru; 4) Ulangi hingga tidak ada lagi pembagi bersama; 5) Kalikan seluruh p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel untuk (168, 252): bagi 2 → (84, 126); bagi 2 → (42, 63); bagi 3 → (14, 21); bagi 7 → (2, 3). Berhenti karena FPB(2, 3) = 1. Jadi FPB(168, 252) = 2 × 2 × 3 × 7 = 84. Latihan: Gunakan metode tabel untuk mencari FPB(180, 270)! (Kunci: bagi 10 → (18,27); bagi 9 → (2,3); FPB = 10 × 9 = 90).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan ketelitian agar tidak ikut memasukkan pembagi yang hanya membagi satu kolom (seperti pada tabel KPK).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani faktorisasi prima (Subbab 5.B) dengan teknik cepat pengurangan/pembagian Euclid di Subbab 5.D (Kemendikdasmen RI, Modul FPB/KPK) (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan bilangan yang tidak habis dibagi lalu tetap membagi kolom sebelahnya, yang merupakan prosedur KPK bukan FPB.</p>

  </details>

  <details>
  <summary><h3>D. Algoritma Euclid untuk dua bilangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan Algoritma Euclid melalui pembagian bersisa berulang untuk menangani bilangan besar tanpa pemfaktoran prima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan Algoritma Euclid langkah demi langkah dan membaca sisa tak-nol terakhir sebagai FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lema reduksi Euclid: FPB(a, b) = FPB(b, a mod b)</li>
    <li>Rantai pembagian a = b·q_1 + r_1 hingga r_k = 0</li>
    <li>Keunggulan waktu eksekusi pada bilangan besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lema Euclid menyatakan bahwa jika a = b·q + r dengan b &gt; 0, maka D(a, b) = D(b, r), sehingga FPB(a, b) = FPB(b, r). Algoritma berakhir saat sisa bernilai 0, dan pembagi terakhir adalah FPB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun a ≥ b &gt; 0; 2) Hitung sisa r = a mod b; 3) Jika r = 0, berhenti dan laporkan b sebagai FPB; 4) Jika r &gt; 0, ganti (a, b) ← (b, r) dan ulangi langkah 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari FPB(462, 198). 462 = 198×2 + 66; 198 = 66×3 + 0. Sisa 0 tercapai, pembagi terakhir ialah 66. Latihan: Hitung FPB(629, 259) dengan Algoritma Euclid! (Kunci: 629 = 259×2 + 111; 259 = 111×2 + 37; 111 = 37×3 + 0 → FPB = 37).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencarian FPB; versi diperluas (Extended Euclidean Algorithm untuk koefisien Bézout) dibatasi pada pengantar soal cerita di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk langsung Euclid's Elements Book VII Prop. 2 (Heath, 1956) serta Burton (2011), §2.4, dan menyiapkan perbandingan pemilihan metode di Subbab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil bagi q terakhir (seperti 3) sebagai FPB, bukan pembagi/sisa tak-nol terakhir (66 atau 37).</p>

  </details>

  <details>
  <summary><h3>E. Memilih metode FPB yang paling efisien</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyusun panduan keputusan praktis dalam memilih di antara metode daftar, pohon/tabel, dan Algoritma Euclid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode hitung FPB tercepat sesuai ukuran dan karakteristik pasangan bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria ukuran bilangan: &lt; 100, ratusan komposit, dan &gt; 500 atau berfaktor prima besar</li>
    <li>Kasus khusus di mana Euclid jauh lebih unggul daripada faktorisasi (mis. 629 dan 259)</li>
    <li>Uji silang hasil menggunakan dua metode berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas langkah Algoritma Euclid dibatasi oleh Teorema Lamé: jumlah pembagian tidak melebihi 5 kali jumlah digit desimal bilangan yang lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a, b ≤ 60 atau mudah dikenali, gunakan faktorisasi/tabel; 2) Jika selisih |a - b| kecil, uji faktor dari |a - b| atau langsung 1–2 langkah Euclid; 3) Jika bilangan besar atau sulit difaktorkan, wajib pakai Algoritma Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk (1003, 944), faktorisasi prima sulit karena 1003 = 17×59 dan 944 = 16×59. Dengan Euclid: 1003 = 944×1 + 59; 944 = 59×16 + 0 → FPB = 59 hanya dalam 2 langkah! Latihan: Tentukan metode terbaik dan hitung FPB(899, 841)! (Kunci: Euclid → 899 = 841×1 + 58; 841 = 58×14 + 29; 58 = 29×2 + 0 → FPB = 29).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas asimtotik Big-O hanya disebut sebatas intuisi jumlah langkah, bukan analisis algoritmik ilmu komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan perluasan metode ke tiga bilangan pada Bab 6 (Knuth, TAOCP Vol. 2, 1997, §4.5.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pohon faktor pada bilangan seperti 1003 atau 899 sehingga membuang waktu menguji pembagi prima hingga 29 atau 31.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: FPB tiga bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas konsep pembagian rata ke tiga himpunan atau lebih menggunakan sifat asosiatif, faktorisasi prima, tabel tiga kolom, dan Euclid beruntun.</p>

  <details>
  <summary><h3>A. Sifat asosiatif FPB tiga bilangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan dan menerapkan pengurangan masalah tiga bilangan menjadi dua kali operasi FPB dua bilangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FPB(a, b, c) menggunakan sifat asosiatif FPB(FPB(a, b), c) dalam urutan yang paling menguntungkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ringkas kesetaraan FPB(a, b, c) = FPB(FPB(a, b), c) = FPB(a, FPB(b, c))</li>
    <li>Memilih dua bilangan terkecil atau berselisih terkecil lebih dulu</li>
    <li>Mengapa FPB berpasangan saja tidak cukup tanpa menggabungkan ketiganya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b, c ∈ Z+, pembagi persekutuan ketiganya memenuhi D(a, b, c) = D(a) ∩ D(b) ∩ D(c) = D(FPB(a, b), c), sehingga FPB(a, b, c) = FPB(FPB(a, b), c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih pasangan (a, b) yang paling mudah dihitung (mis. paling kecil); 2) Hitung d_1 = FPB(a, b); 3) Hitung hasil akhir d = FPB(d_1, c); 4) Jika d_1 = 1, langsung simpulkan FPB(a, b, c) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung FPB(144, 96, 108). Mulai dari pasangan (96, 108): FPB(96, 108) = 12. Lalu FPB(12, 144) = 12. Latihan: Hitung FPB(75, 125, 90) dengan memulai dari pasangan (75, 90)! (Kunci: FPB(75,90)=15; FPB(15,125) = 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas FPB himpunan tak-hingga; dibatasi pada n bilangan bulat positif berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan teknik dua bilangan Bab 5 ke dimensi tiga bilangan (Niven, Zuckerman, &amp; Montgomery, 1991, §1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira FPB(a, b, c) dapat diperoleh dengan menjumlahkan atau mengambil maksimum dari FPB(a,b), FPB(b,c), dan FPB(a,c).</p>

  </details>

  <details>
  <summary><h3>B. Faktorisasi prima dan tabel sengkedan tiga kolom</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih penggunaan tabel pembagian tiga kolom dan pangkat prima terkecil secara serentak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan FPB tiga bilangan secara serempak lewat faktorisasi prima maupun pembagian tabel tiga kolom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ketat pembagi tabel tiga kolom: membagi habis ketiga kolom sekaligus</li>
    <li>Aturan min(α_i, β_i, γ_i) pada faktorisasi prima</li>
    <li>Jebakan faktor yang hanya membagi dua dari tiga bilangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = ∏ p_i^{α_i}, b = ∏ p_i^{β_i}, c = ∏ p_i^{γ_i}, maka FPB(a, b, c) = ∏ p_i^{min(α_i, β_i, γ_i)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis a, b, c dalam tiga kolom; 2) Cari pembagi p &gt; 1 yang membagi habis ketiga angka; 3) Bagi ketiga kolom dan catat hasilnya; 4) Berhenti begitu tidak ada lagi pembagi yang membagi ketiganya sekaligus (meski dua di antaranya masih punya faktor bersama); 5) Kalikan seluruh p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari FPB(84, 126, 210). Bagi 2 → (42, 63, 105); bagi 3 → (14, 21, 35); bagi 7 → (2, 3, 5). Berhenti. FPB = 2×3×7 = 42. Latihan: Cari FPB(90, 135, 180) dengan tabel tiga kolom! (Kunci: bagi 5 → (18,27,36); bagi 9 → (2,3,4); FPB = 45).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada titik berhenti (misal (2, 3, 4)), tidak boleh membagi 2 dan 4 dengan 2 karena 3 tidak habis dibagi 2.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 5.B dan 5.C ke tiga kolom, merujuk Marecek dkk. (2020), §2.4–2.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membagi baris (2, 3, 4) dengan 2 sehingga menghasilkan FPB yang dua kali lipat terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Koprima himpunan vs koprima berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan kasus ketika tiga bilangan koprima secara keseluruhan padahal dua di antaranya masih memiliki faktor bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan himpunan saling prima (mutually coprime) dari himpunan saling prima berpasangan (pairwise coprime).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi FPB(a, b, c) = 1 (mutually coprime)</li>
    <li>Definisi FPB(a, b) = FPB(b, c) = FPB(a, c) = 1 (pairwise coprime)</li>
    <li>Contoh tandingan seperti (6, 10, 15)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga bilangan (a, b, c) disebut saling prima secara keseluruhan jika FPB(a, b, c) = 1, dan disebut saling prima berpasangan jika FPB(a, b) = FPB(b, c) = FPB(a, c) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji FPB pasangan pertama; 2) Jika FPB(a, b) &gt; 1, jangan langsung menyimpulkan FPB(a, b, c) &gt; 1—uji FPB(FPB(a, b), c); 3) Jika hasilnya 1, ketiganya koprima secara keseluruhan meski tidak berpasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjau tripel (6, 10, 15). FPB(6, 10) = 2, FPB(10, 15) = 5, FPB(6, 15) = 3, namun FPB(6, 10, 15) = FPB(2, 15) = 1. Artinya 6 bola merah, 10 biru, 15 hijau hanya bisa dijadikan 1 paket seragam! Latihan: Selidiki apakah (12, 18, 25) koprima keseluruhan atau berpasangan! (Kunci: FPB(12,18)=6, FPB(6,25)=1, jadi koprima keseluruhan saja).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi tiga bilangan; pendalaman sifat bilangan koprima dua bilangan ada di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kegagalan intuisi 'masing-masing pasangan punya faktor bersama maka ketiganya pasti bisa dibagi rata', merujuk Rosen (2011), Ch. 3 (§3.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena FPB(12, 18) = 6, maka FPB(12, 18, 25) pasti lebih dari 1.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi pembagian rata tiga jenis barang dan bahan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerapkan FPB tiga bilangan pada paket bantuan, pemotongan tiga batang bahan, dan pembagian tim tiga kategori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah pembagian rata tiga kategori objek sekaligus hingga rincian komposisi tiap kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan paket tiga jenis (makanan, alat tulis, pakaian)</li>
    <li>Pemotongan tiga ukuran pipa berbeda menjadi panjang sama maksimal</li>
    <li>Verifikasi sisa nol untuk ketiga kategori</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga besaran (a, b, c) bersatuan sama, banyak kelompok terbanyak atau panjang potongan maksimal adalah d = FPB(a, b, c), dengan hasil bagi berturut-turut a/d, b/d, dan c/d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan satuan a, b, c seragam; 2) Hitung d = FPB(FPB(a, b), c); 3) Hitung bagian tiap kategori: a/d, b/d, c/d; 4) Cek FPB(a/d, b/d, c/d) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga gulung kabel sepanjang 2,4 m, 3,6 m, dan 4,2 m dipotong sama panjang maksimal. Dalam cm: 240, 360, 420. FPB(240, 360) = 120, FPB(120, 420) = 60 cm. Total potongan = 4 + 6 + 7 = 17 potong. Latihan: 112 kue nastar, 140 kastengel, dan 84 putri salju dikemas ke toples identik terbanyak. Berapa toples dan isi tiap toples? (Kunci: 28 toples, isi 4 nastar, 5 kastengel, 3 putri salju).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus empat bilangan atau lebih mengikuti pola asosiatif yang sama tanpa bab terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konversi satuan Bab 4 dengan teknik tiga bilangan Subbab 6.A–6.B (Kemendikdasmen RI, Modul FPB/KPK) (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonversi hanya dua ukuran kabel ke sentimeter dan membiarkan ukuran ketiga tetap dalam meter.</p>

  </details>

  <details>
  <summary><h3>E. Perluasan ke empat bilangan atau lebih</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana strategi asosiatif dan penyaringan cepat bekerja untuk empat himpunan barang atau lebih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas perhitungan FPB untuk 4–5 bilangan secara efisien dengan memulai dari selisih atau bilangan terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Generalisasi FPB(a_1, ..., a_n) = FPB(FPB(a_1, ..., a_{n-1}), a_n)</li>
    <li>Strategi 'pivot terkecil': memfaktorkan bilangan terkecil saja lalu mengujinya ke seluruh daftar</li>
    <li>Penghentian cepat bila FPB sementara mencapai 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan berhingga {a_1, a_2, ..., a_n} ⊂ Z+, berlaku FPB(a_1, ..., a_n) ≤ min(a_1, ..., a_n) dan bersifat monoton tidak naik saat elemen baru ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan atau temukan elemen terkecil m = min(a_i); 2) Uji atau hitung FPB dari dua elemen terkecil; 3) Lanjutkan reduksi FPB dengan elemen berikutnya; 4) Berhenti seketika jika d = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari FPB(120, 84, 156, 48). Mulai dari terkecil 48 dan 84: FPB(48, 84) = 12. Uji 12 ke 120 (habis) dan 156 (156 = 12×13). Jadi FPB = 12. Latihan: Hitung FPB(72, 108, 144, 90)! (Kunci: FPB(72,90)=18; 18|108 dan 18|144 → FPB = 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi struktur data array pemrograman untuk n sangat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan FPB multi-bilangan dan mempersiapkan kasus khusus dengan sisa pembagian seragam pada Bab 7 (Burton, 2011, §2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai perhitungan dari dua bilangan terbesar sehingga melakukan langkah pembagian yang lebih panjang daripada jika dimulai dari elemen terkecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: FPB dan sisa yang sama</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas teknik menemukan pembagi terbesar apabila dua atau tiga bilangan menghasilkan sisa pembagian yang sama (r &gt; 0), baik saat nilai sisa diketahui maupun tidak diketahui.</p>

  <details>
  <summary><h3>A. Mengurangi bilangan dengan sisa yang diketahui</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan prinsip pengurangan a - r dan b - r sebelum menghitung FPB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah soal pembagian bersisa seragam r menjadi soal pembagian tanpa sisa pada pasangan (a - r, b - r).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi a = d·q_1 + r menjadi d | (a - r)</li>
    <li>Syarat wajib d &gt; r agar r benar-benar menjadi sisa yang sah</li>
    <li>Penerapan pada pembagian barang dengan sisa cadangan yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat d membagi a dan b dengan sisa sama r (0 ≤ r &lt; d) jika dan hanya jika d | (a - r) dan d | (b - r) dengan syarat d &gt; r. Pembagi terbesarnya adalah FPB(a - r, b - r), asalkan hasilnya &gt; r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangkan sisa r dari setiap bilangan: a' = a - r dan b' = b - r; 2) Hitung d = FPB(a', b'); 3) Pastikan d &gt; r; jika d ≤ r, tidak ada pembagi yang memenuhi sisa r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 67 apel dan 95 jeruk dibagikan rata kepada sejumlah anak terbanyak sehingga masing-masing jenis bersisa 4 buah. a' = 67 - 4 = 63, b' = 95 - 4 = 91. FPB(63, 91) = 7. Cek: 7 &gt; 4 (sah), 67 = 7×9 + 4 dan 95 = 7×13 + 4. Latihan: 125 permen dan 161 cokelat dibagi rata hingga masing-masing bersisa 5; berapa penerima terbanyak? (Kunci: FPB(120, 156) = 12 anak, karena 12 &gt; 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada sisa r yang bernilai sama untuk seluruh bilangan; kasus sisa berbeda-beda (r_1 ≠ r_2) dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep sisa dari Buku 10 dan memperluas teknik FPB Bab 5 ke kasus residu seragam (Burton, 2011, §2.2 &amp; §4.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung FPB(a, b) lebih dulu baru dikurangi r, atau menerima nilai FPB ≤ r yang mustahil menghasilkan sisa r.</p>

  </details>

  <details>
  <summary><h3>B. Mencari pembagi dengan sisa sama yang tidak diketahui</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memaparkan trik selisih berpasangan |a - b| untuk mengeliminasi sisa r yang tidak disebutkan dalam soal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pembagi terbesar yang menyisakan residu sama pada tiga bilangan tanpa mengetahui nilai residu itu di awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghapusan r: (a - r) - (b - r) = a - b</li>
    <li>Sifat d | (b - a), d | (c - b), dan d | (c - a)</li>
    <li>Menghitung FPB dari selisih-selisih positif lalu memeriksa sisa aktualnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a ≡ b ≡ c (mod d) dengan sisa yang sama r, maka d membagi setiap selisih berpasangan: d | (b - a), d | (c - b), dan d | (c - a). Oleh karena itu, nilai terbesar d adalah FPB(|b - a|, |c - b|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan bilangan a &lt; b &lt; c; 2) Hitung selisih s_1 = b - a dan s_2 = c - b; 3) Hitung d = FPB(s_1, s_2); 4) Hitung sisa aktual r = a mod d dan pastikan r &gt; 0 (atau ≥ 0 sesuai soal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 43, 91, dan 183 dibagi oleh d menghasilkan sisa yang sama. Hitung s_1 = 91 - 43 = 48 dan s_2 = 183 - 91 = 92. FPB(48, 92) = 4. Cek: 43 = 4×10 + 3, 91 = 4×22 + 3, 183 = 4×45 + 3 (semua sisa 3!). Latihan: Tentukan pembagi terbesar yang membuat 55, 127, dan 175 bersisa sama! (Kunci: s_1 = 72, s_2 = 48 → FPB(72,48) = 24, sisa = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan minimal tiga bilangan jika sisa tidak diketahui; untuk dua bilangan tanpa sisa diketahui, selisih |b - a| sendiri sudah menjadi pembagi terbesar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Subbab 7.A dengan sifat keterbagian selisih pada kongruensi (Rosen, 2011, Ch. 4 (§4.1)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung FPB(a, b, c) langsung padahal a, b, c tidak habis dibagi oleh d.</p>

  </details>

  <details>
  <summary><h3>C. Syarat batas sisa r terhadap pembagi d</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji kasus batas ketika FPB(a - r, b - r) lebih kecil atau sama dengan sisa r yang diminta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi apakah suatu masalah pembagian bersisa r memiliki solusi sah atau tidak memiliki solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakmungkinan sisa r ≥ d dalam algoritma pembagian</li>
    <li>Mengenali kapan d = FPB(a - r, b - r) masih memenuhi d &gt; r</li>
    <li>Kasus di mana seluruh pembagi persekutuan gagal melampaui r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar r menjadi sisa pembagian oleh d, harus berlaku 0 ≤ r &lt; d. Jika FPB(a - r, b - r) ≤ r, maka tidak ada bilangan bulat positif d mana pun yang dapat menyisakan r saat membagi a dan b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a - r, b - r); 2) Bandingkan d dengan r; 3) Jika d &gt; r, solusi valid (dan pembagi lain yang valid adalah faktor k dari d dengan k &gt; r); 4) Jika d ≤ r, nyatakan tidak ada solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bisakah 26 dan 38 dibagi bilangan d dengan sisa 6? Kurangi 6: 20 dan 32. FPB(20, 32) = 4. Karena 4 ≤ 6, pembagian bersisa 6 mustahil! (Pembagian 26 oleh 4 bersisa 2, bukan 6). Latihan: Ujilah apakah 53 dan 89 dapat dibagi d hingga keduanya bersisa 9! (Kunci: FPB(44, 80) = 4 ≤ 9, mustahil).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagian bulat baku dengan sisa non-negatif 0 ≤ r &lt; d.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan syarat algoritma pembagian dari Subbab 1.B dan 7.A (Niven dkk., 1991, Teorema 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab d = 4 tanpa menguji balik 26 mod 4, sehingga tidak sadar bahwa sisa 6 mustahil dihasilkan oleh pembagi 4.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan seluruh pembagi yang menghasilkan sisa seragam</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mencari bukan hanya pembagi terbesar, tetapi seluruh pembagi kandidat yang memenuhi syarat sisa r.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar seluruh bilangan bulat d yang membagi a dan b dengan sisa seragam r.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyaring faktor dari FPB(a - r, b - r) yang lebih besar dari r</li>
    <li>Menghitung jumlah pembagi sah ketika terdapat kendala tambahan</li>
    <li>Verifikasi tiap kandidat secara langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan seluruh pembagi sah untuk sisa r adalah S = {k ∈ D(FPB(a - r, b - r)) : k &gt; r}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d_maks = FPB(a - r, b - r); 2) Daftarkan semua faktor positif dari d_maks; 3) Buang faktor ≤ r; 4) Sisa faktor adalah seluruh nilai d yang memenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari semua bilangan yang membagi 75 dan 123 dengan sisa 3. 75 - 3 = 72, 123 - 3 = 120. FPB(72, 120) = 24. Faktor 24 adalah {1,2,3,4,6,8,12,24}. Yang &gt; 3 ialah {4, 6, 8, 12, 24}. Latihan: Tentukan semua pembagi yang menyisakan 5 saat membagi 65 dan 101! (Kunci: FPB(60,96)=12, faktor &gt; 5 adalah 6, 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sisa seragam tunggal r; sistem dengan sisa berbeda memakai Teorema Sisa Tiongkok di cabang teori bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik himpunan faktor Bab 2 dengan masalah sisa Bab 7 (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut memasukkan faktor yang sama dengan r (seperti 3 pada contoh di atas) ke dalam daftar solusi.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi pembagian bersisa seragam pada inventaris</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengontekstualisasikan soal sisa seragam ke penyimpanan stok cadangan atau sampel uji mutu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan masalah distribusi barang yang menyisakan jumlah cadangan seragam per kategori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menginterpretasikan frasa 'selalu tersisa k unit di tiap jenis barang'</li>
    <li>Menyisihkan stok cadangan sebelum membagi rata</li>
    <li>Menyajikan laporan paket terdistribusi dan stok tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Stok terdistribusi bersih untuk kategori i adalah a_i' = a_i - r, sedangkan r tetap disimpan sebagai cadangan seragam di gudang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi sisa seragam r; 2) Hitung stok bersih a_i' = a_i - r; 3) Hitung jumlah penerima d = FPB(a_1', a_2', ...); 4) Cek d &gt; r; 5) Laporkan isi per penerima a_i'/d dan total cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laboratorium memiliki 92 botol reagen A dan 116 botol reagen B. Diinginkan masing-masing tersisa 2 botol sebagai arsip, sisanya dibagi rata ke kelompok praktikum terbanyak. Stok bersih: 90 dan 114. FPB(90, 114) = 6 kelompok (masing-masing 15 A dan 19 B, sisa arsip masing-masing 2). Latihan: 130 buku fiksi dan 178 buku sains dibagi rata ke kelas terbanyak dengan menyisakan 10 buku tiap jenis di perpustakaan. Berapa kelas maksimal? (Kunci: FPB(120,168) = 24 kelas, karena 24 &gt; 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi cadangan harus seragam (sama banyak) untuk semua kategori; cadangan berbeda dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menyiapkan perbandingan dengan kasus kelipatan langsung pada Bab 8 (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah jumlah kelas ≤ cadangan (jika misal sisa 10 tetapi FPB hanya 8, pembagian tidak mungkin menyisakan tepat 10 tanpa melanggar definisi sisa, meski dalam inventaris fisik 8 kelompok masing-masing masih bisa terjadi jika sisa sengaja ditahan—pembeda antara 'sisa pembagian' dan 'disisihkan di awal' harus ditegaskan).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: FPB ketika satu bilangan kelipatan yang lain</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kasus spesial FPB(a, k·a) = a yang sering muncul dalam praktik dan mempercepat penyelesaian soal tanpa perhitungan panjang.</p>

  <details>
  <summary><h3>A. Bukti dan makna FPB(a, k·a) = a</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan secara langsung bahwa jika a membagi b, maka FPB(a, b) sama dengan a.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi a | b dan langsung menetapkan FPB(a, b) = a tanpa memfaktorkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa a tidak mungkin memiliki pembagi &gt; a</li>
    <li>Mengapa a otomatis membagi dirinya sendiri dan kelipatannya k·a</li>
    <li>Aplikasi pada pembagian paket dengan rasio 1 : k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang a, b ∈ Z+, jika a | b (yakni b = k·a untuk suatu k ∈ Z+), maka FPB(a, b) = a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah bilangan lebih besar b habis dibagi bilangan lebih kecil a (b mod a == 0); 2) Jika ya, tetapkan FPB(a, b) = a; 3) Komposisi per paket ialah 1 unit jenis pertama dan k = b/a unit jenis kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 28 botol sirup dan 112 kue kering dibagi rata ke paket terbanyak. Karena 112 = 4 × 28, maka 28 | 112 sehingga FPB(28, 112) = 28 paket (tiap paket 1 sirup dan 4 kue). Latihan: Hitung FPB(45, 315) dan FPB(19, 133) tanpa pohon faktor! (Kunci: 315 = 7×45 → 45; 133 = 7×19 → 19).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk a &gt; 0; jika a = 0 maka FPB(0, b) = |b| (dibahas sebagai batas definisi di Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perhitungan Bab 5 dan menjadi kasus basis Algoritma Euclid ketika sisa pertama r_1 = 0 (Rosen, 2011, Ch. 3 (§3.3)).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membuat pohon faktor panjang untuk 45 dan 315 lalu salah mengalikan pangkat prima, padahal 45 langsung membagi 315.</p>

  </details>

  <details>
  <summary><h3>B. Kasus tiga bilangan dengan satu elemen pembagi lainnya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperluas aturan kelipatan ke himpunan tiga bilangan atau lebih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji elemen terkecil m terhadap seluruh bilangan lain dalam himpunan untuk langsung menyimpulkan FPB = m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji cepat: jika m | b dan m | c, maka FPB(m, b, c) = m</li>
    <li>Apa yang terjadi jika m membagi b tetapi tidak membagi c</li>
    <li>Penghematan langkah pada pembagian logistik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam himpunan {a_1, a_2, ..., a_n} dengan elemen minimum m = min(a_i), berlaku FPB(a_1, ..., a_n) = m jika dan hanya jika m | a_i untuk setiap i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih bilangan terkecil m; 2) Bagi setiap bilangan lain dengan m; 3) Jika semua bersisa 0, FPB = m; 4) Jika ada satu yang bersisa r &gt; 0, ganti soal menjadi FPB(m, r, ...) sesuai Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan FPB(36, 108, 180). Elemen terkecil adalah 36. Cek: 108 = 3×36 dan 180 = 5×36. Semua habis dibagi 36, sehingga FPB = 36. Latihan: Ujilah FPB(24, 96, 150) menggunakan elemen terkecil 24! (Kunci: 24 | 96, tetapi 150 = 24×6 + 6 → FPB(24, 6) = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berarti elemen terkecil selalu menjadi FPB jika ada satu anggota yang bukan kelipatannya.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat strategi 'pivot terkecil' dari Subbab 6.E (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat 24 | 96 lalu langsung menyimpulkan FPB(24, 96, 150) = 24 tanpa memeriksa 150.</p>

  </details>

  <details>
  <summary><h3>C. Rasio 1 : k dalam pengemasan dan pemotongan bahan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas implikasi fisik ketika satu bahan menjadi satuan dasar (1 bagian) terhadap bahan lain (k bagian).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan paket 1 : k serta menghitung total potongan saat satu batang bahan dibiarkan utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batang terpendek tidak dipotong sama sekali (0 irisan)</li>
    <li>Batang lebih panjang dipotong menjadi k bagian sepanjang batang terpendek</li>
    <li>Contoh aplikasi pada kerangka rak atau paket alat tulis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika panjang L_2 = k·L_1, maka ukuran potongan maksimal adalah L_1, sehingga batang L_1 memerlukan 0 pemotongan dan batang L_2 memerlukan (k - 1) pemotongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah L_2 / L_1 = k bulat; 2) Tetapkan panjang potongan = L_1; 3) Total potongan = 1 + k; 4) Total pemotongan = k - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipa sepanjang 1,2 m dan 4,8 m dipotong sama panjang maksimal. Karena 480 = 4 × 120, panjang potongan = 120 cm (1,2 m). Pipa 1,2 m dibiarkan utuh (0 potong), pipa 4,8 m dipotong 3 kali menjadi 4 bagian, total 5 batang pipa 1,2 m. Latihan: Tali 75 cm dan 3 m dipotong sama panjang maksimal; berapa kali pemotongan yang terjadi? (Kunci: 300 = 4×75 → 3 kali pemotongan, total 5 bagian).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kasus kelipatan bulat sempurna tanpa toleransi sambungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan kelipatan Bab 8 dengan perhitungan irisan bahan pada Subbab 4.B (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membagi dua batang menjadi potongan lebih kecil (mis. 60 cm) padahal 120 cm sudah membagi rata keduanya.</p>

  </details>

  <details>
  <summary><h3>D. Mengenali pola kelipatan tersembunyi melalui faktor prima</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih deteksi kondisi a | b saat bilangan disajikan dalam bentuk perkalian atau faktorisasi prima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan a | b secara langsung dari bentuk pangkat prima tanpa mengalikan bilangan ke bentuk desimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pangkat: a | b jika dan hanya jika α_i ≤ β_i untuk setiap prima p_i</li>
    <li>Mengenali FPB(a, b) = a dalam notasi eksponen</li>
    <li>Penerapan pada bilangan besar dalam bentuk faktor prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = ∏ p_i^{α_i} dan b = ∏ p_i^{β_i}, maka a | b ekuivalen dengan α_i ≤ β_i untuk semua i, yang langsung memberikan min(α_i, β_i) = α_i dan FPB(a, b) = a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan eksponen setiap faktor prima p_i pada a dan b; 2) Jika seluruh eksponen di a tidak melebihi eksponen di b, tetapkan FPB = a; 3) Tidak perlu menghitung nilai desimalnya terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan A = 2^3 × 3^2 × 5 = 360 dan B = 2^4 × 3^2 × 5^2 × 7 = 25200. Karena eksponen A (3,2,1,0) ≤ eksponen B (4,2,2,1), maka A | B dan FPB(A, B) = A = 360. Latihan: Tentukan FPB dari P = 2^2 × 5 × 7^2 dan Q = 2^3 × 3 × 5^2 × 7^2 dalam bentuk pangkat prima! (Kunci: P | Q, sehingga FPB = P = 2^2 × 5 × 7^2 = 980).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan bilangan sudah atau mudah dinyatakan dalam bentuk faktorisasi prima.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam aturan pangkat terkecil dari Subbab 5.B (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira A lebih besar dari B atau gagal melihat A | B karena B memiliki faktor prima tambahan seperti 3 atau 7 yang tidak ada di A.</p>

  </details>

  <details>
  <summary><h3>E. Dampak penambahan atau pengurangan kelipatan pada FPB</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menelaah sifat invarian FPB(a, b + k·a) = FPB(a, b) sebagai dasar ketahanan pembagian rata saat satu stok bertambah kelipatan stok lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan sifat FPB(a, b + k·a) = FPB(a, b) untuk menyederhanakan perhitungan atau memprediksi efek penambahan stok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian penjumlahan kelipatan: menambah k·a ke b tidak mengubah FPB</li>
    <li>Kaitan langsung dengan langkah pembagian Euclid b mod a</li>
    <li>Penerapan pada penambahan stok kelipatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang bilangan bulat a, b, dan k, berlaku identitas FPB(a, b) = FPB(a, b + k·a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika b sangat besar dibanding a, kurangkan kelipatan terbesar k·a dari b sehingga tersisa r = b - k·a; 2) Hitung FPB(a, r); 3) Sebaliknya, jika stok B bertambah tepat k kali stok A, jumlah paket maksimal tetap FPB(a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panitia memiliki 24 buku dan 60 pensil (FPB = 12). Jika pensil ditambah 2 × 24 = 48 menjadi 108 pensil, FPB(24, 108) = FPB(24, 60) = 12 (banyak paket tetap 12, hanya jatah pensil per paket naik 2). Latihan: Gunakan sifat invarian untuk menghitung FPB(35, 35×10 + 14)! (Kunci: FPB(35, 14) = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Penambahan harus berupa kelipatan bulat dari bilangan pasangannya; penambahan sembarang dapat mengubah FPB secara drastis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menjadi landasan aljabar untuk bilangan saling prima di Bab 9 serta Algoritma Euclid di Bab 10 (Burton, 2011, Lema 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah stok B sebesar k·A selalu menaikkan jumlah paket maksimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: FPB bilangan saling prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada bilangan saling prima (koprima) di mana FPB(a, b) = 1, beserta ciri-ciri cepat untuk mengenalinya sebelum melakukan pembagian rata.</p>

  <details>
  <summary><h3>A. Definisi koprima dan artinya dalam pembagian rata</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan perbedaan antara 'bilangan prima' dan 'bilangan saling prima (koprima)'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bilangan prima tunggal dengan pasangan bilangan koprima serta menafsirkan konsekuensinya pada pembagian rata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan komposit tetap bisa koprima (mis. 8 dan 15)</li>
    <li>Makna FPB(a, b) = 1: tidak ada pembagi bersama &gt; 1</li>
    <li>Konsekuensi praktis: pembagian rata tanpa sisa hanya membentuk 1 paket tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bilangan bulat positif a dan b disebut saling prima (koprima / relatively prime) jika dan hanya jika FPB(a, b) = 1, yakni 1 adalah satu-satunya faktor persekutuan positif keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah a dan b berbagi faktor prima; 2) Jika irisan himpunan faktor primanya kosong, tetapkan FPB(a, b) = 1; 3) Nyatakan bahwa kedua kumpulan hanya dapat dikemas dalam 1 wadah besar jika harus seragam tanpa sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 8 = 2^3 dan 15 = 3×5 keduanya bilangan komposit, tetapi FPB(8, 15) = 1 karena tidak memiliki faktor prima bersama. Jadi 8 kue dan 15 permen tidak dapat dibagi rata ke lebih dari 1 anak tanpa sisa. Latihan: Tentukan pasangan mana yang koprima: (14, 25) atau (14, 21)! (Kunci: (14, 25) koprima karena FPB = 1, sedangkan FPB(14,21) = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada koprima dua bilangan; perbedaan koprima keseluruhan vs berpasangan telah dibahas pada Subbab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk langsung Euclid's Elements Book VII Def. 12 &amp; Prop. 1 (Heath, 1956) serta Rosen (2011), Ch. 3 (§3.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'saling prima' berarti kedua bilangan harus merupakan bilangan prima.</p>

  </details>

  <details>
  <summary><h3>B. Dua bilangan bulat berurutan selalu koprima</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan sifat FPB(n, n + 1) = 1 dan manfaatnya sebagai aturan deteksi instan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan langsung menyimpulkan FPB(n, n + 1) = 1 untuk setiap bilangan bulat n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti melalui selisih: jika d | n dan d | (n + 1), maka d | ((n + 1) - n) = 1</li>
    <li>Deteksi instan pada bilangan besar (mis. 999 dan 1000)</li>
    <li>Penerapan pada pemotongan atau pengemasan barang berselisih 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n ∈ Z+, berlaku FPB(n, n + 1) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Amati apakah kedua bilangan berselisih 1 (b = a + 1); 2) Jika ya, langsung simpulkan FPB = 1 tanpa menghitung faktorisasi atau Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berapa banyak paket terbanyak untuk 249 buku dan 250 pensil? Karena 250 = 249 + 1, FPB(249, 250) = 1. Hanya 1 paket yang mungkin. Latihan: Hitung FPB(1234, 1235) dan jelaskan alasannya dalam satu kalimat! (Kunci: 1, karena setiap pembagi bersama harus membagi selisihnya 1235 - 1234 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk selisih 1; untuk selisih 2 atau lebih bergantung pada paritas bilangan (Subbab 9.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat keterbagian selisih dari Subbab 8.E untuk menghasilkan jalan pintas terkuat di Bab 9 (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memfaktorkan 249 dan 250 secara panjang padahal keduanya berurutan.</p>

  </details>

  <details>
  <summary><h3>C. Dua bilangan ganjil berurutan dan selisih kecil lainnya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperluas aturan selisih ke pasangan ganjil berurutan (n, n+2) dan pasangan dengan selisih p prima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan kekoprimaan dua bilangan ganjil berurutan dan mengevaluasi pasangan dengan selisih prima kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti FPB(2k + 1, 2k + 3) = 1 (faktor selisih 2 hanya 1 dan 2, sedangkan keduanya ganjil)</li>
    <li>Uji cepat untuk selisih 2 pada bilangan genap (FPB = 2) vs ganjil (FPB = 1)</li>
    <li>Kasus selisih prima p: FPB(a, a + p) hanya bernilai p atau 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a dan b ganjil dengan |a - b| = 2, maka FPB(a, b) = 1. Secara umum, jika |a - b| = p (prima), maka FPB(a, b) = p jika p | a, dan 1 jika p ∤ a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung selisih s = |a - b|; 2) Jika s = 2 dan keduanya ganjil, FPB = 1 (jika keduanya genap, FPB = 2); 3) Jika s = p prima, cek apakah p | a; jika tidak, FPB = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung FPB(135, 137) dan FPB(136, 138). Untuk (135, 137), keduanya ganjil berurutan → FPB = 1. Untuk (136, 138), keduanya genap berselisih 2 → FPB = 2. Untuk (45, 52), selisihnya 7 (prima) dan 7 ∤ 45 → FPB = 1. Latihan: Hitung cepat FPB(201, 203) dan FPB(91, 96)! (Kunci: FPB(201,203) = 1; selisih 96-91=5 dan 5 ∤ 91 → FPB(91,96) = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi keputusan instan bila |a - b| = 1, 2, atau bilangan prima kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 9.B dan memberi teknik penyaringan cepat sebelum menjalankan Euclid di Bab 10 (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua bilangan berselisih 2 memiliki FPB = 1, lupa bahwa dua bilangan genap berselisih 2 memiliki FPB = 2.</p>

  </details>

  <details>
  <summary><h3>D. Dua bilangan prima berbeda dan pangkatnya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memastikan pemahaman tentang pasangan bilangan prima p ≠ q serta p^m dan q^n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan kekoprimaan p^m dan q^n untuk dua bilangan prima berbeda p ≠ q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>FPB(p, q) = 1 untuk prima berbeda p ≠ q</li>
    <li>Perluasan ke pangkat: FPB(p^m, q^n) = 1 (mis. 2^5 = 32 dan 3^3 = 27)</li>
    <li>Uji prima terhadap bilangan lain yang bukan kelipatannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan prima p ≠ q dan eksponen m, n ∈ Z+, berlaku FPB(p^m, q^n) = 1. Jika p prima dan p ∤ a, maka FPB(p, a) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah salah satu bilangan adalah prima p atau p^m; 2) Cek apakah p membagi bilangan lainnya; 3) Jika p ∤ b, langsung tetapkan FPB = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebanyak 32 botol air dan 27 bungkus roti dibagikan rata. Karena 32 = 2^5 dan 27 = 3^3 (basis prima berbeda), FPB(32, 27) = 1. Latihan: Hitung FPB(37, 100) dan FPB(49, 64)! (Kunci: 37 prima dan 37 ∤ 100 → 1; 49=7^2 dan 64=2^6 → 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan kepastian bahwa p memang prima atau basis pangkat sudah diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan faktorisasi prima pada Subbab 5.B dan Buku 12 (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 49 dan 64 memiliki faktor bersama karena keduanya bilangan komposit.</p>

  </details>

  <details>
  <summary><h3>E. Lema Euclid: Jika FPB(a, b) = 1 dan a | bc maka a | c</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengenalkan salah satu teorema terpenting sifat koprima dalam pembagian hasil kali.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan Lema Euclid untuk menyimpulkan keterbagian saat suatu bilangan koprima dengan salah satu faktor perkalian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Lema Euclid untuk koprima: FPB(a, b) = 1 dan a | (b·c) ⇒ a | c</li>
    <li>Mengapa syarat FPB(a, b) = 1 mutlak diperlukan (contoh gagal bila a=4, b=6, c=2)</li>
    <li>Aplikasi dalam penyederhanaan pecahan dan pembagian rata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lema Euclid menyatakan: jika a | (b·c) dan FPB(a, b) = 1, maka pasti a | c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan a membagi hasil kali b·c; 2) Periksa apakah FPB(a, b) = 1; 3) Jika ya, coret ketergantungan pada b dan simpulkan a | c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui 9 membagi 14 × n. Karena FPB(9, 14) = 1, maka 9 wajib membagi habis n (sehingga nilai n positif terkecil adalah 9). Bandingkan dengan 6 | (4 × n): karena FPB(6, 4) = 2 ≠ 1, 6 tidak wajib membagi n (cukup n = 3 karena 4×3=12 habis dibagi 6). Latihan: Jika 15 | (8 × k) dan k ∈ Z+, berapakah nilai k terkecil? (Kunci: FPB(15,8)=1 → 15 | k, maka k_min = 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak digunakan untuk membuktikan Teorema Dasar Aritmetika secara penuh (yang ada di cabang teori bilangan lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk Euclid's Elements Book VII Prop. 30 dan Burton (2011), Teorema 2.4, sekaligus menjadi jembatan ke penyederhanaan pecahan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan a | c dari a | (b·c) tanpa memeriksa apakah FPB(a, b) = 1.</p>

  </details>

  <details>
  <summary><h3>F. Strategi penyesuaian stok ketika bilangan saling prima</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memberikan solusi praktis ketika kondisi nyata menghasilkan FPB = 1 sehingga pembagian rata ke lebih dari 1 paket terhenti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan penambahan atau pengurangan minimum pada salah satu stok agar pasangan koprima dapat dibagi rata ke minimal k kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali kebuntuan FPB = 1 dalam pembagian parsel</li>
    <li>Menghitung penyesuaian minimal pada satu item (sisa mod k atau kekurangan k - mod k)</li>
    <li>Memilih antara mengurangi stok (sisa) atau menambah stok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membagi pasangan koprima (a, b) menjadi k &gt; 1 kelompok, diperlukan perubahan minimal Δ_a = min(a mod k, k - (a mod k)) dan Δ_b = min(b mod k, k - (b mod k)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan target pembagi k &gt; 1 (mis. faktor dari a agar hanya b yang diubah); 2) Hitung sisa b mod k; 3) Opsi kurangi = b mod k; opsi tambah = k - (b mod k); 4) Pilih yang paling kecil atau sesuai aturan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tersedia 45 buku dan 32 pensil. Karena FPB(45, 32) = 1, tidak bisa dibagi rata ke &gt; 1 anak. Jika ingin memakai faktor 45 yaitu k = 9 anak tanpa mengubah buku, 32 mod 9 = 5 (kurangi 5 menjadi 27, atau tambah 4 menjadi 36). Pilihan perubahan terkecil untuk k = 9 ialah menambah 4 pensil. Latihan: Dengan 36 apel dan 25 jeruk (koprima), berapa perubahan minimal pada jeruk agar terbagi rata ke 6 keranjang? (Kunci: 25 = 6×4 + 1 → kurangi 1 jeruk menjadi 24).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penyesuaian satu atau dua variabel untuk target k tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan solusi aplikatif atas kasus koprima dan mempersiapkan Algoritma Euclid untuk bilangan besar pada Bab 10 (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyerah bahwa soal tidak bisa diselesaikan tanpa menghitung opsi penyesuaian minimal yang ditanyakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Euclid dalam soal cerita</h2></summary>

<p><strong>Catatan:</strong> Bab ini membawa Algoritma Euclid dari perhitungan abstrak ke pemecahan soal cerita berukuran besar serta visualisasi pemotongan persegi panjang.</p>

  <details>
  <summary><h3>A. Algoritma Euclid untuk stok ratusan dan ribuan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih penerapan pembagian berulang Euclid pada soal pengemasan dan distribusi berskala besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal cerita FPB dengan bilangan ratusan hingga ribuan secara cepat menggunakan Algoritma Euclid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel pembagian Euclid (Dividen, Pembagi, Kuosien, Sisa)</li>
    <li>Menemukan FPB dalam 3–5 langkah tanpa pohon faktor</li>
    <li>Menghitung isi tiap paket setelah FPB ditemukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai Algoritma Euclid menuliskan berturut-turut r_{i-1} = r_i · q_i + r_{i+1} dengan 0 ≤ r_{i+1} &lt; r_i hingga r_{k+1} = 0, sehingga FPB = r_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi a ≥ b dari soal cerita; 2) Jalankan pembagian berulang r = a mod b, geser (a, b) ← (b, r); 3) Saat r = 0, ambil b sebagai FPB; 4) Hitung a/FPB dan b/FPB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gudang mengirim 1.147 paket sembako dan 851 paket alat kesehatan ke posko sebanyak-banyaknya dengan porsi sama. Euclid: 1147 = 851×1 + 296; 851 = 296×2 + 259; 296 = 259×1 + 37; 259 = 37×7 + 0. Maka FPB = 37 posko (tiap posko menerima 31 sembako dan 23 alkes). Latihan: 943 kg gula dan 697 kg tepung dibagi rata ke toko terbanyak; gunakan Euclid! (Kunci: 943 = 697×1 + 246; 697 = 246×2 + 205; 246 = 205×1 + 41; 205 = 41×5 + 0 → FPB = 41 toko).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi rekursif dalam bahasa pemrograman; fokus pada komputasi tulis tangan terstruktur.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 5.D secara penuh ke soal cerita berskala besar, merujuk Knuth (1997), §4.5.2 &amp; Burton (2011), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung sisa pada salah satu baris pembagian berulang sehingga seluruh rantai berikutnya meleset.</p>

  </details>

  <details>
  <summary><h3>B. Visualisasi geometris Euclid: memotong persegi panjang menjadi persegi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperagakan Algoritma Euclid sebagai pemotongan berulang bujur sangkar terbesar dari sebuah persegi panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan setiap langkah Algoritma Euclid sebagai pengupasan persegi berukuran sisi terpendek dari bidang p × l.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengambil q_1 persegi berukuran l × l dari persegi panjang p × l</li>
    <li>Bidang sisa berukuran l × r_1 menjadi masalah baru</li>
    <li>Persegi terakhir yang menghabiskan sisa adalah ukuran ubin terbesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proses Euclid pada pasangan (p, l) ekuivalen dengan menyusun q_1 persegi l × l di dalam persegi panjang p × l, menyisakan persegi panjang l × (p mod l), dan mengulanginya hingga tidak ada sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar persegi panjang p × l (p &gt; l); 2) Potong q_1 persegi berukuran l × l, catat sisa panjang r_1 = p - q_1·l; 3) Ulangi pada persegi panjang l × r_1; 4) Sisi persegi terakhir adalah FPB(p, l).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selembar kain 210 cm × 84 cm dipotong menjadi persegi-persegi terbesar yang seragam (versi serakah/greedy bertahap vs seragam). Langkah Euclid: 210 = 84×2 + 42 (2 persegi 84×84, sisa 84×42); 84 = 42×2 + 0 (2 persegi 42×42). Sisi persegi terakhir yang menutup rata seluruh kain adalah 42 cm (menghasilkan 5×2 = 10 persegi 42×42). Latihan: Lakukan pemotongan Euclid bertahap pada kertas 135 cm × 60 cm untuk menemukan sisi persegi seragam terbesar! (Kunci: 135=60×2+15; 60=15×4+0 → sisi 15 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Membedakan dua pertanyaan: 'banyak persegi jika boleh berbeda ukuran (2 + 2 = 4 persegi)' vs 'banyak persegi jika wajib sama ukuran (10 persegi 42×42)'.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengubinan Subbab 4.D dengan Algoritma Euclid Subbab 10.A (Euclid's Elements Book VII Prop. 2) (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah kuosien (2 + 2 = 4) adalah jumlah ubin persegi berukuran sama, padahal 4 adalah jumlah persegi berbeda ukuran pada proses pengupasan.</p>

  </details>

  <details>
  <summary><h3>C. Euclid dengan pengurangan selisih langsung saat angka berdekatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memanfaatkan sifat FPB(a, b) = FPB(b, a - b) saat dua bilangan dalam soal cerita hampir sama besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas waktu hitung dengan melakukan pengurangan satu langkah ketika a dan b berjarak dekat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti pembagian a ÷ b dengan a - b bila a &lt; 2b</li>
    <li>Mengenali selisih kecil yang langsung menjadi FPB atau kelipatan kecilnya</li>
    <li>Kombinasi pengurangan dan pembagian Euclid</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena FPB(a, b) = FPB(a - b, b) untuk a &gt; b, ketika a/b = 1 (yakni b &lt; a &lt; 2b), langkah pertama Euclid cukup berupa pengurangan tunggal r_1 = a - b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a dan b berdekatan (b &lt; a &lt; 2b), hitung s = a - b; 2) Ganti masalah menjadi FPB(b, s); 3) Lanjutkan Euclid biasa atau uji apakah s | b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di gudang ada 1.564 dus mie dan 1.496 dus air. Selisihnya s = 1564 - 1496 = 68. Uji 68 ke 1496: 1496 = 68 × 22 + 0! Seketika diperoleh FPB = 68 paket (23 dus mie dan 22 dus air per paket). Latihan: Hitung FPB(2025, 1980) menggunakan selisih! (Kunci: 2025 - 1980 = 45; 1980 = 45×44 + 0 → FPB = 45).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurangan berulang tanpa pembagian menjadi sangat lambat jika a &gt;&gt; b (mis. 1000 dan 3); gunakan hanya saat a dan b berdekatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan identitas pengurangan Bab 8 dengan algoritma penuh Bab 10, sejalan dengan metode pengurangan berulang dalam Euclid's Elements, Book VII, Prop. 1–2 (terj. Heath, 1956) dan Knuth, TAOCP Vol. 2 (1997), §4.5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pengurangan berulang terus-menerus pada pasangan timpang seperti 1000 dan 7 sehingga memakan lebih dari seratus langkah.</p>

  </details>

  <details>
  <summary><h3>D. Soal cerita takaran dan kombinasi wadah (pengantar Bézout)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan makna FPB sebagai takaran terkecil yang dapat dibentuk dari selisih penuangan dua wadah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu target volume c dapat ditakar tepat menggunakan dua ember berkapasitas a dan b melalui uji keterbagian FPB(a, b) | c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep penakaran: menuang maju (+a) dan menguras balik (-b)</li>
    <li>Syarat perlu dan cukup: target c dapat dicapai jika dan hanya jika FPB(a, b) | c</li>
    <li>Interpretasi fisik saat FPB(a, b) = 1 (segala volume bulat dapat ditakar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan Identitas Bézout, terdapat bilangan bulat x, y sehingga a·x + b·y = c jika dan hanya jika FPB(a, b) | c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a, b) dengan Algoritma Euclid; 2) Uji apakah d membagi habis target c; 3) Jika d | c, target mungkin ditakar; jika d ∤ c, target mustahil dicapai; 4) Untuk kasus sederhana, susun urutan penuangan dari selisih langkah Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tersedia gayung 12 liter dan ember 9 liter. Bisakah menakar tepat 6 liter atau 5 liter? FPB(12, 9) = 3. Karena 3 | 6, 6 liter bisa ditakar (isi 9 L dua kali tuang ke wadah besar, buang dengan gayung 12 L → sisa 6 L). Karena 3 ∤ 5, 5 liter mustahil ditakar! Latihan: Dengan takaran 15 L dan 21 L, mana saja yang mungkin ditakar: 9 L, 10 L, atau 12 L? (Kunci: FPB(15,21)=3 → 9 L dan 12 L mungkin, 10 L mustahil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Extended Euclidean penuh untuk sistem persamaan Diophantine umum (cakupan cabang Teori Bilangan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Algoritma Euclid menuju Identitas Bézout dalam Rosen (2011), Ch. 3 (§3.3–3.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba terus-menerus menakar 5 liter dari ember 12 L dan 9 L tanpa menyadari bahwa semua kombinasi 12x + 9y selalu kelipatan 3.</p>

  </details>

  <details>
  <summary><h3>E. Audit langkah Euclid dan verifikasi soal cerita</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membiasakan pemeriksaan kembali rantai pembagian Euclid dan kesesuaian jawaban terhadap konteks soal cerita.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit rantai persamaan Euclid dan memeriksa hasil bagi akhir pada soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek persamaan tiap baris: b·q + r == a dan 0 ≤ r &lt; b</li>
    <li>Cek kelayakan hasil bagi x = a/d dan y = b/d (harus bulat dan koprima)</li>
    <li>Menulis kalimat simpulan dengan satuan yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai Euclid valid apabila di setiap baris i berlaku a_i = b_i·q_i + r_i dengan 0 ≤ r_i &lt; b_i, dan hasil akhir d memenuhi FPB(a/d, b/d) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi perkalian dan penjumlahan di tiap baris Euclid; 2) Hitung x = a/d dan y = b/d; 3) Pastikan x dan y koprima; 4) Cocokkan satuan jawaban (paket, orang, cm, liter) dengan pertanyaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang menghitung FPB(527, 391): 527 = 391×1 + 136; 391 = 136×2 + 119; 136 = 119×1 + 17; 119 = 17×7 + 0 → d = 17. Audit: 527/17 = 31, 391/17 = 23, dan FPB(31, 23) = 1 (valid!). Latihan: Audit klaim bahwa FPB(667, 437) = 23 dengan menghitung hasil baginya! (Kunci: 667/23 = 29, 437/23 = 19, FPB(29,19)=1, benar!).</p>
  <h4>Batas Cakupan</h4>
  <p>Audit berfokus pada ketepatan aritmetika dan satuan cerita.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan mempersiapkan pengambilan keputusan antara FPB dan KPK di Bab 11 (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan satuan akhir, misalnya melaporkan '17 cm' untuk pertanyaan 'berapa banyak potong tali?'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Memilih FPB atau KPK</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih kemampuan membedakan masalah pembagian rata (FPB) dari masalah pengulangan jadwal/kelipatan (KPK), tanpa mengulang materi dasar KPK yang dibahas di Buku 11.</p>

  <details>
  <summary><h3>A. Membandingkan arah ukuran hasil: pembagi (≤ min) vs kelipatan (≥ max)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan uji batas besaran sebagai filter utama membedakan FPB dan KPK.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan apakah jawaban yang dicari lebih kecil/sama dengan bilangan terkecil (FPB) atau lebih besar/sama dengan bilangan terbesar (KPK).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat batas FPB: 1 ≤ FPB(a, b) ≤ min(a, b)</li>
    <li>Sifat batas KPK: KPK(a, b) ≥ max(a, b)</li>
    <li>Mengenali arah masalah: memecah/membagi vs menggabung/menyamakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ Z+, FPB(a, b) selalu berada pada interval [1, min(a, b)] (berfungsi mempartisi), sedangkan KPK(a, b) berada pada [max(a, b), a·b] (berfungsi menyamakan kelipatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tanyakan: apakah hasil yang dicari berupa ukuran/jumlah bagian yang membagi bahan (≤ min)? Jika ya → FPB; 2) Apakah hasil berupa waktu bertemu/ukuran gabungan yang memuat keduanya (≥ max)? Jika ya → KPK (rujuk Buku 11).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan dua soal: (1) Lampu menyala tiap 12 dan 18 detik, kapan menyala bersama? Hasil harus ≥ 18 detik → KPK = 36 detik (Buku 11). (2) 12 lampu merah dan 18 lampu biru dipasang merata per tiang terbanyak. Tiang harus ≤ 12 → FPB = 6 tiang. Latihan: Tentukan apakah mencari panjang sisi persegi pengisi lantai 320×200 cm memakai FPB atau KPK, dan jelaskan batas ukurannya! (Kunci: FPB, karena sisi ubin ≤ 200 cm, yaitu 40 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik rinci menghitung jadwal KPK tidak diulang di sini karena merupakan cakupan Buku 11 ('Kelipatan dan KPK dalam Jadwal').</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antara Buku 11 (KPK) dan Buku 13 (FPB), selaras dengan Kemendikdasmen RI (Modul FPB dan KPK) (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung KPK untuk soal pemotongan pita 120 cm dan 180 cm sehingga mendapat jawaban 360 cm yang lebih panjang daripada pita asalnya.</p>

  </details>

  <details>
  <summary><h3>B. Analisis kata kunci yang sering mengecoh</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membongkar jebakan kata seperti 'paling banyak', 'sama', atau 'bersama' yang dapat muncul pada kedua jenis soal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melampaui hafalan kata kunci dangkal dan menganalisis struktur hubungan antar-besaran dalam kalimat soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa kata 'terbesar' tidak selalu FPB dan 'bersamaan' tidak selalu KPK</li>
    <li>Uji substitusi makna: 'membagi habis stok' vs 'membeli hingga jumlah sama'</li>
    <li>Studi kasus soal pengecoh berpasangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi FPB ditentukan oleh relasi k | a dan k | b (stok dibagi rata), sedangkan KPK oleh a | M dan b | M (kelipatan disamakan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Abaikan kata sifat tunggal sementara; 2) Tulis hubungan pembagian: apakah bilangan soal membagi jawaban (KPK) atau jawaban membagi bilangan soal (FPB)?; 3) Pilih model sesuai arah keterbagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal pengecoh: 'Budi membeli pensil dalam pak isi 12 dan penghapus dalam pak isi 18. Agar jumlah pensil dan penghapus sama paling sedikit, berapa yang dibeli?' Meski ada kata 'sama', jawaban M harus habis dibagi 12 dan 18 (M ≥ 18) → KPK = 36 buah (3 pak pensil, 2 pak penghapus). Sebaliknya, jika '12 pensil dan 18 penghapus dibagi rata ke kotak terbanyak', jawaban d membagi 12 dan 18 → FPB = 6 kotak. Latihan: Klasifikasikan soal 'Ubin 20×30 cm disusun membentuk persegi terkecil' (FPB atau KPK)? (Kunci: KPK, karena sisi persegi ≥ 30 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi masalah, bukan penghitungan ulang materi KPK.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertajam keterampilan identifikasi dari Subbab 3.A (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai FPB setiap kali melihat kata 'sama banyak' tanpa memeriksa apakah jumlah awal yang dibagi atau jumlah akhir yang disamakan.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan FPB(a, b) × KPK(a, b) = a × b</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas identitas fundamental yang menghubungkan FPB dan KPK dua bilangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FPB dari KPK (atau sebaliknya) untuk dua bilangan menggunakan identitas hasil kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti lewat pangkat prima: min(α, β) + max(α, β) = α + β</li>
    <li>Kapan identitas ini berlaku (khusus dua bilangan, bukan tiga bilangan!)</li>
    <li>Menghitung salah satu nilai dengan pembagian sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang dua bilangan bulat positif a dan b, berlaku FPB(a, b) × KPK(a, b) = a × b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan hanya ada tepat dua bilangan a dan b; 2) Jika diketahui a, b, dan KPK(a, b), maka FPB(a, b) = (a × b) / KPK(a, b); 3) Untuk mencari KPK, bagi lebih dulu agar terhindar dari angka besar: (a / FPB(a, b)) × b; untuk mencari FPB dari KPK, sederhanakan a dan KPK terlebih dahulu (atau gunakan (a × b) / KPK(a, b)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui dua bilangan 48 dan 72 memiliki KPK = 144. Maka FPB(48, 72) = (48 × 72) / 144 = 48 / 2 = 24. Latihan: Jika a = 60, b = 84, dan FPB(60, 84) = 12, hitung KPK(60, 84) dengan identitas ini! (Kunci: (60/12) × 84 = 5 × 84 = 420).</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan keras: rumus a·b·c = FPB(a,b,c)·KPK(a,b,c) umumnya SALAH untuk tiga bilangan (dibahas di Subbab 11.D).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 11 dan Buku 13 secara aljabar (Marecek dkk., 2020, §2.5; Burton, 2011, Teorema 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus hasil kali ini secara membabi buta pada tiga bilangan sekaligus.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa rumus hasil kali gagal untuk tiga bilangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan melalui contoh tandingan bahwa FPB(a,b,c) × KPK(a,b,c) ≠ a×b×c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan kegagalan rumus hasil kali pada tiga bilangan dan menuliskan pengecualiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis eksponen prima: min(α,β,γ) + max(α,β,γ) ≠ α + β + γ (kurang suku tengah median)</li>
    <li>Contoh tandingan konkret seperti (2, 4, 6) atau (4, 6, 8)</li>
    <li>Kapan FPB(a,b,c)·KPK(a,b,c) = a·b·c tetap berlaku (hanya jika saling prima berpasangan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga bilangan dengan pangkat prima (α, β, γ), α + β + γ = min(α,β,γ) + median(α,β,γ) + max(α,β,γ). Karena suku tengah hilang, umumnya FPB(a,b,c) × KPK(a,b,c) ≠ a·b·c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan pernah menghitung FPB(a,b,c) dari (a·b·c)/KPK(a,b,c); 2) Hitung FPB(a,b,c) secara terpisah lewat sifat asosiatif (Bab 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji tripel (4, 6, 8). FPB(4,6,8) = 2 dan KPK(4,6,8) = 24. Hasil kali FPB × KPK = 2 × 24 = 48, padahal 4 × 6 × 8 = 192! Selisih faktor 4 berasal dari pangkat tengah yang hilang. Latihan: Buktikan bahwa untuk (6, 10, 15), FPB×KPK = 30, sedangkan 6×10×15 = 900! (Kunci: 1×30 = 30 ≠ 900).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus inklusi-eksklusi tiga bilangan FPB-KPK penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari kesalahan fatal setelah mempelajari Subbab 11.C (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung FPB(4, 6, 8) sebagai (4×6×8)/24 = 8 yang jelas mustahil.</p>

  </details>

  <details>
  <summary><h3>E. Soal cerita dua tahap yang memadukan FPB dan KPK</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih penyelesaian masalah bertingkat di mana satu tahap memakai KPK (menyamakan stok/jadwal) dan tahap lain memakai FPB (membagi rata).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan langkah KPK dan langkah FPB secara berurutan pada soal dua tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (KPK): menyinkronkan jadwal pengiriman atau menyamakan paket pembelian</li>
    <li>Tahap 2 (FPB): membagi total stok yang terkumpul secara rata</li>
    <li>Menjaga konsistensi angka antara output tahap 1 dan input tahap 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah komposit dua tahap adalah rangkaian transformasi di mana keluaran operasi pertama (mis. jumlah barang saat bertemu) menjadi masukan untuk pembagian rata pada operasi kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan kalimat soal menjadi Tahap 1 dan Tahap 2; 2) Selesaikan Tahap 1 dan catat hasilnya; 3) Jadikan hasil Tahap 1 bersama data stok lain sebagai input FPB di Tahap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toko menerima kiriman roti tiap 4 hari dan susu tiap 6 hari. Pada hari pertemuan pertama keduanya (KPK(4,6) = 12 hari), terkumpul 108 roti dan 84 susu. Keduanya lalu dikemas rata menjadi paket terbanyak: FPB(108, 84) = 12 paket (isi 9 roti dan 7 susu). Latihan: A membeli pak isi 12 pulpen dan pak isi 15 pensil dengan jumlah masing-masing sama paling sedikit (KPK), lalu menyumbangkannya bersama 45 buku dalam paket seragam terbanyak. Berapa paket terbanyaknya? (Kunci: KPK(12,15)=60; FPB(60, 60, 45) = 15 paket).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk masalah dua tahap yang batas antar-tahapnya eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Buku 11 dan Buku 13 dalam satu alur kerja nyata (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menggabungkan angka hari (4 dan 6) ke dalam perhitungan FPB barang (96 dan 72).</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa keputusan FPB vs KPK</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum pohon keputusan ringkas untuk memilih alat yang tepat sebelum mulai menghitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan daftar periksa 4 pertanyaan untuk memverifikasi pilihan model FPB atau KPK dalam waktu kurang dari satu menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: Apakah objek dibagi/dipotong/dikelompokkan?</li>
    <li>Pertanyaan 2: Apakah hasil harus ≤ min(input)?</li>
    <li>Pertanyaan 3: Apakah ada syarat tanpa sisa atau sisa seragam?</li>
    <li>Pertanyaan 4: Bagaimana satuan dan interpretasi hasil baginya?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan model adalah daftar uji biner untuk memastikan kesesuaian antara semantik soal dan operator aritmetika (FPB vs KPK).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek arah besaran (≤ min → FPB; ≥ max → KPK); 2) Cek peran jawaban (pembagi atau kelipatan); 3) Cek jumlah variabel (2 atau ≥3); 4) Eksekusi metode hitung terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terapkan daftar periksa pada: 'Kain 140 cm dan 100 cm dipotong sama panjang maksimal.' (1) Dipotong? Ya. (2) ≤ 100 cm? Ya. (3) Tanpa sisa? Ya. (4) Satuan sama (cm)? Ya. Putusan: FPB(140, 100) = 20 cm. Latihan: Terapkan daftar periksa pada 'Bus A berangkat tiap 20 menit, Bus B tiap 30 menit, kapan berangkat bersamaan lagi?' (Kunci: Bukan dipotong, ≥ 30 menit → KPK, 60 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup soal peluang atau rasio aljabar di luar FPB/KPK.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menyiapkan transisi ke variasi pembagian dengan sisa berbeda pada Bab 12 (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung tanpa melakukan uji arah besaran sehingga baru sadar salah model di akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pembagian rata dengan sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani skenario dunia nyata ketika pembagian rata harus menghadapi sisa yang berbeda-beda antar-kategori, barang rusak, atau kuota sisa maksimum yang diizinkan.</p>

  <details>
  <summary><h3>A. Sisa berbeda yang sudah ditentukan per kategori (a - r_1, b - r_2)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperluas Bab 7 ke kasus ketika tiap jenis barang memiliki target sisa atau cadangan yang berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah kelompok maksimal saat kategori A bersisa r_1 dan kategori B bersisa r_2 dengan syarat d &gt; max(r_1, r_2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan spesifik: a' = a - r_1 dan b' = b - r_2</li>
    <li>Syarat wajib pembagi: d &gt; max(r_1, r_2)</li>
    <li>Uji balik sisa masing-masing kategori</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan d membagi a bersisa r_1 dan membagi b bersisa r_2 jika dan hanya jika d | (a - r_1), d | (b - r_2), dan d &gt; max(r_1, r_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung a' = a - r_1 dan b' = b - r_2; 2) Hitung d = FPB(a', b'); 3) Periksa apakah d &gt; max(r_1, r_2); 4) Jika ya, d adalah jawaban maksimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari pembagi terbesar yang membuat 89 bersisa 5 dan 127 bersisa 7. a' = 89 - 5 = 84, b' = 127 - 7 = 120. FPB(84, 120) = 12. Cek: 12 &gt; max(5, 7) = 7 (sah! 89 = 12×7 + 5 dan 127 = 12×10 + 7). Latihan: Tentukan pembagi terbesar yang membuat 77 bersisa 5 dan 119 bersisa 11! (Kunci: FPB(72, 108) = 36 &gt; 11).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika d ≤ max(r_1, r_2), tidak ada bilangan yang memenuhi kedua syarat sisa secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Subbab 7.A (r_1 = r_2 = r) ke r_1 ≠ r_2 (Burton, 2011, Ch. 2 &amp; 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pasangan pengurang (mengurangi 89 dengan 7 dan 127 dengan 5) atau lupa mengecek d &gt; max(r_1, r_2).</p>

  </details>

  <details>
  <summary><h3>B. Menyisihkan barang cacat atau rusak sebelum pembagian rata</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memodelkan penyortiran kualitas barang sebelum dilakukan pengemasan rata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan stok layak edar dari stok awal lalu menentukan paket terbanyak dari barang layak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan barang rusak/kedaluwarsa (bukan sisa pembagian formal sehingga tidak perlu syarat d &gt; rusak)</li>
    <li>Menghitung FPB dari stok layak edar</li>
    <li>Pelaporan total barang keluar dan barang afkir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika stok awal (a, b) mengalami penyusutan cacat sebesar (c_1, c_2), stok layak bagi adalah (a - c_1, b - c_2) dan jumlah paket maksimal ialah FPB(a - c_1, b - c_2) tanpa syarat d &gt; c_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kurangkan barang rusak: a_layak = a - c_1, b_layak = b - c_2; 2) Hitung d = FPB(a_layak, b_layak); 3) Hitung isi layak tiap paket: a_layak/d dan b_layak/d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 100 mangga dan 80 apel, ternyata 16 mangga dan 8 apel busuk. Stok layak: 84 mangga dan 72 apel. FPB(84, 72) = 12 keranjang (isi 7 mangga dan 6 apel; perhatikan 12 &lt; 16 tetap sah karena 16 adalah barang afkir yang dibuang di awal, bukan sisa pembagian!). Latihan: 150 telur dan 95 roti; 15 telur pecah dan 5 roti berjamur. Berapa paket terbanyak dari barang layak? (Kunci: FPB(135, 90) = 45 paket).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan barang rusak langsung dikeluarkan dari inventaris sebelum pengemasan dimulai.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan perbedaan konseptual kritis antara 'sisa pembagian' (Subbab 12.A) dan 'pengurangan stok afkir di awal' (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak jawaban FPB = 12 hanya karena 12 &lt; 16 (mengira 16 harus tunduk pada syarat sisa pembagian d &gt; r).</p>

  </details>

  <details>
  <summary><h3>C. Membagi rata dengan target jumlah kelompok k (sisa tak terhindarkan)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pembagian paksa ke k penerima yang sudah tetap jumlahnya ketika k tidak membagi habis stok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jatah seragam maksimal per penerima dan sisa minimal saat jumlah kelompok k sudah dikunci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan lantai pembagian ⌊a/k⌋ dan ⌊b/k⌋</li>
    <li>Menghitung sisa per kategori: r_a = a mod k dan r_b = b mod k</li>
    <li>Kapan hasil ini berbeda dari skenario FPB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika jumlah penerima k dikunci dan k ∤ a atau k ∤ b, maka jatah seragam maksimal tiap penerima adalah q_a = ⌊a/k⌋ dan q_b = ⌊b/k⌋ dengan sisa masing-masing r_a = a - k·q_a dan r_b = b - k·q_b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi a dan b dengan k secara bulat ke bawah; 2) Tetapkan jatah per penerima = (q_a, q_b); 3) Hitung sisa tak terbagi = (r_a, r_b); 4) Verifikasi 0 ≤ r_a, r_b &lt; k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 50 buku dan 38 pensil wajib dibagikan rata kepada tepat 12 siswa (padahal FPB(50,38)=2). Maka tiap siswa mendapat ⌊50/12⌋ = 4 buku (sisa 2) dan ⌊38/12⌋ = 3 pensil (sisa 2). Latihan: 75 kue dan 52 permen dibagikan rata kepada 8 anak; berapa jatah tiap anak dan sisa masing-masing? (Kunci: 9 kue sisa 3, 6 permen sisa 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan hanya saat jumlah kelompok k tidak bisa diubah dan sisa diperbolehkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan algoritma pembagian Subbab 1.B dengan manajemen distribusi riil (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke atas ⌊50/12⌋ menjadi 5 buku per anak sehingga total kebutuhan 60 buku melampaui stok.</p>

  </details>

  <details>
  <summary><h3>D. Memilih ukuran kelompok agar total sisa paling kecil</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengoptimalkan ukuran atau banyak kelompok dalam rentang tertentu ketika pembagian sempurna (FPB = 1) tidak mungkin dilakukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan beberapa kandidat jumlah kelompok k dalam suatu rentang untuk meminimalkan total barang sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi total sisa S(k) = (a mod k) + (b mod k)</li>
    <li>Menguji kandidat k pada rentang yang diizinkan (mis. 5 ≤ k ≤ 10)</li>
    <li>Trade-off antara jumlah kelompok dan sisa minimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rentang jumlah kelompok K = [k_min, k_maks], pembagian dengan sisa total terkecil dicapai pada k* = argmin_{k ∈ K} ((a mod k) + (b mod k)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan semua nilai k dalam rentang [k_min, k_maks]; 2) Hitung r_a = a mod k dan r_b = b mod k untuk tiap k; 3) Hitung S(k) = r_a + r_b; 4) Pilih k dengan S(k) terkecil (jika seri, pilih k terbesar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 47 jeruk dan 38 apel akan dikemas ke dalam 5 sampai 8 kotak (FPB(47,38)=1). Uji k=5: sisa 2+3=5; k=6: sisa 5+2=7; k=7: sisa 5+3=8; k=8: sisa 7+6=13. Total sisa terkecil terjadi pada k = 5 kotak (masing-masing 9 jeruk, 7 apel; total sisa hanya 5). Latihan: Untuk 53 buku dan 41 pensil pada rentang 6 ≤ k ≤ 9 kelompok, k mana yang menyisakan barang paling sedikit? (Kunci: k=6 → 5+5=10; k=7 → 4+6=10; k=8 → 5+1=6; k=9 → 8+5=13 → terbaik k=8 dengan sisa 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Ditujukan untuk rentang pencarian kecil; bukan masalah optimasi integer umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kasus koprima Subbab 9.F dengan evaluasi skenario praktis (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih k terbesar di rentang tanpa menghitung bahwa k besar sering meninggalkan sisa (k - 1) yang jauh lebih boros.</p>

  </details>

  <details>
  <summary><h3>E. Mengelola sisa potongan bahan pada proyek pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan sisa pemotongan seragam (potongan pendek terbuang) dan strategi memilih panjang potongan alternatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang sisa buangan dari pemotongan beberapa batang bahan menggunakan panjang potongan tetap L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung sisa tiap batang: L_i mod L_potong</li>
    <li>Membandingkan sisa saat memakai FPB (sisa 0) vs memakai panjang standar komersial</li>
    <li>Kapan sisa masih dapat disambung atau tidak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika batang sepanjang L_1, L_2 dipotong sepanjang L_p yang bukan pembagi persekutuan, total panjang buangan adalah (L_1 mod L_p) + (L_2 mod L_p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah L_p | FPB(L_1, L_2); jika ya, sisa = 0; 2) Jika L_p ditentukan standar luar, hitung potongan per batang ⌊L_i / L_p⌋ dan sisa L_i mod L_p; 3) Jumlahkan seluruh sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipa 250 cm dan 190 cm dipotong menjadi ukuran standar 40 cm (padahal FPB(250,190)=10 cm). Pipa 250 cm menghasilkan 6 potong (sisa 10 cm); pipa 190 cm menghasilkan 4 potong (sisa 30 cm). Total 10 potong dengan sisa buangan 40 cm. Latihan: Tali 175 cm dan 130 cm dipotong sepanjang 25 cm; berapa banyak potongan dan total sisa? (Kunci: 7 potong sisa 0 + 5 potong sisa 5 = 12 potong, sisa 5 cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah optimasi pemotongan 1D penuh (Cutting Stock Problem dengan banyak panjang target).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengarahkan penggunaan FPB pada penyederhanaan pecahan di Bab 13 (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sisa 10 cm dan 30 cm menjadi satu potongan 40 cm padahal potongan terpisah tidak boleh disambung tanpa alat khusus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: FPB pada pecahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan FPB dalam pembagian rata dengan penyederhanaan pecahan dan rasio ke bentuk paling sederhana.</p>

  <details>
  <summary><h3>A. Menyederhanakan pecahan dengan satu kali pembagian FPB</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana membagi pembilang dan penyebut dengan FPB-nya menghasilkan bentuk paling sederhana dalam satu langkah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan pecahan a/b menjadi bentuk paling sederhana secara langsung menggunakan FPB(a, b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan pecahan paling sederhana dengan syarat FPB(p, q) = 1</li>
    <li>Mengganti pembagian bertahap (bagi 2, bagi 3, ...) dengan satu langkah bagi FPB</li>
    <li>Makna pembagian rata pada bagian pecahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan a/b (b ≠ 0) dikatakan dalam bentuk paling sederhana (irreducible) jika dan hanya jika FPB(|a|, |b|) = 1. Bentuk paling sederhananya adalah (a/d)/(b/d) dengan d = FPB(|a|, |b|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a, b) (gunakan Euclid jika angka besar); 2) Bagi pembilang: p = a / d; 3) Bagi penyebut: q = b / d; 4) Verifikasi FPB(p, q) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sederhanakan 196/294. Karena FPB(196, 294) = 98, bagi keduanya dengan 98: 196/98 = 2 dan 294/98 = 3, sehingga bentuk paling sederhananya adalah 2/3. Latihan: Sederhanakan 221/299 dalam satu langkah memakai Euclid! (Kunci: FPB(221,299) = 13 → 221/13 = 17, 299/13 = 23 → 17/23).</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi penjumlahan, pengurangan, perkalian, dan pembagian pecahan penuh dibahas di rumpun Pecahan (Buku 14–17), bukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep koprima Bab 9 dan Algoritma Euclid Bab 10, merujuk Marecek dkk. (2020), §4.1–4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menyederhanakan saat melihat pembilang atau penyebut ganjil (mis. berhenti di 56/84 → 14/21 padahal masih bisa dibagi 7 menjadi 2/3).</p>

  </details>

  <details>
  <summary><h3>B. Menguji kesetaraan dua pecahan melalui bentuk paling sederhana</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan dua pecahan atau proporsi pembagian rata dengan mereduksi keduanya via FPB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan apakah dua pecahan bernilai sama dengan membandingkan bentuk tereduksi masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi kedua pecahan menggunakan FPB masing-masing</li>
    <li>Kriteria kesetaraan: a/b = c/d jika bentuk paling sederhananya identik</li>
    <li>Penerapan pada perbandingan keadilan porsi pembagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pecahan a/b dan c/d ekuivalen jika bentuk paling sederhana (a/FPB(a,b)) / (b/FPB(a,b)) sama persis dengan (c/FPB(c,d)) / (d/FPB(c,d)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d_1 = FPB(a, b) dan sederhanakan a/b → p_1/q_1; 2) Hitung d_2 = FPB(c, d) dan sederhanakan c/d → p_2/q_2; 3) Bandingkan p_1 == p_2 dan q_1 == q_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apakah porsi 36 apel dari 84 buah sama proporsinya dengan 45 apel dari 105 buah? FPB(36, 84) = 12 → 36/84 = 3/7. FPB(45, 105) = 15 → 45/105 = 3/7. Keduanya setara! Latihan: Uji apakah 52/91 setara dengan 68/119! (Kunci: FPB(52,91)=13 → 4/7; FPB(68,119)=17 → 4/7; ya, setara).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan pertidaksamaan pecahan secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Subbab 13.A ke aplikasi rasio komposisi paket di Subbab 13.C (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 36/84 ≠ 45/105 hanya karena pembilang dan penyebutnya berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan rasio dan komposisi pembagian rata</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengaitkan penyederhanaan rasio a : b dengan komposisi isi setiap kelompok dalam pembagian rata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah perbandingan kuantitas besar menjadi rasio paling sederhana dan mengaitkannya dengan jumlah kelompok FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio sederhana (a/d) : (b/d) sebagai identitas tiap paket</li>
    <li>Rasio tiga bagian a : b : c melalui FPB(a, b, c)</li>
    <li>Menghitung jumlah total unit per paket dari jumlah suku rasio</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio paling sederhana dari a : b adalah (a/d) : (b/d) dengan d = FPB(a, b). Angka d menyatakan berapa kali rasio dasar tersebut diulang untuk membentuk total (a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a, b, c); 2) Bagi setiap suku rasio dengan d; 3) Suku-suku baru adalah komposisi minimal satu paket.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Campuran cat memakai 120 mL biru, 180 mL kuning, dan 300 mL putih. FPB(120, 180, 300) = 60. Rasio paling sederhananya adalah 2 : 3 : 5 (artinya campuran itu bisa dibuat menjadi 60 takaran identik berasio 2:3:5). Latihan: Sederhanakan rasio 135 : 225 : 315 dan tentukan berapa paket identik yang terbentuk! (Kunci: FPB=45 paket, rasio 3 : 5 : 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio dibatasi pada bilangan bulat positif (atau yang telah dikonversi menjadi bulat).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali komposisi paket Bab 2–3 dengan notasi rasio/pecahan (Marecek dkk., 2020, §5.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hanya dua suku rasio dan membiarkan suku ketiga tetap besar.</p>

  </details>

  <details>
  <summary><h3>D. Menyederhanakan bagian pecahan pada pecahan campuran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mempraktikkan penyederhanaan pecahan tidak murni (a &gt; b) dan pecahan campuran hasil pembagian bersisa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil pembagian bersisa sebagai pecahan campuran yang bagian pecahannya telah disederhanakan memakai FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah a/b menjadi q + r/b lalu menyederhanakan r/b memakai FPB(r, b)</li>
    <li>Sifat Euclid: FPB(a, b) = FPB(r, b) sehingga faktor penyederhanaannya sama</li>
    <li>Contoh pada pembagian pita atau kue yang boleh dipecah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = b·q + r dengan 0 &lt; r &lt; b, maka a/b = q + (r/d)/(b/d) di mana d = FPB(r, b) = FPB(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi a oleh b untuk mendapat bilangan bulat q dan sisa r; 2) Hitung d = FPB(r, b); 3) Tulis hasil akhir q (r/d)/(b/d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi rata 100 meter kain ke 24 penjahit (jika boleh memotong pecahan meter). 100 = 24×4 + 4 → 4 4/24 m. FPB(4, 24) = 4 → 4 1/6 meter per penjahit. Latihan: Nyatakan 156/36 dalam bentuk pecahan campuran paling sederhana! (Kunci: 156 = 36×4 + 12; FPB(12,36)=12 → 4 1/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika konteks soal mengizinkan pembagian unit menjadi pecahan (kontinu/terbelah).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara langsung bagaimana FPB(a, b) = FPB(a mod b, b) bekerja di dalam pecahan campuran (Niven dkk., 1991, §1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi bilangan bulat q dengan FPB juga, padahal hanya pembilang r dan penyebut b yang dibagi oleh d.</p>

  </details>

  <details>
  <summary><h3>E. FPB pada pecahan berpenyebut berbeda (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan cara menyederhanakan laju atau perbandingan dua pecahan dengan menyamakan penyebut ke bilangan bulat terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua besaran pecahan sederhana sebagai rasio bilangan bulat lalu menyederhanakannya dengan FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah rasio pecahan (a/m) : (b/n) menjadi bilangan bulat (a·n) : (b·m)</li>
    <li>Menyederhanakan hasil bulat memakai FPB(a·n, b·m)</li>
    <li>Aplikasi pada perbandingan ukuran porsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua pecahan positif a/m dan b/n, rasio bulat ekuivalennya adalah (a·n) : (b·m), yang selanjutnya disederhanakan dengan d = FPB(a·n, b·m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kalikan silang atau kalikan dengan KPK(m, n) untuk menghilangkan penyebut; 2) Hitung d = FPB dari kedua bilangan bulat baru; 3) Bagi keduanya dengan d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sederhanakan rasio 3/4 jam : 5/6 jam. Kalikan keduanya dengan KPK(4,6) = 12 → 9 : 10. Karena FPB(9, 10) = 1, rasio paling sederhana adalah 9 : 10. Latihan: Sederhanakan rasio 5/8 kg : 3/4 kg! (Kunci: kali 8 → 5 : 6, FPB(5,6)=1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas FPB pecahan aljabar umum max{q ∈ Q+ : a/q, b/q ∈ Z} secara mendalam agar tetap sesuai level aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengarahkan pembaca ke teknik taksiran serta pemeriksaan hasil di Bab 14 (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil FPB dari pembilang dan penyebut tanpa menyamakan penyebut terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Taksiran dan pemeriksaan hasil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan teknik estimasi cepat, batas atas matematis, dan uji kewajaran hasil untuk mendeteksi kesalahan hitung sebelum jawaban difinalkan.</p>

  <details>
  <summary><h3>A. Batas atas FPB: tidak melebihi min(a, b) dan selisih |a - b|</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menetapkan dua pagar batas atas instan yang wajib dipenuhi setiap jawaban FPB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas min(a, b) dan |a - b| (untuk a ≠ b) guna menyaring jawaban yang mustahil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti FPB(a, b) ≤ min(a, b)</li>
    <li>Bukti FPB(a, b) ≤ |a - b| untuk a ≠ b (karena FPB membagi a - b)</li>
    <li>Menolak seketika jawaban yang melampaui salah satu batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ Z+ dengan a ≠ b, setiap pembagi persekutuan d memenuhi d ≤ min(a, b) sekaligus d | |a - b| sehingga d ≤ |a - b|. Jadi FPB(a, b) ≤ min(a, b, |a - b|).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung B = min(a, b, |a - b|); 2) Bandingkan jawaban FPB yang diperoleh dengan B; 3) Jika jawaban &gt; B, pasti terjadi kesalahan hitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk FPB(148, 136), min = 136 dan |148 - 136| = 12. Jadi FPB(148, 136) pasti ≤ 12 (bahkan harus membagi 12!). Memang FPB(148, 136) = 4 ≤ 12. Latihan: Tanpa menghitung FPB penuh, tentukan batas atas paling ketat untuk FPB(315, 300)! (Kunci: |315 - 300| = 15, maka FPB ≤ 15; nilai sebenarnya 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas |a - b| berlaku untuk a ≠ b; jika a = b maka |a - b| = 0 dan FPB(a, a) = a.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat selisih dari Bab 8 dan Bab 10 sebagai alat audit cepat (Burton, 2011, §2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil hitung seperti FPB(148, 136) = 34 tanpa sadar bahwa 34 &gt; 12.</p>

  </details>

  <details>
  <summary><h3>B. Uji keterbagian cepat (2, 3, 5, 9, 10) sebagai saringan taksiran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memanfaatkan ciri habis dibagi dari Buku 10 untuk menaksir faktor wajib dan faktor terlarang pada FPB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi paritas serta faktor 2, 3, 5, 9, atau 10 dalam FPB hanya dengan melihat digit bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika salah satu ganjil, FPB pasti ganjil (tidak boleh genap!)</li>
    <li>Jika keduanya berakhiran 0 atau 5, FPB pasti kelipatan 5</li>
    <li>Uji jumlah digit untuk faktor 3 dan 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor prima p membagi FPB(a, b) jika dan hanya jika p | a dan p | b. Oleh karena itu, sifat paritas atau keterbagian p yang gagal pada satu bilangan otomatis melarang p membagi FPB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek genap/ganjil: jika ada bilangan ganjil, tolak FPB genap; 2) Cek digit akhir: jika ada yang bukan 0/5, tolak FPB kelipatan 5; 3) Cek jumlah digit: jika keduanya kelipatan 3 (atau 9), FPB wajib kelipatan 3 (atau 9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Taksir sifat FPB(234, 165). 165 ganjil → FPB pasti ganjil! Digit akhir 4 dan 5 → FPB bukan kelipatan 5. Jumlah digit 2+3+4=9 dan 1+6+5=12 (keduanya kelipatan 3, hanya satu kelipatan 9) → FPB pasti kelipatan 3 (FPB = 3). Latihan: Apakah FPB(144, 215) mungkin genap atau kelipatan 3? (Kunci: 215 ganjil → tidak mungkin genap; 2+1+5=8 → tidak mungkin kelipatan 3; FPB = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji digit hanya memverifikasi faktor kecil (2, 3, 5, 9, 10), bukan faktor prima lebih besar seperti 7, 11, atau 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ciri keterbagian Buku 10 dengan pemeriksaan hasil Bab 14 (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan FPB genap ketika salah satu bilangan input berakhir dengan angka ganjil.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan hasil bagi koprima dan penjumlahan total</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memformalkan uji dua lapis yang menjamin jawaban FPB tidak kurang besar (belum maksimal) dan tidak salah hitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa nilai d yang diperoleh benar-benar maksimal dan konsisten dengan total objek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapis 1 (pembagi sah): d | a dan d | b</li>
    <li>Lapis 2 (maksimal): FPB(a/d, b/d) = 1</li>
    <li>Lapis 3 (konservasi jumlah): d·(x + y) = a + b</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai d adalah FPB(a, b) jika dan hanya jika x = a/d ∈ Z+, y = b/d ∈ Z+, dan FPB(x, y) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung x = a/d dan y = b/d; 2) Pastikan keduanya bulat tanpa sisa; 3) Periksa apakah x dan y masih punya faktor persekutuan &gt; 1; 4) Cek d·x + d·y = a + b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 192 dan 144, kandidat d = 24 memberi x = 8, y = 6. Karena FPB(8, 6) = 2 &gt; 1, 24 belum maksimal! Kalikan dengan 2 → d = 48, memberi x = 4, y = 3 dengan FPB(4, 3) = 1. Latihan: Periksa klaim FPB(210, 126) = 14! (Kunci: 210/14 = 15, 126/14 = 9; FPB(15,9) = 3 &gt; 1 → salah, FPB sebenarnya 14×3 = 42).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk tiga bilangan, syarat maksimal adalah FPB(a/d, b/d, c/d) = 1 (tidak harus berpasangan).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 1.E dengan menambahkan uji konservasi jumlah total (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek d | a dan d | b lalu langsung puas meskipun d baru pembagi persekutuan biasa, bukan yang terbesar.</p>

  </details>

  <details>
  <summary><h3>D. Uji silang dengan metode alternatif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih verifikasi hasil dengan menyelesaikan soal yang sama memakai dua algoritma berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji silang hasil Algoritma Euclid memakai faktorisasi prima (atau sebaliknya) pada kasus penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan uji silang: Euclid ↔ tabel pembagian / faktorisasi prima</li>
    <li>Mendeteksi kesalahan aritmetika sisa pada Euclid</li>
    <li>Kapan uji silang wajib dilakukan (pada proyek atau soal bertingkat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi silang adalah eksekusi dua metode independen (mis. Algoritma Euclid dan faktorisasi prima) pada pasangan (a, b) yang sama untuk memastikan konvergensi ke nilai d tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d_1 dengan metode utama (mis. Euclid); 2) Uji d_1 membagi a dan b untuk mendapat x, y; 3) Faktorkan x dan y (yang sudah kecil!) untuk memastikan FPB(x, y) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung FPB(420, 294) dengan Euclid: 420 = 294×1 + 126; 294 = 126×2 + 42; 126 = 42×3 + 0 → d_1 = 42. Uji silang faktorisasi pada hasil bagi: 420/42 = 10 = 2×5, 294/42 = 7. Karena 10 dan 7 koprima, hasil 42 terkonfirmasi 100%! Latihan: Hitung FPB(396, 264) dengan tabel, lalu verifikasi silang dengan 1 langkah Euclid! (Kunci: 396=264×1+132; 264=132×2+0 → 132).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji silang cukup memfaktorkan hasil bagi x = a/d dan y = b/d (yang jauh lebih kecil dari a dan b).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh metode Bab 5 ke dalam kebiasaan verifikasi profesional (Knuth, 1997, §4.5.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang metode yang sama persis dua kali sehingga mengulangi kesalahan hitung yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Cek kewajaran konteks dan satuan pada soal cerita</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memastikan jawaban numerik FPB masuk akal secara fisik, sosial, dan satuan pengukuran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau kewajaran angka akhir terhadap konteks cerita (jumlah orang, panjang potongan, ukuran ubin).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajaran satuan (meter vs sentimeter, orang vs barang)</li>
    <li>Kewajaran besaran: mungkinkah 1 kotak berisi 0 barang atau pecahan barang?</li>
    <li>Menjawab tepat apa yang ditanyakan soal (jumlah kelompok vs isi tiap kelompok)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi kontekstual adalah pemeriksaan kecocokan dimensi satuan, tipe bilangan (bulat untuk benda diskrit), dan kesesuaian entitas yang ditanyakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca ulang kalimat tanya terakhir di soal; 2) Cocokkan variabel jawaban (d, a/d, b/d, atau (a+b)/d) dengan pertanyaan; 3) Cek apakah satuan jawaban sesuai permintaan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal menanyakan 'panjang maksimal tiap potongan tali dalam meter' untuk tali 270 cm dan 150 cm. FPB = 30 cm. Jika menjawab '30 meter', itu tidak masuk akal karena lebih panjang dari tali asal! Jawaban wajar dan benar adalah 0,3 meter. Latihan: 90 siswa dan 72 guru dibagi rata ke kelompok terbanyak; seorang siswa menjawab '18 siswa per kelompok'. Mengapa jawaban itu keliru secara konteks? (Kunci: 18 adalah jumlah kelompoknya; isi siswa per kelompok adalah 90/18 = 5 siswa).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada interpretasi kalimat soal dan dimensi satuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menjadi pengantar langsung ke katalog kesalahan lazim pada Bab 15 (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka yang benar secara hitung (60 atau 18) tetapi salah label satuan atau salah subjek.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan lazim soal FPB</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima sumber kesalahan paling sering dalam penyelesaian soal FPB beserta cara mendiagnosis dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Tertukar rumus FPB dan KPK pada pohon faktor atau tabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas kesalahan klasik mengambil pangkat terbesar (KPK) atau mengalikan seluruh pembagi di tabel saat mencari FPB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan memperbaiki kekeliruan antara aturan FPB (irisan pangkat minimum) dan KPK (gabungan pangkat maksimum).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan pangkat terbesar vs pangkat terkecil pada faktorisasi prima</li>
    <li>Jebakan tabel sengkedan: mengalikan kolom kiri yang tidak membagi semua angka</li>
    <li>Aturan mnemonik: FPB = 'Fokus Pembagi Bersama (min)', KPK = 'Kumpulkan Pangkat Maksimum'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada faktorisasi prima, FPB hanya mengambil prima persekutuan dengan eksponen min(α_i, β_i), sedangkan KPK mengambil seluruh prima dengan eksponen max(α_i, β_i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa hasil: jika hasil &gt; min(a, b), pasti Anda menghitung KPK atau kelipatan, bukan FPB; 2) Ulangi pengambilan pangkat dengan memilih pangkat terkecil dari prima yang muncul di semua bilangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan 36 = 2^2 × 3^2 dan 48 = 2^4 × 3^1. Kesalahan lazim: mengambil 2^4 × 3^2 = 144 (itu KPK!). Perbaikan FPB: ambil pangkat terkecil 2^2 × 3^1 = 12. Latihan: Temukan dan perbaiki kesalahan perhitungan FPB(45, 75) yang menghasilkan 225! (Kunci: 45=3^2×5, 75=3×5^2; 225 adalah KPK, sedangkan FPB = 3×5 = 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penurunan KPK secara panjang (lihat Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Mengulas kembali Subbab 5.B–5.C dari sudut pandang pencegahan galat (Kemendikdasmen RI, Modul FPB/KPK) (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh faktor prima termasuk yang tidak dimiliki bersama.</p>

  </details>

  <details>
  <summary><h3>B. Tertukar antara nilai FPB (banyak kelompok) dan isi per kelompok</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengatasi kebingungan membaca hasil bagi a/d dan b/d versus nilai d itu sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pertanyaan yang meminta nilai d dari pertanyaan yang meminta a/d, b/d, atau (a + b)/d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan pertanyaan: 'berapa plastik?' → d; 'berapa apel per plastik?' → a/d</li>
    <li>Pertanyaan total item per paket → (a + b)/d</li>
    <li>Contoh soal pilihan ganda pengecoh yang memuat kedua angka tersebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a barang A dan b barang B yang dikemas menjadi d = FPB(a, b) paket, d adalah jumlah paket, a/d adalah banyak A per paket, b/d adalah banyak B per paket, dan (a+b)/d adalah total barang per paket.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(a, b), x = a/d, y = b/d; 2) Tulis label eksplisit: d = jumlah paket, x = isi A, y = isi B; 3) Pilih angka yang persis ditanyakan oleh kalimat tanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 84 jeruk dan 60 mangga dikemas dalam kantong terbanyak. FPB(84, 60) = 12 kantong, tiap kantong berisi 7 jeruk dan 5 mangga (total 12 buah). Jika soal bertanya 'Berapa banyak jeruk di tiap kantong?', jawaban yang benar adalah 7 (bukan 12!). Latihan: 140 buku dan 105 pensil dibagikan rata ke siswa terbanyak; berapa total alat tulis yang diterima setiap siswa? (Kunci: FPB=35 siswa; tiap siswa menerima 4 + 3 = 7 alat tulis).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada soal pengelompokan homogen maupun heterogen.</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi jebakan yang sering muncul sejak Bab 1–3 dan sering diuji di Bab 16 (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menghitung begitu FPB ditemukan tanpa membaca kembali apakah soal menanyakan isi tiap paket.</p>

  </details>

  <details>
  <summary><h3>C. Berhenti pada pembagi persekutuan yang belum terbesar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyoroti kebiasaan berhenti membagi ketika masih ada faktor bersama yang tersisa pada hasil bagi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi bahwa pembagi kandidat belum maksimal dan melanjutkannya hingga tercapai FPB sejati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya berhenti saat melihat angka sama-sama genap atau kelipatan 3</li>
    <li>Perbaikan bertahap: mengalikan pembagi awal dengan FPB dari hasil bagi</li>
    <li>Penerapan pada tabel sengkedan yang terputus di tengah jalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu pembagi persekutuan d &lt; FPB(a, b) selalu memenuhi FPB(a/d, b/d) = k &gt; 1, sehingga FPB sejati adalah d × k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setelah mendapat kandidat d, hitung x = a/d dan y = b/d; 2) Uji FPB(x, y); 3) Jika FPB(x, y) = k &gt; 1, perbaiki d ← d × k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 108 dan 72, jika berhenti di pembagi 12 maka tersisa (9, 6). Karena FPB(9, 6) = 3 &gt; 1, jawaban 12 salah! FPB sejati adalah 12 × 3 = 36 dengan hasil akhir (3, 2). Latihan: Perbaiki perhitungan FPB(160, 240) yang berhenti pada angka 40! (Kunci: 160/40 = 4, 240/40 = 6; FPB(4,6)=2 → FPB = 40×2 = 80).</p>
  <h4>Batas Cakupan</h4>
  <p>Terkecuali jika soal memang membatasi jumlah wadah ≤ W sehingga pembagi di bawah FPB sengaja dipilih (lihat Subbab 2.B).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi Subbab 14.C dengan analisis pola kesalahan siswa (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua faktor bersama sudah habis hanya karena telah membagi dengan 2 dan 3.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan perbedaan satuan atau angka desimal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah kesalahan fatal menghitung FPB pada dua besaran yang satuannya belum disamakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki kesalahan pencampuran satuan panjang, massa, atau waktu sebelum menghitung FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan mencampur meter dan sentimeter (mis. 2,4 m dan 90 cm dihitung FPB(24, 90))</li>
    <li>Kesalahan mencampur kilogram dan gram, atau jam dan menit</li>
    <li>Prosedur wajib: normalisasi satuan ke skala bulat terkecil di baris pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi FPB hanya terdefinisi sah pada pasangan bilangan bulat dalam satuan yang identik: L_1 = a·u dan L_2 = b·u.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis satuan di sebelah setiap angka soal; 2) Konversi semua angka ke satuan terkecil agar bulat dan seragam; 3) Baru jalankan FPB; 4) Kembalikan satuan sesuai permintaan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pita 1,8 m dan 120 cm dipotong sama panjang. Kesalahan: menghitung FPB(18, 120) = 6 atau mengira 1,8 m = 18 cm. Benar: 1,8 m = 180 cm, sehingga FPB(180, 120) = 60 cm. Latihan: Perbaiki kesalahan mencari FPB dari 2,5 kg dan 750 gram yang dikerjakan sebagai FPB(25, 750)! (Kunci: 2,5 kg = 2500 gram → FPB(2500, 750) = 250 gram = 0,25 kg).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh besaran fisis dalam soal cerita aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali disiplin konversi Bab 4 (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser koma desimal hanya 1 langkah saat mengubah meter ke sentimeter (mengira 1 m = 10 cm).</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan syarat d &gt; r pada pembagian bersisa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas kesalahan menerima nilai FPB(a - r, b - r) yang ternyata lebih kecil atau sama dengan sisa r.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatalkan kandidat pembagi yang melanggar syarat 0 ≤ r &lt; d pada soal pembagian bersisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa sisa pembagian tidak pernah boleh ≥ pembagi</li>
    <li>Menguji setiap kandidat faktor d terhadap max(r_i)</li>
    <li>Menjelaskan secara logis kepada pembaca mengapa soal tanpa d &gt; r tidak punya solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak algoritma pembagian untuk sisa r adalah d &gt; r. Nilai FPB(a - r, b - r) ≤ r tidak sah sebagai pembagi bersisa r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setelah memperoleh d = FPB(a - r_1, b - r_2); 2) Uji ketidaksamaan d &gt; max(r_1, r_2); 3) Jika gagal, nyatakan tidak ada pembagi yang memenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mencari pembagi terbesar agar 39 bersisa 7 dan 55 bersisa 7. FPB(39-7, 55-7) = FPB(32, 48) = 16 &gt; 7 (sah). Namun jika soal meminta sisa 17 untuk 41 dan 57: FPB(24, 40) = 8 ≤ 17 → tidak sah (mustahil!). Latihan: Jelaskan mengapa d = 6 tidak sah untuk soal '30 dan 42 dibagi d bersisa 6'! (Kunci: Jika dibagi 6, sisa 30 dan 42 adalah 0, bukan 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada definisi sisa pembagian bulat baku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan mengingatkan kembali aturan ketat Bab 7 dan Bab 12 (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak melakukan uji balik a mod d == r setelah menghitung FPB(a - r, b - r).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita FPB</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan bank model soal cerita FPB dari tingkat dasar hingga olimpiade/penalaran terbalik untuk menguji penguasaan menyeluruh.</p>

  <details>
  <summary><h3>A. Soal cerita paket bantuan dan acara sekolah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih soal cerita standar tiga jenis barang dengan pertanyaan gabungan (banyak paket dan total isi per paket).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal cerita pengemasan multi-item secara runtut dan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi data tiga kuantitas dari paragraf cerita</li>
    <li>Penghitungan FPB tiga bilangan</li>
    <li>Menjawab pertanyaan berangkai tentang isi per paket dan selisih antar-item</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model paket tiga item memetakan (a, b, c) ke d = FPB(a, b, c) dan vektor komposisi (a/d, b/d, c/d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat a, b, c; 2) Hitung d = FPB(a, b, c); 3) Hitung a/d, b/d, c/d; 4) Jawab pertanyaan turunan (mis. selisih item A dan B dalam tiap paket).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: OSIS menyiapkan 96 buku, 144 pulpen, dan 120 penggaris untuk panti asuhan. Banyak paket maksimal = FPB(96, 144, 120) = 24 paket. Tiap paket berisi 4 buku, 6 pulpen, 5 penggaris; selisih pulpen dan buku per paket adalah 6 - 4 = 2. Latihan: Panitia punya 105 kue cokelat, 140 kue keju, dan 175 kue kacang. Berapa kotak terbanyak dan total kue per kotak? (Kunci: 35 kotak, isi 3+4+5 = 12 kue/kotak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengandung sisa atau perubahan stok di tengah cerita.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penerapan langsung Bab 3 dan Bab 6 (Marecek dkk., 2020, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjawab pertanyaan tambahan seperti selisih atau total item per paket.</p>

  </details>

  <details>
  <summary><h3>B. Soal cerita pemotongan bahan, kebun, dan ubin</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggabungkan soal cerita 1D (potongan kayu/tali) dan 2D (petak persegi/jarak tanam pohon di keliling kebun).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan pemasangan pagar/pohon berjarak sama di sekeliling persegi panjang serta pengubinan luas memakai FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak tanam maksimal di sekeliling kebun p × l (jarak s = FPB(p, l))</li>
    <li>Banyak pohon di sekeliling persegi panjang tertutup: 2(p + l) / s</li>
    <li>Membedakan keliling tertutup (banyak pohon = banyak jarak) vs garis lurus terbuka (banyak titik = banyak jarak + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kebun persegi panjang berukuran p × l yang ditanami pohon di sekelilingnya (termasuk keempat sudut) dengan jarak seragam maksimal s, berlaku s = FPB(p, l) dan banyak pohon N = 2(p + l)/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jarak maksimal s = FPB(p, l); 2) Hitung keliling K = 2(p + l); 3) Untuk loop tertutup, banyak pohon = K / s; 4) Untuk pagar lurus terbuka (ujung ke ujung), banyak tiang = (L / s) + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kebun berukuran 84 m × 60 m ditanami pohon mangga di sekelilingnya dengan jarak sama dan maksimal (sudut ikut ditanami). Jarak s = FPB(84, 60) = 12 m. Keliling = 2(84+60) = 288 m. Banyak pohon = 288 / 12 = 24 pohon. Latihan: Taman 150 m × 105 m dipasang lampu di sekelilingnya dengan jarak seragam maksimal. Berapa jarak antar-lampu dan total lampunya? (Kunci: jarak 15 m, total 2(150+105)/15 = 34 lampu).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan keempat sudut wajib ditempati titik/pohon.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi spasial Bab 4 (Subbab 4.D) ke perimeter tertutup (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah +1 atau mengurang -4 secara keliru pada keliling tertutup karena mencampurkan rumus garis lurus terbuka dengan loop tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Soal cerita dengan pengurangan stok rusak atau cadangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih soal cerita multi-kalimat yang menyisipkan peristiwa penyusutan stok sebelum pembagian rata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan kronologi pengurangan stok (rusak/terjual/disimpan) sebelum menghitung FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menelusuri alur waktu cerita: stok awal → pengurangan → pembagian rata</li>
    <li>Membedakan sisa seragam (dengan syarat d &gt; r) dari stok afkir</li>
    <li>Menyajikan jawaban akhir yang menjawab kondisi setelah perubahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika stok awal (a_0, b_0) berkurang (Δ_a, Δ_b) sebelum dikemas, maka FPB dihitung terhadap (a_0 - Δ_a, b_0 - Δ_b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung stok akhir siap bagi: a = a_0 - Δ_a, b = b_0 - Δ_b; 2) Hitung d = FPB(a, b); 3) Verifikasi syarat tambahan bila berupa sisa pembagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Petani memanen 110 jeruk dan 85 apel. Sebanyak 14 jeruk diberikan ke tetangga dan 13 apel disimpan untuk keluarga, sisanya dikemas rata ke keranjang terbanyak. Siap bagi: 110 - 14 = 96 jeruk dan 85 - 13 = 72 apel. FPB(96, 72) = 24 keranjang (isi 4 jeruk dan 3 apel). Latihan: Toko punya 150 baju dan 110 celana; 18 baju dan 14 celana laku terjual, sisanya dipaketkan rata terbanyak. Berapa paketnya? (Kunci: FPB(132, 96) = 12 paket).</p>
  <h4>Batas Cakupan</h4>
  <p>Peristiwa perubahan stok terjadi sebelum pembagian, bukan sesudahnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 7 dan Bab 12 dalam bentuk narasi panjang (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung FPB(110, 85) = 5 dan mengabaikan kalimat kedua soal.</p>

  </details>

  <details>
  <summary><h3>D. Soal cerita melibatkan pecahan atau persentase pengurang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memadukan aritmetika persentase/pecahan dasar sebagai langkah pra-pemrosesan sebelum mencari FPB.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kuantitas bulat dari persentase atau pecahan terlebih dahulu lalu menentukan FPB-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung sisa persentase (100% - p%) × stok awal</li>
    <li>Memastikan hasil konversi persentase bernilai bulat sebelum FPB</li>
    <li>Mengemas sisa hasil konversi ke kelompok terbanyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pengurangan proporsional p%, kuantitas bersih adalah a = a_0 × (100 - p)/100, yang harus menghasilkan bilangan bulat sebelum diteruskan ke FPB(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung nilai bersih a dan b dari persentase/pecahan yang tersisa; 2) Pastikan a, b ∈ Z+; 3) Hitung d = FPB(a, b) dan komposisi paket.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gudang menyimpan 200 kaleng susu dan 150 bungkus biskuit. Sebanyak 10% susu dan 20% biskuit disisihkan untuk cadangan, sisanya dibagi rata ke panti terbanyak. Bersih: susu = 90% × 200 = 180, biskuit = 80% × 150 = 120. FPB(180, 120) = 60 panti (3 susu, 2 biskuit). Latihan: Dari 160 buku dan 120 pensil, 25% buku dan 10% pensil rusak. Berapa paket terbanyak dari sisanya? (Kunci: 120 buku dan 108 pensil → FPB = 12 paket).</p>
  <h4>Batas Cakupan</h4>
  <p>Persentase hanya digunakan pada angka yang menghasilkan bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi FPB dengan aplikasi aritmetika sosial dasar (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari FPB dari persentasenya (FPB(90, 80)) alih-alih dari jumlah barangnya (FPB(180, 120)).</p>

  </details>

  <details>
  <summary><h3>E. Soal penalaran terbalik: menentukan pasangan bilangan dari FPB</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membalik masalah: diketahui nilai FPB (dan mungkin jumlah atau hasil kali dua bilangan), pembaca diminta mencari pasangan bilangannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi pasangan (a, b) jika diketahui d = FPB(a, b) beserta syarat jumlah a + b atau hasil kali a × b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi baku: a = d·x dan b = d·y dengan FPB(x, y) = 1</li>
    <li>Menyelesaikan a + b = S → x + y = S/d dengan x, y koprima</li>
    <li>Menyelesaikan a × b = P → x × y = P/d^2 dengan x, y koprima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pasangan (a, b) dengan FPB(a, b) = d dapat ditulis tunggal sebagai a = d·x dan b = d·y dengan x, y ∈ Z+ dan FPB(x, y) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis a = d·x, b = d·y (syarat wajib FPB(x, y) = 1); 2) Substitusi ke persamaan jumlah (x + y = S/d) atau hasil kali (x·y = P/d^2); 3) Daftarkan pasangan (x, y) yang koprima; 4) Kalikan kembali dengan d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua bilangan memiliki FPB = 12 dan jumlah = 84. Tulis a = 12x, b = 12y → x + y = 84/12 = 7 dengan FPB(x, y) = 1. Pasangan koprima (x, y) yang berjumlah 7 ialah (1, 6), (2, 5), dan (3, 4). Jadi pasangan (a, b) yang mungkin adalah (12, 72), (24, 60), dan (36, 48). Latihan: Jika FPB(a, b) = 15 dan a + b = 105 (dengan a &lt; b), tentukan semua pasangan (a, b)! (Kunci: x+y=7, koprima (1,6),(2,5),(3,4) → (15,90), (30,75), (45,60)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk dua bilangan dengan syarat jumlah, selisih, atau hasil kali sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan representasi koprima dari Subbab 1.E dan 9.A untuk penalaran aljabar dasar (Rosen, 2011, Ch. 3 (§3.3–3.4)).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mensyaratkan FPB(x, y) = 1, misalnya pada x + y = 8 ikut memasukkan (2, 6) yang akan menghasilkan FPB = 24, bukan 12.</p>

  </details>

  <details>
  <summary><h3>F. Soal cerita bertingkat gabungan FPB dan pembagian bersisa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggabungkan beberapa aturan buku dalam satu soal cerita komprehensif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah soal cerita kompleks yang memadukan konversi satuan, sisa seragam, dan batas kapasitas menjadi sub-langkah teratur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi soal panjang menjadi tahap-tahap kecil</li>
    <li>Menerapkan syarat sisa d &gt; r dan batas wadah secara bersamaan</li>
    <li>Audit akhir seluruh kondisi soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah komprehensif mengintegrasikan minimal dua kendala simultan: misalnya sisa seragam r dan batas ukuran kelompok k ≤ W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Normalisasi satuan; 2) Kurangkan sisa r; 3) Hitung d = FPB; 4) Daftarkan faktor d yang memenuhi d &gt; r dan d ≤ W; 5) Hitung komposisi akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tersedia 185 buku dan 137 pensil. Setelah disisihkan masing-masing 5 buah sebagai arsip, sisanya dibagikan rata ke beberapa sekolah dengan syarat banyak sekolah ≤ 20. Stok bagi: 180 buku dan 132 pensil. FPB(180, 132) = 12. Faktor 12 sudah &gt; 5 dan ≤ 20! Jadi ada 12 sekolah (tiap sekolah 15 buku dan 11 pensil, arsip masing-masing 5). Latihan: 248 mL cairan A dan 188 mL cairan B dituang ke botol seragam terbanyak ≤ 25 botol dengan sisa masing-masing 8 mL; berapa botol dipakai? (Kunci: FPB(240,180)=60; faktor terbesar ≤ 25 dan &gt; 8 adalah 20 botol).</p>
  <h4>Batas Cakupan</h4>
  <p>Soal tetap dalam ranah aritmetika FPB tanpa aljabar multivariabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak latihan soal cerita sebelum masuk ke proyek terapan pada Bab 17 (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil FPB = 60 pada latihan di atas tanpa memeriksa batas atas ≤ 25 botol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Proyek pembagian rata</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengarahkan pembaca merancang lima proyek nyata berbasis FPB lengkap dengan perencanaan stok, perhitungan, validasi, dan pelaporan.</p>

  <details>
  <summary><h3>A. Proyek 1: Merancang paket bantuan sosial tanpa sisa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memandu penyusunan rencana pengemasan paket sembako komunitas dengan simulasi angka nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rancangan paket bantuan tiga komoditas beserta rencana penyesuaian stok jika FPB awal terlalu kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inventarisasi stok awal tiga komoditas</li>
    <li>Perhitungan FPB awal dan evaluasi kelayakan jumlah penerima</li>
    <li>Simulasi penyesuaian minimal bila FPB awal = 1 atau &lt; target penerima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana distribusi FPB adalah tabel keputusan yang memuat stok awal, penyesuaian (jika ada), jumlah paket FPB, komposisi per paket, dan verifikasi total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Data stok (a, b, c); 2) Hitung d = FPB(a, b, c); 3) Jika d &lt; target_min, tentukan target k dan hitung Δ_i = (k - (a_i mod k)) mod k; 4) Susun tabel distribusi final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Posko memiliki 144 kg beras, 108 liter minyak, dan 90 kaleng sarden. FPB(144, 108, 90) = 18 paket (8 beras, 6 minyak, 5 sarden). Jika target minimal 36 penerima, 90 mod 36 = 18 → tambah 18 sarden menjadi 108 sehingga FPB(144,108,108) = 36 paket! Latihan: Rancang paket untuk 120 buku, 96 tas, dan 80 botol minum, lalu tentukan tambahan minimal pada botol minum agar bisa dibuat 24 paket! (Kunci: FPB awal=8 paket; untuk 24 paket, 80 mod 24 = 8 → tambah 16 botol menjadi 96).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya pembelian tambahan; fokus pada kelayakan matematis kuantitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, Bab 6, dan Subbab 9.F dalam satu proyek logistik (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah semua stok secara acak padahal cukup menyesuaikan satu item yang tidak habis dibagi target.</p>

  </details>

  <details>
  <summary><h3>B. Proyek 2: Tata letak petak kebun dan pemasangan ubin persegi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merancang proyek pemetaan lahan persegi panjang menjadi petak-petak persegi seragam beserta titik tanam keliling.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat skema pembagian lahan p × l menjadi ubin/petak persegi s × s terbesar dan menghitung kebutuhan titik batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran panjang dan lebar serta penyamaan satuan ke cm atau dm</li>
    <li>Penentuan ukuran petak s = FPB(p, l) dan jumlah petak (p/s)×(l/s)</li>
    <li>Penghitungan jumlah ajir/patok batas di sekeliling dan perpotongan kisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi persegi berukuran (p/s) × (l/s) petak, jumlah titik sudut kisi total adalah ((p/s) + 1) × ((l/s) + 1), sedangkan titik di keliling luar adalah 2(p/s + l/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Konversi p, l ke satuan bulat; 2) Hitung s = FPB(p, l); 3) Hitung petak = (p/s)×(l/s); 4) Hitung patok keliling = 2(p + l)/s dan patok seluruh kisi = (p/s + 1)(l/s + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lahan 18 m × 12 m dibagi menjadi petak persegi terbesar. s = FPB(18, 12) = 6 m. Terbentuk (18/6)×(12/6) = 3 × 2 = 6 petak berukuran 6 m × 6 m. Jumlah patok seluruh kisi = (3+1)×(2+1) = 12 patok. Latihan: Rancang pembagian lantai 4,5 m × 3,0 m menjadi ubin persegi terbesar (dalam cm) dan hitung jumlah ubinnya! (Kunci: 450 cm × 300 cm → s = 150 cm, jumlah ubin = 3 × 2 = 6 ubin).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan lahan berbentuk persegi panjang siku-siku sempurna.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 4.D dan 16.B ke proyek perancangan ruang (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah patok kisi hanya dengan jumlah petak (6) atau lupa menambahkan +1 pada masing-masing dimensi.</p>

  </details>

  <details>
  <summary><h3>C. Proyek 3: Pemotongan bahan bangunan hemat limbah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyusun rencana pemotongan beberapa panjang kayu/besi dengan membandingkan solusi FPB (nol sisa) dan solusi panjang komersial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua skenario pemotongan bahan berdasarkan jumlah potongan, jumlah irisan gergaji, dan total limbah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inventarisasi panjang batang bahan (mis. 4 batang berbeda panjang)</li>
    <li>Skenario A: potongan seragam FPB (limbah = 0)</li>
    <li>Skenario B: potongan tetap di bawah batas panjang maksimum (lihat Subbab 4.E)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi bahan proyek didefinisikan sebagai rasio panjang terpakai terhadap total panjang bahan awal, yang bernilai 100% apabila panjang potong membagi FPB seluruh batang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = FPB(L_1, L_2, L_3, L_4); 2) Pilih faktor k dari d yang sesuai syarat panjang; 3) Hitung potongan per batang L_i/k dan jumlah irisan (L_i/k - 1); 4) Bandingkan dengan panjang komersial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat batang besi berukuran 240 cm, 300 cm, 360 cm, dan 420 cm dipotong sama panjang dengan syarat panjang ≤ 45 cm. FPB(240, 300, 360, 420) = 60 cm. Faktor 60 yang ≤ 45 cm ialah 30 cm. Total potongan = 8+10+12+14 = 44 potong dengan limbah 0 cm! Latihan: Hitung total potongan dan limbah 0 untuk tiga kayu 180 cm, 270 cm, 315 cm dengan syarat panjang ≤ 30 cm! (Kunci: FPB=45 cm; faktor terbesar ≤ 30 ialah 15 cm → 12+18+21 = 51 potong).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan ketebalan mata gergaji (kerf) dalam perhitungan aritmetika murni.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4, Bab 6, dan Subbab 12.E (Rujukan: Marecek dkk., Prealgebra 2e (OpenStax, 2020), §2.4–2.5.)</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong langsung 45 cm saat syaratnya ≤ 45 cm sehingga menghasilkan sisa buangan 30 cm, 30 cm, 0 cm, 15 cm.</p>

  </details>

  <details>
  <summary><h3>D. Proyek 4: Audit dan penyederhanaan data rasio inventaris</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih pembaca membuat ringkasan rasio stok dan proporsi bagian dalam bentuk pecahan paling sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit daftar stok multi-kategori dengan menyederhanakan rasio dan proporsi tiap item memakai FPB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung proporsi tiap barang terhadap total stok: a_i / ∑ a_j</li>
    <li>Menyederhanakan setiap pecahan proporsi menggunakan FPB</li>
    <li>Menyusun rasio antar-barang dalam bentuk paling sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi tereduksi kategori i adalah (a_i / d_i) / (T / d_i) dengan T = ∑ a_j dan d_i = FPB(a_i, T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan total seluruh stok T = a + b + c; 2) Hitung rasio sederhana memakai FPB(a, b, c); 3) Untuk tiap item, sederhanakan pecahan a_i/T memakai FPB(a_i, T); 4) Cek apakah jumlah pecahan tereduksi = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Stok kelas terdiri dari 48 buku matematika, 72 buku IPA, dan 120 buku bahasa (total T = 240). FPB(48, 72, 120) = 24 → rasio 2 : 3 : 5. Proporsi: 48/240 = 1/5 (FPB=48), 72/240 = 3/10 (FPB=24), 120/240 = 1/2 (FPB=120). Cek: 1/5 + 3/10 + 1/2 = 1. Latihan: Sederhanakan rasio dan proporsi stok 45 merah, 60 biru, 75 hijau! (Kunci: T=180; FPB=15 → rasio 3:4:5; proporsi 1/4, 1/3, 5/12).</p>
  <h4>Batas Cakupan</h4>
  <p>Proporsi dinyatakan dalam pecahan biasa paling sederhana, bukan pembulatan desimal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep FPB pembagian rata dengan penyederhanaan pecahan Bab 13 (Rujukan: Niven, Zuckerman, &amp; Montgomery, An Introduction to the Theory of Numbers (5th ed., Wiley, 1991), Ch. 1.)</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi a_i dan T dengan FPB(a, b, c) saja tanpa melanjutkan penyederhanaan jika masih bisa dibagi lagi terhadap T.</p>

  </details>

  <details>
  <summary><h3>E. Proyek 5: Menyusun laporan pembagian rata yang dapat diaudit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyusun standar dokumentasi penyelesaian masalah pembagian rata agar mudah diperiksa pihak lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan satu halaman berisi data awal, metode FPB terpilih, langkah hitung, verifikasi koprima, dan tabel distribusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen wajib laporan: input &amp; satuan, metode FPB, hasil d, rincian isi paket</li>
    <li>Bukti verifikasi: FPB(x, y, ...) = 1 dan konservasi total</li>
    <li>Catatan batas dan sisa (jika ada)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan pembagian rata yang teraudit adalah dokumen ringkas yang mencantumkan jejak langkah dari input terverifikasi hingga bukti kekoprimaan hasil bagi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat input &amp; konversi satuan; 2) Tulis proses FPB (Euclid/tabel/faktorisasi); 3) Tulis komposisi paket dan sisa; 4) Lampirkan dua bukti cek (perkalian balik + FPB hasil bagi = 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan distribusi 156 roti dan 108 susu: Input (156, 108). Euclid: 156=108×1+48; 108=48×2+12; 48=12×4+0 → FPB = 12 paket. Komposisi: 13 roti + 9 susu per paket. Audit: FPB(13, 9) = 1 dan 12×13 = 156, 12×9 = 108 (Sah!). Latihan: Susun ringkasan audit 4 baris untuk pembagian 140 apel dan 98 jeruk! (Kunci: FPB=14 paket, isi 10 apel + 7 jeruk, FPB(10,7)=1, 14×17=238).</p>
  <h4>Batas Cakupan</h4>
  <p>Format laporan bersifat ringkas operasional, bukan makalah ilmiah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan pembaca menghadapi evaluasi menyeluruh di Bab 18 (Rujukan: Euclid (terj. Heath), The Thirteen Books of Euclid's Elements (1956), Book VII, Prop. 1–3.)</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan angka jawaban akhir tanpa menyertakan langkah kerja dan bukti verifikasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Menguji FPB</h2></summary>

<p><strong>Catatan:</strong> Bab penutup buku ini menyajikan evaluasi komprehensif mulai dari kasus batas definisi, uji kecepatan metode, hingga paket latihan terpadu untuk mengonfirmasi penguasaan FPB dalam pembagian rata.</p>

  <details>
  <summary><h3>A. Uji kasus batas: FPB(a, a), FPB(1, a), dan FPB(0, a)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji pemahaman definisi formal FPB pada bilangan kembar, satuan 1, dan bilangan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai FPB pada kasus ekstrem a = b, a = 1, dan a = 0 serta menjelaskan maknanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>FPB(a, a) = a untuk a &gt; 0</li>
    <li>FPB(1, a) = 1 untuk semua a ∈ Z+</li>
    <li>FPB(0, a) = |a| untuk a ≠ 0 (karena setiap bilangan membagi 0, termasuk |a|), dan mengapa FPB(0, 0) = 0 atau tak terdefinisi secara klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ Z+: FPB(a, a) = a, FPB(1, a) = 1, dan FPB(0, a) = a (karena a | 0 dan a | a serta tidak ada pembagi a yang lebih besar dari a). Dalam konteks pembagian rata fisik, stok 0 berarti satu jenis barang kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a == b &gt; 0 → hasil a; 2) Jika salah satu bilangan 1 → hasil 1; 3) Jika satu bilangan 0 dan lainnya a &gt; 0 → hasil a (sisa nol pada pembagian 0 oleh a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: FPB(25, 25) = 25; FPB(1, 999) = 1; FPB(0, 36) = 36 (0 = 36×0, sehingga 36 membagi 0 dan 36!). Latihan: Hitung FPB(0, 48), FPB(1, 48), dan FPB(48, 48)! (Kunci: 48, 1, 48).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pembagian rata fisik nyata, stok 0 bermakna kategori tersebut tidak ada, sehingga pembagian rata cukup mempertimbangkan kategori yang tersedia.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan definisi formal dari Bab 1 dan merujuk Rosen (2011), Ch. 3 (§3.3) &amp; Niven dkk. (1991), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira FPB(0, 36) = 0 karena menyamakannya dengan perkalian 0 × 36 = 0.</p>

  </details>

  <details>
  <summary><h3>B. Uji kompetensi algoritma Euclid dan bilangan besar</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji ketepatan dan ketahanan pembaca dalam menghitung FPB bilangan tiga hingga empat digit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan perhitungan FPB bilangan besar dengan Algoritma Euclid dan memverifikasi hasil baginya tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan berwaktu Algoritma Euclid pada bilangan 3–4 digit</li>
    <li>Kombinasi trik homogenitas (keluarkan faktor 10/5/2) dan selisih dekat</li>
    <li>Verifikasi kekoprimaan hasil bagi akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan komputasi FPB ditunjukkan oleh kemampuan mereduksi sembarang pasangan (a, b) ≤ 10.000 menjadi bentuk FPB = r_k dengan bukti kekoprimaan a/r_k dan b/r_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Keluarkan faktor jelas bila ada; 2) Jalankan pembagian Euclid berulang; 3) Cek x = a/d dan y = b/d harus bulat dan koprima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji FPB(1.292, 969). 1292 = 969×1 + 323; 969 = 323×3 + 0 → FPB = 323. Cek: 1292/323 = 4, 969/323 = 3, FPB(4,3) = 1. Latihan: Hitung FPB(1.428, 1.071) dan FPB(2.145, 1.365)! (Kunci: 357 dan 195).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada operasi manual empat digit; bilangan kriptografi ratusan digit memerlukan komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali materi Bab 5 dan Bab 10 (Rujukan: Knuth, The Art of Computer Programming Vol. 2 (3rd ed., Addison-Wesley, 1997), §4.5.2.)</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengurangkan pada langkah pembagian bersusun saat menentukan sisa r.</p>

  </details>

  <details>
  <summary><h3>C. Uji diskriminasi model: FPB, KPK, sisa, atau penyesuaian stok</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji ketepatan memilih strategi pada kumpulan soal acak tanpa label bab.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan soal acak ke dalam kategori yang tepat (FPB murni, FPB bersisa seragam, FPB bersisa berbeda, koprima, atau KPK) dalam sekali baca.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan cepat struktur soal tanpa petunjuk judul bab</li>
    <li>Penolakan soal jebakan KPK</li>
    <li>Penanganan syarat d &gt; r pada soal bersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompetensi pemodelan adalah ketepatan memetakan deskripsi verbal ke operator dan transformasi input yang sesuai sebelum menghitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Klasifikasikan jenis masalah (bagi rata / potong / sisa sama / sisa beda / kelipatan jadwal); 2) Terapkan prapemrosesan (konversi satuan atau kurangi sisa); 3) Hitung dan audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) '68 dan 104 dibagi d bersisa 8' → FPB(60, 96) = 12 &gt; 8 (sah). (2) 'Lampu menyala tiap 15 dan 25 menit' → KPK (Buku 11, 75 menit). (3) '49 dan 50 barang dibagi rata' → koprima FPB = 1. Latihan: Klasifikasikan dan selesaikan: '129 kue dan 177 permen dibagi rata terbanyak dengan sisa masing-masing 9 buah.' (Kunci: FPB bersisa seragam → FPB(120, 168) = 24 &gt; 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang materi KPK mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji sintesis Bab 7, 9, 11, dan 12 secara terpadu (Rujukan: Kemendikdasmen RI, Pembelajaran FPB dan KPK di SD (Repositori Kemendikdasmen, 2018), hlm. 1–12.)</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan pola soal sebelumnya secara mekanis pada soal berikutnya tanpa membaca syarat soal baru.</p>

  </details>

  <details>
  <summary><h3>D. Uji pecahan, rasio, dan penalaran terbalik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji keterhubungan antara FPB, penyederhanaan pecahan, dan rekonstruksi pasangan bilangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan pecahan rumit memakai Euclid dan menemukan pasangan bilangan dari informasi FPB serta jumlah/hasil kalinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan pecahan 3–4 digit memakai FPB</li>
    <li>Menentukan rasio tiga komponen yang tereduksi penuh</li>
    <li>Menyelesaikan soal terbalik dengan syarat FPB(x, y) = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan relasional berarti mampu bergerak dua arah: dari (a, b) ke d = FPB(a, b) maupun dari d dan relasi tambahan kembali ke (a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk pecahan a/b, pakai Euclid lalu bagi d; 2) Untuk soal terbalik, nyatakan a = d·x, b = d·y dengan FPB(x, y) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sederhanakan 403/589. Dari Euclid: 589 = 403×1 + 186; 403 = 186×2 + 31; 186 = 31×6 + 0 → FPB(589, 403) = 31 → 403/31 = 13, 589/31 = 19 → 13/19. Latihan: Dua bilangan positif memiliki FPB = 14 dan hasil kali 1.176. Tentukan semua pasangan (a, b) dengan a &lt; b! (Kunci: x·y = 1176/196 = 6; pasangan koprima (1,6) dan (2,3) → (14, 84) dan (28, 42)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pasangan bilangan dibatasi pada bilangan bulat positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 13 dan Subbab 16.E (Rujukan: Burton, Elementary Number Theory (7th ed., McGraw-Hill, 2011), §2.3–2.4.)</p>
  <h4>Kesalahan umum</h4>
  <p>Pada hasil kali 1.176, lupa membagi dengan d^2 = 14^2 = 196 (malah membagi dengan 14 saja).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi soal cerita terpadu dan analisis galat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memadukan pemecahan soal cerita panjang dengan tugas menemukan kesalahan pada pengerjaan fiktif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal cerita multi-kendala dan mengoreksi langkah pengerjaan yang keliru secara argumentatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi letak kesalahan pada solusi contoh yang salah</li>
    <li>Menyelesaikan soal cerita dengan konversi satuan, pengurangan stok, dan batas wadah</li>
    <li>Menyusun koreksi singkat berbasis bukti hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi analitis menguji kemampuan membaca kritis alur penyelesaian aritmetika serta memvalidasi konsistensi antara asumsi dan hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa konversi satuan; 2) Periksa keabsahan metode FPB; 3) Periksa syarat batas (d &gt; r, d ≤ W, atau FPB hasil bagi = 1); 4) Tulis perbaikan lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siswa X mengerjakan 'Pita 2,4 m dan 1,6 m dipotong sama panjang terbanyak dengan panjang potongan ≤ 50 cm' dan menjawab '80 cm'. Analisis galat: 80 cm memang FPB(240, 160) = 80, tetapi melanggar syarat ≤ 50 cm! Koreksi: faktor terbesar 80 yang ≤ 50 adalah 40 cm (menghasilkan 6 + 4 = 10 potong). Latihan: Koreksi jawaban '14 kelompok' untuk soal '84 kue dan 56 permen dibagi rata terbanyak'! (Kunci: 84/14=6, 56/14=4; FPB(6,4)=2 &gt; 1 → FPB sebenarnya 14×2 = 28 kelompok).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi berfokus pada ranah FPB dalam pembagian rata.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 14, 15, dan 16 dalam format asesmen autentik (Rujukan: Rosen, Elementary Number Theory and Its Applications (6th ed., Addison-Wesley, 2011), Ch. 3 (§3.3–3.4).)</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyatakan 'salah' tanpa menunjukkan langkah mana yang melanggar aturan dan berapa nilai perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Refleksi penguasaan dan peta lanjutan aritmetika</h3></summary>

  <p><strong>Catatan:</strong> Subbab terakhir buku ini merangkum capaian kompetensi pembaca dan memetakan sambungan materi ke buku-buku berikutnya pada cabang Aritmatika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penguasaan delapan pilar FPB dalam pembagian rata dan mengenali kelanjutan topik ke rumpun Pecahan serta Teori Bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap kompetensi inti: konsep partisi rata, 3 metode hitung, kasus khusus (sisa, kelipatan, koprima), dan pecahan</li>
    <li>Kaitan balik ke Buku 10 (Keterbagian), Buku 11 (KPK), dan Buku 12 (Faktorisasi Prima)</li>
    <li>Jembatan ke rumpun berikutnya (04. Pecahan: Buku 14 dan seterusnya)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penuntasan Buku 13 menandai kesiapan pembaca menggunakan FPB sebagai alat baku penyederhanaan pecahan, rasio, dan aljabar elementer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tinjau hasil uji Bab 18.A–18.E; 2) Pastikan akurasi ≥ 85% pada soal campuran dan soal cerita; 3) Gunakan daftar periksa audit (Subbab 17.E) pada setiap masalah nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkuman uji akhir mandiri — hitung FPB(234, 390) dan sederhanakan 234/390. FPB(390, 234) = 78 (via Euclid: 390 = 234×1 + 156; 234 = 156×1 + 78; 156 = 78×2 + 0), sehingga 234/390 = 3/5. Latihan penutup: Jika 234 buku dan 390 pensil dibagi rata ke kelas terbanyak, berapa kelas dan isi tiap kelas? (Kunci: 78 kelas, masing-masing 3 buku dan 5 pensil).</p>
  <h4>Batas Cakupan</h4>
  <p>Ini adalah subbab penutup Buku 13; operasi hitung pecahan lanjutan dan desimal diserahkan sepenuhnya ke rumpun 04. Pecahan (Buku 14–17).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Bab 1–18 buku "FPB dalam Pembagian Rata" serta menghubungkan rumpun 03. Pembagian, Kelipatan &amp; Faktorisasi ke rumpun 04. Pecahan, selaras dengan Marecek dkk., OpenStax Prealgebra 2e (2020), Ch. 2 &amp; Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpindah ke operasi pecahan lanjutan tanpa membiasakan penyederhanaan hasil akhir menggunakan FPB.</p>

  </details>

</details>

<details>
<summary><strong>Daftar Pustaka Kunci</strong></summary>
<ul>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill. (§2.2–2.4, §4.1).</li>
  <li>Euclid (terj. Heath, T. L.). (1956). <em>The Thirteen Books of Euclid's Elements</em>, Book VII (Prop. 1–3, 30). Dover Publications.</li>
  <li>Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi RI. (2018). <em>Pembelajaran Faktor Persekutuan Terbesar dan Kelipatan Persekutuan Terkecil di SD</em>. Repositori Kemendikdasmen (15135).</li>
  <li>Knuth, D. E. (1997). <em>The Art of Computer Programming, Volume 2: Seminumerical Algorithms</em> (3rd ed.). Addison-Wesley. (§4.5.2–4.5.3, hlm. 333–356). ISBN 0-201-89684-2.</li>
  <li>Marecek, L., Anthony-Smith, M., &amp; Mathis, A. H. (2020). <em>Prealgebra 2e</em>. OpenStax. (§2.4–2.5, §4.1–4.2, §5.6). https://openstax.org/books/prealgebra-2e</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). John Wiley &amp; Sons. (Ch. 1). ISBN 978-0-471-62546-9.</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Addison-Wesley. (Ch. 3 §3.3–3.4, Ch. 4 §4.1).</li>
</ul>
</details>
