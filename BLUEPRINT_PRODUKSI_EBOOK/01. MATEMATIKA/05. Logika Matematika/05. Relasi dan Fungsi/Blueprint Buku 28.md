<h1>Relasi Ekuivalen, Partisi, dan Urutan Parsial</h1>
<h2>Daftar Bab Buku 28</h2>
<p><strong>Batas Cakupan:</strong> Buku <em>Relasi Ekuivalen, Partisi, dan Urutan Parsial</em> membahas relasi ekuivalen (refleksif, simetris, transitif), kelas ekuivalen dan himpunan hasil bagi, teorema korespondensi dua arah dengan partisi, kongruensi modulo, urutan parsial (poset), diagram Hasse, unsur ekstrem serta batas atas/bawah (LUB/GLB), perbandingan dengan urutan total dan leksikografis, hingga kajian kasus pengelompokan siswa dan barang gudang. Sifat dasar relasi berada di Buku 26, partisi himpunan murni berada di Buku 25, sedangkan teori kisi dan urutan lanjut berada pada jenjang S2.</p>
<p><strong>Konvensi Notasi &amp; Sumber Utama:</strong> Relasi ekuivalen dilambangkan $R$ atau $\sim$ dengan kelas $[a]_R$; kongruensi modulo ditulis $a \equiv b \pmod m$; urutan parsial ditulis $(S, \preccurlyeq)$. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>, <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>, <a href="https://philomatica.org/wp-content/uploads/2013/01/Bloch20001.pdf">Bloch (2011)</a>, dan <a href="https://web.stanford.edu/class/archive/cs/cs103/cs103.1126/handouts/060%20Relations.pdf">Stanford CS103 (2012)</a>.</p>
<details>
<summary><h2>Bab 1: Pengertian dan sifat relasi ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengertian relasi ekuivalen melalui tiga sifat dasarnya, contoh, dan cara memeriksanya dengan tabel, matriks, serta digraf. Pembahasan dibatasi pada relasi di satu himpunan; partisi yang dihasilkan dan urutan parsial dibahas pada bab berikutnya. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Syarat refleksif, simetris, dan transitif pada himpunan A</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengenalkan tiga aksioma yang harus dipenuhi sekaligus agar suatu relasi pada himpunan menjadi relasi ekuivalen. Pemeriksaan dilakukan terhadap seluruh unsur atau pasangan yang relevan, bukan hanya terhadap beberapa contoh yang mendukung dugaan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan apakah relasi pada himpunan berhingga memenuhi sifat refleksif, simetris, dan transitif dengan memeriksa pasangan-pasangannya.</p>
<h4>Poin bahasan</h4><ul><li>Refleksif berarti setiap unsur berelasi dengan dirinya sendiri.</li><li>Simetris berarti arah pasangan dapat dibalik tanpa mengubah kebenaran relasi.</li><li>Transitif berarti dua hubungan berurutan mengharuskan adanya hubungan langsung dari unsur pertama ke unsur ketiga.</li><li>Ketiga sifat harus berlaku serentak; kegagalan satu sifat saja cukup untuk menyatakan relasi bukan ekuivalen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi biner $R$ pada himpunan $A$ adalah relasi ekuivalen jika memenuhi: refleksif, yaitu $\forall a\in A,\ aRa$; simetris, yaitu $\forall a,b\in A,\ aRb\Rightarrow bRa$; dan transitif, yaitu $\forall a,b,c\in A,\ (aRb\land bRc)\Rightarrow aRc$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa refleksivitas, uji semua pasangan $(a,a)$; untuk simetri, uji bahwa setiap $(a,b)\in R$ disertai $(b,a)\in R$; dan untuk transitivitas, uji setiap rangkaian $(a,b),(b,c)\in R$ terhadap keberadaan $(a,c)\in R$. Catat hasil tiap uji secara terpisah sebelum menyimpulkan apakah $R$ ekuivalen.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{1,2\}$ dan $R=A\times A=\{(1,1),(1,2),(2,1),(2,2)\}$. Semua pasangan diagonal ada, pasangan luar diagonal hadir berpasangan, dan setiap pasangan hasil komposisi juga anggota $R$; jadi $R$ ekuivalen. Latihan: untuk $S=\{(1,1),(2,2),(1,2),(2,1)\}$ pada $A=\{1,2\}$, tuliskan hasil uji ketiga sifat dan simpulkan apakah $S$ ekuivalen.</p>
<h4>Batas Cakupan</h4><p>Subbab ini belum membahas kelas ekuivalensi atau pembentukan partisi; kedua topik tersebut ditempatkan pada bab tentang partisi.</p>
<h4>Keterkaitan</h4><p>Konsep relasi biner menjadi prasyarat, sedangkan penalaran dengan kuantor dan implikasi mendukung pembuktian; Rosen (2019) menyajikan sifat-sifat relasi dalam konteks matematika diskret.</p>
<h4>Kesalahan umum</h4><p>Menguji satu atau dua pasangan saja tidak cukup untuk membuktikan sifat universal pada seluruh unsur himpunan.</p>
</details>
<details>
<summary><h3>B. Contoh relasi kesamaan (=) dan kesebangunan segitiga</h3></summary>
<p><strong>Brief:</strong> Kesamaan bilangan dan kesebangunan segitiga memperlihatkan bahwa relasi ekuivalen dapat diterapkan pada objek yang berbeda jenis. Dalam setiap contoh, objek dan makna relasi perlu dinyatakan sebelum tiga sifat diperiksa.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menjelaskan mengapa kesamaan pada bilangan real dan kesebangunan pada segitiga memenuhi tiga aksioma relasi ekuivalen.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan membandingkan suatu objek dengan objek yang nilainya sama.</li><li>Kesebangunan membandingkan bentuk segitiga melalui kesamaan sudut bersesuaian atau perbandingan sisi bersesuaian.</li><li>Pemeriksaan simetri dan transitivitas memerlukan perhatian pada kesetaraan nilai atau kesesuaian bentuk.</li><li>Relasi didefinisikan pada himpunan objek yang telah ditentukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada himpunan bilangan real $\mathbb{R}$, tetapkan $xRy$ jika dan hanya jika $x=y$. Pada himpunan semua segitiga, tetapkan $T_1\sim T_2$ jika dan hanya jika kedua segitiga sebangun, yakni sudut-sudut bersesuaian sama besar dan sisi-sisi bersesuaian sebanding.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kesamaan, gunakan sifat $x=x$, $x=y\Rightarrow y=x$, dan $(x=y\land y=z)\Rightarrow x=z$. Untuk kesebangunan, periksa bahwa setiap segitiga sebangun dengan dirinya, kesebangunan berlaku dua arah, dan faktor skala antara sisi bersesuaian dapat dikalikan untuk menghubungkan kesebangunan berturut-turut.</p>
<h4>Contoh &amp; latihan</h4><p>Segitiga dengan sisi $3,4,5$ sebangun dengan segitiga bersisi $6,8,10$ karena perbandingan sisi bersesuaiannya semuanya $2$; hubungan itu berlaku sebaliknya dengan faktor $1/2$. Jika segitiga ketiga bersisi $9,12,15$, segitiga pertama dan ketiga juga sebangun dengan faktor $3$. Latihan: uji ketiga aksioma pada relasi kesamaan di $\{0,1,2\}$ dan jelaskan mengapa urutan korespondensi sisi perlu dinyatakan saat membandingkan segitiga.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan kriteria kongruensi atau pembuktian geometri secara lengkap; fokusnya adalah struktur relasinya.</p>
<h4>Keterkaitan</h4><p>Kesamaan dan kesebangunan menggunakan gagasan kesetaraan yang mendasari kelas ekuivalensi pada bab selanjutnya; Hammack (2018) mendukung penggunaan definisi dan pembuktian untuk menguji sifat tersebut.</p>
<h4>Kesalahan umum</h4><p>Kesebangunan tidak berarti ukuran sisi harus sama, melainkan perbandingan sisi bersesuaian harus sama dan sudut bersesuaian tetap sama besar.</p>
</details>
<details>
<summary><h3>C. Contoh relasi ekuivalen berbasis panjang string dan bulan lahir</h3></summary>
<p><strong>Brief:</strong> Relasi ekuivalen dapat mengelompokkan objek berdasarkan satu ciri yang sama meskipun objeknya tidak identik. Panjang string dan bulan lahir menjadi contoh sederhana untuk membedakan kesamaan objek dari kesamaan nilai atribut.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mendefinisikan relasi berdasarkan atribut dan membuktikan ketiga sifatnya pada himpunan string atau orang yang ditentukan.</p>
<h4>Poin bahasan</h4><ul><li>Panjang string adalah bilangan bulat tak negatif yang terdefinisi untuk setiap string.</li><li>Kesamaan panjang bersifat refleksif, simetris, dan transitif karena kesamaan bilangan memiliki ketiga sifat tersebut.</li><li>Relasi kesamaan bulan lahir berlaku pada orang dalam himpunan yang dipilih.</li><li>Definisi atribut yang jelas mencegah ambiguitas pada objek yang dibandingkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada himpunan string $A$, tetapkan $uRv$ jika dan hanya jika $|u|=|v|$, dengan $|u|$ menyatakan panjang string. Pada himpunan orang $P$, tetapkan $xSy$ jika dan hanya jika bulan lahir $x$ sama dengan bulan lahir $y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk relasi panjang, tuliskan $uRv\Leftrightarrow |u|=|v|$ lalu gunakan ketiga sifat kesamaan bilangan; prosedur yang sama berlaku pada nomor bulan lahir. Jika atribut yang dibandingkan sama untuk setiap objek, relasi tersebut refleksif, simetris, dan transitif.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $A=\{\text{apel},\text{batu},\text{padi}\}$, panjang berturut-turut adalah $4,4,4$, sehingga setiap dua string dalam $A$ berelasi dan relasi itu ekuivalen. Untuk orang yang lahir pada Januari, Mei, dan Januari, pasangan orang pertama dan ketiga berelasi, sedangkan pasangan yang melibatkan orang kedua tidak. Latihan: pada $B=\{\text{rumah},\text{meja},\text{air}\}$, kelompokkan string menurut panjang dan periksa tiga aksioma.</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak membahas distribusi statistik panjang kata atau bulan lahir; perhatian hanya pada definisi dan sifat relasi.</p>
<h4>Keterkaitan</h4><p>Pengelompokan berdasarkan atribut menyiapkan pembahasan kelas ekuivalensi; Bloch (2011) memberi landasan pembuktian yang relevan untuk memeriksa implikasi dalam sifat transitif.</p>
<h4>Kesalahan umum</h4><p>String yang berelasi karena panjangnya sama belum tentu sama isi atau ejaannya.</p>
</details>
<details>
<summary><h3>D. Menguji mengapa relasi &lt; atau ⊥ gagal menjadi relasi ekuivalen</h3></summary>
<p><strong>Brief:</strong> Contoh relasi yang gagal memenuhi aksioma membantu memperjelas bahwa kemiripan atau keteraturan suatu relasi tidak otomatis menjadikannya ekuivalen. Kegagalan dapat dibuktikan dengan satu contoh tandingan untuk sifat yang tidak terpenuhi.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menunjukkan secara tepat aksioma yang gagal pada relasi kurang dari dan relasi tegak lurus.</p>
<h4>Poin bahasan</h4><ul><li>Relasi $<$ pada bilangan real tidak refleksif karena tidak ada $x<x$.</li><li>Relasi $<$ juga tidak simetris, sebab $1<2$ tetapi $2<1$ salah.</li><li>Relasi tegak lurus bergantung pada himpunan objek geometri yang dipilih.</li><li>Pada garis atau vektor tak nol, tegak lurus tidak refleksif; pada garis, relasi ini simetris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada $\mathbb{R}$, definisikan $xRy$ jika dan hanya jika $x<y$. Pada himpunan garis di bidang, definisikan $l\perp m$ jika dan hanya jika $l$ dan $m$ berpotongan membentuk sudut siku-siku.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyangkal refleksivitas, cari $a$ yang tidak memenuhi $aRa$; untuk menyangkal simetri, cari $a,b$ dengan $aRb$ tetapi bukan $bRa$. Relasi ekuivalen langsung gugur ketika salah satu aksioma terbukti gagal, sehingga tidak perlu menguji sifat lainnya untuk kesimpulan itu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $\mathbb{R}$, $2<5$ benar, tetapi $5<2$ salah; selain itu $2<2$ salah, sehingga $<$ bukan relasi ekuivalen. Untuk garis, garis horizontal tidak tegak lurus terhadap dirinya sendiri, sehingga $\perp$ tidak refleksif, meskipun jika $l\perp m$ maka $m\perp l$. Latihan: pada himpunan bilangan bulat, berikan satu contoh tandingan untuk simetri relasi $<$ dan satu untuk refleksivitas relasi $\perp$ pada garis bidang.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengklasifikasikan relasi urutan secara lengkap atau membahas geometri ruang; klasifikasi urutan parsial dibahas pada bab tersendiri.</p>
<h4>Keterkaitan</h4><p>Pemakaian contoh tandingan melanjutkan teknik pembuktian dasar; Stanford CS103 (2012) membahas relasi dan pengujian sifatnya dalam konteks diskret.</p>
<h4>Kesalahan umum</h4><p>Menyatakan relasi tegak lurus tidak simetris adalah keliru karena tegak lurus pada garis di bidang bersifat simetris, tetapi tetap gagal menjadi ekuivalen karena tidak refleksif.</p>
</details>
<details>
<summary><h3>E. Latihan verifikasi tiga aksioma relasi pada himpunan berhingga</h3></summary>
<p><strong>Brief:</strong> Himpunan berhingga memungkinkan pemeriksaan relasi secara sistematis dengan mendaftar pasangan dan rantai pasangan yang relevan. Latihan menekankan bukti lengkap, baik ketika relasi memenuhi semua aksioma maupun ketika ditemukan kegagalan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat memverifikasi tiga aksioma pada relasi yang diberikan di himpunan berhingga dan menyajikan alasan yang dapat diperiksa.</p>
<h4>Poin bahasan</h4><ul><li>Daftar pasangan berurutan membantu memastikan semua kasus tercakup.</li><li>Pasangan diagonal menguji refleksivitas.</li><li>Pasangan terbalik menguji simetri.</li><li>Rantai dua pasangan dengan unsur tengah yang sama menguji transitivitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $A=\{1,2,3\}$ dan relasi $R\subseteq A\times A$, syarat refleksif ialah $\{(1,1),(2,2),(3,3)\}\subseteq R$. Syarat simetris dan transitif diperiksa masing-masing dengan implikasi $aRb\Rightarrow bRa$ dan $(aRb\land bRc)\Rightarrow aRc$ untuk semua unsur terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun dahulu $R$ sebagai daftar pasangan; periksa tiga pasangan diagonal, lalu tandai setiap pasangan bukan diagonal bersama pasangan baliknya. Terakhir, untuk setiap pasangan $(a,b)$ dan $(b,c)$ dalam daftar, pastikan $(a,c)$ juga tercantum; tulis pasangan yang hilang jika syarat gagal.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan $R=\{(1,1),(2,2),(3,3),(1,2),(2,1)\}$. Relasi ini refleksif; dua pasangan luar diagonal saling berbalik, sehingga simetris; rantai yang melibatkan $1$ dan $2$ hanya menuntut pasangan yang sudah ada, sedangkan unsur $3$ hanya berelasi dengan dirinya, sehingga transitif. Jadi $R$ ekuivalen. Latihan terukur: uji $T=\{(1,1),(2,2),(3,3),(1,2),(2,3)\}$ pada $A$; tuliskan satu pasangan yang membuktikan kegagalan simetri dan satu pasangan yang dituntut oleh transitivitas.</p>
<h4>Batas Cakupan</h4><p>Latihan dibatasi pada relasi di himpunan berhingga kecil dan belum membahas pembuktian umum untuk himpunan tak berhingga.</p>
<h4>Keterkaitan</h4><p>Daftar pasangan memberi dasar bagi representasi matriks pada subbab berikut; Hammack (2018) menekankan pentingnya menyatakan alasan yang mencakup seluruh kasus dalam pembuktian.</p>
<h4>Kesalahan umum</h4><p>Memeriksa hanya pasangan yang tercantum tanpa menelusuri semua rantai berurutan dapat membuat pelanggaran transitivitas terlewat.</p>
</details>
<details>
<summary><h3>F. Penyajian matriks dan digraf untuk mengenali relasi ekuivalen</h3></summary>
<p><strong>Brief:</strong> Matriks dan digraf mengubah daftar pasangan menjadi tampilan yang memudahkan pemeriksaan pola relasi. Kedua representasi tidak menggantikan definisi: simpulan tetap harus merujuk pada refleksivitas, simetri, dan transitivitas.</p>
<h4>Tujuan</h4><p>Peserta didik dapat merepresentasikan relasi pada himpunan berhingga dengan matriks dan digraf serta menghubungkan pola representasi itu dengan tiga aksioma.</p>
<h4>Poin bahasan</h4><ul><li>Baris dan kolom matriks mengikuti urutan unsur himpunan yang ditetapkan.</li><li>Entri satu pada posisi $(i,j)$ menyatakan bahwa unsur baris berelasi dengan unsur kolom.</li><li>Refleksivitas tampak sebagai diagonal utama yang seluruh entrinya satu; simetri tampak sebagai kesamaan terhadap pencerminan diagonal.</li><li>Pada digraf, simpul mewakili unsur dan panah mewakili pasangan berelasi; transitivitas menuntut panah langsung ketika terdapat lintasan dua panah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $A=\{a_1,\ldots,a_n\}$, matriks relasi $M_R=[m_{ij}]$ didefinisikan dengan $m_{ij}=1$ jika $a_iRa_j$ dan $m_{ij}=0$ jika tidak. Digraf relasi memiliki simpul $a_i$ serta panah $a_i\to a_j$ tepat ketika $a_iRa_j$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa diagonal utama untuk refleksivitas dan bandingkan $m_{ij}$ dengan $m_{ji}$ untuk simetri. Untuk transitivitas, setiap kali $m_{ij}=1$ dan $m_{jk}=1$, pastikan $m_{ik}=1$; pada digraf, periksa apakah setiap lintasan dua panah $a_i\to a_j\to a_k$ memiliki panah $a_i\to a_k$.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2\}$, relasi semua pasangan memiliki matriks $M_R=\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Diagonalnya satu, matriksnya simetris, dan setiap komposisi pasangan tetap bernilai satu; digrafnya mempunyai dua simpul, masing-masing dengan gelang dan panah ke simpul lainnya, sehingga relasi ekuivalen. Latihan terukur: untuk $U=\{(1,1),(2,2),(1,2),(2,1)\}$ pada $\{1,2\}$, tulis matriksnya dan uji ketiga aksioma melalui matriks atau digraf.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya membahas representasi relasi berhingga dan tidak mengembangkan algoritma komputasi atau operasi matriks relasi secara mendalam.</p>
<h4>Keterkaitan</h4><p>Representasi visual merangkum pemeriksaan pada subbab E dan menjadi bekal untuk memahami struktur kelas ekuivalensi; Rosen (2019) membahas representasi relasi dalam matematika diskret.</p>
<h4>Kesalahan umum</h4><p>Matriks yang simetris dan memiliki diagonal utama bernilai satu belum tentu transitif; syarat lintasan dua panah tetap harus diperiksa.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Kelas ekuivalen dan elemen wakil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kelas ekuivalen sebagai himpunan anggota yang berhubungan dengan suatu elemen, serta cara menggunakan kelas-kelas itu untuk membentuk himpunan hasil bagi. Pembahasan mengandaikan relasi ekuivalensi sudah ditentukan pada himpunan yang menjadi domainnya; uraian umum tentang relasi dan sifat ekuivalensi dapat ditinjau dalam <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Definisi formal kelas ekuivalen [a]_R = {x ∈ A | x R a}</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan makna kelas ekuivalen dengan menyatakan secara eksplisit himpunan semesta, relasi, dan syarat keanggotaan. Penekanan diberikan pada perbedaan antara sebuah elemen dan kelas yang memuat elemen tersebut.</p>
<h4>Tujuan</h4><p>Pembaca dapat menuliskan kelas ekuivalen suatu elemen sebagai himpunan dan menentukan anggotanya dari definisi relasi yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Relasi $R$ harus dipahami sebagai relasi pada himpunan $A$.</li><li>Kelas ekuivalen memuat semua anggota $A$ yang berelasi dengan elemen acuan.</li><li>Urutan penulisan pasangan dalam relasi harus konsisten dengan definisi kelas yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika $R$ adalah relasi ekuivalensi pada $A$ dan $a\in A$, kelas ekuivalen $a$ adalah $[a]_R=\{x\in A\mid xRa\}$. Notasi ini menyatakan suatu himpunan bagian dari $A$, bukan satu elemen baru di luar $A$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menentukan $[a]_R$, periksa setiap $x\in A$ dan masukkan $x$ tepat ketika pernyataan $xRa$ benar. Jika relasi diberikan melalui suatu aturan, gunakan aturan itu secara langsung pada setiap kandidat dan jangan memasukkan elemen yang bukan anggota $A$.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{0,1,2,3,4,5\}$ dan definisikan $xRy$ jika $x$ dan $y$ memiliki sisa yang sama ketika dibagi $3$. Untuk $a=1$, pemeriksaan keenam elemen menunjukkan $[1]_R=\{1,4\}$, sebab hanya kedua bilangan itu yang bersisa $1$. Latihan: pada himpunan yang sama, tentukan $[2]_R$ dengan memeriksa seluruh anggota $A$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan bahwa relasi yang diberikan merupakan relasi ekuivalensi; pengujian refleksivitas, simetri, dan transitivitas dibahas pada materi relasi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pemahaman relasi sebagai himpunan pasangan berurutan; hasilnya menjadi dasar pembentukan hasil bagi dalam Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menuliskan anggota kelas dari seluruh bilangan tanpa membatasi pencarian pada himpunan $A$.</p>
</details>
<details>
<summary><h3>B. Sifat keanggotaan diri a ∈ [a]_R akibat refleksivitas</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan refleksivitas relasi dengan fakta bahwa setiap elemen berada di kelas ekuivalennya sendiri. Fakta tersebut menjadi pemeriksaan awal yang sederhana ketika kelas ditentukan dari suatu relasi ekuivalensi.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa $a\in[a]_R$ untuk setiap $a\in A$ ketika $R$ refleksif pada $A$.</p>
<h4>Poin bahasan</h4><ul><li>Refleksivitas berarti setiap elemen berelasi dengan dirinya sendiri.</li><li>Definisi kelas menerjemahkan relasi $aRa$ menjadi keanggotaan $a\in[a]_R$.</li><li>Keanggotaan diri merupakan konsekuensi langsung refleksivitas, bukan aturan terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada $A$ bersifat refleksif jika untuk setiap $a\in A$ berlaku $aRa$. Berdasarkan definisi $[a]_R=\{x\in A\mid xRa\}$, syarat $aRa$ menjadikan $a$ salah satu anggota himpunan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil sembarang $a\in A$; dari refleksivitas diperoleh $aRa$, lalu substitusikan $x=a$ pada definisi kelas sehingga $a\in[a]_R$. Langkah ini berlaku untuk semua $a$ karena pilihan awalnya sembarang (Hammack, 2018).</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{0,1,2,3,4,5\}$ dengan kongruensi modulo $3$, relasi bersifat refleksif karena setiap bilangan memiliki sisa yang sama dengan dirinya sendiri; misalnya $2R2$, sehingga $2\in[2]_R=\{2,5\}$. Latihan: tuliskan alasan satu baris bahwa $4\in[4]_R$ untuk relasi ini.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menyatakan bahwa keanggotaan diri saja cukup untuk membuktikan suatu relasi sebagai relasi ekuivalensi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah definisi kelas pada Subbab A dan konsep refleksivitas; sifat ini digunakan lagi saat membandingkan kelas dalam Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa suatu relasi ekuivalensi hanya karena setiap elemen berelasi dengan dirinya sendiri, sebab simetri dan transitivitas juga diperlukan.</p>
</details>
<details>
<summary><h3>C. Memilih dan membandingkan elemen wakil (representative) yang berbeda</h3></summary>
<p><strong>Brief:</strong> Elemen wakil adalah anggota yang dipilih untuk menamai atau menggambarkan sebuah kelas, tetapi pilihan nama tidak mengubah himpunan kelasnya. Subbab ini menjelaskan kapan dua wakil berbeda menghasilkan kelas yang sama dan kapan keduanya menghasilkan kelas yang terpisah.</p>
<h4>Tujuan</h4><p>Pembaca dapat membandingkan dua elemen wakil dan menentukan apakah kelas ekuivalennya sama berdasarkan hubungan di antara kedua elemen tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Setiap anggota dari kelas yang sama dapat dipilih sebagai wakil.</li><li>Untuk relasi ekuivalensi, dua wakil yang saling berelasi mempunyai kelas ekuivalen yang sama.</li><li>Pemilihan wakil yang praktis dapat menyederhanakan penulisan, tetapi tidak mengubah isi kelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Elemen $a\in A$ disebut wakil bagi kelas $[a]_R$. Jika $aRb$, maka $b$ merupakan anggota $[a]_R$; untuk relasi ekuivalensi, kelas yang dinamai oleh $a$ dan $b$ adalah sama, sehingga wakil yang berbeda dapat menamai satu himpunan yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan wakil $a$ dan $b$, tentukan lebih dahulu apakah $aRb$; jika ya, gunakan simetri dan transitivitas untuk menunjukkan bahwa setiap anggota $[a]_R$ berada di $[b]_R$ dan sebaliknya. Jika tidak, jangan langsung menyimpulkan kelasnya berbeda tanpa menggunakan karakterisasi pada Subbab D.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kongruensi modulo $3$ di $A=\{0,1,2,3,4,5\}$, elemen $1$ dan $4$ adalah wakil berbeda yang saling berelasi, sebab keduanya bersisa $1$; hasil perhitungannya ialah $[1]_R=\{1,4\}=[4]_R$. Latihan: pilih dua wakil berbeda dari kelas $[2]_R$ dan tunjukkan dengan sisa pembagian bahwa keduanya berelasi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemilihan wakil kanonis untuk struktur yang lebih lanjut, seperti kelas residu dalam sistem aritmetika modular.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah definisi kelas serta sifat simetri dan transitivitas; pembuktian kesamaan kelas secara umum diberikan pada Subbab D dan dibahas dalam Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengira dua notasi kelas pasti berbeda hanya karena simbol wakil di dalam kurung siku berbeda.</p>
</details>
<details>
<summary><h3>D. Karakterisasi a R b jika dan hanya jika [a]_R = [b]_R</h3></summary>
<p><strong>Brief:</strong> Subbab ini membuktikan kriteria utama untuk membandingkan kelas ekuivalen: dua elemen berelasi tepat ketika kelas yang mereka tentukan sama. Pembuktian dua arah memperlihatkan peran refleksivitas, simetri, dan transitivitas secara terpisah.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan kedua implikasi pada karakterisasi $aRb\iff[a]_R=[b]_R$ untuk relasi ekuivalensi $R$.</p>
<h4>Poin bahasan</h4><ul><li>Dari $aRb$, gunakan simetri dan transitivitas untuk mendapatkan kesamaan keanggotaan kelas.</li><li>Dari kesamaan kelas, gunakan refleksivitas agar $a$ berada dalam kelasnya sendiri.</li><li>Kesamaan kelas adalah kesamaan himpunan, sehingga perlu dibuktikan inklusi dalam dua arah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk relasi ekuivalensi $R$ pada $A$ dan $a,b\in A$, berlaku $aRb\iff[a]_R=[b]_R$. Tanda $\iff$ menyatakan dua implikasi: $aRb\Rightarrow[a]_R=[b]_R$ dan $[a]_R=[b]_R\Rightarrow aRb$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika $aRb$ dan $x\in[a]_R$, maka $xRa$; dari $aRb$ serta transitivitas diperoleh $xRb$, jadi $x\in[b]_R$, dan arah sebaliknya diperoleh dengan simetri pada $aRb$. Sebaliknya, jika $[a]_R=[b]_R$, refleksivitas memberi $aRa$, sehingga $a\in[a]_R=[b]_R$ dan definisi kelas menghasilkan $aRb$ (Rosen, 2019).</p>
<h4>Contoh &amp; latihan</h4><p>Pada kongruensi modulo $3$, $1R4$ karena $1$ dan $4$ memiliki sisa yang sama; memang $[1]_R=\{1,4\}=[4]_R$. Latihan: gunakan karakterisasi ini untuk menentukan apakah $[0]_R=[2]_R$ pada $A=\{0,1,2,3,4,5\}$, lalu berikan alasan berdasarkan relasi.</p>
<h4>Batas Cakupan</h4><p>Karakterisasi ini mengandaikan $R$ merupakan relasi ekuivalensi; tanpa sifat-sifat tersebut, implikasi dalam pembuktian tidak otomatis berlaku.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah definisi kelas dan tiga sifat relasi ekuivalensi; hasil ini menjadi alat untuk menunjukkan bahwa kelas-kelas berbeda saling lepas dalam Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Jangan membuktikan hanya satu inklusi lalu menyatakan kedua kelas sama, karena kesamaan himpunan memerlukan inklusi dalam dua arah.</p>
</details>
<details>
<summary><h3>E. Menentukan himpunan hasil bagi (quotient set) A/R pada contoh kecil</h3></summary>
<p><strong>Brief:</strong> Himpunan hasil bagi mengumpulkan semua kelas ekuivalen dari relasi yang sama pada himpunan semesta tertentu. Subbab ini melatih pembentukan hasil bagi secara eksplisit dan pemeriksaan agar tidak ada kelas yang hilang atau tercatat berulang.</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan $A/R$ pada himpunan berhingga dengan mengelompokkan semua elemen berdasarkan kelas ekuivalennya.</p>
<h4>Poin bahasan</h4><ul><li>Hasil bagi merupakan himpunan yang anggotanya adalah kelas-kelas ekuivalen.</li><li>Setiap elemen $A$ harus berada dalam suatu kelas dan kelas yang sama tidak dicatat dua kali.</li><li>Untuk relasi ekuivalensi, kelas-kelas membentuk partisi dari $A$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Himpunan hasil bagi relasi ekuivalensi $R$ pada $A$ ditulis $A/R=\{[a]_R\mid a\in A\}$. Anggota $A/R$ adalah himpunan bagian dari $A$, bukan elemen individual yang semula berada di $A$.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari satu elemen $a\in A$, tentukan seluruh $[a]_R$, lalu pilih elemen yang belum tercakup dan tentukan kelasnya; lanjutkan sampai semua elemen tercakup. Hilangkan pengulangan kelas yang sama, dengan memanfaatkan kriteria pada Subbab D untuk membandingkan kelas yang dibentuk dari wakil berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $A=\{0,1,2,3,4,5\}$ dan $xRy$ jika $x$ serta $y$ memiliki sisa sama ketika dibagi $3$, diperoleh $[0]_R=\{0,3\}$, $[1]_R=\{1,4\}$, dan $[2]_R=\{2,5\}$. Karena $[3]_R=[0]_R$, $[4]_R=[1]_R$, dan $[5]_R=[2]_R$, hasil baginya ialah $A/R=\big\{\{0,3\},\{1,4\},\{2,5\}\big\}$. Latihan: untuk relasi yang sama pada $A'=\{0,1,2,3,4\}$, tentukan seluruh kelas berbeda dan tuliskan $A'/R$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi contoh pada himpunan berhingga dan tidak membahas ukuran hasil bagi untuk himpunan tak berhingga.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah seluruh materi Subbab A–D; hasil bagi menghubungkan kelas ekuivalen dengan konsep partisi yang dipelajari lebih lanjut dalam Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah memasukkan setiap wakil sebagai kelas baru, padahal beberapa wakil dapat menghasilkan kelas yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Sifat saling lepas kelas ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa kelas-kelas ekuivalen membentuk kelompok yang saling lepas dan mencakup seluruh himpunan, lalu menerapkan hasil itu pada paritas dan penghitungan. Pembahasan berfokus pada relasi ekuivalen; urutan parsial dan penerapan penghitungan yang lebih lanjut dibahas di bagian lain buku ini. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Bukti bahwa dua kelas ekuivalen selalu sama atau saling lepas</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan sifat pokok kelas ekuivalen dari refleksivitas, simetri, dan transitivitas relasi. Hasilnya menyatakan bahwa dua kelas tidak mungkin beririsan sebagian: keduanya sama seluruhnya atau tidak mempunyai elemen bersama.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa untuk relasi ekuivalen $\sim$ pada himpunan $A$, setiap $x,y\in A$ memenuhi $[x]=[y]$ atau $[x]\cap[y]=\varnothing$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelas ekuivalen $[x]$ berisi semua anggota $A$ yang berelasi dengan $x$.</li>
<li>Jika kelas $[x]$ dan $[y]$ beririsan, pilih $z\in[x]\cap[y]$; berarti $z\sim x$ dan $z\sim y$.</li>
<li>Simetri dan transitivitas memungkinkan setiap anggota salah satu kelas dibuktikan berada di kelas yang lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk relasi ekuivalen $\sim$ pada $A$, kelas $x$ adalah $[x]=\{u\in A:u\sim x\}$. Dua himpunan saling lepas jika irisannya kosong, yaitu $[x]\cap[y]=\varnothing$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan $z\in[x]\cap[y]$. Untuk setiap $u\in[x]$, berlaku $u\sim x$ dan $x\sim z$ (dari $z\sim x$ serta simetri), sehingga $u\sim z$; dari $z\sim y$ diperoleh $u\sim y$, jadi $u\in[y]$. Maka $[x]\subseteq[y]$; dengan menukar peran $x$ dan $y$ diperoleh $[y]\subseteq[x]$, sehingga $[x]=[y]$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $\mathbb Z$, tetapkan $a\sim b$ jika $a-b$ habis dibagi $3$. Karena $0\sim3$ dan $0\sim6$, kelas $[0]=[\!3\!]=\{\ldots,-6,-3,0,3,6,\ldots\}$. Latihan: untuk relasi kongruensi modulo $4$, buktikan bahwa jika $[1]\cap[3]\ne\varnothing$, maka $[1]=[3]$; nyatakan pula apakah premisnya benar.</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini hanya menggunakan sifat ekuivalensi dan belum membahas banyaknya kelas; definisi relasi dan bukti sifat dasarnya menjadi prasyarat pada bab sebelumnya.</p>
<h4>Keterkaitan</h4>
<p>Sifat kesamaan atau saling lepas menjadi landasan untuk membuktikan bahwa semua kelas membentuk partisi, sebagaimana pembahasan relasi ekuivalen pada Rosen (2019).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu elemen bersama langsung membuktikan kesamaan kelas tanpa menunjukkan kedua inklusi himpunan.</p>
</details>
<details>
<summary><h3>B. Pembuktian gabungan seluruh kelas ekuivalen sama dengan A</h3></summary>
<p><strong>Brief:</strong> Subbab ini membuktikan bahwa setiap anggota himpunan dasar berada dalam suatu kelas ekuivalen dan setiap kelas tersebut hanya berisi anggota himpunan dasar. Bersama sifat pada Subbab A, hasil ini menunjukkan bahwa kelas-kelas ekuivalen merupakan partisi dari himpunan dasar.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan kesamaan $\bigcup_{x\in A}[x]=A$ dengan menunjukkan inklusi pada kedua arah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Setiap kelas $[x]$ merupakan himpunan bagian dari $A$, sebab anggotanya disyaratkan berada di $A$.</li>
<li>Refleksivitas menjamin setiap $x\in A$ menjadi anggota kelasnya sendiri.</li>
<li>Kesamaan gabungan kelas dan $A$ tidak menyatakan kelas-kelas itu berbeda; kelas yang sama dapat terindeks oleh wakil yang berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keluarga seluruh kelas ekuivalen pada $A$ ditulis $\{[x]:x\in A\}$. Gabungannya $\bigcup_{x\in A}[x]$ berisi tepat unsur yang berada di setidaknya satu kelas tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk inklusi $\bigcup_{x\in A}[x]\subseteq A$, gunakan definisi kelas. Untuk inklusi sebaliknya, ambil sembarang $a\in A$; refleksivitas memberi $a\sim a$, jadi $a\in[a]$ dan karenanya $a\in\bigcup_{x\in A}[x]$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ambil $A=\{1,2,3,4,5\}$ dengan relasi “memiliki sisa yang sama saat dibagi $2$”. Kelasnya adalah $\{1,3,5\}$ dan $\{2,4\}$, dengan gabungan $\{1,2,3,4,5\}=A$. Latihan: pada $A=\{0,1,2,3,4,5\}$, tentukan kelas modulo $3$ dan verifikasi kesamaan gabungannya dengan $A$ menggunakan kedua inklusi.</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan gabungan ini berlaku untuk setiap relasi ekuivalen pada himpunan dasar, tetapi tidak menyatakan bahwa gabungan kelas selalu saling lepas tanpa memakai hasil Subbab A.</p>
<h4>Keterkaitan</h4>
<p>Refleksivitas menjadi prasyarat inklusi $A\subseteq\bigcup_{x\in A}[x]$, sedangkan gabungan ini melengkapi sifat partisi yang dibahas dalam teori relasi pada Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4>
<p>Membuktikan hanya bahwa setiap kelas merupakan bagian dari $A$, lalu keliru menyimpulkan bahwa gabungan kelas pasti mencakup semua $A$ tanpa memakai refleksivitas.</p>
</details>
<details>
<summary><h3>C. Contoh dua kelas paritas (genap dan ganjil) pada ℤ</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan sifat kelas ekuivalen pada bilangan bulat dengan relasi kesamaan paritas. Dua kelas yang dihasilkan adalah bilangan genap dan bilangan ganjil; keduanya tidak beririsan dan gabungannya adalah seluruh $\mathbb Z$.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan, membuktikan, dan membedakan dua kelas paritas pada $\mathbb Z$ menggunakan relasi kongruensi modulo $2$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisikan $a\sim b$ jika dan hanya jika $a-b$ genap.</li>
<li>Kelas $[0]$ memuat bilangan genap, sedangkan kelas $[1]$ memuat bilangan ganjil.</li>
<li>Setiap bilangan bulat tepat satu dari genap atau ganjil, sehingga kedua kelas saling lepas dan menutupi $\mathbb Z$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada $\mathbb Z$, relasi $a\sim b\iff 2\mid(a-b)$ adalah relasi ekuivalen. Notasi $[0]$ dan $[1]$ menyatakan kelas wakil $0$ dan $1$ terhadap relasi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $n\in[0]$, maka $n-0=2k$ untuk suatu $k\in\mathbb Z$, sehingga $n$ genap; sebaliknya setiap bilangan genap memenuhi syarat itu. Demikian pula $n\in[1]$ tepat ketika $n-1$ genap, yakni $n$ ganjil; maka $[0]\cap[1]=\varnothing$ dan $[0]\cup[1]=\mathbb Z$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $n=-7$, diperoleh $-7-1=-8=2(-4)$, sehingga $-7\in[1]$; sedangkan $-8\in[0]$ karena $-8=2(-4)$. Latihan: tentukan kelas paritas $12$ dan $-15$, lalu tunjukkan dengan perhitungan bahwa keduanya tidak berada dalam kelas yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini membahas paritas pada bilangan bulat saja; generalisasi ke kelas residu modulo $m$ memerlukan pembahasan kongruensi yang lebih luas.</p>
<h4>Keterkaitan</h4>
<p>Konsep kelas dan bukti saling lepas dari Subbab A diterapkan pada kongruensi modulo $2$, contoh standar relasi ekuivalen dalam Rosen (2019).</p>
<h4>Kesalahan umum</h4>
<p>Mengeluarkan bilangan negatif dari kelas genap atau ganjil karena mengira paritas hanya berlaku pada bilangan bulat taknegatif.</p>
</details>
<details>
<summary><h3>D. Implikasi terhadap penghitungan ukuran himpunan berhingga</h3></summary>
<p><strong>Brief:</strong> Jika himpunan berhingga dipartisi oleh kelas-kelas ekuivalen, banyak anggota himpunan sama dengan jumlah banyak anggota setiap kelas yang berbeda. Sifat saling lepas mencegah penghitungan anggota yang sama lebih dari sekali.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kardinalitas himpunan berhingga melalui kelas ekuivalen yang saling lepas dan menutupi himpunan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kelas yang diindeks oleh wakil berbeda mungkin merupakan kelas yang sama, sehingga kelas berulang hanya dihitung sekali.</li>
<li>Untuk kelas berbeda yang saling lepas, kardinalitas gabungan berhingga adalah jumlah kardinalitas kelas-kelas itu.</li>
<li>Pengelompokan tidak mengubah jumlah anggota jika seluruh kelas yang berbeda dimasukkan tepat satu kali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kardinalitas himpunan berhingga $S$ ditulis $|S|$. Jika $C_1,\ldots,C_r$ adalah kelas-kelas berbeda yang membentuk partisi $A$, maka $A=\bigcup_{i=1}^{r}C_i$ dan $C_i\cap C_j=\varnothing$ untuk $i\ne j$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan rumus $|A|=\sum_{i=1}^{r}|C_i|$ untuk partisi berhingga. Tentukan kelas berbeda terlebih dahulu, pastikan gabungannya mencakup $A$ dan irisan setiap pasangan kelas kosong, lalu jumlahkan ukuran kelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $A=\{1,2,3,4,5,6,7,8\}$ dengan relasi kesamaan sisa modulo $3$, kelas-kelasnya berukuran $3$, $3$, dan $2$: $\{1,4,7\}$, $\{2,5,8\}$, dan $\{3,6\}$. Maka $|A|=3+3+2=8$. Latihan: kelompokkan $\{1,2,3,4,5,6,7,8,9,10\}$ berdasarkan sisa modulo $4$, lalu hitung ukuran setiap kelas dan verifikasi jumlahnya $10$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus penjumlahan ini berlaku untuk partisi hingga dan tidak langsung menentukan ukuran himpunan tak berhingga; penghitungan kombinatorial lebih lanjut berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Hasil Subbab A dan B menyediakan syarat saling lepas dan gabungan penuh yang diperlukan untuk penjumlahan kardinalitas, sejalan dengan pembahasan partisi dan penghitungan pada Rosen (2019).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan kelas $[1]$ dan $[4]$ secara terpisah pada relasi modulo $3$, padahal keduanya kelas yang sama dan anggota akan terhitung berulang.</p>
</details>
<details>
<summary><h3>E. Memeriksa kesalahan ketika elemen yang sama muncul di dua kelas berbeda</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan kontradiksi antara irisan tak kosong dan anggapan bahwa dua kelas berbeda untuk mendiagnosis kesalahan dalam pembuktian atau penghitungan. Jika satu elemen benar-benar berada di kedua kelas untuk relasi ekuivalen yang sama, kedua kelas itu harus sama.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa klaim keanggotaan ganda dan menunjukkan bahwa dua kelas beririsan tidak mungkin merupakan kelas yang berbeda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pastikan kedua kelas dibentuk dari relasi ekuivalen yang sama pada himpunan dasar yang sama.</li>
<li>Ubah keanggotaan ganda menjadi dua pernyataan relasi, lalu gunakan simetri dan transitivitas.</li>
<li>Jika ditemukan irisan tak kosong, gabungkan kelas atau perbaiki perhitungan; jangan menghitung unsur tersebut dalam dua kelas berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $z\in[x]\cap[y]$, maka $z\sim x$ dan $z\sim y$. Untuk relasi ekuivalen, fakta tersebut mengakibatkan $[x]=[y]$, bukan dua kelas berbeda dengan unsur bersama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa definisi keanggotaan setiap unsur; bila suatu $z$ diklaim berada dalam $[x]$ dan $[y]$, gunakan Subbab A untuk menyimpulkan kesamaan kelas. Jika kelas diklaim berbeda, berarti sedikitnya satu klaim keanggotaan, definisi relasi, atau penyebutan “kelas berbeda” perlu diperiksa ulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kongruensi modulo $3$, klaim $4\in[1]$ dan $4\in[4]$ tidak menunjukkan dua kelas berbeda: $[1]=[4]$, sebab $4-1=3$ habis dibagi $3$. Latihan: seorang siswa menyebut $[2]$ dan $[5]$ sebagai kelas berbeda modulo $3$ setelah menemukan $8$ pada keduanya; tentukan kesimpulan yang benar dan buktikan dengan selisih wakil.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini mengasumsikan relasi yang digunakan benar-benar ekuivalen; untuk relasi yang tidak transitif, kesimpulan tentang kesamaan kelas tidak dapat diterapkan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memberi teorema yang menjadi alat diagnosis, sedangkan penerapannya pada penghitungan Subbab D berkaitan dengan kehati-hatian dalam pembuktian yang dibahas Hammack (2018).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut dua kelas berbeda hanya karena wakilnya berbeda, tanpa memeriksa apakah kedua wakil tersebut ekuivalen dan karena itu menghasilkan kelas yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Teorema dasar: dari relasi ekuivalen ke partisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa kelas-kelas ekuivalensi dari suatu relasi ekuivalen membentuk partisi, lalu menerapkan hasil itu pada contoh dan representasi yang terhingga. Pembahasan dibatasi pada himpunan dan relasi ekuivalen; konstruksi partisi dari relasi yang tidak ekuivalen tidak dibahas di sini. Landasan definisi dan bukti relasi dapat ditinjau pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Tiga syarat partisi: blok tak kosong, saling lepas, dan gabungan penuh</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan tiga syarat yang harus diperiksa agar sekumpulan himpunan benar-benar menjadi partisi, serta membedakan ketiganya melalui contoh hingga.</p>
<h4>Tujuan</h4><p>Pembaca dapat memeriksa apakah suatu keluarga berhingga dari himpunan merupakan partisi dengan menguji ketiga syarat secara terpisah.</p>
<h4>Poin bahasan</h4><ul><li>Setiap blok harus tak kosong; himpunan kosong tidak menyumbang anggota dan tidak boleh dihitung sebagai blok.</li><li>Dua blok berbeda harus saling lepas, yakni irisannya kosong.</li><li>Gabungan semua blok harus tepat sama dengan himpunan yang dipartisi, bukan hanya merupakan bagiannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi atas himpunan tak kosong $A$ adalah keluarga $\mathcal{P}$ yang terdiri atas himpunan-himpunan tak kosong, saling lepas berpasangan, dan memenuhi $\bigcup_{B\in\mathcal{P}}B=A$. Setiap anggota $\mathcal{P}$ disebut blok partisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji $\mathcal{P}$, periksa berurutan: $B\ne\varnothing$ untuk setiap $B\in\mathcal{P}$; $B_i\cap B_j=\varnothing$ untuk setiap $i\ne j$; dan $\bigcup_i B_i=A$. Satu syarat yang gagal sudah cukup untuk menyimpulkan bahwa keluarga itu bukan partisi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $A=\{1,2,3,4\}$, keluarga $\{\{1,3\},\{2,4\}\}$ merupakan partisi: kedua blok tak kosong, irisannya kosong, dan gabungannya $A$. Latihan: uji apakah $\{\{1,2\},\{2,3\}\}$ merupakan partisi atas $\{1,2,3\}$; tuliskan syarat yang gagal.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pengujian partisi, bukan cara mengurutkan blok atau menghitung semua partisi; teknik pembuktian dasar juga dibahas dalam Hammack (2018).</p>
<h4>Keterkaitan</h4><p>Pengertian himpunan, gabungan, dan irisan menjadi prasyarat; tiga syarat ini digunakan dalam bukti kelas ekuivalensi pada Subbab B (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap gabungan yang hanya mencakup sebagian anggota $A$ sudah memadai, padahal gabungan blok harus tepat sama dengan $A$.</p>
</details>
<details>
<summary><h3>B. Pembuktian terstruktur bahwa A/R membentuk partisi atas A</h3></summary>
<p><strong>Brief:</strong> Subbab ini membuktikan teorema dasar bahwa kelas-kelas ekuivalensi suatu relasi ekuivalen menutup seluruh himpunan dan tidak tumpang tindih kecuali jika kelasnya sama.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa himpunan hasil bagi $A/R$ memenuhi tiga syarat partisi dengan menggunakan refleksivitas, simetri, dan transitivitas pada langkah yang tepat.</p>
<h4>Poin bahasan</h4><ul><li>Untuk $a\in A$, kelas ekuivalensi $[a]_R$ didefinisikan menggunakan relasi $R$.</li><li>Refleksivitas menjamin setiap kelas tak kosong dan setiap anggota $A$ tercakup.</li><li>Jika dua kelas beririsan, simetri dan transitivitas menunjukkan bahwa kedua kelas itu sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika $R$ relasi ekuivalen pada $A$, tetapkan $[a]_R=\{x\in A:xRa\}$ dan $A/R=\{[a]_R:a\in A\}$. Notasi $A/R$ adalah himpunan kelas-kelas ekuivalensi; unsur-unsurnya berupa himpunan bagian dari $A$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap $a\in A$, refleksivitas memberi $aRa$, sehingga $a\in[a]_R$ dan kelas itu tak kosong; akibatnya setiap $a$ ada dalam gabungan $A/R$. Selanjutnya, jika $[a]_R\cap[b]_R\ne\varnothing$, ambil $x$ pada irisan: dari $xRa$ dan $xRb$, simetri memberi $aRx$, lalu transitivitas memberi $aRb$. Jika $y\in[a]_R$, maka $yRa$ dan $aRb$, sehingga $yRb$; jadi $[a]_R\subseteq[b]_R$, dan pertukaran peran $a,b$ memberi kesamaan. Maka dua kelas yang beririsan adalah kelas yang sama, sehingga kelas-kelas berbeda saling lepas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kesamaan pada $A=\{p,q\}$, kelasnya adalah $[p]=\{p\}$ dan $[q]=\{q\}$; keduanya tak kosong, terpisah, dan bergabung menjadi $A$. Latihan: tulis bukti tiga syarat tersebut untuk relasi ekuivalen pada $A=\{1,2,3\}$ dengan kelas $\{1,3\}$ dan $\{2\}$, serta sebutkan sifat relasi yang dipakai pada tiap tahap.</p>
<h4>Batas Cakupan</h4><p>Bukti ini menunjukkan bahwa relasi ekuivalen menghasilkan partisi, tetapi belum membuktikan arah kebalikan bahwa setiap partisi menentukan relasi ekuivalen.</p>
<h4>Keterkaitan</h4><p>Definisi relasi ekuivalen dan kelasnya menjadi prasyarat; gagasan penggunaan asumsi secara terstruktur sejalan dengan pembahasan bukti dalam Hammack (2018) dan Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan dua kelas sama hanya karena keduanya beririsan tanpa terlebih dahulu memakai simetri dan transitivitas untuk membuktikan inklusi kedua arah.</p>
</details>
<details>
<summary><h3>C. Contoh konversi relasi kesamaan paritas dan selisih bilangan bulat</h3></summary>
<p><strong>Brief:</strong> Dua relasi pada bilangan bulat digunakan untuk membangun partisi secara eksplisit: kesamaan paritas dan kesamaan sisa modulo suatu bilangan positif.</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan kelas-kelas ekuivalensi dan memeriksa bahwa kelas tersebut mengelompokkan seluruh bilangan bulat tanpa tumpang tindih.</p>
<h4>Poin bahasan</h4><ul><li>Kesamaan paritas dinyatakan dengan syarat bahwa selisih dua bilangan genap.</li><li>Relasi “selisih habis dibagi $m$” membentuk kesamaan sisa modulo $m$ untuk $m$ bilangan bulat positif.</li><li>Setiap bilangan bulat masuk tepat satu kelas, walaupun kelas-kelasnya tak berhingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada $\mathbb{Z}$, tetapkan $aRb$ jika dan hanya jika $a-b$ genap. Lebih umum, untuk $m\ge2$, tetapkan $aR_m b$ jika dan hanya jika $m\mid(a-b)$; kelas ditulis $[r]_{R_m}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk paritas, kelasnya adalah $[0]=2\mathbb{Z}$ dan $[1]=2\mathbb{Z}+1$, yakni bilangan genap dan ganjil. Untuk $R_m$, kelas-kelasnya adalah $[0]_{R_m},\ldots,[m-1]_{R_m}$; teorema pembagian memberi setiap $n\in\mathbb{Z}$ tepat satu sisa $r$ dengan $0\le r&lt;m$, sehingga kelas-kelas itu saling lepas dan gabungannya $\mathbb{Z}$.</p>
<h4>Contoh &amp; latihan</h4><p>Pada relasi modulo $3$, $8R_3 2$ karena $8-2=6$ habis dibagi $3$, dan kelas $[2]_{R_3}$ memuat $\{\ldots,-4,-1,2,5,8,\ldots\}$. Latihan: tentukan kelas yang memuat $-5$ untuk relasi $R_4$, lalu tulis empat kelas sisanya menggunakan wakil $0,1,2,3$.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada paritas dan kongruensi modulo bilangan positif; pembahasan struktur grup hasil bagi berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Konsep pembagian dengan sisa menjadi prasyarat; contoh relasi dan kelasnya menghubungkan teorema pada Subbab B dengan aplikasi aritmetika diskret (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap kelas modulo $m$ hanya berisi wakil antara $0$ dan $m-1$, padahal kelas tersebut berisi semua bilangan bulat yang sisanya sama.</p>
</details>
<details>
<summary><h3>D. Visualisasi partisi menggunakan diagram blok dan matriks blok-diagonal</h3></summary>
<p><strong>Brief:</strong> Partisi dapat divisualisasikan sebagai blok-blok terpisah dan, untuk himpunan berhingga, melalui matriks relasi dengan pengurutan unsur yang sesuai.</p>
<h4>Tujuan</h4><p>Pembaca dapat membaca partisi dari diagram blok dan mengenali struktur matriks relasi ekuivalen setelah unsur diurutkan menurut kelasnya.</p>
<h4>Poin bahasan</h4><ul><li>Diagram partisi menempatkan setiap unsur tepat di satu blok.</li><li>Matriks relasi ekuivalen pada urutan unsur menurut kelas memiliki blok persegi berisi satu pada diagonal dan blok nol di luar diagonal.</li><li>Susunan blok diagonal bergantung pada urutan unsur; pengurutan lain dapat mengaburkan pola tanpa mengubah relasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $A=\{a_1,\ldots,a_n\}$, matriks relasi $M_R$ memiliki entri $(M_R)_{ij}=1$ jika $a_iRa_j$ dan $0$ jika tidak. Jika unsur diurutkan agar setiap kelas menempati posisi berurutan, kesamaan kelas menentukan blok-blok pada diagonal.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam satu kelas berukuran $k$, semua pasangan unsur berelasi, sehingga blok diagonal terkait berukuran $k\times k$ dan seluruh entrinya $1$; pasangan dari kelas berbeda tidak berelasi, sehingga blok di luar diagonal berisi $0$. Bentuk matriksnya adalah blok diagonal dengan blok-blok persegi berisi satu, bukan matriks identitas kecuali semua kelas berukuran satu.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $A=\{1,2,3,4\}$ dengan kelas $\{1,3\}$ dan $\{2,4\}$, gunakan urutan $(1,3,2,4)$. Matriksnya ialah $\begin{pmatrix}1&amp;1&amp;0&amp;0\\1&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;1\\0&amp;0&amp;1&amp;1\end{pmatrix}$. Latihan: untuk kelas $\{a,c\}$ dan $\{b\}$ dengan urutan $(a,c,b)$, tulis matriks relasinya dan hitung banyak entri bernilai satu.</p>
<h4>Batas Cakupan</h4><p>Representasi matriks hanya dibahas untuk relasi pada himpunan berhingga; diagram ini tidak dimaksudkan untuk menyatakan ukuran kelas tak berhingga secara numerik.</p>
<h4>Keterkaitan</h4><p>Operasi matriks biner dan kelas ekuivalensi menjadi prasyarat; representasi relasi berhingga terkait dengan pengantar relasi dalam Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Menyebut matriks tersebut matriks identitas padahal dua anggota berbeda dalam kelas yang sama juga menghasilkan entri satu.</p>
</details>
<details>
<summary><h3>E. Latihan membangun partisi dari tabel pasangan terurut relasi R</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberi prosedur untuk menyusun kelas-kelas dari tabel pasangan terurut pada himpunan berhingga, kemudian memeriksa apakah tabel tersebut memang menyatakan relasi ekuivalen.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah tabel pasangan terurut menjadi blok kandidat, lalu menguji partisi dan sifat relasi dengan bukti yang dapat diperiksa.</p>
<h4>Poin bahasan</h4><ul><li>Baris tabel yang berisi pasangan $(x,y)$ menyatakan bahwa $xRy$.</li><li>Untuk relasi ekuivalen, pasangan berelasi menghubungkan unsur-unsur dalam kelas yang sama.</li><li>Tabel yang tidak memenuhi sifat ekuivalensi tidak boleh dipaksakan menjadi partisi hasil bagi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi pada $A$ adalah himpunan bagian $R\subseteq A\times A$; pasangan $(x,y)\in R$ juga ditulis $xRy$. Kelas kandidat unsur $x$ ialah $\{y\in A:yRx\}$, dengan kesamaan bentuk ini dengan kelas $[x]_R$ dijamin saat $R$ ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat matriks keanggotaan dari tabel, lalu periksa semua pasangan diagonal untuk refleksivitas, pasangan terbalik untuk simetri, dan setiap rangkaian $xRy$, $yRz$ untuk transitivitas. Jika ketiganya terpenuhi, kelompokkan unsur yang saling berelasi; jika tidak, catat pelanggaran dan jangan menyebut kelompok itu sebagai $A/R$.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan $A=\{1,2,3,4\}$ dan tabel berisi $R=\{(1,1),(2,2),(3,3),(4,4),(1,3),(3,1)\}$. Relasi ini bukan ekuivalen karena tidak refleksif pada $2$ dan $4$, sehingga tabel tersebut belum menentukan partisi hasil bagi; latihan: tambahkan pasangan minimum agar relasi menjadi ekuivalen, lalu tulis kelas-kelasnya dan verifikasi tiga sifatnya.</p>
<h4>Batas Cakupan</h4><p>Latihan berfokus pada tabel berhingga dan penentuan validitas relasi, bukan algoritma efisien untuk data berskala besar.</p>
<h4>Keterkaitan</h4><p>Pembacaan pasangan terurut dan pemeriksaan tiga sifat relasi menjadi prasyarat; pendekatan tabel melengkapi bukti abstrak pada Subbab B (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengelompokkan unsur berdasarkan pasangan yang tercantum tanpa memeriksa pasangan refleksif, pasangan kebalikan, serta konsekuensi transitivitas.</p>
</details>
<details>
<summary><h3>F. Pemisahan peran antara sifat refleksif, simetris, dan transitif dalam bukti</h3></summary>
<p><strong>Brief:</strong> Bukti bahwa $A/R$ merupakan partisi lebih mudah diperiksa jika setiap sifat ekuivalensi dikaitkan dengan tugas tertentu dan tidak digunakan secara berlebihan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyebutkan sifat yang membenarkan setiap langkah dalam bukti blok tak kosong, cakupan penuh, dan saling lepas.</p>
<h4>Poin bahasan</h4><ul><li>Refleksivitas memberi $aRa$, sehingga $a\in[a]_R$; hal ini sekaligus membuktikan setiap kelas tak kosong dan seluruh $A$ tercakup.</li><li>Simetri membalik arah relasi, misalnya dari $xRa$ menjadi $aRx$.</li><li>Transitivitas merangkai relasi untuk membuktikan kesamaan kelas setelah diperoleh irisan tak kosong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ refleksif jika $xRx$ untuk setiap $x\in A$, simetris jika $xRy$ mengakibatkan $yRx$, dan transitif jika $xRy$ serta $yRz$ mengakibatkan $xRz$. Relasi ekuivalen memenuhi ketiga sifat tersebut secara bersamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam argumen irisan, $x\in[a]_R\cap[b]_R$ memberi $xRa$ dan $xRb$; simetri mengubah $xRa$ menjadi $aRx$, lalu transitivitas bersama $xRb$ memberi $aRb$. Untuk setiap $y\in[a]_R$, $yRa$ dan $aRb$ memberi $yRb$, sehingga satu inklusi diperoleh; mengulanginya dengan menukar $a$ dan $b$ memberi inklusi sebaliknya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kesamaan modulo $3$, refleksivitas berlaku karena $3\mid(a-a)=0$, simetri karena $3\mid(a-b)$ mengakibatkan $3\mid(b-a)$, dan transitivitas karena $3\mid(a-b)$ serta $3\mid(b-c)$ mengakibatkan $3\mid(a-c)$. Latihan: untuk langkah $xRa$, $xRb$, dan $yRa$, tandai sifat yang diperlukan untuk memperoleh $aRx$, $aRb$, dan $yRb$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memisahkan fungsi logis tiga sifat dalam teorema partisi, bukan membahas relasi yang memenuhi hanya sebagian sifat secara menyeluruh.</p>
<h4>Keterkaitan</h4><p>Definisi formal ketiga sifat menjadi prasyarat; penandaan alasan pada setiap inferensi merupakan praktik pembuktian yang didukung Bloch (2011) dan Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Menggunakan refleksivitas untuk membenarkan kesamaan dua kelas yang beririsan, padahal langkah tersebut memerlukan simetri dan transitivitas.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Dari partisi kembali ke relasi ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun relasi ekuivalen dari suatu partisi, lalu menjelaskan hubungan dua arah antara kedua konsep tersebut. Pembahasan dibatasi pada himpunan dan relasi yang dapat diperiksa secara langsung; untuk landasan umum tentang relasi, lihat <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Konstruksi relasi R_P: a R_P b jika a dan b berada di blok P yang sama</h3></summary>
<p><strong>Brief:</strong> Sebuah partisi memberi cara untuk menyatakan pasangan mana yang saling berelasi: dua unsur berelasi tepat ketika keduanya termasuk dalam blok yang sama. Konstruksi ini mengubah pengelompokan unsur menjadi himpunan pasangan terurut.</p>
<h4>Tujuan</h4><p>Pembaca dapat membentuk relasi $R_P$ dari partisi hingga dan menentukan apakah pasangan terurut tertentu termasuk di dalamnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Partisi $P$ atas himpunan $A$ adalah keluarga blok tak kosong yang saling lepas dan gabungannya sama dengan $A$.</li>
<li>Untuk setiap $a\in A$, tepat satu blok partisi memuat $a$; keunikan ini memungkinkan penentuan blok bersama.</li>
<li>Relasi yang dibentuk adalah himpunan bagian dari $A\times A$, sehingga setiap anggotanya berupa pasangan terurut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan partisi $P$ atas $A$, tetapkan $a\,R_P\,b$ jika dan hanya jika terdapat blok $B\in P$ dengan $a\in B$ dan $b\in B$. Dengan kata lain, $R_P=\{(a,b)\in A\times A:\text{ada }B\in P\text{ yang memuat }a\text{ dan }b\}$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji $(a,b)$, cari blok yang memuat $a$, lalu periksa apakah blok yang sama juga memuat $b$. Untuk menuliskan seluruh relasi, ambil semua pasangan terurut di dalam setiap blok: $R_P=\bigcup_{B\in P}(B\times B)$.</p>
<h4>Contoh &amp; latihan</h4><p>Jika $A=\{1,2,3,4\}$ dan $P=\{\{1,3\},\{2,4\}\}$, maka $R_P=\{(1,1),(1,3),(3,1),(3,3),(2,2),(2,4),(4,2),(4,4)\}$; khususnya, $1\,R_P\,3$, tetapi $1\not R_P2$. Latihan: untuk $P=\{\{a,b,c\},\{d\}\}$, tuliskan semua pasangan dalam $R_P$ dan tentukan apakah $(c,d)\in R_P$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya mendefinisikan relasi dari partisi, sedangkan pembuktian sifat relasinya dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4><p>Konsep himpunan hasil kali dan pasangan terurut menjadi prasyarat, sedangkan konstruksi ini menjadi dasar pembuktian relasi ekuivalen (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menulis pasangan tak berurutan atau memasukkan pasangan lintas blok ke dalam $R_P$.</p>
</details>
<details>
<summary><h3>B. Pembuktian sifat refleksif, simetris, dan transitif pada R_P</h3></summary>
<p><strong>Brief:</strong> Definisi relasi dari partisi langsung menyediakan alasan untuk membuktikan tiga sifat relasi ekuivalen. Setiap pembuktian menggunakan fakta bahwa suatu unsur berada di dalam sebuah blok, serta bahwa blok-blok partisi saling lepas.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa relasi $R_P$ refleksif, simetris, dan transitif untuk setiap partisi $P$ atas $A$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Refleksivitas mengikuti keanggotaan setiap unsur dalam suatu blok partisi.</li>
<li>Simetri mengikuti bahwa keanggotaan dua unsur dalam blok yang sama tidak bergantung pada urutan penulisan pasangan.</li>
<li>Transitivitas memakai keunikan blok yang memuat unsur perantara.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada $A$ refleksif jika $aRa$ untuk setiap $a\in A$, simetris jika $aRb$ mengakibatkan $bRa$, dan transitif jika $aRb$ serta $bRc$ mengakibatkan $aRc$. Relasi ekuivalen adalah relasi yang memenuhi ketiga sifat tersebut (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk refleksivitas, pilih $a\in A$ dan blok $B$ yang memuatnya; maka $aR_Pa$. Untuk simetri, jika $a,b\in B$, maka $b,a\in B$; untuk transitivitas, jika $a,b\in B_1$ dan $b,c\in B_2$, maka $B_1=B_2$ karena keduanya memuat $b$, sehingga $a,c$ berada dalam blok yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $P=\{\{u,v\},\{w\}\}$, berlaku $uR_Pv$ dan $vR_Pu$, serta $uR_Pu$; jika $uR_Pv$ dan $vR_Pw$, kedua premis tidak dapat sekaligus benar karena $v$ berada pada blok pertama dan $w$ berada pada blok kedua. Latihan: buktikan secara langsung bahwa untuk sembarang partisi $P$ atas $A$, dari $xR_Py$ dan $yR_Pz$ diperoleh $xR_Pz$.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini mengasumsikan bahwa $P$ benar-benar partisi; koleksi blok yang tumpang tindih dibahas sebagai batas pada Subbab E.</p>
<h4>Keterkaitan</h4><p>Definisi relasi dan kuantor menjadi prasyarat, sedangkan hasil ini memastikan konstruksi pada Subbab A selalu menghasilkan relasi ekuivalen (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Dalam pembuktian transitivitas, tidak cukup menyatakan bahwa $a$ dan $c$ berada dalam suatu blok tanpa menjelaskan mengapa blok yang memuat pasangan-pasangan premis harus sama.</p>
</details>
<details>
<summary><h3>C. Contoh merekonstruksi pasangan terurut dari partisi kelas mahasiswa</h3></summary>
<p><strong>Brief:</strong> Partisi kelas mahasiswa dapat diterjemahkan menjadi relasi “berada dalam kelompok yang sama”. Dengan menuliskan semua pasangan terurut dalam setiap blok, relasi tersebut dapat diperiksa secara eksplisit tanpa mengabaikan pasangan berurutan maupun pasangan refleksif.</p>
<h4>Tujuan</h4><p>Pembaca dapat merekonstruksi seluruh pasangan terurut relasi yang ditentukan oleh partisi kelas mahasiswa dan menghitung banyaknya pasangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nama atau label mahasiswa menjadi unsur-unsur himpunan $A$.</li>
<li>Setiap kelompok yang tidak kosong menjadi satu blok, dan setiap mahasiswa harus muncul tepat dalam satu blok.</li>
<li>Blok berukuran $k$ menyumbang $k^2$ pasangan terurut, termasuk pasangan $(x,x)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $A$ adalah himpunan mahasiswa dan $P$ adalah partisi kelas mereka. Relasi $R_P$ menyatakan “terdaftar dalam kelompok yang sama”, yakni $(x,y)\in R_P$ jika dan hanya jika $x$ dan $y$ berada pada blok yang sama (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap blok $B$, tuliskan tabel semua unsur $B\times B$, lalu gabungkan tabel seluruh blok tanpa menghapus pasangan dengan unsur sama. Jika ukuran blok-bloknya $k_1,\ldots,k_m$, maka $|R_P|=\sum_{i=1}^{m}k_i^2$, sebab pasangan dari dua blok berbeda tidak termasuk relasi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{\text{Ayu},\text{Bima},\text{Cici},\text{Dodi},\text{Eka}\}$ dan $P=\{\{\text{Ayu},\text{Bima}\},\{\text{Cici},\text{Dodi},\text{Eka}\}\}$. Blok pertama menyumbang $(\text{Ayu},\text{Ayu}),(\text{Ayu},\text{Bima}),(\text{Bima},\text{Ayu}),(\text{Bima},\text{Bima})$; blok kedua menyumbang sembilan pasangan dalam $\{\text{Cici},\text{Dodi},\text{Eka}\}^2$, sehingga totalnya $2^2+3^2=13$ pasangan. Latihan: untuk kelompok $\{\text{Fani},\text{Gita},\text{Hadi}\}$ dan $\{\text{Iwan},\text{Joko}\}$, hitung banyak pasangan dalam relasi dan tuliskan semua pasangan yang memuat Fani.</p>
<h4>Batas Cakupan</h4><p>Model ini hanya mengodekan kesamaan kelompok pada satu pengelompokan tetap, bukan relasi lain seperti pertemanan atau keanggotaan ganda.</p>
<h4>Keterkaitan</h4><p>Perkalian Kartesius dan penjumlahan banyak anggota menjadi prasyarat, sedangkan hasil rekonstruksi dapat dipakai untuk menguji sifat relasi pada Subbab B (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan hitung yang umum ialah hanya menuliskan satu arah, misalnya $(\text{Ayu},\text{Bima})$, tetapi melupakan $(\text{Bima},\text{Ayu})$ dan pasangan refleksif.</p>
</details>
<details>
<summary><h3>D. Korespondensi satu-satu (bijeksi) antara partisi dan relasi ekuivalen</h3></summary>
<p><strong>Brief:</strong> Setiap partisi menentukan satu relasi ekuivalen, dan setiap relasi ekuivalen menentukan satu partisi melalui kelas-kelas ekuivalensinya. Korespondensi ini menunjukkan bahwa kedua cara menggambarkan pengelompokan unsur menyimpan informasi yang sama.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan kedua arah korespondensi dan menguraikan alasan bahwa konstruksi tersebut saling membalik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dari partisi $P$, bentuk $R_P$ dengan menghubungkan dua unsur tepat ketika keduanya satu blok.</li>
<li>Dari relasi ekuivalen $R$, bentuk kelas $[a]=\{x\in A:xRa\}$ untuk setiap $a\in A$.</li>
<li>Kelas-kelas yang sama dihitung satu kali dan membentuk partisi; anggota satu kelas tepat merupakan unsur yang saling ekuivalen.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Kelas ekuivalensi unsur $a$ terhadap $R$ adalah $[a]_R=\{x\in A:xRa\}$. Partisi yang diperoleh adalah keluarga kelas berbeda $\{[a]_R:a\in A\}$, bukan daftar kelas yang berulang (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Pemetaan dari partisi ke relasi ialah $P\mapsto R_P$, sedangkan arah sebaliknya ialah $R\mapsto A/R=\{[a]_R:a\in A\}$. Untuk memeriksa bahwa keduanya saling membalik, gunakan bahwa $aR_Pb$ tepat ketika $a,b$ satu blok, dan untuk relasi ekuivalen berlaku $aRb$ tepat ketika $[a]_R=[b]_R$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $A=\{1,2,3,4\}$ dan $P=\{\{1,3\},\{2,4\}\}$, kelas-kelas relasi $R_P$ adalah $[1]=[3]=\{1,3\}$ dan $[2]=[4]=\{2,4\}$; kelas berbeda yang dihasilkan tepat kembali menjadi $P$. Latihan: untuk $A=\{p,q,r\}$ dan relasi ekuivalen dengan kelas $\{p,q\}$ dan $\{r\}$, tuliskan partisinya serta semua pasangan dalam relasinya.</p>
<h4>Batas Cakupan</h4><p>Klaim bijeksi berlaku antara partisi atas himpunan $A$ dan relasi ekuivalen pada himpunan $A$ yang sama, bukan antara himpunan-himpunan berbeda tanpa identifikasi unsur.</p>
<h4>Keterkaitan</h4><p>Sifat relasi ekuivalen pada Subbab B menjadi prasyarat, sedangkan kelas ekuivalensi menjadi landasan bagi pembahasan himpunan kuosien (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah menganggap dua kelas yang ditulis berbeda selalu merupakan blok berbeda, padahal kelas yang memiliki anggota sama adalah himpunan yang sama.</p>
</details>
<details>
<summary><h3>E. Memeriksa batas: mengapa koleksi blok yang tumpang tindih gagal menghasilkan transitivitas</h3></summary>
<p><strong>Brief:</strong> Syarat saling lepas pada partisi bukan sekadar kerapian penulisan: syarat itu membantu menjamin bahwa relasi “berada dalam blok yang sama” transitif. Jika blok tumpang tindih, unsur perantara dapat menghubungkan dua unsur yang tidak pernah berada dalam satu blok bersama.</p>
<h4>Tujuan</h4><p>Pembaca dapat menunjukkan dengan contoh bahwa koleksi blok tumpang tindih dapat menghasilkan relasi yang tidak transitif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi “satu blok bersama” tetap dapat diterapkan pada koleksi himpunan, meskipun koleksi itu bukan partisi.</li>
<li>Unsur perantara dapat berada dalam dua blok berbeda yang beririsan, sementara unsur ujung masing-masing tidak berada dalam blok yang sama.</li>
<li>Contoh tandingan cukup menunjukkan satu rangkaian $aRb$ dan $bRc$ dengan $a\not R c$.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk koleksi blok $Q$, definisikan $aR_Qb$ jika ada $B\in Q$ yang memuat $a$ dan $b$. Berbeda dari partisi, blok dalam $Q$ tidak wajib saling lepas, sehingga bukti transitivitas pada Subbab B tidak otomatis berlaku (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kemungkinan transitivitas dengan memilih dua blok berbeda $B_1,B_2$ yang beririsan pada $b$, lalu memilih $a\in B_1\setminus B_2$ dan $c\in B_2\setminus B_1$. Maka $aR_Qb$ dan $bR_Qc$, tetapi jika tidak ada blok yang memuat sekaligus $a$ dan $c$, diperoleh $a\not R_Qc$.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{1,2,3\}$ dan $Q=\{\{1,2\},\{2,3\}\}$. Karena $1$ dan $2$ berada dalam blok pertama, $1R_Q2$; karena $2$ dan $3$ berada dalam blok kedua, $2R_Q3$; tetapi tidak ada blok yang memuat $1$ dan $3$, sehingga $1\not R_Q3$ dan relasi ini tidak transitif. Latihan: gunakan $Q=\{\{a,b\},\{b,c\}\}$ untuk menyatakan tiga pasangan yang menguji kegagalan transitivitas tersebut.</p>
<h4>Batas Cakupan</h4><p>Contoh ini menunjukkan bahwa tumpang tindih dapat menggagalkan transitivitas, bukan bahwa setiap koleksi yang tumpang tindih pasti gagal dalam semua kasus.</p>
<h4>Keterkaitan</h4><p>Keunikan blok yang memuat suatu unsur menjadi prasyarat pembuktian pada Subbab B, sedangkan contoh tandingan membantu membedakan partisi dari penutup himpunan (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umumnya ialah menyimpulkan $1R_Q3$ hanya karena terdapat rantai $1R_Q2$ dan $2R_Q3$, padahal kesimpulan itu memerlukan transitivitas, bukan sekadar keberadaan dua pasangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Relasi kongruensi modulo pada bilangan bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kongruensi pada bilangan bulat untuk modulus tetap $m\geq 1$, pembuktiannya sebagai relasi ekuivalen, kelas-kelasnya, dan sifat operasinya. Pembahasan sisa bagi bilangan negatif dibatasi pada perbedaan antara definisi kongruensi dan konvensi representasi sisa; rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Definisi formal a ≡ b (mod m) sebagai m | (a − b) untuk m ≥ 1</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan makna formal kongruensi modulo dan membedakannya dari kesamaan bilangan. Penulisan kongruensi berlaku untuk bilangan bulat $a,b$ dan modulus positif $m$ yang ditentukan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menerjemahkan pernyataan kongruensi modulo $m$ menjadi pernyataan keterbagian dan memeriksa kebenarannya dengan menghitung selisih.</p>
<h4>Poin bahasan</h4><ul><li>Arti simbol $m\mid(a-b)$: terdapat bilangan bulat $k$ sehingga $a-b=km$.</li><li>Modulus adalah bilangan bulat positif; syarat $m\geq1$ menghindari modulus nol.</li><li>Kongruensi menyatakan kesamaan kelas residu, bukan kesamaan nilai $a$ dan $b$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $a,b\in\mathbb Z$ dan $m\in\mathbb Z$ dengan $m\geq1$, didefinisikan $a\equiv b\pmod m$ jika dan hanya jika $m\mid(a-b)$. Secara setara, terdapat $k\in\mathbb Z$ sehingga $a-b=km$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji $a\equiv b\pmod m$, hitung $a-b$, lalu periksa apakah hasilnya merupakan kelipatan bulat $m$; tanda negatif pada hasil tidak mengubah keterbagian.</p>
<h4>Contoh &amp; latihan</h4><p>Karena $17-5=12=4\cdot3$, maka $17\equiv5\pmod3$. Latihan: tentukan apakah $-8\equiv4\pmod6$ dengan memeriksa selisihnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini belum membahas kelas residu secara menyeluruh atau operasi pada kelas-kelas; pembahasan tersebut dilanjutkan pada subbab C dan D.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah konsep bilangan bulat dan keterbagian; definisi ini menjadi dasar pembuktian relasi ekuivalen pada subbab B (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menganggap $a\equiv b\pmod m$ mengharuskan $a=b$, padahal yang harus sama adalah kelas residunya.</p>
</details>
<details>
<summary><h3>B. Pembuktian kongruensi modulo m adalah relasi ekuivalen pada ℤ</h3></summary>
<p><strong>Brief:</strong> Untuk satu modulus tetap $m\geq1$, relasi kongruensi pada $\mathbb Z$ memenuhi refleksivitas, simetri, dan transitivitas. Ketiga sifat dibuktikan langsung dari definisi keterbagian.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan ketiga sifat relasi ekuivalen untuk relasi $R_m$ yang didefinisikan oleh kongruensi modulo $m$.</p>
<h4>Poin bahasan</h4><ul><li>Relasi harus ditetapkan pada himpunan $\mathbb Z$ dengan modulus $m$ yang sama untuk semua pasangan.</li><li>Refleksivitas mengikuti dari selisih suatu bilangan dengan dirinya sendiri.</li><li>Simetri dan transitivitas mengikuti dari negasi serta penjumlahan kelipatan $m$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tetapkan $m\geq1$ dan definisikan $aR_mb$ jika $a\equiv b\pmod m$. Relasi disebut ekuivalen jika refleksif, simetris, dan transitif (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Refleksif: $a-a=0=m\cdot0$, sehingga $aR_ma$. Simetris: jika $a-b=km$, maka $b-a=(-k)m$. Transitif: jika $a-b=km$ dan $b-c=\ell m$, maka $a-c=(k+\ell)m$; jadi $aR_mc$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $m=4$, $6\equiv2\pmod4$ dan $2\equiv-2\pmod4$ karena selisih masing-masing $4$; transitivitas memberi $6\equiv-2\pmod4$ sebab $6-(-2)=8$. Latihan: tulis pembuktian simetri untuk $m=5$ dengan menggunakan definisi keterbagian.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini berlaku untuk setiap modulus tetap positif dan tidak menyatakan relasi dengan modulus berbeda sebagai satu relasi yang sama.</p>
<h4>Keterkaitan</h4><p>Definisi pada subbab A menjadi prasyarat langsung; hasil ini mendasari pembentukan kelas ekuivalensi dan partisi $\mathbb Z$ pada subbab C (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan transitivitas hanya dari contoh numerik; pembuktian harus berlaku untuk sembarang bilangan bulat dan menggunakan kelipatan bulat $m$.</p>
</details>
<details>
<summary><h3>C. Contoh pengelompokan bilangan bulat negatif dan positif modulo 3</h3></summary>
<p><strong>Brief:</strong> Kongruensi modulo $3$ mengelompokkan seluruh bilangan bulat ke dalam tiga kelas ekuivalensi. Setiap bilangan, baik negatif, nol, maupun positif, termasuk tepat dalam satu kelas.</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan kelas modulo $3$ dari bilangan bulat negatif maupun positif dan menjelaskan keanggotaan kelas dengan keterbagian.</p>
<h4>Poin bahasan</h4><ul><li>Dua bilangan berada dalam kelas yang sama jika selisihnya habis dibagi $3$.</li><li>Tiga kelas dapat ditulis menggunakan wakil $0$, $1$, dan $2$.</li><li>Representasi kelas tidak dibatasi pada bilangan nonnegatif; misalnya, bilangan negatif dapat menjadi wakil kelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelas ekuivalensi $a$ modulo $3$ ialah $[a]_3=\{b\in\mathbb Z:b\equiv a\pmod3\}$. Kelas-kelasnya adalah $[0]_3$, $[1]_3$, dan $[2]_3$, yang saling lepas dan gabungannya seluruh $\mathbb Z$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengelompokkan bilangan, pilih wakil $0$, $1$, atau $2$, lalu kurangi bilangan itu dengan wakil tersebut dan uji keterbagian oleh $3$. Dengan demikian, $[0]_3=\{\ldots,-6,-3,0,3,6,\ldots\}$, $[1]_3=\{\ldots,-5,-2,1,4,7,\ldots\}$, dan $[2]_3=\{\ldots,-4,-1,2,5,8,\ldots\}$.</p>
<h4>Contoh &amp; latihan</h4><p>Bilangan $-8$ termasuk $[1]_3$ karena $-8-1=-9$ habis dibagi $3$; bilangan $11$ juga termasuk $[2]_3$ karena $11-2=9$. Latihan: kelompokkan $-10$, $-1$, $0$, $7$, dan $12$ ke dalam tiga kelas tersebut, lalu tunjukkan satu uji selisih untuk setiap kelas yang terwakili.</p>
<h4>Batas Cakupan</h4><p>Contoh ini hanya menguraikan pengelompokan untuk modulus $3$; rumus umum banyaknya kelas dan penerapannya pada modulus lain dibahas pada materi kelas ekuivalensi.</p>
<h4>Keterkaitan</h4><p>Pembuktian relasi ekuivalen pada subbab B menjamin pengelompokan ini membentuk partisi; pengertian kelas ekuivalensi dapat diperdalam melalui Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengira bilangan negatif tidak mempunyai kelas residu yang sama dengan wakil positif karena penulisannya berbeda.</p>
</details>
<details>
<summary><h3>D. Kompatibilitas kongruensi dengan penjumlahan dan perkalian</h3></summary>
<p><strong>Brief:</strong> Kongruensi tetap berlaku ketika bilangan-bilangan yang kongruen dijumlahkan atau dikalikan secara sepadan. Sifat ini memungkinkan perhitungan modulo dilakukan pada kelas residu, bukan dengan bilangan besar secara langsung.</p>
<h4>Tujuan</h4><p>Pembaca dapat menerapkan kompatibilitas penjumlahan dan perkalian untuk memperoleh kongruensi baru dari kongruensi yang diketahui.</p>
<h4>Poin bahasan</h4><ul><li>Jika $a\equiv b\pmod m$ dan $c\equiv d\pmod m$, jumlah pasangan tersebut kongruen modulo $m$.</li><li>Hasil kali pasangan tersebut juga kongruen modulo $m$.</li><li>Penggantian bilangan dengan wakil kongruennya harus memakai modulus yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $a,b,c,d\in\mathbb Z$, jika $a\equiv b\pmod m$ dan $c\equiv d\pmod m$, maka $a+c\equiv b+d\pmod m$ serta $ac\equiv bd\pmod m$. Kedua implikasi ini mengikuti definisi kongruensi dan aljabar bilangan bulat (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis $a-b=km$ dan $c-d=\ell m$. Untuk penjumlahan, $(a+c)-(b+d)=(k+\ell)m$; untuk perkalian, $ac-bd=a(c-d)+d(a-b)=(a\ell+dk)m$, sehingga kedua selisih habis dibagi $m$.</p>
<h4>Contoh &amp; latihan</h4><p>Karena $14\equiv2\pmod4$ dan $7\equiv3\pmod4$, diperoleh $14+7\equiv2+3\equiv1\pmod4$ serta $14\cdot7\equiv2\cdot3\equiv2\pmod4$. Latihan: gunakan kompatibilitas untuk menentukan $23^2\pmod5$ dengan mengganti $23$ oleh wakilnya modulo $5$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembagian atau pembatalan faktor secara umum, karena pembatalan dalam kongruensi memerlukan syarat tambahan pada faktor dan modulus.</p>
<h4>Keterkaitan</h4><p>Definisi pada subbab A dan kelas-kelas pada subbab C menjadi landasan; sifat ini berguna dalam aritmetika modular dan pembahasan fungsi yang mempertahankan operasi (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan membatalkan faktor dari kedua ruas kongruensi tanpa memeriksa apakah faktor itu relatif prima terhadap modulus.</p>
</details>
<details>
<summary><h3>E. Perbedaan kongruensi modulo m dengan operasi sisa bagi biasa pada bilangan negatif</h3></summary>
<p><strong>Brief:</strong> Kongruensi ditentukan oleh keterbagian selisih dan tidak bergantung pada cara perangkat atau buku menampilkan sisa bagi bilangan negatif. Konvensi sisa perlu dinyatakan agar perhitungan tidak rancu.</p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan pengujian kongruensi dari penentuan sisa bagi, serta menjelaskan mengapa representasi sisa negatif dan nonnegatif dapat berbeda untuk bilangan yang sama.</p>
<h4>Poin bahasan</h4><ul><li>Definisi kongruensi hanya menuntut $m\mid(a-b)$.</li><li>Pembagian bersisa dapat ditulis $a=qm+r$; pilihan rentang $r$ merupakan konvensi representasi.</li><li>Untuk modulus positif, wakil sisa nonnegatif lazim dipilih dalam $0\leq r<m$, tetapi sisa bertanda juga dapat digunakan bila konvensinya jelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika $a\equiv b\pmod m$, keduanya memiliki kelas residu yang sama meskipun penulisan sisanya berbeda menurut konvensi. Dalam pembagian Euclid dengan $m\geq1$, wakil tunggal dipilih dengan $a=qm+r$ dan $0\leq r<m$ (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa kongruensi, hitung selisih dan uji keterbagian; jangan menyimpulkan dari tampilan sisa perangkat tanpa mengetahui konvensinya. Jika diperlukan wakil standar, pilih sisa dalam $[0,m-1]$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $a=-7$ dan $m=3$, pembagian Euclid memberi $-7=(-3)\cdot3+2$, sehingga wakil nonnegatifnya $2$ dan $-7\equiv2\pmod3$. Penulisan $-7=(-2)\cdot3+(-1)$ juga menunjukkan sisa bertanda $-1$, dan $-1\equiv2\pmod3$ karena selisihnya $-3$. Latihan: tuliskan $-11$ sebagai $3q+r$ dengan $0\leq r<3$, lalu tentukan kelasnya modulo $3$.</p>
<h4>Batas Cakupan</h4><p>Pembahasan tidak menetapkan perilaku operator sisa pada setiap bahasa pemrograman atau kalkulator; perilakunya harus diperiksa pada dokumentasi masing-masing.</p>
<h4>Keterkaitan</h4><p>Definisi formal subbab A tetap menjadi dasar, sedangkan pengelompokan pada subbab C memperlihatkan bahwa bilangan negatif dan positif dapat mewakili kelas yang sama (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menyatakan $-7$ tidak kongruen dengan $2$ modulo $3$ hanya karena suatu prosedur menampilkan sisa $-1$, padahal $-1\equiv2\pmod3$.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Kelas kongruensi dan aritmetika sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kelas kongruensi modulo bilangan bulat positif, pemilihan wakil kanonik, dan operasi penjumlahan serta perkalian pada kelas sisa. Pembahasan dibatasi pada aritmetika sisa dasar dan penerapannya pada kalender serta jam 24-jam. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Struktur kelas sisa [0], [1], ..., [m − 1] dalam ℤ_m</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan kelas kongruensi modulo $m$ sebagai himpunan bilangan bulat yang memiliki sisa sama ketika dibagi $m$. Kelas-kelas tersebut membentuk partisi atas $\mathbb{Z}$ dan menjadi unsur-unsur himpunan hasil bagi $\mathbb{Z}_m$.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menjelaskan kelas-kelas dalam $\mathbb{Z}_m$ dan menunjukkan bahwa setiap bilangan bulat termasuk tepat satu kelas modulo $m$.</p>
<h4>Poin bahasan</h4><ul><li>Definisi kongruensi $a\equiv b\pmod m$ melalui keterbagian $m\mid(a-b)$.</li><li>Kelas $[a]=\{x\in\mathbb{Z}:x\equiv a\pmod m\}$ dan notasi $\mathbb{Z}_m=\{[0],[1],\ldots,[m-1]\}$.</li><li>Kelas berbeda saling lepas dan gabungannya adalah $\mathbb{Z}$; wakil yang berbeda dapat menyatakan kelas yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $m\in\mathbb{Z}$ dengan $m&gt;0$, berlaku $[a]=[b]$ tepat ketika $a\equiv b\pmod m$, atau secara ekuivalen $m\mid(a-b)$. Setiap kelas memiliki tepat satu wakil dari $\{0,1,\ldots,m-1\}$; konsep relasi ekuivalen dan kelas ekuivalensi mendasari pernyataan ini (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengidentifikasi kelas $[a]$, hitung sisa pembagian $a$ oleh $m$ dan pilih wakil $r$ dengan $0\le r&lt;m$. Dua bilangan berada dalam kelas yang sama jika selisihnya merupakan kelipatan $m$.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo $4$, bilangan $-5$, $-1$, $3$, dan $7$ berada dalam kelas yang sama karena masing-masing berselisih dengan $3$ sebesar kelipatan $4$; jadi $[-5]=[-1]=[3]=[7]=[3]$. Latihan: tentukan kelas kanonik dari $-8$, $10$, dan $14$ modulo $6$, lalu kelompokkan bilangan yang mewakili kelas sama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas struktur aljabar umum seperti grup hasil bagi; pembahasannya dibatasi pada kelas bilangan bulat modulo $m$.</p>
<h4>Keterkaitan</h4><p>Pemahaman relasi ekuivalen menjadi prasyarat, sedangkan identifikasi kelas sisa ini digunakan pada contoh modulo kecil di Subbab B (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan kelas $[a]$ dengan satu bilangan saja: kelas itu memuat tak terhingga banyak bilangan bulat yang berbeda sebesar kelipatan $m$.</p>
</details>
<details>
<summary><h3>B. Contoh perhitungan cepat pada kelas sisa modulo 4 dan modulo 5</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pengenalan pola berulang pada kelas sisa modulo $4$ dan modulo $5$. Contoh digunakan untuk melihat bahwa bilangan yang berbeda dapat memberikan sisa yang sama tanpa harus mendaftar seluruh anggota kelas.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan kelas sisa beberapa bilangan bulat modulo $4$ dan $5$ dengan menggunakan keterbagian dan sisa pembagian secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Pengelompokan bilangan berdasarkan sisa pembagian.</li><li>Hubungan antara penambahan kelipatan modulus dan kesamaan kelas.</li><li>Pemeriksaan hasil dengan selisih bilangan yang habis dibagi modulus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi $a\equiv b\pmod m$ menyatakan bahwa $a$ dan $b$ memiliki sisa yang sama ketika dibagi $m$. Dengan demikian, $a$ dan $a+km$ berada dalam kelas yang sama untuk setiap $k\in\mathbb{Z}$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangi atau tambahkan kelipatan $m$ sampai diperoleh wakil dalam rentang $0\le r&lt;m$. Untuk bilangan negatif, pilih kelipatan yang membuat sisa akhir tidak negatif, misalnya $-1\equiv m-1\pmod m$.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo $4$, $23=5\cdot4+3$, sehingga $[23]=[3]$; modulo $5$, $23=4\cdot5+3$, sehingga $[23]=[3]$. Sebagai pemeriksaan, $23-3=20$ habis dibagi $4$ maupun $5$. Latihan: tentukan kelas kanonik $-14$ modulo $4$ dan $-14$ modulo $5$, lalu verifikasi masing-masing dengan selisih terhadap wakilnya.</p>
<h4>Batas Cakupan</h4><p>Contoh hanya memakai modulus $4$ dan $5$ serta tidak mengembangkan algoritme pembagian atau teori keterbagian secara umum.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggunakan pengertian kelas dari Subbab A dan menyiapkan keterampilan memilih wakil kanonik pada Subbab C (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Untuk bilangan negatif, sisa yang dipilih dalam representasi kanonik tidak boleh negatif, sekalipun pembagian informal menghasilkan bilangan negatif sebagai sisa.</p>
</details>
<details>
<summary><h3>C. Representasi kanonik sisa non-negatif terkecil r ∈ {0, ..., m − 1}</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara tunggal dan konsisten untuk menuliskan setiap kelas dengan sisa tak negatif terkecil. Representasi ini memudahkan perbandingan kelas dan perhitungan lanjutan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengubah bilangan bulat positif maupun negatif menjadi wakil kanonik modulo $m$ dan menjelaskan keunikannya.</p>
<h4>Poin bahasan</h4><ul><li>Teorema pembagian dengan sisa untuk $m&gt;0$.</li><li>Rentang sisa kanonik $0\le r&lt;m$.</li><li>Keunikan wakil kanonik dalam setiap kelas kongruensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap $a\in\mathbb{Z}$ dan $m&gt;0$, terdapat tepat satu pasangan bilangan bulat $q,r$ sehingga $a=qm+r$ dan $0\le r&lt;m$. Bilangan $r$ disebut sisa kanonik atau wakil kanonik kelas $[a]$ modulo $m$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Temukan $q$ sehingga $qm\le a&lt;(q+1)m$, lalu hitung $r=a-qm$. Jika hasil awal negatif, tambahkan kelipatan $m$ secukupnya hingga masuk rentang $0\le r&lt;m$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $a=-17$ dan $m=6$, pilih $q=-3$, sehingga $-17=(-3)\cdot6+1$; wakil kanoniknya adalah $r=1$ dan $[-17]=[1]$ modulo $6$. Latihan: tentukan $q$ dan $r$ dalam bentuk $a=qm+r$ untuk $a=38$ dan $a=-23$ dengan $m=7$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas sisa untuk modulus positif dan tidak memperluas definisi pembagian bersisa ke modulus nol atau modulus negatif.</p>
<h4>Keterkaitan</h4><p>Konsep pembagian bersisa memperjelas contoh di Subbab B dan menjadi dasar menghitung hasil operasi kelas sisa pada Subbab D (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Keunikan wakil kanonik berlaku dalam rentang $0\le r&lt;m$, bukan di antara semua bilangan yang mewakili kelas yang sama.</p>
</details>
<details>
<summary><h3>D. Pengenalan penjumlahan dan perkalian kelas sisa (well-definedness)</h3></summary>
<p><strong>Brief:</strong> Subbab ini mendefinisikan penjumlahan dan perkalian kelas sisa dengan melakukan operasi pada wakilnya. Sifat well-definedness memastikan hasil tidak bergantung pada wakil tertentu yang dipilih dari tiap kelas.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menghitung jumlah dan hasil kali dua kelas sisa serta menjelaskan mengapa definisi tersebut tidak bergantung pada pilihan wakil.</p>
<h4>Poin bahasan</h4><ul><li>Operasi $[a]+[b]=[a+b]$ dan $[a][b]=[ab]$.</li><li>Jika $a\equiv a'\pmod m$ dan $b\equiv b'\pmod m$, maka $a+b\equiv a'+b'\pmod m$.</li><li>Kongruensi juga terpelihara oleh perkalian: $ab\equiv a'b'\pmod m$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada $\mathbb{Z}_m$, tetapkan $[a]+[b]=[a+b]$ dan $[a]\cdot[b]=[ab]$. Definisi ini well-defined karena mengganti wakil dengan bilangan kongruen tidak mengubah kelas hasil; sifat tersebut mengikuti aturan kongruensi terhadap penjumlahan dan perkalian (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan atau kalikan wakil yang tersedia, lalu ambil sisa kanonik modulo $m$. Untuk memeriksa well-definedness, tulis $a'=a+km$ dan $b'=b+\ell m$ dengan $k,\ell\in\mathbb{Z}$; selisih hasil operasi masing-masing habis dibagi $m$.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam $\mathbb{Z}_5$, $[3]+[4]=[7]=[2]$ dan $[3]\cdot[4]=[12]=[2]$. Mengganti $[3]$ dengan $[8]$ tidak mengubah hasil: $[8]+[4]=[12]=[2]$ dan $[8]\cdot[4]=[32]=[2]$. Latihan: hitung $[4]+[5]$ dan $[4]\cdot[5]$ dalam $\mathbb{Z}_6$, kemudian tunjukkan bahwa mengganti $[5]$ dengan $[-1]$ memberikan kelas hasil yang sama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya memperkenalkan dua operasi dan alasan keduanya well-defined; pembahasan invers perkalian dan struktur medan berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Representasi kanonik pada Subbab C membantu menyajikan hasil operasi, sedangkan operasi kelas sisa merupakan penerapan relasi kongruensi (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan hasil operasi kelas sebagai bilangan biasa tanpa mengambil kelasnya: hasil yang didefinisikan adalah $[a+b]$ atau $[ab]$.</p>
</details>
<details>
<summary><h3>E. Latihan mengelompokkan himpunan bilangan campuran ke kelas ℤ_6</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan partisi modulo $6$ pada himpunan berisi bilangan positif, negatif, dan nol. Pengelompokan dilakukan menurut sisa kanonik, bukan menurut tanda atau besar bilangan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mempartisi himpunan bilangan bulat campuran ke dalam enam kelas modulo $6$ dan memeriksa bahwa setiap unsur ditempatkan tepat satu kali.</p>
<h4>Poin bahasan</h4><ul><li>Penentuan sisa kanonik masing-masing anggota himpunan.</li><li>Pengelompokan unsur ke kelas $[0],[1],[2],[3],[4],[5]$.</li><li>Pemeriksaan bahwa kelompok saling lepas dan gabungannya tepat sama dengan himpunan semula.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan hingga $S\subseteq\mathbb{Z}$, kelompok kelas ke-$r$ adalah $S_r=\{x\in S:x\equiv r\pmod 6\}$, dengan $r\in\{0,1,2,3,4,5\}$. Kelas-kelas ini membentuk partisi atas $S$ setelah kelompok kosong diizinkan (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap $x\in S$, tulis $x=6q+r$ dengan $0\le r&lt;6$, lalu masukkan $x$ ke $S_r$. Periksa bahwa setiap unsur muncul pada satu kelompok saja dan bahwa keenam kelompok bersama-sama memuat semua unsur $S$.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $S=\{-8,-3,0,5,8,11\}$. Karena wakil kanoniknya berturut-turut $4,3,0,5,2,5$, diperoleh $S_0=\{0\}$, $S_1=\varnothing$, $S_2=\{8\}$, $S_3=\{-3\}$, $S_4=\{-8\}$, dan $S_5=\{5,11\}$. Latihan: kelompokkan $T=\{-13,-6,-1,2,7,14\}$ ke dalam kelas modulo $6$ dan pastikan jumlah anggota seluruh kelompok sama dengan $6$.</p>
<h4>Batas Cakupan</h4><p>Latihan menggunakan himpunan hingga dan tidak membahas cara menyajikan partisi tak hingga secara komputasional.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggabungkan kelas ekuivalensi pada Subbab A dengan wakil kanonik pada Subbab C dan menjadi dasar contoh penerapan di Subbab F (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Bilangan negatif harus dikelompokkan menurut sisa kanoniknya; misalnya, $-1$ masuk kelas $[5]$ modulo $6$, bukan kelas dengan sisa negatif.</p>
</details>
<details>
<summary><h3>F. Pemetaan aplikasi kongruensi pada perhitungan hari dan jam 24-jam</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan aritmetika modulo pada siklus hari dalam sepekan dan waktu dengan format 24-jam. Perhitungan menyederhanakan penambahan durasi atau jumlah hari dengan membuang kelipatan panjang siklus.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyelesaikan persoalan sederhana tentang hari dan waktu dengan menentukan sisa modulo panjang siklus yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Hari dalam sepekan berulang setiap $7$ hari sehingga pergeseran hari dapat dihitung modulo $7$.</li><li>Jam dalam sehari berulang setiap $24$ jam sehingga waktu setelah penambahan durasi dapat dihitung modulo $24$.</li><li>Perhitungan pada jam dan menit perlu memperhitungkan pertukaran $60$ menit menjadi satu jam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika hari Senin diberi indeks $0$, indeks hari setelah $d$ hari adalah $(w+d)\bmod 7$, dengan $w$ indeks hari awal. Untuk jam bulat, jam setelah $h$ jam dari pukul $t$ adalah $(t+h)\bmod 24$; konvensi indeks hari dan jam harus dinyatakan dengan jelas (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk hari, jumlahkan indeks awal dan banyak hari, lalu ambil sisa modulo $7$. Untuk waktu, ubah durasi menjadi jam dan menit, jumlahkan menit terlebih dahulu, tukarkan setiap $60$ menit menjadi satu jam, lalu ambil sisa jam modulo $24$.</p>
<h4>Contoh &amp; latihan</h4><p>Jika hari ini Senin dan suatu kegiatan berlangsung $10$ hari lagi, maka $10\equiv3\pmod 7$ sehingga kegiatannya jatuh pada Kamis. Jika waktu sekarang pukul $22.40$ dan perjalanan berlangsung $3$ jam $35$ menit, totalnya menjadi $26.15$ setelah penukaran menit, yaitu pukul $02.15$ pada hari berikutnya; $26\equiv2\pmod{24}$. Latihan: tentukan hari $100$ hari setelah Rabu dan waktu $5$ jam $50$ menit setelah pukul $21.25$.</p>
<h4>Batas Cakupan</h4><p>Model ini mengasumsikan siklus hari tetap tujuh hari dan format waktu 24-jam, tanpa zona waktu, perubahan kalender, atau perubahan waktu musiman.</p>
<h4>Keterkaitan</h4><p>Penerapan ini menggunakan representasi kanonik dan pengelompokan kelas sisa dari Subbab C dan E; pembahasan pemodelan diskret lebih lanjut dapat dirujuk pada Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Dalam soal waktu, mengambil sisa modulo $24$ sebelum menormalkan menit dapat menghasilkan jawaban keliru, dan waktu yang melewati tengah malam harus dicatat sebagai hari berikutnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Pengertian dan sifat urutan parsial (poset)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengenali urutan parsial melalui sifat relasi, contoh pada keterbagian dan inklusi, serta pasangan yang dapat atau tidak dapat dibandingkan. Pembahasan urutan total dan diagram Hasse secara mendalam berada di luar cakupan bab ini. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Syarat refleksif, antisimetris, dan transitif pada relasi ≼</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan tiga syarat yang bersama-sama menentukan apakah suatu relasi merupakan urutan parsial. Pemeriksaan dilakukan pada semua unsur dalam himpunan, bukan hanya pada beberapa pasangan yang kebetulan terlihat dalam contoh (Rosen, 2019).</p>
<h4>Tujuan</h4><p>Peserta didik dapat menguji refleksivitas, antisimetri, dan transitivitas suatu relasi pada himpunan berhingga dengan memeriksa pasangan-pasangannya secara sistematis.</p>
<h4>Poin bahasan</h4><ul><li>Refleksif berarti setiap unsur berelasi dengan dirinya sendiri.</li><li>Antisimetris membatasi pasangan dua arah: jika dua unsur berbeda saling berelasi, sifat ini gagal.</li><li>Transitif meneruskan hubungan dari unsur pertama ke unsur ketiga melalui unsur perantara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $\preceq$ pada himpunan $A$ disebut urutan parsial jika refleksif, antisimetris, dan transitif. Secara berurutan, syaratnya adalah $x\preceq x$; jika $x\preceq y$ dan $y\preceq x$, maka $x=y$; serta jika $x\preceq y$ dan $y\preceq z$, maka $x\preceq z$, untuk semua $x,y,z\in A$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji relasi pada himpunan berhingga, periksa seluruh pasangan diagonal $(x,x)$, cari pasangan dua arah untuk unsur berbeda, lalu uji setiap rangkaian $(x,y)$ dan $(y,z)$ terhadap keberadaan $(x,z)$. Satu kegagalan saja cukup untuk menyimpulkan bahwa relasi bukan urutan parsial.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2,3\}$, relasi $\preceq=\{(1,1),(2,2),(3,3),(1,2),(1,3),(2,3)\}$ refleksif karena memuat ketiga pasangan diagonal, antisimetris karena tidak ada pasangan dua arah untuk unsur berbeda, dan transitif karena $(1,2)$ serta $(2,3)$ disertai $(1,3)$. Latihan terukur: uji ketiga sifat pada relasi $\{(1,1),(2,2),(1,2)\}$ di $\{1,2\}$ dan tuliskan satu alasan untuk setiap sifat.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pemeriksaan pada tiga sifat dasar dan belum membahas representasi urutan dengan diagram atau sifat batas atas dan batas bawah.</p>
<h4>Keterkaitan</h4><p>Pemahaman relasi dan pasangan berurutan menjadi prasyarat, sedangkan pembedaan antisimetri dari simetri pada Subbab B memperjelas syarat kedua (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari adalah menyamakan antisimetri dengan larangan semua pasangan dua arah, padahal pasangan $(x,x)$ tetap diizinkan.</p>
</details>
<details>
<summary><h3>B. Perbedaan tegas antara simetris (ekuivalen) dan antisimetris (urutan)</h3></summary>
<p><strong>Brief:</strong> Simetri dan antisimetri memiliki nama yang mirip, tetapi aturan logisnya berbeda. Simetri menuntut arah balik untuk setiap pasangan, sedangkan antisimetri hanya menyimpulkan kesamaan unsur apabila arah balik juga terjadi (Stanford CS103, 2012).</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan apakah relasi contoh bersifat simetris atau antisimetris, serta menjelaskan mengapa kedua sifat itu tidak saling menggantikan.</p>
<h4>Poin bahasan</h4><ul><li>Simetris: pasangan $(x,y)$ selalu disertai $(y,x)$.</li><li>Antisimetris: pasangan $(x,y)$ dan $(y,x)$ secara bersamaan hanya mungkin jika $x=y$.</li><li>Relasi ekuivalen bersifat refleksif, simetris, dan transitif; urutan parsial menggunakan refleksif, antisimetris, dan transitif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ simetris jika untuk setiap $x,y$, $xRy\Rightarrow yRx$; relasi itu antisimetris jika $xRy\land yRx\Rightarrow x=y$. Simetri mengharuskan pasangan balik, sementara antisimetri mengatur akibat ketika pasangan balik tersebut ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji simetri, ambil setiap pasangan terurut dalam $R$ dan cari pasangan terbaliknya. Untuk menguji antisimetri, cari pasangan dua arah dengan unsur berbeda; penemuan satu contoh seperti itu langsung menggugurkan antisimetri.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2\}$, relasi kesamaan $\{(1,1),(2,2)\}$ bersifat simetris dan antisimetris. Relasi $\leq$ pada bilangan asli bersifat antisimetris, tetapi tidak simetris karena $1\leq2$ sedangkan $2\not\leq1$. Latihan terukur: klasifikasikan relasi $\{(a,a),(b,b),(a,b),(b,a)\}$ pada $\{a,b\}$ untuk kedua sifat tersebut dan jelaskan hasilnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membedakan dua sifat relasi, tetapi tidak mengembangkan seluruh teori kelas ekuivalensi atau partisi.</p>
<h4>Keterkaitan</h4><p>Definisi tiga sifat urutan parsial pada Subbab A menjadi prasyarat, sedangkan contoh poset konkret pada Subbab C menunjukkan penggunaan antisimetri (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa relasi antisimetris tidak pernah memiliki pasangan dua arah, sebab pasangan $(x,x)$ memenuhi kedua arah tanpa melanggar antisimetri.</p>
</details>
<details>
<summary><h3>C. Contoh poset keterbagian (D_n, |) dan inklusi himpunan (𝒫(S), ⊆)</h3></summary>
<p><strong>Brief:</strong> Keterbagian dan inklusi merupakan model penting urutan parsial karena keduanya refleksif, antisimetris, dan transitif. Contoh terhitung membantu menunjukkan bahwa unsur dalam poset tidak harus semuanya dapat dibandingkan satu sama lain (Rosen, 2019).</p>
<h4>Tujuan</h4><p>Peserta didik dapat memverifikasi sifat poset keterbagian dan poset inklusi, serta menentukan beberapa pasangan yang berhubungan di dalamnya.</p>
<h4>Poin bahasan</h4><ul><li>$D_n$ menyatakan himpunan pembagi positif dari bilangan bulat positif $n$.</li><li>Relasi $a\mid b$ berarti $b$ merupakan kelipatan bulat dari $a$.</li><li>$\mathcal{P}(S)$ adalah himpunan semua bagian dari $S$, dengan urutan inklusi $\subseteq$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada $D_n$, urutan didefinisikan oleh $a\preceq b$ jika dan hanya jika $a\mid b$. Pada $\mathcal{P}(S)$, urutan didefinisikan oleh $X\preceq Y$ jika dan hanya jika $X\subseteq Y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Keterbagian refleksif karena $a=1\cdot a$, antisimetris pada bilangan bulat positif, dan transitif karena $a\mid b$ serta $b\mid c$ mengakibatkan $a\mid c$. Inklusi memenuhi ketiga syarat karena $X\subseteq X$, kesamaan dua inklusi berlawanan memberi $X=Y$, dan $X\subseteq Y\subseteq Z$ memberi $X\subseteq Z$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=12$, $D_{12}=\{1,2,3,4,6,12\}$; misalnya $2\mid6$ dan $3\mid12$, tetapi $2\nmid3$. Jika $S=\{a,b\}$, maka $\mathcal{P}(S)=\{\varnothing,\{a\},\{b\},\{a,b\}\}$; berlaku $\{a\}\subseteq\{a,b\}$, tetapi $\{a\}\nsubseteq\{b\}$. Latihan terukur: tuliskan semua pembagi positif $18$ dan tentukan apakah $3$ serta $6$ dapat dibandingkan; lalu tentukan apakah $\{b\}$ dan $\{a,b\}$ berhubungan oleh inklusi.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada pemeriksaan sifat dan pasangan, tanpa membahas algoritma faktorisasi atau struktur kisi secara formal.</p>
<h4>Keterkaitan</h4><p>Definisi poset dari Subbab A menjadi dasar, sementara konsep pasangan sebanding dan tak sebanding pada Subbab D dapat dilihat langsung dalam kedua contoh (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum adalah menganggap setiap dua pembagi atau setiap dua himpunan bagian pasti dapat dibandingkan, padahal keterbagian dan inklusi dapat menghasilkan pasangan tak sebanding.</p>
</details>
<details>
<summary><h3>D. Konsep pasangan sebanding (comparable) dan tak sebanding (incomparable)</h3></summary>
<p><strong>Brief:</strong> Istilah sebanding menjelaskan hubungan antara dua unsur tertentu dalam suatu urutan parsial, bukan sifat yang otomatis dimiliki semua pasangan. Perbedaan ini menjelaskan mengapa urutan parsial tidak selalu mengurutkan seluruh unsur secara linear (Bloch, 2011).</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengklasifikasikan pasangan unsur pada poset sebagai sebanding atau tak sebanding dengan menggunakan arah relasi yang benar.</p>
<h4>Poin bahasan</h4><ul><li>Dua unsur sebanding jika salah satunya berada di bawah atau sama dengan yang lain.</li><li>Dua unsur tak sebanding jika tidak ada hubungan dalam kedua arah.</li><li>Pasangan yang tak sebanding tidak melanggar sifat poset; kondisi itu diperbolehkan oleh urutan parsial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam poset $(P,\preceq)$, unsur $x$ dan $y$ sebanding jika $x\preceq y$ atau $y\preceq x$. Keduanya tak sebanding jika $x\npreceq y$ dan $y\npreceq x$; untuk unsur berbeda, notasi yang lazim ialah $x\parallel y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa dua arah secara terpisah: uji apakah $x\preceq y$, lalu apakah $y\preceq x$. Jika sedikitnya satu benar, pasangan sebanding; jika keduanya salah, pasangan tak sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $D_{12}$ dengan keterbagian, $2$ dan $6$ sebanding karena $2\mid6$, sedangkan $4$ dan $6$ tak sebanding karena $4\nmid6$ dan $6\nmid4$. Pada $\mathcal{P}(\{a,b\})$, $\{a\}$ dan $\{b\}$ tak sebanding. Latihan terukur: klasifikasikan pasangan $(3,12)$ dan $(4,6)$ di $D_{12}$ serta pasangan $(\varnothing,\{b\})$ dan $(\{a\},\{b\})$ pada himpunan bagian tersebut.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan klasifikasi pasangan dan tidak membahas rantai, antirantai, atau ukuran lebar poset.</p>
<h4>Keterkaitan</h4><p>Poset keterbagian dan inklusi pada Subbab C menyediakan contoh prasyarat, sedangkan urutan parsial ketat pada Subbab E memberi notasi untuk hubungan yang tidak sama (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Jangan mengartikan “tak sebanding” sebagai “unsurnya tidak dapat dibandingkan secara numerik”; istilah ini secara khusus berarti kedua arah relasi tidak berlaku.</p>
</details>
<details>
<summary><h3>E. Pengenalan urutan parsial ketat (&lt;) yang bersifat irrefleksif dan asimetris</h3></summary>
<p><strong>Brief:</strong> Urutan parsial ketat menyatakan hubungan urutan tanpa membolehkan unsur berhubungan dengan dirinya sendiri. Notasi dan definisinya perlu dibedakan dari urutan parsial tidak ketat yang bersifat refleksif (Rosen, 2019).</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan apakah suatu relasi bersifat irrefleksif dan asimetris serta membentuk versi ketat dari urutan parsial tidak ketat.</p>
<h4>Poin bahasan</h4><ul><li>Irrefleksif berarti tidak ada unsur $x$ yang memenuhi $x&lt;x$.</li><li>Asimetris berarti $x&lt;y$ mengakibatkan $y&lt;x$ tidak berlaku.</li><li>Urutan ketat yang berasal dari poset menghilangkan hubungan setiap unsur dengan dirinya sendiri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $&lt;$ disebut urutan parsial ketat jika irrefleksif dan transitif; akibatnya relasi itu asimetris. Dari urutan parsial $\preceq$, definisikan $x&lt;y$ jika dan hanya jika $x\preceq y$ dan $x\ne y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membentuk urutan ketat, pertahankan pasangan berurutan $\preceq$ hanya jika kedua unsurnya berbeda. Periksa irrefleksivitas dengan memastikan tidak ada pasangan $(x,x)$; periksa transitivitas dengan aturan yang sama seperti pada relasi lain, dan simpulkan antisimetri versi tidak ketat tidak berarti kesimetrian.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $D_{12}$, relasi ketat yang diturunkan dari keterbagian memuat $2&lt;6$ dan $3&lt;12$, tetapi tidak memuat $2&lt;2$; selain itu $2&lt;6$ tidak diikuti $6&lt;2$. Latihan terukur: dari urutan $\preceq=\{(1,1),(2,2),(1,2)\}$ pada $\{1,2\}$, tuliskan relasi ketat hasil turunannya dan nyatakan apakah relasi itu irrefleksif serta asimetris.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengenalkan hubungan antara urutan tidak ketat dan ketat, tetapi belum membahas urutan ketat leksikografis atau pengurutan algoritmik.</p>
<h4>Keterkaitan</h4><p>Definisi dan pengujian poset pada Subbab A menjadi prasyarat, sedangkan pembedaan relasi simetris dan antisimetri pada Subbab B membantu menghindari kekeliruan saat membaca arah hubungan (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari adalah memasukkan pasangan $(x,x)$ ke dalam urutan ketat atau menganggap bahwa setiap relasi asimetris otomatis transitif.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Diagram Hasse untuk poset berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyederhanakan dan membaca representasi graf dari poset berhingga, termasuk pengenalan diagram yang isomorfis. Pembahasan berfokus pada relasi urutan parsial dan tidak mencakup algoritma untuk poset tak berhingga. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Tiga langkah reduksi digraf menjadi diagram Hasse (hapus gelung, panah transitif, dan arah)</h3></summary>
<p><strong>Brief:</strong> Diagram Hasse menyederhanakan digraf relasi urutan parsial tanpa kehilangan informasi keterbandingan. Penyederhanaan dilakukan dengan menghilangkan gelung, panah yang dapat disimpulkan melalui transitivitas, lalu arah panah; posisi simpul menyampaikan arah urutan.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah digraf relasi urutan parsial berhingga menjadi diagram Hasse dengan menerapkan tiga langkah reduksi secara berurutan.</p>
<h4>Poin bahasan</h4><ul><li>Gelung $x\to x$ menyatakan refleksivitas dan dihilangkan karena setiap unsur dianggap berhubungan dengan dirinya sendiri.</li><li>Panah transitif dihilangkan jika hubungan antara kedua ujungnya sudah terwakili oleh jalur melalui unsur perantara.</li><li>Arah panah dihapus setelah simpul ditata sehingga unsur yang lebih kecil berada lebih rendah; garis yang tersisa disebut hubungan penutup.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam poset $(P,\preceq)$, unsur $y$ menutupi $x$ jika $x\prec y$ dan tidak ada $z\in P$ dengan $x\prec z\prec y$. Diagram Hasse menggambar simpul untuk unsur poset dan garis tanpa panah untuk setiap pasangan penutup, dengan unsur yang lebih besar ditempatkan lebih tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari digraf relasi: hapus semua gelung; hapus panah $x\to y$ bila terdapat jalur naik lain dari $x$ ke $y$ melalui sedikitnya satu simpul perantara; lalu hilangkan kepala panah dan tata simpul menurut urutan. Garis yang tersisa menghubungkan tepat pasangan penutup.</p>
<h4>Contoh &amp; latihan</h4><p>Pada himpunan $\{1,2,3,6\}$ dengan relasi “membagi”, digraf lengkap memiliki gelung dan panah $1\to6$ serta $2\to6$ dan $3\to6$; panah $1\to6$ transitif melalui $2$ maupun $3$, sedangkan $2\to6$ dan $3\to6$ tidak transitif dalam himpunan ini. Setelah reduksi, garisnya ialah $1$–$2$, $1$–$3$, $2$–$6$, dan $3$–$6$. Latihan: untuk poset pembagi $12$ dengan relasi membagi, tulis semua pasangan penutup dan tunjukkan satu panah yang dihilangkan karena transitif.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya mereduksi relasi urutan parsial yang sudah diketahui sebagai poset; pembuktian sifat poset dibahas pada bab tentang relasi dan urutan parsial.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah refleksivitas, antisimetri, dan transitivitas; pemahaman hubungan penutup menjadi dasar untuk membaca diagram pada subbab C (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Menghapus garis hanya karena tampak panjang atau ramai, bukan karena hubungan ujungnya memang sudah dapat disimpulkan melalui jalur perantara.</p>
</details>
<details>
<summary><h3>B. Menggambar diagram Hasse himpunan kuasa 𝒫({a, b, c}) dan pembagi 24</h3></summary>
<p><strong>Brief:</strong> Dua contoh ini memperlihatkan diagram Hasse dari relasi inklusi dan relasi membagi. Tingkat simpul membantu menunjukkan pola pasangan penutup tanpa menggambar semua pasangan yang dapat dibandingkan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menggambar diagram Hasse untuk $\mathcal{P}(\{a,b,c\})$ berurutan menurut inklusi dan untuk himpunan pembagi positif $24$ berurutan menurut relasi membagi.</p>
<h4>Poin bahasan</h4><ul><li>Untuk himpunan kuasa, setiap simpul adalah subset dan hubungan penutup menambahkan tepat satu unsur.</li><li>Susun subset menurut banyaknya unsur: tingkat bawah berisi himpunan kosong dan tingkat atas berisi himpunan penuh.</li><li>Untuk pembagi, hubungan penutup diperoleh dengan mengalikan suatu pembagi dengan satu faktor prima sehingga hasilnya tetap membagi $24$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>$\mathcal{P}(S)$ adalah himpunan semua subset dari $S$, dengan urutan $X\preceq Y$ jika $X\subseteq Y$. Pada pembagi positif $24$, gunakan $x\preceq y$ jika $x\mid y$; arah “lebih besar” pada diagram berarti lebih besar menurut relasi yang sedang digunakan, bukan selalu lebih besar secara visual pada ukuran atau nilai lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk $\mathcal{P}(\{a,b,c\})$, buat empat tingkat berdasarkan ukuran subset $0,1,2,3$ dan hubungkan $X$ ke $X\cup\{u\}$ untuk setiap $u\notin X$. Untuk pembagi $24$, letakkan $\{1,2,3,4,6,8,12,24\}$ pada tingkat yang konsisten dengan pembagian dan hubungkan pasangan penutup.</p>
<h4>Contoh &amp; latihan</h4><p>Pada himpunan kuasa, dari simpul $\{a\}$ terdapat garis ke $\{a,b\}$ dan $\{a,c\}$; tidak ada garis langsung ke $\{a,b,c\}$ karena kedua hubungan itu dapat dilalui simpul perantara. Pada pembagi $24$, seluruh garis penutup adalah $1$–$2$, $1$–$3$, $2$–$4$, $2$–$6$, $3$–$6$, $4$–$8$, $4$–$12$, $6$–$12$, $8$–$24$, dan $12$–$24$. Latihan: gambar kedua diagram tersebut dan hitung jumlah simpul serta garisnya; hasil yang diharapkan masing-masing adalah $8$ simpul dengan $12$ garis, serta $8$ simpul dengan $10$ garis.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menggunakan himpunan berhingga dan relasi yang ditetapkan secara langsung; sifat umum kisi dan struktur aljabar tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah operasi himpunan dan pembagian bilangan bulat; contoh ini menerapkan konsep pasangan penutup yang dijelaskan oleh Rosen (2019) dan Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Menghubungkan setiap pasangan subset yang saling inklusi atau setiap pasangan pembagi, sehingga garis transitif ikut tergambar.</p>
</details>
<details>
<summary><h3>C. Membaca kembali relasi keterbandingan dari jalur menanjak pada diagram</h3></summary>
<p><strong>Brief:</strong> Diagram Hasse dapat dibaca kembali untuk menentukan apakah dua unsur saling terbandingkan. Jalur naik menggabungkan hubungan penutup menjadi hubungan urutan yang lebih panjang.</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan keterbandingan dua simpul dengan memeriksa ada atau tidaknya jalur menanjak dari simpul yang lebih rendah ke simpul yang lebih tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Jalur menanjak dari $x$ ke $y$ menyatakan $x\preceq y$; jika simpul berbeda, maka $x\prec y$.</li><li>Hubungan urutan dapat melibatkan beberapa garis, meskipun garis langsung hanya menunjukkan pasangan penutup.</li><li>Jika tidak ada jalur menanjak ke salah satu arah di antara dua simpul berbeda, keduanya tidak terbandingkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jalur menanjak dari $x$ ke $y$ adalah urutan simpul $x=x_0,x_1,\ldots,x_k=y$ dengan setiap garis berturut-turut naik pada diagram. Untuk $k\geq1$, jalur tersebut menunjukkan $x\prec y$; hubungan refleksif $x\preceq x$ tetap berlaku meskipun tidak digambar sebagai garis.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji $x\preceq y$, telusuri garis dari $x$ menuju tingkat yang lebih tinggi sampai mencapai $y$ atau kehabisan jalur. Jika $x\neq y$ dan tidak ada jalur dari $x$ ke $y$ maupun dari $y$ ke $x$, pasangan itu tidak terbandingkan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada diagram $\mathcal{P}(\{a,b,c\})$, terdapat jalur $\varnothing\to\{a\}\to\{a,b\}$, sehingga $\varnothing\subseteq\{a,b\}$. Simpul $\{a\}$ dan $\{b\}$ tidak terbandingkan karena tidak ada jalur menanjak dari salah satunya ke yang lain. Latihan: pada diagram pembagi $24$, tentukan apakah $2$ terbandingkan dengan $12$, apakah $8$ terbandingkan dengan $12$, dan berikan jalur untuk setiap pasangan yang terbandingkan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas keterbandingan dalam poset yang digambarkan secara benar, bukan penentuan relasi dari data yang belum diketahui.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pembacaan garis penutup pada subbab A dan B; konsep jalur serta relasi transitif juga berkaitan dengan pembahasan relasi pada Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Menganggap dua simpul terbandingkan hanya karena berada pada tingkat yang berbeda, padahal belum tentu ada jalur menanjak yang menghubungkan keduanya.</p>
</details>
<details>
<summary><h3>D. Mengidentifikasi dua diagram Hasse yang berbeda gambar namun isomorfis</h3></summary>
<p><strong>Brief:</strong> Letak dan bentuk visual diagram Hasse tidak tunggal. Dua gambar dapat menyatakan poset yang sama secara struktural apabila pemetaan simpulnya mempertahankan urutan atau, setara untuk diagram Hasse, hubungan penutup.</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan apakah dua diagram Hasse isomorfis dengan mengusulkan pemetaan satu-satu yang mempertahankan hubungan penutup.</p>
<h4>Poin bahasan</h4><ul><li>Isomorfisme memasangkan setiap simpul pada diagram pertama dengan tepat satu simpul pada diagram kedua.</li><li>Pemetaan harus mempertahankan arah urutan: $x\preceq y$ tepat ketika citra $x$ berada di bawah citra $y$ menurut urutan diagram kedua.</li><li>Pemindahan posisi, perubahan kemiringan garis, atau pembalikan kiri-kanan tidak mengubah struktur selama urutan tetap terjaga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Poset $(P,\preceq_P)$ dan $(Q,\preceq_Q)$ isomorfis jika ada bijeksi $f:P\to Q$ sehingga $x\preceq_P y$ jika dan hanya jika $f(x)\preceq_Q f(y)$. Dalam diagram Hasse, cukup cocokkan pasangan penutup beserta arah naiknya; kecocokan ini mempertahankan seluruh urutan yang diperoleh melalui jalur.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah simpul dan garis, lalu cocokkan struktur tingkat, simpul minimal dan maksimal, serta pasangan penutup. Setelah calon bijeksi dibuat, periksa setiap garis penutup; isomorfisme harus mempertahankan garis itu dan kebalikannya, bukan sekadar jumlah simpul.</p>
<h4>Contoh &amp; latihan</h4><p>Diagram pembagi $\{1,2,3,6\}$ menurut pembagian memiliki bentuk belah ketupat dengan garis $1$–$2$, $1$–$3$, $2$–$6$, dan $3$–$6$. Diagram $\mathcal{P}(\{a,b\})$ menurut inklusi memiliki bentuk yang sama; bijeksi $1\mapsto\varnothing$, $2\mapsto\{a\}$, $3\mapsto\{b\}$, dan $6\mapsto\{a,b\}$ mempertahankan semua garis penutup. Latihan: gambar salah satu diagram dengan simpul tengah kiri-kanan ditukar, lalu nyatakan bijeksi yang menunjukkan bahwa hasilnya isomorfis.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas isomorfisme poset berhingga yang ditampilkan melalui diagram Hasse dan tidak mengulas klasifikasi semua poset hingga isomorfisme.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah mengenali pasangan penutup dan jalur; pemahaman bijeksi serta pembuktian sifat pemetaan terkait dengan materi pembuktian pada Hammack (2018) dan Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Menyatakan dua diagram isomorfis hanya karena jumlah simpul dan garisnya sama, tanpa membuktikan bahwa pola hubungan penutupnya cocok.</p>
</details>
<details>
<summary><h3>E. Kesalahan menggambar garis pintas transitif atau meletakkan simpul lebih besar di bawah</h3></summary>
<p><strong>Brief:</strong> Diagram Hasse dapat menyesatkan jika garis yang bukan pasangan penutup tetap digambar atau jika arah tata letaknya bertentangan dengan urutan. Pemeriksaan sistematis terhadap jalur dan posisi simpul mencegah kesalahan tersebut.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan dan memperbaiki dua kesalahan representasi, yaitu garis pintas transitif dan penempatan simpul yang lebih besar di bawah simpul yang lebih kecil.</p>
<h4>Poin bahasan</h4><ul><li>Garis pintas transitif mengulang hubungan yang sudah dinyatakan oleh jalur dengan satu atau lebih simpul perantara.</li><li>Dalam konvensi diagram Hasse bab ini, jika $x\prec y$, simpul $y$ harus berada lebih tinggi daripada simpul $x$.</li><li>Periksa kembali setiap garis dan jalur setelah gambar selesai; label relasi seperti inklusi atau pembagian menentukan arah yang benar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Garis pintas transitif adalah garis yang menghubungkan $x$ dan $y$ padahal terdapat jalur naik dari $x$ ke $y$ melalui setidaknya satu simpul perantara. Untuk konvensi yang digunakan di sini, garis penutup $x$–$y$ selalu digambar dengan $x$ lebih rendah daripada $y$ apabila $x\prec y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap garis calon $x$–$y$, periksa apakah ada $z$ dengan $x\prec z\prec y$; jika ada, jangan gambar garis langsung itu. Untuk setiap pasangan berurutan, pastikan jalur naik mengikuti relasi yang didefinisikan dan tidak menyiratkan urutan yang salah.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam poset pembagi $\{1,2,4\}$, urutannya $1\mid2\mid4$; diagram yang benar memiliki garis $1$–$2$ dan $2$–$4$, bukan garis tambahan $1$–$4$. Jika angka $4$ diletakkan di bawah $2$, gambar melanggar konvensi karena $2\mid4$ mengharuskan $4$ lebih tinggi. Latihan: perbaiki diagram yang menggambar ketiga garis pada $\{1,2,4\}$ dan menempatkan $4$ di bawah $2$; sebutkan jumlah garis yang harus dihapus serta simpul yang harus dipindahkan ke atas.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas diagnosis gambar dengan konvensi simpul lebih besar menurut urutan berada lebih tinggi, bukan variasi konvensi visual yang mungkin dipilih buku lain.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah reduksi digraf dan pembacaan jalur; pemeriksaan konsistensi dengan definisi relasi sejalan dengan penekanan pada relasi dalam Rosen (2019) dan Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Menganggap semua garis penghubung yang membuat gambar tampak lengkap itu perlu, padahal garis penutup saja yang harus dipertahankan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Unsur minimal, maksimal, terkecil, dan terbesar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan unsur minimal dan maksimal dari unsur terkecil dan terbesar dalam suatu himpunan terurut parsial. Pembahasan mencakup cara mengenali unsur-unsur tersebut melalui relasi maupun diagram Hasse, termasuk contoh pada poset tak hingga. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Definisi unsur minimal dan maksimal dalam poset (S, ≼)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan unsur minimal dan maksimal sebagai konsep lokal: keduanya ditentukan dengan memeriksa unsur lain yang dapat dibandingkan dengannya dalam poset. Keduanya tidak mensyaratkan bahwa unsur tersebut berada di bawah atau di atas seluruh anggota himpunan.</p>
<h4>Tujuan</h4><p>Peserta dapat menentukan apakah suatu unsur merupakan minimal atau maksimal dalam poset dengan memeriksa hubungan urutnya terhadap setiap unsur lain.</p>
<h4>Poin bahasan</h4><ul><li>Poset terdiri atas himpunan dan relasi yang refleksif, antisimetris, serta transitif.</li><li>Unsur minimal tidak memiliki unsur berbeda yang mendahuluinya.</li><li>Unsur maksimal tidak memiliki unsur berbeda yang mengikutinya.</li><li>Dalam poset, beberapa unsur minimal atau maksimal dapat muncul sekaligus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam poset $(S,\preceq)$, unsur $m\in S$ disebut minimal jika tidak ada $x\in S$ dengan $x\ne m$ dan $x\preceq m$; unsur $M\in S$ disebut maksimal jika tidak ada $x\in S$ dengan $x\ne M$ dan $M\preceq x$. Definisi ini tidak menyatakan bahwa setiap unsur lain harus dapat dibandingkan dengan $m$ atau $M$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji minimalitas $m$, cari semua unsur berbeda yang berada di bawah $m$; jika tidak ada, $m$ minimal. Untuk menguji maksimalitas $M$, cari semua unsur berbeda yang berada di atas $M$; jika tidak ada, $M$ maksimal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $S=\{a,b,c\}$ dengan $a\prec c$ dan $b\prec c$, sedangkan $a$ dan $b$ tidak dapat dibandingkan, unsur minimalnya adalah $a,b$ dan unsur maksimalnya adalah $c$. Latihan: pada poset dengan relasi ketat $p\prec r$, $q\prec r$, dan $r\prec s$, tentukan semua unsur minimal dan maksimal; tuliskan satu kalimat alasan untuk masing-masing.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya membahas definisi dan pengujian unsur ekstrem lokal; sifat unsur terkecil dan terbesar dibahas pada subbab C.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman relasi refleksif, antisimetris, dan transitif; pembahasan poset dan diagram Hasse dapat dirujuk pada Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menganggap unsur minimal harus berada di bawah semua unsur lain.</p>
</details>
<details>
<summary><h3>B. Contoh banyak unsur minimal/maksimal pada pembagi {2, 3, 4, 6, 8, 12} oleh |</h3></summary>
<p><strong>Brief:</strong> Himpunan pembagi yang diberikan diurutkan dengan relasi “membagi”. Contoh ini menunjukkan bahwa satu poset dapat memiliki lebih dari satu unsur minimal maupun lebih dari satu unsur maksimal.</p>
<h4>Tujuan</h4><p>Peserta dapat menentukan seluruh unsur minimal dan maksimal pada poset pembagi yang terdiri atas enam bilangan tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Relasi $a\mid b$ berarti $b=ka$ untuk suatu bilangan bulat $k$.</li><li>Unsur minimal diperiksa dengan mencari pembagi lain yang termasuk dalam himpunan.</li><li>Unsur maksimal diperiksa dengan mencari kelipatan lain yang termasuk dalam himpunan.</li><li>Unsur yang tidak dapat dibandingkan dapat sama-sama minimal atau maksimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil $S=\{2,3,4,6,8,12\}$ dengan urutan $a\preceq b$ jika dan hanya jika $a\mid b$. Karena pembagian merupakan relasi refleksif, antisimetris, dan transitif pada bilangan bulat positif, $(S,\mid)$ adalah poset (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap $x\in S$, periksa apakah terdapat $y\in S\setminus\{x\}$ dengan $y\mid x$; jika tidak, $x$ minimal. Untuk maksimal, periksa apakah terdapat $y\in S\setminus\{x\}$ dengan $x\mid y$; jika tidak, $x$ maksimal.</p>
<h4>Contoh &amp; latihan</h4><p>Unsur minimal adalah $2$ dan $3$: tidak ada anggota himpunan lain yang membagi keduanya. Unsur maksimal adalah $8$ dan $12$: tidak ada anggota himpunan lain yang merupakan kelipatan keduanya. Sebagai pemeriksaan, $4$ bukan minimal karena $2\mid4$, dan bukan maksimal karena $4\mid8$ serta $4\mid12$; demikian pula $6$ bukan minimal karena $2\mid6$ dan bukan maksimal karena $6\mid12$. Latihan: tentukan semua pasangan berbeda yang dapat dibandingkan oleh $\mid$ dalam $S$, lalu verifikasi bahwa unsur minimal dan maksimalnya tetap seperti di atas.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada himpunan enam bilangan ini dan tidak membahas struktur seluruh pembagi suatu bilangan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan definisi pada subbab A; gagasan relasi dan poset juga dibahas oleh Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa $2$ adalah unsur terkecil hanya karena $2$ merupakan unsur minimal, sebab $2\nmid3$.</p>
</details>
<details>
<summary><h3>C. Definisi unsur terkecil (least/bottom) dan terbesar (greatest/top)</h3></summary>
<p><strong>Brief:</strong> Unsur terkecil dan terbesar memiliki hubungan urut yang menyeluruh terhadap semua anggota poset. Satu unsur terkecil atau terbesar, jika ada, dengan demikian lebih kuat daripada sekadar unsur minimal atau maksimal.</p>
<h4>Tujuan</h4><p>Peserta dapat menguji unsur terkecil dan terbesar dengan membandingkan kandidat terhadap setiap anggota poset.</p>
<h4>Poin bahasan</h4><ul><li>Unsur terkecil berada di bawah setiap unsur dalam poset.</li><li>Unsur terbesar berada di atas setiap unsur dalam poset.</li><li>Keberadaan unsur terkecil atau terbesar tidak dijamin oleh definisi poset.</li><li>Unsur terkecil selalu minimal, sedangkan unsur terbesar selalu maksimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Unsur $\ell\in S$ disebut terkecil jika $\ell\preceq x$ untuk setiap $x\in S$; unsur $g\in S$ disebut terbesar jika $x\preceq g$ untuk setiap $x\in S$. Notasi $\bot$ dan $\top$ kadang digunakan masing-masing untuk unsur terkecil dan terbesar apabila keduanya ada (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kandidat $\ell$ dengan memeriksa semua pernyataan $\ell\preceq x$ untuk $x\in S$; uji kandidat $g$ dengan memeriksa semua $x\preceq g$. Satu saja perbandingan yang gagal menggugurkan kandidat tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Pada himpunan $\{1,2,4,8\}$ dengan relasi membagi, $1$ adalah unsur terkecil karena $1$ membagi setiap anggota, dan $8$ adalah unsur terbesar karena setiap anggota membagi $8$. Latihan: untuk poset $S=\{2,3,4,6,8,12\}$ dengan relasi membagi, tentukan apakah unsur terkecil atau terbesar ada; dukung jawaban dengan satu pasangan yang tidak memenuhi syarat untuk masing-masing.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan definisi unsur terkecil dan terbesar; ketunggalan keduanya dibuktikan pada subbab D.</p>
<h4>Keterkaitan</h4><p>Definisi minimal dan maksimal pada subbab A menjadi prasyarat; pembedaan istilah ini sejalan dengan pembahasan poset oleh Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Unsur terbesar tidak berarti bilangan dengan nilai numerik terbesar, melainkan unsur yang berada di atas semua unsur menurut relasi poset.</p>
</details>
<details>
<summary><h3>D. Pembuktian ketunggalan unsur terkecil dan terbesar bila keduanya ada</h3></summary>
<p><strong>Brief:</strong> Sifat antisimetris pada poset menjamin bahwa unsur terkecil tidak mungkin ada lebih dari satu, dan hal yang sama berlaku bagi unsur terbesar. Pembuktian menggunakan definisi universal kedua unsur tersebut.</p>
<h4>Tujuan</h4><p>Peserta dapat membuktikan bahwa unsur terkecil dan unsur terbesar, jika ada, masing-masing tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Andaikan ada dua unsur terkecil, $\ell_1$ dan $\ell_2$.</li><li>Sifat terkecil memberi dua arah perbandingan antara keduanya.</li><li>Antisimetri mengubah dua perbandingan tersebut menjadi kesamaan.</li><li>Argumen yang sama berlaku bagi dua unsur terbesar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $\preceq$ antisimetris jika $x\preceq y$ dan $y\preceq x$ mengakibatkan $x=y$. Dalam poset, sifat inilah yang digunakan untuk membuktikan ketunggalan unsur terkecil maupun terbesar (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika $\ell_1,\ell_2$ keduanya terkecil, maka $\ell_1\preceq\ell_2$ dan $\ell_2\preceq\ell_1$, sehingga $\ell_1=\ell_2$. Jika $g_1,g_2$ keduanya terbesar, maka $g_1\preceq g_2$ dan $g_2\preceq g_1$, sehingga $g_1=g_2$.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $\{1,2,4,8\}$ dengan relasi membagi, jika $u$ dan $v$ sama-sama unsur terkecil, maka $u\mid v$ dan $v\mid u$; karena keduanya bilangan bulat positif, $u=v$. Latihan: tulis pembuktian ketunggalan unsur terbesar pada poset yang sama dengan menggunakan antisimetri relasi membagi.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini berlaku untuk relasi parsial yang antisimetris dan tidak menyatakan bahwa unsur terkecil atau terbesar pasti ada.</p>
<h4>Keterkaitan</h4><p>Gunakan definisi pada subbab C dan sifat relasi poset; teknik pembuktian langsung dapat diperdalam melalui Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan ketunggalan unsur minimal dari argumen ini, karena dua unsur minimal berbeda dapat tidak saling dapat dibandingkan.</p>
</details>
<details>
<summary><h3>E. Latihan membaca elemen ekstrem langsung dari diagram Hasse</h3></summary>
<p><strong>Brief:</strong> Diagram Hasse menyederhanakan tampilan relasi dengan menghilangkan loop, panah, serta hubungan yang mengikuti transitivitas. Posisi rendah atau tinggi dapat membantu menemukan unsur ekstrem, tetapi hanya setelah urutan diagram dipahami dengan benar.</p>
<h4>Tujuan</h4><p>Peserta dapat membaca seluruh unsur minimal dan maksimal dari diagram Hasse sederhana serta menentukan apakah diagram itu memiliki unsur terkecil atau terbesar.</p>
<h4>Poin bahasan</h4><ul><li>Garis pada diagram Hasse merepresentasikan hubungan penutup.</li><li>Unsur yang tidak memiliki garis menuju unsur lebih rendah adalah minimal.</li><li>Unsur yang tidak memiliki garis menuju unsur lebih tinggi adalah maksimal.</li><li>Unsur terkecil dan terbesar harus terhubung melalui urutan ke semua unsur yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam diagram Hasse, unsur $x$ digambar di bawah $y$ jika $x\prec y$; garis hanya digambar jika tidak ada unsur perantara $z$ dengan $x\prec z\prec y$. Membaca posisi ekstrem harus mempertimbangkan seluruh komponen dan cabang diagram (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Mulailah dari tingkat paling bawah dan paling atas diagram: simpul bawah tanpa simpul lebih rendah adalah minimal, sedangkan simpul atas tanpa simpul lebih tinggi adalah maksimal. Setelah itu, periksa apakah satu simpul bawah mendahului semua simpul lain atau satu simpul atas mengikuti semua simpul lain.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk diagram dengan simpul $a,b,c,d,e$ dan garis penutup $a-c$, $b-c$, $c-d$, serta $c-e$ (simpul ditulis dari bawah ke atas), unsur minimalnya adalah $a,b$ dan unsur maksimalnya $d,e$; tidak ada unsur terkecil atau terbesar. Latihan: gambar diagram dari garis penutup $p-r$, $q-r$, dan $r-s$; tentukan minimal, maksimal, terkecil, dan terbesar serta berikan alasan singkat.</p>
<h4>Batas Cakupan</h4><p>Latihan hanya menggunakan diagram Hasse berhingga dan tidak membahas algoritma menggambar diagram bagi poset umum.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi minimal, maksimal, terkecil, dan terbesar pada subbab A serta C; representasi relasi dapat dirujuk pada Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap simpul yang tampak paling rendah sebagai unsur terkecil jika ada simpul bawah lain yang tidak berada di atasnya.</p>
</details>
<details>
<summary><h3>F. Perbedaan kasus minimal unik tetapi tidak menjadi unsur terkecil (domain tak hingga)</h3></summary>
<p><strong>Brief:</strong> Pada poset berhingga yang tidak kosong, adanya tepat satu unsur minimal mengakibatkan unsur itu menjadi terkecil. Kesimpulan tersebut tidak berlaku umum pada poset tak hingga karena dapat ada bagian yang tidak mempunyai unsur minimal.</p>
<h4>Tujuan</h4><p>Peserta dapat menjelaskan dengan sebuah poset tak hingga mengapa unsur minimal yang unik belum tentu menjadi unsur terkecil.</p>
<h4>Poin bahasan</h4><ul><li>Unsur minimal hanya menolak adanya unsur lebih kecil yang berbeda.</li><li>Unsur terkecil harus berada di bawah seluruh anggota poset.</li><li>Poset tak hingga dapat memiliki rantai menurun tanpa ujung dan tanpa unsur minimal.</li><li>Keunikan unsur minimal saja tidak menjamin perbandingan dengan semua unsur lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil $S=\{a\}\cup\mathbb Z$ dengan urutan biasa pada $\mathbb Z$, serta tetapkan $a$ hanya sebanding dengan dirinya sendiri. Unsur $a$ minimal, sedangkan $\mathbb Z$ tidak memiliki unsur minimal karena untuk setiap $n\in\mathbb Z$ terdapat $n-1<n$; akibatnya $a$ adalah satu-satunya unsur minimal, tetapi bukan unsur terkecil (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa unsur $a$: tidak ada $x\ne a$ dengan $x\preceq a$, sehingga $a$ minimal. Namun, untuk setiap $n\in\mathbb Z$, $a$ tidak sebanding dengan $n$, sehingga syarat $a\preceq x$ untuk semua $x\in S$ gagal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada konstruksi tersebut, unsur minimalnya tepat $\{a\}$, tetapi tidak ada unsur terkecil; misalnya $a\not\preceq 0$. Latihan: verifikasi bahwa relasi yang ditetapkan refleksif, antisimetris, dan transitif, kemudian jelaskan mengapa tidak ada bilangan bulat yang minimal. Gunakan setidaknya dua kalimat penalaran.</p>
<h4>Batas Cakupan</h4><p>Contoh ini menegaskan kegagalan implikasi pada poset tak hingga dan tidak membahas pembuktian teorema poset berhingga secara lengkap.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai definisi subbab A dan C serta memperluas perbedaan yang telah diperkenalkan pada subbab B; pembuktian formal dapat diperkaya dengan Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menerapkan sifat poset berhingga—bahwa unsur minimal unik menjadi terkecil—tanpa memastikan himpunannya berhingga.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Batas atas, batas bawah, supremum, dan infimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas suatu subhimpunan dalam poset, membedakan batas dari supremum dan infimum, serta menerapkannya pada keterbagian dan inklusi himpunan. Pembahasan berakhir dengan pengenalan kisi; prasyaratnya adalah pemahaman tentang relasi urutan parsial dan sifat refleksif, antisimetris, serta transitif. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>, <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>, <a href="https://philomatica.org/wp-content/uploads/2013/01/Bloch20001.pdf">Bloch (2011)</a>, dan <a href="https://web.stanford.edu/class/archive/cs/cs103/cs103.1126/handouts/060%20Relations.pdf">Stanford CS103 (2012)</a>.</p>
<details>
<summary><h3>A. Definisi batas atas dan batas bawah bagi subhimpunan A ⊆ S</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan batas atas dan batas bawah relatif terhadap suatu poset. Batas harus ditentukan dengan memperhatikan relasi urutan yang sedang digunakan, bukan hanya urutan bilangan yang biasa.</p>
<h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat menentukan apakah suatu unsur merupakan batas atas atau batas bawah bagi subhimpunan hingga dalam poset yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Poset $(S,\preceq)$ terdiri atas himpunan $S$ dan relasi urutan parsial $\preceq$.</li><li>Batas atas dan batas bawah merupakan unsur di $S$ yang dibandingkan dengan setiap unsur dalam $A$.</li><li>Batas suatu subhimpunan dapat tidak ada, dapat berupa satu unsur, atau dapat terdiri atas beberapa unsur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $A\subseteq S$, unsur $u\in S$ disebut batas atas $A$ jika $a\preceq u$ untuk setiap $a\in A$. Unsur $l\in S$ disebut batas bawah $A$ jika $l\preceq a$ untuk setiap $a\in A$; definisi ini bergantung pada urutan $\preceq$ di dalam poset.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji calon batas $x$, bandingkan $x$ dengan setiap anggota $A$: batas atas menuntut $a\preceq x$ bagi semua $a$, sedangkan batas bawah menuntut $x\preceq a$ bagi semua $a$. Periksa pula bahwa calon tersebut berada di $S$, bukan sekadar di himpunan yang lebih besar.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam poset bilangan bulat dengan urutan biasa, ambil $S=\mathbb{Z}$ dan $A=\{2,5\}$. Batas atasnya adalah semua bilangan bulat $u\geq 5$, misalnya $5$ dan $8$; batas bawahnya adalah semua $l\leq 2$, misalnya $2$ dan $0$. Latihan: untuk $A=\{-3,1,4\}$ di $(\mathbb{Z},\leq)$, tuliskan himpunan semua batas atas dan semua batas bawah.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas supremum atau infimum; keberadaan dan sifat unsur ekstrem tersebut dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4><p>Konsep urutan parsial dan relasi yang mendasarinya menjadi prasyarat, sedangkan perumusan batas mengikuti pembahasan relasi pada Rosen (2019) dan Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi adalah menganggap setiap batas atas harus menjadi anggota $A$, padahal batas atas hanya harus berada di $S$ dan berada di atas seluruh anggota $A$.</p>
</details>
<details>
<summary><h3>B. Batas atas terkecil (LUB / supremum) dan batas bawah terbesar (GLB / infimum)</h3></summary>
<p><strong>Brief:</strong> Di antara semua batas atas dapat ada batas yang paling kecil menurut urutan poset; di antara semua batas bawah dapat ada batas yang paling besar. Keduanya merupakan pengertian relatif terhadap urutan, bukan berarti nilai numeriknya selalu terkecil atau terbesar dalam urutan biasa.</p>
<h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat membedakan batas atas dari supremum dan batas bawah dari infimum serta menentukan keduanya apabila ada.</p>
<h4>Poin bahasan</h4><ul><li>Supremum adalah batas atas yang berada di bawah setiap batas atas lainnya.</li><li>Infimum adalah batas bawah yang berada di atas setiap batas bawah lainnya.</li><li>Supremum atau infimum, jika ada, bersifat tunggal dalam poset, tetapi tidak harus menjadi anggota $A$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Unsur $s\in S$ adalah supremum $A$ jika $s$ merupakan batas atas $A$ dan $s\preceq u$ untuk setiap batas atas $u$ dari $A$; ditulis $\sup A$ atau $\operatorname{lub}(A)$. Unsur $i\in S$ adalah infimum $A$ jika $i$ merupakan batas bawah $A$ dan $l\preceq i$ untuk setiap batas bawah $l$ dari $A$; ditulis $\inf A$ atau $\operatorname{glb}(A)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan terlebih dahulu seluruh calon batas atas atau batas bawah, lalu pilih unsur yang memenuhi syarat minimal atau maksimal menurut $\preceq$. Untuk membuktikan supremum, tunjukkan bahwa ia batas atas dan berada di bawah setiap batas atas; untuk infimum, tunjukkan bahwa ia batas bawah dan berada di atas setiap batas bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam $(\mathbb{Z},\leq)$, untuk $A=\{2,5\}$, batas atas adalah bilangan bulat yang sekurang-kurangnya $5$, sehingga $\sup A=5$; batas bawah adalah bilangan bulat yang paling besar $2$, sehingga $\inf A=2$. Kedua nilai ini kebetulan anggota $A$. Latihan: tentukan supremum dan infimum $\{n\in\mathbb{Z}: n<4\}$ dalam poset $(\mathbb{Z},\leq)$, atau jelaskan jika salah satunya tidak ada.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengasumsikan bahwa setiap subhimpunan memiliki supremum atau infimum; sifat tersebut bergantung pada poset yang dipilih.</p>
<h4>Keterkaitan</h4><p>Pemahaman tentang batas pada Subbab A menjadi prasyarat, dan perbedaan antara unsur minimal serta unsur terkecil dapat ditelaah lebih lanjut melalui teori urutan dalam Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik adalah menyebut sembarang batas atas sebagai supremum tanpa membuktikan bahwa batas atas itu berada di bawah semua batas atas lainnya.</p>
</details>
<details>
<summary><h3>C. Contoh perhitungan LUB dan GLB pada poset keterbagian (FPB dan KPK)</h3></summary>
<p><strong>Brief:</strong> Poset keterbagian memperlihatkan bahwa arah urutan dapat berbeda dari intuisi urutan bilangan biasa. Pada bilangan bulat positif, gabungan kelipatan dan persekutuan faktor diterjemahkan menjadi KPK dan FPB.</p>
<h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat menghitung LUB dan GLB dua bilangan positif pada poset keterbagian serta membuktikan hasilnya dari definisi.</p>
<h4>Poin bahasan</h4><ul><li>Ambil $S=\mathbb{Z}_{>0}$ dengan $a\preceq b$ jika dan hanya jika $a\mid b$.</li><li>Batas atas dua unsur adalah kelipatan bersama, sementara batas bawahnya adalah pembagi bersama.</li><li>Dalam urutan keterbagian, KPK merupakan batas atas terkecil dan FPB merupakan batas bawah terbesar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $a,b\in\mathbb{Z}_{>0}$, hubungan $a\preceq b$ berarti $a$ membagi $b$, bukan berarti $a\leq b$ dalam urutan bilangan biasa. Dengan urutan ini, $\operatorname{lub}\{a,b\}=\operatorname{KPK}(a,b)$ dan $\operatorname{glb}\{a,b\}=\operatorname{FPB}(a,b)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan kedua bilangan ke dalam faktor prima. FPB diperoleh dengan mengambil setiap faktor prima dengan pangkat terkecil yang muncul pada keduanya, sedangkan KPK memakai setiap faktor prima dengan pangkat terbesar; faktor yang tidak muncul pada satu bilangan dianggap berpangkat nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $12=2^2\cdot3$ dan $18=2\cdot3^2$, FPB adalah $2^1\cdot3^1=6$ dan KPK adalah $2^2\cdot3^2=36$. Memang, $6\mid12$ dan $6\mid18$, dan setiap pembagi bersama membagi $6$; selain itu $12\mid36$ dan $18\mid36$, dan setiap kelipatan bersama dari $12$ dan $18$ merupakan kelipatan $36$. Jadi GLB dalam poset tersebut adalah $6$, sedangkan LUB-nya $36$. Latihan: hitung GLB dan LUB bagi $20$ dan $30$, lalu verifikasi hubungan keterbagiannya.</p>
<h4>Batas Cakupan</h4><p>Hasil ini berlaku untuk pasangan bilangan bulat positif pada poset keterbagian; pembahasan tidak mencakup keterbagian pada bilangan bulat negatif atau nol.</p>
<h4>Keterkaitan</h4><p>Definisi supremum dan infimum dari Subbab B diterapkan langsung di sini, sedangkan keterbagian sebagai relasi dapat ditinjau bersama pembahasan relasi pada Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang umum ialah menukar hasil: dalam poset keterbagian, KPK adalah LUB dan FPB adalah GLB, meskipun KPK biasanya lebih besar daripada FPB dalam urutan bilangan biasa.</p>
</details>
<details>
<summary><h3>D. Contoh LUB dan GLB pada poset inklusi himpunan (gabungan dan irisan)</h3></summary>
<p><strong>Brief:</strong> Poset semua subhimpunan suatu himpunan semesta menggunakan inklusi sebagai urutan. Dalam poset ini, operasi gabungan dan irisan memberikan LUB dan GLB bagi pasangan himpunan.</p>
<h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat menentukan LUB dan GLB pasangan himpunan pada poset inklusi dan mendukung jawabannya dengan definisi.</p>
<h4>Poin bahasan</h4><ul><li>Untuk semesta $X$, poset yang digunakan adalah $(\mathcal{P}(X),\subseteq)$.</li><li>Gabungan memuat seluruh unsur dari kedua himpunan dan menjadi batas atas terkecil.</li><li>Irisan memuat unsur yang sama pada kedua himpunan dan menjadi batas bawah terbesar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada $(\mathcal{P}(X),\subseteq)$, batas atas bagi $A,B\subseteq X$ adalah himpunan $U\subseteq X$ dengan $A\subseteq U$ dan $B\subseteq U$. Batas bawah adalah $L\subseteq X$ dengan $L\subseteq A$ dan $L\subseteq B$; berlaku $\operatorname{lub}\{A,B\}=A\cup B$ dan $\operatorname{glb}\{A,B\}=A\cap B$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $A\cup B$ dengan mengambil unsur yang berada di setidaknya satu himpunan, lalu periksa bahwa kedua himpunan tercakup di dalamnya dan bahwa $A\cup B\subseteq U$ untuk setiap batas atas $U$. Hitung $A\cap B$ dengan mengambil unsur yang berada di keduanya, lalu periksa bahwa setiap batas bawah $L$ memenuhi $L\subseteq A\cap B$.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan $X=\{1,2,3,4,5\}$, $A=\{1,2,4\}$, dan $B=\{2,3,4\}$. Maka $A\cup B=\{1,2,3,4\}$ adalah LUB karena setiap himpunan yang memuat $A$ dan $B$ juga memuat gabungannya; $A\cap B=\{2,4\}$ adalah GLB karena setiap himpunan yang termuat dalam keduanya juga termuat dalam irisannya. Latihan: untuk $C=\{a,c\}$ dan $D=\{b,c,d\}$ dalam semesta $\{a,b,c,d\}$, tentukan LUB serta GLB dan nyatakan urutan yang digunakan.</p>
<h4>Batas Cakupan</h4><p>Rumus ini dinyatakan pada poset seluruh subhimpunan $\mathcal{P}(X)$; pada keluarga bagian yang tidak tertutup terhadap gabungan atau irisan, hasilnya belum tentu berada dalam poset tersebut.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi batas, LUB, dan GLB pada Subbab A–B, sedangkan sifat inklusi sebagai relasi urutan parsial berkaitan dengan Rosen (2019) dan Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari adalah memakai irisan sebagai LUB atau gabungan sebagai GLB, padahal urutan yang sedang dipakai adalah inklusi.</p>
</details>
<details>
<summary><h3>E. Pengenalan singkat konsep kisi (lattice) ketika setiap pasangan punya LUB dan GLB</h3></summary>
<p><strong>Brief:</strong> Kisi adalah poset yang memiliki LUB dan GLB untuk setiap pasangan unsurnya. Konsep ini merangkum pola yang terlihat pada poset keterbagian bilangan positif dan poset semua subhimpunan.</p>
<h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat mengenali poset yang merupakan kisi berdasarkan keberadaan LUB dan GLB untuk setiap pasangan unsur.</p>
<h4>Poin bahasan</h4><ul><li>Persyaratan kisi diterapkan pada setiap pasangan unsur dalam poset.</li><li>LUB dan GLB pasangan kadang ditulis sebagai operasi gabung dan temu, atau dengan simbol $\vee$ dan $\wedge$.</li><li>Keberadaan operasi untuk setiap pasangan tidak dengan sendirinya menjamin keberadaan supremum dan infimum bagi setiap subhimpunan tak hingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Poset $(S,\preceq)$ disebut kisi jika untuk setiap $x,y\in S$, pasangan $\{x,y\}$ mempunyai LUB dan GLB di $S$. Secara konvensional, LUB ditulis $x\vee y$ dan GLB ditulis $x\wedge y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah suatu poset merupakan kisi, ambil pasangan unsur sembarang dan tentukan apakah ada batas atas terkecil serta batas bawah terbesar di dalam poset. Uji ini harus berlaku untuk semua pasangan; kegagalan pada satu pasangan saja cukup untuk menunjukkan bahwa poset bukan kisi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $\mathcal{P}(\{1,2\})$ dengan inklusi, setiap pasangan $A,B$ memiliki $A\vee B=A\cup B$ dan $A\wedge B=A\cap B$, sehingga poset tersebut adalah kisi. Pada bilangan bulat positif dengan keterbagian, setiap pasangan memiliki LUB berupa KPK dan GLB berupa FPB, sehingga poset itu juga merupakan kisi. Latihan: tentukan apakah poset $\{1,2,3,6\}$ dengan relasi keterbagian merupakan kisi dengan memeriksa pasangan $2,3$ dan menjelaskan apakah pemeriksaan itu saja cukup untuk menyimpulkan kisi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya memperkenalkan kisi sebagai poset dengan LUB dan GLB bagi setiap pasangan, tanpa membahas kisi lengkap, hukum distributif, atau representasi kisi.</p>
<h4>Keterkaitan</h4><p>Konsep ini menggabungkan LUB dan GLB dari Subbab B serta contoh pada Subbab C–D; pengembangan teori urutan dan kisi dapat dilanjutkan dengan Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik adalah menyimpulkan bahwa poset merupakan kisi setelah memeriksa satu pasangan saja, padahal syaratnya harus dipenuhi oleh setiap pasangan unsur.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Urutan total, urutan leksikografis, dan urutan parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan urutan total dari urutan parsial, lalu memperkenalkan urutan leksikografis dan pengurutan topologis sebagai cara menyusun elemen dengan aturan yang terdefinisi. Pembahasan berfokus pada relasi dan poset berhingga; bukti teorema lanjutan serta analisis algoritme terperinci berada di luar cakupan. <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Syarat keterbandingan semua pasangan elemen pada urutan total (chain)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan bahwa urutan total merupakan urutan parsial yang membandingkan setiap pasangan elemen. Istilah <em>chain</em> juga digunakan untuk himpunan bagian poset yang setiap dua elemennya saling dapat dibandingkan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menguji apakah relasi urutan parsial pada himpunan tertentu membuat setiap pasangan elemen dapat dibandingkan.</p>
<h4>Poin bahasan</h4><ul><li>Urutan parsial harus refleksif, antisimetris, dan transitif.</li><li>Urutan total memenuhi ketiga sifat tersebut serta syarat keterbandingan: untuk setiap $x,y$ dalam himpunan, berlaku $x\leq y$ atau $y\leq x$.</li><li>Dalam poset yang lebih besar, suatu chain dapat berupa himpunan bagian; elemen di luar chain itu tidak harus dapat dibandingkan dengan semua elemennya.</li><li>Kesamaan elemen tidak menimbulkan konflik: jika $x=y$, kedua arah perbandingan berlaku menurut refleksivitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $\leq$ pada $P$ disebut urutan total jika merupakan urutan parsial dan setiap $x,y\in P$ memenuhi $x\leq y$ atau $y\leq x$. Subhimpunan $C\subseteq P$ disebut chain apabila kondisi keterbandingan itu berlaku bagi setiap pasangan dalam $C$; formulasi ini sejalan dengan pembahasan relasi dan urutan pada Rosen (2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa urutan total, verifikasi refleksivitas, antisimetrinya, dan transitivitasnya, lalu uji keterbandingan untuk pasangan berbeda. Jika satu pasangan tidak dapat dibandingkan, relasi tersebut bukan urutan total pada himpunan itu, meskipun masih dapat menjadi urutan parsial.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $P=\{1,2,3\}$ dengan urutan biasa $\leq$, setiap pasangan dapat dibandingkan; misalnya $2\leq3$ dan $1\leq3$, sehingga relasi ini merupakan urutan total. Sebagai latihan terukur, pada $\{a,b,c\}$ dengan relasi hanya berisi $(a,a),(b,b),(c,c),(a,c),(c,a)$, tentukan apakah relasi itu urutan parsial dan apakah merupakan urutan total; berikan satu pasangan saksi jika gagal.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rantai maksimal, rantai terpanjang, atau teorema ekstensi urutan; perbandingan lanjutan dapat ditempatkan pada bab tentang poset dan sifat keterurutan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi relasi refleksif, antisimetris, dan transitif; konsep ini menjadi dasar pembacaan diagram Hasse dan pengurutan topologis (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Keterbandingan tidak berarti setiap dua elemen harus berbeda, dan keberadaan satu chain dalam poset tidak menjadikan seluruh poset itu berurutan total.</p>
</details>
<details>
<summary><h3>B. Contoh garis bilangan (ℝ, ≤) dan pembagi pangkat prima (D_81, |)</h3></summary>
<p><strong>Brief:</strong> Dua contoh ini memperlihatkan urutan total pada garis bilangan real dan pada pembagi positif suatu pangkat prima. Contoh pembagi tersebut merupakan urutan total karena semua elemennya tersusun sebagai pangkat dari prima yang sama.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi sifat urutan total pada $\mathbb{R}$ dan menentukan seluruh pasangan pembagi $81$ yang terbandingkan oleh relasi membagi.</p>
<h4>Poin bahasan</h4><ul><li>Pada $\mathbb{R}$, urutan biasa membandingkan setiap dua bilangan real.</li><li>$D_{81}$ menyatakan himpunan pembagi positif $81$, sedangkan simbol $a\mid b$ berarti terdapat bilangan bulat $k$ sehingga $b=ak$.</li><li>Karena $81=3^4$, pembagi positifnya tepat berupa pangkat $3$ dari eksponen $0$ sampai $4$.</li><li>Dalam relasi membagi, arah perbandingan berbeda dari urutan numerik yang kadang digunakan: $3\mid9$, bukan $9\mid3$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada $\mathbb{R}$, $x\leq y$ berarti $y-x\geq0$. Pada $D_{81}=\{d\in\mathbb{Z}_{>0}:d\mid81\}$, relasi $a\preceq b$ didefinisikan oleh $a\mid b$; sifat-sifat relasi membagi sebagai urutan dibahas dalam konteks relasi dan divisibilitas oleh Hammack (2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan $81=3^4$, lalu tuliskan $D_{81}=\{3^0,3^1,3^2,3^3,3^4\}=\{1,3,9,27,81\}$. Untuk $0\leq i,j\leq4$, berlaku $3^i\mid3^j$ tepat ketika $i\leq j$, sehingga urutan membagi pada himpunan ini membentuk rantai.</p>
<h4>Contoh &amp; latihan</h4><p>Karena $27=3^3$ dan $81=3^4$, berlaku $27\mid81$ dengan hasil bagi $3$; sebaliknya $81\nmid27$. Pada garis bilangan, $-2\leq\frac12$ sebab $\frac12-(-2)=\frac52\geq0$. Sebagai latihan terukur, tuliskan semua pembagi positif $81$, lalu tentukan apakah $9$ dan $27$ dapat dibandingkan oleh relasi membagi dan berikan hasil baginya.</p>
<h4>Batas Cakupan</h4><p>Contoh $D_{81}$ tidak mewakili semua himpunan pembagi: pembagi suatu bilangan dengan beberapa faktor prima berbeda dapat membentuk poset bercabang, yang dibahas melalui diagram Hasse.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah relasi membagi pada bilangan bulat dan sifat urutan parsial; contoh ini menghubungkan definisi urutan total dengan pembacaan divisibilitas (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa himpunan pembagi setiap bilangan selalu merupakan chain; kesimpulan itu berlaku di sini karena semua pembagi $81$ adalah pangkat prima $3$.</p>
</details>
<details>
<summary><h3>C. Konstruksi urutan leksikografis (kamus) pada pasangan dan string</h3></summary>
<p><strong>Brief:</strong> Urutan leksikografis membandingkan objek berurutan dengan meninjau komponen pertama yang berbeda. Aturan ini memperluas kebiasaan mengurutkan kata dalam kamus dan dapat diterapkan pada pasangan maupun string.</p>
<h4>Tujuan</h4><p>Pembaca dapat membandingkan dua pasangan terurut dan dua string menggunakan urutan leksikografis serta menyatakan hasil perbandingannya dengan tepat.</p>
<h4>Poin bahasan</h4><ul><li>Pada pasangan, bandingkan komponen pertama; hanya jika sama, lanjutkan ke komponen kedua.</li><li>Untuk pasangan dari himpunan berurutan, gunakan urutan komponen yang telah ditetapkan sebagai prasyarat perbandingan.</li><li>Pada string, bandingkan karakter pertama yang berbeda berdasarkan urutan alfabet yang dipilih.</li><li>Jika satu string merupakan awalan tepat string lainnya, konvensi kamus standar menempatkan string yang lebih pendek lebih dahulu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk pasangan real, definisikan $(a,b)<_{\mathrm{lex}}(c,d)$ jika $a<c$, atau jika $a=c$ dan $b<d$. Untuk string atas alfabet terurut, urutan leksikografis ditentukan oleh karakter pertama yang berbeda; apabila tidak ada, awalan yang lebih pendek mendahului string yang lebih panjang (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan komponen dari kiri ke kanan dan berhenti pada komponen pertama yang berbeda; gunakan urutan dasar pada komponen itu untuk menentukan hasil. Untuk string, jika seluruh karakter yang sama telah diperiksa sampai akhir string yang lebih pendek, tetapkan string pendek sebagai yang lebih dahulu menurut konvensi awalan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan urutan biasa pada bilangan bulat, $(2,9)<_{\mathrm{lex}}(3,0)$ karena $2<3$, tanpa perlu membandingkan $9$ dan $0$; selain itu, $(4,1)<_{\mathrm{lex}}(4,6)$ karena komponen pertama sama dan $1<6$. Pada alfabet biasa, “ana” mendahului “anan” karena merupakan awalan tepat. Sebagai latihan terukur, urutkan secara leksikografis pasangan $(1,5),(1,2),(0,9)$ dan string “batu”, “bata”, “aba”.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengurutan berdasarkan beberapa kunci dengan prioritas yang berubah-ubah atau analisis kompleksitas algoritme pengurutan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah urutan pada komponen atau alfabet; urutan leksikografis memberi contoh konkret cara membentuk urutan baru dari urutan yang telah dikenal (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan membandingkan jumlah komponen atau menukar urutan prioritas: pada pasangan leksikografis, komponen pertama yang berbeda menentukan hasil.</p>
</details>
<details>
<summary><h3>D. Perbandingan visual diagram Hasse: rantai lurus vs bercabang</h3></summary>
<p><strong>Brief:</strong> Diagram Hasse menyajikan informasi urutan parsial dengan menampilkan hubungan penutup, bukan setiap pasangan yang dapat dibandingkan. Bentuk rantai lurus berbeda secara visual dan struktural dari poset bercabang yang memiliki pasangan tak terbandingkan.</p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan diagram Hasse sebuah chain dari diagram poset bercabang dan mengenali pasangan elemen yang tidak dapat dibandingkan.</p>
<h4>Poin bahasan</h4><ul><li>Elemen yang lebih kecil diletakkan lebih rendah, dan elemen yang lebih besar diletakkan lebih tinggi.</li><li>Garis menghubungkan pasangan penutup: $x<y$ tanpa elemen $z$ yang memenuhi $x<z<y$.</li><li>Loop refleksif dan sisi yang tersirat oleh transitivitas tidak digambar.</li><li>Diagram satu garis lurus menunjukkan chain; percabangan dapat menandakan elemen berbeda yang tidak memiliki hubungan urutan langsung maupun melalui lintasan naik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam poset $(P,\preceq)$, $y$ menutupi $x$ jika $x\prec y$ dan tidak ada $z\in P$ dengan $x\prec z\prec y$. Diagram Hasse menggambar sisi untuk pasangan penutup dan menghilangkan arah panah karena arah urutan dibaca dari bawah ke atas (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membangun diagram, tentukan semua pasangan penutup, letakkan elemen minimal di bawah, lalu tarik sisi ke elemen yang menutupnya. Pada $D_{81}$, diagramnya ialah $1$ di bawah $3$, lalu $9$, $27$, dan $81$ berturut-turut; untuk pembagi $12$, sisi penutupnya ialah $1$–$2$, $1$–$3$, $2$–$4$, $2$–$6$, $3$–$6$, dan $4$–$12$, $6$–$12$.</p>
<h4>Contoh &amp; latihan</h4><p>$D_{81}$ di bawah relasi membagi membentuk satu rantai: setiap pembagi terletak pada urutan $1\prec3\prec9\prec27\prec81$. Sebaliknya, pada pembagi positif $12$, elemen $2$ dan $3$ tidak dapat dibandingkan karena $2\nmid3$ dan $3\nmid2$, sehingga diagram bercabang. Sebagai latihan terukur, gambarkan diagram Hasse pembagi positif $6$ di bawah relasi membagi dan sebutkan satu pasangan yang tidak dapat dibandingkan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pembacaan pada relasi penutup dan keterbandingan; tidak membahas dimensi poset atau metode menggambar diagram secara optimal.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi urutan parsial dan relasi membagi; diagram Hasse membantu menguji chain serta memahami relasi yang digunakan dalam pengurutan topologis (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menggambar sisi langsung antara setiap pasangan terbandingkan, sebab sisi transitif yang demikian akan menyamarkan struktur penutup.</p>
</details>
<details>
<summary><h3>E. Konsep singkat pengurutan topologis (topological sorting) untuk melinierkan poset berhingga</h3></summary>
<p><strong>Brief:</strong> Pengurutan topologis menyusun elemen poset berhingga dalam satu daftar yang menghormati semua kendala urutan. Hasilnya merupakan urutan total yang memperluas urutan parsial, bukan klaim bahwa seluruh pasangan dalam poset semula dapat dibandingkan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan syarat urutan topologis dan menghasilkan satu susunan yang sah untuk poset berhingga sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Jika $x\prec y$ pada poset, setiap urutan topologis harus menempatkan $x$ sebelum $y$.</li><li>Poset berhingga dapat direpresentasikan sebagai graf berarah tanpa siklus dengan sisi dari elemen lebih kecil menuju elemen yang menutupnya.</li><li>Prosedur sumber-simpul memilih elemen yang tidak memiliki prasyarat tersisa, menambahkannya ke daftar, lalu menghapusnya beserta sisi keluarnya.</li><li>Jika beberapa elemen tersedia sekaligus, pilihan berbeda dapat menghasilkan beberapa urutan topologis yang sah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan topologis poset berhingga $P$ ialah daftar linear semua elemen $P$ sehingga $x\prec y$ mengharuskan $x$ muncul sebelum $y$. Secara graf, relasi penutup diarahkan dari elemen bawah ke elemen atas; keterkaitan relasi, graf berarah, dan urutan dapat digunakan untuk menafsirkan prosedur ini (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada graf berarah tanpa siklus, pilih simpul berderajat masuk nol, keluarkan ke daftar, dan hapus simpul beserta sisi keluarnya; ulangi sampai semua simpul tercantum. Untuk relasi penutup poset, setiap elemen minimal yang masih tersisa memenuhi syarat pemilihan, dan urutan keluaran menghormati setiap relasi yang diwajibkan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan poset memiliki $a\prec c$ dan $b\prec c$, sedangkan $a$ dan $b$ tidak dapat dibandingkan. Urutan $a,b,c$ sah karena kedua prasyarat $c$ muncul lebih dahulu, dan $b,a,c$ juga sah. Sebagai latihan terukur, untuk relasi penutup $p\prec r$, $q\prec r$, dan $r\prec s$, tuliskan dua urutan topologis berbeda atau jelaskan jika hanya satu yang mungkin; setiap hubungan yang diberikan harus tetap dihormati.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas bukti formal keberadaan urutan topologis, implementasi terperinci, atau analisis kompleksitas; fokusnya ialah pengertian dan prosedur pada poset berhingga.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah urutan parsial, elemen minimal, dan diagram Hasse; topological sorting menerapkan kendala poset pada penjadwalan tugas atau pengurutan dependensi (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap urutan topologis harus tunggal atau bahwa elemen yang tidak dapat dibandingkan memiliki urutan wajib di dalam poset.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum pada relasi ekuivalen dan poset</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekeliruan dalam menguji relasi ekuivalen, menyusun partisi, dan menafsirkan unsur pada poset. Pembahasan berfokus pada definisi, contoh berhingga, dan pemeriksaan bukti; untuk landasan umum, lihat <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Menganggap sifat simetris dan transitif otomatis menjamin refleksivitas</h3></summary>
<p><strong>Brief:</strong> Subbab ini menunjukkan bahwa dua sifat relasi tidak boleh dipakai sebagai pengganti sifat ketiga. Pembaca berlatih menguji refleksivitas secara terpisah, termasuk dengan contoh relasi yang memenuhi sifat lain secara vakum.</p>
<h4>Tujuan</h4><p>Setelah mempelajari bagian ini, pembaca dapat menentukan dengan benar apakah relasi simetris dan transitif juga refleksif dengan memeriksa setiap elemen domain.</p>
<h4>Poin bahasan</h4><ul><li>Refleksif berarti setiap elemen berelasi dengan dirinya sendiri.</li><li>Simetris dan transitif tidak secara umum mengakibatkan refleksif.</li><li>Pernyataan universal dapat benar secara vakum jika tidak ada pasangan yang memenuhi antesedennya.</li><li>Kesimpulan dapat bergantung pada domain; domain kosong perlu dibedakan dari domain tak kosong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada himpunan $A$ refleksif jika $\forall x\in A,\ xRx$, simetris jika $\forall x,y\in A,\ xRy\Rightarrow yRx$, dan transitif jika $\forall x,y,z\in A,\ (xRy\land yRz)\Rightarrow xRz$ (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membantah refleksivitas, cukup temukan $a\in A$ dengan $(a,a)\notin R$. Sebaliknya, untuk membuktikannya, periksa bahwa semua pasangan diagonal $\{(a,a):a\in A\}$ termuat di dalam $R$; jangan menyimpulkan refleksivitas hanya dari simetri dan transitivitas.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{1,2\}$ dan $R=\varnothing$. Relasi ini simetris dan transitif karena tidak ada pasangan yang melanggar kedua implikasi tersebut, tetapi tidak refleksif karena $(1,1)\notin R$ dan $(2,2)\notin R$. Latihan: untuk $A=\{a,b\}$ dan $S=\{(a,a)\}$, tentukan benar atau salahnya masing-masing dari tiga sifat tersebut, lalu berikan pasangan saksi bila sifat gagal.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas semua hubungan logis antaraksioma pada domain khusus; kajian relasi dan pembuktian lebih luas tersedia pada Hammack (2018).</p>
<h4>Keterkaitan</h4><p>Pemahaman implikasi dan kuantor menjadi prasyarat, sedangkan pengujian tiga sifat sekaligus menjadi bekal untuk klasifikasi relasi ekuivalen (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang harus dihindari ialah menganggap pasangan saksi untuk simetri atau transitivitas otomatis menyediakan pasangan diagonal untuk refleksivitas.</p>
</details>
<details>
<summary><h3>B. Memasukkan elemen yang sama ke dua kelas ekuivalen berbeda saat menyusun partisi</h3></summary>
<p><strong>Brief:</strong> Kelas ekuivalen membentuk kelompok yang saling lepas atau sama, bukan kelompok yang dapat bertumpang tindih sebagian. Bagian ini menghubungkan definisi kelas dengan pemeriksaan partisi dan mencegah penghitungan anggota secara ganda.</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan apakah kumpulan himpunan merupakan partisi dan memperbaiki daftar kelas yang menempatkan satu elemen pada dua kelas berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Partisi harus terdiri atas himpunan bagian tak kosong yang gabungannya sama dengan domain.</li><li>Setiap dua blok berbeda harus saling lepas.</li><li>Kelas ekuivalen ditentukan oleh relasi dan suatu wakil, bukan dipilih bebas.</li><li>Dua kelas ekuivalen yang beririsan harus sama seluruhnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk relasi ekuivalen $\sim$ pada $A$, kelas $a$ adalah $[a]=\{x\in A:x\sim a\}$. Jika $a\sim b$, maka $[a]=[b]$; jika $a\not\sim b$, kedua kelas tidak beririsan (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji daftar blok $B_1,\ldots,B_n$ dengan tiga pemeriksaan: setiap $B_i\ne\varnothing$, $\bigcup_i B_i=A$, dan $B_i\cap B_j=\varnothing$ untuk setiap $i\ne j$. Jika dua kelas yang diklaim berbeda memiliki anggota bersama, periksa apakah keduanya sebenarnya kelas yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2,3,4\}$, relasi “memiliki paritas yang sama” menghasilkan blok $\{1,3\}$ dan $\{2,4\}$; setiap elemen muncul tepat satu kali. Daftar $\{1,2\}$ dan $\{2,3,4\}$ bukan partisi karena elemennya mencakup $A$, tetapi kedua blok beririsan pada $2$. Latihan: uji apakah $\{\{a,c\},\{b\},\{d\}\}$ merupakan partisi dari $\{a,b,c,d\}$ dan sebutkan pemeriksaan yang menentukan.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak menguraikan pembentukan hasil bagi secara abstrak; pembahasan lebih lanjut dapat merujuk pada teori relasi ekuivalen dalam Rosen (2019).</p>
<h4>Keterkaitan</h4><p>Definisi relasi ekuivalen pada bagian sebelumnya menjadi prasyarat, dan pemahaman partisi membantu mempelajari himpunan hasil bagi (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan khususnya ialah menganggap bahwa menutupi seluruh domain sudah cukup, padahal blok yang berbeda juga wajib saling lepas.</p>
</details>
<details>
<summary><h3>C. Menukar definisi antisimetris dengan asimetris atau 'bukan simetris'</h3></summary>
<p><strong>Brief:</strong> Istilah antisimetris, asimetris, dan bukan simetris menyatakan kondisi yang berbeda. Bagian ini menekankan peran arah implikasi, pasangan diagonal, dan pasangan saksi agar sifat relasi tidak tertukar.</p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan ketiga sifat tersebut dengan menuliskan definisi formal dan menguji contoh relasi pada himpunan kecil.</p>
<h4>Poin bahasan</h4><ul><li>Antisimetris membatasi pasangan berlawanan pada elemen yang sama.</li><li>Asimetris melarang pasangan berlawanan dan sekaligus tidak mengizinkan pasangan diagonal.</li><li>Bukan simetris berarti terdapat sedikitnya satu pasangan yang arah baliknya tidak ada.</li><li>Antisimetris tidak berarti tidak simetris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>$R$ antisimetris jika $(xRy\land yRx)\Rightarrow x=y$; asimetris jika $xRy\Rightarrow\neg(yRx)$; dan tidak simetris jika ada $x,y$ dengan $xRy\land\neg(yRx)$ (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji antisimetris, cari pasangan dua arah dengan unsur berbeda. Untuk menguji asimetris, cari pasangan dua arah apa pun, termasuk diagonal; untuk membantah simetri, cukup temukan satu pasangan tanpa arah balik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2\}$, relasi $\leq$ bersifat antisimetris dan simetris gagal karena $1\leq2$ tetapi $2\not\leq1$; relasi ini bukan asimetris karena $1\leq1$. Relasi $&lt;$ bersifat asimetris, sehingga juga antisimetris dan bukan simetris. Latihan: klasifikasikan relasi $R=\{(1,1),(1,2)\}$ pada $\{1,2\}$ untuk ketiga sifat, sertai alasan dengan pasangan yang relevan.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas semua sifat urutan; fokusnya hanya pembedaan istilah yang sering tertukar (Bloch, 2011).</p>
<h4>Keterkaitan</h4><p>Logika implikasi dan negasi menjadi prasyarat, sedangkan ketepatan memahami antisimetris diperlukan untuk membuktikan bahwa suatu relasi adalah urutan parsial (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan mendefinisikan antisimetris sebagai “tidak ada pasangan balik” karena definisi itu justru menyatakan asimetri.</p>
</details>
<details>
<summary><h3>D. Menyamakan unsur maksimal dengan unsur terbesar pada poset bercabang</h3></summary>
<p><strong>Brief:</strong> Pada poset, unsur maksimal tidak memiliki unsur yang lebih besar di atasnya, sedangkan unsur terbesar harus berada di atas setiap unsur. Poset bercabang dapat memiliki beberapa unsur maksimal tanpa memiliki unsur terbesar.</p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan unsur maksimal dan terbesar dengan menguji perbandingan terhadap semua unsur poset.</p>
<h4>Poin bahasan</h4><ul><li>Maksimal merupakan sifat lokal terhadap unsur yang dapat dibandingkan.</li><li>Terbesar merupakan sifat global dan harus dapat dibandingkan dengan seluruh anggota poset.</li><li>Setiap unsur terbesar adalah maksimal, tetapi unsur maksimal belum tentu terbesar.</li><li>Dalam poset berhingga, ketiadaan unsur terbesar tidak mengharuskan ketiadaan unsur maksimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam poset $(P,\preceq)$, $m$ maksimal jika tidak ada $x\in P$ dengan $m\preceq x$ dan $x\ne m$. Unsur $g$ terbesar jika $x\preceq g$ untuk setiap $x\in P$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa maksimalitas, cari unsur yang secara ketat berada di atas calon tersebut. Untuk memeriksa kebesaran, uji $x\preceq g$ bagi setiap $x$; satu unsur yang tidak dapat dibandingkan atau tidak berada di bawah $g$ sudah menggugurkan klaim.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $P=\{2,3,5\}$ dengan relasi “membagi”, unsur-unsurnya berbeda dan tidak ada satu pun yang membagi unsur lain. Karena itu, ketiganya maksimal, tetapi tidak ada unsur terbesar: tidak ada anggota $P$ yang habis dibagi oleh semua anggota $P$. Latihan: pada himpunan kuasa $\{\varnothing,\{a\},\{b\}\}$ dengan inklusi, sebutkan semua unsur maksimal dan tentukan apakah ada unsur terbesar.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak mengulas diagram Hasse secara lengkap atau teorema keberadaan batas atas; topik tersebut dapat diperdalam dalam pembahasan poset tersendiri.</p>
<h4>Keterkaitan</h4><p>Pemahaman relasi refleksif, antisimetris, dan transitif menjadi prasyarat, sedangkan pembedaan ini menjadi dasar membaca batas pada poset (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang dihindari ialah menyebut satu unsur maksimal sebagai terbesar tanpa memeriksa apakah ia berada di atas semua unsur lainnya.</p>
</details>
<details>
<summary><h3>E. Latihan mendiagnosis dan memperbaiki empat bukti sifat relasi yang cacat</h3></summary>
<p><strong>Brief:</strong> Empat argumen singkat berikut memperlihatkan kekeliruan pada pembuktian refleksivitas, simetri, transitivitas, dan antisimetris. Perbaikan harus mengacu pada kuantor serta definisi, bukan pada kesan dari beberapa pasangan contoh.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan celah pada empat bukti relasi yang cacat dan menulis perbaikan atau bantahan dengan saksi yang memenuhi definisi.</p>
<h4>Poin bahasan</h4><ul><li>Bukti refleksif harus mencakup setiap elemen domain.</li><li>Bukti simetris harus berangkat dari pasangan sebarang yang berada dalam relasi.</li><li>Bukti transitif harus menguji setiap rantai dua pasangan yang relevan.</li><li>Bukti antisimetris harus menunjukkan kesamaan unsur dari keberadaan dua arah relasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk relasi $R$ pada $A$, bentuk bukti mengikuti definisi berkuantor: refleksif $\forall x\in A$, $xRx$; simetris $\forall x,y$, $xRy\Rightarrow yRx$; transitif $\forall x,y,z$, $(xRy\land yRz)\Rightarrow xRz$; antisimetris $\forall x,y$, $(xRy\land yRx)\Rightarrow x=y$ (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Diagnosis tiap bukti dengan menandai klaim, kuantor, dan pasangan saksi yang dibutuhkan; lalu pilih perbaikan berupa pembuktian untuk elemen sebarang atau bantahan berupa contoh tandingan. Klaim cacat pertama: “$R=\{(1,1)\}$ pada $\{1,2\}$ refleksif karena memuat pasangan diagonal”; perbaiki dengan menyebut bahwa $(2,2)$ hilang, sehingga klaim salah. Klaim kedua: “$R=\{(1,2)\}$ simetris karena pasangan yang ada sudah diperiksa”; bantah dengan $1R2$ tetapi bukan $2R1$. Klaim ketiga: “$R=\{(1,2),(2,3)\}$ transitif karena tidak memuat pasangan yang melanggar”; bantah dengan $1R2$ dan $2R3$, tetapi bukan $1R3$. Klaim keempat: “relasi $\leq$ pada bilangan bulat bukan antisimetris karena $1\leq1$”; perbaiki: pasangan dua arah itu memiliki unsur sama, sesuai definisi, dan sifat antisimetris berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk klaim keempat, jika $a\leq b$ dan $b\leq a$, sifat urutan bilangan bulat memberi $a=b$; jadi pasangan diagonal bukan contoh tandingan. Latihan: tulis ulang keempat diagnosis di atas dalam format “klaim, kesalahan, perbaikan”, dengan menyertakan saksi atau argumen universal yang tepat pada setiap butir.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya melatih empat pola bukti dasar, bukan seluruh teknik pembuktian atau semua jenis relasi (Bloch, 2011).</p>
<h4>Keterkaitan</h4><p>Penguasaan definisi dan negasi kuantor menjadi prasyarat, sedangkan kebiasaan mendiagnosis argumen mendukung pembuktian formal pada teori relasi (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan suatu sifat gagal tanpa pasangan saksi, atau menyatakan sifat berlaku hanya berdasarkan sejumlah pasangan yang kebetulan diperiksa.</p>
</details>
<details>
<summary><h3>F. Daftar periksa verifikasi lengkap sebelum menyimpulkan jenis relasi</h3></summary>
<p><strong>Brief:</strong> Daftar periksa ini menyatukan pemeriksaan domain, pasangan relasi, sifat dasar, dan kesimpulan klasifikasi. Urutan kerja yang eksplisit membantu mencegah sifat yang belum diuji dianggap benar.</p>
<h4>Tujuan</h4><p>Pembaca dapat menerapkan daftar periksa untuk mengklasifikasikan relasi pada himpunan tertentu dan mencatat bukti atau saksi bagi setiap sifat yang diperiksa.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan domain dan pasangan anggota relasi dinyatakan dengan jelas.</li><li>Uji refleksivitas, simetri, dan transitivitas secara terpisah sebelum menyimpulkan ekuivalensi.</li><li>Uji refleksivitas, antisimetris, dan transitivitas secara terpisah sebelum menyimpulkan urutan parsial.</li><li>Bedakan sifat yang terbukti dari sifat yang dibantah oleh contoh tandingan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi ekuivalen harus refleksif, simetris, dan transitif; relasi urutan parsial harus refleksif, antisimetris, dan transitif. Relasi ditulis $R\subseteq A\times A$, sehingga setiap pengujian selalu terkait pada domain $A$ yang ditetapkan (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat hasil dalam tabel dengan kolom sifat, status, dan alasan: bukti umum untuk status “ya” atau saksi pelanggaran untuk status “tidak”. Simpulkan “ekuivalen” hanya jika ketiga syaratnya terbukti; simpulkan “urutan parsial” hanya jika refleksivitas, antisimetris, dan transitivitas semuanya terbukti.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2\}$, relasi kesamaan $R=\{(1,1),(2,2)\}$ refleksif karena kedua pasangan diagonal termuat, simetris karena setiap pasangan adalah diagonal, dan transitif karena rantai yang mungkin tetap menghasilkan pasangan diagonal; jadi $R$ ekuivalen. Relasi itu juga antisimetris dan merupakan urutan parsial. Latihan: untuk $S=\{(1,1),(1,2),(2,2)\}$ pada $A$, isi status empat sifat refleksif, simetris, antisimetris, dan transitif, lalu simpulkan apakah $S$ ekuivalen dan apakah $S$ urutan parsial.</p>
<h4>Batas Cakupan</h4><p>Daftar ini tidak menggantikan bukti formal dan tidak mengulas relasi yang sifatnya memerlukan struktur tambahan pada domain.</p>
<h4>Keterkaitan</h4><p>Seluruh definisi pada subbab sebelumnya menjadi prasyarat, dan daftar periksa ini dapat dipakai sebelum mempelajari kelas ekuivalen maupun diagram poset (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan terakhir yang perlu dihindari ialah menyimpulkan jenis relasi berdasarkan nama atau contoh, bukan berdasarkan semua syarat definisinya.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan terstruktur relasi ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembuktian dan pengujian relasi ekuivalen, penyusunan kelas ekuivalen, serta pembentukan partisi; pembahasan dibatasi pada relasi yang dapat dianalisis dengan definisi dasar, tanpa mengulas urutan parsial secara mendalam. Landasan definisi dan teknik pembuktian dapat dilengkapi melalui <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Soal pembuktian tiga sifat relasi pada ℤ, ℝ, dan pasangan terurut</h3></summary>
<p><strong>Brief:</strong> Latihan ini mengarahkan pembaca membuktikan refleksivitas, simetri, dan transitivitas dengan mengurai definisi relasi, bukan hanya mengandalkan pola contoh. Untuk setiap klaim, tentukan dahulu semesta dan relasinya, lalu gunakan objek umum yang memenuhi asumsi. Pada relasi di ℤ, sifat keterbagian perlu dibedakan dari hubungan kesamaan sisa; pada ℝ, kesamaan jarak memberi contoh relasi ekuivalen; pada pasangan terurut, kesamaan komponen pertama mengabaikan komponen kedua. Strategi pembuktian langsung seperti ini selaras dengan pembahasan relasi dan bukti formal oleh Rosen (2019) dan Hammack (2018).</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan atau menolak ketiga sifat relasi dengan menuliskan satu argumen umum yang sah untuk setiap sifat.</p>
<h4>Poin bahasan</h4><ul><li>Pada ℤ, relasi $a\sim b$ jika dan hanya jika $a-b$ genap: gunakan fakta bahwa jumlah atau lawan bilangan genap tetap genap.</li><li>Pada ℝ, relasi $x\sim y$ jika dan hanya jika $|x-y|=0$: hubungkan syarat tersebut dengan kesamaan bilangan.</li><li>Pada ℤ×ℤ, relasi $(a,b)\sim(c,d)$ jika dan hanya jika $a=c$: periksa akibat kesamaan komponen pertama secara terpisah dari komponen kedua.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada himpunan $A$ refleksif jika $\forall x\in A,\ xRx$, simetris jika $xRy\Rightarrow yRx$, dan transitif jika $(xRy\land yRz)\Rightarrow xRz$. Relasi ekuivalen adalah relasi yang memenuhi ketiga syarat tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan sifat, ambil elemen sembarang sesuai kuantor, tuliskan arti $R$, lalu turunkan kesimpulan memakai sifat aljabar yang relevan. Untuk membantah sifat, cukup berikan satu pasangan atau tiga serangkai elemen yang memenuhi premis tetapi menggagalkan kesimpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $a\sim b$ pada ℤ jika $a-b$ genap, refleksif karena $a-a=0$ genap; simetris karena $a-b$ genap mengakibatkan $b-a=-(a-b)$ genap; transitif karena jika $a-b$ dan $b-c$ genap, maka $a-c=(a-b)+(b-c)$ genap. Latihan: buktikan bahwa pada ℤ×ℤ, relasi kesamaan komponen pertama memenuhi ketiga sifat, dengan menuliskan argumen untuk elemen sembarang.</p>
<h4>Batas Cakupan</h4><p>Latihan ini tidak membahas relasi yang ditentukan oleh persamaan polinomial umum atau sifat aljabar struktur hasil bagi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah operasi dasar pada bilangan bulat dan kuantor; hasil pembuktian dipakai pada kelas ekuivalen dalam Subbab B (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menguji hanya beberapa bilangan lalu menyimpulkan sifat berlaku untuk seluruh semesta.</p>
</details>
<details>
<summary><h3>B. Soal menyusun kelas ekuivalen dan himpunan hasil bagi A/R</h3></summary>
<p><strong>Brief:</strong> Kelas ekuivalen menghimpun semua elemen yang berelasi dengan suatu wakil, sedangkan himpunan hasil bagi mengumpulkan seluruh kelas tersebut. Latihan pada himpunan berhingga membantu memeriksa bahwa kelas-kelasnya saling lepas atau sama, bukan beririsan sebagian. Sebelum menyusun hasil bagi, pastikan relasi yang diberikan memang ekuivalen; jika tidak, notasi kelas tetap dapat ditulis sebagai himpunan elemen terkait, tetapi belum tentu membentuk partisi. Penggunaan kelas dan partisi sebagai cara mengelompokkan objek dibahas dalam Rosen (2019) dan Bloch (2011).</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan setiap kelas ekuivalen dan menuliskan hasil bagi secara lengkap untuk relasi pada himpunan berhingga.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan definisi $[a]=\{x\in A:xRa\}$ untuk menyusun kelas dari setiap wakil yang diperlukan.</li><li>Hapus kelas berulang saat membentuk $A/R$, sebab wakil berbeda dapat menentukan kelas yang sama.</li><li>Periksa bahwa setiap elemen $A$ muncul tepat pada satu kelas berbeda ketika relasinya ekuivalen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk relasi ekuivalen $R$ pada $A$, kelas $a$ adalah $[a]_R=\{x\in A:xRa\}$ dan hasil bagi ialah $A/R=\{[a]_R:a\in A\}$. Jika $aRb$, maka $[a]_R=[b]_R$; jika tidak, kelas-kelas dari relasi ekuivalen itu saling lepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih satu elemen yang belum terkelompok, cari semua elemen yang berelasi dengannya, lalu tandai kelas itu dan ulangi untuk elemen yang tersisa. Akhiri dengan memastikan gabungan semua kelas sama dengan $A$ dan tidak ada elemen yang masuk ke dua kelas berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{0,1,2,3,4,5\}$ dan definisikan $xRy$ jika $x$ dan $y$ memiliki sisa yang sama saat dibagi 3. Kelasnya ialah $[0]=\{0,3\}$, $[1]=\{1,4\}$, dan $[2]=\{2,5\}$, sehingga $A/R=\{\{0,3\},\{1,4\},\{2,5\}\}$. Latihan: untuk $A=\{a,b,c,d\}$ dengan kelas yang ditentukan $\{a,c\}$ dan $\{b,d\}$, tuliskan relasi sebagai himpunan pasangan terurut dan hasil baginya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada himpunan berhingga dan tidak mengembangkan kardinalitas hasil bagi tak berhingga.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah definisi relasi ekuivalen pada Subbab A; hasil bagi berhingga menjadi jembatan menuju partisi sisa pada Subbab C (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah menuliskan kelas-kelas yang sama beberapa kali hanya karena wakilnya berbeda.</p>
</details>
<details>
<summary><h3>C. Soal kongruensi modulo dan pemetaan ke partisi sisa</h3></summary>
<p><strong>Brief:</strong> Kongruensi modulo mengelompokkan bilangan bulat berdasarkan sisa pembagian oleh bilangan bulat positif tetap. Soal menekankan bahwa kelas modulo bukan sekadar daftar bilangan kecil: setiap kelas memuat seluruh bilangan bulat dengan sisa yang sama, termasuk bilangan negatif. Untuk menampilkan partisi secara eksplisit, gunakan wakil sisa $0,1,\ldots,n-1$ dan nyatakan kelas sebagai himpunan bilangan yang kongruen dengannya. Definisi kongruensi dan hubungannya dengan relasi ekuivalen merupakan materi standar relasi diskret (Rosen, 2019; Stanford CS103, 2012).</p>
<h4>Tujuan</h4><p>Pembaca dapat mengubah relasi kongruensi modulo $n$ menjadi kelas-kelas sisa dan memeriksa bahwa kelas tersebut mempartisi ℤ.</p>
<h4>Poin bahasan</h4><ul><li>Untuk $n\geq1$, gunakan definisi $a\equiv b\pmod n$ jika $n\mid(a-b)$.</li><li>Wakil standar kelas modulo $n$ adalah bilangan $0$ sampai $n-1$.</li><li>Teorema pembagian memastikan setiap bilangan bulat masuk ke satu kelas sisa, termasuk bilangan negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $n$ bilangan bulat positif, $[a]_n=\{b\in\mathbb Z:b\equiv a\pmod n\}$ dan $\mathbb Z/n\mathbb Z$ menyatakan himpunan kelas-kelas tersebut. Kesamaan sisa merupakan relasi ekuivalen karena selisih nol habis dibagi $n$, tanda selisih dapat dibalik, dan jumlah dua kelipatan $n$ tetap kelipatan $n$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menentukan kelas, hitung sisa Euclid $r$ dengan $0\leq r&lt;n$ dan tulis $[r]_n=\{r+kn:k\in\mathbb Z\}$. Untuk membuktikan dua bilangan berada pada kelas sama, tunjukkan bahwa selisihnya merupakan kelipatan $n$.</p>
<h4>Contoh &amp; latihan</h4><p>Modulo 4, $[2]_4=\{\ldots,-6,-2,2,6,10,\ldots\}$ karena setiap anggotanya berbentuk $2+4k$; empat kelasnya adalah $[0]_4,[1]_4,[2]_4,[3]_4$. Bilangan $-5$ masuk ke $[3]_4$ karena $-5=3+4(-2)$. Latihan: tentukan kelas modulo 5 yang memuat $-8$, lalu tuliskan kelima wakil kelas standar dan jelaskan mengapa kelas-kelas itu saling lepas.</p>
<h4>Batas Cakupan</h4><p>Fokusnya adalah partisi bilangan bulat oleh kongruensi, bukan operasi aritmetika pada gelanggang hasil bagi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pembagian dengan sisa dan kelas pada Subbab B; teknik pemeriksaan sifat relasi dirinci pada Subbab D (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering muncul ialah menganggap sisa bilangan negatif harus negatif, padahal sisa standar selalu dipilih dari $0$ hingga $n-1$.</p>
</details>
<details>
<summary><h3>D. Pembahasan langkah demi langkah verifikasi refleksif, simetris, transitif</h3></summary>
<p><strong>Brief:</strong> Bagian ini menyediakan urutan kerja yang dapat diterapkan pada relasi yang diberikan melalui rumus atau syarat keanggotaan pasangan. Setiap sifat diperiksa secara terpisah dengan memperhatikan kuantor: refleksivitas memerlukan semua elemen, simetri semua pasangan terkait, dan transitivitas semua rantai dua relasi. Setelah ketiga pemeriksaan selesai, simpulkan ekuivalensi hanya jika semuanya benar. Urutan ini membantu mencegah kesimpulan berdasarkan intuisi atau pengujian terbatas dan sejalan dengan pendekatan pembuktian formal (Hammack, 2018; Bloch, 2011).</p>
<h4>Tujuan</h4><p>Pembaca dapat mengisi tiga pemeriksaan berurutan dan menghasilkan kesimpulan benar atau salah tentang ekuivalensi suatu relasi.</p>
<h4>Poin bahasan</h4><ul><li>Refleksif: substitusikan pasangan $(x,x)$ ke definisi dan buktikan untuk setiap $x\in A$.</li><li>Simetris: asumsikan $xRy$, ubah syaratnya, lalu buktikan $yRx$.</li><li>Transitif: asumsikan $xRy$ dan $yRz$ sekaligus, kemudian turunkan $xRz$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R\subseteq A\times A$ ekuivalen tepat ketika untuk setiap $x,y,z\in A$ berlaku $xRx$, $xRy\Rightarrow yRx$, dan $(xRy\land yRz)\Rightarrow xRz$. Negasi satu saja cukup untuk menyatakan bahwa $R$ bukan relasi ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: tulis semesta dan syarat $xRy$; uji refleksivitas dengan $y=x$; uji simetri dengan menukar $x,y$; uji transitivitas dengan menggabungkan dua asumsi. Pada tiap langkah, simpulkan “terpenuhi” atau berikan saksi kegagalan yang memenuhi semesta.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ℝ, definisikan $xRy$ jika $x-y\in\mathbb Z$. Refleksif karena $x-x=0\in\mathbb Z$; simetris karena $x-y\in\mathbb Z$ mengakibatkan $y-x=-(x-y)\in\mathbb Z$; transitif karena $x-y,y-z\in\mathbb Z$ mengakibatkan $x-z=(x-y)+(y-z)\in\mathbb Z$. Jadi $R$ ekuivalen. Latihan: terapkan tiga langkah yang sama pada relasi $xRy$ jika $x-y\in 2\mathbb Z$ di ℝ, dan tulis satu alasan untuk setiap sifat.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini tidak mencakup pemeriksaan sifat tambahan seperti antisimetris atau pembentukan diagram relasi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah manipulasi aljabar dan definisi pada Subbab A; sesudahnya, gunakan kerangka ini untuk menilai kasus gagal pada Subbab E (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah membuktikan transitivitas hanya dari $xRy$ tanpa menggunakan asumsi kedua $yRz$.</p>
</details>
<details>
<summary><h3>E. Evaluasi mandiri kasus gagal (counterexample) untuk relasi bukan ekuivalen</h3></summary>
<p><strong>Brief:</strong> Evaluasi ini melatih pemilihan contoh tandingan yang singkat tetapi memenuhi semua syarat untuk menggagalkan suatu sifat. Satu relasi dapat gagal karena tidak refleksif, tidak simetris, atau tidak transitif; untuk menunjukkan bahwa relasi bukan ekuivalen, cukup menetapkan satu kegagalan dengan saksi yang tepat. Bedakan bukti kegagalan dari sekadar menyatakan “tidak selalu benar”: tuliskan elemen dalam semesta, relasi yang berlaku, dan kesimpulan yang tidak berlaku. Pemakaian contoh tandingan sebagai alat pembuktian dibahas dalam sumber pengantar pembuktian, termasuk Hammack (2018) dan Stanford CS103 (2012).</p>
<h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi sifat yang gagal dan memberikan saksi eksplisit untuk sekurang-kurangnya dua relasi bukan ekuivalen.</p>
<h4>Poin bahasan</h4><ul><li>Untuk kegagalan refleksif, cari $a\in A$ sehingga $aRa$ salah.</li><li>Untuk kegagalan simetris, cari $a,b\in A$ dengan $aRb$ benar tetapi $bRa$ salah.</li><li>Untuk kegagalan transitif, cari $a,b,c\in A$ dengan $aRb$ dan $bRc$ benar tetapi $aRc$ salah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Contoh tandingan bagi suatu implikasi adalah penugasan objek yang membuat premis benar dan kesimpulan salah. Untuk relasi ekuivalen, contoh tandingan terhadap salah satu dari tiga sifat membuktikan bahwa relasi itu bukan ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan sifat yang hendak diuji, tulis bentuk negasinya, lalu pilih elemen yang memenuhi negasi tersebut. Periksa kembali setiap pasangan dalam saksi menurut definisi relasi; jangan menyimpulkan kegagalan transitif apabila salah satu premisnya ternyata tidak benar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ℤ, definisikan $aRb$ jika $a\leq b$. Relasi ini refleksif karena $a\leq a$ dan transitif karena $a\leq b\leq c$ mengakibatkan $a\leq c$, tetapi tidak simetris: $1R2$ benar sedangkan $2R1$ salah. Jadi relasi tersebut bukan ekuivalen. Latihan: pada $\{1,2,3\}$, definisikan $aRb$ jika $a\leq b$ dan $a\ne b$; berikan saksi yang menunjukkan kegagalan refleksif dan saksi yang menunjukkan kegagalan transitif, dengan memeriksa semua premis terkait.</p>
<h4>Batas Cakupan</h4><p>Evaluasi ini hanya meminta diagnosis tiga sifat ekuivalensi dan tidak mengelompokkan relasi gagal ke dalam struktur lain.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah prosedur verifikasi Subbab D; keterampilan memilih saksi berguna pula dalam pembuktian relasi dan fungsi (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai pasangan yang membuat premis salah, sehingga pasangan itu bukan contoh tandingan bagi implikasi yang sedang diuji.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan terstruktur urutan parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembentukan dan pemeriksaan urutan parsial, pembacaan diagram Hasse, serta penerapan urutan topologis. Pembahasan mengandaikan pemahaman dasar tentang himpunan, pasangan berurutan, dan relasi. Rujukan utama: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Soal mengkonstruksi diagram Hasse dari himpunan pasangan atau aturan bagi</h3></summary>
<p><strong>Brief:</strong> Subbab ini memandu pembaca mengubah relasi urutan parsial yang diberikan sebagai daftar pasangan atau aturan keterbagian menjadi diagram Hasse. Fokusnya adalah mengenali pasangan yang benar-benar menjadi sisi penutup setelah pasangan refleksif dan hubungan transitif yang berlebihan dihilangkan; cara penyajian ini sejalan dengan pembahasan relasi dan urutan parsial oleh Rosen (2019).</p>
<h4>Tujuan</h4><p>Pembaca dapat menggambar diagram Hasse suatu poset berhingga dan menjelaskan alasan setiap sisi yang dipertahankan atau dihapus.</p>
<h4>Poin bahasan</h4><ul><li>Menetapkan himpunan dasar dan membaca arah relasi, misalnya $a\preceq b$.</li><li>Menghapus gelang refleksif dan sisi yang sudah tersirat melalui lintasan transitif.</li><li>Menyusun unsur lebih rendah di bawah unsur yang menutupinya, tanpa memberi panah pada diagram.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Unsur $b$ menutupi $a$ apabila $a\prec b$ dan tidak ada $c$ dengan $a\prec c\prec b$, dengan $\prec$ berarti $\preceq$ serta ketaksamaan unsur. Diagram Hasse menggambarkan pasangan penutup; posisi vertikal menunjukkan urutan, bukan jarak numerik.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari pasangan relasi, pertahankan hanya pasangan ketat $(a,b)$ yang tidak memiliki perantara $c$; dari aturan bagi, hubungkan $a$ ke $b$ jika $a\mid b$ dan tidak ada unsur himpunan yang menjadi kelipatan antara keduanya. Letakkan unsur minimal di bawah, lalu periksa kembali bahwa keterhubungan melalui lintasan menghasilkan relasi semula.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $S=\{1,2,3,6,12\}$ dengan urutan “membagi”. Pasangan penutupnya ialah $1\prec2$, $1\prec3$, $2\prec6$, $3\prec6$, dan $6\prec12$. Pasangan $1\prec6$ tidak digambar karena ada lintasan melalui $2$ maupun $3$; demikian pula $2\prec12$ terwakili oleh lintasan melalui $6$. Latihan: untuk $T=\{1,2,4,8,16\}$ dengan aturan membagi, tulis semua sisi diagram Hasse dan hitung jumlahnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi contoh pada poset berhingga dan tidak membahas algoritme visualisasi untuk himpunan tak berhingga.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi refleksif, antisimetris, dan transitif; hasilnya digunakan pada penentuan batas di subbab B (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menggambar semua pasangan relasi, termasuk gelang refleksif dan sisi transitif yang seharusnya tidak muncul pada diagram Hasse.</p>
</details>
<details>
<summary><h3>B. Soal menentukan unsur minimal, maksimal, terkecil, terbesar, LUB, dan GLB</h3></summary>
<p><strong>Brief:</strong> Latihan pada subbab ini membedakan istilah yang tampak serupa tetapi memiliki kuantor berbeda, kemudian menerapkannya pada poset dan himpunan bagian. Pembeda utama antara unsur minimal atau maksimal dan unsur terkecil atau terbesar adalah perbandingan terhadap semua unsur; istilah batas atas terkecil dan batas bawah terbesar dibahas dalam kerangka urutan parsial (Rosen, 2019; Bloch, 2011).</p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan seluruh unsur minimal dan maksimal, serta menguji keberadaan unsur terkecil, terbesar, LUB, dan GLB pada contoh poset berhingga.</p>
<h4>Poin bahasan</h4><ul><li>Unsur minimal tidak memiliki unsur lain yang lebih kecil; unsur terkecil berada di bawah setiap unsur.</li><li>Unsur maksimal tidak memiliki unsur lain yang lebih besar; unsur terbesar berada di atas setiap unsur.</li><li>LUB ialah batas atas terkecil, sedangkan GLB ialah batas bawah terbesar untuk himpunan yang sedang diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $A$ di dalam poset $P$, $u$ adalah batas atas jika $a\preceq u$ untuk semua $a\in A$; LUB ditulis $\sup A$ jika batas atas itu berada di bawah setiap batas atas lain. Definisi dual memberi batas bawah dan GLB, yang ditulis $\inf A$; unsur terkecil atau terbesar merujuk pada seluruh $P$, bukan hanya pada batas-batas suatu $A$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mencari $\sup A$, daftar unsur yang berada di atas setiap anggota $A$, lalu pilih yang berada di bawah semua kandidat lain; untuk $\inf A$, lakukan langkah dual. Periksa setiap kandidat dengan relasi poset, bukan dengan besar-kecil angka biasa, kecuali urutannya memang urutan numerik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $P=\{1,2,3,6\}$ dengan relasi membagi, unsur minimal ialah $1$ dan unsur maksimal ialah $6$; keduanya juga masing-masing unsur terkecil dan terbesar. Untuk $A=\{2,3\}$, batas atasnya hanya $6$, sehingga $\sup A=6$; batas bawahnya hanya $1$, sehingga $\inf A=1$. Latihan: pada $P=\{2,3,6,12\}$ dengan relasi membagi, tentukan unsur minimal dan maksimal, lalu cari LUB dan GLB untuk $A=\{2,3\}$ jika keduanya ada.</p>
<h4>Batas Cakupan</h4><p>Latihan dibatasi pada poset berhingga, sehingga pencarian dapat dilakukan dengan pemeriksaan unsur satu per satu.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah membaca diagram Hasse pada subbab A; konsep batas ini menjadi dasar pembahasan kisi pada materi lanjutan (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan unsur maksimal dengan unsur terbesar, padahal poset dapat memiliki beberapa unsur maksimal dan tidak memiliki unsur terbesar.</p>
</details>
<details>
<summary><h3>C. Soal campuran: membedakan relasi ekuivalen, poset, dan bukan keduanya</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyajikan relasi melalui aturan atau pasangan agar pembaca menguji sifatnya, bukan menebak jenis relasi dari nama atau bentuk notasi. Pemeriksaan refleksif, simetris, antisimetris, dan transitif mengikuti pengantar relasi pada Rosen (2019) dan Stanford CS103 (2012).</p>
<h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan sedikitnya tiga relasi berhingga sebagai relasi ekuivalen, poset, atau bukan keduanya dengan menunjukkan sifat yang menentukan.</p>
<h4>Poin bahasan</h4><ul><li>Relasi ekuivalen memenuhi refleksivitas, simetri, dan transitivitas.</li><li>Poset memenuhi refleksivitas, antisimetrisitas, dan transitivitas.</li><li>Satu relasi dapat menjadi ekuivalen sekaligus poset; kategori “bukan keduanya” perlu dibuktikan melalui kegagalan sifat yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada $X$ refleksif jika $xRx$ untuk setiap $x\in X$, simetris jika $xRy$ mengakibatkan $yRx$, dan antisimetris jika $xRy$ serta $yRx$ mengakibatkan $x=y$. Relasi ekuivalen juga harus transitif, sedangkan poset adalah relasi refleksif, antisimetris, dan transitif (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa sifat refleksif dengan mencocokkan semua pasangan $(x,x)$, lalu cari contoh penyangkal simetri atau antisimetrisitas; uji transitivitas untuk setiap rantai $xRy$ dan $yRz$. Nyatakan klasifikasi hanya setelah semua sifat yang disyaratkan telah diperiksa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $X=\{1,2\}$, relasi kesamaan $\{(1,1),(2,2)\}$ adalah ekuivalen sekaligus poset. Relasi kongruensi modulo $2$ pada $X=\{1,2\}$ adalah ekuivalen tetapi bukan poset: ia simetris dan memuat $(1,2)$ serta $(2,1)$ meskipun $1\ne2$, sehingga tidak antisimetris. Relasi $R=\{(1,1),(1,2)\}$ bukan keduanya: tidak refleksif karena $(2,2)$ tidak ada; ia bukan ekuivalen maupun poset. Latihan: klasifikasikan relasi $\leq$ pada $\{1,2,3\}$ dan relasi $\{(1,1),(2,2),(1,2)\}$ pada himpunan yang sama; sebutkan sifat penentunya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menggunakan himpunan berhingga dan tidak menguraikan pembentukan kelas-kelas ekuivalensi secara lengkap.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi relasi dan sifat-sifatnya; klasifikasi ini menyiapkan prosedur pemeriksaan pada subbab D (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah menganggap simetri dan antisimetrisitas sebagai sifat yang sama, padahal simetri mengharuskan pasangan balik, sedangkan antisimetrisitas membatasi pasangan balik pada unsur yang sama.</p>
</details>
<details>
<summary><h3>D. Pembahasan sistematis langkah reduksi dan uji sifat relasi</h3></summary>
<p><strong>Brief:</strong> Bagian ini mengubah jawaban klasifikasi menjadi argumen yang dapat diperiksa: tuliskan himpunan dasar, sederhanakan representasi relasi tanpa mengubah makna, lalu uji setiap sifat dengan bukti atau contoh penyangkal. Pendekatan berbasis definisi tersebut selaras dengan pembahasan pembuktian relasi oleh Hammack (2018) dan Bloch (2011).</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun pemeriksaan relasi dalam urutan yang konsisten dan memberikan bukti atau pasangan penyangkal untuk setiap sifat yang relevan.</p>
<h4>Poin bahasan</h4><ul><li>Menulis secara eksplisit himpunan dasar $X$ dan relasi $R\subseteq X\times X$.</li><li>Menggunakan tabel atau daftar pasangan untuk menemukan gelang dan pasangan balik.</li><li>Menguji transitivitas melalui rantai dua langkah, lalu membedakan pemeriksaan sifat dari penghapusan sisi pada diagram.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi pada $X$ adalah himpunan bagian dari $X\times X$; karena itu, sifatnya harus diuji pada unsur-unsur $X$ yang ditetapkan. Untuk transitivitas, implikasi $xRy\land yRz\Rightarrow xRz$ harus berlaku untuk setiap $x,y,z\in X$, termasuk ketika beberapa unsur tersebut sama (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah sistematisnya: tetapkan $X$, daftarkan pasangan, uji refleksivitas dengan gelang, uji simetri atau antisimetrisitas dengan pasangan balik untuk unsur berbeda, kemudian uji transitivitas dengan semua rantai dua sisi. Jika relasi sudah terbukti sebagai poset, reduksi diagram Hasse dilakukan sesudahnya; penghapusan sisi transitif dari gambar tidak berarti pasangan itu dihapus dari relasi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $X=\{1,2,3\}$ dan $R=\{(1,1),(2,2),(3,3),(1,2),(2,3),(1,3)\}$. Semua gelang tersedia, tidak ada pasangan balik untuk dua unsur berbeda, dan rantai $(1,2),(2,3)$ dilengkapi oleh $(1,3)$; rantai yang melibatkan gelang juga tetap memenuhi implikasi. Maka $R$ adalah poset; pada diagram Hasse, sisi $(1,3)$ dihilangkan karena sudah tersirat melalui $2$. Latihan: untuk $X=\{a,b,c\}$ dan $R=\{(a,a),(b,b),(c,c),(a,b),(b,c)\}$, tentukan apakah relasi refleksif, antisimetris, dan transitif; berikan satu pasangan penyangkal bila gagal.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan terperinci ini dibatasi pada relasi berhingga yang dapat didaftar, bukan pembuktian umum untuk relasi pada himpunan tak berhingga.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum klasifikasi pada subbab C dan menyiapkan pembaca menyatakan prasyarat pada urutan topologis (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menyatakan transitivitas gagal hanya karena satu pasangan yang diharapkan belum diperiksa dalam rantai yang benar-benar ada.</p>
</details>
<details>
<summary><h3>E. Latihan merancang pengurutan topologis untuk proyek berbatas waktu</h3></summary>
<p><strong>Brief:</strong> Pengurutan topologis menerjemahkan ketergantungan tugas menjadi urutan pelaksanaan yang menghormati semua prasyarat. Latihan menggabungkan poset, graf berarah tanpa siklus, dan hitungan waktu sederhana; hubungan antara relasi ketergantungan dan urutan linear dibahas dalam materi relasi diskret (Rosen, 2019; Stanford CS103, 2012).</p>
<h4>Tujuan</h4><p>Pembaca dapat menghasilkan satu urutan topologis yang sah untuk proyek kecil, menghitung waktu mulai paling awal, dan menguji apakah tenggat proyek terpenuhi.</p>
<h4>Poin bahasan</h4><ul><li>Mengubah pernyataan “harus selesai sebelum” menjadi sisi berarah dari prasyarat ke tugas berikutnya.</li><li>Menyusun urutan yang menempatkan setiap prasyarat sebelum tugas yang bergantung padanya.</li><li>Membedakan urutan topologis dari jadwal waktu; beberapa tugas yang tidak saling bergantung dapat berlangsung bersamaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan topologis suatu graf berarah tanpa siklus adalah daftar semua simpul yang menempatkan $u$ sebelum $v$ untuk setiap sisi $u\to v$. Relasi prasyarat pada proyek bersifat transitif dan antisimetris, sehingga menentukan urutan parsial; urutan topologis merupakan salah satu pengurutan linear yang menghormatinya (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun graf prasyarat, pilih simpul yang belum dikerjakan dan tidak memiliki prasyarat tersisa, lalu hapus simpul itu beserta sisi keluarnya dan ulangi. Untuk waktu mulai paling awal, gunakan $t(v)=\max_{u\to v}(t(u)+d(u))$, dengan $d(u)$ durasi tugas $u$; jika tidak ada prasyarat, ambil $t(v)=0$.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah proyek memiliki tugas A (2 hari), B (3 hari), C (2 hari), D (1 hari), dan E (2 hari). C memerlukan A; D memerlukan A dan B; E memerlukan C dan D. Urutan A, B, C, D, E sah. Jadwal paling awal dapat menjalankan A dan B pada hari 0–2 dan 0–3; C berjalan hari 2–4, D hari 3–4, dan E hari 4–6. Jadi proyek selesai pada hari ke-6 dan memenuhi tenggat hari ke-7. Latihan: tambahkan tugas F berdurasi 1 hari yang memerlukan B, lalu nyatakan satu urutan topologis sah dan waktu mulai paling awal F.</p>
<h4>Batas Cakupan</h4><p>Contoh mengasumsikan durasi tetap, sumber daya tidak terbatas, dan tidak ada jeda atau ketidakpastian; optimasi sumber daya proyek tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah konsep poset dan pasangan penutup pada subbab A; penerapan berikutnya dapat mengarah pada graf berarah dan analisis jalur kritis (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan daftar topologis dengan jadwal yang menentukan waktu mulai, padahal daftar hanya menyatakan urutan yang sah dan tidak dengan sendirinya memperhitungkan durasi atau pekerjaan serentak.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi relasi ekuivalen dalam pengelompokan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan relasi ekuivalen untuk membentuk kelompok yang saling lepas dan mencakup seluruh data. Pembahasan berfokus pada model dan pemeriksaan matematis, bukan pada optimasi sistem penjadwalan atau implementasi basis data tertentu. Rujukan pengantar relasi: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Pengelompokan jadwal dan pembagian kelas berdasarkan kesamaan atribut</h3></summary>
<p><strong>Brief:</strong> Subbab ini memodelkan pengelompokan jadwal sebagai relasi berdasarkan atribut yang dipilih, lalu menunjukkan bahwa pilihan atribut menentukan arti “sekelompok”. Keanggotaan kelompok harus ditentukan oleh aturan yang konsisten, bukan sekadar kemiripan yang tidak terukur.</p>
<h4>Tujuan</h4><p>Pembaca dapat menetapkan relasi ekuivalen pada data jadwal dengan menyebutkan atribut pengelompokan dan membuktikan tiga sifatnya.</p>
<h4>Poin bahasan</h4><ul><li>Data jadwal sebagai himpunan hingga dengan atribut hari, jam, dan ruang.</li><li>Kesamaan pada atribut terpilih sebagai dasar pengelompokan.</li><li>Perbedaan antara kesamaan pada satu atribut dan kesamaan seluruh data.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $J$ adalah himpunan entri jadwal dan $a:J\to X$ mengambil atribut yang dipakai, misalnya hari. Definisikan $j\sim k$ jika dan hanya jika $a(j)=a(k)$; relasi ini refleksif, simetris, dan transitif karena kesamaan pada $X$ memiliki ketiga sifat tersebut (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu atribut, kemudian hitung kelas $[j]=\{k\in J:k\sim j\}$. Jika pengelompokan harus mempertimbangkan hari dan ruang sekaligus, gunakan fungsi atribut gabungan $a(j)=(\text{hari}(j),\text{ruang}(j))$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $J=\{j_1=(\text{Senin},A),j_2=(\text{Senin},B),j_3=(\text{Selasa},A)\}$, pengelompokan menurut hari menghasilkan $\{j_1,j_2\}$ dan $\{j_3\}$; menurut pasangan hari-ruang, ketiga kelasnya tunggal. Latihan: untuk lima entri jadwal yang diberikan, kelompokkan menurut hari dan buktikan refleksivitas, simetri, serta transitivitas dalam tiga pernyataan terpisah.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas benturan jadwal atau kelayakan ruang; analisis konflik jadwal memerlukan aturan tambahan di luar relasi kesamaan atribut.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pengertian relasi dan sifat-sifatnya; hasilnya menjadi dasar verifikasi partisi pada Subbab B (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Mengelompokkan berdasarkan “mirip” tanpa mendefinisikan atribut dapat menghasilkan aturan yang tidak konsisten atau tidak transitif.</p>
</details>
<details>
<summary><h3>B. Verifikasi bahwa setiap data masuk ke tepat satu kategori (partisi sah)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberikan cara memeriksa apakah kategori yang dirancang benar-benar membentuk partisi atas himpunan data. Pemeriksaan mencakup cakupan seluruh data dan larangan keanggotaan rangkap pada kategori berbeda.</p>
<h4>Tujuan</h4><p>Pembaca dapat menguji suatu koleksi kategori dengan memeriksa ketidakkosongan, cakupan, dan ketakberirisan berpasangannya.</p>
<h4>Poin bahasan</h4><ul><li>Partisi sebagai kumpulan bagian takkosong yang mencakup himpunan.</li><li>Setiap elemen berada di sekurang-kurangnya satu dan paling banyak satu bagian.</li><li>Kelas-kelas relasi ekuivalen membentuk partisi, dan partisi menentukan relasi ekuivalen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koleksi $\mathcal P=\{B_1,\ldots,B_n\}$ merupakan partisi sah dari $A$ jika setiap $B_i\ne\varnothing$, $\bigcup_{i=1}^{n}B_i=A$, dan $B_i\cap B_j=\varnothing$ untuk $i\ne j$. Relasi ekuivalen menginduksi kelas-kelas yang memenuhi syarat tersebut (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap $x\in A$, hitung banyak kategori yang memuatnya: syarat tepat satu adalah $\sum_{i=1}^{n}\mathbf{1}_{B_i}(x)=1$. Periksa pula bahwa tidak ada kategori kosong dan bahwa gabungan kategori sama persis dengan $A$.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{1,2,3,4\}$ dan $\mathcal P=\{\{1,3\},\{2\},\{4\}\}$. Gabungannya adalah $A$ dan setiap irisan dua bagian berbeda kosong, sehingga setiap unsur masuk tepat satu kategori. Latihan: uji $\{\{1,2\},\{2,3\},\{4\}\}$ pada $A$ yang sama; sebutkan unsur yang melanggar syarat dan tentukan apakah ada unsur yang tidak tercakup.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini menganggap himpunan data dan aturan kategori telah ditentukan; kebijakan untuk menghapus atau memperbaiki data tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah kelas ekuivalensi; verifikasi partisi ini mendukung penerapan pengelompokan basis data pada Subbab C (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menganggap cakupan seluruh data saja sudah cukup, padahal tumpang tindih kategori tetap membuat suatu unsur masuk lebih dari satu kategori.</p>
</details>
<details>
<summary><h3>C. Pengenalan penggunaan relasi ekuivalen dalam desain basis data (GROUP BY)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan konsep kelas ekuivalensi dengan pengelompokan baris berdasarkan nilai kolom dalam kueri SQL. Korespondensi tersebut merupakan model konseptual; rincian perbandingan nilai, terutama nilai NULL, bergantung pada aturan sistem basis data dan kueri.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan kelompok hasil GROUP BY sebagai kelompok baris dengan nilai kunci pengelompokan yang sama serta menyatakan batas model matematisnya.</p>
<h4>Poin bahasan</h4><ul><li>Baris tabel sebagai anggota himpunan data yang dikelompokkan.</li><li>Nilai satu kolom atau gabungan kolom sebagai kunci kelompok.</li><li>Agregasi dihitung atas baris dalam kelompok, bukan sebagai definisi relasi ekuivalen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan baris $R$ dan fungsi kunci $g:R\to K$, definisikan $r\sim s$ jika $g(r)=g(s)$. Kesamaan kunci membagi baris ke dalam kelas-kelas; konsep kelas ekuivalensi dan partisi ini sesuai dengan pembahasan relasi pada Stanford CS103 (2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Secara konseptual, `GROUP BY k` mengumpulkan baris menurut nilai $k$; `GROUP BY k_1, k_2` menggunakan pasangan kunci $(k_1,k_2)$. Setelah pembentukan kelompok, fungsi seperti COUNT atau SUM menghasilkan ringkasan per kelompok, sedangkan penanganan NULL dan nilai khusus harus diperiksa pada dokumentasi DBMS yang digunakan.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan tabel berisi tiga baris penjualan dengan pasangan (kota, nilai) yaitu (Solo, 10), (Solo, 15), dan (Bali, 8). Pengelompokan menurut kota menghasilkan kelompok Solo berisi dua baris dengan jumlah 25 dan kelompok Bali berisi satu baris dengan jumlah 8. Latihan: rancang tiga baris data dengan dua kolom, lalu tuliskan kunci pengelompokan dan hasil banyak baris per kelompok untuk `GROUP BY` pada kolom pertama.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengajarkan sintaks kueri lengkap, optimasi, atau semantik NULL yang seragam lintas DBMS.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah fungsi kunci dan partisi; penerapan berikutnya pada teks memerlukan aturan normalisasi yang eksplisit (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Menganggap fungsi agregasi seperti SUM membentuk relasi ekuivalensi, padahal relasi ditentukan oleh kesamaan kunci pengelompokan.</p>
</details>
<details>
<summary><h3>D. Contoh penormalan nama berkas/teks dengan kelas kesetaraan</h3></summary>
<p><strong>Brief:</strong> Subbab ini memakai fungsi normalisasi deterministik untuk mengelompokkan teks yang berbeda tampilannya tetapi dianggap sama menurut kebijakan tertentu. Kebijakan harus menyebutkan transformasi yang diterapkan agar hasil pengelompokan dapat diulang dan diaudit.</p>
<h4>Tujuan</h4><p>Pembaca dapat mendefinisikan relasi ekuivalen melalui fungsi normalisasi dan menghitung kelas teks berdasarkan hasil normalisasi.</p>
<h4>Poin bahasan</h4><ul><li>Normalisasi sebagai fungsi dari teks ke bentuk kanonis.</li><li>Kesamaan bentuk kanonis sebagai kriteria kelas.</li><li>Perbedaan antara kesetaraan menurut aturan aplikasi dan identitas berkas sebenarnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $T$ adalah himpunan teks dan $N:T\to C$ fungsi normalisasi. Definisikan $x\sim y$ jika dan hanya jika $N(x)=N(y)$; relasi ini ekuivalen karena merupakan kesamaan nilai keluaran fungsi (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan transformasi $N$ secara eksplisit, misalnya menghapus spasi awal-akhir dan mengubah huruf Latin menjadi huruf kecil, lalu hitung $N(x)$ untuk setiap masukan. Kelompokkan masukan yang memiliki keluaran sama; jangan menghapus tanda baca atau mengubah Unicode kecuali kebijakan memang menetapkannya.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan $N$ yang memangkas spasi tepi dan mengubah huruf menjadi kecil, “ Laporan ” dan “laporan” sama-sama menjadi “laporan”, sehingga berada dalam satu kelas; “laporan akhir” menjadi keluaran berbeda. Latihan: normalisasikan “Data.csv”, “ data.csv ”, dan “data .csv” dengan aturan tersebut, lalu tentukan kelasnya dan jelaskan hasil yang tidak sama.</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak menjamin bahwa dua nama yang dinormalisasi sama menunjuk berkas fisik yang sama atau aman untuk digabungkan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah fungsi dan kelas ekuivalensi; audit aturan yang saling bertentangan dibahas pada Subbab F (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Menganggap normalisasi yang menghapus informasi selalu mempertahankan makna teks atau keunikan nama berkas.</p>
</details>
<details>
<summary><h3>E. Latihan memodelkan masalah pengelompokan dengan fungsi surjektif f: A → B</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemodelan kategori melalui fungsi yang memetakan setiap data ke satu label. Sifat surjektif memastikan tidak ada label dalam kodomain yang tidak dipakai, sedangkan keunikan nilai fungsi menjamin setiap data memperoleh tepat satu label.</p>
<h4>Tujuan</h4><p>Pembaca dapat membangun fungsi surjektif dari data ke himpunan label dan menunjukkan bahwa prapeta label membentuk partisi.</p>
<h4>Poin bahasan</h4><ul><li>Fungsi total memberi tepat satu keluaran untuk setiap unsur domain.</li><li>Surjektivitas berarti setiap label memiliki sekurang-kurangnya satu prapeta.</li><li>Prapeta label membentuk bagian-bagian takkosong yang saling lepas dan mencakup domain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk fungsi surjektif $f:A\to B$, tetapkan $A_b=\{a\in A:f(a)=b\}$ untuk setiap $b\in B$. Relasi $a\sim a'$ jika $f(a)=f(a')$ ekuivalen, dan himpunan $A_b$ adalah kelas-kelasnya (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan domain $A$, label $B$, dan aturan tunggal $f$; kemudian hitung setiap prapeta $A_b$. Verifikasi $A_b\ne\varnothing$ untuk semua $b\in B$, $\bigcup_{b\in B}A_b=A$, dan $A_b\cap A_c=\varnothing$ jika $b\ne c$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $A=\{1,2,3,4\}$, $B=\{\text{genap},\text{ganjil}\}$, dan $f(n)$ adalah paritas $n$, diperoleh $A_{\text{genap}}=\{2,4\}$ serta $A_{\text{ganjil}}=\{1,3\}$; kedua label terpakai, jadi $f$ surjektif. Latihan: tetapkan $A=\{a,b,c,d,e\}$ dan $B=\{X,Y\}$, berikan aturan nilai fungsi yang membuat ukuran prapeta masing-masing 2 dan 3, lalu buktikan surjektivitas dan partisinya.</p>
<h4>Batas Cakupan</h4><p>Surjektivitas bergantung pada kodomain yang dinyatakan; subbab ini tidak membahas fungsi injektif atau bijeksi secara mendalam.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah konsep fungsi dan prapeta; konstruksi ini merangkum hubungan antara partisi dan relasi ekuivalen (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Mengira setiap fungsi $A\to B$ otomatis surjektif, padahal label yang tidak pernah menjadi keluaran membuat fungsi tidak surjektif.</p>
</details>
<details>
<summary><h3>F. Audit inkonsistensi bila aturan pengelompokan memicu tumpang tindih kelas</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengaudit aturan ketika satu data memenuhi lebih dari satu kategori. Tumpang tindih dapat menandakan bahwa kategori bukan kelas-kelas dari satu relasi ekuivalen, atau bahwa yang dimaksud sebenarnya adalah label majemuk, prioritas, atau klasifikasi bertingkat.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan unsur yang masuk ke beberapa kategori dan mengusulkan perbaikan aturan yang menghasilkan partisi bila partisi memang dibutuhkan.</p>
<h4>Poin bahasan</h4><ul><li>Uji irisan pasangan kategori dan jumlah keanggotaan setiap data.</li><li>Bedakan relasi “memenuhi beberapa kriteria” dari relasi ekuivalensi.</li><li>Pilih perbaikan yang eksplisit: kriteria saling lepas, aturan prioritas, atau label gabungan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kategori $B_1,\ldots,B_n\subseteq A$, unsur $x$ menyebabkan tumpang tindih jika terdapat $i\ne j$ dengan $x\in B_i\cap B_j$. Jika kategori dimaksudkan sebagai kelas ekuivalensi, kelas yang berbeda harus saling lepas (Stanford CS103, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $m(x)=\sum_{i=1}^{n}\mathbf{1}_{B_i}(x)$ untuk setiap $x\in A$: nilai $m(x)>1$ menandai tumpang tindih dan $m(x)=0$ menandai data yang tidak tercakup. Catat aturan penyebabnya, lalu revisi kriteria dan ulangi pengujian hingga $m(x)=1$ untuk semua data jika sasaran sistem adalah partisi.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{1,2,3\}$, $B_1=\{1,2\}$, dan $B_2=\{2,3\}$. Unsur 2 memiliki $m(2)=2$, sehingga kategori tumpang tindih; unsur 1 dan 3 masing-masing memiliki nilai 1. Latihan: untuk $A=\{a,b,c,d\}$ dan kategori $\{a,b\}$, $\{b,c\}$, $\{d\}$, hitung $m(x)$ untuk semua unsur dan berikan satu perubahan aturan yang menghasilkan partisi.</p>
<h4>Batas Cakupan</h4><p>Audit ini tidak menentukan kebijakan bisnis yang tepat ketika tumpang tindih memang diizinkan, seperti banyak tag untuk satu data.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi partisi pada Subbab B; hasil audit dapat memperbaiki pemodelan fungsi pada Subbab E (Stanford CS103, 2012).</p>
<h4>Kesalahan umum</h4><p>Menghapus salah satu keanggotaan secara sewenang-wenang tanpa mengubah atau mendokumentasikan aturan yang menyebabkan tumpang tindih.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita pengelompokan siswa dan prasyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menerjemahkan aturan pengelompokan siswa dan prasyarat mata kuliah menjadi relasi, lalu menentukan apakah relasi tersebut membentuk partisi atau urutan parsial. Pembahasan dibatasi pada model diskret dan pemeriksaan konsistensi, bukan penyusunan jadwal kampus secara menyeluruh. Rujukan pengantar relasi: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Membaca aturan penempatan kelompok belajar dan prasyarat mata kuliah</h3></summary>
<p><strong>Brief:</strong> Soal cerita harus diubah menjadi himpunan objek dan aturan relasi yang jelas sebelum perhitungan dilakukan. Untuk kelompok belajar, objeknya dapat berupa siswa; untuk prasyarat, objeknya berupa mata kuliah. Bedakan kalimat “berada pada kelompok yang sama” dari “harus diselesaikan lebih dahulu”, sebab keduanya menghasilkan jenis hubungan yang berbeda. Rosen (2019) membahas relasi sebagai himpunan pasangan terurut, sedangkan Hammack (2018) menekankan pentingnya menyatakan objek dan asumsi secara eksplisit dalam pembuktian.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi himpunan objek, aturan relasi, serta arah hubungan dari sedikitnya dua aturan dalam soal cerita.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan semesta yang dibahas, misalnya seluruh siswa terdaftar atau seluruh mata kuliah dalam program.</li><li>Ubah aturan verbal menjadi pasangan terurut; tuliskan arti setiap komponen pasangan dan arah pembacaannya.</li><li>Catat batas konteks, seperti periode jadwal, ketersediaan kelompok, dan apakah aturan prasyarat menyebut prasyarat langsung atau juga prasyarat tidak langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi dari himpunan $X$ ke himpunan $Y$ adalah himpunan bagian dari $X\times Y$; relasi pada $X$ adalah himpunan bagian dari $X\times X$. Notasi $xRy$ berarti pasangan $(x,y)$ memenuhi aturan yang telah ditetapkan, sehingga maknanya harus dijelaskan pada setiap soal.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dahulu semesta $X$, kemudian rumuskan aturan sebagai predikat $P(x,y)$ dan bentuk $R=\{(x,y)\in X\times X:P(x,y)\}$. Untuk prasyarat, gunakan panah $C\to D$ dengan arti “C harus diambil sebelum D”; jangan membalik arah panah saat membuat diagram.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan siswa $S=\{\text{Ari},\text{Bima},\text{Citra}\}$ dan aturan menyatakan dua siswa masuk kelompok yang sama tepat jika keduanya tersedia pada hari Selasa. Jika Ari dan Bima tersedia pada Selasa, sedangkan Citra tidak, maka pasangan searah yang tercatat antara siswa berbeda ialah $(\text{Ari},\text{Bima})$ dan $(\text{Bima},\text{Ari})$; pasangan refleksif juga tercakup bila aturan “sama kelompok” digunakan. Latihan: untuk mata kuliah $M,L,D$, tuliskan panah jika $M$ dan $L$ masing-masing merupakan prasyarat langsung $D$, lalu jelaskan arti tiap panah.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya menerjemahkan aturan menjadi model relasi; penentuan kelas dan urutan parsial dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4><p>Pemodelan relasi menjadi prasyarat untuk menguji sifat ekuivalensi dan urutan parsial pada subbab B, sejalan dengan pengantar relasi Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah menafsirkan panah prasyarat sebagai hubungan “sama kelompok” atau menganggap arah panah tidak berpengaruh.</p>
</details>
<details>
<summary><h3>B. Membedakan mana aturan yang membentuk partisi dan mana yang membentuk poset</h3></summary>
<p><strong>Brief:</strong> Partisi muncul ketika hubungan “setara” membagi semesta menjadi kelas-kelas yang saling lepas dan mencakup seluruh semesta. Poset muncul ketika hubungan memenuhi refleksivitas, antisimetrisitas, dan transitivitas; hubungan ini menyatakan keterurutan, bukan kesamaan anggota. Aturan yang tampak masuk akal dalam cerita belum tentu memenuhi sifat-sifat tersebut, sehingga setiap sifat harus diuji. Rosen (2019) dan Stanford CS103 (2012) membahas sifat relasi yang menjadi dasar pembedaan ini.</p>
<h4>Tujuan</h4><p>Pembaca dapat menguji sifat relasi dan mengklasifikasikan satu aturan sebagai relasi ekuivalensi, relasi urutan parsial, atau bukan keduanya.</p>
<h4>Poin bahasan</h4><ul><li>Relasi ekuivalensi harus refleksif, simetris, dan transitif; kelas-kelas ekuivalensinya membentuk partisi.</li><li>Relasi urutan parsial harus refleksif, antisimetris, dan transitif; tidak semua pasangan unsur harus dapat dibandingkan.</li><li>Gunakan makna aturan untuk memilih sifat yang relevan, kemudian periksa setiap sifat pada seluruh semesta, bukan hanya pada beberapa pasangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relasi $\sim$ pada $X$ disebut ekuivalensi jika refleksif, simetris, dan transitif. Relasi $\preceq$ pada $X$ disebut urutan parsial jika refleksif, antisimetris, dan transitif; antisimetris berarti $x\preceq y$ dan $y\preceq x$ mengakibatkan $x=y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk ekuivalensi, periksa $x\sim x$, lalu $x\sim y\Rightarrow y\sim x$, dan $x\sim y\land y\sim z\Rightarrow x\sim z$. Untuk poset, periksa $x\preceq x$, pasangan dua arah hanya mungkin bila unsurnya sama, serta $x\preceq y\land y\preceq z\Rightarrow x\preceq z$.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $X=\{1,2,3,4\}$, relasi “memiliki sisa yang sama saat dibagi 2” membagi himpunan menjadi $\{1,3\}$ dan $\{2,4\}$: relasi ini refleksif, simetris, dan transitif, sehingga menghasilkan partisi. Sebaliknya, relasi “membagi” pada bilangan positif adalah urutan parsial: jika $a\mid b$ dan $b\mid a$, maka $a=b$. Latihan: uji apakah relasi “lebih kecil atau sama dengan” pada $\{1,2,3\}$ merupakan ekuivalensi, poset, keduanya, atau bukan keduanya; sebutkan sifat yang gagal.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas urutan total atau pembuktian formal seluruh hukum relasi; fokusnya ialah pembedaan partisi dan poset.</p>
<h4>Keterkaitan</h4><p>Hasil klasifikasi menentukan apakah soal dilanjutkan dengan kelas ekuivalensi atau diagram Hasse pada subbab C, sesuai pembahasan relasi Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menyamakan antisimetris dengan tidak simetris adalah keliru: antisimetris hanya membatasi pasangan dua arah pada unsur yang sama.</p>
</details>
<details>
<summary><h3>C. Membentuk kelas ekuivalen siswa atau diagram Hasse prasyarat</h3></summary>
<p><strong>Brief:</strong> Setelah jenis relasi dikenali, representasi yang dipilih harus sesuai dengan strukturnya. Kelas ekuivalensi merangkum anggota yang saling setara, sedangkan diagram Hasse merangkum hubungan keterurutan dengan menghilangkan panah refleksif dan hubungan yang sudah tersirat oleh transitivitas. Keduanya membantu membaca struktur, tetapi tidak dapat saling menggantikan. Hammack (2018) membahas penggunaan definisi dan argumen relasi; Rosen (2019) menguraikan kelas ekuivalensi dan diagram untuk urutan.</p>
<h4>Tujuan</h4><p>Pembaca dapat membentuk seluruh kelas ekuivalensi dari aturan siswa atau menggambar diagram Hasse dari prasyarat mata kuliah yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Kelas ekuivalensi $[x]$ memuat semua anggota semesta yang berelasi dengan $x$.</li><li>Kelas-kelas berbeda tidak beririsan dan gabungannya sama dengan semesta jika relasinya ekuivalensi.</li><li>Pada diagram Hasse, letakkan unsur yang lebih awal di bawah unsur yang bergantung padanya; tampilkan hanya hubungan penutup, bukan semua akibat transitif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelas ekuivalensi $x$ adalah $[x]=\{y\in X:y\sim x\}$. Dalam poset, $y$ menutupi $x$ jika $x\prec y$ dan tidak ada $z$ berbeda yang memenuhi $x\prec z\prec y$; garis Hasse menghubungkan pasangan yang saling menutupi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kelas, pilih satu wakil, kumpulkan semua unsur yang setara dengannya, lalu ulangi pada unsur yang belum tercakup. Untuk Hasse, catat relasi prasyarat, tambahkan konsekuensi transitif saat menguji urutan, lalu hapus pasangan refleksif dan panah yang dapat disimpulkan melalui lintasan.</p>
<h4>Contoh &amp; latihan</h4><p>Enam siswa terbagi berdasarkan hari kelompok: Ari, Bima, dan Citra tersedia Senin; Dina dan Eka tersedia Rabu; Fajar tersedia Jumat. Relasi “memiliki hari kelompok yang sama” menghasilkan kelas $\{\text{Ari},\text{Bima},\text{Citra}\}$, $\{\text{Dina},\text{Eka}\}$, dan $\{\text{Fajar}\}$, yang saling lepas dan berjumlah enam siswa. Untuk mata kuliah, jika $M\to D$, $L\to D$, dan $D\to A$, diagram Hasse memuat tiga garis tersebut; hubungan $M\prec A$ dan $L\prec A$ tersirat oleh lintasan. Latihan: gambar diagram Hasse bila $P\to Q$, $P\to R$, dan $Q\to T$, tanpa menambahkan garis transitif $P\to T$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas representasi hingga yang sederhana dan tidak mencakup algoritme penggambaran graf atau poset tak hingga.</p>
<h4>Keterkaitan</h4><p>Kelas dan diagram yang terbentuk menjadi bahan pemeriksaan konflik pada subbab D; konsep kelas dan Hasse merujuk pada Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menambahkan garis $M\to A$ sebagai garis Hasse meskipun sudah ada lintasan $M\to D\to A$ membuat diagram memuat hubungan transitif yang seharusnya dihilangkan.</p>
</details>
<details>
<summary><h3>D. Memeriksa konflik syarat dan menguji konsistensi urutan belajar</h3></summary>
<p><strong>Brief:</strong> Aturan yang dikumpulkan dari beberapa sumber dapat saling bertentangan atau mengandung hubungan yang mustahil. Pada pengelompokan, konflik dapat berupa siswa yang diwajibkan berada dalam dua kelompok berbeda sekaligus, padahal setiap siswa hanya boleh masuk satu kelompok pada periode yang sama. Pada prasyarat, siklus ketat menunjukkan bahwa suatu mata kuliah harus mendahului dirinya sendiri melalui rangkaian syarat. Pemeriksaan ini harus membedakan siklus pada urutan ketat dari refleksivitas yang memang diizinkan pada urutan parsial. Stanford CS103 (2012) dan Bloch (2011) memberi dasar untuk menalar sifat relasi dan konsistensi definisi.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan konflik pengelompokan atau siklus prasyarat dan menjelaskan akibatnya terhadap kelayakan jadwal.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah setiap siswa ditempatkan tepat satu kali dalam partisi untuk periode dan aturan yang sama.</li><li>Periksa apakah relasi prasyarat memenuhi sifat poset, terutama antisimetrisitas dan transitivitas.</li><li>Bedakan prasyarat langsung dari prasyarat tak langsung; jalur berantai tidak perlu ditulis ulang sebagai syarat langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan ketat $x\prec y$ berarti $x\preceq y$ dan $x\ne y$. Siklus ketat ialah rangkaian $x_1\prec x_2\prec\cdots\prec x_n\prec x_1$; siklus semacam itu bertentangan dengan sifat antisimetris dan transitivitas urutan parsial.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk siswa, bandingkan daftar keanggotaan dengan kelas-kelas yang saling lepas dan gabungannya harus tepat sama dengan semesta. Untuk prasyarat, telusuri panah dari setiap mata kuliah; jika suatu lintasan berarah kembali ke mata kuliah asal, tandai konflik dan cari aturan yang membentuk siklus sebelum menyusun urutan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika $M\to D$, $D\to A$, dan kemudian tercatat $A\to M$, terdapat siklus $M\to D\to A\to M$. Maka relasi prasyarat ketat itu tidak dapat menjadi urutan parsial yang konsisten dan tidak ada jadwal belajar yang memenuhi ketiga syarat tersebut. Latihan: periksa aturan $P\to Q$, $Q\to R$, dan $P\to R$; tentukan apakah ada siklus dan apakah aturan ketiga menimbulkan konflik.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menguji konsistensi logis aturan, bukan memutuskan aturan administratif mana yang harus diubah oleh institusi.</p>
<h4>Keterkaitan</h4><p>Aturan yang lolos pemeriksaan dapat dipakai untuk menyusun hasil akhir pada subbab E; pemeriksaan sifat relasi sejalan dengan Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Menganggap lintasan $M\to D\to A$ sebagai konflik adalah keliru karena lintasan itu menyatakan urutan yang konsisten, bukan siklus.</p>
</details>
<details>
<summary><h3>E. Menyimpulkan jadwal kelompok dan urutan pengambilan mata kuliah yang sah</h3></summary>
<p><strong>Brief:</strong> Kesimpulan akhir harus menyatakan kelompok yang diperoleh atau urutan mata kuliah yang memenuhi semua relasi prasyarat, bukan sekadar mengulang daftar aturan. Untuk kelas ekuivalensi, pastikan setiap siswa muncul tepat dalam satu kelas. Untuk prasyarat, pastikan setiap mata kuliah ditempatkan setelah seluruh pendahulunya; mata kuliah yang tidak saling dibandingkan dapat memiliki lebih dari satu urutan sah. Rosen (2019) membahas urutan parsial, sedangkan Hammack (2018) mendukung penyajian kesimpulan yang disertai alasan dari definisi.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyajikan partisi siswa dan sedikitnya satu urutan pengambilan mata kuliah yang memenuhi semua prasyarat yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Laporkan kelas sebagai himpunan yang saling lepas dan mencakup seluruh siswa dalam semesta.</li><li>Untuk urutan mata kuliah, tuliskan mata kuliah prasyarat sebelum mata kuliah yang bergantung padanya.</li><li>Jika beberapa mata kuliah tidak saling terikat, nyatakan bahwa urutannya dapat dipertukarkan selama syarat lain tetap terpenuhi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Urutan linear yang sesuai dengan poset menempatkan $x$ sebelum $y$ setiap kali $x\prec y$. Urutan tersebut dapat memuat pasangan yang tidak dibandingkan dalam poset, sebab penyusunan jadwal linear boleh memilih salah satu urutan di antara pasangan itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih mata kuliah yang tidak memiliki prasyarat tersisa, letakkan berikutnya dalam urutan, lalu hapus kontribusinya dari daftar prasyarat yang belum dipenuhi dan ulangi. Untuk kelompok, verifikasi bahwa gabungan kelas sama dengan $S$ dan irisan dua kelas berbeda kosong.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan prasyarat $M\to D$, $L\to D$, dan $D\to A$, urutan $M,L,D,A$ sah: $M$ dan $L$ selesai sebelum $D$, lalu $D$ sebelum $A$. Urutan $L,M,D,A$ juga sah karena tidak ada aturan yang menentukan urutan antara $M$ dan $L$. Sebaliknya, $M,D,L,A$ tidak sah karena $L$ belum diambil sebelum $D$. Latihan: berikan dua urutan sah untuk $P\to Q$, $P\to R$, dan $Q\to T$, lalu jelaskan mengapa $T$ tidak dapat mendahului $Q$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menghasilkan satu atau beberapa urutan yang memenuhi prasyarat, tetapi tidak mengoptimalkan beban kredit, ketersediaan kelas, atau batas waktu kelulusan.</p>
<h4>Keterkaitan</h4><p>Kesimpulan menggabungkan pemodelan pada subbab A, klasifikasi pada B, representasi pada C, dan pemeriksaan konsistensi pada D; rujukan urutan parsial ialah Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Memilih satu urutan sah lalu menyatakan bahwa urutan itu satu-satunya kemungkinan adalah keliru jika terdapat mata kuliah yang tidak saling dibandingkan.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus klasifikasi dan pengelompokan barang gudang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan klasifikasi SKU, pembentukan partisi rak, dan pengurutan parsial untuk membantu audit skema gudang. Contoh berfokus pada aturan matematis; kelayakan operasional tetap harus mengikuti batas beban rak dan prosedur keselamatan setempat. Landasan relasi dan partisi dapat ditinjau pada <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h3>A. Membaca kriteria kode SKU, kategori berat, dan prioritas pengiriman</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara membaca data SKU secara konsisten sebelum barang dikelompokkan. Kode SKU dipakai sebagai identitas barang, sedangkan kategori berat dan prioritas pengiriman diperlakukan sebagai atribut yang harus dicatat terpisah agar tidak tertukar dengan identitas.</p>
<h4>Tujuan</h4><p>Peserta dapat menguraikan kode dan atribut sedikitnya enam SKU ke dalam tabel identitas, kategori berat, dan prioritas tanpa salah menafsirkan satu pun nilai.</p>
<h4>Poin bahasan</h4><ul><li>SKU adalah kunci identifikasi; kesamaan kode menunjukkan catatan yang merujuk pada barang yang sama, bukan otomatis kesamaan kategori.</li><li>Aturan kategori berat harus menetapkan batas interval secara tidak ambigu, misalnya ringan untuk $0&lt;m&lt;5$ kg, sedang untuk $5\leq m&lt;20$ kg, dan berat untuk $m\geq20$ kg.</li><li>Prioritas pengiriman merupakan atribut operasional tersendiri, misalnya tingkat 1, 2, atau 3; nilainya tidak dapat disimpulkan hanya dari berat barang.</li><li>Format kode seperti KAT-045-L dapat dibaca menurut kamus kode yang ditetapkan gudang, tetapi setiap bagian kode perlu dicocokkan dengan spesifikasi resmi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $U$ adalah himpunan SKU aktif dan setiap $x\in U$ memiliki atribut berat $m(x)$, kategori barang $c(x)$, serta prioritas pengiriman $p(x)$. Fungsi klasifikasi berat $w:U\to\{R,S,B\}$ ditetapkan oleh interval yang saling lepas dan mencakup seluruh berat positif yang diterima gudang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap SKU, catat kode, satuan berat, nilai $m(x)$, hasil $w(x)$, dan nilai $p(x)$; kemudian periksa batas interval sebelum memasukkan barang ke kelasnya. Dengan aturan di atas, $m=5$ kg masuk kelas sedang dan $m=20$ kg masuk kelas berat, sehingga batas tidak dihitung dua kali.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: SKU KOT-021 bermassa 4,2 kg, SKU GEL-114 bermassa 5 kg, dan SKU MES-008 bermassa 24 kg masing-masing memperoleh kelas ringan, sedang, dan berat; jika prioritas pengirimannya berturut-turut 2, 1, dan 3, nilai prioritas tidak mengubah kelas beratnya. Latihan: klasifikasikan SKU A bermassa 4,99 kg, B bermassa 19,99 kg, dan C bermassa 20 kg, lalu tuliskan satu alasan mengapa prioritas pengiriman harus dicatat terpisah.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan format universal SKU maupun kebijakan tarif pengiriman; perancangan kode dapat diperdalam pada materi sistem informasi inventaris.</p>
<h4>Keterkaitan</h4><p>Pembacaan atribut menjadi prasyarat pembentukan relasi ekuivalen pada subbab B dan sejalan dengan pengenalan relasi sebagai himpunan pasangan pada Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menganggap angka pada SKU sebagai berat atau prioritas tanpa memeriksa kamus kode dan satuan yang berlaku.</p>
</details>
<details>
<summary><h3>B. Merancang partisi rak penyimpanan berdasarkan relasi ekuivalen kategori</h3></summary>
<p><strong>Brief:</strong> Pengelompokan rak dimodelkan dengan relasi ekuivalen agar barang yang memenuhi kriteria sama berada dalam blok klasifikasi yang sama. Kriteria harus dinyatakan sebelum blok dibuat; tanpa kriteria yang jelas, pembagian rak berisiko bergantung pada penilaian yang berubah-ubah.</p>
<h4>Tujuan</h4><p>Peserta dapat mendefinisikan relasi ekuivalen pada himpunan SKU dan menyusun seluruh kelas ekuivalennya sebagai partisi yang mencakup setiap SKU tepat satu kali.</p>
<h4>Poin bahasan</h4><ul><li>Relasi “berkategori sama” berarti dua SKU memiliki nilai kategori yang sama menurut kamus barang yang disepakati.</li><li>Relasi dapat diperketat dengan menyertakan kelas berat, misalnya kesamaan pasangan kategori dan kelas berat.</li><li>Kelas ekuivalen suatu SKU berisi semua SKU yang berelasi dengannya; SKU dengan kriteria berbeda tidak boleh dimasukkan ke kelas tersebut.</li><li>Nama atau lokasi rak dapat ditautkan ke kelas, tetapi label lokasi bukan pengganti definisi matematis kelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada himpunan SKU $U$, definisikan $x\sim y$ jika dan hanya jika $c(x)=c(y)$ dan $w(x)=w(y)$. Relasi ini refleksif, simetris, dan transitif karena kesamaan pasangan atribut memiliki ketiga sifat tersebut; kelas $[x]=\{y\in U:y\sim x\}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun tabel pasangan $(c(x),w(x))$, kelompokkan SKU dengan pasangan identik, lalu beri tiap kelompok satu label rak. Untuk memeriksa rancangan, pastikan dua SKU dalam satu kelas memiliki pasangan atribut sama dan setiap SKU muncul pada tepat satu kelas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: ambil $U=\{a,b,c,d,e\}$ dengan atribut berturut-turut: $a=(alat, ringan)$, $b=(alat, ringan)$, $c=(alat, berat)$, $d=(tekstil, ringan)$, dan $e=(tekstil, ringan)$. Kelasnya ialah $\{a,b\}$, $\{c\}$, dan $\{d,e\}$; ketiganya tidak kosong, saling lepas, dan gabungannya $U$. Latihan: untuk enam SKU dengan pasangan atribut (pangan, ringan), (pangan, ringan), (pangan, sedang), (kimia, sedang), (kimia, sedang), dan (tekstil, berat), tuliskan semua kelas ekuivalen serta jumlah rak minimum jika satu kelas ditempatkan pada satu rak.</p>
<h4>Batas Cakupan</h4><p>Model ini menganggap atribut kategori dan berat sudah tervalidasi serta tidak membahas kendala kapasitas, kompatibilitas bahan, atau pemisahan barang berbahaya.</p>
<h4>Keterkaitan</h4><p>Subbab A menyediakan atribut yang dibandingkan, sedangkan konsep kelas ekuivalen dan partisi menjadi dasar pemeriksaan pada subbab D (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menyamakan “berada pada rak yang sama” dengan relasi ekuivalen tanpa lebih dahulu memastikan kriteria kategori dan beratnya konsisten.</p>
</details>
<details>
<summary><h3>C. Menyusun urutan parsial prioritas penumpukan barang berdasarkan dimensi/berat</h3></summary>
<p><strong>Brief:</strong> Urutan parsial dapat membantu menyaring pasangan profil barang yang memiliki hubungan dominasi atribut, tetapi tidak otomatis menyatakan bahwa satu barang aman ditumpuk di atas barang lain. Keputusan penumpukan tetap memerlukan pemeriksaan batas beban, kestabilan, kemasan, dan petunjuk keselamatan.</p>
<h4>Tujuan</h4><p>Peserta dapat membentuk relasi urutan parsial pada himpunan profil barang dan mengidentifikasi pasangan yang dapat dibandingkan maupun yang tidak dapat dibandingkan.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan profil terukur, misalnya panjang, lebar, dan massa, dengan satuan yang seragam.</li><li>Definisikan dominasi komponen demi komponen agar arah relasi memiliki arti yang eksplisit.</li><li>Profil yang lebih kecil atau sama pada semua komponen berada di bawah profil yang lain menurut relasi yang dipilih; arti ini adalah urutan matematis, bukan instruksi susun fisik.</li><li>Dua profil dapat tidak terbandingkan jika satu profil lebih besar pada satu komponen tetapi lebih kecil pada komponen lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil himpunan profil berbeda $P\subseteq\mathbb{R}_{\geq0}^3$, dengan profil $u=(l_u,w_u,m_u)$. Definisikan $u\preceq v$ jika $l_u\leq l_v$, $w_u\leq w_v$, dan $m_u\leq m_v$; pada profil, relasi ini refleksif, antisimetris, dan transitif.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap pasangan profil pada ketiga komponen: relasi berlaku hanya jika seluruh pertidaksamaan searah terpenuhi. Untuk profil berbeda, jika $u\preceq v$ dan $v\preceq u$, semua komponennya harus sama, sehingga profilnya identik; karena itu antisimetris berlaku pada himpunan profil berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: misalkan $a=(20,10,4)$, $b=(25,12,6)$, dan $c=(18,14,5)$, dengan panjang dan lebar dalam cm serta massa dalam kg. Maka $a\preceq b$ karena $20\leq25$, $10\leq12$, dan $4\leq6$; $a$ dan $c$ tidak terbandingkan karena $20&gt;18$, sedangkan $10&lt;14$ dan $4&lt;5$. Latihan: tentukan relasi antara $d=(30,20,8)$ dan $e=(30,20,10)$ serta antara $b$ dan $c$, dengan memeriksa ketiga komponen satu per satu.</p>
<h4>Batas Cakupan</h4><p>Urutan ini hanya membandingkan profil numerik dan bukan model rekayasa kestabilan tumpukan; analisis beban dan keselamatan berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Data berat dari subbab A dapat digabungkan dengan dimensi untuk membangun profil, lalu sifat relasinya diperiksa bersama konsep urutan parsial pada Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa $u\preceq v$ berarti $u$ pasti aman diletakkan di atas $v$, karena relasi ini hanya menyatakan perbandingan atribut yang telah didefinisikan.</p>
</details>
<details>
<summary><h3>D. Memeriksa tiga syarat partisi dan sifat antisimetris pada skema gudang</h3></summary>
<p><strong>Brief:</strong> Audit matematis perlu membedakan pemeriksaan partisi dari pemeriksaan urutan parsial. Partisi menguji kelengkapan dan ketaktertumpangtindihan blok, sedangkan antisimetris menguji apakah dua elemen yang saling berelasi harus sama dalam domain yang dipakai.</p>
<h4>Tujuan</h4><p>Peserta dapat memeriksa tiga syarat partisi pada daftar blok rak dan menguji antisimetris relasi dominasi profil dengan bukti berbasis definisi.</p>
<h4>Poin bahasan</h4><ul><li>Setiap blok partisi harus tidak kosong.</li><li>Setiap dua blok yang berbeda harus saling lepas.</li><li>Gabungan seluruh blok harus sama dengan himpunan SKU yang diaudit.</li><li>Antisimetris berbeda dari simetris: syaratnya adalah jika $xRy$ dan $yRx$, maka $x=y$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kumpulan $\mathcal{P}=\{B_1,\ldots,B_k\}$ merupakan partisi $U$ jika setiap $B_i\neq\varnothing$, $B_i\cap B_j=\varnothing$ untuk $i\neq j$, dan $\bigcup_{i=1}^{k}B_i=U$. Relasi $R$ antisimetris pada $P$ jika untuk setiap $x,y\in P$, kondisi $xRy$ dan $yRx$ mengakibatkan $x=y$.</p>
<h4>Rumus &amp; prosedur</h4><p>Audit partisi dilakukan dengan tiga pemeriksaan berurutan: cari blok kosong, cari SKU yang muncul pada lebih dari satu blok, lalu hitung gabungan blok dan bandingkan dengan daftar SKU aktif. Untuk antisimetris, ambil pasangan yang memenuhi kedua arah relasi dan tunjukkan bahwa semua komponen profilnya sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika $U=\{a,b,c,d\}$ dan blok rak ialah $B_1=\{a,b\}$, $B_2=\{c\}$, dan $B_3=\{d\}$, semua blok tidak kosong, irisan tiap pasangan kosong, dan gabungannya $U$, sehingga merupakan partisi. Untuk profil $u=(2,3,4)$ dan $v=(2,3,5)$ berlaku $u\preceq v$ tetapi tidak $v\preceq u$; bila kedua arah berlaku pada relasi komponen, ketiga koordinat harus sama. Latihan: audit $\{\{a,b\},\{b,c\},\{d\}\}$ terhadap $U=\{a,b,c,d\}$, sebutkan syarat yang gagal, lalu jelaskan mengapa kesamaan dua profil diperlukan untuk antisimetris.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini menguji konsistensi himpunan dan relasi, bukan kebenaran data sumber, ketepatan label fisik, atau kepatuhan gudang terhadap standar keselamatan.</p>
<h4>Keterkaitan</h4><p>Partisi yang diuji berasal dari rancangan subbab B dan urutan profil dari subbab C; pembuktian sifat relasi dapat diperdalam melalui Stanford CS103 (2012).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menganggap gabungan blok sama dengan $U$ sudah cukup, padahal blok yang bertumpang tindih tetap menggagalkan syarat partisi.</p>
</details>
<details>
<summary><h3>E. Ringkasan laporan audit klasifikasi barang tanpa tumpang tindih atau celah</h3></summary>
<p><strong>Brief:</strong> Laporan audit merangkum definisi klasifikasi, cakupan SKU, hasil pemeriksaan partisi, dan temuan urutan parsial dalam format yang dapat ditelusuri. Kesimpulan “tanpa tumpang tindih atau celah” hanya sah jika data sumber dan daftar SKU yang menjadi semesta audit sudah ditetapkan.</p>
<h4>Tujuan</h4><p>Peserta dapat menyusun laporan ringkas yang memuat semesta SKU, aturan relasi, hasil tiga pemeriksaan partisi, dan tindak lanjut atas setiap ketidaksesuaian.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan tanggal atau versi daftar SKU, definisi atribut, satuan, serta aturan batas kategori yang dipakai.</li><li>Laporkan nama blok, jumlah SKU per blok, SKU ganda, dan SKU yang belum teralokasi.</li><li>Sajikan hasil pemeriksaan partisi secara terpisah: blok tidak kosong, blok saling lepas, dan gabungan sama dengan semesta.</li><li>Catat relasi urutan parsial sebagai hasil perbandingan profil, bukan sebagai persetujuan otomatis atas metode penumpukan fisik.</li><li>Setiap temuan harus memiliki bukti berupa kode SKU atau pasangan profil dan tindak lanjut yang dapat diverifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $U$ adalah daftar SKU yang disahkan untuk satu audit dan $\mathcal{P}$ adalah kumpulan blok klasifikasi hasil pemeriksaan. Audit partisi dinyatakan lulus jika setiap blok tidak kosong, semua blok berbeda saling lepas, dan $\bigcup\mathcal{P}=U$.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah kemunculan setiap SKU pada seluruh blok: nilainya harus tepat satu untuk setiap $x\in U$ dan nol untuk kode di luar $U$. Rekapitulasi jumlah anggota juga harus memenuhi $\sum_{B\in\mathcal{P}}|B|=|U|$ setelah ketaktertumpangtindihan dan cakupan penuh dikonfirmasi; kesamaan jumlah saja tidak menggantikan dua pemeriksaan tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk $U=\{A,B,C,D,E\}$ dengan blok rak $\{A,B\}$, $\{C\}$, dan $\{D,E\}$, jumlah anggota ialah $2+1+2=5$, setiap SKU muncul sekali, dan gabungan blok sama dengan $U$, sehingga partisi lulus. Jika daftar inventaris ternyata memuat SKU F yang tidak tercantum pada blok mana pun, laporan harus menyatakan cakupan gagal dan mencatat F sebagai belum teralokasi, bukan menyebut skema lulus. Latihan: buat laporan empat butir untuk $U=\{p,q,r,s\}$ dan blok $\{p,q\}$, $\{r\}$, $\{s\}$; sertakan hasil tiap syarat partisi dan satu bukti antisimetris untuk dua profil yang Anda definisikan secara eksplisit.</p>
<h4>Batas Cakupan</h4><p>Format ini tidak menggantikan audit fisik, verifikasi timbangan, atau pengesahan petugas yang bertanggung jawab atas lokasi penyimpanan.</p>
<h4>Keterkaitan</h4><p>Laporan menggabungkan pembacaan atribut dari subbab A, kelas ekuivalen dari subbab B, dan pemeriksaan partisi serta antisimetris dari subbab C dan D (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan audit lulus hanya karena total jumlah anggota blok sama dengan jumlah SKU, sebab satu SKU ganda dapat menutupi SKU lain yang hilang.</p>
</details>
</details>