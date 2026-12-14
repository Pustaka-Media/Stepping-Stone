<h1>Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean</h1>
<h2>Daftar Bab Buku 33</h2>
<details>
<summary><h2>Bab 1: Poset dan order sebelum operasi</h2></summary>
  <p><strong>Catatan:</strong> Batas: teori kisi dan kisi terurut — distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika sederhana di Buku 32; ordinal serta kardinal milik Logika Matematika; kisi untuk kripto di Buku 37. Hasse diagram hanya mewakili relation, tidak menggantikan definisinya. Definisi Bab: (P, ≤) reflexive, antisymmetric, transitive; x&lt;y berarti≤ dan≠. Batas Bab: Tanpa ordinal/kardinal atau geometric kisis untuk kripto Buku37.</p>

  <details>
  <summary><h3>A. Uji tiga aksioma order</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Uji tiga aksioma urutan memeriksa • membedakan refleksivitas, antisimetri, transitivitas; • mencari pasangan/triple gagal; • menulis himpunan pembawa. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan refleksivitas, antisimetri, transitivitas dan mencari pasangan/triple gagal pada unit Uji tiga aksioma urutan.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan refleksivitas, antisimetri, transitivitas; • mencari pasangan/triple gagal; • menulis himpunan pembawa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Poset (P,≤) memiliki relasi refleksif, antisimetris, dan transitif; x&lt;y berarti x≤y dan x≠y. Pertanyaan yang dijawab pada unit Uji tiga aksioma urutan: membedakan refleksivitas, antisimetri, transitivitas. Notasi lokal: P bilangan bulat positif, a≤b iff a∣b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∣a;dua divisibilities a∣b,b∣a memaksa a=b oleh positivity. Contoh kerja: Relasi habis-bagi pada poset bilangan bulat positif,tetapi pada semua integers hanya praurutan sebelum hasil bagi associates. 2) a∣b∣c memberi a∣c dengan multiplying quotients;untuk semua bilangan bulat,1 dan−1 melanggar antisimetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P={1,2,3,6} dengan relasi a≤b jika a membagi b, berlaku 2≤6 dan 3≤6. Setiap a membagi dirinya; jika a membagi b dan b membagi a untuk bilangan positif, maka a=b; dan jika a|b serta b|c, maka a|c. Pada bilangan bulat tak nol, 1|-1 dan -1|1 tetapi 1≠-1, sehingga antisimetri gagal. Latihan: apakah relasi membagi pada {1,2,4,8} merupakan urutan parsial? Kunci: ya, ketiga aksioma terpenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Uji tiga aksioma urutan: • membedakan refleksivitas, antisimetri, transitivitas; • mencari pasangan/triple gagal; • menulis himpunan pembawa. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-01B, B33-01C, B33-01D, B33-01E; Keterkaitan: Pada B33-01B (Comparable dan chain), pembaca perlu memeriksa x≤y atau y≤x; bekal dari B33-01A ialah membedakan refleksivitas, antisimetri, transitivitas. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>B. Comparable dan chain</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Comparable dan rantai: • memeriksa x≤y atau y≤x; • mendefinisikan rantai himpunan bagian; • membedakan parsial dan urutan total. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah a∣b atau b∣a dan memeriksa alasannya pada “Sebanding dan rantai”.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa x≤y atau y≤x; • mendefinisikan rantai himpunan bagian; • membedakan parsial dan urutan total</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Comparable dan rantai: memeriksa x≤y atau y≤x. Notasi lokal: a, b himpunan pembagi 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah a∣b atau b∣a. Contoh kerja: himpunan pembagi 12 mempunyai 2 dan 3 tak sebanding. 2) Pada 2,3,keduanya gagal sehingga tak sebanding;rantai adalah himpunan bagian dengan setiap pasangan sebanding,bukan seluruh poset otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, 2 dan 3 tidak sebanding karena 2 tidak membagi 3 dan 3 tidak membagi 2. Sebaliknya, {1,2,4,12} adalah rantai karena setiap dua anggotanya sebanding. Rantai maksimal pada poset pembagi 12 antara lain {1,2,4,12} dan {1,3,6,12}. Latihan: apakah {1,2,6} rantai? Kunci: ya, sebab 1|2|6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Comparable dan rantai, terutama • memeriksa x≤y atau y≤x; • mendefinisikan rantai himpunan bagian; • membedakan parsial dan urutan total. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A; Pemakai: B33-01C, B33-01D, B33-01E; Keterkaitan: Pada B33-01C (Minimal bukan least), pembaca perlu membedakan tiada unsur strictly below dan berada di bawah semua; bekal dari B33-01B ialah memeriksa x≤y atau y≤x. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>C. Minimal bukan least</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Minimal bukan terkecil: • membedakan tiada unsur lebih kecil secara ketat dan berada di bawah semua; • memberi dua minima; • terkecil bila ada unik. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan tiada unsur lebih kecil secara ketat dan berada di bawah semua dan memberi dua minima pada unit Minimal bukan terkecil.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan tiada unsur lebih kecil secara ketat dan berada di bawah semua; • memberi dua minima; • terkecil bila ada unik</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Minimal bukan terkecil: membedakan tiada unsur lebih kecil secara ketat dan berada di bawah semua. Notasi lokal: P={a, b}, a, b tak sebanding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tidak ada unsur lebih kecil secara ketat a maupun b,jadi keduanya minimal. Contoh kerja: Poset dua tak sebanding unsur punya dua minimal,tanpa terkecil; uji relasi P={a, b} dan catat asumsi yang dipakai. 2) terkecil harus≤keduanya,tetapi tidak ada kandidat;terkecil bila ada unik oleh antisimetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil P={a,b,c} dengan a&lt;c dan b&lt;c, sedangkan a dan b tidak sebanding. Tidak ada unsur di bawah a atau b, sehingga keduanya minimal. Tidak ada unsur yang berada di bawah semua anggota P; jadi P tidak memiliki unsur terkecil, walaupun c adalah unsur terbesar. Latihan: tambahkan d dengan d&lt;a dan d&lt;b. Kunci: d menjadi unsur terkecil dan satu-satunya unsur minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • membedakan tiada unsur lebih kecil secara ketat dan berada di bawah semua; • memberi dua minima; • terkecil bila ada unik. Tujuan unit adalah pembaca dapat membedakan tiada unsur lebih kecil secara ketat dan berada di bawah semua dan memberi dua minima pada unit Minimal bukan terkecil.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B; Pemakai: B33-01D; Keterkaitan: Pada B33-01D (Cover dan diagram), pembaca perlu menghapus refleksif/transitif edges; bekal dari B33-01C ialah membedakan tiada unsur strictly below dan berada di bawah semua. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>D. Cover dan diagram</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari relasi penutup dan diagram, periksa • menghapus refleksif/transitif edges; • menggambar x≺y bila tiada perantara; • merekonstruksi relation melalui lintasan dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat edge x→y ketika x kurang dari y tanpa z satisfying x kurang dari z kurang dari y dan memeriksa alasannya pada “relasi penutup dan diagram”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghapus refleksif/transitif edges; • menggambar x≺y bila tiada perantara; • merekonstruksi relation melalui lintasan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit relasi penutup dan diagram: menghapus refleksif/transitif edges. Notasi lokal: x≺y relasi penutup di berhingga P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan edge x→y ketika x kurang dari y tanpa z satisfying x kurang dari z kurang dari y. Contoh kerja: Pada himpunan pembagi 12,1≺2≺4≺12 dan 1≺3≺6≺12. 2) Setiap relation ketat dapat dipulihkan via berhingga relasi penutup lintasan;hilangkan loops dan transitif edges pada diagram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, relasi relasi penutup adalah 1≺2, 1≺3, 2≺4, 2≺6, 3≺6, 4≺12, dan 6≺12. Relasi 1&lt;4 bukan relasi penutup karena ada 2 di antaranya. Latihan: apakah 2≺6? Kunci: ya, tidak ada pembagi 12 yang berada ketat di antara 2 dan 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada relasi penutup dan diagram ialah • menghapus refleksif/transitif edges; • menggambar x≺y bila tiada perantara; • merekonstruksi relation melalui lintasan. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B, B33-01C; Pemakai: B33-16B; Keterkaitan: Pada B33-16B (Cover criterion finite), pembaca perlu jika j punya unique lower cover c maka proper x kurang dari j berada≤c; bekal dari B33-01D ialah menghapus refleksif/transitif edges. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>E. Order isomorphism</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk isomorfisme urutan: • memeriksa bijection menjaga dan merefleksi≤; • invers monoton; • membedakan bijective monoton umum. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa bijection menjaga dan merefleksi≤ dan invers monoton pada unit urutan isomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa bijection menjaga dan merefleksi≤; • invers monoton; • membedakan bijective monoton umum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit urutan isomorfisme: memeriksa bijection menjaga dan merefleksi≤. Notasi lokal: f anti-rantai dua unsur→rantai C₂ bijection.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) monotonisitas domain hanya mensyaratkan refleksif pasangan,sehingga f monoton. Contoh kerja: identitas anti-rantai dua unsur→rantai C₂ monoton bijective tetapi invers tidak monoton. 2) Invers memetakan ketat rantai pasangan ke tak sebanding points,jadi tidak monoton;bijection monoton belum iso.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Domain A={p,q} adalah anti-rantai, sedangkan B={0,1} dengan 0&lt;1 adalah rantai. Pemetaan f(p)=0 dan f(q)=1 bijektif serta monoton karena di A tidak ada pasangan berbeda yang harus dipertahankan urutannya. Inversnya tidak monoton: 0&lt;1, tetapi p dan q tidak sebanding. Jadi f bukan isomorfisme urutan. Latihan: apakah pemetaan identitas dari rantai {0&lt;1} ke anti-rantai {p,q} monoton? Kunci: tidak, sebab 0&lt;1 tidak dipertahankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan urutan isomorfisme: • memeriksa bijection menjaga dan merefleksi≤; • invers monoton; • membedakan bijective monoton umum. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B; Pemakai: B33-04D; Keterkaitan: Pada B33-04D (Order dari algebra laws), pembaca perlu membuktikan refleksif, antisimetris, transitif relation a∧b=a; bekal dari B33-01E ialah memeriksa bijection menjaga dan merefleksi≤. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Upper bounds dan least bound</h2></summary>
  <p><strong>Catatan:</strong> batas atas terkecil lebih kuat dari maximal atas bound. Definisi Bab: Ub(S)={u:s≤u untuk semua s∈S}; sup S terkecil Ub; inf dual. Batas Bab: keberadaan bounds diperiksa, bukan diasumsikan berhingga berarti kisi.</p>

  <details>
  <summary><h3>A. Menghitung upper bounds</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Menghitung batas-batas atas memeriksa • menelusuri semua kandidat-kandidat≥dua unsur; • mencatat seluruh himpunan; • memisahkan keanggotaan S. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menelusuri semua kandidat-kandidat≥dua unsur dan mencatat seluruh himpunan pada unit Menghitung batas atas.</p>

  <h4>Poin bahasan</h4>
  <p>• menelusuri semua kandidat-kandidat≥dua unsur; • mencatat seluruh himpunan; • memisahkan keanggotaan S</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ub(S)={u:s≤u untuk semua s∈S}; supremum adalah batas atas terkecil dan infimum didefinisikan secara dual. Pertanyaan yang dijawab pada unit Menghitung batas atas: menelusuri semua kandidat-kandidat≥dua unsur. Notasi lokal: Ub{2, 3} di himpunan pembagi 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Scan1,2,3,4,6,12 untuk relasi habis-bagi oleh2 dan 3. Contoh kerja: Batas-batas atas2,3 pada himpunan pembagi 12 ialah 6,12. 2) Candidates6,12;least6 karena6∣12,sementara members input tidak perlu batas-batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P={1,2,3,4,6,12} dengan relasi membagi, batas atas {2,3} adalah unsur yang habis dibagi 2 dan 3, yaitu {6,12}. Karena 6|12, unsur 6 adalah batas atas terkecil; maka sup{2,3}=6. Perhatikan bahwa 2 dan 3 sendiri bukan batas atas. Latihan: tentukan sup{4,6} pada P yang sama. Kunci: satu-satunya batas atasnya 12, sehingga supremumnya 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Menghitung batas atas membatasi analisis pada • menelusuri semua kandidat-kandidat≥dua unsur; • mencatat seluruh himpunan; • memisahkan keanggotaan S. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-02B, B33-02C, B33-02D, B33-02E; Keterkaitan: Pada B33-02B (batas atas terkecil unik), pembaca perlu bila u, v keduanya least, maka u≤v dan v≤u; bekal dari B33-02A ialah menelusuri semua candidates≥dua unsur. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>B. Least upper bound unik</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada batas atas terkecil unik: • bila u, v keduanya terkecil, maka u≤v dan v≤u; • antisimetri memberi kesamaan; • menyatakan keberadaan terpisah. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bila u, v keduanya terkecil, maka u≤v dan v≤u dan antisimetri memberi kesamaan pada unit batas atas terkecil unik.</p>

  <h4>Poin bahasan</h4>
  <p>• bila u, v keduanya terkecil, maka u≤v dan v≤u; • antisimetri memberi kesamaan; • menyatakan keberadaan terpisah</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit batas atas terkecil unik: bila u, v keduanya terkecil, maka u≤v dan v≤u. Notasi lokal: u, v terkecil batas-batas atas S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena u terkecil dan v atas,u≤v. Contoh kerja: bila u,v keduanya terkecil,maka u≤v dan v≤u; antisimetri memberi kesamaan; menyatakan keberadaan terpisah. 2) Karena v terkecil dan u atas,v≤u;antisimetri memberi kesamaan tanpa mengklaim keberadaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, batas atas {2,3} adalah {6,12}; karena 6|12, batas atas terkecilnya 6. Jika u dan v sama-sama batas atas terkecil, maka u≤v dan v≤u, sehingga u=v oleh antisimetri. Latihan: tentukan supremum {3,4}. Kunci: batas atasnya hanya 12, jadi supremumnya 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit batas atas terkecil unik: • bila u, v keduanya terkecil, maka u≤v dan v≤u; • antisimetri memberi kesamaan; • menyatakan keberadaan terpisah. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A; Pemakai: B33-02C, B33-02D, B33-02E; Keterkaitan: Pada B33-02C (batas bawah terbesar), pembaca perlu membalik inequalities batas bawah; bekal dari B33-02B ialah bila u, v keduanya least, maka u≤v dan v≤u. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>C. Greatest lower bound</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi batas bawah terbesar: • membalik inequalities batas bawah; • mencari terbesar kandidat; • memakai uniqueness dual. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membalik inequalities batas bawah dan mencari terbesar kandidat pada unit batas bawah terbesar.</p>

  <h4>Poin bahasan</h4>
  <p>• membalik inequalities batas bawah; • mencari terbesar kandidat; • memakai uniqueness dual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit batas bawah terbesar: membalik inequalities batas bawah. Notasi lokal: Lb{4, 6} di himpunan pembagi 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Common divisors1,2 ialah seluruh batas-batas bawah. Contoh kerja: Inf{4,6}=2 pada himpunan pembagi 12. 2) Karena1∣2,greatest2 dan inf{4,6}=2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pembagi 12, batas bawah {4,6} ialah {1,2}; karena 1|2, batas bawah terbesar adalah 2. Jadi inf{4,6}=2. Latihan: tentukan inf{4,12}. Kunci: 4, sebab 4 membagi 4 dan 12 serta merupakan batas bawah terbesar.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah batas bawah terbesar, terutama • membalik inequalities batas bawah; • mencari terbesar kandidat; • memakai uniqueness dual. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B; Pemakai: B33-02D, B33-02E; Keterkaitan: Pada B33-02D (Bounds subset kosong), pembaca perlu kondisi universal kosong membuat semua unsur upper/batas-batas bawah; bekal dari B33-02C ialah membalik inequalities batas bawah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>D. Bounds subset kosong</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Bounds himpunan bagian kosong, periksa • kondisi universal kosong membuat semua unsur atas/batas-batas bawah; • sup∅=unsur terkecil jika ada; • inf∅=unsur terbesar dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat kondisi universal kosong membuat semua unsur atas/batas-batas bawah dan sup∅=unsur terkecil jika ada pada unit Bounds himpunan bagian kosong.</p>

  <h4>Poin bahasan</h4>
  <p>• kondisi universal kosong membuat semua unsur atas/batas-batas bawah; • sup∅=unsur terkecil jika ada; • inf∅=unsur terbesar</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Bounds himpunan bagian kosong: kondisi universal kosong membuat semua unsur atas/batas-batas bawah. Notasi lokal: S=∅⊆P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap u satisfies semua s≤u secara vacuous,sehingga Ub∅=P dan Lb∅=P. Contoh kerja: kondisi universal kosong membuat semua unsur atas/batas-batas bawah; sup∅=unsur terkecil jika ada; inf∅=unsur terbesar. 2) Sup∅ ialah terkecil P,inf∅ terbesar P,bila endpoints exist.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai P={0&lt;1}, setiap unsur memenuhi pernyataan “untuk semua s∈∅, s≤u” dan “untuk semua s∈∅, u≤s” secara vakum. Jadi Ub(∅)=Lb(∅)=P, sup∅=0 (unsur terkecil), dan inf∅=1 (unsur terbesar). Latihan: pada anti-rantai {a,b}, apakah sup∅ ada? Kunci: tidak, karena tidak ada unsur terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • kondisi universal kosong membuat semua unsur atas/batas-batas bawah; • sup∅=unsur terkecil jika ada; • inf∅=unsur terbesar. Tujuan unit adalah pembaca dapat kondisi universal kosong membuat semua unsur atas/batas-batas bawah dan sup∅=unsur terkecil jika ada pada unit Bounds himpunan bagian kosong.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B, B33-02C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-02D tentang kondisi universal kosong membuat semua unsur upper/batas-batas bawah, subbab berikut B33-02E (Poset tanpa gabung) mengerjakan mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>E. Poset tanpa join</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Poset tanpa join: • mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; • tidak ada batas atas terkecil; • memberi sertifikat. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation dan tidak ada batas atas terkecil pada unit Poset tanpa gabung.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; • tidak ada batas atas terkecil; • memberi sertifikat</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Poset tanpa gabung: mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation. Notasi lokal: P={a, b, dan c, d}, a, b&lt;c, d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ub{a,b}={c,d}. Contoh kerja: Empat unsur a,b&lt;c,d adalah poset bukan kisi. 2) c,d tak sebanding sehingga tidak ada batas atas terkecil;poset ini bukan kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil P={a,b,c,d} dengan a&lt;c, a&lt;d, b&lt;c, dan b&lt;d; tidak ada relasi lain di antara unsur berbeda. Batas atas {a,b} ialah {c,d}. Karena c dan d tidak sebanding, tidak ada batas atas terkecil; gabung a dan b tidak ada. Satu pasangan ini menjadi sertifikat bahwa P bukan kisi. Latihan: tambahkan relasi c&lt;d. Kunci: gabung(a,b)=c.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Poset tanpa join ialah • mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; • tidak ada batas atas terkecil; • memberi sertifikat. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B, B33-02C; Pemakai: B33-03A; Keterkaitan: Pada B33-03A (Menguji kisi finite), pembaca perlu menghitung lower/batas-batas atas semua pairs; bekal dari B33-02E ialah mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Definisi kisi dan contoh</h2></summary>
  <p><strong>Catatan:</strong> Setiap pasangan perlu temu dan gabung; operasi mengikuti urutan. Definisi Bab: L nonempty kisi, a∧b=inf{a, b}, a∨b=sup{a, b}. Batas Bab: gabung bukan otomatis penjumlahan, temu bukan perkalian.</p>

  <details>
  <summary><h3>A. Menguji kisi finite</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Menguji kisi berhingga memeriksa • Memeriksa keberadaan temu dan gabung setiap pasangan; • Mengidentifikasi B₂=P({p,q}) sebagai kisi empat unsur; • Membedakan B₂ dari M₃ yang memiliki lima unsur.. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji kisi berhingga dengan membedakan kisi Boolean B₂ yang memiliki empat unsur dari kisi berlian M₃ yang memiliki lima unsur.</p>

  <h4>Poin bahasan</h4>
  <p>• Memeriksa keberadaan temu dan gabung setiap pasangan; • Mengidentifikasi B₂=P({p,q}) sebagai kisi empat unsur; • Membedakan B₂ dari M₃ yang memiliki lima unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi tak kosong L memiliki a∧b=inf{a,b} dan a∨b=sup{a,b} untuk setiap pasangan a,b∈L. Pertanyaan yang dijawab pada unit Menguji kisi berhingga: menghitung bawah/batas-batas atas semua pasangan. Notasi lokal: Berhingga P dan pasangan(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kisi persegi B₂=P({p,q}) yang memiliki empat unsur untuk contoh kisi Boolean; bedakan dari kisi berlian M₃ yang memiliki lima unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kisi Boolean B₂=P({p,q}) memiliki tepat empat unsur, yaitu ∅, {p}, {q}, dan {p,q}; operasi temu adalah irisan dan gabung adalah gabungan. Untuk {p} dan {q}, temunya ∅ dan gabungnya {p,q}. Jangan menyebut B₂ sebagai M₃: M₃ adalah kisi berlian lima unsur. Latihan: berapa banyak unsur pada B₂ dan M₃? Kunci: B₂ memiliki empat unsur, sedangkan M₃ memiliki lima unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Menguji kisi berhingga: • Memeriksa keberadaan temu dan gabung setiap pasangan; • Mengidentifikasi B₂=P({p,q}) sebagai kisi empat unsur; • Membedakan B₂ dari M₃ yang memiliki lima unsur.. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02E; Pemakai: B33-03B, B33-03C, B33-03D, B33-03E; Keterkaitan: Pada B33-03B (Chain kisi), pembaca perlu memakai min/max untuk tiap pair; bekal dari B33-03A ialah menghitung lower/batas-batas atas semua pairs. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Chain kisi</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada rantai kisi: • memakai min/max untuk tiap pasangan; • membuktikan bound properties; • memperoleh kisi. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai min/max untuk tiap pasangan dan membuktikan bound properties pada unit rantai kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai min/max untuk tiap pasangan; • membuktikan bound properties; • memperoleh kisi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit rantai kisi: memakai min/max untuk tiap pasangan. Notasi lokal: rantai C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk x≤y,min(x,y)=x dan max(x,y)=y. Contoh kerja: Z dengan usual urutan kisi,tanpa unsur terbesar/unsur terkecil. 2) Semua batas-batas bawah pasangan≤x dan semua batas-batas atas≥y,sehingga binary kisi bahkan C=Z tanpa endpoints.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, temu dua unsur adalah nilai yang lebih kecil dan gabungnya nilai yang lebih besar. Maka a∧1=a dan a∨1=1; untuk 0 dan a diperoleh 0∧a=0 serta 0∨a=a. Setiap pasangan memiliki kedua batas tersebut, sehingga C₃ adalah kisi. Latihan: hitung 0∨1 dan a∧a. Kunci: 1 dan a.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit rantai kisi membatasi analisis pada • memakai min/max untuk tiap pasangan; • membuktikan bound properties; • memperoleh kisi. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A; Pemakai: B33-03C; Keterkaitan: Pada B33-03C (Divisor kisi), pembaca perlu memakai gcd sebagai greatest divisor, lcm sebagai least multiple; bekal dari B33-03B ialah memakai min/max untuk tiap pair. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Divisor kisi</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi pembagi kisi: • memakai gcd sebagai terbesar pembagi, lcm sebagai terkecil kelipatan; • membatasi pembagi-pembagi N; • memastikan ketertutupan. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai gcd sebagai terbesar pembagi, lcm sebagai terkecil kelipatan dan membatasi pembagi-pembagi N pada unit pembagi kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai gcd sebagai terbesar pembagi, lcm sebagai terkecil kelipatan; • membatasi pembagi-pembagi N; • memastikan ketertutupan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit pembagi kisi: memakai gcd sebagai terbesar pembagi, lcm sebagai terkecil kelipatan. Notasi lokal: Positive pembagi-pembagi N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) FPB(a,b) membagi keduanya dan setiap pembagi bersama membagi gcd. Contoh kerja: Pada himpunan pembagi 12,4∨6=12,4∧6=2. 2) KPK(a,b) kelipatan keduanya dan membagi setiap common kelipatan;karena a,b∣N,lcm juga∣N,sehingga ketertutupan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂={1,2,3,4,6,12} dengan urutan membagi, temu adalah gcd dan gabung adalah lcm. Untuk 4 dan 6, gcd(4,6)=2 dan lcm(4,6)=12; keduanya berada di D₁₂. Latihan: hitung 2∧3 dan 2∨3 pada D₁₂. Kunci: 1 dan 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit pembagi kisi: • memakai gcd sebagai terbesar pembagi, lcm sebagai terkecil kelipatan; • membatasi pembagi-pembagi N; • memastikan ketertutupan. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A, B33-03B; Pemakai: B33-22A; Keterkaitan: Pada B33-22A (Dossier divisor12), pembaca perlu bangun relation relasi habis-bagi; bekal dari B33-03C ialah memakai gcd sebagai greatest divisor, lcm sebagai least multiple. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Subspace kisi</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari subruang kisi, periksa • irisan terbesar bawah; • sum terkecil atas; • span gabungan bukan gabungan; • menyebut ambient vector space dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat irisan terbesar bawah dan sum terkecil atas pada unit subruang kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• irisan terbesar bawah; • sum terkecil atas; • span gabungan bukan gabungan; • menyebut ambient vector space</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit subruang kisi: irisan terbesar bawah. Notasi lokal: subruang U, W≤V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Irisan memuat setiap common bawah subruang dan contained U,W. Contoh kerja: irisan terbesar bawah; sum terkecil atas; span gabungan bukan gabungan; menyebut ambient vector space. 2) Sum U+W contained setiap common atas subruang dan contains U,W,sehingga gabung,bukan gabungan biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam V=ℚ², tetapkan U=span{(1,0)} dan W=span{(0,1)}. Irisannya hanya {(0,0)}, sehingga U∧W={0}; jumlah U+W=ℚ², sehingga U∨W=ℚ². Gabungan himpunan U∪W bukan subruang karena (1,0)+(0,1)=(1,1) tidak berada di U maupun W. Latihan: tentukan temu dan gabung dua garis yang sama. Kunci: keduanya adalah garis itu sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah subruang kisi, terutama • irisan terbesar bawah; • sum terkecil atas; • span gabungan bukan gabungan; • menyebut ambient vector space. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A; Pemakai: B33-13C; Keterkaitan: Pada B33-13C (Modularity subspaces), pembaca perlu ambil u∈(A+B)∩C, u=a+b, A⊆C; bekal dari B33-03D ialah irisan greatest lower. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Powerset sebagai contoh order</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk himpunan kuasa sebagai contoh urutan: • mengambil inclusion; • temu irisan dan gabung gabungan; • merujuk Boolean structure32 tanpa reproof komplemen. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil inclusion dan temu irisan dan gabung gabungan pada unit himpunan kuasa sebagai contoh urutan.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil inclusion; • temu irisan dan gabung gabungan; • merujuk Boolean structure32 tanpa reproof komplemen</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit himpunan kuasa sebagai contoh urutan: mengambil inclusion. Notasi lokal: himpunan bagian A, B⊆X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) keanggotaan memberi A∩B terbesar common himpunan bagian. Contoh kerja: Fokus bound semantics,bukan operasi proposisi. 2) keanggotaan memberi A∪B terkecil common superset;struktur Boolean lanjut tetap Buku32.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), urutan inklusi memberi {1}∧{2}=∅ dan {1}∨{2}={1,2}. Untuk pasangan {1} dan {1,2}, temu {1} dan gabung {1,2}. Operasi ini adalah irisan dan gabungan himpunan. Latihan: tentukan temu {2} dan {1,2}. Kunci: {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • mengambil inclusion; • temu irisan dan gabung gabungan; • merujuk Boolean structure32 tanpa reproof komplemen. Tujuan unit adalah pembaca dapat mengambil inclusion dan temu irisan dan gabung gabungan pada unit himpunan kuasa sebagai contoh urutan.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02C, B33-03A; Pemakai: B33-18B; Keterkaitan: Pada B33-18B (himpunan kuasa complete), pembaca perlu gabungan arbitrary family least upper; bekal dari B33-03E ialah mengambil inclusion. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Laws kisi dan reconstruction</h2></summary>
  <p><strong>Catatan:</strong> Operasi algebraic dan urutan menentukan satu sama lain. Definisi Bab: ∧, ∨ komutatif, asosiatif, idempoten dan penyerapan; a≤b iff a∧b=a. Batas Bab: Tidak mensyaratkan distributivitas untuk seluruh kisi.</p>

  <details>
  <summary><h3>A. Commutative dan idempotent</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit komutatif dan idempoten memeriksa • memakai uniqueness bounds pada unordered pasangan dan kelas tunggal; • mendapat dua laws; • tidak memakai arithmetic analogy. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai uniqueness bounds pada unordered pasangan dan kelas tunggal dan mendapat dua laws pada unit komutatif dan idempoten.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai uniqueness bounds pada unordered pasangan dan kelas tunggal; • mendapat dua laws; • tidak memakai arithmetic analogy</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi ∧ dan ∨ komutatif, asosiatif, idempoten, serta memenuhi absorpsi; urutan dipulihkan melalui a≤b jika dan hanya jika a∧b=a. Pertanyaan yang dijawab pada unit komutatif dan idempoten: memakai uniqueness bounds pada unordered pasangan dan kelas tunggal. Notasi lokal: GLB(a, b) dan LUB(a, b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) pasangan unordered mempunyai himpunan bounds sama saat input ditukar,sehingga komutatif oleh uniqueness. Contoh kerja: a∨a=a selalu. 2) kelas tunggal pasangan(a,a) punya terbesar bawah dan terkecil atas sama a,sehingga idempoten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, operasi gabung komutatif dan idempoten: 2∨3=lcm(2,3)=6=3∨2, serta 4∨4=4. Operasi temu juga idempoten: 6∧6=6. Latihan: hitung 3∧2 dan 3∧3. Kunci: 1 dan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada komutatif dan idempoten ialah • memakai uniqueness bounds pada unordered pasangan dan kelas tunggal; • mendapat dua laws; • tidak memakai arithmetic analogy. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-04B, B33-04C, B33-04D, B33-04E; Keterkaitan: Pada B33-04B (Associative bounds), pembaca perlu kedua grouping gabung mempunyai batas-batas atas sama triple; bekal dari B33-04A ialah memakai uniqueness bounds pada unordered pair dan singleton. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Associative bounds</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada asosiatif bounds: • kedua grouping gabung mempunyai batas-batas atas sama triple; • uniqueness memberi kesamaan; • dual temu. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat kedua grouping gabung mempunyai batas-batas atas sama triple dan uniqueness memberi kesamaan pada unit asosiatif bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• kedua grouping gabung mempunyai batas-batas atas sama triple; • uniqueness memberi kesamaan; • dual temu</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit asosiatif bounds: kedua grouping gabung mempunyai batas-batas atas sama triple. Notasi lokal: (a∨b)∨c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batas atas grouping iff batas atas a,b,c. Contoh kerja: kedua grouping gabung mempunyai batas-batas atas sama triple; uniqueness memberi kesamaan; dual temu. 2) a∨(b∨c) punya same atas-bound himpunan dan terkecil property,sehingga kesamaan;membalik urutan memberi temu associativity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, hitung (0∨a)∨1=a∨1=1 dan 0∨(a∨1)=0∨1=1. Kedua pengelompokan mempunyai batas atas terkecil yang sama, yaitu 1. Secara umum, kedua ekspresi merupakan batas atas terkecil dari {x,y,z}, sehingga sama oleh keunikan. Latihan: hitung (1∧a)∧0 dan 1∧(a∧0). Kunci: keduanya 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan asosiatif bounds: • kedua grouping gabung mempunyai batas-batas atas sama triple; • uniqueness memberi kesamaan; • dual temu. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A; Pemakai: B33-04C, B33-04D, B33-04E; Keterkaitan: Pada B33-04C (Absorption dari inequality), pembaca perlu a∧b≤a; bekal dari B33-04B ialah kedua grouping gabung mempunyai batas-batas atas sama triple. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Absorption dari inequality</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi penyerapan dari inequality: • a∧b≤a; • gabung dengan a menghasilkan a; • dual untuk temu. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat a∧b≤a dan gabung dengan a menghasilkan a pada unit penyerapan dari inequality.</p>

  <h4>Poin bahasan</h4>
  <p>• a∧b≤a; • gabung dengan a menghasilkan a; • dual untuk temu</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit penyerapan dari inequality: a∧b≤a. Notasi lokal: a∧b≤a≤a∨b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a batas bawah terbesar dirinya dengan a∨b,sehingga a∧(a∨b)=a. Contoh kerja: a∧b≤a; gabung dengan a menghasilkan a; dual untuk temu. 2) a batas atas terkecil dirinya dengan a∧b,sehingga a∨(a∧b)=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, 2∧3=gcd(2,3)=1. Maka 2∨(2∧3)=lcm(2,1)=2, sesuai hukum penyerapan. Secara dual, 2∧(2∨3)=gcd(2,6)=2. Latihan: hitung 4∨(4∧6) dan 4∧(4∨6). Kunci: keduanya 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit penyerapan dari inequality membatasi analisis pada • a∧b≤a; • gabung dengan a menghasilkan a; • dual untuk temu. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A, B33-04B; Pemakai: B33-04D, B33-04E; Keterkaitan: Pada B33-04D (Order dari algebra laws), pembaca perlu membuktikan refleksif, antisimetris, transitif relation a∧b=a; bekal dari B33-04C ialah a∧b≤a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Order dari algebra laws</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari urutan dari algebra laws, periksa • membuktikan refleksif, antisimetris, transitif relation a∧b=a; • memakai penyerapan untuk gabung criterion; • memulihkan bounds dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan refleksif, antisimetris, transitif relation a∧b=a dan memakai penyerapan untuk gabung criterion pada unit urutan dari algebra laws.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan refleksif, antisimetris, transitif relation a∧b=a; • memakai penyerapan untuk gabung criterion; • memulihkan bounds</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit urutan dari algebra laws: membuktikan refleksif, antisimetris, transitif relation a∧b=a. Notasi lokal: a≤b iff a∧b=a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Idempotence,commutativity,associativity membuktikan refleksif,antisimetris,transitif relation. Contoh kerja: Lengkapi terbesar-bawah bukti yang source jadikan latihan. 2) penyerapan memberi equivalent gabung criterion;setiap x≤a,b satisfies x∧(a∧b)=x,sehingga operasi recover bounds.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan x≤y jika x∧y=x. Refleksivitas mengikuti x∧x=x. Jika x∧y=x dan y∧x=y, komutativitas memberi x=y. Jika x∧y=x dan y∧z=y, asosiativitas memberi x∧z=(x∧y)∧z=x∧(y∧z)=x∧y=x; jadi transitif. Latihan: apakah a≤1 menurut definisi? Kunci: ya, sebab a∧1=a.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit urutan dari algebra laws: • membuktikan refleksif, antisimetris, transitif relation a∧b=a; • memakai penyerapan untuk gabung criterion; • memulihkan bounds. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01E, B33-04A, B33-04B, B33-04C; Pemakai: B33-04E; Keterkaitan: Pada B33-04E (Monotonicity kisi), pembaca perlu a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; bekal dari B33-04D ialah membuktikan refleksif, antisimetris, transitif relation a∧b=a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Monotonicity kisi</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk monotonisitas kisi: • a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; • memakai bounds; • membedakan kesamaan. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan monotonisitas operasi kisi dari pelestarian operasi operasi oleh peta antar kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; • memakai bounds; • membedakan kesamaan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit monotonisitas kisi: a≤b memberi a∧c≤b∧c dan a∨c≤b∨c. Notasi lokal: a≤b, c fixed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧c batas bawah b,c,maka a∧c≤b∧c. Contoh kerja: a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; memakai bounds; membedakan kesamaan. 2) b∨c batas atas a,c,maka a∨c≤b∨c;inequalities tidak harus kesamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, 2≤6. Dengan c=4, diperoleh 2∧4=2 dan 6∧4=2, sehingga 2∧4≤6∧4; juga 2∨4=4≤12=6∨4. Ini mengilustrasikan monotonisitas peta x↦x∧c dan x↦x∨c. Latihan: gunakan 3≤12 dan c=4. Kunci: 3∧4=1≤4=12∧4, serta 3∨4=12=12∨4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah monotonisitas kisi, terutama • a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; • memakai bounds; • membedakan kesamaan. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A, B33-04B, B33-04C, B33-04D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-04E tentang a≤b memberi a∧c≤b∧c dan a∨c≤b∨c, subbab berikut B33-05A (Poset dual) mengerjakan memeriksa axioms reversed order; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Duality dan order reversal</h2></summary>
  <p><strong>Catatan:</strong> dual theorem menukar terbesar dan terkecil secara sistematis. Definisi Bab: Lop memakai≥; meet_Lop=join_L dan sebaliknya. Batas Bab: Anti-isomorfisme tidak sama monoton isomorfisme.</p>

  <details>
  <summary><h3>A. Poset dual</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Poset dual memeriksa • memeriksa axioms reversed urutan; • membalik diagram; • maximal menjadi minimal. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi poset dual dan memeriksa perubahan peran minimal, maksimal, terkecil, dan terbesar.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa axioms reversed urutan; • membalik diagram; • maximal menjadi minimal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi dual Lᵒᵖ memakai urutan terbalik; temu pada Lᵒᵖ adalah gabung pada L dan sebaliknya. Pertanyaan yang dijawab pada unit Poset dual: memeriksa axioms reversed urutan. Notasi lokal: P^op relation x≤op y iff y≤P x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) membalik refleksif pasangan,antisimetri pasangan,dan transitif triple untuk mendapat aksioma yang sama. Contoh kerja: terkecil L menjadi terbesar Lop. 2) Unsur maximal P menjadi minimal P^op;himpunan pembawa tidak berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset pembagi 18, urutan asal adalah membagi. Unsur terbesar asal ialah 18, sehingga menjadi unsur terkecil pada urutan dual. Unsur terkecil asal 1 menjadi unsur terbesar pada dual. Latihan: tentukan unsur minimal poset dual pembagi 18. Kunci: hanya 18, karena 18 adalah unsur terbesar pada poset asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • memeriksa axioms reversed urutan; • membalik diagram; • maximal menjadi minimal. Tujuan unit adalah pembaca mampu mengonstruksi poset dual dan memeriksa perubahan peran minimal, maksimal, terkecil, dan terbesar.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-05B, B33-05C, B33-05D, B33-05E; Keterkaitan: Pada B33-05B (Lattice dual), pembaca perlu menunjukkan bounds dual memberi operasi tertukar; bekal dari B33-05A ialah memeriksa axioms reversed order. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Lattice dual</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada kisi dual: • menunjukkan bounds dual memberi operasi tertukar; • menurunkan dual laws; • mempertahankan himpunan pembawa. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan operasi kisi dual dari pertukaran batas atas dan batas bawah.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan bounds dual memberi operasi tertukar; • menurunkan dual laws; • mempertahankan himpunan pembawa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit kisi dual: menunjukkan bounds dual memberi operasi tertukar. Notasi lokal: L^op bounds.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Common lowers di opposite ialah common uppers original. Contoh kerja: himpunan pembagi 12 dual via d↦12/d sebagai anti-isomorfisme. 2) Jadi meet_op=join_L dan join_op=meet_L;d↦12/d reverses relasi habis-bagi pada himpunan pembagi 12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₈, temu asal 6 dan 9 adalah gcd=3, sedangkan gabung asal adalah lcm=18. Pada kisi dual, temu menjadi gabung asal dan gabung menjadi temu asal; jadi 6∧ᵈ9=18 dan 6∨ᵈ9=3. Latihan: hitung 2∧ᵈ6 dan 2∨ᵈ6. Kunci: 6 dan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada kisi dual ialah • menunjukkan bounds dual memberi operasi tertukar; • menurunkan dual laws; • mempertahankan himpunan pembawa. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A; Pemakai: B33-05C, B33-05D, B33-05E; Keterkaitan: Pada B33-05C (Proof dual yang sah), pembaca perlu menukar inequalities, temu/gabung, upper/lower; bekal dari B33-05B ialah menunjukkan bounds dual memberi operasi tertukar. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Proof dual yang sah</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi bukti dual yang sah: • menukar inequalities, temu/gabung, atas/bawah; • menjaga quantifiers; • menghasilkan theorem dual. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip dualitas pada seluruh rangkaian argumen beserta quantifier dan hipotesisnya.</p>

  <h4>Poin bahasan</h4>
  <p>• menukar inequalities, temu/gabung, atas/bawah; • menjaga quantifiers; • menghasilkan theorem dual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit bukti dual yang sah: menukar inequalities, temu/gabung, atas/bawah. Notasi lokal: dual transformation bukti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Replace setiap≤ dengan≥,∧ dengan∨,dan bawah/terbesar dengan atas/terkecil. Contoh kerja: dual sembarang temu ketertutupan menjadi sembarang gabung ketertutupan pada interior operators. 2) Quantifiers dan domains tetap;apply theorem di opposite kisi untuk membuktikan dual statement.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, temu dual adalah lcm. Maka (2∧ᵈ3)∧ᵈ4=lcm(lcm(2,3),4)=lcm(6,4)=12, sedangkan 2∧ᵈ(3∧ᵈ4)=lcm(2,lcm(3,4))=lcm(2,12)=12. Latihan: verifikasi komutativitas temu dual untuk 2 dan 6. Kunci: kedua urutan memberi lcm(2,6)=6.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan bukti dual yang sah: • menukar inequalities, temu/gabung, atas/bawah; • menjaga quantifiers; • menghasilkan theorem dual. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B; Pemakai: B33-05E; Keterkaitan: Pada B33-05E (Counterexample transfer dual), pembaca perlu membalik poset tanpa gabung menjadi tanpa temu; bekal dari B33-05C ialah menukar inequalities, temu/gabung, upper/lower. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Self-dual contoh</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari swadual contoh, periksa • Mendefinisikan C(A)=U∖A; • Membuktikan A⊆B mengakibatkan C(B)⊆C(A); • Memverifikasi C²(A)=A. dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun anti-isomorfisme eksplisit melalui komplemen pada himpunan kuasa dan membuktikan bahwa pemetaan tersebut membalik urutan.</p>

  <h4>Poin bahasan</h4>
  <p>• Mendefinisikan C(A)=U∖A; • Membuktikan A⊆B mengakibatkan C(B)⊆C(A); • Memverifikasi C²(A)=A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit swadual contoh: memberi eksplisit anti-isomorfisme pada himpunan kuasa via komplemen. Notasi lokal: C:P(X)→P(X), C(A)=X\A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika A⊆B, setiap unsur di U∖B juga berada di U∖A, sehingga C(B)⊆C(A). 2) C(C(A))=A membuktikan C bijektif dan inversnya sama dengan C. 3) Karena arah inklusi berbalik, C adalah anti-isomorfisme urutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({u,v,w}), definisikan C(A)=U∖A. Karena {u}⊆{u,v}, citranya memenuhi C({u,v})={w}⊆{v,w}=C({u}); arah inklusi berbalik. Peta C adalah involusi, sebab C(C(A))=A. Latihan: tentukan C({v}). Kunci: {u,w}; menerapkan C sekali lagi menghasilkan {v}.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit swadual contoh membatasi analisis pada • Mendefinisikan C(A)=U∖A; • Membuktikan A⊆B mengakibatkan C(B)⊆C(A); • Memverifikasi C²(A)=A.. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-05D tentang memberi explicit anti-isomorfisme pada himpunan kuasa via complement, subbab berikut B33-05E (Counterexample transfer dual) mengerjakan membalik poset tanpa gabung menjadi tanpa temu; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Counterexample transfer dual</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Counterexample transfer dual: • membalik poset tanpa gabung menjadi tanpa temu; • saksi tetap dilabeli; • memisahkan dua failures. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan counterexample ketiadaan gabung menjadi counterexample ketiadaan temu dengan label elemen yang tetap.</p>

  <h4>Poin bahasan</h4>
  <p>• membalik poset tanpa gabung menjadi tanpa temu; • saksi tetap dilabeli; • memisahkan dua failures</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Counterexample transfer dual: membalik poset tanpa gabung menjadi tanpa temu. Notasi lokal: P={a, b&lt;c, d}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Original pasangan a,b tanpa gabung karena tak sebanding minimal uppers c,d. Contoh kerja: Poset a,b&lt;c,d tidak punya gabung(a,b) dan temu(c,d); uji relasi P={a, b&lt;c, d} dan catat asumsi yang dipakai. 2) membalik urutan membuat a,b tanpa temu;labels sama tetapi arah relation reversed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset P={p,q,c,d} dengan p&lt;c,d dan q&lt;c,d serta c,d tidak sebanding, pasangan p,q tidak mempunyai gabung. Pada dual, pasangan p,q tidak mempunyai temu karena batas bawah dualnya adalah batas atas asal {c,d}, yang tidak memiliki unsur terkecil pada urutan asal. Latihan: apa saksi kegagalan gabung p,q pada poset asal? Kunci: batas atas c dan d tidak sebanding, sehingga tidak ada batas atas terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Counterexample transfer dual: • membalik poset tanpa gabung menjadi tanpa temu; • saksi tetap dilabeli; • memisahkan dua failures. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B, B33-05C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-05E tentang membalik poset tanpa gabung menjadi tanpa temu, subbab berikut B33-06A (Closure subkisi) mengerjakan menguji inherited operasi semua pairs; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Subkisi dan interval</h2></summary>
  <p><strong>Catatan:</strong> Subposet yang kisi secara internal belum tentu subkisi. Definisi Bab: S subkisi bila tertutup inherited∧, ∨; interval[a, b]={x:a≤x≤b}. Batas Bab: BoundS bisa berbeda dari boundL; empty himpunan bagian tidak dianggap kisi.</p>

  <details>
  <summary><h3>A. Closure subkisi</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit penutupan subkisi memeriksa • menguji inherited operasi semua pasangan; • restriction memenuhi laws; • membedakan urutan-only condition. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gcd/lcm semua six unordered berbeda pasangan dan memeriksa alasannya pada “Ketertutupan subkisi”.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji inherited operasi semua pasangan; • restriction memenuhi laws; • membedakan urutan-only condition</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subkisi S tertutup terhadap operasi temu dan gabung warisan; interval [a,b]={x:a≤x≤b} memakai operasi yang sama. Pertanyaan yang dijawab pada unit penutupan subkisi: menguji inherited operasi semua pasangan. Notasi lokal: S={1, 2, 6, 12} himpunan pembagi 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compute gcd/lcm semua six unordered berbeda pasangan. Contoh kerja: {1,2,6,12} tertutup gcd/lcm di himpunan pembagi 12; uji relasi S={1, 2, 6, 12} dan catat asumsi yang dipakai. 2) Semua results di S,sehingga inherited operasi closed dan identities kisi restricted.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi pembagi 12, ambil S={1,2,6,12}. Untuk pasangan 2,6 diperoleh temu 2 dan gabung 6; untuk 2,12 diperoleh 2 dan 12; untuk 6,12 diperoleh 6 dan 12. Pasangan dengan 1 juga menghasilkan salah satu anggota S. Jadi S tertutup terhadap gcd dan lcm dan merupakan subkisi. Latihan: apakah {1,2,4,12} tertutup? Kunci: ya, gcd dan lcm setiap pasangan tetap di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah penutupan subkisi, terutama • menguji inherited operasi semua pasangan; • restriction memenuhi laws; • membedakan urutan-only condition. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-06B, B33-06C, B33-06D, B33-06E; Keterkaitan: Pada B33-06B (Internal kisi bukan subkisi), pembaca perlu mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; bekal dari B33-06A ialah menguji inherited operasi semua pairs. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Internal kisi bukan subkisi</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Internal kisi bukan subkisi: • mengambil himpunan bagian{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; • internal join1 berbeda inherited{1, 2}; • menolak subkisi. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil himpunan bagian{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2} dan internal join1 berbeda inherited{1, 2} pada unit Internal kisi bukan subkisi.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil himpunan bagian{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; • internal join1 berbeda inherited{1, 2}; • menolak subkisi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Internal kisi bukan subkisi: mengambil himpunan bagian{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}. Notasi lokal: S={∅, {1}, {2}, {1, 2, 3}}⊆P({1, 2, 3}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Internal gabung singleton1,singleton2 ialah unsur terbesar{1,2,3}. Contoh kerja: Internal diamond4 masih kisi dengan induced urutan. 2) Ambient gabung{1,2} tidak di S,sehingga induced-poset kisi bukan subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), ambil S={∅,{1},{2},{1,2,3}}. Dengan urutan inklusi, S adalah diamond dan merupakan kisi internal: temu {1} dan {2} ialah ∅, sedangkan gabung internalnya ialah {1,2,3}. Namun gabung warisan di kisi induk adalah {1,2}, yang tidak berada di S. Karena operasi gabung tidak diwarisi, S bukan subkisi. Latihan: sebutkan temu warisan {1} dan {2}. Kunci: ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • mengambil himpunan bagian{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; • internal join1 berbeda inherited{1, 2}; • menolak subkisi. Tujuan unit adalah pembaca dapat mengambil himpunan bagian{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2} dan internal join1 berbeda inherited{1, 2} pada unit Internal kisi bukan subkisi.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A; Pemakai: B33-06E; Keterkaitan: Pada B33-06E (Union subkisi dapat gagal), pembaca perlu memilih dua subkisis dengan cross gabung di luar gabungan; bekal dari B33-06B ialah mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Interval tertutup</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Interval tertutup: • untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b; • memperoleh interval subkisi; • unsur terkecil a, unsur terbesar b. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b dan memperoleh interval subkisi pada unit Interval tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b; • memperoleh interval subkisi; • unsur terkecil a, unsur terbesar b</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Interval tertutup: untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b. Notasi lokal: [a, b] interval L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk x,y interval,a batas bawah pasangan memberi a≤x∧y,dan x∧y≤b. Contoh kerja: untuk x,y∈[a,b],bounds a≤x∧y dan x∨y≤b; memperoleh interval subkisi; unsur terkecil a,unsur terbesar b; uji relasi y∈[a, b] dan catat asumsi yang dipakai. 2) b batas atas pasangan memberi x∨y≤b,dan a≤x∨y,sehingga interval closed,unsur terkecil a/unsur terbesar b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, interval [2,12]={2,4,6,12}. Untuk 4 dan 6, temu gcd=2 dan gabung lcm=12; keduanya masih berada dalam interval. Secara umum, jika 2≤x,y≤12, maka 2≤gcd(x,y) dan lcm(x,y)≤12. Jadi interval tertutup terhadap kedua operasi. Latihan: tentukan temu dan gabung 4,12. Kunci: 4 dan 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Interval tertutup ialah • untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b; • memperoleh interval subkisi; • unsur terkecil a, unsur terbesar b. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A; Pemakai: B33-06D; Keterkaitan: Pada B33-06D (Intersection subkisis), pembaca perlu ketertutupan terjaga irisan nonempty; bekal dari B33-06C ialah untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Intersection subkisis</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Intersection subkisis, periksa • ketertutupan terjaga irisan nonempty; • memakai generated subkisi irisan semua containing A; • L kandidat dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat ketertutupan terjaga irisan nonempty dan memakai generated subkisi irisan semua containing A pada unit Intersection subkisis.</p>

  <h4>Poin bahasan</h4>
  <p>• ketertutupan terjaga irisan nonempty; • memakai generated subkisi irisan semua containing A; • L kandidat</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Intersection subkisis: ketertutupan terjaga irisan nonempty. Notasi lokal: Family Si subkisis containing A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x,y di irisan membuat operasi berada setiap Si,sehingga closed. Contoh kerja: ketertutupan terjaga irisan nonempty; memakai generated subkisi irisan semua containing A; L kandidat. 2) Irisan kandidat-kandidat containing A ialah subkisi minimum;L kandidat memastikan family tidak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, S₁={0,a,1} dan S₂={0,b,1} masing-masing subkisi rantai. Irisannya {0,1}, yang tetap tertutup terhadap temu dan gabung. Secara umum, jika x,y berada di setiap Sᵢ, maka x∧y dan x∨y juga berada di setiap Sᵢ; keduanya berada di irisan. Latihan: tentukan S₁∩S₂. Kunci: {0,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Intersection subkisis: • ketertutupan terjaga irisan nonempty; • memakai generated subkisi irisan semua containing A; • L kandidat. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A, B33-06C; Pemakai: B33-06E; Keterkaitan: Pada B33-06E (Union subkisi dapat gagal), pembaca perlu memilih dua subkisis dengan cross gabung di luar gabungan; bekal dari B33-06D ialah ketertutupan terjaga irisan nonempty. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Union subkisi dapat gagal</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Union subkisi dapat gagal: • memilih dua subkisis dengan cross gabung di luar gabungan; • menulis pasangan saksi; • membedakan rantai gabungan. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih dua subkisis dengan cross gabung di luar gabungan dan menulis pasangan saksi pada unit Union subkisi dapat gagal.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih dua subkisis dengan cross gabung di luar gabungan; • menulis pasangan saksi; • membedakan rantai gabungan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Union subkisi dapat gagal: memilih dua subkisis dengan cross gabung di luar gabungan. Notasi lokal: S={∅, {1}}, T={∅, {2}} di P({1, 2}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masing-masing rantai closed inherited∩,∪. Contoh kerja: Di P({1,2}),{∅,{1}} dan{∅,{2}} gabungan tidak closed gabung; uji relasi S={∅, {1}} dan catat asumsi yang dipakai. 2) Cross gabung{1}∨{2}={1,2} tidak di gabungan,sehingga gabungan gagal subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), S₁={∅,{1},{1,2,3}} dan S₂={∅,{2},{1,2,3}} adalah subkisi rantai. Gabung keduanya memuat {1} dan {2}, tetapi gabung warisannya {1,2} tidak berada dalam S₁∪S₂. Jadi gabungan dua subkisi tidak harus menjadi subkisi. Latihan: apakah irisan S₁∩S₂ subkisi? Kunci: ya, {∅,{1,2,3}} tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Union subkisi dapat gagal membatasi analisis pada • memilih dua subkisis dengan cross gabung di luar gabungan; • menulis pasangan saksi; • membedakan rantai gabungan. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A, B33-06B, B33-06D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-06E tentang memilih dua subkisis dengan cross gabung di luar gabungan, subbab berikut B33-07A (Product bounds) mengerjakan memeriksa componentwise temu/gabung memenuhi universal bounds; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Product dan kisi maps</h2></summary>
  <p><strong>Catatan:</strong> Product urutan menghasilkan operasi per koordinat. Definisi Bab: L×M urutan per coordinate; f kisi hom bila menjaga binary∧, ∨. Batas Bab: Preserving0, 1 tambahan untuk berbatas hom, bukan otomatis.</p>

  <details>
  <summary><h3>A. Product bounds</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Product bounds memeriksa • memeriksa componentwise temu/gabung memenuhi universal bounds; • memperoleh kisi; • menghitung ukuran berhingga. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa componentwise temu/gabung memenuhi universal bounds dan memperoleh kisi pada unit Product bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa componentwise temu/gabung memenuhi universal bounds; • memperoleh kisi; • menghitung ukuran berhingga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk L×M diurutkan per koordinat; homomorfisme kisi mempertahankan operasi biner ∧ dan ∨. Pertanyaan yang dijawab pada unit Product bounds: memeriksa componentwise temu/gabung memenuhi universal bounds. Notasi lokal: L×M coordinate urutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) (a∧b,c∧d) batas bawah terbesar pasangan karena properties tiap coordinate. Contoh kerja: rantai C₂×rantai C₃ punya6 unsur. 2) gabung per koordinat dual;berhingga himpunan pembawa size∣L∣∣M∣.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₃, dengan C₂={0&lt;1} dan C₃={0&lt;a&lt;1}, ambil x=(1,a) dan y=(0,1). Operasi koordinat memberi x∧y=(0,a) dan x∨y=(1,1). Produk memiliki 2×3=6 unsur. Latihan: hitung (0,1)∧(1,a). Kunci: (0,a).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Product bounds: • memeriksa componentwise temu/gabung memenuhi universal bounds; • memperoleh kisi; • menghitung ukuran berhingga. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-07B, B33-07C, B33-07D, B33-07E; Keterkaitan: Pada B33-07B (Projection hom), pembaca perlu menunjukkan πL, πM menjaga operasi; bekal dari B33-07A ialah memeriksa componentwise temu/gabung memenuhi universal bounds. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Projection hom</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Projection hom: • menunjukkan πL, πM menjaga operasi; • projection onto; • menentukan fibers. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan projection ke coordinate temu/gabung dan dapat operasi images dan memeriksa alasannya pada “Projection hom”.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan πL, πM menjaga operasi; • projection onto; • menentukan fibers</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Projection hom: menunjukkan πL, πM menjaga operasi. Notasi lokal: πL:L×M→L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Apply projection ke coordinate temu/gabung dan dapat operasi images. Contoh kerja: Projection product berbeda dari urutan embedding. 2) Setiap a punya prapeta(a,m0),sehingga onto;serat a ialah{a}×M,bukan kelas tunggal umumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₃, ambil (0,a) dan (1,0). Temunya (min(0,1),min(a,0))=(0,0), sedangkan gabungnya (max(0,1),max(a,0))=(1,a). Operasi produk dihitung pada setiap koordinat. Latihan: hitung (0,1)∨(1,a). Kunci: (1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Projection hom, terutama • menunjukkan πL, πM menjaga operasi; • projection onto; • menentukan fibers. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A; Pemakai: B33-07C, B33-07E; Keterkaitan: Pada B33-07C (Diagonal embedding), pembaca perlu mengirim x↦(x, x); bekal dari B33-07B ialah menunjukkan πL, πM menjaga operasi. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Diagonal embedding</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Diagonal embedding: • mengirim x↦(x, x); • menjaga temu/gabung dan merefleksi urutan; • mengidentifikasi diagonal subkisi. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengirim x↦(x, x) dan menjaga temu/gabung dan merefleksi urutan pada unit Diagonal embedding.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim x↦(x, x); • menjaga temu/gabung dan merefleksi urutan; • mengidentifikasi diagonal subkisi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Diagonal embedding: mengirim x↦(x, x). Notasi lokal: Δ:L→L×L, x↦(x, x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Δ(a∧b)=Δa∧Δb,gabung serupa. Contoh kerja: Pada L×L,bukan semua pasangan di diagonal; uji relasi x↦(x, x) dan catat asumsi yang dipakai. 2) Δa≤Δb iff a≤b,sehingga injektif urutan-reflecting hom dan citra diagonal subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C₃={0&lt;a&lt;1}, definisikan δ(x)=(x,x) pada C₃×C₃. Maka δ(a∨1)=δ(1)=(1,1)=δ(a)∨δ(1), dan δ(a∧1)=δ(a)=(a,a)=δ(a)∧δ(1). Jika δ(x)≤δ(y), maka x≤y pada setiap koordinat. Jadi δ injektif, mempertahankan operasi, dan citranya diagonal {(0,0),(a,a),(1,1)} adalah subkisi. Latihan: hitung δ(0). Kunci: (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • mengirim x↦(x, x); • menjaga temu/gabung dan merefleksi urutan; • mengidentifikasi diagonal subkisi. Tujuan unit adalah pembaca dapat mengirim x↦(x, x) dan menjaga temu/gabung dan merefleksi urutan pada unit Diagonal embedding.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Lattice embedding), pembaca perlu hom injektif merefleksi order dari temu equality; bekal dari B33-07C ialah mengirim x↦(x, x). Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Map monotone belum hom</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Map monoton belum hom, periksa • memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari ketat case; • membedakan pelestarian operasi dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai bounds hanya memberi f(a∧b)≤fa∧fb dan mencari ketat case pada unit Map monoton belum hom.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari ketat case; • membedakan pelestarian operasi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Map monoton belum hom: memakai bounds hanya memberi f(a∧b)≤fa∧fb. Notasi lokal: f:diamond4→rantai C₂, f0=fa=fb=0, f1=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebanding pasangan memiliki monoton images,sehingga f monoton. Contoh kerja: Dari diamond4 ke rantai C₂,kirim0,a,b ke0 dan 1 ke1; gabung(a,b) tidak preserved. 2) f(a∨b)=1 tetapi fa∨fb=0,menolak hom;bound inequalities saja belum kesamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari kisi Boolean B₂={0,a,b,1} ke rantai C₂={0&lt;1}, tetapkan f(0)=f(a)=f(b)=0 dan f(1)=1. Peta ini monoton, tetapi tidak mempertahankan gabung: a∨b=1 sehingga f(a∨b)=1, sedangkan f(a)∨f(b)=0. Latihan: bandingkan f(a∧b) dengan f(a)∧f(b). Kunci: keduanya 0; temu terpelihara pada pasangan ini, tetapi gabung gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Map monoton belum hom ialah • memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari ketat case; • membedakan pelestarian operasi. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Lattice embedding), pembaca perlu hom injektif merefleksi order dari temu equality; bekal dari B33-07D ialah memakai bounds hanya memberi f(a∧b)≤fa∧fb. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Lattice embedding</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk kisi embedding: • hom injektif merefleksi urutan dari temu kesamaan; • citra subkisi; • memberi criterion. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat hom injektif merefleksi urutan dari temu kesamaan dan citra subkisi pada unit kisi embedding.</p>

  <h4>Poin bahasan</h4>
  <p>• hom injektif merefleksi urutan dari temu kesamaan; • citra subkisi; • memberi criterion</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit kisi embedding: hom injektif merefleksi urutan dari temu kesamaan. Notasi lokal: f injektif kisi hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) fa≤fb memberi f(a∧b)=fa∧fb=fa. Contoh kerja: hom injektif merefleksi urutan dari temu kesamaan; citra subkisi; memberi criterion. 2) keinjektifan memaksa a∧b=a,sehingga a≤b;citra closed operasi,maka embedding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemetaan e:D₆→P({2,3}) mengirim 1↦∅, 2↦{2}, 3↦{3}, dan 6↦{2,3}. Karena gcd menjadi irisan dan lcm menjadi gabungan, e mempertahankan temu dan gabung serta injektif; ini merupakan penyematan kisi yang berbeda dari penyematan diagonal pada B33-07C. Latihan: tentukan e(6) dan e(2∨3). Kunci: keduanya {2,3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan kisi embedding: • hom injektif merefleksi urutan dari temu kesamaan; • citra subkisi; • memberi criterion. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B, B33-07C, B33-07D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-07E tentang hom injektif merefleksi order dari temu equality, subbab berikut B33-08A (relasi kernel equivalence) mengerjakan equality image refleksif, symmetric, transitif; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Homomorphism, quotient target dan kernels</h2></summary>
  <p><strong>Catatan:</strong> relasi inti adalah kongruensi, berbeda dari kernel0 Boolean. Definisi Bab: f:L→M kisi hom; kerpair={(a, b):fa=fb}; citra subkisi. Batas Bab: kisi umum tidak punya scalar subtraction atau zero inti criterion.</p>

  <details>
  <summary><h3>A. Kernel pair equivalence</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit inti pasangan equivalence memeriksa • kesamaan citra refleksif, symmetric, transitif; • compatibility karena f menjaga operasi; • menyebut kongruensi. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat kesamaan citra refleksif, symmetric, transitif dan compatibility karena f menjaga operasi pada unit relasi inti equivalence.</p>

  <h4>Poin bahasan</h4>
  <p>• kesamaan citra refleksif, symmetric, transitif; • compatibility karena f menjaga operasi; • menyebut kongruensi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme kisi f:L→M, pasangan inti ialah {(a,b):f(a)=f(b)} dan citra f merupakan subkisi. Pertanyaan yang dijawab pada unit relasi inti equivalence: kesamaan citra refleksif, symmetric, transitif. Notasi lokal: aθb iff fa=fb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kesamaan images equivalence relation. Contoh kerja: kesamaan citra refleksif,symmetric,transitif; compatibility karena f menjaga operasi; menyebut kongruensi. 2) If aθa′,bθb′,f(a∧b)=fa∧fb=fa′∧fb′ dan gabung serupa;θ kongruensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Definisikan π:C₂×C₂→C₂ dengan π(x,y)=x. Relasi inti-pasangan memenuhi (x,y)~(x′,y′) jika dan hanya jika π(x,y)=π(x′,y′), yaitu x=x′. Kelasnya {(0,0),(0,1)} dan {(1,0),(1,1)}; kelas-kelas ini kompatibel dengan temu dan gabung koordinat. Latihan: apakah (0,1)~(0,0)? Kunci: ya, karena koordinat pertama sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit inti pasangan equivalence membatasi analisis pada • kesamaan citra refleksif, symmetric, transitif; • compatibility karena f menjaga operasi; • menyebut kongruensi. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-08B, B33-08C, B33-08D, B33-08E; Keterkaitan: Pada B33-08B (Image hom subkisi), pembaca perlu mengambil fa, fb; bekal dari B33-08A ialah equality image refleksif, symmetric, transitif. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Image hom subkisi</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada citra hom subkisi: • mengambil fa, fb; • gabung citra f(a∨b), temu citra f(a∧b); • menutup citra. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil fa, fb dan gabung citra f(a∨b), temu citra f(a∧b) pada unit citra hom subkisi.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil fa, fb; • gabung citra f(a∨b), temu citra f(a∧b); • menutup citra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit citra hom subkisi: mengambil fa, fb. Notasi lokal: Im f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk u=fa,v=fb,u∧v=f(a∧b) dan u∨v=f(a∨b). Contoh kerja: citra mungkin tidak memuat unsur terkecil ambient bila hom bukan berbatas. 2) Kedua results dalam citra,sehingga citra subkisi dengan inherited urutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, tulis d=2ᵅ3ᵝ dan definisikan π(d)=α. Peta π:D₁₂→C₃ mempertahankan gcd dan lcm karena eksponen faktor 2 pada gcd/lcm masing-masing adalah minimum/maksimum. Peta ini surjektif ke {0,1,2}. Latihan: hitung π(12) dan π(6). Kunci: 2 dan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit citra hom subkisi: • mengambil fa, fb; • gabung citra f(a∨b), temu citra f(a∧b); • menutup citra. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A; Pemakai: B33-08C, B33-08D, B33-08E; Keterkaitan: Pada B33-08C (Bijective hom inverse), pembaca perlu memakai unique preimages; bekal dari B33-08B ialah mengambil fa, fb. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Bijective hom inverse</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Bijective hom inverse: • Memilih prapeta tunggal untuk setiap unsur kodomain; • Menggunakan pelestarian operasi oleh f; • Membuktikan bahwa f⁻¹ mempertahankan temu dan gabung.. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa invers dari homomorfisme kisi bijektif juga mempertahankan temu dan gabung.</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih prapeta tunggal untuk setiap unsur kodomain; • Menggunakan pelestarian operasi oleh f; • Membuktikan bahwa f⁻¹ mempertahankan temu dan gabung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Bijective hom inverse: memakai prapeta tunggal. Notasi lokal: f bijective kisi hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil u,v di kodomain dan tetapkan a=f⁻¹(u), b=f⁻¹(v). 2) Karena f homomorfisme, f(a∧b)=u∧v dan f(a∨b)=u∨v. 3) Bijektivitas memberi f⁻¹(u∧v)=a∧b dan f⁻¹(u∨v)=a∨b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Definisikan f:P({1,2})→D₆ dengan f(∅)=1, f({1})=2, f({2})=3, f({1,2})=6. Peta ini bijektif dan mempertahankan irisan/gabungan sebagai gcd/lcm. Inversnya mengirim 1↦∅, 2↦{1}, 3↦{2}, 6↦{1,2}; f⁻¹(2∧3)=f⁻¹(1)=∅={1}∩{2}=f⁻¹(2)∧f⁻¹(3). Latihan: hitung f⁻¹(6). Kunci: {1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Bijective hom inverse, terutama • Memilih prapeta tunggal untuk setiap unsur kodomain; • Menggunakan pelestarian operasi oleh f; • Membuktikan bahwa f⁻¹ mempertahankan temu dan gabung.. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B; Pemakai: B33-08E; Keterkaitan: Pada B33-08E (Zero kernel tidak cukup), pembaca perlu dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1; bekal dari B33-08C ialah memakai unique preimages. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Constant map hom</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Constant map hom, periksa • constant c menjaga binary temu/gabung karena idempotence; • map monoton; • tidak berbatas pada tak trivial target dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat constant c menjaga binary temu/gabung karena idempotence dan map monoton pada unit Constant map hom.</p>

  <h4>Poin bahasan</h4>
  <p>• constant c menjaga binary temu/gabung karena idempotence; • map monoton; • tidak berbatas pada tak trivial target</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Constant map hom: constant c menjaga binary temu/gabung karena idempotence. Notasi lokal: f(x)=c constant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(x∧y)=c=c∧c dan f(x∨y)=c=c∨c. Contoh kerja: constant c menjaga binary temu/gabung karena idempotence; map monoton; tidak berbatas pada tak trivial target. 2) Jadi binary hom meski f0=f1=c,tidak preserving two berbeda target bounds.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sembarang kisi L dan M serta c∈M, tetapkan f(x)=c untuk semua x∈L. Maka f(x∧y)=c=c∧c=f(x)∧f(y), dan f(x∨y)=c=c∨c=f(x)∨f(y). Jadi f homomorfisme kisi. Namun jika homomorfisme harus mempertahankan 0 dan 1, syarat tambahan c=0_M=1_M diperlukan. Latihan: apakah peta konstan pada kisi dua unsur mempertahankan batas? Kunci: tidak, kecuali target satu unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • constant c menjaga binary temu/gabung karena idempotence; • map monoton; • tidak berbatas pada tak trivial target. Tujuan unit adalah pembaca dapat constant c menjaga binary temu/gabung karena idempotence dan map monoton pada unit Constant map hom.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-08D tentang constant c menjaga binary temu/gabung karena idempotence, subbab berikut B33-08E (Zero kernel tidak cukup) mengerjakan dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Zero kernel tidak cukup</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Zero inti tidak cukup: • dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1; • min/max terjaga dan kernel0={0}; • map tetap tidak injektif. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1 dan min/max terjaga dan kernel0={0} pada unit Zero inti tidak cukup.</p>

  <h4>Poin bahasan</h4>
  <p>• dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1; • min/max terjaga dan kernel0={0}; • map tetap tidak injektif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Zero inti tidak cukup: dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1. Notasi lokal: f:C3→C2, f0=0, fa=f1=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) monoton rantai map mempertahankan min/max,sehingga kisi hom. Contoh kerja: dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂,tetapkan f0=0,fa=f1=1; min/max terjaga dan kernel0={0}; map tetap tidak injektif. 2) Zero inti{0},tetapi fa=f1 dengan a≠1;criterion Boolean tidak berlaku di kisi umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1} dan C₂={0&lt;1}, tetapkan f(0)=0, f(a)=1, f(1)=1. Karena kedua rantai memakai operasi min dan maks, f mempertahankan temu serta gabung. Pra-citra 0 adalah {0}, tetapi f(a)=f(1), sehingga f tidak injektif. Jadi inti nol tidak cukup menjamin injektivitas pada semua kisi. Latihan: tentukan f(a∧1). Kunci: f(a)=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Zero inti tidak cukup ialah • dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1; • min/max terjaga dan kernel0={0}; • map tetap tidak injektif. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B, B33-08C; Pemakai: B33-10C; Keterkaitan: Pada B33-10C (First isomorfisme kisi), pembaca perlu mendefinisikan [a]↦fa; bekal dari B33-08E ialah dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f0=0, fa=f1=1. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Congruence sebagai relation compatible</h2></summary>
  <p><strong>Catatan:</strong> Equivalence relation harus compatible dengan kedua operasi. Definisi Bab: θ equivalence, aθa′ dan bθb′⇒(a∧b)θ(a′∧b′), (a∨b)θ(a′∨b′). Batas Bab: konveks classes perlu, tetapi tidak cukup sendiri untuk sembarang kisi kongruensi.</p>

  <details>
  <summary><h3>A. Identity dan universal congruence</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit identitas dan universal kongruensi memeriksa • Menuliskan Δ_L dan ∇_L secara eksplisit; • Menentukan kelas ekuivalensi masing-masing; • Menjelaskan L/Δ_L≅L dan bahwa L/∇_L memiliki satu unsur.. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kongruensi identitas dan kongruensi universal, lalu menentukan bentuk kisi hasil bagi untuk masing-masing relasi.</p>

  <h4>Poin bahasan</h4>
  <p>• Menuliskan Δ_L dan ∇_L secara eksplisit; • Menentukan kelas ekuivalensi masing-masing; • Menjelaskan L/Δ_L≅L dan bahwa L/∇_L memiliki satu unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi θ adalah relasi ekuivalensi yang kompatibel dengan temu dan gabung. Kongruensi identitas Δ_L={(x,x):x∈L} hanya menghubungkan unsur dengan dirinya sendiri. Kongruensi universal ∇_L=L×L menghubungkan setiap pasangan unsur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan Δ_L={(x,x):x∈L} dan ∇_L=L×L. 2) Δ_L memiliki kelas kelas tunggal sehingga L/Δ_L≅L; ∇_L memiliki satu kelas sehingga L/∇_L adalah kisi satu unsur. 3) Periksa kompatibilitas kedua relasi dengan temu dan gabung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, kongruensi identitas Δ={(0,0),(a,a),(1,1)} mempunyai tiga kelas kelas tunggal dan hasil bagi C₃/Δ isomorfik dengan C₃. Kongruensi universal ∇=C₃×C₃ mempunyai satu kelas, sehingga C₃/∇ adalah kisi satu unsur. Keduanya kompatibel dengan temu dan gabung. Latihan: berapa kelas C₃/Δ dan C₃/∇? Kunci: masing-masing tiga kelas dan satu kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan identitas dan universal kongruensi: • Menuliskan Δ_L dan ∇_L secara eksplisit; • Menentukan kelas ekuivalensi masing-masing; • Menjelaskan L/Δ_L≅L dan bahwa L/∇_L memiliki satu unsur.. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-09B, B33-09C, B33-09D, B33-09E; Keterkaitan: Pada B33-09B (Convexity classes), pembaca perlu jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; bekal dari B33-09A ialah memeriksa dua extreme relations. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>B. Convexity classes</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Convexity classes: • jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; • memakai transitivitas; • memperoleh interval ketertutupan. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c dan memakai transitivitas pada unit Convexity classes.</p>

  <h4>Poin bahasan</h4>
  <p>• jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; • memakai transitivitas; • memperoleh interval ketertutupan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Convexity classes: jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c. Notasi lokal: a≤b≤c, aθc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compatibility gabung b memberi a∨b=b θc∨b=c. Contoh kerja: jika a≤b≤c dan aθc,maka b=a∨b θc∨b=c; memakai transitivitas; memperoleh interval ketertutupan. 2) Transitivitas dengan aθc memberi aθb,sehingga kelas konveks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₄={0&lt;a&lt;b&lt;1}, partisi dengan kelas {0,a,b} dan {1} memiliki kelas yang konveks. Jika 0≤a≤b dan 0 setara dengan b, maka kompatibilitas gabung dengan a memberi 0∨a setara dengan b∨a, yaitu a setara dengan b. Karena itu seluruh unsur di antara anggota satu kelas ikut berada di kelas tersebut. Latihan: apakah kelas {0,b} konveks? Kunci: tidak, karena a berada di antaranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Convexity classes membatasi analisis pada • jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; • memakai transitivitas; • memperoleh interval ketertutupan. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A; Pemakai: B33-09C, B33-09D, B33-09E; Keterkaitan: Pada B33-09C (Intersection congruences), pembaca perlu equivalence dan compatibility terjaga irisan; bekal dari B33-09B ialah jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>C. Intersection congruences</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Intersection kongruensi: • equivalence dan compatibility terjaga irisan; • generated kongruensi irisan containing pasangan; • kandidat universal. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat equivalence dan compatibility terjaga irisan dan generated kongruensi irisan containing pasangan pada unit Intersection kongruensi.</p>

  <h4>Poin bahasan</h4>
  <p>• equivalence dan compatibility terjaga irisan; • generated kongruensi irisan containing pasangan; • kandidat universal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Intersection kongruensi: equivalence dan compatibility terjaga irisan. Notasi lokal: Family θi kongruensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Irisan equivalence relations tetap equivalence. Contoh kerja: equivalence dan compatibility terjaga irisan; generated kongruensi irisan containing pasangan; kandidat universal. 2) Compatibility berlaku di setiap θi,jadi irisan kongruensi;generated pasangan gunakan irisan containing kandidat-kandidat,universal kandidat ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, relasi identitas Δ dan relasi universal ∇ adalah kongruensi. Irisannya Δ∩∇=Δ, yang tetap relasi ekuivalensi dan kompatibel dengan temu serta gabung. Secara umum, pasangan yang setara menurut irisan berarti setara di setiap kongruensi; kompatibilitas operasi berlaku di setiap anggota keluarga, maka berlaku di irisan. Latihan: tentukan Δ∩∇. Kunci: Δ.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Intersection kongruensi: • equivalence dan compatibility terjaga irisan; • generated kongruensi irisan containing pasangan; • kandidat universal. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B; Pemakai: B33-09E; Keterkaitan: Pada B33-09E (kongruensi product example), pembaca perlu memakai same first coordinate pada L×M; bekal dari B33-09C ialah equivalence dan compatibility terjaga irisan. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>D. Chain interval partition</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari rantai interval partition, periksa • membuktikan partition rantai berhingga ke konveks blocks compatible min/max; • menghasilkan hasil bagi rantai; • memberi nonconvex failure dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan partition rantai berhingga ke konveks blocks compatible min/max dan menghasilkan hasil bagi rantai pada unit rantai interval partition.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan partition rantai berhingga ke konveks blocks compatible min/max; • menghasilkan hasil bagi rantai; • memberi nonconvex failure</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit rantai interval partition: membuktikan partition rantai berhingga ke konveks blocks compatible min/max. Notasi lokal: Berhingga rantai partition konveks blocks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x≤y,min/max images blocks mengikuti block urutan,independent wakil-wakil. Contoh kerja: rantai C₃ punya empat kongruensi. 2) Nonconvex partition{{0,1},{a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, partisi {{0,a},{1}} memiliki blok konveks dan menghasilkan rantai hasil bagi dua unsur. Partisi {{0,1},{a}} tidak konveks. Selain itu, jika 0 setara dengan 1, kompatibilitas temu dengan a menuntut 0∧a=0 setara dengan 1∧a=a; partisi itu harus menyatukan a juga. Latihan: apakah {{0},{a,1}} konveks? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah rantai interval partition, terutama • membuktikan partition rantai berhingga ke konveks blocks compatible min/max; • menghasilkan hasil bagi rantai; • memberi nonconvex failure. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B; Pemakai: B33-22C; Keterkaitan: Pada B33-22C (Dossier kongruensi hasil bagi), pembaca perlu collapse interval rantai C₃; bekal dari B33-09D ialah membuktikan partition chain berhingga ke convex blocks compatible min/max. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>E. Congruence product example</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk kongruensi product contoh: • memakai same first coordinate pada L×M; • compatibility per koordinat; • menghubungkan projection inti. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai same first coordinate pada L×M dan compatibility per koordinat pada unit kongruensi product contoh.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai same first coordinate pada L×M; • compatibility per koordinat; • menghubungkan projection inti</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit kongruensi product contoh: memakai same first coordinate pada L×M. Notasi lokal: θ pada L×M same first coordinate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kesamaan first coordinate equivalence. Contoh kerja: Classes semua{a}×M. 2) operasi first-coordinate only depend first inputs,sehingga θ kongruensi dan projection relasi inti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₂, proyeksi π(x,y)=x memiliki kelas ekuivalensi {(0,0),(0,1)} dan {(1,0),(1,1)}. Setiap kelas memuat tepat dua unsur. Karena operasi produk dihitung per koordinat, kesamaan koordinat pertama kompatibel dengan temu dan gabung. Latihan: berapa anggota setiap kelas π? Kunci: dua unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • memakai same first coordinate pada L×M; • compatibility per koordinat; • menghubungkan projection inti. Tujuan unit adalah pembaca dapat memakai same first coordinate pada L×M dan compatibility per koordinat pada unit kongruensi product contoh.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B, B33-09C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-09E tentang memakai same first coordinate pada L×M, subbab berikut B33-10A (Well-defined operations classes) mengerjakan memakai kongruensi compatibility; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Quotient kisi dan first iso</h2></summary>
  <p><strong>Catatan:</strong> urutan hasil bagi didefinisikan operasi, bukan membandingkan sembarang wakil. Definisi Bab: L/θ classes, [a]∧[b]=[a∧b], [a]∨[b]=[a∨b]; urutan[A]≤[B] iff[A]∧[B]=[A]. Batas Bab: Representativewise urutan sembarang tidak terdefinisi dengan baik.</p>

  <details>
  <summary><h3>A. Well-defined operations classes</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit terdefinisi dengan baik operasi classes memeriksa • memakai kongruensi compatibility; • menunjukkan hasil independent dua wakil; • menurunkan laws kisi. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai kongruensi compatibility dan menunjukkan hasil independent dua wakil pada unit terdefinisi dengan baik operasi classes.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai kongruensi compatibility; • menunjukkan hasil independent dua wakil; • menurunkan laws kisi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi hasil bagi L/θ, [a]∧[b]=[a∧b] dan [a]∨[b]=[a∨b]; urutan kelas ditentukan oleh [A]∧[B]=[A]. Pertanyaan yang dijawab pada unit terdefinisi dengan baik operasi classes: memakai kongruensi compatibility. Notasi lokal: [a]θ operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila aθa′ dan bθb′,compatibility memberi[a∧b]=[a′∧b′] dan gabung analogous. Contoh kerja: kesamaan kelas membutuhkan θ,bukan kesamaan wakil. 2) Identities kisi descend classwise,sehingga hasil bagi terdefinisi dengan baik kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, ambil kongruensi θ dengan kelas {0,a} dan {1}. Operasi kelas terdefinisi: [0]∨[a]=[0∨a]=[a]=[0], sebab 0 θ a. Mengganti wakil 0 dengan a tidak mengubah kelas hasil. Kompatibilitas θ menjamin sifat ini untuk semua wakil, sehingga operasi pada L/θ tidak bergantung pada pilihan wakil. Latihan: hitung [0]∧[1]. Kunci: [0].</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada terdefinisi dengan baik operasi classes ialah • memakai kongruensi compatibility; • menunjukkan hasil independent dua wakil; • menurunkan laws kisi. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-10B, B33-10C, B33-10D, B33-10E; Keterkaitan: Pada B33-10B (Order hasil bagi), pembaca perlu menggunakan algebra-to-order theorem; bekal dari B33-10A ialah memakai kongruensi compatibility. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>B. Order quotient</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada urutan hasil bagi: • menggunakan algebra-to-urutan theorem; • membuktikan projection monoton; • tidak mensyaratkan semua wakil sebanding. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan algebra-to-urutan theorem dan membuktikan projection monoton pada unit urutan hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• menggunakan algebra-to-urutan theorem; • membuktikan projection monoton; • tidak mensyaratkan semua wakil sebanding</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit urutan hasil bagi: menggunakan algebra-to-urutan theorem. Notasi lokal: [A]≤[B] iff[A]∧[B]=[A].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kisi-to-urutan theorem memberi hasil bagi urutan parsial. Contoh kerja: rantai C₃ collapses unsur terkecil interval memberi rantai C₂. 2) Jika a≤b,maka q(a)∧q(b)=q(a),jadi projection monoton;tidak menguji sembarang wakil-wakil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, ambil kongruensi θ dengan kelas A={0,a} dan B={1}. Urutan hasil bagi adalah A&lt;B. Operasinya A∧B=A dan A∨B=B; proyeksi q(0)=q(a)=A, q(1)=B mempertahankan urutan dan operasi. Latihan: hitung B∧A dan A∨A. Kunci: A dan A.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan urutan hasil bagi: • menggunakan algebra-to-urutan theorem; • membuktikan projection monoton; • tidak mensyaratkan semua wakil sebanding. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A; Pemakai: B33-10C, B33-10D, B33-10E; Keterkaitan: Pada B33-10C (First isomorfisme kisi), pembaca perlu mendefinisikan [a]↦fa; bekal dari B33-10B ialah menggunakan algebra-to-order theorem. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>C. First isomorphism kisi</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi First isomorfisme kisi: • mendefinisikan [a]↦fa; • kernelpair membuat injektif; • onto citra; • menjaga dua operasi. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan f̄([a])=fa; kernelpair definition memberi terdefinisi dengan baik/injektif dan memeriksa alasannya pada “First isomorfisme kisi”.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan [a]↦fa; • kernelpair membuat injektif; • onto citra; • menjaga dua operasi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit First isomorfisme kisi: mendefinisikan [a]↦fa. Notasi lokal: f̄:L/kerpair f→Im f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) himpunan f̄([a])=fa;kernelpair definition memberi terdefinisi dengan baik/injektif. Contoh kerja: Product projection hasil bagi isomorphic first factor. 2) Onto citra dan hom dari kelas operasi,sehingga first isomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, definisikan f(0)=0, f(a)=1, f(1)=1 ke C₂. inti f memiliki kelas {0} dan {a,1}. Peta terinduksi f̄:C₃/ker(f)→C₂, f̄([x])=f(x), terdefinisi baik, injektif pada kelas berbeda, dan surjektif ke citra. Kedua kelas dipetakan ke 0 dan 1, sehingga f̄ isomorfisme. Latihan: berapa kelas hasil bagi? Kunci: dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit First isomorfisme kisi membatasi analisis pada • mendefinisikan [a]↦fa; • kernelpair membuat injektif; • onto citra; • menjaga dua operasi. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08E, B33-10A, B33-10B; Pemakai: B33-10E; Keterkaitan: Pada B33-10E (kongruensi lifting), pembaca perlu menarik kongruensi hasil bagi ke L melalui projection; bekal dari B33-10C ialah mendefinisikan [a]↦fa. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>D. Bounded quotient</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari berbatas hasil bagi, periksa • bila L berbatas, projection0 dan 1 jadi bounds; • konstanta boleh collapse hanya universal kongruensi; • menetapkan kelas tunggal case dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bila L berbatas, projection0 dan 1 jadi bounds dan konstanta boleh collapse hanya universal kongruensi pada unit berbatas hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• bila L berbatas, projection0 dan 1 jadi bounds; • konstanta boleh collapse hanya universal kongruensi; • menetapkan kelas tunggal case</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit berbatas hasil bagi: bila L berbatas, projection0 dan 1 jadi bounds. Notasi lokal: L berbatas, q:L→L/θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) q0∧qa=q0 dan q1∨qa=q1,sehingga bounds images. Contoh kerja: bila L berbatas,projection0 dan 1 jadi bounds; konstanta boleh collapse hanya universal kongruensi; menetapkan kelas tunggal case. 2) Jika q0=q1,maka setiap qa di antara same bounds,sehingga seluruh hasil bagi kelas tunggal dan θ universal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, hasil bagi oleh kongruensi identitas tetap memiliki dua batas berbeda, [0] dan [1]. Jika suatu kongruensi θ menyatukan 0 dan 1, maka 0≤x≤1 serta kompatibilitas temu/gabung memaksa x θ 0 untuk setiap x; seluruh hasil bagi menjadi satu unsur. Latihan: dapatkah hasil bagi berbatas memiliki [0]=[1] tetapi dua kelas? Kunci: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit berbatas hasil bagi: • bila L berbatas, projection0 dan 1 jadi bounds; • konstanta boleh collapse hanya universal kongruensi; • menetapkan kelas tunggal case. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A, B33-10B; Pemakai: B33-10E; Keterkaitan: Pada B33-10E (kongruensi lifting), pembaca perlu menarik kongruensi hasil bagi ke L melalui projection; bekal dari B33-10D ialah bila L berbatas, projection0 dan 1 jadi bounds. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>E. Congruence lifting</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk kongruensi lifting: • menarik kongruensi hasil bagi ke L melalui projection; • memperoleh kongruensi containing θ; • invers via classes. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menarik kongruensi hasil bagi ke L melalui projection dan memperoleh kongruensi containing θ pada unit kongruensi lifting.</p>

  <h4>Poin bahasan</h4>
  <p>• menarik kongruensi hasil bagi ke L melalui projection; • memperoleh kongruensi containing θ; • invers via classes</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit kongruensi lifting: menarik kongruensi hasil bagi ke L melalui projection. Notasi lokal: θ⊆φ kongruensi L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Relation[a]θ~[b]θ iff aφb independent wakil-wakil karena θ⊆φ. Contoh kerja: Ini interval correspondence,bukan subgroup theorem. 2) Pullback kongruensi hasil bagi melalui q mengembalikan φ;invers construction memberi correspondence.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, ambil θ dengan kelas {0,a} dan {1}. Kongruensi universal pada hasil bagi C₃/θ dapat ditarik kembali melalui proyeksi q; semua pasangan unsur asal menjadi setara, sehingga diperoleh ∇ pada C₃, yang memuat θ. Secara umum, prapeta kongruensi hasil bagi adalah kongruensi asal yang mengandung θ. Latihan: jika kongruensi hasil bagi adalah identitas, apa prapetanya? Kunci: θ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah kongruensi lifting, terutama • menarik kongruensi hasil bagi ke L melalui projection; • memperoleh kongruensi containing θ; • invers via classes. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A, B33-10B, B33-10C, B33-10D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-10E tentang menarik kongruensi hasil bagi ke L melalui projection, subbab berikut B33-11A (Finite kisi bounded) mengerjakan gabung seluruh unsur menjadi 1, temu menjadi 0; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Bounded, atoms dan complements</h2></summary>
  <p><strong>Catatan:</strong> komplemen tidak tunggal tanpa distributivitas. Definisi Bab: berbatas L memiliki0, 1; b komplemen a bila a∧b=0 dan a∨b=1; atom minimal nonzero. Batas Bab: Kisi Boolean equivalence dan ring structure tetap Buku32.</p>

  <details>
  <summary><h3>A. Finite kisi bounded</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit berhingga kisi berbatas memeriksa • gabung seluruh unsur menjadi 1, temu menjadi 0; • memakai berhingga nonempty L; • menjelaskan empty gabung convention. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat gabung seluruh unsur menjadi 1, temu menjadi 0 dan memakai berhingga nonempty L pada unit berhingga kisi berbatas.</p>

  <h4>Poin bahasan</h4>
  <p>• gabung seluruh unsur menjadi 1, temu menjadi 0; • memakai berhingga nonempty L; • menjelaskan empty gabung convention</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi berbatas memiliki 0 dan 1; b komplemen a bila a∧b=0 dan a∨b=1; atom adalah elemen minimal tak nol. Pertanyaan yang dijawab pada unit berhingga kisi berbatas: gabung seluruh unsur menjadi 1, temu menjadi 0. Notasi lokal: Berhingga nonempty L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Iterated gabung seluruh unsur ialah batas atas semua,jadi greatest1. Contoh kerja: gabung seluruh unsur menjadi 1,temu menjadi 0; memakai berhingga nonempty L; menjelaskan empty gabung convention. 2) Iterated temu memberi least0;empty gabung/temu kemudian0/1,bukan assume sejak awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap kisi berhingga tak kosong memiliki batas bawah dan batas atas. Pada C₃={0&lt;a&lt;1}, gabung semua unsur adalah 1 dan temu semua unsur adalah 0; karena itu 0 adalah unsur terkecil dan 1 adalah unsur terbesar. Untuk keluarga kosong, konvensinya sup∅=0 dan inf∅=1. Latihan: tentukan sup{0,a,1} dan inf{0,a,1}. Kunci: 1 dan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • gabung seluruh unsur menjadi 1, temu menjadi 0; • memakai berhingga nonempty L; • menjelaskan empty gabung convention. Tujuan unit adalah pembaca dapat gabung seluruh unsur menjadi 1, temu menjadi 0 dan memakai berhingga nonempty L pada unit berhingga kisi berbatas.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-11B, B33-11C, B33-11D, B33-11E; Keterkaitan: Pada B33-11B (Atom dan coatom), pembaca perlu mendefinisikan minimal di atas0 dan maximal di bawah1; bekal dari B33-11A ialah gabung seluruh unsur menjadi 1, temu menjadi 0. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Atom dan coatom</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Atom dan coatom: • mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan sembarang gabung-irreducible; • membaca diagram. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan minimal di atas0 dan maximal di bawah1 dan membedakan dengan sembarang gabung-irreducible pada unit Atom dan coatom.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan sembarang gabung-irreducible; • membaca diagram</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Atom dan coatom: mendefinisikan minimal di atas0 dan maximal di bawah1. Notasi lokal: Atom p, coatom q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom satisfies p&gt;0 tanpa x strictly0&lt;x&lt;p. Contoh kerja: rantai C₃ middle sekaligus atom dan coatom. 2) membalik urutan criterion untuk coatom q&lt;1;chain4 mempunyai gabung-irreducibles yang bukan atom,sehingga konsep yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 0&lt;a&lt;b&lt;1, atom adalah unsur yang menutupi 0, yaitu a; coatom adalah unsur yang ditutupi 1, yaitu b. Unsur b gabung-irreducible, tetapi bukan atom karena a berada di bawahnya. Latihan: tentukan atom dan coatom pada M₃. Kunci: ketiga atom a,b,c sekaligus merupakan coatoms karena masing-masing menutupi 0 dan ditutupi 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Atom dan coatom ialah • mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan sembarang gabung-irreducible; • membaca diagram. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A; Pemakai: B33-11D, B33-11E; Keterkaitan: Pada B33-11D (rantai C₃ tidak complemented), pembaca perlu menguji candidates0, a, 1 untuk complement a; bekal dari B33-11B ialah mendefinisikan minimal di atas0 dan maximal di bawah1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Complement endpoints</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi komplemen endpoints: • menunjukkan complement0 hanya 1 dan complement1 hanya 0; • memakai equations; • tidak mengekstrapolasi uniqueness umum. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan complement0 hanya 1 dan complement1 hanya 0 dan memakai equations pada unit komplemen endpoints.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan complement0 hanya 1 dan complement1 hanya 0; • memakai equations; • tidak mengekstrapolasi uniqueness umum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit komplemen endpoints: menunjukkan complement0 hanya 1 dan complement1 hanya 0. Notasi lokal: b complement0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equation0∨b=1 memaksa b=1. Contoh kerja: Atom M3 punya dua komplemen. 2) Untuk complement1,equation1∧b=0 memaksa b=0;endpoints unik tanpa distributivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M₃, atom a memiliki dua komplemen, yaitu b dan c, karena a∧b=a∧c=0 dan a∨b=a∨c=1. Pada rantai dua unsur, komplemen 0 adalah 1 dan komplemen 1 adalah 0 secara unik. Latihan: tentukan komplemen {1} dalam P({1,2}). Kunci: {2}, dan komplemen itu tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan komplemen endpoints: • menunjukkan complement0 hanya 1 dan complement1 hanya 0; • memakai equations; • tidak mengekstrapolasi uniqueness umum. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Unit ini mengembangkan konsep Complement endpoints dengan memakai definisi dan hasil yang telah ditetapkan. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Chain3 tidak complemented</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari rantai C₃ tidak complemented, periksa • menguji candidates0, a, 1 untuk komplemen a; • meet0 memaksa candidate0; • gabung tetap a dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan berbatas kisi distributif belum tentu berkomplemen melalui eliminasi seluruh kandidat contoh berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji candidates0, a, 1 untuk komplemen a; • meet0 memaksa candidate0; • gabung tetap a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit rantai C₃ tidak complemented: menguji candidates0, a, 1 untuk komplemen a. Notasi lokal: C3={0&lt;a&lt;1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧b=0 memaksa b=0 karena min operasi. Contoh kerja: Distributif berbatas tidak cukup menjadi Boolean. 2) Lalu a∨0=a≠1,sehingga a tidak punya komplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 0&lt;a&lt;1, kandidat komplemen a adalah 0,a,1. Untuk x=0, (a∧x,a∨x)=(0,a); untuk x=a hasilnya (a,a); untuk x=1 hasilnya (a,1). Tidak ada pasangan hasil (0,1), sehingga a tidak memiliki komplemen. Latihan: tentukan komplemen 0 dan 1. Kunci: komplemen 0 adalah 1 dan komplemen 1 adalah 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit rantai C₃ tidak complemented membatasi analisis pada • menguji candidates0, a, 1 untuk komplemen a; • meet0 memaksa candidate0; • gabung tetap a. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A, B33-11B, B33-11C; Pemakai: B33-11E; Keterkaitan: Pada B33-11E (Relative complements), pembaca perlu pada interval[a, b], memerlukan temu=a dan gabung=b; bekal dari B33-11D ialah menguji candidates0, a, 1 untuk complement a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Relative complements</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Relative komplemen: • pada interval[a, b], memerlukan temu=a dan gabung=b; • membedakan global komplemen; • memberi contoh interval rantai. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat pada interval[a, b], memerlukan temu=a dan gabung=b dan membedakan global komplemen pada unit Relative komplemen.</p>

  <h4>Poin bahasan</h4>
  <p>• pada interval[a, b], memerlukan temu=a dan gabung=b; • membedakan global komplemen; • memberi contoh interval rantai</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Relative komplemen: pada interval[a, b], memerlukan temu=a dan gabung=b. Notasi lokal: Interval[a, b], x∈[a, b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Komplemen relatif y perlu x∧y=a,x∨y=b. Contoh kerja: pada interval[a,b],memerlukan temu=a dan gabung=b; membedakan global komplemen; memberi contoh interval rantai. 2) Pada rantai[a,b] dengan a&lt;x&lt;b,temu condition memaksa y=a dan gabung gagal;global0,1 tidak dipakai mengganti interval bounds.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam rantai 0&lt;a&lt;b&lt;1, pertimbangkan interval [0,1] dan unsur a. Komplemen relatif y harus memenuhi a∧y=0 dan a∨y=1. Karena temu adalah minimum, syarat pertama memaksa y=0; tetapi a∨0=a≠1. Jadi a tidak memiliki komplemen relatif dalam interval itu. Latihan: apakah 0 memiliki komplemen relatif di [0,1]? Kunci: ya, yaitu 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Relative komplemen: • pada interval[a, b], memerlukan temu=a dan gabung=b; • membedakan global komplemen; • memberi contoh interval rantai. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A, B33-11B, B33-11C, B33-11D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-11E tentang pada interval[a, b], memerlukan temu=a dan gabung=b, subbab berikut B33-12A (Inequality universal) mengerjakan menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Distributivity dan pemisahan sifat</h2></summary>
  <p><strong>Catatan:</strong> Satu identitas distributif mengimplikasikan dualnya melalui kisi laws. Definisi Bab: D:a∧(b∨c)=(a∧b)∨(a∧c); dual gabung over temu. Batas Bab: Tidak mengasumsikan semua modular kisis distributif.</p>

  <details>
  <summary><h3>A. Inequality universal</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Inequality universal memeriksa • menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas; • kesamaan tambahan distributivitas; • saksi ketat mematahkan D. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas dan kesamaan tambahan distributivitas pada unit Inequality universal.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas; • kesamaan tambahan distributivitas; • saksi ketat mematahkan D</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum distributif ialah a∧(b∨c)=(a∧b)∨(a∧c), bersama hukum dualnya untuk ∨ terhadap ∧. Pertanyaan yang dijawab pada unit Inequality universal: menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas. Notasi lokal: r=(a∧b)∨(a∧c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tiap term≤a dan≤b∨c. Contoh kerja: M3 dengan atom-atom berbeda memberi 0&lt;a. 2) Karena gabung juga batas bawah a,b∨c,r≤a∧(b∨c);membalik inequality tambahan distributivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M₃ dengan atom berbeda a,b,c, berlaku b∨c=1 dan a∧1=a. Namun a∧b=a∧c=0, sehingga (a∧b)∨(a∧c)=0&lt;a∧(b∨c)=a. Jadi ketaksamaan umum dapat ketat dan M₃ tidak distributif. Latihan: hitung a∧(b∨c) dan (a∧b)∨(a∧c). Kunci: a dan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Inequality universal, terutama • menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas; • kesamaan tambahan distributivitas; • saksi ketat mematahkan D. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-12B, B33-12C, B33-12D, B33-12E; Keterkaitan: Pada B33-12B (Dual distributivity proof), pembaca perlu mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; bekal dari B33-12A ialah menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Dual distributivity proof</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada dual distributivitas bukti: • mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • penyerapan mereduksi ke a∨(b∧c); • membuktikan converse via duality. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali dan penyerapan mereduksi ke a∨(b∧c) pada unit dual distributivitas bukti.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • penyerapan mereduksi ke a∨(b∧c); • membuktikan converse via duality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit dual distributivitas bukti: mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali. Notasi lokal: Assume temu distributes over gabung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Expand(a∨b)∧(a∨c)=((a∨b)∧a)∨((a∨b)∧c). Contoh kerja: Tidak mengutip duality saja tanpa bukti satu implication. 2) penyerapan dan expansion kedua memberi a∨(b∧c);opposite bukti memberi converse dual identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil A={1}, B=∅, C={2}. Sisi kiri (A∪B)∩(A∪C)={1}∩{1,2}={1}; sisi kanan A∪(B∩C)={1}∪∅={1}. Kesamaan ini menggambarkan bentuk distributivitas dual pada kisi himpunan. Latihan: hitung (A∩B)∪(A∩C). Kunci: ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • penyerapan mereduksi ke a∨(b∧c); • membuktikan converse via duality. Tujuan unit adalah pembaca dapat mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali dan penyerapan mereduksi ke a∨(b∧c) pada unit dual distributivitas bukti.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A; Pemakai: B33-12C, B33-12D, B33-12E; Keterkaitan: Pada B33-12C (Chains distributive), pembaca perlu mengurutkan b≤c atau c≤b; bekal dari B33-12B ialah mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Chains distributive</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Chains distributif: • mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurutkan b≤c atau c≤b dan mengevaluasi min/max pada unit Chains distributif.</p>

  <h4>Poin bahasan</h4>
  <p>• mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Chains distributif: mengurutkan b≤c atau c≤b. Notasi lokal: rantai, b≤c case.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) b∨c=c dan a∧b≤a∧c. Contoh kerja: rantai C₃ distributif tetapi bukan berkomplemen. 2) Maka(a∧b)∨(a∧c)=a∧c=left;case c≤b symmetric,sehingga distributif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, ambil x=0,y=a,z=1. Maka x∧(y∨z)=0∧1=0, sedangkan (x∧y)∨(x∧z)=0∨0=0. Untuk sembarang tiga unsur rantai, y dan z selalu sebanding; kasus y≤z atau z≤y menghasilkan identitas yang sama dengan minimum dan maksimum. Latihan: hitung a∧(0∨1). Kunci: a.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Chains distributif ialah • mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A, B33-12B; Pemakai: B33-12D; Keterkaitan: Pada B33-12D (Products dan subkisis distributive), pembaca perlu identity turun restriction dan berlaku per coordinate; bekal dari B33-12C ialah mengurutkan b≤c atau c≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Products dan subkisis distributive</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Products dan subkisis distributif, periksa • identitas turun restriction dan berlaku per coordinate; • homomorphic images juga; • menyebut kesurjektifan citra dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat identitas turun restriction dan berlaku per coordinate dan homomorphic images juga pada unit Products dan subkisis distributif.</p>

  <h4>Poin bahasan</h4>
  <p>• identitas turun restriction dan berlaku per coordinate; • homomorphic images juga; • menyebut kesurjektifan citra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Products dan subkisis distributif: identitas turun restriction dan berlaku per coordinate. Notasi lokal: Distributif L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Closed subkisi inherits identitas,product identitas berlaku per koordinat. Contoh kerja: identitas turun restriction dan berlaku per coordinate; homomorphic images juga; menyebut kesurjektifan citra. 2) Homomorphic citra satisfies identitas dengan choosing preimages setiap triple;kesurjektifan hanya ke citra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₃, operasi dilakukan per koordinat; karena kedua faktor distributif, identitas distributif berlaku pada setiap koordinat. Setiap subkisi mewarisi identitas tersebut. Untuk homomorfisme surjektif, pilih prapeta bagi tiga unsur citra dan terapkan identitas di domain; hasilnya memberi identitas pada citra. Latihan: apakah subkisi dari kisi distributif selalu distributif? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Products dan subkisis distributif: • identitas turun restriction dan berlaku per coordinate; • homomorphic images juga; • menyebut kesurjektifan citra. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A, B33-12B, B33-12C; Pemakai: B33-22A; Keterkaitan: Pada B33-22A (Dossier divisor12), pembaca perlu bangun relation relasi habis-bagi; bekal dari B33-12D ialah identity turun restriction dan berlaku per coordinate. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Unique complement dalam distributive</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk unik komplemen dalam distributif: • merujuk bukti Buku32, b=b∧c=c; • memakai hanya berbatas distributif hypotheses; • menolak converse unik keberadaan sebagai automatic. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua komplemen suatu elemen pada kisi berbatas distributif harus sama, tanpa mengasumsikan keberadaan komplemen bagi setiap elemen.</p>

  <h4>Poin bahasan</h4>
  <p>• merujuk bukti Buku32, b=b∧c=c; • memakai hanya berbatas distributif hypotheses; • menolak converse unik keberadaan sebagai automatic</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit unik komplemen dalam distributif: merujuk bukti Buku32, b=b∧c=c. Notasi lokal: b, c komplemen a di distributif L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c. Contoh kerja: Tidak membuka Aljabar Boolean↔kisi bukti kedua. 2) Swap memberi c=b∧c,sehingga unik bila exists;tidak menyimpulkan setiap unsur berkomplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil x={1}. Komplemen y harus memenuhi x∩y=∅ dan x∪y={1,2}; kedua syarat memaksa y={2}. Jika z juga komplemen, maka y=y∩(x∪z)=(y∩x)∪(y∩z)=y∩z; dengan menukar y,z diperoleh z=y. Latihan: tentukan komplemen {2}. Kunci: {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit unik komplemen dalam distributif membatasi analisis pada • merujuk bukti Buku32, b=b∧c=c; • memakai hanya berbatas distributif hypotheses; • menolak converse unik keberadaan sebagai automatic. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A, B33-12A, B33-12B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-12E tentang merujuk proof Buku32, b=b∧c=c, subbab berikut B33-13A (Distributive implies modular) mengerjakan memakai dual D dan a≤c; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Modular law dan subspace kisi</h2></summary>
  <p><strong>Catatan:</strong> Modular law hanya untuk a≤c, lebih lemah daripada distributivitas. Definisi Bab: a≤c⇒a∨(b∧c)=(a∨b)∧c; subruang temu intersection, gabung sum. Batas Bab: Tidak membangun projective geometry atau dimension theory umum.</p>

  <details>
  <summary><h3>A. Distributive implies modular</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit distributif implies modular memeriksa • Menggunakan a≤c sehingga a∧c=a; • Mengembangkan (a∨b)∧c dengan distributivitas; • Menyederhanakan hasil menjadi a∨(b∧c).. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa setiap kisi distributif memenuhi hukum modular dengan menggunakan syarat a≤c dan identitas distributivitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan a≤c sehingga a∧c=a; • Mengembangkan (a∨b)∧c dengan distributivitas; • Menyederhanakan hasil menjadi a∨(b∧c).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum modular menyatakan a≤c⇒a∨(b∧c)=(a∨b)∧c; pada kisi subruang, temu adalah irisan dan gabung adalah jumlah subruang. Pertanyaan yang dijawab pada unit distributif implies modular: memakai dual D dan a≤c. Notasi lokal: a≤c di distributif L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari (a∨b)∧c. 2) Gunakan distributivitas untuk memperoleh (a∧c)∨(b∧c). 3) Karena a≤c, maka a∧c=a. 4) Hasilnya a∨(b∧c), yaitu hukum modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi distributif P({1,2,3}), ambil A={1}, B={2}, dan C={1,3}; A⊆C. Sisi kiri (A∪B)∩C={1,2}∩{1,3}={1}. Sisi kanan A∪(B∩C)={1}∪∅={1}. Ini memverifikasi hukum modular pada contoh distributif. Latihan: hitung kedua sisi untuk A={2}, B={3}, C={1,2}. Kunci: kedua sisi {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit distributif implies modular: • Menggunakan a≤c sehingga a∧c=a; • Mengembangkan (a∨b)∧c dengan distributivitas; • Menyederhanakan hasil menjadi a∨(b∧c).. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-13B, B33-13C, B33-13D, B33-13E; Keterkaitan: Pada B33-13B (Satu inequality modular umum), pembaca perlu memakai a≤c; bekal dari B33-13A ialah memakai dual D dan a≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>B. Satu inequality modular umum</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Satu inequality modular umum: • memakai a≤c; • lhs≤c dan lhs≤a∨b; • memperoleh lhs≤rhs; • missing inequality adalah isi modularitas. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan arah inequality modular yang selalu sah dan menunjukkan strictness tidak membantah hukum kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai a≤c; • lhs≤c dan lhs≤a∨b; • memperoleh lhs≤rhs; • missing inequality adalah isi modularitas</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Satu inequality modular umum: memakai a≤c. Notasi lokal: r=a∨(b∧c), a≤c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a dan b∧c≤c,sehingga r≤c. Contoh kerja: saksi ketat N5 akan diuji. 2) Kedua terms≤a∨b,jadi r≤(a∨b)∧c;missing opposite inequality adalah isi modularitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a≤c, maka a∨(b∧c)≤(a∨b)∧c. Pada N₅ dengan 0&lt;a&lt;b&lt;1 dan c tak sebanding dengan a,b, ambil a≤b dan elemen d=c; diperoleh a∨(c∧b)=a, sedangkan (a∨c)∧b=b. Latihan: mengapa sisi kiri selalu di bawah sisi kanan? Kunci: a∨(b∧c) berada di bawah a∨b dan di bawah c; jadi ia di bawah temu keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Satu inequality modular umum, terutama • memakai a≤c; • lhs≤c dan lhs≤a∨b; • memperoleh lhs≤rhs; • missing inequality adalah isi modularitas. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A; Pemakai: B33-13C, B33-13E; Keterkaitan: Pada B33-13C (Modularity subspaces), pembaca perlu ambil u∈(A+B)∩C, u=a+b, A⊆C; bekal dari B33-13B ialah memakai a≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>C. Modularity subspaces</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi modularitas subruang: • ambil u∈(A+B)∩C, u=a+b, A⊆C; • maka b=u−a∈B∩C; • memperoleh kesamaan. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat ambil u∈(A+B)∩C, u=a+b, A⊆C dan maka b=u−a∈B∩C pada unit modularitas subruang.</p>

  <h4>Poin bahasan</h4>
  <p>• ambil u∈(A+B)∩C, u=a+b, A⊆C; • maka b=u−a∈B∩C; • memperoleh kesamaan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit modularitas subruang: ambil u∈(A+B)∩C, u=a+b, A⊆C. Notasi lokal: subruang A⊆C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) A+(B∩C) contained(A+B)∩C langsung. Contoh kerja: ambil u∈(A+B)∩C,u=a+b,A⊆C; maka b=u−a∈B∩C; memperoleh kesamaan. 2) v=a+b dalam right side memberi b=v−a∈B∩C,sehingga membalik inclusion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam V=ℚ³, tetapkan A=span(e₁), B=span(e₂), C=span(e₁,e₃). Karena A⊆C, (A+B)∩C=span(e₁,e₂)∩span(e₁,e₃)=span(e₁)=A. Sementara A+(B∩C)=A+{0}=A. Kedua sisi sama, sesuai hukum modular untuk kisi subruang. Latihan: tentukan B∩C. Kunci: {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • ambil u∈(A+B)∩C, u=a+b, A⊆C; • maka b=u−a∈B∩C; • memperoleh kesamaan. Tujuan unit adalah pembaca dapat ambil u∈(A+B)∩C, u=a+b, A⊆C dan maka b=u−a∈B∩C pada unit modularitas subruang.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03D, B33-13A, B33-13B; Pemakai: B33-13D; Keterkaitan: Pada B33-13D (Non-distributive subspaces), pembaca perlu ambil tiga berbeda lines di Q²; bekal dari B33-13C ialah ambil u∈(A+B)∩C, u=a+b, A⊆C. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>D. Non-distributive subspaces</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari tidak distributif subruang, periksa • Memilih tiga garis U,V,W yang berbeda; • Menghitung U∩(V+W); • Membandingkannya dengan (U∩V)+(U∩W). dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kegagalan distributivitas pada kisi subruang dengan tiga garis berbeda di ℚ².</p>

  <h4>Poin bahasan</h4>
  <p>• Memilih tiga garis U,V,W yang berbeda; • Menghitung U∩(V+W); • Membandingkannya dengan (U∩V)+(U∩W).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Non-distributif subruang: ambil tiga berbeda garis di Q². Notasi lokal: Three berbeda garis U, V, W⊂Q².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih tiga garis berbeda U,V,W di ℚ². 2) Tunjukkan dua garis yang berbeda membentang seluruh ℚ². 3) Hitung irisan setiap pasangan garis. 4) Bandingkan kedua sisi identitas distributif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi subruang ℚ², ambil U=span{(1,0)}, V=span{(0,1)}, dan W=span{(1,1)}. Karena V+W=ℚ², U∩(V+W)=U. Namun U∩V=U∩W={0}, sehingga (U∩V)+(U∩W)={0}. Kedua sisi berbeda; hukum distributif gagal. Latihan: hitung U∩V dan U∩W. Kunci: keduanya {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Non-distributif subruang ialah • Memilih tiga garis U,V,W yang berbeda; • Menghitung U∩(V+W); • Membandingkannya dengan (U∩V)+(U∩W).. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A, B33-13C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-13D tentang ambil tiga berbeda lines di Q², subbab berikut B33-13E (Modular law dual) mengerjakan menyusun equivalent b≤c version dari reverse order; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>E. Modular law dual</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Modular law dual: • menyusun equivalent b≤c version dari membalik urutan; • memeriksa substitution variables; • menjelaskan modularitas swadual. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun equivalent b≤c version dari membalik urutan dan memeriksa substitution variables pada unit Modular law dual.</p>

  <h4>Poin bahasan</h4>
  <p>• menyusun equivalent b≤c version dari membalik urutan; • memeriksa substitution variables; • menjelaskan modularitas swadual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Modular law dual: menyusun equivalent b≤c version dari membalik urutan. Notasi lokal: Modular law in L^op.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) membalik urutan hypothesis menjadi x≥z dan operasi exchanged:x∧(y∨z)=(x∧y)∨z. Contoh kerja: Tidak memberi structural theorem semua modular kisis. 2) Rename x=c,z=a dan commute sides untuk original a≤c identitas;modularitas swadual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi subruang, identitas modular pada urutan terbalik dapat ditulis x∧(y∨z)=(x∧y)∨z dengan z≤x. Ambil x=ℚ², y=span(e₁), z=span(e₂). Sisi kiri adalah ℚ²∩ℚ²=ℚ²; sisi kanan span(e₁)+span(e₂)=ℚ². Latihan: sebutkan syarat penting pada z. Kunci: z≤x.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Modular law dual: • menyusun equivalent b≤c version dari membalik urutan; • memeriksa substitution variables; • menjelaskan modularitas swadual. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A, B33-13B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-13E tentang menyusun equivalent b≤c version dari reverse order, subbab berikut B33-14A (temu gabung M3) mengerjakan atom berbeda meet0 join1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 14: M3 dan N5 sebagai sertifikat</h2></summary>
  <p><strong>Catatan:</strong> Tabel urutan eksplisit mencegah diagram salah label. Definisi Bab: M3={0, a, b, dan c, 1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1. Batas Bab: Tidak mengklaim membuktikan forbidden-subkisi characterization umum.</p>

  <details>
  <summary><h3>A. Meet join M3</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Meet join M3 memeriksa • atom berbeda meet0 join1; • endpoints bekerja seperti bounds; • membangun semua pasangan. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat atom berbeda meet0 join1 dan endpoints bekerja seperti bounds pada unit temu gabung M3.</p>

  <h4>Poin bahasan</h4>
  <p>• atom berbeda meet0 join1; • endpoints bekerja seperti bounds; • membangun semua pasangan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi M₃ memiliki 0,1 dan tiga atom saling tak sebanding; N₅ memiliki rantai 0&lt;a&lt;b&lt;1 serta elemen c dengan 0&lt;c&lt;1. Pertanyaan yang dijawab pada unit temu gabung M3: atom berbeda meet0 join1. Notasi lokal: M3={0, a, b, dan c, 1}, atom a, b, c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebanding pasangan temu=min/gabung=max. Contoh kerja: atom berbeda meet0 join1; endpoints bekerja seperti bounds; membangun semua pasangan. 2) Atom-atom berbeda have sole common lower0 dan sole common upper1,sehingga table lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M₃={0,a,b,c,1}, untuk dua atom berbeda berlaku a∧b=0 dan a∨b=1; untuk pasangan sebanding berlaku a∧1=a dan a∨1=1. Setiap pasangan memiliki temu dan gabung, sehingga tabel operasi dapat dibangun dari dua pola tersebut. Latihan: hitung b∧c dan b∨c. Kunci: 0 dan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Meet join M3 membatasi analisis pada • atom berbeda meet0 join1; • endpoints bekerja seperti bounds; • membangun semua pasangan. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-14B, B33-14C, B33-14F; Keterkaitan: Pada B33-14B (M3 complemented non-distributive), pembaca perlu a punya complements b, c; bekal dari B33-14A ialah atom berbeda meet0 join1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>B. M3 complemented non-distributive</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada M3 complemented tidak distributif: • a punya komplemen b, c; • menghitung a∧(b∨c)=a sedangkan rhs0; • memberi saksi. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat a punya komplemen b, c dan menghitung a∧(b∨c)=a sedangkan rhs0 pada unit M3 complemented non-distributif.</p>

  <h4>Poin bahasan</h4>
  <p>• a punya komplemen b, c; • menghitung a∧(b∨c)=a sedangkan rhs0; • memberi saksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit M3 complemented non-distributif: a punya komplemen b, c. Notasi lokal: M3 three atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧b=a∧c=0 dan a∨b=a∨c=1,memberi two komplemen. Contoh kerja: a punya komplemen b,c; menghitung a∧(b∨c)=a sedangkan rhs0; memberi saksi. 2) a∧(b∨c)=a sementara(a∧b)∨(a∧c)=0,menolak distributivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, unsur atom a memiliki dua komplemen berbeda, b dan c: a∧b=a∧c=0 serta a∨b=a∨c=1. Namun distributivitas gagal: a∧(b∨c)=a∧1=a, sedangkan (a∧b)∨(a∧c)=0∨0=0. Karena a≠0, kedua sisi tidak sama. Latihan: apakah M₃ distributif? Kunci: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit M3 complemented non-distributif: • a punya komplemen b, c; • menghitung a∧(b∨c)=a sedangkan rhs0; • memberi saksi. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A; Pemakai: B33-14C, B33-14F; Keterkaitan: Pada B33-14C (M3 modular), pembaca perlu untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs; bekal dari B33-14B ialah a punya complements b, c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>C. M3 modular</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi M3 modular: • untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pasangan; • masing-masing identitas langsung; • memperoleh modular. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pasangan dan masing-masing identitas langsung pada unit M3 modular.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pasangan; • masing-masing identitas langsung; • memperoleh modular</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit M3 modular: untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pasangan. Notasi lokal: M3 sebanding x≤z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x=0,identitas becomes y∧z=y∧z;jika z=1,becomes x∨y=x∨y. Contoh kerja: untuk x≤z,kasus x=0,z=1 atau x=z mencakup semua sebanding pasangan; masing-masing identitas langsung; memperoleh modular. 2) Sisa sebanding pasangan x=z,maka penyerapan membuat kedua sides x;seluruh cases modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, uji hukum modular x∨(y∧z)=(x∨y)∧z untuk x≤z. Jika x=0, kedua sisi menjadi y∧z. Jika z=1, kedua sisi menjadi x∨y. Jika x=z, kedua sisi sama dengan x∨(y∧x)=x. Semua pasangan terurut di M₃ termasuk salah satu kasus ini, sehingga M₃ modular. Latihan: sebutkan status modular M₃. Kunci: modular.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah M3 modular, terutama • untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pasangan; • masing-masing identitas langsung; • memperoleh modular. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A, B33-14B; Pemakai: B33-14F; Keterkaitan: Pada B33-14F (Dua counterexamples berbeda), pembaca perlu membandingkan M3 modular dan N5 nonmodular; bekal dari B33-14C ialah untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>D. Tabel N5</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Tabel N5, periksa • menulis c∧a=c∧b=0, c∨a=c∨b=1; • operasi rantai biasa; • memastikan kisi dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis c∧a=c∧b=0, c∨a=c∨b=1 dan operasi rantai biasa pada unit Tabel N5.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis c∧a=c∧b=0, c∨a=c∨b=1; • operasi rantai biasa; • memastikan kisi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tabel N5: menulis c∧a=c∧b=0, c∨a=c∨b=1. Notasi lokal: N5 chain0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebanding rantai pasangan pakai min/max. Contoh kerja: a&lt;b ketat diperlukan untuk pentagon. 2) Cross pasangan c,a dan c,b punya meet0/join1,sehingga seluruh table kisi terisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pentagon N₅ dengan 0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1, c tidak sebanding dengan a maupun b. Maka a∧c=b∧c=0 dan a∨c=b∨c=1. Untuk pasangan berurutan di rantai 0&lt;a&lt;b&lt;1, temu dan gabung masing-masing adalah minimum dan maksimum; pasangan dengan c memiliki batas 0 atau 1 di atas. Jadi setiap pasangan memiliki temu dan gabung. Latihan: hitung a∨c. Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • menulis c∧a=c∧b=0, c∨a=c∨b=1; • operasi rantai biasa; • memastikan kisi. Tujuan unit adalah pembaca dapat menulis c∧a=c∧b=0, c∨a=c∨b=1 dan operasi rantai biasa pada unit Tabel N5.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-14E, B33-14F; Keterkaitan: Pada B33-14E (N5 nonmodular), pembaca perlu memakai a≤b; bekal dari B33-14D ialah menulis c∧a=c∧b=0, c∨a=c∨b=1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>E. N5 nonmodular</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk N5 tidak modular: • memakai a≤b; • lhs a∨(c∧b)=a; • rhs(a∨c)∧b=b≠a. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai a≤b dan lhs a∨(c∧b)=a pada unit N5 tidak modular.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai a≤b; • lhs a∨(c∧b)=a; • rhs(a∨c)∧b=b≠a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit N5 tidak modular: memakai a≤b. Notasi lokal: a≤b di N5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compute a∨(c∧b)=a∨0=a. Contoh kerja: Ini juga sertifikat nondistributive. 2) Compute(a∨c)∧b=1∧b=b≠a,sehingga tidak modular dan karenanya nonD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam N₅ dengan 0&lt;a&lt;b&lt;1 dan c tidak sebanding dengan a,b, pilih x=a, y=c, z=b. Karena c∧b=0 dan a∨c=1, diperoleh a∨(c∧b)=a, sedangkan (a∨c)∧b=b. Karena a≠b, hukum modular gagal. Latihan: apakah N₅ distributif? Kunci: tidak, sebab setiap kisi distributif adalah modular.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada N5 tidak modular ialah • memakai a≤b; • lhs a∨(c∧b)=a; • rhs(a∨c)∧b=b≠a. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14D; Pemakai: B33-14F; Keterkaitan: Pada B33-14F (Dua counterexamples berbeda), pembaca perlu membandingkan M3 modular dan N5 nonmodular; bekal dari B33-14E ialah memakai a≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>F. Dua counterexamples berbeda</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Dua counterexamples berbeda memeriksa • membandingkan M3 modular dan N5 tidak modular; • mencatat keduanya nondistributive; • memisahkan implication yang gagal. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan M3 case split sebanding pasangan untuk sertifikat modular dan triple atom untuk nonD dan memeriksa alasannya pada “Dua counterexamples berbeda”.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan M3 modular dan N5 tidak modular; • mencatat keduanya nondistributive; • memisahkan implication yang gagal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dua counterexamples berbeda: membandingkan M3 modular dan N5 tidak modular. Notasi lokal: M3 dan N5 separately labeled.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan M3 case split sebanding pasangan untuk sertifikat modular dan triple atom untuk nonD. Contoh kerja: Tidak menyebut semua nondistributive kisis sama M3 atau N5. 2) Pada N5 gunakan a≤b,c saksi modular failure;dua five-unsur models tidak isomorphic karena modularitas berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M₃ modular tetapi tidak distributif, seperti ditunjukkan a∧(b∨c)=a≠0=(a∧b)∨(a∧c). N₅ tidak modular: pilih x=a≤z=b dan y=c; x∨(y∧z)=a∨0=a, sedangkan (x∨y)∧z=1∧b=b. Karena a≠b, hukum modular gagal. Latihan: apakah kegagalan distributivitas mengakibatkan kegagalan modularitas? Kunci: tidak; M₃ menjadi contoh tandingan.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Dua counterexamples berbeda: • membandingkan M3 modular dan N5 tidak modular; • mencatat keduanya nondistributive; • memisahkan implication yang gagal. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A, B33-14B, B33-14C, B33-14D, B33-14E; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-14F tentang membandingkan M3 modular dan N5 nonmodular, subbab berikut B33-15A (Ideal principal kisi) mengerjakan x, y≤a⇒x∨y≤a; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Ideal kisi dan downsets</h2></summary>
  <p><strong>Catatan:</strong> kisi ideal membutuhkan berhingga joins, downset umum belum cukup. Definisi Bab: I nonempty downward closed, closed binary joins; ↓a principal; berhingga kisi bottom0. Batas Bab: Boolean ideals32 kasus khusus, bukan diulang sebagai Boolean hasil bagi.</p>

  <details>
  <summary><h3>A. Ideal principal kisi</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Ideal principal kisi: • x, y≤a⇒x∨y≤a; • downset ketertutupan; • membuktikan↓a ideal. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat x, y≤a⇒x∨y≤a dan downset ketertutupan pada unit Ideal principal kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• x, y≤a⇒x∨y≤a; • downset ketertutupan; • membuktikan↓a ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal kisi tak kosong tertutup ke bawah dan terhadap gabung biner; ↓a adalah ideal utama, dan kisi berhingga memiliki elemen bawah 0. Pertanyaan yang dijawab pada unit Ideal principal kisi: x, y≤a⇒x∨y≤a. Notasi lokal: ↓a kisi principal ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) y≤x≤a memberi downward ketertutupan. Contoh kerja: x,y≤a⇒x∨y≤a; downset ketertutupan; membuktikan↓a ideal. 2) Jika x,y≤a,gabung x∨y≤a dan ideal nonempty karena a∈↓a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), I={∅,{1}} adalah ideal: ia downset dan tertutup terhadap gabung berhingga. Sebaliknya, F={{1},{2},{1,2}} bukan ideal karena tidak memuat ∅ yang berada di bawah {1}. Latihan: apakah {∅,{2}} ideal? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Ideal principal kisi membatasi analisis pada • x, y≤a⇒x∨y≤a; • downset ketertutupan; • membuktikan↓a ideal. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-15B, B33-15C, B33-15D, B33-15E; Keterkaitan: Pada B33-15B (downset bukan ideal), pembaca perlu mengambil downset{0, a, b} di M3; bekal dari B33-15A ialah x, y≤a⇒x∨y≤a. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Downset bukan ideal</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Downset bukan ideal: • mengambil downset{0, a, b} di M3; • gabung(a, b)=1 di luar; • memberi counterexample. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil downset{0, a, b} di M3 dan gabung(a, b)=1 di luar pada unit downset bukan ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil downset{0, a, b} di M3; • gabung(a, b)=1 di luar; • memberi counterexample</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit downset bukan ideal: mengambil downset{0, a, b} di M3. Notasi lokal: S={0, a, b} di M3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Unsur below a atau b hanyalah endpoints yang sudah S,sehingga downset. Contoh kerja: Jangan menyebut semua downset sebagai ideals kisi asal. 2) a∨b=1 tidak di S,sehingga bukan kisi ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, himpunan I={0,a,b} adalah downset karena semua unsur di bawah a atau b hanya 0 dan unsur itu sendiri. Namun a∨b=1 tidak berada di I. Jadi I tidak tertutup terhadap gabung dan bukan ideal kisi. Latihan: apakah {0,a} ideal? Kunci: ya, karena a∨0=a dan setiap unsur di bawah anggotanya tetap berada di himpunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Downset bukan ideal: • mengambil downset{0, a, b} di M3; • gabung(a, b)=1 di luar; • memberi counterexample. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A; Pemakai: B33-15C, B33-15E; Keterkaitan: Pada B33-15C (Generated ideal), pembaca perlu mengambil unsur≤berhingga joins generators; bekal dari B33-15B ialah mengambil downset{0, a, b} di M3. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Generated ideal</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Generated ideal, periksa • mengambil unsur≤berhingga joins generators; • menutup downward dan joins; • membuktikan terkecil ideal dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil unsur≤berhingga joins generators dan menutup downward dan joins pada unit Generated ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil unsur≤berhingga joins generators; • menutup downward dan joins; • membuktikan terkecil ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Generated ideal: mengambil unsur≤berhingga joins generators. Notasi lokal: 〈A〉={x:x≤∨ berhingga F, F⊆A}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Family downward closed dan gabung witnesses digabung berhingga unions. Contoh kerja: Empty generating himpunan di berbatas kisi memberi{0}. 2) Setiap ideal containing A memuat joins witnesses beserta bawah unsur,sehingga terkecil;empty F memberi 0 bila berbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil generator G={{1},{2}}. Ideal yang dibangkitkan harus memuat ∅, {1}, {2}, dan gabung {1}∪{2}={1,2}; hasilnya seluruh P({1,2}). Himpunan ini downset dan tertutup terhadap gabung berhingga, serta terkecil yang memuat G. Latihan: ideal yang dibangkitkan oleh {{1}}? Kunci: {∅,{1}}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Generated ideal, terutama • mengambil unsur≤berhingga joins generators; • menutup downward dan joins; • membuktikan terkecil ideal. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15B; Pemakai: B33-15D, B33-15E; Keterkaitan: Pada B33-15D (Finite ideals principal), pembaca perlu menggabungkan seluruh unsur I melalui berhingga gabung; bekal dari B33-15C ialah mengambil unsur≤berhingga joins generators. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Finite ideals principal</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk berhingga ideals principal: • menggabungkan seluruh unsur I melalui berhingga gabung; • hasil s∈I; • memperoleh I=↓s. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggabungkan seluruh unsur I melalui berhingga gabung dan hasil s∈I pada unit berhingga ideals principal.</p>

  <h4>Poin bahasan</h4>
  <p>• menggabungkan seluruh unsur I melalui berhingga gabung; • hasil s∈I; • memperoleh I=↓s</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit berhingga ideals principal: menggabungkan seluruh unsur I melalui berhingga gabung. Notasi lokal: Berhingga ideal I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) gabung s seluruh members belongs I karena nonempty dan berhingga gabung closed. Contoh kerja: Tidak menggeneralisasi ke infinite kisi. 2) Semua members≤s,dan downward ketertutupan memberi seluruh↓s masuk I,sehingga I=↓s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, ideal I={0,a} memuat semua unsur di bawah anggotanya dan tertutup terhadap gabung berhingga. Gabung semua unsur I adalah a, sehingga I=↓a={x:x≤a}. Secara umum, ideal tak kosong dalam kisi berhingga memiliki gabung semua anggotanya dan menjadi ideal utama. Latihan: tulis ideal utama ↓1. Kunci: {0,a,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • menggabungkan seluruh unsur I melalui berhingga gabung; • hasil s∈I; • memperoleh I=↓s. Tujuan unit adalah pembaca dapat menggabungkan seluruh unsur I melalui berhingga gabung dan hasil s∈I pada unit berhingga ideals principal.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15C; Pemakai: B33-15E; Keterkaitan: Pada B33-15E (Ideal kisi operations), pembaca perlu arbitrary intersections ideals memuat 0 pada berbatas L; bekal dari B33-15D ialah menggabungkan seluruh unsur I melalui berhingga gabung. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Ideal kisi operations</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Ideal kisi operasi memeriksa • sembarang intersections ideals memuat 0 pada berbatas L; • gabung generated gabungan; • membedakan gabungan dan gabung. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat sembarang intersections ideals memuat 0 pada berbatas L dan gabung generated gabungan pada unit Ideal kisi operasi.</p>

  <h4>Poin bahasan</h4>
  <p>• sembarang intersections ideals memuat 0 pada berbatas L; • gabung generated gabungan; • membedakan gabungan dan gabung</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Ideal kisi operasi: sembarang intersections ideals memuat 0 pada berbatas L. Notasi lokal: Ideals berbatas L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) sembarang intersections contain0 dan closed downward/joins. Contoh kerja: sembarang intersections ideals memuat0 pada berbatas L; gabung generated gabungan; membedakan gabungan dan gabung. 2) Batas atas terkecil family ideals ialah ideal generated gabungan;gabungan biasa dapat gagal memuat gabung silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 0&lt;a&lt;b, ideal utama ↓a={0,a} dan ↓b={0,a,b}. Gabung keduanya adalah ↓b, sehingga gabungan dua ideal utama ini sudah menjadi ideal. Secara umum, irisan ideal tetap ideal; gabungan ideal belum tentu tertutup terhadap gabung silang. Latihan: tentukan ↓a∪↓b. Kunci: {0,a,b}=↓b.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Ideal kisi operasi ialah • sembarang intersections ideals memuat 0 pada berbatas L; • gabung generated gabungan; • membedakan gabungan dan gabung. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15B, B33-15C, B33-15D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-15E tentang arbitrary intersections ideals memuat 0 pada berbatas L, subbab berikut B33-16A (gabung-prime implies irreducible) mengerjakan memakai j=a∨b; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Join-irreducible dan join-prime</h2></summary>
  <p><strong>Catatan:</strong> berhingga distributif case menghubungkan dua notions yang berbeda umum. Definisi Bab: j≠0 gabung-irreducible bila j=a∨b⇒j=a atau j=b; gabung-prime bila j≤a∨b⇒j≤a atau j≤b. Batas Bab: berhingga L berbatas; Boolean atom bukti tetap32.</p>

  <details>
  <summary><h3>A. Join-prime implies irreducible</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada gabung-prima implies irreducible: • memakai j=a∨b; • primeness memberi j≤a atau b; • kedua kandidat-kandidat≤j; • mendapat kesamaan. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai j=a∨b dan primeness memberi j≤a atau b pada unit gabung-prime implies irreducible.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai j=a∨b; • primeness memberi j≤a atau b; • kedua kandidat-kandidat≤j; • mendapat kesamaan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen j≠0 gabung-irreducible jika j=a∨b memaksa j=a atau j=b; gabung-prime jika j≤a∨b memaksa j≤a atau j≤b. Pertanyaan yang dijawab pada unit gabung-prime implies irreducible: memakai j=a∨b. Notasi lokal: j≠0 gabung-prime, j=a∨b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Prime property memberi j≤a atau j≤b. Contoh kerja: Converse butuh hypotheses tambahan. 2) Karena a,b≤j,antisimetri memberi j=a atau j=b,sehingga irreducible.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), j={1} adalah gabung-prime. Jika {1}⊆A∪B, maka 1 berada di A atau B; akibatnya {1}⊆A atau {1}⊆B. Jika j=A∨B, maka j≤A atau j≤B; karena A,B≤j, diperoleh j=A atau j=B. Jadi j gabung-irreducible. Latihan: apakah {1,2} gabung-irreducible? Kunci: tidak, sebab {1,2}={1}∪{2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan gabung-prima implies irreducible: • memakai j=a∨b; • primeness memberi j≤a atau b; • kedua kandidat-kandidat≤j; • mendapat kesamaan. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-16B, B33-16C, B33-16D, B33-16E; Keterkaitan: Pada B33-16B (Cover criterion finite), pembaca perlu jika j punya unique lower cover c maka proper x kurang dari j berada≤c; bekal dari B33-16A ialah memakai j=a∨b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Cover criterion finite</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi relasi penutup criterion berhingga: • jika j punya unik bawah relasi penutup c maka proper x kurang dari j berada≤c; • j tidak gabung proper unsur; • converse via gabung seluruh proper unsur. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat jika j punya unik bawah relasi penutup c maka proper x kurang dari j berada≤c dan j tidak gabung proper unsur pada unit relasi penutup criterion berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>• jika j punya unik bawah relasi penutup c maka proper x kurang dari j berada≤c; • j tidak gabung proper unsur; • converse via gabung seluruh proper unsur</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit relasi penutup criterion berhingga: jika j punya unik bawah relasi penutup c maka proper x kurang dari j berada≤c. Notasi lokal: Berhingga j unik bawah relasi penutup c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap x kurang dari j extends maximal proper unsur di bawah j,yang harus c;gabung dua proper unsur≤c kurang dari j. Contoh kerja: jika j punya unik bawah relasi penutup c maka proper x kurang dari j berada≤c; j tidak gabung proper unsur; converse via gabung seluruh proper unsur. 2) Converse:gabung semua proper unsur tetap kurang dari j bila irreducible,sehingga terbesar proper c dan unik relasi penutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, unsur a memiliki satu bawah relasi penutup, yaitu 0. Setiap unsur yang lebih kecil dari a hanya 0; maka a tidak dapat ditulis sebagai gabung dua unsur yang keduanya lebih kecil. Jadi a gabung-irreducible. Sebaliknya, 1 memiliki bawah relasi penutup a dan juga dapat ditulis 1=a∨1, tetapi definisi melarang faktor sama dengan 1. Latihan: apakah 0 gabung-irreducible? Kunci: tidak menurut konvensi yang mengecualikan unsur terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit relasi penutup criterion berhingga membatasi analisis pada • jika j punya unik bawah relasi penutup c maka proper x kurang dari j berada≤c; • j tidak gabung proper unsur; • converse via gabung seluruh proper unsur. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01D, B33-16A; Pemakai: B33-16C, B33-16E; Keterkaitan: Pada B33-16C (Decompose elements finite), pembaca perlu memakai induction berhingga lower interval; bekal dari B33-16B ialah jika j punya unique lower cover c maka proper x kurang dari j berada≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Decompose elements finite</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Decompose elements berhingga, periksa • memakai induction berhingga bawah interval; • bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b&lt;x; • induction terminate dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai induction berhingga bawah interval dan bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b&lt;x pada unit Decompose elements berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai induction berhingga bawah interval; • bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b&lt;x; • induction terminate</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Decompose elements berhingga: memakai induction berhingga bawah interval. Notasi lokal: x berhingga L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x=0,empty gabung;kalau irreducible,kelas tunggal decomposition. Contoh kerja: x=0 empty gabung; tidak perlu distributivitas. 2) Otherwise x=a∨b dengan a,b&lt;x;induksi cardinality bawah intervals memberi berhingga joins irreducibles.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), unsur {1,2,3} dapat diuraikan sebagai {1}∨{2}∨{3}. Setiap kelas tunggal adalah gabung-irreducible karena tidak dapat ditulis sebagai gabung dua himpunan bagian proper yang lebih kecil darinya. Untuk kisi berhingga, uraikan unsur yang bukan gabung-irreducible menjadi gabung dua unsur lebih kecil; proses berakhir karena interval bawah berhingga. Latihan: uraikan {1,3}. Kunci: {1}∨{3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Decompose elements berhingga: • memakai induction berhingga bawah interval; • bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b&lt;x; • induction terminate. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16B; Pemakai: B33-16D, B33-16E; Keterkaitan: Pada B33-16D (Distributive memberi gabung-prime), pembaca perlu j≤a∨b⇒j=(j∧a)∨(j∧b); bekal dari B33-16C ialah memakai induction berhingga lower interval. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Distributive memberi join-prime</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk distributif memberi gabung-prima: • j≤a∨b⇒j=(j∧a)∨(j∧b); • irreducible memaksa salah satu term j; • memperoleh prime. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan gabung-irreducible menjadi gabung-prime dalam kisi distributif dengan isolasi peran distributivitas.</p>

  <h4>Poin bahasan</h4>
  <p>• j≤a∨b⇒j=(j∧a)∨(j∧b); • irreducible memaksa salah satu term j; • memperoleh prime</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit distributif memberi gabung-prime: j≤a∨b⇒j=(j∧a)∨(j∧b). Notasi lokal: j irreducible, L distributif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) j≤a∨b memberi j=j∧(a∨b)=(j∧a)∨(j∧b). Contoh kerja: j≤a∨b⇒j=(j∧a)∨(j∧b); irreducible memaksa salah satu term j; memperoleh prime. 2) Irreducibility memaksa satu term j,sehingga j≤a atau j≤b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi distributif P({p,q}), j={p} adalah gabung-irreducible. Jika j⊆A∪B, maka j=j∩(A∪B)=(j∩A)∪(j∩B). Karena j gabung-irreducible, j=j∩A atau j=j∩B; jadi j⊆A atau j⊆B. Latihan: apakah {p,q} gabung-prime? Kunci: tidak; ambil A={p} dan B={q}. Gabung A∪B={p,q}, tetapi {p,q} tidak merupakan himpunan bagian A maupun B.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah distributif memberi gabung-prima, terutama • j≤a∨b⇒j=(j∧a)∨(j∧b); • irreducible memaksa salah satu term j; • memperoleh prime. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16C; Pemakai: B33-16E; Keterkaitan: Pada B33-16E (Tandingan di M3), pembaca perlu membuktikan atom a irreducible di M3; bekal dari B33-16D ialah j≤a∨b⇒j=(j∧a)∨(j∧b). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Tandingan di M3</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Tandingan di M3 memeriksa • membuktikan atom a irreducible di M3; • menulis a≤b∨c=1 tanpa a≤b atau a≤c; • menyimpulkan irreducible tidak selalu gabung-prime. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan atom a irreducible di M3 dan menulis a≤b∨c=1 tanpa a≤b atau a≤c pada unit Tandingan di M3.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan atom a irreducible di M3; • menulis a≤b∨c=1 tanpa a≤b atau a≤c; • menyimpulkan irreducible tidak selalu gabung-prime</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tandingan di M3: membuktikan atom a irreducible di M3. Notasi lokal: M3 atom-atom berbeda a, b, c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a gabung-irreducible karena proper lowers hanya0. Contoh kerja: Struktur atom dan prime jangan disamakan umum. 2) a≤b∨c=1 tetapi a tidak≤b,c,sehingga bukan gabung-prime.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, atom a gabung-irreducible karena unsur di bawahnya hanya 0 dan a. Namun a≤b∨c=1, sementara a tidak ≤b dan tidak ≤c karena ketiga atom saling tidak sebanding. Jadi a bukan gabung-prime. Latihan: apakah setiap gabung-prime selalu gabung-irreducible? Kunci: ya, pada setiap kisi; implikasinya dibuktikan dari definisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • membuktikan atom a irreducible di M3; • menulis a≤b∨c=1 tanpa a≤b atau a≤c; • menyimpulkan irreducible tidak selalu gabung-prime. Tujuan unit adalah pembaca dapat membuktikan atom a irreducible di M3 dan menulis a≤b∨c=1 tanpa a≤b atau a≤c pada unit Tandingan di M3.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16B, B33-16C, B33-16D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-16E tentang membuktikan atom a irreducible di M3, subbab berikut B33-17A (Map ke downset) mengerjakan tetapkan Φ(x)={j∈J:j≤x}; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Representasi finite distributive oleh downsets</h2></summary>
  <p><strong>Catatan:</strong> downset di poset irreducibles berbeda dari ideals kisi asal. Definisi Bab: J=J(L) poset gabung-irreducibles; O(J) semua downset, temu∩, gabung∪; L berhingga distributif. Batas Bab: Ini Birkhoff berhingga bukti lokal, bukan Boolean classification32 atau representation infinite.</p>

  <details>
  <summary><h3>A. Map ke downsets</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Map ke downsets: • tetapkan Φ(x)={j∈J:j≤x}; • downward dalam J; • memakai decomposition x untuk keinjektifan. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun embedding kisi distributif berhingga ke downset gabung-irreducibles dan membuktikan injektivitasnya.</p>

  <h4>Poin bahasan</h4>
  <p>• tetapkan Φ(x)={j∈J:j≤x}; • downward dalam J; • memakai decomposition x untuk keinjektifan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kisi distributif berhingga L, poset J(L) memuat elemen gabung-irreducible; O(J) adalah himpunan semua downset dengan temu irisan dan gabung union. Pertanyaan yang dijawab pada unit Map ke downset: tetapkan Φ(x)={j∈J:j≤x}. Notasi lokal: L berhingga distributif, J=J(L), Φx={j≤x}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika i≤j≤x dengan i,j∈J,maka i∈Φx,jadi downset. Contoh kerja: tetapkan Φ(x)={j∈J:j≤x}; downward dalam J; memakai decomposition x untuk keinjektifan. 2) Decomposition x=∨Φx memberi kesamaan images imply kesamaan x,sehingga injektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, unsur gabung-irreducible adalah J={a,1} dengan urutan a&lt;1. Pemetaan Φ(x)={j∈J:j≤x} memberi Φ(0)=∅, Φ(a)={a}, dan Φ(1)={a,1}; ketiganya downset di J. Latihan: tentukan Φ(a). Kunci: {a}.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Map ke downsets ialah • tetapkan Φ(x)={j∈J:j≤x}; • downward dalam J; • memakai decomposition x untuk keinjektifan. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-17B, B33-17C, B33-17D, B33-17E; Keterkaitan: Pada B33-17B (Preserve temu dan gabung), pembaca perlu temu criterion langsung; bekal dari B33-17A ialah tetapkan Φ(x)={j∈J:j≤x}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Preserve meet dan join</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Preserve meet dan join: • temu criterion langsung; • gabung-prime memberi gabung gabungan; • memperoleh kisi hom. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pelestarian operasi temu dan gabung peta irreducible dengan memisahkan peran batas dan gabung-primality.</p>

  <h4>Poin bahasan</h4>
  <p>• temu criterion langsung; • gabung-prime memberi gabung gabungan; • memperoleh kisi hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Preserve temu dan gabung: temu criterion langsung. Notasi lokal: Φ(x∧y), Φ(x∨y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) j≤temu iff j≤x dan j≤y,sehingga irisan. Contoh kerja: Di M3 gabung-prime gagal sehingga map tidak menjaga gabung. 2) Distributif irreducible⇒prime memberi j≤gabung iff salah satu,sehingga gabungan dan hom property.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₄={0&lt;a&lt;b&lt;1}, J={a,b,1}. Untuk x=a dan y=b, Φ(x)={a} dan Φ(y)={a,b}. Maka Φ(x∧y)={a}=Φ(x)∩Φ(y), serta Φ(x∨y)={a,b}=downset yang dibangkitkan gabungan Φ(x)∪Φ(y). Latihan: hitung Φ(a∨1). Kunci: {a,b,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Preserve meet dan join: • temu criterion langsung; • gabung-prime memberi gabung gabungan; • memperoleh kisi hom. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A; Pemakai: B33-17C, B33-17D, B33-17E; Keterkaitan: Pada B33-17C (Surjectivity downset), pembaca perlu untuk D downset ambil x=∨D; bekal dari B33-17B ialah temu criterion langsung. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Surjectivity downsets</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari kesurjektifan downsets, periksa • untuk D downset ambil x=∨D; • setiap j≤x berada≤salah satu d∈D oleh berhingga gabung-prime; • downward memberi j∈D dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk D downset ambil x=∨D dan setiap j≤x berada≤salah satu d∈D oleh berhingga gabung-prime pada unit kesurjektifan downset.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk D downset ambil x=∨D; • setiap j≤x berada≤salah satu d∈D oleh berhingga gabung-prime; • downward memberi j∈D</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit kesurjektifan downset: untuk D downset ambil x=∨D. Notasi lokal: D downset J, x=∨D. L berhingga distributif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) D⊆Φx;untuk j≤x,berhingga gabung-primality memberi j≤d salah satu d∈D. Contoh kerja: untuk D downset ambil x=∨D; setiap j≤x berada≤salah satu d∈D oleh berhingga gabung-prime; downward memberi j∈D. 2) Downward ketertutupan memaksa j∈D;D=∅ gives x=0 tanpa irreducibles below0,sehingga onto.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada J(C₄)={a,b,1} dengan a&lt;b&lt;1, D={a,b} adalah downset. Gabung D dalam C₄ adalah b; maka Φ(b)={a,b}=D. Ini memperlihatkan cara memperoleh setiap downset sebagai citra suatu unsur. Latihan: unsur mana yang citranya {a}? Kunci: a.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit kesurjektifan downsets membatasi analisis pada • untuk D downset ambil x=∨D; • setiap j≤x berada≤salah satu d∈D oleh berhingga gabung-prime; • downward memberi j∈D. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B; Pemakai: B33-17D, B33-17E; Keterkaitan: Pada B33-17D (isomorfisme dan ukuran contoh), pembaca perlu menggabungkan invers maps; bekal dari B33-17C ialah untuk D downset ambil x=∨D. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Isomorphism dan ukuran contoh</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk isomorfisme dan ukuran contoh: • menggabungkan invers maps; • menghitung downset pada rantai dua unsur J(C₃) berjumlah 3; • merekonstruksi rantai C₃. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung representasi berhingga pada contoh dan membedakan banyak downset dari banyak seluruh himpunan bagian.</p>

  <h4>Poin bahasan</h4>
  <p>• menggabungkan invers maps; • menghitung downset pada rantai dua unsur J(C₃) berjumlah 3; • merekonstruksi rantai C₃</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit isomorfisme dan ukuran contoh: menggabungkan invers maps. Notasi lokal: L=C3={0&lt;a&lt;1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) J={a,1} rantai dan downset∅,{a},{a,1}. Contoh kerja: Kisi distributif berhingga tidak harus ukuran power2. 2) gabung invers memberi 0,a,1;Φ dan invers preserve operasi,menunjukkan size3,bukan wajib power2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C₃, downset pada J={a&lt;1} adalah ∅, {a}, dan {a,1}. Peta balik D↦∨D (dengan ∨∅=0) mengirim ketiganya ke 0,a,1. Jadi kedua peta saling invers dan jumlah downset sama dengan jumlah unsur C₃, yaitu tiga. Latihan: citra balik {a,1} apa? Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit isomorfisme dan ukuran contoh: • menggabungkan invers maps; • menghitung downset pada rantai dua unsur J(C₃) berjumlah 3; • merekonstruksi rantai C₃. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B, B33-17C; Pemakai: B33-17E; Keterkaitan: Pada B33-17E (Boolean sebagai kasus khusus), pembaca perlu jika J antichain maka setiap subset downset; bekal dari B33-17D ialah menggabungkan invers maps. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Boolean sebagai kasus khusus</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Boolean sebagai kasus khusus memeriksa • jika J antichain maka setiap himpunan bagian downset; • O(J)=P(J); • merujuk equivalence Boolean32 untuk kesimpulan komplemen. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kasus Boolean dalam representasi berhingga distributif melalui antichain irreducibles.</p>

  <h4>Poin bahasan</h4>
  <p>• jika J antichain maka setiap himpunan bagian downset; • O(J)=P(J); • merujuk equivalence Boolean32 untuk kesimpulan komplemen</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Boolean sebagai kasus khusus: jika J antichain maka setiap himpunan bagian downset. Notasi lokal: J antichain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Semua himpunan bagian J downward closed sehingga O(J)=P(J). Contoh kerja: jika J antichain maka setiap himpunan bagian downset; O(J)=P(J); merujuk equivalence Boolean32 untuk kesimpulan komplemen. 2) Representation berhingga distributif mengidentifikasi L dengan himpunan kuasa;Kesetaraan Boolean/komplemen mengikuti Buku32,tanpa ulang classification.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika J={p,q} adalah anti-rantai, setiap himpunan bagian J merupakan downset; O(J) memiliki empat unsur: ∅,{p},{q},{p,q}. Jika J adalah rantai p&lt;q, {q} bukan downset karena tidak memuat p, sehingga hanya ada tiga downset. Latihan: apakah {p,q} downset pada kedua poset? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Boolean sebagai kasus khusus, terutama • jika J antichain maka setiap himpunan bagian downset; • O(J)=P(J); • merujuk equivalence Boolean32 untuk kesimpulan komplemen. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12E, B33-17A, B33-17B, B33-17C, B33-17D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-17E tentang jika J antichain maka setiap subset downset, subbab berikut B33-18A (Finite kisi complete) mengerjakan berhingga subset gabung ditentukan associativity; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Complete kisi dan arbitrary bounds</h2></summary>
  <p><strong>Catatan:</strong> lengkap berarti semua himpunan bagian, bukan sekadar berbatas. Definisi Bab: L lengkap bila sup S dan inf S ada untuk setiap S⊆L, termasuk kosong. Batas Bab: himpunan-sized orders saja; tanpa ordinal/kardinal course.</p>

  <details>
  <summary><h3>A. Finite kisi complete</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada berhingga kisi lengkap: • berhingga himpunan bagian gabung ditentukan associativity; • empty gabung unsur terkecil berhingga L; • dual gives all infima. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat berhingga himpunan bagian gabung ditentukan associativity dan empty gabung unsur terkecil berhingga L pada unit berhingga kisi lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>• berhingga himpunan bagian gabung ditentukan associativity; • empty gabung unsur terkecil berhingga L; • dual gives all infima</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi lengkap menyediakan supremum dan infimum bagi setiap S⊆L, termasuk himpunan kosong. Pertanyaan yang dijawab pada unit berhingga kisi lengkap: berhingga himpunan bagian gabung ditentukan associativity. Notasi lokal: Berhingga nonempty L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Binary associativity memberi gabung/temu setiap nonempty berhingga himpunan bagian. Contoh kerja: berhingga himpunan bagian gabung ditentukan associativity; empty gabung unsur terkecil berhingga L; dual gives all infima. 2) unsur terkecil/unsur terbesar dari gabung/temu seluruh berhingga L memberi empty cases;semua himpunan bagian berhingga,sehingga lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi berhingga C₄={0&lt;a&lt;b&lt;1}, setiap himpunan bagian mempunyai supremum dan infimum. Misalnya sup{0,a,b}=b dan inf{a,b,1}=a; untuk himpunan bagian kosong, sup∅=0 dan inf∅=1. Karena himpunan pembawanya berhingga, setiap himpunan bagian dapat direduksi menjadi gabung atau temu berhingga. Latihan: tentukan sup{a,1} dan inf{0,b}. Kunci: 1 dan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • berhingga himpunan bagian gabung ditentukan associativity; • empty gabung unsur terkecil berhingga L; • dual gives all infima. Tujuan unit adalah pembaca dapat berhingga himpunan bagian gabung ditentukan associativity dan empty gabung unsur terkecil berhingga L pada unit berhingga kisi lengkap.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-18B, B33-18C, B33-18D, B33-18E; Keterkaitan: Pada B33-18B (himpunan kuasa complete), pembaca perlu gabungan arbitrary family least upper; bekal dari B33-18A ialah berhingga subset gabung ditentukan associativity. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Powerset complete</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi himpunan kuasa lengkap: • gabungan sembarang family terkecil atas; • irisan sembarang family terbesar bawah; • empty irisan universe. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan inclusion membuktikan sembarang gabungan batas atas terkecil dan irisan batas bawah terbesar dan memeriksa alasannya pada “himpunan kuasa lengkap”.</p>

  <h4>Poin bahasan</h4>
  <p>• gabungan sembarang family terkecil atas; • irisan sembarang family terbesar bawah; • empty irisan universe</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit himpunan kuasa lengkap: gabungan sembarang family terkecil atas. Notasi lokal: P(X), family Ai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) himpunan inclusion membuktikan sembarang gabungan batas atas terkecil dan irisan batas bawah terbesar. Contoh kerja: gabungan sembarang family terkecil atas; irisan sembarang family terbesar bawah; empty irisan universe. 2) Empty family gabungan∅ dan irisan X,sehingga seluruh himpunan bagian families terlayani.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P(U), U={1,2,3}, ambil keluarga F={{1},{1,2}}. Gabung seluruh anggota F adalah {1,2}, batas atas terkecil; irisannya {1}, batas bawah terbesar. Untuk keluarga kosong, gabungnya ∅ (unsur terkecil) dan irisannya U (unsur terbesar). Latihan: tentukan gabung dan irisan {{2},{2,3}}. Kunci: {2,3} dan {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada himpunan kuasa lengkap ialah • gabungan sembarang family terkecil atas; • irisan sembarang family terbesar bawah; • empty irisan universe. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03E, B33-18A; Pemakai: B33-18C, B33-18D, B33-18E; Keterkaitan: Pada B33-18C (Bounded tetapi tidak complete), pembaca perlu mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; bekal dari B33-18B ialah gabungan arbitrary family least upper. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Bounded tetapi tidak complete</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari berbatas tetapi tidak lengkap, periksa • mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; • supremum real irrational; • tidak ada terkecil rational atas dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil Q∩[0, 1], S={q:q² kurang dari 1/2} dan supremum real irrational pada unit berbatas tetapi tidak lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; • supremum real irrational; • tidak ada terkecil rational atas</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit berbatas tetapi tidak lengkap: mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}. Notasi lokal: L=Q∩[0, 1], S={q∈L:q² kurang dari 1/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) S berbatas rational upper1 tetapi real supremum1/√2 irrational. Contoh kerja: Memakai density Q dan irrationality√2 sebagai bekal,bukan analisis baru. 2) Density Q membuat setiap rational batas atas mempunyai strictly smaller rational batas atas,sehingga tidak ada terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L=ℚ∩[0,1] adalah kisi berbatas dengan temu minimum dan gabung maksimum. Ambil S={q∈L:q²&lt;1/2}. Batas atas rasional S mendekati √(1/2), tetapi nilai itu irasional; tidak ada supremum S di L. Jadi L tidak lengkap. Latihan: apakah setiap himpunan bagian L memiliki infimum? Kunci: tidak; misalnya dual himpunan bagian yang tidak memiliki infimum rasional juga dapat dibangun.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan berbatas tetapi tidak lengkap: • mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; • supremum real irrational; • tidak ada terkecil rational atas. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B; Pemakai: B33-18D, B33-18E; Keterkaitan: Pada B33-18D (Sup semua memberi inf), pembaca perlu definisikan inf S=sup lowerbounds(S); bekal dari B33-18C ialah mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Sup semua memberi inf</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Sup semua memberi inf: • definisikan inf S=sup lowerbounds(S); • periksa bawah dan terbesar; • kosong menangani unsur terbesar. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat definisikan inf S=sup lowerbounds(S) dan periksa bawah dan terbesar pada unit Sup semua memberi inf.</p>

  <h4>Poin bahasan</h4>
  <p>• definisikan inf S=sup lowerbounds(S); • periksa bawah dan terbesar; • kosong menangani unsur terbesar</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Sup semua memberi inf: definisikan inf S=sup lowerbounds(S). Notasi lokal: All himpunan bagian L have sup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Let T=lowerbounds S,m=sup T;setiap s∈S atas T,sehingga m≤s. Contoh kerja: definisikan inf S=sup lowerbounds(S); periksa bawah dan terbesar; kosong menangani unsur terbesar. 2) Maka m bawah S dan dominates every batas bawah,sehingga inf S=m;empty S menghasilkan unsur terbesar=sup L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, setiap himpunan bagian memiliki supremum dan infimum: misalnya sup{0,a}=a dan inf{a,1}=a; sup∅=0 serta inf∅=1. Ini menunjukkan kelengkapan pada kisi berhingga yang memiliki batas bawah dan atas. Latihan: tentukan sup{a,1}. Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Sup semua memberi inf membatasi analisis pada • definisikan inf S=sup lowerbounds(S); • periksa bawah dan terbesar; • kosong menangani unsur terbesar. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B, B33-18C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-18D tentang definisikan inf S=sup lowerbounds(S), subbab berikut B33-18E (Lattice infinite tanpa bounds) mengerjakan Z dengan min/max memiliki semua binary operations; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Lattice infinite tanpa bounds</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit kisi infinite tanpa bounds memeriksa • Z dengan min/max memiliki semua binary operasi; • tidak punya sup Z; • bukan lengkap. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat Z dengan min/max memiliki semua binary operasi dan tidak punya sup Z pada unit kisi infinite tanpa bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• Z dengan min/max memiliki semua binary operasi; • tidak punya sup Z; • bukan lengkap</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit kisi infinite tanpa bounds: Z dengan min/max memiliki semua binary operasi. Notasi lokal: Z usual urutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Min/max setiap berhingga pasangan memberi kisi. Contoh kerja: Z dengan min/max memiliki semua binary operasi; tidak punya sup Z; bukan lengkap. 2) Tidak ada batas atas seluruh Z,sehingga sup Z tidak exist;binary kisi tidak lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ dengan urutan biasa, setiap pasangan memiliki temu min(m,n) dan gabung max(m,n), sehingga ℤ adalah kisi. Namun ℤ tidak memiliki unsur terbesar; seluruh ℤ tidak mempunyai supremum di dalam ℤ. Maka kisi ini tidak lengkap. Latihan: apakah himpunan bagian {2,5} memiliki supremum? Kunci: ya, yaitu 5; kegagalan kelengkapan muncul pada himpunan bagian tertentu seperti ℤ sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit kisi infinite tanpa bounds: • Z dengan min/max memiliki semua binary operasi; • tidak punya sup Z; • bukan lengkap. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B, B33-18C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-18E tentang Z dengan min/max memiliki semua binary operations, subbab berikut B33-19A (Uji tiga conditions closure) mengerjakan memeriksa monotonicity, extensive, idempotence terpisah; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 19: Closure operator dan fixed elements</h2></summary>
  <p><strong>Catatan:</strong> Closed elements lengkap dengan gabung yang mungkin berubah. Definisi Bab: c:L→L monoton, extensive x≤cx, idempoten c²=c; L lengkap. Batas Bab: Closed subposet belum tentu subkisi dengan inherited gabung.</p>

  <details>
  <summary><h3>A. Uji tiga conditions closure</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Uji tiga conditions penutupan: • memeriksa monotonisitas, extensive, idempotence terpisah; • memberi failure saksi; • memakai berhingga himpunan kuasa. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa monotonisitas, extensive, idempotence terpisah dan memberi failure saksi pada unit Uji tiga conditions penutupan.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa monotonisitas, extensive, idempotence terpisah; • memberi failure saksi; • memakai berhingga himpunan kuasa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator penutupan c:L→L monoton, ekstensif (x≤c(x)), dan idempoten (c²=c); elemen tetap memenuhi c(x)=x. Pertanyaan yang dijawab pada unit Uji tiga conditions penutupan: memeriksa monotonisitas, extensive, idempotence terpisah. Notasi lokal: c:P(X)→P(X) saturation equivalence.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) A⊆cA dan A⊆B gives every kelas meeting A also meeting B,sehingga monoton. Contoh kerja: Saturation oleh equivalence relation contoh ketertutupan. 2) Saturating gabungan full classes lagi tidak menambah unsur,sehingga idempoten;uji ketiga conditions terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X={a,b,c}, gunakan kelas ekuivalensi {a,b} dan {c}. Definisikan c(A) sebagai gabungan semua kelas yang beririsan dengan A. Maka c({a})={a,b}, c({b,c})=X, dan c(∅)=∅. Peta ini ekstensif, monoton, dan idempoten. Latihan: tentukan c({c}). Kunci: {c}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Uji tiga conditions penutupan, terutama • memeriksa monotonisitas, extensive, idempotence terpisah; • memberi failure saksi; • memakai berhingga himpunan kuasa. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-19B, B33-19C, B33-19D, B33-19E; Keterkaitan: Pada B33-19B (Fixed elements closed meets), pembaca perlu untuk family closed xi, c(∧xi)≤cxi=xi; bekal dari B33-19A ialah memeriksa monotonicity, extensive, idempotence terpisah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>B. Fixed elements closed meets</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Fixed elements closed meets: • untuk family closed xi, c(∧xi)≤cxi=xi; • extensive memberi membalik bound; • all temu fixed. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk family closed xi, c(∧xi)≤cxi=xi dan extensive memberi membalik bound pada unit Fixed elements closed meets.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk family closed xi, c(∧xi)≤cxi=xi; • extensive memberi membalik bound; • all temu fixed</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Fixed elements closed meets: untuk family closed xi, c(∧xi)≤cxi=xi. Notasi lokal: xi fixed c, m=∧i xi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) monotonisitas memberi cm≤cxi=xi setiap i,sehingga cm≤m. Contoh kerja: untuk family closed xi,c(∧xi)≤cxi=xi; extensive memberi membalik bound; all temu fixed. 2) Extensivity memberi m≤cm,sehingga m fixed;empty temu unsur terbesar juga fixed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2}), definisikan c(X)=X∪{1}. Himpunan tetapnya adalah { {1}, {1,2} }. Irisan keduanya {1} tetap; irisan keluarga kosong adalah {1,2}, juga tetap. Secara umum, jika setiap Xᵢ tetap, maka c(∩Xᵢ)⊆c(Xᵢ)=Xᵢ untuk semua i; ekstensivitas memberi kesamaan. Latihan: tentukan c(∅). Kunci: {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • untuk family closed xi, c(∧xi)≤cxi=xi; • extensive memberi membalik bound; • all temu fixed. Tujuan unit adalah pembaca dapat untuk family closed xi, c(∧xi)≤cxi=xi dan extensive memberi membalik bound pada unit Fixed elements closed meets.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A; Pemakai: B33-19C, B33-19D, B33-19E; Keterkaitan: Pada B33-19C (gabung closed elements), pembaca perlu tetapkan join_c xi=c(∨xi); bekal dari B33-19B ialah untuk family closed xi, c(∧xi)≤cxi=xi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>C. Join closed elements</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Join closed elements, periksa • tetapkan join_c xi=c(∨xi); • closed dan terkecil atas among closed; • membedakan ordinary gabung dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat tetapkan join_c xi=c(∨xi) dan closed dan terkecil atas among closed pada unit gabung closed elements.</p>

  <h4>Poin bahasan</h4>
  <p>• tetapkan join_c xi=c(∨xi); • closed dan terkecil atas among closed; • membedakan ordinary gabung</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit gabung closed elements: tetapkan join_c xi=c(∨xi). Notasi lokal: j=c(∨i xi), xi fixed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Idempotence memberi cj=j dan xi≤j. Contoh kerja: tetapkan join_c xi=c(∨xi); closed dan terkecil atas among closed; membedakan ordinary gabung. 2) Fixed batas atas y memberi∨xi≤y,lalu j≤cy=y,sehingga terkecil atas di closed subposet,bukan inherited gabung selalu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2,3}), definisikan penutupan c(X)=X∪{3} jika {1,2}⊆X, dan c(X)=X selain itu. Himpunan {1} dan {2} tertutup, tetapi gabungan biasa {1,2} tidak tertutup; gabung dalam kisi himpunan tertutup adalah c({1,2})={1,2,3}. Latihan: hitung gabung tertutup {1} dan {2}. Kunci: {1,2,3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada Join closed elements ialah • tetapkan join_c xi=c(∨xi); • closed dan terkecil atas among closed; • membedakan ordinary gabung. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B; Pemakai: B33-19D, B33-19E; Keterkaitan: Pada B33-19D (Closed-set reconstruction), pembaca perlu dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=temu closed supersets; bekal dari B33-19C ialah tetapkan join_c xi=c(∨xi). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>D. Closed-set reconstruction</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Closed-himpunan reconstruction: • dari family closed under sembarang intersections termasuk unsur terbesar, tetapkan c(x)=temu closed supersets; • cek conditions; • fixed family sama. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat dari family closed under sembarang intersections termasuk unsur terbesar, tetapkan c(x)=temu closed supersets dan cek conditions pada unit Closed-himpunan reconstruction.</p>

  <h4>Poin bahasan</h4>
  <p>• dari family closed under sembarang intersections termasuk unsur terbesar, tetapkan c(x)=temu closed supersets; • cek conditions; • fixed family sama</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Closed-himpunan reconstruction: dari family closed under sembarang intersections termasuk unsur terbesar, tetapkan c(x)=temu closed supersets. Notasi lokal: M⊆L closed sembarang meets, unsur terbesar∈M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Define cx=∧{m∈M:x≤m};temu closed membuat cx∈M dan x≤cx. Contoh kerja: dari family closed under sembarang intersections termasuk unsur terbesar,tetapkan c(x)=temu closed supersets; cek conditions; fixed family sama. 2) Inclusion kandidat sets memberi monoton;cx already M memberi c(cx)=cx dan fixed family exactly M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2}), ambil keluarga tertutup F={∅,{1},{1,2}}. Definisikan c(X) sebagai irisan semua anggota F yang memuat X. Maka c(∅)=∅, c({1})={1}, c({2})={1,2}, dan c({1,2})={1,2}. Pemetaan ini ekstensif, monoton, dan idempoten; himpunan tetapnya tepat F. Latihan: hitung c({2}). Kunci: {1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Closed-himpunan reconstruction: • dari family closed under sembarang intersections termasuk unsur terbesar, tetapkan c(x)=temu closed supersets; • cek conditions; • fixed family sama. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B, B33-19C; Pemakai: B33-19E; Keterkaitan: Pada B33-19E (Image versus fixed), pembaca perlu c²=c memberi image⊆fixed; bekal dari B33-19D ialah dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=temu closed supersets. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>E. Image versus fixed</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit citra versus fixed memeriksa • c²=c memberi citra⊆fixed; • fixed x=cx memberi membalik; • identify citra; • memperoleh induced kisi lengkap. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat c²=c memberi citra⊆fixed dan fixed x=cx memberi membalik pada unit citra versus fixed.</p>

  <h4>Poin bahasan</h4>
  <p>• c²=c memberi citra⊆fixed; • fixed x=cx memberi membalik; • identify citra; • memperoleh induced kisi lengkap</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit citra versus fixed: c²=c memberi citra⊆fixed. Notasi lokal: c operator penutupan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) y=cx implies cy=c²x=cx=y,sehingga citra⊆fixed. Contoh kerja: c²=c memberi citra⊆fixed; fixed x=cx memberi membalik; identify citra; memperoleh induced kisi lengkap. 2) y fixed implies y=cy∈citra,sehingga kesamaan;closed kisi operasi memakai temu dan ketertutupan gabung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk c(X)=X∪{1} pada P({1,2}), citra c adalah {{1},{1,2}}. Kedua himpunan itu tepat titik tetap karena c(Y)=Y jika dan hanya jika 1∈Y. Jadi Im(c)=Fix(c). Dengan urutan inklusi, keduanya membentuk kisi lengkap dua unsur. Latihan: apakah ∅ berada dalam citra c? Kunci: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit citra versus fixed membatasi analisis pada • c²=c memberi citra⊆fixed; • fixed x=cx memberi membalik; • identify citra; • memperoleh induced kisi lengkap. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B, B33-19C, B33-19D; Pemakai: B33-20D; Keterkaitan: Pada B33-20D (Image-preimage saturation), pembaca perlu untuk set map u:X→Y, c(A)=u⁻¹(u(A)); bekal dari B33-19E ialah c²=c memberi image⊆fixed. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
