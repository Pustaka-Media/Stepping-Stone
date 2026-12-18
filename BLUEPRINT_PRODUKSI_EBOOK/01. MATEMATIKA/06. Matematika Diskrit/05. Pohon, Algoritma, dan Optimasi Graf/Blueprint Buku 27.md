<h1>Lintasan Terpendek: Dijkstra dan Jarak Graf</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA | Cabang: Matematika Diskrit | Rumpun: 05. Pohon, Algoritma, dan Optimasi Graf | Berkas: <code>Blueprint Buku 27.md</code> | Cakupan: 18 Bab, 94 Subbab.</p>

<p><strong>Batas Cakupan:</strong> jarak lintasan terpendek antarsimpul, metrik jarak graf tak berbobot dan berbobot taknegatif, formulasi dan bukti kebenaran algoritme Dijkstra, pelacakan tabel manual, rekonstruksi pohon lintasan terpendek (SPT), graf berarah dan multigraf, struktur data serta kompleksitas waktu, batas berlakunya Dijkstra terhadap bobot negatif, variasi kueri jarak, pemodelan transportasi dan jaringan komunikasi, serta kajian kasus terpadu. Pohon perentang minimum (Kruskal dan Prim) menjadi cakupan Buku 26; penelusuran graf BFS dan DFS secara penuh menjadi cakupan Buku 28; masalah tukang pos (Chinese Postman) dan pedagang keliling (TSP) menjadi cakupan Buku 29.</p>

<h2>Daftar Bab Buku 27</h2>

