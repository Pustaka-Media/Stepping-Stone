<h1>Pengantar Teori Grup: Aksioma, Subgrup, dan Teorema Lagrange</h1>

<h2>Daftar Bab Buku 12</h2>

<details>
<summary><h2>Bab 1: Operasi biner dan himpunan yang menyertainya</h2></summary>

<p><strong>Catatan:</strong> Himpunan dan aturan operasi harus ditetapkan sebelum sifat aljabar diperiksa. Menentukan domain dan kodomain sejak awal membantu membedakan operasi yang terdefinisi untuk semua pasangan dari aturan yang gagal pada sebagian masukan.</p>

  <details>
  <summary><h3>A. Domain dan kodomain operasi</h3></summary>

  <p><strong>Catatan:</strong> Ketertutupan tidak muncul secara otomatis hanya karena suatu aturan dituliskan sebagai operasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu aturan merupakan operasi biner pada himpunan tertentu. Pembaca juga mampu menolak penjumlahan sebagai operasi biner pada bilangan ganjil dengan menunjukkan pasangan yang hasilnya tidak berada dalam himpunan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi biner pada suatu himpunan harus menerima setiap pasangan unsur dari himpunan itu dan menghasilkan tepat satu unsur yang tetap berada di dalamnya. Karena itu, pemeriksaan mencakup keterdefinisian untuk semua pasangan dan ketertutupan hasil. Satu pasangan yang gagal sudah cukup untuk menunjukkan bahwa aturan tersebut bukan operasi biner pada himpunan itu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan G, operasi biner total adalah fungsi *:G×G→G. Artinya, setiap pasangan (a,b)∈G×G mempunyai tepat satu hasil a*b yang juga merupakan anggota G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan himpunan masukan dan keluaran, lalu uji apakah aturan terdefinisi untuk setiap pasangan masukan. Hitung hasil pasangan yang dipilih dan periksa apakah hasilnya masih berada dalam himpunan. Jika satu hasil keluar dari himpunan atau tidak terdefinisi, aturan itu bukan operasi biner total pada himpunan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada himpunan bilangan ganjil, uji penjumlahan 3+5. Langkah 1: 3 dan 5 adalah bilangan ganjil, sehingga keduanya berada dalam domain. Langkah 2: 3+5=8, sedangkan 8 bukan bilangan ganjil. Hasil akhir: Penjumlahan bukan operasi biner pada himpunan bilangan ganjil karena himpunan itu tidak tertutup terhadap penjumlahan. Verifikasi: 8÷2=4, sehingga 8 genap dan memang tidak termasuk bilangan ganjil. Latihan: Tentukan apakah penjumlahan merupakan operasi biner pada himpunan bilangan genap, lalu jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Himpunan G harus ditetapkan lebih dahulu. Pada bagian ini, ketertutupan dan keterdefinisian diperiksa tanpa mengasumsikan asosiativitas, identitas, atau invers.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep fungsi total dan keanggotaan himpunan menjadi alat untuk memeriksa operasi biner. Pembahasan ini menjadi dasar bagi prosedur verifikasi operasi pada Bab 2 dan pemeriksaan awal aksioma grup pada Bab 5; teori semigrup tidak dibahas di sini. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §0.3.</p>

  </details>

  <details>
  <summary><h3>B. Operasi aditif dan multiplikatif</h3></summary>

  <p><strong>Catatan:</strong> Satu himpunan dapat dilengkapi dengan operasi yang berbeda, dan setiap operasi menentukan identitas serta inversnya sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan identitas dan invers untuk operasi penjumlahan serta perkalian tanpa menyamakan invers aditif dengan invers perkalian. Pembaca dapat menyatakan dengan tepat himpunan tempat operasi dan invers tersebut dibahas.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi aditif dan multiplikatif merupakan cara penulisan operasi, bukan jaminan bahwa sifat tertentu berlaku. Unsur identitas dan invers harus ditentukan relatif terhadap operasi yang sedang digunakan. Satu unsur dapat memiliki invers untuk satu operasi, tetapi tidak untuk operasi yang lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam notasi aditif, a+b menyatakan hasil operasi dan 0 merupakan identitas jika 0+a=a+0=a. Dalam notasi multiplikatif, ab menyatakan hasil operasi dan e merupakan identitas jika ea=ae=a. Invers aditif a adalah unsur −a yang memenuhi a+(−a)=0; invers perkalian a⁻¹ memenuhi aa⁻¹=a⁻¹a=e jika invers itu ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat operasi yang digunakan beserta identitasnya. Untuk mencari invers suatu unsur, tentukan persamaan yang harus dipenuhi relatif terhadap identitas operasi tersebut, lalu selesaikan persamaan itu dalam himpunan yang ditetapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada ℤ dengan penjumlahan, tentukan invers aditif 7. Langkah 1: Identitas penjumlahan adalah 0, sehingga cari x yang memenuhi 7+x=0. Langkah 2: Penyelesaian persamaan itu adalah x=−7. Hasil akhir: Invers aditif 7 adalah −7. Verifikasi: 7+(−7)=0, yaitu identitas penjumlahan. Latihan: Pada ℚ dengan perkalian, tentukan invers perkalian 5/8 dan verifikasi hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kamus notasi ini tidak membuktikan bahwa suatu himpunan dengan operasi tertentu merupakan grup. Invers perkalian hanya dibahas untuk unsur yang memiliki invers dalam himpunan dan terhadap operasi perkalian yang dimaksud.</p>

  <h4>Keterkaitan</h4>
  <p>Penetapan operasi dan domain pada subbab A diperlukan sebelum identitas dan invers ditentukan. Pembedaan notasi ini menyiapkan pembahasan identitas dan invers pada Bab 3 serta aksioma grup pada Bab 5; aritmetika bilangan tidak dikembangkan sebagai teori baru. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Kesamaan operasi dan kesamaan objek</h3></summary>

  <p><strong>Catatan:</strong> Nama himpunan saja belum cukup untuk menentukan struktur aljabar; aturan operasinya juga harus dinyatakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ℤ dengan penjumlahan dan ℤ dengan perkalian merupakan struktur yang berbeda. Pembaca dapat menunjukkan bahwa ℤ dengan perkalian tidak menjadi grup karena unsur nol tidak memiliki invers perkalian, sedangkan ℤ dengan penjumlahan memenuhi sifat grup.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur yang dibahas perlu menyebutkan himpunan sekaligus operasi yang digunakan. Himpunan yang sama dapat memenuhi hukum aljabar yang berbeda ketika operasinya berubah. Perbandingan harus dilakukan dengan menguji sifat terhadap operasi masing-masing, bukan hanya melihat anggotanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur dengan satu operasi ditulis (G,*), dengan G sebagai himpunan dan * sebagai operasi yang ditetapkan. Untuk setiap a,b∈G, hasil a*b ditentukan oleh operasi tersebut; mengganti * dapat mengubah sifat struktur tanpa mengubah himpunan G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan pasangan himpunan dan operasi secara eksplisit. Periksa sifat yang relevan untuk setiap operasi secara terpisah, seperti ketertutupan, keberadaan identitas, dan keberadaan invers. Jangan memindahkan kesimpulan dari satu operasi ke operasi lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan invers unsur 2 pada ℤ dengan penjumlahan dan ℤ dengan perkalian. Langkah 1: Untuk penjumlahan, cari x∈ℤ dengan 2+x=0; diperoleh x=−2. Langkah 2: Untuk perkalian, cari y∈ℤ dengan 2y=1; tidak ada y∈ℤ yang memenuhi persamaan tersebut. Hasil akhir: Unsur 2 memiliki invers aditif di ℤ, tetapi tidak memiliki invers perkalian di ℤ, sehingga kedua struktur memiliki sifat berbeda. Verifikasi: 2+(−2)=0, sedangkan satu-satunya solusi persamaan 2y=1 di ℚ adalah y=1/2 dan 1/2∉ℤ. Latihan: Bandingkan invers aditif dan invers perkalian unsur 3 pada ℤ, lalu nyatakan operasi mana yang memberikan invers di dalam ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini menggunakan ℤ dan dua operasi yang lazim, yakni penjumlahan dan perkalian. Bagian ini tidak mengklasifikasikan semua operasi yang mungkin didefinisikan pada ℤ.</p>

  <h4>Keterkaitan</h4>
  <p>Penetapan domain dan operasi pada subbab A serta pembedaan notasi pada subbab B menjadi dasar perbandingan struktur. Cara berpikir ini digunakan kembali saat menilai aksioma pada Bab 5; pembahasan struktur dengan dua operasi berada di luar cakupan bab ini. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Operasi yang tidak total</h3></summary>

  <p><strong>Catatan:</strong> Kegagalan keterdefinisian atau ketertutupan harus diperiksa sebelum aksioma lain diuji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pembagian yang tidak terdefinisi karena penyebut nol dari pembagian yang menghasilkan bilangan di luar ℤ. Pembaca dapat menggunakan kedua jenis kegagalan tersebut untuk menolak pembagian sebagai operasi biner total pada ℤ.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu operasi biner total harus terdefinisi untuk setiap pasangan unsur pada domain. Selain itu, hasil setiap pasangan harus tetap berada dalam himpunan yang sama. Pembagian pada bilangan bulat gagal pada kedua syarat tersebut melalui jenis pasangan yang berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembagian a/b, penyebut harus memenuhi b≠0 agar hasilnya terdefinisi. Agar pembagian menjadi operasi biner total pada ℤ, hasil pembagian juga harus berada dalam ℤ untuk setiap pasangan a,b∈ℤ dengan b≠0; pasangan dengan b=0 tetap membuat aturan pembagian tidak terdefinisi sebagai operasi pada seluruh ℤ×ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu pasangan dengan penyebut nol untuk menguji keterdefinisian. Selanjutnya, gunakan pasangan dengan penyebut bukan nol untuk menguji ketertutupan, lalu pastikan apakah hasilnya berada dalam himpunan yang ditetapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji pembagian pada pasangan (1,2) dalam ℤ×ℤ. Langkah 1: Penyebut 2 tidak sama dengan 0, sehingga 1/2 terdefinisi sebagai bilangan rasional. Langkah 2: 1/2∉ℤ, sehingga hasilnya keluar dari himpunan bilangan bulat. Hasil akhir: Pembagian bukan operasi biner total pada ℤ karena pasangan ini melanggar ketertutupan; selain itu, pasangan (1,0) membuat pembagian tidak terdefinisi. Verifikasi: 2×(1/2)=1, tetapi tidak ada bilangan bulat k yang memenuhi 2k=1. Latihan: Periksa pasangan (3,0) dan (3,2) untuk menunjukkan dua jenis kegagalan pembagian pada ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian diperiksa sebagai calon operasi biner pada ℤ, bukan diasumsikan sebagai operasi total. Kegagalan keterdefinisian pada penyebut nol berbeda dari kegagalan ketertutupan, seperti 1/2∉ℤ.</p>

  <h4>Keterkaitan</h4>
  <p>Pengujian keterdefinisian dan ketertutupan mengikuti definisi operasi biner pada subbab A. Hasil pengujian dapat digunakan untuk menolak suatu calon struktur sebelum aksioma grup diperiksa pada Bab 5; teori fungsi parsial tidak dibahas lebih lanjut. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §0.3.</p>

  </details>

  <details>
  <summary><h3>E. Tabel operasi hingga</h3></summary>

  <p><strong>Catatan:</strong> Pada himpunan berhingga, seluruh pasangan masukan dapat diperiksa satu per satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketertutupan penjumlahan modulo 3 dengan menghitung seluruh sembilan pasangan masukan. Pembaca dapat menjelaskan mengapa pemeriksaan yang lengkap diperlukan untuk membuktikan sifat suatu operasi pada himpunan berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk himpunan berhingga, data operasi dapat disusun dengan mencatat hasil bagi setiap pasangan masukan berurutan. Setiap pasangan harus diperiksa, sebab satu hasil yang keluar dari himpunan sudah menggagalkan ketertutupan. Urutan masukan tetap penting meskipun suatu operasi tertentu ternyata komutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan berhingga G={g₁,…,gₙ}, data operasi mencatat nilai gᵢ*gⱼ bagi semua indeks i,j yang memenuhi 1≤i≤n dan 1≤j≤n. Pasangan masukan bersifat berurutan, sehingga posisi unsur pertama dan kedua tidak boleh diabaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua pasangan berurutan dari G×G, terapkan operasi pada setiap pasangan, lalu periksa apakah semua hasil berada dalam G. Untuk operasi modulo n, hitung hasilnya dan ambil residu yang bersesuaian modulo n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa penjumlahan modulo 3 pada G={0,1,2} untuk pasangan (2,2). Langkah 1: Jumlah bilangan bulatnya adalah 2+2=4. Langkah 2: Residu 4 modulo 3 adalah 1, sehingga 2+2≡1 (mod 3). Hasil akhir: Hasil operasi berada dalam G; pemeriksaan lengkapnya mencakup sembilan pasangan, yang seluruh hasilnya juga berada dalam G. Verifikasi: 4−1=3, yang habis dibagi 3, sehingga 4≡1 (mod 3). Latihan: Hitung 1+2 modulo 4 pada himpunan {0,1,2,3}, lalu tentukan apakah hasilnya berada dalam himpunan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan tiga kelas residu dan pemeriksaan ketertutupan atas sembilan pasangan. Pencacahan lengkap pada himpunan berhingga tidak dengan sendirinya membuktikan sifat yang sama untuk himpunan tak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan tabel menerapkan pengertian operasi total dan ketertutupan dari subbab A. Metode ini menyiapkan pemeriksaan hukum operasi pada himpunan berhingga di Bab 2 dan evaluasi struktur pada Bab 9; teori kongruensi bilangan tetap menjadi prasyarat dari teori bilangan. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Asosiativitas dan urutan pengelompokan</h2></summary>