</details>
<details>
<summary><h2>Bab 20: Galois connection order</h2></summary>
  <p><strong>Catatan:</strong> adjungsi urutan memberi penutupan, bukan teori Galois field Buku21. Definisi Bab: f:P→Q, g:Q→P monoton, f(x)≤y iff x≤g(y); unit x≤gf(x), counit fg(y)≤y. Batas Bab: Galois connection monoton convention, bukan antitone convention yang dicampur.</p>

  <details>
  <summary><h3>A. Membuktikan adjunction</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Membuktikan adjungsi: • memeriksa dua implications untuk sembarang x, y; • menulis domains; • memperoleh unit dan counit. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan adjungsi citra-prapeta dan menurunkan unit serta counit dengan domains yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa dua implications untuk sembarang x, y; • menulis domains; • memperoleh unit dan counit</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Koneksi Galois terdiri dari peta monoton f:P→Q dan g:Q→P dengan f(x)≤y jika dan hanya jika x≤g(y); unit dan counit mengikuti ekuivalensi ini. Pertanyaan yang dijawab pada unit Membuktikan adjungsi: memeriksa dua implications untuk sembarang x, y. Notasi lokal: f:P→Q, g:Q→P adjoints.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji f(x)≤y iff x≤g(y);substitusi y=fx memberi unit x≤gfx. Contoh kerja: citra langsung u_!:P(X)→P(Y) left adjoint invers citra u⁻¹. 2) Substitusi x=gy memberi counit fgy≤y;direct-citra/prapeta follows keanggotaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u:X→Y dengan X={p,q,r}, Y={0,1}, u(p)=u(q)=0 dan u(r)=1, berlaku u({p})={0}. Maka u({p})⊆{0} benar dan {p}⊆u⁻¹({0})={p,q} juga benar. Secara umum, u(A)⊆B jika dan hanya jika setiap x∈A memenuhi u(x)∈B, yakni A⊆u⁻¹(B). Latihan: u({p,r})⊆{0}? Kunci: tidak; {p,r} juga tidak merupakan himpunan bagian u⁻¹({0})={p,q}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Membuktikan adjungsi: • memeriksa dua implications untuk sembarang x, y; • menulis domains; • memperoleh unit dan counit. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-20B, B33-20C, B33-20D, B33-20E; Keterkaitan: Pada B33-20B (Left mempertahankan joins), pembaca perlu f(sup xi)≤y iff semua fxi≤y; bekal dari B33-20A ialah memeriksa dua implications untuk arbitrary x, y. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>B. Left preserves joins</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Left mempertahankan joins: • f(sup xi)≤y iff semua fxi≤y; • universal property memberi f(sup)=sup fxi; • menyatakan existing bounds. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan left adjoint menjaga semua joins yang ada dan menyatakan teorema dual right adjoint.</p>

  <h4>Poin bahasan</h4>
  <p>• f(sup xi)≤y iff semua fxi≤y; • universal property memberi f(sup)=sup fxi; • menyatakan existing bounds</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Left mempertahankan joins: f(sup xi)≤y iff semua fxi≤y. Notasi lokal: s=sup xi existing in P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(s) atas each fxi by monotonisitas. Contoh kerja: f(sup xi)≤y iff semua fxi≤y; universal property memberi f(sup)=sup fxi; menyatakan existing bounds. 2) Jika y atas all fxi,adjungsi memberi xi≤gy semua i,maka s≤gy dan fs≤y,sehingga fs=sup fxi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan u seperti pada B33-20A, untuk A={p} dan C={r}, u(A∪C)={0,1}=u(A)∪u(C). Untuk keluarga kosong, u(∅)=∅, sehingga citra langsung juga mempertahankan gabung kosong. Latihan: hitung u({p,q}) dan u({q,r}). Kunci: keduanya masing-masing {0} dan {0,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Left mempertahankan joins, terutama • f(sup xi)≤y iff semua fxi≤y; • universal property memberi f(sup)=sup fxi; • menyatakan existing bounds. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A; Pemakai: B33-20C; Keterkaitan: Pada B33-20C (Composite gf closure), pembaca perlu unit memberi extensive; bekal dari B33-20B ialah f(sup xi)≤y iff semua fxi≤y. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>C. Composite gf closure</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Composite gf penutupan, periksa • unit memberi extensive; • maps monoton; • counit dan unit memberi gfgf=gf; • memperoleh ketertutupan dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ketertutupan gf dan interior fg dari unit-counit tanpa mengasumsikan kedua maps saling invers.</p>

  <h4>Poin bahasan</h4>
  <p>• unit memberi extensive; • maps monoton; • counit dan unit memberi gfgf=gf; • memperoleh ketertutupan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Composite gf penutupan: unit memberi extensive. Notasi lokal: c=gf, i=fg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Unit gives x≤cx,c monoton;apply g pada counit untuk c²x≤cx. Contoh kerja: unit memberi extensive; maps monoton; counit dan unit memberi gfgf=gf; memperoleh ketertutupan. 2) Unit pada cx gives membalik,sehingga ketertutupan;dual reasoning memberi i contractive idempoten interior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan u(p)=u(q)=0 dan u(r)=1, operator c=u⁻¹u memenuhi c({p})={p,q}. Mengulanginya memberi c({p,q})={p,q}; jadi c²({p})=c({p}). Secara umum, unit dan counit adjungsi memberi c(A)⊆c²(A) dan c²(A)⊆c(A), sehingga c idempoten. Latihan: hitung c({r}). Kunci: {r}.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • unit memberi extensive; • maps monoton; • counit dan unit memberi gfgf=gf; • memperoleh ketertutupan. Tujuan unit adalah pembaca mampu menurunkan ketertutupan gf dan interior fg dari unit-counit tanpa mengasumsikan kedua maps saling invers.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A, B33-20B; Pemakai: B33-20D; Keterkaitan: Pada B33-20D (Image-preimage saturation), pembaca perlu untuk set map u:X→Y, c(A)=u⁻¹(u(A)); bekal dari B33-20C ialah unit memberi extensive. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>D. Image-preimage saturation</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk citra-prapeta saturation: • untuk himpunan map u:X→Y, c(A)=u⁻¹(u(A)); • fibers gabungan description; • fixed sets saturated. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketertutupan saturation dan mengkarakterisasi fixed himpunan bagian sebagai gabungan fibers peta himpunan.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk himpunan map u:X→Y, c(A)=u⁻¹(u(A)); • fibers gabungan description; • fixed sets saturated</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit citra-prapeta saturation: untuk himpunan map u:X→Y, c(A)=u⁻¹(u(A)). Notasi lokal: u:X→Y, cA=u⁻¹u(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x∈cA iff ada a∈A dengan ux=ua,jadi cA gabungan fibers meeting A. Contoh kerja: untuk himpunan map u:X→Y,c(A)=u⁻¹(u(A)); fibers gabungan description; fixed sets saturated. 2) Saturated sets precisely unions fibers dan c(cA)=cA;contoh two points same citra harus muncul bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X={a,b,c,d}, definisikan u(a)=u(b)=1 dan u(c)=u(d)=2. Operator saturasi c(A)=u⁻¹(u(A)) mempunyai himpunan tetap ∅,{a,b},{c,d},X; setiap himpunan tetap adalah gabungan serat u. Latihan: tentukan c({b,c}). Kunci: X={a,b,c,d}.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada citra-prapeta saturation ialah • untuk himpunan map u:X→Y, c(A)=u⁻¹(u(A)); • fibers gabungan description; • fixed sets saturated. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19E, B33-20A, B33-20C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-20D tentang untuk set map u:X→Y, c(A)=u⁻¹(u(A)), subbab berikut B33-20E (Adjoint uniqueness) mengerjakan bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>E. Adjoint uniqueness</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Adjoint uniqueness memeriksa • bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; • choose x=gy dan g′y; • memakai antisimetri. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan uniqueness right adjoint pada sepasang orders yang telah ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <p>• bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; • choose x=gy dan g′y; • memakai antisimetri</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Adjoint uniqueness: bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x. Notasi lokal: g, g′ right adjoints same f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk setiap x,x≤gy iff fx≤y iff x≤g′y. Contoh kerja: bila g,g′ right adjoints f,maka x≤gy iff x≤g′y untuk semua x; choose x=gy dan g′y; memakai antisimetri. 2) Ambil x=gy dan x=g′y memberi two inequalities,sehingga kesamaan tiap y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;1&lt;2}, identitas f memiliki adjoint kanan g(x)=x karena f(x)≤y tepat ketika x≤y. Jika h(1)=2, h bukan adjoint kanan: untuk x=2,y=1, f(2)≤1 salah tetapi 2≤h(1)=2 benar. Latihan: tentukan g(1). Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Adjoint uniqueness: • bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; • choose x=gy dan g′y; • memakai antisimetri. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-20E tentang bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x, subbab berikut B33-21A (Prefixed set nonempty) mengerjakan top selalu di P; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
