<h1>Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean</h1>
<h2>Daftar Bab Buku 33</h2>
<details>
<summary><h2>Bab 1: Poset dan order sebelum operasi</h2></summary>
  <p><strong>Catatan:</strong> Batas: teori kisi dan kisi terurut — distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika sederhana di Buku 32; ordinal serta kardinal milik Logika Matematika; kisi untuk kripto di Buku 37. Hasse diagram hanya mewakili relation, tidak menggantikan definisinya. Definisi Bab: (P, ≤) reflexive, antisymmetric, transitive; x&lt;y berarti≤ dan≠. Batas Bab: Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.</p>

  <details>
  <summary><h3>A. Uji tiga aksioma order</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Uji tiga aksioma order: contoh Relasi habis-bagi pada poset bilangan bulat positif,tetapi pada semua integers hanya praurutan sebelum quotient associates memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan refleksivitas, antisimetri, transitivitas; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan refleksivitas, antisimetri, transitivitas dan mencari pasangan/triple gagal pada unit Uji tiga aksioma order.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan refleksivitas, antisimetri, transitivitas; • mencari pasangan/triple gagal; • menulis himpunan pembawa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Poset (P,≤) memiliki relasi refleksif, antisimetris, dan transitif; x&lt;y berarti x≤y dan x≠y. Pertanyaan yang dijawab pada unit Uji tiga aksioma order: membedakan refleksivitas, antisimetri, transitivitas. Notasi lokal: P bilangan bulat positif, a≤b iff a∣b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∣a;dua divisibilities a∣b,b∣a memaksa a=b oleh positivity. Contoh kerja: Relasi habis-bagi pada poset bilangan bulat positif,tetapi pada semua integers hanya praurutan sebelum quotient associates. 2) a∣b∣c memberi a∣c dengan multiplying quotients;untuk semua bilangan bulat,1 dan−1 melanggar antisimetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P={1,2,3,6} dengan relasi a≤b jika a membagi b, berlaku 2≤6 dan 3≤6. Setiap a membagi dirinya; jika a membagi b dan b membagi a untuk bilangan positif, maka a=b; dan jika a|b serta b|c, maka a|c. Pada bilangan bulat tak nol, 1|-1 dan -1|1 tetapi 1≠-1, sehingga antisimetri gagal. Latihan: apakah relasi membagi pada {1,2,4,8} merupakan urutan parsial? Kunci: ya, ketiga aksioma terpenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-01B, B33-01C, B33-01D, B33-01E; Keterkaitan: Pada B33-01B (Comparable dan chain), pembaca perlu memeriksa x≤y atau y≤x; bekal dari B33-01A ialah membedakan refleksivitas, antisimetri, transitivitas. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>B. Comparable dan chain</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Comparable dan chain: contoh Divisors12 mempunyai2 dan 3 tak sebanding memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa x≤y atau y≤x; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah a∣b atau b∣a dan memeriksa alasannya pada “Sebanding dan chain”.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa x≤y atau y≤x; • mendefinisikan chain subset; • membedakan partial dan urutan total</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Comparable dan chain: memeriksa x≤y atau y≤x. Notasi lokal: a, b divisors12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah a∣b atau b∣a. Contoh kerja: Divisors12 mempunyai2 dan 3 tak sebanding. 2) Pada 2,3,keduanya gagal sehingga tak sebanding;chain adalah subset dengan setiap pair sebanding,bukan seluruh poset otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Divisors12 mempunyai2 dan 3 tak sebanding. Di divisors12, 2 dan 3 tak sebanding, tetapi1 least dan 12 greatest. Covers1≺2≺4≺12 memberi chain length3. Poset dua unsur tak sebanding justru dua minimal tanpa least, meski himpunan pembawa berhingga. Penyelesaian: Uji apakah a∣b atau b∣a. Pemeriksaan: Pada 2,3,keduanya gagal sehingga tak sebanding;chain adalah subset dengan setiap pair sebanding,bukan seluruh poset otomatis. Latihan: membedakan partial dan urutan total.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Comparable dan chain dibatasi pada • memeriksa x≤y atau y≤x; • mendefinisikan chain subset; • membedakan partial dan urutan total. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A; Pemakai: B33-01C, B33-01D, B33-01E; Keterkaitan: Pada B33-01C (Minimal bukan least), pembaca perlu membedakan tiada unsur strictly below dan berada di bawah semua; bekal dari B33-01B ialah memeriksa x≤y atau y≤x. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>C. Minimal bukan least</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Minimal bukan least: contoh Poset dua tak sebanding unsur punya dua minimal,tanpa least memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan tiada unsur strictly below dan berada di bawah semua; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan tiada unsur strictly below dan berada di bawah semua dan memberi dua minima pada unit Minimal bukan least.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan tiada unsur strictly below dan berada di bawah semua; • memberi dua minima; • least bila ada unik</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Minimal bukan least: membedakan tiada unsur strictly below dan berada di bawah semua. Notasi lokal: P={a, b}, a, b tak sebanding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tidak ada unsur strictly below a maupun b,jadi keduanya minimal. Contoh kerja: Poset dua tak sebanding unsur punya dua minimal,tanpa least; uji relasi P={a, b} dan catat asumsi yang dipakai. 2) Least harus≤keduanya,tetapi tidak ada candidate;least bila ada unique oleh antisimetri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil P={a,b,c} dengan a<c dan b<c, sedangkan a dan b tidak sebanding. Tidak ada unsur di bawah a atau b, sehingga keduanya minimal. Tidak ada unsur yang berada di bawah semua anggota P; jadi P tidak memiliki unsur terkecil, walaupun c adalah unsur terbesar. Latihan: tambahkan d dengan d<a dan d<b. Kunci: d menjadi unsur terkecil dan satu-satunya unsur minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Minimal bukan least: • membedakan tiada unsur strictly below dan berada di bawah semua; • memberi dua minima; • least bila ada unik. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B; Pemakai: B33-01D; Keterkaitan: Pada B33-01D (Cover dan diagram), pembaca perlu menghapus refleksif/transitif edges; bekal dari B33-01C ialah membedakan tiada unsur strictly below dan berada di bawah semua. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>D. Cover dan diagram</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Cover dan diagram: contoh Pada divisors12,1≺2≺4≺12 dan 1≺3≺6≺12 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghapus refleksif/transitif edges; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat edge x→y ketika x kurang dari y tanpa z satisfying x kurang dari z kurang dari y dan memeriksa alasannya pada “Cover dan diagram”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghapus refleksif/transitif edges; • menggambar x≺y bila tiada intermediate; • merekonstruksi relation melalui paths</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Cover dan diagram: menghapus refleksif/transitif edges. Notasi lokal: x≺y cover di berhingga P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpan edge x→y ketika x kurang dari y tanpa z satisfying x kurang dari z kurang dari y. Contoh kerja: Pada divisors12,1≺2≺4≺12 dan 1≺3≺6≺12. 2) Setiap relation strict dapat dipulihkan via berhingga cover paths;hilangkan loops dan transitif edges pada diagram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, relasi cover adalah 1≺2, 1≺3, 2≺4, 2≺6, 3≺6, 4≺12, dan 6≺12. Relasi 1<4 bukan cover karena ada 2 di antaranya. Latihan: apakah 2≺6? Kunci: ya, tidak ada pembagi 12 yang berada ketat di antara 2 dan 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Cover dan diagram dibatasi pada • menghapus refleksif/transitif edges; • menggambar x≺y bila tiada intermediate; • merekonstruksi relation melalui paths. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B, B33-01C; Pemakai: B33-16B; Keterkaitan: Pada B33-16B (Cover criterion finite), pembaca perlu jika j punya unique lower cover c maka proper x kurang dari j berada≤c; bekal dari B33-01D ialah menghapus refleksif/transitif edges. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>E. Order isomorphism</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Order isomorphism: contoh Identity antichain2→chain2 monotone bijective tetapi invers tidak monotone memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa bijection menjaga dan merefleksi≤; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa bijection menjaga dan merefleksi≤ dan invers monotone pada unit Order isomorphism.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa bijection menjaga dan merefleksi≤; • invers monotone; • membedakan bijective monotone umum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Order isomorphism: memeriksa bijection menjaga dan merefleksi≤. Notasi lokal: f antichain2→chain2 bijection.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Monotonicity domain hanya mensyaratkan refleksif pairs,sehingga f monotone. Contoh kerja: Identity antichain2→chain2 monotone bijective tetapi invers tidak monotone. 2) Invers memetakan strict chain pair ke tak sebanding points,jadi tidak monotone;bijection monotone belum iso.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Domain A={p,q} adalah anti-rantai, sedangkan B={0,1} dengan 0<1 adalah rantai. Pemetaan f(p)=0 dan f(q)=1 bijektif serta monoton karena di A tidak ada pasangan berbeda yang harus dipertahankan urutannya. Inversnya tidak monoton: 0<1, tetapi p dan q tidak sebanding. Jadi f bukan isomorfisme urutan. Latihan: apakah pemetaan identitas dari rantai {0<1} ke anti-rantai {p,q} monoton? Kunci: tidak, sebab 0<1 tidak dipertahankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Order isomorphism: • memeriksa bijection menjaga dan merefleksi≤; • invers monotone; • membedakan bijective monotone umum. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B; Pemakai: B33-04D; Keterkaitan: Pada B33-04D (Order dari algebra laws), pembaca perlu membuktikan refleksif, antisimetris, transitif relation a∧b=a; bekal dari B33-01E ialah memeriksa bijection menjaga dan merefleksi≤. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Upper bounds dan least bound</h2></summary>
  <p><strong>Catatan:</strong> Least upper bound lebih kuat dari maximal upper bound. Definisi Bab: Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual. Batas Bab: Existence bounds diperiksa, bukan diasumsikan finite berarti lattice.</p>

  <details>
  <summary><h3>A. Menghitung upper bounds</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Menghitung upper bounds: contoh Batas-batas atas2,3 pada divisors12 ialah6,12 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menelusuri semua candidates≥dua unsur; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menelusuri semua candidates≥dua unsur dan mencatat seluruh set pada unit Menghitung upper bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• menelusuri semua candidates≥dua unsur; • mencatat seluruh set; • memisahkan membership S</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ub(S)={u:s≤u untuk semua s∈S}; supremum adalah batas atas terkecil dan infimum didefinisikan secara dual. Pertanyaan yang dijawab pada unit Menghitung upper bounds: menelusuri semua candidates≥dua unsur. Notasi lokal: Ub{2, 3} di divisors12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Scan1,2,3,4,6,12 untuk relasi habis-bagi oleh2 dan 3. Contoh kerja: Batas-batas atas2,3 pada divisors12 ialah6,12. 2) Candidates6,12;least6 karena6∣12,sementara members input tidak perlu batas-batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P={1,2,3,4,6,12} dengan relasi membagi, batas atas {2,3} adalah unsur yang habis dibagi 2 dan 3, yaitu {6,12}. Karena 6|12, unsur 6 adalah batas atas terkecil; maka sup{2,3}=6. Perhatikan bahwa 2 dan 3 sendiri bukan batas atas. Latihan: tentukan sup{4,6} pada P yang sama. Kunci: satu-satunya batas atasnya 12, sehingga supremumnya 12.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-02B, B33-02C, B33-02D, B33-02E; Keterkaitan: Pada B33-02B (Least upper bound unik), pembaca perlu bila u, v keduanya least, maka u≤v dan v≤u; bekal dari B33-02A ialah menelusuri semua candidates≥dua unsur. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>B. Least upper bound unik</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Least upper bound unik: Sup{2,3}=6,bukan12. Gunakan ilustrasi tersebut untuk bila u, v keduanya least, maka u≤v dan v≤u; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bila u, v keduanya least, maka u≤v dan v≤u dan antisimetri memberi equality pada unit Least upper bound unik.</p>

  <h4>Poin bahasan</h4>
  <p>• bila u, v keduanya least, maka u≤v dan v≤u; • antisimetri memberi equality; • menyatakan existence terpisah</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Least upper bound unik: bila u, v keduanya least, maka u≤v dan v≤u. Notasi lokal: u, v least batas-batas atas S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena u least dan v upper,u≤v. Contoh kerja: bila u,v keduanya least,maka u≤v dan v≤u; antisimetri memberi equality; menyatakan existence terpisah. 2) Karena v least dan u upper,v≤u;antisimetri memberi equality tanpa mengklaim existence.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sup{2, 3}=6, bukan12. Pada divisors12, batas-batas atas2, 3 adalah 6, 12 dan join6. Batas-batas bawah4, 6 adalah 1, 2 dan meet2. Pada four-point poset a, b&lt;c, d, dua tak sebanding batas-batas atas menolak join(a, b). Penyelesaian: Karena u least dan v upper,u≤v. Pemeriksaan: Karena v least dan u upper,v≤u;antisimetri memberi equality tanpa mengklaim existence. Latihan: pada poset pembagi 12 yang sama, daftarkan batas atas {3,4} dan tentukan supremumnya (kunci: batas atas hanya {12}, sup=12; existence diperiksa dahulu, baru uniqueness dipakai).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Least upper bound unik: Sup{2,3}=6,bukan12. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A; Pemakai: B33-02C, B33-02D, B33-02E; Keterkaitan: Pada B33-02C (Greatest lower bound), pembaca perlu membalik inequalities batas bawah; bekal dari B33-02B ialah bila u, v keduanya least, maka u≤v dan v≤u. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>C. Greatest lower bound</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Greatest lower bound: contoh Inf{4,6}=2 pada divisors12 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membalik inequalities batas bawah; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membalik inequalities batas bawah dan mencari greatest candidate pada unit Greatest lower bound.</p>

  <h4>Poin bahasan</h4>
  <p>• membalik inequalities batas bawah; • mencari greatest candidate; • memakai uniqueness dual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Greatest lower bound: membalik inequalities batas bawah. Notasi lokal: Lb{4, 6} di divisors12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Common divisors1,2 ialah seluruh batas-batas bawah. Contoh kerja: Inf{4,6}=2 pada divisors12. 2) Karena1∣2,greatest2 dan inf{4,6}=2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pembagi 12, batas bawah {4,6} ialah {1,2}; karena 1|2, batas bawah terbesar adalah 2. Jadi inf{4,6}=2. Latihan: tentukan inf{4,12}. Kunci: 4, sebab 4 membagi 4 dan 12 serta merupakan batas bawah terbesar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Greatest lower bound: • membalik inequalities batas bawah; • mencari greatest candidate; • memakai uniqueness dual. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B; Pemakai: B33-02D, B33-02E; Keterkaitan: Pada B33-02D (Bounds subset kosong), pembaca perlu kondisi universal kosong membuat semua unsur upper/batas-batas bawah; bekal dari B33-02C ialah membalik inequalities batas bawah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>D. Bounds subset kosong</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Bounds subset kosong: Ini perlu untuk kisi lengkap,bukan convention angka0,1. Gunakan ilustrasi tersebut untuk kondisi universal kosong membuat semua unsur upper/batas-batas bawah; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat kondisi universal kosong membuat semua unsur upper/batas-batas bawah dan sup∅=bottom jika ada pada unit Bounds subset kosong.</p>

  <h4>Poin bahasan</h4>
  <p>• kondisi universal kosong membuat semua unsur upper/batas-batas bawah; • sup∅=bottom jika ada; • inf∅=top</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Bounds subset kosong: kondisi universal kosong membuat semua unsur upper/batas-batas bawah. Notasi lokal: S=∅⊆P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap u satisfies semua s≤u secara vacuous,sehingga Ub∅=P dan Lb∅=P. Contoh kerja: kondisi universal kosong membuat semua unsur upper/batas-batas bawah; sup∅=bottom jika ada; inf∅=top. 2) Sup∅ ialah least P,inf∅ greatest P,bila endpoints exist.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai P={0<1}, setiap unsur memenuhi pernyataan “untuk semua s∈∅, s≤u” dan “untuk semua s∈∅, u≤s” secara vakum. Jadi Ub(∅)=Lb(∅)=P, sup∅=0 (unsur terkecil), dan inf∅=1 (unsur terbesar). Latihan: pada anti-rantai {a,b}, apakah sup∅ ada? Kunci: tidak, karena tidak ada unsur terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Bounds subset kosong: Ini perlu untuk kisi lengkap,bukan convention angka0,1. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B, B33-02C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-02D tentang kondisi universal kosong membuat semua unsur upper/batas-batas bawah, subbab berikut B33-02E (Poset tanpa join) mengerjakan mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>E. Poset tanpa join</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Poset tanpa join: contoh Empat unsur a,b&lt;c,d adalah poset bukan lattice memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation dan tidak ada batas atas terkecil pada unit Poset tanpa join.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; • tidak ada batas atas terkecil; • memberi certificate</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Poset tanpa join: mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation. Notasi lokal: P={a, b, c, d}, a, b&lt;c, d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ub{a,b}={c,d}. Contoh kerja: Empat unsur a,b&lt;c,d adalah poset bukan lattice. 2) c,d tak sebanding sehingga tidak ada batas atas terkecil;poset ini bukan lattice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil P={a,b,c,d} dengan a<c, a<d, b<c, dan b<d; tidak ada relasi lain di antara unsur berbeda. Batas atas {a,b} ialah {c,d}. Karena c dan d tidak sebanding, tidak ada batas atas terkecil; join a dan b tidak ada. Satu pasangan ini menjadi sertifikat bahwa P bukan kisi. Latihan: tambahkan relasi c<d. Kunci: join(a,b)=c.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Poset tanpa join: • mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation; • tidak ada batas atas terkecil; • memberi certificate. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B, B33-02C; Pemakai: B33-03A; Keterkaitan: Pada B33-03A (Menguji lattice finite), pembaca perlu menghitung lower/batas-batas atas semua pairs; bekal dari B33-02E ialah mengambil a, b minimal dengan tak sebanding batas-batas atas c, d tanpa relation. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Definisi lattice dan contoh</h2></summary>
  <p><strong>Catatan:</strong> Setiap pasangan perlu meet dan join; operasi mengikuti order. Definisi Bab: L nonempty lattice, a∧b=inf{a, b}, a∨b=sup{a, b}. Batas Bab: Join bukan otomatis penjumlahan, meet bukan perkalian.</p>

  <details>
  <summary><h3>A. Menguji lattice finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Menguji lattice finite: contoh Poset diamond4 adalah powerset dua points,lattice memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung lower/batas-batas atas semua pairs; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenumerasi shared lower/batas-batas atas dan cari greatest/least candidates dan memeriksa alasannya pada “Menguji lattice berhingga”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung lower/batas-batas atas semua pairs; • memeriksa unique greatest/least; • gagal satu pair cukup</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi tak kosong L memiliki a∧b=inf{a,b} dan a∨b=sup{a,b} untuk setiap pasangan a,b∈L. Pertanyaan yang dijawab pada unit Menguji lattice finite: menghitung lower/batas-batas atas semua pairs. Notasi lokal: Berhingga P dan pair(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Enumerasi shared lower/batas-batas atas dan cari greatest/least candidates. Contoh kerja: Poset diamond4 adalah powerset dua points,lattice. 2) Jika semua pairs punya dua bounds unik,P lattice;pair gagal menjadi certificate terlabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada diamond M₃={0,a,b,c,1}, setiap pasangan memiliki temu dan gabung. Untuk a,b, batas bawah bersama hanya 0 sehingga a∧b=0; batas atas bersama hanya 1 sehingga a∨b=1. Pasangan sebanding, misalnya a,1, memiliki temu a dan gabung 1. Latihan: pada empat unsur a,b,c,d dengan a,b< c,d dan c,d tidak sebanding, apakah poset itu kisi? Kunci: tidak; pasangan a,b tidak memiliki gabung.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02E; Pemakai: B33-03B, B33-03C, B33-03D, B33-03E; Keterkaitan: Pada B33-03B (Chain lattice), pembaca perlu memakai min/max untuk tiap pair; bekal dari B33-03A ialah menghitung lower/batas-batas atas semua pairs. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Chain lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Chain lattice: contoh Z dengan usual urutan kisi,tanpa top/bottom memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai min/max untuk tiap pair; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai min/max untuk tiap pair dan membuktikan bound properties pada unit Chain lattice.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai min/max untuk tiap pair; • membuktikan bound properties; • memperoleh lattice</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Chain lattice: memakai min/max untuk tiap pair. Notasi lokal: Chain C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk x≤y,min(x,y)=x dan max(x,y)=y. Contoh kerja: Z dengan usual urutan kisi,tanpa top/bottom. 2) Semua batas-batas bawah pair≤x dan semua batas-batas atas≥y,sehingga binary lattice bahkan C=Z tanpa endpoints.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0<a<1}, temu dua unsur adalah nilai yang lebih kecil dan gabungnya nilai yang lebih besar. Maka a∧1=a dan a∨1=1; untuk 0 dan a diperoleh 0∧a=0 serta 0∨a=a. Setiap pasangan memiliki kedua batas tersebut, sehingga C₃ adalah kisi. Latihan: hitung 0∨1 dan a∧a. Kunci: 1 dan a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Chain lattice dibatasi pada • memakai min/max untuk tiap pair; • membuktikan bound properties; • memperoleh lattice. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A; Pemakai: B33-03C; Keterkaitan: Pada B33-03C (Divisor lattice), pembaca perlu memakai gcd sebagai greatest divisor, lcm sebagai least multiple; bekal dari B33-03B ialah memakai min/max untuk tiap pair. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Divisor lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Divisor lattice: contoh Pada divisors12,4∨6=12,4∧6=2 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai gcd sebagai greatest divisor, lcm sebagai least multiple; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai gcd sebagai greatest divisor, lcm sebagai least multiple dan membatasi divisors N pada unit Divisor lattice.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai gcd sebagai greatest divisor, lcm sebagai least multiple; • membatasi divisors N; • memastikan ketertutupan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Divisor lattice: memakai gcd sebagai greatest divisor, lcm sebagai least multiple. Notasi lokal: Positive divisors N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gcd(a,b) divides keduanya dan setiap common divisor divides gcd. Contoh kerja: Pada divisors12,4∨6=12,4∧6=2. 2) Lcm(a,b) multiple keduanya dan divides setiap common multiple;karena a,b∣N,lcm juga∣N,sehingga ketertutupan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada divisors12, 4∨6=12, 4∧6=2. Divisors12 memberi 4∧6=2, 4∨6=12 melalui gcd/lcm. Dua distinct lines di Q² memberi meet0, join plane; plain gabungan belum subspace. Kedua examples memakai universal bounds dengan operations berbeda. Penyelesaian: Gcd(a,b) divides keduanya dan setiap common divisor divides gcd. Pemeriksaan: Lcm(a,b) multiple keduanya dan divides setiap common multiple;karena a,b∣N,lcm juga∣N,sehingga ketertutupan. Latihan: memastikan ketertutupan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Divisor lattice: • memakai gcd sebagai greatest divisor, lcm sebagai least multiple; • membatasi divisors N; • memastikan ketertutupan. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A, B33-03B; Pemakai: B33-22A; Keterkaitan: Pada B33-22A (Dossier divisor12), pembaca perlu bangun relation relasi habis-bagi; bekal dari B33-03C ialah memakai gcd sebagai greatest divisor, lcm sebagai least multiple. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Subspace lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Subspace lattice: Dua distinct lines di k² join seluruh plane. Gunakan ilustrasi tersebut untuk irisan greatest lower; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat irisan greatest lower dan sum least upper pada unit Subspace lattice.</p>

  <h4>Poin bahasan</h4>
  <p>• irisan greatest lower; • sum least upper; • span gabungan bukan gabungan; • menyebut ambient vector space</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Subspace lattice: irisan greatest lower. Notasi lokal: Subspaces U, W≤V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Irisan memuat setiap common lower subspace dan contained U,W. Contoh kerja: irisan greatest lower; sum least upper; span gabungan bukan gabungan; menyebut ambient vector space. 2) Sum U+W contained setiap common upper subspace dan contains U,W,sehingga join,bukan plain gabungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam V=ℚ², tetapkan U=span{(1,0)} dan W=span{(0,1)}. Irisannya hanya {(0,0)}, sehingga U∧W={0}; jumlah U+W=ℚ², sehingga U∨W=ℚ². Gabungan himpunan U∪W bukan subruang karena (1,0)+(0,1)=(1,1) tidak berada di U maupun W. Latihan: tentukan temu dan gabung dua garis yang sama. Kunci: keduanya adalah garis itu sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Subspace lattice: Dua distinct lines di k² join seluruh plane. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A; Pemakai: B33-13C; Keterkaitan: Pada B33-13C (Modularity subspaces), pembaca perlu ambil u∈(A+B)∩C, u=a+b, A⊆C; bekal dari B33-03D ialah irisan greatest lower. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Powerset sebagai contoh order</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Powerset sebagai contoh order: contoh Fokus bound semantics,bukan operasi proposisi memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil inclusion; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil inclusion dan meet irisan dan join gabungan pada unit Powerset sebagai contoh order.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil inclusion; • meet irisan dan join gabungan; • merujuk Boolean structure32 tanpa reproof complement</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Powerset sebagai contoh order: mengambil inclusion. Notasi lokal: Subsets A, B⊆X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Membership memberi A∩B greatest common subset. Contoh kerja: Fokus bound semantics,bukan operasi proposisi. 2) Membership memberi A∪B least common superset;struktur Boolean lanjut tetap Buku32.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), urutan inklusi memberi {1}∧{2}=∅ dan {1}∨{2}={1,2}. Untuk pasangan {1} dan {1,2}, temu {1} dan gabung {1,2}. Operasi ini adalah irisan dan gabungan himpunan. Latihan: tentukan temu {2} dan {1,2}. Kunci: {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Powerset sebagai contoh order: • mengambil inclusion; • meet irisan dan join gabungan; • merujuk Boolean structure32 tanpa reproof complement. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02C, B33-03A; Pemakai: B33-18B; Keterkaitan: Pada B33-18B (Powerset complete), pembaca perlu gabungan arbitrary family least upper; bekal dari B33-03E ialah mengambil inclusion. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Laws lattice dan reconstruction</h2></summary>
  <p><strong>Catatan:</strong> Operasi algebraic dan order menentukan satu sama lain. Definisi Bab: ∧, ∨ commutative, associative, idempotent dan absorption; a≤b iff a∧b=a. Batas Bab: Tidak mensyaratkan distributivity untuk seluruh lattice.</p>

  <details>
  <summary><h3>A. Commutative dan idempotent</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Commutative dan idempotent: contoh a∨a=a selalu memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai uniqueness bounds pada unordered pair dan singleton; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai uniqueness bounds pada unordered pair dan singleton dan mendapat dua laws pada unit Commutative dan idempotent.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai uniqueness bounds pada unordered pair dan singleton; • mendapat dua laws; • tidak memakai arithmetic analogy</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi ∧ dan ∨ komutatif, asosiatif, idempoten, serta memenuhi absorpsi; urutan dipulihkan melalui a≤b jika dan hanya jika a∧b=a. Pertanyaan yang dijawab pada unit Commutative dan idempotent: memakai uniqueness bounds pada unordered pair dan singleton. Notasi lokal: GLB(a, b) dan LUB(a, b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pair unordered mempunyai set bounds sama saat input ditukar,sehingga commutative oleh uniqueness. Contoh kerja: a∨a=a selalu. 2) Singleton pair(a,a) punya greatest lower dan least upper sama a,sehingga idempotent.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a∨a=a selalu. Untuk divisors12, a=2, b=3, c=4, hitung(a∨b)∨c=lcm(6, 4)=12 dan a∨(b∨c)=lcm(2, 12)=12. Absorption2∨(2∧3)=lcm(2, 1)=2, menguji identities tanpa arithmetic addition analogy. Penyelesaian: Pair unordered mempunyai set bounds sama saat input ditukar,sehingga commutative oleh uniqueness. Pemeriksaan: Singleton pair(a,a) punya greatest lower dan least upper sama a,sehingga idempotent. Latihan: tidak memakai arithmetic analogy.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-04B, B33-04C, B33-04D, B33-04E; Keterkaitan: Pada B33-04B (Associative bounds), pembaca perlu kedua grouping join mempunyai batas-batas atas sama triple; bekal dari B33-04A ialah memakai uniqueness bounds pada unordered pair dan singleton. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Associative bounds</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Associative bounds: (a∨b)∨c=a∨(b∨c). Gunakan ilustrasi tersebut untuk kedua grouping join mempunyai batas-batas atas sama triple; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat kedua grouping join mempunyai batas-batas atas sama triple dan uniqueness memberi equality pada unit Associative bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• kedua grouping join mempunyai batas-batas atas sama triple; • uniqueness memberi equality; • dual meet</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Associative bounds: kedua grouping join mempunyai batas-batas atas sama triple. Notasi lokal: (a∨b)∨c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Batas atas grouping iff batas atas a,b,c. Contoh kerja: kedua grouping join mempunyai batas-batas atas sama triple; uniqueness memberi equality; dual meet. 2) a∨(b∨c) punya same upper-bound set dan least property,sehingga equality;reverse order memberi meet associativity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, hitung (0∨a)∨1=a∨1=1 dan 0∨(a∨1)=0∨1=1. Kedua pengelompokan mempunyai batas atas terkecil yang sama, yaitu 1. Secara umum, kedua ekspresi merupakan batas atas terkecil dari {x,y,z}, sehingga sama oleh keunikan. Latihan: hitung (1∧a)∧0 dan 1∧(a∧0). Kunci: keduanya 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Associative bounds: (a∨b)∨c=a∨(b∨c). Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A; Pemakai: B33-04C, B33-04D, B33-04E; Keterkaitan: Pada B33-04C (Absorption dari inequality), pembaca perlu a∧b≤a; bekal dari B33-04B ialah kedua grouping join mempunyai batas-batas atas sama triple. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Absorption dari inequality</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Absorption dari inequality: a∨(a∧b)=a. Gunakan ilustrasi tersebut untuk a∧b≤a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat a∧b≤a dan join dengan a menghasilkan a pada unit Absorption dari inequality.</p>

  <h4>Poin bahasan</h4>
  <p>• a∧b≤a; • join dengan a menghasilkan a; • dual untuk meet</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Absorption dari inequality: a∧b≤a. Notasi lokal: a∧b≤a≤a∨b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a batas bawah terbesar dirinya dengan a∨b,sehingga a∧(a∨b)=a. Contoh kerja: a∧b≤a; join dengan a menghasilkan a; dual untuk meet. 2) a batas atas terkecil dirinya dengan a∧b,sehingga a∨(a∧b)=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, 2∧3=gcd(2,3)=1. Maka 2∨(2∧3)=lcm(2,1)=2, sesuai hukum penyerapan. Secara dual, 2∧(2∨3)=gcd(2,6)=2. Latihan: hitung 4∨(4∧6) dan 4∧(4∨6). Kunci: keduanya 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Absorption dari inequality: a∨(a∧b)=a.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A, B33-04B; Pemakai: B33-04D, B33-04E; Keterkaitan: Pada B33-04D (Order dari algebra laws), pembaca perlu membuktikan refleksif, antisimetris, transitif relation a∧b=a; bekal dari B33-04C ialah a∧b≤a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Order dari algebra laws</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Order dari algebra laws: contoh Lengkapi greatest-lower proof yang source jadikan exercise memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membuktikan refleksif, antisimetris, transitif relation a∧b=a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan refleksif, antisimetris, transitif relation a∧b=a dan memakai absorption untuk join criterion pada unit Order dari algebra laws.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan refleksif, antisimetris, transitif relation a∧b=a; • memakai absorption untuk join criterion; • memulihkan bounds</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Order dari algebra laws: membuktikan refleksif, antisimetris, transitif relation a∧b=a. Notasi lokal: a≤b iff a∧b=a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Idempotence,commutativity,associativity membuktikan refleksif,antisimetris,transitif relation. Contoh kerja: Lengkapi greatest-lower proof yang source jadikan exercise. 2) Absorption memberi equivalent join criterion;setiap x≤a,b satisfies x∧(a∧b)=x,sehingga operations recover bounds.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, definisikan x≤y jika x∧y=x. Refleksivitas mengikuti x∧x=x. Jika x∧y=x dan y∧x=y, komutativitas memberi x=y. Jika x∧y=x dan y∧z=y, asosiativitas memberi x∧z=(x∧y)∧z=x∧(y∧z)=x∧y=x; jadi transitif. Latihan: apakah a≤1 menurut definisi? Kunci: ya, sebab a∧1=a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Order dari algebra laws dibatasi pada • membuktikan refleksif, antisimetris, transitif relation a∧b=a; • memakai absorption untuk join criterion; • memulihkan bounds. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01E, B33-04A, B33-04B, B33-04C; Pemakai: B33-04E; Keterkaitan: Pada B33-04E (Monotonicity lattice), pembaca perlu a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; bekal dari B33-04D ialah membuktikan refleksif, antisimetris, transitif relation a∧b=a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Monotonicity lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Monotonicity lattice: Monotone map tidak otomatis lattice hom. Gunakan ilustrasi tersebut untuk a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan monotonicity operasi lattice dari preservation operasi oleh peta antar lattice.</p>

  <h4>Poin bahasan</h4>
  <p>• a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; • memakai bounds; • membedakan equality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Monotonicity lattice: a≤b memberi a∧c≤b∧c dan a∨c≤b∨c. Notasi lokal: a≤b, c fixed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧c batas bawah b,c,maka a∧c≤b∧c. Contoh kerja: a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; memakai bounds; membedakan equality. 2) b∨c batas atas a,c,maka a∨c≤b∨c;inequalities tidak harus equalities.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada powerset dua titik, peta monoton f ke chain2 dengan f(∅)=f({p})=f({q})=0, f({p, q})=1 gagal menjaga join dua singletons. Latihan: Buktikan monotonicity temu x↦x∧c pada lattice umum dan tentukan apakah peta itu selalu menjaga join.</p>

  <h4>Batas Cakupan</h4>
  <p>L arbitrary lattice; distributivitas tidak diasumsikan untuk peta x↦x∧c yang diuji. Batas khusus Monotonicity lattice: Monotone map tidak otomatis lattice hom.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A, B33-04B, B33-04C, B33-04D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-04E tentang a≤b memberi a∧c≤b∧c dan a∨c≤b∨c, subbab berikut B33-05A (Poset dual) mengerjakan memeriksa axioms reversed order; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Duality dan order reversal</h2></summary>
  <p><strong>Catatan:</strong> Dual theorem menukar greatest dan least secara sistematis. Definisi Bab: Lop memakai≥; meet_Lop=join_L dan sebaliknya. Batas Bab: Anti-isomorphism tidak sama monotone isomorphism.</p>

  <details>
  <summary><h3>A. Poset dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Poset dual: contoh Least L menjadi greatest Lop memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa axioms reversed order; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi poset dual dan memeriksa perubahan peran minimal, maksimal, least, dan greatest.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa axioms reversed order; • membalik diagram; • maximal menjadi minimal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi dual Lᵒᵖ memakai urutan terbalik; temu pada Lᵒᵖ adalah gabung pada L dan sebaliknya. Pertanyaan yang dijawab pada unit Poset dual: memeriksa axioms reversed order. Notasi lokal: P^op relation x≤op y iff y≤P x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reverse refleksif pair,antisimetri pair,dan transitif triple untuk mendapat aksioma yang sama. Contoh kerja: Least L menjadi greatest Lop. 2) Unsur maximal P menjadi minimal P^op;himpunan pembawa tidak berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam poset pembagi 18, relasi 3≤9 dibalik menjadi 9≤op3 sehingga elemen least 1 berubah menjadi greatest pada dual. Latihan: Tentukan semua elemen minimal poset dual pembagi 18 dan cocokkan dengan elemen maksimal poset asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Poset awal harus ditetapkan; angka contoh diurutkan relasi habis-bagi, bukan order numerik biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-05B, B33-05C, B33-05D, B33-05E; Keterkaitan: Pada B33-05B (Lattice dual), pembaca perlu menunjukkan bounds dual memberi operasi tertukar; bekal dari B33-05A ialah memeriksa axioms reversed order. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Lattice dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Lattice dual: contoh Divisors12 dual via d↦12/d sebagai anti-isomorphism memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan bounds dual memberi operasi tertukar; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan operasi lattice dual dari pertukaran batas atas dan batas bawah.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan bounds dual memberi operasi tertukar; • menurunkan dual laws; • mempertahankan himpunan pembawa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Lattice dual: menunjukkan bounds dual memberi operasi tertukar. Notasi lokal: L^op bounds.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Common lowers di opposite ialah common uppers original. Contoh kerja: Divisors12 dual via d↦12/d sebagai anti-isomorphism. 2) Jadi meet_op=join_L dan join_op=meet_L;d↦12/d reverses relasi habis-bagi pada divisors12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pembagi 18, join 2 dan 3 adalah 6 sehingga meet_op(2, 3)=6, sedangkan join_op(2, 3)=1 dari gcd asal. Latihan: Hitung temu dan join dual untuk pasangan 6, 9, kemudian uji hukum absorpsi pada dual.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice; rumus berlaku untuk operasi binary dan tidak mengasumsikan completeness.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A; Pemakai: B33-05C, B33-05D, B33-05E; Keterkaitan: Pada B33-05C (Proof dual yang sah), pembaca perlu menukar inequalities, meet/join, upper/lower; bekal dari B33-05B ialah menunjukkan bounds dual memberi operasi tertukar. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Proof dual yang sah</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Proof dual yang sah: contoh Dual arbitrary meet ketertutupan menjadi arbitrary join ketertutupan pada interior operators memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menukar inequalities, meet/join, upper/lower; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip dualitas pada seluruh rangkaian argumen beserta quantifier dan hipotesisnya.</p>

  <h4>Poin bahasan</h4>
  <p>• menukar inequalities, meet/join, upper/lower; • menjaga quantifiers; • menghasilkan theorem dual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Proof dual yang sah: menukar inequalities, meet/join, upper/lower. Notasi lokal: Dual transformation proof.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Replace setiap≤ dengan≥,∧ dengan∨,dan lower/greatest dengan upper/least. Contoh kerja: Dual arbitrary meet ketertutupan menjadi arbitrary join ketertutupan pada interior operators. 2) Quantifiers dan domains tetap;apply theorem di opposite lattice untuk membuktikan dual statement.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukti a≤a∨b berubah pada order dual menjadi a≥a∧b, yakni sifat batas bawah yang sesuai untuk temu. Latihan: Dualkan bukti bahwa join tiga elemen asosiatif, dengan menyebut setiap pertukaran upper bound menjadi lower bound.</p>

  <h4>Batas Cakupan</h4>
  <p>Setiap lemma yang digunakan juga harus didualkan; hipotesis tambahan seperti kelengkapan tetap harus dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B; Pemakai: B33-05E; Keterkaitan: Pada B33-05E (Counterexample transfer dual), pembaca perlu membalik poset tanpa join menjadi tanpa meet; bekal dari B33-05C ialah menukar inequalities, meet/join, upper/lower. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Self-dual contoh</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Self-dual contoh: contoh Bukan semua lattice self-dual memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memberi explicit anti-isomorphism pada powerset via complement; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan anti-isomorfisme eksplisit pada powerset tanpa menyimpulkan semua lattice self-dual.</p>

  <h4>Poin bahasan</h4>
  <p>• memberi explicit anti-isomorphism pada powerset via complement; • menyatakan map di antara orders; • tidak mengulang equivalence Boolean32</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Self-dual contoh: memberi explicit anti-isomorphism pada powerset via complement. Notasi lokal: C:P(X)→P(X), C(A)=X\A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inclusion A⊆B iff C(B)⊆C(A). Contoh kerja: Bukan semua lattice self-dual. 2) Double complement memberi bijection invers dirinya,sehingga explicit order anti-isomorphism;tidak menyatakan setiap lattice self-dual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({u, v, w}), peta A↦{u, v, w}\A adalah involusi dan mengirim {u}⊆{u, v} ke {w}⊆{v, w}. Latihan: Verifikasi bahwa complement mengirim join dua himpunan menjadi temu kedua citra, lalu tulis inverse peta-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Universe powerset tetap selama complement dihitung; klaim hanya untuk contoh self-dual ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-05D tentang memberi explicit anti-isomorphism pada powerset via complement, subbab berikut B33-05E (Counterexample transfer dual) mengerjakan membalik poset tanpa join menjadi tanpa meet; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Counterexample transfer dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Counterexample transfer dual: contoh Poset a,b&lt;c,d tidak punya join(a,b) dan meet(c,d) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membalik poset tanpa join menjadi tanpa meet; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan counterexample ketiadaan join menjadi counterexample ketiadaan temu dengan label elemen yang tetap.</p>

  <h4>Poin bahasan</h4>
  <p>• membalik poset tanpa join menjadi tanpa meet; • witness tetap dilabeli; • memisahkan dua failures</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Counterexample transfer dual: membalik poset tanpa join menjadi tanpa meet. Notasi lokal: P={a, b&lt;c, d}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Original pair a,b tanpa join karena tak sebanding minimal uppers c,d. Contoh kerja: Poset a,b&lt;c,d tidak punya join(a,b) dan meet(c,d); uji relasi P={a, b&lt;c, d} dan catat asumsi yang dipakai. 2) Reverse order membuat a,b tanpa meet;labels sama tetapi arah relation reversed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset empat elemen p, q&lt;r, s, pasangan p, q tidak mempunyai join; pada dual pasangan yang sama tidak mempunyai temu karena dua lower bounds incomparable. Latihan: Jelaskan kegagalan temu(r, s) pada poset asal dan tunjukkan kegagalan join(r, s) yang bersesuaian di dual.</p>

  <h4>Batas Cakupan</h4>
  <p>Keempat titik hanya mempunyai relasi p, q&lt;r, s beserta refleksivitas dan transitivitas; tidak ada relasi r≤s.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B, B33-05C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-05E tentang membalik poset tanpa join menjadi tanpa meet, subbab berikut B33-06A (Closure sublattice) mengerjakan menguji inherited operasi semua pairs; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Sublattice dan interval</h2></summary>
  <p><strong>Catatan:</strong> Subposet yang lattice secara internal belum tentu sublattice. Definisi Bab: S sublattice bila tertutup inherited∧, ∨; interval[a, b]={x:a≤x≤b}. Batas Bab: BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.</p>

  <details>
  <summary><h3>A. Closure sublattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Closure sublattice: contoh {1,2,6,12} tertutup gcd/lcm di divisors12 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji inherited operasi semua pairs; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gcd/lcm semua six unordered distinct pairs dan memeriksa alasannya pada “Ketertutupan sublattice”.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji inherited operasi semua pairs; • restriction memenuhi laws; • membedakan order-only condition</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subkisi S tertutup terhadap operasi temu dan gabung warisan; interval [a,b]={x:a≤x≤b} memakai operasi yang sama. Pertanyaan yang dijawab pada unit Closure sublattice: menguji inherited operasi semua pairs. Notasi lokal: S={1, 2, 6, 12} divisors12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compute gcd/lcm semua six unordered distinct pairs. Contoh kerja: {1,2,6,12} tertutup gcd/lcm di divisors12; uji relasi S={1, 2, 6, 12} dan catat asumsi yang dipakai. 2) Semua results di S,sehingga inherited operations closed dan identities lattice restricted.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi pembagi 12, ambil S={1,2,6,12}. Untuk pasangan 2,6 diperoleh temu 2 dan gabung 6; untuk 2,12 diperoleh 2 dan 12; untuk 6,12 diperoleh 6 dan 12. Pasangan dengan 1 juga menghasilkan salah satu anggota S. Jadi S tertutup terhadap gcd dan lcm dan merupakan subkisi. Latihan: apakah {1,2,4,12} tertutup? Kunci: ya, gcd dan lcm setiap pasangan tetap di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-06B, B33-06C, B33-06D, B33-06E; Keterkaitan: Pada B33-06B (Internal lattice bukan sublattice), pembaca perlu mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; bekal dari B33-06A ialah menguji inherited operasi semua pairs. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Internal lattice bukan sublattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Internal lattice bukan sublattice: contoh Internal diamond4 masih lattice dengan induced order memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2} dan internal join1 berbeda inherited{1, 2} pada unit Internal lattice bukan sublattice.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; • internal join1 berbeda inherited{1, 2}; • menolak sublattice</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Internal lattice bukan sublattice: mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}. Notasi lokal: S={∅, {1}, {2}, {1, 2, 3}}⊆P({1, 2, 3}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Internal join singleton1,singleton2 ialah top{1,2,3}. Contoh kerja: Internal diamond4 masih lattice dengan induced order. 2) Ambient join{1,2} tidak di S,sehingga induced-poset lattice bukan sublattice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), ambil S={∅,{1},{2},{1,2,3}}. Dengan urutan inklusi, S adalah diamond dan merupakan kisi internal: temu {1} dan {2} ialah ∅, sedangkan gabung internalnya ialah {1,2,3}. Namun gabung warisan di kisi induk adalah {1,2}, yang tidak berada di S. Karena operasi gabung tidak diwarisi, S bukan subkisi. Latihan: sebutkan temu warisan {1} dan {2}. Kunci: ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Internal lattice bukan sublattice dibatasi pada • mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; • internal join1 berbeda inherited{1, 2}; • menolak sublattice. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A; Pemakai: B33-06E; Keterkaitan: Pada B33-06E (Union sublattice dapat gagal), pembaca perlu memilih dua sublattices dengan cross join di luar gabungan; bekal dari B33-06B ialah mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Interval tertutup</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Interval tertutup: [2,12] pada divisors12 berisi2,4,6,12. Gunakan ilustrasi tersebut untuk untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b dan memperoleh interval sublattice pada unit Interval tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b; • memperoleh interval sublattice; • bottom a, top b</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Interval tertutup: untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b. Notasi lokal: [a, b] interval L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk x,y interval,a batas bawah pair memberi a≤x∧y,dan x∧y≤b. Contoh kerja: untuk x,y∈[a,b],bounds a≤x∧y dan x∨y≤b; memperoleh interval sublattice; bottom a,top b; uji relasi y∈[a, b] dan catat asumsi yang dipakai. 2) b batas atas pair memberi x∨y≤b,dan a≤x∨y,sehingga interval closed,bottom a/top b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, interval [2,12]={2,4,6,12}. Untuk 4 dan 6, temu gcd=2 dan gabung lcm=12; keduanya masih berada dalam interval. Secara umum, jika 2≤x,y≤12, maka 2≤gcd(x,y) dan lcm(x,y)≤12. Jadi interval tertutup terhadap kedua operasi. Latihan: tentukan temu dan gabung 4,12. Kunci: 4 dan 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Interval tertutup: [2,12] pada divisors12 berisi2,4,6,12. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A; Pemakai: B33-06D; Keterkaitan: Pada B33-06D (Intersection sublattices), pembaca perlu ketertutupan terjaga irisan nonempty; bekal dari B33-06C ialah untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Intersection sublattices</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Intersection sublattices: Empty irisan of containing family ditafsir L. Gunakan ilustrasi tersebut untuk ketertutupan terjaga irisan nonempty; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat ketertutupan terjaga irisan nonempty dan memakai generated sublattice irisan semua containing A pada unit Intersection sublattices.</p>

  <h4>Poin bahasan</h4>
  <p>• ketertutupan terjaga irisan nonempty; • memakai generated sublattice irisan semua containing A; • L kandidat</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Intersection sublattices: ketertutupan terjaga irisan nonempty. Notasi lokal: Family Si sublattices containing A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x,y di irisan membuat operations berada setiap Si,sehingga closed. Contoh kerja: ketertutupan terjaga irisan nonempty; memakai generated sublattice irisan semua containing A; L kandidat. 2) Irisan candidates containing A ialah sublattice minimum;L candidate memastikan family tidak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, S₁={0,a,1} dan S₂={0,b,1} masing-masing subkisi rantai. Irisannya {0,1}, yang tetap tertutup terhadap temu dan gabung. Secara umum, jika x,y berada di setiap Sᵢ, maka x∧y dan x∨y juga berada di setiap Sᵢ; keduanya berada di irisan. Latihan: tentukan S₁∩S₂. Kunci: {0,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>L lattice tak kosong; A⊆L tak kosong dan setiap Si adalah sublattice yang memuat A. Irisan keluarga indeks kosong ditafsirkan sebagai L. Batas khusus Intersection sublattices: Empty irisan of containing family ditafsir L. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A, B33-06C; Pemakai: B33-06E; Keterkaitan: Pada B33-06E (Union sublattice dapat gagal), pembaca perlu memilih dua sublattices dengan cross join di luar gabungan; bekal dari B33-06D ialah ketertutupan terjaga irisan nonempty. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Union sublattice dapat gagal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Union sublattice dapat gagal: contoh Di P({1,2}),{∅,{1}} dan{∅,{2}} gabungan tidak closed join memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih dua sublattices dengan cross join di luar gabungan; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih dua sublattices dengan cross join di luar gabungan dan menulis pair witness pada unit Union sublattice dapat gagal.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih dua sublattices dengan cross join di luar gabungan; • menulis pair witness; • membedakan chain gabungan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Union sublattice dapat gagal: memilih dua sublattices dengan cross join di luar gabungan. Notasi lokal: S={∅, {1}}, T={∅, {2}} di P({1, 2}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masing-masing chain closed inherited∩,∪. Contoh kerja: Di P({1,2}),{∅,{1}} dan{∅,{2}} gabungan tidak closed join; uji relasi S={∅, {1}} dan catat asumsi yang dipakai. 2) Cross join{1}∨{2}={1,2} tidak di gabungan,sehingga gabungan gagal sublattice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), S₁={∅,{1},{1,2,3}} dan S₂={∅,{2},{1,2,3}} adalah subkisi rantai. Gabung keduanya memuat {1} dan {2}, tetapi gabung warisannya {1,2} tidak berada dalam S₁∪S₂. Jadi gabungan dua subkisi tidak harus menjadi subkisi. Latihan: apakah irisan S₁∩S₂ subkisi? Kunci: ya, {∅,{1,2,3}} tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Union sublattice dapat gagal: • memilih dua sublattices dengan cross join di luar gabungan; • menulis pair witness; • membedakan chain gabungan. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A, B33-06B, B33-06D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-06E tentang memilih dua sublattices dengan cross join di luar gabungan, subbab berikut B33-07A (Product bounds) mengerjakan memeriksa componentwise meet/join memenuhi universal bounds; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Product dan lattice maps</h2></summary>
  <p><strong>Catatan:</strong> Product order menghasilkan operasi coordinatewise. Definisi Bab: L×M order per coordinate; f lattice hom bila menjaga binary∧, ∨. Batas Bab: Preserving0, 1 tambahan untuk bounded hom, bukan otomatis.</p>

  <details>
  <summary><h3>A. Product bounds</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Product bounds: contoh Chain2×chain3 punya6 unsur memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa componentwise meet/join memenuhi universal bounds; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa componentwise meet/join memenuhi universal bounds dan memperoleh lattice pada unit Product bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa componentwise meet/join memenuhi universal bounds; • memperoleh lattice; • menghitung ukuran berhingga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk L×M diurutkan per koordinat; homomorfisme kisi mempertahankan operasi biner ∧ dan ∨. Pertanyaan yang dijawab pada unit Product bounds: memeriksa componentwise meet/join memenuhi universal bounds. Notasi lokal: L×M coordinate order.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) (a∧b,c∧d) batas bawah terbesar pairs karena properties tiap coordinate. Contoh kerja: Chain2×chain3 punya6 unsur. 2) Join coordinatewise dual;berhingga himpunan pembawa size∣L∣∣M∣.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chain2×chain3 punya6 unsur. Chain2×chain3 mempunyai six pairs. Meet(1, 1), (0, 2)=(0, 1), join=(1, 2). Projection pertama preserves operations tetapi fiber0 size3, sehingga bukan embedding; diagonal map chain3→chain3² injective hom. Penyelesaian: (a∧b,c∧d) batas bawah terbesar pairs karena properties tiap coordinate. Pemeriksaan: Join coordinatewise dual;berhingga himpunan pembawa size∣L∣∣M∣. Latihan: menghitung ukuran berhingga.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-07B, B33-07C, B33-07D, B33-07E; Keterkaitan: Pada B33-07B (Projection hom), pembaca perlu menunjukkan πL, πM menjaga operasi; bekal dari B33-07A ialah memeriksa componentwise meet/join memenuhi universal bounds. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Projection hom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Projection hom: contoh Projection product berbeda dari order embedding memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan πL, πM menjaga operasi; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan projection ke coordinate meet/join dan dapat operations images dan memeriksa alasannya pada “Projection hom”.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan πL, πM menjaga operasi; • projection onto; • menentukan fibers</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Projection hom: menunjukkan πL, πM menjaga operasi. Notasi lokal: πL:L×M→L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Apply projection ke coordinate meet/join dan dapat operations images. Contoh kerja: Projection product berbeda dari order embedding. 2) Setiap a punya preimage(a,m0),sehingga onto;fiber a ialah{a}×M,bukan singleton umumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₃, ambil (0,a) dan (1,0). Temunya (min(0,1),min(a,0))=(0,0), sedangkan gabungnya (max(0,1),max(a,0))=(1,a). Operasi produk dihitung pada setiap koordinat. Latihan: hitung (0,1)∨(1,a). Kunci: (1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Projection hom dibatasi pada • menunjukkan πL, πM menjaga operasi; • projection onto; • menentukan fibers. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A; Pemakai: B33-07C, B33-07E; Keterkaitan: Pada B33-07C (Diagonal embedding), pembaca perlu mengirim x↦(x, x); bekal dari B33-07B ialah menunjukkan πL, πM menjaga operasi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Diagonal embedding</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Diagonal embedding: contoh Pada L×L,bukan semua pair di diagonal memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengirim x↦(x, x); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengirim x↦(x, x) dan menjaga meet/join dan merefleksi order pada unit Diagonal embedding.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim x↦(x, x); • menjaga meet/join dan merefleksi order; • mengidentifikasi diagonal sublattice</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Diagonal embedding: mengirim x↦(x, x). Notasi lokal: Δ:L→L×L, x↦(x, x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Δ(a∧b)=Δa∧Δb,join serupa. Contoh kerja: Pada L×L,bukan semua pair di diagonal; uji relasi x↦(x, x) dan catat asumsi yang dipakai. 2) Δa≤Δb iff a≤b,sehingga injective order-reflecting hom dan image diagonal sublattice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C₃={0<a<1}, definisikan δ(x)=(x,x) pada C₃×C₃. Maka δ(a∨1)=δ(1)=(1,1)=δ(a)∨δ(1), dan δ(a∧1)=δ(a)=(a,a)=δ(a)∧δ(1). Jika δ(x)≤δ(y), maka x≤y pada setiap koordinat. Jadi δ injektif, mempertahankan operasi, dan citranya diagonal {(0,0),(a,a),(1,1)} adalah subkisi. Latihan: hitung δ(0). Kunci: (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Diagonal embedding: • mengirim x↦(x, x); • menjaga meet/join dan merefleksi order; • mengidentifikasi diagonal sublattice. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Lattice embedding), pembaca perlu hom injective merefleksi order dari meet equality; bekal dari B33-07C ialah mengirim x↦(x, x). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Map monotone belum hom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Map monotone belum hom: contoh Dari diamond4 ke chain2,kirim0,a,b ke0 dan 1 ke1; join(a,b) tidak preserved memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai bounds hanya memberi f(a∧b)≤fa∧fb; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai bounds hanya memberi f(a∧b)≤fa∧fb dan mencari strict case pada unit Map monotone belum hom.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari strict case; • membedakan preservation</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Map monotone belum hom: memakai bounds hanya memberi f(a∧b)≤fa∧fb. Notasi lokal: f:diamond4→chain2, f0=fa=fb=0, f1=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebanding pairs memiliki monotone images,sehingga f monotone. Contoh kerja: Dari diamond4 ke chain2,kirim0,a,b ke0 dan 1 ke1; join(a,b) tidak preserved. 2) f(a∨b)=1 tetapi fa∨fb=0,menolak hom;bound inequalities saja belum equalities.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari diamond4 ke chain2, kirim0, a, b ke0 dan 1 ke1; join(a, b) tidak preserved. Penyelesaian: Sebanding pairs memiliki monotone images,sehingga f monotone. Pemeriksaan: f(a∨b)=1 tetapi fa∨fb=0,menolak hom;bound inequalities saja belum equalities. Latihan: membedakan preservation. Latihan terhitung: pada contoh yang sama f(a∧b)=f(0)=0 dan fa∧fb=0, jadi meet kebetulan terpelihara sedangkan join yang gagal (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Map monotone belum hom dibatasi pada • memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari strict case; • membedakan preservation. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Lattice embedding), pembaca perlu hom injective merefleksi order dari meet equality; bekal dari B33-07D ialah memakai bounds hanya memberi f(a∧b)≤fa∧fb. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Lattice embedding</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Lattice embedding: Subspace inclusion ambient diperiksa apakah sum/irisan preserved. Gunakan ilustrasi tersebut untuk hom injective merefleksi order dari meet equality; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat hom injective merefleksi order dari meet equality dan image sublattice pada unit Lattice embedding.</p>

  <h4>Poin bahasan</h4>
  <p>• hom injective merefleksi order dari meet equality; • image sublattice; • memberi criterion</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Lattice embedding: hom injective merefleksi order dari meet equality. Notasi lokal: f injective lattice hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) fa≤fb memberi f(a∧b)=fa∧fb=fa. Contoh kerja: hom injective merefleksi order dari meet equality; image sublattice; memberi criterion. 2) Injectivity memaksa a∧b=a,sehingga a≤b;image closed operations,maka embedding.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemetaan δ:C₃→C₃×C₃, δ(x)=(x,x), injektif dan mempertahankan temu serta gabung. Jika δ(x)≤δ(y), maka (x,x)≤(y,y), sehingga x≤y; jadi δ juga merefleksikan urutan. Citra δ adalah diagonal dan tertutup terhadap operasi koordinat. Latihan: jika δ(x)=δ(y), apa kesimpulannya? Kunci: x=y karena δ injektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Lattice embedding: Subspace inclusion ambient diperiksa apakah sum/irisan preserved. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B, B33-07C, B33-07D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-07E tentang hom injective merefleksi order dari meet equality, subbab berikut B33-08A (Kernel pair equivalence) mengerjakan equality image refleksif, symmetric, transitif; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Homomorphism, quotient target dan kernels</h2></summary>
  <p><strong>Catatan:</strong> Kernel pair adalah congruence, berbeda dari kernel0 Boolean. Definisi Bab: f:L→M lattice hom; kerpair={(a, b):fa=fb}; image sublattice. Batas Bab: Lattice umum tidak punya scalar subtraction atau zero kernel criterion.</p>

  <details>
  <summary><h3>A. Kernel pair equivalence</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Kernel pair equivalence: Projection chain2×chain2→chain2 identifies horizontal fibers. Gunakan ilustrasi tersebut untuk equality image refleksif, symmetric, transitif; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat equality image refleksif, symmetric, transitif dan compatibility karena f menjaga operations pada unit Kernel pair equivalence.</p>

  <h4>Poin bahasan</h4>
  <p>• equality image refleksif, symmetric, transitif; • compatibility karena f menjaga operations; • menyebut congruence</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme kisi f:L→M, pasangan kernel ialah {(a,b):f(a)=f(b)} dan citra f merupakan subkisi. Pertanyaan yang dijawab pada unit Kernel pair equivalence: equality image refleksif, symmetric, transitif. Notasi lokal: aθb iff fa=fb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equality images equivalence relation. Contoh kerja: equality image refleksif,symmetric,transitif; compatibility karena f menjaga operations; menyebut congruence. 2) If aθa′,bθb′,f(a∧b)=fa∧fb=fa′∧fb′ dan join serupa;θ congruence.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Projection chain2×chain2→chain2 identifies horizontal fibers. Chain3→chain2 dengan 0↦0, a↦1, 1↦1 preserves min/max dan zero kernel{0}, namun a dan 1 images sama. Kernel pair{{0}, {a, 1}} mencatat kegagalan injectivity, yang tidak terlihat dari zero kernel. Penyelesaian: Equality images equivalence relation. Pemeriksaan: If aθa′,bθb′,f(a∧b)=fa∧fb=fa′∧fb′ dan join serupa;θ congruence. Latihan: menyebut congruence.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan. Batas khusus Kernel pair equivalence: Projection chain2×chain2→chain2 identifies horizontal fibers. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-08B, B33-08C, B33-08D, B33-08E; Keterkaitan: Pada B33-08B (Image hom sublattice), pembaca perlu mengambil fa, fb; bekal dari B33-08A ialah equality image refleksif, symmetric, transitif. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Image hom sublattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Image hom sublattice: contoh Image mungkin tidak memuat bottom ambient bila hom bukan berbatas memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil fa, fb; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil fa, fb dan join image f(a∨b), meet image f(a∧b) pada unit Image hom sublattice.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil fa, fb; • join image f(a∨b), meet image f(a∧b); • menutup image</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Image hom sublattice: mengambil fa, fb. Notasi lokal: Im f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk u=fa,v=fb,u∧v=f(a∧b) dan u∨v=f(a∨b). Contoh kerja: Image mungkin tidak memuat bottom ambient bila hom bukan berbatas. 2) Kedua results dalam image,sehingga image sublattice dengan inherited order.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Definisikan f:C₃→C₂ dengan f(0)=0, f(a)=1, f(1)=1. Untuk pasangan a,1, f(a∨1)=f(1)=1=f(a)∨f(1), dan f(a∧1)=f(a)=1=f(a)∧f(1). Semua pasangan di rantai memenuhi pola min/maks yang sama, sehingga citra f={0,1} tertutup dan merupakan subkisi C₂. Latihan: tentukan f(0∨a). Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Image hom sublattice dibatasi pada • mengambil fa, fb; • join image f(a∨b), meet image f(a∧b); • menutup image. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A; Pemakai: B33-08C, B33-08D, B33-08E; Keterkaitan: Pada B33-08C (Bijective hom inverse), pembaca perlu memakai unique preimages; bekal dari B33-08B ialah mengambil fa, fb. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Bijective hom inverse</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Bijective hom inverse: contoh Bijective monotone saja belum cukup memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai unique preimages; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih a=f⁻¹u, b=f⁻¹v dan gunakan f(a∧b)=u∧v dan memeriksa alasannya pada “Bijective hom invers”.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai unique preimages; • preservation dibalik; • memperoleh lattice iso</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Bijective hom inverse: memakai unique preimages. Notasi lokal: f bijective lattice hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih a=f⁻¹u,b=f⁻¹v dan gunakan f(a∧b)=u∧v. Contoh kerja: Bijective monotone saja belum cukup. 2) Invers memberi f⁻¹(u∧v)=a∧b,join serupa;invers hom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f:C₃→C₂ dengan f(0)=0, f(a)=1, f(1)=1, f adalah homomorfisme kisi karena pada rantai f mempertahankan minimum dan maksimum. Citra f={0,1} merupakan subkisi C₂. Latihan: tentukan f(a∧0). Kunci: f(0)=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Bijective hom inverse: • memakai unique preimages; • preservation dibalik; • memperoleh lattice iso. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B; Pemakai: B33-08E; Keterkaitan: Pada B33-08E (Zero kernel tidak cukup), pembaca perlu dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1; bekal dari B33-08C ialah memakai unique preimages. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Constant map hom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Constant map hom: Ini membedakan lattice hom dan Boolean unital hom. Gunakan ilustrasi tersebut untuk constant c menjaga binary meet/join karena idempotence; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat constant c menjaga binary meet/join karena idempotence dan map monotone pada unit Constant map hom.</p>

  <h4>Poin bahasan</h4>
  <p>• constant c menjaga binary meet/join karena idempotence; • map monotone; • tidak berbatas pada tak trivial target</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Constant map hom: constant c menjaga binary meet/join karena idempotence. Notasi lokal: f(x)=c constant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(x∧y)=c=c∧c dan f(x∨y)=c=c∨c. Contoh kerja: constant c menjaga binary meet/join karena idempotence; map monotone; tidak berbatas pada tak trivial target. 2) Jadi binary hom meski f0=f1=c,tidak preserving two distinct target bounds.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sembarang kisi L dan M serta c∈M, tetapkan f(x)=c untuk semua x∈L. Maka f(x∧y)=c=c∧c=f(x)∧f(y), dan f(x∨y)=c=c∨c=f(x)∨f(y). Jadi f homomorfisme kisi. Namun jika homomorfisme harus mempertahankan 0 dan 1, syarat tambahan c=0_M=1_M diperlukan. Latihan: apakah peta konstan pada kisi dua unsur mempertahankan batas? Kunci: tidak, kecuali target satu unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Constant map hom: Ini membedakan lattice hom dan Boolean unital hom.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-08D tentang constant c menjaga binary meet/join karena idempotence, subbab berikut B33-08E (Zero kernel tidak cukup) mengerjakan dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Zero kernel tidak cukup</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Zero kernel tidak cukup: Criterion zero-kernel Boolean tidak berlaku untuk lattice hom umum. Gunakan ilustrasi tersebut untuk dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1 dan min/max terjaga dan kernel0={0} pada unit Zero kernel tidak cukup.</p>

  <h4>Poin bahasan</h4>
  <p>• dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1; • min/max terjaga dan kernel0={0}; • map tetap tidak injective</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Zero kernel tidak cukup: dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1. Notasi lokal: f:C3→C2, f0=0, fa=f1=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Monotone chain map preserves min/max,sehingga lattice hom. Contoh kerja: dari chain3{0 kurang dari a kurang dari 1} ke chain2,tetapkan f0=0,fa=f1=1; min/max terjaga dan kernel0={0}; map tetap tidak injective. 2) Zero kernel{0},tetapi fa=f1 dengan a≠1;criterion Boolean tidak berlaku di lattice umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1} dan C₂={0<1}, tetapkan f(0)=0, f(a)=1, f(1)=1. Karena kedua rantai memakai operasi min dan maks, f mempertahankan temu serta gabung. Pra-citra 0 adalah {0}, tetapi f(a)=f(1), sehingga f tidak injektif. Jadi inti nol tidak cukup menjamin injektivitas pada semua kisi. Latihan: tentukan f(a∧1). Kunci: f(a)=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Zero kernel tidak cukup: Criterion zero-kernel Boolean tidak berlaku untuk lattice hom umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B, B33-08C; Pemakai: B33-10C; Keterkaitan: Pada B33-10C (First isomorphism lattice), pembaca perlu mendefinisikan [a]↦fa; bekal dari B33-08E ialah dari chain3{0 kurang dari a kurang dari 1} ke chain2, tetapkan f0=0, fa=f1=1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Congruence sebagai relation compatible</h2></summary>
  <p><strong>Catatan:</strong> Equivalence relation harus compatible dengan kedua operasi. Definisi Bab: θ equivalence, aθa′ dan bθb′⇒(a∧b)θ(a′∧b′), (a∨b)θ(a′∨b′). Batas Bab: Convex classes perlu, tetapi tidak cukup sendiri untuk arbitrary lattice congruence.</p>

  <details>
  <summary><h3>A. Identity dan universal congruence</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Identity dan universal congruence: contoh  memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa dua extreme relations; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa dua extreme relations dan mencatat quotient L dan singleton pada unit Identity dan universal congruence.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa dua extreme relations; • mencatat quotient L dan singleton; • tidak menganggap singleton dilarang untuk lattice</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi θ adalah relasi ekuivalensi yang kompatibel dengan ∧ dan ∨: jika aθa′ dan bθb′, hasil operasi terkait juga ekuivalen. Pertanyaan yang dijawab pada unit Identity dan universal congruence: memeriksa dua extreme relations. Notasi lokal: ΔL identity, ∇L universal relations.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equal pairs compatible karena operations functions;all pairs compatible trivially. Contoh kerja: . 2) Quotients respective L dan singleton,yang tetap lattice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: . Pada C3, partition{{0, a}, {1}} convex dan compatible min/max. Partition{{0, 1}, {a}} gagal:0~1 tetapi0∧a=0 tidak equivalent1∧a=a. Convexity perlu sebelum class operations dapat dipercaya. Penyelesaian: Equal pairs compatible karena operations functions;all pairs compatible trivially. Pemeriksaan: Quotients respective L dan singleton,yang tetap lattice. Latihan: tidak menganggap singleton dilarang untuk lattice.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-09B, B33-09C, B33-09D, B33-09E; Keterkaitan: Pada B33-09B (Convexity classes), pembaca perlu jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; bekal dari B33-09A ialah memeriksa dua extreme relations. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>B. Convexity classes</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Convexity classes: Pada chain3 kelas{0,1} dengan middle terpisah tidak congruence. Gunakan ilustrasi tersebut untuk jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c dan memakai transitivitas pada unit Convexity classes.</p>

  <h4>Poin bahasan</h4>
  <p>• jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; • memakai transitivitas; • memperoleh interval ketertutupan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Convexity classes: jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c. Notasi lokal: a≤b≤c, aθc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compatibility join b memberi a∨b=b θc∨b=c. Contoh kerja: jika a≤b≤c dan aθc,maka b=a∨b θc∨b=c; memakai transitivitas; memperoleh interval ketertutupan. 2) Transitivitas dengan aθc memberi aθb,sehingga class convex.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₄={0<a<b<1}, partisi dengan kelas {0,a,b} dan {1} memiliki kelas yang konveks. Jika 0≤a≤b dan 0 setara dengan b, maka kompatibilitas gabung dengan a memberi 0∨a setara dengan b∨a, yaitu a setara dengan b. Karena itu seluruh unsur di antara anggota satu kelas ikut berada di kelas tersebut. Latihan: apakah kelas {0,b} konveks? Kunci: tidak, karena a berada di antaranya.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Convexity classes: Pada chain3 kelas{0,1} dengan middle terpisah tidak congruence. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A; Pemakai: B33-09C, B33-09D, B33-09E; Keterkaitan: Pada B33-09C (Intersection congruences), pembaca perlu equivalence dan compatibility terjaga irisan; bekal dari B33-09B ialah jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>C. Intersection congruences</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Intersection congruences: Tidak memakai gabungan relations sebagai join langsung. Gunakan ilustrasi tersebut untuk equivalence dan compatibility terjaga irisan; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat equivalence dan compatibility terjaga irisan dan generated congruence irisan containing pairs pada unit Intersection congruences.</p>

  <h4>Poin bahasan</h4>
  <p>• equivalence dan compatibility terjaga irisan; • generated congruence irisan containing pairs; • candidate universal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Intersection congruences: equivalence dan compatibility terjaga irisan. Notasi lokal: Family θi congruences.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Irisan equivalence relations tetap equivalence. Contoh kerja: equivalence dan compatibility terjaga irisan; generated congruence irisan containing pairs; candidate universal. 2) Compatibility berlaku di setiap θi,jadi irisan congruence;generated pairs gunakan irisan containing candidates,universal candidate ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, relasi identitas Δ dan relasi universal ∇ adalah kongruensi. Irisannya Δ∩∇=Δ, yang tetap relasi ekuivalensi dan kompatibel dengan temu serta gabung. Secara umum, pasangan yang setara menurut irisan berarti setara di setiap kongruensi; kompatibilitas operasi berlaku di setiap anggota keluarga, maka berlaku di irisan. Latihan: tentukan Δ∩∇. Kunci: Δ.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Intersection congruences: Tidak memakai gabungan relations sebagai join langsung. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B; Pemakai: B33-09E; Keterkaitan: Pada B33-09E (Congruence product example), pembaca perlu memakai same first coordinate pada L×M; bekal dari B33-09C ialah equivalence dan compatibility terjaga irisan. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>D. Chain interval partition</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Chain interval partition: contoh Chain3 punya empat congruences memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membuktikan partition chain berhingga ke convex blocks compatible min/max; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan partition chain berhingga ke convex blocks compatible min/max dan menghasilkan quotient chain pada unit Chain interval partition.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan partition chain berhingga ke convex blocks compatible min/max; • menghasilkan quotient chain; • memberi nonconvex failure</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Chain interval partition: membuktikan partition chain berhingga ke convex blocks compatible min/max. Notasi lokal: Berhingga chain partition convex blocks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x≤y,min/max images blocks mengikuti block order,independent representatives. Contoh kerja: Chain3 punya empat congruences. 2) Nonconvex partition{{0,1},{a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, partisi {{0,a},{1}} memiliki blok konveks dan menghasilkan rantai hasil bagi dua unsur. Partisi {{0,1},{a}} tidak konveks. Selain itu, jika 0 setara dengan 1, kompatibilitas temu dengan a menuntut 0∧a=0 setara dengan 1∧a=a; partisi itu harus menyatukan a juga. Latihan: apakah {{0},{a,1}} konveks? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Chain interval partition dibatasi pada • membuktikan partition chain berhingga ke convex blocks compatible min/max; • menghasilkan quotient chain; • memberi nonconvex failure. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B; Pemakai: B33-22C; Keterkaitan: Pada B33-22C (Dossier congruence quotient), pembaca perlu collapse interval chain3; bekal dari B33-09D ialah membuktikan partition chain berhingga ke convex blocks compatible min/max. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>E. Congruence product example</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Congruence product example: contoh Classes semua{a}×M memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai same first coordinate pada L×M; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai same first coordinate pada L×M dan compatibility coordinatewise pada unit Congruence product example.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai same first coordinate pada L×M; • compatibility coordinatewise; • menghubungkan projection kernel</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Congruence product example: memakai same first coordinate pada L×M. Notasi lokal: θ pada L×M same first coordinate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equality first coordinate equivalence. Contoh kerja: Classes semua{a}×M. 2) Operations first-coordinate only depend first inputs,sehingga θ congruence dan projection kernel pair.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Classes semua{a}×M. Penyelesaian: Equality first coordinate equivalence. Pemeriksaan: Operations first-coordinate only depend first inputs,sehingga θ congruence dan projection kernel pair. Latihan: menghubungkan projection kernel. Latihan terhitung: pada produk rantai 2×2, tiap kelas kongruensi proyeksi pertama memuat tepat 2 unsur (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Congruence product example: • memakai same first coordinate pada L×M; • compatibility coordinatewise; • menghubungkan projection kernel. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B, B33-09C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-09E tentang memakai same first coordinate pada L×M, subbab berikut B33-10A (Well-defined operations classes) mengerjakan memakai congruence compatibility; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Quotient lattice dan first iso</h2></summary>
  <p><strong>Catatan:</strong> Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil. Definisi Bab: L/θ classes, [a]∧[b]=[a∧b], [a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A]. Batas Bab: Representativewise order sembarang tidak well-defined.</p>

  <details>
  <summary><h3>A. Well-defined operations classes</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Well-defined operations classes: contoh Equality class membutuhkan θ,bukan equality representative memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai congruence compatibility; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai congruence compatibility dan menunjukkan hasil independent dua wakil pada unit Well-defined operations classes.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai congruence compatibility; • menunjukkan hasil independent dua wakil; • menurunkan laws lattice</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi hasil bagi L/θ, [a]∧[b]=[a∧b] dan [a]∨[b]=[a∨b]; urutan kelas ditentukan oleh [A]∧[B]=[A]. Pertanyaan yang dijawab pada unit Well-defined operations classes: memakai congruence compatibility. Notasi lokal: [a]θ operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila aθa′ dan bθb′,compatibility memberi[a∧b]=[a′∧b′] dan join analogous. Contoh kerja: Equality class membutuhkan θ,bukan equality representative. 2) Identities lattice descend classwise,sehingga quotient well-defined lattice.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, ambil kongruensi θ dengan kelas {0,a} dan {1}. Operasi kelas terdefinisi: [0]∨[a]=[0∨a]=[a]=[0], sebab 0 θ a. Mengganti wakil 0 dengan a tidak mengubah kelas hasil. Kompatibilitas θ menjamin sifat ini untuk semua wakil, sehingga operasi pada L/θ tidak bergantung pada pilihan wakil. Latihan: hitung [0]∧[1]. Kunci: [0].</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-10B, B33-10C, B33-10D, B33-10E; Keterkaitan: Pada B33-10B (Order quotient), pembaca perlu menggunakan algebra-to-order theorem; bekal dari B33-10A ialah memakai congruence compatibility. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>B. Order quotient</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Order quotient: contoh Chain3 collapses bottom interval memberi chain2 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menggunakan algebra-to-order theorem; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan algebra-to-order theorem dan membuktikan projection monotone pada unit Order quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• menggunakan algebra-to-order theorem; • membuktikan projection monotone; • tidak mensyaratkan semua wakil sebanding</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Order quotient: menggunakan algebra-to-order theorem. Notasi lokal: [A]≤[B] iff[A]∧[B]=[A].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lattice-to-order theorem memberi quotient urutan parsial. Contoh kerja: Chain3 collapses bottom interval memberi chain2. 2) Jika a≤b,maka q(a)∧q(b)=q(a),jadi projection monotone;tidak menguji arbitrary representatives.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chain3 collapses bottom interval memberi chain2. Quotient C3 oleh collapse0~a menghasilkan classes A={0, a}, B={1}, dengan A∧B=A, A∨B=B. Projection monotone dan onto. Memilih representatives1 dan a menunjukkan mengapa order quotient bukan arbitrary representative comparison. Penyelesaian: Lattice-to-order theorem memberi quotient urutan parsial. Pemeriksaan: Jika a≤b,maka q(a)∧q(b)=q(a),jadi projection monotone;tidak menguji arbitrary representatives. Latihan: tidak mensyaratkan semua wakil sebanding.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Order quotient dibatasi pada • menggunakan algebra-to-order theorem; • membuktikan projection monotone; • tidak mensyaratkan semua wakil sebanding. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A; Pemakai: B33-10C, B33-10D, B33-10E; Keterkaitan: Pada B33-10C (First isomorphism lattice), pembaca perlu mendefinisikan [a]↦fa; bekal dari B33-10B ialah menggunakan algebra-to-order theorem. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>C. First isomorphism lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit First isomorphism lattice: contoh Product projection quotient isomorphic first factor memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mendefinisikan [a]↦fa; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan f̄([a])=fa; kernelpair definition memberi well-defined/injective dan memeriksa alasannya pada “First isomorphism lattice”.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan [a]↦fa; • kernelpair membuat injective; • onto image; • menjaga dua operations</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit First isomorphism lattice: mendefinisikan [a]↦fa. Notasi lokal: f̄:L/kerpair f→Im f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set f̄([a])=fa;kernelpair definition memberi well-defined/injective. Contoh kerja: Product projection quotient isomorphic first factor. 2) Onto image dan hom dari class operations,sehingga first isomorphism.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, definisikan f(0)=0, f(a)=1, f(1)=1 ke C₂. Kernel f memiliki kelas {0} dan {a,1}. Peta terinduksi f̄:C₃/ker(f)→C₂, f̄([x])=f(x), terdefinisi baik, injektif pada kelas berbeda, dan surjektif ke citra. Kedua kelas dipetakan ke 0 dan 1, sehingga f̄ isomorfisme. Latihan: berapa kelas hasil bagi? Kunci: dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus First isomorphism lattice: • mendefinisikan [a]↦fa; • kernelpair membuat injective; • onto image; • menjaga dua operations. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08E, B33-10A, B33-10B; Pemakai: B33-10E; Keterkaitan: Pada B33-10E (Congruence lifting), pembaca perlu menarik congruence quotient ke L melalui projection; bekal dari B33-10C ialah mendefinisikan [a]↦fa. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>D. Bounded quotient</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Bounded quotient: Tidak mengimpor ideal-difference relation Boolean tanpa hypotheses. Gunakan ilustrasi tersebut untuk bila L berbatas, projection0 dan 1 jadi bounds; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bila L berbatas, projection0 dan 1 jadi bounds dan konstanta boleh collapse hanya universal congruence pada unit Bounded quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• bila L berbatas, projection0 dan 1 jadi bounds; • konstanta boleh collapse hanya universal congruence; • menetapkan singleton case</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Bounded quotient: bila L berbatas, projection0 dan 1 jadi bounds. Notasi lokal: L berbatas, q:L→L/θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) q0∧qa=q0 dan q1∨qa=q1,sehingga bounds images. Contoh kerja: bila L berbatas,projection0 dan 1 jadi bounds; konstanta boleh collapse hanya universal congruence; menetapkan singleton case. 2) Jika q0=q1,maka setiap qa di antara same bounds,sehingga seluruh quotient singleton dan θ universal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, hasil bagi oleh kongruensi identitas tetap memiliki dua batas berbeda, [0] dan [1]. Jika suatu kongruensi θ menyatukan 0 dan 1, maka 0≤x≤1 serta kompatibilitas temu/gabung memaksa x θ 0 untuk setiap x; seluruh hasil bagi menjadi satu unsur. Latihan: dapatkah quotient berbatas memiliki [0]=[1] tetapi dua kelas? Kunci: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Bounded quotient: Tidak mengimpor ideal-difference relation Boolean tanpa hypotheses. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A, B33-10B; Pemakai: B33-10E; Keterkaitan: Pada B33-10E (Congruence lifting), pembaca perlu menarik congruence quotient ke L melalui projection; bekal dari B33-10D ialah bila L berbatas, projection0 dan 1 jadi bounds. Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
  <details>
  <summary><h3>E. Congruence lifting</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Congruence lifting: contoh Ini interval correspondence,bukan subgroup theorem memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menarik congruence quotient ke L melalui projection; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menarik congruence quotient ke L melalui projection dan memperoleh congruences containing θ pada unit Congruence lifting.</p>

  <h4>Poin bahasan</h4>
  <p>• menarik congruence quotient ke L melalui projection; • memperoleh congruences containing θ; • invers via classes</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Congruence lifting: menarik congruence quotient ke L melalui projection. Notasi lokal: θ⊆φ congruences L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Relation[a]θ~[b]θ iff aφb independent representatives karena θ⊆φ. Contoh kerja: Ini interval correspondence,bukan subgroup theorem. 2) Pullback congruence quotient melalui q mengembalikan φ;invers construction memberi correspondence.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, ambil θ dengan kelas {0,a} dan {1}. Kongruensi universal pada hasil bagi C₃/θ dapat ditarik kembali melalui proyeksi q; semua pasangan unsur asal menjadi setara, sehingga diperoleh ∇ pada C₃, yang memuat θ. Secara umum, prapeta kongruensi hasil bagi adalah kongruensi asal yang mengandung θ. Latihan: jika kongruensi hasil bagi adalah identitas, apa prapetanya? Kunci: θ.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Congruence lifting: • menarik congruence quotient ke L melalui projection; • memperoleh congruences containing θ; • invers via classes. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A, B33-10B, B33-10C, B33-10D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-10E tentang menarik congruence quotient ke L melalui projection, subbab berikut B33-11A (Finite lattice bounded) mengerjakan join seluruh unsur menjadi 1, meet menjadi 0; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (2011), pembahasan homomorfisme, kongruensi, dan kisi hasil bagi.</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Bounded, atoms dan complements</h2></summary>
  <p><strong>Catatan:</strong> Complement tidak tunggal tanpa distributivity. Definisi Bab: Bounded L memiliki0, 1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero. Batas Bab: Kisi Boolean equivalence dan ring structure tetap Buku32.</p>

  <details>
  <summary><h3>A. Finite lattice bounded</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Finite lattice bounded: Infinite Z lattice tidak berbatas. Gunakan ilustrasi tersebut untuk join seluruh unsur menjadi 1, meet menjadi 0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat join seluruh unsur menjadi 1, meet menjadi 0 dan memakai berhingga nonempty L pada unit Finite lattice bounded.</p>

  <h4>Poin bahasan</h4>
  <p>• join seluruh unsur menjadi 1, meet menjadi 0; • memakai berhingga nonempty L; • menjelaskan empty join convention</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi berbatas memiliki 0 dan 1; b komplemen a bila a∧b=0 dan a∨b=1; atom adalah elemen minimal tak nol. Pertanyaan yang dijawab pada unit Finite lattice bounded: join seluruh unsur menjadi 1, meet menjadi 0. Notasi lokal: Berhingga nonempty L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Iterated join seluruh unsur ialah batas atas semua,jadi greatest1. Contoh kerja: join seluruh unsur menjadi 1,meet menjadi 0; memakai berhingga nonempty L; menjelaskan empty join convention. 2) Iterated meet memberi least0;empty join/meet kemudian0/1,bukan assume sejak awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Infinite Z lattice tidak berbatas. Di chain3, middle a tidak punya complement:meet(a, x)=0 memaksa x=0, tetapi join(a, 0)=a≠1. Di M3, atom a punya dua complements b, c. Bound endpoints tetap unique complements1 dan 0. Penyelesaian: Iterated join seluruh unsur ialah batas atas semua,jadi greatest1. Pemeriksaan: Iterated meet memberi least0;empty join/meet kemudian0/1,bukan assume sejak awal. Latihan: menjelaskan empty join convention.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan. Batas khusus Finite lattice bounded: Infinite Z lattice tidak berbatas. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-11B, B33-11C, B33-11D, B33-11E; Keterkaitan: Pada B33-11B (Atom dan coatom), pembaca perlu mendefinisikan minimal di atas0 dan maximal di bawah1; bekal dari B33-11A ialah join seluruh unsur menjadi 1, meet menjadi 0. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Atom dan coatom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Atom dan coatom: contoh Chain3 middle sekaligus atom dan coatom memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mendefinisikan minimal di atas0 dan maximal di bawah1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan minimal di atas0 dan maximal di bawah1 dan membedakan dengan arbitrary join-irreducible pada unit Atom dan coatom.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan arbitrary join-irreducible; • membaca diagram</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Atom dan coatom: mendefinisikan minimal di atas0 dan maximal di bawah1. Notasi lokal: Atom p, coatom q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom satisfies p&gt;0 tanpa x strictly0&lt;x&lt;p. Contoh kerja: Chain3 middle sekaligus atom dan coatom. 2) Reverse order criterion untuk coatom q&lt;1;chain4 mempunyai join-irreducibles yang bukan atom,sehingga notions berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chain3 middle sekaligus atom dan coatom. Penyelesaian: Atom satisfies p&gt;0 tanpa x strictly0&lt;x&lt;p. Pemeriksaan: Reverse order criterion untuk coatom q&lt;1;chain4 mempunyai join-irreducibles yang bukan atom,sehingga notions berbeda. Latihan: membaca diagram. Latihan terhitung: pada rantai 0&lt;a&lt;b&lt;1, tentukan atom dan coatomnya (kunci: atom a, coatom b; b join-irreducible tetapi bukan atom). Fokus khas subbab: mengenali atom sebagai unsur yang menutupi 0 dan coatom sebagai unsur yang ditutupi 1, lalu memakai rantai berhingga untuk melihat unsur tengah dapat merangkap kedua peran sekaligus sedangkan join-irreducible belum tentu atom. Latihan terhitung lanjutan: pada kisi berlian M₃, ketiga atomnya masing-masing menutupi 0 dan sekaligus ditutupi 1, sehingga atom dan coatom berimpit pada ketiga unsur tengah (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Atom dan coatom dibatasi pada • mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan arbitrary join-irreducible; • membaca diagram. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A; Pemakai: B33-11D, B33-11E; Keterkaitan: Pada B33-11D (Chain3 tidak complemented), pembaca perlu menguji candidates0, a, 1 untuk complement a; bekal dari B33-11B ialah mendefinisikan minimal di atas0 dan maximal di bawah1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Complement endpoints</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Complement endpoints: contoh Atom M3 punya dua complements memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan complement0 hanya 1 dan complement1 hanya 0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan complement0 hanya 1 dan complement1 hanya 0 dan memakai equations pada unit Complement endpoints.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan complement0 hanya 1 dan complement1 hanya 0; • memakai equations; • tidak mengekstrapolasi uniqueness umum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Complement endpoints: menunjukkan complement0 hanya 1 dan complement1 hanya 0. Notasi lokal: b complement0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equation0∨b=1 memaksa b=1. Contoh kerja: Atom M3 punya dua complements. 2) Untuk complement1,equation1∧b=0 memaksa b=0;endpoints unique tanpa distributivity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atom M3 punya dua complements. Penyelesaian: Equation0∨b=1 memaksa b=1. Pemeriksaan: Untuk complement1,equation1∧b=0 memaksa b=0;endpoints unique tanpa distributivity. Latihan: tidak mengekstrapolasi uniqueness umum. Latihan terhitung: pada M₃, satu atom mempunyai tepat dua komplemen, yaitu dua atom lainnya (kunci). Latihan terhitung lanjutan: pada rantai dua unsur, 0 dan 1 saling berkomplemen secara unik (kunci). Fokus khas subbab: satu-satunya calon komplemen bagi 0 ialah unsur yang join-nya dengan 0 mencapai 1, yang memaksa unsur itu sendiri sama dengan 1; argumen dual berlaku bagi 1. Latihan terhitung lanjutan: pada aljabar Boolean P({1,2}), komplemen {1} ialah {2} secara tunggal (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Complement endpoints: • menunjukkan complement0 hanya 1 dan complement1 hanya 0; • memakai equations; • tidak mengekstrapolasi uniqueness umum. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Unit ini mengembangkan konsep Complement endpoints dengan memakai definisi dan hasil yang telah ditetapkan. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Chain3 tidak complemented</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Chain3 tidak complemented: contoh Distributif berbatas tidak cukup menjadi Boolean memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji candidates0, a, 1 untuk complement a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan berbatas kisi distributif belum tentu berkomplemen melalui eliminasi seluruh kandidat contoh berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji candidates0, a, 1 untuk complement a; • meet0 memaksa candidate0; • join tetap a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Chain3 tidak complemented: menguji candidates0, a, 1 untuk complement a. Notasi lokal: C3={0&lt;a&lt;1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧b=0 memaksa b=0 karena min operation. Contoh kerja: Distributif berbatas tidak cukup menjadi Boolean. 2) Lalu a∨0=a≠1,sehingga a tidak punya complement.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada chain 0&lt;a&lt;1, kandidat complement middle a hanya 0, a, 1; ketiganya gagal memenuhi temu 0 sekaligus join 1. Latihan: Tuliskan pasangan nilai (a∧x, a∨x) untuk ketiga kandidat dan bandingkan dengan complement endpoints.</p>

  <h4>Batas Cakupan</h4>
  <p>Chain3 tak trivial dengan a interior; contoh menolak existence complement, bukan hukum distributif chain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A, B33-11B, B33-11C; Pemakai: B33-11E; Keterkaitan: Pada B33-11E (Relative complements), pembaca perlu pada interval[a, b], memerlukan meet=a dan join=b; bekal dari B33-11D ialah menguji candidates0, a, 1 untuk complement a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Relative complements</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Relative complements: Pada Boolean lattice interval berkomplemen melalui Buku32,tanpa bukti ulang equivalence. Gunakan ilustrasi tersebut untuk pada interval[a, b], memerlukan meet=a dan join=b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat pada interval[a, b], memerlukan meet=a dan join=b dan membedakan global complement pada unit Relative complements.</p>

  <h4>Poin bahasan</h4>
  <p>• pada interval[a, b], memerlukan meet=a dan join=b; • membedakan global complement; • memberi contoh interval chain</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Relative complements: pada interval[a, b], memerlukan meet=a dan join=b. Notasi lokal: Interval[a, b], x∈[a, b].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Komplemen relatif y perlu x∧y=a,x∨y=b. Contoh kerja: pada interval[a,b],memerlukan meet=a dan join=b; membedakan global complement; memberi contoh interval chain. 2) Pada chain[a,b] dengan a&lt;x&lt;b,meet condition memaksa y=a dan join gagal;global0,1 tidak dipakai mengganti interval bounds.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam rantai 0<a<b<1, pertimbangkan interval [0,1] dan unsur a. Komplemen relatif y harus memenuhi a∧y=0 dan a∨y=1. Karena temu adalah minimum, syarat pertama memaksa y=0; tetapi a∨0=a≠1. Jadi a tidak memiliki komplemen relatif dalam interval itu. Latihan: apakah 0 memiliki komplemen relatif di [0,1]? Kunci: ya, yaitu 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Relative complements: Pada Boolean lattice interval berkomplemen melalui Buku32,tanpa bukti ulang equivalence. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A, B33-11B, B33-11C, B33-11D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-11E tentang pada interval[a, b], memerlukan meet=a dan join=b, subbab berikut B33-12A (Inequality universal) mengerjakan menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Distributivity dan pemisahan sifat</h2></summary>
  <p><strong>Catatan:</strong> Satu identity distributive mengimplikasikan dualnya melalui lattice laws. Definisi Bab: D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet. Batas Bab: Tidak mengasumsikan semua modular lattices distributive.</p>

  <details>
  <summary><h3>A. Inequality universal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Inequality universal: contoh M3 dengan atom-atom berbeda memberi 0&lt;a memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity dan equality tambahan distributivity pada unit Inequality universal.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity; • equality tambahan distributivity; • witness strict mematahkan D</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum distributif ialah a∧(b∨c)=(a∧b)∨(a∧c), bersama hukum dualnya untuk ∨ terhadap ∧. Pertanyaan yang dijawab pada unit Inequality universal: menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity. Notasi lokal: r=(a∧b)∨(a∧c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tiap term≤a dan≤b∨c. Contoh kerja: M3 dengan atom-atom berbeda memberi 0&lt;a. 2) Karena join juga batas bawah a,b∨c,r≤a∧(b∨c);reverse inequality tambahan distributivity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M3 dengan atom-atom berbeda memberi 0&lt;a. Pada M3, a∧(b∨c)=a tetapi(a∧b)∨(a∧c)=0, strict universal inequality. Pada chain3, pair b≤c menjadikan kedua distributif expressions min(a, c), sehingga identity valid untuk semua triples. Penyelesaian: Tiap term≤a dan≤b∨c. Pemeriksaan: Karena join juga batas bawah a,b∨c,r≤a∧(b∨c);reverse inequality tambahan distributivity. Latihan: witness strict mematahkan D.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-12B, B33-12C, B33-12D, B33-12E; Keterkaitan: Pada B33-12B (Dual distributivity proof), pembaca perlu mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; bekal dari B33-12A ialah menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Dual distributivity proof</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dual distributivity proof: contoh Tidak mengutip duality saja tanpa proof satu implication memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali dan absorption mereduksi ke a∨(b∧c) pada unit Dual distributivity proof.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • absorption mereduksi ke a∨(b∧c); • membuktikan converse via duality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dual distributivity proof: mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali. Notasi lokal: Assume meet distributes over join.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Expand(a∨b)∧(a∨c)=((a∨b)∧a)∨((a∨b)∧c). Contoh kerja: Tidak mengutip duality saja tanpa proof satu implication. 2) Absorption dan expansion kedua memberi a∨(b∧c);opposite proof memberi converse dual identity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil A={1}, B=∅, C={2}. Sisi kiri (A∪B)∩(A∪C)={1}∩{1,2}={1}; sisi kanan A∪(B∩C)={1}∪∅={1}. Kesamaan ini menggambarkan bentuk distributivitas dual pada kisi himpunan. Latihan: hitung (A∩B)∪(A∩C). Kunci: ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Dual distributivity proof dibatasi pada • mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • absorption mereduksi ke a∨(b∧c); • membuktikan converse via duality. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A; Pemakai: B33-12C, B33-12D, B33-12E; Keterkaitan: Pada B33-12C (Chains distributive), pembaca perlu mengurutkan b≤c atau c≤b; bekal dari B33-12B ialah mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Chains distributive</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Chains distributive: contoh Chain3 distributif tetapi bukan berkomplemen memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengurutkan b≤c atau c≤b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengurutkan b≤c atau c≤b dan mengevaluasi min/max pada unit Chains distributive.</p>

  <h4>Poin bahasan</h4>
  <p>• mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Chains distributive: mengurutkan b≤c atau c≤b. Notasi lokal: Chain, b≤c case.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) b∨c=c dan a∧b≤a∧c. Contoh kerja: Chain3 distributif tetapi bukan berkomplemen. 2) Maka(a∧b)∨(a∧c)=a∧c=left;case c≤b symmetric,sehingga distributif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0<a<1}, ambil x=0,y=a,z=1. Maka x∧(y∨z)=0∧1=0, sedangkan (x∧y)∨(x∧z)=0∨0=0. Untuk sembarang tiga unsur rantai, y dan z selalu sebanding; kasus y≤z atau z≤y menghasilkan identitas yang sama dengan minimum dan maksimum. Latihan: hitung a∧(0∨1). Kunci: a.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Chains distributive: • mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A, B33-12B; Pemakai: B33-12D; Keterkaitan: Pada B33-12D (Products dan sublattices distributive), pembaca perlu identity turun restriction dan berlaku per coordinate; bekal dari B33-12C ialah mengurutkan b≤c atau c≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Products dan sublattices distributive</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Products dan sublattices distributive: Distributors lattice N via prime exponents product chains. Gunakan ilustrasi tersebut untuk identity turun restriction dan berlaku per coordinate; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat identity turun restriction dan berlaku per coordinate dan homomorphic images juga pada unit Products dan sublattices distributive.</p>

  <h4>Poin bahasan</h4>
  <p>• identity turun restriction dan berlaku per coordinate; • homomorphic images juga; • menyebut surjectivity image</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Products dan sublattices distributive: identity turun restriction dan berlaku per coordinate. Notasi lokal: Distributif L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Closed sublattice inherits identity,product identity berlaku coordinatewise. Contoh kerja: identity turun restriction dan berlaku per coordinate; homomorphic images juga; menyebut surjectivity image. 2) Homomorphic image satisfies identity dengan choosing preimages setiap triple;surjectivity hanya ke image.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₃, operasi dilakukan per koordinat; karena kedua faktor distributif, identitas distributif berlaku pada setiap koordinat. Setiap subkisi mewarisi identitas tersebut. Untuk homomorfisme surjektif, pilih prapeta bagi tiga unsur citra dan terapkan identitas di domain; hasilnya memberi identitas pada citra. Latihan: apakah subkisi dari kisi distributif selalu distributif? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Products dan sublattices distributive: Distributors lattice N via prime exponents product chains. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A, B33-12B, B33-12C; Pemakai: B33-22A; Keterkaitan: Pada B33-22A (Dossier divisor12), pembaca perlu bangun relation relasi habis-bagi; bekal dari B33-12D ialah identity turun restriction dan berlaku per coordinate. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Unique complement dalam distributive</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Unique complement dalam distributive: contoh Tidak membuka Aljabar Boolean↔lattice proof kedua memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merujuk proof Buku32, b=b∧c=c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua complements suatu elemen pada lattice berbatas distributif harus sama, tanpa mengasumsikan existence complement bagi setiap elemen.</p>

  <h4>Poin bahasan</h4>
  <p>• merujuk proof Buku32, b=b∧c=c; • memakai hanya berbatas distributif hypotheses; • menolak converse unique existence sebagai automatic</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Unique complement dalam distributive: merujuk proof Buku32, b=b∧c=c. Notasi lokal: b, c complements a di distributif L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c. Contoh kerja: Tidak membuka Aljabar Boolean↔lattice proof kedua. 2) Swap memberi c=b∧c,sehingga unique bila exists;tidak menyimpulkan setiap unsur berkomplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil x={1}. Komplemen y harus memenuhi x∩y=∅ dan x∪y={1,2}; kedua syarat memaksa y={2}. Jika z juga komplemen, maka y=y∩(x∪z)=(y∩x)∪(y∩z)=y∩z; dengan menukar y,z diperoleh z=y. Latihan: tentukan komplemen {2}. Kunci: {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Unique complement dalam distributive: • merujuk proof Buku32, b=b∧c=c; • memakai hanya berbatas distributif hypotheses; • menolak converse unique existence sebagai automatic. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A, B33-12A, B33-12B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-12E tentang merujuk proof Buku32, b=b∧c=c, subbab berikut B33-13A (Distributive implies modular) mengerjakan memakai dual D dan a≤c; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Modular law dan subspace lattice</h2></summary>
  <p><strong>Catatan:</strong> Modular law hanya untuk a≤c, lebih lemah daripada distributivity. Definisi Bab: a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection, join sum. Batas Bab: Tidak membangun projective geometry atau dimension theory umum.</p>

  <details>
  <summary><h3>A. Distributive implies modular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Distributive implies modular: contoh Semua chains modular memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai dual D dan a≤c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai dual D dan a≤c dan mengganti a∧c=a pada unit Distributive implies modular.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai dual D dan a≤c; • mengganti a∧c=a; • memperoleh modular law</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum modular menyatakan a≤c⇒a∨(b∧c)=(a∨b)∧c; pada kisi subruang, temu adalah irisan dan gabung adalah jumlah subruang. Pertanyaan yang dijawab pada unit Distributive implies modular: memakai dual D dan a≤c. Notasi lokal: a≤c di distributif L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Distribute(a∨b)∧c=(a∧c)∨(b∧c). Contoh kerja: Semua chains modular. 2) a∧c=a,sehingga modular equality a∨(b∧c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Semua chains modular. Dalam Q², ambil A=span e1, B=span e2, C=A, memenuhi A⊆C. Maka (A+B)∩C=A=A+(B∩C). Untuk three distinct lines U, V, W, distributivity fails U∩(V+W)=U sedangkan intersections sum0. Penyelesaian: Distribute(a∨b)∧c=(a∧c)∨(b∧c). Pemeriksaan: a∧c=a,sehingga modular equality a∨(b∧c). Latihan: memperoleh modular law.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-13B, B33-13C, B33-13D, B33-13E; Keterkaitan: Pada B33-13B (Satu inequality modular umum), pembaca perlu memakai a≤c; bekal dari B33-13A ialah memakai dual D dan a≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Satu inequality modular umum</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Satu inequality modular umum: contoh Witness strict N5 akan diuji memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai a≤c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan arah inequality modular yang selalu sah dan menunjukkan strictness tidak membantah hukum lattice.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai a≤c; • lhs≤c dan lhs≤a∨b; • memperoleh lhs≤rhs; • missing inequality adalah isi modularity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Satu inequality modular umum: memakai a≤c. Notasi lokal: r=a∨(b∧c), a≤c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a dan b∧c≤c,sehingga r≤c. Contoh kerja: Witness strict N5 akan diuji. 2) Kedua terms≤a∨b,jadi r≤(a∨b)∧c;missing opposite inequality adalah isi modularity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada N5 dengan 0&lt;a&lt;b&lt;1 dan c incomparable a, b, inequality modular memberi a∨(c∧b)=a&lt;b=(a∨c)∧b, sehingga inequality universal dapat ketat. Latihan: Buktikan a∨(d∧b)≤(a∨d)∧b untuk setiap a≤b dengan memeriksa dua sifat batas atas-kiri.</p>

  <h4>Batas Cakupan</h4>
  <p>L arbitrary lattice dengan a≤c; equality tambahan adalah modularity, bukan aksioma lattice umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A; Pemakai: B33-13C, B33-13E; Keterkaitan: Pada B33-13C (Modularity subspaces), pembaca perlu ambil u∈(A+B)∩C, u=a+b, A⊆C; bekal dari B33-13B ialah memakai a≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Modularity subspaces</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Modularity subspaces: Dua inclusions memberi proof,bukan dimension check saja. Gunakan ilustrasi tersebut untuk ambil u∈(A+B)∩C, u=a+b, A⊆C; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat ambil u∈(A+B)∩C, u=a+b, A⊆C dan maka b=u−a∈B∩C pada unit Modularity subspaces.</p>

  <h4>Poin bahasan</h4>
  <p>• ambil u∈(A+B)∩C, u=a+b, A⊆C; • maka b=u−a∈B∩C; • memperoleh equality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Modularity subspaces: ambil u∈(A+B)∩C, u=a+b, A⊆C. Notasi lokal: Subspaces A⊆C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) A+(B∩C) contained(A+B)∩C langsung. Contoh kerja: ambil u∈(A+B)∩C,u=a+b,A⊆C; maka b=u−a∈B∩C; memperoleh equality. 2) v=a+b dalam right side memberi b=v−a∈B∩C,sehingga reverse inclusion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam V=ℚ³, tetapkan A=span(e₁), B=span(e₂), C=span(e₁,e₃). Karena A⊆C, (A+B)∩C=span(e₁,e₂)∩span(e₁,e₃)=span(e₁)=A. Sementara A+(B∩C)=A+{0}=A. Kedua sisi sama, sesuai hukum modular untuk kisi subruang. Latihan: tentukan B∩C. Kunci: {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Modularity subspaces: Dua inclusions memberi proof,bukan dimension check saja. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03D, B33-13A, B33-13B; Pemakai: B33-13D; Keterkaitan: Pada B33-13D (Non-distributive subspaces), pembaca perlu ambil tiga distinct lines di Q²; bekal dari B33-13C ialah ambil u∈(A+B)∩C, u=a+b, A⊆C. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Non-distributive subspaces</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Non-distributive subspaces: Lattice subspaces modular tetapi bukan distributif. Gunakan ilustrasi tersebut untuk ambil tiga distinct lines di Q²; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat ambil tiga distinct lines di Q² dan satu line∩sum dua lainnya=line pada unit Non-distributive subspaces.</p>

  <h4>Poin bahasan</h4>
  <p>• ambil tiga distinct lines di Q²; • satu line∩sum dua lainnya=line; • sum intersections=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Non-distributive subspaces: ambil tiga distinct lines di Q². Notasi lokal: Three distinct lines U, V, W⊂Q².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) V+W=Q² sehingga U∩(V+W)=U. Contoh kerja: ambil tiga distinct lines di Q²; satu line∩sum dua lainnya=line; sum intersections=0. 2) U∩V=U∩W=0,sehingga sum intersections0≠U;kisi subruang nonD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi subruang ℚ³, ambil A=span(e₁,e₂) dan B=span(e₂,e₃). Maka A∩B=span(e₂), sedangkan A+B=ℚ³. Perhitungan ini memperlihatkan bahwa temu adalah irisan dan gabung adalah jumlah subruang. Latihan: tentukan A∩span(e₁,e₃). Kunci: span(e₁).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Non-distributive subspaces: Lattice subspaces modular tetapi bukan distributif. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A, B33-13C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-13D tentang ambil tiga distinct lines di Q², subbab berikut B33-13E (Modular law dual) mengerjakan menyusun equivalent b≤c version dari reverse order; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Modular law dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Modular law dual: contoh Tidak memberi structural theorem semua modular lattices memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyusun equivalent b≤c version dari reverse order; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun equivalent b≤c version dari reverse order dan memeriksa substitution variables pada unit Modular law dual.</p>

  <h4>Poin bahasan</h4>
  <p>• menyusun equivalent b≤c version dari reverse order; • memeriksa substitution variables; • menjelaskan modularity self-dual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Modular law dual: menyusun equivalent b≤c version dari reverse order. Notasi lokal: Modular law in L^op.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reverse order hypothesis menjadi x≥z dan operations exchanged:x∧(y∨z)=(x∧y)∨z. Contoh kerja: Tidak memberi structural theorem semua modular lattices. 2) Rename x=c,z=a dan commute sides untuk original a≤c identity;modularity self-dual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi subruang, identitas modular pada urutan terbalik dapat ditulis x∧(y∨z)=(x∧y)∨z dengan z≤x. Ambil x=ℚ², y=span(e₁), z=span(e₂). Sisi kiri adalah ℚ²∩ℚ²=ℚ²; sisi kanan span(e₁)+span(e₂)=ℚ². Latihan: sebutkan syarat penting pada z. Kunci: z≤x.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Modular law dual: • menyusun equivalent b≤c version dari reverse order; • memeriksa substitution variables; • menjelaskan modularity self-dual. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A, B33-13B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-13E tentang menyusun equivalent b≤c version dari reverse order, subbab berikut B33-14A (Meet join M3) mengerjakan atom berbeda meet0 join1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 14: M3 dan N5 sebagai sertifikat</h2></summary>
  <p><strong>Catatan:</strong> Tabel order eksplisit mencegah diagram salah label. Definisi Bab: M3={0, a, b, c, 1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1. Batas Bab: Tidak mengklaim membuktikan forbidden-sublattice characterization umum.</p>

  <details>
  <summary><h3>A. Meet join M3</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Meet join M3: M3 lima unsur,bukan chain3. Gunakan ilustrasi tersebut untuk atom berbeda meet0 join1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat atom berbeda meet0 join1 dan endpoints bekerja seperti bounds pada unit Meet join M3.</p>

  <h4>Poin bahasan</h4>
  <p>• atom berbeda meet0 join1; • endpoints bekerja seperti bounds; • membangun semua pairs</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi M₃ memiliki 0,1 dan tiga atom saling tak sebanding; N₅ memiliki rantai 0&lt;a&lt;b&lt;1 serta elemen c dengan 0&lt;c&lt;1. Pertanyaan yang dijawab pada unit Meet join M3: atom berbeda meet0 join1. Notasi lokal: M3={0, a, b, c, 1}, atom a, b, c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebanding pairs meet=min/join=max. Contoh kerja: atom berbeda meet0 join1; endpoints bekerja seperti bounds; membangun semua pairs. 2) Atom-atom berbeda have sole common lower0 dan sole common upper1,sehingga table complete.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M3 lima unsur, bukan chain3. Pada M3 atom-atom berbeda always meet0/join1, sehingga semua berkomplemen dan modular via sebanding-case split. Pada N5, 0&lt;a&lt;b&lt;1, c tak sebanding chain, modular lhs a∨(c∧b)=a tetapi rhs b. Labels tidak dipertukarkan. Penyelesaian: Sebanding pairs meet=min/join=max. Pemeriksaan: Atom-atom berbeda have sole common lower0 dan sole common upper1,sehingga table complete. Latihan: membangun semua pairs.</p>

  <h4>Batas Cakupan</h4>
  <p>M3: a, b, c three tak sebanding atom; tidak memakai chain N5. Batas khusus Meet join M3: M3 lima unsur,bukan chain3. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-14B, B33-14C, B33-14F; Keterkaitan: Pada B33-14B (M3 complemented non-distributive), pembaca perlu a punya complements b, c; bekal dari B33-14A ialah atom berbeda meet0 join1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. M3 complemented non-distributive</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit M3 complemented non-distributive: Semua unsur M3 berkomplemen. Gunakan ilustrasi tersebut untuk a punya complements b, c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat a punya complements b, c dan menghitung a∧(b∨c)=a sedangkan rhs0 pada unit M3 complemented non-distributive.</p>

  <h4>Poin bahasan</h4>
  <p>• a punya complements b, c; • menghitung a∧(b∨c)=a sedangkan rhs0; • memberi witness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit M3 complemented non-distributive: a punya complements b, c. Notasi lokal: M3 three atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧b=a∧c=0 dan a∨b=a∨c=1,memberi two complements. Contoh kerja: a punya complements b,c; menghitung a∧(b∨c)=a sedangkan rhs0; memberi witness. 2) a∧(b∨c)=a sementara(a∧b)∨(a∧c)=0,menolak distributivity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, unsur atom a memiliki dua komplemen berbeda, b dan c: a∧b=a∧c=0 serta a∨b=a∨c=1. Namun distributivitas gagal: a∧(b∨c)=a∧1=a, sedangkan (a∧b)∨(a∧c)=0∨0=0. Karena a≠0, kedua sisi tidak sama. Latihan: apakah M₃ distributif? Kunci: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya M3 di unit ini; semua atom pairwise tak sebanding. Batas khusus M3 complemented non-distributive: Semua unsur M3 berkomplemen.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A; Pemakai: B33-14C, B33-14F; Keterkaitan: Pada B33-14C (M3 modular), pembaca perlu untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs; bekal dari B33-14B ialah a punya complements b, c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. M3 modular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit M3 modular: Positive check semua pairs/triples tidak diganti satu witness. Gunakan ilustrasi tersebut untuk untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs dan masing-masing identity langsung pada unit M3 modular.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs; • masing-masing identity langsung; • memperoleh modular</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit M3 modular: untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs. Notasi lokal: M3 sebanding x≤z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x=0,identity becomes y∧z=y∧z;jika z=1,becomes x∨y=x∨y. Contoh kerja: untuk x≤z,kasus x=0,z=1 atau x=z mencakup semua sebanding pairs; masing-masing identity langsung; memperoleh modular. 2) Sisa sebanding pair x=z,maka absorption membuat kedua sides x;seluruh cases modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, uji hukum modular x∨(y∧z)=(x∨y)∧z untuk x≤z. Jika x=0, kedua sisi menjadi y∧z. Jika z=1, kedua sisi menjadi x∨y. Jika x=z, kedua sisi sama dengan x∨(y∧x)=x. Semua pasangan terurut di M₃ termasuk salah satu kasus ini, sehingga M₃ modular. Latihan: sebutkan status modular M₃. Kunci: modular.</p>

  <h4>Batas Cakupan</h4>
  <p>M3 dengan bounds0, 1 dan three atom; modularity diuji tanpa assume distributivity. Batas khusus M3 modular: Positive check semua pairs/triples tidak diganti satu witness.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A, B33-14B; Pemakai: B33-14F; Keterkaitan: Pada B33-14F (Dua counterexamples berbeda), pembaca perlu membandingkan M3 modular dan N5 nonmodular; bekal dari B33-14C ialah untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua sebanding pairs. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Tabel N5</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Tabel N5: contoh a&lt;b strict diperlukan untuk pentagon memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis c∧a=c∧b=0, c∨a=c∨b=1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis c∧a=c∧b=0, c∨a=c∨b=1 dan operations chain biasa pada unit Tabel N5.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis c∧a=c∧b=0, c∨a=c∨b=1; • operations chain biasa; • memastikan lattice</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tabel N5: menulis c∧a=c∧b=0, c∨a=c∨b=1. Notasi lokal: N5 chain0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sebanding chain pairs pakai min/max. Contoh kerja: a&lt;b strict diperlukan untuk pentagon. 2) Cross pairs c,a dan c,b punya meet0/join1,sehingga seluruh table lattice terisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pentagon N₅ dengan 0<a<b<1 dan 0<c<1, c tidak sebanding dengan a maupun b. Maka a∧c=b∧c=0 dan a∨c=b∨c=1. Untuk pasangan berurutan di rantai 0<a<b<1, temu dan gabung masing-masing adalah minimum dan maksimum; pasangan dengan c memiliki batas 0 atau 1 di atas. Jadi setiap pasangan memiliki temu dan gabung. Latihan: hitung a∨c. Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>N5: c tak sebanding dengan a, b; M3 tidak digunakan sebagai definisi lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-14E, B33-14F; Keterkaitan: Pada B33-14E (N5 nonmodular), pembaca perlu memakai a≤b; bekal dari B33-14D ialah menulis c∧a=c∧b=0, c∨a=c∨b=1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. N5 nonmodular</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit N5 nonmodular: contoh Ini juga certificate nondistributive memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai a≤b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai a≤b dan lhs a∨(c∧b)=a pada unit N5 nonmodular.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai a≤b; • lhs a∨(c∧b)=a; • rhs(a∨c)∧b=b≠a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit N5 nonmodular: memakai a≤b. Notasi lokal: a≤b di N5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compute a∨(c∧b)=a∨0=a. Contoh kerja: Ini juga certificate nondistributive. 2) Compute(a∨c)∧b=1∧b=b≠a,sehingga nonmodular dan karenanya nonD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam N5, ambil a≤b dan elemen c di luar chain: a∨(c∧b)=a namun (a∨c)∧b=b, sehingga modularity gagal. Latihan: Dari dua nilai tersebut simpulkan nondistributivity memakai implication distributive⇒modular yang sudah dibuktikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Labels N5 tetap; tidak menggunakan tabel M3 yang mempunyai tiga atom sejajar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14D; Pemakai: B33-14F; Keterkaitan: Pada B33-14F (Dua counterexamples berbeda), pembaca perlu membandingkan M3 modular dan N5 nonmodular; bekal dari B33-14E ialah memakai a≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>F. Dua counterexamples berbeda</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dua counterexamples berbeda: contoh Tidak menyebut semua nondistributive lattices sama M3 atau N5 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan M3 modular dan N5 nonmodular; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan M3 case split sebanding pairs untuk certificate modular dan triple atom untuk nonD dan memeriksa alasannya pada “Dua counterexamples berbeda”.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan M3 modular dan N5 nonmodular; • mencatat keduanya nondistributive; • memisahkan implication yang gagal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dua counterexamples berbeda: membandingkan M3 modular dan N5 nonmodular. Notasi lokal: M3 dan N5 separately labeled.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan M3 case split sebanding pairs untuk certificate modular dan triple atom untuk nonD. Contoh kerja: Tidak menyebut semua nondistributive lattices sama M3 atau N5. 2) Pada N5 gunakan a≤b,c witness modular failure;dua five-unsur models tidak isomorphic karena modularity berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M₃ modular tetapi tidak distributif, seperti ditunjukkan a∧(b∨c)=a≠0=(a∧b)∨(a∧c). N₅ tidak modular: pilih x=a≤z=b dan y=c; x∨(y∧z)=a∨0=a, sedangkan (x∨y)∧z=1∧b=b. Karena a≠b, hukum modular gagal. Latihan: apakah kegagalan distributivitas mengakibatkan kegagalan modularitas? Kunci: tidak; M₃ menjadi contoh tandingan.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua model dibedakan eksplisit: M3 three atom; N5 chain0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A, B33-14B, B33-14C, B33-14D, B33-14E; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-14F tentang membandingkan M3 modular dan N5 nonmodular, subbab berikut B33-15A (Ideal principal lattice) mengerjakan x, y≤a⇒x∨y≤a; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Ideal lattice dan downsets</h2></summary>
  <p><strong>Catatan:</strong> Lattice ideal membutuhkan finite joins, downset umum belum cukup. Definisi Bab: I nonempty downward closed, closed binary joins; ↓a principal; finite lattice bottom0. Batas Bab: Boolean ideals32 kasus khusus, bukan diulang sebagai Boolean quotient.</p>

  <details>
  <summary><h3>A. Ideal principal lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ideal principal lattice: Pada divisors12,↓6={1,2,3,6}. Gunakan ilustrasi tersebut untuk x, y≤a⇒x∨y≤a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat x, y≤a⇒x∨y≤a dan downset ketertutupan pada unit Ideal principal lattice.</p>

  <h4>Poin bahasan</h4>
  <p>• x, y≤a⇒x∨y≤a; • downset ketertutupan; • membuktikan↓a ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal kisi tak kosong tertutup ke bawah dan terhadap gabung biner; ↓a adalah ideal utama, dan kisi berhingga memiliki elemen bawah 0. Pertanyaan yang dijawab pada unit Ideal principal lattice: x, y≤a⇒x∨y≤a. Notasi lokal: ↓a lattice principal ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) y≤x≤a memberi downward ketertutupan. Contoh kerja: x,y≤a⇒x∨y≤a; downset ketertutupan; membuktikan↓a ideal. 2) Jika x,y≤a,join x∨y≤a dan ideal nonempty karena a∈↓a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), I={∅,{1}} adalah ideal: ia downset dan tertutup terhadap gabung berhingga. Sebaliknya, F={{1},{2},{1,2}} bukan ideal karena tidak memuat ∅ yang berada di bawah {1}. Latihan: apakah {∅,{2}} ideal? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan. Batas khusus Ideal principal lattice: Pada divisors12,↓6={1,2,3,6}. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-15B, B33-15C, B33-15D, B33-15E; Keterkaitan: Pada B33-15B (Downset bukan ideal), pembaca perlu mengambil downset{0, a, b} di M3; bekal dari B33-15A ialah x, y≤a⇒x∨y≤a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan ideal dan downset; George Grätzer, Lattice Theory: Foundation (2011), pembahasan ideal kisi.</p>

