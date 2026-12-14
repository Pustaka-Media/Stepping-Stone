<h1>Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar</h1>
<h2>Daftar Bab Buku 30</h2>
<details>
<summary><h2>Bab 1: Aksioma braket dan karakteristik</h2></summary>
<p><strong>Catatan:</strong> Batas bab ini mencakup aljabar Lie, komutator, turunan, homomorfisme, dan contoh klasik, termasuk representasi dasar. Grup Lie beserta aspek manifolnya dibahas dalam cabang Geometri dan Topologi; teori grup abstrak dibahas dalam Buku 12–16. Alternasi lebih aman digunakan sebagai aksioma daripada antisimetris. Dalam bab ini, k adalah medan, L adalah ruang vektor, dan [−,−] adalah pemetaan bilinear yang memenuhi [x,x]=0 serta identitas Jacobi berupa jumlah siklik yang bernilai nol. Contoh struktural utama menggunakan ℚ atau ℂ, kecuali contoh tandingan pada karakteristik 2.</p>

<details>
<summary><h3>A. Braket bilinear</h3></summary>
<p><strong>Catatan:</strong> Pisahkan kontribusi setiap nilai braket sebelum menggunakan alternasi atau identitas Jacobi. Jika [a,c]=a dan [b,c]=b, bilinearitas memberikan [2a+b,c]=2a+b; koefisien a adalah 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan bilinearitas untuk menghitung [2a+b,c] dari data [a,c]=a dan [b,c]=b, serta menentukan koefisien a hasilnya.</p>
<h4>Poin bahasan</h4>
<p>• Memeriksa aditivitas dan perkalian skalar pada kedua masukan braket. • Membedakan braket dari perkalian skalar. • Mendefinisikan konstanta struktur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Braket Lie adalah pemetaan bilinear dan bergantian pada ruang vektor yang memenuhi identitas Jacobi. Karakteristik medan menentukan konsekuensi tanda. Untuk basis {e<sub>i</sub>}, konstanta struktur c<sub>ij</sub><sup>r</sup> ditentukan oleh [e<sub>i</sub>,e<sub>j</sub>]=Σ<sub>r</sub>c<sub>ij</sub><sup>r</sup>e<sub>r</sub>. Bergantian berarti [x,x]=0 untuk setiap x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis [2a+b,c]=[2a,c]+[b,c] menggunakan aditivitas pada masukan pertama. Langkah 2: Gunakan kesesuaian braket dengan perkalian skalar untuk memperoleh [2a,c]=2[a,c]. Langkah 3: Substitusikan [a,c]=a dan [b,c]=b, lalu jumlahkan: [2a+b,c]=2a+b; koefisien a ialah 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ruang dengan basis a,c dan braket [a,c]=a, bilinearitas memberi [2a,c]=2a. Latihan: Jika [a,c]=2a dan [b,c]=3b, hitung [a+2b,c] dan tentukan koefisien a. (Kunci: [a+2b,c]=2a+6b; koefisien a ialah 2.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan ruang vektor berdimensi hingga atas ℚ atau ℂ. Bilinearitas saja tidak menjamin bahwa suatu braket memenuhi alternasi dan identitas Jacobi. Pemeriksaan alternasi tidak menggantikan pemeriksaan identitas Jacobi.</p>
<h4>Keterkaitan</h4>
<p>Alat: Distributivitas dan kesesuaian braket dengan perkalian skalar; Pemakai: B30-01B, B30-01C, B30-01D, B30-01E; Orientasi: Gunakan bilinearitas sebelum memeriksa alternasi dan identitas Jacobi; Catatan: ID B30-01A; koefisien dalam perluasan braket dapat dihitung langsung dari konstanta struktur. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.1).</p>
</details>

<details>
<summary><h3>B. Alternasi menghasilkan sifat antisimetris</h3></summary>
<p><strong>Catatan:</strong> Kembangkan [x+y,x+y] menggunakan bilinearitas, lalu gunakan alternasi pada suku diagonal. Jika [x,y]=4e dan [y,x]=−4e, koefisien e dalam [x+y,x+y] adalah 4−4=0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan hubungan [x,y]=−[y,x] dari aksioma alternasi dan menghitung braket pada jumlah dua vektor.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan [x+y,x+y]. • Menghapus suku diagonal dengan alternasi. • Menurunkan hubungan antisimetris tanpa menganggapnya sebagai aksioma terpisah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Braket bergantian memenuhi [u,u]=0 untuk setiap u. Dengan bilinearitas, [x+y,x+y]=[x,x]+[x,y]+[y,x]+[y,y].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kembangkan [x+y,x+y] menjadi [x,x]+[x,y]+[y,x]+[y,y]. Langkah 2: Gunakan alternasi sehingga [x,x]=[y,y]=[x+y,x+y]=0. Langkah 3: Simpulkan [x,y]+[y,x]=0, sehingga [y,x]=−[x,y].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika [x,y]=4e dan [y,x]=−4e, maka [x+y,x+y]=0+4e−4e+0=0. Latihan: Jika [u,v]=3z, tentukan [u+2v,u+2v], dengan [u,u]=[v,v]=0. (Kunci: [u+2v,u+2v]=2[u,v]+2[v,u]=6z−6z=0.)</p>
<h4>Batas Cakupan</h4>
<p>Penurunan antisimetris berlaku pada setiap medan karena bersumber dari alternasi dan bilinearitas. Dalam karakteristik 2, tanda negatif sama dengan tanda positif; oleh sebab itu, sifat antisimetris tidak dengan sendirinya menjamin alternasi.</p>
<h4>Keterkaitan</h4>
<p>Alat: Bilinearitas dan aksioma alternasi dari B30-01A; Pemakai: B30-01C, B30-01D, B30-01E; Orientasi: Gunakan hubungan antisimetris untuk menulis identitas Jacobi dalam bentuk turunan; Catatan: ID B30-01B; pemeriksaan alternasi tetap diperlukan, terutama pada karakteristik 2. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.1).</p>
</details>

<details>
<summary><h3>C. Identitas Jacobi dalam dua bentuk</h3></summary>
<p><strong>Catatan:</strong> Identitas Jacobi dapat ditulis sebagai jumlah siklik yang bernilai nol atau sebagai identitas turunan. Pada aljabar Lie sl<sub>2</sub>(ℚ), dengan [h,f]=−2f, [e,f]=h, dan [e,h]=−2e, kedua bentuk memberikan [e,[h,f]]=−2h dan [[e,h],f]+[h,[e,f]]=−2h.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan identitas Jacobi dalam bentuk jumlah siklik dan bentuk turunan, lalu memeriksa kesetaraannya menggunakan antisimetris.</p>
<h4>Poin bahasan</h4>
<p>• Menyusun jumlah siklik Jacobi. • Menggunakan [z,x]=−[x,z]. • Menurunkan identitas [x,[y,z]]=[[x,y],z]+[y,[x,z]].</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas Jacobi ialah [x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0. Dengan antisimetris, bentuk ini setara dengan [x,[y,z]]=[[x,y],z]+[y,[x,z]].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis jumlah siklik [x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0. Langkah 2: Ganti [z,x] dengan −[x,z] dan [z,[x,y]] dengan −[[x,y],z]. Langkah 3: Susun ulang suku untuk memperoleh [x,[y,z]]=[[x,y],z]+[y,[x,z]], lalu periksa tiap braket dalam contoh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sl<sub>2</sub>(ℚ), [e,[h,f]]=[e,−2f]=−2h, sedangkan [[e,h],f]+[h,[e,f]]=[−2e,f]+[h,h]=−2h+0=−2h. Latihan: Dalam sl<sub>2</sub>(ℚ), hitung [h,[e,f]] dan [[h,e],f]+[e,[h,f]]. (Kunci: [h,[e,f]]=[h,h]=0; ruas kanan [2e,f]+[e,−2f]=2h−2h=0.)</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan dua bentuk menggunakan sifat antisimetris yang diturunkan dari alternasi. Pemeriksaan pada satu contoh tidak membuktikan identitas Jacobi untuk semua vektor; identitas tersebut harus berlaku bagi setiap tiga masukan.</p>
<h4>Keterkaitan</h4>
<p>Alat: Antisimetris dari B30-01B dan bilinearitas dari B30-01A; Pemakai: B30-01D, B30-01E; Orientasi: Terapkan identitas Jacobi pada braket nol dan uji calon braket; Catatan: ID B30-01C; bentuk turunan berguna untuk menguji tindakan braket terhadap braket lain. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.1).</p>
</details>

<details>
<summary><h3>D. Aljabar Lie abelian</h3></summary>
<p><strong>Catatan:</strong> Pada aljabar Lie abelian, setiap braket bernilai nol. Karena itu, [2x+3y,x−y]=0, dan koefisien setiap vektor basis pada hasilnya juga nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali aljabar Lie abelian, menghitung braketnya, dan membedakannya dari ruang vektor berdimensi nol.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan braket identik nol. • Memeriksa identitas Jacobi tanpa pembatasan dimensi. • Membedakan aljabar Lie abelian tak nol dari ruang vektor nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Lie L disebut abelian jika [u,v]=0 untuk semua u,v∈L. Setiap ruang vektor atas medan k menjadi aljabar Lie abelian dengan braket identik nol, termasuk ruang berdimensi positif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa bahwa braket yang ditetapkan bernilai nol untuk setiap pasangan vektor. Langkah 2: Substitusikan braket nol ke dalam alternasi dan identitas Jacobi; semua suku bernilai nol. Langkah 3: Untuk menghitung braket kombinasi linear, gunakan definisi atau kembangkan dengan bilinearitas, lalu nyatakan semua koefisien basisnya sebagai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ<sup>2</sup> dengan braket identik nol, [2x+3y,x−y]=0. Aljabar ini berdimensi dua dan bukan ruang vektor nol. Latihan: Pada aljabar Lie abelian dengan basis p,q, hitung [4p−q,2p+5q] dan sebutkan koefisien p serta q. (Kunci: braketnya 0; koefisien p=0 dan koefisien q=0.)</p>
<h4>Batas Cakupan</h4>
<p>Braket identik nol memenuhi alternasi dan identitas Jacobi atas medan apa pun. Tidak setiap aljabar Lie berdimensi positif abelian; untuk menentukannya, braket semua pasangan vektor harus bernilai nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: Alternasi dari B30-01B dan identitas Jacobi dari B30-01C; Pemakai: B30-18C; Orientasi: Gunakan aljabar Lie abelian sebagai contoh dasar sebelum menguji calon braket yang tidak memenuhi Jacobi; Catatan: ID B30-01D; braket identik nol menghasilkan aljabar Lie dalam setiap dimensi. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.1).</p>
</details>

<details>
<summary><h3>E. Sertifikat kegagalan braket</h3></summary>
<p><strong>Catatan:</strong> Braket bilinear dan bergantian belum tentu memenuhi identitas Jacobi. Satu tiga serangkai vektor yang menghasilkan jumlah siklik Jacobi tak nol menjadi sertifikat kegagalan. Untuk [a,b]=a, [b,c]=b, dan [c,a]=c, jumlah siklik pada (a,b,c) adalah a+b+c.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji calon braket bergantian pada satu tiga serangkai vektor dan menggunakan hasil tak nol untuk membuktikan bahwa calon tersebut bukan braket Lie.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan nilai braket melalui konstanta struktur. • Menghitung jumlah siklik Jacobi pada vektor basis. • Menyajikan hasil tak nol sebagai sertifikat kegagalan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil V=ℚa⊕ℚb⊕ℚc dan tetapkan pemetaan bilinear bergantian β dengan β(a,b)=a, β(b,c)=b, β(c,a)=c. Nilai pasangan terbalik ditentukan oleh β(u,v)=−β(v,u), dan β(u,u)=0. Pemetaan ini adalah calon braket, tetapi belum tentu braket Lie.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan nilai diagonal nol dan nilai pasangan terbalik memenuhi antisimetris. Langkah 2: Hitung J(a,b,c)=β(a,β(b,c))+β(b,β(c,a))+β(c,β(a,b)) menggunakan data yang diberikan. Langkah 3: Jika J(a,b,c)≠0, nyatakan bahwa identitas Jacobi gagal dan β bukan braket Lie.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan β(a,b)=a, β(b,c)=b, dan β(c,a)=c, diperoleh J(a,b,c)=β(a,b)+β(b,c)+β(c,a)=a+b+c≠0. Karena a,b,c bebas linear, β bukan braket Lie. Latihan: Pada basis u,v,w atas ℚ, tetapkan β(u,v)=u, β(v,w)=v, β(w,u)=0, lalu perluas secara bilinear dan bergantian. Hitung J(u,v,w) dan tentukan apakah β merupakan braket Lie. (Kunci: J(u,v,w)=β(u,β(v,w))+β(v,β(w,u))+β(w,β(u,v))=β(u,v)+β(v,0)+β(w,u)=u+0+0=u≠0; β bukan braket Lie.)</p>
<h4>Batas Cakupan</h4>
<p>Satu nilai Jacobi yang tak nol cukup untuk membuktikan kegagalan, tetapi nilai nol pada satu tiga serangkai saja tidak membuktikan identitas Jacobi secara umum. Untuk membuktikannya, identitas harus diperiksa pada semua masukan, atau pada semua tiga serangkai basis melalui multilinearitas.</p>
<h4>Keterkaitan</h4>
<p>Alat: Bilinearitas dari B30-01A, alternasi dari B30-01B, dan identitas Jacobi dari B30-01C; Pemakai: Bab berikutnya tentang komutator dari aljabar asosiatif; Orientasi: Gunakan sertifikat kegagalan untuk membedakan calon braket dari braket Lie; Catatan: ID B30-01E; satu jumlah Jacobi tak nol sudah cukup untuk menolak syarat aljabar Lie. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.1).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Komutator dari aljabar asosiatif</h2></summary>
<p><strong>Catatan:</strong> Pembatalan kata membuktikan identitas Jacobi secara umum, bukan hanya melalui contoh matriks. Untuk aljabar asosiatif A atas medan k, tetapkan [x, y] = xy − yx. Aljabar matriks M<sub>n</sub>(k), yang juga ditulis gl<sub>n</sub>(k), memakai komutator ini. A tidak harus komutatif, dan braket Lie pada umumnya tidak asosiatif.</p>

<details>
<summary><h3>A. Komutator bergantian</h3></summary>
<p><strong>Catatan:</strong> ID B30-02A; Pasangkan kata yang sama dengan mempertahankan tanda dalam xy − yx. Untuk X = 2E<sub>12</sub> + 3E<sub>21</sub>, komutator [X, X] bernilai nol. Secara khusus, entri (1,1) yang berasal dari hasil kali silang adalah 2 × 3 − 3 × 2 = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan [x, x] = 0 dari definisi komutator dan memeriksa hasilnya pada matriks X = 2E<sub>12</sub> + 3E<sub>21</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung xx − xx; • menggunakan sifat distributif untuk menunjukkan kebilinearan; • membedakan sifat bergantian dari sifat antisimetris, termasuk pada karakteristik 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada aljabar asosiatif A, komutator didefinisikan dengan [x, y] = xy − yx. Sifat distributif perkalian menjadikan komutator bilinear. Kesamaan [x, x] = 0 mengikuti langsung dari definisi, tanpa membatasi karakteristik medan. Notasi E<sub>ij</sub> menyatakan matriks satuan yang hanya memiliki entri 1 pada posisi (i,j).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ganti setiap komutator dengan selisih dua hasil kali menurut [x, y] = xy − yx. Langkah 2: Untuk [X, X], tulis XX − XX dan gunakan sifat distributif jika X dinyatakan sebagai jumlah matriks. Langkah 3: Kelompokkan hasil kali sejenis, lalu periksa entri yang diminta; untuk hasil kali silang pada contoh, hitung 2 × 3 − 3 × 2 = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk X = 2E<sub>12</sub> + 3E<sub>21</sub>, berlaku [X, X] = XX − XX = 0. Entri (1,1) dari hasil kali silang juga tampak sebagai 2 × 3 − 3 × 2 = 0. Latihan: Tunjukkan bahwa [a x + b y, z] = a[x, z] + b[y, z] untuk a,b di k. (Kunci: Dengan distributivitas, (ax + by)z − z(ax + by) = a(xz − zx) + b(yz − zy).)</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada aljabar asosiatif dan komutatornya. Komutator bergantian dan memenuhi identitas Jacobi; sifat-sifat ini tidak menyatakan bahwa perkalian komutator asosiatif. Pembuktian melalui pembatalan kata bergantung pada asosiativitas perkalian.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi [x, y] = xy − yx dan sifat distributif; Pemakai: B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: Gunakan pembatalan kata pada subbab berikut untuk membuktikan identitas Jacobi; Catatan: ID B30-02A; pertahankan kedua suku pengurang saat menghitung komutator dan periksa bahwa [x, x] = 0; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2).</p>

</details>
<details>
<summary><h3>B. Pembatalan Jacobi</h3></summary>
<p><strong>Catatan:</strong> ID B30-02B; Kembangkan jumlah Jacobi menggunakan [x, y] = xy − yx. Dalam penjumlahan [x,[y,z]] + [y,[z,x]] + [z,[x,y]], setiap kata muncul dengan koefisien total nol. Sebagai contoh, xyz muncul sekali dengan tanda positif dan sekali dengan tanda negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengembangkan jumlah Jacobi dan menjelaskan pembatalan setiap kata menggunakan asosiativitas perkalian.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan ketiga komutator bersarang; • mengelompokkan dua belas suku menurut urutan huruf; • menggunakan asosiativitas aljabar A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah Jacobi ialah [x,[y,z]] + [y,[z,x]] + [z,[x,y]]. Kata xyz menyatakan hasil kali berurutan x, y, z dalam aljabar asosiatif. Asosiativitas memastikan pengelompokan hasil kali tidak mengubah kata tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kembangkan [x,[y,z]] menjadi xyz − xzy − yzx + zyx. Langkah 2: Kembangkan dua suku siklik lainnya dengan aturan yang sama. Langkah 3: Kelompokkan seluruh suku menurut urutan huruf; untuk xyz, jumlahkan koefisiennya, yaitu 1 − 1 = 0, lalu periksa pembatalan untuk kata lainnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ekspansi suku pertama ialah xyz − xzy − yzx + zyx. Setelah dua suku siklik ditambahkan, masing-masing kata dalam jumlah Jacobi memiliki koefisien nol; khusus xyz, koefisiennya 1 − 1 = 0. Latihan: Tentukan koefisien yxz dalam ekspansi jumlah Jacobi tersebut. (Kunci: 0, sebab yxz muncul sekali dengan tanda positif dan sekali dengan tanda negatif.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku pada aljabar asosiatif di atas medan apa pun. Pengembangan komutator memakai asosiativitas dan sifat distributif; tidak diperlukan asumsi bahwa x, y, dan z saling komutatif.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-02A, definisi komutator dan asosiativitas; Pemakai: B30-02C; Orientasi: Terapkan rumus perkalian matriks satuan untuk memperoleh komutator matriks secara konkret; Catatan: ID B30-02B; pembatalan kata membuktikan identitas Jacobi, bukan asosiativitas braket; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2).</p>

</details>
<details>
<summary><h3>C. Matriks satuan</h3></summary>
<p><strong>Catatan:</strong> ID B30-02C; Matriks satuan memenuhi E<sub>ij</sub>E<sub>kl</sub> = δ<sub>jk</sub>E<sub>il</sub>, dengan δ<sub>jk</sub> bernilai 1 jika j = k dan 0 selainnya. Karena itu, [E<sub>12</sub>, E<sub>23</sub>] = E<sub>13</sub>, sehingga koefisien E<sub>13</sub> adalah 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung komutator dua matriks satuan menggunakan aturan perkalian E<sub>ij</sub>E<sub>kl</sub> = δ<sub>jk</sub>E<sub>il</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan aturan perkalian matriks satuan; • memperoleh rumus komutator; • memeriksa indeks yang menentukan apakah hasil kali nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>E<sub>ij</sub> ialah matriks yang entri (i,j)-nya 1 dan entri lainnya 0. Simbol δ<sub>jk</sub> adalah delta Kronecker. Dari aturan perkaliannya diperoleh [E<sub>ij</sub>, E<sub>kl</sub>] = δ<sub>jk</sub>E<sub>il</sub> − δ<sub>li</sub>E<sub>kj</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung E<sub>ij</sub>E<sub>kl</sub> dengan memeriksa apakah j = k. Langkah 2: Hitung E<sub>kl</sub>E<sub>ij</sub> dengan memeriksa apakah l = i. Langkah 3: Kurangkan hasil kedua dari hasil pertama; untuk [E<sub>12</sub>, E<sub>23</sub>], hasilnya E<sub>13</sub> − 0 = E<sub>13</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: [E<sub>12</sub>, E<sub>21</sub>] = E<sub>11</sub> − E<sub>22</sub>, sebab kedua hasil kali memenuhi syarat indeks yang sesuai. Latihan: Hitung [E<sub>23</sub>, E<sub>12</sub>]. (Kunci: 0 − E<sub>13</sub> = −E<sub>13</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menggunakan matriks persegi berukuran cukup besar agar semua indeks yang muncul sah. Rumus berlaku atas medan apa pun. Identitas Jacobi untuk komutator matriks mengikuti dari asosiativitas perkalian matriks.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-02A, definisi komutator; B30-02B, identitas Jacobi; Pemakai: B30-02D, B30-02E; Orientasi: Gunakan rumus komutator matriks untuk memeriksa sifat jejak dan membandingkan braket dengan perkalian asosiatif; Catatan: ID B30-02C; periksa kedua kondisi indeks sebelum mengurangkan hasil kali; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2).</p>

</details>
<details>
<summary><h3>D. Jejak komutator</h3></summary>
<p><strong>Catatan:</strong> ID B30-02D; Untuk matriks persegi X dan Y, jejak komutator bernilai nol: tr([X,Y]) = tr(XY) − tr(YX) = 0. Pada [2E<sub>12</sub>, 3E<sub>21</sub>], kedua hasil kali menyumbang jejak 6, sehingga selisihnya 2 × 3 − 3 × 2 = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa jejak komutator dua matriks persegi bernilai nol dan menghitung contoh dengan matriks satuan.</p>
<h4>Poin bahasan</h4>
<p>• Menulis tr(XY) sebagai jumlah entri; • menukar indeks penjumlahan; • menyimpulkan tr([X,Y]) = 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jejak matriks X didefinisikan sebagai tr(X) = Σ<sub>i</sub>X<sub>ii</sub>. Untuk X dan Y berukuran sama, tr(XY) = Σ<sub>i,j</sub>X<sub>ij</sub>Y<sub>ji</sub>. Menukar nama indeks i dan j menunjukkan bahwa tr(XY) = tr(YX).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis tr(XY) = Σ<sub>i,j</sub>X<sub>ij</sub>Y<sub>ji</sub>. Langkah 2: Tulis tr(YX) = Σ<sub>i,j</sub>Y<sub>ij</sub>X<sub>ji</sub>, lalu tukar indeks i dan j. Langkah 3: Gunakan kesamaan kedua jumlah untuk memperoleh tr([X,Y]) = tr(XY) − tr(YX) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk X = 2E<sub>12</sub> dan Y = 3E<sub>21</sub>, XY = 6E<sub>11</sub> dan YX = 6E<sub>22</sub>. Maka tr([X,Y]) = 6 − 6 = 0. Latihan: Hitung jejak [E<sub>12</sub>, E<sub>23</sub>]. (Kunci: [E<sub>12</sub>, E<sub>23</sub>] = E<sub>13</sub>, sehingga jejaknya 0.)</p>
<h4>Batas Cakupan</h4>
<p>Matriks X dan Y harus persegi berukuran sama agar kedua hasil kali dan jejaknya terdefinisi. Himpunan matriks berjejak nol tertutup terhadap komutator, tetapi pada umumnya tidak tertutup terhadap perkalian matriks biasa.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-02A, definisi komutator; B30-02C, perkalian matriks satuan; Pemakai: B30-13A; Orientasi: Gunakan sifat jejak untuk menguji komutator dan membedakan penutupan terhadap braket dari penutupan terhadap perkalian biasa; Catatan: ID B30-02D; pembatalan jejak berasal dari kesamaan tr(XY) dan tr(YX); Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2).</p>

</details>
<details>
<summary><h3>E. Braket tidak asosiatif</h3></summary>
<p><strong>Catatan:</strong> ID B30-02E; Braket Lie tidak harus asosiatif. Pada aljabar Lie sl<sub>2</sub>(ℚ) dengan [h,e] = 2e, [e,f] = h, dan [h,h] = 0, diperoleh [[h,e],f] = 2h, sedangkan [h,[e,f]] = 0. Selisihnya 2h, bukan nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan dua braket bersarang dan menggunakan hasilnya untuk menunjukkan bahwa braket Lie tidak wajib asosiatif.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung braket bersarang pada sl<sub>2</sub>; • membandingkan urutan pengelompokan; • membedakan identitas Jacobi dari asosiativitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Lie sl<sub>2</sub>(ℚ) memiliki basis e, f, h dengan relasi [h,e] = 2e, [h,f] = −2f, dan [e,f] = h. Asosiativitas braket akan menuntut [[x,y],z] = [x,[y,z]] untuk semua x,y,z, tetapi identitas tersebut bukan aksioma aljabar Lie.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan relasi basis untuk menghitung [h,e] dan [e,f]. Langkah 2: Substitusikan hasilnya secara terpisah ke [[h,e],f] dan [h,[e,f]]. Langkah 3: Kurangkan kedua hasil; pada sl<sub>2</sub>(ℚ), koefisien h pada selisihnya ialah 2 × 1 − 0 = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: [[h,e],f] = [2e,f] = 2h, sedangkan [h,[e,f]] = [h,h] = 0. Karena h ≠ 0, kedua pengelompokan tidak sama. Latihan: Hitung [[h,f],e] dan [h,[f,e]] pada sl<sub>2</sub>(ℚ). (Kunci: [[h,f],e] = [−2f,e] = 2h; [h,[f,e]] = [h,−h] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini berada di atas ℚ, sehingga 2 tidak nol dan h ≠ 0. Hasilnya menunjukkan bahwa braket tidak asosiatif secara umum, bukan bahwa setiap aljabar Lie gagal memenuhi kesamaan tersebut untuk setiap pilihan unsur.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-02A, definisi komutator; B30-02C, komutator matriks; Pemakai: B30-03A; Orientasi: Bedakan sifat-sifat braket Lie dari asosiativitas perkalian yang menghasilkan komutator; Catatan: ID B30-02E; uji asosiativitas dengan menghitung kedua pengelompokan secara terpisah; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2).</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Subaljabar dan subaljabar terbangkit</h2></summary>
<p><strong>Catatan:</strong> Rentang linear belum tentu tertutup terhadap braket. Subruang S dari aljabar Lie L merupakan subaljabar jika [S, S] ⊆ S. Subaljabar yang dibangkitkan oleh suatu himpunan adalah irisan semua subaljabar yang memuat himpunan tersebut. Subaljabar tidak otomatis merupakan ideal.</p>