</details>
<details>
<summary><h2>Bab 21: Fixed point monotone pada complete kisi</h2></summary>
  <p><strong>Catatan:</strong> Tarski keberadaan tidak memerlukan continuity atau numerical contraction. Definisi Bab: f:L→L monoton, L lengkap; P={x:f(x)≤x}, μ=∧P; Q={x:x≤f(x)}. Batas Bab: Iterasi berhingga hanya berhingga L; tidak memakai transfinite iteration.</p>

  <details>
  <summary><h3>A. Prefixed set nonempty</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada pratetap himpunan nonempty: • unsur terbesar selalu di P; • inf P ada; • memakai monotonisitas fμ≤fp≤p; • conclude fμ≤μ. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat unsur terbesar selalu di P dan inf P ada pada unit pratetap himpunan nonempty.</p>

  <h4>Poin bahasan</h4>
  <p>• unsur terbesar selalu di P; • inf P ada; • memakai monotonisitas fμ≤fp≤p; • conclude fμ≤μ</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta monoton f pada kisi lengkap, P={x:f(x)≤x} dan Q={x:x≤f(x)} dipakai untuk merumuskan titik tetap terkecil dan terbesar. Pertanyaan yang dijawab pada unit pratetap himpunan nonempty: unsur terbesar selalu di P. Notasi lokal: P={x:fx≤x}, μ=∧P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) unsur terbesar∈P karena ftop≤unsur terbesar,sehingga P nonempty dan μ exist. Contoh kerja: unsur terbesar selalu di P; inf P ada; memakai monotonisitas fμ≤fp≤p; conclude fμ≤μ. 2) Untuk p∈P,μ≤p memberi fμ≤fp≤p,sehingga fμ≤μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, tetapkan f(0)=0, f(a)=1, f(1)=1. Pemetaan monoton dan himpunan pratetap P={x:f(x)≤x} adalah {0,1}: f(0)=0≤0 dan f(1)=1≤1, sedangkan f(a)=1 tidak ≤a. Karena itu temu P=0. unsur terbesar 1 selalu berada di P karena f(1)≤1. Latihan: tentukan temu P. Kunci: 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit pratetap himpunan nonempty membatasi analisis pada • unsur terbesar selalu di P; • inf P ada; • memakai monotonisitas fμ≤fp≤p; • conclude fμ≤μ. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-21B, B33-21C, B33-21D, B33-21E; Keterkaitan: Pada B33-21B (Least titik tetap proof), pembaca perlu monotonicity dari fμ≤μ memberi f(fμ)≤fμ; bekal dari B33-21A ialah top selalu di P. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Least fixed point proof</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi terkecil titik tetap bukti: • monotonisitas dari fμ≤μ memberi f(fμ)≤fμ; • jadi fμ∈P; • μ≤fμ; • memperoleh kesamaan. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat monotonisitas dari fμ≤μ memberi f(fμ)≤fμ dan jadi fμ∈P pada unit terkecil titik tetap bukti.</p>

  <h4>Poin bahasan</h4>
  <p>• monotonisitas dari fμ≤μ memberi f(fμ)≤fμ; • jadi fμ∈P; • μ≤fμ; • memperoleh kesamaan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit terkecil titik tetap bukti: monotonisitas dari fμ≤μ memberi f(fμ)≤fμ. Notasi lokal: fμ≤μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) monotonisitas memberi f(fμ)≤fμ,sehingga fμ∈P. Contoh kerja: monotonisitas dari fμ≤μ memberi f(fμ)≤fμ; jadi fμ∈P; μ≤fμ; memperoleh kesamaan. 2) Definition inf P gives μ≤fμ;gabung kesamaan dan setiap fixed x∈P memberi μ≤x,sehingga terkecil fixed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan f(0)=a, f(a)=a, f(1)=1. Praperbaiki P={x:f(x)≤x} adalah {a,1}; temu P=a. Karena f monoton dan f(a)=a, unsur a adalah titik tetap terkecil. Latihan: tentukan semua titik tetap f. Kunci: {a,1}; yang terkecil adalah a.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit terkecil titik tetap bukti: • monotonisitas dari fμ≤μ memberi f(fμ)≤fμ; • jadi fμ∈P; • μ≤fμ; • memperoleh kesamaan. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A; Pemakai: B33-21C, B33-21D, B33-21E; Keterkaitan: Pada B33-21C (Greatest titik tetap dual), pembaca perlu memakai ν=∨Q; bekal dari B33-21B ialah monotonicity dari fμ≤μ memberi f(fμ)≤fμ. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Greatest fixed point dual</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari terbesar titik tetap dual, periksa • memakai ν=∨Q; • membalik bukti; • memperoleh fν=ν; • setiap fixed≤ν dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai ν=∨Q dan membalik bukti pada unit terbesar titik tetap dual.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai ν=∨Q; • membalik bukti; • memperoleh fν=ν; • setiap fixed≤ν</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit terbesar titik tetap dual: memakai ν=∨Q. Notasi lokal: Q={x:x≤fx}, ν=∨Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) unsur terkecil∈Q dan setiap q≤fq≤fν memberi ν≤fν. Contoh kerja: unsur terkecil menjamin Q nonempty. 2) monotonisitas memberi fν≤f(fν),jadi fν∈Q dan fν≤ν;fixed kesamaan,dan setiap fixed≤ν.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, definisikan f(0)=0, f(a)=a, f(1)=a. Prapasca-titik Q={x:x≤f(x)} adalah {0,a}; gabung Q=a. Karena f(a)=a, unsur a titik tetap terbesar. Latihan: tentukan semua titik tetap f. Kunci: {0,a}; yang terbesar adalah a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah terbesar titik tetap dual, terutama • memakai ν=∨Q; • membalik bukti; • memperoleh fν=ν; • setiap fixed≤ν. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B; Pemakai: B33-21D, B33-21E; Keterkaitan: Pada B33-21D (Finite monoton iteration), pembaca perlu mulai x0=bottom, x_(n+1)=f(xn); bekal dari B33-21C ialah memakai ν=∨Q. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Finite monotone iteration</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk berhingga monoton iteration: • mulai x0=unsur terkecil, x_(n+1)=f(xn); • induction sequence increasing; • berhingga forces stabilization fixed terkecil. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mulai x0=unsur terkecil, x_(n+1)=f(xn) dan induction sequence increasing pada unit berhingga monoton iteration.</p>

  <h4>Poin bahasan</h4>
  <p>• mulai x0=unsur terkecil, x_(n+1)=f(xn); • induction sequence increasing; • berhingga forces stabilization fixed terkecil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit berhingga monoton iteration: mulai x0=unsur terkecil, x_(n+1)=f(xn). Notasi lokal: x0=unsur terkecil, x_(r+1)=f(xr), L berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x0≤x1 dan monotonisitas menginduksi increasing sequence. Contoh kerja: mulai x0=unsur terkecil,x_(n+1)=f(xn); induction sequence increasing; berhingga forces stabilization fixed terkecil. 2) Finiteness forces adjacent kesamaan setelah finitely many ketat increases;induksi xr≤p tiap fixed p memberi limit terkecil fixed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, tetapkan f(0)=a, f(a)=1, f(1)=1. Mulai dari unsur terkecil x₀=0, iterasi memberi x₁=a, x₂=1, x₃=1. Urutan meningkat dan stabil di 1; f(1)=1. Tidak ada titik tetap lebih kecil, sebab f(0)≠0 dan f(a)≠a. Latihan: jika mulai dari a, ke mana iterasi berhenti? Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • mulai x0=unsur terkecil, x_(n+1)=f(xn); • induction sequence increasing; • berhingga forces stabilization fixed terkecil. Tujuan unit adalah pembaca dapat mulai x0=unsur terkecil, x_(n+1)=f(xn) dan induction sequence increasing pada unit berhingga monoton iteration.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B, B33-21C; Pemakai: B33-21E; Keterkaitan: Pada B33-21E (Fixed points tidak semua prefixed), pembaca perlu memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1; bekal dari B33-21D ialah mulai x0=bottom, x_(n+1)=f(xn). Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Fixed points tidak semua prefixed</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit titik-titik tetap tidak semua pratetap memeriksa • memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1; • a pratetap tetapi bukan fixed; • memisahkan sets. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1 dan a pratetap tetapi bukan fixed pada unit titik-titik tetap tidak semua pratetap.</p>

  <h4>Poin bahasan</h4>
  <p>• memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1; • a pratetap tetapi bukan fixed; • memisahkan sets</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit titik-titik tetap tidak semua pratetap: memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1. Notasi lokal: f:C3→C3, f0=0, fa=0, f1=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Images ordered0≤0≤1,sehingga monoton. Contoh kerja: terkecil fixed0,greatest1. 2) a pratetap karena fa=0≤a,tetapi bukan fixed;fixed himpunan{0,1},least0/greatest1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, tetapkan f(0)=0, f(a)=0, f(1)=1. Pemetaan ini monoton. Unsur a memenuhi f(a)=0≤a, sehingga a pratetap, tetapi f(a)≠a sehingga bukan titik tetap. Ini menunjukkan himpunan pratetap dapat lebih besar daripada himpunan titik tetap. Latihan: apakah 1 titik tetap? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Objek yang diperiksa pada titik-titik tetap tidak semua pratetap ialah • memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1; • a pratetap tetapi bukan fixed; • memisahkan sets. Contoh hanya menjadi saksi untuk kasus yang dihitung; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B, B33-21C, B33-21D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-21E tentang memberi monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1, subbab berikut B33-22A (Dossier divisor12) mengerjakan bangun relation relasi habis-bagi; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 22: Dossier kisi, sertifikat dan batas</h2></summary>
  <p><strong>Catatan:</strong> Counterexamples dan universal bukti tidak saling menggantikan. Definisi Bab: D12 himpunan pembagi 12, M3, N5, chains dan powersets memakai urutan eksplisit. Batas Bab: Tidak membuka Boolean ring32, logic normal forms, ordinal/kardinal atau crypto kisis37.</p>

  <details>
  <summary><h3>A. Dossier divisor12</h3></summary>
  <p><strong>Catatan:</strong>Perhatian pada Dossier divisor12: • bangun relation relasi habis-bagi; • compute semua meets/joins; • cocokkan gcd/lcm dan prime exponents. Pastikan hipotesis teorema dipenuhi sebelum menerapkan hasil pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bangun relation relasi habis-bagi dan compute semua meets/joins pada unit Dossier divisor12.</p>

  <h4>Poin bahasan</h4>
  <p>• bangun relation relasi habis-bagi; • compute semua meets/joins; • cocokkan gcd/lcm dan prime exponents</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh D₁₂, M₃, N₅, rantai, dan himpunan kuasa selalu disertai urutan yang digunakan secara eksplisit. Pertanyaan yang dijawab pada unit Dossier divisor12: bangun relation relasi habis-bagi. Notasi lokal: D12 positive himpunan pembagi 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Encode d=2^α3^β dengan 0≤α≤2,0≤β≤1;relasi habis-bagi per koordinat. Contoh kerja: bangun relation relasi habis-bagi; compute semua meets/joins; cocokkan gcd/lcm dan prime exponents. 2) Gcd/lcm coordinate min/max memberi iso rantai C₃×rantai C₂,sehingga distributif dan eksplisit tables cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kisi pembagi D₁₂={1,2,3,4,6,12} isomorfik dengan C₃×C₂ melalui d=2ᵅ3ᵝ↦(α,β), dengan 0≤α≤2 dan 0≤β≤1. Operasi gcd/lcm menjadi minimum/maksimum koordinat, sehingga D₁₂ distributif dan modular. Bandingkan dengan M₃ yang modular tetapi tidak distributif serta N₅ yang tidak modular. Latihan: citra 12 pada pemetaan eksponen apa? Kunci: (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pembahasan Dossier divisor12: • bangun relation relasi habis-bagi; • compute semua meets/joins; • cocokkan gcd/lcm dan prime exponents. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika menjadi hipotesis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03C, B33-12D; Pemakai: B33-22B, B33-22C, B33-22D, B33-22E; Keterkaitan: Pada B33-22B (Dossier tiga sifat), pembaca perlu bandingkan rantai C₃, M3, N5; bekal dari B33-22A ialah bangun relation relasi habis-bagi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011), Bab 1, 2, 3, dan 5.</p>