</details>
  <details>
  <summary><h3>B. Downset bukan ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Downset bukan ideal: contoh Jangan menyebut semua downsets sebagai ideals lattice asal memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil downset{0, a, b} di M3; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil downset{0, a, b} di M3 dan join(a, b)=1 di luar pada unit Downset bukan ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil downset{0, a, b} di M3; • join(a, b)=1 di luar; • memberi counterexample</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Downset bukan ideal: mengambil downset{0, a, b} di M3. Notasi lokal: S={0, a, b} di M3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Unsur below a atau b hanyalah endpoints yang sudah S,sehingga downset. Contoh kerja: Jangan menyebut semua downsets sebagai ideals lattice asal. 2) a∨b=1 tidak di S,sehingga bukan lattice ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, himpunan I={0,a,b} adalah downset karena semua unsur di bawah a atau b hanya 0 dan unsur itu sendiri. Namun a∨b=1 tidak berada di I. Jadi I tidak tertutup terhadap gabung dan bukan ideal kisi. Latihan: apakah {0,a} ideal? Kunci: ya, karena a∨0=a dan setiap unsur di bawah anggotanya tetap berada di himpunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Downset bukan ideal dibatasi pada • mengambil downset{0, a, b} di M3; • join(a, b)=1 di luar; • memberi counterexample. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A; Pemakai: B33-15C, B33-15E; Keterkaitan: Pada B33-15C (Generated ideal), pembaca perlu mengambil unsur≤berhingga joins generators; bekal dari B33-15B ialah mengambil downset{0, a, b} di M3. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan ideal dan downset; George Grätzer, Lattice Theory: Foundation (2011), pembahasan ideal kisi.</p>

