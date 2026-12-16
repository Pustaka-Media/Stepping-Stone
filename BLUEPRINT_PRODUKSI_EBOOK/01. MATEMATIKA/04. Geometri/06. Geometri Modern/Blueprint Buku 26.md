<h1>Geometri Komputasi</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Buku "Geometri Komputasi" membahas representasi data, predikat geometris eksak, serta algoritme komputasi pada bidang dan ruang dasar, meliputi representasi titik dan vektor dalam program, operasi vektor geometris, hasil kali silang dan uji orientasi, luas poligon dengan rumus shoelace, uji titik di dalam poligon (ray casting), selubung cembung (convex hull), algoritme sapuan garis (sweep line), jarak titik ke segmen, perpotongan dua segmen, pemotongan poligon (Sutherland-Hodgman), triangulasi poligon, graf dan mesh dua dimensi (DCEL/half-edge), transformasi grafik komputer, proyeksi 3D ke layar dan kedalaman tampak (z-buffer), kurva Bezier (De Casteljau), pengujian tabrakan kotak pembatas (AABB), studi kasus penempatan label peta digital, serta proyek mini pemrograman pola geometris. Buku-buku lain dalam kelompok 06. Geometri Modern, yakni Buku 22 (Geometri Non-Euclid Pengenalan), Buku 23 (Geometri Projektif), Buku 24 (Geometri Fraktal dan Topologi Awal), dan Buku 25 (Geometri Transformasi Lanjut), membahas pokoknya masing-masing dan tidak diulang di sini.</p>

<details>
<summary><h2>Bab 1: Titik dan vektor dalam program</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada representasi titik dua dimensi dan operasi vektor dasar yang diperlukan untuk menulis program geometri. Belum dibahas predikat geometri yang tangguh terhadap galat numerik, struktur data spasial, maupun algoritme tingkat lanjut.</p>

<details>
<summary><h3>A. Menyimpan titik sebagai pasangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan representasi titik sebagai dua koordinat dan aturan dasar untuk membaca serta menyimpannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Setelah mempelajari bagian ini, pembaca dapat menyatakan titik pada bidang sebagai pasangan koordinat, membedakan titik dari bilangan koordinatnya, dan memilih representasi data yang sesuai untuk contoh program sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik $P$ pada bidang dinyatakan dengan koordinat $(x,y)$ terhadap sistem koordinat yang telah ditentukan.</li>
<li>Dalam program, koordinat disimpan sebagai dua nilai, misalnya dua komponen objek, dua elemen larik, atau dua variabel.</li>
<li>Urutan komponen penting: $(x,y)$ tidak sama dengan $(y,x)$ kecuali koordinatnya kebetulan sama.</li>
<li>Koordinat dapat berupa bilangan bulat atau bilangan pecahan, bergantung pada masukan dan kebutuhan perhitungan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan huruf kapital untuk menamai titik dan huruf kecil untuk koordinatnya: $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$. Sebagai contoh, $P=(3,2)$ berarti absis $P$ adalah $3$ dan ordinatnya $2$. Pasangan itu menyatakan lokasi terhadap sumbu dan satuan yang dipakai, bukan panjang atau arah. Dalam program, representasi konseptualnya dapat ditulis sebagai <code>Point(x, y)</code>; nama tipe tersebut hanya notasi penjelas, bukan persyaratan bahasa pemrograman tertentu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membaca titik, ambil komponen pertama sebagai $x$ dan komponen kedua sebagai $y$. Untuk membentuk titik dari masukan $a$ dan $b$, simpan pasangan terurut $P=(a,b)$. Jika titik disimpan dalam larik, tetapkan satu konvensi, misalnya indeks $0$ untuk $x$ dan indeks $1$ untuk $y$, lalu gunakan konvensi itu secara konsisten. Mengakses atau menyalin satu titik memerlukan waktu $O(1)$ dan ruang $O(1)$ untuk representasi tetap dua koordinat.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Simpan titik $A=(-2,5)$ dan baca koordinatnya. Komponen pertama adalah $x_A=-2$ dan komponen kedua adalah $y_A=5$. Jika disimpan sebagai pasangan, nilainya tetap $(-2,5)$, bukan $(5,-2)$. Pembentukan serta pembacaan pasangan memerlukan waktu $O(1)$.</li>
<li><strong>Latihan 1:</strong> Nyatakan titik dengan absis $4$ dan ordinat $-7$ sebagai pasangan terurut, lalu sebutkan nilai masing-masing komponennya.</li>
<li><strong>Latihan 2:</strong> Tuliskan aturan indeks untuk menyimpan titik dua dimensi dalam larik. Jelaskan hasil yang keliru jika program secara tidak sengaja menukar indeks koordinat.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas koordinat homogen, transformasi koordinat, sistem koordinat tiga dimensi, atau cara membaca format berkas. Representasi titik sebagai koordinat merupakan dasar pemodelan geometri komputasi yang dipakai dalam pengolahan objek geometris, sebagaimana konteks umum pada de Berg et al. (2008) dan Mount (2007).</p>
<h4>Keterkaitan</h4>
<p>Pasangan koordinat menjadi masukan untuk membentuk vektor pada Subbab B. Konvensi penyimpanan yang konsisten juga diperlukan agar operasi pada Subbab C menghasilkan koordinat yang benar.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menukar $x$ dan $y$, mencampurkan koordinat dari sistem atau satuan berbeda, serta menganggap pasangan koordinat sebagai vektor tanpa menyebut titik pangkalnya. Periksa urutan komponen ketika data dibaca, disimpan, dan dicetak.</p>
</details>

<details>
<summary><h3>B. Vektor sebagai selisih titik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membangun vektor dari dua titik dengan mengurangkan koordinat titik pangkal dari koordinat titik ujung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung komponen vektor dari dua titik, menerangkan arah vektor relatif terhadap urutan titik, serta membedakan lokasi titik dari perpindahan vektor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Vektor dari $P$ menuju $Q$ ditulis $\overrightarrow{PQ}$.</li>
<li>Komponen vektor diperoleh dengan mengurangkan koordinat $P$ dari koordinat $Q$.</li>
<li>Membalik urutan titik menghasilkan vektor berlawanan arah.</li>
<li>Vektor nol muncul jika titik pangkal dan titik ujung sama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$, definisikan $\overrightarrow{PQ}=Q-P=(q_x-p_x,\ q_y-p_y)$. Hasilnya adalah pasangan komponen perpindahan, bukan lokasi baru. Contohnya, jika $\overrightarrow{PQ}=(4,-1)$, perpindahan dari $P$ ke $Q$ adalah empat satuan ke arah $x$ positif dan satu satuan ke arah $y$ negatif. Secara umum, $Q-P=-(P-Q)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur untuk menghitung vektor dari $P$ ke $Q$: ambil koordinat $x$ pada $Q$, kurangi koordinat $x$ pada $P$; lakukan hal yang sama untuk $y$; gabungkan hasilnya sebagai pasangan terurut. Jadi, jika $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$, hasilnya $(q_x-p_x,q_y-p_y)$. Dua pengurangan memerlukan waktu $O(1)$ dan ruang tambahan $O(1)$. Rumus ini merupakan operasi koordinat elementer yang digunakan dalam geometri komputasi, bukan pengukuran jarak.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Diberikan $P=(2,-1)$ dan $Q=(7,3)$. Hitung $\overrightarrow{PQ}=(7-2,3-(-1))=(5,4)$. Dengan urutan terbalik, $\overrightarrow{QP}=(2-7,-1-3)=(-5,-4)$, sehingga $\overrightarrow{QP}=-\overrightarrow{PQ}$. Semua komponen diperoleh dengan dua pengurangan, jadi waktunya $O(1)$.</li>
<li><strong>Latihan 1:</strong> Untuk $A=(-3,4)$ dan $B=(1,-2)$, hitung $\overrightarrow{AB}$ dan $\overrightarrow{BA}$. Periksa apakah keduanya saling berlawanan.</li>
<li><strong>Latihan 2:</strong> Berikan dua titik berbeda yang menghasilkan vektor $(0,6)$. Jelaskan arti komponen $x$ yang bernilai nol.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas panjang vektor, sudut, proyeksi, atau operasi hasil kali titik dan hasil kali silang. Pembahasan berfokus pada definisi vektor sebagai selisih koordinat dua titik. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Vektor selisih menjadi masukan bagi penjumlahan, pengurangan, dan perkalian skalar pada Subbab C. Gagasan vektor dan operasi koordinat juga muncul dalam pemodelan kurva, termasuk notasi titik kontrol pada materi kurva Bézier yang diperkenalkan Pomax (2023).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan paling umum ialah menghitung $P-Q$ ketika yang diminta $\overrightarrow{PQ}$, atau menafsirkan pasangan vektor sebagai titik tanpa konteks. Tulis urutan pengurangan secara eksplisit sebelum menghitung.</p>
</details>

<details>
<summary><h3>C. Operasi dasar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan operasi komponen demi komponen yang dipakai dalam penghitungan vektor sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjumlahkan dan mengurangkan vektor, mengalikan vektor dengan skalar, serta menghitung panjang vektor dalam dua dimensi dengan memperhatikan biaya operasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penjumlahan dan pengurangan dilakukan pada komponen yang bersesuaian.</li>
<li>Perkalian skalar mengalikan setiap komponen dengan bilangan yang sama.</li>
<li>Panjang vektor dihitung dari akar jumlah kuadrat komponennya.</li>
<li>Operasi pada vektor dua dimensi berukuran tetap memerlukan waktu konstan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk vektor $u=(u_x,u_y)$ dan $v=(v_x,v_y)$, penjumlahan didefinisikan sebagai $u+v=(u_x+v_x,u_y+v_y)$ dan pengurangan sebagai $u-v=(u_x-v_x,u_y-v_y)$. Untuk skalar $k$, perkalian skalar didefinisikan sebagai $ku=(ku_x,ku_y)$. Panjang atau norma Euclidean adalah $\lVert u\rVert=\sqrt{u_x^2+u_y^2}$. Panjang bernilai tak negatif dan sama dengan nol hanya untuk vektor nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $u+v$, jumlahkan komponen $x$, lalu jumlahkan komponen $y$. Untuk $u-v$, kurangkan komponen yang bersesuaian. Untuk $ku$, kalikan kedua komponen dengan $k$. Untuk panjang, kuadratkan masing-masing komponen, jumlahkan, lalu ambil akar kuadrat. Setiap prosedur memerlukan sejumlah tetap operasi aritmetika, sehingga waktunya $O(1)$ dan ruang tambahan $O(1)$. Jika masukan berupa bilangan pecahan dalam komputer, hasil pembulatan dapat memengaruhi nilai numerik; bahasan tentang penanganan predikat geometri yang tangguh berada di luar subbab ini.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $u=(3,-2)$ dan $v=(-1,4)$. Maka $u+v=(3+(-1),-2+4)=(2,2)$, $u-v=(3-(-1),-2-4)=(4,-6)$, dan $2u=(6,-4)$. Panjang $u$ adalah $\sqrt{3^2+(-2)^2}=\sqrt{13}\approx3{,}606$. Masing-masing operasi berwaktu $O(1)$.</li>
<li><strong>Latihan 1:</strong> Untuk $a=(5,0)$ dan $b=(2,-3)$, hitung $a+b$, $a-b$, dan $-2b$.</li>
<li><strong>Latihan 2:</strong> Hitung panjang vektor $(6,8)$. Tunjukkan kuadrat tiap komponen, jumlahnya, dan nilai akhirnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas hasil kali titik, hasil kali silang, sudut ant vektor, proyeksi, maupun pembuktian sifat aljabar secara formal. Norma yang digunakan hanya norma Euclidean dalam dua dimensi. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Operasi ini digunakan oleh contoh program pada Subbab D dan menjadi blok penyusun algoritme latihan pada Subbab E. Operasi koordinat dasar juga menjadi bagian dari bahasa matematis yang mendasari algoritme geometri komputasi, seperti yang dibahas secara umum oleh de Berg et al. (2008) dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menjumlahkan komponen yang tidak bersesuaian, mengalikan hanya satu komponen dengan skalar, atau melupakan kuadrat pada rumus panjang. Panjang vektor bukan jumlah komponen dan tidak boleh bernilai negatif.</p>
</details>

<details>
<summary><h3>D. Contoh program kecil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkai representasi titik dan operasi vektor dalam prosedur sederhana yang dapat diterjemahkan ke berbagai bahasa pemrograman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menelusuri masukan dua titik, menghitung vektor perpindahan dari titik pertama ke titik kedua, dan mencetak hasilnya dengan urutan koordinat yang jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masukan program terdiri atas empat koordinat.</li>
<li>Nilai vektor dihitung dengan dua pengurangan koordinat.</li>
<li>Keluaran program menyatakan komponen perpindahan, bukan titik ujung.</li>
<li>Program yang melakukan jumlah operasi tetap memiliki waktu $O(1)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Program menerima titik $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$. Keluaran yang diminta adalah vektor $\overrightarrow{PQ}=(q_x-p_x,q_y-p_y)$. Dalam pseudocode, <code>Point</code> menyimpan dua komponen dan <code>Vector</code> menyimpan dua komponen perpindahan. Kedua tipe dapat memakai bentuk pasangan yang sama, tetapi nama berbeda membantu menjelaskan makna datanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pseudocode berikut menggunakan empat masukan angka dan mencetak dua komponen hasil:</p>
<pre><code>baca px, py
baca qx, qy
vx = qx - px
vy = qy - py
cetak vx, vy</code></pre>
<p>Invarian setelah baris pengurangan pertama adalah $v_x=q_x-p_x$; setelah baris kedua, pasangan $(v_x,v_y)$ sama dengan $\overrightarrow{PQ}$. Program menjalankan sejumlah tetap pembacaan, pengurangan, dan pencetakan, sehingga waktu $O(1)$ dan ruang tambahan $O(1)$, dengan asumsi operasi pada satu koordinat dianggap berbiaya konstan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Masukan titik $P=(1,2)$ dan $Q=(4,-2)$. Program menghitung $v_x=4-1=3$ dan $v_y=-2-2=-4$, lalu mencetak $(3,-4)$. Hasil tersebut benar karena perpindahan dari $P$ ke $Q$ bertambah tiga pada sumbu $x$ dan berkurang empat pada sumbu $y$. Operasi utama hanya dua pengurangan, jadi waktunya $O(1)$.</li>
<li><strong>Latihan 1:</strong> Telusuri program untuk $P=(-5,3)$ dan $Q=(2,3)$. Tuliskan nilai variabel setelah setiap baris pengurangan dan hasil yang dicetak.</li>
<li><strong>Latihan 2:</strong> Ubah pseudocode agar program juga mencetak panjang vektor. Nyatakan rumus yang dipakai dan jelaskan mengapa kompleksitas waktunya tetap $O(1)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini tidak mencakup validasi teks masukan, penanganan berkas, antarmuka pengguna, atau implementasi dalam sintaks bahasa tertentu. Diasumsikan masukan berisi angka yang dapat direpresentasikan program. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Program menerapkan definisi pada Subbab B dan operasi pengurangan pada Subbab C. Langkah eksplisitnya menjadi pola untuk menulis algoritme dalam latihan Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Program dapat memberikan arah yang terbalik jika menghitung $p_x-q_x$ dan $p_y-q_y$. Kesalahan lain ialah mencetak titik ujung $Q$ seolah-olah itulah vektor. Cantumkan nama keluaran atau keterangan yang membedakan vektor perpindahan dari koordinat titik.</p>
</details>

<details>
<summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih pembaca mengubah definisi matematika menjadi langkah berurutan yang dapat dijalankan dan diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menulis algoritme singkat untuk membentuk vektor dari dua titik dan menghitung panjangnya, menelusuri nilai antara, serta menguji hasil dengan contoh konkret.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan masukan, keluaran, dan urutan operasi sebelum menulis pseudocode.</li>
<li>Gunakan nama variabel yang menunjukkan makna koordinat dan komponen.</li>
<li>Uji algoritme dengan angka sederhana, termasuk koordinat negatif dan komponen nol.</li>
<li>Hitung kompleksitas berdasarkan jumlah operasi untuk ukuran masukan tetap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritme adalah urutan langkah yang terdefinisi untuk mengubah masukan menjadi keluaran. Pada latihan ini, masukan adalah $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$; keluaran dapat berupa vektor $\overrightarrow{PQ}$ atau pasangan vektor beserta panjangnya. Simbol $v_x$ dan $v_y$ menyatakan komponen hasil, sedangkan $\lVert v\rVert$ menyatakan panjangnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerangka penulisan algoritme: (1) nyatakan masukan dua titik; (2) hitung $v_x=q_x-p_x$ dan $v_y=q_y-p_y$; (3) jika diminta panjang, hitung $d=\sqrt{v_x^2+v_y^2}$; (4) keluarkan nilai yang diminta. Untuk contoh algoritme di atas, setiap tahap melakukan operasi dalam jumlah tetap, sehingga waktunya $O(1)$ dan ruang tambahannya $O(1)$. Ketika menulis jawaban, pisahkan tahap hitung dari tahap keluaran agar jejak perhitungan mudah diperiksa.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Rancang jejak algoritme untuk $P=(0,-2)$ dan $Q=(3,2)$, dengan keluaran vektor dan panjangnya. Hitung $v_x=3-0=3$, $v_y=2-(-2)=4$, sehingga $\overrightarrow{PQ}=(3,4)$. Panjangnya $d=\sqrt{3^2+4^2}=\sqrt{9+16}=5$. Pemeriksaan: komponen vektor sesuai perubahan masing-masing koordinat, dan panjangnya positif. Algoritme memerlukan waktu $O(1)$.</li>
<li><strong>Latihan 1:</strong> Tuliskan pseudocode untuk menerima $P$ dan $Q$, lalu mengeluarkan $\overrightarrow{PQ}$. Uji dengan $P=(4,1)$ dan $Q=(-2,5)$; sertakan nilai setiap komponen antara dan hasil akhirnya.</li>
<li><strong>Latihan 2:</strong> Tuliskan langkah algoritme untuk menghasilkan vektor dan panjangnya. Uji dengan $P=(-1,-1)$ dan $Q=(-1,6)$; jelaskan mengapa salah satu komponen vektor bernilai nol dan hitung panjang akhirnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Latihan ini menilai penulisan dan pemeriksaan algoritme elementer, bukan pembuktian formal kebenaran, analisis galat floating-point secara mendalam, atau algoritme geometri dengan jumlah titik yang besar. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Latihan merangkum representasi titik pada Subbab A, selisih titik pada Subbab B, operasi dasar pada Subbab C, dan pola pseudocode pada Subbab D. Keterampilan menerjemahkan definisi geometri menjadi langkah terurut diperlukan dalam pembahasan algoritme komputasi yang lebih luas, seperti yang terdapat dalam de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4>
<p>Algoritme menjadi sulit diperiksa jika masukan dan keluaran tidak disebutkan, urutan pengurangan tidak jelas, atau hasil antara tidak diberi nama. Saat menguji, jangan hanya memakai koordinat positif; uji juga nilai negatif dan nol agar tanda serta urutan operasi dapat diperiksa.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Operasi vektor untuk geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas operasi dasar pada vektor dua dimensi yang dipakai untuk menyatakan perpindahan dan mengolah koordinat dalam geometri komputasi. Pembahasan dibatasi pada koordinat Kartesius, aritmetika eksak atau numerik dasar, dan pemeriksaan visual; belum mencakup algoritma geometri yang lebih lanjut.</p>

<details>
<summary><h3>A. Penjumlahan vektor</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menjumlahkan komponen vektor untuk menggabungkan perpindahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan hasil penjumlahan dua vektor pada bidang, menghubungkan hasil itu dengan perpindahan berurutan, dan menerapkannya pada koordinat titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penjumlahan dilakukan per komponen.</li>
<li>Urutan perpindahan dapat diwakili oleh penjumlahan vektor.</li>
<li>Vektor posisi titik dibedakan dari vektor perpindahan.</li>
<li>Untuk dimensi tetap, penjumlahan memerlukan waktu $O(1)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor bidang ditulis $\mathbf{u}=(u_x,u_y)$ dan $\mathbf{v}=(v_x,v_y)$. Penjumlahan didefinisikan sebagai $\mathbf{u}+\mathbf{v}=(u_x+v_x,u_y+v_y)$. Jika perpindahan dari titik $P$ ke $Q$ adalah $\overrightarrow{PQ}$, maka untuk koordinat $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$ berlaku $\overrightarrow{PQ}=(q_x-p_x,q_y-p_y)$. Dua perpindahan berurutan dijumlahkan untuk memperoleh perpindahan total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung $\mathbf{u}+\mathbf{v}$: (1) jumlahkan komponen $x$, (2) jumlahkan komponen $y$, lalu (3) tulis pasangan hasilnya. Jika titik awal $P$ mengalami perpindahan $\mathbf{u}$ lalu $\mathbf{v}$, koordinat akhirnya adalah $P+\mathbf{u}+\mathbf{v}$, dengan penjumlahan titik dan vektor dilakukan per komponen.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Perpindahan pertama $\mathbf{u}=(3,-2)$ dan perpindahan kedua $\mathbf{v}=(-1,5)$. Maka $\mathbf{u}+\mathbf{v}=(3+(-1),-2+5)=(2,3)$. Dari titik awal $P=(4,1)$, titik akhir ialah $(4,1)+(2,3)=(6,4)$. Pemeriksaan: koordinat akhir dikurangi koordinat awal menghasilkan $(6-4,4-1)=(2,3)$, sama dengan perpindahan total. Biaya hitung tetap, yaitu $O(1)$.</li>
<li><strong>Latihan 1:</strong> Hitung hasil perpindahan berurutan $\mathbf{a}=(-4,2)$ dan $\mathbf{b}=(7,-3)$, lalu tentukan titik akhir jika titik awalnya $(1,5)$.</li>
<li><strong>Latihan 2:</strong> Titik $A=(-2,3)$ berpindah ke $B=(4,1)$, lalu mengalami perpindahan $\mathbf{w}=(-3,6)$. Tentukan vektor perpindahan total dan koordinat titik akhirnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas penjumlahan vektor berdimensi variabel, operasi pada transformasi, atau cara menghitung lintasan dengan banyak titik secara efisien. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Penjumlahan menjadi dasar untuk menyusun perpindahan dalam lintasan dan menyatakan operasi geometri pada koordinat. Notasi vektor dan koordinat ini merupakan perangkat dasar yang digunakan dalam pembahasan geometri komputasi, antara lain pada de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menjumlahkan komponen $x$ dengan komponen $y$, memakai koordinat titik seolah-olah selalu merupakan perpindahan, atau membalik arah vektor $\overrightarrow{PQ}$ menjadi $\overrightarrow{QP}$ tanpa mengubah tanda.</p>
</details>

<details>
<summary><h3>B. Perkalian skalar</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah besar dan arah vektor melalui perkalian dengan bilangan skalar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung hasil kali skalar dengan vektor serta menafsirkan pengaruh tanda dan nilai skalar terhadap panjang dan arah vektor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Skalar mengalikan setiap komponen vektor.</li>
<li>Skalar positif mempertahankan arah, sedangkan skalar negatif membalik arah.</li>
<li>Skalar nol menghasilkan vektor nol.</li>
<li>Dalam dua dimensi, operasi ini memerlukan waktu $O(1)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk skalar $k\in\mathbb{R}$ dan vektor $\mathbf{v}=(v_x,v_y)$, hasil kali skalar didefinisikan sebagai $k\mathbf{v}=(kv_x,kv_y)$. Vektor nol adalah $\mathbf{0}=(0,0)$. Jika $k>0$, arah vektor tidak berubah; jika $k<0$, arah berbalik; jika $k=0$, hasilnya $\mathbf{0}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalikan setiap komponen dengan $k$. Untuk $k\ne 0$, panjang hasilnya memenuhi $\lVert k\mathbf{v}\rVert=|k|\lVert\mathbf{v}\rVert$. Untuk memperoleh vektor yang panjangnya dikalikan faktor $s\geq 0$ tanpa mengubah arah, gunakan $s\mathbf{v}$. Prosedur ini hanya membutuhkan dua perkalian, sehingga biayanya $O(1)$ pada bidang.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $\mathbf{v}=(2,-3)$. Untuk $k=3$, diperoleh $3\mathbf{v}=(6,-9)$, sehingga panjangnya menjadi tiga kali panjang semula dan arahnya tetap. Untuk $k=-\frac12$, diperoleh $-\frac12\mathbf{v}=(-1,\frac32)$, yang berarah berlawanan dan memiliki panjang setengah panjang semula. Jika $\mathbf{v}$ memiliki panjang $\sqrt{13}$, panjang hasil terakhir ialah $\frac{\sqrt{13}}{2}$.</li>
<li><strong>Latihan 1:</strong> Hitung $-2\mathbf{u}$ untuk $\mathbf{u}=(-3,4)$ dan nyatakan apakah arah hasil berubah.</li>
<li><strong>Latihan 2:</strong> Vektor $\mathbf{w}=(5,-12)$ diperbesar dengan faktor panjang $\frac32$ tanpa perubahan arah. Tentukan vektor baru dan panjangnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas perkalian titik, perkalian silang, proyeksi, maupun interpolasi vektor. Perkalian skalar di sini berarti perkalian bilangan dengan vektor, bukan perkalian titik antara dua vektor. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Perkalian skalar digunakan untuk mengatur skala perpindahan dan menjadi salah satu operasi dasar dalam menyatakan titik pada garis melalui parameter. Konsep parametrik dan kurva Bézier dibahas lebih luas oleh Pomax (2023); pembahasan di sini hanya menyiapkan operasi skalarnya.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengalikan satu komponen saja, menganggap skalar negatif hanya mengubah panjang tanpa mengubah arah, atau menggunakan $k$ sebagai pengali panjang tanpa memperhatikan bahwa faktor panjangnya adalah $|k|$.</p>
</details>

<details>
<summary><h3>C. Panjang vektor</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung jarak yang diwakili vektor menggunakan norma Euclidean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang vektor dua dimensi dan menggunakannya untuk menentukan jarak antara dua titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Panjang vektor diperoleh dari teorema Pythagoras.</li>
<li>Jarak antara titik adalah panjang vektor perpindahan di antara keduanya.</li>
<li>Panjang tidak negatif dan bernilai nol hanya untuk vektor nol.</li>
<li>Akar kuadrat dapat ditunda jika hanya diperlukan perbandingan jarak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Panjang atau norma Euclidean vektor $\mathbf{v}=(v_x,v_y)$ ditulis $\lVert\mathbf{v}\rVert$ dan didefinisikan sebagai $\sqrt{v_x^2+v_y^2}$. Untuk titik $A=(a_x,a_y)$ dan $B=(b_x,b_y)$, vektor perpindahannya ialah $\overrightarrow{AB}=(b_x-a_x,b_y-a_y)$, sehingga jarak Euclidean antara keduanya adalah $d(A,B)=\lVert\overrightarrow{AB}\rVert$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh panjang vektor: (1) kuadratkan setiap komponen, (2) jumlahkan hasil kuadrat, dan (3) ambil akar kuadrat nonnegatif. Untuk jarak dua titik, hitung selisih koordinat terlebih dahulu. Pada bidang, jumlah operasi aritmetika tetap, yaitu $O(1)$. Jika hanya membandingkan dua jarak, bandingkan kuadratnya agar tidak perlu menghitung akar: $d(A,B)^2=(b_x-a_x)^2+(b_y-a_y)^2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $\mathbf{v}=(3,4)$, diperoleh $\lVert\mathbf{v}\rVert=\sqrt{3^2+4^2}=\sqrt{9+16}=5$. Jika $A=(1,-2)$ dan $B=(4,2)$, maka $\overrightarrow{AB}=(4-1,2-(-2))=(3,4)$ dan $d(A,B)=5$. Hasil konsisten karena perpindahan dari $A$ ke $B$ sama dengan vektor yang panjangnya telah dihitung.</li>
<li><strong>Latihan 1:</strong> Tentukan panjang vektor $(-5,12)$.</li>
<li><strong>Latihan 2:</strong> Hitung jarak antara $P=(-3,2)$ dan $Q=(1,-1)$. Nyatakan juga kuadrat jaraknya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menggunakan norma Euclidean saja. Norma lain, jarak pada kisi, dan ketelitian numerik akar kuadrat tidak dibahas secara terperinci. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Panjang vektor memberi cara langsung untuk menghitung jarak antara titik, besaran dasar dalam banyak persoalan geometri komputasi. de Berg et al. (2008) dan Mount (2007) membahas persoalan geometri dengan titik dan jarak sebagai masukan dasar.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menjumlahkan komponen sebelum menguadratkannya, menghilangkan tanda kurung pada selisih koordinat, atau menyatakan panjang sebagai bilangan negatif. Saat membandingkan jarak, pastikan kedua kuadrat jarak dibandingkan dengan aturan yang sama.</p>
</details>

<details>
<summary><h3>D. Contoh hitungan</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menggabungkan penjumlahan, perkalian skalar, dan panjang vektor dalam satu perhitungan koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun langkah hitung yang dapat diperiksa dari perpindahan awal hingga koordinat akhir dan panjang perpindahan total.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan setiap perpindahan sebagai pasangan komponen.</li>
<li>Gunakan perkalian skalar untuk mengubah perpindahan.</li>
<li>Jumlahkan perpindahan dan hitung panjang vektor hasilnya.</li>
<li>Verifikasi titik akhir dengan mengurangkan koordinat awal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan titik awal $P=(p_x,p_y)$ dan dua perpindahan berurutan $\mathbf{u}$ serta $\mathbf{v}$. Jika perpindahan kedua diperbesar dengan skalar $k$, perpindahan totalnya adalah $\mathbf{t}=\mathbf{u}+k\mathbf{v}$ dan titik akhirnya $R=P+\mathbf{t}$. Panjang perpindahan total adalah $\lVert\mathbf{t}\rVert$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $k\mathbf{v}$ per komponen, jumlahkan dengan $\mathbf{u}$, lalu tambahkan hasilnya ke $P$. Terakhir, hitung $\sqrt{t_x^2+t_y^2}$. Periksa hasil dengan menghitung $R-P$; hasil tersebut harus sama dengan $\mathbf{t}$. Semua langkah bekerja pada sejumlah komponen tetap, sehingga kompleksitas waktunya $O(1)$ dan ruang tambahannya $O(1)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Titik awal $P=(2,-1)$ mengalami perpindahan $\mathbf{u}=(4,1)$, lalu perpindahan $\mathbf{v}=(-2,3)$ yang diperbesar dengan $k=2$. Pertama, $2\mathbf{v}=(-4,6)$. Perpindahan total ialah $\mathbf{t}=(4,1)+(-4,6)=(0,7)$. Titik akhir $R=(2,-1)+(0,7)=(2,6)$. Panjang perpindahan total ialah $\lVert\mathbf{t}\rVert=\sqrt{0^2+7^2}=7$. Verifikasi: $R-P=(2-2,6-(-1))=(0,7)$, tepat sama dengan $\mathbf{t}$.</li>
<li><strong>Latihan 1:</strong> Dari $A=(-1,2)$, lakukan perpindahan $\mathbf{a}=(3,-4)$, lalu tambahkan dua kali $\mathbf{b}=(1,2)$. Tentukan vektor total, titik akhir, dan panjang perpindahan total.</li>
<li><strong>Latihan 2:</strong> Perpindahan total terdiri atas $\mathbf{c}=(-2,5)$ dan $\frac12\mathbf{d}$ dengan $\mathbf{d}=(6,-4)$. Hitung vektor total dan kuadrat panjangnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini hanya menyusun operasi vektor elementer pada lintasan dengan sedikit perpindahan. Tidak dibahas optimasi lintasan, pengumpulan banyak segmen, atau penanganan data koordinat berukuran besar. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Penggabungan operasi ini membantu membaca dan memeriksa representasi koordinat sebelum menggunakannya dalam algoritma geometri. Materi dasar koordinat dan operasi geometris juga menjadi landasan dalam de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengalikan hanya satu dari dua komponen perpindahan, mengabaikan urutan operasi, atau mencampur titik akhir dengan vektor total. Titik akhir memiliki koordinat absolut, sedangkan vektor total menyatakan perubahan dari titik awal.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan sketsa berkoordinat untuk menemukan kesalahan tanda, arah, dan penjumlahan tanpa menjadikan gambar sebagai pengganti perhitungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggambar titik dan vektor pada bidang berkoordinat, lalu memeriksa apakah hasil operasi numerik masuk akal secara visual.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan skala dan arah sumbu yang konsisten.</li>
<li>Gambar vektor sebagai panah dari pangkal ke ujung.</li>
<li>Periksa penjumlahan dengan menyambungkan pangkal dan ujung perpindahan.</li>
<li>Gunakan panjang visual sebagai pemeriksaan kasar, bukan bukti kesamaan numerik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor $\mathbf{v}=(v_x,v_y)$ dapat digambar sebagai panah yang berpindah $v_x$ satuan mendatar dan $v_y$ satuan tegak. Jika pangkalnya di titik asal, ujung panah berada di $(v_x,v_y)$. Jika pangkalnya di titik $P$, ujungnya adalah $P+\mathbf{v}$. Dalam sketsa, arah kanan dan atas biasanya positif, sedangkan kiri dan bawah negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa hasil: (1) tandai titik awal pada sumbu dengan skala yang jelas, (2) gambar setiap perpindahan menurut komponen dan tandanya, (3) sambungkan perpindahan secara berurutan, (4) tandai titik akhir, dan (5) cocokkan koordinat titik akhir dengan hasil hitung. Jika dua vektor dijumlahkan dari pangkal yang sama, aturan jajaran genjang memberi diagonal sebagai hasil; untuk perhitungan koordinat, tetap gunakan penjumlahan per komponen. Menggambar sejumlah tetap vektor berukuran tetap memerlukan waktu $O(1)$ sebagai prosedur pada contoh kecil.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $P=(1,1)$, $\mathbf{u}=(3,0)$, dan $\mathbf{v}=(0,2)$. Perhitungan memberi $\mathbf{u}+\mathbf{v}=(3,2)$ dan titik akhir $R=P+(3,2)=(4,3)$. Pada gambar, dari $P$ bergerak tiga satuan ke kanan hingga $(4,1)$, lalu dua satuan ke atas hingga $(4,3)$. Arah panah dan koordinat akhirnya cocok dengan hasil hitung. Panjang perpindahan total ialah $\sqrt{3^2+2^2}=\sqrt{13}$; gambar hanya memperkirakan panjang ini, sedangkan nilai eksaknya berasal dari rumus.</li>
<li><strong>Latihan 1:</strong> Gambarkan dari titik $A=(-2,1)$ perpindahan $\mathbf{a}=(2,-3)$, kemudian $\mathbf{b}=(-1,2)$. Hitung titik akhir dan cocokkan dengan gambar.</li>
<li><strong>Latihan 2:</strong> Gambarkan $\mathbf{q}=(-3,4)$ dengan pangkal di titik asal. Tentukan panjangnya secara hitung, lalu jelaskan pemeriksaan visual apa yang dapat dan tidak dapat dipastikan oleh gambar.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Gambar tidak dipakai untuk membuktikan kesamaan koordinat, menentukan nilai eksak dari panjang, atau menggantikan perhitungan. Sketsa yang tidak berskala dapat memberi kesan panjang dan sudut yang keliru. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan visual melengkapi verifikasi aljabar dalam membaca objek geometris. Pemodelan kurva melalui representasi geometris memiliki pembahasan khusus, misalnya pada Pomax (2023), tetapi subbab ini hanya memakai sketsa vektor lurus.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menggambar komponen negatif ke arah positif, mengubah skala antarsumbu tanpa mencatatnya, menganggap panah harus selalu berpangkal di titik asal, atau menyimpulkan nilai eksak hanya dari perkiraan visual. Koordinat dan rumus tetap menjadi pemeriksaan utama.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Hasil kali silang dan orientasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas determinan dua dimensi sebagai alat untuk menghitung luas bertanda dan menentukan orientasi tiga titik. Cakupan dibatasi pada geometri Euclidean bidang, evaluasi tanda determinan, pemeriksaan hasil, dan estimasi biaya komputasi; persoalan ketelitian aritmetika dibahas sebagai batas praktis, bukan sebagai algoritme aritmetika eksak.</p>

<details>
<summary><h3>A. Nilai silang dua dimensi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendefinisikan hasil kali silang dua dimensi melalui determinan dan menghubungkannya dengan luas bertanda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami cara menghitung nilai silang dua vektor pada bidang, menafsirkan besar dan tandanya, serta menggunakannya tanpa membentuk vektor tiga dimensi secara tidak perlu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Representasi vektor bidang sebagai pasangan koordinat.</li>
<li>Determinan dua vektor dan interpretasi luas jajaran genjang.</li>
<li>Hubungan nilai silang dengan urutan vektor dan sistem koordinat berorientasi standar.</li>
<li>Perbedaan nilai silang nol, positif, dan negatif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $u=(u_x,u_y)$ dan $v=(v_x,v_y)$, nilai silang dua dimensi didefinisikan sebagai skalar $\operatorname{cross}(u,v)=u_xv_y-u_yv_x=\det\begin{pmatrix}u_x&v_x\\u_y&v_y\end{pmatrix}$. Nilai mutlaknya adalah luas jajaran genjang yang dibentang oleh $u$ dan $v$. Tandanya bergantung pada urutan vektor: menukar urutan mengubah tanda, sebab $\operatorname{cross}(v,u)=-\operatorname{cross}(u,v)$. Nilai nol berarti kedua vektor bergantung linear, termasuk keadaan ketika setidaknya satu vektor nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitungnya, kalikan komponen pertama $u_x$ dengan komponen kedua $v_y$, lalu kurangi hasil kali $u_yv_x$. Secara geometris, jika $u$ dan $v$ tidak nol, nilai silang juga dapat ditulis $|u||v|\sin\theta$, dengan $\theta$ sudut berarah dari $u$ ke $v$. Rumus koordinat lebih sesuai untuk implementasi karena hanya memerlukan perkalian dan pengurangan. Jika semua koordinat berupa bilangan bulat, hasilnya juga bilangan bulat dan tanda dapat diperiksa tanpa pembulatan. Dalam aritmetika floating-point, operasi yang menghasilkan nilai sangat dekat dengan nol perlu diperlakukan hati-hati.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $u=(3,2)$ dan $v=(1,5)$. Maka $\operatorname{cross}(u,v)=3\cdot5-2\cdot1=15-2=13$. Nilai positif menunjukkan bahwa rotasi berarah dari $u$ ke $v$ adalah berlawanan arah jarum jam pada koordinat standar; luas jajaran genjangnya $|13|=13$ satuan persegi.</li>
<li><strong>Latihan 1:</strong> Hitung $\operatorname{cross}((2,-1),(4,3))$ dan tafsirkan tanda hasilnya.</li>
<li><strong>Latihan 2:</strong> Tentukan apakah $u=(6,9)$ dan $v=(2,3)$ membentang jajaran genjang dengan luas positif, atau apakah luasnya nol.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengembangkan hasil kali silang vektor tiga dimensi, rumus luas poligon, atau predikat geometri untuk dimensi lebih tinggi. Nilai silang diperlakukan sebagai determinan skalar bidang. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi operasi inti untuk uji orientasi tiga titik pada subbab B dan C. Interpretasi luas bertanda juga memberi pemeriksaan geometris sederhana bagi hasil hitung.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi adalah membalik urutan suku menjadi $u_yv_x-u_xv_y$, sehingga tanda terbalik; menganggap nilai silang sebagai luas biasa tanpa nilai mutlak; atau menyamakan hasil nol hanya dengan dua vektor yang identik, padahal setiap pasangan vektor segaris menghasilkan nol.</p>
</details>

<details>
<summary><h3>B. Tanda menentukan arah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan tanda determinan untuk membedakan belokan kiri, belokan kanan, dan tiga titik segaris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan nilai silang menjadi keputusan orientasi yang konsisten, dengan urutan titik dan konvensi koordinat dinyatakan secara jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Vektor dari titik pertama ke titik kedua dan dari titik kedua ke titik ketiga.</li>
<li>Predikat orientasi dan tiga kemungkinan tandanya.</li>
<li>Pengaruh urutan titik terhadap arah hasil.</li>
<li>Perbedaan orientasi geometris dan arah tampilan pada layar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk tiga titik $A=(x_A,y_A)$, $B=(x_B,y_B)$, dan $C=(x_C,y_C)$, definisikan $\operatorname{orient}(A,B,C)=\operatorname{cross}(B-A,C-A)$. Jika nilainya positif, urutan $A,B,C$ berorientasi berlawanan arah jarum jam; jika negatif, urutannya searah jarum jam; jika nol, ketiga titik segaris atau ada titik yang berimpit sehingga luas bertandanya nol. Konvensi ini mengasumsikan koordinat Kartesius dengan sumbu $x$ ke kanan dan sumbu $y$ ke atas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $d=(x_B-x_A)(y_C-y_A)-(y_B-y_A)(x_C-x_A)$, kemudian gunakan hanya tanda $d$ untuk menentukan orientasi. Secara ekuivalen, $d$ adalah dua kali luas bertanda segitiga $ABC$. Urutan titik penting: menukar dua titik membalik tanda. Pada citra digital, koordinat layar sering bertambah ke bawah pada sumbu vertikal. Jika koordinat layar dipakai langsung, interpretasi kiri dan kanan berdasarkan tanda dapat terbalik dibandingkan konvensi Kartesius; rumus tetap berlaku, tetapi konvensinya harus disesuaikan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(0,0)$, $B=(4,0)$, dan $C=(1,3)$. Vektornya $B-A=(4,0)$ dan $C-A=(1,3)$. Maka $\operatorname{orient}(A,B,C)=4\cdot3-0\cdot1=12&gt;0$. Urutan titik berlawanan arah jarum jam dan luas segitiganya $12/2=6$ satuan persegi. Jika $B$ dan $C$ ditukar, determinannya menjadi $-12$.</li>
<li><strong>Latihan 1:</strong> Klasifikasikan orientasi $A=(1,1)$, $B=(5,2)$, dan $C=(3,6)$ dengan menghitung determinannya.</li>
<li><strong>Latihan 2:</strong> Jelaskan tanda yang diharapkan untuk tiga titik segaris $A=(0,2)$, $B=(2,4)$, dan $C=(5,7)$, lalu verifikasi dengan rumus.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Predikat orientasi ini hanya membedakan arah relatif pada bidang; predikat tersebut tidak dengan sendirinya menentukan apakah suatu titik berada di dalam poligon atau apakah dua ruas berpotongan. Masalah tersebut memerlukan pemeriksaan tambahan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Predikat orientasi merupakan dasar bagi banyak algoritme geometri komputasi, termasuk pengurutan berdasarkan sudut dan konstruksi selubung konveks. Rujukan umum untuk algoritme geometri bidang mencakup de Berg et al. (2008) dan catatan kuliah Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut determinan positif sebagai “kiri” tanpa menyatakan urutan titik dan konvensi sumbu. Jangan pula menyimpulkan bahwa hasil nol berarti ketiga titik berbeda dan segaris: titik berimpit juga dapat memberi determinan nol.</p>
</details>

<details>
<summary><h3>C. Contoh tiga titik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan predikat orientasi pada koordinat konkret dan menunjukkan bahwa titik acuan dapat dipilih dengan rumus yang ekuivalen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih perhitungan orientasi dari koordinat tiga titik, memeriksa luas bertanda, dan membedakan kasus positif, negatif, serta nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengurangkan koordinat untuk memperoleh vektor sisi.</li>
<li>Mengevaluasi determinan dengan langkah yang dapat diaudit.</li>
<li>Menghubungkan hasil determinan dengan dua kali luas segitiga.</li>
<li>Mengenali kesetaraan bentuk determinan yang memakai titik acuan berbeda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Predikat $\operatorname{orient}(A,B,C)$ dapat dihitung sebagai $\det(B-A,C-A)$ atau, setelah ekspansi, sebagai $x_A(y_B-y_C)+x_B(y_C-y_A)+x_C(y_A-y_B)$. Kedua bentuk memberi hasil yang sama. Nilai determinan adalah dua kali luas bertanda segitiga; luas tak bertanda diperoleh dengan membagi nilai mutlak determinan dengan dua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap masukan, tulis koordinat $A,B,C$, hitung dua vektor relatif terhadap titik acuan yang sama, lalu evaluasi $u_xv_y-u_yv_x$. Periksa tanda dan, bila perlu, bandingkan $|d|/2$ dengan luas yang diharapkan. Memilih titik acuan yang sama mengurangi kekeliruan, sebab kedua vektor pada determinan harus berawal dari titik yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(2,1)$, $B=(6,3)$, dan $C=(4,7)$. Diperoleh $B-A=(4,2)$ dan $C-A=(2,6)$. Jadi $d=4\cdot6-2\cdot2=24-4=20$. Karena $d&gt;0$, orientasinya berlawanan arah jarum jam; luas segitiga ialah $20/2=10$. Verifikasi dengan bentuk ekspansi: $2(3-7)+6(7-1)+4(1-3)=-8+36-8=20$, sama dengan hasil pertama.</li>
<li><strong>Latihan 1:</strong> Untuk $A=(-1,2)$, $B=(3,4)$, dan $C=(5,0)$, hitung determinan, tentukan orientasi, dan hitung luas segitiga.</li>
<li><strong>Latihan 2:</strong> Untuk $A=(1,1)$, $B=(3,3)$, dan $C=(6,6)$, tunjukkan melalui perhitungan mengapa predikat orientasi bernilai nol.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh hanya melibatkan satu segitiga dan tidak membahas segitiga degenerat sebagai objek dalam struktur data, triangulasi, atau penghitungan luas gabungan banyak segitiga. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Perhitungan yang sama dapat menjadi komponen uji sisi dan algoritme poligon. Buku de Berg et al. (2008) dan O’Rourke (2011) merupakan rujukan umum untuk pendekatan geometris berbasis predikat dan algoritme bidang.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan hitung lazim meliputi mengurangi koordinat dengan urutan yang tidak konsisten, memakai titik awal berbeda untuk dua vektor, dan melaporkan $d$ sebagai luas segitiga tanpa membaginya dengan dua. Untuk menguji orientasi saja, pembagian dua tidak diperlukan.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan pemeriksaan aljabar, geometris, dan numerik untuk mengurangi kesalahan dalam evaluasi orientasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membiasakan verifikasi hasil orientasi menggunakan sifat matematis determinan serta mengenali kapan evaluasi floating-point mungkin tidak cukup meyakinkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemeriksaan pembalikan tanda saat dua titik ditukar.</li>
<li>Pemeriksaan nol untuk titik segaris dan kesetaraan bentuk rumus.</li>
<li>Perbedaan kesalahan aljabar dari ketidakpastian numerik.</li>
<li>Penggunaan bilangan bulat dan predikat adaptif sebagai strategi ketelitian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah predikat orientasi menghasilkan tanda dari determinan $d$. Pemeriksaan hasil tidak harus menghitung objek geometri baru: sifat antisimetri memberi $\operatorname{orient}(A,C,B)=-\operatorname{orient}(A,B,C)$, sedangkan pertukaran siklik memberi $\operatorname{orient}(B,C,A)=\operatorname{orient}(A,B,C)$. Untuk titik segaris, determinan tepat bernilai nol dalam aritmetika eksak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk verifikasi manual atau pengujian program, lakukan tiga pemeriksaan: hitung determinan dengan bentuk vektor dan bentuk ekspansi; tukar dua titik dan pastikan tanda berbalik; gunakan masukan segaris yang koordinatnya sederhana dan pastikan hasilnya nol. Jika koordinat bilangan bulat dan produk masih berada dalam rentang tipe data, aritmetika bilangan bulat menghindari galat pembulatan. Jika koordinat floating-point, hasil yang kecil dibandingkan skala suku-sukunya dapat memiliki tanda tidak andal. Toleransi tetap seperti $|d|&lt;\varepsilon$ bukan aturan universal karena skala koordinat memengaruhi determinan. Untuk keputusan geometris yang harus andal, gunakan aritmetika eksak atau predikat robust/adaptif yang sesuai dengan rentang masukan, sebagaimana tema ketelitian komputasi dalam geometri komputasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(0,0)$, $B=(2,1)$, dan $C=(4,2)$. Diperoleh $d=2\cdot2-1\cdot4=0$, sesuai dengan fakta bahwa $C=2B$ dan ketiga titik terletak pada garis $y=x/2$. Menukar $B$ dan $C$ tetap memberi nol, sehingga pemeriksaan pembalikan tanda juga terpenuhi pada kasus degenerat.</li>
<li><strong>Latihan 1:</strong> Hitung orientasi $A=(1,0)$, $B=(0,1)$, $C=(2,2)$, lalu tukar $B$ dan $C$ dan verifikasi perubahan tanda.</li>
<li><strong>Latihan 2:</strong> Berikan satu rangkaian pemeriksaan sederhana untuk menguji fungsi orientasi yang menerima tiga titik bilangan bulat.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan batas galat universal untuk semua format floating-point dan semua rentang koordinat. Implementasi robust harus memilih strategi berdasarkan tipe data, skala masukan, dan kebutuhan aplikasi. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Orientasi yang salah dapat mengubah cabang keputusan algoritme lanjutan, misalnya saat membentuk selubung konveks. Karena itu, verifikasi predikat merupakan bagian dari pengujian algoritme, bukan sekadar pemeriksaan tampilan hasil.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa hasil kecil pasti nol, atau bahwa penggunaan epsilon yang sama cocok untuk semua skala. Jangan pula menguji hanya satu contoh positif: kasus negatif, segaris, titik berimpit, dan koordinat dengan nilai negatif perlu dipertimbangkan.</p>
</details>

<details>
<summary><h3>E. Menaksir waktu proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menaksir biaya satu evaluasi orientasi dan pemakaiannya berulang tanpa mencampur biaya aritmetika dengan biaya algoritme yang lebih besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kompleksitas waktu dan ruang untuk menghitung orientasi tiga titik, serta memahami biaya total ketika predikat dipanggil berulang dalam algoritme geometri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jumlah operasi aritmetika untuk satu evaluasi determinan.</li>
<li>Kompleksitas satu pemanggilan dan $m$ pemanggilan.</li>
<li>Perbedaan kompleksitas operasi bilangan tetap dan biaya presisi arbitrer.</li>
<li>Hubungan biaya predikat dengan algoritme pemanggil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anggap koordinat berupa bilangan dengan ukuran tetap, dan satu operasi tambah, kurang, atau kali berbiaya konstan. Satu evaluasi determinan menghitung selisih koordinat, dua perkalian, dan satu pengurangan untuk nilai inti; oleh karena itu waktunya $O(1)$ dan ruang tambahannya $O(1)$. Jika predikat dihitung $m$ kali, biaya akumulatifnya $O(m)$, dengan asumsi setiap evaluasi tetap berbiaya konstan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur langsung mengambil enam koordinat, menghitung dua vektor selisih, lalu satu determinan. Jika sebuah algoritme memanggil predikat orientasi $m(n)$ kali pada masukan berukuran $n$, biaya evaluasi predikatnya adalah $O(m(n))$; biaya langkah lain harus ditambahkan secara terpisah. Sebagai contoh, bila suatu prosedur melakukan paling banyak $cn$ evaluasi untuk konstanta $c$, komponen biaya orientasinya $O(n)$. Bila banyaknya evaluasi bergantung kuadrat pada $n$, komponen tersebut $O(n^2)$. Kompleksitas ini menganggap operasi koordinat berbiaya konstan; untuk bilangan bulat berukuran bit tak terbatas, waktu perkalian dan pengurangan bergantung pada panjang representasi. Metode aritmetika eksak atau adaptif juga dapat menambah biaya ketika kasus sulit memerlukan presisi lebih tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan suatu pemeriksaan memproses $n=1000$ kandidat dan menghitung satu orientasi per kandidat. Jumlah pemanggilan adalah $m=1000$; dengan biaya tetap tiap pemanggilan, total waktu untuk predikat ialah $O(1000)=O(n)$ dan ruang kerja tambahan tiap pemanggilan $O(1)$. Jika proses yang sama menguji setiap pasangan kandidat, jumlah pasangan dapat sebesar $n(n-1)/2=1000\cdot999/2=499\,500$, sehingga komponen predikatnya $O(n^2)$, bukan $O(n)$.</li>
<li><strong>Latihan 1:</strong> Jika sebuah prosedur memanggil orientasi $7n+4$ kali, nyatakan kompleksitas asimtotiknya dan jelaskan asumsi operasi koordinat.</li>
<li><strong>Latihan 2:</strong> Untuk $n=200$, hitung banyak pasangan tak berurutan $n(n-1)/2$ dan nyatakan kompleksitas jumlah uji orientasinya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Estimasi ini tidak menghitung biaya membaca masukan, alokasi struktur data, atau operasi lain dalam algoritme pemanggil. Notasi $O(\cdot)$ menyatakan pertumbuhan asimtotik, bukan waktu eksekusi dalam detik. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Biaya predikat menjadi salah satu komponen analisis algoritme geometri komputasi. Untuk mengestimasi keseluruhan, tentukan berapa kali algoritme memakai predikat tersebut, lalu gabungkan jumlah pemanggilan dengan biaya operasi koordinat yang dipakai.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa algoritme pemanggil berbiaya $O(1)$ hanya karena satu evaluasi orientasi berbiaya $O(1)$. Kesalahan lain ialah mengabaikan ukuran bit koordinat pada aritmetika presisi arbitrer atau menyamakan kompleksitas asimtotik dengan pengukuran waktu nyata.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Luas poligon lewat rumus shoelace</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung luas poligon sederhana dari daftar titik sudut berurutan menggunakan rumus shoelace, menafsirkan tanda hasilnya, dan memeriksa perhitungan. Diasumsikan koordinat Kartesius bidang datar; pembahasan tidak mencakup poligon berpotongan-diri, lubang, atau luas pada permukaan lengkung.</p>

<details>
<summary><h3>A. Menjumlah silang koordinat</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah membentuk pasangan hasil kali silang dari titik sudut yang berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah daftar koordinat poligon menjadi dua jumlah hasil kali yang dapat digunakan untuk menghitung luas bertanda.</p>
<h4>Poin bahasan</h4><ul>
<li>Titik sudut harus diberikan dalam urutan keliling poligon, searah atau berlawanan arah jarum jam.</li>
<li>Setiap titik dipasangkan dengan titik sesudahnya, termasuk pasangan titik terakhir dengan titik pertama.</li>
<li>Perbedaan dua jumlah menunjukkan orientasi dan menjadi dasar rumus luas.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan poligon memiliki $n$ titik berurutan $P_i=(x_i,y_i)$ untuk $i=1,\ldots,n$. Tetapkan $P_{n+1}=P_1$. Definisikan $S_1=\sum_{i=1}^{n}x_i y_{i+1}$ dan $S_2=\sum_{i=1}^{n}y_i x_{i+1}$. Setiap suku menggunakan titik saat ini dan titik berikutnya; penutupan dari $P_n$ ke $P_1$ wajib disertakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap $i$, hitung $a_i=x_i y_{i+1}$ dan $b_i=y_i x_{i+1}$. Jumlahkan seluruh $a_i$ menjadi $S_1$ dan seluruh $b_i$ menjadi $S_2$. Luas bertanda adalah $A_s=(S_1-S_2)/2$. Dengan koordinat dalam urutan berlawanan arah jarum jam, $A_s$ positif; dalam urutan searah jarum jam, $A_s$ negatif. Rumus ini merupakan bentuk determinan yang dikenal sebagai rumus shoelace.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil $P_1=(0,0)$, $P_2=(4,0)$, $P_3=(4,3)$, $P_4=(0,3)$. Pasangan berurutan, termasuk penutup, memberi $S_1=0\cdot0+4\cdot3+4\cdot3+0\cdot0=24$ dan $S_2=0\cdot4+0\cdot4+3\cdot0+3\cdot0=0$. Maka $A_s=(24-0)/2=12$ satuan luas. Orientasinya berlawanan arah jarum jam.</li>
<li><strong>Latihan 1:</strong> Untuk titik $(0,0),(2,0),(1,2)$ dalam urutan tersebut, tulis semua suku $S_1$ dan $S_2$, termasuk pasangan penutup.</li>
<li><strong>Latihan 2:</strong> Ulangi penjumlahan untuk persegi panjang contoh dengan urutan titik terbalik. Tentukan tanda $A_s$.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini menetapkan penjumlahan untuk titik yang sudah diurutkan. Cara menentukan urutan titik dari data yang tidak berurutan berada di luar cakupan. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Penjumlahan ini langsung menghasilkan pembilang rumus pada subbab B. Penyajian shoelace sebagai jumlah determinan berurutan sejalan dengan perlakuan luas poligon dalam de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah lupa memasangkan titik terakhir dengan titik pertama, menukar urutan koordinat hanya pada sebagian suku, atau menganggap nilai $S_1$ saja sebagai luas.</p>
</details>

<details>
<summary><h3>B. Membagi dua hasil</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah mengambil setengah dari selisih jumlah silang dan menafsirkan nilai mutlaknya sebagai luas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan luas bertanda dari luas geometris yang selalu tidak negatif, serta memahami pengaruh orientasi titik terhadap tanda.</p>
<h4>Poin bahasan</h4><ul>
<li>Luas bertanda mempertahankan informasi arah urutan titik.</li>
<li>Luas geometris diperoleh dengan nilai mutlak luas bertanda.</li>
<li>Faktor $1/2$ mengubah jumlah determinan menjadi luas poligon.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dengan $S_1$ dan $S_2$ seperti pada subbab A, luas bertanda didefinisikan sebagai $A_s=(S_1-S_2)/2$. Luas geometris adalah $A=|A_s|=|S_1-S_2|/2$. Jika $A_s=0$, rumus menghasilkan luas nol; untuk poligon sederhana tak degenerat dengan titik sudut yang tidak segaris, luasnya positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $D=S_1-S_2$, kemudian hitung $A_s=D/2$. Jika yang diminta luas tanpa informasi orientasi, keluarkan $A=|D|/2$. Pertahankan $A_s$ jika tanda diperlukan untuk memeriksa arah urutan. Untuk bilangan bulat, pembagian dua dapat menghasilkan bilangan bulat atau setengah bilangan bulat; jangan membulatkan sebelum nilai akhir diketahui.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk segitiga $P_1=(0,0)$, $P_2=(2,0)$, $P_3=(1,2)$, diperoleh $S_1=0\cdot0+2\cdot2+1\cdot0=4$ dan $S_2=0\cdot2+0\cdot1+2\cdot0=0$. Jadi $A_s=2$ dan $A=|2|=2$ satuan luas. Bila urutan dibalik, selisihnya menjadi $-4$, sehingga luas bertanda $-2$ tetapi luas geometris tetap $2$.</li>
<li><strong>Latihan 1:</strong> Suatu perhitungan menghasilkan $S_1=13$ dan $S_2=21$. Tentukan luas bertanda dan luas geometris.</li>
<li><strong>Latihan 2:</strong> Jelaskan hasil yang benar untuk luas jika jumlah silang menghasilkan selisih nol. Berikan satu susunan tiga titik berbeda yang segaris.</li>
</ul>
<h4>Batas Cakupan</h4><p>Rumus ini menghitung luas berdasarkan batas poligon yang dilalui sesuai urutan titik. Ia tidak dengan sendirinya menjelaskan luas gabungan beberapa komponen atau penanganan lubang. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Subbab A membentuk $S_1$ dan $S_2$, sedangkan subbab ini menafsirkan hasilnya. Hubungan antara orientasi dan tanda determinan juga merupakan konsep dasar geometri komputasi yang dibahas dalam de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4><p>Jangan melupakan faktor $1/2$, mengambil nilai mutlak terlalu dini jika tanda orientasi masih perlu diperiksa, atau menyebut luas bertanda negatif sebagai luas geometris negatif.</p>
</details>

<details>
<summary><h3>C. Contoh segitiga</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan shoelace pada tiga titik dan mengonfirmasi hasilnya dengan alas dan tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung luas segitiga dari koordinat dan menghubungkan hasil shoelace dengan rumus luas segitiga yang telah dikenal.</p>
<h4>Poin bahasan</h4><ul>
<li>Segitiga adalah poligon dengan $n=3$ titik sudut.</li>
<li>Penutupan dari titik ketiga kembali ke titik pertama tetap diperlukan.</li>
<li>Perbandingan dengan alas dan tinggi dapat menjadi pemeriksaan independen.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan titik segitiga berurutan adalah $P_1=(x_1,y_1)$, $P_2=(x_2,y_2)$, dan $P_3=(x_3,y_3)$, dengan $P_4=P_1$. Luas geometrisnya ialah $A=\frac12|x_1y_2+x_2y_3+x_3y_1-y_1x_2-y_2x_3-y_3x_1|$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan tiga hasil kali maju $x_1y_2$, $x_2y_3$, dan $x_3y_1$. Tuliskan tiga hasil kali balik $y_1x_2$, $y_2x_3$, dan $y_3x_1$. Kurangkan jumlah hasil kali balik dari jumlah hasil kali maju, lalu ambil setengah nilai mutlak. Untuk masukan tiga titik, proses memerlukan waktu $O(1)$ dan ruang tambahan $O(1)$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Hitung luas segitiga dengan titik $P_1=(1,1)$, $P_2=(5,2)$, dan $P_3=(3,6)$. Jumlah maju ialah $1\cdot2+5\cdot6+3\cdot1=35$. Jumlah balik ialah $1\cdot5+2\cdot3+6\cdot1=17$. Maka $A_s=(35-17)/2=9$ dan luasnya $9$ satuan luas. Verifikasi: vektor dari $P_1$ ke $P_2$ adalah $(4,1)$ dan ke $P_3$ adalah $(2,5)$; determinannya $4\cdot5-1\cdot2=18$, sehingga setengah nilai mutlaknya juga $9$.</li>
<li><strong>Latihan 1:</strong> Hitung luas segitiga bertitik $(-1,0)$, $(3,0)$, dan $(1,3)$. Verifikasi hasil menggunakan panjang alas dan tinggi.</li>
<li><strong>Latihan 2:</strong> Hitung luas segitiga bertitik $(0,0)$, $(2,2)$, dan $(4,4)$. Jelaskan hubungan hasil dengan posisi ketiga titik.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh ini hanya memerlukan tiga titik. Untuk poligon dengan lebih banyak titik, prinsip pasangan berurutan tetap sama, tetapi jumlah sukunya bertambah. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Contoh memperlihatkan bahwa shoelace sesuai dengan setengah nilai mutlak determinan dua vektor sisi segitiga. Gagasan determinan dan orientasi tersebut merupakan dasar perhitungan luas poligon dalam geometri komputasi.</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan suku penutup $x_3y_1$ atau $y_3x_1$. Pada verifikasi alas dan tinggi, tinggi harus tegak lurus terhadap garis alas, bukan sekadar jarak vertikal kecuali alasnya horizontal.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah mendeteksi kesalahan urutan, tanda, penutupan, dan aritmetika melalui pemeriksaan yang dapat diulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan sederhana agar hasil hitung luas konsisten dengan masukan dan sifat geometris poligon.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa bahwa setiap sisi menghubungkan dua titik bertetangga, termasuk sisi penutup.</li>
<li>Bandingkan tanda luas bertanda dengan arah urutan titik yang diketahui.</li>
<li>Gunakan contoh khusus atau batas luas untuk menemukan kekeliruan besar.</li>
<li>Bedakan pemeriksaan aritmetika dari pembuktian bahwa poligon memenuhi asumsi sederhana.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Nilai $D=S_1-S_2$ adalah determinan berorientasi total dan $A_s=D/2$. Membalik urutan seluruh titik mengubah tanda $D$ tetapi tidak mengubah $|D|$. Menggeser semua titik dengan vektor yang sama juga tidak mengubah luas, selama koordinat dan urutan titik tetap mewakili poligon yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan berikut secara berurutan: pastikan titik pertama muncul kembali sebagai pasangan setelah titik terakhir; hitung kembali $S_1$ dan $S_2$ secara terpisah; pastikan $A=|S_1-S_2|/2$ tidak negatif; balik urutan titik dan pastikan luas geometris tidak berubah; bila memungkinkan, cocokkan dengan rumus alas kali tinggi untuk segitiga atau persegi panjang. Untuk memeriksa invarian translasi, tambahkan konstanta yang sama pada semua koordinat lalu ulangi hitungan; luas seharusnya sama.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk persegi panjang $(0,0),(4,0),(4,3),(0,3)$, diperoleh $S_1=24$, $S_2=0$, sehingga $A=12$. Jika semua titik digeser dengan $(2,-1)$ menjadi $(2,-1),(6,-1),(6,2),(2,2)$, jumlah maju adalah $2(-1)+6(2)+6(2)+2(-1)=20$ dan jumlah balik adalah $(-1)6+(-1)6+2(2)+2(2)=-12$. Maka $A=|20-(-12)|/2=16$? Perhitungan ini menunjukkan pemeriksaan translasi gagal; telusuri kembali: suku maju yang benar ialah $2(-1)+6(2)+6(2)+2(-1)=20$, sedangkan suku balik yang benar ialah $(-1)6+(-1)6+2(2)+2(2)=-12$, sehingga hasil $16$. Karena translasi semestinya mempertahankan luas, ada kesalahan pada daftar titik hasil geser: titik terakhir $(2,2)$ menuju titik pertama $(2,-1)$, dan jumlah maju yang benar tetap $20$; hitung ulang daftar awal: $S_1=0+12+12+0=24$, $S_2=0+0+0+0=0$. Pada daftar geser, hasil kali maju adalah $-2+12+12-2=20$, hasil kali balik adalah $-6-6+4+4=-4$, bukan $-12$; maka $A=|20-(-4)|/2=12$. Pemeriksaan berhasil.</li>
<li><strong>Latihan 1:</strong> Suatu program menghasilkan luas berbeda setelah semua titik digeser dengan vektor yang sama. Sebutkan dua bagian implementasi yang perlu diperiksa.</li>
<li><strong>Latihan 2:</strong> Untuk titik poligon yang sama, hasil luas bertanda berubah dari $8$ menjadi $-8$ setelah urutannya dibalik. Apakah hasil ini konsisten? Jelaskan.</li>
</ul>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini membantu menemukan kesalahan hitung, tetapi tidak membuktikan bahwa suatu daftar titik membentuk poligon sederhana. Deteksi perpotongan sisi memerlukan pengujian geometri tambahan. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan orientasi berkaitan dengan uji determinan untuk tiga titik. Sifat penjumlahan determinan juga menjelaskan mengapa pembalikan urutan mengganti tanda, sedangkan nilai mutlak luas tetap.</p>
<h4>Kesalahan umum</h4><p>Contoh pemeriksaan translasi harus menghitung semua suku dengan pasangan dan tanda yang benar. Jangan menerima hasil yang tampak masuk akal tanpa mengecek ulang jumlah antara; satu salah tanda dapat mengubah luas secara substansial.</p>
</details>

<details>
<summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menuliskan prosedur shoelace yang menerima titik berurutan dan mengeluarkan luas geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah rumus menjadi algoritme eksplisit yang dapat diterapkan dengan tangan atau diterjemahkan menjadi program.</p>
<h4>Poin bahasan</h4><ul>
<li>Masukan terdiri atas bilangan titik dan pasangan koordinat.</li>
<li>Akumulator untuk jumlah maju dan balik dimulai dari nol.</li>
<li>Indeks pasangan berikutnya kembali ke titik pertama setelah titik terakhir.</li>
<li>Waktu komputasi $O(n)$ dan ruang tambahan $O(1)$ jika titik dibaca berurutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Masukan adalah daftar $P_1,\ldots,P_n$, dengan $n\geq3$, dalam urutan keliling. Variabel $S_1$ dan $S_2$ menampung jumlah silang. Jika daftar disimpan dalam indeks $0,\ldots,n-1$, indeks berikutnya untuk $i$ adalah $(i+1)\bmod n$.</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritme: tetapkan $S_1\gets0$ dan $S_2\gets0$. Untuk $i=0,\ldots,n-1$, tetapkan $j\gets(i+1)\bmod n$, lalu perbarui $S_1\gets S_1+x_i y_j$ dan $S_2\gets S_2+y_i x_j$. Setelah perulangan, keluarkan $|S_1-S_2|/2$. Untuk mendapatkan luas bertanda, keluarkan $(S_1-S_2)/2$. Setiap iterasi melakukan jumlah operasi aritmetika konstan, sehingga waktu total $O(n)$; hanya beberapa variabel tambahan yang diperlukan, sehingga ruang tambahannya $O(1)$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Jalankan algoritme pada $(0,0),(4,0),(4,3),(0,3)$. Mulai $S_1=S_2=0$. Iterasi pasangan titik ke-1 dan ke-2 menambah $0$ dan $0$; pasangan ke-2 dan ke-3 menambah $12$ dan $0$; pasangan ke-3 dan ke-4 menambah $12$ dan $0$; pasangan ke-4 dan ke-1 menambah $0$ dan $0$. Akhirnya $S_1=24$, $S_2=0$, dan keluaran luas $12$ satuan luas. Algoritme melakukan empat iterasi, konsisten dengan $O(n)$.</li>
<li><strong>Latihan 1:</strong> Tuliskan pseudocode yang mengeluarkan luas bertanda sekaligus luas geometris untuk $n$ titik. Nyatakan kondisi indeks yang menutup pasangan terakhir.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa pembacaan titik satu per satu cukup untuk menghitung luas dengan ruang tambahan $O(1)$ jika titik pertama disimpan untuk penutupan dan titik sebelumnya disimpan untuk pasangan berikutnya.</li>
</ul>
<h4>Batas Cakupan</h4><p>Algoritme mengasumsikan koordinat tersedia dalam representasi numerik yang mendukung operasi tambah, kali, dan pembagian dua. Penanganan overflow bilangan bulat, ketelitian floating-point, validasi poligon sederhana, dan format berkas tidak dibahas. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Langkah algoritme merangkum subbab A dan B. Analisis $O(n)$ mengikuti jumlah titik yang diproses satu kali, sesuai cara analisis algoritme geometri komputasi pada de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4><p>Pastikan indeks terakhir kembali ke nol, bukan keluar dari rentang daftar. Jangan menginisialisasi akumulator dari koordinat pertama, jangan mengubah akumulator menjadi bilangan bulat yang memotong pecahan, dan jangan membagi hasil sebelum seluruh jumlah selesai.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Uji titik di dalam poligon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi titik terhadap poligon sederhana dalam bidang menggunakan uji paritas sinar mendatar, termasuk perhitungan perpotongan, penanganan titik pada batas, dan pemeriksaan hasil secara visual. Konvensi yang dipakai memisahkan hasil “di dalam”, “di luar”, dan “pada batas”; uji paritas berlaku untuk poligon sederhana dan tidak dengan sendirinya menetapkan aturan isi untuk poligon bersarang atau poligon berorientasi sendiri. Pembahasan mengikuti materi geometri komputasi pada de Berg et al. (2008), Mount (2007), dan O’Rourke (2011); kurva Bézier dari Pomax (2023) bukan objek utama bab ini.</p>

<details>
<summary><h3>A. Aturan sinar mendatar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan prinsip paritas dan konvensi yang membuat penghitungan perpotongan sinar konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana posisi titik uji ditentukan dengan menghitung banyaknya perpotongan antara poligon dan sinar yang berawal di titik tersebut.</p>
<h4>Poin bahasan</h4><ul>
<li>Untuk titik uji $q=(q_x,q_y)$, ambil sinar mendatar ke kanan, yaitu titik-titik $(x,q_y)$ dengan $x&gt;q_x$.</li>
<li>Jika $q$ tidak berada pada batas poligon dan setiap perpotongan dihitung dengan konvensi konsisten, jumlah perpotongan ganjil berarti di dalam, sedangkan jumlah genap berarti di luar.</li>
<li>Gunakan aturan setengah terbuka pada rentang koordinat vertikal setiap sisi: sisi aktif bila salah satu ujung memenuhi $y_i\le q_y$ dan ujung lainnya memenuhi $q_y&lt;y_j$, atau sebaliknya. Dengan demikian, titik sudut yang sejajar dengan sinar tidak dihitung dua kali.</li>
<li>Sisi horizontal tidak mengubah paritas dan tidak dipakai sebagai sisi aktif dalam penghitungan silang. Namun, sisi itu tetap harus diperiksa untuk mendeteksi titik yang berada pada batas.</li>
<li>Uji paritas mengasumsikan poligon sederhana, yaitu sisi tidak berpotongan selain pada titik sudut yang berurutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan poligon memiliki simpul berurutan $v_i=(x_i,y_i)$, untuk $i=0,\ldots,n-1$, dengan sisi dari $v_i$ ke $v_{i+1}$ dan indeks dihitung modulo $n$. Titik uji adalah $q=(q_x,q_y)$. Sinar uji memotong sisi pada posisi dengan absis lebih besar daripada $q_x$. Banyaknya perpotongan yang dihitung dengan aturan setengah terbuka dinyatakan $c$; untuk titik yang bukan pada batas, hasilnya adalah di dalam jika $c\bmod 2=1$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi, aktifkan sisi hanya jika $(y_i\le q_y&lt;y_{i+1})$ atau $(y_{i+1}\le q_y&lt;y_i)$. Ketaksamaan ketat di satu ujung mencegah satu titik sudut dihitung oleh kedua sisi yang bertemu di sana. Jika sisi aktif dan titik potong berada di kanan $q$, paritas dibalik. Sisi horizontal tidak pernah memenuhi syarat aktif. Sebelum menyimpulkan di dalam atau di luar, periksa secara terpisah apakah $q$ terletak pada salah satu sisi. Untuk poligon dengan $n$ sisi, pemindaian langsung memerlukan $O(n)$ waktu dan $O(1)$ ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil persegi dengan simpul berurutan $(0,0),(4,0),(4,3),(0,3)$ dan titik $q=(2,1)$. Sinar ke kanan memotong sisi tegak $x=4$ pada $(4,1)$; sisi tegak $x=0$ berada di kiri titik uji. Maka $c=1$, ganjil, sehingga $q$ di dalam. Persegi memiliki $n=4$ sisi, sehingga pemindaian membutuhkan paling banyak empat pemeriksaan sisi, yaitu $O(4)=O(n)$.</li>
<li><strong>Latihan 1:</strong> Untuk persegi yang sama, tentukan hasil uji paritas bagi titik $(5,1)$ dan jelaskan jumlah perpotongannya.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa titik sudut dengan ordinat yang sama dengan ordinat sinar perlu ditangani menggunakan aturan setengah terbuka.</li>
</ul>
<h4>Batas Cakupan</h4><p>Aturan ini mengklasifikasikan titik terhadap poligon sederhana. Poligon yang memiliki lubang atau aturan isi khusus memerlukan konvensi tambahan, misalnya aturan orientasi atau aturan genap-ganjil yang ditetapkan untuk seluruh batas. (Rujukan utama: O'Rourke (2011); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4><p>Subbab B mengubah prinsip ini menjadi uji koordinat yang dapat diprogram; Subbab D menambahkan klasifikasi eksplisit untuk titik pada batas.</p>
<h4>Kesalahan umum</h4><p>Menghitung setiap sisi yang menyentuh sinar tanpa aturan ujung dapat membuat titik sudut dihitung dua kali. Menganggap sisi horizontal sebagai perpotongan biasa juga dapat memberi hasil paritas yang keliru.</p>
</details>

<details>
<summary><h3>B. Menghitung perpotongan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan pengujian sisi aktif dan posisi perpotongan tanpa membagi dengan selisih ordinat yang tidak diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan prosedur numerik untuk memutuskan apakah satu sisi menyumbang satu perpotongan di sebelah kanan titik uji.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa lebih dahulu apakah ordinat $q_y$ berada dalam rentang setengah terbuka sisi.</li>
<li>Untuk sisi aktif, bandingkan absis titik potong dengan $q_x$.</li>
<li>Gunakan perkalian silang untuk menghindari pembagian dalam perbandingan.</li>
<li>Bedakan kebijakan aritmetika eksak dari toleransi pada koordinat pecahan yang disimpan sebagai bilangan titik-mengambang.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk sisi dari $a=(x_a,y_a)$ ke $b=(x_b,y_b)$, ordinat titik potong dengan garis $y=q_y$ adalah $q_y$. Jika $y_a\ne y_b$, absis titik potongnya ialah $x_* = x_a+(q_y-y_a)(x_b-x_a)/(y_b-y_a)$. Kondisi sisi aktif menjamin garis horizontal melewati rentang vertikal sisi, bukan sisi horizontal itu sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji terlebih dahulu $A=(y_a\le q_y&lt;y_b)$ dan $B=(y_b\le q_y&lt;y_a)$. Sisi aktif tepat ketika $A$ atau $B$ benar. Untuk menguji apakah $x_*&gt;q_x$ tanpa membagi, tetapkan $D=(x_b-x_a)(q_y-y_a)-(q_x-x_a)(y_b-y_a)$. Jika $y_b&gt;y_a$, maka $x_*&gt;q_x$ tepat ketika $D&gt;0$; jika $y_b&lt;y_a$, tandanya berbalik dan syaratnya $D&lt;0$. Bila syarat terpenuhi, balikkan nilai paritas. Titik pada batas harus sudah ditangani dengan uji tersendiri, karena kesamaan $x_*=q_x$ bukan perpotongan di kanan. Dalam implementasi bilangan bulat, perkalian silang dapat dihitung secara eksak bila tipe bilangan cukup lebar untuk menghindari luapan. Dalam aritmetika titik-mengambang, toleransi harus dipilih sesuai skala data, bukan dianggap sebagai konstanta universal.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk sisi $a=(4,0)$, $b=(4,3)$ dan titik $q=(2,1)$, berlaku $0\le1&lt;3$, sehingga sisi aktif. Titik potong memiliki $x_*=4+(1-0)(4-4)/(3-0)=4$. Karena $4&gt;2$, sisi menyumbang satu perpotongan. Pada rumus tanpa pembagian, $D=(4-4)(1-0)-(2-4)(3-0)=6&gt;0$, sehingga hasil yang sama diperoleh.</li>
<li><strong>Latihan 1:</strong> Hitung apakah sisi dari $(0,0)$ ke $(0,3)$ menyumbang perpotongan untuk $q=(2,1)$.</li>
<li><strong>Latihan 2:</strong> Untuk sisi dari $(1,0)$ ke $(5,4)$ dan titik $q=(2,2)$, tentukan sisi aktif dan bandingkan absis perpotongan dengan $q_x$.</li>
</ul>
<h4>Batas Cakupan</h4><p>Rumus ini menguji satu ruas garis pada satu waktu. Ia tidak menangani langsung kurva Bézier; untuk batas kurvilinear diperlukan prosedur perpotongan kurva dan aturan penghitungan yang sesuai. (Rujukan utama: O'Rourke (2011); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4><p>Rumus ini merupakan inti implementasi pemindaian pada Subbab A dan dipakai untuk memverifikasi hitungan pada contoh di Subbab C.</p>
<h4>Kesalahan umum</h4><p>Menguji rentang vertikal secara inklusif pada kedua ujung dapat menggandakan perhitungan di titik sudut. Membagi dengan $y_b-y_a$ tanpa lebih dahulu menyingkirkan sisi horizontal dapat menyebabkan pembagian dengan nol.</p>
</details>

<details>
<summary><h3>C. Contoh titik di dalam</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelusuri uji paritas pada poligon konkret dan membedakan hasilnya dari pemeriksaan batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempraktikkan pemindaian seluruh sisi, pencatatan sisi yang memotong sinar, dan penarikan kesimpulan dari paritas.</p>
<h4>Poin bahasan</h4><ul>
<li>Sisi diperiksa satu per satu menurut urutan simpul poligon.</li>
<li>Hanya sisi aktif dengan titik potong di kanan titik uji yang menambah hitungan.</li>
<li>Daftar perpotongan dapat dipakai sebagai jejak audit untuk hasil akhir.</li>
<li>Hasil hitungan perlu dilengkapi uji batas agar titik pada sisi tidak disalahartikan sebagai titik di dalam atau di luar.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan poligon sederhana $P$ dengan simpul $v_0,\ldots,v_{n-1}$ dan titik uji $q$. Tulis $I_i=1$ jika sisi ke-$i$ aktif dan memotong sinar di kanan $q$, serta $I_i=0$ jika tidak. Jumlah perpotongan ialah $c=\sum_{i=0}^{n-1}I_i$.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dengan $c=0$. Untuk setiap sisi, periksa aturan setengah terbuka pada ordinat. Jika sisi aktif, hitung atau bandingkan absis perpotongan; tambahkan satu hanya jika perpotongan berada di kanan titik. Setelah seluruh sisi diperiksa, klasifikasikan titik bukan-batas sebagai di dalam ketika $c$ ganjil dan di luar ketika $c$ genap. Prosedurnya memerlukan $O(n)$ waktu dan $O(1)$ ruang tambahan di luar penyimpanan poligon.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Gunakan poligon $P$ dengan simpul $(0,0),(6,0),(6,4),(3,2),(0,4)$ dan titik $q=(2,1)$. Sisi bawah horizontal tidak aktif. Sisi kanan dari $(6,0)$ ke $(6,4)$ aktif karena $0\le1&lt;4$ dan memotong sinar di $(6,1)$, sehingga menambah satu. Sisi dari $(6,4)$ ke $(3,2)$ tidak aktif karena seluruh rentang ordinatnya di atas $1$. Sisi dari $(3,2)$ ke $(0,4)$ juga tidak aktif. Sisi kiri dari $(0,4)$ ke $(0,0)$ aktif karena $0\le1&lt;4$, tetapi titik potongnya $(0,1)$ berada di kiri $q$. Jadi $c=1$ dan titik $q$ berada di dalam. Poligon memiliki lima sisi, maka pemindaian menguji paling banyak lima sisi, yaitu $O(5)=O(n)$.</li>
<li><strong>Latihan 1:</strong> Pada poligon contoh, tentukan hasil untuk $q=(5,1)$ dengan menghitung perpotongan ke kanan.</li>
<li><strong>Latihan 2:</strong> Pada poligon contoh, periksa apakah $q=(3,3)$ di dalam, di luar, atau pada batas. Tunjukkan sisi yang menentukan hasil.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh memakai koordinat bilangan bulat dan poligon sederhana tanpa lubang. Kesimpulan paritas tidak menggantikan validasi bahwa urutan simpul memang membentuk batas poligon yang dimaksud. (Rujukan utama: O'Rourke (2011); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4><p>Contoh ini menggabungkan aturan paritas pada Subbab A dengan uji koordinat pada Subbab B; pemeriksaan batas yang lebih sistematis diberikan pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Mencatat semua sisi aktif sebagai perpotongan tanpa memeriksa apakah titik potong berada di kanan titik uji dapat mengubah hasil. Sisi yang aktif di sebelah kiri tetap tidak menambah hitungan sinar ke kanan.</p>
</details>

<details>
<summary><h3>D. Memeriksa kasus tepi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara mengenali titik pada sisi atau titik sudut sebelum menerapkan keputusan paritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah titik pada batas poligon diklasifikasikan secara keliru sebagai titik di dalam atau di luar.</p>
<h4>Poin bahasan</h4><ul>
<li>Uji keanggotaan pada setiap ruas sebelum menjalankan atau menafsirkan uji paritas.</li>
<li>Gunakan determinan untuk menguji kolinearitas dan rentang koordinat untuk memastikan titik berada di antara kedua ujung sisi.</li>
<li>Titik sudut termasuk batas karena merupakan ujung dari setidaknya satu sisi.</li>
<li>Nyatakan kebijakan aplikasi secara eksplisit: “di dalam” dapat didefinisikan sebagai interior saja atau sebagai interior beserta batas, tetapi keduanya tidak boleh dicampur.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk titik $q$ dan sisi $a b$, determinan orientasi ialah $\operatorname{orient}(a,b,q)=(x_b-x_a)(q_y-y_a)-(y_b-y_a)(q_x-x_a)$. Nilai nol berarti ketiga titik kolinear dalam aritmetika eksak. Titik $q$ berada pada ruas $ab$ jika determinan nol dan kedua koordinatnya berada di antara koordinat ujung yang bersesuaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi $ab$, periksa $\operatorname{orient}(a,b,q)=0$ serta $\min(x_a,x_b)\le q_x\le\max(x_a,x_b)$ dan $\min(y_a,y_b)\le q_y\le\max(y_a,y_b)$. Jika semua syarat terpenuhi, keluarkan hasil “pada batas” dan jangan memaksakan label interior atau eksterior. Jika tidak ada sisi yang memenuhi, jalankan uji paritas. Pemeriksaan langsung terhadap $n$ sisi berbiaya $O(n)$; bila pemeriksaan batas dan paritas dilakukan dalam satu pemindaian, asimtotiknya tetap $O(n)$. Untuk data titik-mengambang, pengujian determinan dekat nol memerlukan kebijakan ketelitian yang didokumentasikan.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Pada persegi bersimpul $(0,0),(4,0),(4,3),(0,3)$, uji $q=(4,1)$ terhadap sisi tegak dari $a=(4,0)$ ke $b=(4,3)$. Determinan bernilai $(4-4)(1-0)-(3-0)(4-4)=0$. Koordinatnya memenuhi $4\le4\le4$ dan $0\le1\le3$, sehingga titik berada pada ruas dan hasilnya “pada batas”, bukan keputusan dari paritas. Untuk empat sisi, pemeriksaan langsung memerlukan paling banyak empat uji orientasi.</li>
<li><strong>Latihan 1:</strong> Dengan persegi yang sama, tentukan apakah $(4,3)$ merupakan titik pada batas dan sebutkan dua sisi yang memuatnya.</li>
<li><strong>Latihan 2:</strong> Uji apakah $(5,1)$ berada pada sisi tegak $x=4$ menggunakan determinan dan syarat rentang koordinat.</li>
</ul>
<h4>Batas Cakupan</h4><p>Uji ini menganggap sisi berupa ruas garis lurus dan koordinat titik serta simpul berada pada sistem koordinat yang sama. Penanganan ketidakpastian pengukuran membutuhkan toleransi atau aritmetika predikat robust yang ditentukan sesuai aplikasi. (Rujukan utama: O'Rourke (2011); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4><p>Subbab ini melengkapi seluruh contoh uji paritas sebelumnya dan menyediakan syarat awal sebelum hasil di dalam atau di luar dilaporkan.</p>
<h4>Kesalahan umum</h4><p>Kolinearitas saja tidak cukup: titik yang segaris dengan sisi tetapi berada di luar rentang ruas bukan titik pada batas. Sebaliknya, mengabaikan titik sudut dapat menghasilkan klasifikasi yang tidak konsisten.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan gambar sebagai pemeriksaan visual yang melengkapi, bukan menggantikan, perhitungan geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengajarkan cara memvisualisasikan poligon, titik uji, dan sinar agar kesalahan urutan simpul atau perhitungan perpotongan mudah ditemukan.</p>
<h4>Poin bahasan</h4><ul>
<li>Gambar simpul dalam urutan yang diberikan dan hubungkan simpul terakhir kembali ke simpul pertama.</li>
<li>Tandai titik uji dan sinar mendatar ke kanan; tunjukkan setiap perpotongan yang benar-benar dihitung.</li>
<li>Bandingkan jumlah perpotongan yang tampak dengan daftar sisi yang dinyatakan aktif oleh prosedur.</li>
<li>Gunakan gambar untuk menemukan kekeliruan input, tetapi gunakan koordinat dan uji numerik untuk menetapkan hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Sketsa pemeriksaan menampilkan batas poligon $P$, titik uji $q$, sinar $\rho_q=\{(x,q_y):x&gt;q_x\}$, serta himpunan perpotongan yang dihitung menurut aturan setengah terbuka. Sumbu dan skala sebaiknya mempertahankan posisi relatif koordinat; jika sumbu vertikal pada layar dibalik, label koordinat tetap harus dibedakan dari arah piksel.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar poligon dengan menutup sisi antara simpul terakhir dan pertama. Tandai titik uji, lalu tarik sinar mendatar ke kanan. Catat perpotongan berdasarkan uji sisi aktif, bukan semata-mata berdasarkan kesan visual pada titik sudut. Hitung jumlah yang dicatat dan cocokkan paritasnya dengan hasil algoritme. Jika gambar tidak cocok, periksa urutan simpul, sisi penutup, skala sumbu, koordinat titik, serta perlakuan titik sudut dan batas. Visualisasi tidak mengubah kompleksitas algoritme; keputusan numerik tetap memerlukan paling banyak $n$ pemeriksaan sisi, yaitu $O(n)$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk poligon pada Subbab C dan $q=(2,1)$, gambar garis horizontal $y=1$ dari $x=2$ ke kanan. Garis itu bertemu batas di $(6,1)$, sedangkan perpotongan batas pada $(0,1)$ berada di kiri titik uji dan tidak termasuk sinar. Gambar memperlihatkan satu perpotongan ke kanan; hitungan koordinat pada Subbab C juga memberi $c=1$, sehingga hasil terverifikasi di dalam.</li>
<li><strong>Latihan 1:</strong> Gambar persegi $(0,0),(4,0),(4,3),(0,3)$ dan sinar untuk $q=(5,1)$. Cocokkan gambar dengan hasil hitungan.</li>
<li><strong>Latihan 2:</strong> Buat sketsa untuk titik uji yang ordinatnya sama dengan ordinat sebuah titik sudut, lalu jelaskan bagaimana aturan setengah terbuka menghindari hitungan ganda.</li>
</ul>
<h4>Batas Cakupan</h4><p>Sketsa dua dimensi membantu inspeksi, tetapi tidak membuktikan ketepatan aritmetika untuk koordinat berskala besar atau hampir kolinear. Pengujian formal tetap menggunakan predicate dan konvensi batas yang dinyatakan. (Rujukan utama: O'Rourke (2011); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4><p>Subbab ini menjadi pemeriksaan akhir untuk prosedur pada Subbab B dan contoh pada Subbab C, sementara Subbab D memastikan titik pada batas dikenali terpisah.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan gambar yang tidak berskala dapat menyembunyikan perpotongan atau membuat titik tampak berada pada batas. Menghitung perpotongan yang tampak menyentuh titik sudut tanpa menerapkan konvensi setengah terbuka juga dapat bertentangan dengan hasil algoritme.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Convex hull secara sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas convex hull untuk himpunan titik pada bidang, dengan prosedur monotone chain, contoh hitungan, pemeriksaan hasil, dan analisis waktu; bahasan dibatasi pada geometri dua dimensi dan tidak mencakup kurva Bézier atau struktur dimensi lebih tinggi.</p>

<details>
<summary><h3>A. Selubung terluar titik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan arti convex hull sebagai wilayah cembung terkecil yang memuat semua titik masukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami objek yang dihitung oleh algoritma convex hull dan membedakan titik sudut hull dari titik yang berada di bagian dalam atau pada sisi hull.</p>
<h4>Poin bahasan</h4><ul>
<li>Himpunan titik masukan dapat mencakup titik dalam, titik pada sisi, dan titik sudut.</li>
<li>Convex hull adalah irisan semua himpunan cembung yang memuat titik-titik masukan; pada bidang, hasilnya berupa titik, ruas garis, atau poligon cembung.</li>
<li>Urutan titik sudut mengelilingi batas hull, bukan urutan masukan semula.</li>
<li>Untuk himpunan hingga, setiap titik masukan berada di dalam atau pada batas hull.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $P=\{p_1,\ldots,p_n\}\subset\mathbb{R}^2$. Convex hull-nya ditulis $\operatorname{conv}(P)$ dan dapat didefinisikan sebagai semua kombinasi konveks titik-titik masukan: $\operatorname{conv}(P)=\{\sum_{i=1}^{n}\lambda_i p_i:\lambda_i\ge 0,\ \sum_{i=1}^{n}\lambda_i=1\}$. Secara geometris, hull adalah selubung cembung terkecil yang memuat $P$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menggambarkan hull secara sederhana, bayangkan karet gelang yang direntangkan mengelilingi paku pada titik-titik masukan: bentuk batasnya adalah hull. Analogi ini menjelaskan bentuk hasil, bukan prosedur komputasi. Komputasi memerlukan uji orientasi dan aturan penanganan titik segaris. Definisi dan algoritma hull bidang dibahas dalam de Berg et al. (2008) dan catatan kuliah Mount (2007).</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Ambil $P=\{(0,0),(2,0),(2,2),(0,2),(1,1)\}$. Titik $(1,1)$ berada di pusat persegi, sedangkan empat titik lainnya membentuk batas persegi. Jadi $\operatorname{conv}(P)$ adalah persegi dengan titik sudut $(0,0),(2,0),(2,2),(0,2)$; titik pusat bukan titik sudut hull.</li>
<li><strong>Latihan 1:</strong> Tentukan bentuk hull dari $\{(1,1),(4,1),(2,3)\}$ dan sebutkan titik sudutnya.</li>
<li><strong>Latihan 2:</strong> Tentukan apakah hull dari $\{(0,0),(1,0),(2,0)\}$ berupa poligon berluas positif atau ruas garis.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan definisi dan bentuk hull, tetapi belum menyajikan implementasi lengkap atau pembuktian algoritma. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Definisi ini menjadi sasaran prosedur pemilihan titik pada Subbab B dan acuan untuk memeriksa hasil pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua titik masukan harus menjadi titik sudut hull. Titik interior, seperti $(1,1)$ pada contoh, tetap termasuk wilayah hull tetapi tidak menjadi titik sudutnya.</p>
</details>

<details>
<summary><h3>B. Memilih titik pembentuk</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara membangun batas hull dengan mengurutkan titik dan mempertahankan belokan yang benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan prosedur monotone chain yang menentukan titik-titik sudut hull secara sistematis, termasuk aturan untuk titik segaris.</p>
<h4>Poin bahasan</h4><ul>
<li>Urutkan titik menurut koordinat $x$ menaik, lalu koordinat $y$ menaik sebagai pemutus seri.</li>
<li>Bangun rantai bawah dari kiri ke kanan dan rantai atas dari kanan ke kiri.</li>
<li>Gunakan hasil kali silang untuk menentukan apakah tiga titik membentuk belokan kiri, kanan, atau segaris.</li>
<li>Hapus titik tengah ketika belokan melanggar syarat rantai cembung.</li>
<li>Jika hanya titik sudut ekstrem yang diinginkan, hapus titik segaris pada sisi dengan syarat uji yang ketat.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk titik $a=(a_x,a_y)$, $b=(b_x,b_y)$, dan $c=(c_x,c_y)$, definisikan $\operatorname{cross}(a,b,c)=(b_x-a_x)(c_y-a_y)-(b_y-a_y)(c_x-a_x)$. Nilai positif berarti belokan kiri, nilai negatif berarti belokan kanan, dan nol berarti segaris. Dalam rantai bawah, selama tiga titik terakhir memiliki $\operatorname{cross}\le 0$, hapus titik tengah; dalam rantai atas, gunakan aturan yang sama pada urutan terbalik. Aturan ini membuang titik segaris pada sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur monotone chain: (1) urutkan titik secara leksikografis; (2) pindai urutan tersebut untuk membentuk rantai bawah, sambil menghapus titik tengah selama hasil kali silang tiga titik terakhir $\le 0$; (3) pindai urutan terbalik dengan aturan identik untuk rantai atas; (4) gabungkan kedua rantai dengan tidak mengulang titik ujung. Jika semua titik segaris, hasil dengan aturan ini hanya menyimpan dua titik ekstrem. Titik duplikat sebaiknya dihapus sebelum pemindaian. Uji orientasi dan konstruksi hull merupakan teknik dasar dalam literatur geometri komputasi, termasuk de Berg et al. (2008) dan Mount (2007).</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk $a=(0,0)$, $b=(1,1)$, $c=(2,0)$, diperoleh $\operatorname{cross}(a,b,c)=(1)(0)-(1)(2)=-2$. Jadi terjadi belokan kanan. Jika ketiganya sedang berada di rantai bawah dalam urutan tersebut, titik tengah $b$ dihapus. Hasil kali silang bernilai $-2$, sehingga bukan kasus segaris.</li>
<li><strong>Latihan 1:</strong> Hitung $\operatorname{cross}$ untuk $(0,0),(1,0),(1,2)$ dan tentukan arah belokannya.</li>
<li><strong>Latihan 2:</strong> Uraikan urutan titik yang diperiksa ketika daftar terurut $(0,0),(0,2),(2,0),(2,2)$ dipindai untuk rantai bawah.</li>
</ul>
<h4>Batas Cakupan</h4><p>Prosedur ini mengasumsikan koordinat bidang dan perbandingan yang konsisten; strategi untuk data numerik dengan galat pembulatan besar tidak dibahas. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Subbab C menerapkan prosedur ini pada lima titik, sementara Subbab E menaksir biaya pengurutan dan pemindaian.</p>
<h4>Kesalahan umum</h4><p>Mengubah tanda uji orientasi tanpa menyesuaikan urutan pemindaian dapat menghasilkan rantai yang salah. Perhatikan bahwa definisi $\operatorname{cross}$ dan arah urutan menentukan makna tanda.</p>
</details>

<details>
<summary><h3>C. Contoh lima titik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjalankan monotone chain pada lima titik dan memperlihatkan perubahan daftar rantai secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menelusuri pengurutan, pengujian orientasi, penghapusan titik, dan penggabungan rantai pada satu masukan kecil.</p>
<h4>Poin bahasan</h4><ul>
<li>Masukan terdiri atas empat sudut persegi dan satu titik pusat.</li>
<li>Urutan leksikografis menentukan urutan pemrosesan yang dapat diulang.</li>
<li>Uji hasil kali silang menghapus titik yang membuat rantai berbelok ke arah yang salah.</li>
<li>Rantai atas dan bawah berbagi dua titik ekstrem, yang tidak boleh diduplikasi saat digabungkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan $P=\{A=(0,0),B=(2,0),C=(2,2),D=(0,2),E=(1,1)\}$. Urutan leksikografisnya adalah $A,D,E,B,C$. Nilai hasil kali silang dihitung dengan definisi Subbab B; satu unit luas berorientasi terkait dengan tiap nilai tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Rantai bawah memproses $A,D,E,B,C$. Setelah $A,D,E$, didapat $\operatorname{cross}(A,D,E)=0\cdot1-2\cdot1=-2$, sehingga $D$ dihapus. Dengan $A,E,B$, nilainya $\operatorname{cross}(A,E,B)=1\cdot0-1\cdot2=-2$, sehingga $E$ dihapus. Tambahkan $C$: $\operatorname{cross}(A,B,C)=2\cdot2-0\cdot2=4$, jadi rantai bawah ialah $A,B,C$. Untuk rantai atas, pindai $C,B,E,D,A$. Pertama, $\operatorname{cross}(C,B,E)=(-1)(-1)-(-2)(-1)=-1$, maka $B$ dihapus. Berikutnya, $\operatorname{cross}(C,E,D)=(-1)(-1)-(-1)(-2)=-1$, maka $E$ dihapus. Nilai $\operatorname{cross}(C,D,A)=(-2)(-2)-0\cdot(-2)=4$, sehingga rantai atas ialah $C,D,A$. Gabungkan dengan menghilangkan pengulangan ujung: $A,B,C,D$. Titik $E$ tidak berada pada batas hull.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Hasil akhir dari lima titik di atas adalah poligon $A\to B\to C\to D\to A$, yaitu persegi dengan sisi panjang $2$. Luasnya $2\cdot2=4$ satuan luas; titik pusat $E=(1,1)$ berada di dalamnya.</li>
<li><strong>Latihan 1:</strong> Ganti titik pusat $E$ dengan $(1,0)$. Jalankan kembali algoritma dan tentukan apakah titik tersebut menjadi titik sudut, titik pada sisi, atau titik yang dihapus.</li>
<li><strong>Latihan 2:</strong> Untuk titik yang sama, hitung keliling hull akhir dan jelaskan titik mana yang menyumbang sisinya.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh ini memakai koordinat bilangan bulat dan tidak menguji kasus duplikat atau himpunan dengan hanya satu atau dua titik. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Jejak hitungan ini menjadi contoh yang dapat diuji menggunakan kriteria geometris pada Subbab D.</p>
<h4>Kesalahan umum</h4><p>Melaporkan titik pusat sebagai titik sudut hanya karena titik itu termasuk masukan. Titik masukan tidak otomatis berada pada batas hull.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan geometris dan aritmetis untuk memastikan hasil hull masuk akal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa bahwa semua masukan tercakup, urutan batas cembung, dan tidak ada titik sudut yang tertinggal akibat kesalahan prosedur.</p>
<h4>Poin bahasan</h4><ul>
<li>Pastikan setiap titik masukan berada di dalam atau pada batas poligon hasil.</li>
<li>Untuk poligon berorientasi berlawanan arah jarum jam, belokan pada titik sudut harus konsisten.</li>
<li>Titik yang dibuang harus berada di dalam hull atau pada ruas sisi, bukan di luar.</li>
<li>Bandingkan luas dan koordinat ekstrem sebagai pemeriksaan tambahan, bukan pengganti uji hull.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Jika poligon hasil berurutan berlawanan arah jarum jam, maka untuk setiap sisi terarah $u\to v$ dan titik masukan $p$, syarat sisi ialah $\operatorname{cross}(u,v,p)\ge 0$. Nilai nol berarti $p$ segaris dengan sisi. Pemeriksaan ini mengandaikan sisi poligon tersusun berurutan dan poligon tidak degenerat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa hasil: (1) cek semua titik masukan terhadap setiap sisi terarah; (2) pastikan seluruh nilai hasil kali silang tidak negatif untuk orientasi berlawanan arah jarum jam; (3) cek belokan berturut-turut pada poligon; (4) pastikan titik ekstrem koordinat berada pada batas. Pada contoh lima titik, sisi $A\to B\to C\to D$ berorientasi berlawanan arah jarum jam. Untuk titik pusat $E$, nilai terhadap sisi $A\to B$ ialah $\operatorname{cross}(A,B,E)=2$, sehingga berada di sisi dalam; untuk sisi lainnya nilainya juga $2$. Keempat sudut menghasilkan nilai nol pada sisi yang memuatnya dan nilai positif terhadap sisi lain. Luas dengan rumus shoelace adalah $\frac12|0+4+4+0-(0+0+0+0)|=4$, sesuai luas persegi.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Uji sisi $A\to B$, dengan $A=(0,0)$ dan $B=(2,0)$, terhadap $E=(1,1)$. Nilainya $(2)(1)-(0)(1)=2>0$, sehingga $E$ berada di sisi kiri ruas berarah tersebut. Uji sisi-sisi lain memberi nilai positif yang sama; jadi $E$ berada di dalam persegi, bukan di luar.</li>
<li><strong>Latihan 1:</strong> Hitung nilai uji $\operatorname{cross}(B,C,E)$ dan $\operatorname{cross}(C,D,E)$ untuk contoh lima titik.</li>
<li><strong>Latihan 2:</strong> Berikan satu titik yang berada di luar persegi, lalu tunjukkan sisi yang menghasilkan nilai uji negatif.</li>
</ul>
<h4>Batas Cakupan</h4><p>Pemeriksaan titik terhadap sisi memerlukan hingga $O(nh)$ operasi untuk $n$ titik dan hull dengan $h$ sisi; ini bukan langkah yang wajib dilakukan penuh jika implementasi sudah diuji secara terpisah. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan hasil melengkapi contoh Subbab C dan mendukung evaluasi implementasi sebelum kompleksitasnya dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai hasil kali silang nol sebagai bukti titik berada di luar. Nilai nol menunjukkan segaris; posisi dan rentang ruas perlu diperiksa bila membedakan titik pada sisi dari perpanjangan garis.</p>
</details>

<details>
<summary><h3>E. Menaksir waktu proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menaksir waktu monotone chain berdasarkan jumlah titik masukan dan jumlah titik pada hull.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami operasi yang mendominasi waktu proses dan membedakan biaya pengurutan dari biaya pemindaian rantai.</p>
<h4>Poin bahasan</h4><ul>
<li>Pengurutan $n$ titik memerlukan $O(n\log n)$ waktu dengan algoritma pengurutan perbandingan yang umum.</li>
<li>Setelah terurut, pemindaian rantai atas dan bawah memerlukan $O(n)$ waktu.</li>
<li>Setiap titik ditambahkan dan dihapus dalam jumlah terbatas pada tiap pemindaian.</li>
<li>Penyimpanan titik terurut dan rantai memerlukan $O(n)$ ruang.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $n=|P|$ adalah banyak titik masukan setelah duplikat ditangani dan $h$ adalah banyak titik sudut hull. Analisis waktu menyatakan pertumbuhan jumlah operasi saat $n$ membesar, bukan lama dalam detik pada perangkat tertentu. Hasil akhir memuat $h$ titik, dengan $0\le h\le n$ sesuai konvensi untuk masukan degenerat.</p>
<h4>Rumus &amp; prosedur</h4><p>Pengurutan membutuhkan $O(n\log n)$. Kedua pemindaian bersama-sama memerlukan $O(n)$ langkah amortisasi: setiap titik masuk ke rantai, dan jika dihapus, tidak dimasukkan kembali pada pemindaian yang sama. Totalnya $O(n\log n)+O(n)=O(n\log n)$. Ruang tambahan ialah $O(n)$ karena daftar terurut serta rantai menyimpan paling banyak sejumlah linear titik. Analisis ini sesuai dengan pendekatan algoritma hull bidang yang disajikan dalam rujukan geometri komputasi seperti de Berg et al. (2008) dan Mount (2007).</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk lima titik, pengurutan menghasilkan paling banyak urutan lima elemen; sesudahnya kedua rantai memeriksa masing-masing paling banyak lima titik. Kompleksitas asimtotik tetap $O(n\log n)$, yang pada $n=5$ tidak memberi waktu detik tertentu. Jika masukan berisi $n=1000$ titik, ukuran suku pengurutan sebanding dengan $1000\log_2(1000)\approx 9966$ satuan perbandingan, sedangkan pemindaian sebanding dengan $1000$ langkah; angka ini taksiran skala, bukan jumlah operasi persis.</li>
<li><strong>Latihan 1:</strong> Jika jumlah masukan digandakan dari $n$ menjadi $2n$, bandingkan pertumbuhan suku utama $n\log n$ secara simbolis.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa banyak titik sudut $h$ dapat jauh lebih kecil daripada $n$, tetapi algoritma ini tetap harus mengurutkan semua titik masukan.</li>
</ul>
<h4>Batas Cakupan</h4><p>Analisis mengabaikan biaya representasi koordinat dan mengasumsikan operasi perbandingan serta hasil kali silang berbiaya konstan; bilangan dengan presisi arbitrer dapat mengubah model biaya. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Subbab ini menutup bab dengan menghubungkan prosedur Subbab B dan contoh Subbab C ke ukuran masukan yang menentukan skalabilitas.</p>
<h4>Kesalahan umum</h4><p>Mengatakan waktu algoritma selalu $O(h)$ karena hasil hanya memiliki $h$ titik. Titik-titik interior tetap harus dibaca dan diurutkan, sehingga biaya bergantung pada $n$.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Algoritma sapuan garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pola algoritma sapuan garis untuk memproses objek geometri menurut urutan kejadian pada sumbu $x$. Contoh utama adalah menemukan titik perpotongan segmen garis dengan antrean kejadian dan status sapuan; pembahasan mengasumsikan koordinat masukan eksak dan menjelaskan penanganan titik dengan koordinat $x$ sama secara terbatas.</p>

<details>
<summary><h3>A. Mengurutkan kejadian</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan cara merepresentasikan dan mengurutkan kejadian geometris agar sapuan memprosesnya secara deterministik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan urutan pemrosesan ujung segmen dan titik perpotongan, serta menjelaskan bagaimana ikatan koordinat ditangani.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk segmen dengan ujung $p=(x_p,y_p)$ dan $q=(x_q,y_q)$, tetapkan ujung kiri sebagai yang lebih kecil menurut urutan leksikografis: bandingkan $x$ lebih dahulu, lalu $y$.</li>
<li>Masukkan ujung kiri dan kanan setiap segmen ke antrean kejadian. Jika algoritma menemukan perpotongan di masa mendatang, masukkan titik itu juga.</li>
<li>Urutkan kejadian menaik menurut $(x,y)$. Pada koordinat yang sama, kelompokkan semua kejadian di titik tersebut agar tidak ada kejadian yang terlewat akibat urutan arbitrer.</li>
<li>Gunakan pembanding koordinat yang konsisten. Untuk data rasional, perbandingan dapat dilakukan secara eksak tanpa mengubahnya menjadi bilangan pecahan desimal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Antrean kejadian $Q$ adalah himpunan terurut titik yang harus diproses. Untuk segmen $s_i$, tulis $L_i$ dan $R_i$ sebagai ujung kiri dan kanan menurut urutan leksikografis. Suatu kejadian $p$ memiliki himpunan $U(p)$ berisi segmen yang berawal di $p$, $L(p)$ berisi segmen yang berakhir di $p$, dan $C(p)$ berisi segmen yang bagian dalamnya melewati $p$. Jika tidak ada perpotongan, hanya kejadian ujung yang diperlukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan leksikografis didefinisikan oleh $(x_1,y_1)&lt;(x_2,y_2)$ jika $x_1&lt;x_2$, atau jika $x_1=x_2$ dan $y_1&lt;y_2$. Inisialisasi $Q$ dengan seluruh $L_i$ dan $R_i$. Ambil titik terkecil $p$, proses seluruh data yang terkait dengan $p$ sebagai satu kelompok, lalu lanjutkan ke titik terkecil berikutnya. Jika hanya ujung yang diurutkan, pengurutan membutuhkan $O(n\log n)$ waktu dan $O(n)$ ruang untuk $n$ segmen.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Diberikan segmen dengan ujung $s_1:(1,2)$ dan $(5,2)$, serta $s_2:(2,0)$ dan $(4,4)$. Kejadian ujungnya adalah $(1,2),(2,0),(4,4),(5,2)$ menurut urutan leksikografis. Garis kedua memotong garis pertama pada $y=2$: parametrisasinya $(2,0)+t(2,4)$ memberi $t=1/2$, sehingga titiknya $(3,2)$. Jika perpotongan dijadwalkan, urutan lengkapnya menjadi $(1,2),(2,0),(3,2),(4,4),(5,2)$; setiap koordinat meningkat sesuai urutan dan titik perpotongan berada di dalam kedua segmen.</li>
<li><strong>Latihan 1:</strong> Urutkan ujung segmen $(3,1)$ ke $(1,4)$ dan $(2,2)$ ke $(2,5)$ menggunakan aturan leksikografis.</li>
<li><strong>Latihan 2:</strong> Buat daftar kejadian untuk dua segmen yang berbagi ujung $(2,3)$. Jelaskan mengapa kedua data di titik itu sebaiknya diproses sebagai satu kelompok.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan urutan kejadian, bukan struktur antrean prioritas tertentu atau pembuktian lengkap algoritma perpotongan. Penanganan segmen berimpit dan degenerasi umum memerlukan aturan tambahan. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Urutan kejadian menjadi dasar gerak garis sapuan pada Subbab B. Penggunaan urutan leksikografis dan antrean kejadian sejalan dengan kerangka algoritma sapuan yang dibahas dalam de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan hanya berdasarkan $x$ tanpa aturan ikatan, memasukkan ujung kanan sebagai ujung kiri karena label masukan, atau memproses dua segmen yang bertemu pada titik sama seolah-olah kejadian tersebut berbeda.</p>
</details>

<details>
<summary><h3>B. Menyapu dari kiri ke kanan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pembaruan struktur data saat garis sapuan bergerak dan hubungan antara urutan status dengan perpotongan yang mungkin terjadi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan algoritma sapuan untuk melaporkan titik perpotongan pasangan segmen dalam posisi umum, tanpa membandingkan setiap pasangan secara langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis sapuan vertikal melalui posisi $x=x_0$ bergerak dari kiri ke kanan.</li>
<li>Status $T$ menyimpan segmen yang memotong garis sapuan, tersusun menurut koordinat $y$ pada posisi sapuan.</li>
<li>Pada ujung kiri, segmen masuk ke status; pada ujung kanan, segmen dihapus. Setelah pembaruan, periksa pasangan segmen yang bersebelahan dalam urutan status.</li>
<li>Jika dua tetangga berpotongan di sebelah kanan posisi sapuan, jadwalkan titik potongnya sebagai kejadian. Saat memproses perpotongan, tukar urutan kedua segmen dan periksa tetangga baru.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk segmen bukan vertikal $s$ pada absis $x$, tulis $y_s(x)$ sebagai ordinat titik pada segmen tersebut. Status $T(x)$ adalah urutan segmen aktif menurut nilai $y_s(x)$. Asumsi posisi umum di sini berarti tidak ada tiga segmen bertemu pada satu titik, tidak ada dua titik kejadian berbeda dengan absis sama, dan tidak ada segmen vertikal. Kasus tersebut memudahkan uraian, tetapi bukan satu-satunya cara menangani masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk segmen dengan ujung $(x_1,y_1)$ dan $(x_2,y_2)$, dengan $x_1\ne x_2$, ordinatnya adalah $y_s(x)=y_1+\frac{y_2-y_1}{x_2-x_1}(x-x_1)$. Untuk setiap titik kejadian $p$, kumpulkan segmen yang mulai, berakhir, atau berpotongan di sana; laporkan pasangan yang berpotongan di $p$. Hapus segmen berakhir dan segmen yang urutannya berubah, lalu masukkan kembali segmen yang berlanjut atau mulai dalam urutan tepat di kanan $p$. Periksa pasangan tetangga yang baru terbentuk dan jadwalkan perpotongan hanya jika titiknya berada di kanan $p$. Dengan antrean prioritas dan status seimbang, waktu tipikal algoritma pelaporan perpotongan adalah $O((n+k)\log n)$ dan ruang $O(n+k)$, dengan $n$ segmen dan $k$ titik perpotongan yang dilaporkan; batas ini mengandaikan pengelolaan kejadian dan degenerasi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Gunakan $s_1:(1,2)$ ke $(5,2)$ dan $s_2:(2,0)$ ke $(4,4)$. Pada $x=2$, $y_{s_1}(2)=2$ dan $y_{s_2}(2)=0$, sehingga status dari bawah ke atas adalah $s_2,s_1$. Kedua segmen bertetangga. Persamaan ordinat $s_2$ adalah $y=2x-4$, sedangkan $s_1$ adalah $y=2$. Menyamakan ordinat memberi $2x-4=2$, jadi $x=3$ dan $y=2$. Karena $3&gt;2$, jadwalkan $(3,2)$. Pada kejadian itu, kedua segmen bertukar urutan; hasil yang dilaporkan satu titik perpotongan, yaitu $(3,2)$.</li>
<li><strong>Latihan 1:</strong> Pada garis sapuan $x=1$, tentukan urutan status untuk segmen $(0,0)$ ke $(3,3)$ dan $(0,2)$ ke $(3,0)$.</li>
<li><strong>Latihan 2:</strong> Tuliskan syarat yang harus dipenuhi titik potong dua tetangga agar boleh dimasukkan ke antrean kejadian berikutnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Uraian prosedur mengasumsikan posisi umum dan segmen bukan vertikal. Algoritma lengkap untuk segmen vertikal, banyak segmen yang bertemu serentak, atau segmen berimpit memerlukan pengelompokan kejadian dan aturan status yang lebih rinci. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Subbab A menentukan antrean yang digunakan di sini; Subbab C menelusuri pembaruan status pada data kecil. Algoritma sapuan untuk perpotongan segmen dan analisisnya dibahas dalam de Berg et al. (2008) serta catatan kuliah Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa semua pasangan segmen pada setiap kejadian, menganggap urutan status tetap setelah perpotongan, atau menjadwalkan titik potong yang sudah berada di kiri garis sapuan.</p>
</details>

<details>
<summary><h3>C. Contoh kejadian sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelusuri sebuah masukan kecil untuk memperjelas kapan segmen masuk, kapan titik potong dijadwalkan, dan bagaimana status berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mempraktikkan jejak algoritma dengan menghitung titik perpotongan dan urutan status dari koordinat segmen secara eksplisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan masukan tanpa titik kejadian yang memiliki absis sama dan tanpa perpotongan rangkap.</li>
<li>Bedakan kejadian ujung segmen dari kejadian perpotongan.</li>
<li>Catat status sesudah setiap perubahan, bukan hanya daftar titik yang dilaporkan.</li>
<li>Pastikan titik perpotongan berada pada rentang kedua segmen, bukan hanya pada perpanjangan garisnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pakai tiga segmen: $a:(0,1)$ ke $(4,1)$, $b:(1,0)$ ke $(3,4)$, dan $c:(2,3)$ ke $(5,0)$. Notasi $T(x^+)$ menyatakan urutan status tepat di kanan semua kejadian pada absis $x$. Dalam jejak ini, urutan ditulis dari ordinat terendah ke tertinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan segmennya adalah $y_a=1$, $y_b=2x-2$, dan $y_c=5-\frac{2}{3}x$. Untuk pasangan $a,b$, samakan ordinat: $1=2x-2$, sehingga $(x,y)=(\frac{3}{2},1)$. Untuk $a,c$, $1=5-\frac{2}{3}x$ memberi $x=6$, di luar rentang $a$, sehingga tidak ada perpotongan pada segmen. Untuk $b,c$, $2x-2=5-\frac{2}{3}x$ memberi $\frac{8}{3}x=7$, jadi $x=\frac{21}{8}$ dan $y=\frac{13}{4}$. Kedua nilai $x$ berada dalam rentang segmen terkait, maka ada dua perpotongan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Urutan ujung kiri adalah $(0,1)$ untuk $a$, $(1,0)$ untuk $b$, dan $(2,3)$ untuk $c$. Pada $x=1$, $a$ dan $b$ aktif dengan $y_a=1$ dan $y_b=0$, sehingga $T(1^+)=(b,a)$. Titik potong pertama adalah $(\frac{3}{2},1)$; pada titik ini $b$ dan $a$ bertukar urutan. Segmen $c$ mulai pada $(2,3)$, sementara $a$ pada absis itu berada di $y=1$ dan $b$ di $y=2$, jadi urutan awal dari bawah ke atas adalah $(b,a,c)$. Pasangan tetangga $b,c$ menjadwalkan $(\frac{21}{8},\frac{13}{4})$ karena $\frac{21}{8}&gt;2$. Pada titik tersebut $b$ dan $c$ bertukar urutan. Ujung kanan $b$ adalah $(3,4)$ dan ujung kanan $a$ adalah $(4,1)$; keduanya kemudian dihapus dari status. Hasil akhir terverifikasi: tepat dua perpotongan, yaitu $(\frac{3}{2},1)$ dan $(\frac{21}{8},\frac{13}{4})$.</li>
<li><strong>Latihan 1:</strong> Hitung titik potong segmen $(0,0)$ ke $(4,4)$ dan $(0,3)$ ke $(4,1)$. Pastikan nilai parameter berada dalam kedua rentang segmen.</li>
<li><strong>Latihan 2:</strong> Untuk segmen $a$ dan $c$ pada contoh, jelaskan mengapa persamaan garis menghasilkan absis $6$ tetapi algoritma tidak melaporkan perpotongan segmen.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh hanya mencakup segmen bukan vertikal dan kejadian terpisah. Jejak ini mengilustrasikan aturan tetangga, bukan membuktikan bahwa seluruh konfigurasi degenerat dapat diproses dengan aturan sederhana yang sama. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Perhitungan persamaan garis memakai interpolasi linear. Untuk kurva Bézier, posisi titik dan persoalan perpotongan memerlukan representasi serta metode berbeda; pengantar kurva Bézier Pomax (2023) relevan sebagai pembanding, bukan sebagai dasar algoritma sapuan segmen lurus dalam contoh ini.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung perpotongan garis tak terbatas lalu melaporkannya tanpa menguji rentang segmen, salah mengurutkan status setelah dua segmen berpotongan, atau mencampur pecahan eksak dengan pembulatan desimal yang mengubah urutan kejadian.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan aritmetika dan invariant untuk mendeteksi kesalahan implementasi atau penelusuran manual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan titik yang dilaporkan benar-benar berada pada segmen, kejadian diproses berurutan, dan status konsisten dengan posisi sapuan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusikan koordinat titik kandidat ke persamaan kedua garis.</li>
<li>Uji keanggotaan titik pada setiap segmen dengan rentang parameter atau koordinat.</li>
<li>Periksa monotonisitas urutan kejadian dan keunikan daftar hasil yang dilaporkan.</li>
<li>Bandingkan implementasi sapuan dengan pemeriksa sederhana semua pasangan pada masukan kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk segmen $P+t(Q-P)$, titik berada pada segmen jika terdapat $t\in[0,1]$ yang memenuhi koordinat tersebut. Untuk dua segmen bukan paralel, hasil kali silang dapat menguji perpotongan tanpa membagi lebih dahulu: dengan $r=Q-P$, $s=V-U$, dan $w=U-P$, parameter memenuhi $t=\frac{w\times s}{r\times s}$ dan $u=\frac{w\times r}{r\times s}$ apabila $r\times s\ne0$. Di sini $(x_1,y_1)\times(x_2,y_2)=x_1y_2-y_1x_2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pasangan tidak sejajar, perpotongan berada pada kedua segmen tepat jika $0\le t\le1$ dan $0\le u\le1$. Setelah menemukan titik $X=P+t r$, verifikasi dengan substitusi ke kedua representasi parametrik. Pada setiap langkah sapuan, pastikan titik yang diambil dari antrean tidak lebih kecil daripada kejadian sebelumnya, setiap segmen aktif memotong garis $x=x_0$, dan status tersusun menurut $y_s(x_0)$ pada sisi sapuan yang relevan. Untuk uji silang, periksa seluruh $\binom{n}{2}$ pasangan pada masukan kecil; cara ini memerlukan $O(n^2)$ waktu, tetapi sederhana untuk memvalidasi hasil.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Verifikasi perpotongan $s_1:(1,2)$ ke $(5,2)$ dan $s_2:(2,0)$ ke $(4,4)$. Ambil $P=(1,2)$, $r=(4,0)$, $U=(2,0)$, dan $s=(2,4)$. Maka $w=(1,-2)$, $r\times s=16$, $w\times s=1\cdot4-(-2)\cdot2=8$, serta $w\times r=1\cdot0-(-2)\cdot4=8$. Jadi $t=u=1/2$, keduanya berada dalam $[0,1]$, dan $X=P+\frac12r=(3,2)$. Substitusi juga memberi titik yang sama pada segmen kedua: $U+\frac12s=(3,2)$. Hasil lolos pemeriksaan.</li>
<li><strong>Latihan 1:</strong> Terapkan uji parameter pada segmen $(0,0)$ ke $(2,0)$ dan $(3,-1)$ ke $(3,1)$. Apakah perpotongan garisnya termasuk dalam kedua segmen?</li>
<li><strong>Latihan 2:</strong> Untuk masukan empat segmen, sebutkan pemeriksaan sederhana yang dapat membandingkan daftar hasil algoritma sapuan dengan hasil acuan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rumus parameter di atas tidak berlaku langsung ketika $r\times s=0$. Segmen sejajar, segmen kolinear, dan segmen yang berimpit harus ditangani dengan uji khusus; hasil uji silang pada masukan kecil adalah pemeriksaan, bukan pengganti analisis kompleksitas algoritma. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Uji orientasi dan hasil kali silang adalah operasi dasar geometri komputasi yang juga mendukung pengujian posisi relatif objek. Pembahasan algoritma geometri dan asumsi ketepatan komputasi dapat dirujuk pada de Berg et al. (2008) dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kesamaan persamaan garis sudah cukup tanpa menguji parameter segmen, membulatkan parameter sebelum menguji batas, atau mengabaikan kasus penyebut nol pada rumus perpotongan.</p>
</details>

<details>
<summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengarahkan pembaca untuk menulis algoritma secara runtut dengan kondisi, pembaruan struktur data, dan keluaran yang dapat diuji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pseudocode sapuan yang menyatakan secara eksplisit data kejadian, operasi status, syarat penjadwalan, dan hasil yang dilaporkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan masukan, keluaran, dan asumsi geometris sebelum menulis prosedur.</li>
<li>Nyatakan operasi inisialisasi, pengambilan kejadian minimum, pengelompokan titik, pembaruan status, serta pengujian tetangga.</li>
<li>Pastikan perpotongan baru hanya dijadwalkan jika terletak di kanan titik yang sedang diproses.</li>
<li>Nyatakan kompleksitas beserta makna $n$ dan $k$, bukan hanya menuliskan notasi tanpa konteks.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masukan adalah himpunan $S$ berisi $n$ segmen lurus. Keluaran adalah himpunan pasangan segmen yang berpotongan beserta titik perpotongannya; bila beberapa pasangan berbagi satu titik, pasangan-pasangan tersebut tetap dibedakan. $Q$ adalah antrean kejadian dan $T$ adalah status aktif. Operasi $Insert$, $Delete$, dan pencarian tetangga pada $T$ diasumsikan didukung struktur data terurut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerangka pseudocode: (1) masukkan semua ujung segmen ke $Q$; (2) inisialisasi $T$ dan keluaran $R=\varnothing$; (3) selama $Q$ tidak kosong, ambil titik minimum $p$ dan kelompokkan semua data kejadian di $p$; (4) temukan segmen yang bertemu di $p$, tambahkan pasangan yang valid ke $R$; (5) hapus segmen yang berakhir atau yang urutannya berubah di $p$; (6) masukkan segmen yang mulai atau berlanjut dengan urutan tepat di kanan $p$; (7) untuk pasangan tetangga yang relevan, hitung perpotongan dan tambahkan kejadian ke $Q$ hanya jika titiknya lebih besar daripada $p$; (8) kembalikan $R$. Pada asumsi posisi umum, versi pelaporan perpotongan yang menggunakan antrean prioritas dan status terurut memiliki kompleksitas $O((n+k)\log n)$; pseudocode harus menjelaskan bagaimana setiap titik perpotongan dilaporkan satu kali per pasangan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk satu segmen $s:(0,0)$ ke $(2,2)$, antrean awal berisi $(0,0)$ dan $(2,2)$. Pada $(0,0)$, masukkan $s$ ke $T$; tidak ada pasangan tetangga, sehingga tidak ada perpotongan yang dijadwalkan. Pada $(2,2)$, hapus $s$. Keluaran tetap kosong, sesuai fakta bahwa satu segmen tidak membentuk pasangan. Biaya pengurutan dua kejadian adalah $O(1)$ untuk masukan ini; secara umum $n$ segmen menyumbang $2n$ kejadian ujung dan pengurutan awal memerlukan $O(n\log n)$ waktu.</li>
<li><strong>Latihan 1:</strong> Tulis pseudocode untuk prosedur utama dengan masukan segmen bukan vertikal dalam posisi umum. Tandai dengan jelas kapan pasangan segmen ditambahkan ke keluaran.</li>
<li><strong>Latihan 2:</strong> Gunakan segmen $a:(0,1)$ ke $(4,1)$ dan $b:(1,0)$ ke $(3,4)$. Tuliskan urutan kejadian, perubahan status, titik yang dijadwalkan, dan keluaran akhir. Verifikasi titik potong dengan substitusi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Latihan menilai ketepatan alur, bukan rincian implementasi pustaka struktur data atau pembuktian formal seluruh kasus degenerat. Pseudocode yang menerima segmen vertikal atau kejadian serentak harus menambahkan aturan yang sesuai secara eksplisit. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan pengurutan kejadian, status sapuan, contoh numerik, dan pemeriksaan hasil. Untuk konteks lebih luas mengenai algoritma sapuan, rujuk de Berg et al. (2008) dan Mount (2007); O'Rourke (2011) memberi landasan tambahan geometri komputasi.</p>
<h4>Kesalahan umum</h4>
<p>Menulis “periksa perpotongan” tanpa menentukan pasangan yang diuji, tidak menyebut sisi sapuan tempat urutan status dihitung, melupakan penghapusan segmen pada ujung kanan, atau mengklaim kompleksitas tanpa menghitung kejadian yang diproses.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Jarak titik ke segmen garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menghitung jarak Euclidean terpendek dari titik ke segmen garis dengan proyeksi, pemeriksaan batas segmen, dan verifikasi hasil. Pembahasan dibatasi pada geometri bidang dan segmen lurus, termasuk penanganan segmen degenerat yang kedua ujungnya berimpit.</p>

<details>
<summary><h3>A. Proyeksi pada segmen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan proyeksi titik pada garis pendukung segmen sebagai parameter skalar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan titik pada segmen yang berjarak minimum dari titik query, serta membedakan proyeksi pada garis tak berhingga dari titik terdekat yang benar-benar berada di segmen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Vektor arah segmen dan vektor dari pangkal segmen ke titik query.</li>
<li>Parameter proyeksi diperoleh dari hasil kali titik.</li>
<li>Parameter tak terbatas untuk garis pendukung dibandingkan dengan parameter yang dibatasi untuk segmen.</li>
<li>Segmen degenerat ditangani tanpa pembagian dengan nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan segmen memiliki pangkal $A=(a_x,a_y)$ dan ujung $B=(b_x,b_y)$, sedangkan titik query adalah $P=(p_x,p_y)$. Tuliskan $v=B-A$ dan $w=P-A$. Titik pada garis pendukung segmen dapat ditulis $Q(t)=A+tv$, dengan $t\in\mathbb{R}$. Nilai $t=0$ menghasilkan $A$, sedangkan $t=1$ menghasilkan $B$; segmen itu sendiri bersesuaian dengan $0\leq t\leq 1$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $v\cdot v>0$, parameter proyeksi tegak lurus pada garis pendukung adalah $t_*=(w\cdot v)/(v\cdot v)$. Alasannya, kuadrat jarak $\lVert P-(A+tv)\rVert^2$ minimum saat turunannya terhadap $t$ sama dengan nol. Untuk membatasi hasil pada segmen, gunakan $t_c=\min(1,\max(0,t_*))$; titik terdekatnya adalah $Q=A+t_cv$, dan jaraknya $d(P,[A,B])=\lVert P-Q\rVert$. Jika $v\cdot v=0$, tetapkan $Q=A$ dan hitung $d=\lVert P-A\rVert$. Perhitungan memerlukan jumlah operasi aritmetika tetap, sehingga waktunya $O(1)$ dan ruang tambahannya $O(1)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(0,0)$, $B=(4,0)$, dan $P=(2,3)$. Diperoleh $v=(4,0)$, $w=(2,3)$, $w\cdot v=8$, dan $v\cdot v=16$, sehingga $t_*=8/16=1/2$. Karena $t_*\in[0,1]$, maka $t_c=1/2$ dan $Q=(0,0)+(1/2)(4,0)=(2,0)$. Jadi $d=\sqrt{(2-2)^2+(3-0)^2}=3$. Kompleksitasnya $O(1)$.</li>
<li><strong>Latihan 1:</strong> Untuk $A=(1,1)$, $B=(5,4)$, dan $P=(3,5)$, hitung $t_*$, titik proyeksi pada garis pendukung, dan jarak ke proyeksi tersebut.</li>
<li><strong>Latihan 2:</strong> Ambil $A=B=(2,-1)$ dan $P=(5,3)$. Tentukan titik terdekat dan jaraknya, dengan menyatakan mengapa rumus parameter tidak digunakan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menentukan proyeksi Euclidean pada garis lurus di bidang. Ia tidak membahas jarak ke kurva, poligon, atau segmen dalam metrik selain Euclidean. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Formulasi vektor dan hasil kali titik merupakan perangkat dasar geometri komputasi yang digunakan dalam pembahasan jarak dan kedekatan objek, sejalan dengan cakupan umum de Berg et al. (2008) dan Mount (2007). Parameter $t$ juga merupakan bentuk parametrik garis lurus, bukan parameter kurva Bézier.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai $t_*$ tanpa membatasi nilainya ke $[0,1]$ saat yang dicari adalah jarak ke segmen. Jangan pula membagi dengan $v\cdot v$ ketika $A=B$.</p>
</details>

<details>
<summary><h3>B. Memeriksa letak proyeksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana nilai parameter menentukan apakah proyeksi jatuh di dalam segmen atau di luar ujung-ujungnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan posisi proyeksi pada garis pendukung dan memilih titik terdekat yang sesuai dengan batas segmen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Proyeksi berada sebelum pangkal jika $t_*<0$.</li>
<li>Proyeksi berada pada segmen jika $0\leq t_*\leq 1$.</li>
<li>Proyeksi berada setelah ujung jika $t_*>1$.</li>
<li>Titik terdekat adalah pangkal, proyeksi interior, atau ujung sesuai klasifikasi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $A$, $B$, $P$, $v=B-A$, dan $t_*$ dari subbab sebelumnya. Posisi proyeksi merujuk pada titik $A+t_*v$ di garis pendukung. Titik terdekat pada segmen dinyatakan $Q=A+t_cv$, dengan $t_c$ hasil pembatasan $t_*$ ke interval tertutup $[0,1]$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $t_*=(P-A)\cdot(B-A)/\lVert B-A\rVert^2$. Jika $t_*<0$, tetapkan $Q=A$; jika $0\leq t_*\leq1$, tetapkan $Q=A+t_*(B-A)$; jika $t_*>1$, tetapkan $Q=B$. Setelah itu hitung $d=\sqrt{(p_x-q_x)^2+(p_y-q_y)^2}$. Ketiga kondisi tersebut setara dengan clamp $t_c=\min(1,\max(0,t_*))$. Untuk implementasi, perbandingan batas dapat dilakukan langsung tanpa pembulatan parameter. Prosedurnya tetap $O(1)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(1,1)$, $B=(5,1)$, dan $P=(7,4)$. Maka $v=(4,0)$, $w=(6,3)$, $w\cdot v=24$, serta $v\cdot v=16$, sehingga $t_*=24/16=1.5>1$. Proyeksi garis pendukung berada setelah $B$, jadi titik terdekat pada segmen adalah $Q=B=(5,1)$. Jaraknya $\sqrt{(7-5)^2+(4-1)^2}=\sqrt{13}$. Hasilnya konsisten karena jarak ke ujung yang dipilih lebih kecil daripada jarak ke pangkal, yaitu $\sqrt{45}$.</li>
<li><strong>Latihan 1:</strong> Untuk $A=(2,0)$, $B=(6,0)$, dan $P=(0,3)$, tentukan kategori $t_*$ dan titik terdekat pada segmen.</li>
<li><strong>Latihan 2:</strong> Pilih titik $P$ yang proyeksinya tepat pada $B$ untuk segmen $A=(0,0)$, $B=(3,4)$. Hitung jaraknya ke segmen.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini mengasumsikan koordinat segmen dan titik query telah tersedia. Pemilihan toleransi numerik untuk data ukur yang tidak eksak tidak ditetapkan sebagai aturan universal. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi parameter menjembatani proyeksi garis dengan jarak ke himpunan tertutup berupa segmen. Ide memeriksa bagian dalam dan batas juga berguna ketika algoritme geometri membatasi kandidat hasil pada sisi atau tepi objek.</p>
<h4>Kesalahan umum</h4>
<p>Nilai $t_*$ yang berada di luar interval bukan kesalahan hitung; nilai itu menunjukkan bahwa titik terdekat pada segmen adalah salah satu ujung. Membandingkan koordinat $x$ saja juga tidak cukup untuk segmen dengan arah umum.</p>
</details>

<details>
<summary><h3>C. Contoh titik di luar segmen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung jarak ketika proyeksi garis pendukung berada di luar salah satu ujung segmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan secara konkret bahwa titik terdekat dapat berupa ujung segmen, bukan proyeksi pada garis pendukung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Proyeksi di luar segmen menghasilkan parameter di luar $[0,1]$.</li>
<li>Jarak kemudian dihitung ke ujung yang membatasi segmen pada sisi tersebut.</li>
<li>Hasil jarak dapat diverifikasi dengan perbandingan jarak ke kedua ujung.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Segmen $[A,B]$ adalah himpunan titik $A+t(B-A)$ untuk $0\leq t\leq1$. Titik proyeksi pada garis pendukung boleh mempunyai parameter di luar interval tersebut, tetapi bukan anggota segmen. Titik $Q$ yang dipakai untuk jarak harus tetap berada di $[A,B]$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $t_*$. Jika $t_*<0$, gunakan $Q=A$; jika $t_*>1$, gunakan $Q=B$. Jaraknya adalah $d=\lVert P-Q\rVert$. Sebagai pemeriksaan tambahan, pada kasus ujung hitung jarak ke kedua ujung dan pastikan ujung yang terpilih tidak lebih jauh. Untuk segmen nondegenerat, titik terdekat pada segmen bersifat tunggal: proyeksi tegak lurus jika parameter berada di dalam, dan ujung yang sesuai jika berada di luar.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $A=(0,0)$, $B=(3,4)$, dan $P=(6,8)$. Vektor $v=(3,4)$ dan $w=(6,8)$, sehingga $w\cdot v=18+32=50$ dan $v\cdot v=9+16=25$. Maka $t_*=50/25=2$, yang lebih besar dari $1$. Proyeksi pada garis pendukung adalah $A+2v=(6,8)=P$, tetapi titik itu berada di luar segmen. Titik terdekat pada segmen ialah $Q=B=(3,4)$, dengan jarak $\sqrt{(6-3)^2+(8-4)^2}=\sqrt{9+16}=5$. Pemeriksaan ujung memberi $d(P,A)=10$ dan $d(P,B)=5$, sehingga pilihan $B$ terverifikasi. Kompleksitas perhitungan $O(1)$.</li>
<li><strong>Latihan 1:</strong> Untuk $A=(0,0)$, $B=(2,1)$, dan $P=(-3,2)$, hitung parameter, titik terdekat, dan jaraknya.</li>
<li><strong>Latihan 2:</strong> Untuk $A=(1,2)$, $B=(4,6)$, dan $P=(7,10)$, tentukan apakah proyeksi berada di dalam segmen; jika tidak, hitung jarak ke titik terdekat.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini mengasumsikan segmen berupa ruas lurus tunggal. Jarak ke gabungan beberapa segmen memerlukan evaluasi pada masing-masing kandidat segmen dan berada di luar perhitungan satu segmen ini. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan langsung parameterisasi garis dan pemeriksaan batas. Prinsip membatasi kandidat pada domain yang sah merupakan pola umum algoritme geometri, sementara contoh tidak memerlukan konstruksi kurva seperti yang dibahas dalam primer Bézier Pomax (2023).</p>
<h4>Kesalahan umum</h4>
<p>Jarak nol ke proyeksi garis pendukung pada contoh bukan jarak ke segmen. Pastikan titik hasil akhir memenuhi bentuk $A+tv$ dengan $0\leq t\leq1$.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan aljabar dan geometri untuk mendeteksi kesalahan perhitungan jarak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan titik terdekat berada pada segmen, memenuhi kondisi optimalitas yang sesuai, dan menghasilkan jarak yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa bahwa $Q$ berada pada segmen.</li>
<li>Untuk proyeksi interior, periksa tegak lurusnya vektor residual dan arah segmen.</li>
<li>Untuk titik ujung, bandingkan jarak ke kedua ujung.</li>
<li>Gunakan kuadrat jarak untuk verifikasi tanpa akar kuadrat yang tidak perlu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor residual adalah $r=P-Q$. Kuadrat jarak ialah $d^2=r\cdot r$. Untuk segmen nondegenerat, $Q=A+t_cv$ harus memenuhi $0\leq t_c\leq1$. Jika titik terdekat berada di interior, residual tegak lurus terhadap $v$; jika titik terdekat adalah ujung, uji optimalitasnya bersifat satu sisi karena gerak yang diperbolehkan hanya sepanjang segmen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kandidat $Q$ dengan parameter terbatasi, lalu verifikasi $t_c\in[0,1]$. Jika $0<t_c<1$, periksa $r\cdot v=0$, hingga ketelitian aritmetika. Jika $Q=A$, kondisi minimum satu sisi adalah $r\cdot v\leq0$; jika $Q=B$, kondisinya $r\cdot v\geq0$. Kondisi tersebut berasal dari perubahan kuadrat jarak saat parameter bergerak dari ujung ke bagian dalam segmen. Terakhir, hitung $d^2=(p_x-q_x)^2+(p_y-q_y)^2$; jarak adalah akar kuadrat nonnegatifnya. Membandingkan $d^2$ sering lebih sederhana daripada membandingkan $d$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Gunakan $A=(0,0)$, $B=(4,0)$, dan $P=(2,3)$. Dari perhitungan, $t_c=1/2$ dan $Q=(2,0)$, jadi $r=(0,3)$. Pemeriksaan interior memberi $r\cdot v=(0,3)\cdot(4,0)=0$, sesuai syarat tegak lurus. Selain itu, $t_c\in[0,1]$ dan $d^2=0^2+3^2=9$, sehingga $d=3$. Kedua pemeriksaan, posisi dan ortogonalitas, cocok dengan hasil.</li>
<li><strong>Latihan 1:</strong> Verifikasi titik terdekat dan jarak untuk $A=(0,0)$, $B=(3,0)$, $P=(5,2)$ menggunakan kondisi ujung dan kuadrat jarak.</li>
<li><strong>Latihan 2:</strong> Untuk $A=(1,1)$, $B=(4,5)$, $P=(2,4)$, hitung titik terdekat lalu periksa apakah residual tegak lurus terhadap arah segmen.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini bersifat matematis dan tidak menggantikan analisis galat floating-point untuk koordinat berskala sangat besar atau hampir berimpit. Pada aplikasi semacam itu, presisi dan toleransi perlu dipilih sesuai rentang data. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Kondisi ortogonalitas menjelaskan mengapa proyeksi merupakan kandidat minimum, sedangkan kondisi satu sisi menjelaskan peran batas segmen. Kerangka ini mendukung pemahaman algoritme jarak dalam geometri komputasi seperti yang dibahas secara umum oleh de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa hanya nilai jarak tidak memastikan titik kandidat berada pada segmen. Sebaliknya, memeriksa $r\cdot v=0$ tidak tepat untuk kasus ketika titik terdekat adalah ujung.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan sketsa koordinat sebagai pemeriksaan kualitatif yang melengkapi verifikasi numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan parameter proyeksi, posisi titik terdekat, dan jarak dengan representasi visual tanpa menjadikan gambar sebagai pengganti hitungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gambar segmen, titik query, dan garis penghubung ke titik terdekat.</li>
<li>Gunakan posisi proyeksi relatif terhadap kedua ujung untuk mengantisipasi kasus interior atau ujung.</li>
<li>Periksa secara visual bahwa titik terdekat berada pada segmen.</li>
<li>Bedakan pemeriksaan gambar dari verifikasi eksak dengan rumus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada sketsa, gambarkan $A$ dan $B$ sebagai ujung segmen, $P$ sebagai titik query, serta $Q$ sebagai hasil proyeksi yang sudah dibatasi. Ruas $PQ$ mewakili jarak yang dihitung. Bila $Q$ berada di interior, ruas $PQ$ seharusnya tampak tegak lurus terhadap segmen; bila $Q$ adalah ujung, ruas terpendek menuju segmen berakhir di ujung tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuat gambar yang dapat diperiksa, plot koordinat dengan skala sumbu yang sama, gambar $AB$, lalu tandai $P$ dan $Q=A+t_c(B-A)$. Gambar garis penghubung $PQ$ dan beri label panjangnya $\sqrt{(p_x-q_x)^2+(p_y-q_y)^2}$. Bandingkan gambar dengan hasil parameter: $0<t_c<1$ menempatkan $Q$ di bagian dalam; $t_c=0$ atau $t_c=1$ menempatkannya di ujung. Jika sumbu memakai skala berbeda, kesan tegak lurus pada gambar dapat menyesatkan, sehingga ortogonalitas harus diperiksa melalui hasil kali titik. Pembuatan dan pemeriksaan gambar tidak mengubah kompleksitas algoritme koordinat yang tetap $O(1)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $A=(0,0)$, $B=(3,0)$, dan $P=(5,2)$, diperoleh $v=(3,0)$, $w=(5,2)$, $t_*=15/9=5/3$, sehingga $t_c=1$ dan $Q=B=(3,0)$. Jaraknya $\sqrt{(5-3)^2+(2-0)^2}=\sqrt{8}=2\sqrt{2}$. Pada sketsa, segmen terletak mendatar, $P$ berada di kanan dan di atas $B$, dan ruas $PQ$ berakhir di $B$. Pemeriksaan numerik menguatkan gambar: jarak ke $B$ adalah $\sqrt{8}$, sedangkan ke $A$ adalah $\sqrt{29}$.</li>
<li><strong>Latihan 1:</strong> Buat sketsa untuk $A=(0,0)$, $B=(4,0)$, $P=(2,3)$. Tandai titik terdekat dan cocokkan panjang ruas penghubung dengan perhitungan aljabar.</li>
<li><strong>Latihan 2:</strong> Buat sketsa untuk $A=(1,1)$, $B=(4,5)$, $P=(7,2)$. Tentukan lebih dahulu kategori parameter proyeksi, lalu periksa apakah gambar dan jarak hitung selaras.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan perangkat lunak atau format gambar tertentu. Sketsa bukan bukti ketepatan numerik dan tidak cukup untuk membedakan nilai yang sangat berdekatan. (Rujukan utama: O'Rourke (2011); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Representasi gambar membantu menafsirkan hasil aljabar dan menemukan kesalahan seperti memilih proyeksi garis yang berada di luar segmen. Dalam geometri komputasi, visualisasi berguna untuk intuisi, sementara keputusan algoritmis tetap didasarkan pada predikat dan perhitungan koordinat.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan jarak minimum hanya dari tampilan gambar, terutama jika skala sumbu berbeda. Jangan menggambar garis tegak lurus ke perpanjangan segmen lalu menganggap titik kakinya otomatis berada pada segmen.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Perpotongan dua segmen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keputusan apakah dua segmen garis pada bidang berpotongan, termasuk perpotongan di ujung dan kasus segmen kolinear; pembahasan mengasumsikan koordinat masukan terbatas dan tidak menghitung konstruksi titik potong sebagai keluaran utama.</p>

<details>
<summary><h3>A. Uji orientasi empat titik</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mendefinisikan determinan orientasi sebagai dasar uji perpotongan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung posisi relatif titik terhadap garis berarah dan menyiapkan uji yang hanya memerlukan sejumlah tetap operasi aritmetika.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Orientasi tiga titik dan makna tanda determinan.</li>
<li>Orientasi empat titik untuk pasangan segmen $AB$ dan $CD$.</li>
<li>Pemisahan hasil positif, negatif, dan nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk titik $P=(x_P,y_P)$, definisikan
$\operatorname{orient}(A,B,P)=(x_B-x_A)(y_P-y_A)-(y_B-y_A)(x_P-x_A)$.
Nilai positif berarti $P$ berada di sisi kiri garis berarah $AB$, nilai negatif di sisi kanan, dan nol berarti ketiganya kolinear. Untuk segmen $AB$ dan $CD$, tulis $o_1=\operatorname{orient}(A,B,C)$, $o_2=\operatorname{orient}(A,B,D)$, $o_3=\operatorname{orient}(C,D,A)$, dan $o_4=\operatorname{orient}(C,D,B)$. Orientasi bernilai nol tidak dengan sendirinya membuktikan segmen berpotongan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung keempat determinan. Jika $o_1$ dan $o_2$ bertanda berlawanan, sementara $o_3$ dan $o_4$ juga bertanda berlawanan, segmen berpotongan di bagian dalam masing-masing. Secara ekuivalen, untuk kasus ini berlaku $o_1o_2&lt;0$ dan $o_3o_4&lt;0$. Jika ada nilai nol, uji keterletakan titik pada segmen harus dilakukan terpisah. Setiap determinan memerlukan waktu $O(1)$ dan empat determinan tetap memerlukan $O(1)$ waktu serta ruang tambahan $O(1)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(0,0)$, $B=(4,4)$, $C=(0,4)$, $D=(4,0)$. Diperoleh $o_1=16$, $o_2=-16$, $o_3=-16$, dan $o_4=16$. Kedua pasangan bernilai berlawanan tanda, sehingga segmen bersilangan. Persamaan garisnya $y=x$ dan $y=4-x$, jadi titik potongnya $(2,2)$, yang berada di dalam kedua segmen. Empat evaluasi determinan memberi waktu $O(1)$.</li>
<li><strong>Latihan 1:</strong> Hitung $o_1,o_2,o_3,o_4$ untuk $A=(0,0)$, $B=(3,0)$, $C=(1,-1)$, dan $D=(1,2)$, lalu tentukan apakah tanda saja cukup untuk menyimpulkan perpotongan.</li>
<li><strong>Latihan 2:</strong> Berikan tiga titik kolinear yang menghasilkan orientasi nol dan jelaskan mengapa hasil nol belum menentukan apakah titik ketiga terletak pada segmen yang dibentuk dua titik pertama.</li>
</ul>
<h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan tanda orientasi, bukan analisis ketelitian aritmetika untuk bilangan koordinat yang sangat besar atau representasi floating-point. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4><p>Determinannya menjadi uji inti dalam pembahasan silang dan bersinggungan. Orientasi merupakan alat dasar geometri komputasi, sebagaimana dibahas dalam de Berg et al. dan catatan kuliah Mount.</p>
<h4>Kesalahan umum</h4><p>Menganggap hasil orientasi nol selalu berarti titik berada pada segmen, atau memakai satu pasangan tanda tanpa memeriksa pasangan orientasi lainnya.</p>
</details>

<details>
<summary><h3>B. Kasus bersilangan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan perpotongan bagian dalam dari kontak pada batas segmen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi persilangan sejati dengan syarat tanda ketat dan memahami kapan syarat itu berlaku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi persilangan bagian dalam.</li>
<li>Syarat tanda berlawanan untuk kedua garis.</li>
<li>Hubungan tanda orientasi dengan posisi ujung segmen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua segmen bersilangan secara ketat jika terdapat titik potong yang berada di bagian dalam kedua segmen. Untuk empat orientasi pada Subbab A, kondisi ini dinyatakan oleh $o_1o_2&lt;0$ dan $o_3o_4&lt;0$. Syarat ketat mengecualikan determinan nol, sehingga tidak mengklasifikasikan kontak ujung atau kasus kolinear sebagai persilangan ketat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji tanda tanpa perkalian numerik jika perlu: dua nilai berlawanan tanda apabila satu positif dan satu negatif. Jika kedua pasangan memenuhi kondisi tersebut, keluarkan “bersilangan ketat”. Jika tidak, jangan langsung menyimpulkan “tidak berpotongan”; lanjutkan dengan uji kasus nol dan keterletakan titik. Prosedur ini menggunakan jumlah operasi tetap, yakni $O(1)$ waktu dan $O(1)$ ruang.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(0,0)$, $B=(6,0)$, $C=(2,-2)$, dan $D=(4,2)$. Untuk garis $AB$, $o_1=-12$ dan $o_2=12$. Untuk garis $CD$, $o_3=12$ dan $o_4=-12$. Kedua pasangan berlawanan tanda, jadi terjadi persilangan ketat. Garis $CD$ memotong $y=0$ di $x=3$, sehingga titik potong $(3,0)$ berada di dalam $AB$; pada parameterisasi $C+t(D-C)$, titik tersebut dicapai saat $t=1/2$, juga di dalam $CD$.</li>
<li><strong>Latihan 1:</strong> Tentukan apakah segmen dengan ujung $(0,0),(5,0)$ dan $(2,-1),(2,1)$ bersilangan ketat; hitung keempat orientasinya.</li>
<li><strong>Latihan 2:</strong> Buat pasangan segmen yang berpotongan pada satu ujung saja dan jelaskan mengapa uji tanda ketat tidak menyatakannya sebagai persilangan ketat.</li>
</ul>
<h4>Batas Cakupan</h4><p>Uji ini hanya mengklasifikasikan persilangan ketat; uji ini bukan pengganti pemeriksaan batas untuk keputusan perpotongan tertutup. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4><p>Persilangan ketat adalah salah satu cabang dari uji lengkap yang juga menangani kontak ujung dan kolinear. Klasifikasi ini sesuai dengan penggunaan predikat orientasi pada algoritma geometri komputasi.</p>
<h4>Kesalahan umum</h4><p>Menggunakan syarat tanda berlawanan untuk menyatakan semua jenis perpotongan, padahal syarat tersebut sengaja mengecualikan kasus orientasi nol.</p>
</details>

<details>
<summary><h3>C. Kasus bersinggungan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menangani ujung yang menyentuh segmen dan tumpang tindih kolinear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun uji lengkap untuk segmen tertutup, termasuk kasus-kasus dengan orientasi nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji titik pada segmen dengan batas koordinat.</li>
<li>Kontak ujung dan titik yang terletak di bagian dalam segmen lain.</li>
<li>Segmen kolinear yang terpisah, bersentuhan, atau tumpang tindih.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik $P$ terletak pada segmen tertutup $AB$ jika $\operatorname{orient}(A,B,P)=0$ dan koordinatnya memenuhi $\min(x_A,x_B)\le x_P\le\max(x_A,x_B)$ serta $\min(y_A,y_B)\le y_P\le\max(y_A,y_B)$. Kotak pembatas ini berlaku untuk segmen horizontal, vertikal, miring, maupun titik tunggal. “Bersinggungan” di sini mencakup perpotongan tanpa persilangan ketat; dua segmen kolinear juga dapat berbagi interval, bukan hanya satu titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk segmen tertutup, kembalikan benar jika syarat persilangan ketat berlaku, atau jika salah satu dari empat kondisi berikut benar: $o_1=0$ dan $C$ pada $AB$; $o_2=0$ dan $D$ pada $AB$; $o_3=0$ dan $A$ pada $CD$; $o_4=0$ dan $B$ pada $CD$. Pemeriksaan titik-pada-segmen mencakup kedua batas koordinat. Untuk kasus kolinear, pemeriksaan tersebut mendeteksi sentuhan maupun tumpang tindih. Keseluruhan uji tetap $O(1)$ waktu dan $O(1)$ ruang.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=(0,0)$, $B=(4,0)$, $C=(4,0)$, dan $D=(4,3)$. Karena $C=B$, $o_1=0$, dan $C$ berada dalam kotak pembatas $AB$, uji titik-pada-segmen berhasil; segmen bersentuhan di $(4,0)$. Sebagai contoh kolinear, ganti $C,D$ dengan $(2,0),(6,0)$. Orientasi tetap nol, dan titik $C$ terletak pada $AB$, sehingga kedua segmen tumpang tindih pada $x\in[2,4]$. Keduanya diputuskan dengan jumlah operasi tetap, $O(1)$.</li>
<li><strong>Latihan 1:</strong> Tentukan hasil uji untuk $AB$ dengan ujung $(0,0),(2,0)$ dan $CD$ dengan ujung $(3,0),(5,0)$. Tunjukkan nilai orientasi dan hasil pemeriksaan batas.</li>
<li><strong>Latihan 2:</strong> Periksa apakah segmen dari $(1,1)$ ke $(1,1)$ berpotongan dengan segmen dari $(0,1)$ ke $(2,1)$; jelaskan peran kotak pembatas.</li>
</ul>
<h4>Batas Cakupan</h4><p>Prosedur ini mengembalikan keputusan Boolean, bukan titik potong atau interval tumpang tindih sebagai objek keluaran. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4><p>Kasus batas melengkapi uji persilangan ketat. Pembahasan segmen dalam buku de Berg et al. dan O’Rourke menyediakan konteks untuk membedakan degenerasi geometri dari persilangan umum.</p>
<h4>Kesalahan umum</h4><p>Melewatkan uji kotak pembatas saat orientasi nol, memakai batas ketat sehingga titik ujung terbuang, atau menganggap segmen kolinear yang bersentuhan sebagai kasus tidak berpotongan.</p>
</details>

<details>
<summary><h3>D. Contoh gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menampilkan skema yang menghubungkan tanda orientasi dengan bentuk perpotongan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca hasil predikat orientasi melalui gambar skematis tanpa menggantikan perhitungan koordinat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persilangan ketat dengan empat orientasi tak nol.</li>
<li>Kontak pada ujung yang menghasilkan orientasi nol.</li>
<li>Gambar sebagai ilustrasi, bukan bukti numerik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Label $A,B$ menandai ujung segmen pertama dan $C,D$ ujung segmen kedua. Titik $X$ menandai lokasi potong pada gambar. Skema berikut tidak menyatakan skala; hasil uji tetap ditentukan dari koordinat dan orientasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada gambar persilangan, periksa bahwa $C,D$ berada pada sisi berlawanan garis $AB$ dan $A,B$ berada pada sisi berlawanan garis $CD$. Secara simbolik, $o_1o_2&lt;0$ dan $o_3o_4&lt;0$. Pada gambar sentuhan, satu ujung tepat berada pada segmen lain, sehingga orientasinya nol dan pemeriksaan kotak pembatas menentukan apakah titik itu benar-benar berada pada segmen.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk koordinat $A=(0,0)$, $B=(4,4)$, $C=(0,4)$, $D=(4,0)$, perhitungan pada Subbab A menghasilkan $16,-16,-16,16$. Skema berikut menggambarkan kasus tersebut; titik potong yang terverifikasi ialah $X=(2,2)$.<br>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 150" role="img" aria-label="Dua segmen bersilangan di X">
<line x1="35" y1="125" x2="185" y2="25" stroke="#245" stroke-width="3"/>
<line x1="35" y1="25" x2="185" y2="125" stroke="#a43" stroke-width="3"/>
<circle cx="110" cy="75" r="4" fill="#111"/>
<text x="20" y="140">A</text><text x="188" y="22">B</text>
<text x="20" y="22">C</text><text x="188" y="140">D</text>
<text x="116" y="70">X</text>
</svg></li>
<li><strong>Latihan 1:</strong> Gambarkan segmen yang berpotongan hanya di ujung, beri label ujung-ujungnya, lalu tuliskan uji orientasi nol yang mendukung keputusan.</li>
<li><strong>Latihan 2:</strong> Gambarkan dua segmen kolinear yang tumpang tindih dan tandai interval bersama; jelaskan mengapa gambar saja tidak cukup untuk menguji koordinat.</li>
</ul>
<h4>Batas Cakupan</h4><p>Gambar bersifat skematis dan tidak membahas visualisasi interaktif, kurva Bézier, atau ketelitian rasterisasi. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4><p>Skema membantu menafsirkan predikat yang telah dihitung, sedangkan keputusan formal berasal dari uji pada Subbab A sampai C. Pomax membahas kurva Bézier, tetapi kurva tersebut berada di luar cakupan uji segmen lurus bab ini.</p>
<h4>Kesalahan umum</h4><p>Mengambil keputusan hanya dari tampilan gambar, yang dapat menyesatkan akibat skala, ketebalan garis, atau pembulatan koordinat.</p>
</details>

<details>
<summary><h3>E. Menaksir waktu proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menaksir biaya uji untuk satu pasangan segmen dan kumpulan pasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan jumlah predikat yang dievaluasi dengan kompleksitas waktu dan ruang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Biaya konstan untuk satu pasangan segmen.</li>
<li>Biaya total untuk $n$ pasangan yang telah ditentukan.</li>
<li>Perbedaan antara uji satu pasangan dan pencarian semua pasangan dalam kumpulan segmen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $T$ adalah waktu satu uji perpotongan, dengan asumsi operasi aritmetika dan perbandingan pada koordinat masukan memerlukan waktu konstan. Uji lengkap menggunakan paling banyak empat determinan dan sejumlah tetap pemeriksaan rentang. $n$ menyatakan banyaknya pasangan yang diuji, bukan banyaknya segmen dalam algoritma pencarian pasangan otomatis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk satu pasangan, $T=O(1)$ dan ruang tambahan $O(1)$. Untuk menguji daftar berisi $n$ pasangan secara langsung, waktu total $O(n)$ dan ruang tambahan tetap $O(1)$ bila hasil diproses satu per satu; menyimpan seluruh jawaban memerlukan ruang $O(n)$. Kompleksitas ini menghitung jumlah operasi, bukan durasi dalam detik. Jika koordinat memakai aritmetika presisi arbitrer, biaya operasi bilangan bergantung pada panjang representasinya dan tidak tercakup dalam model waktu konstan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $n=1.000$ pasangan yang sudah tersedia, algoritma langsung memanggil uji lengkap 1.000 kali. Karena tiap panggilan memerlukan paling banyak sejumlah tetap operasi, totalnya $O(1.000)=O(n)$; penyimpanan sementara tetap $O(1)$. Bila semua 1.000 jawaban disimpan, ruang keluaran menjadi $O(n)$. Ini hitungan operasi asimtotik, bukan klaim waktu nyata tertentu.</li>
<li><strong>Latihan 1:</strong> Nyatakan waktu dan ruang tambahan untuk menguji $n$ pasangan satu per satu jika hanya jumlah pasangan yang berpotongan dihitung.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa kompleksitas uji satu pasangan sebesar $O(1)$ tidak berarti pencarian semua pasangan berpotongan di antara banyak segmen juga otomatis $O(1)$ atau $O(n)$.</li>
</ul>
<h4>Batas Cakupan</h4><p>Analisis ini mengasumsikan daftar pasangan sudah tersedia dan tidak menganalisis algoritma sweep line, indeks spasial, biaya keluaran titik potong, ataupun waktu perangkat keras tertentu. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4><p>Predikat orientasi dan uji rentang pada bab ini dapat dipakai sebagai komponen dalam algoritma geometri yang lebih besar. Analisis pasangan dalam struktur algoritma yang lebih luas memerlukan batas kompleksitas tersendiri, seperti yang dibahas dalam teks geometri komputasi de Berg et al. dan Mount.</p>
<h4>Kesalahan umum</h4><p>Menyamakan waktu konstan per pasangan dengan waktu konstan untuk semua pasangan, mengabaikan biaya keluaran, atau menyatakan detik tanpa pengukuran dan model perangkat yang jelas.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pembagian dan pemotongan poligon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemotongan poligon sederhana oleh garis lurus pada bidang, termasuk penghitungan titik potong, penanganan kasus batas, dan pemeriksaan hasil; kurva Bézier, poligon berlubang, dan operasi Boolean umum tidak menjadi sasaran utama.</p>

<details>
<summary><h3>A. Memotong poligon dengan garis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan arti pembagian poligon oleh garis dan membedakan hasil geometris dari representasi data hasilnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan bagian poligon yang berada pada masing-masing sisi garis pemotong, lalu menjelaskan kapan hasil dapat disimpan sebagai satu poligon dan kapan perlu beberapa komponen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Poligon sederhana direpresentasikan oleh urutan siklis titik sudutnya, tanpa perpotongan antarsisi selain pada titik sudut berurutan.</li>
<li>Garis pemotong membagi bidang menjadi dua setengah bidang tertutup. Titik pada garis termasuk ke kedua setengah bidang.</li>
<li>Untuk poligon cembung, irisan dengan masing-masing setengah bidang merupakan poligon atau himpunan kosong. Untuk poligon cekung, satu irisan dapat terdiri atas beberapa komponen terpisah.</li>
<li>Hasil pemotongan adalah geometri dan aturan pengkodeannya: urutan titik, sisi baru pada garis potong, serta pemisahan komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan poligon memiliki titik berurutan $P_i=(x_i,y_i)$ untuk $i=0,\ldots,n-1$, dengan indeks dihitung modulo $n$. Garis pemotong ditulis $L: ax+by+c=0$, dengan $(a,b)\ne(0,0)$. Definisikan nilai bertanda $s(P)=ax+by+c$. Titik dengan $s(P)>0$ berada pada satu sisi, $s(P)<0$ pada sisi lainnya, dan $s(P)=0$ tepat pada garis. Dua hasil ideal adalah $P^+=P\cap\{(x,y):s(x,y)\ge0\}$ dan $P^-=P\cap\{(x,y):s(x,y)\le0\}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Telusuri setiap sisi berarah $P_iP_{i+1}$. Catat titik sudut yang berada pada sisi tujuan. Jika ujung-ujung sisi mempunyai tanda ketat berlawanan, tambahkan titik potongnya. Untuk poligon cembung, urutan keluaran mengikuti urutan lintasan batas dan sisi baru pada garis menutup hasil. Untuk poligon cekung, pengumpulan semua titik dalam satu urutan belum tentu menghasilkan batas komponen yang benar; simpan ruas batas dan susun kembali menjadi satu atau lebih siklus tertutup. Pengujian sisi memerlukan $O(n)$ operasi. Jika keluaran terdiri atas $k$ titik, penelusuran dan penulisan keluaran memerlukan $O(n+k)$ waktu dan $O(k)$ ruang, di luar struktur untuk menyusun komponen.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil persegi panjang berurutan $A=(0,0), B=(4,0), C=(4,2), D=(0,2)$ dan garis $x=2$, sehingga $s(x,y)=x-2$. Tanda keempat titik berturut-turut ialah $-2,2,2,-2$. Sisi $AB$ memotong garis pada $I_1=(2,0)$, sisi $CD$ pada $I_2=(2,2)$. Hasil kiri berurutan $(0,0),(2,0),(2,2),(0,2)$ dan hasil kanan $(2,0),(4,0),(4,2),(2,2)$. Keduanya menutupi persegi panjang semula tanpa tumpang tindih bagian dalam.</li>
<li><strong>Latihan 1:</strong> Untuk poligon cembung dengan $n$ titik sudut, jelaskan mengapa garis yang tidak melalui titik sudut menghasilkan paling banyak dua titik potong pada batasnya.</li>
<li><strong>Latihan 2:</strong> Buat poligon sederhana cekung yang irisannya dengan satu setengah bidang terdiri atas dua komponen, lalu gambarkan siklus batas setiap komponen.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Prosedur dasar mengasumsikan poligon sederhana dan garis tak nol. Pemotongan poligon berlubang, penyatuan banyak poligon, dan representasi topologi umum memerlukan struktur data serta aturan tambahan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Penggunaan tanda orientasi untuk mengklasifikasikan titik merupakan dasar uji geometri pada algoritme poligon. Pembahasan algoritme pemotongan dan irisan poligon dapat dibandingkan dengan de Berg et al. (2008) dan catatan kuliah Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap hasil irisan selalu satu poligon, membuang titik yang tepat berada pada garis, atau menutup urutan keluaran dengan sisi yang tidak sesuai batas geometri.</p>
</details>

<details>
<summary><h3>B. Menghitung titik potong</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menurunkan rumus titik potong antara sisi poligon dan garis serta merinci keputusan untuk kasus degenerat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung koordinat potong secara konsisten dari ujung sisi dan nilai bertanda, serta membedakan potong sejati dari sentuhan atau sisi yang berimpit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sisi parametrik dari $P$ ke $Q$ ditulis $R(t)=P+t(Q-P)$, dengan $0\le t\le1$.</li>
<li>Untuk $s(P)$ dan $s(Q)$ yang bertanda berlawanan, terdapat tepat satu potong pada sisi tersebut.</li>
<li>Ujung pada garis dan sisi yang seluruhnya berada pada garis harus dikenali secara terpisah agar titik tidak terduplikasi.</li>
<li>Dalam implementasi numerik, toleransi harus konsisten dan tidak boleh mengubah tanda secara sewenang-wenang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $L: ax+by+c=0$, nilai bertanda di titik $P=(x_P,y_P)$ adalah $s_P=ax_P+by_P+c$. Sisi $PQ$ memiliki titik ujung $P$ dan $Q$. Potong sejati berarti $s_Ps_Q&lt;0$. Jika tepat satu nilai bertanda nol, potong berada di ujung sisi; jika keduanya nol, seluruh sisi berada pada garis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan $R(t)$ ke persamaan garis: $s(R(t))=s_P+t(s_Q-s_P)$. Dengan menyamakannya ke nol diperoleh $t=-s_P/(s_Q-s_P)=s_P/(s_P-s_Q)$. Untuk potong sejati, $0&lt;t&lt;1$, dan titik potong ialah $I=P+t(Q-P)$. Hitung kedua koordinat dengan rumus yang sama. Jika $s_P=0$, gunakan $P$ sebagai titik garis, bukan menghitung ulang sebagai potong interior. Jika $s_P=s_Q=0$, tandai sisi sebagai sisi berimpit. Untuk koordinat bilangan bulat, predikat tanda dapat dihitung tepat dengan aritmetika bilangan bulat; koordinat potong umumnya rasional. Pada aritmetika titik-mengambang, bandingkan nilai dengan toleransi skala yang ditetapkan, misalnya $\varepsilon(1+|a x|+|b y|+|c|)$, dan gunakan aturan yang sama pada seluruh sisi. Satu lintasan atas $n$ sisi membutuhkan $O(n)$ waktu.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Sisi dari $P=(1,1)$ ke $Q=(5,3)$ dipotong oleh $x+y-6=0$. Nilainya $s_P=1+1-6=-4$ dan $s_Q=5+3-6=2$, sehingga $t=(-4)/(-4-2)=2/3$. Maka $I=(1,1)+(2/3)(4,2)=(11/3,7/3)$. Verifikasi: $11/3+7/3-6=0$, dan $0&lt;2/3&lt;1$.</li>
<li><strong>Latihan 1:</strong> Hitung titik potong sisi $P=(0,4)$, $Q=(6,1)$ dengan garis $2x-y-3=0$, dan verifikasi dengan substitusi.</li>
<li><strong>Latihan 2:</strong> Tentukan keluaran yang benar untuk sisi dengan nilai bertanda $(0,5)$, $(-2,0)$, dan $(0,0)$; jelaskan mengapa kasus-kasus itu tidak semuanya merupakan potong interior.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rumus ini berlaku untuk garis lurus dan sisi lurus. Persilangan dengan kurva, termasuk kurva Bézier, memerlukan evaluasi dan pencarian akar tersendiri. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Interpolasi linear pada parameter sisi merupakan bentuk dasar penghitungan irisan. Bahasan kurva Bézier dalam Pomax (2023) relevan sebagai pembanding, tetapi rumus garis pada subbab ini tidak langsung menyelesaikan pemotongan kurva.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus penyebut dengan tanda yang keliru, menerima $t$ di luar interval $[0,1]$, atau menghitung satu titik sudut pada garis dua kali dari dua sisi yang bertemu di sana.</p>
</details>

<details>
<summary><h3>C. Contoh segi empat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperagakan pemotongan segi empat secara lengkap, termasuk tanda titik, interpolasi, dan urutan hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan klasifikasi dan rumus titik potong pada contoh numerik yang dapat diperiksa langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan urutan titik segi empat sebelum memproses sisi.</li>
<li>Untuk setiap sisi, tulis nilai bertanda kedua ujung dan putuskan apakah titik baru perlu ditambahkan.</li>
<li>Susun keluaran mengikuti batas, bukan urutan penghitungan yang terlepas dari topologi.</li>
<li>Periksa bahwa ruas pemotong menjadi sisi batas pada kedua hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan segi empat $A=(0,0)$, $B=(6,0)$, $C=(5,4)$, $D=(1,3)$ dalam urutan berlawanan arah jarum jam. Garis potong ialah $x=3$, dengan $s(x,y)=x-3$. Tanda negatif menunjukkan sisi kiri garis dan tanda positif sisi kanannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai pada $A,B,C,D$ adalah $-3,3,2,-2$. Sisi $AB$ memotong garis: $t=3/(3+3)=1/2$, maka $I=(3,0)$. Sisi $BC$ tidak memotong, sebab kedua ujungnya positif. Sisi $CD$ memotong: dari $C$ ke $D$, $t=2/(2+2)=1/2$, maka $J=(3,7/2)$. Sisi $DA$ berada seluruhnya pada sisi negatif. Dengan urutan batas, hasil negatif adalah $A,(3,0),(3,7/2),D$, sedangkan hasil positif adalah $(3,0),B,C,(3,7/2)$. Masing-masing hasil memiliki empat titik sudut. Luas segi empat semula dengan rumus shoelace adalah $17/2$. Luas bagian negatif adalah $21/4$ dan bagian positif $13/4$; jumlahnya $34/4=17/2$, sesuai luas semula.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk data di atas, verifikasi titik potong: kedua titik $(3,0)$ dan $(3,7/2)$ memenuhi $x-3=0$. Luas bagian negatif dari shoelace pada $A,(3,0),(3,7/2),D$ adalah $21/4$; luas bagian positif pada $(3,0),B,C,(3,7/2)$ adalah $13/4$. Kedua poligon memiliki sisi bersama sepanjang $7/2$, dan jumlah luasnya sama dengan luas awal $17/2$.</li>
<li><strong>Latihan 1:</strong> Potong persegi panjang $(0,0),(5,0),(5,3),(0,3)$ dengan garis $y=1$. Tuliskan kedua siklus keluaran dan hitung luasnya.</li>
<li><strong>Latihan 2:</strong> Potong segi empat $(0,0),(4,0),(3,3),(1,2)$ dengan garis $x+y-3=0$. Hitung semua titik potong, lalu nyatakan urutan titik pada setiap sisi hasil.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini memakai segi empat sederhana dan garis yang tidak melalui titik sudut. Kasus garis melalui titik sudut atau berimpit dengan sisi memerlukan kebijakan deduplikasi yang dijelaskan pada subbab B dan D. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Contoh menggabungkan klasifikasi sisi dari subbab A dengan interpolasi subbab B. Rumus shoelace menyediakan pemeriksaan kuantitatif yang digunakan kembali pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan titik hasil hanya berdasarkan koordinat, sehingga bentuk batas berubah, atau menghitung luas dengan tanda tanpa mengambil nilai mutlak dan memperhatikan orientasi urutan titik.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan pemeriksaan geometri, topologi, dan numerik untuk mendeteksi hasil pemotongan yang salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan keluaran benar-benar berada pada sisi garis yang dimaksud, membentuk batas tertutup yang valid, dan mempertahankan luas serta batas poligon asal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji keanggotaan: setiap titik hasil harus berada pada setengah bidang yang sesuai.</li>
<li>Uji potong: setiap titik potong harus memenuhi persamaan garis dan terletak pada sisi asal.</li>
<li>Uji struktur: siklus tertutup, urutan konsisten, dan tidak ada titik berurutan duplikat atau sisi nol yang tidak disengaja.</li>
<li>Uji konservasi: luas hasil pada kedua sisi menjumlah menjadi luas awal, dengan toleransi numerik bila koordinat berupa bilangan pecahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Luas bertanda siklus $Q_0,\ldots,Q_{m-1}$ didefinisikan sebagai $A_s(Q)=\frac12\sum_{i=0}^{m-1}(x_i y_{i+1}-y_i x_{i+1})$, dengan indeks modulo $m$. Luas tak bertanda ialah $|A_s(Q)|$. Sisi pemotong bersama dapat muncul pada batas kedua hasil, tetapi tidak memiliki luas bagian dalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap hasil positif, verifikasi $s(Q_i)\ge-\tau$; untuk hasil negatif, verifikasi $s(Q_i)\le\tau$, dengan $\tau$ toleransi yang disesuaikan skala koordinat. Untuk setiap titik potong $I$, uji $|s(I)|\le\tau$ dan parameter sisi $t\in[-\tau,1+\tau]$. Verifikasi siklus dengan menguji bahwa setiap sisi mempunyai titik awal dan akhir yang berurutan serta bahwa siklus kembali ke titik awal. Hitung luas bertanda, pastikan luas positif tidak negatif secara tak terduga setelah orientasi dinormalkan, lalu bandingkan $|A_s(P^+)|+|A_s(P^-)|$ dengan $|A_s(P)|$. Selisih idealnya nol; dalam komputasi, batasi oleh toleransi relatif, misalnya $\tau_A=\eta\max(1,|A_s(P)|)$ untuk $\eta$ yang ditetapkan. Uji luas tidak cukup sendirian: keluaran yang salah susun dapat kebetulan memiliki luas yang sama. Pemeriksaan langsung atas batas dan komponen tetap diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Gunakan segi empat pada subbab C. Luas awal $17/2$, luas hasil $21/4$ dan $13/4$. Jumlahnya $34/4=17/2$, sehingga uji konservasi lulus. Titik potong $(3,0)$ dan $(3,7/2)$ memiliki nilai $s=0$. Semua titik hasil kiri memiliki $x\le3$, sedangkan titik hasil kanan memiliki $x\ge3$. Jadi uji setengah bidang dan titik potong juga lulus.</li>
<li><strong>Latihan 1:</strong> Sebuah implementasi menghasilkan luas awal $12$, luas bagian pertama $5$, dan luas bagian kedua $6$. Identifikasi pemeriksaan yang gagal dan berikan setidaknya dua penyebab geometris yang mungkin.</li>
<li><strong>Latihan 2:</strong> Rancang pemeriksaan untuk memastikan bahwa titik keluaran berurutan tidak berulang dan bahwa tidak ada sisi hasil yang memiliki panjang nol.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan luas dan toleransi merupakan diagnostik, bukan bukti lengkap validitas semua poligon. Untuk data degenerat atau poligon berlubang dibutuhkan pemeriksaan struktur batas yang lebih kaya. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Prinsip pemeriksaan ini melengkapi algoritme irisan poligon pada de Berg et al. (2008) dan Mount (2007): predikat lokal perlu disertai validasi struktur keluaran secara keseluruhan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kesamaan luas sebagai bukti tunggal kebenaran, memakai toleransi berbeda untuk klasifikasi titik dan verifikasi, atau mengabaikan orientasi siklus saat menghitung luas bertanda.</p>
</details>

<details>
<summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>
<p><strong>Catatan:</strong> Subbab ini meminta pembaca menyatakan algoritme pemotongan sebagai langkah yang dapat diimplementasikan dan dianalisis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melatih penulisan pseudocode yang mencakup masukan, klasifikasi, interpolasi, keluaran, kasus batas, dan kompleksitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan format masukan: urutan titik poligon dan koefisien garis $(a,b,c)$.</li>
<li>Hitung tanda setiap titik sekali, lalu proses semua sisi siklis.</li>
<li>Jelaskan cara memasukkan titik sudut, titik potong, dan sisi yang berimpit tanpa duplikasi.</li>
<li>Jelaskan batas asumsi, keluaran untuk komponen terpisah, dan kompleksitas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masukan adalah urutan $P[0\ldots n-1]$ dan garis dengan $(a,b)\ne(0,0)$. Keluaran konseptual ialah daftar siklus untuk sisi positif dan negatif. Fungsi klasifikasi mengembalikan tanda dari $s(P_i)=ax_i+by_i+c$. Dalam implementasi, keadaan titik pada garis harus dibedakan dari dua tanda ketat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerangka satu setengah bidang dapat ditulis sebagai berikut: hitung $s_i=s(P_i)$; untuk setiap $i$, tetapkan $P=P_i$ dan $Q=P_{(i+1)\bmod n}$; tambahkan $P$ jika memenuhi setengah bidang keluaran; jika $s_i s_{i+1}&lt;0$, hitung $t=s_i/(s_i-s_{i+1})$ dan tambahkan $P+t(Q-P)$. Setelah seluruh sisi diproses, rapikan titik berurutan yang sama dan tutup batas hasil dengan aturan topologi yang sesuai. Jalankan kerangka untuk kedua tanda. Kerangka ini cukup untuk poligon cembung dengan penanganan konsisten atas titik pada garis. Untuk poligon cekung, keluaran harus dipisah menjadi komponen dan siklus batas; jangan menutup satu daftar global secara otomatis. Klasifikasi dan pencatatan dasar memerlukan $O(n)$ waktu; keluaran memerlukan tambahan $O(k)$ waktu dan ruang untuk $k$ titik. Jika penyusunan komponen memakai struktur penghubung tambahan, analisis biaya struktur tersebut secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Terapkan kerangka pada segitiga $P_0=(0,0),P_1=(4,0),P_2=(0,2)$ dan garis $x+y-2=0$. Nilai tanda adalah $-2,2,0$. Sisi $P_0P_1$ memotong pada $t=1/2$, sehingga $I_1=(2,0)$. Sisi $P_1P_2$ memotong: nilai ujung $2$ dan $0$, jadi titik potongnya tepat $P_2=(0,2)$, bukan titik interior baru. Titik $P_2$ harus dideduplikasi saat kedua sisi yang bertemu di sana diproses. Sisi $P_2P_0$ berada pada sisi negatif atau pada garis hanya di ujungnya. Hasil positif adalah segitiga $(2,0),(4,0),(0,2)$; hasil negatif adalah segitiga $(0,0),(2,0),(0,2)$. Luasnya masing-masing $2$ dan $2$, sama dengan luas awal $4$.</li>
<li><strong>Latihan 1:</strong> Tuliskan pseudocode untuk memotong poligon cembung oleh garis, dengan aturan eksplisit untuk titik sudut pada garis, lalu nyatakan kompleksitas waktu dan ruangnya.</li>
<li><strong>Latihan 2:</strong> Ubah spesifikasi agar mendukung poligon cekung yang hasil irisannya dapat memiliki banyak komponen. Jelaskan struktur yang dipakai untuk menyusun siklus batas dan pemeriksaan yang dilakukan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Latihan menargetkan pemotongan poligon oleh satu garis. Pemotongan berulang oleh banyak garis, operasi Boolean, kurva, dan perhitungan eksak pada semua jenis bilangan tidak diwajibkan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan definisi, rumus potong, contoh, dan validasi. Pembaca dapat membandingkan asumsi serta cara penyajian algoritme dengan de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4>
<p>Menulis pseudocode tanpa mendefinisikan tanda, tidak memproses sisi terakhir ke sisi pertama, mengabaikan kasus nilai nol, atau menyebut $O(n)$ tanpa menghitung biaya penulisan keluaran.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Triangulasi poligon sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemecahan poligon sederhana menjadi segitiga, kriteria diagonal yang sah, triangulasi poligon cembung, serta pemeriksaan hasil secara numerik dan visual; pembahasan dibatasi pada poligon tanpa lubang dan tanpa sisi yang berpotongan.</p>

<details>
<summary><h3>A. Memecah menjadi segitiga</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan triangulasi sebagai partisi poligon sederhana menjadi segitiga-segitiga yang tidak saling tumpang tindih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami struktur triangulasi dan menentukan jumlah segitiga serta diagonal yang diperlukan untuk poligon sederhana dengan $n$ titik sudut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Poligon sederhana memiliki batas berupa rantai sisi tertutup yang tidak berpotongan sendiri, selain pada titik ujung sisi berurutan.</li>
<li>Triangulasi adalah partisi interior poligon menjadi segitiga-segitiga dengan titik sudut dari poligon; sisi poligon dan diagonal membentuk seluruh sisi segitiga.</li>
<li>Untuk poligon sederhana dengan $n\geq 3$ titik sudut, setiap triangulasi memiliki tepat $n-2$ segitiga dan $n-3$ diagonal interior.</li>
<li>Diagonal triangulasi tidak saling berpotongan di bagian dalamnya, dan gabungan segitiga tepat menutupi poligon.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $P=(v_1,v_2,\ldots,v_n)$ adalah poligon sederhana, dengan urutan titik mengikuti batasnya. Sisi batas ialah $v_iv_{i+1}$, dengan indeks siklis sehingga $v_{n+1}=v_1$. Diagonal ialah ruas $v_iv_j$ yang menghubungkan dua titik sudut tak berurutan. Triangulasi $T$ terdiri atas sisi batas dan himpunan diagonal interior yang membagi $P$ menjadi segitiga-segitiga. Jumlah segitiga dan diagonal tersebut tidak bergantung pada bentuk poligon.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Anggap graf planar triangulasi terhubung dan seluruh titik sudut poligon menjadi simpul. Dengan $V=n$, $E=n+d$ untuk $d$ diagonal, dan $F=t+1$ jika muka luar ikut dihitung, rumus Euler memberi $V-E+F=2$, sehingga $t=d+1$. Menghitung insidensi sisi segitiga memberi $3t=n+2d$, sebab sisi batas dihitung sekali dan diagonal dua kali. Menyelesaikan kedua persamaan menghasilkan $t=n-2$ dan $d=n-3$. Rumus ini memeriksa jumlah, bukan menentukan letak diagonal. Kerangka penghitungan ini sejalan dengan pembahasan triangulasi poligon pada de Berg et al. (2008) dan Mount (2007).</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Poligon sederhana dengan $n=7$ titik sudut harus menghasilkan $t=7-2=5$ segitiga dan $d=7-3=4$ diagonal. Pemeriksaan Euler: $V=7$, $E=7+4=11$, $F=5+1=6$, sehingga $V-E+F=7-11+6=2$. Nilai ini konsisten; pemeriksaan tersebut belum membuktikan bahwa susunan diagonal tertentu sah.</li>
<li><strong>Latihan 1:</strong> Tentukan jumlah segitiga dan diagonal dalam triangulasi poligon sederhana dengan $n=12$ titik sudut.</li>
<li><strong>Latihan 2:</strong> Jika suatu partisi memiliki $n=9$ titik sudut dan 6 diagonal interior, periksa apakah jumlah diagonalnya sesuai syarat triangulasi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rumus jumlah berlaku bagi poligon sederhana tanpa lubang. Poligon dengan lubang atau batas yang berpotongan memerlukan model dan hitungan berbeda; penentuan diagonal yang sah dibahas pada subbab berikutnya. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Hasil hitungan menjadi pemeriksaan awal bagi algoritme pemilihan diagonal, contoh poligon cembung, dan verifikasi gambar pada subbab D dan E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap kumpulan $n-3$ diagonal pasti merupakan triangulasi. Jumlah yang benar belum menjamin diagonal berada di dalam poligon atau tidak saling berpotongan.</p>
</details>

<details>
<summary><h3>B. Memilih diagonal layak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan uji geometris untuk membedakan diagonal internal yang sah dari ruas yang keluar dari poligon atau memotong batasnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kelayakan diagonal dan memahami prosedur pemotongan poligon yang dapat diulang hingga semua bagiannya berupa segitiga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Diagonal harus menghubungkan dua titik sudut tak berurutan, berada di dalam poligon, dan tidak memotong batas selain pada kedua ujungnya.</li>
<li>Uji orientasi menentukan apakah tiga titik berbelok ke kiri, berbelok ke kanan, atau segaris.</li>
<li>Metode kuping (ear clipping) memilih titik sudut cembung yang segitiganya berada di dalam poligon dan tidak memuat titik sudut lain di interior segitiga.</li>
<li>Untuk poligon sederhana dalam posisi umum, pengulangan pemotongan kuping menghasilkan triangulasi; implementasi langsung dengan pemindaian ulang berbiaya $O(n^2)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk titik $a=(a_x,a_y)$, $b=(b_x,b_y)$, dan $c=(c_x,c_y)$, definisikan orientasi
$\operatorname{orient}(a,b,c)=(b_x-a_x)(c_y-a_y)-(b_y-a_y)(c_x-a_x)$.
Nilai positif berarti belok kiri, negatif berarti belok kanan, dan nol berarti segaris. Untuk poligon berorientasi berlawanan arah jarum jam, titik $v_i$ cembung secara lokal jika $\operatorname{orient}(v_{i-1},v_i,v_{i+1})&gt;0$; tanda berbalik untuk orientasi searah jarum jam. Kuping adalah titik cembung yang segitiga dari titik itu dan dua tetangganya seluruhnya berada dalam poligon serta tidak memuat titik sudut poligon lain di interiornya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur kuping untuk poligon berorientasi berlawanan arah jarum jam: (1) periksa setiap titik aktif $v_i$; (2) gugurkan kandidat jika orientasinya tidak positif; (3) bentuk segitiga $(v_{i-1},v_i,v_{i+1})$ dan periksa bahwa tidak ada titik sudut aktif lain di dalam segitiga; (4) jika lolos, catat segitiga, tambahkan diagonal $v_{i-1}v_{i+1}$ bila kedua ujungnya tak berurutan, lalu hapus $v_i$ dari daftar aktif; (5) ulangi sampai tersisa tiga titik, yang menjadi segitiga terakhir. Untuk jaminan pada implementasi geometris, perlakukan titik batas segitiga dan kasus segaris secara konsisten, serta pastikan diagonal baru tidak menembus batas. Pemindaian semua kandidat dan titik untuk setiap penghapusan memberi batas sederhana $O(n^2)$, tidak termasuk biaya bilangan berpresisi tak terbatas. Kuping poligon sederhana dan triangulasi dibahas dalam de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk tiga titik berurutan $a=(0,0)$, $b=(4,0)$, dan $c=(3,2)$, diperoleh $\operatorname{orient}(a,b,c)=4\cdot2-0\cdot3=8&gt;0$. Jadi belokan di $b$ cembung untuk batas berorientasi berlawanan arah jarum jam. Namun, untuk menyatakan $b$ sebagai kuping, tetap periksa bahwa segitiga $abc$ berada di dalam poligon dan tidak berisi titik sudut lain. Pada pemindaian sederhana untuk $n=6$, paling banyak 3 titik dihapus sebelum tersisa segitiga; pemeriksaan kandidat dan titik secara berulang tetap dibatasi oleh $O(6^2)$, yaitu orde 36 uji dasar.</li>
<li><strong>Latihan 1:</strong> Hitung orientasi titik $(1,1)$, $(4,1)$, dan $(2,3)$, lalu tentukan arah beloknya.</li>
<li><strong>Latihan 2:</strong> Untuk poligon sederhana berorientasi berlawanan arah jarum jam, jelaskan mengapa sudut cekung tidak dapat langsung dipilih sebagai kuping dalam prosedur di atas.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Uraian ini memberikan uji dasar dan kompleksitas prosedur pemindaian ulang, bukan implementasi optimal. Kasus titik berulang, sisi berpanjang nol, dan toleransi numerik harus ditangani sebagai kebijakan input yang eksplisit. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Orientasi dan uji kuping menyediakan dasar untuk menyusun contoh triangulasi serta memeriksa apakah diagonal pada hasil komputasi benar-benar layak.</p>
<h4>Kesalahan umum</h4>
<p>Menguji hanya apakah ruas diagonal tidak melintasi sisi poligon. Ruas dapat tidak memotong sisi tetapi tetap berada di luar poligon; uji keterletakan di interior tetap diperlukan.</p>
</details>

<details>
<summary><h3>C. Contoh poligon cembung</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membangun triangulasi konkret pada poligon cembung dan memeriksa jumlah serta luas hasilnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan triangulasi kipas pada poligon cembung dan menguji hasil menggunakan koordinat, orientasi, serta luas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada poligon cembung, ruas yang menghubungkan dua titik sudut berada di dalam atau pada batas poligon.</li>
<li>Memilih satu titik sudut dan menghubungkannya ke semua titik sudut tak bersebelahan menghasilkan triangulasi kipas.</li>
<li>Contoh koordinat memungkinkan pemeriksaan silang melalui determinan orientasi dan rumus luas shoelace.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ambil poligon berurutan berlawanan arah jarum jam dengan $v_1=(0,0)$, $v_2=(4,0)$, $v_3=(5,3)$, $v_4=(2,5)$, dan $v_5=(-1,3)$. Triangulasi kipas dari $v_1$ menggunakan diagonal $v_1v_3$ dan $v_1v_4$, sehingga segitiganya ialah $T_1=(v_1,v_2,v_3)$, $T_2=(v_1,v_3,v_4)$, dan $T_3=(v_1,v_4,v_5)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa setiap belokan berurutan berorientasi positif: hasil untuk tiga rangkap titik siklis berturut-turut ialah $12$, $11$, $11$, $12$, dan $12$. Karena semuanya positif dan poligon sederhana, urutan ini cembung ketat. Luas segitiga dihitung dengan $A(a,b,c)=\frac12|\operatorname{orient}(a,b,c)|$. Maka luas $T_1=12/2=6$, $T_2=19/2=9{,}5$, dan $T_3=11/2=5{,}5$, dengan total $21$. Luas poligon dari shoelace juga $|\sum_i(x_i y_{i+1}-y_i x_{i+1})|/2=|12+19+11|/2=21$. Jumlah segitiga $3=5-2$ dan jumlah diagonal $2=5-3$; luas yang sama mengonfirmasi tidak ada bagian yang hilang atau terhitung ganda, sementara argumen kecembungan menjamin diagonal kipas berada di dalam poligon.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk titik pada definisi, $\operatorname{orient}(v_1,v_2,v_3)=4\cdot3=12$, $\operatorname{orient}(v_1,v_3,v_4)=5\cdot5-3\cdot2=19$, dan $\operatorname{orient}(v_1,v_4,v_5)=2\cdot3-5\cdot(-1)=11$. Luas total segitiga ialah $6+9{,}5+5{,}5=21$, sama dengan luas poligon; hasil akhir adalah tiga segitiga dengan dua diagonal kipas.</li>
<li><strong>Latihan 1:</strong> Gunakan kipas dari $v_2$ pada poligon yang sama. Tuliskan tiga segitiga dan dua diagonalnya, lalu verifikasi jumlah luasnya $21$.</li>
<li><strong>Latihan 2:</strong> Buat poligon cembung beraturan dengan enam titik sudut pada lingkaran satuan. Tentukan jumlah segitiga dan diagonal pada triangulasi kipas tanpa perlu menghitung koordinat eksak.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Konstruksi kipas ini berlaku langsung karena poligon cembung. Untuk poligon cekung, diagonal dari satu titik sudut belum tentu berada di dalam poligon, sehingga diperlukan uji kelayakan atau algoritme kuping. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menyediakan data acuan bagi pemeriksaan luas, jumlah elemen, dan tampilan gambar pada subbab D dan E.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan bahwa semua diagonal dari satu titik sudut pasti sah pada poligon apa pun. Kesimpulan tersebut hanya dijamin oleh kecembungan dalam konstruksi kipas ini.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan struktural dan numerik untuk menemukan triangulasi yang tidak lengkap atau tidak sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memvalidasi keluaran triangulasi menggunakan hitungan, keterhubungan, uji perpotongan, keterletakan, dan luas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa jumlah segitiga $n-2$, jumlah diagonal $n-3$, dan bahwa setiap segitiga berluas positif.</li>
<li>Periksa setiap diagonal terhadap batas poligon dan diagonal lain; perpotongan interior antara diagonal tidak diperbolehkan.</li>
<li>Periksa bahwa segitiga berada di dalam poligon dan bahwa luas gabungannya sama dengan luas poligon.</li>
<li>Gunakan beberapa pemeriksaan yang saling melengkapi; satu pemeriksaan numerik saja tidak selalu mendeteksi kesalahan topologi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan keluaran berisi himpunan segitiga $T$ dan himpunan diagonal $D$. Untuk setiap segitiga $t=(a,b,c)$, luas bertanda ialah $\operatorname{orient}(a,b,c)/2$; nilai nol menandakan segitiga degenerat. Untuk poligon sederhana, luas absolutnya dihitung dengan shoelace. Uji perpotongan ruas membandingkan orientasi ujung-ujung dua ruas, dengan penanganan terpisah bagi ruas kollinear atau yang bertemu di ujung bersama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validasi berurutan: (1) pastikan input membentuk poligon sederhana; (2) hitung $|T|$ dan $|D|$, lalu bandingkan dengan $n-2$ dan $n-3$; (3) pastikan setiap segitiga memakai titik sudut poligon, memiliki luas positif setelah orientasinya dinormalisasi, dan tidak memiliki sisi yang saling menyilang; (4) pastikan diagonal berada di dalam poligon dan pasangan diagonal tidak berpotongan di interior; (5) periksa luas total $\sum_{t\in T} A(t)=A(P)$ dengan toleransi yang sesuai untuk aritmetika titik-mengambang; (6) bila diperlukan, periksa bahwa setiap sisi interior dipakai oleh tepat dua segitiga dan setiap sisi batas oleh tepat satu. Untuk contoh pada subbab C, hitungan $|T|=3$, $|D|=2$, dan $6+9{,}5+5{,}5=21$ cocok dengan luas poligon $21$. Toleransi tidak boleh dipakai untuk menggantikan uji topologi yang tepat.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan triangulasi poligon lima titik melaporkan tiga segitiga dengan luas $6$, $9{,}5$, dan $5{,}5$, serta dua diagonal. Hitungan sesuai $n-2=3$ dan $n-3=2$, sementara jumlah luas $21$ sama dengan luas poligon contoh. Jika salah satu diagonal memotong diagonal lainnya di bagian dalam, keluaran tetap harus ditolak: jumlah dan luas saja tidak membuktikan struktur yang sah.</li>
<li><strong>Latihan 1:</strong> Suatu poligon dengan delapan titik sudut menghasilkan enam segitiga dan lima diagonal. Tentukan pemeriksaan hitungan mana yang gagal.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa dua segitiga bertumpang tindih dapat membuat jumlah luas berbeda dari luas poligon, dan mengapa nilai luas yang cocok tetap perlu disertai pemeriksaan sisi atau perpotongan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini mengasumsikan koordinat planar dan poligon sederhana. Implementasi produksi perlu menetapkan kebijakan untuk koordinat hampir kollinear, pembulatan, serta perbandingan bilangan titik-mengambang. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan numerik di sini melengkapi verifikasi visual pada subbab E; keduanya berguna untuk menguji hasil algoritme dan menemukan cacat implementasi.</p>
<h4>Kesalahan umum</h4>
<p>Menerima hasil hanya karena jumlah segitiga dan diagonal benar. Diagonal yang berpotongan, segitiga di luar batas, atau segitiga berluas nol tetap dapat menggagalkan triangulasi.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan gambar koordinat sebagai sarana memeriksa letak segitiga dan diagonal, bukan sebagai pengganti uji geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membaca representasi visual triangulasi dan mengenali tanda-tanda hasil yang salah sebelum mencocokkannya dengan pemeriksaan numerik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gambarkan batas poligon dan diagonal dengan skala serta urutan titik yang konsisten.</li>
<li>Tampilkan setiap segitiga secara terpisah atau gunakan warna transparan agar tumpang tindih dan celah terlihat.</li>
<li>Bandingkan gambar dengan hitungan $n-2$ dan $n-3$ serta luas yang dihitung sebelumnya.</li>
<li>Garis pada gambar dapat tampak berpotongan atau terpisah karena resolusi; keputusan akhir didasarkan pada koordinat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gambar berikut memakai koordinat poligon cembung pada subbab C. Sumbu $y$ pada SVG dibalik untuk tampilan layar, tetapi koordinat geometri tetap mengikuti sistem Kartesius. Garis tebal menunjukkan batas; garis putus-putus menunjukkan diagonal kipas; angka menandai titik sudut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa gambar, cocokkan tiap segitiga berwarna dengan daftar $T_1,T_2,T_3$, lalu cocokkan garis putus-putus dengan diagonal $v_1v_3$ dan $v_1v_4$. Pastikan tidak tampak celah, tumpang tindih, atau diagonal di luar batas. Setelah itu, konfirmasikan secara numerik: tiga segitiga, dua diagonal, jumlah luas $21$, dan luas poligon $21$. Gambar hanya proyeksi visual; uji orientasi dan perpotongan tetap perlu dilakukan pada koordinat asli.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pada SVG, koordinat Kartesius $(x,y)$ dipetakan ke posisi layar $(80+60x, 340-60y)$. Lima titik poligon menjadi $(80,340)$, $(320,340)$, $(380,160)$, $(200,40)$, dan $(20,160)$. Diagonal kipas tampak dari titik pertama ke titik ketiga dan ke titik keempat. Hitungan hasil tetap tiga segitiga dan dua diagonal; luas pada koordinat asli, bukan luas piksel, ialah $21$.
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 390" role="img" aria-label="Poligon cembung lima titik dengan triangulasi kipas">
<rect x="0" y="0" width="420" height="390" fill="white"/>
<polygon points="80,340 320,340 380,160" fill="#d7eaff"/>
<polygon points="80,340 380,160 200,40" fill="#e2f4d8"/>
<polygon points="80,340 200,40 20,160" fill="#ffe6cc"/>
<polygon points="80,340 320,340 380,160 200,40 20,160" fill="none" stroke="#222" stroke-width="3"/>
<line x1="80" y1="340" x2="380" y2="160" stroke="#b22222" stroke-width="2" stroke-dasharray="7 5"/>
<line x1="80" y1="340" x2="200" y2="40" stroke="#b22222" stroke-width="2" stroke-dasharray="7 5"/>
<g fill="#111" font-family="sans-serif" font-size="16">
<circle cx="80" cy="340" r="4"/><text x="58" y="365">v₁</text>
<circle cx="320" cy="340" r="4"/><text x="324" y="360">v₂</text>
<circle cx="380" cy="160" r="4"/><text x="386" y="164">v₃</text>
<circle cx="200" cy="40" r="4"/><text x="205" y="38">v₄</text>
<circle cx="20" cy="160" r="4"/><text x="2" y="154">v₅</text>
</g>
</svg></li>
<li><strong>Latihan 1:</strong> Ubah diagonal pada gambar sehingga keduanya berpotongan di interior. Jelaskan pemeriksaan mana yang menolak hasil tersebut.</li>
<li><strong>Latihan 2:</strong> Buat gambar poligon cekung dengan koordinat pilihan sendiri. Tandai satu ruas antara dua titik sudut yang berada di luar interior, lalu jelaskan mengapa gambar perlu dikonfirmasi dengan uji keterletakan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Gambar contoh hanya menunjukkan satu triangulasi poligon cembung dan tidak dimaksudkan sebagai metode pembuktian. Visualisasi dapat menyamarkan celah kecil atau masalah presisi. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Gambar menghubungkan konstruksi pada subbab C dengan daftar pemeriksaan pada subbab D, sehingga pembaca dapat mencocokkan bentuk, hitungan, dan luas.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap gambar yang tampak rapi pasti benar. Skala, ketebalan garis, dan pembulatan koordinat dapat menyembunyikan perpotongan atau membuat ruas tampak berada di dalam padahal tidak.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Grafik dan mesh dua dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas representasi titik, sisi, dan segitiga sebagai struktur diskret di bidang serta pemeriksaan keterhubungan dan biaya dasar algoritmanya; pembahasan tidak mencakup konstruksi triangulasi umum atau analisis mesh berkualitas.</p>

<details>
<summary><h3>A. Titik dan sisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan representasi graf geometris dengan titik sebagai simpul dan ruas garis sebagai sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan graf abstrak dari realisasi geometrisnya dan menetapkan notasi yang dapat dipakai untuk menyimpan mesh.</p>
<h4>Poin bahasan</h4><ul><li>Himpunan simpul dan sisi.</li><li>Koordinat sebagai atribut simpul.</li><li>Derajat simpul dan daftar ketetanggaan.</li><li>Graf sederhana: tanpa sisi loop dan tanpa sisi ganda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graf tak berarah ditulis $G=(V,E)$, dengan $V$ himpunan simpul dan $E$ himpunan pasangan tak berurutan $\{u,v\}$ untuk $u,v\in V$. Realisasi geometris memberi setiap simpul $v_i$ koordinat $p_i=(x_i,y_i)\in\mathbb{R}^2$; sisi $\{v_i,v_j\}$ direalisasikan sebagai ruas tertutup $[p_i,p_j]=\{(1-t)p_i+tp_j:0\le t\le1\}$. Derajat $\deg(v)$ adalah banyaknya sisi yang bersisian dengan $v$. Daftar ketetanggaan menyimpan tetangga tiap simpul, sedangkan daftar sisi menyimpan satu pasangan simpul untuk setiap sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuat graf, beri indeks pada koordinat, lalu simpan setiap sisi sebagai pasangan indeks yang sah. Graf tak berarah harus mencatat sisi $\{i,j\}$ satu kali; jika disimpan sebagai daftar ketetanggaan, sisi itu muncul pada daftar $i$ dan $j$. Pemeriksaan dasar meliputi $i\ne j$, indeks berada dalam rentang, serta tidak ada pasangan berulang. Jumlah derajat memenuhi $\sum_{v\in V}\deg(v)=2|E|$, sebab tiap sisi menyumbang satu pada derajat di kedua ujungnya.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil $p_0=(0,0)$, $p_1=(3,0)$, $p_2=(3,2)$, $p_3=(0,2)$ dan $E=\{\{0,1\},\{1,2\},\{2,3\},\{3,0\}\}$. Ada $|V|=4$ dan $|E|=4$. Setiap simpul berderajat $2$, sehingga $\sum\deg(v)=8=2|E|$. Panjang sisi berturut-turut $3,2,3,2$, jadi kelilingnya $10$.</li><li><strong>Latihan 1:</strong> Untuk lima simpul dan sisi $\{0,1\},\{1,2\},\{2,0\},\{2,3\}$, tulis derajat setiap simpul dan verifikasi jumlah derajat.</li><li><strong>Latihan 2:</strong> Tentukan apakah daftar sisi yang diberikan memuat sisi ganda atau loop, lalu usulkan validasi indeksnya.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penyimpanan graf berarah, graf berbobot secara mendalam, ataupun struktur data khusus untuk graf sangat besar. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Notasi graf menjadi dasar untuk mendeskripsikan sisi geometris pada subbab B dan insidensi segitiga pada subbab C; representasi graf planar merupakan konteks umum dalam de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4><p>Menganggap koordinat saja menentukan graf, padahal pasangan simpul yang menjadi sisi juga harus diberikan; menghitung sisi tak berarah dua kali; dan menyamakan sisi graf dengan ruas yang pasti tidak berpotongan.</p>
</details>

<details>
<summary><h3>B. Sisi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan operasi geometris dasar pada ruas garis dan syarat yang perlu diperiksa ketika ruas menjadi sisi mesh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung panjang, arah, dan orientasi sisi serta mengenali persilangan sisi melalui predikat geometris sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Vektor arah dan panjang Euclidean.</li><li>Determinan orientasi tiga titik.</li><li>Persilangan ruas dan kasus titik segaris.</li><li>Perbedaan persilangan geometris dengan ketetanggaan graf.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk ujung $A=(x_1,y_1)$ dan $B=(x_2,y_2)$, vektor sisi ialah $B-A=(x_2-x_1,y_2-y_1)$ dan panjangnya $\|B-A\|=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. Untuk titik $A,B,C$, orientasi bertanda ditentukan oleh $\operatorname{orient}(A,B,C)=(x_B-x_A)(y_C-y_A)-(y_B-y_A)(x_C-x_A)$. Nilai positif berarti urutan berlawanan arah jarum jam, negatif berarti searah jarum jam, dan nol berarti segaris.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah dua ruas berpotongan, hitung empat orientasi: $\operatorname{orient}(A,B,C)$, $\operatorname{orient}(A,B,D)$, $\operatorname{orient}(C,D,A)$, dan $\operatorname{orient}(C,D,B)$. Jika kedua pasangan memiliki tanda berlawanan secara ketat, ruas berpotongan di bagian dalam. Kasus orientasi nol memerlukan pemeriksaan tambahan apakah titik segaris terletak dalam kotak pembatas ruas. Jika ruas berbagi ujung, tentukan terlebih dahulu apakah kontak ujung itu diizinkan oleh model mesh. Perhitungan panjang dapat memakai kuadrat panjang untuk menghindari akar bila hanya perlu membandingkan panjang.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil ruas $AB$ dengan $A=(0,0)$, $B=(4,0)$ dan ruas $CD$ dengan $C=(2,-1)$, $D=(2,1)$. Orientasi terhadap $AB$ adalah $\operatorname{orient}(A,B,C)=-4$ dan $\operatorname{orient}(A,B,D)=4$. Sebaliknya, $\operatorname{orient}(C,D,A)=4$ dan $\operatorname{orient}(C,D,B)=-4$. Kedua pasangan berlawanan tanda, jadi ruas berpotongan di $(2,0)$. Panjang $AB=4$ dan panjang $CD=2$.</li><li><strong>Latihan 1:</strong> Hitung orientasi $(A,B,C)$ untuk $A=(1,1)$, $B=(5,2)$, $C=(2,4)$ dan nyatakan arah putarannya.</li><li><strong>Latihan 2:</strong> Uji apakah ruas dari $(0,0)$ ke $(3,0)$ dan dari $(1,0)$ ke $(4,0)$ beririsan; jelaskan mengapa pemeriksaan tanda ketat saja tidak cukup.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan algoritma sweep-line untuk menguji persilangan semua pasangan sisi dan tidak membahas kurva Bézier sebagai sisi mesh; Pomax (2023) relevan untuk representasi kurva Bézier, bukan sebagai definisi ruas lurus di sini.</p>
<h4>Keterkaitan</h4><p>Predikat orientasi membantu memeriksa urutan titik segitiga pada subbab C dan mendeteksi sisi yang melanggar keteraturan geometris pada contoh mesh di subbab D.</p>
<h4>Kesalahan umum</h4><p>Menganggap hasil orientasi nol selalu berarti ruas berpotongan, mengabaikan kasus kolinear, atau menyimpulkan bahwa dua sisi tidak beririsan hanya karena pasangan simpulnya berbeda.</p>
</details>

<details>
<summary><h3>C. Segitiga sebagai sel</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memodelkan segitiga sebagai sel dua dimensi yang dibatasi tiga sisi dan berbagi batas dengan sel lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan representasi simpul-sisi dengan sel segitiga, termasuk luas, orientasi, dan hubungan insidensi.</p>
<h4>Poin bahasan</h4><ul><li>Segitiga nondegenerat dan urutan titik.</li><li>Luas melalui determinan orientasi.</li><li>Insidensi sel dengan simpul dan sisi.</li><li>Sisi batas dan sisi interior pada mesh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sel segitiga $\tau=[v_i,v_j,v_k]$ memiliki tiga simpul berbeda dan realisasi berupa selubung konveks koordinatnya. Segitiga nondegenerat jika $\operatorname{orient}(p_i,p_j,p_k)\ne0$. Luasnya $A(\tau)=\frac12|\operatorname{orient}(p_i,p_j,p_k)|$. Urutan berlawanan arah jarum jam memberi orientasi positif. Dalam mesh segitiga yang konsisten, dua sel berbeda boleh berbagi sisi penuh, tetapi interior sel tidak saling tumpang tindih; sisi yang dimiliki satu sel adalah sisi batas, sedangkan sisi yang dimiliki dua sel adalah sisi interior.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap sel, catat tiga indeks simpul dan bentuk tiga pasangan sisi tak berarahnya. Tolak sel dengan simpul berulang atau determinan nol. Untuk menentukan sisi batas, hitung berapa kali setiap pasangan simpul muncul pada daftar sel: frekuensi satu menandai sisi batas dan frekuensi dua menandai sisi interior pada mesh manifold dua dimensi tanpa sambungan nonmanifold. Frekuensi lebih dari dua menandakan struktur yang perlu diperiksa.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $A=(0,0)$, $B=(4,0)$, $C=(1,3)$, diperoleh $\operatorname{orient}(A,B,C)=4\cdot3-0\cdot1=12$, sehingga luas segitiga adalah $6$. Urutan $A,B,C$ berlawanan arah jarum jam. Jika sel kedua ialah $[A,C,D]$ dengan $D=(0,3)$, sisi $AC$ muncul pada kedua sel dan menjadi sisi bersama; sisi $AB$ hanya muncul sekali dalam daftar tersebut.</li><li><strong>Latihan 1:</strong> Hitung luas segitiga dengan titik $(0,0)$, $(2,1)$, dan $(1,4)$, serta tentukan orientasinya.</li><li><strong>Latihan 2:</strong> Dari dua daftar sel segitiga, hitung frekuensi setiap sisi dan klasifikasikan sisi batas serta sisi interior.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas triangulasi Delaunay, kualitas sudut, elemen hingga, atau struktur kompleks sel berdimensi lebih tinggi. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Model sel dan insidensi ini mengikuti konsep dasar mesh segitiga dan graf planar yang menjadi latar pembahasan geometri komputasi dalam de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4><p>Menggunakan luas bertanda sebagai luas biasa tanpa nilai mutlak, menerima segitiga kolinear, atau menganggap dua sel yang berbagi simpul saja telah berbagi sisi.</p>
</details>

<details>
<summary><h3>D. Contoh mesh sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun mesh persegi konkret menjadi dua sel segitiga dan memeriksa konsistensi indeks serta insidensinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah koordinat dan konektivitas sederhana menjadi mesh segitiga yang dapat dihitung dan diverifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Daftar koordinat dan indeks simpul.</li><li>Diagonal sebagai sisi bersama.</li><li>Luas sel dan luas gabungan.</li><li>Jumlah simpul, sisi, dan sel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mesh contoh dinyatakan oleh daftar simpul $V$, daftar sisi $E$, dan daftar sel $F$. Setiap sel ditulis sebagai tiga indeks simpul. Diagonal persegi dipilih dari satu sudut ke sudut berhadapan; pilihan ini menentukan konektivitas, bukan koordinat simpulnya. Untuk persegi dengan batas empat sisi dan satu diagonal, jumlah sisi adalah lima.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan koordinat, bentuk dua segitiga menggunakan diagonal yang sama pada kedua sel, lalu kumpulkan pasangan sisi tanpa mengulang pasangan yang sama. Hitung orientasi setiap sel dan luasnya. Verifikasi bahwa luas total sel sama dengan luas persegi, sisi diagonal muncul dua kali dalam insidensi sel, dan setiap sisi batas muncul sekali. Untuk mesh terhubung berbentuk cakram, pemeriksaan Euler memberi $|V|-|E|+|F|=1$ jika $F$ hanya menghitung sel dua dimensi; jika wajah luar ikut dihitung, relasinya menjadi $|V|-|E|+|F_{\text{total}}|=2$.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil $v_0=(0,0)$, $v_1=(2,0)$, $v_2=(2,2)$, $v_3=(0,2)$ dan sel $[v_0,v_1,v_2]$, $[v_0,v_2,v_3]$. Determinan kedua sel masing-masing $4$, jadi luasnya $2$ dan $2$, total $4$, sama dengan luas persegi $2\cdot2=4$. Himpunan sisinya ialah $\{01,12,23,30,02\}$, jadi $|V|=4$, $|E|=5$, $|F|=2$ dan $4-5+2=1$. Diagonal $02$ muncul pada kedua sel; empat sisi persegi masing-masing muncul sekali.</li><li><strong>Latihan 1:</strong> Ulangi hitungan dengan diagonal $v_1v_3$ dan verifikasi luas serta relasi Euler.</li><li><strong>Latihan 2:</strong> Buat mesh persegi panjang berukuran $3\times2$ dengan satu diagonal dan hitung luas kedua sel serta jumlah sisinya.</li></ul>
<h4>Batas Cakupan</h4><p>Contoh ini hanya mesh kecil tanpa lubang dan tanpa batas melengkung; tidak digunakan untuk menyimpulkan bahwa setiap mesh memiliki konektivitas yang sama. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Contoh menggabungkan notasi graf pada subbab A, predikat sisi pada subbab B, dan sel segitiga pada subbab C, lalu menyediakan data untuk uji keterhubungan pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mencatat diagonal hanya pada satu segitiga, menghitung sisi bersama dua kali dalam himpunan sisi, atau memasukkan wajah luar ke jumlah sel tanpa mengubah konvensi Euler.</p>
</details>

<details>
<summary><h3>E. Memeriksa keterhubungan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan traversal graf untuk menentukan apakah semua simpul mesh dapat dicapai satu sama lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jumlah komponen terhubung dan membedakan keterhubungan graf dari keteraturan geometris mesh.</p>
<h4>Poin bahasan</h4><ul><li>Lintasan dan komponen terhubung.</li><li>Traversal breadth-first search (BFS) atau depth-first search (DFS).</li><li>Kompleksitas berdasarkan simpul dan sisi.</li><li>Validasi bahwa daftar ketetanggaan konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua simpul terhubung jika terdapat lintasan sisi dari simpul pertama ke simpul kedua. Komponen terhubung adalah himpunan simpul maksimal yang saling terhubung. Graf terhubung jika memiliki satu komponen. Pada graf dengan $n=|V|$ simpul dan $m=|E|$ sisi, keterhubungan diperiksa pada graf kombinatorial; pemeriksaan ini sendiri tidak menjamin sisi tidak berpotongan secara geometris.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi semua simpul sebagai belum dikunjungi. Untuk setiap simpul yang belum dikunjungi, mulai BFS atau DFS dan tandai semua simpul yang tercapai; setiap awal traversal menambah hitungan komponen satu. Dengan daftar ketetanggaan yang menyimpan setiap sisi pada kedua ujung, waktu total adalah $O(n+m)$ dan ruang tambahan $O(n)$ untuk penanda serta struktur antrean atau tumpukan. Untuk mesh segitiga, simpul yang terisolasi juga harus diperiksa, sehingga jangan hanya memulai traversal dari simpul yang muncul dalam daftar sisi.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Gunakan simpul $0,1,2,3,4$ dan sisi $\{0,1\},\{1,2\},\{3,4\}$. Mulai BFS dari $0$: kunjungan mencapai $0,1,2$, sehingga komponen pertama berukuran $3$. Simpul $3$ belum dikunjungi, dan BFS berikutnya mencapai $3,4$, sehingga komponen kedua berukuran $2$. Graf memiliki dua komponen dan tidak terhubung. Dengan $n=5$, $m=3$, biaya traversal adalah $O(5+3)=O(8)$ operasi skala input, yakni $O(n+m)$.</li><li><strong>Latihan 1:</strong> Tambahkan sisi $\{2,3\}$ pada graf contoh dan hitung ulang jumlah komponennya.</li><li><strong>Latihan 2:</strong> Rancang daftar ketetanggaan yang tidak simetris untuk satu sisi tak berarah, lalu jelaskan pemeriksaan yang mendeteksinya.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas komponen terhubung dinamis saat sisi berubah, konektivitas geometris dengan toleransi numerik, atau algoritma pencarian jalur terpendek. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Traversal dapat diterapkan pada graf sisi mesh dari subbab D; hasilnya memeriksa apakah simpul-simpul tersambung, sedangkan validitas sel dan persilangan sisi tetap perlu diuji terpisah.</p>
<h4>Kesalahan umum</h4><p>Menganggap graf terhubung pasti membentuk mesh valid, mengabaikan simpul terisolasi, atau menghitung kompleksitas BFS sebagai $O(n^2)$ ketika data disimpan dengan daftar ketetanggaan.</p>
</details>

<details>
<summary><h3>F. Menaksir waktu proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menaksir biaya operasi dasar pada graf dan mesh berdasarkan ukuran masukan serta representasi data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan banyaknya simpul, sisi, dan sel dengan waktu serta ruang yang diperlukan untuk membangun dan memeriksa mesh.</p>
<h4>Poin bahasan</h4><ul><li>Parameter ukuran $n$, $m$, dan $t$.</li><li>Biaya pemindaian daftar dan traversal.</li><li>Biaya penghitungan insidensi sisi.</li><li>Perbedaan kompleksitas algoritma dan biaya aritmetika numerik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan $n=|V|$ untuk banyak simpul, $m=|E|$ untuk banyak sisi, dan $t=|F|$ untuk banyak sel segitiga. Kompleksitas menyatakan pertumbuhan jumlah operasi saat ukuran input membesar, bukan waktu nyata dalam detik. Untuk mesh segitiga yang disimpan eksplisit, membaca koordinat memerlukan $O(n)$ dan membaca daftar sel memerlukan $O(t)$; menulis tiga insidensi sisi per sel menghasilkan $3t$ catatan sebelum deduplikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi biaya dengan menghitung berapa kali tiap rekaman diproses. Traversal daftar ketetanggaan memerlukan $O(n+m)$. Menghitung frekuensi sisi dari semua segitiga memerlukan $O(t)$ catatan sisi jika pasangan indeks dapat dimasukkan dan dicari dalam tabel hash dengan biaya harapan konstan per operasi; pengurutan catatan sisi memberi batas $O(t\log t)$. Pemeriksaan semua pasangan dari $m$ sisi secara langsung memerlukan $\binom{m}{2}=m(m-1)/2$, yaitu $O(m^2)$ uji. Pada mesh segitiga planar yang terhubung dan berbatas cakram, jumlah sisi tumbuh sebanding dengan jumlah sel, tetapi rumus khusus bergantung pada batas dan konvensi penghitungan wajah.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Misalkan terdapat $n=1000$ simpul, $m=2500$ sisi, dan $t=1500$ segitiga. Satu traversal memproses skala $n+m=3500$ entri, yaitu $O(3500)$ atau secara asimtotik $O(n+m)$. Membentuk catatan sisi dari sel menghasilkan $3t=4500$ catatan. Menguji semua pasangan sisi secara langsung memerlukan $\binom{2500}{2}=2500\cdot2499/2=3\,123\,750$ uji, sehingga pemeriksaan kuadratik jauh lebih besar daripada satu pemindaian linear atas data tersebut.</li><li><strong>Latihan 1:</strong> Untuk $m=400$, hitung banyak pasangan sisi yang diuji oleh metode semua-pasangan dan nyatakan kompleksitasnya.</li><li><strong>Latihan 2:</strong> Bandingkan jumlah catatan sisi yang dihasilkan dari $t=800$ segitiga dengan jumlah langkah skala input untuk satu traversal pada $n=500$, $m=1200$.</li></ul>
<h4>Batas Cakupan</h4><p>Estimasi ini mengabaikan faktor perangkat keras, alokasi memori, presisi aritmetika, dan kasus terburuk struktur hash; untuk predikat geometris dengan koordinat eksak atau sangat besar, biaya operasi angka dapat berbeda. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Notasi kompleksitas merangkum prosedur dari subbab A sampai E; pembahasan algoritma geometri komputasi dalam de Berg et al. (2008), Mount (2007), dan O'Rourke (2011) memberi konteks lebih luas bagi analisis algoritma tersebut.</p>
<h4>Kesalahan umum</h4><p>Menyebut waktu traversal hanya berdasarkan jumlah simpul, mengabaikan pemrosesan sisi, menyamakan jumlah uji dengan waktu nyata, atau menerapkan rumus mesh planar tanpa memeriksa asumsi batas dan keterhubungannya.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Transformasi pada grafik komputer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi afin dua dimensi untuk memindahkan, memutar, dan mengubah skala titik atau objek pada bidang. Fokusnya adalah representasi matriks, konvensi urutan operasi, penerapan pada koordinat, serta pemeriksaan hasil; pembahasan dibatasi pada transformasi geometris dasar dan tidak mencakup pemodelan kamera, proyeksi perspektif, atau rasterisasi.</p>

<details>
<summary><h3>A. Matriks transformasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan notasi koordinat homogen agar transformasi afin dapat ditulis sebagai perkalian matriks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menyatakan titik sebagai vektor, membentuk matriks translasi, rotasi, dan skala, serta menghitung koordinat hasil dengan konvensi yang dinyatakan secara eksplisit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik bidang ditulis sebagai vektor kolom $p=(x,y)^T$.</li>
<li>Transformasi linear dinyatakan dengan matriks $2\times2$; translasi ditambahkan sebagai vektor.</li>
<li>Koordinat homogen menyatukan transformasi linear dan translasi dalam matriks $3\times3$.</li>
<li>Rotasi positif mengikuti orientasi berlawanan arah jarum jam pada bidang Kartesius.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk titik $p=(x,y)^T$, koordinat homogen adalah $\tilde p=(x,y,1)^T$. Matriks translasi oleh $(t_x,t_y)$ adalah $T(t_x,t_y)=\begin{bmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{bmatrix}$. Matriks skala adalah $S(s_x,s_y)=\begin{bmatrix}s_x&0&0\\0&s_y&0\\0&0&1\end{bmatrix}$. Matriks rotasi sudut $\theta$ adalah $R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{bmatrix}$. Dengan vektor kolom, hasil transformasi diperoleh dari $\tilde p'=M\tilde p$. Matriks harus dikalikan dari kiri terhadap vektor kolom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk transformasi linear $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$ dan translasi $t=(t_x,t_y)^T$, bentuk homogen gabungannya ialah $M=\begin{bmatrix}a&b&t_x\\c&d&t_y\\0&0&1\end{bmatrix}$. Prosedur: (1) tulis titik sebagai $(x,y,1)^T$; (2) pilih matriks sesuai transformasi; (3) hitung $M\tilde p$; (4) baca dua komponen pertama sebagai koordinat baru. Untuk $n$ titik dan matriks tetap, proses langsung memerlukan $O(n)$ operasi aritmetika.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Rotasikan $p=(2,1)$ sebesar $90^\circ$ berlawanan arah jarum jam, lalu geser dengan $(3,-2)$. Karena $\cos90^\circ=0$ dan $\sin90^\circ=1$, $R=\begin{bmatrix}0&-1&0\\1&0&0\\0&0&1\end{bmatrix}$ dan $T=\begin{bmatrix}1&0&3\\0&1&-2\\0&0&1\end{bmatrix}$. Hasil rotasi ialah $R(2,1,1)^T=(-1,2,1)^T$; hasil translasi berikutnya ialah $T(-1,2,1)^T=(2,0,1)^T$. Jadi titik akhir adalah $(2,0)$.</li>
<li><strong>Latihan 1:</strong> Tuliskan matriks homogen untuk skala seragam faktor $3$ dan translasi $( -2,4)$, lalu terapkan pada titik $(1,2)$.</li>
<li><strong>Latihan 2:</strong> Rotasikan titik $(0,-5)$ sebesar $180^\circ$ terhadap titik asal. Nyatakan matriks dan koordinat akhirnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Matriks yang dibahas bekerja pada bidang Kartesius dan menggunakan koordinat homogen dengan komponen terakhir $1$. Kasus proyeksi perspektif, koordinat homogen dengan pembagian oleh komponen ketiga, dan transformasi tiga dimensi tidak dibahas. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Representasi matriks menjadi dasar untuk menyusun urutan operasi pada Subbab B dan mengolah semua titik suatu objek dengan prosedur yang sama. Pendekatan koordinat dan transformasi ini sejalan dengan materi geometri komputasi umum pada de Berg et al. (2008) dan Mount (2007), tanpa mengandaikan bahwa seluruh algoritme geometri memakai representasi matriks yang sama.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memakai vektor baris tanpa mengubah aturan perkalian, menukar tanda sinus pada rotasi, atau menghilangkan komponen translasi karena bekerja hanya dengan matriks $2\times2$. Sudut dan orientasi sumbu juga harus dinyatakan sebelum perhitungan.</p>
</details>

<details>
<summary><h3>B. Urutan pengerjaan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa perkalian matriks tidak komutatif sehingga urutan transformasi menentukan hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menerjemahkan instruksi transformasi berurutan menjadi perkalian matriks yang benar dan membedakan urutan operasi pada objek.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dengan vektor kolom, transformasi yang dikerjakan lebih dahulu berada paling dekat dengan vektor.</li>
<li>Umumnya $AB\ne BA$; translasi lalu rotasi dapat berbeda dari rotasi lalu translasi.</li>
<li>Komposisi beberapa transformasi dapat dihitung sebagai satu matriks gabungan.</li>
<li>Untuk mengubah skala atau memutar objek terhadap pusat selain titik asal, gunakan translasi ke dan dari pusat tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $M_1$ dikerjakan lebih dahulu, disusul $M_2$, maka $\tilde p'=M_2(M_1\tilde p)=(M_2M_1)\tilde p$. Dengan demikian, urutan dalam kalimat dibaca dari kanan ke kiri saat menuliskan hasil kali untuk vektor kolom. Untuk rotasi terhadap pusat $c=(c_x,c_y)$, matriksnya ialah $T(c_x,c_y)R(\theta)T(-c_x,-c_y)$: titik dipindahkan agar pusat berada di asal, diputar, lalu dikembalikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk urutan “skala, lalu rotasi, lalu translasi”, matriks gabungan adalah $M=T R S$. Prosedur penyusunan: (1) tulis daftar operasi dalam urutan pelaksanaan; (2) tulis matriks masing-masing dari kiri ke kanan pada daftar; (3) susun hasil kali dengan operasi terakhir di sebelah kiri; (4) uji hasil pada satu titik yang mudah dihitung. Mengalikan tiga matriks $3\times3$ berbiaya konstan, sedangkan menerapkan matriks gabungan pada $n$ titik memerlukan $O(n)$ operasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Bandingkan titik $p=(1,0)$ setelah rotasi $90^\circ$ dan translasi $(2,0)$. Rotasi dahulu: $R p=(0,1)$, lalu translasi menghasilkan $(2,1)$. Translasi dahulu menghasilkan $(3,0)$, lalu rotasi menghasilkan $(0,3)$. Jadi urutan pertama memberi $(2,1)$, sedangkan urutan kedua memberi $(0,3)$; hasil berbeda membuktikan urutan penting.</li>
<li><strong>Latihan 1:</strong> Untuk titik $(2,1)$, hitung hasil skala seragam faktor $2$ lalu translasi $(1,-1)$, kemudian bandingkan dengan translasi dahulu lalu skala.</li>
<li><strong>Latihan 2:</strong> Susun matriks untuk memutar titik $90^\circ$ terhadap pusat $(2,1)$, lalu terapkan pada titik $(3,1)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas komposisi transformasi afin dengan koordinat homogen dan vektor kolom. Tidak dibahas interpolasi transformasi, deformasi nonlinier, atau persoalan numerik lanjutan pada matriks berukuran besar. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Konvensi urutan ini dipakai langsung pada contoh geser dan putar di Subbab C. Prinsip komposisi transformasi juga berguna dalam representasi objek grafis; pembahasan geometri komputasi dalam de Berg et al. (2008) dan Mount (2007) menyediakan konteks lebih luas tentang operasi geometris pada objek.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menuliskan $M_1M_2p$ jika instruksinya menyatakan $M_1$ dahulu lalu $M_2$. Kesalahan lain ialah menganggap operasi komutatif, atau memutar terhadap titik asal padahal pusat yang diminta berbeda.</p>
</details>

<details>
<summary><h3>C. Contoh geser dan putar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerapkan matriks pada titik dan poligon sederhana, termasuk transformasi geser yang mengubah satu koordinat bergantung pada koordinat lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menghitung koordinat hasil geser dan rotasi serta menerapkan transformasi yang sama pada semua titik sudut poligon.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Geser horizontal dengan faktor $k$ mengubah $x$ menjadi $x+ky$ tanpa mengubah $y$.</li>
<li>Rotasi terhadap asal memakai pasangan sinus dan kosinus.</li>
<li>Setiap titik sudut poligon ditransformasikan dengan matriks yang sama.</li>
<li>Transformasi afin mempertahankan garis lurus dan rasio pembagian pada satu garis, tetapi tidak selalu mempertahankan panjang atau sudut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Geser horizontal bermatriks $H_x(k)=\begin{bmatrix}1&k&0\\0&1&0\\0&0&1\end{bmatrix}$ sehingga $(x,y)$ menjadi $(x+ky,y)$. Geser vertikal bermatriks $H_y(k)=\begin{bmatrix}1&0&0\\k&1&0\\0&0&1\end{bmatrix}$ sehingga $(x,y)$ menjadi $(x,y+kx)$. Untuk rotasi terhadap asal, $(x,y)$ menjadi $(x\cos\theta-y\sin\theta,\;x\sin\theta+y\cos\theta)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk poligon dengan titik berurutan $p_1,\ldots,p_n$, hitung $\tilde p_i'=M\tilde p_i$ untuk setiap $i$, lalu hubungkan titik hasil dalam urutan semula. Jika masukan berupa daftar titik, pemrosesan langsung berbiaya $O(n)$ waktu dan $O(n)$ ruang untuk menyimpan keluaran, atau $O(1)$ ruang tambahan bila hasil ditulis kembali ke tempat semula. Periksa satu titik secara manual sebelum memproses seluruh daftar.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Segitiga memiliki titik $A=(1,1)$, $B=(3,1)$, dan $C=(2,2)$. Terapkan geser horizontal $k=2$, kemudian rotasi $90^\circ$ berlawanan arah jarum jam. Geser memberi $A'=(3,1)$, $B'=(5,1)$, $C'=(6,2)$. Rotasi memetakan $(x,y)$ menjadi $(-y,x)$, sehingga hasil akhirnya berturut-turut $A''=(-1,3)$, $B''=(-1,5)$, $C''=(-2,6)$. Ketiga hasil mengikuti urutan transformasi yang diminta.</li>
<li><strong>Latihan 1:</strong> Geser titik $(-2,3)$ secara vertikal dengan $k=-1$, lalu tuliskan koordinat hasil dan matriksnya.</li>
<li><strong>Latihan 2:</strong> Rotasikan segitiga dengan titik $(0,0)$, $(2,0)$, dan $(0,1)$ sebesar $180^\circ$. Hitung semua titik hasil dan tentukan apakah panjang sisi berubah.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh hanya memakai geser dan rotasi dua dimensi. Tidak dibahas kurva parametrik, animasi, tekstur, atau transformasi yang bergantung pada waktu. Materi kurva Bézier, seperti yang diperkenalkan Pomax (2023), berada di luar fokus bab ini.</p>
<h4>Keterkaitan</h4>
<p>Contoh poligon menghubungkan transformasi titik dengan representasi objek yang lazim pada grafik komputer. Sifat garis dan struktur geometris menjadi relevan saat objek tersebut dipakai dalam persoalan geometri komputasi, misalnya pembahasan objek dan algoritme pada de Berg et al. (2008).</p>
<h4>Kesalahan umum</h4>
<p>Pada geser horizontal, faktor $k$ dikalikan dengan $y$, bukan dengan $x$. Pada rotasi, penggunaan tanda yang terbalik menghasilkan rotasi searah jarum jam. Pastikan pula semua titik sudut, termasuk titik yang kebetulan berada pada sumbu, diproses.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan pemeriksaan aljabar dan geometris untuk menemukan kesalahan hitung atau kesalahan urutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menguji hasil transformasi dengan substitusi balik, sifat yang harus dipertahankan, dan pemeriksaan titik uji sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Translasi tidak mengubah jarak antartitik.</li>
<li>Rotasi terhadap asal mempertahankan jarak dari asal serta panjang dan sudut.</li>
<li>Geser umumnya mengubah panjang dan sudut, tetapi mempertahankan garis lurus.</li>
<li>Matriks transformasi dapat diperiksa dengan determinan dan matriks invers jika transformasi dapat dibalik.</li>
<li>Pembulatan angka trigonometri dapat menimbulkan selisih kecil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak Euclid antara $p=(x_1,y_1)$ dan $q=(x_2,y_2)$ adalah $d(p,q)=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. Untuk matriks linear $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$, determinan adalah $\det(A)=ad-bc$. Jika $\det(A)\ne0$, bagian linear dapat dibalik. Translasi dan rotasi memiliki invers; skala dengan faktor nol pada salah satu sumbu tidak memiliki invers.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemeriksaan dilakukan dengan cara berikut: (1) hitung hasil menggunakan rumus atau matriks; (2) substitusikan koordinat hasil ke rumus invers bila tersedia; (3) bandingkan jarak atau sifat yang seharusnya tetap; (4) periksa batas objek atau titik uji yang mudah. Untuk translasi, cek $p'-q'=p-q$. Untuk rotasi, cek $x'^2+y'^2=x^2+y^2$. Dalam komputasi floating-point, perbandingan dilakukan dengan toleransi, misalnya memeriksa $|a-b|<\varepsilon$ untuk nilai kecil $\varepsilon$ yang ditetapkan sesuai skala data.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Rotasikan $p=(3,4)$ sebesar $90^\circ$ berlawanan arah jarum jam. Hasil rumusnya $p'=(-4,3)$. Jarak dari asal sebelum rotasi adalah $\sqrt{3^2+4^2}=5$ dan sesudahnya $\sqrt{(-4)^2+3^2}=5$. Rotasi balik $90^\circ$ memetakan $(-4,3)$ menjadi $(3,4)$, sehingga hasil lolos dua pemeriksaan.</li>
<li><strong>Latihan 1:</strong> Sebuah translasi memetakan $A=(1,2)$ dan $B=(4,6)$ masing-masing menjadi $(3,1)$ dan $(6,5)$. Verifikasi bahwa jarak pasangan titik tetap sama.</li>
<li><strong>Latihan 2:</strong> Titik $(2,3)$ diklaim berubah menjadi $(8,3)$ oleh geser horizontal $k=2$. Gunakan rumus geser untuk menentukan apakah klaim benar dan, jika salah, tuliskan hasil yang benar.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan dibatasi pada transformasi bidang yang rumusnya telah diperkenalkan. Analisis kestabilan numerik mendalam, evaluasi galat pengukuran, dan penanganan degenerasi pada sistem geometri tidak menjadi tujuan subbab ini. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan hasil melengkapi prosedur pada Subbab A sampai C dan menjadi kriteria penilaian algoritme pada Subbab E. Invarian geometris merupakan alat umum dalam penalaran komputasional, meskipun invarian yang tepat bergantung pada operasi yang sedang dilakukan.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengharapkan jarak tetap setelah geser atau skala umum, dan jangan menganggap perubahan panjang sebagai bukti kesalahan. Sebaliknya, jika rotasi mengubah jarak dari asal secara nyata, periksa kembali tanda, sudut, dan urutan perkalian.</p>
</details>

<details>
<summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih penyusunan algoritme yang menerima daftar titik, menerapkan transformasi, dan melaporkan hasil beserta pemeriksaan sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Peserta didik dapat menuliskan langkah algoritme yang terurut, menyebutkan masukan dan keluaran, serta memperkirakan waktu dan ruang yang diperlukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nyatakan masukan secara eksplisit, termasuk titik, sudut, faktor, dan urutan operasi.</li>
<li>Gunakan aturan koordinat yang konsisten dengan matriks.</li>
<li>Proses setiap titik satu kali dan simpan atau keluarkan hasilnya.</li>
<li>Tambahkan kondisi pemeriksaan yang dapat diuji dari koordinat masukan dan keluaran.</li>
<li>Bedakan kompleksitas waktu dari kebutuhan ruang penyimpanan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar titik ditulis $P=[(x_1,y_1),\ldots,(x_n,y_n)]$. Algoritme transformasi menerima $P$ dan parameter transformasi, kemudian menghasilkan daftar $P'$ dengan jumlah titik yang sama. Sebuah langkah algoritme harus menentukan operasi, urutan, dan bentuk keluaran, bukan hanya menyebut tujuan seperti “putar objek”.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh pseudocode untuk rotasi lalu translasi dengan vektor kolom: <code>masukan P, theta, tx, ty; hitung c = cos(theta), s = sin(theta); untuk setiap (x,y) dalam P: xr = c*x - s*y; yr = s*x + c*y; keluarkan (xr+tx, yr+ty)</code>. Untuk $n$ titik, setiap iterasi memakai sejumlah operasi tetap, sehingga waktu $O(n)$. Jika keluaran disimpan sebagai daftar baru, ruang tambahan $O(n)$; jika setiap titik diperbarui langsung, ruang tambahan dapat $O(1)$ di luar penyimpanan masukan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Algoritme menerima $P=[(1,0),(0,2)]$, sudut $90^\circ$, dan translasi $(1,-1)$. Dengan $c=0$ dan $s=1$, titik pertama berotasi menjadi $(0,1)$ lalu ditranslasikan menjadi $(1,0)$. Titik kedua menjadi $(-2,0)$ lalu $( -1,-1)$. Keluaran adalah $P'=[(1,0),(-1,-1)]$. Jumlah iterasi tepat dua, maka waktunya $O(n)$ untuk daftar umum.</li>
<li><strong>Latihan 1:</strong> Tuliskan langkah algoritme untuk menggeser setiap titik dalam daftar secara horizontal dengan faktor $k$, lalu memeriksa bahwa koordinat $y$ tidak berubah.</li>
<li><strong>Latihan 2:</strong> Rancang algoritme untuk melakukan skala faktor $2$, kemudian rotasi $180^\circ$ terhadap asal. Uji dengan masukan $(1,-3)$ dan nyatakan kompleksitas untuk $n$ titik.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Algoritme yang diminta bersifat deterministik dan mengolah daftar titik berhingga. Tidak dibahas optimasi perangkat keras, paralelisasi, pengolahan citra, atau format penyimpanan grafis tertentu. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan matriks, komposisi, contoh penerapan, dan pemeriksaan hasil menjadi prosedur yang dapat dijalankan. Keterampilan menyatakan masukan, operasi, dan keluaran juga mendukung pembacaan algoritme geometri komputasi dalam de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Algoritme tidak lengkap jika parameter atau satuan sudut tidak disebutkan. Kesalahan lain ialah menerapkan translasi sebelum rotasi padahal urutannya berbeda, memperbarui koordinat $x$ lalu memakai nilai baru secara tak sengaja untuk menghitung $y$, atau mengklaim kompleksitas tanpa menghitung jumlah titik yang diproses.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Tampilan tiga dimensi dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas representasi titik 3D dan cara memetakan titik tersebut ke gambar 2D, termasuk pengaruh kedalaman dan pemeriksaan hasil proyeksi. Cakupan dibatasi pada geometri dasar: bab ini tidak membahas model pencahayaan, material, atau algoritma rendering lengkap.</p>

<details>
<summary><h3>A. Titik tiga koordinat</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan koordinat dan transformasi yang diperlukan sebelum titik diproyeksikan ke layar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca, membentuk, dan mentransformasikan titik dalam ruang tiga dimensi secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Titik $P=(x,y,z)$ dalam sistem koordinat 3D.</li><li>Perbedaan koordinat dunia dan koordinat kamera.</li><li>Translasi dan rotasi sebagai transformasi sebelum proyeksi.</li><li>Urutan operasi dan konvensi sumbu harus dinyatakan secara eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik ruang ditulis $P=(x,y,z)$. Koordinat kamera ditulis $P_c=(x_c,y_c,z_c)$. Dalam bab ini, kamera menghadap arah $+z$, sumbu $x$ menunjuk ke kanan, dan sumbu $y$ menunjuk ke atas. Posisi kamera dalam koordinat dunia adalah $C$. Jika sumbu kamera sejajar sumbu dunia, koordinat kamera diperoleh dengan translasi $P_c=P-C$. Untuk kamera yang diputar, koordinat kamera juga melibatkan rotasi, sehingga secara umum $P_c=R(P-C)$, dengan $R$ matriks rotasi yang mengubah vektor dunia ke basis kamera.</p>
<h4>Rumus &amp; prosedur</h4><p>Translasi oleh vektor $t=(t_x,t_y,t_z)$ menghasilkan $P'=P+t$. Rotasi 3D dapat ditulis sebagai perkalian matriks, misalnya rotasi terhadap sumbu $z$: $R_z(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta&0\\ \sin\theta&\cos\theta&0\\0&0&1\end{bmatrix}$. Untuk titik, prosedurnya ialah: tentukan koordinat dunia, kurangi posisi kamera, ubah orientasi ke basis kamera, lalu gunakan aturan proyeksi. Bila memakai koordinat homogen, titik ditulis $(x,y,z,1)^T$ dan transformasi afin ditulis sebagai matriks $4\times4$; koordinat homogen memudahkan penggabungan translasi dan rotasi.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Titik dunia $P=(4,3,8)$ diamati oleh kamera $C=(1,1,2)$ yang sejajar sumbu dunia. Maka $P_c=P-C=(4-1,3-1,8-2)=(3,2,6)$. Titik berada 6 satuan di depan kamera karena $z_c=6&gt;0$.</li><li><strong>Latihan 1:</strong> Kamera sejajar sumbu dunia berada di $C=(-2,1,3)$. Hitung koordinat kamera untuk $P=(1,5,9)$.</li><li><strong>Latihan 2:</strong> Putar titik $(1,0,2)$ sebesar $90^\circ$ terhadap sumbu $z$ menggunakan konvensi rotasi positif berlawanan arah jarum jam. Tuliskan hasilnya.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas estimasi pose kamera dari foto, deformasi objek, ataupun transformasi perspektif sebagai transformasi ruang. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Koordinat kamera dari subbab ini menjadi masukan proyeksi pada Subbab B. Transformasi dan representasi koordinat merupakan perangkat umum geometri komputasi; pembahasan algoritma geometri yang lebih luas tersedia dalam de Berg et al. (2008) dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4><p>Mencampur koordinat dunia dengan koordinat kamera, menerapkan translasi kamera dengan tanda yang keliru, atau mengganti konvensi arah sumbu tanpa mengubah rumus proyeksi.</p>
</details>

<details>
<summary><h3>B. Proyeksi ke layar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan dua pemetaan titik kamera ke bidang gambar, yaitu proyeksi ortografis dan perspektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung koordinat gambar dari titik kamera dan memahami perbedaan pengaruh kedalaman pada kedua jenis proyeksi.</p>
<h4>Poin bahasan</h4><ul><li>Bidang gambar menggunakan koordinat $(u,v)$.</li><li>Proyeksi ortografis mengabaikan perubahan skala akibat jarak.</li><li>Proyeksi perspektif membagi koordinat mendatar dan tegak dengan kedalaman.</li><li>Koordinat layar piksel dapat memiliki titik asal dan arah sumbu yang berbeda dari bidang gambar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik kamera adalah $(x_c,y_c,z_c)$ dengan $z_c&gt;0$. Koordinat bidang gambar adalah $(u,v)$. Untuk proyeksi perspektif, $f&gt;0$ adalah panjang fokus dalam satuan bidang gambar. Untuk proyeksi ortografis, $s&gt;0$ adalah faktor skala. Koordinat piksel $(i,j)$ dapat diperoleh dari koordinat gambar dengan skala dan titik pusat $(c_x,c_y)$; konvensi umum ialah $i=c_x+\alpha u$ dan $j=c_y-\beta v$, dengan $\alpha,\beta&gt;0$, karena koordinat piksel biasanya bertambah ke bawah.</p>
<h4>Rumus &amp; prosedur</h4><p>Proyeksi ortografis sederhana ialah $u=sx_c$, $v=sy_c$. Proyeksi perspektif dengan kamera menghadap $+z$ ialah $u=f x_c/z_c$, $v=f y_c/z_c$, untuk $z_c&gt;0$. Secara prosedural, ubah titik ke koordinat kamera, periksa apakah titik berada di depan kamera, hitung $(u,v)$ dengan model proyeksi, lalu ubah ke koordinat piksel jika diperlukan. Pada perspektif, nilai $z_c=0$ membuat pembagian tidak terdefinisi; titik dekat bidang kamera juga dapat menghasilkan nilai gambar yang sangat besar.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Diberikan titik kamera $(3,2,6)$ dan $f=2$. Proyeksi perspektifnya ialah $u=2(3)/6=1$ dan $v=2(2)/6=2/3$. Untuk proyeksi ortografis dengan $s=1$, hasilnya $(u,v)=(3,2)$. Jadi kedua model memberi hasil berbeda walaupun titik 3D sama.</li><li><strong>Latihan 1:</strong> Proyeksikan $(4,-2,8)$ dengan perspektif dan $f=4$. Hitung $(u,v)$.</li><li><strong>Latihan 2:</strong> Proyeksikan titik $(2,3,5)$ secara ortografis dengan $s=0.5$, lalu ubah ke piksel dengan $(c_x,c_y)=(100,80)$ dan $\alpha=\beta=10$.</li></ul>
<h4>Batas Cakupan</h4><p>Rumus perspektif di sini menggunakan model kamera lubang jarum ideal, tanpa distorsi lensa, pemotongan bidang pandang, atau kalibrasi kamera. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Proyeksi mengubah keluaran koordinat 3D dari Subbab A menjadi data gambar, sedangkan Subbab C menjelaskan informasi kedalaman yang hilang atau tetap tersedia. Materi kurva pada Pomax (2023) dapat dipakai untuk bentuk objek, tetapi bukan dasar rumus proyeksi kamera dalam subbab ini.</p>
<h4>Kesalahan umum</h4><p>Membagi dengan $x_c$ atau $y_c$, bukan $z_c$, memakai titik di belakang kamera tanpa penanganan, atau lupa bahwa sumbu vertikal piksel sering berarah ke bawah.</p>
</details>

<details>
<summary><h3>C. Kedalaman tampak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan kedalaman geometris dari ukuran dan urutan yang tampak pada gambar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana kedalaman memengaruhi proyeksi perspektif dan mengapa gambar 2D saja tidak selalu menentukan posisi 3D secara unik.</p>
<h4>Poin bahasan</h4><ul><li>Kedalaman kamera adalah koordinat $z_c$ dalam konvensi bab ini.</li><li>Objek yang sama tampak lebih kecil saat jaraknya bertambah pada proyeksi perspektif.</li><li>Proyeksi 2D menghilangkan informasi kedalaman.</li><li>Urutan kedalaman dapat membantu menentukan permukaan mana yang menutupi permukaan lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kedalaman $z_c$ adalah jarak sepanjang sumbu pandang kamera dalam model yang digunakan, bukan selalu jarak Euclidean dari kamera. Jarak Euclidean titik dari pusat kamera adalah $\|P-C\|$. Keduanya sama hanya pada titik yang berada tepat pada sumbu pandang. Faktor skala perspektif suatu titik berbanding terbalik dengan $z_c$, yaitu $f/z_c$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua titik dengan koordinat kamera $(x_1,y_1,z_1)$ dan $(x_2,y_2,z_2)$, perbandingan koordinat mendatarnya setelah proyeksi adalah $u_1/u_2=(x_1/z_1)/(x_2/z_2)$ jika penyebut tidak nol. Jika titik-titik mewakili ukuran objek yang sama dan orientasinya sebanding, objek pada kedalaman dua kali lipat memiliki ukuran proyeksi setengahnya. Untuk menentukan titik mana yang lebih dekat pada satu arah pandang, bandingkan nilai $z_c$: nilai lebih kecil berarti lebih dekat, selama kedua titik berada di depan kamera. Pemetaan perspektif tidak mempertahankan kedalaman; banyak titik pada satu sinar kamera menghasilkan koordinat gambar yang sama.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dua titik berada pada sumbu $x$ dengan koordinat kamera $(2,0,4)$ dan $(2,0,8)$, serta $f=4$. Hasil proyeksinya berturut-turut $u_1=4(2)/4=2$ dan $u_2=4(2)/8=1$, sedangkan $v_1=v_2=0$. Titik kedua dua kali lebih jauh dalam kedalaman dan proyeksi mendatarnya setengah.</li><li><strong>Latihan 1:</strong> Sebuah titik memiliki koordinat kamera $(3,1,6)$. Hitung faktor perspektif $f/z_c$ untuk $f=3$.</li><li><strong>Latihan 2:</strong> Tuliskan dua titik berbeda yang memproyeksikan ke $(u,v)=(1,2)$ untuk $f=2$, dengan kedalaman positif.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mencakup persepsi visual, petunjuk kedalaman berbasis pencahayaan, stereoskopi, atau rekonstruksi bentuk dari satu gambar. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Kedalaman menentukan skala perspektif pada Subbab B dan menjadi dasar pemeriksaan wajah kubus pada Subbab D. Perhitungan orientasi dan hubungan geometris yang lebih umum dibahas dalam teks geometri komputasi seperti de Berg et al. (2008) dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4><p>Menganggap posisi kiri atau kanan pada gambar menentukan kedalaman, menyamakan kedalaman kamera dengan jarak Euclidean, atau menyimpulkan koordinat 3D tunggal dari satu titik gambar.</p>
</details>

<details>
<summary><h3>D. Contoh kubus</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggunakan delapan titik kubus untuk memperlihatkan proyeksi ortografis dan pemeriksaan koordinat hasilnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membentuk titik sudut kubus, memproyeksikannya secara konsisten, dan memeriksa hasil numeriknya.</p>
<h4>Poin bahasan</h4><ul><li>Kubus ditentukan oleh rentang koordinat pada tiga sumbu.</li><li>Delapan sudut diperoleh dari semua kombinasi nilai minimum dan maksimum.</li><li>Proyeksi tiap sudut dilakukan dengan rumus yang sama.</li><li>Hubungan sisi pada model 3D harus tetap dipakai saat menggambar garis pada hasil 2D.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ambil kubus $0\leq x,y,z\leq 2$. Sudutnya adalah $(x,y,z)$ dengan masing-masing koordinat bernilai $0$ atau $2$. Kamera menggunakan proyeksi ortografis miring sederhana $u=x+0.5z$, $v=y+0.25z$. Ini merupakan pemetaan linear ke bidang gambar, bukan proyeksi perspektif kamera lubang jarum.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap sudut, hitung $u=x+0.5z$ dan $v=y+0.25z$. Hasilnya: $(0,0,0)\mapsto(0,0)$, $(2,0,0)\mapsto(2,0)$, $(0,2,0)\mapsto(0,2)$, $(2,2,0)\mapsto(2,2)$, $(0,0,2)\mapsto(1,0.5)$, $(2,0,2)\mapsto(3,0.5)$, $(0,2,2)\mapsto(1,2.5)$, dan $(2,2,2)\mapsto(3,2.5)$. Sisi kubus menghubungkan pasangan sudut yang berbeda tepat pada satu koordinat. Karena proyeksi menumpuk informasi, sudut 2D yang sama atau garis yang berimpit tidak otomatis berarti sudut 3D yang sama.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk sudut $(2,0,2)$, diperoleh $u=2+0.5(2)=3$ dan $v=0+0.25(2)=0.5$. Untuk sudut $(2,2,2)$, diperoleh $(u,v)=(3,2.5)$. Selisih proyeksi keduanya adalah $(0,2)$, sesuai sisi kubus yang mengubah $y$ sebesar 2 sementara $x,z$ tetap. Seluruh delapan hasil yang tercantum di atas memenuhi rumus.</li><li><strong>Latihan 1:</strong> Gunakan rumus yang sama untuk memproyeksikan sudut $(0,2,2)$ dan $(2,0,0)$.</li><li><strong>Latihan 2:</strong> Daftarkan pasangan sudut kubus yang membentuk sisi sejajar sumbu $z$, lalu hitung vektor proyeksi tiap sisi tersebut.</li></ul>
<h4>Batas Cakupan</h4><p>Contoh ini tidak menentukan sisi yang terlihat melalui pengujian kedalaman dan tidak menggambar permukaan terisi atau bayangan. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Contoh menggabungkan titik 3D dari Subbab A, pemetaan bidang gambar dari Subbab B, dan interpretasi kedalaman dari Subbab C. Struktur kubus juga menyediakan data uji yang mudah diperiksa pada Subbab E.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan satu kombinasi sudut, menghubungkan sudut yang bukan tetangga kubus, atau menyebut pemetaan miring ini sebagai perspektif tanpa faktor pembagian kedalaman.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi prosedur pemeriksaan numerik dan visual agar kesalahan proyeksi dapat ditemukan tanpa mengandalkan tampilan saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvalidasi koordinat hasil proyeksi, konsistensi konektivitas, dan pemetaan ke piksel pada gambar sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Uji hasil rumus dengan titik yang mudah dihitung.</li><li>Periksa tanda, skala, titik pusat, dan arah sumbu piksel.</li><li>Gambar titik serta sisi dari daftar konektivitas, bukan dari tebakan visual.</li><li>Pemeriksaan gambar mendeteksi kesalahan, tetapi tidak membuktikan bahwa model 3D benar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk citra berukuran lebar $W$ dan tinggi $H$, indeks piksel biasanya memenuhi $0\leq i&lt;W$ dan $0\leq j&lt;H$. Titik pusat gambar dapat dipilih $(c_x,c_y)$, umumnya dekat $(W/2,H/2)$. Transformasi ke piksel mengikuti konvensi yang dinyatakan, misalnya $i=c_x+\alpha u$ dan $j=c_y-\beta v$. Titik di luar rentang gambar perlu ditandai sebagai di luar bidang gambar atau dipotong dengan aturan yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: hitung proyeksi secara numerik untuk beberapa titik uji; bandingkan pasangan yang memiliki koordinat sama atau berbeda terkontrol; ubah hasil ke piksel; gambar titik dan segmen sesuai konektivitas; periksa apakah titik berada dalam batas citra dan apakah sumbu vertikal memiliki arah yang dimaksud. Untuk $n$ titik dan $m$ sisi, pemetaan semua titik dan penelusuran semua sisi memerlukan $O(n+m)$ operasi, tidak termasuk biaya rasterisasi yang bergantung pada panjang segmen dan ukuran gambar. Pembulatan ke piksel dilakukan pada tahap akhir, bukan sebelum proyeksi.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Gunakan sudut kubus $(2,0,2)$ dari Subbab D, yang diproyeksikan menjadi $(u,v)=(3,0.5)$. Untuk citra $200\times120$, ambil $(c_x,c_y)=(100,60)$ dan $\alpha=\beta=10$. Maka $i=100+10(3)=130$ dan $j=60-10(0.5)=55$. Indeks tersebut memenuhi $0\leq130&lt;200$ dan $0\leq55&lt;120$, sehingga titik berada di dalam citra.</li><li><strong>Latihan 1:</strong> Dengan aturan piksel yang sama, ubah proyeksi $(u,v)=(1,2.5)$ ke piksel dan periksa batas citra $200\times120$.</li><li><strong>Latihan 2:</strong> Susun pemeriksaan visual untuk kubus pada Subbab D: sebutkan titik sudut yang diuji, sisi yang digambar, serta dua kesalahan tanda atau konektivitas yang hendak dideteksi.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menentukan metode rasterisasi, antialiasing, pengurutan permukaan, atau algoritma penghilangan permukaan tersembunyi. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menggunakan rumus proyeksi pada Subbab B dan data kubus pada Subbab D. Untuk objek dengan kurva batas, representasi kurva seperti Bézier dapat menjadi masukan geometri, tetapi pemeriksaan proyeksi tetap memerlukan transformasi koordinat yang dinyatakan jelas (Pomax, 2023).</p>
<h4>Kesalahan umum</h4><p>Menganggap gambar yang tampak masuk akal sebagai bukti kebenaran, membalik sumbu vertikal tanpa mencatatnya, membulatkan terlalu dini, atau mengabaikan titik di luar bidang gambar.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Kurva Bezier sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi, evaluasi, pemeriksaan bentuk, dan biaya komputasi kurva Bézier polinomial pada parameter $t\in[0,1]$. Fokusnya adalah kurva Bézier biasa, bukan spline, permukaan, atau algoritma penyesuaian kurva dari data.</p>

<details>
<summary><h3>A. Titik kendali</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan cara titik kendali menentukan derajat, ujung, dan kecenderungan bentuk kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami representasi kurva Bézier sebagai kombinasi berbobot titik kendali serta membedakan titik ujung dari titik kendali di bagian dalam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kurva Bézier berderajat $n$ ditentukan oleh $n+1$ titik kendali $P_0,\ldots,P_n$.</li>
<li>$P_0$ dan $P_n$ adalah titik awal dan akhir kurva; titik lainnya memengaruhi lintasan tetapi umumnya tidak terletak pada kurva.</li>
<li>Kurva berada di dalam selubung konveks titik kendalinya.</li>
<li>Vektor garis singgung di ujung searah dengan $P_1-P_0$ dan $P_n-P_{n-1}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kendali dinyatakan sebagai vektor $P_i\in\mathbb{R}^d$, biasanya $d=2$ atau $3$. Derajat kurva adalah $n$, bukan jumlah titik kendali. Kurva Bézier dalam bentuk Bernstein ditulis $B(t)=\sum_{i=0}^{n} b_{i,n}(t)P_i$, dengan $b_{i,n}(t)=\binom{n}{i}(1-t)^{n-i}t^i$ dan $0\le t\le1$. Bobot Bernstein tidak negatif dan jumlahnya satu, sehingga setiap $B(t)$ merupakan kombinasi konveks titik kendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan data kurva, tetapkan urutan titik $P_0,\ldots,P_n$ dan parameter $t\in[0,1]$. Substitusi $t=0$ menghasilkan $B(0)=P_0$, sedangkan $t=1$ menghasilkan $B(1)=P_n$. Turunannya adalah $B'(t)=n\sum_{i=0}^{n-1}b_{i,n-1}(t)(P_{i+1}-P_i)$; khususnya $B'(0)=n(P_1-P_0)$ dan $B'(1)=n(P_n-P_{n-1})$. Faktor $n$ mengubah besar kecepatan terhadap parameter, bukan arah garis singgung.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $P_0=(0,0)$, $P_1=(2,3)$, dan $P_2=(4,0)$. Derajatnya $2$. Pada $t=\frac12$, bobotnya $\frac14,\frac12,\frac14$, maka $B(\frac12)=\frac14(0,0)+\frac12(2,3)+\frac14(4,0)=(2,\frac32)$. Titik ini berada di dalam segitiga yang dibentuk titik kendali, konsisten dengan sifat selubung konveks.</li>
<li><strong>Latihan 1:</strong> Untuk $P_0=(1,1)$, $P_1=(3,5)$, $P_2=(6,2)$, tentukan titik awal, titik akhir, dan dua arah garis singgung ujung.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa bobot Bernstein yang tidak negatif dan berjumlah satu membatasi kurva pada selubung konveks titik kendali.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pencarian titik kendali yang paling sesuai dengan data, kurva rasional, atau sifat geometris tingkat lanjut seperti titik belok. (Rujukan utama: Pomax (2023); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4>
<p>Notasi titik kendali menjadi masukan untuk rumus evaluasi pada Subbab B. Sifat selubung konveks juga dipakai sebagai pemeriksaan bentuk pada Subbab D. Paparan ini mengikuti dasar kurva Bézier pada de Berg et al. (2008), Mount (2007), O'Rourke (2011), dan Pomax (2023).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan derajat dengan jumlah titik kendali: $n+1$ titik menghasilkan derajat $n$. Jangan pula menganggap semua titik kendali berada pada kurva; yang selalu dilalui adalah titik pertama dan terakhir.</p>
</details>

<details>
<summary><h3>B. Rumus interpolasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerangkan evaluasi kurva dengan rumus Bernstein dan algoritma de Casteljau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung $B(t)$ secara langsung untuk parameter tertentu dan memahami prosedur berulang yang stabil secara numerik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus Bernstein menyatakan posisi sebagai jumlah berbobot titik kendali.</li>
<li>Algoritma de Casteljau berulang kali menginterpolasi pasangan titik.</li>
<li>Kedua cara menghasilkan titik kurva yang sama dalam aritmetika eksak.</li>
<li>Untuk satu evaluasi, de Casteljau memerlukan $O(n^2)$ operasi skalar pada kurva berderajat $n$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Interpolasi linear antara $A$ dan $C$ pada parameter $t$ didefinisikan sebagai $L(A,C,t)=(1-t)A+tC$. Untuk $t\in[0,1]$, titik hasil berada pada ruas $AC$. Evaluasi Bézier menerapkan bentuk interpolasi ini secara bertingkat pada titik kendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam bentuk Bernstein, $B(t)=\sum_{i=0}^{n}\binom{n}{i}(1-t)^{n-i}t^iP_i$. Untuk de Casteljau, tetapkan $P_i^{(0)}=P_i$, lalu hitung $P_i^{(r)}=(1-t)P_i^{(r-1)}+tP_{i+1}^{(r-1)}$ untuk $r=1,\ldots,n$ dan $i=0,\ldots,n-r$. Hasil akhirnya $B(t)=P_0^{(n)}$. Tabel segitiga ini menggunakan $n(n+1)/2$ interpolasi vektor. Pada koordinat berdimensi tetap, biayanya $O(n^2)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Gunakan $P_0=(0,0)$, $P_1=(2,2)$, $P_2=(4,0)$ dan $t=\frac12$. Tahap pertama memberi $P_0^{(1)}=(1,1)$ dan $P_1^{(1)}=(3,1)$. Tahap kedua memberi $P_0^{(2)}=(2,1)$. Jadi $B(\frac12)=(2,1)$. Pemeriksaan Bernstein: bobotnya $\frac14,\frac12,\frac14$, sehingga hasilnya juga $(0,0)/4+(2,2)/2+(4,0)/4=(2,1)$.</li>
<li><strong>Latihan 1:</strong> Evaluasi kurva dengan $P_0=(1,0)$, $P_1=(2,3)$, $P_2=(5,1)$ pada $t=\frac14$ menggunakan de Casteljau.</li>
<li><strong>Latihan 2:</strong> Hitung jumlah interpolasi vektor de Casteljau untuk derajat $n=4$, lalu nyatakan jumlahnya sebagai fungsi $n$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Rumus dibatasi pada evaluasi kurva polinomial berparameter. Tidak dibahas pembuktian kestabilan numerik formal, evaluasi turunan berorde tinggi, maupun representasi rasional. (Rujukan utama: Pomax (2023); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4>
<p>Algoritma de Casteljau juga dapat membagi kurva menjadi dua bagian pada parameter tertentu. Sifat pembagian ini berguna untuk pengujian bentuk dan perenderan, walaupun implementasi pembagian rekursif tidak menjadi pokok bab ini.</p>
<h4>Kesalahan umum</h4>
<p>Parameter harus digunakan konsisten pada setiap tingkat interpolasi. Jika memakai rumus Bernstein, indeks koefisien binomial dan pangkat $t$ serta $1-t$ harus sesuai; jika memakai de Casteljau, jangan melewatkan tahap akhir yang menghasilkan satu titik.</p>
</details>

<details>
<summary><h3>C. Contoh kurva dua titik kendali</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung kurva dengan tepat dua titik kendali dan membedakannya dari kurva kuadratik yang memiliki tiga titik kendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan interpretasi jumlah titik kendali tidak menimbulkan kekeliruan derajat, serta menghitung contoh konkret kurva linear Bézier.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua titik kendali berarti $n=1$, sehingga kurva merupakan ruas garis berparameter.</li>
<li>Rumusnya adalah interpolasi linear antara titik awal dan titik akhir.</li>
<li>Kurva kuadratik memerlukan tiga titik kendali, bukan dua.</li>
<li>Parameter $t$ mengatur posisi sepanjang ruas garis, dengan laju konstan terhadap $t$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua titik kendali $P_0,P_1\in\mathbb{R}^d$, kurva Bézier derajat satu adalah $B(t)=(1-t)P_0+tP_1$, dengan $t\in[0,1]$. Perubahan parameter sebesar $\Delta t$ menggeser posisi sebesar $\Delta t(P_1-P_0)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung komponen koordinat secara terpisah: jika $P_0=(x_0,y_0)$ dan $P_1=(x_1,y_1)$, maka $B(t)=((1-t)x_0+tx_1,(1-t)y_0+ty_1)$. Untuk memeriksa hasil, pastikan $B(0)=P_0$, $B(1)=P_1$, dan setiap koordinat berubah linear terhadap $t$. Panjang ruas adalah $\sqrt{(x_1-x_0)^2+(y_1-y_0)^2}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil dua titik kendali $P_0=(1,2)$ dan $P_1=(7,5)$. Kurvanya $B(t)=(1+6t,2+3t)$. Pada $t=\frac13$, $B(\frac13)=(3,3)$. Pada $t=\frac12$, $B(\frac12)=(4,\frac72)$. Substitusi $t=0$ dan $t=1$ masing-masing menghasilkan $(1,2)$ dan $(7,5)$. Panjangnya $\sqrt{6^2+3^2}=3\sqrt5$.</li>
<li><strong>Latihan 1:</strong> Untuk $P_0=(-2,1)$ dan $P_1=(4,7)$, tuliskan $B(t)$ dan hitung $B(\frac14)$.</li>
<li><strong>Latihan 2:</strong> Berapa titik kendali yang diperlukan untuk kurva Bézier kuadratik? Tuliskan rumus dan identifikasi titik awal serta akhirnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh dua titik ini memang tidak menghasilkan lengkungan. Untuk lintasan melengkung diperlukan setidaknya tiga titik kendali pada kurva Bézier polinomial, misalnya kurva kuadratik. (Rujukan utama: Pomax (2023); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menerapkan interpolasi pada Subbab B dan menyediakan kasus dasar untuk memeriksa ujung serta arah gerak pada Subbab D. Istilah “dua titik kendali” di sini secara eksplisit berarti dua titik total, termasuk kedua ujung.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut kurva dengan dua titik kendali sebagai kurva kuadratik. Jangan pula mengira titik tengah parameter selalu merupakan titik tengah geometris pada kurva berderajat lebih tinggi; untuk ruas garis berderajat satu, keduanya memang bertepatan.</p>
</details>

<details>
<summary><h3>D. Memeriksa bentuk</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan uji matematis sederhana untuk memeriksa ujung, arah, keterbatasan ruang, dan kecenderungan bentuk kurva.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi kesalahan hitung atau interpretasi dengan memeriksa sifat yang harus dipenuhi kurva sebelum hasilnya digunakan atau digambar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji ujung: $B(0)=P_0$ dan $B(1)=P_n$.</li>
<li>Uji selubung konveks: kurva harus berada dalam selubung konveks titik kendali.</li>
<li>Uji garis singgung ujung menggunakan vektor kendali yang berdekatan.</li>
<li>Uji parameter dan koordinat pada beberapa nilai sampel tidak menggantikan pembuktian sifat global.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Selubung konveks suatu kumpulan titik adalah himpunan semua kombinasi konveksnya, yaitu titik berbentuk $\sum_i\lambda_iP_i$ dengan $\lambda_i\ge0$ dan $\sum_i\lambda_i=1$. Bobot Bernstein memenuhi syarat tersebut untuk setiap $t\in[0,1]$, sehingga kurva berada di dalam selubung itu. Pemeriksaan sampel berarti mengevaluasi sejumlah nilai $t$, bukan seluruh kontinuum parameter.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kurva dengan titik kendali berurutan, lakukan: (1) evaluasi ujung dan cocokkan dengan $P_0,P_n$; (2) hitung arah awal $P_1-P_0$ dan arah akhir $P_n-P_{n-1}$; (3) pastikan titik sampel berada di dalam selubung konveks; (4) jika melakukan plot, gunakan sampel $t_j=j/m$ untuk $j=0,\ldots,m$. Untuk menguji nilai sampel, evaluasikan dengan de Casteljau. Sampel yang tampak wajar tidak membuktikan bahwa seluruh kurva bebas dari perilaku yang tidak diinginkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Gunakan kurva kuadratik $P_0=(0,0)$, $P_1=(2,3)$, $P_2=(4,0)$. Uji ujung memberi $B(0)=(0,0)$ dan $B(1)=(4,0)$. Turunannya $B'(0)=2(2,3)=(4,6)$ dan $B'(1)=2((4,0)-(2,3))=(4,-6)$. Untuk memeriksa tinggi, ordinatnya $y(t)=6t(1-t)$, yang mencapai maksimum saat $t=\frac12$, dengan $y(\frac12)=\frac32$. Nilainya tidak melebihi ordinat titik kendali tertinggi, yaitu $3$, sebagaimana diharapkan dari selubung konveks.</li>
<li><strong>Latihan 1:</strong> Untuk titik kendali $(0,0)$, $(1,2)$, $(3,0)$, hitung kedua garis singgung ujung dan $B(\frac12)$.</li>
<li><strong>Latihan 2:</strong> Jelaskan mengapa pengujian hanya pada $t=0,\frac12,1$ tidak cukup untuk membuktikan suatu kurva selalu berada di suatu daerah.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Uji ini tidak membuktikan kelancaran sambungan antara beberapa segmen, tidak mendeteksi seluruh kemungkinan masalah parametrik, dan tidak menggantikan analisis eksak untuk syarat geometris yang ketat. (Rujukan utama: Pomax (2023); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan memakai rumus dan turunan dari Subbab A dan B. Pada aplikasi grafika, titik sampel dapat dipakai untuk menggambar pendekatan poligonal; pemilihan jumlah sampel berhubungan dengan biaya pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bentuk global hanya dari beberapa titik sampel. Jangan pula menyamakan selubung konveks dengan persegi panjang pembatas koordinat: persegi panjang dapat memuat ruang yang bukan bagian selubung konveks, sehingga uji di dalam persegi panjang lebih lemah.</p>
</details>

<details>
<summary><h3>E. Menaksir waktu proses</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menaksir biaya evaluasi dan pengambilan sampel kurva dengan membedakan jumlah titik kendali, dimensi, serta jumlah parameter yang dievaluasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan prosedur evaluasi dengan jumlah operasi yang diperlukan tanpa menganggap satu taksiran kompleksitas sebagai waktu nyata pada semua perangkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk derajat $n$ dan dimensi tetap $d$, de Casteljau memerlukan $O(n^2d)$ operasi per evaluasi.</li>
<li>Mengevaluasi $m+1$ sampel secara terpisah memerlukan $O(mn^2d)$ dengan de Casteljau dasar.</li>
<li>Kurva berderajat satu hanya memerlukan satu interpolasi per titik evaluasi, sehingga biayanya $O(d)$.</li>
<li>Penggunaan rumus Bernstein memiliki biaya yang bergantung pada cara koefisien dan pangkat dihitung; implementasi naif dapat mengulang pekerjaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $n$ adalah derajat kurva, $d$ dimensinya, dan $m+1$ jumlah sampel yang hendak dihitung. Notasi $O(\cdot)$ menyatakan pertumbuhan biaya saat ukuran masukan membesar, bukan jumlah detik tetap. Untuk dimensi tetap, faktor $d$ biasanya diserap sehingga biaya satu evaluasi de Casteljau ditulis $O(n^2)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung jumlah interpolasi vektor de Casteljau per evaluasi: $n+(n-1)+\cdots+1=n(n+1)/2$. Setiap interpolasi memproses $d$ koordinat, jadi biaya aritmetika sebanding dengan $dn(n+1)/2$. Untuk $m+1$ parameter yang dihitung terpisah, kalikan biaya itu dengan $m+1$. Taksiran tersebut mengabaikan biaya alokasi memori, pembulatan, dan operasi menggambar. Jika $n$ kecil dan tetap, biaya per evaluasi terhadap jumlah sampel bersifat linear, yaitu $O(m)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk kurva berderajat $3$ di bidang, satu evaluasi de Casteljau menggunakan $3+2+1=6$ interpolasi vektor. Tiap vektor memiliki dua koordinat, sehingga terdapat 12 interpolasi skalar. Untuk 101 sampel yang dihitung terpisah, jumlahnya $101\times6=606$ interpolasi vektor, atau 1212 interpolasi skalar. Biaya asimtotiknya $O(101\cdot3^2\cdot2)$, sedangkan angka operasi di atas menghitung interpolasi secara langsung.</li>
<li><strong>Latihan 1:</strong> Hitung jumlah interpolasi vektor untuk satu evaluasi kurva berderajat $5$ dan untuk 20 parameter.</li>
<li><strong>Latihan 2:</strong> Bandingkan biaya asimtotik mengevaluasi 50 sampel pada kurva berderajat $1$ dan berderajat $4$, untuk dimensi tetap.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Taksiran tidak menetapkan waktu dalam milidetik, jumlah sampel untuk toleransi visual tertentu, atau batas kesalahan numerik. Ketiganya bergantung pada perangkat, implementasi, skala koordinat, dan kebutuhan aplikasi. (Rujukan utama: Pomax (2023); de Berg et al. (2008)).</p>
<h4>Keterkaitan</h4>
<p>Biaya evaluasi berasal langsung dari prosedur de Casteljau pada Subbab B. Jumlah sampel berkaitan dengan pemeriksaan bentuk pada Subbab D, sedangkan sifat selubung konveks dapat membantu merancang pendekatan adaptif tanpa mengubah definisi kurva.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyebut biaya satu evaluasi sebagai biaya seluruh gambar: jumlah sampel juga berpengaruh. Jangan mengartikan $O(n^2)$ sebagai durasi tetap atau mengabaikan dimensi jika $d$ bukan konstanta.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Pengujian tabrakan benda</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pengujian tabrakan pada kotak pembatas sejajar sumbu dalam bidang dua dimensi. Fokusnya adalah menyaring pasangan benda dengan uji tumpang tindih kotak, bukan menghitung bentuk atau daerah irisan benda secara tepat.</p>

<details>
<summary><h3>A. Kotak pembatas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan representasi kotak pembatas dan asumsi koordinat yang dipakai dalam pengujian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mewakili benda planar dengan kotak pembatas sejajar sumbu (axis-aligned bounding box, AABB) yang mudah dihitung dan dibandingkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk himpunan titik tak kosong $S$ di bidang, rentang koordinatnya adalah $x_{\min}=\min_{p\in S}p_x$, $x_{\max}=\max_{p\in S}p_x$, $y_{\min}=\min_{p\in S}p_y$, dan $y_{\max}=\max_{p\in S}p_y$.</li>
<li>AABB-nya adalah $B(S)=[x_{\min},x_{\max}]\times[y_{\min},y_{\max}]$. Kotak ini memuat $S$, tetapi umumnya juga memuat titik yang bukan bagian dari benda.</li>
<li>Jika benda berupa poligon, nilai ekstrem dapat diperoleh dengan memeriksa semua simpul. Untuk $n$ simpul, pembentukan kotak memerlukan $O(n)$ waktu dan $O(1)$ ruang tambahan bila nilai ekstrem diperbarui langsung.</li>
<li>Untuk benda yang berubah posisi, kotak harus diperbarui setelah transformasi. Kotak sejajar sumbu yang membungkus benda berotasi dapat lebih besar daripada kotak yang mengikuti orientasinya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan kotak tertutup $B=[x_{\min},x_{\max}]\times[y_{\min},y_{\max}]$, dengan $x_{\min}\le x_{\max}$ dan $y_{\min}\le y_{\max}$. Kotak degenerat, misalnya $x_{\min}=x_{\max}$, tetap sah dan mewakili ruas atau titik pada arah tersebut. Koordinat diasumsikan berada pada bidang Kartesius dengan sumbu $x$ mendatar dan sumbu $y$ tegak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi $x_{\min}=y_{\min}=+\infty$ dan $x_{\max}=y_{\max}=-\infty$. Untuk setiap titik $(x,y)$, perbarui $x_{\min}\leftarrow\min(x_{\min},x)$, $x_{\max}\leftarrow\max(x_{\max},x)$, $y_{\min}\leftarrow\min(y_{\min},y)$, dan $y_{\max}\leftarrow\max(y_{\max},y)$. Setelah semua titik diproses, keempat nilai tersebut menentukan AABB. Masukan kosong harus ditangani terpisah karena tidak memiliki nilai ekstrem.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Diberikan simpul poligon $(2,1),(6,2),(5,7),(1,5)$. Nilai ekstremnya adalah $x_{\min}=1$, $x_{\max}=6$, $y_{\min}=1$, dan $y_{\max}=7$. Jadi AABB-nya $[1,6]\times[1,7]$, dengan lebar $6-1=5$ dan tinggi $7-1=6$. Empat titik diperiksa satu kali, sehingga waktu pembentukannya $O(4)=O(n)$.</li>
<li><strong>Latihan 1:</strong> Tentukan AABB dari titik $(0,-2),(3,4),(-1,1),(2,-3)$ serta lebar dan tingginya.</li>
<li><strong>Latihan 2:</strong> Jelaskan cara menangani himpunan kosong dan titik berulang saat membentuk AABB.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas kotak pembatas berorientasi, struktur indeks spasial, atau representasi batas kurva. AABB adalah pendekatan pembungkus, bukan deskripsi tepat atas bentuk benda. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Representasi ini menjadi masukan bagi uji tumpang tindih pada Subbab B. Penggunaan kotak pembatas sebagai penyaring merupakan gagasan umum dalam geometri komputasi; rujukan latar mencakup de Berg et al. (2008) dan Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menukar nilai minimum dan maksimum, hanya memeriksa sebagian simpul, atau menganggap setiap titik di dalam AABB pasti berada di dalam benda. Kotak hanya menjamin bahwa benda termuat di dalamnya.</p>
</details>

<details>
<summary><h3>B. Uji tumpang tindih</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan keputusan tumpang tindih dua AABB dengan memeriksa interval pada kedua sumbu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah dua kotak memiliki titik bersama, dengan menyatakan secara eksplisit apakah sentuhan batas dihitung sebagai tabrakan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua kotak beririsan jika proyeksinya pada sumbu $x$ beririsan dan proyeksinya pada sumbu $y$ juga beririsan.</li>
<li>Untuk kotak tertutup, kesamaan pada batas berarti ada titik bersama. Jika aplikasi hanya menganggap irisan dengan luas positif sebagai tumpang tindih, gunakan pertidaksamaan ketat.</li>
<li>Uji kotak merupakan penyaring: hasil tidak bertumpang tindih memastikan benda di dalamnya tidak bertabrakan, sedangkan hasil bertumpang tindih belum membuktikan benda sebenarnya bersentuhan.</li>
<li>Untuk dua AABB, waktu pengujian dan ruang tambahan adalah $O(1)$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $A=[a_x^-,a_x^+]\times[a_y^-,a_y^+]$ dan $B=[b_x^-,b_x^+]\times[b_y^-,b_y^+]$. Tanda minus dan plus menunjukkan batas bawah dan atas, bukan operasi pengurangan. Tumpang tindih tertutup berarti $A\cap B\ne\varnothing$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada sumbu $x$, interval beririsan jika $a_x^-\le b_x^+$ dan $b_x^-\le a_x^+$. Syarat yang sama berlaku pada sumbu $y$. Maka $A\cap B\ne\varnothing$ tepat ketika keempat syarat berikut benar: $a_x^-\le b_x^+$, $b_x^-\le a_x^+$, $a_y^-\le b_y^+$, dan $b_y^-\le a_y^+$. Jika salah satu gagal, kotak terpisah. Untuk mensyaratkan luas irisan positif, ganti seluruh $\le$ dengan $<$. Algoritme cukup mengevaluasi empat perbandingan, lalu mengembalikan benar hanya jika semuanya terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=[1,4]\times[2,5]$ dan $B=[4,6]\times[3,7]$. Pada $x$, $1\le6$ dan $4\le4$ benar; pada $y$, $2\le7$ dan $3\le5$ benar. Jadi kedua kotak tertutup beririsan pada ruas vertikal $x=4$, $3\le y\le5$. Luas irisan adalah nol, sehingga kotak tidak memiliki tumpang tindih berluas positif.</li>
<li><strong>Latihan 1:</strong> Uji apakah $[0,2]\times[0,2]$ dan $[3,5]\times[1,4]$ beririsan. Tunjukkan syarat yang gagal.</li>
<li><strong>Latihan 2:</strong> Tentukan apakah $[-2,1]\times[1,3]$ dan $[1,4]\times[0,2]$ beririsan menurut konvensi kotak tertutup, lalu tentukan apakah luas irisannya positif.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Uji ini berlaku langsung untuk AABB sejajar sumbu dalam dua dimensi. Uji tidak menghitung jarak, luas irisan umum, atau tabrakan tepat antara dua bentuk yang AABB-nya beririsan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Definisi tertutup membuat sentuhan batas tercakup; keputusan aplikasi dapat memilih konvensi lain, tetapi harus konsisten. Pemeriksaan rentang per sumbu adalah dasar penyaringan sebelum pengujian geometri yang lebih rinci, sebagaimana pendekatan bertahap dalam geometri komputasi (de Berg et al., 2008; Mount, 2007).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai hanya satu sumbu, menganggap batas yang sama selalu terpisah, atau mencampur konvensi sentuhan-termasuk dengan syarat irisan-berluas-positif. Uji AABB yang benar tetap tidak boleh dilaporkan sebagai bukti tabrakan bentuk secara tepat.</p>
</details>

<details>
<summary><h3>C. Contoh dua kotak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini melatih penerapan uji pada dua pasangan kotak dengan hasil yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah koordinat kotak menjadi empat perbandingan yang dapat diperiksa dan ditafsirkan secara langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tulis setiap kotak dalam urutan batas $x$ dan batas $y$ sebelum melakukan uji.</li>
<li>Periksa irisan interval pada kedua sumbu secara terpisah, lalu gabungkan hasilnya dengan operasi logika DAN.</li>
<li>Catat sumbu pemisah jika hasilnya terpisah; cara ini memudahkan pemeriksaan kesalahan hitung.</li>
<li>Bedakan irisan kotak dari tabrakan bentuk yang diwakili kotak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Notasi $[u,v]\times[r,s]$ menyatakan semua titik $(x,y)$ dengan $u\le x\le v$ dan $r\le y\le s$. Jika dua interval pada suatu sumbu terpisah, garis yang tegak lurus sumbu itu memisahkan kedua kotak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pasangan yang diuji, hitung batas bawah maksimum dan batas atas minimum pada tiap sumbu: $L_x=\max(a_x^-,b_x^-)$, $U_x=\min(a_x^+,b_x^+)$, $L_y=\max(a_y^-,b_y^-)$, dan $U_y=\min(a_y^+,b_y^+)$. Kotak tertutup beririsan jika $L_x\le U_x$ dan $L_y\le U_y$. Nilai $L_x>U_x$ atau $L_y>U_y$ menunjukkan pemisahan pada sumbu terkait. Rumus ini setara dengan empat perbandingan pada Subbab B.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Misalkan $A=[-1,3]\times[0,4]$ dan $B=[2,5]\times[3,6]$. Didapat $L_x=\max(-1,2)=2$, $U_x=\min(3,5)=3$, $L_y=\max(0,3)=3$, dan $U_y=\min(4,6)=4$. Karena $2\le3$ dan $3\le4$, kotak beririsan. Irisannya tepat $[2,3]\times[3,4]$, dengan luas $(3-2)(4-3)=1$.</li>
<li><strong>Latihan 1:</strong> Untuk $A=[-2,1]\times[0,2]$ dan $B=[2,4]\times[1,3]$, hitung $L_x,U_x,L_y,U_y$ dan sebutkan sumbu pemisah.</li>
<li><strong>Latihan 2:</strong> Untuk $A=[0,4]\times[0,3]$ dan $B=[3,6]\times[2,5]$, tentukan kotak irisan serta luasnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Contoh memakai koordinat berhingga dan kotak sejajar sumbu. Tidak ada pembulatan atau toleransi numerik yang diterapkan; pada komputasi bilangan pecahan, kebijakan toleransi harus ditentukan terpisah sesuai kebutuhan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Pasangan kotak ini menunjukkan perhitungan antara dari uji tumpang tindih. Jika kotak berasal dari benda kompleks, hasilnya menjadi tahap penyaring sebelum pemeriksaan benda yang lebih tepat.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa luas irisan kotak sama dengan luas irisan benda. Jangan pula menganggap irisan pada kedua sumbu cukup jika interval pada salah satunya sebenarnya terpisah; kedua syarat harus lolos.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan konsistensi untuk hasil uji dan implementasi algoritme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan keputusan tumpang tindih sesuai dengan konvensi batas, rentang koordinat, dan contoh uji sederhana.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Validasi setiap kotak dengan syarat batas bawah tidak melebihi batas atas.</li>
<li>Gunakan kasus terpisah, bertumpang tindih, bersentuhan, dan kotak degenerat sebagai uji batas.</li>
<li>Bandingkan hasil algoritme dengan perhitungan $L_x,U_x,L_y,U_y$.</li>
<li>Periksa simetri: menukar nama $A$ dan $B$ tidak boleh mengubah keputusan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Predikat $I(A,B)$ bernilai benar jika dua kotak tertutup memiliki titik bersama. Sifat simetrinya adalah $I(A,B)=I(B,A)$. Untuk kotak valid, pembalikan urutan pasangan tidak mengubah empat syarat perpotongan interval.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pemeriksaan: (1) pastikan $x_{\min}\le x_{\max}$ dan $y_{\min}\le y_{\max}$ untuk kedua kotak; (2) evaluasi $L_x\le U_x$ dan $L_y\le U_y$; (3) bandingkan hasil dengan implementasi empat pertidaksamaan; (4) ulangi dengan urutan kotak ditukar. Untuk uji unit, sertakan kotak identik, kotak yang terpisah pada satu sumbu, sentuhan tepat di satu sisi, dan kotak titik. Tiap evaluasi memerlukan jumlah operasi tetap, sehingga kompleksitasnya $O(1)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Ambil $A=[0,2]\times[1,3]$ dan $B=[2,4]\times[0,2]$. Diperoleh $L_x=2,U_x=2,L_y=1,U_y=2$. Karena $L_x\le U_x$ dan $L_y\le U_y$, keputusan untuk kotak tertutup adalah benar. Irisannya $[2,2]\times[1,2]$, yaitu ruas vertikal dengan luas nol. Setelah nama kotak ditukar, nilai maksimum dan minimum yang dibandingkan tetap menunjukkan irisan, sehingga keputusan simetris.</li>
<li><strong>Latihan 1:</strong> Rancang tiga pasangan uji yang masing-masing menunjukkan kotak terpisah, sentuhan batas, dan irisan berluas positif. Tuliskan hasil tiap perbandingan.</li>
<li><strong>Latihan 2:</strong> Untuk kotak titik $P=[1,1]\times[2,2]$, tentukan hasil uji terhadap $[0,1]\times[2,3]$ dan $[1,2]\times[3,4]$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan ini memverifikasi logika predikat dan validitas data, bukan ketepatan pembentukan kotak dari model geometri asal. Perbandingan bilangan riil ideal dibahas; isu galat numerik pada implementasi tertentu memerlukan kebijakan tambahan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Pengujian batas melengkapi contoh penerapan pada Subbab C dan menjadi dasar latihan menyusun algoritme pada Subbab E. Pemeriksaan kasus tepi adalah bagian penting dari validasi prosedur geometris.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi menerima kotak dengan batas terbalik, menguji hanya contoh dengan irisan berluas positif, mengabaikan kasus sentuhan, dan memakai hasil dari satu urutan kotak saja.</p>
</details>

<details>
<summary><h3>E. Latihan menuliskan langkah algoritme</h3></summary>
<p><strong>Catatan:</strong> Subbab ini meminta pembaca menyatakan uji AABB sebagai langkah algoritme yang lengkap dan dapat diuji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan prosedur masukan-keluaran yang menentukan tumpang tindih dua kotak tanpa langkah yang ambigu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan masukan sebagai empat batas untuk setiap kotak dan keluaran sebagai nilai benar atau salah.</li>
<li>Nyatakan asumsi kotak valid serta konvensi bahwa sentuhan batas dihitung sebagai irisan.</li>
<li>Susun pemeriksaan pemisahan atau pemeriksaan irisan; keduanya harus menghasilkan keputusan yang setara.</li>
<li>Berikan kompleksitas waktu dan ruang yang sesuai dengan jumlah perbandingan tetap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masukan algoritme adalah $A=(a_x^-,a_x^+,a_y^-,a_y^+)$ dan $B=(b_x^-,b_x^+,b_y^-,b_y^+)$. Keluaran $true$ berarti AABB tertutup beririsan, sedangkan $false$ berarti keduanya terpisah. Asumsikan batas setiap kotak tersusun valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritme dapat ditulis sebagai berikut dalam bentuk langkah: (1) jika $a_x^+&lt;b_x^-$ atau $b_x^+&lt;a_x^-$, keluarkan $false$; (2) jika $a_y^+&lt;b_y^-$ atau $b_y^+&lt;a_y^-$, keluarkan $false$; (3) selain itu, keluarkan $true$. Operator $&lt;$ pada kondisi pemisahan mempertahankan sentuhan batas sebagai irisan. Jika sentuhan tidak dihitung, ubah kondisi pemisahan sehingga kesamaan juga dianggap terpisah. Algoritme memakai $O(1)$ waktu dan $O(1)$ ruang tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Masukan $A=(0,3,1,4)$ dan $B=(2,5,3,6)$. Uji sumbu $x$: $3&lt;2$ salah dan $5&lt;0$ salah. Uji sumbu $y$: $4&lt;3$ salah dan $6&lt;1$ salah. Tidak ditemukan sumbu pemisah, sehingga keluaran $true$. Irisan AABB adalah $[2,3]\times[3,4]$.</li>
<li><strong>Latihan 1:</strong> Tuliskan pseudocode yang memeriksa validitas batas masukan sebelum menjalankan uji. Tentukan keluaran yang dipakai untuk masukan tidak valid.</li>
<li><strong>Latihan 2:</strong> Ubah algoritme agar hanya mengembalikan benar jika irisan memiliki luas positif. Uji perubahan itu pada dua kotak yang hanya bersentuhan di sisi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Algoritme memutuskan irisan AABB, bukan tabrakan tepat objek yang dibungkusnya. Algoritme juga tidak menentukan titik kontak, normal tumbukan, atau respons fisika setelah tabrakan. (Rujukan utama: de Berg et al. (2008); O'Rourke (2011)).</p>
<h4>Keterkaitan</h4>
<p>Langkah algoritme menggabungkan definisi kotak pada Subbab A, uji interval pada Subbab B, contoh hitung pada Subbab C, dan pemeriksaan kasus batas pada Subbab D. Kerangka penyaringan kotak pembatas sejalan dengan penggunaan uji pembatas dalam geometri komputasi; sumber rujukan umum yang relevan ialah de Berg et al. (2008), Mount (2007), dan O'Rourke (2011). Pomax (2023) membahas kurva Bézier, tetapi tidak diperlukan untuk algoritme AABB dasar ini.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai OR untuk menggabungkan empat syarat irisan, karena seluruh syarat harus benar. Pada bentuk pemeriksaan pemisahan, satu sumbu pemisah sudah cukup untuk mengembalikan salah. Pastikan operator ketat atau tidak ketat cocok dengan keputusan tentang sentuhan batas.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Kajian kasus tata letak peta digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penempatan objek dan label pada peta digital sebagai masalah geometri komputasi: masukan berupa koordinat dan bentuk geometri, sedangkan keluaran berupa tata letak yang terbaca dan tidak saling bertumpang tindih. Pembahasan dibatasi pada metode geometris dan evaluasi sederhana, bukan sistem kartografi produksi atau penentuan posisi geografis dari data mentah.</p>

<details>
<summary><h3>A. Menentukan posisi objek</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merumuskan cara mengubah koordinat objek peta menjadi posisi pada bidang tampilan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan transformasi koordinat yang konsisten untuk titik, garis, dan poligon, lalu menghitung posisi tampilannya secara terukur.</p>
<h4>Poin bahasan</h4><ul>
<li>Koordinat peta dan koordinat piksel adalah sistem berbeda; sumbu vertikal layar umumnya bertambah ke bawah.</li>
<li>Transformasi tampilan dapat berupa penskalaan dan translasi, tanpa mengubah urutan titik pada suatu geometri.</li>
<li>Untuk peta dengan rasio aspek tertentu, skala seragam menghindari distorsi bentuk.</li>
<li>Objek titik dapat diberi simbol; labelnya ditempatkan sebagai geometri terpisah yang terkait dengan titik tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan batas data adalah $[x_{\min},x_{\max}]\times[y_{\min},y_{\max}]$ dan ukuran bidang gambar adalah $W\times H$ piksel. Koordinat data ialah $(x,y)$, sedangkan koordinat layar ialah $(u,v)$. Dengan sumbu layar vertikal terbalik, transformasi seragam berskala $s$ dan bertranslasi $(t_x,t_y)$ dapat ditulis $u=sx+t_x$ dan $v=-sy+t_y$. Semua ukuran objek yang dibandingkan harus dinyatakan pada sistem yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengisi bidang gambar dengan margin $m$, gunakan $s=\min\{(W-2m)/(x_{\max}-x_{\min}),(H-2m)/(y_{\max}-y_{\min})\}$. Pusatkan hasil pada bidang: $t_x=(W-s(x_{\min}+x_{\max}))/2$ dan $t_y=(H+s(y_{\min}+y_{\max}))/2$. Transformasikan setiap titik geometri dengan rumus di atas, lalu gambar simbol atau garis. Untuk poligon, transformasikan semua simpul dengan transformasi yang sama. Biaya transformasi untuk $n$ simpul adalah $O(n)$.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Data memiliki batas $x\in[0,10]$, $y\in[0,5]$; bidang gambar berukuran $200\times120$ piksel dengan margin $10$. Skala horizontal maksimum $180/10=18$, skala vertikal maksimum $100/5=20$, sehingga $s=18$. Diperoleh $t_x=(200-18(10))/2=10$ dan $t_y=(120+18(5))/2=105$. Titik $(4,2)$ menjadi $(u,v)=(82,69)$. Titik sudut batas data dipetakan ke $(10,105)$ dan $(190,15)$; hasilnya berukuran $180\times90$ piksel dan berpusat pada bidang. Transformasi empat simpul poligon memerlukan empat kali penerapan rumus, sehingga biayanya $O(4)=O(n)$.</li>
<li><strong>Latihan 1:</strong> Terapkan transformasi seragam pada batas $[-2,8]\times[1,6]$ ke bidang $300\times200$ dengan margin $10$, lalu hitung posisi titik $(3,4)$.</li>
<li><strong>Latihan 2:</strong> Jelaskan perubahan rumus jika koordinat layar memiliki sumbu $v$ yang bertambah ke atas.</li>
</ul>
<h4>Batas Cakupan</h4><p>Transformasi ini menganggap koordinat masukan sudah berada pada bidang datar yang sesuai. Proyeksi peta, datum geodesi, dan generalisasi kartografis tidak diturunkan di sini. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Transformasi menghasilkan koordinat layar yang diperlukan oleh penempatan label pada Subbab B dan pemeriksaan visual pada Subbab E. Penggunaan transformasi afin dan geometri bidang merupakan materi dasar geometri komputasi (de Berg et al., 2008; Mount, 2007).</p>
<h4>Kesalahan umum</h4><p>Menggunakan skala horizontal dan vertikal berbeda tanpa alasan dapat mengubah bentuk. Kesalahan lain ialah lupa membalik sumbu vertikal, mencampur satuan data dengan piksel, atau menerapkan transformasi ke titik jangkar tetapi tidak ke simpul geometri terkait.</p>
</details>

<details>
<summary><h3>B. Menghindari tumpang tindih label</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyajikan penempatan label sebagai pemilihan kandidat posisi dengan kendala benturan geometris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun model terhitung untuk memilih posisi label yang menghindari tabrakan dengan label lain dan, bila mungkin, dengan objek peta.</p>
<h4>Poin bahasan</h4><ul>
<li>Label teks didekati dengan kotak pembatas sejajar sumbu (axis-aligned bounding box, AABB).</li>
<li>Setiap objek dapat memiliki beberapa posisi kandidat dengan biaya berbeda, misalnya jarak dari titik jangkar.</li>
<li>Dua kandidat berkonflik apabila kotak tertutupnya beririsan dengan luas positif.</li>
<li>Pemilihan kandidat dapat dimodelkan sebagai optimasi kombinatorial; penyaringan tabrakan bukan jaminan bahwa semua label dapat ditempatkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Untuk label $i$, misalkan kandidatnya $p_{ij}$, dengan kotak $R_{ij}=[x_1,x_2]\times[y_1,y_2]$ dan biaya $c_{ij}$. Dua kotak bertumpang tindih dengan luas positif jika $x_1^{(a)}<x_2^{(b)}$, $x_1^{(b)}<x_2^{(a)}$, $y_1^{(a)}<y_2^{(b)}$, dan $y_1^{(b)}<y_2^{(a)}$. Kesamaan batas saja tidak menghasilkan luas irisan positif. Konflik juga dapat didefinisikan dengan jarak aman tambahan, tetapi nilainya perlu ditetapkan sebagai parameter.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan variabel biner $z_{ij}\in\{0,1\}$ yang bernilai satu jika kandidat $j$ bagi label $i$ dipilih. Model dasar meminimalkan $\sum_i\sum_j c_{ij}z_{ij}$ dengan kendala $\sum_j z_{ij}\leq1$ untuk setiap label. Untuk setiap pasangan kandidat yang berkonflik, tambahkan $z_{ij}+z_{k\ell}\leq1$. Jika label wajib tampil, ubah kendala pertama menjadi $\sum_jz_{ij}=1$; model dapat menjadi tidak layak bila semua kandidat saling berkonflik. Algoritme sederhana ialah membangkitkan kandidat, menguji pasangan kotak, lalu memilih kandidat berbiaya rendah yang tidak konflik secara berurutan. Uji semua pasangan memerlukan $O(M^2)$ untuk $M$ kandidat; struktur pencarian spasial dapat mengurangi jumlah pasangan yang diperiksa pada data besar, tetapi biayanya bergantung pada struktur dan distribusi data.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Dua label memiliki ukuran kotak $20\times8$. Titik jangkar pertama $(30,30)$ menghasilkan kandidat $R_{11}=[32,52]\times[26,34]$ dengan biaya $1$ dan $R_{12}=[8,28]\times[26,34]$ dengan biaya $2$. Titik jangkar kedua $(45,30)$ menghasilkan $R_{21}=[47,67]\times[26,34]$ dengan biaya $1$ dan $R_{22}=[23,43]\times[26,34]$ dengan biaya $2$. Kandidat $R_{11}$ dan $R_{21}$ beririsan pada $[47,52]\times[26,34]$, dengan luas $5\cdot8=40$, sehingga keduanya berkonflik. Pasangan $R_{12},R_{21}$ tidak beririsan karena $28<47$; biaya totalnya $2$. Pasangan $R_{11},R_{22}$ juga tidak beririsan karena $43<32$ salah, tetapi intervalnya bertumpang tindih: irisan horizontal $[32,43]$ dan vertikal $[26,34]$, luas $11\cdot8=88$. Jadi pasangan itu konflik. Pasangan $R_{12},R_{22}$ beririsan pada $[23,28]\times[26,34]$, luas $40$. Pilihan layak berbiaya minimum adalah $R_{12}$ dan $R_{21}$ dengan total biaya $2$.</li>
<li><strong>Latihan 1:</strong> Tambahkan jarak aman $g=2$ piksel pada contoh dengan memperluas tiap kotak sejauh $g/2$ ke setiap arah; tentukan pasangan yang tetap layak.</li>
<li><strong>Latihan 2:</strong> Untuk tiga label dengan masing-masing dua kandidat, gambarkan graf konflik dan rumuskan kendala pasangan yang diperlukan.</li>
</ul>
<h4>Batas Cakupan</h4><p>Model kotak tidak menangkap bentuk huruf secara rinci, keterbacaan semantik, atau prioritas nama tempat secara lengkap. Penyelesaian eksak model pemilihan dapat mahal pada kasus umum; prosedur berurutan yang dijelaskan bukan jaminan solusi optimal. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Model ini menggunakan koordinat layar dari Subbab A. Pengujian perpotongan kotak adalah operasi geometri dasar; pemilihan posisi dengan kendala konflik menghubungkan geometri dengan optimasi diskret (de Berg et al., 2008; O'Rourke, 2011).</p>
<h4>Kesalahan umum</h4><p>Menguji hanya titik tengah label dapat melewatkan benturan kotak. Jangan menyamakan sentuhan batas dengan irisan luas positif tanpa menyatakan konvensinya. Biaya kandidat juga bukan probabilitas keterbacaan kecuali model tersebut memang mendefinisikannya demikian.</p>
</details>

<details>
<summary><h3>C. Contoh peta kota</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menggabungkan transformasi koordinat, kotak label, dan uji konflik pada peta kota kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tata letak sederhana untuk simpul persimpangan dan label nama jalan pada bidang peta yang ukurannya dinyatakan eksplisit.</p>
<h4>Poin bahasan</h4><ul>
<li>Jaringan jalan dapat direpresentasikan sebagai graf dengan simpul koordinat dan ruas garis.</li>
<li>Label jalan memiliki titik jangkar dan kandidat kotak, bukan sekadar koordinat teks.</li>
<li>Pengujian kandidat harus memakai koordinat layar setelah transformasi.</li>
<li>Hasil contoh adalah penyelesaian lokal untuk masukan kecil, bukan rancangan peta kota berskala produksi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Ambil bidang data $[0,100]\times[0,60]$ dan kanvas $500\times300$ piksel tanpa margin. Jalan diekspresikan sebagai ruas antara simpul; nama jalan direpresentasikan oleh kotak pembatas $R$. Untuk memudahkan hitungan, ukuran label pada layar ditetapkan terlebih dahulu sebagai lebar dan tinggi kotak tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung $s=\min(500/100,300/60)=5$. Dengan pusat bidang yang sama, $t_x=0$ dan $t_y=300$, sehingga $u=5x$ dan $v=300-5y$. Transformasikan simpul dan titik jangkar, bangkitkan kandidat kotak berukuran tetap, kemudian uji setiap pasangan dengan aturan irisan pada Subbab B. Pilih kandidat dengan biaya terkecil yang memenuhi kendala konflik.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Persimpangan P berada di $(40,30)$ dan Q di $(55,30)$. Keduanya dipetakan menjadi $(200,150)$ dan $(275,150)$; ruas PQ panjangnya $75$ piksel. Anggap dua label jalan memiliki kotak ukuran $50\times12$. Untuk P, kandidat atas ialah $[175,225]\times[130,142]$, biaya $1$, dan kandidat bawah $[175,225]\times[158,170]$, biaya $2$. Untuk Q, kandidat atas ialah $[250,300]\times[130,142]$, biaya $1$, dan kandidat bawah $[250,300]\times[158,170]$, biaya $2$. Dua kotak atas hanya bersentuhan pada $x=250$? Tidak: kotak P berakhir di $225$ dan kotak Q mulai di $250$, sehingga terpisah. Pasangan atas-atas layak dengan biaya total $2$, dan karena semua biaya positif serta nilai minimum masing-masing label adalah $1$, biaya ini minimum. Bila simbol persimpangan berjari-jari $4$ piksel ditempatkan di $(200,150)$ dan $(275,150)$, simbol tidak menyentuh kotak atas atau bawah tersebut. Ruas jalan tetap melintas di antara kedua jangkar; aturan pengecualian untuk garis jalan perlu ditentukan jika label memang diizinkan menutupi ruas.</li>
<li><strong>Latihan 1:</strong> Tambahkan persimpangan R pada $(47,30)$ dan bangkitkan kandidat kotak label $40\times10$ di atas dan bawah titiknya. Uji konflik terhadap label P dan Q.</li>
<li><strong>Latihan 2:</strong> Ubah skala agar kanvas berukuran $600\times300$ dengan batas data yang sama. Hitung koordinat P dan Q, lalu jelaskan apakah ukuran label dalam piksel ikut berubah.</li>
</ul>
<h4>Batas Cakupan</h4><p>Contoh mengabaikan kurva jalan, variasi panjang nama, hierarki jalan, batas bangunan, dan perubahan skala interaktif. Ukuran label dianggap sudah diketahui dan seragam agar konflik dapat dihitung langsung. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Kasus ini menerapkan transformasi Subbab A dan pemilihan kandidat Subbab B. Representasi ruas, simpul, dan kotak memakai objek geometri dasar sebagaimana dibahas dalam geometri komputasi (de Berg et al., 2008; Mount, 2007).</p>
<h4>Kesalahan umum</h4><p>Jangan menghitung konflik sebelum mengubah semua koordinat ke layar. Pastikan lebar kotak diukur menurut orientasi yang dinyatakan; label yang diputar tidak lagi selalu dapat diwakili tepat oleh kotak sejajar sumbu yang sama.</p>
</details>

<details>
<summary><h3>D. Menilai hasil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan ukuran evaluasi yang dapat dihitung dan menjelaskan keterbatasan interpretasinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan hasil tata letak dengan kriteria yang terukur, tanpa menyamakan satu skor numerik dengan mutu kartografis secara menyeluruh.</p>
<h4>Poin bahasan</h4><ul>
<li>Hitung jumlah label yang ditempatkan dan jumlah pasangan label yang bertabrakan.</li>
<li>Ukur jarak label terhadap jangkar dan tumpang tindih dengan objek yang dilarang tertutup.</li>
<li>Laporkan setiap komponen skor secara terpisah sebelum membentuk skor gabungan.</li>
<li>Uji beberapa ukuran kanvas atau parameter agar perubahan tata letak dapat diketahui.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $N$ label diminta, $N_p$ label ditempatkan, dan $C$ banyak pasangan label yang berkonflik. Tingkat penempatan ialah $N_p/N$ untuk $N&gt;0$. Jika kotak label $R_i$ memiliki jarak jangkar $d_i$ dan bobot $w_i$, biaya jarak ialah $D=\sum_i w_i d_i$. Luas konflik dapat dihitung sebagai $A=\sum_{i&lt;j}\operatorname{area}(R_i\cap R_j)$; jika konflik hanya dihitung sebagai pasangan, gunakan $C$ agar satu pasangan tidak dibobot menurut besar irisan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat sekurang-kurangnya $(N_p/N,C,D,A)$ beserta parameter ukuran label dan jarak aman. Skor gabungan yang mungkin adalah $J=\alpha(N-N_p)+\beta C+\gamma D+\delta A$, dengan bobot nonnegatif yang dipilih sesuai tujuan; satuan setiap suku berbeda sehingga bobot harus dinyatakan. Untuk contoh hasil pada Subbab C, kedua label ditempatkan, jumlah pasangan konflik $C=0$, dan jika jarak diukur dari titik jangkar ke tepi kotak terdekat, jarak vertikal masing-masing $8$ piksel. Dengan bobot satu, $D=16$. Menghitung seluruh pasangan secara langsung memerlukan $O(N^2)$ uji; penilaian melalui kotak yang sudah dibangkitkan dapat memakai daftar konflik yang telah dihitung.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Terdapat empat label yang diminta; tiga berhasil ditempatkan. Tiga kotak yang terpilih adalah $R_1=[0,10]\times[0,5]$, $R_2=[8,14]\times[2,6]$, dan $R_3=[15,20]\times[0,5]$. Pasangan $R_1,R_2$ beririsan pada $[8,10]\times[2,5]$ dengan luas $2\cdot3=6$; pasangan lainnya tidak beririsan. Jadi tingkat penempatan $3/4=0{,}75$, $C=1$, dan $A=6$. Jika jumlah jarak jangkar-ke-tepi adalah $D=9$, serta $\alpha=10$, $\beta=5$, $\gamma=1$, $\delta=0{,}5$, maka $J=10(4-3)+5(1)+9+0{,}5(6)=27$. Nilai itu dapat direproduksi dari komponen yang dilaporkan.</li>
<li><strong>Latihan 1:</strong> Hitung ulang tingkat penempatan, $C$, dan $A$ setelah $R_2$ dipindahkan menjadi $[10,16]\times[6,10]$.</li>
<li><strong>Latihan 2:</strong> Usulkan bobot untuk aplikasi yang lebih mementingkan penempatan semua label daripada pengurangan jarak, lalu jelaskan konsekuensinya.</li>
</ul>
<h4>Batas Cakupan</h4><p>Metrik geometris tidak mengukur dengan sendirinya keterbacaan bahasa, kepentingan nama, atau kesesuaian dengan tujuan pengguna. Skor gabungan bersifat pilihan desain, bukan ukuran universal. (Rujukan utama: de Berg et al. (2008); Mount (2007)).</p>
<h4>Keterkaitan</h4><p>Evaluasi menggunakan keluaran penempatan pada Subbab B dan C, lalu memberi kriteria numerik bagi pemeriksaan gambar di Subbab E. Analisis algoritme dan geometri objek berada dalam ruang lingkup umum de Berg et al. (2008) dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4><p>Melaporkan skor gabungan tanpa bobot dan komponen membuat hasil sulit ditafsirkan. Jangan menghitung kotak yang tidak dipilih sebagai tabrakan, atau membandingkan dua hasil dengan ukuran label dan kanvas berbeda tanpa mencatat perbedaannya.</p>
</details>

<details>
<summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan pemeriksaan visual yang melengkapi uji geometri dan metrik numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan gambar keluaran sesuai dengan koordinat, kotak, dan aturan konflik yang dihitung, serta menemukan masalah yang tidak tercakup oleh model sederhana.</p>
<h4>Poin bahasan</h4><ul>
<li>Gambar titik jangkar, geometri peta, kotak pembatas label, dan label dengan warna berbeda saat pengujian.</li>
<li>Gunakan skala tampilan tetap ketika membandingkan dua hasil.</li>
<li>Periksa pemotongan pada tepi kanvas, tabrakan dengan simbol, dan keterbacaan teks.</li>
<li>Kurva yang dipakai untuk jalan atau batas dapat divisualisasikan sebagai geometri kontinu, tetapi pemeriksaan label tetap memerlukan aturan representasi yang jelas.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pratinjau adalah raster berukuran $W\times H$ yang diperoleh dari geometri dan tata letak. Kotak label $R_i$ merupakan kotak pembatas pada koordinat layar. Untuk garis kurva, misalnya kurva Bézier kubik dengan titik kendali $P_0,P_1,P_2,P_3$, parameterisasi standar ialah $B(t)=(1-t)^3P_0+3(1-t)^2tP_1+3(1-t)t^2P_2+t^3P_3$, untuk $0\leq t\leq1$. Persamaan ini menjelaskan bentuk garis, bukan aturan penempatan label.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat lapisan diagnostik: gambar batas kanvas, geometri, jangkar, kotak label, lalu teks. Periksa bahwa keempat sudut setiap kotak berada pada lokasi yang diharapkan dan bahwa konversi sumbu vertikal konsisten. Untuk kurva Bézier, sampelkan $t=k/q$ untuk $k=0,\ldots,q$ dan gambar segmen antar-sampel sebagai pratinjau; biaya evaluasi $q+1$ titik adalah $O(q)$. Sampel ini hanya pendekatan gambar, sehingga nilai $q$ perlu cukup untuk resolusi keluaran. Terakhir, periksa gambar pada ukuran aktual dan pada pembesaran; catat setiap masalah visual lalu cocokkan dengan kotak serta metrik yang dihitung.</p>
<h4>Contoh &amp; latihan</h4><ul>
<li><strong>Contoh terhitung:</strong> Untuk kurva kubik satu dimensi pada sumbu $x$ dengan titik kendali $P_0=0$, $P_1=0$, $P_2=10$, $P_3=10$, diperoleh $x(t)=30t^2-20t^3$. Pada $t=0,0{,}5,1$, nilainya berturut-turut $0$, $5$, dan $10$. Dengan $q=2$, pratinjau menggambar dua segmen dari $0$ ke $5$ dan $5$ ke $10$, memerlukan tiga evaluasi titik. Pemeriksaan gambar harus memastikan kurva berakhir pada $10$ dan tidak tertukar arah sumbu; untuk kurva dua dimensi, hitung koordinat $x$ dan $y$ dengan rumus Bézier yang sama.</li>
<li><strong>Latihan 1:</strong> Gambar kotak $[20,50]\times[40,52]$ pada kanvas $100\times80$ dengan sumbu layar terbalik. Tentukan empat sudutnya dan jelaskan posisi relatifnya terhadap pusat kanvas.</li>
<li><strong>Latihan 2:</strong> Ambil $P_0=(0,0)$, $P_1=(0,10)$, $P_2=(10,10)$, $P_3=(10,0)$. Hitung $B(0{,}5)$ dan tentukan titik sampel untuk $q=4$.</li>
</ul>
<h4>Batas Cakupan</h4><p>Pratinjau raster bukan bukti formal bahwa setiap piksel bebas benturan, terlebih jika efek teks seperti garis luar atau bayangan memperbesar jejak visual. Aproksimasi kurva dengan sampel tidak identik dengan pemeriksaan eksak seluruh kurva. Pengantar Bézier oleh Pomax (2023) relevan untuk bentuk kurva, bukan sebagai rujukan khusus algoritme pelabelan peta.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan gambar memvalidasi transformasi Subbab A, kandidat label Subbab B, contoh kota Subbab C, dan metrik Subbab D. Rumus kurva Bézier merujuk pada Pomax (2023); pengujian irisan dan representasi objek berkaitan dengan materi geometri komputasi pada de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap gambar yang tampak rapi pada pembesaran tertentu otomatis bebas konflik pada ukuran aktual. Sebaliknya, kesalahan warna atau urutan lapisan dapat tampak seperti tabrakan padahal koordinat kotaknya terpisah. Pastikan gambar diagnostik memakai transformasi, ukuran label, dan data yang sama dengan proses evaluasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Proyek mini program gambar pola</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi proyek pada pola geometri dua dimensi yang dapat dibentuk dari titik, ruas garis, dan poligon; fokusnya adalah menyusun algoritme, menghasilkan gambar, menguji kebenaran geometris, dan memperkirakan biaya komputasi, bukan membangun aplikasi grafis umum.</p>

<details>
<summary><h3>A. Memilih pola sederhana</h3></summary>
<p><strong>Catatan:</strong> Pola dipilih agar definisi matematisnya cukup sederhana untuk dihitung, digambar, dan diperiksa secara terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pola dengan parameter terbatas dan aturan pembentukan yang menghasilkan koordinat pasti. Sebagai proyek utama bab ini, gunakan $m$ poligon beraturan sepusat, masing-masing dengan $n$ titik sudut, lalu hubungkan titik-titik berurutan pada setiap poligon.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tetapkan keluaran yang dapat diuji: daftar titik, daftar ruas, dan gambar pada bidang koordinat.</li>
<li>Pilih parameter bilangan bulat, misalnya jumlah poligon $m\geq 1$, banyak titik sudut $n\geq 3$, serta jarak antarcincin $d&gt;0$.</li>
<li>Gunakan pusat $C=(c_x,c_y)$, jari-jari awal $r_0&gt;0$, dan sudut putar awal $\phi$.</li>
<li>Jaga batas gambar: seluruh titik harus berada dalam kotak gambar atau dipetakan dengan transformasi skala yang dinyatakan.</li>
<li>Bedakan pola geometri dari gaya visual seperti warna dan ketebalan garis; gaya tidak mengubah koordinat pola.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks cincin adalah $j\in\{0,\ldots,m-1\}$ dan indeks titik sudut adalah $i\in\{0,\ldots,n-1\}$. Jari-jari cincin ke-$j$ didefinisikan $r_j=r_0+jd$. Sudut titik ke-$i$ pada cincin itu ialah $\theta_i=\phi+2\pi i/n$. Koordinatnya $P_{j,i}=(c_x+r_j\cos\theta_i,\ c_y+r_j\sin\theta_i)$. Indeks titik pada satu cincin bersifat siklik: sesudah $i=n-1$, titik berikutnya adalah $i=0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap $j$, bentuk $n$ titik memakai rumus koordinat, lalu hubungkan $P_{j,i}$ ke $P_{j,(i+1)\bmod n}$. Pola tertutup ini memiliki $mn$ titik yang dihasilkan dan $mn$ ruas. Dengan jari-jari positif dan poligon beraturan, ruas membentuk batas poligon; poligon yang berbeda hanya sepusat, bukan saling berpotongan pada batasnya jika jari-jarinya berbeda. Pastikan parameter dan rentang gambar ditetapkan sebelum program dijalankan.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pilih $C=(0,0)$, $m=2$, $n=4$, $r_0=1$, $d=1$, dan $\phi=0$. Cincin pertama memiliki sudut $0,\pi/2,\pi,3\pi/2$ dan titik $(1,0),(0,1),(-1,0),(0,-1)$. Cincin kedua memiliki titik $(2,0),(0,2),(-2,0),(0,-2)$. Jadi ada $2\cdot4=8$ titik dan 8 ruas; setiap cincin tertutup dengan ruas dari titik terakhir kembali ke titik pertama.</li>
<li><strong>Latihan 1:</strong> Tentukan koordinat dan jumlah ruas untuk $m=3$, $n=6$, $r_0=2$, $d=0.5$, $C=(1,1)$, dan $\phi=0$.</li>
<li><strong>Latihan 2:</strong> Rancang pola bintang yang tersusun dari ruas dalam satu poligon beraturan. Nyatakan parameter dan aturan indeksnya, lalu tentukan apakah semua titik sudut tetap terpakai.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas pencarian pola dari citra, pengenalan bentuk, atau konstruksi pola acak. Pola beraturan dipakai sebagai pilihan yang mudah direproduksi; bentuk lain dapat digunakan bila aturan pembentukan dan pengujiannya dijelaskan setara jelas. (Rujukan utama: de Berg et al. (2008); Pomax (2023)).</p>
<h4>Keterkaitan</h4>
<p>Pemodelan titik dan ruas menjadi representasi masukan bagi algoritme geometri komputasi. Representasi objek geometris sebagai data terhingga merupakan landasan umum dalam de Berg et al. (2008) dan catatan kuliah Mount (2007).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memakai $n$ ruas tetapi hanya menghitung $n-1$ ruas karena lupa menutup poligon, memakai indeks titik di luar rentang, serta menganggap perubahan warna mengubah geometri. Periksa definisi indeks dan penutupan sebelum menulis kode.</p>
</details>

<details>
<summary><h3>B. Menyusun langkah program</h3></summary>
<p><strong>Catatan:</strong> Langkah program dinyatakan sebagai masukan, operasi berurutan, keluaran, dan kondisi yang dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah definisi pola menjadi prosedur deterministik yang menghasilkan daftar titik dan ruas tanpa langkah tersirat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Validasi parameter: $m\geq1$, $n\geq3$, $r_0&gt;0$, dan $d\geq0$.</li>
<li>Hitung titik menggunakan dua perulangan bersarang: satu untuk cincin dan satu untuk titik sudut.</li>
<li>Simpan titik dengan pasangan indeks $(j,i)$ agar hubungan antarobjek tidak bergantung pada urutan gambar.</li>
<li>Untuk setiap titik, bentuk ruas menuju titik berikutnya dengan operasi modulo.</li>
<li>Pisahkan tahap pembentukan geometri dari tahap menggambar supaya hasil dapat diuji tanpa antarmuka visual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar titik ialah $V=\{P_{j,i}\}$ dan daftar ruas ialah $E=\{(P_{j,i},P_{j,(i+1)\bmod n})\}$. Pseudokode memakai operasi penambahan ke daftar dalam waktu amortisasi konstan; biaya fungsi trigonometri dianggap satu operasi dasar untuk analisis ukuran masukan, tetapi pada implementasi nyata dapat memiliki biaya berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: validasi masukan; inisialisasi $V$ dan $E$; untuk $j=0$ sampai $m-1$, hitung $r_j$; untuk $i=0$ sampai $n-1$, hitung $\theta_i$, lalu masukkan $P_{j,i}$ ke $V$; setelah titik cincin terbentuk, untuk $i=0$ sampai $n-1$, masukkan ruas berujung $i$ dan $(i+1)\bmod n$ ke $E$; akhirnya kembalikan $(V,E)$. Jumlah iterasi pembentukan titik dan ruas masing-masing $mn$, sehingga waktu $O(mn)$ dan ruang keluaran $O(mn)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk $m=2,n=3$, perulangan titik berjalan $2\cdot3=6$ kali dan perulangan ruas juga 6 kali. Pada cincin $j=0$, indeks tujuan berturut-turut ialah $(1,2),(2,0),(0,1)$; pada $j=1$ pola indeks yang sama berlaku. Total keluaran 6 titik dan 6 ruas, sesuai rumus $mn$.</li>
<li><strong>Latihan 1:</strong> Tuliskan pseudokode yang menolak masukan $n=2$ sebelum menghitung titik. Nyatakan hasil yang diberikan ketika validasi gagal.</li>
<li><strong>Latihan 2:</strong> Modifikasi prosedur agar setiap ruas hanya disimpan sekali, lalu jelaskan apakah hal itu mengubah jumlah ruas untuk poligon tertutup.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Analisis $O(mn)$ menghitung operasi berdasarkan banyaknya objek yang dihasilkan dan mengabaikan presisi numerik serta biaya perangkat grafis. Subbab ini tidak merancang struktur data spasial untuk pencarian tetangga atau pemrosesan jutaan objek. (Rujukan utama: de Berg et al. (2008); Pomax (2023)).</p>
<h4>Keterkaitan</h4>
<p>Pernyataan algoritme dan analisis jumlah operasi menghubungkan model geometris dengan implementasi. O'Rourke (2011) membahas sudut pandang diskret dan komputasional pada geometri; dalam proyek ini, objek kontinu berupa koordinat diwujudkan sebagai daftar data diskret.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghitung ulang titik dengan rumus yang berbeda saat membangun ruas, karena pembulatan dapat membuat ujung ruas tidak tepat sama dengan titik tersimpan. Gunakan referensi ke titik yang telah dibentuk. Jangan pula menyebut algoritme linear tanpa menyatakan bahwa ukuran keluaran sendiri adalah $mn$.</p>
</details>

<details>
<summary><h3>C. Menggambar pola</h3></summary>
<p><strong>Catatan:</strong> Tahap gambar mengubah koordinat geometri menjadi koordinat layar dengan transformasi yang dinyatakan eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghasilkan gambar yang mempertahankan hubungan geometris dan seluruhnya terlihat pada kanvas berukuran tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tentukan kotak gambar dunia $[x_{\min},x_{\max}]\times[y_{\min},y_{\max}]$ dan ukuran kanvas $W\times H$.</li>
<li>Gunakan skala seragam bila bentuk tidak boleh berubah proporsi.</li>
<li>Perhatikan bahwa sumbu $y$ layar umumnya bertambah ke bawah; pembalikan tanda harus dilakukan secara konsisten.</li>
<li>Gambarkan ruas dari daftar $E$, bukan dengan membuat ulang koordinatnya.</li>
<li>Pastikan semua titik berada di dalam rentang setelah transformasi, termasuk margin untuk ketebalan garis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koordinat dunia adalah $(x,y)$, sedangkan koordinat layar adalah $(u,v)$. Untuk kotak dunia dengan rentang lebar $L_x=x_{\max}-x_{\min}$ dan tinggi $L_y=y_{\max}-y_{\min}$, skala seragam yang memenuhi kanvas ialah $s=\min(W/L_x,H/L_y)$. Dengan margin terpusat, transformasinya $u=s(x-x_{\min})+a_x$ dan $v=s(y_{\max}-y)+a_y$, dengan $a_x=(W-sL_x)/2$ dan $a_y=(H-sL_y)/2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rentang dunia yang mencakup seluruh titik, tambahkan margin geometris bila diperlukan, hitung $s,a_x,a_y$, lalu transformasikan kedua ujung setiap ruas. Untuk data yang berupa poligon sepusat, batas koordinat dapat diperoleh dari $c_x\pm r_{\max}$ dan $c_y\pm r_{\max}$, dengan $r_{\max}=r_0+(m-1)d$. Pemanggilan operasi gambar dilakukan sekali per ruas, sehingga biaya pembentukan daftar gambar tetap $O(mn)$, di luar biaya rasterisasi yang bergantung pada pustaka dan ukuran kanvas.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Gunakan kotak dunia $[-2,2]\times[-2,2]$ dan kanvas $400\times300$. Maka $L_x=L_y=4$, $s=\min(100,75)=75$, $a_x=(400-300)/2=50$, dan $a_y=(300-300)/2=0$. Titik dunia $(1,1)$ dipetakan menjadi $u=75(1+2)+50=275$ dan $v=75(2-1)+0=75$. Keempat sisi kotak dunia menjadi batas layar $u\in[50,350]$, $v\in[0,300]$, sehingga bentuk tidak terdistorsi.</li>
<li><strong>Latihan 1:</strong> Petakan titik $(-1,0)$ dan $(2,-2)$ memakai transformasi pada contoh. Periksa apakah hasil berada di dalam kanvas.</li>
<li><strong>Latihan 2:</strong> Untuk pola dengan $r_{\max}=5$ dan pusat $(0,0)$, tentukan kotak dunia minimum yang memuat seluruh titik, lalu tambahkan margin 1 satuan pada setiap sisi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Pemetaan di sini adalah transformasi afin skala, translasi, dan pembalikan sumbu; tidak dibahas proyeksi perspektif, antialiasing, kompresi gambar, atau pemilihan format berkas. (Rujukan utama: de Berg et al. (2008); Pomax (2023)).</p>
<h4>Keterkaitan</h4>
<p>Kurva Bézier dapat dipakai sebagai pilihan representasi lain untuk garis lengkung, tetapi proyek utama ini hanya menggambar ruas poligon. Pomax (2023) merupakan rujukan pengantar untuk definisi dan sifat kurva Bézier; kurva tersebut tidak diperlukan untuk memperoleh pola poligon yang sedang dibangun.</p>
<h4>Kesalahan umum</h4>
<p>Skala horizontal dan vertikal yang dihitung terpisah dapat mengubah lingkaran menjadi elips. Lupa membalik sumbu $y$ dapat mencerminkan orientasi gambar, sedangkan lupa margin dapat memotong ujung garis di tepi kanvas. Uji transformasi pada titik sudut kotak dunia sebelum menggambar seluruh pola.</p>
</details>

<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Hasil diperiksa lewat invarian, perhitungan jumlah objek, dan uji kasus kecil, bukan hanya berdasarkan tampilan yang tampak meyakinkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan kesalahan pada koordinat, indeks, penutupan poligon, atau transformasi layar dengan kondisi yang dapat diuji otomatis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji jumlah titik dan ruas: keduanya harus sama dengan $mn$.</li>
<li>Untuk tiap ruas, pastikan titik awal dan akhir berasal dari cincin yang sama dan indeks akhirnya sesuai aturan siklik.</li>
<li>Periksa jarak setiap titik dari pusat: jarak pada cincin ke-$j$ harus $r_j$.</li>
<li>Periksa jarak antartitik bertetangga pada cincin yang sama; semua sisi poligon beraturan harus sama panjang secara matematis.</li>
<li>Uji kasus terkecil yang sah dan kasus parameter yang tidak sah.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jarak Euclidean dua titik $A=(x_1,y_1)$ dan $B=(x_2,y_2)$ ialah $|AB|=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$. Toleransi numerik $\varepsilon&gt;0$ dipakai untuk membandingkan bilangan riil hasil komputasi: nilai $a$ dianggap sama dengan $b$ bila $|a-b|\leq\varepsilon$. Toleransi harus ditentukan sesuai skala koordinat dan ketelitian implementasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap $P_{j,i}$, uji $||P_{j,i}-C|-r_j|\leq\varepsilon$. Panjang sisi teoretis poligon beraturan ialah $\ell_j=2r_j\sin(\pi/n)$, sehingga uji $||P_{j,i}P_{j,(i+1)\bmod n}|-\ell_j|\leq\varepsilon$. Selanjutnya, periksa jumlah data, indeks yang valid, dan batas koordinat layar. Pengujian langsung atas semua titik dan ruas memerlukan $O(mn)$ waktu; pengujian ini memeriksa sifat lokal dan jumlah keluaran, bukan membuktikan semua kemungkinan kesalahan program mustahil terjadi.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Untuk satu persegi dengan $r=1$, $n=4$, $C=(0,0)$, dan $\phi=0$, titiknya $(1,0),(0,1),(-1,0),(0,-1)$. Jarak tiap titik ke pusat adalah 1. Panjang sisi pertama ialah $\sqrt{(0-1)^2+(1-0)^2}=\sqrt2$; rumus memberi $2(1)\sin(\pi/4)=\sqrt2$. Sisi penutup dari $(0,-1)$ ke $(1,0)$ juga panjang $\sqrt2$. Uji jumlah memberi 4 titik dan 4 ruas, sehingga seluruh pemeriksaan ini konsisten.</li>
<li><strong>Latihan 1:</strong> Untuk segi enam berjari-jari 2, hitung panjang sisi teoretisnya dan tuliskan satu uji numerik dengan toleransi $\varepsilon=10^{-6}$.</li>
<li><strong>Latihan 2:</strong> Ubah indeks ruas terakhir agar mengarah ke titik $n$ pada cincin yang sama. Jelaskan pemeriksaan rentang indeks yang akan mendeteksi kesalahan tersebut.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Uji ini memeriksa konsistensi konstruksi dan gambar, bukan ketepatan seluruh fungsi trigonometri pada semua platform. Efek garis tebal, piksel, dan pembulatan layar dapat membuat jarak piksel tidak sama persis dengan jarak koordinat dunia. (Rujukan utama: de Berg et al. (2008); Pomax (2023)).</p>
<h4>Keterkaitan</h4>
<p>Orientasi, jarak, dan hubungan antarsegmen merupakan contoh predikat geometris yang membantu memeriksa struktur objek. de Berg et al. (2008) dan Mount (2007) menyediakan konteks algoritme geometri; pada proyek ini pemeriksaan dibatasi pada invarian sederhana yang langsung mengikuti definisi pola.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai kesamaan bilangan riil secara persis setelah operasi trigonometri. Jangan hanya memeriksa jumlah titik, karena jumlah yang benar tidak menjamin koordinat atau koneksi ruas benar. Pastikan juga ruas terakhir pada setiap cincin menutup ke titik pertama, bukan ke titik cincin berikutnya.</p>
</details>

<details>
<summary><h3>E. Menaksir waktu proses</h3></summary>
<p><strong>Catatan:</strong> Estimasi waktu diturunkan dari banyaknya objek dan pengukuran sederhana, dengan memisahkan biaya algoritme dari biaya menggambar pada perangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkirakan bagaimana waktu dan ruang berubah saat jumlah cincin atau titik sudut bertambah, serta membuat perkiraan berbasis pengukuran yang dapat diulang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jumlah titik ialah $V=mn$ dan jumlah ruas ialah $E=mn$ untuk pola proyek.</li>
<li>Pembentukan koordinat dan koneksi memerlukan waktu $O(mn)$; penyimpanan daftar titik dan ruas memerlukan ruang $O(mn)$.</li>
<li>Jika banyaknya objek dilipatgandakan dengan menggandakan $m$ atau $n$, ukuran keluaran berubah sebanding; penggandaan keduanya menghasilkan sekitar empat kali objek.</li>
<li>Waktu rasterisasi tidak hanya ditentukan jumlah ruas, tetapi juga resolusi kanvas, ketebalan garis, dan implementasi pustaka.</li>
<li>Pengukuran harus mengulang beberapa kali dengan masukan sama dan melaporkan cara merangkum hasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $T(m,n)$ adalah waktu untuk membentuk pola berparameter $m,n$, tanpa memasukkan waktu antarmuka. Model sederhana untuk implementasi yang didominasi pembentukan objek ialah $T(m,n)\approx a+bmn$, dengan $a$ sebagai biaya tetap dan $b$ sebagai biaya rata-rata per objek. Model ini merupakan pendekatan empiris, bukan jaminan waktu persis; biaya menggambar dapat ditulis terpisah sebagai $R(m,n,W,H)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung lebih dahulu $N=mn$, jumlah titik, dan $N$ ruas. Ukur waktu pada beberapa ukuran masukan menggunakan lingkungan, ukuran kanvas, dan prosedur yang sama; catat median waktu agar satu jeda sesaat tidak mendominasi. Bila ukuran masukan berubah dari $(m,n)$ menjadi $(\alpha m,\beta n)$, jumlah objek berubah menjadi $\alpha\beta mn$. Secara asimtotik, pembentukan serta penyimpanan adalah $O(mn)$, tetapi waktu nyata jangan diprediksi dari notasi saja: ukur kembali saat pustaka, perangkat, atau resolusi berubah.</p>
<h4>Contoh &amp; latihan</h4>
<ul>
<li><strong>Contoh terhitung:</strong> Pola dengan $m=10,n=20$ menghasilkan $N=200$ titik dan 200 ruas. Jika kedua parameter digandakan, $m=20,n=40$, maka $N=800$ untuk masing-masing jenis objek, yaitu empat kali keluaran awal. Andaikan pengukuran lokal memberi 2 ms untuk 200 titik dan ruas serta biaya tetap diabaikan, model proporsional memperkirakan sekitar $4\cdot2=8$ ms untuk 800 objek. Nilai 8 ms adalah ekstrapolasi dari asumsi tersebut, bukan hasil universal; ukur implementasi sebenarnya untuk memverifikasinya.</li>
<li><strong>Latihan 1:</strong> Hitung jumlah titik dan ruas ketika $m=25,n=12$. Bandingkan dengan $m=50,n=12$ dan nyatakan faktor pertambahan keluaran.</li>
<li><strong>Latihan 2:</strong> Rancang tabel pengukuran untuk tiga pasangan $(m,n)$ dengan hasil minimal lima pengulangan per pasangan. Tentukan statistik ringkas yang akan dilaporkan serta variabel yang harus dijaga tetap.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Analisis ini tidak memberikan batas waktu nyata untuk mesin tertentu dan tidak memodelkan optimasi GPU, penggabungan ruas, atau biaya penyegaran antarmuka. Kompleksitas $O(mn)$ menjelaskan pertumbuhan jumlah kerja konstruksi, bukan jumlah detik yang dijamin. (Rujukan utama: de Berg et al. (2008); Pomax (2023)).</p>
<h4>Keterkaitan</h4>
<p>Analisis kompleksitas melengkapi perancangan dan pengujian: ukuran keluaran diketahui dari model pola, sehingga estimasi dapat dibandingkan dengan hasil pengukuran. Pendekatan ini sejalan dengan perhatian umum literatur algoritme geometri terhadap ukuran masukan dan biaya operasi, antara lain de Berg et al. (2008), Mount (2007), dan O'Rourke (2011).</p>
<h4>Kesalahan umum</h4>
<p>Hindari menyimpulkan bahwa semua gambar dengan 200 ruas akan memerlukan waktu sama, karena resolusi dan perangkat dapat berbeda. Jangan mengukur satu kali saja, memasukkan waktu pembukaan program tanpa menyatakannya, atau membandingkan ukuran masukan dengan resolusi kanvas yang berubah bersamaan.</p>
</details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>de Berg, M., Cheong, O., van Kreveld, M., &amp; Overmars, M. (2008). <em>Computational Geometry: Algorithms and Applications</em> (3rd ed.). Berlin: Springer. <a href="https://books.google.com/books/about/Computational_Geometry.html?hl=id&amp;id=9nhHUZpKzeEC">https://books.google.com/books/about/Computational_Geometry.html?hl=id&amp;id=9nhHUZpKzeEC</a></li>
  <li>Mount, D. M. (2007). <em>CMSC 754: Computational Geometry Lecture Notes</em>. University of Maryland. <a href="https://graphics.stanford.edu/courses/cs268-09-winter/manuals/davidmount-754lects.pdf">https://graphics.stanford.edu/courses/cs268-09-winter/manuals/davidmount-754lects.pdf</a></li>
  <li>O'Rourke, J. (2011). <em>Discrete and Computational Geometry</em>. Princeton University Press.</li>
  <li>Pomax (Kamermans, M.). (2023). <em>A Primer on Bézier Curves</em>. <a href="https://pomax.github.io/bezierinfo/">https://pomax.github.io/bezierinfo/</a></li>
</ul>