<p><strong>Catatan:</strong> Mengelompokkan ulang berbeda dari menukar faktor. Asosiativitas mengatur penempatan kurung, sedangkan komutativitas mengatur pertukaran urutan faktor. Kedua sifat tersebut harus dibuktikan atau diuji secara terpisah.</p>

  <details>
  <summary><h3>A. Tiga unsur dalam hukum asosiatif</h3></summary>

  <p><strong>Catatan:</strong> Satu triple yang gagal cukup menggugurkan hukum universal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa pengurangan pada ℤ tidak asosiatif dengan menghitung dua pengelompokan pada triple (5, 2, 1). Pembaca juga mampu menjelaskan mengapa satu kegagalan sudah cukup untuk menyangkal pernyataan yang berlaku untuk semua triple.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum asosiatif membandingkan dua pengelompokan dari tiga unsur yang urutannya tetap sama. Untuk menyangkal hukum yang menyatakan kesamaan bagi semua triple, cukup ditemukan satu triple yang menghasilkan nilai berbeda. Sebaliknya, kesamaan pada satu triple saja belum membuktikan hukum tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi biner * pada himpunan G disebut asosiatif jika untuk setiap a, b, c ∈ G berlaku (a * b) * c = a * (b * c). Pengurangan pada ℤ merupakan operasi biner, tetapi tidak memenuhi persamaan itu untuk semua triple.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu triple a, b, c, lalu hitung (a − b) − c dan a − (b − c) secara terpisah. Jika hasilnya berbeda, operasi pengurangan tidak asosiatif pada ℤ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: operasi pengurangan pada ℤ dengan triple (5, 2, 1). Langkah 1: (5 − 2) − 1 = 3 − 1 = 2. Langkah 2: 5 − (2 − 1) = 5 − 1 = 4. Hasil akhir: 2 ≠ 4, sehingga pengurangan tidak asosiatif pada ℤ. Verifikasi: penghitungan langsung kedua ruas memberi 2 dan 4. Latihan: uji asosiativitas pengurangan pada triple (8, 3, 2) dengan menghitung kedua pengelompokan.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi yang dibahas harus terdefinisi untuk setiap pasangan unsur di G. Satu triple yang gagal cukup untuk menolak asosiativitas, sedangkan satu triple yang berhasil tidak cukup untuk membuktikannya. Contoh pengurangan ini tidak menyatakan bahwa ℤ dengan operasi tersebut merupakan grup.</p>

  <h4>Keterkaitan</h4>
  <p>Gagasan membandingkan dua pengelompokan menjadi dasar penggunaan produk dengan banyak faktor pada subbab D. Pemeriksaan satu triple sebagai sanggahan juga mengingatkan bahwa hukum grup harus berlaku untuk semua unsur, bukan hanya contoh tertentu. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Asosiatif tanpa komutatif</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan hasil pengelompokan tidak berarti faktor boleh ditukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan asosiativitas dari komutativitas melalui perkalian matriks persegi. Pembaca dapat menunjukkan bahwa perkalian matriks memenuhi hukum asosiatif, tetapi pasangan matriks tertentu tidak dapat dipertukarkan.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian matriks bersifat asosiatif, sehingga kurung dapat dipindahkan tanpa mengubah urutan faktor. Namun, perkalian matriks pada umumnya tidak komutatif, sehingga menukar dua faktor dapat mengubah hasil. Kedua sifat itu merupakan pernyataan berbeda dan perlu diperiksa dengan cara berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks persegi A, B, dan C berukuran sama, berlaku (AB)C = A(BC). Perkalian disebut komutatif jika AB = BA untuk setiap pasangan A dan B dalam domain yang dibahas; satu pasangan dengan AB ≠ BA cukup untuk menyangkal komutativitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum asosiatif perkalian matriks untuk mengubah pengelompokan tanpa mengubah urutan faktor. Untuk menguji komutativitas, hitung AB dan BA, lalu bandingkan entri yang bersesuaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: A = [[1, 1], [0, 1]] dan B = [[1, 0], [1, 1]]. Langkah 1: AB = [[1×1 + 1×1, 1×0 + 1×1], [0×1 + 1×1, 0×0 + 1×1]] = [[2, 1], [1, 1]]. Langkah 2: BA = [[1×1 + 0×0, 1×1 + 0×1], [1×1 + 1×0, 1×1 + 1×1]] = [[1, 1], [1, 2]]. Hasil akhir: AB ≠ BA karena entri kiri atasnya masing-masing 2 dan 1. Verifikasi: mengalikan baris pertama A dengan kolom pertama B memberi 2, sedangkan mengalikan baris pertama B dengan kolom pertama A memberi 1. Latihan: gunakan C = [[1, 2], [0, 1]] dan hitung AC serta CA untuk menentukan apakah A dan C saling komutatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan matriks dua kali dua dengan entri bilangan bulat. Asosiativitas perkalian matriks berlaku bagi matriks berukuran sesuai, sedangkan kegagalan komutativitas ditunjukkan oleh pasangan khusus ini dan tidak berarti setiap pasangan matriks gagal komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan antara asosiativitas dan komutativitas membantu memahami bahwa grup tidak harus abelian. Perkalian matriks menyediakan contoh operasi yang asosiatif, sementara pasangan pada contoh menunjukkan bahwa urutan faktor tetap penting. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §0.3.</p>

  </details>

  <details>
  <summary><h3>C. Komutatif tanpa asosiatif</h3></summary>

  <p><strong>Catatan:</strong> Simetri pada pasangan unsur tidak menjamin kesamaan untuk dua pengelompokan tiga unsur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa operasi rata-rata pada ℚ bersifat komutatif, tetapi tidak asosiatif. Pembaca dapat menguji dua pengelompokan dengan triple yang sama dan menyimpulkan bahwa komutativitas tidak mengakibatkan asosiativitas.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi a * b = (a + b)/2 tidak berubah ketika a dan b dipertukarkan, sehingga operasi itu komutatif. Untuk menguji asosiativitas, yang dibandingkan adalah hasil dua pengelompokan pada triple yang sama. Perbedaan kedua hasil menunjukkan bahwa kedua sifat tersebut tidak saling mengakibatkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℚ, definisikan a * b = (a + b)/2 untuk setiap a, b ∈ ℚ. Karena penjumlahan rasional komutatif, a * b = b * a; asosiativitas tetap harus diuji melalui persamaan (a * b) * c = a * (b * c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan triple yang sama ke dalam kedua ruas, hitung operasi bagian dalam terlebih dahulu, lalu bandingkan nilainya. Untuk membuktikan komutativitas, tukar dua masukan dan gunakan sifat komutatif penjumlahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: operasi a * b = (a + b)/2 pada ℚ dengan triple (0, 0, 4). Langkah 1: (0 * 0) * 4 = 0 * 4 = (0 + 4)/2 = 2. Langkah 2: 0 * (0 * 4) = 0 * 2 = (0 + 2)/2 = 1. Hasil akhir: 2 ≠ 1, sehingga operasi ini tidak asosiatif, meskipun komutatif. Verifikasi: operasi yang sama memenuhi 0 * 4 = 4 * 0 = 2. Latihan: untuk operasi yang sama, uji asosiativitas pada triple (2, 4, 8) dengan menghitung kedua pengelompokan.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain ℚ memastikan bahwa hasil pembagian dengan 2 tetap rasional. Contoh ini hanya memisahkan sifat komutatif dan asosiatif, bukan membuktikan aksioma lain yang diperlukan untuk menjadi grup.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperjelas bahwa komutativitas saja tidak mencukupi untuk memenuhi syarat grup. Perbandingan dua pengelompokan juga menghubungkan pembahasan ini dengan subbab A dan persyaratan asosiativitas dalam definisi grup. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Produk panjang</h3></summary>

  <p><strong>Catatan:</strong> Notasi produk panjang memerlukan alasan bahwa perubahan pengelompokan tidak mengubah hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa semua pengelompokan empat faktor dalam operasi asosiatif menghasilkan nilai yang sama. Pembaca juga mampu mempertahankan urutan faktor dan membedakan perubahan kurung dari pertukaran faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum asosiatif untuk tiga unsur dapat diterapkan berulang kali pada produk dengan lebih banyak faktor. Penerapan tersebut mengubah penempatan kurung, tetapi tidak mengubah urutan unsur. Karena itu, notasi produk tanpa kurung dapat digunakan untuk operasi asosiatif, tetapi tidak memberi izin untuk menukar faktor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika * asosiatif pada G dan a₁, …, aₙ ∈ G dengan n ≥ 1, produk a₁ * … * aₙ mempunyai nilai yang tidak bergantung pada pengelompokannya. Urutan indeks tetap dipertahankan; hasil ini berlaku untuk jumlah faktor berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk empat faktor, gunakan asosiativitas untuk memindahkan kurung tahap demi tahap. Secara umum, pembuktian dilakukan dengan induksi pada banyaknya faktor: gabungkan faktor secara bertahap dan gunakan asosiativitas untuk menunjukkan bahwa pilihan pengelompokan tidak mengubah hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: penjumlahan bilangan bulat dengan empat faktor berurutan 2, 3, 4, dan 5. Langkah 1: ((2 + 3) + 4) + 5 = (5 + 4) + 5 = 14. Langkah 2: 2 + (3 + (4 + 5)) = 2 + (3 + 9) = 14. Hasil akhir: kedua pengelompokan menghasilkan 14 tanpa menukar urutan faktor. Verifikasi: 2 + 3 + 4 + 5 = 14. Latihan: hitung ((7 + 1) + 6) + 2 dan 7 + (1 + (6 + 2)), lalu pastikan urutan faktornya tetap sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini hanya mencakup produk berhingga. Tidak ada klaim mengenai produk dengan faktor tak berhingga, dan asosiativitas tidak membenarkan pertukaran faktor dalam operasi yang tidak komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Produk panjang digunakan ketika unsur-unsur grup digabungkan tanpa harus menuliskan semua kurung. Sifat ini mendukung penggunaan notasi pangkat dan perhitungan unsur grup, tetapi tidak mengubah urutan dalam produk nonabelian. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Asosiativitas pada domain terbatas</h3></summary>

  <p><strong>Catatan:</strong> Bukti berdasarkan pola umum lebih kuat daripada sekadar memeriksa beberapa contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa operasi minimum pada {0, 1, 2} bersifat asosiatif. Pembaca dapat mereduksi kedua pengelompokan ke minimum dari tiga unsur yang sama, bukan hanya mengandalkan pemeriksaan sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi minimum memilih unsur terkecil dari dua masukan dalam himpunan yang terurut. Jika diterapkan dua kali pada tiga unsur, kedua pengelompokan memilih unsur terkecil yang sama dari ketiganya. Pola ini memberikan bukti untuk semua triple dalam domain, bukan hanya untuk satu atau beberapa triple terpilih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada {0, 1, 2} dengan urutan biasa, definisikan a * b = min(a, b). Untuk setiap a, b, c dalam himpunan tersebut, min(min(a, b), c) dan min(a, min(b, c)) sama-sama merupakan unsur terkecil dari {a, b, c}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bahwa min(a, b) adalah unsur terkecil dari a dan b. Maka min(min(a, b), c) memilih unsur terkecil dari a, b, dan c; demikian pula min(a, min(b, c)). Karena kedua ruas memilih unsur terkecil yang sama, operasi minimum bersifat asosiatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: operasi minimum pada {0, 1, 2} dengan triple (2, 1, 0). Langkah 1: min(min(2, 1), 0) = min(1, 0) = 0. Langkah 2: min(2, min(1, 0)) = min(2, 0) = 0. Hasil akhir: kedua pengelompokan menghasilkan 0, unsur terkecil dari {2, 1, 0}. Verifikasi: kedua ruas memang memilih 0, yang memenuhi 0 ≤ 1 dan 0 ≤ 2. Latihan: hitung kedua pengelompokan operasi minimum pada triple (2, 2, 1), lalu jelaskan mengapa hasilnya sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain {0, 1, 2} merupakan contoh berhingga. Operasi minimum pada domain ini tidak selalu memiliki invers, sehingga asosiativitas saja tidak menjadikannya grup.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian ini menunjukkan cara membuktikan hukum universal dengan mengenali struktur yang sama pada kedua ruas. Asosiativitas merupakan salah satu syarat grup, tetapi sifat tambahan seperti keberadaan unsur identitas dan invers tetap harus diperiksa. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §1.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Identitas dan keberadaannya</h2></summary>

<p><strong>Catatan:</strong> Identitas mempunyai dua syarat sisi yang tidak boleh tertukar. Keberadaan identitas harus diperiksa pada domain dan operasi yang sedang dibahas.</p>

  <details>
  <summary><h3>A. Identitas kiri dan kanan</h3></summary>

  <p><strong>Catatan:</strong> Identitas satu sisi belum tentu merupakan identitas dua sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan identitas kiri, identitas kanan, dan identitas dua sisi. Pembaca juga mampu menunjukkan bahwa operasi xy = x pada himpunan dengan dua unsur mempunyai identitas kanan, tetapi tidak mempunyai identitas kiri.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas kiri memenuhi persamaan ea = a, sedangkan identitas kanan memenuhi ae = a untuk setiap unsur a. Identitas dua sisi harus memenuhi kedua persamaan tersebut; karena itu, pengujian satu sisi saja belum cukup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur e ∈ G disebut identitas kiri jika ea = a untuk setiap a ∈ G, dan disebut identitas kanan jika ae = a untuk setiap a ∈ G. Unsur e disebut identitas dua sisi jika memenuhi kedua persamaan itu untuk semua a ∈ G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji identitas, periksa hasil operasi dengan kandidat pada posisi kiri dan posisi kanan terhadap setiap unsur domain. Jika salah satu persamaan gagal untuk satu unsur saja, kandidat tersebut bukan identitas pada sisi yang diuji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada G = {a, b}, tetapkan operasi xy = x. Langkah 1: Untuk x = a dan y = b, diperoleh ab = a; untuk x = b dan y = a, diperoleh ba = b. Langkah 2: Untuk setiap e ∈ G dan a ∈ G, diperoleh ae = a, tetapi ea = e, sehingga ea ≠ a jika e dan a berbeda. Hasil akhir: Setiap unsur G merupakan identitas kanan, tetapi tidak ada identitas kiri maupun identitas dua sisi. Verifikasi: Dengan e = a dan unsur uji b, diperoleh be = ba = b, sedangkan eb = ab = a ≠ b. Latihan: Pada himpunan {0, 1} dengan operasi xy = y, tentukan semua identitas kiri dan kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan memakai himpunan yang memiliki dua unsur agar dapat menunjukkan kegagalan syarat pada satu sisi. Contoh ini tidak membahas struktur semigrup secara lengkap dan tidak menganggap bahwa identitas satu sisi sudah cukup untuk menjadi identitas grup.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pengertian operasi dan hukum operasi dari bab sebelumnya, lalu menyiapkan pembahasan identitas unik pada subbab B serta struktur grup pada Bab 5. Contoh hanya digunakan untuk membedakan syarat identitas kiri dan kanan. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Identitas unik</h3></summary>

  <p><strong>Catatan:</strong> Keunikan identitas merupakan akibat definisi, bukan asumsi tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua identitas dua sisi untuk operasi yang sama harus sama. Pembuktian hanya memerlukan evaluasi satu hasil operasi dengan menggunakan sifat kedua identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Jika e dan f sama-sama identitas dua sisi, hasil ef dapat dievaluasi menggunakan sifat identitas kanan f maupun sifat identitas kiri e. Kedua evaluasi menghasilkan kesamaan e = f tanpa memerlukan invers atau komutativitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk e, f ∈ G yang masing-masing merupakan identitas dua sisi bagi operasi yang sama, berlaku ef = e karena f identitas kanan dan ef = f karena e identitas kiri. Maka e = f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua kandidat identitas e dan f, lalu evaluasi ef dengan menggunakan masing-masing sifat identitas. Samakan kedua hasil tersebut untuk memperoleh e = f.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada bilangan bulat dengan operasi penjumlahan, kandidat identitasnya adalah 0. Langkah 1: Dengan 0 sebagai identitas kanan, diperoleh e + 0 = e. Langkah 2: Dengan 0 sebagai identitas kiri, diperoleh e + 0 = 0, sehingga e = 0. Hasil akhir: Identitas penjumlahan pada bilangan bulat hanya satu, yaitu 0. Verifikasi: 0 + 0 = 0 dan 0 + n = n + 0 = n untuk setiap n ∈ ℤ. Latihan: Buktikan bahwa identitas perkalian pada bilangan rasional hanya satu dengan mengevaluasi hasil kali dua kandidat identitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian mengandaikan bahwa kedua kandidat merupakan identitas dua sisi bagi operasi yang sama. Pembuktian tidak membandingkan identitas untuk dua operasi berbeda dan tidak menggunakan invers atau komutativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan definisi identitas dari subbab A dan menyiapkan penggunaan identitas tunggal dalam pembahasan grup pada Bab 5. Keunikan tidak menyatakan bahwa identitas pasti ada; keberadaannya tetap perlu dibuktikan secara terpisah. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Identitas dalam notasi aditif</h3></summary>

  <p><strong>Catatan:</strong> Simbol identitas mengikuti operasi yang dipilih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kelas 0 sebagai identitas penjumlahan modulo 5. Pembaca juga mampu membedakan identitas penjumlahan dari identitas perkalian pada struktur yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam notasi aditif, identitas biasanya dilambangkan dengan 0 dan harus bersifat netral terhadap penjumlahan dari kedua sisi. Lambang 0 tidak otomatis menjadi identitas bagi operasi lain, sehingga sifatnya harus diuji berdasarkan operasi yang sedang digunakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operasi aditif pada himpunan G, unsur 0 ∈ G disebut identitas penjumlahan jika 0 + a = a + 0 = a untuk setiap a ∈ G. Pada kelas residu modulo 5, operasi penjumlahan dilakukan dengan mengambil sisa pembagian oleh 5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa identitas penjumlahan modulo n, tambahkan kelas kandidat pada kedua sisi suatu kelas residu dan sederhanakan hasilnya modulo n. Bedakan hasil tersebut dari hasil perkalian, yang mempunyai identitas tersendiri jika operasinya memiliki identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada ℤ/5ℤ, uji kelas 0 sebagai identitas penjumlahan bagi kelas 3. Langkah 1: 0 + 3 ≡ 3 (mod 5). Langkah 2: 3 + 0 ≡ 3 (mod 5). Hasil akhir: Kelas 0 bertindak sebagai identitas penjumlahan; identitas perkalian pada ℤ/5ℤ adalah kelas 1, bukan kelas 0. Verifikasi: 0 + 4 ≡ 4 (mod 5), sedangkan 0 × 4 ≡ 0 (mod 5), sehingga kelas 0 bukan identitas perkalian. Latihan: Verifikasi bahwa kelas 0 merupakan identitas penjumlahan pada ℤ/7ℤ dengan mengujinya pada kelas 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi pada penjumlahan dan perkalian kelas residu modulo 5. Lambang 0 menyatakan identitas penjumlahan dalam konteks ini dan tidak berarti bahwa setiap struktur memiliki operasi bilangan biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan notasi operasi dari bab sebelumnya dan memperkuat pembedaan antara identitas suatu operasi dan identitas operasi lain. Pembahasan kelas residu modulo 5 menyiapkan penggunaan notasi aditif pada Bab 9 tanpa mengulang pembuktian sifat kongruensi. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Identitas dalam perkalian matriks</h3></summary>

  <p><strong>Catatan:</strong> Ukuran matriks harus cocok di kedua sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa matriks identitas berukuran 2 × 2 bertindak sebagai identitas kiri dan kanan bagi matriks 2 × 2 tertentu. Pembaca juga mampu menyatakan syarat ukuran yang diperlukan untuk perkalian tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks identitas persegi memiliki entri 1 pada diagonal utama dan 0 di luar diagonal utama. Perkalian matriks dengan matriks identitas mempertahankan matriks semula selama ukuran kedua faktor cocok.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Iₙ berukuran n × n mempunyai entri 1 pada diagonal utama dan 0 pada posisi lainnya. Untuk setiap A ∈ Mₙ(ℚ), berlaku IₙA = AIₙ = A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua matriks dapat dikalikan, lalu hitung hasil kali dari sisi kiri dan sisi kanan. Cocokkan setiap entri hasil dengan entri matriks semula untuk memverifikasi sifat identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A = [[2, 1], [0, 3]] dan I₂ = [[1, 0], [0, 1]]. Langkah 1: I₂A = [[1 × 2 + 0 × 0, 1 × 1 + 0 × 3], [0 × 2 + 1 × 0, 0 × 1 + 1 × 3]] = [[2, 1], [0, 3]]. Langkah 2: AI₂ = [[2 × 1 + 1 × 0, 2 × 0 + 1 × 1], [0 × 1 + 3 × 0, 0 × 0 + 3 × 1]] = [[2, 1], [0, 3]]. Hasil akhir: I₂A = AI₂ = A. Verifikasi: Kedua hasil kali mempunyai entri baris pertama 2 dan 1 serta entri baris kedua 0 dan 3, sama dengan A. Latihan: Hitung I₂B dan BI₂ untuk B = [[1, 4], [2, 0]].</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran n harus positif dan kedua matriks harus berukuran n × n agar hasil perkalian dapat dibandingkan sebagai operasi pada Mₙ(ℚ). Matriks identitas persegi tidak dipakai sebagai satu identitas untuk seluruh domain matriks dengan ukuran campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan definisi identitas pada operasi perkalian matriks dan menggunakan pengetahuan perkalian matriks dari Buku 08. Contoh ini menyiapkan pembahasan matriks pada Bab 11 tanpa memperkenalkan teori representasi. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Domain tanpa identitas</h3></summary>

  <p><strong>Catatan:</strong> Identitas di himpunan yang lebih besar tidak otomatis menjadi anggota domain yang sedang dibahas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa bilangan bulat positif tidak mempunyai identitas penjumlahan. Pembaca juga mampu membandingkan domain tersebut dengan bilangan bulat nonnegatif, yang memuat identitas penjumlahan.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas harus merupakan anggota domain, selain memenuhi persamaan netral terhadap setiap unsur domain. Untuk penjumlahan bilangan bulat, persamaan netral menentukan kandidat 0; jika 0 tidak termasuk domain, identitas tidak tersedia di domain itu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas penjumlahan e pada himpunan S harus memenuhi e ∈ S dan e + a = a + e = a untuk setiap a ∈ S. Untuk bilangan bulat, persamaan tersebut memaksa e = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kandidat identitas dari persamaan e + a = a, lalu periksa apakah kandidat itu anggota domain. Jika kandidat tidak berada di dalam domain, simpulkan bahwa identitas tidak ada pada domain tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan penjumlahan pada bilangan bulat positif ℤ⁺ = {1, 2, 3, ...} dan bilangan bulat nonnegatif ℤ≥0 = {0, 1, 2, ...}. Langkah 1: Jika e identitas penjumlahan pada ℤ⁺, gunakan a = 1 sehingga e + 1 = 1; maka e = 0. Langkah 2: Karena 0 ∉ ℤ⁺, domain ℤ⁺ tidak mempunyai identitas penjumlahan, sedangkan 0 ∈ ℤ≥0 dan 0 + n = n + 0 = n untuk setiap n ∈ ℤ≥0. Hasil akhir: ℤ⁺ tidak mempunyai identitas penjumlahan, tetapi ℤ≥0 mempunyai identitas penjumlahan 0. Verifikasi: Pada domain kedua, 0 + 4 = 4 + 0 = 4, sedangkan 0 bukan anggota domain pertama. Latihan: Tentukan apakah himpunan bilangan bulat negatif mempunyai identitas penjumlahan dengan menggunakan unsur 1 sebagai penguji persamaan e + a = a.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dibatasi pada bilangan bulat positif dan bilangan bulat nonnegatif dengan operasi penjumlahan biasa. Ketiadaan identitas pada bilangan bulat positif ditentukan oleh syarat keanggotaan domain, bukan oleh kegagalan memiliki invers.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan pengertian keanggotaan domain dan identitas dari subbab A untuk membedakan sifat operasi dari pilihan himpunan. Hasilnya menyiapkan pembahasan struktur yang memiliki identitas tetapi belum tentu merupakan grup pada Bab 5, tanpa mengembangkan teori monoid. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Invers dan pembalikan urutan</h2></summary>

<p><strong>Catatan:</strong> Invers dua sisi memungkinkan operasi dibatalkan secara sah.</p>

  <details>
  <summary><h3>A. Invers dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Invers harus menjadi unsur dalam domain yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa dua persamaan invers serta memastikan bahwa kandidat invers tetap berada dalam domain operasi.</p>

  <h4>Poin bahasan</h4>
  <p>Invers dua sisi harus menghasilkan identitas baik ketika dikalikan dari kiri maupun dari kanan. Selain itu, kandidat invers harus menjadi unsur dalam himpunan yang sedang dibahas, bukan sekadar solusi dari persamaan di himpunan yang lebih besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G memiliki identitas e, maka b ∈ G disebut invers dua sisi dari a ∈ G apabila ab = ba = e. Dalam grup, invers setiap unsur tunggal dan ditulis a⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa kandidat b berada di G, kemudian hitung ab dan ba secara terpisah. Kandidat merupakan invers dua sisi tepat ketika kedua hasil itu sama dengan e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: a = 7 dalam (ℤ, +), dengan kandidat −7. Langkah 1: 7 + (−7) = 0. Langkah 2: (−7) + 7 = 0, dan −7 ∈ ℤ. Hasil akhir: −7 adalah invers dua sisi dari 7. Verifikasi: 7 + (−7) = (−7) + 7 = 0. Latihan: Tentukan invers dua sisi dari −12 dalam (ℤ, +) dan verifikasi kedua urutannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengandaikan operasi asosiatif dan identitas dua sisi tersedia. Keberadaan identitas saja tidak menyatakan bahwa setiap unsur mempunyai invers.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini bertumpu pada subbab identitas dan operasi serta menyiapkan pembahasan keunikan invers dan verifikasi aksioma grup pada Bab 5. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Keunikan invers</h3></summary>

  <p><strong>Catatan:</strong> Posisi faktor penting bahkan dalam bukti singkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua invers b dan c dari unsur a harus sama, dengan menggunakan asosiativitas dan identitas tanpa mengandaikan komutativitas.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti dimulai dengan menganggap b dan c sama-sama invers dua sisi dari a. Susunan faktor dipertahankan sepanjang perhitungan; asosiativitas hanya mengubah pengelompokan, bukan urutan faktor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ab = ba = e dan ac = ca = e dalam struktur asosiatif dengan identitas e, maka b dan c adalah invers dua sisi dari a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan b = be, lalu ganti e dengan ac. Kelompokkan ulang menjadi (ba)c dan gunakan ba = e serta ec = c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℤ₇ dengan perkalian modulo 7, unsur 3 mempunyai kandidat invers 5. Langkah 1: 3 × 5 = 15 ≡ 1 (mod 7). Langkah 2: 5 × 3 = 15 ≡ 1 (mod 7). Hasil akhir: 5 adalah invers dua sisi 3; karena invers dua sisi unik, tidak ada kandidat lain. Verifikasi: b = b × 1 = b × (3 × 5) = (b × 3) × 5 = 1 × 5 = 5 untuk setiap invers b dari 3. Latihan: Dalam perkalian modulo 11, buktikan keunikan invers dari 4 setelah menemukan satu inversnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti memerlukan asosiativitas dan identitas dua sisi serta persamaan invers dua sisi. Bukti tidak menukar b dengan a atau c dan tidak memakai komutativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Keunikan ini menggunakan definisi invers dua sisi pada subbab A dan menyiapkan sifat invers pada subbab berikutnya. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Invers dari invers</h3></summary>

  <p><strong>Catatan:</strong> Keunikan invers menghindarkan perhitungan yang tidak perlu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan bahwa (a⁻¹)⁻¹ = a dengan menunjukkan bahwa a memenuhi kedua persamaan invers untuk a⁻¹.</p>

  <h4>Poin bahasan</h4>
  <p>Invers suatu unsur sendiri mempunyai invers, sebab kedua persamaan yang diperlukan mengikuti langsung dari definisi invers semula. Keunikan invers kemudian memastikan bahwa invers dari a⁻¹ memang a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam grup G, setiap a ∈ G mempunyai invers a⁻¹ yang memenuhi aa⁻¹ = a⁻¹a = e. Notasi (a⁻¹)⁻¹ menyatakan invers dari a⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa a⁻¹a = aa⁻¹ = e. Dengan demikian a adalah invers dua sisi dari a⁻¹, sehingga keunikan invers memberikan (a⁻¹)⁻¹ = a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup ℚ×, ambil a = 2. Langkah 1: 2⁻¹ = 1/2. Langkah 2: (1/2)⁻¹ = 2 karena (1/2) × 2 = 2 × (1/2) = 1. Hasil akhir: (2⁻¹)⁻¹ = 2. Verifikasi: 2 × (1/2) = (1/2) × 2 = 1. Latihan: Terapkan sifat ini pada a = −3 dalam grup perkalian ℚ×.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku dalam grup, tempat setiap unsur mempunyai invers dua sisi. Kesimpulan ini tidak otomatis berlaku bagi kandidat yang hanya memenuhi persamaan invers satu sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat ini mengikuti keunikan invers pada subbab B dan mendukung pembahasan pangkat negatif pada Bab 7. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Invers produk dua faktor</h3></summary>

  <p><strong>Catatan:</strong> Urutan faktor pada invers produk dibalik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa (ab)⁻¹ = b⁻¹a⁻¹ dengan memeriksa kedua hasil kali dan menunjukkan bahwa urutan a⁻¹b⁻¹ pada umumnya tidak dapat digunakan.</p>

  <h4>Poin bahasan</h4>
  <p>Kandidat invers produk disusun dengan membalik urutan faktor dan mengganti setiap faktor dengan inversnya. Pemeriksaan dari kedua sisi menggunakan asosiativitas dan pembatalan faktor yang bersebelahan, bukan asumsi bahwa operasi komutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ G, dengan G suatu grup, invers produk ab adalah b⁻¹a⁻¹. Rumus ini tidak mengandaikan bahwa ab = ba.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (ab)(b⁻¹a⁻¹) = a(bb⁻¹)a⁻¹ = e dan (b⁻¹a⁻¹)(ab) = b⁻¹(a⁻¹a)b = e. Karena kedua hasil sama dengan identitas, kandidat tersebut adalah invers dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A = [[1,1],[0,1]] dan B = [[1,0],[1,1]] dalam GL₂(ℚ). Langkah 1: A⁻¹ = [[1,−1],[0,1]] dan B⁻¹ = [[1,0],[−1,1]], sehingga B⁻¹A⁻¹ = [[1,−1],[−1,2]]. Langkah 2: AB = [[2,1],[1,1]] dan (AB)(B⁻¹A⁻¹) = [[1,0],[0,1]]. Hasil akhir: (AB)⁻¹ = B⁻¹A⁻¹ = [[1,−1],[−1,2]]. Verifikasi: (B⁻¹A⁻¹)(AB) = [[1,0],[0,1]]. Latihan: Gunakan matriks A dan B tersebut untuk hitung A⁻¹B⁻¹ dan bandingkan hasilnya dengan (AB)⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian memakai asosiativitas dan invers dua sisi. Urutan a⁻¹b⁻¹ tidak dapat dibenarkan tanpa syarat tambahan, misalnya komutativitas yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini memakai definisi invers dan asosiativitas serta menyiapkan rumus invers produk panjang pada subbab E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Invers produk panjang</h3></summary>

  <p><strong>Catatan:</strong> Dalam struktur yang tidak komutatif, urutan faktor harus dijaga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus invers abc dan memperluasnya ke produk berhingga dengan induksi pada banyaknya faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus untuk dua faktor dapat diterapkan berulang kali untuk membalik seluruh urutan faktor. Pembuktian induksi membuat pola tersebut berlaku untuk setiap panjang produk berhingga tanpa menganggap operasi komutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 1 dan a₁, …, aₙ ∈ G dalam grup G, berlaku (a₁…aₙ)⁻¹ = aₙ⁻¹…a₁⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus dua faktor sebagai kasus awal. Pada langkah induksi, tulis produk sebagai (a₁…aₙ)aₙ₊₁, lalu terapkan rumus dua faktor dan hipotesis induksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℚ×, ambil a = 2, b = 3, dan c = 5. Langkah 1: abc = 2 × 3 × 5 = 30, sehingga (abc)⁻¹ = 1/30. Langkah 2: c⁻¹b⁻¹a⁻¹ = (1/5)(1/3)(1/2) = 1/30. Hasil akhir: (abc)⁻¹ = c⁻¹b⁻¹a⁻¹ = 1/30. Verifikasi: 30 × (1/30) = (1/30) × 30 = 1. Latihan: Tentukan invers produk 4 × 7 × 2 dalam ℚ× dengan membalik urutan faktor inversnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku untuk produk berhingga dalam grup. Pembalikan urutan bukan komutasi, dan tidak ada faktor yang boleh ditukar tanpa alasan tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memperluas rumus dua faktor dari subbab D dan mendukung pembahasan pangkat serta invers permutasi pada bab selanjutnya. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Aksioma grup dan tandingan dekat</h2></summary>

<p><strong>Catatan:</strong> Aksioma grup merupakan satu paket, dan setiap kegagalan memerlukan pemeriksaan tersendiri.</p>

  <details>
  <summary><h3>A. Definisi grup lengkap</h3></summary>

  <p><strong>Catatan:</strong> Contoh lengkap harus memeriksa semua aksioma, bukan hanya sifat yang tampak benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan bukti lengkap bahwa (ℤ, +) adalah grup dengan memeriksa ketertutupan operasi, asosiativitas, identitas, dan invers.</p>

  <h4>Poin bahasan</h4>
  <p>Verifikasi grup dimulai dengan memastikan bahwa operasi menghasilkan unsur dalam himpunan yang sama. Selanjutnya, asosiativitas, identitas dua sisi, dan keberadaan invers dua sisi diperiksa sebagai kewajiban yang berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup adalah himpunan tak kosong G dengan operasi biner asosiatif, identitas e ∈ G yang memenuhi ea = ae = a untuk setiap a ∈ G, dan invers dua sisi bagi setiap unsur G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa operasi tertutup pada G, lalu buktikan asosiativitas, keberadaan identitas dua sisi, dan keberadaan invers dua sisi untuk setiap unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa (ℤ, +) untuk unsur 6. Langkah 1: 6 + (−4) = 2 ∈ ℤ, sehingga penjumlahan tetap berada di ℤ; untuk setiap bilangan bulat, jumlah dua bilangan bulat juga bilangan bulat. Langkah 2: (6 + (−4)) + 3 = 5 = 6 + ((−4) + 3), identitasnya 0, dan invers 6 adalah −6. Hasil akhir: (ℤ, +) memenuhi aksioma grup; secara umum invers aditif a adalah −a. Verifikasi: 6 + (−6) = (−6) + 6 = 0. Latihan: Verifikasi secara lengkap bahwa (ℚ, +) adalah grup dan nyatakan invers aditif dari −5/8.</p>

  <h4>Batas Cakupan</h4>
  <p>Keempat pemeriksaan, termasuk ketertutupan operasi, diperlukan. Komutativitas bukan syarat definisi grup, dan satu contoh numerik tidak menggantikan pembuktian untuk semua unsur.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini merangkum sifat operasi, identitas, dan invers yang dibahas sebelumnya serta menjadi dasar bagi teorema subgrup. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Monoid cancellative tanpa invers</h3></summary>

  <p><strong>Catatan:</strong> Sifat pembatalan tidak menjamin keberadaan invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa pembatalan penjumlahan pada ℕ₀ tidak menjamin adanya solusi 1 + x = 0 dalam domain tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Pembatalan menyatakan bahwa faktor yang sama dapat dihilangkan dari persamaan tertentu. Namun, sifat itu tidak menjamin bahwa setiap unsur mempunyai invers di dalam domain operasi yang sedang dipakai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan ℕ₀ = {0, 1, 2, …}. Penjumlahan pada ℕ₀ bersifat membatalkan: jika a + b = a + c, maka b = c. Invers aditif bagi 1 harus merupakan x ∈ ℕ₀ yang memenuhi 1 + x = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji persamaan yang diperlukan untuk invers bagi suatu unsur, lalu periksa apakah solusinya berada dalam domain. Kegagalan satu unsur memiliki invers sudah cukup untuk menolak status grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil 1 dalam (ℕ₀, +). Langkah 1: 1 + 0 = 1, 1 + 1 = 2, dan secara umum 1 + x ≥ 1 untuk setiap x ∈ ℕ₀. Langkah 2: Karena 1 + x ≥ 1, persamaan 1 + x = 0 tidak mempunyai solusi dalam ℕ₀. Hasil akhir: (ℕ₀, +) bukan grup meskipun penjumlahannya bersifat membatalkan. Verifikasi: Memasukkan x = −1 memang menghasilkan 1 + (−1) = 0, tetapi −1 ∉ ℕ₀. Latihan: Tunjukkan bahwa 2 tidak mempunyai invers aditif dalam ℕ₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini membahas penjumlahan pada ℕ₀ sebagai tandingan terhadap anggapan bahwa pembatalan cukup untuk menjamin grup. Pembahasan ini tidak mengklasifikasikan semua struktur yang memiliki sifat pembatalan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini membedakan sifat pembatalan dari aksioma invers pada subbab A dan menegaskan perlunya memeriksa seluruh aksioma grup. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Unsur nol dalam perkalian</h3></summary>

  <p><strong>Catatan:</strong> Mengeluarkan unsur bermasalah dapat mengubah struktur yang sedang diperiksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa 0 tidak mempunyai invers perkalian di ℝ dan mengapa domain ℝ× dipilih saat membahas grup perkalian real tak nol.</p>

  <h4>Poin bahasan</h4>
  <p>Unsur nol bersifat menyerap terhadap perkalian, sehingga hasil perkaliannya dengan unsur apa pun tetap nol. Karena identitas perkalian adalah 1, sifat ini meniadakan kemungkinan bahwa 0 mempunyai invers perkalian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan notasi ℝ× = ℝ \ {0} untuk himpunan bilangan real tak nol. Bagi setiap x ∈ ℝ berlaku 0 × x = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji invers perkalian 0, anggap ada x ∈ ℝ yang memenuhi 0 × x = 1. Bandingkan persamaan tersebut dengan sifat penyerap nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji kemungkinan bahwa 0 mempunyai invers perkalian x dalam ℝ. Langkah 1: Untuk x = 5, 0 × 5 = 0. Langkah 2: Untuk setiap x ∈ ℝ, 0 × x = 0, sedangkan identitas perkalian adalah 1, dan 0 ≠ 1. Hasil akhir: Tidak ada x ∈ ℝ yang menjadi invers perkalian 0. Verifikasi: Persamaan yang disyaratkan, 0 × x = 1, bertentangan dengan 0 × x = 0. Latihan: Jelaskan mengapa 0 juga tidak mempunyai invers perkalian dalam ℚ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menolak invers perkalian untuk 0. Mengeluarkan 0 dari domain belum dengan sendirinya membuktikan semua aksioma grup tanpa pemeriksaan tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menunjukkan pentingnya pemeriksaan invers pada subbab A dan memperkenalkan domain perkalian bilangan real tak nol. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Grup abelian</h3></summary>

  <p><strong>Catatan:</strong> Sifat abelian bukan bagian dari definisi grup umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan aksioma grup dari syarat tambahan komutatif dengan membandingkan (ℤ, +) dan GL₂(ℚ).</p>

  <h4>Poin bahasan</h4>
  <p>Istilah abelian digunakan setelah suatu struktur terbukti merupakan grup. Untuk membuktikan bahwa grup tidak abelian, cukup menemukan satu pasangan unsur yang hasil operasinya bergantung pada urutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup G disebut abelian jika ab = ba untuk semua a, b ∈ G. Grup disebut tidak abelian jika terdapat a, b ∈ G sehingga ab ≠ ba.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan terlebih dahulu aksioma grup. Setelah itu, uji komutativitas untuk semua pasangan jika ingin membuktikan keabelian, atau temukan satu pasangan saksi jika ingin membuktikan bahwa grup tidak abelian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan penjumlahan pada ℤ dengan matriks A = [[1,1],[0,1]] dan B = [[1,0],[1,1]] dalam GL₂(ℚ). Langkah 1: 4 + 7 = 7 + 4 = 11, sesuai dengan komutativitas penjumlahan pada ℤ. Langkah 2: AB = [[2,1],[1,1]], sedangkan BA = [[1,1],[1,2]], sehingga AB ≠ BA. Hasil akhir: (ℤ, +) abelian, sedangkan GL₂(ℚ) tidak abelian. Verifikasi: Entri kiri atas AB adalah 2, sedangkan entri kiri atas BA adalah 1. Latihan: Tunjukkan bahwa (ℤ₅, +) abelian dengan memeriksa sifat komutatif penjumlahan modulo 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Aksioma grup harus dipenuhi sebelum suatu struktur disebut grup abelian. Satu pasangan yang tidak komutatif cukup untuk membuktikan bahwa grup tidak abelian, tetapi satu pasangan komutatif tidak cukup untuk membuktikan keabelian.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menambahkan syarat komutativitas pada definisi grup dan menunjukkan bahwa aksioma grup sendiri tidak mewajibkannya. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Grup trivial</h3></summary>

  <p><strong>Catatan:</strong> Kasus satu unsur tetap merupakan grup dan tidak boleh diabaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa aksioma grup untuk himpunan satu unsur dan menjelaskan bahwa identitasnya berorde satu.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam himpunan satu unsur, semua hasil operasi ditentukan sepenuhnya oleh unsur tunggal tersebut. Pemeriksaan kasus ini memastikan bahwa definisi grup tidak secara keliru mengecualikan struktur terkecil yang mungkin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup trivial adalah grup G = {e} yang hanya mempunyai satu unsur. Operasinya memenuhi ee = e, sehingga e menjadi identitas sekaligus invers dirinya sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketertutupan, asosiativitas, identitas, dan invers pada satu-satunya unsur. Banyak unsur grup trivial adalah |G| = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil G = {e} dengan operasi ee = e. Langkah 1: Satu-satunya hasil operasi adalah e, sehingga operasi tertutup dan (ee)e = e = e(ee). Langkah 2: ee = e, sehingga e adalah identitas dan invers dirinya sendiri. Hasil akhir: G adalah grup abelian trivial dengan |G| = 1. Verifikasi: ee = ee = e, sehingga operasi komutatif pada satu-satunya pasangan unsur. Latihan: Tuliskan tabel operasi lengkap untuk grup trivial {u} dan tentukan invers u.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup trivial adalah himpunan satu unsur, bukan himpunan kosong. Kasus trivial tetap termasuk dalam definisi grup dan harus ditangani saat menggunakan teorema.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperlihatkan batas ukuran terkecil bagi grup dan menjadi pengingat agar kasus satu unsur tidak terlewat dalam teorema subgrup. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>F. Grup hingga dan tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan dengan mendaftar semua unsur hanya lengkap bila himpunannya berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan verifikasi dengan enumerasi untuk grup berhingga dari pembuktian umum yang diperlukan untuk grup tak berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Pada himpunan berhingga, seluruh unsur dan pasangan unsur dapat didaftar untuk pemeriksaan yang menyeluruh. Pada himpunan tak berhingga, beberapa contoh terpilih tidak menggantikan argumen yang berlaku bagi setiap unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan G berhingga jika memiliki sejumlah unsur n untuk suatu bilangan bulat tak negatif n; jika tidak, G tak berhingga. Untuk grup G, banyak unsurnya ditulis |G|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dahulu apakah seluruh unsur dapat didaftar. Jika berhingga, enumerasi lengkap dapat digunakan; jika tak berhingga, gunakan argumen yang berlaku untuk unsur umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan ℤ₃ = {0, 1, 2} dengan ℤ. Langkah 1: ℤ₃ memiliki tepat tiga unsur, sehingga |ℤ₃| = 3. Langkah 2: ℤ memuat 0, 1, 2, 3, … tanpa batas atas, sehingga tidak dapat didaftar sebagai himpunan berhingga. Hasil akhir: ℤ₃ berhingga, sedangkan ℤ tak berhingga. Verifikasi: Unsur 0, 1, 2 sudah mencakup seluruh ℤ₃, tetapi bagi setiap n ∈ ℤ, n + 1 ∈ ℤ dan n + 1 ≠ n. Latihan: Tentukan apakah ℤ₅ berhingga atau tak berhingga dan nyatakan |ℤ₅|.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membedakan ukuran himpunan dan bentuk verifikasi. Tidak digunakan pembagian kardinalitas tak berhingga atau rumus indeks untuk grup tak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan ini membantu memilih metode pembuktian pada subbab grup dan menyiapkan pembahasan grup berhingga serta teorema Lagrange. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Pembatalan dan persamaan linear grup</h2></summary>

<p><strong>Catatan:</strong> Perkalian pada sisi yang tepat menggantikan aturan pindah ruas.</p>

  <details>
  <summary><h3>A. Pembatalan kiri</h3></summary>

  <p><strong>Catatan:</strong> Pembatalan bukan pembagian skalar tersembunyi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan b = c dari ab = ac dengan mengalikan kedua ruas dari kiri oleh a⁻¹ dan tanpa memindahkan faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Pembatalan kiri berlaku ketika faktor yang sama berada di sebelah kiri kedua hasil kali. Mengalikan kedua ruas dari kiri oleh invers faktor tersebut menghasilkan identitas di sisi kiri, lalu asosiativitas memungkinkan penyederhanaan. Argumen ini tidak memerlukan komutativitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a, b, c ∈ G, jika ab = ac, maka a⁻¹(ab) = a⁻¹(ac), sehingga (a⁻¹a)b = (a⁻¹a)c dan akhirnya b = c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ab = ac, kalikan kedua ruas dari kiri oleh a⁻¹. Gunakan asosiativitas dan a⁻¹a = e untuk memperoleh b = c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup perkalian modulo 7, ambil a = 2, b = 3, dan c = 3. Langkah 1: ab ≡ 2 × 3 ≡ 6 (mod 7) dan ac ≡ 2 × 3 ≡ 6 (mod 7). Langkah 2: Invers 2 modulo 7 adalah 4, sehingga 4 × 6 ≡ 3 (mod 7) pada kedua ruas. Hasil akhir: b ≡ c ≡ 3 (mod 7). Verifikasi: 2 × 3 ≡ 6 (mod 7), dan 4 × 6 ≡ 3 (mod 7). Latihan: Dalam grup perkalian modulo 11, tentukan hasil pembatalan kiri dari 3 × 4 ≡ 3 × 4 (mod 11) dengan mengalikan kedua ruas oleh invers 3.</p>

  <h4>Batas Cakupan</h4>
  <p>G harus merupakan grup dan persamaan awal harus terdefinisi. Pembuktian ini tidak menggunakan pembagian skalar ataupun komutativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: subbab A pada Bab 4 dan subbab A pada Bab 2. Menyiapkan subbab C pada Bab 6 serta pembuktian koset pada Bab 15. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Pembatalan kanan</h3></summary>

  <p><strong>Catatan:</strong> Arah operasi mengikuti posisi faktor yang dibatalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan b = c dari ba = ca dengan mengalikan kedua ruas dari kanan oleh a⁻¹ serta menjelaskan perbedaannya dari pembatalan kiri.</p>

  <h4>Poin bahasan</h4>
  <p>Pembatalan kanan digunakan ketika faktor yang sama berada di sebelah kanan kedua hasil kali. Kedua ruas dikalikan dari kanan oleh invers faktor itu, sehingga faktor tersebut bergabung dengan inversnya dan menjadi identitas. Urutan perkalian harus dipertahankan karena grup belum tentu abelian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a, b, c ∈ G, jika ba = ca, maka (ba)a⁻¹ = (ca)a⁻¹, sehingga b(aa⁻¹) = c(aa⁻¹) dan akhirnya b = c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ba = ca, kalikan kedua ruas dari kanan oleh a⁻¹. Gunakan asosiativitas dan aa⁻¹ = e untuk memperoleh b = c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup perkalian modulo 7, ambil a = 3, b = 2, dan c = 2. Langkah 1: ba ≡ 2 × 3 ≡ 6 (mod 7) dan ca ≡ 2 × 3 ≡ 6 (mod 7). Langkah 2: Invers 3 modulo 7 adalah 5, sehingga 6 × 5 ≡ 2 (mod 7) pada kedua ruas. Hasil akhir: b ≡ c ≡ 2 (mod 7). Verifikasi: 2 × 3 ≡ 6 (mod 7), dan 6 × 5 ≡ 2 (mod 7). Latihan: Dalam grup perkalian modulo 11, tentukan hasil pembatalan kanan dari 4 × 3 ≡ 4 × 3 (mod 11) dengan mengalikan kedua ruas oleh invers 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembatalan kanan tidak membenarkan perkalian a⁻¹ dari sisi sembarang; faktor yang dibatalkan berada di kanan, sehingga inversnya juga harus dikalikan dari kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: subbab A pada Bab 4 dan subbab A pada Bab 6. Menyiapkan subbab D pada Bab 6; penggunaan pada matriks berkaitan dengan Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan ax = b</h3></summary>

  <p><strong>Catatan:</strong> Menulis ba⁻¹ tanpa alasan komutatif mengubah solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh x = a⁻¹b sebagai satu-satunya solusi ax = b dan memverifikasinya melalui substitusi.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk menyelesaikan ax = b, kalikan kedua ruas dari kiri oleh a⁻¹ agar faktor a terhapus. Substitusi memastikan bahwa hasil tersebut memang solusi, sedangkan pembatalan kiri membuktikan bahwa tidak ada solusi lain. Urutan a⁻¹b harus dipertahankan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a, b ∈ G, persamaan ax = b mempunyai tepat satu solusi x ∈ G, yaitu x = a⁻¹b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan ax = b dari kiri oleh a⁻¹ untuk memperoleh x = a⁻¹b. Substitusikan kandidat ke persamaan awal untuk memeriksa keberadaan solusi, lalu gunakan pembatalan kiri untuk membuktikan keunikannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selesaikan 3x = 8 dalam grup perkalian bilangan rasional tak nol, ℚ*. Langkah 1: Kalikan kedua ruas dari kiri oleh 3⁻¹ = 1/3, sehingga x = 8/3. Langkah 2: Substitusikan x = 8/3 ke persamaan, sehingga 3 × (8/3) = 8. Hasil akhir: Solusi tunggalnya adalah x = 8/3. Verifikasi: 3 × (8/3) = 8, dan jika 3x = 8, pembatalan kiri memberi x = 8/3. Latihan: Selesaikan 5x = 7 dalam grup perkalian bilangan rasional tak nol, ℚ*, dan periksa solusi melalui substitusi.</p>

  <h4>Batas Cakupan</h4>
  <p>G tidak harus abelian. Membalik urutan faktor dalam solusi tidak dibenarkan tanpa syarat tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: subbab A pada Bab 6 dan subbab A pada Bab 4. Menyiapkan subbab E pada Bab 6 serta pembahasan serat peta pada Bab 14. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan xa = b</h3></summary>

  <p><strong>Catatan:</strong> Dua bentuk persamaan memerlukan aturan sisi yang sesuai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh x = ba⁻¹ untuk xa = b dan menguji rumus itu pada matriks yang dapat dibalik.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk menyelesaikan xa = b, kalikan kedua ruas dari kanan oleh a⁻¹. Urutan perkalian menghasilkan solusi ba⁻¹, bukan a⁻¹b. Substitusi langsung dan pembatalan kanan masing-masing memastikan keberadaan dan keunikan solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a, b ∈ G, persamaan xa = b mempunyai tepat satu solusi x ∈ G, yaitu x = ba⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan xa = b dari kanan oleh a⁻¹ untuk memperoleh x = ba⁻¹. Substitusikan hasilnya ke persamaan awal, lalu gunakan pembatalan kanan untuk membuktikan keunikannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup matriks 2 × 2 yang dapat dibalik, selesaikan XA = B untuk A = [[1, 1], [0, 1]] dan B = [[1, 0], [1, 1]]. Langkah 1: A⁻¹ = [[1, −1], [0, 1]], sehingga X = BA⁻¹ = [[1, −1], [1, 0]]. Langkah 2: XA = [[1, −1], [1, 0]] × [[1, 1], [0, 1]] = [[1, 0], [1, 1]] = B. Hasil akhir: Solusi tunggalnya adalah X = [[1, −1], [1, 0]]. Verifikasi: Perkalian langsung XA menghasilkan [[1, 0], [1, 1]], tepat sama dengan B. Latihan: Selesaikan XA = B untuk A = [[1, 0], [1, 1]] dan B = [[2, 1], [1, 1]] dalam grup matriks 2 × 2 yang dapat dibalik, lalu verifikasi dengan mengalikan X dan A.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh matriks, A harus dapat dibalik dan semua matriks harus berukuran sama agar perkalian terdefinisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: subbab B pada Bab 6 dan subbab B pada Bab 2. Menyiapkan subbab E pada Bab 6; metode invers matriks lebih lanjut berkaitan dengan Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Persamaan axb = c</h3></summary>

  <p><strong>Catatan:</strong> Faktor tengah tidak boleh melompati tetangganya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memeriksa x = a⁻¹cb⁻¹ sebagai satu-satunya solusi axb = c.</p>

  <h4>Poin bahasan</h4>
  <p>Faktor a dihapus dengan perkalian dari kiri oleh a⁻¹, sedangkan faktor b dihapus dengan perkalian dari kanan oleh b⁻¹. Kedua operasi mempertahankan urutan faktor yang tersisa dan menghasilkan x = a⁻¹cb⁻¹. Substitusi dan pembatalan memastikan bahwa solusi ada dan tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a, b, c ∈ G, persamaan axb = c berlaku jika dan hanya jika x = a⁻¹cb⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan axb = c dari kiri oleh a⁻¹, kemudian kalikan hasilnya dari kanan oleh b⁻¹. Periksa rumus dengan substitusi dan gunakan pembatalan untuk memastikan keunikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup perkalian bilangan rasional tak nol, ℚ*, selesaikan 2x3 = 12. Langkah 1: Kalikan dari kiri oleh 2⁻¹ dan dari kanan oleh 3⁻¹, sehingga x = (1/2) × 12 × (1/3) = 2. Langkah 2: Substitusikan x = 2, sehingga 2 × 2 × 3 = 12. Hasil akhir: Solusi tunggalnya adalah x = 2. Verifikasi: Perhitungan 2 × 2 × 3 = 12 memenuhi persamaan awal. Latihan: Selesaikan 4x2 = 10 dalam grup perkalian bilangan rasional tak nol, ℚ*, lalu verifikasi hasilnya melalui substitusi.</p>

  <h4>Batas Cakupan</h4>
  <p>G adalah grup dan semua faktor berada di G. Tidak diasumsikan bahwa G abelian; urutan faktor dan sisi perkalian harus dipertahankan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: subbab C dan subbab D pada Bab 6 serta subbab D pada Bab 4. Menyiapkan diagnosis kesalahan urutan invers pada Bab 18; pembahasan ini bukan manipulasi persamaan yang mengasumsikan komutativitas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>
<details>
<summary><h2>Bab 7: Pangkat unsur dan hukum yang sah</h2></summary>

<p><strong>Catatan:</strong> Pangkat menyatakan pengulangan satu unsur, bukan izin untuk menukar urutan dua unsur yang berbeda.</p>

  <details>
  <summary><h3>A. Pangkat nonnegatif</h3></summary>

  <p><strong>Catatan:</strong> Kasus pangkat nol membutuhkan unsur identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun pangkat a secara rekursif untuk eksponen nonnegatif dan menjelaskan mengapa identitas diperlukan pada pangkat nol.</p>

  <h4>Poin bahasan</h4>
  <p>Pangkat dimulai dari unsur identitas, lalu dibangun dengan mengalikan hasil sebelumnya dengan unsur yang sama. Dengan asosiativitas, rekursi ini sama dengan perkalian berulang sejumlah eksponen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ G, dengan G suatu grup dan e identitasnya, tetapkan a⁰ = e dan a⁽ⁿ⁺¹⁾ = aⁿa untuk setiap bilangan bulat n ≥ 0. Jadi, aⁿ adalah hasil kali n salinan a jika n positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari a⁰ = e, lalu kalikan setiap pangkat dengan a untuk memperoleh pangkat berikutnya. Asosiativitas memastikan pengelompokan faktor tidak mengubah hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup aditif ℤ, ambil a = 3 dan hitung 3³ + 3² sebagai pengulangan penjumlahan. Langkah 1: 3³ = 3 + 3 + 3 = 9 dan 3² = 3 + 3 = 6. Langkah 2: 9 + 6 = 15, yaitu lima salinan 3. Hasil akhir: 3³ + 3² = 15. Verifikasi: 3 + 3 + 3 + 3 + 3 = 15. Latihan: Dalam ℤ aditif, hitung 4³ + 4¹ sebagai pengulangan penjumlahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksponen yang dibahas di sini nonnegatif dan unsur yang diulang tetap sama. Pangkat ini tidak menyatakan perkalian bergantian dua unsur berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep identitas dan asosiativitas dari Bab 2 dan Bab 3 menjadi dasar definisi ini. Pangkat nonnegatif menyiapkan pembahasan pangkat negatif pada subbab B, hukum penjumlahan eksponen pada subbab C, dan orde unsur pada Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Pangkat negatif</h3></summary>

  <p><strong>Catatan:</strong> Notasi aditif diterjemahkan sesuai operasinya, bukan disalin begitu saja dari notasi multiplikatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pangkat negatif sebagai pangkat dari unsur invers dan menerjemahkan gagasan itu menjadi kelipatan negatif dalam grup aditif.</p>

  <h4>Poin bahasan</h4>
  <p>Pangkat negatif menggunakan invers unsur, sedangkan tanda negatif pada eksponen bukan tanda pengurangan terhadap unsur. Dalam notasi aditif, pengulangan unsur dinyatakan sebagai kelipatan, dan kelipatan negatif menggunakan invers aditif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ G dan bilangan bulat n positif, definisikan a⁻ⁿ = (a⁻¹)ⁿ. Dalam grup aditif, n·a berarti penjumlahan a sebanyak n kali, sedangkan (−n)·a adalah invers aditif dari n·a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti eksponen negatif dengan pangkat positif dari unsur invers. Dalam notasi aditif, tentukan kelipatan positif terlebih dahulu, lalu ambil invers aditifnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℤ aditif, hitung (−3)·4. Langkah 1: 3·4 = 4 + 4 + 4 = 12. Langkah 2: Invers aditif dari 12 adalah −12. Hasil akhir: (−3)·4 = −12. Verifikasi: 12 + (−12) = 0, identitas ℤ aditif. Latihan: Dalam ℤ aditif, hitung (−2)·7 dan verifikasi dengan menjumlahkan hasilnya dengan 2·7.</p>

  <h4>Batas Cakupan</h4>
  <p>Unsur invers harus tersedia, sebagaimana dijamin oleh aksioma grup. Notasi aditif dan multiplikatif tidak dicampur dalam satu persamaan tanpa penjelasan tentang operasi yang digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai keberadaan dan keunikan invers dari Bab 4 serta definisi pangkat nonnegatif pada subbab A. Konsepnya menyiapkan hukum pangkat integer pada subbab C dan D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Penjumlahan eksponen</h3></summary>

  <p><strong>Catatan:</strong> Semua faktor dalam hukum ini berasal dari unsur yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan aʳaˢ = a⁽ʳ⁺ˢ⁾ untuk eksponen integer dengan memperhatikan tanda eksponen dan pembatalan faktor invers.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk eksponen nonnegatif, hasil kali dua pangkat dari basis yang sama menggabungkan jumlah seluruh faktor. Untuk eksponen negatif, definisi pangkat melalui invers dan hukum pembatalan memberikan hasil yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ G dan r, s ∈ ℤ, berlaku aʳaˢ = a⁽ʳ⁺ˢ⁾. Pernyataan ini berlaku karena pangkat-pangkat tersebut melibatkan unsur a dan inversnya saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kedua eksponen nonnegatif, gabungkan faktor-faktor a. Jika tanda eksponen berbeda, pasangkan faktor a dengan a⁻¹ dan gunakan aa⁻¹ = e atau a⁻¹a = e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung a⁻³a⁵ untuk suatu unsur a dalam grup. Langkah 1: Tulis a⁻³ = (a⁻¹)³, sehingga a⁻³a⁵ = a⁻¹a⁻¹a⁻¹aaaaa. Langkah 2: Batalkan tiga pasangan a⁻¹a, sehingga tersisa a². Hasil akhir: a⁻³a⁵ = a². Verifikasi: Menurut hukum penjumlahan eksponen, eksponennya −3 + 5 = 2. Latihan: Sederhanakan b⁴b⁻⁶ untuk b ∈ G dengan menggunakan definisi pangkat negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis harus sama. Hukum ini tidak membenarkan penggabungan pangkat dengan basis berbeda atau pertukaran urutan faktor sembarang dalam grup yang tidak komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan definisi pada subbab A dan B dengan hukum pembatalan dari Bab 6. Hasilnya digunakan untuk memahami periode dan orde unsur pada Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat dari pangkat</h3></summary>

  <p><strong>Catatan:</strong> Bukti dengan induksi untuk eksponen negatif perlu menggunakan sifat invers secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (aʳ)ˢ = a⁽ʳˢ⁾ untuk r, s ∈ ℤ dengan induksi pada eksponen positif dan penanganan terpisah untuk eksponen negatif.</p>

  <h4>Poin bahasan</h4>
  <p>Pangkat luar berarti mengulang unsur aʳ, bukan mengubah basis yang mendasarinya. Untuk eksponen luar positif, pengulangan menggabungkan pangkat; untuk eksponen luar negatif, definisi invers memberikan hasil yang sepadan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ G dan r, s ∈ ℤ, berlaku (aʳ)ˢ = a⁽ʳˢ⁾. Pangkat luar s diterapkan pada unsur aʳ, sementara hasilnya dapat dinyatakan sebagai satu pangkat dari a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan lebih dahulu untuk s positif dengan mengulang aʳ dan memakai hukum penjumlahan eksponen. Untuk s negatif, gunakan (aʳ)⁻¹ = a⁻ʳ, lalu terapkan kasus positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hitung (a²)³ dan (a³)⁻². Langkah 1: (a²)³ = a²a²a² = a⁶. Langkah 2: (a³)⁻² = ((a³)⁻¹)² = (a⁻³)² = a⁻⁶. Hasil akhir: (a²)³ = a⁶ dan (a³)⁻² = a⁻⁶. Verifikasi: Rumus r·s memberi 2·3 = 6 dan 3·(−2) = −6. Latihan: Sederhanakan (c⁻²)³ untuk c ∈ G.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis tunggal tetap digunakan. Hasil ini tidak dengan sendirinya memberikan rumus untuk pangkat suatu hasil kali ab.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini bergantung pada pangkat negatif di subbab B dan hukum penjumlahan eksponen di subbab C. Hukum pangkat dari pangkat berguna dalam pembahasan periode unsur pada Bab 8. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Pangkat produk dua unsur</h3></summary>

  <p><strong>Catatan:</strong> Hukum pangkat skalar tidak berlaku otomatis pada grup umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi pertukaran unsur yang diperlukan untuk mengubah (ab)² menjadi a²b² dan menunjukkan kegagalan hukum itu dengan contoh matriks konkret.</p>

  <h4>Poin bahasan</h4>
  <p>Pengembangan (ab)² menghasilkan urutan faktor abab, sedangkan a²b² menghasilkan aabb. Agar kedua bentuk itu sama, umumnya diperlukan komutativitas a dan b. Matriks yang tidak komutatif memberikan tandingan nyata terhadap hukum pangkat produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ G, berlaku (ab)² = abab. Jika ab = ba, maka abab = aabb = a²b²; tanpa syarat tersebut, kesamaan tidak dijamin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kembangkan pangkat produk menurut definisi, lalu bandingkan urutan faktornya dengan bentuk yang diusulkan. Jika urutan berbeda, tentukan apakah pertukaran yang diperlukan memang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A = [[1,1],[0,1]] dan B = [[1,0],[1,1]] dalam grup matriks invertibel 2 × 2 atas ℤ. Langkah 1: AB = [[2,1],[1,1]], sehingga (AB)² = [[5,3],[3,2]]. Langkah 2: A² = [[1,2],[0,1]] dan B² = [[1,0],[2,1]], sehingga A²B² = [[5,2],[2,1]]. Hasil akhir: (AB)² ≠ A²B². Verifikasi: Entri kiri atas sama-sama 5, tetapi entri kanan atas masing-masing 3 dan 2. Latihan: Gunakan matriks C = [[1,2],[0,1]] dan D = [[1,0],[1,1]] untuk membandingkan (CD)² dengan C²D².</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa komutativitas, tidak ada hukum umum (ab)ⁿ = aⁿbⁿ. Contoh matriks ini menunjukkan kegagalan untuk kuadrat, bukan pernyataan bahwa kesamaan mustahil terjadi pada setiap pasangan unsur.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan perkalian dan asosiativitas dari Bab 2 serta membedakan grup komutatif dari grup umum. Pembedaan tersebut menjadi penting dalam pembahasan grup abelian pada Bab 18. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>



<details>
<summary><h2>Bab 8: Orde unsur sebagai waktu kembali ke identitas</h2></summary>

<p><strong>Catatan:</strong> Orde unsur berbeda dari kardinalitas grup yang memuatnya.</p>

  <details>
  <summary><h3>A. Orde hingga</h3></summary>

  <p><strong>Catatan:</strong> Menemukan suatu pangkat yang sama dengan identitas belum menentukan pangkat positif terkecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde unsur 2 dalam ℤ₆ aditif dengan menemukan periode positif terkecil, bukan sekadar satu periode.</p>

  <h4>Poin bahasan</h4>
  <p>Orde unsur mengukur banyaknya langkah positif terkecil yang diperlukan agar pengulangan unsur kembali ke identitas. Penentuan orde memerlukan pemeriksaan minimalitas dan tidak sama dengan menghitung banyaknya unsur dalam grup induk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ G, orde a adalah bilangan bulat positif terkecil n yang memenuhi aⁿ = e, jika bilangan tersebut ada. Notasinya ord(a); jika tidak ada, a berorde tak hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pangkat berturut-turut mulai dari a, lalu cari pangkat pertama yang sama dengan identitas. Pastikan tidak ada pangkat positif yang lebih kecil yang sudah menghasilkan identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan orde 2 dalam ℤ₆ aditif. Langkah 1: Kelipatan berturut-turutnya ialah 2, 4, 0 modulo 6. Langkah 2: Dua kelipatan pertama bukan 0 modulo 6, sedangkan kelipatan ketiga adalah 0. Hasil akhir: ord(2) = 3. Verifikasi: 3·2 = 6 ≡ 0 modulo 6, sementara 1·2 = 2 dan 2·2 = 4 bukan 0 modulo 6. Latihan: Tentukan orde 3 dalam ℤ₈ aditif dengan memeriksa kelipatan positif terkecil yang menghasilkan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi orde hingga berlaku ketika terdapat periode positif. Orde tak hingga dibahas terpisah dan tidak diperlakukan sebagai bilangan bulat biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Orde unsur menggunakan pangkat dari Bab 7 dan menjadi dasar untuk mempelajari siklik serta subgrup yang dibangkitkan oleh unsur. Orde juga berhubungan dengan teorema Lagrange pada Bab 17. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>B. Orde tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Tidak semua grup memiliki daftar pangkat yang berulang secara periodik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa unsur 1 dalam ℤ aditif berorde tak hingga dengan menunjukkan tidak ada kelipatan positifnya yang sama dengan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk membuktikan orde tak hingga, periksa setiap eksponen positif melalui argumen umum, bukan hanya beberapa contoh awal. Dalam grup aditif ℤ, kelipatan positif unsur 1 selalu positif sehingga tidak pernah sama dengan identitas 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur a ∈ G berorde tak hingga jika aⁿ ≠ e untuk setiap bilangan bulat n positif. Simbol tak hingga menyatakan tidak adanya periode positif, bukan sebuah eksponen yang merupakan bilangan bulat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sembarang n positif dan tunjukkan bahwa pangkat atau kelipatan n dari unsur tersebut tidak sama dengan identitas. Karena n dipilih sembarang, tidak ada periode positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan orde 1 dalam ℤ aditif. Langkah 1: Ambil sembarang bilangan bulat n positif; kelipatan n·1 = n. Langkah 2: Karena n positif, n ≠ 0, sedangkan identitas ℤ aditif adalah 0. Hasil akhir: Unsur 1 berorde tak hingga. Verifikasi: Untuk n = 1, 2, dan 3, diperoleh 1, 2, dan 3, yang semuanya bukan 0. Latihan: Buktikan bahwa unsur −2 dalam ℤ aditif berorde tak hingga dengan mempertimbangkan n·(−2) untuk setiap n positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup induk dapat memiliki orde tak hingga sekaligus memuat unsur berorde hingga. Sifat grup induk dan orde unsur harus dibedakan.</p>

  <h4>Keterkaitan</h4>
  <p>Pangkat negatif dari Bab 7 membantu menjelaskan pangkat unsur berorde tak hingga, sementara perbandingan dengan orde hingga melengkapi definisi pada subbab A. Konsep ini juga berguna ketika membahas subgrup siklik. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>C. Pembagian eksponen</h3></summary>

  <p><strong>Catatan:</strong> Minimalitas orde menghubungkan pangkat yang kembali ke identitas dengan keterbagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa aᵐ = e jika dan hanya jika n membagi m, ketika ord(a) = n berhingga, dengan menggunakan pembagian bersisa dan minimalitas orde.</p>

  <h4>Poin bahasan</h4>
  <p>Jika a berpangkat n sama dengan identitas, kelipatan n pada eksponen juga menghasilkan identitas. Sebaliknya, pembagian bersisa menuliskan eksponen sebagai kelipatan n ditambah sisa, dan minimalitas orde memaksa sisa itu nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ord(a) = n dengan n bilangan bulat positif, maka untuk setiap m ∈ ℤ berlaku aᵐ = e jika dan hanya jika n membagi m. Pernyataan ini mencakup eksponen positif, nol, dan negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah sebaliknya, tulis m = qn + r dengan 0 ≤ r &lt; n, lalu gunakan aᵐ = (aⁿ)ᑫaʳ. Jika aᵐ = e, diperoleh aʳ = e; minimalitas n mengharuskan r = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan ord(a) = 6 dan uji m = 18 serta m = 20. Langkah 1: 18 = 3·6, sehingga a¹⁸ = (a⁶)³ = e. Langkah 2: 20 = 3·6 + 2, sehingga a²⁰ = (a⁶)³a² = a², dan a² ≠ e karena 2 &lt; 6. Hasil akhir: a¹⁸ = e, sedangkan a²⁰ ≠ e. Verifikasi: 6 membagi 18, tetapi 6 tidak membagi 20. Latihan: Jika ord(b) = 7, tentukan apakah b²¹ dan b²³ sama dengan e.</p>

  <h4>Batas Cakupan</h4>
  <p>Orde n harus berhingga dan positif. Pembagian ini tidak diterapkan dengan membagi oleh orde tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini mengikuti definisi orde pada subbab A dan hukum pangkat Bab 7. Keterbagian eksponen menjadi alat untuk membuktikan bahwa pangkat-pangkat sebelum periode pertama berbeda. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>D. Pangkat berbeda sebelum periode</h3></summary>

  <p><strong>Catatan:</strong> Menentukan banyaknya pangkat berbeda membutuhkan bukti bahwa tidak ada pengulangan sebelum periode.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa e, a, …, aⁿ⁻¹ berbeda jika ord(a) = n dengan mengubah kesamaan dua pangkat menjadi periode yang lebih kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Andaikan dua pangkat dengan indeks berbeda sama, lalu batalkan pangkat yang indeksnya lebih kecil. Hasilnya adalah pangkat positif yang lebih kecil dari n tetapi sama dengan identitas, bertentangan dengan minimalitas orde.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ord(a) = n berhingga, maka aʳ ≠ aˢ untuk setiap bilangan bulat r dan s yang memenuhi 0 ≤ r &lt; s &lt; n. Akibatnya, daftar e, a, …, aⁿ⁻¹ memuat tepat n unsur berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan aʳ = aˢ dengan r &lt; s. Kalikan kedua sisi dengan a⁻ʳ untuk memperoleh e = a⁽ˢ⁻ʳ⁾; karena 0 &lt; s − r &lt; n, hasil ini bertentangan dengan definisi orde n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan ord(a) = 5. Langkah 1: Daftarkan pangkat berindeks 0 sampai 4, yaitu e, a, a², a³, a⁴. Langkah 2: Jika dua pangkat itu sama, pembatalan menghasilkan aᵏ = e untuk suatu k dengan 1 ≤ k ≤ 4, bertentangan dengan ord(a) = 5. Hasil akhir: Kelima pangkat tersebut berbeda. Verifikasi: a⁵ = e, sedangkan tidak ada eksponen positif 1, 2, 3, atau 4 yang menghasilkan e. Latihan: Jika ord(b) = 4, jelaskan mengapa e, b, b², dan b³ berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan memerlukan orde n yang telah diketahui sebagai orde terkecil. Mengetahui hanya bahwa aⁿ = e tidak cukup untuk menyimpulkan bahwa n pangkat pertama berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian ini memakai hukum pembatalan dari Bab 6 dan keterbagian eksponen pada subbab C. Banyaknya pangkat berbeda tersebut menjadi dasar untuk memahami subgrup yang dibangkitkan oleh a. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>E. Unsur berorde dua</h3></summary>

  <p><strong>Catatan:</strong> Persamaan a² = e saja tidak membuktikan bahwa orde a adalah dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan identitas dari unsur berorde dua dengan mensyaratkan bahwa unsur tersebut bukan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Unsur berorde dua kembali ke identitas setelah dua kali diterapkan, tetapi tidak setelah satu kali. Karena identitas sendiri memenuhi e² = e, syarat bukan identitas diperlukan untuk memastikan orde tepat dua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur a disebut involusi jika ord(a) = 2. Secara ekuivalen, a² = e dan a ≠ e; identitas memiliki orde 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa kuadrat unsur sama dengan identitas, lalu pastikan unsur itu sendiri bukan identitas. Kedua syarat tersebut bersama-sama menjamin orde tepat dua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup perkalian ℚ tanpa nol, bandingkan −1 dan 1. Langkah 1: (−1)² = 1 dan −1 ≠ 1, sehingga ord(−1) = 2. Langkah 2: 1¹ = 1, sehingga ord(1) = 1. Hasil akhir: −1 berorde dua, sedangkan 1 berorde satu. Verifikasi: Pangkat positif pertama −1 yang menghasilkan 1 adalah pangkat 2, sementara pangkat pertama 1 sudah menghasilkan 1. Latihan: Dalam grup ℚ tanpa nol, tentukan orde unsur 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi berlaku dalam grup umum. Contoh menggunakan grup perkalian bilangan rasional tak nol, dengan identitas perkalian 1.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi orde dari subbab A dan membedakan unsur identitas dari unsur lain berdasarkan orde. Unsur berorde dua juga dapat muncul ketika menelaah struktur grup berhingga melalui teorema Lagrange. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

</details>



<details>
<summary><h2>Bab 9: Grup residu aditif</h2></summary>

<p><strong>Catatan:</strong> Grup residu aditif menyediakan model berhingga yang mudah diperiksa untuk mempelajari operasi grup, subgrup, dan ukuran himpunan tanpa mengulang teori bilangan secara mendalam.</p>

  <details>
  <summary><h3>A. Kelas residu</h3></summary>

  <p><strong>Catatan:</strong> Wakil yang berbeda dapat menyatakan unsur yang sama dalam suatu kelas residu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa −1 dan 4 menyatakan kelas yang sama modulo 5 dengan memeriksa apakah selisihnya merupakan kelipatan modulus. Pembaca juga mampu membedakan sebuah wakil dari kelas residu yang diwakilinya.</p>

  <h4>Poin bahasan</h4>
  <p>Modulus menentukan hubungan kesetaraan yang mengelompokkan bilangan bulat ke dalam kelas-kelas residu. Setiap bilangan bulat merupakan wakil salah satu kelas, tetapi beberapa bilangan bulat dapat mewakili kelas yang sama. Kesamaan kelas diperiksa dengan melihat apakah selisih dua wakil habis dibagi modulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat n lebih besar dari 0 dan a,b ∈ ℤ, kelas [a]ₙ sama dengan [b]ₙ jika dan hanya jika n membagi a − b. Himpunan semua kelas residu modulo n dinotasikan dengan ℤₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji kesamaan [a]ₙ dan [b]ₙ, hitung a − b, lalu periksa apakah hasilnya merupakan kelipatan n. Jika a − b = kn untuk suatu k ∈ ℤ, kedua bilangan tersebut mewakili kelas yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: kelas [−1]₅ dan [4]₅. Langkah 1: hitung 4 − (−1) = 5. Langkah 2: karena 5 = 1 × 5, selisih tersebut merupakan kelipatan modulus 5. Hasil akhir: [−1]₅ = [4]₅. Verifikasi: 4 ≡ −1 modulo 5 karena 4 − (−1) = 5 habis dibagi 5. Latihan: Tentukan apakah [2]₇ = [16]₇ dan jelaskan dengan menghitung selisih wakilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kongruensi digunakan sebagai prasyarat, dan modulus harus bilangan bulat positif yang tetap selama perbandingan. Bagian ini membahas kelas residu, bukan seluruh teori bilangan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep kelas residu berkaitan dengan pembahasan objek dan representasi pada Bab 1 serta menjadi dasar operasi pada subbab B. Pemahaman tentang wakil juga membantu membedakan unsur abstrak dari cara menuliskannya. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Tambah bebas wakil</h3></summary>

  <p><strong>Catatan:</strong> Operasi pada kelas harus memberikan hasil yang sama meskipun wakil yang digunakan diganti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa penjumlahan kelas tidak bergantung pada pilihan wakil dengan menunjukkan bahwa selisih dua hasil penjumlahan merupakan kelipatan modulus. Pembaca mampu menggunakan bukti tersebut untuk memastikan bahwa operasi pada kelas terdefinisi dengan baik.</p>

  <h4>Poin bahasan</h4>
  <p>Jika wakil suatu kelas diganti dengan wakil lain yang kongruen, hasil operasi seharusnya tetap berada dalam kelas yang sama. Untuk penjumlahan, hal ini dibuktikan dengan menguraikan selisih dua jumlah menjadi penjumlahan selisih wakil-wakilnya. Karena setiap selisih itu habis dibagi modulus, selisih jumlahnya juga habis dibagi modulus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a,a′,b,b′ ∈ ℤ, n membagi a − a′, dan n membagi b − b′, maka n membagi (a + b) − (a′ + b′). Oleh karena itu, operasi [a]ₙ + [b]ₙ = [a + b]ₙ terdefinisi dengan baik dan tidak bergantung pada pilihan wakil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil wakil pengganti a′ dan b′ yang masing-masing kongruen dengan a dan b modulo n. Uraikan selisih hasil sebagai (a + b) − (a′ + b′) = (a − a′) + (b − b′), lalu gunakan keterbagian kedua selisih tersebut oleh n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: penjumlahan kelas [2]₅ + [7]₅ dengan wakil pengganti 12 dan −3. Langkah 1: hitung 2 + 7 = 9 dan 12 + (−3) = 9. Langkah 2: selisih hasilnya adalah 9 − 9 = 0, yang habis dibagi 5. Hasil akhir: [2]₅ + [7]₅ = [9]₅ = [4]₅, dan penggunaan wakil pengganti memberikan kelas yang sama. Verifikasi: 2 − 12 = −10 dan 7 − (−3) = 10, keduanya habis dibagi 5. Latihan: Buktikan bahwa [4]₆ + [5]₆ tidak berubah jika wakilnya masing-masing diganti dengan 10 dan −1.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus n harus tetap dan positif. Kebebasan memilih wakil dibuktikan sebelum sifat-sifat grup dari operasi pada ℤₙ digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan kesamaan kelas yang dibahas pada subbab A dan menyiapkan pemeriksaan aksioma operasi pada subbab C. Pembuktian operasi terdefinisi dengan baik merupakan langkah penting sebelum struktur grup dapat dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Identitas dan invers modular</h3></summary>

  <p><strong>Catatan:</strong> Operasi yang dibahas adalah penjumlahan kelas, bukan perkalian modulo n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan identitas dan invers aditif setiap kelas di ℤₙ. Pembaca juga mampu menjelaskan mengapa sifat asosiatif penjumlahan kelas mengikuti sifat asosiatif pada bilangan bulat.</p>

  <h4>Poin bahasan</h4>
  <p>Kelas [0]ₙ bertindak sebagai identitas karena penjumlahannya dengan kelas mana pun tidak mengubah kelas tersebut. Setiap kelas [a]ₙ memiliki invers aditif [−a]ₙ, sebab jumlah kedua kelas itu adalah [0]ₙ. Sifat asosiatif diwarisi dari penjumlahan bilangan bulat melalui operasi kelas yang telah dibuktikan terdefinisi dengan baik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n bilangan bulat positif, identitas grup aditif ℤₙ adalah [0]ₙ. Invers aditif dari [a]ₙ adalah [−a]ₙ, ditulis juga sebagai −[a]ₙ, karena [a]ₙ + [−a]ₙ = [0]ₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menentukan invers [a]ₙ, ambil kelas [−a]ₙ dan periksa bahwa a + (−a) = 0. Untuk memeriksa asosiativitas, gunakan (a + b) + c = a + (b + c) pada bilangan bulat, kemudian nyatakan kesetaraan itu dalam kelas residu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: invers aditif kelas [3]₄. Langkah 1: ambil lawan bilangan 3, yaitu −3, sehingga calon inversnya [−3]₄ = [1]₄. Langkah 2: hitung [3]₄ + [1]₄ = [4]₄ = [0]₄. Hasil akhir: invers aditif [3]₄ adalah [1]₄. Verifikasi: 3 + 1 = 4, dan 4 habis dibagi 4 sehingga jumlahnya merupakan kelas identitas. Latihan: Tentukan identitas dan invers aditif setiap kelas di ℤ₅.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi yang digunakan adalah penjumlahan, bukan perkalian. ℤ₁ juga termasuk grup aditif, yaitu grup trivial yang hanya memiliki satu kelas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan gagasan identitas dan invers dalam aksioma grup serta menggunakan operasi bebas wakil dari subbab B. Hasilnya menyiapkan pemeriksaan subgrup dan pembahasan koset pada bab-bab berikutnya. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Subhimpunan residu</h3></summary>

  <p><strong>Catatan:</strong> Satu saksi kegagalan dapat menunjukkan bahwa suatu himpunan bukan subgrup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa penutupan terhadap penjumlahan dan invers untuk subhimpunan residu modulo 12. Pembaca juga mampu menunjukkan bahwa suatu kandidat gagal menjadi subgrup dengan memberikan saksi yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk menguji subhimpunan pada grup aditif, periksa apakah identitas berada di dalamnya serta apakah hasil penjumlahan dan invers unsur-unsurnya tetap berada di dalamnya. Himpunan yang dinyatakan melalui kelipatan tertentu memudahkan pemeriksaan penutupan. Sebaliknya, satu penjumlahan yang keluar dari kandidat sudah cukup untuk membuktikan kegagalannya sebagai subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ℤ₁₂ dengan operasi penjumlahan, H = {[4k]₁₂ : k ∈ ℤ} = {[0]₁₂, [4]₁₂, [8]₁₂}. Subhimpunan K = {[0]₁₂, [1]₁₂, [2]₁₂} juga dipertimbangkan sebagai kandidat subgrup dengan operasi yang diwarisi dari ℤ₁₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk H, jumlah dua unsur berbentuk [4k]₁₂ dan [4m]₁₂ adalah [4(k + m)]₁₂, sehingga tetap berada di H; invers [4k]₁₂ adalah [−4k]₁₂, yang juga berada di H. Untuk menolak K, cukup temukan dua unsurnya yang jumlahnya tidak termasuk K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: H = {[0]₁₂, [4]₁₂, [8]₁₂} dan K = {[0]₁₂, [1]₁₂, [2]₁₂}. Langkah 1: untuk unsur H, jumlah [4]₁₂ + [8]₁₂ = [12]₁₂ = [0]₁₂, dan invers [4]₁₂ adalah [8]₁₂; keduanya tetap di H. Langkah 2: di K, [1]₁₂ + [2]₁₂ = [3]₁₂, sedangkan [3]₁₂ ∉ K. Hasil akhir: H tertutup terhadap penjumlahan dan invers, sedangkan K gagal tertutup terhadap penjumlahan. Verifikasi: [0]₁₂, [4]₁₂, dan [8]₁₂ memang merupakan kelas yang diperoleh dari kelipatan 4 modulo 12; [3]₁₂ berbeda dari ketiga kelas dalam K. Latihan: Dalam ℤ₁₀, tentukan apakah {[0]₁₀, [5]₁₀} merupakan subgrup aditif dengan memeriksa identitas, penjumlahan, dan invers.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus 12 tetap digunakan, dan subhimpunan yang diuji harus tidak kosong. Kriteria umum subgrup dapat digunakan sebagai teorema tersendiri setelah aksioma grup dipahami.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan subhimpunan ini menggunakan identitas dan invers dari subbab C serta menjadi pengantar bagi koset dan Teorema Lagrange. Contoh tersebut juga menunjukkan bahwa penutupan merupakan syarat penting dalam pengujian subgrup. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>E. Wakil dan reduksi</h3></summary>

  <p><strong>Catatan:</strong> Wakil baku memudahkan perhitungan, tetapi bukan definisi unsur abstrak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi hasil penjumlahan modulo suatu bilangan positif menjadi wakil baku. Pembaca juga mampu membedakan prosedur memilih wakil dari definisi kelas residu.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap kelas residu modulo n memiliki tepat satu wakil dalam rentang dari 0 sampai n − 1. Wakil tersebut dapat dipilih setelah operasi kelas dilakukan agar hasil lebih mudah dibaca. Kesamaan kelas tetap ditentukan oleh selisih yang merupakan kelipatan modulus, bukan oleh pilihan wakil baku.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n bilangan bulat positif dan setiap a ∈ ℤ, terdapat tepat satu pasangan q,r ∈ ℤ sehingga a = qn + r dan 0 ≤ r &lt; n. Bilangan r disebut wakil baku kelas [a]ₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan wakil untuk memperoleh kelas hasil, kemudian tuliskan hasilnya sebagai qn + r dengan 0 ≤ r &lt; n. Wakil baku hasilnya adalah r, sedangkan kelas tetap ditentukan oleh kesetaraan modulo n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: jumlah [9]₁₂ + [8]₁₂. Langkah 1: jumlahkan wakilnya, yaitu 9 + 8 = 17. Langkah 2: tulis 17 = 1 × 12 + 5, dengan 0 ≤ 5 &lt; 12. Hasil akhir: [9]₁₂ + [8]₁₂ = [5]₁₂. Verifikasi: 17 − 5 = 12, yang habis dibagi 12. Latihan: Hitung [17]₉ + [14]₉ dan nyatakan hasilnya menggunakan wakil baku.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi wakil dilakukan dengan modulus positif yang tetap. Wakil baku merupakan cara praktis menuliskan kelas dan tidak menggantikan definisi kesamaan kelas residu.</p>

  <h4>Keterkaitan</h4>
  <p>Reduksi wakil menggunakan definisi kelas pada subbab A dan operasi yang dibuktikan bebas wakil pada subbab B. Cara memilih wakil baku juga membantu menghitung unsur serta koset dalam grup berhingga. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §0.3.</p>

  </details>

</details>
<details>
<summary><h2>Bab 10: Grup unit dan operasi perkalian</h2></summary>

<p><strong>Catatan:</strong> Tidak semua residu bukan nol dapat dibalik jika modulusnya komposit.</p>

  <details>
  <summary><h3>A. Unit modulo n</h3></summary>

  <p><strong>Catatan:</strong> Bukan nol dan memiliki invers adalah dua sifat berbeda pada modulus komposit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan unit modulo 8 sebagai {1, 3, 5, 7} dan menjelaskan mengapa syarat bukan nol saja tidak cukup.</p>

  <h4>Poin bahasan</h4>
  <p>Unit modulo n ditentukan dengan memeriksa apakah suatu bilangan relatif prima terhadap n. Identitas Bézout dapat digunakan untuk memperoleh invers secara eksplisit. Pada modulus komposit, residu bukan nol belum tentu merupakan unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat n yang lebih besar dari 1, U(n) = {[a]ₙ : gcd(a, n) = 1}. Kelas [a]ₙ merupakan unit jika terdapat kelas [b]ₙ sehingga ab ≡ 1 mod n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung gcd(a, n). Jika nilainya 1, gunakan identitas Bézout au + nv = 1 untuk memperoleh [u]ₙ sebagai invers [a]ₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan U(8). Langkah 1: Periksa residu 1 sampai 7; yang relatif prima terhadap 8 ialah 1, 3, 5, dan 7. Langkah 2: Periksa inversnya, sebab 1·1 ≡ 1, 3·3 ≡ 1, 5·5 ≡ 1, dan 7·7 ≡ 1 modulo 8. Hasil akhir: U(8) = {[1]₈, [3]₈, [5]₈, [7]₈}. Verifikasi: Keempat residu tersebut memiliki gcd dengan 8 sebesar 1, sedangkan gcd(2, 8), gcd(4, 8), dan gcd(6, 8) bukan 1. Latihan: Tentukan U(9) dan satu invers untuk setiap anggotanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perkalian kelas residu menjadi operasi yang digunakan. Identitas Bézout diperlakukan sebagai prasyarat, bukan sebagai teorema baru teori bilangan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kesetaraan kelas residu dan menyiapkan pembahasan produk unit serta verifikasi grup unit. Pembahasan tidak mencakup teori gelanggang residu secara lengkap. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Produk unit</h3></summary>

  <p><strong>Catatan:</strong> Argumen grup menggunakan unsur yang memang memiliki invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa produk dua unit tetap unit dengan menggunakan invers dalam urutan terbalik.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk dua unit pada modulus yang sama, invers masing-masing tersedia dan dapat digunakan untuk membentuk invers produk. Urutan faktor dalam invers produk dibalik, termasuk ketika perkalian tidak komutatif. Argumen ini hanya berlaku pada unsur yang sudah diketahui sebagai unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika u, v ∈ U(n), maka (uv)(v⁻¹u⁻¹) = 1 dan (v⁻¹u⁻¹)(uv) = 1. Karena itu, uv juga merupakan unit dengan invers v⁻¹u⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan produk uv merupakan unit, gunakan v⁻¹u⁻¹ sebagai kandidat invers dan periksa hasil perkalian dari kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tinjau 3 dan 7 dalam U(10). Langkah 1: Hitung 3·7 = 21 ≡ 1 mod 10, sehingga 3 dan 7 saling menjadi invers. Langkah 2: Produk 3·3 ≡ 9 mod 10 juga unit karena 9·9 = 81 ≡ 1 mod 10. Hasil akhir: Produk dua unit yang diperiksa, 3·3, adalah unit dengan invers 9. Verifikasi: (3·3)·9 = 9·9 = 81 ≡ 1 mod 10. Latihan: Dalam U(12), tentukan hasil kali 5 dan 11 serta invers hasil kali tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus n tetap sama dan lebih besar dari 1. Asosiativitas perkalian kelas sudah diketahui; invers tidak diasumsikan ada untuk kelas yang bukan unit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi unit dan menyiapkan verifikasi bahwa U(n) merupakan grup. Struktur gelanggang dibahas di luar cakupan ini. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Invers unit melalui sertifikat</h3></summary>

  <p><strong>Catatan:</strong> Kandidat invers harus diuji terhadap modulus yang tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca invers 3 modulo 7 dari identitas 3·5 − 7·2 = 1 dan memverifikasinya melalui reduksi hasil kali.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas Bézout memberikan sertifikat eksplisit bagi suatu invers modulo n. Koefisien yang mengalikan bilangan a menjadi kandidat inversnya, setelah direduksi modulo n. Pemeriksaan akhir dilakukan dengan mengalikan kedua kelas dan memperoleh kelas identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a, n, u, v ∈ ℤ, n lebih besar dari 1, dan au + nv = 1, maka [u]ₙ ialah invers [a]ₙ, sebab au ≡ 1 mod n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi identitas au + nv = 1 modulo n. Suku nv menjadi nol modulo n, sehingga au ≡ 1 mod n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan invers 3 modulo 7 menggunakan 3·5 − 7·2 = 1. Langkah 1: Reduksi identitas tersebut modulo 7 untuk memperoleh 3·5 ≡ 1 mod 7. Langkah 2: Reduksi 5 modulo 7 tetap menghasilkan 5. Hasil akhir: Invers 3 modulo 7 ialah 5. Verifikasi: 3·5 = 15 ≡ 1 mod 7. Latihan: Gunakan identitas 5·3 − 7·2 = 1 untuk menentukan invers 5 modulo 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas Bézout diberikan atau diperoleh sebagai prasyarat. Kandidat invers selalu harus diperiksa menggunakan modulus yang sama dengan modulus pada soal.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan identitas Bézout dengan definisi unit dan menyiapkan perhitungan invers pada contoh lain. Algoritma Euclid tidak dikembangkan di sini. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Residu pembagi nol</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan pembagi nol memberikan saksi langsung atas kegagalan ketertutupan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa kelas-kelas bukan nol modulo 6 tidak tertutup terhadap perkalian menggunakan 2·3 ≡ 0 mod 6.</p>

  <h4>Poin bahasan</h4>
  <p>Ketertutupan mengharuskan hasil operasi tetap berada dalam himpunan yang sedang diuji. Pada modulo 6, dua kelas bukan nol dapat menghasilkan kelas nol. Satu contoh seperti itu cukup untuk membantah ketertutupan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ℤ₆ berlaku [2]₆[3]₆ = [0]₆, padahal [2]₆ ≠ [0]₆ dan [3]₆ ≠ [0]₆. Karena itu, himpunan semua kelas bukan nol modulo 6 tidak tertutup terhadap perkalian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua kelas bukan nol, kalikan, lalu periksa apakah hasilnya masih bukan nol modulo n. Hasil nol membuktikan bahwa himpunan tersebut tidak tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa ketertutupan {1, 2, 3, 4, 5} modulo 6. Langkah 1: Pilih 2 dan 3, yang keduanya termasuk dalam himpunan. Langkah 2: Hitung 2·3 = 6 ≡ 0 mod 6, sedangkan 0 tidak termasuk dalam himpunan. Hasil akhir: Himpunan kelas bukan nol modulo 6 tidak tertutup terhadap perkalian. Verifikasi: Kelas hasil kali [0]₆ berbeda dari setiap kelas [1]₆ sampai [5]₆. Latihan: Tunjukkan dengan sebuah hasil kali bahwa kelas bukan nol modulo 8 tidak tertutup terhadap perkalian.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini menggunakan modulus komposit 6. Contoh tersebut tidak menyatakan bahwa setiap modulus memiliki pembagi nol bukan nol.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjelaskan mengapa kelas bukan nol tidak selalu menjadi pilihan domain grup dan membedakannya dari himpunan unit. Teori domain integral tidak dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi grup unit kecil</h3></summary>

  <p><strong>Catatan:</strong> Kardinalitas yang sama tidak memaksa pola pangkat unsur yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan orde unsur U(5) dan U(8), meskipun kedua grup tersebut memiliki empat anggota.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar anggota grup unit dapat digunakan untuk menghitung pangkat setiap unsur. Orde unsur ditentukan oleh pangkat positif terkecil yang menghasilkan identitas. Perbandingan ini menunjukkan bahwa jumlah anggota yang sama belum cukup untuk menyimpulkan pola unsur yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ∈ U(n), orde ord(a) ialah bilangan bulat positif terkecil k sehingga aᵏ ≡ 1 mod n. Identitas perkalian ialah [1]ₙ, bukan [0]ₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan unit modulo n, lalu hitung pangkat tiap unit sampai pertama kali diperoleh [1]ₙ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan orde setiap unsur U(8). Langkah 1: U(8) = {1, 3, 5, 7}, dan 3² ≡ 5² ≡ 7² ≡ 1 mod 8. Langkah 2: Unsur 1 memenuhi 1¹ ≡ 1 mod 8, sedangkan 3, 5, dan 7 bukan identitas. Hasil akhir: 1 berorde 1, sedangkan 3, 5, dan 7 masing-masing berorde 2. Verifikasi: Kuadrat setiap unsur bukan identitas tersebut sama dengan bilangan yang kongruen dengan 1 modulo 8. Latihan: Tentukan orde setiap unsur U(5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan modulus 5 dan 8. Tidak diasumsikan bahwa grup unit untuk setiap modulus berbentuk siklik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan perkalian dan invers unit untuk menguji orde unsur, serta menyiapkan pengenalan grup siklik. Klasifikasi grup tidak dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

</details>



<details>
<summary><h2>Bab 11: Grup matriks sebagai model nonkomutatif</h2></summary>

<p><strong>Catatan:</strong> Determinan digunakan sebagai alat yang telah dikenal dari Buku 08.</p>

  <details>
  <summary><h3>A. Matriks invertibel</h3></summary>

  <p><strong>Catatan:</strong> Domain harus mengecualikan matriks singular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih anggota GL₂(ℚ) dengan determinan bukan nol dan menolak matriks singular yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>GL₂(ℚ) terdiri atas matriks berukuran 2 × 2 dengan entri rasional yang determinannya bukan nol. Syarat determinan tersebut memastikan bahwa setiap anggotanya memiliki invers matriks. Perhitungan determinan dapat digunakan untuk memeriksa keanggotaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>GL₂(ℚ) = {A ∈ M₂(ℚ) : det A ≠ 0}. Setiap A dalam himpunan tersebut memiliki invers matriks atas ℚ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk A = [a, b; c, d], hitung det A = ad − bc. Jika hasilnya bukan nol, A invertibel; jika hasilnya nol, A tidak termasuk GL₂(ℚ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji A = [1, 2; 2, 4] dan B = [1, 1; 0, 1]. Langkah 1: det A = 1·4 − 2·2 = 0. Langkah 2: det B = 1·1 − 1·0 = 1. Hasil akhir: A singular dan tidak termasuk GL₂(ℚ), sedangkan B termasuk GL₂(ℚ). Verifikasi: B memiliki invers [1, −1; 0, 1], sementara A memiliki dua baris yang sebanding. Latihan: Tentukan apakah [2, 1; 3, 2] termasuk GL₂(ℚ).</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran matriks tetap 2 × 2 dan entri berasal dari ℚ. Kriteria determinan digunakan sebagai pengetahuan prasyarat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kriteria determinan untuk mengenali matriks invertibel dan menyiapkan pembuktian ketertutupan GL₂(ℚ). Teori representasi grup tidak dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Ketertutupan GL₂</h3></summary>

  <p><strong>Catatan:</strong> Hasil perkalian matriks harus tetap berukuran sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa produk dua matriks dalam GL₂(ℚ) tetap invertibel menggunakan determinan atau invers produk.</p>

  <h4>Poin bahasan</h4>
  <p>Determinan produk sama dengan hasil kali determinan faktor-faktornya. Karena kedua faktor memiliki determinan bukan nol, hasil kalinya juga bukan nol. Invers produk diperoleh dengan membalik urutan invers kedua faktor.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika A, B ∈ GL₂(ℚ), maka det(AB) = det A det B ≠ 0 dan (AB)⁻¹ = B⁻¹A⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan det(AB) = det A det B untuk memeriksa invertibilitas, atau verifikasi bahwa B⁻¹A⁻¹ merupakan invers AB dari kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A = [1, 1; 0, 1] dan B = [1, 0; 1, 1]. Langkah 1: det A = det B = 1, sehingga keduanya berada dalam GL₂(ℚ). Langkah 2: AB = [2, 1; 1, 1] dan B⁻¹A⁻¹ = [1, −1; −1, 2]. Hasil akhir: AB invertibel dengan invers B⁻¹A⁻¹. Verifikasi: [2, 1; 1, 1][1, −1; −1, 2] = [1, 0; 0, 1]. Latihan: Untuk C = [1, 2; 0, 1] dan D = [1, 0; 3, 1], hitung CD dan inversnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks harus persegi, berukuran sama, dan berentri dalam ℚ. Kesimpulan tidak berlaku jika faktor yang digunakan singular.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kriteria invertibilitas matriks dan menyiapkan verifikasi struktur grup matriks. Sifat determinan yang digunakan tidak dibuktikan ulang. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Identitas dan invers eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Rumus invers tidak menghapus syarat determinan bukan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kedua hasil kali suatu matriks dan inversnya serta menjelaskan syarat penggunaan rumus invers berukuran 2 × 2.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus invers matriks 2 × 2 memerlukan determinan bukan nol. Kandidat invers harus diperiksa melalui perkalian dari kiri dan kanan. Matriks identitas I₂ menjadi hasil yang harus diperoleh dalam kedua pemeriksaan tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A = [a, b; c, d] atas ℚ dengan ad − bc ≠ 0, A⁻¹ = (ad − bc)⁻¹[d, −b; −c, a]. Identitas perkalian matriks berukuran 2 × 2 dinotasikan I₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung determinan, bentuk kandidat invers dengan rumus, lalu periksa bahwa AA⁻¹ = A⁻¹A = I₂.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Tentukan invers A = [2, 1; 1, 1]. Langkah 1: det A = 2·1 − 1·1 = 1. Langkah 2: Rumus invers memberi A⁻¹ = [1, −1; −1, 2]. Hasil akhir: Invers A ialah [1, −1; −1, 2]. Verifikasi: AA⁻¹ = [1, 0; 0, 1] dan A⁻¹A = [1, 0; 0, 1]. Latihan: Tentukan invers [3, 1; 2, 1] dan verifikasi kedua hasil kalinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Determinan harus bukan nol, ukuran matriks tetap 2 × 2, dan semua entri serta hasil operasi berada dalam ℚ.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini memberikan perhitungan eksplisit yang mendukung pembuktian bahwa matriks invertibel membentuk grup. Metode matriks yang lebih luas tidak dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>D. Pasangan tidak komutatif</h3></summary>

  <p><strong>Catatan:</strong> Satu pasangan yang tidak komutatif cukup untuk membuktikan bahwa grup bukan abelian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa GL₂(ℚ) bukan abelian dengan menghitung dua urutan perkalian matriks geser.</p>

  <h4>Poin bahasan</h4>
  <p>Perkalian matriks pada umumnya bergantung pada urutan faktor. Untuk membuktikan bahwa suatu grup bukan abelian, cukup mencari satu pasangan anggota yang hasil kalinya berbeda ketika urutannya ditukar. Kedua matriks yang digunakan harus terlebih dahulu terbukti invertibel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup G bukan abelian jika terdapat a, b ∈ G sehingga ab ≠ ba. Untuk matriks, perbedaan satu entri saja memastikan bahwa kedua hasil kali tidak sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua matriks invertibel, hitung AB dan BA, lalu bandingkan entri-entri yang bersesuaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A = [1, 1; 0, 1] dan B = [1, 0; 1, 1]. Langkah 1: det A = det B = 1, sehingga A dan B berada dalam GL₂(ℚ). Langkah 2: AB = [2, 1; 1, 1], sedangkan BA = [1, 1; 1, 2]. Hasil akhir: AB ≠ BA, jadi GL₂(ℚ) bukan abelian. Verifikasi: Entri kiri atas AB bernilai 2, sedangkan entri kiri atas BA bernilai 1. Latihan: Gunakan A = [1, 2; 0, 1] dan B = [1, 0; 1, 1] untuk menguji apakah keduanya komutatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua matriks yang menjadi saksi harus invertibel. Satu pasangan yang komutatif tidak cukup untuk menyimpulkan bahwa seluruh grup abelian.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan definisi grup abelian pada grup matriks dan menyiapkan pemeriksaan urutan faktor dalam perkalian. Klasifikasi GL₂(ℚ) tidak dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Subkeluarga determinan satu</h3></summary>

  <p><strong>Catatan:</strong> Kernel sebagai konsep formal dibahas kemudian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa matriks ber-determinan satu membentuk subgrup di dalam GL₂(ℚ).</p>

  <h4>Poin bahasan</h4>
  <p>Determinan produk matriks ber-determinan satu tetap satu. Determinan invers suatu matriks sama dengan invers perkalian dari determinannya, sehingga juga tetap satu. Identitas matriks termasuk di dalam himpunan tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SL₂(ℚ) = {A ∈ GL₂(ℚ) : det A = 1}. Jika A, B ∈ SL₂(ℚ), maka det(AB) = 1 dan det(A⁻¹) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa I₂ berada dalam himpunan, bahwa produk dua anggotanya berdeterminan satu, dan bahwa invers setiap anggotanya juga berdeterminan satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Periksa A = [1, 1; 0, 1]. Langkah 1: det A = 1·1 − 1·0 = 1, sehingga A ∈ SL₂(ℚ). Langkah 2: A⁻¹ = [1, −1; 0, 1] dan det(A⁻¹) = 1. Hasil akhir: A dan inversnya berada dalam SL₂(ℚ). Verifikasi: AA⁻¹ = [1, 0; 0, 1] dan det I₂ = 1. Latihan: Periksa apakah [2, 1; 1, 1] termasuk SL₂(ℚ).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian dilakukan langsung menggunakan sifat determinan. Istilah kernel dan homomorfisme determinan tidak diperlukan pada tahap ini.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan kriteria keanggotaan GL₂(ℚ) dan sifat determinan untuk membangun contoh subgrup. Homomorfisme determinan tidak dibahas. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

</details>



<details>
<summary><h2>Bab 12: Uji subgrup dan syarat tak kosong</h2></summary>

<p><strong>Catatan:</strong> Struktur grup diwarisi dari grup induk, tetapi keanggotaan dan syarat subgrup tetap harus dibuktikan.</p>

  <details>
  <summary><h3>A. Definisi subgrup</h3></summary>

  <p><strong>Catatan:</strong> Asosiativitas tidak perlu dibuktikan ulang dari awal karena operasi subgrup diwarisi dari grup induk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah H merupakan subgrup G dengan operasi yang diwarisi dari G, serta membedakan sifat yang diwarisi dari sifat yang perlu diperiksa pada H.</p>

  <h4>Poin bahasan</h4>
  <p>Subgrup menggunakan operasi yang sama dengan grup induknya, tetapi hanya pada unsur-unsur H. Asosiativitas diwarisi dari G, sedangkan keberadaan identitas dan invers di dalam H serta ketertutupan terhadap operasi perlu dipastikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi H ≤ G berarti H ⊆ G dan H merupakan grup dengan operasi G yang dibatasi pada H. Karena G sudah merupakan grup, asosiativitas operasi pada H otomatis diwarisi, tetapi H harus memenuhi syarat grup lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa H tidak kosong, tertutup terhadap operasi, memuat identitas G, dan memuat invers setiap unsurnya. Setelah itu, asosiativitas pada H mengikuti langsung dari asosiativitas pada G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: H = 2ℤ dalam (ℤ,+), dengan unsur 4 dan −2. Langkah 1: 4 + (−2) = 2 ∈ 2ℤ, sehingga hasil operasi tetap genap. Langkah 2: identitas 0 ∈ 2ℤ dan invers aditif 4 adalah −4 ∈ 2ℤ. Hasil akhir: 2ℤ ≤ ℤ. Verifikasi: 4 + (−4) = 0, yaitu identitas yang juga berada dalam 2ℤ. Latihan: Buktikan bahwa 3ℤ merupakan subgrup dari (ℤ,+).</p>

  <h4>Batas Cakupan</h4>
  <p>Asosiativitas diwarisi dari grup induk, tetapi ketertutupan serta keberadaan identitas dan invers di dalam H tetap harus dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep ini memakai kembali operasi dan identitas grup dari Bab 5 serta menyiapkan uji dua unsur pada subbab B. Normalitas dibahas pada bab lanjutan. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>B. Uji dua unsur</h3></summary>

  <p><strong>Catatan:</strong> Syarat tidak kosong mencegah kebenaran vakum pada pernyataan universal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa H ≤ G jika dan hanya jika H tidak kosong dan xy⁻¹ ∈ H untuk semua x,y ∈ H, termasuk memperoleh identitas dari syarat tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Uji dua unsur merangkum ketertutupan, keberadaan identitas, dan keberadaan invers dalam satu syarat. Dengan memilih pasangan unsur yang sesuai, identitas dan invers dapat diperoleh terlebih dahulu, lalu ketertutupan terhadap operasi mengikuti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup G dan H ⊆ G, uji dua unsur menyatakan bahwa H ≤ G jika dan hanya jika H ≠ ∅ dan xy⁻¹ ∈ H untuk semua x,y ∈ H. Dalam notasi aditif, syarat yang sama ditulis x − y ∈ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil a ∈ H karena H tidak kosong. Dengan memilih x = y = a, diperoleh identitas e = aa⁻¹ ∈ H. Selanjutnya, pilihan x = e menghasilkan y⁻¹ ∈ H. Karena itu, untuk x,y ∈ H, invers y⁻¹ berada di H dan xy⁻¹ ∈ H menunjukkan ketertutupan terhadap operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: H = {0,4,8} di ℤ₁₂ dengan penjumlahan modulo 12. Langkah 1: H tidak kosong dan 4 − 8 ≡ 8 (mod 12), yang berada di H. Langkah 2: selisih semua pasangan unsur H, modulo 12, hanya 0, 4, atau 8; jadi H tertutup terhadap selisih. Hasil akhir: H ≤ ℤ₁₂. Verifikasi: 8 − 4 ≡ 4 (mod 12), dan 4 ∈ H. Latihan: Uji apakah {0,3,6,9} merupakan subgrup dari ℤ₁₂ dengan operasi penjumlahan modulo 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat tidak kosong tidak boleh dihilangkan. Uji ini berlaku untuk grup, sedangkan ketertutupan terhadap operasi saja tidak cukup untuk menyimpulkan bahwa himpunan merupakan subgrup, khususnya pada himpunan tak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Uji ini menggunakan invers dan identitas grup dari Bab 4 serta kriteria subgrup pada subbab A. Penerapannya mencakup irisan subgrup pada bab lanjutan dan kernel homomorfisme. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>C. Kegagalan himpunan kosong</h3></summary>

  <p><strong>Catatan:</strong> Pernyataan universal tentang unsur-unsur suatu himpunan belum menjamin bahwa himpunan itu memiliki unsur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa kondisi universal pada pasangan unsur himpunan kosong benar secara vakum, tetapi tidak menjamin adanya identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan kosong tidak memiliki pasangan unsur yang dapat diperiksa, sehingga setiap pernyataan yang berlaku untuk semua pasangan unsur di dalamnya benar secara vakum. Namun, kebenaran tersebut tidak menyediakan unsur identitas atau memenuhi syarat tidak kosong dalam uji subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H = ∅, tidak ada x,y ∈ H. Oleh sebab itu, pernyataan “untuk semua x,y ∈ H, xy⁻¹ ∈ H” benar secara vakum, tetapi identitas e dari grup induk tidak berada di H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pemeriksaan kondisi universal dari pemeriksaan keberadaan unsur. Uji subgrup mensyaratkan H ≠ ∅ agar identitas dan invers dapat diperoleh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: H = ∅ sebagai himpunan bagian dari (ℤ,+). Langkah 1: tidak ada pasangan x,y ∈ H, sehingga tidak ditemukan pasangan yang melanggar syarat x − y ∈ H. Langkah 2: identitas aditif 0 tidak berada di H karena H kosong. Hasil akhir: syarat universal benar secara vakum, tetapi H bukan subgrup ℤ. Verifikasi: 0 ∉ ∅, sehingga H tidak memuat identitas. Latihan: Jelaskan mengapa syarat tidak kosong tetap diperlukan jika suatu himpunan bagian memenuhi pernyataan “untuk semua x,y, x − y berada dalam himpunan”.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup induk tidak kosong, dan himpunan kosong tidak diperlakukan sebagai grup trivial. Grup trivial memiliki tepat satu unsur, yaitu identitasnya.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini menegaskan syarat tidak kosong dalam uji dua unsur pada subbab B dan menggunakan logika kuantor dasar. Pembedaan antara kebenaran vakum dan keberadaan unsur diperlukan saat menerapkan uji irisan pada bab lanjutan. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>D. Subgrup hingga tertutup produk</h3></summary>

  <p><strong>Catatan:</strong> Keberhinggaan penting dalam argumen pengulangan yang menghasilkan identitas dan invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan keberadaan identitas dan invers dari himpunan bagian berhingga yang tidak kosong dan tertutup terhadap operasi grup.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk unsur dalam himpunan berhingga, deret pangkatnya harus mengulang karena hanya ada berhingga banyak kemungkinan hasil. Pengulangan ini menghasilkan suatu pangkat yang sama dengan identitas dan memungkinkan invers unsur ditulis sebagai pangkat lain yang juga berada dalam himpunan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H ⊆ G tidak kosong, berhingga, dan tertutup terhadap operasi, maka H merupakan subgrup G. Untuk setiap h ∈ H, pengulangan pangkat h menghasilkan pangkat positif yang sama dengan identitas G, sehingga identitas dan invers h berada di H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil h ∈ H dan perhatikan h, h², h³, dan seterusnya. Karena H berhingga, ada i &lt; j sehingga hⁱ = hʲ. Dengan mengalikan kedua ruas dengan (hⁱ)⁻¹ di G, diperoleh e = hʲ⁻ⁱ ∈ H. Jika m = j − i, maka hᵐ = e; untuk m &gt; 1, h⁻¹ = hᵐ⁻¹ ∈ H, sedangkan untuk m = 1, h = e dan inversnya sendiri adalah e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: H = {1,3} dalam U(8), dengan perkalian modulo 8. Langkah 1: 1 × 1 ≡ 1, 1 × 3 ≡ 3, 3 × 1 ≡ 3, dan 3 × 3 ≡ 9 ≡ 1 (mod 8), sehingga H tertutup. Langkah 2: 1 adalah identitas dan 3 × 3 ≡ 1 (mod 8), sehingga invers 3 adalah 3. Hasil akhir: H ≤ U(8). Verifikasi: setiap unsur H dikalikan dengan inversnya menghasilkan 1 modulo 8. Latihan: Buktikan bahwa {1,5} merupakan subgrup dari U(12) dengan perkalian modulo 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberhinggaan dan syarat tidak kosong diperlukan dalam argumen ini. Ketertutupan terhadap operasi saja tidak menjamin bahwa himpunan tak berhingga merupakan subgrup.</p>

  <h4>Keterkaitan</h4>
  <p>Argumen ini memakai pangkat unsur dan sifat grup dari Bab 5 serta melengkapi definisi pada subbab A. Perbedaan antara kasus berhingga dan tak berhingga menjadi dasar contoh tandingan pada subbab E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>E. Tertutup produk pada himpunan tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Jangan menerapkan kesimpulan untuk himpunan berhingga kepada himpunan tak berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa bilangan bulat positif bukan subgrup dari ℤ meskipun tertutup terhadap penjumlahan.</p>

  <h4>Poin bahasan</h4>
  <p>Bilangan bulat positif tertutup terhadap penjumlahan, tetapi tidak memuat identitas aditif ℤ. Himpunan itu juga tidak memuat invers aditif unsur-unsurnya, sehingga ketertutupan saja tidak cukup untuk memenuhi syarat subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan bilangan bulat positif adalah ℤ₊ = {1,2,3,…}. Untuk setiap x,y ∈ ℤ₊, berlaku x + y ∈ ℤ₊, tetapi 0 ∉ ℤ₊ dan −x ∉ ℤ₊.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketertutupan terhadap penjumlahan, lalu periksa apakah himpunan memuat identitas aditif dan invers dari setiap unsurnya. Kegagalan salah satu syarat terakhir sudah cukup untuk menolak kesimpulan bahwa himpunan tersebut subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: ℤ₊ dalam (ℤ,+), dengan unsur 2 dan 5. Langkah 1: 2 + 5 = 7 ∈ ℤ₊, sehingga penjumlahan tetap menghasilkan bilangan positif. Langkah 2: identitas aditif 0 tidak berada di ℤ₊ dan invers aditif 2, yaitu −2, juga tidak berada di ℤ₊. Hasil akhir: ℤ₊ bukan subgrup ℤ. Verifikasi: 2 + (−2) = 0, tetapi −2 ∉ ℤ₊. Latihan: Tunjukkan bahwa bilangan bulat negatif tidak membentuk subgrup dari (ℤ,+).</p>

  <h4>Batas Cakupan</h4>
  <p>Grup induk (ℤ,+) adalah grup, tetapi ℤ₊ tidak berhingga dan tidak memuat identitas atau invers aditifnya. Karena itu, kriteria untuk himpunan berhingga pada subbab D tidak berlaku.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini mengingatkan pembaca agar memeriksa semua syarat subgrup pada Bab 3 dan membandingkannya dengan hasil untuk himpunan berhingga pada subbab D. Kajian struktur yang hanya memiliki operasi tertutup, tanpa seluruh syarat grup, berada di luar cakupan bab ini. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

</details>
<details>
<summary><h2>Bab 13: Irisan dan subgrup yang dibangkitkan</h2></summary>

<p><strong>Catatan:</strong> Pembangkitan menjelaskan subgrup terkecil yang memuat suatu himpunan, bukan sekadar daftar unsur.</p>

  <details>
  <summary><h3>A. Irisan dua subgrup</h3></summary>

  <p><strong>Catatan:</strong> Irisan dua subgrup selalu memuat identitas grup induk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa H∩K adalah subgrup dengan uji dua unsur dan menjelaskan mengapa irisan itu tidak kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Irisan dua subgrup memuat identitas bersama dari grup induk. Untuk membuktikan bahwa irisan itu subgrup, gunakan uji dua unsur dan periksa bahwa hasil operasinya tetap berada di kedua subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H,K≤G, H∩K={g∈G:g∈H dan g∈K}. Karena e∈H dan e∈K, maka e∈H∩K; jika x,y∈H∩K, maka xy⁻¹∈H dan xy⁻¹∈K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x,y∈H∩K. Karena H dan K subgrup, xy⁻¹ berada di H sekaligus di K, sehingga xy⁻¹∈H∩K; uji dua unsur menyimpulkan H∩K adalah subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: H=2ℤ dan K=3ℤ di ℤ. Langkah 1: Kelipatan bersama 2 dan 3 adalah kelipatan 6. Langkah 2: Setiap 6n dapat ditulis sebagai 2(3n) dan 3(2n). Hasil akhir: 2ℤ∩3ℤ=6ℤ. Verifikasi: 6n habis dibagi 2 dan 3 untuk setiap n∈ℤ, sedangkan setiap bilangan yang habis dibagi 2 dan 3 habis dibagi 6. Latihan: Tentukan 4ℤ∩6ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua subgrup harus berasal dari grup induk yang sama. Tidak diperlukan syarat bahwa salah satunya normal.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep subgrup pada Bab 12 menjadi alat pembuktian; irisan keluarga pada subbab B memperluas hasil ini. Pembahasan ini juga menyiapkan penggunaan irisan kernel pada bab berikutnya. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Irisan keluarga subgrup</h3></summary>

  <p><strong>Catatan:</strong> Indeks keluarga harus dibedakan dari unsur grup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas bukti irisan dua subgrup ke keluarga subgrup tak kosong dengan menggunakan identitas grup induk yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Indeks menamai subgrup dalam keluarga, sedangkan unsur merupakan anggota grup. Keanggotaan dalam irisan berarti memenuhi syarat keanggotaan pada setiap subgrup dalam keluarga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga tak kosong (Hᵢ)ᵢ∈I dengan setiap Hᵢ≤G, irisan ⋂ᵢ∈I Hᵢ terdiri atas semua g∈G yang memenuhi g∈Hᵢ untuk setiap i∈I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena setiap Hᵢ memuat e, irisan memuat e. Jika x dan y berada dalam irisan, maka xy⁻¹ berada dalam setiap Hᵢ, sehingga xy⁻¹ juga berada dalam irisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Hₙ=2ⁿℤ untuk n∈{1,2,3}. Langkah 1: H₁=2ℤ, H₂=4ℤ, dan H₃=8ℤ. Langkah 2: Setiap kelipatan 8 berada di ketiga himpunan, dan setiap unsur irisan harus merupakan kelipatan 8. Hasil akhir: H₁∩H₂∩H₃=8ℤ. Verifikasi: 8ℤ⊆4ℤ⊆2ℤ. Latihan: Tentukan irisan 3ℤ, 9ℤ, dan 27ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Keluarga boleh memiliki tak berhingga banyak anggota, tetapi setiap Hᵢ harus merupakan subgrup dari G yang sama. Keluarga indeks harus tak kosong agar argumen identitas bersama berlaku secara langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Irisan dua subgrup pada subbab A menjadi kasus khusus, sedangkan definisi pembangkitan pada subbab D memakai irisan keluarga subgrup. Pembahasan ini tidak mengembangkan teori kisi subgrup secara umum. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>C. Gabungan dapat gagal</h3></summary>

  <p><strong>Catatan:</strong> Gabungan tidak selalu dapat menggantikan pembangkitan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa 2ℤ∪3ℤ bukan subgrup ℤ dengan memperlihatkan kegagalan ketertutupan terhadap penjumlahan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk menguji gabungan, pilih unsur dari bagian yang berbeda lalu lakukan operasi grup. Hasil yang tidak berada dalam gabungan menjadi bukti bahwa gabungan itu bukan subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H,K≤G, H∪K memuat unsur yang berada di H atau K. Agar menjadi subgrup, gabungan itu harus tertutup terhadap operasi grup dan invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih x∈H dan y∈K, lalu uji apakah xy berada dalam H∪K. Dalam grup aditif, uji ketertutupan dengan menghitung x+y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: 2ℤ∪3ℤ di ℤ. Langkah 1: 2∈2ℤ dan 3∈3ℤ. Langkah 2: 2+3=5, sedangkan 5 tidak habis dibagi 2 maupun 3. Hasil akhir: 2ℤ∪3ℤ bukan subgrup ℤ. Verifikasi: 5∉2ℤ∪3ℤ meskipun kedua suku penjumlah berada dalam gabungan. Latihan: Periksa apakah 4ℤ∪6ℤ merupakan subgrup ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini memakai grup aditif ℤ. Kesimpulannya bukan bahwa setiap gabungan dua subgrup gagal menjadi subgrup; gabungan dapat menjadi subgrup apabila salah satu subgrup termuat dalam yang lain.</p>

  <h4>Keterkaitan</h4>
  <p>Uji subgrup pada Bab 12 digunakan untuk memeriksa ketertutupan, sedangkan irisan pada subbab A memberi operasi himpunan yang selalu menghasilkan subgrup. Hasil ini menyiapkan pembahasan subgrup yang dibangkitkan pada subbab D. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 3.</p>

  </details>

  <details>
  <summary><h3>D. Subgrup dibangkitkan himpunan</h3></summary>

  <p><strong>Catatan:</strong> Kata “terkecil” mengacu pada inklusi himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa irisan semua subgrup yang memuat S merupakan subgrup terkecil yang memuat S.</p>

  <h4>Poin bahasan</h4>
  <p>Kumpulan subgrup yang memuat S tidak kosong karena G sendiri memuat S. Irisan kumpulan tersebut memuat S dan termuat dalam setiap subgrup yang memuat S, sehingga memenuhi sifat minimal terhadap inklusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S⊆G, subgrup yang dibangkitkan S, ditulis ⟨S⟩, adalah irisan semua H≤G yang memenuhi S⊆H. Keluarga subgrup tersebut tidak kosong karena G termasuk di dalamnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dua hal: setiap unsur S berada dalam ⟨S⟩, dan ⟨S⟩ termuat dalam setiap subgrup yang memuat S. Kedua sifat ini menetapkan subgrup terkecil secara unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: ⟨2,3⟩ di grup aditif ℤ. Langkah 1: 3−2=1, sehingga 1 berada dalam ⟨2,3⟩. Langkah 2: Semua bilangan bulat merupakan kelipatan bulat dari 1. Hasil akhir: ⟨2,3⟩=ℤ. Verifikasi: Setiap subgrup ℤ yang memuat 2 dan 3 juga memuat 3−2=1, sehingga harus memuat seluruh ℤ. Latihan: Tentukan ⟨6,10⟩ di ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>“Terkecil” berarti terkecil terhadap inklusi, bukan berdasarkan besar nilai unsur. Himpunan S boleh kosong; dalam hal itu, ⟨S⟩ adalah subgrup trivial {e}.</p>

  <h4>Keterkaitan</h4>
  <p>Irisan keluarga pada subbab B menjamin bahwa ⟨S⟩ merupakan subgrup, sementara uraian kata dalam generator pada subbab E memberi bentuk unsur-unsurnya. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.3; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>E. Kata dalam generator dan invers</h3></summary>

  <p><strong>Catatan:</strong> Generator memungkinkan penggunaan invers, bukan hanya pangkat positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa unsur subgrup yang dibangkitkan S tepat berupa kata berhingga dari anggota S dan inversnya, termasuk kata kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Produk berhingga anggota S dan inversnya membentuk subgrup yang memuat S. Sebaliknya, setiap subgrup yang memuat S harus memuat semua produk tersebut, sehingga kumpulan kata itu sama dengan ⟨S⟩.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kata pada S berbentuk s₁^ε₁⋯sᵣ^εᵣ, dengan r bilangan bulat tak negatif, sᵢ∈S, dan εᵢ∈{1,−1}. Untuk r=0, kata tersebut berarti e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menunjukkan suatu unsur berada dalam ⟨S⟩, tuliskan sebagai produk berhingga generator dan inversnya. Untuk membuktikan kesamaan dua deskripsi, tunjukkan bahwa kata-kata itu membentuk subgrup yang memuat S dan termuat dalam setiap subgrup yang memuat S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: a=2 dan b=3 dalam grup aditif ℤ. Langkah 1: Kata a+b−a bernilai 2+3−2=3. Langkah 2: Kata itu juga bernilai b, sehingga merupakan kombinasi generator dan inversnya. Hasil akhir: 3∈⟨2,3⟩. Verifikasi: 3 memang salah satu generator dan 2+3−2=3. Latihan: Tuliskan 1 sebagai kata dalam generator 2 dan 3 di ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup tidak diasumsikan komutatif; urutan faktor harus dipertahankan. Kata yang digunakan selalu berhingga, dan kata kosong menyatakan identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi subgrup yang dibangkitkan pada subbab D memberi sifat minimal, sedangkan aturan operasi dan invers pada Bab 12 menjamin kata-kata membentuk subgrup. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.3; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

</details>



<details>
<summary><h2>Bab 14: Koset kiri dan koset kanan</h2></summary>

<p><strong>Catatan:</strong> Koset adalah translasi subgrup dan belum dengan sendirinya diberi operasi grup.</p>

  <details>
  <summary><h3>A. Definisi koset kiri</h3></summary>

  <p><strong>Catatan:</strong> Notasi aditif tetap menyatakan translasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gH dengan mengalikan g dari kiri pada setiap anggota H dan membedakan koset dari subgrup.</p>

  <h4>Poin bahasan</h4>
  <p>Koset kiri diperoleh dengan mengalikan setiap unsur subgrup H di sebelah kanan oleh wakil g. Hasilnya adalah himpunan, yang tidak harus menjadi subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan g∈G, koset kiri gH didefinisikan sebagai gH={gh:h∈H}. Dalam notasi aditif, koset itu ditulis g+H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua h∈H, lalu hitung gh dengan urutan faktor tersebut. Dalam grup aditif, tambahkan wakil g pada setiap anggota H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℤ₁₂, ambil H={0,4,8} dan wakil 1. Langkah 1: Hitung 1+0=1, 1+4=5, dan 1+8=9 modulo 12. Langkah 2: Kumpulkan hasil yang diperoleh sebagai satu himpunan. Hasil akhir: 1+H={1,5,9}. Verifikasi: Mengurangi 1 modulo 12 dari 1, 5, dan 9 menghasilkan 0, 4, dan 8, semuanya anggota H. Latihan: Hitung 2+H untuk H yang sama di ℤ₁₂.</p>

  <h4>Batas Cakupan</h4>
  <p>H harus merupakan subgrup dan g anggota grup induk. Normalitas tidak diperlukan, dan belum ada operasi yang ditetapkan pada himpunan semua koset.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi subgrup pada Bab 12 menjadi dasar pembentukan koset; koset kanan dibahas pada subbab B. Koset digunakan untuk membangun partisi pada Bab 15. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>B. Definisi koset kanan</h3></summary>

  <p><strong>Catatan:</strong> Pada grup umum, faktor tidak boleh dipertukarkan begitu saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan Hg dari gH berdasarkan sisi tempat wakil dikalikan dan tidak menganggap keduanya sama tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <p>Koset kanan menempatkan wakil g di sebelah kanan setiap unsur H. Pada grup yang tidak komutatif, urutan faktor dapat mengubah hasil dan koset kanan tidak harus sama dengan koset kiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g∈G dan H≤G, koset kanan Hg didefinisikan sebagai Hg={hg:h∈H}. Kesamaan Hg=gH merupakan hal yang harus dibuktikan, bukan bagian dari definisinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan urutan faktor h sebelum g saat menghitung Hg. Bandingkan dengan gh untuk menghitung gH, tanpa menukar faktor kecuali komutativitas telah diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup simetri S₃, ambil H={e,(12)} dan g=(13), dengan komposisi dibaca dari kanan ke kiri. Langkah 1: Hg={e(13),(12)(13)}={(13),(132)}. Langkah 2: gH={(13),(13)(12)}={(13),(123)}. Hasil akhir: Hg≠gH. Verifikasi: (132)≠(123), sehingga kedua himpunan berbeda. Latihan: Hitung Hg dan gH untuk H={e,(12)} dan g=(23) di S₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup tidak diasumsikan abelian dan H tidak harus normal. Definisi koset kanan tetap berlaku tanpa kedua syarat tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Koset kiri pada subbab A menjadi pembanding langsung untuk koset kanan; kesamaan kedua jenis koset berkaitan dengan normalitas. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>C. Kapan koset sama dengan subgrup</h3></summary>

  <p><strong>Catatan:</strong> Koset kiri gH sama dengan H tepat ketika g∈H.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua arah pernyataan gH=H jika dan hanya jika g∈H.</p>

  <h4>Poin bahasan</h4>
  <p>Jika gH=H, maka g=ge∈gH=H. Sebaliknya, jika g∈H, perkalian oleh g memetakan H ke H, dan perkalian oleh g⁻¹ memberi arah sebaliknya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan g∈G, berlaku gH=H jika dan hanya jika g∈H. Pernyataan yang sama berlaku untuk koset kanan Hg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah pertama, gunakan e∈H sehingga g=ge∈gH. Untuk arah kedua, gunakan ketertutupan H terhadap perkalian dan invers untuk membuktikan kedua inklusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℤ₁₂, H={0,4,8} dan wakil 4. Langkah 1: 4+H={4+0,4+4,4+8}={4,8,0} modulo 12. Langkah 2: Susun kembali unsur himpunan itu sebagai {0,4,8}. Hasil akhir: 4+H=H. Verifikasi: 4∈H, sesuai dengan kriteria g+H=H jika dan hanya jika g∈H. Latihan: Tentukan apakah 3+H=H untuk H yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>H harus merupakan subgrup. Hasil ini tidak menyatakan bahwa setiap koset sama dengan H; hanya wakil yang berada dalam H menghasilkan koset H itu sendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi koset kiri pada subbab A digunakan dalam pembuktian, sedangkan subbab D membahas syarat koset menjadi subgrup. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>D. Koset bukan subgrup pada umumnya</h3></summary>

  <p><strong>Catatan:</strong> Himpunan yang menjadi kelas partisi belum tentu menjadi subgrup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa 1+2ℤ bukan subgrup ℤ karena tidak memuat identitas dan membuktikan kriteria umum e∈gH.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap subgrup harus memuat identitas grup induk. Jika identitas berada dalam gH, maka e=gh untuk suatu h∈H, sehingga g=h⁻¹∈H dan gH=H.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan g∈G, e∈gH jika dan hanya jika g∈H. Karena itu, koset kiri yang memuat e adalah H sendiri; koset lain bukan subgrup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji terlebih dahulu apakah identitas berada dalam koset. Jika tidak, koset itu langsung gagal menjadi subgrup; jika ya, kriteria pada subbab C menunjukkan koset tersebut sama dengan H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Koset 1+2ℤ di ℤ. Langkah 1: Unsur-unsurnya berbentuk 1+2n, sehingga selalu ganjil. Langkah 2: Identitas aditif 0 genap, maka 0∉1+2ℤ. Hasil akhir: 1+2ℤ bukan subgrup ℤ. Verifikasi: 1+2n=0 mengharuskan n=−1/2, yang bukan bilangan bulat. Latihan: Tentukan apakah 3+4ℤ merupakan subgrup ℤ.</p>

  <h4>Batas Cakupan</h4>
  <p>Memuat identitas merupakan syarat perlu bagi subgrup. Koset tetap dapat menjadi bagian dari partisi meskipun bukan subgrup.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria gH=H pada subbab C menjelaskan mengapa hanya koset identitas yang merupakan H. Partisi oleh koset dibahas pada Bab 15, sedangkan operasi pada grup hasil bagi memerlukan syarat tambahan. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>E. Kesamaan koset lewat selisih</h3></summary>

  <p><strong>Catatan:</strong> Keanggotaan selisih dapat menggantikan pemeriksaan seluruh unsur koset.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa gH=kH jika dan hanya jika g⁻¹k∈H dan menggunakan kriteria itu dalam grup aditif.</p>

  <h4>Poin bahasan</h4>
  <p>Kesamaan koset dapat diperiksa dengan menguji apakah selisih relatif kedua wakil berada dalam H. Urutan g⁻¹k harus dipertahankan pada grup yang tidak komutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g,k∈G dan H≤G, gH=kH jika dan hanya jika g⁻¹k∈H. Dalam notasi aditif, kriteria itu menjadi g+H=k+H jika dan hanya jika k−g∈H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika gH=kH, tulis g=kh untuk suatu h∈H, lalu peroleh g⁻¹k=h⁻¹∈H. Sebaliknya, jika g⁻¹k∈H, gunakan k=g(g⁻¹k) untuk menunjukkan k∈gH, sehingga kedua koset sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di ℤ₁₂, ambil H={0,4,8}, g=1, dan k=5. Langkah 1: Hitung k−g=5−1=4 modulo 12. Langkah 2: Karena 4∈H, kriteria kesamaan koset terpenuhi. Hasil akhir: 1+H=5+H. Verifikasi: Kedua koset adalah {1,5,9}. Latihan: Tentukan apakah 2+H=6+H untuk H yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan faktor dalam kriteria grup harus dijaga; secara umum g⁻¹k tidak sama dengan kg⁻¹. Hanya pada notasi aditif komutatif kriteria ditulis sebagai selisih biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menghubungkan wakil koset dengan relasi ekuivalensi pada Bab 15. Kesamaan tersebut juga membantu memahami serat homomorfisme pada pembahasan berikutnya. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

</details>



<details>
<summary><h2>Bab 15: Partisi koset dan bijeksi ukuran</h2></summary>

<p><strong>Catatan:</strong> Teorema Lagrange memerlukan dua bahan berbeda: koset-koset harus membentuk partisi dan setiap koset harus memiliki ukuran yang sama dengan subgrupnya.</p>

  <details>
  <summary><h3>A. Setiap unsur masuk koset</h3></summary>

  <p><strong>Catatan:</strong> Tidak boleh ada unsur grup yang luput dari partisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa gabungan semua koset kiri mencakup G dengan menggunakan identitas e di H dan persamaan g = ge untuk setiap g ∈ G.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap unsur g ∈ G, koset kiri gH memuat g karena e ∈ H dan g = ge. Sebaliknya, setiap anggota koset gH tetap berada di G karena G tertutup terhadap operasi grup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H ≤ G, koset kiri gH adalah himpunan {gh : h ∈ H}. Setiap g ∈ G berada dalam koset gH, sehingga gabungan semua koset kiri adalah G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan kesamaan gabungan dengan G, tunjukkan dua inklusi: setiap g ∈ G berada dalam gH karena e ∈ H, dan setiap unsur dalam suatu gH berada di G karena g,h ∈ G serta G tertutup terhadap operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup aditif ℤ₁₂ dengan H = {0, 4, 8}, tentukan koset yang memuat 10. Langkah 1: Hitung 10 + H = {10 + 0, 10 + 4, 10 + 8} mod 12. Langkah 2: Reduksi setiap hasil modulo 12 untuk memperoleh {10, 2, 6}. Hasil akhir: Koset yang memuat 10 adalah 10 + H = {2, 6, 10}. Verifikasi: 10 ∈ {2, 6, 10}, dan 10 = 10 + 0 dengan 0 ∈ H. Latihan: Dalam ℤ₁₀, dengan H = {0, 5}, tentukan koset yang memuat 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen ini hanya membuktikan bahwa gabungan koset mencakup G dan tidak memerlukan G berhingga atau H normal. Kesamaan gabungan dengan G belum membuktikan bahwa koset-koset tersebut saling lepas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep subgrup dan identitas yang dibahas pada Bab 3 dan subbab A. Hasilnya menjadi langkah awal untuk membuktikan partisi koset pada subbab B serta teorema Lagrange pada Bab 17. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>B. Koset beririsan berarti sama</h3></summary>

  <p><strong>Catatan:</strong> Satu anggota bersama menentukan seluruh koset.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua koset yang beririsan harus sama dengan menggunakan satu anggota yang berada dalam keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>Jika x berada dalam gH dan kH, tuliskan x = gh₁ = kh₂ untuk h₁,h₂ ∈ H. Dengan menggunakan invers dan sifat tertutup H, diperoleh bahwa setiap unsur gH juga berada dalam kH, dan argumen yang sama memberikan inklusi sebaliknya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H ≤ G dan g,k ∈ G, jika gH ∩ kH tidak kosong, maka gH = kH. Jika kedua koset tidak sama, irisan keduanya kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x ∈ gH ∩ kH, lalu tulis x = gh₁ = kh₂ dengan h₁,h₂ ∈ H. Dari persamaan itu, nyatakan g sebagai k dikalikan suatu unsur H, lalu tunjukkan gH ⊆ kH; tukarkan peran g dan k untuk memperoleh inklusi sebaliknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℤ₈ dengan H = {0, 2, 4, 6}, bandingkan koset 1 + H dan 5 + H. Langkah 1: Hitung 1 + H = {1, 3, 5, 7} modulo 8. Langkah 2: Hitung 5 + H = {5, 7, 1, 3} modulo 8. Hasil akhir: Kedua koset sama, yaitu {1, 3, 5, 7}, karena keduanya beririsan. Verifikasi: 1 berada dalam kedua himpunan, dan kedua himpunan memiliki empat unsur yang sama. Latihan: Dalam ℤ₁₀ dengan H = {0, 5}, hitung 2 + H dan 7 + H, lalu tentukan apakah keduanya sama atau saling lepas.</p>

  <h4>Batas Cakupan</h4>
  <p>H tidak perlu normal; satu anggota pada irisan cukup untuk membuktikan kesamaan seluruh koset. Hasil ini bersama cakupan pada subbab A menunjukkan bahwa koset-koset membentuk partisi G.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan subgrup dan invers yang dibahas pada Bab 4 dan subbab A. Kesimpulan bahwa koset yang berbeda saling lepas melengkapi daftar partisi pada subbab E dan mendukung pembuktian teorema Lagrange pada Bab 17. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>C. Relasi ekuivalensi koset</h3></summary>

  <p><strong>Catatan:</strong> Relasi ekuivalensi menjelaskan secara struktural bagaimana koset membentuk partisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat refleksif, simetris, dan transitif untuk relasi g ∼ k jika dan hanya jika g⁻¹k ∈ H tanpa mengasumsikan G komutatif.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat refleksif mengikuti dari e ∈ H, sedangkan sifat simetris mengikuti karena invers dari unsur H juga berada dalam H. Untuk sifat transitif, hasil kali dua unsur H tetap berada dalam H, sehingga tidak diperlukan komutativitas G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H ≤ G, definisikan g ∼ k jika dan hanya jika g⁻¹k ∈ H, untuk g,k ∈ G. Kelas ekuivalensi yang memuat g adalah koset kiri gH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Refleksif: g⁻¹g = e ∈ H. Simetris: jika g⁻¹k ∈ H, maka k⁻¹g = (g⁻¹k)⁻¹ ∈ H. Transitif: jika g⁻¹k ∈ H dan k⁻¹ℓ ∈ H, maka g⁻¹ℓ = (g⁻¹k)(k⁻¹ℓ) ∈ H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℤ₁₀ dengan H = {0, 5}, ambil g = 1, k = 6, dan ℓ = 1. Langkah 1: Hitung k − g = 6 − 1 = 5 ∈ H, sehingga g ∼ k. Langkah 2: Hitung ℓ − k = 1 − 6 ≡ 5 mod 10 ∈ H, sehingga k ∼ ℓ; selain itu, ℓ − g = 1 − 1 = 0 ∈ H. Hasil akhir: g ∼ ℓ, sesuai dengan sifat transitif. Verifikasi: Jumlah dua selisih pertama adalah 5 + 5 = 10 ≡ 0 mod 10, sama dengan ℓ − g modulo 10. Latihan: Dalam ℤ₁₂ dengan H = {0, 4, 8}, tentukan apakah 2 ∼ 6 dan 6 ∼ 10, lalu periksa apakah 2 ∼ 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan subgrup H diperlukan untuk menjamin bahwa relasi tersebut refleksif, simetris, dan transitif. Relasi ekuivalensi ini tidak dengan sendirinya mendefinisikan operasi perkalian pada himpunan kelas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menghubungkan konsep relasi ekuivalensi pada Bab 12 dengan koset pada subbab B dan D. Kelas-kelas ekuivalensinya memberi cara lain untuk melihat partisi G dan menyiapkan pembahasan indeks pada Bab 16. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §0.3.</p>

  </details>

  <details>
  <summary><h3>D. Bijeksi H ke gH</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan ukuran koset dan subgrup perlu dibuktikan melalui bijeksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pemetaan h ↦ gh merupakan bijeksi H → gH dengan invers pemetaan x ↦ g⁻¹x.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan h ↦ gh memiliki domain H dan daerah hasil gH berdasarkan definisi koset. Pemetaan balik x ↦ g⁻¹x mengembalikan setiap unsur gH ke H, dan kedua komposisi menghasilkan identitas pada domain masing-masing.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g ∈ G dan H ≤ G, definisikan L_g : H → gH dengan L_g(h) = gh. Invers pemetaan ini adalah L_g⁻¹ : gH → H dengan L_g⁻¹(x) = g⁻¹x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika x ∈ gH, tuliskan x = gh untuk suatu h ∈ H; maka g⁻¹x = h ∈ H. Periksa L_g⁻¹(L_g(h)) = g⁻¹(gh) = h dan L_g(L_g⁻¹(x)) = g(g⁻¹x) = x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℤ₁₀ dengan H = {0, 5}, ambil g = 3 dan gunakan penjumlahan modulo 10. Langkah 1: Pemetaan h ↦ 3 + h mengirim 0 ke 3 dan 5 ke 8, sehingga 3 + H = {3, 8}. Langkah 2: Pemetaan balik x ↦ x − 3 mengirim 3 ke 0 dan 8 ke 5. Hasil akhir: Pemetaan tersebut merupakan bijeksi antara H dan 3 + H. Verifikasi: Mengurangkan 3 dari hasil penjumlahan 3 mengembalikan 0, sedangkan mengurangkan 3 dari 8 modulo 10 mengembalikan 5. Latihan: Dalam ℤ₁₂ dengan H = {0, 4, 8}, tuliskan bijeksi dari H ke 7 + H dan pemetaan baliknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bijeksi ini berlaku tanpa syarat bahwa G berhingga dan tanpa syarat bahwa H normal. Pemetaan tersebut menjamin kesamaan banyak anggota, tetapi bukan pernyataan bahwa pemetaan itu merupakan homomorfisme grup.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan konsep bijeksi pada Bab 6 untuk membuktikan bahwa setiap koset memiliki banyak anggota yang sama dengan H. Kesamaan ukuran tersebut menjadi bahan utama dalam pembuktian teorema Lagrange pada Bab 17. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>E. Daftar partisi hingga</h3></summary>

  <p><strong>Catatan:</strong> Daftar koset yang lengkap harus memeriksa bahwa tidak ada unsur yang terlewat atau dihitung lebih dari sekali.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat koset H = {0, 4, 8} di ℤ₁₂ serta memastikan bahwa semua unsur tercakup tepat satu kali.</p>

  <h4>Poin bahasan</h4>
  <p>Mulailah dengan memilih wakil yang belum tercakup, lalu hitung kosetnya dan gunakan koset yang berbeda untuk menambahkan unsur baru. Kesamaan ukuran koset, sifat saling lepas, dan kecocokan gabungan dengan seluruh grup memastikan bahwa daftar tersebut merupakan partisi lengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil G = ℤ₁₂ dengan operasi penjumlahan dan H = {0, 4, 8}. Empat koset 0 + H, 1 + H, 2 + H, dan 3 + H merupakan semua koset berbeda dalam G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih wakil terkecil yang belum tercakup, bentuk kosetnya dengan menjumlahkan setiap anggota H modulo 12, kemudian periksa bahwa koset baru tidak beririsan dengan koset sebelumnya dan gabungan akhirnya adalah G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam ℤ₁₂ dengan H = {0, 4, 8}, susun semua koset berbeda. Langkah 1: Hitung 0 + H = {0, 4, 8}, 1 + H = {1, 5, 9}, 2 + H = {2, 6, 10}, dan 3 + H = {3, 7, 11}. Langkah 2: Periksa bahwa keempat himpunan tidak beririsan dan memuat 4 × 3 = 12 unsur. Hasil akhir: Keempat koset tersebut membentuk partisi ℤ₁₂. Verifikasi: Gabungannya adalah {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}, yaitu seluruh ℤ₁₂, dan setiap unsur muncul tepat satu kali. Latihan: Dalam ℤ₁₀ dengan H = {0, 5}, susun semua koset berbeda dan verifikasi bahwa gabungannya adalah ℤ₁₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini menggunakan grup berhingga ℤ₁₂ dan menghitung koset secara langsung. Banyaknya wakil yang dipilih sebelum pemeriksaan bukan dengan sendirinya banyaknya koset berbeda, dan operasi pada himpunan kelas belum dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan hasil cakupan dan ketaksalinglepasan dari subbab A dan B dengan kesamaan ukuran dari subbab D. Partisi yang diperoleh menyiapkan pembahasan indeks pada Bab 16 dan penerapan teorema Lagrange pada Bab 17. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

</details>
<details>
<summary><h2>Bab 16: Indeks dan rantai subgrup</h2></summary>

<p><strong>Catatan:</strong> Jumlah koset merupakan invariant pasangan grup induk dan subgrup.</p>

  <details>
  <summary><h3>A. Indeks subgrup</h3></summary>

  <p><strong>Catatan:</strong> Satu koset dapat mempunyai banyak wakil.</p>

  <p><strong>Brief:</strong> Indeks mencatat banyaknya koset berbeda, bukan banyaknya wakil yang dapat dipakai untuk menuliskan koset. Penghitungan koset perlu membedakan anggota yang sama-sama mewakili satu kelas dari kelas-kelas yang benar-benar berbeda.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh indeks 4 dari empat kelas Z₁₂/H dan menjelaskan mengapa penggantian wakil tidak mengubah indeks.</p>

  <h4>Poin bahasan</h4>
  <p>Indeks subgrup adalah banyaknya koset berbeda dalam grup induk. Karena beberapa unsur dapat mewakili koset yang sama, pencacahan harus menghapus duplikasi wakil. Indeks dan ukuran subgrup adalah dua besaran berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G, [G:H] adalah kardinalitas himpunan koset kiri {gH:g∈G}; indeks tersebut dapat berhingga atau tak berhingga. Jika gH=g′H, kedua wakil itu menunjukkan satu koset yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan koset, bandingkan untuk mengenali kesamaan, lalu hitung kelas yang berbeda. Jangan menghitung banyaknya unsur G sebagai banyaknya koset tanpa memeriksa pengelompokan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: G=Z₁₂ dan H={0,4,8}. Langkah 1: Koset 0+H={0,4,8}, 1+H={1,5,9}, 2+H={2,6,10}, dan 3+H={3,7,11}. Langkah 2: Koset berikutnya berulang, sebab 4+H=0+H dan penambahan 4 tidak menghasilkan kelas baru; diperoleh empat koset berbeda. Hasil akhir: [Z₁₂:H]=4. Verifikasi: Keempat kelas berukuran 3, saling lepas, dan 4×3=12. Latihan: Tentukan [Z₁₀:{0,5}] dengan mendaftarkan semua koset berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus rasio bilangan bulat belum digunakan sebelum kehinggaan dibuktikan. Simbol G/H di sini berarti himpunan koset, bukan grup hasil bagi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 15, subbab C–E. Menyiapkan Bab 17, subbab A, dan pembahasan orbit–stabilizer pada Buku 15. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>B. Koset kiri dan kanan sama banyak</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan banyaknya koset tidak berarti koset-koset yang bersesuaian identik sebagai himpunan.</p>

  <p><strong>Brief:</strong> Pemetaan yang mengambil invers setiap unsur koset kiri menghasilkan koset kanan. Agar pemetaan ini sah, perlu dibuktikan bahwa hasilnya tidak bergantung pada wakil yang dipilih. Pemetaan inversnya menunjukkan bahwa korespondensi tersebut merupakan bijeksi.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan koset kiri dan kanan sama banyak melalui gH↦Hg⁻¹ serta memeriksa bahwa pemetaan itu bebas dari pilihan wakil.</p>

  <h4>Poin bahasan</h4>
  <p>Invers setiap unsur pada koset kiri gH membentuk koset kanan Hg⁻¹. Pembuktian perlu memeriksa kesetaraan koset ketika wakil diganti, bukan hanya menghitung contoh. Setelah itu, pemetaan balik memastikan bahwa banyaknya koset kiri dan kanan sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G, (gH)⁻¹=Hg⁻¹. Jika gH=g′H, maka g′=gh untuk suatu h∈H, sehingga Hg′⁻¹=Hh⁻¹g⁻¹=Hg⁻¹. Dengan demikian, pemetaan dari koset kiri ke koset kanan terdefinisi dengan baik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil koset gH dan petakan ke Hg⁻¹. Buktikan pemetaan bebas wakil, lalu gunakan aturan yang sama untuk memperoleh pemetaan balik dari koset kanan ke koset kiri. Kedua komposisi mengembalikan koset semula.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dalam grup simetri S₃, ambil H={e,(12)} dan g=(13). Langkah 1: Koset kiri gH={(13),(13)(12)}={(13),(123)}. Langkah 2: Invers unsur-unsurnya membentuk Hg⁻¹={(13),(12)(13)}={(13),(132)}, sehingga koset kanan itu memiliki dua unsur. Hasil akhir: Pemetaan invers memasangkan koset kiri tersebut dengan satu koset kanan, dan keseluruhan himpunan koset kiri dan kanan sama banyak. Verifikasi: Mengambil invers lagi dari {(13),(132)} menghasilkan {(13),(123)}, yaitu koset kiri semula. Latihan: Untuk H={e,(12)} di S₃, tentukan koset kiri dan kanan yang diperoleh dari g=(12), lalu periksa hubungan melalui invers.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan banyaknya koset tidak menyatakan bahwa pasangan koset yang bersesuaian identik sebagai himpunan. H tidak perlu normal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 12, subbab D, dan Bab 14, subbab E. Menyiapkan penggunaan indeks tanpa memilih sisi koset; grup hasil bagi tetap dibahas pada Buku 14. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>C. Rantai berhingga K≤H≤G</h3></summary>

  <p><strong>Catatan:</strong> Rumus indeks memerlukan urutan rantai yang benar.</p>

  <p><strong>Brief:</strong> Setiap koset H dapat dipecah menjadi koset-koset K karena K≤H. Jumlah keseluruhan koset K diperoleh dengan menghitung banyaknya koset H lalu banyaknya koset K di dalam setiap koset H. Penguraian ini memberi rumus perkalian indeks.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan [G:K]=[G:H][H:K] pada rantai dengan indeks berhingga dan menghitung indeks 4, 3, dan 12 pada contoh Z₂₄.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan K≤H≤G memastikan setiap koset H dapat dipartisi lebih lanjut menjadi koset K. Banyaknya bagian pada setiap koset H adalah [H:K]. Mengalikan banyaknya koset H di G dengan jumlah bagian tersebut menghasilkan indeks K di G.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika K≤H≤G dan indeks yang dipakai berhingga, maka [G:K]=[G:H][H:K]. Koset K yang terkandung dalam suatu koset H merupakan translasi koset-koset K di dalam H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dahulu K≤H≤G. Hitung [G:H] dan [H:K], lalu kalikan. Pemeriksaan containment mencegah penggunaan rumus dengan rantai yang arahnya keliru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: G=Z₂₄, H=⟨4⟩={0,4,8,12,16,20}, dan K=⟨12⟩={0,12}. Langkah 1: |G|=24, |H|=6, dan |K|=2, sehingga [G:H]=24÷6=4. Langkah 2: [H:K]=6÷2=3 dan [G:K]=24÷2=12. Hasil akhir: [G:K]=[G:H][H:K]=4×3=12. Verifikasi: 4×3=12, sama dengan indeks yang dihitung langsung. Latihan: Dalam Z₃₀, ambil H=⟨5⟩ dan K=⟨15⟩; tentukan [Z₃₀:H], [H:K], dan [Z₃₀:K].</p>

  <h4>Batas Cakupan</h4>
  <p>Rantai containment wajib dipenuhi. Pada contoh, K≤H≤G dan grup induknya Z₂₄ berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 15, subbab B–D, dan Bab 16, subbab A. Menyiapkan perbandingan ukuran pada Bab 16, subbab E, dan pembahasan grup hasil bagi bertingkat pada Buku 14. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>D. Indeks tak berhingga</h3></summary>

  <p><strong>Catatan:</strong> Jangan membagi simbol tak hingga secara informal.</p>

  <p><strong>Brief:</strong> Indeks dapat tak berhingga, tetapi penalaran tentang indeks tak berhingga bukan pembagian bilangan bulat biasa. Untuk subgrup nol dalam grup aditif bilangan bulat, setiap koset hanya berisi satu unsur. Sebaliknya, subgrup 2Z hanya menghasilkan dua kelas koset.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan [Z:{0}] tak berhingga melalui koset singleton sambil membedakannya dari [Z:2Z]=2.</p>

  <h4>Poin bahasan</h4>
  <p>Koset dari subgrup {0} masing-masing sama dengan singleton yang diwakili. Karena terdapat tak berhingga banyak bilangan bulat, terdapat tak berhingga banyak koset berbeda. Subgrup 2Z, sebaliknya, menghasilkan kelas genap dan ganjil saja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam grup aditif Z, g+{0}={g} untuk setiap g∈Z. Untuk subgrup 2Z, dua kosetnya adalah 2Z dan 1+2Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa koset-koset singleton berbeda untuk bilangan bulat yang berbeda. Untuk indeks 2Z, periksa bahwa setiap bilangan bulat genap berada di 2Z dan setiap bilangan ganjil berada di 1+2Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan subgrup {0} dan 2Z dalam Z. Langkah 1: Untuk setiap n∈Z, n+{0}={n}; maka koset 0+{0}, 1+{0}, 2+{0}, dan seterusnya semuanya berbeda. Langkah 2: Untuk 2Z, setiap bilangan bulat genap berada di 2Z dan setiap bilangan ganjil berada di 1+2Z, sehingga hanya ada dua koset. Hasil akhir: [Z:{0}] tak berhingga, sedangkan [Z:2Z]=2. Verifikasi: 0 dan 2 mewakili koset yang sama modulo 2Z, sedangkan 0 dan 1 mewakili dua koset berbeda. Latihan: Tentukan [Z:3Z] dengan menyebutkan semua kelas residu yang berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Z tak berhingga. Simbol ∞ tidak dibagi atau dibatalkan seperti bilangan bulat dalam rumus Lagrange.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 12, subbab F, dan Bab 14, subbab A, serta Bab 16, subbab A. Menyiapkan pembahasan grup berhingga pada Bab 17, subbab A; teori kardinal tak berhingga tidak dibahas di sini. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

  <details>
  <summary><h3>E. Rekonstruksi ukuran dari indeks</h3></summary>

  <p><strong>Catatan:</strong> Data ukuran hanya sah jika subgrup yang dimaksud memang ada.</p>

  <p><strong>Brief:</strong> Jika subgrup dan indeksnya berhingga, setiap koset memiliki ukuran yang sama dengan subgrup. Koset-koset itu saling lepas dan bersama-sama menutupi grup induk. Karena itu, ukuran grup dapat diperoleh dengan mengalikan ukuran subgrup dengan indeksnya.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan |G|=30 dari subgrup berhingga berukuran 6 dan lima koset, dengan menyebutkan alasan keseragaman ukuran dan partisi koset.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap koset berkorespondensi satu-satu dengan subgrup melalui pemetaan translasi. Koset-koset berbeda saling lepas dan menutupi grup induk. Kedua fakta ini membenarkan pengalian jumlah koset dengan ukuran setiap koset.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dengan H berhingga dan [G:H] berhingga, |G|=[G:H]|H|. Notasi |G| menyatakan banyaknya unsur G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan keberadaan H≤G serta kehinggaan ukuran H dan indeksnya. Lalu gunakan |G|=[G:H]|H| untuk menentukan besaran yang belum diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan H≤G, |H|=6, dan [G:H]=5. Langkah 1: Setiap koset H memiliki enam unsur karena translasi memberi bijeksi dari H ke koset tersebut. Langkah 2: Lima koset yang saling lepas menutupi G, sehingga |G|=5×6=30. Hasil akhir: |G|=30. Verifikasi: 30÷6=5, sesuai dengan indeks yang diberikan. Latihan: Jika |H|=4 dan [G:H]=7 untuk H≤G, tentukan |G|.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan H dan data indeks diasumsikan sah. Dua angka tersebut saja tidak membangun grup atau menjamin keberadaan subgrup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 15, subbab B–D, dan Bab 16, subbab A. Menyiapkan teorema pada Bab 17, subbab A; klasifikasi grup berorde 30 tidak dibahas di sini. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

  </details>

</details>



<details>
<summary><h2>Bab 17: Teorema Lagrange dan akibat langsung</h2></summary>

<p><strong>Catatan:</strong> Teorema menghitung partisi, bukan menjamin tersedianya subgrup untuk setiap ukuran pembagi.</p>

  <details>
  <summary><h3>A. Bukti Lagrange</h3></summary>

  <p><strong>Catatan:</strong> Kesimpulan pembagian bergantung pada dua fakta tentang koset: partisi dan kesamaan ukuran.</p>

  <p><strong>Brief:</strong> Bukti Lagrange menggabungkan pemisahan koset dan bijeksi antara subgrup dengan setiap kosetnya. Karena grup berhingga dipartisi menjadi koset-koset yang sama ukuran, ukuran grup merupakan kelipatan ukuran subgrup. Indeks yang dihasilkan adalah bilangan bulat positif.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan teorema Lagrange dengan menggabungkan partisi koset dan kesamaan ukuran, sehingga |H| membagi |G|.</p>

  <h4>Poin bahasan</h4>
  <p>Koset-koset kiri H membentuk partisi G, sehingga setiap unsur G terhitung tepat satu kali. Pemetaan h↦gh merupakan bijeksi dari H ke gH, sehingga semua koset berukuran |H|. Menjumlahkan ukuran seluruh koset menghasilkan rumus Lagrange.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup berhingga G dan H≤G, |G|=[G:H]|H|. Karena [G:H] bilangan bulat positif, |H| membagi |G|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan koset membentuk partisi G dan setiap koset berukuran |H|. Hitung ukuran gabungan koset-koset tersebut, lalu simpulkan keterbagian dari persamaan yang diperoleh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: G=Z₁₂ dan H={0,4,8}. Langkah 1: Koset H adalah {0,4,8}, {1,5,9}, {2,6,10}, dan {3,7,11}; semuanya saling lepas dan menutupi G. Langkah 2: Setiap koset berukuran 3 dan ada 4 koset, sehingga |G|=4×3=12. Hasil akhir: |H|=3 membagi |G|=12. Verifikasi: 12÷3=4, tepat sama dengan indeks [G:H]. Latihan: Untuk H={0,3} di Z₆, tentukan indeksnya dan verifikasi rumus Lagrange.</p>

  <h4>Batas Cakupan</h4>
  <p>G harus berhingga dan H subgrup. Normalitas tidak diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 15, subbab A–D, dan Bab 16, subbab A. Menyiapkan Bab 17, subbab B–D; kebalikan umum teorema tidak dijamin dan dibahas pada Bab 17, subbab E. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Orde unsur membagi orde grup</h3></summary>

  <p><strong>Catatan:</strong> Implikasi pembagian tidak boleh dibalik tanpa syarat tambahan.</p>

  <p><strong>Brief:</strong> Pangkat-pangkat suatu unsur membentuk subgrup siklik. Banyaknya unsur dalam subgrup tersebut sama dengan orde unsur. Teorema Lagrange lalu menyatakan bahwa orde unsur membagi orde grup berhingga.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema Lagrange pada ⟨a⟩ dan menolak kemungkinan adanya unsur berorde 4 dalam grup berorde 15.</p>

  <h4>Poin bahasan</h4>
  <p>Subgrup yang dibangkitkan oleh suatu unsur terdiri atas pangkat-pangkat unsur tersebut. Orde unsur adalah ukuran subgrup siklik yang dibangkitkannya. Teorema Lagrange membatasi orde itu pada pembagi-pembagi orde grup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G berhingga dan a∈G, maka ord(a)=|⟨a⟩| dan ord(a) membagi |G|. Subgrup siklik ⟨a⟩={aᵏ:k∈Z}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali subgrup ⟨a⟩, tentukan bahwa ukurannya sama dengan ord(a), lalu terapkan teorema Lagrange. Jangan menyimpulkan bahwa setiap pembagi |G| pasti menjadi orde suatu unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan |G|=15 dan anggap ada a∈G dengan ord(a)=4. Langkah 1: Teorema Lagrange mengharuskan ord(a) membagi |G|. Langkah 2: 15=3×5, sedangkan 4 tidak membagi 15 karena 15÷4 bukan bilangan bulat. Hasil akhir: G tidak mempunyai unsur berorde 4. Verifikasi: Pembagi positif 15 adalah 1, 3, 5, dan 15; angka 4 tidak termasuk. Latihan: Jika |G|=18, tentukan apakah suatu unsur dapat berorde 5 dan jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran subgrup siklik ditentukan oleh periode terkecil unsur tersebut. Tidak diasumsikan bahwa setiap pembagi |G| terwujud sebagai orde unsur.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 8, subbab C–D, Bab 13, subbab E, dan Bab 17, subbab A. Menyiapkan Bab 17, subbab C, serta penggunaan FPB dalam Buku 13. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Pangkat universal grup berhingga</h3></summary>

  <p><strong>Catatan:</strong> Pangkat ini tidak selalu merupakan orde terkecil.</p>

  <p><strong>Brief:</strong> Orde setiap unsur membagi orde grup berhingga. Karena itu, pangkat grup terhadap unsur mana pun dapat ditulis sebagai kelipatan orde unsur. Setelah pangkat dikelompokkan demikian, hasilnya adalah identitas.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan a^|G|=e untuk setiap a dalam grup berhingga tanpa menganggap |G| sebagai orde terkecil.</p>

  <h4>Poin bahasan</h4>
  <p>Ambil orde d dari unsur a. Teorema Lagrange menyatakan d membagi |G|, sehingga |G|=kd untuk suatu bilangan bulat k. Sifat pangkat unsur kemudian memberi a^|G|=(aᵈ)ᵏ=e.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk G berhingga dan setiap a∈G, a^|G|=e karena ord(a) membagi |G|. Pangkat |G| merupakan pangkat yang berlaku seragam, tetapi belum tentu pangkat positif terkecil yang menghasilkan identitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan d=ord(a), tulis |G|=kd menggunakan teorema Lagrange, lalu gunakan aᵈ=e untuk memperoleh a^|G|=(aᵈ)ᵏ=e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil grup berorde 8 dan unsur a berorde 4. Langkah 1: Karena ord(a)=4 membagi 8, tulis 8=2×4. Langkah 2: a⁸=a^(2×4)=(a⁴)²=e²=e. Hasil akhir: a⁸=e; dalam grup berorde 8, kesimpulan yang sama berlaku untuk setiap unsur. Verifikasi: Orde 4 membagi 8, dan dua blok pangkat a⁴ masing-masing bernilai e. Latihan: Dalam grup berorde 10, jika suatu unsur berorde 5, tunjukkan bahwa pangkat ke-10 unsur itu adalah identitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan ini memakai |G| sebagai bilangan bulat untuk grup berhingga. Pangkat |G| dapat jauh lebih besar daripada ord(a), dan hasil ini tidak menjadi klaim tentang grup tak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 7, subbab D, Bab 8, subbab C, dan Bab 17, subbab B. Menyiapkan pembahasan eksponen pada Buku 16; teorema aritmetika Fermat tidak dibuktikan di sini. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Grup berorde prima</h3></summary>

  <p><strong>Catatan:</strong> Argumen ini tidak mengklasifikasikan grup berorde komposit.</p>

  <p><strong>Brief:</strong> Pada grup berorde prima p, teorema Lagrange membatasi orde subgrup siklik yang dibangkitkan unsur pada 1 atau p. Unsur nonidentitas tidak mungkin berorde 1. Akibatnya, subgrup yang dibangkitkan unsur tersebut memiliki ukuran sama dengan grup.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap unsur nonidentitas dalam grup berorde prima p membangkitkan seluruh grup.</p>

  <h4>Poin bahasan</h4>
  <p>Orde unsur membagi orde grup, sehingga pada grup berorde prima hanya ada dua kemungkinan untuk orde unsur: 1 atau p. Unsur nonidentitas tidak berorde 1. Oleh karena itu, subgrup siklik yang dibangkitkannya berukuran p dan sama dengan grup induk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika |G|=p dengan p prima dan a∈G serta a≠e, maka ord(a)=p dan ⟨a⟩=G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema Lagrange pada ⟨a⟩≤G. Karena pembagi positif p hanya 1 dan p, serta a bukan identitas, orde a harus p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan |G|=7 dan a≠e. Langkah 1: ord(a) membagi 7, sehingga ord(a) hanya mungkin 1 atau 7. Langkah 2: ord(a) tidak sama dengan 1 karena a bukan identitas; jadi ord(a)=7. Hasil akhir: |⟨a⟩|=7=|G|, sehingga ⟨a⟩=G. Verifikasi: Subgrup ⟨a⟩ terkandung dalam G dan memiliki jumlah unsur yang sama, maka tidak ada unsur G yang tertinggal. Latihan: Buktikan bahwa dalam grup berorde 11, setiap unsur selain identitas membangkitkan seluruh grup.</p>

  <h4>Batas Cakupan</h4>
  <p>p harus prima dan G harus berhingga. Hasil ini tidak diperluas ke grup berorde komposit dan bukan kebalikan umum teorema Lagrange.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 5, subbab E, Bab 8, subbab A, dan Bab 17, subbab B. Menyiapkan pembahasan grup siklik pada Buku 13; klasifikasi grup abelian sederhana dibahas pada Buku 16. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

  <details>
  <summary><h3>E. Syarat perlu bukan syarat cukup</h3></summary>

  <p><strong>Catatan:</strong> Jangan menutup celah logis dengan mencontohkan grup siklik saja.</p>

  <p><strong>Brief:</strong> Teorema Lagrange memberikan syarat perlu bagi ukuran subgrup, bukan jaminan bahwa semua pembagi orde grup muncul sebagai ukuran subgrup. Perbedaan antara pernyataan dan kebalikannya harus dinyatakan dengan jelas. Grup A₄ dapat digunakan untuk menguji klaim kebalikan tersebut.</p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kesimpulan keterbagian dari klaim keberadaan subgrup dan mengenali A₄ sebagai contoh untuk menguji kebalikan teorema.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Lagrange menyatakan bahwa ukuran subgrup membagi ukuran grup berhingga. Pernyataan itu tidak menyatakan bahwa setiap pembagi ukuran grup menjadi ukuran suatu subgrup. Untuk membantah kebalikan umum, diperlukan contoh grup beserta pembagi yang tidak diwujudkan sebagai ukuran subgrup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G berhingga dan H≤G, maka |H| membagi |G|. Kebalikan yang tidak dijamin adalah bahwa untuk setiap pembagi positif d dari |G| terdapat H≤G dengan |H|=d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan dahulu implikasi teorema, lalu rumuskan kebalikannya secara terpisah. Periksa apakah teorema menyediakan alasan untuk menyimpulkan keberadaan subgrup; jika tidak, jangan menyatakan kebalikan sebagai akibatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pertimbangkan grup A₄ yang berorde 12 dan kandidat ukuran subgrup 6. Langkah 1: 6 membagi 12 karena 12=2×6, sehingga pembagian ini memenuhi syarat perlu dari teorema Lagrange. Langkah 2: Di A₄ tidak terdapat subgrup berorde 6; pembuktian fakta ini memerlukan teori permutasi dan ditempatkan pada Bab 16, subbab A. Hasil akhir: Keterbagian 6|12 tidak cukup untuk menyimpulkan keberadaan subgrup berorde 6. Verifikasi: Contoh tersebut memenuhi pembagian yang diwajibkan teorema, tetapi tidak memenuhi kesimpulan kebalikannya. Latihan: Jelaskan mengapa dari 4|12 saja belum dapat disimpulkan bahwa suatu grup berorde 12 memiliki subgrup berorde 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini belum menggunakan permutasi dan normalitas. Bukti bahwa A₄ tidak memiliki subgrup berorde 6 ditempatkan pada Bab 16, subbab A.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: Bab 17, subbab A, bagian Rumus &amp; prosedur. Menyiapkan teorema Cauchy pada Buku 16, subbab A, sebagai hasil keberadaan yang berbeda, bukan sebagai pembuktian ulang batas Lagrange. Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 2.</p>

  </details>

</details>



<details>
<summary><h2>Bab 18: Penyelesaian masalah struktur dasar</h2></summary>

<p><strong>Catatan:</strong> Evaluasi akhir meminta sertifikat alasan, bukan hanya jawaban numerik. Setiap kesimpulan perlu didukung oleh pemeriksaan yang sesuai dengan definisi atau teorema yang digunakan.</p>

  <details>
  <summary><h3>A. Mendeteksi invers yang salah urutan</h3></summary>

  <p><strong>Catatan:</strong> Menemukan baris yang salah lebih informatif daripada sekadar menyatakan bahwa hasilnya salah. Perhatikan bahwa urutan faktor penting pada grup yang tidak komutatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan pertukaran faktor yang tidak sah saat menentukan invers hasil kali dan memverifikasi bahwa urutan yang benar ialah (ab)⁻¹ = b⁻¹a⁻¹. Pembaca juga mampu menggunakan contoh konkret untuk membedakan kedua urutan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Kandidat invers harus diuji melalui perkalian dengan unsur asal, bukan hanya berdasarkan kemiripan bentuk. Pada grup yang tidak komutatif, menukar urutan faktor dapat mengubah hasil sehingga langkah tersebut memerlukan alasan tersendiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam grup G, invers unsur a ditulis a⁻¹ dan memenuhi aa⁻¹ = a⁻¹a = e, dengan e sebagai identitas. Untuk semua a,b ∈ G berlaku (ab)⁻¹ = b⁻¹a⁻¹, sebab (ab)(b⁻¹a⁻¹) = e dan (b⁻¹a⁻¹)(ab) = e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji kandidat invers hasil kali ab, kalikan ab dengan kandidat dari kanan dan dari kiri. Gunakan sifat asosiatif dan pembatalan faktor bersebelahan; jangan menukar faktor kecuali komutativitasnya telah dibuktikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil A = [[1,1],[0,1]] dan B = [[1,0],[1,1]] dalam grup matriks yang dapat dibalik. Langkah 1: AB = [[2,1],[1,1]], sedangkan A⁻¹ = [[1,−1],[0,1]] dan B⁻¹ = [[1,0],[−1,1]]. Langkah 2: A⁻¹B⁻¹ = [[2,−1],[−1,1]], tetapi (AB)(A⁻¹B⁻¹) = [[3,−1],[1,0]] ≠ I; sebaliknya B⁻¹A⁻¹ = [[1,−1],[−1,2]]. Hasil akhir: (AB)⁻¹ = B⁻¹A⁻¹, bukan A⁻¹B⁻¹. Verifikasi: (AB)(B⁻¹A⁻¹) = [[1,0],[0,1]] = I. Latihan: Untuk C = [[1,2],[0,1]] dan D = [[1,0],[2,1]], hitung C⁻¹, D⁻¹, dan (CD)⁻¹, lalu uji apakah C⁻¹D⁻¹ merupakan invers CD.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan matriks agar ketidakkomutatifan terlihat secara nyata. Pada grup komutatif, kedua urutan faktor invers dapat sama, sehingga contoh semacam itu tidak dapat menunjukkan kekeliruan pertukaran urutan.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan: Bab 2 tentang operasi grup dan subbab D tentang peran urutan dalam perkalian. Pembahasan ini menyiapkan kecermatan dalam komposisi pada materi lanjutan, bukan mengulang bukti invers sebagai tujuan baru. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.1.</p>

  </details>

  <details>
  <summary><h3>B. Menyaring data subgrup</h3></summary>

  <p><strong>Catatan:</strong> Data yang terbukti mustahil berbeda dari data yang belum terbukti dapat diwujudkan. Teorema Lagrange dapat menolak kemungkinan tertentu tanpa harus mencari unsur pembangkit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim bahwa grup berorde 18 mempunyai subgrup berorde 4 dengan menggunakan Teorema Lagrange. Pembaca juga mampu menjelaskan mengapa pembagian orde merupakan syarat perlu, bukan syarat cukup.</p>

  <h4>Poin bahasan</h4>
  <p>Mulailah dengan memastikan bahwa grup berhingga dan objek yang diperiksa memang dinyatakan sebagai subgrup. Setelah itu, uji apakah orde subgrup membagi orde grup dan bedakan hasil yang mustahil dari kemungkinan yang masih memerlukan pembuktian keberadaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup berhingga G dan subgrup H ≤ G, Teorema Lagrange menyatakan |H| membagi |G|. Notasi |G| menyatakan banyaknya unsur dalam G, sedangkan H ≤ G menyatakan bahwa H merupakan subgrup G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa G berhingga dan H ≤ G, lalu hitung apakah |G| = k|H| untuk suatu bilangan bulat positif k. Jika tidak ada k demikian, klaim tersebut mustahil menurut Teorema Lagrange; jika ada, keberadaan H belum otomatis terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji klaim adanya subgrup H berorde 4 dalam grup G berorde 18. Langkah 1: Bagi 18 dengan 4 dan peroleh 18 = 4 × 4 + 2. Langkah 2: Karena sisanya 2, tidak ada bilangan bulat k yang memenuhi 18 = 4k. Hasil akhir: Klaim tersebut mustahil menurut Teorema Lagrange. Verifikasi: Jika H ada, koset-koset H akan membagi G menjadi blok-blok berisi 4 unsur, sehingga 18 harus habis dibagi 4, padahal tidak. Latihan: Untuk grup berorde 30, tentukan apakah Teorema Lagrange menolak kemungkinan subgrup berorde 8, dan jelaskan hasil pembagian yang mendasari jawabanmu.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Lagrange memberikan syarat perlu bagi orde subgrup, bukan jaminan bahwa setiap pembagi |G| merupakan orde suatu subgrup. Karena itu, orde yang membagi |G| masih perlu ditangani dengan argumen tambahan untuk membuktikan keberadaan subgrup.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan: Bab 17 tentang koset dan indeks, yang menyediakan dasar bagi Teorema Lagrange. Penyaringan ini menyiapkan pembahasan teorema Sylow pada materi lanjutan tanpa menggunakan teorema tersebut lebih awal. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §6.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 7.</p>

  </details>

  <details>
  <summary><h3>C. Sertifikat subgrup dari selisih</h3></summary>

  <p><strong>Catatan:</strong> Satu unsur yang hilang dapat merusak sifat tertutup. Pemeriksaan menggunakan selisih memberi sertifikat langsung bagi subgrup dalam grup aditif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa {0,3,6,9} merupakan subgrup ℤ₁₂ dengan uji selisih. Pembaca juga mampu menunjukkan secara eksplisit mengapa {0,3,6} bukan subgrup.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam grup aditif, himpunan tak kosong merupakan subgrup jika tertutup terhadap selisih. Pembaca memeriksa bentuk umum selisih untuk membuktikan penutupan, lalu menggunakan satu pasangan unsur untuk menggugurkan kandidat yang tidak lengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ℤ₁₂ adalah grup bilangan bulat modulo 12 dengan operasi penjumlahan. Untuk H ⊆ ℤ₁₂ yang tak kosong, kriteria subgrup menyatakan bahwa H ≤ ℤ₁₂ jika dan hanya jika x − y ∈ H untuk setiap x,y ∈ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan bahwa H tidak kosong, kemudian ambil sembarang x,y ∈ H dan buktikan x − y ∈ H. Untuk membuktikan suatu kandidat gagal, cukup temukan x,y di dalamnya dengan x − y tidak termasuk kandidat tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Uji H = {0,3,6,9} dalam ℤ₁₂ dan kandidat K = {0,3,6}. Langkah 1: H tidak kosong, dan setiap unsurnya berbentuk 3i modulo 12; selisih 3i − 3j = 3(i − j) modulo 12 tetap berada dalam {0,3,6,9}. Langkah 2: Untuk K, pilih x = 0 dan y = 3; maka x − y = −3 ≡ 9 (mod 12), sedangkan 9 ∉ K. Hasil akhir: H adalah subgrup ℤ₁₂, sedangkan K bukan subgrup ℤ₁₂. Verifikasi: Selisih 9 − 6 = 3 berada di H, dan saksi 0 − 3 ≡ 9 tidak berada di K. Latihan: Tentukan apakah {0,4,8} merupakan subgrup ℤ₁₂ dengan menggunakan uji selisih, lalu berikan pemeriksaan yang mendukung kesimpulanmu.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria selisih yang digunakan berlaku untuk grup aditif dan himpunan tak kosong. Saksi 0 − 3 ≡ 9 (mod 12) menggugurkan K karena hasil tersebut tidak termasuk K.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan: Bab 9 tentang operasi pada grup aditif dan subbab B tentang penyaringan orde dengan Teorema Lagrange. Uji selisih ini menyiapkan pemeriksaan kernel pada materi lanjutan, tetapi tidak mengklasifikasikan seluruh subgrup ℤ₁₂. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan subgrup bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Argumen kontradiksi dengan unsur dari masing-masing subgrup menjelaskan mengapa gabungan subgrup umumnya tidak tertutup. Syarat keterkandungan memberikan tepat keadaan ketika gabungan itu tetap subgrup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa H ∪ K merupakan subgrup jika dan hanya jika H ⊆ K atau K ⊆ H. Pembaca mampu menggunakan unsur silang untuk menunjukkan kegagalan penutupan ketika kedua subgrup tidak saling terkandung.</p>

  <h4>Poin bahasan</h4>
  <p>Jika kedua subgrup tidak saling terkandung, pilih unsur h ∈ H yang tidak berada di K dan unsur k ∈ K yang tidak berada di H. Penutupan terhadap selisih menunjukkan bahwa h − k tidak dapat berada di gabungan, sehingga gabungan bukan subgrup; sebaliknya, keterkandungan membuat gabungan sama dengan subgrup yang lebih besar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H,K ≤ G, gabungan H ∪ K merupakan himpunan unsur yang berada di H atau K. Berlaku H ∪ K ≤ G jika dan hanya jika H ⊆ K atau K ⊆ H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah langsung, andaikan kedua subgrup tidak saling terkandung, lalu pilih h ∈ H\K dan k ∈ K\H. Jika H ∪ K subgrup, h − k harus berada di H atau K; masing-masing kemungkinan mengakibatkan k ∈ H atau h ∈ K, suatu kontradiksi. Untuk arah sebaliknya, jika salah satu subgrup terkandung dalam yang lain, gabungannya sama dengan subgrup yang memuat keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bandingkan 2ℤ dan 3ℤ di dalam grup aditif ℤ. Langkah 1: 2 ∈ 2ℤ dan 2 ∉ 3ℤ, sedangkan 3 ∈ 3ℤ dan 3 ∉ 2ℤ, sehingga kedua subgrup tidak saling terkandung. Langkah 2: 2 − 3 = −1 tidak berada di 2ℤ ∪ 3ℤ karena −1 bukan kelipatan 2 maupun kelipatan 3. Hasil akhir: 2ℤ ∪ 3ℤ bukan subgrup ℤ. Verifikasi: −1 ∉ 2ℤ dan −1 ∉ 3ℤ, sehingga gabungan tidak tertutup terhadap selisih. Latihan: Tentukan apakah 4ℤ ∪ 8ℤ merupakan subgrup ℤ dan buktikan jawabanmu dengan memeriksa keterkandungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan ini berlaku ketika H dan K masing-masing sudah merupakan subgrup dari grup yang sama. Hasilnya tidak menyatakan aturan umum untuk gabungan sembarang himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan: Bab 12 tentang subgrup dan subbab C tentang pemeriksaan penutupan. Hasil ini membedakan gabungan dari subgrup yang dibangkitkan dan menyiapkan pembahasan kisi subgrup pada materi lanjutan. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §3.2; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.1.</p>

  </details>

  <details>
  <summary><h3>E. Rangkai aksioma sampai indeks</h3></summary>

  <p><strong>Catatan:</strong> Urutan pembuktian mencegah penggunaan kesimpulan sebagai asumsi. Mulailah dari operasi grup, buktikan syarat subgrup, lalu tentukan koset dan indeks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rangkaian alasan dari operasi hingga indeks untuk H = {0,4,8} di dalam G = ℤ₁₂. Pembaca juga mampu memberikan sertifikat bahwa setiap tahap mengikuti tahap sebelumnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan dimulai dari grup induk dan penutupan himpunan terhadap selisih untuk memastikan bahwa H adalah subgrup. Selanjutnya, koset-koset H ditentukan secara eksplisit, dibandingkan untuk memastikan bahwa semuanya membentuk partisi, dan dihitung untuk memperoleh indeks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada grup aditif G = ℤ₁₂, koset a + H adalah himpunan {a + h : h ∈ H}. Indeks [G:H] adalah banyaknya koset berbeda H di G; dalam contoh ini terdapat empat koset, masing-masing berisi tiga unsur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dahulu bahwa operasi pada G memenuhi aksioma grup dan H adalah subgrup. Kemudian tentukan koset-koset berbeda, periksa bahwa koset tersebut saling lepas dan mencakup G, lalu gunakan banyaknya koset untuk menghitung [G:H].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ambil G = ℤ₁₂ dan H = {0,4,8}. Langkah 1: H tidak kosong dan selisih dua kelipatan 4 modulo 12 tetap salah satu dari 0, 4, atau 8, sehingga H ≤ G; koset-koset berbeda ialah 0 + H = {0,4,8}, 1 + H = {1,5,9}, 2 + H = {2,6,10}, dan 3 + H = {3,7,11}. Langkah 2: Keempat koset itu saling lepas, mencakup seluruh ℤ₁₂, dan masing-masing berisi 3 unsur, sehingga [G:H] = 4. Hasil akhir: H merupakan subgrup ℤ₁₂ dan indeksnya adalah 4. Verifikasi: 4 koset × 3 unsur per koset = 12 unsur, tepat sama dengan |G|. Latihan: Untuk K = {0,3,6,9} di ℤ₁₂, tentukan koset-koset berbeda dan hitung [ℤ₁₂:K] dengan memeriksa ukuran serta partisi yang terbentuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen menggunakan operasi aditif, pemeriksaan subgrup, dan koset dalam grup berhingga. Pembuktian tidak menggunakan normalitas, homomorfisme, aksi grup, atau teorema Sylow sebagai jalan pintas.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan: Bab 12 tentang subgrup, Bab 15 tentang koset, dan Bab 17 tentang indeks serta Teorema Lagrange. Rangkaian ini mengevaluasi sertifikat alasan dari fondasi hingga indeks, bukan memperkenalkan teorema baru. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §6.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 7.</p>

  </details>

</details>