</details>
  <details>
  <summary><h3>C. Generated ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Generated ideal: contoh Empty generating set di berbatas lattice memberi{0} memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil unsur≤berhingga joins generators; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil unsur≤berhingga joins generators dan menutup downward dan joins pada unit Generated ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil unsur≤berhingga joins generators; • menutup downward dan joins; • membuktikan least ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Generated ideal: mengambil unsur≤berhingga joins generators. Notasi lokal: 〈A〉={x:x≤∨ berhingga F, F⊆A}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Family downward closed dan join witnesses digabung berhingga unions. Contoh kerja: Empty generating set di berbatas lattice memberi{0}. 2) Setiap ideal containing A memuat joins witnesses beserta lower unsur,sehingga least;empty F memberi 0 bila berbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil generator G={{1},{2}}. Ideal yang dibangkitkan harus memuat ∅, {1}, {2}, dan gabung {1}∪{2}={1,2}; hasilnya seluruh P({1,2}). Himpunan ini downset dan tertutup terhadap gabung berhingga, serta terkecil yang memuat G. Latihan: ideal yang dibangkitkan oleh {{1}}? Kunci: {∅,{1}}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Generated ideal: • mengambil unsur≤berhingga joins generators; • menutup downward dan joins; • membuktikan least ideal. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15B; Pemakai: B33-15D, B33-15E; Keterkaitan: Pada B33-15D (Finite ideals principal), pembaca perlu menggabungkan seluruh unsur I melalui berhingga join; bekal dari B33-15C ialah mengambil unsur≤berhingga joins generators. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan ideal dan downset; George Grätzer, Lattice Theory: Foundation (2011), pembahasan ideal kisi.</p>

