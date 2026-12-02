<h1>Pengantar Teori Grup: Aksioma, Subgrup, dan Teorema Lagrange</h1>

<h2>Daftar Bab Buku 12</h2>

<details>
<summary><h2>Bab 1: Operasi biner dan himpunan yang menyertainya</h2></summary>

<p><strong>Catatan:</strong> Objek dan domain operasi harus ditetapkan sebelum hukum aljabarnya diperiksa.</p>

  <details>
  <summary><h3>A. Domain dan kodomain operasi</h3></summary>

  <p><strong>Catatan:</strong> Ketertutupan bukan konsekuensi otomatis notasi operasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak penjumlahan sebagai operasi pada bilangan ganjil dengan menunjukkan pasangan yang hasilnya keluar domain.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih himpunan masukan dan keluaran; • Membedakan operasi total dari aturan parsial; • Menemukan saksi kegagalan ketertutupan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan G, operasi biner total ialah fungsi *:G×G→G: setiap pasangan (a,b)∈G×G mempunyai tepat satu hasil dalam G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan domain, hitung hasil pasangan, cari hasil di luar G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan penjumlahan pada Z dan pada bilangan ganjil.</p>

  <h4>Batas Cakupan</h4>
  <p>G ditetapkan lebih dahulu; belum mengasumsikan asosiativitas, identitas atau invers.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: fungsi total dan keanggotaan himpunan. Hasil dipakai B12-02A Rumus &amp; prosedur serta B12-05A untuk gerbang pertama verifikasi grup; teori semigrup tetap Buku 28. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Operasi aditif dan multiplikatif</h3></summary>

  <p><strong>Catatan:</strong> Satu himpunan dapat membawa operasi berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan identitas dan invers untuk operasi tambah serta kali tanpa menyamakan −a dengan a⁻¹.</p>

  <h4>Poin bahasan</h4>
  <p>• Menerjemahkan lambang operasi; • Memilih unsur netral yang sesuai; • Membandingkan invers aditif dan multiplikatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam notasi aditif a+b adalah hasil operasi dan 0 identitasnya bila ada; dalam notasi multiplikatif ab dan e dipakai. Invers ditentukan relatif operasi, untuk setiap a yang dapat dibalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kamus simbol identitas dan invers tanpa menukar operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z, invers aditif 3 ialah −3; pada Q* invers perkaliannya 1/3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kamus notasi tidak membuktikan suatu domain grup; invers perkalian hanya untuk unsur yang mempunyai invers.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A Definisi &amp; notasi tentang operasi yang dipilih. Menyiapkan B12-03C dan B12-04A; tidak mengulang aritmetika bilangan sebagai teori baru. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Kesamaan operasi dan kesamaan objek</h3></summary>

  <p><strong>Catatan:</strong> Nama domain saja belum menentukan struktur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua hambatan berbeda pada (Z,×) yang tidak muncul pada (Z,+), yakni invers dan unsur nol.</p>

  <h4>Poin bahasan</h4>
  <p>• Memasangkan domain dengan aturan; • Menguji perubahan operasi pada domain tetap; • Menghubungkan hukum dengan pasangan struktur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur satu operasi ditulis (G,*), bukan G saja; untuk setiap a,b∈G hasil a*b ditentukan oleh operasi yang dinyatakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hukum operasi pada himpunan yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Z dengan tambah dan Z dengan kali tidak mempunyai status grup sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan memakai Z; belum mengklasifikasi semua operasi yang mungkin pada Z.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A dan B12-01B Definisi &amp; notasi. Hasil dipakai B12-05A dan B12-05C ketika menilai aksioma; struktur dua operasi milik Buku 17. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Operasi yang tidak total</h3></summary>

  <p><strong>Catatan:</strong> Kegagalan domain mendahului pemeriksaan aksioma.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kegagalan pembagian pada pasangan berpenyebut nol dari kegagalan menghasilkan integer.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji penyebut nol; • Memeriksa hasil di domain; • Membedakan tak terdefinisi dari keluar himpunan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pembagian a/b pada pasangan integer memerlukan b≠0; operasi total pada Z seharusnya terdefinisi dan bernilai dalam Z untuk semua a,b∈Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pasangan dengan b=0 dan pasangan hasil noninteger.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pembagian pada Z bukan operasi biner total?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian diuji sebagai kandidat, bukan diasumsikan operasi total; 1/2∉Z dan 1/0 tak terdefinisi merupakan dua hambatan terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A Definisi &amp; notasi. Menyiapkan penolakan kandidat grup B12-05C; tidak mengembangkan teori fungsi parsial. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Tabel operasi hingga</h3></summary>

  <p><strong>Catatan:</strong> Ukuran hingga memungkinkan pemeriksaan menyeluruh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketertutupan tambah modulo 3 dengan mencakup kesembilan pasangan masukan, bukan sampel.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghasilkan seluruh pasangan berurutan; • Mengelompokkan hasil sebagai residu; • Membuktikan daftar pemeriksaan lengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk set finite G={g1,…,gn}, data operasi mencatat nilai gi*gj bagi semua 1≤i,j≤n; posisi masukan berurutan tidak boleh ditukar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan entri menjadi persamaan dan cek semua pasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis penjumlahan modulo 3 sebagai senarai pasangan, bukan tabel naskah.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh memakai tiga kelas residu dan sembilan pasangan; enumerasi finite tidak menjadi bukti untuk domain infinite.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A totalitas fungsi. Menyiapkan B12-02E pemeriksaan hukum pada set finite dan B12-09C; teori kongruensi tetap prasyarat Teori Bilangan. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Asosiativitas dan urutan pengelompokan</h2></summary>