</details>
  <details>
  <summary><h3>B. Dossier tiga sifat</h3></summary>
  <p><strong>Catatan:</strong>Batas interpretasi Dossier tiga sifat: • bandingkan rantai C₃, M3, N5; • berikan saksi komplemen/distributivitas/modularitas; • nyatakan positive universal case. Bedakan hasil contoh berhingga dari pernyataan umum tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bandingkan rantai C₃, M3, N5 dan berikan saksi komplemen/distributivitas/modularitas pada unit Dossier tiga sifat.</p>

  <h4>Poin bahasan</h4>
  <p>• bandingkan rantai C₃, M3, N5; • berikan saksi komplemen/distributivitas/modularitas; • nyatakan positive universal case</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier tiga sifat: bandingkan rantai C₃, M3, N5. Notasi lokal: rantai C₃, M3, N5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) rantai C₃ min/max distributif tetapi middle tidak berkomplemen;M3 table modular/berkomplemen dengan D saksi gagal. Contoh kerja: bandingkan rantai C₃,M3,N5; berikan saksi komplemen/distributivitas/modularitas; nyatakan positive universal case. 2) N5 saksi a≤b,c memberi modular failure,sehingga tiga sifat terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan C₃, M₃, dan N₅. C₃ adalah kisi distributif dan modular, tetapi tidak semua unsurnya berkomplemen. M₃ modular dan setiap atom memiliki komplemen, tetapi tidak distributif. N₅ tidak modular: dengan a≤b dan c tak sebanding, a∨(c∧b)=a sedangkan (a∨c)∧b=b. Latihan: struktur mana yang menjadi contoh modular tetapi tidak distributif? Kunci: M₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit Dossier tiga sifat membatasi analisis pada • bandingkan rantai C₃, M3, N5; • berikan saksi komplemen/distributivitas/modularitas; • nyatakan positive universal case. Hasil tidak dipindahkan ke urutan atau kisi lain tanpa memeriksa definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta pemilik teori kisi), pembaca perlu merujuk Kesetaraan Boolean32 dan grup subkisis sebagai examples saja; bekal dari B33-22B ialah bandingkan rantai C₃, M3, N5. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011), Bab 1, 2, 3, dan 5.</p>

