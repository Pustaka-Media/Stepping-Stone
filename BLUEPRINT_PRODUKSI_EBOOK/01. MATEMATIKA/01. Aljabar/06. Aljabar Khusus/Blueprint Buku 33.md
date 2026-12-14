<h1>Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean</h1>
<h2>Daftar Bab Buku 33</h2>
<details>
<summary><h2>Bab 1: Poset dan Urutan Sebelum Operasi</h2></summary>
  <p><strong>Catatan:</strong> Batas wilayah: teori kisi dan kisi terurut hingga distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika dasar berada di Buku 32, ordinal serta kardinal berada di Logika Matematika, dan kisi geometri untuk kriptografi berada di Buku 37. Diagram Hasse hanya mewakili relasi urutan, tidak menggantikan definisinya. Definisi Bab: (P, ≤) bersifat refleksif, antisimetris, dan transitif; x &lt; y berarti x ≤ y dan x ≠ y. Batas Bab: tanpa teori ordinal/kardinal atau kisi geometri untuk kriptografi Buku 37.</p>

  <details>
  <summary><h3>A. Uji Tiga Aksioma Urutan</h3></summary>
  <p><strong>Catatan:</strong> Syarat bilangan positif penting dalam pembuktian antisimetri untuk relasi pembagian. Pada bilangan bulat bertanda, suatu bilangan dan lawan tandanya dapat saling membagi tanpa sama, sehingga kesimpulan untuk bilangan positif tidak boleh diterapkan begitu saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan refleksivitas, antisimetri, dan transitivitas serta menemukan pasangan atau tiga unsur yang menunjukkan kegagalan aksioma pada suatu relasi.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan tiga aksioma relasi urutan. • Menemukan pasangan atau tiga unsur yang menggagalkan aksioma. • Menetapkan himpunan pembawa relasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan terurut parsial (poset) adalah pasangan (P,≤) dengan relasi ≤ yang refleksif, antisimetris, dan transitif. Relasi tersebut refleksif jika x≤x untuk setiap x∈P, antisimetris jika x≤y dan y≤x mengakibatkan x=y, serta transitif jika x≤y dan y≤z mengakibatkan x≤z. Notasi x&lt;y berarti x≤y dan x≠y. Untuk relasi pembagian, a∣b berarti terdapat bilangan bulat k sehingga b=ak. Pada bilangan bulat positif, notasi lokalnya adalah P=bilangan bulat positif dan a≤b jika dan hanya jika a∣b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa refleksivitas dengan menguji apakah setiap unsur berelasi dengan dirinya sendiri. 2. Periksa antisimetri dengan mencari a dan b berbeda yang memenuhi a≤b serta b≤a. Untuk bilangan bulat positif dengan relasi pembagian, a∣b dan b∣a mengakibatkan a=b. 3. Periksa transitivitas dengan menguji setiap rangkaian a≤b dan b≤c; pastikan a≤c. Pada relasi pembagian, gunakan hasil kali faktor pembagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P={1,2,3,6} dengan relasi a≤b jika a membagi b, berlaku 2≤6 dan 3≤6. Setiap a membagi dirinya sendiri; jika bilangan positif a membagi b dan b membagi a, maka a=b; dan jika a membagi b serta b membagi c, maka a membagi c. Jadi relasi tersebut merupakan urutan parsial. Sebaliknya, pada bilangan bulat tak nol, 1∣−1 dan −1∣1, tetapi 1≠−1, sehingga antisimetri gagal. Latihan: Apakah relasi membagi pada {1,2,4,8} merupakan urutan parsial? Kunci: Ya, karena relasi itu refleksif, antisimetris, dan transitif pada himpunan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup relasi pembagian pada bilangan bulat positif dan contoh kegagalan antisimetri pada bilangan bulat tak nol. Relasi pembagian pada bilangan bulat tak nol tidak diperlakukan sebagai urutan parsial; pembahasan juga tidak mencakup klasifikasi umum praurutan atau relasi lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-01B, B33-01C, B33-01D, B33-01E; Keterkaitan: Pada B33-01B (Sebanding dan Rantai), pembaca perlu memeriksa x≤y atau y≤x; bekal dari B33-01A ialah membedakan refleksivitas, antisimetri, transitivitas. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>B. Sebanding dan Rantai</h3></summary>
  <p><strong>Catatan:</strong> Ketidaksebandingan satu pasangan cukup untuk menunjukkan bahwa seluruh poset bukan urutan total, tetapi tidak cukup untuk menyatakan bahwa semua himpunan bagiannya bukan rantai. Pemeriksaan rantai selalu dibatasi pada anggota himpunan bagian yang sedang ditinjau.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah dua unsur saling sebanding, menentukan apakah suatu himpunan bagian merupakan rantai, dan membedakan urutan parsial dari urutan total.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji apakah x≤y atau y≤x. • Menentukan apakah setiap pasangan dalam suatu himpunan bagian sebanding. • Membedakan urutan parsial dan urutan total.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam poset (P,≤), dua unsur x dan y sebanding jika x≤y atau y≤x. Rantai adalah himpunan bagian yang setiap dua anggotanya sebanding. Urutan total adalah urutan parsial yang setiap pasangan unsur dalam seluruh himpunan pembawanya sebanding. Untuk subbab ini, P={1,2,3,4,6,12} dengan urutan pembagian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk dua unsur a dan b, uji apakah a membagi b atau b membagi a. Jika keduanya tidak berlaku, a dan b tidak sebanding. 2. Untuk menguji suatu himpunan bagian sebagai rantai, lakukan pemeriksaan tersebut terhadap setiap pasangan anggotanya. 3. Untuk menguji apakah seluruh poset berurutan total, periksa kesebandingan setiap pasangan unsur P; kesebandingan pada satu rantai saja tidak cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, 2 dan 3 tidak sebanding karena 2 tidak membagi 3 dan 3 tidak membagi 2. Himpunan {1,2,4,12} merupakan rantai karena setiap dua anggotanya sebanding. Rantai maksimal pada poset tersebut antara lain {1,2,4,12} dan {1,3,6,12}. Latihan: Apakah {1,2,6} merupakan rantai? Kunci: Ya, karena 1∣2 dan 2∣6, sehingga setiap pasangan anggotanya sebanding.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan himpunan pembagi positif 12 dengan relasi pembagian. Rantai merujuk pada himpunan bagian, sedangkan urutan total diperiksa terhadap seluruh himpunan pembawa; pembahasan tidak mengasumsikan relasi tambahan atau sifat struktur lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A; Pemakai: B33-01C, B33-01D, B33-01E; Keterkaitan: Pada B33-01C (Unsur Minimal Bukan Unsur Terkecil), pembaca perlu membedakan ketiadaan unsur yang lebih kecil secara ketat dan berada di bawah semua; bekal dari B33-01B ialah memeriksa x≤y atau y≤x. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>C. Unsur Minimal Bukan Unsur Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Ketiadaan unsur yang lebih kecil secara ketat hanya membuktikan bahwa suatu unsur minimal; hal itu tidak membuktikan bahwa unsur tersebut berada di bawah semua anggota poset. Karena itu, setiap klaim tentang unsur terkecil perlu diperiksa terhadap seluruh himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan unsur minimal dari unsur terkecil dan memberikan contoh poset yang memiliki dua unsur minimal.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan unsur yang tidak memiliki unsur lebih kecil secara ketat dari unsur yang berada di bawah semua unsur. • Menentukan beberapa unsur minimal dalam satu poset. • Menjelaskan bahwa unsur terkecil, jika ada, bersifat tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam poset (P,≤), unsur x disebut minimal jika tidak ada y∈P dengan y&lt;x. Unsur x disebut terkecil jika x≤y untuk setiap y∈P. Setiap unsur terkecil adalah minimal. Jika unsur terkecil ada, unsur itu tunggal karena antisimetri. Notasi lokal untuk contoh awal adalah P={a,b}, dengan a dan b tidak sebanding.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menguji apakah x minimal, periksa apakah ada unsur y∈P yang memenuhi y&lt;x. Jika tidak ada, x minimal. 2. Untuk menguji apakah x terkecil, periksa apakah x≤y berlaku untuk setiap y∈P. 3. Bedakan kedua pemeriksaan tersebut: beberapa unsur dapat minimal, sedangkan unsur terkecil harus berada di bawah semua unsur dan, jika ada, hanya satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil P={a,b,c} dengan a&lt;c dan b&lt;c, sedangkan a dan b tidak sebanding. Tidak ada unsur di bawah a atau b, sehingga keduanya minimal. Tidak ada unsur yang berada di bawah semua anggota P, jadi P tidak memiliki unsur terkecil, walaupun c merupakan unsur terbesar. Latihan: Tambahkan unsur d dengan d&lt;a dan d&lt;b, serta pertahankan relasi transitif. Kunci: d menjadi unsur terkecil karena d berada di bawah a, b, dan c. d juga menjadi satu-satunya unsur minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada definisi unsur minimal dan unsur terkecil dalam poset, dengan contoh berhingga yang hubungan urutannya dinyatakan secara eksplisit. Pembahasan tidak menyimpulkan keberadaan unsur minimal atau terkecil bagi poset tak berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B; Pemakai: B33-01D; Keterkaitan: Pada B33-01D (Hubungan Penutup dan Diagram Hasse), pembaca perlu menghapus sisi refleksif dan transitif; bekal dari B33-01C ialah membedakan ketiadaan unsur yang lebih kecil secara ketat dan berada di bawah semua. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>D. Hubungan Penutup dan Diagram Hasse</h3></summary>
  <p><strong>Catatan:</strong> Penempatan unsur pada diagram harus mencerminkan arah urutan, bukan jarak numerik antarunsur. Lintasan yang menghubungkan dua unsur menunjukkan keterurutan melalui satu atau lebih langkah, sedangkan satu busur langsung hanya menunjukkan relasi penutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan relasi penutup dalam poset berhingga, menggambarkannya dengan diagram Hasse, dan memperoleh kembali relasi urutan melalui lintasan.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan pasangan unsur tanpa perantara. • Menggambarkan relasi penutup tanpa loop atau busur transitif. • Memulihkan relasi ketat melalui lintasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam poset berhingga (P,≤), relasi ketat x&lt;y berarti x≤y dan x≠y. Unsur y menutupi x, ditulis x≺y, jika x&lt;y dan tidak ada z∈P yang memenuhi x&lt;z&lt;y. Diagram Hasse menggambarkan relasi penutup; unsur yang lebih besar ditempatkan di atas unsur yang ditutupnya. Untuk contoh, digunakan himpunan pembagi 12 dengan urutan membagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua pasangan x&lt;y dalam poset. 2. Untuk setiap pasangan, periksa apakah ada z dengan x&lt;z&lt;y. Pertahankan pasangan x≺y hanya jika tidak ada unsur perantara. 3. Gambar unsur dan busur untuk setiap relasi penutup, tanpa loop refleksif atau busur transitif. Relasi ketat dapat dipulihkan melalui lintasan tak kosong pada diagram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, relasi penutupnya adalah 1≺2, 1≺3, 2≺4, 2≺6, 3≺6, 4≺12, dan 6≺12. Relasi 1&lt;4 bukan relasi penutup karena 2 berada di antaranya, dengan 1&lt;2&lt;4. Latihan: Apakah 2≺6? Kunci: Ya, karena tidak ada pembagi 12 yang berada ketat di antara 2 dan 6 menurut urutan membagi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup relasi penutup pada poset berhingga dan pembacaan diagram Hasse, dengan contoh pada pembagi positif 12. Poset tak berhingga dan variasi konvensi tata letak diagram tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B, B33-01C; Pemakai: B33-16B; Keterkaitan: Pada B33-16B (Kriteria Penutup pada Kisi Berhingga), pembaca perlu membuktikan bahwa jika j punya penutup bawah tunggal c, maka setiap x kurang dari j memenuhi x ≤ c; bekal dari B33-01D ialah menghapus sisi refleksif dan transitif. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>E. Isomorfisme Urutan</h3></summary>
  <p><strong>Catatan:</strong> Kebijektifan hanya menjamin bahwa setiap unsur pada poset tujuan memiliki tepat satu prapeta. Syarat tersebut tidak memastikan hubungan urutan dipertahankan oleh pemetaan invers, sehingga kemotonan perlu diperiksa pada kedua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa apakah suatu bijeksi mempertahankan dan mencerminkan urutan serta menentukan apakah bijeksi monoton merupakan isomorfisme urutan.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa kebijektifan dan pelestarian urutan. • Memeriksa apakah pemetaan invers monoton. • Membedakan bijeksi monoton dari isomorfisme urutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f dari poset A ke poset B disebut monoton jika x≤y di A mengakibatkan f(x)≤f(y) di B. Isomorfisme urutan adalah bijeksi f yang memenuhi x≤y jika dan hanya jika f(x)≤f(y); secara setara, f dan pemetaan inversnya sama-sama monoton. Untuk contoh, A={p,q} adalah anti-rantai, sedangkan B={0,1} memenuhi 0&lt;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah f merupakan bijeksi dari poset asal ke poset tujuan. 2. Uji apakah setiap hubungan x≤y pada poset asal menghasilkan f(x)≤f(y) pada poset tujuan. 3. Uji apakah implikasi sebaliknya juga berlaku, atau periksa kemotonan f⁻¹. Jika syarat ini gagal, f bukan isomorfisme urutan meskipun bijektif dan monoton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada A={p,q}, dengan p dan q tidak sebanding, serta B={0,1} dengan 0&lt;1, tetapkan f(p)=0 dan f(q)=1. Pemetaan ini bijektif dan monoton karena di A tidak ada pasangan berbeda yang hubungan urutannya harus dipertahankan. Namun, inversnya tidak monoton: 0&lt;1, sedangkan p dan q tidak sebanding. Jadi f bukan isomorfisme urutan. Latihan: Apakah pemetaan bijektif g dari rantai {0,1}, dengan 0&lt;1, ke anti-rantai {p,q}, dengan g(0)=p dan g(1)=q, monoton? Kunci: Tidak, karena 0≤1 tetapi p tidak ≤q.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menguji pemetaan antara poset melalui kebijektifan dan pelestarian urutan, dengan contoh poset beranggota dua. Sifat distributif, modular, berbatas, dan lengkap tidak disimpulkan dari isomorfisme urutan kecuali dinyatakan dan dibuktikan secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01A, B33-01B; Pemakai: B33-04D; Keterkaitan: Pada B33-04D (Urutan dari Hukum Aljabar), pembaca perlu membuktikan relasi a ∧ b = a bersifat refleksif, antisimetris, dan transitif; bekal dari B33-01E ialah memeriksa bijeksi yang menjaga sekaligus merefleksikan ≤. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Batas Atas dan Batas Terkecil</h2></summary>
  <p><strong>Catatan:</strong> Batas atas terkecil lebih kuat daripada sekadar unsur maksimal dari batas atas. Definisi Bab: Ub(S) = {u : s ≤ u untuk semua s ∈ S}; sup S adalah unsur terkecil di Ub(S), dan inf S didefinisikan secara dual. Batas Bab: keberadaan batas harus diperiksa langsung, bukan diasumsikan bahwa setiap poset berhingga adalah kisi.</p>

  <details>
  <summary><h3>A. Menghitung Batas Atas</h3></summary>
  <p><strong>Catatan:</strong> Suatu unsur hanya termasuk Ub(S) jika memenuhi syarat terhadap setiap anggota S, bukan hanya sebagian anggotanya. Setelah seluruh batas atas dicatat, penentuan supremum memerlukan perbandingan di antara batas-batas atas itu sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa setiap kandidat batas atas bagi beberapa unsur dan mencatat seluruh himpunan batas atasnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji semua kandidat terhadap setiap unsur yang diberikan. • Mencatat seluruh batas atas yang ditemukan. • Membedakan batas atas dari unsur dalam himpunan yang diuji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S⊆P dalam poset (P,≤), himpunan batas atas S adalah Ub(S)={u∈P:s≤u untuk setiap s∈S}. Batas atas terkecil, jika ada, disebut supremum S. Secara dual, batas bawah S adalah unsur l∈P yang memenuhi l≤s untuk setiap s∈S; batas bawah terbesar, jika ada, disebut infimum S. Contoh menggunakan P={1,2,3,4,6,12} dengan urutan membagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua unsur P sebagai kandidat batas atas. 2. Untuk setiap kandidat u, periksa apakah s≤u berlaku bagi setiap s∈S. Catat kandidat yang memenuhi semua syarat. 3. Jika diminta supremum, bandingkan semua unsur dalam Ub(S) dan tentukan apakah ada yang berada di bawah semua anggota Ub(S). Unsur S tidak otomatis menjadi batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P={1,2,3,4,6,12} dengan relasi membagi, batas atas {2,3} adalah unsur yang habis dibagi 2 dan 3, yaitu {6,12}. Karena 6∣12, 6 merupakan batas atas terkecil, sehingga sup{2,3}=6. Unsur 2 dan 3 bukan batas atas bagi {2,3}. Latihan: Tentukan sup{4,6} pada P yang sama. Kunci: Batas atasnya hanya 12, sehingga sup{4,6}=12.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan definisi batas atas pada poset dan menghitungnya secara khusus pada himpunan pembagi positif 12 dengan urutan membagi. Keberadaan batas atas terkecil pada poset lain tidak diasumsikan dan harus diperiksa untuk himpunan serta relasi yang bersangkutan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-02B, B33-02C, B33-02D, B33-02E; Keterkaitan: Pada B33-02B (batas atas terkecil unik), pembaca perlu bila u, v keduanya least, maka u≤v dan v≤u; bekal dari B33-02A ialah menelusuri semua calon batas ≥ kedua unsur. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>B. Ketunggalan Batas Atas Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Argumen antisimetri baru dapat digunakan setelah kedua calon terbukti memenuhi definisi batas atas terkecil. Menemukan batas atas saja belum cukup untuk membuktikan bahwa supremum ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa batas atas terkecil suatu himpunan, jika ada, bersifat tunggal tanpa menganggap keberadaannya.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan u≤v jika u dan v sama-sama batas atas terkecil. • Menerapkan antisimetri untuk memperoleh u=v. • Memisahkan pembuktian ketunggalan dari pembuktian keberadaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam poset (P,≤), batas atas terkecil S adalah unsur u∈P yang merupakan batas atas S dan memenuhi u≤w untuk setiap batas atas w dari S. Batas atas terkecil disebut supremum dan ditulis sup S. Jika u dan v keduanya merupakan supremum S, keduanya harus sama berdasarkan antisimetri. Definisi ini tidak menyatakan bahwa supremum selalu ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Anggap u dan v sama-sama batas atas terkecil S. Karena v merupakan batas atas S dan u terkecil di antara batas atas, simpulkan u≤v. 2. Karena u juga merupakan batas atas S dan v terkecil di antara batas atas, simpulkan v≤u. 3. Gunakan antisimetri untuk menyimpulkan u=v. Periksa keberadaan batas atas terkecil secara terpisah; argumen ini hanya membuktikan ketunggalan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset himpunan kuasa P({1, 2, 3}) dengan urutan inklusi ⊆, batas atas bagi S = {{1}, {2}} adalah {{1, 2}, {1, 2, 3}}. Karena {1, 2} ⊆ {1, 2, 3}, batas atas terkecilnya tunggal yaitu sup S = {1, 2}. Secara umum, jika u dan v sama-sama batas atas terkecil, maka u ≤ v dan v ≤ u, sehingga u = v oleh antisimetri. Latihan: Pada D₁₂ dengan urutan membagi, tentukan supremum {2, 4}. Kunci: Batas atasnya adalah {4, 12}, sehingga sup{2, 4} = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membuktikan ketunggalan batas atas terkecil dalam poset dan menerapkannya pada contoh konkret P({1, 2, 3}) maupun D₁₂. Pembahasan tidak membuktikan bahwa setiap himpunan dalam setiap poset memiliki batas atas terkecil.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A; Pemakai: B33-02C, B33-02D, B33-02E; Keterkaitan: Pada B33-02C (batas bawah terbesar), pembaca perlu membalik ketaksamaan untuk batas bawah; bekal dari B33-02B ialah bila u, v keduanya least, maka u≤v dan v≤u. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>C. Batas Bawah Terbesar</h3></summary>
  <p><strong>Catatan:</strong> Untuk menjadi batas bawah, suatu kandidat harus berada di bawah setiap unsur dalam himpunan yang diuji. Setelah semua batas bawah ditemukan, yang dipilih sebagai infimum adalah unsur terbesar menurut urutan poset, bukan unsur dengan nilai numerik terbesar secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan batas bawah suatu himpunan dengan membalik ketaksamaan dan memilih batas bawah terbesar jika ada.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji syarat batas bawah untuk setiap unsur yang diberikan. • Menentukan unsur terbesar di antara semua batas bawah. • Menerapkan ketunggalan batas bawah terbesar secara dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S⊆P dalam poset (P,≤), batas bawah S adalah unsur l∈P yang memenuhi l≤s untuk setiap s∈S. Himpunan semua batas bawah S ditulis Lb(S). Batas bawah terbesar, jika ada, adalah unsur g∈Lb(S) yang memenuhi l≤g untuk setiap l∈Lb(S); unsur ini disebut infimum dan ditulis inf S. Contoh menggunakan P={1,2,3,4,6,12} dengan urutan membagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar unsur P sebagai kandidat batas bawah. 2. Untuk setiap kandidat l, periksa apakah l≤s berlaku bagi setiap s∈S; catat semua kandidat yang memenuhi syarat. 3. Bandingkan seluruh anggota Lb(S) dan pilih g yang memenuhi l≤g untuk setiap l∈Lb(S). Jika ada, g adalah infimum S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, batas bawah {4,6} adalah {1,2}. Karena 1∣2, batas bawah terbesar adalah 2, sehingga inf{4,6}=2. Latihan: Tentukan inf{4,12}. Kunci: Batas bawahnya adalah {1,2,4}; batas bawah terbesar adalah 4, sehingga inf{4,12}=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan definisi batas bawah dan infimum pada poset, dengan perhitungan khusus pada pembagi positif 12 berurutan menurut pembagian. Keberadaan infimum untuk himpunan dalam poset lain tidak diasumsikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B; Pemakai: B33-02D, B33-02E; Keterkaitan: Pada B33-02D (Batas Himpunan Bagian Kosong), pembaca perlu pernyataan universal pada himpunan kosong membuat semua unsur menjadi batas atas maupun batas bawah; bekal dari B33-02C ialah membalik ketaksamaan untuk batas bawah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>D. Batas Himpunan Bagian Kosong</h3></summary>
  <p><strong>Catatan:</strong> Saat menerapkan hasil ini, pastikan himpunan kosong dipandang sebagai bagian dari poset P yang sedang dibahas. Ub(∅)=Lb(∅)=P tidak dengan sendirinya menjamin bahwa sup∅ atau inf∅ ada: keberadaan keduanya bergantung pada apakah P memiliki unsur terkecil atau unsur terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahwa setiap unsur dalam poset merupakan batas atas dan batas bawah bagi himpunan kosong, serta bahwa supremum himpunan kosong adalah unsur terkecil dan infimumnya adalah unsur terbesar jika unsur-unsur tersebut ada.</p>

  <h4>Poin bahasan</h4>
  <p>Kondisi universal yang melibatkan semua unsur himpunan kosong berlaku secara vakum. • Supremum ∅ adalah unsur terkecil dalam P, jika unsur terkecil itu ada. • Infimum ∅ adalah unsur terbesar dalam P, jika unsur terbesar itu ada.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk poset P dan S=∅⊆P, batas atas S adalah unsur u∈P yang memenuhi s≤u untuk setiap s∈S, sedangkan batas bawah S adalah unsur l∈P yang memenuhi l≤s untuk setiap s∈S. Karena S kosong, kedua kondisi tersebut berlaku secara vakum bagi setiap unsur P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa syarat batas atas: setiap u∈P memenuhi s≤u untuk semua s∈∅. Karena tidak ada s yang perlu diperiksa, Ub(∅)=P. 2) Periksa syarat batas bawah: setiap l∈P memenuhi l≤s untuk semua s∈∅. Karena tidak ada s yang perlu diperiksa, Lb(∅)=P. 3) Jika P memiliki unsur terkecil, unsur itu adalah sup∅. Jika P memiliki unsur terbesar, unsur itu adalah inf∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai P={0&lt;1}, setiap unsur memenuhi pernyataan “untuk semua s∈∅, s≤u” dan “untuk semua s∈∅, u≤s” secara vakum. Jadi Ub(∅)=Lb(∅)=P, sup∅=0 (unsur terkecil), dan inf∅=1 (unsur terbesar). Latihan: Pada antirantai {a,b}, apakah sup∅ ada? Kunci: Tidak, karena tidak ada unsur terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup kondisi batas atas dan batas bawah bagi himpunan kosong, serta hubungan sup∅ dengan unsur terkecil dan inf∅ dengan unsur terbesar. Kesimpulan tentang keberadaan supremum atau infimum bergantung pada ada atau tidaknya unsur terkecil atau terbesar dalam P; generalisasi ke struktur tak berhingga tetap memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B, B33-02C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-02D tentang pernyataan universal pada himpunan kosong membuat semua unsur menjadi batas atas maupun batas bawah, subbab berikut B33-02E (Poset Tanpa Gabung) mengerjakan mengambil a, b minimal dengan dua batas atas tak sebanding c, d tanpa batas atas terkecil; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
  <details>
  <summary><h3>E. Poset Tanpa Gabung</h3></summary>
  <p><strong>Catatan:</strong> Ketika memakai pasangan sebagai sertifikat, periksa seluruh batas atasnya dan pastikan tidak ada satu pun yang lebih kecil daripada atau sama dengan semua batas atas lainnya. Ketiadaan gabung bagi satu pasangan cukup untuk menunjukkan bahwa poset bukan kisi, tetapi tidak cukup untuk menetapkan sifat lain dari poset tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa suatu poset tidak memiliki gabung dengan memilih dua unsur yang batas-batas atasnya tidak memiliki unsur terkecil, lalu menggunakan pasangan itu sebagai sertifikat.</p>

  <h4>Poin bahasan</h4>
  <p>Memilih unsur a dan b dengan batas-batas atas yang tidak sebanding. • Menunjukkan bahwa batas atas pasangan tersebut tidak memiliki batas atas terkecil. • Menggunakan pasangan itu sebagai sertifikat bahwa poset bukan kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabung a dan b adalah batas atas terkecil bagi {a,b}, jika batas atas terkecil tersebut ada. Pada poset P={a,b,c,d} dengan a&lt;c, a&lt;d, b&lt;c, dan b&lt;d serta tanpa relasi lain di antara unsur berbeda, batas atas {a,b} adalah c dan d. Karena c dan d tidak sebanding, tidak ada batas atas terkecil bagi {a,b}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan semua batas atas bagi pasangan yang dipilih. Untuk contoh ini, Ub({a,b})={c,d}. 2) Periksa apakah ada satu batas atas yang lebih kecil daripada atau sama dengan semua batas atas lainnya. Karena c dan d tidak sebanding, tidak ada batas atas terkecil. 3) Simpulkan bahwa a dan b tidak memiliki gabung. Pasangan ini menjadi sertifikat bahwa P bukan kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil P={a,b,c,d} dengan a&lt;c, a&lt;d, b&lt;c, dan b&lt;d; tidak ada relasi lain di antara unsur berbeda. Batas atas {a,b} ialah {c,d}. Karena c dan d tidak sebanding, tidak ada batas atas terkecil; gabung a dan b tidak ada. Satu pasangan ini menjadi sertifikat bahwa P bukan kisi. Latihan: Tambahkan relasi c&lt;d. Kunci: gabung(a,b)=c.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada cara menunjukkan ketiadaan gabung melalui satu pasangan yang batas-batas atasnya tidak memiliki unsur terkecil. Contoh tersebut menjadi saksi bahwa poset yang diberikan bukan kisi; sifat lain, seperti distributivitas, modularitas, atau kelengkapan, tidak disimpulkan dari sertifikat ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02A, B33-02B, B33-02C; Pemakai: B33-03A; Keterkaitan: Pada B33-03A (Menguji Kisi Berhingga), pembaca perlu menghitung batas bawah dan batas atas untuk semua pasangan; bekal dari B33-02E ialah mengambil a, b minimal dengan dua batas atas tak sebanding c, d tanpa batas atas terkecil. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets.</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Definisi Kisi dan Contoh</h2></summary>
  <p><strong>Catatan:</strong> Setiap pasangan unsur memerlukan temu dan gabung, dan kedua operasi mengikuti relasi urutan. Definisi Bab: L adalah kisi tak kosong dengan a ∧ b = inf{a, b} dan a ∨ b = sup{a, b}. Batas Bab: gabung tidak otomatis bermakna penjumlahan, dan temu tidak otomatis bermakna perkalian.</p>

  <details>
  <summary><h3>A. Menguji Kisi Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Saat menguji poset berhingga, jangan hanya memeriksa beberapa pasangan: syarat menjadi kisi berlaku bagi setiap pasangan unsur. Jumlah unsur juga penting untuk membedakan contoh yang dibahas, yaitu empat unsur pada B₂ dan lima unsur pada M₃, tetapi jumlah unsur saja bukan pengganti pemeriksaan temu dan gabung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji apakah poset berhingga merupakan kisi dengan memeriksa temu dan gabung setiap pasangan, serta membedakan kisi Boolean B₂ yang memiliki empat unsur dari kisi berlian M₃ yang memiliki lima unsur.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa keberadaan temu dan gabung untuk setiap pasangan unsur. • Mengenali B₂=P({p,q}) sebagai kisi Boolean dengan empat unsur. • Membedakan B₂ dari M₃, yaitu kisi berlian dengan lima unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi tak kosong L adalah poset yang setiap pasangan a,b∈L memiliki temu a∧b=inf{a,b} dan gabung a∨b=sup{a,b}. Untuk poset berhingga, pengujian kisi dilakukan dengan memeriksa keberadaan kedua batas tersebut bagi setiap pasangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan setiap pasangan unsur dalam poset berhingga yang diperiksa. 2) Untuk setiap pasangan, tentukan apakah ada batas bawah terbesar dan batas atas terkecil. Jika keduanya ada untuk semua pasangan, poset itu merupakan kisi. 3) Gunakan B₂=P({p,q}) sebagai contoh kisi Boolean dengan empat unsur, lalu bedakan dari M₃ yang memiliki lima unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kisi Boolean B₂=P({p,q}) memiliki tepat empat unsur, yaitu ∅, {p}, {q}, dan {p,q}; operasi temunya adalah irisan dan operasi gabungnya adalah gabungan. Untuk {p} dan {q}, temunya ∅ dan gabungnya {p,q}. Jangan menyebut B₂ sebagai M₃: M₃ adalah kisi berlian dengan lima unsur. Latihan: Berapa banyak unsur pada B₂ dan M₃? Kunci: B₂ memiliki empat unsur, sedangkan M₃ memiliki lima unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pengujian keberadaan temu dan gabung bagi setiap pasangan pada poset berhingga, pengenalan B₂=P({p,q}) sebagai kisi dengan empat unsur, serta pembedaan B₂ dari M₃ yang memiliki lima unsur. Sifat distributif, modular, berbatas, dan lengkap tidak disimpulkan kecuali dinyatakan sebagai hipotesis dan diperiksa secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-02E; Pemakai: B33-03B, B33-03C, B33-03D, B33-03E; Keterkaitan: Pada B33-03B (Kisi Rantai), pembaca perlu memakai minimum dan maksimum untuk setiap pasangan; bekal dari B33-03A ialah menghitung batas bawah dan batas atas untuk semua pasangan. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Kisi Rantai</h3></summary>
  <p><strong>Catatan:</strong> Periksa bahwa pasangan yang digunakan memang berada dalam rantai, sebab pembuktian bahwa nilai minimum dan maksimum menjadi temu dan gabung bergantung pada keterbandingan setiap dua unsur. Ketiadaan unsur terkecil atau terbesar, seperti pada ℤ dengan urutan biasa, tidak menghalangi keberadaan temu dan gabung untuk setiap pasangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan temu dan gabung setiap pasangan pada rantai menggunakan nilai minimum dan maksimum, lalu membuktikan bahwa rantai tersebut merupakan kisi.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan temu dan gabung dengan nilai minimum dan maksimum. • Membuktikan bahwa hasil tersebut memenuhi syarat batas bawah terbesar dan batas atas terkecil. • Menyimpulkan bahwa setiap rantai merupakan kisi untuk setiap pasangan yang diperiksa, termasuk C=ℤ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai C adalah poset yang setiap dua unsurnya dapat dibandingkan. Untuk x≤y dalam C, temu kedua unsur adalah min(x,y)=x dan gabungnya adalah max(x,y)=y. Jika kedua operasi ini tersedia bagi setiap pasangan, C merupakan kisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil pasangan x,y∈C. Karena C adalah rantai, keduanya dapat dibandingkan; misalkan x≤y. 2) Tetapkan x∧y=min(x,y)=x dan x∨y=max(x,y)=y. 3) Verifikasi bahwa setiap batas bawah pasangan bernilai ≤x dan setiap batas atas bernilai ≥y. Dengan demikian, x adalah batas bawah terbesar dan y adalah batas atas terkecil, sehingga pasangan tersebut memiliki temu dan gabung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, temu dua unsur adalah nilai yang lebih kecil dan gabungnya nilai yang lebih besar. Maka a∧1=a dan a∨1=1; untuk 0 dan a diperoleh 0∧a=0 serta 0∨a=a. Setiap pasangan memiliki kedua batas tersebut, sehingga C₃ adalah kisi. Contoh lain: ℤ dengan urutan biasa merupakan kisi karena setiap pasangan memiliki nilai minimum dan maksimum, meskipun ℤ tidak memiliki unsur terkecil maupun unsur terbesar. Latihan: Hitung 0∨1 dan a∧a. Kunci: 1 dan a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada rantai dengan urutan yang membuat setiap pasangan unsur dapat dibandingkan. Temu dan gabung ditentukan melalui nilai minimum dan maksimum; hasil ini tidak boleh diterapkan pada poset yang bukan rantai tanpa memeriksa kembali syarat keberadaan batas-batas tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A; Pemakai: B33-03C; Keterkaitan: Pada B33-03C (Kisi Pembagi), pembaca perlu memakai FPB sebagai pembagi terbesar bersama dan KPK sebagai kelipatan persekutuan terkecil; bekal dari B33-03B ialah memakai minimum dan maksimum untuk setiap pasangan. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Kisi Pembagi</h3></summary>
  <p><strong>Catatan:</strong> Pada urutan membagi, arah perbandingan ditentukan oleh keterbagian, bukan oleh urutan biasa bilangan bulat. Karena itu, pastikan bahwa FPB memang merupakan batas bawah terbesar dan KPK batas atas terkecil menurut urutan membagi, lalu periksa bahwa keduanya membagi N sebelum menyatakan ketertutupan D_N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan FPB sebagai pembagi bersama terbesar dan KPK sebagai kelipatan bersama terkecil, serta memeriksa ketertutupan himpunan pembagi-pembagi N terhadap kedua operasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan FPB sebagai pembagi bersama terbesar dan KPK sebagai kelipatan bersama terkecil. • Membatasi pembahasan pada himpunan pembagi-pembagi N dengan urutan membagi. • Memastikan hasil FPB dan KPK tetap berada dalam himpunan pembagi yang diperiksa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan bilangan bulat positif dengan urutan membagi, temu dua bilangan a dan b adalah FPB(a,b), sedangkan gabungnya adalah KPK(a,b). FPB(a,b) membagi a dan b, serta setiap pembagi bersama a dan b membagi FPB(a,b). KPK(a,b) merupakan kelipatan a dan b, serta membagi setiap kelipatan bersama keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan FPB(a,b). Pastikan FPB(a,b) membagi a dan b serta setiap pembagi bersama a dan b membagi FPB(a,b). 2) Tentukan KPK(a,b). Pastikan KPK(a,b) merupakan kelipatan a dan b serta membagi setiap kelipatan bersama keduanya. 3) Jika a,b∣N, periksa bahwa FPB(a,b)∣N dan KPK(a,b)∣N. Dengan demikian, kedua hasil tetap berada dalam himpunan pembagi-pembagi N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂={1,2,3,4,6,12} dengan urutan membagi, temu adalah FPB dan gabung adalah KPK. Untuk 4 dan 6, FPB(4,6)=2 dan KPK(4,6)=12; keduanya berada di D₁₂. Latihan: Hitung 2∧3 dan 2∨3 pada D₁₂. Kunci: 1 dan 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada kisi pembagi D_N dengan urutan membagi, penggunaan FPB dan KPK sebagai temu dan gabung, serta pemeriksaan bahwa hasil operasinya tetap menjadi pembagi N. Penerapan pada kisi lain memerlukan pemeriksaan tersendiri atas urutan dan syarat keberadaan operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A, B33-03B; Pemakai: B33-22A; Keterkaitan: Pada B33-22A (Dossier Kisi Pembagi D₁₂), pembaca perlu membangun relasi habis-bagi; bekal dari B33-03C ialah memakai FPB sebagai pembagi terbesar bersama dan KPK sebagai kelipatan persekutuan terkecil. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Kisi Subruang</h3></summary>
  <p><strong>Catatan:</strong> Selalu nyatakan ruang vektor ambien V karena pengertian subruang dan batas yang dibahas bergantung pada ruang tersebut. Pada contoh, (1,1) menunjukkan secara langsung bahwa U∪W tidak tertutup terhadap penjumlahan, sehingga tidak dapat menggantikan U+W sebagai gabung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan temu subruang sebagai irisan dan gabung subruang sebagai jumlah subruang, serta menjelaskan mengapa gabungan biasa umumnya bukan subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan irisan sebagai batas bawah terbesar bagi subruang. • Menentukan jumlah subruang sebagai batas atas terkecil dan menyebutkan ruang vektor ambiennya. • Membedakan rentang gabungan subruang dari gabungan himpunan biasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang U,W≤V dalam ruang vektor ambien V, temu U dan W adalah U∩W, yaitu subruang terbesar yang termuat dalam U dan W. Gabung U dan W adalah jumlah U+W=span(U∪W), yaitu subruang terkecil yang memuat U dan W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan U∩W. Irisan ini termuat dalam U dan W serta memuat setiap subruang yang termuat dalam keduanya, sehingga menjadi batas bawah terbesar. 2) Tentukan U+W=span(U∪W). Subruang ini memuat U dan W serta termuat dalam setiap subruang yang memuat keduanya, sehingga menjadi batas atas terkecil. 3) Jangan menyamakan U+W dengan gabungan biasa U∪W. Rentang gabungan menghasilkan subruang, sedangkan gabungan biasa belum tentu merupakan subruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam V=ℚ², tetapkan U=span{(1,0)} dan W=span{(0,1)}. Irisannya hanya {(0,0)}, sehingga U∧W={0}; jumlah U+W=ℚ², sehingga U∨W=ℚ². Gabungan himpunan U∪W bukan subruang karena (1,0)+(0,1)=(1,1) tidak berada di U maupun W. Latihan: Tentukan temu dan gabung dua garis yang sama. Kunci: Keduanya adalah garis itu sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berlaku untuk subruang U dan W dalam ruang vektor ambien V. Temu ditentukan dengan irisan, sedangkan gabung ditentukan dengan jumlah subruang U+W=span(U∪W); gabungan biasa tidak dianggap sebagai gabung kisi kecuali terbukti merupakan batas atas terkecil dalam kelas subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03A; Pemakai: B33-13C; Keterkaitan: Pada B33-13C (Modularitas Kisi Subruang), pembaca perlu ambil u∈(A+B)∩C, u=a+b, A⊆C; bekal dari B33-03D ialah irisan sebagai batas bawah terbesar. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Himpunan Kuasa sebagai Contoh Urutan</h3></summary>
  <p><strong>Catatan:</strong> Untuk memastikan bahwa irisan dan gabungan benar-benar merupakan temu dan gabung, gunakan urutan inklusi dan periksa sifat batasnya, bukan hanya operasi pada unsur-unsurnya. Pembahasan ini tidak membuktikan ulang sifat komplemen atau sifat kisi lainnya yang dirujuk pada Buku 32.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan urutan inklusi pada himpunan kuasa untuk menentukan temu sebagai irisan dan gabung sebagai gabungan.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan inklusi sebagai urutan pada himpunan kuasa. • Menentukan temu melalui irisan dan gabung melalui gabungan. • Merujuk struktur Boolean pada Buku 32 tanpa membuktikan ulang sifat komplemen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan X, himpunan kuasa P(X) adalah himpunan semua bagian dari X yang diurutkan menurut inklusi. Bagi A,B⊆X, temu A dan B adalah A∩B, sedangkan gabungnya adalah A∪B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan inklusi untuk memeriksa bahwa A∩B termuat dalam A dan B. Setiap bagian X yang termuat dalam A dan B juga termuat dalam A∩B, sehingga irisan merupakan temu. 2) Periksa bahwa A dan B termuat dalam A∪B. Setiap bagian X yang memuat A dan B juga memuat A∪B, sehingga gabungan merupakan gabung. 3) Batasi pembahasan pada makna batas dalam urutan inklusi. Pembahasan struktur Boolean lebih lanjut, termasuk sifat komplemen, merujuk pada Buku 32 dan tidak dibuktikan ulang di sini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), urutan inklusi memberi {1}∧{2}=∅ dan {1}∨{2}={1,2}. Untuk pasangan {1} dan {1,2}, temunya {1} dan gabungnya {1,2}. Operasi ini adalah irisan dan gabungan himpunan. Latihan: Tentukan temu {2} dan {1,2}. Kunci: {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup urutan inklusi pada P(X), penentuan temu melalui irisan, dan penentuan gabung melalui gabungan. Sifat struktur Boolean yang lebih lanjut, termasuk komplemen, berada di luar pembuktian unit ini dan dirujuk pada Buku 32; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02C, B33-03A; Pemakai: B33-18B; Keterkaitan: Pada B33-18B (Himpunan Kuasa Bersifat Lengkap), pembaca perlu gabungan keluarga sembarang sebagai batas atas terkecil; bekal dari B33-03E ialah menggunakan relasi inklusi himpunan. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Hukum Kisi dan Rekonstruksi Urutan</h2></summary>
  <p><strong>Catatan:</strong> Operasi aljabar dan relasi urutan saling menentukan satu sama lain. Definisi Bab: operasi ∧ dan ∨ memenuhi hukum komutatif, asosiatif, idempoten, dan penyerapan; a ≤ b jika dan hanya jika a ∧ b = a. Batas Bab: tidak mensyaratkan hukum distributif untuk semua kisi.</p>

  <details>
  <summary><h3>A. Hukum Komutatif dan Idempoten</h3></summary>
  <p><strong>Catatan:</strong> Keunikan batas hanya dapat digunakan setelah keberadaan batas bawah terbesar atau batas atas terkecil dipastikan. Contoh pada D₁₂ menggambarkan hukum yang dibahas, tetapi tidak menggantikan pembuktian umum berdasarkan definisi temu dan gabung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan hukum komutatif dan idempoten untuk temu dan gabung dengan menggunakan keunikan batas bawah terbesar dan batas atas terkecil.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan keunikan batas untuk membuktikan komutativitas pada pasangan yang urutan masukannya ditukar. • Menggunakan pasangan berunsur sama untuk membuktikan hukum idempoten. • Membuktikan kedua hukum dari sifat batas, bukan dari analogi aritmetika.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi, operasi temu ∧ dan gabung ∨ bersifat komutatif, asosiatif, dan idempoten, serta memenuhi hukum absorpsi. Urutan dapat dipulihkan melalui a≤b jika dan hanya jika a∧b=a. Temu a∧b adalah batas bawah terbesar pasangan {a,b}, sedangkan gabung a∨b adalah batas atas terkecilnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Menukar a dan b tidak mengubah himpunan batas bawah ataupun batas atas pasangan tersebut. Karena batas bawah terbesar dan batas atas terkecil masing-masing unik, diperoleh a∧b=b∧a dan a∨b=b∨a. 2) Untuk pasangan (a,a), unsur a sendiri merupakan batas bawah terbesar dan batas atas terkecil bagi pasangan itu. 3) Dari keunikan batas tersebut diperoleh a∧a=a dan a∨a=a. Kedua hukum ini berasal dari definisi batas, bukan dari analogi dengan operasi aritmetika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, operasi gabung komutatif dan idempoten: 2∨3=KPK(2,3)=6=3∨2, serta 4∨4=4. Operasi temu juga idempoten: 6∧6=6. Latihan: Hitung 3∧2 dan 3∧3. Kunci: 1 dan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membuktikan komutativitas dan hukum idempoten untuk temu dan gabung menggunakan keunikan batas bawah terbesar dan batas atas terkecil. Asosiativitas, hukum absorpsi, dan pemulihan urutan dinyatakan sebagai sifat kisi, tetapi bukan fokus pembuktian unit ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-04B, B33-04C, B33-04D, B33-04E; Keterkaitan: Pada B33-04B (Asosiatif Melalui Batas), pembaca perlu kedua pengelompokan gabung memiliki himpunan batas atas yang sama bagi tiga unsur; bekal dari B33-04A ialah memakai ketunggalan batas pada pasangan tak terurut dan himpunan tunggal. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Asosiatif Melalui Batas</h3></summary>
  <p><strong>Catatan:</strong> Untuk menggunakan argumen keunikan, pastikan kedua ekspresi benar-benar merupakan batas atas terkecil bagi tripel yang sama. Jika membahas operasi temu, tukarkan secara konsisten peran batas atas dengan batas bawah; jangan menyimpulkan hukum tersebut hanya dari kesamaan pada satu contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kedua pengelompokan operasi gabung memiliki batas atas terkecil yang sama untuk suatu tripel dan, berdasarkan keunikan batas tersebut, kedua hasilnya sama.</p>

  <h4>Poin bahasan</h4>
  <p>Kedua pengelompokan operasi gabung memiliki batas atas terkecil yang sama untuk suatu tripel. • Keunikan batas atas terkecil menjamin kesamaan kedua hasil pengelompokan. • Pernyataan dual berlaku untuk operasi temu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi, batas atas terkecil dari {a,b,c} adalah unsur terkecil yang merupakan batas atas bagi ketiga unsur tersebut. Notasi lokal untuk salah satu pengelompokan operasi gabung ialah (a∨b)∨c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan bahwa batas atas bagi (a∨b)∨c tepat merupakan batas atas bagi a, b, dan c. 2) Tunjukkan bahwa a∨(b∨c) juga merupakan batas atas terkecil bagi himpunan {a,b,c}. Karena batas atas terkecil bersifat unik, diperoleh (a∨b)∨c=a∨(b∨c). 3) Dengan menukar peran batas atas dan batas bawah, diperoleh hukum asosiatif untuk operasi temu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, hitung (0∨a)∨1=a∨1=1 dan 0∨(a∨1)=0∨1=1. Kedua pengelompokan mempunyai batas atas terkecil yang sama, yaitu 1. Secara umum, kedua ekspresi merupakan batas atas terkecil dari {x,y,z}, sehingga sama berdasarkan keunikan. Latihan: hitung (1∧a)∧0 dan 1∧(a∧0). Kunci: keduanya 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada kesamaan batas atas terkecil bagi tiga unsur dalam kedua pengelompokan operasi gabung, penggunaan keunikan batas tersebut, dan pernyataan dual untuk operasi temu. Sifat distributif, modular, berbatas, dan lengkap tidak diasumsikan, kecuali jika dinyatakan secara eksplisit sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A; Pemakai: B33-04C, B33-04D, B33-04E; Keterkaitan: Pada B33-04C (Hukum Penyerapan dari Ketaksamaan), pembaca perlu a∧b≤a; bekal dari B33-04B ialah kedua pengelompokan gabung memiliki himpunan batas atas yang sama bagi tiga unsur. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Hukum Penyerapan dari Ketaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Contoh pada kisi pembagi 12 menggunakan FPB sebagai temu dan KPK sebagai gabung; karena itu, perhitungan tersebut bergantung pada urutan pembagian dan himpunan pembagi yang dimaksud. Jangan menganggap perhitungan FPB dan KPK berlaku pada sembarang urutan tanpa memeriksa definisi operasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan hubungan a∧b≤a dan prinsip dualnya untuk membuktikan hukum penyerapan melalui operasi gabung dan temu.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi temu memenuhi a∧b≤a. • Menggabungkan a dengan a∧b menghasilkan a. • Pernyataan dual berlaku untuk operasi temu dan gabung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi, berlaku a∧b≤a≤a∨b. Hukum penyerapan menyatakan bahwa a∧(a∨b)=a dan a∨(a∧b)=a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena a≤a∨b, unsur a merupakan batas bawah bagi a dan a∨b. Batas bawah terbesar keduanya adalah a, sehingga a∧(a∨b)=a. 2) Karena a∧b≤a, unsur a merupakan batas atas bagi a dan a∧b. Batas atas terkecil keduanya adalah a, sehingga a∨(a∧b)=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, 2∧3=FPB(2,3)=1. Maka 2∨(2∧3)=KPK(2,1)=2, sesuai hukum penyerapan. Secara dual, 2∧(2∨3)=FPB(2,6)=2. Latihan: hitung 4∨(4∧6) dan 4∧(4∨6). Kunci: keduanya 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup hubungan a∧b≤a, hukum a∨(a∧b)=a, serta bentuk dual a∧(a∨b)=a. Sebelum menerapkan hasil pada suatu urutan atau kisi, pastikan operasi temu dan gabung yang digunakan memang memenuhi definisinya dan batas yang diperlukan tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A, B33-04B; Pemakai: B33-04D, B33-04E; Keterkaitan: Pada B33-04D (Urutan dari Hukum Aljabar), pembaca perlu membuktikan relasi a ∧ b = a bersifat refleksif, antisimetris, dan transitif; bekal dari B33-04C ialah a∧b≤a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Urutan dari Hukum Aljabar</h3></summary>
  <p><strong>Catatan:</strong> Relasi a≤b iff a∧b=a baru dapat diperlakukan sebagai urutan setelah sifat refleksif, antisimetris, dan transitif dibuktikan dari hukum operasi yang berlaku. Saat memulihkan batas, periksa kedua bagiannya: unsur hasil operasi harus menjadi batas, dan setiap batas lain harus berada di bawahnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan refleksivitas, antisimetris, dan transitivitas relasi a∧b=a, menggunakan hukum penyerapan untuk memperoleh kriteria melalui operasi gabung, serta memulihkan operasi batas dari relasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan refleksivitas, antisimetris, dan transitivitas relasi a∧b=a. • Menggunakan hukum penyerapan untuk memperoleh kriteria relasi melalui operasi gabung. • Memulihkan batas bawah dan batas atas dari operasi yang digunakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi didefinisikan dengan a≤b jika dan hanya jika a∧b=a. Notasi lokalnya adalah a≤b iff a∧b=a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Refleksivitas mengikuti idempotensi, yaitu x∧x=x. 2) Untuk antisimetris, jika x∧y=x dan y∧x=y, komutativitas memberi x=y. 3) Untuk transitivitas, jika x∧y=x dan y∧z=y, asosiativitas memberi x∧z=(x∧y)∧z=x∧(y∧z)=x∧y=x. 4) Hukum penyerapan memberikan kriteria dual melalui operasi gabung. Selain itu, jika x≤a dan x≤b, maka x∧(a∧b)=(x∧a)∧b=x∧b=x; dengan demikian, a∧b merupakan batas bawah terbesar bagi a dan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan x≤y jika x∧y=x. Refleksivitas mengikuti x∧x=x. Jika x∧y=x dan y∧x=y, komutativitas memberi x=y. Jika x∧y=x dan y∧z=y, asosiativitas memberi x∧z=(x∧y)∧z=x∧(y∧z)=x∧y=x; jadi transitif. Latihan: apakah a≤1 menurut definisi? Kunci: ya, sebab a∧1=a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan meliputi pembuktian tiga sifat relasi yang didefinisikan oleh a∧b=a, kriteria dual melalui gabung yang diperoleh dengan hukum penyerapan, dan pemulihan batas bawah dari operasi temu. Kesimpulan memerlukan operasi yang memenuhi hukum idempotensi, komutativitas, asosiativitas, dan penyerapan yang digunakan dalam pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01E, B33-04A, B33-04B, B33-04C; Pemakai: B33-04E; Keterkaitan: Pada B33-04E (Monotonisitas Operasi Kisi), pembaca perlu a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; bekal dari B33-04D ialah membuktikan relasi a ∧ b = a bersifat refleksif, antisimetris, dan transitif. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Monotonisitas Operasi Kisi</h3></summary>
  <p><strong>Catatan:</strong> Dalam contoh pada D₁₂, kesamaan 2∧4=6∧4 terjadi karena kedua hasilnya 2, sedangkan untuk operasi gabung diperoleh ketaksamaan ketat 4&lt;12. Perbedaan ini menunjukkan bahwa monotonisitas menjamin ketaksamaan, bukan kesamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan monotonisitas operasi temu dan gabung pada kisi dari pelestarian operasi oleh suatu peta antar-kisi.</p>

  <h4>Poin bahasan</h4>
  <p>Jika a≤b, maka a∧c≤b∧c dan a∨c≤b∨c. • Pembuktian monotonisitas menggunakan sifat batas. • Ketaksamaan hasil tidak harus berupa kesamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi temu dan gabung pada kisi bersifat monoton terhadap setiap argumennya. Secara khusus, jika a≤b dan c tetap, maka a∧c≤b∧c serta a∨c≤b∨c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena a∧c≤a≤b dan a∧c≤c, unsur a∧c merupakan batas bawah bagi b dan c. Maka a∧c≤b∧c. 2) Karena a≤b≤b∨c dan c≤b∨c, unsur b∨c merupakan batas atas bagi a dan c. Maka a∨c≤b∨c. 3) Kesimpulan berupa ketaksamaan; kesamaan hanya berlaku jika dapat dibuktikan secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, 2≤6. Dengan c=4, diperoleh 2∧4=2 dan 6∧4=2, sehingga 2∧4≤6∧4; juga 2∨4=4≤12=6∨4. Ini mengilustrasikan monotonisitas peta x↦x∧c dan x↦x∨c. Latihan: gunakan 3≤12 dan c=4. Kunci: 3∧4=1≤4=12∧4, serta 3∨4=12=12∨4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada monotonisitas operasi temu dan gabung dalam kisi, pembuktian berdasarkan sifat batas, serta pembedaan antara ketaksamaan dan kesamaan. Tidak ada asumsi tentang sifat distributif, modular, atau lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-04A, B33-04B, B33-04C, B33-04D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-04E tentang a≤b memberi a∧c≤b∧c dan a∨c≤b∨c, subbab berikut B33-05A (Poset Dual) mengerjakan memeriksa aksioma pada urutan terbalik; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Dualitas dan Pembalikan Urutan</h2></summary>
  <p><strong>Catatan:</strong> Teorema dual menukar unsur terbesar dan terkecil secara sistematis. Definisi Bab: Lᵒᵖ memakai urutan terbalik ≥; temu pada Lᵒᵖ sama dengan gabung pada L dan sebaliknya. Batas Bab: anti-isomorfisme tidak sama dengan isomorfisme monoton.</p>

  <details>
  <summary><h3>A. Poset Dual</h3></summary>
  <p><strong>Catatan:</strong> Pada poset dual, istilah minimal dan maksimal tidak selalu sama dengan terkecil dan terbesar: unsur minimal tidak harus berada di bawah semua unsur, dan unsur maksimal tidak harus berada di atas semua unsur. Dalam contoh pembagi 18, 18 dan 1 memang merupakan unsur terbesar dan terkecil karena seluruh pembagi 18 berada di antaranya menurut urutan pembagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk poset dual dan menentukan perubahan peran unsur minimal, maksimal, terkecil, dan terbesar.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa pembalikan urutan tetap memenuhi aksioma poset. • Membalik arah relasi pada diagram poset. • Memahami bahwa unsur maksimal pada poset asal menjadi unsur minimal pada poset dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Poset dual Pᵒᵖ memiliki himpunan pembawa yang sama dengan P dan relasi x≤op y jika dan hanya jika y≤P x. Jika L adalah kisi, kisi dual Lᵒᵖ memakai urutan terbalik; temu pada Lᵒᵖ adalah gabung pada L, dan gabung pada Lᵒᵖ adalah temu pada L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Balik arah relasi pada setiap pasangan. Refleksivitas tetap berlaku karena x≤x; antisimetris tetap berlaku karena kedua arah relasi pada P mengakibatkan kesamaan; transitivitas tetap berlaku dengan urutan rantai yang dibalik. 2) Balik arah setiap panah pada diagram poset untuk memperoleh diagram poset dual. 3) Unsur maksimal pada P menjadi unsur minimal pada Pᵒᵖ, sedangkan unsur terkecil pada P menjadi unsur terbesar pada Pᵒᵖ. Himpunan pembawanya tidak berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset pembagi 18 dengan urutan pembagian, unsur terbesar pada poset asal ialah 18, sehingga menjadi unsur terkecil pada urutan dual. Unsur terkecil asal, yaitu 1, menjadi unsur terbesar pada dual. Latihan: tentukan unsur minimal poset dual pembagi 18. Kunci: hanya 18, karena 18 adalah unsur terbesar pada poset asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pembalikan relasi dan pemeriksaan aksioma poset, pembalikan arah pada diagram, serta perubahan peran unsur maksimal, minimal, terkecil, dan terbesar. Generalisasi ke poset tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-05B, B33-05C, B33-05D, B33-05E; Keterkaitan: Pada B33-05B (Kisi Dual), pembaca perlu menunjukkan batas pada urutan dual menukar kedua operasi; bekal dari B33-05A ialah memeriksa aksioma pada urutan terbalik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Kisi Dual</h3></summary>
  <p><strong>Catatan:</strong> Pada contoh D₁₈, lambang ∧ᵈ menyatakan temu dalam kisi dual, sehingga nilainya adalah KPK pada kisi asal; sebaliknya, ∨ᵈ bernilai FPB pada kisi asal. Pastikan lambang operasi ditafsirkan menurut urutan dual, bukan langsung menurut operasi pada kisi asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan operasi pada kisi dual dengan mempertukarkan batas atas dan batas bawah.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa batas pada urutan dual menghasilkan operasi yang tertukar. • Menurunkan hukum dual dengan menukar operasi temu dan gabung. • Mempertahankan himpunan pembawa saat membentuk kisi dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi dual Lᵒᵖ memiliki himpunan pembawa yang sama dengan L dan urutan yang dibalik. Batas atas pada Lᵒᵖ berkorespondensi dengan batas bawah pada L, sedangkan batas bawah pada Lᵒᵖ berkorespondensi dengan batas atas pada L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perhatikan bahwa batas bawah bersama dalam urutan dual adalah batas atas bersama dalam urutan asal. 2) Simpulkan bahwa temu pada Lᵒᵖ sama dengan gabung pada L, dan gabung pada Lᵒᵖ sama dengan temu pada L (∧ᵈ = ∨ dan ∨ᵈ = ∧). 3) Pada himpunan pembagi 12, pemetaan d↦12/d membalik relasi habis-bagi dan menjadi anti-isomorfisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₈, temu asal 6 dan 9 adalah FPB=3, sedangkan gabung asal adalah KPK=18. Pada kisi dual, temu menjadi gabung asal dan gabung menjadi temu asal; jadi 6∧ᵈ9=18 dan 6∨ᵈ9=3. Latihan: hitung 2∧ᵈ6 dan 2∨ᵈ6. Kunci: 6 dan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan meliputi pertukaran batas atas dan batas bawah, penurunan operasi dan hukum dual, serta kekekalan himpunan pembawa. Contoh menunjukkan perhitungan untuk kasus yang dinyatakan; klaim umum memerlukan pembuktian berdasarkan definisi batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A; Pemakai: B33-05C, B33-05D, B33-05E; Keterkaitan: Pada B33-05C (Pembuktian Dual yang Sah), pembaca perlu menukar ketaksamaan, temu/gabung, dan batas atas/bawah; bekal dari B33-05B ialah menunjukkan batas pada urutan dual menukar kedua operasi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Pembuktian Dual yang Sah</h3></summary>
  <p><strong>Catatan:</strong> Saat menyusun pernyataan dual, kuantor seperti “untuk setiap” atau “terdapat” dan domain tempat variabel diambil harus tetap dipertahankan. Jika hipotesis mencakup keberadaan temu atau gabung sembarang, pastikan keberadaan batas yang dimaksud tetap dijamin pada struktur yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip dualitas pada seluruh rangkaian argumen dengan mempertahankan kuantor, domain, dan hipotesisnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menukar ketaksamaan, operasi temu dan gabung, serta batas atas dan batas bawah secara konsisten. • Mempertahankan kuantor dan domain dalam pernyataan dual. • Menghasilkan dan membuktikan teorema dual melalui kisi dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip dualitas mengubah pernyataan tentang suatu kisi dengan membalik urutannya, menukar ≤ dengan ≥, ∧ dengan ∨, serta batas bawah dengan batas atas, sambil mempertahankan domain dan kuantor yang berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti setiap ≤ dengan ≥, ∧ dengan ∨, serta batas bawah atau terbesar dengan batas atas atau terkecil, sesuai perannya dalam pernyataan. 2) Pertahankan kuantor, domain, dan hipotesis; jangan mengubahnya hanya karena operasi pada pernyataan telah ditukar. 3) Terapkan teorema yang sesuai pada kisi dual untuk membuktikan pernyataan dual. Sebagai contoh kerja, dual dari ketertutupan terhadap temu sembarang menjadi ketertutupan terhadap gabung sembarang pada operator interior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, temu dual adalah KPK. Maka (2∧ᵈ3)∧ᵈ4=KPK(KPK(2,3),4)=KPK(6,4)=12, sedangkan 2∧ᵈ(3∧ᵈ4)=KPK(2,KPK(3,4))=KPK(2,12)=12. Latihan: verifikasi komutativitas temu dual untuk 2 dan 6. Kunci: kedua urutan memberi KPK(2,6)=6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada pertukaran relasi, operasi temu dan gabung, serta batas atas dan batas bawah; pemeliharaan kuantor dan domain; dan pembuktian pernyataan dual melalui kisi dual. Sifat distributif, modular, berbatas, dan lengkap hanya boleh digunakan jika tercantum sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B; Pemakai: B33-05E; Keterkaitan: Pada B33-05E (Pemindahan Contoh Tandingan Dual), pembaca perlu membalik poset tanpa gabung menjadi poset tanpa temu; bekal dari B33-05C ialah menukar ketaksamaan, temu/gabung, dan batas atas/bawah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Contoh Kisi Swadual</h3></summary>
  <p><strong>Catatan:</strong> Komplemen selalu bergantung pada himpunan semesta yang dipilih. Pada contoh ini U={u,v,w}; jika semestanya berubah, nilai C({v}) juga dapat berubah. Pastikan pula bahwa kedua himpunan yang dibandingkan berada dalam himpunan kuasa dari semesta yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun anti-isomorfisme eksplisit melalui operasi komplemen pada himpunan kuasa dan membuktikan bahwa pemetaan tersebut membalik urutan.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan C(A)=U∖A. • Membuktikan bahwa A⊆B mengakibatkan C(B)⊆C(A). • Memverifikasi bahwa C²(A)=A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan semesta U, pemetaan komplemen C:P(U)→P(U) didefinisikan oleh C(A)=U∖A. Pemetaan ini membalik inklusi dan memenuhi C(C(A))=A. Jika semesta dinotasikan X, definisi yang sama ditulis C:P(X)→P(X), C(A)=X∖A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika A⊆B, setiap unsur di U∖B juga berada di U∖A. Jadi, C(B)⊆C(A). 2) Hitung C(C(A))=A. Dengan demikian, C bijektif dan inversnya sama dengan C. 3) Karena C bijektif dan membalik arah inklusi, C merupakan anti-isomorfisme urutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({u,v,w}), definisikan C(A)=U∖A dengan U={u,v,w}. Karena {u}⊆{u,v}, citranya memenuhi C({u,v})={w}⊆{v,w}=C({u}); arah inklusi berbalik. Peta C adalah involusi, sebab C(C(A))=A. Latihan: tentukan C({v}). Kunci: {u,w}; menerapkan C sekali lagi menghasilkan {v}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada definisi C(A)=U∖A pada himpunan kuasa, pembalikan inklusi A⊆B menjadi C(B)⊆C(A), dan verifikasi C²(A)=A. Apabila semesta ditulis X, gunakan X sebagai pengganti U secara konsisten; jangan menerapkan hasil pada urutan atau kisi lain tanpa memeriksa domain dan relasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-05D tentang memberi anti-isomorfisme eksplisit pada himpunan kuasa melalui komplemen, subbab berikut B33-05E (Pemindahan Contoh Tandingan Dual) mengerjakan membalik poset tanpa gabung menjadi poset tanpa temu; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Pemindahan Contoh Tandingan Dual</h3></summary>
  <p><strong>Catatan:</strong> Saat menggunakan poset dual, pastikan batas atas pada poset asal memang bersesuaian dengan batas bawah pada poset dual, dan jangan menyamakan kegagalan gabung pada poset asal dengan kegagalan temu pada poset dual. Tidak ada kesimpulan mengenai sifat distributif, modular, atau kelengkapan tanpa pemeriksaan tersendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah contoh tandingan ketiadaan gabung pada suatu poset menjadi contoh tandingan ketiadaan temu pada poset dual dengan label unsur yang tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Membalik poset yang tidak memiliki gabung untuk memperoleh poset yang tidak memiliki temu. • Mempertahankan label unsur pada poset dual. • Membedakan kegagalan keberadaan gabung dari kegagalan keberadaan temu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada poset dual, arah urutan dibalik, sedangkan unsur dan labelnya tetap. Untuk poset asal, pasangan a,b tidak memiliki gabung jika batas atas minimalnya, yaitu c dan d, tidak sebanding. Notasi lokal yang digunakan adalah P={a, b&lt;c, d}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pada poset asal, periksa pasangan a,b. Jika batas atas minimalnya adalah c dan d yang tidak sebanding, pasangan tersebut tidak memiliki gabung.