</details>
  <details>
  <summary><h3>D. Finite ideals principal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Finite ideals principal: contoh Tidak menggeneralisasi ke infinite lattice memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menggabungkan seluruh unsur I melalui berhingga join; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggabungkan seluruh unsur I melalui berhingga join dan hasil s∈I pada unit Finite ideals principal.</p>

  <h4>Poin bahasan</h4>
  <p>• menggabungkan seluruh unsur I melalui berhingga join; • hasil s∈I; • memperoleh I=↓s</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Finite ideals principal: menggabungkan seluruh unsur I melalui berhingga join. Notasi lokal: Berhingga ideal I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Join s seluruh members belongs I karena nonempty dan berhingga join closed. Contoh kerja: Tidak menggeneralisasi ke infinite lattice. 2) Semua members≤s,dan downward ketertutupan memberi seluruh↓s masuk I,sehingga I=↓s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0<a<1}, ideal I={0,a} memuat semua unsur di bawah anggotanya dan tertutup terhadap gabung berhingga. Gabung semua unsur I adalah a, sehingga I=↓a={x:x≤a}. Secara umum, ideal tak kosong dalam kisi berhingga memiliki gabung semua anggotanya dan menjadi ideal utama. Latihan: tulis ideal utama ↓1. Kunci: {0,a,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Finite ideals principal dibatasi pada • menggabungkan seluruh unsur I melalui berhingga join; • hasil s∈I; • memperoleh I=↓s. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15C; Pemakai: B33-15E; Keterkaitan: Pada B33-15E (Ideal lattice operations), pembaca perlu arbitrary intersections ideals memuat 0 pada berbatas L; bekal dari B33-15D ialah menggabungkan seluruh unsur I melalui berhingga join. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan ideal dan downset; George Grätzer, Lattice Theory: Foundation (2011), pembahasan ideal kisi.</p>

</details>
  <details>
  <summary><h3>E. Ideal lattice operations</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ideal lattice operations: Untuk infinite chain N0,ideal N0 sendiri bukan principal. Gunakan ilustrasi tersebut untuk arbitrary intersections ideals memuat 0 pada berbatas L; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat arbitrary intersections ideals memuat 0 pada berbatas L dan join generated gabungan pada unit Ideal lattice operations.</p>

  <h4>Poin bahasan</h4>
  <p>• arbitrary intersections ideals memuat 0 pada berbatas L; • join generated gabungan; • membedakan gabungan dan join</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Ideal lattice operations: arbitrary intersections ideals memuat 0 pada berbatas L. Notasi lokal: Ideals berbatas L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Arbitrary intersections contain0 dan closed downward/joins. Contoh kerja: arbitrary intersections ideals memuat0 pada berbatas L; join generated gabungan; membedakan gabungan dan join. 2) Batas atas terkecil family ideals ialah ideal generated gabungan;plain gabungan dapat gagal memuat cross joins.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arbitrary intersections ideals memuat0 pada berbatas L; join generated gabungan; membedakan gabungan dan join. Penyelesaian: Arbitrary intersections contain0 dan closed downward/joins. Pemeriksaan: Batas atas terkecil family ideals ialah ideal generated gabungan;plain gabungan dapat gagal memuat cross joins. Latihan: membedakan gabungan dan join. Latihan terhitung: pada rantai tiga unsur, gabungan ideal utama (↓a)∪(↓b) dengan a&lt;b sudah merupakan ideal, yaitu ↓b (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Ideal lattice operations: Untuk infinite chain N0,ideal N0 sendiri bukan principal. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15B, B33-15C, B33-15D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-15E tentang arbitrary intersections ideals memuat 0 pada berbatas L, subbab berikut B33-16A (Join-prime implies irreducible) mengerjakan memakai j=a∨b; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan ideal dan downset; George Grätzer, Lattice Theory: Foundation (2011), pembahasan ideal kisi.</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Join-irreducible dan join-prime</h2></summary>
  <p><strong>Catatan:</strong> Finite distributive case menghubungkan dua notions yang berbeda umum. Definisi Bab: j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b. Batas Bab: Finite L bounded; Boolean atom proof tetap32.</p>

  <details>
  <summary><h3>A. Join-prime implies irreducible</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Join-prime implies irreducible: contoh Converse butuh hypotheses tambahan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai j=a∨b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai j=a∨b dan primeness memberi j≤a atau b pada unit Join-prime implies irreducible.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai j=a∨b; • primeness memberi j≤a atau b; • kedua candidates≤j; • mendapat equality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen j≠0 join-irreducible jika j=a∨b memaksa j=a atau j=b; join-prime jika j≤a∨b memaksa j≤a atau j≤b. Pertanyaan yang dijawab pada unit Join-prime implies irreducible: memakai j=a∨b. Notasi lokal: j≠0 join-prime, j=a∨b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Prime property memberi j≤a atau j≤b. Contoh kerja: Converse butuh hypotheses tambahan. 2) Karena a,b≤j,antisimetri memberi j=a atau j=b,sehingga irreducible.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), j={1} adalah join-prime. Jika {1}⊆A∪B, maka 1 berada di A atau B; akibatnya {1}⊆A atau {1}⊆B. Jika j=A∨B, maka j≤A atau j≤B; karena A,B≤j, diperoleh j=A atau j=B. Jadi j join-irreducible. Latihan: apakah {1,2} join-irreducible? Kunci: tidak, sebab {1,2}={1}∪{2}.</p>

  <h4>Batas Cakupan</h4>
  <p>L berbatas, j≠0 join-prime; distributivity tidak diperlukan untuk implication ke irreducible.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-16B, B33-16C, B33-16D, B33-16E; Keterkaitan: Pada B33-16B (Cover criterion finite), pembaca perlu jika j punya unique lower cover c maka proper x kurang dari j berada≤c; bekal dari B33-16A ialah memakai j=a∨b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Cover criterion finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Cover criterion finite: Join-irreducible bukan hanya atom. Gunakan ilustrasi tersebut untuk jika j punya unique lower cover c maka proper x kurang dari j berada≤c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat jika j punya unique lower cover c maka proper x kurang dari j berada≤c dan j tidak join proper unsur pada unit Cover criterion finite.</p>

  <h4>Poin bahasan</h4>
  <p>• jika j punya unique lower cover c maka proper x kurang dari j berada≤c; • j tidak join proper unsur; • converse via join seluruh proper unsur</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Cover criterion finite: jika j punya unique lower cover c maka proper x kurang dari j berada≤c. Notasi lokal: Berhingga j unique lower cover c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap x kurang dari j extends maximal proper unsur di bawah j,yang harus c;join dua proper unsur≤c kurang dari j. Contoh kerja: jika j punya unique lower cover c maka proper x kurang dari j berada≤c; j tidak join proper unsur; converse via join seluruh proper unsur. 2) Converse:join semua proper unsur tetap kurang dari j bila irreducible,sehingga greatest proper c dan unique cover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, unsur a memiliki satu lower cover, yaitu 0. Setiap unsur yang lebih kecil dari a hanya 0; maka a tidak dapat ditulis sebagai gabung dua unsur yang keduanya lebih kecil. Jadi a join-irreducible. Sebaliknya, 1 memiliki lower cover a dan juga dapat ditulis 1=a∨1, tetapi definisi melarang faktor sama dengan 1. Latihan: apakah 0 join-irreducible? Kunci: tidak menurut konvensi yang mengecualikan bottom.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga berbatas, j≠0; join-irreducibility, tidak assume distributivity pada cover criterion. Batas khusus Cover criterion finite: Join-irreducible bukan hanya atom. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01D, B33-16A; Pemakai: B33-16C, B33-16E; Keterkaitan: Pada B33-16C (Decompose elements finite), pembaca perlu memakai induction berhingga lower interval; bekal dari B33-16B ialah jika j punya unique lower cover c maka proper x kurang dari j berada≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Decompose elements finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Decompose elements finite: contoh x=0 empty join; tidak perlu distributivity memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai induction berhingga lower interval; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai induction berhingga lower interval dan bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b&lt;x pada unit Decompose elements finite.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai induction berhingga lower interval; • bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b&lt;x; • induction terminate</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Decompose elements finite: memakai induction berhingga lower interval. Notasi lokal: x berhingga L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x=0,empty join;kalau irreducible,singleton decomposition. Contoh kerja: x=0 empty join; tidak perlu distributivity. 2) Otherwise x=a∨b dengan a,b&lt;x;induksi cardinality lower intervals memberi berhingga joins irreducibles.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), unsur {1,2,3} dapat diuraikan sebagai {1}∨{2}∨{3}. Setiap singleton adalah join-irreducible karena tidak dapat ditulis sebagai gabung dua subset proper yang lebih kecil darinya. Untuk kisi berhingga, uraikan unsur yang bukan join-irreducible menjadi gabung dua unsur lebih kecil; proses berakhir karena interval bawah berhingga. Latihan: uraikan {1,3}. Kunci: {1}∨{3}.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga berbatas; x=0 empty join; induksi berhingga lower interval, tanpa perlu distributivity.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16B; Pemakai: B33-16D, B33-16E; Keterkaitan: Pada B33-16D (Distributive memberi join-prime), pembaca perlu j≤a∨b⇒j=(j∧a)∨(j∧b); bekal dari B33-16C ialah memakai induction berhingga lower interval. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Distributive memberi join-prime</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Distributive memberi join-prime: Inilah input representasi berhingga distributif. Gunakan ilustrasi tersebut untuk j≤a∨b⇒j=(j∧a)∨(j∧b); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan join-irreducible menjadi join-prime dalam lattice distributif dengan isolasi peran distributivitas.</p>

  <h4>Poin bahasan</h4>
  <p>• j≤a∨b⇒j=(j∧a)∨(j∧b); • irreducible memaksa salah satu term j; • memperoleh prime</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Distributive memberi join-prime: j≤a∨b⇒j=(j∧a)∨(j∧b). Notasi lokal: j irreducible, L distributif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) j≤a∨b memberi j=j∧(a∨b)=(j∧a)∨(j∧b). Contoh kerja: j≤a∨b⇒j=(j∧a)∨(j∧b); irreducible memaksa salah satu term j; memperoleh prime. 2) Irreducibility memaksa satu term j,sehingga j≤a atau j≤b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam lattice distributive P({p, q}), atom {p} di bawah {p}∨{q} dan memenuhi {p}=({p}∧{p})∨({p}∧{q}), sehingga jatuh di salah satu suku. Latihan: Buktikan irreducible j≤a∨b memaksa j≤a atau j≤b dengan expanding j∧(a∨b), lalu bandingkan dengan atom M3.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga distributif dalam penggunaan berikut; implication ini memakai distributivity, bukan hanya finiteness. Batas khusus Distributive memberi join-prime: Inilah input representasi berhingga distributif. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16C; Pemakai: B33-16E; Keterkaitan: Pada B33-16E (Tandingan di M3), pembaca perlu membuktikan atom a irreducible di M3; bekal dari B33-16D ialah j≤a∨b⇒j=(j∧a)∨(j∧b). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Tandingan di M3</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Tandingan di M3: contoh Struktur atom dan prime jangan disamakan umum memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membuktikan atom a irreducible di M3; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan atom a irreducible di M3 dan menulis a≤b∨c=1 tanpa a≤b atau a≤c pada unit Tandingan di M3.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan atom a irreducible di M3; • menulis a≤b∨c=1 tanpa a≤b atau a≤c; • menyimpulkan irreducible tidak selalu join-prime</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Tandingan di M3: membuktikan atom a irreducible di M3. Notasi lokal: M3 atom-atom berbeda a, b, c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a join-irreducible karena proper lowers hanya0. Contoh kerja: Struktur atom dan prime jangan disamakan umum. 2) a≤b∨c=1 tetapi a tidak≤b,c,sehingga bukan join-prime.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, atom a join-irreducible karena unsur di bawahnya hanya 0 dan a. Namun a≤b∨c=1, sementara a tidak ≤b dan tidak ≤c karena ketiga atom saling tidak sebanding. Jadi a bukan join-prime. Latihan: apakah setiap join-prime selalu join-irreducible? Kunci: ya, pada setiap kisi; implikasinya dibuktikan dari definisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Model M3 nondistributive, tidak memakai prime lemma distributif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16B, B33-16C, B33-16D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-16E tentang membuktikan atom a irreducible di M3, subbab berikut B33-17A (Map ke downsets) mengerjakan tetapkan Φ(x)={j∈J:j≤x}; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Representasi finite distributive oleh downsets</h2></summary>
  <p><strong>Catatan:</strong> Downsets di poset irreducibles berbeda dari ideals lattice asal. Definisi Bab: J=J(L) poset join-irreducibles; O(J) semua downsets, meet∩, join∪; L finite distributive. Batas Bab: Ini Birkhoff finite proof lokal, bukan Boolean classification32 atau representation infinite.</p>

  <details>
  <summary><h3>A. Map ke downsets</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Map ke downsets: Chain3 mempunyai J={a,1} berurutan. Gunakan ilustrasi tersebut untuk tetapkan Φ(x)={j∈J:j≤x}; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun embedding kisi distributif berhingga ke downsets join-irreducibles dan membuktikan injektivitasnya.</p>

  <h4>Poin bahasan</h4>
  <p>• tetapkan Φ(x)={j∈J:j≤x}; • downward dalam J; • memakai decomposition x untuk injectivity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kisi distributif berhingga L, poset J(L) memuat elemen join-irreducible; O(J) adalah himpunan semua downset dengan temu irisan dan gabung union. Pertanyaan yang dijawab pada unit Map ke downsets: tetapkan Φ(x)={j∈J:j≤x}. Notasi lokal: L berhingga distributif, J=J(L), Φx={j≤x}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika i≤j≤x dengan i,j∈J,maka i∈Φx,jadi downset. Contoh kerja: tetapkan Φ(x)={j∈J:j≤x}; downward dalam J; memakai decomposition x untuk injectivity. 2) Decomposition x=∨Φx memberi equality images imply equality x,sehingga injective.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk chain 0&lt;a&lt;1, himpunan J={a, 1} memberi Φ(0)=∅, Φ(a)={a}, Φ(1)={a, 1}, semuanya downsets di J. Latihan: Buktikan jika j∈Φ(x) dan i≤j dengan i∈J maka i∈Φ(x), lalu gunakan dekomposisi irreducible untuk injeksi.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga distributif; finiteness untuk dekomposisi sebagai join irreducibles dan distributivitas untuk preservation join berikutnya. Batas khusus Map ke downsets: Chain3 mempunyai J={a,1} berurutan. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-17B, B33-17C, B33-17D, B33-17E; Keterkaitan: Pada B33-17B (Preserve meet dan join), pembaca perlu meet criterion langsung; bekal dari B33-17A ialah tetapkan Φ(x)={j∈J:j≤x}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Preserve meet dan join</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Preserve meet dan join: contoh Di M3 join-prime gagal sehingga map tidak menjaga join memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk meet criterion langsung; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan preservation temu dan join peta irreducible dengan memisahkan peran batas dan join-primality.</p>

  <h4>Poin bahasan</h4>
  <p>• meet criterion langsung; • join-prime memberi join gabungan; • memperoleh lattice hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Preserve meet dan join: meet criterion langsung. Notasi lokal: Φ(x∧y), Φ(x∨y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) j≤meet iff j≤x dan j≤y,sehingga irisan. Contoh kerja: Di M3 join-prime gagal sehingga map tidak menjaga join. 2) Distributif irreducible⇒prime memberi j≤join iff salah satu,sehingga gabungan dan hom property.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada chain empat elemen 0&lt;a&lt;b&lt;1, Φ(a)∩Φ(b)={a}=Φ(a∧b) dan Φ(a)∪Φ(b)={a, b}=Φ(a∨b). Latihan: Untuk x, y tidak harus comparable, buktikan preservation join memakai lemma join-prime dan jelaskan mengapa bukti temu tidak memerlukan lemma itu.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga distributif pada arah join; argumen temu masih sah untuk irreducibles pada lattice yang lebih umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A; Pemakai: B33-17C, B33-17D, B33-17E; Keterkaitan: Pada B33-17C (Surjectivity downsets), pembaca perlu untuk D downset ambil x=∨D; bekal dari B33-17B ialah meet criterion langsung. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Surjectivity downsets</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Surjectivity downsets: D empty menghasilkan x=0. Gunakan ilustrasi tersebut untuk untuk D downset ambil x=∨D; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk D downset ambil x=∨D dan setiap j≤x berada≤salah satu d∈D oleh berhingga join-prime pada unit Surjectivity downsets.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk D downset ambil x=∨D; • setiap j≤x berada≤salah satu d∈D oleh berhingga join-prime; • downward memberi j∈D</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Surjectivity downsets: untuk D downset ambil x=∨D. Notasi lokal: D downset J, x=∨D. L berhingga distributif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) D⊆Φx;untuk j≤x,berhingga join-primality memberi j≤d salah satu d∈D. Contoh kerja: untuk D downset ambil x=∨D; setiap j≤x berada≤salah satu d∈D oleh berhingga join-prime; downward memberi j∈D. 2) Downward ketertutupan memaksa j∈D;D=∅ gives x=0 tanpa irreducibles below0,sehingga onto.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil downset D={a, b} dalam J(chain4)={a, b, 1}; join D=b dan Φ(b)={a, b} sehingga D diperoleh kembali. Latihan: Buktikan Φ(∨D)⊆D untuk downset D umum melalui finite join-primality, lalu tangani D=∅ secara terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga distributif; join D berhingga dan join kosong 0; frasa berhingga distributif merupakan hipotesis pokok. Batas khusus Surjectivity downsets: D empty menghasilkan x=0.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B; Pemakai: B33-17D, B33-17E; Keterkaitan: Pada B33-17D (Isomorphism dan ukuran contoh), pembaca perlu menggabungkan invers maps; bekal dari B33-17C ialah untuk D downset ambil x=∨D. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Isomorphism dan ukuran contoh</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Isomorphism dan ukuran contoh: contoh Kisi distributif berhingga tidak harus ukuran power2 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menggabungkan invers maps; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung representasi berhingga pada contoh dan membedakan banyak downsets dari banyak seluruh subsets.</p>

  <h4>Poin bahasan</h4>
  <p>• menggabungkan invers maps; • menghitung downset pada rantai dua unsur J(C₃) berjumlah 3; • merekonstruksi chain3</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Isomorphism dan ukuran contoh: menggabungkan invers maps. Notasi lokal: L=C3={0&lt;a&lt;1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) J={a,1} chain dan downsets∅,{a},{a,1}. Contoh kerja: Kisi distributif berhingga tidak harus ukuran power2. 2) Join invers memberi 0,a,1;Φ dan invers preserve operations,menunjukkan size3,bukan wajib power2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Chain tiga elemen mempunyai tepat tiga downset pada poset unsur gabung-irreducibel, bukan empat, karena subset {1} menghilangkan predecessor a. Latihan: Tuliskan inverse join untuk ketiga downsets itu lalu verifikasi komposisi kedua maps pada setiap elemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh chain3 dengan J berurutan dua titik; tidak mengganti domain invers dengan powerset arbitrary J.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B, B33-17C; Pemakai: B33-17E; Keterkaitan: Pada B33-17E (Boolean sebagai kasus khusus), pembaca perlu jika J antichain maka setiap subset downset; bekal dari B33-17D ialah menggabungkan invers maps. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Boolean sebagai kasus khusus</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Boolean sebagai kasus khusus: Tidak membuktikan ulang classification Boolean berhingga. Gunakan ilustrasi tersebut untuk jika J antichain maka setiap subset downset; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kasus Boolean dalam representasi berhingga distributif melalui antichain irreducibles.</p>

  <h4>Poin bahasan</h4>
  <p>• jika J antichain maka setiap subset downset; • O(J)=P(J); • merujuk equivalence Boolean32 untuk kesimpulan complement</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Boolean sebagai kasus khusus: jika J antichain maka setiap subset downset. Notasi lokal: J antichain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Semua subsets J downward closed sehingga O(J)=P(J). Contoh kerja: jika J antichain maka setiap subset downset; O(J)=P(J); merujuk equivalence Boolean32 untuk kesimpulan complement. 2) Representation berhingga distributif mengidentifikasi L dengan powerset;Kesetaraan Boolean/complement mengikuti Buku32,tanpa ulang classification.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika J terdiri atas dua titik incomparable p, q, semua subsets downsets sehingga O(J) mempunyai empat elemen dan complement set biasa tersedia. Latihan: Bandingkan dengan J chain dua titik dan jelaskan mengapa subset singleton atas tidak lagi downset.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhingga; equivalence Boolean lengkap menjadi bekal Buku32, bukan pembuktian ulang classification di unit ini. Batas khusus Boolean sebagai kasus khusus: Tidak membuktikan ulang classification Boolean berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12E, B33-17A, B33-17B, B33-17C, B33-17D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-17E tentang jika J antichain maka setiap subset downset, subbab berikut B33-18A (Finite lattice complete) mengerjakan berhingga subset join ditentukan associativity; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Complete lattice dan arbitrary bounds</h2></summary>
  <p><strong>Catatan:</strong> Complete berarti semua subsets, bukan sekadar bounded. Definisi Bab: L complete bila sup S dan inf S ada untuk setiap S⊆L, termasuk kosong. Batas Bab: Set-sized orders saja; tanpa ordinal/kardinal course.</p>

  <details>
  <summary><h3>A. Finite lattice complete</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Finite lattice complete: Berhingga nonempty lattice selalu berbatas complete. Gunakan ilustrasi tersebut untuk berhingga subset join ditentukan associativity; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat berhingga subset join ditentukan associativity dan empty join bottom berhingga L pada unit Finite lattice complete.</p>

  <h4>Poin bahasan</h4>
  <p>• berhingga subset join ditentukan associativity; • empty join bottom berhingga L; • dual gives all infima</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi lengkap menyediakan supremum dan infimum bagi setiap S⊆L, termasuk himpunan kosong. Pertanyaan yang dijawab pada unit Finite lattice complete: berhingga subset join ditentukan associativity. Notasi lokal: Berhingga nonempty L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Binary associativity memberi join/meet setiap nonempty berhingga subset. Contoh kerja: berhingga subset join ditentukan associativity; empty join bottom berhingga L; dual gives all infima. 2) Bottom/top dari join/meet seluruh berhingga L memberi empty cases;semua subsets berhingga,sehingga complete.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berhingga nonempty lattice selalu berbatas complete. Q∩[0, 1] berbatas lattice dengan min/max, tetapi rationals q²&lt;1/2 tidak punya rational supremum. Sebaliknya powerset N complete dengan arbitrary unions/intersections. Binary pair bounds tidak menjamin bounds semua subsets. Penyelesaian: Binary associativity memberi join/meet setiap nonempty berhingga subset. Pemeriksaan: Bottom/top dari join/meet seluruh berhingga L memberi empty cases;semua subsets berhingga,sehingga complete. Latihan: dual gives all infima.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga nonempty lattice; bottom/top dibangun dengan iterated berhingga bounds. Batas khusus Finite lattice complete: Berhingga nonempty lattice selalu berbatas complete. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-18B, B33-18C, B33-18D, B33-18E; Keterkaitan: Pada B33-18B (Powerset complete), pembaca perlu gabungan arbitrary family least upper; bekal dari B33-18A ialah berhingga subset join ditentukan associativity. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>B. Powerset complete</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Powerset complete: Ini struktur order,bukan logical bentuk normal. Gunakan ilustrasi tersebut untuk gabungan arbitrary family least upper; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan inclusion membuktikan arbitrary gabungan batas atas terkecil dan irisan batas bawah terbesar dan memeriksa alasannya pada “Powerset complete”.</p>

  <h4>Poin bahasan</h4>
  <p>• gabungan arbitrary family least upper; • irisan arbitrary family greatest lower; • empty irisan universe</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Powerset complete: gabungan arbitrary family least upper. Notasi lokal: P(X), family Ai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Set inclusion membuktikan arbitrary gabungan batas atas terkecil dan irisan batas bawah terbesar. Contoh kerja: gabungan arbitrary family least upper; irisan arbitrary family greatest lower; empty irisan universe. 2) Empty family gabungan∅ dan irisan X,sehingga seluruh subset families terlayani.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P(U), U={1,2,3}, ambil keluarga F={{1},{1,2}}. Gabung seluruh anggota F adalah {1,2}, batas atas terkecil; irisannya {1}, batas bawah terbesar. Untuk keluarga kosong, gabungnya ∅ (bottom) dan irisannya U (top). Latihan: tentukan gabung dan irisan {{2},{2,3}}. Kunci: {2,3} dan {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>L=P(X), X arbitrary set; families boleh empty; universe untuk empty irisan tetap X. Batas khusus Powerset complete: Ini struktur order,bukan logical bentuk normal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03E, B33-18A; Pemakai: B33-18C, B33-18D, B33-18E; Keterkaitan: Pada B33-18C (Bounded tetapi tidak complete), pembaca perlu mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; bekal dari B33-18B ialah gabungan arbitrary family least upper. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>C. Bounded tetapi tidak complete</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Bounded tetapi tidak complete: contoh Memakai density Q dan irrationality√2 sebagai bekal,bukan analisis baru memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil Q∩[0, 1], S={q:q² kurang dari 1/2} dan supremum real irrational pada unit Bounded tetapi tidak complete.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}; • supremum real irrational; • tidak ada least rational upper</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Bounded tetapi tidak complete: mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}. Notasi lokal: L=Q∩[0, 1], S={q∈L:q² kurang dari 1/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) S berbatas rational upper1 tetapi real supremum1/√2 irrational. Contoh kerja: Memakai density Q dan irrationality√2 sebagai bekal,bukan analisis baru. 2) Density Q membuat setiap rational batas atas mempunyai strictly smaller rational batas atas,sehingga tidak ada least.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L=ℚ∩[0,1] adalah kisi berbatas dengan temu minimum dan gabung maksimum. Ambil S={q∈L:q²<1/2}. Batas atas rasional S mendekati √(1/2), tetapi nilai itu irasional; tidak ada supremum S di L. Jadi L tidak lengkap. Latihan: apakah setiap subset L memiliki infimum? Kunci: tidak; misalnya dual subset yang tidak memiliki infimum rasional juga dapat dibangun.</p>

  <h4>Batas Cakupan</h4>
  <p>L berbatas infinite lattice; bekal density Q dan irrationality√2, tanpa assume complete.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B; Pemakai: B33-18D, B33-18E; Keterkaitan: Pada B33-18D (Sup semua memberi inf), pembaca perlu definisikan inf S=sup lowerbounds(S); bekal dari B33-18C ialah mengambil Q∩[0, 1], S={q:q² kurang dari 1/2}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>D. Sup semua memberi inf</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Sup semua memberi inf: Existence semua sups sudah cukup complete. Gunakan ilustrasi tersebut untuk definisikan inf S=sup lowerbounds(S); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat definisikan inf S=sup lowerbounds(S) dan periksa lower dan greatest pada unit Sup semua memberi inf.</p>

  <h4>Poin bahasan</h4>
  <p>• definisikan inf S=sup lowerbounds(S); • periksa lower dan greatest; • kosong menangani top</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Sup semua memberi inf: definisikan inf S=sup lowerbounds(S). Notasi lokal: All subsets L have sup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Let T=lowerbounds S,m=sup T;setiap s∈S upper T,sehingga m≤s. Contoh kerja: definisikan inf S=sup lowerbounds(S); periksa lower dan greatest; kosong menangani top. 2) Maka m lower S dan dominates every batas bawah,sehingga inf S=m;empty S menghasilkan top=sup L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0<a<1}, setiap subset memiliki supremum dan infimum: misalnya sup{0,a}=a dan inf{a,1}=a; sup∅=0 serta inf∅=1. Ini menunjukkan kelengkapan pada kisi berhingga yang memiliki batas bawah dan atas. Latihan: tentukan sup{a,1}. Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>L set-sized order dengan supremum setiap subset termasuk empty; infimum diturunkan, bukan diasumsikan. Batas khusus Sup semua memberi inf: Existence semua sups sudah cukup complete.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B, B33-18C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-18D tentang definisikan inf S=sup lowerbounds(S), subbab berikut B33-18E (Lattice infinite tanpa bounds) mengerjakan Z dengan min/max memiliki semua binary operations; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>E. Lattice infinite tanpa bounds</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Lattice infinite tanpa bounds: Tidak menyamakan berhingga pair completeness dengan arbitrary completeness. Gunakan ilustrasi tersebut untuk Z dengan min/max memiliki semua binary operations; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat Z dengan min/max memiliki semua binary operations dan tidak punya sup Z pada unit Lattice infinite tanpa bounds.</p>

  <h4>Poin bahasan</h4>
  <p>• Z dengan min/max memiliki semua binary operations; • tidak punya sup Z; • bukan complete</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Lattice infinite tanpa bounds: Z dengan min/max memiliki semua binary operations. Notasi lokal: Z usual order.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Min/max setiap berhingga pair memberi lattice. Contoh kerja: Z dengan min/max memiliki semua binary operations; tidak punya sup Z; bukan complete. 2) Tidak ada batas atas seluruh Z,sehingga sup Z tidak exist;binary lattice tidak complete.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ dengan urutan biasa, setiap pasangan memiliki temu min(m,n) dan gabung max(m,n), sehingga ℤ adalah kisi. Namun ℤ tidak memiliki unsur terbesar; seluruh ℤ tidak mempunyai supremum di dalam ℤ. Maka kisi ini tidak lengkap. Latihan: apakah subset {2,5} memiliki supremum? Kunci: ya, yaitu 5; kegagalan kelengkapan muncul pada subset tertentu seperti ℤ sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>L=Z usual order; binary min/max exist, tetapi tidak ada batas atas Z. Batas khusus Lattice infinite tanpa bounds: Tidak menyamakan berhingga pair completeness dengan arbitrary completeness.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B, B33-18C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-18E tentang Z dengan min/max memiliki semua binary operations, subbab berikut B33-19A (Uji tiga conditions closure) mengerjakan memeriksa monotonicity, extensive, idempotence terpisah; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
