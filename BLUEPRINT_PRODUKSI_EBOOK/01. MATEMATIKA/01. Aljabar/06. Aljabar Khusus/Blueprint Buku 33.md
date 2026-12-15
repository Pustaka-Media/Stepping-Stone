<h1>Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean</h1>
<h2>Daftar Bab Buku 33</h2>
<details>
<summary><h2>Bab 1: Himpunan terurut parsial sebelum operasi</h2></summary>
<p><strong>Catatan:</strong> Batas: buku ini membahas teori kisi dan kisi terurut hingga distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika dasar dibahas di Buku 32, ordinal serta kardinal pada Logika Matematika, dan kisi geometri untuk kriptografi di Buku 37. Diagram Hasse hanya mewakili relasi urutan, tidak menggantikan definisinya. Definisi Bab: (P, ≤) bersifat refleksif, antisimetris, dan transitif; x &lt; y berarti x ≤ y dan x ≠ y. Daftar pustaka inti: B. A. Davey &amp; H. A. Priestley, <em>Introduction to Lattices and Order</em>, ed. ke-2 (Cambridge Univ. Press, 2002); G. Grätzer, <em>Lattice Theory: Foundation</em> (Birkhäuser, 2011); A. Tarski, "A lattice-theoretical fixpoint theorem and its applications", <em>Pacific Journal of Mathematics</em> 5(2), 285-309 (1955).</p>
<details>
<summary><h3>A. Menguji tiga aksioma urutan</h3></summary>
<p><strong>Catatan:</strong> Syarat bilangan positif penting dalam pembuktian antisimetri untuk relasi pembagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membedakan refleksivitas, antisimetri, dan transitivitas serta menemukan pasangan atau tiga unsur yang menunjukkan kegagalan aksioma pada suatu relasi.</p>
<h4>Poin bahasan</h4>
<p>Membedakan tiga aksioma relasi urutan. • Menemukan pasangan atau tiga unsur yang menggagalkan aksioma. • Menetapkan himpunan pembawa relasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan terurut parsial (poset) adalah pasangan (P,≤) dengan relasi ≤ yang refleksif, antisimetris, dan transitif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa refleksivitas dengan menguji apakah setiap unsur berelasi dengan dirinya sendiri. 2. Periksa antisimetri dengan mencari a dan b berbeda yang memenuhi a≤b serta b≤a. Untuk bilangan bulat positif dengan relasi pembagian, a∣b dan b∣a mengakibatkan a=b. 3. Periksa transitivitas: untuk setiap pasangan a≤b dan b≤c, pastikan a≤c juga berlaku (pada relasi pembagian, a∣b dan b∣c menjamin a∣c).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P={1,2,3,6} dengan relasi a≤b jika a membagi b, berlaku 2≤6 dan 3≤6. Setiap a membagi dirinya sendiri; jika bilangan positif a membagi b dan b membagi a, maka a=b; dan jika a membagi b serta b membagi c, maka a membagi c. Jadi relasi tersebut merupakan urutan parsial. Sebaliknya, pada bilangan bulat tak nol, 1∣−1 dan −1∣1, tetapi 1≠−1, sehingga antisimetri gagal. Latihan: Apakah relasi membagi pada {1,2,4,8} merupakan urutan parsial? Kunci: Ya, karena relasi itu refleksif, antisimetris, dan transitif pada himpunan tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Membahas relasi pembagian pada bilangan bulat positif dan contoh kegagalan antisimetri pada bilangan bulat tak nol.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-01B, B33-01C, B33-01D. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>B. Unsur sebanding dan rantai</h3></summary>
<p><strong>Catatan:</strong> Ketidaksebandingan satu pasangan cukup untuk menunjukkan bahwa seluruh poset bukan urutan total, tetapi tidak cukup untuk menyatakan bahwa semua himpunan bagiannya bukan rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menguji apakah dua unsur saling sebanding, menentukan apakah suatu himpunan bagian merupakan rantai, dan membedakan urutan parsial dari urutan total.</p>
<h4>Poin bahasan</h4>
<p>Menguji apakah x≤y atau y≤x. • Menentukan apakah setiap pasangan dalam suatu himpunan bagian sebanding. • Membedakan urutan parsial dan urutan total.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam poset (P,≤), dua unsur x dan y sebanding jika x≤y atau y≤x. Rantai adalah himpunan bagian yang setiap dua anggotanya sebanding.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk dua unsur a dan b, uji apakah a membagi b atau b membagi a. Jika keduanya tidak berlaku, a dan b tidak sebanding. 2. Untuk menguji suatu himpunan bagian sebagai rantai, lakukan pemeriksaan tersebut terhadap setiap pasangan anggotanya. 3. Untuk membedakan urutan parsial dari urutan total, cari minimal satu pasangan tak sebanding (misalnya 2 dan 3 pada D₁₂); keberadaannya membuktikan poset bukan urutan total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, 2 dan 3 tidak sebanding karena 2 tidak membagi 3 dan 3 tidak membagi 2. Himpunan {1,2,4,12} merupakan rantai karena setiap dua anggotanya sebanding. Rantai maksimal pada poset tersebut antara lain {1,2,4,12} dan {1,3,6,12}. Latihan: Apakah {1,2,6} merupakan rantai? Kunci: Ya, karena 1∣2 dan 2∣6, sehingga setiap pasangan anggotanya sebanding.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan himpunan pembagi positif 12 dengan relasi pembagian.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-01A. Dipakai pada B33-01C, B33-01D, B33-01E. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>C. Unsur minimal bukan terkecil</h3></summary>
<p><strong>Catatan:</strong> Ketiadaan unsur yang lebih kecil secara ketat hanya membuktikan bahwa suatu unsur minimal; hal itu tidak membuktikan bahwa unsur tersebut berada di bawah semua anggota poset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membedakan unsur minimal dari unsur terkecil dan memberikan contoh poset yang memiliki dua unsur minimal.</p>
<h4>Poin bahasan</h4>
<p>Membedakan unsur yang tidak memiliki unsur lebih kecil secara ketat dari unsur yang berada di bawah semua unsur. • Menentukan beberapa unsur minimal dalam satu poset. • Menjelaskan bahwa unsur terkecil, jika ada, bersifat tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam poset (P,≤), unsur x disebut minimal jika tidak ada y∈P dengan y&lt;x. Unsur x disebut terkecil jika x≤y untuk setiap y∈P. Setiap unsur terkecil adalah minimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk menguji apakah x minimal, periksa apakah ada unsur y∈P yang memenuhi y&lt;x. Jika tidak ada, x minimal. 2. Untuk menguji apakah x terkecil, periksa apakah x≤y berlaku untuk setiap y∈P. 3. Jika x dan y sama-sama unsur terkecil, maka x≤y dan y≤x; menurut antisimetri, x=y, sehingga unsur terkecil bersifat tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil P={a,b,c} dengan a&lt;c dan b&lt;c, sedangkan a dan b tidak sebanding. Tidak ada unsur di bawah a atau b, sehingga keduanya minimal. Tidak ada unsur yang berada di bawah semua anggota P, jadi P tidak memiliki unsur terkecil, walaupun c merupakan unsur terbesar. Latihan: Tambahkan unsur d dengan d&lt;a dan d&lt;b, serta pertahankan relasi transitif. Kunci: d menjadi unsur terkecil karena d berada di bawah a, b, dan c. d juga menjadi satu-satunya unsur minimal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi unsur minimal dan unsur terkecil dalam poset, dengan contoh berhingga yang hubungan urutannya dinyatakan secara eksplisit.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-01A, B33-01B. Dipakai pada B33-01D. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>D. Relasi penutup dan diagram Hasse</h3></summary>
<p><strong>Catatan:</strong> Penempatan unsur pada diagram harus mencerminkan arah urutan, bukan jarak numerik antarunsur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan relasi penutup dalam poset berhingga, menggambarkannya dengan diagram Hasse, dan memperoleh kembali relasi urutan melalui lintasan.</p>
<h4>Poin bahasan</h4>
<p>Menentukan pasangan unsur tanpa perantara. • Menggambarkan relasi penutup tanpa loop atau busur transitif. • Memulihkan relasi ketat melalui lintasan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam poset berhingga (P,≤), relasi ketat x&lt;y berarti x≤y dan x≠y. Unsur y menutupi x, ditulis x≺y, jika x&lt;y dan tidak ada z∈P yang memenuhi x&lt;z&lt;y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Daftar semua pasangan x&lt;y dalam poset. 2. Untuk setiap pasangan, periksa apakah ada z dengan x&lt;z&lt;y. Pertahankan pasangan x≺y hanya jika tidak ada unsur perantara. 3. Gambar unsur dan busur untuk setiap relasi penutup, tanpa loop refleksif atau busur transitif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, relasi penutupnya adalah 1≺2, 1≺3, 2≺4, 2≺6, 3≺6, 4≺12, dan 6≺12. Relasi 1&lt;4 bukan relasi penutup karena 2 berada di antaranya, dengan 1&lt;2&lt;4. Latihan: Apakah 2≺6? Kunci: Ya, karena tidak ada pembagi 12 yang berada ketat di antara 2 dan 6 menurut urutan membagi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas relasi penutup pada poset berhingga dan pembacaan diagram Hasse, dengan contoh pada pembagi positif 12.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-01A, B33-01B, B33-01C. Dipakai pada B33-16B. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>E. Isomorfisme urutan</h3></summary>
<p><strong>Catatan:</strong> Kebijektifan hanya menjamin bahwa setiap unsur pada poset tujuan memiliki tepat satu prapeta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat memeriksa apakah suatu bijeksi mempertahankan dan mencerminkan urutan serta menentukan apakah bijeksi monoton merupakan isomorfisme urutan.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa kebijektifan dan pelestarian urutan. • Memeriksa apakah pemetaan invers monoton. • Membedakan bijeksi monoton dari isomorfisme urutan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan f dari poset A ke poset B disebut monoton jika x≤y di A mengakibatkan f(x)≤f(y) di B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa apakah f merupakan bijeksi dari poset asal ke poset tujuan. 2. Uji apakah setiap hubungan x≤y pada poset asal menghasilkan f(x)≤f(y) pada poset tujuan. 3. Uji apakah implikasi sebaliknya juga berlaku, atau periksa kemotonan f⁻¹.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada A={p,q}, dengan p dan q tidak sebanding, serta B={0,1} dengan 0&lt;1, tetapkan f(p)=0 dan f(q)=1. Pemetaan ini bijektif dan monoton karena di A tidak ada pasangan berbeda yang hubungan urutannya harus dipertahankan. Namun, inversnya tidak monoton: 0&lt;1, sedangkan p dan q tidak sebanding. Jadi f bukan isomorfisme urutan. Latihan: Apakah pemetaan bijektif g dari rantai {0,1}, dengan 0&lt;1, ke anti-rantai {p,q}, dengan g(0)=p dan g(1)=q, monoton? Kunci: Tidak, karena 0≤1 tetapi p tidak ≤q.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menguji pemetaan antara poset melalui kebijektifan dan pelestarian urutan, dengan contoh poset beranggota dua.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-01A, B33-01B. Dipakai pada B33-04D. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Batas atas dan batas atas terkecil</h2></summary>
<p><strong>Catatan:</strong> Batas atas terkecil lebih kuat daripada sekadar unsur maksimal pada himpunan batas atas. Definisi Bab: Ub(S) = {u : s ≤ u untuk semua s ∈ S}; sup S adalah unsur terkecil di Ub(S), sedangkan inf didefinisikan secara dual. Batas Bab: keberadaan batas harus diperiksa, bukan diasumsikan otomatis karena berhingga.</p>
<details>
<summary><h3>A. Menghitung himpunan batas atas</h3></summary>
<p><strong>Catatan:</strong> Suatu unsur hanya termasuk Ub(S) jika memenuhi syarat terhadap setiap anggota S, bukan hanya sebagian anggotanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat memeriksa setiap kandidat batas atas bagi beberapa unsur dan mencatat seluruh himpunan batas atasnya.</p>
<h4>Poin bahasan</h4>
<p>Menguji semua kandidat terhadap setiap unsur yang diberikan. • Mencatat seluruh batas atas yang ditemukan. • Membedakan batas atas dari unsur dalam himpunan yang diuji.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk S⊆P dalam poset (P,≤), himpunan batas atas S adalah Ub(S)={u∈P:s≤u untuk setiap s∈S}. Batas atas terkecil, jika ada, disebut supremum S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Daftar semua unsur P sebagai kandidat batas atas. 2. Untuk setiap kandidat u, periksa apakah s≤u berlaku bagi setiap s∈S. Catat kandidat yang memenuhi semua syarat. 3. Jika diminta supremum, bandingkan semua unsur dalam Ub(S) dan tentukan apakah ada yang berada di bawah semua anggota Ub(S).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P={1,2,3,4,6,12} dengan relasi membagi, batas atas {2,3} adalah unsur yang habis dibagi 2 dan 3, yaitu {6,12}. Karena 6∣12, 6 merupakan batas atas terkecil, sehingga sup{2,3}=6. Unsur 2 dan 3 bukan batas atas bagi {2,3}. Latihan: Tentukan sup{4,6} pada P yang sama. Kunci: Batas atasnya hanya 12, sehingga sup{4,6}=12.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan definisi batas atas pada poset dan menghitungnya secara khusus pada himpunan pembagi positif 12 dengan urutan membagi.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-02B, B33-02C, B33-02D. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>B. Ketunggalan batas atas terkecil</h3></summary>
<p><strong>Catatan:</strong> Argumen antisimetri baru dapat digunakan setelah kedua calon terbukti memenuhi definisi batas atas terkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa batas atas terkecil suatu himpunan, jika ada, bersifat tunggal tanpa menganggap keberadaannya.</p>
<h4>Poin bahasan</h4>
<p>Menurunkan u≤v jika u dan v sama-sama batas atas terkecil. • Menerapkan antisimetri untuk memperoleh u=v. • Memisahkan pembuktian ketunggalan dari pembuktian keberadaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam poset (P,≤), batas atas terkecil S adalah unsur u∈P yang merupakan batas atas S dan memenuhi u≤w untuk setiap batas atas w dari S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Anggap u dan v sama-sama batas atas terkecil S. Karena v merupakan batas atas S dan u terkecil di antara batas atas, simpulkan u≤v. 2. Karena u juga merupakan batas atas S dan v terkecil di antara batas atas, simpulkan v≤u. 3. Gunakan antisimetri untuk menyimpulkan u=v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada poset pembagi 12 dengan urutan membagi, batas atas {2,3} adalah {6,12}. Karena 6∣12, batas atas terkecilnya adalah 6. Secara umum, jika u dan v sama-sama batas atas terkecil, maka u≤v dan v≤u, sehingga u=v oleh antisimetri. Latihan: Tentukan supremum {3,4} pada poset yang sama. Kunci: Batas atasnya hanya 12, jadi sup{3,4}=12.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membuktikan ketunggalan batas atas terkecil dalam poset dan menerapkannya pada himpunan pembagi positif 12 dengan urutan membagi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-02A. Dipakai pada B33-02C, B33-02D, B33-02E. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>C. Batas bawah terbesar</h3></summary>
<p><strong>Catatan:</strong> Untuk menjadi batas bawah, suatu kandidat harus berada di bawah setiap unsur dalam himpunan yang diuji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan batas bawah suatu himpunan dengan membalik ketaksamaan dan memilih batas bawah terbesar jika ada.</p>
<h4>Poin bahasan</h4>
<p>Menguji syarat batas bawah untuk setiap unsur yang diberikan. • Menentukan unsur terbesar di antara semua batas bawah. • Menerapkan ketunggalan batas bawah terbesar secara dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk S⊆P dalam poset (P,≤), batas bawah S adalah unsur l∈P yang memenuhi l≤s untuk setiap s∈S. Himpunan semua batas bawah S ditulis Lb(S).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Daftar unsur P sebagai kandidat batas bawah. 2. Untuk setiap kandidat l, periksa apakah l≤s berlaku bagi setiap s∈S; catat semua kandidat yang memenuhi syarat. 3. Bandingkan seluruh anggota Lb(S) dan pilih g yang memenuhi l≤g untuk setiap l∈Lb(S). Jika ada, g adalah infimum S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan pembagi 12 dengan urutan membagi, batas bawah {4,6} adalah {1,2}. Karena 1∣2, batas bawah terbesar adalah 2, sehingga inf{4,6}=2. Latihan: Tentukan inf{4,12}. Kunci: Batas bawahnya adalah {1,2,4}; batas bawah terbesar adalah 4, sehingga inf{4,12}=4.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan definisi batas bawah dan infimum pada poset, dengan perhitungan khusus pada pembagi positif 12 berurutan menurut pembagian.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-02A, B33-02B. Dipakai pada B33-02D, B33-02E. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>D. Batas himpunan bagian kosong</h3></summary>
<p><strong>Catatan:</strong> Saat menerapkan hasil ini, pastikan himpunan kosong dipandang sebagai bagian dari poset P yang sedang dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menjelaskan bahwa setiap unsur dalam poset merupakan batas atas dan batas bawah bagi himpunan kosong, serta bahwa supremum himpunan kosong adalah unsur terkecil dan infimumnya adalah unsur terbesar jika unsur-unsur tersebut ada.</p>
<h4>Poin bahasan</h4>
<p>Kondisi universal yang melibatkan semua unsur himpunan kosong berlaku secara vakum. • Supremum ∅ adalah unsur terkecil dalam P, jika unsur terkecil itu ada. • Infimum ∅ adalah unsur terbesar dalam P, jika unsur terbesar itu ada.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk poset P dan S=∅⊆P, batas atas S adalah unsur u∈P yang memenuhi s≤u untuk setiap s∈S, sedangkan batas bawah S adalah unsur l∈P yang memenuhi l≤s untuk setiap s∈S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa syarat batas atas: setiap u∈P memenuhi s≤u untuk semua s∈∅. Karena tidak ada s yang perlu diperiksa, Ub(∅)=P. 2) Periksa syarat batas bawah: setiap l∈P memenuhi l≤s untuk semua s∈∅. Karena tidak ada s yang perlu diperiksa, Lb(∅)=P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai P={0&lt;1}, setiap unsur memenuhi pernyataan “untuk semua s∈∅, s≤u” dan “untuk semua s∈∅, u≤s” secara vakum. Jadi Ub(∅)=Lb(∅)=P, sup∅=0 (unsur terkecil), dan inf∅=1 (unsur terbesar). Latihan: Pada antirantai {a,b}, apakah sup∅ ada? Kunci: Tidak, karena tidak ada unsur terkecil.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kondisi batas atas dan batas bawah bagi himpunan kosong, serta hubungan sup∅ dengan unsur terkecil dan inf∅ dengan unsur terbesar.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-02A, B33-02B, B33-02C. Dipakai pada B33-02E. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
<details>
<summary><h3>E. Poset tanpa gabung</h3></summary>
<p><strong>Catatan:</strong> Ketika memakai pasangan sebagai sertifikat, periksa seluruh batas atasnya dan pastikan tidak ada satu pun yang lebih kecil daripada atau sama dengan semua batas atas lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menunjukkan bahwa suatu poset tidak memiliki gabung dengan memilih dua unsur yang batas-batas atasnya tidak memiliki unsur terkecil, lalu menggunakan pasangan itu sebagai sertifikat.</p>
<h4>Poin bahasan</h4>
<p>Memilih unsur a dan b dengan batas-batas atas yang tidak sebanding. • Menunjukkan bahwa batas atas pasangan tersebut tidak memiliki batas atas terkecil. • Menggunakan pasangan itu sebagai sertifikat bahwa poset bukan kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gabung a dan b adalah batas atas terkecil bagi {a,b}, jika batas atas terkecil tersebut ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan semua batas atas bagi pasangan yang dipilih. Untuk contoh ini, Ub({a,b})={c,d}. 2) Periksa apakah ada satu batas atas yang lebih kecil daripada atau sama dengan semua batas atas lainnya. Karena c dan d tidak sebanding, tidak ada batas atas terkecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil P={a,b,c,d} dengan a&lt;c, a&lt;d, b&lt;c, dan b&lt;d; tidak ada relasi lain di antara unsur berbeda. Batas atas {a,b} ialah {c,d}. Karena c dan d tidak sebanding, tidak ada batas atas terkecil; gabung a dan b tidak ada. Satu pasangan ini menjadi sertifikat bahwa P bukan kisi. Latihan: Tambahkan relasi c&lt;d. Kunci: gabung(a,b)=c.</p>
<h4>Batas Cakupan</h4>
<p>Membahas cara menunjukkan ketiadaan gabung melalui satu pasangan yang batas-batas atasnya tidak memiliki unsur terkecil.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-02A, B33-02B, B33-02C. Dipakai pada B33-03A. Sumber: Davey &amp; Priestley (2002) Bab 1.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Definisi kisi dan contoh utama</h2></summary>
<p><strong>Catatan:</strong> Setiap pasangan unsur harus memiliki temu dan gabung, dan kedua operasi mengikuti relasi urutan. Definisi Bab: L tak kosong adalah kisi bila a ∧ b = inf{a, b} dan a ∨ b = sup{a, b} ada untuk semua a, b ∈ L. Batas Bab: gabung bukan otomatis penjumlahan biasa dan temu bukan otomatis perkalian biasa.</p>
<details>
<summary><h3>A. Menguji kisi berhingga</h3></summary>
<p><strong>Catatan:</strong> Saat menguji poset berhingga, jangan hanya memeriksa beberapa pasangan: syarat menjadi kisi berlaku bagi setiap pasangan unsur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menguji apakah poset berhingga merupakan kisi dengan memeriksa temu dan gabung setiap pasangan, serta membedakan kisi Boolean B₂ yang memiliki empat unsur dari kisi berlian M₃ yang memiliki lima unsur.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa keberadaan temu dan gabung untuk setiap pasangan unsur. • Mengenali B₂=P({p,q}) sebagai kisi Boolean dengan empat unsur. • Membedakan B₂ dari M₃, yaitu kisi berlian dengan lima unsur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi tak kosong L adalah poset yang setiap pasangan a,b∈L memiliki temu a∧b=inf{a,b} dan gabung a∨b=sup{a,b}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftarkan setiap pasangan unsur dalam poset berhingga yang diperiksa. 2) Untuk setiap pasangan, tentukan apakah ada batas bawah terbesar dan batas atas terkecil. Jika keduanya ada untuk semua pasangan, poset itu merupakan kisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kisi Boolean B₂=P({p,q}) memiliki tepat empat unsur, yaitu ∅, {p}, {q}, dan {p,q}; operasi temunya adalah irisan dan operasi gabungnya adalah gabungan. Untuk {p} dan {q}, temunya ∅ dan gabungnya {p,q}. Jangan menyebut B₂ sebagai M₃: M₃ adalah kisi berlian dengan lima unsur. Latihan: Berapa banyak unsur pada B₂ dan M₃? Kunci: B₂ memiliki empat unsur, sedangkan M₃ memiliki lima unsur.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengujian keberadaan temu dan gabung bagi setiap pasangan pada poset berhingga, pengenalan B₂=P({p,q}) sebagai kisi dengan empat unsur, serta pembedaan B₂ dari M₃ yang memiliki lima unsur.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-02E. Dipakai pada B33-03B, B33-03C, B33-03D. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>B. Kisi berbentuk rantai</h3></summary>
<p><strong>Catatan:</strong> Periksa bahwa pasangan yang digunakan memang berada dalam rantai, sebab pembuktian bahwa nilai minimum dan maksimum menjadi temu dan gabung bergantung pada keterbandingan setiap dua unsur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan temu dan gabung setiap pasangan pada rantai menggunakan nilai minimum dan maksimum, lalu membuktikan bahwa rantai tersebut merupakan kisi.</p>
<h4>Poin bahasan</h4>
<p>Menentukan temu dan gabung dengan nilai minimum dan maksimum. • Membuktikan bahwa hasil tersebut memenuhi syarat batas bawah terbesar dan batas atas terkecil. • Menyimpulkan bahwa setiap rantai merupakan kisi untuk setiap pasangan yang diperiksa, termasuk C=ℤ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rantai C adalah poset yang setiap dua unsurnya dapat dibandingkan. Untuk x≤y dalam C, temu kedua unsur adalah min(x,y)=x dan gabungnya adalah max(x,y)=y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil pasangan x,y∈C. Karena C adalah rantai, keduanya dapat dibandingkan; misalkan x≤y. 2) Tetapkan x∧y=min(x,y)=x dan x∨y=max(x,y)=y. 3) Verifikasi bahwa setiap batas bawah pasangan bernilai ≤x dan setiap batas atas bernilai ≥y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, temu dua unsur adalah nilai yang lebih kecil dan gabungnya nilai yang lebih besar. Maka a∧1=a dan a∨1=1; untuk 0 dan a diperoleh 0∧a=0 serta 0∨a=a. Setiap pasangan memiliki kedua batas tersebut, sehingga C₃ adalah kisi. Contoh lain: ℤ dengan urutan biasa merupakan kisi karena setiap pasangan memiliki nilai minimum dan maksimum, meskipun ℤ tidak memiliki unsur terkecil maupun unsur terbesar. Latihan: Hitung 0∨1 dan a∧a. Kunci: 1 dan a.</p>
<h4>Batas Cakupan</h4>
<p>Membahas rantai dengan urutan yang membuat setiap pasangan unsur dapat dibandingkan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03A. Dipakai pada B33-03C. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>C. Kisi pembagi bilangan bulat positif</h3></summary>
<p><strong>Catatan:</strong> Pada urutan membagi, arah perbandingan ditentukan oleh keterbagian, bukan oleh urutan biasa bilangan bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan FPB sebagai pembagi bersama terbesar dan KPK sebagai kelipatan bersama terkecil, serta memeriksa ketertutupan himpunan pembagi-pembagi N terhadap kedua operasi tersebut.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan FPB sebagai pembagi bersama terbesar dan KPK sebagai kelipatan bersama terkecil. • Membatasi pembahasan pada himpunan pembagi-pembagi N dengan urutan membagi. • Memastikan hasil FPB dan KPK tetap berada dalam himpunan pembagi yang diperiksa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada himpunan bilangan bulat positif dengan urutan membagi, temu dua bilangan a dan b adalah FPB(a,b), sedangkan gabungnya adalah KPK(a,b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan FPB(a,b). Pastikan FPB(a,b) membagi a dan b serta setiap pembagi bersama a dan b membagi FPB(a,b). 2) Tentukan KPK(a,b). Pastikan KPK(a,b) merupakan kelipatan a dan b serta membagi setiap kelipatan bersama keduanya. 3) Jika a,b∣N, periksa bahwa FPB(a,b)∣N dan KPK(a,b)∣N.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada D₁₂={1,2,3,4,6,12} dengan urutan membagi, temu adalah FPB dan gabung adalah KPK. Untuk 4 dan 6, FPB(4,6)=2 dan KPK(4,6)=12; keduanya berada di D₁₂. Latihan: Hitung 2∧3 dan 2∨3 pada D₁₂. Kunci: 1 dan 6.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kisi pembagi D_N dengan urutan membagi, penggunaan FPB dan KPK sebagai temu dan gabung, serta pemeriksaan bahwa hasil operasinya tetap menjadi pembagi N.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03A, B33-03B. Dipakai pada B33-22A. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>D. Kisi subruang vektor</h3></summary>
<p><strong>Catatan:</strong> Selalu nyatakan ruang vektor ambien V karena pengertian subruang dan batas yang dibahas bergantung pada ruang tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan temu subruang sebagai irisan dan gabung subruang sebagai jumlah subruang, serta menjelaskan mengapa gabungan biasa umumnya bukan subruang.</p>
<h4>Poin bahasan</h4>
<p>Menentukan irisan sebagai batas bawah terbesar bagi subruang. • Menentukan jumlah subruang sebagai batas atas terkecil dan menyebutkan ruang vektor ambiennya. • Membedakan rentang gabungan subruang dari gabungan himpunan biasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang U,W≤V dalam ruang vektor ambien V, temu U dan W adalah U∩W, yaitu subruang terbesar yang termuat dalam U dan W.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan U∩W. Irisan ini termuat dalam U dan W serta memuat setiap subruang yang termuat dalam keduanya, sehingga menjadi batas bawah terbesar. 2) Tentukan U+W=span(U∪W).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam V=ℚ², tetapkan U=span{(1,0)} dan W=span{(0,1)}. Irisannya hanya {(0,0)}, sehingga U∧W={0}; jumlah U+W=ℚ², sehingga U∨W=ℚ². Gabungan himpunan U∪W bukan subruang karena (1,0)+(0,1)=(1,1) tidak berada di U maupun W. Latihan: Tentukan temu dan gabung dua garis yang sama. Kunci: Keduanya adalah garis itu sendiri.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku untuk subruang U dan W dalam ruang vektor ambien V.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03A. Dipakai pada B33-13C. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Himpunan kuasa sebagai contoh urutan</h3></summary>
<p><strong>Catatan:</strong> Untuk memastikan bahwa irisan dan gabungan benar-benar merupakan temu dan gabung, gunakan urutan inklusi dan periksa sifat batasnya, bukan hanya operasi pada unsur-unsurnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan urutan inklusi pada himpunan kuasa untuk menentukan temu sebagai irisan dan gabung sebagai gabungan.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan inklusi sebagai urutan pada himpunan kuasa. • Menentukan temu melalui irisan dan gabung melalui gabungan. • Merujuk struktur Boolean pada Buku 32 tanpa membuktikan ulang sifat komplemen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan X, himpunan kuasa P(X) adalah himpunan semua bagian dari X yang diurutkan menurut inklusi. Bagi A,B⊆X, temu A dan B adalah A∩B, sedangkan gabungnya adalah A∪B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan inklusi untuk memeriksa bahwa A∩B termuat dalam A dan B. Setiap bagian X yang termuat dalam A dan B juga termuat dalam A∩B, sehingga irisan merupakan temu. 2) Periksa bahwa A dan B termuat dalam A∪B.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), urutan inklusi memberi {1}∧{2}=∅ dan {1}∨{2}={1,2}. Untuk pasangan {1} dan {1,2}, temunya {1} dan gabungnya {1,2}. Operasi ini adalah irisan dan gabungan himpunan. Latihan: Tentukan temu {2} dan {1,2}. Kunci: {2}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas urutan inklusi pada P(X), penentuan temu melalui irisan, dan penentuan gabung melalui gabungan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03A. Dipakai pada B33-18B. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Hukum aljabar kisi dan rekonstruksi urutan</h2></summary>
<p><strong>Catatan:</strong> Operasi aljabar dan relasi urutan saling menentukan secara tunggal. Definisi Bab: ∧ dan ∨ bersifat komutatif, asosiatif, idempoten, serta memenuhi hukum penyerapan; a ≤ b jika dan hanya jika a ∧ b = a. Batas Bab: hukum distributif tidak disyaratkan bagi semua kisi umum.</p>
<details>
<summary><h3>A. Hukum komutatif dan idempoten</h3></summary>
<p><strong>Catatan:</strong> Keunikan batas hanya dapat digunakan setelah keberadaan batas bawah terbesar atau batas atas terkecil dipastikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan hukum komutatif dan idempoten untuk temu dan gabung dengan menggunakan keunikan batas bawah terbesar dan batas atas terkecil.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan keunikan batas untuk membuktikan komutativitas pada pasangan yang urutan masukannya ditukar. • Menggunakan pasangan berunsur sama untuk membuktikan hukum idempoten. • Membuktikan kedua hukum dari sifat batas, bukan dari analogi aritmetika.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi, operasi temu ∧ dan gabung ∨ bersifat komutatif, asosiatif, dan idempoten, serta memenuhi hukum absorpsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Menukar a dan b tidak mengubah himpunan batas bawah ataupun batas atas pasangan tersebut. Karena batas bawah terbesar dan batas atas terkecil masing-masing unik, diperoleh a∧b=b∧a dan a∨b=b∨a. 2) Untuk hukum idempoten, a adalah batas bawah dan batas atas dari {a}; setiap batas bawah x memenuhi x≤a dan setiap batas atas y memenuhi a≤y, sehingga a∧a=a dan a∨a=a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada D₁₂, operasi gabung komutatif dan idempoten: 2∨3=KPK(2,3)=6=3∨2, serta 4∨4=4. Operasi temu juga idempoten: 6∧6=6. Latihan: Hitung 3∧2 dan 3∧3. Kunci: 1 dan 3.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membuktikan komutativitas dan hukum idempoten untuk temu dan gabung menggunakan keunikan batas bawah terbesar dan batas atas terkecil.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-04B, B33-04C, B33-04D. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>B. Sifat asosiatif temu dan gabung</h3></summary>
<p><strong>Catatan:</strong> Untuk menggunakan argumen keunikan, pastikan kedua ekspresi benar-benar merupakan batas atas terkecil bagi tripel yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa kedua pengelompokan operasi gabung memiliki batas atas terkecil yang sama untuk suatu tripel dan, berdasarkan keunikan batas tersebut, kedua hasilnya sama.</p>
<h4>Poin bahasan</h4>
<p>Kedua pengelompokan operasi gabung memiliki batas atas terkecil yang sama untuk suatu tripel. • Keunikan batas atas terkecil menjamin kesamaan kedua hasil pengelompokan. • Pernyataan dual berlaku untuk operasi temu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi, batas atas terkecil dari {a,b,c} adalah unsur terkecil yang merupakan batas atas bagi ketiga unsur tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tunjukkan bahwa batas atas bagi (a∨b)∨c tepat merupakan batas atas bagi a, b, dan c. 2) Tunjukkan bahwa a∨(b∨c) juga merupakan batas atas terkecil bagi himpunan {a,b,c}. Karena batas atas terkecil bersifat unik, diperoleh (a∨b)∨c=a∨(b∨c).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, hitung (0∨a)∨1=a∨1=1 dan 0∨(a∨1)=0∨1=1. Kedua pengelompokan mempunyai batas atas terkecil yang sama, yaitu 1. Secara umum, kedua ekspresi merupakan batas atas terkecil dari {x,y,z}, sehingga sama berdasarkan keunikan. Latihan: hitung (1∧a)∧0 dan 1∧(a∧0). Kunci: keduanya 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kesamaan batas atas terkecil bagi tiga unsur dalam kedua pengelompokan operasi gabung, penggunaan keunikan batas tersebut, dan pernyataan dual untuk operasi temu.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-04A. Dipakai pada B33-04C, B33-04D, B33-04E. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>C. Hukum penyerapan dari pertidaksamaan</h3></summary>
<p><strong>Catatan:</strong> Contoh pada kisi pembagi 12 menggunakan FPB sebagai temu dan KPK sebagai gabung; karena itu, perhitungan tersebut bergantung pada urutan pembagian dan himpunan pembagi yang dimaksud.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan hubungan a∧b≤a dan prinsip dualnya untuk membuktikan hukum penyerapan melalui operasi gabung dan temu.</p>
<h4>Poin bahasan</h4>
<p>Operasi temu memenuhi a∧b≤a. • Menggabungkan a dengan a∧b menghasilkan a. • Pernyataan dual berlaku untuk operasi temu dan gabung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi, berlaku a∧b≤a≤a∨b. Hukum penyerapan menyatakan bahwa a∧(a∨b)=a dan a∨(a∧b)=a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena a≤a∨b, unsur a merupakan batas bawah bagi a dan a∨b. Batas bawah terbesar keduanya adalah a, sehingga a∧(a∨b)=a. 2) Karena a∧b≤a, unsur a merupakan batas atas bagi a dan a∧b. Batas atas terkecil keduanya adalah a, sehingga a∨(a∧b)=a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi pembagi 12, 2∧3=FPB(2,3)=1. Maka 2∨(2∧3)=KPK(2,1)=2, sesuai hukum penyerapan. Secara dual, 2∧(2∨3)=FPB(2,6)=2. Latihan: hitung 4∨(4∧6) dan 4∧(4∨6). Kunci: keduanya 4.</p>
<h4>Batas Cakupan</h4>
<p>Membahas hubungan a∧b≤a, hukum a∨(a∧b)=a, serta bentuk dual a∧(a∨b)=a.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-04A, B33-04B. Dipakai pada B33-04D, B33-04E. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>D. Menurunkan urutan dari hukum aljabar</h3></summary>
<p><strong>Catatan:</strong> Relasi a≤b jika dan hanya jika a∧b=a baru dapat diperlakukan sebagai urutan setelah sifat refleksif, antisimetris, dan transitif dibuktikan dari hukum operasi yang berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan refleksivitas, antisimetris, dan transitivitas relasi a∧b=a, menggunakan hukum penyerapan untuk memperoleh kriteria melalui operasi gabung, serta memulihkan operasi batas dari relasi tersebut.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan refleksivitas, antisimetris, dan transitivitas relasi a∧b=a. • Menggunakan hukum penyerapan untuk memperoleh kriteria relasi melalui operasi gabung. • Memulihkan batas bawah dan batas atas dari operasi yang digunakan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Relasi didefinisikan dengan a≤b jika dan hanya jika a∧b=a. Notasi lokalnya adalah a≤b jika dan hanya jika a∧b=a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Refleksivitas mengikuti idempotensi, yaitu x∧x=x. 2) Untuk antisimetris, jika x∧y=x dan y∧x=y, komutativitas memberi x=y. 3) Untuk transitivitas, jika x∧y=x dan y∧z=y, asosiativitas memberi x∧z=(x∧y)∧z=x∧(y∧z)=x∧y=x. 4) Hukum penyerapan memberikan kriteria dual melalui operasi gabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan x≤y jika x∧y=x. Refleksivitas mengikuti x∧x=x. Jika x∧y=x dan y∧x=y, komutativitas memberi x=y. Jika x∧y=x dan y∧z=y, asosiativitas memberi x∧z=(x∧y)∧z=x∧(y∧z)=x∧y=x; jadi transitif. Latihan: apakah a≤1 menurut definisi? Kunci: ya, sebab a∧1=a.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan meliputi pembuktian tiga sifat relasi yang didefinisikan oleh a∧b=a, kriteria dual melalui gabung yang diperoleh dengan hukum penyerapan, dan pemulihan batas bawah dari operasi temu.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-01E, B33-04A, B33-04B. Dipakai pada B33-04E. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Kemonotonan operasi kisi</h3></summary>
<p><strong>Catatan:</strong> Dalam contoh pada D₁₂, kesamaan 2∧4=6∧4 terjadi karena kedua hasilnya 2, sedangkan untuk operasi gabung diperoleh ketaksamaan ketat 4&lt;12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan monotonisitas operasi temu dan gabung pada kisi dari pelestarian operasi oleh suatu peta antar-kisi.</p>
<h4>Poin bahasan</h4>
<p>Jika a≤b, maka a∧c≤b∧c dan a∨c≤b∨c. • Pembuktian monotonisitas menggunakan sifat batas. • Ketaksamaan hasil tidak harus berupa kesamaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operasi temu dan gabung pada kisi bersifat monoton terhadap setiap argumennya. Secara khusus, jika a≤b dan c tetap, maka a∧c≤b∧c serta a∨c≤b∨c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Karena a∧c≤a≤b dan a∧c≤c, unsur a∧c merupakan batas bawah bagi b dan c. Maka a∧c≤b∧c. 2) Karena a≤b≤b∨c dan c≤b∨c, unsur b∨c merupakan batas atas bagi a dan c. Maka a∨c≤b∨c. 3) Kesimpulan berupa ketaksamaan; kesamaan hanya berlaku jika dapat dibuktikan secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada D₁₂, 2≤6. Dengan c=4, diperoleh 2∧4=2 dan 6∧4=2, sehingga 2∧4≤6∧4; juga 2∨4=4≤12=6∨4. Ini mengilustrasikan monotonisitas peta x↦x∧c dan x↦x∨c. Latihan: gunakan 3≤12 dan c=4. Kunci: 3∧4=1≤4=12∧4, serta 3∨4=12=12∨4.</p>
<h4>Batas Cakupan</h4>
<p>Membahas monotonisitas operasi temu dan gabung dalam kisi, pembuktian berdasarkan sifat batas, serta pembedaan antara ketaksamaan dan kesamaan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-04A, B33-04B, B33-04C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Dualitas dan pembalikan urutan</h2></summary>
<p><strong>Catatan:</strong> Prinsip dualitas menukar peran terbesar dan terkecil secara sistematis pada setiap pernyataan urutan. Definisi Bab: Lᵒᵖ memakai urutan terbalik ≥, dengan temu pada Lᵒᵖ sama dengan gabung pada L dan sebaliknya. Batas Bab: anti-isomorfisme tidak sama dengan isomorfisme monoton.</p>
<details>
<summary><h3>A. Poset dual</h3></summary>
<p><strong>Catatan:</strong> Pada poset dual, istilah minimal dan maksimal tidak selalu sama dengan terkecil dan terbesar: unsur minimal tidak harus berada di bawah semua unsur, dan unsur maksimal tidak harus berada di atas semua unsur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membentuk poset dual dan menentukan perubahan peran unsur minimal, maksimal, terkecil, dan terbesar.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa bahwa pembalikan urutan tetap memenuhi aksioma poset. • Membalik arah relasi pada diagram poset. • Memahami bahwa unsur maksimal pada poset asal menjadi unsur minimal pada poset dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Poset dual P^op memiliki himpunan pembawa yang sama dengan P dan relasi x≤op y jika dan hanya jika y≤P x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Balik arah relasi pada setiap pasangan. Refleksivitas tetap berlaku karena x≤x; antisimetris tetap berlaku karena kedua arah relasi pada P mengakibatkan kesamaan; transitivitas tetap berlaku dengan urutan rantai yang dibalik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada poset pembagi 18 dengan urutan pembagian, unsur terbesar pada poset asal ialah 18, sehingga menjadi unsur terkecil pada urutan dual. Unsur terkecil asal, yaitu 1, menjadi unsur terbesar pada dual. Latihan: tentukan unsur minimal poset dual pembagi 18. Kunci: hanya 18, karena 18 adalah unsur terbesar pada poset asal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembalikan relasi dan pemeriksaan aksioma poset, pembalikan arah pada diagram, serta perubahan peran unsur maksimal, minimal, terkecil, dan terbesar.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-05B, B33-05C, B33-05D. Sumber: Davey &amp; Priestley (2002) Bab 1 dan Bab 2.</p>
</details>
<details>
<summary><h3>B. Kisi dual</h3></summary>
<p><strong>Catatan:</strong> Pada contoh D₁₈, lambang ∧ᵈ menyatakan temu dalam kisi dual, sehingga nilainya adalah KPK pada kisi asal; sebaliknya, ∨ᵈ bernilai FPB pada kisi asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan operasi pada kisi dual dengan mempertukarkan batas atas dan batas bawah.</p>
<h4>Poin bahasan</h4>
<p>Menunjukkan bahwa batas pada urutan dual menghasilkan operasi yang tertukar. • Menurunkan hukum dual dengan menukar operasi temu dan gabung. • Mempertahankan himpunan pembawa saat membentuk kisi dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi dual L^op memiliki himpunan pembawa yang sama dengan L dan urutan yang dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Perhatikan bahwa batas bawah bersama dalam urutan dual adalah batas atas bersama dalam urutan asal. 2) Simpulkan bahwa ∧_op=∨_L dan ∨_op=∧_L. 3) Pada himpunan pembagi 12, pemetaan d↦12/d membalik relasi habis-bagi dan menjadi anti-isomorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada D₁₈, temu asal 6 dan 9 adalah FPB=3, sedangkan gabung asal adalah KPK=18. Pada kisi dual, temu menjadi gabung asal dan gabung menjadi temu asal; jadi 6∧ᵈ9=18 dan 6∨ᵈ9=3. Latihan: hitung 2∧ᵈ6 dan 2∨ᵈ6. Kunci: 6 dan 2.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan meliputi pertukaran batas atas dan batas bawah, penurunan operasi dan hukum dual, serta kekekalan himpunan pembawa.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-05A. Dipakai pada B33-05C, B33-05D, B33-05E. Sumber: Davey &amp; Priestley (2002) Bab 1 dan Bab 2.</p>
</details>
<details>
<summary><h3>C. Bukti dual yang sah</h3></summary>
<p><strong>Catatan:</strong> Saat menyusun pernyataan dual, kuantor seperti “untuk setiap” atau “terdapat” dan domain tempat variabel diambil harus tetap dipertahankan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan prinsip dualitas pada seluruh rangkaian argumen dengan mempertahankan kuantor, domain, dan hipotesisnya.</p>
<h4>Poin bahasan</h4>
<p>Menukar ketaksamaan, operasi temu dan gabung, serta batas atas dan batas bawah secara konsisten. • Mempertahankan kuantor dan domain dalam pernyataan dual. • Menghasilkan dan membuktikan teorema dual melalui kisi dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prinsip dualitas mengubah pernyataan tentang suatu kisi dengan membalik urutannya, menukar ≤ dengan ≥, ∧ dengan ∨, serta batas bawah dengan batas atas, sambil mempertahankan domain dan kuantor yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ganti setiap ≤ dengan ≥, ∧ dengan ∨, serta batas bawah atau terbesar dengan batas atas atau terkecil, sesuai perannya dalam pernyataan. 2) Pertahankan kuantor, domain, dan hipotesis; jangan mengubahnya hanya karena operasi pada pernyataan telah ditukar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada D₁₂, temu dual adalah KPK. Maka (2∧ᵈ3)∧ᵈ4=KPK(KPK(2,3),4)=KPK(6,4)=12, sedangkan 2∧ᵈ(3∧ᵈ4)=KPK(2,KPK(3,4))=KPK(2,12)=12. Latihan: verifikasi komutativitas temu dual untuk 2 dan 6. Kunci: kedua urutan memberi KPK(2,6)=6.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pertukaran relasi, operasi temu dan gabung, serta batas atas dan batas bawah; pemeliharaan kuantor dan domain; dan pembuktian pernyataan dual melalui kisi dual.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-05A, B33-05B. Dipakai pada B33-05E. Sumber: Davey &amp; Priestley (2002) Bab 1 dan Bab 2.</p>
</details>
<details>
<summary><h3>D. Contoh kisi swadual</h3></summary>
<p><strong>Catatan:</strong> Komplemen selalu bergantung pada himpunan semesta yang dipilih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membangun anti-isomorfisme eksplisit melalui operasi komplemen pada himpunan kuasa dan membuktikan bahwa pemetaan tersebut membalik urutan.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan C(A)=U∖A. • Membuktikan bahwa A⊆B mengakibatkan C(B)⊆C(A). • Memverifikasi bahwa C²(A)=A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan semesta U, pemetaan komplemen C:P(U)→P(U) didefinisikan oleh C(A)=U∖A. Pemetaan ini membalik inklusi dan memenuhi C(C(A))=A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika A⊆B, setiap unsur di U∖B juga berada di U∖A. Jadi, C(B)⊆C(A). 2) Hitung C(C(A))=A. Dengan demikian, C bijektif dan inversnya sama dengan C. 3) Karena C bijektif dan membalik arah inklusi, C merupakan anti-isomorfisme urutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({u,v,w}), definisikan C(A)=U∖A dengan U={u,v,w}. Karena {u}⊆{u,v}, citranya memenuhi C({u,v})={w}⊆{v,w}=C({u}); arah inklusi berbalik. Peta C adalah involusi, sebab C(C(A))=A. Latihan: tentukan C({v}). Kunci: {u,w}; menerapkan C sekali lagi menghasilkan {v}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi C(A)=U∖A pada himpunan kuasa, pembalikan inklusi A⊆B menjadi C(B)⊆C(A), dan verifikasi C²(A)=A.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-05A, B33-05B. Dipakai pada B33-05E. Sumber: Davey &amp; Priestley (2002) Bab 1 dan Bab 2.</p>
</details>
<details>
<summary><h3>E. Contoh penyangkal lewat prinsip dualitas</h3></summary>
<p><strong>Catatan:</strong> Saat menggunakan poset dual, pastikan batas atas pada poset asal memang bersesuaian dengan batas bawah pada poset dual, dan jangan menyamakan kegagalan gabung pada poset asal dengan kegagalan temu pada poset dual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengubah contoh tandingan ketiadaan gabung pada suatu poset menjadi contoh tandingan ketiadaan temu pada poset dual dengan label unsur yang tetap.</p>
<h4>Poin bahasan</h4>
<p>Membalik poset yang tidak memiliki gabung untuk memperoleh poset yang tidak memiliki temu. • Mempertahankan label unsur pada poset dual. • Membedakan kegagalan keberadaan gabung dari kegagalan keberadaan temu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada poset dual, arah urutan dibalik, sedangkan unsur dan labelnya tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pada poset asal, periksa pasangan a,b. Jika batas atas minimalnya adalah c dan d yang tidak sebanding, pasangan tersebut tidak memiliki gabung. 2. Balik arah urutan untuk membentuk poset dual tanpa mengganti label unsur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada poset P={p,q,c,d}, dengan p&lt;c,d dan q&lt;c,d serta c,d tidak sebanding, pasangan p,q tidak mempunyai gabung. Pada poset dual, pasangan p,q tidak mempunyai temu karena batas bawahnya pada poset dual bersesuaian dengan batas atas asal {c,d}, yang tidak memiliki unsur terkecil pada urutan asal.
Latihan: Apa saksi kegagalan gabung p,q pada poset asal?
Kunci: Batas atas c dan d tidak sebanding, sehingga tidak ada batas atas terkecil.</p>
<h4>Batas Cakupan</h4>
<p>Unit ini hanya membahas pemindahan contoh tandingan ketiadaan gabung menjadi contoh tandingan ketiadaan temu melalui pembalikan urutan, dengan label unsur tetap.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-05A, B33-05B, B33-05C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 1 dan Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Subkisi dan interval</h2></summary>
<p><strong>Catatan:</strong> Subposet yang membentuk kisi secara internal belum tentu menjadi subkisi dari kisi induknya. Definisi Bab: S adalah subkisi bila tertutup terhadap ∧ dan ∨ yang diwarisi; interval [a, b] = {x : a ≤ x ≤ b}. Batas Bab: batas pada S bisa berbeda dari batas pada L, dan himpunan kosong tidak dihitung sebagai kisi.</p>
<details>
<summary><h3>A. Ketertutupan subkisi</h3></summary>
<p><strong>Catatan:</strong> Untuk menyimpulkan bahwa suatu himpunan bagian merupakan subkisi, periksa setiap pasangan unsur terhadap kedua operasi warisan, bukan hanya beberapa pasangan atau urutan unsurnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung FPB dan KPK untuk keenam pasangan berbeda tak berurutan dalam S={1, 2, 6, 12}, lalu memeriksa apakah S tertutup terhadap operasi tersebut.</p>
<h4>Poin bahasan</h4>
<p>Menguji operasi temu dan gabung warisan pada setiap pasangan unsur. • Memastikan bahwa pembatasan operasi memenuhi hukum-hukum kisi. • Membedakan ketertutupan operasi dari kondisi yang hanya berkaitan dengan urutan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subkisi S adalah himpunan bagian kisi yang tertutup terhadap operasi temu dan gabung warisan. Pada kisi pembagi 12, operasi tersebut adalah FPB dan KPK.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung FPB dan KPK untuk keenam pasangan berbeda tak berurutan dalam S: (1,2) menghasilkan 1 dan 2; (1,6) menghasilkan 1 dan 6; (1,12) menghasilkan 1 dan 12; (2,6) menghasilkan 2 dan 6; (2,12) menghasilkan 2 dan 12; serta (6,12) menghasilkan 6 dan 12. 2. Verifikasi bahwa semua hasil FPB dan KPK tersebut tetap berada di dalam S, lalu simpulkan bahwa pembatasan operasi mewarisi seluruh hukum kisi dari D₁₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam kisi pembagi 12, ambil S={1,2,6,12}. Untuk pasangan 2,6 diperoleh temu 2 dan gabung 6; untuk 2,12 diperoleh temu 2 dan gabung 12; untuk 6,12 diperoleh temu 6 dan gabung 12. Pasangan yang melibatkan 1 juga menghasilkan unsur S. Jadi S tertutup terhadap FPB dan KPK dan merupakan subkisi.
Latihan: Apakah {1,2,4,12} tertutup?
Kunci: Ya. FPB dan KPK setiap pasangan unsur tetap berada di dalam himpunan tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini memeriksa ketertutupan terhadap operasi temu dan gabung warisan untuk semua pasangan, serta konsekuensi pembatasan operasi terhadap hukum-hukum kisi.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-06B, B33-06C, B33-06D. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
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
  <p>1. Gunakan urutan inklusi pada S. Temu internal {1} dan {2} adalah ∅, sedangkan gabung internal keduanya adalah unsur terbesar S, yaitu {1,2,3}. Karena S berbentuk kisi Boolean empat unsur B₂ (kisi persegi, isomorfik dengan C₂ × C₂), S merupakan kisi internal.
