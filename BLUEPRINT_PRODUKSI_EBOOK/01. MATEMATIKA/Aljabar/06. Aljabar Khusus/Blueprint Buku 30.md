<h1>Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar</h1>
<h2>Daftar Bab Buku 30</h2>
<details>
<summary><h2>Bab 1: Aksioma braket dan karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aljabar Lie, komutator, derivasi, homomorfisme, dan contoh dasar. Grup Lie dan struktur manifold dibahas dalam cabang geometri dan topologi; teori grup abstrak dibahas dalam Buku 12–16. Sifat berganti-tanda digunakan sebagai aksioma, bukan sifat anti-simetris. Sepanjang bab, k adalah medan, L ruang vektor, dan [−,−] pemetaan bilinear berganti-tanda yang memenuhi identitas Jacobi berupa jumlah siklik nol. Contoh utama menggunakan ℚ atau ℂ, kecuali contoh penyangkal terkait karakteristik 2.</p>

<details>
<summary><h3>A. Braket bilinear</h3></summary>
<p><strong>Catatan:</strong> Kembangkan tiap nilai braket sebelum memakai sifat berganti-tanda atau Jacobi. Jika [a,c]=a dan [b,c]=b, bilinearitas menentukan [2a+b,c].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengembangkan braket dengan bilinearitas dan menentukan koefisien vektor basis hasilnya.</p>
<h4>Poin bahasan</h4>
<p>• Sifat aditif pada kedua masukan; • kesamaan skalar pada kedua masukan; • konstanta struktur dalam suatu basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Braket Lie ialah pemetaan bilinear berganti-tanda yang memenuhi identitas Jacobi. Untuk basis {e₁, …, eₙ}, konstanta struktur cᵢⱼᵣ ditentukan oleh [eᵢ,eⱼ]=∑ᵣ cᵢⱼᵣeᵣ. Berganti-tanda berarti [x,x]=0 untuk setiap x∈L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan [2a+b,c]=2[a,c]+[b,c] dengan bilinearitas. Langkah 2: Substitusikan [a,c]=a dan [b,c]=b. Langkah 3: Jumlahkan hasil dan baca koefisien a dalam basis yang memuat a dan b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Misalkan [a,c]=a dan [b,c]=b. Langkah 1: [2a+b,c]=2[a,c]+[b,c]. Langkah 2: Substitusi menghasilkan 2a+b. Langkah 3: Koefisien a adalah 2 dan koefisien b adalah 1. Hasil ini berasal dari bilinearitas, bukan identitas Jacobi. Latihan: tentukan [3a,c] untuk data yang sama (Kunci: 3a).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini hanya memakai bilinearitas. Untuk memperoleh aljabar Lie, braket tetap harus memenuhi sifat berganti-tanda dan identitas Jacobi. Contoh utama menggunakan ruang berdimensi hingga atas ℚ atau ℂ.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi ruang vektor dan pemetaan bilinear. Pemakai: subbab B, C, D, dan E. Pengembangan braket saja belum membuktikan bahwa braket mendefinisikan aljabar Lie.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>B. Sifat berganti-tanda menghasilkan sifat anti-simetris</h3></summary>
<p><strong>Catatan:</strong> Dari [x,x]=0, terapkan sifat berganti-tanda pada x+y dan gunakan bilinearitas untuk menghubungkan [x,y] dengan [y,x]. Argumen ini berlaku juga pada karakteristik 2, saat tanda minus dan plus berimpit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan [x,y]=−[y,x] dari sifat berganti-tanda dan bilinearitas, tanpa menjadikannya aksioma terpisah.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan [x+y,x+y]; • menggunakan [x,x]=[y,y]=0; • memahami peran karakteristik medan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan bilinear β berganti-tanda jika β(x,x)=0 untuk semua x. Ekspansi β(x+y,x+y) memuat dua suku silang. Sifat anti-simetris berarti β(x,y)=−β(y,x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis 0=[x+y,x+y]. Langkah 2: Kembangkan menjadi [x,x]+[x,y]+[y,x]+[y,y]. Langkah 3: Hapus suku diagonal sehingga [x,y]+[y,x]=0, atau [x,y]=−[y,x].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil [x,y]=4e, [y,x]=−4e, dan [x,x]=[y,y]=0. Langkah 1: Kembangkan [x+y,x+y]=[x,x]+[x,y]+[y,x]+[y,y]. Langkah 2: Substitusi menghasilkan 0+4e−4e+0. Langkah 3: Hasilnya 0e=0, sesuai sifat berganti-tanda. Latihan: jika [x,y]=5e dan [x,x]=[y,y]=0, tentukan [y,x] dan [x+y,x+y] (Kunci: [y,x]=−5e dan [x+y,x+y]=0).</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan memerlukan bilinearitas dan sifat berganti-tanda, serta berlaku pada semua karakteristik. Sebaliknya, anti-simetri saja tidak selalu menjamin sifat berganti-tanda pada karakteristik 2.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A mengenai bilinearitas. Pemakai: subbab C untuk bentuk Jacobi dan subbab E untuk contoh penyangkal. Jangan menyamakan sifat anti-simetris dengan sifat berganti-tanda tanpa memperhatikan karakteristik.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>C. Identitas Jacobi dalam dua bentuk</h3></summary>
<p><strong>Catatan:</strong> Identitas Jacobi dapat ditulis sebagai jumlah siklik nol atau sebagai pernyataan bahwa ad_x merupakan derivasi. Kedua bentuk setara jika braket anti-simetris; bentuk derivasi berguna untuk menghitung braket bertingkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali bentuk siklik Jacobi dan mengubahnya menjadi identitas derivasi dengan tanda yang benar.</p>
<h4>Poin bahasan</h4>
<p>• Menyusun jumlah siklik; • menggunakan anti-simetri untuk mengubah urutan masukan; • mengenali ad_x sebagai derivasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas Jacobi ialah [x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0 untuk semua x,y,z∈L. Notasi ad_x(y)=[x,y]. Bentuk derivasi yang setara ialah [x,[y,z]]=[[x,y],z]+[y,[x,z]].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Mulai dari jumlah siklik Jacobi. Langkah 2: Ganti [y,[z,x]] dengan −[y,[x,z]] dan [z,[x,y]] dengan −[[x,y],z], memakai anti-simetri. Langkah 3: Susun ulang untuk memperoleh [x,[y,z]]=[[x,y],z]+[y,[x,z]].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada sl₂(ℚ), gunakan [h,e]=2e, [h,f]=−2f, dan [e,f]=h. Periksa bentuk derivasi untuk x=e, y=h, z=f. Langkah 1: [e,[h,f]]=[e,−2f]=−2[e,f]=−2h. Langkah 2: [[e,h],f]=[−2e,f]=−2h. Langkah 3: [h,[e,f]]=[h,h]=0. Ruas kanan −2h+0=−2h, sama dengan ruas kiri. Latihan: hitung [h,[e,f]] (Kunci: 0).</p>
<h4>Batas Cakupan</h4>
<p>Perubahan bentuk memakai anti-simetri, yang dalam aljabar Lie mengikuti sifat berganti-tanda dan bilinearitas. Pemeriksaan satu pilihan x,y,z bukan bukti Jacobi untuk semua unsur.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A untuk bilinearitas dan subbab B untuk anti-simetri. Pemakai: subbab D untuk aljabar Lie abelian dan subbab E untuk contoh penyangkal. Jacobi harus berlaku untuk setiap tiga unsur.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>D. Aljabar Lie abelian</h3></summary>
<p><strong>Catatan:</strong> Aljabar Lie abelian memiliki semua braket bernilai nol. Struktur ini dapat diberikan pada ruang vektor apa pun, termasuk ruang yang memiliki unsur tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung braket pada aljabar Lie abelian dan menjelaskan pemenuhan identitas Jacobi.</p>
<h4>Poin bahasan</h4>
<p>• Menetapkan braket identik nol; • membedakan aljabar Lie abelian dari ruang vektor nol; • memeriksa sifat berganti-tanda dan Jacobi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang vektor L dengan [x,y]=0 untuk semua x,y∈L disebut aljabar Lie abelian. Braket nol memenuhi bilinearitas, sifat berganti-tanda, dan Jacobi karena setiap suku bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan definisi [u,v]=0 untuk setiap u,v∈L. Langkah 2: Substitusikan kombinasi linear yang diberikan. Langkah 3: Pastikan setiap suku dalam identitas Jacobi bernilai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil L=ℚ² dengan basis x,y dan braket nol. Langkah 1: Gunakan masukan 2x+3y dan x−y. Langkah 2: Menurut definisi, [2x+3y,x−y]=0. Langkah 3: Koefisien x dan y hasilnya masing-masing 0; ketiga suku Jacobi juga nol. L bukan ruang vektor nol karena dimensinya 2. Latihan: hitung [4x−y,2x+5y] (Kunci: 0).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menjelaskan struktur berbraket nol, bukan seluruh aljabar Lie. Ruang vektor boleh berdimensi berapa pun; periksa aksioma dengan definisi braket.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A mengenai bilinearitas dan subbab C mengenai Jacobi. Pemakai: pembahasan subaljabar, ideal, dan struktur pada bab berikut. Braket nol tidak mengharuskan ruang vektornya nol.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>E. Sertifikat kegagalan identitas Jacobi</h3></summary>
<p><strong>Catatan:</strong> Operasi bilinear berganti-tanda belum tentu merupakan braket Lie. Satu tiga unsur dengan jumlah siklik tidak nol cukup menjadi saksi kegagalan Jacobi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa Jacobi pada tiga unsur dan memakai hasil tak nol sebagai contoh penyangkal.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan nilai operasi pada pasangan basis; • menghitung jumlah siklik; • menolak sifat aljabar Lie dengan hasil tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil V=ℚa⊕ℚb⊕ℚc dan operasi bilinear berganti-tanda β dengan β(a,b)=a, β(b,c)=b, dan β(c,a)=c. Nilai pasangan terbalik mengikuti anti-simetri dan nilai diagonal nol. Operasi ini belum diasumsikan memenuhi Jacobi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung β(a,β(b,c)), β(b,β(c,a)), dan β(c,β(a,b)) secara terpisah. Langkah 2: Substitusikan nilai pasangan basis. Langkah 3: Jumlahkan; hasil tak nol menunjukkan kegagalan Jacobi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Periksa Jacobi untuk (a,b,c). Langkah 1: β(b,c)=b, sehingga β(a,β(b,c))=β(a,b)=a. Langkah 2: β(c,a)=c, sehingga β(b,β(c,a))=β(b,c)=b. Langkah 3: β(a,b)=a, sehingga β(c,β(a,b))=β(c,a)=c. Jumlahnya a+b+c, tidak nol karena a,b,c bebas linear. Jadi β bukan braket Lie. Latihan: tetapkan β(u,v)=u, β(v,w)=v, β(w,u)=0 pada basis u,v,w, dengan β bilinear dan berganti-tanda; hitung jumlah Jacobi pada (u,v,w) (Kunci: u, sehingga β bukan braket Lie).</p>
<h4>Batas Cakupan</h4>
<p>Satu kegagalan Jacobi menolak struktur aljabar Lie, tetapi satu hasil nol tidak membuktikan Jacobi secara umum. Operasi contoh tetap bilinear dan berganti-tanda; kegagalannya terletak pada Jacobi.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A untuk bilinearitas, B untuk anti-simetri, dan C untuk bentuk siklik Jacobi. Pemakai: latihan pemeriksaan aksioma pada struktur berdimensi lebih tinggi. Gunakan nilai pasangan basis secara konsisten.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Komutator dari aljabar asosiatif</h2></summary>
<p><strong>Catatan:</strong> Pembatalan kata membuktikan identitas Jacobi secara umum. Pada aljabar asosiatif A atas medan k, definisikan [x, y] = xy − yx. Pada M<sub>n</sub>(k), komutator menjadikan matriks aljabar Lie. Perkalian A tidak harus komutatif, dan komutator umumnya tidak asosiatif.</p>

<details>
<summary><h3>A. Komutator berganti-tanda</h3></summary>
<p><strong>Catatan:</strong> Untuk X = 2E<sub>12</sub> + 3E<sub>21</sub>, hasil kali silang pada X² menghasilkan 6E<sub>11</sub> + 6E<sub>22</sub>. Namun [X, X] = X² − X² = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan komutator suatu unsur dengan dirinya sendiri bernilai nol dan menghitung contoh matriks sederhana.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung xx − xx; • membuktikan kelinearan melalui distributivitas; • memperhatikan karakteristik medan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komutator didefinisikan sebagai [x, y] = xy − yx. Sifat asosiatif dan distributif perkalian membuktikan identitas Jacobi. Komutator berganti-tanda karena [x, x] = xx − xx = 0. Jika karakteristik medan bukan dua, hal ini sejalan dengan [x, y] = −[y, x].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan [x, y] = xy − yx dan kembangkan hasil kali. Langkah 2: Untuk [x, x], bandingkan xx dan −xx. Langkah 3: Pada X = 2E<sub>12</sub> + 3E<sub>21</sub>, gunakan E<sub>ij</sub>E<sub>kl</sub> = δ<sub>jk</sub>E<sub>il</sub> dan pastikan [X, X] = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil X = 2E<sub>12</sub> + 3E<sub>21</sub>. Perkalian silang dalam X² menghasilkan 6E<sub>11</sub> + 6E<sub>22</sub>. Verifikasi: (1) [X, X] = X² − X²; (2) koefisien E<sub>11</sub> adalah 6 − 6 = 0; (3) koefisien E<sub>22</sub> juga 6 − 6 = 0. Jadi [X, X] = 0. Selain itu, [I, X] = IX − XI = 0. Latihan: Hitung [Y, Y] untuk Y = E<sub>12</sub> + 4E<sub>21</sub>. (Kunci: [Y, Y] = 0 karena Y² − Y² = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku pada aljabar asosiatif atas medan k tanpa memerlukan perkalian komutatif. Identitas berganti-tanda saja tidak membuktikan Jacobi.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi komutator pada pembuka bab. Pemakai: subbab B sampai E. Pengembangan dan pengelompokan suku pada subbab ini digunakan untuk membuktikan Jacobi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>B. Pembatalan identitas Jacobi</h3></summary>
<p><strong>Catatan:</strong> Dalam [x, [y, z]] + [y, [z, x]] + [z, [x, y]], setiap kata muncul dengan tanda berlawanan. Pembatalan ini bergantung pada sifat asosiatif perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa pembatalan koefisien xyz dan memahami pembuktian Jacobi dengan pengelompokan suku.</p>
<h4>Poin bahasan</h4>
<p>• Mengembangkan komutator bersarang; • memasangkan suku bertanda berlawanan; • menggunakan sifat asosiatif pada A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas Jacobi ialah [x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0. Kata xyz menyatakan hasil kali berurutan unsur x, y, dan z. Gunakan aturan [u, v] = uv − vu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kembangkan komutator bagian dalam pada ketiga suku. Langkah 2: Kembangkan komutator luar dan catat tanda setiap kata. Langkah 3: Pasangkan kata yang sama; seluruh koefisien menjadi nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x = a, y = b, z = c, ketiga suku berturut-turut menjadi abc − acb − bca + cba, bca − bac − cab + acb, dan cab − cba − abc + bac. Verifikasi: abc muncul dengan koefisien 1 − 1 = 0; bca dengan −1 + 1 = 0; acb dengan −1 + 1 = 0; cba dengan 1 − 1 = 0; bac dengan −1 + 1 = 0; cab dengan −1 + 1 = 0. Jadi jumlahnya nol. Latihan: Kembangkan jumlah Jacobi untuk p, q, r dan periksa koefisien pqr. (Kunci: Koefisien pqr ialah 1 − 1 = 0; kata lainnya juga saling meniadakan.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku pada aljabar asosiatif. Ketiga suku siklik harus dikembangkan; memeriksa satu kata saja tidak cukup.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A, yaitu aturan xy − yx. Pemakai: subbab C, yang menerapkan komutator pada matriks.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>C. Matriks satuan</h3></summary>
<p><strong>Catatan:</strong> Matriks satuan E<sub>ij</sub> bernilai 1 pada posisi (i, j) dan 0 di tempat lain. Perkaliannya memenuhi E<sub>ij</sub>E<sub>kl</sub> = δ<sub>jk</sub>E<sub>il</sub>, dengan δ<sub>jk</sub> = 1 jika j = k dan 0 jika j ≠ k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung komutator matriks satuan dan menentukan koefisien matriks satuan dalam hasilnya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan aturan perkalian matriks satuan; • menurunkan rumus komutator; • mencocokkan indeks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk matriks satuan E<sub>ij</sub> dan E<sub>kl</sub>, berlaku [E<sub>ij</sub>, E<sub>kl</sub>] = δ<sub>jk</sub>E<sub>il</sub> − δ<sub>li</sub>E<sub>kj</sub>. Rumus ini mengikuti aturan indeks, bukan perkalian komutatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung E<sub>ij</sub>E<sub>kl</sub> dengan memeriksa j = k. Langkah 2: Hitung E<sub>kl</sub>E<sub>ij</sub> dengan memeriksa l = i. Langkah 3: Kurangkan hasil kedua dari hasil pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung [E<sub>12</sub>, E<sub>23</sub>]. Verifikasi: (1) E<sub>12</sub>E<sub>23</sub> = E<sub>13</sub>, karena indeks tengah cocok; (2) E<sub>23</sub>E<sub>12</sub> = 0, karena 3 ≠ 1; (3) selisihnya E<sub>13</sub>. Koefisien E<sub>13</sub> adalah 1. Selain itu, [E<sub>12</sub>, E<sub>21</sub>] = E<sub>11</sub> − E<sub>22</sub>. Latihan: Hitung [E<sub>23</sub>, E<sub>32</sub>]. (Kunci: E<sub>22</sub> − E<sub>33</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk matriks persegi berukuran sama. Hitung kedua urutan perkalian secara terpisah sebelum mengurangkannya.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan B, yaitu definisi komutator dan sifat Lie-nya. Pemakai: subbab D untuk menghitung jejak komutator.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>D. Jejak komutator</h3></summary>
<p><strong>Catatan:</strong> Jejak matriks X ialah tr(X) = ∑<sub>i</sub>X<sub>ii</sub>. Untuk matriks persegi X dan Y, tr(XY) = tr(YX), sehingga jejak [X, Y] = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung jejak komutator dan menjelaskan pembatalan dalam jumlah indeks.</p>
<h4>Poin bahasan</h4>
<p>• Menulis jejak sebagai jumlah unsur diagonal; • menukar indeks; • membuktikan tr([X, Y]) = 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika X = (X<sub>ij</sub>) dan Y = (Y<sub>ij</sub>), maka tr(XY) = ∑<sub>i,j</sub>X<sub>ij</sub>Y<sub>ji</sub>. Menukar nama indeks i dan j menghasilkan tr(YX). Karena itu, jejak setiap komutator matriks bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan [X, Y] = XY − YX. Langkah 2: Tulis tr(XY) dan tr(YX) sebagai jumlah unsur diagonal. Langkah 3: Tukar indeks pada salah satu jumlah dan simpulkan tr([X, Y]) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil X = 2E<sub>12</sub> dan Y = 3E<sub>21</sub>. Verifikasi: (1) XY = 6E<sub>11</sub>; (2) YX = 6E<sub>22</sub>; (3) [X, Y] = 6E<sub>11</sub> − 6E<sub>22</sub>, sehingga tr([X, Y]) = 6 − 6 = 0. Matriks berjejak nol tertutup terhadap komutator, tetapi belum tentu terhadap perkalian biasa. Latihan: Hitung jejak [4E<sub>12</sub>, 2E<sub>21</sub>]. (Kunci: Komutatornya 8E<sub>11</sub> − 8E<sub>22</sub>, jadi jejaknya 8 − 8 = 0.)</p>
<h4>Batas Cakupan</h4>
<p>X dan Y harus persegi berukuran sama. Jejak komutator nol tidak berarti komutatornya selalu matriks nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab C, yaitu aturan perkalian matriks satuan. Pemakai: pembahasan aljabar matriks berjejak nol pada bab berikutnya.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<details>
<summary><h3>E. Komutator tidak asosiatif</h3></summary>
<p><strong>Catatan:</strong> Perkalian matriks bersifat asosiatif, tetapi komutator umumnya tidak. Contoh pada aljabar Lie sl<sub>2</sub>(Q) memperlihatkan perbedaannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dua susunan komutator bersarang untuk menunjukkan bahwa komutator bukan perkalian asosiatif.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung komutator bersarang pada sl<sub>2</sub>; • membandingkan hasil; • membedakan asosiativitas perkalian matriks dan komutator.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan unsur e, f, h dengan relasi [h, e] = 2e, [e, f] = h, dan [h, h] = 0. Jika komutator asosiatif, maka [[h, e], f] = [h, [e, f]], tetapi contoh ini menunjukkan sebaliknya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung komutator bagian dalam pada [[h, e], f]. Langkah 2: Hitung bagian dalam pada [h, [e, f]]. Langkah 3: Bandingkan hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam sl<sub>2</sub>(Q), bandingkan [[h, e], f] dengan [h, [e, f]]. Verifikasi: (1) [h, e] = 2e, sehingga [[h, e], f] = [2e, f] = 2[e, f] = 2h; (2) [e, f] = h, sehingga [h, [e, f]] = [h, h] = 0; (3) selisihnya 2h, yang tidak nol karena h ≠ 0. Jadi komutator tidak asosiatif. Latihan: Hitung [[h, e], f] − [h, [e, f]] untuk relasi yang sama. (Kunci: Hasilnya 2h.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh berlaku pada sl<sub>2</sub>(Q), dengan 2 ≠ 0 dan h ≠ 0. Ketidak-asosiatifan komutator tidak bertentangan dengan asosiativitas perkalian matriks.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan C, yaitu definisi komutator dan perhitungan matriks. Pemakai: bab tentang subaljabar dan subaljabar yang dibangkitkan, yang menggunakan komutator sebagai operasi aljabar Lie.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2; Erdmann &amp; Wildon (2006) Bab 1.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (1972), §1.1–§1.2; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (2006), Bab 1–2.</p>
</details>
<details>
<summary><h2>Bab 3: Subaljabar dan subaljabar yang dibangkitkan</h2></summary>
<p><strong>Catatan:</strong> Rentang linear belum tentu tertutup terhadap braket. Subruang S dari aljabar Lie L disebut subaljabar jika [S,S] ⊆ S. Subaljabar yang dibangkitkan suatu himpunan ialah irisan semua subaljabar yang memuatnya. Subaljabar belum tentu ideal.</p>
<details>
<summary><h3>A. Uji ketertutupan pada basis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah subruang merupakan subaljabar dengan memeriksa braket pasangan basisnya.</p>
<h4>Poin bahasan</h4>
<p>Manfaatkan sifat bilinear braket: periksa pasangan basis dan pastikan hasilnya berada dalam rentang yang diuji.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang S ⊆ L merupakan subaljabar Lie apabila [x,y] ∈ S untuk setiap x,y ∈ S. Jika S direntang s₁, …, sᵣ, cukup periksa braket pasangan unsur basis karena braket bersifat bilinear. span(h,e) menyatakan rentang linear h dan e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan basis subruang. Langkah 2: Hitung braket setiap pasangan basis, termasuk pasangan berulang jika perlu. Langkah 3: Nyatakan hasil sebagai kombinasi linear basis; subruang tertutup jika semua hasil berada dalam rentangnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam aljabar Lie Borel berdimensi dua, ambil basis h,e dengan [h,e] = e, [e,h] = −e, dan [h,h] = [e,e] = 0. Uji S = span(h,e). Langkah 1: Pasangan basisnya (h,h), (h,e), (e,h), dan (e,e). Langkah 2: Hasilnya berturut-turut 0, e, −e, dan 0. Langkah 3: Semua hasil merupakan kombinasi h dan e; jadi S tertutup dan merupakan subaljabar. Koefisien e dalam [h,e] adalah 1, dan hasilnya tetap di S. Latihan: Uji span(h) pada aljabar yang sama. (Kunci: [h,h] = 0, maka span(h) tertutup dan merupakan subaljabar.)</p>
<h4>Batas Cakupan</h4>
<p>Uji ini mengandaikan braket bilinear dan L memenuhi identitas aljabar Lie, termasuk identitas Jacobi. Ketertutupan hanya membuktikan bahwa S subaljabar, bukan ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: sifat bilinear braket dan basis. Pemakai: subbab B, C, D, dan E. Uji ini menjadi dasar untuk membedakan subaljabar, pembangkitan, jumlah subaljabar, dan ideal.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1–§1.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
<details>
<summary><h3>B. Irisan subaljabar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan irisan dua subaljabar dan menjelaskan mengapa irisan itu juga subaljabar.</p>
<h4>Poin bahasan</h4>
<p>Irisan berisi unsur yang berada di kedua subruang. Periksa keanggotaan dan ketertutupan braket pada keduanya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subaljabar S,T ⊆ L, S ∩ T memuat unsur yang berada di S sekaligus T. Jika x,y ∈ S ∩ T, keduanya berada di S dan T. Maka [x,y] berada di keduanya, sehingga [x,y] ∈ S ∩ T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan unsur yang memenuhi syarat keanggotaan pada kedua subruang. Langkah 2: Ambil x,y dalam irisan dan gunakan ketertutupan S serta T. Langkah 3: Hitung basis dan dimensi irisan, lalu simpulkan bahwa irisan merupakan subaljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sl₂(Q), ambil basis h,e,f dengan [h,e] = 2e, [h,f] = −2f, dan [e,f] = h. Tetapkan S = span(h,e) dan T = span(h,f). Langkah 1: S memuat ah + be, sedangkan T memuat ch + df. Kesamaan unsur mengharuskan b = d = 0 karena h,e,f bebas linear. Langkah 2: S ∩ T = span(h), berdimensi 1. Langkah 3: [h,h] = 0, sehingga irisan tertutup dan merupakan subaljabar. Rumus dimensi memberi dim S + dim T − dim(S + T) = 2 + 2 − 3 = 1. Latihan: Tentukan dimensi span(h,e) ∩ span(e,f). (Kunci: Irisannya span(e), berdimensi 1.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk irisan sejumlah subaljabar dalam aljabar Lie yang sama. Rumus dimensi digunakan pada ruang berdimensi hingga; periksa pula perhitungan basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: uji ketertutupan subbab A. Pemakai: subbab C tentang pembangkitan dan D tentang jumlah. Berbeda dari jumlah, irisan dua subaljabar selalu tertutup terhadap braket.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1–§1.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
<details>
<summary><h3>C. Pembangkitan dengan kata-kata braket</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun subaljabar terkecil yang memuat himpunan tertentu dengan menambahkan hasil braket yang belum termuat.</p>
<h4>Poin bahasan</h4>
<p>Mulai dari rentang linear pembangkit, tambahkan hasil braket berulang kali, dan hentikan saat ruang tidak bertambah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subaljabar yang dibangkitkan A ialah irisan semua subaljabar yang memuat A. Prosedur bertahap ditulis S₀ = span(A), Sₙ₊₁ = Sₙ + [Sₙ,Sₙ]. Pada dimensi hingga, tahap stabil merupakan subaljabar yang dibangkitkan A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk S₀ dengan merentang semua pembangkit. Langkah 2: Hitung braket unsur yang diperoleh dan tambahkan hasil yang belum berada dalam ruang. Langkah 3: Ulangi hingga tertutup, lalu pastikan hasilnya terkandung dalam setiap subaljabar yang memuat pembangkit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sl₂(Q), ambil pembangkit e dan f, dengan [e,f] = h, [h,e] = 2e, dan [h,f] = −2f. Langkah 1: S₀ = span(e,f), berdimensi 2. Langkah 2: [e,f] = h menambah unsur bebas linear, sehingga S₁ = span(e,f,h), berdimensi 3. Langkah 3: Braket antarelemen basis S₁ tetap berada di S₁, sesuai relasi tersebut. Jadi subaljabar yang dibangkitkan e dan f adalah seluruh sl₂(Q). Latihan: Dalam aljabar Lie yang sama, tentukan subaljabar yang dibangkitkan h saja. (Kunci: span(h), sebab [h,h] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Proses bertahap menggunakan aljabar Lie berdimensi hingga agar rangkaian ruang yang bertambah akhirnya stabil. Hasil braket baru tidak selalu bebas linear dari unsur sebelumnya.</p>
<h4>Keterkaitan</h4>
<p>Alat: uji basis pada subbab A dan relasi braket aljabar. Pemakai: subbab D, yang membandingkan jumlah subaljabar dengan subaljabar yang dibangkitkan oleh gabungannya.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1–§1.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
<details>
<summary><h3>D. Jumlah subaljabar dapat gagal menjadi subaljabar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji ketertutupan jumlah dua subaljabar terhadap braket silang.</p>
<h4>Poin bahasan</h4>
<p>Jumlah dua subruang merupakan subruang. Agar menjadi subaljabar, braket unsur dari kedua subruang juga harus berada di dalamnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang S,T ⊆ L, S + T = {s + t : s ∈ S, t ∈ T}. Jika S dan T subaljabar, braket internal masing-masing berada di S atau T. Namun, [s,t] untuk s ∈ S dan t ∈ T belum tentu berada di S + T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan basis S + T. Langkah 2: Hitung braket antara unsur basis S dan T. Langkah 3: Uji apakah semua hasil termasuk S + T; satu hasil di luar cukup menyangkal ketertutupan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sl₂(Q), tetapkan S = span(e) dan T = span(f). Keduanya berdimensi 1 dan merupakan subaljabar karena [e,e] = [f,f] = 0. Langkah 1: S + T = span(e,f). Langkah 2: Braket silang [e,f] = h. Langkah 3: h tidak berada di span(e,f), sebab e,f,h bebas linear. Jadi S + T bukan subaljabar. Koefisien h dalam hasil braket adalah 1, bukan 0, sehingga hasil itu di luar jumlah. Latihan: Apakah span(e) + span(h) subaljabar dalam sl₂(Q)? (Kunci: Tidak; [h,e] = 2e berada dalam jumlah, demikian pula [e,h] = −2e. Jadi ya, jumlah tersebut subaljabar.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menunjukkan kemungkinan gagal, bukan kegagalan setiap pasangan. S + T merupakan subaljabar jika semua braket silang berada di dalamnya.</p>
<h4>Keterkaitan</h4>
<p>Alat: pembangkitan subaljabar pada subbab C dan uji ketertutupan pada subbab A. Pemakai: subbab E, yang membedakan ketertutupan internal dari syarat ideal.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1–§1.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
<details>
<summary><h3>E. Subaljabar yang bukan ideal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan syarat subaljabar dan ideal melalui braket dengan unsur di luar subruang.</p>
<h4>Poin bahasan</h4>
<p>Subaljabar tertutup terhadap braket internal. Ideal I harus memenuhi [L,I] ⊆ I, sehingga pengujian melibatkan unsur aljabar Lie di luar I.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang I ⊆ L disebut ideal jika [x,y] ∈ I untuk semua x ∈ L dan y ∈ I. Setiap ideal merupakan subaljabar, tetapi tidak setiap subaljabar merupakan ideal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa ketertutupan subruang kandidat terhadap braket sesama unsurnya. Langkah 2: Pilih x ∈ L dan y dalam kandidat. Langkah 3: Hitung [x,y]; jika hasilnya di luar subruang, kandidat bukan ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sl₂(Q), tetapkan I = span(h). Langkah 1: [h,h] = 0, maka I tertutup dan merupakan subaljabar. Langkah 2: Pilih e ∈ sl₂(Q) dan h ∈ I. Langkah 3: Relasi [e,h] = −2e memberi hasil dengan koefisien e sebesar −2. Karena e tidak berada dalam span(h), [e,h] ∉ I; akibatnya I bukan ideal. Latihan: Apakah span(e) ideal dalam sl₂(Q)? (Kunci: Tidak, sebab [f,e] = −h tidak berada dalam span(e).)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini berlaku atas Q dan memakai relasi baku sl₂(Q). Untuk struktur atau medan lain, periksa kembali relasi dan kebebasan linear sebelum menyimpulkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: uji ketertutupan subaljabar pada subbab A. Pemakai: pembahasan ideal dan operasi ideal. Pemeriksaan braket internal tidak menggantikan syarat [L,I] ⊆ I.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.1–§1.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Ideal dan operasi ideal</h2></summary>
<p><strong>Catatan:</strong> Ideal I pada aljabar Lie L adalah subruang dengan [L, I] ⊆ I, yakni syarat yang berlaku untuk setiap unsur L. Pusat Z(L) terdiri atas unsur yang berbraket nol dengan seluruh L. Dimensi dihitung atas medan yang dinyatakan.</p>

<details>
<summary><h3>A. Kernel sebagai ideal pendahuluan</h3></summary>
<p><strong>Catatan:</strong> Kernel homomorfisme aljabar Lie merupakan ideal karena homomorfisme mempertahankan braket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa kernel homomorfisme merupakan ideal dan menghitung dimensinya dalam contoh dua dimensi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi kernel; • pelestarian braket; • syarat ideal [L, I] ⊆ I; • dimensi kernel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan φ: L → M homomorfisme aljabar Lie. Kernel φ ialah ker φ = {x ∈ L: φ(x) = 0}. Untuk x ∈ L dan u ∈ ker φ, berlaku φ([x, u]) = [φ(x), φ(u)] = [φ(x), 0] = 0. Jadi [x, u] ∈ ker φ dan ker φ merupakan ideal L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan unsur yang dipetakan ke nol. Langkah 2: Ambil x ∈ L dan u ∈ ker φ, lalu hitung φ([x, u]) dengan sifat homomorfisme. Langkah 3: Simpulkan [L, ker φ] ⊆ ker φ; jika dimensinya hingga, gunakan dim L = dim ker φ + dim im φ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil L berbasis h, e dengan [h, e] = e, serta M = ℚ dengan braket nol. Tetapkan φ(h) = 1 dan φ(e) = 0. Langkah 1: φ(ah + be) = a, sehingga ker φ = ℚe. Langkah 2: [h, e] = e ∈ ℚe dan [e, e] = 0 ∈ ℚe. Langkah 3: Karena h, e membangun L, [L, ker φ] ⊆ ker φ; dim ker φ = 2 − 1 = 1. Latihan: Tentukan kernel peta ψ(h) = 0 dan ψ(e) = 1, jika peta itu homomorfisme ke aljabar berdimensi satu dengan braket nol. (Kunci: Peta itu bukan homomorfisme, sebab ψ([h, e]) = 1, sedangkan [ψ(h), ψ(e)] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk homomorfisme aljabar Lie atas medan yang sama. Contoh ini tidak mengklasifikasikan seluruh ideal aljabar tersebut.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi homomorfisme dan braket. Pemakai: subbab B dan C. Sifat kernel sebagai ideal menjadi dasar pemahaman operasi pada ideal dan aljabar turunan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>B. Jumlah dan irisan ideal</h3></summary>
<p><strong>Catatan:</strong> Jumlah dan irisan dua ideal merupakan ideal. Rumus dimensi jumlah menghindari penghitungan irisan dua kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa sifat ideal untuk jumlah dan irisan serta menghitung dimensi jumlah.</p>
<h4>Poin bahasan</h4>
<p>• Penutupan jumlah terhadap braket; • penutupan irisan; • rumus dimensi jumlah subruang; • perbedaan jumlah ideal dan jumlah subaljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk subruang I, J ⊆ L, jumlahnya ialah I + J = {u + v: u ∈ I, v ∈ J}. Jika I dan J ideal, [x, u + v] = [x, u] + [x, v] ∈ I + J untuk x ∈ L. Jika u ∈ I ∩ J, [x, u] berada di I dan J, sehingga berada di I ∩ J. Maka I + J dan I ∩ J merupakan ideal. Untuk ruang berdimensi hingga, dim(I + J) = dim I + dim J − dim(I ∩ J).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan unsur jumlah sebagai u + v, dengan u ∈ I dan v ∈ J. Langkah 2: Braketi dengan sembarang x ∈ L dan gunakan sifat ideal I serta J. Langkah 3: Hitung dimensi dengan rumus jumlah subruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan L berbasis h, e dengan [h, e] = e, I = ℚe, dan J = L. Langkah 1: I ideal karena [h, e] = e ∈ I dan [e, e] = 0 ∈ I; J ideal karena [L, L] ⊆ L. Langkah 2: I ∩ J = I, berdimensi 1; dim I = 1 dan dim J = 2. Langkah 3: dim(I + J) = 1 + 2 − 1 = 2, sesuai I + J = L. Latihan: Jika dim I = 2, dim J = 3, dan dim(I ∩ J) = 1, hitung dim(I + J). (Kunci: 2 + 3 − 1 = 4.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus dimensi berlaku untuk ruang berdimensi hingga. Sifat ideal harus diperiksa terhadap semua x ∈ L.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi ideal pada awal bab. Pemakai: subbab C. Jumlah dan irisan membantu membangun ideal dari ideal yang telah diketahui.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>C. Aljabar turunan sebagai ideal</h3></summary>
<p><strong>Catatan:</strong> Aljabar turunan [L, L] direntang oleh braket [x, y]. Identitas Jacobi memastikan ruang ini merupakan ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa aljabar turunan merupakan ideal dan menghitungnya untuk aljabar dua dimensi.</p>
<h4>Poin bahasan</h4>
<p>• Definisi [L, L]; • identitas Jacobi; • penutupan terhadap braket dengan L; • penghitungan ruang hasil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar turunan L ialah [L, L] = span{[u, v]: u, v ∈ L}. Untuk x, u, v ∈ L, identitas Jacobi memberikan [x, [u, v]] = [[x, u], v] + [u, [x, v]]. Kedua suku di ruas kanan merupakan braket dua unsur L, sehingga termasuk [L, L]. Dengan linearitas, [L, [L, L]] ⊆ [L, L].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung braket pasangan unsur basis L. Langkah 2: Ambil rentang linear semua hasilnya untuk menentukan [L, L]. Langkah 3: Gunakan identitas Jacobi untuk memeriksa bahwa braket setiap x ∈ L dengan [L, L] tetap berada di [L, L].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil L berbasis h, e dengan [h, e] = e, [e, h] = −e, dan braket unsur basis dengan dirinya sendiri nol. Langkah 1: Semua braket basis bernilai 0, e, atau −e. Langkah 2: Karena e muncul sebagai [h, e], [L, L] = ℚe dan dim[L, L] = 1. Langkah 3: [h, e] = e ∈ ℚe dan [e, e] = 0 ∈ ℚe, jadi [L, [L, L]] ⊆ [L, L]. Latihan: Jika semua braket dalam L bernilai nol dan dim L = 3, tentukan [L, L] dan dimensinya. (Kunci: [L, L] = {0}, berdimensi 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan identitas Jacobi dan linearitas. Contoh ini tidak menggolongkan semua aljabar Lie yang aljabar turunannya berdimensi satu.</p>
<h4>Keterkaitan</h4>
<p>Alat: identitas Jacobi. Pemakai: pembahasan keterpecahan dan nilpotensi pada bab berikutnya. Aljabar turunan merupakan ukuran dasar ketidakkomutatifan L.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>D. Pusat sebagai ideal</h3></summary>
<p><strong>Catatan:</strong> Pusat adalah ideal yang berbraket nol dengan seluruh aljabar. Pusat berbeda dari pemusat suatu himpunan, yang hanya mensyaratkan braket nol dengan unsur himpunan itu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan pusat aljabar matriks dua kali dua dengan menyelesaikan persamaan komutator.</p>
<h4>Poin bahasan</h4>
<p>• Definisi pusat; • persamaan [x, z] = 0; • kendala pada entri matriks; • perbedaan pusat dan pemusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat L ialah Z(L) = {z ∈ L: [x, z] = 0 untuk setiap x ∈ L}. Untuk z ∈ Z(L), [x, z] = 0 ∈ Z(L) bagi setiap x ∈ L. Jadi [L, Z(L)] ⊆ Z(L), sehingga pusat merupakan ideal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis L dan tuliskan unsur umum z dengan koefisien belum diketahui. Langkah 2: Hitung [x, z] untuk setiap unsur basis x dan samakan entri dengan nol. Langkah 3: Selesaikan persamaan linear; ruang solusi adalah Z(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam aljabar Lie gl₂(ℚ), braket matriks ialah [A, B] = AB − BA. Tuliskan A = [[a, b], [c, d]]. Langkah 1: Komutator dengan E₁₁ memaksa b = 0 dan c = 0. Langkah 2: Setelah A diagonal, komutator dengan E₁₂ bernilai (a − d)E₁₂, sehingga a = d. Langkah 3: Komutator dengan E₂₁ memberi syarat sama; jadi A = aI, Z(gl₂(ℚ)) = ℚI, berdimensi 1. Verifikasi: aI berkomutasi dengan setiap matriks B karena (aI)B = B(aI). Latihan: Tentukan pusat gl₂(ℚ) jika dimensi ruang matriksnya 4. (Kunci: Z(gl₂(ℚ)) = ℚI, berdimensi 1.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh menggunakan seluruh matriks dua kali dua atas ℚ. Pusat semua aljabar Lie tidak selalu berdimensi satu.</p>
<h4>Keterkaitan</h4>
<p>Alat: komutator matriks dan persamaan linear. Pemakai: subbab E. Pusat adalah pemusat seluruh L, sedangkan pemusat dapat memakai himpunan yang lebih kecil.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>E. Pemusat sebagai subaljabar</h3></summary>
<p><strong>Catatan:</strong> Pemusat S mengumpulkan unsur L yang berbraket nol dengan semua unsur S. Pemusat merupakan subaljabar, tetapi tidak selalu ideal L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pemusat sebuah unsur pada aljabar Lie dan membedakannya dari ideal.</p>
<h4>Poin bahasan</h4>
<p>• Definisi pemusat; • persamaan linear untuk menghitungnya; • penutupan sebagai subaljabar; • contoh pemusat yang bukan ideal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk S ⊆ L, pemusatnya ialah C<sub>L</sub>(S) = {x ∈ L: [x, s] = 0 untuk setiap s ∈ S}. Jika x dan y berada di C<sub>L</sub>(S), identitas Jacobi menunjukkan [[x, y], s] = [x, [y, s]] − [y, [x, s]] = 0. Maka [x, y] juga berada di C<sub>L</sub>(S), sehingga pemusat merupakan subaljabar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan unsur umum x ∈ L. Langkah 2: Selesaikan [x, s] = 0 untuk setiap s dalam pembangun S. Langkah 3: Uji apakah pemusat merupakan ideal dengan memeriksa [L, C<sub>L</sub>(S)] ⊆ C<sub>L</sub>(S).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gunakan aljabar berbasis e, f, h dengan relasi [h, e] = 2e, [h, f] = −2f, [e, f] = h. Tentukan C<sub>L</sub>({h}). Langkah 1: Tuliskan x = ae + bf + ch. Langkah 2: [x, h] = −2ae + 2bf; agar nol, a = 0 dan b = 0. Jadi C<sub>L</sub>({h}) = ℚh, berdimensi 1. Langkah 3: Ruang ini bukan ideal, sebab [e, h] = −2e ∉ ℚh. Latihan: Dalam aljabar yang sama, tentukan C<sub>L</sub>({0}) dan dimensinya jika dim L = 3. (Kunci: C<sub>L</sub>({0}) = L, berdimensi 3.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai relasi yang dinyatakan dan medan ℚ. Pemusat merupakan subaljabar, tetapi tidak selalu ideal.</p>
<h4>Keterkaitan</h4>
<p>Alat: identitas Jacobi dan perhitungan pusat. Pemakai: pembahasan subaljabar, ideal, dan representasi. Jika S = L, pemusatnya adalah pusat Z(L).</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), §1.4 dan §2.2; Karin Erdmann &amp; Mark J. Wildon, Introduction to Lie Algebras (2006), Bab 1–2.</p>
</details>
<details>
<summary><h2>Bab 5: Homomorfisme dan isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Homomorfisme aljabar Lie ialah peta linear yang mempertahankan braket: φ([x,y]) = [φ(x),φ(y)] untuk setiap x,y ∈ L. Kesamaan dimensi tidak cukup untuk memastikan suatu peta merupakan homomorfisme. Bab ini membahas pengujian pada basis, citra, kernel, bijektivitas, invers, dan perubahan basis. Semua contoh memakai medan bilangan rasional ℚ.</p>

<details>
<summary><h3>A. Pengujian homomorfisme pada basis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah peta linear mempertahankan braket dengan memeriksa pasangan unsur basis.</p>
<h4>Poin bahasan</h4>
<p>Untuk setiap pasangan basis u,v, bandingkan φ([u,v]) dengan [φ(u),φ(v)]. Jika sama untuk semua pasangan basis, linearitas φ dan bilinearitas braket memastikan kesamaan berlaku untuk semua unsur. Periksa pasangan dengan braket tidak nol; pasangan lain harus tetap sesuai definisi operasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme aljabar Lie ialah peta linear φ:L→M dengan φ([x,y]) = [φ(x),φ(y)]. Misalkan L berdimensi dua dengan basis h,e dan [h,e]=e. Aljabar Lie abelian memiliki semua braket nol. Peta ke aljabar abelian belum tentu homomorfisme, sebab braket domain yang tidak nol harus dipetakan ke nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan braket pasangan basis domain dan nilai peta pada setiap unsur basis. Langkah 2: Hitung φ([u,v]) dan [φ(u),φ(v)] secara terpisah. Langkah 3: Peta merupakan homomorfisme jika hasilnya sama untuk semua pasangan basis; perluas kesimpulan dengan linearitas dan bilinearitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil L dengan [h,e]=e dan peta linear φ:L→ℚ, dengan ℚ abelian. Tetapkan φ(h)=1 dan φ(e)=0. Untuk (h,e), φ([h,e])=φ(e)=0 dan [φ(h),φ(e)]=[1,0]=0. Untuk (h,h) dan (e,e), kedua sisi nol; pasangan terbalik juga cocok karena antisimetri. Jadi φ homomorfisme. Latihan: Jika ψ(h)=1 dan ψ(e)=2 dengan kodomain ℚ abelian, apakah ψ homomorfisme? (Kunci: Tidak; ψ([h,e])=2, sedangkan [ψ(h),ψ(e)]=0.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini mengandaikan peta linear. Contoh memakai aljabar dua dimensi dan kodomain abelian; algoritme untuk dimensi besar tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Pengujian ini menjadi dasar pembuktian bahwa citra homomorfisme tertutup terhadap braket. Setelah sifat homomorfisme dipastikan, kernel dan citra dapat dikaji sebagai subruang berstruktur aljabar Lie.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>B. Citra sebagai subaljabar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan citra homomorfisme merupakan subaljabar dan memeriksanya melalui contoh.</p>
<h4>Poin bahasan</h4>
<p>Citra peta linear tertutup terhadap kombinasi linear. Jika peta merupakan homomorfisme, braket dua unsur citra merupakan citra dari braket prapetanya. Karena itu citra tertutup terhadap braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk φ:L→M, Im φ = {φ(x) : x ∈ L} disebut citra dan ker φ = {x ∈ L : φ(x)=0} disebut kernel. Subaljabar ialah subruang yang tertutup terhadap braket. Misalkan H berbasis x,y,z dengan [x,y]=z dan z berbraket nol dengan x,y,z. Kodomain ℚ² abelian memiliki braket nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil φ(x) dan φ(y) dalam citra. Langkah 2: Gunakan [φ(x),φ(y)] = φ([x,y]), yang termasuk Im φ. Langkah 3: Gabungkan ketertutupan terhadap braket dan kombinasi linear untuk menyimpulkan Im φ subaljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tetapkan φ(x)=(1,0), φ(y)=(0,1), dan φ(z)=(0,0). Untuk [x,y]=z, φ([x,y])=(0,0) dan [(1,0),(0,1)]=(0,0), sebab kodomain abelian. Pasangan lain juga memenuhi syarat karena braketnya nol. Citra memuat (1,0) dan (0,1), sehingga Im φ=ℚ² dan tertutup terhadap braket. Selain itu, φ(ax+by+cz)=(a,b), maka ker φ=ℚz. Latihan: Hitung φ(2x−3y+4z) dan tentukan apakah hasilnya berada dalam citra. (Kunci: (2,−3); ya, karena Im φ=ℚ².)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai aljabar Heisenberg tiga dimensi dan kodomain abelian. Kesimpulan citra sebagai subaljabar berlaku umum, termasuk untuk dimensi tak hingga.</p>
<h4>Keterkaitan</h4>
<p>Kernel dan citra mengukur kegagalan injektivitas dan surjektivitas. Kernel homomorfisme juga merupakan ideal, sebab braket unsur domain dengan unsur kernel tetap berada dalam kernel.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>C. Injektif dan surjektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan injektivitas, surjektivitas, dan isomorfisme melalui kernel dan citra.</p>
<h4>Poin bahasan</h4>
<p>Homomorfisme injektif memiliki kernel nol, sedangkan homomorfisme surjektif memiliki citra seluruh kodomain. Isomorfisme ialah homomorfisme bijektif; kedua aljabar memiliki struktur yang sama hingga penggantian nama unsur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta φ injektif jika φ(x)=φ(y) mengakibatkan x=y, atau setara dengan ker φ={0}. Peta surjektif jika setiap unsur kodomain merupakan φ(x). Untuk ruang berdimensi hingga, rank-nullity menyatakan dim L = dim ker φ + dim Im φ. Sifat ini berlaku bagi peta linear dan tidak menggantikan pemeriksaan syarat homomorfisme.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Selesaikan φ(x)=0 untuk memperoleh kernel. Langkah 2: Tentukan citra melalui semua nilai φ atau dimensinya. Langkah 3: Injektivitas mengikuti dari kernel nol dan surjektivitas dari citra penuh; keduanya diperlukan untuk isomorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil φ:ℚ²→ℚ, dengan kedua aljabar abelian, dan φ(a,b)=a+b. Peta linear ini homomorfisme karena semua braket bernilai nol. Persamaan a+b=0 memberikan ker φ=ℚ(1,−1), berdimensi satu. Setiap q ∈ ℚ adalah φ(q,0), sehingga Im φ=ℚ dan φ surjektif. Rank-nullity terverifikasi: 2=1+1. Karena kernel tidak nol, φ tidak injektif dan bukan isomorfisme. Latihan: Untuk ψ(a,b)=2a+2b, tentukan kernel dan apakah ψ surjektif. (Kunci: ker ψ=ℚ(1,−1); surjektif, sebab setiap q=ψ(q/2,0).)</p>
<h4>Batas Cakupan</h4>
<p>Contoh berdimensi hingga di atas ℚ. Rank-nullity berlaku untuk peta linear; injektivitas dan surjektivitas saja tidak menjamin braket dipertahankan.</p>
<h4>Keterkaitan</h4>
<p>Invers homomorfisme bijektif juga mempertahankan braket. Hal ini menghubungkan kriteria kernel dan citra dengan isomorfisme, yang dibahas berikutnya.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>D. Invers mempertahankan braket</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa invers linear homomorfisme bijektif juga merupakan homomorfisme.</p>
<h4>Poin bahasan</h4>
<p>Karena φ bijektif, setiap unsur kodomain merupakan citra. Sifat mempertahankan braket dapat diterapkan pada prapeta unsur tersebut. Jadi, isomorfisme dapat dibalik tanpa kehilangan struktur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan φ:L→M homomorfisme bijektif. Untuk u,v ∈ M, tulis u=φ(x) dan v=φ(y); maka φ⁻¹(u)=x dan φ⁻¹(v)=y. Untuk contoh, ambil L dengan basis h,e dan [h,e]=e, serta φ(h)=h dan φ(e)=2e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis u=φ(x) dan v=φ(y) menggunakan surjektivitas. Langkah 2: Hitung [u,v]=[φ(x),φ(y)]=φ([x,y]). Langkah 3: Terapkan φ⁻¹ untuk memperoleh φ⁻¹([u,v])=[φ⁻¹(u),φ⁻¹(v)]. Bijektivitas memastikan invers terdefinisi dengan baik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Definisikan φ(h)=h dan φ(e)=2e pada aljabar [h,e]=e. Peta ini bijektif karena 2 tidak nol di ℚ; invers mengirim h ke h dan e ke e/2. Diperoleh [φ(h),φ(e)]=[h,2e]=2e=φ([h,e]). Untuk invers, [φ⁻¹(h),φ⁻¹(e)]=[h,e/2]=e/2=φ⁻¹([h,e]). Latihan: Jika ψ(h)=h dan ψ(e)=5e, tentukan ψ⁻¹(e) dan periksa identitas untuk pasangan h,e. (Kunci: ψ⁻¹(e)=e/5; [h,e/5]=e/5=ψ⁻¹([h,e]).)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai ℚ agar pembagian dengan 2 dan 5 sah. Penskalaan e dengan faktor λ memiliki invers hanya jika λ ≠ 0.</p>
<h4>Keterkaitan</h4>
<p>Isomorfisme memungkinkan perubahan koordinat tanpa mengubah jenis struktur aljabar Lie. Basis baru dan koefisien braketnya dibahas pada subbab E.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>E. Perubahan basis dan konstanta struktur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung koefisien braket dalam basis baru dan membedakannya dari struktur aljabar Lie.</p>
<h4>Poin bahasan</h4>
<p>Braket merupakan operasi pada unsur, sedangkan konstanta struktur menyatakan hasilnya relatif terhadap basis. Perubahan basis dapat mengubah koefisien tanpa mengubah aljabarnya. Matriks perubahan harus dapat dibalik agar menghasilkan basis baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika h′=h dan e′=3e, maka e=e′/3. Untuk [h,e]=e, tulis [h′,e′] sebagai kelipatan e′ untuk memperoleh konstanta struktur baru. Tanda aksen menandai basis baru, bukan operasi tambahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan basis baru dalam basis lama dan pastikan perubahan dapat dibalik. Langkah 2: Hitung braket basis baru menggunakan linearitas pada setiap masukan. Langkah 3: Tulis hasil sebagai kombinasi basis baru untuk membaca konstanta strukturnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil h′=h dan e′=3e. Perubahan dapat dibalik karena 3 tidak nol di ℚ, dengan e=e′/3. Maka [h′,e′]=[h,3e]=3[h,e]=3e=e′, sehingga koefisien e′ ialah 1, sama dengan koefisien semula. Antisimetri memberi [e′,h′]=−e′. Jika h″=2h dan e″=e, maka [h″,e″]=[2h,e]=2e=2e″, sehingga koefisien baru 2. Jadi, koefisien dapat berubah ketika h diskalakan. Latihan: Untuk h′=h dan e′=5e, hitung [h′,e′] dalam basis baru. (Kunci: [h′,e′]=5e=e′, sehingga koefisiennya 1.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai basis dua unsur dengan relasi [h,e]=e. Faktor perubahan tidak nol; matriks singular tidak menghasilkan basis baru.</p>
<h4>Keterkaitan</h4>
<p>Perubahan basis merupakan isomorfisme koordinat: struktur yang sama dinyatakan dengan koefisien berbeda. Gagasan ini membantu membandingkan aljabar Lie dan mendukung perhitungan kernel, citra, serta aljabar kuosien.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<p><strong>Sumber:</strong> Humphreys (1972), §1.1 dan §2.2; Erdmann &amp; Wildon (2006), Bab 1–2, pembahasan definisi, contoh, dan homomorfisme aljabar Lie.</p>
</details>
<details>
<summary><h2>Bab 6: Aljabar hasil bagi dan teorema isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Braket koset biasa hanya terdefinisi dengan baik jika subruang yang dibagi merupakan ideal. Untuk ideal I dalam L, braketnya ialah [x + I, y + I] = [x, y] + I. Bab ini membahas kebebasan memilih wakil, aksioma hasil bagi, teorema isomorfisme, korespondensi ideal, dan kegagalan hasil bagi oleh subaljabar yang bukan ideal.</p>

<details>
<summary><h3>A. Kebebasan pemilihan wakil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan kebebasan memilih wakil dalam braket koset ketika subruang yang dibagi merupakan ideal, serta memeriksanya pada contoh.</p>
<h4>Poin bahasan</h4>
<p>• Wakil x dan y dapat diganti dengan x + i dan y + j, dengan i, j ∈ I. • Selisih braket berada dalam I. • Syarat ideal menjamin braket hasil bagi terdefinisi dengan baik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan L aljabar Lie dan I idealnya. Koset x + I terdiri atas unsur x + i untuk i ∈ I. Tetapkan [x + I, y + I] = [x, y] + I. Karena I ideal, [i, y] dan [x, j] berada dalam I; demikian pula [i, j].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih wakil x + i dan y + j, dengan i, j ∈ I. Langkah 2: Kembangkan [x + i, y + j] = [x, y] + [i, y] + [x, j] + [i, j]. Langkah 3: Ketiga suku tambahan berada dalam I, sehingga kelas braket tetap [x, y] + I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil aljabar Lie berdimensi dua dengan basis h, e dan [h, e] = e, serta I = ke. Karena [h, e] ∈ I dan [e, e] = 0 ∈ I, I merupakan ideal. Di L/I hanya ada basis h + I. Dengan wakil h dan h, braketnya [h, h] + I = I. Ganti wakilnya dengan h + 2e dan h + 3e. Braket menjadi [h + 2e, h + 3e] = 3e − 2e = e, sehingga kelasnya e + I = I. Latihan: Tunjukkan bahwa penggantian wakil h dengan h + 5e tidak mengubah braket kelas h + I dengan dirinya. (Kunci: [h + 5e, h + 5e] = 0, sehingga kelas braket tetap I.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan memakai aljabar Lie dan ideal di atas medan yang sama. Subruang saja tidak cukup; syarat ideal harus diperiksa.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi ideal dan sifat bilinear braket. Pemakai: Subbab B, C, D, dan E. Syarat ideal memungkinkan aksioma dan peta aljabar Lie dibahas pada kelas koset.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap subruang dapat menjadi pembagi. Sebelum menghitung braket koset, pastikan braket unsur L dengan unsur I tetap berada dalam I.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1–§2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>B. Turunnya aksioma aljabar Lie</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa sifat berganti-tanda dan identitas Jacobi pada L/I, serta menghitung dimensi hasil bagi aljabar Heisenberg.</p>
<h4>Poin bahasan</h4>
<p>• Pemetaan alami q: L → L/I mempertahankan penjumlahan dan perkalian skalar. • Braket hasil bagi diturunkan dari braket L. • Sifat berganti-tanda dan identitas Jacobi diwarisi melalui q.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan q mengirim x ke x + I. Untuk x, y ∈ L berlaku [q(x), q(y)] = q([x, y]). Karena I ideal, braket koset terdefinisi dengan baik. Sifat bilinear, sifat berganti-tanda, dan identitas Jacobi pada L berlaku pula pada L/I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan I ideal agar q([x, y]) sesuai dengan braket koset. Langkah 2: Terapkan q pada [x, x] = 0 untuk memperoleh sifat berganti-tanda. Langkah 3: Terapkan q pada identitas Jacobi di L untuk memperoleh identitas Jacobi bagi tiga koset.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan H berbasis x, y, z dengan [x, y] = z dan [x, z] = [y, z] = 0. Pusat I = kz merupakan ideal. Dimensi H/I ialah 3 − 1 = 2, dengan basis x + I dan y + I. Braket kedua kelas itu ialah [x, y] + I = z + I = I, unsur nol. Ganti x dengan x + 4z dan y dengan y − 2z. Karena z terpusat, braket tetap z dan kelasnya tetap I. Latihan: Tentukan dimensi hasil bagi jika dimensi H adalah 3 dan dimensi pusat yang dibagi adalah 1. (Kunci: 3 − 1 = 2.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai aljabar Heisenberg berdimensi tiga dan hasil bagi oleh pusatnya. Tidak dibahas klasifikasi aljabar Lie berdimensi dua.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A untuk memastikan braket bebas dari pilihan wakil. Pemakai: Subbab C dan D, yang menggunakan pemetaan hasil bagi dan ideal di atas I. Aksioma hasil bagi berlaku karena dapat diperiksa melalui q.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan identitas Jacobi dari satu perhitungan. Identitas itu berlaku untuk semua tiga unsur karena diturunkan dari identitas Jacobi di L.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1–§2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>C. Teorema isomorfisme pertama</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun isomorfisme L/ker φ dengan citra φ untuk homomorfisme aljabar Lie φ serta memeriksanya pada contoh berdimensi dua.</p>
<h4>Poin bahasan</h4>
<p>• Inti homomorfisme merupakan ideal. • Kelas x + ker φ dipetakan dengan baik ke φ(x). • Pemetaan tersebut bijektif dan mempertahankan braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika φ: L → M homomorfisme aljabar Lie, ker φ = {x ∈ L: φ(x) = 0} merupakan ideal L. Teorema isomorfisme pertama menyatakan bahwa φ̄: L/ker φ → Im φ, dengan φ̄(x + ker φ) = φ(x), merupakan isomorfisme aljabar Lie.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan ker φ dan pastikan wakil berbeda dalam satu koset memiliki citra sama. Langkah 2: Buktikan φ̄ surjektif ke Im φ dan injektif menggunakan definisi ker φ. Langkah 3: Periksa φ̄([x + ker φ, y + ker φ]) = [φ(x), φ(y)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil L berbasis h, e dengan [h, e] = e. Definisikan φ: L → k melalui φ(h) = 1 dan φ(e) = 0, dengan braket di k sama dengan nol. Pada pasangan basis, φ([h, e]) = 0 = [φ(h), φ(e)]; pasangan lain juga memenuhi syarat. Maka ker φ = ke dan Im φ = k. Dimensi L/ker φ ialah 2 − 1 = 1, sama dengan dimensi Im φ. Pemetaan φ̄ mengirim h + ke ke 1, sehingga merupakan isomorfisme. Latihan: Tentukan φ̄(e + ker φ). (Kunci: φ̄(e + ker φ) = φ(e) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Teorema berlaku untuk homomorfisme aljabar Lie, bukan sembarang pemetaan linear. Pemetaan harus mempertahankan braket. Medan k pada contoh dipandang sebagai aljabar Lie abelian.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A dan B tentang ideal dan braket hasil bagi. Pemakai: Subbab D tentang hubungan ideal di hasil bagi dengan ideal di aljabar asal. Teorema ini mengidentifikasi hasil bagi oleh inti dengan citra peta.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kesamaan dimensi saja membuktikan isomorfisme. Isomorfisme contoh dibuktikan melalui pemetaan yang terdefinisi dengan baik, bijektif, dan mempertahankan braket.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1–§2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>D. Korespondensi ideal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan korespondensi ideal di L/I dengan ideal di L yang memuat I, serta menghitung banyak ideal terkait dalam contoh hasil bagi berdimensi satu.</p>
<h4>Poin bahasan</h4>
<p>• Ideal J/I di L/I berasal dari ideal J di L yang memuat I. • Pemetaan citra dan prabayang saling membalik. • Syarat memuat I diperlukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ideal I dalam L, ideal di L/I berkorespondensi satu-satu dengan ideal J di L yang memenuhi I ⊆ J ⊆ L. Pemetaan J ↦ J/I dipasangkan dengan prabayang melalui q: L → L/I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil ideal J di L dengan I ⊆ J, lalu bentuk J/I. Langkah 2: Gunakan sifat ideal J untuk memastikan braket unsur L/I dengan unsur J/I berada dalam J/I. Langkah 3: Ambil prabayang ideal di L/I dan pastikan diperoleh kembali J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gunakan L berbasis h, e dengan [h, e] = e, serta I = ke. Hasil bagi L/I berdimensi satu dan abelian, berbasis h + I. Subruangnya hanya subruang nol dan seluruh L/I; keduanya ideal. Ideal bersesuaian di L ialah J = ke dan J = L. Jadi ada 2 ideal yang memuat I, sesuai dengan 2 ideal di L/I. Memang, ke/I = I/I adalah ideal nol, sedangkan L/I adalah ideal seluruh aljabar. Latihan: Jika hasil bagi berdimensi satu memiliki braket nol, berapa banyak idealnya? (Kunci: Dua, yaitu ideal nol dan seluruh aljabar.)</p>
<h4>Batas Cakupan</h4>
<p>Korespondensi hanya mencakup ideal J yang memuat I. Ideal L yang tidak memuat I tidak dipasangkan melalui aturan J ↦ J/I.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A untuk definisi ideal hasil bagi dan Subbab B untuk pemetaan q. Pemakai: Subbab E tentang kegagalan hasil bagi oleh subruang bukan ideal. Korespondensi mengubah pertanyaan tentang ideal hasil bagi menjadi pertanyaan tentang ideal di aljabar asal.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung semua ideal L tanpa memeriksa I ⊆ J. Korespondensi hanya mencakup ideal yang memuat ideal yang dibagi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1–§2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>E. Mengapa hasil bagi oleh kh gagal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa subaljabar satu dimensi kh di sl(2, k) bukan ideal dan membuktikan melalui perubahan wakil bahwa braket hasil bagi tidak terdefinisi dengan baik.</p>
<h4>Poin bahasan</h4>
<p>• Subaljabar belum tentu ideal. • Braket unsur sl(2, k) dengan h dapat keluar dari kh. • Wakil berbeda bagi koset yang sama dapat menghasilkan kelas braket berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan relasi [h, e] = 2e, [h, f] = −2f, dan [e, f] = h pada sl(2, k), dengan karakteristik medan bukan 2. Subruang S = kh merupakan subaljabar, tetapi bukan ideal karena [e, h] = −2e tidak berada dalam kh. Karena itu, braket koset pada sl(2, k)/S tidak dapat ditetapkan dengan rumus biasa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uji syarat ideal dengan menghitung [e, h] dan membandingkannya dengan S. Langkah 2: Gunakan h + S = 0 + S, sehingga h dan 0 mewakili koset sama. Langkah 3: Hitung braket memakai kedua wakil; kelas berbeda menunjukkan rumus tidak terdefinisi dengan baik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sl(2, k)/kh, h + kh = kh adalah koset nol. Jika braket kelas e + kh dengan kelas h + kh dihitung memakai e dan h, hasilnya [e, h] + kh = −2e + kh. Karena e tidak berada dalam kh dan 2 ≠ 0, kelas ini bukan nol. Namun, memakai wakil 0 untuk kelas h + kh menghasilkan [e, 0] + kh = kh. Hasilnya berbeda, sehingga operasi tidak terdefinisi dengan baik. Latihan: Ulangi pemeriksaan dengan [f, h] = 2f. (Kunci: Wakil h memberi 2f + kh, sedangkan wakil 0 memberi kh; hasil berbeda, jadi rumus tetap gagal.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memakai relasi standar sl(2, k) dan syarat 2 ≠ 0. Kesimpulannya ialah rumus braket biasa gagal pada hasil bagi oleh kh, bukan bahwa struktur lain tidak mungkin diberikan secara terpisah.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A tentang kebebasan memilih wakil. Hubungan dengan Subbab B: aksioma hasil bagi baru dapat dibahas setelah braket terdefinisi dengan baik. Contoh ini menunjukkan pentingnya syarat ideal.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kh dapat digunakan karena merupakan subaljabar. Syarat hasil bagi aljabar Lie ialah ideal, bukan sekadar subaljabar.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.1–§2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Peta Adjoin dan Pusat</h2></summary>
<p><strong>Catatan:</strong> Identitas Jacobi menjadikan peta adjoin representasi internal aljabar Lie. Untuk aljabar Lie L, ad<sub>x</sub>: L → L diberikan oleh ad<sub>x</sub>(y) = [x,y]. Braket pada End(L) adalah komutator operator. Peta adjoin setia tepat ketika Z(L) = 0.</p>

<details>
<summary><h3>A. Kelinearan Peta Adjoin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung koefisien e pada ad<sub>h</sub>(e) untuk relasi [h,e] = 2e dalam sl<sub>2</sub>.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa ad<sub>ax+by</sub> = a ad<sub>x</sub> + b ad<sub>y</sub>, menyusun matriks operator dari braket, serta mengenali domain dan kodomain peta adjoin.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap x ∈ L, ad<sub>x</sub>: L → L mengirim y ke [x,y]. Peta x ↦ ad<sub>x</sub> linear karena braket linear pada tiap peubah. Jika basis L dipilih, ad<sub>x</sub> dapat dinyatakan sebagai matriks. Identitas Jacobi menghubungkan peta adjoin dengan braket operator.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tuliskan ad<sub>x</sub>(y) = [x,y] dan gunakan kelinearan braket. Langkah 2: Untuk x = ah + bk, bentuk ad<sub>x</sub> = a ad<sub>h</sub> + b ad<sub>k</sub>. Langkah 3: Masukkan relasi braket, lalu baca koefisien pada basis terpilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika [h,e] = 2e, maka ad<sub>h</sub>(e) = [h,e] = 2e. Koefisien e ialah 2, sebab 2 × 1 = 2. Pada basis (e,f,h) dengan relasi sl<sub>2</sub> biasa, nilai diagonal ad<sub>h</sub> ialah 2, −2, 0. Latihan: Jika [h,e] = 3e, tentukan koefisien e pada ad<sub>h</sub>(e). (Kunci: 3.)</p>
<h4>Batas Cakupan</h4>
<p>Anggap L ruang vektor atas Q atau C dengan braket aljabar Lie, yakni berganti-tanda dan memenuhi identitas Jacobi. Kelinearan tidak berarti kernel adjoin selalu nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi braket dan kelinearan. Pemakai: subbab B, C, D, dan E. Orientasi: Subbab B membuktikan hubungan adjoin dengan komutator melalui identitas Jacobi. Kernel adjoin akan diidentifikasi dengan pusat melalui syarat [x,y] = 0 untuk semua y.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>B. Homomorfisme Adjoin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi [ad<sub>x</sub>, ad<sub>y</sub>] = ad<sub>[x,y]</sub> dan menghitung nilainya pada contoh sl<sub>2</sub>.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan identitas Jacobi sebagai aturan derivasi, membentuk komutator operator, dan menguji kesamaan operator pada basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komutator operator A dan B ialah [A,B] = AB − BA. Peta ad: L → End(L), x ↦ ad<sub>x</sub>, merupakan homomorfisme aljabar Lie karena [ad<sub>x</sub>, ad<sub>y</sub>] = ad<sub>[x,y]</sub> berdasarkan identitas Jacobi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan kedua operator pada z ∈ L. Langkah 2: Hitung ad<sub>x</sub>(ad<sub>y</sub>(z)) − ad<sub>y</sub>(ad<sub>x</sub>(z)). Langkah 3: Gunakan Jacobi untuk menyamakan hasil dengan [[x,y],z] = ad<sub>[x,y]</sub>(z).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam sl<sub>2</sub>, [e,f] = h dan [h,e] = 2e. Maka [ad<sub>e</sub>, ad<sub>f</sub>](e) = ad<sub>e</sub>([f,e]) − ad<sub>f</sub>([e,e]) = ad<sub>e</sub>(−h) − 0 = −[e,h] = [h,e] = 2e. Hasil ini sesuai dengan ad<sub>[e,f]</sub>(e) = ad<sub>h</sub>(e) = 2e. Pada aljabar Heisenberg dengan [x,y] = z dan z pusat, [ad<sub>x</sub>, ad<sub>y</sub>] = ad<sub>z</sub> = 0. Latihan: Jika [h,e] = 2e dan [e,f] = h, hitung [ad<sub>e</sub>, ad<sub>f</sub>](e). (Kunci: 2e.)</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan operator harus berlaku pada setiap z ∈ L; pemeriksaan pada satu unsur saja tidak cukup. Contoh Heisenberg hanya memeriksa rumus, bukan menyatakan semua aljabar Lie memiliki relasi tersebut.</p>
<h4>Keterkaitan</h4>
<p>Alat: kelinearan peta adjoin pada subbab A dan identitas Jacobi. Pemakai: subbab C. Orientasi: Rumus homomorfisme memungkinkan kernel peta adjoin ditafsirkan sebagai ideal dan dibandingkan dengan pusat.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>C. Kernel Peta Adjoin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan ker ad = Z(L) dan menghitung dimensi citra peta adjoin pada contoh berdimensi tiga.</p>
<h4>Poin bahasan</h4>
<p>Menerjemahkan ad<sub>x</sub> = 0 menjadi syarat braket, mengenali pusat, dan menggunakan teorema isomorfisme untuk menentukan dimensi citra.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat L ialah Z(L) = {x ∈ L : [x,y] = 0 untuk setiap y ∈ L}. Kernel peta ad ialah ker(ad) = {x ∈ L : ad<sub>x</sub> = 0}. Karena ad<sub>x</sub>(y) = [x,y], kedua himpunan sama. Teorema isomorfisme memberi L/Z(L) ≅ ad(L).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ubah ad<sub>x</sub> = 0 menjadi [x,y] = 0 untuk setiap y ∈ L. Langkah 2: Kenali semua x yang memenuhi syarat itu sebagai Z(L). Langkah 3: Jika L berdimensi hingga, gunakan dim ad(L) = dim L − dim Z(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Aljabar Heisenberg H memiliki basis x, y, z, relasi [x,y] = z, dan z pusat. Untuk ax + by + cz, braket dengan x ialah −b z dan dengan y ialah a z. Keduanya nol tepat ketika a = b = 0, sedangkan c bebas. Jadi Z(H) = Qz berdimensi 1. Karena dim H = 3, dim ad(H) = 3 − 1 = 2. Verifikasi: ad<sub>x</sub>(y) = z dan ad<sub>y</sub>(x) = −z; kernel berdimensi 1, sehingga citra berdimensi 2. Latihan: Jika dim L = 5 dan dim Z(L) = 2, tentukan dim ad(L). (Kunci: 5 − 2 = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus dimensi memerlukan L berdimensi hingga. Kesamaan ker ad = Z(L) langsung dari definisi dan tidak mensyaratkan kernel nol. Isomorfisme L/Z(L) ≅ ad(L) ialah isomorfisme aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Alat: homomorfisme adjoin pada subbab B. Pemakai: subbab D dan E. Orientasi: Untuk menentukan pusat aljabar matriks, periksa [X,Y] = 0 terhadap matriks dasar yang membentang aljabar.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>D. Pusat Aljabar Matriks gl<sub>n</sub></h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan pusat gl<sub>2</sub> dengan menyelesaikan syarat komutasi terhadap semua matriks dasar.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan matriks satuan E<sub>ij</sub>, memperoleh syarat unsur di luar diagonal bernilai nol, dan menyamakan unsur diagonal.</p>
<h4>Definisi &amp; notasi</h4>
<p>gl<sub>2</sub>(Q) ialah ruang matriks 2 × 2 dengan braket [X,Y] = XY − YX. Matriks E<sub>ij</sub> bernilai 1 pada posisi (i,j) dan 0 di tempat lain. Karena matriks ini membentang gl<sub>2</sub>, X berada di pusat tepat ketika [X,E<sub>ij</sub>] = 0 untuk semua i,j ∈ {1,2}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil X = [[a,b],[c,d]]; syarat [X,E<sub>11</sub>] = 0 memaksa b = c = 0. Langkah 2: Untuk X diagonal, [X,E<sub>12</sub>] = 0 memberi a − d = 0. Langkah 3: Simpulkan X = aI dan periksa bahwa skalar I komutatif dengan setiap matriks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk X = [[a,b],[c,d]], [X,E<sub>11</sub>] = [[0,−b],[c,0]], sehingga b = c = 0. Selanjutnya, jika X = [[a,0],[0,d]], maka [X,E<sub>12</sub>] = [[0,a−d],[0,0]], sehingga a = d. Jadi X = aI dan Z(gl<sub>2</sub>(Q)) = QI berdimensi 1. Verifikasi: [aI,Y] = aY − Ya = 0 untuk setiap Y. Latihan: Tentukan pusat gl<sub>2</sub>(Q) jika X komutatif dengan E<sub>11</sub>, E<sub>12</sub>, E<sub>21</sub>, dan E<sub>22</sub>. (Kunci: QI.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini berlaku untuk gl<sub>2</sub>(Q), bukan otomatis untuk setiap subaljabar matriks. Pemeriksaan E<sub>11</sub> dan E<sub>12</sub> memberi syarat perlu; syarat cukup berlaku karena E<sub>ij</sub> membentang gl<sub>2</sub> dan matriks skalar komutatif dengan semua matriks.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi pusat dan kernel peta adjoin pada subbab C. Pemakai: subbab E. Orientasi: Pusat besar menghasilkan kernel adjoin besar; aljabar abelian menunjukkan keadaan ekstrem.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>E. Kasus Peta Adjoin Nol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan peta adjoin pada aljabar Lie abelian dan menjelaskan mengapa peta itu tidak setia.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan aljabar abelian tak nol, menghitung kernel dan citra, serta membedakan representasi adjoin dari representasi setia lainnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Lie L disebut abelian jika [x,y] = 0 untuk setiap x,y ∈ L. Maka setiap ad<sub>x</sub> adalah operator nol. Citra peta adjoin nol dan kernelnya seluruh L, sehingga peta itu tidak setia jika L ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan semua braket pada L bernilai nol. Langkah 2: Untuk setiap x dan y, hitung ad<sub>x</sub>(y) = [x,y] = 0. Langkah 3: Simpulkan ad(L) = {0}, ker(ad) = L, dan peringkat peta adjoin 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil L = Q³ dengan basis u, v, w dan semua braket basis nol. Untuk x = 2u − v + 3w, ad<sub>x</sub>(u) = ad<sub>x</sub>(v) = ad<sub>x</sub>(w) = 0. Matriks ad<sub>x</sub> ialah matriks nol 3 × 3, berperingkat 0; citra peta adjoin berdimensi 0 dan kernel berdimensi 3. Verifikasi: setiap braket nol karena L abelian. Latihan: Untuk aljabar Lie abelian Q⁴, tentukan dimensi ker(ad) dan peringkat peta adjoin. (Kunci: 4 dan 0.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan ini berlaku bagi aljabar Lie abelian, bukan semua representasi aljabar abelian. Representasi lain dapat setia; peta adjoin pada aljabar abelian tak nol tidak setia.</p>
<h4>Keterkaitan</h4>
<p>Alat: hubungan ker ad = Z(L) pada subbab C. Pemakai: pembahasan selanjutnya mengenai derivasi dan representasi. Pada aljabar abelian, Z(L) = L, sehingga rumus kernel menjelaskan mengapa peta adjoin nol dan tidak setia.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §2.2; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (1972), §1.1–§1.2; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (2006), Bab 1–2.</p>
</details>
<details>
<summary><h2>Bab 8: Derivasi Lie sebagai aljabar</h2></summary>
<p><strong>Catatan:</strong> Untuk aljabar Lie L, derivasi ialah pemetaan linear D: L → L yang memenuhi D([x,y]) = [D(x),y] + [x,D(y)]. Ruang derivasi ditulis Der(L). Derivasi dalam berbentuk ad<sub>x</sub>(y) = [x,y]; tidak semua derivasi harus berbentuk demikian.</p>

<details>
<summary><h3>A. Menguji derivasi pada basis</h3></summary>
<p><strong>Catatan:</strong> Identitas derivasi bersifat bilinear. Pada aljabar berdimensi hingga, cukup mengujinya untuk setiap pasangan unsur basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji syarat derivasi pada pasangan basis dan menghitung koefisien dengan tepat.</p>
<h4>Poin bahasan</h4>
<p>Gunakan relasi braket dan bilinearitas untuk menyusun persamaan linear bagi koefisien pemetaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan L berbasis x,y,z dengan [x,y] = z; braket lainnya mengikuti anti-simetri atau bernilai nol. Pemetaan linear D ditentukan oleh D(x), D(y), dan D(z). Pada pasangan x,y, syaratnya ialah D([x,y]) = [D(x),y] + [x,D(y)].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung [x,y], lalu terapkan D. Langkah 2: Hitung [D(x),y] dan [x,D(y)] dari relasi basis. Langkah 3: Samakan hasil dan periksa pasangan basis lain. Jika semua persamaan terpenuhi, D adalah derivasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aljabar Heisenberg, [x,y] = z dan braket dengan z bernilai nol. Ambil D(x) = x, D(y) = 2y, D(z) = 3z. Untuk x,y, D([x,y]) = 3z, sedangkan [x,y] + [x,2y] = z + 2z = 3z. Untuk x,z dan y,z, kedua sisi nol karena z sentral. Jadi D derivasi pada semua unsur, berdasarkan bilinearitas. Latihan: Jika D(x) = 2x, D(y) = 3y, dan D(z) = 5z, uji pasangan x,y. (Kunci: D([x,y]) = 5z dan [2x,y] + [x,3y] = 2z + 3z = 5z.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan memakai relasi braket aljabar Lie yang memenuhi identitas Jacobi. Contoh ini tidak membuktikan bahwa setiap derivasi merupakan derivasi dalam.</p>
<h4>Keterkaitan</h4>
<p>Alat: relasi braket dan bilinearitas. Pemakai: subbab B untuk komutator derivasi dan C untuk derivasi dalam. Uji basis menjadi dasar pemeriksaan sifat komutator.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.3; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>B. Komutator dua derivasi</h3></summary>
<p><strong>Catatan:</strong> Komutator operator linear ialah [D,E] = D∘E − E∘D. Jika D dan E derivasi, komutatornya juga derivasi. Identitas Leibniz menguraikan komposisi, lalu suku campuran saling meniadakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung komutator dua matriks dan menjelaskan mengapa komutator derivasi tetap derivasi.</p>
<h4>Poin bahasan</h4>
<p>Kembangkan D(E([x,y])) dan E(D([x,y])), lalu batalkan suku campuran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Der(L), dengan penjumlahan, perkalian skalar, dan braket [D,E] = D∘E − E∘D, merupakan subaljabar Lie dari End(L), ruang operator linear pada L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis [D,E]([x,y]) = D(E([x,y])) − E(D([x,y])). Langkah 2: Terapkan identitas derivasi pada D dan E. Langkah 3: Batalkan suku campuran dan cocokkan hasil dengan [[D,E](x),y] + [x,[D,E](y)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aljabar Lie abelian Q², semua operator linear merupakan derivasi. Ambil E<sub>12</sub> = ((0,1),(0,0)) dan E<sub>21</sub> = ((0,0),(1,0)). Hasil E<sub>12</sub>E<sub>21</sub> ialah ((1,0),(0,0)), sedangkan E<sub>21</sub>E<sub>12</sub> ialah ((0,0),(0,1)). Maka [E<sub>12</sub>,E<sub>21</sub>] = ((1,0),(0,−1)) = E<sub>11</sub> − E<sub>22</sub>. Entri baris pertama, kolom pertama bernilai 1×1 − 0×0 = 1. Latihan: Hitung [E<sub>21</sub>,E<sub>12</sub>] dan entri tersebut. (Kunci: E<sub>22</sub> − E<sub>11</sub>, dengan entri itu −1.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku jika D dan E derivasi. Contoh matriks memakai aljabar abelian agar semua operator memenuhi syarat.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi derivasi dari subbab A. Pemakai: subbab D untuk komutator dengan derivasi dalam. Hasil ini menunjukkan Der(L) tertutup terhadap komutator.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.3; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>C. Derivasi dalam merupakan derivasi</h3></summary>
<p><strong>Catatan:</strong> Untuk x ∈ L, definisikan ad<sub>x</sub>(y) = [x,y]. Identitas Jacobi menunjukkan bahwa ad<sub>x</sub> adalah derivasi, sehingga x ↦ ad<sub>x</sub> memetakan L ke Der(L).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dengan identitas Jacobi bahwa ad<sub>x</sub> derivasi dan menghitung nilainya pada contoh berdimensi tiga.</p>
<h4>Poin bahasan</h4>
<p>Gunakan Jacobi, bedakan unsur x dari operator ad<sub>x</sub>, dan hitung citra unsur basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Derivasi dalam ialah derivasi berbentuk ad<sub>x</sub>. Identitas Jacobi dalam bentuk [x,[y,z]] = [[x,y],z] + [y,[x,z]] tepat merupakan identitas derivasi untuk ad<sub>x</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan x dan definisikan ad<sub>x</sub>(y) = [x,y]. Langkah 2: Terapkan Jacobi pada [x,[y,z]]. Langkah 3: Kenali hasilnya sebagai [ad<sub>x</sub>(y),z] + [y,ad<sub>x</sub>(z)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aljabar Heisenberg, [x,y] = z dan braket lainnya nol kecuali yang dipaksa anti-simetri. Diperoleh ad<sub>x</sub>(y) = z, dengan koefisien z sebesar 1, serta ad<sub>x</sub>(x) = ad<sub>x</sub>(z) = 0. Untuk pasangan y,y, sisi kiri ad<sub>x</sub>([y,y]) = 0; sisi kanan [z,y] + [y,z] = 0. Latihan: Hitung ad<sub>y</sub>(x) dan ad<sub>y</sub>(z). (Kunci: ad<sub>y</sub>(x) = −z dan ad<sub>y</sub>(z) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti berlaku bagi semua aljabar Lie karena menggunakan Jacobi, bukan bentuk khusus aljabar Heisenberg. Tidak semua derivasi harus berasal dari unsur L.</p>
<h4>Keterkaitan</h4>
<p>Alat: identitas Jacobi dan relasi braket. Pemakai: subbab D untuk komutator derivasi dalam. Pemetaan x ↦ ad<sub>x</sub> dapat memiliki inti dan belum tentu mencakup seluruh Der(L).</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.3; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>D. Komutator dengan derivasi dalam</h3></summary>
<p><strong>Catatan:</strong> Untuk D ∈ Der(L), berlaku [D,ad<sub>x</sub>] = ad<sub>D(x)</sub>. Karena hasil komutator ini derivasi dalam, ad(L) merupakan ideal di Der(L).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan rumus komutator dan memeriksanya pada aljabar Heisenberg.</p>
<h4>Poin bahasan</h4>
<p>Hitung komutator pada suatu unsur, gunakan identitas derivasi, lalu kenali ad dari D(x).</p>
<h4>Definisi &amp; notasi</h4>
<p>[D,ad<sub>x</sub>](y) = D(ad<sub>x</sub>(y)) − ad<sub>x</sub>(D(y)). Ideal ad(L) = {ad<sub>x</sub> : x ∈ L} stabil terhadap komutator dengan setiap unsur Der(L).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Evaluasi pada y, sehingga diperoleh D([x,y]) − [x,D(y)]. Langkah 2: Ganti D([x,y]) dengan [D(x),y] + [x,D(y)]. Langkah 3: Batalkan [x,D(y)] dan simpulkan hasilnya [D(x),y] = ad<sub>D(x)</sub>(y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada aljabar Heisenberg, tetapkan D(x) = x, D(y) = y, D(z) = 2z. Untuk x,y, D([x,y]) = 2z dan [D(x),y] + [x,D(y)] = z + z = 2z, sehingga D derivasi. Selanjutnya, [D,ad<sub>x</sub>](y) = D([x,y]) − [x,D(y)] = 2z − z = z. Rumus umum memberi ad<sub>D(x)</sub>(y) = [x,y] = z. Latihan: Hitung [D,ad<sub>y</sub>](x). (Kunci: D([y,x]) − [y,D(x)] = −2z − (−z) = −z, sama dengan ad<sub>D(y)</sub>(x) = −z.)</p>
<h4>Batas Cakupan</h4>
<p>D harus derivasi agar identitas Leibniz berlaku. Rumus membuktikan ad(L) ideal di Der(L), bukan bahwa keduanya sama.</p>
<h4>Keterkaitan</h4>
<p>Alat: komutator operator, identitas derivasi, dan derivasi dalam. Pemakai: subbab E untuk membedakan derivasi dalam dan luar. Kestabilan ad(L) menjadi dasar kuosien Der(L)/ad(L).</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.3; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>

<details>
<summary><h3>E. Contoh derivasi luar</h3></summary>
<p><strong>Catatan:</strong> Derivasi luar bukan derivasi dalam. Pada aljabar Lie abelian berdimensi satu, semua operator linear derivasi, tetapi semua derivasi dalam bernilai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberikan contoh derivasi luar dengan membandingkannya terhadap semua derivasi dalam.</p>
<h4>Poin bahasan</h4>
<p>Gunakan braket nol untuk memeriksa identitas derivasi, hitung setiap ad<sub>x</sub>, lalu pilih operator tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>L disebut abelian jika [u,v] = 0 untuk semua u,v. Derivasi luar ialah anggota Der(L) yang tidak termasuk ad(L). Operator id memenuhi id(u) = u.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa identitas derivasi memakai braket nol. Langkah 2: Hitung ad<sub>x</sub> untuk x ∈ L. Langkah 3: Jika operator pilihan tidak termasuk ad(L), operator itu derivasi luar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil L = Qe dengan [e,e] = 0 dan D = id. Untuk u = ae dan v = be, D([u,v]) = D(0) = 0, sedangkan [D(u),v] + [u,D(v)] = [ae,be] + [ae,be] = 0 + 0 = 0. Jadi D derivasi. Untuk x = ce, ad<sub>x</sub>(u) = [ce,ae] = 0; maka ad(L) hanya memuat operator nol. Karena D(e) = e ≠ 0, D bukan derivasi dalam dan merupakan derivasi luar. Latihan: Pada L = Qe, apakah T(e) = 3e derivasi dalam? (Kunci: T derivasi karena braket nol, tetapi bukan derivasi dalam karena setiap ad<sub>x</sub> = 0 dan T tidak nol.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menunjukkan bahwa derivasi luar dapat muncul, bukan bahwa semua aljabar Lie memilikinya. Operator nol bukan derivasi luar karena sama dengan ad<sub>0</sub>.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi derivasi, aljabar abelian, dan derivasi dalam. Pemakai: pembahasan ideal ad(L) dan kuosien Der(L)/ad(L). Contoh ini menunjukkan bahwa ad(L) dapat merupakan subruang sejati Der(L).</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.3; Erdmann &amp; Wildon (2006) Bab 2.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Seri turunan</h2></summary>
<p><strong>Catatan:</strong> Kesolvabelan diukur dengan seri turunan, bukan deret pusat bawah. Definisikan L<sup>(0)</sup> = L dan L<sup>(r+1)</sup> = [L<sup>(r)</sup>, L<sup>(r)</sup>], dengan kurung siku menyatakan ruang yang dibangkitkan oleh semua braket terkait. Aljabar Lie solvabel jika serinya akhirnya nol. Panjang seri adalah indeks tahap nol pertama; aljabar abelian tak nol memiliki panjang 1.</p>

<details>
<summary><h3>A. Seri turunan menurun</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan seri turunan, menjelaskan sifat menurunnya, serta menghitung panjangnya untuk aljabar abelian dan aljabar Borel dua dimensi.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk tahap seri dengan mengambil braket semua pasangan pada tahap sebelumnya. • Membuktikan setiap tahap terkandung dalam tahap sebelumnya. • Membedakan seri turunan dari deret pusat bawah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk aljabar Lie L, tetapkan L<sup>(0)</sup> = L dan L<sup>(r+1)</sup> = [L<sup>(r)</sup>, L<sup>(r)</sup>]. Notasi L′ dan L″ berturut-turut berarti L<sup>(1)</sup> dan L<sup>(2)</sup>. Karena setiap braket unsur L<sup>(r)</sup> berada di L<sup>(r)</sup>, berlaku L<sup>(r+1)</sup> ⊆ L<sup>(r)</sup>. Panjangnya adalah indeks tahap nol pertama, bukan banyaknya suku tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan basis dan tabel braket L, lalu hitung L′ = [L,L]. Langkah 2: Hitung L″ = [L′,L′] dan ulangi hingga diperoleh nol atau tahap berulang. Langkah 3: Jika L<sup>(r)</sup> pertama kali nol, panjangnya r; periksa juga inklusi setiap tahap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Misalkan L berbasis h,e dengan [h,e] = e, [e,h] = −e, dan [h,h] = [e,e] = 0. Semua braket berada di ⟨e⟩ dan e tercapai sebagai [h,e], sehingga L′ = ⟨e⟩. Karena [e,e] = 0, L″ = 0. Jadi L″ ⊆ L′ ⊆ L dan panjang seri L adalah 2. Sebagai pembanding, jika L berdimensi 2 dan semua braketnya nol, L′ = 0 dan panjangnya 1. Latihan: Hitung seri turunan aljabar berdimensi satu dengan semua braket nol. (Kunci: L′ = 0; panjang seri turunan adalah 1.)</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini menggunakan aljabar Lie berdimensi hingga atas ℚ atau ℂ, dengan antisimetrisitas dan identitas Jacobi. Antisimetrisitas saja tidak menggantikan identitas Jacobi. Deret pusat bawah merupakan konstruksi berbeda.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi braket dan ruang yang dibangkitkan dari bab sebelumnya. Pemakai: subbab B–E. Subbab B menghitung contoh dua dimensi; C dan D membahas subaljabar, kuosien, dan perluasan; E memberi contoh seri yang tidak mencapai nol.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>B. Aljabar Borel dua dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh turunan pertama dan kedua aljabar Borel dua dimensi dari tabel braket, lalu menentukan dimensi dan panjang serinya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan basis h,e dengan [h,e] = e. • Menentukan ruang yang dibangkitkan oleh semua braket. • Memeriksa bahwa turunan pertama abelian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil L = ⟨h,e⟩ dengan [h,e] = e, [e,h] = −e, dan [h,h] = [e,e] = 0. Model matriksnya h = diag(1,0) dan e = E<sub>12</sub> atas ℚ atau ℂ. Turunan pertama L′ = [L,L] dibangkitkan oleh semua braket; ⟨e⟩ menyatakan semua kelipatan skalar e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung braket pasangan basis berbeda: [h,e] = e dan [e,h] = −e. Langkah 2: Ruang yang dibangkitkan hasilnya adalah L′ = ⟨e⟩, dengan dim L′ = 1. Langkah 3: Karena [L′,L′] = [⟨e⟩,⟨e⟩] = 0, panjang seri L adalah 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk h = ((1,0),(0,0)) dan e = ((0,1),(0,0)), perkalian matriks memberi he = e dan eh = 0, sehingga [h,e] = he − eh = e. Selain itu [e,h] = −e dan braket basis dengan dirinya sendiri nol. Maka L′ = ⟨e⟩ berdimensi 1. Selanjutnya [e,e] = ee − ee = 0, jadi L″ = 0 dan seri L adalah L → ⟨e⟩ → 0, dengan panjang 2. Latihan: Jika [h,e] = 3e atas ℚ dan braket pasangan basis lain ditentukan oleh antisimetrisitas, tentukan L′ dan L″. (Kunci: L′ = ⟨e⟩, karena 3 tidak nol di ℚ; L″ = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini bergantung pada relasi [h,e] = e dan medan berkarakteristik nol. Tidak semua aljabar Lie dua dimensi memiliki tabel braket ini; klasifikasinya di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi seri turunan pada subbab A. Pemakai: subbab C menggunakan L′ untuk membahas subaljabar dan kuosien. Contoh ini menunjukkan bahwa satu braket tak nol menghasilkan turunan pertama berdimensi satu yang abelian.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>C. Subaljabar dan kuosien solvabel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan pengaruh seri turunan pada subaljabar dan kuosien, serta memeriksa kesolvabelan tanpa menarik kesimpulan yang tidak terbukti.</p>
<h4>Poin bahasan</h4>
<p>• Membandingkan turunan subaljabar dengan turunan aljabar yang memuatnya. • Menghitung turunan kuosien melalui pemetaan hasil bagi. • Menyimpulkan kesolvabelan jika seri mencapai nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika S ⊆ L adalah subaljabar, maka S<sup>(r)</sup> ⊆ L<sup>(r)</sup> untuk setiap r, berdasarkan definisi braket. Jika I ideal L, pemetaan q: L → L/I memenuhi q([x,y]) = [q(x),q(y)]. Karena itu q(L<sup>(r)</sup>) = (L/I)<sup>(r)</sup>. Ideal diperlukan agar L/I menjadi aljabar Lie.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan S tertutup terhadap braket atau I merupakan ideal sebelum membentuk L/I. Langkah 2: Hitung turunan menurut definisi; bandingkan S<sup>(r)</sup> dengan L<sup>(r)</sup>, atau gunakan q([x,y]) = [q(x),q(y)] untuk kuosien. Langkah 3: Jika seri mencapai nol, objek itu solvabel. Untuk menyimpulkan kesolvabelan L dari kuosiennya, periksa kernel dan syarat tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil L = ⟨h,e⟩ dengan [h,e] = e seperti pada subbab B, dan S = ⟨e⟩. Karena [e,e] = 0, S′ = 0 dan dimensi S′ adalah 0. Ambil ideal I = ⟨e⟩; idealitas mengikuti dari [h,e] = e ∈ I dan [e,e] = 0. Dalam L/I, kelas h menjadi basis dan [h+I,h+I] = 0, sehingga (L/I)′ = 0. Karena L′ = I, q(L′) = 0, sesuai dengan turunan pertama kuosien. S dan L/I abelian dan masing-masing memiliki panjang 1. Latihan: Untuk S = ⟨e⟩ pada contoh ini, hitung S′ dan panjang serinya. (Kunci: S′ = 0; panjangnya 1.)</p>
<h4>Batas Cakupan</h4>
<p>Inklusi turunan subaljabar dan kesamaan citra turunan kuosien berlaku seperti dinyatakan. Kesolvabelan kuosien saja tidak digunakan untuk menyimpulkan kesolvabelan L tanpa memeriksa kernel dan hipotesis terkait.</p>
<h4>Keterkaitan</h4>
<p>Alat: seri turunan pada subbab A dan aljabar Borel pada subbab B. Pemakai: subbab D memakai ideal dan kuosien untuk memperkirakan panjang seri turunan perluasan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>D. Perluasan aljabar solvabel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan batas panjang seri turunan perluasan jika ideal dan kuosiennya solvabel.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan ideal I dan pemetaan q: L → L/I. • Menempatkan turunan L dalam I setelah seri kuosien nol. • Menambahkan batas panjang seri I.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan I ideal L, panjang seri turunan I adalah a, dan panjang seri L/I adalah b. Karena q(L<sup>(b)</sup>) = (L/I)<sup>(b)</sup> = 0, maka L<sup>(b)</sup> ⊆ I. Turunan berulang memberi L<sup>(b+a)</sup> ⊆ I<sup>(a)</sup> = 0. Jadi L solvabel dan panjangnya paling banyak a+b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan b sehingga (L/I)<sup>(b)</sup> = 0. Dari q(L<sup>(b)</sup>) = (L/I)<sup>(b)</sup>, diperoleh L<sup>(b)</sup> ⊆ I. Langkah 2: Terapkan berulang inklusi L<sup>(b+r)</sup> ⊆ I<sup>(r)</sup> untuk r = 0, 1, ..., a. Langkah 3: Karena I<sup>(a)</sup> = 0, L<sup>(a+b)</sup> = 0 dan panjang L paling banyak a+b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk L pada subbab B, ambil I = ⟨e⟩. I abelian, jadi a = 1. Kuosien L/I berdimensi satu dan abelian, jadi b = 1. Langsung diperoleh L′ = ⟨e⟩ = I dan L″ = 0. Batas a+b = 1+1 = 2 tercapai. Verifikasi argumen umum: (L/I)′ = 0 memberikan L′ ⊆ I, dan I′ = 0 memberikan L″ ⊆ I′ = 0. Latihan: Jika I abelian dan L/I memiliki panjang 2, berapa batas atas panjang L menurut teorema ini? (Kunci: Paling banyak 1+2 = 3.)</p>
<h4>Batas Cakupan</h4>
<p>I harus ideal agar L/I terdefinisi sebagai aljabar Lie. Angka a dan b adalah indeks tahap nol pertama seperti pada subbab A. Hasil ini memberikan batas atas, bukan kepastian panjang L sama dengan a+b.</p>
<h4>Keterkaitan</h4>
<p>Alat: sifat pemetaan kuosien pada subbab C. Hasil ini dapat menguji kesolvabelan melalui ideal dan kuosien. Subbab E membandingkannya dengan keadaan ketika turunan pertama sama dengan aljabar asal.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>E. Aljabar sempurna yang tidak solvabel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan dari braket basis bahwa sl<sub>2</sub>(ℚ) sama dengan turunan pertamanya dan karena itu tidak solvabel.</p>
<h4>Poin bahasan</h4>
<p>• Mengenali aljabar sempurna melalui [L,L] = L. • Menunjukkan seri turunannya tetap. • Membedakan kesempurnaan dari kesolvabelan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Lie sempurna jika [L,L] = L. Untuk sl<sub>2</sub>(ℚ), gunakan basis h,e,f dengan [h,e] = 2e, [h,f] = −2f, [e,f] = h; braket lain ditentukan oleh antisimetrisitas atau bernilai nol. Karena ℚ berkarakteristik nol, pembagian dengan 2 diperbolehkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Masukkan braket basis ke dalam [L,L]. Langkah 2: Tulis e = [h,e]/2, f = −[h,f]/2, dan h = [e,f], sehingga semua vektor basis berada dalam [L,L]. Langkah 3: Simpulkan [L,L] = L dan, berulang kali, L<sup>(r)</sup> = L untuk setiap r; serinya tidak mencapai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dari [h,e] = 2e diperoleh e = (1/2)[h,e]; dari [h,f] = −2f diperoleh f = −(1/2)[h,f]; dan [e,f] = h. Ketiga basis berada dalam [L,L], sehingga dimensinya paling sedikit 3. Karena dim L = 3 dan [L,L] ⊆ L, maka [L,L] = L. Jadi L′ = L dan L″ = [L,L] = L; induksi memberi L<sup>(r)</sup> = L untuk semua r. Karena L tidak nol, serinya tidak pernah nol dan L tidak solvabel. Latihan: Pada aljabar berbasis h,e,f dengan relasi tersebut, tentukan dimensi [L,L]. (Kunci: Dimensi [L,L] = 3 dan [L,L] = L.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk sl<sub>2</sub>(ℚ) dengan relasi tersebut. Pembagian dengan 2 memerlukan medan berkarakteristik bukan 2. Aljabar nol dikecualikan dari pernyataan bahwa aljabar sempurna tidak solvabel: aljabar nol memenuhi [L,L] = L = 0 dan serinya sudah nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi seri turunan pada subbab A. Subbab D memberi kondisi kesolvabelan, sedangkan contoh ini menunjukkan kegagalannya ketika setiap turunan sama dengan seluruh aljabar. Deret pusat bawah tetap merupakan konstruksi berbeda.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Deret Pusat Bawah dan Nilpotensi</h2></summary>
<p><strong>Catatan:</strong> Deret pusat bawah dibentuk dengan mengambil braket terhadap seluruh aljabar Lie L: γ₁ = L dan γᵣ₊₁ = [L, γᵣ]. Kelas nilpotensi c berarti γ꜀ ≠ 0 dan γ꜀₊₁ = 0. Aljabar Lie nol diberi kelas 0. Deret ini membedakan nilpotensi dari keterpecahan.</p>

<details>
<summary><h3>A. Ideal dalam Deret Pusat Bawah</h3></summary>
<p><strong>Catatan:</strong> Kelas nilpotensi ditentukan dengan mencari tahap terakhir yang tidak nol. Pada matriks segitiga atas ketat berukuran 3 × 3, [E₁₂, E₂₃] = E₁₃ dan E₁₃ sentral; maka γ₂ = ℚE₁₃, γ₃ = 0, dan kelasnya 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kelas nilpotensi dari deret pusat bawah dan memeriksa bahwa setiap tahap merupakan ideal.</p>
<h4>Poin bahasan</h4>
<p>• Memakai identitas Jacobi pada braket subruang. • Membuktikan setiap γᵣ ideal. • Menghentikan perhitungan saat tahap menjadi nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret pusat bawah ialah γ₁ = L dan γᵣ₊₁ = [L, γᵣ], yakni rentang braket [x, y] untuk x ∈ L dan y ∈ γᵣ. Aljabar Lie nilpoten jika γᵣ = 0 untuk suatu r berhingga. Dengan induksi pada r, identitas Jacobi menunjukkan [L, γᵣ] merupakan ideal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan γ₁ = L dan hitung braket semua pasangan unsur basis untuk memperoleh γ₂. Langkah 2: Ulangi γᵣ₊₁ = [L, γᵣ] dan sederhanakan dengan relasi braket. Langkah 3: Jika γ꜀ ≠ 0 dan γ꜀₊₁ = 0, kelasnya c; gunakan Jacobi untuk memeriksa keidealan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil basis E₁₂, E₂₃, E₁₃ dengan [E₁₂, E₂₃] = E₁₃, braket sebaliknya −E₁₃, dan braket basis lain nol. γ₁ berdimensi 3. Semua braket merentang γ₂ = ℚE₁₃, berdimensi 1. Karena [E₁₂, E₁₃] = [E₂₃, E₁₃] = 0, γ₃ = 0; kelasnya 2. Latihan: Tentukan kelas aljabar Lie abelian berdimensi 2. (Kunci: γ₂ = 0, sehingga kelasnya 1.)</p>
<h4>Batas Cakupan</h4>
<p>Medan dasar adalah ℚ atau ℂ dan ruang vektor berdimensi hingga. Braket memenuhi sifat berganti-tanda serta identitas Jacobi. Keterpecahan tidak dengan sendirinya menyatakan nilpotensi.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi braket dan ideal dari bab sebelumnya. Pemakai: Subbab B sampai E. Orientasi: Subbab B memakai berakhirnya deret pusat bawah untuk membuktikan bahwa nilpotensi mengakibatkan keterpecahan. Bedakan γᵣ = 0 dari keterpecahan saja.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.2–§3.3; Erdmann &amp; Wildon (2006) Bab 3–4.</p>
</details>

<details>
<summary><h3>B. Nilpotensi Mengakibatkan Keterpecahan</h3></summary>
<p><strong>Catatan:</strong> Setiap tahap deret turunan terkandung dalam tahap deret pusat bawah yang bersesuaian. Pada aljabar Heisenberg, ideal turunannya berdimensi 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung deret aljabar Heisenberg dan menjelaskan mengapa deret pusat bawah yang berakhir mengakibatkan deret turunan berakhir.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan L⁽ʳ⁾ ⊆ γᵣ₊₁ dengan induksi. • Memakai berakhirnya deret pusat bawah. • Menyimpulkan keterpecahan tanpa mengklaim batas terkecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret turunan ialah L⁽⁰⁾ = L dan L⁽ʳ⁺¹⁾ = [L⁽ʳ⁾, L⁽ʳ⁾]. Dengan induksi dan definisi kedua deret, diperoleh L⁽ʳ⁾ ⊆ γᵣ₊₁. Jadi, jika γ꜀₊₁ = 0, deret turunan juga mencapai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung γ₂ = [L, L] dan tahap pusat bawah selanjutnya hingga nol. Langkah 2: Gunakan inklusi L⁽ʳ⁾ ⊆ γᵣ₊₁, yang dibuktikan dengan induksi dari definisi kedua deret. Langkah 3: Jika γ꜀₊₁ = 0, maka L⁽ᶜ⁾ = 0 dan L terpecah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada H dengan basis x, y, z, [x, y] = z, dan semua braket dengan z nol. γ₁ = H berdimensi 3, γ₂ = ℚz berdimensi 1, γ₃ = 0. Deret turunan H⁽¹⁾ = ℚz dan H⁽²⁾ = 0. Jadi H nilpoten kelas 2 dan terpecah. Peta braket dari ruang kuadrat berganti-tanda H ke H bercitra ℚz, sehingga peringkatnya 1. Latihan: Jika [a, b] = 0 pada aljabar berbasis a, b, tentukan dimensi L⁽¹⁾. (Kunci: L⁽¹⁾ = 0, sehingga dimensinya 0.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memakai definisi kedua deret dan sifat braket aljabar Lie. Kesimpulannya hanya nilpotensi mengakibatkan keterpecahan; kebalikannya tidak selalu berlaku.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A. Pemakai: Subbab C dan E. Orientasi: Subbab C menunjukkan aljabar terpecah belum tentu nilpoten. Inklusi L⁽ʳ⁾ ⊆ γᵣ₊₁ tidak berarti kedua deret selalu sama.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.2–§3.3; Erdmann &amp; Wildon (2006) Bab 3–4.</p>
</details>

<details>
<summary><h3>C. Keterpecahan Tidak Mengakibatkan Nilpotensi</h3></summary>
<p><strong>Catatan:</strong> Contoh tandingan berdimensi 2 memiliki basis h, e dan [h, e] = e. Deret pusat bawahnya tidak berakhir, tetapi deret turunannya berakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan keterpecahan dan nilpotensi dengan menghitung kedua deret pada contoh berdimensi 2.</p>
<h4>Poin bahasan</h4>
<p>• Memakai [h, e] = e. • Menentukan γᵣ = ℚe untuk r ≥ 2. • Memeriksa bahwa deret turunan berakhir.</p>
<h4>Definisi &amp; notasi</h4>
<p>Relasi lain pada basis ialah [h, h] = [e, e] = 0 dan [e, h] = −e. Tahap kedua deret pusat bawah terus berulang sebagai ℚe. Deret turunan berakhir karena ℚe abelian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung γ₂ = [L, L] = ℚe. Langkah 2: Karena [h, e] = e, γ₃ = [L, ℚe] = ℚe; induksi memberi γᵣ = ℚe untuk r ≥ 2. Langkah 3: L⁽¹⁾ = ℚe dan L⁽²⁾ = [ℚe, ℚe] = 0. Jadi L terpecah tetapi tidak nilpoten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil [h, e] = 1e. γ₁ = ℚh + ℚe; γ₂ = ℚe karena hanya [h, e] dan braket sebaliknya yang tidak nol. Selanjutnya γ₃ = ℚe karena [h, e] tetap e, demikian pula γ₄ = ℚe. Tidak ada tahap nol. Namun, L⁽¹⁾ = ℚe dan L⁽²⁾ = 0, sehingga L terpecah. Latihan: Jika [h, e] = 2e, hitung γ₂ dan γ₃. (Kunci: γ₂ = ℚe dan γ₃ = ℚe, sebab 2e membangkitkan ℚe.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini memerlukan koefisien tak nol dalam medan dasar dan menyangkal pernyataan umum bahwa aljabar terpecah pasti nilpoten. Contoh ini bukan klasifikasi semua aljabar Lie berdimensi 2.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A dan B. Pemakai: Subbab D. Orientasi: Subbab D memakai tahap terakhir yang tidak nol untuk menemukan unsur pusat. γ₄ = ℚe menegaskan bahwa deret pusat bawah tidak berakhir.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.2–§3.3; Erdmann &amp; Wildon (2006) Bab 3–4.</p>
</details>

<details>
<summary><h3>D. Pusat Aljabar Lie Nilpoten</h3></summary>
<p><strong>Catatan:</strong> Tahap terakhir yang tidak nol dalam deret pusat bawah berada di pusat. Pada aljabar Heisenberg, pusat dapat dihitung dengan meminta braket terhadap setiap unsur basis bernilai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pusat aljabar Heisenberg dan menjelaskan mengapa aljabar Lie nilpoten tak nol memiliki pusat tak nol.</p>
<h4>Poin bahasan</h4>
<p>• Memilih γ꜀ terakhir yang tidak nol. • Memakai [L, γ꜀] = 0. • Menyimpulkan γ꜀ ⊆ Z(L).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat Z(L) memuat unsur v ∈ L yang memenuhi [v, x] = 0 untuk setiap x ∈ L. Jika γ꜀ ≠ 0 dan γ꜀₊₁ = 0, maka [L, γ꜀] = 0. Karena itu γ꜀ ⊆ Z(L) dan pusat tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Cari γ꜀ terakhir yang tidak nol. Langkah 2: Gunakan γ꜀₊₁ = [L, γ꜀] = 0 untuk menyimpulkan semua unsurnya berbraket nol dengan L. Langkah 3: Untuk menghitung pusat langsung, tulis v sebagai kombinasi basis, hitung [v, x] bagi setiap unsur basis x, lalu samakan koefisiennya dengan nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada H dengan [x, y] = z dan z sentral, ambil v = ax + by + cz. Diperoleh [v, x] = −bz dan [v, y] = az. Karena z tak nol, syarat kedua braket nol memaksa b = 0 dan a = 0, sedangkan c bebas. Jadi Z(H) = ℚz berdimensi 1; γ₃ = ℚz juga berada di pusat. Latihan: Tentukan pusat aljabar abelian berbasis u, v. (Kunci: Z(L) = L dan dimensinya 2.)</p>
<h4>Batas Cakupan</h4>
<p>Pusat tidak nol bagi aljabar Lie nilpoten tak nol dengan deret pusat bawah berhingga. Pusat contoh dihitung dari relasi braket, bukan ditebak dari bentuk basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A. Pemakai: Subbab E dan pembahasan Heisenberg. Orientasi: Subbab E memperlihatkan unsur pusat yang dihasilkan braket matriks. Pusat merupakan subruang dan ideal aljabar Lie.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.2–§3.3; Erdmann &amp; Wildon (2006) Bab 3–4.</p>
</details>

<details>
<summary><h3>E. Aljabar Matriks Segitiga Atas Ketat</h3></summary>
<p><strong>Catatan:</strong> Perkalian matriks satuan memenuhi EᵢⱼEₖₗ = δⱼₖEᵢₗ, sehingga komutator menaikkan jarak indeks. Untuk ukuran 3 × 3, [E₁₂, E₂₃] = E₁₃ dan E₁₃ sentral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung braket matriks basis, menyusun deret pusat bawah, dan menentukan kelas nilpotensi pada contoh 3 × 3.</p>
<h4>Poin bahasan</h4>
<p>• Memakai aturan perkalian matriks satuan. • Memahami kenaikan jarak indeks oleh komutator. • Menghubungkan ukuran matriks dengan batas kelas nilpotensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar matriks segitiga atas ketat berukuran n berbasis Eᵢⱼ untuk i &lt; j, dengan [A, B] = AB − BA. Aturan perkaliannya memberi [Eᵢⱼ, Eₖₗ] = δⱼₖEᵢₗ − δₗᵢEₖⱼ. Suku dengan indeks yang tidak memenuhi syarat bernilai nol. Rantai indeks yang memanjang membuat deret akhirnya lenyap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung kedua hasil kali dengan EᵢⱼEₖₗ = δⱼₖEᵢₗ. Langkah 2: Kurangkan hasil kali kedua dari yang pertama dan tentukan rentang hasilnya. Langkah 3: Ulangi braket dengan aljabar penuh untuk mendapatkan γ₃, γ₄, dan seterusnya hingga nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk ukuran 3 × 3, basisnya E₁₂, E₁₃, E₂₃. E₁₂E₂₃ = E₁₃, sedangkan E₂₃E₁₂ = 0; maka [E₁₂, E₂₃] = E₁₃ dan γ₂ = ℚE₁₃. Produk E₁₂E₁₃, E₁₃E₁₂, E₂₃E₁₃, dan E₁₃E₂₃ semuanya nol. Jadi E₁₃ sentral, γ₃ = 0, dan kelasnya 2. Secara umum, aljabar matriks segitiga atas ketat berukuran n memiliki kelas n − 1 karena panjang maksimum rantai indeks. Latihan: Hitung [E₁₂, E₂₃] pada ukuran 3 × 3 dan tentukan dimensi subruang yang direntangnya. (Kunci: Hasilnya E₁₃ dan dimensinya 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kelas n − 1 berlaku untuk matriks segitiga atas ketat berukuran n ≥ 2 dengan komutator biasa. Contoh terperinci memakai ukuran 3 × 3; klaim umum mengikuti panjang maksimum rantai indeks.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A dan D. Pemakai: pembahasan Heisenberg berdimensi rendah. Matriks E₁₂, E₂₃, E₁₃ merealisasikan relasi Heisenberg dengan E₁₃ sebagai unsur pusat. Periksa urutan faktor sebelum menentukan tanda komutator.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §3.2–§3.3; Erdmann &amp; Wildon (2006) Bab 3–4.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Aljabar Heisenberg sebagai Contoh Lengkap</h2></summary>
<p><strong>Catatan:</strong> Satu braket pusat menghasilkan hasil bagi, pusat, dan derivasi yang dapat dihitung. Sepanjang bab, H adalah aljabar Lie atas ℚ dengan basis x, y, z, [x, y] = z, dan [x, z] = [y, z] = 0. Braket lain ditentukan oleh bilinearitas dan sifat berganti-tanda. Cakupan terbatas pada aljabar Lie ini, bukan grup Heisenberg atau manifold.</p>

<details>
<summary><h3>A. Identitas Jacobi pada Aljabar Heisenberg</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa identitas Jacobi pada H menggunakan [x, y] = z dan sentralitas z.</p>
<h4>Poin bahasan</h4>
<p>Braket bagian dalam dapat bernilai kelipatan z. Karena z sentral, jumlah siklik identitas Jacobi bernilai nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Identitas Jacobi ialah [a, [b, c]] + [b, [c, a]] + [c, [a, b]] = 0 untuk setiap a, b, c ∈ H. Unsur z sentral jika [z, u] = 0 untuk setiap u ∈ H. Sifat berganti-tanda memberi [y, x] = −z dan [x, x] = [y, y] = [z, z] = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan braket bagian dalam dari relasi basis, misalnya [y, x] = −z. Langkah 2: Substitusikan hasilnya ke tiga suku siklik. Langkah 3: Gunakan sentralitas z dan pastikan jumlahnya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = x, b = y, c = x, suku-sukunya ialah [x, [y, x]] = [x, −z] = 0, [y, [x, x]] = [y, 0] = 0, dan [x, [x, y]] = [x, z] = 0. Jumlahnya 0 + 0 + 0 = 0. Trilinearitas dan fakta bahwa x, y, z membentuk basis memungkinkan pemeriksaan pada unsur basis. Latihan: hitung jumlah Jacobi untuk (x, y, z). (Kunci: [x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0 + 0 + [z, z] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan menggunakan relasi H; trilinearitas memungkinkan pemeriksaan pada kombinasi basis. Aljabar Lie lain tidak diklasifikasikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan aturan braket untuk bab ini. Sentralitas z dipakai untuk menghitung pusat, turunan, deret pusat bawah, ideal, dan derivasi. Alat: definisi aljabar Lie dan identitas Jacobi. Pemakai: Subbab B–E.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §3.2; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>B. Pusat dan Aljabar Turunan H</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan pusat Z(H), aljabar turunan [H, H], dan dimensi pusat melalui persamaan koordinat.</p>
<h4>Poin bahasan</h4>
<p>Untuk v = ax + by + cz, braket dengan x dan y memaksa a = b = 0 agar v sentral. Semua braket H merupakan kelipatan z.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pusat Z(H) = {v ∈ H : [v, u] = 0 untuk setiap u ∈ H}. Aljabar turunan [H, H] ialah subruang yang dibangkitkan semua braket [u, v], dengan a, b, c ∈ ℚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis v = ax + by + cz. Langkah 2: Hitung [v, x] = −bz dan [v, y] = az; menyamakan keduanya dengan nol memberi b = a = 0. Langkah 3: Dari braket basis diperoleh [H, H] = ℚz, Z(H) = ℚz, dan dimensi pusat 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil v = 2x − 3y + 5z. Maka [v, x] = 3z dan [v, y] = 2z. Karena z ≠ 0, v bukan unsur pusat. Syarat sentral memberi a = b = 0, sedangkan c bebas. Jadi Z(H) = {cz : c ∈ ℚ} = ℚz dan dimensinya 1. Karena [x, y] = z dan semua braket berada di ℚz, [H, H] = ℚz. Latihan: tentukan apakah w = 4x + 7z sentral, lalu sebutkan [H, H]. (Kunci: [w, y] = 4z ≠ 0, jadi w tidak sentral; [H, H] = ℚz.)</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan Z(H) = [H, H] berlaku untuk H dengan relasi ini. Argumen memakai z ≠ 0 karena z unsur basis.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan aturan braket. Subbab C memakai [H, H] sebagai suku kedua deret pusat bawah, sedangkan Subbab D menguji ideal dengan braket yang sama. Alat: Subbab A. Pemakai: Subbab C–E.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §3.2; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>C. Nilpotensi Aljabar Heisenberg</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung deret pusat bawah H dan menentukan kelas nilpotensinya.</p>
<h4>Poin bahasan</h4>
<p>Deret dimulai dengan γ₁(H) = H dan γ₂(H) = [H, H]. Karena braket dengan z bernilai nol, suku berikutnya lenyap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret pusat bawah didefinisikan oleh γ₁(H) = H dan γᵢ₊₁(H) = [H, γᵢ(H)]. Aljabar nilpoten jika deret mencapai subruang nol. Kelas nilpotensi ialah indeks terakhir dengan suku tidak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung γ₂(H) = [H, H] = ℚz. Langkah 2: Hitung γ₃(H) = [H, ℚz] = 0 karena z sentral. Langkah 3: Karena γ₂(H) ≠ 0 dan γ₃(H) = 0, H nilpoten dengan kelas 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: [x, y] = z menunjukkan z ∈ γ₂(H). Semua braket basis bernilai 0 atau ±z, sehingga γ₂(H) = ℚz. Karena [x, z] = [y, z] = [z, z] = 0, γ₃(H) = 0. Unsur basis z tidak nol, jadi deret berhenti pada suku ketiga dan kelas nilpotensinya 2. Deret tak nolnya terdiri atas H dan ℚz. Latihan: jika γ₁(H) = H dan γ₂(H) = ℚz, hitung γ₃(H) dan kelas nilpotensi H. (Kunci: γ₃(H) = [H, ℚz] = 0; kelas nilpotensi H adalah 2.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan bergantung pada z ≠ 0 dan relasi braket H. Kelas nol tidak dibahas; H bukan aljabar nol.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menghitung γ₂(H) = [H, H] = ℚz. Sentralitas z dari Subbab A menyebabkan γ₃(H) = 0. Alat: Subbab A dan B. Pemakai: Subbab D serta pembahasan aljabar nilpoten.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §3.2; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>D. Ideal pada Aljabar Heisenberg</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah I = ℚx + ℚz merupakan ideal dan menghitung dimensi hasil baginya.</p>
<h4>Poin bahasan</h4>
<p>I ideal jika [H, I] ⊆ I. Pemeriksaan mencakup braket unsur basis H dengan unsur basis I. Hasil bagi H/I dibangkitkan oleh kelas y.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang I ⊆ H disebut ideal jika [u, v] ∈ I untuk setiap u ∈ H dan v ∈ I. H/I ialah ruang vektor kelas unsur H modulo I; braket hasil bagi diturunkan dari H karena I ideal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan basis I, yaitu x dan z, serta basis H, yaitu x, y, z. Langkah 2: Periksa [x, x] = 0, [y, x] = −z, [z, x] = 0; semua braket dengan z juga nol, sehingga hasilnya berada di I. Langkah 3: I ideal, dim I = 2, dan dim(H/I) = 3 − 2 = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk u = 2x + 3y + z ∈ H dan v = 4x + 5z ∈ I, bilinearitas memberi [u, v] = [2x + 3y + z, 4x + 5z] = 12[y, x] = −12z. Karena −12z ∈ I, hasil ini sesuai dengan pemeriksaan basis yang membuktikan [H, I] ⊆ I. Basis x, z memberi dim I = 2; H/I dibangkitkan oleh y + I, jadi dimensinya 1. Latihan: untuk I = ℚx + ℚz, hitung [y, x] dan dimensi H/I. (Kunci: [y, x] = −z ∈ I dan dim(H/I) = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Ideal dan hasil bagi yang dibahas berada di H atas ℚ. Pemeriksaan ideal memakai seluruh basis H.</p>
<h4>Keterkaitan</h4>
<p>Relasi Subbab A dan pusat pada Subbab B membuat pemeriksaan ideal langsung: braket tak nol hanya berupa kelipatan z. Hasil bagi satu dimensi bersifat abelian. Alat: Subbab A dan B. Pemakai: pembahasan homomorfisme dan hasil bagi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §3.2; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>E. Derivasi Diagonal pada Aljabar Heisenberg</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa syarat derivasi bagi peta diagonal pada basis x, y, z.</p>
<h4>Poin bahasan</h4>
<p>Derivasi D memenuhi D([u, v]) = [D(u), v] + [u, D(v)]. Relasi [x, y] = z menentukan D(z) dari D(x) dan D(y).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pertimbangkan peta linear diagonal D(x) = ax, D(y) = by, dan D(z) = cz, dengan a, b, c ∈ ℚ. Peta itu derivasi jika aturan Leibniz berlaku untuk semua pasangan H. Karena bilinear, pemeriksaan cukup pada pasangan basis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan aturan derivasi pada [x, y] = z, sehingga D(z) = [D(x), y] + [x, D(y)]. Langkah 2: Substitusi D(x) = ax dan D(y) = by memberi cz = (a + b)z, jadi c = a + b. Langkah 3: Periksa pasangan basis lain; karena braketnya nol atau melibatkan z, persamaan berlaku saat c = a + b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tetapkan D(x) = x, D(y) = 2y, dan D(z) = 3z. Untuk x, y, ruas kiri D([x, y]) = D(z) = 3z, sedangkan ruas kanan [D(x), y] + [x, D(y)] = [x, y] + [x, 2y] = z + 2z = 3z. Untuk x, z, kedua ruas nol karena [x, z] = [x, 3z] = 0; demikian pula untuk y, z. Pasangan basis yang sama juga memberi nol. Maka D derivasi. Latihan: jika D(x) = 2x dan D(y) = 5y, tentukan D(z) agar peta diagonal menjadi derivasi. (Kunci: D(z) = 7z.)</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menguji peta diagonal pada basis yang ditentukan, bukan mengklasifikasikan semua derivasi H, termasuk yang tidak diagonal.</p>
<h4>Keterkaitan</h4>
<p>Syarat derivasi diperoleh dari [x, y] = z. Sentralitas z menyederhanakan pemeriksaan pasangan basis lainnya. Alat: Subbab A dan B. Pemakai: kajian derivasi dan automorfisme aljabar Lie.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §3.2; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (1972), §1.1, §1.4, dan §2.1; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (2006), Bab 1–4.</p>
</details>
<details>
<summary><h2>Bab 12: Automorfisme aljabar Heisenberg</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas automorfisme aljabar Heisenberg melalui aksi pada pusat, hasil bagi, dan pergeseran pusat. Ambil medan rasional ℚ dan aljabar H berbasis x, y, z, dengan [x, y] = z serta [x, z] = [y, z] = 0. Pusatnya Z(H) = ℚz. Automorfisme mempertahankan pusat; skala pada pusat sama dengan determinan aksi pada H/Z(H). Cakupan bab ini terbatas pada aljabar, bukan grup Lie atau lipatan.</p>

<details>
<summary><h3>A. Citra pusat automorfisme</h3></summary>
<p><strong>Catatan:</strong> Karena Z(H) = ℚz, automorfisme mengirim z ke kelipatan tak nol z. Braket [x, y] menentukan kelipatan tersebut. Misalnya, jika x dikirim ke 2x dan y ke y, maka z dikirim ke 2z.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan citra z dari citra x dan y serta menjelaskan mengapa automorfisme mempertahankan pusat.</p>
<h4>Poin bahasan</h4>
<p>• Z(H) = ℚz adalah ideal karakteristik. • Citra z berbentuk λz, dengan λ ≠ 0. • Persamaan [φ(x), φ(y)] = φ([x, y]) menentukan λ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Automorfisme φ adalah pemetaan linear bijektif yang mempertahankan braket. Tuliskan φ(x) = ax + cy + pz dan φ(y) = bx + dy + qz. Matriks aksi pada H/Z(H), dengan basis x + Z(H), y + Z(H), adalah A = [[a, b], [c, d]]. Nilai p dan q adalah komponen pusat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Komponen pz dan qz tidak menyumbang pada [φ(x), φ(y)] karena z berada di pusat. Langkah 2: Hitung [φ(x), φ(y)] = (ad − bc)z. Langkah 3: Samakan dengan φ([x, y]) = φ(z), sehingga φ(z) = (ad − bc)z. Untuk automorfisme, ad − bc ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tetapkan φ(x) = 2x dan φ(y) = y. Verifikasi: [φ(x), φ(y)] = [2x, y] = 2[x, y] = 2z, sehingga φ(z) = 2z. Matriks hasil bagi [[2, 0], [0, 1]] berdeterminan 2 × 1 = 2, sesuai dengan skala pusat. Determinan tak nol memastikan aksi hasil bagi dapat dibalik. Latihan: Jika φ(x) = 3x dan φ(y) = 2y, tentukan φ(z). (Kunci: φ(z) = 6z.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan ini memakai sifat automorfisme yang mempertahankan braket dan bijektif. Pemetaan linear yang tidak bijektif belum tentu mempertahankan pusat secara surjektif. Medan ℚ memungkinkan pembagian dengan faktor tak nol.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi pusat dan braket H. Pemakai: Subbab B membuktikan skala pusat melalui determinan, C membahas pergeseran pusat, dan D memeriksa automorfisme lengkap. Orientasi: Gunakan φ(z) = (ad − bc)z pada pemeriksaan di subbab D.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.3; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>B. Skala pusat ditentukan oleh determinan</h3></summary>
<p><strong>Catatan:</strong> Determinan aksi dua dimensi pada hasil bagi menentukan skala pusat. Perhitungan braket membuktikan hubungan tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien z pada [φ(x), φ(y)] dan menghubungkannya dengan determinan aksi pada H/Z(H).</p>
<h4>Poin bahasan</h4>
<p>• Braket dua kombinasi linear. • Determinan ad − bc. • Persamaan [φ(x), φ(y)] = φ([x, y]).</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan φ(x) = ax + cy + pz dan φ(y) = bx + dy + qz. Matriks A = [[a, b], [c, d]] memiliki kolom dari citra x dan y pada hasil bagi, serta determinan ad − bc.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kembangkan braket dengan sifat bilinear dan fakta bahwa z berada di pusat. Langkah 2: Gunakan [x, y] = z dan [y, x] = −z, sehingga [φ(x), φ(y)] = (ad − bc)z. Langkah 3: Samakan dengan φ(z). Jadi skala pusat sama dengan det(A), yang tak nol untuk automorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil φ(x) = x + y dan φ(y) = 2x + 3y. Verifikasi: [x + y, 2x + 3y] = 2[x, x] + 3[x, y] + 2[y, x] + 3[y, y]. Karena [x, x] dan [y, y] nol, hasilnya 3z − 2z = z. Matriks hasil bagi [[1, 2], [1, 3]] berdeterminan 1 × 3 − 2 × 1 = 1, maka φ(z) = z. Latihan: Untuk φ(x) = 2x + y dan φ(y) = x + 2y, tentukan determinan dan φ(z). (Kunci: determinan 3 dan φ(z) = 3z.)</p>
<h4>Batas Cakupan</h4>
<p>Komponen pz dan qz tidak memengaruhi braket karena [z, u] = 0 untuk setiap u ∈ H. Rumus tetap berlaku jika determinan nol, tetapi pemetaan itu bukan automorfisme.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A, yang menetapkan citra pusat melalui braket. Pemakai: Subbab C membahas pergeseran dan D menggabungkan matriks hasil bagi dengan skala pusat. Orientasi: Periksa pergeseran, lalu terapkan rumus determinan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.3; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>C. Pergeseran pusat yang bebas</h3></summary>
<p><strong>Catatan:</strong> Komponen pusat pada citra x dan y dapat dipilih bebas karena braket dengan z bernilai nol. Namun, citra z tetap ditentukan oleh determinan aksi pada hasil bagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa bahwa pergeseran pusat tidak mengubah braket dan menentukan invers untuk contoh sederhana.</p>
<h4>Poin bahasan</h4>
<p>• Citra x dan y dapat memuat pz dan qz. • Braket dengan z bernilai nol. • Pergeseran tidak mengubah aksi pada H/Z(H).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pergeseran pusat menambahkan kelipatan z pada citra pembangkit, misalnya φ(x) = x + pz dan φ(y) = y + qz. Jika φ(z) = z, aksi pada hasil bagi adalah identitas dan determinannya 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan citra x dan y ke [φ(x), φ(y)]. Langkah 2: Hilangkan suku yang memuat braket dengan z karena nilainya nol. Langkah 3: Pastikan hasilnya sama dengan φ(z); untuk aksi hasil bagi identitas, hasilnya z.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tetapkan φ(x) = x + 5z, φ(y) = y − 2z, dan φ(z) = z. Verifikasi: [x + 5z, y − 2z] = [x, y] − 2[x, z] + 5[z, y] − 10[z, z] = z, karena tiga suku terakhir nol. Inversnya mengirim x ke x − 5z, y ke y + 2z, dan z ke z. Latihan: Periksa φ(x) = x + 3z, φ(y) = y + z, φ(z) = z. (Kunci: [x + 3z, y + z] = z; invers mengirim x ke x − 3z dan y ke y − z.)</p>
<h4>Batas Cakupan</h4>
<p>Kebebasan p dan q berlaku karena keduanya merupakan kelipatan unsur pusat. Untuk matriks hasil bagi umum, skala pusat tidak bebas, tetapi harus sama dengan determinannya.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A dan B, khususnya rumus skala pusat. Pemakai: Subbab D menggabungkan pergeseran dengan aksi hasil bagi umum. Orientasi: Tempatkan p dan q pada komponen pusat citra x dan y dalam matriks penuh.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.3; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>D. Bentuk matriks lengkap automorfisme</h3></summary>
<p><strong>Catatan:</strong> Pilih matriks hasil bagi invertibel A dan pergeseran pusat p, q; citra z harus det(A)z. Matriks penuh memperlihatkan syarat bijektivitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis matriks penuh automorfisme dan memeriksa determinan serta pelestarian braket pada contoh numerik.</p>
<h4>Poin bahasan</h4>
<p>• Kolom matriks menyatakan citra x, y, z. • Determinan matriks penuh adalah (det A)². • Pergeseran tidak mengubah syarat invertibilitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam urutan basis x, y, z, matriks penuh ialah M = [[a, b, 0], [c, d, 0], [p, q, ad − bc]]. Kolomnya menyatakan φ(x), φ(y), dan φ(z).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk A = [[a, b], [c, d]] dari koefisien x dan y pada citra pembangkit. Langkah 2: Tetapkan φ(z) = (ad − bc)z agar braket dipertahankan. Langkah 3: Hitung det(M) = (ad − bc)²; M invertibel tepat ketika det(A) ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil A = [[2, 0], [0, 3]] dan p = q = 0. Maka φ(x) = 2x, φ(y) = 3y, dan φ(z) = 6z. Verifikasi: [2x, 3y] = 2 × 3[x, y] = 6z = φ(z). Matriks penuh diag(2, 3, 6) berdeterminan 2 × 3 × 6 = 36 = (2 × 3)², sehingga pemetaan bijektif. Latihan: Ambil A = [[1, 1], [0, 2]] dan p = q = 0. Tentukan φ(z) dan determinan matriks penuh. (Kunci: det(A) = 2, φ(z) = 2z, dan det(M) = 4.)</p>
<h4>Batas Cakupan</h4>
<p>Matriks menggunakan basis x, y, z dan medan ℚ. Automorfisme mensyaratkan det(A) ≠ 0. Nilai p dan q boleh berupa bilangan rasional apa pun dan tidak mengubah determinan penuh.</p>
<h4>Keterkaitan</h4>
<p>Alat: Rumus determinan pada subbab B dan pergeseran pada subbab C. Pemakai: Subbab E membedakan automorfisme H dari aksi pada hasil bagi. Orientasi: Gunakan matriks penuh untuk menguji bijektivitas, lalu proyeksikan ke H/Z(H).</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.3; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>E. Aksi pada hasil bagi tidak menentukan automorfisme sepenuhnya</h3></summary>
<p><strong>Catatan:</strong> Dua automorfisme dapat memiliki aksi sama pada H/Z(H), tetapi berbeda pada H karena pergeseran pusat. Jadi, aksi hasil bagi tidak mencatat seluruh informasi automorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa pergeseran pusat dapat menghasilkan automorfisme bukan identitas yang bertindak sebagai identitas pada H/Z(H).</p>
<h4>Poin bahasan</h4>
<p>• Proyeksi menghapus komponen pusat. • Pergeseran x sebesar z tidak mengubah kelas x + Z(H). • Automorfisme pada H dapat berbeda meskipun aksi hasil baginya sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tuliskan π: H → H/Z(H) untuk pemetaan hasil bagi. Kelas x + Z(H) dan y + Z(H) menjadi basis. Pemetaan terinduksi φ̄ memenuhi φ̄(u + Z(H)) = φ(u) + Z(H).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung citra pembangkit di H dan pastikan braket dipertahankan. Langkah 2: Proyeksikan citra ke H/Z(H), sehingga kelipatan z terhapus. Langkah 3: Bandingkan pemetaan pada H dengan pemetaan terinduksi; aksi sama pada hasil bagi tidak berarti φ identitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tetapkan φ(x) = x + z, φ(y) = y, dan φ(z) = z. Verifikasi: [x + z, y] = [x, y] + [z, y] = z = φ(z), sehingga braket dipertahankan. Inversnya mengirim x ke x − z, y ke y, dan z ke z, sehingga φ bijektif. Pada hasil bagi, φ̄(x + Z(H)) = x + Z(H) dan φ̄(y + Z(H)) = y + Z(H). Jadi φ̄ identitas, sedangkan φ bukan identitas pada H. Latihan: Untuk ψ(x) = x + 4z, ψ(y) = y, ψ(z) = z, tentukan aksi pada hasil bagi dan apakah ψ identitas pada H. (Kunci: Aksi hasil bagi identitas; ψ bukan identitas pada H.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membandingkan automorfisme H dengan pemetaan terinduksi pada hasil bagi pusat, bukan representasi adjoin. Informasi pergeseran pusat hilang saat citra diproyeksikan ke H/Z(H).</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab C dan D tentang pergeseran pusat dan matriks penuh. Pemakai: Pembahasan automorfisme dan hasil bagi dapat memakai contoh ini untuk membedakan aksi pada aljabar dari aksi terinduksi. Orientasi: Catat matriks hasil bagi beserta parameter pergeseran pusat agar automorfisme terurai lengkap.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.3; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Aljabar Lie sl₂ dan perubahan karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas relasi dasar sl₂ dan perbedaan karakteristik nol dengan karakteristik dua. Pada subbab A–D, medan k adalah ℚ atau ℂ, e = E₁₂, f = E₂₁, h = diag(1, −1), dan [x,y] = xy − yx. Relasinya [h,e] = 2e, [h,f] = −2f, dan [e,f] = h. Ruang sl₂(k) dibangkitkan oleh e, f, h. Pembagian dengan 2 hanya sah jika karakteristik bukan dua.</p>

<details>
<summary><h3>A. Tabel aljabar Lie sl₂</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung braket pada basis e, f, h, menyusun tabelnya, dan memeriksa penutupan di sl₂(k).</p>
<h4>Poin bahasan</h4>
<p>Relasi dasar, braket diagonal, anti-simetri, dan penutupan. Tabel mencatat braket pasangan basis, bukan perkalian asosiatif.</p>
<h4>Definisi &amp; notasi</h4>
<p>sl₂(k) ialah ruang matriks dua kali dua berjejak nol dengan braket komutator. Basisnya e = [[0,1],[0,0]], f = [[0,0],[1,0]], h = [[1,0],[0,−1]]. Berlaku [x,x] = 0 dan [y,x] = −[x,y].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Perkalian matriks memberi [h,e] = 2e, [h,f] = −2f, dan [e,f] = h. Langkah 2: Gunakan anti-simetri untuk pasangan terbalik, misalnya [e,h] = −2e dan [f,e] = −h; pasangan diagonal bernilai nol. Langkah 3: Jejak e, f, dan h nol, sehingga setiap hasil braket tetap di sl₂(k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dengan h = diag(1,−1) dan e = E₁₂, he = E₁₂, sedangkan eh = −E₁₂. Jadi [h,e] = he − eh = E₁₂ − (−E₁₂) = 2E₁₂ = 2e. Selain itu, [h,f] = −2f dan [e,f] = ef − fe = E₁₁ − E₂₂ = h. Latihan: Hitung [f,h] dan [h,h]. (Kunci: [f,h] = 2f dan [h,h] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Medan di sini ℚ atau ℂ. Braket komutator matriks memenuhi aksioma aljabar Lie; pembagian dengan 2 tidak dapat langsung diterapkan dalam karakteristik dua.</p>
<h4>Keterkaitan</h4>
<p>Relasi ini digunakan untuk menentukan pusat dan ideal pada subbab B dan C, serta membedakan subaljabar Lie dari subaljabar asosiatif pada subbab D.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §7.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>B. Pusat aljabar Lie sl₂</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pusat Z(sl₂(k)), yaitu unsur yang berbraket nol dengan seluruh aljabar Lie.</p>
<h4>Poin bahasan</h4>
<p>Nyatakan unsur umum pada basis, uji braket dengan h dan e, lalu tentukan pusat. Argumen memakai 2 ≠ 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Z(sl₂(k)) = {v ∈ sl₂(k) : [v,x] = 0 untuk semua x ∈ sl₂(k)}. Tuliskan v = ae + bf + ch, dengan a, b, c ∈ k. Karena e, f, h basis, v = 0 tepat jika semua koefisiennya nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Syarat [v,h] = 0 memberi −2ae + 2bf = 0, sehingga a = b = 0 karena basis bebas dan 2 ≠ 0. Langkah 2: Dengan demikian [v,e] = [ch,e] = −2ce = 0, maka c = 0. Langkah 3: Jadi Z(sl₂(k)) = {0} dan dimensinya 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk v = 3e + 2f + h di sl₂(ℚ), [v,h] = −6e + 4f ≠ 0, sehingga v bukan unsur pusat. Secara umum, [v,h] memaksa a = b = 0, lalu [ch,e] memaksa c = 0. Latihan: Apakah v = 5h berada di pusat sl₂(ℚ)? (Kunci: Tidak; [5h,e] = 10e ≠ 0.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku dalam karakteristik nol. Dalam karakteristik dua, pembatalan faktor 2 tidak sah dan pusat dapat berbeda.</p>
<h4>Keterkaitan</h4>
<p>Relasi subbab A menjadi dasar perhitungan. Penentuan pusat juga menjadi pemeriksaan awal untuk memahami representasi adjoint dan ideal pada subbab C.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §7.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>C. Ideal aljabar Lie sl₂</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bahwa sl₂(k) sederhana untuk k = ℚ atau ℂ, yaitu hanya memiliki ideal {0} dan sl₂(k).</p>
<h4>Poin bahasan</h4>
<p>Ideal tertutup terhadap braket dengan semua unsur aljabar Lie. Tindakan ad_h memisahkan komponen e, f, h, lalu braket basis menghasilkan arah lainnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang I ⊆ sl₂(k) disebut ideal jika [x,y] ∈ I untuk x ∈ sl₂(k) dan y ∈ I. Operator ad_h(x) = [h,x] memiliki nilai eigen 2, −2, dan 0 pada e, f, h.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil ideal tak nol I dan x = ae + bf + ch tak nol di dalamnya. Polinomial proyeksi pada ad_h memisahkan komponen dengan nilai eigen 2, −2, atau 0; pembagian yang diperlukan sah dalam karakteristik nol. Langkah 2: Salah satu komponen tak nol ae, bf, atau ch berada di I, sehingga I memuat e, f, atau h setelah dikalikan skalar bukan nol. Langkah 3: Jika e ∈ I, maka [f,e] = −h dan [f,h] = 2f berada di I. Jika f ∈ I, gunakan [e,f] = h dan [e,h] = −2e. Jika h ∈ I, braket dengan e dan f menghasilkan e dan f. Jadi I = sl₂(k).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Jika I memuat e, maka [f,e] = −h ∈ I, sehingga h ∈ I. Selanjutnya [f,h] = 2f ∈ I; karena 2 dapat dibalik di ℚ, f ∈ I. Maka I memuat e, f, h, jadi dim I = 3 dan I = sl₂(ℚ). Jika unsur awalnya f atau h, gunakan relasi pada langkah 3. Latihan: Jika I memuat h, unsur basis apa yang diperoleh dari [h,e] dan [h,f]? (Kunci: I memuat 2e dan −2f, sehingga e dan f berada di I.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti memakai pemisahan nilai eigen dan pembagian dengan 2. Kesimpulan ini tidak berlaku otomatis untuk semua medan, khususnya medan berkarakteristik dua.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memberi tabel braket dan subbab B membahas pusat. Kesederhanaan menyangkut ideal, bukan penutupan terhadap perkalian matriks biasa.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §7.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>D. Matriks berjejak nol bukan subaljabar asosiatif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan penutupan terhadap braket Lie dari penutupan terhadap perkalian matriks.</p>
<h4>Poin bahasan</h4>
<p>Matriks berjejak nol tertutup terhadap komutator, tetapi belum tentu terhadap perkalian. Kuadrat h memberi contoh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jejak tr(A) ialah jumlah unsur diagonal A. Subaljabar Lie tertutup terhadap braket, sedangkan subaljabar asosiatif harus tertutup terhadap perkalian matriks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: h = diag(1,−1) berjejak 1 + (−1) = 0, sehingga h ∈ sl₂(ℚ). Langkah 2: h² = diag(1,1) = I₂. Langkah 3: tr(h²) = tr(I₂) = 2 ≠ 0, sehingga h² tidak berada di sl₂(ℚ). Maka sl₂(ℚ) bukan subaljabar asosiatif matriks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk A = h, tr(A) = 0, tetapi A² = I₂ dan tr(A²) = 2. Sebaliknya, [h,e] = 2e tetap berjejak nol. Jadi penutupan terhadap braket tidak mengharuskan penutupan terhadap kuadrat atau perkalian biasa. Latihan: Hitung tr(f) dan tr(f²), dengan f = E₂₁. (Kunci: tr(f) = 0; f² = 0, sehingga tr(f²) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini berlaku untuk matriks dua kali dua di atas ℚ atau ℂ. Ini menunjukkan kegagalan penutupan asosiatif, bukan kegagalan aksioma aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memakai komutator sebagai braket. Contoh ini menegaskan bahwa komutator dan perkalian matriks harus dibedakan saat menyebut subaljabar.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §7.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>E. Perbandingan karakteristik dua</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa relasi dan kesimpulan karakteristik nol dapat berubah dalam karakteristik dua.</p>
<h4>Poin bahasan</h4>
<p>Dalam karakteristik dua, 1 = −1, matriks satuan berjejak nol, dan koefisien 2 menjadi nol. Akibatnya, pusat dapat tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan 𝔽₂ medan dengan unsur 0 dan 1 serta 1 + 1 = 0. sl₂(𝔽₂) ialah ruang matriks dua kali dua berjejak nol dengan braket komutator. Di sini tr(I₂) = 1 + 1 = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: tr(I₂) = 0, sehingga I₂ ∈ sl₂(𝔽₂). Langkah 2: Untuk setiap matriks X, [I₂,X] = I₂X − XI₂ = X − X = 0. Langkah 3: I₂ bukan matriks nol dan berkomutasi dengan semua X, sehingga pusat sl₂(𝔽₂) tak nol dan aljabar ini tidak sederhana.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk X = E₁₂, I₂E₁₂ = E₁₂ dan E₁₂I₂ = E₁₂, maka [I₂,E₁₂] = 0. Demikian pula [I₂,E₂₁] = 0; I₂ juga berkomutasi dengan semua matriks diagonal. Jadi I₂ unsur pusat tak nol, berbeda dari hasil subbab B. Latihan: Hitung [I₂,E₂₁] di 𝔽₂. (Kunci: [I₂,E₂₁] = E₂₁ − E₂₁ = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini hanya membahas aljabar matriks di atas 𝔽₂. Hasil karakteristik nol tidak terbantahkan; contoh ini menunjukkan perlunya memeriksa medan sebelum membagi dengan 2.</p>
<h4>Keterkaitan</h4>
<p>Subbab B memakai 2 ≠ 0 untuk menentukan pusat, sedangkan subbab C membagi dengan 2 dalam argumen ideal. Kedua langkah itu tidak dapat langsung diterapkan dalam karakteristik dua.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §7.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>F. Berkas ringkasan koefisien struktur sl₂</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatukan relasi dasar dalam bentuk operator adjoint dan mencocokkan koefisiennya dengan tabel braket.</p>
<h4>Poin bahasan</h4>
<p>Matriks ad_e, ad_f, dan ad_h pada basis (e,f,h), serta hubungan komutator operator dengan braket asal. Kolom matriks menyatakan hasil operator pada unsur basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk x ∈ sl₂(k), ad_x(y) = [x,y]. Matriks operator memakai urutan kolom (e,f,h). Komutator operator ialah [S,T] = ST − TS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: ad_h(e) = 2e, ad_h(f) = −2f, ad_h(h) = 0, sehingga matriksnya diag(2,−2,0). Langkah 2: Kolom ad_e berasal dari [e,e] = 0, [e,f] = h, dan [e,h] = −2e, sehingga berturut-turut 0, h, −2e. Langkah 3: Periksa [ad_e,ad_f] = ad_h pada basis. Pada h, ad_e(ad_f(h)) − ad_f(ad_e(h)) = ad_e(2f) − ad_f(−2e) = 2h − 2h = 0, sama dengan ad_h(h). Periksa pula unsur basis lainnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Kolom ketiga ad_e ialah koordinat [e,h] = −2e, yaitu (−2,0,0). Kolom pertama ad_h ialah koordinat [h,e] = 2e, yaitu (2,0,0). Dengan urutan basis (e,f,h), [h,f] = −2f memberi kolom kedua ad_h sebesar (0,−2,0). Latihan: Tuliskan koordinat ad_h(f) pada basis (e,f,h). (Kunci: (0,−2,0).)</p>
<h4>Batas Cakupan</h4>
<p>Matriks operator memakai basis (e,f,h) dan medan berkarakteristik nol. Perubahan urutan basis mengubah tampilan matriks, bukan operatornya.</p>
<h4>Keterkaitan</h4>
<p>Ringkasan ini merangkum subbab A dan menyiapkan pembahasan representasi aljabar Lie. Identitas komutator operator perlu diperiksa konsisten pada ketiga unsur basis.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.2, §7.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (Springer GTM 9, 1972), §1.1–§1.2 untuk definisi dan aljabar Lie matriks, §2.1 untuk ideal, §2.3 untuk automorfisme, serta §6.1 untuk modul; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (Springer, 2006), Bab 1–2 untuk braket matriks, subaljabar, ideal, dan homomorfisme, serta Bab 3–4 untuk aljabar Lie berdimensi rendah, sl₂, dan aljabar nilpoten.</p>
</details>
<details>
<summary><h2>Bab 14: Representasi dasar aljabar Lie</h2></summary>
<p><strong>Catatan:</strong> Representasi aljabar Lie mempertahankan braket, bukan perkalian asosiatif pada pembangkit. Representasi ialah peta linear ρ:L→End(V) dengan ρ([x,y])=ρ(x)ρ(y)−ρ(y)ρ(x). Bab ini membahas aksi pada vektor, representasi trivial dan alami, aksi satu dimensi, serta peta yang mempertahankan aksi. Ruang vektor berdimensi hingga atas bilangan rasional digunakan, kecuali dinyatakan lain.</p>

<details>
<summary><h3>A. Aksi pada vektor</h3></summary>
<p><strong>Catatan:</strong> Bandingkan [ρ(h),ρ(e)] dengan ρ([h,e]). Untuk ρ(h)=diag(1,−1) dan ρ(e)=E₁₂ pada ruang dua dimensi, komutatornya 2E₁₂. Ini menguji syarat representasi, bukan sekadar aksi pada satu vektor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung komutator operator dan menghubungkannya dengan braket aljabar Lie.</p>
<h4>Poin bahasan</h4>
<p>• Menulis x·v=ρ(x)v. • Menurunkan [x,y]·v=x·(y·v)−y·(x·v). • Memeriksa bahwa aksi mempertahankan braket.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi aljabar Lie ialah homomorfisme ρ:L→End(V), dengan End(V) aljabar operator linear pada V dan [A,B]=AB−BA. Aksi ditulis x·v=ρ(x)v. Maka ρ([x,y])v=ρ(x)ρ(y)v−ρ(y)ρ(x)v untuk setiap x,y∈L dan v∈V.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis ρ(x) dan ρ(y) pada basis yang sama. Langkah 2: Hitung ρ(x)ρ(y)−ρ(y)ρ(x), lalu bandingkan dengan ρ([x,y]). Langkah 3: Kesamaan untuk semua pembangkit dan relasi yang diperiksa memastikan syarat representasi pada relasi tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil h=diag(1,−1) dan e=E₁₂=((0,1),(0,0)). Perkalian he menghasilkan E₁₂ karena entri kanan atasnya 1×1=1. Perkalian eh menghasilkan −E₁₂ karena entri itu 1×(−1)=−1. Jadi [h,e]=he−eh=E₁₂−(−E₁₂)=2E₁₂. Jika [h,e]=2e, maka ρ([h,e])=2E₁₂, sama dengan [ρ(h),ρ(e)]. Latihan: Tuliskan rumus aksi [x,y]·v. (Kunci: [x,y]·v=x·(y·v)−y·(x·v).)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai matriks dua kali dua atas bilangan rasional. Pemeriksaan beberapa pembangkit hanya menguji relasi yang ditampilkan; aljabar lain memerlukan pemeriksaan semua relasinya. Operator representasi tidak harus dapat dibalik.</p>
<h4>Keterkaitan</h4>
<p>Alat: Perkalian matriks dan braket komutator. Pemakai: Subbab B–E. Orientasi: Operator representasi tidak harus dapat dibalik, termasuk dalam representasi trivial, alami, dan peta yang mempertahankan aksi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2, §6.1; Erdmann &amp; Wildon (2006) Bab 5–6.</p>
</details>

<details>
<summary><h3>B. Representasi trivial</h3></summary>
<p><strong>Catatan:</strong> Representasi trivial mengirim setiap unsur aljabar Lie ke operator nol. Dimensi ruang vektor dapat positif; yang nol adalah aksinya, bukan ruangnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali representasi trivial dan memeriksa syarat homomorfisme braketnya.</p>
<h4>Poin bahasan</h4>
<p>• Mengirim semua x∈L ke operator nol. • Memeriksa relasi braket. • Mengenali bahwa setiap subruang tetap invariant.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada ruang vektor V, representasi trivial didefinisikan oleh ρ(x)=0 untuk setiap x∈L. Kedua ruas syarat representasi bernilai nol: ρ([x,y])=0 dan [ρ(x),ρ(y)]=[0,0]=0. Subruang U⊆V invariant jika ρ(x)u∈U untuk setiap x∈L dan u∈U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan ruang V, misalnya ruang bilangan rasional berdimensi dua. Langkah 2: Definisikan ρ(x) sebagai matriks nol untuk setiap x. Langkah 3: Pastikan kedua sisi identitas braket nol dan setiap subruang invariant.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil V=ℚ² dan ρ(x)=((0,0),(0,0)). Jejak operator ini 0+0=0. Untuk x,y∈L, kedua hasil kali ρ(x)ρ(y) dan ρ(y)ρ(x) nol, sehingga komutator dan ρ([x,y]) juga nol. Garis U yang dibentang oleh (1,0) invariant karena ρ(x)(1,0)=(0,0)∈U. Garis yang dibentang oleh (0,1) juga invariant. Latihan: Hitung jejak operator nol pada ℚ². (Kunci: 0+0=0.)</p>
<h4>Batas Cakupan</h4>
<p>Semua subruang invariant pada aksi trivial. Untuk aksi tidak trivial, invariansi diperiksa dengan menerapkan setiap operator pada unsur subruang.</p>
<h4>Keterkaitan</h4>
<p>Alat: Definisi representasi pada Subbab A. Pemakai: Subbab D dan E. Orientasi: Representasi trivial menjadi pembanding bagi representasi alami dan menunjukkan bahwa ruang berdimensi positif dapat memiliki aksi nol.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2, §6.1; Erdmann &amp; Wildon (2006) Bab 5–6.</p>
</details>

<details>
<summary><h3>C. Representasi alami sl₂</h3></summary>
<p><strong>Catatan:</strong> Aljabar Lie sl₂ memiliki pembangkit e, f, h dengan relasi [h,e]=2e, [h,f]=−2f, dan [e,f]=h. Representasi alami bekerja pada ruang kolom berdimensi dua menggunakan matriks pembangkit tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung aksi pembangkit pada vektor basis dan memeriksa relasi representasi alami.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan matriks dua kali dua. • Menguji tiga relasi pembangkit. • Menghitung aksi e dan f pada basis standar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan e=E₁₂=((0,1),(0,0)), f=E₂₁=((0,0),(1,0)), dan h=diag(1,−1). Pada basis v₁=(1,0), v₂=(0,1), aksi alami ialah perkalian matriks pada kolom. sl₂ menyatakan aljabar Lie matriks jejak nol dua kali dua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan setiap matriks pembangkit pada v₁ dan v₂. Langkah 2: Hitung [h,e], [h,f], dan [e,f]. Langkah 3: Bandingkan hasilnya dengan 2e, −2f, dan h untuk memastikan ketiga relasi dipenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk v₂=(0,1), diperoleh ev₂=(1,0)=v₁ karena entri pertama hasil perkalian 0×0+1×1=1. Selanjutnya, fv₁=v₂ dan hv₁=v₁, hv₂=−v₂. Dari perkalian matriks, he=E₁₂ dan eh=−E₁₂, sehingga [h,e]=2E₁₂=2e. Demikian pula [h,f]=−2f dan [e,f]=diag(1,−1)=h. Jadi aksi pada basis memenuhi ketiga relasi. Latihan: Hitung fv₁. (Kunci: fv₁=(0,1)=v₂.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai representasi matriks alami pada ruang berdimensi dua atas bilangan rasional. Perhitungan ini tidak mengklasifikasikan representasi berdimensi lebih tinggi.</p>
<h4>Keterkaitan</h4>
<p>Alat: Syarat mempertahankan braket pada Subbab A dan pembanding pada Subbab B. Pemakai: Subbab D dan E. Orientasi: Relasi pembangkit contoh ini digunakan untuk membahas aksi satu dimensi dan peta yang mempertahankan aksi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2, §6.1; Erdmann &amp; Wildon (2006) Bab 5–6.</p>
</details>

<details>
<summary><h3>D. Aksi satu dimensi aljabar Lie</h3></summary>
<p><strong>Catatan:</strong> Pada ruang berdimensi satu, semua operator berupa perkalian skalar sehingga komutatornya nol. Maka representasi satu dimensi mengirim braket ke nol. Untuk sl₂, e, f, dan h harus bertindak sebagai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap representasi satu dimensi sl₂ atas bilangan rasional bersifat trivial.</p>
<h4>Poin bahasan</h4>
<p>• Komutator skalar bernilai nol. • Aksi mematikan braket. • Menggunakan relasi sl₂ dan pembagian oleh 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk V berdimensi satu, End(V) dapat diidentifikasi dengan ℚ. Jika ρ:L→ℚ adalah representasi, [ρ(x),ρ(y)]=0, sehingga ρ([x,y])=0. Aljabar turunan [L,L] ialah subruang yang dibangkitkan semua braket [x,y].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis ρ([x,y])=[ρ(x),ρ(y)]. Langkah 2: Karena komutator skalar nol, ρ mematikan setiap braket. Langkah 3: Gunakan relasi pembangkit dan bagi dengan 2 jika diperlukan; medan tidak boleh berkarakteristik 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan ρ representasi satu dimensi sl₂ atas ℚ. Karena [h,e]=2e, diperoleh ρ(2e)=ρ([h,e])=[ρ(h),ρ(e)]=0. Jadi 2ρ(e)=0 dan ρ(e)=0. Dari [h,f]=−2f diperoleh ρ(f)=0. Dari [e,f]=h diperoleh ρ(h)=0. Maka ketiga pembangkit bertindak sebagai nol. Latihan: Jika 2a=0 di ℚ, tentukan a. (Kunci: a=0, dengan membagi kedua sisi oleh 2.)</p>
<h4>Batas Cakupan</h4>
<p>Pembagian oleh 2 memerlukan medan berkarakteristik bukan 2. Kesimpulan tentang sl₂ mengikuti relasi pembangkitnya dan tidak otomatis berlaku untuk setiap aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Alat: Relasi sl₂ pada Subbab C. Pemakai: Subbab E. Orientasi: Komutativitas operator skalar membedakan aksi satu dimensi dari aksi alami berdimensi dua.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2, §6.1; Erdmann &amp; Wildon (2006) Bab 5–6.</p>
</details>

<details>
<summary><h3>E. Peta yang mempertahankan aksi aljabar Lie</h3></summary>
<p><strong>Catatan:</strong> Peta linear T:V→W mempertahankan aksi jika Tρ(x)=σ(x)T untuk setiap x∈L. Jika ruang dan aksinya sama, syaratnya Tρ(x)=ρ(x)T. Peta ini juga disebut pemeta antarrepresentasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun persamaan komutasi dan menentukan semua peta yang mempertahankan aksi alami sl₂ pada ℚ².</p>
<h4>Poin bahasan</h4>
<p>• Memaksakan Tρ(x)=σ(x)T. • Memeriksa pengaruh peta pada subruang dan hasil peta. • Menyelesaikan persamaan linear untuk entri matriks T.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V dan σ pada W, T:V→W mempertahankan aksi jika T(ρ(x)v)=σ(x)T(v) untuk semua x∈L dan v∈V. Jika U⊆V invariant, pembatasan aksi pada U juga representasi. Kernel dan citra T invariant karena Tρ(x)=σ(x)T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis T sebagai matriks umum dengan entri tak diketahui. Langkah 2: Bentuk Tρ(x)=ρ(x)T untuk setiap pembangkit yang diperlukan. Langkah 3: Selesaikan persamaan entri dan hitung dimensi ruang solusi dari jumlah variabel dikurangi peringkat persamaan bebas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil T=((a,b),(c,d)) pada representasi alami sl₂. Syarat Th=hT memberi b=0 dan c=0, sebab entri luar diagonal pada kedua sisi berlawanan tanda. Jadi T=diag(a,d). Syarat Te=eT memberi d=a: entri kanan atas Te bernilai a, sedangkan eT bernilai d. Maka T=aI; syarat dengan f juga terpenuhi. Dari empat variabel awal, persamaan independen memberi b=0, c=0, dan d=a, sehingga dimensi ruang solusi 4−3=1. Latihan: Berikan satu peta tak nol yang mempertahankan aksi alami tersebut. (Kunci: Identitas I, atau sebarang kelipatan skalar aI.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai aksi alami sl₂ pada ℚ² dan peta dari ruang itu ke dirinya sendiri. Dimensi satu ialah dimensi ruang peta yang mempertahankan aksi, bukan dimensi ℚ².</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A tentang representasi, B tentang aksi trivial, dan C tentang aksi alami. Pemakai: Pembahasan subrepresentasi, kuosien, dan ruang dual. Orientasi: Kernel dan citra peta yang mempertahankan aksi merupakan subruang invariant untuk membangun representasi turunan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §2.2, §6.1; Erdmann &amp; Wildon (2006) Bab 5–6.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (Springer GTM 9, 1972), §2.2 untuk homomorfisme dan representasi serta §6.1 dan §7.1 untuk modul, bobot, dan vektor maksimal sl₂; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (Springer, 2006), Bab 1–2 untuk definisi, matriks, dan homomorfisme, serta Bab 5–6 untuk representasi dan modul sl₂.</p>
</details>
<details>
<summary><h2>Bab 15: Subrepresentasi, representasi hasil bagi, dan representasi dual aljabar Lie</h2></summary>
<p><strong>Catatan:</strong> Subruang invariant memungkinkan aksi aljabar Lie diturunkan ke ruang hasil bagi. Pada ruang dual, tanda negatif memastikan kurung Lie tetap dipertahankan. Bab ini membahas subrepresentasi, ruang hasil bagi, jumlah langsung, representasi dual, serta sifat tak teruraikan dan tak tereduksi.</p>

<details>
<summary><h3>A. Subrepresentasi invariant</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji subrepresentasi dengan memeriksa aksi pada basis subruang.</p>
<h4>Poin bahasan</h4>
<p>Menguji operator aksi pada basis, memperluas pemeriksaan dengan kelinieran, dan membedakan subruang invariant dari yang bukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi ρ dari aljabar Lie L pada V memenuhi ρ([x,y]) = ρ(x)ρ(y) − ρ(y)ρ(x). Subruang W ⊆ V invariant jika ρ(x)w ∈ W untuk setiap x ∈ L dan w ∈ W. Dengan aksi terbatas, W menjadi subrepresentasi. Cukup uji unsur basis L pada unsur basis W, lalu gunakan kelinieran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan basis L dan basis calon subruang W. Langkah 2: Hitung ρ(x)w untuk setiap pasangan unsur basis. Langkah 3: Periksa apakah hasilnya kombinasi linear basis W; jika tidak, W bukan invariant.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada representasi adjoint sl₂, ambil basis e, f, h dengan [f,e] = −h dan W = ℚe. Karena ρ(f)e = [f,e] = −h, sedangkan −h bukan kelipatan e, W tidak invariant. Verifikasi: basis W hanya memuat e, sementara hasil aksi f memiliki koefisien h sebesar −1. Latihan: Untuk W = ℚh pada representasi adjoint yang sama, tentukan apakah W invariant. (Kunci: Tidak, sebab [e,h] = −2e tidak berada di ℚh.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan mengasumsikan ρ telah memenuhi identitas kurung Lie. Contoh menggunakan sl₂ atas ℚ dan tidak menyatakan bahwa semua subruang satu dimensi bukan invariant.</p>
<h4>Keterkaitan</h4>
<p>Invariansi diperlukan agar aksi pada kelas koset terdefinisi. Gagasan ini digunakan pada Subbab B dan membantu memahami jumlah langsung serta keteruraian pada Subbab C dan E.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>B. Representasi hasil bagi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk aksi pada V/W dan menghitung dimensinya untuk contoh berdimensi hingga.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan aksi pada kelas koset, memeriksa ketidakbergantungan pada wakil, dan menggunakan rumus dimensi hasil bagi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan W ⊆ V invariant dalam representasi ρ. Definisikan x·(v + W) = ρ(x)v + W. Jika wakil diganti dengan v + w, dengan w ∈ W, hasil berubah sebesar ρ(x)w ∈ W sehingga kelasnya tetap. Pemetaan hasil bagi q: V → V/W mengirim v ke v + W.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan W invariant terhadap setiap unsur L. Langkah 2: Tetapkan x·(v + W) = ρ(x)v + W dan uji ketidakbergantungan pada wakil. Langkah 3: Jika V berdimensi hingga, hitung dimensi V/W = dimensi V − dimensi W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil aljabar Heisenberg H dengan basis x, y, z, kurung [x,y] = z, dan kurung pasangan basis lain nol. Pusat W = ℚz merupakan ideal, sehingga invariant dalam representasi adjoint. H/W berbasis kelas x + W dan y + W. Verifikasi: dimensi H/W = 3 − 1 = 2; selain itu [x + W,y + W] = z + W = W, kelas nol, sehingga kurung terdefinisi pada hasil bagi. Latihan: Jika dimensi V = 5 dan dimensi W = 2, tentukan dimensi V/W. (Kunci: 5 − 2 = 3.)</p>
<h4>Batas Cakupan</h4>
<p>Aksi hasil bagi memerlukan W invariant; tanpanya, pergantian wakil dapat mengubah kelas hasil. Rumus dimensi berlaku untuk ruang berdimensi hingga.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memberikan uji invariansi yang diperlukan. Hasil bagi mengidentifikasi subruang sebagai nol, sedangkan jumlah langsung pada Subbab C memisahkan komponen representasi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>C. Aksi aljabar Lie pada jumlah langsung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membentuk jumlah langsung dua representasi dan memeriksa dimensinya serta hubungan kurungnya.</p>
<h4>Poin bahasan</h4>
<p>Menggabungkan ruang representasi, membentuk aksi blok diagonal, dan memeriksa hubungan kurung pada tiap komponen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika ρ: L → End(V) dan σ: L → End(U) adalah representasi, V ⊕ U menjadi representasi dengan (ρ ⊕ σ)(x)(v,u) = (ρ(x)v, σ(x)u). Matriks aksinya berbentuk blok diagonal dalam basis gabungan. Kurung Lie bekerja terpisah pada kedua komponen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih basis tiap ruang dan gabungkan menjadi basis V ⊕ U. Langkah 2: Bentuk matriks aksi dengan blok ρ(x) dan σ(x), serta blok luar nol. Langkah 3: Hitung komutator blok untuk memeriksa [ρ ⊕ σ]([x,y]) = [(ρ ⊕ σ)(x),(ρ ⊕ σ)(y)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil representasi trivial berdimensi satu dan representasi alami sl₂ pada ℚ². Jumlah langsung berdimensi 1 + 2 = 3. Untuk e = [[0,1],[0,0]] pada representasi alami, matriks aksinya pada jumlah langsung adalah [[0,0,0],[0,0,1],[0,0,0]], dengan blok pertama dari aksi trivial. Verifikasi: aksi pada (a,v) adalah (0,ev), sehingga dimensi ruang gabungan tiga. Latihan: Jika dimensi dua representasi masing-masing 2 dan 4, berapa dimensi jumlah langsungnya? (Kunci: 2 + 4 = 6.)</p>
<h4>Batas Cakupan</h4>
<p>Uraian membahas jumlah langsung dua representasi. Bentuk matriks bergantung pada basis, tetapi sifat representasinya tidak.</p>
<h4>Keterkaitan</h4>
<p>Jumlah langsung memperlihatkan penguraian menjadi subrepresentasi invariant. Subbab E membedakan penguraian ini dari sifat tak teruraikan. Subbab D membangun aksi pada ruang fungsi linear dari V ke medan skalar.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>D. Tanda negatif pada representasi dual</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan aksi dual dan menjelaskan peran tanda negatif dalam mempertahankan hubungan kurung Lie.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan aksi pada fungsi linear, menuliskannya sebagai matriks transpos negatif, dan memeriksa identitas kurung dengan komutator.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang dual V* terdiri atas fungsi linear φ: V → k, dengan k medan skalar. Untuk representasi ρ pada V, definisikan ρ*(x)φ = −φ ∘ ρ(x). Dalam basis V dan basis dual yang bersesuaian, matriks ρ*(x) adalah −ρ(x)ᵀ. Tanda negatif diperlukan karena transpos membalik urutan perkalian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis A = ρ(x) dalam basis V. Langkah 2: Bentuk matriks dual −Aᵀ dan terapkan pada basis dual. Langkah 3: Untuk x dan y, hitung komutator matriks dual; gunakan (AB)ᵀ = BᵀAᵀ untuk memastikan hasilnya ρ*([x,y]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil V = ℚ² dan ρ(h) = diag(1,−1). Pada basis dual φ₁, φ₂, matriks aksi dual adalah −ρ(h)ᵀ = diag(−1,1). Verifikasi: karena φ₁(v₁) = 1, (ρ*(h)φ₁)(v₁) = −φ₁(ρ(h)v₁) = −1, sehingga ρ*(h)φ₁ = −φ₁. Komutator dual memenuhi [−Aᵀ,−Bᵀ] = −[A,B]ᵀ, sesuai definisi pada [x,y]. Latihan: Jika ρ(h) = diag(2,0), tentukan matriks aksi dualnya. (Kunci: diag(−2,0).)</p>
<h4>Batas Cakupan</h4>
<p>Rumus matriks menggunakan basis berdimensi hingga, sedangkan definisi melalui komposisi tetap berlaku tanpa basis. Tanda negatif merupakan bagian definisi aksi aljabar Lie dual, bukan invers grup.</p>
<h4>Keterkaitan</h4>
<p>Definisi representasi menjamin identitas kurung pada aksi dual. Subbab A membahas subruang invariant, sedangkan Subbab E membedakan representasi tak tereduksi dan tak teruraikan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>E. Representasi tak tereduksi dan tak teruraikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan representasi tak tereduksi dari yang tak teruraikan dan menguji keduanya pada contoh sederhana.</p>
<h4>Poin bahasan</h4>
<p>Mengenali subruang invariant sejati, memeriksa penguraian sebagai jumlah langsung, dan menggunakan operator nilpoten untuk contoh tak teruraikan tetapi tereduksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi tak tereduksi tidak memiliki subruang invariant selain nol dan seluruh ruang. Representasi tak teruraikan tidak dapat ditulis sebagai jumlah langsung dua subrepresentasi tak nol. Pada ruang berdimensi hingga, tak tereduksi mengakibatkan tak teruraikan, tetapi kebalikannya tidak selalu benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Daftarkan subruang calon dan uji invariansinya terhadap operator aksi. Langkah 2: Jika ada subruang invariant sejati tak nol, representasi tereduksi. Langkah 3: Uji apakah ada dua subrepresentasi invariant tak nol yang jumlah langsungnya seluruh ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil aljabar Lie satu dimensi L = ℚx dengan ρ(x) = J₂ = [[0,1],[0,0]] pada V = ℚ². Subruang W = ℚe₁ invariant karena J₂e₁ = 0, jadi representasi tereduksi. Untuk menunjukkan bahwa representasi tak teruraikan, misalkan garis invariant dibangkitkan v = ae₁ + be₂. Jika b ≠ 0, J₂v = be₁ harus berada di ℚv, sehingga v searah dengan e₁, bertentangan dengan b ≠ 0. Jadi satu-satunya garis invariant ialah ℚe₁; garis ini tidak memiliki pasangan garis invariant yang melengkapi V. Latihan: Untuk aksi nol pada ℚ², apakah representasi tak tereduksi dan tak teruraikan? (Kunci: Tidak tak tereduksi karena setiap garis invariant; tidak tak teruraikan karena ℚ² = ℚe₁ ⊕ ℚe₂ sebagai jumlah langsung subrepresentasi.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai medan ℚ dan ruang berdimensi dua. Pada dimensi lebih tinggi, semua dimensi subruang sejati perlu diperiksa untuk membuktikan ketaktereduksian.</p>
<h4>Keterkaitan</h4>
<p>Uji invariansi Subbab A membantu menentukan ketereduksian. Jumlah langsung pada Subbab C memberi bentuk penguraian yang dilarang bagi representasi tak teruraikan. Hasil bagi dan dual pada Subbab B dan D menyediakan representasi lain untuk dianalisis.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>
<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (Springer GTM 9, 1972), §2.2 tentang homomorfisme dan representasi serta §6.1 tentang modul; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (Springer, 2006), Bab 1–2 tentang subaljabar, ideal, homomorfisme, dan representasi, serta Bab 5–6 tentang representasi dan modul sl₂.</p>
</details>
<details>
<summary><h2>Bab 16: Tensor dan ruang pemetaan representasi Lie</h2></summary>
<p><strong>Catatan:</strong> Aksi Lie pada hasil kali tensor merupakan jumlah aksi pada setiap faktor, bukan hasil kalinya. Untuk representasi ρ pada V dan σ pada W, rumusnya ρ<sub>V⊗W</sub>(x) = ρ(x)⊗I + I⊗σ(x). Pada Hom(V,W), aksinya x·T = σ(x)T − Tρ(x). Bab ini membahas perhitungan dan pemeriksaan rumus tersebut, bukan teori umum aljabar tensor.</p>

<details>
<summary><h3>A. Aksi Lie diagonal pada tensor</h3></summary>
<p><strong>Catatan:</strong> Terapkan x pada setiap faktor tensor, lalu jumlahkan hasilnya dengan urutan faktor tetap. Jika h(e<sub>1</sub>) = e<sub>1</sub>, aksi h pada e<sub>1</sub>⊗e<sub>1</sub> memberi dua sumbangan bernilai satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung aksi diagonal dan nilai eigennya pada tensor murni, serta menjelaskan penjumlahan kedua sumbangan.</p>
<h4>Poin bahasan</h4>
<p>• Aksi pada setiap faktor; • perluasan bilinear; • operator jumlah dan nilai eigen tensor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan ρ: 𝔤 → End(V) dan σ: 𝔤 → End(W) representasi. Aksi diagonal pada V⊗W ialah ρ<sub>V⊗W</sub>(x) = ρ(x)⊗I<sub>W</sub> + I<sub>V</sub>⊗σ(x). Pada v⊗w, hasilnya ρ(x)v⊗w + v⊗σ(x)w. I menyatakan operator identitas pada faktor terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan aksi x pada v dan w secara terpisah. Langkah 2: Bentuk ρ(x)v⊗w dan v⊗σ(x)w tanpa mengubah urutan faktor. Langkah 3: Jumlahkan; jika keduanya kelipatan v⊗w, jumlah koefisiennya adalah nilai eigen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil h(e<sub>1</sub>) = e<sub>1</sub> dan tensor e<sub>1</sub>⊗e<sub>1</sub>. Langkah 1: Faktor pertama memberi h(e<sub>1</sub>)⊗e<sub>1</sub> = e<sub>1</sub>⊗e<sub>1</sub>. Langkah 2: Faktor kedua memberi e<sub>1</sub>⊗h(e<sub>1</sub>) = e<sub>1</sub>⊗e<sub>1</sub>. Langkah 3: Jumlahnya 1(e<sub>1</sub>⊗e<sub>1</sub>) + 1(e<sub>1</sub>⊗e<sub>1</sub>) = 2(e<sub>1</sub>⊗e<sub>1</sub>), sehingga nilai eigennya 2. Latihan: Jika h(v) = 3v dan h(w) = −2w, hitung nilai eigen pada v⊗w. (Kunci: 3 + (−2) = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kedua faktor harus menjadi ruang representasi aljabar Lie yang sama, dan ρ serta σ harus mempertahankan kurung Lie. Pembahasan memakai ruang tensor biasa, bukan teori umum aljabar tensor.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi representasi dan hasil kali tensor. Pemakai: subbab B, C, D, dan E. Aksi jumlah menjadi dasar pemeriksaan kurung operator dan aksi pada ruang pemetaan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>B. Kurung aksi tensor</h3></summary>
<p><strong>Catatan:</strong> Aksi diagonal mempertahankan kurung Lie: [ρ<sub>V⊗W</sub>(x),ρ<sub>V⊗W</sub>(y)] = ρ<sub>V⊗W</sub>([x,y]). Suku silang dalam pengembangan kurung saling meniadakan karena operator pada faktor berbeda komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengembangkan kurung dua operator aksi tensor dan memeriksa koefisiennya pada contoh sl(2).</p>
<h4>Poin bahasan</h4>
<p>• Pengembangan kurung jumlah operator; • komutasi operator pada faktor berbeda; • kesesuaian aksi dengan kurung aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kurung operator ialah [A,B] = AB − BA. Tuliskan T<sub>x</sub> = ρ(x)⊗I + I⊗σ(x). Karena operator bekerja pada faktor berbeda, [ρ(x)⊗I,I⊗σ(y)] = 0. Maka kurung T<sub>x</sub> dan T<sub>y</sub> menjadi jumlah kurung pada setiap faktor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan T<sub>x</sub> dan T<sub>y</sub> sebagai jumlah operator pada kedua faktor. Langkah 2: Kembangkan [A+B,C+D] menjadi empat kurung dan hilangkan dua suku silang yang nol. Langkah 3: Gunakan sifat representasi pada tiap faktor untuk memperoleh T<sub>[x,y]</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam sl(2), misalkan [h,e] = 2e dan T<sub>x</sub> = ρ(x)⊗I + I⊗ρ(x). Langkah 1: Kurung faktor pertama ialah [ρ(h),ρ(e)]⊗I = ρ(2e)⊗I. Langkah 2: Kurung faktor kedua ialah I⊗[ρ(h),ρ(e)] = I⊗ρ(2e). Langkah 3: Suku silang nol, sehingga [T<sub>h</sub>,T<sub>e</sub>] = 2ρ(e)⊗I + 2I⊗ρ(e) = 2T<sub>e</sub>. Koefisien T<sub>e</sub> ialah 2. Latihan: Jika [x,y] = 3y, tentukan [T<sub>x</sub>,T<sub>y</sub>]. (Kunci: 3T<sub>y</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen memerlukan aksi representasi pada kedua faktor serta komutasi operator pada faktor berbeda. Hasil kali ρ(x)⊗σ(x) umumnya bukan aksi Lie linear terhadap x.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan sifat homomorfisme representasi. Pemakai: subbab C, D, dan E. Pemeriksaan kurung memastikan aksi diagonal mendefinisikan representasi Lie.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>C. Ruang pemetaan sebagai tensor dengan dual</h3></summary>
<p><strong>Catatan:</strong> Jika dimensinya hingga, Hom(V,W) dapat dikenali dengan V*⊗W. Aksi pada T membandingkan aksi sasaran dan sumber: x·T = σ(x)T − Tρ(x). Pemetaan invarian menyela kedua aksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan pemetaan yang menyela aksi pada modul alami dua dimensi dan menghitung dimensi ruang pemetaan invarian.</p>
<h4>Poin bahasan</h4>
<p>• Identifikasi V*⊗W dengan Hom(V,W); • aksi pada pemetaan; • penyelesaian persamaan komutasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk representasi ρ pada V dan σ pada W, tetapkan (x·T)(v) = σ(x)T(v) − T(ρ(x)v). Pemetaan T invarian jika σ(x)T = Tρ(x) untuk setiap x. Jika V = W dan ρ = σ, T harus komutatif dengan semua ρ(x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis matriks tak diketahui T = [[a,b],[c,d]]. Langkah 2: Bentuk persamaan ρ(x)T − Tρ(x) = 0 untuk pembangkit x. Langkah 3: Selesaikan persamaan linear dan hitung dimensi ruang solusi dengan memperhitungkan hubungan antarkendala.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil representasi alami sl(2) pada Q² dengan h = [[1,0],[0,−1]] dan e = [[0,1],[0,0]]. Langkah 1: Dari hT = Th diperoleh [[a,b],[−c,−d]] = [[a,−b],[c,−d]], sehingga b = 0 dan c = 0. Langkah 2: Kini T = [[a,0],[0,d]]. Dari eT = Te diperoleh [[0,d],[0,0]] = [[0,a],[0,0]], sehingga d = a. Langkah 3: T = aI; semua solusi merupakan kelipatan identitas, jadi dimensinya 1. Latihan: Tentukan pemetaan yang komutatif dengan h dan e pada representasi ini. (Kunci: T = aI, dengan a sembarang skalar.)</p>
<h4>Batas Cakupan</h4>
<p>Identifikasi V*⊗W dengan Hom(V,W) berlaku di dimensi hingga. Contoh membahas pemetaan yang menyela pada representasi alami sl(2), bukan klasifikasi umum modul.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan B serta aljabar linear pada ruang pemetaan. Pemakai: subbab D. Pemetaan invarian menguji hubungan yang kompatibel dengan aksi Lie antara dua representasi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>D. Invarian simetris dan berganti-tanda</h3></summary>
<p><strong>Catatan:</strong> Aksi tensor turun ke pangkat simetris dan berganti-tanda karena mempertahankan relasi yang membentuk ruang hasil bagi. Pada pangkat berganti-tanda tertinggi ruang dua dimensi, aksi matriks bekerja melalui jejaknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung aksi pada pangkat berganti-tanda kedua ruang alami sl(2) dan memeriksanya melalui jejak.</p>
<h4>Poin bahasan</h4>
<p>• Pangkat simetris dan berganti-tanda; • relasi pada hasil bagi tensor; • perhitungan aksi dan jejak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pangkat simetris mengidentifikasi v⊗w dengan w⊗v. Pangkat berganti-tanda memakai relasi v⊗v = 0 dan v⊗w = −w⊗v; unsur sederhana ditulis v∧w. Aksi Lie pada tensor menginduksi aksi pada kedua ruang karena mempertahankan relasi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan x·(v∧w) = ρ(x)v∧w + v∧ρ(x)w. Langkah 2: Substitusikan aksi x pada setiap vektor dasar. Langkah 3: Sederhanakan dengan v∧w = −w∧v, lalu bandingkan koefisien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil ruang alami Q² dengan h(e<sub>1</sub>) = e<sub>1</sub> dan h(e<sub>2</sub>) = −e<sub>2</sub>. Langkah 1: Faktor pertama memberi h(e<sub>1</sub>)∧e<sub>2</sub> = e<sub>1</sub>∧e<sub>2</sub>. Langkah 2: Faktor kedua memberi e<sub>1</sub>∧h(e<sub>2</sub>) = −e<sub>1</sub>∧e<sub>2</sub>. Langkah 3: Jumlahnya nol, sama dengan jejak h, yaitu 1 + (−1) = 0. Latihan: Jika x = diag(2,−2), hitung x·(e<sub>1</sub>∧e<sub>2</sub>). (Kunci: (2 + (−2))(e<sub>1</sub>∧e<sub>2</sub>) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada pangkat berganti-tanda kedua ruang dua dimensi dan aksi turunan dari representasi tensor. Klasifikasi umum invarian pada pangkat berderajat lebih tinggi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan B serta relasi pangkat tensor. Pemakai: subbab E. Contoh menunjukkan aksi Lie turun dari tensor ke ruang yang dibentuk melalui relasi simetri.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>E. Perbedaan aksi tensor grup dan Lie</h3></summary>
<p><strong>Catatan:</strong> Aksi tensor Lie menjumlahkan operator pada tiap faktor. Aksi tensor grup menerapkan unsur grup pada setiap faktor melalui hasil kali operator. Rumus keduanya berkaitan, tetapi tidak dapat dipertukarkan begitu saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan aksi tensor Lie dan grup melalui perhitungan pada basis dua dimensi.</p>
<h4>Poin bahasan</h4>
<p>• Jumlah operator pada aksi Lie; • hasil kali operator pada aksi grup; • linearitas terhadap unsur aljabar Lie.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk aljabar Lie, aksi pada V⊗W ialah ρ(x)⊗I + I⊗σ(x). Untuk unsur grup g, aksi tensor ialah ρ(g)⊗σ(g). Rumus grup memakai operator yang ditentukan g, sedangkan rumus Lie linear terhadap x. Karena itu, ρ(x)⊗σ(x) umumnya bukan aksi Lie.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih x dan vektor pada tiap faktor. Langkah 2: Hitung jumlah ρ(x)v⊗w + v⊗σ(x)w. Langkah 3: Bandingkan dengan penerapan hasil kali operator untuk melihat perbedaan kedua rumus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil h = diag(1,−1) pada Q² dan tensor e<sub>1</sub>⊗e<sub>1</sub>. Langkah 1: Faktor pertama pada aksi Lie memberi e<sub>1</sub>⊗e<sub>1</sub>. Langkah 2: Faktor kedua juga memberi e<sub>1</sub>⊗e<sub>1</sub>. Langkah 3: Jumlahnya 2(e<sub>1</sub>⊗e<sub>1</sub>). Sebagai pembanding, h⊗h memberi 1(e<sub>1</sub>⊗e<sub>1</sub>), bukan aksi Lie diagonal. Latihan: Hitung aksi Lie diagonal h pada e<sub>1</sub>⊗e<sub>2</sub>. (Kunci: 1(e<sub>1</sub>⊗e<sub>2</sub>) − 1(e<sub>1</sub>⊗e<sub>2</sub>) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membandingkan rumus aksi, bukan membangun teori grup Lie atau menurunkan aksi grup melalui diferensiasi. Aksi tensor grup hanya menjadi pembanding.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan definisi representasi grup. Pemakai: tidak ada; subbab ini menutup bab. Saat membentuk aksi tensor aljabar Lie, pertahankan jumlah operator.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §6.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Model Polinomial sl(2, ℂ)</h2></summary>
<p><strong>Catatan:</strong> Turunan formal menghasilkan representasi tak tereduksi yang dapat dibuktikan langsung. Misalkan ℂ medan kompleks dan P<sub>m</sub> ruang polinomial homogen berderajat m dalam x dan y, dengan m bilangan bulat tak negatif. Tetapkan e = x∂<sub>y</sub>, f = y∂<sub>x</sub>, dan h = x∂<sub>x</sub> − y∂<sub>y</sub>. Bab ini membahas turunan formal, bukan integrasi ke grup Lie atau klasifikasi semua representasi tak tereduksi.</p>

<details>
<summary><h3>A. Turunan formal pada polinomial</h3></summary>
<p><strong>Catatan:</strong> Turunkan monomial dengan cermat agar koefisien tidak terlewat. Untuk f = y∂<sub>x</sub>, koefisien xy² pada f(x²y) adalah 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan koefisien xy² pada f(x²y), dengan f = y∂<sub>x</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan turunan formal ∂<sub>x</sub>(x<sup>a</sup>y<sup>b</sup>) = a x<sup>a−1</sup>y<sup>b</sup>. • Membuktikan kaidah Leibniz pada monomial. • Memperluas operator secara linear ke polinomial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada P<sub>m</sub>, ∂<sub>x</sub>(x<sup>a</sup>y<sup>b</sup>) = a x<sup>a−1</sup>y<sup>b</sup> dan ∂<sub>y</sub>(x<sup>a</sup>y<sup>b</sup>) = b x<sup>a</sup>y<sup>b−1</sup>. Jika pangkat variabel yang diturunkan nol, hasilnya nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung ∂<sub>y</sub>(x<sup>a</sup>y<sup>b</sup>) = b x<sup>a</sup>y<sup>b−1</sup>. Langkah 2: Kalikan dengan x untuk memperoleh e(x<sup>a</sup>y<sup>b</sup>) = b x<sup>a+1</sup>y<sup>b−1</sup>; kalikan ∂<sub>x</sub> dengan y untuk memperoleh f(x<sup>a</sup>y<sup>b</sup>) = a x<sup>a−1</sup>y<sup>b+1</sup>. Langkah 3: Periksa pangkat dan koefisien, lalu gunakan linearitas pada jumlah monomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: f(x²y) = y∂<sub>x</sub>(x²y) = y(2xy) = 2xy². Jadi, koefisien xy² adalah 2 dan derajat total tetap 3. Untuk u = x dan v = y², f(uv) = f(xy²) = y³, sedangkan f(u)v + uf(v) = y·y² + x·0 = y³, sesuai kaidah Leibniz. Latihan: Hitung e(x²y) dan periksa derajat totalnya. (Kunci: e(x²y) = x³; derajatnya tetap 3.)</p>
<h4>Batas Cakupan</h4>
<p>Koefisien berada di ℂ dan eksponen bilangan bulat tak negatif. Perhitungan bersifat aljabar formal, tanpa limit analitik.</p>
<h4>Keterkaitan</h4>
<p>Alat: Tidak ada, karena subbab ini merupakan pembuka. Pemakai: Subbab B, C, dan D. Rumus turunan dan linearitas digunakan untuk menghitung bobot serta aksi e dan f pada basis monomial.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §7.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>B. Basis dan bobot</h3></summary>
<p><strong>Catatan:</strong> Pada P<sub>3</sub>, v<sub>i</sub> = x<sup>3−i</sup>y<sup>i</sup>; bobot h pada v<sub>2</sub> adalah 3 − 2 × 2 = −1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan bobot h pada v<sub>2</sub> di P<sub>3</sub> dan menyusun semua bobot basisnya.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan v<sub>i</sub> = x<sup>m−i</sup>y<sup>i</sup> untuk 0 ≤ i ≤ m. • Membuktikan h(v<sub>i</sub>) = (m − 2i)v<sub>i</sub>. • Membedakan bobot basis monomial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Basis P<sub>m</sub> ialah v<sub>i</sub> = x<sup>m−i</sup>y<sup>i</sup>, untuk i = 0, 1, …, m. Operator h = x∂<sub>x</sub> − y∂<sub>y</sub> mengalikan v<sub>i</sub> dengan m − 2i; skalar ini disebut bobot v<sub>i</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan x∂<sub>x</sub> pada v<sub>i</sub> untuk memperoleh (m − i)v<sub>i</sub>. Langkah 2: Terapkan y∂<sub>y</sub> untuk memperoleh iv<sub>i</sub>, lalu kurangkan hasilnya. Langkah 3: Catat h(v<sub>i</sub>) = (m − 2i)v<sub>i</sub> dan masukkan m serta i yang diminta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di P<sub>3</sub>, basisnya v<sub>0</sub> = x³, v<sub>1</sub> = x²y, v<sub>2</sub> = xy², dan v<sub>3</sub> = y³. Untuk i = 0, 1, 2, 3, rumus m − 2i menghasilkan bobot 3, 1, −1, −3. Jadi, h(v<sub>2</sub>) = (3 − 4)v<sub>2</sub> = −v<sub>2</sub>, sehingga bobotnya −1. Latihan: Tentukan bobot v<sub>1</sub> di P<sub>4</sub>. (Kunci: 4 − 2 × 1 = 2.)</p>
<h4>Batas Cakupan</h4>
<p>Medan koefisien ℂ dan m bilangan bulat tak negatif. Bobot merupakan nilai eigen h pada basis monomial.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A untuk turunan formal. Pemakai: Subbab C, D, dan E. Bobot menjelaskan aksi h; aksi e dan f berikutnya mengubah indeks basis dengan koefisien hasil turunan.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §7.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>C. Operator penaik dan penurun</h3></summary>
<p><strong>Catatan:</strong> Turunkan monomial sebelum mengubah indeks. Di P<sub>3</sub>, e(v<sub>2</sub>) = 2v<sub>1</sub> dan f(v<sub>1</sub>) = 2v<sub>2</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koefisien aksi e dan f pada basis P<sub>m</sub>, termasuk koefisien v<sub>1</sub> pada e(v<sub>2</sub>) di P<sub>3</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Membuktikan e(v<sub>i</sub>) = i v<sub>i−1</sub>. • Membuktikan f(v<sub>i</sub>) = (m − i)v<sub>i+1</sub>. • Menetapkan hasil nol pada ujung rantai basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator e = x∂<sub>y</sub> memetakan v<sub>i</sub> ke kelipatan v<sub>i−1</sub> dan menaikkan bobot. Operator f = y∂<sub>x</sub> memetakan v<sub>i</sub> ke kelipatan v<sub>i+1</sub> dan menurunkan bobot. Hasil di luar rentang 0 ≤ i ≤ m ditetapkan nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis v<sub>i</sub> = x<sup>m−i</sup>y<sup>i</sup> dan hitung ∂<sub>y</sub>(v<sub>i</sub>) = i x<sup>m−i</sup>y<sup>i−1</sup>. Langkah 2: Kalikan dengan x, sehingga e(v<sub>i</sub>) = i v<sub>i−1</sub>; hitung pula ∂<sub>x</sub>(v<sub>i</sub>) = (m − i)x<sup>m−i−1</sup>y<sup>i</sup>. Langkah 3: Kalikan turunan terakhir dengan y untuk memperoleh f(v<sub>i</sub>) = (m − i)v<sub>i+1</sub>, lalu periksa indeks ujung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di P<sub>3</sub>, v<sub>2</sub> = xy² dan v<sub>1</sub> = x²y. Karena ∂<sub>y</sub>(xy²) = 2xy, diperoleh e(v<sub>2</sub>) = 2x²y = 2v<sub>1</sub>; koefisien v<sub>1</sub> adalah 2. Sebagai pemeriksaan, ∂<sub>x</sub>(x²y) = 2xy, sehingga f(v<sub>1</sub>) = 2xy² = 2v<sub>2</sub>. Pada ujung, e(v<sub>0</sub>) = 0 dan f(v<sub>3</sub>) = 0. Latihan: Hitung f(v<sub>2</sub>) di P<sub>3</sub>. (Kunci: f(xy²) = y³ = v<sub>3</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>Indeks memenuhi 0 ≤ i ≤ m dan koefisien berada di ℂ. Koefisien pada bagian dalam rantai merupakan bilangan bulat positif.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A dan B. Pemakai: Subbab D dan E. Rumus aksi e dan f melengkapi rumus bobot dan menunjukkan bahwa aksi berulang dapat menjangkau vektor di dalam rantai.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §7.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>D. Relasi operator polinomial</h3></summary>
<p><strong>Catatan:</strong> Komutator ialah [A, B] = AB − BA. Pada P<sub>1</sub>, [h, e] = 2e, sehingga koefisien e adalah 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa relasi komutator e, f, dan h pada P<sub>m</sub> serta melalui contoh matriks P<sub>1</sub>.</p>
<h4>Poin bahasan</h4>
<p>• Menggunakan tiga rumus aksi pada basis v<sub>i</sub>. • Membuktikan [h, e] = 2e, [h, f] = −2f, dan [e, f] = h. • Memeriksa ketertutupan P<sub>m</sub> terhadap ketiga operator.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komutator A dan B ialah [A, B] = AB − BA. Matriks operator ditulis menurut urutan basis v<sub>0</sub>, …, v<sub>m</sub>. Relasi komutator menyatakan bahwa e, f, dan h memberikan aksi aljabar Lie sl(2, ℂ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan [h, e] pada v<sub>i</sub> menggunakan bobot m − 2i dan e(v<sub>i</sub>) = i v<sub>i−1</sub>. Langkah 2: Terapkan [h, f</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di P<sub>1</sub>, gunakan v<sub>0</sub> = x dan v<sub>1</sub> = y. Matriksnya E = [[0, 1], [0, 0]], F = [[0, 0], [1, 0]], dan H = diag(1, −1). Langkah pertama, EF = [[1, 0], [0, 0]] dan FE = [[0, 0], [0, 1]]. Langkah kedua, EF − FE = diag(1, −1) = H, sehingga [e, f] = h. Langkah ketiga, HE − EH = 2E dan HF − FH = −2F; ketiga relasi terpenuhi. Latihan: Tentukan [h, e] pada v<sub>1</sub> di P<sub>1</sub>. (Kunci: [h, e](v<sub>1</sub>) = 2e(v<sub>1</sub>) = 2v<sub>0</sub>.)</p>
<h4>Batas Cakupan</h4>
<p>P<sub>m</sub> berdimensi m + 1 atas ℂ. Perkalian matriks mengikuti urutan basis tetap; komutator juga dapat diperiksa langsung pada basis.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab A, B, dan C. Pemakai: Subbab E. Relasi komutator memastikan operator turunan memberikan representasi sl(2, ℂ), yang selanjutnya diuji ketaktereduksiannya.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §7.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<details>
<summary><h3>E. Ketaktereduksian P<sub>m</sub></h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan ketaktereduksian, ambil vektor bukan nol dalam subruang invariant, pisahkan komponen bobotnya, lalu gunakan e dan f. Contoh hitung: jika H(v<sub>0</sub>) = 2v<sub>0</sub>, maka H(H + 2I)v<sub>0</sub> ÷ 8 = v<sub>0</sub>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bahwa P<sub>m</sub> tidak memiliki subruang invariant sejati tak nol di bawah aksi e, f, dan h.</p>
<h4>Poin bahasan</h4>
<p>• Memilih komponen bobot dalam subruang invariant. • Memisahkan bobot berbeda dengan polinomial operator. • Menghasilkan semua vektor basis melalui e dan f dengan koefisien tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang W ⊆ P<sub>m</sub> invariant jika e(W), f(W), dan h(W) termuat dalam W. Representasi tak tereduksi hanya memiliki subruang invariant {0} dan P<sub>m</sub>. Di atas ℂ, polinomial dalam h dapat memilih komponen berbobot tertentu karena bobot-bobotnya berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil subruang invariant W tak nol dan w ∈ W, w ≠ 0; uraikan w dalam basis berbobot v<sub>0</sub>, …, v<sub>m</sub>. Langkah 2: Karena m − 2i berbeda untuk setiap indeks i, gunakan polinomial dalam h untuk mengambil komponen bukan nol; suatu v<sub>i</sub> pun berada di W. Langkah 3: Terapkan e berulang untuk memperoleh kelipatan bukan nol v<sub>0</sub>, lalu f berulang untuk memperoleh semua v<sub>j</sub>. Maka W = P<sub>m</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di P<sub>2</sub>, v<sub>0</sub> = x², v<sub>1</sub> = xy, v<sub>2</sub> = y² memiliki bobot 2, 0, −2. Untuk memisahkan v<sub>0</sub> dari w = v<sub>0</sub> + v<sub>1</sub> + v<sub>2</sub>, gunakan q(H) = H(H + 2I) ÷ 8. Langkah pertama, H bernilai 2, 0, dan −2 pada ketiga basis tersebut. Langkah kedua, q(2) = 2(2 + 2) ÷ 8 = 1, sedangkan q(0) = 0 dan q(−2) = 0. Langkah ketiga, q(H)w = v<sub>0</sub>; kemudian f(v<sub>0</sub>) = 2v<sub>1</sub> dan f(v<sub>1</sub>) = v<sub>2</sub>, sehingga semua basis diperoleh. Latihan: Hitung q(H)v<sub>2</sub> pada P<sub>2</sub> dengan q(H) = H(H + 2I) ÷ 8. (Kunci: q(−2)v<sub>2</sub> = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku atas ℂ untuk m bilangan bulat tak negatif. Pemisahan memakai bobot berbeda, sedangkan pembangkitan memakai koefisien tak nol pada bagian dalam rantai.</p>
<h4>Keterkaitan</h4>
<p>Alat: Subbab B untuk bobot, C untuk aksi penaik dan penurun, serta D untuk relasi aljabar Lie. Hasil ini memberikan contoh representasi tak tereduksi sl(2, ℂ): satu vektor basis dalam subruang invariant menghasilkan seluruh basis melalui aksi operator.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §7.1; Erdmann &amp; Wildon (2006) Bab 6.</p>
</details>

<p><strong>Sumber:</strong> James E. Humphreys, <em>Introduction to Lie Algebras and Representation Theory</em> (Springer GTM 9, 1972), §2.2 dan §7.1; Karin Erdmann dan Mark J. Wildon, <em>Introduction to Lie Algebras</em> (Springer, 2006), Bab 2 dan Bab 6.</p>
</details>
<details>
<summary><h2>Bab 18: Perluasan sentral elementer</h2></summary>
<p><strong>Catatan:</strong> Syarat siklus diperoleh dari identitas Jacobi, bukan diasumsikan dari teori kohomologi umum. Sepanjang bab ini, ψ:L×L→k berganti-tanda dan L<sub>ψ</sub>=L⊕kz, dengan [(x,a),(y,b)]=([x,y],ψ(x,y)). Unsur z=(0,1) sentral. Ruang dasar k adalah ℚ atau ℂ. Bab ini tidak membangun H² atau mengklasifikasikan semua perluasan Lie.</p>

<details>
<summary><h3>A. Syarat Jacobi untuk perluasan sentral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh dan memeriksa syarat Jacobi untuk komponen sentral.</p>
<h4>Poin bahasan</h4>
<p>Menjumlahkan komponen sentral secara siklis, memakai sifat berganti-tanda ψ, dan memeriksa komponen di L.</p>
<h4>Definisi &amp; notasi</h4>
<p>Perluasan sentral menambahkan ruang satu dimensi kz yang komutatif dengan semua unsur. Braket ditentukan oleh braket L dan fungsi ψ. Fungsi berganti-tanda memenuhi ψ(x,x)=0 dan ψ(x,y)=−ψ(y,x). Agar L<sub>ψ</sub> menjadi aljabar Lie, kedua komponen Jacobi harus bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis Jacobi untuk (x,0), (y,0), dan (z,0). Komponen di L ialah [[x,y],z]+[[y,z],x]+[[z,x],y].<br>Langkah 2: Komponen sentralnya ialah ψ([x,y],z)+ψ([y,z],x)+ψ([z,x],y).<br>Langkah 3: Pastikan kedua komponen bernilai nol untuk semua x,y,z. Syarat sentral wajib dipenuhi ψ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil L=ℚ³ berbasis u,v,w dengan braket nol, dan tetapkan ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0. Untuk u,v,w, suku sentral Jacobi ialah ψ([u,v],w)+ψ([v,w],u)+ψ([w,u],v)=ψ(0,w)+ψ(0,u)+ψ(0,v)=0+0+0=0. Komponen di L juga 0+0+0=0. Karena identitas trilinear, pemeriksaan pada basis cukup. Latihan: hitung suku sentral Jacobi untuk u,v,w jika ψ(u,v)=2 dan dua nilai pasangan lain nol. (Kunci: 0, sebab semua braket di L nol.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan mengandaikan L memenuhi Jacobi dan ψ berganti-tanda. Contoh tidak membahas klasifikasi ψ atau kohomologi.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi aljabar Lie dan identitas Jacobi. Pemakai: subbab B sampai E. ψ menentukan komponen sentral, tetapi syarat Jacobi tetap harus diperiksa.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §2.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>B. Perluasan sentral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa kernel sentral dan menghitung dimensi perluasan Heisenberg.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa bahwa z komutatif dengan semua unsur, menentukan proyeksi ke L, dan menghitung dimensi kernel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p:L<sub>ψ</sub>→L, p(x,a)=x, kernel dijana z=(0,1). Karena [z,(x,a)]=(0,0), kernel sentral. Perluasan sentral berarti p surjektif dan kernelnya terkandung dalam pusat L<sub>ψ</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: p(x,a)=x menunjukkan p surjektif, dan ker p={(0,a):a∈k}=kz.<br>Langkah 2: Rumus braket memberi [z,(x,a)]=(0,ψ(0,x))=(0,0).<br>Langkah 3: Gunakan dim L<sub>ψ</sub>=dim L+dim ker p dan pastikan kernel yang dihitung sentral.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan H berbasis x,y,z dengan [x,y]=z dan [x,z]=[y,z]=0. Proyeksi p:H→ℚ² mengirim x ke (1,0), y ke (0,1), dan z ke (0,0). Proyeksi surjektif, kernelnya ℚz berdimensi 1, sehingga dim H=dim ℚ²+dim ℚz=2+1=3. Unsur z sentral karena kedua braket yang melibatkannya nol. Latihan: jika ruang hasil berdimensi 3 dan kernel sentral berdimensi 1, hitung dimensi perluasan. (Kunci: 3+1=4.)</p>
<h4>Batas Cakupan</h4>
<p>Dimensi dihitung untuk ruang berdimensi hingga. Pusat H dapat lebih besar daripada kernel p.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan rumus dimensi kernel. Pemakai: subbab C membangun contoh Heisenberg. Perluasan sentral memerlukan proyeksi surjektif dan kernel sentral.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §2.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>C. Aljabar Heisenberg dari perluasan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun aljabar Heisenberg tiga dimensi dari fungsi berganti-tanda pada ruang abelian.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan L=k² abelian, menghitung ψ, mengangkat basis, dan memperoleh satu braket tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada L=k², tetapkan ψ((a,b),(c,d))=ad−bc. Pertukaran pasangan mengubah tandanya. Karena braket L nol, braket L<sub>ψ</sub>=L⊕kz ditentukan oleh ψ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil e₁=(1,0), e₂=(0,1). Maka ψ(e₁,e₂)=1·1−0·0=1.<br>Langkah 2: Angkat menjadi x=(e₁,0), y=(e₂,0). Maka [x,y]=(0,1)=z.<br>Langkah 3: [x,z]=[y,z]=0 karena ψ dengan masukan 0 bernilai nol. Setiap braket dalam Jacobi merupakan kelipatan z, yang sentral, sehingga jumlahnya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk v=(2,3), w=(1,4), ψ(v,w)=2·4−3·1=8−3=5, sehingga braket unsur angkatnya 5z. Pada basis, ψ(e₁,e₂)=1 memberi [x,y]=z, sedangkan [x,z]=[y,z]=0. Ruang ini berdimensi 3 dan tidak abelian. Latihan: hitung ψ((1,2),(3,5)) dan braket angkatannya. (Kunci: 1·5−2·3=−1, sehingga braketnya −z.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai ruang dasar abelian berdimensi dua, bukan bentuk umum Heisenberg atau klasifikasi perluasan ruang abelian.</p>
<h4>Keterkaitan</h4>
<p>Alat: syarat Jacobi pada subbab A dan proyeksi berkernel sentral pada subbab B. Pemakai: subbab D membahas perubahan pengangkatan. Perluasan ruang vektor dapat menghasilkan aljabar Lie tak abelian.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §2.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>D. Perubahan pemisahan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung perubahan komponen sentral akibat perubahan pemisahan oleh pemetaan linear.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan λ:L→k, membandingkan braket, dan menafsirkan hasil pada dasar abelian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan linear memilih wakil bagi setiap unsur L. Ubah pemisahan dengan T(x,a)=(x,a+λ(x)). Dengan konvensi tanda ini, T mempertahankan braket tepat ketika ψ′(x,y)−ψ(x,y)=λ([x,y]).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: T([ (x,0),(y,0) ]<sub>ψ</sub>)=([x,y],ψ(x,y)+λ([x,y])).<br>Langkah 2: [T(x,0),T(y,0)]<sub>ψ′</sub>=([x,y],ψ′(x,y)), karena λ(x)z dan λ(y)z sentral.<br>Langkah 3: Samakan hasilnya. Syaratnya ψ′(x,y)−ψ(x,y)=λ([x,y]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil L=ℚ² abelian, x=(1,0), y=(0,1), dan λ(a,b)=2a−b. Karena [x,y]=0, λ([x,y])=λ(0,0)=0, sehingga ψ′(x,y)=ψ(x,y). Jika ψ(x,y)=3, maka ψ′(x,y)=3. Pada dasar abelian, perubahan pemisahan tidak menghilangkan komponen sentral tak nol. Latihan: untuk dasar abelian dan ψ(x,y)=−2, hitung ψ′(x,y). (Kunci: tetap −2, karena λ([x,y])=λ(0)=0.)</p>
<h4>Batas Cakupan</h4>
<p>T hanya mempertahankan unsur dasar dan mengubah koordinat sentral. Pada dasar tak abelian, hitung λ([x,y]) sebelum menyimpulkan.</p>
<h4>Keterkaitan</h4>
<p>Alat: rumus braket subbab A dan contoh C. Pemakai: subbab E membedakan pemisahan linear dan pemisahan yang mempertahankan braket. Periksa tanda berdasarkan definisi T.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §2.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>

<details>
<summary><h3>E. Perluasan terbelah yang sepele</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali perluasan dengan ψ=0 dan membedakan pemisahan linear dari pemisahan aljabar Lie.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan ψ=0, memeriksa hasil kali langsung, menghitung dimensi, dan membandingkannya dengan perluasan Heisenberg.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika ψ=0, [(x,a),(y,b)]=([x,y],0). Ruang ini adalah jumlah langsung L dan aljabar abelian kz. Pemetaan s(x)=(x,0) mempertahankan braket; pemisahan linear lain belum tentu demikian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan ψ=0, sehingga komponen sentral braket nol.<br>Langkah 2: s([x,y])=([x,y],0)=[s(x),s(y]), jadi s mempertahankan braket.<br>Langkah 3: Jumlahkan dimensi kedua komponen dan bandingkan dengan perluasan yang ψ-nya tak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil L=ℚ² abelian dan ψ=0. Maka dimensi L⊕ℚz ialah 2+1=3. Untuk x=(1,0), y=(0,1), [s(x),s(y)]=(0,0)=s([x,y]), sehingga s mempertahankan braket. Sebaliknya, pada contoh Heisenberg subbab C, [x,y]=z≠0, sedangkan [e₁,e₂]=0 di ℚ². Karena itu, tidak ada pemisahan yang mempertahankan braket jika e₁ dan e₂ diangkat ke unsur yang braketnya z. Latihan: jika L berdimensi 4 dan pusat tambahan berdimensi 1 dengan ψ=0, hitung dimensi perluasan. (Kunci: 4+1=5.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk ψ=0 dalam bentuk perluasan bab ini. Kriteria umum keterbelahan dan klasifikasi perluasan tak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Alat: braket pada subbab A, proyeksi pada B, dan contoh Heisenberg pada C. Subbab D membahas perubahan pemisahan. Pemisahan ruang vektor belum tentu mempertahankan braket.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1.4, §2.1; Erdmann &amp; Wildon (2006) Bab 3.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Berkas ringkasan Lie dan peta pemilik hasil</h2></summary>
<p><strong>Catatan:</strong> Sertifikat bab ini menyatakan kurung Lie, identitas Jacobi, peta, dan batas medan. Medan yang digunakan ialah ℚ atau ℂ. Konstanta struktur, ideal, dan representasi dinyatakan secara eksplisit. Bab ini tidak membahas teorema Engel, teorema Lie, teorema Poincaré–Birkhoff–Witt, klasifikasi melalui bentuk Killing, atau lipatan Lie.</p>
<details>
<summary><h3>A. Berkas ringkasan berdimensi tiga</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan dibatasi pada data dan hipotesis berikut. Aljabar Heisenberg H berbasis x, y, z dengan [x,y] = z dan z sentral. Karena hanya z yang komutatif dengan seluruh H, pusat Z(H) = ℚz berdimensi 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan dimensi Z(H) dari kurung dan basis, serta memahami bahwa hasil ini bukan klasifikasi semua aljabar Lie.</p>
<h4>Poin bahasan</h4>
<p>Periksa tabel kurung Heisenberg dan identitas Jacobi, lalu tentukan pusat dan kuosien H/Z(H).</p>
<h4>Definisi &amp; notasi</h4>
<p>Berkas ringkasan Lie menghimpun kurung, peta, dan hipotesis suatu contoh tanpa memperluas kesimpulan ke medan lain. Untuk H, [x,y] = z dan [x,z] = [y,z] = 0. Kurung berganti-tanda, sehingga [y,x] = −z dan kurung setiap vektor basis dengan dirinya sendiri nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tabel kurung basis hanya memiliki [x,y] = z, selain perubahan tanda. Langkah 2: Untuk v = ax + by + cz, diperoleh [v,x] = −bz dan [v,y] = az. Langkah 3: Agar v berada di pusat, a = b = 0; jadi Z(H) = ℚz dan dimensinya 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Jika v = 2x + 3y + 5z, maka [v,x] = −3z dan [v,y] = 2z, sehingga v bukan anggota pusat. Untuk v = 5z, kedua kurung itu dan [5z,z] nol. Maka semua vektor pusat adalah kelipatan z dan dimensi Z(H) = 1. Identitas Jacobi berlaku karena setiap kurung merupakan kelipatan z yang sentral, sehingga semua sukunya nol. Latihan: Apakah 4x − 2y + 7z berada di pusat? (Kunci: Tidak; kurungnya dengan x ialah 2z dan dengan y ialah 4z.)</p>
<h4>Batas Cakupan</h4>
<p>Medan ialah ℚ atau ℂ dan ruang berdimensi hingga. Kurung harus berganti-tanda dan memenuhi Jacobi; anti-simetris saja tidak cukup. H bukan klasifikasi semua aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya definisi aljabar Lie dan kurung matriks. Subbab berikut membedakan deret turunan dari deret pusat bawah melalui H dan aljabar Borel berdimensi dua. Kesimpulan tentang pusat tidak berlaku pada struktur lain tanpa bukti.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1–§4, §6–§7; Erdmann &amp; Wildon (2006) Bab 1–6.</p>
</details>
<details>
<summary><h3>B. Berkas ringkasan dua deret</h3></summary>
<p><strong>Catatan:</strong> Pada aljabar Borel berdimensi dua B, dengan basis h, e dan [h,e] = e, berlaku B′ = ℚe dan B″ = 0. Panjang deret turunannya 2, yakni B, B′, lalu 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung dan membandingkan deret turunan serta deret pusat bawah, lalu membedakan keterpecahan dari nilpotensi pada contoh ini.</p>
<h4>Poin bahasan</h4>
<p>Bandingkan B dan H, hitung kedua deret, dan jelaskan mengapa keterpecahan tidak selalu berarti nilpotensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Deret turunan: L⁽⁰⁾ = L dan L⁽ⁱ⁺¹⁾ = [L⁽ⁱ⁾, L⁽ⁱ⁾]. Deret pusat bawah: γ₁(L) = L dan γᵢ₊₁(L) = [L, γᵢ(L)]. Aljabar terpecahkan jika deret turunannya mencapai nol, dan nilpoten jika deret pusat bawahnya mencapai nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk B, B′ = [B,B] = ℚe. Langkah 2: B″ = [ℚe,ℚe] = 0; deret turunannya berakhir setelah dua perubahan. Langkah 3: γ₂(B) = ℚe dan γ₃(B) = [B,ℚe] = ℚe, sehingga deret pusat bawah tidak mencapai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dimensi deret turunan B ialah 2, 1, 0, sedangkan dimensi deret pusat bawahnya 2, 1, 1, … karena [h,e] = e. Jadi B terpecahkan, tetapi tidak nilpoten. Untuk H pada subbab A, kedua deret berdimensi 3, 1, 0 karena [H,H] = ℚz dan [H,ℚz] = 0. Kedua deret memberi informasi berbeda. Latihan: Tentukan dimensi B′ dan B″, lalu simpulkan apakah B nilpoten. (Kunci: Dimensinya 1 dan 0; B tidak nilpoten karena γᵢ(B) = ℚe untuk setiap i ≥ 2.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan hanya berlaku untuk kurung B dan H yang dinyatakan. Kriteria umum keterpecahan atau nilpotensi tidak dibahas; contoh berdimensi dua bukan pembuktian bagi aljabar lain.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan H sebagai pembanding. Sebelum membahas representasi, catat terpisah sifat aljabar yang mendasari aksi dan dimensi ruang yang dikenai aksi.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1–§4, §6–§7; Erdmann &amp; Wildon (2006) Bab 1–6.</p>
</details>
<details>
<summary><h3>C. Berkas ringkasan representasi polinomial</h3></summary>
<p><strong>Catatan:</strong> Untuk aksi sl(2,ℂ) pada polinomial homogen berderajat dua, gunakan P₂ = rentang{x², xy, y²}, berdimensi 3. Ketakteruraian yang disebut di sini hanya merujuk pada aksi berikut di atas ℂ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan dimensi P₂ dengan menghitung monomial basis dan memeriksa relasi operator pada contoh.</p>
<h4>Poin bahasan</h4>
<p>Tuliskan aksi e, f, h pada derajat dua, periksa relasinya, hitung dimensi, dan kenali peran bobot.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil e = x∂/∂y, f = y∂/∂x, dan h = x∂/∂x − y∂/∂y. Operator bekerja pada polinomial. Basis P₂ ialah x², xy, y². Relasinya [h,e] = 2e, [h,f] = −2f, dan [e,f] = h.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan e, f, h pada setiap vektor basis dengan aturan turunan polinomial. Langkah 2: Periksa relasi, misalnya [h,e](x²) = 0 = 2e(x²), lalu periksa pada xy dan y² serta dua relasi lainnya. Langkah 3: Ketiga vektor basis bebas linear, jadi dimensi P₂ = 1 + 1 + 1 = 3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: e(x²) = 0, e(xy) = x², e(y²) = 2xy; f(x²) = 2xy, f(xy) = y², f(y²) = 0; h(x²) = 2x², h(xy) = 0, h(y²) = −2y². Matriks e pada basis tersebut memiliki kolom (0,0,0), (1,0,0), (0,2,0), sehingga e³ = 0. Karena x², xy, y² bebas linear dan merentang P₂, dimensinya tepat 3. Latihan: Hitung e(3xy + 2y²). (Kunci: 3x² + 4xy.)</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada polinomial homogen berderajat dua, aksi yang ditetapkan, dan medan ℂ. Ini tidak menyatakan bahwa setiap representasi tiga dimensi serupa atau hasilnya berlaku pada setiap medan.</p>
<h4>Keterkaitan</h4>
<p>Representasi merupakan homomorfisme aljabar Lie ke aljabar operator linear. Subbab D beralih ke derivasi aljabar Heisenberg; bedakan kedua jenis peta berdasarkan domain dan syaratnya.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1–§4, §6–§7; Erdmann &amp; Wildon (2006) Bab 1–6.</p>
</details>
<details>
<summary><h3>D. Berkas ringkasan derivasi luar</h3></summary>
<p><strong>Catatan:</strong> Pada H dengan [x,y] = z, tetapkan D(x) = x, D(y) = y, dan D(z) = 2z. Peta ini merupakan derivasi: koefisien z pada D([x,y]) ialah 2, sesuai aturan Leibniz.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa aturan derivasi pada [x,y] dan menunjukkan bahwa D bukan derivasi dalam.</p>
<h4>Poin bahasan</h4>
<p>Tetapkan D pada basis H, periksa aturan Leibniz, lalu bandingkan derivasi dengan derivasi dalam melalui tindakan pada pusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta linear D merupakan derivasi jika D([u,v]) = [D(u),v] + [u,D(v)] untuk semua u, v. Derivasi dalam ialah ad(a)(u) = [a,u] untuk suatu a dalam H. Karena z sentral, setiap derivasi dalam bernilai nol pada z.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk x,y, D([x,y]) = D(z) = 2z. Langkah 2: [D(x),y] + [x,D(y)] = [x,y] + [x,y] = 2z. Langkah 3: Untuk pasangan basis lain, kurung yang melibatkan z bernilai nol pada kedua ruas. Dengan linearitas, aturan berlaku untuk semua pasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada x,y kedua ruas Leibniz bernilai 2z. Pada x,z, ruas kiri D([x,z]) = 0 dan ruas kanan [x,z] + [x,2z] = 0; hasil untuk y,z juga nol. Maka D derivasi. Namun D(z) = 2z ≠ 0, sedangkan ad(a)(z) = [a,z] = 0; jadi D bukan derivasi dalam. Latihan: Jika E(x) = x, E(y) = 0, E(z) = z, apakah E derivasi? (Kunci: Ya. Untuk [x,y], kedua ruas bernilai z; pasangan basis lain memenuhi aturan karena kurung dengan z dan kurung vektor dengan dirinya sendiri nol. Karena E(z) ≠ 0, E bukan derivasi dalam.)</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan menggunakan H dengan basis dan kurung yang tercantum di atas ℚ atau ℂ. Kesimpulan tentang derivasi dalam bergantung pada sentralitas z, bukan klaim tentang semua derivasi aljabar Lie.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan definisi derivasi dan ideal pusat. Koefisien 2 pada D(z) berasal dari aturan yang ditetapkan. Bedakan pemeriksaan Leibniz dari pemeriksaan apakah derivasi berbentuk ad(a).</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1–§4, §6–§7; Erdmann &amp; Wildon (2006) Bab 1–6.</p>
</details>
<details>
<summary><h3>E. Peta pemilik hasil Lie</h3></summary>
<p><strong>Catatan:</strong> Peta ini membatasi pemakaian contoh, bukan menggolongkan semua hasil teori Lie. Untuk aljabar Lie satu dimensi berbasis t dengan kurung nol, ρ(t) = diag(1,0) pada ℚ² berjejak 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa syarat representasi aljabar Lie satu dimensi dan menghitung jejak operator yang diberikan.</p>
<h4>Poin bahasan</h4>
<p>Periksa peta dengan aljabar linear, bedakan modul aljabar Lie dari representasi grup, dan batasi pembahasan turunan pada data yang tersedia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Representasi aljabar Lie ialah homomorfisme ρ dari L ke operator linear dengan ρ([u,v]) = [ρ(u),ρ(v)]. Untuk aljabar satu dimensi ℚt dengan [t,t] = 0, setiap operator ρ(t) memenuhi syarat karena [ρ(t),ρ(t)] = 0. Jejak matriks ialah jumlah entri diagonalnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena kurung sumber nol, periksa syarat homomorfisme pada pasangan basis t,t. Langkah 2: [ρ(t),ρ(t)] = 0 = ρ([t,t]). Langkah 3: Untuk ρ(t) = diag(1,0), tr(ρ(t)) = 1 + 0 = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil A = ρ(t) = ((1,0),(0,0)). Kedua hasil perkalian AA dalam urutan sama, sehingga [A,A] = AA − AA = 0. Karena [t,t] = 0, syarat representasi terpenuhi. Jejak A = 1 + 0 = 1 dan determinannya 1 × 0 = 0. Ini representasi aljabar Lie; tanpa data tambahan, tidak dapat disimpulkan adanya representasi grup. Latihan: Untuk ρ(t) = diag(2,3), hitung jejak dan periksa syarat representasi. (Kunci: Jejak 5; syarat terpenuhi karena [ρ(t),ρ(t)] = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh terbatas pada aljabar Lie satu dimensi berkuruang nol dan operator pada ℚ². Representasi grup, lipatan, dan pengintegrasian representasi tidak dibahas karena memerlukan struktur serta hipotesis tambahan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D memberi contoh pusat, deret, modul, dan derivasi. Peta ini memastikan klaim terikat pada data yang diperiksa; tidak ada contoh yang dengan sendirinya mengklasifikasikan hasil umum.</p>
<p><strong>Sumber:</strong> Humphreys (1972) §1–§4, §6–§7; Erdmann &amp; Wildon (2006) Bab 1–6.</p>
</details>
</details>