</details>
  <details>
  <summary><h3>C. Dossier congruence quotient</h3></summary>
  <p><strong>Catatan:</strong>Catatan: ketika mempelajari Dossier kongruensi hasil bagi, periksa • collapse interval rantai C₃; • hitung classes dan operasi; • buktikan first iso map dan nyatakan dengan jelas domain serta operasi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat collapse interval rantai C₃ dan hitung classes dan operasi pada unit Dossier kongruensi hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• collapse interval rantai C₃; • hitung classes dan operasi; • buktikan first iso map</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier kongruensi hasil bagi: collapse interval rantai C₃. Notasi lokal: C3 hasil bagi partition{{0, a}, {1}}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Min/max kelas operasi independent wakil-wakil karena konveks blocks. Contoh kerja: collapse interval rantai C₃; hitung classes dan operasi; buktikan first iso map. 2) Map 0,a↦0 dan 1↦1 hom,kernelpair partition dan first iso hasil bagi C2;nonconvex{{0,1},{a}} ditolak dengan temu a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, ambil kongruensi θ dengan kelas {0,a} dan {1}. Hasil bagi memiliki dua kelas [0]&lt;[1]. Operasinya [0]∧[1]=[0] dan [0]∨[1]=[1]. Pemetaan q(0)=q(a)=[0], q(1)=[1] mempertahankan temu dan gabung serta surjektif ke C₂. Latihan: berapa unsur C₃/θ? Kunci: dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus unit Dossier kongruensi hasil bagi: • collapse interval rantai C₃; • hitung classes dan operasi; • buktikan first iso map. Kesimpulan dibatasi pada objek dan hipotesis yang tercantum; penerapan pada kisi lain harus memeriksa kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09D, B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta pemilik teori kisi), pembaca perlu merujuk Kesetaraan Boolean32 dan grup subkisis sebagai examples saja; bekal dari B33-22C ialah collapse interval rantai C₃. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011), Bab 1, 2, 3, dan 5.</p>