2. Hitung gabung warisan {1} dan {2} dalam P({1,2,3}). Gabung tersebut adalah {1,2}, yang tidak berada di S.
3. Karena operasi gabung warisan tidak sama dengan operasi gabung internal untuk pasangan tersebut, S bukan subkisi dari P({1,2,3}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({1,2,3}), ambil S={∅,{1},{2},{1,2,3}}. Dengan urutan inklusi, S adalah kisi Boolean empat unsur B₂ berbentuk persegi: temu internal {1} dan {2} ialah ∅, sedangkan gabung internalnya ialah {1,2,3}. Namun, gabung warisan di kisi induk adalah {1,2}, yang tidak berada di S. Karena operasi gabung tidak diwarisi, S bukan subkisi.
Latihan: Sebutkan temu warisan {1} dan {2}.
Kunci: ∅.</p>
<h4>Batas Cakupan</h4>
<p>Membahas himpunan bagian {⊥,a,b,⊤} dalam P({1,2,3}), dengan ⊥=∅, a={1}, b={2}, ⊤={1,2,3}, serta perbedaan antara gabung internal ⊤ dan gabung warisan {1,2}.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-06A. Dipakai pada B33-06E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>C. Interval tertutup sebagai subkisi</h3></summary>
<p><strong>Catatan:</strong> Dalam pembuktian ketertutupan interval, kedua batas perlu diperiksa untuk masing-masing operasi: temu harus tetap tidak kurang dari a, sedangkan gabung harus tetap tidak lebih dari b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa untuk x,y∈[a,b], berlaku a≤x∧y dan x∨y≤b, sehingga [a,b] merupakan subkisi dengan unsur terkecil a dan unsur terbesar b.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan bahwa untuk x,y∈[a,b], berlaku a≤x∧y dan x∨y≤b. • Menunjukkan bahwa interval tertutup terhadap temu dan gabung. • Menetapkan a sebagai unsur terkecil dan b sebagai unsur terbesar interval.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi L, interval [a,b]={x∈L:a≤x≤b}. Interval tertutup terhadap operasi kisi jika temu dan gabung setiap pasangan unsurnya tetap berada di dalam interval.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil x,y∈[a,b], sehingga a≤x≤b dan a≤y≤b. Karena a merupakan batas bawah x dan y, a≤x∧y. Selain itu, x∧y≤x≤b, sehingga a≤x∧y≤b. 2. Karena b merupakan batas atas x dan y, x∨y≤b. Selain itu, a≤x≤x∨y, sehingga a≤x∨y≤b. 3. Simpulkan bahwa x∧y dan x∨y berada di [a,b].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi pembagi 12, interval [2,12]={2,4,6,12}. Untuk 4 dan 6, temu FPB-nya adalah 2 dan gabung KPK-nya adalah 12; keduanya berada dalam interval. Secara umum, jika 2≤x,y≤12, maka 2≤FPB(x,y) dan KPK(x,y)≤12. Jadi interval tertutup terhadap kedua operasi.
Latihan: Tentukan temu dan gabung 4,12.
Kunci: 4 dan 12.</p>
<h4>Batas Cakupan</h4>
<p>Unit ini membuktikan ketertutupan interval [a,b] melalui batas a≤x∧y dan x∨y≤b, serta mengidentifikasi unsur terkecil a dan unsur terbesar b.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-06A. Dipakai pada B33-06D. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>D. Irisan dua subkisi</h3></summary>
<p><strong>Catatan:</strong> Sebelum menggunakan irisan untuk mendefinisikan subkisi yang dibangkitkan oleh A, pastikan keluarga subkisi yang memuat A memang tidak kosong; L menjadi calon karena memuat A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa irisan tak kosong dari subkisi-subkisi tetap tertutup terhadap operasi temu dan gabung, serta menggunakan irisan semua subkisi yang memuat A untuk membentuk subkisi yang dibangkitkan oleh A.</p>
<h4>Poin bahasan</h4>
<p>Menunjukkan bahwa ketertutupan terhadap operasi terjaga pada irisan subkisi yang tidak kosong. • Menggunakan irisan semua subkisi yang memuat A untuk memperoleh subkisi yang dibangkitkan oleh A. • Memastikan kisi L termasuk dalam keluarga calon agar keluarga tersebut tidak kosong.</p>
<h4>Definisi &amp; notasi</h4>
<p>Irisan keluarga subkisi dari kisi L tertutup terhadap temu dan gabung apabila setiap unsur yang diiriskan merupakan subkisi dan keluarga tersebut tidak kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil x,y∈⋂ᵢSᵢ. Karena x dan y berada di setiap Sᵢ, dan setiap Sᵢ tertutup terhadap temu dan gabung, berlaku x∧y∈Sᵢ dan x∨y∈Sᵢ untuk setiap i. Maka x∧y dan x∨y berada di ⋂ᵢSᵢ. 2. Untuk membentuk subkisi yang dibangkitkan oleh A, iriskan semua subkisi yang memuat A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam M₃, S₁={0,a,1} dan S₂={0,b,1} masing-masing merupakan subkisi berbentuk rantai. Irisannya adalah {0,1}, yang tetap tertutup terhadap temu dan gabung. Secara umum, jika x,y berada di setiap Sᵢ, maka x∧y dan x∨y juga berada di setiap Sᵢ, sehingga keduanya berada di irisan.
Latihan: Tentukan S₁∩S₂.
Kunci: {0,1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas ketertutupan irisan subkisi terhadap operasi temu dan gabung serta penggunaan irisan semua subkisi yang memuat A untuk memperoleh subkisi minimum yang memuat A.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-06A, B33-06C. Dipakai pada B33-06E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Gabungan dua subkisi dapat gagal</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan bahwa gabungan dua subkisi bukan subkisi, cukup tunjukkan dua unsur di dalam gabungan yang operasi gabung warisannya berada di luar gabungan tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih dua subkisi yang gabungannya tidak tertutup terhadap operasi, menunjukkan pasangan saksi yang gabungannya keluar dari himpunan gabungan, dan membedakan keadaan tersebut dari gabungan yang tetap tertutup.</p>
<h4>Poin bahasan</h4>
<p>Memilih dua subkisi dengan gabung silang yang tidak berada dalam gabungan kedua subkisi. • Menuliskan pasangan unsur yang menjadi saksi kegagalan ketertutupan. • Membedakan gabungan dua subkisi dari irisan atau dari kasus khusus gabungan berupa rantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gabungan dua subkisi belum tentu tertutup terhadap temu dan gabung warisan, sehingga belum tentu merupakan subkisi. Notasi lokal: S={∅,{1}} dan T={∅,{2}} dalam P({1,2}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa bahwa S dan T masing-masing tertutup terhadap temu dan gabung warisan. Keduanya merupakan rantai, sehingga masing-masing adalah subkisi. 2. Bentuk S∪T={∅,{1},{2}}. Hitung gabung silang {1}∨{2}={1,2} dalam P({1,2}). 3. Tunjukkan bahwa {1,2} ∉ S∪T sebagai saksi bahwa gabungan kedua subkisi gagal tertutup terhadap gabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2,3}), S₁={∅,{1},{1,2,3}} dan S₂={∅,{2},{1,2,3}} adalah subkisi berbentuk rantai. Gabung keduanya memuat {1} dan {2}, tetapi gabung warisannya {1,2} tidak berada di S₁∪S₂. Jadi gabungan dua subkisi tidak harus menjadi subkisi.
Latihan: Apakah irisan S₁∩S₂ merupakan subkisi?
Kunci: Ya. S₁∩S₂={∅,{1,2,3}} dan tertutup terhadap operasi.</p>
<h4>Batas Cakupan</h4>
<p>Unit ini menggunakan pasangan saksi untuk menunjukkan bahwa gabungan dua subkisi dapat gagal tertutup terhadap gabung, sekaligus membedakannya dari irisan subkisi yang tertutup dalam contoh.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-06A, B33-06B, B33-06D. Penutup bab ini. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Hasil kali kisi dan pemetaan kisi</h2></summary>
<p><strong>Catatan:</strong> Hasil kali dua kisi mendefinisikan urutan serta operasi temu dan gabung per koordinat. Definisi Bab: L × M terurut per koordinat; f adalah homomorfisme kisi bila mempertahankan ∧ dan ∨ biner. Batas Bab: pelestarian batas 0 dan 1 merupakan syarat tambahan untuk homomorfisme berbatas, bukan otomatis.</p>
<details>
<summary><h3>A. Batas pada hasil kali kisi</h3></summary>
<p><strong>Catatan:</strong> Dalam produk kisi, batas universal harus diperiksa pada kedua koordinat: batas bawah terbesar dan batas atas terkecil di setiap koordinat kemudian membentuk batas yang sesuai dalam urutan produk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memeriksa bahwa temu dan gabung pada produk kisi dihitung per koordinat dan memenuhi sifat batas universal, sehingga produk tersebut merupakan kisi, serta menghitung ukuran produk berhingga.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa bahwa temu dan gabung per koordinat memenuhi sifat batas universal. • Menyimpulkan bahwa produk dua kisi merupakan kisi. • Menghitung ukuran produk untuk kisi-kisi berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Produk L×M diurutkan per koordinat: (a,c)≤(b,d) jika dan hanya jika a≤b di L dan c≤d di M. Temu dan gabung pada produk dihitung pada setiap koordinat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk pasangan (a,c) dan (b,d), hitung temu per koordinat: (a,c)∧(b,d)=(a∧b,c∧d). Karena a∧b adalah batas bawah terbesar di koordinat pertama dan c∧d adalah batas bawah terbesar di koordinat kedua, pasangan tersebut merupakan batas bawah terbesar dalam urutan produk. 2. Secara dual, gabung per koordinat (a,c)∨(b,d)=(a∨b,c∨d) adalah batas atas terkecil di urutan produk, dan ukuran produk berhingga memenuhi |L×M|=|L||M|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₂×C₃, dengan C₂={0&lt;1} dan C₃={0&lt;a&lt;1}, ambil x=(1,a) dan y=(0,1). Operasi koordinat memberi x∧y=(0,a) dan x∨y=(1,1). Produk memiliki 2×3=6 unsur.
Latihan: Hitung (0,1)∧(1,a).
Kunci: (0,a).</p>
<h4>Batas Cakupan</h4>
<p>Membahas urutan per koordinat, operasi temu dan gabung per koordinat, pemenuhan sifat batas universal, dan rumus ukuran |L×M|=|L||M| untuk kisi berhingga.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-07B, B33-07C, B33-07D. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>B. Homomorfisme proyeksi</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan bahwa proyeksi πL bersifat pada, diperlukan unsur m₀∈M sehingga (a,m₀) menjadi prapeta a; karena itu M harus tidak kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menunjukkan bahwa proyeksi πL dan πM mempertahankan temu dan gabung, bersifat pada apabila faktor lainnya tidak kosong, serta menentukan serat proyeksi.</p>
<h4>Poin bahasan</h4>
<p>Menunjukkan bahwa πL dan πM mempertahankan operasi temu dan gabung. • Membuktikan bahwa proyeksi bersifat pada dengan memilih unsur pada faktor lainnya. • Menentukan serat proyeksi dan membedakannya dari satu unsur tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Proyeksi pada faktor pertama adalah πL:L×M→L dengan πL(a,c)=a; proyeksi pada faktor kedua didefinisikan dengan cara serupa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk (a,c),(b,d)∈L×M, gunakan operasi per koordinat: πL((a,c)∧(b,d))=πL(a∧b,c∧d)=a∧b=πL(a,c)∧πL(b,d). Dengan perhitungan serupa, πL mempertahankan gabung; argumen yang sama berlaku untuk πM. 2. Jika M tidak kosong, pilih m₀∈M. Untuk setiap a∈L, berlaku πL(a,m₀)=a, sehingga πL bersifat pada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₂ × C₃ dengan C₂ = {0 &lt; 1} dan C₃ = {0 &lt; a &lt; 1}, proyeksi pertama memenuhi π_L((0, a) ∧ (1, 0)) = π_L(0, 0) = 0 = π_L(0, a) ∧ π_L(1, 0) serta π_L((0, a) ∨ (1, 0)) = π_L(1, a) = 1 = π_L(0, a) ∨ π_L(1, 0). Serat π_L atas unsur 1 adalah π_L⁻¹({1}) = {(1, 0), (1, a), (1, 1)}. Latihan: Tentukan serat π_M⁻¹({a}) pada C₂ × C₃ dan periksa π_M((0, a) ∨ (1, 0)). (Kunci: π_M⁻¹({a}) = {(0, a), (1, a)}; π_M((0, a) ∨ (1, 0)) = a = a ∨ 0 = π_M(0, a) ∨ π_M(1, 0).)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini mencakup pemeliharaan operasi temu dan gabung oleh πL dan πM, sifat pada dengan asumsi faktor yang diperlukan tidak kosong, serta bentuk serat πL.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-07A. Dipakai pada B33-07C, B33-07E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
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
  <p>Untuk C₃={0&lt;a&lt;1}, gunakan Δ(x)=(x,x) pada C₃×C₃. Maka Δ(a∨1)=Δ(1)=(1,1)=Δ(a)∨Δ(1), dan Δ(a∧1)=Δ(a)=(a,a)=Δ(a)∧Δ(1). Jika Δ(x)≤Δ(y), maka x≤y pada setiap koordinat. Jadi, Δ injektif, mempertahankan operasi, dan citranya, yaitu diagonal {(0,0),(a,a),(1,1)}, merupakan subkisi. Latihan: hitung Δ(0). Kunci: (0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pemetaan x↦(x,x), pelestarian temu dan gabung, refleksi urutan, serta identifikasi subkisi diagonal. Generalisasi ke struktur tak berhingga memerlukan argumen tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-07A, B33-07B; Pemakai: B33-07E; Keterkaitan: Pada B33-07E (Penyisipan Kisi), pembaca perlu homomorfisme injektif merefleksikan urutan dari kesamaan temu; bekal dari B33-07C ialah mengirim x↦(x, x). Sumber: George Grätzer, Lattice Theory: Foundation (Birkhäuser, 2011), Bab 1: First Concepts; B. A. Davey dan H. A. Priestley (2002), Bab 2: Lattices and Complete Lattices.</p>

</details>
<details>
<summary><h3>D. Pemetaan monoton yang bukan homomorfisme</h3></summary>
<p><strong>Catatan:</strong> Ketaksamaan f(a∧b)≤f(a)∧f(b) mengikuti dari monotonisitas, tetapi tidak memastikan kesamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan monotonisitas untuk memperoleh f(a∧b)≤f(a)∧f(b), menemukan kasus ketika ketaksamaan itu ketat, dan membedakan pemetaan monoton dari homomorfisme kisi.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan monotonisitas untuk memperoleh f(a∧b)≤f(a)∧f(b). • Menemukan contoh ketika ketaksamaan tersebut ketat. • Membedakan sifat monoton dari pelestarian operasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan monoton mempertahankan urutan: jika x≤y, maka f(x)≤f(y). Sifat ini saja tidak menjamin bahwa temu dan gabung dipertahankan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena a∧b≤a dan a∧b≤b, monotonisitas memberikan f(a∧b)≤f(a) dan f(a∧b)≤f(b). Dengan demikian, f(a∧b)≤f(a)∧f(b). 2. Untuk menguji pelestarian gabung, hitung kedua ruas f(a∨b) dan f(a)∨f(b). 3. Jika kedua ruas berbeda, f bukan homomorfisme kisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari kisi Boolean B₂={0,a,b,1} ke rantai C₂={0&lt;1}, tetapkan f(0)=f(a)=f(b)=0 dan f(1)=1. Peta ini monoton, tetapi tidak mempertahankan gabung: a∨b=1 sehingga f(a∨b)=1, sedangkan f(a)∨f(b)=0. Latihan: bandingkan f(a∧b) dengan f(a)∧f(b). Kunci: keduanya 0; temu terpelihara pada pasangan ini, tetapi gabung gagal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas hubungan antara monotonisitas dan ketaksamaan f(a∧b)≤f(a)∧f(b), contoh kegagalan pelestarian gabung, serta pembedaan antara pemetaan monoton dan homomorfisme kisi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-07A. Dipakai pada B33-07E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Penanaman kisi</h3></summary>
<p><strong>Catatan:</strong> Refleksi urutan pada prosedur bergantung pada dua syarat: f mempertahankan temu dan f injektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa homomorfisme kisi yang injektif merefleksikan urutan dan memiliki citra yang merupakan subkisi.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan refleksi urutan dari sifat homomorfisme dan keinjektifan. • Menunjukkan bahwa citra pemetaan tertutup terhadap temu dan gabung. • Menggunakan kriteria tersebut untuk mengenali penyematan kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penyematan kisi adalah homomorfisme kisi injektif yang merefleksikan urutan. Notasi lokal: f adalah homomorfisme kisi injektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Andaikan f(a)≤f(b). Karena f mempertahankan temu, f(a∧b)=f(a)∧f(b)=f(a). 2. Dengan keinjektifan f, diperoleh a∧b=a, sehingga a≤b. Jadi, f merefleksikan urutan. 3. Karena f mempertahankan temu dan gabung, hasil operasi pada unsur-unsur citra f tetap berada dalam citra f.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pemetaan e:D₆→P({2,3}) mengirim 1↦∅, 2↦{2}, 3↦{3}, dan 6↦{2,3}. Karena FPB menjadi irisan dan KPK menjadi gabungan, e mempertahankan temu dan gabung serta injektif. Dengan demikian, e merupakan penyematan kisi yang berbeda dari penyematan diagonal pada B33-07C. Latihan: tentukan e(6) dan e(2∨3). Kunci: keduanya {2,3}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas refleksi urutan oleh homomorfisme kisi injektif, sifat citra sebagai subkisi, dan kriteria penyematan kisi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-07A, B33-07B, B33-07C. Penutup bab ini. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Homomorfisme, target hasil bagi, dan pasangan inti</h2></summary>
<p><strong>Catatan:</strong> Relasi inti pada kisi adalah kongruensi, berbeda dari inti nol pada aljabar Boolean. Definisi Bab: untuk homomorfisme kisi f: L → M, pasangan inti Ker(f) = {(a, b) : f(a) = f(b)} dan citra f(L) merupakan subkisi. Batas Bab: kisi umum tidak memiliki pengurangan skalar ataupun kriteria inti nol.</p>
<details>
<summary><h3>A. Pasangan inti sebagai relasi ekuivalensi</h3></summary>
<p><strong>Catatan:</strong> Kompatibilitas dengan temu dan gabung bergantung pada f yang mempertahankan kedua operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa kesamaan citra di bawah homomorfisme kisi membentuk relasi ekuivalensi yang kompatibel dengan operasi, sehingga merupakan kongruensi.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan bahwa kesamaan citra bersifat refleksif, simetris, dan transitif. • Membuktikan kompatibilitas relasi dengan temu dan gabung menggunakan pelestarian operasi oleh f. • Mengidentifikasi relasi tersebut sebagai kongruensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme kisi f:L→M, relasi inti-pasangan adalah {(a,b):f(a)=f(b)}. Definisikan aθb jika dan hanya jika f(a)=f(b). Citra f merupakan subkisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Kesamaan citra bersifat refleksif, simetris, dan transitif; karena itu, θ merupakan relasi ekuivalensi. 2. Jika aθa′ dan bθb′, maka f(a)=f(a′) dan f(b)=f(b′). Oleh karena f mempertahankan temu, f(a∧b)=f(a)∧f(b)=f(a′)∧f(b′). 3. Dengan cara yang sama, f(a∨b)=f(a)∨f(b)=f(a′)∨f(b′).</p>
<h4>Contoh &amp; latihan</h4>
<p>Definisikan π:C₂×C₂→C₂ dengan π(x,y)=x. Relasi inti-pasangan memenuhi (x,y)~(x′,y′) jika dan hanya jika π(x,y)=π(x′,y′), yaitu x=x′. Kelasnya adalah {(0,0),(0,1)} dan {(1,0),(1,1)}; kelas-kelas ini kompatibel dengan temu dan gabung koordinat. Latihan: apakah (0,1)~(0,0)? Kunci: ya, karena koordinat pertama sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas relasi kesamaan citra di bawah homomorfisme kisi, sifat ekuivalensinya, kompatibilitasnya dengan operasi, dan kesimpulannya sebagai kongruensi.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-08B, B33-08C, B33-08D. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>B. Citra homomorfisme sebagai subkisi</h3></summary>
<p><strong>Catatan:</strong> Penutupan citra berlaku karena setiap hasil temu atau gabung dapat ditulis sebagai f(a∧b) atau f(a∨b).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa citra homomorfisme kisi tertutup terhadap temu dan gabung dengan menghitung f(a∧b) dan f(a∨b).</p>
<h4>Poin bahasan</h4>
<p>Mengambil dua unsur citra dalam bentuk f(a) dan f(b). • Menghitung temu dan gabung keduanya menggunakan f(a∧b) dan f(a∨b). • Menyimpulkan bahwa citra tertutup terhadap operasi kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme kisi f:L→M, citra f adalah Im f={f(a):a∈L}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil dua unsur citra u=f(a) dan v=f(b). 2. Karena f mempertahankan operasi, u∧v=f(a)∧f(b)=f(a∧b) dan u∨v=f(a)∨f(b)=f(a∨b). 3. Kedua hasil tersebut berada dalam Im f. Jadi, Im f merupakan subkisi dengan urutan yang diwarisi dari kodomain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada D₁₂, tulis d=2ᵅ3ᵝ dan definisikan π(d)=α. Peta π:D₁₂→C₃ mempertahankan FPB dan KPK karena eksponen faktor 2 pada FPB dan KPK masing-masing adalah minimum dan maksimum. Peta ini surjektif ke {0,1,2}. Latihan: hitung π(12) dan π(6). Kunci: 2 dan 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas cara mengambil dua unsur citra, menghitung temu dan gabungnya, serta membuktikan bahwa citra tertutup terhadap kedua operasi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-08A. Dipakai pada B33-08C, B33-08D, B33-08E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>C. Invers homomorfisme bijektif</h3></summary>
<p><strong>Catatan:</strong> Langkah menggunakan f⁻¹(u∧v) dan f⁻¹(u∨v) memerlukan bijektivitas agar setiap unsur kodomain memiliki tepat satu prapeta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa invers dari homomorfisme kisi bijektif juga mempertahankan temu dan gabung.</p>
<h4>Poin bahasan</h4>
<p>Memilih prapeta tunggal untuk setiap unsur kodomain. • Menggunakan pelestarian operasi oleh f. • Membuktikan bahwa f⁻¹ mempertahankan temu dan gabung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f adalah homomorfisme kisi bijektif, maka f⁻¹ menyatakan pemetaan invers dari kodomain ke domain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil u dan v di kodomain, lalu tetapkan a=f⁻¹(u) dan b=f⁻¹(v). 2. Karena f merupakan homomorfisme, f(a∧b)=u∧v dan f(a∨b)=u∨v. 3. Karena f bijektif, prapeta setiap unsur tunggal. Maka f⁻¹(u∧v)=a∧b dan f⁻¹(u∨v)=a∨b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Definisikan f:P({1,2})→D₆ dengan f(∅)=1, f({1})=2, f({2})=3, dan f({1,2})=6. Peta ini bijektif dan mempertahankan irisan serta gabungan sebagai FPB dan KPK. Inversnya mengirim 1↦∅, 2↦{1}, 3↦{2}, dan 6↦{1,2}; f⁻¹(2∧3)=f⁻¹(1)=∅={1}∩{2}=f⁻¹(2)∧f⁻¹(3). Latihan: hitung f⁻¹(6). Kunci: {1,2}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menelaah pemilihan prapeta tunggal untuk unsur kodomain, penggunaan sifat pelestarian operasi oleh f, serta pembuktian bahwa f⁻¹ mempertahankan temu dan gabung.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-08A, B33-08B. Dipakai pada B33-08E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>D. Homomorfisme pemetaan konstan</h3></summary>
<p><strong>Catatan:</strong> Peta konstan mempertahankan operasi biner karena c∧c=c dan c∨c=c, bukan karena nilai c harus merupakan batas target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa pemetaan konstan f(x)=c mempertahankan temu dan gabung karena operasi kisi bersifat idempoten, serta merupakan pemetaan monoton.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan bahwa pemetaan konstan f(x)=c mempertahankan temu dan gabung karena idempotensi. • Menunjukkan bahwa pemetaan konstan bersifat monoton. • Membedakan pelestarian operasi biner dari pelestarian batas pada kisi tak trivial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan konstan f:L→M ditetapkan oleh f(x)=c untuk semua x∈L, dengan c∈M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk x,y∈L, hitung f(x∧y)=c=c∧c=f(x)∧f(y) dan f(x∨y)=c=c∨c=f(x)∨f(y). 2. Jika x≤y, maka f(x)=c=f(y), sehingga f(x)≤f(y). Jadi, f monoton. 3. Pemetaan tersebut mempertahankan operasi biner meskipun f(0)=f(1)=c. Jika homomorfisme harus mempertahankan 0 dan 1, diperlukan syarat c=0_M=1_M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tetapkan f: C₃ → D₆ dengan C₃ = {0 &lt; a &lt; 1} dan f(x) = 2 untuk semua x ∈ C₃. Maka f(0 ∧ a) = f(0) = 2 = FPB(2, 2) = f(0) ∧ f(a) dan f(a ∨ 1) = f(1) = 2 = KPK(2, 2) = f(a) ∨ f(1), sehingga f adalah homomorfisme kisi. Namun f(0) = 2 ≠ 1 (batas bawah D₆) dan f(1) = 2 ≠ 6 (batas atas D₆), jadi f tidak mempertahankan batas. Latihan: Apakah pemetaan konstan g: C₂ → C₃ dengan g(x) = 1 mempertahankan batas bawah? (Kunci: Tidak, karena g(0) = 1 ≠ 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan meliputi pelestarian temu dan gabung oleh pemetaan konstan, monotonisitasnya, dan perbedaannya dari pelestarian batas 0 dan 1.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-08A, B33-08B. Dipakai pada B33-08E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Inti nol belum cukup pada kisi umum</h3></summary>
<p><strong>Catatan:</strong> Contoh ini membedakan inti nol dari serat semua nilai: f⁻¹({0})={0}, tetapi f⁻¹({1})={a,1}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat memeriksa bahwa pemetaan f:C₃→C₂ dengan f(0)=0 dan f(a)=f(1)=1 mempertahankan min dan maks serta memiliki inti nol {0}, tetapi tetap tidak injektif.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan rantai C₃={0&lt;a&lt;1} dan C₂={0&lt;1}, dengan f(0)=0 serta f(a)=f(1)=1. • Membuktikan bahwa min dan maks dipertahankan dan inti nolnya adalah {0}. • Menunjukkan bahwa pemetaan tersebut tetap tidak injektif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada contoh ini, f:C₃→C₂ ditetapkan oleh f(0)=0 dan f(a)=f(1)=1. Inti nol berarti prapeta unsur 0, yaitu f⁻¹({0}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena C₃ dan C₂ merupakan rantai, operasi temu dan gabung masing-masing adalah min dan maks. Pemetaan monoton antarrantai mempertahankan min dan maks; f pada contoh ini monoton. 2. Dari definisi f, diperoleh f⁻¹({0})={0}, sehingga inti nolnya adalah {0}. 3. Namun, f(a)=f(1) meskipun a≠1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada C₃={0&lt;a&lt;1} dan C₂={0&lt;1}, tetapkan f(0)=0, f(a)=1, dan f(1)=1. Karena kedua rantai memakai operasi min dan maks, f mempertahankan temu serta gabung. Prapeta 0 adalah {0}, tetapi f(a)=f(1), sehingga f tidak injektif. Jadi, inti nol tidak cukup menjamin injektivitas pada semua kisi. Latihan: tentukan f(a∧1). Kunci: f(a)=1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemetaan dari C₃={0&lt;a&lt;1} ke C₂={0&lt;1} dengan f(0)=0 dan f(a)=f(1)=1, pelestarian min dan maks, inti nol {0}, serta kegagalan injektivitas.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-08A, B33-08B, B33-08C. Dipakai pada B33-10C. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Kongruensi sebagai relasi kompatibel</h2></summary>
<p><strong>Catatan:</strong> Relasi ekuivalensi pada kisi harus kompatibel terhadap operasi temu dan gabung sekaligus. Definisi Bab: θ adalah kongruensi bila θ ekuivalensi serta a θ a′ dan b θ b′ mengakibatkan (a ∧ b) θ (a′ ∧ b′) dan (a ∨ b) θ (a′ ∨ b′). Batas Bab: kekonveksan kelas perlu, tetapi belum cukup sendiri pada sembarang kisi.</p>
<details>
<summary><h3>A. Kongruensi identitas dan universal</h3></summary>
<p><strong>Catatan:</strong> Saat menggunakan contoh, bedakan banyaknya kelas dari banyaknya pasangan dalam relasi: Δ pada C₃ menghasilkan tiga kelas, sedangkan ∇ menghasilkan satu kelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membedakan kongruensi identitas dan kongruensi universal serta menentukan bentuk kisi hasil bagi untuk masing-masing relasi.</p>
<h4>Poin bahasan</h4>
<p>• Menuliskan Δ_L dan ∇_L secara eksplisit. • Menentukan kelas-kelas ekuivalensi masing-masing. • Menjelaskan bahwa L/Δ_L≅L dan L/∇_L memiliki satu unsur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kongruensi θ pada kisi L adalah relasi ekuivalensi yang kompatibel dengan operasi temu dan gabung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan Δ_L={(x,x):x∈L} dan ∇_L=L×L. 2) Tentukan kelas-kelasnya: setiap kelas Δ_L hanya berisi satu unsur, sehingga L/Δ_L≅L; ∇_L memiliki satu kelas, sehingga L/∇_L adalah kisi satu unsur. 3) Periksa bahwa kedua relasi kompatibel dengan operasi temu dan gabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, kongruensi identitas Δ={(0,0),(a,a),(1,1)} memiliki tiga kelas yang masing-masing berisi satu unsur. Karena itu, hasil bagi C₃/Δ isomorfik dengan C₃. Kongruensi universal ∇=C₃×C₃ memiliki satu kelas, sehingga C₃/∇ adalah kisi satu unsur. Keduanya kompatibel dengan operasi temu dan gabung.
Latihan: Berapa kelas C₃/Δ dan C₃/∇?
Kunci: Masing-masing tiga kelas dan satu kelas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penulisan Δ_L dan ∇_L, penentuan kelas-kelas ekuivalensinya, serta penjelasan bahwa L/Δ_L≅L dan L/∇_L memiliki satu unsur.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-09B, B33-09C, B33-09D. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>B. Kekonveksan kelas kongruensi</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan tentang kekonveksan bergantung pada kompatibilitas kongruensi dengan operasi gabung dan pada urutan a≤b≤c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa jika a≤b≤c dan aθc, maka b=a∨b θ c∨b=c, lalu menggunakan transitivitas untuk menyimpulkan bahwa kelas-kelas kongruensi bersifat konveks.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan kompatibilitas gabung untuk memperoleh b=a∨b θ c∨b=c. • Menggunakan transitivitas untuk menyimpulkan aθb. • Menjelaskan bahwa kelas kongruensi tertutup terhadap unsur-unsur di antaranya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kelas suatu relasi ekuivalensi θ disebut konveks jika, setiap kali kelas itu memuat a dan c dengan a≤b≤c, kelas itu juga memuat b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil a≤b≤c dan aθc. 2) Terapkan kompatibilitas operasi gabung dengan b untuk memperoleh a∨b θ c∨b. 3) Gunakan a∨b=b dan c∨b=c, sehingga bθc. 4) Dari aθc dan bθc, gunakan simetri serta transitivitas untuk memperoleh aθb. Dengan demikian, b berada dalam kelas yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₄={0&lt;a&lt;b&lt;1}, partisi dengan kelas {0,a,b} dan {1} memiliki kelas-kelas konveks. Jika 0≤a≤b dan 0 setara dengan b, kompatibilitas gabung dengan a memberikan 0∨a setara dengan b∨a, yaitu a setara dengan b. Jadi, unsur yang berada di antara anggota suatu kelas juga termasuk dalam kelas tersebut.
Latihan: Apakah kelas {0,b} konveks?
Kunci: Tidak, karena a berada di antara 0 dan b.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian bahwa a≤b≤c dan aθc mengakibatkan b=a∨b θ c∨b=c, penggunaan transitivitas, dan kesimpulan bahwa kelas kongruensi tertutup terhadap unsur-unsur di antaranya.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-09A. Dipakai pada B33-09C, B33-09D, B33-09E. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>C. Irisan dua relasi kongruensi</h3></summary>
<p><strong>Catatan:</strong> Pada definisi kongruensi yang dibangkitkan, irisan diambil dari semua kongruensi yang memuat pasangan tertentu, bukan hanya dari beberapa kongruensi pilihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa irisan kongruensi tetap merupakan kongruensi serta menggunakan irisan untuk mendefinisikan kongruensi yang dibangkitkan oleh suatu pasangan.</p>
<h4>Poin bahasan</h4>
<p>• Menjelaskan bahwa sifat ekuivalensi dan kompatibilitas operasi terjaga pada irisan kongruensi. • Mendefinisikan kongruensi yang dibangkitkan oleh pasangan melalui irisan kongruensi yang memuat pasangan tersebut. • Menunjukkan bahwa kongruensi universal menjamin adanya kongruensi yang memuat pasangan itu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk keluarga kongruensi {θᵢ}, irisan ⋂ᵢθᵢ adalah relasi yang menghubungkan dua unsur tepat ketika keduanya berhubungan menurut setiap θᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa bahwa irisan relasi ekuivalensi tetap refleksif, simetris, dan transitif. 2) Jika dua unsur berhubungan menurut irisan, keduanya berhubungan menurut setiap kongruensi dalam keluarga. Kompatibilitas setiap kongruensi dengan temu dan gabung kemudian menjamin kompatibilitas irisan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃, relasi identitas Δ dan relasi universal ∇ adalah kongruensi. Irisannya ialah Δ∩∇=Δ, yang tetap merupakan relasi ekuivalensi dan kompatibel dengan operasi temu serta gabung. Secara umum, pasangan yang berhubungan menurut irisan berarti berhubungan menurut setiap kongruensi dalam keluarga. Karena operasi kompatibel pada setiap anggota keluarga, operasi itu juga kompatibel pada irisannya.
Latihan: Tentukan Δ∩∇.
Kunci: Δ.</p>
<h4>Batas Cakupan</h4>
<p>Membahas ketertutupan kongruensi terhadap irisan, definisi kongruensi yang dibangkitkan oleh pasangan sebagai irisan kongruensi yang memuat pasangan tersebut, dan peran kongruensi universal dalam memastikan keluarga itu tidak kosong.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-09A, B33-09B. Dipakai pada B33-09E. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>D. Partisi interval pada rantai</h3></summary>
<p><strong>Catatan:</strong> Saat memeriksa kompatibilitas partisi, pastikan operasi yang diuji adalah min dan max pada rantai yang sedang dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa partisi rantai berhingga menjadi blok-blok konveks menentukan kongruensi yang kompatibel dengan min dan max, serta menjelaskan hasil bagi rantai dan kegagalan partisi yang tidak konveks.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan bahwa partisi rantai berhingga menjadi blok-blok konveks kompatibel dengan min dan max. • Menentukan struktur hasil bagi sebagai rantai. • Menunjukkan kegagalan partisi yang tidak konveks melalui contoh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada rantai berhingga, blok konveks adalah himpunan yang memuat setiap unsur di antara dua anggotanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Urutkan blok-blok konveks sesuai urutan unsur-unsur dalam rantai. 2) Untuk kelas yang diwakili oleh blok-blok X dan Y, tentukan temu dan gabung melalui operasi min dan max pada wakilnya. Kekonveksan blok memastikan bahwa hasilnya tidak bergantung pada pilihan wakil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, partisi {{0,a},{1}} memiliki blok-blok konveks dan menghasilkan rantai hasil bagi dengan dua unsur. Partisi {{0,1},{a}} tidak konveks. Jika 0 setara dengan 1, kompatibilitas temu dengan a mengharuskan 0∧a=0 setara dengan 1∧a=a; karena itu, partisi tersebut harus menyatukan a juga. Rantai C₃ memiliki empat kongruensi.
Latihan: Apakah {{0},{a,1}} konveks?
Kunci: Ya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas partisi rantai berhingga menjadi blok-blok konveks, kompatibilitasnya dengan min dan max, pembentukan hasil bagi rantai, serta contoh kegagalan partisi yang tidak konveks.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-09A, B33-09B. Dipakai pada B33-22C. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>E. Contoh kongruensi pada hasil kali</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan bahwa relasi tersebut merupakan kongruensi menggunakan operasi hasil kali, yakni operasi yang dihitung pada tiap koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan relasi kesamaan koordinat pertama pada L×M dan membuktikan kompatibilitasnya pada tiap koordinat dalam contoh kongruensi hasil kali.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan relasi kesamaan koordinat pertama pada L×M. • Membuktikan kompatibilitas dengan operasi hasil kali melalui operasi pada tiap koordinat. • Menghubungkan relasi tersebut dengan inti proyeksi ke L.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada hasil kali kisi L×M, definisikan (x,y)θ(x′,y′) jika dan hanya jika x=x′. Kelas setiap unsur (a,b) adalah {a}×M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa bahwa kesamaan koordinat pertama merupakan relasi ekuivalensi pada L×M. 2) Operasi pada L×M dilakukan pada tiap koordinat. Koordinat pertama hasil temu atau gabung hanya bergantung pada koordinat pertama masukan; karena itu, relasi θ kompatibel dengan kedua operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₂×C₂, proyeksi π(x,y)=x memiliki kelas ekuivalensi {(0,0),(0,1)} dan {(1,0),(1,1)}. Setiap kelas memuat tepat dua unsur. Karena operasi pada hasil kali kisi dihitung pada tiap koordinat, kesamaan koordinat pertama kompatibel dengan operasi temu dan gabung.
Latihan: Berapa anggota setiap kelas π?
Kunci: Dua unsur.</p>
<h4>Batas Cakupan</h4>
<p>Membahas relasi kesamaan koordinat pertama pada L×M, kompatibilitasnya melalui operasi pada tiap koordinat, dan hubungannya dengan inti proyeksi ke L.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-09A, B33-09B, B33-09C. Penutup bab ini. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Kisi hasil bagi dan teorema isomorfisme pertama</h2></summary>
<p><strong>Catatan:</strong> Urutan pada kisi hasil bagi ditetapkan melalui operasi kelas, bukan membandingkan sembarang wakilnya. Definisi Bab: L/θ beranggotakan kelas ekuivalensi dengan [a] ∧ [b] = [a ∧ b], [a] ∨ [b] = [a ∨ b], dan [a] ≤ [b] jika dan hanya jika [a] ∧ [b] = [a]. Batas Bab: perbandingan langsung antarwakil tidak terdefinisi dengan baik.</p>
<details>
<summary><h3>A. Keterdefinisian operasi pada kelas</h3></summary>
<p><strong>Catatan:</strong> Kesamaan hasil operasi pada kelas berarti hasil-hasil itu setara menurut θ, bukan harus sama sebagai wakil di L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan kompatibilitas kongruensi untuk membuktikan bahwa operasi pada kelas hasil bagi terdefinisi dengan baik dan tidak bergantung pada pilihan wakil.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan kompatibilitas kongruensi terhadap temu dan gabung. • Membuktikan bahwa hasil operasi tidak bergantung pada pilihan dua wakil. • Menurunkan hukum-hukum kisi pada hasil bagi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada kisi hasil bagi L/θ, operasi didefinisikan dengan [a]∧[b]=[a∧b] dan [a]∨[b]=[a∨b]. Urutan kelas ditentukan oleh [a]≤[b] jika dan hanya jika [a]∧[b]=[a].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil wakil lain a′ dan b′ dengan aθa′ dan bθb′. 2) Gunakan kompatibilitas θ untuk memperoleh a∧b θ a′∧b′ dan a∨b θ a′∨b′. Dengan demikian, kelas hasil operasinya sama. 3) Turunkan hukum-hukum kisi pada kelas-kelas hasil bagi dari hukum-hukum kisi pada L, dengan operasi dilakukan pada kelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada B₂=C₂×C₂, ambil kongruensi θ dari proyeksi koordinat pertama dengan kelas A={(0,0),(0,1)} dan B={(1,0),(1,1)}. Operasi terdefinisi baik: [(0,0)]∨[(1,0)]=[(1,0)]=[(0,1)]∨[(1,1)], sebab (0,0)θ(0,1) dan (1,0)θ(1,1).
Latihan: Hitung [(0,1)]∧[(1,0)].
Kunci: A=[(0,0)].</p>
<h4>Batas Cakupan</h4>
<p>Membahas penggunaan kompatibilitas kongruensi untuk membuktikan bahwa operasi pada kelas hasil bagi tidak bergantung pada pilihan wakil, serta penurunan hukum-hukum kisi pada hasil bagi.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-10B, B33-10C, B33-10D. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>B. Relasi urutan pada kisi hasil bagi</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan monotonisitas, mulai dari a≤b pada kisi asal dan gunakan a∧b=a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan hubungan antara operasi kisi dan urutan untuk membuktikan bahwa proyeksi ke hasil bagi bersifat monoton.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan hubungan [a]≤[b] jika dan hanya jika [a]∧[b]=[a]. • Membuktikan bahwa proyeksi ke hasil bagi mempertahankan urutan. • Menjelaskan bahwa pembuktian tidak mensyaratkan setiap pasangan wakil dapat dibandingkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan pada kisi hasil bagi ditentukan oleh [a]≤[b] jika dan hanya jika [a]∧[b]=[a]. Proyeksi kanonik q:L→L/θ didefinisikan oleh q(a)=[a].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan hubungan antara urutan dan operasi temu untuk menentukan urutan pada kelas hasil bagi. 2) Ambil a≤b di L. Maka a∧b=a. 3) Gunakan bahwa proyeksi mempertahankan operasi temu: q(a)∧q(b)=q(a∧b)=q(a). 4) Simpulkan bahwa q(a)≤q(b).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada D₆={1,2,3,6}, ambil kongruensi θ dengan kelas A={1,2} dan B={3,6}. Urutan hasil bagi adalah A&lt;B, dengan A∧B=A dan A∨B=B. Proyeksi q(1)=q(2)=A dan q(3)=q(6)=B mempertahankan urutan serta operasi.
Latihan: Hitung q(2)∧q(3) dan q(1)∨q(6).
Kunci: A dan B.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penentuan urutan hasil bagi melalui operasi temu dan pembuktian bahwa proyeksi kanonik bersifat monoton.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-10A. Dipakai pada B33-10C, B33-10D, B33-10E. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>C. Teorema isomorfisme pertama pada kisi</h3></summary>
<p><strong>Catatan:</strong> Peta terinduksi memiliki kodomain Im f, bukan selalu seluruh kisi K; peta itu surjektif karena setiap unsur citra merupakan nilai f(a).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat mendefinisikan peta terinduksi f̄([a])=f(a) dan membuktikan bahwa peta tersebut terdefinisi dengan baik, injektif, surjektif ke citra, serta mempertahankan operasi kisi.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan peta terinduksi dengan [a]↦f(a). • Menggunakan definisi pasangan inti untuk membuktikan bahwa peta terdefinisi dengan baik dan injektif. • Membuktikan bahwa peta surjektif ke citra dan mempertahankan kedua operasi kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk peta kisi f:L→K, kongruensi inti Ker(f) didefinisikan dengan (a,b)∈Ker(f) jika dan hanya jika f(a)=f(b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan f̄([a])=f(a). 2) Jika [a]=[b], maka (a,b)∈Ker(f) sehingga f(a)=f(b) (terdefinisi baik); sebaliknya f̄([a])=f̄([b]) memberi f(a)=f(b) sehingga [a]=[b] (injektif). 3) Setiap y∈Im f berbentuk f(a)=f̄([a]), sehingga f̄ surjektif ke Im f. 4) f̄([a]∧[b])=f̄([a∧b])=f(a∧b)=f(a)∧f(b)=f̄([a])∧f̄([b]), dan serupa untuk gabung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Definisikan homomorfisme surjektif π:D₆→C₂ dengan π(1)=π(2)=0 dan π(3)=π(6)=1. Kongruensi Ker(π) mempartisi D₆ menjadi {1,2} dan {3,6}. Peta terinduksi π̄:D₆/Ker(π)→C₂ memetakan [{1,2}]↦0 dan [{3,6}]↦1, terdefinisi baik, bijektif, dan melestarikan operasi.
Latihan: Berapa kelas hasil bagi Ker(π)?
Kunci: Dua.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi peta terinduksi [a]↦f(a), penggunaan pasangan inti untuk membuktikan bahwa peta terdefinisi dengan baik dan injektif, pembuktian surjektivitas ke citra, serta pelestarian operasi temu dan gabung.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-08E, B33-10A, B33-10B. Dipakai pada B33-10E. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>D. Kisi hasil bagi berbatas</h3></summary>
<p><strong>Catatan:</strong> Saat menerapkan hasil ini, pastikan bahwa L benar-benar berbatas dan bahwa proyeksi yang digunakan mempertahankan temu serta gabung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menjelaskan bahwa proyeksi unsur terkecil dan terbesar kisi berbatas menjadi batas-batas hasil bagi, serta bahwa keduanya dapat disamakan hanya jika kongruensinya universal.</p>
<h4>Poin bahasan</h4>
<p>Jika L berbatas, proyeksi unsur terkecil dan terbesar menjadi batas-batas hasil bagi. • Unsur terkecil dan terbesar hanya dapat disamakan oleh kongruensi universal. • Jika kedua batas hasil bagi sama, hasil bagi hanya memiliki satu kelas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi L disebut berbatas jika memiliki unsur terkecil 0 dan unsur terbesar 1. Untuk kongruensi θ pada L, proyeksi hasil bagi ditulis q:L→L/θ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan q(0)∧q(a)=q(0) dan q(1)∨q(a)=q(1) untuk setiap a∈L. Dengan demikian, q(0) dan q(1) masing-masing merupakan batas bawah dan batas atas di hasil bagi. 2. Jika q(0)=q(1), maka 0 θ 1; untuk setiap x∈L, kompatibilitas memberi x=x∧1 θ x∧0=0, sehingga θ=∇ dan hasil bagi berunsur tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, hasil bagi oleh kongruensi identitas tetap memiliki dua batas berbeda, [0] dan [1]. Jika suatu kongruensi θ menyatukan 0 dan 1, maka 0≤x≤1 serta kompatibilitas terhadap temu dan gabung memaksa x θ 0 untuk setiap x; seluruh hasil bagi menjadi satu unsur. Latihan: Dapatkah hasil bagi berbatas memiliki [0]=[1] tetapi tetap mempunyai dua kelas? Kunci: Tidak.</p>
<h4>Batas Cakupan</h4>
<p>Membahas hasil bagi kisi berbatas dan peran proyeksi q:L→L/θ.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-10A, B33-10B. Dipakai pada B33-10E. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
<details>
<summary><h3>E. Pengangkatan kongruensi melalui homomorfisme</h3></summary>
<p><strong>Catatan:</strong> Dalam membentuk hubungan pada kelas-kelas hasil bagi, syarat θ⊆φ memastikan hubungan tersebut tidak bergantung pada wakil yang dipilih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menarik kongruensi pada hasil bagi kembali ke L melalui proyeksi dan memperoleh kongruensi pada L yang memuat θ.</p>
<h4>Poin bahasan</h4>
<p>Menarik kongruensi pada hasil bagi kembali ke L melalui proyeksi. • Memperoleh kongruensi pada L yang memuat θ. • Membangun korespondensi balik melalui kelas-kelas kongruensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan θ dan φ adalah kongruensi pada L dengan θ⊆φ, dan misalkan q:L→L/θ adalah proyeksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk kongruensi φ yang memuat θ, definisikan hubungan pada kelas-kelas L/θ dengan [a]θ∼[b]θ jika dan hanya jika a φ b. Definisi ini tidak bergantung pada pilihan wakil karena θ⊆φ. 2. Tarik kembali kongruensi pada L/θ melalui q. Hasilnya adalah kongruensi pada L yang memuat θ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃, ambil θ dengan kelas {0,a} dan {1}. Kongruensi universal pada hasil bagi C₃/θ dapat ditarik kembali melalui proyeksi q; semua pasangan unsur asal menjadi setara, sehingga diperoleh ∇ pada C₃, yang memuat θ. Secara umum, prapeta kongruensi pada hasil bagi adalah kongruensi asal yang mengandung θ. Latihan: Jika kongruensi pada hasil bagi adalah kongruensi identitas, apa prapetanya? Kunci: θ.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penarikan kongruensi pada L/θ melalui proyeksi q dan korespondensinya dengan kongruensi pada L yang memuat θ.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-10A, B33-10B, B33-10C. Penutup bab ini. Sumber: Grätzer (2011) Bab 1 dan Bab 3.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Kisi berbatas, atom, dan komplemen</h2></summary>
<p><strong>Catatan:</strong> Komplemen pada kisi berbatas umum tidak selalu tunggal tanpa sifat distributif. Definisi Bab: L berbatas memiliki 0 dan 1; b adalah komplemen a bila a ∧ b = 0 dan a ∨ b = 1; atom adalah unsur minimal tak nol. Batas Bab: kesetaraan kisi Boolean dan struktur gelanggangnya tetap dibahas di Buku 32.</p>
<details>
<summary><h3>A. Setiap kisi berhingga bersifat berbatas</h3></summary>
<p><strong>Catatan:</strong> Jangan menggunakan gabung semua unsur untuk menyimpulkan adanya unsur terbesar sebelum memastikan kisi berhingga dan tak kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menunjukkan bahwa gabung semua unsur kisi berhingga tak kosong menjadi 1 dan temu semua unsurnya menjadi 0, serta menggunakan konvensi untuk gabung dan temu keluarga kosong.</p>
<h4>Poin bahasan</h4>
<p>Gabung semua unsur menjadi 1 dan temu semua unsur menjadi 0. • Menggunakan hipotesis bahwa L berhingga dan tak kosong. • Menjelaskan konvensi gabung dan temu keluarga kosong.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi berbatas memiliki unsur terkecil 0 dan unsur terbesar 1. Unsur b disebut komplemen dari a jika a∧b=0 dan a∨b=1. Atom adalah unsur minimal tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gabungkan semua unsur L. Hasilnya merupakan batas atas setiap unsur L, sehingga menjadi unsur terbesar 1. 2. Temukan semua unsur L. Hasilnya merupakan batas bawah setiap unsur L, sehingga menjadi unsur terkecil 0. 3. Terapkan konvensi keluarga kosong: sup ∅ = 0 (unsur terkecil) dan inf ∅ = 1 (unsur terbesar).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setiap kisi berhingga tak kosong memiliki batas bawah dan batas atas. Pada C₃={0&lt;a&lt;1}, gabung semua unsur adalah 1 dan temu semua unsur adalah 0; karena itu 0 adalah unsur terkecil dan 1 adalah unsur terbesar. Untuk keluarga kosong, konvensinya sup∅=0 dan inf∅=1. Latihan: Tentukan sup{0,a,1} dan inf{0,a,1}. Kunci: 1 dan 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku untuk kisi berhingga tak kosong.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-11B, B33-11C, B33-11D. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details>
<summary><h3>B. Atom dan koatom</h3></summary>
<p><strong>Catatan:</strong> Ketika membaca diagram, pastikan bahwa tidak ada unsur di antara atom dan 0, atau di antara koatom dan 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat mendefinisikan atom sebagai unsur minimal di atas 0 dan koatom sebagai unsur maksimal di bawah 1, serta membedakan keduanya dari unsur gabung-tak-teruraikan secara umum.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan atom sebagai unsur minimal di atas 0 dan koatom sebagai unsur maksimal di bawah 1. • Membedakan atom dan koatom dari unsur gabung-tak-teruraikan secara umum. • Membaca atom dan koatom pada diagram kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Atom p adalah unsur yang memenuhi p &gt; 0 dan tidak ada x dengan 0 &lt; x &lt; p. Koatom q adalah unsur yang memenuhi q&lt;1 dan tidak ada x dengan q&lt;x&lt;1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk menentukan atom, cari unsur p &gt; 0 yang tidak memiliki unsur di antara 0 dan p. 2. Untuk menentukan koatom, cari unsur q&lt;1 yang tidak memiliki unsur di antara q dan 1. 3. Periksa secara terpisah sifat gabung-tak-teruraikan: sifat ini tidak selalu berarti unsur tersebut merupakan atom.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai 0&lt;a&lt;b&lt;1, atom adalah unsur yang menutupi 0, yaitu a; koatom adalah unsur yang ditutupi 1, yaitu b. Unsur b gabung-tak-teruraikan, tetapi bukan atom karena a berada di bawahnya. Latihan: Tentukan atom dan koatom pada M₃. Kunci: Ketiga atom a,b,c sekaligus merupakan koatom karena masing-masing menutupi 0 dan ditutupi 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi atom dan koatom dalam kisi berbatas serta perbedaannya dari gabung-tak-teruraikan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-11A. Dipakai pada B33-11D, B33-11E. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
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
  <p>Alat: B33-11A; Pemakai: B33-11D, B33-11E; Keterkaitan: Pada B33-11D (Rantai C₃ Tidak Berkomplemen), pembaca memeriksa apakah unsur tengah a memiliki komplemen; bekal dari B33-11C ialah bahwa komplemen unsur batas 0 dan 1 tunggal, sedangkan keberadaan maupun ketunggalan komplemen unsur interior tidak dijamin secara umum. Pada B33-11E (Saksi Ketaktunggalan di M₃), hasil ini menjadi pembanding untuk contoh atom yang memiliki lebih dari satu komplemen. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 4: Modular, Distributive and Boolean Lattices.</p>