2. Balik arah urutan untuk membentuk poset dual tanpa mengganti label unsur. Batas bawah pasangan a,b pada poset dual bersesuaian dengan batas atas pasangan tersebut pada poset asal.
3. Karena c dan d tidak memiliki unsur terkecil sebagai batas atas pada poset asal, pasangan a,b tidak memiliki temu pada poset dual. Catat bahwa kegagalan gabung dan kegagalan temu terjadi pada poset yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada poset P={p,q,c,d}, dengan p&lt;c,d dan q&lt;c,d serta c,d tidak sebanding, pasangan p,q tidak mempunyai gabung. Pada poset dual, pasangan p,q tidak mempunyai temu karena batas bawahnya pada poset dual bersesuaian dengan batas atas asal {c,d}, yang tidak memiliki unsur terkecil pada urutan asal.
Latihan: Apa saksi kegagalan gabung p,q pada poset asal?
Kunci: Batas atas c dan d tidak sebanding, sehingga tidak ada batas atas terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini hanya membahas pemindahan contoh tandingan ketiadaan gabung menjadi contoh tandingan ketiadaan temu melalui pembalikan urutan, dengan label unsur tetap. Kesimpulannya terbatas pada poset dan hipotesis yang disebutkan; untuk kisi lain, syarat operasinya perlu diperiksa kembali.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-05A, B33-05B, B33-05C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-05E tentang membalik poset tanpa gabung menjadi poset tanpa temu, subbab berikut B33-06A (Ketertutupan Subkisi) mengerjakan menguji ketertutupan operasi yang diwarisi untuk semua pasangan; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 1: Ordered Sets dan Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Subkisi dan Interval</h2></summary>
  <p><strong>Catatan:</strong> Subposet yang membentuk kisi secara internal belum tentu merupakan subkisi. Definisi Bab: S adalah subkisi bila tertutup terhadap ∧ dan ∨ yang diwarisi dari L; interval [a, b] = {x : a ≤ x ≤ b}. Batas Bab: batas pada S bisa berbeda dari batas pada L, dan himpunan bagian kosong tidak dianggap sebagai kisi.</p>

  <details>
  <summary><h3>A. Ketertutupan Subkisi</h3></summary>
  <p><strong>Catatan:</strong> Untuk menyimpulkan bahwa suatu himpunan bagian merupakan subkisi, periksa setiap pasangan unsur terhadap kedua operasi warisan, bukan hanya beberapa pasangan atau urutan unsurnya. Perhitungan pada contoh ini membuktikan ketertutupan untuk himpunan yang disebutkan, tetapi tidak menggantikan pembuktian bagi himpunan lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FPB dan KPK untuk keenam pasangan berbeda tak berurutan dalam S={1, 2, 6, 12}, lalu memeriksa apakah S tertutup terhadap operasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji operasi temu dan gabung warisan pada setiap pasangan unsur. • Memastikan bahwa pembatasan operasi memenuhi hukum-hukum kisi. • Membedakan ketertutupan operasi dari kondisi yang hanya berkaitan dengan urutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subkisi S adalah himpunan bagian kisi yang tertutup terhadap operasi temu dan gabung warisan. Pada kisi pembagi 12, operasi tersebut adalah FPB dan KPK. Interval [a,b]={x:a≤x≤b} memakai operasi temu dan gabung yang sama seperti kisi induknya. Notasi lokal: S={1, 2, 6, 12}, himpunan pembagi 12.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung FPB dan KPK untuk keenam pasangan berbeda tak berurutan dalam S: (1,2) menghasilkan 1 dan 2; (1,6) menghasilkan 1 dan 6; (1,12) menghasilkan 1 dan 12; (2,6) menghasilkan 2 dan 6; (2,12) menghasilkan 2 dan 12; serta (6,12) menghasilkan 6 dan 12.