<p><strong>Catatan:</strong> Mengelompokkan ulang berbeda dari menukar faktor.</p>

  <details>
  <summary><h3>A. Tiga unsur dalam hukum asosiatif</h3></summary>

  <p><strong>Catatan:</strong> Satu triple gagal cukup menggugurkan hukum universal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggugurkan asosiativitas pengurangan pada Z melalui triple (5,2,1), dengan menghitung dua pengelompokan.</p>

  <h4>Poin bahasan</h4>
  <p>• Menetapkan triple yang sama; • Menghitung kedua penempatan kurung; • Menarik penolakan hukum universal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi * pada G asosiatif iff untuk semua a,b,c∈G berlaku (a*b)*c=a*(b*c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua pengelompokan pada triple yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengurangan pada Z gagal untuk (5,2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi harus total pada G; satu triple yang gagal cukup untuk penolakan, tetapi satu triple berhasil tidak membuktikan hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A Definisi &amp; notasi. Hasil dipakai B12-02D dan B12-05A; pembuktian tidak boleh bertumpu pada contoh saja. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Asosiatif tanpa komutatif</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan hasil pengelompokan tidak menukar urutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan asosiativitas perkalian matriks sambil memperlihatkan AB≠BA pada dua matriks shear.</p>

  <h4>Poin bahasan</h4>
  <p>• Mewarisi hukum perkalian matriks; • Membandingkan pertukaran faktor; • Mengisolasi dua sifat independen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua matriks persegi A,B,C berukuran sama, (AB)C=A(BC); komutatif berarti AB=BA untuk semua pasangan, bukan untuk satu triple.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan asosiativitas matriks lalu cari A,B dengan AB≠BA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,1;0,1], B=[1,0;1,1] memberi AB=[2,1;1,1] dan BA=[1,1;1,2]; entri (1,1) berbeda (2≠1), jadi AB≠BA. Latihan: hitung (AB)⁻¹ sebagai B⁻¹A⁻¹ dan periksa hasilnya [1,−1;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks atas Q berukuran tetap; asosiativitas matriks dirujuk Buku 08, bukan dibuktikan ulang dari algoritma entri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02A kuantor triple dan Buku 08 perkalian matriks. Menyiapkan B12-11D sebagai saksi nonabelian; bukan representasi grup. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Komutatif tanpa asosiatif</h3></summary>

  <p><strong>Catatan:</strong> Hukum simetri pasangan tidak mengendalikan triple.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rata-rata a*b=(a+b)/2 simetris tetapi gagal asosiatif pada (0,0,4).</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji pertukaran dua masukan; • Menghitung triple pembeda; • Menolak implikasi komutatif ke asosiatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Q, a*b=(a+b)/2 untuk semua a,b; komutativitas menuntut a*b=b*a, sedangkan asosiativitas melibatkan semua triple.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung kedua pengelompokan pada tripel yang sama (unsurnya boleh berulang) → bandingkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada a*b=(a+b)/2: (0*0)*4=0*4=2, sedangkan 0*(0*4)=0*2=1; karena 2≠1, operasi tidak asosiatif walau komutatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain Q menjamin hasil tetap rasional; contoh ini bukan grup dan tidak dipakai untuk menyimpulkan aksioma lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A dan B12-02A. Menyiapkan B12-05D pemisahan hukum abelian dari hukum grup; semigrup tidak dikembangkan. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Produk panjang</h3></summary>

  <p><strong>Catatan:</strong> Notasi ringkas membutuhkan alasan pengelompokan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa seluruh pengelompokan empat faktor memberi hasil sama tanpa menukar satu pun posisi faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• Memisahkan urutan dari kurung; • Menyusun langkah induksi; • Menormalisasi produk berhingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operasi asosiatif pada G dan a1,…,an∈G dengan n≥1, produk a1…an mempunyai nilai bebas pengelompokan, dengan urutan indeks tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan induksi dari asosiativitas untuk menghubungkan pengelompokan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan lima pengelompokan empat faktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya produk berhingga; belum memberi makna produk infinite atau menganggap faktor commute.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02A Rumus &amp; prosedur. Menyiapkan B12-04E dan B12-07A; bukan izin merotasi kata nonkomutatif. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Asosiativitas pada domain terbatas</h3></summary>

  <p><strong>Catatan:</strong> Pola konseptual lebih kuat daripada sampel acak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan asosiativitas min pada {0,1,2} dengan mereduksi kedua sisi ke minimum tiga unsur.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengidentifikasi minimum bersama; • Menghindari kesimpulan dari sampel; • Membandingkan bukti struktural dan enumerasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a,b,c dalam set berurut total, min(min(a,b),c)=min(a,min(b,c)), masing-masing minimum dari {a,b,c}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi kedua pengelompokan ke minimum tiga unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan min asosiatif tanpa memeriksa hanya satu contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Set {0,1,2} digunakan untuk contoh finite; tidak mengklaim operasi min mempunyai invers atau merupakan grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01E pemeriksaan finite dan B12-02A kuantor universal. Menyiapkan B12-05A; order theory umum tetap Buku 33. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Identitas dan keberadaannya</h2></summary>

<p><strong>Catatan:</strong> Identitas mempunyai dua syarat sisi yang tidak boleh tertukar.</p>

  <details>
  <summary><h3>A. Identitas kiri dan kanan</h3></summary>

  <p><strong>Catatan:</strong> Identitas satu sisi belum identitas grup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa operasi xy=x pada dua unsur mempunyai identitas kanan tetapi tidak mempunyai identitas dua sisi.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji persamaan dari kiri; • Menguji persamaan dari kanan; • Menyusun kegagalan syarat ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>e∈G identitas kiri iff untuk semua a∈G, ea=a; identitas kanan iff untuk semua a∈G, ae=a. Identitas dua sisi memenuhi keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua persamaan untuk setiap unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada operasi xy=x di {a,b}, setiap unsur identitas kanan tetapi tidak kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>G mempunyai setidaknya dua unsur pada tandingan xy=x; tidak menganggap identitas satu sisi sudah identitas grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A dan B12-02A tentang operasi/hukum. Menyiapkan B12-03B dan B12-05A; contoh bukan pembahasan semigrup lengkap. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Identitas unik</h3></summary>

  <p><strong>Catatan:</strong> Keunikan adalah akibat definisi, bukan asumsi tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua identitas dua sisi e,f harus sama hanya dengan mengevaluasi ef.</p>

  <h4>Poin bahasan</h4>
  <p>• Memakai sifat kiri salah satu kandidat; • Memakai sifat kanan kandidat lain; • Menggabungkan dua evaluasi produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi e,f∈G yang masing-masing identitas dua sisi untuk operasi yang sama, ef=f dan ef=e, sehingga e=f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ef memakai kedua sifat identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa tidak ada dua nol aditif berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan invers atau komutativitas; keberadaan dua kandidat diasumsikan hanya untuk membuktikan keunikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03A Definisi &amp; notasi. Hasil dipakai B12-04B dan B12-05E; identitas dari dua operasi berbeda tidak dibandingkan. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Identitas dalam notasi aditif</h3></summary>

  <p><strong>Catatan:</strong> Simbol identitas mengikuti operasi yang dipilih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kelas 0 sebagai identitas tambah modulo 5 dan membedakannya dari identitas kali.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengganti e dengan notasi aditif; • Menguji dua sisi penjumlahan; • Menolak pemilihan netral berdasar simbol saja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam operasi aditif pada G, 0∈G menyatakan unsur dengan 0+a=a+0=a untuk semua a∈G, bila unsur tersebut ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan simbol nol dari nilai representatif operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Identitas tambah modulo 5 ialah kelas 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh adalah penjumlahan kelas residu; 0 sebagai lambang tidak berarti setiap struktur mempunyai operasi bilangan biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01B kamus notasi dan B12-03A. Menyiapkan B12-09C; tidak mengulang pembuktian kongruensi. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Identitas dalam perkalian matriks</h3></summary>

  <p><strong>Catatan:</strong> Ukuran matriks harus cocok di kedua sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi I2A=AI2=A pada A=[2,1;0,3] serta menyatakan syarat ukuran yang diperlukan.</p>

  <h4>Poin bahasan</h4>
  <p>• Menetapkan ukuran persegi; • Menghitung dua produk; • Menghubungkan identitas matriks dengan definisi umum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I_n mempunyai entri 1 pada diagonal dan 0 di luarnya; bagi setiap A∈M_n(Q), I_nA=AI_n=A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan dengan matriks umum berukuran tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa I2 pada A=[2,1;0,3].</p>

  <h4>Batas Cakupan</h4>
  <p>n positif dan ukuran kedua faktor cocok; matriks identitas persegi tidak dipakai sebagai netral untuk domain ukuran campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03A dan Buku 08 operasi matriks. Menyiapkan B12-11B–C; tidak memperkenalkan teori representasi. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Domain tanpa identitas</h3></summary>

  <p><strong>Catatan:</strong> Identitas di himpunan lebih besar tidak otomatis tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak adanya identitas tambah dalam bilangan positif karena kandidat nol tidak berada pada domain.</p>

  <h4>Poin bahasan</h4>
  <p>• Menentukan kandidat dari persamaan; • Memeriksa keanggotaan kandidat; • Membandingkan positif dan nonnegatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas tambah e pada S harus merupakan anggota S dan memenuhi e+a=a+e=a untuk semua a∈S; pada integer kandidatnya e=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari kandidat lalu tunjukkan kandidat tidak berada di domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan bilangan positif dan bilangan nonnegatif.</p>

  <h4>Batas Cakupan</h4>
  <p>S=Z positif untuk penolakan, N0 untuk perbandingan; tidak memakai invers sebagai alasan kegagalan pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A keanggotaan domain dan B12-03A. Menyiapkan B12-05B tentang monoid yang belum grup; tidak mengembangkan teori monoid. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Invers dan pembalikan urutan</h2></summary>

<p><strong>Catatan:</strong> Invers dua sisi memungkinkan operasi dibatalkan secara sah.</p>

  <details>
  <summary><h3>A. Invers dua sisi</h3></summary>

  <p><strong>Catatan:</strong> Invers harus menjadi unsur domain yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa dua persamaan invers serta memastikan kandidat invers tetap berada di domain.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji hasil kali kiri; • Menguji hasil kali kanan; • Memeriksa keanggotaan kandidat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan identitas e pada G, b∈G adalah invers dua sisi a∈G iff ab=ba=e; bila unik ditulis a⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua produk dan keanggotaan kandidat di G.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tambah Z, uji a+(−a)=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi asosiatif dan identitas dua sisi tersedia; belum menyimpulkan semua unsur memiliki invers.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03A–B dan B12-02A. Menyiapkan B12-04B serta verifikasi grup B12-05A. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Keunikan invers</h3></summary>

  <p><strong>Catatan:</strong> Posisi faktor penting bahkan pada bukti pendek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua invers b,c dari a harus sama melalui b=b(ac)=(ba)c=c.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih dua kandidat untuk unsur sama; • Mengelompokkan ulang tiga faktor; • Memakai identitas tanpa commute.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a,b,c∈G dengan ab=ba=ac=ca=e dan operasi asosiatif, b dan c adalah invers dari a dan harus sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua invers dan gunakan asosiativitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan bukti tanpa menganggap grup komutatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas dua sisi dan asosiativitas diperlukan; tidak menukar b dengan a atau c.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02A dan B12-03B. Menyiapkan B12-04C–D; pembuktian tidak menggunakan keunikan sebagai asumsi. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Invers dari invers</h3></summary>

  <p><strong>Catatan:</strong> Keunikan menghindari perhitungan tak perlu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan (a⁻¹)⁻¹=a dengan membuktikan a memenuhi kedua persamaan kandidat invers.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengubah unsur acuan ke inversnya; • Memakai dua persamaan yang tersedia; • Menutup argumen dengan keunikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam grup G, untuk semua a∈G terdapat invers a⁻¹; a adalah invers a⁻¹ karena a⁻¹a=aa⁻¹=e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan a memenuhi dua persamaan invers a⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada 2 dalam Q*.</p>

  <h4>Batas Cakupan</h4>
  <p>G grup; kesimpulan tidak otomatis berlaku untuk kandidat invers satu sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A dan B12-04B. Menyiapkan eksponen negatif B12-07B; tidak menghitung ulang invers rasional sebagai teori baru. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Invers produk dua faktor</h3></summary>

  <p><strong>Catatan:</strong> Perkalian invers dalam urutan lama umumnya salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (ab)⁻¹=b⁻¹a⁻¹ dengan memeriksa kedua produk dan menolak urutan lama pada matriks shear.</p>

  <h4>Poin bahasan</h4>
  <p>• Menyusun kandidat urutan balik; • Membatalkan faktor berdekatan; • Menyediakan tandingan urutan salah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a,b dalam grup G, invers ab adalah unsur b⁻¹a⁻¹; kuantor ini tidak mengasumsikan ab=ba.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan ab dengan kandidat pada kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan matriks A,B dari Bab 2 untuk memeriksa urutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Asosiativitas dan invers dua sisi dipakai; urutan a⁻¹b⁻¹ hanya dapat dibenarkan dengan syarat tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A–B dan B12-02B. Menyiapkan B12-04E serta persamaan dua sisi B12-06E. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Invers produk panjang</h3></summary>

  <p><strong>Catatan:</strong> Kebiasaan komutatif harus dihentikan sejak awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan invers abc sebagai c⁻¹b⁻¹a⁻¹ dan memperluasnya melalui induksi pada panjang kata.</p>

  <h4>Poin bahasan</h4>
  <p>• Memperluas kasus dua faktor; • Menentukan langkah induksi; • Mempertahankan urutan nonkomutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n≥1 dan a1,…,an∈G grup, (a1…an)⁻¹=an⁻¹…a1⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induksi atas jumlah faktor dan periksa produk identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari invers abc tanpa menukar faktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya kata berhingga; tidak menggunakan sifat abelian atau menyamakan pembalikan urutan dengan komutasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02D dan B12-04D. Menyiapkan B12-07E serta invers permutasi di Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aksioma grup dan tandingan dekat</h2></summary>

<p><strong>Catatan:</strong> Aksioma adalah paket; masing-masing hambatan mempunyai saksi sendiri.</p>

  <details>
  <summary><h3>A. Definisi grup lengkap</h3></summary>

  <p><strong>Catatan:</strong> Contoh lengkap tidak cukup hanya menyebut sifat yang benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan sertifikat (Z,+) sebagai grup dengan memeriksa operasi total, asosiativitas, identitas dan invers secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>• Menetapkan domain operasi; • Menguji ketiga aksioma grup; • Menuliskan alasan untuk setiap gerbang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup ialah set nonempty G dengan operasi total asosiatif, e∈G sehingga ea=ae=a untuk semua a, dan untuk setiap a∈G ada b∈G dengan ab=ba=e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa operasi total lalu tiga aksioma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan (Z,+) grup dan sebutkan invers umum.</p>

  <h4>Batas Cakupan</h4>
  <p>Keempat unsur verifikasi wajib; komutativitas belum disyaratkan dan contoh tidak menggantikan bukti universal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A, B12-02A, B12-03A dan B12-04A. Menyiapkan B12-06A; semigrup Buku 28 hanya menjadi pembanding batas. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Monoid cancellative tanpa invers</h3></summary>

  <p><strong>Catatan:</strong> Pembatalan lebih lemah daripada keberadaan invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan pembatalan tambah di N0 tetap tidak menyediakan solusi 1+x=0 dalam domain.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa identitas yang tersedia; • Menemukan unsur tanpa invers; • Menolak pembatalan sebagai syarat cukup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N0={0,1,2,…}; untuk semua a,b,c∈N0, a+b=a+c mengimplikasikan b=c, tetapi invers aditif a harus memenuhi a+x=0 dengan x∈N0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari solusi 1+x=0 di domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa pembatalan pada N0 tidak membuatnya grup.</p>

  <h4>Batas Cakupan</h4>
  <p>N0 dengan tambah saja; monoid cancellative disebut sebagai tandingan, bukan diklasifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03E dan B12-05A. Menyiapkan B12-06A–B dengan membedakan akibat grup dari kriteria cukup; teori monoid milik Buku 28. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Unsur nol dalam perkalian</h3></summary>

  <p><strong>Catatan:</strong> Menghapus unsur bermasalah dapat mengubah status struktur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak 0 sebagai unsur yang dapat dibalik dalam perkalian R dan menjelaskan alasan beralih ke R*.</p>

  <h4>Poin bahasan</h4>
  <p>• Memakai sifat penyerap nol; • Menguji persamaan invers nol; • Mengubah domain secara eksplisit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R*=R\{0}; untuk setiap x∈R berlaku 0x=0, sehingga tidak ada x dengan 0x=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan R dan R* dengan perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa 0 tidak memiliki invers multiplikatif?</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi perkalian real dengan identitas 1; menghapus 0 belum merupakan bukti semua aksioma tanpa pemeriksaan lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01D dan B12-04A. Menyiapkan B12-10A unit; teori gelanggang tetap Buku 17. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Grup abelian</h3></summary>

  <p><strong>Catatan:</strong> Abelian bukan bagian definisi grup umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kewajiban aksioma grup dari tambahan ab=ba dengan membandingkan (Z,+) dan GL2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji grup terlebih dahulu; • Menambahkan kuantor semua pasangan; • Menemukan saksi nonabelian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup G abelian iff untuk semua a,b∈G berlaku ab=ba; kata nonabelian berarti terdapat pasangan yang tidak commute.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pembuktian grup dari pemeriksaan abelian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan (Z,+) dengan GL2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Aksioma grup telah terpenuhi sebelum istilah abelian dipakai; satu pasangan cukup hanya untuk penolakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02B dan B12-05A. Menyiapkan B12-11D; klasifikasi grup abelian dimiliki Buku 16. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Grup trivial</h3></summary>

  <p><strong>Catatan:</strong> Kasus satu unsur tidak boleh dihapus diam-diam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi semua aksioma pada grup satu unsur dan menjelaskan mengapa orde identitas adalah satu.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa paket aksioma minimal; • Menentukan invers identitas; • Menangani kasus ukuran satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup trivial G={e} mempunyai satu hasil operasi ee=e; e invers dirinya sendiri, dan card(G)=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi aksioma dan catat kardinalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apakah grup trivial abelian dan mempunyai invers?</p>

  <h4>Batas Cakupan</h4>
  <p>Set singleton, bukan set kosong; definisi simple group nontrivial baru menjadi topik Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03B dan B12-04B. Menyiapkan B12-08E dan B12-12A; tidak menghapus kasus trivial dari teorema subgrup. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>F. Grup hingga dan tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Bukti lewat semua pasangan hanya praktis pada domain hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih enumerasi untuk Z3 dan argumen berkuantor untuk Z sehingga tidak menyamakan sampel dengan bukti infinite.</p>

  <h4>Poin bahasan</h4>
  <p>• Membedakan ukuran domain; • Menilai kelengkapan enumerasi; • Memilih bentuk pembuktian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G finite iff terdapat n∈N0 dengan tepat n anggota; G infinite bila tidak ada n demikian. Grup selalu nonempty.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan enumerasi seluruh unsur dengan bukti simbolik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Z3 hingga, Z tak hingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan hanya bentuk verifikasi; tidak memakai pembagian kardinal infinite dalam rumus indeks.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01E dan B12-05A. Menyiapkan uji hingga B12-12D dan batas Lagrange B12-17A. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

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
  <p>Pembaca mampu menurunkan b=c dari ab=ac dengan perkalian a⁻¹ dari kiri dan tanpa memindahkan faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih sisi pembatalan; • Mengelompokkan ulang; • Menggunakan identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a,b,c∈G grup, ab=ac mengimplikasikan b=c karena a⁻¹(ab)=a⁻¹(ac).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan a⁻¹ dari kiri lalu gunakan asosiativitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uraikan alasan setiap kesamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>G grup dan persamaan awal terdefinisi; tidak menggunakan pembagian skalar atau komutativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A dan B12-02A. Menyiapkan B12-06C serta bukti koset B12-15B. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Pembatalan kanan</h3></summary>

  <p><strong>Catatan:</strong> Arah operasi mengikuti posisi faktor yang dibatalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan b=c dari ba=ca dengan perkalian kanan oleh a⁻¹ serta menjelaskan perbedaannya dari pembatalan kiri.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengidentifikasi posisi faktor sama; • Mengalikan dari kanan; • Membuktikan keunikan hasil pembatalan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a,b,c∈G grup, ba=ca ⇒ (ba)a⁻¹=(ca)a⁻¹ ⇒ b=c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan a⁻¹ dari kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan pembatalan kiri pada matriks.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembatalan kanan tidak memberi izin mengalikan a⁻¹ dari sisi sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A dan B12-06A. Menyiapkan B12-06D; penggunaan pada matriks merujuk Buku 08. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Persamaan ax=b</h3></summary>

  <p><strong>Catatan:</strong> Menulis ba⁻¹ tanpa alasan komutatif mengubah solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh x=a⁻¹b sebagai satu-satunya solusi ax=b dan memverifikasinya melalui substitusi.</p>

  <h4>Poin bahasan</h4>
  <p>• Menurunkan kandidat dari sisi kiri; • Memeriksa eksistensi; • Memakai pembatalan untuk keunikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi setiap a,b∈G grup, persamaan ax=b mempunyai tepat satu x∈G, yaitu a⁻¹b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan kandidat lalu substitusikan untuk eksistensi dan keunikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan ax=b untuk a=3,b=8 dalam Q*.</p>

  <h4>Batas Cakupan</h4>
  <p>G tidak harus abelian; membalik urutan solusi memerlukan syarat lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-06A dan B12-04A. Menyiapkan B12-06E serta serat peta pada Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Persamaan xa=b</h3></summary>

  <p><strong>Catatan:</strong> Dua bentuk persamaan perlu dua aturan sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh x=ba⁻¹ untuk xa=b dan menguji formula itu dalam XA=B pada matriks shear.</p>

  <h4>Poin bahasan</h4>
  <p>• Membatalkan dari kanan; • Mensubstitusikan solusi; • Membandingkan dua sisi persamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a,b dalam grup G, xa=b mempunyai tepat satu solusi x=ba⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perkalian kanan diikuti pemeriksaan langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan A=[1,1;0,1], B=[1,0;1,1] dalam XA=B.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh matriks, A invertibel dan semua matriks persegi berukuran sama.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-06B dan B12-02B. Menyiapkan B12-06E; tidak mengulang metode invers matriks Buku 08. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Persamaan axb=c</h3></summary>

  <p><strong>Catatan:</strong> Faktor tengah tidak boleh melompati tetangganya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memeriksa x=a⁻¹cb⁻¹ sebagai satu-satunya solusi axb=c.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghapus faktor kiri; • Menghapus faktor kanan; • Memeriksa urutan hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a,b,c∈G grup, axb=c iff x=a⁻¹cb⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batalkan a dari kiri dan b dari kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Turunkan rumus umum sebelum menghitung contoh matriks.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan commute; a dan b dapat sama tetapi pembatalan tetap mengikuti sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-06C–D dan B12-04D. Menyiapkan diagnosis invers salah B12-18A; bukan manipulasi persamaan komutatif. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pangkat unsur dan hukum yang sah</h2></summary>

<p><strong>Catatan:</strong> Pangkat adalah pengulangan satu unsur, bukan izin mengomutasi dua unsur.</p>

  <details>
  <summary><h3>A. Pangkat nonnegatif</h3></summary>

  <p><strong>Catatan:</strong> Kasus pangkat nol membutuhkan identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun a^n secara rekursif serta menyatakan mengapa identitas dibutuhkan pada n=0.</p>

  <h4>Poin bahasan</h4>
  <p>• Menentukan kasus awal; • Mengiterasi satu unsur; • Menghubungkan rekursi dan produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈G grup, a⁰=e dan a^(n+1)=a^n a bagi setiap n∈N0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun rekursi dan gunakan asosiativitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan a³a² sebagai lima faktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksponen awal nonnegatif dan unsur a tetap; bukan pangkat dua unsur bergantian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02D dan B12-03A. Menyiapkan B12-07B–C serta definisi orde B12-08A. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Pangkat negatif</h3></summary>

  <p><strong>Catatan:</strong> Notasi aditif perlu diterjemahkan, bukan disalin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan a^(−n) sebagai pangkat invers dan menerjemahkannya menjadi kelipatan negatif pada grup aditif.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan invers unsur; • Memisahkan tanda eksponen dari tanda bilangan; • Mengganti notasi secara konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈G grup dan n lebih besar dari 0, a^(−n)=(a⁻¹)^n; dalam notasi aditif n a berarti jumlah berulang, bukan eksponensiasi bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan negatif dengan invers yang sudah unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z aditif, n·a berbeda dari a^n multiplikatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Invers harus tersedia; notasi aditif dan multiplikatif tidak dicampur dalam satu persamaan tanpa penjelasan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04C dan B12-07A. Menyiapkan B12-07C–D serta eksponen integer Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Penjumlahan eksponen</h3></summary>

  <p><strong>Catatan:</strong> Semua faktor berasal dari unsur yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan a^r a^s=a^(r+s) untuk eksponen integer dengan membedakan kasus tanda dan pembatalan.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggabungkan pengulangan positif; • Menangani eksponen negatif; • Menguji hasil pada a^(−3)a⁵.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi setiap a∈G grup dan r,s∈Z berlaku a^r a^s=a^(r+s), karena seluruh faktor berasal dari a dan inversnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tangani tanda eksponen dengan pembatalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan a^(−3)a⁵=a².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku dengan mengganti salah satu basis oleh unsur b sembarang; kesamaan basis esensial.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-07A–B dan B12-06A. Menyiapkan B12-07D dan bukti periode B12-08C. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Pangkat dari pangkat</h3></summary>

  <p><strong>Catatan:</strong> Induksi harus menyatakan kasus negatif terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (a^r)^s=a^(rs) untuk r,s∈Z melalui induksi dan kasus invers.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengiterasi pangkat positif; • Menggunakan inverse untuk tanda negatif; • Membandingkan dua bentuk penghitungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua a∈G grup dan r,s∈Z, (a^r)^s=a^(rs). Pangkat luar berarti pengulangan unsur a^r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan untuk s positif lalu gunakan invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung (a²)^3 dan (a³)⁻².</p>

  <h4>Batas Cakupan</h4>
  <p>Basis tunggal tetap; tidak menurunkan formula pangkat produk ab dari hasil ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-07B–C dan B12-04C. Menyiapkan B12-08C serta rumus gcd orde pada Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Pangkat produk dua unsur</h3></summary>

  <p><strong>Catatan:</strong> Hukum skalar tidak otomatis berlaku pada grup umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan langkah pertukaran yang diperlukan untuk mengubah abab menjadi a²b² serta menggugurkannya dengan matriks noncommute.</p>

  <h4>Poin bahasan</h4>
  <p>• Memperluas kuadrat produk; • Mengidentifikasi pertukaran tersembunyi; • Menguji tandingan konkret.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a,b∈G, (ab)²=abab; syarat ab=ba menjamin abab=aabb=a²b².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan a²b² dan identifikasi pertukaran yang dibutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari kegagalan memakai matriks A,B.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa komutativitas tidak ada hukum umum (ab)^n=a^n b^n; contoh hanya menolak generalisasi tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02B, B12-04D dan B12-07C. Menyiapkan B12-18A; teori grup abelian tidak diklasifikasi di sini. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Orde unsur sebagai waktu kembali ke identitas</h2></summary>

<p><strong>Catatan:</strong> Orde unsur berbeda dari kardinalitas grup yang memuatnya.</p>

  <details>
  <summary><h3>A. Orde hingga</h3></summary>

  <p><strong>Catatan:</strong> Menemukan suatu pangkat identitas belum menentukan minimum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan orde 2 dalam Z6 aditif dengan menemukan periode positif minimum, bukan hanya suatu pangkat identitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Mencatat waktu kembali; • Membuktikan minimalitas; • Membedakan ukuran grup dan orde unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈G grup, ord(a)=min{n∈Z:n lebih besar dari 0,a^n=e} bila set itu nonempty.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun pangkat hingga identitas pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z6 aditif, tentukan orde 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi ini hanya menghasilkan integer ketika ada periode positif; orde infinite ditangani terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-07A dan B12-05F. Menyiapkan B12-08C dan konsekuensi Lagrange B12-17B. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Orde tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Tidak semua grup mempunyai tabel pangkat periodik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan unsur 1 pada Z aditif mempunyai orde infinite dengan menolak seluruh kelipatan positif yang nol.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji kemungkinan periode positif; • Menggunakan sifat integer; • Menolak kesimpulan dari pengulangan sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a∈G berorde infinite iff untuk semua n lebih besar dari 0 berlaku a^n≠e; simbol ∞ tidak diperlakukan sebagai integer periode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan tidak ada n positif yang memenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unsur 1 pada Z aditif mempunyai orde tak hingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup induk boleh infinite dan memiliki unsur berorde finite; contoh tidak menyamakan kedua sifat itu.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-07B dan B12-08A. Menyiapkan pemisahan siklik finite/infinite Buku 13 dan indeks infinite B12-16D. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Pembagian eksponen</h3></summary>

  <p><strong>Catatan:</strong> Minimalitas menjembatani periodisitas dengan pembagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan a^m=e iff n membagi m untuk ord(a)=n dengan memaksa sisa pembagian nol.</p>

  <h4>Poin bahasan</h4>
  <p>• Membagi eksponen dengan n; • Memakai minimalitas orde; • Membuktikan kedua arah implikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈G dengan ord(a)=n lebih kecil dari ∞ dan m∈Z, a^m=e ekuivalen n membagi m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi m oleh n dan gunakan minimalitas sisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ord(a)=6, uji m=18 dan m=20.</p>

  <h4>Batas Cakupan</h4>
  <p>n positif; tidak mengaplikasikan pembagian oleh orde ∞ atau mengira m harus positif untuk arah ekuivalensi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-07C–D dan B12-08A. Menyiapkan B12-17C serta formula ord(a^k) Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Pangkat berbeda sebelum periode</h3></summary>

  <p><strong>Catatan:</strong> Penghitungan memerlukan bukti tidak ada pengulangan awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan e,a,…,a^(n−1) berbeda dengan mengubah kesamaan dua pangkat menjadi periode yang terlalu kecil.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih dua indeks berbeda; • Membatalkan pangkat; • Memakai minimalitas n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ord(a)=n lebih kecil dari ∞, maka untuk setiap 0≤r lebih kecil dari s lebih kecil dari n berlaku a^r≠a^s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan dua pangkat sama lalu batalkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa orde 5 menjamin lima pangkat berbeda?</p>

  <h4>Batas Cakupan</h4>
  <p>n adalah orde terkecil yang sudah ditentukan; sekadar a^n=e belum cukup untuk mengklaim n unsur berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-06A dan B12-08C. Menyiapkan ukuran subgrup pangkat B12-17B; generator lengkap dikembangkan Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Unsur berorde dua</h3></summary>

  <p><strong>Catatan:</strong> Persamaan a²=e tidak sendirian berarti orde dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan identitas dari involusi ketika keduanya memenuhi a²=e dengan memakai syarat a≠e.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghitung orde identitas; • Menguji invers diri sendiri; • Memilih unsur nonidentitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Involusi ialah a∈G dengan ord(a)=2, ekuivalen a²=e dan a≠e; identitas mempunyai orde1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan identitas dari unsur yang inversnya dirinya sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Q*, −1 berorde dua dan 1 berorde satu.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup umum; pada Q* contoh −1 adalah involusi sedangkan 1 bukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04C, B12-05E dan B12-08A. Menyiapkan pembeda kelompok orde8 di Buku 16; tidak mengklasifikasi semua involusi. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Grup residu aditif</h2></summary>

<p><strong>Catatan:</strong> Residu memberi model hingga yang mudah diperiksa tanpa mengulang teori bilangan.</p>

  <details>
  <summary><h3>A. Kelas residu</h3></summary>

  <p><strong>Catatan:</strong> Wakil berbeda dapat menyatakan unsur yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan −1 dan4 menyatakan kelas sama modulo5 dengan memeriksa kelipatan modulus pada selisihnya.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih modulus; • Membedakan wakil dan kelas; • Memeriksa kesamaan kelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n lebih besar dari 0 dan a,b∈Z, [a]_n=[b]_n iff n membagi a−b; Z_n adalah set semua kelas residu tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan wakil berbeda dalam modulus tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[−1]_5=[4]_5.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kongruensi dipakai sebagai prasyarat; modulus tidak nol dan tidak berubah selama perbandingan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01C tentang objek dan representasi. Menyiapkan B12-09B serta uji wakil kelas di Buku 14; dasar kongruensi milik Teori Bilangan. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Tambah bebas wakil</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan kelas harus dihormati operasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan penjumlahan kelas bebas wakil dengan menunjukkan selisih dua jumlah tetap kelipatan n.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengganti kedua wakil; • Menghitung selisih hasil; • Menutup definisi operasi pada kelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi semua a,a′,b,b′∈Z dengan n membagi a−a′ dan b−b′, n membagi (a+b)−(a′+b′); maka [a]+[b]=[a+b] terdefinisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti a,b dengan wakil kongruen dan periksa selisih jumlah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan wakil 2 dan 7 modulo 5.</p>

  <h4>Batas Cakupan</h4>
  <p>n lebih besar dari 0 tetap; bebas wakil dibuktikan sebelum aksioma operasi pada Z_n.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-09A dan B12-01A. Menyiapkan B12-09C dan gerbang well-defined peta pada Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Identitas dan invers modular</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali modulo n bukan operasi yang sedang dipakai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi identitas, invers setiap kelas dan bukti asosiativitas untuk Z_n aditif.</p>

  <h4>Poin bahasan</h4>
  <p>• Mewarisi asosiativitas integer; • Menetapkan kelas identitas; • Memverifikasi inverse modular.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n lebih besar dari 0, identitas Z_n aditif ialah [0]_n dan invers [a]_n ialah [−a]_n untuk semua a∈Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan sifat dari tambah integer dan bebas wakil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan invers setiap kelas modulo 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi adalah tambah, bukan kali; Z_1 grup trivial tetap termasuk.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-05A dan B12-09B. Menyiapkan B12-09D serta contoh koset B12-14A; tidak membangun grup unit di bagian ini. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Subhimpunan residu</h3></summary>

  <p><strong>Catatan:</strong> Saksi kegagalan lebih kuat daripada daftar tebakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan {0,4,8} tertutup terhadap tambah dan invers modulo12 serta memberi saksi gagalnya {0,1,2}.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa semua bentuk anggota; • Menguji invers aditif; • Membandingkan kandidat yang gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>H={ [4k]_12:k∈Z }={0,4,8}; operasi yang dibatasi berasal dari Z12 aditif dan invers kelas x adalah −x modulo12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penjumlahan dan invers di H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan K={0,1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus12 tetap dan H nonempty; kriteria subgrup umum baru dibuktikan B12-12B.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-09C dan B12-04A. Menyiapkan B12-12B serta partisi koset B12-15E; klasifikasi siklik di Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Representatif dan reduksi</h3></summary>

  <p><strong>Catatan:</strong> Bentuk wakil baku bukan definisi unsur abstrak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi 9+8 modulo12 menjadi wakil5 dan membedakan prosedur memilih wakil dari definisi kelas.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih sisa baku; • Menghitung setelah operasi kelas sah; • Memeriksa congruence hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n lebih besar dari 0 dan setiap a∈Z, terdapat q,r∈Z unik dengan a=qn+r dan 0≤r lebih kecil dari n; r dipilih sebagai wakil [a]_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih wakil baku setelah menghitung, bukan sebelum mendefinisikan kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[9]+[8] di Z12 sama dengan [5].</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi wakil dilakukan dalam modulus tetap; integer r tidak menggantikan definisi kelas abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-09A–B dan B12-07C aturan operasi. Menyiapkan enumerasi koset B12-15E; algoritma division integer tetap prasyarat. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Grup unit dan operasi perkalian</h2></summary>

<p><strong>Catatan:</strong> Tidak semua residu nonzero dapat dibalik bila modulus komposit.</p>

  <details>
  <summary><h3>A. Unit modulo n</h3></summary>

  <p><strong>Catatan:</strong> Nonzero dan invertibel berbeda pada modulus komposit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan unit modulo8 sebagai {1,3,5,7} dan menolak kriteria sekadar nonzero.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan gcd dengan modulus; • Mencari sertifikat invers; • Membedakan nonzero dan unit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n lebih besar dari 1, U(n)={ [a]_n:gcd(a,n)=1 }; suatu unit mempunyai b dengan ab≡1 mod n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Bézout untuk memperoleh kandidat invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar U(8)={1,3,5,7}.</p>

  <h4>Batas Cakupan</h4>
  <p>Perkalian kelas menjadi operasi yang dipakai; Bézout adalah prasyarat, bukan bukti baru Teori Bilangan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A dan B12-09B bebas wakil. Menyiapkan B12-10B dan B12-10D; tidak mengembangkan gelanggang residu lengkap. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Produk unit</h3></summary>

  <p><strong>Catatan:</strong> Argumen grup menggunakan unsur yang memang memiliki invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan produk dua unit tetap unit melalui kandidat invers urutan balik.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih dua invers tersedia; • Mengalikan untuk identitas; • Memeriksa domain produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika u,v∈U(n), maka ada u⁻¹,v⁻¹∈U(n) dan (uv)(v⁻¹u⁻¹)=1; ini berlaku bagi semua unit pada modulus n yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa produk dan invers tetap kelas unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada U(10), 3·7=1.</p>

  <h4>Batas Cakupan</h4>
  <p>n lebih besar dari 1; asosiativitas perkalian kelas sudah diketahui dan invers tidak diasumsikan untuk kelas nonunit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04D dan B12-10A. Menyiapkan verifikasi contoh unit B12-10E; struktur gelanggang milik Buku 17. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Invers unit melalui sertifikat</h3></summary>

  <p><strong>Catatan:</strong> Kandidat invers harus diuji terhadap modulus yang benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca invers3 modulo7 dari 3·5−7·2=1 serta memverifikasinya dengan reduksi produk.</p>

  <h4>Poin bahasan</h4>
  <p>• Membaca koefisien Bézout; • Mereduksi identitas; • Memastikan modulus yang benar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a,n,u,v∈Z, n lebih besar dari 1 dan au+nv=1, maka [u]_n invers [a]_n sebab au≡1 mod n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi identitas Bézout modulo n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>3·5−7·2=1 memberi invers 3 modulo 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas Bézout diberikan atau diperoleh dari prasyarat; tidak menganggap sembarang solusi linear menghasilkan inverse pada modulus berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-09A dan B12-10A. Menyiapkan perhitungan unit B12-10E; algoritma Euclid milik Teori Bilangan. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Residu pembagi nol</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan pembagi nol memberi saksi langsung kegagalan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggugurkan perkalian kelas nonzero modulo6 dengan saksi 2·3=0.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji hasil produk nonzero; • Menemukan hasil di luar domain; • Menolak kandidat sebelum membahas invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Z6, [2][3]=[0] dengan [2],[3]≠[0]; domain semua kelas nonzero tidak tertutup terhadap perkalian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan sifat invers dalam grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{1,2,3,4,5} modulo 6 tidak tertutup terhadap perkalian.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh modulus komposit6; tidak menyimpulkan semua modulus mempunyai pembagi nol nonzero.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-01A, B12-05C dan B12-10A. Menyiapkan batas contoh U(n); teori domain integral dimiliki Buku 19. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi grup unit kecil</h3></summary>

  <p><strong>Catatan:</strong> Kardinalitas sama tidak memaksa pola pangkat sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola orde unsur U(5) dan U(8) meski keduanya memiliki empat anggota.</p>

  <h4>Poin bahasan</h4>
  <p>• Menyusun daftar unit; • Menghitung pangkat tiap kandidat; • Membandingkan pola periode.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a∈U(n), ord(a) ialah periode perkalian modulo n; identitasnya [1], bukan [0].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pangkat unsur tanpa memakai klasifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada U(8), semua unsur nonidentitas berorde dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh n=5 dan8; tidak menganggap grup unit cyclic untuk setiap modulus.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-08A dan B12-10B–C. Menyiapkan generator siklik Buku 13 serta pembeda isomorfisme Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Grup matriks sebagai model nonkomutatif</h2></summary>

<p><strong>Catatan:</strong> Determinan dipakai sebagai alat yang sudah dikenal dari Buku 08.</p>

  <details>
  <summary><h3>A. Matriks invertibel</h3></summary>

  <p><strong>Catatan:</strong> Domain harus mengecualikan matriks singular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih anggota GL2(Q) dengan determinan nonzero dan menolak matriks singular yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>• Menetapkan domain persegi; • Menghitung determinan; • Menguji criterion invertibel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>GL2(Q)={A∈M2(Q):det A≠0}; untuk setiap A dalam domain tersebut tersedia invers matriks atas Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan determinan untuk menolak atau menerima kandidat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan [1,2;2,4] dan [1,1;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran2×2 dan koefisien Q tetap; criterion determinan dipakai dari Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A dan Buku 08 determinan. Menyiapkan B12-11B–C; bukan representasi grup. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Ketertutupan GL2</h3></summary>

  <p><strong>Catatan:</strong> Hasil matriks tetap harus berukuran sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan produk dua matriks GL2(Q) tetap invertibel memakai determinan atau invers produk.</p>

  <h4>Poin bahasan</h4>
  <p>• Memakai multiplicativity determinan; • Menolak kemungkinan hasil singular; • Menyusun invers sebagai pemeriksaan kedua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A,B∈GL2(Q), det(AB)=det A det B≠0 dan (AB)⁻¹=B⁻¹A⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan determinan nonzero dan invers produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan invers AB dengan urutan benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks persegi sama ukuran atas field Q; tidak berlaku dengan mengizinkan faktor singular.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04D dan B12-11A. Menyiapkan paket grup matriks B12-11C; sifat determinan tidak dibuktikan ulang. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Identitas dan invers eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Formula invers bukan alasan mengabaikan determinan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa dua hasil kali invers [2,1;1,1] dan menjelaskan syarat determinan formula 2×2.</p>

  <h4>Poin bahasan</h4>
  <p>• Menghitung kandidat invers; • Menguji dua produk identitas; • Memisahkan formula dan syaratnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A=[a,b;c,d] atas Q dengan ad−bc≠0, A⁻¹=(ad−bc)⁻¹[d,−b;−c,a]; identitasnya I2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua produk identitas pada contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1] mempunyai invers [1,−1;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Determinannya harus nonzero; semua unsur hasil berada di Q dan berukuran2×2.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03D, B12-04A dan B12-11A. Menyiapkan contoh persamaan matriks B12-18A; metode matriks rinci milik Buku 08. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Pasangan tidak komutatif</h3></summary>

  <p><strong>Catatan:</strong> Nonabelian cukup dibuktikan oleh satu pasangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan GL2(Q) nonabelian setelah memperoleh dua produk berbeda dari matriks shear A dan B.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih anggota yang sah; • Menghitung dua urutan; • Menggunakan satu saksi untuk penolakan universal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup G nonabelian iff ada a,b∈G dengan ab≠ba; untuk matriks, ketidaksamaan satu entri cukup membedakan hasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan A=[1,1;0,1], B=[1,0;1,1] dalam dua urutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan entri diagonal hasil kedua produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua matriks harus invertibel; tidak memakai satu pasangan commute untuk menyimpulkan abelian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02B, B12-05D dan B12-11A. Menyiapkan diagnosis pertukaran faktor B12-18A; tidak mengklasifikasi GL2. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Subkeluarga determinan satu</h3></summary>

  <p><strong>Catatan:</strong> Kernel sebagai konsep formal baru muncul di Buku 14.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan matriks determinan satu membentuk subkeluarga tertutup yang memuat identitas dan invers.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji determinan produk; • Menghitung determinan inverse; • Menjaga ukuran domain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SL2(Q)={A∈GL2(Q):det A=1}; bagi semua A,B di dalamnya, det(AB)=1 dan det(A⁻¹)=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan determinan produk dan invers tanpa peta homomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,1;0,1] berada dalam SL2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada tahap ini bukti langsung; istilah kernel dan homomorfisme determinan ditunda Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-11B–C dan B12-05A. Menyiapkan B12-12A sebagai contoh subgroup; bukan teori linear representation. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Uji subgrup dan syarat tak kosong</h2></summary>

<p><strong>Catatan:</strong> Struktur diwarisi dari grup induk, tetapi keanggotaan tetap harus dibuktikan.</p>

  <details>
  <summary><h3>A. Definisi subgrup</h3></summary>

  <p><strong>Catatan:</strong> Asosiativitas tidak perlu dibuktikan ulang dari nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji H sebagai grup dengan operasi yang diwarisi dari G serta memisahkan sifat yang perlu diperiksa ulang.</p>

  <h4>Poin bahasan</h4>
  <p>• Membatasi operasi induk; • Mengidentifikasi sifat warisan; • Memastikan identitas dan inverse di H.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>H≤G berarti H⊆G dan H sendiri grup dengan operasi G yang dibatasi; G sudah grup dan H nonempty.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan operasi terbatas, identitas dan invers di H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2Z di Z dengan tambah.</p>

  <h4>Batas Cakupan</h4>
  <p>Asosiativitas diwarisi, tetapi ketertutupan dan inverse dalam H masih harus dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-05A dan B12-09D. Menyiapkan B12-12B; normalitas dimiliki Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Uji dua unsur</h3></summary>

  <p><strong>Catatan:</strong> Tak kosong mencegah kebenaran vakum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan H≤G iff H nonempty dan xy⁻¹∈H untuk semua x,y∈H, termasuk langkah memperoleh identitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Memperoleh e dari x=y; • Memperoleh inverse dari e dan y; • Memperoleh produk melalui inverse.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk G grup dan H⊆G, uji dua unsur ialah H≠∅ serta untuk semua x,y∈H, xy⁻¹∈H; dalam notasi aditif dipakai x−y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x=y untuk identitas, lalu invers dan produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji {0,4,8} dalam Z12 memakai selisih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghapus nonempty dan tidak mengganti uji dengan produk saja pada domain infinite.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04A dan B12-12A. Menyiapkan irisan B12-13A serta kernel di Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Kegagalan himpunan kosong</h3></summary>

  <p><strong>Catatan:</strong> Pernyataan untuk semua unsur belum menjamin ada unsur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kondisi universal pada pasangan unsur kosong benar secara vakum tetapi gagal menyediakan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Membedakan universal dan eksistensi; • Menguji keanggotaan identitas; • Menolak uji tanpa nonempty.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H=∅ tidak ada pasangan x,y∈H, sehingga pernyataan universal tentang xy⁻¹ benar secara vakum; namun e∉H untuk identitas G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan kondisi universal bisa benar tanpa identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Apakah setiap pasangan unsur ∅ memenuhi uji?</p>

  <h4>Batas Cakupan</h4>
  <p>G grup nonempty; ∅ tidak diperlakukan grup trivial.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-05E dan B12-12B. Menyiapkan penggunaan uji irisan B12-13B; logika kuantor hanya prasyarat, bukan kursus baru. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Subgrup hingga tertutup produk</h3></summary>

  <p><strong>Catatan:</strong> Kehinggaan esensial bagi argumen pengulangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan keberadaan identitas dan invers dari kehinggaan H nonempty yang tertutup produk.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengulang pangkat unsur; • Menemukan dua pangkat sama; • Mendapatkan inverse melalui periode.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika H⊆G grup, H finite nonempty dan untuk semua x,y∈H, xy∈H, maka setiap h∈H mempunyai periode positif dan inverse di H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pengulangan pangkat untuk mendapatkan identitas dan invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa {1,3} dalam U(8).</p>

  <h4>Batas Cakupan</h4>
  <p>Kehinggaan esensial; subgroup tidak disimpulkan dari closure produk saja pada set infinite.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-05F, B12-08C dan B12-12A. Menyiapkan tandingan B12-12E; tidak memperluas criterion ke monoid arbitrary. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Tertutup produk pada himpunan tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Jangan memakai uji hingga pada himpunan tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak bilangan positif sebagai subgroup Z dengan menunjukkan invers atau identitas yang hilang meski tambah tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih domain infinite; • Memeriksa closure produk aditif; • Menunjukkan aksioma yang tidak mengikuti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z positif tertutup terhadap tambah: untuk semua x,y lebih besar dari 0 berlaku x+y lebih besar dari 0; tetapi 0 dan −x bukan anggota.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tambah tertutup tetapi invers tidak tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa bilangan positif bukan subgrup Z?</p>

  <h4>Batas Cakupan</h4>
  <p>Induk (Z,+) grup; kehinggaan pada B12-12D tidak dipenuhi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03E, B12-05B dan B12-12D. Menyiapkan kewaspadaan asumsi pada B12-17A; teori monoid tetap Buku 28. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Irisan dan subgrup yang dibangkitkan</h2></summary>

<p><strong>Catatan:</strong> Pembangkitan menjelaskan subgrup terkecil, bukan sekadar daftar unsur.</p>

  <details>
  <summary><h3>A. Irisan dua subgrup</h3></summary>

  <p><strong>Catatan:</strong> Irisan selalu mengandung identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan H∩K subgroup melalui uji dua unsur dan menjelaskan mengapa intersection nonempty.</p>

  <h4>Poin bahasan</h4>
  <p>• Memakai identitas bersama; • Membatasi uji ke dua set; • Membuktikan membership hasil di keduanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H,K≤G, H∩K={g∈G:g∈H dan g∈K}; e berada dalamnya dan xy⁻¹ berada dalamnya bagi semua x,y di intersection.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas bersama dan closure selisih/produk invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2Z∩3Z=6Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua subgroup berasal dari grup induk yang sama; tidak perlu normal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12B dan B12-03B. Menyiapkan B12-13B serta intersection kernel pada Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Irisan keluarga subgrup</h3></summary>

  <p><strong>Catatan:</strong> Indeks keluarga berbeda dari unsur grup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas bukti intersection ke keluarga nonempty subgroup dengan memakai identitas induk yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>• Menetapkan indeks keluarga; • Menguji membership universal; • Memisahkan unsur dan indeks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga nonempty (H_i)_(i∈I) dengan semua H_i≤G, intersection terdiri atas g yang memenuhi g∈H_i untuk semua i∈I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan keluarga nonempty dan pakai uji subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Irisan subgrup yang semuanya memuat a juga memuat a.</p>

  <h4>Batas Cakupan</h4>
  <p>Keluarga diindeks dapat infinite; setiap H_i subgroup dari G yang sama dan e menjamin intersection nonempty.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12B dan B12-13A. Menyiapkan definisi pembangkitan B12-13D; tidak mengembangkan teori kisi umum. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Gabungan dapat gagal</h3></summary>

  <p><strong>Catatan:</strong> Gabungan bukan pengganti pembangkitan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggugurkan closure 2Z∪3Z dengan pasangan2 dan3 yang jumlahnya5.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih unsur dari dua bagian; • Menghitung operasi silang; • Menolak union sebagai subgroup umum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H,K≤G, union H∪K memuat unsur yang berada minimal satu set, tetapi closure membutuhkan xy⁻¹∈H∪K untuk setiap pasangan dalam union.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu unsur dari masing-masing subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2Z∪3Z tidak memuat 2+3.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh di Z aditif; intersection dan union tidak dipertukarkan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12B dan B12-13A. Menyiapkan B12-13D dan criterion union bersyarat B12-18D. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Subgrup dibangkitkan himpunan</h3></summary>

  <p><strong>Catatan:</strong> Kata terkecil berarti terhadap inklusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan intersection semua subgroup pemuat S memberi subgroup terkecil yang memuat S.</p>

  <h4>Poin bahasan</h4>
  <p>• Membuktikan keluarga pemuat tersedia; • Memeriksa containment S; • Menunjukkan sifat minimal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi S⊆G grup, ⟨S⟩=intersection semua H≤G dengan S⊆H; keluarga itu memuat G sehingga nonempty.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan mengandung S dan terkandung dalam setiap subgrup pemuat S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z, ⟨2,3⟩=Z melalui 3−2=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Terkecil terhadap inklusi, bukan terhadap nilai unsur; S sendiri boleh kosong.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-13B dan B12-12A. Menyiapkan B12-13E; klasifikasi subgroup cyclic milik Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Kata dalam generator dan invers</h3></summary>

  <p><strong>Catatan:</strong> Generator tidak berarti hanya produk pangkat positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan definisi intersection dengan seluruh kata berhingga pada anggota S beserta inversnya.</p>

  <h4>Poin bahasan</h4>
  <p>• Membangun kata yang tertutup produk; • Memasukkan inverse dan kata kosong; • Membuktikan dua containment.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kata pada S berbentuk s1^ε1…sr^εr, r≥0, s_i∈S dan ε_i∈{1,−1}; r=0 menyatakan e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan kata berhingga dengan definisi irisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam grup, ⟨a,b⟩ harus mengandung aba⁻¹.</p>

  <h4>Batas Cakupan</h4>
  <p>G grup; kata berhingga dan urutan faktor tetap, tidak menganggap commute.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02D, B12-04E dan B12-13D. Menyiapkan penggunaan ⟨a⟩ pada B12-17B serta Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Koset kiri dan koset kanan</h2></summary>

<p><strong>Catatan:</strong> Koset adalah translasi subgrup dan belum diberi operasi grup.</p>

  <details>
  <summary><h3>A. Definisi koset kiri</h3></summary>

  <p><strong>Catatan:</strong> Notasi aditif tidak menghilangkan konsep translasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gH dengan mengalikan g dari kiri pada setiap anggota H serta membedakannya dari subgroup baru.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih sisi translasi; • Menyusun anggota koset; • Memeriksa bentuk wakil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan g∈G, gH={gh:h∈H}; dalam notasi aditif ditulis g+H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan semua anggota H oleh g pada sisi kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12, 1+{0,4,8}={1,5,9}.</p>

  <h4>Batas Cakupan</h4>
  <p>H subgroup dan g di induk; normalitas belum diperlukan dan belum ada operasi atas set koset.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12A dan B12-09D. Menyiapkan partisi B12-15A–B; quotient group dimiliki Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>B. Definisi koset kanan</h3></summary>

  <p><strong>Catatan:</strong> Grup umum tidak mengizinkan pertukaran sisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan Hg dari gH melalui sisi faktor dan tidak menyimpulkan kesamaan tanpa syarat.</p>

  <h4>Poin bahasan</h4>
  <p>• Menulis produk di sisi kanan; • Menjaga urutan nonkomutatif; • Membandingkan dua translasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua g∈G dan H≤G, Hg={hg:h∈H}; kesamaan Hg=gH adalah kondisi tambahan, bukan definisi koset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan urutan faktor pada tiap hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tuliskan Hg dan gH secara simbolik tanpa menganggap sama.</p>

  <h4>Batas Cakupan</h4>
  <p>G tidak diasumsikan abelian; koset kanan tetap sah tanpa H normal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02B, B12-12A dan B12-14A. Menyiapkan bijeksi sisi B12-16B; normalitas Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>C. Kapan koset sama dengan subgrup</h3></summary>

  <p><strong>Catatan:</strong> Hanya koset identitas yang merupakan H sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan gH=H iff g∈H dengan menangani dua arah containment.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan g=ge; • Memakai closure H; • Memakai inverse g ketika g anggota H.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan g∈G, gH=H ekuivalen g∈H; jika g∈H maka seluruh translasi tetap di H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan g=ge dan closure H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk H={0,4,8}, 4+H=H.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap seluruh koset mengandung e; subgroup dan coset dibedakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03A, B12-12B dan B12-14A. Menyiapkan B12-14D serta kernel proyeksi Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>D. Koset bukan subgrup pada umumnya</h3></summary>

  <p><strong>Catatan:</strong> Kelas partisi tidak otomatis struktur baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak 1+2Z sebagai subgroup Z karena tidak mengandung0 dan membuktikan criterion umum e∈gH.</p>

  <h4>Poin bahasan</h4>
  <p>• Menguji identitas pada koset; • Mengubah e=gh menjadi inverse; • Menyimpulkan kapan koset dapat menjadi subgroup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dan g∈G, e∈gH iff g∈H; koset yang merupakan subgroup harus sama H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika e tidak berada di koset, hentikan uji subgrup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1+2Z tidak subgrup Z karena tidak memuat 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Keanggotaan identitas adalah syarat perlu subgroup; contoh odd integers bukan subgroup meskipun merupakan kelas partisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12A dan B12-14C. Menyiapkan B12-15C serta batas quotient di Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>E. Kesamaan koset lewat selisih</h3></summary>

  <p><strong>Catatan:</strong> Keanggotaan selisih menggantikan enumerasi penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan gH=kH iff g⁻¹k∈H dan memakai criterion itu pada 1+H=5+H modulo12.</p>

  <h4>Poin bahasan</h4>
  <p>• Menurunkan criterion dari wakil; • Membuktikan arah balik; • Mengganti enumerasi dengan uji membership.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua g,k∈G dan H≤G, gH=kH iff g⁻¹k∈H; criterion aditif memakai k−g∈H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan kedua arah dengan representasi anggota H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Z12/H, 1+H=5+H.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan inverse harus konsisten; tidak mengasumsikan g⁻¹k=kg⁻¹.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-06C dan B12-14C. Menyiapkan equivalence B12-15C dan fiber homomorfisme Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Partisi koset dan bijeksi ukuran</h2></summary>

<p><strong>Catatan:</strong> Lagrange memerlukan dua bahan berbeda: partisi dan kesamaan ukuran.</p>

  <details>
  <summary><h3>A. Setiap unsur masuk koset</h3></summary>

  <p><strong>Catatan:</strong> Tidak boleh ada unsur induk yang luput dari partisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan union koset kiri mencakup G dengan memakai g=ge untuk setiap anggota.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih koset bagi unsur arbitrary; • Menggunakan identitas H; • Membuktikan containment dua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G, setiap g∈G berada dalam gH dan setiap anggota gH berada dalam G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas H untuk menemukan kelas tiap unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan koset pemuat 10 pada Z12 dengan H={0,4,8}.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum kehinggaan dan belum normalitas; cakupan union saja belum membuktikan partisi disjoint.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-03A dan B12-14A. Menyiapkan B12-15B serta bukti Lagrange B12-17A. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>B. Koset beririsan berarti sama</h3></summary>

  <p><strong>Catatan:</strong> Satu anggota bersama menentukan seluruh kelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua koset yang beririsan harus identik dengan menuliskan satu anggota bersama.</p>

  <h4>Poin bahasan</h4>
  <p>• Menyamakan dua wakil produk; • Menggunakan invers di H; • Membuktikan semua anggota saling termuat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi H≤G dan g,k∈G, jika ada x∈gH∩kH maka gH=kH; jika tidak ada maka intersection kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis x=gh1=kh2 dan eliminasi faktor H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa dua koset tidak bisa berbagi tepat satu anggota saja?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak perlu H normal; satu saksi intersection cukup untuk equality seluruh koset.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04D, B12-14E dan B12-15A. Menyiapkan daftar partisi B12-15E dan Lagrange B12-17A. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>C. Relasi ekuivalensi koset</h3></summary>

  <p><strong>Catatan:</strong> Relasi membuat partisi terdefinisi secara struktural.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi refleksif, simetris dan transitif untuk g∼k iff g⁻¹k∈H tanpa memakai komutativitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Memakai identitas untuk refleksif; • Membalik inverse untuk simetris; • Mengalikan dua hasil membership untuk transitif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada G dengan H≤G, g∼k didefinisikan oleh g⁻¹k∈H untuk semua g,k∈G; kelas equivalence-nya adalah koset kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas, invers dan produk H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan transitivitas tanpa asumsi komutatif.</p>

  <h4>Batas Cakupan</h4>
  <p>H subgroup diperlukan untuk tiga sifat; relation tidak otomatis kompatibel dengan produk quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12B dan B12-14E. Menyiapkan indeks B12-16A; kompatibilitas quotient Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>D. Bijeksi H ke gH</h3></summary>

  <p><strong>Catatan:</strong> Ukuran sama bukan akibat bentuk gambar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan h↦gh adalah bijeksi H→gH dengan memberikan inverse x↦g⁻¹x.</p>

  <h4>Poin bahasan</h4>
  <p>• Menyatakan domain dan codomain; • Membuktikan dua komposisi identitas; • Memisahkan bijeksi dari homomorfisme.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk g∈G,H≤G, L_g:H→gH didefinisikan L_g(h)=gh dan L_g⁻¹(x)=g⁻¹x bagi semua x∈gH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis invers map x↦g⁻¹x dan buktikan dua komposisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa tiap koset H di Z12 berisi tiga unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Bijection berlaku tanpa finite atau normal; bukan klaim map ini homomorfisme antargrup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-06A dan B12-14A. Menyiapkan cardinality koset pada B12-17A; homomorfisme dimiliki Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>E. Daftar partisi hingga</h3></summary>

  <p><strong>Catatan:</strong> Daftar lengkap harus memeriksa tidak ada penghitungan ganda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun empat koset H={0,4,8} di Z12 dan membuktikan tidak ada anggota terlewat atau terhitung dua kali.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih wakil belum terpakai; • Memeriksa ukuran tiap kelas; • Mencocokkan union dengan seluruh induk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G=Z12 aditif,H={0,4,8}; koset r+H untuk r∈{0,1,2,3} merupakan seluruh kelas berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih wakil terkecil yang belum terpakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat koset dengan wakil 0,1,2,3 mencakup dua belas unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Enumeration finite pada modulus12; banyak wakil bukan banyak kelas dan operasi kelas belum diperkenalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-09D, B12-15B dan B12-15D. Menyiapkan B12-16A serta contoh theorem pertama Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Indeks dan rantai subgrup</h2></summary>

<p><strong>Catatan:</strong> Jumlah koset adalah invariant pasangan induk-subgrup.</p>

  <details>
  <summary><h3>A. Indeks subgrup</h3></summary>

  <p><strong>Catatan:</strong> Satu koset mempunyai banyak wakil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh indeks4 dari empat kelas Z12/H dan menjelaskan mengapa mengganti wakil tidak mengubah indeks.</p>

  <h4>Poin bahasan</h4>
  <p>• Mencacah kelas berbeda; • Menghapus duplikasi wakil; • Membedakan ukuran subgroup dan indeks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G, [G:H] adalah cardinality set koset kiri {gH:g∈G}; ia bisa finite atau infinite.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca jumlah kelas, bukan jumlah wakil yang mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[Z12:{0,4,8}]=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk rasio integer belum dipakai sebelum kehinggaan dibuktikan; G/H dibaca set koset, bukan grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-15C–E. Menyiapkan B12-17A dan orbit–stabilizer Buku 15. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>B. Koset kiri dan kanan sama banyak</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan banyaknya tidak berarti koset bersesuaian identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan koset kiri dan kanan sama banyak melalui gH↦Hg⁻¹ serta memeriksa bebas wakil.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengambil inverse seluruh koset; • Memverifikasi perubahan wakil; • Menulis inverse map.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G, inversion memberi bijeksi set koset kiri ke kanan karena (gH)⁻¹=Hg⁻¹ untuk setiap g∈G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bebas wakil dan map invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa jumlah kedua jenis koset sama meski himpunannya berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim pasangan koset yang bersesuaian identik sebagai subset; H tidak perlu normal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-04D dan B12-14E. Menyiapkan pemakaian indeks tanpa pilihan sisi; quotient group tetap Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>C. Rantai finite K≤H≤G</h3></summary>

  <p><strong>Catatan:</strong> Rumus memerlukan arah rantai yang benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan [G:K]=[G:H][H:K] pada rantai finite dan menghitung indeks4,3,12 pada contoh Z24.</p>

  <h4>Poin bahasan</h4>
  <p>• Mempartisi coset H lebih lanjut; • Mengalikan banyak kelas; • Memeriksa arah rantai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika K≤H≤G dan indeks yang dipakai finite, setiap koset H terurai menjadi [H:K] koset K; akibatnya indeks berlipat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Partisi tiap koset H menjadi translasi koset K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>G=Z24,H=⟨4⟩,K=⟨12⟩ memberi indeks 4,3,12.</p>

  <h4>Batas Cakupan</h4>
  <p>Rantai containment wajib; contoh G finite Z24,H=⟨4⟩,K=⟨12⟩.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-15B–D dan B12-16A. Menyiapkan perbandingan ukuran B12-16E dan quotient bertingkat Buku 14. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>D. Indeks tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Jangan membagi simbol tak hingga secara informal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan [Z:{0}] infinite melalui koset singleton sambil membedakannya dari [Z:2Z]=2.</p>

  <h4>Poin bahasan</h4>
  <p>• Menyusun kelas singleton; • Membuktikan banyak kelas tak terbatas; • Menolak rasio infinity informal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subgroup {0} dalam Z aditif, g+{0}={g} bagi semua g∈Z; untuk 2Z hanya ada kelas genap dan ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar kelas singleton untuk menunjukkan ketakhinggaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan [Z:2Z]=2 dan [Z:{0}].</p>

  <h4>Batas Cakupan</h4>
  <p>Z infinite; simbol ∞ tidak dibagi atau dibatalkan seperti integer pada rumus Lagrange.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-05F, B12-14A dan B12-16A. Menyiapkan batas finite B12-17A; bukan teori kardinal infinite. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>E. Rekonstruksi ukuran dari indeks</h3></summary>

  <p><strong>Catatan:</strong> Data ukuran baru sah jika subgrup memang ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan card(G)=30 dari subgroup finite berukuran6 dan lima koset, dengan menyebut dua alasan penghitungan.</p>

  <h4>Poin bahasan</h4>
  <p>• Memastikan kelas disjoint; • Memakai bijeksi ukuran; • Mengalikan banyak kelas dengan ukuran kelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H≤G dengan H finite dan [G:H] finite, card(G)=[G:H]card(H).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan finiteness lalu hitung besaran yang hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika card(H)=6 dan indeks 5, card(G)=30.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan H dan data indeks diasumsikan sah; tidak membangun grup hanya dari dua angka.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-15B–D dan B12-16A. Menyiapkan theorem B12-17A; klasifikasi grup orde30 Buku 16. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teorema Lagrange dan akibat langsung</h2></summary>

<p><strong>Catatan:</strong> Teorema menghitung partisi, bukan menjamin semua ukuran subgrup tersedia.</p>

  <details>
  <summary><h3>A. Bukti Lagrange</h3></summary>

  <p><strong>Catatan:</strong> Kesimpulan pembagian bergantung kedua lemma koset.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan Lagrange dengan menyatukan partisi koset dan bijeksi ukuran, sehingga card(H) membagi card(G).</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan union disjoint; • Membuktikan ukuran kelas seragam; • Menurunkan divisibility integer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk G grup finite dan H≤G, card(G)=[G:H]card(H); karena indeks integer positif, card(H) membagi card(G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan koset disjoint dan bijeksi ukuran dari bab terdahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tulis alasan card(H) membagi card(G) tanpa menghitung tiap unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>G finite dan H nonempty subgroup; normalitas tidak diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-15A–D dan B12-16A. Menyiapkan B12-17B–D; converse umum tidak termasuk theorem dan diuji B12-17E. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>B. Orde unsur membagi orde grup</h3></summary>

  <p><strong>Catatan:</strong> Arah implikasi pembagian tidak boleh dibalik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan Lagrange pada ⟨a⟩ dan menolak kemungkinan unsur orde4 dalam grup orde15.</p>

  <h4>Poin bahasan</h4>
  <p>• Memverifikasi subgroup pangkat; • Menghitung ukurannya dari periode; • Memakai divisibility.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G finite dan a∈G, maka ord(a)=card(⟨a⟩) dan ord(a) membagi card(G); ⟨a⟩={a^k:k∈Z}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan pangkat membentuk subgrup lalu hitung kardinalitasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grup orde 15 tidak mempunyai unsur orde 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Harus memakai periode minimum; tidak mengasumsikan setiap pembagi ukuran G terwujud sebagai orde unsur.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-08C–D, B12-13E dan B12-17A. Menyiapkan B12-17C serta rumus gcd pada Buku 13. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>C. Pangkat universal grup hingga</h3></summary>

  <p><strong>Catatan:</strong> Pangkat ini tidak selalu orde terkecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan a^card(G)=e bagi setiap a dalam grup finite tanpa menganggap card(G) sebagai orde minimum.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih orde d unsur; • Memakai card(G)=kd; • Menyederhanakan pangkat bertingkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk G finite dan semua a∈G, a^card(G)=e karena ord(a) membagi card(G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ord(a) membagi card(G).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grup orde 8, setiap a memenuhi a⁸=e.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku sebagai pernyataan eksponen integer ketika G infinite; pangkat tersebut dapat jauh lebih besar daripada ord(a).</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-07D, B12-08C dan B12-17B. Menyiapkan batas eksponen pada Buku 16; tidak membuktikan theorem aritmetika Fermat di sini. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>D. Grup berorde prima</h3></summary>

  <p><strong>Catatan:</strong> Argumen tidak mengklasifikasi grup orde komposit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan setiap unsur nonidentitas pada grup orde prima p membangkitkan seluruh grup.</p>

  <h4>Poin bahasan</h4>
  <p>• Membatasi orde oleh pembagi p; • Menolak orde1; • Mencocokkan ukuran subgroup dan induk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika card(G)=p prima dan a∈G\{e}, maka ord(a)=p dan ⟨a⟩=G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lagrange membatasi orde a menjadi 1 atau p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa grup orde 7 dibangkitkan unsur nonidentitas mana pun.</p>

  <h4>Batas Cakupan</h4>
  <p>p prime dan G finite; hasil tidak diperluas ke orde composite atau dipakai sebagai converse Lagrange umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-05E, B12-08A dan B12-17B. Menyiapkan cyclic groups Buku 13; klasifikasi simple abelian Buku 16. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

  <details>
  <summary><h3>E. Syarat perlu bukan cukup</h3></summary>

  <p><strong>Catatan:</strong> Tidak mengganti celah logis dengan contoh grup siklik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kesimpulan divisibility dari klaim existence subgroup dan mengenali A4 sebagai kandidat penguji converse.</p>

  <h4>Poin bahasan</h4>
  <p>• Menuliskan arah theorem; • Merumuskan converse yang tidak dijamin; • Menetapkan tugas lanjutan pada A4.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lagrange memberi implikasi H≤G finite ⇒ card(H) membagi card(G); converse akan menuntut subgroup untuk setiap pembagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pernyataan, kebalikan dan data yang belum cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Orde6 membagi12, tetapi pada A4 tidak ada subgroup orde6; pembuktiannya ditempatkan B16-16A setelah normalitas dan peta quotient tersedia.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan permutasi/normalitas yang belum dipelajari; proof A4 tanpa subgroup orde6 ditempatkan B16-16A.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-17A Rumus &amp; prosedur. Menyiapkan Cauchy B16-10A sebagai hasil existence berbeda, bukan pembuktian ulang batas Lagrange. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Cosets and the Theorem of Lagrange".</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Penyelesaian masalah struktur dasar</h2></summary>

<p><strong>Catatan:</strong> Evaluasi akhir meminta sertifikat alasan, bukan hanya jawaban numerik.</p>

  <details>
  <summary><h3>A. Mendeteksi invers yang salah urutan</h3></summary>

  <p><strong>Catatan:</strong> Menemukan baris salah lebih informatif daripada menyatakan salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan baris pertukaran faktor tidak sah pada invers a⁻¹b⁻¹ dan memverifikasi perbaikan b⁻¹a⁻¹.</p>

  <h4>Poin bahasan</h4>
  <p>• Mengalikan kandidat salah; • Menandai pertukaran tersembunyi; • Menguji kandidat urutan balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk grup umum dan semua a,b∈G, kandidat invers harus memenuhi dua produk identitas; rumus sah ialah (ab)⁻¹=b⁻¹a⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kandidat a⁻¹b⁻¹ dengan ab dan tunjukkan langkah tidak sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan kandidat b⁻¹a⁻¹ pada matriks shear.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan pasangan noncommute agar tandingan bermakna; jangan memilih hanya angka rasional perkalian yang commute.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-02B, B12-04D dan B12-11D. Menyiapkan kecermatan urutan komposisi Buku 13; bukan pengulangan bukti inverse sebagai tujuan baru. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>B. Menyaring data subgrup</h3></summary>

  <p><strong>Catatan:</strong> Tidak mungkin berbeda dari belum terbukti ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak data subgroup orde4 pada grup orde18 sebelum mencoba mencari generator.</p>

  <h4>Poin bahasan</h4>
  <p>• Memastikan data subgroup dan finite; • Menguji pembagian integer; • Memisahkan mustahil dari belum ditemukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika G finite dan H≤G, card(H) harus pembagi card(G); 4 tidak membagi18.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Lagrange sebelum mencari generator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika card(G)=18, klaim card(H)=4 mustahil.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini perlu, bukan cukup; subgroup ukuran pembagi tidak otomatis ada.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-17A dan B12-17E. Menyiapkan penyaringan Sylow Buku 16 tanpa memakainya lebih awal. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>C. Sertifikat subgrup dari selisih</h3></summary>

  <p><strong>Catatan:</strong> Satu unsur hilang dapat merusak closure.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan sertifikat lengkap {0,3,6,9}≤Z12 dan saksi gagalnya {0,3,6}.</p>

  <h4>Poin bahasan</h4>
  <p>• Menyatakan nonempty; • Menguji semua bentuk selisih; • Menemukan satu hasil yang hilang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H={3k mod12:k∈Z}, x−y tetap kelipatan3 modulo12 bagi semua x,y∈H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan tak kosong dan seluruh selisih kembali ke H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan {0,3,6} yang gagal untuk 0−3.</p>

  <h4>Batas Cakupan</h4>
  <p>Induk Z12 aditif; saksi0−3=9 menggugurkan kandidat yang tidak memuat9.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-09C dan B12-12B. Menyiapkan pemeriksaan kernel Buku 14; bukan klasifikasi seluruh subgroup Z12. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>D. Gabungan subgrup bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Argumen kontradiksi menjelaskan kegagalan gabungan umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan H∪K subgroup iff salah satu terkandung pada yang lain dengan kontradiksi memakai unsur silang.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih h∈H\K dan k∈K\H; • Menguji produk hk; • Membuktikan dua arah criterion.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H,K≤G, H∪K≤G ekuivalen H⊆K atau K⊆H; jika hk ada dalam H atau K maka salah satu pilihan unsur dipatahkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil h di luar K dan k di luar H; uji hk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada 2Z dan 3Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Induk sama dan kedua set sudah subgroup; tidak menyimpulkan aturan untuk union arbitrary sets.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12B dan B12-13C. Menyiapkan pemisahan union dari pembangkitan Buku 13 dan lattice subgroups Buku 33. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

  <details>
  <summary><h3>E. Rangkai aksioma sampai indeks</h3></summary>

  <p><strong>Catatan:</strong> Urutan pembuktian mencegah penggunaan kesimpulan sebagai asumsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan rangkaian alasan operasi→subgroup→koset→indeks pada H={0,4,8} tanpa memakai kesimpulan sebagai asumsi.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa gerbang struktur; • Menuliskan bijeksi dan partisi; • Menilai konsistensi hasil indeks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada G=Z12 aditif dan H={0,4,8}, indeks4 diperoleh dari empat kelas masing-masing berukuran3, bukan dari tebakan generator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiap gerbang sebelum memakai rumus ukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun bukti H={0,4,8}≤Z12 dan indeksnya 4 dari operasi awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh alasan memakai fondasi yang sudah dibuktikan; tidak menggunakan normalitas, homomorfisme, aksi atau Sylow sebagai jalan pintas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B12-12B, B12-15B–D dan B12-17A. Menyiapkan pemakaian siklik Buku 13; prosedur ini evaluasi sertifikat, bukan theorem baru. Sumber: Thomas W. Judson, Abstract Algebra, Edisi 2024, bab "Groups".</p>

  </details>

</details>