</details>
<details>
<summary><h2>Bab 19: Closure operator dan fixed elements</h2></summary>
  <p><strong>Catatan:</strong> Closed elements complete dengan join yang mungkin berubah. Definisi Bab: c:L→L monotone, extensive x≤cx, idempotent c²=c; L complete. Batas Bab: Closed subposet belum tentu sublattice dengan inherited join.</p>

  <details>
  <summary><h3>A. Uji tiga conditions closure</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Uji tiga conditions closure: contoh Saturation oleh equivalence relation contoh ketertutupan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa monotonicity, extensive, idempotence terpisah; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa monotonicity, extensive, idempotence terpisah dan memberi failure witness pada unit Uji tiga conditions closure.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa monotonicity, extensive, idempotence terpisah; • memberi failure witness; • memakai berhingga powerset</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator penutupan c:L→L monoton, ekstensif (x≤c(x)), dan idempoten (c²=c); elemen tetap memenuhi c(x)=x. Pertanyaan yang dijawab pada unit Uji tiga conditions closure: memeriksa monotonicity, extensive, idempotence terpisah. Notasi lokal: c:P(X)→P(X) saturation equivalence.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) A⊆cA dan A⊆B gives every class meeting A also meeting B,sehingga monotone. Contoh kerja: Saturation oleh equivalence relation contoh ketertutupan. 2) Saturating gabungan full classes lagi tidak menambah unsur,sehingga idempotent;uji ketiga conditions terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saturation oleh equivalence relation contoh ketertutupan. Saturation c pada X={a, b, c} dengan classes{a, b}, {c} memberi c({a})={a, b}, c({b, c})=X. Fixed sets∅, {a, b}, {c}, X. Test c²=c dan monotonicity sebelum memakai complete closed-set lattice. Penyelesaian: A⊆cA dan A⊆B gives every class meeting A also meeting B,sehingga monotone. Pemeriksaan: Saturating gabungan full classes lagi tidak menambah unsur,sehingga idempotent;uji ketiga conditions terpisah. Latihan: memakai berhingga powerset.</p>

  <h4>Batas Cakupan</h4>
  <p>L set-sized kisi lengkap; c monotone, extensive, idempotent; closed joins dihitung dengan ketertutupan ordinary join.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-19B, B33-19C, B33-19D, B33-19E; Keterkaitan: Pada B33-19B (Fixed elements closed meets), pembaca perlu untuk family closed xi, c(∧xi)≤cxi=xi; bekal dari B33-19A ialah memeriksa monotonicity, extensive, idempotence terpisah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>B. Fixed elements closed meets</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Fixed elements closed meets: Empty meet top juga fixed. Gunakan ilustrasi tersebut untuk untuk family closed xi, c(∧xi)≤cxi=xi; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk family closed xi, c(∧xi)≤cxi=xi dan extensive memberi reverse bound pada unit Fixed elements closed meets.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk family closed xi, c(∧xi)≤cxi=xi; • extensive memberi reverse bound; • all meet fixed</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Fixed elements closed meets: untuk family closed xi, c(∧xi)≤cxi=xi. Notasi lokal: xi fixed c, m=∧i xi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Monotonicity memberi cm≤cxi=xi setiap i,sehingga cm≤m. Contoh kerja: untuk family closed xi,c(∧xi)≤cxi=xi; extensive memberi reverse bound; all meet fixed. 2) Extensivity memberi m≤cm,sehingga m fixed;empty meet top juga fixed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2}), definisikan c(X)=X∪{1}. Himpunan tetapnya adalah { {1}, {1,2} }. Irisan keduanya {1} tetap; irisan keluarga kosong adalah {1,2}, juga tetap. Secara umum, jika setiap Xᵢ tetap, maka c(∩Xᵢ)⊆c(Xᵢ)=Xᵢ untuk semua i; ekstensivitas memberi kesamaan. Latihan: tentukan c(∅). Kunci: {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Fixed elements closed meets: Empty meet top juga fixed. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A; Pemakai: B33-19C, B33-19D, B33-19E; Keterkaitan: Pada B33-19C (Join closed elements), pembaca perlu tetapkan join_c xi=c(∨xi); bekal dari B33-19B ialah untuk family closed xi, c(∧xi)≤cxi=xi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>C. Join closed elements</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Join closed elements: Subspace ketertutupan span:gabungan dua lines belum subspace. Gunakan ilustrasi tersebut untuk tetapkan join_c xi=c(∨xi); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat tetapkan join_c xi=c(∨xi) dan closed dan least upper among closed pada unit Join closed elements.</p>

  <h4>Poin bahasan</h4>
  <p>• tetapkan join_c xi=c(∨xi); • closed dan least upper among closed; • membedakan ordinary join</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Join closed elements: tetapkan join_c xi=c(∨xi). Notasi lokal: j=c(∨i xi), xi fixed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Idempotence memberi cj=j dan xi≤j. Contoh kerja: tetapkan join_c xi=c(∨xi); closed dan least upper among closed; membedakan ordinary join. 2) Fixed batas atas y memberi∨xi≤y,lalu j≤cy=y,sehingga least upper di closed subposet,bukan inherited join selalu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2,3}), definisikan penutupan c(X)=X∪{3} jika {1,2}⊆X, dan c(X)=X selain itu. Himpunan {1} dan {2} tertutup, tetapi gabungan biasa {1,2} tidak tertutup; gabung dalam kisi himpunan tertutup adalah c({1,2})={1,2,3}. Latihan: hitung gabung tertutup {1} dan {2}. Kunci: {1,2,3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Join closed elements: Subspace ketertutupan span:gabungan dua lines belum subspace.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B; Pemakai: B33-19D, B33-19E; Keterkaitan: Pada B33-19D (Closed-set reconstruction), pembaca perlu dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets; bekal dari B33-19C ialah tetapkan join_c xi=c(∨xi). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>D. Closed-set reconstruction</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Closed-set reconstruction: Moore family berhingga sebagai model,tanpa topology axioms. Gunakan ilustrasi tersebut untuk dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets dan cek conditions pada unit Closed-set reconstruction.</p>

  <h4>Poin bahasan</h4>
  <p>• dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets; • cek conditions; • fixed family sama</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Closed-set reconstruction: dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets. Notasi lokal: M⊆L closed arbitrary meets, top∈M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Define cx=∧{m∈M:x≤m};meet closed membuat cx∈M dan x≤cx. Contoh kerja: dari family closed under arbitrary intersections termasuk top,tetapkan c(x)=meet closed supersets; cek conditions; fixed family sama. 2) Inclusion candidate sets memberi monotone;cx already M memberi c(cx)=cx dan fixed family exactly M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2}), ambil keluarga tertutup F={∅,{1},{1,2}}. Definisikan c(X) sebagai irisan semua anggota F yang memuat X. Maka c(∅)=∅, c({1})={1}, c({2})={1,2}, dan c({1,2})={1,2}. Pemetaan ini ekstensif, monoton, dan idempoten; himpunan tetapnya tepat F. Latihan: hitung c({2}). Kunci: {1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Closed-set reconstruction: Moore family berhingga sebagai model,tanpa topology axioms.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B, B33-19C; Pemakai: B33-19E; Keterkaitan: Pada B33-19E (Image versus fixed), pembaca perlu c²=c memberi image⊆fixed; bekal dari B33-19D ialah dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
  <details>
  <summary><h3>E. Image versus fixed</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Image versus fixed: Projection-like idempotence bukan linear projection umum. Gunakan ilustrasi tersebut untuk c²=c memberi image⊆fixed; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat c²=c memberi image⊆fixed dan fixed x=cx memberi reverse pada unit Image versus fixed.</p>

  <h4>Poin bahasan</h4>
  <p>• c²=c memberi image⊆fixed; • fixed x=cx memberi reverse; • identify image; • memperoleh induced kisi lengkap</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Image versus fixed: c²=c memberi image⊆fixed. Notasi lokal: c operator penutupan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) y=cx implies cy=c²x=cx=y,sehingga image⊆fixed. Contoh kerja: c²=c memberi image⊆fixed; fixed x=cx memberi reverse; identify image; memperoleh induced kisi lengkap. 2) y fixed implies y=cy∈image,sehingga equality;closed lattice operations memakai meet dan ketertutupan join.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk c(X)=X∪{1} pada P({1,2}), citra c adalah {{1},{1,2}}. Kedua himpunan itu tepat titik tetap karena c(Y)=Y jika dan hanya jika 1∈Y. Jadi Im(c)=Fix(c). Dengan urutan inklusi, keduanya membentuk kisi lengkap dua unsur. Latihan: apakah ∅ berada dalam citra c? Kunci: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Image versus fixed: Projection-like idempotence bukan linear projection umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B, B33-19C, B33-19D; Pemakai: B33-20D; Keterkaitan: Pada B33-20D (Image-preimage saturation), pembaca perlu untuk set map u:X→Y, c(A)=u⁻¹(u(A)); bekal dari B33-19E ialah c²=c memberi image⊆fixed. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), pembahasan kisi lengkap dan operator penutupan.</p>