2. Periksa bahwa setiap hasil berada di S. Karena semua hasil temu dan gabung tetap di S, S tertutup terhadap operasi warisan.
3. Gunakan fakta bahwa operasi temu dan gabung yang dibatasi dari kisi induk tetap memenuhi hukum-hukum kisi. Dengan demikian, S merupakan subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi pembagi 12, ambil S={1,2,6,12}. Untuk pasangan 2,6 diperoleh temu 2 dan gabung 6; untuk 2,12 diperoleh temu 2 dan gabung 12; untuk 6,12 diperoleh temu 6 dan gabung 12. Pasangan yang melibatkan 1 juga menghasilkan unsur S. Jadi S tertutup terhadap FPB dan KPK dan merupakan subkisi.
Latihan: Apakah {1,2,4,12} tertutup?
Kunci: Ya. FPB dan KPK setiap pasangan unsur tetap berada di dalam himpunan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memeriksa ketertutupan terhadap operasi temu dan gabung warisan untuk semua pasangan, serta konsekuensi pembatasan operasi terhadap hukum-hukum kisi. Ketertutupan operasi menjadi fokusnya; kondisi yang hanya membahas urutan tidak boleh dianggap cukup tanpa pemeriksaan operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-06B, B33-06C, B33-06D, B33-06E; Keterkaitan: Pada B33-06B (Kisi Internal yang Bukan Subkisi), pembaca perlu mengambil himpunan bagian {0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; bekal dari B33-06A ialah menguji ketertutupan operasi yang diwarisi untuk semua pasangan. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Kisi Internal yang Bukan Subkisi</h3></summary>
  <p><strong>Catatan:</strong> Ketika memeriksa apakah sebuah kisi internal juga merupakan subkisi, bandingkan operasi internalnya dengan operasi yang dihitung dalam kisi induk. Pada contoh ini, pasangan {1},{2} menjadi saksi karena gabung internalnya {1,2,3}, sedangkan gabung warisannya {1,2}; perbedaan tersebut cukup untuk menolak status subkisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa S={∅,{1},{2},{1,2,3}} merupakan kisi dengan operasi internal, tetapi bukan subkisi dari P({1,2,3}) karena operasi gabung warisannya dapat menghasilkan {1,2} yang tidak berada di S.</p>

  <h4>Poin bahasan</h4>
  <p>Mengambil himpunan bagian {0,a,b,1} dalam P({1,2,3}), dengan a={1} dan b={2}. • Membedakan gabung internal 1 dari gabung warisan {1,2}. • Menjelaskan mengapa S bukan subkisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi internal pada suatu himpunan bagian menggunakan temu dan gabung yang dihitung di dalam himpunan bagian itu sendiri. Subkisi, sebaliknya, harus mewarisi operasi temu dan gabung dari kisi induk. Notasi lokal: S={∅,{1},{2},{1,2,3}}⊆P({1,2,3}); dalam bentuk {0,a,b,1}, unsur-unsurnya adalah 0=∅, a={1}, b={2}, dan 1={1,2,3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan urutan inklusi pada S. Temu internal {1} dan {2} adalah ∅, sedangkan gabung internal keduanya adalah unsur terbesar S, yaitu {1,2,3}. Karena S berbentuk kisi berlian dengan empat unsur, S merupakan kisi internal.
2. Hitung gabung warisan {1} dan {2} dalam P({1,2,3}). Gabung tersebut adalah {1,2}, yang tidak berada di S.
3. Karena operasi gabung warisan tidak sama dengan operasi gabung internal untuk pasangan tersebut, S bukan subkisi dari P({1,2,3}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), ambil S={∅,{1},{2},{1,2,3}}. Dengan urutan inklusi, S adalah kisi berlian: temu internal {1} dan {2} ialah ∅, sedangkan gabung internalnya ialah {1,2,3}. Namun, gabung warisan di kisi induk adalah {1,2}, yang tidak berada di S. Karena operasi gabung tidak diwarisi, S bukan subkisi.
Latihan: Sebutkan temu warisan {1} dan {2}.
Kunci: ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas himpunan bagian {0,a,b,1} dalam P({1,2,3}), dengan a={1} dan b={2}, serta perbedaan antara gabung internal 1 dan gabung warisan {1,2}. Kesimpulan bahwa himpunan bagian tersebut bukan subkisi berlaku berdasarkan operasi kisi induk yang dinyatakan; penerapan pada struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A; Pemakai: B33-06E; Keterkaitan: Pada B33-06E (Gabungan Subkisi Dapat Gagal), pembaca perlu memilih dua subkisi dengan gabung silang di luar gabungannya; bekal dari B33-06B ialah mengambil himpunan bagian {0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Ketertutupan Interval</h3></summary>
  <p><strong>Catatan:</strong> Dalam pembuktian ketertutupan interval, kedua batas perlu diperiksa untuk masing-masing operasi: temu harus tetap tidak kurang dari a, sedangkan gabung harus tetap tidak lebih dari b. Contoh berhingga seperti kisi pembagi 12 dapat membantu memeriksa perhitungan, tetapi tidak menggantikan argumen umum tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa untuk x,y∈[a,b], berlaku a≤x∧y dan x∨y≤b, sehingga [a,b] merupakan subkisi dengan unsur terkecil a dan unsur terbesar b.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa untuk x,y∈[a,b], berlaku a≤x∧y dan x∨y≤b. • Menunjukkan bahwa interval tertutup terhadap temu dan gabung. • Menetapkan a sebagai unsur terkecil dan b sebagai unsur terbesar interval.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi L, interval [a,b]={x∈L:a≤x≤b}. Interval tertutup terhadap operasi kisi jika temu dan gabung setiap pasangan unsurnya tetap berada di dalam interval. Notasi lokal: [a,b] adalah interval dalam L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil x,y∈[a,b], sehingga a≤x≤b dan a≤y≤b. Karena a merupakan batas bawah x dan y, a≤x∧y. Selain itu, x∧y≤x≤b, sehingga a≤x∧y≤b.
2. Karena b merupakan batas atas x dan y, x∨y≤b. Selain itu, a≤x≤x∨y, sehingga a≤x∨y≤b.
3. Simpulkan bahwa x∧y dan x∨y berada di [a,b]. Jadi interval tertutup terhadap kedua operasi dan merupakan subkisi. Unsur terkecilnya adalah a, sedangkan unsur terbesarnya adalah b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi 12, interval [2,12]={2,4,6,12}. Untuk 4 dan 6, temu FPB-nya adalah 2 dan gabung KPK-nya adalah 12; keduanya berada dalam interval. Secara umum, jika 2≤x,y≤12, maka 2≤FPB(x,y) dan KPK(x,y)≤12. Jadi interval tertutup terhadap kedua operasi.
Latihan: Tentukan temu dan gabung 4,12.
Kunci: 4 dan 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membuktikan ketertutupan interval [a,b] melalui batas a≤x∧y dan x∨y≤b, serta mengidentifikasi unsur terkecil a dan unsur terbesar b. Contoh pada kisi pembagi 12 menunjukkan satu kasus khusus; pernyataan umum berlaku berdasarkan argumen untuk x,y∈[a,b].</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A; Pemakai: B33-06D; Keterkaitan: Pada B33-06D (Irisan Subkisi), pembaca perlu ketertutupan terjaga pada irisan tak kosong; bekal dari B33-06C ialah untuk x, y∈[a, b], batas a ≤ x ∧ y dan x ∨ y ≤ b. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Irisan Subkisi</h3></summary>
  <p><strong>Catatan:</strong> Sebelum menggunakan irisan untuk mendefinisikan subkisi yang dibangkitkan oleh A, pastikan keluarga subkisi yang memuat A memang tidak kosong; L menjadi calon karena memuat A. Dalam memeriksa ketertutupan irisan, pilih x dan y yang berada di setiap subkisi, bukan hanya di salah satunya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa irisan tak kosong dari subkisi-subkisi tetap tertutup terhadap operasi temu dan gabung, serta menggunakan irisan semua subkisi yang memuat A untuk membentuk subkisi yang dibangkitkan oleh A.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa ketertutupan terhadap operasi terjaga pada irisan subkisi yang tidak kosong. • Menggunakan irisan semua subkisi yang memuat A untuk memperoleh subkisi yang dibangkitkan oleh A. • Memastikan kisi L termasuk dalam keluarga calon agar keluarga tersebut tidak kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan keluarga subkisi dari kisi L tertutup terhadap temu dan gabung apabila setiap unsur yang diiriskan merupakan subkisi dan keluarga tersebut tidak kosong. Subkisi yang dibangkitkan oleh A dapat didefinisikan sebagai irisan semua subkisi L yang memuat A. Notasi lokal: keluarga Sᵢ adalah subkisi-subkisi yang memuat A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil x,y∈⋂ᵢSᵢ. Karena x dan y berada di setiap Sᵢ, dan setiap Sᵢ tertutup terhadap temu dan gabung, berlaku x∧y∈Sᵢ dan x∨y∈Sᵢ untuk setiap i. Maka x∧y dan x∨y berada di ⋂ᵢSᵢ.
2. Untuk membentuk subkisi yang dibangkitkan oleh A, iriskan semua subkisi yang memuat A. Irisan tersebut tetap tertutup terhadap kedua operasi dan memuat A.
3. Pastikan keluarga subkisi yang memuat A tidak kosong. Kisi L sendiri merupakan calon subkisi yang memuat A, sehingga irisan tersebut terdefinisi sebagai subkisi minimum yang memuat A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, S₁={0,a,1} dan S₂={0,b,1} masing-masing merupakan subkisi berbentuk rantai. Irisannya adalah {0,1}, yang tetap tertutup terhadap temu dan gabung. Secara umum, jika x,y berada di setiap Sᵢ, maka x∧y dan x∨y juga berada di setiap Sᵢ, sehingga keduanya berada di irisan.
Latihan: Tentukan S₁∩S₂.
Kunci: {0,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada ketertutupan irisan subkisi terhadap operasi temu dan gabung serta penggunaan irisan semua subkisi yang memuat A untuk memperoleh subkisi minimum yang memuat A. Sifat distributif, modular, berbatas, dan lengkap tidak diasumsikan kecuali dinyatakan sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A, B33-06C; Pemakai: B33-06E; Keterkaitan: Pada B33-06E (Gabungan Subkisi Dapat Gagal), pembaca perlu memilih dua subkisi dengan gabung silang di luar gabungannya; bekal dari B33-06D ialah ketertutupan terjaga pada irisan tak kosong. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Gabungan Subkisi Dapat Gagal</h3></summary>
  <p><strong>Catatan:</strong> Untuk membuktikan bahwa gabungan dua subkisi bukan subkisi, cukup tunjukkan dua unsur di dalam gabungan yang operasi gabung warisannya berada di luar gabungan tersebut. Pada contoh S dan T, saksi itu adalah {1} dan {2}, dengan gabung {1,2}; pemeriksaan ini tidak menyatakan bahwa setiap gabungan subkisi pasti gagal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dua subkisi yang gabungannya tidak tertutup terhadap operasi, menunjukkan pasangan saksi yang gabungannya keluar dari himpunan gabungan, dan membedakan keadaan tersebut dari gabungan yang tetap tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Memilih dua subkisi dengan gabung silang yang tidak berada dalam gabungan kedua subkisi. • Menuliskan pasangan unsur yang menjadi saksi kegagalan ketertutupan. • Membedakan gabungan dua subkisi dari irisan atau dari kasus khusus gabungan berupa rantai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan dua subkisi belum tentu tertutup terhadap temu dan gabung warisan, sehingga belum tentu merupakan subkisi. Notasi lokal: S={∅,{1}} dan T={∅,{2}} dalam P({1,2}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bahwa S dan T masing-masing tertutup terhadap temu dan gabung warisan. Keduanya merupakan rantai, sehingga masing-masing adalah subkisi.
2. Bentuk S∪T={∅,{1},{2}}. Hitung gabung silang {1}∨{2}={1,2} dalam P({1,2}).
3. Karena {1,2} tidak berada di S∪T, gabungan tersebut tidak tertutup terhadap gabung dan bukan subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), S₁={∅,{1},{1,2,3}} dan S₂={∅,{2},{1,2,3}} adalah subkisi berbentuk rantai. Gabung keduanya memuat {1} dan {2}, tetapi gabung warisannya {1,2} tidak berada di S₁∪S₂. Jadi gabungan dua subkisi tidak harus menjadi subkisi.
Latihan: Apakah irisan S₁∩S₂ merupakan subkisi?
Kunci: Ya. S₁∩S₂={∅,{1,2,3}} dan tertutup terhadap operasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini menggunakan pasangan saksi untuk menunjukkan bahwa gabungan dua subkisi dapat gagal tertutup terhadap gabung, sekaligus membedakannya dari irisan subkisi yang tertutup dalam contoh. Kesimpulan tidak dipindahkan ke poset atau kisi lain tanpa memeriksa definisi, domain, dan keberadaan batas yang diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-06A, B33-06B, B33-06D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-06E tentang memilih dua subkisi dengan gabung silang di luar gabungannya, subbab berikut B33-07A (Batas pada Hasil Kali Kisi) mengerjakan memeriksa temu dan gabung per koordinat memenuhi sifat batas universal; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Hasil Kali dan Pemetaan Kisi</h2></summary>
  <p><strong>Catatan:</strong> Urutan pada hasil kali menghasilkan operasi per koordinat. Definisi Bab: L × M diurutkan per koordinat; f adalah homomorfisme kisi bila mempertahankan operasi biner ∧ dan ∨. Batas Bab: pelestarian 0 dan 1 merupakan syarat tambahan untuk homomorfisme berbatas, bukan sifat otomatis.</p>

  <details>
  <summary><h3>A. Batas pada Hasil Kali Kisi</h3></summary>
  <p><strong>Catatan:</strong> Dalam produk kisi, batas universal harus diperiksa pada kedua koordinat: batas bawah terbesar dan batas atas terkecil di setiap koordinat kemudian membentuk batas yang sesuai dalam urutan produk. Rumus |L×M|=|L||M| berlaku untuk banyak unsur himpunan produk; penggunaan angka 2×3=6 pada contoh bergantung pada ukuran C₂ dan C₃ yang diberikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa temu dan gabung pada produk kisi dihitung per koordinat dan memenuhi sifat batas universal, sehingga produk tersebut merupakan kisi, serta menghitung ukuran produk berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa temu dan gabung per koordinat memenuhi sifat batas universal. • Menyimpulkan bahwa produk dua kisi merupakan kisi. • Menghitung ukuran produk untuk kisi-kisi berhingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk L×M diurutkan per koordinat: (a,c)≤(b,d) jika dan hanya jika a≤b di L dan c≤d di M. Temu dan gabung pada produk dihitung pada setiap koordinat. Homomorfisme kisi adalah pemetaan yang mempertahankan operasi biner ∧ dan ∨.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk pasangan (a,c) dan (b,d), hitung temu per koordinat: (a,c)∧(b,d)=(a∧b,c∧d). Karena a∧b adalah batas bawah terbesar di koordinat pertama dan c∧d adalah batas bawah terbesar di koordinat kedua, pasangan tersebut merupakan batas bawah terbesar dalam urutan produk.
2. Dengan alasan dual, hitung gabung per koordinat: (a,c)∨(b,d)=(a∨b,c∨d). Pasangan tersebut merupakan batas atas terkecil dalam urutan produk. Jadi L×M merupakan kisi.
3. Jika L dan M berhingga, hitung banyak unsur produk dengan |L×M|=|L||M|. Khususnya, rantai C₂ dan C₃ menghasilkan 2×3=6 unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₃, dengan C₂={0&lt;1} dan C₃={0&lt;a&lt;1}, ambil x=(1,a) dan y=(0,1). Operasi koordinat memberi x∧y=(0,a) dan x∨y=(1,1). Produk memiliki 2×3=6 unsur.
Latihan: Hitung (0,1)∧(1,a).
Kunci: (0,a).</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas urutan per koordinat, operasi temu dan gabung per koordinat, pemenuhan sifat batas universal, dan rumus ukuran |L×M|=|L||M| untuk kisi berhingga. Kesimpulan mengenai produk lain tetap memerlukan pemeriksaan bahwa operasi dan urutannya didefinisikan sebagaimana dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-07B, B33-07C, B33-07D, B33-07E; Keterkaitan: Pada B33-07B (Proyeksi sebagai Homomorfisme), pembaca perlu menunjukkan πL, πM menjaga operasi; bekal dari B33-07A ialah memeriksa temu dan gabung per koordinat memenuhi sifat batas universal. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Proyeksi sebagai Homomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Untuk membuktikan bahwa proyeksi πL bersifat surjektif (pada), diperlukan unsur m₀ ∈ M sehingga (a, m₀) menjadi prapeta bagi a; karena itu M harus tidak kosong. Serat πL atas a adalah seluruh {a} × M, bukan hanya satu pasangan, kecuali M hanya memiliki satu unsur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa proyeksi πL dan πM mempertahankan temu dan gabung, bersifat surjektif apabila faktor lainnya tidak kosong, serta menentukan serat proyeksi.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa πL dan πM mempertahankan operasi temu dan gabung. • Membuktikan bahwa proyeksi bersifat surjektif dengan memilih unsur pada faktor lainnya. • Menentukan serat proyeksi dan membedakannya dari satu unsur tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi pada faktor pertama adalah πL: L × M → L dengan πL(a, c) = a; proyeksi pada faktor kedua adalah πM: L × M → M dengan πM(a, c) = c. Proyeksi kisi mempertahankan operasi jika hasil proyeksi temu atau gabung sama dengan temu atau gabung hasil proyeksi. Serat πL atas a adalah himpunan prapeta πL⁻¹({a}) = {(x, y) ∈ L × M : πL(x, y) = a}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk (a, c), (b, d) ∈ L × M, gunakan operasi per koordinat: πL((a, c) ∧ (b, d)) = πL(a ∧ b, c ∧ d) = a ∧ b = πL(a, c) ∧ πL(b, d). Dengan perhitungan serupa, πL mempertahankan gabung; argumen yang sama berlaku untuk πM.
2. Jika M tidak kosong, pilih m₀ ∈ M. Untuk setiap a ∈ L, berlaku πL(a, m₀) = a, sehingga πL bersifat surjektif. Untuk πM, pilih unsur tetap dari L.
3. Tentukan serat πL atas a sebagai πL⁻¹({a}) = {a} × M. Serat ini umumnya berisi lebih dari satu unsur dan bukan kelas tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂ × C₃ dengan C₂ = {0 &lt; 1} dan C₃ = {0 &lt; a &lt; 1}, uji proyeksi πL pada pasangan (0, a) dan (1, 0). Diperoleh πL((0, a) ∧ (1, 0)) = πL(0, 0) = 0 = 0 ∧ 1 = πL(0, a) ∧ πL(1, 0), serta πL((0, a) ∨ (1, 0)) = πL(1, a) = 1 = 0 ∨ 1 = πL(0, a) ∨ πL(1, 0). Serat πL atas 1 adalah πL⁻¹({1}) = {(1, 0), (1, a), (1, 1)} yang memuat tiga unsur.
Latihan: Hitung πM((0, a) ∧ (1, 1)) dan tentukan serat πM⁻¹({a}) pada C₂ × C₃.
Kunci: πM(0, a) = a = a ∧ 1 = πM(0, a) ∧ πM(1, 1), dan πM⁻¹({a}) = {(0, a), (1, a)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini mencakup pemeliharaan operasi temu dan gabung oleh πL dan πM, sifat surjektif dengan asumsi faktor lainnya tidak kosong, serta penentuan serat proyeksi. Sifat tambahan yang tidak dinyatakan tidak diasumsikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A; Pemakai: B33-07C, B33-07E; Keterkaitan: Pada B33-07C (Penyisipan Diagonal), pembaca perlu mengirim x ↦ (x, x); bekal dari B33-07B ialah pembuktian bahwa proyeksi πL dan πM mempertahankan operasi. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Penyisipan Diagonal</h3></summary>
  <p><strong>Catatan:</strong> Contoh pada C₃×C₃ menunjukkan sifat pemetaan diagonal untuk kisi tersebut. Jangan menyimpulkan bahwa setiap pasangan dalam L×L berada pada diagonal; pasangan pada citra harus berbentuk (x,x).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan pemetaan diagonal Δ(x)=(x,x), membuktikan bahwa pemetaan tersebut mempertahankan temu dan gabung serta merefleksikan urutan, dan mengidentifikasi citranya sebagai subkisi.</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan pemetaan Δ(x)=(x,x). • Membuktikan bahwa Δ mempertahankan temu dan gabung serta merefleksikan urutan. • Mengidentifikasi citra Δ sebagai subkisi diagonal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan diagonal pada kisi L adalah pemetaan Δ:L→L×L yang ditetapkan oleh Δ(x)=(x,x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa pelestarian operasi: Δ(a∧b)=Δ(a)∧Δ(b), dan demikian pula Δ(a∨b)=Δ(a)∨Δ(b). 2. Periksa urutan koordinat demi koordinat. Berlaku Δ(a)≤Δ(b) jika dan hanya jika a≤b. 3. Simpulkan bahwa Δ injektif dan merefleksikan urutan. Karena citranya tertutup terhadap temu dan gabung, citra tersebut merupakan subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk C₃={0&lt;a&lt;1}, definisikan δ(x)=(x,x) pada C₃×C₃. Maka δ(a∨1)=δ(1)=(1,1)=δ(a)∨δ(1), dan δ(a∧1)=δ(a)=(a,a)=δ(a)∧δ(1). Jika δ(x)≤δ(y), maka x≤y pada setiap koordinat. Jadi, δ injektif, mempertahankan operasi, dan citranya, yaitu diagonal {(0,0),(a,a),(1,1)}, merupakan subkisi. Latihan: hitung δ(0). Kunci: (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pemetaan x↦(x,x), pelestarian temu dan gabung, refleksi urutan, serta identifikasi subkisi diagonal. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Penyisipan Kisi), pembaca perlu homomorfisme injektif merefleksikan urutan dari kesamaan temu; bekal dari B33-07C ialah mengirim x↦(x, x). Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Pemetaan Monoton Belum Tentu Homomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Ketaksamaan f(a∧b)≤f(a)∧f(b) mengikuti dari monotonisitas, tetapi tidak memastikan kesamaan. Dalam contoh, temu terpelihara untuk pasangan a,b, sedangkan gabung tidak; karena itu, kegagalan satu operasi sudah cukup untuk menunjukkan bahwa f bukan homomorfisme kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan monotonisitas untuk memperoleh f(a∧b)≤f(a)∧f(b), menemukan kasus ketika ketaksamaan itu ketat, dan membedakan pemetaan monoton dari homomorfisme kisi.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan monotonisitas untuk memperoleh f(a∧b)≤f(a)∧f(b). • Menemukan contoh ketika ketaksamaan tersebut ketat. • Membedakan sifat monoton dari pelestarian operasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan monoton mempertahankan urutan: jika x≤y, maka f(x)≤f(y). Sifat ini saja tidak menjamin bahwa temu dan gabung dipertahankan. Notasi pada contoh adalah f: B₂ → C₂ dengan B₂ = {0, a, b, 1}, dengan f(0)=f(a)=f(b)=0 dan f(1)=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Karena a∧b≤a dan a∧b≤b, monotonisitas memberikan f(a∧b)≤f(a) dan f(a∧b)≤f(b). Dengan demikian, f(a∧b)≤f(a)∧f(b). 2. Untuk menguji pelestarian gabung, hitung kedua ruas f(a∨b) dan f(a)∨f(b). 3. Jika kedua ruas berbeda, f bukan homomorfisme kisi. Ketaksamaan yang diperoleh dari monotonisitas tidak dengan sendirinya menjadi kesamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari kisi Boolean B₂={0,a,b,1} ke rantai C₂={0&lt;1}, tetapkan f(0)=f(a)=f(b)=0 dan f(1)=1. Peta ini monoton, tetapi tidak mempertahankan gabung: a∨b=1 sehingga f(a∨b)=1, sedangkan f(a)∨f(b)=0. Latihan: bandingkan f(a∧b) dengan f(a)∧f(b). Kunci: keduanya 0; temu terpelihara pada pasangan ini, tetapi gabung gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada hubungan antara monotonisitas dan ketaksamaan f(a∧b)≤f(a)∧f(b), contoh kegagalan pelestarian gabung, serta pembedaan antara pemetaan monoton dan homomorfisme kisi. Contoh hanya membuktikan sifat untuk data yang dihitung; klaim umum memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Penyisipan Kisi), pembaca perlu homomorfisme injektif merefleksikan urutan dari kesamaan temu; bekal dari B33-07D ialah memakai sifat batas hanya memberikan f(a ∧ b) ≤ f(a) ∧ f(b). Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Penyisipan Kisi</h3></summary>
  <p><strong>Catatan:</strong> Refleksi urutan pada prosedur bergantung pada dua syarat: f mempertahankan temu dan f injektif. Jangan menyimpulkan bahwa kisi sumber atau citranya distributif, modular, berbatas, atau lengkap tanpa memeriksa sifat-sifat tersebut secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa homomorfisme kisi yang injektif merefleksikan urutan dan memiliki citra yang merupakan subkisi.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan refleksi urutan dari sifat homomorfisme dan keinjektifan. • Menunjukkan bahwa citra pemetaan tertutup terhadap temu dan gabung. • Menggunakan kriteria tersebut untuk mengenali penyematan kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyematan kisi adalah homomorfisme kisi injektif yang merefleksikan urutan. Notasi lokal: f adalah homomorfisme kisi injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Andaikan f(a)≤f(b). Karena f mempertahankan temu, f(a∧b)=f(a)∧f(b)=f(a). 2. Dengan keinjektifan f, diperoleh a∧b=a, sehingga a≤b. Jadi, f merefleksikan urutan. 3. Karena f mempertahankan temu dan gabung, hasil operasi pada unsur-unsur citra f tetap berada dalam citra f. Maka citra f merupakan subkisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan e:D₆→P({2,3}) mengirim 1↦∅, 2↦{2}, 3↦{3}, dan 6↦{2,3}. Karena FPB menjadi irisan dan KPK menjadi gabungan, e mempertahankan temu dan gabung serta injektif. Dengan demikian, e merupakan penyematan kisi yang berbeda dari penyematan diagonal pada B33-07C. Latihan: tentukan e(6) dan e(2∨3). Kunci: keduanya {2,3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup refleksi urutan oleh homomorfisme kisi injektif, sifat citra sebagai subkisi, dan kriteria penyematan kisi. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika dinyatakan secara eksplisit sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B, B33-07C, B33-07D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-07E tentang homomorfisme injektif merefleksikan urutan dari kesamaan temu, subbab berikut B33-08A (Ekuivalensi Inti-Pasangan) mengerjakan kesamaan citra bersifat refleksif, simetris, dan transitif; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Homomorfisme, Target Hasil Bagi, dan Inti</h2></summary>
  <p><strong>Catatan:</strong> Relasi inti-pasangan adalah kongruensi, berbeda dari inti nol pada aljabar Boolean. Definisi Bab: untuk homomorfisme kisi f: L → M, inti-pasangan didefinisikan sebagai {(a, b) : f(a) = f(b)}, dan citra f merupakan subkisi. Batas Bab: kisi umum tidak memiliki pengurangan skalar ataupun kriteria inti nol.</p>

  <details>
  <summary><h3>A. Ekuivalensi Inti-Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Kompatibilitas dengan temu dan gabung bergantung pada f yang mempertahankan kedua operasi. Dalam contoh, dua pasangan berada dalam kelas yang sama tepat ketika koordinat pertamanya sama; kecocokan itu saja tidak menggantikan pemeriksaan kompatibilitas terhadap operasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kesamaan citra di bawah homomorfisme kisi membentuk relasi ekuivalensi yang kompatibel dengan operasi, sehingga merupakan kongruensi.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa kesamaan citra bersifat refleksif, simetris, dan transitif. • Membuktikan kompatibilitas relasi dengan temu dan gabung menggunakan pelestarian operasi oleh f. • Mengidentifikasi relasi tersebut sebagai kongruensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme kisi f:L→M, relasi inti-pasangan adalah {(a,b):f(a)=f(b)}. Definisikan aθb jika dan hanya jika f(a)=f(b). Citra f merupakan subkisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kesamaan citra bersifat refleksif, simetris, dan transitif; karena itu, θ merupakan relasi ekuivalensi. 2. Jika aθa′ dan bθb′, maka f(a)=f(a′) dan f(b)=f(b′). Oleh karena f mempertahankan temu, f(a∧b)=f(a)∧f(b)=f(a′)∧f(b′). 3. Dengan cara yang sama, f(a∨b)=f(a)∨f(b)=f(a′)∨f(b′). Jadi, θ kompatibel dengan temu dan gabung, sehingga merupakan kongruensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan π:C₂×C₂→C₂ dengan π(x,y)=x. Relasi inti-pasangan memenuhi (x,y)~(x′,y′) jika dan hanya jika π(x,y)=π(x′,y′), yaitu x=x′. Kelasnya adalah {(0,0),(0,1)} dan {(1,0),(1,1)}; kelas-kelas ini kompatibel dengan temu dan gabung koordinat. Latihan: apakah (0,1)~(0,0)? Kunci: ya, karena koordinat pertama sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada relasi kesamaan citra di bawah homomorfisme kisi, sifat ekuivalensinya, kompatibilitasnya dengan operasi, dan kesimpulannya sebagai kongruensi. Penerapan pada relasi urutan atau kisi lain memerlukan pemeriksaan definisi, domain, dan syarat keberadaan batas yang relevan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-08B, B33-08C, B33-08D, B33-08E; Keterkaitan: Pada B33-08B (Citra Homomorfisme sebagai Subkisi), pembaca perlu mengambil f(a) dan f(b); bekal dari B33-08A ialah kesamaan citra bersifat refleksif, simetris, dan transitif. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Citra Homomorfisme sebagai Subkisi</h3></summary>
  <p><strong>Catatan:</strong> Penutupan citra berlaku karena setiap hasil temu atau gabung dapat ditulis sebagai f(a∧b) atau f(a∨b). Jangan menyamakan penutupan ini dengan keberadaan unsur terkecil atau terbesar dari kisi ambient di dalam citra, terutama jika homomorfisme tidak mempertahankan batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa citra homomorfisme kisi tertutup terhadap temu dan gabung dengan menghitung f(a∧b) dan f(a∨b).</p>

  <h4>Poin bahasan</h4>
  <p>Mengambil dua unsur citra dalam bentuk f(a) dan f(b). • Menghitung temu dan gabung keduanya menggunakan f(a∧b) dan f(a∨b). • Menyimpulkan bahwa citra tertutup terhadap operasi kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme kisi f:L→M, citra f adalah Im f={f(a):a∈L}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil dua unsur citra u=f(a) dan v=f(b). 2. Karena f mempertahankan operasi, u∧v=f(a)∧f(b)=f(a∧b) dan u∨v=f(a)∨f(b)=f(a∨b). 3. Kedua hasil tersebut berada dalam Im f. Jadi, Im f merupakan subkisi dengan urutan yang diwarisi dari kodomain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada D₁₂, tulis d=2ᵅ3ᵝ dan definisikan π(d)=α. Peta π:D₁₂→C₃ mempertahankan FPB dan KPK karena eksponen faktor 2 pada FPB dan KPK masing-masing adalah minimum dan maksimum. Peta ini surjektif ke {0,1,2}. Latihan: hitung π(12) dan π(6). Kunci: 2 dan 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup cara mengambil dua unsur citra, menghitung temu dan gabungnya, serta membuktikan bahwa citra tertutup terhadap kedua operasi. Citra tersebut tidak harus memuat unsur terkecil dalam kisi ambient apabila homomorfisme tidak mempertahankan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A; Pemakai: B33-08C, B33-08D, B33-08E; Keterkaitan: Pada B33-08C (Invers Homomorfisme Bijektif), pembaca perlu memakai prapeta tunggal; bekal dari B33-08B ialah mengambil f(a) dan f(b). Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Invers Homomorfisme Bijektif</h3></summary>
  <p><strong>Catatan:</strong> Langkah menggunakan f⁻¹(u∧v) dan f⁻¹(u∨v) memerlukan bijektivitas agar setiap unsur kodomain memiliki tepat satu prapeta. Pelestarian operasi oleh f saja tidak cukup untuk mendefinisikan pemetaan invers pada seluruh kodomain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa invers dari homomorfisme kisi bijektif juga mempertahankan temu dan gabung.</p>

  <h4>Poin bahasan</h4>
  <p>Memilih prapeta tunggal untuk setiap unsur kodomain. • Menggunakan pelestarian operasi oleh f. • Membuktikan bahwa f⁻¹ mempertahankan temu dan gabung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f adalah homomorfisme kisi bijektif, maka f⁻¹ menyatakan pemetaan invers dari kodomain ke domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil u dan v di kodomain, lalu tetapkan a=f⁻¹(u) dan b=f⁻¹(v). 2. Karena f merupakan homomorfisme, f(a∧b)=u∧v dan f(a∨b)=u∨v. 3. Karena f bijektif, prapeta setiap unsur tunggal. Maka f⁻¹(u∧v)=a∧b dan f⁻¹(u∨v)=a∨b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Definisikan f:P({1,2})→D₆ dengan f(∅)=1, f({1})=2, f({2})=3, dan f({1,2})=6. Peta ini bijektif dan mempertahankan irisan serta gabungan sebagai FPB dan KPK. Inversnya mengirim 1↦∅, 2↦{1}, 3↦{2}, dan 6↦{1,2}; f⁻¹(2∧3)=f⁻¹(1)=∅={1}∩{2}=f⁻¹(2)∧f⁻¹(3). Latihan: hitung f⁻¹(6). Kunci: {1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menelaah pemilihan prapeta tunggal untuk unsur kodomain, penggunaan sifat pelestarian operasi oleh f, serta pembuktian bahwa f⁻¹ mempertahankan temu dan gabung. Tidak ada sifat tambahan yang diasumsikan di luar definisi dan kondisi yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B; Pemakai: B33-08E; Keterkaitan: Pada B33-08E (Inti Nol Tidak Cukup), pembaca perlu dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f(0) = 0, f(a) = f(1) = 1; bekal dari B33-08C ialah memakai prapeta tunggal. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Pemetaan Konstan sebagai Homomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Peta konstan mempertahankan operasi biner karena c ∧ c = c dan c ∨ c = c, bukan karena nilai c harus merupakan batas target. Untuk menilai pelestarian batas, periksa secara terpisah apakah nilai peta pada 0 dan 1 sama dengan 0_M dan 1_M; kedua syarat itu sekaligus hanya terpenuhi jika c = 0_M = 1_M.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa pemetaan konstan f(x) = c mempertahankan temu dan gabung karena operasi kisi bersifat idempoten, serta merupakan pemetaan monoton.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa pemetaan konstan f(x) = c mempertahankan temu dan gabung karena idempotensi. • Menunjukkan bahwa pemetaan konstan bersifat monoton. • Membedakan pelestarian operasi biner dari pelestarian batas pada kisi tak trivial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan konstan f: L → M ditetapkan oleh f(x) = c untuk semua x ∈ L, dengan c ∈ M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk x, y ∈ L, hitung f(x ∧ y) = c = c ∧ c = f(x) ∧ f(y) dan f(x ∨ y) = c = c ∨ c = f(x) ∨ f(y). 2. Jika x ≤ y, maka f(x) = c = f(y), sehingga f(x) ≤ f(y). Jadi, f monoton. 3. Pemetaan tersebut mempertahankan operasi biner meskipun f(0) = f(1) = c. Jika homomorfisme harus mempertahankan 0 dan 1, diperlukan syarat c = 0_M = 1_M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil f: C₃ → D₆ dengan C₃ = {0 &lt; a &lt; 1} dan D₆ = {1, 2, 3, 6} (urutan habis-bagi, temu = FPB, gabung = KPK), lalu tetapkan f(x) = 2 untuk semua x ∈ C₃. Diperoleh f(0 ∧ a) = f(0) = 2 = FPB(2, 2) = f(0) ∧ f(a) dan f(a ∨ 1) = f(1) = 2 = KPK(2, 2) = f(a) ∨ f(1), sehingga f adalah homomorfisme kisi. Namun, batas bawah D₆ adalah 1 dan batas atasnya 6, sedangkan f(0) = 2 ≠ 1 dan f(1) = 2 ≠ 6, sehingga f tidak mempertahankan kedua batas.
Latihan: Jika g: C₂ → D₆ didefinisikan oleh g(x) = 1 untuk semua x ∈ C₂, apakah g mempertahankan batas bawah dan batas atas D₆?
Kunci: g mempertahankan batas bawah karena g(0) = 1, tetapi gagal mempertahankan batas atas karena g(1) = 1 ≠ 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan meliputi pelestarian temu dan gabung oleh pemetaan konstan, monotonisitasnya, dan perbedaannya dari pelestarian batas 0 dan 1. Pada target tak trivial, pemetaan konstan tidak mempertahankan kedua batas sekaligus.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-08D tentang pemetaan konstan c yang mempertahankan temu dan gabung biner karena idempotensi, subbab berikut B33-08E (Inti Nol Tidak Cukup) membangun contoh f: C₃ → C₂ dengan f(0) = 0 dan f(a) = f(1) = 1 untuk membandingkan perbedaan syarat inti. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Inti Nol Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini membedakan inti nol dari serat semua nilai: f⁻¹({0})={0}, tetapi f⁻¹({1})={a,1}. Karena itu, mengetahui bahwa hanya 0 yang dipetakan ke 0 tidak meniadakan kemungkinan dua unsur bukan nol memiliki citra yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa bahwa pemetaan f:C₃→C₂ dengan f(0)=0 dan f(a)=f(1)=1 mempertahankan min dan maks serta memiliki inti nol {0}, tetapi tetap tidak injektif.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan rantai C₃={0&lt;a&lt;1} dan C₂={0&lt;1}, dengan f(0)=0 serta f(a)=f(1)=1. • Membuktikan bahwa min dan maks dipertahankan dan inti nolnya adalah {0}. • Menunjukkan bahwa pemetaan tersebut tetap tidak injektif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh ini, f:C₃→C₂ ditetapkan oleh f(0)=0 dan f(a)=f(1)=1. Inti nol berarti prapeta unsur 0, yaitu f⁻¹({0}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Karena C₃ dan C₂ merupakan rantai, operasi temu dan gabung masing-masing adalah min dan maks. Pemetaan monoton antarrantai mempertahankan min dan maks; f pada contoh ini monoton. 2. Dari definisi f, diperoleh f⁻¹({0})={0}, sehingga inti nolnya adalah {0}. 3. Namun, f(a)=f(1) meskipun a≠1. Jadi, f tidak injektif; inti nol {0} tidak cukup untuk menjamin injektivitas pada kisi umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada C₃={0&lt;a&lt;1} dan C₂={0&lt;1}, tetapkan f(0)=0, f(a)=1, dan f(1)=1. Karena kedua rantai memakai operasi min dan maks, f mempertahankan temu serta gabung. Prapeta 0 adalah {0}, tetapi f(a)=f(1), sehingga f tidak injektif. Jadi, inti nol tidak cukup menjamin injektivitas pada semua kisi. Latihan: tentukan f(a∧1). Kunci: f(a)=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada pemetaan dari C₃={0&lt;a&lt;1} ke C₂={0&lt;1} dengan f(0)=0 dan f(a)=f(1)=1, pelestarian min dan maks, inti nol {0}, serta kegagalan injektivitas. Contoh tersebut menunjukkan bahwa kesimpulan tentang inti nol tidak dapat digeneralisasi menjadi jaminan injektivitas pada semua kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08A, B33-08B, B33-08C; Pemakai: B33-10C; Keterkaitan: Pada B33-10C (Teorema Isomorfisme Pertama untuk Kisi), pembaca perlu mendefinisikan [a] ↦ f(a); bekal dari B33-08E ialah dari rantai C₃{0 kurang dari a kurang dari 1} ke rantai C₂, tetapkan f(0) = 0, f(a) = f(1) = 1. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Kongruensi sebagai Relasi Kompatibel</h2></summary>
  <p><strong>Catatan:</strong> Relasi ekuivalensi harus kompatibel dengan kedua operasi kisi. Definisi Bab: θ adalah relasi ekuivalensi yang memenuhi a θ a′ dan b θ b′ ⇒ (a ∧ b) θ (a′ ∧ b′) serta (a ∨ b) θ (a′ ∨ b′). Batas Bab: kekonveksan kelas merupakan syarat perlu, tetapi belum cukup secara mandiri untuk menjamin kongruensi pada sembarang kisi.</p>

  <details>
  <summary><h3>A. Kongruensi Identitas dan Universal</h3></summary>
  <p><strong>Catatan:</strong> Saat menggunakan contoh, bedakan banyaknya kelas dari banyaknya pasangan dalam relasi: Δ pada C₃ menghasilkan tiga kelas, sedangkan ∇ menghasilkan satu kelas. Contoh tersebut mengilustrasikan kasus yang dihitung; pernyataan umum tetap harus dibuktikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kongruensi identitas dan kongruensi universal serta menentukan bentuk kisi hasil bagi untuk masing-masing relasi.</p>

  <h4>Poin bahasan</h4>
  <p>• Menuliskan Δ_L dan ∇_L secara eksplisit.
• Menentukan kelas-kelas ekuivalensi masing-masing.
• Menjelaskan bahwa L/Δ_L≅L dan L/∇_L memiliki satu unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi θ pada kisi L adalah relasi ekuivalensi yang kompatibel dengan operasi temu dan gabung. Kongruensi identitas Δ_L={(x,x):x∈L} hanya menghubungkan setiap unsur dengan dirinya sendiri. Kongruensi universal ∇_L=L×L menghubungkan setiap pasangan unsur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan Δ_L={(x,x):x∈L} dan ∇_L=L×L.
2) Tentukan kelas-kelasnya: setiap kelas Δ_L hanya berisi satu unsur, sehingga L/Δ_L≅L; ∇_L memiliki satu kelas, sehingga L/∇_L adalah kisi satu unsur.
3) Periksa bahwa kedua relasi kompatibel dengan operasi temu dan gabung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, kongruensi identitas Δ={(0,0),(a,a),(1,1)} memiliki tiga kelas yang masing-masing berisi satu unsur. Karena itu, hasil bagi C₃/Δ isomorfik dengan C₃. Kongruensi universal ∇=C₃×C₃ memiliki satu kelas, sehingga C₃/∇ adalah kisi satu unsur. Keduanya kompatibel dengan operasi temu dan gabung.
Latihan: Berapa kelas C₃/Δ dan C₃/∇?
Kunci: Masing-masing tiga kelas dan satu kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada penulisan Δ_L dan ∇_L, penentuan kelas-kelas ekuivalensinya, serta penjelasan bahwa L/Δ_L≅L dan L/∇_L memiliki satu unsur. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika dinyatakan secara eksplisit sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-09B, B33-09C, B33-09D, B33-09E; Keterkaitan: Pada B33-09B (Kekonveksan Kelas Kongruensi), pembaca perlu jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; bekal dari B33-09A ialah memeriksa dua relasi ekstrem. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>B. Kekonveksan Kelas Kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Kesimpulan tentang kekonveksan bergantung pada kompatibilitas kongruensi dengan operasi gabung dan pada urutan a≤b≤c. Jangan menerapkan argumen ini pada relasi ekuivalensi sembarang, karena relasi tersebut belum tentu kompatibel dengan operasi kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa jika a≤b≤c dan aθc, maka b=a∨b θ c∨b=c, lalu menggunakan transitivitas untuk menyimpulkan bahwa kelas-kelas kongruensi bersifat konveks.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan kompatibilitas gabung untuk memperoleh b=a∨b θ c∨b=c.
• Menggunakan transitivitas untuk menyimpulkan aθb.
• Menjelaskan bahwa kelas kongruensi tertutup terhadap unsur-unsur di antaranya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas suatu relasi ekuivalensi θ disebut konveks jika, setiap kali kelas itu memuat a dan c dengan a≤b≤c, kelas itu juga memuat b. Pada kongruensi kisi, jika a≤b≤c dan aθc, kompatibilitas gabung dengan b memberikan a∨b θ c∨b, yaitu bθc; bersama aθc dan simetri, transitivitas memberikan aθb.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil a≤b≤c dan aθc.
2) Terapkan kompatibilitas operasi gabung dengan b untuk memperoleh a∨b θ c∨b.
3) Gunakan a∨b=b dan c∨b=c, sehingga bθc.
4) Dari aθc dan bθc, gunakan simetri serta transitivitas untuk memperoleh aθb. Dengan demikian, b berada dalam kelas yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₄={0&lt;a&lt;b&lt;1}, partisi dengan kelas {0,a,b} dan {1} memiliki kelas-kelas konveks. Jika 0≤a≤b dan 0 setara dengan b, kompatibilitas gabung dengan a memberikan 0∨a setara dengan b∨a, yaitu a setara dengan b. Jadi, unsur yang berada di antara anggota suatu kelas juga termasuk dalam kelas tersebut.
Latihan: Apakah kelas {0,b} konveks?
Kunci: Tidak, karena a berada di antara 0 dan b.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada pembuktian bahwa a≤b≤c dan aθc mengakibatkan b=a∨b θ c∨b=c, penggunaan transitivitas, dan kesimpulan bahwa kelas kongruensi tertutup terhadap unsur-unsur di antaranya. Penerapan pada urutan atau kisi lain memerlukan pemeriksaan terhadap definisi, domain, dan syarat keberadaan batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A; Pemakai: B33-09C, B33-09D, B33-09E; Keterkaitan: Pada B33-09C (Irisan Kongruensi), pembaca perlu sifat ekuivalensi dan kompatibilitas terjaga pada irisan; bekal dari B33-09B ialah jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>C. Irisan Kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Pada definisi kongruensi yang dibangkitkan, irisan diambil dari semua kongruensi yang memuat pasangan tertentu, bukan hanya dari beberapa kongruensi pilihan. Kongruensi universal memastikan bahwa kumpulan yang diiriskan tidak kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa irisan kongruensi tetap merupakan kongruensi serta menggunakan irisan untuk mendefinisikan kongruensi yang dibangkitkan oleh suatu pasangan.</p>

  <h4>Poin bahasan</h4>
  <p>• Menjelaskan bahwa sifat ekuivalensi dan kompatibilitas operasi terjaga pada irisan kongruensi.
• Mendefinisikan kongruensi yang dibangkitkan oleh pasangan melalui irisan kongruensi yang memuat pasangan tersebut.
• Menunjukkan bahwa kongruensi universal menjamin adanya kongruensi yang memuat pasangan itu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga kongruensi {θᵢ}, irisan ⋂ᵢθᵢ adalah relasi yang menghubungkan dua unsur tepat ketika keduanya berhubungan menurut setiap θᵢ. Kongruensi yang dibangkitkan oleh pasangan (a,b) adalah irisan semua kongruensi yang memuat (a,b). Keluarga kongruensi yang memuat pasangan tersebut tidak kosong karena memuat kongruensi universal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa irisan relasi ekuivalensi tetap refleksif, simetris, dan transitif.
2) Jika dua unsur berhubungan menurut irisan, keduanya berhubungan menurut setiap kongruensi dalam keluarga. Kompatibilitas setiap kongruensi dengan temu dan gabung kemudian menjamin kompatibilitas irisan.
3) Untuk memperoleh kongruensi yang dibangkitkan oleh (a,b), ambil irisan semua kongruensi yang memuat pasangan itu. Kongruensi universal memastikan bahwa irisan tersebut diambil atas keluarga yang tidak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, relasi identitas Δ dan relasi universal ∇ adalah kongruensi. Irisannya ialah Δ∩∇=Δ, yang tetap merupakan relasi ekuivalensi dan kompatibel dengan operasi temu serta gabung. Secara umum, pasangan yang berhubungan menurut irisan berarti berhubungan menurut setiap kongruensi dalam keluarga. Karena operasi kompatibel pada setiap anggota keluarga, operasi itu juga kompatibel pada irisannya.
Latihan: Tentukan Δ∩∇.
Kunci: Δ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup ketertutupan kongruensi terhadap irisan, definisi kongruensi yang dibangkitkan oleh pasangan sebagai irisan kongruensi yang memuat pasangan tersebut, dan peran kongruensi universal dalam memastikan keluarga itu tidak kosong. Penerapan pada kisi lain perlu memeriksa kembali operasi dan syarat yang digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B; Pemakai: B33-09E; Keterkaitan: Pada B33-09E (Contoh Kongruensi pada Hasil Kali), pembaca perlu memakai kesamaan koordinat pertama pada L × M; bekal dari B33-09C ialah sifat ekuivalensi dan kompatibilitas terjaga pada irisan. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>D. Partisi Interval pada Rantai</h3></summary>
  <p><strong>Catatan:</strong> Saat memeriksa kompatibilitas partisi, pastikan operasi yang diuji adalah min dan max pada rantai yang sedang dibahas. Partisi yang menghasilkan kelas-kelas tidak konveks tidak dapat langsung dianggap menentukan kongruensi, sebagaimana terlihat pada {{0,1},{a}} di C₃.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa partisi rantai berhingga menjadi blok-blok konveks menentukan kongruensi yang kompatibel dengan min dan max, serta menjelaskan hasil bagi rantai dan kegagalan partisi yang tidak konveks.</p>

  <h4>Poin bahasan</h4>
  <p>• Membuktikan bahwa partisi rantai berhingga menjadi blok-blok konveks kompatibel dengan min dan max.
• Menentukan struktur hasil bagi sebagai rantai.
• Menunjukkan kegagalan partisi yang tidak konveks melalui contoh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai berhingga, blok konveks adalah himpunan yang memuat setiap unsur di antara dua anggotanya. Partisi menjadi blok-blok konveks menentukan relasi ekuivalensi yang kompatibel dengan operasi min dan max; blok-blok tersebut menjadi unsur-unsur rantai hasil bagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan blok-blok konveks sesuai urutan unsur-unsur dalam rantai.
2) Untuk kelas yang diwakili oleh blok-blok X dan Y, tentukan temu dan gabung melalui operasi min dan max pada wakilnya. Kekonveksan blok memastikan bahwa hasilnya tidak bergantung pada pilihan wakil.
3) Susun kelas-kelas hasil bagi menurut urutan bloknya; kelas-kelas itu membentuk rantai.
4) Untuk menguji partisi yang tidak konveks, periksa apakah kompatibilitas min atau max gagal pada dua unsur yang disatukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, partisi {{0,a},{1}} memiliki blok-blok konveks dan menghasilkan rantai hasil bagi dengan dua unsur. Partisi {{0,1},{a}} tidak konveks. Jika 0 setara dengan 1, kompatibilitas temu dengan a mengharuskan 0∧a=0 setara dengan 1∧a=a; karena itu, partisi tersebut harus menyatukan a juga. Rantai C₃ memiliki empat kongruensi.
Latihan: Apakah {{0},{a,1}} konveks?
Kunci: Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada partisi rantai berhingga menjadi blok-blok konveks, kompatibilitasnya dengan min dan max, pembentukan hasil bagi rantai, serta contoh kegagalan partisi yang tidak konveks. Tidak digunakan sifat tambahan di luar definisi dan kondisi yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B; Pemakai: B33-22C; Keterkaitan: Pada B33-22C (Dossier Kongruensi dan Hasil Bagi), pembaca perlu menggabungkan interval pada rantai C₃; bekal dari B33-09D ialah membuktikan partisi rantai berhingga menjadi blok konveks selalu kompatibel dengan min dan maks. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>E. Contoh Kongruensi pada Hasil Kali</h3></summary>
  <p><strong>Catatan:</strong> Kesimpulan bahwa relasi tersebut merupakan kongruensi menggunakan operasi hasil kali, yakni operasi yang dihitung pada tiap koordinat. Jangan menganggap hasil ini membuktikan sifat distributif, modular, atau lengkap dari L×M tanpa memeriksa sifat faktor-faktornya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan relasi kesamaan koordinat pertama pada L×M dan membuktikan kompatibilitasnya pada tiap koordinat dalam contoh kongruensi hasil kali.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan relasi kesamaan koordinat pertama pada L×M.