</details>
  <details>
  <summary><h3>D. Dossier representasi finite</h3></summary>
  <p><strong>Catatan:</strong>Pemeriksaan kritis untuk Dossier representasi berhingga: • menghitung J(rantai C₃)={a, 1} dengan a kurang dari 1; • menulis tiga downset dan invers gabung; • membedakan dari Boolean himpunan kuasa classification. Jangan menyimpulkan sifat distributif, modular, atau lengkap tanpa verifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenumerasi downset∅, {a}, {a, 1} dan memeriksa alasannya pada “Dossier representasi berhingga”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung J(rantai C₃)={a, 1} dengan a kurang dari 1; • menulis tiga downset dan invers gabung; • membedakan dari Boolean himpunan kuasa classification</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier representasi berhingga: menghitung J(rantai C₃)={a, 1} dengan a kurang dari 1. Notasi lokal: J(C3)={a, 1}, a kurang dari 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Enumerasi downset∅,{a},{a,1}. Contoh kerja: J berurutan menghasilkan 3 downset,bukan4; uji relasi J(rantai C₃)={a, 1} dan catat asumsi yang dipakai. 2) Invers gabung mengirimnya0,a,1 dan operasi gabungan/irisan cocok min/max,sehingga representation size3 bukan powerset4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C₃={0&lt;a&lt;1}, unsur gabung-irreducible adalah J(C₃)={a,1}. downset J adalah ∅, {a}, dan {a,1}; jumlahnya tiga. Pemetaan x↦{j∈J:j≤x} mengirim 0 ke ∅, a ke {a}, dan 1 ke {a,1}, sehingga memberi isomorfisme dengan kisi downset. Latihan: citra a apa? Kunci: {a}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menelaah Dossier representasi berhingga, terutama • menghitung J(rantai C₃)={a, 1} dengan a kurang dari 1; • menulis tiga downset dan invers gabung; • membedakan dari Boolean himpunan kuasa classification. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta pemilik teori kisi), pembaca perlu merujuk Kesetaraan Boolean32 dan grup subkisis sebagai examples saja; bekal dari B33-22D ialah menghitung J(rantai C₃)={a, 1} dengan a kurang dari 1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011), Bab 1, 2, 3, dan 5.</p>