</details>
</details>
<details>
<summary><h2>Bab 20: Galois connection order</h2></summary>
  <p><strong>Catatan:</strong> Adjunction order memberi closure, bukan teori Galois field Buku21. Definisi Bab: f:P→Q, g:Q→P monotone, f(x)≤y iff x≤g(y); unit x≤gf(x), counit fg(y)≤y. Batas Bab: Galois connection monotone convention, bukan antitone convention yang dicampur.</p>

  <details>
  <summary><h3>A. Membuktikan adjunction</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Membuktikan adjunction: contoh Direct image u_!:P(X)→P(Y) left adjoint invers image u⁻¹ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa dua implications untuk arbitrary x, y; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan adjunction image-preimage dan menurunkan unit serta counit dengan domains yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa dua implications untuk arbitrary x, y; • menulis domains; • memperoleh unit dan counit</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Koneksi Galois terdiri dari peta monoton f:P→Q dan g:Q→P dengan f(x)≤y jika dan hanya jika x≤g(y); unit dan counit mengikuti ekuivalensi ini. Pertanyaan yang dijawab pada unit Membuktikan adjunction: memeriksa dua implications untuk arbitrary x, y. Notasi lokal: f:P→Q, g:Q→P adjoints.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji f(x)≤y iff x≤g(y);substitusi y=fx memberi unit x≤gfx. Contoh kerja: Direct image u_!:P(X)→P(Y) left adjoint invers image u⁻¹. 2) Substitusi x=gy memberi counit fgy≤y;direct-image/preimage follows membership.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u:{p, q, r}→{0, 1} dengan up=uq=0, ur=1, diperoleh u({p})⊆{0} dan {p}⊆u⁻¹({0})={p, q}, sesuai adjunction. Latihan: Buktikan kedua arah u(A)⊆B iff A⊆u⁻¹(B) dengan membership arbitrary, bukan hanya contoh singleton.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua maps monoton dengan konvensi adjunction searah; tidak memakai konvensi antitone dari teori Galois lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-20B, B33-20C, B33-20D, B33-20E; Keterkaitan: Pada B33-20B (Left preserves joins), pembaca perlu f(sup xi)≤y iff semua fxi≤y; bekal dari B33-20A ialah memeriksa dua implications untuk arbitrary x, y. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>B. Left preserves joins</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Left preserves joins: Right adjoint dual preserves meets. Gunakan ilustrasi tersebut untuk f(sup xi)≤y iff semua fxi≤y; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan left adjoint menjaga semua joins yang ada dan menyatakan teorema dual right adjoint.</p>

  <h4>Poin bahasan</h4>
  <p>• f(sup xi)≤y iff semua fxi≤y; • universal property memberi f(sup)=sup fxi; • menyatakan existing bounds</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Left preserves joins: f(sup xi)≤y iff semua fxi≤y. Notasi lokal: s=sup xi existing in P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(s) upper each fxi by monotonicity. Contoh kerja: f(sup xi)≤y iff semua fxi≤y; universal property memberi f(sup)=sup fxi; menyatakan existing bounds. 2) Jika y upper all fxi,adjunction memberi xi≤gy semua i,maka s≤gy dan fs≤y,sehingga fs=sup fxi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Direct image u! pada u:{p, q, r}→{0, 1}, up=uq=0, ur=1 mengirim union {p}∪{r} ke {0, 1}, sama dengan union dua citra. Latihan: Turunkan preservation join arbitrary left adjoint dari universal upper-bound kriteria dan tangani keluarga kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Supremum pada domain harus exist; preservation menghasilkan supremum pada kodomain, bukan mengasumsikan semua poset complete. Batas khusus Left preserves joins: Right adjoint dual preserves meets. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A; Pemakai: B33-20C; Keterkaitan: Pada B33-20C (Composite gf closure), pembaca perlu unit memberi extensive; bekal dari B33-20B ialah f(sup xi)≤y iff semua fxi≤y. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>C. Composite gf closure</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Composite gf closure: fg interior contractive,idempotent. Gunakan ilustrasi tersebut untuk unit memberi extensive; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ketertutupan gf dan interior fg dari unit-counit tanpa mengasumsikan kedua maps saling invers.</p>

  <h4>Poin bahasan</h4>
  <p>• unit memberi extensive; • maps monotone; • counit dan unit memberi gfgf=gf; • memperoleh ketertutupan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Composite gf closure: unit memberi extensive. Notasi lokal: c=gf, i=fg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Unit gives x≤cx,c monotone;apply g pada counit untuk c²x≤cx. Contoh kerja: unit memberi extensive; maps monotone; counit dan unit memberi gfgf=gf; memperoleh ketertutupan. 2) Unit pada cx gives reverse,sehingga ketertutupan;dual reasoning memberi i contractive idempotent interior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada adjunction direct-image/preimage di atas, gf({q})={p, q} dan gf(gf({q}))={p, q} sehingga komposisinya idempoten. Latihan: Gunakan unit x≤gfx dan counit fgy≤y untuk membuktikan dua inequalities gfgfx≤gfx dan kebalikannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Komposisi harus sesuai domain:gf:P→P, fg:Q→Q; tidak tertukar saat idempotence dibuktikan. Batas khusus Composite gf closure: fg interior contractive,idempotent.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A, B33-20B; Pemakai: B33-20D; Keterkaitan: Pada B33-20D (Image-preimage saturation), pembaca perlu untuk set map u:X→Y, c(A)=u⁻¹(u(A)); bekal dari B33-20C ialah unit memberi extensive. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>D. Image-preimage saturation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Image-preimage saturation: u(a)=u(b) memaksa a,b muncul bersama pada closed subset. Gunakan ilustrasi tersebut untuk untuk set map u:X→Y, c(A)=u⁻¹(u(A)); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketertutupan saturation dan mengkarakterisasi fixed subsets sebagai gabungan fibers peta himpunan.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk set map u:X→Y, c(A)=u⁻¹(u(A)); • fibers gabungan description; • fixed sets saturated</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Image-preimage saturation: untuk set map u:X→Y, c(A)=u⁻¹(u(A)). Notasi lokal: u:X→Y, cA=u⁻¹u(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x∈cA iff ada a∈A dengan ux=ua,jadi cA gabungan fibers meeting A. Contoh kerja: untuk set map u:X→Y,c(A)=u⁻¹(u(A)); fibers gabungan description; fixed sets saturated. 2) Saturated sets precisely unions fibers dan c(cA)=cA;example two points same image harus muncul bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u:{a, b, c, d}→{1, 2}, ua=ub=1, uc=ud=2, saturation c({b, c})=u⁻¹u({b, c})={a, b, c, d}. Latihan: Daftarkan seluruh fixed subsets c dan tunjukkan bahwa masing-masing merupakan union fibers u.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain dan kodomain contoh berhingga tetapi formula berlaku untuk peta himpunan umum; fiber kosong bukan subset domain baru. Batas khusus Image-preimage saturation: u(a)=u(b) memaksa a,b muncul bersama pada closed subset.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19E, B33-20A, B33-20C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-20D tentang untuk set map u:X→Y, c(A)=u⁻¹(u(A)), subbab berikut B33-20E (Adjoint uniqueness) mengerjakan bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>E. Adjoint uniqueness</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Adjoint uniqueness: Right adjoint unique on given orders. Gunakan ilustrasi tersebut untuk bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan uniqueness right adjoint pada sepasang orders yang telah ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <p>• bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; • choose x=gy dan g′y; • memakai antisimetri</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Adjoint uniqueness: bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x. Notasi lokal: g, g′ right adjoints same f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk setiap x,x≤gy iff fx≤y iff x≤g′y. Contoh kerja: bila g,g′ right adjoints f,maka x≤gy iff x≤g′y untuk semua x; choose x=gy dan g′y; memakai antisimetri. 2) Ambil x=gy dan x=g′y memberi two inequalities,sehingga equality tiap y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Identity f pada chain {0&lt;1&lt;2} mempunyai right adjoint g=identity sebab fx≤y iff x≤y; mengganti g(1)=2 merusak equivalence pada x=2, y=1. Latihan: Andaikan g dan h right adjoints f, substitusikan x=gy serta x=hy untuk membuktikan gy=hy.</p>

  <h4>Batas Cakupan</h4>
  <p>f serta kedua orders tetap; uniqueness tidak menyatakan right adjoint selalu ada. Batas khusus Adjoint uniqueness: Right adjoint unique on given orders.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-20E tentang bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x, subbab berikut B33-21A (Prefixed set nonempty) mengerjakan top selalu di P; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