• Membuktikan kompatibilitas dengan operasi hasil kali melalui operasi pada tiap koordinat.
• Menghubungkan relasi tersebut dengan inti proyeksi ke L.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada hasil kali kisi L×M, definisikan (x,y)θ(x′,y′) jika dan hanya jika x=x′. Kelas setiap unsur (a,b) adalah {a}×M. Relasi ini merupakan inti proyeksi π:L×M→L, dengan π(x,y)=x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa kesamaan koordinat pertama merupakan relasi ekuivalensi pada L×M.
2) Operasi pada L×M dilakukan pada tiap koordinat. Koordinat pertama hasil temu atau gabung hanya bergantung pada koordinat pertama masukan; karena itu, relasi θ kompatibel dengan kedua operasi.
3) Identifikasi θ sebagai relasi inti proyeksi π(x,y)=x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂×C₂, proyeksi π(x,y)=x memiliki kelas ekuivalensi {(0,0),(0,1)} dan {(1,0),(1,1)}. Setiap kelas memuat tepat dua unsur. Karena operasi pada hasil kali kisi dihitung pada tiap koordinat, kesamaan koordinat pertama kompatibel dengan operasi temu dan gabung.
Latihan: Berapa anggota setiap kelas π?
Kunci: Dua unsur.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada relasi kesamaan koordinat pertama pada L×M, kompatibilitasnya melalui operasi pada tiap koordinat, dan hubungannya dengan inti proyeksi ke L. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09A, B33-09B, B33-09C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-09E tentang memakai kesamaan koordinat pertama pada L × M, subbab berikut B33-10A (Operasi Terdefinisi Baik pada Kelas) mengerjakan memakai kongruensi compatibility; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Kisi Hasil Bagi dan Teorema Isomorfisme Pertama</h2></summary>
  <p><strong>Catatan:</strong> Urutan pada hasil bagi didefinisikan melalui operasi kelas, bukan dengan membandingkan sembarang wakil. Definisi Bab: L/θ terdiri atas kelas-kelas ekuivalensi dengan [a] ∧ [b] = [a ∧ b], [a] ∨ [b] = [a ∨ b], dan urutan [A] ≤ [B] jika dan hanya jika [A] ∧ [B] = [A]. Batas Bab: pembandingan langsung antarwakil sembarang tidak terdefinisi dengan baik.</p>

  <details>
  <summary><h3>A. Operasi Terdefinisi Baik pada Kelas</h3></summary>
  <p><strong>Catatan:</strong> Kesamaan hasil operasi pada kelas berarti hasil-hasil itu setara menurut θ, bukan harus sama sebagai wakil di L. Pembedaan ini penting agar definisi operasi pada L/θ tidak keliru dibaca sebagai operasi yang harus menghasilkan wakil tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan kompatibilitas kongruensi untuk membuktikan bahwa operasi pada kelas hasil bagi terdefinisi dengan baik dan tidak bergantung pada pilihan wakil.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan kompatibilitas kongruensi terhadap temu dan gabung.
• Membuktikan bahwa hasil operasi tidak bergantung pada pilihan dua wakil.
• Menurunkan hukum-hukum kisi pada hasil bagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi hasil bagi L/θ, operasi didefinisikan dengan [a]∧[b]=[a∧b] dan [a]∨[b]=[a∨b]. Urutan kelas ditentukan oleh [A]≤[B] jika dan hanya jika [A]∧[B]=[A]. Kompatibilitas θ memastikan bahwa definisi operasi tersebut tidak bergantung pada pilihan wakil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil wakil lain a′ dan b′ dengan aθa′ dan bθb′.
2) Gunakan kompatibilitas θ untuk memperoleh a∧b θ a′∧b′ dan a∨b θ a′∨b′. Dengan demikian, kelas hasil operasinya sama.
3) Turunkan hukum-hukum kisi pada kelas-kelas hasil bagi dari hukum-hukum kisi pada L, dengan operasi dilakukan pada kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, ambil kongruensi θ dengan kelas {0,a} dan {1}. Operasi pada kelas terdefinisi dengan baik: [0]∨[a]=[0∨a]=[a]=[0], sebab 0θa. Mengganti wakil 0 dengan a tidak mengubah kelas hasil. Kompatibilitas θ menjamin hal ini untuk semua pilihan wakil.
Latihan: Hitung [0]∧[1].
Kunci: [0].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penggunaan kompatibilitas kongruensi untuk membuktikan bahwa operasi pada kelas hasil bagi tidak bergantung pada pilihan wakil, serta penurunan hukum-hukum kisi pada hasil bagi. Contoh hanya menggambarkan kasus yang dihitung; klaim umum memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-10B, B33-10C, B33-10D, B33-10E; Keterkaitan: Pada B33-10B (Urutan pada Kisi Hasil Bagi), pembaca perlu menggunakan teorema rekonstruksi urutan dari aljabar; bekal dari B33-10A ialah memakai kongruensi compatibility. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>B. Urutan pada Kisi Hasil Bagi</h3></summary>
  <p><strong>Catatan:</strong> Untuk membuktikan monotonisitas, mulai dari a≤b pada kisi asal dan gunakan a∧b=a. Tidak perlu, dan tidak selalu tepat, menguji apakah setiap wakil dari kelas [a] dapat dibandingkan dengan setiap wakil dari kelas [b].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan hubungan antara operasi kisi dan urutan untuk membuktikan bahwa proyeksi ke hasil bagi bersifat monoton.</p>

  <h4>Poin bahasan</h4>
  <p>• Menggunakan hubungan [A]≤[B] jika dan hanya jika [A]∧[B]=[A].
• Membuktikan bahwa proyeksi ke hasil bagi mempertahankan urutan.
• Menjelaskan bahwa pembuktian tidak mensyaratkan setiap pasangan wakil dapat dibandingkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pada kisi hasil bagi ditentukan oleh [A]≤[B] jika dan hanya jika [A]∧[B]=[A]. Proyeksi kanonik q:L→L/θ didefinisikan oleh q(a)=[a]. Untuk a≤b, proyeksi mempertahankan urutan karena q(a)∧q(b)=q(a∧b)=q(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan hubungan antara urutan dan operasi temu untuk menentukan urutan pada kelas hasil bagi.
2) Ambil a≤b di L. Maka a∧b=a.
3) Gunakan bahwa proyeksi mempertahankan operasi temu: q(a)∧q(b)=q(a∧b)=q(a).
4) Simpulkan bahwa q(a)≤q(b). Pembuktian ini menggunakan urutan a≤b pada unsur asal, bukan perbandingan sembarang wakil dari kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, ambil kongruensi θ dengan kelas A={0,a} dan B={1}. Urutan hasil bagi adalah A&lt;B. Operasinya ialah A∧B=A dan A∨B=B. Proyeksi q(0)=q(a)=A dan q(1)=B mempertahankan urutan dan operasi.
Latihan: Hitung B∧A dan A∨A.
Kunci: A dan A.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada penentuan urutan hasil bagi melalui operasi temu dan pembuktian bahwa proyeksi kanonik bersifat monoton. Pembuktian tidak mensyaratkan semua wakil dari dua kelas dapat dibandingkan. Sifat distributif, modular, berbatas, dan lengkap hanya digunakan jika dinyatakan secara eksplisit sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A; Pemakai: B33-10C, B33-10D, B33-10E; Keterkaitan: Pada B33-10C (Teorema Isomorfisme Pertama untuk Kisi), pembaca perlu mendefinisikan [a] ↦ f(a); bekal dari B33-10B ialah menggunakan teorema rekonstruksi urutan dari aljabar. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>C. Teorema Isomorfisme Pertama untuk Kisi</h3></summary>
  <p><strong>Catatan:</strong> Peta terinduksi memiliki kodomain Im f, bukan selalu seluruh kisi K; peta itu surjektif karena setiap unsur citra merupakan nilai f(a). Pastikan pula bahwa f mempertahankan temu dan gabung sebelum menyimpulkan bahwa peta terinduksi merupakan isomorfisme kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan peta terinduksi f̄([a])=f(a) dan membuktikan bahwa peta tersebut terdefinisi dengan baik, injektif, surjektif ke citra, serta mempertahankan operasi kisi.</p>

  <h4>Poin bahasan</h4>
  <p>• Mendefinisikan peta terinduksi dengan [a]↦f(a).
• Menggunakan definisi pasangan inti untuk membuktikan bahwa peta terdefinisi dengan baik dan injektif.
• Membuktikan bahwa peta surjektif ke citra dan mempertahankan kedua operasi kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta kisi f:L→K, relasi inti-pasangan θ_f didefinisikan dengan a θ_f b jika dan hanya jika f(a)=f(b). Peta terinduksi f̄:L/θ_f → Im(f) didefinisikan oleh f̄([a])=f(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan f̄([a])=f(a).
2) Jika [a]=[b], maka a θ_f b, sehingga f(a)=f(b). Jadi, f̄ terdefinisi dengan baik. Kesamaan f̄([a])=f̄([b]) juga mengakibatkan f(a)=f(b), lalu [a]=[b], sehingga f̄ injektif.
3) Setiap unsur citra f berbentuk f(a), sehingga merupakan nilai f̄([a]); maka f̄ surjektif ke Im f.
4) Karena f mempertahankan temu dan gabung, f̄ juga mempertahankan kedua operasi tersebut. Dengan demikian, f̄ merupakan isomorfisme dari hasil bagi ke citra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, definisikan f(0)=0, f(a)=1, dan f(1)=1 ke C₂. Relasi inti-pasangan θ_f dari f memiliki kelas {0} dan {a,1}. Peta terinduksi f̄:C₃/θ_f→C₂, f̄([x])=f(x), terdefinisi dengan baik, injektif pada kelas-kelas berbeda, dan surjektif ke citra. Kedua kelas dipetakan ke 0 dan 1, sehingga f̄ merupakan isomorfisme.
Latihan: Berapa kelas hasil bagi?
Kunci: Dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup definisi peta terinduksi [a]↦f(a), penggunaan pasangan inti untuk membuktikan bahwa peta terdefinisi dengan baik dan injektif, pembuktian surjektivitas ke citra, serta pelestarian operasi temu dan gabung. Penerapan pada kisi lain memerlukan pemeriksaan terhadap domain, kodomain, dan syarat bahwa f mempertahankan operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-08E, B33-10A, B33-10B; Pemakai: B33-10E; Keterkaitan: Pada B33-10E (Pengangkatan Kongruensi), pembaca perlu menarik mundur kongruensi hasil bagi ke L melalui pemetaan proyeksi; bekal dari B33-10C ialah mendefinisikan [a] ↦ f(a). Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>D. Hasil Bagi Kisi Berbatas</h3></summary>
  <p><strong>Catatan:</strong> Saat menerapkan hasil ini, pastikan bahwa L benar-benar berbatas dan bahwa proyeksi yang digunakan mempertahankan temu serta gabung. Kesamaan q(0)=q(1) memaksa semua kelas hasil bagi sama; kesamaan batas tersebut bukan sifat yang boleh diasumsikan untuk setiap hasil bagi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahwa proyeksi unsur terkecil dan terbesar kisi berbatas menjadi batas-batas hasil bagi, serta bahwa keduanya dapat disamakan hanya jika kongruensinya universal.</p>

  <h4>Poin bahasan</h4>
  <p>Jika L berbatas, proyeksi unsur terkecil dan terbesar menjadi batas-batas hasil bagi. • Unsur terkecil dan terbesar hanya dapat disamakan oleh kongruensi universal. • Jika kedua batas hasil bagi sama, hasil bagi hanya memiliki satu kelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi L disebut berbatas jika memiliki unsur terkecil 0 dan unsur terbesar 1. Untuk kongruensi θ pada L, proyeksi hasil bagi ditulis q:L→L/θ. Karena proyeksi mempertahankan operasi temu dan gabung, q(0) menjadi unsur terkecil dan q(1) menjadi unsur terbesar di L/θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan q(0)∧q(a)=q(0) dan q(1)∨q(a)=q(1) untuk setiap a∈L. Dengan demikian, q(0) dan q(1) masing-masing merupakan batas bawah dan batas atas di hasil bagi. 2. Jika q(0)=q(1), setiap q(a) berada di antara batas yang sama, sehingga semua unsur hasil bagi sama dan hasil bagi hanya memiliki satu unsur. Dalam keadaan ini, θ adalah kongruensi universal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, hasil bagi oleh kongruensi identitas tetap memiliki dua batas berbeda, [0] dan [1]. Jika suatu kongruensi θ menyatukan 0 dan 1, maka 0≤x≤1 serta kompatibilitas terhadap temu dan gabung memaksa x θ 0 untuk setiap x; seluruh hasil bagi menjadi satu unsur. Latihan: Dapatkah hasil bagi berbatas memiliki [0]=[1] tetapi tetap mempunyai dua kelas? Kunci: Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada hasil bagi kisi berbatas dan peran proyeksi q:L→L/θ. Kesimpulan bahwa hasil bagi menjadi satu unsur berlaku ketika q(0)=q(1); hal itu tidak menyatakan bahwa setiap kongruensi pada kisi berbatas bersifat universal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A, B33-10B; Pemakai: B33-10E; Keterkaitan: Pada B33-10E (Pengangkatan Kongruensi), pembaca perlu menarik mundur kongruensi hasil bagi ke L melalui pemetaan proyeksi; bekal dari B33-10D ialah bila L berbatas, proyeksi 0 dan 1 menjadi batas pada hasil bagi. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
  <details>
  <summary><h3>E. Pengangkatan Kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Dalam membentuk hubungan pada kelas-kelas hasil bagi, syarat θ⊆φ memastikan hubungan tersebut tidak bergantung pada wakil yang dipilih. Korespondensi ini adalah korespondensi interval kongruensi, bukan teorema subgrup; sifat distributif, modular, atau kelengkapan tidak boleh disimpulkan tanpa hipotesis tersendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menarik kongruensi pada hasil bagi kembali ke L melalui proyeksi dan memperoleh kongruensi pada L yang memuat θ.</p>

  <h4>Poin bahasan</h4>
  <p>Menarik kongruensi pada hasil bagi kembali ke L melalui proyeksi. • Memperoleh kongruensi pada L yang memuat θ. • Membangun korespondensi balik melalui kelas-kelas kongruensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan θ dan φ adalah kongruensi pada L dengan θ⊆φ, dan misalkan q:L→L/θ adalah proyeksi. Kongruensi pada L/θ dapat ditarik kembali melalui q; prapetanya merupakan kongruensi pada L yang memuat θ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk kongruensi φ yang memuat θ, definisikan hubungan pada kelas-kelas L/θ dengan [a]θ∼[b]θ jika dan hanya jika a φ b. Definisi ini tidak bergantung pada pilihan wakil karena θ⊆φ. 2. Tarik kembali kongruensi pada L/θ melalui q. Hasilnya adalah kongruensi pada L yang memuat θ. Sebaliknya, pembentukan hubungan pada kelas-kelas memberikan korespondensi balik antara kongruensi yang memuat θ dan kongruensi pada hasil bagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, ambil θ dengan kelas {0,a} dan {1}. Kongruensi universal pada hasil bagi C₃/θ dapat ditarik kembali melalui proyeksi q; semua pasangan unsur asal menjadi setara, sehingga diperoleh ∇ pada C₃, yang memuat θ. Secara umum, prapeta kongruensi pada hasil bagi adalah kongruensi asal yang mengandung θ. Latihan: Jika kongruensi pada hasil bagi adalah kongruensi identitas, apa prapetanya? Kunci: θ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penarikan kongruensi pada L/θ melalui proyeksi q dan korespondensinya dengan kongruensi pada L yang memuat θ. Korespondensi ini berlaku berdasarkan kondisi θ⊆φ dan tidak memerlukan asumsi sifat tambahan tentang L.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-10A, B33-10B, B33-10C, B33-10D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-10E tentang menarik mundur kongruensi hasil bagi ke L melalui pemetaan proyeksi, subbab berikut B33-11A (Kisi Berhingga Selalu Berbatas) mengerjakan gabung seluruh unsur menjadi 1, temu menjadi 0; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences.</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Keterbatasan, Atom, dan Komplemen</h2></summary>
  <p><strong>Catatan:</strong> Komplemen tidak tunggal tanpa sifat distributivitas. Definisi Bab: kisi berbatas L memiliki 0 dan 1; b adalah komplemen a bila a ∧ b = 0 dan a ∨ b = 1; atom adalah unsur minimal di atas 0. Batas Bab: kesetaraan kisi Boolean dan struktur gelanggangnya tetap menjadi cakupan Buku 32.</p>

  <details>
  <summary><h3>A. Kisi Berhingga Selalu Berbatas</h3></summary>
  <p><strong>Catatan:</strong> Jangan menggunakan gabung semua unsur untuk menyimpulkan adanya unsur terbesar sebelum memastikan kisi berhingga dan tak kosong. Konvensi untuk keluarga kosong juga bergantung pada keberadaan 0 dan 1, sehingga tidak boleh diterapkan pada struktur yang belum diketahui berbatas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa gabung semua unsur kisi berhingga tak kosong menjadi 1 dan temu semua unsurnya menjadi 0, serta menggunakan konvensi untuk gabung dan temu keluarga kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Gabung semua unsur menjadi 1 dan temu semua unsur menjadi 0. • Menggunakan hipotesis bahwa L berhingga dan tak kosong. • Menjelaskan konvensi gabung dan temu keluarga kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi berbatas memiliki unsur terkecil 0 dan unsur terbesar 1. Unsur b disebut komplemen dari a jika a∧b=0 dan a∨b=1. Atom adalah unsur minimal tak nol. Dalam kisi berhingga tak kosong L, gabung semua unsur merupakan unsur terbesar dan temu semua unsur merupakan unsur terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan semua unsur L. Hasilnya merupakan batas atas setiap unsur L, sehingga menjadi unsur terbesar 1. 2. Temukan semua unsur L. Hasilnya merupakan batas bawah setiap unsur L, sehingga menjadi unsur terkecil 0. 3. Setelah batas-batas tersebut ditetapkan, gunakan konvensi sup∅=0 dan inf∅=1 untuk keluarga kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap kisi berhingga tak kosong memiliki batas bawah dan batas atas. Pada C₃={0&lt;a&lt;1}, gabung semua unsur adalah 1 dan temu semua unsur adalah 0; karena itu 0 adalah unsur terkecil dan 1 adalah unsur terbesar. Untuk keluarga kosong, konvensinya sup∅=0 dan inf∅=1. Latihan: Tentukan sup{0,a,1} dan inf{0,a,1}. Kunci: 1 dan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berlaku untuk kisi berhingga tak kosong. Konvensi sup∅=0 dan inf∅=1 digunakan setelah batas 0 dan 1 tersedia; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-11B, B33-11C, B33-11D, B33-11E; Keterkaitan: Pada B33-11B (Atom dan Koatom), pembaca perlu mendefinisikan unsur minimal di atas 0 dan maksimal di bawah 1; bekal dari B33-11A ialah gabung seluruh unsur menjadi 1, temu menjadi 0. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Atom dan Koatom</h3></summary>
  <p><strong>Catatan:</strong> Ketika membaca diagram, pastikan bahwa tidak ada unsur di antara atom dan 0, atau di antara koatom dan 1. Jangan menyamakan gabung-tak-teruraikan dengan atom: pada rantai 0&lt;a&lt;b&lt;1, b menjadi contoh bahwa gabung-tak-teruraikan tidak mengharuskan suatu unsur minimal di atas 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan atom sebagai unsur minimal di atas 0 dan koatom sebagai unsur maksimal di bawah 1, serta membedakan keduanya dari unsur gabung-tak-teruraikan secara umum.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan atom sebagai unsur minimal di atas 0 dan koatom sebagai unsur maksimal di bawah 1. • Membedakan atom dan koatom dari unsur gabung-tak-teruraikan secara umum. • Membaca atom dan koatom pada diagram kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom p adalah unsur yang memenuhi p&gt;0 dan tidak ada x dengan 0&lt;x&lt;p. Koatom q adalah unsur yang memenuhi q&lt;1 dan tidak ada x dengan q&lt;x&lt;1. Syarat tersebut mendefinisikan minimalitas di atas 0 dan maksimalitas di bawah 1, bukan sekadar sifat gabung-tak-teruraikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menentukan atom, cari unsur p&gt;0 yang tidak memiliki unsur di antara 0 dan p. 2. Untuk menentukan koatom, cari unsur q&lt;1 yang tidak memiliki unsur di antara q dan 1. 3. Periksa secara terpisah sifat gabung-tak-teruraikan: sifat ini tidak selalu berarti unsur tersebut merupakan atom. Pada rantai 0&lt;a&lt;b&lt;1, b gabung-tak-teruraikan tetapi bukan atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 0&lt;a&lt;b&lt;1, atom adalah unsur yang menutupi 0, yaitu a; koatom adalah unsur yang ditutupi 1, yaitu b. Unsur b gabung-tak-teruraikan, tetapi bukan atom karena a berada di bawahnya. Latihan: Tentukan atom dan koatom pada M₃. Kunci: Ketiga atom a,b,c sekaligus merupakan koatom karena masing-masing menutupi 0 dan ditutupi 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada definisi atom dan koatom dalam kisi berbatas serta perbedaannya dari gabung-tak-teruraikan. Penentuan unsur-unsur tersebut pada diagram bergantung pada hubungan urutan yang ditampilkan; contoh tidak dengan sendirinya membuktikan klaim umum untuk semua kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A; Pemakai: B33-11D, B33-11E; Keterkaitan: Pada B33-11D (Rantai C₃ Tidak Berkomplemen), pembaca perlu menguji calon 0, a, 1 untuk komplemen a; bekal dari B33-11B ialah mendefinisikan unsur minimal di atas 0 dan maksimal di bawah 1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Komplemen Unsur Batas</h3></summary>
  <p><strong>Catatan:</strong> Persamaan 0∨b=1 dan 1∧b=0 langsung menentukan b untuk komplemen unsur-unsur batas, tetapi cara ini tidak membuktikan ketunggalan komplemen unsur lain. Contoh M₃ menunjukkan bahwa satu unsur dapat memiliki dua komplemen, sehingga ketunggalan umum memerlukan syarat tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa komplemen 0 hanya 1 dan komplemen 1 hanya 0, serta menggunakan persamaan definisi tanpa menganggap bahwa komplemen unsur lain selalu tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa komplemen 0 hanya 1 dan komplemen 1 hanya 0. • Menggunakan persamaan a∧b=0 dan a∨b=1 untuk memeriksa komplemen. • Tidak menggeneralisasi ketunggalan komplemen dari unsur-unsur batas ke semua unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur b merupakan komplemen dari a jika a∧b=0 dan a∨b=1. Untuk a=0, persamaan gabung memaksa b=1; untuk a=1, persamaan temu memaksa b=0. Karena itu, komplemen unsur-unsur batas tersebut tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika b adalah komplemen 0, gunakan 0∨b=1. Karena 0∨b=b, diperoleh b=1. 2. Jika b adalah komplemen 1, gunakan 1∧b=0. Karena 1∧b=b, diperoleh b=0. 3. Jangan menyimpulkan bahwa komplemen setiap unsur lain tunggal. Pada M₃, atom a memiliki dua komplemen, yaitu b dan c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M₃, atom a memiliki dua komplemen, yaitu b dan c, karena a∧b=a∧c=0 dan a∨b=a∨c=1. Pada rantai dua unsur, komplemen 0 adalah 1 dan komplemen 1 adalah 0 secara tunggal. Latihan: Tentukan komplemen {1} dalam P({1,2}). Kunci: {2}, dan komplemen itu tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menetapkan ketunggalan komplemen untuk unsur batas 0 dan 1 serta memberikan contoh ketaktunggalan komplemen unsur lain. Tidak digunakan asumsi distributivitas, modularitas, keberbatasan, atau kelengkapan kecuali jika dinyatakan sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Unit ini mengembangkan konsep komplemen unsur batas dengan memakai definisi dan hasil yang telah ditetapkan. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Rantai C₃ Tidak Berkomplemen</h3></summary>
  <p><strong>Catatan:</strong> Dalam C₃, alasan hanya 0 yang dapat memenuhi a∧x=0 adalah karena temu pada rantai mengambil nilai minimum. Setelah kandidat itu ditentukan, a∨0=a≠1 menutup kemungkinan adanya komplemen bagi a; jangan menerapkan argumen khusus rantai ini pada kisi lain tanpa memeriksa operasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kisi distributif berbatas belum tentu berkomplemen dengan menguji semua kandidat komplemen untuk unsur a pada C₃.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji kandidat 0, a, dan 1 sebagai komplemen a. • Menggunakan syarat a∧b=0 untuk memaksa kandidat b=0. • Menunjukkan bahwa gabung a∨0=a, sehingga syarat komplemen gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai C₃={0&lt;a&lt;1} adalah kisi berbatas. Unsur b merupakan komplemen a jika a∧b=0 dan a∨b=1. Pada C₃, operasi temu adalah nilai minimum dan operasi gabung adalah nilai maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa semua kandidat b∈{0,a,1}. Karena operasi temu adalah nilai minimum, syarat a∧b=0 hanya dipenuhi oleh b=0. 2. Untuk kandidat b=0, diperoleh a∨0=a≠1. Jadi a tidak mempunyai komplemen. 3. Kesimpulan ini menunjukkan bahwa sifat distributif dan berbatas saja belum cukup untuk menjamin bahwa kisi berkomplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 0&lt;a&lt;1, kandidat komplemen a adalah 0,a,1. Untuk x=0, (a∧x,a∨x)=(0,a); untuk x=a hasilnya (a,a); untuk x=1 hasilnya (a,1). Tidak ada pasangan hasil (0,1), sehingga a tidak memiliki komplemen. Latihan: Tentukan komplemen 0 dan 1. Kunci: Komplemen 0 adalah 1 dan komplemen 1 adalah 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada kandidat komplemen 0, a, dan 1 dalam C₃ serta operasi temu dan gabung pada rantai tersebut. Kesimpulan bahwa kisi distributif berbatas belum tentu berkomplemen ditunjukkan oleh contoh ini; penerapannya pada kisi lain memerlukan pemeriksaan tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A, B33-11B, B33-11C; Pemakai: B33-11E; Keterkaitan: Pada B33-11E (Komplemen Relatif pada Interval), pembaca perlu pada interval [a, b], mensyaratkan temu = a dan gabung = b; bekal dari B33-11D ialah menguji calon 0, a, 1 untuk komplemen a. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Komplemen Relatif pada Interval</h3></summary>
  <p><strong>Catatan:</strong> Saat memeriksa komplemen relatif, gunakan batas bawah dan batas atas interval yang sedang dibahas. Pada contoh interval [2, 12] di D₁₂, batas intervalnya adalah 2 dan 12 (bukan 1 dan 12), sedangkan pada contoh interval [a, 1] di C₄, syarat b∧y=a memaksa y=a, tetapi syarat gabung gagal karena b∨a=b≠1; batas global tidak boleh menggantikan batas interval lain secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan bahwa komplemen relatif dalam interval [a,b] harus memenuhi temu sama dengan a dan gabung sama dengan b, serta membedakannya dari komplemen global.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam interval [a,b], komplemen relatif mensyaratkan temu a dan gabung b. • Membedakan komplemen relatif dari komplemen global yang menggunakan 0 dan 1. • Memberikan contoh kegagalan komplemen relatif pada interval rantai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x∈[a,b], unsur y∈[a,b] disebut komplemen relatif x dalam interval [a,b] jika x∧y=a dan x∨y=b. Syarat ini menggunakan batas interval, bukan selalu batas global 0 dan 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk mencari komplemen relatif y bagi x dalam [a,b], uji kedua persamaan x∧y=a dan x∨y=b. 2. Pada rantai [a,b] dengan a&lt;x&lt;b, syarat temu x∧y=a memaksa y=a. Namun, x∨a=x≠b, sehingga komplemen relatif tidak ada. 3. Jangan mengganti batas interval a dan b dengan batas global 0 dan 1, kecuali interval yang dimaksud memang [0,1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi D₁₂ = {1, 2, 3, 4, 6, 12}, tinjau interval sejati [2, 12] = {2, 4, 6, 12} dengan batas bawah 2 dan batas atas 12. Unsur 4 ∈ [2, 12] memiliki komplemen relatif 6 di [2, 12] karena FPB(4, 6) = 2 dan KPK(4, 6) = 12, meskipun 4 tidak memiliki komplemen global di D₁₂ (karena 4 ∧ y = 1 dan 4 ∨ y = 12 tidak punya solusi y ∈ D₁₂). Sebaliknya, pada rantai C₄ = {0 &lt; a &lt; b &lt; 1}, unsur b di interval sejati [a, 1] tidak memiliki komplemen relatif karena b ∧ y = a memaksa y = a, tetapi b ∨ a = b ≠ 1. Latihan: Pada interval [2, 12] di D₁₂, apakah 6 memiliki komplemen relatif? Kunci: Ya, yaitu 4, karena 6 ∧ 4 = 2 dan 6 ∨ 4 = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada definisi komplemen relatif dalam interval [a,b] dan perbedaannya dari komplemen global. Kesimpulan untuk suatu unsur bergantung pada batas interval serta operasi temu dan gabung yang berlaku di dalamnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-11A, B33-11B, B33-11C, B33-11D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-11E tentang pada interval [a, b], mensyaratkan temu = a dan gabung = b, subbab berikut B33-12A (Ketaksamaan Distributif Universal) mengerjakan menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari sifat monotonisitas; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Distributivitas dan Pemisahan Sifat</h2></summary>
  <p><strong>Catatan:</strong> Satu identitas distributif mengimplikasikan identitas dualnya melalui hukum-hukum kisi. Definisi Bab: hukum distributif menyatakan a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c), beserta dualnya untuk gabung terhadap temu. Batas Bab: tidak mengasumsikan semua kisi modular bersifat distributif.</p>

  <details>
  <summary><h3>A. Ketaksamaan Distributif Universal</h3></summary>
  <p><strong>Catatan:</strong> Untuk memperoleh ketaksamaan, cukup tunjukkan bahwa r berada di bawah kedua unsur a dan b∨c; sebagai batas bawah terbesar keduanya, a∧(b∨c) berada di atas r. Pada M₃, perbedaan hasil 0 dan a menunjukkan ketaksamaan ketat, sehingga kesamaan distributif tidak berlaku di sana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaksamaan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas dan menjelaskan bahwa kesamaan memerlukan hukum distributif.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan (a∧b)∨(a∧c)≤a∧(b∨c) menggunakan monotonisitas. • Menjelaskan bahwa kesamaan tambahan merupakan hukum distributif. • Menggunakan contoh dengan ketaksamaan ketat sebagai saksi bahwa hukum distributif gagal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum distributif menyatakan a∧(b∨c)=(a∧b)∨(a∧c), beserta hukum dualnya untuk ∨ terhadap ∧. Dengan r=(a∧b)∨(a∧c), ketaksamaan umum yang dibahas adalah r≤a∧(b∨c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setiap suku a∧b dan a∧c berada di bawah a. Keduanya juga berada di bawah b∨c karena b≤b∨c dan c≤b∨c, serta operasi temu bersifat monoton. 2. Gabung kedua suku tersebut, yaitu r, juga berada di bawah a dan b∨c. Karena itu, r≤a∧(b∨c). 3. Kesamaan pada ketaksamaan tersebut merupakan hukum distributif. Jika ditemukan contoh dengan ketaksamaan ketat, hukum distributif gagal pada contoh itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M₃ dengan atom berbeda a,b,c, berlaku b∨c=1 dan a∧1=a. Namun a∧b=a∧c=0, sehingga (a∧b)∨(a∧c)=0&lt;a∧(b∨c)=a. Jadi ketaksamaan umum dapat ketat dan M₃ tidak distributif. Latihan: Hitung a∧(b∨c) dan (a∧b)∨(a∧c). Kunci: a dan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup ketaksamaan umum dari monotonisitas, kesamaan yang diberikan oleh hukum distributif, dan contoh ketaksamaan ketat pada M₃. Contoh tersebut membuktikan kegagalan hukum distributif pada M₃, tetapi bukan pengganti pembuktian untuk kisi lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-12B, B33-12C, B33-12D, B33-12E; Keterkaitan: Pada B33-12B (Bukti Dualitas Hukum Distributif), pembaca perlu menguraikan (a ∨ b) ∧ (a ∨ c) menggunakan hukum distributif dua kali; bekal dari B33-12A ialah menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari sifat monotonisitas. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>B. Bukti Dualitas Hukum Distributif</h3></summary>
  <p><strong>Catatan:</strong> Sebelum menerapkan identitas ini, pastikan struktur yang dibahas memenuhi hipotesis distributivitas yang digunakan dalam pengembangan. Contoh pada kisi himpunan hanya memeriksa satu pilihan himpunan dan tidak menggantikan pembuktian identitas umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan identitas dual distributivitas dengan mengembangkan (a∨b)∧(a∨c) menggunakan distributivitas dan menyederhanakannya dengan hukum penyerapan.</p>

  <h4>Poin bahasan</h4>
  <p>Mengembangkan (a∨b)∧(a∨c) dengan menerapkan distributivitas dua kali. • Menggunakan hukum penyerapan untuk memperoleh a∨(b∧c). • Memperoleh implikasi sebaliknya dengan menukar operasi temu dan gabung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi, ∧ menyatakan operasi temu dan ∨ menyatakan operasi gabung. Jika temu distributif terhadap gabung, identitas dualnya adalah (a∨b)∧(a∨c)=a∨(b∧c). Implikasi sebaliknya diperoleh dengan menukar kedua operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kembangkan ruas kiri dengan distributivitas: (a∨b)∧(a∨c)=((a∨b)∧a)∨((a∨b)∧c). 2) Gunakan distributivitas sekali lagi pada suku kedua, sehingga diperoleh ((a∨b)∧a)∨((a∧c)∨(b∧c)). 3) Terapkan hukum penyerapan (a∨b)∧a=a dan a∨(a∧c)=a untuk memperoleh a∨(b∧c). 4) Untuk memperoleh implikasi sebaliknya, tukarkan ∧ dan ∨ dalam argumen tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil A={1}, B=∅, dan C={2}. Ruas kiri adalah (A∪B)∩(A∪C)={1}∩{1,2}={1}, sedangkan ruas kanan adalah A∪(B∩C)={1}∪∅={1}. Latihan: Hitung (A∩B)∪(A∩C). Kunci: ∅.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pengembangan identitas (a∨b)∧(a∨c), penggunaan hukum penyerapan, dan perolehan implikasi sebaliknya dengan pertukaran operasi. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A; Pemakai: B33-12C, B33-12D, B33-12E; Keterkaitan: Pada B33-12C (Rantai Bersifat Distributif), pembaca perlu mengurutkan b≤c atau c≤b; bekal dari B33-12B ialah menguraikan (a ∨ b) ∧ (a ∨ c) menggunakan hukum distributif dua kali. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>C. Rantai Bersifat Distributif</h3></summary>
  <p><strong>Catatan:</strong> Keterbandingan unsur merupakan alasan utama pembuktian ini berlaku; jangan menggunakannya pada kisi yang tidak berupa rantai tanpa pembuktian tambahan. Selain itu, sifat distributif tidak dengan sendirinya menjamin bahwa setiap unsur memiliki komplemen, sebagaimana terlihat pada unsur a di C₃.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan keterbandingan setiap dua unsur dalam rantai untuk membuktikan hukum distributif melalui evaluasi operasi minimum dan maksimum.</p>

  <h4>Poin bahasan</h4>
  <p>Memisahkan pembuktian ke dalam kasus b≤c atau c≤b. • Mengevaluasi temu dan gabung sebagai minimum dan maksimum. • Menyimpulkan berlakunya identitas distributif pada rantai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai adalah kisi yang setiap dua unsurnya dapat dibandingkan. Dalam rantai, temu adalah minimum dan gabung adalah maksimum. Hukum distributif yang diperiksa adalah a∧(b∨c)=(a∧b)∨(a∧c) beserta identitas dualnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sembarang a,b,c dalam rantai. 2) Jika b≤c, maka b∨c=c dan a∧b≤a∧c. 3) Karena itu, (a∧b)∨(a∧c)=a∧c=a∧(b∨c). 4) Jika c≤b, pertukarkan peran b dan c; identitas yang sama diperoleh. 5) Rantai C₃={0&lt;a&lt;1} distributif, tetapi tidak setiap unsurnya memiliki komplemen; misalnya, a tidak memiliki komplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, ambil x=0, y=a, dan z=1. Maka x∧(y∨z)=0∧1=0, sedangkan (x∧y)∨(x∧z)=0∨0=0. Untuk sembarang tiga unsur rantai, y dan z selalu sebanding; kasus y≤z atau z≤y menghasilkan identitas yang sama dengan menggunakan minimum dan maksimum. Latihan: Hitung a∧(0∨1). Kunci: a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian berlaku untuk rantai, dengan menggunakan keterbandingan setiap pasangan unsur serta penafsiran temu dan gabung sebagai minimum dan maksimum. Contoh pada C₃ mengilustrasikan satu kasus, sedangkan klaim untuk semua rantai diperoleh dari pembuktian dua kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A, B33-12B; Pemakai: B33-12D; Keterkaitan: Pada B33-12D (Hasil Kali dan Subkisi Distributif), pembaca perlu identitas distributif diwariskan oleh pembatasan dan berlaku per koordinat; bekal dari B33-12C ialah mengurutkan b≤c atau c≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>D. Hasil Kali dan Subkisi Distributif</h3></summary>
  <p><strong>Catatan:</strong> Dalam pembuktian untuk citra homomorfik, pastikan setiap unsur citra yang digunakan memiliki prapeta di domain; hal ini dijamin oleh kesurjektifan ke citra. Jangan menyamakan kesurjektifan ke citra dengan kesurjektifan ke suatu kodomain yang lebih besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahwa subkisi, hasil kali kisi distributif, dan citra homomorfik surjektif mempertahankan identitas distributif.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa subkisi mewarisi identitas dan hasil kali memenuhinya pada setiap koordinat. • Membuktikan bahwa citra homomorfik mewarisi identitas dengan memilih prapeta. • Menyatakan bahwa homomorfisme harus surjektif ke citra yang sedang dibahas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi distributif adalah kisi yang memenuhi hukum distributif. Subkisi menggunakan operasi temu dan gabung yang diwarisi dari kisi asal. Pada hasil kali kisi, kedua operasi dilakukan pada setiap koordinat. Homomorfisme kisi mempertahankan operasi temu dan gabung; citra homomorfik mempertahankan identitas bila setiap unsurnya merupakan citra suatu unsur di domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk subkisi, ambil unsur-unsur di dalamnya dan gunakan identitas distributif yang berlaku di kisi asal; hasil operasinya tetap berada di subkisi. 2) Untuk hasil kali kisi, terapkan identitas distributif pada setiap koordinat. 3) Untuk citra homomorfik surjektif, pilih prapeta bagi tiga unsur citra, terapkan identitas distributif di domain, lalu gunakan sifat homomorfisme untuk memperoleh identitas pada citra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₂ × C₃ dengan C₂ = {0 &lt; 1} dan C₃ = {0 &lt; a &lt; 1}, ambil tiga unsur konkret x = (1, a), y = (0, 1), dan z = (1, 0). Pada ruas kiri hukum distributif, y ∨ z = (0 ∨ 1, 1 ∨ 0) = (1, 1), sehingga x ∧ (y ∨ z) = (1, a) ∧ (1, 1) = (1, a). Pada ruas kanan, x ∧ y = (0, a) dan x ∧ z = (1, 0), sehingga (x ∧ y) ∨ (x ∧ z) = (0, a) ∨ (1, 0) = (1, a). Kedua ruas bernilai sama karena hukum distributif berlaku per koordinat.