<details>
<summary><h3>A. Uji ketertutupan pada basis</h3></summary>
<p><strong>Catatan:</strong> ID B30-03A; periksa setiap braket pasangan vektor basis, lalu pastikan hasilnya berada dalam rentang yang diuji. Dalam aljabar Borel berdimensi dua dengan [h, e] = e, braket tersebut berada dalam rentang h dan e dengan koefisien e sebesar 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah rentang suatu basis tertutup terhadap braket dan menentukan koefisien hasil braket pada contoh aljabar Borel berdimensi dua.</p>
<h4>Poin bahasan</h4>
<p>• Bilinearitas braket; • pemeriksaan pasangan basis; • keanggotaan hasil braket dalam rentang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subaljabar Lie adalah subruang linear yang tertutup terhadap braket. Untuk S = rentang(s<sub>1</sub>, …, s<sub>r</sub>), cukup memeriksa [s<sub>i</sub>, s<sub>j</sub>] untuk setiap pasangan basis. Braket harus memenuhi sifat bergantian dan identitas Jacobi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan semua pasangan basis tak berulang dan hitung braketnya memakai relasi aljabar yang diberikan. Langkah 2: Nyatakan setiap hasil sebagai kombinasi linear basis S; jika ada hasil yang tak dapat dinyatakan demikian, S bukan subaljabar. Langkah 3: Untuk [h, e] = e, baca langsung koefisien e, yaitu 1, lalu pastikan h dan e memang berada dalam S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil S = rentang(h, e) dengan [h, e] = e, [h, h] = [e, e] = 0. Semua braket pasangan basis berada dalam S, sehingga S subaljabar; koefisien e pada [h, e] adalah 1. Latihan: Untuk S = rentang(h, e) dan [h, e] = 2e, tentukan koefisien e dan apakah S tertutup. (Kunci: koefisien 2; ya, karena 2e ∈ S.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan berlaku untuk subruang berdimensi hingga dengan braket Lie yang telah memenuhi aksioma. Ketertutupan internal tidak membuktikan bahwa S merupakan ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi subruang dan braket Lie; Pemakai: B30-03B, B30-03C, B30-03D, B30-03E; Orientasi: gunakan uji basis sebelum mengiriskan subaljabar atau membangkitkan subaljabar; Catatan: ID B30-03A; subaljabar harus tertutup terhadap braket internal, tetapi belum tentu ideal; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1–§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>B. Irisan subaljabar</h3></summary>
<p><strong>Catatan:</strong> ID B30-03B; irisan subaljabar dalam aljabar Lie yang sama juga merupakan subaljabar. Pada sl<sub>2</sub>(ℚ), irisan rentang(h, e) dan rentang(h, f) adalah rentang(h), sehingga dimensinya 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan irisan dua subaljabar melalui persamaan koordinat dan memeriksa ketertutupan irisan terhadap braket.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan vektor yang berada di kedua subaljabar; • menghitung dimensi irisan; • membuktikan ketertutupan braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subaljabar S dan T dari L, irisan S ∩ T memuat vektor yang berada sekaligus di S dan T. Jika x, y ∈ S ∩ T, maka [x, y] ∈ S dan [x, y] ∈ T, sehingga [x, y] ∈ S ∩ T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan vektor umum S dan T dalam basis L yang sama. Langkah 2: Samakan koordinat kedua bentuk untuk memperoleh persamaan irisan, lalu hitung banyaknya parameter bebas. Langkah 3: Verifikasi bahwa braket dua vektor dalam irisan tetap berada di S dan T; simpulkan bahwa irisan merupakan subaljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan basis h, e, f untuk sl<sub>2</sub>(ℚ). Vektor dalam rentang(h, e) berbentuk ah + be, sedangkan vektor dalam rentang(h, f) berbentuk ch + df. Kesamaan memaksa b = d = 0 dan a = c, sehingga irisan = rentang(h), berdimensi 1. Latihan: Di ruang dengan basis u, v, w, tentukan irisan rentang(u, v) dan rentang(v, w). (Kunci: rentang(v), berdimensi 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kedua subaljabar harus berada dalam aljabar Lie yang sama. Rumus dimensi dimensi S ∩ T = dimensi S + dimensi T − dimensi(S + T) dapat digunakan untuk ruang berdimensi hingga.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-03A; Pemakai: B30-03C; Orientasi: irisan memberi cara membentuk subaljabar dari subaljabar yang sudah diketahui; Catatan: ID B30-03B; unsur irisan harus memenuhi syarat keanggotaan pada kedua subaljabar; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1–§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>C. Pembangkitan dengan kata braket</h3></summary>
<p><strong>Catatan:</strong> ID B30-03C; untuk membangkitkan subaljabar, mulai dari rentang generator lalu tambahkan braket yang belum berada di dalamnya. Dalam sl<sub>2</sub>(ℚ), generator e dan f menghasilkan h melalui [e, f] = h.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun subaljabar terkecil yang memuat generator dengan menambahkan hasil braket secara bertahap.</p>
<h4>Poin bahasan</h4>
<p>• Memulai dari rentang generator; • menambahkan braket secara berulang; • mengenali tahap ketika rentang sudah stabil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ⊆ L, subaljabar yang dibangkitkan A adalah irisan semua subaljabar yang memuat A. Secara bertahap, tetapkan S<sub>0</sub> = rentang(A) dan S<sub>n+1</sub> = S<sub>n</sub> + [S<sub>n</sub>, S<sub>n</sub>], dengan [S<sub>n</sub>, S<sub>n</sub>] berarti rentang semua braket unsur S<sub>n</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk S<sub>0</sub> dari rentang generator dan pilih basisnya. Langkah 2: Hitung braket setiap pasangan basis, lalu tambahkan hasil yang bebas linear dari basis sebelumnya untuk memperoleh S<sub>1</sub> dan tahap berikutnya. Langkah 3: Hentikan ketika S<sub>n+1</sub> = S<sub>n</sub>; ruang stabil itu tertutup terhadap braket dan merupakan subaljabar terbangkit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sl<sub>2</sub>(ℚ), mulai dari e dan f. Braket [e, f] = h menambah satu arah bebas, sehingga rentang(e, f, h) berdimensi 3 dan sama dengan sl<sub>2</sub>(ℚ). Latihan: Dalam aljabar Heisenberg dengan basis x, y, z dan [x, y] = z, berapa dimensi subaljabar yang dibangkitkan x dan y? (Kunci: 3, karena subaljabarnya rentang(x, y, z).)</p>
<h4>Batas Cakupan</h4>
<p>Setiap tahap menggunakan rentang hasil braket, bukan hanya daftar braket mentah. Dalam aljabar berdimensi hingga, proses meningkat ini akhirnya stabil.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-03A, B30-03B; Pemakai: B30-03D; Orientasi: pembangkitan menunjukkan bagaimana braket dapat menambahkan arah di luar rentang awal; Catatan: ID B30-03C; subaljabar terbangkit merupakan subaljabar terkecil yang memuat generator; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1–§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>D. Jumlah subaljabar dapat gagal tertutup</h3></summary>
<p><strong>Catatan:</strong> ID B30-03D; jumlah dua subaljabar belum tentu subaljabar karena braket silang dapat berada di luar jumlah itu. Dalam sl<sub>2</sub>(ℚ), ambil S = ℚe dan T = ℚf. Braket [e, f] = h tidak berada dalam S + T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa jumlah dua subaljabar dapat gagal tertutup dengan menghitung braket silang dan menguji keanggotaannya.</p>
<h4>Poin bahasan</h4>
<p>• Memeriksa braket antara unsur dua subaljabar; • menguji keanggotaan dalam jumlah; • memberikan contoh penyangkal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah S + T = {s + t : s ∈ S, t ∈ T} adalah subruang. Agar menjadi subaljabar, jumlah itu juga harus tertutup terhadap braket. Braket silang [S, T] tidak otomatis berada dalam S + T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan S dan T masing-masing tertutup terhadap braket internal. Langkah 2: Hitung [s, t] untuk unsur basis s dari S dan t dari T. Langkah 3: Uji apakah hasilnya merupakan kombinasi linear basis S + T; jika tidak, jumlah tersebut bukan subaljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di sl<sub>2</sub>(ℚ), S = ℚe dan T = ℚf adalah subaljabar satu dimensi karena [e, e] = [f, f] = 0. Namun, S + T = rentang(e, f), sedangkan [e, f] = h dan h bebas linear dari e, f. Jadi S + T bukan subaljabar. Latihan: Di aljabar Heisenberg dengan [x, y] = z, apakah jumlah ℚx dan ℚy merupakan subaljabar? (Kunci: tidak; [x, y] = z tidak berada dalam rentang(x, y).)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menunjukkan kegagalan yang mungkin terjadi, bukan bahwa setiap jumlah subaljabar gagal. Jika braket silang berada dalam S + T, jumlah tersebut tertutup.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-03A, B30-03C; Pemakai: B30-03E; Orientasi: gunakan braket silang untuk membedakan jumlah sebagai subruang dari jumlah sebagai subaljabar; Catatan: ID B30-03D; dalam contoh sl<sub>2</sub>(ℚ), koefisien h pada [e, f] adalah 1 dan h berada di luar S + T; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1–§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>E. Subaljabar bukan ideal</h3></summary>
<p><strong>Catatan:</strong> ID B30-03E; ideal harus memenuhi [L, I] ⊆ I, sedangkan subaljabar hanya mensyaratkan [I, I] ⊆ I. Dalam sl<sub>2</sub>(ℚ), ℚh merupakan subaljabar, tetapi bukan ideal karena [e, h] = −2e tidak berada di ℚh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan syarat subaljabar dan ideal serta menggunakan braket dengan unsur di luar subaljabar sebagai uji kegagalan menjadi ideal.</p>
<h4>Poin bahasan</h4>
<p>• Menguji braket internal; • memeriksa braket dengan unsur aljabar Lie di luar subruang; • memberi saksi bahwa syarat ideal gagal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang I dari L merupakan ideal jika [x, y] ∈ I untuk setiap x ∈ L dan y ∈ I. Syarat ini lebih kuat daripada syarat subaljabar, yang hanya menguji x, y ∈ I. Notasi ℚh berarti rentang h atas medan ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa apakah braket pasangan unsur basis subruang tetap berada di dalamnya; jika ya, subruang itu subaljabar. Langkah 2: Pilih unsur basis L di luar subruang dan hitung braketnya dengan basis subruang. Langkah 3: Jika satu hasil braket berada di luar subruang, hasil itu menjadi saksi bahwa subruang bukan ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di sl<sub>2</sub>(ℚ), S = ℚh tertutup secara internal karena [h, h] = 0. Namun, [e, h] = −2e dan e ∉ S. Koefisien e adalah −2, sehingga S bukan ideal. Latihan: Dalam aljabar Heisenberg dengan basis x, y, z dan [x, y] = z, apakah ℚx merupakan ideal? (Kunci: bukan; [y, x] = −z dan z ∉ ℚx.)</p>
<h4>Batas Cakupan</h4>
<p>Satu braket yang keluar dari subruang cukup untuk membuktikan bahwa subruang bukan ideal. Untuk membuktikan bahwa suatu subruang adalah ideal, semua braket [L, I] harus berada di dalam I.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-03A; Pemakai: B30-06E; Orientasi: periksa syarat ideal setelah memastikan ketertutupan subaljabar; Catatan: ID B30-03E; ketertutupan internal saja tidak menjamin ketertutupan terhadap tindakan unsur aljabar Lie dari luar; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.1–§1.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Ideal dan operasi ideal</h2></summary>
<p><strong>Catatan:</strong> Ideal I pada aljabar Lie L adalah subruang yang memenuhi [L,I] ⊆ I. Syarat ini harus diperiksa terhadap seluruh unsur L. Pusat Z(L) terdiri atas unsur yang berbraket nol dengan setiap unsur L. Semua rentang dan jumlah dalam bab ini diambil atas medan k.</p>

<details>
<summary><h3>A. Kernel sebagai ideal pendahuluan</h3></summary>
<p><strong>Catatan:</strong> ID B30-04A; Kernel homomorfisme Lie merupakan ideal karena peta mempertahankan braket. Untuk aljabar Borel berdimensi dua dengan basis h,e dan [h,e]=e, peta φ:h↦1, e↦0 ke aljabar Lie berdimensi satu memiliki kernel ke. Dimensi kernel adalah 2 − 1 = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa kernel homomorfisme Lie adalah ideal dan menghitung dimensinya pada contoh berdimensi hingga.</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan sifat pemertahanan braket; • memeriksa syarat ideal terhadap seluruh L; • menggunakan teorema dimensi kernel dan citra.</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme Lie φ:L → M memenuhi φ([x,y])=[φ(x),φ(y)]. Kernel φ adalah {x ∈ L : φ(x)=0}. Ideal I memenuhi [L,I] ⊆ I. Untuk x ∈ L dan i ∈ ker φ, φ([x,i])=[φ(x),0]=0, sehingga [x,i] ∈ ker φ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan citra φ dari nilai φ pada suatu basis L. Langkah 2: Selesaikan φ(x)=0 untuk menyatakan kernel sebagai subruang. Langkah 3: Periksa [x,i] untuk x pada pembangkit L dan i pada pembangkit kernel, atau gunakan identitas φ([x,i])=0 untuk membuktikan syarat ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil L dengan basis h,e, [h,e]=e, dan M berdimensi satu dengan braket nol. Tetapkan φ(h)=1 dan φ(e)=0. Karena φ([h,e])=φ(e)=0=[1,0], φ adalah homomorfisme. Kernel φ=ke, berdimensi 1, dan [h,e]=e ∈ ke. Latihan: Untuk pemetaan nol ψ:L → M, tentukan kernel dan dimensinya jika dim L=3. (Kunci: ker ψ=L dan dimensinya 3.)</p>
<h4>Batas Cakupan</h4>
<p>Medan k dan aljabar Lie berdimensi hingga. Braket diasumsikan memenuhi sifat antisimetris dan identitas Jacobi. Pemeriksaan pada pembangkit sah karena braket bilinear.</p>
<h4>Keterkaitan</h4>
<p>Alat: Sifat pemertahanan braket oleh homomorfisme; Pemakai: B30-04B, B30-04C, B30-04D, B30-04E; Orientasi: Menjadi dasar pemeriksaan ideal dan operasi subruang; Catatan: ID B30-04A; gunakan seluruh pembangkit aljabar saat menguji syarat ideal; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1).</p>
</details>

<details>
<summary><h3>B. Jumlah dan irisan ideal</h3></summary>
<p><strong>Catatan:</strong> ID B30-04B; Jika I dan J ideal dalam L, maka I+J dan I ∩ J juga ideal. Untuk jumlah subruang berdimensi hingga, dim(I+J)=dim I+dim J−dim(I∩J). Rumus ini menghitung dimensi jumlah, bukan dimensi gabungan sebagai himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan ketertutupan jumlah dan irisan ideal serta menggunakan rumus dimensi jumlah subruang.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan [x,i+j] dengan bilinearitas; • membuktikan syarat ideal untuk irisan; • membedakan jumlah ideal dari jumlah subaljabar umum.</p>
<h4>Definisi &amp; notasi</h4>
<p>I+J={i+j : i ∈ I, j ∈ J}; I∩J memuat unsur yang berada di kedua ideal. Untuk x ∈ L, i ∈ I, dan j ∈ J, [x,i+j]=[x,i]+[x,j]. Untuk u ∈ I∩J, [x,u] berada di I dan J, sehingga berada di irisan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan unsur jumlah sebagai i+j dan gunakan bilinearitas braket. Langkah 2: Terapkan [L,I] ⊆ I dan [L,J] ⊆ J untuk memperoleh [L,I+J] ⊆ I+J. Langkah 3: Untuk irisan, gunakan keanggotaan u di I dan J; untuk dimensi jumlah, kurangi dimensi irisan dari jumlah dimensi kedua subruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam aljabar Borel dengan basis h,e dan [h,e]=e, ambil I=ke dan J=L. Keduanya ideal, I∩J=I, sehingga dim(I+J)=1+2−1=2. Latihan: Di ruang vektor berdimensi empat, dua ideal I dan J masing-masing berdimensi 2 dan memiliki irisan berdimensi 0. Hitung dimensi I+J. (Kunci: 2+2−0=4.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus dimensi berlaku untuk subruang berdimensi hingga. Kesimpulan ketertutupan menggunakan asumsi bahwa I dan J merupakan ideal dari aljabar Lie yang sama.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi ideal dan bilinearitas braket dari B30-04A; Pemakai: B30-04C dan pembahasan hasil bagi; Orientasi: Menggabungkan dan membandingkan ideal dalam satu aljabar; Catatan: ID B30-04B; jangan menyimpulkan jumlah dua subaljabar umum tertutup terhadap braket tanpa bukti; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1).</p>
</details>

<details>
<summary><h3>C. Aljabar turunan sebagai ideal</h3></summary>
<p><strong>Catatan:</strong> ID B30-04C; Aljabar turunan [L,L] adalah rentang semua braket [x,y] dengan x,y ∈ L. Identitas Jacobi memastikan [L,[L,L]] ⊆ [L,L], sehingga [L,L] merupakan ideal. Pada aljabar Borel dengan [h,e]=e, aljabar turunannya adalah ke dan berdimensi satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan aljabar turunan dan membuktikan bahwa aljabar tersebut ideal menggunakan identitas Jacobi.</p>
<h4>Poin bahasan</h4>
<p>• Mendefinisikan [L,L] sebagai rentang braket; • menerapkan Jacobi pada [x,[y,z]]; • menghitung dimensi citra peta braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>[L,L]=span{[x,y] : x,y ∈ L}. Identitas Jacobi memberikan [x,[y,z]]=[[x,y],z]+[y,[x,z]], dengan setiap suku di ruas kanan merupakan braket unsur L. Karena itu, setiap [x,[y,z]] berada di [L,L].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung braket pasangan unsur suatu basis L; braket pasangan lain ditentukan oleh bilinearitas dan antisimetrisitas. Langkah 2: Ambil rentang semua hasil braket untuk memperoleh [L,L]. Langkah 3: Gunakan identitas Jacobi untuk menunjukkan bahwa braket unsur L dengan pembangkit [L,L] tetap berada di [L,L].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk L dengan basis h,e dan [h,e]=e, satu-satunya braket basis tak nol hingga tanda adalah e. Maka [L,L]=ke dan dimensinya 1. Latihan: Jika L abelian dan berdimensi 3, tentukan [L,L]. (Kunci: [L,L]={0}, berdimensi 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan aljabar Lie dan identitas Jacobi. Tidak dibahas deret turunan berulang maupun klasifikasi aljabar terpecahkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: Identitas Jacobi dan definisi ideal; Pemakai: Pembahasan aljabar terpecahkan dan struktur hasil bagi; Orientasi: Menghasilkan ideal kanonis dari semua braket dalam L; Catatan: ID B30-04C; hitung rentang braket setelah memeriksa pasangan basis; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1).</p>
</details>

<details>
<summary><h3>D. Pusat sebagai ideal</h3></summary>
<p><strong>Catatan:</strong> ID B30-04D; Pusat Z(L)={z ∈ L : [x,z]=0 untuk setiap x ∈ L} merupakan ideal. Untuk jumlah langsung L = ℚu ⊕ 𝔟<sub>2</sub> dengan [u,a]=[u,b]=0 dan [a,b]=b, unsur yang berkomutasi dengan seluruh pembangkit adalah kelipatan u, sehingga Z(L)=ℚu dan dimensinya 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan pusat dengan menyelesaikan sistem persamaan braket terhadap pembangkit aljabar serta membuktikan sifat idealnya.</p>
<h4>Poin bahasan</h4>
<p>• Menguji [x,z]=0 pada pembangkit; • membuktikan pusat adalah ideal; • membedakan pusat dari pemusat suatu himpunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Z(L) adalah himpunan unsur yang braketnya nol dengan semua unsur L. Jika u ∈ L dan z ∈ Z(L), maka [u,z]=0 ∈ Z(L), sehingga [L,Z(L)]={0} ⊆ Z(L) dan Z(L) pasti merupakan ideal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis unsur umum v berdasarkan basis L. Langkah 2: Bentuk persamaan [w,v]=0 untuk setiap pembangkit w di L, lalu selesaikan sistem linearnya. Langkah 3: Nyatakan himpunan solusi sebagai subruang, tentukan dimensinya, dan verifikasi bahwa persamaan berlaku untuk seluruh L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada L = ℚu ⊕ 𝔟<sub>2</sub> dengan basis {u,a,b}, [u,a]=[u,b]=0, dan [a,b]=b, tulis v = pu+qa+rb. Syarat [a,v]=rb=0 memberi r=0 dan [b,v]=−qb=0 memberi q=0, sedangkan [u,v]=0 selalu terpenuhi sehingga p bebas. Maka Z(L)=ℚu berdimensi 1. Latihan: Tentukan pusat dari sl<sub>2</sub>(ℚ) ⊕ ℚz dengan [z, x]=0 untuk semua x ∈ sl<sub>2</sub>(ℚ), diketahui Z(sl<sub>2</sub>(ℚ))={0}. (Kunci: Z(sl<sub>2</sub>(ℚ) ⊕ ℚz) = ℚz, berdimensi 1.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada aljabar Lie abstrak berdimensi hingga di atas ℚ sebelum masuk ke perhitungan matriks di Bab 7. Pemusat suatu unsur tunggal tidak selalu merupakan ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: Sistem persamaan linear braket pada basis; Pemakai: B30-07C, B30-07D, dan pembahasan pemusat; Orientasi: Menentukan unsur yang berkomutasi dengan seluruh aljabar; Catatan: ID B30-04D; uji komutasi harus mencakup seluruh pembangkit basis, bukan hanya satu unsur; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1).</p>
</details>

<details>
<summary><h3>E. Pemusat subaljabar</h3></summary>
<p><strong>Catatan:</strong> ID B30-04E; Untuk S ⊆ L, pemusat C<sub>L</sub>(S)={x ∈ L : [x,s]=0 untuk setiap s ∈ S}. Jika S subaljabar, identitas Jacobi menunjukkan pemusatnya tertutup terhadap braket, sehingga merupakan subaljabar. Pemusat tidak selalu ideal di L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung pemusat dengan menyelesaikan persamaan komutator dan membedakan subaljabar dari ideal.</p>
<h4>Poin bahasan</h4>
<p>• Menyatakan syarat komutasi untuk setiap unsur S; • menggunakan Jacobi untuk ketertutupan; • menguji syarat ideal secara terpisah.</p>
<h4>Definisi &amp; notasi</h4>
<p>C<sub>L</sub>(S)={x ∈ L : [x,s]=0 untuk semua s ∈ S}. Untuk S suatu subaljabar dan u,v ∈ C<sub>L</sub>(S), Jacobi memberi [[u,v],s]=[u,[v,s]]−[v,[u,s]]=0. Jadi [u,v] ∈ C<sub>L</sub>(S). Ketertutupan ini sendiri tidak membuktikan [L,C<sub>L</sub>(S)] ⊆ C<sub>L</sub>(S).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih pembangkit S dan tulis unsur umum x ∈ L. Langkah 2: Selesaikan sistem [x,s]=0 untuk setiap pembangkit s, lalu nyatakan solusi sebagai pemusat. Langkah 3: Uji apakah pemusat merupakan ideal dengan memeriksa [y,x] untuk pembangkit y ∈ L dan x pada basis pemusat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sl<sub>2</sub>(ℚ) dengan basis e,f,h dan [h,e]=2e, [h,f]=−2f, [e,f]=h, pemusat h terdiri atas x=ae+bf+ch yang memenuhi [x,h]=−2ae+2bf=0. Maka a=b=0 dan C<sub>L</sub>({h})=ℚh. Namun [e,h]=−2e ∉ ℚh, sehingga pemusat ini bukan ideal. Latihan: Di aljabar abelian berdimensi 2, tentukan pemusat himpunan kosong. (Kunci: Seluruh aljabar, berdimensi 2.)</p>
<h4>Batas Cakupan</h4>
<p>Ketertutupan pemusat sebagai subaljabar dinyatakan untuk S yang merupakan subaljabar. Tidak diasumsikan bahwa pemusat setiap subaljabar adalah ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: Persamaan komutator dan identitas Jacobi; Pemakai: Kajian subaljabar, pusat, dan tindakan dalam; Orientasi: Memusatkan perhatian pada unsur yang komutatif terhadap S; Catatan: ID B30-04E; bedakan ketertutupan terhadap braket dari syarat ideal terhadap seluruh L; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1).</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Homomorfisme dan isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Homomorfisme Lie adalah peta linear yang mempertahankan braket, bukan sekadar dimensi. Dalam bab ini, φ:L→M memenuhi φ([x,y])=[φ(x),φ(y]); kernel dan citra dipahami sebagai subruang linear. Identitas dan komposisi peta mengikuti definisi tersebut.</p>