</details>
<details>
<summary><h2>Bab 21: Fixed point monotone pada complete lattice</h2></summary>
  <p><strong>Catatan:</strong> Tarski existence tidak memerlukan continuity atau numerical contraction. Definisi Bab: f:L→L monotone, L complete; P={x:f(x)≤x}, μ=∧P; Q={x:x≤f(x)}. Batas Bab: Iterasi finite hanya finite L; tidak memakai transfinite iteration.</p>

  <details>
  <summary><h3>A. Prefixed set nonempty</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Prefixed set nonempty: Ini pertama kali memperlihatkan μ prefixed. Gunakan ilustrasi tersebut untuk top selalu di P; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat top selalu di P dan inf P ada pada unit Prefixed set nonempty.</p>

  <h4>Poin bahasan</h4>
  <p>• top selalu di P; • inf P ada; • memakai monotonicity fμ≤fp≤p; • conclude fμ≤μ</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta monoton f pada kisi lengkap, P={x:f(x)≤x} dan Q={x:x≤f(x)} dipakai untuk merumuskan titik tetap terkecil dan terbesar. Pertanyaan yang dijawab pada unit Prefixed set nonempty: top selalu di P. Notasi lokal: P={x:fx≤x}, μ=∧P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Top∈P karena ftop≤top,sehingga P nonempty dan μ exist. Contoh kerja: top selalu di P; inf P ada; memakai monotonicity fμ≤fp≤p; conclude fμ≤μ. 2) Untuk p∈P,μ≤p memberi fμ≤fp≤p,sehingga fμ≤μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini pertama kali memperlihatkan μ prefixed. Pada chain3, f0=0, fa=0, f1=1 monotone. Prefixed set semua unsur, tetapi fixed set{0, 1}; μ=0, ν=1. Iteration dari bottom langsung stable0, memperlihatkan prefixed tidak sama fixed. Penyelesaian: Top∈P karena ftop≤top,sehingga P nonempty dan μ exist. Pemeriksaan: Untuk p∈P,μ≤p memberi fμ≤fp≤p,sehingga fμ≤μ. Latihan: memakai monotonicity fμ≤fp≤p.</p>

  <h4>Batas Cakupan</h4>
  <p>L set-sized kisi lengkap dan f monotone; tidak memakai continuity, contraction, atau transfinite iteration. Batas khusus Prefixed set nonempty: Ini pertama kali memperlihatkan μ prefixed. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-21B, B33-21C, B33-21D, B33-21E; Keterkaitan: Pada B33-21B (Least fixed point proof), pembaca perlu monotonicity dari fμ≤μ memberi f(fμ)≤fμ; bekal dari B33-21A ialah top selalu di P. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), pembahasan kisi lengkap.</p>