Latihan: Periksa kesamaan dual x ∨ (y ∧ z) = (x ∨ y) ∧ (x ∨ z) untuk x = (0, a), y = (1, 0), dan z = (1, 1) pada C₂ × C₃.
Kunci: Kedua ruas menghasilkan (1, a), karena x ∨ (1, 0) = (1, a) dan (1, a) ∧ (1, 1) = (1, a).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan meliputi pewarisan identitas distributif oleh subkisi, penerapannya pada setiap koordinat hasil kali, serta pewarisannya oleh citra homomorfik surjektif. Sifat distributif, modular, berbatas, atau lengkap lainnya tidak dianggap berlaku kecuali dinyatakan sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-12A, B33-12B, B33-12C; Pemakai: B33-22A; Keterkaitan: Pada B33-22A (Dossier Kisi Pembagi D₁₂), pembaca membangun relasi habis-bagi pada D₁₂ dan memetakannya ke C₃ × C₂; bekal dari B33-12D ialah pewarisan identitas distributif pada hasil kali dan subkisi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
  <details>
  <summary><h3>E. Ketunggalan Komplemen pada Kisi Distributif</h3></summary>
  <p><strong>Catatan:</strong> Langkah b∧(a∨c) memerlukan distributivitas, sedangkan penggantian a∨c dengan 1 dan b∧a dengan 0 memerlukan bahwa b dan c benar-benar komplemen. Karena itu, bukti keunikan ini tidak membuktikan keberadaan komplemen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa dua komplemen suatu unsur dalam kisi berbatas distributif harus sama tanpa menganggap bahwa setiap unsur mempunyai komplemen.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan bahwa b dan c adalah komplemen dari a. • Membuktikan b=b∧c dengan distributivitas dan hukum komplemen. • Menyimpulkan keunikan jika komplemen ada, tanpa menyimpulkan keberadaan komplemen untuk setiap unsur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi berbatas dengan unsur terkecil 0 dan unsur terbesar 1, komplemen b dari a memenuhi a∧b=0 dan a∨b=1. Keunikan komplemen pada kisi distributif berarti bahwa jika b dan c sama-sama komplemen dari a, maka b=c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan b dan c adalah komplemen dari a di kisi berbatas distributif L. 2) Gunakan a∨c=1 dan distributivitas: b=b∧1=b∧(a∨c)=(b∧a)∨(b∧c). 3) Karena b∧a=0, diperoleh b=b∧c. 4) Dengan menukar peran b dan c, diperoleh c=b∧c, sehingga b=c. Kesimpulan ini hanya menyatakan keunikan apabila komplemen ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil x={1}. Komplemen y harus memenuhi x∩y=∅ dan x∪y={1,2}; kedua syarat itu memaksa y={2}. Jika z juga komplemen, maka y=y∩(x∪z)=(y∩x)∪(y∩z)=y∩z; dengan menukar y dan z, diperoleh z=y. Latihan: Tentukan komplemen {2}. Kunci: {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini berlaku pada kisi berbatas distributif dan menyatakan keunikan dua komplemen dari unsur yang sama. Hasil ini tidak menyatakan bahwa setiap unsur mempunyai komplemen dan tidak boleh diterapkan pada struktur lain tanpa memeriksa syarat kisi, batas, dan distributivitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A, B33-12A, B33-12B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-12E tentang merujuk pembuktian di Buku 32 melalui b = b ∧ c = c, subbab berikut B33-13A (Distributivitas Mengimplikasikan Modularitas) mengerjakan memakai dual D dan a≤c; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Hukum Modular dan Kisi Subruang</h2></summary>
  <p><strong>Catatan:</strong> Hukum modular hanya berlaku ketika a ≤ c, sehingga lebih lemah daripada distributivitas. Definisi Bab: a ≤ c ⇒ a ∨ (b ∧ c) = (a ∨ b) ∧ c; pada kisi subruang, temu adalah irisan dan gabung adalah jumlah subruang. Batas Bab: tidak membangun geometri proyektif ataupun teori dimensi umum.</p>

  <details>
  <summary><h3>A. Distributivitas Mengimplikasikan Modularitas</h3></summary>
  <p><strong>Catatan:</strong> Penggantian a∧c dengan a bergantung pada syarat a≤c. Saat menggunakan hukum ini pada kisi selain kisi himpunan, pastikan bahwa operasi temu, gabung, dan hubungan urutnya memang memenuhi definisi yang digunakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa setiap kisi distributif memenuhi hukum modular dengan menggunakan syarat a≤c dan identitas distributivitas.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan a≤c untuk memperoleh a∧c=a. • Mengembangkan (a∨b)∧c dengan distributivitas. • Menyederhanakan hasil menjadi a∨(b∧c).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum modular menyatakan bahwa a≤c⇒a∨(b∧c)=(a∨b)∧c. Dalam kisi subruang, temu adalah irisan dan gabung adalah jumlah subruang. Setiap kisi distributif memenuhi hukum modular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari (a∨b)∧c. 2) Gunakan distributivitas untuk memperoleh (a∧c)∨(b∧c). 3) Karena a≤c, berlaku a∧c=a. 4) Hasilnya a∨(b∧c), sehingga hukum modular terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi distributif P({1,2,3}), ambil A={1}, B={2}, dan C={1,3}; berlaku A⊆C. Ruas kiri adalah (A∪B)∩C={1,2}∩{1,3}={1}. Ruas kanan adalah A∪(B∩C)={1}∪∅={1}. Latihan: Hitung kedua ruas untuk A={2}, B={3}, dan C={1,2}. Kunci: Kedua ruas adalah {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membuktikan bahwa distributivitas mengakibatkan modularitas dengan menggunakan a≤c. Kesimpulan tersebut tidak menyatakan bahwa setiap kisi modular bersifat distributif; contoh hanya memeriksa satu penerapan hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-13B, B33-13C, B33-13D, B33-13E; Keterkaitan: Pada B33-13B (Satu Ketaksamaan Modular Umum), pembaca perlu memakai a≤c; bekal dari B33-13A ialah memakai dual D dan a≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>B. Satu Ketaksamaan Modular Umum</h3></summary>
  <p><strong>Catatan:</strong> Contoh N₅ memperlihatkan bahwa ketaksamaan umum dapat ketat, bukan bahwa ketaksamaannya gagal. Untuk menyimpulkan modularitas, diperlukan kesamaan pada kondisi a≤c; jangan menganggap bahwa ketaksamaan yang telah dibuktikan juga memberikan arah sebaliknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaksamaan modular yang selalu berlaku dan menjelaskan bahwa ketatnya ketaksamaan tidak membantah hukum kisi.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan syarat a≤c. • Membuktikan a∨(b∧c) berada di bawah c dan a∨b. • Menyimpulkan ketaksamaan umum dan mengidentifikasi ketaksamaan arah sebaliknya sebagai isi modularitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan a≤c, ketaksamaan umum yang berlaku adalah a∨(b∧c)≤(a∨b)∧c. Kesamaan pada ketaksamaan ini merupakan isi hukum modular dalam kondisi a≤c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan r=a∨(b∧c) dan anggap a≤c. Karena a≤c dan b∧c≤c, diperoleh r≤c. 2) Karena a≤a∨b dan b∧c≤b≤a∨b, diperoleh r≤a∨b. 3) Maka r≤(a∨b)∧c. Ketaksamaan arah sebaliknya tidak selalu berlaku; ketaksamaan itulah yang harus dibuktikan untuk memperoleh hukum modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a≤c, maka a∨(b∧c)≤(a∨b)∧c. Pada N₅ dengan 0&lt;a&lt;b&lt;1 dan c tidak sebanding dengan a maupun b, ambil a≤b dan unsur d=c. Diperoleh a∨(c∧b)=a, sedangkan (a∨c)∧b=b. Latihan: Mengapa ruas kiri selalu berada di bawah ruas kanan? Kunci: a∨(b∧c) berada di bawah a∨b dan di bawah c, sehingga berada di bawah temu keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membuktikan ketaksamaan umum dengan syarat a≤c serta menunjukkan melalui N₅ bahwa kesamaan tidak selalu berlaku. Ketaksamaan ini sendiri tidak menyatakan bahwa kisi tersebut modular.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A; Pemakai: B33-13C, B33-13E; Keterkaitan: Pada B33-13C (Modularitas Kisi Subruang), pembaca perlu ambil u∈(A+B)∩C, u=a+b, A⊆C; bekal dari B33-13B ialah memakai a≤c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>C. Modularitas Kisi Subruang</h3></summary>
  <p><strong>Catatan:</strong> Dalam inklusi balik, syarat A⊆C memastikan bahwa a∈C, sehingga pengurangan u−a tetap berada di C. Argumen ini menggunakan operasi dan sifat ruang vektor; jangan menganggap bentuk pengurangan tersebut tersedia pada kisi umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan hukum modular untuk subruang dengan menulis u∈(A+B)∩C sebagai u=a+b dan menggunakan A⊆C untuk memperoleh b=u−a∈B∩C.</p>

  <h4>Poin bahasan</h4>
  <p>Mengambil u∈(A+B)∩C dan menulis u=a+b dengan A⊆C. • Menyimpulkan b=u−a∈B∩C. • Membuktikan kedua inklusi untuk memperoleh kesamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang A,B,C dengan A⊆C, hukum modular menyatakan A+(B∩C)=(A+B)∩C. Penjumlahan subruang adalah operasi gabung, sedangkan irisan subruang adalah operasi temu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika v=a+b dengan a∈A dan b∈B∩C, maka v∈A+B. Karena A⊆C dan b∈C, berlaku v∈C. Jadi, A+(B∩C)⊆(A+B)∩C. 2) Sebaliknya, ambil u∈(A+B)∩C. Tuliskan u=a+b dengan a∈A dan b∈B. Karena u∈C dan a∈A⊆C, diperoleh b=u−a∈C, sehingga b∈B∩C. Maka u∈A+(B∩C). 3) Kedua inklusi memberikan A+(B∩C)=(A+B)∩C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam V=ℚ³, tetapkan A=span(e₁), B=span(e₂), dan C=span(e₁,e₃). Karena A⊆C, (A+B)∩C=span(e₁,e₂)∩span(e₁,e₃)=span(e₁)=A. Sementara itu, A+(B∩C)=A+{0}=A. Latihan: Tentukan B∩C. Kunci: {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian berlaku untuk subruang A,B,C dengan A⊆C, menggunakan operasi penjumlahan dan irisan subruang. Contoh di ℚ³ mengilustrasikan satu kasus; kesamaan umum diperoleh dari pembuktian kedua inklusi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03D, B33-13A, B33-13B; Pemakai: B33-13D; Keterkaitan: Pada B33-13D (Kisi Subruang yang Non-Distributif), pembaca perlu mengambil tiga garis berbeda di ℚ²; bekal dari B33-13C ialah ambil u∈(A+B)∩C, u=a+b, A⊆C. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>D. Kisi Subruang yang Non-Distributif</h3></summary>
  <p><strong>Catatan:</strong> Untuk membuktikan kegagalan identitas, penting memastikan bahwa V+W=ℚ² dan bahwa irisan setiap pasangan garis berbeda adalah {0}. Perbedaan kedua ruas pada contoh ini menunjukkan bahwa kisi subruang ℚ² tidak distributif, bukan bahwa semua kisi subruang memiliki perilaku yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa hukum distributif gagal pada kisi subruang ℚ² dengan menggunakan tiga garis berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Memilih tiga garis berbeda U,V,W⊂ℚ². • Menghitung U∩(V+W). • Membandingkan hasilnya dengan (U∩V)+(U∩W).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi subruang ℚ², temu adalah irisan dan gabung adalah jumlah subruang. Hukum distributif yang diperiksa adalah U∩(V+W)=(U∩V)+(U∩W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih tiga garis berbeda U,V,W di ℚ². 2) Setiap dua garis berbeda membentang seluruh ℚ², sehingga V+W=ℚ² dan U∩(V+W)=U. 3) Setiap dua garis berbeda beririsan di {0}, sehingga U∩V=U∩W={0} dan (U∩V)+(U∩W)={0}. 4) Karena U≠{0}, kedua ruas berbeda dan hukum distributif gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi subruang ℚ², ambil U=span{(1,0)}, V=span{(0,1)}, dan W=span{(1,1)}. Karena V+W=ℚ², diperoleh U∩(V+W)=U. Namun, U∩V=U∩W={0}, sehingga (U∩V)+(U∩W)={0}. Kedua ruas berbeda, jadi hukum distributif gagal. Latihan: Hitung U∩V dan U∩W. Kunci: Keduanya {0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menunjukkan kegagalan identitas distributif tertentu pada kisi subruang ℚ² melalui tiga garis berbeda. Kesimpulan tidak menyatakan bahwa hukum modular juga gagal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A, B33-13C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-13D tentang mengambil tiga garis berbeda di ℚ², subbab berikut B33-13E (Bentuk Dual Hukum Modular) mengerjakan menyusun versi setara untuk b ≤ c melalui pembalikan urutan; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>E. Bentuk Dual Hukum Modular</h3></summary>
  <p><strong>Catatan:</strong> Saat menurunkan hukum modular dual, pastikan urutan pembanding dan nama variabel tetap konsisten: syarat z≤x menghasilkan x∧(y∨z)=(x∧y)∨z. Jangan menyimpulkan sifat distributif, modular, atau lengkap dari perubahan urutan saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan bentuk ekuivalen hukum modular dengan syarat b≤c melalui pembalikan urutan dan memeriksa penggantian variabel pada hukum modular dual.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan bentuk ekuivalen dengan syarat b≤c melalui pembalikan urutan. • Memeriksa penggantian variabel. • Menjelaskan sifat modular yang bersifat swa-dual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum modular dual adalah bentuk hukum modular pada kisi berurutan terbalik, yang dinotasikan sebagai hukum modular dalam Lᵒᵖ. Bentuknya ialah x∧(y∨z)=(x∧y)∨z dengan syarat z≤x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Balik urutan pada hipotesis hukum modular sehingga syaratnya menjadi x≥z, lalu tukar operasi gabung dan temu. Hasilnya ialah x∧(y∨z)=(x∧y)∨z. 2) Untuk menuliskan bentuk dengan syarat b≤c, tetapkan x=c dan z=b. Dengan demikian, diperoleh c∧(y∨b)=(c∧y)∨b. 3) Bentuk dual tersebut menyatakan kesetaraan hukum modular pada urutan terbalik; hal ini tidak memberikan teorema struktural tentang semua kisi modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi subruang, identitas modular pada urutan terbalik dapat ditulis x∧(y∨z)=(x∧y)∨z dengan z≤x. Ambil x=ℚ², y=span(e₁), dan z=span(e₂). Sisi kiri adalah ℚ²∩ℚ²=ℚ², sedangkan sisi kanan adalah span(e₁)+span(e₂)=ℚ². Latihan: Sebutkan syarat penting pada z. Kunci: z≤x.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penurunan bentuk hukum modular dual dengan syarat b≤c melalui pembalikan urutan, pemeriksaan penggantian variabel, dan penjelasan sifat modular yang bersifat swa-dual. Sifat distributif, modular, berbatas, atau lengkap tidak diasumsikan kecuali dinyatakan secara eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-13A, B33-13B; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-13E tentang menyusun versi setara untuk b ≤ c melalui pembalikan urutan, subbab berikut B33-14A (Temu dan Gabung pada M₃) mengerjakan atom-atom berbeda memiliki temu 0 dan gabung 1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 14: M₃ dan N₅ sebagai Sertifikat Non-Distributif dan Non-Modular</h2></summary>
  <p><strong>Catatan:</strong> Tabel urutan dan operasi eksplisit mencegah kesalahan pelabelan diagram. Definisi Bab: M₃ = {0, a, b, c, 1} memiliki tiga atom yang tak saling sebanding; N₅ memiliki rantai 0 &lt; a &lt; b &lt; 1 dan satu unsur c dengan 0 &lt; c &lt; 1. Batas Bab: tidak mengklaim pembuktian teorema karakterisasi subkisi terlarang secara umum.</p>

  <details>
  <summary><h3>A. Temu dan Gabung pada M₃</h3></summary>
  <p><strong>Catatan:</strong> Dalam menyusun tabel M₃, bedakan pasangan atom berbeda dari pasangan sebanding: pasangan atom berbeda memiliki temu 0 dan gabung 1, sedangkan pasangan sebanding mengikuti urutannya. Contoh perhitungan ini hanya berlaku berdasarkan struktur M₃ yang telah ditentukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan temu dan gabung atom-atom berbeda serta menjelaskan peran elemen ujung sebagai batas pada M₃.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan bahwa temu atom-atom berbeda adalah 0 dan gabungnya adalah 1. • Menjelaskan bahwa elemen ujung berperan sebagai batas. • Membangun operasi temu dan gabung untuk semua pasangan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi M₃ terdiri atas 0, 1, dan tiga atom yang saling tak sebanding; secara lokal, M₃={0,a,b,c,1}, dengan atom a, b, dan c. Kisi N₅ terdiri atas rantai 0&lt;a&lt;b&lt;1 serta elemen c dengan 0&lt;c&lt;1. Pada M₃, dua atom berbeda memiliki temu 0 dan gabung 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk pasangan yang sebanding, tentukan temu sebagai unsur yang lebih kecil dan gabung sebagai unsur yang lebih besar. 2) Untuk dua atom berbeda, gunakan fakta bahwa satu-satunya batas bawah bersama adalah 0 dan satu-satunya batas atas bersama adalah 1. Kedua pola ini menentukan tabel operasi untuk semua pasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M₃={0,a,b,c,1}, dua atom berbeda memenuhi a∧b=0 dan a∨b=1. Untuk pasangan sebanding, berlaku a∧1=a dan a∨1=1. Setiap pasangan memiliki temu dan gabung, sehingga tabel operasi dapat dibangun dari dua pola tersebut. Latihan: Hitung b∧c dan b∨c. Kunci: b∧c=0 dan b∨c=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada temu dan gabung atom-atom berbeda di M₃, peran elemen ujung sebagai batas, dan penentuan operasi untuk semua pasangan di kisi tersebut. Hasil ini tidak diterapkan pada urutan atau kisi lain tanpa memeriksa definisi, domain, dan keberadaan batasnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-14B, B33-14C, B33-14F; Keterkaitan: Pada B33-14B (M₃ Berkomplemen namun Non-Distributif), pembaca perlu a memiliki dua komplemen b dan c; bekal dari B33-14A ialah atom-atom berbeda memiliki temu 0 dan gabung 1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>B. M₃ Berkomplemen namun Non-Distributif</h3></summary>
  <p><strong>Catatan:</strong> Untuk menyimpulkan bahwa M₃ tidak distributif, perbandingan kedua ruas harus diselesaikan sampai diperoleh a dan 0, lalu dipastikan bahwa a≠0. Keberadaan dua komplemen bagi a sendiri bukanlah perhitungan yang membuktikan kegagalan distributivitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa a memiliki komplemen b dan c serta menggunakan keduanya untuk membuktikan kegagalan hukum distributif di M₃.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa a memiliki komplemen b dan c. • Menghitung a∧(b∨c)=a, sedangkan ruas kanannya bernilai 0. • Memberikan saksi bahwa M₃ tidak distributif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M₃ adalah kisi dengan tiga atom a, b, dan c. Dalam kisi ini, a∧b=a∧c=0 dan a∨b=a∨c=1, sehingga b dan c masing-masing merupakan komplemen a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi bahwa a∧b=a∧c=0 dan a∨b=a∨c=1. Dengan demikian, a memiliki dua komplemen, yaitu b dan c. 2) Hitung a∧(b∨c)=a∧1=a. Sementara itu, (a∧b)∨(a∧c)=0∨0=0. Karena a≠0, hukum distributif gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, unsur atom a memiliki dua komplemen berbeda, b dan c: a∧b=a∧c=0 serta a∨b=a∨c=1. Namun, hukum distributif gagal karena a∧(b∨c)=a∧1=a, sedangkan (a∧b)∨(a∧c)=0∨0=0. Karena a≠0, kedua sisi tidak sama. Latihan: Apakah M₃ distributif? Kunci: Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada komplemen a, perhitungan a∧(b∨c)=a sementara (a∧b)∨(a∧c)=0, dan penggunaan perhitungan itu sebagai saksi kegagalan distributivitas di M₃. Penerapan pada kisi lain memerlukan pemeriksaan ulang terhadap operasi dan hipotesisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A; Pemakai: B33-14C, B33-14F; Keterkaitan: Pada B33-14C (Kisi M₃ Bersifat Modular), pembaca perlu untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua pasangan yang sebanding; bekal dari B33-14B ialah a memiliki dua komplemen b dan c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>C. Kisi M₃ Bersifat Modular</h3></summary>
  <p><strong>Catatan:</strong> Langkah penting dalam pembuktian ini adalah memastikan bahwa tiga kasus tersebut benar-benar mencakup setiap pasangan x≤z di M₃; setelah itu, hukum modular diperiksa pada tiap kasus. Jangan menggeneralisasikan hasil untuk M₃ menjadi klaim tentang semua kisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kemodularan M₃ dengan menunjukkan bahwa untuk setiap x≤z, kasus x=0, z=1, atau x=z mencakup semua pasangan tersebut dan hukum modular berlaku pada setiap kasus.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan bahwa untuk x≤z, kasus x=0, z=1, atau x=z mencakup semua pasangan sebanding. • Memeriksa secara langsung hukum modular pada setiap kasus. • Menyimpulkan bahwa M₃ modular.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum modular menyatakan bahwa jika x≤z, maka x∨(y∧z)=(x∨y)∧z. Pada M₃, setiap pasangan x≤z termasuk dalam salah satu kasus x=0, z=1, atau x=z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x=0, kedua ruas hukum modular menjadi y∧z. 2) Jika z=1, kedua ruas menjadi x∨y. 3) Jika x=z, kedua ruas menjadi x∨(y∧x)=x dan (x∨y)∧x=x. Ketiga kasus mencakup semua pasangan x≤z di M₃, sehingga M₃ modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, uji hukum modular x∨(y∧z)=(x∨y)∧z untuk x≤z. Jika x=0, kedua ruas menjadi y∧z. Jika z=1, kedua ruas menjadi x∨y. Jika x=z, kedua ruas sama dengan x, sebab x∨(y∧x)=x dan (x∨y)∧x=x. Semua pasangan terurut di M₃ termasuk salah satu kasus ini, sehingga M₃ modular. Latihan: Sebutkan status modular M₃. Kunci: Modular.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menelaah pembuktian kemodularan M₃ melalui tiga kasus untuk x≤z: x=0, z=1, atau x=z. Kesimpulan berlaku untuk M₃ berdasarkan struktur dan definisi yang dinyatakan, bukan sebagai pernyataan tentang semua kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A, B33-14B; Pemakai: B33-14F; Keterkaitan: Pada B33-14F (Perbandingan Dua Contoh Tandingan: M₃ dan N₅), pembaca perlu membandingkan M₃ yang modular dan N₅ yang non-modular; bekal dari B33-14C ialah untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua pasangan yang sebanding. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>D. Tabel Operasi Kisi N₅</h3></summary>
  <p><strong>Catatan:</strong> Saat menyusun tabel N₅, pertahankan syarat 0&lt;a&lt;b&lt;1 dan posisi c yang tidak sebanding dengan a maupun b. Hubungan silang menghasilkan temu 0 dan gabung 1, sedangkan pasangan pada rantai mengikuti urutannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan hubungan temu dan gabung antara c dengan a dan b serta menentukan operasi pada pasangan yang berada di rantai dalam N₅.</p>

  <h4>Poin bahasan</h4>
  <p>Menuliskan c∧a=c∧b=0 dan c∨a=c∨b=1. • Menentukan temu dan gabung pasangan pada rantai dengan operasi minimum dan maksimum. • Memastikan bahwa setiap pasangan di N₅ memiliki temu dan gabung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N₅ adalah kisi pentagon dengan rantai 0&lt;a&lt;b&lt;1 dan elemen c yang memenuhi 0&lt;c&lt;1 serta tidak sebanding dengan a maupun b. Hubungan silang yang berlaku ialah c∧a=c∧b=0 dan c∨a=c∨b=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk pasangan pada rantai 0&lt;a&lt;b&lt;1, tentukan temu sebagai unsur yang lebih kecil dan gabung sebagai unsur yang lebih besar. 2) Untuk pasangan silang c dengan a atau b, gunakan temu 0 dan gabung 1. Hubungan ini melengkapi penentuan temu dan gabung bagi semua pasangan di N₅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pentagon N₅ dengan 0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1, c tidak sebanding dengan a maupun b. Maka a∧c=b∧c=0 dan a∨c=b∨c=1. Untuk pasangan pada rantai 0&lt;a&lt;b&lt;1, temu dan gabung masing-masing adalah minimum dan maksimum; pasangan yang melibatkan c memiliki batas bersama berupa 0 atau 1. Jadi, setiap pasangan memiliki temu dan gabung. Latihan: Hitung a∨c. Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup hubungan temu dan gabung antara c dengan a dan b, operasi minimum dan maksimum untuk pasangan pada rantai, serta pemeriksaan bahwa setiap pasangan di N₅ memiliki temu dan gabung. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-14E, B33-14F; Keterkaitan: Pada B33-14E (Kisi N₅ Bersifat Non-Modular), pembaca perlu memakai a≤b; bekal dari B33-14D ialah menulis c∧a=c∧b=0, c∨a=c∨b=1. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>E. Kisi N₅ Bersifat Non-Modular</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan ini bergantung pada hubungan khusus di N₅, yaitu c∧b=0, a∨c=1, dan a&lt;b. Pastikan hubungan tersebut digunakan pada ruas yang tepat sebelum menyimpulkan bahwa N₅ tidak modular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan a≤b untuk menunjukkan kegagalan hukum modular di N₅ dengan membandingkan a∨(c∧b)=a dan (a∨c)∧b=b≠a.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan syarat a≤b. • Menghitung ruas kiri a∨(c∧b)=a. • Menghitung ruas kanan (a∨c)∧b=b≠a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada N₅, unsur-unsurnya memenuhi 0&lt;a&lt;b&lt;1, sedangkan c tidak sebanding dengan a maupun b. Khususnya, a≤b, c∧b=0, dan a∨c=1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung a∨(c∧b)=a∨0=a. 2) Hitung (a∨c)∧b=1∧b=b. Karena b≠a, hukum modular gagal di N₅, sehingga N₅ tidak modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam N₅ dengan 0&lt;a&lt;b&lt;1 dan c tidak sebanding dengan a maupun b, pilih x=a, y=c, dan z=b. Karena c∧b=0 dan a∨c=1, diperoleh a∨(c∧b)=a, sedangkan (a∨c)∧b=b. Karena a≠b, hukum modular gagal. Latihan: Apakah N₅ distributif? Kunci: Tidak, sebab setiap kisi distributif adalah modular.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan a≤b dan menghitung kedua ruas hukum modular untuk menunjukkan bahwa ruas kiri bernilai a, sedangkan ruas kanan bernilai b≠a. Contoh ini menjadi saksi kegagalan hukum modular di N₅; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14D; Pemakai: B33-14F; Keterkaitan: Pada B33-14F (Perbandingan Dua Contoh Tandingan: M₃ dan N₅), pembaca perlu membandingkan M₃ yang modular dan N₅ yang non-modular; bekal dari B33-14E ialah memakai a≤b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>F. Perbandingan Dua Contoh Tandingan: M₃ dan N₅</h3></summary>
  <p><strong>Catatan:</strong> M₃ menunjukkan bahwa kisi dapat tidak distributif tetapi tetap modular, sedangkan N₅ memberikan saksi kegagalan modularitas. Perbedaan ini juga memastikan bahwa kedua kisi berlima unsur tersebut tidak isomorfik; jangan menyamakan contoh-contoh ini dengan seluruh kisi yang tidak distributif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan pembuktian kemodularan M₃ dan kegagalan kemodularan N₅, menunjukkan bahwa keduanya tidak distributif, serta menjelaskan implikasi yang gagal.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan M₃ yang modular dengan N₅ yang tidak modular. • Mencatat bahwa M₃ dan N₅ sama-sama tidak distributif. • Membedakan implikasi yang gagal melalui contoh tandingan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M₃ dan N₅ adalah dua kisi berlima unsur yang berbeda. M₃ modular tetapi tidak distributif, sedangkan N₅ tidak modular dan tidak distributif. Karena sifat modularitasnya berbeda, kedua model berlima unsur tersebut tidak isomorfik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan pembagian kasus untuk pasangan sebanding di M₃ guna membuktikan kemodularannya, lalu gunakan tiga atomnya sebagai saksi kegagalan distributivitas. 2) Di N₅, gunakan x=a≤z=b dan y=c sebagai saksi kegagalan hukum modular. 3) Jangan menyimpulkan bahwa semua kisi tidak distributif sama dengan M₃ atau N₅. Kedua contoh ini menunjukkan bahwa kegagalan distributivitas tidak selalu mengakibatkan kegagalan modularitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M₃ modular tetapi tidak distributif, sebagaimana ditunjukkan oleh a∧(b∨c)=a≠0=(a∧b)∨(a∧c). N₅ tidak modular: pilih x=a≤z=b dan y=c. Maka x∨(y∧z)=a∨0=a, sedangkan (x∨y)∧z=1∧b=b. Karena a≠b, hukum modular gagal. Latihan: Apakah kegagalan distributivitas mengakibatkan kegagalan modularitas? Kunci: Tidak; M₃ merupakan contoh tandingan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membandingkan M₃ yang modular dan tidak distributif dengan N₅ yang tidak modular dan tidak distributif, serta memisahkan implikasi yang gagal. Sifat distributif, modular, berbatas, atau lengkap tidak diasumsikan kecuali dinyatakan secara eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-14A, B33-14B, B33-14C, B33-14D, B33-14E; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-14F tentang membandingkan M₃ yang modular dan N₅ yang non-modular, subbab berikut B33-15A (Ideal Utama pada Kisi) mengerjakan x, y≤a⇒x∨y≤a; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Ideal Kisi dan Himpunan Bawah</h2></summary>
  <p><strong>Catatan:</strong> Ideal kisi menuntut ketertutupan terhadap gabung berhingga, sehingga himpunan bawah umum saja belum cukup. Definisi Bab: I adalah himpunan bagian tak kosong yang tertutup ke bawah dan tertutup terhadap gabung biner; ↓a adalah ideal utama; kisi berhingga memiliki unsur terkecil 0. Batas Bab: ideal Boolean pada Buku 32 merupakan kasus khusus dan tidak diulang sebagai hasil bagi Boolean.</p>

  <details>
  <summary><h3>A. Ideal Utama pada Kisi</h3></summary>
  <p><strong>Catatan:</strong> Untuk membuktikan bahwa ↓a ideal, periksa ketiga syaratnya secara terpisah: himpunan harus tidak kosong, tertutup ke bawah, dan tertutup terhadap gabung biner. Dalam contoh P({1,2}), ketiadaan ∅ langsung menggagalkan ketertutupan ke bawah bagi F.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa jika x,y≤a, maka x∨y≤a, dan menggunakan ketertutupan ke bawah untuk menunjukkan bahwa ↓a adalah ideal.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa x,y≤a mengakibatkan x∨y≤a. • Menjelaskan ketertutupan ke bawah. • Membuktikan bahwa ↓a merupakan ideal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal kisi adalah himpunan tak kosong yang tertutup ke bawah dan tertutup terhadap gabung biner. Ideal utama yang dibangkitkan oleh a dinotasikan dengan ↓a={x:x≤a}. Kisi berhingga memiliki elemen bawah 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x∈↓a dan y≤x, maka y≤x≤a, sehingga y∈↓a. Jadi, ↓a tertutup ke bawah. 2) Jika x,y∈↓a, maka x≤a dan y≤a. Karena a merupakan batas atas keduanya, x∨y≤a, sehingga x∨y∈↓a. 3) Karena a∈↓a, himpunan ↓a tidak kosong. Dengan demikian, ↓a memenuhi syarat sebagai ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), I={∅,{1}} adalah ideal karena tertutup ke bawah dan terhadap gabung berhingga. Sebaliknya, F={{1},{2},{1,2}} bukan ideal karena tidak memuat ∅, yang berada di bawah {1}. Latihan: Apakah {∅,{2}} merupakan ideal? Kunci: Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada sifat x,y≤a⇒x∨y≤a, ketertutupan ke bawah, dan pembuktian bahwa ↓a adalah ideal. Penerapan pada urutan atau kisi lain memerlukan pemeriksaan definisi, domain, dan syarat keberadaan batas yang bersangkutan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-15B, B33-15C, B33-15D, B33-15E; Keterkaitan: Pada B33-15B (Himpunan Bawah yang Bukan Ideal), pembaca perlu mengambil himpunan bawah {0, a, b} di M₃; bekal dari B33-15A ialah x, y≤a⇒x∨y≤a. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Himpunan Bawah yang Bukan Ideal</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini membedakan syarat menjadi himpunan bawah dari syarat menjadi ideal: himpunan {0, a, b} memenuhi syarat pertama, tetapi gagal memenuhi ketertutupan terhadap gabung karena a∨b=1∉{0, a, b}. Karena itu, sifat himpunan bawah saja tidak cukup untuk menyimpulkan bahwa suatu himpunan merupakan ideal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa himpunan bawah {0, a, b} di M₃ bukan ideal karena a∨b=1 tidak berada di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan himpunan bawah {0, a, b} di M₃. • Menunjukkan bahwa a∨b=1 tidak berada di dalam himpunan tersebut. • Menggunakan contoh itu sebagai contoh tandingan terhadap anggapan bahwa setiap himpunan bawah merupakan ideal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S disebut himpunan bawah apabila setiap unsur yang berada di bawah anggota S juga termasuk dalam S. Dalam M₃, S={0, a, b} merupakan himpunan bawah. Ideal kisi juga harus tertutup terhadap operasi gabung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa unsur-unsur yang berada di bawah a atau b. Di M₃, unsur-unsur tersebut hanya 0, a, dan b, sehingga semuanya berada di S dan S merupakan himpunan bawah. 2. Periksa ketertutupan terhadap gabung. Karena a∨b=1 dan 1∉S, himpunan S tidak tertutup terhadap gabung, sehingga bukan ideal kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, himpunan I={0, a, b} adalah himpunan bawah karena semua unsur di bawah a atau b hanya 0 dan unsur itu sendiri. Namun, a∨b=1 tidak berada di I. Jadi, I tidak tertutup terhadap gabung dan bukan ideal kisi. Latihan: Apakah {0, a} merupakan ideal? Kunci: Ya, karena a∨0=a dan setiap unsur di bawah anggotanya tetap berada di dalam himpunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini terbatas pada himpunan {0, a, b} di M₃, pemeriksaan bahwa a∨b=1 berada di luar himpunan tersebut, dan penggunaannya sebagai contoh tandingan. Penerapan pada kisi lain memerlukan pemeriksaan ulang terhadap unsur dan operasi yang berlaku di kisi tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A; Pemakai: B33-15C, B33-15E; Keterkaitan: Pada B33-15C (Ideal yang Dibangun), pembaca perlu mengambil unsur-unsur ≤ gabung berhingga dari pembangun; bekal dari B33-15B ialah mengambil himpunan bawah {0, a, b} di M₃. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Ideal yang Dibangun</h3></summary>
  <p><strong>Catatan:</strong> Gabung atas himpunan kosong penting dalam definisi ini: pada kisi berbatas, nilainya adalah 0 sehingga ideal yang dibangkitkan oleh himpunan kosong adalah {0}. Saat memakai rumus 〈A〉, pastikan gabung yang digunakan memang gabung berhingga dan unsur yang dipilih benar-benar berada di bawah gabung tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan ideal yang dibangkitkan oleh A sebagai himpunan semua unsur yang berada di bawah gabung berhingga unsur-unsur A.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan unsur-unsur yang berada di bawah gabung berhingga unsur pembangkit. • Memeriksa ketertutupan terhadap pengambilan unsur yang lebih kecil dan terhadap gabung berhingga. • Membuktikan bahwa ideal yang diperoleh merupakan ideal terkecil yang memuat A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi berbatas, ideal yang dibangkitkan oleh A dinotasikan dengan 〈A〉 dan didefinisikan sebagai 〈A〉={x:x≤∨ berhingga F, F⊆A}. Gabung berhingga di sini mencakup gabung atas himpunan kosong; gabung tersebut bernilai 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk semua gabung berhingga unsur-unsur A, lalu ambil semua unsur yang berada di bawah gabung-gabung tersebut. Himpunan yang dihasilkan tertutup ke bawah. 2. Gabung dua saksi berhingga dapat dibentuk dengan menggabungkan kedua himpunan saksi. Karena itu, himpunan tersebut tertutup terhadap gabung berhingga. 3. Setiap ideal yang memuat A harus memuat gabung berhingga unsur-unsur A beserta semua unsur yang berada di bawah gabung tersebut. Jadi, 〈A〉 merupakan ideal terkecil yang memuat A. Jika A kosong dan kisi berbatas, gabung atas himpunan kosong bernilai 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), ambil generator G={{1},{2}}. Ideal yang dibangkitkan harus memuat ∅, {1}, {2}, dan gabung {1}∪{2}={1,2}; hasilnya seluruh P({1,2}). Himpunan ini merupakan himpunan bawah, tertutup terhadap gabung berhingga, dan merupakan ideal terkecil yang memuat G. Latihan: Tentukan ideal yang dibangkitkan oleh {{1}}. Kunci: {∅,{1}}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penentuan ideal yang dibangkitkan oleh suatu himpunan, pemeriksaan ketertutupan ke bawah dan terhadap gabung berhingga, serta pembuktian sifat terkecilnya. Pembahasan menggunakan definisi ideal pada kisi berbatas dan tidak mengandaikan sifat tambahan yang tidak disebutkan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15B; Pemakai: B33-15D, B33-15E; Keterkaitan: Pada B33-15D (Ideal pada Kisi Berhingga Bersifat Utama), pembaca perlu menggabungkan seluruh unsur I melalui berhingga gabung; bekal dari B33-15C ialah mengambil unsur-unsur ≤ gabung berhingga dari pembangun. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Ideal pada Kisi Berhingga Bersifat Utama</h3></summary>
  <p><strong>Catatan:</strong> Sifat berhingga digunakan untuk memastikan bahwa gabung seluruh unsur I merupakan gabung berhingga yang tetap berada di I. Tanpa syarat berhingga, langkah ini tidak otomatis berlaku; karena itu, kesimpulan bahwa setiap ideal merupakan ideal utama tidak boleh diperluas ke kisi tak berhingga tanpa pembuktian tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa ideal tak kosong yang berhingga merupakan ideal utama dengan menggabungkan seluruh unsurnya untuk memperoleh s∈I dan I=↓s.</p>

  <h4>Poin bahasan</h4>
  <p>Menggabungkan seluruh unsur ideal I yang berhingga. • Membuktikan bahwa hasil gabung s berada di I. • Menunjukkan bahwa I=↓s.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal utama yang dibangkitkan oleh s dinotasikan dengan ↓s dan didefinisikan sebagai ↓s={x:x≤s}. Ideal berhingga yang dibahas di sini adalah ideal tak kosong dengan banyak unsur berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan seluruh unsur I dan sebut hasilnya s. Karena I tak kosong, berhingga, dan tertutup terhadap gabung berhingga, s∈I. 2. Setiap unsur I berada di bawah s, sehingga I⊆↓s. 3. Karena s∈I dan I tertutup ke bawah, setiap unsur yang berada di bawah s juga berada di I. Jadi, ↓s⊆I dan akibatnya I=↓s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, ideal I={0,a} memuat semua unsur di bawah anggotanya dan tertutup terhadap gabung berhingga. Gabung semua unsur I adalah a, sehingga I=↓a={x:x≤a}. Secara umum, ideal tak kosong dalam kisi berhingga memiliki gabung semua anggotanya dan menjadi ideal utama. Latihan: Tuliskan ideal utama ↓1. Kunci: {0,a,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada ideal tak kosong berhingga, gabung seluruh anggotanya, dan kesimpulan bahwa ideal tersebut berbentuk I=↓s. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15C; Pemakai: B33-15E; Keterkaitan: Pada B33-15E (Operasi pada Kisi Ideal), pembaca perlu irisan sembarang keluarga ideal selalu memuat 0 pada L berbatas; bekal dari B33-15D ialah menggabungkan seluruh unsur I melalui berhingga gabung. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Operasi pada Kisi Ideal</h3></summary>
  <p><strong>Catatan:</strong> Dalam contoh rantai 0&lt;a&lt;b, kedua ideal saling terinklusi, sehingga gabungan biasanya sama dengan ideal yang lebih besar, yaitu ↓b. Keadaan ini tidak menunjukkan bahwa gabungan dua ideal selalu menjadi ideal; jika unsur dari dua ideal berbeda memiliki gabung yang tidak berada dalam gabungan biasa tersebut, ketertutupan terhadap gabung gagal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahwa irisan sembarang ideal pada kisi berbatas L tetap memuat 0, sedangkan batas atas terkecil keluarga ideal diperoleh dari ideal yang dibangkitkan oleh gabungan keluarga tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa irisan sembarang ideal pada kisi berbatas L memuat 0 dan tetap merupakan ideal. • Menentukan batas atas terkecil keluarga ideal sebagai ideal yang dibangkitkan oleh gabungannya. • Membedakan gabungan himpunan dari operasi gabung dalam kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal pada kisi berbatas L adalah himpunan tak kosong yang tertutup ke bawah dan terhadap gabung berhingga. Irisan ideal-ideal tetap tertutup ke bawah dan terhadap gabung berhingga; karena setiap ideal memuat 0, irisannya juga memuat 0. Batas atas terkecil keluarga ideal diperoleh dengan membangkitkan ideal dari gabungan keluarga tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk irisan ideal-ideal, periksa bahwa 0 berada dalam setiap ideal. Setiap unsur yang berada di bawah unsur irisan tetap berada di setiap ideal, dan gabung berhingga unsur irisan juga berada di setiap ideal. Maka, irisannya merupakan ideal. 2. Untuk batas atas terkecil suatu keluarga ideal, ambil ideal yang dibangkitkan oleh gabungan semua ideal dalam keluarga tersebut. 3. Jangan menyamakan gabungan himpunan biasa dengan operasi gabung kisi. Gabungan biasa ideal-ideal dapat gagal tertutup terhadap gabung dua unsur yang berasal dari ideal yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai 0&lt;a&lt;b, ideal utama ↓a={0,a} dan ↓b={0,a,b}. Gabung keduanya adalah ↓b, sehingga gabungan dua ideal utama ini sudah menjadi ideal. Secara umum, irisan ideal tetap merupakan ideal, sedangkan gabungan ideal belum tentu tertutup terhadap gabung silang. Latihan: Tentukan ↓a∪↓b. Kunci: {0,a,b}=↓b.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup irisan ideal pada kisi berbatas L, ideal yang dibangkitkan oleh gabungan keluarga ideal sebagai batas atas terkecil, dan perbedaan antara gabungan himpunan dengan operasi gabung. Contoh pada rantai 0&lt;a&lt;b hanya menunjukkan hasil untuk ideal-ideal yang disebutkan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-15A, B33-15B, B33-15C, B33-15D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-15E tentang irisan sembarang keluarga ideal selalu memuat 0 pada L berbatas, subbab berikut B33-16A (Gabung-Prima Mengimplikasikan Gabung-Tak-Teruraikan) mengerjakan memakai j=a∨b; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Unsur Gabung-Tak-Teruraikan dan Gabung-Prima</h2></summary>
  <p><strong>Catatan:</strong> Kasus distributif berhingga menghubungkan dua pengertian yang pada kisi umum berbeda. Definisi Bab: j ≠ 0 disebut gabung-tak-teruraikan (join-irreducible) bila j = a ∨ b ⇒ j = a atau j = b; j disebut gabung-prima (join-prime) bila j ≤ a ∨ b ⇒ j ≤ a atau j ≤ b. Batas Bab: kisi L berhingga bersifat berbatas; pembuktian atom Boolean tetap berada di Buku 32.</p>

  <details>
  <summary><h3>A. Gabung-Prima Mengimplikasikan Gabung-Tak-Teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Dalam pembuktian ini, sifat gabung-prima diterapkan pada ketaksamaan j≤a∨b, bukan pada kesamaan tersebut secara langsung. Kesimpulan j=a atau j=b baru diperoleh setelah memanfaatkan a≤j dan b≤j; arah ketaksamaan ini penting untuk menghindari kesimpulan yang tidak beralasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa unsur gabung-prima j≠0 merupakan unsur gabung-tak-teruraikan dengan menerapkan sifat keprimaan pada j=a∨b.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan j=a∨b sebagai masukan pada sifat gabung-prima. • Menyimpulkan bahwa j≤a atau j≤b. • Menggabungkan hasil tersebut dengan a,b≤j untuk memperoleh kesamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur j≠0 disebut gabung-tak-teruraikan jika j=a∨b mengharuskan j=a atau j=b. Unsur j disebut gabung-prima jika j≤a∨b mengharuskan j≤a atau j≤b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Andaikan j=a∨b. Karena j gabung-prima dan j≤a∨b, diperoleh j≤a atau j≤b. 2. Dari j=a∨b, berlaku a≤j dan b≤j. Jika j≤a, maka a=j; jika j≤b, maka b=j. 3. Dengan demikian, j=a atau j=b, sehingga j gabung-tak-teruraikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2}), j={1} adalah gabung-prima. Jika {1}⊆A∪B, maka 1 berada di A atau B; akibatnya {1}⊆A atau {1}⊆B. Jika j=A∨B, maka j≤A atau j≤B; karena A,B≤j, diperoleh j=A atau j=B. Jadi, j gabung-tak-teruraikan. Latihan: Apakah {1,2} gabung-tak-teruraikan? Kunci: Tidak, sebab {1,2}={1}∪{2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membuktikan implikasi dari gabung-prima ke gabung-tak-teruraikan dengan menggunakan j=a∨b, sifat keprimaan, dan hubungan a,b≤j. Implikasi sebaliknya tidak dinyatakan tanpa hipotesis tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-16B, B33-16C, B33-16D, B33-16E; Keterkaitan: Pada B33-16B (Kriteria Penutup pada Kisi Berhingga), pembaca perlu membuktikan bahwa jika j punya penutup bawah tunggal c, maka setiap x kurang dari j memenuhi x ≤ c; bekal dari B33-16A ialah memakai j=a∨b. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Kriteria Penutup pada Kisi Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Kefinitan digunakan dalam arah sebaliknya agar gabung seluruh unsur yang lebih kecil dari j benar-benar merupakan gabung berhingga. Selain itu, pengertian gabung-tak-teruraikan di sini mengecualikan unsur terkecil; konvensi tersebut menjelaskan kunci bahwa 0 tidak gabung-tak-teruraikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan kriteria relasi penutup pada kisi berhingga untuk menghubungkan satu relasi penutup bawah dengan sifat gabung-tak-teruraikan.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa jika j memiliki satu relasi penutup bawah c, setiap x&lt;j memenuhi x≤c. • Menunjukkan bahwa j tidak dapat menjadi gabung dua unsur yang keduanya lebih kecil dari j. • Membuktikan arah sebaliknya dengan menggabungkan seluruh unsur yang lebih kecil dari j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur c merupakan relasi penutup bawah j jika c&lt;j dan tidak ada unsur di antara c dan j. Dalam kisi berhingga, kriteria yang dibahas menghubungkan unsur j yang memiliki tepat satu relasi penutup bawah dengan sifat gabung-tak-teruraikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan j memiliki satu relasi penutup bawah c. Setiap x&lt;j berada di bawah suatu unsur maksimal yang lebih kecil dari j. Unsur maksimal tersebut merupakan relasi penutup bawah j, sehingga harus sama dengan c. Akibatnya, x≤c. 2. Jika a,b&lt;j, maka a≤c dan b≤c. Jadi, a∨b≤c&lt;j, sehingga j tidak dapat ditulis sebagai gabung dua unsur yang keduanya lebih kecil dari j. 3. Untuk arah sebaliknya, andaikan j gabung-tak-teruraikan. Gabungkan seluruh unsur yang lebih kecil dari j; jumlahnya berhingga. Hasilnya harus tetap lebih kecil dari j, sebab jika hasilnya j, ketakteruraian akan memaksa salah satu unsur yang lebih kecil itu sama dengan j. Hasil gabung tersebut menjadi unsur terbesar di bawah j dan merupakan satu-satunya relasi penutup bawah j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, unsur a memiliki satu relasi penutup bawah, yaitu 0, dan unsur 1 memiliki satu relasi penutup bawah, yaitu a. Keduanya gabung-tak-teruraikan: setiap unsur yang lebih kecil dari a berada di bawah 0, sedangkan setiap unsur yang lebih kecil dari 1 berada di bawah a. Latihan: Apakah unsur terkecil 0 gabung-tak-teruraikan menurut konvensi yang mengecualikan unsur terkecil? Kunci: Tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada kisi berhingga dan hubungan antara memiliki satu relasi penutup bawah, perilaku unsur-unsur yang lebih kecil, serta sifat gabung-tak-teruraikan. Penggunaan kriteria pada urutan atau kisi lain mengharuskan pemeriksaan ulang terhadap definisi dan keberadaan batas yang diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-01D, B33-16A; Pemakai: B33-16C, B33-16E; Keterkaitan: Pada B33-16C (Dekomposisi Unsur pada Kisi Berhingga), pembaca perlu memakai induksi pada interval bawah berhingga; bekal dari B33-16B ialah pembuktian bahwa jika j punya penutup bawah tunggal c, maka setiap x kurang dari j memenuhi x ≤ c. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Dekomposisi Unsur pada Kisi Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Langkah induksi memerlukan a dan b benar-benar lebih kecil dari x agar ukuran interval bawah berkurang dan proses berakhir. Untuk x=0, penguraian menggunakan gabung kosong; untuk unsur gabung-tak-teruraikan, penguraian cukup dengan satu suku. Pembuktian ini tidak memerlukan distributivitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan setiap unsur kisi berhingga menjadi gabung berhingga unsur-unsur gabung-tak-teruraikan dengan menggunakan induksi pada interval bawah.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan induksi pada interval bawah yang berhingga. • Jika x bukan 0 dan bukan gabung-tak-teruraikan, menguraikannya sebagai x=a∨b dengan a,b&lt;x. • Memastikan proses induksi berakhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kisi berhingga, penguraian unsur menjadi gabung unsur-unsur gabung-tak-teruraikan dapat dibuktikan dengan induksi pada banyaknya unsur dalam interval bawah. Unsur 0 dinyatakan sebagai gabung atas himpunan kosong, sedangkan unsur gabung-tak-teruraikan dapat dinyatakan sebagai gabung dengan satu suku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika x=0, gunakan gabung atas himpunan kosong. Jika x gabung-tak-teruraikan, x sendiri merupakan penguraian dengan satu suku. 2. Jika x bukan 0 dan bukan gabung-tak-teruraikan, terdapat a,b&lt;x sehingga x=a∨b. 3. Terapkan induksi pada a dan b. Karena keduanya lebih kecil dari x dan interval bawahnya berhingga, proses penguraian berakhir dan menghasilkan gabung berhingga unsur-unsur gabung-tak-teruraikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), unsur {1,2,3} dapat diuraikan sebagai {1}∨{2}∨{3}. Setiap himpunan satu unsur merupakan gabung-tak-teruraikan karena tidak dapat ditulis sebagai gabung dua himpunan bagian yang keduanya lebih kecil darinya. Untuk kisi berhingga, unsur yang bukan gabung-tak-teruraikan dapat diuraikan menjadi gabung dua unsur yang lebih kecil; proses berakhir karena interval bawah berhingga. Latihan: Uraikan {1,3}. Kunci: {1}∨{3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penguraian unsur pada kisi berhingga melalui induksi pada interval bawah, kasus dasar x=0 dan x gabung-tak-teruraikan, serta pemecahan x=a∨b dengan a,b&lt;x. Kesimpulan ini menggunakan kefinitan interval bawah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16B; Pemakai: B33-16D, B33-16E; Keterkaitan: Pada B33-16D (Kisi Distributif Memberikan Gabung-Prima), pembaca perlu j≤a∨b⇒j=(j∧a)∨(j∧b); bekal dari B33-16C ialah memakai induksi pada interval bawah berhingga. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Kisi Distributif Memberikan Gabung-Prima</h3></summary>
  <p><strong>Catatan:</strong> Distributivitas diperlukan untuk mengubah j∧(a∨b) menjadi (j∧a)∨(j∧b); tanpa langkah ini, sifat gabung-tak-teruraikan tidak dapat langsung diterapkan pada kedua suku tersebut. Pada latihan, {p,q} gagal menjadi gabung-prima karena gabung A dan B sama dengan {p,q}, tetapi unsur itu tidak berada di bawah A maupun B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa unsur gabung-tak-teruraikan dalam kisi distributif merupakan unsur gabung-prima dengan menunjukkan secara jelas peran distributivitas.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan j≤a∨b⇒j=(j∧a)∨(j∧b) dengan distributivitas. • Menggunakan sifat gabung-tak-teruraikan untuk memaksa salah satu suku sama dengan j. • Menyimpulkan bahwa j≤a atau j≤b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur j yang gabung-tak-teruraikan memenuhi syarat bahwa j=u∨v mengharuskan j=u atau j=v. Unsur j gabung-prima jika j≤a∨b mengharuskan j≤a atau j≤b. Kisi yang dibahas bersifat distributif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Andaikan j≤a∨b. Karena kisi distributif, j=j∧(a∨b)=(j∧a)∨(j∧b). 2. Karena j gabung-tak-teruraikan, dari kesamaan tersebut diperoleh j=j∧a atau j=j∧b. 3. Jika j=j∧a, maka j≤a. Jika j=j∧b, maka j≤b. Jadi, j gabung-prima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kisi distributif P({p,q}), j={p} adalah gabung-tak-teruraikan. Jika j⊆A∪B, maka j=j∩(A∪B)=(j∩A)∪(j∩B). Karena j gabung-tak-teruraikan, j=j∩A atau j=j∩B; jadi j⊆A atau j⊆B. Latihan: Apakah {p,q} gabung-prima? Kunci: Tidak; ambil A={p} dan B={q}. Gabung A∪B={p,q}, tetapi {p,q} tidak merupakan himpunan bagian A maupun B.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membuktikan bahwa gabung-tak-teruraikan mengakibatkan gabung-prima dalam kisi distributif. Langkah utamanya adalah identitas j=(j∧a)∨(j∧b), yang berasal dari distributivitas, kemudian penerapan sifat gabung-tak-teruraikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16C; Pemakai: B33-16E; Keterkaitan: Pada B33-16E (Contoh Tandingan pada M₃), pembaca perlu membuktikan atom a bersifat gabung-tak-teruraikan di M₃; bekal dari B33-16D ialah j≤a∨b⇒j=(j∧a)∨(j∧b). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Contoh Tandingan pada M₃</h3></summary>
  <p><strong>Catatan:</strong> Contoh M₃ ini menjadi saksi bahwa gabung-tak-teruraikan tidak selalu gabung-prima; sifat atom saja tidak membenarkan kesimpulan bahwa a gabung-prima. Untuk memperluas kesimpulan tersebut ke struktur lain, diperlukan pembuktian tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa atom a tidak dapat dinyatakan sebagai gabungan dua unsur yang lebih kecil di M₃, serta menunjukkan bahwa a ≤ b ∨ c = 1 meskipun a ≰ b dan a ≰ c.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa atom a gabung-tak-teruraikan di M₃. • Menunjukkan bahwa a ≤ b ∨ c = 1, tetapi a ≰ b dan a ≰ c. • Menyimpulkan bahwa unsur gabung-tak-teruraikan tidak selalu gabung-prima.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam unit Tandingan di M₃, dibahas pembuktian bahwa atom a gabung-tak-teruraikan. Notasi setempat menyatakan bahwa M₃ memiliki atom-atom berbeda a, b, dan c. Unsur disebut gabung-tak-teruraikan jika, setiap kali unsur itu merupakan gabungan dua unsur, unsur tersebut sama dengan salah satu dari kedua unsur itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Karena a adalah atom, unsur-unsur yang lebih kecil darinya hanya 0. Jadi, jika a merupakan gabungan dua unsur, paling tidak salah satu unsur itu harus sama dengan a; dengan demikian, a gabung-tak-teruraikan. 2. Di M₃, b ∨ c = 1 sehingga a ≤ b ∨ c = 1. Namun, atom-atom yang berbeda saling tidak sebanding, sehingga a ≰ b dan a ≰ c. Karena itu, a bukan gabung-prima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam M₃, atom a gabung-tak-teruraikan karena unsur-unsur yang berada di bawahnya hanya 0 dan a. Namun, a ≤ b ∨ c = 1, sedangkan a ≰ b dan a ≰ c karena ketiga atom itu saling tidak sebanding. Jadi, a bukan gabung-prima. Latihan: Apakah setiap unsur gabung-prima selalu gabung-tak-teruraikan? Kunci: Ya, pada setiap kisi; implikasinya dibuktikan dari definisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas pembuktian bahwa atom a gabung-tak-teruraikan di M₃, penggunaan a ≤ b ∨ c = 1 dengan a ≰ b dan a ≰ c, serta kesimpulan bahwa gabung-tak-teruraikan tidak selalu gabung-prima. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-16A, B33-16B, B33-16C, B33-16D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-16E tentang membuktikan atom a bersifat gabung-tak-teruraikan di M₃, subbab berikut B33-17A (Pemetaan ke Himpunan Bawah) mengerjakan tetapkan Φ(x)={j∈J:j≤x}; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Representasi Kisi Distributif Berhingga oleh Himpunan Bawah</h2></summary>
  <p><strong>Catatan:</strong> Himpunan bawah pada poset unsur gabung-tak-teruraikan berbeda dari ideal pada kisi asal. Definisi Bab: J = J(L) adalah poset unsur gabung-tak-teruraikan, sedangkan O(J) adalah himpunan semua himpunan bawah dari J dengan temu ∩ dan gabung ∪ untuk kisi distributif berhingga L. Batas Bab: bagian ini merupakan bukti lokal Teorema Representasi Birkhoff berhingga, bukan klasifikasi Boolean Buku 32 ataupun representasi takhingga.</p>

  <details>
  <summary><h3>A. Pemetaan ke Himpunan Bawah</h3></summary>
  <p><strong>Catatan:</strong> Rumus x = ∨Φ(x) di sini bergantung pada hipotesis bahwa L merupakan kisi distributif berhingga. Jangan menerapkan langkah pembuktian ke struktur lain sebelum memastikan bahwa penguraian tersebut berlaku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun penyisipan kisi distributif berhingga ke dalam kisi himpunan bawah dari unsur-unsur gabung-tak-teruraikan dan membuktikan bahwa pemetaan tersebut injektif.</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan Φ(x) = {j ∈ J : j ≤ x}. • Membuktikan bahwa Φ(x) merupakan himpunan bawah di J. • Menggunakan penguraian x untuk membuktikan ke-injektif-an.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kisi distributif berhingga L, J(L) adalah poset yang terdiri atas unsur-unsur gabung-tak-teruraikan L. O(J) adalah himpunan semua himpunan bawah J, dengan irisan sebagai temu dan gabungan sebagai gabung. Pemetaan yang digunakan ialah Φ(x) = {j ∈ J : j ≤ x}, dengan J = J(L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika i, j ∈ J dan i ≤ j ≤ x, maka i ≤ x sehingga i ∈ Φ(x). Jadi, Φ(x) merupakan himpunan bawah di J. 2. Dalam kisi distributif berhingga, x = ∨Φ(x). Jika Φ(x) = Φ(y), maka x = ∨Φ(x) = ∨Φ(y) = y. Karena itu, Φ injektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃ = {0 &lt; a &lt; 1}, unsur-unsur gabung-tak-teruraikan adalah J = {a, 1}, dengan urutan a &lt; 1. Pemetaan Φ(x) = {j ∈ J : j ≤ x} menghasilkan Φ(0) = ∅, Φ(a) = {a}, dan Φ(1) = {a, 1}; ketiganya merupakan himpunan bawah di J. Latihan: Tentukan Φ(a). Kunci: {a}.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas penetapan Φ(x) = {j ∈ J : j ≤ x}, pembuktian bahwa Φ(x) merupakan himpunan bawah di J, dan penggunaan penguraian x = ∨Φ(x) untuk membuktikan ke-injektif-an. Contoh yang diberikan menunjukkan kasus tertentu, sedangkan klaim umum memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-17B, B33-17C, B33-17D, B33-17E; Keterkaitan: Pada B33-17B (Pelestarian Temu dan Gabung), pembaca perlu kriteria temu secara langsung; bekal dari B33-17A ialah tetapkan Φ(x)={j∈J:j≤x}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>B. Pelestarian Temu dan Gabung</h3></summary>
  <p><strong>Catatan:</strong> Kriteria temu mengikuti langsung dari definisi Φ, sedangkan pelestarian gabung memerlukan sifat gabung-prima. Karena itu, contoh M₃, tempat gabung-prima dapat gagal, mengingatkan bahwa pelestarian gabung tidak boleh disimpulkan hanya dari pelestarian temu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pemetaan dari unsur-unsur gabung-tak-teruraikan melestarikan temu dan gabung dengan membedakan peran kriteria temu dan sifat gabung-prima.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan kriteria pelestarian temu secara langsung. • Menggunakan sifat gabung-prima untuk membuktikan pelestarian gabung. • Menyimpulkan bahwa pemetaan tersebut merupakan homomorfisme kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pemetaan Φ(x) = {j ∈ J : j ≤ x}, pelestarian temu berarti Φ(x ∧ y) = Φ(x) ∩ Φ(y), sedangkan pelestarian gabung berarti Φ(x ∨ y) sama dengan gabungan Φ(x) dan Φ(y) dalam kisi himpunan bawah. Dalam kisi distributif berhingga, unsur gabung-tak-teruraikan juga gabung-prima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk setiap j ∈ J, berlaku j ≤ x ∧ y jika dan hanya jika j ≤ x dan j ≤ y. Oleh karena itu, Φ(x ∧ y) = Φ(x) ∩ Φ(y). 2. Karena unsur gabung-tak-teruraikan dalam kisi distributif berhingga bersifat gabung-prima, j ≤ x ∨ y jika dan hanya jika j ≤ x atau j ≤ y. Jadi, Φ(x ∨ y) merupakan himpunan bawah yang dibangkitkan oleh Φ(x) ∪ Φ(y), sehingga Φ melestarikan gabung. Dengan demikian, Φ melestarikan temu dan gabung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₄ = {0 &lt; a &lt; b &lt; 1}, J = {a, b, 1}. Untuk x = a dan y = b, diperoleh Φ(x) = {a} dan Φ(y) = {a, b}. Maka Φ(x ∧ y) = {a} = Φ(x) ∩ Φ(y), sedangkan Φ(x ∨ y) = {a, b}, yaitu himpunan bawah yang dibangkitkan oleh Φ(x) ∪ Φ(y). Latihan: Hitung Φ(a ∨ 1). Kunci: {a, b, 1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas kriteria langsung untuk pelestarian temu, penggunaan sifat gabung-prima untuk pelestarian gabung, dan kesimpulan bahwa Φ melestarikan kedua operasi tersebut. Sifat distributif digunakan sebagai hipotesis untuk memperoleh sifat gabung-prima; sifat lain hanya digunakan jika dinyatakan secara eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A; Pemakai: B33-17C, B33-17D, B33-17E; Keterkaitan: Pada B33-17C (Kesurjektifan ke Kisi Himpunan Bawah), pembaca perlu untuk D himpunan bawah ambil x=∨D; bekal dari B33-17B ialah kriteria temu secara langsung. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>C. Kesurjektifan ke Kisi Himpunan Bawah</h3></summary>
  <p><strong>Catatan:</strong> Pada kasus D = ∅, argumen untuk memilih d ∈ D tidak dapat digunakan karena tidak ada unsur dalam D. Kasus ini harus ditangani terpisah dengan menetapkan x = 0 dan memeriksa bahwa Φ(0) = ∅.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesurjektifan pemetaan ke himpunan bawah dengan mengambil x = ∨D untuk suatu himpunan bawah D dan menggunakan sifat gabung-prima berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk himpunan bawah D, tetapkan x = ∨D. • Gunakan sifat gabung-prima berhingga untuk menunjukkan bahwa setiap j ≤ x memenuhi j ≤ d untuk suatu d ∈ D. • Gunakan sifat tertutup ke bawah untuk menyimpulkan bahwa j ∈ D.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan L kisi distributif berhingga, J = J(L), dan D merupakan himpunan bawah di J. Pemetaan yang dibahas ialah Φ(x) = {j ∈ J : j ≤ x}. Untuk membuktikan kesurjektifannya, ditetapkan x = ∨D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setiap d ∈ D memenuhi d ≤ ∨D = x, sehingga D ⊆ Φ(x). 2. Jika j ∈ J dan j ≤ x = ∨D, sifat gabung-prima berhingga memberikan suatu d ∈ D dengan j ≤ d. Karena D tertutup ke bawah, j ∈ D. Jadi, Φ(x) = D. 3. Jika D = ∅, tetapkan x = ∨∅ = 0. Tidak ada unsur gabung-tak-teruraikan di bawah 0, sehingga Φ(0) = ∅. Dengan demikian, setiap himpunan bawah merupakan citra suatu unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada J(C₄) = {a, b, 1} dengan a &lt; b &lt; 1, D = {a, b} merupakan himpunan bawah. Gabungan D di C₄ adalah b, dan Φ(b) = {a, b} = D. Ini menunjukkan cara memperoleh himpunan bawah tersebut sebagai citra suatu unsur. Latihan: Unsur mana yang citranya {a}? Kunci: a.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas pembuktian kesurjektifan melalui pilihan x = ∨D, penggunaan sifat gabung-prima berhingga, dan penerapan sifat tertutup ke bawah. Kesimpulan tersebut berlaku dengan hipotesis serta operasi yang dinyatakan di sini; penerapannya pada struktur lain memerlukan pemeriksaan tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B; Pemakai: B33-17D, B33-17E; Keterkaitan: Pada B33-17D (Isomorfisme dan Contoh Ukuran), pembaca perlu menggabungkan pemetaan dan inversnya; bekal dari B33-17C ialah untuk D himpunan bawah ambil x=∨D. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>D. Isomorfisme dan Contoh Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Pada contoh ini terdapat tiga himpunan bawah karena J merupakan rantai dua unsur, bukan anti-rantai. Karena itu, jangan menyimpulkan bahwa jumlah himpunan bawah selalu sama dengan banyaknya seluruh himpunan bagian, yang pada umumnya berjumlah pangkat dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung representasi pada contoh berhingga serta membedakan banyaknya himpunan bawah dari banyaknya seluruh himpunan bagian.</p>

  <h4>Poin bahasan</h4>
  <p>Menyatukan kedua pemetaan yang saling invers. • Menghitung tiga himpunan bawah pada rantai dua unsur J(C₃). • Merekonstruksi rantai C₃ dari himpunan-himpunan bawahnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada L = C₃ = {0 &lt; a &lt; 1}, himpunan unsur gabung-tak-teruraikan adalah J = {a, 1}, yang membentuk rantai dua unsur. Himpunan bawah J adalah ∅, {a}, dan {a, 1}. Pemetaan dari himpunan bawah ke L diberikan oleh D ↦ ∨D, dengan ∨∅ = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan J = {a, 1}; himpunan bawahnya ialah ∅, {a}, dan {a, 1}. 2. Pemetaan D ↦ ∨D mengirim ketiga himpunan tersebut berturut-turut ke 0, a, dan 1. 3. Bersama pemetaan Φ, pemetaan ini menghasilkan dua pemetaan yang saling invers. Jadi, jumlah himpunan bawah sama dengan banyaknya unsur C₃, yaitu tiga, bukan selalu pangkat dua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C₃, himpunan bawah pada J = {a &lt; 1} adalah ∅, {a}, dan {a, 1}. Pemetaan balik D ↦ ∨D, dengan ∨∅ = 0, mengirim ketiganya ke 0, a, dan 1. Jadi, kedua pemetaan saling invers dan jumlah himpunan bawah sama dengan jumlah unsur C₃, yaitu tiga. Latihan: Apa citra balik dari {a, 1}? Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas penyatuan dua pemetaan yang saling invers, penghitungan tiga himpunan bawah pada rantai dua unsur J(C₃), dan rekonstruksi C₃. Kesimpulan tersebut berlaku untuk objek dan hipotesis yang dinyatakan; penerapan pada kisi lain memerlukan pemeriksaan syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B, B33-17C; Pemakai: B33-17E; Keterkaitan: Pada B33-17E (Kisi Boolean sebagai Kasus Khusus), pembaca perlu jika J antirantai maka setiap himpunan bagiannya adalah himpunan bawah; bekal dari B33-17D ialah menggabungkan pemetaan dan inversnya. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Kisi Boolean sebagai Kasus Khusus</h3></summary>
  <p><strong>Catatan:</strong> Kesamaan O(J) = P(J) berlaku karena J merupakan anti-rantai. Pada poset yang memiliki dua unsur berbeda yang terurut, tidak semua himpunan bagian menjadi himpunan bawah, sebagaimana ditunjukkan oleh {q} pada rantai p &lt; q.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kasus Boolean dalam representasi kisi distributif berhingga ketika poset unsur gabung-tak-teruraikan merupakan anti-rantai.</p>

  <h4>Poin bahasan</h4>
  <p>Jika J merupakan anti-rantai, setiap himpunan bagian J merupakan himpunan bawah. • Menyimpulkan bahwa O(J) = P(J). • Merujuk ekuivalensi Boolean (Buku 32) untuk kesimpulan tentang keberadaan komplemen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Poset J disebut anti-rantai jika tidak ada dua unsur berbeda di dalamnya yang saling terurut. O(J) menyatakan himpunan semua himpunan bawah J, sedangkan P(J) menyatakan himpunan kuasa J. Jika J merupakan anti-rantai, setiap himpunan bagiannya merupakan himpunan bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Karena J merupakan anti-rantai, tidak ada syarat tambahan untuk menutup suatu himpunan bagian ke bawah. Jadi, O(J) = P(J). 2. Representasi kisi distributif berhingga mengidentifikasi L dengan himpunan kuasa tersebut. Kesetaraan antara sifat Boolean dan keberadaan komplemen mengikuti ekuivalensi Boolean (Buku 32); penggolongan umum tidak diulang di sini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika J = {p, q} merupakan anti-rantai, setiap himpunan bagian J merupakan himpunan bawah. Jadi, O(J) memiliki empat unsur: ∅, {p}, {q}, dan {p, q}. Jika J merupakan rantai p &lt; q, {q} bukan himpunan bawah karena tidak memuat p, sehingga hanya ada tiga himpunan bawah. Latihan: Apakah {p, q} merupakan himpunan bawah pada kedua poset? Kunci: Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas kasus ketika J merupakan anti-rantai, kesamaan O(J) = P(J), dan rujukan ke ekuivalensi Boolean (Buku 32) untuk kesimpulan tentang komplemen. Unit ini tidak mengasumsikan sifat tambahan di luar definisi dan kondisi yang telah dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12E, B33-17A, B33-17B, B33-17C, B33-17D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-17E tentang jika J antirantai maka setiap himpunan bagiannya adalah himpunan bawah, subbab berikut B33-18A (Kisi Berhingga Bersifat Lengkap) mengerjakan gabung himpunan bagian berhingga ditentukan melalui sifat asosiatif; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Kisi Lengkap dan Batas Sembarang</h2></summary>
  <p><strong>Catatan:</strong> Kisi lengkap mensyaratkan keberadaan batas untuk semua himpunan bagian, bukan sekadar berbatas. Definisi Bab: L lengkap bila sup S dan inf S ada untuk setiap S ⊆ L, termasuk himpunan kosong. Batas Bab: hanya membahas urutan pada himpunan biasa, tanpa pembahasan ordinal atau kardinal.</p>

  <details>
  <summary><h3>A. Kisi Berhingga Bersifat Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Dalam konvensi supremum dan infimum, sup∅ adalah unsur terkecil dan inf∅ adalah unsur terbesar. Langkah tersebut bergantung pada keberadaan kedua unsur itu, yang dijamin untuk kisi berhingga tak kosong, tetapi tidak boleh diasumsikan otomatis pada struktur lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bahwa gabungan himpunan bagian berhingga ditentukan oleh asosiativitas, gabungan kosong adalah unsur terkecil, dan prinsip dual memberikan semua infimum pada kisi berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Gabungan himpunan bagian berhingga yang tidak kosong ditentukan oleh asosiativitas. • Gabungan kosong adalah unsur terkecil kisi berhingga. • Prinsip dual memberikan semua infimum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi lengkap menyediakan supremum dan infimum bagi setiap S ⊆ L, termasuk himpunan kosong. Untuk kisi berhingga tak kosong L, asosiativitas operasi gabung dan temu memungkinkan penentuan gabungan dan irisan setiap himpunan bagian berhingga yang tidak kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan asosiativitas operasi biner untuk menentukan gabungan dan irisan setiap himpunan bagian berhingga yang tidak kosong. 2. Gabungan seluruh unsur L merupakan unsur terbesar, sedangkan irisan seluruh unsur L merupakan unsur terkecil. Karena L berhingga, keduanya ada. 3. Unsur terkecil menjadi gabungan himpunan kosong, sedangkan unsur terbesar menjadi irisan himpunan kosong. Dengan demikian, setiap himpunan bagian L memiliki supremum dan infimum, sehingga L lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi berhingga C₄ = {0 &lt; a &lt; b &lt; 1}, setiap himpunan bagian mempunyai supremum dan infimum. Misalnya, sup{0, a, b} = b dan inf{a, b, 1} = a; untuk himpunan kosong, sup∅ = 0 dan inf∅ = 1. Karena himpunan pembawanya berhingga, setiap himpunan bagian dapat direduksi menjadi gabungan atau irisan berhingga. Latihan: Tentukan sup{a, 1} dan inf{0, b}. Kunci: 1 dan 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membahas penentuan gabungan dan irisan himpunan bagian berhingga dengan asosiativitas, gabungan kosong sebagai unsur terkecil, serta prinsip dual untuk infimum. Argumen ini berlaku untuk kisi berhingga; generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-18B, B33-18C, B33-18D, B33-18E; Keterkaitan: Pada B33-18B (Himpunan Kuasa Bersifat Lengkap), pembaca perlu gabungan keluarga sembarang sebagai batas atas terkecil; bekal dari B33-18A ialah gabung himpunan bagian berhingga ditentukan melalui sifat asosiatif. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Himpunan Kuasa Bersifat Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Nilai irisan keluarga kosong bergantung pada himpunan semesta yang sedang digunakan: di P(X), nilainya adalah X. Karena itu, saat membandingkan dua kisi himpunan bagian, nyatakan himpunan semestanya agar batas atas dan batas bawah yang dimaksud tidak rancu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan inklusi untuk membuktikan bahwa gabungan sembarang keluarga himpunan merupakan batas atas terkecil dan irisannya merupakan batas bawah terbesar, termasuk untuk keluarga kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Gabungan sembarang keluarga merupakan batas atas terkecil. • Irisan sembarang keluarga merupakan batas bawah terbesar. • Irisan keluarga kosong adalah himpunan semesta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan X, P(X) adalah kisi himpunan-himpunan bagian X yang diurutkan berdasarkan inklusi. Untuk setiap keluarga (Aᵢ), gabungannya adalah batas atas terkecil dan irisannya adalah batas bawah terbesar dalam urutan inklusi. Gabungan keluarga kosong adalah ∅, sedangkan irisannya adalah X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setiap anggota Aᵢ termuat dalam ⋃ᵢ Aᵢ, sehingga gabungan tersebut merupakan batas atas keluarga. Jika B juga memuat setiap Aᵢ, maka ⋃ᵢ Aᵢ ⊆ B; jadi, gabungan itu batas atas terkecil. 2. Irisan ⋂ᵢ Aᵢ termuat dalam setiap Aᵢ, sehingga merupakan batas bawah keluarga. Jika B termuat dalam setiap Aᵢ, maka B ⊆ ⋂ᵢ Aᵢ; jadi, irisan itu batas bawah terbesar. 3. Untuk keluarga kosong, gabungan bernilai ∅ dan irisan bernilai X. Dengan demikian, P(X) lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P(U), dengan U = {1, 2, 3}, ambil keluarga F = {{1}, {1, 2}}. Gabungan semua anggota F adalah {1, 2}, yaitu batas atas terkecil; irisannya adalah {1}, yaitu batas bawah terbesar. Untuk keluarga kosong, gabungannya ∅, yaitu unsur terkecil, dan irisannya U, yaitu unsur terbesar. Latihan: Tentukan gabungan dan irisan {{2}, {2, 3}}. Kunci: {2, 3} dan {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit ini membuktikan sifat batas atas terkecil untuk gabungan sembarang keluarga dan sifat batas bawah terbesar untuk irisan sembarang keluarga, serta menetapkan nilai gabungan dan irisan keluarga kosong. Kesimpulan berlaku pada P(X) dengan urutan inklusi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03E, B33-18A; Pemakai: B33-18C, B33-18D, B33-18E; Keterkaitan: Pada B33-18C (Berbatas tetapi Tidak Lengkap), pembaca perlu mengambil Q ∩ [0, 1] dengan S = {q : q² kurang dari 1/2}; bekal dari B33-18B ialah gabungan keluarga sembarang sebagai batas atas terkecil. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Berbatas tetapi Tidak Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Saat menggunakan contoh ini, bedakan supremum di ℝ dari supremum di L: nilai 1/√2 merupakan supremum S di ℝ, tetapi bukan anggota L. Kerapatan ℚ menjelaskan mengapa tidak ada batas atas rasional terkecil, bukan mengapa L memiliki supremum bagi S.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan L = ℚ ∩ [0, 1] dan S = {q ∈ L : q² &lt; 1/2} untuk menunjukkan bahwa kisi berbatas belum tentu lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan L = ℚ ∩ [0, 1] dan S = {q ∈ L : q² &lt; 1/2}. • Menentukan supremum S di ℝ, yaitu 1/√2, yang irasional. • Menunjukkan bahwa S tidak memiliki batas atas rasional terkecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi lengkap adalah kisi yang setiap himpunan bagiannya memiliki supremum dan infimum di dalam kisi tersebut. Pada contoh ini, L = ℚ ∩ [0, 1] adalah kisi berbatas, sedangkan S = {q ∈ L : q² &lt; 1/2} merupakan himpunan bagian L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bahwa S berbatas atas di L; misalnya, 1 merupakan batas atas rasional bagi S. 2. Di dalam ℝ, supremum S adalah 1/√2, yang irasional. 3. Karena 1/√2 tidak termasuk L, S tidak memiliki supremum di L. Selain itu, kerapatan ℚ menunjukkan bahwa setiap batas atas rasional bagi S memiliki batas atas rasional lain yang lebih kecil, sehingga tidak ada batas atas rasional terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = ℚ ∩ [0, 1] adalah kisi berbatas dengan temu berupa minimum dan gabung berupa maksimum. Ambil S = {q ∈ L : q² &lt; 1/2}. Batas-batas atas rasional bagi S mendekati √(1/2), tetapi nilai tersebut irasional. Jadi, S tidak memiliki supremum di L dan L tidak lengkap. Latihan: Apakah setiap himpunan bagian L memiliki infimum? Kunci: Tidak; misalnya T = {q ∈ L : q² > 1/2} memiliki batas bawah rasional (seperti 0), tetapi infimum realnya 1/√2 ∉ L sehingga T tidak memiliki infimum di L.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada kisi L = ℚ ∩ [0, 1], himpunan S = {q ∈ L : q² &lt; 1/2}, supremum realnya yang irasional, dan ketiadaan batas atas rasional terkecil. Sifat distributif, modular, berbatas, atau lengkap hanya digunakan apabila dinyatakan sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B; Pemakai: B33-18D, B33-18E; Keterkaitan: Pada B33-18D (Keberadaan Semua Supremum Memberikan Infimum), pembaca perlu mendefinisikan inf S = sup(Lb(S)); bekal dari B33-18C ialah mengambil Q ∩ [0, 1] dengan S = {q : q² kurang dari 1/2}. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Keberadaan Semua Supremum Memberikan Infimum</h3></summary>
  <p><strong>Catatan:</strong> Dalam pembuktian, pastikan bahwa supremum T memang ada; langkah ini bergantung pada asumsi bahwa setiap himpunan bagian L memiliki supremum. Untuk S = ∅, periksa secara terpisah bahwa Lb(∅) = L dan bahwa L memiliki unsur terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan inf S sebagai supremum himpunan semua batas bawah S serta membuktikan bahwa definisi tersebut memenuhi sifat batas bawah terbesar.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan inf S = sup Lb(S), dengan Lb(S) = {l ∈ L : l ≤ s untuk semua s ∈ S}. • Memeriksa bahwa nilai tersebut merupakan batas bawah dan merupakan yang terbesar. • Menangani himpunan kosong dengan memperhatikan keberadaan unsur terbesar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S ⊆ L, Lb(S) = {l ∈ L : l ≤ s untuk semua s ∈ S} adalah himpunan semua batas bawah S. Jika setiap himpunan bagian L memiliki supremum, infimum S dapat didefinisikan sebagai inf S = sup Lb(S).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan T = Lb(S) = {l ∈ L : l ≤ s untuk semua s ∈ S} dan m = sup T. 2. Untuk setiap s ∈ S, s merupakan batas atas T, sehingga m ≤ s. Jadi, m adalah batas bawah S. 3. Setiap batas bawah S termasuk T, sehingga nilainya ≤ m. Dengan demikian, m adalah batas bawah terbesar dan inf S = m. Untuk S = ∅, T = L sehingga sup T adalah unsur terbesar L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi pembagi D₁₂={1,2,3,4,6,12} dengan urutan membagi, ambil S={4,6}. Batas bawah S adalah Lb(S)={1,2}; supremum Lb(S) adalah 2 karena 1 membagi 2. Jadi inf S=sup Lb(S)=2. Latihan: Untuk T={2,3}, tentukan sup Lb(T). Kunci: Lb(T)={1}, sehingga sup Lb(T)=1 dan inf T=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada definisi inf S = sup Lb(S) dengan Lb(S) = {l ∈ L : l ≤ s untuk semua s ∈ S}, pembuktian bahwa hasilnya merupakan batas bawah terbesar, serta penanganan himpunan kosong. Kesimpulan ini tidak diterapkan pada urutan atau kisi lain tanpa memeriksa definisi, domain, dan keberadaan batas yang diperlukan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B, B33-18C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-18D tentang mendefinisikan inf S = sup(Lb(S)), subbab berikut B33-18E (Kisi Takhingga Tanpa Batas) mengerjakan Z dengan min/maks memiliki semua operasi biner; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Kisi Takhingga Tanpa Batas</h3></summary>
  <p><strong>Catatan:</strong> Contoh {2, 5} menunjukkan bahwa kegagalan kelengkapan tidak berarti setiap himpunan bagian gagal memiliki supremum. Kesimpulan bahwa ℤ tidak lengkap bertumpu pada himpunan bagian ℤ sendiri, yang tidak memiliki batas atas di dalam ℤ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa ℤ dengan operasi minimum dan maksimum merupakan kisi, tetapi bukan kisi lengkap karena ℤ tidak memiliki supremum di dalam ℤ.</p>

  <h4>Poin bahasan</h4>
  <p>Pada ℤ dengan urutan biasa, setiap pasangan memiliki temu minimum dan gabung maksimum. • Himpunan ℤ tidak memiliki supremum di dalam ℤ. • Karena itu, kisi tersebut tidak lengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi adalah himpunan berurutan yang setiap pasangan unsurnya memiliki temu dan gabung. Pada ℤ dengan urutan biasa, temu pasangan m dan n adalah min(m, n), sedangkan gabungnya adalah max(m, n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang m, n ∈ ℤ. Nilai min(m, n) dan max(m, n) selalu merupakan bilangan bulat, sehingga setiap pasangan memiliki temu dan gabung. 2. ℤ tidak memiliki batas atas di dalam ℤ, sehingga supremum seluruh ℤ tidak ada di dalam ℤ. 3. Karena ℤ memiliki himpunan bagian yang tidak mempunyai supremum di dalamnya, kisi ini tidak lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℤ dengan urutan biasa, setiap pasangan memiliki temu min(m, n) dan gabung max(m, n), sehingga ℤ adalah kisi. Namun, ℤ tidak memiliki unsur terbesar dan seluruh ℤ tidak mempunyai supremum di dalam ℤ. Maka, kisi ini tidak lengkap. Latihan: Apakah himpunan bagian {2, 5} memiliki supremum? Kunci: Ya, yaitu 5; kegagalan kelengkapan tampak pada himpunan bagian tertentu, seperti ℤ sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada ℤ dengan urutan biasa, keberadaan operasi biner minimum dan maksimum, serta ketiadaan supremum ℤ di dalam ℤ. Penerapan pada kisi lain memerlukan pemeriksaan terhadap urutan dan operasi yang digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-18A, B33-18B, B33-18C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-18E tentang Z dengan min/maks memiliki semua operasi biner, subbab berikut B33-19A (Uji Tiga Syarat Operator Penutupan) mengerjakan memeriksa sifat monoton, ekstensif, dan idempoten secara terpisah; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 19: Operator Penutupan dan Unsur Tetap</h2></summary>
  <p><strong>Catatan:</strong> Unsur-unsur tertutup membentuk kisi lengkap dengan operasi gabung yang dapat berbeda dari kisi asal. Definisi Bab: c: L → L bersifat monoton, ekstensif (x ≤ c(x)), dan idempoten (c² = c) pada kisi lengkap L. Batas Bab: subposet unsur tertutup belum tentu merupakan subkisi dengan operasi gabung yang diwarisi.</p>

  <details>
  <summary><h3>A. Uji Tiga Syarat Operator Penutupan</h3></summary>
  <p><strong>Catatan:</strong> Pada contoh ekuivalensi, kelas {a, b} dan {c} tidak saling beririsan, sehingga saturasi setiap himpunan diperoleh dengan memasukkan seluruh kelas yang disentuhnya. Untuk membuktikan suatu pemetaan bukan operator penutupan, cukup berikan saksi yang menunjukkan kegagalan salah satu dari tiga syarat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa monotonisitas, sifat ekstensif, dan idempotensi secara terpisah serta memberikan saksi kegagalan pada himpunan kuasa berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa monotonisitas, sifat ekstensif, dan idempotensi secara terpisah. • Memberikan saksi apabila salah satu syarat gagal. • Menggunakan himpunan kuasa berhingga untuk menguji syarat-syarat tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator penutupan pada kisi L adalah pemetaan c: L → L yang monoton, ekstensif, dan idempoten. Monoton berarti x ≤ y mengakibatkan c(x) ≤ c(y); ekstensif berarti x ≤ c(x); idempoten berarti c(c(x)) = c(x). Unsur tetap adalah unsur x yang memenuhi c(x) = x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk menguji monotonisitas, periksa apakah x ≤ y selalu mengakibatkan c(x) ≤ c(y). Untuk menguji sifat ekstensif, periksa apakah x ≤ c(x) bagi setiap x. 2. Untuk menguji idempotensi, bandingkan c(c(x)) dengan c(x) bagi setiap x. Jika suatu syarat gagal, tunjukkan unsur atau pasangan unsur yang menjadi saksi kegagalan. 3. Contoh operator penutupan diperoleh dengan mengambil gabungan semua kelas ekuivalensi yang beririsan dengan himpunan yang diberikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = {a, b, c}, gunakan kelas ekuivalensi {a, b} dan {c}. Definisikan c(A) sebagai gabungan semua kelas yang beririsan dengan A. Maka, c({a}) = {a, b}, c({b, c}) = X, dan c(∅) = ∅. Pemetaan ini ekstensif, monoton, dan idempoten. Latihan: Tentukan c({c}). Kunci: {c}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pengujian terpisah atas monotonisitas, sifat ekstensif, dan idempotensi, penggunaan saksi kegagalan, serta contoh pada himpunan kuasa berhingga. Tidak diasumsikan sifat lain di luar definisi dan syarat yang disebutkan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-19B, B33-19C, B33-19D, B33-19E; Keterkaitan: Pada B33-19B (Unsur Tetap Tertutup terhadap Temu), pembaca perlu untuk keluarga unsur tertutup xᵢ, berlaku c(∧xᵢ) ≤ c(xᵢ) = xᵢ; bekal dari B33-19A ialah memeriksa sifat monoton, ekstensif, dan idempoten secara terpisah. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>B. Unsur Tetap Tertutup terhadap Temu</h3></summary>
  <p><strong>Catatan:</strong> Langkah yang memberi c(m) ≤ m memerlukan keberadaan temu m, sedangkan langkah yang memberi m ≤ c(m) menggunakan sifat ekstensif. Untuk keluarga kosong, kesimpulan memerlukan unsur terbesar sebagai temunya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa temu sembarang keluarga unsur tetap dari operator penutupan juga merupakan unsur tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk keluarga unsur tetap xᵢ, monotonisitas memberi c(∧ᵢ xᵢ) ≤ c(xᵢ) = xᵢ. • Sifat ekstensif memberi batas sebaliknya. • Dengan demikian, temu sembarang keluarga unsur tetap juga tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Unsur tetap operator penutupan c adalah unsur x yang memenuhi c(x) = x. Untuk keluarga unsur tetap (xᵢ), temu mereka adalah m = ∧ᵢ xᵢ, jika temu tersebut ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan m = ∧ᵢ xᵢ, dengan c(xᵢ) = xᵢ untuk setiap i. 2. Karena m ≤ xᵢ dan c monoton, diperoleh c(m) ≤ c(xᵢ) = xᵢ untuk setiap i. Jadi, c(m) ≤ m. 3. Sifat ekstensif memberi m ≤ c(m). Maka, c(m) = m dan m merupakan unsur tetap. Untuk keluarga kosong, temunya adalah unsur terbesar, yang juga tetap apabila unsur tersebut ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1, 2}), definisikan c(X) = X ∪ {1}. Himpunan tetapnya adalah {{1}, {1, 2}}. Irisan kedua himpunan itu, yaitu {1}, tetap; irisan keluarga kosong adalah {1, 2}, yang juga tetap. Secara umum, jika setiap Xᵢ tetap, maka c(∩ᵢ Xᵢ) ⊆ c(Xᵢ) = Xᵢ untuk semua i; sifat ekstensif memberi kesamaan. Latihan: Tentukan c(∅). Kunci: {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada pembuktian bahwa temu keluarga unsur tetap merupakan unsur tetap, termasuk temu keluarga kosong apabila unsur terbesar tersedia. Untuk struktur lain, keberadaan temu dan kesesuaian urutan harus diperiksa.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A; Pemakai: B33-19C, B33-19D, B33-19E; Keterkaitan: Pada B33-19C (Gabung Unsur-Unsur Tertutup), pembaca perlu menetapkan gabung tertutup ⋁_c xᵢ = c(⋁ xᵢ); bekal dari B33-19B ialah untuk keluarga unsur tertutup xᵢ, berlaku c(∧xᵢ) ≤ c(xᵢ) = xᵢ. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>C. Gabung Unsur-Unsur Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Pada contoh, gabung biasa {1, 2} bukan unsur tertutup karena penerapan c menambahkan 3. Karena itu, gabung di dalam himpunan unsur tertutup harus dihitung dengan menerapkan c pada gabung biasa, bukan dengan menganggap hasil gabung biasa selalu tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menetapkan gabung tertutup sebagai c(∨ᵢ xᵢ) dan membuktikan bahwa hasilnya merupakan unsur tertutup terkecil yang berada di atas semua xᵢ.</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan gabung tertutup sebagai ⋁_c xᵢ = c(∨ᵢ xᵢ). • Membuktikan bahwa hasil tersebut tertutup dan merupakan batas atas terkecil di antara unsur tertutup. • Membedakan gabung tertutup dari gabung biasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk unsur tetap xᵢ dari operator penutupan c, gabung tertutup didefinisikan sebagai ⋁_c xᵢ = c(∨ᵢ xᵢ), dengan ∨ᵢ xᵢ merupakan gabung biasa di kisi asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan j = c(∨ᵢ xᵢ). Idempotensi memberi c(j) = j, sehingga j tertutup. Selain itu, xᵢ ≤ j untuk setiap i. 2. Misalkan y unsur tertutup yang menjadi batas atas setiap xᵢ. Maka, ∨ᵢ xᵢ ≤ y. Dengan monotonisitas, j = c(∨ᵢ xᵢ) ≤ c(y) = y. 3. Jadi, j adalah batas atas tertutup terkecil. Gabung tertutup tidak selalu sama dengan gabung biasa di kisi asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1, 2, 3}), definisikan c(X) = X ∪ {3} jika {1, 2} ⊆ X, dan c(X) = X selain itu. Himpunan {1} dan {2} tertutup, tetapi gabung biasa keduanya, yaitu {1, 2}, tidak tertutup. Gabung dalam kisi himpunan tertutup adalah c({1, 2}) = {1, 2, 3}. Latihan: Hitung gabung tertutup {1} dan {2}. Kunci: {1, 2, 3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup definisi ⋁_c xᵢ = c(∨ᵢ xᵢ), pembuktian sifat tertutup dan batas atas terkecilnya, serta perbedaan antara gabung tertutup dan gabung biasa. Contoh yang diberikan menjadi saksi untuk kasus tersebut; klaim umum tetap memerlukan pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B; Pemakai: B33-19D, B33-19E; Keterkaitan: Pada B33-19D (Rekonstruksi dari Himpunan Tertutup), pembaca perlu dari keluarga yang tertutup terhadap irisan sembarang termasuk unsur terbesar, menetapkan c(x) sebagai temu himpunan atas yang tertutup; bekal dari B33-19C ialah menetapkan gabung tertutup ⋁_c xᵢ = c(⋁ xᵢ). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>D. Rekonstruksi dari Himpunan Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Keberadaan unsur terbesar memastikan bahwa keluarga unsur M yang berada di atas setiap x tidak kosong. Ketertutupan M terhadap sembarang temu memastikan bahwa c(x) tetap berada di M; kedua syarat ini diperlukan dalam konstruksi dan pembuktian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun operator penutupan dari keluarga yang tertutup terhadap sembarang temu dan memuat unsur terbesar, lalu memeriksa syarat-syaratnya serta menentukan unsur tetapnya.</p>

  <h4>Poin bahasan</h4>
  <p>Dari keluarga M yang tertutup terhadap sembarang temu dan memuat unsur terbesar, tetapkan c(x) sebagai temu semua unsur M yang berada di atas x. • Memeriksa sifat ekstensif, monoton, dan idempoten pada pemetaan tersebut. • Membuktikan bahwa keluarga unsur tetap c tepat sama dengan M.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan M ⊆ L tertutup terhadap sembarang temu dan memuat unsur terbesar L. Untuk x ∈ L, definisikan c(x) = ∧{m ∈ M : x ≤ m}; yaitu, temu semua unsur M yang berada di atas x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarga unsur M yang berada di atas x tidak kosong karena memuat unsur terbesar L. Karena M tertutup terhadap sembarang temu, c(x) ∈ M. Selain itu, x ≤ c(x), sehingga c bersifat ekstensif. 2. Jika x ≤ y, setiap unsur M yang berada di atas y juga berada di atas x. Dari definisi temu diperoleh c(x) ≤ c(y), sehingga c monoton. 3. Karena c(x) ∈ M dan c(x) ≤ c(x), berlaku c(c(x)) = c(x). Jadi, c idempoten. Jika x ∈ M, maka c(x) = x; sebaliknya, jika c(x) = x, maka x ∈ M. Dengan demikian, unsur tetap c tepat M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1, 2}), ambil keluarga tertutup F = {∅, {1}, {1, 2}}. Definisikan c(X) sebagai irisan semua anggota F yang memuat X. Maka, c(∅) = ∅, c({1}) = {1}, c({2}) = {1, 2}, dan c({1, 2}) = {1, 2}. Pemetaan ini ekstensif, monoton, dan idempoten; himpunan tetapnya tepat F. Latihan: Hitung c({2}). Kunci: {1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada rekonstruksi operator penutupan dari keluarga M yang tertutup terhadap sembarang temu dan memuat unsur terbesar, pemeriksaan tiga syarat operator penutupan, serta kesamaan antara M dan keluarga unsur tetap. Sifat distributif, modular, berbatas, atau lengkap tidak disimpulkan tanpa hipotesis yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B, B33-19C; Pemakai: B33-19E; Keterkaitan: Pada B33-19E (Citra dan Himpunan Unsur Tetap), pembaca perlu c² = c memberikan Im(c) ⊆ Fix(c); bekal dari B33-19D ialah dari keluarga yang tertutup terhadap irisan sembarang termasuk unsur terbesar, menetapkan c(x) sebagai temu himpunan atas yang tertutup. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>E. Citra dan Himpunan Unsur Tetap</h3></summary>
  <p><strong>Catatan:</strong> Pada contoh rantai C₄, unsur 0 dan b tidak berada dalam citra karena c(0) = a dan c(b) = 1. Untuk operasi pada himpunan unsur tetap, jangan menyamakan gabung tertutup dengan gabung biasa di kisi asal; gabung tertutup diperoleh dengan menerapkan c pada gabung biasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa citra operator penutupan sama dengan himpunan unsur tetapnya dan memahami operasi kisi lengkap yang terbentuk pada himpunan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Idempotensi memberi bahwa setiap unsur citra merupakan unsur tetap. • Setiap unsur tetap merupakan citra, sehingga citra sama dengan himpunan unsur tetap. • Himpunan unsur tetap membentuk kisi lengkap dengan temu dan gabung tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Citra c adalah Im(c) = {c(x) : x ∈ L}, sedangkan himpunan unsur tetapnya adalah Fix(c) = {x ∈ L : c(x) = x}. Untuk operator penutupan, c idempoten, ekstensif, dan monoton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika y = c(x), maka c(y) = c(c(x)) = c(x) = y. Jadi, Im(c) ⊆ Fix(c). 2. Jika y ∈ Fix(c), maka y = c(y), sehingga y merupakan unsur citra. Jadi, Fix(c) ⊆ Im(c) dan Im(c) = Fix(c). 3. Dengan urutan yang diwarisi dari L, unsur tetap membentuk kisi lengkap: temu dihitung di L dan tetap merupakan unsur tetap, sedangkan gabungnya diperoleh dengan menerapkan c pada gabung di L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai berhingga C₄ = {0 &lt; a &lt; b &lt; 1}, definisikan c(0) = a, c(a) = a, c(b) = 1, dan c(1) = 1. Pemetaan c monoton, ekstensif (x ≤ c(x) untuk setiap x), serta idempoten (c(c(0)) = c(a) = a dan c(c(b)) = c(1) = 1). Diperoleh citra Im(c) = {a, 1} dan himpunan unsur tetap Fix(c) = {a, 1}, sehingga Im(c) = Fix(c). Dengan urutan yang diwarisi dari C₄, {a, 1} membentuk kisi lengkap berunsur dua dengan a &lt; 1.
Latihan: Apakah b termasuk dalam Im(c) atau Fix(c) pada contoh C₄ tersebut?
Kunci: Tidak keduanya, karena c(b) = 1 ≠ b dan tidak ada x ∈ C₄ dengan c(x) = b.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pembuktian Im(c) = Fix(c), serta struktur kisi lengkap pada himpunan unsur tetap dengan urutan yang diwarisi. Temu diambil dari kisi asal, sedangkan gabung tertutup diperoleh dengan menerapkan c pada gabung biasa. Kesimpulan ini memerlukan syarat operator penutupan dan keberadaan batas yang relevan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19A, B33-19B, B33-19C, B33-19D; Pemakai: B33-20D; Keterkaitan: Pada B33-20D (Saturasi Citra dan Prapeta), pembaca mendefinisikan c(A) = u⁻¹(u₊(A)) untuk pemetaan himpunan u: X → Y; bekal dari B33-19E ialah kesamaan c² = c yang menjamin Im(c) = Fix(c). Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 7: Galois Connections.</p>

</details>
</details>
<details>
<summary>
<h2>Bab 20: Koneksi Galois pada Urutan</h2></summary>
  <p><strong>Catatan:</strong> Adjungsi urutan menghasilkan operator penutupan, berbeda dari teori Galois medan pada Buku 21. Definisi Bab: f: P → Q dan g: Q → P monoton memenuhi f(x) ≤ y ⇔ x ≤ g(y), dengan unit x ≤ g(f(x)) dan kounit f(g(y)) ≤ y. Batas Bab: memakai konvensi koneksi Galois monoton, bukan mencampurnya dengan konvensi antiton.</p>

  <details>
  <summary><h3>A. Membuktikan Adjungsi</h3></summary>
  <p><strong>Catatan:</strong> Saat menerapkan ekuivalensi adjungsi, pastikan x berasal dari P dan y berasal dari Q; pertukaran domain dapat membuat substitusi untuk memperoleh unit atau kounit tidak sah. Pada contoh citra-prapeta, periksa pula bahwa u(A) merupakan bagian dari Y dan u⁻¹(B) merupakan bagian dari X.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan adjungsi antara citra langsung dan prapeta serta menurunkan unit dan kounit dengan domain yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa kedua implikasi untuk setiap x dan y. • Menuliskan domain dan kodomain setiap peta. • Menurunkan unit dan kounit dari ekuivalensi adjungsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Koneksi Galois terdiri atas peta monoton f:P→Q dan g:Q→P yang memenuhi f(x)≤y jika dan hanya jika x≤g(y), untuk setiap x∈P dan y∈Q. Peta f disebut adjoint kiri bagi g, sedangkan g disebut adjoint kanan bagi f. Ekuivalensi tersebut memberikan unit x≤g(f(x)) dan kounit f(g(y))≤y. Untuk peta u:X→Y, citra langsung u₊:P(X)→P(Y) merupakan adjoint kiri bagi prapeta u⁻¹:P(Y)→P(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan domain setiap peta: f:P→Q dan g:Q→P. Periksa bahwa f(x)≤y jika dan hanya jika x≤g(y) untuk setiap x∈P dan y∈Q. 2. Substitusikan y=f(x) ke ekuivalensi tersebut. Karena f(x)≤f(x), diperoleh unit x≤g(f(x)). 3. Substitusikan x=g(y). Karena g(y)≤g(y), diperoleh kounit f(g(y))≤y. 4. Untuk peta u:X→Y, gunakan u₊(A)=u(A). Ekuivalensi keanggotaan menunjukkan bahwa u(A)⊆B jika dan hanya jika A⊆u⁻¹(B), sehingga u₊ adjoint kiri bagi u⁻¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u:X→Y dengan X={p,q,r}, Y={0,1}, u(p)=u(q)=0, dan u(r)=1, berlaku u({p})={0}. Karena itu, u({p})⊆{0} benar dan {p}⊆u⁻¹({0})={p,q} juga benar. Secara umum, u(A)⊆B jika dan hanya jika setiap x∈A memenuhi u(x)∈B; hal ini setara dengan A⊆u⁻¹(B). Latihan: Apakah u({p,r})⊆{0}? Kunci: Tidak. Himpunan {p,r} juga bukan himpunan bagian dari u⁻¹({0})={p,q}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada pemeriksaan dua arah ekuivalensi f(x)≤y jika dan hanya jika x≤g(y), penetapan domain dan kodomain, serta penurunan unit dan kounit. Penerapan pada kisi atau urutan lain memerlukan pemeriksaan kembali syarat operasinya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-20B, B33-20C, B33-20D, B33-20E; Keterkaitan: Pada B33-20B (Adjoint Kiri Mempertahankan Gabung), pembaca perlu f(sup xi)≤y iff semua fxi≤y; bekal dari B33-20A ialah memeriksa kedua implikasi untuk sembarang x, y. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>B. Adjoint Kiri Mempertahankan Gabung</h3></summary>
  <p><strong>Catatan:</strong> Pernyataan umum mencakup supremum keluarga tak berhingga maupun keluarga kosong, asalkan supremum yang diperlukan ada di P. Jangan menyimpulkan sifat untuk seluruh keluarga hanya dari contoh gabungan berhingga; untuk keluarga kosong, pastikan pula bahwa supremum kosong yang dimaksud memang ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa adjoint kiri mempertahankan semua gabungan supremum yang ada dan menyatakan teorema dual untuk adjoint kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan ekuivalensi f(s)≤y jika dan hanya jika f(xᵢ)≤y untuk setiap i. • Menerapkan sifat universal supremum untuk memperoleh f(s)=supᵢ f(xᵢ). • Menyatakan dengan jelas bahwa supremum yang digunakan harus ada.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f:P→Q merupakan adjoint kiri bagi g:Q→P dan s=supᵢ xᵢ ada di P, maka f(s)=supᵢ f(xᵢ) di Q. Pernyataan ini berlaku untuk setiap keluarga yang supremumnya ada di P; supremum keluarga citra di Q kemudian ada dan sama dengan f(s). Secara dual, adjoint kanan mempertahankan semua infimum yang ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misalkan s=supᵢ xᵢ ada di P. Karena xᵢ≤s dan f monoton, berlaku f(xᵢ)≤f(s) untuk setiap i. 2. Untuk setiap y∈Q, gunakan adjungsi: f(s)≤y jika dan hanya jika s≤g(y). Karena s supremum keluarga xᵢ, syarat s≤g(y) setara dengan xᵢ≤g(y) untuk setiap i. 3. Terapkan kembali adjungsi pada setiap indeks i. Diperoleh bahwa f(s)≤y jika dan hanya jika f(xᵢ)≤y untuk setiap i. 4. Berdasarkan sifat universal supremum di Q, simpulkan bahwa f(s)=supᵢ f(xᵢ). Secara dual, adjoint kanan mempertahankan infimum yang ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan u seperti pada B33-20A, untuk A={p} dan C={r}, berlaku u(A∪C)={0,1}=u(A)∪u(C). Untuk keluarga kosong, u(∅)=∅, sehingga citra langsung juga mempertahankan gabungan kosong. Latihan: Hitung u({p,q}) dan u({q,r}). Kunci: Keduanya masing-masing {0} dan {0,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pembuktian bahwa adjoint kiri mempertahankan supremum yang ada, penggunaan sifat universal supremum, dan pernyataan dual bahwa adjoint kanan mempertahankan infimum yang ada. Contoh peta u menunjukkan kasus pada himpunan; contoh tersebut tidak menggantikan pembuktian umum untuk keluarga yang supremumnya ada.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A; Pemakai: B33-20C; Keterkaitan: Pada B33-20C (Komposisi g∘f sebagai Operator Penutupan), pembaca perlu sifat unit memberikan sifat ekstensif; bekal dari B33-20B ialah f(sup xi)≤y iff semua fxi≤y. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>C. Komposisi g∘f sebagai Operator Penutupan</h3></summary>
  <p><strong>Catatan:</strong> Dalam pembuktian idempotensi, kounit diterapkan pada unsur f(x)∈Q sebelum kedua sisinya dipetakan oleh g; urutan ini memastikan bahwa domain setiap operasi sesuai. Jangan menyamakan gf dengan identitas: kesimpulan yang diperoleh adalah gf idempoten, bukan bahwa f dan g saling invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sifat penutupan gf dan sifat interior fg dari unit dan kounit tanpa mengasumsikan kedua peta saling invers.</p>

  <h4>Poin bahasan</h4>
  <p>Unit memberikan sifat ekstensif bagi gf, sedangkan monotonisitas f dan g membuat gf monoton. • Kounit, setelah diterapkan melalui g, memberikan gfgf≤gf. • Unit dan monotonisitas memberikan arah sebaliknya, sehingga gf idempoten; secara dual, fg merupakan operator interior.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f:P→Q dan g:Q→P membentuk adjungsi dengan f sebagai adjoint kiri dan g sebagai adjoint kanan. Operator c=gf:P→P bersifat ekstensif, monoton, dan idempoten; artinya x≤c(x) dan c(c(x))=c(x). Operator i=fg:Q→Q bersifat kontraktif, monoton, dan idempoten; artinya i(y)≤y dan i(i(y))=i(y). Sifat-sifat ini tidak mengharuskan f dan g saling invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dari unit x≤g(f(x)), diperoleh x≤c(x). Karena f dan g monoton, komposisi c=gf juga monoton. 2. Terapkan kounit f(g(y))≤y pada y=f(x), lalu terapkan g pada kedua sisi. Diperoleh g(f(g(f(x))))≤g(f(x)), atau c(c(x))≤c(x). 3. Terapkan sifat ekstensif x≤c(x) pada c(x). Diperoleh c(x)≤c(c(x)). Gabungkan kedua pertidaksamaan untuk menyimpulkan c(c(x))=c(x), yakni gfgf=gf. 4. Secara dual, kounit memberi fg(y)≤y. Dengan menggunakan unit dan monotonisitas, diperoleh fgfg=fg; jadi i=fg merupakan operator interior idempoten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan u(p)=u(q)=0 dan u(r)=1, operator c=u⁻¹u memenuhi c({p})={p,q}. Pengulangan memberi c({p,q})={p,q}, sehingga c²({p})=c({p}). Secara umum, unit dan kounit adjungsi memberikan c(A)⊆c²(A) dan c²(A)⊆c(A), sehingga c idempoten. Latihan: Hitung c({r}). Kunci: {r}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup sifat ekstensif dan monoton operator gf, penggunaan kounit untuk memperoleh gfgf≤gf, penggunaan unit untuk memperoleh arah sebaliknya, serta sifat kontraktif dan idempoten operator fg. Penerapan pada struktur lain memerlukan pemeriksaan domain, kodomain, urutan, dan operasi yang digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A, B33-20B; Pemakai: B33-20D; Keterkaitan: Pada B33-20D (Saturasi Citra dan Prapeta), pembaca perlu untuk pemetaan himpunan u: X → Y, menetapkan c(A) = u⁻¹(u₊(A)); bekal dari B33-20C ialah sifat unit memberikan sifat ekstensif. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>D. Saturasi Citra dan Prapeta</h3></summary>
  <p><strong>Catatan:</strong> Himpunan c(A) memuat seluruh unsur yang mempunyai citra sama dengan suatu unsur A, bukan hanya unsur-unsur A itu sendiri. Karena itu, ketika menghitung saturasi, periksa setiap serat secara utuh; jika satu unsur serat masuk ke A, seluruh serat tersebut masuk ke c(A).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung operator saturasi citra-prapeta dan mengkarakterisasi himpunan tetapnya sebagai gabungan serat-serat peta.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk peta himpunan u:X→Y, operator yang dikaji ialah c(A)=u⁻¹(u₊(A)) dengan u₊(A)=u(A). • Himpunan c(A) merupakan gabungan serat-serat u yang beririsan dengan A. • Himpunan tetap c(A)=A tepat ketika A merupakan gabungan serat-serat u.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta himpunan u:X→Y dan A⊆X, definisikan c(A)=u⁻¹(u₊(A)), dengan peta citra langsung u₊(A)=u(A). Serat u di atas y∈Y adalah himpunan u⁻¹({y}). Suatu himpunan A⊆X disebut jenuh terhadap u apabila A merupakan gabungan serat-serat u; tepatnya, untuk setiap x∈A, semua unsur yang memiliki citra sama dengan x juga berada di A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk x∈X, gunakan definisi prapeta untuk memperoleh x∈c(A) jika dan hanya jika u(x)∈u(A). 2. Uraikan syarat u(x)∈u(A): syarat ini berlaku jika dan hanya jika terdapat a∈A dengan u(x)=u(a). Jadi, c(A) terdiri atas semua unsur yang berada dalam serat yang beririsan dengan A. 3. Karena setiap serat yang beririsan dengan A seluruhnya masuk ke c(A), simpulkan bahwa c(A) adalah gabungan serat-serat tersebut. 4. Himpunan A tetap, yaitu c(A)=A, jika dan hanya jika A merupakan gabungan serat-serat u. Pengulangan saturasi tidak mengubah hasil: c(c(A))=c(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X={a,b,c,d}, definisikan u(a)=u(b)=1 dan u(c)=u(d)=2. Operator saturasi c(A)=u⁻¹(u₊(A)) mempunyai himpunan tetap ∅, {a,b}, {c,d}, dan X; setiap himpunan tetap merupakan gabungan serat u. Latihan: Tentukan c({b,c}). Kunci: X={a,b,c,d}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada peta himpunan u:X→Y, operator c(A)=u⁻¹(u₊(A)), deskripsi hasilnya melalui serat-serat u, dan karakterisasi himpunan tetap sebagai himpunan jenuh. Sifat lain, seperti distributivitas, modularitas, atau kelengkapan, tidak disimpulkan tanpa pemeriksaan tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-19E, B33-20A, B33-20C; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-20D tentang untuk pemetaan himpunan u: X → Y, menetapkan c(A) = u⁻¹(u₊(A)), subbab berikut B33-20E (Ketunggalan Adjoint) mengerjakan bila g dan g′ keduanya adjoint kanan bagi f, maka x ≤ g(y) ⇔ x ≤ g′(y) untuk semua x; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
  <details>
  <summary><h3>E. Ketunggalan Adjoint</h3></summary>
  <p><strong>Catatan:</strong> Langkah antisimetri hanya sah jika kedua pertidaksamaan berada dalam urutan yang sama, yaitu P. Karena itu, pastikan g(y) dan g′(y) sama-sama anggota P; kesimpulan keunikan tidak dapat diperoleh hanya dari kesamaan rumus tanpa membuktikan kedua arah pertidaksamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keunikan adjoint kanan untuk suatu peta pada pasangan urutan yang telah ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika g dan g′ sama-sama adjoint kanan bagi f, maka x≤g(y) jika dan hanya jika x≤g′(y) untuk setiap x. • Substitusikan x=g(y) dan x=g′(y) untuk memperoleh dua pertidaksamaan. • Gunakan antisimetri untuk menyimpulkan g(y)=g′(y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta f:P→Q, peta g:Q→P disebut adjoint kanan jika f(x)≤y jika dan hanya jika x≤g(y), untuk semua x∈P dan y∈Q. Keunikan adjoint kanan berarti bahwa jika g dan g′ sama-sama memenuhi ekuivalensi tersebut untuk f pada pasangan urutan yang sama, maka g(y)=g′(y) untuk setiap y∈Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang y∈Q. Karena g dan g′ sama-sama adjoint kanan bagi f, untuk setiap x∈P berlaku x≤g(y) jika dan hanya jika f(x)≤y, dan f(x)≤y jika dan hanya jika x≤g′(y). 2. Gabungkan ekuivalensi itu untuk memperoleh x≤g(y) jika dan hanya jika x≤g′(y), untuk setiap x∈P. 3. Pilih x=g(y). Karena g(y)≤g(y), diperoleh g(y)≤g′(y). Pilih x=g′(y) untuk memperoleh g′(y)≤g(y). 4. Gunakan antisimetri di P untuk menyimpulkan g(y)=g′(y). Karena y dipilih secara sembarang, g=g′.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rantai C₃={0&lt;1&lt;2}, identitas f memiliki adjoint kanan g(x)=x karena f(x)≤y tepat ketika x≤y. Jika h(1)=2, maka h bukan adjoint kanan: untuk x=2 dan y=1, f(2)≤1 salah, tetapi 2≤h(1)=2 benar. Latihan: Tentukan g(1). Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup keunikan adjoint kanan pada pasangan urutan yang sama, penggunaan dua substitusi untuk memperoleh pertidaksamaan, dan penerapan antisimetri. Sifat seperti distributivitas, modularitas, keberadaan batas, atau kelengkapan tidak diperlukan kecuali dinyatakan sebagai hipotesis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-20A; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-20E tentang bila g dan g′ keduanya adjoint kanan bagi f, maka x ≤ g(y) ⇔ x ≤ g′(y) untuk semua x, subbab berikut B33-21A (Himpunan Pra-Tetap Tidak Kosong) mengerjakan unsur terbesar selalu berada di P; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 7: Galois Connections.</p>

</details>
</details>
<details>
<summary><h2>Bab 21: Titik Tetap Pemetaan Monoton pada Kisi Lengkap</h2></summary>
  <p><strong>Catatan:</strong> Keberadaan titik tetap Tarski tidak memerlukan kekontinuan ataupun kontraksi numerik. Definisi Bab: untuk f: L → L monoton pada kisi lengkap L, didefinisikan P = {x : f(x) ≤ x}, μ = ∧P, dan Q = {x : x ≤ f(x)}. Batas Bab: iterasi berhingga hanya dibahas pada kisi berhingga L, tanpa memakai iterasi transfinit.</p>

  <details>
  <summary><h3>A. Himpunan Pra-Tetap Tidak Kosong</h3></summary>
  <p><strong>Catatan:</strong> Langkah dari f(μ)≤p untuk setiap p∈P menuju f(μ)≤μ menggunakan fakta bahwa μ adalah infimum P, bukan sekadar anggota P. Pastikan infimum benar-benar ada; keberadaan P saja tidak cukup pada urutan yang tidak lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa himpunan pratetap tidak kosong dan bahwa infimumnya memenuhi f(μ)≤μ pada kisi lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Unsur terbesar selalu berada dalam P={x:f(x)≤x}. • Karena P tidak kosong dan kisi lengkap, infimum μ=∧P ada. • Monotonisitas menghasilkan f(μ)≤f(p)≤p untuk setiap p∈P, sehingga f(μ)≤μ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f adalah peta monoton pada kisi lengkap L. Definisikan himpunan pratetap P={x∈L:f(x)≤x} dan himpunan pascatetap Q={x∈L:x≤f(x)}. Unsur terbesar ⊤ berada di P karena f(⊤)≤⊤. Maka P tidak kosong dan infimumnya μ=∧P ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Karena f(⊤)∈L dan ⊤ merupakan unsur terbesar, berlaku f(⊤)≤⊤. Jadi, ⊤∈P dan P tidak kosong. 2. Kelengkapan L menjamin infimum μ=∧P ada. 3. Untuk setiap p∈P, berlaku μ≤p. Dengan monotonisitas f, diperoleh f(μ)≤f(p). Karena p∈P, berlaku f(p)≤p. Jadi, f(μ)≤p untuk setiap p∈P. 4. Karena f(μ) merupakan batas bawah P dan μ adalah infimum P, simpulkan f(μ)≤μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, tetapkan f(0)=0, f(a)=1, dan f(1)=1. Pemetaan ini monoton dan himpunan pratetap P={x:f(x)≤x} adalah {0,1}: f(0)=0≤0 dan f(1)=1≤1, sedangkan f(a)=1 tidak memenuhi 1≤a. Karena itu, temu P adalah 0. Unsur terbesar 1 selalu berada di P karena f(1)≤1. Latihan: Tentukan temu P. Kunci: 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menggunakan keberadaan unsur terbesar, kelengkapan kisi, definisi P, dan monotonisitas f untuk membuktikan f(μ)≤μ. Penerapan pada urutan atau kisi lain memerlukan pemeriksaan bahwa domain, definisi P, dan batas yang digunakan memenuhi syarat tersebut.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: tidak ada prasyarat langsung; Pemakai: B33-21B, B33-21C, B33-21D, B33-21E; Keterkaitan: Pada B33-21B (Bukti Titik Tetap Terkecil), pembaca perlu monotonisitas dari f(μ) ≤ μ memberikan f(f(μ)) ≤ f(μ); bekal dari B33-21A ialah unsur terbesar selalu berada di P. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>B. Bukti Titik Tetap Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Untuk menyimpulkan bahwa μ adalah titik tetap terkecil, diperlukan kedua bagian pembuktian: μ harus terbukti sebagai titik tetap dan harus terbukti lebih kecil daripada setiap titik tetap. Mengetahui bahwa f(μ)≤μ saja belum membuktikan bahwa μ merupakan titik tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan monotonisitas untuk membuktikan bahwa μ adalah titik tetap terkecil dari peta monoton pada kisi lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Dari f(μ)≤μ dan monotonisitas, diperoleh f(f(μ))≤f(μ). • Karena itu, f(μ)∈P dan definisi μ=∧P memberikan μ≤f(μ). • Kedua pertidaksamaan menghasilkan f(μ)=μ, dan μ tidak lebih besar daripada titik tetap lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f monoton pada kisi lengkap L, P={x∈L:f(x)≤x}, dan μ=∧P. Jika f(μ)≤μ, maka monotonisitas f memberikan f(f(μ))≤f(μ), sehingga f(μ)∈P. Karena μ adalah infimum P, diperoleh μ≤f(μ); bersama f(μ)≤μ, hal ini membuktikan f(μ)=μ. Setiap titik tetap x memenuhi f(x)=x, sehingga x∈P dan μ≤x. Jadi, μ adalah titik tetap terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari f(μ)≤μ. Terapkan monotonisitas f pada kedua sisi untuk memperoleh f(f(μ))≤f(μ). 2. Berdasarkan definisi P={x:f(x)≤x}, pertidaksamaan tersebut menunjukkan bahwa f(μ)∈P. 3. Karena μ=∧P, berlaku μ≤f(μ). Gabungkan dengan f(μ)≤μ untuk memperoleh f(μ)=μ. 4. Jika x merupakan titik tetap, maka f(x)=x sehingga x∈P. Dari μ=∧P, diperoleh μ≤x. Jadi, μ merupakan titik tetap terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan f(0)=a, f(a)=a, dan f(1)=1. Himpunan pratetap P={x:f(x)≤x} adalah {a,1}; temu P adalah a. Karena f monoton dan f(a)=a, unsur a merupakan titik tetap terkecil. Latihan: Tentukan semua titik tetap f. Kunci: {a,1}; yang terkecil adalah a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penurunan f(f(μ))≤f(μ), keanggotaan f(μ) dalam P, penggunaan μ=∧P untuk memperoleh kesamaan f(μ)=μ, dan pembuktian bahwa μ tidak melebihi titik tetap lain. Kesimpulan berlaku dengan hipotesis dan definisi yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A; Pemakai: B33-21C, B33-21D, B33-21E; Keterkaitan: Pada B33-21C (Titik Tetap Terbesar secara Dual), pembaca perlu memakai ν=∨Q; bekal dari B33-21B ialah monotonisitas dari f(μ) ≤ μ memberikan f(f(μ)) ≤ f(μ). Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>C. Titik Tetap Terbesar secara Dual</h3></summary>
  <p><strong>Catatan:</strong> Dalam argumen ini, ν≤f(ν) diperoleh dengan menunjukkan bahwa f(ν) merupakan batas atas Q, sedangkan f(ν)≤ν diperoleh setelah membuktikan bahwa f(ν) sendiri berada di Q. Kedua langkah tersebut memiliki alasan yang berbeda dan perlu dijaga urutannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan ν=∨Q dan argumen dual untuk membuktikan keberadaan titik tetap terbesar bagi peta monoton pada kisi lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Gunakan ν=∨Q, dengan Q={x:x≤f(x)}. • Balik argumen titik tetap terkecil dengan memanfaatkan unsur terkecil dan monotonisitas. • Buktikan f(ν)=ν dan bahwa setiap titik tetap tidak melebihi ν.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan f monoton pada kisi lengkap L dan Q={x∈L:x≤f(x)}. Unsur terkecil ⊥ berada di Q karena ⊥≤f(⊥). Dengan demikian, Q tidak kosong dan supremumnya ν=∨Q ada. Unsur ν akan menjadi titik tetap terbesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Karena ⊥≤f(⊥), diperoleh ⊥∈Q. Kelengkapan L menjamin ν=∨Q ada. 2. Untuk setiap q∈Q, berlaku q≤ν. Karena q≤f(q) dan f(q)≤f(ν) berdasarkan monotonisitas, diperoleh q≤f(ν). Jadi, ν≤f(ν). 3. Terapkan monotonisitas f pada ν≤f(ν) untuk memperoleh f(ν)≤f(f(ν)). Dengan demikian, f(ν)∈Q. 4. Karena ν adalah supremum Q, berlaku f(ν)≤ν. Gabungkan dengan ν≤f(ν) untuk memperoleh f(ν)=ν. 5. Setiap titik tetap x memenuhi x=f(x), sehingga x∈Q dan x≤ν. Jadi, ν adalah titik tetap terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan f(0)=0, f(a)=a, dan f(1)=a. Himpunan pascatetap Q={x:x≤f(x)} adalah {0,a}; gabungan Q adalah a. Karena f(a)=a, unsur a merupakan titik tetap terbesar. Latihan: Tentukan semua titik tetap f. Kunci: {0,a}; yang terbesar adalah a.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan berfokus pada definisi Q, keberadaan ν=∨Q, penggunaan monotonisitas untuk memperoleh ν≤f(ν) dan f(ν)≤ν, serta pembuktian bahwa setiap titik tetap tidak melebihi ν. Tidak digunakan sifat tambahan di luar kelengkapan kisi dan monotonisitas yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B; Pemakai: B33-21D, B33-21E; Keterkaitan: Pada B33-21D (Iterasi Monoton pada Kisi Berhingga), pembaca perlu memulai dari x₀ = 0 dan x_(n+1) = f(xₙ); bekal dari B33-21C ialah memakai ν=∨Q. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Iterasi Monoton pada Kisi Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Kesimpulan bahwa iterasi berhenti bergantung pada keberhinggaan L, sedangkan kesimpulan bahwa titik tetap yang dicapai adalah yang terkecil bergantung pada pemilihan unsur terkecil sebagai x₀ dan monotonisitas f. Jangan menyimpulkan bahwa L memiliki sifat distributif, modular, atau lengkap tanpa memeriksa sifat tersebut secara terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memulai iterasi dari unsur terkecil, menetapkan x₀ sebagai unsur terkecil dan xₙ₊₁ = f(xₙ), lalu membuktikan bahwa urutannya meningkat pada himpunan berhingga dengan pemetaan monoton.</p>

  <h4>Poin bahasan</h4>
  <p>Mulai dengan x₀ sebagai unsur terkecil dan tetapkan xₙ₊₁ = f(xₙ). • Gunakan induksi dan monotonisitas f untuk membuktikan bahwa urutan (xₙ) meningkat. • Karena himpunannya berhingga, iterasi berhenti pada titik tetap terkecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan L adalah himpunan berhingga yang memiliki unsur terkecil dan f: L → L adalah pemetaan monoton. Iterasi monoton dimulai dari x₀ sebagai unsur terkecil L, kemudian didefinisikan dengan xᵣ₊₁ = f(xᵣ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan x₀ sebagai unsur terkecil. Karena x₀ ≤ x₁, monotonisitas f dan induksi menunjukkan bahwa xᵣ ≤ xᵣ₊₁ untuk setiap r. Karena L berhingga, urutan tersebut hanya dapat mengalami kenaikan ketat sebanyak berhingga kali. Jadi, untuk suatu indeks, xᵣ = xᵣ₊₁; akibatnya, f(xᵣ) = xᵣ. Untuk setiap titik tetap p, buktikan dengan induksi bahwa xᵣ ≤ p: berlaku x₀ ≤ p, dan jika xᵣ ≤ p, maka xᵣ₊₁ = f(xᵣ) ≤ f(p) = p. Dengan demikian, titik tetap yang dicapai adalah titik tetap terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃ = {0 &lt; a &lt; 1}, tetapkan f(0) = a, f(a) = 1, dan f(1) = 1. Dengan memulai dari unsur terkecil x₀ = 0, iterasi menghasilkan x₁ = a, x₂ = 1, dan x₃ = 1. Urutan meningkat dan stabil di 1, serta f(1) = 1. Tidak ada titik tetap yang lebih kecil karena f(0) ≠ 0 dan f(a) ≠ a. Latihan: Jika iterasi dimulai dari a, pada unsur manakah iterasi berhenti? Kunci: 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini mencakup iterasi x₀ sebagai unsur terkecil, xₙ₊₁ = f(xₙ), pembuktian bahwa urutannya meningkat, serta alasan bahwa keberhinggaan menghasilkan stabilisasi pada titik tetap terkecil. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B, B33-21C; Pemakai: B33-21E; Keterkaitan: Pada B33-21E (Titik Tetap Tidak Mencakup Semua Unsur Pra-Tetap), pembaca perlu memberikan pemetaan monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1; bekal dari B33-21D ialah memulai dari x₀ = 0 dan x_(n+1) = f(xₙ). Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>E. Titik Tetap Tidak Mencakup Semua Unsur Pra-Tetap</h3></summary>
  <p><strong>Catatan:</strong> Pada contoh ini, monotonisitas dapat diperiksa langsung dari urutan nilai 0 ≤ 0 ≤ 1. Jangan menyamakan syarat f(x) ≤ x dengan syarat f(x) = x: unsur a memenuhi syarat pertama, tetapi tidak memenuhi syarat kedua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memberikan pemetaan monoton f pada rantai C₃ dengan f(0) = 0, f(a) = 0, dan f(1) = 1, serta menunjukkan bahwa a merupakan unsur pratetap tetapi bukan titik tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Tentukan pemetaan monoton pada rantai C₃ dengan f(0) = 0, f(a) = 0, dan f(1) = 1. • Tunjukkan bahwa a memenuhi f(a) ≤ a, tetapi f(a) ≠ a. • Bedakan himpunan unsur pratetap dari himpunan titik tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai C₃ = {0 &lt; a &lt; 1}, unsur x disebut pratetap bagi f jika f(x) ≤ x, sedangkan x disebut titik tetap jika f(x) = x. Pemetaan yang digunakan adalah f: C₃ → C₃ dengan f(0) = 0, f(a) = 0, dan f(1) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa monotonisitas dengan membandingkan nilai pada unsur yang berurutan: f(0) = 0 ≤ f(a) = 0 ≤ f(1) = 1. Periksa titik tetap: 0 dan 1 adalah titik tetap karena f(0) = 0 dan f(1) = 1. Unsur a bukan titik tetap karena f(a) = 0 ≠ a. Periksa unsur pratetap: f(a) = 0 ≤ a, sehingga a pratetap. Jadi, himpunan titik tetap adalah {0, 1}, sedangkan himpunan unsur pratetap juga memuat a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C₃, tetapkan f(0) = 0, f(a) = 0, dan f(1) = 1. Pemetaan ini monoton. Unsur a memenuhi f(a) = 0 ≤ a, sehingga a pratetap, tetapi f(a) ≠ a sehingga bukan titik tetap. Contoh ini menunjukkan bahwa himpunan unsur pratetap dapat lebih besar daripada himpunan titik tetap. Latihan: Apakah 1 merupakan titik tetap? Kunci: Ya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada pemetaan monoton yang ditentukan pada rantai C₃, pemeriksaan unsur pratetap dan titik tetapnya, serta perbedaan kedua himpunan tersebut. Contoh ini menjadi saksi untuk pemetaan yang diberikan; klaim umum tentang semua pemetaan memerlukan pembuktian tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-21A, B33-21B, B33-21C, B33-21D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Urutan pembahasan: setelah B33-21E tentang memberikan pemetaan monoton f pada rantai C₃ dengan f(0)=0, f(a)=0, f(1)=1, subbab berikut B33-22A (Dossier Kisi Pembagi D₁₂) mengerjakan membangun relasi habis-bagi; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
</details>
<details>
<summary><h2>Bab 22: Dossier Kisi, Sertifikat, dan Batas Wilayah</h2></summary>
  <p><strong>Catatan:</strong> Contoh tandingan dan pembuktian universal memiliki peran yang berbeda dan tidak saling menggantikan. Definisi Bab: D₁₂ adalah himpunan pembagi positif 12, sedangkan M₃, N₅, rantai, dan himpunan kuasa memakai urutan eksplisit. Batas Bab: tidak membahas gelanggang Boolean Buku 32, bentuk normal logika, bilangan ordinal/kardinal, ataupun kisi geometri kriptografi Buku 37.</p>

  <details>
  <summary><h3>A. Dossier Kisi Pembagi D₁₂</h3></summary>
  <p><strong>Catatan:</strong> Dalam urutan habis-bagi, temu bukan sekadar unsur yang kebetulan lebih kecil, melainkan pembagi terbesar bersama; gabungnya adalah kelipatan persekutuan terkecil. Saat memakai bentuk eksponen, pastikan batas 0 ≤ α ≤ 2 dan 0 ≤ β ≤ 1 dipertahankan agar koordinat tetap mewakili anggota D₁₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun relasi habis-bagi pada kisi pembagi 12 dan menghitung semua temu serta gabung dengan menggunakan hubungan antara pembagi terbesar bersama, kelipatan persekutuan terkecil, dan eksponen prima.</p>

  <h4>Poin bahasan</h4>
  <p>Bangun relasi habis-bagi pada himpunan pembagi positif 12. • Hitung semua temu dan gabung menggunakan pembagi terbesar bersama dan kelipatan persekutuan terkecil. • Cocokkan operasi tersebut dengan nilai minimum dan maksimum eksponen prima.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi pembagi D₁₂ adalah himpunan pembagi positif 12, yaitu D₁₂ = {1, 2, 3, 4, 6, 12}, dengan urutan habis-bagi: d ≤ e jika dan hanya jika d membagi e. Setiap unsurnya dapat ditulis sebagai d = 2ᵅ3ᵝ, dengan 0 ≤ α ≤ 2 dan 0 ≤ β ≤ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap pembagi d dalam bentuk d = 2ᵅ3ᵝ, dengan 0 ≤ α ≤ 2 dan 0 ≤ β ≤ 1. Relasi d membagi e berlaku tepat ketika setiap eksponen pada d tidak melebihi eksponen yang bersesuaian pada e. Untuk d = 2ᵅ3ᵝ dan e = 2ᵞ3ᵟ, hitung temu dengan mengambil eksponen minimum: d ∧ e = FPB(d, e) = 2ᵐⁱⁿ(α,γ)3ᵐⁱⁿ(β,δ). Hitung gabung dengan mengambil eksponen maksimum: d ∨ e = KPK(d, e) = 2ᵐᵃˣ(α,γ)3ᵐᵃˣ(β,δ). Karena itu, D₁₂ isomorfik dengan hasil kali rantai C₃ × C₂, sehingga distributif; tabel operasinya mengikuti rumus koordinat tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kisi pembagi D₁₂ = {1, 2, 3, 4, 6, 12} isomorfik dengan C₃ × C₂ melalui pemetaan d = 2ᵅ3ᵝ ↦ (α, β), dengan 0 ≤ α ≤ 2 dan 0 ≤ β ≤ 1. Operasi pembagi terbesar bersama dan kelipatan persekutuan terkecil menjadi nilai minimum dan maksimum koordinat. Misalnya 4 ∧ 6 = FPB(4, 6) = 2 sesuai dengan (2, 0) ∧ (1, 1) = (1, 0), dan 4 ∨ 6 = KPK(4, 6) = 12 sesuai dengan (2, 1). Dengan demikian, D₁₂ distributif dan modular. Latihan: Apa citra 12 pada pemetaan eksponen tersebut? Kunci: (2, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup relasi habis-bagi pada D₁₂, perhitungan temu dan gabung melalui pembagi terbesar bersama dan kelipatan persekutuan terkecil, serta pencocokan operasi itu dengan minimum dan maksimum eksponen prima. Sifat distributif dan modular dinyatakan untuk D₁₂; penerapan hasil pada struktur lain memerlukan pemeriksaan hipotesis yang sesuai.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-03C, B33-12D; Pemakai: B33-22B, B33-22C, B33-22D, B33-22E; Keterkaitan: Pada B33-22B (Dossier Tiga Sifat), pembaca membandingkan rantai C₃, M₃, dan N₅; bekal dari B33-22A ialah pembangunan relasi habis-bagi dan isomorfisme D₁₂ ≅ C₃ × C₂. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 2: Distributive Lattices.</p>

</details>
  <details>
  <summary><h3>B. Dossier Tiga Sifat: Komplemen, Distributivitas, dan Modularitas</h3></summary>
  <p><strong>Catatan:</strong> Bedakan sifat yang diuji: kegagalan distributivitas pada M₃ tidak berarti M₃ gagal modularitas, dan kegagalan modularitas pada N₅ ditunjukkan oleh dua hasil yang berbeda pada identitas modular. Pada C₃, unsur tengah tidak berkomplemen karena tidak ada unsur yang temu dengannya menghasilkan 0 sekaligus gabung dengannya menghasilkan 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan rantai C₃, M₃, dan N₅ serta memberikan saksi mengenai komplemen, distributivitas, dan modularitas pada ketiga kisi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Bandingkan sifat rantai C₃, kisi M₃, dan kisi N₅. • Berikan saksi untuk keberadaan komplemen serta kegagalan distributivitas atau modularitas. • Nyatakan sifat yang berlaku pada masing-masing contoh tanpa menggeneralisasikannya ke semua kisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C₃ adalah rantai tiga unsur, sedangkan M₃ dan N₅ adalah kisi dengan lima unsur yang digunakan sebagai contoh untuk membandingkan sifat komplemen, distributivitas, dan modularitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada C₃, hitung temu dan gabung sebagai minimum dan maksimum. Kisi ini distributif dan modular, tetapi unsur tengahnya tidak memiliki komplemen. Pada M₃, periksa tabel operasi untuk melihat bahwa kisi ini modular dan setiap atom memiliki komplemen. Kisi ini tidak distributif; identitas distributif yang gagal menjadi saksi kegagalannya. Pada N₅, ambil a ≤ b dengan c tidak sebanding dengan a maupun b, sehingga c ∧ b = 0 dan a ∨ c = 1. Maka a ∨ (c ∧ b) = a, sedangkan (a ∨ c) ∧ b = b. Karena kedua hasil berbeda, N₅ tidak modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan C₃, M₃, dan N₅. C₃ adalah kisi distributif dan modular, tetapi tidak semua unsurnya memiliki komplemen. M₃ modular dan setiap atomnya memiliki komplemen, tetapi tidak distributif. N₅ tidak modular: untuk a ≤ b dan c yang tidak sebanding dengan a maupun b, berlaku a ∨ (c ∧ b) = a, sedangkan (a ∨ c) ∧ b = b. Latihan: Struktur mana yang menjadi contoh kisi modular tetapi tidak distributif? Kunci: M₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada perbandingan C₃, M₃, dan N₅, termasuk saksi yang menunjukkan keberadaan komplemen atau kegagalan distributivitas dan modularitas. Kesimpulan dari contoh berhingga ini tidak langsung berlaku untuk kisi lain tanpa pemeriksaan definisi dan syarat yang bersangkutan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta Batas Wilayah Teori Kisi), pembaca merangkum batas wilayah Buku 33 terhadap buku lain; bekal dari B33-22B ialah perbandingan konkret rantai C₃, M₃, dan N₅. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 5: Modular and Semimodular Lattices.</p>

</details>
  <details>
  <summary><h3>C. Dossier Kongruensi dan Hasil Bagi</h3></summary>
  <p><strong>Catatan:</strong> Agar operasi pada hasil bagi terdefinisi dengan baik, hasil operasi tidak boleh berubah kelas ketika wakilnya diganti. Pada partisi {{0, 1}, {a}}, pengambilan temu dengan a membedakan wakil 0 dan 1 karena 0 ∧ a = 0, sedangkan 1 ∧ a = a; inilah alasan spesifik partisi tersebut gagal menjadi kongruensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membentuk hasil bagi dari rantai C₃ dengan menggabungkan interval yang ditentukan, lalu menghitung kelas dan operasinya, serta menerapkannya pada kongruensi kisi pembagi.</p>

  <h4>Poin bahasan</h4>
  <p>Gabungkan interval {0, a} pada rantai C₃ menjadi satu kelas. • Hitung kelas hasil bagi beserta operasi temu dan gabungnya. • Buktikan bahwa pemetaan hasil bagi surjektif dan periksa contoh partisi yang gagal maupun kongruensi pada D₁₂.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada C₃ = {0 &lt; a &lt; 1}, gunakan partisi θ = {{0, a}, {1}}. Kelas hasil bagi adalah [0] = {0, a} dan [1] = {1}, dengan urutan [0] &lt; [1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa operasi pada kelas tidak bergantung pada wakil yang dipilih. Untuk partisi θ pada C₃, kelas-kelasnya merupakan interval, dan operasi temu serta gabung pada hasil bagi terdefinisi dengan baik. Hitung operasinya: [0] ∧ [1] = [0] dan [0] ∨ [1] = [1]. Definisikan q(0) = q(a) = [0] dan q(1) = [1]. Pemetaan q surjektif dan mempertahankan temu serta gabung. Pasangan unsur yang memiliki citra sama tepat merupakan θ, sehingga hasil bagi isomorfik dengan C₂. Tolak partisi {{0, 1}, {a}} sebagai kongruensi: 0 dan 1 berada dalam kelas yang sama, tetapi 0 ∧ a = 0 dan 1 ∧ a = a berada dalam kelas berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertama, pada C₃ = {0 &lt; a &lt; 1} dengan θ = {{0, a}, {1}}, kedua wakil di [0] memberi hasil sama saat dioperasikan dengan 1 karena 0 ∧ 1 = 0 ∈ [0] dan a ∧ 1 = a ∈ [0], serta 0 ∨ 1 = 1 ∈ [1] dan a ∨ 1 = 1 ∈ [1], sehingga C₃/θ ≅ C₂. Sebaliknya, partisi {{0, 1}, {a}} gagal menjadi kongruensi karena 0 ∧ a = 0 ∉ {a} sedangkan 1 ∧ a = a ∈ {a}. Kedua, pada kisi pembagi D₁₂ dengan d = 2ᵅ3ᵝ, relasi d φ e jika dan hanya jika α pada d sama dengan α pada e menghasilkan kelas {1, 3}, {2, 6}, dan {4, 12} yang kompatibel dengan FPB dan KPK sehingga D₁₂/φ ≅ C₃.
Latihan: Pada C₃ dengan θ = {{0, a}, {1}}, hitung [0] ∨ [a] dan pada D₁₂/φ tentukan kelas [6].
Kunci: [0] ∨ [a] = [0], dan [6] = {2, 6}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penggabungan interval {0, a} pada C₃, penghitungan kelas dan operasi hasil bagi, pemetaan surjektif yang mempertahankan temu dan gabung, penolakan partisi non-kongruensi, serta contoh kongruensi pada D₁₂. Partisi sembarang tidak otomatis menjadi kongruensi tanpa uji kompatibilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-09D, B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta Batas Wilayah Teori Kisi), pembaca merangkum batas wilayah Buku 33 terhadap buku lain; bekal dari B33-22C ialah pembentukan kisi hasil bagi melalui penggabungan interval pada C₃ dan pengujian kompatibilitas. Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 3: Congruences; B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
  <details>
  <summary><h3>D. Dossier Representasi Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Dalam enumerasi, hubungan a &lt; 1 membuat {1} bukan himpunan bawah karena himpunan itu tidak memuat a. Empat anggota himpunan kuasa P({a, 1}) mencakup {1}, sedangkan kisi himpunan bawah hanya memuat ∅, {a}, dan {a, 1}; kedua kumpulan ini tidak boleh disamakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenumerasi semua himpunan bawah dari J(C₃) = {a, 1}, dengan a &lt; 1, dan menjelaskan representasi kisi C₃ maupun D₆ melalui himpunan-himpunan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Tentukan J(C₃) = {a, 1}, dengan a &lt; 1. • Tuliskan tiga himpunan bawah dan pemetaan invers gabungnya. • Bedakan jumlah tiga himpunan bawah itu dari empat anggota himpunan kuasa atas himpunan dua unsur, lalu bandingkan dengan J(D₆).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk C₃ = {0 &lt; a &lt; 1}, unsur gabung-tak-teruraikannya adalah J(C₃) = {a, 1}. Himpunan bawah dari J(C₃) adalah himpunan bagian yang, bersama setiap unsurnya, memuat semua unsur yang lebih kecil darinya dalam urutan J(C₃).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Enumerasi himpunan bawah J(C₃): ∅, {a}, dan {a, 1}. Karena a &lt; 1, himpunan {1} saja bukan himpunan bawah. Gunakan pemetaan x ↦ {j ∈ J(C₃) : j ≤ x}. Pemetaan ini mengirim 0 ke ∅, a ke {a}, dan 1 ke {a, 1}. Pemetaan inversnya mengambil gabung setiap himpunan bawah: ∅ dikirim ke 0, {a} ke a, dan {a, 1} ke 1. Gabungan dan irisan himpunan tersebut sesuai dengan gabung dan temu pada C₃.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertama, pada C₃ = {0 &lt; a &lt; 1}, himpunan J(C₃) = {a, 1} terurut oleh a &lt; 1, sehingga O(J(C₃)) = {∅, {a}, {a, 1}} hanya memiliki tiga unsur (bukan empat seperti P({a, 1}) karena {1} bukan himpunan bawah), dan C₃ ≅ O(J(C₃)) melalui 0 ↦ ∅, a ↦ {a}, 1 ↦ {a, 1}. Kedua, pada kisi pembagi D₆ = {1, 2, 3, 6}, unsur gabung-tak-teruraikannya adalah J(D₆) = {2, 3} yang membentuk antirantai, sehingga keempat himpunan bagiannya (∅, {2}, {3}, {2, 3}) adalah himpunan bawah dan D₆ ≅ O(J(D₆)).
Latihan: Mengapa {1} bukan himpunan bawah dari J(C₃), dan apa citra 6 pada representasi D₆?
Kunci: {1} bukan himpunan bawah J(C₃) karena a &lt; 1 tetapi a ∉ {1}; citra 6 pada representasi D₆ adalah {2, 3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup penentuan J(C₃) = {a, 1} dengan a &lt; 1, enumerasi tiga himpunan bawah, pemetaan melalui unsur di bawah x, pemetaan invers berupa gabung, serta perbandingan dengan J(D₆). Jumlah himpunan bawah dari J(C₃) adalah tiga, bukan empat anggota himpunan kuasa atas J(C₃).</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta Batas Wilayah Teori Kisi), pembaca merangkum batas wilayah Buku 33 terhadap buku lain; bekal dari B33-22D ialah perhitungan J(C₃) = {a, 1} dengan a kurang dari 1 dan representasi himpunan bawahnya. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case.</p>

</details>
  <details>
  <summary><h3>E. Peta Batas Wilayah Teori Kisi</h3></summary>
  <p><strong>Catatan:</strong> Peta batas wilayah menetapkan topik mana yang menjadi bagian inti Buku 33 dan topik mana yang diserahkan ke buku lain agar tidak terjadi tumpang tindih atau klaim berlebihan. Pemakaian subgrup normal sebagai contoh kisi modular di Buku 33 hanya menguji sifat urutan dan hukum modular, bukan menggantikan teori grup penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan batas cakupan teori kisi dalam Buku 33 terhadap buku dan cabang lain—termasuk Buku 32 (Aljabar Boolean), Buku 28–31 (Teori Grup), Logika Matematika, dan Buku 37 (Kisi Geometri &amp; Kriptografi)—serta mengklasifikasikan topik konkret ke pemilik yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menginventarisasi cakupan inti Buku 33 mulai dari poset hingga Teorema Titik Tetap Tarski. • Menetapkan batas luar Buku 33 terhadap Buku 32, seri teori grup, Logika Matematika, dan Buku 37. • Mengklasifikasikan soal dan topik konkret ke buku pemiliknya tanpa memperluasnya ke rumpun lain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta pemilik wilayah membedakan topik inti (yang dibuktikan definisi dan teoremanya di Buku 33), contoh lintas-bidang (objek dari aljabar lain yang hanya dipakai sebagai ilustrasi sifat kisi), dan topik luar (materi yang secara resmi dimiliki dan dibahas tuntas pada buku atau cabang lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan cakupan inti Buku 33: poset, diagram Hasse, batas atas/bawah, kisi umum dan dualitas, subkisi, hasil kali, homomorfisme, kongruensi dan hasil bagi, keterbatasan dan komplemen, kisi distributif dan modular (termasuk sertifikat M₃ dan N₅), ideal, unsur gabung-tak-teruraikan dan gabung-prima, Teorema Representasi Birkhoff berhingga, kisi lengkap, operator penutupan, koneksi Galois monoton, dan Teorema Titik Tetap Tarski.
2. Pisahkan topik luar: (a) kesetaraan aljabar Boolean dan gelanggang Boolean serta hukum De Morgan lanjutan diserahkan ke Buku 32; (b) teori grup penuh dan klasifikasi grup diserahkan ke Buku 28–31, sedangkan kisi subgrup normal hanya diambil sebagai contoh kisi modular; (c) bentuk normal logika, kalkulus predikat, serta bilangan ordinal dan kardinal diserahkan ke Logika Matematika; (d) kisi geometri dalam ℝⁿ dan masalah kriptografi berbasis kisi (seperti vektor terpendek) diserahkan ke Buku 37.
3. Untuk setiap topik baru, uji apakah pertanyaannya menyangkut struktur urutan/kisi abstrak (Buku 33) atau sifat khusus aljabar Boolean, teori grup, logika formal, maupun geometri ℝⁿ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klasifikasikan empat tugas berikut ke pemilik yang tepat: (1) membuktikan D₁₂ distributif karena tidak memuat salinan M₃ maupun N₅ → milik Buku 33 (Bab 14 dan 22A); (2) membuktikan kesetaraan setiap aljabar Boolean dengan gelanggang Boolean berkarakteristik 2 → milik Buku 32 (bukan Buku 33); (3) memeriksa bahwa himpunan subgrup normal suatu grup berhingga memenuhi hukum modular → dibahas di Buku 33 hanya sebagai contoh konkret kisi modular, tanpa membangun teori grup; (4) mereduksi basis kisi vektor di ℝⁿ untuk analisis skema kriptografi → milik Buku 37.
Latihan: Termasuk cakupan buku manakah penentuan titik tetap terkecil dari pemetaan monoton pada kisi lengkap P(X) menggunakan batas bawah dari {Y : f(Y) ⊆ Y}?
Kunci: Milik Buku 33 (Bab 21, Teorema Titik Tetap Tarski).</p>

  <h4>Batas Cakupan</h4>
  <p>Unit penutup ini memetakan batas kepemilikan materi antara Buku 33 dan buku-buku tetangga (Buku 32, seri teori grup, Logika Matematika, dan Buku 37). Contoh lintas-bidang seperti subgrup normal hanya dipakai sebagai ilustrasi kisi dan tidak diperluas menjadi pembahasan teori grup, aljabar Boolean penuh, logika formal, maupun kriptografi kisi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-22A, B33-22B, B33-22C, B33-22D; Pemakai: tidak ada penerapan lanjutan langsung; Keterkaitan: Penutup Buku 33: unit B33-22E merangkum seluruh Dossier Kisi, Sertifikat, dan Batas Wilayah dengan membedakan cakupan Buku 33 dari Buku 32 (Aljabar Boolean), contoh subgrup normal, Logika Matematika, dan Buku 37 (Kisi Geometri), tanpa memperluasnya ke rumpun lain. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 2: Lattices and Complete Lattices dan Bab 4: Modular, Distributive and Boolean Lattices; George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts dan Bab 5: Modular and Semimodular Lattices. G. Birkhoff, Rings of Sets, Duke Mathematical Journal 3(3) (1937), DOI https://doi.org/10.1215/S0012-7094-37-00334-X; M. Doty, Birkhoff's Representation Theorem For Finite Distributive Lattices, Archive of Formal Proofs (2022), https://isa-afp.org/entries/Birkhoff_Finite_Distributive_Lattices.html; A. Lin, Fundamental Theorem for Finite Distributive Lattices, MIT OpenCourseWare 18.212 (2019), https://ocw.mit.edu/courses/18-212-algebraic-combinatorics-spring-2019/6a5b3667bc3139abefe8adabc0ada96d_MIT18_212S19_lec16.pdf.</p>
  <p><strong>Protokol verifikasi:</strong> Untuk setiap contoh hingga, enumerasikan elemen kisi, tandai elemen gabung-tak-teruraikan, bentuk seluruh himpunan bawah, lalu uji bahwa pemetaan Φ(x) = {j ∈ J(L) : j ≤ x} bersifat bijektif dan mempertahankan temu serta gabung. Nyatakan secara eksplisit bahwa teorema ini berlaku untuk kisi distributif hingga; jangan mengubahnya menjadi klaim untuk kisi tak hingga atau menyamakan semua kisi distributif dengan aljabar Boolean. Sertifikat minimal harus memuat domain, relasi urutan, daftar J(L), daftar himpunan bawah, dan dua pemeriksaan operasi.</p>

</details>
</details>