</details>
<details>
<summary><h3>D. Rantai tiga unsur tidak berkomplemen</h3></summary>
<p><strong>Catatan:</strong> Dalam C₃, alasan hanya 0 yang dapat memenuhi a∧x=0 adalah karena temu pada rantai mengambil nilai minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa kisi distributif berbatas belum tentu berkomplemen dengan menguji semua kandidat komplemen untuk unsur a pada C₃.</p>
<h4>Poin bahasan</h4>
<p>Menguji kandidat 0, a, dan 1 sebagai komplemen a. • Menggunakan syarat a∧b=0 untuk memaksa kandidat b=0. • Menunjukkan bahwa gabung a∨0=a, sehingga syarat komplemen gagal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rantai C₃={0&lt;a&lt;1} adalah kisi berbatas. Unsur b merupakan komplemen a jika a∧b=0 dan a∨b=1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa semua kandidat b∈{0,a,1}. Karena operasi temu adalah nilai minimum, syarat a∧b=0 hanya dipenuhi oleh b=0. 2. Untuk kandidat b=0, diperoleh a∨0=a≠1. Jadi a tidak mempunyai komplemen. 3. Simpulkan bahwa tidak ada unsur di C₃ yang menjadi komplemen bagi a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai 0&lt;a&lt;1, kandidat komplemen a adalah 0,a,1. Untuk x=0, (a∧x,a∨x)=(0,a); untuk x=a hasilnya (a,a); untuk x=1 hasilnya (a,1). Tidak ada pasangan hasil (0,1), sehingga a tidak memiliki komplemen. Latihan: Tentukan komplemen 0 dan 1. Kunci: Komplemen 0 adalah 1 dan komplemen 1 adalah 0.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada kandidat komplemen 0, a, dan 1 dalam C₃ serta operasi temu dan gabung pada rantai tersebut.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-11A, B33-11B, B33-11C. Dipakai pada B33-11E. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details>
<summary><h3>E. Komplemen relatif pada interval</h3></summary>
<p><strong>Catatan:</strong> Saat memeriksa komplemen relatif, gunakan batas bawah dan batas atas interval yang sedang dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan bahwa komplemen relatif dalam interval [a,b] harus memenuhi temu sama dengan a dan gabung sama dengan b, serta membedakannya dari komplemen global.</p>
<h4>Poin bahasan</h4>
<p>Dalam interval [a,b], komplemen relatif mensyaratkan temu a dan gabung b. • Membedakan komplemen relatif dari komplemen global yang menggunakan 0 dan 1. • Memberikan contoh kegagalan komplemen relatif pada interval rantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk x∈[a,b], unsur y∈[a,b] disebut komplemen relatif x dalam interval [a,b] jika x∧y=a dan x∨y=b. Syarat ini menggunakan batas interval, bukan selalu batas global 0 dan 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk mencari komplemen relatif y bagi x dalam [a,b], uji kedua persamaan x∧y=a dan x∨y=b. 2. Pada rantai [a,b] dengan a&lt;x&lt;b, syarat temu x∧y=a memaksa y=a. Namun, x∨a=x≠b, sehingga komplemen relatif tidak ada. 3. Bandingkan hasilnya dengan komplemen global dan simpulkan bahwa komplemen relatif juga gagal pada rantai berunsur lebih dari dua.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam rantai 0&lt;a&lt;b&lt;1, pertimbangkan interval [0,1] dan unsur a. Komplemen relatif y harus memenuhi a∧y=0 dan a∨y=1. Karena temu adalah minimum, syarat pertama memaksa y=0; tetapi a∨0=a≠1. Jadi a tidak memiliki komplemen relatif dalam interval itu. Latihan: Apakah 0 memiliki komplemen relatif di [0,1]? Kunci: Ya, yaitu 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi komplemen relatif dalam interval [a,b] dan perbedaannya dari komplemen global.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-11A, B33-11B, B33-11C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Sifat distributif dan pemisahan sifat</h2></summary>
<p><strong>Catatan:</strong> Satu identitas distributif sudah mengakibatkan bentuk dualnya melalui hukum-hukum kisi. Definisi Bab: hukum distributif menyatakan a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c) beserta dualnya. Batas Bab: tidak semua kisi modular bersifat distributif.</p>
<details>
<summary><h3>A. Pertidaksamaan distributif universal</h3></summary>
<p><strong>Catatan:</strong> Untuk memperoleh ketaksamaan, cukup tunjukkan bahwa r berada di bawah kedua unsur a dan b∨c; sebagai batas bawah terbesar keduanya, a∧(b∨c) berada di atas r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan ketaksamaan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonisitas dan menjelaskan bahwa kesamaan memerlukan hukum distributif.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan (a∧b)∨(a∧c)≤a∧(b∨c) menggunakan monotonisitas. • Menjelaskan bahwa kesamaan tambahan merupakan hukum distributif. • Menggunakan contoh dengan ketaksamaan ketat sebagai saksi bahwa hukum distributif gagal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum distributif menyatakan a∧(b∨c)=(a∧b)∨(a∧c), beserta hukum dualnya untuk ∨ terhadap ∧. Dengan r=(a∧b)∨(a∧c), ketaksamaan umum yang dibahas adalah r≤a∧(b∨c).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Setiap suku a∧b dan a∧c berada di bawah a. Keduanya juga berada di bawah b∨c karena b≤b∨c dan c≤b∨c, serta operasi temu bersifat monoton. 2. Gabung kedua suku tersebut, yaitu r, juga berada di bawah a dan b∨c. Karena itu, r≤a∧(b∨c). 3. Jelaskan bahwa arah sebaliknya memerlukan identitas distributif, dan contoh ketaksamaan ketat membuktikan ketakdistributifan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M₃ dengan atom berbeda a,b,c, berlaku b∨c=1 dan a∧1=a. Namun a∧b=a∧c=0, sehingga (a∧b)∨(a∧c)=0&lt;a∧(b∨c)=a. Jadi ketaksamaan umum dapat ketat dan M₃ tidak distributif. Latihan: Hitung a∧(b∨c) dan (a∧b)∨(a∧c). Kunci: a dan 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas ketaksamaan umum dari monotonisitas, kesamaan yang diberikan oleh hukum distributif, dan contoh ketaksamaan ketat pada M₃.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-12B, B33-12C, B33-12D. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details>
<summary><h3>B. Bukti dual hukum distributif</h3></summary>
<p><strong>Catatan:</strong> Sebelum menerapkan identitas ini, pastikan struktur yang dibahas memenuhi hipotesis distributivitas yang digunakan dalam pengembangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan identitas dual distributivitas dengan mengembangkan (a∨b)∧(a∨c) menggunakan distributivitas dan menyederhanakannya dengan hukum penyerapan.</p>
<h4>Poin bahasan</h4>
<p>Mengembangkan (a∨b)∧(a∨c) dengan menerapkan distributivitas dua kali. • Menggunakan hukum penyerapan untuk memperoleh a∨(b∧c). • Memperoleh implikasi sebaliknya dengan menukar operasi temu dan gabung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada kisi, ∧ menyatakan operasi temu dan ∨ menyatakan operasi gabung. Jika temu distributif terhadap gabung, identitas dualnya adalah (a∨b)∧(a∨c)=a∨(b∧c).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kembangkan ruas kiri dengan distributivitas: (a∨b)∧(a∨c)=((a∨b)∧a)∨((a∨b)∧c). 2) Gunakan distributivitas sekali lagi pada suku kedua, sehingga diperoleh ((a∨b)∧a)∨((a∧c)∨(b∧c)). 3) Terapkan hukum penyerapan (a∨b)∧a=a dan a∨(a∧c)=a untuk memperoleh a∨(b∧c).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), ambil A={1}, B=∅, dan C={2}. Ruas kiri adalah (A∪B)∩(A∪C)={1}∩{1,2}={1}, sedangkan ruas kanan adalah A∪(B∩C)={1}∪∅={1}. Latihan: Hitung (A∩B)∪(A∩C). Kunci: ∅.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengembangan identitas (a∨b)∧(a∨c), penggunaan hukum penyerapan, dan perolehan implikasi sebaliknya dengan pertukaran operasi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-12A. Dipakai pada B33-12C, B33-12D, B33-12E. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details>
<summary><h3>C. Semua rantai bersifat distributif</h3></summary>
<p><strong>Catatan:</strong> Keterbandingan unsur merupakan alasan utama pembuktian ini berlaku; jangan menggunakannya pada kisi yang tidak berupa rantai tanpa pembuktian tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan keterbandingan setiap dua unsur dalam rantai untuk membuktikan hukum distributif melalui evaluasi operasi minimum dan maksimum.</p>
<h4>Poin bahasan</h4>
<p>Memisahkan pembuktian ke dalam kasus b≤c atau c≤b. • Mengevaluasi temu dan gabung sebagai minimum dan maksimum. • Menyimpulkan berlakunya identitas distributif pada rantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rantai adalah kisi yang setiap dua unsurnya dapat dibandingkan. Dalam rantai, temu adalah minimum dan gabung adalah maksimum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil sembarang a,b,c dalam rantai. 2) Jika b≤c, maka b∨c=c dan a∧b≤a∧c. 3) Karena itu, (a∧b)∨(a∧c)=a∧c=a∧(b∨c). 4) Jika c≤b, pertukarkan peran b dan c; identitas yang sama diperoleh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, ambil x=0, y=a, dan z=1. Maka x∧(y∨z)=0∧1=0, sedangkan (x∧y)∨(x∧z)=0∨0=0. Untuk sembarang tiga unsur rantai, y dan z selalu sebanding; kasus y≤z atau z≤y menghasilkan identitas yang sama dengan menggunakan minimum dan maksimum. Latihan: Hitung a∧(0∨1). Kunci: a.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku untuk rantai, dengan menggunakan keterbandingan setiap pasangan unsur serta penafsiran temu dan gabung sebagai minimum dan maksimum.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-12A, B33-12B. Dipakai pada B33-12D. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details>
<summary><h3>D. Hasil kali dan subkisi distributif</h3></summary>
<p><strong>Catatan:</strong> Dalam pembuktian untuk citra homomorfik, pastikan setiap unsur citra yang digunakan memiliki prapeta di domain; hal ini dijamin oleh kesurjektifan ke citra.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menjelaskan bahwa subkisi, hasil kali kisi distributif, dan citra homomorfik surjektif mempertahankan identitas distributif.</p>
<h4>Poin bahasan</h4>
<p>Menjelaskan bahwa subkisi mewarisi identitas dan hasil kali memenuhinya pada setiap koordinat. • Membuktikan bahwa citra homomorfik mewarisi identitas dengan memilih prapeta. • Menyatakan bahwa homomorfisme harus surjektif ke citra yang sedang dibahas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi distributif adalah kisi yang memenuhi hukum distributif. Subkisi menggunakan operasi temu dan gabung yang diwarisi dari kisi asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk subkisi, ambil unsur-unsur di dalamnya dan gunakan identitas distributif yang berlaku di kisi asal; hasil operasinya tetap berada di subkisi. 2) Untuk hasil kali kisi, terapkan identitas distributif pada setiap koordinat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada hasil kali C₂ × C₃ dengan C₂ = {0 &lt; 1} dan C₃ = {0 &lt; a &lt; 1}, ambil x = (1, a), y = (0, 1), dan z = (1, 0). Ruas kiri memberi y ∨ z = (1, 1), sehingga x ∧ (y ∨ z) = (1, a) ∧ (1, 1) = (1, a). Ruas kanan memberi x ∧ y = (0, a) dan x ∧ z = (1, 0), sehingga (x ∧ y) ∨ (x ∧ z) = (0, a) ∨ (1, 0) = (1, a). Kedua ruas sama karena setiap koordinat distributif. Latihan: Apakah subkisi dari kisi distributif selalu distributif? (Kunci: Ya, karena identitas distributif diwarisi langsung.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan meliputi pewarisan identitas distributif oleh subkisi, penerapannya pada setiap koordinat hasil kali, serta pewarisannya oleh citra homomorfik surjektif.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-12A, B33-12B, B33-12C. Dipakai pada B33-22A. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details>
<summary><h3>E. Ketunggalan komplemen pada kisi distributif</h3></summary>
<p><strong>Catatan:</strong> Langkah b∧(a∨c) memerlukan distributivitas, sedangkan penggantian a∨c dengan 1 dan b∧a dengan 0 memerlukan bahwa b dan c benar-benar komplemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa dua komplemen suatu unsur dalam kisi berbatas distributif harus sama tanpa menganggap bahwa setiap unsur mempunyai komplemen.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan bahwa b dan c adalah komplemen dari a. • Membuktikan b=b∧c dengan distributivitas dan hukum komplemen. • Menyimpulkan keunikan jika komplemen ada, tanpa menyimpulkan keberadaan komplemen untuk setiap unsur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi berbatas dengan unsur terkecil 0 dan unsur terbesar 1, komplemen b dari a memenuhi a∧b=0 dan a∨b=1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Misalkan b dan c adalah komplemen dari a di kisi berbatas distributif L. 2) Gunakan a∨c=1 dan distributivitas: b=b∧1=b∧(a∨c)=(b∧a)∨(b∧c). 3) Karena b∧a=0, diperoleh b=b∧c. 4) Dengan menukar peran b dan c, diperoleh c=b∧c, sehingga b=c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), ambil x={1}. Komplemen y harus memenuhi x∩y=∅ dan x∪y={1,2}; kedua syarat itu memaksa y={2}. Jika z juga komplemen, maka y=y∩(x∪z)=(y∩x)∪(y∩z)=y∩z; dengan menukar y dan z, diperoleh z=y. Latihan: Tentukan komplemen {2}. Kunci: {1}.</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku pada kisi berbatas distributif dan menyatakan keunikan dua komplemen dari unsur yang sama.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-12A, B33-12B. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 4.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Hukum modular dan kisi subruang</h2></summary>
<p><strong>Catatan:</strong> Hukum modular hanya berlaku bersyarat ketika a ≤ c, sehingga lebih lemah daripada distributivitas. Definisi Bab: jika a ≤ c maka a ∨ (b ∧ c) = (a ∨ b) ∧ c; pada kisi subruang, temu ialah irisan dan gabung ialah jumlah subruang. Batas Bab: tidak membahas geometri proyektif atau teori dimensi umum.</p>
<details>
<summary><h3>A. Sifat distributif mengakibatkan modular</h3></summary>
<p><strong>Catatan:</strong> Penggantian a∧c dengan a bergantung pada syarat a≤c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa setiap kisi distributif memenuhi hukum modular dengan menggunakan syarat a≤c dan identitas distributivitas.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan a≤c untuk memperoleh a∧c=a. • Mengembangkan (a∨b)∧c dengan distributivitas. • Menyederhanakan hasil menjadi a∨(b∧c).</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum modular menyatakan bahwa a≤c⇒a∨(b∧c)=(a∨b)∧c. Dalam kisi subruang, temu adalah irisan dan gabung adalah jumlah subruang. Setiap kisi distributif memenuhi hukum modular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dari (a∨b)∧c. 2) Gunakan distributivitas untuk memperoleh (a∧c)∨(b∧c). 3) Karena a≤c, berlaku a∧c=a. 4) Hasilnya a∨(b∧c), sehingga hukum modular terbukti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi distributif P({1,2,3}), ambil A={1}, B={2}, dan C={1,3}; berlaku A⊆C. Ruas kiri adalah (A∪B)∩C={1,2}∩{1,3}={1}. Ruas kanan adalah A∪(B∩C)={1}∪∅={1}. Latihan: Hitung kedua ruas untuk A={2}, B={3}, dan C={1,2}. Kunci: Kedua ruas adalah {2}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membuktikan bahwa distributivitas mengakibatkan modularitas dengan menggunakan a≤c.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-13B, B33-13C, B33-13D. Sumber: Davey &amp; Priestley (2002) Bab 4; George Grätzer, Lattice Theory: Foundation (2011), Bab 5.</p>
</details>
<details>
<summary><h3>B. Pertidaksamaan modular universal</h3></summary>
<p><strong>Catatan:</strong> Contoh N₅ memperlihatkan bahwa ketaksamaan umum dapat ketat, bukan bahwa ketaksamaannya gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan ketaksamaan modular yang selalu berlaku dan menjelaskan bahwa ketatnya ketaksamaan tidak membantah hukum kisi.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan syarat a≤c. • Membuktikan a∨(b∧c) berada di bawah c dan a∨b. • Menyimpulkan ketaksamaan umum dan mengidentifikasi ketaksamaan arah sebaliknya sebagai isi modularitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan a≤c, ketaksamaan umum yang berlaku adalah a∨(b∧c)≤(a∨b)∧c. Kesamaan pada ketaksamaan ini merupakan isi hukum modular dalam kondisi a≤c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan r=a∨(b∧c) dan anggap a≤c. Karena a≤c dan b∧c≤c, diperoleh r≤c. 2) Karena a≤a∨b dan b∧c≤b≤a∨b, diperoleh r≤a∨b. 3) Maka r≤(a∨b)∧c. Ketaksamaan arah sebaliknya tidak selalu berlaku; ketaksamaan itulah yang harus dibuktikan untuk memperoleh hukum modular.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika a≤c, maka a∨(b∧c)≤(a∨b)∧c. Pada N₅ dengan 0&lt;a&lt;b&lt;1 dan c tidak sebanding dengan a maupun b, ambil a≤b dan unsur d=c. Diperoleh a∨(c∧b)=a, sedangkan (a∨c)∧b=b. Latihan: Mengapa ruas kiri selalu berada di bawah ruas kanan? Kunci: a∨(b∧c) berada di bawah a∨b dan di bawah c, sehingga berada di bawah temu keduanya.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membuktikan ketaksamaan umum dengan syarat a≤c serta menunjukkan melalui N₅ bahwa kesamaan tidak selalu berlaku.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-13A. Dipakai pada B33-13C, B33-13E. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>C. Kemodularan kisi subruang</h3></summary>
<p><strong>Catatan:</strong> Dalam inklusi balik, syarat A⊆C memastikan bahwa a∈C, sehingga pengurangan u−a tetap berada di C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan hukum modular untuk subruang dengan menulis u∈(A+B)∩C sebagai u=a+b dan menggunakan A⊆C untuk memperoleh b=u−a∈B∩C.</p>
<h4>Poin bahasan</h4>
<p>Mengambil u∈(A+B)∩C dan menulis u=a+b dengan A⊆C. • Menyimpulkan b=u−a∈B∩C. • Membuktikan kedua inklusi untuk memperoleh kesamaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang A,B,C dengan A⊆C, hukum modular menyatakan A+(B∩C)=(A+B)∩C. Penjumlahan subruang adalah operasi gabung, sedangkan irisan subruang adalah operasi temu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika v=a+b dengan a∈A dan b∈B∩C, maka v∈A+B. Karena A⊆C dan b∈C, berlaku v∈C. Jadi, A+(B∩C)⊆(A+B)∩C. 2) Sebaliknya, ambil u∈(A+B)∩C. Tuliskan u=a+b dengan a∈A dan b∈B. Karena u∈C dan a∈A⊆C, diperoleh b=u−a∈C, sehingga b∈B∩C. Maka u∈A+(B∩C). 3) Kedua inklusi memberikan A+(B∩C)=(A+B)∩C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam V=ℚ³, tetapkan A=span(e₁), B=span(e₂), dan C=span(e₁,e₃). Karena A⊆C, (A+B)∩C=span(e₁,e₂)∩span(e₁,e₃)=span(e₁)=A. Sementara itu, A+(B∩C)=A+{0}=A. Latihan: Tentukan B∩C. Kunci: {0}.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku untuk subruang A,B,C dengan A⊆C, menggunakan operasi penjumlahan dan irisan subruang.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03D, B33-13A, B33-13B. Dipakai pada B33-13D. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>D. Kisi subruang yang tidak distributif</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan kegagalan identitas, penting memastikan bahwa V+W=ℚ² dan bahwa irisan setiap pasangan garis berbeda adalah {0}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa hukum distributif gagal pada kisi subruang ℚ² dengan menggunakan tiga garis berbeda.</p>
<h4>Poin bahasan</h4>
<p>Memilih tiga garis berbeda U,V,W⊂ℚ². • Menghitung U∩(V+W). • Membandingkan hasilnya dengan (U∩V)+(U∩W).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada kisi subruang ℚ², temu adalah irisan dan gabung adalah jumlah subruang. Hukum distributif yang diperiksa adalah U∩(V+W)=(U∩V)+(U∩W).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih tiga garis berbeda U,V,W di ℚ². 2) Setiap dua garis berbeda membentang seluruh ℚ², sehingga V+W=ℚ² dan U∩(V+W)=U. 3) Setiap dua garis berbeda beririsan di {0}, sehingga U∩V=U∩W={0} dan (U∩V)+(U∩W)={0}. 4) Karena U≠{0}, kedua ruas berbeda dan hukum distributif gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam kisi subruang ℚ², ambil U=span{(1,0)}, V=span{(0,1)}, dan W=span{(1,1)}. Karena V+W=ℚ², diperoleh U∩(V+W)=U. Namun, U∩V=U∩W={0}, sehingga (U∩V)+(U∩W)={0}. Kedua ruas berbeda, jadi hukum distributif gagal. Latihan: Hitung U∩V dan U∩W. Kunci: Keduanya {0}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menunjukkan kegagalan identitas distributif tertentu pada kisi subruang ℚ² melalui tiga garis berbeda.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-13A, B33-13C. Dipakai pada B33-13E. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>E. Swadualitas hukum modular</h3></summary>
<p><strong>Catatan:</strong> Saat menurunkan hukum modular dual, pastikan urutan pembanding dan nama variabel tetap konsisten: syarat z≤x menghasilkan x∧(y∨z)=(x∧y)∨z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menurunkan bentuk ekuivalen hukum modular dengan syarat b≤c melalui pembalikan urutan dan memeriksa penggantian variabel pada hukum modular dual.</p>
<h4>Poin bahasan</h4>
<p>Menurunkan bentuk ekuivalen dengan syarat b≤c melalui pembalikan urutan. • Memeriksa penggantian variabel. • Menjelaskan sifat modular yang bersifat swa-dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum modular dual adalah bentuk hukum modular pada kisi berurutan terbalik, yang dinotasikan sebagai hukum modular dalam L^op.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Balik urutan pada hipotesis hukum modular sehingga syaratnya menjadi x≥z, lalu tukar operasi gabung dan temu. Hasilnya ialah x∧(y∨z)=(x∧y)∨z. 2) Untuk menuliskan bentuk dengan syarat b≤c, tetapkan x=c dan z=b. Dengan demikian, diperoleh c∧(y∨b)=(c∧y)∨b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam kisi subruang, identitas modular pada urutan terbalik dapat ditulis x∧(y∨z)=(x∧y)∨z dengan z≤x. Ambil x=ℚ², y=span(e₁), dan z=span(e₂). Sisi kiri adalah ℚ²∩ℚ²=ℚ², sedangkan sisi kanan adalah span(e₁)+span(e₂)=ℚ². Latihan: Sebutkan syarat penting pada z. Kunci: z≤x.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan bentuk hukum modular dual dengan syarat b≤c melalui pembalikan urutan, pemeriksaan penggantian variabel, dan penjelasan sifat modular yang bersifat swa-dual.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-13A, B33-13B. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Kisi M₃ dan N₅ sebagai contoh penyangkal</h2></summary>
<p><strong>Catatan:</strong> Tabel urutan dan operasi eksplisit mencegah kesalahan pembacaan diagram Hasse. Definisi Bab: M₃ = {0, a, b, c, 1} memiliki tiga atom tak sebanding; N₅ memuat rantai 0 &lt; a &lt; b &lt; 1 dan cabang 0 &lt; c &lt; 1. Batas Bab: tidak membuktikan teorema karakterisasi subkisi terlarang secara umum.</p>
<details>
<summary><h3>A. Operasi temu dan gabung pada M₃</h3></summary>
<p><strong>Catatan:</strong> Dalam menyusun tabel M₃, bedakan pasangan atom berbeda dari pasangan sebanding: pasangan atom berbeda memiliki temu 0 dan gabung 1, sedangkan pasangan sebanding mengikuti urutannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan temu dan gabung atom-atom berbeda serta menjelaskan peran elemen ujung sebagai batas pada M₃.</p>
<h4>Poin bahasan</h4>
<p>Menentukan bahwa temu atom-atom berbeda adalah 0 dan gabungnya adalah 1. • Menjelaskan bahwa elemen ujung berperan sebagai batas. • Membangun operasi temu dan gabung untuk semua pasangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi M₃ terdiri atas 0, 1, dan tiga atom yang saling tak sebanding; secara lokal, M₃={0,a,b,c,1}, dengan atom a, b, dan c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk pasangan yang sebanding, tentukan temu sebagai unsur yang lebih kecil dan gabung sebagai unsur yang lebih besar. 2) Untuk dua atom berbeda, gunakan fakta bahwa satu-satunya batas bawah bersama adalah 0 dan satu-satunya batas atas bersama adalah 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M₃={0,a,b,c,1}, dua atom berbeda memenuhi a∧b=0 dan a∨b=1. Untuk pasangan sebanding, berlaku a∧1=a dan a∨1=1. Setiap pasangan memiliki temu dan gabung, sehingga tabel operasi dapat dibangun dari dua pola tersebut. Latihan: Hitung b∧c dan b∨c. Kunci: b∧c=0 dan b∨c=1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas temu dan gabung atom-atom berbeda di M₃, peran elemen ujung sebagai batas, dan penentuan operasi untuk semua pasangan di kisi tersebut.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-14B, B33-14C, B33-14F. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>B. Kisi M₃ berkomplemen tetapi tidak distributif</h3></summary>
<p><strong>Catatan:</strong> Untuk menyimpulkan bahwa M₃ tidak distributif, perbandingan kedua ruas harus diselesaikan sampai diperoleh a dan 0, lalu dipastikan bahwa a≠0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menunjukkan bahwa a memiliki komplemen b dan c serta menggunakan keduanya untuk membuktikan kegagalan hukum distributif di M₃.</p>
<h4>Poin bahasan</h4>
<p>Menunjukkan bahwa a memiliki komplemen b dan c. • Menghitung a∧(b∨c)=a, sedangkan ruas kanannya bernilai 0. • Memberikan saksi bahwa M₃ tidak distributif.</p>
<h4>Definisi &amp; notasi</h4>
<p>M₃ adalah kisi dengan tiga atom a, b, dan c. Dalam kisi ini, a∧b=a∧c=0 dan a∨b=a∨c=1, sehingga b dan c masing-masing merupakan komplemen a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Verifikasi bahwa a∧b=a∧c=0 dan a∨b=a∨c=1. Dengan demikian, a memiliki dua komplemen, yaitu b dan c. 2) Hitung a∧(b∨c)=a∧1=a. Sementara itu, (a∧b)∨(a∧c)=0∨0=0. Karena a≠0, hukum distributif gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam M₃, unsur atom a memiliki dua komplemen berbeda, b dan c: a∧b=a∧c=0 serta a∨b=a∨c=1. Namun, hukum distributif gagal karena a∧(b∨c)=a∧1=a, sedangkan (a∧b)∨(a∧c)=0∨0=0. Karena a≠0, kedua sisi tidak sama. Latihan: Apakah M₃ distributif? Kunci: Tidak.</p>
<h4>Batas Cakupan</h4>
<p>Membahas komplemen a, perhitungan a∧(b∨c)=a sementara (a∧b)∨(a∧c)=0, dan penggunaan perhitungan itu sebagai saksi kegagalan distributivitas di M₃.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-14A. Dipakai pada B33-14C, B33-14F. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>C. Verifikasi kemodularan M₃</h3></summary>
<p><strong>Catatan:</strong> Langkah penting dalam pembuktian ini adalah memastikan bahwa tiga kasus tersebut benar-benar mencakup setiap pasangan x≤z di M₃; setelah itu, hukum modular diperiksa pada tiap kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan kemodularan M₃ dengan menunjukkan bahwa untuk setiap x≤z, kasus x=0, z=1, atau x=z mencakup semua pasangan tersebut dan hukum modular berlaku pada setiap kasus.</p>
<h4>Poin bahasan</h4>
<p>Menentukan bahwa untuk x≤z, kasus x=0, z=1, atau x=z mencakup semua pasangan sebanding. • Memeriksa secara langsung hukum modular pada setiap kasus. • Menyimpulkan bahwa M₃ modular.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hukum modular menyatakan bahwa jika x≤z, maka x∨(y∧z)=(x∨y)∧z. Pada M₃, setiap pasangan x≤z termasuk dalam salah satu kasus x=0, z=1, atau x=z.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika x=0, kedua ruas hukum modular menjadi y∧z. 2) Jika z=1, kedua ruas menjadi x∨y. 3) Jika x=z, kedua ruas menjadi x∨(y∧x)=x dan (x∨y)∧x=x. Ketiga kasus mencakup semua pasangan x≤z di M₃, sehingga M₃ modular.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam M₃, uji hukum modular x∨(y∧z)=(x∨y)∧z untuk x≤z. Jika x=0, kedua ruas menjadi y∧z. Jika z=1, kedua ruas menjadi x∨y. Jika x=z, kedua ruas sama dengan x, sebab x∨(y∧x)=x dan (x∨y)∧x=x. Semua pasangan terurut di M₃ termasuk salah satu kasus ini, sehingga M₃ modular. Latihan: Sebutkan status modular M₃. Kunci: Modular.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menelaah pembuktian kemodularan M₃ melalui tiga kasus untuk x≤z: x=0, z=1, atau x=z.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-14A, B33-14B. Dipakai pada B33-14F. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>D. Tabel operasi kisi N₅</h3></summary>
<p><strong>Catatan:</strong> Saat menyusun tabel N₅, pertahankan syarat 0&lt;a&lt;b&lt;1 dan posisi c yang tidak sebanding dengan a maupun b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menuliskan hubungan temu dan gabung antara c dengan a dan b serta menentukan operasi pada pasangan yang berada di rantai dalam N₅.</p>
<h4>Poin bahasan</h4>
<p>Menuliskan c∧a=c∧b=0 dan c∨a=c∨b=1. • Menentukan temu dan gabung pasangan pada rantai dengan operasi minimum dan maksimum. • Memastikan bahwa setiap pasangan di N₅ memiliki temu dan gabung.</p>
<h4>Definisi &amp; notasi</h4>
<p>N₅ adalah kisi pentagon dengan rantai 0&lt;a&lt;b&lt;1 dan elemen c yang memenuhi 0&lt;c&lt;1 serta tidak sebanding dengan a maupun b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk pasangan pada rantai 0&lt;a&lt;b&lt;1, tentukan temu sebagai unsur yang lebih kecil dan gabung sebagai unsur yang lebih besar. 2) Untuk pasangan silang c dengan a atau b, gunakan temu 0 dan gabung 1. Hubungan ini melengkapi penentuan temu dan gabung bagi semua pasangan di N₅.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi pentagon N₅ dengan 0&lt;a&lt;b&lt;1 dan 0&lt;c&lt;1, c tidak sebanding dengan a maupun b. Maka a∧c=b∧c=0 dan a∨c=b∨c=1. Untuk pasangan pada rantai 0&lt;a&lt;b&lt;1, temu dan gabung masing-masing adalah minimum dan maksimum; pasangan yang melibatkan c memiliki batas bersama berupa 0 atau 1. Jadi, setiap pasangan memiliki temu dan gabung. Latihan: Hitung a∨c. Kunci: 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas hubungan temu dan gabung antara c dengan a dan b, operasi minimum dan maksimum untuk pasangan pada rantai, serta pemeriksaan bahwa setiap pasangan di N₅ memiliki temu dan gabung.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-14E, B33-14F. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>E. Kisi N₅ tidak modular</h3></summary>
<p><strong>Catatan:</strong> Perhitungan ini bergantung pada hubungan khusus di N₅, yaitu c∧b=0, a∨c=1, dan a&lt;b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan a≤b untuk menunjukkan kegagalan hukum modular di N₅ dengan membandingkan a∨(c∧b)=a dan (a∨c)∧b=b≠a.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan syarat a≤b. • Menghitung ruas kiri a∨(c∧b)=a. • Menghitung ruas kanan (a∨c)∧b=b≠a.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada N₅, unsur-unsurnya memenuhi 0&lt;a&lt;b&lt;1, sedangkan c tidak sebanding dengan a maupun b. Khususnya, a≤b, c∧b=0, dan a∨c=1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung a∨(c∧b)=a∨0=a. 2) Hitung (a∨c)∧b=1∧b=b. Karena b≠a, hukum modular gagal di N₅, sehingga N₅ tidak modular.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam N₅ dengan 0&lt;a&lt;b&lt;1 dan c tidak sebanding dengan a maupun b, pilih x=a, y=c, dan z=b. Karena c∧b=0 dan a∨c=1, diperoleh a∨(c∧b)=a, sedangkan (a∨c)∧b=b. Karena a≠b, hukum modular gagal. Latihan: Apakah N₅ distributif? Kunci: Tidak, sebab setiap kisi distributif adalah modular.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan a≤b dan menghitung kedua ruas hukum modular untuk menunjukkan bahwa ruas kiri bernilai a, sedangkan ruas kanan bernilai b≠a.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-14D. Dipakai pada B33-14F. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>F. Perbedaan dua contoh penyangkal M₃ dan N₅</h3></summary>
<p><strong>Catatan:</strong> M₃ menunjukkan bahwa kisi dapat tidak distributif tetapi tetap modular, sedangkan N₅ memberikan saksi kegagalan modularitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membandingkan pembuktian kemodularan M₃ dan kegagalan kemodularan N₅, menunjukkan bahwa keduanya tidak distributif, serta menjelaskan implikasi yang gagal.</p>
<h4>Poin bahasan</h4>
<p>Membandingkan M₃ yang modular dengan N₅ yang tidak modular. • Mencatat bahwa M₃ dan N₅ sama-sama tidak distributif. • Membedakan implikasi yang gagal melalui contoh tandingan.</p>
<h4>Definisi &amp; notasi</h4>
<p>M₃ dan N₅ adalah dua kisi berlima unsur yang berbeda. M₃ modular tetapi tidak distributif, sedangkan N₅ tidak modular dan tidak distributif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan pembagian kasus untuk pasangan sebanding di M₃ guna membuktikan kemodularannya, lalu gunakan tiga atomnya sebagai saksi kegagalan distributivitas. 2) Di N₅, gunakan x=a≤z=b dan y=c sebagai saksi kegagalan hukum modular.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: M₃ modular tetapi tidak distributif, sebagaimana ditunjukkan oleh a∧(b∨c)=a≠0=(a∧b)∨(a∧c). Sebaliknya, N₅ tidak modular karena memuat rantai 0&lt;a&lt;b&lt;1 dan unsur tak sebanding c sehingga hukum modular gagal pada pasangan a≤b dengan c. Latihan: Apakah kegagalan distributivitas mengakibatkan kegagalan modularitas? Kunci: Tidak; M₃ merupakan contoh tandingan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membandingkan M₃ yang modular dan tidak distributif dengan N₅ yang tidak modular dan tidak distributif, serta memisahkan implikasi yang gagal.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-14A, B33-14B, B33-14C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 4; Grätzer (2011) Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Ideal kisi dan himpunan bawah</h2></summary>
<p><strong>Catatan:</strong> Ideal kisi menuntut ketertutupan terhadap gabung berhingga, sehingga himpunan bawah biasa belum cukup. Definisi Bab: I tak kosong tertutup ke bawah dan tertutup terhadap gabung biner; ↓a adalah ideal utama. Batas Bab: ideal pada aljabar Boolean dan kuosiennya dibahas khusus di Buku 32.</p>
<details>
<summary><h3>A. Ideal utama pada kisi</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan bahwa ↓a ideal, periksa ketiga syaratnya secara terpisah: himpunan harus tidak kosong, tertutup ke bawah, dan tertutup terhadap gabung biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa jika x,y≤a, maka x∨y≤a, dan menggunakan ketertutupan ke bawah untuk menunjukkan bahwa ↓a adalah ideal.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan bahwa x,y≤a mengakibatkan x∨y≤a. • Menjelaskan ketertutupan ke bawah. • Membuktikan bahwa ↓a merupakan ideal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal kisi adalah himpunan tak kosong yang tertutup ke bawah dan tertutup terhadap gabung biner. Ideal utama yang dibangkitkan oleh a dinotasikan dengan ↓a={x:x≤a}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika x∈↓a dan y≤x, maka y≤x≤a, sehingga y∈↓a. Jadi, ↓a tertutup ke bawah. 2) Jika x,y∈↓a, maka x≤a dan y≤a. Karena a merupakan batas atas keduanya, x∨y≤a, sehingga x∨y∈↓a. 3) Karena a∈↓a, himpunan ↓a tidak kosong. Dengan demikian, ↓a memenuhi syarat sebagai ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), I={∅,{1}} adalah ideal karena tertutup ke bawah dan terhadap gabung berhingga. Sebaliknya, F={{1},{2},{1,2}} bukan ideal karena tidak memuat ∅, yang berada di bawah {1}. Latihan: Apakah {∅,{2}} merupakan ideal? Kunci: Ya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sifat x,y≤a⇒x∨y≤a, ketertutupan ke bawah, dan pembuktian bahwa ↓a adalah ideal.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-15B, B33-15C, B33-15D. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>B. Himpunan bawah yang bukan ideal</h3></summary>
<p><strong>Catatan:</strong> Contoh ini membedakan syarat menjadi himpunan bawah dari syarat menjadi ideal: himpunan {0, a, b} memenuhi syarat pertama, tetapi gagal memenuhi ketertutupan terhadap gabung karena a∨b=1∉{0, a, b}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menunjukkan bahwa himpunan bawah {0, a, b} di M₃ bukan ideal karena a∨b=1 tidak berada di dalamnya.</p>
<h4>Poin bahasan</h4>
<p>Menentukan himpunan bawah {0, a, b} di M₃. • Menunjukkan bahwa a∨b=1 tidak berada di dalam himpunan tersebut. • Menggunakan contoh itu sebagai contoh tandingan terhadap anggapan bahwa setiap himpunan bawah merupakan ideal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan S disebut himpunan bawah apabila setiap unsur yang berada di bawah anggota S juga termasuk dalam S. Dalam M₃, S={0, a, b} merupakan himpunan bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa unsur-unsur yang berada di bawah a atau b. Di M₃, unsur-unsur tersebut hanya 0, a, dan b, sehingga semuanya berada di S dan S merupakan himpunan bawah. 2. Periksa ketertutupan terhadap gabung. Karena a∨b=1 dan 1∉S, himpunan S tidak tertutup terhadap gabung, sehingga bukan ideal kisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam M₃, himpunan I={0, a, b} adalah himpunan bawah karena semua unsur di bawah a atau b hanya 0 dan unsur itu sendiri. Namun, a∨b=1 tidak berada di I. Jadi, I tidak tertutup terhadap gabung dan bukan ideal kisi. Latihan: Apakah {0, a} merupakan ideal? Kunci: Ya, karena a∨0=a dan setiap unsur di bawah anggotanya tetap berada di dalam himpunan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini terbatas pada himpunan {0, a, b} di M₃, pemeriksaan bahwa a∨b=1 berada di luar himpunan tersebut, dan penggunaannya sebagai contoh tandingan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-15A. Dipakai pada B33-15C, B33-15E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>C. Ideal yang dibangkitkan himpunan</h3></summary>
<p><strong>Catatan:</strong> Gabung atas himpunan kosong penting dalam definisi ini: pada kisi berbatas, nilainya adalah 0 sehingga ideal yang dibangkitkan oleh himpunan kosong adalah {0}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menentukan ideal yang dibangkitkan oleh A sebagai himpunan semua unsur yang berada di bawah gabung berhingga unsur-unsur A.</p>
<h4>Poin bahasan</h4>
<p>Menentukan unsur-unsur yang berada di bawah gabung berhingga unsur pembangkit. • Memeriksa ketertutupan terhadap pengambilan unsur yang lebih kecil dan terhadap gabung berhingga. • Membuktikan bahwa ideal yang diperoleh merupakan ideal terkecil yang memuat A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi berbatas, ideal yang dibangkitkan oleh A dinotasikan dengan 〈A〉 dan didefinisikan sebagai 〈A〉={x:x≤∨ berhingga F, F⊆A}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Bentuk semua gabung berhingga unsur-unsur A, lalu ambil semua unsur yang berada di bawah gabung-gabung tersebut. Himpunan yang dihasilkan tertutup ke bawah. 2. Gabung dua saksi berhingga dapat dibentuk dengan menggabungkan kedua himpunan saksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), ambil generator G={{1},{2}}. Ideal yang dibangkitkan harus memuat ∅, {1}, {2}, dan gabung {1}∪{2}={1,2}; hasilnya seluruh P({1,2}). Himpunan ini merupakan himpunan bawah, tertutup terhadap gabung berhingga, dan merupakan ideal terkecil yang memuat G. Latihan: Tentukan ideal yang dibangkitkan oleh {{1}}. Kunci: {∅,{1}}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penentuan ideal yang dibangkitkan oleh suatu himpunan, pemeriksaan ketertutupan ke bawah dan terhadap gabung berhingga, serta pembuktian sifat terkecilnya.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-15A, B33-15B. Dipakai pada B33-15D, B33-15E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>D. Setiap ideal pada kisi berhingga bersifat utama</h3></summary>
<p><strong>Catatan:</strong> Sifat berhingga digunakan untuk memastikan bahwa gabung seluruh unsur I merupakan gabung berhingga yang tetap berada di I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa ideal tak kosong yang berhingga merupakan ideal utama dengan menggabungkan seluruh unsurnya untuk memperoleh s∈I dan I=↓s.</p>
<h4>Poin bahasan</h4>
<p>Menggabungkan seluruh unsur ideal I yang berhingga. • Membuktikan bahwa hasil gabung s berada di I. • Menunjukkan bahwa I=↓s.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal utama yang dibangkitkan oleh s dinotasikan dengan ↓s dan didefinisikan sebagai ↓s={x:x≤s}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gabungkan seluruh unsur I dan sebut hasilnya s. Karena I tak kosong, berhingga, dan tertutup terhadap gabung berhingga, s∈I. 2. Setiap unsur I berada di bawah s, sehingga I⊆↓s. 3. Karena s∈I dan I tertutup ke bawah, setiap unsur yang berada di bawah s juga berada di I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, ideal I={0,a} memuat semua unsur di bawah anggotanya dan tertutup terhadap gabung berhingga. Gabung semua unsur I adalah a, sehingga I=↓a={x:x≤a}. Secara umum, ideal tak kosong dalam kisi berhingga memiliki gabung semua anggotanya dan menjadi ideal utama. Latihan: Tuliskan ideal utama ↓1. Kunci: {0,a,1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas ideal tak kosong berhingga, gabung seluruh anggotanya, dan kesimpulan bahwa ideal tersebut berbentuk I=↓s.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-15A, B33-15C. Dipakai pada B33-15E. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>E. Operasi pada kisi ideal</h3></summary>
<p><strong>Catatan:</strong> Pada P({1,2}), gabungan dua ideal utama dapat gagal tertutup terhadap gabung sehingga berbeda dari operasi gabung dalam kisi ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menjelaskan bahwa irisan sembarang ideal pada kisi berbatas L tetap memuat 0, sedangkan batas atas terkecil keluarga ideal diperoleh dari ideal yang dibangkitkan oleh gabungan keluarga tersebut.</p>
<h4>Poin bahasan</h4>
<p>Menjelaskan bahwa irisan sembarang ideal pada kisi berbatas L memuat 0 dan tetap merupakan ideal. • Menentukan batas atas terkecil keluarga ideal sebagai ideal yang dibangkitkan oleh gabungannya. • Membedakan gabungan himpunan dari operasi gabung dalam kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal pada kisi berbatas L adalah himpunan tak kosong yang tertutup ke bawah dan terhadap gabung berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk irisan ideal-ideal, periksa bahwa 0 berada dalam setiap ideal. Setiap unsur yang berada di bawah unsur irisan tetap berada di setiap ideal, dan gabung berhingga unsur irisan juga berada di setiap ideal. Maka, irisannya merupakan ideal. 2. Rumuskan gabung dua ideal I dan J sebagai ideal yang dibangkitkan oleh gabungannya: I∨J = ⟨I∪J⟩ = {x∈L : x ≤ i∨j untuk suatu i∈I, j∈J}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1,2}), ambil I={∅,{1}} dan J={∅,{2}}. Keduanya ideal, namun gabungan himpunan I∪J={∅,{1},{2}} bukan ideal karena {1}∪{2}={1,2} ∉ I∪J. Sebaliknya, gabung dalam kisi ideal adalah I∨J=⟨I∪J⟩=P({1,2}). Latihan: Tentukan I∩J. Kunci: {∅}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas irisan ideal pada kisi berbatas L, ideal yang dibangkitkan oleh gabungan keluarga ideal sebagai batas atas terkecil, dan perbedaan antara gabungan himpunan dengan operasi gabung.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-15A, B33-15B, B33-15C. Penutup bab ini. Sumber: Grätzer (2011) Bab 1; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Unsur gabung-tak-teruraikan dan gabung-prima</h2></summary>
<p><strong>Catatan:</strong> Kasus berhingga distributif mempertemukan dua konsep yang berbeda pada kisi umum. Definisi Bab: j ≠ 0 disebut gabung-tak-teruraikan bila j = a ∨ b mengakibatkan j = a atau j = b; j disebut gabung-prima bila j ≤ a ∨ b mengakibatkan j ≤ a atau j ≤ b. Batas Bab: bukti atom pada aljabar Boolean tetap berada di Buku 32.</p>
<details>
<summary><h3>A. Unsur gabung-prima pasti gabung-tak-teruraikan</h3></summary>
<p><strong>Catatan:</strong> Dalam pembuktian ini, sifat gabung-prima diterapkan pada ketaksamaan j≤a∨b, bukan pada kesamaan tersebut secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa unsur gabung-prima j≠0 merupakan unsur gabung-tak-teruraikan dengan menerapkan sifat keprimaan pada j=a∨b.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan j=a∨b sebagai masukan pada sifat gabung-prima. • Menyimpulkan bahwa j≤a atau j≤b. • Menggabungkan hasil tersebut dengan a,b≤j untuk memperoleh kesamaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur j≠0 disebut gabung-tak-teruraikan jika j=a∨b mengharuskan j=a atau j=b. Unsur j disebut gabung-prima jika j≤a∨b mengharuskan j≤a atau j≤b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Andaikan j=a∨b. Karena j gabung-prima dan j≤a∨b, diperoleh j≤a atau j≤b. 2. Dari j=a∨b, berlaku a≤j dan b≤j. Jika j≤a, maka a=j; jika j≤b, maka b=j. 3. Dengan demikian, j=a atau j=b, sehingga j gabung-tak-teruraikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), j={1} adalah gabung-prima. Jika {1}⊆A∪B, maka 1 berada di A atau B; akibatnya {1}⊆A atau {1}⊆B. Jika j=A∨B, maka j≤A atau j≤B; karena A,B≤j, diperoleh j=A atau j=B. Jadi, j gabung-tak-teruraikan. Latihan: Apakah {1,2} gabung-tak-teruraikan? Kunci: Tidak, sebab {1,2}={1}∪{2}.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membuktikan implikasi dari gabung-prima ke gabung-tak-teruraikan dengan menggunakan j=a∨b, sifat keprimaan, dan hubungan a,b≤j.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-16B, B33-16C, B33-16D. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>B. Kriteria penutup pada kisi berhingga</h3></summary>
<p><strong>Catatan:</strong> Kefinitan digunakan dalam arah sebaliknya agar gabung seluruh unsur yang lebih kecil dari j benar-benar merupakan gabung berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan kriteria relasi penutup pada kisi berhingga untuk menghubungkan satu relasi penutup bawah dengan sifat gabung-tak-teruraikan.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan bahwa jika j memiliki satu relasi penutup bawah c, setiap x&lt;j memenuhi x≤c. • Menunjukkan bahwa j tidak dapat menjadi gabung dua unsur yang keduanya lebih kecil dari j. • Membuktikan arah sebaliknya dengan menggabungkan seluruh unsur yang lebih kecil dari j.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur c merupakan relasi penutup bawah j jika c&lt;j dan tidak ada unsur di antara c dan j.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan j memiliki satu relasi penutup bawah c. Setiap x&lt;j berada di bawah suatu unsur maksimal yang lebih kecil dari j. Unsur maksimal tersebut merupakan relasi penutup bawah j, sehingga harus sama dengan c. Akibatnya, x≤c. 2. Jika a,b&lt;j, maka a≤c dan b≤c, sehingga a∨b≤c&lt;j; jadi j gabung-tak-teruraikan. 3. Sebaliknya, jika j gabung-tak-teruraikan pada kisi berhingga, gabung seluruh x&lt;j memenuhi c=∨{x∈L:x&lt;j}&lt;j, sehingga c satu-satunya relasi penutup bawah j.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₃={0&lt;a&lt;1}, unsur a memiliki satu relasi penutup bawah, yaitu 0, dan unsur 1 memiliki satu relasi penutup bawah, yaitu a. Keduanya gabung-tak-teruraikan: setiap unsur yang lebih kecil dari a berada di bawah 0, sedangkan setiap unsur yang lebih kecil dari 1 berada di bawah a. Latihan: Apakah unsur terkecil 0 gabung-tak-teruraikan menurut konvensi yang mengecualikan unsur terkecil? Kunci: Tidak.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kisi berhingga dan hubungan antara memiliki satu relasi penutup bawah, perilaku unsur-unsur yang lebih kecil, serta sifat gabung-tak-teruraikan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-01D, B33-16A. Dipakai pada B33-16C, B33-16E. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>C. Penguraian unsur pada kisi berhingga</h3></summary>
<p><strong>Catatan:</strong> Langkah induksi memerlukan a dan b benar-benar lebih kecil dari x agar ukuran interval bawah berkurang dan proses berakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menguraikan setiap unsur kisi berhingga menjadi gabung berhingga unsur-unsur gabung-tak-teruraikan dengan menggunakan induksi pada interval bawah.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan induksi pada interval bawah yang berhingga. • Jika x bukan 0 dan bukan gabung-tak-teruraikan, menguraikannya sebagai x=a∨b dengan a,b&lt;x. • Memastikan proses induksi berakhir.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kisi berhingga, penguraian unsur menjadi gabung unsur-unsur gabung-tak-teruraikan dapat dibuktikan dengan induksi pada banyaknya unsur dalam interval bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika x=0, gunakan gabung atas himpunan kosong. Jika x gabung-tak-teruraikan, x sendiri merupakan penguraian dengan satu suku. 2. Jika x bukan 0 dan bukan gabung-tak-teruraikan, terdapat a,b&lt;x sehingga x=a∨b. 3. Terapkan induksi pada a dan b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2,3}), unsur {1,2,3} dapat diuraikan sebagai {1}∨{2}∨{3}. Setiap himpunan satu unsur merupakan gabung-tak-teruraikan karena tidak dapat ditulis sebagai gabung dua himpunan bagian yang keduanya lebih kecil darinya. Untuk kisi berhingga, unsur yang bukan gabung-tak-teruraikan dapat diuraikan menjadi gabung dua unsur yang lebih kecil; proses berakhir karena interval bawah berhingga. Latihan: Uraikan {1,3}. Kunci: {1}∨{3}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penguraian unsur pada kisi berhingga melalui induksi pada interval bawah, kasus dasar x=0 dan x gabung-tak-teruraikan, serta pemecahan x=a∨b dengan a,b&lt;x.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-16A, B33-16B. Dipakai pada B33-16D, B33-16E. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>D. Kisi distributif menyamakan gabung-prima dan tak-teruraikan</h3></summary>
<p><strong>Catatan:</strong> Distributivitas diperlukan untuk mengubah j∧(a∨b) menjadi (j∧a)∨(j∧b); tanpa langkah ini, sifat gabung-tak-teruraikan tidak dapat langsung diterapkan pada kedua suku tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa unsur gabung-tak-teruraikan dalam kisi distributif merupakan unsur gabung-prima dengan menunjukkan secara jelas peran distributivitas.</p>
<h4>Poin bahasan</h4>
<p>Menurunkan j≤a∨b⇒j=(j∧a)∨(j∧b) dengan distributivitas. • Menggunakan sifat gabung-tak-teruraikan untuk memaksa salah satu suku sama dengan j. • Menyimpulkan bahwa j≤a atau j≤b.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur j yang gabung-tak-teruraikan memenuhi syarat bahwa j=u∨v mengharuskan j=u atau j=v. Unsur j gabung-prima jika j≤a∨b mengharuskan j≤a atau j≤b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Andaikan j≤a∨b. Karena kisi distributif, j=j∧(a∨b)=(j∧a)∨(j∧b). 2. Karena j gabung-tak-teruraikan, dari kesamaan tersebut diperoleh j=j∧a atau j=j∧b. 3. Jika j=j∧a, maka j≤a. Jika j=j∧b, maka j≤b. Jadi, j gabung-prima.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam kisi distributif P({p,q}), j={p} adalah gabung-tak-teruraikan. Jika j⊆A∪B, maka j=j∩(A∪B)=(j∩A)∪(j∩B). Karena j gabung-tak-teruraikan, j=j∩A atau j=j∩B; jadi j⊆A atau j⊆B. Latihan: Apakah {p,q} gabung-prima? Kunci: Tidak; ambil A={p} dan B={q}. Gabung A∪B={p,q}, tetapi {p,q} tidak merupakan himpunan bagian A maupun B.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membuktikan bahwa gabung-tak-teruraikan mengakibatkan gabung-prima dalam kisi distributif.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-16A, B33-16C. Dipakai pada B33-16E. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>E. Contoh penyangkal pada M₃</h3></summary>
<p><strong>Catatan:</strong> Contoh M₃ ini menjadi saksi bahwa gabung-tak-teruraikan tidak selalu gabung-prima; sifat atom saja tidak membenarkan kesimpulan bahwa a gabung-prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa atom a tidak dapat dinyatakan sebagai gabungan dua unsur yang lebih kecil di M₃, serta menunjukkan bahwa a ≤ b ∨ c = 1 meskipun a ≰ b dan a ≰ c.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan bahwa atom a gabung-tak-teruraikan di M₃. • Menunjukkan bahwa a ≤ b ∨ c = 1, tetapi a ≰ b dan a ≰ c. • Menyimpulkan bahwa unsur gabung-tak-teruraikan tidak selalu gabung-prima.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam unit Tandingan di M₃, dibahas pembuktian bahwa atom a gabung-tak-teruraikan. Notasi setempat menyatakan bahwa M₃ memiliki atom-atom berbeda a, b, dan c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena a adalah atom, unsur-unsur yang lebih kecil darinya hanya 0. Jadi, jika a merupakan gabungan dua unsur, paling tidak salah satu unsur itu harus sama dengan a; dengan demikian, a gabung-tak-teruraikan. 2. Di M₃, b ∨ c = 1 sehingga a ≤ b ∨ c = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam M₃, atom a gabung-tak-teruraikan karena unsur-unsur yang berada di bawahnya hanya 0 dan a. Namun, a ≤ b ∨ c = 1, sedangkan a ≰ b dan a ≰ c karena ketiga atom itu saling tidak sebanding. Jadi, a bukan gabung-prima. Latihan: Apakah setiap unsur gabung-prima selalu gabung-tak-teruraikan? Kunci: Ya, pada setiap kisi; implikasinya dibuktikan dari definisi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian bahwa atom a gabung-tak-teruraikan di M₃, penggunaan a ≤ b ∨ c = 1 dengan a ≰ b dan a ≰ c, serta kesimpulan bahwa gabung-tak-teruraikan tidak selalu gabung-prima.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-16A, B33-16B, B33-16C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Representasi kisi distributif berhingga oleh himpunan bawah</h2></summary>
<p><strong>Catatan:</strong> Himpunan bawah pada poset unsur gabung-tak-teruraikan berbeda dari ideal kisi asalnya. Definisi Bab: J = J(L) adalah poset unsur gabung-tak-teruraikan; O(J) memuat semua himpunan bawah pada J dengan temu ∩ dan gabung ∪. Batas Bab: ini adalah bukti lokal Birkhoff berhingga, bukan klasifikasi Boolean Buku 32 atau representasi tak berhingga.</p>
<details>
<summary><h3>A. Pemetaan unsur ke himpunan bawah</h3></summary>
<p><strong>Catatan:</strong> Rumus x = ∨Φ(x) di sini bergantung pada hipotesis bahwa L merupakan kisi distributif berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun penyisipan kisi distributif berhingga ke dalam kisi himpunan bawah dari unsur-unsur gabung-tak-teruraikan dan membuktikan bahwa pemetaan tersebut injektif.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan Φ(x) = {j ∈ J : j ≤ x}. • Membuktikan bahwa Φ(x) merupakan himpunan bawah di J. • Menggunakan penguraian x untuk membuktikan injektivitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kisi distributif berhingga L, J(L) adalah poset yang terdiri atas unsur-unsur gabung-tak-teruraikan L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika i, j ∈ J dan i ≤ j ≤ x, maka i ≤ x sehingga i ∈ Φ(x). Jadi, Φ(x) merupakan himpunan bawah di J. 2. Dalam kisi distributif berhingga, x = ∨Φ(x). Jika Φ(x) = Φ(y), maka x = ∨Φ(x) = ∨Φ(y) = y. Karena itu, Φ injektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃ = {0 &lt; a &lt; 1}, unsur-unsur gabung-tak-teruraikan adalah J = {a, 1}, dengan urutan a &lt; 1. Pemetaan Φ(x) = {j ∈ J : j ≤ x} menghasilkan Φ(0) = ∅, Φ(a) = {a}, dan Φ(1) = {a, 1}; ketiganya merupakan himpunan bawah di J. Latihan: Tentukan Φ(a). Kunci: {a}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penetapan Φ(x) = {j ∈ J : j ≤ x}, pembuktian bahwa Φ(x) merupakan himpunan bawah di J, dan penggunaan penguraian x = ∨Φ(x) untuk membuktikan injektivitas.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-17B, B33-17C, B33-17D. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>B. Pelestarian temu dan gabung oleh pemetaan</h3></summary>
<p><strong>Catatan:</strong> Kriteria temu mengikuti langsung dari definisi Φ, sedangkan pelestarian gabung memerlukan sifat gabung-prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa pemetaan dari unsur-unsur gabung-tak-teruraikan melestarikan temu dan gabung dengan membedakan peran kriteria temu dan sifat gabung-prima.</p>
<h4>Poin bahasan</h4>
<p>Membuktikan kriteria pelestarian temu secara langsung. • Menggunakan sifat gabung-prima untuk membuktikan pelestarian gabung. • Menyimpulkan bahwa pemetaan tersebut merupakan homomorfisme kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pemetaan Φ(x) = {j ∈ J : j ≤ x}, pelestarian temu berarti Φ(x ∧ y) = Φ(x) ∩ Φ(y), sedangkan pelestarian gabung berarti Φ(x ∨ y) sama dengan gabungan Φ(x) dan Φ(y) dalam kisi himpunan bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk setiap j ∈ J, berlaku j ≤ x ∧ y jika dan hanya jika j ≤ x dan j ≤ y. Oleh karena itu, Φ(x ∧ y) = Φ(x) ∩ Φ(y). 2. Karena unsur gabung-tak-teruraikan dalam kisi distributif berhingga bersifat gabung-prima, j ≤ x ∨ y jika dan hanya jika j ≤ x atau j ≤ y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₄ = {0 &lt; a &lt; b &lt; 1}, J = {a, b, 1}. Untuk x = a dan y = b, diperoleh Φ(x) = {a} dan Φ(y) = {a, b}. Maka Φ(x ∧ y) = {a} = Φ(x) ∩ Φ(y), sedangkan Φ(x ∨ y) = {a, b}, yaitu himpunan bawah yang dibangkitkan oleh Φ(x) ∪ Φ(y). Latihan: Hitung Φ(a ∨ 1). Kunci: {a, b, 1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kriteria langsung untuk pelestarian temu, penggunaan sifat gabung-prima untuk pelestarian gabung, dan kesimpulan bahwa Φ melestarikan kedua operasi tersebut.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-17A. Dipakai pada B33-17C, B33-17D, B33-17E. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>C. Kesurjektifan ke kisi himpunan bawah</h3></summary>
<p><strong>Catatan:</strong> Pada kasus D = ∅, argumen untuk memilih d ∈ D tidak dapat digunakan karena tidak ada unsur dalam D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan kesurjektifan pemetaan ke himpunan bawah dengan mengambil x = ∨D untuk suatu himpunan bawah D dan menggunakan sifat gabung-prima berhingga.</p>
<h4>Poin bahasan</h4>
<p>Untuk himpunan bawah D, tetapkan x = ∨D. • Gunakan sifat gabung-prima berhingga untuk menunjukkan bahwa setiap j ≤ x memenuhi j ≤ d untuk suatu d ∈ D. • Gunakan sifat tertutup ke bawah untuk menyimpulkan bahwa j ∈ D.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan L kisi distributif berhingga, J = J(L), dan D merupakan himpunan bawah di J. Pemetaan yang dibahas ialah Φ(x) = {j ∈ J : j ≤ x}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Setiap d ∈ D memenuhi d ≤ ∨D = x, sehingga D ⊆ Φ(x). 2. Jika j ∈ J dan j ≤ x = ∨D, sifat gabung-prima berhingga memberikan suatu d ∈ D dengan j ≤ d. Karena D tertutup ke bawah, j ∈ D. Jadi, Φ(x) = D. 3. Jika D = ∅, tetapkan x = ∨∅ = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada J(C₄) = {a, b, 1} dengan a &lt; b &lt; 1, D = {a, b} merupakan himpunan bawah. Gabungan D di C₄ adalah b, dan Φ(b) = {a, b} = D. Ini menunjukkan cara memperoleh himpunan bawah tersebut sebagai citra suatu unsur. Latihan: Unsur mana yang citranya {a}? Kunci: a.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian kesurjektifan melalui pilihan x = ∨D, penggunaan sifat gabung-prima berhingga, dan penerapan sifat tertutup ke bawah.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-17A, B33-17B. Dipakai pada B33-17D, B33-17E. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>D. Isomorfisme dan contoh ukuran himpunan bawah</h3></summary>
<p><strong>Catatan:</strong> Pada contoh ini terdapat tiga himpunan bawah karena J merupakan rantai dua unsur, bukan anti-rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung representasi pada contoh berhingga serta membedakan banyaknya himpunan bawah dari banyaknya seluruh himpunan bagian.</p>
<h4>Poin bahasan</h4>
<p>Menyatukan kedua pemetaan yang saling invers. • Menghitung tiga himpunan bawah pada rantai dua unsur J(C₃). • Merekonstruksi rantai C₃ dari himpunan-himpunan bawahnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada L = C₃ = {0 &lt; a &lt; 1}, himpunan unsur gabung-tak-teruraikan adalah J = {a, 1}, yang membentuk rantai dua unsur. Himpunan bawah J adalah ∅, {a}, dan {a, 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan J = {a, 1}; himpunan bawahnya ialah ∅, {a}, dan {a, 1}. 2. Pemetaan D ↦ ∨D mengirim ketiga himpunan tersebut berturut-turut ke 0, a, dan 1. 3. Bersama pemetaan Φ, pemetaan ini menghasilkan dua pemetaan yang saling invers.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C₃, himpunan bawah pada J = {a &lt; 1} adalah ∅, {a}, dan {a, 1}. Pemetaan balik D ↦ ∨D, dengan ∨∅ = 0, mengirim ketiganya ke 0, a, dan 1. Jadi, kedua pemetaan saling invers dan jumlah himpunan bawah sama dengan jumlah unsur C₃, yaitu tiga. Latihan: Apa citra balik dari {a, 1}? Kunci: 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyatuan dua pemetaan yang saling invers, penghitungan tiga himpunan bawah pada rantai dua unsur J(C₃), dan rekonstruksi C₃.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-17A, B33-17B, B33-17C. Dipakai pada B33-17E. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details>
<summary><h3>E. Kisi Boolean sebagai kasus khusus</h3></summary>
<p><strong>Catatan:</strong> Kesamaan O(J) = P(J) berlaku karena J merupakan anti-rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali kasus Boolean dalam representasi kisi distributif berhingga ketika poset unsur gabung-tak-teruraikan merupakan anti-rantai.</p>
<h4>Poin bahasan</h4>
<p>Jika J merupakan anti-rantai, setiap himpunan bagian J merupakan himpunan bawah. • Menyimpulkan bahwa O(J) = P(J). • Merujuk ekuivalensi Buku 32 untuk kesimpulan tentang keberadaan komplemen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Poset J disebut anti-rantai jika tidak ada dua unsur berbeda di dalamnya yang saling terurut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena J merupakan anti-rantai, tidak ada syarat tambahan untuk menutup suatu himpunan bagian ke bawah. Jadi, O(J) = P(J). 2. Representasi kisi distributif berhingga mengidentifikasi L dengan himpunan kuasa tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika J = {p, q} merupakan anti-rantai, setiap himpunan bagian J merupakan himpunan bawah. Jadi, O(J) memiliki empat unsur: ∅, {p}, {q}, dan {p, q}. Jika J merupakan rantai p &lt; q, {q} bukan himpunan bawah karena tidak memuat p, sehingga hanya ada tiga himpunan bawah. Latihan: Apakah {p, q} merupakan himpunan bawah pada kedua poset? Kunci: Ya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kasus ketika J merupakan anti-rantai, kesamaan O(J) = P(J), dan rujukan ke ekuivalensi Buku 32 untuk kesimpulan tentang komplemen.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-17A, B33-17B, B33-17C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 5.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kisi lengkap dan batas sembarang</h2></summary>
<p><strong>Catatan:</strong> Kelengkapan menuntut keberadaan supremum dan infimum bagi semua himpunan bagian, bukan sekadar berbatas. Definisi Bab: L lengkap bila sup S dan inf S ada untuk setiap S ⊆ L, termasuk himpunan kosong. Batas Bab: pembahasan terbatas pada struktur himpunan tanpa teori ordinal atau kardinal.</p>
<details>
<summary><h3>A. Setiap kisi berhingga bersifat lengkap</h3></summary>
<p><strong>Catatan:</strong> Dalam konvensi supremum dan infimum, sup∅ adalah unsur terkecil dan inf∅ adalah unsur terbesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menjelaskan bahwa gabungan himpunan bagian berhingga ditentukan oleh asosiativitas, gabungan kosong adalah unsur terkecil, dan prinsip dual memberikan semua infimum pada kisi berhingga.</p>
<h4>Poin bahasan</h4>
<p>Gabungan himpunan bagian berhingga yang tidak kosong ditentukan oleh asosiativitas. • Gabungan kosong adalah unsur terkecil kisi berhingga. • Prinsip dual memberikan semua infimum.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi lengkap menyediakan supremum dan infimum bagi setiap S ⊆ L, termasuk himpunan kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan asosiativitas operasi biner untuk menentukan gabungan dan irisan setiap himpunan bagian berhingga yang tidak kosong. 2. Gabungan seluruh unsur L merupakan unsur terbesar, sedangkan irisan seluruh unsur L merupakan unsur terkecil. Karena L berhingga, keduanya ada. 3. Terapkan konvensi himpunan kosong (sup ∅=0, inf ∅=1) dan prinsip dualitas untuk keberadaan semua infimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi berhingga C₄ = {0 &lt; a &lt; b &lt; 1}, setiap himpunan bagian mempunyai supremum dan infimum. Misalnya, sup{0, a, b} = b dan inf{a, b, 1} = a; untuk himpunan kosong, sup∅ = 0 dan inf∅ = 1. Karena himpunan pembawanya berhingga, setiap himpunan bagian dapat direduksi menjadi gabungan atau irisan berhingga. Latihan: Tentukan sup{a, 1} dan inf{0, b}. Kunci: 1 dan 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penentuan gabungan dan irisan himpunan bagian berhingga dengan asosiativitas, gabungan kosong sebagai unsur terkecil, serta prinsip dual untuk infimum.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-18B, B33-18C, B33-18D. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>B. Kisi himpunan kuasa bersifat lengkap</h3></summary>
<p><strong>Catatan:</strong> Nilai irisan keluarga kosong bergantung pada himpunan semesta yang sedang digunakan: di P(X), nilainya adalah X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan inklusi untuk membuktikan bahwa gabungan sembarang keluarga himpunan merupakan batas atas terkecil dan irisannya merupakan batas bawah terbesar, termasuk untuk keluarga kosong.</p>
<h4>Poin bahasan</h4>
<p>Gabungan sembarang keluarga merupakan batas atas terkecil. • Irisan sembarang keluarga merupakan batas bawah terbesar. • Irisan keluarga kosong adalah himpunan semesta.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan X, P(X) adalah kisi himpunan-himpunan bagian X yang diurutkan berdasarkan inklusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Setiap anggota Aᵢ termuat dalam ⋃ᵢ Aᵢ, sehingga gabungan tersebut merupakan batas atas keluarga. Jika B juga memuat setiap Aᵢ, maka ⋃ᵢ Aᵢ ⊆ B; jadi, gabungan itu batas atas terkecil. 2. Irisan ⋂ᵢ Aᵢ termuat dalam setiap Aᵢ, sehingga merupakan batas bawah keluarga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P(U), dengan U = {1, 2, 3}, ambil keluarga F = {{1}, {1, 2}}. Gabungan semua anggota F adalah {1, 2}, yaitu batas atas terkecil; irisannya adalah {1}, yaitu batas bawah terbesar. Untuk keluarga kosong, gabungannya ∅, yaitu unsur terkecil, dan irisannya U, yaitu unsur terbesar. Latihan: Tentukan gabungan dan irisan {{2}, {2, 3}}. Kunci: {2, 3} dan {2}.</p>
<h4>Batas Cakupan</h4>
<p>Unit ini membuktikan sifat batas atas terkecil untuk gabungan sembarang keluarga dan sifat batas bawah terbesar untuk irisan sembarang keluarga, serta menetapkan nilai gabungan dan irisan keluarga kosong.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03E, B33-18A. Dipakai pada B33-18C, B33-18D, B33-18E. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>C. Kisi berbatas tetapi tidak lengkap</h3></summary>
<p><strong>Catatan:</strong> Saat menggunakan contoh ini, bedakan supremum di ℝ dari supremum di L: nilai 1/√2 merupakan supremum S di ℝ, tetapi bukan anggota L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menggunakan L = ℚ ∩ [0, 1] dan S = {q ∈ L : q² &lt; 1/2} untuk menunjukkan bahwa kisi berbatas belum tentu lengkap.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan L = ℚ ∩ [0, 1] dan S = {q ∈ L : q² &lt; 1/2}. • Menentukan supremum S di ℝ, yaitu 1/√2, yang irasional. • Menunjukkan bahwa S tidak memiliki batas atas rasional terkecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi lengkap adalah kisi yang setiap himpunan bagiannya memiliki supremum dan infimum di dalam kisi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa bahwa S berbatas atas di L; misalnya, 1 merupakan batas atas rasional bagi S. 2. Di dalam ℝ, supremum S adalah 1/√2, yang irasional. 3. Karena 1/√2 tidak termasuk L, S tidak memiliki supremum di L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: L = ℚ ∩ [0, 1] adalah kisi berbatas dengan temu berupa minimum dan gabung berupa maksimum. Ambil S = {q ∈ L : q² &lt; 1/2}. Batas-batas atas rasional bagi S mendekati √(1/2), tetapi nilai tersebut irasional. Jadi, S tidak memiliki supremum di L dan L tidak lengkap. Latihan: Apakah setiap himpunan bagian L memiliki infimum? Kunci: Tidak; misalnya T = {q ∈ L : q² &gt; 1/2} memiliki infimum 1/√2 di ℝ yang bukan anggota L.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kisi L = ℚ ∩ [0, 1], himpunan S = {q ∈ L : q² &lt; 1/2}, supremum realnya yang irasional, dan ketiadaan batas atas rasional terkecil.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-18A, B33-18B. Dipakai pada B33-18D, B33-18E. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>D. Keberadaan semua supremum menjamin semua infimum</h3></summary>
<p><strong>Catatan:</strong> Dalam pembuktian, pastikan bahwa supremum T memang ada; langkah ini bergantung pada asumsi bahwa setiap himpunan bagian L memiliki supremum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat mendefinisikan inf S sebagai supremum himpunan semua batas bawah S serta membuktikan bahwa definisi tersebut memenuhi sifat batas bawah terbesar.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan inf S = sup Lb(S). • Memeriksa bahwa nilai tersebut merupakan batas bawah dan merupakan yang terbesar. • Menangani himpunan kosong dengan memperhatikan keberadaan unsur terbesar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk S ⊆ L, Lb(S) adalah himpunan semua batas bawah S. Jika setiap himpunan bagian L memiliki supremum, infimum S dapat didefinisikan sebagai sup Lb(S).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan T = Lb(S) dan m = sup T. 2. Untuk setiap s ∈ S, s merupakan batas atas T, sehingga m ≤ s. Jadi, m adalah batas bawah S. 3. Setiap batas bawah S termasuk T, sehingga nilainya ≤ m. Dengan demikian, m adalah batas bawah terbesar dan inf S = m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi pembagi D₁₂={1,2,3,4,6,12} dengan urutan membagi, ambil S={4,6}. Batas bawah S adalah Lb(S)={1,2}; supremum Lb(S) adalah 2 karena 1 membagi 2. Jadi inf S=sup Lb(S)=2. Latihan: Untuk T={2,3}, tentukan sup Lb(T). Kunci: Lb(T)={1}, sehingga sup Lb(T)=1 dan inf T=1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi inf S = sup Lb(S), pembuktian bahwa hasilnya merupakan batas bawah terbesar, serta penanganan himpunan kosong.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-18A, B33-18B, B33-18C. Dipakai pada B33-18E. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Kisi tak berhingga tanpa batas sembarang</h3></summary>
<p><strong>Catatan:</strong> Contoh {2, 5} menunjukkan bahwa kegagalan kelengkapan tidak berarti setiap himpunan bagian gagal memiliki supremum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menunjukkan bahwa ℤ dengan operasi minimum dan maksimum merupakan kisi, tetapi bukan kisi lengkap karena ℤ tidak memiliki supremum di dalam ℤ.</p>
<h4>Poin bahasan</h4>
<p>Pada ℤ dengan urutan biasa, setiap pasangan memiliki temu minimum dan gabung maksimum. • Himpunan ℤ tidak memiliki supremum di dalam ℤ. • Karena itu, kisi tersebut tidak lengkap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi adalah himpunan berurutan yang setiap pasangan unsurnya memiliki temu dan gabung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil sembarang m, n ∈ ℤ. Nilai min(m, n) dan max(m, n) selalu merupakan bilangan bulat, sehingga setiap pasangan memiliki temu dan gabung. 2. ℤ tidak memiliki batas atas di dalam ℤ, sehingga supremum seluruh ℤ tidak ada di dalam ℤ. 3. Simpulkan bahwa ketiadaan sup ℤ di dalam ℤ membuktikan ℤ bukan kisi lengkap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ dengan urutan biasa, setiap pasangan memiliki temu min(m, n) dan gabung max(m, n), sehingga ℤ adalah kisi. Namun, ℤ tidak memiliki unsur terbesar dan seluruh ℤ tidak mempunyai supremum di dalam ℤ. Maka, kisi ini tidak lengkap. Latihan: Apakah himpunan bagian {2, 5} memiliki supremum? Kunci: Ya, yaitu 5; kegagalan kelengkapan tampak pada himpunan bagian tertentu, seperti ℤ sendiri.</p>
<h4>Batas Cakupan</h4>
<p>Membahas ℤ dengan urutan biasa, keberadaan operasi biner minimum dan maksimum, serta ketiadaan supremum ℤ di dalam ℤ.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-18A, B33-18B, B33-18C. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Operator penutupan dan unsur tetap</h2></summary>
<p><strong>Catatan:</strong> Himpunan unsur tetap membentuk kisi lengkap dengan operasi gabung yang dapat berubah dari kisi asal. Definisi Bab: c: L → L monoton, ekstensif (x ≤ c(x)), dan idempoten (c² = c) pada L lengkap. Batas Bab: subposet tertutup belum tentu menjadi subkisi terhadap gabung yang diwarisi.</p>
<details>
<summary><h3>A. Menguji tiga aksioma operator penutupan</h3></summary>
<p><strong>Catatan:</strong> Pada contoh ekuivalensi, kelas {a, b} dan {c} tidak saling beririsan, sehingga saturasi setiap himpunan diperoleh dengan memasukkan seluruh kelas yang disentuhnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat memeriksa monotonisitas, sifat ekstensif, dan idempotensi secara terpisah serta memberikan saksi kegagalan pada himpunan kuasa berhingga.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa monotonisitas, sifat ekstensif, dan idempotensi secara terpisah. • Memberikan saksi apabila salah satu syarat gagal. • Menggunakan himpunan kuasa berhingga untuk menguji syarat-syarat tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator penutupan pada kisi L adalah pemetaan c: L → L yang monoton, ekstensif, dan idempoten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk menguji monotonisitas, periksa apakah x ≤ y selalu mengakibatkan c(x) ≤ c(y). Untuk menguji sifat ekstensif, periksa apakah x ≤ c(x) bagi setiap x. 2. Untuk menguji idempotensi, bandingkan c(c(x)) dengan c(x) bagi setiap x.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada X = {a, b, c}, gunakan kelas ekuivalensi {a, b} dan {c}. Definisikan c(A) sebagai gabungan semua kelas yang beririsan dengan A. Maka, c({a}) = {a, b}, c({b, c}) = X, dan c(∅) = ∅. Pemetaan ini ekstensif, monoton, dan idempoten. Latihan: Tentukan c({c}). Kunci: {c}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengujian terpisah atas monotonisitas, sifat ekstensif, dan idempotensi, penggunaan saksi kegagalan, serta contoh pada himpunan kuasa berhingga.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-19B, B33-19C, B33-19D. Sumber: Davey &amp; Priestley (2002) Bab 2 dan Bab 7.</p>
</details>
<details>
<summary><h3>B. Unsur tetap tertutup terhadap temu</h3></summary>
<p><strong>Catatan:</strong> Langkah yang memberi c(m) ≤ m memerlukan keberadaan temu m, sedangkan langkah yang memberi m ≤ c(m) menggunakan sifat ekstensif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa temu sembarang keluarga unsur tetap dari operator penutupan juga merupakan unsur tetap.</p>
<h4>Poin bahasan</h4>
<p>Untuk keluarga unsur tetap xᵢ, monotonisitas memberi c(∧ᵢ xᵢ) ≤ c(xᵢ) = xᵢ. • Sifat ekstensif memberi batas sebaliknya. • Dengan demikian, temu sembarang keluarga unsur tetap juga tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur tetap operator penutupan c adalah unsur x yang memenuhi c(x) = x. Untuk keluarga unsur tetap (xᵢ), temu mereka adalah m = ∧ᵢ xᵢ, jika temu tersebut ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan m = ∧ᵢ xᵢ, dengan c(xᵢ) = xᵢ untuk setiap i. 2. Karena m ≤ xᵢ dan c monoton, diperoleh c(m) ≤ c(xᵢ) = xᵢ untuk setiap i. Jadi, c(m) ≤ m. 3. Sifat ekstensif memberi m ≤ c(m). Maka, c(m) = m dan m merupakan unsur tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2}), definisikan c(X) = X ∪ {1}. Himpunan tetapnya adalah {{1}, {1, 2}}. Irisan kedua himpunan itu, yaitu {1}, tetap; irisan keluarga kosong adalah {1, 2}, yang juga tetap. Secara umum, jika setiap Xᵢ tetap, maka c(∩ᵢ Xᵢ) ⊆ c(Xᵢ) = Xᵢ untuk semua i; sifat ekstensif memberi kesamaan. Latihan: Tentukan c(∅). Kunci: {1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian bahwa temu keluarga unsur tetap merupakan unsur tetap, termasuk temu keluarga kosong apabila unsur terbesar tersedia.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-19A. Dipakai pada B33-19C, B33-19D, B33-19E. Sumber: Davey &amp; Priestley (2002) Bab 2 dan Bab 7.</p>
</details>
<details>
<summary><h3>C. Operasi gabung pada unsur tetap</h3></summary>
<p><strong>Catatan:</strong> Pada contoh, gabung biasa {1, 2} bukan unsur tertutup karena penerapan c menambahkan 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat menetapkan gabung tertutup sebagai c(∨ᵢ xᵢ) dan membuktikan bahwa hasilnya merupakan unsur tertutup terkecil yang berada di atas semua xᵢ.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan gabung tertutup sebagai ∨_c xᵢ = c(∨ᵢ xᵢ). • Membuktikan bahwa hasil tersebut tertutup dan merupakan batas atas terkecil di antara unsur tertutup. • Membedakan gabung tertutup dari gabung biasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk unsur tetap xᵢ dari operator penutupan c, gabung tertutup didefinisikan sebagai ∨_c xᵢ = c(∨ᵢ xᵢ), dengan ∨ᵢ xᵢ merupakan gabung biasa di kisi asal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan j = c(∨ᵢ xᵢ). Idempotensi memberi c(j) = j, sehingga j tertutup. Selain itu, xᵢ ≤ j untuk setiap i. 2. Misalkan y unsur tertutup yang menjadi batas atas setiap xᵢ. Maka, ∨ᵢ xᵢ ≤ y. Dengan monotonisitas, j = c(∨ᵢ xᵢ) ≤ c(y) = y. 3. Jadi, j adalah batas atas tertutup terkecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2, 3}), definisikan c(X) = X ∪ {3} jika {1, 2} ⊆ X, dan c(X) = X selain itu. Himpunan {1} dan {2} tertutup, tetapi gabung biasa keduanya, yaitu {1, 2}, tidak tertutup. Gabung dalam kisi himpunan tertutup adalah c({1, 2}) = {1, 2, 3}. Latihan: Hitung gabung tertutup {1} dan {2}. Kunci: {1, 2, 3}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi ∨_c xᵢ = c(∨ᵢ xᵢ), pembuktian sifat tertutup dan batas atas terkecilnya, serta perbedaan antara gabung tertutup dan gabung biasa.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-19A, B33-19B. Dipakai pada B33-19D, B33-19E. Sumber: Davey &amp; Priestley (2002) Bab 2 dan Bab 7.</p>
</details>
<details>
<summary><h3>D. Rekonstruksi penutupan dari himpunan tertutup</h3></summary>
<p><strong>Catatan:</strong> Keberadaan unsur terbesar memastikan bahwa keluarga unsur M yang berada di atas setiap x tidak kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membangun operator penutupan dari keluarga yang tertutup terhadap sembarang temu dan memuat unsur terbesar, lalu memeriksa syarat-syaratnya serta menentukan unsur tetapnya.</p>
<h4>Poin bahasan</h4>
<p>Dari keluarga M yang tertutup terhadap sembarang temu dan memuat unsur terbesar, tetapkan c(x) sebagai temu semua unsur M yang berada di atas x. • Memeriksa sifat ekstensif, monoton, dan idempoten pada pemetaan tersebut. • Membuktikan bahwa keluarga unsur tetap c tepat sama dengan M.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan M ⊆ L tertutup terhadap sembarang temu dan memuat unsur terbesar L. Untuk x ∈ L, definisikan c(x) = ∧{m ∈ M : x ≤ m}; yaitu, temu semua unsur M yang berada di atas x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Keluarga unsur M yang berada di atas x tidak kosong karena memuat unsur terbesar L. Karena M tertutup terhadap sembarang temu, c(x) ∈ M. Selain itu, x ≤ c(x), sehingga c bersifat ekstensif. 2. Jika x ≤ y, setiap unsur M di atas y juga di atas x sehingga c(x) ≤ c(y) (monoton). Karena c(x) ∈ M dan c(x) ≤ c(x), diperoleh c(c(x)) = c(x) (idempoten). 3. Jika x ∈ M, x menjadi unsur terkecil di {m ∈ M : x ≤ m}, sehingga c(x) = x dan Fix(c) = M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2}), ambil keluarga tertutup F = {∅, {1}, {1, 2}}. Definisikan c(X) sebagai irisan semua anggota F yang memuat X. Maka, c(∅) = ∅, c({1}) = {1}, c({2}) = {1, 2}, dan c({1, 2}) = {1, 2}. Pemetaan ini ekstensif, monoton, dan idempoten; himpunan tetapnya tepat F. Latihan: Hitung c({2}). Kunci: {1, 2}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas rekonstruksi operator penutupan dari keluarga M yang tertutup terhadap sembarang temu dan memuat unsur terbesar, pemeriksaan tiga syarat operator penutupan, serta kesamaan antara M dan keluarga unsur tetap.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-19A, B33-19B, B33-19C. Dipakai pada B33-19E. Sumber: Davey &amp; Priestley (2002) Bab 2 dan Bab 7.</p>
</details>
<details>
<summary><h3>E. Kesamaan citra dan himpunan unsur tetap</h3></summary>
<p><strong>Catatan:</strong> Dalam contoh, ∅ tidak berada dalam citra karena setiap hasil c mengandung 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membuktikan bahwa citra operator penutupan sama dengan himpunan unsur tetapnya dan memahami operasi kisi lengkap yang terbentuk pada himpunan tersebut.</p>
<h4>Poin bahasan</h4>
<p>Idempotensi memberi bahwa setiap unsur citra merupakan unsur tetap. • Setiap unsur tetap merupakan citra, sehingga citra sama dengan himpunan unsur tetap. • Himpunan unsur tetap membentuk kisi lengkap dengan temu dan gabung tertutup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Citra c adalah Im(c) = {c(x) : x ∈ L}, sedangkan himpunan unsur tetapnya adalah Fix(c) = {x ∈ L : c(x) = x}. Untuk operator penutupan, c idempoten, ekstensif, dan monoton.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika y = c(x), maka c(y) = c(c(x)) = c(x) = y. Jadi, Im(c) ⊆ Fix(c). 2. Jika y ∈ Fix(c), maka y = c(y), sehingga y merupakan unsur citra. Jadi, Fix(c) ⊆ Im(c) dan Im(c) = Fix(c). 3. Simpulkan bahwa operasi temu (irisan) dan gabung tertutup pada Fix(c) sehingga membentuk kisi lengkap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₄ = {0 &lt; a &lt; b &lt; 1}, definisikan c(0) = a, c(a) = a, c(b) = 1, dan c(1) = 1. Pemetaan c monoton, ekstensif, dan idempoten. Citra c adalah Im(c) = {a, 1}, dan himpunan unsur tetapnya tepat Fix(c) = {a, 1}. Dengan urutan yang diwarisi, {a, 1} membentuk kisi lengkap dua unsur. Latihan: Apakah unsur 0 berada dalam Im(c) pada contoh ini? (Kunci: Tidak, karena c(0) = a ≠ 0.)</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian Im(c) = Fix(c), serta struktur kisi lengkap pada himpunan unsur tetap dengan urutan yang diwarisi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-19A, B33-19B, B33-19C. Dipakai pada B33-20D. Sumber: Davey &amp; Priestley (2002) Bab 2 dan Bab 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Koneksi Galois berbasis urutan</h2></summary>
<p><strong>Catatan:</strong> Adjungsi urutan menghasilkan operator penutupan tanpa membahas teori Galois medan pada Buku 21. Definisi Bab: f: P → Q dan g: Q → P monoton dengan f(x) ≤ y jika dan hanya jika x ≤ g(y); unit x ≤ g(f(x)) dan kounit f(g(y)) ≤ y. Batas Bab: memakai konvensi monoton, tidak dicampur dengan konvensi antiton.</p>
<details>
<summary><h3>A. Membuktikan sifat adjungsi</h3></summary>
<p><strong>Catatan:</strong> Saat menerapkan ekuivalensi adjungsi, pastikan x berasal dari P dan y berasal dari Q; pertukaran domain dapat membuat substitusi untuk memperoleh unit atau counit tidak sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan adjungsi antara citra langsung dan prapeta serta menurunkan unit dan counit dengan domain yang tepat.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa kedua implikasi untuk setiap x dan y. • Menuliskan domain dan kodomain setiap peta. • Menurunkan unit dan counit dari ekuivalensi adjungsi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Koneksi Galois terdiri atas peta monoton f:P→Q dan g:Q→P yang memenuhi f(x)≤y jika dan hanya jika x≤g(y), untuk setiap x∈P dan y∈Q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan domain setiap peta: f:P→Q dan g:Q→P. Periksa bahwa f(x)≤y jika dan hanya jika x≤g(y) untuk setiap x∈P dan y∈Q. 2. Substitusikan y=f(x) ke ekuivalensi tersebut. Karena f(x)≤f(x), diperoleh unit x≤g(f(x)). 3. Substitusikan x=g(y). Karena g(y)≤g(y), diperoleh counit f(g(y))≤y. 4. Terapkan ekuivalensi adjungsi pada peta citra langsung f(A)=u(A) dan prapeta g(B)=u⁻¹(B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk u:X→Y dengan X={p,q,r}, Y={0,1}, u(p)=u(q)=0, dan u(r)=1, berlaku u({p})={0}. Karena itu, u({p})⊆{0} benar dan {p}⊆u⁻¹({0})={p,q} juga benar. Secara umum, u(A)⊆B jika dan hanya jika setiap x∈A memenuhi u(x)∈B; hal ini setara dengan A⊆u⁻¹(B). Latihan: Apakah u({p,r})⊆{0}? Kunci: Tidak. Himpunan {p,r} juga bukan himpunan bagian dari u⁻¹({0})={p,q}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemeriksaan dua arah ekuivalensi f(x)≤y jika dan hanya jika x≤g(y), penetapan domain dan kodomain, serta penurunan unit dan counit.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-20B, B33-20C, B33-20D. Sumber: Davey &amp; Priestley (2002) Bab 7.</p>
</details>
<details>
<summary><h3>B. Adjoin kiri mempertahankan semua gabung</h3></summary>
<p><strong>Catatan:</strong> Pernyataan umum mencakup supremum keluarga tak berhingga maupun keluarga kosong, asalkan supremum yang diperlukan ada di P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa adjoint kiri mempertahankan semua gabungan supremum yang ada dan menyatakan teorema dual untuk adjoint kanan.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan ekuivalensi f(s)≤y jika dan hanya jika f(xᵢ)≤y untuk setiap i. • Menerapkan sifat universal supremum untuk memperoleh f(s)=supᵢ f(xᵢ). • Menyatakan dengan jelas bahwa supremum yang digunakan harus ada.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika f:P→Q merupakan adjoint kiri bagi g:Q→P dan s=supᵢ xᵢ ada di P, maka f(s)=supᵢ f(xᵢ) di Q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan s=supᵢ xᵢ ada di P. Karena xᵢ≤s dan f monoton, berlaku f(xᵢ)≤f(s) untuk setiap i. 2. Untuk setiap y∈Q, gunakan adjungsi: f(s)≤y jika dan hanya jika s≤g(y). Karena s supremum keluarga xᵢ, syarat s≤g(y) setara dengan xᵢ≤g(y) untuk setiap i. 3. Simpulkan f(s) = supᵢ f(xᵢ) dari sifat universal supremum; secara dual, adjoin kanan mempertahankan semua infimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan u seperti pada B33-20A, untuk A={p} dan C={r}, berlaku u(A∪C)={0,1}=u(A)∪u(C). Untuk keluarga kosong, u(∅)=∅, sehingga citra langsung juga mempertahankan gabungan kosong. Latihan: Hitung u({p,q}) dan u({q,r}). Kunci: Keduanya masing-masing {0} dan {0,1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembuktian bahwa adjoint kiri mempertahankan supremum yang ada, penggunaan sifat universal supremum, dan pernyataan dual bahwa adjoint kanan mempertahankan infimum yang ada.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-20A. Dipakai pada B33-20C. Sumber: Davey &amp; Priestley (2002) Bab 7.</p>
</details>
<details>
<summary><h3>C. Komposisi g∘f sebagai operator penutupan</h3></summary>
<p><strong>Catatan:</strong> Dalam pembuktian idempotensi, counit diterapkan pada unsur f(x)∈Q sebelum kedua sisinya dipetakan oleh g; urutan ini memastikan bahwa domain setiap operasi sesuai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan sifat penutupan gf dan sifat interior fg dari unit dan counit tanpa mengasumsikan kedua peta saling invers.</p>
<h4>Poin bahasan</h4>
<p>Unit memberikan sifat ekstensif bagi gf, sedangkan monotonisitas f dan g membuat gf monoton. • Counit, setelah diterapkan melalui g, memberikan gfgf≤gf. • Unit dan monotonisitas memberikan arah sebaliknya, sehingga gf idempoten; secara dual, fg merupakan operator interior.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f:P→Q dan g:Q→P membentuk adjungsi dengan f sebagai adjoint kiri dan g sebagai adjoint kanan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Dari unit x≤g(f(x)), diperoleh x≤c(x). Karena f dan g monoton, komposisi c=gf juga monoton. 2. Terapkan counit f(g(y))≤y pada y=f(x), lalu terapkan g pada kedua sisi. Diperoleh g(f(g(f(x))))≤g(f(x)), atau c(c(x))≤c(x). 3. Terapkan sifat ekstensif x≤c(x) pada c(x). Diperoleh c(x)≤c(c(x)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan u(p)=u(q)=0 dan u(r)=1, operator c=u⁻¹u memenuhi c({p})={p,q}. Pengulangan memberi c({p,q})={p,q}, sehingga c²({p})=c({p}). Secara umum, unit dan counit adjungsi memberikan c(A)⊆c²(A) dan c²(A)⊆c(A), sehingga c idempoten. Latihan: Hitung c({r}). Kunci: {r}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas sifat ekstensif dan monoton operator gf, penggunaan counit untuk memperoleh gfgf≤gf, penggunaan unit untuk memperoleh arah sebaliknya, serta sifat kontraktif dan idempoten operator fg.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-20A, B33-20B. Dipakai pada B33-20D. Sumber: Davey &amp; Priestley (2002) Bab 7.</p>
</details>
<details>
<summary><h3>D. Penjenuhan citra dan prapeta</h3></summary>
<p><strong>Catatan:</strong> Himpunan c(A) memuat seluruh unsur yang mempunyai citra sama dengan suatu unsur A, bukan hanya unsur-unsur A itu sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung operator saturasi citra-prapeta dan mengkarakterisasi himpunan tetapnya sebagai gabungan serat-serat peta.</p>
<h4>Poin bahasan</h4>
<p>Untuk peta himpunan u:X→Y, operator yang dikaji ialah c(A)=u⁻¹(u(A)). • Himpunan c(A) merupakan gabungan serat-serat u yang beririsan dengan A. • Himpunan tetap c(A)=A tepat ketika A merupakan gabungan serat-serat u.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk peta himpunan u:X→Y dan A⊆X, definisikan c(A)=u⁻¹(u(A)). Serat u di atas y∈Y adalah himpunan u⁻¹({y}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk x∈X, gunakan definisi prapeta untuk memperoleh x∈c(A) jika dan hanya jika u(x)∈u(A). 2. Uraikan syarat u(x)∈u(A): syarat ini berlaku jika dan hanya jika terdapat a∈A dengan u(x)=u(a). Jadi, c(A) terdiri atas semua unsur yang berada dalam serat yang beririsan dengan A. 3. Simpulkan bahwa c(A)=A tepat jika A merupakan gabungan serat-serat penuh peta u.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada X={a,b,c,d}, definisikan u(a)=u(b)=1 dan u(c)=u(d)=2. Operator saturasi c(A)=u⁻¹(u(A)) mempunyai himpunan tetap ∅, {a,b}, {c,d}, dan X; setiap himpunan tetap merupakan gabungan serat u. Latihan: Tentukan c({b,c}). Kunci: X={a,b,c,d}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas peta himpunan u:X→Y, operator c(A)=u⁻¹(u(A)), deskripsi hasilnya melalui serat-serat u, dan karakterisasi himpunan tetap sebagai himpunan jenuh.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-19E, B33-20A, B33-20C. Dipakai pada B33-20E. Sumber: Davey &amp; Priestley (2002) Bab 7.</p>
</details>
<details>
<summary><h3>E. Ketunggalan pemetaan adjoin</h3></summary>
<p><strong>Catatan:</strong> Langkah antisimetri hanya sah jika kedua pertidaksamaan berada dalam urutan yang sama, yaitu P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan keunikan adjoint kanan untuk suatu peta pada pasangan urutan yang telah ditetapkan.</p>
<h4>Poin bahasan</h4>
<p>Jika g dan g′ sama-sama adjoint kanan bagi f, maka x≤g(y) jika dan hanya jika x≤g′(y) untuk setiap x. • Substitusikan x=g(y) dan x=g′(y) untuk memperoleh dua pertidaksamaan. • Gunakan antisimetri untuk menyimpulkan g(y)=g′(y).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk peta f:P→Q, peta g:Q→P disebut adjoint kanan jika f(x)≤y jika dan hanya jika x≤g(y), untuk semua x∈P dan y∈Q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil sembarang y∈Q. Karena g dan g′ sama-sama adjoint kanan bagi f, untuk setiap x∈P berlaku x≤g(y) jika dan hanya jika f(x)≤y, dan f(x)≤y jika dan hanya jika x≤g′(y). 2. Gabungkan ekuivalensi itu untuk memperoleh x≤g(y) jika dan hanya jika x≤g′(y), untuk setiap x∈P. 3. Pilih x=g(y) untuk memperoleh g(y)≤g′(y), lalu pilih x=g′(y) untuk memperoleh g′(y)≤g(y); dengan antisimetri pada P, disimpulkan g(y)=g′(y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada rantai C₃={0&lt;1&lt;2}, identitas f memiliki adjoint kanan g(x)=x karena f(x)≤y tepat ketika x≤y. Jika h(1)=2, maka h bukan adjoint kanan: untuk x=2 dan y=1, f(2)≤1 salah, tetapi 2≤h(1)=2 benar. Latihan: Tentukan g(1). Kunci: 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas keunikan adjoint kanan pada pasangan urutan yang sama, penggunaan dua substitusi untuk memperoleh pertidaksamaan, dan penerapan antisimetri.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-20A. Penutup bab ini. Sumber: Davey &amp; Priestley (2002) Bab 7.</p>
</details>
</details>
<details>
<summary><h2>Bab 21: Titik tetap pemetaan monoton pada kisi lengkap</h2></summary>
<p><strong>Catatan:</strong> Teorema Tarski menjamin keberadaan titik tetap tanpa syarat kekontinuan ataupun kontraksi metrik. Definisi Bab: untuk f: L → L monoton pada kisi lengkap L, μ = ∧{x : f(x) ≤ x} dan ν = ∨{x : x ≤ f(x)}. Batas Bab: iterasi berhingga hanya berlaku untuk L berhingga tanpa iterasi transfinit.</p>
<details>
<summary><h3>A. Ketakkosongan himpunan unsur pratetap</h3></summary>
<p><strong>Catatan:</strong> Langkah dari f(μ)≤p untuk setiap p∈P menuju f(μ)≤μ menggunakan fakta bahwa μ adalah infimum P, bukan sekadar anggota P.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa himpunan pratetap tidak kosong dan bahwa infimumnya memenuhi f(μ)≤μ pada kisi lengkap.</p>
<h4>Poin bahasan</h4>
<p>Unsur terbesar selalu berada dalam P={x:f(x)≤x}. • Karena P tidak kosong dan kisi lengkap, infimum μ=∧P ada. • Monotonisitas menghasilkan f(μ)≤f(p)≤p untuk setiap p∈P, sehingga f(μ)≤μ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f adalah peta monoton pada kisi lengkap L. Definisikan himpunan pratetap P={x∈L:f(x)≤x} dan himpunan pascatetap Q={x∈L:x≤f(x)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena f(⊤)∈L dan ⊤ merupakan unsur terbesar, berlaku f(⊤)≤⊤. Jadi, ⊤∈P dan P tidak kosong. 2. Kelengkapan L menjamin infimum μ=∧P ada. 3. Untuk setiap p∈P, berlaku μ≤p. Dengan monotonisitas f, diperoleh f(μ)≤f(p). Karena p∈P, berlaku f(p)≤p. Jadi, f(μ)≤p untuk setiap p∈P. 4. Karena μ=∧P adalah batas bawah terbesar P, simpulkan bahwa f(μ)≤μ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, tetapkan f(0)=0, f(a)=1, dan f(1)=1. Pemetaan ini monoton dan himpunan pratetap P={x:f(x)≤x} adalah {0,1}: f(0)=0≤0 dan f(1)=1≤1, sedangkan f(a)=1 tidak memenuhi f(a)≤a (sebab 1≰a). Karena itu, temu P adalah 0. Unsur terbesar 1 selalu berada di P karena f(1)≤1. Latihan: Tentukan temu P. Kunci: 0.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya menggunakan keberadaan unsur terbesar, kelengkapan kisi, definisi P, dan monotonisitas f untuk membuktikan f(μ)≤μ.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B33-21B, B33-21C, B33-21D. Sumber: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific Journal of Mathematics 5(2) (1955), 285–309; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>B. Bukti titik tetap terkecil</h3></summary>
<p><strong>Catatan:</strong> Untuk menyimpulkan bahwa μ adalah titik tetap terkecil, diperlukan kedua bagian pembuktian: μ harus terbukti sebagai titik tetap dan harus terbukti lebih kecil daripada setiap titik tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan monotonisitas untuk membuktikan bahwa μ adalah titik tetap terkecil dari peta monoton pada kisi lengkap.</p>
<h4>Poin bahasan</h4>
<p>Dari f(μ)≤μ dan monotonisitas, diperoleh f(f(μ))≤f(μ). • Karena itu, f(μ)∈P dan definisi μ=∧P memberikan μ≤f(μ). • Kedua pertidaksamaan menghasilkan f(μ)=μ, dan μ tidak lebih besar daripada titik tetap lain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f monoton pada kisi lengkap L, P={x∈L:f(x)≤x}, dan μ=∧P. Jika f(μ)≤μ, maka monotonisitas f memberikan f(f(μ))≤f(μ), sehingga f(μ)∈P.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Mulai dari f(μ)≤μ. Terapkan monotonisitas f pada kedua sisi untuk memperoleh f(f(μ))≤f(μ). 2. Berdasarkan definisi P={x:f(x)≤x}, pertidaksamaan tersebut menunjukkan bahwa f(μ)∈P. 3. Karena μ=∧P, berlaku μ≤f(μ). Gabungkan dengan f(μ)≤μ untuk memperoleh f(μ)=μ. 4. Jika f(z)=z, maka z∈P, sehingga μ=∧P≤z; jadi μ adalah titik tetap terkecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan f(0)=a, f(a)=a, dan f(1)=1. Himpunan pratetap P={x:f(x)≤x} adalah {a,1}; temu P adalah a. Karena f monoton dan f(a)=a, unsur a merupakan titik tetap terkecil. Latihan: Tentukan semua titik tetap f. Kunci: {a,1}; yang terkecil adalah a.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan f(f(μ))≤f(μ), keanggotaan f(μ) dalam P, penggunaan μ=∧P untuk memperoleh kesamaan f(μ)=μ, dan pembuktian bahwa μ tidak melebihi titik tetap lain.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-21A. Dipakai pada B33-21C, B33-21D, B33-21E. Sumber: Tarski (1955), hlm. 285–309; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>C. Titik tetap terbesar secara dual</h3></summary>
<p><strong>Catatan:</strong> Dalam argumen ini, ν≤f(ν) diperoleh dengan menunjukkan bahwa f(ν) merupakan batas atas Q, sedangkan f(ν)≤ν diperoleh setelah membuktikan bahwa f(ν) sendiri berada di Q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menggunakan ν=∨Q dan argumen dual untuk membuktikan keberadaan titik tetap terbesar bagi peta monoton pada kisi lengkap.</p>
<h4>Poin bahasan</h4>
<p>Gunakan ν=∨Q, dengan Q={x:x≤f(x)}. • Balik argumen titik tetap terkecil dengan memanfaatkan unsur terkecil dan monotonisitas. • Buktikan f(ν)=ν dan bahwa setiap titik tetap tidak melebihi ν.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f monoton pada kisi lengkap L dan Q={x∈L:x≤f(x)}. Unsur terkecil ⊥ berada di Q karena ⊥≤f(⊥). Dengan demikian, Q tidak kosong dan supremumnya ν=∨Q ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Karena ⊥≤f(⊥), diperoleh ⊥∈Q. Kelengkapan L menjamin ν=∨Q ada. 2. Untuk setiap q∈Q, berlaku q≤ν. Karena q≤f(q) dan f(q)≤f(ν) berdasarkan monotonisitas, diperoleh q≤f(ν). Jadi, ν≤f(ν). 3. Terapkan monotonisitas f pada ν≤f(ν) untuk memperoleh f(ν)≤f(f(ν)). Dengan demikian, f(ν)∈Q. 4. Diperoleh f(ν)≤ν sehingga f(ν)=ν, dan setiap titik tetap z memenuhi z∈Q sehingga z≤ν.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃={0&lt;a&lt;1}, definisikan f(0)=0, f(a)=a, dan f(1)=a. Himpunan pascatetap Q={x:x≤f(x)} adalah {0,a}; gabungan Q adalah a. Karena f(a)=a, unsur a merupakan titik tetap terbesar. Latihan: Tentukan semua titik tetap f. Kunci: {0,a}; yang terbesar adalah a.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi Q, keberadaan ν=∨Q, penggunaan monotonisitas untuk memperoleh ν≤f(ν) dan f(ν)≤ν, serta pembuktian bahwa setiap titik tetap tidak melebihi ν.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-21A, B33-21B. Dipakai pada B33-21D, B33-21E. Sumber: Tarski (1955), hlm. 285–309; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>D. Iterasi pemetaan monoton pada kisi berhingga</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan bahwa iterasi berhenti bergantung pada keberhinggaan L, sedangkan kesimpulan bahwa titik tetap yang dicapai adalah yang terkecil bergantung pada pemilihan unsur terkecil sebagai x₀ dan monotonisitas f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat memulai iterasi dari unsur terkecil, menetapkan x₀ sebagai unsur terkecil dan xₙ₊₁ = f(xₙ), lalu membuktikan bahwa urutannya meningkat pada himpunan berhingga dengan pemetaan monoton.</p>
<h4>Poin bahasan</h4>
<p>Mulai dengan x₀ sebagai unsur terkecil dan tetapkan xₙ₊₁ = f(xₙ). • Gunakan induksi dan monotonisitas f untuk membuktikan bahwa urutan (xₙ) meningkat. • Karena himpunannya berhingga, iterasi berhenti pada titik tetap terkecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan L adalah himpunan berhingga yang memiliki unsur terkecil dan f: L → L adalah pemetaan monoton.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan x₀ sebagai unsur terkecil. Karena x₀ ≤ x₁, monotonisitas f dan induksi menunjukkan bahwa xᵣ ≤ xᵣ₊₁ untuk setiap r. Karena L berhingga, urutan tersebut hanya dapat mengalami kenaikan ketat sebanyak berhingga kali. Jadi, untuk suatu indeks, xᵣ = xᵣ₊₁; akibatnya, f(xᵣ) = xᵣ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃ = {0 &lt; a &lt; 1}, tetapkan f(0) = a, f(a) = 1, dan f(1) = 1. Dengan memulai dari unsur terkecil x₀ = 0, iterasi menghasilkan x₁ = a, x₂ = 1, dan x₃ = 1. Urutan meningkat dan stabil di 1, serta f(1) = 1. Tidak ada titik tetap yang lebih kecil karena f(0) ≠ 0 dan f(a) ≠ a. Latihan: Jika iterasi dimulai dari a, pada unsur manakah iterasi berhenti? Kunci: 1.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini mencakup iterasi x₀ sebagai unsur terkecil, xₙ₊₁ = f(xₙ), pembuktian bahwa urutannya meningkat, serta alasan bahwa keberhinggaan menghasilkan stabilisasi pada titik tetap terkecil.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-21A, B33-21B, B33-21C. Dipakai pada B33-21E. Sumber: Tarski (1955), hlm. 285–309; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
<details>
<summary><h3>E. Tidak semua unsur pratetap merupakan titik tetap</h3></summary>
<p><strong>Catatan:</strong> Pada contoh ini, monotonisitas dapat diperiksa langsung dari urutan nilai 0 ≤ 0 ≤ 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat memberikan pemetaan monoton f pada rantai C₃ dengan f(0) = 0, f(a) = 0, dan f(1) = 1, serta menunjukkan bahwa a merupakan unsur pratetap tetapi bukan titik tetap.</p>
<h4>Poin bahasan</h4>
<p>Tentukan pemetaan monoton pada rantai C₃ dengan f(0) = 0, f(a) = 0, dan f(1) = 1. • Tunjukkan bahwa a memenuhi f(a) ≤ a, tetapi f(a) ≠ a. • Bedakan himpunan unsur pratetap dari himpunan titik tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada rantai C₃ = {0 &lt; a &lt; 1}, unsur x disebut pratetap bagi f jika f(x) ≤ x, sedangkan x disebut titik tetap jika f(x) = x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa monotonisitas dengan membandingkan nilai pada unsur yang berurutan: f(0) = 0 ≤ f(a) = 0 ≤ f(1) = 1. Periksa titik tetap: 0 dan 1 adalah titik tetap karena f(0) = 0 dan f(1) = 1. Unsur a bukan titik tetap karena f(a) = 0 ≠ a. Periksa unsur pratetap: f(a) = 0 ≤ a, sehingga a pratetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃, tetapkan f(0) = 0, f(a) = 0, dan f(1) = 1. Pemetaan ini monoton. Unsur a memenuhi f(a) = 0 ≤ a, sehingga a pratetap, tetapi f(a) ≠ a sehingga bukan titik tetap. Contoh ini menunjukkan bahwa himpunan unsur pratetap dapat lebih besar daripada himpunan titik tetap. Latihan: Apakah 1 merupakan titik tetap? Kunci: Ya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pemetaan monoton yang ditentukan pada rantai C₃, pemeriksaan unsur pratetap dan titik tetapnya, serta perbedaan kedua himpunan tersebut.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-21A, B33-21B, B33-21C. Penutup bab ini. Sumber: Tarski (1955), hlm. 285–309; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 22: Berkas kisi, sertifikat sifat, dan batas wilayah</h2></summary>
<p><strong>Catatan:</strong> Contoh penyangkal dan bukti universal memiliki fungsi masing-masing dan tidak saling menggantikan. Definisi Bab: D₁₂, M₃, N₅, rantai, dan himpunan kuasa diuji dengan aturan urutan dan operasi eksplisit. Batas Bab: tidak membuka gelanggang Boolean Buku 32, bentuk normal logika, ordinal/kardinal, ataupun kisi kriptografi Buku 37.</p>
<details>
<summary><h3>A. Berkas kisi pembagi D₁₂</h3></summary>
<p><strong>Catatan:</strong> Dalam urutan habis-bagi, temu bukan sekadar unsur yang kebetulan lebih kecil, melainkan pembagi terbesar bersama; gabungnya adalah kelipatan persekutuan terkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membangun relasi habis-bagi pada kisi pembagi 12 dan menghitung semua temu serta gabung dengan menggunakan hubungan antara pembagi terbesar bersama, kelipatan persekutuan terkecil, dan eksponen prima.</p>
<h4>Poin bahasan</h4>
<p>Bangun relasi habis-bagi pada himpunan pembagi positif 12. • Hitung semua temu dan gabung menggunakan pembagi terbesar bersama dan kelipatan persekutuan terkecil. • Cocokkan operasi tersebut dengan nilai minimum dan maksimum eksponen prima.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi pembagi D₁₂ adalah himpunan pembagi positif 12, yaitu D₁₂ = {1, 2, 3, 4, 6, 12}, dengan urutan habis-bagi: d ≤ e jika dan hanya jika d membagi e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis setiap pembagi d dalam bentuk d = 2ᵅ3ᵝ, dengan 0 ≤ α ≤ 2 dan 0 ≤ β ≤ 1. Relasi d membagi e berlaku tepat ketika setiap eksponen pada d tidak melebihi eksponen yang bersesuaian pada e.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kisi pembagi D₁₂ = {1, 2, 3, 4, 6, 12} isomorfik dengan C₃ × C₂ melalui pemetaan d = 2ᵅ3ᵝ ↦ (α, β), dengan 0 ≤ α ≤ 2 dan 0 ≤ β ≤ 1. Operasi pembagi terbesar bersama dan kelipatan persekutuan terkecil menjadi nilai minimum dan maksimum koordinat. Dengan demikian, D₁₂ distributif dan modular. Sebagai pembanding, M₃ modular tetapi tidak distributif, sedangkan N₅ tidak modular. Latihan: Apa citra 12 pada pemetaan eksponen tersebut? Kunci: (2, 1).</p>
<h4>Batas Cakupan</h4>
<p>Membahas relasi habis-bagi pada D₁₂, perhitungan temu dan gabung melalui pembagi terbesar bersama dan kelipatan persekutuan terkecil, serta pencocokan operasi itu dengan minimum dan maksimum eksponen prima.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-03C, B33-12D. Dipakai pada B33-22B, B33-22C, B33-22D. Sumber: Davey &amp; Priestley (2002) Bab 1-2; Grätzer (2011) Bab 1.</p>
</details>
<details>
<summary><h3>B. Berkas pemisahan tiga sifat kisi</h3></summary>
<p><strong>Catatan:</strong> Bedakan sifat yang diuji: kegagalan distributivitas pada M₃ tidak berarti M₃ gagal modularitas, dan kegagalan modularitas pada N₅ ditunjukkan oleh dua hasil yang berbeda pada identitas modular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membandingkan rantai C₃, M₃, dan N₅ serta memberikan saksi mengenai komplemen, distributivitas, dan modularitas pada ketiga kisi tersebut.</p>
<h4>Poin bahasan</h4>
<p>Bandingkan sifat rantai C₃, kisi M₃, dan kisi N₅. • Berikan saksi untuk keberadaan komplemen serta kegagalan distributivitas atau modularitas. • Nyatakan sifat yang berlaku pada masing-masing contoh tanpa menggeneralisasikannya ke semua kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>C₃ adalah rantai tiga unsur, sedangkan M₃ dan N₅ adalah kisi dengan lima unsur yang digunakan sebagai contoh untuk membandingkan sifat komplemen, distributivitas, dan modularitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada C₃, hitung temu dan gabung sebagai minimum dan maksimum. Kisi ini distributif dan modular, tetapi unsur tengahnya tidak memiliki komplemen. Pada M₃, periksa tabel operasi untuk melihat bahwa kisi ini modular dan setiap atom memiliki komplemen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bandingkan C₃, M₃, dan N₅. C₃ adalah kisi distributif dan modular, tetapi tidak semua unsurnya memiliki komplemen. M₃ modular dan setiap atomnya memiliki komplemen, tetapi tidak distributif. N₅ tidak modular: untuk a ≤ b dan c yang tidak sebanding dengan a maupun b, berlaku a ∨ (c ∧ b) = a, sedangkan (a ∨ c) ∧ b = b. Latihan: Struktur mana yang menjadi contoh kisi modular tetapi tidak distributif? Kunci: M₃.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perbandingan C₃, M₃, dan N₅, termasuk saksi yang menunjukkan keberadaan komplemen atau kegagalan distributivitas dan modularitas.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-22A. Dipakai pada B33-22E. Sumber: Davey &amp; Priestley (2002) Bab 2, Bab 4; Grätzer (2011) Bab 5.</p>
</details>
<details>
<summary><h3>C. Berkas kongruensi dan hasil bagi</h3></summary>
<p><strong>Catatan:</strong> Agar operasi pada hasil bagi terdefinisi dengan baik, hasil operasi tidak boleh berubah kelas ketika wakilnya diganti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Dapat membentuk hasil bagi dari rantai C₃ dengan menggabungkan interval yang ditentukan, lalu menghitung kelas dan operasinya.</p>
<h4>Poin bahasan</h4>
<p>Gabungkan interval {0, a} pada rantai C₃ menjadi satu kelas. • Hitung kelas hasil bagi beserta operasi temu dan gabungnya. • Buktikan bahwa pemetaan hasil bagi surjektif dan bahwa pasangan unsur yang memiliki citra sama tepat merupakan partisi yang ditentukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada C₃ = {0 &lt; a &lt; 1}, gunakan partisi θ = {{0, a}, {1}}. Kelas hasil bagi adalah [0] = {0, a} dan [1] = {1}, dengan urutan [0] &lt; [1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa keterdefinisian operasi pada θ = {{0, a}, {1}} dengan menghitung [0] ∧ [1] = [0] dan [0] ∨ [1] = [1]. Langkah 2: Definisikan q(0) = q(a) = [0] dan q(1) = [1], lalu verifikasi q surjektif dan mempertahankan temu serta gabung sehingga C₃/θ ≅ C₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada C₃ = {0 &lt; a &lt; 1} dengan θ = {{0, a}, {1}}, kelas [0] = {0, a} dan [1] = {1} merupakan interval sehingga q: C₃ → C₃/θ mempertahankan operasi dan menghasilkan dua kelas. Sebagai pembanding pada D₁₂, relasi d θ e jika v₂(d) = v₂(e) membagi D₁₂ menjadi tiga kelas interval {1, 3}, {2, 6}, dan {4, 12}. Latihan: Pada θ di C₃, tentukan hasil [0] ∨ [1] dan periksa apakah [a] = [0]. (Kunci: [0] ∨ [1] = [1]; ya, [a] = [0] = {0, a}.)</p>
<h4>Batas Cakupan</h4>
<p>Membahas penggabungan interval {0, a}, penghitungan kelas dan operasi hasil bagi, serta pemetaan surjektif yang mempertahankan temu dan gabung.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B33-09D, B33-22A. Dipakai pada B33-22E. Sumber: Grätzer (2011) Bab 3; Davey &amp; Priestley (2002) Bab 2.</p>
</details>
  <details>
  <summary><h3>D. Dossier Representasi Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Dossier ini menggunakan dua kisi pembagi untuk memverifikasi representasi Birkhoff secara konkret tanpa mengulang contoh rantai C₃ dari Bab 17. Pada D₁₂, unsur gabung-tak-teruraikan membentuk poset 2&lt;4 dan 3 yang tak sebanding; pada D₆, unsur 2 dan 3 membentuk antirantai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenumerasi himpunan bawah dari J(D₁₂) dan J(D₆), memeriksa pemetaan representasi Birkhoff pada kedua kisi pembagi, serta membedakan jumlah himpunan bawah dari banyaknya seluruh himpunan bagian.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan J(D₁₂)={2,3,4} dengan 2&lt;4 dan 3 tak sebanding dengan keduanya. • Menghitung enam himpunan bawah J(D₁₂). • Membandingkan dengan J(D₆)={2,3} yang merupakan antirantai dan memiliki empat himpunan bawah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D₁₂={1,2,3,4,6,12} diurutkan dengan relasi habis-bagi. Unsur gabung-tak-teruraikan D₁₂ adalah J(D₁₂)={2,3,4}, dengan 2&lt;4 sedangkan 3 tak sebanding dengan 2 maupun 4. Untuk D₆={1,2,3,6}, J(D₆)={2,3} adalah antirantai. Untuk kisi distributif hingga L, gunakan Φ(x)={j∈J(L):j≤x} dan invers D↦∨D pada himpunan bawah D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Enumerasikan himpunan bawah J(D₁₂): ∅, {2}, {3}, {2,3}, {2,4}, dan {2,3,4}; himpunan {4} tidak diperbolehkan karena 2&lt;4. 2. Hitung Φ(x)={j∈{2,3,4}:j membagi x}; pemetaan ini menghasilkan keenam himpunan bawah tersebut untuk x∈D₁₂, dan inversnya mengambil KPK dari setiap himpunan bawah dengan KPK himpunan kosong didefinisikan 1. 3. Pada D₆, karena J(D₆)={2,3} antirantai, semua empat himpunan bagian ∅, {2}, {3}, dan {2,3} adalah himpunan bawah. 4. Verifikasi bijektivitas dengan mencocokkan Φ(1), Φ(2), Φ(3), Φ(4), Φ(6), dan Φ(12) dengan enam himpunan bawah D₁₂; uji pula bahwa Φ(x∧y)=Φ(x)∩Φ(y) dan Φ(x∨y)=Φ(x)∪Φ(y) untuk pasangan yang dipilih. Teorema yang dipakai berlaku untuk kisi distributif hingga, bukan untuk semua kisi tanpa hipotesis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D₁₂, Φ(1)=∅, Φ(2)={2}, Φ(3)={3}, Φ(4)={2,4}, Φ(6)={2,3}, dan Φ(12)={2,3,4}. Keenam citra itu tepat merupakan seluruh himpunan bawah J(D₁₂), sehingga D₁₂≅O(J(D₁₂)); jumlahnya 6, bukan 2³=8, karena hubungan 2&lt;4 melarang {4} tanpa {2}. Pada D₆, keempat himpunan bagian J(D₆) semuanya merupakan himpunan bawah, sehingga D₆≅O(J(D₆)). Latihan: Apa citra balik dari {2,4} pada D₁₂? Kunci: 4, karena 2∨4=KPK(2,4)=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup enumerasi J(D₁₂) dan J(D₆), pemetaan Φ, invers melalui gabung, serta uji operasi pada contoh kisi distributif hingga. Hasil ini tidak memperluas Teorema Representasi Birkhoff ke kisi tak hingga atau menyamakan semua kisi distributif dengan aljabar Boolean.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B33-17A, B33-17B, B33-17C; Pemakai: B33-22E; Keterkaitan: Pada B33-22E (Peta Batas Wilayah Teori Kisi), pembaca merangkum batas penerapan Teorema Representasi Birkhoff; bekal dari B33-22D ialah sertifikat konkret berupa domain, relasi urutan, daftar J(L), daftar himpunan bawah, bijektivitas Φ, dan pemeriksaan dua operasi. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, edisi ke-2 (2002), Bab 5: Representation: The Finite Case; G. Birkhoff, Rings of Sets, Duke Mathematical Journal 3(3) (1937), DOI https://doi.org/10.1215/S0012-7094-37-00334-X; M. Doty, Birkhoff's Representation Theorem For Finite Distributive Lattices, Archive of Formal Proofs (2022), https://isa-afp.org/entries/Birkhoff_Finite_Distributive_Lattices.html.</p>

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

</details>
</details>
