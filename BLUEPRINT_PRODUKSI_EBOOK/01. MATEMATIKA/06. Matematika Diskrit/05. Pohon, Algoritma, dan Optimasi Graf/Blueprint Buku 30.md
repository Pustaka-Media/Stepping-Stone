<h1>Graf Dua Sisi dan Kecocokan</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> graf dua sisi (bipartit), ciri bebas siklus ganjil dan uji dua warna, kecocokan (<em>matching</em>), kecocokan maksimum dan sempurna, jalur bergantian dan penambah, teorema Berge, König, Hall, dan Ore, pewarnaan sisi graf bipartit (teorema garis König), serta pemodelan penugasan tak berbobot termasuk kajian kasus penempatan siswa magang. Pewarnaan simpul umum (&chi;(G) &gt; 2) menjadi milik Buku 23, pohon serta pohon perentang menjadi milik Buku 24–26, BFS/DFS umum menjadi milik Buku 28, penugasan optimal berbobot (algoritma Hungarian) menjadi milik cabang Matematika Terapan, dan masalah aliran maksimum umum serta pasangan stabil (Gale–Shapley) diserahkan ke buku/cabang lanjutan.</p>

<p><strong>Sumber Utama:</strong> (1) Diestel, R. (2017), <em>Graph Theory</em> (5th ed.), Springer, Ch. 1.6, 2.1, dan 5.3 — https://diestel-graph-theory.com/Sample.pdf; (2) Rosen, K. H. (2012), <em>Discrete Mathematics and Its Applications</em> (7th ed.), McGraw-Hill, Ch. 10.2, 10.3, dan 10.8 — https://faculty.ksu.edu.sa/sites/default/files/mcgraw.hill_.discrete.mathematics.and_.its_.applications.7th.edition.jun_.2011_1.pdf; (3) Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed.), MIT Press, Ch. 20.2 dan 25.1 — https://www.youseficlass.ir/wp-content/uploads/2023/07/Introduction.to_.Algorithms.4th.Leiserson.Stein_.Rivest.Cormen.MIT_.Press_.9780262046305.EBooksWorld.ir_.pdf.</p>