</details>
  <details>
  <summary><h3>E. Peta pemilik teori kisi</h3></summary>
  <p><strong>Catatan:</strong>Catatan editorial: unit Peta pemilik teori kisi memeriksa • Mendefinisikan u₊ dan u⁻¹ pada himpunan kuasa; • Membuktikan u₊(A)⊆B jika dan hanya jika A⊆u⁻¹(B); • Menjelaskan bahwa kedua pemetaan monoton dan memenuhi adjungsi.. Contoh hanya menjadi saksi untuk data yang dihitung; generalisasi memerlukan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan koneksi Galois monoton melalui pasangan citra langsung dan prapeta, serta membedakannya dari konvensi koneksi Galois antitone.</p>

  <h4>Poin bahasan</h4>
  <p>• Mendefinisikan u₊ dan u⁻¹ pada himpunan kuasa; • Membuktikan u₊(A)⊆B jika dan hanya jika A⊆u⁻¹(B); • Menjelaskan bahwa kedua pemetaan monoton dan memenuhi adjungsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pemetaan u:X→Y, citra langsung u₊:P(X)→P(Y) didefinisikan oleh u₊(A)={u(x):x∈A}; prapeta u⁻¹:P(Y)→P(X) didefinisikan oleh u⁻¹(B)={x∈X:u(x)∈B}. Keduanya monoton terhadap inklusi dan memenuhi u₊(A)⊆B ⇔ A⊆u⁻¹(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung citra langsung u₊(A). 2) Hitung prapeta u⁻¹(B). 3) Periksa kesetaraan u₊(A)⊆B dan A⊆u⁻¹(B). 4) Jangan mencampur adjungsi monoton ini dengan pasangan antitone yang menggunakan dua operator pembalik urutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil u:X→Y, X={p,q,r}, Y={0,1}, dengan u(p)=u(q)=0 dan u(r)=1. Peta citra langsung u₊:P(X)→P(Y) dan prapeta u⁻¹:P(Y)→P(X) keduanya monoton serta memenuhi u₊(A)⊆B jika dan hanya jika A⊆u⁻¹(B). Untuk A={p}, B={0}, kedua inklusi benar. Latihan: tentukan u⁻¹({1}). Kunci: {r}.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup: • Mendefinisikan u₊ dan u⁻¹ pada himpunan kuasa; • Membuktikan u₊(A)⊆B jika dan hanya jika A⊆u⁻¹(B); • Menjelaskan bahwa kedua pemetaan monoton dan memenuhi adjungsi.. Tujuan unit adalah pembaca dapat menjelaskan koneksi Galois monoton melalui pasangan citra langsung dan prapeta, serta membedakannya dari konvensi koneksi Galois antitone.; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A, B33-22B, B33-22C, B33-22D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Penutup Buku 33: unit B33-22E mengakhiri Dossier kisi, sertifikat dan batas dengan merujuk Kesetaraan Boolean32 dan grup subkisis sebagai examples saja; catat batas yang digunakan dan jangan memperluasnya ke rumpun lain Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011), Bab 1, 2, 3, dan 5.</p>

</details>
</details>