<details>
<summary><h2>Bab 1: Ruang Lingkup dan Gagasan Jarak Graf</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan fondasi konseptual jarak berbobot dalam graf, membedakan jenis rangkaian simpul, merumuskan ketidaksamaan segitiga, serta memperkenalkan graf acuan 6 simpul yang digunakan secara terukur pada bab-bab awal.</p>

  <details>
  <summary><h3>A. Pemodelan jaringan sebagai graf berbobot</h3></summary>

  <p><strong>Catatan:</strong> Memetakan objek diskret beserta biaya koneksi taknegatif ke dalam model graf berbobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan daftar lokasi, sambungan, dan tarif atau waktu tempuh ke dalam tupel graf berbobot beserta domain fungsi bobotnya.</p>
  <h4>Poin bahasan</h4><p>Identifikasi himpunan simpul dan sisi; penetapan fungsi bobot taknegatif pada setiap sisi; perbedaan biaya simetris dan asimetris; penyimpanan graf menggunakan daftar ketetanggaan versus matriks bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berbobot ditulis sebagai $G = (V, E, w)$ dengan $V$ himpunan simpul berhingga, $E$ himpunan sisi, dan fungsi bobot $w: E \to [0, \infty)$ sebagaimana dirumuskan dalam Ahuja, Magnanti, &amp; Orlin (1993). Untuk graf berarah, sisi ditulis sebagai pasangan terurut $(u, v) \in E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan setiap persimpangan atau simpul jaringan ke elemen $V$. 2) Petakan setiap koridor atau tautan ke $E$ dengan arah yang sesuai. 3) Tetapkan satuan tunggal pada seluruh nilai $w(e)$, misalnya kilometer atau menit, lalu pastikan $w(e) \ge 0$ sebelum memilih metode jarak Dijkstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan depot $A$ terhubung ke $B$ (12 menit), $A$ ke $C$ (9 menit), dan $B$ ke $C$ (4 menit). Dalam representasi daftar ketetanggaan tak berarah, $A$ menyimpan $(B,12)$ dan $(C,9)$. Latihan: ubah data 4 halte kota dengan waktu tempuh satu arah menjadi daftar busur terurut dan matriks bobot $4\times 4$ dengan simbol $\infty$ untuk pasangan tanpa busur langsung.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyusunan model graf statis berbobot taknegatif. Bobot berubah menurut waktu (time-dependent routing) dan model stokastik berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan representasi data untuk Bab 2 tentang jarak tak berbobot dan Bab 4 saat algoritme Dijkstra membaca bobot sisi (Cormen dkk., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan jarak (meter) dan waktu (menit) dalam satu kolom bobot tanpa konversi terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Jalan, jejak, lintasan, dan siklus</h3></summary>

  <p><strong>Catatan:</strong> Membedakan struktur urutan simpul agar definisi jarak hanya meminimumkan lintasan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan suatu urutan simpul sebagai jalan, jejak, lintasan sederhana, atau siklus serta menunjukkan alasan lintasan terpendek berbobot taknegatif selalu dapat dipilih sederhana.</p>
  <h4>Poin bahasan</h4><p>Syarat pengulangan simpul dan sisi; panjang jumlah sisi versus bobot total jalan; penghilangan siklus taknegatif untuk memperpendek jalan; kasus khusus siklus berbobot nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Diestel (2017) dan Bondy &amp; Murty (2008), jalan (*walk*) adalah barisan $v_0, e_1, v_1, \dots, e_k, v_k$ dengan $e_i$ menghubungkan $v_{i-1}$ dan $v_i$; jejak (*trail*) melarang pengulangan sisi; lintasan (*path*) melarang pengulangan simpul; siklus (*cycle*) memiliki $v_0 = v_k$ dengan $k \ge 3$ untuk graf sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyederhanakan jalan berbobot taknegatif $W$ dari $s$ ke $t$: cari simpul $x$ yang muncul lebih dari sekali pada $W$, lalu hapus segmen antara kemunculan pertama dan terakhir $x$. Karena $w(e) \ge 0$, bobot total jalan baru memenuhi $w(W') \le w(W)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan sisi $s\text{-}a$ (3), $a\text{-}b$ (2), $b\text{-}a$ (2), $a\text{-}t$ (4), jalan $s\text{-}a\text{-}b\text{-}a\text{-}t$ berbobot $11$. Menghapus siklus $a\text{-}b\text{-}a$ berbobot $4$ menghasilkan lintasan sederhana $s\text{-}a\text{-}t$ berbobot $7$. Latihan: klasifikasikan 3 barisan simpul pada graf persegi dengan satu diagonal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah lintasan Euler atau siklus Hamilton yang menggunakan seluruh sisi atau simpul; bahasan itu menjadi wilayah Buku 29.</p>
  <h4>Keterkaitan</h4><p>Memerlukan pemahaman dasar graf dari Buku 21–22 dan dipakai langsung pada bukti kebenaran Dijkstra di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap jalan dari $s$ ke $t$ dengan lintasan sederhana padahal pengulangan simpul dapat terjadi saat siklus berbobot nol muncul.</p>
  </details>

  <details>
  <summary><h3>C. Definisi jarak bobot minimum antarsimpul</h3></summary>

  <p><strong>Catatan:</strong> Mengunci definisi formal jarak graf sebagai infimum bobot semua lintasan dari sumber ke tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis definisi jarak $d_G(u,v)$ untuk graf terhubung maupun tak terhubung serta menghitung nilainya secara langsung pada graf berukuran kecil.</p>
  <h4>Poin bahasan</h4><p>Jarak dari simpul ke dirinya sendiri bernilai nol; konvensi takhingga bila tidak ada lintasan; perbedaan antara jarak garis lurus dan jarak graf; pengaruh pembobotan pada lintasan pemenang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $u, v \in V$ dalam $G=(V,E,w)$ dengan $w: E \to [0,\infty)$, jarak lintasan terpendek didefinisikan sebagai $\delta(u,v) = \min \{ w(P) : P \text{ lintasan } u\text{-}v \}$ bila ada lintasan, $\delta(u,u)=0$, dan $\delta(u,v)=\infty$ bila $v$ tak terjangkau dari $u$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan manual pada graf kecil: 1) Daftarkan semua lintasan sederhana dari $u$ ke $v$. 2) Jumlahkan bobot tiap lintasan. 3) Ambil nilai terkecil sebagai $\delta(u,v)$. 4) Tandai semua lintasan yang mencapai nilai minimum tersebut bila terdapat seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga berbobot $u\text{-}v$ (10), $u\text{-}x$ (3), $x\text{-}v$ (4), dua lintasan sederhana adalah $u\text{-}v$ (10) dan $u\text{-}x\text{-}v$ (7), sehingga $\delta(u,v)=7$ walau ada sisi langsung. Latihan: hitung $\delta(A,D)$ pada graf 4 simpul dengan 5 sisi taknegatif melalui enumerasi lintasan.</p>
  <h4>Batas Cakupan</h4><p>Enumerasi penuh hanya dipakai sebagai pengantar definisi pada graf sangat kecil (hingga 5 simpul); metode algoritmik efisien dibahas mulai Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan definisi utama bagi metrik eksentrisitas di Bab 2 serta invarian relaksasi di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa sisi langsung antara dua simpul selalu menghasilkan jarak paling pendek.</p>
  </details>

  <details>
  <summary><h3>D. Ketidaksamaan segitiga pada jarak graf</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa jarak graf selalu mematuhi sifat subaditivitas terhadap simpul perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketidaksamaan segitiga untuk jarak graf berbobot taknegatif dan memanfaatkannya untuk menolak klaim jarak yang mustahil.</p>
  <h4>Poin bahasan</h4><p>Gabungan dua lintasan terpendek menghasilkan jalan yang valid; kesamaan terjadi tepat saat simpul perantara berada di suatu lintasan terpendek; berlaku untuk graf berarah maupun tak berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $s, u, v \in V$ berlaku $\delta(s, v) \le \delta(s, u) + \delta(u, v)$ (Cormen dkk., 2022). Jika $w(u,v)$ adalah bobot sisi langsung $(u,v) \in E$, maka secara khusus $\delta(s, v) \le \delta(s, u) + w(u, v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ringkas: ambil lintasan terpendek $P_1$ dari $s$ ke $u$ dan $P_2$ dari $u$ ke $v$. Rangkaian $P_1 \circ P_2$ adalah jalan $s\text{-}v$ berbobot $\delta(s,u)+\delta(u,v)$. Karena $\delta(s,v)$ adalah bobot minimum seluruh jalan $s\text{-}v$, maka $\delta(s,v) \le w(P_1 \circ P_2) = \delta(s,u) + \delta(u,v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\delta(s,u)=6$ dan ada busur $(u,v)$ berbobot $5$, maka klaim $\delta(s,v)=13$ pasti keliru karena melanggar $\delta(s,v) \le 6 + 5 = 11$. Latihan: diberikan 4 jarak awal dan 2 bobot sisi baru, tandai pasangan jarak yang melanggar ketidaksamaan segitiga.</p>
  <h4>Batas Cakupan</h4><p>Ketidaksamaan ini tidak menjamin kesamaan berlaku dua arah pada graf berarah karena $\delta(u,v)$ dapat berbeda dari $\delta(v,u)$.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung sebagai landasan operasi relaksasi sisi pada Bab 3 dan verifikasi dualitas tabel pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\delta(s,v) = \delta(s,u) + w(u,v)$ selalu bernilai sama tanpa memeriksa apakah $u$ benar berada pada jalur optimal.</p>
  </details>

  <details>
  <summary><h3>E. Menetapkan graf acuan dan konvensi notasi buku</h3></summary>

  <p><strong>Catatan:</strong> Menyelaraskan seluruh lambang simpul, sisi, himpunan terfinalisasi, dan estimasi jarak di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenali graf acuan $G_6$ serta konvensi penulisan $d[v]$, $\pi[v]$, $S$, dan $Q$ sehingga tidak keliru membaca tabel pada bab-bab berikutnya.</p>
  <h4>Poin bahasan</h4><p>Arti lambang $n=|V|$ dan $m=|E|$; perbedaan antara estimasi sementara $d[v]$ dan jarak sejati $\delta(s,v)$; penandaan simpul sumber $s$; penyajian daftar sisi terurut.</p>
  <h4>Definisi &amp; notasi</h4><p>Sesuai notasi standar Rosen (2019) dan Cormen dkk. (2022), $d[v]$ menyatakan batas atas jarak saat ini, $\delta(s,v)$ menyatakan jarak terpendek sejati, $\pi[v]$ menyatakan simpul pendahulu pada pohon sementara, $S$ himpunan simpul terfinalisasi, dan $Q = V \setminus S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum melacak suatu graf: 1) Tulis $n$ dan $m$. 2) Urutkan nama simpul secara alfabetis untuk menstabilkan pemecahan seri (*tie-breaking*). 3) Tetapkan nilai awal $d[s]=0$, $d[v]=\infty$ untuk $v\ne s$, dan $\pi[v]=\text{NIL}$ untuk semua $v \in V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf acuan $G_6$ memiliki $V=\{A,B,C,D,E,F\}$ dan sisi tak berarah: $AB(4), AC(2), BC(1), BD(5), CD(8), CE(10), DE(2), DF(6), EF(3)$. Latihan: hitung derajat tiap simpul $G_6$ dan pastikan jumlah derajat sama dengan $2m = 18$.</p>
  <h4>Batas Cakupan</h4><p>Graf $G_6$ hanya dipakai sebagai contoh pembuka yang bersih; bab lanjutan memakai graf yang berbeda agar pembaca tidak menghafal angka tunggal.</p>
  <h4>Keterkaitan</h4><p>Notasi ini dipertahankan konsisten dari Bab 3 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur simbol $d[v]$ (estimasi berjalan) dengan $\delta(s,v)$ (nilai optimal akhir) di tengah iterasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Jarak pada Graf Tak Berbobot dan Metrik Graf</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas jarak graf ketika setiap sisi berbobot satu satuan untuk membangun intuisi radius, diameter, pusat graf, dan ruang metrik diskret sebelum beralih ke bobot umum.</p>

  <details>
  <summary><h3>A. Jarak sebagai jumlah sisi minimum</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kasus khusus fungsi bobot konstan satu satuan untuk setiap sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak hop antarsimpul serta membedakan panjang hop terhadap panjang geometris pada diagram graf.</p>
  <h4>Poin bahasan</h4><p>Kasus khusus $w(e)=1$ untuk setiap $e \in E$; ketergantungan pada posisi gambar versus konektivitas; efek penambahan satu sisi pintas (*shortcut*); sifat jarak bernilai bilangan bulat taknegatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf tak berbobot $G=(V,E)$, jarak $d_G(u,v)$ adalah jumlah sisi minimum pada lintasan dari $u$ ke $v$ (Diestel, 2017; Rosen, 2019). Secara ekuivalen, ini merupakan kasus khusus $\delta(u,v)$ dengan $w(e)=1$ untuk seluruh $e\in E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengelompokan jarak dari $s$: tetapkan lapis $L_0 = \{s\}$, lapis $L_1$ berisi tetangga langsung $s$, dan secara induktif $L_{k+1}$ berisi simpul bertetangga dengan $L_k$ yang belum pernah muncul di lapis sebelumnya. Setiap simpul pada $L_k$ memiliki jarak $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lintasan $P_5$ ($v_1\text{-}v_2\text{-}v_3\text{-}v_4\text{-}v_5$), $d(v_1,v_5)=4$. Menambahkan satu sisi pintas $v_1\text{-}v_4$ menurunkan $d(v_1,v_5)$ menjadi $2$ melalui $v_1\text{-}v_4\text{-}v_5$. Latihan: hitung seluruh jarak dari simpul $v_1$ pada graf siklus $C_6$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan algoritme penelusuran antrean BFS secara penuh bukan milik buku ini dan dibahas khusus pada Buku 28; bab ini memfokuskan sifat jaraknya.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 22 tentang representasi graf dengan Bab 3 tentang bobot umum taknegatif.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak berdasarkan panjang garis gambar pada kertas, bukan banyaknya sisi yang dilalui.</p>
  </details>

  <details>
  <summary><h3>B. Eksentrisitas dan radius graf</h3></summary>

  <p><strong>Catatan:</strong> Mengukur jarak terjauh dari satu simpul tertentu dan nilai minimumnya di seluruh graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun vektor eksentrisitas setiap simpul pada graf terhubung serta menentukan radius grafnya.</p>
  <h4>Poin bahasan</h4><p>Definisi jarak terjauh dari satu simpul; mengapa graf harus terhubung agar eksentrisitas berhingga; interpretasi lokasi fasilitas paling dekat ke simpul terjauh; pengaruh satu simpul daun terpencil.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Diestel (2017) dan Bondy &amp; Murty (2008), eksentrisitas simpul $v$ adalah $e(v) = \max_{u \in V} d(v,u)$, sedangkan radius graf adalah $\operatorname{rad}(G) = \min_{v \in V} e(v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun matriks jarak $D$ berukuran $n\times n$ dengan entri $D_{ij} = d(v_i, v_j)$. 2) Ambil nilai maksimum pada setiap baris $i$ sebagai $e(v_i)$. 3) Ambil nilai minimum dari seluruh $e(v_i)$ sebagai $\operatorname{rad}(G)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf bintang $K_{1,4}$ dengan pusat $c$ dan daun $l_1..l_4$, $e(c)=1$ sedangkan $e(l_i)=2$, sehingga $\operatorname{rad}(K_{1,4})=1$. Latihan: hitung eksentrisitas tiap simpul dan radius graf lintasan $P_6$ serta graf siklus $C_7$.</p>
  <h4>Batas Cakupan</h4><p>Untuk graf tak terhubung, eksentrisitas setiap simpul bernilai $\infty$; definisi radius di bab ini dibatasi pada graf terhubung.</p>
  <h4>Keterkaitan</h4><p>Diperlukan pada subbab 2C untuk batas diameter serta pada Bab 17 untuk pemilihan lokasi gudang pusat.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata jarak baris sebagai pengganti nilai maksimum saat menghitung eksentrisitas.</p>
  </details>

  <details>
  <summary><h3>C. Diameter graf dan hubungan dengan radius</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan jarak terpendek terbesar di antara semua pasangan simpul dan ketaksamaan klasiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung diameter suatu graf serta membuktikan batas ganda $\operatorname{rad}(G) \le \operatorname{diam}(G) \le 2\operatorname{rad}(G)$.</p>
  <h4>Poin bahasan</h4><p>Diameter sebagai batas atas keterjangkauan maksimum; pasangan simpul penentu diameter; contoh graf dengan $\operatorname{diam}=\operatorname{rad}$ (graf lengkap/siklus) dan contoh dengan $\operatorname{diam}=2\operatorname{rad}$ (bintang/lintasan genap).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter graf terhubung adalah $\operatorname{diam}(G) = \max_{u,v \in V} d(u,v) = \max_{v \in V} e(v)$ (Bondy &amp; Murty, 2008). Relasi fundamentalnya adalah $\operatorname{rad}(G) \le \operatorname{diam}(G) \le 2\operatorname{rad}(G)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti batas atas: pilih simpul pusat $c$ sehingga $e(c)=\operatorname{rad}(G)$. Untuk sembarang $u, v \in V$, ketidaksamaan segitiga memberi $d(u,v) \le d(u,c) + d(c,v) \le e(c)+e(c) = 2\operatorname{rad}(G)$. Ambil maksimum terhadap semua pasangan $(u,v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf roda $W_5$ (siklus luar 4 simpul plus satu pusat), $\operatorname{rad}(W_5)=1$ dan $\operatorname{diam}(W_5)=2$, tepat memenuhi batas atas $2\times 1$. Pada graf lengkap $K_5$, $\operatorname{rad}(K_5)=\operatorname{diam}(K_5)=1$. Latihan: konstruksi graf 6 simpul dengan $\operatorname{rad}=2$ dan $\operatorname{diam}=3$.</p>
  <h4>Batas Cakupan</h4><p>Menghindari klaim lintasan terpanjang dalam graf (*longest path*), sebab diameter memaksimumkan jarak *terpendek* antarpasangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman eksentrisitas pada 2B dan menjadi dasar kajian graf pohon pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan diameter graf sebagai panjang lintasan sederhana terpanjang, misalnya mengira $\operatorname{diam}(C_6)=5$ padahal nilainya $3$.</p>
  </details>

  <details>
  <summary><h3>D. Pusat graf dan simpul perifer</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan simpul berdasarkan posisinya pada spektrum eksentrisitas graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan seluruh simpul pusat dan simpul perifer pada graf tak berbobot serta menafsirkan maknanya pada jaringan komunikasi.</p>
  <h4>Poin bahasan</h4><p>Himpunan pusat (*center*) dengan eksentrisitas minimum; himpunan perifer (*periphery*) dengan eksentrisitas maksimum; jumlah pusat pada graf pohon selalu satu atau dua simpul (teorema Jordan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat graf adalah $Z(G) = \{v \in V : e(v) = \operatorname{rad}(G)\}$, dan himpunan simpul perifer adalah $\operatorname{Per}(G) = \{v \in V : e(v) = \operatorname{diam}(G)\}$ (Diestel, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menemukan $Z(G)$ dan $\operatorname{Per}(G)$: 1) Hitung vektor $(e(v))_{v\in V}$. 2) Identifikasi nilai terkecil $r$ dan kumpulkan semua $v$ dengan $e(v)=r$. 3) Identifikasi nilai terbesar $D$ dan kumpulkan semua $v$ dengan $e(v)=D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan $P_4$ ($v_1\text{-}v_2\text{-}v_3\text{-}v_4$), eksentrisitasnya $(3,2,2,3)$ sehingga $Z(P_4)=\{v_2,v_3\}$ dan $\operatorname{Per}(P_4)=\{v_1,v_4\}$. Latihan: tentukan pusat dan perifer pada graf pohon dengan 7 simpul hasil pelepasan daun berulang.</p>
  <h4>Batas Cakupan</h4><p>Konsep *centroid* (berdasarkan ukuran subpohon terbesar) tidak dibahas di bab ini dan berada pada ranah struktur pohon khusus.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan optimasi minimax lokasi fasilitas di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap graf memiliki pusat tunggal, padahal siklus $C_n$ menjadikan seluruh $n$ simpulnya sebagai pusat.</p>
  </details>

  <details>
  <summary><h3>E. Sifat ruang metrik pada jarak graf tak berarah</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi aksioma metrik klasik pada pasangan himpunan simpul dan fungsi jarak graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketiga aksioma metrik pada graf tak berarah terhubung dan menjelaskan aksioma mana yang gugur pada graf berarah.</p>
  <h4>Poin bahasan</h4><p>Aksioma ketaknegatifan dan identitas tak terbedakan; simetri $d(u,v)=d(v,u)$ pada graf tak berarah; ketidaksamaan segitiga; kegagalan simetri pada graf berarah (kuasimetrik).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Bondy &amp; Murty (2008), untuk graf tak berarah terhubung $G$, pasangan $(V, d_G)$ adalah ruang metrik karena memenuhi: (1) $d(u,v)\ge 0$ dan $d(u,v)=0\iff u=v$; (2) $d(u,v)=d(v,u)$; (3) $d(u,v)\le d(u,x)+d(x,v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji satu per satu aksioma: untuk (1) periksa apakah ada sisi berbobot nol bila masuk ke kasus berbobot (bobot nol merusak syarat $d(u,v)=0\Rightarrow u=v$ menjadi *pseudometrik*); untuk (2) periksa ketakberarahan sisi; untuk (3) gunakan argumen penyambungan jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf berarah dengan busur $a\to b$ (1) dan $b\to c\to a$ (1,1), $d(a,b)=1$ tetapi $d(b,a)=2$, sehingga aksioma simetri gugur. Latihan: tunjukkan bahwa graf tak berarah berbobot positif $w(e)\gt 0$ tetap membentuk ruang metrik sejati.</p>
  <h4>Batas Cakupan</h4><p>Teori ruang metrik kontinu (kekompakan, kelengkapan Cauchy) tidak relevan dan dikecualikan dari buku diskret ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari jarak tak berbobot ke analisis graf berbobot umum dan graf berarah di Bab 3 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan sifat simetri $d(u,v)=d(v,u)$ pada graf berarah saat menyederhanakan tabel jarak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Formulasi Masalah Lintasan Terpendek Sumber Tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan persoalan sumber tunggal (*single-source shortest paths*), menjelaskan substruktur optimal, mekanisme relaksasi tepi, serta membedakan pohon lintasan terpendek dari pohon perentang minimum.</p>

  <details>
  <summary><h3>A. Substruktur optimal lintasan terpendek</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap sublintasan dari lintasan terpendek juga merupakan lintasan terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat substruktur optimal menggunakan argumen potong-dan-tempel (*cut-and-paste*) sebagai prasyarat pemrograman dinamis maupun greedy.</p>
  <h4>Poin bahasan</h4><p>Penguraian lintasan $s \leadsto x \leadsto y \leadsto t$; alasan kontradiksi jika sublintasan bisa dipersingkat; berlakunya sifat pada bobot taknegatif (maupun negatif tanpa siklus negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Cormen dkk. (2022) dan Dijkstra (1959), bila $P = (v_0, v_1, \dots, v_k)$ adalah lintasan terpendek dari $v_0$ ke $v_k$, maka untuk setiap $0 \le i \le j \le k$, sublintasan $P_{ij} = (v_i, \dots, v_j)$ merupakan lintasan terpendek dari $v_i$ ke $v_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti *cut-and-paste*: tulis $w(P)=w(P_{0i})+w(P_{ij})+w(P_{jk})$. Andai ada lintasan $P'_{ij}$ dari $v_i$ ke $v_j$ dengan $w(P'_{ij}) \lt  w(P_{ij})$, maka jalan $P_{0i}\circ P'_{ij}\circ P_{jk}$ menghubungkan $v_0$ ke $v_k$ dengan bobot ketat lebih kecil dari $w(P)$, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lintasan terpendek $A\to C\to D\to F$ berbobot $15$ dengan $A\to C(2)$, $C\to D(7)$, dan $D\to F(6)$, maka tidak mungkin ada lintasan $C\leadsto F$ berbobot kurang dari $13$. Latihan: terapkan argumen yang sama untuk menunjukkan bahwa lintasan terpendek ke simpul yang melewati $D$ harus memakai sublintasan optimal ke $D$.</p>
  <h4>Batas Cakupan</h4><p>Sifat substruktur optimal tidak berlaku bagi masalah *lintasan sederhana terpanjang* karena penggabungan sublintasan bisa memunculkan siklus.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis utama untuk penetapan relaksasi tepi (3B) dan bukti kebenaran Dijkstra (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat ini otomatis berlaku pada masalah optimasi graf lain seperti *longest simple path*.</p>
  </details>

  <details>
  <summary><h3>B. Operasi relaksasi sisi dan sifat batas atas</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan operasi dasar pembaruan estimasi jarak dan simpul pendahulu pada sebuah busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan operasi relaksasi $\text{RELAX}(u,v,w)$ secara tepat dan membuktikan sifat batas atas $d[v]\ge \delta(s,v)$.</p>
  <h4>Poin bahasan</h4><p>Pengujian ketidaksamaan $d[v] \gt  d[u] + w(u,v)$; pembaruan simultan $d[v]$ dan $\pi[v]$; sifat monoton tak naik dari $d[v]$; sifat konvergensi bila urutan relaksasi sesuai lintasan terpendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam formulasi Ahuja dkk. (1993) dan Cormen dkk. (2022), operasi $\text{RELAX}(u,v,w)$ memeriksa: jika $d[v] \gt  d[u] + w(u,v)$, tetapkan $d[v] \leftarrow d[u] + w(u,v)$ dan $\pi[v] \leftarrow u$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $d[u] \lt  \infty$ sebelum menjumlahkan dengan $w(u,v)$ untuk menghindari operasi aritmetika takhingga semu. 2) Bandingkan $d[u] + w(u,v)$ terhadap $d[v]$. 3) Lakukan pembaruan hanya bila nilainya ketat lebih kecil agar $\pi[v]$ stabil tanpa siklus bobot nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $d[C]=2$, $d[D]=9$, dan sisi $(C,D)$ berbobot $5$. Karena $9 \gt  2+5=7$, relaksasi mengubah $d[D]\leftarrow 7$ dan $\pi[D]\leftarrow C$. Jika sisi kedua $(B,D)$ berbobot $3$ dengan $d[B]=4$, maka $7$ tidak diperbarui karena $4+3=7$ tidak ketat lebih kecil. Latihan: jalankan 5 relaksasi berurutan pada graf 4 simpul.</p>
  <h4>Batas Cakupan</h4><p>Bab ini membahas operasi relaksasi satu sisi secara terpisah; penjadwalan urutan pemilihan simpul $u$ adalah inti algoritme Dijkstra di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ketidaksamaan segitiga (1D) langsung ke langkah inti algoritme Dijkstra (4D).</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda $\ge$ alih-alih $\gt $ pada syarat relaksasi saat terdapat siklus berbobot nol sehingga pointer induk $\pi$ dapat berputar.</p>
  </details>

  <details>
  <summary><h3>C. Kondisi optimalitas tepi (label-setting vs label-correcting)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan syarat cukup bagi suatu vektor jarak $d[v]$ agar bernilai tepat sama dengan $\delta(s,v)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji seluruh sisi graf terhadap kondisi $d[v]\le d[u]+w(u,v)$ guna memverifikasi kebenaran tabel jarak akhir.</p>
  <h4>Poin bahasan</h4><p>Sifat *no-relaxable-edge*; keterjangkauan dari sumber $s$; perbedaan filosofis *label-setting* (satu kali kunci per simpul, seperti Dijkstra) versus *label-correcting* (label dapat berubah ulang, seperti Bellman-Ford).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema optimalitas (Ahuja dkk., 1993): bila $d[s]=0$, $d[v]$ adalah panjang suatu lintasan berarah dari $s$ ke $v$ (atau $\infty$), dan $d[v] \le d[u] + w(u,v)$ berlaku untuk setiap sisi $(u,v) \in E$, maka $d[v] = \delta(s,v)$ untuk seluruh $v \in V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara verifikasi pasca-eksekusi: 1) Cek $d[s]=0$. 2) Cek untuk setiap $v$ dengan $d[v]\lt \infty$ dan $v\ne s$, bahwa $d[v] = d[\pi[v]] + w(\pi[v], v)$. 3) Periksa semua $m$ sisi apakah ada yang melanggar $d[v] \le d[u] + w(u,v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika solusi akhir mengklaim $d[A]=0, d[B]=4, d[C]=2$ dan sisi $(C,B)$ berbobot $1$, uji $d[B] \le d[C]+w(C,B)$ gagal karena $4 \gt  2+1=3$. Berarti solusi tersebut belum optimal. Latihan: audit vektor jarak 5 simpul terhadap 7 sisi untuk menemukan sisi pelanggar.</p>
  <h4>Batas Cakupan</h4><p>Detail algoritme *label-correcting* (Bellman-Ford, deque) tidak diimplementasikan penuh; hanya disinggung sebagai pembanding paradigma pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat yang wajib dipakai pada setiap tabel latihan di Bab 6, Bab 16, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa sisi yang masuk ke pohon $\pi$ dan lupa memeriksa sisi non-pohon saat menguji optimalitas.</p>
  </details>

  <details>
  <summary><h3>D. Pohon lintasan terpendek (SPT)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan struktur pohon berakar di sumber $s$ yang memuat seluruh jarak optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun pohon lintasan terpendek dari vektor induk $\pi$ dan menghitung jumlah total sisinya pada graf terhubung.</p>
  <h4>Poin bahasan</h4><p>Subgraf pendahulu $G_\pi$; sifat asiklik saat seluruh bobot positif; akar $s$ tanpa induk; jumlah simpul terjangkau $k$ menghasilkan tepat $k-1$ sisi pada SPT.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgraf pendahulu didefinisikan sebagai $G_\pi = (V_\pi, E_\pi)$ dengan $V_\pi = \{v \in V : \pi[v]\ne\text{NIL}\} \cup \{s\}$ dan $E_\pi = \{(\pi[v], v) : v \in V_\pi \setminus \{s\}\}$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstruksi $G_\pi$: 1) Tempatkan sumber $s$ sebagai akar. 2) Untuk setiap simpul $v \ne s$ dengan $d[v]\lt \infty$, gambar busur dari $\pi[v]$ menuju $v$ berlabel $w(\pi[v], v)$. 3) Verifikasi tidak ada siklus dan setiap lintasan akar-ke-$v$ berjumlah tepat $d[v]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$ dengan sumber $A$, jika $d=[0,3,2,8,12,14]$ dan $\pi=[\text{NIL}, C, A, B, D, E]$ (dengan bobot sisi $AC(2), CB(1), BD(5), DE(2), EF(3)$ — perhatikan $d[E]=10$ dan $d[F]=13$ pada jalur $A\text{-}C\text{-}B\text{-}D\text{-}E\text{-}F$!), kita selalu memeriksa $d[v]=d[\pi[v]]+w$. Latihan: gambar pohon SPT lengkap untuk 5 simpul dari tabel $\pi$ yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pohon perentang berakar umum atau algoritma penelusuran pohon DFS/BFS yang menjadi milik Buku 28.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam Bab 7 untuk rekonstruksi jalur optimal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap SPT harus mencakup simpul yang tak terjangkau dari $s$.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan SPT (Dijkstra) dan MST (Prim/Kruskal)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan batas cakupan terhadap Buku 26 melalui contoh graf tempat kedua pohon berbeda total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara numerik bahwa pohon perentang minimum (MST) belum tentu memberikan lintasan terpendek dari sumber tertentu.</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif MST meminimumkan jumlah seluruh bobot sisi pohon; fungsi objektif SPT meminimumkan jarak dari sumber $s$ ke tiap simpul; contoh graf 4 simpul pembeda; kemiripan bentuk pseudokode Prim versus Dijkstra.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Rosen (2019) dan Cormen dkk. (2022), MST meminimumkan $\sum_{e\in T} w(e)$, sedangkan SPT berakar $s$ meminimumkan $\delta_T(s, v)$ untuk setiap $v\in V$ secara serentak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membedakan keduanya pada suatu graf: 1) Cari MST dengan total bobot minimum (merujuk Buku 26). 2) Hitung jarak dari sumber $s$ sepanjang MST. 3) Cari SPT dari $s$ dan bandingkan baik bobot total pohon maupun jarak ke setiap simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf 4 simpul dengan sisi $s\text{-}a(5), s\text{-}b(5), s\text{-}c(6), a\text{-}b(2), b\text{-}c(2)$ memiliki MST $\{a\text{-}b(2), b\text{-}c(2), s\text{-}a(5)\}$ berjumlah total $9$, tetapi jarak $s$ ke $c$ pada MST adalah $5+2+2=9$. Sebaliknya SPT dari $s$ memakai $\{s\text{-}a(5), s\text{-}b(5), s\text{-}c(6)\}$ berjumlah total $16$ namun memberi jarak $s$ ke $c$ hanya $6$. Latihan: buat graf 4 simpul lain tempat SPT dan MST sama persis.</p>
  <h4>Batas Cakupan</h4><p>Algoritme Kruskal dan Prim sendiri dibahas tuntas di Buku 26; subbab ini hanya mengunci perbedaan konsep agar tidak tertukar.</p>
  <h4>Keterkaitan</h4><p>Mengikat batas cakupan rumpun `05. Pohon, Algoritma, dan Optimasi Graf` antara Buku 26 dan Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kunci perbandingan Prim ($w(u,v)$) ketika seharusnya memakai kunci Dijkstra ($d[u]+w(u,v)$).</p>
  </details>

  <details>
  <summary><h3>F. Prasyarat urutan pemeriksaan relaksasi dan sifat konvergensi</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa setiap lintasan terpendek sepanjang k sisi dapat diselesaikan paling banyak dalam k gelombang relaksasi berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat konvergensi jalur (*path-relaxation property*) sebagai landasan bersama berbagai algoritme lintasan terpendek.</p>
  <h4>Poin bahasan</h4><p>Urutan sisi sepanjang lintasan optimal $P=(v_0,v_1,\dots,v_k)$; ketidaksamaan berantai setelah tiap relaksasi; mengapa urutan sisi lain boleh disisipkan di antara relaksasi $P$.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Cormen dkk. (2022), jika $P=(v_0,v_1,\dots,v_k)$ adalah lintasan terpendek dari $s=v_0$ ke $v_k$ dan sisi-sisi $(v_0,v_1), (v_1,v_2), \dots, (v_{k-1},v_k)$ direlaksasi secara berurutan (boleh diselingi sisi lain), maka sesudahnya berlaku $d[v_k]=\delta(s,v_k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti induksi pada indeks $i$: basis $i=0$ memiliki $d[v_0]=\delta(s,v_0)=0$. Jika sesudah $(v_{i-2},v_{i-1})$ berlaku $d[v_{i-1}]=\delta(s,v_{i-1})$, maka karena $d$ monoton tak naik, saat $(v_{i-1},v_i)$ direlaksasi kita peroleh $d[v_i] \le \delta(s,v_{i-1})+w(v_{i-1},v_i)=\delta(s,v_i)$, sehingga $d[v_i]=\delta(s,v_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan $A\to C(2)\to B(1)\to D(5)$, jika kita merelaksasi $(A,C)$, lalu $(C,D)$ sebagai pengganggu, lalu $(C,B)$, lalu $(B,D)$, nilai akhir $d[D]$ tetap pasti sama dengan $8$. Latihan: susun satu urutan 6 relaksasi yang memuat sub-urutan $(A,C),(C,B),(B,D)$ dan tunjukkan nilai $d$ pada tiap langkah.</p>
  <h4>Batas Cakupan</h4><p>Sifat konvergensi ini tidak memberi tahu cara mencari urutan optimal terlebih dahulu; Dijkstra menentukannya secara otomatis lewat ekstraksi minimum pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teoretis bagi urutan relaksasi yang dihasilkan oleh algoritme Dijkstra (Bab 4–5).</p>
  <h4>Kesalahan umum</h4><p>Mengira kehadiran relaksasi sisi lain di antara sisi-sisi jalur optimal akan merusak nilai $d[v_i]$ yang sudah optimal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Prinsip Kerja Algoritme Dijkstra</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme inti algoritme Dijkstra langkah demi langkah: partisi simpul, inisialisasi, seleksi greedy minimum, pembaruan tetangga, dan kondisi penghentian.</p>

  <details>
  <summary><h3>A. Partisi himpunan terfinalisasi S dan antrean Q</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peran dua himpunan simpul yang memisahkan jarak pasti dari jarak kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeskripsikan status keanggotaan setiap simpul pada himpunan $S$ dan $Q$ di sepanjang eksekusi algoritme.</p>
  <h4>Poin bahasan</h4><p>Awalnya $S=\emptyset$ dan $Q=V$; tiap iterasi memindahkan tepat satu simpul dari $Q$ ke $S$; simpul yang sudah masuk $S$ tidak pernah dikembalikan ke $Q$; invarian $|S|+|Q|=n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam formulasi asli Dijkstra (1959) dan Cormen dkk. (2022), himpunan $S \subseteq V$ berisi simpul dengan $d[u] = \delta(s,u)$ yang sudah final, sedangkan $Q = V \setminus S$ adalah antrean simpul yang masih menunggu pemilihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemeliharaan partisi: 1) Mulai dengan $S=\emptyset, Q=V$. 2) Setiap putaran ekstrak simpul $u \in Q$ berlabel $d[u]$ terkecil. 3) Tambahkan $u$ ke $S$ sehingga $|S|$ bertambah $1$. 4) Lakukan relaksasi hanya ke tetangga $v \in Q$ (atau seluruh tetangga keluar).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan 6 simpul $V=\{A,B,C,D,E,F\}$, setelah 3 iterasi $|S|=3$ dan $|Q|=3$. Semua simpul di $S$ dikunci nilainya sehingga tidak lagi diperiksa untuk pembaruan. Latihan: tuliskan kondisi $S$ dan $Q$ sesudah masing-masing ekstraksi pada graf bintang 5 simpul.</p>
  <h4>Batas Cakupan</h4><p>Struktur data implementasi $Q$ (larik, heap biner, heap Fibonacci) dianalisis mendalam pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip *label-setting* dari Bab 3C menjadi siklus algoritmik yang operasional.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan kembali simpul dari $S$ ke $Q$ saat menemukan bobot sisi negatif — tindakan ini mengubah algoritme dan tidak lagi merupakan Dijkstra murni.</p>
  </details>

  <details>
  <summary><h3>B. Inisialisasi label jarak dan pointer pendahulu</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan keadaan awal yang menjamin seluruh invarian mulai berlaku sejak iterasi ke-0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan keadaan awal larik $d$ dan $\pi$ untuk sumber tunggal $s$ yang diberikan secara tepat.</p>
  <h4>Poin bahasan</h4><p>Nilai awal $d[s]=0$ dan $d[v]=\infty$ untuk $v\ne s$; semua $\pi[v]=\text{NIL}$; makna bilangan sentinela dalam pemrograman nyata versus simbol $\infty$ matematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur $\text{INITIALIZE-SINGLE-SOURCE}(G, s)$ (Cormen dkk., 2022) menetapkan $d[v] \leftarrow \infty$ dan $\pi[v] \leftarrow \text{NIL}$ untuk setiap $v \in V$, lalu $d[s] \leftarrow 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $s \in V$. 2) Isi seluruh entri $d[v]$ dengan $\infty$. 3) Ubah $d[s]=0$ agar $s$ pasti menjadi simpul pertama yang dipilih pada iterasi ke-1. 4) Isi seluruh $\pi[v]=\text{NIL}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf $G_6$ dengan sumber $C$: $d[C]=0$, $d[A]=d[B]=d[D]=d[E]=d[F]=\infty$, seluruh $\pi$ bernilai $\text{NIL}$. Latihan: siapkan baris iterasi 0 untuk graf 5 simpul berarah dengan sumber $S_3$.</p>
  <h4>Batas Cakupan</h4><p>Inisialisasi banyak sumber (*multi-source Dijkstra*) dengan beberapa simpul bernilai 0 dibahas terpisah sebagai variasi di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Langkah awal wajib sebelum loop seleksi greedy pada 4C dan pelacakan tabel pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengatur $d[s]=0$ atau menginisialisasi $d[v]=0$ untuk semua simpul yang menyebabkan relaksasi tidak pernah aktif.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan greedy simpul berjarak minimum</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kriteria $\text{EXTRACT-MIN}(Q)$ dan alasan simpul terkecil aman untuk dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan simpul berikutnya yang harus diekstrak dari $Q$ termasuk menangani kasus nilai $d[u]$ yang seri.</p>
  <h4>Poin bahasan</h4><p>Operasi pencarian $\arg\min_{u\in Q} d[u]$; determinisme saat ada dua simpul berjarak sama; alasan urutan ekstraksi bersifat monoton tak turun terhadap nilai $d[u]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap iterasi, Dijkstra memilih $u \in Q$ sehingga $d[u] = \min_{x \in Q} d[x]$ (Dijkstra, 1959). Jika dua simpul $u_1, u_2$ seri, aturan leksikografis dapat dipakai tanpa mengubah jarak akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pindai semua anggota aktif $Q$. 2) Bandingkan nilai $d[x]$ saat ini. 3) Pilih simpul dengan nilai minimum; bila seri, ambil urutan abjad terkecil. 4) Jika nilai minimum adalah $\infty$, seluruh simpul tersisa tak terjangkau dari $s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $Q=\{B,D,E\}$ dengan $d[B]=4, d[D]=7, d[E]=4$. Dengan pemecah seri abjad, $B$ diekstrak terlebih dahulu, dan $E$ tetap berada di $Q$ dengan $d[E]=4$. Latihan: tentukan urutan ekstraksi pada tabel 4 simpul dengan 2 pasangan seri.</p>
  <h4>Batas Cakupan</h4><p>Optimasi waktu operasi $\text{EXTRACT-MIN}$ dibahas terperinci dalam Bab 9.</p>
  <h4>Keterkaitan</h4><p>Langsung diikuti oleh langkah pembaruan tetangga (4D) dan pembuktian induksi (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memilih simpul berdasarkan urutan nomor indeks atau tetangga langsung terakhir, bukan nilai $d[u]$ global terkecil di $Q$.</p>
  </details>

  <details>
  <summary><h3>D. Relaksasi tetangga keluar setelah ekstraksi</h3></summary>

  <p><strong>Catatan:</strong> Memperbarui jarak kandidat seluruh simpul yang bertetangga langsung dengan simpul baru $u \in S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan pembaruan seluruh tetangga $u$ secara tuntas dalam satu iterasi tanpa melewatkan sisi mana pun.</p>
  <h4>Poin bahasan</h4><p>Iterasi atas daftar ketetanggaan $\text{Adj}[u]$; perbandingan $d[u]+w(u,v) \lt  d[v]$; mengapa tetangga yang sudah di $S$ tidak akan berubah saat $w \ge 0$; pembaruan kunci pada antrean prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $v \in \text{Adj}[u]$ (dan pada graf tak berarah setiap sisi insiden $\{u,v\}$), jalankan $\text{RELAX}(u,v,w)$: bila $d[u]+w(u,v) \lt  d[v]$, set $d[v] \leftarrow d[u]+w(u,v)$ dan $\pi[v] \leftarrow u$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil seluruh pasangan $(v, w(u,v))$ dari daftar $\text{Adj}[u]$. 2) Abaikan $v \in S$ bila implementasi memisahkan $S$. 3) Hitung kandidat $c = d[u] + w(u,v)$. 4) Jika $c \lt  d[v]$, perbarui $d[v]=c$, $\pi[v]=u$, dan turunkan prioritas $v$ di $Q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$ saat $C$ ($d[C]=2$) baru diekstrak, tetangga $C$ di $Q$ adalah $B(1), D(8), E(10)$. Nilai $d[B]$ turun dari $4$ ke $2+1=3$, $d[D]$ menjadi $2+8=10$, dan $d[E]$ menjadi $2+10=12$. Latihan: selesaikan satu iterasi ekstraksi berikutnya pada $B$.</p>
  <h4>Batas Cakupan</h4><p>Untuk graf berarah, hanya busur keluar dari $u$ yang diperiksa; busur masuk ke $u$ diabaikan (detail di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan operasi relaksasi tunggal (3B) ke loop utama Dijkstra.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan relaksasi tetangga $u$ pada satu tetangga pertama yang berubah nilainya alih-alih memeriksa semua tetangga $u$.</p>
  </details>

  <details>
  <summary><h3>E. Kondisi henti sumber tunggal versus target tunggal</h3></summary>

  <p><strong>Catatan:</strong> Membedakan terminasi penuh seluruh graf dari terminasi dini saat hanya satu tujuan $t$ yang dibutuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih syarat penghentian yang tepat dan membuktikan keamanan *early exit* pada bobot taknegatif.</p>
  <h4>Poin bahasan</h4><p>Berhenti saat $Q=\emptyset$; berhenti saat $\min_{x\in Q} d[x]=\infty$; berhenti dini tepat ketika simpul target $t$ diekstrak dari $Q$ (bukan saat pertama kali ditemukan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Dijkstra sumber tunggal penuh, perulangan berakhir saat $Q=\emptyset$. Untuk kueri pasangan tunggal $(s,t)$, penghentian dini tepat sesaat sesudah $u = t$ diekstrak sah karena pada saat itu $d[t]=\delta(s,t)$ (Dijkstra, 1959; Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji tujuan kueri: butuh jarak ke semua simpul atau hanya satu simpul $t$? 2) Bila hanya $t$, periksa `if u == t: break` tepat setelah operasi $\text{EXTRACT-MIN}(Q)$. 3) Jangan berhenti ketika $t$ baru diperbarui dalam langkah relaksasi tetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $s$ terhubung langsung ke $t(10)$ dan ke $x(3)$, lalu $x$ ke $t(2)$. Saat $s$ diekstrak, $d[t]$ terisi $10$. Jika program berhenti saat itu, ia salah mengembalikan $10$ alih-alih $5$ yang ditemukan setelah $x$ diekstrak. Latihan: identifikasi iterasi paling awal saat kueri $(A,D)$ pada $G_6$ boleh dihentikan.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan pencarian terarah berbantu heuristik (algoritme $A^*$) bukan fokus utama buku ini; disebut sekilas di Bab 12 sebagai perluasan.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghemat waktu komputasi pada aplikasi rute titik-ke-titik di Bab 12 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan algoritme saat simpul tujuan $t$ pertama kali *terlihat* (masuk daftar tetangga), bukan saat $t$ *diekstrak* sebagai minimum di $Q$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti Kebenaran dan Invarian Algoritme Dijkstra</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pembuktian formal mengapa algoritme Dijkstra selalu menghasilkan jarak optimal pada graf berbobot taknegatif dan menyoroti titik persis peran asumsi $w(e) \ge 0$.</p>

  <details>
  <summary><h3>A. Invarian simpul final pada setiap awal iterasi</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan pernyataan matematis yang dipertahankan sebelum dan sesudah tiap iterasi loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan invarian loop utama Dijkstra dan membuktikan kasus dasarnya ketika $S=\emptyset$.</p>
  <h4>Poin bahasan</h4><p>Isi invarian: untuk setiap $v \in S$, berlaku $d[v] = \delta(s,v)$; kasus dasar trivial; pemeliharaan oleh ekstensi $S \cup \{u\}$; kesimpulan saat $Q=\emptyset$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Kebenaran Dijkstra (Cormen dkk., 2022): pada setiap awal iterasi loop `while Q != empty`, berlaku $d[v] = \delta(s,v)$ untuk seluruh $v \in S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur bukti induksi kuat: 1) Basis: saat $S=\emptyset$, invarian benar secara kosong (*vacuously true*). 2) Langkah induksi: asumsikan benar untuk $S$ saat ini, lalu buktikan untuk simpul baru $u$ yang dipilih dari $Q$ bahwa $d[u]=\delta(s,u)$. 3) Terminasi: saat $Q=\emptyset$, $S=V$ sehingga $d[v]=\delta(s,v)$ untuk semua $v\in V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika simpul $s$ baru saja diekstrak pada iterasi pertama, $d[s]=0$ dan karena $w\ge 0$, tidak ada lintasan bersiklus yang berbobot kurang dari $0$, sehingga $\delta(s,s)=0=d[s]$. Latihan: rumuskan kembali invarian ini dalam bentuk kalimat kuantor $\forall v \in S$.</p>
  <h4>Batas Cakupan</h4><p>Bukti di bab ini hanya sah untuk graf berhingga dengan bobot sisi taknegatif; bobot negatif dibedah khusus pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pemahaman operasional Bab 4 menjadi argumen deduktif yang ketat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap invarian berarti seluruh simpul di $Q$ sudah memiliki jarak optimal sebelum diekstrak.</p>
  </details>

  <details>
  <summary><h3>B. Bukti kontradiksi untuk simpul pertama keluar dari Q</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan langkah induksi paling menentukan menggunakan simpul perantara pertama yang berada di luar $S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti lengkap bahwa $d[u]=\delta(s,u)$ ketika $u$ menjadi simpul baru yang diekstrak dari $Q$.</p>
  <h4>Poin bahasan</h4><p>Asumsi andai $d[u] \gt  \delta(s,u)$; pemilihan lintasan terpendek $P$ dari $s$ ke $u$; identifikasi simpul $y$ pertama pada $P$ yang berada di $Q$ dan pendahulunya $x \in S$; rantai ketidaksamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai bukti (Cormen dkk., 2022): $\delta(s,u) = w(P) \ge w(P_{s\leadsto y}) = \delta(s,y) = d[y] \ge d[u]$, yang kontradiksi dengan asumsi $d[u] \gt  \delta(s,u)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah terperinci: 1) Karena $s \in S$ dan $u \in Q$, lintasan terpendek $P$ harus menyeberangi batas $(S, Q)$ lewat suatu busur $(x,y)$ dengan $x\in S, y\in Q$. 2) Berdasarkan hipotesis induksi, $d[x]=\delta(s,x)$, dan sisi $(x,y)$ sudah direlaksasi saat $x$ masuk $S$, sehingga $d[y]=\delta(s,y)$. 3) Karena $w\ge 0$, $\delta(s,y) \le \delta(s,u)$. 4) Karena $u$ terpilih sebagai minimum di $Q$, $d[u] \le d[y]$. Gabungkan keduanya untuk memperoleh kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bayangkan $P$ adalah $s\to x\to y\to z\to u$ dengan $s,x \in S$ dan $y,z,u \in Q$. Bila bobot $y\to z$ dan $z\to u$ semuanya $\ge 0$, maka jarak ke $y$ tidak mungkin melebihi jarak ke $u$. Latihan: tandai tepat di baris mana asumsi $w(e)\ge 0$ digunakan dalam rantai ketidaksamaan di atas.</p>
  <h4>Batas Cakupan</h4><p>Argumen ini mengabaikan kemungkinan $y=u$ sebagai kasus khusus yang sudah otomatis terpenuhi karena $d[u]\le d[y]$ menjadi kesamaan.</p>
  <h4>Keterkaitan</h4><p>Diperkuat langsung oleh pembahasan bobot negatif di 5C dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah $x$ memang sudah selesai merelaksasi sisi $(x,y)$ sebelum $u$ diekstrak.</p>
  </details>

  <details>
  <summary><h3>C. Peran mutlak asumsi bobot taknegatif</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan di titik mana ketidaksamaan $\delta(s,y) \le \delta(s,u)$ runtuh ketika bobot negatif muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara tepat hubungan antara syarat $w(e)\ge 0$ dan sifat monoton jarak ekstraksi.</p>
  <h4>Poin bahasan</h4><p>Panjang sublintasan $P_{y\leadsto u}$ harus taknegatif; bila satu busur pada $P_{y\leadsto u}$ negatif, jarak ke $u$ dapat lebih kecil daripada jarak ke $y$; contoh numerik 3 simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam langkah bukti 5B, $\delta(s,u) = \delta(s,y) + w(P_{y\leadsto u})$. Agar $\delta(s,y) \le \delta(s,u)$ selalu terjamin untuk setiap lintasan, diperlukan $w(e) \ge 0$ bagi seluruh $e \in E$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji peran asumsi: 1) Ambil graf kecil $s\to u(2)$, $s\to y(4)$, $y\to u(-5)$. 2) Ikuti urutan ekstraksi Dijkstra: $s(0)$, lalu $u(2)$ dikunci. 3) Amati bahwa $\delta(s,u) = 4+(-5) = -1 \lt  2$, mematahkan langkah $\delta(s,y) \le \delta(s,u)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh $s\to u(2), s\to y(4), y\to u(-5)$, Dijkstra menghasilkan $d[u]=2$ padahal jarak sejatinya $-1$. Tidak ada siklus negatif di graf itu, namun algoritma tetap gagal. Latihan: modifikasi bobot $y\to u$ menjadi $-2$ dan periksa apakah Dijkstra masih menghasilkan jarak benar.</p>
  <h4>Batas Cakupan</h4><p>Algoritme Bellman-Ford yang mengizinkan bobot negatif tidak dibuktikan di sini; pembahasannya hanya dibatasi sebagai rujukan alternatif di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teoretis bagi contoh tandingan lengkap di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Meyakini bahwa Dijkstra tetap benar asalkan graf tidak memiliki siklus berbobot negatif — padahal satu sisi negatif pun sudah cukup merusaknya.</p>
  </details>

  <details>
  <summary><h3>D. Sifat monoton nilai ekstraksi dan kasus bobot nol</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa barisan nilai $d[u_1], d[u_2], \dots, d[u_n]$ tidak pernah menurun, termasuk saat ada sisi berbobot nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $d[u_1] \le d[u_2] \le \dots \le d[u_n]$ dan menjelaskan dampak sisi berbobot nol pada urutan ekstraksi.</p>
  <h4>Poin bahasan</h4><p>Barisan tak turun $\delta(s, u_i) \le \delta(s, u_{i+1})$; bagaimana relaksasi sisi berbobot nol hanya menghasilkan nilai sama ($\ge d[u_i]$) tanpa pernah turun di bawah $d[u_i]$; keamanan terhadap siklus berbobot nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap indeks $1 \le i \lt  n$ pada urutan ekstraksi Dijkstra dengan $w(e) \ge 0$, berlaku $d[u_i] \le d[u_{i+1}]$ (Ahuja dkk., 1993). Pada graf dengan $w(e) = 0$, kesamaan $d[u_i] = d[u_{i+1}]$ dimungkinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti singkat: tepat sebelum $u_i$ diekstrak, $d[u_i] \le d[x]$ untuk semua $x \in Q$. Saat $u_i$ diekstrak, relaksasi sisi $(u_i, v)$ hanya menghasilkan kandidat $d[u_i] + w(u_i, v) \ge d[u_i]$. Maka seluruh nilai di $Q$ tetap $\ge d[u_i]$, sehingga $d[u_{i+1}] \ge d[u_i]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $s\to a(3)$, $a\to b(0)$, dan $b\to a(0)$. Setelah $a$ diekstrak dengan $d[a]=3$, $d[b]$ menjadi $3+0=3$, sehingga $b$ diekstrak berikutnya dengan $d[b]=3$. Siklus nol $a\leftrightarrow b$ tidak memicu pengulangan tak berujung karena $a$ sudah di $S$ dan syarat relaksasi memakai tanda ketat $\lt $. Latihan: lacak graf 4 simpul dengan dua sisi berbobot nol.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pseudometrik karena jarak nol antar dua simpul berbeda cukup dirujuk kembali ke subbab 2E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti induksi 5A–5C dan menjadi bekal Bab 7E tentang rekonstruksi pada bobot nol.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda $\le$ pada syarat relaksasi yang berpotensi menimpa pointer induk $\pi$ membentuk siklus nol saat rekonstruksi jalur.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi fisik (gelombang air) dan label-setting</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan bukti matematis formal dengan intuisi perambatan muka gelombang berkecepatan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa analogi gelombang yang merambat dari $s$ tepat merepresentasikan urutan penguncian $S$ pada Dijkstra.</p>
  <h4>Poin bahasan</h4><p>Simpul dianalogikan sebagai kota, sisi sebagai pipa dengan panjang $w(e)$; gelombang mulai dari $s$ pada waktu $t=0$; kota pertama yang tersentuh gelombang pasti berada di jalur terpendek; waktu sentuh sama dengan $\delta(s,v)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model analogi *label-setting*: pada waktu $t = d[u]$, muka gelombang menyentuh $u$ dan langsung mengunci $\delta(s,u) = t$ (Dijkstra, 1959). Karena gelombang tidak dapat berjalan mundur dalam waktu ($w(e)\ge 0$), tak ada jalur lain yang dapat tiba lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan analogi untuk memeriksa hasil cepat: 1) Urutkan simpul berdasarkan nilai jarak finalnya. 2) Bayangkan jarak itu sebagai detik kedatangan. 3) Periksa apakah kota yang tiba di detik $t$ memang menerima sinyal dari kota dengan waktu tiba $\le t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$, urutan waktu kedatangan dari $A$ adalah: $A(0), C(2), B(3), D(8), E(10), F(13)$ (dengan jalur $A\text{-}C\text{-}B\text{-}D\text{-}E\text{-}F$ — mari kita cek ulang pada Bab 6 dengan Python!). Latihan: terjemahkan urutan kedatangan 5 kota tersebut menjadi daftar waktu sentuh pipa.</p>
  <h4>Batas Cakupan</h4><p>Analogi fisik ini hanya berlaku untuk bobot statis taknegatif; tidak mencakup hambatan arus atau kapasitas aliran (lihat Buku 30/31).</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori dasar sebelum masuk ke praktik pelacakan tabel menyeluruh pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kota dengan jumlah pipa lebih sedikit selalu tersentuh gelombang lebih cepat daripada kota yang melewati pipa-pipa pendek.</p>
  </details>

  <details>
  <summary><h3>F. Keterbandingan sifat label-setting dengan urutan topologis pada graf berbobot positif</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa urutan penguncian simpul Dijkstra selalu konsisten sebagai pengurutan topologis pada pohon SPT yang terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa setiap busur pohon SPT selalu mengarah dari simpul berindeks ekstraksi lebih awal ke simpul berindeks ekstraksi lebih lambat.</p>
  <h4>Poin bahasan</h4><p>Urutan waktu ekstraksi $\text{ord}(u)$; sifat $\text{ord}(\pi[v]) \lt \text{ord}(v)$; hubungan dengan DAG sisi ketat ketika seluruh bobot positif ($w(e) \gt 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf dengan bobot positif ketat $w(e) \gt 0$, setiap sisi ketat $(u,v)$ memenuhi $\delta(s,u) \lt \delta(s,v)$, sehingga seluruh sisi ketat membentuk DAG dan urutan ekstraksi Dijkstra adalah pengurutan topologisnya (Ahuja, Magnanti, &amp; Orlin, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat urutan ekstraksi $u_1, u_2, \dots, u_n$. 2) Beri nomor $\text{ord}(u_i)=i$. 3) Untuk setiap busur ketat $(u,v)$ dengan $d[u]+w(u,v)=d[v]$ dan $w(u,v) \gt 0$, pastikan $\text{ord}(u) \lt \text{ord}(v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$, urutan ekstraksi adalah $A(1), C(2), B(3), D(4), E(5), F(6)$ dengan jarak $(0,2,3,8,10,13)$. Semua 5 busur SPT bergerak dari indeks kecil ke indeks besar. Latihan: tunjukkan apakah pernyataan ini masih selalu benar bila terdapat sisi berbobot nol $w(e)=0$.</p>
  <h4>Batas Cakupan</h4><p>Pengurutan topologis umum pada DAG tanpa bobot dibahas dalam konteks penelusuran graf pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan invarian induksi Bab 5A–5D dengan struktur DAG sisi ketat pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan urutan penguncian Dijkstra wajib tunggal ketika dua simpul memiliki jarak sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pelacakan Tabel Dijkstra Langkah demi Langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan penelusuran manual yang teliti menggunakan tabel iterasi pada berbagai bentuk graf berbobot taknegatif lengkap dengan verifikasi akhir.</p>

  <details>
  <summary><h3>A. Format baku tabel iterasi Dijkstra</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tata letak tabel yang transparan sehingga setiap pembaruan dapat diaudit tanpa kebingungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat dan mengisi tabel Dijkstra standar yang memuat kolom iterasi, simpul terpilih $u$, himpunan $S$, serta pasangan $(d[v], \pi[v])$.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib: langkah, $u$, $d[u]$, dan status tiap simpul; penandaan nilai terkunci dengan bintang atau tanda kurung siku; pencatatan hanya perubahan atau seluruh baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi sel tabel ditulis sebagai $d[v]/\pi[v]$, misalnya $3/C$ berarti jarak sementara $3$ melalui pendahulu $C$, dan simbol $\ast$ menandai simpul yang sudah dikunci dalam $S$. Format pencatatan ini mengikuti konvensi pelacakan iterasi Cormen dkk. (2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat kolom pertama untuk nomor iterasi ($0, 1, \dots, n$) dan kolom kedua untuk $u$ terpilih. 2) Buat satu kolom per simpul graf terurut abjad. 3) Salin nilai baris sebelumnya kecuali entri yang mengalami relaksasi berhasil. 4) Tandai entri simpul terpilih dengan $\ast$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf 4 simpul $P\text{-}Q(2), P\text{-}R(5), Q\text{-}R(1), R\text{-}S(3)$, baris 0 berisi $P:0/\text{-}, Q:\infty/\text{-}, R:\infty/\text{-}, S:\infty/\text{-}$. Baris 1 mengekstrak $P$, mengisi $Q:2/P, R:5/P$. Latihan: lengkapi baris 2 sampai baris 4 tabel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format keluaran JSON atau visualisasi perangkat lunak interaktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi format wajib untuk seluruh contoh pelacakan pada Bab 6B–6E, Bab 8, dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menimpa angka lama langsung tanpa mencatat baris baru sehingga titik kesalahan relaksasi sulit dilacak ulang.</p>
  </details>

  <details>
  <summary><h3>B. Pelacakan lengkap graf tak berarah 6 simpul G6</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan satu penelusuran utuh graf acuan $G_6$ dari sumber $A$ sampai semua simpul dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereproduksi seluruh 6 baris iterasi pada $G_6$ dengan hasil akhir jarak dan pohon pendahulu yang benar.</p>
  <h4>Poin bahasan</h4><p>Daftar sisi $G_6$: $AB(4), AC(2), BC(1), BD(5), CD(8), CE(10), DE(2), DF(6), EF(3)$; pembaruan $d[B]$ dari $4$ ke $3$; pembaruan $d[D]$ dari $10$ ke $8$; pembaruan $d[F]$ dari $14$ ke $13$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi optimal dari $A$ pada $G_6$: $\delta(A,A)=0$, $\delta(A,C)=2$, $\delta(A,B)=3$, $\delta(A,D)=8$, $\delta(A,E)=10$, $\delta(A,F)=13$ (Cormen dkk., 2022, pola relaksasi standar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan ekstraksi: 1) $A(0)$ → relaksasi $B=4/A, C=2/A$. 2) $C(2)$ → $B=3/C$ (turun dari 4), $D=10/C, E=12/C$. 3) $B(3)$ → $D=8/B$ (turun dari 10). 4) $D(8)$ → $E=10/D$ (turun dari 12), $F=14/D$. 5) $E(10)$ → $F=13/E$ (turun dari 14). 6) $F(13)$ → selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan pada iterasi 5, jalur ke $F$ membaik lewat $E$ ($10+3=13 \lt  14$) meskipun $D$ bertetangga langsung dengan $F$. Latihan: ulangi pelacakan $G_6$ dengan memilih simpul $F$ sebagai sumber baru.</p>
  <h4>Batas Cakupan</h4><p>Kasus graf berarah asimetris dipisahkan pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan secara konkret graf acuan yang diperkenalkan pada subbab 1E.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memperbarui $d[F]$ saat $D$ diekstrak dengan nilai $14$ karena lupa bahwa $E$ masih berada di $Q$ dan dapat memperpendek $F$ menjadi $13$.</p>
  </details>

  <details>
  <summary><h3>C. Pelacakan graf dengan jalur paralel dan seri</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketelitian relaksasi ketika beberapa jalur bersaing menuju simpul yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani beberapa pembaruan berturut-turut pada satu simpul yang sama dari berbagai tetangga berbeda.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sisi paralel langsung versus jalur dua/tiga hop bersaing; penggantian pointer $\pi[v]$ berkali-kali; mengapa nilai akhir tetap selalu minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika simpul $v$ memiliki $k$ tetangga terproses $u_1, \dots, u_k$, maka setelah semuanya diekstrak berlaku $d[v] = \min_{1\le i\le k} (d[u_i] + w(u_i, v))$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai setiap kali $d[v]$ diperbarui dengan garis bawah atau panah kecil di tabel. 2) Pastikan $\pi[v]$ selalu diganti bersamaan dengan $d[v]$. 3) Jangan mengubah $\pi[v]$ jika kandidat baru sama besar atau lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf berlian $S\text{-}U(1), S\text{-}V(3), S\text{-}W(6), U\text{-}V(1), V\text{-}T(2), W\text{-}T(1), U\text{-}T(7)$: $d[T]$ mula-mula $8$ lewat $U$, turun ke $4$ lewat $V$ ($d[V]=2$), sedangkan lewat $W$ nilainya $7$ sehingga ditolak. Latihan: buat satu graf 5 simpul di mana satu simpul mengalami tepat 3 kali pembaruan jarak.</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan sisi paralel berganda pada multigraf sebelum Dijkstra dijalankan dibahas pada Bab 8C.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan melacak pembaruan berulang sebelum masuk ke Bab 7 tentang rekonstruksi jalur.</p>
  <h4>Kesalahan umum</h4><p>Memperbarui nilai $d[v]$ tanpa ikut mengganti nilai $\pi[v]$ sehingga jarak dan jalur yang direkonstruksi menjadi tidak konsisten.</p>
  </details>

  <details>
  <summary><h3>D. Penanganan seri (tie-breaking) bobot sama</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak pemilihan salah satu dari dua kandidat berjarak sama terhadap tabel dan pohon SPT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan adanya seri, memilih secara konsisten, dan membuktikan nilai jarak akhir tidak berubah.</p>
  <h4>Poin bahasan</h4><p>Seri saat memilih simpul $u$ dari $Q$; seri saat relaksasi $d[u]+w(u,v) = d[v]$; perbedaan pohon SPT yang terbentuk versus kesamaan mutlak vektor jarak $\delta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila dua simpul $u_1, u_2 \in Q$ memiliki $d[u_1]=d[u_2]=m$, ekstraksi mana pun tetap memenuhi $d[u_i]=\delta(s,u_i)$ karena $w(e)\ge 0$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan aturan seri sebelum mulai (misalnya urutan alfabet atau nomor simpul terkecil). 2) Catat di kolom catatan jika terjadi seri. 3) Gunakan tanda ketat `$\lt $` saat relaksasi agar $\pi[v]$ tidak berubah-ubah tanpa perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persegi $A\text{-}B(3), A\text{-}C(3), B\text{-}D(4), C\text{-}D(4)$, saat $A$ diekstrak, $B$ dan $C$ seri pada nilai $3$. Memilih $B$ dahulu menghasilkan $d[D]=7$ dengan $\pi[D]=B$; memilih $C$ dahulu menghasilkan $\pi[D]=C$, namun $\delta(A,D)=7$ identik. Latihan: catat kedua pohon SPT yang sah pada graf tersebut.</p>
  <h4>Batas Cakupan</h4><p>Enumerasi seluruh pohon lintasan terpendek yang mungkin secara kombinatorial dibahas ringkas di Bab 7B.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi kasus nyata dengan banyak jalur setara pada Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap salah satu dari dua pohon SPT seri sebagai salah hanya karena berbeda dari kunci jawaban yang memakai urutan abjad berlawanan.</p>
  </details>

  <details>
  <summary><h3>E. Audit akhir tabel dengan uji optimalitas tepi</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara cepat memeriksa keabsahan seluruh angka hasil pelacakan tabel manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi satu saja kesalahan hitung pada tabel Dijkstra tanpa harus mengulang seluruh iterasi dari awal.</p>
  <h4>Poin bahasan</h4><p>Tiga pemeriksaan wajib: kondisi sumber $d[s]=0$, konsistensi pointer $\pi[v]$, dan ketidaksamaan sisi $d[v]\le d[u]+w(u,v)$ untuk semua $e\in E$.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan teorema optimalitas Ahuja dkk. (1993), vektor jarak $d$ dan induk $\pi$ valid jika dan hanya jika $d[s]=0$, setiap sisi pohon memenuhi $d[v]=d[\pi[v]]+w(\pi[v],v)$, dan setiap sisi $e=(u,v)$ memenuhi $d[v]\le d[u]+w(u,v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa $d[s]=0$. 2) Untuk setiap $v \ne s$ yang terjangkau, pastikan bobot sisi $(\pi[v], v)$ ditambah $d[\pi[v]]$ persis sama dengan $d[v]$. 3) Pindai semua sisi graf; bila satu sisi memberi $d[u]+w(u,v) \lt  d[v]$, maka tabel mengandung kesalahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$ hasil 6B, uji sisi $DE(2)$: $d[E]=10 \le d[D]+2 = 8+2=10$ (cocok, ketat); uji $DF(6)$: $d[F]=13 \le 8+6=14$ (cocok); uji $CE(10)$: $10 \le 2+10=12$ (cocok). Latihan: uji seluruh 9 sisi $G_6$ dan pastikan tidak satu pun dilanggar.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini mengasumsikan tidak ada bobot negatif; bila ada bobot negatif, uji tepi hanya berlaku jika jarak terdefinisi tanpa siklus negatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar periksa penjaminan mutu bagi semua latihan pada Bab 16 dan kasus kota di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemeriksaan konsistensi pointer $\pi[v]$ sehingga angka jarak benar tetapi jalur induk salah menunjuk.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan jejak relaksasi dan perbandingan efisiensi manual</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan format pencatatan ringkas berbasis daftar pembaruan aktif untuk mempercepat pemeriksaan ulang tabel besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meringkas tabel Dijkstra 6–8 simpul ke dalam log perubahan ringkas tanpa kehilangan informasi audit.</p>
  <h4>Poin bahasan</h4><p>Format log `iter | u (d[u]) | pembaruan (v: lama → baru via u)`; pengurangan redundansi penyalinan kolom yang tidak berubah; kecocokan satu-satu dengan tabel penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri log mencatat hanya triplet relaksasi yang berhasil mengubah batas atas $d[v]$ (Cormen dkk., 2022), sehingga jumlah baris pembaruan paling banyak $E$ dan selalu dapat dikonversi balik ke tabel penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dengan mencatat inisialisasi `0 | - | A: inf → 0`. 2) Tiap iterasi tulis simpul $u$ terpilih dan nilainya. 3) Tulis hanya pasangan tetangga yang turun nilainya, atau `-` bila tidak ada pembaruan. 4) Tutup dengan vektor akhir $(d, \pi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf $G_6$: `1 | A(0) | B:inf → 4(A), C:inf → 2(A)`, `2 | C(2) | B:4 → 3(C), D:inf → 10(C), E:inf → 12(C)`, `3 | B(3) | D:10 → 8(B)`, `4 | D(8) | E:12 → 10(D), F:inf → 14(D)`, `5 | E(10) | F:14 → 13(E)`, `6 | F(13) | -`. Latihan: ubah log tersebut kembali menjadi matriks tabel penuh 6 baris.</p>
  <h4>Batas Cakupan</h4><p>Log ringkas dipakai sesudah pembaca menguasai tabel penuh pada subbab 6A–6B agar tidak melewatkan tetangga saat belajar awal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penulisan solusi cepat untuk graf 7 simpul (Bab 16A) dan graf kota 8 simpul (Bab 18B).</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan simpul yang gagal memperbarui tetangga sehingga jumlah iterasi log tampak kurang dari $n$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Rekonstruksi Lintasan dan Pohon Pendahulu</h2></summary>

<p><strong>Catatan:</strong> Bab ini berfokus pada cara mengubah keluaran larik $\pi[v]$ menjadi lintasan berurutan dari sumber $s$ ke tujuan $t$, menangani banyak jalur optimal, simpul tak terjangkau, serta kasus bobot nol.</p>

  <details>
  <summary><h3>A. Pelacakan mundur dari simpul tujuan ke sumber</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan algoritma rekonstruksi jalur menggunakan tumpukan atau pembalikan daftar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis urutan simpul lintasan terpendek $s \leadsto t$ secara benar dari larik $\pi$ dalam waktu $O(V)$.</p>
  <h4>Poin bahasan</h4><p>Mulai dari $curr = t$; telusuri $curr = \pi[curr]$ hingga $curr = s$; pembalikan urutan dari belakang ke depan; kompleksitas linear terhadap jumlah hop lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan rekonstruksi adalah urutan terbalik $(v_k, v_{k-1}, \dots, v_0)$ dengan $v_k=t$, $v_{i-1}=\pi[v_i]$, dan $v_0=s$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah $d[t]=\infty$; bila ya, nyatakan tidak ada lintasan. 2) Tetapkan daftar kosong dan $curr \leftarrow t$. 3) Selama $curr \ne \text{NIL}$, tambahkan $curr$ ke daftar lalu $curr \leftarrow \pi[curr]$. 4) Balik urutan daftar dan jumlahkan bobot sisi sebagai cek silang terhadap $d[t]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$ (Bab 6B) dengan $t=F$: $F \leftarrow E \leftarrow D \leftarrow B \leftarrow C \leftarrow A$. Setelah dibalik diperoleh jalur $A\to C\to B\to D\to E\to F$ dengan bobot $2+1+5+2+3=13=d[F]$. Latihan: rekonstruksi jalur $A\leadsto E$ dan $A\leadsto D$ dari tabel $\pi$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini mengembalikan tepat satu lintasan yang tersimpan di $\pi$; pencarian jalur terbaik kedua (*k-shortest paths*) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil vektor $\pi$ dari Bab 6 dan menjadi keluaran wajib soal cerita di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik urutan daftar sehingga jalur yang dilaporkan terbaca dari tujuan menuju sumber.</p>
  </details>

  <details>
  <summary><h3>B. Keunikan versus kemajemukan lintasan terpendek</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara mengenali dan mengekstrak semua lintasan terpendek yang seri tanpa mengulang Dijkstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun DAG sisi ketat (*tight-edge DAG*) untuk menemukan seluruh lintasan terpendek yang bernilai sama.</p>
  <h4>Poin bahasan</h4><p>Sisi ketat didefinisikan oleh $d[u]+w(u,v)=d[v]$; mengapa kemajemukan jalur terpendek bisa berjumlah eksponensial; menyimpan daftar induk $\Pi[v]$ ketimbang satu $\pi[v]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu sisi $(u,v) \in E$ termasuk ke dalam subgraf lintasan terpendek (DAG ketat) jika dan hanya jika $d[v] = d[u] + w(u,v)$ dan $d[u] \lt  \infty$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selesaikan Dijkstra sekali untuk mendapat $d[v]$. 2) Kumpulkan semua sisi yang memenuhi $d[u]+w(u,v)=d[v]$. 3) Lakukan penelusuran balik dari $t$ ke $s$ mengikuti sisi-sisi ketat tersebut untuk mendaftar semua jalur optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $P\text{-}Q(2), P\text{-}R(3), Q\text{-}S(4), R\text{-}S(3), S\text{-}T(2)$, jarak $d=[0,2,3,6,8]$. Kedua sisi $(Q,S)$ dan $(R,S)$ ketat ($2+4=6$ dan $3+3=6$), sehingga terdapat dua jalur optimal ke $T$: $P\text{-}Q\text{-}S\text{-}T$ dan $P\text{-}R\text{-}S\text{-}T$. Latihan: hitung banyaknya lintasan terpendek pada rantai 3 berlian identik berurutan.</p>
  <h4>Batas Cakupan</h4><p>Pencacahan jalur dengan jumlah sisi positif tak perlu menggunakan pemrograman dinamis rumit bila bobot seluruhnya positif; namun siklus nol harus diwaspadai.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan seri pada Bab 6D dan dipakai pada soal analisis rute alternatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyangka algoritme Dijkstra gagal atau tidak deterministik hanya karena dua jalur berbeda memiliki jarak optimal yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Representasi pohon SPT sebagai subgraf berarah</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan struktur keseluruhan pohon hasil Dijkstra untuk menjawab banyak kueri tujuan dari satu sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan memverifikasi pohon SPT lengkap beserta bobot kumulatif pada setiap simpulnya.</p>
  <h4>Poin bahasan</h4><p>Struktur berakar di sumber $s$; label dua nilai (jarak kumulatif $d[v]$ dan bobot sisi masuk $w(\pi[v],v)$); kegunaan saat kueri $t$ datang berulang kali dari sumber tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Rosen (2019), jika terdapat $k$ simpul terjangkau dari $s$ (termasuk $s$), maka SPT memiliki tepat $k$ simpul dan $k-1$ sisi berarah tanpa siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tempatkan $s$ di tingkat teratas dengan label $0$. 2) Untuk setiap simpul $v$ yang memiliki $\pi[v]=u$, gambar cabang $u\to v$ berlabel $w(u,v)$. 3) Cantumkan $d[v]$ di samping simpul $v$ dan pastikan nilainya sama dengan $d[u]+w(u,v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$, pohon SPT dari $A$ berbentuk rantai tunggal $A \xrightarrow{2} C \xrightarrow{1} B \xrightarrow{5} D \xrightarrow{2} E \xrightarrow{3} F$ dengan 6 simpul dan 5 sisi. Latihan: gambarkan SPT graf $G_6$ bila sumber diubah menjadi $D$.</p>
  <h4>Batas Cakupan</h4><p>SPT berakar tunggal tidak sama dengan pohon jarak terpendek semua pasangan; kueri dari banyak sumber dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep rekonstruksi satu jalur (7A) menjadi peta keputusan global dari satu depot.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah bobot seluruh sisi SPT lalu menyebutnya sebagai biaya MST.</p>
  </details>

  <details>
  <summary><h3>D. Menangani simpul tak terjangkau dan komponen terpisah</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan keluaran yang sah ketika tidak ada lintasan dari $s$ menuju tujuan $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kondisi tak terjangkau dari nilai $d[t]=\infty$ dan $\pi[t]=\text{NIL}$ serta menghentikannya secara rapi.</p>
  <h4>Poin bahasan</h4><p>Graf tak terhubung atau graf berarah tanpa jalan ke $t$; nilai akhir $d[t]=\infty$; penghentian lebih awal ketika minimum di $Q$ sudah bernilai $\infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul $v \in V$ tak terjangkau dari $s$ jika dan hanya jika $\delta(s,v)=\infty$, yang ekuivalen dengan $d[v]=\infty$ dan $\pi[v]=\text{NIL}$ saat Dijkstra berakhir (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada loop Dijkstra, jika simpul minimum yang diekstrak memiliki $d[u]=\infty$, langsung hentikan perulangan karena seluruh simpul tersisa di $Q$ pasti tak terjangkau. 2) Saat rekonstruksi untuk $t$, periksa `if d[t] == inf` sebelum menelusuri $\pi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf berarah dengan dua komponen $\{A,B\}$ dan $\{C,D\}$ tanpa busur dari $\{A,B\}$ ke $\{C,D\}$, menjalankan Dijkstra dari $A$ mengunci $A$ dan $B$, lalu saat minimum $Q$ adalah $\infty$, algoritme selesai dengan $d[C]=d[D]=\infty$. Latihan: identifikasi simpul mana yang tak terjangkau dari $D$ pada sebuah graf berarah 5 simpul.</p>
  <h4>Batas Cakupan</h4><p>Penemuan seluruh komponen terhubung kuat (SCC) berada pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Penting untuk validasi graf berarah pada Bab 8 dan penanganan gangguan jaringan terputus di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencetak jalur berisi hanya simpul $[t]$ seakan-akan $t$ tercapai ketika $\pi[t]=\text{NIL}$ dan $t \ne s$.</p>
  </details>

  <details>
  <summary><h3>E. Rekonstruksi pada graf yang memuat sisi berbobot nol</h3></summary>

  <p><strong>Catatan:</strong> Memastikan proses rekonstruksi jalur tetap bebas siklus ketika graf memiliki siklus berbobot nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa aturan relaksasi ketat `$\lt $` mencegah terbentuknya siklus pointer $\pi$ pada bobot nol.</p>
  <h4>Poin bahasan</h4><p>Bahaya tanda $\le$ pada siklus nol $x\leftrightarrow y$; mengapa $x$ harus dikunci ke $S$ terlebih dulu sehingga $\pi[y]$ dapat menunjuk ke $x$ tetapi $\pi[x]$ tidak menunjuk balik ke $y$; rekonstruksi selalu berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika relaksasi hanya dilakukan pada $d[v] \gt  d[u]+w(u,v)$ dan $w(e) \ge 0$, maka urutan waktu masuk $S$ selalu ketat sepanjang rantai pendahulu: jika $\pi[v]=u$, maka $u$ diekstrak sebelum $v$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti bebas siklus: setiap pointer $\pi[v]=u$ menunjuk ke simpul yang memiliki indeks urutan ekstraksi lebih kecil. Karena indeks bilangan asli tidak dapat membentuk siklus turun tak hingga, graf $G_\pi$ pasti pohon berakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $s\to x(4)$, $x\to y(0)$, $y\to x(0)$, saat $x$ diekstrak ($d[x]=4$), $\pi[y]\leftarrow x$ dan $d[y]=4$. Saat $y$ diekstrak, relaksasi $(y,x)$ menghasilkan $4+0=4$, tidak ketat lebih kecil dari $d[x]=4$, sehingga $\pi[x]$ tetap menunjuk ke $s$. Latihan: tunjukkan siklus pointer yang akan muncul bila syarat `$\lt $` keliru diganti kurang dari atau sama dengan.</p>
  <h4>Batas Cakupan</h4><p>Daftar semua jalur sederhana melalui sisi berbobot nol membutuhkan kunjungan terpantau (*visited set*) agar tidak berputar di siklus nol.</p>
  <h4>Keterkaitan</h4><p>Menutup blok mekanisme dasar tak berarah dan mengantar ke graf berarah pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh sisi ketat $d[u]+w(u,v)=d[v]$ membentuk DAG ketika terdapat siklus berbobot nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Dijkstra pada Graf Berarah dan Multigraf</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas penerapan algoritme Dijkstra pada jaringan satu arah (digraf), membedakan jarak pergi dan pulang, serta menangani sisi sejajar dan gelung taknegatif.</p>

  <details>
  <summary><h3>A. Asimetri jarak pada graf berarah</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa $\delta(u,v)$ dan $\delta(v,u)$ harus dihitung terpisah pada digraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedua jarak berarah antara pasangan simpul dan menjelaskan mengapa membalik daftar busur diperlukan untuk kueri *menuju* satu target.</p>
  <h4>Poin bahasan</h4><p>Perbedaan $\delta(u,v)$ dan $\delta(v,u)$; teknik graf transpos $G^T$ untuk mencari jarak dari semua simpul menuju satu tujuan tetap $t$; contoh jalan satu arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada digraf $G=(V,E,w)$, jarak dari semua simpul ke satu tujuan $t$ sama dengan menjalankan Dijkstra dari $t$ pada graf transpos $G^T=(V,E^T,w^T)$ dengan $E^T = \{(v,u):(u,v)\in E\}$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk jarak $s \to$ semua simpul: jalankan Dijkstra langsung pada $G$ dari $s$. 2) Untuk jarak semua simpul $\to t$: balik arah tiap busur membentuk $G^T$, lalu jalankan Dijkstra dari $t$ pada $G^T$. 3) Laporkan jarak $d_{G^T}[v]$ sebagai $\delta_G(v,t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $A\xrightarrow{2} B$, $B\xrightarrow{3} C$, $C\xrightarrow{4} A$. Maka $\delta(A,C)=5$, sedangkan $\delta(C,A)=4$. Untuk mengetahui jarak semua simpul ke $A$, balik busur menjadi $B\to A(2), C\to B(3), A\to C(4)$ lalu jalankan dari $A$. Latihan: hitung $\delta(v, C)$ untuk semua simpul $v$ pada graf berarah 4 simpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas aliran maksimum jaringan berarah; bahasan itu menjadi cakupan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Memperluas sifat kuasimetrik dari subbab 2E ke perhitungan jarak berbobot nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\delta(u,v)=\delta(v,u)$ atau memperlakukan busur berarah sebagai sisi tak berarah saat melacak tabel.</p>
  </details>

  <details>
  <summary><h3>B. Relaksasi hanya pada busur keluar</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan batas pemeriksaan ketetanggaan saat simpul $u$ diekstrak pada graf berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan daftar ketetanggaan keluar $\text{Adj}^+(u)$ dan masuk $\text{Adj}^-(u)$ dalam iterasi Dijkstra.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan busur keluar $\delta^+(u) = \{(u,v)\in E\}$; larangan merelaksasi busur masuk $(x,u)$; efek jumlah busur keluar nol (*sink*).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $u$ diekstrak pada digraf, pembaruan hanya dilakukan atas $v \in \text{Adj}^+(u) = \{v \in V : (u,v) \in E\}$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan penulisan data graf ke format `u → (v, w)` agar arah selalu jelas. 2) Ketika $u$ terpilih, baca baris `u` saja. 3) Bila simpul $u$ tidak memiliki busur keluar (buntuan/*sink*), ia langsung selesai tanpa relaksasi apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika busur yang ada hanya $A\to B(4)$ dan $C\to B(1)$, saat $B$ diekstrak dari $A$ ($d[B]=4$), busur $(C,B)$ tidak memperbarui $C$ karena arahnya masuk ke $B$, bukan keluar. Latihan: jalankan Dijkstra penuh dari $A$ pada graf berarah 5 simpul dengan satu simpul *sink*.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi graf dengan *two-way edges* hanya sah bila busur balik memang terdaftar secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemodelan jalan satu arah pada subbab 8E dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Merelaksasi simpul pendahulu pada sisi masuk sehingga menghasilkan jarak pada jalur yang melawan arah busur.</p>
  </details>

  <details>
  <summary><h3>C. Penyederhanaan multigraf: sisi sejajar dan gelung</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi sisi ganda dan gelung taknegatif agar eksekusi Dijkstra lebih bersih dan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memangkas multigraf menjadi graf sederhana ekuivalen tanpa mengubah jarak lintasan terpendek mana pun.</p>
  <h4>Poin bahasan</h4><p>Memilih bobot terkecil di antara sisi sejajar berarah sama $(u,v)$; membuang semua gelung (*self-loop*) dengan $w(u,u) \ge 0$; catatan bahaya gelung negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf dengan bobot taknegatif, untuk pasangan $(u,v)$ dengan sisi sejajar $e_1,\dots,e_k$, hanya $e^*$ dengan $w(e^*)=\min_i w(e_i)$ yang relevan; setiap gelung $(u,u)$ dengan $w(u,u)\ge 0$ dapat dihapus tanpa mengubah $\delta$ (Bondy &amp; Murty, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hapus seluruh gelung $(u,u)$ dengan $w \ge 0$. 2) Kelompokkan semua sisi yang memiliki pasangan asal-tujuan sama (berurutan bila berarah). 3) Pertahankan satu sisi berlabel bobot minimum. 4) Catat pemetaan indeks sisi asli jika pelaporan jalur menuntut identitas koridor tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tersedia dua rute langsung $A\to B$: jalan arteri (18 menit) dan jalan tol (11 menit), maka untuk kueri waktu terpendek hanya sisi $(A,B,11)$ yang dipertahankan. Gelung $A\to A(5)$ dibuang. Latihan: sederhanakan multigraf berarah 4 simpul dengan 9 busur menjadi graf sederhana 6 busur.</p>
  <h4>Batas Cakupan</h4><p>Apabila suatu multigraf memiliki batas kapasitas per sisi (bukan sekadar biaya jarak), sisi sejajar tidak boleh dibuang.</p>
  <h4>Keterkaitan</h4><p>Membantu prapemrosesan data sebelum menerapkan kompleksitas heap biner pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membuang kedua sisi $(u,v)$ dan $(v,u)$ bersamaan pada digraf karena mengira keduanya adalah sisi sejajar.</p>
  </details>

  <details>
  <summary><h3>D. Keterjangkauan lemah versus kuat pada hasil Dijkstra</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan nilai berhingga $d[v]$ terhadap sifat konektivitas graf berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyimpulkan mengapa $d[v]\lt \infty$ tidak menjamin ada jalan kembali $v \leadsto s$ pada digraf.</p>
  <h4>Poin bahasan</h4><p>Contoh simpul $s$ mencapai semua simpul namun tidak ada simpul yang kembali ke $s$; syarat agar semua pasangan saling terjangkau (terhubung kuat); efek pada eksentrisitas berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah digraf terhubung kuat jika dan hanya jika untuk setiap $u \in V$, Dijkstra dari $u$ menghasilkan $d[v] \lt  \infty$ bagi semua $v \in V$ (Bondy &amp; Murty, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan Dijkstra dari $s$ pada $G$ untuk menemukan seluruh simpul yang terjangkau *dari* $s$. 2) Jalankan dari $s$ pada $G^T$ untuk menemukan simpul yang bisa mencapai $s$. 3) Irisan kedua himpunan berhingga itu adalah komponen terhubung kuat yang memuat $s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A\to B\to C$ (tanpa busur balik), $A$ memiliki jarak berhingga ke $B$ dan $C$, namun dari $B$ jarak ke $A$ adalah $\infty$. Graf terhubung lemah namun tidak kuat. Latihan: periksa apakah graf berarah 4 simpul yang diberikan memiliki jarak berhingga bolak-balik dari $A$.</p>
  <h4>Batas Cakupan</h4><p>Algoritme Tarjan atau Kosaraju untuk mendekomposisi seluruh SCC bukan milik buku ini dan dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep simpul tak terjangkau pada subbab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu digraf terhubung kuat hanya karena satu eksekusi Dijkstra dari simpul awal mencapai seluruh simpul.</p>
  </details>

  <details>
  <summary><h3>E. Pemodelan jalan satu arah dan tarif asimetris</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan konsep digraf pada studi jaringan kota satu arah dan biaya naik-turun lereng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan aturan lalu lintas satu arah dan biaya asimetris (seperti energi tanjakan-turunan) menjadi digraf berbobot taknegatif.</p>
  <h4>Poin bahasan</h4><p>Jalan satu arah direpresentasikan satu busur; jalan dua arah menjadi sepasang busur berlawanan dengan bobot yang boleh berbeda; konsistensi satuan biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua titik $u,v$ pada jalan dua arah dengan kemacetan berbeda, bobot dimodelkan terpisah $w(u,v) \ne w(v,u)$ dengan syarat $w(u,v), w(v,u) \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar setiap ruas jalan dan tentukan arah yang diizinkan. 2) Untuk ruas dua arah, masukkan dua busur terpisah dengan waktu tempuh masing-masing arah. 3) Tambahkan penalti lampu lalu lintas atau tarif tol sebagai konstanta taknegatif pada busur masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalan dari terminal $T$ ke puncak bukit $P$ memerlukan 18 menit ($T\to P, 18$), sedangkan perjalanan turun hanya 11 menit ($P\to T, 11$). Bila suatu ruas di pusat kota dijadikan satu arah $P\to K(6)$, maka busur $K\to P$ ditiadakan. Latihan: hitung perbandingan jarak $T\to K$ dan $K\to T$ pada jaringan 4 simpul kota.</p>
  <h4>Batas Cakupan</h4><p>Waktu tunggu lampu hijau dinamis dan aliran trafik kontinu berada di luar cakupan graf statis ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan langsung menuju Bab 12 tentang pemodelan rute kendaraan dan Bab 18 tentang kajian kasus kota.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan arah lalu lintas sehingga rute pulang menyarankan melewati jalan satu arah secara ilegal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Struktur Data dan Kompleksitas Waktu Dijkstra</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana pilihan struktur data antrean prioritas $Q$ menentukan kompleksitas waktu algoritme Dijkstra pada graf jarang versus graf rapat.</p>

  <details>
  <summary><h3>A. Implementasi larik linier O(V^2)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis versi paling sederhana tanpa struktur heap yang ideal bagi graf rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kompleksitas waktu $O(V^2 + E) = O(V^2)$ dan ruang $O(V)$ untuk Dijkstra berbasis larik.</p>
  <h4>Poin bahasan</h4><p>Biaya $\text{EXTRACT-MIN}$ sebesar $O(V)$ sebanyak $V$ kali; biaya $\text{DECREASE-KEY}$ sebesar $O(1)$ paling banyak $E$ kali; mengapa cocok untuk graf rapat dengan $E = \Theta(V^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan larik penanda status `visited[]` dan larik jarak `d[]`, total operasi adalah $O(V)\cdot V + O(1)\cdot E = O(V^2)$ (Cormen dkk., 2022; Dijkstra, 1959).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah pemanggilan ekstraksi minimum: tepat $V$ kali, tiap kali memindai $V$ elemen. 2) Hitung total pemeriksaan sisi selama seluruh iterasi: tepat $E$ pada digraf ($2E$ pada graf tak berarah). 3) Jumlahkan: $T(V,E) = O(V^2 + E) = O(V^2)$ untuk graf sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf lengkap $K_{1000}$ ($V=1000, E \approx 5\times 10^5$), larik linier membutuhkan sekitar $V^2 = 10^6$ operasi dasar tanpa *overhead* pointer heap. Latihan: bandingkan jumlah operasi larik pada graf dengan $V=100, E=200$ versus $V=100, E=4950$.</p>
  <h4>Batas Cakupan</h4><p>Optimasi memori tingkat *cache* dan implementasi bitset spesifik bahasa pemrograman tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik pembanding dasar bagi implementasi heap biner (9B) dan heap Fibonacci (9C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap versi larik selalu lebih lambat daripada heap biner pada setiap jenis graf, termasuk graf sangat rapat.</p>
  </details>

  <details>
  <summary><h3>B. Implementasi heap biner O((V+E) log V)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan percepatan drastis pada graf jarang dengan antrean prioritas berbasis pohon biner lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya setiap operasi antrean prioritas pada heap biner dan menurunkan kompleksitas total Dijkstra.</p>
  <h4>Poin bahasan</h4><p>Biaya $\text{INSERT}$ dan $\text{EXTRACT-MIN}$ adalah $O(\log V)$; biaya $\text{DECREASE-KEY}$ adalah $O(\log V)$; total $O((V+E)\log V)$; keunggulan pada graf planar dan jaringan jalan ($E = O(V)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Cormen dkk. (2022), dengan min-heap biner terindeks, $V$ operasi $\text{EXTRACT-MIN}$ dan paling banyak $E$ operasi $\text{DECREASE-KEY}$ menghasilkan waktu $O((V+E)\log V)$, atau $O(E\log V)$ bila graf terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Simpan pasangan `(d[v], v)` pada heap biner dan larik posisi `pos[v]`. 2) Tiap ekstraksi memakan $O(\log V)$. 3) Tiap relaksasi berhasil memanggil `decrease_key` pada `pos[v]` dalam $O(\log V)$. 4) Total waktu adalah $O(V\log V + E\log V)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan jalan raya dengan $V=100.000$ simpul dan $E=250.000$ ruas ($E \approx 2{,}5V$), $V^2 = 10^{10}$ sedangkan $(V+E)\log_2 V \approx 3{,}5\times 10^5 \times 17 \approx 6\times 10^6$ — jauh lebih cepat. Latihan: hitung ambang perbandingan $E$ terhadap $V$ agar heap biner mulai mengungguli larik linier.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme rotasi atau penataan ulang *sift-up* / *sift-down* heap biner hanya diringkas sebagai prasyarat struktur data.</p>
  <h4>Keterkaitan</h4><p>Menjadi implementasi standar yang paling umum dipakai pada praktik rekayasa sebelum membahas batas teoretis 9C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penggunaan indeks balik `pos[v]` sehingga pencarian elemen untuk `decrease_key` malah memakan $O(V)$.</p>
  </details>

  <details>
  <summary><h3>C. Heap Fibonacci dan batas O(E + V log V)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan peningkatan asimtotik klasik yang menurunkan biaya amortisasi $\text{DECREASE-KEY}$ menjadi konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan batas waktu amortisasi setiap operasi pada heap Fibonacci dan menjelaskan kapan struktur ini unggul secara teoretis.</p>
  <h4>Poin bahasan</h4><p>Karya primer Fredman &amp; Tarjan (1987); $\text{INSERT}$ dan $\text{DECREASE-KEY}$ $O(1)$ amortisasi; $\text{EXTRACT-MIN}$ $O(\log V)$ amortisasi; total $O(E + V\log V)$; faktor konstanta praktis yang besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Fredman &amp; Tarjan (1987) membuktikan bahwa implementasi Dijkstra dengan heap Fibonacci (*F-heap*) mencapai waktu terburuk asimtotik $O(m + n \log n)$ dengan $n=|V|$ dan $m=|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Alokasikan biaya $V$ kali ekstraksi: $O(V \log V)$. 2) Alokasikan biaya hingga $E$ kali pemotongan/penurunan kunci: $E \cdot O(1) = O(E)$. 3) Jumlahkan menjadi $O(E + V \log V)$, yang secara asimtotik mendominasi baik larik maupun heap biner.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf menengah-rapat dengan $E = \Theta(V^{1{,}5})$, larik membutuhkan $O(V^2)$, heap biner membutuhkan $O(V^{1{,}5}\log V)$, sedangkan heap Fibonacci cukup $O(V^{1{,}5})$. Latihan: bandingkan orde pertumbuhan ketiga struktur data saat $E = V$, $E = V\sqrt{V}$, dan $E = V^2$.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh fungsi potensial *cascading cuts* pada heap Fibonacci di luar lingkup buku ini dan dirujuk langsung ke Fredman &amp; Tarjan (1987).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan batas klasik paling terkenal untuk Dijkstra berbasis perbandingan dalam optimasi jaringan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap heap Fibonacci selalu tercepat di lapangan; dalam praktik, overhead memori dan lokalitas cache membuat heap biner atau *d-ary heap* sering lebih unggul.</p>
  </details>

  <details>
  <summary><h3>D. Teknik lazy deletion pada antrean prioritas standar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pola praktis ketika pustaka standar tidak menyediakan operasi `decrease_key`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pola *lazy deletion* beserta penjaga entri basi (*stale entry guard*) dan menentukan kompleksitas waktunya.</p>
  <h4>Poin bahasan</h4><p>Mendorong pasangan baru `(d_baru, v)` tanpa menghapus pasangan lama; pengecekan `if dist \gt  d[v]: continue`; ukuran maksimum heap menjadi $O(E)$; kompleksitas akhir tetap $O((V+E)\log V)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\log E \le \log(V^2) = 2\log V = O(\log V)$, mendorong paling banyak $E$ entri ke heap biner standar dengan *lazy deletion* tetap menghasilkan waktu $O((V+E)\log V)$ dan ruang $O(V+E)$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Saat relaksasi berhasil, perbarui `d[v]`, `pi[v]`, lalu `push(Q, (d[v], v))`. 2) Saat `pop(Q)` mengembalikan `(cur_d, u)`, periksa `if cur_d \gt  d[u]: continue` untuk membuang salinan basi. 3) Hanya lanjutkan relaksasi tetangga bila entri tersebut aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan simpul $D$ pertama kali masuk heap sebagai `(10, D)`, lalu diperbarui menjadi `(8, D)`. Heap menyimpan keduanya. Ketika `(8, D)` keluar, ia diproses dan $d[D]=8$ dikunci. Ketika `(10, D)` keluar belakangan, kondisi `10 \gt  8` langsung membuangnya. Latihan: telusuri isi tumpukan entri *lazy deletion* pada graf $G_6$.</p>
  <h4>Batas Cakupan</h4><p>Untuk graf sangat rapat dengan batasan RAM ketat, pola ini dapat memakai memori hingga $O(E)$ berbanding $O(V)$ pada heap terindeks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori struktur data 9B–9C dengan pola pemrograman praktis sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Lupa menulis baris penjaga `if cur_d \gt  d[u]: continue`, sehingga simpul yang sama direlaksasi berulang kali dan membengkakkan waktu kerja.</p>
  </details>

  <details>
  <summary><h3>E. Memilih struktur data untuk graf jarang versus rapat</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan keputusan praktis berdasarkan rasio kepadatan sisi $E/V$ dan batasan memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih struktur data antrean prioritas yang tepat untuk suatu profil graf yang diberikan beserta alasan matematisnya.</p>
  <h4>Poin bahasan</h4><p>Definisi praktis jarang ($E = O(V)$) versus rapat ($E = \Theta(V^2)$); peran *d-ary heap* secara ringkas; tabel ringkasan waktu dan ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang perbandingan kasar antara larik $V^2$ dan heap biner $(V+E)\log_2 V$ terjadi ketika $E \approx V^2 / \log_2 V$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur atau taksir $V$ dan $E$. 2) Jika $E \approx V^2 / \log_2 V$ atau lebih padat, pilih larik linier. 3) Jika graf jarang seperti jaringan jalan, pilih heap biner (*lazy deletion* atau terindeks). 4) Pertimbangkan heap Fibonacci hanya untuk analisis teoretis atau implementasi riset khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan kota dengan $V=50.000$ dan $E=120.000$ memiliki $V^2/\log_2 V \approx 1{,}6\times 10^8 \gg E$, sehingga heap biner menang mutlak. Sebaliknya, tabel matriks waktu tempuh lengkap antar 500 stasiun ($E=124.750$) lebih bersih dengan larik $O(V^2)$. Latihan: pilih struktur data terbaik untuk 4 profil graf berbeda.</p>
  <h4>Batas Cakupan</h4><p>Struktur data khusus bilangan bulat terbatas (seperti *Dial's bucket queue* atau hierarki Thorup) hanya disebut sekilas sebagai batas luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi algoritmik Paruh Pertama buku sebelum masuk ke batas bobot negatif (Bab 10) dan pemodelan terapan.</p>
  <h4>Kesalahan umum</h4><p>Memilih struktur data hanya dari nama kompleksitas besar tanpa memeriksa konstanta tersembunyi dan kepadatan sisi aktual.</p>
  </details>

  <details>
  <summary><h3>F. Analisis pemakaian memori dan struktur representasi graf</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kebutuhan ruang daftar ketetanggaan versus matriks ketetanggaan beserta larik pendukung Dijkstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konsumsi ruang total Dijkstra pada dua representasi graf untuk ukuran $V$ dan $E$ tertentu.</p>
  <h4>Poin bahasan</h4><p>Ruang matriks $O(V^2)$ versus daftar ketetanggaan $O(V+E)$; ruang larik `d`, `pi`, dan `visited` sebesar $O(V)$; overhead heap *lazy deletion* $O(E)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kebutuhan memori Dijkstra berbasis daftar ketetanggaan dan heap terindeks adalah $\Theta(V+E)$, sedangkan matriks ketetanggaan memakan $\Theta(V^2)$ terlepas dari sedikitnya sisi (Cormen dkk., 2022; Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ukuran graf: $V$ dan $E$. 2) Untuk matriks $V\times V$ bertipe 8-byte, taksir memori $8V^2$ byte. 3) Untuk daftar ketetanggaan, taksir sekitar $16(V+E)$ byte ditambah larik status. 4) Bandingkan terhadap kapasitas RAM yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan jalan $V=100.000, E=250.000$: matriks $V\times V$ berukuran $8\times 10^{10}$ byte ($\approx 80$ GB) sehingga tidak muat di komputer biasa, sedangkan daftar ketetanggaan hanya memerlukan beberapa megabita. Latihan: hitung perbandingan memori kedua representasi pada graf lengkap $K_{500}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik kompresi peta seperti *Compressed Sparse Row* (CSR) hanya disinggung sebagai catatan implementasi tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis kompleksitas waktu Bab 9A–9E dengan sudut pandang biaya ruang.</p>
  <h4>Kesalahan umum</h4><p>Memilih matriks ketetanggaan secara default karena mudah ditulis meskipun $V$ sudah melebihi $20.000$ simpul.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Batas Berlakunya Dijkstra dan Bobot Negatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji secara tegas di mana algoritme Dijkstra gagal akibat sisi berbobot negatif, siklus negatif, dan pergeseran konstanta bobot, sekaligus memetakan kapan pembaca harus beralih ke metode lain.</p>

  <details>
  <summary><h3>A. Contoh tandingan minimal 3 dan 4 simpul</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan kegagalan nyata Dijkstra meskipun graf bebas dari siklus berbobot negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun contoh tandingan 3 simpul atau 4 simpul yang mematahkan hasil Dijkstra dan membuktikan hasil benarnya.</p>
  <h4>Poin bahasan</h4><p>Graf 3 simpul $s, a, b$ tanpa siklus; sisi $s\to a(4)$, $s\to b(2)$, $a\to b(-5)$; penguncian prematur pada $b$; perbandingan nilai keluaran Dijkstra versus jarak sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada digraf asiklik $V=\{s,a,b\}$ dengan busur $(s,a,4), (s,b,2), (a,b,-5)$, tidak terdapat siklus apa pun, namun Dijkstra menghasilkan $d[b]=2$ sementara $\delta(s,b)=4+(-5)=-1$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih graf sederhana 3 atau 4 simpul dengan tepat satu busur negatif. 2) Jalankan Dijkstra langkah demi langkah hingga $b$ masuk $S$. 3) Tunjukkan jalur lain lewat simpul yang lebih belakangan keluar dari $Q$ yang menghasilkan bobot total ketat lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 4 simpul $s\to x(3), s\to y(5), y\to z(1), z\to x(-4)$, Dijkstra mengunci $x$ pada nilai $3$ saat iterasi kedua, padahal jalur $s\to y\to z\to x$ berbobot $5+1-4=2$. Latihan: konstruksi contoh tandingan baru di mana selisih kesalahan Dijkstra bernilai minimal $7$.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini tidak mengklaim Dijkstra *selalu* salah pada graf berbobot negatif — melainkan tidak *dijamin* benar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti titik keruntuhan bukti induksi pada subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan Dijkstra aman dipakai pada DAG yang mengandung bobot negatif hanya karena tidak ada siklus.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa penguncian greedy gagal saat w(e) \lt  0</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis ketidakmampuan pendekatan *label-setting* mengantisipasi pengurangan jarak di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan akar struktural kegagalan Dijkstra sebagai pelanggaran invarian batas bawah sisa lintasan.</p>
  <h4>Poin bahasan</h4><p>Klaim *greedy* hanya melihat nilai akumulasi saat ini; sisi negatif berlaku seperti 'potongan harga' yang tersembunyi di belakang simpul berbiaya awal tinggi; perlunya relaksasi ulang (*label-correcting*).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat *label-setting* mengandaikan bahwa untuk setiap jalur $P = P_{s\leadsto y} \circ P_{y\leadsto u}$ berlaku $w(P_{y\leadsto u}) \ge 0$; keberadaan satu busur $e \in P_{y\leadsto u}$ dengan $w(e) \lt  0$ memungkinkan $w(P_{y\leadsto u}) \lt  0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji risiko kegagalan: 1) Sebelum menjalankan Dijkstra, pindai seluruh $m$ sisi untuk memastikan nilai minimum $\min_{e\in E} w(e) \ge 0$. 2) Jika ditemukan nilai negatif, tandai bahwa asumsi *label-setting* batal dan hentikan penggunaan Dijkstra murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika biaya perjalanan awal ke $y$ adalah 100 tetapi ada subsidi/kredit $-90$ dari $y$ ke $x$, *greedy* yang memilih $x$ di biaya 20 tidak pernah memeriksa subsidi tersebut. Latihan: jelaskan dengan kata sendiri mengapa menambahkan kembali simpul ke heap dapat memicu waktu eksponensial pada graf tertentu.</p>
  <h4>Batas Cakupan</h4><p>Varian modifikasi *re-insertion* Dijkstra pada bobot negatif tidak termasuk algoritme Dijkstra baku dan tidak direkomendasikan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewaspadaan verifikasi prasyarat sebelum pemodelan aplikasi di Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kode Dijkstra berbasis `visited[]` yang mengabaikan simpul lama untuk otomatis menemukan jalur negatif baru.</p>
  </details>

  <details>
  <summary><h3>C. Siklus berbobot negatif dan jarak tak terdefinisi</h3></summary>

  <p><strong>Catatan:</strong> Membedakan ketiadaan jaminan greedy (bobot negatif tanpa siklus negatif) dari ketiadaan solusi (siklus negatif terjangkau).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah jarak terpendek $\delta(s,v)$ masih bernilai berhingga atau turun menuju $-\infty$ akibat siklus negatif.</p>
  <h4>Poin bahasan</h4><p>Definisi siklus berbobot negatif; mengapa mengulang siklus $k$ kali menurunkan biaya tanpa batas; perbedaan siklus negatif yang terjangkau dari $s$ versus yang terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat siklus $C$ dengan $w(C) \lt  0$ yang terjangkau dari $s$, maka untuk setiap simpul $v$ yang terjangkau dari $C$, lintasan terpendek tidak terdefinisi dan ditulis $\delta(s,v) = -\infty$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari siklus dalam graf yang jumlah bobot busurnya negatif. 2) Periksa apakah ada lintasan $s \leadsto C$. 3) Periksa apakah ada lintasan $C \leadsto v$. 4) Jika keduanya ada, maka jarak dari $s$ ke $v$ dapat dibuat lebih kecil dari bilangan real mana pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $s\to a(2), a\to b(3), b\to c(-6), c\to a(1), c\to t(4)$. Siklus $a\to b\to c\to a$ berbobot $3-6+1=-2\lt 0$. Melewatinya 10 kali membuat biaya $s\leadsto t$ menjadi $2+10(-2)-6+3+4 = -17$ (atau secara tepat: $2+10(-2)+3-6+4=-17$), dan terus menurun menuju $-\infty$. Latihan: tentukan simpul mana saja yang berjarak $-\infty$ bila terdapat satu siklus negatif tak terjangkau dari $s$.</p>
  <h4>Batas Cakupan</h4><p>Algoritme deteksi siklus negatif formal (Bellman-Ford relaksasi ke-$V$) tidak diuraikan penuh di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas konseptual yang memisahkan optimasi jarak taknegatif dari sistem arbitrase mata uang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh graf dengan satu sisi negatif pasti memiliki siklus berbobot negatif.</p>
  </details>

  <details>
  <summary><h3>D. Kegagalan pergeseran bobot konstan (w + C)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa menambahkan konstanta positif $C$ ke setiap sisi agar semua bobot menjadi taknegatif merusak lintasan terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara aljabar dan melalui contoh konkret bahwa transformasi $w'(e)=w(e)+C$ mengubah pemenang lintasan terpendek.</p>
  <h4>Poin bahasan</h4><p>Penambahan $C$ mengalikan jumlah sisi $|P|$: $w'(P) = w(P) + C|P|$; jalur dengan banyak sisi pendek menjadi terhukum lebih berat daripada jalur sedikit sisi; perbedaan dengan *reweighting* Johnson.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang lintasan $P$ dari $s$ ke $t$ dengan $k$ sisi, transformasi $w'(e) = w(e) + C$ menghasilkan $w'(P) = w(P) + C \cdot k$. Karena $k$ bergantung pada lintasan, $\arg\min_P w'(P)$ umumnya berbeda dari $\arg\min_P w(P)$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung bobot minimum negatif $-M$ lalu bentuk $w'(e)=w(e)+M$. 2) Bandingkan dua lintasan $P_1$ (sedikit sisi) dan $P_2$ (banyak sisi). 3) Amati bahwa $P_2$ terkena penalti $M$ lebih banyak kali sehingga bisa kalah walau awalnya lebih murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $s\to t(2)$ (1 sisi) dan $s\to a(1), a\to b(1), b\to t(-2)$ (3 sisi, total $0$), menambahkan $C=2$ ke tiap sisi menghasilkan $w'(s\to t)=4$ dan $w'(s\to a\to b\to t) = 3+3+0 = 6$. Transformasi itu salah memilih jalur langsung padahal jalur asli lebih pendek. Latihan: uji berapa nilai $C$ terkecil yang tetap membalik pemenang pada graf 4 simpul.</p>
  <h4>Batas Cakupan</h4><p>Transformasi potensial simpul (*Johnson's reweighting*) $w'(u,v)=w(u,v)+h(u)-h(v)$ yang mempertahankan pemenang tidak dibahas rinci di sini karena memerlukan Bellman-Ford.</p>
  <h4>Keterkaitan</h4><p>Mencegah jalan pintas berbahaya yang sering muncul saat pemodelan data bisnis berisikan diskon negatif.</p>
  <h4>Kesalahan umum</h4><p>Menambah angka konstan pada semua kolom biaya yang mengandung diskon lalu menjalankan Dijkstra dengan harapan hasilnya tetap sama.</p>
  </details>

  <details>
  <summary><h3>E. Peta pemilihan metode: Dijkstra, DAG, Bellman-Ford, Floyd-Warshall</h3></summary>

  <p><strong>Catatan:</strong> Memberikan peta keputusan lintas algoritme agar pembaca tahu persis kapan meninggalkan Dijkstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih algoritme lintasan terpendek yang paling tepat berdasarkan tanda bobot, adanya siklus, dan jenis kueri.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi menurut syarat: bobot taknegatif $\Rightarrow$ Dijkstra; DAG dengan bobot bebas $\Rightarrow$ urutan topologis $O(V+E)$; bobot negatif umum $\Rightarrow$ Bellman-Ford $O(VE)$; semua pasangan rapat $\Rightarrow$ Floyd-Warshall $O(V^3)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Cormen dkk. (2022) (Bab 22 dan Bab 23), pemilihan metode mengikuti sifat graf: Dijkstra ($w\ge 0$, $O((V+E)\log V)$), DAG-SP (asiklik, $O(V+E)$), Bellman-Ford ($w\in\mathbb{R}$, $O(VE)$), dan Floyd-Warshall (APSP, $O(V^3)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Apakah kueri meminta semua pasangan pada graf rapat kecil? Pertimbangkan Floyd-Warshall. 2) Apakah graf bebas siklus (DAG)? Gunakan urutan topologis. 3) Apakah ada bobot negatif? Gunakan Bellman-Ford. 4) Jika tidak ada bobot negatif, gunakan Dijkstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jadwal tugas ketergantungan (*critical path*) dengan bobot negatif atau positif pada graf asiklik, urutan topologis lebih cepat dari Dijkstra. Untuk jaringan jalan raya kota 200.000 simpul bertarif taknegatif, Dijkstra tetap pilihan utama. Latihan: tentukan algoritme paling sesuai untuk 5 skenario jaringan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menurunkan pseudokode maupun bukti penuh untuk Bellman-Ford dan Floyd-Warshall; keduanya hanya dipakai sebagai batas wilayah buku.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bahasan batasan teori dan mengantar ke variasi pertanyaan jarak di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Bellman-Ford pada graf jutaan simpul berbobot taknegatif padahal Dijkstra jauh lebih cepat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan Jarak Semua Pasangan dan Jarak Bersyarat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara menuntaskan berbagai variasi kueri jarak dengan tetap berlandaskan algoritme Dijkstra sebagai mesin tunggal.</p>

  <details>
  <summary><h3>A. Dijkstra berulang untuk jarak semua pasangan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung matriks jarak penuh $n \times n$ pada graf jarang berbobot taknegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Dijkstra sebanyak $|V|$ kali dan menentukan kompleksitas waktu serta ruang matriks jarak keluarannya.</p>
  <h4>Poin bahasan</h4><p>Eksekusi dari setiap $s \in V$; pengisian baris ke-$i$ matriks $D$; perbandingan kompleksitas terhadap Floyd-Warshall $O(V^3)$ pada graf jarang; penyimpanan matriks pendahulu $P$.</p>
  <h4>Definisi &amp; notasi</h4><p>Menjalankan Dijkstra berbasis heap biner dari setiap simpul $s \in V$ menghasilkan seluruh jarak pasangan dalam waktu $O(V(V+E)\log V)$ (atau $O(VE + V^2\log V)$ dengan heap Fibonacci) (Fredman &amp; Tarjan, 1987; Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan matriks $D$ berukuran $n\times n$. 2) Untuk setiap indeks sumber $i \in \{1,\dots,n\}$, jalankan Dijkstra dari $v_i$. 3) Salin vektor jarak akhir $d$ ke baris ke-$i$ matriks $D$. 4) Uji simetri $D = D^T$ jika graf tak berarah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf jarang dengan $V=1.000$ dan $E=2.000$, Dijkstra berulang membutuhkan sekitar $1.000 \times 3.000 \times 10 \approx 3\times 10^7$ operasi, jauh di bawah $V^3 = 10^9$ milik Floyd-Warshall. Latihan: hitung matriks jarak $4\times 4$ lengkap pada graf berarah 4 simpul dengan 2 kali menjalankan Dijkstra dan memverifikasi sisanya.</p>
  <h4>Batas Cakupan</h4><p>Algoritme Johnson untuk bobot negatif semua pasangan tidak dibahas rinci; hanya dirujuk sebagai perluasan pada Cormen dkk. (2022).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kompleksitas Bab 9 untuk memperluas jangkauan kueri dari satu sumber ke semua pasangan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan matriks $D$ pasti simetris pada graf berarah sehingga cukup menghitung setengah segitiga atasnya.</p>
  </details>

  <details>
  <summary><h3>B. Jarak terpendek dengan satu simpul perantara wajib</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan kueri lintasan dari $s$ ke $t$ yang diwajibkan singgah melalui simpul $m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah masalah menjadi dua pemanggilan Dijkstra terpisah dan menjumlahkan hasilnya secara tepat.</p>
  <h4>Poin bahasan</h4><p>Pemisahan $s \leadsto m$ dan $m \leadsto t$; cara menangani graf berarah dengan dua sumber berbeda ($s$ pada $G$ dan $m$ pada $G$, atau $t$ pada $G^T$); catatan kemungkinan pengulangan simpul bila dibolehkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf taknegatif, jarak jalan terpendek dari $s$ ke $t$ melalui simpul wajib $m$ memenuhi $\delta(s, t \mid m) = \delta(s, m) + \delta(m, t)$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan Dijkstra dari $s$ untuk memperoleh $\delta(s, m)$. 2) Jalankan Dijkstra dari $m$ untuk memperoleh $\delta(m, t)$. 3) Bila salah satu bernilai $\infty$, nyatakan tidak ada jalur valid. 4) Jumlahkan kedua jarak dan rangkai kedua lintasan tanpa menduplikasi $m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$, misalkan kurir harus berangkat dari $A$ ke $F$ melewati gudang $E$. Dari Bab 6B, $\delta(A,E)=10$ ($A\to C\to B\to D\to E$) dan $\delta(E,F)=3$ ($E\to F$), sehingga total jarak wajib lewat $E$ adalah $13$. Latihan: hitung jalur $A \leadsto F$ pada $G_6$ jika wajib melewati simpul $D$ tetapi diwajibkan memakai sisi $DF$.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke banyak simpul perantara wajib dengan urutan bebas termasuk masalah TSP/Steiner yang menjadi wilayah Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung sifat substruktur optimal (3A) dan rekonstruksi (7A).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan yang melewati $m$ selalu merupakan lintasan sederhana tanpa memeriksa apakah segmen $s\leadsto m$ dan $m\leadsto t$ berbagi simpul lain.</p>
  </details>

  <details>
  <summary><h3>C. Jarak terpendek dengan sisi atau simpul terlarang</h3></summary>

  <p><strong>Catatan:</strong> Mencari rute alternatif ketika satu ruas jalan ditutup atau suatu persimpangan sedang diperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodifikasi daftar ketetanggaan atau menandai simpul terblokir lalu menghitung ulang jarak terpendek yang sah.</p>
  <h4>Poin bahasan</h4><p>Penghapusan sementara sisi $(x,y)$ atau simpul $z$; dampak jika penghapusan memutus graf menjadi tak terhubung; selisih penalti biaya penutupan (*detour penalty*).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika subgraf setelah penghapusan adalah $G' = G - e$, penalti penutupan sisi $e$ untuk pasangan $(s,t)$ didefinisikan sebagai $\Delta(e) = \delta_{G'}(s,t) - \delta_G(s,t) \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat jarak asal $\delta_G(s,t)$ dan jalur optimal awal. 2) Jika $e$ tidak berada pada jalur awal, maka $\delta_{G'}(s,t)=\delta_G(s,t)$ tanpa perlu menghitung ulang. 3) Jika $e$ ada pada jalur awal, hapus $e$ dari graf lalu jalankan kembali Dijkstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$, jalur optimal $A\leadsto F$ (13) melalui sisi $BC(1)$. Jika sisi $BC$ ditutup, $B$ hanya bisa dicapai dari $A$ dengan biaya $4$ ($AB$), membuat jarak ke $D$ menjadi $9$, ke $E$ menjadi $11$, dan ke $F$ menjadi $14$ (penalti $+1$). Latihan: hitung penalti jika sisi $DE(2)$ ditutup pada $G_6$.</p>
  <h4>Batas Cakupan</h4><p>Algoritme dinamis khusus (*incremental shortest paths*) tanpa menjalankan ulang Dijkstra dari awal berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna bagi analisis kerentanan jembatan pada kajian kasus kota Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira penutupan satu sisi yang tidak dilewati jalur optimal dapat memperpendek jarak saat semua bobot taknegatif.</p>
  </details>

  <details>
  <summary><h3>D. Dijkstra multi-sumber untuk fasilitas terdekat</h3></summary>

  <p><strong>Catatan:</strong> Menjawab pertanyaan titik mana yang paling dekat ke *salah satu* dari beberapa rumah sakit atau gudang sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan trik simpul sumber semu (*super-source*) untuk menghitung jarak ke fasilitas terdekat dalam satu kali eksekusi Dijkstra.</p>
  <h4>Poin bahasan</h4><p>Kumpulan sumber $K = \{s_1, s_2, \dots, s_p\}$; inisialisasi $d[s_i]=0$ untuk semua $s_i \in K$; penelusuran simpul asal fasilitas terdekat via pointer $\pi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menambahkan simpul semu $s^*$ dan busur $(s^*, s_i)$ berbobot $0$ untuk seluruh $s_i \in K$, berlaku $\delta(s^*, v) = \min_{s_i \in K} \delta(s_i, v)$ (Cormen dkk., 2022; Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Alih-alih menambah simpul $s^*$ secara fisik, cukup inisialisasi `d[s_i] = 0` dan dorong `(0, s_i)` ke dalam $Q$ untuk semua $s_i \in K$. 2) Jalankan Dijkstra normal sekali saja. 3) Nilai akhir $d[v]$ adalah jarak ke fasilitas terdekat di $K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$, bila depot tersedia di $K=\{A, F\}$, dorong $(0,A)$ dan $(0,F)$ ke heap. Hasil akhir memberi $d[A]=0, d[F]=0, d[C]=2$ (dari $A$), $d[E]=3$ (dari $F$), $d[B]=3$ (dari $A$), $d[D]=5$ (dari $F$). Latihan: tentukan pembagian wilayah layanan terdekat untuk 2 klinik pada graf 6 simpul.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan kapasitas layanan maksimum tiap fasilitas termasuk masalah aliran atau *p-median* yang berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi trik efisiensi yang siap dipakai pada soal cerita penentuan wilayah layanan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Dijkstra terpisah sebanyak $|K|$ kali lalu menggabungkan hasilnya padahal cukup sekali eksekusi.</p>
  </details>

  <details>
  <summary><h3>E. Eksentrisitas dan pusat graf berbobot</h3></summary>

  <p><strong>Catatan:</strong> Memperluas konsep radius, diameter, dan pusat dari Bab 2 ke graf berbobot taknegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung eksentrisitas berbobot tiap simpul serta menentukan pusat graf berbobot menggunakan matriks jarak hasil Dijkstra berulang.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $e_w(v) = \max_{u\in V} \delta(v,u)$; mengapa simpul pusat pada graf berbobot dapat berbeda total dari simpul pusat tak berbobot; penerapan pemilihan lokasi tanggap darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf terhubung berbobot positif, $\operatorname{rad}_w(G)=\min_{v\in V} e_w(v)$, $\operatorname{diam}_w(G)=\max_{v\in V} e_w(v)$, dan $Z_w(G)=\{v\in V : e_w(v)=\operatorname{rad}_w(G)\}$ (Diestel, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bentuk matriks jarak berbobot $D$ melalui Dijkstra berulang (11A). 2) Ambil nilai maksimum tiap baris sebagai $e_w(v)$. 3) Nilai terkecil seluruh vektor $e_w$ adalah radius berbobot dan simpul pencapainya adalah pusat berbobot.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan $v_1 \xrightarrow{1} v_2 \xrightarrow{10} v_3$, secara tak berbobot pusatnya $v_2$ ($e=1$). Namun secara berbobot $e_w(v_1)=11, e_w(v_2)=10, e_w(v_3)=11$, sehingga $v_2$ tetap pusat tetapi jarak ke $v_3$ mendominasi. Jika sisi $v_2\text{-}v_3$ diganti dua ruas $v_2\xrightarrow{5} x \xrightarrow{5} v_3$, pusat berbobot bergeser ke $x$ ($e_w(x)=6$). Latihan: cari pusat berbobot dari graf bintang 4 simpul dengan bobot sisi tak seragam.</p>
  <h4>Batas Cakupan</h4><p>Penentuan lokasi titik tengah *di dalam* sebuah sisi kontinu (*absolute center*) berada di luar cakupan graf diskret ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 2 (metrik tak berbobot) dengan aplikasi optimasi fasilitas Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Memilih simpul berderajat terbesar sebagai pusat tanpa menghitung jarak berbobot aktual ke simpul terjauh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pemodelan Rute Transportasi dan Waktu Tempuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah transportasi nyata ke dalam struktur graf berbobot Dijkstra, mencakup jarak versus waktu, penalti belokan, serta sensitivitas bobot.</p>

  <details>
  <summary><h3>A. Konversi peta jalan ke graf berbobot waktu atau jarak</h3></summary>

  <p><strong>Catatan:</strong> Menjaga konsistensi saat memodelkan ruas jalan, kecepatan rata-rata, dan waktu tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bobot waktu tempuh dari panjang ruas dan batas kecepatan serta menyusun tabel busur jaringan jalan.</p>
  <h4>Poin bahasan</h4><p>Hubungan $t_e = L_e / v_e$; pemisahan antara jarak kilometer dan waktu menit; konsistensi satuan pada seluruh busur.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ruas jalan $e$ sepanjang $L_e$ (km) dengan kecepatan rata-rata $v_e \gt  0$ (km/jam), bobot waktu dalam menit adalah $w_{\text{waktu}}(e) = 60 \cdot L_e / v_e \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan satu fungsi biaya utama sebelum mengisi bobot (jarak atau waktu). 2) Konversi seluruh data ruas ke satuan yang sama. 3) Simpan bobot non-utama sebagai atribut tambahan guna evaluasi silang pasca-Dijkstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruas tol sepanjang $12$ km pada $60$ km/jam memberi bobot $12$ menit. Ruas kota sepanjang $8$ km pada $20$ km/jam memberi bobot $24$ menit. Meskipun tol lebih panjang secara jarak, bobot waktunya setengahnya. Latihan: susun dua graf (jarak dan waktu) dari tabel 5 ruas jalan.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh kepadatan arus dinamis terhadap kecepatan (fungsi BPR nonlinier) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data jaringan sebelum membandingkan dua objektif rute pada subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung angka kilometer dengan angka menit dalam satu nilai bobot tanpa penskalaan biaya.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan rute terpendek jarak versus tercepat waktu</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa satu jaringan yang sama sering menghasilkan dua pohon SPT berbeda untuk tujuan jarak dan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan Dijkstra untuk kedua metrik dan menghitung kompromi (*trade-off*) antara jarak tempuh dan waktu perjalanan.</p>
  <h4>Poin bahasan</h4><p>Rute optimal jarak tidak selalu optimal waktu; perbandingan persentase penghematan waktu terhadap penambahan jarak; perhitungan biaya bahan bakar tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $P^*_L$ meminimumkan $L(P)$ dan $P^*_T$ meminimumkan $T(P)$, selisih waktu yang dihemat adalah $T(P^*_L) - T(P^*_T) \ge 0$ dengan tambahan jarak $L(P^*_T) - L(P^*_L) \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan Dijkstra memakai bobot jarak untuk mendapat $P^*_L$. 2) Evaluasi total waktu tempuh $P^*_L$. 3) Jalankan Dijkstra memakai bobot waktu untuk mendapat $P^*_T$. 4) Evaluasi total jarak $P^*_T$ lalu bandingkan kedua rasio.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua rute dari $A$ ke $D$: jalur dalam kota menempuh $10$ km dalam $30$ menit ($P^*_L$), sedangkan jalur lingkar luar menempuh $15$ km dalam $18$ menit ($P^*_T$). Jalur lingkar menghemat $12$ menit (40%) dengan tambahan jarak $5$ km (50%). Latihan: tentukan nilai waktu minimum per menit agar pengemudi rasional memilih jalur lingkar bila biaya bensin Rp1.500/km.</p>
  <h4>Batas Cakupan</h4><p>Optimasi multiobjektif Pareto penuh (mencari semua rute tak terdominasi) hanya disentuh ringan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti perbandingan keputusan praktis pada Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim rute dengan jarak kilometer paling pendek otomatis tiba paling cepat.</p>
  </details>

  <details>
  <summary><h3>C. Penalti belokan melalui ekspansi simpul (graf baris)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan biaya tambahan saat berbelok kanan/kiri atau putar balik tanpa merusak struktur Dijkstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah satu simpul persimpangan menjadi simpul keadaan (arah masuk) sehingga penalti belokan terwakili sebagai bobot busur biasa.</p>
  <h4>Poin bahasan</h4><p>Alasan graf persimpangan biasa tidak dapat membedakan arah datang; representasi simpul sebagai pasangan $(u, e_{\text{masuk}})$ atau *(sudut persimpangan, arah gerak)*; penalti larangan putar balik ($\infty$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ekspansi graf berarah berbasis busur (*line-graph representation*), setiap busur asli $e=(x,u)$ menjadi simpul keadaan, dan transisi ke busur lanjut $f=(u,y)$ diberi bobot $w(f) + c_{\text{belok}}(e,f)$ dengan $c_{\text{belok}} \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk setiap busur masuk $e=(x,u)$ dan busur keluar $f=(u,y)$ di persimpangan $u$, tentukan jenis manuver (lurus, belok kiri, belok kanan, putar balik). 2) Beri penalti taknegatif sesuai manuver. 3) Jalankan Dijkstra pada graf keadaan yang diperluas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika persimpangan $u$ membebankan penalti $0$ menit untuk lurus, $1$ menit belok kiri, dan $3$ menit belok kanan, maka jalur lurus yang lebih panjang $2$ menit bisa mengalahkan jalur belok kanan yang selisih jaraknya hanya $0{,}5$ menit. Latihan: gambarkan simpul-simpul keadaan untuk satu persimpangan empat arah dengan larangan putar balik.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi penuh meningkatkan jumlah simpul menjadi $O(E)$ sehingga penggunaan memori perlu diperhatikan pada peta skala besar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan fleksibilitas pemodelan graf statis tanpa mengubah satu baris pun dari algoritme Dijkstra.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan penalti belokan secara rata-rata ke simpul asal sehingga lurus dan belok dikenakan biaya yang sama keliru.</p>
  </details>

  <details>
  <summary><h3>D. Jeda transit statis dan pergantian moda</h3></summary>

  <p><strong>Catatan:</strong> Menyisipkan waktu tunggu tetap ketika berpindah antara bus, kereta, atau jalan kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan stasiun transit sebagai dua simpul berlapis (kedatangan dan keberangkatan) yang dihubungkan busur transit berbobot jeda.</p>
  <h4>Poin bahasan</h4><p>Pemisahan lapisan moda (misalnya $S_{\text{bus}}$ dan $S_{\text{kereta}}$); busur transfer dua arah dengan bobot tunggu rata-rata; pengabaian penjadwalan berbasis jam keberangkatan aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berlapis multi-moda, busur transfer $(u^{(m_1)}, u^{(m_2)})$ memiliki bobot $w_{\text{transfer}} \ge 0$ yang menyatakan waktu tunggu dan jalan kaki pindah peron (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Duplikasi simpul yang melayani lebih dari satu moda menjadi satu simpul per moda. 2) Hubungkan simpul-simpul moda sama sesuai rute masing-masing. 3) Hubungkan simpul berbeda moda pada stasiun yang sama dengan busur transfer berbobot waktu pindah.</p>
  <h4>Contoh &amp; latihan</h4><p>Penumpang berpindah dari bus ke kereta di stasiun $M$ dengan waktu jalan $4$ menit dan tunggu rata-rata $6$ menit; pasang busur transfer $M_{\text{bus}} \to M_{\text{kereta}}$ berbobot $10$ menit. Latihan: hitung rute tercepat dari halte $A$ ke gedung $D$ yang membolehkan paling banyak satu kali pindah moda.</p>
  <h4>Batas Cakupan</h4><p>Jadwal keberangkatan diskret berbasis waktu (misalnya kereta berangkat setiap menit ke-00 dan ke-30) membutuhkan graf diperluas waktu (*time-expanded graph*) yang tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Membangun fondasi pemodelan rantai pasok multi-moda pada Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kedua moda pada satu simpul tunggal sehingga penumpang bisa berpindah moda secara ajaib dengan waktu tunggu nol.</p>
  </details>

  <details>
  <summary><h3>E. Sensitivitas rute terhadap perubahan bobot satu ruas</h3></summary>

  <p><strong>Catatan:</strong> Menentukan berapa besar kenaikan atau penurunan bobot satu ruas sebelum rute optimal berganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung interval toleransi bobot $\Delta w$ untuk suatu sisi agar lintasan optimal saat ini tetap menang.</p>
  <h4>Poin bahasan</h4><p>Jika sisi $e$ berada di jalur optimal, ia tetap optimal selama kenaikannya tidak melampaui jarak jalur alternatif terbaik tanpa $e$; jika $e$ tidak berada di jalur optimal, kapan penurunannya mulai menggantikan jalur lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sisi $e$ pada jalur optimal $P^*$, jalur $P^*$ tetap terpendek selama $w_{\text{baru}}(e) \le w_{\text{lama}}(e) + (\delta_{G-e}(s,t) - \delta_G(s,t))$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan jarak optimal saat ini $\delta_G(s,t)$. 2) Hitung jarak alternatif terbaik tanpa melewati sisi $e$, yaitu $\delta_{G-e}(s,t)$. 3) Selisih $S_e = \delta_{G-e}(s,t) - \delta_G(s,t)$ adalah batas kenaikan maksimum bobot $e$ yang dapat ditoleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$ (Bab 11C), jalur optimal $A\leadsto F$ bernilai $13$ melalui $BC(1)$. Tanpa $BC$, jarak terbaik menjadi $14$. Jadi selama bobot $BC$ berada pada rentang $[0, 2]$ (naik hingga $+1$), jalur lewat $BC$ tetap optimal (seri di bobot $2$). Latihan: cari batas penurunan bobot sisi $CD(8)$ pada $G_6$ agar ia masuk ke dalam jalur optimal $A\leadsto F$.</p>
  <h4>Batas Cakupan</h4><p>Perubahan serentak pada banyak ruas memerlukan analisis sensitivitas multiparametrik di luar ruang lingkup subbab ini.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk menghitung ambang tarif tol pada Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penutupan atau kenaikan bobot suatu ruas selalu mengubah rute optimal tanpa memeriksa selisih terhadap jalur alternatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pemodelan Jaringan Komunikasi dan Biaya Multikriteria</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengangkat penerapan jarak graf di luar peta fisik: latensi jaringan, biaya komposit linier, transformasi logaritmik keandalan koneksi, dan perutean cadangan.</p>

  <details>
  <summary><h3>A. Latensi aditif versus lebar pita (bottleneck)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan metrik jumlah (cocok untuk Dijkstra) dari metrik kapasitas minimum (memerlukan modifikasi tujuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan berbagai metrik kualitas layanan jaringan (*QoS*) ke dalam kelas aditif, multiplikatif, atau konkaf (*bottleneck*).</p>
  <h4>Poin bahasan</h4><p>Latensi dan jitter bersifat aditif; keandalan bersifat multiplikatif; lebar pita (*bandwidth*) bersifat $\min_{e\in P} c(e)$; mengapa Dijkstra standar menyelesaikan latensi namun perlu penyesuaian untuk lebar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk lintasan $P$, metrik aditif dihitung dengan $\sum_{e\in P} w(e)$, metrik multiplikatif dengan $\prod_{e\in P} p(e)$, dan metrik *bottleneck* dengan $\min_{e\in P} b(e)$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi operator gabungan sepanjang jalur ($+$, $\times$, atau $\min$). 2) Jika $+$, langsung gunakan Dijkstra. 3) Jika $\times$ dengan faktor di $(0,1]$, ubah ke $+$ lewat $-\log$ (subbab 13C). 4) Jika $\min$, definisikan masalah *widest path* terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur 2 hop dengan latensi $(5\text{ ms}, 8\text{ ms})$ memberi total $13$ ms, sedangkan jalur 1 hop $15$ ms. Untuk latensi, jalur 2 hop menang. Jika lebar pitanya $(100, 10)$ Mbps versus $50$ Mbps, untuk kapasitas jalur 1 hop menang ($50 \gt  10$). Latihan: klasifikasikan 4 metrik jaringan paket ke dalam tiga kelas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Optimasi simultan latensi minimum *dengan* kendala lebar pita minimum (CSP) bersifat NP-hard dan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan penerapan graf dari transportasi (Bab 12) ke telekomunikasi.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas Mbps seluruh tautan di sepanjang jalur seakan-akan lebar pita bersifat aditif.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi biaya komposit linier berbobot</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan dua besaran berbeda satuan (seperti biaya uang dan waktu) menjadi satu bobot skalar taknegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun fungsi objektif skalar $w_\alpha(e) = \alpha c_1(e) + (1-\alpha) c_2(e)$ dan menafsirkan dampak perubahan bobot preferensi $\alpha$.</p>
  <h4>Poin bahasan</h4><p>Normalisasi dua kriteria ke skala sebanding; syarat $\alpha \in [0,1]$ agar bobot tetap taknegatif; batas metode skalarisasi pada solusi *non-convex Pareto*.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan dua kriteria taknegatif $c_1(e), c_2(e) \ge 0$ yang telah dinormalisasi dan faktor preferensi $\alpha \in [0,1]$, bobot komposit $w_\alpha(e) = \alpha c_1(e) + (1-\alpha) c_2(e) \ge 0$ memenuhi syarat Dijkstra (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bagi setiap kriteria dengan nilai maksimumnya atau konversikan ke satuan uang yang sama. 2) Pilih nilai $\alpha$ sesuai prioritas. 3) Hitung $w_\alpha(e)$ untuk semua sisi. 4) Jalankan Dijkstra dan evaluasi nilai asli $c_1$ dan $c_2$ pada rute pemenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika biaya sewa jalur $A$ adalah (Rp100, 20 ms) dan jalur $B$ adalah (Rp200, 5 ms), tetapkan bobot nilai waktu Rp10/ms. Maka biaya efektif $A$ adalah $100+200=300$, sedangkan $B$ adalah $200+50=250$, sehingga $B$ terpilih. Latihan: cari nilai tukar Rp/ms tempat jalur $A$ dan $B$ tepat seri.</p>
  <h4>Batas Cakupan</h4><p>Pembangkitan seluruh kurva depan Pareto (*bicriteria shortest path*) tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan dua rute jarak vs waktu pada subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua kriteria berskala jauh berbeda (misalnya meter 10.000 dan jam 0,2) tanpa normalisasi sehingga salah satu kriteria tenggelam.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi logaritmik untuk keandalan koneksi</h3></summary>

  <p><strong>Catatan:</strong> Mengubah masalah memaksimumkan peluang sukses perkalian menjadi meminimumkan jarak penjumlahan taknegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan substitusi $w(e) = -\ln(p_e)$ untuk mencari lintasan paling andal menggunakan algoritme Dijkstra standar.</p>
  <h4>Poin bahasan</h4><p>Peluang keberhasilan sisi independen $p_e \in (0,1]$; mengapa $-\ln(p_e) \ge 0$ sehingga memenuhi syarat Dijkstra; konversi balik nilai jarak $d$ menjadi peluang $e^{-d}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena logaritma alami bersifat naik ketat, memaksimumkan $\prod_{e\in P} p_e$ setara dengan meminimumkan $\sum_{e\in P} (-\ln p_e)$, dan karena $0 \lt  p_e \le 1$, berlaku $w(e) = -\ln p_e \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan seluruh tautan memiliki $p_e \gt  0$ (hapus tautan dengan $p_e=0$). 2) Hitung $w(e) = -\ln p_e$ pada tiap busur. 3) Jalankan Dijkstra normal untuk menemukan jarak minimum $D^*$. 4) Kembalikan peluang sukses maksimum sebagai $P^* = e^{-D^*}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jalur 1 memiliki dua tautan berpeluang $(0{,}9; 0{,}9)$ sehingga keandalannya $0{,}81$ ($-\ln 0{,}9 - \ln 0{,}9 \approx 0{,}1054 + 0{,}1054 = 0{,}2107$). Jalur 2 memiliki satu tautan berpeluang $0{,}80$ ($-\ln 0{,}80 \approx 0{,}2231$). Karena $0{,}2107 \lt  0{,}2231$, Dijkstra memilih Jalur 1. Latihan: bandingkan dua jalur 3-hop pada jaringan sensor nirkabel memakai transformasi $-\ln p_e$.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengandaikan kegagalan setiap tautan saling bebas secara statistik (*statistically independent*).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh elegan bagaimana transformasi matematis mengubah domain non-aditif agar tetap tunduk pada Dijkstra.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $+\ln p_e$ (yang bernilai negatif untuk $p_e \lt  1$) lalu memasukkannya ke Dijkstra.</p>
  </details>

  <details>
  <summary><h3>D. Rute cadangan melalui penghapusan sisi kritis</h3></summary>

  <p><strong>Catatan:</strong> Merancang jalur perlindungan (*failover path*) terpisah ketika tautan utama putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jalur cadangan *edge-disjoint* sederhana dengan menjalankan Dijkstra dua kali.</p>
  <h4>Poin bahasan</h4><p>Hapus seluruh sisi yang dipakai jalur utama $P_1$; jalankan ulang Dijkstra untuk mendapat $P_2$; catatan mengapa pendekatan *greedy* ini tidak selalu memberi pasangan terpendek secara global.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan dua lintasan $(P_1, P_2)$ bersifat saling lepas sisi (*edge-disjoint*) bila $E(P_1) \cap E(P_2) = \emptyset$ (Bondy &amp; Murty, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan Dijkstra untuk menemukan $P_1$. 2) Tandai seluruh sisi pada $P_1$ sebagai tidak tersedia. 3) Jalankan Dijkstra kedua pada graf tersisa untuk mendapatkan jalur cadangan $P_2$. 4) Catat jika tidak ada jalur cadangan yang tersisa (artinya ada jembatan pada $P_1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf berlian dengan jalur atas $S\text{-}A\text{-}T$ (2+2=4) dan jalur bawah $S\text{-}B\text{-}T$ (3+3=6), penghapusan $P_1 = S\text{-}A\text{-}T$ masih menyisakan jalur cadangan $P_2 = S\text{-}B\text{-}T$ berbobot $6$. Latihan: beri contoh graf 6 simpul di mana penghapusan jalur terpendek *greedy* memblokir jalur cadangan padahal ada dua jalur saling lepas sisi.</p>
  <h4>Batas Cakupan</h4><p>Algoritme Suurballe untuk mencari pasangan lintasan saling lepas dengan bobot *total* minimum secara global berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis penghapusan sisi pada subbab 11C dengan keandalan jaringan komunikasi.</p>
  <h4>Kesalahan umum</h4><p>Menyangka gagalnya pencarian jalur kedua setelah $P_1$ dihapus pasti membuktikan graf tidak memiliki dua jalur saling lepas.</p>
  </details>

  <details>
  <summary><h3>E. Skala jaringan dan batas pembaruan statis</h3></summary>

  <p><strong>Catatan:</strong> Menilai kapan Dijkstra standar masih memadai dan kapan perlu prapemrosesan jaringan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan waktu tanggap kueri Dijkstra pada ukuran jaringan berbeda dan mengenali keterbatasannya untuk peta skala nasional.</p>
  <h4>Poin bahasan</h4><p>Waktu satu eksekusi heap biner untuk $V=10^4$ vs $V=10^7$; kebutuhan respons milidetik pada sistem navigasi; pengenalan singkat arah pengembangan seperti *bidirectional Dijkstra* dan *contraction hierarchies*.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf planar berjaringan jalan ($E \approx 2{,}5V$), satu eksekusi Dijkstra biner tumbuh sebesar $O(V \log V)$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Taksir jumlah operasi $(V+E)\log_2 V$ untuk ukuran graf target. 2) Bandingkan terhadap target waktu tanggap aplikasi. 3) Jika terlalu lambat untuk kueri titik-ke-titik berulang, terapkan henti dini (4E) atau pertimbangkan pencarian dua arah (*bidirectional*).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf kota kecil ($V=5.000, E=12.000$), Dijkstra selesai dalam orde milidetik. Pada peta satu benua ($V=2\times 10^7$), satu pencarian satu arah bisa memindai jutaan simpul dan terasa lambat. Latihan: taksir rasio peningkatan beban komputasi saat ukuran jaringan bertambah $100$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Implementasi teknik percepatan peta skala benua (*Contraction Hierarchies*, *ALT*, *Hub Labeling*) tidak diajarkan di buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menutup blok pemodelan terapan sebelum masuk ke bab kesalahan umum dan latihan.</p>
  <h4>Kesalahan umum</h4><p>Memakai Dijkstra polos untuk jutaan kueri berpasangan tanpa mempertimbangkan apakah tabel jarak bisa disimpan atau dipangkas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum dan Jebakan Implementasi Dijkstra</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan satu tempat terstruktur untuk mendiagnosis kekeliruan konseptual dan bug pemrograman paling sering muncul saat mengerjakan atau mengimplementasikan Dijkstra.</p>

  <details>
  <summary><h3>A. Berhenti dini saat tujuan baru ditemukan di antrean</h3></summary>

  <p><strong>Catatan:</strong> Membedah kesalahan klasik mengembalikan $d[t]$ pada saat relaksasi pertama alih-alih saat ekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi bug *premature exit* pada pseudokode dan memperbaiki posisinya tepat sesudah $\text{EXTRACT-MIN}$.</p>
  <h4>Poin bahasan</h4><p>Mengapa nilai $d[t]$ di dalam heap masih mungkin turun sebelum $t$ menjadi elemen terkecil; contoh 3 simpul yang langsung memperlihatkan angka salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas aman penghentian dini hanya terpenuhi tepat ketika $u = t$ hasil $\text{EXTRACT-MIN}(Q)$, karena baru pada saat itu invarian menjamin $d[t]=\delta(s,t)$ (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa letak pernyataan `if v == target: return d[v]`. 2) Jika ia berada di dalam loop relaksasi tetangga, pindahkan keluar ke tepat setelah `u = extract_min(Q)` dengan syarat `if u == target: return d[u]`.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $s\to t(100), s\to a(1), a\to t(2)$, kode yang berhenti saat tetangga $t$ ditemukan mengembalikan $100$, bukan $3$. Latihan: identifikasi satu baris yang salah dalam potongan pseudokode 10 baris yang disediakan.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari BFS tak berbobot di Buku 28 di mana penemuan pertama memang menjamin jarak hop minimum.</p>
  <h4>Keterkaitan</h4><p>Mengulas ulang syarat terminasi subbab 4E dalam sudut pandang audit bug.</p>
  <h4>Kesalahan umum</h4><p>Membawa kebiasaan berhenti dini dari BFS (Buku 28) langsung ke algoritme Dijkstra berbobot.</p>
  </details>

  <details>
  <summary><h3>B. Lupa memperbarui pendahulu pi[v] saat relaksasi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana ketidaksinkronan antara larik $d$ dan $\pi$ menghasilkan jalur palsu dengan jarak yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan dan memperbaiki inkonsistensi jarak-jalur melalui uji $d[v] = d[\pi[v]] + w(\pi[v], v)$.</p>
  <h4>Poin bahasan</h4><p>Gejala: nilai jarak akhir $d[t]$ tepat, namun saat ditelusuri balik jumlah bobot sisi di jalur berbeda dari $d[t]$; perbaikan atomik kedua larik.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian konsistensi pohon mewajibkan setiap pembaruan `d[v] = d[u] + w(u,v)` selalu berpasangan dengan `pi[v] = u` (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Audit setiap jalur hasil rekonstruksi dengan menjumlahkan kembali bobot aslinya dari graf. 2) Bandingkan jumlah tersebut terhadap $d[t]$. 3) Bila tidak sama, telusuri simpul pertama tempat $d[v] \ne d[\pi[v]] + w(\pi[v],v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $G_6$, misalkan pembaca menurunkan $d[B]$ dari $4$ ke $3$ saat $C$ diekstrak tetapi lupa mengganti $\pi[B]$ dari $A$ menjadi $C$. Rekonstruksi jalur akan melaporkan $A\to B$ dengan bobot asli $4$, tidak cocok dengan $d[B]=3$. Latihan: perbaiki tabel $G_6$ yang sengaja disisipi 2 kesalahan $\pi$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsistensi larik pendahulu tunggal $\pi[v]$, bukan struktur daftar banyak induk.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung dengan audit optimalitas tepi di subbab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengecekan angka jarak akhir sudah cukup tanpa memverifikasi jalur hasil rekonstruksi.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan pemilihan sentinela takhingga dan overflow</h3></summary>

  <p><strong>Catatan:</strong> Mencegah bug aritmetika saat $d[u]$ bernilai takhingga atau bilangan bulat besar dijumlahkan dengan $w(u,v)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai sentinela aman dan menulis penjaga `d[u] \lt  INF` sebelum setiap penjumlahan relaksasi.</p>
  <h4>Poin bahasan</h4><p>Risiko *integer overflow* jika `INF = INT_MAX` dijumlahkan dengan $w\gt 0$; risiko `INF` terlalu kecil sehingga jarak nyata lebih besar dari `INF`; praktik aman memakai tipe 64-bit atau penjaga eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara matematis $\infty + w = \infty$ untuk $w$ berhingga, namun dalam aritmetika komputer dua-komplemen, `INT_MAX + w` dapat berputar menjadi nilai negatif yang merusak perbandingan relaksasi (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hindari menjumlahkan apa pun dengan sentinela `INF` — periksa `if d[u] == INF: continue` sebelum loop tetangga. 2) Gunakan `INF` yang lebih besar dari jumlah total seluruh bobot sisi graf ($1 + \sum w(e)$).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan `INF = 100` pada jaringan dengan panjang jalur nyata $120$. Simpul tersebut tampak tak terjangkau atau keliru dibandingkan. Latihan: tentukan batas bawah aman nilai `INF` untuk graf 1.000 simpul dengan bobot sisi maksimum $10^6$.</p>
  <h4>Batas Cakupan</h4><p>Detail representasi bilangan *floating-point* IEEE 754 (seperti `NaN` atau pembulatan $0{,}1+0{,}2$) hanya diingatkan seperlunya.</p>
  <h4>Keterkaitan</h4><p>Menjaga keamanan implementasi dari pola pseudokode Bab 4B dan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mengisi `INF = 999` secara sembarang tanpa membandingkannya terhadap kemungkinan panjang lintasan maksimum graf.</p>
  </details>

  <details>
  <summary><h3>D. Mengira jumlah sisi paling sedikit otomatis terpendek</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi bias intuitif visual yang mengacaukan jarak hop tak berbobot dengan jarak berbobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung menolak argumen keliru 'rute langsung satu sisi pasti terbaik' dengan contoh numerik.</p>
  <h4>Poin bahasan</h4><p>Graf dengan satu sisi berat versus jalur banyak sisi ringan; efek pada pemilihan titik singgah logistik; kapan keduanya selalu sama (bobot seragam).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak hop dan jarak berbobot hanya dijamin menghasilkan pemenang yang sama apabila seluruh bobot sisi bernilai konstan positif $w(e) = c \gt  0$ (Diestel, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika suatu soal memiliki bobot tak seragam, periksa selalu jumlah bobot kumulatifnya. 2) Jangan memangkas kandidat jalur hanya karena melewati 3 atau 4 simpul perantara.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan sisi langsung $s\to t(20)$ dan jalur 4 sisi $s\to a(2)\to b(2)\to c(2)\to t(2)$, jalur 4 sisi berbobot total $8$ mengalahkan sisi langsung $20$ dengan selisih $12$. Latihan: beri contoh pada graf $G_6$ tempat jalur 5 sisi mengalahkan jalur 3 sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas minimum jumlah sisi sebagai optimasi sekunder saat bobot total seri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali pembedaan Bab 2 (tak berbobot) dan Bab 1C (berbobot).</p>
  <h4>Kesalahan umum</h4><p>Membuang jalur memutar pada saat melacak tabel manual dengan alasan 'terlalu banyak melewati kota'.</p>
  </details>

  <details>
  <summary><h3>E. Mencampur kunci perbandingan Prim (MST) dan Dijkstra (SPT)</h3></summary>

  <p><strong>Catatan:</strong> Mendiagnosis kekeliruan paling umum saat menghafal pseudokode kedua algoritme yang hampir kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan satu baris pembaruan yang memisahkan Prim dari Dijkstra dan mengenali dampak kesalahannya pada keluaran.</p>
  <h4>Poin bahasan</h4><p>Baris Prim: `if w(u,v) \lt  key[v]`; baris Dijkstra: `if d[u] + w(u,v) \lt  d[v]`; akibat fatal bila kedua baris tertukar.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan tunggal antara algoritme Prim (Buku 26) dan Dijkstra terletak pada fungsi kunci prioritas: Prim memakai bobot sisi tunggal $w(u,v)$, sedangkan Dijkstra memakai jarak kumulatif $d[u] + w(u,v)$ (Cormen dkk., 2022; Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa baris syarat `if` di dalam loop tetangga. 2) Jika tidak memuat suku `d[u] +`, maka itu bukan Dijkstra melainkan Prim. 3) Verifikasi hasil dengan memeriksa $d[v] = d[\pi[v]] + w(\pi[v],v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $s\text{-}a(5), s\text{-}b(6), a\text{-}b(2)$, Prim memasukkan $(a,b)$ karena $2 \lt  6$, menghasilkan kunci $b$ sebesar $2$ (padahal jarak dari $s$ ke $b$ adalah $5+2=7$, dan jarak langsung $6$ lebih pendek!). Latihan: deteksi apakah sepotong kode tanpa komentar termasuk Prim atau Dijkstra.</p>
  <h4>Batas Cakupan</h4><p>Detail pembuktian sifat potongan (*cut property*) milik MST tetap di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan dengan Buku 26 sekaligus menguatkan Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran `d[v]` dari algoritme Prim dapat dipakai langsung sebagai jarak dari simpul akar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Terstruktur Jarak Tak Berbobot dan Metrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan satu paket latihan bertingkat untuk memantapkan penguasaan konsep jarak hop, eksentrisitas, radius, diameter, dan pusat graf sebelum latihan tabel Dijkstra.</p>

  <details>
  <summary><h3>A. Matriks jarak graf siklus dan graf roda</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian pengisian matriks simetris penuh pada keluarga graf teratur klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis matriks jarak lengkap untuk $C_n$ dan $W_n$ serta membaca pola rumus tertutupnya.</p>
  <h4>Poin bahasan</h4><p>Rumus jarak di siklus $d_{C_n}(i,j) = \min(|i-j|, n-|i-j|)$; jarak pusat ke semua simpul pada $W_n$ bernilai 1; jarak dua simpul tepi bukan tetangga pada $W_n$ bernilai 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf siklus $C_n$ ($n\ge 3$), $\operatorname{rad}(C_n)=\operatorname{diam}(C_n)=\lfloor n/2 \rfloor$. Pada graf roda $W_n$ ($n \ge 5$ simpul, 1 pusat + siklus $n-1$), $\operatorname{rad}(W_n)=1$ dan $\operatorname{diam}(W_n)=2$ (Diestel, 2017; Bondy &amp; Murty, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri label melingkar $0,1,\dots,n-1$. 2) Hitung jarak melingkar searah dan berlawanan jarum jam lalu ambil minimum. 3) Untuk roda, periksa apakah dua simpul terhubung tepi luar atau cukup lewat pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $C_6$, jarak dari simpul $0$ ke $(0,1,2,3,4,5)$ adalah $(0,1,2,3,2,1)$. Pada $W_6$ (siklus 5 + pusat $p$), jarak dari $0$ ke $2$ adalah $2$ melalui pusat $p$. Latihan: susun matriks jarak lengkap $5\times 5$ untuk $C_5$ dan $6\times 6$ untuk $W_6$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup graf planar umum di luar keluarga siklus dan roda.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan secara langsung teori jarak Bab 2A–2C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jarak di $C_8$ hanya searah jarum jam sehingga mendapat $d(0,6)=6$ alih-alih $2$.</p>
  </details>

  <details>
  <summary><h3>B. Radius, diameter, dan pusat pohon tak berbobot</h3></summary>

  <p><strong>Catatan:</strong> Melatih teknik pemangkasan daun berulang (*leaf stripping*) untuk menemukan pusat pohon dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pusat dan diameter suatu pohon 7–10 simpul tanpa menyusun seluruh matriks jarak.</p>
  <h4>Poin bahasan</h4><p>Algoritme pelepasan daun berlapis; teorema Jordan tentang jumlah pusat pohon (1 atau 2); hubungan paritas diameter (genap $\Rightarrow$ 1 pusat, ganjil $\Rightarrow$ 2 pusat).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang pohon $T$, $|Z(T)| \in \{1, 2\}$; secara spesifik $|Z(T)|=1$ bila $\operatorname{diam}(T)$ genap, dan $|Z(T)|=2$ bila $\operatorname{diam}(T)$ ganjil (Bondy &amp; Murty, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada tiap tahap, hapus seluruh simpul berderajat 1 (daun) secara serentak. 2) Ulangi hingga tersisa 1 atau 2 simpul. 3) Simpul yang tersisa adalah $Z(T)$. 4) Banyak tahap penghapusan membantu menurunkan radius dan diameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan $P_7$, pelepasan daun 3 tahap menyisakan simpul tengah $v_4$ tunggal, sehingga $Z(P_7)=\{v_4\}$, $\operatorname{rad}(P_7)=3$, dan $\operatorname{diam}(P_7)=6$. Latihan: terapkan metode ini pada sebuah pohon bercabang 9 simpul dan verifikasi ulang dengan menghitung eksentrisitas simpul pusat.</p>
  <h4>Batas Cakupan</h4><p>Sifat *centroid* pohon tidak dihitung di sini agar tidak tertukar dengan *center*.</p>
  <h4>Keterkaitan</h4><p>Memperdalam subbab 2D dengan metode algoritmik cepat khusus pohon.</p>
  <h4>Kesalahan umum</h4><p>Menghapus daun satu per satu secara berurutan, bukan serentak per lapisan, sehingga menghasilkan simpul sisa yang salah.</p>
  </details>

  <details>
  <summary><h3>C. Uji ketidaksamaan segitiga pada jarak digraf</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian memeriksa arah panah saat menguji klaim jarak pada graf berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan mengoreksi daftar klaim jarak berarah yang melanggar ketidaksamaan segitiga.</p>
  <h4>Poin bahasan</h4><p>Menguji $d(s,v) \le d(s,u)+d(u,v)$ tanpa membalik arah; membedakan pasangan $(u,v)$ dan $(v,u)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada digraf terhubung kuat, fungsi jarak tetap memenuhi $d(s,v) \le d(s,u)+d(u,v)$ untuk semua $s,u,v \in V$, meskipun $d(u,v) \ne d(v,u)$ (Bondy &amp; Murty, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih tiga simpul $(s,u,v)$ berurutan. 2) Baca entri matriks $D_{sv}, D_{su}, D_{uv}$ sesuai indeks baris-kolom. 3) Verifikasi $D_{sv} \le D_{su} + D_{uv}$. 4) Tandai setiap tripel pelanggar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika matriks mengklaim $D_{AB}=2, D_{BC}=3, D_{AC}=7$, terjadi pelanggaran karena $7 \gt  2+3=5$. Sebaliknya $D_{CA}=8$ tidak melanggar karena melibatkan arah balik. Latihan: periksa sebuah matriks jarak digraf $4\times 4$ yang memuat tepat dua entri keliru.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian matriks jarak kontinu (jarak Euclidean).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi 1D (ketidaksamaan segitiga) dan 8A (asimetri digraf).</p>
  <h4>Kesalahan umum</h4><p>Membaca kolom sebagai baris ketika memeriksa matriks jarak digraf yang tidak simetris.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan eksentrisitas tak berbobot versus berbobot</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan secara konkret bagaimana pembobotan sisi menggeser seluruh metrik pusat graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dua tabel eksentrisitas (hop vs bobot) untuk graf yang sama dan menjelaskan pergeseran pusatnya.</p>
  <h4>Poin bahasan</h4><p>Menghitung $e(v)$ dan $e_w(v)$ berdampingan; pengaruh satu sisi panjang terhadap eksentrisitas dua ujungnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf $G=(V,E,w)$, pusat hop $Z(G)$ dan pusat berbobot $Z_w(G)$ dapat saling lepas ($Z(G) \cap Z_w(G) = \emptyset$) apabila bobot sisi sangat tidak seragam (Diestel, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jarak hop seluruh pasangan untuk memperoleh $e(v)$ dan $Z(G)$. 2) Hitung jarak berbobot seluruh pasangan untuk memperoleh $e_w(v)$ dan $Z_w(G)$. 3) Bandingkan rasio $\operatorname{diam}_w / \operatorname{rad}_w$.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf lintasan $A\text{-}B\text{-}C\text{-}D$ dengan bobot $(1, 1, 10)$ memiliki pusat tak berbobot $\{B, C\}$. Secara berbobot: $e_w(A)=12, e_w(B)=11, e_w(C)=10, e_w(D)=12$, sehingga pusat berbobot tunggal adalah $\{C\}$. Latihan: konstruksi bobot positif pada $P_4$ agar pusat berbobot jatuh di $B$ saja.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan jaringan berskala ratusan simpul tidak dikerjakan manual di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan langsung untuk konsep subbab 11E.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah bobot semua sisi dengan faktor konstan $k$ akan menggeser pusat graf — padahal ia hanya mengalikan nilai eksentrisitas dengan $k$.</p>
  </details>

  <details>
  <summary><h3>E. Pembuktian batas diameter pada graf terhubung</h3></summary>

  <p><strong>Catatan:</strong> Melatih kemampuan menulis bukti singkat seputar jarak maksimum dan komplemen graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan fakta dasar bahwa jika $\operatorname{diam}(G) \ge 3$, maka komplemen graf $\overline{G}$ terhubung dan berdiameter paling banyak $3$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan dua simpul berjarak $\ge 3$ sebagai jangkar; argumen kasus terhadap ketetanggaan di $G$; latihan pembuktian ringkas ala Diestel.</p>
  <h4>Definisi &amp; notasi</h4><p>Proposisi klasik teori graf (Diestel, 2017; Bondy &amp; Murty, 2008): bila suatu graf sederhana $G$ memiliki $\operatorname{diam}(G) \ge 3$, maka graf komplemennya $\overline{G}$ memiliki $\operatorname{diam}(\overline{G}) \le 3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil $u,v$ dengan $d_G(u,v) \ge 3$; maka $u$ dan $v$ tak bertetangga di $G$, sehingga bertetangga di $\overline{G}$. 2) Tunjukkan bahwa tak ada simpul $x$ yang bertetangga dengan kedua $u$ dan $v$ di $G$. 3) Gunakan fakta itu untuk menghubungkan sembarang dua simpul $x,y$ di $\overline{G}$ dalam paling banyak 3 sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lintasan $P_4$ ($1\text{-}2\text{-}3\text{-}4$), $\operatorname{diam}(P_4)=3$. Komplemennya $\overline{P_4}$ adalah lintasan $2\text{-}4\text{-}1\text{-}3$, yang memang juga berdiameter $3$. Latihan: buktikan bahwa jika $\operatorname{diam}(G) \ge 4$, maka $\operatorname{diam}(\overline{G}) \le 2$.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini murni teoretis untuk mengasah penalaran jarak; tidak memerlukan algoritme Dijkstra.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman struktur global jarak graf sebelum masuk ke latihan algoritmik penuh di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim komplemen graf berdiameter 2 selalu tak terhubung (contoh tandingan: $C_5$ berdiameter 2 dan komplemennya juga $C_5$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terstruktur Tabel dan Bukti Dijkstra</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan inti pelaksanaan algoritme Dijkstra secara manual: graf tak berarah 7 simpul, graf berarah asimetris 6 simpul, jalur seri, uji dualitas, dan perbaikan jejak salah.</p>

  <details>
  <summary><h3>A. Eksekusi tabel lengkap graf 7 simpul tak berarah</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketelitian penelusuran manual pada jaringan menengah 7 simpul dengan beberapa kali pembaruan jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi 7 baris iterasi Dijkstra secara tepat, merekonstruksi semua jalur optimal, dan lolos uji optimalitas tepi.</p>
  <h4>Poin bahasan</h4><p>Graf $G_7$: $V=\{A,B,C,D,E,F,G\}$, sumber $A$, 11 sisi taknegatif; paling sedikit 3 simpul mengalami penurunan nilai $d[v]$ sebelum dikunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi akhir memakai teorema optimalitas Ahuja dkk. (1993): semua sisi $(u,v)$ memenuhi $d[v] \le d[u] + w(u,v)$ dan setiap $v\ne A$ memiliki $d[v] = d[\pi[v]] + w(\pi[v],v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar graf $G_7$ atau salin daftar ketetanggaannya. 2) Buat tabel 7 baris sesuai format 6A. 3) Tandai setiap relaksasi yang berhasil. 4) Uji ke-11 sisi di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf $G_7$ memiliki sisi: $AB(2), AC(6), BC(3), BD(8), BE(5), CD(2), CE(7), DF(4), EF(1), EG(6), FG(2)$. Dari $A$, jalur optimal ke $G$ bernilai $10$ melalui $A\text{-}B\text{-}E\text{-}F\text{-}G$ ($2+5+1+2=10$). Latihan: susun tabel lengkap 7 baris dari sumber $A$ dan ulangi dari sumber $G$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan penulisan kode program; fokus pada ketelitian alur pikir algoritmik.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kompleksitas satu tingkat dari graf $G_6$ (Bab 6B).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa sisi balik dari $D$ atau $F$ saat keduanya sudah lebih dahulu diperbarui melalui $C$.</p>
  </details>

  <details>
  <summary><h3>B. Eksekusi tabel graf berarah asimetris 6 simpul</h3></summary>

  <p><strong>Catatan:</strong> Melatih disiplin hanya merelaksasi busur keluar pada digraf berbobot asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dua tabel (sumber $S$ pada $G$ dan tujuan $S$ pada $G^T$) secara bersih tanpa tertukar arah panah.</p>
  <h4>Poin bahasan</h4><p>Digraf 6 simpul dengan busur satu arah dan pasangan dua arah asimetris; satu simpul tanpa busur keluar (*sink*); perbandingan jarak pergi vs pulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil untuk seluruh pasangan memenuhi $\delta_G(u,v) = \delta_{G^T}(v,u)$ sebagaimana dirumuskan Cormen dkk. (2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis daftar busur keluar `Adj+` tiap simpul. 2) Eksekusi Dijkstra dari $S$ hanya membaca `Adj+[u]`. 3) Balik seluruh arah panah membentuk $G^T$ lalu jalankan ulang dari $S$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digraf $S\to A(3), S\to B(9), A\to B(4), A\to C(2), C\to B(1), B\to D(5), D\to E(2), E\to C(3)$, dari $S$ diperoleh $d[B]=6$ via $S\to A\to C\to B$ ($3+2+1$). Perhatikan $E$ tidak bisa mencapai $S$ sehingga $\delta(E,S)=\infty$. Latihan: lengkapi seluruh tabel pergi dan pulang dari simpul $S$.</p>
  <h4>Batas Cakupan</h4><p>Kasus digraf berbobot negatif tidak masuk paket latihan Dijkstra ini.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung teori subbab 8A dan 8B.</p>
  <h4>Kesalahan umum</h4><p>Secara tidak sengaja menggunakan busur masuk $(C,B)$ seolah-olah bisa ditempuh dari $B$ ke $C$.</p>
  </details>

  <details>
  <summary><h3>C. Menemukan seluruh lintasan terpendek yang seri</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyusunan DAG sisi ketat untuk mendaftar semua jalur optimal tanpa ada yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar subgraf sisi ketat dari tabel Dijkstra akhir dan menghitung tepat banyaknya lintasan optimal dari $s$ ke $t$.</p>
  <h4>Poin bahasan</h4><p>Kumpulan sisi dengan $d[u]+w(u,v)=d[v]$; penyusunan daftar semua jalur menggunakan penelusuran balik; verifikasi jumlah bobot tiap jalur sama dengan $d[t]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap lintasan berarah dari $s$ ke $t$ yang seluruh sisinya ketat ($d[v]=d[u]+w(u,v)$) merupakan lintasan terpendek (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selesaikan Dijkstra untuk memperoleh larik $d$. 2) Tandai semua sisi ketat pada gambar graf. 3) Dari $s$ menuju $t$, ikuti semua cabang sisi ketat dan catat setiap urutan simpul yang dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $S\to A(2), S\to B(5), A\to B(3), A\to C(6), B\to C(3), C\to T(2)$, didapat $d=[0,2,5,8,10]$. Sisi ketat menuju $T$ menghasilkan 4 jalur berbeda dengan panjang sama $10$: $S\text{-}A\text{-}C\text{-}T$, $S\text{-}B\text{-}C\text{-}T$, $S\text{-}A\text{-}B\text{-}C\text{-}T$ — total 3 jalur (bukan 4)! Mari kita selalu cek eksplisit dengan penelusuran DAG ketat. Latihan: tambahkan satu sisi $B\to T(5)$ dan daftar semua jalur optimal baru.</p>
  <h4>Batas Cakupan</h4><p>Pencacahan jalur dibatasi pada graf tanpa siklus berbobot nol.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan secara penuh metode subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menebak banyaknya jalur optimal dengan mengalikan derajat masuk secara sembarang alih-alih menelusuri DAG ketat.</p>
  </details>

  <details>
  <summary><h3>D. Latihan verifikasi kondisi dualitas d[v] \le  d[u] + w(u,v)</h3></summary>

  <p><strong>Catatan:</strong> Mengasah kemampuan menilai klaim jawaban seseorang tanpa mengulang pelaksanaan Dijkstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerima atau menolak 3 vektor jarak kandidat secara ketat menggunakan teorema optimalitas tepi.</p>
  <h4>Poin bahasan</h4><p>Mengecek $d[s]=0$, keterjangkauan (apakah ada lintasan yang mencapai nilai $d[v]$), dan uji ketidaksamaan seluruh sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut teorema optimalitas (Ahuja dkk., 1993), kedua syarat wajib dipenuhi bersamaan: (i) $d$ feasible terhadap semua sisi ($d[v]\le d[u]+w(u,v)$) dan (ii) setiap $d[v]\lt \infty$ didukung oleh lintasan aktual berbobot $d[v]$ (sifat komplementer).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji syarat (i) pada seluruh sisi graf. 2) Uji syarat (ii): periksa apakah ada simpul yang diklaim berjarak lebih kecil dari yang bisa dicapai (misalnya `d = [0,0,0,0]` memenuhi syarat (i) secara palsu!). 3) Jika keduanya lolos, klaim sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Vektor `d = [0, 0, 0, 0]` pada graf berbobot positif selalu lolos $d[v] \le d[u] + w(u,v)$, tetapi gagal syarat (ii) karena tidak ada jalur dari $s$ ke simpul lain berbobot $0$. Latihan: audit 3 klaim vektor jarak berbeda pada graf $G_6$ dan klasifikasikan mana yang *optimal*, *suboptimal*, dan *tidak feasible*.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi dual pemrograman linier penuh (LP dual) berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan bukti subbab 3C dan prosedur audit subbab 6E.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan vektor jarak bernilai terlalu kecil hanya karena tidak melanggar $d[v] \le d[u] + w(u,v)$.</p>
  </details>

  <details>
  <summary><h3>E. Audit dan koreksi jejak tabel Dijkstra palsu</h3></summary>

  <p><strong>Catatan:</strong> Menguji penguasaan seluruh aturan dengan mencari kesalahan sengaja pada sebuah tabel lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan baris pertama tempat penyimpangan terjadi dan memperbaiki sisa tabel hingga tuntas.</p>
  <h4>Poin bahasan</h4><p>Jenis kesalahan yang disisipkan: urutan ekstraksi bukan minimum global, lupa merelaksasi satu tetangga, salah menjumlahkan bobot, dan lupa memperbarui $\pi[v]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi audit mengikuti aturan invarian *label-setting* Bab 5A–5D dan format tabel Bab 6A (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa baris 0 (inisialisasi). 2) Pada tiap baris $k$, pastikan $u$ memang elemen terkecil yang tersisa di $Q$. 3) Cek ulang semua tetangga $u$ untuk pembaruan $(d, \pi)$. 4) Berhenti pada kesalahan pertama dan kerjakan ulang seluruh baris sesudahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan pada tabel graf 5 simpul, saat $S=\{A\}$ dengan $Q=\{B:5, C:3, D:8\}$, penulis tabel malah mengekstrak $B(5)$ terlebih dahulu karena abjad lebih awal. Kesalahan terjadi tepat di baris 2 karena $3 \lt  5$. Latihan: periksa 1 tabel penuh 6 baris dan tandai serta perbaiki seluruh 2 kesalahan tersembunyi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan prosedural algoritme, bukan kesalahan ketik tipografi nama simpul.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh jebakan Bab 14 ke dalam format diagnostik aktif.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke baris terakhir tanpa memeriksa keabsahan urutan ekstraksi baris-baris tengah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Soal Cerita Optimasi Biaya dan Perbandingan Rute</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengemas masalah jaringan kehidupan nyata ke dalam soal cerita berbasis Dijkstra yang menuntut pemodelan, perhitungan, dan rekomendasi keputusan beralasan.</p>

  <details>
  <summary><h3>A. Memilih gudang pusat meminimalkan jarak maksimum</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan masalah lokasi fasilitas minimax (*1-center problem*) pada jaringan distribusi 5–6 kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan peta distribusi, menjalankan Dijkstra berulang, dan memilih kota terbaik dengan alasan kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Definisi objektif $\min_{v\in V} \max_{u\in V} \delta(v,u)$; perbandingan terhadap pemilihan lokasi berdasarkan jarak rata-rata (*1-median*); rekomendasi lokasi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan gudang minimax sama persis dengan menentukan pusat graf berbobot $Z_w(G) = \arg\min_{v\in V} e_w(v)$ (Diestel, 2017; Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terjemahkan peta menjadi graf berbobot jarak/waktu. 2) Hitung jarak terpendek dari tiap kandidat lokasi ke semua kota tujuan. 3) Catat jarak terjauh (eksentrisitas) masing-masing kandidat. 4) Pilih kandidat dengan jarak terjauh paling kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan tiga kandidat kota memiliki vektor jarak ke 4 kota lain: $K_1: (0,12,15,28)$, $K_2: (12,0,10,20)$, $K_3: (15,10,0,22)$. Berdasarkan eksentrisitas, $K_2$ menang ($20 \lt  22 \lt  28$). Latihan: selesaikan pemilihan gudang pusat pada graf 6 kota yang juga mencatat biaya distribusi rata-rata.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya sewa tanah tetap atau batas kapasitas gudang; hanya fokus pada metrik jarak graf.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung konsep pusat berbobot dari Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Memilih kota dengan jarak rata-rata terkecil lalu mengklaim jarak maksimumnya pasti paling kecil.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung penghematan pembukaan ruas tol baru</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi dampak ekonomis penambahan satu sisi baru $(x,y)$ terhadap seluruh rute pengiriman dari depot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan per titik tujuan tanpa selalu harus menjalankan ulang seluruh graf dari awal.</p>
  <h4>Poin bahasan</h4><p>Penambahan sisi tak berarah baru $e=(x,y)$ dengan bobot $w_0$; rumus cepat jarak baru $\delta'(s,v) = \min(\delta(s,v), \delta(s,x)+w_0+\delta(y,v), \delta(s,y)+w_0+\delta(x,v))$; total penghematan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $D$ matriks jarak asal, penambahan satu sisi tak berarah $(x,y,w_0)$ menurunkan jarak dari $s$ ke $v$ menjadi $\min(D_{sv}, D_{sx}+w_0+D_{yv}, D_{sy}+w_0+D_{xv})$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jarak asal dari depot $s$ ke seluruh tujuan. 2) Tambahkan ruas baru $(x,y,w_0)$ dan hitung jarak baru melalui rumus pembaruan satu sisi. 3) Jumlahkan selisih $\delta(s,v)-\delta'(s,v)$ untuk semua pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf $G_6$ (Bab 6B), jika ruas pintas $A\text{-}E$ dibuka dengan bobot $6$, jarak ke $E$ turun dari $10$ ke $6$ (hemat $4$), dan jarak ke $F$ turun dari $13$ ke $9$ (hemat $4$), sementara $A,B,C,D$ tidak berubah. Total penghematan ke seluruh simpul adalah $8$ satuan. Latihan: hitung bobot maksimum ruas tol $A\text{-}F$ agar tepat memberi penghematan minimal $5$ ke simpul $F$.</p>
  <h4>Batas Cakupan</h4><p>Analisis pengembalian modal investasi (NPV/IRR) pembangunan jalan tol berada di luar lingkup matematika diskret ini.</p>
  <h4>Keterkaitan</h4><p>Kebalikan langsung dari analisis penutupan sisi pada subbab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembukaan ruas tol baru pasti memperpendek jarak ke *setiap* simpul pada graf.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan rute termurah melawan rute berisiko rendah</h3></summary>

  <p><strong>Catatan:</strong> Membantu pengambil keputusan membandingkan dua rute kandidat saat biaya uang dan risiko keterlambatan bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedua metrik pada rute termurah dan rute paling andal lalu menyajikan rekomendasi berbasis batas risiko.</p>
  <h4>Poin bahasan</h4><p>Rute optimal biaya via Dijkstra biaya; rute optimal keandalan via Dijkstra $-\ln p_e$; tabel perbandingan biaya vs peluang tiba tepat waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Menggabungkan jarak biaya linier $\sum c_e$ dengan keandalan $\prod p_e = \exp(-\sum (-\ln p_e))$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan Dijkstra pada bobot biaya untuk mendapatkan rute $P_C$. 2) Hitung peluang tiba tepat waktu rute $P_C$. 3) Jalankan Dijkstra pada bobot $-\ln p_e$ untuk mendapatkan rute $P_R$. 4) Hitung total biaya rute $P_R$ dan bandingkan premi biaya untuk kenaikan keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rute $P_C$ berbiaya Rp500.000 dengan peluang tepat waktu $72\%$, dan rute $P_R$ berbiaya Rp620.000 dengan peluang $95\%$, premi risikonya adalah Rp120.000 untuk kenaikan keandalan $23$ poin persentase. Latihan: hitung selisih biaya dan peluang tepat waktu pada jaringan pengiriman vaksin 5 kota.</p>
  <h4>Batas Cakupan</h4><p>Nilai finansial penalti keterlambatan ditentukan sebagai asumsi eksplisit soal, bukan hukum universal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode multikriteria subbab 13B dan transformasi logaritmik subbab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan peluang keandalan hanya pada sisi terakhir alih-alih seluruh sisi yang dilalui rute.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan ambang tarif agar rute lama tetap optimal</h3></summary>

  <p><strong>Catatan:</strong> Mencari titik impas (*break-even*) tarif tol atau biaya bahan bakar tempat dua rute bersaing memiliki biaya sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pertidaksamaan linier dari dua rute Dijkstra dan menentukan batas tarif secara eksak.</p>
  <h4>Poin bahasan</h4><p>Variabel tarif $x \ge 0$ pada satu ruas tol; persamaan biaya total rute bertol vs rute non-tol; analisis sensitivitas bagi operator jalan tol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $P_{\text{tol}}$ memiliki biaya tetap $c_1 + x$ dan rute alternatif terbaik tanpa tol berbiaya $c_2$, maka $P_{\text{tol}}$ tetap dipilih selama $0 \le x \le c_2 - c_1$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hapus semua ruas tol untuk mencari biaya rute non-tol terbaik $c_2$. 2) Hitung biaya non-tarif $c_1$ pada rute bertol terbaik. 3) Tetapkan ambang impas $x^* = c_2 - c_1$. 4) Periksa kasus khusus bila $c_1 \gt  c_2$ (rute bertol tidak akan pernah dipilih meski gratis).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rute arteri termurah membutuhkan biaya bensin Rp45.000 ($c_2$), sedangkan rute tol membutuhkan bensin Rp28.000 ($c_1$) ditambah tarif tol $x$, maka pengguna tetap memilih tol selama $x \le 17.000$. Latihan: selesaikan batas tarif tol pada jaringan 6 simpul dengan dua opsi ruas tol terpisah.</p>
  <h4>Batas Cakupan</h4><p>Perilaku pengguna yang tidak rasional penuh (elastisitas harga stokastik) berada di luar model deterministik ini.</p>
  <h4>Keterkaitan</h4><p>Penerapan soal cerita langsung dari analisis sensitivitas subbab 12E.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan rute bertol terhadap satu rute non-tol terlama alih-alih rute non-tol *terbaik* hasil Dijkstra.</p>
  </details>

  <details>
  <summary><h3>E. Pemodelan rantai pasok multi-moda tanpa biaya negatif</h3></summary>

  <p><strong>Catatan:</strong> Menyusun model pengiriman gabungan truk, kereta barang, dan kapal dengan biaya bongkar muat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun graf berlapis multi-moda dari tabel tarif pengiriman dan menentukan kombinasi moda termurah.</p>
  <h4>Poin bahasan</h4><p>Simpul terindeks `(kota, moda)`; bobot biaya angkut antarkota; biaya bongkar muat sebagai bobot busur perpindahan moda di kota yang sama; syarat semua tarif/diskon tidak menghasilkan bobot negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berlapis $G_M$, setiap busur transfer $((u,m_1),(u,m_2))$ merepresentasikan biaya perpindahan moda $b_{u,m_1,m_2} \ge 0$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat simpul per kombinasi kota dan moda yang tersedia. 2) Tambahkan busur angkut dalam moda yang sama sesuai tarif. 3) Tambahkan busur bongkar muat antarmoda di setiap hub. 4) Gunakan sumber dan tujuan semu (atau inisialisasi multi-sumber) lalu jalankan Dijkstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Kirim barang dari kota $A$ ke $D$: truk $A\to D$ Rp900 ribu, atau kereta $A\to B$ Rp300 ribu + bongkar muat di $B$ Rp100 ribu + truk $B\to D$ Rp350 ribu = Rp750 ribu (hemat Rp150 ribu). Latihan: rancang graf berlapis untuk 3 kota dan 2 moda lalu tentukan biaya pengiriman minimum.</p>
  <h4>Batas Cakupan</h4><p>Diskon volume bertahap nonlinier atau rabat negatif tidak diizinkan dalam model Dijkstra standar ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan teknik simpul berlapis (12D) dan multi-sumber (11D).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan biaya bongkar muat saat berpindah dari kereta ke truk sehingga rute transit tampak terlalu murah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu Rute Pengiriman Kota</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh keterampilan buku — pemodelan, pelacakan tabel, rekonstruksi jalur, analisis gangguan, perbandingan metrik, dan audit optimalitas — ke dalam satu jaringan distribusi kota 8 simpul.</p>

  <details>
  <summary><h3>A. Penyusunan graf kota 8 simpul dan tabel jarak-waktu</h3></summary>

  <p><strong>Catatan:</strong> Membangun basis data kasus terpadu yang menjadi acuan tunggal untuk seluruh subbab kajian akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan simpul, arah ruas, satuan jarak/waktu, dan tidak adanya bobot negatif pada jaringan 8 simpul.</p>
  <h4>Poin bahasan</h4><p>8 titik: Depot ($D$), Pasar ($P$), Stasiun ($S$), Gudang Barat ($B$), Kawasan Industri ($I$), Pelabuhan ($L$), Kampus ($K$), dan Rumah Sakit ($R$); 13 ruas utama berbobot jarak (km) dan waktu (menit); penandaan ruas satu arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Model kasus menggunakan digraf berbobot ganda $G_8 = (V_8, E_8, w_{\text{km}}, w_{\text{mnt}})$ dengan seluruh bobot taknegatif sesuai konvensi Ahuja dkk. (1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan 8 simpul dan beri kode satu huruf. 2) Catat setiap ruas dua arah sebagai dua entri simetris atau asimetris dan ruas satu arah sebagai satu entri. 3) Verifikasi jumlah bobot dan satuan sebelum memulai analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ruas kasus: $D\text{-}P(4\text{ km}, 12\text{ mnt})$, $D\text{-}S(6\text{ km}, 9\text{ mnt})$, $P\text{-}B(5\text{ km}, 10\text{ mnt})$, $S\text{-}B(3\text{ km}, 7\text{ mnt})$, $S\text{-}I(7\text{ km}, 11\text{ mnt})$, $B\text{-}K(4\text{ km}, 8\text{ mnt})$, $I\text{-}L(5\text{ km}, 9\text{ mnt})$, $K\text{-}R(6\text{ km}, 14\text{ mnt})$, $L\text{-}R(4\text{ km}, 8\text{ mnt})$, dan seterusnya hingga lengkap 13 ruas. Latihan: periksa apakah graf kasus terhubung kuat dari $D$ ke semua 7 titik lainnya.</p>
  <h4>Batas Cakupan</h4><p>Data kota merupakan jaringan ilustrasi terukur yang dirakit untuk latihan akademik, bukan data GPS waktu nyata kota tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan data tunggal untuk subbab 18B sampai 18E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur angka jarak dan waktu saat menyalin baris data ke tabel kerja.</p>
  </details>

  <details>
  <summary><h3>B. Eksekusi Dijkstra penuh dari Depot ke 7 titik serah</h3></summary>

  <p><strong>Catatan:</strong> Menghasilkan satu tabel kerja utuh dan pohon SPT lengkap dari Depot berdasarkan metrik waktu tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh 8 iterasi Dijkstra pada $G_8$, merekonstruksi rute menuju setiap titik serah, dan memverifikasi pohon SPT.</p>
  <h4>Poin bahasan</h4><p>Urutan penguncian ke-8 simpul; beberapa kali relaksasi sukses pada simpul jauh ($K, L, R$); cetak daftar rute lengkap dan waktu tiba kumulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelacakan mengikuti penuh protokol tabel Bab 6A–6B dan rekonstruksi jalur Bab 7A (Cormen dkk., 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Inisialisasi $d[D]=0$ dan simpul lain $\infty$. 2) Lakukan 8 iterasi ekstraksi minimum dari $Q$. 3) Rekonstruksi jalur balik dari setiap titik serah ke $D$. 4) Gambar pohon SPT berakar $D$ yang memuat tepat 7 sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik terjauh dari depot $D$ adalah titik $R$ (Rumah Sakit) atau $L$ (Pelabuhan) bergantung pada kombinasi ruas yang terpilih. Latihan: verifikasi secara manual bahwa tidak ada satu pun ruas pada $G_8$ yang dapat memperpendek waktu tiba di $R$.</p>
  <h4>Batas Cakupan</h4><p>Kajian ini menghitung rute independen ke setiap titik (SPT), bukan urutan kunjungan keliling satu truk (TSP menjadi wilayah Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 4, 6, 7, dan 8 dalam satu eksekusi skala menengah.</p>
  <h4>Kesalahan umum</h4><p>Mengira rute tercepat ke $R$ sama dengan mengunjungi seluruh 7 titik secara berurutan.</p>
  </details>

  <details>
  <summary><h3>C. Analisis dampak penutupan satu jembatan utama</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketahanan jaringan $G_8$ ketika ruas jembatan terpenting tidak dapat dilewati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ulang seluruh titik terdampak, penalti waktu tempuh per titik, dan merekomendasikan jalur pengalihan.</p>
  <h4>Poin bahasan</h4><p>Penutupan satu ruas penghubung pada SPT; pemisahan simpul yang tidak terdampak versus simpul yang waktunya bertambah; penentuan ruas paling kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak penutupan jembatan $e^*$ diukur dengan vektor penalti $\Delta_v(e^*) = \delta_{G_8 - e^*}(D,v) - \delta_{G_8}(D,v)$ untuk seluruh $v \in V_8$ (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hapus jembatan kritis $e^*$ dari daftar busur $G_8$. 2) Tandai seluruh simpul di subpohon SPT di bawah $e^*$ sebagai wajib diuji ulang. 3) Jalankan ulang Dijkstra pada $G_8 - e^*$. 4) Susun tabel sebelum vs sesudah beserta selisih menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ruas jembatan berada pada jalur menuju $B, K, R$, maka penutupannya memaksa pengalihan melalui koridor $S\to I\to L$ dengan penambahan waktu tertentu. Latihan: hitung total penalti kumulatif ke seluruh 7 titik serah dan tentukan titik mana yang mengalami lonjakan waktu terbesar.</p>
  <h4>Batas Cakupan</h4><p>Pengalihan serentak oleh ratusan kendaraan yang memicu kemacetan baru di jalur alternatif tidak dimodelkan oleh graf statis ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara penuh analisis gangguan subbab 11C dan 12E.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa dampak penutupan jembatan pada dua ujung langsungnya dan lupa dampaknya terhadap simpul di hilir SPT.</p>
  </details>

  <details>
  <summary><h3>D. Optimasi waktu tempuh versus biaya bahan bakar</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan analisis keputusan manajerial dua objektif antara kecepatan kirim dan efisiensi biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun pohon SPT kedua berbasis biaya jarak (km), membandingkannya dengan SPT waktu (menit), dan menyusun rekomendasi operasional.</p>
  <h4>Poin bahasan</h4><p>Perbandingan total km dan total menit pada kedua rencana rute; penentuan titik tujuan mana yang konsisten dan mana yang rutenya berubah; skema biaya bahan bakar per km.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan fungsi komposit linier subbab 13B dan komparasi jarak-waktu subbab 12B (Ahuja dkk., 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan Dijkstra pada bobot $w_{\text{km}}$ untuk memperoleh SPT biaya. 2) Evaluasi ulang waktu tempuh pada SPT biaya tersebut. 3) Bandingkan baris demi baris terhadap SPT waktu dari 18B. 4) Berikan rekomendasi pemilihan berbasis prioritas layanan (misalnya darurat untuk Rumah Sakit).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengiriman ke Rumah Sakit ($R$) mengutamakan waktu minimum walau lebih jauh beberapa kilometer, sedangkan pasokan stok ke Gudang Barat ($B$) dapat memilih jalur lebih pendek demi menghemat bahan bakar. Latihan: susun tabel keputusan ringkas untuk 7 titik serah pada $G_8$.</p>
  <h4>Batas Cakupan</h4><p>Tarif denda keterlambatan aktual bergantung kontrak logistik masing-masing perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan Bab 12B, 13B, dan 17C ke dalam kasus akhir.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan satu metrik pasti selalu lebih unggul untuk seluruh jenis kiriman tanpa membedakan urgensi titik tujuan.</p>
  </details>

  <details>
  <summary><h3>E. Audit silang keputusan rute dan daftar periksa akhir</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan prosedur audit independen atas seluruh hasil kajian kasus $G_8$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi seluruh tabel jarak, pohon SPT, dan bukti kesimpulan menggunakan daftar periksa 5 poin bebas kesalahan.</p>
  <h4>Poin bahasan</h4><p>Cek non-negativitas bobot; cek konsistensi $d[D]=0$; cek semua pointer $\pi$ terhadap bobot busur asli; cek ketidaksamaan optimalitas tepi pada seluruh busur $G_8$; cek batas ruang lingkup (tidak melampaui ke TSP/MST).</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan syarat cukup optimalitas Ahuja dkk. (1993) dan invarian Cormen dkk. (2022), seluruh angka kasus dinyatakan terverifikasi hanya bila kelima pemeriksaan lolos tanpa satu pun pelanggaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $\min w \ge 0$ untuk seluruh bobot. 2) Periksa $d[D]=0$ dan tidak ada nilai negatif. 3) Jumlahkan bobot asli tiap lintasan hasil rekonstruksi dan cocokkan dengan $d[v]$. 4) Uji $d[v] \le d[u] + w(u,v)$ pada seluruh busur $G_8$ (baik pada kondisi normal maupun pasca-penutupan jembatan). 5) Tandai catatan batas cakupan menuju Buku 28 dan Buku 29.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar periksa ini menandai penuntasan buku: apabila seluruh 13 ruas di kedua kondisi memenuhi $d[v] \le d[u] + w(u,v)$ dan seluruh rekonstruksi cocok, laporan kajian kasus siap diserahkan. Latihan: lakukan audit silang mandiri terhadap satu kajian rute 6 simpul buatan sendiri menggunakan 5 butir periksa yang sama.</p>
  <h4>Batas Cakupan</h4><p>Prosedur audit hanya memvalidasi model matematis yang dibangun; kesesuaian data lapangan tetap memerlukan verifikasi survei langsung.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 27 dan mengarahkan pembaca ke kelanjutan rumpun pada Buku 28 (BFS dan DFS) serta Buku 29 (Tukang Pos dan TSP).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan laporan selesai hanya karena hasil tabel terlihat rapi tanpa menguji seluruh sisi non-pohon terhadap ketidaksamaan optimalitas.</p>
  </details>

</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li>Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993). <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall. ISBN 978-0-13-617549-0.</li>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em>. Graduate Texts in Mathematics, Vol. 244. Springer, London. DOI: 10.1007/978-1-84628-970-5.</li>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em> (4th ed.). The MIT Press. ISBN 978-0-262-04630-5. (Bab 22: Single-Source Shortest Paths; Bab 23: All-Pairs Shortest Paths).</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed.). Graduate Texts in Mathematics, Vol. 173. Springer-Verlag. ISBN 978-3-662-53621-6; DOI: 10.1007/978-3-662-53622-3.</li>
  <li>Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. <em>Numerische Mathematik</em>, 1, 269–271. DOI: 10.1007/BF01386390.</li>
  <li>Fredman, M. L., &amp; Tarjan, R. E. (1987). Fibonacci heaps and their uses in improved network optimization algorithms. <em>Journal of the ACM</em>. DOI: 10.1145/28869.28874.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
</ul>