<details>
<summary><h2>Bab 1: Gagasan Graf Dua Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun bahasa, sifat hitung, dan representasi graf bipartit, lalu menggunakannya untuk memodelkan relasi antara dua kategori.</p>
  <details>
  <summary><h3>A. Partisi V=A∪B</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan partisi simpul dan syarat sisi yang mendefinisikan graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan apakah partisi simpul membuktikan suatu graf bipartit. Mahasiswa dapat menjelaskan mengapa setiap sisi harus menghubungkan satu simpul di A dengan satu simpul di B.</p>
  <h4>Poin bahasan</h4><p>Partisi V=A∪B berarti A∩B=∅, dan graf bipartit tidak memiliki sisi di dalam A maupun di dalam B. Pada graf dengan sisi {a₁,b₁}, {a₂,b₁}, dan {a₂,b₂}, partisi A={a₁,a₂}, B={b₁,b₂} memenuhi syarat tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf G=(V,E) disebut bipartit jika V dapat dipartisi menjadi A dan B sehingga setiap sisi memiliki satu ujung di tiap bagian. Notasi G=(A∪B,E) menegaskan bahwa A dan B saling lepas dan seluruh simpul tercakup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji partisi yang diajukan, periksa setiap sisi uv dan pastikan tepat satu di antara u,v berada di A. Jika satu sisi memiliki kedua ujung di bagian yang sama, partisi itu gagal membuktikan kebipartitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan A={a,b}, B={x,y,z}, dan E={{a,x},{a,z},{b,y}} bipartit karena ketiga sisinya melintasi partisi. Latihan: tentukan apakah penambahan sisi {a,b} mempertahankan partisi tersebut, lalu sebutkan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah partisi bipartit, bukan pewarnaan simpul umum untuk χ(G)&gt;2. Algoritme penemuan partisi dibahas hanya sebagai pengantar, bukan sebagai kajian BFS atau DFS umum.</p>
  <h4>Keterkaitan</h4><p>Partisi dua sisi menjadi landasan bagi pengenalan graf bipartit dan relasi antarkelas simpul. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menyebut graf bipartit hanya karena simpulnya dapat dibagi menjadi dua kelompok mengabaikan syarat pada sisi. Sisi di dalam salah satu kelompok langsung menggugurkan partisi yang sedang diuji.</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan jumlah derajat antar sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan jumlah derajat pada masing-masing bagian dengan banyaknya sisi graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung jumlah derajat pada kedua bagian suatu graf bipartit. Mahasiswa dapat menggunakan kesamaan jumlah tersebut untuk memeriksa konsistensi data graf.</p>
  <h4>Poin bahasan</h4><p>Setiap sisi menyumbang satu pada derajat simpul di A dan satu pada derajat simpul di B. Untuk A={a₁,a₂}, B={b₁,b₂,b₃}, dan E={{a₁,b₁},{a₁,b₂},{a₂,b₂},{a₂,b₃}}, jumlah derajat pada kedua bagian sama-sama 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat d(v) adalah banyaknya sisi yang bersisian dengan simpul v, sedangkan d(S)=∑_{v∈S}d(v). Pada graf bipartit G=(A∪B,E), berlaku d(A)=d(B)=|E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d(A)=∑_{a∈A}d(a) dan d(B)=∑_{b∈B}d(b), lalu cocokkan keduanya dengan |E|. Jika satu sisi terhitung pada kedua ujungnya, jumlah derajat total seluruh simpul adalah 2|E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf di atas, derajat A adalah 2 dan 2, sedangkan derajat B adalah 1, 2, dan 1; kedua jumlahnya 4. Latihan: tambahkan sisi {a₂,b₁}, lalu hitung ulang |E|, d(A), dan d(B).</p>
  <h4>Batas Cakupan</h4><p>Kesamaan jumlah derajat berlaku karena setiap sisi melintasi partisi dan bukan karena kedua bagian harus berukuran sama. Pembahasan tidak mencakup teorema aliran atau metode pencarian kecocokan.</p>
  <h4>Keterkaitan</h4><p>Identitas derajat ini merupakan penerapan langsung hitungan insidensi pada graf bipartit. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Mengira kesamaan d(A)=d(B) mengharuskan |A|=|B| adalah keliru. Pada contoh, |A|=2 dan |B|=3, tetapi jumlah derajat kedua bagian tetap 4.</p>
  </details>
  <details>
  <summary><h3>C. K_{m,n} dan Q_d</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan graf bipartit lengkap dengan graf hiperkubus sebagai dua keluarga graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan partisi, jumlah simpul, dan jumlah sisi pada K_{m,n} serta Q_d. Mahasiswa dapat menjelaskan pewarnaan dua sisi pada hiperkubus melalui paritas banyaknya bit 1.</p>
  <h4>Poin bahasan</h4><p>Graf K_{m,n} memiliki m+n simpul dan mn sisi, dengan setiap simpul pada satu bagian bertetangga dengan semua simpul bagian lain. Graf Q₃ memiliki 8 simpul berupa string biner panjang 3 dan 12 sisi yang menghubungkan pasangan string berbeda tepat pada satu posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>K_{m,n} adalah graf dengan dua bagian berukuran m dan n yang memuat seluruh mn sisi lintas-bagian. Q_d memiliki simpul {0,1}^d dan sisi antara string yang berbeda pada tepat satu koordinat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Q_d, jumlah simpulnya 2^d dan jumlah sisinya d·2^{d−1}, sebab setiap simpul berderajat d dan setiap sisi terhitung dua kali. Partisi Q_d berdasarkan paritas genap atau ganjil jumlah bit 1 menghasilkan dua bagian berukuran 2^{d−1} untuk d≥1.</p>
  <h4>Contoh &amp; latihan</h4><p>K_{2,3} memiliki 5 simpul dan 6 sisi, sedangkan Q₃ memiliki 8 simpul dan 12 sisi dengan bagian berukuran 4 dan 4. Latihan: tentukan derajat setiap simpul Q₃ dan buktikan bahwa setiap sisinya melintasi partisi paritas.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada definisi dan hitungan dasar dua keluarga graf tersebut. Sifat pohon, siklus, dan algoritme pencarian pada hiperkubus tidak menjadi pokok pembahasan.</p>
  <h4>Keterkaitan</h4><p>K_{m,n} memberi model baku graf bipartit, sedangkan Q_d memperlihatkan konstruksi bipartit dari paritas. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Rumus jumlah sisi K_{m,n} adalah mn, bukan m+n. Pada Q_d, rumus d·2^{d−1} menghitung sisi tak berarah setelah hitungan derajat dibagi dua.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakunikan bipartisi pada graf terputus 2^{c-1}</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung banyak cara memberi label dua sisi pada graf bipartit terputus dengan c komponen terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan partisi bipartit sebagai pasangan bagian tak berlabel dan pewarnaan sebagai penetapan dua label. Mahasiswa dapat menjelaskan faktor 2^{c−1} untuk graf bipartit dengan c komponen terhubung, jika simpul terisolasi tetap dihitung sebagai komponen.</p>
  <h4>Poin bahasan</h4><p>Pada setiap komponen terhubung bipartit, pilihan warna untuk satu simpul menentukan warna seluruh simpul komponen tersebut. Untuk c komponen, terdapat 2^c penetapan warna berlabel, tetapi pertukaran global kedua warna memberi partisi tak berlabel yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen terhubung adalah subgraf terhubung maksimal, dan c menyatakan banyaknya komponen pada graf. Banyak partisi bipartit tak berlabel untuk graf bipartit dengan simpul adalah 2^{c−1}, dengan bagian kosong diperbolehkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih secara independen orientasi dua sisi bagi tiap komponen, sehingga ada 2^c pilihan berlabel. Identifikasi tiap pilihan dengan hasil pertukaran semua label sekaligus, sehingga banyak partisi tak berlabel menjadi 2^c/2=2^{c−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan dua komponen berupa satu sisi dan satu simpul terisolasi memiliki c=2, sehingga ada 2 partisi tak berlabel: {{u,w},{v}} dan {{u},{v,w}} jika sisi pertama adalah uv dan simpul terisolasi w. Latihan: hitung banyak partisi tak berlabel untuk tiga komponen, termasuk dua simpul terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Rumus menghitung partisi untuk graf bipartit yang komponen-komponennya terhubung, termasuk komponen satu simpul. Rumus tidak menyatakan banyaknya partisi jika graf tidak bipartit.</p>
  <h4>Keterkaitan</h4><p>Penghitungan ini mengikuti sifat bahwa pewarnaan dua warna pada komponen terhubung hanya bebas dalam pertukaran warna. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 2^c sebagai jumlah partisi tak berlabel menghitung setiap partisi dua kali, sekali untuk tiap pertukaran warna global. Mengabaikan simpul terisolasi juga mengubah nilai c dan hasil penghitungan.</p>
  </details>
  <details>
  <summary><h3>E. Matriks biadjacency</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merepresentasikan sisi lintas-partisi dengan matriks ketetanggaan berbaris dan berkolom menurut dua bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membentuk matriks biadjacency dari graf bipartit yang partisinya diketahui. Mahasiswa dapat membaca jumlah sisi dan derajat simpul dari jumlah entri pada matriks.</p>
  <h4>Poin bahasan</h4><p>Untuk A={a₁,a₂} dan B={b₁,b₂,b₃}, matriks memiliki dua baris dan tiga kolom, dengan entri 1 tepat ketika pasangan simpul bersisian. Entri nol menunjukkan tidak adanya sisi lintas pasangan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks biadjacency M berukuran |A|×|B| didefinisikan oleh M_{ij}=1 jika a_i b_j∈E dan 0 selainnya. Jumlah baris pada baris i adalah d(a_i), sedangkan jumlah entri pada kolom j adalah d(b_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk E={{a₁,b₁},{a₁,b₃},{a₂,b₂},{a₂,b₃}}, matriksnya adalah [[1,0,1],[0,1,1]] dan jumlah seluruh entri 4. Jumlah entri per baris adalah 2 dan 2, sedangkan jumlah per kolom adalah 1, 1, dan 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks contoh merepresentasikan graf dengan 4 sisi dan jumlah derajat pada tiap bagian sebesar 4. Latihan: ubah entri M_{1,2} menjadi 1, lalu nyatakan sisi baru dan derajat yang berubah.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah representasi graf sederhana tanpa bobot dan tanpa sisi ganda. Operasi matriks untuk menghitung jalur atau mencari kecocokan tidak dikembangkan di sini.</p>
  <h4>Keterkaitan</h4><p>Matriks biadjacency menyandikan relasi antara dua kelas simpul secara langsung. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan A dan B mentranspos matriks dan mengubah ukuran baris-kolom, tetapi tidak mengubah graf. Menghitung jumlah entri 1 sebagai jumlah derajat total akan menghasilkan 2|E|, bukan |E|.</p>
  </details>
  <details>
  <summary><h3>F. Pemodelan awal dua kategori</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan relasi antara dua kelompok objek menjadi simpul dan sisi graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membangun graf bipartit dari data relasi dua kategori yang dinyatakan secara eksplisit. Mahasiswa dapat membedakan keberadaan relasi dari keputusan penugasan yang kelak dimodelkan sebagai kecocokan.</p>
  <h4>Poin bahasan</h4><p>Misalkan siswa S={s₁,s₂,s₃} dan proyek P={p₁,p₂}, dengan sisi jika siswa memenuhi prasyarat proyek. Jika relasinya adalah s₁p₁, s₂p₁, s₂p₂, dan s₃p₂, graf memiliki 5 simpul dan 4 sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bagian A memuat objek kategori pertama dan B memuat objek kategori kedua, sedangkan sisi menyatakan relasi yang diizinkan. Relasi itu dapat ditulis sebagai himpunan pasangan berurutan R⊆A×B atau sebagai sisi tak berarah pada graf bipartit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan objek unik pada tiap kategori, lalu tambahkan sisi tepat untuk setiap pasangan yang memenuhi aturan relasi. Pada contoh, derajat siswa adalah 1, 2, 1 dan derajat proyek adalah 2, 2, sehingga jumlah derajat pada tiap bagian sama dengan 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data tersebut, s₂ dapat berelasi dengan kedua proyek, sedangkan s₁ hanya berelasi dengan p₁. Latihan: jika s₁ juga memenuhi prasyarat p₂, perbarui himpunan sisi dan hitung jumlah sisi serta derajat s₁.</p>
  <h4>Batas Cakupan</h4><p>Model ini hanya menyatakan pasangan yang diizinkan dan belum memilih pasangan yang saling lepas. Optimalisasi biaya atau penugasan berbobot berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Pemodelan relasi dua kategori menjadi dasar untuk kajian kecocokan dan penugasan tak berbobot pada bab berikutnya. Sumber: Rosen (2012), Ch. 10.2; Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pasangan yang tidak memenuhi aturan sebagai sisi akan mengubah model dan kesimpulan yang ditarik darinya. Menyamakan relasi yang diizinkan dengan penugasan final mengabaikan konflik ketika satu objek dipasangkan lebih dari sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ciri Graf Dua Sisi: Bebas Siklus Ganjil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan kesetaraan antara kebipartitan dan ketiadaan siklus ganjil, lalu menerapkan kriteria tersebut pada graf konkret.</p>
  <details>
  <summary><h3>A. Paritas jalan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa bipartisi memaksa setiap jalan tertutup memiliki panjang genap dan setiap siklus memiliki panjang genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan pergantian bagian simpul untuk menentukan paritas panjang jalan. Mahasiswa dapat membuktikan bahwa graf bipartit tidak memiliki siklus ganjil.</p>
  <h4>Poin bahasan</h4><p>Setiap langkah pada jalan bipartit berpindah dari A ke B atau dari B ke A, sehingga bagian simpul berganti pada setiap sisi. Agar jalan kembali ke simpul awal di bagian yang sama, jumlah langkahnya harus genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalan tertutup adalah urutan sisi yang berawal dan berakhir pada simpul yang sama, sedangkan panjangnya adalah banyaknya sisi yang dilalui. Siklus adalah jalan tertutup tanpa pengulangan simpul, kecuali simpul awal dan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam graf bipartit, jika v₀∈A maka v_i berada di A untuk i genap dan di B untuk i ganjil. Karena v_k=v₀ pada jalan tertutup, k harus genap, sehingga setiap siklusnya berpanjang genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus C₄ dengan simpul berurutan a₁,b₁,a₂,b₂,a₁, panjangnya 4 dan bagian simpul berganti di setiap langkah. Latihan: tunjukkan mengapa urutan tertutup berpanjang 5 tidak mungkin seluruh sisinya melintasi satu partisi bipartit.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membuktikan arah dari bipartit ke bebas siklus ganjil. Arah kebalikannya dibuktikan melalui konstruksi jarak pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Paritas siklus merupakan salah satu kriteria struktural utama untuk graf bipartit. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jalan tertutup dapat mengulang sisi atau simpul, sedangkan siklus tidak mengulang simpul selain titik awal dan akhir. Kesimpulan bahwa siklus bipartit berpanjang genap tidak berarti setiap jalan terbuka harus berpanjang genap.</p>
  </details>
  <details>
  <summary><h3>B. Bukti arah cukup via jarak d(r,v)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun bipartisi dari paritas jarak dalam tiap komponen ketika graf tidak memiliki siklus ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa graf tanpa siklus ganjil adalah bipartit. Mahasiswa dapat menjelaskan mengapa pemilihan lintasan terpendek dari akar mencegah sisi menghubungkan dua simpul berjarak sama paritas.</p>
  <h4>Poin bahasan</h4><p>Pada setiap komponen, pilih akar r dan definisikan d(r,v) sebagai jarak lintasan terpendek dari r ke v. Pisahkan simpul menurut paritas jarak; jika ada sisi uv dengan jarak berparitas sama, lintasan akar dan sisi itu menghasilkan jalan tertutup ganjil, yang mengandung siklus ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak d(r,v) adalah panjang lintasan terpendek dari r ke v dalam komponen yang sama. Bagian A berisi simpul berjarak genap dari r dan bagian B berisi simpul berjarak ganjil dari r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi uv, sifat jarak memberi |d(r,u)−d(r,v)|≤1; paritas yang sama akan membuat selisihnya 0. Dua lintasan terpendek dari r ke u dan r ke v, bersama sisi uv, membentuk jalan tertutup ganjil setelah bagian bersama dihapus, sehingga sisi harus menghubungkan paritas berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur r−x−y, jarak simpulnya 0, 1, dan 2, sehingga kelas paritasnya {r,y} dan {x}. Latihan: tambahkan sisi {r,y} dan verifikasi bahwa graf baru memuat siklus ganjil berpanjang 3.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi dilakukan terpisah pada setiap komponen, sehingga graf terputus tetap tercakup. Subbab ini membahas bukti struktural, bukan algoritme BFS atau DFS umum.</p>
  <h4>Keterkaitan</h4><p>Pewarnaan berdasarkan paritas jarak memberi arah kebalikan dari kriteria siklus ganjil. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak dari satu akar untuk simpul di komponen lain tidak terdefinisi tanpa memilih akar baru. Menganggap dua lintasan terpendek selalu membentuk siklus sederhana juga keliru; argumen yang diperlukan adalah bahwa jalan tertutup ganjil mengandung siklus ganjil.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi C_3, C_5, dan Petersen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan segitiga, siklus lima, dan graf Petersen untuk menguji kriteria siklus ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menolak kebipartitan dengan menunjukkan satu siklus ganjil. Mahasiswa dapat membedakan ketiadaan segitiga dari ketiadaan semua siklus ganjil.</p>
  <h4>Poin bahasan</h4><p>C₃ adalah siklus ganjil berpanjang 3 dan C₅ adalah siklus ganjil berpanjang 5, sehingga keduanya bukan graf bipartit. Graf Petersen memiliki 10 simpul, 15 sisi, derajat 3 pada setiap simpul, dan memuat siklus berpanjang 5.</p>
  <h4>Definisi &amp; notasi</h4><p>C_k menyatakan siklus sederhana dengan k simpul dan k sisi. Graf Petersen dapat dibentuk dari dua siklus lima, dengan sisi jari-jari yang menghubungkan simpul bersesuaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji graf tertentu, cukup temukan satu siklus ganjil sebagai sertifikat bahwa graf tidak bipartit. Pada konstruksi Petersen, lima sisi jari-jari bersama sisi berselang-seling pada dua siklus luar dan dalam membentuk siklus berpanjang 5.</p>
  <h4>Contoh &amp; latihan</h4><p>C₃ memiliki 3 sisi dan gagal bipartit, sedangkan Petersen memiliki 10 simpul dan 15 sisi serta gagal bipartit karena memuat C₅. Latihan: jelaskan mengapa membuktikan bahwa Petersen tidak memiliki segitiga saja belum cukup untuk menyimpulkan bahwa Petersen bipartit.</p>
  <h4>Batas Cakupan</h4><p>Contoh digunakan untuk menguji kriteria, bukan untuk mengembangkan seluruh teori graf Petersen. Pencarian siklus ganjil secara algoritmik tidak dibahas sebagai algoritme graf umum.</p>
  <h4>Keterkaitan</h4><p>Siklus ganjil menyediakan saksi langsung ketidakbipartitan, termasuk pada graf yang tidak memiliki segitiga. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Tidak adanya C₃ tidak menjamin kebipartitan karena graf masih dapat memuat C₅ atau siklus ganjil lain. Menghitung jumlah simpul dan sisi Petersen saja tidak menggantikan pemeriksaan terhadap siklus ganjil.</p>
  </details>
  <details>
  <summary><h3>D. Sifat herediter dan pohon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini meninjau pewarisan kebipartitan pada subgraf dan alasan setiap pohon merupakan graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa setiap subgraf dari graf bipartit tetap bipartit. Mahasiswa dapat membangun partisi bipartit pohon menggunakan paritas jarak dari satu akar.</p>
  <h4>Poin bahasan</h4><p>Penghapusan simpul atau sisi tidak dapat menciptakan siklus ganjil yang sebelumnya tidak ada. Pohon tidak memiliki siklus, sehingga khususnya tidak memiliki siklus ganjil dan memenuhi kriteria graf bipartit.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgraf H dari G diperoleh dengan mengambil sebagian simpul dan sebagian sisi G, dengan setiap sisi H tetap merupakan sisi G. Pohon adalah graf terhubung tanpa siklus, dan jarak dari akar membagi simpulnya menurut paritas genap atau ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika G memiliki partisi A,B, maka subgraf H mewarisi partisi A∩V(H), B∩V(H); semua sisi H tetap melintasi kedua bagian. Untuk pohon berakar r, setiap sisi menghubungkan simpul yang jaraknya dari r berbeda tepat 1, sehingga paritasnya berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pohon dengan sisi {r,a}, {r,b}, {a,c}, dan {a,d}, jarak dari r adalah 0 untuk r, 1 untuk a,b, dan 2 untuk c,d; partisinya {r,c,d} dan {a,b}. Latihan: hapus sisi {a,d} dan nyatakan partisi yang diwarisi oleh subgraf hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan pohon hanya untuk menjelaskan contoh khusus graf bipartit. Teori pohon dan pohon perentang berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Sifat subgraf dan paritas jarak menghubungkan kriteria siklus ganjil dengan contoh graf tanpa siklus. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Subgraf dari graf bipartit tetap bipartit, tetapi supergrafnya belum tentu karena penambahan sisi dapat membentuk siklus ganjil. Pohon hanya menjadi bipartit karena tidak memiliki siklus, bukan karena semua simpulnya berderajat kecil.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi graf kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih klasifikasi graf kecil dengan partisi eksplisit atau saksi siklus ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengklasifikasikan graf kecil sebagai bipartit atau bukan dengan memberikan bukti yang dapat diperiksa. Mahasiswa dapat memilih partisi untuk kasus bipartit dan siklus ganjil untuk kasus nonbipartit.</p>
  <h4>Poin bahasan</h4><p>Graf dengan sisi {12,23,34,41} adalah C₄ dan bipartit dengan bagian {1,3} serta {2,4}. Graf dengan sisi {12,23,31,34} tidak bipartit karena memuat segitiga 1−2−3−1.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi ij menyatakan sisi tak berarah yang menghubungkan simpul i dan j. Sertifikat bipartit dapat berupa partisi yang memuat semua simpul, sedangkan sertifikat nonbipartit dapat berupa siklus ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sisi berdasarkan partisi calon; jika semuanya melintasi bagian, graf terbukti bipartit. Jika pewarnaan dua warna menimbulkan konflik, telusuri konflik itu untuk memperoleh siklus ganjil, seperti 1−2−3−1 pada graf kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf pertama memiliki 4 simpul dan 4 sisi, sedangkan graf kedua memiliki 4 simpul dan 4 sisi serta mengandung siklus berpanjang 3. Latihan: klasifikasikan graf bersisi {12,23,34,45,51} dengan menyebutkan siklus atau partisi yang menjadi bukti.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada graf sederhana berukuran kecil yang dapat diperiksa langsung. Klasifikasi keluarga graf besar dan kompleksitas algoritme pengujian tidak menjadi bahasan.</p>
  <h4>Keterkaitan</h4><p>Klasifikasi menggabungkan dua arah kriteria: partisi dua sisi dan ketiadaan siklus ganjil. Sumber: Rosen (2012), Ch. 10.2; Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan graf bipartit hanya berdasarkan gambar tanpa memeriksa seluruh sisi dapat melewatkan sisi yang berada di dalam satu bagian. Untuk graf nonbipartit, satu siklus ganjil sudah cukup; tidak perlu mencantumkan semua siklusnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Memeriksa Graf Dua Sisi dengan Dua Warna</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan uji bipartit melalui pewarnaan dua warna, termasuk penanganan komponen terputus dan pemeriksaan konflik yang menunjukkan siklus ganjil. Penelusuran dibatasi pada kebutuhan uji dua warna, bukan pembahasan umum BFS atau DFS.</p>
  <details>
  <summary><h3>A. Aturan c:V→{0,1}</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan pewarnaan simpul sebagai fungsi biner yang harus memberi warna berbeda pada setiap pasangan simpul bertetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyatakan uji bipartit dengan fungsi warna c:V→{0,1}. Mahasiswa dapat memeriksa syarat c(u)≠c(v) untuk setiap sisi uv∈E.</p>
  <h4>Poin bahasan</h4><p>Pada graf dengan V={a,b,c,d} dan E={ab,bc,cd}, pewarnaan c(a)=c(c)=0 serta c(b)=c(d)=1 memenuhi syarat pada ketiga sisi. Pembagian kelas warna menghasilkan X={a,c} dan Y={b,d}, dengan setiap sisi menghubungkan X ke Y.</p>
  <h4>Definisi &amp; notasi</h4><p>Pewarnaan dua warna adalah fungsi c:V→{0,1} yang memenuhi c(u)≠c(v) untuk semua uv∈E. Graf disebut bipartit jika memiliki pembagian V=X∪Y, X∩Y=∅, sehingga setiap sisi memiliki satu ujung di X dan satu ujung di Y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi uv, uji nilai c(u)+c(v)=1; karena warnanya 0 atau 1, syarat ini setara dengan c(u)≠c(v). Jika ditemukan sisi dengan kedua ujung bernilai sama, pewarnaan tersebut gagal dan tidak membuktikan graf bipartit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf siklus C₄ dengan sisi ab, bc, cd, da, penetapan c(a)=c(c)=0 dan c(b)=c(d)=1 sah untuk keempat sisi. Latihan: periksa pewarnaan c(a)=0, c(b)=1, c(c)=0, c(d)=0 dan tentukan sisi yang melanggar syarat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas pewarnaan simpul dengan dua warna untuk menguji bipartisi. Pewarnaan simpul umum ketika χ(G)&gt;2 termasuk cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Aturan dua warna menghubungkan definisi bipartit dengan pemeriksaan lokal pada setiap sisi. Sumber: Rosen (2012), Ch. 10.2; Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Mewarnai simpul tanpa memeriksa seluruh sisi dapat menyisakan sisi yang ujungnya berwarna sama. Dua kelas warna tidak harus memiliki jumlah simpul yang sama, seperti pada graf bintang K₁,₃ yang kelasnya berukuran 1 dan 3.</p>
  </details>
  <details>
  <summary><h3>B. Penelusuran lapis demi lapis tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan tabel lapisan untuk menetapkan warna pada simpul yang dapat dicapai dari satu akar. Prosedur dipakai khusus untuk menguji bipartisi dan mencatat konflik warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengisi lapisan jarak dari akar dan memberi warna berdasarkan paritas jarak. Mahasiswa dapat menguji setiap sisi setelah proses penelusuran selesai.</p>
  <h4>Poin bahasan</h4><p>Untuk graf dengan sisi ab, ac, bd, ce, de, mulai dari a diperoleh lapisan L₀={a}, L₁={b,c}, dan L₂={d,e}. Sisi ab, ac, bd, dan ce menghubungkan lapisan berbeda paritas, sedangkan sisi de menghubungkan dua simpul di L₂ (paritas sama) sehingga memicu konflik warna dan menunjukkan adanya siklus ganjil C₅ (a-b-d-e-c-a).</p>
  <h4>Definisi &amp; notasi</h4><p>Lᵢ menyatakan himpunan simpul berjarak i dari akar pada komponen yang sedang diperiksa. Warna lapisan ditetapkan c(v)=i mod 2 untuk v∈Lᵢ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan akar di L₀, lalu masukkan setiap tetangga yang belum tercatat ke lapisan berikutnya dan tetapkan warnanya berlawanan dengan simpul yang menemukannya. Setelah tabel lengkap, periksa setiap sisi uv dan nyatakan konflik jika c(u)=c(v).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf ab, ac, bd, ce, de, sisi bd menghubungkan L₁ ke L₂, sedangkan de menghubungkan dua simpul di L₂ dan karena itu langsung menandai konflik. Latihan: hapus de, lalu verifikasi bahwa sisi ab, ac, bd, dan ce semuanya menghubungkan lapisan berparitas berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tabel lapisan digunakan sebagai alat uji dua warna, bukan sebagai pengantar penelusuran graf untuk tujuan umum. Pembahasan BFS dan DFS umum ditempatkan pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Lapisan jarak memberikan cara operasional untuk membentuk pewarnaan menurut paritas dan menemukan konflik sisi. Sumber: Cormen et al. (2022), Ch. 20.2; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan warna hanya ketika simpul pertama kali ditemukan tanpa memeriksa sisi lain dapat menyembunyikan konflik. Pada contoh ini, sisi de tetap harus diperiksa meskipun d dan e sudah tercatat pada lapisan yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Graf terputus dan simpul terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menangani graf yang terdiri atas beberapa komponen, termasuk simpul berderajat nol. Setiap komponen perlu diuji tersendiri agar kesimpulan mencakup seluruh graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat melanjutkan uji dua warna pada semua komponen graf terputus. Mahasiswa dapat menjelaskan mengapa simpul terisolasi tidak menyebabkan konflik pewarnaan.</p>
  <h4>Poin bahasan</h4><p>Ambil V={a,b,c,d,e,f} dan E={ab,bc,de,ef,fd}; komponen {a,b,c} adalah jalur dengan dua sisi, komponen {d,e,f} adalah segitiga, dan c tidak terisolasi. Jika ditambahkan simpul g tanpa sisi, g menjadi komponen tunggal yang dapat diberi salah satu dari dua warna.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen terhubung adalah himpunan simpul maksimal yang setiap pasang simpulnya dihubungkan oleh suatu jalur. Simpul terisolasi memiliki derajat 0 dan membentuk komponen tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih akar baru dari setiap simpul yang belum dikunjungi, lalu uji komponen tersebut dengan aturan dua warna. Graf bipartit tepat ketika setiap komponennya dapat diberi pewarnaan dua warna yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen jalur a-b-c dapat diwarnai 0,1,0, sedangkan segitiga d-e-f tidak dapat diwarnai dua warna karena sisi ketiganya menghubungkan dua simpul berwarna sama. Setelah menambahkan simpul terisolasi g, graf tetap tidak bipartit karena komponen segitiga tetap mengandung konflik.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas pengulangan uji pewarnaan pada komponen-komponen graf. Struktur pohon dan pohon perentang termasuk cakupan Buku 24–26.</p>
  <h4>Keterkaitan</h4><p>Pengujian per komponen memastikan tidak ada bagian graf yang terlewat, sementara simpul terisolasi selalu dapat diberi salah satu warna. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Memulai dari satu akar saja dapat melewatkan komponen lain yang memiliki siklus ganjil. Simpul terisolasi tidak perlu dipasangkan dengan simpul lain dan tidak mengubah hasil uji bipartisi komponen berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi siklus ganjil dari konflik parent pointer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara menyusun saksi siklus ganjil ketika suatu sisi menghubungkan dua simpul yang mendapat warna sama. Penunjuk parent dipakai untuk menelusuri jalur pada pohon penelusuran hingga titik temu bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengubah konflik pewarnaan menjadi siklus ganjil yang eksplisit. Mahasiswa dapat memeriksa panjang siklus berdasarkan jarak kedua ujung sisi konflik dari titik temu.</p>
  <h4>Poin bahasan</h4><p>Pada segitiga dengan sisi ab, bc, ca, mulai dari a sehingga parent(b)=a dan parent(c)=a; sisi bc menghubungkan simpul sewarna. Jalur b-a-c bersama sisi cb membentuk siklus b-a-c-b yang panjangnya 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Parent(v) adalah simpul yang pertama kali menemukan v dalam penelusuran, sedangkan akar tidak memiliki parent. Sisi konflik uv menghubungkan simpul dengan warna sama pada penelusuran dua warna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri rantai parent dari u dan v hingga menemukan leluhur bersama terdekat w, lalu gabungkan jalur u ke w, jalur w ke v, dan sisi vu. Jika u dan v sewarna, panjang siklus yang terbentuk adalah d(u,w)+d(v,w)+1, yang bernilai ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga tersebut, w=a, d(b,a)=1, dan d(c,a)=1, sehingga panjang siklusnya 1+1+1=3. Latihan: pada siklus lima simpul yang ditelusuri dari satu akar, identifikasi sisi yang menutup konflik dan hitung panjang siklus hasil ekstraksi.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini hanya mengekstrak siklus ganjil sebagai saksi kegagalan uji dua warna. Pembahasan pohon sebagai objek dan pohon perentang berada pada Buku 24–26.</p>
  <h4>Keterkaitan</h4><p>Karakterisasi bipartit melalui ketiadaan siklus ganjil menjadikan konflik warna bukti yang dapat diperiksa secara konkret. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan hanya panjang salah satu jalur parent tidak menghasilkan panjang siklus; sisi konflik juga harus dihitung. Pada contoh segitiga, perhitungan yang benar adalah 1+1+1=3, bukan 2.</p>
  </details>
  <details>
  <summary><h3>E. Kartu verifikasi 2-warna</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum hasil uji dalam kartu verifikasi yang mencatat warna, sisi yang diperiksa, serta saksi konflik jika ada. Kartu tersebut dirancang agar kesimpulan dapat diaudit dari data graf yang diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyusun bukti ringkas bahwa graf menerima pewarnaan dua warna atau memiliki konflik yang dapat ditelusuri. Mahasiswa dapat membedakan daftar warna yang sah dari sekadar klaim bahwa graf bipartit.</p>
  <h4>Poin bahasan</h4><p>Untuk C₄ dengan sisi ab, bc, cd, da, kartu mencatat kelas X={a,c}, Y={b,d}, empat sisi yang seluruhnya melintasi kelas, dan kesimpulan bipartit. Untuk C₃ dengan sisi ab, bc, ca, kartu mencatat sisi bc sebagai konflik setelah a berwarna 0 dan b,c berwarna 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Kartu verifikasi memuat himpunan simpul, daftar sisi, fungsi warna, hasil pemeriksaan tiap sisi, dan kesimpulan. Saksi konflik dapat berupa sisi dengan warna ujung sama beserta siklus ganjil yang diperoleh dari penunjuk parent.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap sisi uv tepat sekali dan beri tanda sah jika c(u)≠c(v); semua sisi harus lolos untuk membuktikan pewarnaan sah. Jika ada sisi gagal, telusuri parent pointer untuk memeriksa siklus ganjil yang menyertai konflik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C₄, daftar pemeriksaan adalah ab:0–1, bc:1–0, cd:0–1, dan da:1–0, sehingga keempat sisi sah. Latihan: buat kartu untuk graf dengan V={p,q,r,s} dan E={pq,qr,rs,sp,pr}, lalu tandai sisi konflik dan siklus ganjilnya.</p>
  <h4>Batas Cakupan</h4><p>Kartu ini mendokumentasikan uji dua warna dan bukan format umum untuk sertifikat semua sifat graf. Penghitungan banyak warna minimum di luar dua warna termasuk cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pencatatan sisi secara eksplisit membuat sertifikat pewarnaan dapat diverifikasi tanpa mengandalkan uraian informal. Sumber: Rosen (2012), Ch. 10.2; Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan kelas warna tanpa daftar sisi yang diperiksa dapat membuat sisi terlewat, terutama pada graf dengan beberapa komponen. Kesimpulan bipartit memerlukan pemeriksaan semua sisi, bukan hanya sisi yang muncul pada jalur dari satu akar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Kecocokan (Matching) pada Graf Dua Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun bahasa kecocokan pada graf dua sisi, membedakan kecocokan maksimal dan maksimum, serta menghubungkan pilihan sisi dengan matriks biadjacency. Fokusnya adalah model tak berbobot dan struktur kombinatorial, bukan algoritme penugasan berbobot.</p>
  <details>
  <summary><h3>A. Sisi independen dan simpul tersaturasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan kecocokan sebagai himpunan sisi yang tidak berbagi ujung. Ukuran kecocokan dihitung dari banyak sisi, sedangkan simpul tersaturasi ditentukan oleh keikutsertaannya pada sisi terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menguji apakah himpunan sisi merupakan kecocokan dan menghitung ukurannya. Mahasiswa dapat menentukan simpul tersaturasi dan tidak tersaturasi pada graf dua sisi.</p>
  <h4>Poin bahasan</h4><p>Untuk X={a,b,c}, Y={1,2,3} dan sisi a1, a2, b2, c3, himpunan M={a1,b2,c3} adalah kecocokan berukuran 3. Semua enam simpul tersaturasi oleh M, sedangkan {a1,a2} bukan kecocokan karena kedua sisi berbagi simpul a.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan M⊆E adalah himpunan sisi yang setiap dua anggotanya tidak memiliki ujung bersama. Simpul disebut tersaturasi oleh M jika menjadi ujung suatu sisi dalam M, dan |M| menyatakan ukuran kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa derajat setiap simpul dalam subgraf yang hanya memuat sisi M; M merupakan kecocokan tepat ketika derajat tersebut paling banyak 1 untuk setiap simpul. Jumlah simpul tersaturasi selalu 2|M| karena setiap sisi kecocokan memiliki dua ujung berbeda dan tidak berbagi ujung dengan sisi lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M={a1,b2,c3}, jumlah sisi 3 dan jumlah simpul tersaturasi 6=2·3. Latihan: periksa M′={a1,b2,b3} dan sebutkan simpul yang menyebabkan M′ gagal menjadi kecocokan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kecocokan sebagai himpunan sisi independen, bukan pembobotan atau optimasi nilai biaya. Penugasan berbobot dengan metode Hungarian termasuk cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Definisi kecocokan dan simpul tersaturasi menjadi landasan untuk membahas kecocokan maksimum serta teorema pada graf dua sisi. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecocokan sebagai himpunan simpul, bukan himpunan sisi, mengaburkan penghitungan ukuran. Kecocokan berukuran 3 menyaturasi 6 simpul, tetapi hanya jika ketiga sisinya saling lepas pada ujung.</p>
  </details>
  <details>
  <summary><h3>B. Kecocokan kosong dan contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa kecocokan kosong dan kecocokan berukuran kecil pada graf dengan sedikit sisi. Contoh dipakai untuk membedakan ukuran kecocokan dari banyaknya sisi yang tersedia pada graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengidentifikasi kecocokan kosong dan menjelaskan ukurannya. Mahasiswa dapat membandingkan beberapa kecocokan dalam graf yang sama tanpa menyamakan banyak sisi graf dengan ukuran kecocokan.</p>
  <h4>Poin bahasan</h4><p>Untuk P₃ dengan simpul a,b,c dan sisi ab, bc, kecocokan kosong ∅ berukuran 0, sedangkan {ab} dan {bc} masing-masing berukuran 1. Graf memiliki dua sisi, tetapi tidak memiliki kecocokan berukuran 2 karena kedua sisi berbagi simpul b.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan kosong adalah himpunan tanpa sisi, ditulis ∅, dan secara vakum memenuhi syarat tidak berbagi ujung. Ukurannya |∅|=0 dan tidak menyaturasi simpul mana pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperoleh kecocokan, pilih sisi lalu larang pemilihan sisi lain yang berbagi salah satu ujung dengannya. Pada P₃, memilih ab menyingkirkan bc, sehingga ukuran kecocokan terbesar adalah 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan sisi a1, a2, b2, kecocokan {a1} berukuran 1, dan {a1,b2} berukuran 2 karena ujungnya berbeda. Latihan: tentukan semua kecocokan berukuran 2 untuk graf tersebut dan pastikan tidak ada ujung yang berulang.</p>
  <h4>Batas Cakupan</h4><p>Contoh kecil ini berfokus pada definisi dan enumerasi langsung kecocokan. Teorema keberadaan kecocokan sempurna dibahas pada subbab lain, bukan diasumsikan dari contoh kecil.</p>
  <h4>Keterkaitan</h4><p>Kecocokan kosong berperan sebagai kasus dasar dalam himpunan semua kecocokan, sementara contoh kecil memperjelas batas ukuran yang mungkin. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung semua sisi graf sebagai kecocokan mengabaikan syarat bahwa ujung-ujungnya harus saling lepas. Pada P₃, dua sisi tersedia tetapi kecocokan berukuran 2 tidak ada.</p>
  </details>
  <details>
  <summary><h3>C. Maksimal vs maksimum dan rasio 1/2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kecocokan yang tidak dapat diperbesar dengan penambahan satu sisi dari kecocokan berukuran terbesar. Contoh jalur empat simpul menunjukkan bahwa kecocokan maksimal dapat hanya separuh ukuran kecocokan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membedakan istilah maksimal dan maksimum melalui contoh yang dapat dihitung. Mahasiswa dapat menjelaskan mengapa kecocokan maksimal berukuran 1 pada P₄ memiliki rasio 1/2 terhadap kecocokan maksimum.</p>
  <h4>Poin bahasan</h4><p>Pada P₄ dengan sisi 12, 23, 34, kecocokan M={23} bersifat maksimal karena setiap sisi lain berbagi ujung dengan 23. Namun, M*={12,34} adalah kecocokan maksimum berukuran 2, sehingga |M|/|M*|=1/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan maksimal adalah kecocokan yang tidak dapat diperbesar dengan menambahkan sisi dari E, sedangkan kecocokan maksimum memiliki ukuran terbesar di antara semua kecocokan. Setiap kecocokan maksimum bersifat maksimal, tetapi tidak setiap kecocokan maksimal bersifat maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji maksimalitas M, periksa apakah setiap sisi di E\\M berbagi ujung dengan suatu sisi M. Untuk menguji maksimum, bandingkan |M| dengan ukuran kecocokan terbesar; pada contoh P₄, nilainya 1 dan 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P₄, M={23} tidak dapat ditambah dengan 12 atau 34 karena masing-masing berbagi ujung dengan 23. Latihan: bandingkan M={12} dengan M*={12,34} dan tentukan mana yang maksimal serta mana yang maksimum.</p>
  <h4>Batas Cakupan</h4><p>Rasio 1/2 pada contoh ini menunjukkan bahwa maksimal tidak selalu berarti maksimum; pembahasan ini tidak mencakup analisis algoritme aproksimasi secara umum. Teorema Berge dan algoritme penambah dibahas pada bagian lain dalam cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Pembedaan kedua istilah diperlukan untuk menafsirkan hasil pencarian kecocokan secara tepat. Sumber: Diestel (2017), Ch. 2.1; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut M={23} maksimum hanya karena tidak dapat ditambah satu sisi adalah keliru; sifat itu hanya membuktikan maksimalitas. Kecocokan {12,34} membuktikan bahwa ukuran 1 bukan yang terbesar pada P₄.</p>
  </details>
  <details>
  <summary><h3>D. Selisih simetris M₁△M₂</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan selisih simetris dua kecocokan untuk mengisolasi sisi-sisi yang dimiliki tepat oleh salah satu kecocokan. Pada graf dua sisi, komponen selisih tersebut tersusun sebagai jalur atau siklus dengan sisi berganti-ganti dari kedua kecocokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung selisih simetris dua kecocokan dari daftar sisinya. Mahasiswa dapat mengenali pola sisi bergantian pada komponen hasil selisih.</p>
  <h4>Poin bahasan</h4><p>Ambil graf jalur a-1-b-2-c dengan sisi a1, b1, b2, c2, serta M₁={a1,b2} dan M₂={b1,c2}. Selisih simetris M₁△M₂ memuat keempat sisi dan membentuk jalur a-1-b-2-c dengan urutan M₁, M₂, M₁, M₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih simetris M₁△M₂=(M₁\\M₂)∪(M₂\\M₁) memuat sisi yang berada tepat pada salah satu dari M₁ dan M₂. Sisi yang muncul pada kedua kecocokan tidak dimasukkan ke dalam selisih simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan sisi menurut keanggotaannya pada M₁ saja atau M₂ saja, lalu ambil gabungan kedua kelompok tersebut. Karena tiap kecocokan menyumbang paling banyak satu sisi pada setiap simpul, derajat simpul dalam subgraf selisih simetris paling banyak 2 dan sisi-sisinya berganti menurut asal kecocokan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh, M₁ dan M₂ masing-masing berukuran 2, irisan keduanya kosong, dan |M₁△M₂|=4. Latihan: untuk M₁={a1,b2} dan M₂={a1,c2}, hitung irisan dan selisih simetrisnya, lalu identifikasi sisi yang terhapus dari selisih.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas struktur selisih simetris sebagai alat perbandingan dua kecocokan, bukan algoritme aliran maksimum. Aliran maksimum umum termasuk cakupan Buku 31.</p>
  <h4>Keterkaitan</h4><p>Jalur bergantian dalam selisih simetris menjadi bahasa struktural untuk membandingkan ukuran kecocokan dan memahami penambahan sisi. Sumber: Diestel (2017), Ch. 2.1; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil gabungan M₁∪M₂ alih-alih selisih simetris dapat memasukkan sisi yang sama pada kedua kecocokan. Pada latihan, sisi a1 berada pada keduanya sehingga tidak termasuk M₁△M₂.</p>
  </details>
  <details>
  <summary><h3>E. Matriks biadjacency pilihan independen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merepresentasikan graf dua sisi melalui matriks yang baris dan kolomnya mengikuti dua kelas simpul. Kecocokan kemudian tampak sebagai pilihan entri 1 tanpa pengulangan baris atau kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membentuk matriks biadjacency dari daftar sisi graf dua sisi. Mahasiswa dapat membaca kecocokan sebagai himpunan entri 1 yang tidak berbagi baris atau kolom.</p>
  <h4>Poin bahasan</h4><p>Dengan urutan baris a,b,c dan kolom 1,2,3, graf bersisi a1, a2, b2, c3 memiliki matriks [[1,1,0],[0,1,0],[0,0,1]]. Pilihan entri pada posisi (a,1), (b,2), dan (c,3) membentuk kecocokan berukuran 3 karena baris dan kolomnya berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks biadjacency A memiliki Aᵢⱼ=1 jika simpul baris ke-i bertetangga dengan simpul kolom ke-j, dan Aᵢⱼ=0 jika tidak. Satu kecocokan bersesuaian dengan pilihan entri 1 yang tidak memiliki indeks baris atau indeks kolom berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urutan tetap X sebagai baris dan Y sebagai kolom, lalu isi setiap entri berdasarkan keberadaan sisi. Untuk membentuk kecocokan, pilih entri 1 dengan batas paling banyak satu pilihan pada setiap baris dan setiap kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks contoh, pilihan (a,2), (b,2), (c,3) bukan kecocokan karena kolom 2 dipilih dua kali. Latihan: tentukan apakah pilihan (a,1), (b,2), (c,3) sah dan nyatakan ukuran kecocokannya.</p>
  <h4>Batas Cakupan</h4><p>Matriks biadjacency di sini digunakan untuk memodelkan kecocokan tak berbobot sebagai pilihan independen. Optimasi penugasan berbobot dan metode Hungarian termasuk cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Representasi matriks mengubah syarat sisi independen menjadi larangan pengulangan baris dan kolom yang mudah diperiksa. Sumber: Rosen (2012), Ch. 10.8; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Entri 1 yang berbeda belum tentu membentuk kecocokan jika berada pada baris atau kolom yang sama. Pada contoh, memilih sekaligus (a,2) dan (b,2) melanggar syarat karena keduanya memakai simpul 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kecocokan Maksimum dan Penutup Simpul</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan ukuran kecocokan maksimum dengan penutup simpul pada graf dua sisi. Pembahasan mencakup teorema König, representasi matriks, dan identitas Gallai.</p>
  <details>
  <summary><h3>A. Angka kecocokan ν(G) dan batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan ukuran kecocokan maksimum dan cara memperoleh batas bawahnya melalui kumpulan sisi yang saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ν(G), yaitu ukuran kecocokan terbesar dalam graf G. Menggunakan kecocokan yang ditemukan untuk memberi batas bawah ν(G) ≥ |M|.</p>
  <h4>Poin bahasan</h4><p>Kecocokan adalah himpunan sisi yang tidak memiliki simpul ujung bersama. Untuk A={a₁,a₂,a₃}, B={b₁,b₂,b₃}, dan E={a₁b₁,a₁b₂,a₂b₂,a₃b₂}, pasangan {a₁b₁,a₃b₂} menunjukkan ν(G)≥2.</p>
  <h4>Definisi &amp; notasi</h4><p>M⊆E disebut kecocokan jika setiap simpul bersisian dengan paling banyak satu sisi di M. Angka kecocokan ν(G)=max{|M|: M kecocokan di G}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sisi-sisi yang saling lepas untuk membangun kecocokan M; setiap simpul hanya boleh dipakai sekali. Karena |M|≤min(|A|,|B|), graf contoh pada poin bahasan memenuhi 2≤ν(G)≤3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan sisi {a₁b₁,a₁b₂,a₂b₂,a₃b₂}, kecocokan {a₁b₁,a₃b₂} berukuran 2. Latihan: periksa apakah {a₁b₂,a₂b₂} merupakan kecocokan dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya angka kecocokan dan batas bawah dari saksi berupa kecocokan eksplisit. Algoritme umum pencarian kecocokan tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Konsep kecocokan dan graf dua sisi menjadi landasan untuk hasil-hasil berikutnya tentang kecocokan maksimum. Sumber: Diestel (2017), Ch. 1.6 dan 2.1.</p>
  <h4>Kesalahan umum</h4><p>Sisi-sisi berbeda belum tentu membentuk kecocokan jika berbagi simpul ujung. Batas bawah |M|≤ν(G) tidak dengan sendirinya membuktikan bahwa M maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Penutup simpul τ(G) dan ketimpangan ν≤τ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan penutup simpul dan membuktikan ketimpangan umum antara angka kecocokan dan angka penutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan τ(G), yakni ukuran penutup simpul terkecil. Memahami mengapa setiap penutup simpul harus mencakup setidaknya satu ujung dari setiap sisi dalam kecocokan.</p>
  <h4>Poin bahasan</h4><p>Untuk lintasan P₄ dengan urutan simpul v₁,v₂,v₃,v₄, sisi {v₁v₂,v₃v₄} membentuk kecocokan berukuran 2. Himpunan {v₂,v₃} menutup semua sisi, sehingga τ(P₄)=2 dan ν(P₄)=2.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan C⊆V disebut penutup simpul jika setiap sisi memiliki setidaknya satu ujung di C. Angka penutup simpul τ(G)=min{|C|: C penutup simpul G}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika M adalah kecocokan dan C penutup simpul, setiap sisi M memerlukan ujung di C yang berbeda karena sisi-sisi M saling lepas. Maka |M|≤|C|, sehingga ν(G)≤τ(G).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P₄, satu simpul tidak dapat menutup ketiga sisi, sedangkan {v₂,v₃} menutup semuanya. Latihan: tentukan satu kecocokan dan satu penutup simpul minimum pada P₆ dengan simpul berurutan v₁ sampai v₆.</p>
  <h4>Batas Cakupan</h4><p>Ketimpangan ν(G)≤τ(G) berlaku untuk semua graf, tidak hanya graf dua sisi. Kesamaan akan dibuktikan di bab ini khusus untuk graf dua sisi.</p>
  <h4>Keterkaitan</h4><p>Penutup simpul memberikan batas atas bagi ukuran kecocokan dan menjadi pasangan dual dalam teorema König. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Penutup simpul bukanlah himpunan sisi; yang dipilih adalah simpul yang mencakup setiap sisi. Untuk menyimpulkan τ(G)=ν(G), ketimpangan saja belum cukup tanpa argumen kesamaan.</p>
  </details>
  <details>
  <summary><h3>C. Teorema König dan konstruksi U=(A\Z)∪(B∩Z)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan konstruksi penutup simpul minimum dari kecocokan maksimum melalui simpul-simpul yang terjangkau oleh jalur bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan teorema König, yaitu ν(G)=τ(G) untuk setiap graf dua sisi G. Memahami konstruksi U=(A\Z)∪(B∩Z) dari himpunan Z yang terjangkau.</p>
  <h4>Poin bahasan</h4><p>Ambil A={a₁,a₂,a₃}, B={b₁,b₂}, dan E={a₁b₁,a₂b₁,a₃b₂}; kecocokan maksimum M={a₁b₁,a₃b₂} berukuran 2. Dari simpul A tak tercocokkan a₂, penelusuran jalur bergantian memberi Z={a₂,a₁,b₁}, sehingga U={a₃,b₁} menutup ketiga sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai dari semua simpul A yang tidak tercocokkan oleh M, lalu telusuri sisi bukan-M dari A ke B dan sisi M dari B ke A; Z adalah himpunan simpul yang terjangkau. Dengan A dan B sebagai kelas partisi, U=(A\Z)∪(B∩Z) adalah konstruksi penutup simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kecocokan maksimum M, konstruksi tersebut menghasilkan penutup simpul U dengan |U|=|M|. Karena selalu berlaku ν(G)≤τ(G), diperoleh ν(G)=τ(G) bagi graf dua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf di atas, U={a₃,b₁} menutup a₁b₁ melalui b₁, a₂b₁ melalui b₁, dan a₃b₂ melalui a₃. Latihan: verifikasi bahwa tidak ada kecocokan berukuran 3 karena |B|=2.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ini memakai kecocokan maksimum dan orientasi penelusuran yang bergantian antara sisi bukan-M dan sisi M. Kesamaan ν=τ tidak berlaku untuk semua graf, sehingga hipotesis graf dua sisi penting.</p>
  <h4>Keterkaitan</h4><p>Teorema König mengubah perhitungan kecocokan maksimum menjadi perhitungan penutup simpul minimum pada graf dua sisi. Sumber: Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Penelusuran harus dimulai dari simpul A yang tidak tercocokkan dan mengikuti urutan sisi bergantian yang ditentukan. Menggunakan U=(A∩Z)∪(B\Z) sebagai pengganti rumus yang diberikan dapat menghasilkan himpunan yang bukan penutup.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas baris-kolom matriks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan teorema König melalui matriks insidensi sisi dan interpretasi penutup sebagai pilihan baris atau kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan kecocokan dengan pemilihan posisi bernilai 1 yang tidak berbagi baris atau kolom. Mengaitkan penutup simpul dengan pilihan baris dan kolom yang mencakup semua posisi bernilai 1.</p>
  <h4>Poin bahasan</h4><p>Untuk graf dengan A={a₁,a₂}, B={b₁,b₂}, dan E={a₁b₁,a₁b₂,a₂b₂}, matriks insidensi bipartitnya adalah [[1,1],[0,1]]. Dua posisi bernilai 1 yang tidak berbagi baris atau kolom adalah (1,1) dan (2,2), sehingga kecocokan berukuran 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks bipartit memiliki baris untuk A, kolom untuk B, dan entri 1 tepat ketika pasangan simpul tersebut merupakan sisi. Pilihan baris dan kolom menutup matriks jika setiap entri 1 terpilih berada pada baris atau kolom yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran kecocokan terbesar sama dengan jumlah posisi bernilai 1 terbesar tanpa konflik baris-kolom, sedangkan τ(G) adalah jumlah minimum baris dan kolom yang menutup semua angka 1. Teorema König menyatakan kedua nilai itu sama untuk matriks insidensi graf dua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks di atas, baris 1 bersama kolom 2 menutup ketiga angka 1, sehingga τ(G)≤2; tidak ada satu baris atau kolom yang menutup semuanya. Latihan: temukan pilihan dua baris-kolom yang menutup semua angka 1 pada matriks [[1,0],[1,1]].</p>
  <h4>Batas Cakupan</h4><p>Interpretasi ini hanya menggunakan matriks 0-1 yang mewakili sisi antara dua kelas simpul. Pembahasan tidak memperluasnya menjadi teori optimasi matriks umum.</p>
  <h4>Keterkaitan</h4><p>Representasi baris-kolom merupakan bentuk matriks dari dualitas kecocokan dan penutup simpul pada graf dua sisi. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Dua angka 1 yang berada pada baris atau kolom sama tidak dapat sekaligus mewakili sisi dalam satu kecocokan. Untuk penutup, cukup memilih baris atau kolom yang mencakup setiap angka 1, bukan seluruh sel matriks.</p>
  </details>
  <details>
  <summary><h3>E. Identitas Gallai α(G)+τ(G)=|V|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan himpunan bebas maksimum dengan penutup simpul minimum melalui komplemen simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami identitas Gallai yang menghubungkan angka bebas α(G), angka penutup τ(G), dan jumlah simpul. Menggunakan komplemen suatu himpunan untuk berpindah antara himpunan bebas dan penutup simpul.</p>
  <h4>Poin bahasan</h4><p>Pada P₅ dengan simpul berurutan v₁,…,v₅, himpunan {v₁,v₃,v₅} bebas dan berukuran 3. Himpunan {v₂,v₄} menutup semua empat sisi, sehingga α(P₅)=3, τ(P₅)=2, dan jumlahnya 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan I⊆V bebas jika tidak ada dua simpul di I yang bertetangga, dan α(G) adalah ukuran maksimum himpunan bebas. Himpunan penutup C memenuhi bahwa setiap sisi memiliki ujung di C, dan τ(G) adalah ukuran minimum penutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap graf, I bebas jika dan hanya jika V\I merupakan penutup simpul. Karena itu, α(G)=|V|−τ(G), atau secara ekuivalen α(G)+τ(G)=|V|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P₅, komplemen {v₁,v₃,v₅} adalah {v₂,v₄}, yang menutup sisi v₁v₂, v₂v₃, v₃v₄, dan v₄v₅. Latihan: gunakan komplemen untuk memperoleh α(C₄) dari τ(C₄)=2.</p>
  <h4>Batas Cakupan</h4><p>Identitas Gallai berlaku untuk semua graf hingga, termasuk graf yang bukan graf dua sisi. Subbab ini tidak membahas algoritme untuk menghitung α(G) pada graf umum.</p>
  <h4>Keterkaitan</h4><p>Identitas ini menafsirkan penutup simpul sebagai komplemen dari himpunan bebas maksimum. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Himpunan bebas melarang sisi di antara simpul terpilih, sedangkan penutup mensyaratkan setiap sisi menyentuh simpul terpilih. Identitas memakai jumlah seluruh simpul |V|, bukan jumlah sisi |E|.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Kecocokan Sempurna pada Graf Dua Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji syarat dan pengujian keberadaan kecocokan sempurna pada graf dua sisi. Contoh mencakup graf lengkap bipartit, siklus, lintasan, hambatan struktural, dan sertifikat berbasis Hall.</p>
  <details>
  <summary><h3>A. Syarat perlu |A|=|B|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan syarat kesamaan ukuran kelas partisi dari definisi kecocokan sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa syarat ukuran kelas partisi sebelum mencari kecocokan sempurna. Memahami bahwa kesamaan ukuran kelas adalah syarat perlu, bukan syarat cukup.</p>
  <h4>Poin bahasan</h4><p>Kecocokan sempurna memasangkan setiap simpul A dengan tepat satu simpul B dan setiap simpul B dengan tepat satu simpul A. Karena tiap pasangan memakai satu simpul dari setiap kelas, kecocokan sempurna mengharuskan |A|=|B|.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan M disebut sempurna jika setiap simpul graf merupakan ujung tepat satu sisi dalam M. Pada graf dua sisi G dengan partisi (A,B), setiap sisi M menghubungkan satu anggota A dengan satu anggota B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika M sempurna, maka |M|=|A|=|B|=|V|/2. Jika |A|≠|B|, kecocokan sempurna mustahil tanpa perlu memeriksa susunan sisinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |A|=3 dan |B|=2, setiap kecocokan berukuran paling banyak 2, sehingga tidak dapat mencocokkan kelima simpul. Latihan: tentukan apakah ukuran kelas 4 dan 4 memenuhi syarat perlu, lalu sebutkan apakah hal itu sudah menjamin kecocokan sempurna.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan |A|=|B| hanya menyaring kasus yang mustahil berdasarkan ukuran kelas. Syarat cukup memerlukan informasi tentang ketetanggaan, seperti kondisi Hall.</p>
  <h4>Keterkaitan</h4><p>Syarat ukuran kelas merupakan pemeriksaan awal sebelum menerapkan teorema Hall untuk kecocokan sempurna. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Kesamaan jumlah simpul pada kedua kelas tidak menjamin adanya sisi yang cukup untuk memasangkan simpul-simpulnya. Kecocokan berukuran |A| belum sempurna jika ada simpul B yang tidak tercocokkan.</p>
  </details>
  <details>
  <summary><h3>B. Penghitungan pada K_{n,n}, C_{2k}, dan P_{2k}</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan jumlah kecocokan sempurna pada beberapa keluarga graf dua sisi yang terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyaknya kecocokan sempurna pada graf lengkap bipartit K_{n,n}, siklus genap C_{2k}, dan lintasan genap P_{2k}. Membedakan banyaknya kecocokan sempurna dari ukuran setiap kecocokan tersebut.</p>
  <h4>Poin bahasan</h4><p>Pada K_{n,n}, setiap bijeksi antara dua kelas menghasilkan kecocokan sempurna, sehingga jumlahnya n!. Pada C_{2k} terdapat tepat dua kecocokan sempurna, sedangkan P_{2k} memiliki tepat satu.</p>
  <h4>Definisi &amp; notasi</h4><p>K_{n,n} memiliki n simpul di tiap kelas dan semua n² sisi yang mungkin di antara kelas tersedia. C_{2k} adalah siklus dengan 2k simpul, sedangkan P_{2k} adalah lintasan dengan 2k simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk K_{n,n}, hitung permutasi pasangan sebagai n!; pada C_{2k}, kecocokan sempurna bergantian memilih salah satu dari dua pola sisi siklus. Pada P_{2k}, ujung lintasan memaksa sisi pertamanya, lalu setiap simpul berikutnya memaksa pilihan berantai hingga tersisa satu kecocokan.</p>
  <h4>Contoh &amp; latihan</h4><p>K_{3,3} memiliki 3!=6 kecocokan sempurna, C₆ memiliki dua, dan P₆ memiliki satu. Latihan: tuliskan kedua pola kecocokan sempurna C₆ dengan simpul berurutan v₁,…,v₆.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan ini berlaku pada keluarga graf yang disebutkan, dengan n≥1 dan k≥2 untuk siklus sederhana. Tidak semua graf dua sisi memiliki jumlah kecocokan sempurna yang ditentukan hanya oleh banyak simpulnya.</p>
  <h4>Keterkaitan</h4><p>Contoh keluarga ini memperlihatkan bahwa struktur sisi menentukan banyaknya cara memasangkan seluruh simpul. Sumber: Diestel (2017), Ch. 1.6 dan 2.1.</p>
  <h4>Kesalahan umum</h4><p>Ukuran setiap kecocokan sempurna pada K_{n,n} adalah n, tetapi banyak kecocokan sempurnanya n!. Siklus C_{2k} mempunyai dua pola bergantian, bukan 2k pola.</p>
  </details>
  <details>
  <summary><h3>C. Hambatan dua daun seinduk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan dua simpul berderajat satu dengan induk yang sama untuk menunjukkan kegagalan kecocokan sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hambatan lokal yang membuat kecocokan sempurna tidak mungkin. Menghubungkan hambatan tersebut dengan pelanggaran syarat Hall.</p>
  <h4>Poin bahasan</h4><p>Ambil A={x,u}, B={v,w}, dan E={uv,uw}; simpul v dan w adalah daun dengan induk u. Karena keduanya hanya bertetangga dengan u, keduanya tidak dapat sekaligus tercocokkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daun adalah simpul berderajat satu, dan induknya di sini berarti satu-satunya tetangga daun tersebut. Untuk X⊆A, N(X) adalah himpunan simpul B yang bertetangga dengan setidaknya satu simpul di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari sudut pandang sisi daun B, pilih himpunan dua daun S_B={v,w}⊆B; himpunan tetangganya hanya N(S_B)={u}, sehingga |N(S_B)|=1&lt;2=|S_B|. Karena u hanya mampu melayani satu daun, kedua daun v dan w mustahil tercocokkan bersamaan dalam satu kecocokan (sejalan pula dengan simpul x∈A yang berderajat 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf tersebut, derajat u adalah 2, derajat v dan w masing-masing 1, dan derajat x adalah 0; kecocokan maksimum hanya {uv} atau {uw}, berukuran 1. Latihan: tambahkan sisi xv dan periksa apakah kecocokan sempurna kini ada.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan hambatan pada graf dua sisi yang mungkin memiliki simpul terisolasi, tetapi bukan klaim bahwa setiap dua daun seinduk sendirian menggagalkan kecocokan sempurna. Kesimpulan harus mempertimbangkan seluruh graf dan syarat Hall.</p>
  <h4>Keterkaitan</h4><p>Kegagalan memasangkan beberapa simpul A ke tetangga yang cukup merupakan inti kondisi perlu dan cukup Hall. Sumber: Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Dua daun seinduk tidak dapat dipasangkan keduanya dengan induk yang sama dalam satu kecocokan. Namun, keberadaan dua daun saja tidak membuktikan kegagalan jika graf memiliki struktur tambahan yang mengubah kemungkinan pasangan.</p>
  </details>
  <details>
  <summary><h3>D. Graf bipartit k-beraturan dan Corollary Hall 1-factor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa graf dua sisi k-beraturan dengan k&gt;0 memiliki kecocokan sempurna, menggunakan kondisi Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa graf dua sisi beraturan positif memiliki kecocokan sempurna. Mengaitkan kecocokan sempurna itu dengan 1-factor, yaitu kecocokan yang mencakup semua simpul.</p>
  <h4>Poin bahasan</h4><p>Jika setiap simpul pada A dan B berderajat k&gt;0, perhitungan jumlah sisi memberi k|A|=|E|=k|B|, sehingga |A|=|B|. Untuk setiap X⊆A, terdapat k|X| sisi dari X menuju N(X), sedangkan simpul N(X) menerima paling banyak k sisi masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf k-beraturan adalah graf yang setiap simpulnya berderajat k. 1-factor adalah kecocokan sempurna, yakni himpunan sisi yang mencakup setiap simpul tepat sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari hitungan sisi diperoleh k|X|≤k|N(X)|, dan karena k&gt;0 maka |X|≤|N(X)| untuk semua X⊆A. Teorema Hall menjamin kecocokan yang mencakup A; kesamaan |A|=|B| membuat kecocokan itu sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>K_{2,2} adalah graf 2-beraturan dengan |A|=|B|=2 dan memiliki dua 1-factor, yaitu {a₁b₁,a₂b₂} serta {a₁b₂,a₂b₁}. Latihan: terapkan ketaksamaan k|X|≤k|N(X)| pada satu simpul X di C₆.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini mensyaratkan graf dua sisi hingga dan derajat tetap k&gt;0 pada semua simpul. Kasus k=0 tidak menjamin kecocokan sempurna kecuali graf tanpa simpul.</p>
  <h4>Keterkaitan</h4><p>Corollary Hall ini memberi kondisi struktural sederhana yang menjamin keberadaan 1-factor. Sumber: Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Kesamaan jumlah derajat hanya memberi |A|=|B| setelah k positif dicoret. Bukti Hall memerlukan ketaksamaan untuk setiap X⊆A, bukan hanya untuk X=A.</p>
  </details>
  <details>
  <summary><h3>E. Sertifikat positif vs negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan sertifikat langsung keberadaan kecocokan sempurna dari sertifikat ketidakberadaannya melalui pelanggaran Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan bukti yang dapat diperiksa untuk menyatakan bahwa kecocokan sempurna ada atau tidak ada. Menggunakan pasangan sisi sebagai sertifikat positif dan subset pelanggar Hall sebagai sertifikat negatif.</p>
  <h4>Poin bahasan</h4><p>Untuk graf dengan A={a₁,a₂}, B={b₁,b₂}, dan E={a₁b₁,a₂b₂}, himpunan {a₁b₁,a₂b₂} adalah sertifikat kecocokan sempurna. Jika E={a₁b₁,a₂b₁}, subset X=A memenuhi N(X)={b₁}, sehingga |N(X)|=1&lt;2=|X| dan tidak ada kecocokan sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Sertifikat positif untuk kecocokan sempurna adalah himpunan sisi yang mencakup setiap simpul tepat sekali. Sertifikat negatif menurut Hall adalah X⊆A dengan |N(X)|&lt;|X|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sertifikat positif, periksa bahwa semua sisi yang dicantumkan ada dan tidak ada simpul yang dipakai lebih dari sekali. Untuk sertifikat negatif, hitung N(X) secara tepat dan verifikasi ketaksamaan |N(X)|&lt;|X|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh positif, kedua sisi terpisah ujungnya dan mencakup keempat simpul; pada contoh negatif, dua simpul A hanya memiliki satu tetangga bersama. Latihan: berikan sertifikat positif atau negatif untuk A={a₁,a₂}, B={b₁,b₂}, E={a₁b₁,a₁b₂,a₂b₂}.</p>
  <h4>Batas Cakupan</h4><p>Sertifikat Hall negatif berlaku untuk membuktikan ketiadaan kecocokan yang mencakup A, sehingga pada kasus kecocokan sempurna ukuran kelas harus diperiksa pula. Subbab ini tidak membahas kompleksitas algoritme untuk mencari sertifikat secara otomatis.</p>
  <h4>Keterkaitan</h4><p>Teorema Hall menyatakan bahwa kondisi |N(X)|≥|X| untuk semua X⊆A ekuivalen dengan adanya kecocokan yang mencakup A. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Satu subset dengan |N(X)|=|X| tidak membuktikan kegagalan Hall; yang diperlukan adalah ketaksamaan ketat |N(X)|&lt;|X|. Sebaliknya, daftar sisi yang belum diperiksa cakupannya tidak cukup untuk menjadi sertifikat kecocokan sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Jalur Bergantian dan Jalur Penambah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan kecocokan melalui jalur bergantian dan penambah, lalu menghubungkan augmentasi dengan karakterisasi kecocokan maksimum serta strategi pencarian. Pembahasan algoritmik dibatasi pada graf bipartit dan tidak mencakup BFS atau DFS umum.</p>
  <details>
  <summary><h3>A. Definisi M-bergantian dan M-penambah panjang ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan jalur bergantian terhadap kecocokan M dari jalur penambah yang ujung-ujungnya bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menguji pergiliran sisi pada suatu jalur dan menentukan apakah jalur tersebut menambah ukuran kecocokan. Contoh memakai graf bipartit dengan A={a₁,a₂}, B={b₁,b₂}, dan sisi a₁b₁, a₁b₂, a₂b₂.</p>
  <h4>Poin bahasan</h4><p>Pada graf dengan A={a₁,a₂}, B={b₁,b₂}, E={a₁b₁,a₂b₁,a₂b₂}, dan M={a₂b₁}, jalur P=a₁-b₁-a₂-b₂ memiliki urutan sisi a₁b₁∉M, b₁a₂∈M, a₂b₂∉M (pola bukan-M, M, bukan-M) sehingga merupakan jalur M-bergantian. Karena kedua ujung a₁ dan b₂ bebas terhadap M, jalur P sekaligus merupakan jalur M-penambah berpanjang 3 (ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur M-bergantian memiliki sisi berturut-turut yang bergantian berada di M dan di E∖M. Jalur M-penambah ialah jalur M-bergantian yang kedua ujungnya tidak tertutup oleh M; pada graf sederhana, panjangnya ganjil dalam jumlah sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji urutan sisi P dengan memberi tanda “dalam M” atau “di luar M”, lalu periksa pergantian tanda dan status kedua ujung. Jalur penambah memiliki satu sisi di luar M lebih banyak daripada sisi di dalam M, sehingga augmentasi menaikkan ukuran kecocokan satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A={a₁,a₂}, B={b₁,b₂}, dengan sisi a₁b₁, a₁b₂, a₂b₁ dan M={a₁b₁}, jalur a₂-b₁-a₁-b₂ memiliki pola luar-dalam-luar. Kedua ujungnya bebas, panjangnya 3 sisi, dan latihan meminta verifikasi bahwa dua sisi luar tidak saling bersisian.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah jalur sederhana dan kecocokan pada graf bipartit; definisi tidak diperluas menjadi pembahasan semua jenis lintasan graf. Pewarnaan simpul umum dengan χ(G)&gt;2 berada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Jalur bergantian menjadi perangkat dasar untuk memahami augmentasi dan kecocokan maksimum pada graf. Sumber: Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Jalur bergantian belum tentu merupakan jalur penambah karena ujungnya mungkin tertutup oleh M. Panjang ganjil dihitung dari jumlah sisi, bukan jumlah simpul.</p>
  </details>
  <details>
  <summary><h3>B. Operasi augmentasi M′=M△E(P)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan operasi beda simetris yang membalik status keanggotaan sisi pada jalur penambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung kecocokan baru dengan menukar sisi M dan sisi di luar M sepanjang jalur penambah. Contoh konkret menggunakan empat simpul dan tiga sisi pada jalur tersebut.</p>
  <h4>Poin bahasan</h4><p>Ambil A={a₁,a₂}, B={b₁,b₂}, E={a₁b₁,a₁b₂,a₂b₁}, dan kecocokan awal M={a₁b₁}. Jalur P=a₂-b₁-a₁-b₂ memiliki urutan sisi a₂b₁∉M, a₁b₁∈M, a₁b₂∉M (pola bergantian: luar-dalam-luar) dengan kedua ujung a₂ dan b₂ bebas. Operasi beda simetris M′=M△E(P)={a₁b₂,a₂b₁} menaikkan ukuran kecocokan dari 1 menjadi 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda simetris X△Y=(X∖Y)∪(Y∖X) mempertahankan unsur yang muncul tepat pada salah satu himpunan. Untuk jalur M-penambah P, M′=M△E(P) menghapus sisi P yang semula di M dan memasukkan sisi P yang semula di luar M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan P memiliki k sisi M dan k+1 sisi bukan-M; maka |M′|=|M|−k+(k+1)=|M|+1. Verifikasi bahwa setiap simpul internal pada P tetap bersisian dengan tepat satu sisi terpilih setelah pertukaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan A={a₁,a₂}, B={b₁,b₂}, E={a₁b₁,a₁b₂,a₂b₁}, M={a₁b₁}, dan P=a₂-b₁-a₁-b₂; polanya luar-dalam-luar. Hasilnya M′={a₂b₁,a₁b₂}, sehingga ukuran naik dari 1 menjadi 2 dan semua empat simpul tertutup.</p>
  <h4>Batas Cakupan</h4><p>Operasi ini dibahas hanya untuk jalur penambah, bukan untuk sembarang subgraf atau siklus. Kajian tidak mencakup optimasi bobot penugasan.</p>
  <h4>Keterkaitan</h4><p>Beda simetris mengubah kecocokan dengan cara lokal dan menjadi langkah inti algoritma augmentasi. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Jangan mempertahankan sisi M pada jalur sekaligus menambahkan semua sisi jalur, karena simpul internal dapat menjadi bersisian dengan dua sisi terpilih. Jangan menyatakan ukuran bertambah jika jalurnya bukan penambah.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Berge dua arah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatakan bahwa kecocokan maksimum tepat ketika tidak ada jalur penambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menggunakan kedua arah teorema Berge untuk menguji kemaksimalan kecocokan. Contoh membandingkan kecocokan berukuran satu dan dua pada graf bipartit kecil.</p>
  <h4>Poin bahasan</h4><p>Jika ada jalur penambah, operasi beda simetris menghasilkan kecocokan lebih besar, sehingga M tidak maksimum. Sebaliknya, bila M bukan maksimum, perbandingan M dengan kecocokan lebih besar N menghasilkan komponen bergantian yang memuat jalur penambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan maksimum memiliki ukuran terbesar di antara semua kecocokan pada G, sedangkan kecocokan sempurna menutup seluruh simpul. Teorema Berge menyatakan M maksimum ⇔ tidak ada jalur M-penambah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arah maju, augmentasi memberi |M′|=|M|+1, bertentangan dengan kemaksimalan M. Untuk arah balik, jika |N|&gt;|M|, komponen-komponen graf simetris M△N adalah jalur atau siklus bergantian, dan setidaknya satu jalur memiliki satu sisi N lebih banyak daripada sisi M.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A={a₁,a₂}, B={b₁,b₂}, dan E={a₁b₁,a₁b₂,a₂b₁}, M={a₁b₁} bukan maksimum karena jalur a₂-b₁-a₁-b₂ menambahnya menjadi {a₂b₁,a₁b₂}. Latihan meminta pembuktian bahwa kecocokan {a₁b₂,a₂b₁} maksimum karena ukuran tidak dapat melebihi |A|=2.</p>
  <h4>Batas Cakupan</h4><p>Teorema digunakan untuk kecocokan umum tanpa bobot, khususnya pada graf bipartit dalam bab ini. Teorema aliran maksimum umum berada di Buku 31.</p>
  <h4>Keterkaitan</h4><p>Karakterisasi Berge menjembatani konsep jalur penambah dengan algoritma pencarian kecocokan maksimum. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Tidak ditemukannya jalur penambah dalam pencarian yang belum menyeluruh belum membuktikan kemaksimalan. Arah balik teorema memerlukan argumen komponen pada M△N, bukan sekadar contoh augmentasi.</p>
  </details>
  <details>
  <summary><h3>D. Menelusuri pohon bergantian dari simpul bebas di A</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pencarian jalur penambah dari simpul bebas pada sisi A melalui lapisan sisi bukan-M dan sisi M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menelusuri pohon pencarian bergantian dan mengenali kapan simpul bebas di B ditemukan. Contoh memeriksa simpul yang dijangkau pada graf dengan lima sisi.</p>
  <h4>Poin bahasan</h4><p>Mulai dari semua simpul A yang bebas, ikuti sisi bukan-M menuju B, lalu dari simpul B tertutup ikuti satu-satunya sisi M kembali ke A. Catat pendahulu setiap simpul agar urutan jalur dapat direkonstruksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon bergantian berakar pada simpul bebas A dan mengelompokkan simpul menurut paritas langkah: sisi bukan-M dari A ke B dan sisi M dari B ke A. Simpul B bebas yang tercapai menutup jalur penambah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada graf A={a₁,a₂,a₃}, B={b₁,b₂,b₃}, E={a₁b₁,a₁b₂,a₂b₂,a₂b₃,a₃b₂,a₃b₃}, dan M={a₁b₁,a₂b₂}, akar bebasnya a₃. Dari akar bebas a₃, sisi a₃b₃∈E∖M langsung mencapai simpul bebas b₃∈B sehingga membentuk jalur M-penambah panjang 1 (a₃-b₃) yang segera memperbesar M menjadi {a₁b₁,a₂b₂,a₃b₃} berukuran 3. Cabang penelusuran buntu baru terjadi apabila sisi a₃b₃ tidak ada atau apabila seluruh tetangga di B sudah tertutup oleh sisi M yang mengarah kembali ke simpul A tanpa jalan keluar bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan graf yang sama, sisi a₃b₂ bukan-M memberi langkah a₃-b₂, lalu sisi M b₂a₂ membawa pencarian ke a₂; sisi a₂b₃ bukan-M mencapai b₃ yang bebas. Jalur a₃-b₂-a₂-b₃ memiliki pola bukan-M, M, bukan-M dan mengubah M menjadi {a₁b₁,a₃b₂,a₂b₃} berukuran 3.</p>
  <h4>Batas Cakupan</h4><p>Penelusuran dibatasi pada pencarian augmentasi kecocokan bipartit, bukan uraian BFS atau DFS untuk graf umum. Struktur pohon perentang dibahas pada Buku 24–26.</p>
  <h4>Keterkaitan</h4><p>Pohon bergantian mengorganisasi pencarian jalur yang diperlukan oleh teorema Berge. Sumber: Cormen dkk. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Dari simpul A hanya sisi bukan-M yang boleh dipakai untuk melanjutkan jalur, sedangkan dari simpul B tertutup hanya sisi M. Mengunjungi simpul bebas B berarti ditemukan jalur penambah, bukan bahwa seluruh kecocokan otomatis maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi satu jalur O(|V||E|) vs Hopcroft-Karp O(√|V||E|)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pencarian augmentasi satu per satu dengan pengelompokan jalur terpendek oleh Hopcroft–Karp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membedakan batas waktu algoritma augmentasi berulang dan algoritma Hopcroft–Karp pada graf bipartit. Kompleksitas dinyatakan terhadap jumlah simpul |V| dan sisi |E|.</p>
  <h4>Poin bahasan</h4><p>Pencarian satu jalur augmentasi dengan penelusuran graf memerlukan O(|E|), dan paling banyak O(|V|) augmentasi, sehingga batas keseluruhannya O(|V||E|). Hopcroft–Karp mencari sejumlah jalur penambah terpendek yang saling lepas simpul pada tiap fase dan berjalan dalam O(√|V||E|).</p>
  <h4>Definisi &amp; notasi</h4><p>|V| menyatakan banyak simpul dan |E| banyak sisi; notasi O menyatakan batas atas asimtotik. Kompleksitas Hopcroft–Karp ditulis O(√|V||E|), yakni hasil kali √|V| dengan |E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metode satu jalur, ulangi pencarian berbiaya O(|E|) dan augmentasi sampai tidak ada jalur, dengan jumlah augmentasi paling banyak ⌊|V|/2⌋. Hopcroft–Karp membangun lapisan jarak, menemukan jalur terpendek secara serentak, lalu mengulang fase hingga tak ada jalur penambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |V|=100 dan |E|=300, batas metode satu jalur adalah O(30.000), sedangkan bentuk ekspresi Hopcroft–Karp adalah O(10×300)=O(3.000). Latihan meminta perbandingan bentuk batas tersebut tanpa menyimpulkan waktu aktual hanya dari notasi asimtotik.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini untuk pencocokan maksimum pada graf bipartit tak berbobot. Algoritma Hungarian untuk penugasan berbobot termasuk cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Hopcroft–Karp mempercepat pencocokan maksimum dengan mengaugmentasi banyak jalur terpendek dalam satu fase. Sumber: Cormen dkk. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>O(|E|) adalah biaya satu pencarian, bukan batas total metode augmentasi berulang. Jangan menulis O(√|V|+|E|) sebagai kompleksitas Hopcroft–Karp.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Teorema Hall (Syarat Pernikahan)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keberadaan kecocokan yang menutup seluruh simpul pada satu bagian graf bipartit melalui lingkungan, defisiensi, dan sistem perwakilan berbeda. Teorema Hall menjadi dasar analisis kelayakan penugasan tak berbobot.</p>
  <details>
  <summary><h3>A. Definisi N(S) dan syarat ∀S⊆A |N(S)|≥|S|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan syarat Hall untuk kecocokan yang menutup seluruh bagian A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung lingkungan N(S) untuk setiap subset S⊆A dan memeriksa syarat Hall. Contoh menggunakan graf bipartit dengan tiga simpul pada tiap bagian.</p>
  <h4>Poin bahasan</h4><p>Untuk A={a₁,a₂,a₃}, B={b₁,b₂,b₃}, dan E={a₁b₁,a₁b₂,a₂b₂,a₂b₃,a₃b₂,a₃b₃}, lingkungan {a₁,a₂} adalah {b₁,b₂,b₃}, berukuran 3. Semua subset S⊆A memenuhi |N(S)|≥|S|, dan kecocokan sempurna ialah {a₁b₁,a₂b₂,a₃b₃}.</p>
  <h4>Definisi &amp; notasi</h4><p>N(S)={b∈B: terdapat a∈S dengan ab∈E} adalah himpunan tetangga S di B. Teorema Hall menyatakan graf bipartit memiliki kecocokan yang menutup A jika dan hanya jika untuk setiap S⊆A berlaku |N(S)|≥|S|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketaksamaan untuk semua subset S, termasuk S=∅ dan S=A, atau gunakan argumen struktural yang membuktikan ketaksamaan serentak. Jika |A|=|B|, kecocokan yang menutup A juga menutup B dan karenanya sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A={a₁,a₂,a₃}, B={b₁,b₂}, dan E={a₁b₁,a₂b₁,a₃b₂}, ambil S={a₁,a₂}; N(S)={b₁}, sehingga 1&lt;2 dan kecocokan yang menutup A mustahil. Latihan meminta menemukan subset pelanggar lain jika ada dan menghitung ukuran maksimum kecocokannya, yaitu 2.</p>
  <h4>Batas Cakupan</h4><p>Syarat Hall di sini dipakai untuk menutup bagian A, bukan untuk membahas semua bentuk kecocokan berbobot. Penugasan berbobot dan algoritma Hungarian berada di cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Teorema Hall memberikan karakterisasi lingkungan yang setara dengan keberadaan kecocokan yang menutup A. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya S=A tidak cukup; subset kecil dapat melanggar syarat meskipun lingkungan seluruh A tampak besar. Kecocokan yang menutup A tidak disebut sempurna jika |A|≠|B| dan masih ada simpul B yang bebas.</p>
  </details>
  <details>
  <summary><h3>B. Bukti konstruktif via pohon bergantian buntu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan kegagalan pencarian jalur penambah dengan subset yang melanggar syarat Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membangun saksi kegagalan Hall dari pencarian bergantian yang tidak mencapai simpul B bebas. Contoh menghitung ukuran himpunan akar dan lingkungan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Misalkan pencarian berakar pada simpul A bebas dan menjangkau himpunan X⊆A serta Y⊆B tanpa mencapai B bebas. Setiap simpul Y tertutup oleh M dan pasangannya berada di X, sedangkan setiap tetangga X berada di Y.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon bergantian buntu ialah pohon pencarian yang tidak menemukan simpul B bebas meskipun semua sisi yang diizinkan telah ditelusuri. Karena akar A bebas, pasangan M memberi bijeksi antara Y dan X∖{akar}, sehingga |X|=|Y|+1 dan N(X)=Y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari |X|=|Y|+1 dan N(X)=Y diperoleh |N(X)|=|X|−1, sehingga syarat Hall gagal. Sebaliknya, kegagalan Hall untuk suatu S memaksa setiap kecocokan menutup paling banyak |N(S)| anggota S, sehingga tidak dapat menutup seluruh A.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil A={a₁,a₂,a₃}, B={b₁,b₂}, dan E={a₁b₁,a₂b₁,a₃b₂}, dengan M={a₃b₂}; akar bebas a₁ dan a₂ menjangkau Y={b₁} serta X={a₁,a₂}. Maka N(X)={b₁}, |X|=2, |N(X)|=1, dan pohon buntu menghasilkan saksi Hall.</p>
  <h4>Batas Cakupan</h4><p>Bukti dibatasi pada struktur bipartit dan pencarian bergantian untuk kecocokan. Tidak dibahas pohon pencarian sebagai materi BFS atau DFS umum.</p>
  <h4>Keterkaitan</h4><p>Pohon buntu menjelaskan secara konstruktif mengapa kegagalan augmentasi menghasilkan defisiensi lingkungan. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Dalam argumen |X|=|Y|+1, akar bebas tidak memiliki pasangan, sehingga |X| bukan |Y|. Kesimpulan N(X)=Y memerlukan penelusuran tuntas atas semua sisi bukan-M dari simpul X.</p>
  </details>
  <details>
  <summary><h3>C. Uji bertingkat berdasar |S| dan syarat cukup δ(A)≥Δ(B)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pemeriksaan subset menurut ukuran dengan syarat derajat yang cukup untuk menjamin Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengelompokkan pengujian Hall berdasarkan kardinalitas subset dan membuktikan syarat cukup berbasis derajat. Contoh menunjukkan mengapa syarat derajat tidak wajib bagi keberadaan kecocokan sempurna.</p>
  <h4>Poin bahasan</h4><p>Untuk subset berukuran 1, 2, hingga |A|, uji Hall mencari lingkungan yang terlalu kecil; pengelompokan ini membantu menyusun pemeriksaan pada graf kecil. Jika δ(A)≥Δ(B) dan δ(A)&gt;0, setiap sisi yang keluar dari S memberi batas |S|δ(A)≤|N(S)|Δ(B), sehingga |N(S)|≥|S|.</p>
  <h4>Definisi &amp; notasi</h4><p>δ(A)=min{deg(a):a∈A} dan Δ(B)=max{deg(b):b∈B}, dengan derajat dihitung pada graf bipartit yang sama. Ketaksamaan δ(A)≥Δ(B) adalah syarat cukup Hall, bukan syarat perlu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung derajat minimum pada A dan maksimum pada B, lalu gunakan hitungan sisi antara S dan N(S) untuk memperoleh |S|δ(A)≤e(S,N(S))≤|N(S)|Δ(B). Jika δ(A)=0, syarat Hall gagal untuk singleton simpul terisolasi di A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lengkap K₂,₃ dengan |A|=2 dan |B|=3, δ(A)=3 serta Δ(B)=2, sehingga syarat cukup berlaku dan Hall menjamin kecocokan yang menutup A. Pada graf dengan sisi a₁b₁, a₂b₂, δ(A)=Δ(B)=1 dan kecocokan sempurna ada; latihan membandingkan kedua contoh dengan graf lintasan a₁-b₁-a₂-b₂, yang memiliki kecocokan sempurna tetapi δ(A)=1&lt;Δ(B)=2.</p>
  <h4>Batas Cakupan</h4><p>Uji bertingkat dijelaskan sebagai cara memeriksa subset pada contoh berukuran kecil, bukan algoritma polinomial untuk mendaftar seluruh subset. Syarat derajat hanya memberikan jaminan cukup dan tidak menggantikan teorema Hall.</p>
  <h4>Keterkaitan</h4><p>Hitungan derajat memberi kondisi ringkas yang mengimplikasikan ketaksamaan lingkungan Hall. Sumber: Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan membalik implikasi dan menganggap δ(A)&lt;Δ(B) berarti tidak ada kecocokan sempurna. Perhitungan jumlah sisi harus memakai batas atas Δ(B) pada setiap simpul di N(S), bukan pada seluruh B tanpa alasan.</p>
  </details>
  <details>
  <summary><h3>D. Defisiensi Hall dan rumus Ore ν(G)=|A|-d(A)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengukur kekurangan terbesar lingkungan Hall dan menghubungkannya dengan ukuran kecocokan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung defisiensi Hall dan menggunakan rumus Ore untuk memperoleh ukuran kecocokan maksimum. Contoh memakai subset dengan lingkungan yang lebih kecil daripada dirinya.</p>
  <h4>Poin bahasan</h4><p>Definisikan d(A)=max<sub>S⊆A</sub>(|S|−|N(S)|), yang selalu sekurang-kurangnya 0 karena S=∅ memberi nilai 0. Teorema Ore menyatakan ν(G)=|A|−d(A), dengan ν(G) ukuran kecocokan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Defisiensi suatu subset S adalah |S|−|N(S)|, sedangkan d(A) adalah defisiensi maksimum atas semua subset A. Jika d(A)=0, syarat Hall berlaku dan ada kecocokan yang menutup A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap S, paling banyak |N(S)| simpul S dapat dicocokkan, sehingga kecocokan meninggalkan sedikitnya |S|−|N(S)| simpul A bebas. Rumus Ore menyatakan batas tersebut tajam: ν(G)=|A|−max<sub>S⊆A</sub>(|S|−|N(S)|).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil A={a₁,a₂,a₃}, B={b₁,b₂}, dan E={a₁b₁,a₂b₁,a₃b₂}; untuk S={a₁,a₂}, defisiensinya 2−1=1, sedangkan untuk A defisiensinya 3−2=1. Maka d(A)=1 dan ν(G)=3−1=2, dicapai oleh {a₁b₁,a₃b₂}.</p>
  <h4>Batas Cakupan</h4><p>Rumus digunakan untuk ukuran kecocokan maksimum graf bipartit tanpa bobot. Pembuktian lengkap teorema Ore tidak diperluas ke formulasi umum yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Defisiensi merangkum semua pelanggaran Hall menjadi satu bilangan yang mengukur banyak simpul A yang tak terhindarkan bebas. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai minimum atas |S|−|N(S)|; yang diperlukan adalah maksimum, dengan nilai minimal 0. Nilai d(A) adalah jumlah minimum simpul A yang tidak tertutup, bukan jumlah seluruh simpul bebas pada kedua bagian.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Sistem Perwakilan Berbeda SDR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan sistem perwakilan berbeda sebagai kecocokan yang menutup himpunan objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengubah keluarga himpunan menjadi graf bipartit dan memakai Hall untuk memutuskan apakah perwakilan berbeda dapat dipilih. Contoh menggunakan tiga kelompok pilihan dengan unsur bernama konkret.</p>
  <h4>Poin bahasan</h4><p>Misalkan F₁={p,q}, F₂={q,r}, dan F₃={p,r}; pilih satu unsur dari setiap himpunan tanpa pengulangan. Penetapan p untuk F₁, q untuk F₂, dan r untuk F₃ merupakan sistem perwakilan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem perwakilan berbeda (SDR) bagi keluarga (Fᵢ) adalah pilihan xᵢ∈Fᵢ dengan xᵢ≠xⱼ untuk i≠j. Bentuk graf bipartit dengan A={F₁,…,Fₙ}, B=⋃Fᵢ, dan sisi Fᵢx tepat ketika x∈Fᵢ; SDR setara dengan kecocokan yang menutup A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji Hall pada keluarga menyatakan |⋃<sub>i∈I</sub>Fᵢ|≥|I| untuk setiap indeks I⊆{1,…,n}. Jika syarat berlaku, kecocokan yang menutup A menentukan satu unsur berbeda bagi setiap himpunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F₁={p,q}, F₂={q,r}, F₃={p,r}, setiap satu himpunan memiliki gabungan berukuran 2, setiap pasangan memiliki gabungan berukuran 3, dan ketiganya memiliki gabungan {p,q,r} berukuran 3. Ubah F₃ menjadi {p,q}; untuk I={1,2,3}, gabungannya tetap berukuran 3, sehingga latihan meminta memeriksa seluruh subset indeks dan menemukan SDR yang sah.</p>
  <h4>Batas Cakupan</h4><p>SDR dibahas sebagai model penugasan tak berbobot dengan pilihan yang boleh atau tidak boleh dilakukan. Nilai preferensi, biaya, dan penugasan berbobot tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Kesetaraan SDR dan kecocokan yang menutup A menerapkan teorema Hall pada masalah pemilihan perwakilan. Sumber: Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Memiliki gabungan seluruh keluarga yang cukup besar saja tidak menjamin SDR; semua subkeluarga harus memenuhi syarat Hall. Unsur yang sama tidak boleh dipakai sebagai perwakilan bagi dua himpunan berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kecocokan dan Pemodelan Penugasan Tak Berbobot</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan kelayakan penugasan tak berbobot sebagai kecocokan pada graf bipartit dan menggunakan struktur kecocokan untuk menguji kapasitas, hambatan, keunikan, serta syarat pasangan. Penugasan berbobot dan algoritma Hungarian tidak dibahas.</p>
  <details>
  <summary><h3>A. Kode syarat kelayakan ke matriks 0/1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerjemahkan kelayakan pekerja–tugas menjadi sisi graf secara dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk matriks insidensi kelayakan yang tepat dari daftar syarat penugasan. Pembaca dapat mengubah matriks tersebut menjadi graf bipartit tanpa menambahkan pasangan yang tidak layak.</p>
  <h4>Poin bahasan</h4><p>Misalkan pekerja \(W=\{w_1,w_2,w_3\}\) dan tugas \(T=\{t_1,t_2\}\), dengan pasangan layak \((w_1,t_1),(w_1,t_2),(w_2,t_1),(w_3,t_2)\). Matriks baris-pekerja dan kolom-tugas ialah \(\begin{pmatrix}1&1\\1&0\\0&1\end{pmatrix}\), sehingga graf memiliki 5 simpul dan 4 sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Entri \(m_{ij}=1\) berarti pekerja \(w_i\) layak mengerjakan tugas \(t_j\), sedangkan \(m_{ij}=0\) berarti pasangan itu tidak layak. Sisi \(w_it_j\) ada tepat ketika \(m_{ij}=1\), sehingga himpunan sisi merupakan himpunan pasangan layak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun satu baris untuk setiap pekerja dan satu kolom untuk setiap tugas, lalu tetapkan entri berdasarkan aturan kelayakan yang diberikan. Jumlah sisi ialah \(|E|=\sum_i\sum_j m_{ij}\); pada contoh, jumlahnya \(1+1+1+0+0+1=4\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh, \(M=\{w_1t_1,w_3t_2\}\) adalah kecocokan berukuran 2 dan menugaskan dua tugas berbeda kepada dua pekerja berbeda. Latihan: tambahkan aturan bahwa \(w_2\) juga layak untuk \(t_2\), lalu hitung jumlah sisi baru dan berikan kecocokan yang menutup kedua tugas.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan satu penugasan per pekerja dan satu pekerja per tugas, tanpa skor preferensi atau biaya. Kapasitas lebih dari satu ditangani melalui kloning simpul pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Matriks 0/1 merepresentasikan graf bipartit dengan sisi sebagai pasangan lintas bagian yang layak. Sumber: Rosen (2012), Ch. 10.2 dan 10.3.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan angka 0 sebagai pasangan yang belum diperiksa dapat membuat graf memuat sisi fiktif. Menghitung baris atau kolom sebagai sisi juga keliru karena setiap sisi mewakili satu entri bernilai 1.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas pekerja &gt;1 via kloning simpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengubah kapasitas pekerja seragam atau terbatas menjadi persoalan kecocokan biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mewakili pekerja berkapasitas lebih dari satu tanpa mengizinkan tugas yang sama diberikan dua kali. Pembaca dapat menjelaskan batas interpretasi hasil kecocokan pada graf hasil kloning.</p>
  <h4>Poin bahasan</h4><p>Ambil pekerja \(w_1,w_2\), tugas \(t_1,t_2,t_3\), dan sisi \(w_1t_1,w_1t_2,w_1t_3,w_2t_2\), dengan kapasitas \(c(w_1)=2\) dan \(c(w_2)=1\). Ganti \(w_1\) dengan dua salinan \(w_1^{(1)},w_1^{(2)}\), masing-masing terhubung ke \(t_1,t_2,t_3\), sedangkan \(w_2\) tetap terhubung hanya ke \(t_2\).</p>
  <h4>Definisi &amp; notasi</h4><p>Kloning pekerja \(w\) berkapasitas \(c(w)\) membuat \(c(w)\) simpul salinan dengan lingkungan ketetanggaan yang sama. Graf hasilnya memiliki 4 simpul di sisi pekerja, 3 simpul tugas, dan 7 sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi asal \(wt\), hubungkan \(t\) ke seluruh \(c(w)\) salinan \(w\), lalu cari kecocokan pada graf baru. Kecocokan \(\{w_1^{(1)}t_1,w_1^{(2)}t_3,w_2t_2\}\) berukuran 3 dan memenuhi kapasitas asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga tugas pada contoh dapat terisi karena setiap tugas dipasangkan ke satu salinan atau pekerja yang berbeda. Latihan: hapus sisi \(w_2t_2\) dan tentukan apakah masih ada kecocokan berukuran 3, dengan memeriksa bahwa \(w_1\) hanya memiliki kapasitas 2.</p>
  <h4>Batas Cakupan</h4><p>Kloning menangani kapasitas sisi pekerja yang berupa bilangan bulat positif dalam model penugasan tak berbobot. Kendala gabungan, biaya, dan preferensi tidak otomatis terwakili hanya dengan menggandakan simpul.</p>
  <h4>Keterkaitan</h4><p>Kecocokan pada graf kloning merepresentasikan penugasan dengan kapasitas simpul melalui salinan yang saling tidak dapat dipakai lebih dari sekali. Sumber: Cormen et al. (2022), Ch. 25.1; Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan hanya satu salinan ke setiap tugas yang layak dapat mengurangi pilihan secara keliru. Sebaliknya, menghitung satu tugas sebagai terpasangkan ke dua salinan melanggar syarat kecocokan karena simpul tugas hanya boleh bersisian dengan satu sisi terpilih.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis titik leher botol dengan Hall violator \(S\)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menemukan himpunan pekerja yang pilihan tugas kolektifnya tidak cukup untuk memenuhi semua pekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan ketaksamaan Hall untuk mendiagnosis kegagalan penugasan yang menutup seluruh sisi pekerja. Pembaca dapat menyatakan defisiensi sebagai ukuran kuantitatif kekurangan pilihan.</p>
  <h4>Poin bahasan</h4><p>Ambil \(A=\{a_1,a_2,a_3\}\), \(B=\{b_1,b_2,b_3\}\), dan \(E=\{a_1b_1,a_1b_2,a_2b_1,a_3b_1\}\). Untuk \(S=\{a_2,a_3\}\), lingkungan \(N(S)=\{b_1\}\), sehingga \(|S|=2&gt;1=|N(S)|\).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan \(S\subseteq A\) disebut pelanggar Hall jika \(|N(S)|&lt;|S|\), dan defisiensinya ialah \(|S|-|N(S)|\). Pada contoh, defisiensi \(S\) bernilai 1, sehingga paling sedikit satu simpul dari \(S\) tidak dapat dipasangkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji syarat Hall \(|N(S)|\ge |S|\) untuk setiap \(S\subseteq A\) ketika menuntut kecocokan yang menutup seluruh \(A\). Himpunan pelanggar pada contoh membuktikan tidak ada kecocokan yang menutup \(A\), meskipun \(\{a_1b_2,a_2b_1\}\) berukuran 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena \(a_2\) dan \(a_3\) sama-sama hanya memiliki tetangga \(b_1\), keduanya berebut satu tugas dan satu saja dapat terpasangkan. Latihan: tambahkan sisi \(a_3b_3\), lalu uji apakah \(S=\{a_2,a_3\}\) masih menjadi pelanggar Hall.</p>
  <h4>Batas Cakupan</h4><p>Uji Hall menyatakan keberadaan kecocokan yang menutup satu bagian bipartisi, bukan bahwa setiap sisi atau setiap pasangan tertentu wajib dipakai. Pencarian semua himpunan \(S\) secara langsung dapat mahal, sehingga contoh ini menekankan diagnosis matematis, bukan algoritma umum.</p>
  <h4>Keterkaitan</h4><p>Teorema Hall mengkarakterisasi kecocokan yang menutup satu bagian graf bipartit melalui ukuran lingkungan setiap subset bagian tersebut. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya \(|N(A)|\ge |A|\) tidak cukup karena kegagalan dapat terjadi pada subset yang lebih kecil. Menghitung \(N(S)\) sebagai sisi yang menempel pada \(S\), alih-alih simpul tetangga yang berbeda, juga menghasilkan defisiensi yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Audit dua arah keunikan pekerja/tugas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memeriksa keunikan penugasan baik dari sisi pekerja maupun dari sisi tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kecocokan, kecocokan maksimum, dan kecocokan sempurna dalam audit penugasan. Pembaca dapat memeriksa bahwa tidak ada pekerja atau tugas yang muncul pada lebih dari satu pasangan terpilih.</p>
  <h4>Poin bahasan</h4><p>Untuk \(A=\{a_1,a_2,a_3\}\), \(B=\{b_1,b_2,b_3\}\), dan sisi \(a_ib_i\) untuk \(i=1,2,3\), himpunan \(M=\{a_1b_1,a_2b_2,a_3b_3\}\) adalah kecocokan sempurna. Sebaliknya, \(M'=\{a_1b_1,a_2b_2\}\) adalah kecocokan tetapi tidak sempurna karena \(a_3\) dan \(b_3\) tidak tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan ialah himpunan sisi yang tidak memiliki simpul ujung bersama, dan \(\nu(G)\) ialah ukuran kecocokan maksimum. Kecocokan sempurna menutup semua simpul, sedangkan kecocokan yang menutup seluruh \(A\) dapat tidak sempurna bila \(|A|\ne|B|\).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit dua arah dengan menghitung derajat setiap simpul pada subgraf yang hanya memuat sisi \(M\): semuanya harus paling besar 1. Untuk contoh, \(|M|=3=\nu(G)\) dan setiap simpul berderajat 1 dalam subgraf kecocokan, sedangkan \(|M'|=2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(M''=\{a_1b_1,a_1b_2\}\), maka \(M''\) bukan kecocokan karena \(a_1\) muncul dua kali, walaupun kedua tugas berbeda. Latihan: periksa apakah \(\{a_1b_1,a_2b_2\}\) sempurna pada graf contoh dan sebutkan simpul yang tidak tertutup.</p>
  <h4>Batas Cakupan</h4><p>Keunikan di sini berarti setiap pekerja dan tugas digunakan paling banyak sekali dalam satu solusi, bukan bahwa solusi maksimum hanya ada satu. Penghitungan banyaknya kecocokan maksimum bukan sasaran audit ini.</p>
  <h4>Keterkaitan</h4><p>Kecocokan maksimum tidak dapat diperbesar dengan menambahkan sisi lain, sedangkan kecocokan sempurna menutup seluruh simpul graf. Sumber: Rosen (2012), Ch. 10.3; Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kecocokan maksimum pasti sempurna mengabaikan kemungkinan ukuran bagian yang tidak seimbang atau pelanggaran Hall. Memeriksa hanya pekerja tanpa memeriksa tugas dapat melewatkan tugas yang terpasangkan ganda.</p>
  </details>
  <details>
  <summary><h3>E. Syarat pasangan wajib dan terlarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menerapkan aturan penugasan yang mewajibkan atau melarang pasangan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji konsistensi pasangan wajib terhadap syarat kecocokan dan menyaring pasangan terlarang dari graf. Pembaca dapat menentukan apakah penugasan yang memenuhi aturan masih menutup semua tugas.</p>
  <h4>Poin bahasan</h4><p>Ambil \(A=\{a_1,a_2\}\), \(B=\{b_1,b_2\}\), dan \(E=\{a_1b_1,a_1b_2,a_2b_1,a_2b_2\}\), yaitu \(K_{2,2}\). Jika \(a_1b_1\) wajib, sisa pilihan \(a_2b_2\) memberi kecocokan sempurna \(\{a_1b_1,a_2b_2\}\).</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi wajib \(e\) harus menjadi anggota kecocokan yang dicari, sedangkan sisi terlarang dihapus dari himpunan sisi sebelum pencarian. Dua sisi wajib yang bertemu pada simpul yang sama tidak dapat dipenuhi bersamaan dalam kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu sisi wajib \(e=ab\), kunci \(a\) dan \(b\), lalu cari kecocokan pada graf yang tersisa setelah \(a,b\) dan sisi insidennya dikeluarkan. Jika \(a_1b_1\) wajib dan \(a_2b_2\) terlarang, graf sisa hanya menyediakan \(a_2b_1\), sehingga penugasan tidak dapat menutup kedua pekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pasangan wajibnya \(a_1b_1\) dan \(a_1b_2\), aturan langsung mustahil dipenuhi karena kedua sisi berbagi simpul \(a_1\). Latihan: larang \(a_1b_1\) pada \(K_{2,2}\), lalu tuliskan satu kecocokan sempurna yang tersisa.</p>
  <h4>Batas Cakupan</h4><p>Aturan pasangan diperlakukan sebagai kendala logis pada sisi, tanpa bobot, prioritas, atau penalti. Banyak pasangan wajib yang saling tidak bertemu tetap memerlukan pemeriksaan apakah graf sisa memiliki kecocokan yang mencukupi.</p>
  <h4>Keterkaitan</h4><p>Penguncian sisi wajib mereduksi persoalan menjadi kecocokan pada graf yang simpul ujungnya telah digunakan, sedangkan larangan sisi menghapus pilihan dari graf. Sumber: Diestel (2017), Ch. 2.1; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sisi lain yang bersisian dengan simpul pasangan wajib tetap dipakai dapat membuat pekerja atau tugas terhitung dua kali. Menghapus sisi wajib tanpa mengunci kedua ujungnya juga tidak mempertahankan arti aturan wajib.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Kasus dan Dokumentasi Uji Kecocokan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan format dokumentasi graf bipartit dan menguji konsistensi data kecocokan melalui graf kanonik serta kasus batas. Untuk setiap graf, partisi A dan B dinyatakan secara eksplisit; d(A) berarti defisiensi Hall maksimum pada sisi A, yaitu max<sub>X⊆A</sub>(|X|−|N(X)|).</p>
  <details>
  <summary><h3>A. Kolom identitas graf |A|, |B|, |E|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan identitas minimum yang diperlukan untuk mengenali graf dan memeriksa ukuran data sebelum hasil kecocokan dicatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan rekaman identitas yang memungkinkan pembaca membangun kembali graf dari nama simpul, partisi, dan daftar sisi.</p>
  <h4>Poin bahasan</h4><p>Catat nama graf, himpunan simpul A dan B, jumlah simpul pada tiap bagian, serta daftar sisi E. Untuk P<sub>4</sub> dengan urutan simpul v<sub>1</sub>–v<sub>2</sub>–v<sub>3</sub>–v<sub>4</sub>, gunakan A={v<sub>1</sub>,v<sub>3</sub>}, B={v<sub>2</sub>,v<sub>4</sub>}, dan E={v<sub>1</sub>v<sub>2</sub>,v<sub>2</sub>v<sub>3</sub>,v<sub>3</sub>v<sub>4</sub>}; maka |A|=2, |B|=2, dan |E|=3.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bipartit G=(A∪B,E) memiliki A∩B=∅ dan setiap sisi menghubungkan satu simpul A dengan satu simpul B. |E| menghitung sisi berbeda, bukan jumlah simpul atau jumlah pasangan yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi |V(G)|=|A|+|B| dan pastikan setiap sisi tercatat tepat sekali sebagai pasangan a b dengan a∈A dan b∈B. Untuk P<sub>4</sub>, |V|=2+2=4 dan daftar sisi memuat tepat tiga pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P<sub>5</sub> dengan sisi v<sub>1</sub>v<sub>2</sub>, v<sub>2</sub>v<sub>3</sub>, v<sub>3</sub>v<sub>4</sub>, v<sub>4</sub>v<sub>5</sub>, ambil A={v<sub>1</sub>,v<sub>3</sub>,v<sub>5</sub>} dan B={v<sub>2</sub>,v<sub>4</sub>}. Isikan |A|=3, |B|=2, |E|=4; periksa bahwa tiap sisi menghubungkan bagian yang berlainan.</p>
  <h4>Batas Cakupan</h4><p>Identitas graf dibatasi pada graf bipartit sederhana dan tidak mencakup pencatatan matriks ketetanggaan sebagai format utama atau graf berarah.</p>
  <h4>Keterkaitan</h4><p>Format partisi dan pengenalan graf bipartit mendukung pengujian kecocokan pada bab ini. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung sisi dua kali karena menuliskan pasangan berurutan ab dan ba, atau memasukkan sisi yang kedua ujungnya berada pada bagian yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Kolom hasil ν, τ, d(A), Sempurna, M, U/S</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan kolom hasil dengan konvensi yang seragam agar ukuran kecocokan, penutup simpul, dan simpul yang tidak tertutup dapat dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat hasil uji kecocokan dengan makna matematis yang dapat diverifikasi langsung dari graf dan daftar sisi.</p>
  <h4>Poin bahasan</h4><p>ν(G) adalah ukuran kecocokan maksimum; τ(G) adalah ukuran penutup simpul minimum; d(A)=max<sub>X⊆A</sub>(|X|−|N(X)|). Kolom Sempurna bernilai Ya hanya jika suatu kecocokan menutup semua simpul. M mencatat sisi dalam kecocokan maksimum yang dipilih, sedangkan U/S mencatat simpul yang tidak tertutup pada sisi A dan B.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan M adalah himpunan sisi yang tidak memiliki ujung bersama. Penutup simpul menyentuh setiap sisi. Untuk graf bipartit, teorema König memberi ν(G)=τ(G). Kecocokan sempurna menutup seluruh V(G), sehingga hanya mungkin jika |A|=|B|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |M| dan pastikan sisi-sisinya saling lepas pada simpul; cari penutup simpul terkecil dan bandingkan τ dengan ν. Hitung d(A) dengan memeriksa semua X⊆A. Jika d(A)=0, syarat Hall terpenuhi untuk menjenuhkan A; jika d(A)&gt;0, kecocokan yang menjenuhkan A tidak ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P<sub>5</sub> di Subbab A, pilih M={v<sub>1</sub>v<sub>2</sub>,v<sub>3</sub>v<sub>4</sub>}. Maka ν=2, penutup {v<sub>2</sub>,v<sub>4</sub>} berukuran τ=2, d(A)=1 karena X=A memiliki |X|=3 dan |N(X)|=2, Sempurna=Tidak, serta U/S={v<sub>5</sub>}.</p>
  <h4>Batas Cakupan</h4><p>Kolom U/S merujuk pada simpul tak tertutup oleh M yang dicatat, bukan pada komplemen himpunan penutup simpul. Kolom ini tidak menggantikan daftar sisi M.</p>
  <h4>Keterkaitan</h4><p>Kesetaraan ν=τ dan syarat Hall menjadi pemeriksaan utama pada tabel hasil. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut kecocokan yang menjenuhkan bagian lebih kecil sebagai kecocokan sempurna jika masih ada simpul pada bagian lain yang tidak tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Tabel penuh 6 graf kanonik P<sub>4</sub>, P<sub>5</sub>, C<sub>4</sub>, C<sub>6</sub>, K<sub>2,4</sub>, G<sub>H</sub></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan enam graf bipartit dengan partisi eksplisit dan seluruh kolom identitas serta hasil yang telah diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan tabel acuan untuk menguji apakah ukuran kecocokan, penutup, defisiensi, dan simpul tak tertutup konsisten dengan graf yang didokumentasikan.</p>
  <h4>Poin bahasan</h4><p>Dalam tabel, M adalah satu kecocokan maksimum yang dipilih; U/S adalah simpul tak tertutup. Untuk G<sub>H</sub>, tetapkan A={a<sub>1</sub>,a<sub>2</sub>,a<sub>3</sub>}, B={b<sub>1</sub>,b<sub>2</sub>,b<sub>3</sub>}, dan E={a<sub>1</sub>b<sub>1</sub>,a<sub>2</sub>b<sub>1</sub>,a<sub>3</sub>b<sub>2</sub>,a<sub>3</sub>b<sub>3</sub>}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk siklus, simpul ditulis berurutan mengelilingi siklus. Pada K<sub>2,4</sub>, A={a<sub>1</sub>,a<sub>2</sub>} dan B={b<sub>1</sub>,b<sub>2</sub>,b<sub>3</sub>,b<sub>4</sub>}; semua delapan pasangan a<sub>i</sub>b<sub>j</sub> merupakan sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel mencatat ukuran M sebagai ν, penutup minimum sebagai τ, dan d(A) menurut definisi pada Subbab B. Sempurna bernilai Ya hanya bila M menutup seluruh simpul graf.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C<sub>4</sub>, gunakan A={v<sub>1</sub>,v<sub>3</sub>}, B={v<sub>2</sub>,v<sub>4</sub>}, dan sisi v<sub>1</sub>v<sub>2</sub>, v<sub>2</sub>v<sub>3</sub>, v<sub>3</sub>v<sub>4</sub>, v<sub>4</sub>v<sub>1</sub>. Isian lengkap berikut memakai pasangan simpul pada M dan U/S:
  <table>
  <thead><tr><th>Graf</th><th>|A|</th><th>|B|</th><th>|E|</th><th>ν</th><th>τ</th><th>d(A)</th><th>Sempurna</th><th>M</th><th>U/S</th></tr></thead>
  <tbody>
  <tr><td>P<sub>4</sub></td><td>2</td><td>2</td><td>3</td><td>2</td><td>2</td><td>0</td><td>Ya</td><td>{v<sub>1</sub>v<sub>2</sub>,v<sub>3</sub>v<sub>4</sub>}</td><td>∅</td></tr>
  <tr><td>P<sub>5</sub></td><td>3</td><td>2</td><td>4</td><td>2</td><td>2</td><td>1</td><td>Tidak</td><td>{v<sub>1</sub>v<sub>2</sub>,v<sub>3</sub>v<sub>4</sub>}</td><td>{v<sub>5</sub>}</td></tr>
  <tr><td>C<sub>4</sub></td><td>2</td><td>2</td><td>4</td><td>2</td><td>2</td><td>0</td><td>Ya</td><td>{v<sub>1</sub>v<sub>2</sub>,v<sub>3</sub>v<sub>4</sub>}</td><td>∅</td></tr>
  <tr><td>C<sub>6</sub></td><td>3</td><td>3</td><td>6</td><td>3</td><td>3</td><td>0</td><td>Ya</td><td>{v<sub>1</sub>v<sub>2</sub>,v<sub>3</sub>v<sub>4</sub>,v<sub>5</sub>v<sub>6</sub>}</td><td>∅</td></tr>
  <tr><td>K<sub>2,4</sub></td><td>2</td><td>4</td><td>8</td><td>2</td><td>2</td><td>0</td><td>Tidak</td><td>{a<sub>1</sub>b<sub>1</sub>,a<sub>2</sub>b<sub>2</sub>}</td><td>{b<sub>3</sub>,b<sub>4</sub>}</td></tr>
  <tr><td>G<sub>H</sub></td><td>3</td><td>3</td><td>4</td><td>2</td><td>2</td><td>1</td><td>Tidak</td><td>{a<sub>1</sub>b<sub>1</sub>,a<sub>3</sub>b<sub>2</sub>}</td><td>{a<sub>2</sub>,b<sub>3</sub>}</td></tr>
  </tbody>
  </table>
  <p>Untuk G<sub>H</sub>, X={a<sub>1</sub>,a<sub>2</sub>} memiliki N(X)={b<sub>1</sub>}, sehingga d(A)≥1; seluruh A memiliki tiga tetangga, sehingga defisiensi maksimum tepat 1.</p>
  <h4>Batas Cakupan</h4><p>Tabel ini hanya menetapkan satu kecocokan maksimum dan satu penutup minimum yang sah per graf; tabel tidak menginventarisasi seluruh kecocokan yang mungkin.</p>
  <h4>Keterkaitan</h4><p>Contoh jalur, siklus, dan graf bipartit lengkap menguji definisi kecocokan serta kriteria Hall dan König. Sumber: Diestel (2017), Ch. 2.1, 5.3; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan G<sub>H</sub> memiliki kecocokan sempurna hanya karena |A|=|B|; simpul a<sub>1</sub> dan a<sub>2</sub> hanya bertetangga dengan b<sub>1</sub>, sehingga keduanya tidak dapat dipasangkan sekaligus.</p>
  </details>
  <details>
  <summary><h3>D. Cek konsistensi aritmetis antar kolom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan silang aritmetis untuk menemukan salah hitung atau ketidaksesuaian antara identitas graf dan hasil kecocokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap baris tabel memenuhi batas ukuran dan teorema yang berlaku bagi graf bipartit.</p>
  <h4>Poin bahasan</h4><p>Bandingkan jumlah simpul, jumlah sisi, ν, τ, d(A), serta banyaknya simpul dalam U/S. Pemeriksaan ini juga membedakan kecocokan yang menjenuhkan satu bagian dari kecocokan sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kecocokan M, jumlah simpul tak tertutup adalah |A|+|B|−2|M|. Selalu berlaku ν≤min(|A|,|B|), ν=τ pada graf bipartit, dan d(A)≤|A|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa |E| tidak melebihi |A||B|, bahwa τ=ν, dan bahwa |U/S|=|A|+|B|−2ν. Bila d(A)&gt;0, cek bahwa ν&lt;|A|; bila d(A)=0, teorema Hall menjamin adanya kecocokan yang menjenuhkan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K<sub>2,4</sub>, 8≤2·4, ν=τ=2, dan |U/S|=2+4−2·2=2; dua simpul tak tertutup pada tabel ialah b<sub>3</sub> dan b<sub>4</sub>. Pada G<sub>H</sub>, 4≤3·3, ν=τ=2, |U/S|=6−4=2, dan d(A)=1 menghalangi kecocokan yang menjenuhkan ketiga simpul A.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini menguji konsistensi nilai, tetapi tidak menggantikan pembuktian bahwa suatu M benar-benar maksimum; optimalitas harus ditetapkan melalui teorema atau argumen kecocokan.</p>
  <h4>Keterkaitan</h4><p>Kesetaraan ukuran kecocokan maksimum dan penutup minimum serta kriteria Hall memberi pemeriksaan silang pada data. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai rumus |U/S|=|V|−ν; setiap sisi dalam kecocokan menutup dua simpul, sehingga rumus yang benar memuat 2ν.</p>
  </details>
  <details>
  <summary><h3>E. Kasus batas kosong/K<sub>1</sub>/K<sub>2</sub> dan perbandingan M<sub>greedy</sub> vs M*</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan perilaku tabel pada graf sangat kecil dan menunjukkan bahwa pilihan lokal greedy tidak selalu menghasilkan kecocokan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah konvensi yang keliru pada graf tanpa simpul atau dengan satu sisi, serta membedakan hasil greedy dari nilai optimum.</p>
  <h4>Poin bahasan</h4><p>Untuk graf kosong, gunakan A=B=∅ dan E=∅. Untuk K<sub>1</sub>, tetapkan A={x}, B=∅, E=∅. Untuk K<sub>2</sub>, tetapkan A={x}, B={y}, E={xy}. Nilai M<sub>greedy</sub> bergantung pada urutan pemrosesan sisi, sedangkan M* menyatakan kecocokan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan kosong memiliki ukuran 0. Graf kosong dan K<sub>1</sub> memiliki ν=τ=0; K<sub>2</sub> memiliki ν=τ=1. Kecocokan sempurna pada graf kosong menutup semua simpul secara vakum, sedangkan K<sub>1</sub> tidak memiliki kecocokan sempurna karena satu simpulnya terisolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ν≤min(|A|,|B|) dan hitung simpul tak tertutup sebagai |A|+|B|−2ν. Pada graf kosong, K<sub>1</sub>, dan K<sub>2</sub>, nilai berurutan ν adalah 0, 0, dan 1; nilai d(A) adalah 0, 1, dan 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil A={x,y}, B={1,2}, dan E={x1,x2,y1}. Jika greedy memproses x1 lebih dahulu, M<sub>greedy</sub>={x1} berukuran 1. Namun M*={x2,y1} berukuran 2, sehingga greedy tersebut tidak maksimum. Tugas latihan: tukar urutan pemrosesan menjadi y1, x1, x2 dan catat ukuran kecocokan greedy yang terbentuk.</p>
  <h4>Batas Cakupan</h4><p>Contoh greedy hanya menunjukkan ketergantungan pada urutan dan tidak membahas jaminan aproksimasi atau implementasi algoritma maksimum. Graf K<sub>1</sub> dipandang sebagai graf bipartit dengan satu bagian kosong.</p>
  <h4>Keterkaitan</h4><p>Kasus kecil menguji definisi kecocokan, sedangkan pembandingan dengan optimum menegaskan perlunya prosedur penambah untuk memperoleh kecocokan maksimum. Sumber: Cormen et al. (2022), Ch. 20.2; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kecocokan maksimal, yang tidak dapat diperbesar dengan menambahkan satu sisi, dengan kecocokan maksimum, yang berukuran terbesar di antara semua kecocokan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Graf Dua Sisi dan Kecocokan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan dalam menghitung kecocokan, menerapkan syarat Hall, dan menggunakan teorema graf bipartit. Contoh konkret dipakai untuk membedakan fakta yang benar dari kesimpulan yang tidak sah.</p>
  <details>
  <summary><h3>A. Menghitung |E| bukan |M|</h3></summary>
  <p><strong>Catatan:</strong> Banyak sisi graf tidak sama dengan ukuran suatu kecocokan. Contoh bintang menunjukkan bahwa banyak sisi bahkan dapat jauh melebihi kecocokan maksimumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa membedakan jumlah sisi |E| dari ukuran kecocokan |M|. Mahasiswa menentukan kecocokan maksimum pada contoh graf kecil.</p>
  <h4>Poin bahasan</h4><p>Pada K₁,₃ dengan pusat u dan daun a, b, c, terdapat tiga sisi ua, ub, uc. Setiap dua sisi berbagi u, sehingga kecocokan maksimum berukuran satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan M ⊆ E adalah himpunan sisi yang tidak memiliki simpul ujung bersama. Ukuran kecocokan ialah |M|, sedangkan ν(G) menyatakan ukuran kecocokan maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung |M|, hitung sisi yang benar-benar dipilih, bukan semua sisi graf. Periksa setiap pasangan sisi pilihan untuk memastikan keduanya tidak berbagi simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K₁,₃, |E|=3, tetapi ν(G)=1 karena hanya satu daun dapat dipasangkan dengan u. Latihan: tentukan |E| dan ν(G) untuk lintasan a–b–c–d; jawabannya |E|=3 dan ν(G)=2.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penghitungan ukuran kecocokan pada graf kecil. Algoritme pencarian kecocokan umum dan analisis kompleksitasnya berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Perbedaan antara sisi graf dan kecocokan menjadi dasar pembahasan matching. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menyebut tiga sisi K₁,₃ sebagai kecocokan berukuran tiga mengabaikan simpul pusat yang dipakai berulang. Kecocokan harus memenuhi syarat ketakberirisan pada semua simpul ujungnya.</p>
  </details>
  <details>
  <summary><h3>B. Lupa Menandai Simpul Terpakai</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan sisi tanpa menandai kedua simpul ujung dapat menghasilkan himpunan yang bukan kecocokan. Pemeriksaan simpul terpakai mencegah konflik tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa menguji validitas himpunan sisi pilihan sebagai kecocokan. Mahasiswa menandai simpul yang telah digunakan setelah setiap pemilihan sisi.</p>
  <h4>Poin bahasan</h4><p>Pada graf dengan sisi ab, ac, bd, cd, himpunan {ab, ac} bukan kecocokan karena kedua sisi memakai a. Sebaliknya, {ab, cd} adalah kecocokan berukuran dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul terpakai oleh M jika menjadi ujung suatu sisi di M. Setiap simpul boleh menjadi ujung paling banyak satu sisi dalam kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memilih sisi xy, tandai x dan y sebagai terpakai lalu tolak setiap sisi lain yang bersisian dengan x atau y. Untuk memvalidasi M, pastikan tidak ada dua sisi M yang memiliki ujung bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf tersebut, {ab, cd} menutup simpul a, b, c, d tepat satu kali dan merupakan kecocokan sempurna. Latihan: uji {ac, bd}; hasilnya juga kecocokan sempurna karena ujung-ujungnya berbeda.</p>
  <h4>Batas Cakupan</h4><p>Penandaan simpul di sini dipakai untuk pemeriksaan manual kecocokan. Pelacakan simpul dalam penelusuran graf umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Syarat bahwa sisi-sisi kecocokan tidak berbagi ujung menentukan validitas setiap jawaban. Sumber: Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua sisi yang berbeda pasti dapat dipilih bersama adalah keliru. Sisi ab dan ac berbeda, tetapi berbagi simpul a.</p>
  </details>
  <details>
  <summary><h3>C. Hanya Uji Hall di |S|=1 dan S=A</h3></summary>
  <p><strong>Catatan:</strong> Uji pada satu simpul atau seluruh sisi partisi saja tidak mencukupi untuk membuktikan syarat Hall. Subhimpunan di antara kedua kasus tersebut dapat menjadi saksi kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa menguji syarat Hall untuk setiap S ⊆ A. Mahasiswa menemukan subhimpunan yang defisien ketika uji parsial memberi kesan menyesatkan.</p>
  <h4>Poin bahasan</h4><p>Ambil A={a,b,c}, B={1,2,3}, dengan N(a)=N(b)={1} dan N(c)={2,3}. Untuk S={a} dan S=A berlaku |N(S)|=|S|, tetapi untuk S={a,b}, |N(S)|=1&lt;2.</p>
  <h4>Definisi &amp; notasi</h4><p>N(S) adalah himpunan tetangga di B dari simpul-simpul dalam S ⊆ A. Defisiensi S ialah |S|−|N(S)|; nilai positif menunjukkan pelanggaran Hall.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema Hall menyatakan bahwa kecocokan yang menutup seluruh A ada jika dan hanya jika |N(S)|≥|S| untuk setiap S ⊆ A. Karena |A|=3, contoh ini cukup diperiksa pada semua delapan subhimpunan A untuk memastikan syarat gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S={a,b}, defisiensi bernilai 2−1=1, sehingga tidak ada kecocokan yang menutup seluruh A. Latihan: tuliskan N({a,c}); jawabannya {1,2,3}, berukuran tiga.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya ialah penggunaan syarat Hall pada graf bipartit hingga. Pembuktian teorema Hall secara lengkap tidak menjadi sasaran subbab ini.</p>
  <h4>Keterkaitan</h4><p>Hall menghubungkan lingkungan setiap subhimpunan partisi dengan keberadaan kecocokan yang menutup partisi itu. Sumber: Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya |S|=1 dan S=A melewatkan saksi S={a,b}. Kesamaan |N(A)|=|A| tidak menjamin ketaksamaan Hall untuk semua subhimpunan.</p>
  </details>
  <details>
  <summary><h3>D. Memakai König atau Uji Dua Warna di Graf Non-Bipartit</h3></summary>
  <p><strong>Catatan:</strong> Teorema König dan uji dua warna memerlukan graf bipartit. Siklus ganjil dan K₅ memberi contoh nyata ketika prasyarat tersebut tidak terpenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mengidentifikasi graf yang tidak bipartit sebelum menerapkan teorema khusus graf bipartit. Mahasiswa menggunakan siklus ganjil sebagai saksi pelanggaran.</p>
  <h4>Poin bahasan</h4><p>C₃ memiliki tiga sisi dan siklus panjang tiga, sedangkan C₅ memiliki siklus panjang lima; keduanya tidak dapat diberi dua warna tanpa konflik. K₅ juga memuat C₃ dan memiliki 10 sisi, sehingga bukan graf bipartit.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bipartit memiliki partisi simpul menjadi dua kelas sehingga setiap sisi menghubungkan kelas yang berbeda. Graf bipartit jika dan hanya jika tidak memiliki siklus ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua warna menempatkan warna bergantian sepanjang sisi dan menolak pewarnaan jika suatu sisi berujung pada warna sama. Sebelum memakai König, pastikan prasyarat bipartit melalui partisi dua kelas atau ketiadaan siklus ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C₃=v₁v₂v₃v₁, pewarnaan bergantian memaksa v₁ dan v₃ berbeda, tetapi sisi v₃v₁ menuntut keduanya berbeda sekaligus bertentangan dengan pewarnaan yang sudah berjalan. Latihan: identifikasi saksi pada C₅; siklusnya sendiri berpanjang lima.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi penerapan teorema pada graf bipartit dan penggunaan siklus ganjil sebagai penyangkal. Pewarnaan simpul umum untuk χ(G)&gt;2 termasuk Buku 23.</p>
  <h4>Keterkaitan</h4><p>Karakterisasi bipartit melalui ketiadaan siklus ganjil memberi prasyarat yang dapat diperiksa sebelum menerapkan teorema König. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan König pada K₅ tanpa memeriksa bipartisitas melanggar prasyarat teorema. Kegagalan uji dua warna pada siklus ganjil bukan bukti bahwa algoritme pewarnaannya salah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mandiri Lima Langkah</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa ini merangkai verifikasi graf, kecocokan, dan kesimpulan teorema dalam urutan yang dapat diterapkan. Contoh kecil digunakan untuk menunjukkan hasil pemeriksaan yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mengaudit solusi kecocokan secara sistematis sebelum menyerahkannya. Mahasiswa memastikan klaim graf bipartit dan kecocokan maksimum didukung bukti.</p>
  <h4>Poin bahasan</h4><p>Gunakan G dengan A={a,b,c}, B={1,2,3} dan sisi a1, a2, b2, c3. Kecocokan {a1,b2,c3} menutup keenam simpul, sehingga berukuran tiga dan sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit lima langkah memeriksa daftar sisi, partisi bipartit, validitas kecocokan, simpul yang tertutup, dan klaim optimalitas. Kecocokan sempurna menutup setiap simpul graf tepat satu kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkahnya: hitung |V| dan |E|, verifikasi setiap sisi melintasi A ke B, periksa ujung sisi pilihan, hitung simpul tertutup, lalu buktikan optimalitas dengan batas atas atau teorema yang sesuai. Pada contoh, tiga sisi saling lepas menutup enam simpul dan batas atas |M|≤⌊6/2⌋=3 membuktikan optimalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh memiliki |E|=4 dan |M|=3, dengan setiap simpul tertutup tepat sekali. Latihan: uji {a2,b2,c3}; himpunan itu gagal menjadi kecocokan karena a2 dan b2 berbagi simpul 2.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa berfungsi sebagai audit jawaban graf kecil, bukan algoritme optimasi untuk masukan besar. Pembahasan aliran maksimum umum termasuk Buku 31.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan kecocokan dan batas ukurannya memperkuat penggunaan definisi serta hasil dasar teori matching. Sumber: Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim optimalitas hanya karena tidak menemukan sisi tambahan yang bisa dipilih belum merupakan bukti maksimum. Tunjukkan batas atas atau gunakan teorema yang prasyaratnya telah diperiksa.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Latihan Terpadu: Memeriksa Graf Dua Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan bertingkat untuk memeriksa bipartisitas, struktur komponen, dan saksi siklus ganjil. Semua contoh disertai data graf yang dapat diverifikasi secara langsung.</p>
  <details>
  <summary><h3>A. Soal Dasar 4–6 Simpul</h3></summary>
  <p><strong>Catatan:</strong> Latihan dasar meminta pembaca menentukan partisi dua sisi dan memeriksa semua sisi. Ukuran kecil memungkinkan verifikasi langsung atas derajat dan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa menguji bipartisitas dengan penugasan dua warna pada graf berhingga kecil. Mahasiswa menghitung derajat dan mencatat sisi yang melintasi partisi.</p>
  <h4>Poin bahasan</h4><p>Ambil lintasan P₅ dengan simpul v₁,…,v₅ dan sisi v₁v₂, v₂v₃, v₃v₄, v₄v₅. Derajatnya berurutan 1, 2, 2, 2, 1 dan partisinya {v₁,v₃,v₅} serta {v₂,v₄}.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi bipartit (A,B) membagi V menjadi dua himpunan saling lepas sehingga setiap sisi memiliki satu ujung di masing-masing himpunan. Derajat d(v) adalah banyaknya sisi yang bersisian dengan v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Warnai v₁ dengan warna pertama, lalu tukar warna setiap kali melewati satu sisi. Jika sisi mana pun menghubungkan dua simpul sewarna, graf tidak bipartit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P₅, semua empat sisi melintasi partisi dan |E|=4, sehingga graf bipartit. Latihan: tambahkan sisi v₁v₃; siklus v₁v₂v₃v₁ berpanjang tiga menjadi saksi bahwa graf hasil tidak bipartit.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya memakai graf kecil yang dapat diperiksa dengan pewarnaan dua warna langsung. Pewarnaan graf umum di luar kasus bipartit termasuk Buku 23.</p>
  <h4>Keterkaitan</h4><p>Karakterisasi graf bipartit dengan pewarnaan dua warna digunakan untuk memeriksa contoh secara konstruktif. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan partisi tanpa memeriksa setiap sisi dapat menyembunyikan sisi yang menghubungkan simpul sekelas. Penambahan v₁v₃ membuat partisi lama tidak valid.</p>
  </details>
  <details>
  <summary><h3>B. Soal Menengah 7–10 Simpul dan Multi-Komponen</h3></summary>
  <p><strong>Catatan:</strong> Graf dengan beberapa komponen harus diuji pada setiap komponen, bukan hanya komponen yang memuat simpul awal. Contoh berikut menggabungkan lintasan dan siklus ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa memeriksa bipartisitas graf tak terhubung dengan menguji setiap komponennya. Mahasiswa membedakan komponen bipartit dari graf keseluruhan yang tidak bipartit.</p>
  <h4>Poin bahasan</h4><p>Ambil G=P₄∪C₃, dengan P₄ pada {a,b,c,d} dan sisi ab, bc, cd, serta C₃ pada {x,y,z} dengan sisi xy, yz, zx. Graf memiliki tujuh simpul dan enam sisi; derajatnya pada P₄ ialah 1,2,2,1 dan pada C₃ ketiganya 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen terhubung adalah subgraf maksimal yang setiap pasang simpulnya dihubungkan oleh lintasan. Graf tak terhubung bipartit jika dan hanya jika setiap komponennya bipartit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih simpul awal pada setiap komponen, lalu propagasikan dua warna sepanjang sisinya. Catat konflik warna jika ditemukan sisi yang ujung-ujungnya sewarna.</p>
  <h4>Contoh &amp; latihan</h4><p>P₄ dapat diberi partisi {a,c} dan {b,d}, tetapi C₃ adalah siklus ganjil; karena itu G tidak bipartit. Latihan: hapus sisi zx; komponen kedua menjadi lintasan x–y–z dan seluruh graf menjadi bipartit.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini menekankan pemeriksaan semua komponen dan siklus ganjil. Penelusuran BFS atau DFS umum termasuk Buku 28.</p>
  <h4>Keterkaitan</h4><p>Ketiadaan siklus ganjil harus diperiksa pada setiap komponen untuk menyimpulkan bipartisitas graf tak terhubung. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pemeriksaan setelah mewarnai P₄ akan melewatkan C₃ yang tidak bipartit. Satu komponen non-bipartit cukup untuk menyatakan seluruh graf tidak bipartit.</p>
  </details>
  <details>
  <summary><h3>C. Graf Penyamaran Visual Isomorfik: Heksagon Berdiagonal</h3></summary>
  <p><strong>Catatan:</strong> Gambar yang berbeda dapat mewakili struktur graf yang sama setelah pelabelan ulang simpul. Heksagon dengan diagonal memberi latihan untuk menguji bipartisitas dari daftar sisi, bukan dari bentuk gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa memeriksa bipartisitas graf heksagon yang diberi diagonal antarsimpul berseberangan. Mahasiswa mengenali bahwa perubahan tata letak tidak mengubah sifat graf.</p>
  <h4>Poin bahasan</h4><p>Ambil siklus v₁v₂v₃v₄v₅v₆v₁ dan diagonal v₁v₄; graf memiliki enam simpul dan tujuh sisi. Derajat v₁ dan v₄ adalah 3, sedangkan derajat v₂, v₃, v₅, v₆ adalah 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua graf isomorfik jika terdapat bijeksi simpul yang mempertahankan ketetanggaan. Himpunan sisi pada contoh terdiri atas enam sisi siklus dan satu diagonal v₁v₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>Warnai simpul siklus secara bergantian dengan partisi A={v₁,v₃,v₅} dan B={v₂,v₄,v₆}. Diagonal v₁v₄ juga melintasi A ke B, sehingga tidak merusak bipartisitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf ini bipartit dan memiliki siklus v₁v₂v₃v₄v₁ serta v₁v₄v₅v₆v₁, masing-masing berpanjang empat. Latihan: tambahkan diagonal v₁v₃; siklus v₁v₂v₃v₁ berpanjang tiga membuktikan graf hasil tidak bipartit.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi isomorfisme pada pengenalan bahwa pelabelan ulang tidak mengubah struktur. Klasifikasi graf isomorfik secara umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Uji bipartisitas melalui partisi dan siklus tidak bergantung pada posisi simpul dalam gambar. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap diagonal apa pun mempertahankan bipartisitas mengabaikan kelas ujungnya. Diagonal v₁v₄ melintasi kelas, sedangkan v₁v₃ menghubungkan dua simpul di A.</p>
  </details>
  <details>
  <summary><h3>D. Rubrik Koreksi Mandiri: Saksi Siklus Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Rubrik ini memeriksa apakah daftar simpul benar-benar membentuk siklus ganjil pada graf yang diberikan. Ketelitian pada sisi penutup mencegah klaim saksi yang tidak sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa memvalidasi siklus ganjil sebagai bukti bahwa graf tidak bipartit. Mahasiswa menghitung panjang siklus berdasarkan banyaknya sisi, termasuk sisi penutup.</p>
  <h4>Poin bahasan</h4><p>Pada sisi ab, bc, ca, cd, daftar a–b–c–a membentuk siklus dengan tiga sisi dan panjang ganjil. Sisi cd adalah sisi tambahan, bukan bagian dari siklus tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus adalah lintasan tertutup yang tidak mengulang simpul selain simpul awal dan akhir. Panjang siklus ialah jumlah sisi yang dilalui.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap sisi berurutan pada daftar, pastikan sisi terakhir menutup kembali ke simpul awal, lalu hitung banyak sisi. Terima saksi non-bipartit jika panjang siklus yang tervalidasi ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar a–b–c–a memakai ab, bc, ca, sehingga panjangnya tiga dan graf tidak bipartit. Latihan: daftar a–b–c–d–a menjadi siklus sah berpanjang empat hanya jika sisi da juga ada.</p>
  <h4>Batas Cakupan</h4><p>Rubrik berfokus pada validasi saksi siklus ganjil yang diberikan. Pencarian otomatis siklus dalam graf besar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Satu siklus ganjil yang tervalidasi cukup untuk menolak bipartisitas graf. Sumber: Diestel (2017), Ch. 1.6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tiga simpul berbeda tanpa memastikan sisi penutup ca tidak membuktikan adanya siklus. Menghitung panjang tanpa sisi penutup juga menghasilkan nilai yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Rekap Katalog Pola Bipartit vs Non-Bipartit</h3></summary>
  <p><strong>Catatan:</strong> Rekap ini membandingkan pola sederhana yang mendukung bipartisitas dengan pola yang langsung menolaknya. Setiap kesimpulan didasarkan pada partisi atau siklus yang terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mengelompokkan contoh graf berdasarkan partisi dua sisi atau keberadaan siklus ganjil. Mahasiswa membedakan bukti konstruktif bipartit dari saksi penyangkalnya.</p>
  <h4>Poin bahasan</h4><p>P₄ dengan sisi ab, bc, cd bipartit dengan partisi {a,c} dan {b,d}; K₂,₂ dengan semua sisi antara {a,b} dan {1,2} juga bipartit. C₃ tidak bipartit karena memiliki siklus panjang tiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bipartit memiliki partisi simpul yang setiap sisinya melintasi dua kelas. Graf non-bipartit memiliki siklus ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan bipartit, tunjukkan partisi dan verifikasi semua sisi melintasi kelas. Untuk membuktikan non-bipartit, tunjukkan urutan simpul siklus ganjil beserta seluruh sisi penutupnya.</p>
  <h4>Contoh &amp; latihan</h4><p>K₂,₂ memiliki empat sisi a1, a2, b1, b2 dan siklus a–1–b–2–a berpanjang empat, sehingga bipartit. Latihan: pada K₅, pilih tiga simpul; sisi di antaranya membentuk C₃, sehingga K₅ non-bipartit.</p>
  <h4>Batas Cakupan</h4><p>Katalog dibatasi pada pengenalan pola bipartit dan non-bipartit melalui contoh berukuran kecil. Struktur pohon dan pohon perentang termasuk Buku 24–26.</p>
  <h4>Keterkaitan</h4><p>Partisi dua kelas dan larangan siklus ganjil menjadi dua cara saling terkait untuk menguji bipartisitas. Sumber: Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Melihat siklus genap seperti C₄ lalu menganggap setiap graf bersiklus pasti bipartit adalah generalisasi keliru. Siklus ganjil, bukan siklus secara umum, yang menjadi penghalang bipartisitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terpadu: Kecocokan Maksimum dan Jalur Penambah</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembuktian optimalitas kecocokan melalui penutup simpul, jalur penambah, dan syarat Hall. Latihan juga membandingkan strategi reduksi, augmentasi, dan pemeriksaan defisiensi.</p>
  <details>
  <summary><h3>A. Soal kecil pasangan bukti (M,U)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pasangan kecocokan dan penutup simpul dengan ukuran sama sebagai sertifikat optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta membuktikan bahwa kecocokan M berukuran maksimum dengan mencari penutup simpul U yang ukurannya sama. Peserta memeriksa setiap sisi graf, bukan hanya sisi yang terpilih dalam M.</p>
  <h4>Poin bahasan</h4><p>Gunakan graf bipartit dengan X={a,b,c}, Y={1,2,3}, dan E={a1,a2,b2,c3}. Ambil M={a1,b2,c3} serta U={a,2,3}; setiap sisi menyentuh U dan |M|=|U|=3.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan M adalah himpunan sisi yang tidak berbagi ujung, sedangkan penutup simpul U menyentuh setiap sisi graf. Teorema penutup-kecocokan bipartit menyatakan ν(G)=τ(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap kecocokan M dan penutup simpul U berlaku |M|≤|U|. Jika ditemukan M dan U dengan |M|=|U|, maka ν(G)=τ(G)=|M|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf tersebut, M mencocokkan a,b,c secara berbeda dengan 1,2,3, sehingga |M|=3. Verifikasi bahwa a menutup a1 dan a2, sedangkan 2 dan 3 menutup b2 dan c3.</p>
  <h4>Batas Cakupan</h4><p>Latihan membahas sertifikat optimalitas pada graf bipartit kecil, bukan pencarian kecocokan berbobot. Pewarnaan simpul umum dengan χ(G)&gt;2 tidak dibahas karena termasuk Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pasangan kecocokan dan penutup simpul menghubungkan dua ukuran optimasi pada graf bipartit. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Memilih U yang hanya menutup sisi-sisi di M belum membuktikan bahwa U menutup seluruh graf. Kesamaan ukuran belum cukup tanpa memeriksa bahwa M benar-benar kecocokan dan U benar-benar penutup.</p>
  </details>
  <details>
  <summary><h3>B. Soal sedang augmentasi berantai 2 putaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melacak perubahan kecocokan melalui dua jalur penambah secara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mengidentifikasi jalur penambah relatif terhadap kecocokan saat ini dan memperbarui sisi-sisinya dengan operasi beda simetris. Peserta menghitung ukuran kecocokan setelah setiap putaran.</p>
  <h4>Poin bahasan</h4><p>Ambil X={a,b,c,d}, Y={1,2,3,4}, E={a1,a2,b1,c3,c4,d3}, dan M₀={a1,c3}. Jalur P₁=b–1–a–2 (pola luar-dalam-luar) menambah ukuran menjadi 3, lalu P₂=d–3–c–4 (pola luar-dalam-luar) menambahnya menjadi 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur penambah bergantian antara sisi di luar M dan sisi di dalam M, serta kedua ujungnya tidak tertutup oleh M. Menukar status sisi sepanjang jalur penambah menghasilkan M△E(P), dengan ukuran kecocokan bertambah satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putaran pertama memberi M₁=M₀△E(P₁)={b1,a2,c3}. Putaran kedua terhadap M₁ memakai P₂=d–3–c–4 (d3∉M₁, c3∈M₁, c4∉M₁) dan memberi M₂=M₁△E(P₂)={b1,a2,d3,c4}, sehingga ukuran berturut-turut 2, 3, dan 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa bahwa P₁ memiliki tiga sisi dan pola luar-dalam-luar, sedangkan P₂ juga memiliki pola tersebut terhadap M₁. Latihan: tuliskan sisi yang dikeluarkan dan dimasukkan pada setiap putaran.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menelusuri augmentasi manual pada graf kecil dan tidak membahas aliran maksimum umum. BFS atau DFS umum tetap berada dalam cakupan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Teorema Berge menyatakan bahwa M maksimum tepat ketika tidak ada jalur penambah relatif terhadap M. Sumber: Diestel (2017), Ch. 1.6; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Jalur kedua harus diperiksa terhadap M₁, bukan terhadap M₀. Mengganti sisi tanpa mempertahankan pola bergantian dapat menghasilkan himpunan yang bukan kecocokan.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran Hall/Ore/defisiensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan ketaksamaan lingkungan untuk mendiagnosis ketidakmungkinan pencocokan sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta menghitung defisiensi suatu himpunan sisi kiri dan menggunakannya untuk membatasi ukuran kecocokan. Peserta membedakan syarat Hall bagi graf bipartit dari teorema Ore tentang siklus Hamilton.</p>
  <h4>Poin bahasan</h4><p>Ambil X={p,q,r}, Y={1,2}, dengan E={p1,p2,q1,q2,r1,r2}. Untuk S=X, N(S)={1,2}, sehingga |S|−|N(S)|=1 dan tidak ada kecocokan yang menutup semua simpul X.</p>
  <h4>Definisi &amp; notasi</h4><p>Defisiensi sisi kiri adalah def(G)=max₍S⊆X₎(|S|−|N(S)|), dengan def(G)=0 bila semua selisih tidak positif. Syarat Hall menyatakan kecocokan yang menutup X ada tepat ketika |N(S)|≥|S| untuk setiap S⊆X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam graf contoh, def(G)=1 dan ν(G)=2, sebab Y hanya memiliki dua simpul dan kedua simpul itu dapat dicocokkan dengan p dan q. Secara umum, ukuran kecocokan maksimum adalah |X|−def(G).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa semua himpunan S: untuk singleton, lingkungan berukuran 2; untuk pasangan atau X, lingkungan berukuran 2. Latihan: hapus sisi r2 dan pastikan defisiensi tetap 1 serta kecocokan maksimum tetap berukuran 2.</p>
  <h4>Batas Cakupan</h4><p>Istilah teorema Ore di sini merujuk pada teorema Ore untuk kecocokan bipartit, yang memberi karakterisasi berbasis lingkungan setara dengan syarat Hall. Teorema Ore tentang derajat dan siklus Hamilton bukan alat yang dipakai dalam latihan ini.</p>
  <h4>Keterkaitan</h4><p>Hall menguji apakah seluruh sisi kiri dapat dicocokkan, sedangkan defisiensi mengukur kekurangan maksimum yang menghalanginya. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya S=X tidak cukup untuk membuktikan bahwa syarat Hall berlaku bagi semua himpunan bagian. Sebaliknya, satu himpunan S yang melanggar ketaksamaan sudah cukup membuktikan bahwa kecocokan penutup X tidak ada.</p>
  </details>
  <details>
  <summary><h3>D. Audit silang solusi latihan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa konsistensi antara klaim maksimum, jalur penambah, dan sertifikat berbasis penutup simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mengaudit solusi dengan memvalidasi kecocokan, penutup, dan panjang jalur yang diklaim. Peserta menemukan kesalahan hitung sebelum menerima kesimpulan optimalitas.</p>
  <h4>Poin bahasan</h4><p>Gunakan X={u,v,w}, Y={1,2,3}, E={u1,u2,v2,w2,w3}, M={u1,w3}, dan U={u,w}. M berukuran 2, tetapi U bukan penutup karena sisi v2 tidak menyentuh U.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kecocokan memastikan tidak ada dua sisi pilihan yang berbagi ujung, sedangkan audit penutup memastikan setiap sisi memiliki ujung di U. Jalur penambah harus memiliki ujung bebas dan sisi bergantian menurut keanggotaannya dalam M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaiki penutup menjadi U′={u,v,w}, sehingga |U′|=3 memberi batas atas yang belum menyamai |M|=2. Lintasan u–2–w–3 (seluruh sisinya ada di E={u1,u2,v2,w2,w3}) bukan jalur penambah terhadap M={u1,w3} karena kedua ujungnya u dan 3 sudah tertutup oleh M serta urutan sisinya (u2∉M, w2∉M, w3∈M) tidak bergantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Sisi v2 membuktikan bahwa U={u,w} gagal, sementara M memang kecocokan karena u1 dan w3 tidak berbagi ujung. Latihan: temukan kecocokan berukuran 3 atau bukti berbasis jalur penambah yang menunjukkan M belum maksimum.</p>
  <h4>Batas Cakupan</h4><p>Audit dibatasi pada kesahihan argumen untuk graf bipartit berhingga. Tidak dilakukan analisis kompleksitas algoritma pencarian kecocokan umum.</p>
  <h4>Keterkaitan</h4><p>Teorema Berge memberi audit optimalitas melalui ketiadaan jalur penambah, sedangkan dualitas König memberi sertifikat melalui penutup simpul. Sumber: Diestel (2017), Ch. 1.6, 2.1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut U sebagai penutup tanpa memeriksa sisi v2 membuat batas atas ukuran kecocokan tidak sah. Menganggap lintasan yang memuat simpul bebas otomatis sebagai jalur penambah juga keliru bila pola sisinya tidak bergantian.</p>
  </details>
  <details>
  <summary><h3>E. Pohon keputusan memilih reduksi daun vs augmentasi vs Hall</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memilih teknik penyelesaian berdasarkan struktur graf dan jenis kesimpulan yang diminta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta memilih reduksi pilihan tunggal, pencarian jalur penambah, atau uji Hall sesuai bentuk persoalan. Peserta membenarkan pilihan teknik dengan kondisi graf yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4><p>Pada X={a,b,c}, Y={1,2,3}, E={a1,b1,b2,c2,c3}, simpul a berderajat 1 memaksa sisi a1 dalam kecocokan sempurna. Setelah memasangkan a1 dan menghapus a serta 1, graf tersisa memiliki kecocokan {b2,c3}.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi daun mengunci sisi yang insidens pada simpul berderajat 1 ketika targetnya kecocokan sempurna. Augmentasi mencari kenaikan ukuran dari kecocokan yang sudah ada, sedangkan Hall menguji apakah suatu sisi kiri dapat ditutup seluruhnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ada simpul sisi kiri berderajat 1 dan diminta kecocokan sempurna, pilih sisi tunggalnya lalu hapus kedua ujung sebelum mengulang. Jika perlu membesarkan M, cari jalur penambah; jika perlu membuktikan ketidakmungkinan menutup X, cari S dengan |N(S)|&lt;|S|.</p>
  <h4>Contoh &amp; latihan</h4><p>Reduksi a1 pada contoh menyisakan sisi b2,b1,c2,c3 dan menghasilkan kecocokan sempurna {a1,b2,c3}. Latihan: pada graf yang sama, tunjukkan mengapa augmentasi tidak diperlukan setelah reduksi selesai.</p>
  <h4>Batas Cakupan</h4><p>Pohon keputusan ini hanya mencakup kecocokan tak berbobot dalam graf bipartit. Penugasan berbobot dengan algoritma Hungarian termasuk cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Reduksi derajat satu memanfaatkan struktur lokal, sementara Hall dan jalur penambah memberi kriteria global untuk kecocokan. Sumber: Rosen (2012), Ch. 10.3; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Memasangkan simpul berderajat satu dengan tetangga selain satu-satunya sisi yang tersedia tidak mungkin dilakukan. Uji Hall tidak membuktikan ukuran maksimum secara langsung bila yang dicari hanya kecocokan terbesar yang belum menutup X.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Soal Cerita Pembagian Tugas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan pembagian tugas tak berbobot sebagai kecocokan pada graf bipartit. Contoh dan latihan berfokus pada staf, tugas, pilihan yang diizinkan, dan perubahan kondisi setempat.</p>
  <details>
  <summary><h3>A. Mengodekan syarat dan menyaring pengecoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan pernyataan naratif menjadi himpunan sisi yang sah dan menolak pasangan yang tidak memenuhi syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta membangun graf bipartit dari daftar staf dan tugas tanpa menambahkan pilihan yang dilarang. Peserta membedakan kelayakan sisi dari preferensi yang tidak dinyatakan sebagai syarat.</p>
  <h4>Poin bahasan</h4><p>Tiga siswa s1,s2,s3 harus mengisi tugas t1,t2,t3, dengan pilihan s1:{t1,t2}, s2:{t2}, dan s3:{t2,t3}. Maka E={s1t1,s1t2,s2t2,s3t2,s3t3}, sedangkan pasangan s2t1 dan s1t3 adalah pengecoh yang tidak diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf penugasan G=(S∪T,E) memiliki sisi st jika dan hanya jika siswa s memenuhi syarat untuk tugas t. Penugasan sah adalah kecocokan, sehingga setiap siswa dan tugas muncul paling banyak sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun simpul S dan T secara terpisah, lalu tambahkan sisi tepat untuk setiap pasangan yang dinyatakan layak dalam cerita. Penugasan lengkap untuk tiga tugas mensyaratkan kecocokan berukuran 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Kecocokan {s1t1,s2t2,s3t3} memenuhi semua syarat dan menutup keenam simpul. Latihan: hapus sisi s3t3 dan tentukan apakah masih ada penugasan lengkap.</p>
  <h4>Batas Cakupan</h4><p>Semua tugas dianggap memiliki bobot atau nilai yang sama, dan tiap siswa memperoleh paling banyak satu tugas. Optimasi biaya penugasan berbobot tidak termasuk dalam cakupan ini.</p>
  <h4>Keterkaitan</h4><p>Representasi sebagai graf bipartit membuat konflik pilihan terlihat sebagai pencarian kecocokan. Sumber: Rosen (2012), Ch. 10.3; Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan sisi berdasarkan dugaan bahwa seorang siswa mungkin mampu mengerjakan tugas akan mengubah data masalah. Menganggap satu tugas dapat diberikan kepada dua siswa melanggar syarat kecocokan.</p>
  </details>
  <details>
  <summary><h3>B. Reduksi paksaan pilihan tunggal derajat 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pilihan tunggal untuk mengunci penugasan yang wajib dalam setiap solusi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mengenali bahwa siswa atau tugas berderajat 1 memaksa penggunaan satu sisi tertentu dalam penugasan lengkap. Peserta mereduksi graf setelah menetapkan sisi tersebut.</p>
  <h4>Poin bahasan</h4><p>Misalkan pilihan siswa adalah x:{A,B}, y:{B}, z:{B,C}, dengan sisi xA,xB,yB,zB,zC. Karena y hanya bertetangga dengan B, penugasan lengkap harus memakai yB.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat d(v) adalah banyaknya sisi yang bersisian dengan simpul v. Simpul berderajat 1 dalam graf yang harus dicocokkan memaksa sisi tunggalnya dipilih agar simpul itu tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih yB, lalu hapus y dan B beserta sisi-sisinya; tersisa xA,xB,zC. Pilihan xA dan zC memberi penugasan lengkap {yB,xA,zC} berukuran 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Derajat awal y adalah 1, sedangkan derajat B adalah 3 karena sisi xB,yB,zB. Latihan: jika sisi zC dibatalkan, buktikan bahwa tiga tugas tidak lagi dapat diisi semua.</p>
  <h4>Batas Cakupan</h4><p>Reduksi ini berlaku untuk mencari penugasan yang menutup semua simpul pada sisi yang diwajibkan. Reduksi tidak dengan sendirinya menyelesaikan persoalan penugasan berbobot.</p>
  <h4>Keterkaitan</h4><p>Paksaan derajat satu menyederhanakan uji keberadaan kecocokan sempurna sebelum algoritma lebih umum digunakan. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Menghapus B tanpa terlebih dahulu menetapkan yB dapat menghilangkan satu-satunya cara menugaskan y. Setelah sisi dipilih, semua sisi lain yang menyentuh y atau B harus dikeluarkan dari graf tereduksi.</p>
  </details>
  <details>
  <summary><h3>C. Mencari ν(G) dan diagnosis kekurangan di cerita</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ukuran penugasan terbaik dari penugasan lengkap dan menjelaskan sumber kekurangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta menghitung ukuran kecocokan maksimum dan mengaitkan kegagalan penugasan lengkap dengan kelompok pilihan yang terlalu terbatas. Peserta menyatakan defisiensi dalam bahasa cerita.</p>
  <h4>Poin bahasan</h4><p>Empat siswa a,b,c,d hanya memiliki pilihan ke dua tugas: E={a1,a2,b1,b2,c1,c2,d1,d2}. Untuk S={a,b,c,d}, N(S)={1,2}, sehingga paling banyak dua siswa dapat ditugaskan.</p>
  <h4>Definisi &amp; notasi</h4><p>ν(G) menyatakan ukuran kecocokan maksimum, sedangkan N(S) adalah himpunan tugas yang dapat dipilih oleh siswa dalam S. Defisiensi sisi siswa adalah max₍S⊆X₎(|S|−|N(S)|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di contoh, kecocokan {a1,b2} menunjukkan ν(G)≥2, sementara hanya ada dua simpul tugas sehingga ν(G)≤2; jadi ν(G)=2. Defisiensi kelompok empat siswa adalah 4−2=2, sehingga dua siswa tidak memperoleh tugas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam cerita, empat siswa bersaing untuk dua tugas yang sama-sama terbuka bagi semuanya, dan tidak ada tugas ketiga yang memenuhi syarat. Latihan: tambahkan tugas 3 dengan sisi c3,d3 dan hitung kembali ν(G).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis berfokus pada jumlah tugas yang dapat terisi, bukan mutu relatif setiap penempatan. Aliran maksimum umum tetap berada dalam cakupan Buku 31.</p>
  <h4>Keterkaitan</h4><p>Ketaksamaan Hall mengungkap kelompok siswa yang pilihan tugasnya tidak mencukupi jumlah anggota kelompok tersebut. Sumber: Rosen (2012), Ch. 10.3; Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Jumlah total tugas yang cukup tidak menjamin penugasan lengkap jika banyak siswa hanya dapat mengambil tugas yang sama. Menyebut ν(G)=4 pada contoh mengabaikan bahwa sisi tugas hanya {1,2}.</p>
  </details>
  <details>
  <summary><h3>D. Menulis kesimpulan 3 blok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merapikan jawaban cerita menjadi model, hasil optimasi, dan alasan matematis yang dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta menyampaikan hasil penugasan dengan menyebutkan objek, nilai maksimum, dan bukti pendukung secara terpisah. Peserta menghindari kesimpulan yang tidak menjawab apakah semua tugas terisi.</p>
  <h4>Poin bahasan</h4><p>Gunakan siswa {A,B,C}, tugas {r,s,t}, dan sisi {Ar,As,Bs,Cs,Ct}. Satu jawaban lengkap adalah blok model graf, blok kecocokan {Ar,Bs,Ct}, dan blok pembuktian optimalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan sempurna menutup semua simpul pada kedua sisi, sedangkan kecocokan maksimum hanya menuntut ukuran sebesar mungkin. Pada graf tiga lawan tiga, kecocokan berukuran 3 menutup kedua himpunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Blok pertama menyatakan X, Y, dan E; blok kedua menyebutkan pasangan terpilih serta ν(G)=3. Blok ketiga menyatakan bahwa ukuran 3 adalah batas atas karena |X|=|Y|=3 dan telah dicapai oleh kecocokan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan Ar,Bs,Ct tidak berbagi siswa atau tugas, sehingga benar-benar merupakan kecocokan sempurna. Latihan: tulis ulang kesimpulan jika sisi Ct dihapus dan tunjukkan pasangan yang masih dapat dipilih.</p>
  <h4>Batas Cakupan</h4><p>Format tiga blok merangkum pemodelan dan pembuktian ukuran optimum untuk penugasan tak berbobot. Pembuktian tidak memakai skor preferensi atau biaya penempatan.</p>
  <h4>Keterkaitan</h4><p>Model bipartit, kecocokan, dan batas ukuran membentuk argumen ringkas yang dapat diperiksa pembaca. Sumber: Rosen (2012), Ch. 10.3; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut tiga pasangan tanpa membuktikan bahwa pasangan tersebut tidak berbagi ujung belum cukup untuk mengklaim kecocokan. Menyatakan “optimal” tanpa batas atas atau sertifikat lain membuat klaim maksimum tidak terbukti.</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi lokal saat 1 staf cuti atau 1 sisi batal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menganalisis dampak perubahan satu simpul atau satu pasangan kelayakan terhadap ukuran kecocokan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta memperbarui model ketika seorang staf tidak tersedia atau satu penugasan tidak lagi diizinkan. Peserta membedakan penghapusan simpul dari penghapusan sisi.</p>
  <h4>Poin bahasan</h4><p>Ambil staf {A,B,C}, tugas {1,2,3}, dan E={A1,A2,B2,B3,C1,C3}; kecocokan M={A1,B2,C3} berukuran 3. Jika A cuti, simpul A dan sisi A1,A2 dihapus, tetapi {B2,C3} tetap mengisi dua tugas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghapusan staf menghapus satu simpul beserta semua sisi yang bersisian dengannya. Pembatalan satu pasangan kelayakan hanya menghapus sisi terkait dan mempertahankan kedua simpulnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah A cuti, graf tersisa memiliki sisi B2,B3,C1,C3 dan ν(G)=2, karena hanya dua staf yang tersedia dan {B2,C3} mencapainya. Jika sisi B2 yang batal, kecocokan {A1,B3,C3} tidak sah karena B3 dan C3 berbagi tugas, tetapi {A2,B3,C1} berukuran 3 tetap sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam skenario pembatalan B2, sisi yang dihapus hanya B2 dan semua simpul tetap ada. Latihan: hapus C1 sebagai gantinya dan periksa bahwa kecocokan awal {A1,B2,C3} tetap berukuran 3.</p>
  <h4>Batas Cakupan</h4><p>Perubahan lokal dianalisis dengan membangun ulang kecocokan yang sah, bukan dengan mempertahankan pasangan yang sudah tidak tersedia. Penugasan berbobot dan aliran maksimum umum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Perubahan sisi atau simpul dapat memengaruhi kecocokan maksimum, sehingga hasil perlu diperiksa kembali pada graf yang diperbarui. Sumber: Diestel (2017), Ch. 2.1; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Ketika staf cuti, menghapus satu sisi saja masih membiarkan staf tersebut menerima tugas lain. Ketika satu sisi batal, menghapus simpul staf atau tugas sekaligus mengubah persoalan lebih jauh daripada yang dinyatakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir dan Membatasi Ukuran Kecocokan Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun batas bawah dan batas atas bagi ukuran kecocokan maksimum pada graf dua sisi, lalu membandingkannya pada beberapa bentuk graf. Batas-batas tersebut digunakan untuk mengukur seberapa dekat suatu kecocokan yang ditemukan dengan nilai maksimum.</p>
  <details>
  <summary><h3>A. Batas bawah bipartit ⌈|E|/Δ(G)⌉</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan jumlah sisi dan derajat maksimum untuk memperoleh batas bawah ukuran kecocokan. Batas ini berlaku pada graf sederhana tak kosong dengan Δ(G) &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung batas ⌈|E|/Δ(G)⌉ dari data graf. Mahasiswa dapat menjelaskan mengapa batas tersebut tidak melebihi ukuran kecocokan maksimum.</p>
  <h4>Poin bahasan</h4><p>Untuk kecocokan maksimum M, setiap sisi graf bersisian dengan sedikitnya satu ujung dari sisi-sisi M; jika tidak, sisi itu dapat ditambahkan ke M. Pada graf bipartit, teorema pewarnaan garis König menjamin χ′(G)=Δ(G), yaitu seluruh sisi E dapat dipartisi menjadi Δ(G) buah kecocokan saling lepas. Berdasarkan prinsip sarang merpati, kecocokan terbesar di antara partisi tersebut memuat sedikitnya ⌈|E|/Δ(G)⌉ sisi sehingga ν(G)≥⌈|E|/Δ(G)⌉.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf dua sisi G=(A∪B,E) memiliki setiap sisi yang menghubungkan satu simpul A dengan satu simpul B. Δ(G) menyatakan derajat maksimum, sedangkan ν(G) menyatakan ukuran kecocokan maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Δ(G)&gt;0 berlaku ν(G) ≥ ⌈|E|/Δ(G)⌉. Hitung |E| dan Δ(G), lalu ambil pembulatan ke atas hasil bagi keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf bintang K₁,₃ terdapat 3 sisi dan Δ=3, sehingga batasnya ⌈3/3⌉=1 dan ν=1. Latihan: hitung batas ini untuk graf dua sisi dengan 7 sisi dan derajat maksimum 3.</p>
  <h4>Batas Cakupan</h4><p>Batas ini tidak selalu tajam, sebagaimana tampak pada K₁,₃ yang memiliki tiga sisi tetapi kecocokan maksimum berukuran satu. Graf tanpa sisi memiliki Δ=0 dan ditangani langsung dengan ν(G)=0.</p>
  <h4>Keterkaitan</h4><p>Batas ini menjadi salah satu alat untuk menaksir ukuran kecocokan sebelum algoritma pencarian dijalankan. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan membagi dengan derajat rata-rata ketika rumus yang digunakan mensyaratkan Δ(G). Jangan membulatkan ke bawah, sebab batas bawah bilangan bulat memakai pembulatan ke atas.</p>
  </details>
  <details>
  <summary><h3>B. Batas bawah serakah [|M<sub>g</sub>|, min(|A|,|B|,2|M<sub>g</sub>|)]</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan selang ukuran kecocokan maksimum dari kecocokan maksimal yang diperoleh dengan prosedur serakah. Istilah maksimal tidak berarti berukuran maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membedakan kecocokan maksimal dari kecocokan maksimum. Mahasiswa dapat menggunakan ukuran kecocokan maksimal untuk membatasi ν(G) dari bawah dan atas.</p>
  <h4>Poin bahasan</h4><p>Kecocokan maksimal tidak dapat diperbesar dengan menambahkan satu sisi, sedangkan kecocokan maksimum berukuran terbesar di antara semua kecocokan. Jika M<sub>g</sub> maksimal, setiap sisi graf bersisian dengan simpul yang telah tertutup oleh M<sub>g</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>M<sub>g</sub> menyatakan kecocokan maksimal hasil prosedur serakah, sedangkan |M<sub>g</sub>| adalah banyak sisinya. Simpul tertutup oleh kecocokan bila menjadi ujung salah satu sisinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berlaku |M<sub>g</sub>| ≤ ν(G) ≤ min(|A|,|B|,2|M<sub>g</sub>|). Batas atas 2|M<sub>g</sub>| muncul karena setiap sisi graf bersisian dengan salah satu dari 2|M<sub>g</sub>| simpul tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil A={a₁,a₂,a₃}, B={b₁,b₂,b₃} dan sisi a₁b₁, a₁b₂, a₂b₁; M<sub>g</sub>={a₁b₁} maksimal, sehingga 1≤ν(G)≤2 dan sesungguhnya ν(G)=2. Latihan: untuk hasil serakah berukuran 2 pada bagian berukuran 4 dan 5, tentukan selang batasnya.</p>
  <h4>Batas Cakupan</h4><p>Selang ini bergantung pada kecocokan maksimal yang ditemukan dan tidak menjamin nilai maksimum tepat. Pemilihan urutan sisi serakah yang berbeda dapat menghasilkan ukuran M<sub>g</sub> yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Selang tersebut berguna sebagai sertifikat awal sebelum batas yang lebih kuat dicari. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut setiap kecocokan maksimal sebagai kecocokan maksimum. Jangan menganggap batas atas 2|M<sub>g</sub>| selalu lebih kecil daripada |A| atau |B|; gunakan nilai minimum ketiganya.</p>
  </details>
  <details>
  <summary><h3>C. Batas atas penutup simpul mudah |C|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan himpunan penutup simpul untuk membatasi ukuran setiap kecocokan. Contoh berukuran kecil menunjukkan cara membuktikan batas tersebut secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengenali penutup simpul dan memeriksa apakah suatu himpunan benar-benar menutup semua sisi. Mahasiswa dapat menyimpulkan ν(G)≤|C| dari penutup simpul C.</p>
  <h4>Poin bahasan</h4><p>Penutup simpul adalah himpunan simpul yang memuat sedikitnya satu ujung dari setiap sisi. Tiap sisi dalam kecocokan memerlukan simpul penutup yang berbeda karena sisi-sisi kecocokan tidak berbagi ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>C⊆V(G) adalah penutup simpul jika setiap sisi memiliki ujung di C. τ(G) adalah ukuran penutup simpul minimum, sehingga ν(G)≤τ(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap penutup simpul C berlaku ν(G)≤|C|. Verifikasi penutupan dengan memeriksa sisi-sisi graf, lalu gunakan |C| sebagai batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K₁,₃, himpunan C yang berisi satu-satunya simpul pusat menutup ketiga sisi, sehingga ν≤1 dan kecocokan yang berisi satu sisi membuktikan ν=1. Latihan: temukan penutup simpul berukuran 2 untuk graf dengan sisi a₁b₁, a₁b₂, a₂b₂.</p>
  <h4>Batas Cakupan</h4><p>Himpunan C yang mudah ditemukan belum tentu penutup simpul minimum. Penutup yang lebih besar tetap sah, tetapi menghasilkan batas atas yang mungkin kurang tajam.</p>
  <h4>Keterkaitan</h4><p>Penutup simpul menghubungkan batas atas kecocokan dengan struktur simpul graf. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut C penutup simpul bila masih ada sisi yang kedua ujungnya berada di luar C. Jangan menyimpulkan ν(G)=|C| hanya dari keberadaan sebuah penutup berukuran |C|.</p>
  </details>
  <details>
  <summary><h3>D. Menjepit [LB,UB] sampai celah 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan saksi kecocokan sebagai batas bawah dan penutup simpul sebagai batas atas. Kesamaan kedua batas membuktikan nilai kecocokan maksimum secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membangun selang [LB,UB] yang memuat ν(G). Mahasiswa dapat mengenali kondisi ketika celah UB−LB bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Setiap kecocokan eksplisit berukuran k membuktikan LB=k≤ν(G), sementara setiap penutup simpul berukuran r membuktikan ν(G)≤UB=r. Jika k=r, kedua saksi bersama-sama membuktikan ν(G)=k.</p>
  <h4>Definisi &amp; notasi</h4><p>LB menyatakan batas bawah yang dibuktikan oleh kecocokan, dan UB menyatakan batas atas yang dibuktikan oleh penutup simpul. Celah adalah bilangan UB−LB yang tidak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan kecocokan M dan penutup C, lalu tetapkan LB=|M| dan UB=|C|. Perbaiki saksi hingga UB−LB=0 atau catat bahwa nilai tepat belum tersertifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sisi a₁b₁, a₁b₂, a₂b₂, kecocokan {a₁b₁,a₂b₂} dan penutup {a₁,a₂} memberi LB=UB=2. Latihan: cari kecocokan dan penutup yang menjepit ν pada graf dengan sisi a₁b₁, a₂b₁, a₂b₂.</p>
  <h4>Batas Cakupan</h4><p>Celah positif tidak menunjukkan bahwa salah satu batas salah; celah hanya menunjukkan bahwa saksi yang tersedia belum cukup untuk menentukan nilai tepat. Metode ini tidak menentukan algoritma pencarian saksi yang paling efisien.</p>
  <h4>Keterkaitan</h4><p>Pembuktian dengan dua saksi memberi cara ringkas untuk memvalidasi hasil komputasi kecocokan. Sumber: Diestel (2017), Ch. 2.1; Cormen et al. (2022), Ch. 20.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai himpunan simpul yang bukan penutup sebagai UB. Jangan mengklaim nilai maksimum tepat ketika LB masih lebih kecil daripada UB.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan pada graf rapat, renggang, dan bintang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan ketajaman batas pada graf dengan kepadatan dan struktur berbeda. Contoh menunjukkan bahwa jumlah sisi dan derajat maksimum saja tidak selalu menangkap hambatan struktural kecocokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung batas bawah berbasis |E| dan Δ pada contoh graf berbeda. Mahasiswa dapat menjelaskan pengaruh penumpukan sisi pada satu simpul terhadap ukuran kecocokan.</p>
  <h4>Poin bahasan</h4><p>Pada K₄,₄ terdapat 16 sisi, Δ=4, dan ν=4, sehingga ⌈|E|/Δ⌉=4 tepat. Pada K₁,₄ terdapat 4 sisi, Δ=4, dan ν=1, sehingga batasnya 1 juga tepat meskipun struktur bintangnya sangat tidak seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf rapat memiliki banyak sisi relatif terhadap jumlah simpul, sedangkan graf renggang memiliki sedikit sisi. K₁,₄ adalah graf bintang dengan satu pusat dan empat daun; setiap kecocokan di dalamnya berukuran paling besar satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ⌈|E|/Δ⌉ dengan ν yang dibuktikan melalui kecocokan dan penutup simpul. Untuk graf dua sisi seimbang lengkap Kₙ,ₙ, nilainya |E|=n², Δ=n, dan ν=n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan dua sisi dengan sisi a₁b₁ dan a₂b₁, terdapat |E|=2, Δ=2, serta ν=1; batas bawahnya 1. Latihan: hitung |E|, Δ, dan ν untuk K₂,₃, lalu bandingkan batas ⌈|E|/Δ⌉ dengan ν.</p>
  <h4>Batas Cakupan</h4><p>Istilah rapat dan renggang di sini bersifat perbandingan, bukan klasifikasi dengan ambang universal. Contoh tidak menggantikan teorema yang menjamin keberadaan kecocokan sempurna.</p>
  <h4>Keterkaitan</h4><p>Perbandingan contoh membantu menilai kapan batas numerik sederhana cukup tajam. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan banyaknya sisi dengan banyaknya sisi yang dapat dipilih serentak dalam kecocokan. Jangan menyimpulkan kecocokan sempurna hanya karena batas bawah berbasis |E| bernilai besar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Kecocokan dan Pewarnaan Sisi Graf Dua Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandang pewarnaan sisi graf dua sisi sebagai partisi sisi menjadi kecocokan-kecocokan. Pembahasan mencakup teorema garis König, pertukaran lintasan dua warna, serta pemodelan jadwal sederhana.</p>
  <details>
  <summary><h3>A. Indeks kromatik χ′(G) sebagai dekomposisi kecocokan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan pewarnaan sisi dan menghubungkannya dengan partisi sisi menjadi kecocokan. Contoh kecil memperlihatkan arti setiap kelas warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung indeks kromatik dari pewarnaan sisi yang diberikan. Mahasiswa dapat menafsirkan setiap warna sebagai kelompok sisi yang tidak berbagi ujung.</p>
  <h4>Poin bahasan</h4><p>Pewarnaan sisi sah apabila dua sisi yang bertemu pada simpul yang sama memperoleh warna berbeda. Karena itu, semua sisi dengan satu warna membentuk kecocokan.</p>
  <h4>Definisi &amp; notasi</h4><p>χ′(G) adalah jumlah minimum warna yang diperlukan untuk mewarnai sisi G secara sah. Kelas warna adalah himpunan sisi dengan warna yang sama dan merupakan kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pewarnaan dengan k warna setara dengan partisi E(G) menjadi paling banyak k kecocokan. Setiap simpul berderajat d memaksa sedikitnya d warna berbeda pada sisi-sisi yang bersisian dengannya, sehingga χ′(G)≥Δ(G).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan dua sisi a₁b₁ dan a₂b₂ yang terpisah, satu warna cukup, sehingga χ′=1. Latihan: tentukan χ′ untuk K₁,₃ dengan alasan berdasarkan sisi-sisi yang bertemu di pusat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pewarnaan sisi, bukan pewarnaan simpul yang memerlukan lebih dari dua warna. Warna diperlakukan sebagai label jadwal atau kelas, bukan sebagai sifat numerik sisi.</p>
  <h4>Keterkaitan</h4><p>Dekomposisi menjadi kecocokan menjadi dasar penjadwalan tanpa bentrok pada simpul yang mewakili sumber daya. Sumber: Diestel (2017), Ch. 5.3; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengizinkan dua sisi sewarna bertemu pada simpul yang sama. Jangan menyamakan χ′(G) dengan bilangan kromatik simpul χ(G).</p>
  </details>
  <details>
  <summary><h3>B. Teorema garis König χ′(G)=Δ(G)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatakan teorema garis König untuk graf dua sisi. Batas bawah derajat maksimum selalu berlaku, dan teorema memastikan bahwa batas itu dapat dicapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menerapkan kesamaan χ′(G)=Δ(G) pada graf dua sisi. Mahasiswa dapat memeriksa konsistensi jumlah warna terhadap derajat maksimum.</p>
  <h4>Poin bahasan</h4><p>Teorema garis König menyatakan bahwa setiap graf dua sisi memiliki pewarnaan sisi dengan Δ(G) warna. Karena sisi-sisi yang bertemu pada simpul berderajat Δ harus berlainan warna, kurang dari Δ warna tidak mungkin cukup.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ(G) adalah derajat maksimum simpul dalam G, sedangkan χ′(G) adalah indeks kromatik sisi. Graf tanpa sisi memiliki χ′=Δ=0 menurut konvensi pewarnaan kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap graf dua sisi berlaku χ′(G)=Δ(G). Hitung Δ sebagai batas bawah, lalu gunakan teorema untuk menyimpulkan bahwa jumlah tersebut juga batas atas yang dapat dicapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K₂,₃, derajat maksimum simpul di bagian berukuran 3 adalah 2, sehingga Δ=3 dan χ′=3; ketiga sisi pada setiap simpul berderajat 3 harus berlainan warna. Latihan: tentukan χ′(K₃,₃).</p>
  <h4>Batas Cakupan</h4><p>Kesamaan ini berlaku untuk graf dua sisi dan tidak boleh diterapkan begitu saja pada graf umum. Subbab ini menyatakan hasil eksistensi, bukan menguraikan seluruh pembuktian teorema.</p>
  <h4>Keterkaitan</h4><p>Teorema ini memberi jumlah slot minimum untuk jadwal konflik yang dimodelkan sebagai pewarnaan sisi bipartit. Sumber: Diestel (2017), Ch. 5.3; Rosen (2012), Ch. 10.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan keliru menetapkan Δ(K₂,₃)=2; simpul pada bagian berukuran 2 berderajat 3. Jangan menganggap setiap graf memiliki χ′=Δ tanpa syarat bipartit.</p>
  </details>
  <details>
  <summary><h3>C. Pertukaran lintasan dua warna Kempe α-β</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan komponen yang dibentuk oleh dua warna untuk menukar warna sisi tanpa merusak keabsahan pewarnaan. Pertukaran tersebut mempertahankan jumlah warna yang digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengenali lintasan atau komponen yang hanya memuat warna α dan β. Mahasiswa dapat menjelaskan mengapa pertukaran kedua warna pada satu komponen tetap menghasilkan pewarnaan sisi sah.</p>
  <h4>Poin bahasan</h4><p>Pada subgraf yang dibentuk oleh sisi berwarna α atau β, setiap simpul berderajat paling banyak dua karena paling banyak satu sisi dari tiap warna bersisian dengannya. Komponen-komponennya berupa lintasan, siklus, atau simpul terisolasi, dan pertukaran α dengan β pada satu komponen mempertahankan keunikan warna di setiap simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen α-β adalah komponen terhubung dari subgraf yang sisi-sisinya berwarna α atau β. Pertukaran Kempe menukar α↔β pada semua sisi dalam satu komponen tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih komponen α-β yang memuat sisi sasaran, lalu tukar kedua warna pada seluruh sisi komponen itu. Karena tidak ada sisi α atau β di luar komponen yang bertemu dengannya melalui simpul batas, pewarnaan tetap sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan dengan sisi e₁=a₁b₁ berwarna α dan e₂=a₂b₁ berwarna β, kedua sisi membentuk komponen α-β; pertukaran menghasilkan e₁ berwarna β dan e₂ berwarna α. Latihan: periksa sahnya pertukaran pada siklus empat sisi yang warnanya bergantian α,β,α,β.</p>
  <h4>Batas Cakupan</h4><p>Pertukaran ini tidak mengurangi jumlah warna secara otomatis dan hanya mengubah penempatan dua warna. Klaim bahwa pertukaran dapat menyelesaikan setiap masalah pewarnaan memerlukan argumen tambahan.</p>
  <h4>Keterkaitan</h4><p>Pertukaran dua warna merupakan teknik lokal untuk mengatur ulang pewarnaan sisi dan membangun argumen eksistensi. Sumber: Diestel (2017), Ch. 5.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar warna hanya pada sebagian sisi komponen yang dipilih. Jangan mengabaikan sisi berwarna α atau β yang bersisian pada simpul batas ketika memeriksa kesahan hasil.</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan guru-kelas tanpa bentrok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memodelkan setiap penugasan guru kepada kelas sebagai sisi graf dua sisi. Warna sisi menyatakan slot waktu, sehingga guru dan kelas tidak mengalami dua penugasan serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menerjemahkan data penugasan guru-kelas menjadi graf dua sisi. Mahasiswa dapat menentukan jumlah minimum slot waktu dari derajat maksimum.</p>
  <h4>Poin bahasan</h4><p>Bagian A berisi guru dan bagian B berisi kelas, sedangkan sisi menghubungkan pasangan yang harus dijadwalkan. Dua penugasan boleh berlangsung pada slot yang sama tepat ketika sisi-sisinya tidak berbagi guru maupun kelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan T adalah himpunan guru, K himpunan kelas, dan E⊆T×K daftar penugasan. Derajat guru atau kelas menyatakan banyaknya penugasan yang melibatkan pihak tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah slot minimum adalah χ′(G)=Δ(G), berdasarkan teorema garis König. Bentuk graf dari daftar penugasan, hitung derajat setiap simpul, lalu warnai sisi dengan Δ warna.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penugasan T₁K₁, T₁K₂, T₂K₁, T₂K₂, setiap simpul berderajat 2 dan jadwal dua slot dapat dibuat: slot 1 memuat T₁K₁ serta T₂K₂, slot 2 memuat T₁K₂ serta T₂K₁. Latihan: tentukan jumlah slot minimum jika T₁ mengajar K₁,K₂,K₃ dan T₂ mengajar K₁.</p>
  <h4>Batas Cakupan</h4><p>Model menganggap setiap penugasan memerlukan satu slot yang sama panjang dan tidak memiliki batasan ketersediaan waktu tambahan. Preferensi guru, ruang, serta durasi berbeda tidak tercakup dalam model dasar ini.</p>
  <h4>Keterkaitan</h4><p>Pewarnaan sisi mengubah konflik penugasan menjadi pembagian ke dalam slot yang bebas bentrok. Sumber: Rosen (2012), Ch. 10.3; Diestel (2017), Ch. 5.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan menempatkan dua penugasan guru yang sama pada slot yang sama. Jangan menghitung kelas sebagai konflik bila kedua penugasan menggunakan kelas berbeda dan tidak berbagi guru.</p>
  </details>
  <details>
  <summary><h3>E. Multigraf bipartit jadwal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperluas model jadwal ke multigraf, ketika pasangan guru-kelas dapat terhubung oleh lebih dari satu sisi. Sisi paralel mewakili penugasan berbeda yang tetap harus dijadwalkan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membedakan graf sederhana dari multigraf bipartit dalam pemodelan jadwal. Mahasiswa dapat menerapkan teorema garis König pada multigraf bipartit.</p>
  <h4>Poin bahasan</h4><p>Setiap sisi paralel mewakili satu kejadian penugasan yang berbeda, meskipun pasangan guru dan kelasnya sama. Teorema garis König tetap berlaku bagi multigraf bipartit, sehingga indeks kromatiknya sama dengan derajat maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Multigraf mengizinkan beberapa sisi berbeda dengan pasangan ujung yang sama, dan tetap dapat dipartisi menjadi bagian guru dan kelas. Derajat menghitung semua sisi paralel dengan kelipatannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk multigraf bipartit G berlaku χ′(G)=Δ(G). Catat setiap kejadian sebagai sisi tersendiri, hitung derajat dengan memperhitungkan pengulangan, lalu gunakan Δ sebagai jumlah slot minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika guru T₁ memiliki tiga penugasan berbeda dengan kelas K₁, graf memuat tiga sisi paralel T₁K₁; derajat T₁ dan K₁ masing-masing 3, sehingga χ′=3. Latihan: tambahkan satu sisi T₂K₂ dan hitung kembali Δ serta χ′.</p>
  <h4>Batas Cakupan</h4><p>Model multigraf tetap mengasumsikan setiap sisi adalah satu penugasan yang perlu ditempatkan pada satu slot. Penjadwalan berbobot, aliran maksimum, dan kendala tambahan di luar konflik simpul tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Perluasan ke sisi paralel menjaga model tetap tepat ketika pasangan sumber daya memiliki beberapa kejadian berulang. Sumber: Diestel (2017), Ch. 5.3; Cormen et al. (2022), Ch. 20.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggabungkan sisi paralel menjadi satu bila tiap sisi mewakili kejadian jadwal yang berbeda. Jangan menghitung derajat simpul hanya dari banyaknya tetangga berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sintesis: Dua Sisi, Kecocokan, dan Optimalitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum hubungan antara struktur bipartit, kecocokan, penutup simpul, dan pewarnaan sisi. Fokusnya adalah memilih teorema dan prosedur yang tepat untuk persoalan tak berbobot, sekaligus menandai batas menuju topik lain.</p>
  <details>
  <summary><h3>A. Peta implikasi 6 teorema dan yang gugur di non-bipartit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan karakterisasi bipartit dengan teorema kecocokan dan membedakan hasil yang memerlukan bipartisi dari hasil yang berlaku pada graf umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta enam hasil: karakterisasi bipartit melalui siklus ganjil, Hall, Berge, König untuk penutup simpul, teorema garis König, serta kondisi derajat Ore yang memberi kecocokan sempurna sebagai akibat adanya siklus Hamilton.</p>
  <h4>Poin bahasan</h4><p>Graf bipartit tepat ketika tidak memuat siklus ganjil; pada graf bipartit, Hall mengkarakterisasi kecocokan yang menutup seluruh bagian yang ditugaskan, Berge mengkarakterisasi kecocokan maksimum melalui ketiadaan jalur penambah, dan teorema König menyatakan ν(G)=τ(G). Teorema garis König menyatakan χ′(G)=Δ(G) untuk graf bipartit. Untuk graf umum berorde genap |V|=2n (n≥2), kondisi Ore d(u)+d(v)≥2n bagi setiap pasangan simpul tak bertetangga u dan v menjamin adanya siklus Hamilton dan, akibatnya, kecocokan sempurna. Hall dan kesetaraan König tidak dapat diterapkan begitu saja pada graf non-bipartit; sebagai contoh, C₃ non-bipartit memiliki ν=1 dan τ=2.</p>
  <h4>Definisi &amp; notasi</h4><p>ν(G) adalah ukuran kecocokan maksimum, τ(G) ukuran penutup simpul minimum, χ′(G) bilangan kromatik sisi, dan Δ(G) derajat maksimum. Jalur penambah ialah jalur yang sisi-sisinya bergantian antara di luar dan di dalam kecocokan, dengan kedua ujung tidak tertutup kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan implikasi: tidak ada siklus ganjil ⇔ bipartit; bipartit dan |N(S)|≥|S| untuk setiap S pada satu bagian ⇔ ada kecocokan yang menutup bagian itu; tidak ada jalur penambah terhadap M ⇔ M maksimum; bipartit ⇒ ν=τ dan χ′=Δ. Kondisi Ore yang disebut di sini berlaku untuk graf sederhana berorde genap dan merupakan syarat cukup, bukan karakterisasi semua graf berkecocokan sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C₃, ν=1 karena hanya satu sisi dapat dipilih, sedangkan τ=2 karena satu simpul tidak menutup ketiga sisi. Pada C₄, graf bipartit dengan Δ=2, terdapat kecocokan sempurna berukuran 2, penutup simpul minimum berukuran 2, dan pewarnaan sisi dengan 2 warna. Periksa teorema mana dari peta yang berlaku pada kedua graf tersebut.</p>
  <h4>Batas Cakupan</h4><p>Teorema Ore di sini hanya digunakan sebagai syarat cukup melalui Hamiltonisitas; karakterisasi umum kecocokan sempurna pada graf bukan bipartit tidak dibahas. Pewarnaan simpul umum dengan χ(G)&gt;2 berada dalam Buku 23.</p>
  <h4>Keterkaitan</h4><p>Peta ini menyatukan karakterisasi bipartit, kecocokan, dan pewarnaan sisi. Sumber: Diestel (2017), Ch. 1.6 dan 2.1; Rosen (2012), Ch. 10.2, 10.3, dan 10.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ν=τ berlaku untuk semua graf, atau menyebut kondisi Ore sebagai syarat perlu dan cukup bagi kecocokan sempurna. Kondisi derajat Ore yang dipakai di sini cukup untuk menjamin Hamiltonisitas, sedangkan König memerlukan graf bipartit.</p>
  </details>
  <details>
  <summary><h3>B. Protokol kerja 6 tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan alur pemeriksaan dan penyelesaian masalah kecocokan tak berbobot dari model hingga verifikasi optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca memilih uji yang sesuai, menghitung kecocokan, dan menyajikan sertifikat optimalitas tanpa mencampuradukkan tujuan pemodelan.</p>
  <h4>Poin bahasan</h4><p>Enam tahapnya ialah menetapkan objek dan konflik; membangun graf serta memeriksa bipartisi; menentukan sasaran kecocokan; mencari kecocokan awal; menelusuri jalur penambah; lalu mengesahkan hasil dengan teorema atau sertifikat pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf bipartit G=(X∪Y,E), sisi xy menyatakan pasangan yang diizinkan. Kecocokan M⊆E tidak memiliki simpul bersama pada dua sisi berbeda. Sasaran dapat berupa ukuran maksimum, kecocokan sempurna, atau kecocokan yang menutup bagian X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tahap pemeriksaan Hall, hitung N(S) untuk himpunan S⊆X; jika |N(S)|&lt;|S|, kecocokan yang menutup X mustahil. Untuk mencari maksimum, telusuri jalur bergantian dari simpul X yang belum tertutup; jika ujung tak tertutup di Y ditemukan, balik status sisi pada jalur tersebut. Ulangi sampai tidak ada jalur penambah, lalu gunakan Berge untuk menyimpulkan optimalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil X={a,b,c}, Y={1,2,3}, dan E={a1,a2,b1,b2,c2,c3}. Kecocokan M={a1,b2,c3} menutup kedua bagian dan berukuran 3. Verifikasi Hall: untuk S={a,b}, N(S)={1,2}; untuk S={b,c}, N(S)={1,2,3}; periksa pula semua himpunan S⊆X dan jelaskan tahap protokol yang mengesahkan M.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini menangani kecocokan tak berbobot pada graf berhingga. Penelusuran tidak dimaksudkan sebagai pembahasan BFS/DFS umum, yang berada dalam Buku 28, dan tidak mengoptimalkan bobot penugasan.</p>
  <h4>Keterkaitan</h4><p>Urutan uji Hall, pencarian jalur penambah, dan sertifikasi Berge mendukung penyelesaian sistematis. Sumber: Rosen (2012), Ch. 10.3; Cormen et al. (2022), Ch. 20.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kecocokan maksimum hanya karena algoritme berhenti menemukan pasangan secara kasatmata. Kesimpulan itu memerlukan ketiadaan jalur penambah, bukan sekadar kegagalan satu urutan pencarian.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan ν, τ, dan χ′ pada 1 graf yang sama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan tiga parameter pada graf bipartit konkret agar ukuran kecocokan, penutup simpul, dan pewarnaan sisi tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan ν(G), τ(G), dan χ′(G) sebagai ukuran yang berbeda, meskipun dua di antaranya sama menurut teorema König.</p>
  <h4>Poin bahasan</h4><p>Gunakan graf lengkap bipartit K₂,₃ dengan bagian X={u,v} dan Y={1,2,3}. Graf ini memiliki enam sisi; derajat u dan v adalah 3, sedangkan derajat setiap simpul Y adalah 2, sehingga Δ=3.</p>
  <h4>Definisi &amp; notasi</h4><p>ν(G) menghitung banyak sisi dalam kecocokan maksimum; τ(G) menghitung banyak simpul dalam penutup simpul minimum; χ′(G) menghitung banyak warna minimum untuk mewarnai sisi sehingga sisi yang bertemu tidak sewarna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam K₂,₃, ν=2 karena hanya ada dua simpul di bagian X dan pasangan u1,v2 menunjukkan ukuran 2 tercapai. τ=2 menurut teorema König; secara langsung, {u,v} menutup semua sisi, sedangkan satu simpul tidak cukup. χ′=3 menurut teorema garis König karena Δ=3; tiga sisi yang bertemu di u memerlukan tiga warna.</p>
  <h4>Contoh &amp; latihan</h4><p>Warnai sisi-sisi dengan tiga warna: beri warna pertama pada u1 dan v2, warna kedua pada u2 dan v3, serta warna ketiga pada u3 dan v1. Tiap pasangan sisi sewarna saling lepas. Latihan: tunjukkan bahwa ukuran kecocokan tidak dapat menjadi 3, meskipun pewarnaan sisi menggunakan 3 warna.</p>
  <h4>Batas Cakupan</h4><p>Parameter χ′ dibahas untuk sisi graf bipartit. Pewarnaan simpul dan bilangan kromatik χ(G) bukan sasaran subbab ini.</p>
  <h4>Keterkaitan</h4><p>Kₘ,ₙ memperlihatkan kesetaraan ν=τ sekaligus χ′=Δ pada graf bipartit, tanpa menyamakan makna ketiga parameter. Sumber: Diestel (2017), Ch. 2.1 dan 5.3; Rosen (2012), Ch. 10.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap χ′=ν atau χ′=τ karena pada contoh tertentu nilainya berdekatan. Pada K₂,₃, nilainya ν=2, τ=2, dan χ′=3.</p>
  </details>
  <details>
  <summary><h3>D. Sisi kritis vs cadangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan sisi yang wajib muncul pada setiap kecocokan maksimum dari sisi alternatif yang dapat diganti tanpa mengubah ukuran maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peran suatu sisi melalui perbandingan antara kecocokan maksimum sebelum dan sesudah sisi itu dihapus.</p>
  <h4>Poin bahasan</h4><p>Untuk sisi e, jika ν(G−e)&lt;ν(G), maka e kritis bagi ukuran maksimum. Jika ν(G−e)=ν(G), sisi tersebut bukan sisi kritis untuk ukuran itu dan dapat disebut cadangan dalam konteks mempertahankan nilai maksimum. Status ini bergantung pada graf dan sasaran yang sedang dikaji.</p>
  <h4>Definisi &amp; notasi</h4><p>G−e adalah graf yang diperoleh dengan menghapus sisi e beserta mempertahankan semua simpul. Sisi yang kritis bagi ukuran maksimum terdapat pada setiap kecocokan maksimum; sisi cadangan tidak harus terdapat pada semua kecocokan maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ν(G) dan ν(G−e). Contoh konkret: ambil komponen K₂ dengan sisi xy dan komponen K₁,₂ dengan sisi pa dan pb. Graf gabungan memiliki ν=2: sisi xy wajib dipilih dan satu dari pa,pb dipilih. Setelah xy dihapus, ν=1, sehingga xy kritis. Setelah pa dihapus, ν tetap 2 melalui {xy,pb}, sehingga pa cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf pada poin bahasan, daftar semua kecocokan maksimum adalah {xy,pa} dan {xy,pb}. Pastikan keduanya berukuran 2, lalu uji penghapusan pb dan bandingkan nilai ν sebelum dan sesudahnya.</p>
  <h4>Batas Cakupan</h4><p>Istilah kritis dan cadangan di sini merujuk khusus pada perubahan ukuran kecocokan maksimum akibat penghapusan satu sisi. Analisis sensitivitas berbobot tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Penghapusan sisi dan pencarian kecocokan maksimum menghubungkan struktur solusi dengan sertifikat Berge. Sumber: Diestel (2017), Ch. 2.1; Cormen et al. (2022), Ch. 20.2.</p>
  <h4>Kesalahan umum</h4><p>Menyebut sisi cadangan sebagai sisi yang tidak pernah dipakai. Pada contoh, pa muncul dalam satu kecocokan maksimum, tetapi penghapusannya tidak menurunkan ν(G).</p>
  </details>
  <details>
  <summary><h3>E. Peta jembatan ke Hungarian, Gale-Shapley, Max-Flow, Tutte</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan kecocokan bipartit tak berbobot di antara persoalan optimisasi dan teori pencocokan lain tanpa memasukkan materi yang menjadi cakupan cabang atau buku berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan model penugasan perlu beralih dari kecocokan tak berbobot ke algoritme berbobot, pencocokan stabil, aliran, atau karakterisasi graf umum.</p>
  <h4>Poin bahasan</h4><p>Hungarian menangani penugasan berbobot dan meminimumkan atau memaksimumkan biaya; Gale-Shapley mencari pencocokan stabil berdasarkan preferensi; Max-Flow dapat memodelkan kapasitas dan aliran yang lebih umum; teorema Tutte memberi kriteria kecocokan sempurna pada graf umum. Keempatnya menjawab persoalan yang berbeda dari pencarian kecocokan maksimum bipartit tak berbobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penugasan tak berbobot, sisi menyatakan kelayakan dan tujuan lazimnya memaksimumkan jumlah pasangan. Pada penugasan berbobot, setiap sisi memiliki biaya atau nilai. Stabilitas memerlukan preferensi dan ketiadaan pasangan penghalang; kapasitas aliran membatasi jumlah yang melewati sisi atau simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih model menurut informasi: gunakan kecocokan dan Hall bila setiap pasangan layak bernilai sama; Hungarian bila ada bobot; Gale-Shapley bila pasangan memiliki urutan preferensi dan stabilitas menjadi syarat; Max-Flow bila terdapat kapasitas dan konservasi aliran; Tutte bila yang dicari adalah kecocokan sempurna pada graf umum. Untuk penugasan 1-ke-1 berbiaya nol, graf bipartit dan kecocokan maksimum sudah memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat siswa hendak ditempatkan pada tiga proyek, dengan sisi kelayakan E={s₁p₁,s₁p₂,s₂p₁,s₃p₂,s₃p₃,s₄p₃}. Karena ada empat siswa dan hanya tiga proyek, kecocokan maksimum paling besar 3; pilihan {s₁p₁,s₃p₂,s₄p₃} mencapai 3. Jika tiap pasangan diberi biaya, pertanyaan berubah menjadi penugasan berbobot; jika siswa dan proyek memiliki preferensi, ukuran maksimum saja tidak menilai kestabilan.</p>
  <h4>Batas Cakupan</h4><p>Algoritme Hungarian berada pada cabang Matematika Terapan; Gale-Shapley, Max-Flow umum, dan teorema Tutte hanya diperkenalkan sebagai jembatan. Aliran maksimum umum merupakan cakupan Buku 31.</p>
  <h4>Keterkaitan</h4><p>Pembedaan model mencegah penggunaan teorema kecocokan tak berbobot untuk tujuan biaya, stabilitas, kapasitas, atau graf umum. Sumber: Cormen et al. (2022), Ch. 20.2 dan 25.1; Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecocokan maksimum selalu merupakan penugasan berbiaya minimum atau pencocokan stabil. Keduanya memerlukan data dan kriteria tambahan yang tidak terkandung dalam graf kelayakan tak berbobot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus: Penempatan Siswa Magang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan kelayakan penempatan delapan siswa pada delapan posisi sebagai graf bipartit, memeriksa kecocokan sempurna, dan menguji dampak perubahan kelayakan. Pembahasan dibatasi pada penugasan tak berbobot; preferensi berbobot dan optimasi biaya tidak dibahas.</p>
  <details>
  <summary><h3>A. Data Siswa, Posisi, dan Matriks Kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan data kasus sebagai sisi-sisi yang menghubungkan siswa dengan posisi yang dapat mereka isi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan data kelayakan secara konsisten dalam bentuk himpunan sisi dan matriks biner berukuran 8 × 8.</p>
  <h4>Poin bahasan</h4><p>Himpunan siswa ialah S = {S1, S2, S3, S4, S5, S6, S7, S8}, sedangkan himpunan posisi ialah P = {P1, P2, P3, P4, P5, P6, P7, P8}. Sisi kelayakan adalah S1:{P1,P2}, S2:{P1,P3}, S3:{P2,P3}, S4:{P2,P4}, S5:{P4,P5}, S6:{P5,P6}, S7:{P6,P7}, dan S8:{P6,P8}. Matriks berikut menggunakan 1 untuk posisi yang layak dan 0 untuk posisi yang tidak layak.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf kasus ialah G = (S ∪ P, E), dengan E ⊆ S × P. Entri aᵢⱼ = 1 tepat ketika siswa Sᵢ layak menempati posisi Pⱼ. Matriks disusun dengan baris S1 sampai S8 dan kolom P1 sampai P8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks kelayakannya ialah
  <br>    P1 P2 P3 P4 P5 P6 P7 P8
  <br>S1  1  1  0  0  0  0  0  0
  <br>S2  1  0  1  0  0  0  0  0
  <br>S3  0  1  1  0  0  0  0  0
  <br>S4  0  1  0  1  0  0  0  0
  <br>S5  0  0  0  1  1  0  0  0
  <br>S6  0  0  0  0  1  1  0  0
  <br>S7  0  0  0  0  0  1  1  0
  <br>S8  0  0  0  0  0  1  0  1.
  <br>Jumlah entri 1 ialah 2+2+2+2+2+2+2+2 = 16, sehingga |E| = 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah derajat sisi siswa adalah 16. Derajat posisi berturut-turut P1 sampai P8 ialah 2, 3, 2, 2, 2, 3, 1, 1; jumlahnya 16, sesuai dengan jumlah sisi. Latihan: periksa baris S6 dan jelaskan mengapa S6 layak untuk P5 dan P6 saja.</p>
  <h4>Batas Cakupan</h4><p>Data menyatakan kelayakan biner, bukan tingkat kesukaan, kapasitas lebih dari satu siswa per posisi, atau biaya penempatan.</p>
  <h4>Keterkaitan</h4><p>Representasi graf bipartit dan matriks ketetanggaan mendukung pemodelan data kelayakan. Sumber: Diestel (2017), Ch. 1.6; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan 0 sebagai penempatan yang kurang disukai; 0 berarti penempatan tersebut tidak layak menurut data. Jangan menghitung sisi dua kali saat memeriksa jumlah entri 1.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Bipartit dan Efek Domino Reduksi Daun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa struktur dua sisi dan menunjukkan bagaimana simpul berderajat satu memaksa pilihan pada kecocokan sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan graf kasus bipartit dan menurunkan penempatan paksa melalui penghapusan pasangan daun secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Setiap sisi menghubungkan satu simpul di S dengan satu simpul di P, sehingga partisi S dan P tidak saling beririsan dan setiap sisi melintasi partisi. Pada data awal, P7 hanya bertetangga dengan S7 dan P8 hanya dengan S8. Keduanya berderajat satu, sehingga dalam kecocokan sempurna S7 harus dipasangkan dengan P7 dan S8 dengan P8.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bipartit memiliki partisi simpul yang setiap sisinya menghubungkan dua partisi berbeda. Derajat d(v) ialah banyaknya sisi yang bersisian dengan v. Daun ialah simpul berderajat satu; pasangan daun dengan tetangga tunggalnya wajib digunakan jika semua simpul hendak tertutup oleh kecocokan sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menetapkan S8–P8 dan S7–P7, hapus kedua pasangan itu beserta simpulnya. Pada graf sisa setelah menghapus S7–P7 dan S8–P8, tersisa S1–S6 dan P1–P6: P6 hanya bertetangga dengan S6 sehingga memaksa S6–P6; setelah itu P5 hanya bertetangga dengan S5 sehingga memaksa S5–P5; selanjutnya P4 hanya bertetangga dengan S4 sehingga memaksa S4–P4, menyisakan {S1,S2,S3} untuk {P1,P2,P3}.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu penyelesaian bagian akhir ialah S4–P4, S5–P5, S6–P6, S7–P7, S8–P8, disusul S1–P2, S2–P1, S3–P3. Latihan: tunjukkan bahwa ketiga sisi S1–P2, S2–P1, S3–P3 tidak berbagi simpul.</p>
  <h4>Batas Cakupan</h4><p>Reduksi daun dipakai sebagai penalaran untuk kasus ini, bukan sebagai pengganti algoritme umum pencarian kecocokan maksimum.</p>
  <h4>Keterkaitan</h4><p>Pemartisian graf bipartit dan kriteria siklus ganjil memberi dasar verifikasi struktur; daun menjelaskan pilihan paksa pada kasus penugasan. Sumber: Diestel (2017), Ch. 1.6, 2.1; Rosen (2012), Ch. 10.2.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa S6–P5 dipaksa setelah S7–P7 dan S8–P8; pada tahap itu P6 berderajat satu pada graf tersisa, sehingga yang dipaksa ialah S6–P6, lalu S5–P5 dan S4–P4.</p>
  </details>
  <details>
  <summary><h3>C. Kecocokan Sempurna dan Gangguan pada S4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kecocokan sempurna pada data awal dengan data gangguan ketika kelayakan S4 dibatasi menjadi {P2}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan penempatan awal berukuran 8 dan menentukan batas atas serta pencapaian ukuran 7 setelah gangguan.</p>
  <h4>Poin bahasan</h4><p>Pada data awal, pasangan S1–P1, S2–P3, S3–P2, S4–P4, S5–P5, S6–P6, S7–P7, S8–P8 membentuk kecocokan sempurna. Pada gangguan, sisi S4–P4 dihapus sehingga S4 hanya bertetangga dengan P2. Empat siswa S1, S2, S3, S4 kemudian hanya memiliki tiga posisi tetangga, yaitu P1, P2, P3.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan ialah himpunan sisi yang tidak memiliki simpul ujung bersama. Kecocokan sempurna menutup semua simpul pada kedua partisi. Untuk X ⊆ S, N(X) ialah himpunan posisi yang bertetangga dengan setidaknya satu siswa di X. Defisiensi Hall pada X ialah |X| − |N(X)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Data awal memiliki kecocokan berukuran 8, sama dengan |S| = |P|. Pada gangguan, X = {S1,S2,S3,S4} memiliki N(X) = {P1,P2,P3}; jadi |X| = 4, |N(X)| = 3, dan defisiensinya 1. Teorema Hall meniadakan kecocokan yang menutup keempat siswa tersebut, sehingga ukuran kecocokan maksimum paling besar 3+4 = 7. Ukuran 7 tercapai oleh S1–P1, S2–P3, S4–P2, S5–P4, S6–P5, S7–P7, S8–P8. Posisi P6 dan siswa S3 tidak tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kecocokan ukuran 7 yang diberikan, sisi-sisinya memakai tujuh posisi berbeda: P1, P2, P3, P4, P5, P7, P8. Latihan: verifikasi bahwa S3 tidak dapat ditambahkan tanpa menghapus salah satu pasangan karena tetangga S3 hanya P2 dan P3, yang sudah terpakai.</p>
  <h4>Batas Cakupan</h4><p>Analisis gangguan hanya mengubah himpunan kelayakan S4; tidak ada perubahan pada jumlah siswa, jumlah posisi, atau kelayakan siswa lain.</p>
  <h4>Keterkaitan</h4><p>Kecocokan sempurna bipartit dicirikan oleh syarat Hall; teorema Berge menghubungkan kemaksimalan dengan ketiadaan jalur penambah. Sumber: Diestel (2017), Ch. 2.1; Rosen (2012), Ch. 10.3; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut ukuran 7 sebagai kecocokan sempurna: satu siswa dan satu posisi tidak tertutup. Jangan pula menyamakan syarat |X| ≤ |N(X)| dengan kecukupan jika hanya memeriksa satu subset; kegagalan pada subset yang ditampilkan sudah cukup untuk membuktikan tidak adanya kecocokan sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Peta Risiko: Sisi Kritis dan Fleksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan sisi yang berperan dalam rantai penempatan dari pilihan alternatif pada kelompok siswa awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dampak penghapusan sisi pada kecocokan sempurna dan menghindari pelabelan risiko yang tidak didukung oleh pemeriksaan graf.</p>
  <h4>Poin bahasan</h4><p>S8 hanya memiliki P6 dan P8, sedangkan S4 memiliki P2 dan P4. Sisi S8–P8 dan S7–P7 merupakan pilihan paksa dalam kecocokan sempurna data awal. Sisi S4–P4 juga kritis: tanpa sisi itu, S4 harus menempati P2, yang memaksa S3–P3, S2–P1, dan kemudian S1 kehilangan kedua pilihan P1 serta P2. Sebaliknya, sisi S5–P4 bukan sisi kritis karena kecocokan sempurna masih dapat disusun tanpa sisi tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam kajian ini, sisi disebut kritis bagi kecocokan sempurna jika penghapusannya membuat graf tidak memiliki kecocokan sempurna. Sebuah pilihan disebut fleksibel jika terdapat kecocokan sempurna lain yang menggunakan pilihan berbeda pada bagian terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji sisi e, bandingkan ν(G) dan ν(G − e). Pada graf awal ν(G) = 8. Untuk e = S4–P4, gangguan memberi ν(G − e) ≤ 7 dengan subset Hall {S1,S2,S3,S4} yang bertetangga dengan {P1,P2,P3}. Untuk e = S5–P4, kecocokan S1–P1, S2–P3, S3–P2, S4–P4, S5–P5, S6–P6, S7–P7, S8–P8 tetap berukuran 8; maka sisi itu tidak kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kelompok S1, S2, S3 terdapat dua pola penempatan sempurna: S1–P1, S2–P3, S3–P2; atau S1–P2, S2–P1, S3–P3. Latihan: buktikan bahwa pilihan S1–P1, S2–P1 tidak dapat muncul bersama karena keduanya memakai P1.</p>
  <h4>Batas Cakupan</h4><p>Istilah risiko mengacu pada ketahanan keberadaan kecocokan sempurna terhadap penghapusan sisi, bukan penilaian probabilitas, mutu magang, atau kepentingan sosial suatu posisi.</p>
  <h4>Keterkaitan</h4><p>Uji sisi melalui perubahan ukuran kecocokan terkait dengan jalur penambah dan teorema Berge; syarat Hall membantu menerangkan kegagalan sisi S4–P4. Sumber: Diestel (2017), Ch. 2.1, 5.3; Cormen et al. (2022), Ch. 25.1.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut seluruh sisi S4–P4 sampai S8–P8 kritis hanya karena tampak berurutan. Penghapusan S5–P4 tidak merusak kecocokan sempurna, sedangkan penghapusan S4–P4 merusaknya.</p>
  </details>
  <details>
  <summary><h3>E. Laporan Akhir dalam Empat Blok Siap Pakai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum hasil kajian menjadi empat blok naskah yang dapat dipindahkan ke laporan penempatan tanpa mengubah kesimpulan matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan ringkasan data, verifikasi model, hasil penempatan, dan risiko sisi dalam format yang ringkas serta dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Blok laporan mencakup spesifikasi data, validitas graf, hasil kecocokan, serta tindakan mitigasi terhadap sisi yang kritis bagi kelayakan penempatan penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran kecocokan maksimum ditulis ν(G). Penempatan penuh berarti ν(G) = 8. Pada data gangguan S4:{P2}, subset Hall X = {S1,S2,S3,S4} memiliki |X| = 4, |N(X)| = 3, dan defisiensi 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Blok 1, Data: terdapat 8 siswa, 8 posisi, dan 16 pasangan kelayakan; graf dibentuk dengan satu sisi untuk setiap pasangan layak. Blok 2, Verifikasi: graf bipartit dengan partisi S dan P; derajat posisi P1 sampai P8 ialah 2, 3, 2, 2, 2, 3, 1, 1. Blok 3, Hasil: kecocokan sempurna awal ialah {S1–P1, S2–P3, S3–P2, S4–P4, S5–P5, S6–P6, S7–P7, S8–P8}; setelah S4 dibatasi menjadi {P2}, ukuran maksimum menjadi 7. Blok 4, Risiko: S4–P4 kritis bagi penempatan penuh; pertahankan atau pulihkan kelayakan tersebut sebelum menjanjikan penempatan 8/8.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa konsistensi Blok 3: delapan sisi yang dicantumkan memakai setiap siswa dan setiap posisi tepat satu kali. Latihan: tulis ulang hasil gangguan dengan menyebutkan siswa dan posisi yang tidak tertutup pada kecocokan ukuran 7 yang telah diberikan.</p>
  <h4>Batas Cakupan</h4><p>Keempat blok merupakan laporan kelayakan kombinatorial, bukan rekomendasi mutu siswa, pemeringkatan posisi, atau perhitungan penugasan berbobot.</p>
  <h4>Keterkaitan</h4><p>Ringkasan memakai model graf bipartit, kecocokan sempurna, dan syarat Hall untuk menyatakan kelayakan penempatan. Sumber: Rosen (2012), Ch. 10.2, 10.3; Diestel (2017), Ch. 2.1.</p>
  <h4>Kesalahan umum</h4><p>Jangan melaporkan 8/8 setelah gangguan S4 karena subset Hall menunjukkan defisiensi 1. Jangan menyajikan kecocokan ukuran 7 sebagai penempatan lengkap, meskipun tujuh pasangan yang dipilih semuanya valid.</p>
  </details>
</details>