</details>
  <details>
  <summary><h3>B. Least fixed point proof</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Least fixed point proof: Setiap titik tetap termasuk P sehingga μ least fixed. Gunakan ilustrasi tersebut untuk monotonicity dari fμ≤μ memberi f(fμ)≤fμ; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat monotonicity dari fμ≤μ memberi f(fμ)≤fμ dan jadi fμ∈P pada unit Least fixed point proof.</p>

  <h4>Poin bahasan</h4>
  <p>• monotonicity dari fμ≤μ memberi f(fμ)≤fμ; • jadi fμ∈P; • μ≤fμ; • memperoleh equality</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Least fixed point proof: monotonicity dari fμ≤μ memberi f(fμ)≤fμ. Notasi lokal: fμ≤μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Monotonicity memberi f(fμ)≤fμ,sehingga fμ∈P. Contoh kerja: monotonicity dari fμ≤μ memberi f(fμ)≤fμ; jadi fμ∈P; μ≤fμ; memperoleh equality. 2) Definition inf P gives μ≤fμ;gabung equality dan setiap fixed x∈P memberi μ≤x,sehingga least fixed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, definisikan f(0)=a, f(a)=a, f(1)=1. Praperbaiki P={x:f(x)≤x} adalah {a,1}; meet P=a. Karena f monoton dan f(a)=a, unsur a adalah titik tetap terkecil. Latihan: tentukan semua titik tetap f. Kunci: {a,1}; yang terkecil adalah a.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Least fixed point proof: Setiap titik tetap termasuk P sehingga μ least fixed.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A; Pemakai: B33-21C, B33-21D, B33-21E; Keterkaitan: Pada B33-21C (Greatest fixed point dual), pembaca perlu memakai ν=∨Q; bekal dari B33-21B ialah monotonicity dari fμ≤μ memberi f(fμ)≤fμ. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), pembahasan kisi lengkap.</p>

</details>
  <details>
  <summary><h3>C. Greatest fixed point dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Greatest fixed point dual: contoh Bottom menjamin Q nonempty memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai ν=∨Q; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai ν=∨Q dan membalik proof pada unit Greatest fixed point dual.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai ν=∨Q; • membalik proof; • memperoleh fν=ν; • setiap fixed≤ν</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Greatest fixed point dual: memakai ν=∨Q. Notasi lokal: Q={x:x≤fx}, ν=∨Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bottom∈Q dan setiap q≤fq≤fν memberi ν≤fν. Contoh kerja: Bottom menjamin Q nonempty. 2) Monotonicity memberi fν≤f(fν),jadi fν∈Q dan fν≤ν;fixed equality,dan setiap fixed≤ν.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, definisikan f(0)=0, f(a)=a, f(1)=a. Prapasca-titik Q={x:x≤f(x)} adalah {0,a}; gabung Q=a. Karena f(a)=a, unsur a titik tetap terbesar. Latihan: tentukan semua titik tetap f. Kunci: {0,a}; yang terbesar adalah a.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Greatest fixed point dual: • memakai ν=∨Q; • membalik proof; • memperoleh fν=ν; • setiap fixed≤ν. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B; Pemakai: B33-21D, B33-21E; Keterkaitan: Pada B33-21D (Finite monotone iteration), pembaca perlu mulai x0=bottom, x_(n+1)=f(xn); bekal dari B33-21C ialah memakai ν=∨Q. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), pembahasan kisi lengkap.</p>

</details>
  <details>
  <summary><h3>D. Finite monotone iteration</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Finite monotone iteration: Tidak mengklaim arbitrary infinite monotone map stabilizes padaω. Gunakan ilustrasi tersebut untuk mulai x0=bottom, x_(n+1)=f(xn); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mulai x0=bottom, x_(n+1)=f(xn) dan induction sequence increasing pada unit Finite monotone iteration.</p>

  <h4>Poin bahasan</h4>
  <p>• mulai x0=bottom, x_(n+1)=f(xn); • induction sequence increasing; • berhingga forces stabilization fixed least</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Finite monotone iteration: mulai x0=bottom, x_(n+1)=f(xn). Notasi lokal: x0=bottom, x_(r+1)=f(xr), L berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x0≤x1 dan monotonicity menginduksi increasing sequence. Contoh kerja: mulai x0=bottom,x_(n+1)=f(xn); induction sequence increasing; berhingga forces stabilization fixed least. 2) Finiteness forces adjacent equality setelah finitely many strict increases;induksi xr≤p tiap fixed p memberi limit least fixed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, tetapkan f(0)=a, f(a)=1, f(1)=1. Mulai dari bottom x₀=0, iterasi memberi x₁=a, x₂=1, x₃=1. Urutan meningkat dan stabil di 1; f(1)=1. Tidak ada titik tetap lebih kecil, sebab f(0)≠0 dan f(a)≠a. Latihan: jika mulai dari a, ke mana iterasi berhenti? Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>L berhingga complete, f monotone; tidak mengekstrapolasi stabilizationω pada infinite L. Batas khusus Finite monotone iteration: Tidak mengklaim arbitrary infinite monotone map stabilizes padaω.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B, B33-21C; Pemakai: B33-21E; Keterkaitan: Pada B33-21E (Fixed points tidak semua prefixed), pembaca perlu memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1; bekal dari B33-21D ialah mulai x0=bottom, x_(n+1)=f(xn). Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), pembahasan kisi lengkap.</p>

</details>
  <details>
  <summary><h3>E. Fixed points tidak semua prefixed</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Fixed points tidak semua prefixed: contoh Least fixed0,greatest1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1 dan a prefixed tetapi bukan fixed pada unit Fixed points tidak semua prefixed.</p>

  <h4>Poin bahasan</h4>
  <p>• memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1; • a prefixed tetapi bukan fixed; • memisahkan sets</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Fixed points tidak semua prefixed: memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1. Notasi lokal: f:C3→C3, f0=0, fa=0, f1=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Images ordered0≤0≤1,sehingga monotone. Contoh kerja: Least fixed0,greatest1. 2) a prefixed karena fa=0≤a,tetapi bukan fixed;fixed set{0,1},least0/greatest1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, tetapkan f(0)=0, f(a)=0, f(1)=1. Pemetaan ini monoton. Unsur a memenuhi f(a)=0≤a, sehingga a pratetap, tetapi f(a)≠a sehingga bukan titik tetap. Ini menunjukkan himpunan pratetap dapat lebih besar daripada himpunan titik tetap. Latihan: apakah 1 titik tetap? Kunci: ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Fixed points tidak semua prefixed: • memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1; • a prefixed tetapi bukan fixed; • memisahkan sets. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B, B33-21C, B33-21D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-21E tentang memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1, subbab berikut B33-22A (Dossier divisor12) mengerjakan bangun relation relasi habis-bagi; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), pembahasan kisi lengkap.</p>

</details>
</details>
<details>
<summary><h2>Bab 22: Dossier kisi, sertifikat dan batas</h2></summary>
  <p><strong>Catatan:</strong> Counterexamples dan universal proofs tidak saling menggantikan. Definisi Bab: D12 divisors12, M3, N5, chains dan powersets memakai order eksplisit. Batas Bab: Tidak membuka Boolean ring32, logic normal forms, ordinal/kardinal atau crypto lattices37.</p>

  <details>
  <summary><h3>A. Dossier divisor12</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier divisor12: D12≅chain3×chain2 sehingga distributif. Gunakan ilustrasi tersebut untuk bangun relation relasi habis-bagi; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bangun relation relasi habis-bagi dan compute semua meets/joins pada unit Dossier divisor12.</p>

  <h4>Poin bahasan</h4>
  <p>• bangun relation relasi habis-bagi; • compute semua meets/joins; • cocokkan gcd/lcm dan prime exponents</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh D₁₂, M₃, N₅, rantai, dan himpunan kuasa selalu disertai urutan yang digunakan secara eksplisit. Pertanyaan yang dijawab pada unit Dossier divisor12: bangun relation relasi habis-bagi. Notasi lokal: D12 positive divisors12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Encode d=2^α3^β dengan 0≤α≤2,0≤β≤1;relasi habis-bagi coordinatewise. Contoh kerja: bangun relation relasi habis-bagi; compute semua meets/joins; cocokkan gcd/lcm dan prime exponents. 2) Gcd/lcm coordinate min/max memberi iso chain3×chain2,sehingga distributif dan explicit tables cocok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D12≅chain3×chain2 sehingga distributif. Divisors12 iso chain3×chain2 via prime exponents. M3 modular nonD, N5 nonmodular, chain3 distributif noncomplemented. Sertifikat harus menyebut table atau witness spesifik setiap sifat, bukan menghitung unsur saja. Penyelesaian: Encode d=2^α3^β dengan 0≤α≤2,0≤β≤1;relasi habis-bagi coordinatewise. Pemeriksaan: Gcd/lcm coordinate min/max memberi iso chain3×chain2,sehingga distributif dan explicit tables cocok. Latihan: cocokkan gcd/lcm dan prime exponents.</p>

  <h4>Batas Cakupan</h4>
  <p>L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan. Batas khusus Dossier divisor12: D12≅chain3×chain2 sehingga distributif. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03C, B33-12D; Pemakai: B33-22B, B33-22C, B33-22D, B33-22E; Keterkaitan: Pada B33-22B (Dossier tiga sifat), pembaca perlu bandingkan chain3, M3, N5; bekal dari B33-22A ialah bangun relation relasi habis-bagi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011).</p>

</details>
  <details>
  <summary><h3>B. Dossier tiga sifat</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier tiga sifat: Chain3 distributif noncomplemented,M3 modular berkomplemen nonD,N5 nonmodular. Gunakan ilustrasi tersebut untuk bandingkan chain3, M3, N5; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat bandingkan chain3, M3, N5 dan berikan witness complement/distributivity/modularity pada unit Dossier tiga sifat.</p>

  <h4>Poin bahasan</h4>
  <p>• bandingkan chain3, M3, N5; • berikan witness complement/distributivity/modularity; • nyatakan positive universal case</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier tiga sifat: bandingkan chain3, M3, N5. Notasi lokal: Chain3, M3, N5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Chain3 min/max distributif tetapi middle tidak berkomplemen;M3 table modular/berkomplemen dengan D witness gagal. Contoh kerja: bandingkan chain3,M3,N5; berikan witness complement/distributivity/modularity; nyatakan positive universal case. 2) N5 witness a≤b,c memberi modular failure,sehingga tiga sifat terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan C₃, M₃, dan N₅. C₃ adalah kisi distributif dan modular, tetapi tidak semua unsurnya berkomplemen. M₃ modular dan setiap atom memiliki komplemen, tetapi tidak distributif. N₅ tidak modular: dengan a≤b dan c tak sebanding, a∨(c∧b)=a sedangkan (a∨c)∧b=b. Latihan: struktur mana yang menjadi contoh modular tetapi tidak distributif? Kunci: M₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Dossier tiga sifat: Chain3 distributif noncomplemented,M3 modular berkomplemen nonD,N5 nonmodular.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta pemilik teori kisi), pembaca perlu merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; bekal dari B33-22B ialah bandingkan chain3, M3, N5. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011).</p>

</details>
  <details>
  <summary><h3>C. Dossier congruence quotient</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier congruence quotient: Nonconvex partition harus ditolak sebelum quotient. Gunakan ilustrasi tersebut untuk collapse interval chain3; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat collapse interval chain3 dan hitung classes dan operasi pada unit Dossier congruence quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• collapse interval chain3; • hitung classes dan operasi; • buktikan first iso map</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier congruence quotient: collapse interval chain3. Notasi lokal: C3 quotient partition{{0, a}, {1}}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Min/max class operations independent representatives karena convex blocks. Contoh kerja: collapse interval chain3; hitung classes dan operasi; buktikan first iso map. 2) Map 0,a↦0 dan 1↦1 hom,kernelpair partition dan first iso quotient C2;nonconvex{{0,1},{a}} ditolak dengan meet a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0<a<1}, ambil kongruensi θ dengan kelas {0,a} dan {1}. Hasil bagi memiliki dua kelas [0]<[1]. Operasinya [0]∧[1]=[0] dan [0]∨[1]=[1]. Pemetaan q(0)=q(a)=[0], q(1)=[1] mempertahankan temu dan gabung serta surjektif ke C₂. Latihan: berapa unsur C₃/θ? Kunci: dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Dossier congruence quotient: Nonconvex partition harus ditolak sebelum quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09D, B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta pemilik teori kisi), pembaca perlu merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; bekal dari B33-22C ialah collapse interval chain3. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011).</p>

</details>
  <details>
  <summary><h3>D. Dossier representasi finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier representasi finite: contoh J berurutan menghasilkan 3 downsets,bukan4 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung J(chain3)={a, 1} dengan a kurang dari 1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenumerasi downsets∅, {a}, {a, 1} dan memeriksa alasannya pada “Dossier representasi berhingga”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung J(chain3)={a, 1} dengan a kurang dari 1; • menulis tiga downsets dan invers join; • membedakan dari Boolean powerset classification</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier representasi finite: menghitung J(chain3)={a, 1} dengan a kurang dari 1. Notasi lokal: J(C3)={a, 1}, a kurang dari 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Enumerasi downsets∅,{a},{a,1}. Contoh kerja: J berurutan menghasilkan 3 downsets,bukan4; uji relasi J(chain3)={a, 1} dan catat asumsi yang dipakai. 2) Invers join mengirimnya0,a,1 dan operations gabungan/irisan cocok min/max,sehingga representation size3 bukan powerset4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C₃={0<a<1}, unsur join-irreducible adalah J(C₃)={a,1}. Downset J adalah ∅, {a}, dan {a,1}; jumlahnya tiga. Pemetaan x↦{j∈J:j≤x} mengirim 0 ke ∅, a ke {a}, dan 1 ke {a,1}, sehingga memberi isomorfisme dengan kisi downset. Latihan: citra a apa? Kunci: {a}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Dossier representasi finite dibatasi pada • menghitung J(chain3)={a, 1} dengan a kurang dari 1; • menulis tiga downsets dan invers join; • membedakan dari Boolean powerset classification. Gunakan definisi urutan dan operasi yang telah dinyatakan; jangan menyimpulkan sifat tambahan yang tidak dibuktikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta pemilik teori kisi), pembaca perlu merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; bekal dari B33-22D ialah menghitung J(chain3)={a, 1} dengan a kurang dari 1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011).</p>

</details>
  <details>
  <summary><h3>E. Peta pemilik teori kisi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Peta pemilik teori kisi: contoh Tidak menyamakan urutan kisi dengan kisi aditif diskret Buku37 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan urutan kisi dengan lattice aditif diskret, serta menempatkan Koneksi Galois sebagai adjunction order.</p>

  <h4>Poin bahasan</h4>
  <p>• merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; • membatasi Koneksi Galois sebagai order; • tandai lattice kripto berbeda</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Peta pemilik teori kisi: merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja. Notasi lokal: Urutan kisi versus kisi aditif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan GLB/LUB posets dari subgrup aditif diskret pada ruang Euclidean yang dipakai lattice kripto Buku37. Contoh kerja: Tidak menyamakan urutan kisi dengan kisi aditif diskret Buku37. 2) Kesetaraan Boolean tetap32,Koneksi Galois memakai adjunction order,bukan klasifikasi Galois medan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil X={p,q}, Y={u,v}, dan relasi R={(p,u),(q,u),(q,v)}. Definisikan φ(A)={y∈Y: setiap x∈A berelasi R dengan y}. Maka φ({p})={u}, sedangkan φ({q})={u,v}. Koneksi Galois menghubungkan operasi antitone dan penutupan ψφ; contoh ini adalah teori urutan, bukan klaim tentang keamanan kriptografi. Latihan: tentukan φ({p,q}). Kunci: {u}.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus Peta pemilik teori kisi: • merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; • membatasi Koneksi Galois sebagai order; • tandai lattice kripto berbeda. Contoh pada unit ini digunakan untuk memeriksa kondisi tersebut; hasil tidak digeneralisasi ke poset atau kisi lain tanpa memeriksa hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A, B33-22B, B33-22C, B33-22D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Penutup Buku 33: unit B33-22E mengakhiri Dossier kisi, sertifikat dan batas dengan merujuk Kesetaraan Boolean32 dan grup sublattices sebagai examples saja; catat batas yang digunakan dan jangan memperluasnya ke rumpun lain Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2, 4, 5, dan 7; George Grätzer, Lattice Theory: Foundation (2011).</p>

</details>
</details>