<details>
<summary><h3>A. Uji homomorfisme pada basis</h3></summary>
<p><strong>Catatan:</strong> Setelah linearitas dan citra pembangkit ditetapkan, bandingkan kedua sisi identitas homomorfisme. Misalnya, untuk aljabar Borel 𝔟<sub>2</sub> dengan [h,e]=e dan peta φ(h)=E<sub>11</sub>, φ(e)=E<sub>12</sub> ke gl<sub>2</sub>(ℚ), kedua sisi φ([h,e])=[φ(h),φ(e)] bernilai E<sub>12</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah peta linear yang diberikan pada pembangkit mempertahankan braket, lalu memperluas pemeriksaan itu ke semua pasangan unsur.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan φ([e<sub>i</sub>,e<sub>j</sub>]) dengan [φ(e<sub>i</sub>),φ(e<sub>j</sub>)]. • Menggunakan bilinearitas untuk memperluas hasil dari basis. • Mengenali ketidakcocokan kedua sisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme Lie ialah peta linear φ:L→M dengan φ([x,y])=[φ(x),φ(y)] untuk semua x,y∈L. Pemeriksaan pada semua pasangan unsur basis cukup jika linearitas dan bilinearitas berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan braket setiap pasangan unsur basis domain. Langkah 2: Hitung citra braket dan braket kedua citra secara terpisah. Langkah 3: Terima peta sebagai homomorfisme jika kedua hasil sama untuk setiap pasangan basis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil 𝔟<sub>2</sub> = ℚh ⊕ ℚe dengan [h,e]=e serta peta linear φ:𝔟<sub>2</sub>→gl<sub>2</sub>(ℚ) yang memenuhi φ(h)=E<sub>11</sub> dan φ(e)=E<sub>12</sub>. Diperoleh φ([h,e])=φ(e)=E<sub>12</sub>, sedangkan [φ(h),φ(e)]=[E<sub>11</sub>,E<sub>12</sub>]=E<sub>11</sub>E<sub>12</sub>−E<sub>12</sub>E<sub>11</sub>=E<sub>12</sub>. Karena [h,h]=[e,e]=0 juga dipertahankan, φ homomorfisme. Latihan: Untuk domain yang sama dengan ψ(h)=E<sub>11</sub> dan ψ(e)=E<sub>21</sub> ke gl<sub>2</sub>(ℚ), apakah ψ homomorfisme? (Kunci: Tidak, sebab ψ([h,e])=E<sub>21</sub>, sedangkan [ψ(h),ψ(e)]=[E<sub>11</sub>,E<sub>21</sub>]=−E<sub>21</sub>≠E<sub>21</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai aljabar Borel berdimensi dua atas ℚ dan kodomain tak abelian gl<sub>2</sub>(ℚ). Pemeriksaan basis mensyaratkan peta linear; pemeriksaan itu sendiri tidak membuktikan linearitas.</p>
<h4>Keterkaitan</h4>
<p>Alat: Bilinearitas braket dan linearitas peta; Pemakai: B30-05B, B30-05C, B30-05D, B30-05E; Orientasi: Meneruskan pengujian homomorfisme ke citra, kernel, dan perubahan basis; Catatan: ID B30-05A; pemeriksaan pada basis berlaku setelah linearitas dipastikan. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>

</details>
<details>
<summary><h3>B. Citra sebagai subaljabar</h3></summary>
<p><strong>Catatan:</strong> Jika φ:L→M homomorfisme, citranya tertutup terhadap braket: [φ(x),φ(y)]=φ([x,y]). Karena itu, citra merupakan subaljabar M. Untuk aljabar H dengan [x,y]=z dan kodomain ℚ² berbraket nol, peta φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 mempunyai citra ℚ² dan kernel ℚz.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa citra homomorfisme Lie tertutup terhadap braket serta menentukan citra dan kernel pada contoh berdimensi hingga.</p>
<h4>Poin bahasan</h4>
<p>• Mengambil dua unsur citra dan menuliskannya sebagai φ(x), φ(y). • Menggunakan sifat homomorfisme untuk memperoleh braketnya sebagai citra. • Menentukan rentang citra dari gambar pembangkit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Citra φ adalah Imφ={φ(x):x∈L}. Subaljabar ialah subruang yang tertutup terhadap braket. Kernel φ adalah kerφ={x∈L:φ(x)=0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan citra setiap unsur basis domain. Langkah 2: Hitung braket dua unsur citra dengan memakai identitas homomorfisme. Langkah 3: Nyatakan citra sebagai rentang gambar basis dan cari unsur domain yang dipetakan ke nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada H dengan basis x,y,z dan [x,y]=z, tetapkan φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 ke ℚ² berbraket nol. Karena φ([x,y])=0=[φ(x),φ(y)], peta ini homomorfisme. Citra ialah ℚ² dan kernel ialah ℚz. Latihan: Untuk peta yang sama, tentukan φ(2x−y+3z). (Kunci: (2,−1).)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan aljabar H berdimensi tiga dengan satu braket dasar tak nol dan kodomain abelian. Citra homomorfisme tertutup terhadap braket, tetapi belum tentu sama dengan seluruh kodomain.</p>
<h4>Keterkaitan</h4>
<p>Alat: Uji homomorfisme pada basis, B30-05A; Pemakai: B30-05C; Orientasi: Menggunakan citra dan kernel untuk menguji injektivitas serta surjektivitas; Catatan: ID B30-05B; keterutupan citra mengikuti langsung dari sifat homomorfisme. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>

</details>
<details>
<summary><h3>C. Injektif dan surjektif</h3></summary>
<p><strong>Catatan:</strong> Untuk homomorfisme Lie, injektivitas setara dengan kernel nol. Surjektivitas berarti citra sama dengan kodomain. Kedua sifat ini berbeda: peta dapat surjektif tanpa injektif, atau injektif tanpa surjektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji injektivitas dan surjektivitas dengan menghitung kernel dan citra, serta membedakan homomorfisme dari isomorfisme.</p>
<h4>Poin bahasan</h4>
<p>• Kernel nol setara dengan injektivitas. • Citra sama dengan kodomain setara dengan surjektivitas. • Isomorfisme ialah homomorfisme bijektif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk φ:L→M, kerφ={x∈L:φ(x)=0} dan Imφ={φ(x):x∈L}. Peta injektif jika kerφ={0}; peta surjektif jika Imφ=M. Dalam dimensi hingga, teorema rank-nullity memberi dimensi L=dim kerφ+dim Imφ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Selesaikan persamaan φ(x)=0 untuk menentukan kernel. Langkah 2: Tentukan rentang gambar basis untuk memperoleh citra. Langkah 3: Uji apakah kernel nol dan apakah citra sama dengan kodomain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Peta φ:ℚ²→ℚ berbraket nol, φ(a,b)=a+b, mempunyai kernel ℚ(1,−1) berdimensi satu dan citra ℚ. Jadi φ surjektif, tetapi tidak injektif dan bukan isomorfisme. Latihan: Untuk ψ:ℚ²→ℚ, ψ(a,b)=a, tentukan kernel dan apakah ψ surjektif. (Kunci: kerψ=ℚ(0,1); ψ surjektif, tidak injektif.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai ruang berdimensi hingga atas ℚ dengan braket nol. Perhitungan dimensi menggunakan teorema rank-nullity untuk peta linear.</p>
<h4>Keterkaitan</h4>
<p>Alat: Kernel dan citra, B30-05A dan B30-05B; Pemakai: B30-05D; Orientasi: Menyiapkan pembuktian bahwa invers peta bijektif mempertahankan braket; Catatan: ID B30-05C; injektivitas ditentukan oleh kernel, bukan oleh surjektivitas. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>

</details>
<details>
<summary><h3>D. Invers mempertahankan braket</h3></summary>
<p><strong>Catatan:</strong> Jika φ:L→M adalah homomorfisme bijektif, inversnya juga homomorfisme. Untuk a=φ(x) dan b=φ(y), berlaku [a,b]=φ([x,y]), sehingga φ<sup>−1</sup>([a,b])=[x,y]=[φ<sup>−1</sup>(a),φ<sup>−1</sup>(b)].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa invers homomorfisme Lie bijektif mempertahankan braket dan mengenali isomorfisme.</p>
<h4>Poin bahasan</h4>
<p>• Menuliskan unsur kodomain sebagai citra karena surjektivitas. • Menggunakan sifat homomorfisme. • Menggunakan injektivitas atau invers untuk memperoleh identitas bagi peta invers.</p>
<h4>Definisi &amp; notasi</h4>
<p>Isomorfisme Lie ialah homomorfisme bijektif. Jika φ:L→M isomorfisme, maka φ<sup>−1</sup>:M→L linear dan mempertahankan braket. Aljabar yang dihubungkan oleh isomorfisme ditulis L≅M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil a,b∈M dan tetapkan x=φ<sup>−1</sup>(a), y=φ<sup>−1</sup>(b). Langkah 2: Gunakan [a,b]=[φ(x),φ(y)]=φ([x,y]). Langkah 3: Terapkan φ<sup>−1</sup> untuk memperoleh φ<sup>−1</sup>([a,b])=[x,y].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada [h,e]=e, tetapkan φ(h)=h dan φ(e)=2e. Peta ini bijektif dan [φ(h),φ(e)]=[h,2e]=2e=φ([h,e]); inversnya mengirim e ke e/2 dan mempertahankan braket. Latihan: Untuk ψ(h)=h, ψ(e)=5e, hitung [ψ(h),ψ(e)] dan ψ([h,e]). (Kunci: Keduanya 5e.)</p>
<h4>Batas Cakupan</h4>
<p>Penskalaan contoh dilakukan atas ℚ, sehingga faktor 2 mempunyai invers. Secara umum, peta harus bijektif; invers peta linear bijektif belum tentu mempertahankan braket jika peta asal bukan homomorfisme.</p>
<h4>Keterkaitan</h4>
<p>Alat: Injektivitas dan surjektivitas, B30-05C; Pemakai: B30-05E; Orientasi: Menghubungkan isomorfisme dengan perubahan basis dan kesamaan konstanta struktur; Catatan: ID B30-05D; bijektivitas memastikan invers terdefinisi dan identitas braket dapat ditarik kembali. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>

</details>
<details>
<summary><h3>E. Perubahan basis dan konstanta struktur</h3></summary>
<p><strong>Catatan:</strong> Perubahan basis mengubah koefisien braket, tetapi tidak mengubah aljabar yang sama. Untuk [h,e]=e, ambil h′=h dan e′=3e. Maka [h′,e′]=3e=e′, sehingga konstanta struktur relatif terhadap e′ tetap satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien braket dalam basis baru dan memastikan perubahan basis invertibel.</p>
<h4>Poin bahasan</h4>
<p>• Menulis braket unsur basis baru menggunakan basis lama. • Mengungkap hasil dalam basis baru. • Memastikan matriks perubahan basis invertibel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika [u<sub>i</sub>,u<sub>j</sub>]=∑<sub>k</sub>c<sub>ij</sub><sup>k</sup>u<sub>k</sub>, bilangan c<sub>ij</sub><sup>k</sup> disebut konstanta struktur pada basis tersebut. Perubahan basis invertibel mengubah konstanta ini melalui penulisan ulang braket pada basis baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan unsur basis baru dalam basis lama dan periksa keinvertibelan matriks perubahannya. Langkah 2: Hitung braket pasangan unsur basis baru dengan bilinearitas. Langkah 3: Uraikan hasil sebagai kombinasi linear basis baru untuk membaca konstanta struktur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk [h,e]=e dan h′=h, e′=3e, diperoleh [h′,e′]=[h,3e]=3e=e′. Jadi koefisien e′ adalah 1. Latihan: Jika h′=2h dan e′=e, tentukan koefisien e′ pada [h′,e′]. (Kunci: 2, sebab [2h,e]=2e=2e′.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai basis atas ℚ. Matriks perubahan basis harus invertibel; penskalaan dengan faktor nol tidak menghasilkan basis baru. Perubahan basis tidak mengubah identitas Jacobi aljabar.</p>
<h4>Keterkaitan</h4>
<p>Alat: Homomorfisme bijektif, B30-05D; Pemakai: B30-13F; Orientasi: Menyiapkan perbandingan aljabar melalui konstanta struktur dan perubahan basis; Catatan: ID B30-05E; koefisien harus diungkap kembali pada basis baru, bukan dibaca langsung dari basis lama. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Kuosien dan teorema isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Braket pada kuosien hanya terdefinisi dengan baik jika subruang yang dibagi merupakan ideal. Untuk ideal I ⊆ L, rumusnya [x + I, y + I] = [x, y] + I. Membagi dengan subaljabar yang bukan ideal tidak menjamin braket koset bebas dari pilihan wakil.</p>

<details>
<summary><h3>A. Kebebasan wakil pada kuosien</h3></summary>
<p><strong>Catatan:</strong> Pastikan subruang yang dibagi merupakan ideal sebelum memakai rumus braket kuosien. Pada aljabar Borel dua dimensi dengan basis h, e dan [h, e] = 2e, subruang ℚe merupakan ideal. Kuosiennya berdimensi satu dan braketnya nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa braket koset tidak bergantung pada wakil ketika subruang yang dibagi merupakan ideal.</p>
<h4>Poin bahasan</h4>
<p>• Mengganti x dengan x + i dan y dengan y + j; • Memeriksa bahwa suku sisa berada dalam I; • Menetapkan braket kuosien secara sah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika I ideal dalam L, tetapkan [x + I, y + I] = [x, y] + I. Untuk i, j ∈ I, selisih braket wakil adalah [i, y] + [x, j] + [i, j]. Setiap suku berada dalam I karena I ideal, sehingga selisih tersebut nol dalam L/I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan I ⊆ L merupakan ideal, yakni [L, I] ⊆ I. Langkah 2: Ganti wakil dengan x + i dan y + j, lalu kembangkan braket menggunakan bilinearitas. Langkah 3: Periksa bahwa semua suku tambahan berada dalam I, sehingga kelas braket tidak berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil L dengan basis h, e dan [h, e] = 2e, serta I = ℚe. Karena [h, e] ∈ I, I ideal. Kuosien L/I memiliki basis h + I dan [h + I, h + I] = 0. Latihan: Untuk wakil h + ae dan h + be, dengan a, b ∈ ℚ, hitung braketnya dalam L/I. (Kunci: 0 + I.)</p>
<h4>Batas Cakupan</h4>
<p>Anggap L ruang vektor berdimensi hingga atas ℚ atau ℂ, dengan braket yang memenuhi sifat bergantian dan identitas Jacobi. Sifat ideal diperlukan untuk kebebasan wakil; subruang sembarang tidak cukup.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi ideal dan bilinearitas braket; Pemakai: B30-06B, B30-06C, B30-06D, B30-06E; Orientasi: Gunakan kebebasan wakil sebagai dasar untuk menurunkan aksioma kuosien dan teorema isomorfisme; Catatan: ID B30-06A; syarat [L, I] ⊆ I memastikan setiap perubahan wakil hanya menambah unsur I; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>
</details>

<details>
<summary><h3>B. Aksioma yang turun ke kuosien</h3></summary>
<p><strong>Catatan:</strong> Pemetaan kuosien q: L → L/I, dengan q(x) = x + I, mempertahankan braket. Jika H adalah aljabar Heisenberg dengan basis x, y, z dan [x, y] = z, maka pusatnya ℚz merupakan ideal. Kuosien H/ℚz berdimensi dua dan abelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana braket pada kuosien memenuhi aksioma aljabar Lie dan menghitung dimensi kuosien Heisenberg oleh pusatnya.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan q sebagai pemetaan linear; • Menurunkan sifat bergantian dan identitas Jacobi; • Menghitung dimensi kuosien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ideal I, q: L → L/I ditentukan oleh q(x) = x + I. Braket kuosien memenuhi [q(x), q(y)] = q([x, y]). Kebebasan wakil menjamin rumus ini terdefinisi dengan baik. Sifat bergantian dan identitas Jacobi mengikuti dari sifat yang sama di L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Verifikasi bahwa I merupakan ideal dan tetapkan braket kelas melalui q([x, y]). Langkah 2: Gunakan bahwa q linear dan mempertahankan braket untuk mewariskan sifat bergantian serta identitas Jacobi. Langkah 3: Hitung dimensi dengan rumus dim(L/I) = dim L − dim I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk H = ⟨x, y, z⟩ dengan [x, y] = z dan pusat ℚz, diperoleh dim(H/ℚz) = 3 − 1 = 2. Karena [x + ℚz, y + ℚz] = z + ℚz = 0, kuosien ini abelian. Latihan: Jika dim L = 5 dan dim I = 2, dengan I ideal, tentukan dim(L/I). (Kunci: 5 − 2 = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup aljabar Lie berdimensi hingga dan idealnya. Dimensi kuosien dihitung dengan teorema dimensi ruang vektor; rumus braket memerlukan I ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-06A dan pemetaan kuosien q; Pemakai: B30-06C, B30-06D; Orientasi: Gunakan sifat q untuk membuktikan teorema isomorfisme pertama; Catatan: ID B30-06B; pusat adalah ideal, sehingga H/ℚz memiliki braket yang sah; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>
</details>

<details>
<summary><h3>C. Teorema isomorfisme pertama untuk aljabar Lie</h3></summary>
<p><strong>Catatan:</strong> Untuk homomorfisme φ: L → M, kernel φ merupakan ideal dan citra φ merupakan subaljabar. Pemetaan x + ker φ ↦ φ(x) terdefinisi dengan baik dan menghasilkan isomorfisme L/ker φ ≅ im φ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teorema isomorfisme pertama pada homomorfisme dari aljabar Borel dua dimensi ke ℚ.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk pemetaan dari kelas koset; • Membuktikan pemetaan bijektif; • Memeriksa bahwa pemetaan mempertahankan braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme φ: L → M, definisikan φ̄: L/ker φ → im φ melalui φ̄(x + ker φ) = φ(x). Jika dua wakil berbeda sebesar unsur ker φ, nilainya sama. Kernel φ ideal karena [a, k] dipetakan ke [φ(a), 0] = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan ker φ dan im φ, lalu pastikan φ mempertahankan braket. Langkah 2: Bentuk φ̄(x + ker φ) = φ(x) dan buktikan bahwa definisinya bebas wakil. Langkah 3: Gunakan ker φ untuk menunjukkan injektivitas dan definisi im φ untuk menunjukkan surjektivitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar Borel dengan [h, e] = 2e, tetapkan φ(h) = 1 dan φ(e) = 0 ke aljabar abelian ℚ. Karena φ([h, e]) = 0 = [1, 0], φ homomorfisme; ker φ = ℚe dan im φ = ℚ. Maka Borel/ℚe ≅ ℚ. Latihan: Untuk φ: ℚ² → ℚ, φ(a, b) = a, tentukan kernel dan dimensi citranya. (Kunci: ker φ = {(0, b): b ∈ ℚ}; dim im φ = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Teorema berlaku bagi homomorfisme aljabar Lie. Isomorfisme yang diperoleh menghubungkan kuosien oleh kernel dengan citra, bukan selalu seluruh kodomain.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-06A dan B30-06B; Pemakai: B30-06D; Orientasi: Gunakan korespondensi melalui citra dan prapeta untuk menghubungkan ideal di L dengan ideal di L/I; Catatan: ID B30-06C; kernel homomorfisme selalu ideal dan menjadi subruang pembagi dalam teorema; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>
</details>

<details>
<summary><h3>D. Korespondensi ideal</h3></summary>
<p><strong>Catatan:</strong> Jika I ideal dalam L, ideal di L/I berkorespondensi satu-satu dengan ideal J di L yang memuat I. Korespondensi tersebut menggunakan citra J/I dan prapeta ideal kuosien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan korespondensi ideal dan menghitung ideal yang bersesuaian pada kuosien aljabar Borel oleh ℚe.</p>
<h4>Poin bahasan</h4>
<p>• Mengambil prapeta ideal kuosien; • Mengambil citra ideal yang memuat I; • Memeriksa bahwa kedua operasi saling membalik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ideal I ⊆ L, pemetaan J ↦ J/I menghubungkan ideal J di L yang memuat I dengan ideal di L/I. Arah baliknya mengambil prapeta melalui q: L → L/I. Karena q mempertahankan braket, citra dan prapeta tersebut tetap ideal dalam konteks yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan ideal I ⊆ L dan pemetaan kuosien q. Langkah 2: Untuk ideal J ⊇ I, bentuk J/I; untuk ideal K ⊆ L/I, bentuk q<sup>−1</sup>(K). Langkah 3: Periksa q<sup>−1</sup>(J/I) = J dan q(q<sup>−1</sup>(K)) = K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar Borel dengan [h, e] = 2e, ambil I = ℚe. Kuosien L/I berdimensi satu, sehingga idealnya hanya 0 dan L/I. Keduanya bersesuaian dengan ℚe dan L, jadi terdapat dua ideal L yang memuat I. Latihan: Jika L/I berdimensi satu dan abelian, berapa ideal L yang memuat I melalui korespondensi ini? (Kunci: 2.)</p>
<h4>Batas Cakupan</h4>
<p>Korespondensi ini hanya mencakup ideal L yang memuat I. Ideal L yang tidak memuat I tidak termasuk dalam korespondensi tersebut.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-06A, B30-06B, dan B30-06C; Pemakai: Analisis ideal dalam aljabar kuosien; Orientasi: Gunakan prapeta untuk menguji apakah suatu subruang pembagi merupakan ideal; Catatan: ID B30-06D; pada aljabar Borel, dua ideal yang memuat ℚe ialah ℚe dan L; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>
</details>

<details>
<summary><h3>E. Mengapa ℚh bukan ideal pembagi</h3></summary>
<p><strong>Catatan:</strong> Dalam sl₂, ambil basis e, h, f dengan [e, h] = −2e. Subruang ℚh bukan ideal karena [e, h] ∉ ℚh. Karena itu, rumus braket kuosien oleh ℚh tidak bebas dari pilihan wakil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan melalui dua wakil yang setara bahwa rumus braket kuosien gagal ketika subruang pembagi bukan ideal.</p>
<h4>Poin bahasan</h4>
<p>• Mengganti wakil h + ℚh dengan ℚh; • Menghitung perubahan braket; • Menyimpulkan bahwa rumus tidak terdefinisi dengan baik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam sl₂, tetapkan S = ℚh. Karena [e, h] = −2e dan e ∉ S, berlaku [sl₂, S] ⊄ S. Jadi S bukan ideal. Rumus calon [x + S, y + S] = [x, y] + S memerlukan pemeriksaan kebebasan wakil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih dua wakil yang berbeda sebesar unsur S, misalnya h dan 0 untuk kelas nol. Langkah 2: Bandingkan [e, h] + S dengan [e, 0] + S. Langkah 3: Jika hasilnya berbeda, simpulkan bahwa rumus braket kuosien tidak terdefinisi dengan baik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kelas h + S sama dengan S. Namun [e, h] + S = −2e + S, sedangkan [e, 0] + S = S. Kedua kelas berbeda karena e ∉ S; maka braket calon bergantung pada wakil. Latihan: Untuk [h, f] = −2f, apakah ℚh merupakan ideal di sl₂? (Kunci: Tidak, sebab −2f ∉ ℚh.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan relasi standar sl₂ atas ℚ atau ℂ. Kesimpulannya ialah bahwa rumus kuosien biasa gagal untuk ℚh; hal itu tidak meniadakan kemungkinan adanya konstruksi lain dengan definisi berbeda.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-03E dan B30-06A; Pemakai: Pemeriksaan syarat ideal sebelum membentuk aljabar kuosien; Orientasi: Gunakan ketergantungan pada wakil sebagai uji langsung bahwa subruang bukan ideal; Catatan: ID B30-06E; perubahan wakil h menjadi 0 mengubah hasil braket modulo ℚh; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Peta adjoin dan pusat</h2></summary>
<p><strong>Catatan:</strong> Identitas Jacobi menjadikan peta adjoin representasi internal pertama. Definisi bab: ad<sub>x</sub>: L → L, y ↦ [x,y]; End(L) dilengkapi komutator operator. Kernel adjoin sama dengan pusat, sehingga representasi adjoin setia tepat ketika Z(L) = 0. Kesetiaan tidak berlaku otomatis. ID B30-07A.</p>

<details>
<summary><h3>A. Kelinearan peta adjoin</h3></summary>
<p><strong>Catatan:</strong> Bedakan kernel adjoin dari pusat dengan menguji [x,y] = 0 untuk setiap y ∈ L. Untuk relasi [h,e] = 2e pada sl₂, koefisien e dalam ad<sub>h</sub>(e) adalah 2. ID B30-07A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan koefisien e dalam ad<sub>h</sub>(e) dan memeriksa kelinearan peta x ↦ ad<sub>x</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Memeriksa ad<sub>ax+by</sub> = a ad<sub>x</sub> + b ad<sub>y</sub>; • menyusun matriks operator dari braket; • mengenali domain dan kodomain.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta adjoin mengirim x ∈ L ke operator ad<sub>x</sub>: L → L dengan ad<sub>x</sub>(y) = [x,y]. Identitas Jacobi memberikan [ad<sub>x</sub>, ad<sub>y</sub>] = ad<sub>[x,y]</sub>, dengan komutator operator [S,T] = S ∘ T − T ∘ S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan basis L dan gunakan ad<sub>x</sub>(y) = [x,y] pada setiap vektor basis y. Langkah 2: Susun hasil sebagai kolom matriks operator ad<sub>x</sub>. Langkah 3: Untuk [h,e] = 2e, baca langsung koefisien e: 2 × 1 = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sl₂ dengan basis (e,f,h) dan relasi [h,e] = 2e, [h,f] = −2f, [h,h] = 0, matriks ad<sub>h</sub> ialah diag(2,−2,0). Maka koefisien e dalam ad<sub>h</sub>(e) = 2e adalah 2. Latihan: Jika [h,e] = 3e, tentukan koefisien e dalam ad<sub>h</sub>(e). (Kunci: 3.)</p>
<h4>Batas Cakupan</h4>
<p>Medan dasar adalah ℚ atau ℂ, dan ruang vektor berdimensi hingga. Braket harus memenuhi sifat bergantian dan identitas Jacobi. Kernel adjoin sama dengan pusat, bukan selalu nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi braket dan identitas Jacobi; Pemakai: B30-07B, B30-07C, B30-07D, B30-07E; Orientasi: Kelinearan menetapkan cara membentuk operator adjoin sebelum sifat homomorfismenya diperiksa; Catatan: ID B30-07A; gunakan relasi braket pada basis dan jangan menyimpulkan bahwa kernel adjoin selalu nol; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1–§2.2).</p>
</details>

<details>
<summary><h3>B. Homomorfisme adjoin</h3></summary>
<p><strong>Catatan:</strong> Peta adjoin memenuhi [ad<sub>x</sub>, ad<sub>y</sub>] = ad<sub>[x,y]</sub>. Untuk sl₂, [e,f] = h dan ad<sub>h</sub>(e) = 2e, sehingga [ad<sub>e</sub>,ad<sub>f</sub>](e) = 2e. ID B30-07B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa peta adjoin ad: L → End(L) menghormati braket dan menghitung komutator operator pada contoh.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan identitas Jacobi dalam bentuk aturan derivasi; • memperoleh [ad<sub>x</sub>,ad<sub>y</sub>] = ad<sub>[x,y]</sub>; • memeriksa identitas pada basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>End(L) adalah ruang operator linear L → L, dengan braket komutator [S,T] = S ∘ T − T ∘ S. Peta ad: L → End(L), x ↦ ad<sub>x</sub>, adalah homomorfisme aljabar Lie karena identitas Jacobi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis [ad<sub>x</sub>,ad<sub>y</sub>](z) = [x,[y,z]] − [y,[x,z]]. Langkah 2: Terapkan identitas Jacobi untuk menyederhanakan hasil menjadi [[x,y],z]. Langkah 3: Kenali hasil itu sebagai ad<sub>[x,y]</sub>(z), lalu periksa pada basis yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sl₂ dengan [e,f] = h dan [h,e] = 2e, identitas homomorfisme memberi [ad<sub>e</sub>,ad<sub>f</sub>](e) = ad<sub>h</sub>(e) = 2e. Latihan: Jika [x,y] = z dan [z,w] = −4w, tentukan [ad<sub>x</sub>,ad<sub>y</sub>](w). (Kunci: −4w.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil berlaku bagi aljabar Lie yang memenuhi identitas Jacobi. Komutator di End(L) menggunakan komposisi operator; urutan komposisi tidak boleh ditukar. Tidak dibahas homomorfisme ke aljabar operator lain.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-07A dan identitas Jacobi; Pemakai: B30-07C; Orientasi: Sifat homomorfisme menghubungkan braket di L dengan komutator operator dan mengantar kajian kernel; Catatan: ID B30-07B; uji persamaan pada setiap vektor basis untuk memastikan kesamaan operator; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1–§2.2).</p>
</details>

<details>
<summary><h3>C. Kernel peta adjoin</h3></summary>
<p><strong>Catatan:</strong> Unsur x berada dalam ker(ad) tepat ketika [x,y] = 0 untuk semua y ∈ L, yakni tepat ketika x ∈ Z(L). Untuk aljabar Heisenberg H berdimensi 3 dengan pusat ℚz, dimensi citra ad ialah 3 − 1 = 2. ID B30-07C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan kernel peta adjoin dengan pusat dan menerapkan teorema dimensi untuk menghitung dimensi citra.</p>
<h4>Poin bahasan</h4>
<p>• Menulis ad<sub>x</sub> = 0 jika dan hanya jika [x,L] = 0; • memperoleh ker(ad) = Z(L); • memakai teorema dimensi untuk homomorfisme.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ker(ad) = {x ∈ L : ad<sub>x</sub> = 0} dan Z(L) = {x ∈ L : [x,y] = 0 untuk semua y ∈ L}. Karena ad<sub>x</sub>(y) = [x,y], kedua himpunan tersebut sama. Akibatnya L/Z(L) ≅ ad(L).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan unsur x yang memenuhi [x,y] = 0 untuk setiap vektor basis y. Langkah 2: Nyatakan himpunan semua x tersebut sebagai Z(L) = ker(ad). Langkah 3: Gunakan dim ad(L) = dim L − dim Z(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk H = ⟨x,y,z⟩ dengan [x,y] = z dan braket lain ditentukan oleh sifat antisimetris atau bernilai nol, Z(H) = ℚz. Maka dim ad(H) = 3 − 1 = 2. Latihan: Jika dim L = 6 dan dim Z(L) = 2, tentukan dim ad(L). (Kunci: 4.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menggunakan dimensi hingga dan teorema dimensi homomorfisme. Penentuan pusat tetap memerlukan pengujian terhadap seluruh basis, bukan hanya satu unsur.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-04D, B30-07A, B30-07B; Pemakai: B30-07D, B30-07E; Orientasi: Kernel adjoin memungkinkan pusat dihitung melalui persamaan komutator dan citra dihitung melalui selisih dimensi; Catatan: ID B30-07C; pastikan setiap persamaan [x,y] = 0 berlaku untuk semua y ∈ L; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1–§2.2).</p>
</details>

<details>
<summary><h3>D. Pusat gl<sub>n</sub></h3></summary>
<p><strong>Catatan:</strong> Pusat gl<sub>n</sub>(ℚ) terdiri atas matriks skalar. Untuk X = [[a,b],[c,d]] yang komutatif dengan semua E<sub>ij</sub>, persamaan komutator memaksa b = c = 0 dan a = d. Jadi pusat berdimensi 1. ID B30-07D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pusat gl₂ dengan menyelesaikan persamaan [X,E<sub>ij</sub>] = 0 untuk semua matriks satuan E<sub>ij</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Menguji komutator dengan matriks diagonal; • memaksa unsur di luar diagonal bernilai nol; • memakai matriks satuan untuk menyamakan unsur diagonal.</p>
<h4>Definisi &amp; notasi</h4>
<p>gl<sub>n</sub>(ℚ) adalah aljabar Lie matriks n × n dengan braket [X,Y] = XY − YX. Pusat Z(gl<sub>n</sub>) memuat matriks yang komutatif dengan setiap matriks dalam gl<sub>n</sub>. E<sub>ij</sub> memiliki 1 pada posisi (i,j) dan 0 di tempat lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis X = [[a,b],[c,d]] dan hitung [X,E<sub>11</sub>], [X,E<sub>22</sub>]. Langkah 2: Samakan entri komutator dengan nol untuk memperoleh b = c = 0. Langkah 3: Gunakan [X,E<sub>12</sub>] = 0 untuk memperoleh a = d; maka X = aI.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk X = [[a,b],[c,d]], persamaan [X,E<sub>11</sub>] = 0 memberi b = c = 0. Sesudah itu, [X,E<sub>12</sub>] = 0 memberi a − d = 0. Maka Z(gl₂(ℚ)) = ℚI dan dimensinya 1. Latihan: Tentukan dimensi pusat gl₃(ℚ). (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh dan perhitungan eksplisit dibatasi pada gl₂; hasil pusat matriks skalar berlaku pada gl<sub>n</sub> atas medan yang dibahas. Tidak dibahas aljabar Lie khusus sl<sub>n</sub>.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-07A dan B30-07C; Pemakai: Kajian pusat dan kernel peta adjoin; Orientasi: Sistem persamaan komutator memberikan cara konkret menemukan pusat aljabar matriks; Catatan: ID B30-07D; periksa komutator dengan matriks satuan dan pastikan semua syarat dipenuhi; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1–§2.2).</p>
</details>

<details>
<summary><h3>E. Kasus peta adjoin nol</h3></summary>
<p><strong>Catatan:</strong> Jika L abelian, semua braket bernilai nol, sehingga ad<sub>x</sub> = 0 untuk setiap x ∈ L. Untuk L = ℚ³, citra peta adjoin berdimensi 0 dan kernel berdimensi 3. Peta adjoin tidak setia. ID B30-07E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan peta adjoin, kernel, dan citranya pada aljabar Lie abelian tak nol.</p>
<h4>Poin bahasan</h4>
<p>• Memilih aljabar abelian tak nol; • menunjukkan setiap operator adjoin bernilai nol; • menjelaskan mengapa representasi adjoin tidak setia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Lie L disebut abelian jika [x,y] = 0 untuk semua x,y ∈ L. Karena ad<sub>x</sub>(y) = [x,y], setiap ad<sub>x</sub> adalah operator nol. Dengan demikian ker(ad) = L dan ad(L) = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Catat bahwa semua braket pasangan vektor basis bernilai nol. Langkah 2: Gunakan ad<sub>x</sub>(y) = [x,y] untuk setiap x,y ∈ L. Langkah 3: Simpulkan ad(L) = {0}, peringkat ad = 0, dan ker(ad) = L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada L = ℚ³ dengan semua braket nol, ad<sub>x</sub> = 0 untuk setiap x. Maka dim ad(L) = 0 dan dim ker(ad) = 3. Latihan: Jika L abelian berdimensi 5, tentukan dimensi citra dan kernel peta adjoin. (Kunci: dim ad(L) = 0 dan dim ker(ad) = 5.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan bergantung pada sifat abelian, bukan sekadar pada dimensi positif. Pada aljabar Lie tak abelian, sebagian operator adjoin dapat bernilai tak nol. Representasi lain dapat setia meskipun representasi adjoin tidak setia.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-07A dan B30-07C; Pemakai: B30-14B; Orientasi: Kasus abelian memperlihatkan bahwa pusat dapat sama dengan seluruh aljabar dan peta adjoin dapat gagal setia; Catatan: ID B30-07E; bedakan kernel peta adjoin dari kernel representasi lain; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1–§2.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Derivasi Lie sebagai aljabar</h2></summary>
<p><strong>Catatan:</strong> Aturan Leibniz untuk braket merupakan identitas aljabar, bukan aturan turunan kalkulus. Derivasi adalah pemetaan linear D yang memenuhi D([x,y]) = [Dx,y] + [x,Dy]. Himpunan derivasi ditulis Der(L), sedangkan ad(L) adalah himpunan derivasi dalam. Tidak setiap derivasi harus merupakan derivasi dalam.</p>

<details>
<summary><h3>A. Uji derivasi pada basis</h3></summary>
<p><strong>Catatan:</strong> Uji syarat derivasi pada pasangan vektor basis, lalu gunakan bilinearitas untuk memperluas hasil. Untuk aljabar Borel 𝔟<sub>2</sub> dengan [h,e] = e, D(h) = e, dan D(e) = 2e, kedua ruas aturan derivasi pada (h,e) sama dengan 2e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan syarat koefisien D pada basis agar memenuhi aturan derivasi.</p>
<h4>Poin bahasan</h4>
<p>• Substitusi relasi braket basis. • Persamaan linear untuk entri D. • Perluasan dengan bilinearitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk aljabar Lie L, derivasi ialah pemetaan linear D: L → L dengan D([u,v]) = [D(u),v] + [u,D(v)] untuk semua u,v ∈ L. Jika basisnya h,e, maka nilai D pada kedua vektor basis menentukan D sepenuhnya. Identitas perlu diperiksa pada pasangan basis; pasangan lain mengikuti bilinearitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung D([e<sub>i</sub>,e<sub>j</sub>]) memakai nilai D pada vektor hasil braket. Langkah 2: Hitung [D(e<sub>i</sub>),e<sub>j</sub>] + [e<sub>i</sub>,D(e<sub>j</sub>)] memakai tabel braket. Langkah 3: Samakan koefisien basis pada kedua ruas dan ulangi untuk setiap pasangan basis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar Borel 𝔟<sub>2</sub> = ℚh ⊕ ℚe dengan [h,e] = e, tetapkan D(h) = e dan D(e) = 2e. Diperoleh D([h,e]) = D(e) = 2e dan [D(h),e] + [h,D(e)] = [e,e] + [h,2e] = 0 + 2e = 2e. Karena pasangan (h,h) dan (e,e) otomatis nol, D adalah derivasi. Latihan: Pada 𝔟<sub>2</sub> yang sama, jika D(h) = ch + e dan D(e) = 3e, nilai c apa yang memenuhi aturan derivasi pada (h,e)? (Kunci: c = 0, sebab D([h,e]) = 3e harus sama dengan [ch+e,e] + [h,3e] = (c+3)e.)</p>
<h4>Batas Cakupan</h4>
<p>Anggap ruang vektor berdimensi hingga atas ℚ atau ℂ dan gunakan braket yang memenuhi antisimetri, identitas Jacobi, serta bilinearitas. Uji basis tidak menggantikan pemeriksaan bahwa tabel braket memang mendefinisikan aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Alat: tabel braket dan bilinearitas; Pemakai: B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: Syarat derivasi menjadi dasar untuk menguji komutator dan derivasi dalam; Catatan: ID B30-08A; persamaan pada pasangan basis menentukan koefisien D; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>B. Komutator dua derivasi</h3></summary>
<p><strong>Catatan:</strong> Untuk D,E ∈ Der(L), komutator operatornya ialah [D,E] = D∘E − E∘D. Identitas ini kembali memenuhi aturan derivasi, sehingga Der(L) tertutup terhadap komutator dan merupakan subaljabar Lie dari End(L).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung komutator dua operator dan memahami mengapa komutator derivasi tetap merupakan derivasi.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan D(E([x,y])) dan E(D([x,y])). • Membatalkan suku campuran. • Menyimpulkan ketertutupan Der(L).</p>
<h4>Definisi &amp; notasi</h4>
<p>End(L) adalah ruang operator linear dari L ke L. Untuk D,E ∈ End(L), komutatornya [D,E] = D∘E − E∘D. Jika D dan E derivasi, terapkan masing-masing pada aturan braket; suku yang memuat D(x), E(y), E(x), dan D(y) muncul pada kedua komposisi dan saling menghapus setelah pengurangan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis D(E([x,y])) dengan aturan derivasi untuk E, lalu untuk D. Langkah 2: Tulis E(D([x,y])) dengan urutan sebaliknya. Langkah 3: Kurangkan hasilnya; suku campuran terhapus dan tersisa [[D,E](x),y] + [x,[D,E](y)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ruang vektor ℚ² dengan braket nol, semua operator linear adalah derivasi. Ambil D = E<sub>12</sub> dan E = E<sub>21</sub>, dengan E<sub>ij</sub> matriks satuan. Maka [D,E] = E<sub>11</sub> − E<sub>22</sub>; entri (1,1)-nya adalah 1. Latihan: Untuk D = E<sub>11</sub> dan E = E<sub>12</sub> pada ℚ² berbraket nol, tentukan [D,E]. (Kunci: E<sub>12</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku untuk aljabar Lie dan komposisi operator linear. Contoh ruang berbraket nol hanya menunjukkan perhitungan komutator; alasan ketertutupan umum berasal dari pembatalan suku pada Langkah 3.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-08A dan komposisi operator; Pemakai: B30-08D; Orientasi: Hasil ini menempatkan Der(L) sebagai aljabar Lie dan menyiapkan kajian derivasi dalam; Catatan: ID B30-08B; komutator dihitung sebagai D∘E − E∘D; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>C. Derivasi dalam</h3></summary>
<p><strong>Catatan:</strong> Untuk x ∈ L, definisikan ad<sub>x</sub>(y) = [x,y]. Identitas Jacobi menjamin bahwa ad<sub>x</sub> merupakan derivasi. Dengan demikian, setiap unsur ad(L) adalah derivasi, tetapi kesamaan ad(L) = Der(L) tidak berlaku secara umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa pemetaan ad<sub>x</sub> memenuhi aturan derivasi dan menghitung nilainya pada contoh.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan identitas Jacobi. • Membedakan vektor x dari operator ad<sub>x</sub>. • Memahami citra ad(L).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap x ∈ L, ad<sub>x</sub>: L → L memetakan y ↦ [x,y]. Himpunan ad(L) = {ad<sub>x</sub> : x ∈ L} disebut aljabar derivasi dalam. Identitas Jacobi dalam bentuk [x,[u,v]] = [[x,u],v] + [u,[x,v]] tepat menyatakan aturan derivasi bagi ad<sub>x</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan x,u,v ∈ L dan tulis ad<sub>x</sub>([u,v]) = [x,[u,v]]. Langkah 2: Terapkan identitas Jacobi untuk mengubahnya menjadi [[x,u],v] + [u,[x,v]]. Langkah 3: Kenali kedua suku itu sebagai [ad<sub>x</sub>(u),v] + [u,ad<sub>x</sub>(v)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar Heisenberg dengan basis x,y,z, braket [x,y] = z dan braket lain antarsatuan basis nol, ad<sub>x</sub>(y) = z. Selain itu ad<sub>x</sub>(x) = ad<sub>x</sub>(z) = 0. Untuk pasangan (y,z), kedua ruas aturan derivasi bernilai nol. Latihan: Pada aljabar yang sama, hitung ad<sub>y</sub>(x). (Kunci: −z, sebab [y,x] = −[x,y].)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan memakai identitas Jacobi dan berlaku bagi setiap aljabar Lie. Pemetaan x ↦ ad<sub>x</sub> dapat memiliki kernel, yaitu pusat L; karena itu, unsur x yang berbeda belum tentu menentukan operator berbeda.</p>
<h4>Keterkaitan</h4>
<p>Alat: Identitas Jacobi dan B30-08A; Pemakai: B30-08D dan B30-08E; Orientasi: Derivasi dalam menjadi bagian khusus dari Der(L), yang dapat dibandingkan dengan derivasi luar; Catatan: ID B30-08C; ad<sub>x</sub> ialah operator yang ditentukan oleh braket dengan x; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>D. Derivasi dalam sebagai ideal di Der(L)</h3></summary>
<p><strong>Catatan:</strong> Untuk D ∈ Der(L) dan x ∈ L, berlaku [D,ad<sub>x</sub>] = ad<sub>D(x)</sub>. Karena ruas kanan merupakan derivasi dalam, ad(L) adalah ideal di Der(L). Braket operator di sini adalah komutator, bukan braket pada L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung komutator derivasi dengan derivasi dalam serta mengenali ketertutupan ad(L) terhadap tindakan Der(L).</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan aturan derivasi untuk D. • Menghitung komutator operator. • Menyimpulkan sifat ideal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Suatu subaljabar I dari aljabar Lie G disebut ideal jika [G,I] ⊆ I. Pada Der(L), braket adalah komutator operator. Untuk D ∈ Der(L), x,y ∈ L, komutator bekerja sebagai [D,ad<sub>x</sub>](y) = D([x,y]) − [x,D(y)].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ganti D([x,y]) dengan [D(x),y] + [x,D(y)]. Langkah 2: Kurangi [x,D(y)]; hasilnya [D(x),y]. Langkah 3: Kenali hasil tersebut sebagai ad<sub>D(x)</sub>(y), sehingga [D,ad<sub>x</sub>] = ad<sub>D(x)</sub> ∈ ad(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar Heisenberg [x,y] = z, ambil D(x) = x, D(y) = y, D(z) = 2z. Pemetaan ini derivasi: pada pasangan (x,y), kedua ruas bernilai 2z, sedangkan pasangan lain memberi nol. Maka [D,ad<sub>x</sub>](y) = D(z) − [x,D(y)] = 2z − z = z = ad<sub>x</sub>(y). Latihan: Untuk derivasi yang sama, hitung [D,ad<sub>y</sub>](x). (Kunci: −z = ad<sub>y</sub>(x).)</p>
<h4>Batas Cakupan</h4>
<p>Rumus mengandaikan D derivasi dan identitas komutator yang telah didefinisikan. Contoh memakai aljabar Heisenberg dengan tabel braket yang dinyatakan; hasil tidak menyatakan bahwa semua derivasi merupakan derivasi dalam.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-08B dan B30-08C; Pemakai: B30-08E; Orientasi: Sifat ideal memungkinkan perbandingan Der(L) dengan subaljabar derivasi dalam; Catatan: ID B30-08D; pengurangan suku [x,D(y)] menghasilkan ad<sub>D(x)</sub>(y); Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>

<details>
<summary><h3>E. Contoh derivasi luar</h3></summary>
<p><strong>Catatan:</strong> Derivasi disebut luar jika tidak termasuk ad(L). Pada aljabar Lie abelian tak nol, semua ad<sub>x</sub> bernilai nol, sedangkan identitas pada ruang tersebut adalah derivasi tak nol. Jadi identitas merupakan contoh derivasi luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan derivasi luar dari derivasi dalam melalui contoh berdimensi satu.</p>
<h4>Poin bahasan</h4>
<p>• Memakai aljabar abelian. • Menentukan semua derivasi dalam. • Memeriksa bahwa identitas adalah derivasi tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Derivasi dalam adalah operator berbentuk ad<sub>x</sub> untuk suatu x ∈ L. Derivasi luar adalah unsur Der(L) yang tidak berada dalam ad(L). Jika braket L nol, setiap operator linear memenuhi aturan derivasi, sebab kedua ruas aturan itu nol. Pada saat yang sama, ad(L) = {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan semua braket L bernilai nol. Langkah 2: Gunakan definisi untuk menunjukkan setiap operator linear merupakan derivasi. Langkah 3: Bandingkan operator tak nol dengan ad(L) = {0}; operator itu derivasi luar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil L = ℚe dengan [e,e] = 0 dan D(e) = e. Untuk u,v ∈ L, semua braket nol, sehingga D([u,v]) = 0 = [D(u),v] + [u,D(v)]. Namun ad<sub>ae</sub> = 0 untuk setiap a ∈ ℚ, sedangkan D ≠ 0. Jadi D derivasi luar. Latihan: Pada L = ℚe dengan braket nol, apakah T(e) = 4e derivasi dalam atau luar? (Kunci: Luar, sebab T derivasi tak nol dan ad(L) = {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh mensyaratkan L tak nol dan menggunakan medan ℚ. Operator nol bukan derivasi luar, sebab ia termasuk ad(L), yaitu ad<sub>0</sub>. Kesimpulan ini khusus untuk contoh abelian tersebut, bukan klasifikasi umum Der(L).</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-08A dan B30-08C; Pemakai: Kajian struktur Der(L) dan kuosien Der(L)/ad(L); Orientasi: Contoh menunjukkan bahwa derivasi dalam dapat menjadi subaljabar sejati dari semua derivasi; Catatan: ID B30-08E; identitas pada ruang berbraket nol tak nol merupakan derivasi luar; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3).</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Deret turunan</h2></summary>
<p><strong>Catatan:</strong> Keterpecahan diukur melalui deret turunan, bukan deret pusat bawah. Definisikan L<sup>(0)</sup> = L dan L<sup>(r+1)</sup> = [L<sup>(r)</sup>, L<sup>(r)</sup>], dengan braket subruang berarti rentang semua braket unsur-unsurnya. Panjang deret turunan adalah indeks tahap nol pertama.</p>

<details>
<summary><h3>A. Deret turunan menurun</h3></summary>
<p><strong>Catatan:</strong> Tulis L′ dan L″ secara berurutan agar deret turunan tidak tertukar dengan deret pusat bawah. Untuk aljabar matriks segitiga atas 3×3 (𝔟<sub>3</sub>), 𝔟<sub>3</sub>′ = 𝔫<sub>3</sub>, 𝔟<sub>3</sub>″ = ℚE<sub>13</sub>, dan 𝔟<sub>3</sub>‴ = 0; panjang deret turunannya adalah 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan panjang deret turunan dan menjelaskan mengapa setiap tahapnya termuat dalam tahap sebelumnya.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung tahap turunan berulang; • membuktikan deret menurun; • membedakan contoh terpecahkan dan tidak terpecahkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret turunan didefinisikan dengan L<sup>(0)</sup> = L dan L<sup>(r+1)</sup> = [L<sup>(r)</sup>, L<sup>(r)</sup>]. Aljabar Lie disebut terpecahkan jika salah satu tahap deret ini sama dengan nol. Karena L<sup>(r)</sup> adalah subaljabar, setiap braket dua unsurnya berada di L<sup>(r)</sup>; akibatnya L<sup>(r+1)</sup> ⊆ L<sup>(r)</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung L′ = [L,L] dengan mengambil rentang semua braket pasangan basis. Langkah 2: Hitung L″ = [L′,L′], lalu ulangi sampai tahap nol atau tahap berulang. Langkah 3: Jika tahap nol pertama adalah L<sup>(m)</sup>, catat panjangnya sebagai m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika L abelian dan tidak nol, semua braketnya nol, sehingga L′ = 0 dan panjangnya 1. Untuk aljabar matriks segitiga atas 3×3 (𝔟<sub>3</sub>), tahap pertamanya ialah 𝔟<sub>3</sub>′ = 𝔫<sub>3</sub> (direntang E<sub>12</sub>, E<sub>23</sub>, E<sub>13</sub>), tahap kedua ialah 𝔟<sub>3</sub>″ = ℚE<sub>13</sub>, dan tahap ketiga ialah 𝔟<sub>3</sub>‴ = 0, sehingga panjangnya 3. Sebaliknya, pada sl₂(ℚ) dengan [h,e] = 2e, [h,f] = −2f, dan [e,f] = h, setiap unsur basis berada di [L,L]. Jadi L′ = L dan deret tidak mencapai nol. Latihan: Tentukan panjang deret turunan untuk aljabar abelian berdimensi tiga. (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Medan yang digunakan adalah ℚ atau ℂ, dan ruang vektor berdimensi hingga. Braket harus memenuhi sifat bergantian dan identitas Jacobi. Deret turunan berbeda dari deret pusat bawah.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi subaljabar dan braket; Pemakai: B30-09B, B30-09C, B30-09D, B30-09E; Orientasi: Menetapkan cara menghitung tahap dan panjang deret turunan; Catatan: ID B30-09A; hasil ini menjadi dasar untuk contoh Borel, pewarisan keterpecahan, perluasan, dan contoh sempurna; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.1).</p>
</details>

<details>
<summary><h3>B. Aljabar Borel dua dimensi</h3></summary>
<p><strong>Catatan:</strong> Untuk basis h,e dengan [h,e] = e, rentang semua braket adalah ℚe. Karena e tidak nol, dimensi L′ adalah 1. Braket dalam ℚe sendiri nol, sehingga L″ = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung deret turunan aljabar Lie dua dimensi yang diberikan oleh [h,e] = e.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan basis h,e; • menentukan L′ dan L″; • menghitung panjang deret.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil L = rentang(h,e) dengan [h,e] = e, [h,h] = [e,e] = 0, dan [e,h] = −e. Dengan demikian, L′ = [L,L] adalah rentang braket semua pasangan unsur basis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung braket pasangan basis; satu-satunya braket yang menghasilkan unsur bukan nol adalah [h,e] = e. Langkah 2: Ambil rentangnya untuk memperoleh L′ = ℚe. Langkah 3: Hitung [e,e] = 0, lalu simpulkan L″ = 0 dan panjang deret 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil h = diag(1,0) dan e = E<sub>12</sub> dalam matriks 2 × 2. Komutator matriks [h,e] = he − eh sama dengan e, sehingga L′ = ℚe dan dimensi L′ = 1. Latihan: Untuk aljabar dengan basis h,e dan [h,e] = 3e di atas ℚ, tentukan L′ dan panjang deret turunannya. (Kunci: L′ = ℚe, L″ = 0, panjang 2.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk aljabar Lie berdimensi dua dengan relasi yang dinyatakan. Skalar bukan nol pada relasi [h,e] = ce tidak mengubah rentang L′ di atas ℚ atau ℂ.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-09A; Pemakai: B30-09C; Orientasi: Memberi contoh konkret aljabar terpecahkan yang dapat dipakai untuk menguji pewarisan keterpecahan; Catatan: ID B30-09B; hasil bergantung pada relasi [h,e] = e dan tidak menyatakan klasifikasi semua aljabar dua dimensi; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.1).</p>
</details>

<details>
<summary><h3>C. Subaljabar dan kuosien terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Subaljabar dari aljabar terpecahkan juga terpecahkan. Citra homomorfisme, termasuk kuosien oleh ideal, juga terpecahkan. Untuk subaljabar S = ℚe pada contoh Borel, S abelian, sehingga S′ = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan hubungan deret turunan dengan inklusi subaljabar dan homomorfisme surjektif.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan tahap turunan subaljabar dengan tahap aljabar induk; • memetakan tahap turunan melalui homomorfisme; • menyimpulkan keterpecahan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subaljabar S ⊆ L, berlaku S<sup>(r)</sup> ⊆ L<sup>(r)</sup> untuk setiap r. Jika q: L → L/I adalah homomorfisme kuosien, maka q(L<sup>(r)</sup>) = (L/I)<sup>(r)</sup>. Karena itu, tahap nol pada L memberi tahap nol pada S dan pada L/I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk subaljabar S, gunakan induksi pada r dan sifat bahwa braket unsur S juga merupakan braket unsur L. Langkah 2: Untuk homomorfisme q, gunakan q([x,y]) = [q(x),q(y)] pada setiap tahap. Langkah 3: Jika L<sup>(m)</sup> = 0, simpulkan S<sup>(m)</sup> = 0 dan (L/I)<sup>(m)</sup> = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam aljabar Borel dengan [h,e] = e, S = ℚe adalah subaljabar abelian. Maka S′ = [S,S] = 0; hasil ini mengikuti langsung dari [e,e] = 0. Latihan: Jika L<sup>(3)</sup> = 0 dan S ⊆ L adalah subaljabar, apa yang dapat disimpulkan tentang S<sup>(3)</sup>? (Kunci: S<sup>(3)</sup> ⊆ L<sup>(3)</sup> = 0, sehingga S terpecahkan.)</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan untuk kuosien mengandaikan I ideal, sehingga L/I merupakan aljabar Lie dan pemetaan kuosien merupakan homomorfisme. Arah sebaliknya tidak berlaku otomatis: keterpecahan subaljabar atau kuosien saja tidak membuktikan L terpecahkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-09A, B30-09B; Pemakai: B30-09D; Orientasi: Memakai kompatibilitas braket dengan inklusi dan pemetaan kuosien; Catatan: ID B30-09C; ketercakupan tahap turunan memberi bukti pewarisan, bukan klasifikasi aljabar Lie; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.1).</p>
</details>

<details>
<summary><h3>D. Perluasan aljabar terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Jika I adalah ideal terpecahkan dan L/I terpecahkan, maka L terpecahkan. Jika panjang I adalah a dan panjang L/I adalah b, panjang L paling banyak a + b. Khusus I abelian dan L/I berpanjang 2, batasnya adalah 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa keterpecahan ideal dan kuosiennya menjamin keterpecahan aljabar Lie, serta menghitung batas panjangnya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan surjektivitas pemetaan kuosien; • menempatkan tahap turunan di dalam I; • meneruskan penghitungan di dalam I.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan I ideal dalam L, panjang deret turunan I adalah a, dan panjang deret turunan L/I adalah b. Pemetaan kuosien q: L → L/I memenuhi q(L<sup>(r)</sup>) = (L/I)<sup>(r)</sup>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena (L/I)<sup>(b)</sup> = 0, gunakan kesamaan citra tahap turunan untuk memperoleh q(L<sup>(b)</sup>) = 0, jadi L<sup>(b)</sup> ⊆ I. Langkah 2: Turunkan b tahap lagi; dari L<sup>(b)</sup> ⊆ I diperoleh L<sup>(b+r)</sup> ⊆ I<sup>(r)</sup>. Langkah 3: Karena I<sup>(a)</sup> = 0, simpulkan L<sup>(a+b)</sup> = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika I abelian (a = 1) dan L/I memiliki panjang b = 2, maka L″ ⊆ I dan L‴ = [L″, L″] ⊆ [I, I] = 0, sehingga panjang L paling banyak 3. Contoh nyatanya ialah aljabar matriks segitiga atas 3×3 (b<sub>3</sub>) dengan I = ℚE<sub>13</sub> berdimensi 1 (panjang 1): kuosien b<sub>3</sub>/I berpanjang 2, sedangkan b<sub>3</sub>″ = ℚE<sub>13</sub> ≠ 0 dan b<sub>3</sub>‴ = 0, sehingga panjang b<sub>3</sub> tepat 3. Latihan: Jika panjang I paling banyak 2 dan panjang L/I paling banyak 3, berikan batas panjang L. (Kunci: paling banyak 5.)</p>
<h4>Batas Cakupan</h4>
<p>I harus merupakan ideal agar kuosien L/I terdefinisi sebagai aljabar Lie. Batas a + b adalah batas atas; panjang sebenarnya dapat lebih kecil apabila tahap nol tercapai lebih awal.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-09A, B30-09C; Pemakai: B30-09E; Orientasi: Menggabungkan keterpecahan kuosien dengan deret turunan di dalam ideal; Catatan: ID B30-09D; jumlah panjang merupakan batas atas, bukan selalu nilai tepat; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.1).</p>
</details>

<details>
<summary><h3>E. Sempurna tetapi tidak terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Aljabar Lie sempurna memenuhi [L,L] = L. Jika L tidak nol, deret turunannya tetap sama dengan L dan tidak mencapai nol. Contoh di atas ℚ adalah sl₂(ℚ), dengan basis h,e,f dan relasi [h,e] = 2e, [h,f] = −2f, [e,f] = h.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa bahwa sl₂(ℚ) sempurna dan menyimpulkan bahwa aljabar tersebut tidak terpecahkan.</p>
<h4>Poin bahasan</h4>
<p>• Menunjukkan setiap unsur basis berada dalam [L,L]; • mengenali deret turunan konstan; • membedakan keterpecahan dari sifat sempurna.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Lie L disebut sempurna jika [L,L] = L. Untuk sl₂(ℚ), gunakan relasi [h,e] = 2e, [h,f] = −2f, dan [e,f] = h. Karena 2 dapat dibagi di ℚ, e = [h,e]/2 dan f = −[h,f]/2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa apakah setiap unsur basis dapat ditulis sebagai braket atau kelipatan braket. Langkah 2: Dari relasi, dapatkan e,f,h ∈ [L,L], sehingga [L,L] = L. Langkah 3: Gunakan induksi untuk memperoleh L<sup>(r)</sup> = L bagi setiap r; karena L ≠ 0, deret tidak mencapai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sl₂(ℚ), e = [h,e]/2, f = −[h,f]/2, dan h = [e,f]. Maka rentang semua braket memuat basis h,e,f, sehingga [L,L] = L dan L tidak terpecahkan. Latihan: Jika L ≠ 0 memenuhi [L,L] = L, tentukan apakah deret turunannya mencapai nol. (Kunci: Tidak; induksi memberi L<sup>(r)</sup> = L untuk setiap r.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh sl₂ menggunakan medan ℚ yang berkarakteristik nol. Argumen pembagian dengan 2 tidak berlaku di medan berkarakteristik 2. Kesimpulan bahwa aljabar sempurna tidak terpecahkan mensyaratkan aljabar tersebut tidak nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-09A; Pemakai: B30-14D; Orientasi: Menyediakan contoh aljabar yang deret turunannya tidak pernah mencapai nol; Catatan: ID B30-09E; sifat sempurna berbeda dari keterpecahan dan menjadi pembanding bagi deret pusat bawah; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.1).</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Deret pusat bawah dan nilpotensi</h2></summary>
<p><strong>Catatan:</strong> Semua braket diambil dengan L. Deret pusat bawah membedakan nilpotensi dari keterpecahan. Definisikan γ<sub>1</sub> = L dan γ<sub>r+1</sub> = [L, γ<sub>r</sub>]. Aljabar bernilai kelas c jika γ<sub>c+1</sub> = 0 dan γ<sub>c</sub> ≠ 0. Aljabar nol secara konvensi berkelas 0.</p>

<details>
<summary><h3>A. Ideal deret pusat bawah</h3></summary>
<p><strong>Catatan:</strong> Untuk menentukan kelas, tunjukkan tahap terakhir yang tidak nol dan tahap sesudahnya yang nol. Pada aljabar matriks segitiga atas ketat 3 × 3, [E<sub>12</sub>, E<sub>23</sub>] = E<sub>13</sub> dan γ<sub>2</sub> = ℚE<sub>13</sub>, γ<sub>3</sub> = 0, sehingga kelasnya 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kelas nilpotensi dari deret pusat bawah dan membuktikan bahwa setiap γ<sub>r</sub> merupakan ideal.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung braket subruang; • menggunakan identitas Jacobi untuk membuktikan γ<sub>r</sub> ideal; • menghentikan perhitungan saat tahap bernilai nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret pusat bawah ditentukan secara berulang oleh γ<sub>1</sub> = L dan γ<sub>r+1</sub> = [L, γ<sub>r</sub>], dengan [U,V] rentang semua [u,v] untuk u ∈ U dan v ∈ V. Aljabar nilpoten jika γ<sub>r</sub> = 0 untuk suatu r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan γ<sub>1</sub> = L dan pilih basisnya. Langkah 2: Hitung semua braket [u,v] untuk u dalam basis L dan v dalam basis γ<sub>r</sub>, lalu ambil rentangnya sebagai γ<sub>r+1</sub>. Langkah 3: Cari c dengan γ<sub>c</sub> ≠ 0 dan γ<sub>c+1</sub> = 0; kelasnya c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk aljabar dengan basis E<sub>12</sub>, E<sub>23</sub>, E<sub>13</sub> dan satu-satunya braket basis tak nol [E<sub>12</sub>, E<sub>23</sub>] = E<sub>13</sub>, diperoleh γ<sub>2</sub> = ℚE<sub>13</sub> dan γ<sub>3</sub> = 0. Jadi kelasnya 2. Latihan: Jika semua braket di L bernilai nol dan L ≠ 0, tentukan kelasnya. (Kunci: γ<sub>2</sub> = 0, γ<sub>1</sub> ≠ 0, sehingga kelasnya 1.)</p>
<h4>Batas Cakupan</h4>
<p>Medan yang digunakan ialah ℚ atau ℂ dan ruang vektor berdimensi hingga. Braket harus memenuhi sifat bergantian dan identitas Jacobi. Keterpecahan saja tidak menjamin nilpotensi.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi braket dan ideal; Pemakai: B30-10B, B30-10C, B30-10D, B30-10E; Orientasi: Menyediakan perhitungan dasar deret pusat bawah; Catatan: ID B30-10A; bedakan nilpotensi dari keterpecahan. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.2).</p>
</details>

<details>
<summary><h3>B. Nilpoten mengakibatkan terpecahkan</h3></summary>
<p><strong>Catatan:</strong> Jika deret pusat bawah berakhir, deret turunan juga berakhir. Untuk aljabar Heisenberg H dengan [x,y] = z dan z sentral, γ<sub>2</sub> = ℚz serta γ<sub>3</sub> = 0. Peta braket Λ²H → H memiliki citra ℚz dan peringkat 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa aljabar Lie nilpoten adalah terpecahkan dan menghitung citra peta braket pada contoh H.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan L<sup>(r)</sup> ⊆ γ<sub>r+1</sub> dengan induksi; • menggunakan berakhirnya deret pusat bawah; • tidak memerlukan batas kelas optimal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret turunan didefinisikan oleh L<sup>(0)</sup> = L dan L<sup>(r+1)</sup> = [L<sup>(r)</sup>, L<sup>(r)</sup>]. Aljabar terpecahkan jika deret ini akhirnya bernilai nol. Hubungan yang digunakan ialah L<sup>(r)</sup> ⊆ γ<sub>r+1</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan L<sup>(0)</sup> = γ<sub>1</sub>. Langkah 2: Jika L<sup>(r)</sup> ⊆ γ<sub>r+1</sub>, maka [L<sup>(r)</sup>,L<sup>(r)</sup>] ⊆ [L,γ<sub>r+1</sub>] = γ<sub>r+2</sub>. Langkah 3: Induksi memberi inklusi untuk semua r; jika γ<sub>c+1</sub> = 0, maka L<sup>(c)</sup> = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada H dengan basis x,y,z dan [x,y] = z, braket lain antarbasis nol. Peta Λ²H → H mengirim x ∧ y ke z serta x ∧ z dan y ∧ z ke nol. Matriksnya memiliki satu entri tak nol, jadi peringkatnya 1 dan dim H′ = 1. Latihan: Jika γ<sub>4</sub> = 0, berikan batas tahap deret turunan yang pasti nol dari inklusi di atas. (Kunci: L<sup>(3)</sup> ⊆ γ<sub>4</sub> = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian memakai definisi deret pusat bawah dan deret turunan pada aljabar Lie. Hasil ini menyatakan implikasi dari nilpoten ke terpecahkan, bukan kebalikannya.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-10A; Pemakai: B30-10C, B30-10E; Orientasi: Menghubungkan deret pusat bawah dengan deret turunan; Catatan: ID B30-10B; keterpecahan tidak mengakibatkan nilpotensi. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.2).</p>
</details>

<details>
<summary><h3>C. Terpecahkan tetapi tidak nilpoten</h3></summary>
<p><strong>Catatan:</strong> Contoh pembeda ialah aljabar Borel 2 dimensi dengan [h,e] = e. Deret pusat bawah memenuhi γ<sub>2</sub> = ℚe dan γ<sub>r</sub> = ℚe untuk setiap r ≥ 2, sehingga tidak berakhir. Namun deret turunannya berakhir setelah satu tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan dengan perhitungan bahwa aljabar terpecahkan belum tentu nilpoten.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan [h,e] = e; • menghitung γ<sub>2</sub> dan tahap selanjutnya; • membandingkan deret pusat bawah dengan deret turunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil basis h,e dengan [h,e] = e dan [h,h] = [e,e] = 0. Deret pusat bawah ialah γ<sub>1</sub> = L, γ<sub>r+1</sub> = [L,γ<sub>r</sub>]. Deret turunan didefinisikan seperti pada B30-10B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung γ<sub>2</sub> = [L,L] = ℚe. Langkah 2: Gunakan [h,e] = e untuk memperoleh γ<sub>r+1</sub> = [L,ℚe] = ℚe bagi setiap r ≥ 2. Langkah 3: Hitung L′ = ℚe dan L″ = [ℚe,ℚe] = 0; simpulkan bahwa L terpecahkan tetapi tidak nilpoten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar tersebut, γ<sub>4</sub> = ℚe, jadi koefisien e dalam [h,e] tetap 1 pada setiap tahap. Sementara itu, L″ = 0. Latihan: Tentukan γ<sub>5</sub> dan L‴. (Kunci: γ<sub>5</sub> = ℚe dan L‴ = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menunjukkan kegagalan implikasi terbalik dari B30-10B. Kesimpulannya khusus bagi aljabar yang braketnya ditentukan di atas; tidak ada klaim klasifikasi umum.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-10A, B30-10B; Pemakai: B30-19B; Orientasi: Menyediakan contoh terpecahkan yang bukan nilpoten; Catatan: ID B30-10C; jangan menyimpulkan nilpotensi dari keterpecahan. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.2).</p>
</details>

<details>
<summary><h3>D. Pusat aljabar nilpoten</h3></summary>
<p><strong>Catatan:</strong> Jika L nilpoten tak nol dan γ<sub>c</sub> ialah tahap terakhir yang tak nol, maka [L,γ<sub>c</sub>] = γ<sub>c+1</sub> = 0. Jadi γ<sub>c</sub> terkandung dalam pusat L dan pusat L tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan pusat tak nol bagi aljabar nilpoten tak nol serta menghitung pusat aljabar matriks segitiga atas ketat U<sub>4</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Memilih γ<sub>c</sub> terakhir yang tak nol; • memakai [L,γ<sub>c</sub>] = 0; • mengenali γ<sub>c</sub> sebagai subruang pusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat Z(L) = {v ∈ L : [v,x] = 0 untuk setiap x ∈ L}. Jika γ<sub>c</sub> ≠ 0 dan γ<sub>c+1</sub> = 0, definisi deret pusat bawah memberi [L,γ<sub>c</sub>] = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Cari c terbesar sehingga γ<sub>c</sub> ≠ 0. Langkah 2: Dari γ<sub>c+1</sub> = [L,γ<sub>c</sub>] = 0, simpulkan setiap unsur γ<sub>c</sub> berbraket nol dengan semua unsur L. Langkah 3: Maka 0 ≠ γ<sub>c</sub> ⊆ Z(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada U<sub>4</sub> (matriks segitiga atas ketat 4×4 berdimensi 6), tahap terakhir deret pusat bawah yang tak nol ialah γ<sub>3</sub>(U<sub>4</sub>) = ℚE<sub>14</sub> karena γ<sub>4</sub>(U<sub>4</sub>) = 0. Untuk X = aE<sub>12</sub>+bE<sub>13</sub>+cE<sub>14</sub>+dE<sub>23</sub>+eE<sub>24</sub>+fE<sub>34</sub>, syarat [X,E<sub>12</sub>]=−dE<sub>13</sub>−eE<sub>14</sub>=0 memberi d=e=0, [X,E<sub>23</sub>]=aE<sub>13</sub>−fE<sub>24</sub>=0 memberi a=f=0, dan [X,E<sub>34</sub>]=bE<sub>14</sub>+dE<sub>24</sub>=0 (dengan d=0 dari langkah pertama) memberi b=0. Jadi Z(U<sub>4</sub>) = ℚE<sub>14</sub> = γ<sub>3</sub>(U<sub>4</sub>), berdimensi 1. Latihan: Jika γ<sub>c</sub> ≠ 0 dan γ<sub>c+1</sub> = 0, apa yang dapat disimpulkan tentang Z(L)? (Kunci: γ<sub>c</sub> ⊆ Z(L), sehingga Z(L) ≠ 0.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan pusat tak nol memerlukan nilpotensi dan L ≠ 0. Aljabar nol dikecualikan dari pernyataan tersebut karena pusatnya juga nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-10A; Pemakai: B30-19B; Orientasi: Menggunakan tahap terakhir deret pusat bawah untuk menemukan unsur sentral; Catatan: ID B30-10D; pusat diperoleh dari γ<sub>c</sub>, bukan dari keterpecahan saja. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.2).</p>
</details>

<details>
<summary><h3>E. Aljabar segitiga atas ketat</h3></summary>
<p><strong>Catatan:</strong> Pada aljabar matriks segitiga atas ketat n × n, komutator matriks satuan memenuhi [E<sub>ij</sub>, E<sub>kl</sub>] = δ<sub>jk</sub>E<sub>il</sub> − δ<sub>li</sub>E<sub>kj</sub>. Setiap braket tak nol menaikkan jarak indeks; aljabar ini nilpoten dengan kelas n − 1 untuk n ≥ 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung deret pusat bawah aljabar segitiga atas ketat dan menjelaskan batas kelas nilpotensinya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan hasil kali matriks satuan; • melacak jarak indeks; • memperoleh kelas n − 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>U<sub>n</sub> adalah aljabar matriks segitiga atas ketat n × n dengan braket komutator [A,B] = AB − BA. Matriks E<sub>ij</sub> memiliki 1 pada posisi (i,j) dan 0 di tempat lain, dengan i &lt; j.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan E<sub>ij</sub>E<sub>kl</sub> = δ<sub>jk</sub>E<sub>il</sub> untuk menghitung braket basis. Langkah 2: Kelompokkan E<sub>ij</sub> menurut jarak j − i; braket dengan U<sub>n</sub> menaikkan jarak sekurang-kurangnya satu. Langkah 3: Setelah n − 1 tahap, jarak yang mungkin habis, sedangkan E<sub>1n</sub> muncul pada tahap n − 1; kelasnya n − 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 3, [E<sub>12</sub>,E<sub>23</sub>] = E<sub>13</sub>, sehingga γ<sub>2</sub> = ℚE<sub>13</sub> dan γ<sub>3</sub> = 0. Kelasnya 2. Latihan: Tentukan kelas U<sub>4</sub>. (Kunci: γ<sub>2</sub> direntang E<sub>13</sub>, E<sub>24</sub>, E<sub>14</sub>; γ<sub>3</sub> = ℚE<sub>14</sub>; γ<sub>4</sub> = 0, sehingga kelasnya 3.)</p>
<h4>Batas Cakupan</h4>
<p>Ukuran matriks hingga dan n ≥ 2. Braket yang digunakan ialah komutator atas ℚ; klaim kelas n − 1 berlaku bagi seluruh aljabar segitiga atas ketat U<sub>n</sub>.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-10A, B30-10B; Pemakai: B30-10D; Orientasi: Memberikan keluarga konkret aljabar nilpoten dan menghitung kelasnya; Catatan: ID B30-10E; kelas ditentukan oleh tahap terakhir yang tak nol. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Aljabar Heisenberg sebagai contoh lengkap</h2></summary>
<p><strong>Catatan:</strong> Aljabar Heisenberg memperlihatkan bagaimana satu braket tak nol menentukan pusat, aljabar turunan, ideal, dan derivasi. Dalam bab ini, H memiliki basis x, y, z atas ℚ dengan [x, y] = z dan [x, z] = [y, z] = 0. Braket diperluas secara bilinear dan antisimetris. Batas bahasan: H berdimensi tiga; grup Heisenberg dan manifold tidak dibahas.</p>

<details>
<summary><h3>A. Identitas Jacobi pada aljabar Heisenberg</h3></summary>
<p><strong>Catatan:</strong> ID B30-11A; gunakan [x, y] = z dan sentralitas z untuk memeriksa identitas Jacobi. Untuk masukan (x, y, x), koefisien z dalam jumlah Jacobi adalah 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan nilai setiap suku Jacobi pada masukan (x, y, x), lalu memastikan jumlahnya nol.</p>
<h4>Poin bahasan</h4>
<p>• Braket [x, y] bernilai z; • braket dengan z bernilai nol; • identitas Jacobi berlaku pada masukan tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan J(a, b, c) = [a, [b, c]] + [b, [c, a]] + [c, [a, b]]. Pada H, [x, y] = z dan [z, H] = 0. Antisimetrisitas memberi [y, x] = −z dan [x, x] = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung [y, x] = −z dan [x, x] = 0. Langkah 2: Substitusikan ke J(x, y, x), sehingga J = [x, −z] + [y, 0] + [x, z]. Langkah 3: Gunakan [H, z] = 0 untuk memperoleh 0 + 0 + 0 = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: J(x, y, x) = [x, [y, x]] + [y, [x, x]] + [x, [x, y]] = [x, −z] + 0 + [x, z] = 0. Latihan: Hitung J(x, z, y). (Kunci: [x, [z, y]] + [z, [y, x]] + [y, [x, z]] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan di sini memakai relasi H yang dinyatakan. Identitas Jacobi harus diperiksa untuk semua masukan jika belum diketahui bahwa braket mendefinisikan aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Alat: Relasi braket dan sentralitas z; Pemakai: B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: Menetapkan identitas Jacobi sebelum pusat, aljabar turunan, ideal, dan derivasi dihitung; Catatan: ID B30-11A; seluruh perhitungan berlaku pada H dengan braket yang dinyatakan; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>B. Pusat dan aljabar turunan H</h3></summary>
<p><strong>Catatan:</strong> ID B30-11B; untuk v = ax + by + cz, berlaku [v, x] = −bz dan [v, y] = az. Karena a = b = 0 diperlukan agar v komutatif dengan x dan y, pusat H berdimensi satu. Aljabar turunan H juga sama dengan ℚz.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pusat dan aljabar turunan H melalui perhitungan koordinat terhadap basis x, y, z.</p>
<h4>Poin bahasan</h4>
<p>• Hitung braket v dengan x dan y; • tuntut kedua hasil nol; • bandingkan pusat dengan aljabar turunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat Z(H) = {v ∈ H : [v, H] = 0}. Aljabar turunan [H, H] adalah rentang semua braket [u, w], dengan u, w ∈ H. Tulis v = ax + by + cz untuk a, b, c ∈ ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung [v, x] = −bz dan [v, y] = az. Langkah 2: Karena z ≠ 0, persamaan [v, x] = [v, y] = 0 memberi a = b = 0, sehingga Z(H) = ℚz. Langkah 3: Semua braket merupakan kelipatan z dan [x, y] = z, jadi [H, H] = ℚz serta dimensi Z(H) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk v = 2x − 3y + 5z, diperoleh [v, x] = 3z dan [v, y] = 2z, sehingga v bukan anggota Z(H). Latihan: Tentukan Z(H) ∩ span(x + z, y + z). (Kunci: {0}, sebab sebuah kelipatan x + z hanya dapat berada di ℚz jika koefisiennya nol.)</p>
<h4>Batas Cakupan</h4>
<p>Koefisien berada di ℚ. Kesamaan Z(H) = [H, H] berlaku untuk H ini, bukan untuk setiap aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-11A dan relasi braket H; Pemakai: B30-11C, B30-11D, B30-11E; Orientasi: Hasil pusat dan aljabar turunan menjadi masukan untuk seri pusat bawah dan pemeriksaan ideal; Catatan: ID B30-11B; Z(H) = [H, H] = ℚz; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>C. Kenilpotenan H</h3></summary>
<p><strong>Catatan:</strong> ID B30-11C; seri pusat bawah H dimulai dengan γ<sub>1</sub>(H) = H dan γ<sub>2</sub>(H) = [H, H] = ℚz. Karena z sentral, γ<sub>3</sub>(H) = [H, ℚz] = 0. Dengan demikian, H nilpoten dengan kelas nilpotensi 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dua tahap pertama seri pusat bawah dan menentukan kelas nilpotensi H.</p>
<h4>Poin bahasan</h4>
<p>• γ<sub>2</sub>(H) = ℚz; • γ<sub>3</sub>(H) = 0; • γ<sub>2</sub>(H) tidak nol, sehingga kelasnya tepat 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Seri pusat bawah ditentukan oleh γ<sub>1</sub>(H) = H dan γ<sub>i+1</sub>(H) = [H, γ<sub>i</sub>(H)]. Kelas nilpotensi adalah bilangan c terkecil dengan γ<sub>c+1</sub>(H) = 0, jika γ<sub>c</sub>(H) ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung γ<sub>2</sub>(H) = [H, H] = ℚz, sebab [x, y] = z dan semua braket merupakan kelipatan z. Langkah 2: Hitung γ<sub>3</sub>(H) = [H, ℚz] = 0 karena z sentral. Langkah 3: Periksa γ<sub>2</sub>(H) ≠ 0; maka kelas nilpotensi H adalah 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: γ<sub>2</sub>(H) memuat z = [x, y], sehingga tidak nol; sentralitas z kemudian memberi γ<sub>3</sub>(H) = 0. Latihan: Untuk K = span(x, z), hitung [H, K]. (Kunci: [H, K] = ℚz, karena [y, x] = −z dan semua braket dengan z nol.)</p>
<h4>Batas Cakupan</h4>
<p>Karena z adalah vektor basis, z ≠ 0. Konvensi kelas untuk aljabar nol tidak diperlukan dalam contoh ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-11A dan B30-11B; Pemakai: B30-11D serta pembahasan kenilpotenan selanjutnya; Orientasi: Seri pusat bawah memperlihatkan bahwa braket berulang dengan H akhirnya lenyap; Catatan: ID B30-11C; γ<sub>2</sub>(H) = ℚz ≠ 0 dan γ<sub>3</sub>(H) = 0; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>D. Ideal pada aljabar Heisenberg</h3></summary>
<p><strong>Catatan:</strong> ID B30-11D; subruang I = ℚx + ℚz merupakan ideal H. Braket dengan x dan z tetap berada di I, termasuk [y, x] = −z. Dimensi I adalah dua, sedangkan kuosien H/I berdimensi satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa syarat ideal untuk I = span(x, z) dan menentukan dimensi kuosiennya.</p>
<h4>Poin bahasan</h4>
<p>• Uji braket dengan setiap vektor basis H; • pastikan hasil berada di I; • hitung dimensi kuosien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang I ⊆ H adalah ideal jika [H, I] ⊆ I. Di sini I = span(x, z), dengan x dan z bebas linear. Kuosien H/I memiliki kelas-kelas vektor modulo I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa [x, x] = 0, [y, x] = −z, dan [z, x] = 0; semua hasil berada di I. Langkah 2: Periksa [x, z] = [y, z] = [z, z] = 0; maka [H, I] ⊆ I. Langkah 3: Karena dimensi H = 3 dan dimensi I = 2, diperoleh dimensi H/I = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: I = span(x, z) adalah ideal, tetapi J = span(x + y) bukan ideal: [y, x + y] = −z ∉ J. Latihan: Apakah L = span(y, z) ideal H? (Kunci: Ya. Braket [x, y] = z berada di L, dan semua braket dengan z bernilai nol.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ideal menggunakan semua vektor basis H dan bilinearitas. Dimensi kuosien dihitung hanya setelah I terbukti sebagai ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-11A, B30-11B, dan B30-11C; Pemakai: pembahasan ideal dan kuosien; Orientasi: Contoh ini menghubungkan relasi braket dengan syarat tertutup terhadap tindakan H; Catatan: ID B30-11D; I = span(x, z) dan H/I berdimensi satu; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>E. Derivasi diagonal pada H</h3></summary>
<p><strong>Catatan:</strong> ID B30-11E; peta diagonal D yang memenuhi D(x) = x, D(y) = 2y, dan D(z) = 3z merupakan derivasi. Syarat derivasi pada [x, y] menetapkan koefisien z sebagai jumlah koefisien pada x dan y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa identitas derivasi untuk peta diagonal yang diberikan dan memperoleh syarat umum pada koefisiennya.</p>
<h4>Poin bahasan</h4>
<p>• Gunakan D([u, v]) = [D(u), v] + [u, D(v)]; • uji pasangan basis; • tentukan hubungan koefisien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator linear D: H → H disebut derivasi jika memenuhi identitas Leibniz untuk semua u, v ∈ H. Untuk peta diagonal, tulis D(x) = ax, D(y) = by, dan D(z) = cz, dengan a, b, c ∈ ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan identitas derivasi pada [x, y] = z, sehingga cz = [ax, y] + [x, by] = (a + b)z. Langkah 2: Karena z ≠ 0, simpulkan c = a + b. Langkah 3: Periksa pasangan (x, z), (y, z), dan pasangan basis berulang; kedua ruas bernilai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 1 dan b = 2, syaratnya c = 3; jadi D(x) = x, D(y) = 2y, D(z) = 3z memenuhi identitas derivasi. Latihan: Jika D(x) = 2x dan D(y) = −y, tentukan D(z) agar D menjadi derivasi diagonal. (Kunci: D(z) = z.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil syarat c = a + b berlaku untuk operator diagonal dalam basis x, y, z. Klasifikasi semua derivasi, termasuk yang tidak diagonal, tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-11A dan relasi [x, y] = z; Pemakai: pembahasan derivasi dan automorfisme aljabar Lie; Orientasi: Identitas Leibniz menerjemahkan relasi braket menjadi kendala pada peta linear; Catatan: ID B30-11E; derivasi diagonal tepat jika c = a + b; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Automorfisme Heisenberg secara aljabar</h2></summary>
<p><strong>Catatan:</strong> Aksi pada kuosien menentukan skala pusat, tetapi masih memungkinkan pergeseran pusat. Dalam bab ini, H memiliki basis x, y, z dengan [x, y] = z. Untuk A = ((a, b), (c, d)), tetapkan φ(x) = ax + cy + pz dan φ(y) = bx + dy + qz. Pembahasan ini terbatas pada uraian aljabar, bukan kajian grup Lie atau lipatan.</p>

<details>
<summary><h3>A. Citra pusat automorfisme</h3></summary>
<p><strong>Catatan:</strong> ID B30-12A; cocokkan skala pusat dengan determinan aksi pada kuosien Heisenberg. Untuk φ(x) = 2x, φ(y) = y, dan φ(z) = 2z, faktor skala pada pusat ℚz adalah 2 × 1 = 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan faktor skala automorfisme pada pusat ℚz dari data φ(x) = 2x, φ(y) = y, dan φ(z) = 2z.</p>
<h4>Poin bahasan</h4>
<p>• Pusat Z(H) = ℚz merupakan subruang karakteristik; • jika φ(z) = λz, maka λ ≠ 0; • gunakan pelestarian braket pembangkit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Automorfisme Heisenberg ialah pemetaan linear bijektif yang mempertahankan [x, y] = z. Aksi pada H/Z(H) dan aksi pada pusat saling terikat oleh pelestarian braket. Simbol φ menyatakan automorfisme H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis citra x, y, dan z, lalu hitung [φ(x), φ(y)]. Langkah 2: Gunakan [x, y] = z sehingga φ([x, y]) = φ(z), dan samakan kedua hasil. Langkah 3: Untuk data ini, [2x, y] = 2z, jadi faktor skala pusatnya 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan φ(x) = 2x, φ(y) = y, dan φ(z) = 2z, diperoleh [φ(x), φ(y)] = [2x, y] = 2z = φ(z). Pemetaan ini bijektif karena faktor skalanya pada basis x, y, z tidak nol. Latihan: Jika φ(x) = 3x, φ(y) = 2y, tentukan φ(z) yang diwajibkan oleh pelestarian braket (Kunci: φ(z) = 6z).</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan harus bijektif. Pelestarian pusat sebagai himpunan mengikuti dari sifat automorfisme, bukan dari linearitas saja. Skala pusat harus sama dengan determinan aksi pada kuosien.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-05A, B30-11B, B30-11E; Pemakai: B30-12B, B30-12C, B30-12D, B30-12E; Orientasi: Menyiapkan penentuan skala pusat melalui determinan aksi pada kuosien; Catatan: ID B30-12A; perhitungan [2x, y] = 2z menunjukkan kesesuaian skala pusat dengan determinan pada kuosien; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2) dan Bab 3 (§3.2).</p>

</details>
<details>
<summary><h3>B. Skala pusat dari determinan</h3></summary>
<p><strong>Catatan:</strong> ID B30-12B; aksi pada kuosien dengan matriks A menentukan skala pusat det(A). Untuk φ(x) = x + y dan φ(y) = 2x + 3y, koefisien z pada [φ(x), φ(y)] ialah 1 × 3 − 1 × 2 = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung koefisien z pada [φ(x), φ(y)] dan menghubungkannya dengan determinan matriks aksi pada kuosien.</p>
<h4>Poin bahasan</h4>
<p>• [φ(x), φ(y)] = (ad − bc)z; • bandingkan hasilnya dengan φ([x, y]); • skala pusat wajib sama dengan det(A).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tuliskan φ(x) = ax + cy + pz dan φ(y) = bx + dy + qz. Matriks aksi pada H/Z(H), dalam basis x + Z(H), y + Z(H), adalah A = ((a, b), (c, d)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Abaikan suku pusat pz dan qz karena z komutatif dengan semua unsur. Langkah 2: Kembangkan braket, sehingga [ax + cy, bx + dy] = (ad − bc)z. Langkah 3: Samakan dengan φ(z); pada data soal, koefisiennya 1 × 3 − 1 × 2 = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk φ(x) = x + y dan φ(y) = 2x + 3y, diperoleh [x + y, 2x + 3y] = 3z − 2z = z. Karena [x, y] = z, pelestarian braket mensyaratkan φ(z) = z. Latihan: Untuk φ(x) = 2x + y dan φ(y) = x + 2y, tentukan faktor skala pusat (Kunci: det(A) = 2 × 2 − 1 × 1 = 3, jadi φ(z) = 3z).</p>
<h4>Batas Cakupan</h4>
<p>Matriks A berukuran 2 × 2 dengan entri di ℚ. Penambahan komponen pusat pada citra x dan y tidak mengubah perhitungan braket. Automorfisme memerlukan det(A) ≠ 0.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-12A; Pemakai: B30-12C, B30-12D, B30-12E; Orientasi: Menetapkan hubungan determinan aksi pada kuosien dengan skala pusat; Catatan: ID B30-12B; contoh menghasilkan det(A) = 1 dan skala pusat 1; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2) dan Bab 3 (§3.2).</p>

</details>
<details>
<summary><h3>C. Kebebasan pergeseran pusat</h3></summary>
<p><strong>Catatan:</strong> ID B30-12C; suku pusat pada citra x dan y tidak mengubah braket keduanya. Untuk φ(x) = x + 5z, φ(y) = y − 2z, dan φ(z) = z, koefisien z pada [φ(x), φ(y)] adalah 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa bahwa pergeseran pusat pada citra pembangkit tidak mengubah braket dan dapat menentukan apakah pemetaan tersebut bijektif.</p>
<h4>Poin bahasan</h4>
<p>• Tambahkan pz dan qz pada citra x dan y; • braket dengan z bernilai nol; • tentukan kebalikan pemetaan melalui pembatalan pergeseran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran pusat adalah penambahan suku pz atau qz pada citra pembangkit, dengan p, q ∈ ℚ. Karena z berada di pusat, [z, x] = [z, y] = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan citra pembangkit ke dalam [φ(x), φ(y)]. Langkah 2: Hapus suku braket yang memuat z karena z pusat. Langkah 3: Periksa apakah hasilnya sama dengan φ(z), lalu uji kebalikan pemetaan; untuk data ini braketnya z dan pergeseran dibatalkan oleh −5z dan +2z.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan x ↦ x + 5z, y ↦ y − 2z, z ↦ z memenuhi [x + 5z, y − 2z] = [x, y] = z. Pemetaan ini bijektif; kebalikannya mengirim x ↦ x − 5z dan y ↦ y + 2z. Latihan: Jika x ↦ x + 3z, y ↦ y + 4z, z ↦ z, hitung [φ(x), φ(y)] (Kunci: [x + 3z, y + 4z] = [x, y] = z).</p>
<h4>Batas Cakupan</h4>
<p>Pada keluarga ini, aksi pada H/Z(H) adalah identitas. Pembatalan pergeseran yang dijelaskan berlaku untuk matriks aksi identitas, bukan rumus umum bagi setiap matriks A.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-12A, B30-12B; Pemakai: B30-12D, B30-12E; Orientasi: Memisahkan pengaruh komponen pusat dari aksi pada kuosien; Catatan: ID B30-12C; sifat [z, x] = [z, y] = 0 menjelaskan kebebasan memilih pergeseran; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2) dan Bab 3 (§3.2).</p>

</details>
<details>
<summary><h3>D. Matriks lengkap automorfisme</h3></summary>
<p><strong>Catatan:</strong> ID B30-12D; matriks aksi pada kuosien menentukan faktor skala pusat. Jika A = diag(2, 3), maka φ(z) = det(A)z = 6z. Matriks penuh juga memuat pergeseran pusat p dan q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun matriks penuh automorfisme dari aksi pada kuosien dan pergeseran pusat, serta menghitung determinannya.</p>
<h4>Poin bahasan</h4>
<p>• Kolom matriks memuat citra x, y, z; • skala citra z adalah det(A); • determinan matriks penuh adalah (det(A))².</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk φ(x) = ax + cy + pz dan φ(y) = bx + dy + qz, matriks dalam basis x, y, z ialah M = ((a, b, 0), (c, d, 0), (p, q, ad − bc)). Baris merepresentasikan koefisien x, y, z.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk A = ((a, b), (c, d)) dari bagian x dan y pada citra pembangkit. Langkah 2: Tetapkan φ(z) = (ad − bc)z agar braket terpelihara. Langkah 3: Hitung det(M) = (ad − bc)²; pemetaan merupakan automorfisme tepat ketika det(A) ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = diag(2, 3) dan p = q = 0, matriks penuh adalah diag(2, 3, 6). Determinannya 2 × 3 × 6 = 36 = (det(A))². Latihan: Jika A = ((1, 1), (0, 2)) dan p = q = 0, tentukan skala pusat dan determinan matriks penuh (Kunci: det(A) = 2, φ(z) = 2z, det(M) = 4).</p>
<h4>Batas Cakupan</h4>
<p>Entri A, p, dan q berada di ℚ. Syarat automorfisme adalah det(A) ≠ 0. Nilai p dan q bebas karena tidak mengubah determinan matriks penuh.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-12A, B30-12B, B30-12C; Pemakai: B30-12E; Orientasi: Merangkum syarat pelestarian braket dan kebijektifan dalam satu matriks; Catatan: ID B30-12D; bentuk segitiga blok memberi det(M) = (det(A))²; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2) dan Bab 3 (§3.2).</p>

</details>
<details>
<summary><h3>E. Aksi kuosien tidak setia</h3></summary>
<p><strong>Catatan:</strong> ID B30-12E; aksi pada kuosien dapat menjadi identitas meskipun automorfisme pada H bukan identitas. Untuk φ(x) = x + z, φ(y) = y, dan φ(z) = z, kelas φ(x) pada H/Z(H) adalah x + Z(H).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan automorfisme H dari pemetaan yang diinduksinya pada kuosien H/Z(H).</p>
<h4>Poin bahasan</h4>
<p>• Pilih pergeseran pusat tak nol; • hitung kelas citra pembangkit pada kuosien; • bedakan identitas pada kuosien dari identitas pada H.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan π: H → H/Z(H) adalah pemetaan kuosien. Karena z ∈ Z(H), berlaku π(x + z) = x + Z(H). Aksi pada kuosien disebut setia jika hanya automorfisme identitas yang bertindak sebagai identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan π pada citra setiap pembangkit. Langkah 2: Bandingkan kelas hasilnya dengan kelas pembangkit semula. Langkah 3: Periksa pemetaan pada H; di sini x + z ≠ x, sehingga aksinya pada H bukan identitas, walaupun aksi kuosiennya identitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk φ(x) = x + z, φ(y) = y, dan φ(z) = z, diperoleh π(φ(x)) = x + Z(H) serta π(φ(y)) = y + Z(H). Jadi pemetaan terinduksi adalah identitas, tetapi φ bukan identitas pada H. Latihan: Jika φ(x) = x + 4z, φ(y) = y, dan φ(z) = z, tentukan aksi terinduksi pada H/Z(H) (Kunci: identitas, sebab 4z ∈ Z(H)).</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini membahas automorfisme aljabar H dan aksi terinduksinya pada kuosien, bukan representasi adjoin H. Pergeseran pusat tidak terlihat setelah pemetaan ke kuosien.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-12A, B30-12B, B30-12C, B30-12D; Pemakai: kajian selanjutnya tentang aljabar Lie; Orientasi: Menunjukkan informasi yang hilang saat beralih dari H ke kuosiennya; Catatan: ID B30-12E; setiap pergeseran oleh unsur pusat lenyap di H/Z(H); Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2) dan Bab 3 (§3.2).</p>

</details>
</details>
<details>
<summary><h2>Bab 13: sl₂ dan perubahan karakteristik</h2></summary>
<p><strong>Catatan:</strong> Tiga relasi menentukan contoh utama. Medan dasar untuk hasil karakteristik nol adalah ℚ atau ℂ. Definisikan e = E<sub>12</sub>, f = E<sub>21</sub>, dan h = diag(1, −1); ketiganya membentang sl<sub>2</sub>. Argumen yang membagi dengan 2 mensyaratkan karakteristik bukan 2.</p>

<details>
<summary><h3>A. Tabel sl<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> ID B30-13A; relasi [h,e] = 2e, [h,f] = −2f, dan [e,f] = h memberi koefisien e pada [h,e] sebesar 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan koefisien e dalam [h,e] dan memeriksa relasi dasar sl<sub>2</sub>(ℚ).</p>
<h4>Poin bahasan</h4>
<p>• Menghitung tiga komutator basis. • Memeriksa komutator berlawanan urutan. • Memastikan hasil tetap berada dalam ruang matriks berjejak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>sl<sub>2</sub>(k) ialah ruang matriks 2 × 2 berjejak nol atas medan k, dengan braket [x,y] = xy − yx. Gunakan e = E<sub>12</sub>, f = E<sub>21</sub>, h = E<sub>11</sub> − E<sub>22</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung he − eh, hf − fh, dan ef − fe. Langkah 2: Tulis hasil masing-masing dalam basis (e,f,h). Langkah 3: Cocokkan hasil dengan 2e, −2f, dan h; jangan membagi dengan 2 jika karakteristik medan adalah 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: h e = e dan e h = −e, sehingga [h,e] = e − (−e) = 2e. Latihan: Hitung [h,f] dari matriks basis tersebut. (Kunci: [h,f] = −2f.)</p>
<h4>Batas Cakupan</h4>
<p>Medan k = ℚ atau ℂ untuk relasi dan argumen karakteristik nol. Identitas komutator berlaku lebih luas, tetapi kesimpulan yang memakai pembagian dengan 2 tidak berlaku pada karakteristik 2.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-02D; Pemakai: B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: Relasi ini menjadi dasar untuk pusat, ideal, dan pembahasan perubahan karakteristik; Catatan: Koefisien 2 pada [h,e] penting ketika membagi dengan 2; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §2.1) dan Bab II (§7.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2) dan Bab 3 (§3.3).</p>
</details>

<details>
<summary><h3>B. Pusat sl<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> ID B30-13B; di atas ℚ, unsur v = ae + bf + ch yang komutatif dengan e, f, dan h harus bernilai nol. Jadi dimensi pusat sl<sub>2</sub>(ℚ) adalah 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pusat sl<sub>2</sub>(ℚ) dengan menguji komutasi unsur umum terhadap basis.</p>
<h4>Poin bahasan</h4>
<p>• Menulis unsur umum v. • Menggunakan [v,h] untuk menentukan a dan b. • Menggunakan [v,e] untuk menentukan c.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat Z(g) adalah himpunan unsur yang berkomutasi dengan setiap unsur g. Ambil v = ae + bf + ch, dengan a,b,c ∈ ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung [v,h] = −2ae + 2bf dan samakan koefisiennya dengan nol. Langkah 2: Karena ℚ berkarakteristik nol, simpulkan a = b = 0. Langkah 3: Hitung [v,e] = [ch,e] = 2ce = 0; karena 2 ≠ 0 di ℚ dan e ≠ 0, simpulkan c = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika [v,h] = 0, maka −2a = 0 dan 2b = 0; jadi a = b = 0. Syarat [v,e] = 2ce = 0 kemudian memaksa c = 0. Latihan: Tentukan pusat untuk v = ae + bf + ch jika [v,h] = 0 dan [v,f] = 0. (Kunci: a = b = c = 0, sehingga Z(sl<sub>2</sub>(ℚ)) = {0}.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk sl<sub>2</sub>(ℚ) atau sl<sub>2</sub>(ℂ). Pada karakteristik 2, koefisien 2 lenyap sehingga pembuktian ini tidak berlaku.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-13A; Pemakai: B30-13C, B30-13E, B30-13F; Orientasi: Perhitungan pusat menjadi pembanding bagi ideal dan contoh karakteristik 2; Catatan: Kesimpulan bahwa pusatnya nol bergantung pada karakteristik nol; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §2.1) dan Bab II (§7.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2) dan Bab 3 (§3.3).</p>
</details>

<details>
<summary><h3>C. Ideal sl<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> ID B30-13C; sl<sub>2</sub>(ℚ) tidak memiliki ideal tak nol sejati. Proyeksi polinomial terhadap ruang eigen ad<sub>h</sub>, disusul relasi komutator, menunjukkan bahwa ideal tak nol memuat seluruh basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa setiap ideal tak nol sl<sub>2</sub>(ℚ) sama dengan sl<sub>2</sub>(ℚ).</p>
<h4>Poin bahasan</h4>
<p>• Nilai eigen ad<sub>h</sub> adalah 2, −2, dan 0. • Proyeksi polinomial memisahkan komponen basis. • Komutator membangkitkan seluruh basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal I ⊆ g memenuhi [g,I] ⊆ I. Untuk sl<sub>2</sub>(ℚ), ad<sub>h</sub>(x) = [h,x], dengan nilai eigen pada e,f,h masing-masing 2, −2,0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil x ≠ 0 dalam ideal I dan uraikan x = ae + bf + ch. Langkah 2: Terapkan polinomial dalam ad<sub>h</sub> yang memisahkan nilai eigen 2, −2, dan 0; karena nilai-nilai ini berbeda di ℚ, I memuat setidaknya satu komponen basis tak nol. Langkah 3: Gunakan [e,f] = h, [h,e] = 2e, dan [h,f] = −2f untuk memperoleh e, f, h di dalam I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika e ∈ I, maka [f,e] = −h ∈ I; kemudian [f,h] = 2f ∈ I. Karena 2 dapat dibagi di ℚ, f ∈ I, sehingga I = sl<sub>2</sub>(ℚ). Latihan: Jika h ∈ I, tunjukkan bahwa e,f ∈ I. (Kunci: [e,h] = −2e dan [f,h] = 2f; pembagian dengan 2 memberi e,f ∈ I.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen pemisahan nilai eigen dan pembagian dengan 2 menggunakan karakteristik nol. Bukti ini tidak menggolongkan ideal pada medan berkarakteristik positif.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-13A, B30-13B; Pemakai: B30-13E, B30-13F; Orientasi: Hasil ini menunjukkan kesederhanaan sl<sub>2</sub> pada karakteristik nol dan batas penerapannya; Catatan: Proyeksi polinomial memerlukan nilai eigen yang berbeda di medan dasar; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §2.1) dan Bab II (§7.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2) dan Bab 3 (§3.3).</p>
</details>

<details>
<summary><h3>D. Ruang berjejak nol bukan subaljabar asosiatif</h3></summary>
<p><strong>Catatan:</strong> ID B30-13D; sl<sub>2</sub>(ℚ) tertutup terhadap braket komutator, tetapi tidak terhadap perkalian matriks. Untuk h = diag(1,−1), diperoleh h² = I<sub>2</sub> dengan jejak 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan ketertutupan terhadap braket Lie dari ketertutupan terhadap perkalian matriks.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung h². • Menghitung jejak hasil. • Menyimpulkan bahwa hasil kali tidak selalu berada di sl<sub>2</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>sl<sub>2</sub>(ℚ) adalah ruang matriks berjejak nol, dengan braket [x,y] = xy − yx. I<sub>2</sub> menyatakan matriks identitas berukuran dua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kuadratkan h = diag(1,−1) secara entri. Langkah 2: Dapatkan h² = diag(1,1) = I<sub>2</sub>. Langkah 3: Hitung tr(h²) = 1 + 1 = 2, sehingga h² ∉ sl<sub>2</sub>(ℚ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: h berada di sl<sub>2</sub>(ℚ), sebab tr(h) = 1 − 1 = 0, tetapi h² = I<sub>2</sub> tidak berada di sl<sub>2</sub>(ℚ), sebab tr(I<sub>2</sub>) = 2. Latihan: Hitung tr(e²) untuk e = E<sub>12</sub>. (Kunci: e² = 0, sehingga tr(e²) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini membedakan subaljabar Lie dari subaljabar asosiatif. Ketertutupan terhadap braket tidak menyiratkan ketertutupan terhadap perkalian matriks.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-13A; Pemakai: B30-14C; Orientasi: Contoh ini menguji operasi matriks yang berbeda dari braket Lie; Catatan: Jejak kuadrat h sama dengan 2 di ℚ; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §2.1) dan Bab II (§7.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2) dan Bab 3 (§3.3).</p>
</details>

<details>
<summary><h3>E. Perbandingan karakteristik 2</h3></summary>
<p><strong>Catatan:</strong> ID B30-13E; di medan 𝔽<sub>2</sub>, matriks I<sub>2</sub> berjejak nol karena 1 + 1 = 0. Matriks ini komutatif dengan semua matriks, sehingga pusat tidak nol dan kesederhanaan gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan secara konkret mengapa kesimpulan karakteristik nol tidak dapat dipindahkan begitu saja ke karakteristik 2.</p>
<h4>Poin bahasan</h4>
<p>• Syarat jejak nol berubah. • I<sub>2</sub> menjadi unsur sl<sub>2</sub>(𝔽<sub>2</sub>). • I<sub>2</sub> berada di pusat dan membentuk ideal sejati.</p>
<h4>Definisi &amp; notasi</h4>
<p>𝔽<sub>2</sub> ialah medan dengan 1 + 1 = 0. sl<sub>2</sub>(𝔽<sub>2</sub>) terdiri atas matriks 2 × 2 berjejak nol dengan braket xy − yx.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung tr(I<sub>2</sub>) = 1 + 1 = 0 di 𝔽<sub>2</sub>. Langkah 2: Untuk setiap x, hitung [I<sub>2</sub>,x] = I<sub>2</sub>x − xI<sub>2</sub> = 0. Langkah 3: Pastikan I<sub>2</sub> ≠ 0; maka pusat dan ideal yang direntangnya tidak nol, tetapi bukan seluruh sl<sub>2</sub>(𝔽<sub>2</sub>).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: e = E<sub>12</sub> dan f = E<sub>21</sub> berjejak nol, sedangkan [e,f] = diag(1,−1) = I<sub>2</sub> di 𝔽<sub>2</sub>. Latihan: Hitung dimensi ruang matriks berjejak nol berukuran 2 × 2 di 𝔽<sub>2</sub>. (Kunci: Matriksnya berbentuk [[a,b],[c,a]], dengan a,b,c ∈ 𝔽<sub>2</sub>; dimensinya 3.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada 𝔽<sub>2</sub>. Relasi [h,e] = 2e dan argumen yang membagi dengan 2 tidak dapat digunakan seperti pada karakteristik nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-13A, B30-13B, B30-13C; Pemakai: B30-17E; Orientasi: Contoh ini menandai kegagalan kesimpulan kesederhanaan saat karakteristik berubah; Catatan: I<sub>2</sub> tidak nol, berjejak nol, dan berada di pusat; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §2.1) dan Bab II (§7.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2) dan Bab 3 (§3.3).</p>
</details>

<details>
<summary><h3>F. Berkas uji koefisien struktur sl<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> ID B30-13F; tabel komutator memberi ad<sub>h</sub>(e) = [h,e] = 2e. Matriks operator harus dibaca dengan basis berurutan (e,f,h).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks operator ad<sub>e</sub>, ad<sub>f</sub>, dan ad<sub>h</sub>, lalu memeriksa hubungan komutatornya.</p>
<h4>Poin bahasan</h4>
<p>• Menyusun kolom dari citra setiap vektor basis. • Menghitung komutator operator. • Membandingkan hasil dengan ad<sub>h</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>ad<sub>x</sub>(y) = [x,y]. Gunakan basis (e,f,h) pada sl<sub>2</sub>(ℚ) dan konvensi bahwa citra vektor basis menjadi kolom matriks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung citra e,f,h di bawah setiap ad<sub>x</sub> memakai tiga relasi dasar. Langkah 2: Susun citra itu sebagai kolom dalam urutan basis (e,f,h). Langkah 3: Kalikan matriks untuk memeriksa [ad<sub>e</sub>,ad<sub>f</sub>] = ad<sub>e</sub>ad<sub>f</sub> − ad<sub>f</sub>ad<sub>e</sub> = ad<sub>h</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ad<sub>h</sub> = diag(2,−2,0). Untuk ad<sub>e</sub>, citra (e,f,h) adalah (0,h,−2e), sehingga matriksnya [[0,0,−2],[0,0,0],[0,1,0]]. Latihan: Tuliskan matriks ad<sub>f</sub> dalam basis yang sama. (Kunci: Citra (e,f,h) adalah (−h,0,2f), sehingga matriksnya [[0,0,0],[0,0,2],[−1,0,0]].)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai ℚ dan basis berurutan (e,f,h). Perubahan urutan basis mengubah matriks representasi operator, tetapi tidak mengubah hubungan komutatornya.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-05E, B30-13A, B30-13B, B30-13C; Pemakai: Bab representasi Lie dasar; Orientasi: Matriks ad menjadi contoh representasi melalui komutator; Catatan: Koefisien dan tanda mengikuti urutan basis (e,f,h); Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.2, §2.1) dan Bab II (§7.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.2) dan Bab 3 (§3.3).</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Representasi Lie dasar</h2></summary>
<p><strong>Catatan:</strong> Representasi Lie adalah pemetaan linear ρ:L→gl(V) yang memenuhi ρ([x,y])=ρ(x)ρ(y)−ρ(y)ρ(x). Syarat ini menjaga braket sebagai komutator operator, bukan perkalian asosiatif. Bab ini membahas aksi pada ruang vektor, representasi trivial dan natural, aksi satu dimensi, serta pemeta yang menghormati aksi.</p>

<details>
<summary><h3>A. Aksi pada vektor</h3></summary>
<p><strong>Catatan:</strong> ID B30-14A; untuk ρ(h)=diag(1,−1) dan ρ(e)=E<sub>12</sub> pada ℚ², komutator [ρ(h),ρ(e)]=2E<sub>12</sub>. Koefisien E<sub>12</sub> bernilai 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan komutator operator dari matriks yang diberikan dan menghubungkannya dengan aksi Lie pada vektor.</p>
<h4>Poin bahasan</h4>
<p>• Menulis x·v=ρ(x)v. • Menurunkan [x,y]·v=x·(y·v)−y·(x·v). • Memeriksa bahwa pemetaan mempertahankan braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi ρ:L→End(V) ialah pemetaan linear dengan ρ([x,y])=[ρ(x),ρ(y)]. Di sini End(V) menyatakan operator linear pada V, dan x·v=ρ(x)(v).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan matriks A=ρ(h)=diag(1,−1) dan B=ρ(e)=E<sub>12</sub>. Langkah 2: Hitung AB=E<sub>12</sub> dan BA=−E<sub>12</sub>. Langkah 3: Kurangkan, sehingga [A,B]=AB−BA=2E<sub>12</sub>, lalu bandingkan dengan ρ([h,e]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari matriks di atas, [A,B]=2E<sub>12</sub>, sehingga koefisien E<sub>12</sub> adalah 2. Latihan: Jika A=diag(1,−1) dan C=E<sub>21</sub>, hitung [A,C]. (Kunci: −2E<sub>21</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Ambil medan ℚ atau ℂ dan ruang vektor berdimensi hingga. Braket harus memenuhi sifat bergantian dan identitas Jacobi. Operator ρ(x) tidak diwajibkan dapat dibalik.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-07E; Pemakai: B30-14B, B30-14C, B30-14D, B30-14E; Orientasi: Dasar untuk memeriksa aksi dan komutator operator; Catatan: ID B30-14A; gunakan identitas representasi untuk menguji relasi pada subbab berikutnya; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.1–§6.2).</p>
</details>

<details>
<summary><h3>B. Representasi trivial</h3></summary>
<p><strong>Catatan:</strong> ID B30-14B; representasi trivial mengirim setiap x∈L ke operator nol. Pada V=ℚ², jejak ρ(x)=0, dan setiap subruang V tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali representasi trivial dan memeriksa bahwa pemetaan tersebut memenuhi relasi Lie.</p>
<h4>Poin bahasan</h4>
<p>• Semua unsur dipetakan ke operator nol. • Komutatornya nol. • Setiap subruang bersifat invarian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada ruang vektor V, representasi trivial ditetapkan oleh ρ(x)=0 untuk setiap x∈L. Maka ρ([x,y])=0=[ρ(x),ρ(y)].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil sembarang x,y∈L dan tetapkan ρ(x)=ρ(y)=0. Langkah 2: Hitung [ρ(x),ρ(y)]=0·0−0·0=0. Langkah 3: Bandingkan dengan ρ([x,y])=0; untuk V=ℚ², hitung tr(ρ(x))=0+0=0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada V=ℚ², ρ(x)=0 untuk semua x. Kedua vektor basis dan setiap garis melalui titik asal invarian; jejak tiap operator adalah 0. Latihan: Tentukan dimensi kernel ρ jika ρ:L→End(ℚ²) trivial. (Kunci: dimensi kernel sebagai pemetaan linear adalah dimensi L.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan tentang semua subruang invarian berlaku untuk aksi trivial. Representasi umum dapat memiliki subruang yang tidak invarian. Tidak disyaratkan bahwa dimensi V positif.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-07E, B30-14A; Pemakai: B30-14E; Orientasi: Contoh dasar untuk menguji aksi dan pemetaan yang menghormati aksi; Catatan: ID B30-14B; semua operator nol, sehingga setiap subruang dipertahankan; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.1–§6.2).</p>
</details>

<details>
<summary><h3>C. Representasi alami sl<sub>2</sub></h3></summary>
<p><strong>Catatan:</strong> ID B30-14C; representasi natural sl₂ pada ℚ² memakai matriks jejak nol. Dengan e=E<sub>12</sub>, f=E<sub>21</sub>, dan h=diag(1,−1), berlaku [h,e]=2e, [h,f]=−2f, [e,f]=h.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung aksi pembangkit sl₂ pada basis standar dan memeriksa relasi Lie-nya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan matriks 2×2. • Menguji tiga relasi pembangkit. • Menghitung aksi e dan f pada basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>sl₂(ℚ) adalah aljabar Lie matriks 2×2 berjejak nol. Representasi natural mengirim setiap matriks ke operator yang sama pada ℚ². Untuk basis u₁=(1,0), u₂=(0,1), e(u₂)=u₁ dan f(u₁)=u₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan e=E<sub>12</sub>, f=E<sub>21</sub>, h=diag(1,−1). Langkah 2: Hitung [h,e]=2E<sub>12</sub>, [h,f]=−2E<sub>21</sub>, dan [e,f]=diag(1,−1). Langkah 3: Cocokkan hasil dengan 2e, −2f, dan h; hitung aksi matriks pada u₁,u₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: e(u₂)=E<sub>12</sub>(0,1)=(1,0)=u₁, sedangkan e(u₁)=0. Latihan: Hitung f(u₂) dan h(u₂). (Kunci: f(u₂)=0 dan h(u₂)=−u₂.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan berlaku pada ℚ² untuk aljabar sl₂(ℚ). Representasi ini setia karena pemetaan matriks ke operator pada ruang yang sama injektif. Hasil tidak mencakup klasifikasi representasi berdimensi lebih tinggi.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-13D, B30-14A; Pemakai: B30-14D, B30-14E; Orientasi: Contoh konkret untuk menguji relasi dan aksi; Catatan: ID B30-14C; matriks pembangkit memenuhi relasi sl₂ dan bertindak pada basis standar; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.1–§6.2).</p>
</details>

<details>
<summary><h3>D. Aksi Lie satu dimensi</h3></summary>
<p><strong>Catatan:</strong> ID B30-14D; pada ruang berdimensi satu, operator merupakan skalar sehingga semua komutatornya nol. Untuk sl₂(ℚ), relasi [h,e]=2e memaksa ρ(e)=0; relasi [h,f]=−2f dan [e,f]=h kemudian memaksa ρ(f)=ρ(h)=0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa setiap representasi satu dimensi sl₂(ℚ) adalah trivial.</p>
<h4>Poin bahasan</h4>
<p>• Komutator skalar bernilai nol. • Aksi lenyap pada aljabar turunan. • sl₂ sama dengan aljabar turunannya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ruang satu dimensi, End(V) dapat diidentifikasi dengan ℚ. Representasi ρ:L→ℚ harus memenuhi ρ([x,y])=0, sebab perkalian skalar komutatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan ρ pada [h,e]=2e dan gunakan komutativitas skalar, sehingga 0=2ρ(e). Langkah 2: Karena 2≠0 di ℚ, simpulkan ρ(e)=0; dari [h,f]=−2f diperoleh ρ(f)=0. Langkah 3: Gunakan [e,f]=h untuk memperoleh ρ(h)=0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika ρ:sl₂(ℚ)→ℚ, maka ρ([h,e])=0=2ρ(e), sehingga ρ(e)=0; dua relasi lain memberi ρ(f)=ρ(h)=0. Latihan: Untuk aljabar Lie abelian L, apakah setiap pemetaan linear ρ:L→ℚ memenuhi syarat representasi? (Kunci: Ya, semua braket di L dan semua komutator skalar bernilai nol.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memakai medan ℚ, khususnya 2≠0, serta relasi pembangkit sl₂. Untuk medan berkarakteristik 2, kesimpulan tidak mengikuti langkah tersebut.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-09E, B30-14A, B30-14C; Pemakai: B30-14E; Orientasi: Menghubungkan relasi Lie dengan batasan dimensi representasi; Catatan: ID B30-14D; pembagian oleh 2 sah di ℚ dan ketiga pembangkit dipetakan ke nol; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.1–§6.2).</p>
</details>

<details>
<summary><h3>E. Pemetaan penghubung Lie</h3></summary>
<p><strong>Catatan:</strong> ID B30-14E; pemetaan penghubung T:V→W antara representasi ρ dan σ memenuhi Tρ(x)=σ(x)T untuk setiap x∈L. Untuk representasi natural sl₂ pada ℚ², pemetaan yang komutatif dengan h,e,f hanya berupa kelipatan identitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan semua pemetaan linear T:ℚ²→ℚ² yang memenuhi Tρ(x)=ρ(x)T untuk x=h,e,f.</p>
<h4>Poin bahasan</h4>
<p>• Menyusun syarat komutasi dengan pembangkit. • Menyelesaikan persamaan pada entri matriks. • Mengaitkan kernel dan citra dengan subruang invarian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan penghubung antara dua representasi memenuhi Tρ(x)=σ(x)T. Jika kedua representasi sama, syaratnya [T,ρ(x)]=0. Kernel dan citra pemetaan penghubung merupakan subruang invarian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis T=[[a,b],[c,d]] dan gunakan h=diag(1,−1); syarat Th=hT memberi b=c=0. Langkah 2: Dengan T=diag(a,d), gunakan Te=eT untuk memperoleh a=d. Langkah 3: Verifikasi Tf=fT; hasilnya T=aI, sehingga ruang pemetaan penghubung berdimensi 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: T=aI memenuhi Th=hT, Te=eT, dan Tf=fT untuk setiap a∈ℚ; semua pemetaan yang memenuhi ketiga syarat itu berbentuk demikian. Latihan: Tentukan semua matriks T yang memenuhi Th=hT saja. (Kunci: T=diag(a,d), dengan a,d∈ℚ; ruang solusinya berdimensi 2.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menggunakan representasi natural pada ℚ² dan syarat komutasi dengan tiga pembangkit. Kesimpulan bahwa setiap pemetaan penghubung adalah skalar tidak berlaku otomatis untuk pasangan representasi lain.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-14A, B30-14B, B30-14C, B30-14D; Pemakai: Kajian subrepresentasi dan pemetaan antarrepresentasi; Orientasi: Menerapkan aksi Lie untuk membatasi bentuk pemetaan linear; Catatan: ID B30-14E; penyelesaian persamaan memberi T=aI dan dimensi ruang solusi 1; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.1–§6.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Subrepresentasi, kuosien, dan dual Lie</h2></summary>
<p><strong>Catatan:</strong> Invariansi dan tanda minus memastikan representasi dual mempertahankan braket. Subruang W invarian jika ρ(x)W ⊆ W untuk setiap x ∈ L; aksi dual didefinisikan oleh ρ*(x)φ = −φ ∘ ρ(x). Batas bab: tanda minus pada aksi dual bukan invers grup untuk setiap x.</p>

<details>
<summary><h3>A. Subrepresentasi invarian</h3></summary>
<p><strong>Catatan:</strong> ID B30-15A; Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Dalam modul adjoint sl₂, jika [f,e] = −h dan W = ℚe, aksi f pada e menghasilkan −h, yang tidak berada di W.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah subruang merupakan subrepresentasi dan menentukan koefisien h yang muncul dari aksi f pada e.</p>
<h4>Poin bahasan</h4>
<p>• menguji generator L pada basis W; • menggunakan kelinieran untuk semua x ∈ L; • membedakan invariansi dari penutupan terhadap satu operator.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ: L → End(V), subruang W ⊆ V adalah subrepresentasi jika ρ(x)W ⊆ W untuk setiap x ∈ L. Cukup menguji basis L pada basis W karena aksi bersifat linear.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis L dan basis W, lalu hitung aksi setiap unsur basis L pada setiap unsur basis W. Langkah 2: Periksa apakah semua hasil berada di W. Langkah 3: Untuk [f,e] = −h dan W = ℚe, hitung ρ(f)e = [f,e] = −h; koefisien h adalah −1 dan hasilnya di luar W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada representasi adjoint sl₂, ambil W = ℚe. Karena ρ(f)e = −h dan h bukan kelipatan e, W tidak invarian. Latihan: Untuk W = ℚh, gunakan [e,h] = −2e. Apakah W invarian terhadap e? (Kunci: Tidak, sebab ρ(e)h = −2e ∉ ℚh.)</p>
<h4>Batas Cakupan</h4>
<p>Medan dasarnya adalah ℚ atau ℂ dan ruang vektornya berdimensi hingga. Braket harus memenuhi sifat bergantian dan identitas Jacobi. Aksi pada kelas kuosien hanya terdefinisi jika subruang yang dibagi merupakan subrepresentasi.</p>
<h4>Keterkaitan</h4>
<p>Alat: Pengujian invariansi dengan basis; Pemakai: B30-15B, B30-15C, B30-15D, B30-15E; Orientasi: Menetapkan syarat agar aksi pada kuosien terdefinisi; Catatan: ID B30-15A; invariansi diperiksa terhadap semua operator aksi. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1–§6.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.2–§6.3).</p>
</details>

<details>
<summary><h3>B. Representasi kuosien</h3></summary>
<p><strong>Catatan:</strong> ID B30-15B; Aksi kuosien harus bebas dari pilihan wakil. Untuk ruang representasi V berdimensi 3 dan subrepresentasi W = ℚe<sub>3</sub> berdimensi 1, dimensi V/W adalah 3 − 1 = 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk aksi pada kuosien dan menghitung dimensinya dengan memastikan subruang yang dibagi invarian.</p>
<h4>Poin bahasan</h4>
<p>• mendefinisikan aksi x·(v + W) = ρ(x)v + W; • menggunakan invariansi W; • memeriksa hubungan braket pada kelas kuosien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika W ⊆ V merupakan subrepresentasi, peta q: V → V/W mengirim v ke v + W. Aksi kuosien diberikan oleh x·(v + W) = ρ(x)v + W. Invariansi W menjamin definisi ini tidak bergantung pada wakil v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan ρ(x)W ⊆ W untuk setiap x ∈ L. Langkah 2: Tetapkan x·(v + W) = ρ(x)v + W dan periksa bahwa penggantian v dengan v + w, w ∈ W, tidak mengubah kelas hasil. Langkah 3: Jika dimensi V = 3 dan dimensi W = 1, hitung dimensi V/W = 3 − 1 = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan L = ℚt beraksi pada V = ℚ<sup>3</sup> (basis e<sub>1</sub>, e<sub>2</sub>, e<sub>3</sub>) melalui ρ(t)(e<sub>1</sub>) = e<sub>2</sub>, ρ(t)(e<sub>2</sub>) = 0, dan ρ(t)(e<sub>3</sub>) = 0. Subruang W = ℚe<sub>3</sub> invarian karena ρ(t)(W) = {0} ⊆ W, sehingga V/W memiliki basis e<sub>1</sub> + W, e<sub>2</sub> + W berdimensi 2 dengan aksi kuosien t·(e<sub>1</sub> + W) = e<sub>2</sub> + W dan t·(e<sub>2</sub> + W) = 0 + W. Latihan: Untuk ruang representasi V dengan dimensi 5 dan subrepresentasi W berdimensi 2, tentukan dimensi V/W. (Kunci: 5 − 2 = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kuosien ruang vektor oleh subrepresentasi dan aksi Lie yang terinduksi. Tanpa invariansi, rumus aksi kelas kuosien tidak terdefinisi dengan baik.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-15A; Pemakai: B30-15C, B30-15D; Orientasi: Menggunakan subrepresentasi untuk membentuk aksi kuosien; Catatan: ID B30-15B; rumus aksi pada kelas kuosien bergantung pada invariansi subruang. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1–§6.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.2–§6.3).</p>
</details>

<details>
<summary><h3>C. Aksi Lie pada jumlah langsung</h3></summary>
<p><strong>Catatan:</strong> ID B30-15C; Aksi pada jumlah langsung bekerja terpisah di setiap komponen. Jumlah langsung ruang trivial berdimensi 1 dan representasi alami sl₂ berdimensi 2 berdimensi 1 + 2 = 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk representasi jumlah langsung, menuliskan aksi per komponen, dan menghitung dimensinya.</p>
<h4>Poin bahasan</h4>
<p>• membentuk matriks blok diagonal; • memeriksa braket pada setiap blok; • mengenali setiap komponen sebagai subrepresentasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V dan σ pada W, aksi jumlah langsung pada V ⊕ W didefinisikan oleh (ρ ⊕ σ)(x)(v,w) = (ρ(x)v, σ(x)w). Dalam basis gabungan, matriks aksinya berbentuk blok diagonal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis pada kedua ruang dan bentuk basis gabungan V ⊕ W. Langkah 2: Untuk setiap x ∈ L, susun matriks aksi dengan blok ρ(x) dan σ(x), lalu verifikasi hubungan braket pada tiap blok. Langkah 3: Jumlahkan dimensi komponen; untuk ℚ ⊕ ℚ², diperoleh 1 + 2 = 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil sl₂ bertindak trivial pada ℚ dan secara alami pada ℚ². Pada ℚ ⊕ ℚ², matriks aksi setiap x berbentuk diag(0, ρ<sub>nat</sub>(x)); dimensinya 3. Latihan: Jika dimensi V = 2 dan dimensi W = 4, tentukan dimensi V ⊕ W. (Kunci: 2 + 4 = 6.)</p>
<h4>Batas Cakupan</h4>
<p>Jumlah langsung yang dibahas memiliki dua komponen dan aksi pada setiap komponen sudah merupakan representasi. Pembahasan tidak mengasumsikan bahwa setiap representasi dapat diuraikan sebagai jumlah langsung.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-15A; Pemakai: B30-15D, B30-15E; Orientasi: Menggabungkan representasi dengan aksi per komponen; Catatan: ID B30-15C; setiap blok harus memenuhi hubungan braket Lie. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1–§6.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.2–§6.3).</p>
</details>

<details>
<summary><h3>D. Tanda pada dual Lie</h3></summary>
<p><strong>Catatan:</strong> ID B30-15D; Aksi dual memakai tanda minus: ρ*(x)φ = −φ ∘ ρ(x). Pada ρ(h) = diag(1,−1), matriks dual adalah −ρ(h)ᵀ = diag(−1,1), sehingga koefisien φ₁ pada h·φ₁ adalah −1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung aksi dual dan memahami alasan tanda minus diperlukan agar ρ* merupakan representasi Lie.</p>
<h4>Poin bahasan</h4>
<p>• mengubah aksi pada ruang dual menjadi matriks −ρ(x)ᵀ; • menghitung komutator matriks dual; • memverifikasi hubungan braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang dual V* berisi fungsional linear φ: V → k. Aksi dual didefinisikan dengan (ρ*(x)φ)(v) = −φ(ρ(x)v). Dalam basis dual, matriks aksi ialah −ρ(x)ᵀ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk matriks A = ρ(x) pada V. Langkah 2: Hitung matriks dual −Aᵀ dan terapkan pada basis dual. Langkah 3: Verifikasi [ρ*(x), ρ*(y)] = ρ*([x,y]); tanda minus mengimbangi pembalikan urutan akibat transpose.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika ρ(h) = diag(1,−1), maka ρ*(h) = diag(−1,1). Jadi h·φ₁ = −φ₁. Latihan: Jika ρ(h) = diag(2,0), tentukan matriks aksi dual. (Kunci: −ρ(h)ᵀ = diag(−2,0).)</p>
<h4>Batas Cakupan</h4>
<p>Rumus matriks berlaku pada basis berhingga dan basis dual yang bersesuaian. Aksi dual menggunakan transpose dan tanda minus, bukan invers matriks. Sifat representasi diperoleh dari hubungan braket.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-15A, B30-15B; Pemakai: B30-15E; Orientasi: Memindahkan aksi Lie ke ruang dual; Catatan: ID B30-15D; tanda minus diperlukan karena transpose membalik urutan perkalian matriks. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1–§6.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.2–§6.3).</p>
</details>

<details>
<summary><h3>E. Tak tereduksi dan tak teruraikan</h3></summary>
<p><strong>Catatan:</strong> ID B30-15E; Untuk L = ℚx dengan ρ(x) = J₂ = [[0,1],[0,0]], garis ℚe₁ invarian karena J₂e₁ = 0. Modul ini tereduksi, tetapi tak teruraikan sebagai jumlah langsung dua subrepresentasi tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan representasi tak tereduksi dari representasi tak teruraikan dan menguji invariansi pada contoh matriks Jordan.</p>
<h4>Poin bahasan</h4>
<p>• tak tereduksi berarti tidak memiliki subrepresentasi sejati tak nol; • tak teruraikan berarti tidak dapat dipecah sebagai jumlah langsung subrepresentasi tak nol; • membedakan kedua sifat melalui aksi Jordan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi disebut tak tereduksi jika subrepresentasi yang dimilikinya hanya 0 dan V. Representasi disebut tak teruraikan jika tidak dapat ditulis sebagai jumlah langsung dua subrepresentasi tak nol. Sifat tak teruraikan tidak mengharuskan representasi tak tereduksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk calon W, hitung ρ(x) pada setiap vektor basis W. Langkah 2: Pastikan hasilnya berada di W untuk setiap x dalam basis L. Langkah 3: Cari subrepresentasi sejati tak nol untuk menguji ketaktereduksian, lalu uji apakah ada komplemen invarian untuk menguji keteruraian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ² dengan ρ(x) = J₂, subruang ℚe₁ invarian karena J₂e₁ = 0, sehingga representasi tereduksi. Garis invarian lain yang mungkin menjadi komplemen harus dibangkitkan v = ae₁ + be₂ dengan b ≠ 0, tetapi J₂v = be₁ tidak searah dengan v. Maka tidak ada komplemen invarian dan representasi tak teruraikan. Latihan: Untuk aksi nol pada ℚ², apakah representasi tak tereduksi? (Kunci: Tidak; setiap garis merupakan subrepresentasi sejati tak nol.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai satu operator nilpoten pada ruang berdimensi dua. Kesimpulan tentang tak teruraikan dibuktikan dengan meniadakan semua garis invarian yang dapat menjadi komplemen bagi ℚe₁.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-15A, B30-15B, B30-15C; Pemakai: B31-07E; Orientasi: Menguji struktur internal representasi dan kemungkinan pemecahan; Catatan: ID B30-15E; tak tereduksi dan tak teruraikan merupakan sifat yang berbeda. Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1–§6.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.2–§6.3).</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Tensor dan Hom representasi Lie</h2></summary>
<p><strong>Catatan:</strong> Aksi Lie pada tensor menjumlahkan aksi di setiap faktor, berbeda dari aksi tensor pada grup. Definisi bab: ρ<sub>V⊗W</sub>(x)=ρ<sub>V</sub>(x)⊗I+I⊗ρ<sub>W</sub>(x), sedangkan x·T=σ(x)T−Tρ(x) pada Hom(V,W). Aljabar tensor dari Buku 29 menjadi bekal dan tidak dibangun ulang.</p>

<details>
<summary><h3>A. Aksi Lie diagonal pada tensor</h3></summary>
<p><strong>Catatan:</strong> Jumlahkan aksi pada setiap faktor tensor dan pertahankan urutan faktor. Jika h(e<sub>1</sub>)=e<sub>1</sub>, maka aksi T<sub>h</sub>=h⊗I+I⊗h pada e<sub>1</sub>⊗e<sub>1</sub> menghasilkan 2e<sub>1</sub>⊗e<sub>1</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan nilai eigen aksi Lie diagonal pada tensor murni dengan menjumlahkan nilai eigen faktor.</p>
<h4>Poin bahasan</h4>
<p>• Menerapkan x pada tiap faktor; • memeriksa bahwa definisi turun ke tensor; • menuliskan operator jumlah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aksi diagonal pada V⊗W didefinisikan oleh ρ<sub>V⊗W</sub>(x)=ρ<sub>V</sub>(x)⊗I+I⊗ρ<sub>W</sub>(x). Pada v⊗w, hasilnya ρ<sub>V</sub>(x)v⊗w+v⊗ρ<sub>W</sub>(x)w.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis aksi x pada setiap faktor, dengan faktor lain tetap. Langkah 2: Jumlahkan hasilnya dan gunakan linearitas pada kombinasi tensor. Langkah 3: Untuk tensor eigen, jumlahkan nilai eigen faktor untuk memperoleh nilai eigen tensor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika h(e<sub>1</sub>)=e<sub>1</sub>, maka T<sub>h</sub>(e<sub>1</sub>⊗e<sub>1</sub>)=e<sub>1</sub>⊗e<sub>1</sub>+e<sub>1</sub>⊗e<sub>1</sub>=2e<sub>1</sub>⊗e<sub>1</sub>. Latihan: Jika h(v)=3v dan h(w)=−2w, tentukan nilai eigen pada v⊗w. (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Medan ℚ atau ℂ dan ruang vektor berdimensi hingga. Braket harus memenuhi sifat bergantian dan identitas Jacobi. Aksi yang dibahas adalah jumlah operator pada faktor.</p>
<h4>Keterkaitan</h4>
<p>Alat: Aljabar tensor dan representasi Lie; Pemakai: B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Menurunkan sifat braket dan aksi pada konstruksi tensor; Catatan: ID B30-16A; setiap faktor menyumbang satu suku pada aksi diagonal; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.3).</p>
</details>

<details>
<summary><h3>B. Braket aksi tensor</h3></summary>
<p><strong>Catatan:</strong> Braket dua operator aksi tensor adalah aksi tensor dari braket aljabar Lie. Untuk [h,e]=2e, diperoleh [T<sub>h</sub>,T<sub>e</sub>]=T<sub>[h,e]</sub>=2T<sub>e</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa aksi diagonal pada tensor mempertahankan braket Lie.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan braket jumlah operator; • membatalkan suku silang; • memperoleh aksi [x,y].</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk x dalam aljabar Lie, T<sub>x</sub>=ρ(x)⊗I+I⊗ρ(x). Braket operator ialah [A,B]=AB−BA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Masukkan bentuk jumlah untuk T<sub>x</sub> dan T<sub>y</sub> ke [T<sub>x</sub>,T<sub>y</sub>]. Langkah 2: Gunakan komutasi operator pada faktor berbeda untuk membatalkan suku silang. Langkah 3: Gabungkan braket pada faktor yang sama; hasilnya T<sub>[x,y]</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika [h,e]=2e, maka [T<sub>h</sub>,T<sub>e</sub>]=T<sub>2e</sub>=2T<sub>e</sub>. Latihan: Untuk [h,f]=−2f, tentukan [T<sub>h</sub>,T<sub>f</sub>]. (Kunci: −2T<sub>f</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan berlaku untuk aksi diagonal Lie pada hasil kali tensor. Aksi grup pada tensor memakai perkalian operator dan tidak boleh disamakan dengan rumus jumlah ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-16A; Pemakai: B30-16C, B30-16D, B30-16E; Orientasi: Memakai aksi diagonal untuk membuktikan keserasian braket; Catatan: ID B30-16B; suku silang saling meniadakan karena operator bekerja pada faktor berbeda; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.3).</p>
</details>

<details>
<summary><h3>C. Hom sebagai tensor dual</h3></summary>
<p><strong>Catatan:</strong> Terdapat kesesuaian V*⊗W≅Hom(V,W). Aksi pada Hom ialah x·T=σ(x)T−Tρ(x); peta yang tetap terhadap aksi Lie memenuhi σ(x)T=Tρ(x).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan peta antarrepresentasi yang tetap terhadap aksi Lie dengan menyelesaikan persamaan komutasi.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan V*⊗W≅Hom(V,W); • menurunkan aksi σ(x)T−Tρ(x); • mencari peta penghubung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V dan σ pada W, aksi x pada T∈Hom(V,W) didefinisikan oleh x·T=σ(x)∘T−T∘ρ(x). Peta penghubung memenuhi x·T=0 untuk semua x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis matriks umum T dan matriks generator pada V serta W. Langkah 2: Bentuk persamaan σ(x)T−Tρ(x)=0 untuk setiap generator. Langkah 3: Selesaikan sistem linear dan hitung dimensi ruang solusinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil V = ℚ² dengan representasi alami ρ(h)=diag(1,−1), ρ(e)=E<sub>12</sub>, ρ(f)=E<sub>21</sub> dan W = (ℚ²)* dengan representasi dual σ(x)=−ρ(x)<sup>T</sup>, yakni σ(h)=diag(−1,1), σ(e)=−E<sub>21</sub>, σ(f)=−E<sub>12</sub>. Untuk T=[[a,b],[c,d]] ∈ Hom(V,W), syarat σ(h)T=Tρ(h) memberi [[−a,−b],[c,d]]=[[a,−b],[c,−d]] sehingga a=d=0; syarat σ(e)T=Tρ(e) memberi −b=c, dan σ(f)T=Tρ(f) otomatis terpenuhi. Jadi T=b[[0,1],[−1,0]] berdimensi 1. Latihan: Untuk pasangan ρ dan σ yang sama, selesaikan σ(h)T=Tρ(h) saja bagi T=[[a,b],[c,d]]. (Kunci: a=d=0; b dan c bebas, berdimensi 2.)</p>
<h4>Batas Cakupan</h4>
<p>Identifikasi V*⊗W dengan Hom(V,W) berlaku pada ruang vektor berdimensi hingga. Contoh menggunakan representasi alami sl<sub>2</sub>(ℚ), bukan klaim bagi semua representasi.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-08B, B30-16A, B30-16B; Pemakai: B30-16D, B30-16E; Orientasi: Menerapkan aksi tensor pada peta antarrepresentasi; Catatan: ID B30-16C; peta penghubung tepat merupakan unsur Hom yang tetap terhadap aksi; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.3).</p>
</details>

<details>
<summary><h3>D. Invarian simetris dan eksterior</h3></summary>
<p><strong>Catatan:</strong> Aksi pada tensor turun ke pangkat simetris dan pangkat luar karena mempertahankan relasi pembentuk kuosien. Untuk representasi alami sl<sub>2</sub>, e<sub>1</sub>∧e<sub>2</sub> membangkitkan Λ²ℚ² dan h bertindak dengan nilai eigen 1+(−1)=0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan aksi terinduksi pada pangkat luar dan mengenali invarian yang dihasilkan.</p>
<h4>Poin bahasan</h4>
<p>• Mempertahankan relasi tensor; • turun ke pangkat simetris dan luar; • menghitung nilai eigen pada tensor terantisimetri.</p>
<h4>Definisi &amp; notasi</h4>
<p>S<sup>r</sup>V adalah pangkat simetris dan Λ<sup>r</sup>V pangkat luar. Aksi Lie pada keduanya diperoleh dari aksi diagonal pada V⊗r setelah mengambil kuosien relasi simetris atau bergantian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan aksi diagonal pada tensor wakil. Langkah 2: Gunakan relasi simetris atau luar untuk menulis hasil dalam bentuk baku. Langkah 3: Untuk tensor eigen, jumlahkan nilai eigen faktor dan periksa apakah hasilnya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℚ² dengan h(e<sub>1</sub>)=e<sub>1</sub> dan h(e<sub>2</sub>)=−e<sub>2</sub>, diperoleh h(e<sub>1</sub>∧e<sub>2</sub>)=e<sub>1</sub>∧e<sub>2</sub>−e<sub>1</sub>∧e<sub>2</sub>=0. Latihan: Jika h bertindak dengan nilai eigen 2 dan 3 pada u dan v, tentukan nilai eigen pada u∧v. (Kunci: 5.)</p>
<h4>Batas Cakupan</h4>
<p>Bahasan mencakup aksi terinduksi pada pangkat simetris dan luar. Tidak dibahas klasifikasi lengkap invarian untuk representasi umum.</p>
<h4>Keterkaitan</h4>
<p>Alat: B29-13D, B30-16A, B30-16B; Pemakai: B30-17A; Orientasi: Menggunakan hasil tensor untuk membentuk kuosien simetris dan luar; Catatan: ID B30-16D; pada pangkat luar, aksi dihitung dengan menjumlahkan kontribusi faktor; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.3).</p>
</details>

<details>
<summary><h3>E. Perbedaan tensor grup dan Lie</h3></summary>
<p><strong>Catatan:</strong> Aksi tensor grup memakai ρ(g)⊗σ(g), sedangkan aksi Lie diagonal memakai ρ(x)⊗I+I⊗σ(x). Rumus pertama berupa perkalian aksi; rumus kedua berupa jumlah dan linear terhadap x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan rumus aksi tensor grup dari aksi Lie pada tensor serta menghitung contoh sederhana.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan perkalian operator dengan jumlah operator; • menguji linearitas; • menghindari penyamaan kedua aksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk elemen grup g, aksi tensor ialah ρ(g)⊗σ(g). Untuk elemen aljabar Lie x, aksi diagonal ialah ρ(x)⊗I+I⊗σ(x). Keduanya mempunyai aturan komposisi yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan masukan berupa elemen grup atau aljabar Lie. Langkah 2: Pilih rumus aksi yang sesuai dengan jenis masukan. Langkah 3: Terapkan operator pada tensor murni dan bandingkan hasilnya tanpa mengubah perkalian menjadi jumlah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil h=diag(1,−1) di sl<sub>2</sub>(ℚ) dan g=diag(2,1/2) di SL<sub>2</sub>(ℚ) dengan e<sub>1</sub>=(1,0), sehingga h·e<sub>1</sub>=e<sub>1</sub> dan g·e<sub>1</sub>=2e<sub>1</sub>. Aksi Lie diagonal memberi h·(e<sub>1</sub>⊗e<sub>1</sub>)=(h·e<sub>1</sub>)⊗e<sub>1</sub>+e<sub>1</sub>⊗(h·e<sub>1</sub>)=2(e<sub>1</sub>⊗e<sub>1</sub>), sedangkan aksi tensor grup memberi g·(e<sub>1</sub>⊗e<sub>1</sub>)=(g·e<sub>1</sub>)⊗(g·e<sub>1</sub>)=4(e<sub>1</sub>⊗e<sub>1</sub>). Latihan: Jika h(v)=2v, h(w)=−w, serta g(v)=3v dan g(w)=(1/2)w, tentukan koefisien pada v⊗w untuk aksi Lie diagonal h·(v⊗w) dan aksi grup g·(v⊗w). (Kunci: 1 untuk aksi Lie dan 3/2 untuk aksi grup.)</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini tidak menurunkan representasi Lie dari representasi grup melalui diferensiasi. Hal tersebut memerlukan kerangka tambahan dan berada di luar cakupan subbab.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-16A, B30-16B, B30-16C; Pemakai: B30-17A; Orientasi: Menerapkan rumus tensor secara tepat menurut jenis struktur; Catatan: ID B30-16E; aksi Lie berupa jumlah operator pada faktor, bukan perkalian aksi grup; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§6.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 6 (§6.3).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Model polinomial sl₂</h2></summary>
<p><strong>Catatan:</strong> Turunan formal menghasilkan keluarga representasi tak teruraikan yang dapat dibuktikan langsung. Medan dasar ialah ℂ. Untuk m ≥ 0, P<sub>m</sub> adalah ruang polinomial homogen berderajat m dalam x dan y. Operator e = x∂<sub>y</sub>, f = y∂<sub>x</sub>, dan h = x∂<sub>x</sub> − y∂<sub>y</sub> membentuk aksi sl<sub>2</sub>. Cakupan bab ini terbatas pada turunan formal aljabar, tanpa integrasi ke grup Lie atau klasifikasi semua representasi tak teruraikan.</p>

<details>
<summary><h3>A. Turunan formal pada polinomial</h3></summary>
<p><strong>Catatan:</strong> Turunkan pangkat monomial satu per satu agar koefisien penaik atau penurun tidak hilang. Untuk f = y∂<sub>x</sub> dan x²y, diperoleh f(x²y) = 2xy². Jadi koefisien xy² adalah 2. ID B30-17A;</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan aksi operator turunan formal pada monomial dan membuktikan aturan Leibniz.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan ∂<sub>x</sub>(x<sup>a</sup>y<sup>b</sup>) = a x<sup>a−1</sup>y<sup>b</sup>. • Membuktikan aturan Leibniz pada monomial. • Memperluas operator secara linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Eksponen a dan b ialah bilangan bulat tak negatif. Turunan formal ditentukan pada monomial oleh rumus ∂<sub>x</sub>(x<sup>a</sup>y<sup>b</sup>) = a x<sup>a−1</sup>y<sup>b</sup>, dengan turunan bernilai nol jika a = 0. Definisi ∂<sub>y</sub> serupa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan aturan turunan formal pada setiap faktor monomial. Langkah 2: Kalikan hasil ∂<sub>x</sub> dengan y untuk memperoleh f, atau hasil ∂<sub>y</sub> dengan x untuk memperoleh e. Langkah 3: Catat pangkat dan koefisien hasilnya, lalu perluas ke polinomial dengan linearitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ∂<sub>x</sub>(x²y) = 2xy, sehingga f(x²y) = 2xy²; derajat total tetap 3. Selain itu, e(x²y) = x³. Latihan: hitung ∂<sub>y</sub>(x³y²) dan periksa aturan Leibniz pada (xy)(x²y). (Kunci: 2x³y; ∂<sub>y</sub>((xy)(x²y)) = x(x²y) + (xy)x² = x³y + x³y = 2x³y.)</p>
<h4>Batas Cakupan</h4>
<p>Koefisien berada di ℂ dan eksponen merupakan bilangan bulat tak negatif. Tidak digunakan limit analitik.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-16D; Pemakai: B30-17B, B30-17C, B30-17D; Orientasi: Gunakan aturan turunan formal untuk menghitung aksi operator pada basis monomial; Catatan: ID B30-17A; koefisien berasal dari pangkat yang diturunkan; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§7.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 7 (§7.1–§7.2).</p>
</details>

<details>
<summary><h3>B. Basis dan bobot</h3></summary>
<p><strong>Catatan:</strong> Gunakan v<sub>i</sub> = x<sup>m−i</sup>y<sup>i</sup>, untuk 0 ≤ i ≤ m. Operator h memberi h(v<sub>i</sub>) = (m−2i)v<sub>i</sub>. Pada P<sub>3</sub>, bobot v<sub>2</sub> ialah 3 − 2·2 = −1. ID B30-17B;</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan bobot setiap vektor basis bagi operator h dan mengenali nilai bobot pada suatu indeks.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan basis monomial P<sub>m</sub>. • Menghitung h(v<sub>i</sub>) = (m−2i)v<sub>i</sub>. • Mengidentifikasi nilai eigen h.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang P<sub>m</sub> mempunyai basis v<sub>i</sub> = x<sup>m−i</sup>y<sup>i</sup>, dengan i = 0, 1, …, m. Bobot vektor eigen h ialah skalar λ yang memenuhi h(v<sub>i</sub>) = λv<sub>i</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis v<sub>i</sub> sebagai x<sup>m−i</sup>y<sup>i</sup>. Langkah 2: Hitung x∂<sub>x</sub>(v<sub>i</sub>) = (m−i)v<sub>i</sub> dan y∂<sub>y</sub>(v<sub>i</sub>) = iv<sub>i</sub>. Langkah 3: Kurangkan hasil kedua dari hasil pertama untuk memperoleh bobot m−2i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P<sub>3</sub>, bobot v<sub>0</sub>, v<sub>1</sub>, v<sub>2</sub>, v<sub>3</sub> berturut-turut 3, 1, −1, −3. Latihan: Tentukan bobot v<sub>2</sub> dalam P<sub>5</sub>. (Kunci: 5 − 2·2 = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Medan koefisien ialah ℂ dan m bilangan bulat tak negatif. Nilai bobot yang berbeda di ℂ tidak mengalami penyamaan melalui reduksi karakteristik.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-17A; Pemakai: B30-17C, B30-17D, B30-17E; Orientasi: Bobot menjadi dasar untuk menelaah aksi penaik dan penurun serta keteruraian; Catatan: ID B30-17B; rumus bobot diperoleh dengan menerapkan h pada monomial; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§7.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 7 (§7.1–§7.2).</p>
</details>

<details>
<summary><h3>C. Operator penaik dan penurun</h3></summary>
<p><strong>Catatan:</strong> Operator e menaikkan bobot, sedangkan f menurunkannya. Pada v<sub>i</sub> = x<sup>m−i</sup>y<sup>i</sup>, berlaku e(v<sub>i</sub>) = i v<sub>i−1</sub> dan f(v<sub>i</sub>) = (m−i)v<sub>i+1</sub>. Untuk P<sub>3</sub>, e(v<sub>2</sub>) = 2v<sub>1</sub>. ID B30-17C;</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung aksi e dan f pada basis monomial, termasuk perilakunya di ujung rantai.</p>
<h4>Poin bahasan</h4>
<p>• Menurunkan rumus e(v<sub>i</sub>) = i v<sub>i−1</sub>. • Menurunkan rumus f(v<sub>i</sub>) = (m−i)v<sub>i+1</sub>. • Mengenali aksi nol pada kedua ujung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator e = x∂<sub>y</sub> dan f = y∂<sub>x</sub> bekerja pada P<sub>m</sub>. Tetapkan v<sub>−1</sub> = v<sub>m+1</sub> = 0 untuk menyatakan ujung rantai secara seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Turunkan y<sup>i</sup> terhadap y, lalu kalikan dengan x untuk menghitung e(v<sub>i</sub>). Langkah 2: Turunkan x<sup>m−i</sup> terhadap x, lalu kalikan dengan y untuk menghitung f(v<sub>i</sub>). Langkah 3: Masukkan i = 0 atau i = m untuk memeriksa aksi nol di ujung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P<sub>3</sub>, e(v<sub>2</sub>) = 2x²y = 2v<sub>1</sub> dan f(v<sub>1</sub>) = 2xy² = 2v<sub>2</sub>. Juga, e(v<sub>0</sub>) = 0 dan f(v<sub>3</sub>) = 0. Latihan: Hitung e(v<sub>3</sub>) dan f(v<sub>0</sub>) pada P<sub>4</sub>. (Kunci: e(v<sub>3</sub>) = 3v<sub>2</sub>; f(v<sub>0</sub>) = 4v<sub>1</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Untuk m ≥ 0, semua koefisien berada di ℂ. Koefisien pada posisi interior tidak nol, sehingga aksi dapat ditelusuri sepanjang rantai basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-17A, B30-17B; Pemakai: B30-17D, B30-17E; Orientasi: Gunakan rumus aksi pada basis untuk memeriksa komutator dan memperoleh bukti ketakteruraian; Catatan: ID B30-17C; koefisien i dan m−i berasal langsung dari turunan pangkat monomial; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§7.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 7 (§7.1–§7.2).</p>
</details>

<details>
<summary><h3>D. Relasi operator pada polinomial</h3></summary>
<p><strong>Catatan:</strong> Komutator [A,B] didefinisikan sebagai A∘B − B∘A. Pada P<sub>m</sub>, operator H, E, F yang mewakili h, e, f memenuhi [H,E] = 2E, [H,F] = −2F, dan [E,F] = H. ID B30-17D;</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa relasi komutator sl<sub>2</sub> pada operator turunan formal dan memahami bahwa P<sub>m</sub> tertutup terhadap aksi tersebut.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung tiga komutator pada monomial. • Menggunakan relasi [h,e] = 2e, [h,f] = −2f, [e,f] = h. • Memastikan operator mempertahankan P<sub>m</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan E = e, F = f, H = h sebagai operator pada P<sub>m</sub>. Komposisi operator dibaca dari kanan ke kiri. Setiap operator mengubah eksponen dengan jumlah yang mempertahankan derajat total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan kedua operator dalam setiap komutator pada monomial x<sup>a</sup>y<sup>b</sup>. Langkah 2: Kurangkan hasil dengan urutan komposisi yang ditetapkan. Langkah 3: Bandingkan hasilnya dengan 2e, −2f, atau h pada monomial yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P<sub>1</sub> dengan basis (x,y), E = [[0,1],[0,0]], F = [[0,0],[1,0]], dan H = diag(1,−1). Perkalian memberi EF − FE = H, HE − EH = 2E, dan HF − FH = −2F. Latihan: Pada P<sub>2</sub>, hitung [h,f](x²). (Kunci: h(f(x²)) − f(h(x²)) = h(2xy) − f(2x²) = 0 − 4xy = −2f(x²).)</p>
<h4>Batas Cakupan</h4>
<p>Dimensi P<sub>m</sub> adalah m+1. Matriks operator bergantung pada urutan basis, yang harus tetap saat perkalian dilakukan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-17A, B30-17B, B30-17C; Pemakai: B30-17E; Orientasi: Relasi komutator menjadi dasar untuk menelaah subruang invarian; Catatan: ID B30-17D; ketiga relasi diperiksa pada basis dan berlaku pada seluruh P<sub>m</sub> karena linearitas; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§7.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 7 (§7.1–§7.2).</p>
</details>

<details>
<summary><h3>E. Ketakteruraian P<sub>m</sub></h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan P<sub>m</sub> tak teruraikan, ambil subruang tak nol W yang invarian terhadap sl<sub>2</sub>. Proyeksi polinomial dalam h memilih komponen bobot dari suatu vektor di W. Aksi berulang e dan f kemudian menghasilkan seluruh basis. ID B30-17E;</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa P<sub>m</sub> tidak mempunyai subruang invarian sejati yang tak nol.</p>
<h4>Poin bahasan</h4>
<p>• Memisahkan komponen bobot dengan polinomial dalam h. • Menggunakan koefisien tak nol pada aksi e dan f. • Menghasilkan seluruh basis dari satu vektor basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang W ⊆ P<sub>m</sub> invarian jika h(W), e(W), f(W) ⊆ W. Bobot m, m−2, …, −m saling berbeda di ℂ. Proyeksi pada setiap ruang bobot dapat dibentuk sebagai polinomial dalam h.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil vektor tak nol di W dan gunakan polinomial dalam h untuk memperoleh komponen bobot tak nol yang berada di W. Langkah 2: Karena setiap ruang bobot berdimensi satu, komponen itu merupakan kelipatan suatu v<sub>i</sub>. Langkah 3: Terapkan e berulang kali untuk mencapai v<sub>0</sub>, lalu f berulang kali untuk memperoleh semua v<sub>j</sub>; koefisien yang muncul tidak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P<sub>2</sub>, proyeksi pada bobot 2 ialah p<sub>0</sub>(H) = H(H+2I)/8. Operator ini mengirim v<sub>0</sub>+v<sub>1</sub>+v<sub>2</sub> ke v<sub>0</sub>, sebab nilai bobotnya 2, 0, −2. Selanjutnya, Fv<sub>0</sub> = 2v<sub>1</sub> dan F²v<sub>0</sub> = 2v<sub>2</sub>. Latihan: Hitung proyeksi pada bobot −2 untuk v<sub>0</sub>+v<sub>1</sub>+v<sub>2</sub> di P<sub>2</sub>. (Kunci: hasilnya v<sub>2</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk m ≥ 0 di ℂ. Pemisahan bobot memerlukan nilai eigen berbeda; koefisien aksi interior harus tidak nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-13E, B30-17B, B30-17C, B30-17D; Pemakai: Bab tentang klasifikasi representasi tak teruraikan; Orientasi: Gabungkan bobot, aksi penaik dan penurun, serta relasi komutator untuk membuktikan ketakteruraian; Catatan: ID B30-17E; satu vektor bobot menghasilkan seluruh basis melalui aksi f; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§7.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 7 (§7.1–§7.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Ekstensi sentral elementer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan syarat untuk suku pusat identitas Jacobi dari definisi ekstensi, bukan dari teori kohomologi umum. Untuk aljabar Lie L atas medan k dan pemetaan bergantian ψ:L×L→k, tetapkan L<sub>ψ</sub>=L⊕kz dengan [(x,a),(y,b)]=([x,y],ψ(x,y)). Cakupan bab tidak meliputi pembangunan H² maupun klasifikasi ekstensi Lie.</p>

<details>
<summary><h3>A. Syarat Jacobi untuk komponen pusat</h3></summary>
<p><strong>Catatan:</strong> ID B30-18A; periksa komponen pusat identitas Jacobi pada setiap tiga unsur yang relevan. Untuk L=ℚ³ abelian dengan basis u,v,w dan ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0, jumlah siklik komponen pusat pada u,v,w adalah 0+0+0=0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan syarat Jacobi untuk ψ dan mengujinya pada basis u,v,w pada contoh tersebut.</p>
<h4>Poin bahasan</h4>
<p>Hitung jumlah siklik ψ([x,y],z)+ψ([y,z],x)+ψ([z,x],y); uji komponen L secara terpisah; bedakan syarat Jacobi dari alternasi braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam L<sub>ψ</sub>, unsur z=(0,1) komutatif dengan semua unsur. Karena ψ bergantian, braket antisimetris. Identitas Jacobi pada L tetap harus berlaku, sedangkan komponen pusatnya memberi syarat tambahan pada ψ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis tiga braket siklik dan pisahkan komponen L serta komponen k z. Langkah 2: Untuk komponen pusat, substitusikan ψ([x,y],z), ψ([y,z],x), dan ψ([z,x],y). Langkah 3: Uji pada basis; untuk L abelian, semua braket di dalam L nol sehingga jumlah pusatnya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada data di Catatan, [u,v]=z, sedangkan [v,w]=[w,u]=0. Karena z pusat, jumlah Jacobi pada u,v,w bernilai 0+0+0=0. Latihan: Untuk L=ℚ³ abelian dan ψ(u,v)=2, ψ(u,w)=ψ(v,w)=0, hitung jumlah pusat pada u,v,w. (Kunci: 0+0+0=0.)</p>
<h4>Batas Cakupan</h4>
<p>Gunakan medan k=ℚ atau ℂ dan ruang vektor berdimensi hingga. Bab ini memeriksa identitas Jacobi langsung; tidak membangun teori kohomologi.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi braket L<sub>ψ</sub>; Pemakai: B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: syarat komponen pusat menjadi pemeriksaan awal untuk konstruksi dan perubahan pemisahan; Catatan: ID B30-18A; pastikan komponen L dan pusat sama-sama memenuhi Jacobi; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>B. Ekstensi pusat</h3></summary>
<p><strong>Catatan:</strong> ID B30-18B; pada proyeksi p:H→ℚ² dari aljabar Heisenberg, kernel adalah ℚz dan z komutatif dengan seluruh H. Karena dimensi H=3 dan dimensi citra p=2, dimensi kernel ialah 3−2=1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa bahwa kernel proyeksi merupakan garis pusat dan menghitung dimensinya.</p>
<h4>Poin bahasan</h4>
<p>Periksa p sebagai homomorfisme; buktikan z komutatif dengan semua unsur; gunakan teorema dimensi kernel dan citra.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk L<sub>ψ</sub>→L, proyeksi p(x,a)=x adalah homomorfisme jika braket ditetapkan seperti dalam catatan bab. Kernel-nya kz, yang terletak di pusat L<sub>ψ</sub> karena ψ(0,x)=0 dan [0,x]=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan p pada braket dan pastikan p([(x,a),(y,b)])=[p(x,a),p(y,b)]. Langkah 2: Tentukan kernel dengan menyelesaikan p(x,a)=0, lalu periksa braketnya dengan unsur umum. Langkah 3: Hitung dimensi kernel sebagai dimensi H dikurangi dimensi citra p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada aljabar Heisenberg dengan basis x,y,z dan [x,y]=z, proyeksi ke ℚ² mengirim x,y ke basis dan z ke 0. Kernel ℚz berdimensi 3−2=1 serta berada di pusat. Latihan: Jika dimensi H=5 dan p:H→L surjektif dengan dimensi L=3, tentukan dimensi kernel. (Kunci: 5−3=2.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk proyeksi ekstensi yang didefinisikan di bab ini. Dimensi kernel tidak dengan sendirinya menentukan seluruh pusat H, yang dapat lebih besar.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-11D, B30-18A; Pemakai: B30-18C, B30-18D, B30-18E; Orientasi: identifikasi kernel pusat mendasari contoh Heisenberg dan pembahasan pemisahan; Catatan: ID B30-18B; bedakan kernel proyeksi dari seluruh pusat aljabar; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>C. Aljabar Heisenberg dari ekstensi</h3></summary>
<p><strong>Catatan:</strong> ID B30-18C; ambil L=k² abelian dan ψ((a,b),(c,d))=ad−bc. Pemetaan ini bergantian dan memenuhi syarat pusat Jacobi karena semua braket di L nol. Pada pasangan basis (1,0),(0,1), nilainya 1·1−0·0=1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk aljabar Heisenberg tiga dimensi dari ekstensi pusat L<sub>ψ</sub>.</p>
<h4>Poin bahasan</h4>
<p>Gunakan L=k² abelian; evaluasi ψ pada basis; angkat basis ke L<sub>ψ</sub> dan tentukan braketnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan x=((1,0),0), y=((0,1),0), dan z=(0,1) pada komponen pusat, diperoleh [x,y]=z. Semua braket dengan z nol. Maka L<sub>ψ</sub> berdimensi tiga dan tidak abelian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Verifikasi bahwa ψ bergantian dan bilinear. Langkah 2: Hitung ψ pada pasangan basis dan gunakan definisi braket ekstensi. Langkah 3: Periksa braket dengan z; simpulkan bahwa basis terangkat menghasilkan relasi Heisenberg.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk k=ℚ, ψ((a,b),(c,d))=ad−bc memberi [x,y]=z dan [x,z]=[y,z]=0. Citra ke ℚ² abelian, tetapi ekstensi tidak abelian. Latihan: Ganti ψ dengan 3(ad−bc). Berapa nilai [x,y] untuk basis terangkat yang sama? (Kunci: 3z.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan hanya membangun contoh berdimensi tiga. Tidak dibahas klasifikasi semua ekstensi pusat dari ruang abelian atau teori kohomologi yang lebih umum.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-01D, B30-18A, B30-18B; Pemakai: B30-18D, B30-18E; Orientasi: contoh ini menyediakan braket tak abelian untuk menguji perubahan pemisahan; Catatan: ID B30-18C; komponen pusat tak nol menghasilkan [x,y]=z; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>D. Mengganti pemisahan</h3></summary>
<p><strong>Catatan:</strong> ID B30-18D; untuk pemetaan linear λ:L→k, perubahan pemisahan berbentuk T(x,a)=(x,a+λ(x)). Perbandingan braket menunjukkan bahwa fungsi yang mendefinisikan ekstensi berubah sebesar suku yang ditentukan oleh λ([x,y]); jika L abelian, suku itu nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung pengaruh perubahan pemisahan pada braket ekstensi, khususnya saat L abelian.</p>
<h4>Poin bahasan</h4>
<p>Bandingkan citra T atas braket dengan braket citra; gunakan linearitas λ; simpulkan bahwa pemisahan baru tidak mengubah ψ pada dasar abelian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan T mempertahankan proyeksi ke L dan menggeser komponen pusat sebesar λ(x). Dengan konvensi T:L<sub>ψ</sub>→L<sub>ψ′</sub>, syarat mempertahankan braket memberi hubungan antara ψ′−ψ dan λ([x,y]), dengan tanda mengikuti arah pemetaan yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung T([(x,0),(y,0)]<sub>ψ</sub>). Langkah 2: Hitung [T(x,0),T(y,0)]<sub>ψ′</sub> dan samakan komponen pusat. Langkah 3: Substitusikan [x,y]=0 jika L abelian; perubahan pusat yang berasal dari λ([x,y]) lenyap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada L=ℚ² abelian, [x,y]=0 untuk semua x,y, sehingga λ([x,y])=λ(0)=0; perubahan pemisahan tidak menghapus ψ yang tak nol. Latihan: Jika [x,y]=2y dan λ(y)=3, hitung λ([x,y]). (Kunci: λ(2y)=6.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membandingkan pemisahan yang mempertahankan proyeksi dan pusat. Tidak mengklasifikasikan seluruh pemetaan ekuivalensi ekstensi; perhatikan konvensi arah T saat menentukan tanda.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: perubahan pemisahan membedakan pemisahan linear dari pemisahan sebagai homomorfisme Lie; Catatan: ID B30-18D; pada dasar abelian, λ([x,y]) selalu nol; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>E. Ekstensi terbelah trivial</h3></summary>
<p><strong>Catatan:</strong> ID B30-18E; jika ψ=0, braket pada L⊕kz adalah ([x,y],0), sehingga ekstensi merupakan jumlah langsung aljabar Lie L⊕kz. Untuk L=ℚ², dimensi ekstensi ialah 2+1=3. Pemetaan s(x)=(x,0) merupakan pemisahan yang juga homomorfisme Lie.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali ekstensi terbelah trivial dan membedakan pemisahan linear dari pemisahan Lie.</p>
<h4>Poin bahasan</h4>
<p>Tetapkan ψ=0; periksa braket jumlah langsung; uji s(x)=(x,0) terhadap braket; bandingkan dengan contoh Heisenberg.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ψ=0, proyeksi p(x,a)=x memiliki pemisahan s:L→L⊕kz, dengan p∘s identitas. Karena s([x,y])=[s(x),s(y)], pemisahan ini adalah homomorfisme Lie. Komponen kz merupakan aljabar Lie abelian dan komutatif dengan L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan ψ=0 ke dalam rumus braket ekstensi. Langkah 2: Hitung dimensi dengan menjumlahkan dimensi L dan kz. Langkah 3: Uji s([x,y])=[s(x),s(y)] untuk memastikan pemisahan Lie.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk L=ℚ² abelian, L⊕ℚz berdimensi 3 dan seluruh braketnya nol; s(x)=(x,0) merupakan homomorfisme Lie. Latihan: Jika dimensi L=4 dan pusat tambahan berdimensi 1, tentukan dimensi jumlah langsung. (Kunci: 4+1=5.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku untuk ψ=0. Tidak semua ekstensi yang terbelah sebagai ruang vektor terbelah sebagai aljabar Lie; syarat homomorfisme pada pemisahan tetap harus diperiksa.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-18A, B30-18B, B30-18C, B30-18D; Pemakai: tidak ada subbab lanjutan dalam bab ini; Orientasi: penutup bab dengan membedakan jumlah langsung trivial dari ekstensi Heisenberg; Catatan: ID B30-18E; pemisahan Lie berlaku karena ψ=0; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1–§2.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 3 (§3.2).</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Berkas uji Lie dan pemilik hasil</h2></summary>
<p><strong>Catatan:</strong> Berkas uji harus menyatakan braket, identitas Jacobi, peta, dan batas medan secara eksplisit. Medan dasar dalam bab ini adalah ℚ atau ℂ. Struktur konstanta, ideal, dan representasi dicantumkan sesuai kebutuhan tiap contoh. Kesimpulan hanya berlaku di bawah hipotesis yang tertulis. Bab ini tidak membahas teorema Engel, teorema Lie, teorema PBW, klasifikasi melalui bentuk Killing, ataupun lipatan Lie.</p>

<details>
<summary><h3>A. Berkas uji tiga dimensi</h3></summary>
<p><strong>Catatan:</strong> ID B30-19A; Batasi kesimpulan pada data yang dinyatakan. Untuk aljabar Lie 3-dimensi 𝔓 dengan basis h, x, y serta braket [h,x] = x, [h,y] = −y, dan [x,y] = 0, pusat Z(𝔓) = {0} berdimensi 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pusat Z(𝔓) dan memeriksa dimensi kuosien abelianisasi dari tabel braket aljabar 3-dimensi yang diberikan.</p>
<h4>Poin bahasan</h4>
<p>• Menuliskan tabel braket aljabar terpecahkan 3-dimensi. • Memeriksa sifat bergantian dan identitas Jacobi. • Menghitung pusat dan kuosien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Berkas uji Lie merangkum data braket, peta, dan hipotesis untuk satu contoh. Berkas uji tidak membuktikan klaim bagi semua medan. Gunakan basis terurut h, x, y pada 𝔓, dengan [h,x] = x, [h,y] = −y, dan [x,y] = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk v = a h + b x + c y, hitung [h,v] = b x − c y, [x,v] = −a x, dan [y,v] = a y. Langkah 2: Samakan ketiganya dengan nol; diperoleh b = c = 0 dan a = 0. Langkah 3: Simpulkan Z(𝔓) = {0} dan dimensi Z(𝔓) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Karena [h,x] = x ≠ 0 dan [h,y] = −y ≠ 0, tidak ada kombinasi linear tak nol dari h, x, y yang sentral, sehingga Z(𝔓) = {0} berdimensi 0. Latihan: Tentukan dimensi kuosien 𝔓/𝔓′ untuk aljabar ini. (Kunci: 𝔓′ = ℚx ⊕ ℚy berdimensi 2, sehingga dim(𝔓/𝔓′) = 3 − 2 = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Anggap ruang vektor berdimensi hingga atas ℚ atau ℂ. Braket harus bergantian dan memenuhi identitas Jacobi; sifat antisimetris saja tidak cukup. Contoh ini bukan klasifikasi semua aljabar Lie tiga dimensi.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-11C; Pemakai: B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Gunakan pemeriksaan tabel braket dan batas kesimpulan untuk membedakan perhitungan contoh dari klasifikasi umum; Catatan: ID B30-19A; pusat 𝔓 adalah {0} dan berdimensi 0; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.1, §3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.1) dan Bab 3 (§3.2).</p>
</details>

<details>
<summary><h3>B. Berkas uji dua deret</h3></summary>
<p><strong>Catatan:</strong> ID B30-19B; Batasi kesimpulan pada data yang dinyatakan. Untuk Borel2, diberikan L′ = ℚe dan L″ = 0; deret turunan berhenti setelah dua tahap, sehingga panjangnya 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang deret turunan Borel2 serta membedakan keterpecahan dari kenilpotenan melalui dua deret.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan Borel2 dan H. • Menghitung deret turunan dan deret pusat bawah. • Menjelaskan perbedaan aljabar terpecahkan dan nilpoten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret turunan ditentukan oleh L<sup>(0)</sup> = L dan L<sup>(i+1)</sup> = [L<sup>(i)</sup>, L<sup>(i)</sup>]. Deret pusat bawah ditentukan oleh γ<sub>1</sub>(L) = L dan γ<sub>i+1</sub>(L) = [L, γ<sub>i</sub>(L)]. Notasi lokal: Borel2 dan H.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Mulai dari L<sup>(0)</sup> = Borel2, lalu gunakan L′ = ℚe dan L″ = 0. Langkah 2: Hitung derajat nonnol berturut-turut: Borel2, ℚe; terdapat dua suku nonnol. Langkah 3: Catat panjang deret turunan sebagai 2 dan jangan simpulkan kenilpotenan tanpa memeriksa deret pusat bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Data L′ = ℚe dan L″ = 0 memberikan deret turunan Borel2 ⊃ ℚe ⊃ 0. Untuk H, [H,H] = ℚz dan [H,ℚz] = 0, sehingga deret pusat bawahnya berhenti. Latihan: Jika aljabar K memenuhi K′ ≠ 0 dan K″ = 0, berapa panjang deret turunannya? (Kunci: 2, karena K dan K′ adalah dua suku nonnol.)</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan hanya berlaku untuk data Borel2 dan H yang dinyatakan. Panjang deret turunan yang berhingga menunjukkan keterpecahan, tetapi tidak dengan sendirinya menunjukkan kenilpotenan. Klaim umum memerlukan bukti tambahan.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-10C, B30-19A; Pemakai: B30-19E; Orientasi: Gunakan perhitungan dua deret untuk membedakan sifat keterpecahan dan kenilpotenan pada contoh yang datanya diketahui; Catatan: ID B30-19B; panjang deret turunan Borel2 adalah 2; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§3.1–§3.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 4 (§4.1–§4.2).</p>
</details>

<details>
<summary><h3>C. Berkas uji representasi polinomial</h3></summary>
<p><strong>Catatan:</strong> ID B30-19C; Untuk aksi sl<sub>2</sub> pada P<sub>2</sub> = rentang{x<sup>2</sup>, xy, y<sup>2</sup>}, ketiga polinomial tersebut bebas linear. Karena itu, dimensi P<sub>2</sub> adalah 3. Klaim sifat modul dibatasi pada medan dan aksi yang dinyatakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan dimensi P<sub>2</sub> serta memeriksa aksi sl<sub>2</sub> pada ruang polinomial homogen derajat dua.</p>
<h4>Poin bahasan</h4>
<p>• Menuliskan aksi unsur e, f, h untuk m = 2. • Memeriksa relasi braket. • Menghitung dimensi dari basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>P<sub>2</sub> adalah ruang polinomial homogen derajat dua dalam x dan y, dengan basis x<sup>2</sup>, xy, y<sup>2</sup>. Untuk aksi standar, e = x∂/∂y, f = y∂/∂x, dan h = x∂/∂x − y∂/∂y.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan e, f, dan h pada setiap unsur basis menggunakan aturan turunan polinomial. Langkah 2: Catat hasil dalam basis x<sup>2</sup>, xy, y<sup>2</sup> dan periksa [h,e] = 2e, [h,f] = −2f, [e,f] = h. Langkah 3: Hitung tiga unsur basis bebas linear, sehingga dimensi P<sub>2</sub> = 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: e(x<sup>2</sup>) = 0, e(xy) = x<sup>2</sup>, dan e(y<sup>2</sup>) = 2xy. Latihan: Hitung f(x<sup>2</sup>) untuk aksi yang didefinisikan di atas. (Kunci: f(x<sup>2</sup>) = y∂(x<sup>2</sup>)/∂x = 2xy.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menggunakan aksi standar pada polinomial homogen derajat dua. Pernyataan tentang ketaktereduksian memerlukan pembuktian tersendiri dan tidak boleh diperluas ke medan sembarang hanya dari hitungan dimensi.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-19A; Pemakai: B30-19E; Orientasi: Gunakan basis eksplisit untuk memeriksa aksi dan relasi representasi sebelum menarik kesimpulan tentang modul; Catatan: ID B30-19C; dimensi P<sub>2</sub> adalah 3; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab II (§7.1–§7.2); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 7 (§7.1–§7.2).</p>
</details>

<details>
<summary><h3>D. Berkas uji derivasi luar</h3></summary>
<p><strong>Catatan:</strong> ID B30-19D; Pada H dengan [x,y] = z dan D = diag(3,−1,2) relatif terhadap basis x, y, z, koefisien z pada D([x,y]) adalah 2. Pemeriksaan derivasi harus dilakukan pada semua pasangan basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa aturan derivasi bagi D dan mengidentifikasi mengapa D bukan derivasi dalam pada H.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan aksi D pada basis H. • Memeriksa aturan Leibniz untuk braket. • Membandingkan derivasi dalam dengan aksi pada pusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan linear D adalah derivasi jika D([u,v]) = [D(u),v] + [u,D(v)] untuk semua u dan v. Derivasi dalam berbentuk ad(a), dengan ad(a)(u) = [a,u].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan Dx = 3x, Dy = −y, dan Dz = 2z. Langkah 2: Untuk pasangan x,y, bandingkan D([x,y]) = D(z) = 2z dengan [Dx,y] + [x,Dy] = [3x,y] + [x,−y] = 3z − z = 2z. Langkah 3: Periksa pasangan lain dengan braket nol; kedua ruas bernilai nol, sehingga D merupakan derivasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada pasangan x,y, kedua ruas aturan derivasi sama dengan 2z. Namun, setiap derivasi dalam ad(a) memetakan z ke [a,z] = 0 karena z sentral. Karena Dz = 2z ≠ 0, D bukan derivasi dalam. Latihan: Apakah D dapat menjadi derivasi dalam jika Dz ≠ 0 sementara z tetap sentral? (Kunci: Tidak, sebab ad(a)(z) = [a,z] = 0 untuk setiap a.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memakai struktur H, pusat ℚz, dan medan berkarakteristik nol. Kesimpulan tentang D tidak otomatis berlaku untuk derivasi lain atau aljabar Lie lain.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-08E, B30-11E, B30-19A; Pemakai: B30-19E; Orientasi: Gunakan aturan derivasi dan perilaku pemetaan pada pusat untuk membedakan derivasi dalam dari derivasi lain; Catatan: ID B30-19D; D memenuhi aturan derivasi, tetapi bukan derivasi dalam; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§1.3); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 1 (§1.3) dan Bab 2 (§2.3).</p>
</details>

<details>
<summary><h3>E. Peta pemilik hasil Lie</h3></summary>
<p><strong>Catatan:</strong> ID B30-19E; Untuk aljabar Lie abelian berdimensi satu dengan basis t, pemetaan ρ(t) = diag(1,0) pada ℚ<sup>2</sup> menentukan aksi linear. Jejak ρ(t) adalah 1. Aksi aljabar Lie tidak sama dengan representasi grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jejak operator ρ(t) dan menjelaskan syarat agar ρ menjadi representasi aljabar Lie.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan perhitungan aljabar linear. • Membedakan modul aljabar Lie dari representasi grup. • Membatasi penggunaan istilah diferensial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi aljabar Lie ρ: L → End(V) adalah pemetaan linear yang memenuhi ρ([u,v]) = ρ(u)∘ρ(v) − ρ(v)∘ρ(u). Untuk aljabar abelian, syarat ini mengharuskan operator citra saling komutatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis matriks ρ(t) = diag(1,0) pada basis standar ℚ<sup>2</sup>. Langkah 2: Jumlahkan unsur diagonal, yaitu 1 + 0. Langkah 3: Peroleh tr(ρ(t)) = 1 dan periksa syarat braket pada pasangan basis aljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Karena aljabar Lie berdimensi satu ini abelian, [t,t] = 0. Komutator matriks ρ(t) dengan dirinya sendiri juga nol, sehingga syarat representasi terpenuhi; jejaknya 1. Latihan: Hitung jejak matriks diag(2,−1) yang ditetapkan sebagai citra t. (Kunci: 2 + (−1) = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh hanya menetapkan representasi aljabar Lie pada ruang vektor ℚ<sup>2</sup>. Representasi grup hingga dan aksi lipatan memerlukan kerangka serta hipotesis tersendiri; keduanya tidak disimpulkan dari matriks ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: B30-19A, B30-19B, B30-19C, B30-19D; Pemakai: pembahasan lanjutan tentang representasi aljabar Lie; Orientasi: Gunakan syarat komutator untuk memeriksa representasi dan pisahkan hasil aljabar Lie dari hasil tentang grup; Catatan: ID B30-19E; jejak ρ(t) adalah 1 dan aljabarnya abelian; Sumber: J. E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab I (§2.2) dan Bab II (§6.1); K. Erdmann &amp; M. J. Wildon, Introduction to Lie Algebras (2006), Bab 2 (§2.2) dan Bab 6 (§6.1).</p>
</details>
</details>
