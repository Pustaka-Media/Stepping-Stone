<h1>Graf Planar dan Formula Euler</h1>

<h2>Identitas Buku dan Batas Cakupan</h2>
<ul>
  <li><strong>Bidang:</strong> 01. MATEMATIKA</li>
  <li><strong>Cabang:</strong> Matematika Diskrit</li>
  <li><strong>Rumpun:</strong> 04. Teori Graf Dasar</li>
  <li><strong>Berkas:</strong> Blueprint Buku 22.md</li>
  <li><strong>Struktur:</strong> 20 bab, 105 subbab (seluruh subbab memuat 7 label wajib dan 1 label opsional <em>Kesalahan umum</em> di posisi terakhir)</li>
</ul>
<p><strong>Batas Cakupan:</strong> graf planar dan formula Euler — definisi graf planar versus graf bidang, Teorema Kurva Jordan dan proyeksi stereografis, derajat muka dan lema jabat tangan untuk muka, formula Euler $v - e + f = 2$ dan $v - e + f = c + 1$ beserta pembuktian formalnya, batas sisi $e \le 3v - 6$, graf planar bipartit dan batas berbasis <em>girth</em>, batas derajat minimum $\delta(G) \le 5$ dan degenerasi-5, pembuktian ketakplanaran $K_5$ dan $K_{3,3}$, graf planar maksimal (triangulasi) dan jaringan Apollonian, polihedron cembung dan lima bangun Platonik, graf dual geometris $G^*$ dan dualitas siklus–<em>cutset</em>, graf dual diri, subdivisi tepi dan Teorema Kuratowski, kontraksi tepi/minor dan Teorema Wagner, graf planar luar (<em>outerplanar</em>), penggambaran garis lurus (Teorema Fáry) dan representasi kombinatorik, algoritma pengujian planaritas (DFS, penguraian bikoneks, dan Hopcroft–Tarjan), serta bilangan persilangan (<em>crossing number</em>), ketebalan graf, dan studi kasus sintesis. Dasar terminologi graf, derajat, keterhubungan, lintasan, siklus, dan isomorfisme menjadi milik Buku 17–21; teori pewarnaan graf lengkap (bilangan kromatik, Teorema Empat Warna secara mendalam, dan pewarnaan sisi) menjadi milik Buku 23 (<em>Pewarnaan Graf dan Aplikasi Dasar</em>); penanaman pada permukaan bergenus tinggi secara formal berada di bidang Geometri dan Topologi.</p>

<h2>Daftar Bab Buku 22</h2>
<ol>
  <li>Bab 1: Gagasan Graf Planar dan Penggambaran Tanpa Persilangan (5 subbab)</li>
  <li>Bab 2: Representasi Geometri, Kurva Jordan, dan Topologi Dasar Bidang (5 subbab)</li>
  <li>Bab 3: Muka (Faces), Derajat Muka, dan Penguraian Wilayah (5 subbab)</li>
  <li>Bab 4: Formula Euler untuk Graf Planar Terhubung (v - e + f = 2) (6 subbab)</li>
  <li>Bab 5: Perumuman Formula Euler untuk Graf Tak Terhubung (v - e + f = c + 1) (5 subbab)</li>
  <li>Bab 6: Pembuktian Formal Formula Euler (Induksi Sisi, Pohon Rentang, Dual) (5 subbab)</li>
  <li>Bab 7: Batas Jumlah Sisi pada Graf Planar Sederhana (e ≤ 3v - 6) (5 subbab)</li>
  <li>Bab 8: Graf Planar Bipartit dan Batas Lingkar (e ≤ 2v - 4, Girth g) (6 subbab)</li>
  <li>Bab 9: Sifat Derajat Minimum (δ(G) ≤ 5) dan Akibat Ekstremal (5 subbab)</li>
  <li>Bab 10: Bukti Ketakplanaran K5 dan K3,3 dengan Formula Euler (5 subbab)</li>
  <li>Bab 11: Graf Planar Maksimal, Triangulasi, dan Sifat Struktural (5 subbab)</li>
  <li>Bab 12: Polihedron Cembung dan Klasifikasi Lima Bangun Platonik (6 subbab)</li>
  <li>Bab 13: Graf Dual Geometris (G*) dan Dualitas Sisi-Muka (5 subbab)</li>
  <li>Bab 14: Sifat Aljabar Dualitas, Dual Diri (Self-Dual), dan Jembatan vs Loop (5 subbab)</li>
  <li>Bab 15: Subdivisi Tepi, Homeomorfisme, dan Teorema Kuratowski (5 subbab)</li>
  <li>Bab 16: Kontraksi Tepi, Minor Graf, dan Teorema Wagner (6 subbab)</li>
  <li>Bab 17: Graf Planar Luar (Outerplanar) dan Kriteria K4 / K2,3 (5 subbab)</li>
  <li>Bab 18: Penggambaran Garis Lurus (Teorema Fáry) dan Representasi Kombinatorik (5 subbab)</li>
  <li>Bab 19: Algoritma Pengujian Planaritas (DFS, Hopcroft-Tarjan, Penguraian Bikonet) (5 subbab)</li>
  <li>Bab 20: Bilangan Persilangan (Crossing Number), Ketebalan, dan Studi Kasus Sintesis (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Graf Planar dan Penggambaran Tanpa Persilangan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini membedakan secara tegas antara sifat abstrak keterplanaran suatu graf dan satu gambar bidang tertentu (embedding). Pembaca berlatih mengenali gambar ekuivalen, menghindari ilusi persilangan palsu pada graf kecil seperti K4, dan memetakan contoh nyata jaringan sirkuit serta utilitas tanpa persilangan.</p>

  <details>
  <summary><h3>A. Definisi graf planar vs penggambaran bidang (plane graph)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan graf planar (sifat abstrak) dari graf bidang (embedding geometris spesifik tanpa persilangan sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan graf planar (sifat abstrak) dari graf bidang (embedding geometris spesifik tanpa persilangan sisi).</p>
  <h4>Poin bahasan</h4><p>Graf $G=(V,E)$ disebut planar bila terdapat minimal satu penggambaran di bidang $\mathbb{R}^2$ tanpa dua sisi berpotongan kecuali di simpul ujung bersama.; Penggambaran spesifik tanpa persilangan disebut graf bidang (plane graph) atau embedding planar.; Satu graf planar dapat memiliki banyak penggambaran bidang yang berbeda secara visual namun isomorfik secara kombinatorik.; Persilangan sisi pada satu gambar tertentu belum membuktikan graf itu tak planar. (Rujukan: West (2001), Bab 6.1 (Embeddings and Euler's Formula); Diestel (2017), Bab 4.2 (Plane graphs).)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf $G=(V,E)$ disebut planar bila terdapat minimal satu penggambaran di bidang $\mathbb{R}^2$ tanpa dua sisi berpotongan kecuali di simpul ujung bersama. Notasi baku mengikuti West (2001), Bab 6.1 (Embeddings and Euler's Formula); Diestel (2017), Bab 4.2 (Plane graphs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji awal planaritas: (1) identifikasi himpunan $V$ dan $E$; (2) hitung persilangan interior $c(D)$ pada gambar $D$; (3) jika $c(D)=0$, graf terbukti planar; jika $c(D)>0$, coba relokasi sisi melengkung di luar siklus luar sebelum menyimpulkan tak planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_4$ yang digambar sebagai persegi dengan dua diagonal tampak bersilangan di tengah; memindahkan satu diagonal ke luar menghasilkan graf bidang dengan 0 persilangan. Latihan: apakah $K_4$ yang digambar dengan dua diagonal tetap tergolong graf planar? (jawab: ya, karena terdapat embedding lain tanpa persilangan; gambar bersilangan itu hanya bukan graf bidang).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas embedding pada torus, bola-pegangan, atau permukaan bergenus $g \ge 1$ (ranah Geometri/Topologi).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi istilah untuk seluruh Bab 2–20 dan memisahkan cakupan dari pewarnaan peta (Buku 23).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satu gambar yang memiliki persilangan dengan bukti bahwa graf tersebut tak planar.</p>
  </details>

  <details>
  <summary><h3>B. Representasi simpul, lengkungan sisi, dan konvensi graf sederhana</h3></summary>

  <p><strong>Catatan:</strong> Memahami syarat teknis agar suatu gambar sah sebagai embedding planar bagi graf sederhana maupun multigraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami syarat teknis agar suatu gambar sah sebagai embedding planar bagi graf sederhana maupun multigraf.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul dipetakan ke titik berbeda di $\mathbb{R}^2$; setiap sisi dipetakan ke kurva kontinu sederhana (tidak memotong diri sendiri) yang menghubungkan dua titik ujungnya.; Dua sisi tidak boleh melintasi titik interior simpul ketiga.; Pada graf sederhana, tidak ada loop maupun sisi paralel; konvensi ini dipakai untuk batas sisi Bab 7–8.; Loop dan sisi paralel tetap sah pada graf planar umum dan penting untuk graf dual di Bab 13–14. (Rujukan: Bondy & Murty (2008), Bab 10.1 (Plane Graphs); Wilson (1996), Bab 5, §12 (Planar graphs).)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap simpul dipetakan ke titik berbeda di $\mathbb{R}^2$; setiap sisi dipetakan ke kurva kontinu sederhana (tidak memotong diri sendiri) yang menghubungkan dua titik ujungnya. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.1 (Plane Graphs); Wilson (1996), Bab 5, §12 (Planar graphs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat gambar sah: $f(u)\ne f(v)$ untuk $u\ne v$; interior kurva $\gamma(e)$ saling lepas untuk $e_1\ne e_2$; serta $\gamma(e)$ tidak memuat $f(w)$ untuk $w$ bukan ujung $e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segitiga $C_3$ dengan 1 loop pada satu simpul dan 1 sisi paralel tetap planar (cukup gambar loop di muka luar dan sisi paralel sejajar melengkung). Latihan: berapa banyak sisi yang mungkin menyentuh simpul derajat 3 dalam gambar sah? (jawab: tepat 3 ujung sisi, tanpa menimpa titik simpul lain).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi analitik kurva poligonal/splin masuk ke Bab 2 dan Bab 18 (Teorema Fáry).</p>
  <h4>Keterkaitan</h4><p>Memastikan definisi konsisten saat menghitung derajat simpul dan derajat muka pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggambar sisi yang melewati simpul lain sebagai jalan pintas sehingga mengaburkan ketetanggaan asli.</p>
  </details>

  <details>
  <summary><h3>C. Menggambar ulang graf kecil tanpa persilangan ($K_4$, $K_{2,3}$, $Q_3$)</h3></summary>

  <p><strong>Catatan:</strong> Melatih intuisi spasial dengan merekonstruksi gambar bidang dari graf-graf kanonis kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih intuisi spasial dengan merekonstruksi gambar bidang dari graf-graf kanonis kecil.</p>
  <h4>Poin bahasan</h4><p>$K_4$ ($v=4, e=6$): satu simpul ditempatkan di dalam segitiga tiga simpul lainnya.; $K_{2,3}$ ($v=5, e=6$): dua simpul satu partisi diletakkan di kutub atas dan bawah, tiga simpul lainnya berderet di tengah.; Kubus $Q_3$ ($v=8, e=12$): satu siklus $C_4$ kecil di dalam siklus $C_4$ besar dengan empat sisi penghubung radial.; Strategi umum: tarik satu sisi yang melintang ke wilayah luar (unbounded region) atau tata ulang simpul dalam lapisan konsentris. (Rujukan: Rosen (2019), Bab 10.7 (Planar Graphs); Chartrand & Zhang (2012), Bab 9.1 (Planar Graphs).)</p>
  <h4>Definisi &amp; notasi</h4><p>$K_4$ ($v=4, e=6$): satu simpul ditempatkan di dalam segitiga tiga simpul lainnya. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Planar Graphs); Chartrand & Zhang (2012), Bab 9.1 (Planar Graphs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penataan konsentris: (1) pilih siklus terpanjang $C$; (2) tempatkan $C$ sebagai poligon luar; (3) kelompokkan sisi tali (chord) ke dua himpunan yang tak saling berpotongan: sisi dalam dan sisi luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $Q_3$, gambar proyeksi 3D biasanya memiliki 2 persilangan; menata ulang sebagai dua persegi konsentris menghasilkan 0 persilangan. Latihan: berapa jumlah persilangan minimum pada gambar bidang graf roda $W_5$ ($v=6, e=10$)? (jawab: 0 persilangan, karena setiap graf roda $W_n$ selalu planar dengan satu pusat di dalam siklus $C_n$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketakplanaran $K_5$ dan $K_{3,3}$ ditunda hingga Bab 10 setelah formula Euler tersedia.</p>
  <h4>Keterkaitan</h4><p>Contoh $K_4$ dan $Q_3$ dipakai ulang saat memverifikasi formula Euler (Bab 4) dan bangun Platonik (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap gambar proyeksi tiga dimensi kubus $Q_3$ sebagai bukti bahwa $Q_3$ tak planar.</p>
  </details>

  <details>
  <summary><h3>D. Masalah klasik tiga rumah dan tiga utilitas (K_{3,3})</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan teka-teki klasik utilitas ke dalam graf bipartit lengkap $K_{3,3}$ dan memahami mengapa usaha coba-coba selalu gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan teka-teki klasik utilitas ke dalam graf bipartit lengkap $K_{3,3}$ dan memahami mengapa usaha coba-coba selalu gagal.</p>
  <h4>Poin bahasan</h4><p>Tiga rumah ($R_1, R_2, R_3$) harus dihubungkan ke tiga utilitas (air, listrik, gas) tanpa pipa/kabel saling menyilang.; Model grafnya adalah $K_{3,3}$ dengan $v=6$ simpul, $e=9$ sisi, dan tanpa siklus ganjil (bipartit).; Percobaan menggambar 8 sisi pertama selalu dapat dilakukan tanpa persilangan, menyisakan satu pasangan simpul terpisah oleh siklus tertutup.; Kegagalan empiris memberi motivasi perlunya bukti matematis formal berbasis formula Euler. (Rujukan: Rosen (2019), Bab 10.7 (Contoh 1: Three Houses and Three Utilities); Wilson (1996), Bab 2, §4 (Three puzzles).)</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga rumah ($R_1, R_2, R_3$) harus dihubungkan ke tiga utilitas (air, listrik, gas) tanpa pipa/kabel saling menyilang. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Contoh 1: Three Houses and Three Utilities); Wilson (1996), Bab 2, §4 (Three puzzles).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model bipartit $K_{3,3}$: $V = \{R_1,R_2,R_3\} \cup \{A,L,G\}$, $E = \{R_i U_j : 1\le i,j\le 3\}$, sehingga $|V|=6$, $|E|=9$, dan girth $g=4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggambar siklus $R_1-A-R_2-L-R_3-G-R_1$ (6 sisi) membagi bidang menjadi dalam dan luar; menambahkan $R_1-L$ (dalam) dan $R_2-G$ (luar) membuat $R_3$ dan $A$ terpisah di dua sisi berlawanan. Latihan: setelah 8 sisi $K_{3,3}$ terpasang tanpa silang, minimal berapa persilangan timbul saat memasang sisi ke-9? (jawab: tepat 1 persilangan).</p>
  <h4>Batas Cakupan</h4><p>Bukti formal ketakplanaran $K_{3,3}$ dibahas lengkap pada Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju teorema Kuratowski (Bab 15) dan bilangan persilangan (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Melompati kesimpulan dari kegagalan gambar manual ke bukti formal tanpa menggunakan pemisahan siklus Jordan.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi awal: tata letak PCB, jaringan pipa, dan peta transportasi</h3></summary>

  <p><strong>Catatan:</strong> Mengenali konteks rekayasa di mana penghindaran persilangan sisi menjadi kendala desain utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali konteks rekayasa di mana penghindaran persilangan sisi menjadi kendala desain utama.</p>
  <h4>Poin bahasan</h4><p>Pada papan sirkuit tercetak (PCB) satu lapis, jalur tembaga tidak boleh saling bersilangan agar tidak terjadi korsleting.; Pada jaringan utilitas air/gas bawah tanah satu bidang, persilangan menuntut jembatan/sambungan khusus yang menambah biaya.; Peta rute kereta atau metro disederhanakan ke representasi planar atau hampir-planar untuk keterbacaan visual.; Jika graf tidak planar, rekayasa memakai banyak lapis (ketebalan graf, Bab 20) atau lubang tembus (via). (Rujukan: Rosen (2019), Bab 10.7 (Pengantar aplikasi PCB); Bondy & Murty (2008), Bab 10.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada papan sirkuit tercetak (PCB) satu lapis, jalur tembaga tidak boleh saling bersilangan agar tidak terjadi korsleting. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Pengantar aplikasi PCB); Bondy & Murty (2008), Bab 10.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan masalah fisik: komponen/stasiun $\to V$, kabel/jalur/pipa $\to E$, jumlah lapis minimum $\to$ ketebalan graf $\theta(G)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah modul elektronik menghubungkan 4 pin inti ke semua pin lain ($K_4$, 6 jalur); jalur dapat dicetak dalam 1 lapis PCB tanpa via. Latihan: jika sebuah modul mensyaratkan koneksi penuh antara 5 pin ($K_5$, 10 jalur), cukupkah 1 lapis PCB? (jawab: tidak, karena $K_5$ tak planar sehingga butuh minimal 2 lapis atau 1 via).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketebalan graf dan algoritma routing PCB mendalam berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi praktis konsep graf planar dan bilangan persilangan (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kendala graf paralel pada PCB multilapis sehingga mengasumsikan semua jaringan harus planar satu lapis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Representasi Geometri, Kurva Jordan, dan Topologi Dasar Bidang</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan dasar geometris yang tepat secukupnya agar pembuktian Euler dan pemisahan muka tidak bergantung pada intuisi kabur. Fokusnya adalah kurva Jordan, pembagian bidang oleh siklus tertutup, stereografi bola–bidang, serta kesetaraan gambar di bidang dan permukaan bola.</p>

  <details>
  <summary><h3>A. Kurva tertutup sederhana dan Teorema Kurva Jordan</h3></summary>

  <p><strong>Catatan:</strong> Memahami pernyataan Teorema Kurva Jordan sebagai aksioma geometris pemisah bidang bagi setiap siklus graf bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pernyataan Teorema Kurva Jordan sebagai aksioma geometris pemisah bidang bagi setiap siklus graf bidang.</p>
  <h4>Poin bahasan</h4><p>Kurva Jordan (simple closed curve) adalah citra kontinu injektif dari lingkaran $S^1$ di $\mathbb{R}^2$.; Teorema Kurva Jordan menyatakan setiap kurva Jordan $J$ mempartisi $\mathbb{R}^2 \setminus J$ menjadi tepat dua komponen terhubung terbuka: interior (terbatas) dan eksterior (tak terbatas).; Setiap lintasan kontinu dari satu titik di interior ke satu titik di eksterior wajib memotong $J$.; Dalam graf bidang, setiap siklus $C$ membentuk kurva Jordan yang memisahkan sisa graf menjadi bagian dalam dan luar. (Rujukan: Diestel (2017), Bab 4.1 (Topological prerequisites); Bondy & Murty (2008), Bab 10.1 (Jordan Curve Theorem).)</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva Jordan (simple closed curve) adalah citra kontinu injektif dari lingkaran $S^1$ di $\mathbb{R}^2$. Notasi baku mengikuti Diestel (2017), Bab 4.1 (Topological prerequisites); Bondy & Murty (2008), Bab 10.1 (Jordan Curve Theorem).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pernyataan operasional: untuk setiap siklus $C$ dalam graf bidang $G$, $\mathbb{R}^2 \setminus C = \operatorname{int}(C) \sqcup \operatorname{ext}(C)$, dengan $\partial(\operatorname{int}(C)) = \partial(\operatorname{ext}(C)) = C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus $C_4$ pada $K_{2,3}$ memisahkan titik satu di interior dari sisa simpul jika digambar sebagai persegi. Latihan: berapa banyak komponen terbuka yang dihasilkan oleh sebuah siklus tunggal $C_6$ pada bidang $\mathbb{R}^2$? (jawab: 2 komponen, yaitu 1 daerah terbatas dan 1 daerah tak terbatas).</p>
  <h4>Batas Cakupan</h4><p>Bukti topologi penuh Teorema Kurva Jordan (menggunakan homologi/homotopi) adalah ranah Topologi Aljabar, bukan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam bukti ketakplanaran $K_5$/$K_{3,3}$ (Bab 10) dan pemisahan induksi formula Euler (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva yang menyentuh dirinya sendiri (bentuk angka 8) sebagai kurva Jordan tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Proyeksi stereografis: kesetaraan bidang $\mathbb{R}^2$ dan bola $S^2$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa memilih muka luar pada graf bidang bersifat arbitrer melalui proyeksi stereografis dari bola $S^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa memilih muka luar pada graf bidang bersifat arbitrer melalui proyeksi stereografis dari bola $S^2$.</p>
  <h4>Poin bahasan</h4><p>Proyeksi stereografis memetakan $S^2 \setminus \{N\}$ secara homeomorfik ke $\mathbb{R}^2$, dengan kutub utara $N$ menuju tak hingga.; Suatu graf dapat digambar tanpa persilangan di $\mathbb{R}^2$ jika dan hanya jika dapat digambar tanpa persilangan di permukaan bola $S^2$.; Dengan memutar bola sehingga $N$ berada di dalam muka $f$ mana pun, muka $f$ berubah menjadi muka tak terbatas (muka luar).; Kesimpulan: tidak ada muka yang secara intrinsik 'luar'; semua muka diperlakukan simetris dalam formula Euler. (Rujukan: West (2001), Bab 6.1 (Embeddings on the sphere); Diestel (2017), Bab 4.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi stereografis memetakan $S^2 \setminus \{N\}$ secara homeomorfik ke $\mathbb{R}^2$, dengan kutub utara $N$ menuju tak hingga. Notasi baku mengikuti West (2001), Bab 6.1 (Embeddings on the sphere); Diestel (2017), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus stereografi dari kutub $(0,0,1)$: $(x,y,z) \mapsto \left(\dfrac{x}{1-z}, \dfrac{y}{1-z}\right)$ untuk $z \ne 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kubus $Q_3$ di bola, ke-6 muka persegi identik; memproyeksikan dari tengah salah satu muka menghasilkan diagram dua persegi konsentris. Latihan: jika graf bidang $G$ memiliki 5 muka berbeda ukuran, berapa banyak pilihan gambar bidang yang menempatkan masing-masing muka menjadi muka luar? (jawab: 5 pilihan gambar, satu untuk tiap muka).</p>
  <h4>Batas Cakupan</h4><p>Permukaan non-bola (torus, bidang proyektif, botol Klein) termasuk kajian Topologi/Geometri.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar simetri muka pada graf dual (Bab 13) dan polihedron Platonik (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira muka luar harus memiliki derajat terbesar atau dikecualikan dari penjumlahan derajat muka.</p>
  </details>

  <details>
  <summary><h3>C. Embedding poligonal vs kurva kontinu bebas</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui kesetaraan antara embedding kurva kontinu sebarang dan kurva patah-patah (poligonal) dalam teori graf planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kesetaraan antara embedding kurva kontinu sebarang dan kurva patah-patah (poligonal) dalam teori graf planar.</p>
  <h4>Poin bahasan</h4><p>Kurva patologis seperti pengisi ruang dapat dihindari dengan membatasi sisi graf sebagai lintasan poligonal (gabungan hingga segmen garis lurus).; Diestel mendefinisikan graf bidang langsung memakai busur poligonal (polygonal arcs) agar Teorema Kurva Jordan poligonal lebih elementer.; Setiap embedding kurva poligonal dapat dideformasi menjadi embedding segmen garis lurus tunggal untuk graf sederhana (preview Teorema Fáry Bab 18).; Pendekatan poligonal menjaga pembuktian tetap ketat tanpa memerlukan analisis real tingkat lanjut. (Rujukan: Diestel (2017), Bab 4.1 (Polygonal arcs); Bondy & Murty (2008), Bab 10.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva patologis seperti pengisi ruang dapat dihindari dengan membatasi sisi graf sebagai lintasan poligonal (gabungan hingga segmen garis lurus). Notasi baku mengikuti Diestel (2017), Bab 4.1 (Polygonal arcs); Bondy & Murty (2008), Bab 10.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria arc poligonal: $\gamma_e(t)$ kontinu sepotong-sepotong linear dengan titik sudut (bend) berhingga; simpul hanya muncul di $t=0$ dan $t=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengkungan setengah lingkaran di luar segitiga dapat diganti dua segmen garis lurus patah tanpa menciptakan persilangan baru. Latihan: minimal berapa segmen lurus diperlukan untuk menggambar busur melengkung mengelilingi satu simpul penghalang? (jawab: 2 segmen lurus).</p>
  <h4>Batas Cakupan</h4><p>Algoritma komputasi gambar garis lurus dan Teorema Fáry dibahas lengkap di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan alasan matematis di Bab 3 (pembentukan muka) dan Bab 6 (bukti Euler).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan definisi lengkungan bebas tanpa mengecualikan titik temu tak hingga (titik kumpul).</p>
  </details>

  <details>
  <summary><h3>D. Equivalensi kombinatorik embedding (sistem rotasi siklik)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan embedding planar secara murni kombinatorik melalui urutan siklik sisi di sekeliling setiap simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan embedding planar secara murni kombinatorik melalui urutan siklik sisi di sekeliling setiap simpul.</p>
  <h4>Poin bahasan</h4><p>Pada graf bidang terhubung, urutan searah jarum jam (clockwise) sisi-sisi insiden di setiap simpul mendefinisikan sistem rotasi.; Dua gambar bidang disebut ekuivalen kombinatorik bila memiliki sistem rotasi yang sama (dan batas muka luar yang sama bila di $\mathbb{R}^2$).; Graf terhubung-3 ($3$-connected) memiliki embedding bola yang unik (sampai pembalikan orientasi cermin) berdasarkan Teorema Whitney.; Graf yang hanya terhubung-2 dapat memiliki banyak embedding bola non-ekuivalen karena komponen dapat dibalik (flip). (Rujukan: Bondy & Murty (2008), Bab 10.2 (Rotation systems); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf bidang terhubung, urutan searah jarum jam (clockwise) sisi-sisi insiden di setiap simpul mendefinisikan sistem rotasi. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Rotation systems); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah permutasi siklik di simpul $v$ berderajat $d(v)$: $(d(v)-1)!$ untuk $d(v)\ge 1$; jika cermin dianggap sama, $\frac{1}{2}(d(v)-1)!$ untuk $d(v)\ge 3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_4$ adalah graf terhubung-3, sehingga urutan muka pada bola selalu empat segitiga identik. Latihan: pada simpul berderajat 4, berapa banyak urutan siklik berbeda yang mungkin untuk ke-4 sisi insidennya (membedakan orientasi CW dan CCW)? (jawab: $(4-1)! = 3! = 6$ urutan siklik).</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh Teorema Keunikan Whitney dibahas ringkas pada Bab 18 dan detailnya dirujuk ke Diestel.</p>
  <h4>Keterkaitan</h4><p>Struktur sistem rotasi dipakai oleh komputer untuk merepresentasikan graf planar dalam algoritma Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap graf planar memiliki hanya satu embedding bola yang unik padahal syaratnya adalah terhubung-3.</p>
  </details>

  <details>
  <summary><h3>E. Komponen terhubung dan pengaruh jembatan terhadap wilayah</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana penghapusan jembatan (cut-edge) dan titik potong memengaruhi tata letak wilayah pada bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana penghapusan jembatan (cut-edge) dan titik potong memengaruhi tata letak wilayah pada bidang.</p>
  <h4>Poin bahasan</h4><p>Jembatan (bridge) adalah sisi yang penghapusannya menambah jumlah komponen terhubung graf.; Suatu sisi pada graf bidang merupakan jembatan jika dan hanya jika kedua sisi lengkungnya berbatasan dengan muka yang sama.; Jembatan tidak pernah membagi satu muka menjadi dua muka terpisah; ia justru menyumbang $2$ pada derajat muka tunggal tersebut.; Pohon (tree) seluruh sisinya adalah jembatan sehingga selalu hanya memiliki $f=1$ muka tunggal (muka luar). (Rujukan: West (2001), Bab 6.1 (Prop. tentang bridge dan muka); Diestel (2017), Bab 4.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan (bridge) adalah sisi yang penghapusannya menambah jumlah komponen terhubung graf. Notasi baku mengikuti West (2001), Bab 6.1 (Prop. tentang bridge dan muka); Diestel (2017), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fakta pemisahan: $e$ terletak pada siklus $\iff$ $e$ bukan jembatan $\iff$ $e$ memisahkan dua muka berbeda. Jika $e$ jembatan, kedua sisinya milik muka yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan $P_4$ ($v=4, e=3$) hanya memiliki 1 muka tak terbatas dengan derajat muka $2\times 3 = 6$. Latihan: pohon bintang $K_{1,5}$ ($v=6, e=5$) memiliki berapa muka dan berapa derajat muka tunggalnya? (jawab: 1 muka, dengan derajat $2\times 5 = 10$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Tarjan pencarian jembatan secara umum (ranah Bab 19 sebatas kebutuhan bikonexitas).</p>
  <h4>Keterkaitan</h4><p>Kunci memahami derajat muka di Bab 3 dan langkah induksi bukti Euler di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kontribusi jembatan ke derajat muka hanya sekali, bukan dua kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Muka (Faces), Derajat Muka, dan Penguraian Wilayah</h2></summary>

<p><strong>Catatan:</strong> Sebelum merumuskan hubungan v, e, dan f, pembaca wajib menguasai pengertian formal muka (region), batas muka (facial walk), serta identitas jabat tangan bagi muka. Bab ini juga memisahkan penghitungan sisi jembatan agar bebas dari kekeliruan ganda.</p>

  <details>
  <summary><h3>A. Definisi muka (region), muka terbatas, dan muka tak terbatas</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan muka sebagai komponen terhubung terbuka dari komplemen gambar graf di bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan muka sebagai komponen terhubung terbuka dari komplemen gambar graf di bidang.</p>
  <h4>Poin bahasan</h4><p>Muka (face/region) graf bidang $G$ adalah komponen terhubung maksimal dari $\mathbb{R}^2 \setminus G$.; Himpunan semua muka dilambangkan $F(G)$ dengan kardinalitas $f = |F(G)|$.; Di $\mathbb{R}^2$, tepat satu muka bersifat tak terbatas (muka luar / unbounded face), sedangkan $f-1$ muka sisanya terbatas.; Untuk graf tanpa siklus (hutan/pohon/titik terisolasi), seluruh bidang menyatu menjadi tepat $f=1$ muka tak terbatas. (Rujukan: Diestel (2017), Bab 4.2 (Faces of plane graphs); Rosen (2019), Bab 10.7 (Regions).)</p>
  <h4>Definisi &amp; notasi</h4><p>Muka (face/region) graf bidang $G$ adalah komponen terhubung maksimal dari $\mathbb{R}^2 \setminus G$. Notasi baku mengikuti Diestel (2017), Bab 4.2 (Faces of plane graphs); Rosen (2019), Bab 10.7 (Regions).</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi: $F(G) = \pi_0(\mathbb{R}^2 \setminus G)$, di mana $f_{\text{terbatas}} = f - 1$ untuk setiap graf bidang hingga $G$ di $\mathbb{R}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus $C_5$ membagi bidang menjadi 2 muka: 1 daerah segilima terbatas di dalam dan 1 daerah tak terbatas di luar. Latihan: graf dua segitiga saling lepas ($2K_3$) di bidang memiliki berapa muka terbatas dan berapa total muka? (jawab: 2 muka terbatas dan 1 muka tak terbatas, total $f=3$ muka).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas konsep muka ke sel 2D kompleks CW umum pada manifold berdimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Notasi $f = |F(G)|$ dipakai konsisten di seluruh Bab 4–20.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung muka luar (unbounded region) saat menentukan nilai $f$.</p>
  </details>

  <details>
  <summary><h3>B. Batas muka (boundary walk) dan panjang derajat muka $\deg(f_i)$</h3></summary>

  <p><strong>Catatan:</strong> Menentukan batas muka sebagai jalan tertutup (closed walk) dan menghitung derajat setiap muka secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas muka sebagai jalan tertutup (closed walk) dan menghitung derajat setiap muka secara presisi.</p>
  <h4>Poin bahasan</h4><p>Batas muka $f_i$ adalah gabungan simpul dan sisi yang bersentuhan langsung dengan komponen terbuka $f_i$.; Jika $G$ terhubung, batas setiap muka merupakan satu jalan tertutup (facial walk); jembatan dilalui tepat dua kali.; Derajat muka $\deg(f_i)$ (atau panjang muka $\ell(f_i)$) adalah jumlah sisi yang dilalui sepanjang jalan batasnya (jembatan dihitung dua kali, loop dihitung sekali per sisi muka yang disentuh).; Pada graf sederhana terhubung dengan minimal satu siklus, setiap muka memiliki $\deg(f_i) \ge 3$. (Rujukan: West (2001), Bab 6.1 (Length of a face); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas muka $f_i$ adalah gabungan simpul dan sisi yang bersentuhan langsung dengan komponen terbuka $f_i$. Notasi baku mengikuti West (2001), Bab 6.1 (Length of a face); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk graf bidang terhubung dengan $e \ge 1$, $\deg(f_i) =$ banyak sisi pada facial walk $f_i$ (jembatan $+2$ pada muka tunggalnya; non-jembatan $+1$ pada masing-masing dari dua muka berbeda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf $C_3$ dengan 1 daun (ekor) terhubung di luar segitiga ($v=4, e=4$): muka dalam memiliki $\deg(f_1)=3$; muka luar menelusuri segitiga (3 sisi) plus ekor pulang-pergi (2), sehingga $\deg(f_2)=5$. Latihan: cek jumlah derajat muka pada graf tersebut! (jawab: $3 + 5 = 8 = 2e$, karena $e=4$).</p>
  <h4>Batas Cakupan</h4><p>Batas muka pada graf tak terhubung terdiri dari beberapa komponen tertutup (disjoint walks).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung identitas jabat tangan muka pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang muka hanya dengan jumlah sisi unik tanpa menggandakan jembatan yang kedua sisinya menghadap muka sama.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Jabat Tangan untuk Muka ($\sum \deg(f_i) = 2e$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan dan menggunakan identitas jumlah derajat seluruh muka sama dengan dua kali banyak sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menggunakan identitas jumlah derajat seluruh muka sama dengan dua kali banyak sisi.</p>
  <h4>Poin bahasan</h4><p>Setiap sisi graf bidang memiliki dua sisi geometris (kiri dan kanan saat ditelusuri).; Masing-masing sisi geometris berhadapan dengan tepat satu muka: dua muka berbeda jika bukan jembatan, atau muka yang sama dua kali jika jembatan.; Akibatnya, penjumlahan derajat semua muka selalu menghasilkan $\sum_{f \in F} \deg(f) = 2e$.; Identitas ini sejajar langsung dengan Lemma Jabat Tangan simpul: $\sum_{v \in V} \deg(v) = 2e$. (Rujukan: Rosen (2019), Bab 10.7 (Degree of a region); West (2001), Bab 6.1 (Prop. 6.1.20).)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sisi graf bidang memiliki dua sisi geometris (kiri dan kanan saat ditelusuri). Notasi baku mengikuti Rosen (2019), Bab 10.7 (Degree of a region); West (2001), Bab 6.1 (Prop. 6.1.20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas dasar: $\sum_{i=1}^{f} \deg(f_i) = 2e$, sehingga rata-rata derajat muka adalah $\bar{\ell} = \dfrac{2e}{f}$ (untuk $f\ge 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kubus $Q_3$ ($v=8, e=12, f=6$) memiliki 6 muka segiempat masing-masing berderajat 4; jumlah derajat $= 6\times 4 = 24 = 2(12)$. Latihan: sebuah graf planar terhubung mempunyai 8 muka, masing-masing dibatasi segitiga kecuali 2 muka berderajat 5; hitung banyak sisinya! (jawab: $\sum \deg(f) = 6(3) + 2(5) = 28$, maka $e = 28/2 = 14$).</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk semua graf bidang hingga (terhubung maupun tak terhubung), termasuk multigraf dengan loop.</p>
  <h4>Keterkaitan</h4><p>Sangat penting dalam pembuktian batas sisi $e \le 3v-6$ (Bab 7) dan $e \le 2v-4$ (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengira loop hanya menyumbang 1 ke total $\sum \deg(f)$ padahal satu loop menyentuh dua wilayah (1 di dalam loop, 1 di luar) sehingga tetap menyumbang 2.</p>
  </details>

  <details>
  <summary><h3>D. Batas bawah derajat muka berdasarkan lingkar graf (girth $g$)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan ukuran siklus terpendek (girth) graf sederhana dengan batas bawah derajat setiap muka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan ukuran siklus terpendek (girth) graf sederhana dengan batas bawah derajat setiap muka.</p>
  <h4>Poin bahasan</h4><p>Girth $g(G)$ adalah panjang siklus terpendek dalam graf $G$ (jika asiklik, $g=\infty$).; Pada graf bidang sederhana terhubung yang memuat minimal satu siklus, batas setiap muka memuat minimal satu siklus, sehingga $\deg(f_i) \ge g(G)$.; Untuk graf sederhana umum, $g(G) \ge 3$, sehingga $2e = \sum \deg(f_i) \ge 3f$.; Untuk graf bebas segitiga (termasuk seluruh graf bipartit), $g(G) \ge 4$, sehingga $2e \ge 4f$ atau $e \ge 2f$. (Rujukan: West (2001), Bab 6.1; Diestel (2017), Bab 4.2 (Cor. 4.2.10).)</p>
  <h4>Definisi &amp; notasi</h4><p>Girth $g(G)$ adalah panjang siklus terpendek dalam graf $G$ (jika asiklik, $g=\infty$). Notasi baku mengikuti West (2001), Bab 6.1; Diestel (2017), Bab 4.2 (Cor. 4.2.10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketidaksamaan muka–girth: jika $G$ sederhana, planar, dan memiliki minimal satu siklus dengan girth $g$, maka $g \cdot f \le 2e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_{3,3}$ adalah bipartit ($g=4$) dengan $e=9$; jika planar, wajib memenuhi $4f \le 2(9) = 18 \implies f \le 4$. Latihan: jika graf planar sederhana memiliki girth $g=5$ dan $e=15$, berapa batas atas jumlah mukanya? (jawab: $5f \le 2(15) = 30 \implies f \le 6$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh tentang nilai $g=5,6,\dots$ terhadap jumlah simpul dilanjutkan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan langsung untuk menyaring $K_5$ dan $K_{3,3}$ secara aljabar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan $3f \le 2e$ pada graf pohon ($v=3, e=2, f=1$) padahal pohon tidak memiliki siklus ($3(1) \le 4$ kebetulan benar, tetapi pada $K_2$: $3(1) \le 2$ salah!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnostik menghitung $f$ dan $\deg(f_i)$ pada gambar majemuk</h3></summary>

  <p><strong>Catatan:</strong> Memastikan akurasi pembacaan visual batas muka pada graf yang memuat loop, jembatan, sisi paralel, dan komponen dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan akurasi pembacaan visual batas muka pada graf yang memuat loop, jembatan, sisi paralel, dan komponen dalam.</p>
  <h4>Poin bahasan</h4><p>Pada gambar kompleks, tandai setiap muka dengan label $f_1, f_2, \dots$ menggunakan titik warna atau angka di tengah ruang kosong.; Telusuri keliling tiap muka sambil menjaga wilayah muka selalu di sebelah kiri agar tidak ada sisi jembatan yang terlewat.; Verifikasi silang hasil perhitungan $\sum \deg(f_i)$ terhadap $2e$ setelah selesai.; Jika selisih $\sum \deg(f_i) - 2e \ne 0$, dipastikan ada sisi yang terhitung dua kali atau terlewat. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Facial walks); Wilson (1996), Bab 5, §13.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada gambar kompleks, tandai setiap muka dengan label $f_1, f_2, \dots$ menggunakan titik warna atau angka di tengah ruang kosong. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Facial walks); Wilson (1996), Bab 5, §13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist audit visual: (1) hitung $e$ dengan tepat; (2) beri label semua muka termasuk muka luar; (3) catat $\deg(f_i)$; (4) uji $\sum \deg(f_i) = 2e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf dua lingkaran yang terhubung oleh 1 jembatan ($v=2, e=3$ — 2 loop + 1 jembatan): muka 1 (dalam loop A, $\deg=1$), muka 2 (dalam loop B, $\deg=1$), muka luar ($\deg = 1+1+2 = 4$). Jumlah: $1+1+4 = 6 = 2(3)$. Latihan: graf $C_3$ dengan 1 sisi paralel pada salah satu sisinya ($v=3, e=4$) memiliki berapa muka dan derajatnya? (jawab: 3 muka dengan derajat $2, 3, 3$; jumlah $= 8 = 2(4)$).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi komputasi berbasis half-edge (DCEL) dibahas ringkas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian yang vital saat memeriksa contoh polihedron dan graf dual (Bab 12–14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap derajat muka sebuah loop selalu 2 pada satu muka saja, padahal 1 sisi loop menghadap muka dalam (derajat 1) dan sisi lainnya menghadap muka luar (kontribusi 1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Formula Euler untuk Graf Planar Terhubung (v - e + f = 2)</h2></summary>

<p><strong>Catatan:</strong> Bab inti ini memperkenalkan Formula Euler v - e + f = 2 secara presisi beserta syarat keberlakuannya, makna invariansi jumlah muka, serta latihan identifikasi parameter hilang pada graf planar terhubung sederhana maupun multigraf.</p>

  <details>
  <summary><h3>A. Pernyataan resmi Teorema Euler dan syarat hipotesisnya</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan Formula Euler dengan tepat termasuk syarat graf berhingga, planar, dan terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan Formula Euler dengan tepat termasuk syarat graf berhingga, planar, dan terhubung.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap graf bidang hingga yang terhubung dengan $v$ simpul, $e$ sisi, dan $f$ muka (termasuk muka luar), berlaku $v - e + f = 2$.; Persamaan ini dapat ditulis ulang sebagai $f = e - v + 2$ untuk menghitung banyak muka dari $v$ dan $e$.; Formula berlaku untuk graf sederhana maupun multigraf (loop dan sisi paralel diperbolehkan) asalkan graf terhubung dan tidak kosong ($v \ge 1$).; Jika syarat terhubung dilanggar, ruas kanan berubah menjadi $c+1$ (dibahas di Bab 5). (Rujukan: Rosen (2019), Bab 10.7 (Theorem 1: Euler's Formula); West (2001), Bab 6.1 (Theorem 6.1.21).)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf bidang hingga yang terhubung dengan $v$ simpul, $e$ sisi, dan $f$ muka (termasuk muka luar), berlaku $v - e + f = 2$. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Theorem 1: Euler's Formula); West (2001), Bab 6.1 (Theorem 6.1.21).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus utama: $v - e + f = 2 \iff f = e - v + 2 \iff e = v + f - 2$ (syarat: $G$ hingga, planar, terhubung, $v \ge 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf $K_4$ ($v=4, e=6$) memiliki $f = 6 - 4 + 2 = 4$ muka. Graf satu titik ($v=1, e=0$) memiliki $f = 0 - 1 + 2 = 1$ muka. Latihan: sebuah graf planar terhubung memiliki 12 simpul dan 18 sisi; berapa jumlah mukanya? (jawab: $f = 18 - 12 + 2 = 8$ muka).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas karakterisasi Euler pada permukaan bergenus tinggi ($\chi = 2 - 2g$, ranah Topologi).</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema pusat untuk seluruh batas sisi (Bab 7–9), Platonik (Bab 12), dan dualitas (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan $v - e + f = 2$ pada graf tak terhubung seperti dua segitiga terpisah ($v=6, e=6, f=3 \implies 6-6+3=3\ne 2$).</p>
  </details>

  <details>
  <summary><h3>B. Invariansi jumlah muka di semua penggambaran bidang</h3></summary>

  <p><strong>Catatan:</strong> Menyimpulkan bahwa semua gambar bidang berbeda dari satu graf planar terhubung selalu menghasilkan nilai $f$ yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa semua gambar bidang berbeda dari satu graf planar terhubung selalu menghasilkan nilai $f$ yang persis sama.</p>
  <h4>Poin bahasan</h4><p>Karena $f = e - v + 2$ hanya bergantung pada $v$ dan $e$ (invarian isomorfisme), nilai $f$ tidak bergantung pada cara menggambar graf.; Mengubah gambar bidang (misalnya membalik bagian dalam ke luar) dapat mengubah derajat masing-masing muka, tetapi jumlah total muka tetap konstan.; Muka luar hanya salah satu dari $f$ wilayah; total tidak pernah berubah saat muka luar diganti melalui stereografi. (Rujukan: Wilson (1996), Bab 5, §13 (Corollary: invariant number of faces); Diestel (2017), Bab 4.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $f = e - v + 2$ hanya bergantung pada $v$ dan $e$ (invarian isomorfisme), nilai $f$ tidak bergantung pada cara menggambar graf. Notasi baku mengikuti Wilson (1996), Bab 5, §13 (Corollary: invariant number of faces); Diestel (2017), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti invariansi: jika $D_1$ dan $D_2$ dua embedding planar dari graf terhubung $G$, maka $f(D_1) = e - v + 2 = f(D_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon $P_5$ dapat digambar lurus, melengkung, atau spiral; semuanya tetap punya $v=5, e=4, f=1$. Pada graf terhubung-2 dengan 1 siklus persegi menempel pada segitiga ($v=5, e=6$), selalu ada $f=3$ muka meskipun urutan sisi diubah. Latihan: dapatkah dua gambar bidang dari $Q_3$ memiliki jumlah muka berbeda? (jawab: tidak; keduanya wajib memiliki $f = 12 - 8 + 2 = 6$ muka).</p>
  <h4>Batas Cakupan</h4><p>Pertanyaan keunikan distribusi derajat muka pada embedding berbeda adalah isu lanjutan Teorema Whitney.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa $f$ dapat dihitung tanpa harus menggambar graf terlebih dahulu.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah muka terbatas bisa berubah bila graf digambar ulang dengan simpul lebih sedikit persilangan.</p>
  </details>

  <details>
  <summary><h3>C. Uji coba pada keluarga graf standar ($T_n$, $C_n$, $W_n$, $Q_3$, $K_4$)</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi Formula Euler secara numerik pada lima keluarga graf planar klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi Formula Euler secara numerik pada lima keluarga graf planar klasik.</p>
  <h4>Poin bahasan</h4><p>Pohon $T_n$: $v=n, e=n-1, f=1 \implies n - (n-1) + 1 = 2$.; Siklus $C_n$: $v=n, e=n, f=2 \implies n - n + 2 = 2$.; Graf roda $W_n$ ($n$ simpul keliling + 1 pusat): $v=n+1, e=2n, f=n+1 \implies (n+1)-2n+(n+1)=2$.; Kubus $Q_3$: $v=8, e=12, f=6 \implies 8-12+6=2$. $K_4$: $4-6+4=2$. (Rujukan: Chartrand & Zhang (2012), Bab 9.1 (Euler's Formula); Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon $T_n$: $v=n, e=n-1, f=1 \implies n - (n-1) + 1 = 2$. Notasi baku mengikuti Chartrand & Zhang (2012), Bab 9.1 (Euler's Formula); Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel cepat: $T_n \to (n, n-1, 1)$; $C_n \to (n, n, 2)$; $W_n \to (n+1, 2n, n+1)$; $K_4 \to (4,6,4)$; $Q_3 \to (8,12,6)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oktahedron ($v=6, e=12, f=8$) memenuhi $6-12+8=2$. Latihan: hitung $e$ dan $f$ untuk graf roda $W_7$ (8 simpul)! (jawab: $v=8, e=14, f=8$, cek $8-14+8=2$).</p>
  <h4>Batas Cakupan</h4><p>Keluarga polihedron penuh dibahas dalam Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyediakan bank contoh cepat untuk verifikasi teorema di bab-bab selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Tertukar konvensi notasi graf roda $W_n$ (apakah $n$ adalah jumlah simpul total atau jumlah simpul siklus luar).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung salah satu parameter ($v$, $e$, atau $f$) dari kondisi derajat</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan Formula Euler dengan Lemma Jabat Tangan untuk menyelesaikan soal terapan graf planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan Formula Euler dengan Lemma Jabat Tangan untuk menyelesaikan soal terapan graf planar.</p>
  <h4>Poin bahasan</h4><p>Sistem dua persamaan dasar: (1) $\sum \deg(v) = 2e$ dan (2) $v - e + f = 2$.; Untuk graf $k$-reguler planar terhubung: $kv = 2e \implies e = \frac{k}{2}v$, sehingga $f = \frac{k-2}{2}v + 2$.; Kombinasi ketiga dengan jabat tangan muka ($\sum \deg(f) = 2e$) mengunci graf $k$-reguler yang semua mukanya $r$-gon. (Rujukan: Rosen (2019), Bab 10.7 (Latihan Euler + handshaking); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem dua persamaan dasar: (1) $\sum \deg(v) = 2e$ dan (2) $v - e + f = 2$. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Latihan Euler + handshaking); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus graf $k$-reguler planar terhubung: $e = \dfrac{kv}{2}$ dan $f = 2 + \dfrac{(k-2)v}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah graf planar terhubung 3-reguler memiliki 10 simpul; maka $e = 3(10)/2 = 15$ dan $f = 15 - 10 + 2 = 7$ muka. Latihan: graf planar terhubung 4-reguler memiliki 10 muka; hitung banyak simpul dan sisinya! (jawab: $e = 2v$, $f = 2v - v + 2 = v + 2 = 10 \implies v = 8$ simpul dan $e = 16$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap pasangan $(k, r)$ untuk bangun Platonik dikerjakan di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Melatih aljabar simultan yang dipakai terus pada Bab 7, 8, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menghasilkan nilai pecahan untuk $e$ atau $f$ tanpa mengecek apakah $kv$ bernilai genap.</p>
  </details>

  <details>
  <summary><h3>E. Karakteristik Euler $\chi = v - e + f$ dan sekilas konteks sejarah (1752)</h3></summary>

  <p><strong>Catatan:</strong> Memahami konteks sejarah penemuan formula oleh Leonhard Euler pada polihedron dan pergeserannya ke teori graf modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konteks sejarah penemuan formula oleh Leonhard Euler pada polihedron dan pergeserannya ke teori graf modern.</p>
  <h4>Poin bahasan</h4><p>Euler merumuskan $V - E + F = 2$ pada tahun 1750–1752 dalam korespondensinya dengan Goldbach untuk polihedron cembung.; Cauchy (1813) menyederhanakan pembuktian dengan memproyeksikan polihedron ke graf bidang tanpa satu muka.; Besaran $\chi = v - e + f$ kini dikenal sebagai karakteristik Euler dan bernilai tetap 2 untuk setiap embedding di bola $S^2$.; Nilai $\chi$ bersifat topologis: peregangan atau pembengkokan sisi tidak mengubah nilainya. (Rujukan: Wilson (1996), Bab 5, §13; Bondy & Murty (2008), Bab 10.2 (Catatan historis Euler-Cauchy).)</p>
  <h4>Definisi &amp; notasi</h4><p>Euler merumuskan $V - E + F = 2$ pada tahun 1750–1752 dalam korespondensinya dengan Goldbach untuk polihedron cembung. Notasi baku mengikuti Wilson (1996), Bab 5, §13; Bondy & Murty (2008), Bab 10.2 (Catatan historis Euler-Cauchy).</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian penjumlahan: $\chi(G) = v - e + f = 2$ untuk setiap graf bidang terhubung pada bola/bidang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bola $S^2$, segitiga, persegi, maupun dodekahedron sama-sama mempunyai $\chi = 2$. Latihan: jika satu persegi ($v=4, e=4, f=2$) diberi satu diagonal baru ($e$ naik 1, $f$ naik 1), berapa nilai $\chi$ baru? (jawab: $\chi = 4 - 5 + 3 = 2$, tidak berubah).</p>
  <h4>Batas Cakupan</h4><p>Karakteristik Euler pada permukaan genus $g$ ($\chi = 2-2g$) hanya disebut sekilas sebagai batas luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi untuk polihedron Platonik di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa Euler sendiri menggunakan istilah modern 'graf planar' (saat itu konteksnya adalah polihedron padat).</p>
  </details>

  <details>
  <summary><h3>F. Graf planar multigraf: loop dan sisi paralel dalam Formula Euler</h3></summary>

  <p><strong>Catatan:</strong> Memastikan Formula Euler tetap tepat saat graf memuat loop maupun sisi paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan Formula Euler tetap tepat saat graf memuat loop maupun sisi paralel.</p>
  <h4>Poin bahasan</h4><p>Menambah 1 loop pada simpul mana pun meningkatkan $e$ sebesar 1 dan membagi 1 muka menjadi 2 sehingga $f$ naik 1; selisih $v-e+f$ tetap 2.; Menambah 1 sisi paralel antara dua simpul bertetangga juga menaikkan $e$ sebesar 1 dan membelah 1 muka menjadi 2 ($f$ naik 1).; Oleh sebab itu, $v-e+f=2$ sah pada seluruh multigraf planar terhubung.; Sebaliknya, batas sisi $e \le 3v-6$ (Bab 7) TIDAK berlaku bila loop atau sisi paralel diizinkan. (Rujukan: Diestel (2017), Bab 4.2; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah 1 loop pada simpul mana pun meningkatkan $e$ sebesar 1 dan membagi 1 muka menjadi 2 sehingga $f$ naik 1; selisih $v-e+f$ tetap 2. Notasi baku mengikuti Diestel (2017), Bab 4.2; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan inkremental: tambah loop atau sisi paralel $\implies (\Delta v, \Delta e, \Delta f) = (0, +1, +1) \implies \Delta(v-e+f)=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1 simpul dengan 3 loop di bidang ($v=1, e=3$): ada 3 muka dalam loop + 1 muka luar, total $f=4$. Cek: $1-3+4=2$. Latihan: 2 simpul dihubungkan 5 sisi paralel ($v=2, e=5$); berapa jumlah mukanya? (jawab: $f = 5 - 2 + 2 = 5$ muka).</p>
  <h4>Batas Cakupan</h4><p>Dampak sisi paralel pada graf dual dibahas lebih dalam pada Bab 13–14.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah kaprah saat membedakan hipotesis Euler vs hipotesis batas sisi $e \le 3v-6$.</p>
  <h4>Kesalahan umum</h4><p>Mencoret loop/sisi paralel saat menghitung $f$ tanpa menyesuaikan nilai $e$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Perumuman Formula Euler untuk Graf Tak Terhubung (v - e + f = c + 1)</h2></summary>

<p><strong>Catatan:</strong> Banyak graf planar nyata terdiri atas beberapa komponen terpisah (hutan, pulau jaringan, atau hasil penghapusan simpul potong). Bab ini merumuskan dan membuktikan v - e + f = c + 1 agar analisis tetap sah tanpa memaksakan keterhubungan.</p>

  <details>
  <summary><h3>A. Turunan rumus $v - e + f = c + 1$ dari penjumlahan komponen</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan generalisasi Euler untuk graf bidang dengan $c \ge 1$ komponen terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan generalisasi Euler untuk graf bidang dengan $c \ge 1$ komponen terhubung.</p>
  <h4>Poin bahasan</h4><p>Misalkan graf bidang $G$ memiliki $c$ komponen terhubung $G_1, \dots, G_c$ dengan parameter $(v_i, e_i, f_i)$.; Jika digambar saling lepas, tiap komponen memenuhi $v_i - e_i + f_i = 2$, sehingga jumlahnya $\sum v_i - \sum e_i + \sum f_i = 2c$.; Karena semua komponen berbagi SATU muka luar bersama, jumlah muka aktual adalah $f = 1 + \sum (f_i - 1) = \sum f_i - (c - 1)$.; Substitusi menghasilkan $v - e + f = 2c - (c - 1) = c + 1$. (Rujukan: West (2001), Bab 6.1; Bondy & Murty (2008), Bab 10.2 (General Euler formula).)</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan graf bidang $G$ memiliki $c$ komponen terhubung $G_1, \dots, G_c$ dengan parameter $(v_i, e_i, f_i)$. Notasi baku mengikuti West (2001), Bab 6.1; Bondy & Murty (2008), Bab 10.2 (General Euler formula).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum: $v - e + f = c + 1 \iff f = e - v + c + 1$, dengan $c =$ jumlah komponen terhubung ($c \ge 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hutan terdiri dari 4 komponen pohon dengan total $v=15$ dan $e=11$ selalu memiliki $f = 11 - 15 + 4 + 1 = 1$ muka. Latihan: graf planar memiliki 3 komponen, 10 simpul, dan 12 sisi; berapa jumlah mukanya? (jawab: $f = 12 - 10 + 3 + 1 = 6$ muka).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus graf kosong ($v=0$, yang memiliki $c=0$ dan $f=1$ sehingga tidak cocok dengan $c+1=1$ kecuali konvensi khusus).</p>
  <h4>Keterkaitan</h4><p>Menghilangkan jebakan terbesar saat memakai Euler pada graf hasil penghapusan sisi/simpul.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $f_i$ dari tiap komponen tanpa mengurangi pengulangan muka luar sebanyak $c-1$ kali.</p>
  </details>

  <details>
  <summary><h3>B. Menambah komponen di dalam muka terbatas (nested components)</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bahwa menaruh komponen terhubung baru di dalam muka terbatas (bukan hanya di luar) tetap menjaga $v - e + f = c + 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa menaruh komponen terhubung baru di dalam muka terbatas (bukan hanya di luar) tetap menjaga $v - e + f = c + 1$.</p>
  <h4>Poin bahasan</h4><p>Jika komponen $G_2$ diletakkan di dalam muka terbatas $M$ milik $G_1$, muka $M$ kini menjadi muka berlubang (bukan simply connected).; Meskipun batas $M$ kini terpecah menjadi dua kurva tertutup, $M$ tetap dihitung sebagai 1 komponen terbuka tunggal di $\mathbb{R}^2 \setminus G$.; Akibatnya, menempatkan $G_2$ di dalam $M$ tidak menambah jumlah muka di luar muka terbatas milik $G_2$ sendiri.; Nilai $f$ dan persamaan $v - e + f = c + 1$ tetap berlaku persis sama. (Rujukan: Diestel (2017), Bab 4.2; Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika komponen $G_2$ diletakkan di dalam muka terbatas $M$ milik $G_1$, muka $M$ kini menjadi muka berlubang (bukan simply connected). Notasi baku mengikuti Diestel (2017), Bab 4.2; Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyambungan virtual: tambahkan $c-1$ sisi penghubung baru antar komponen sehingga graf menjadi terhubung ($\Delta e = c-1, \Delta f = 0$), lalu terapkan $v - (e+c-1) + f = 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu $C_3$ kecil diletakkan di dalam $C_4$ besar ($v=7, e=7, c=2$): ada 1 muka dalam $C_3$, 1 muka cincin di antara $C_3$ dan $C_4$, dan 1 muka luar; total $f=3$. Cek: $7-7+3 = 3 = 2+1$. Latihan: jika 2 segitiga diletakkan saling lepas di dalam 1 persegi ($v=10, e=10, c=3$), berapa jumlah mukanya? (jawab: $f = 10 - 10 + 3 + 1 = 4$ muka).</p>
  <h4>Batas Cakupan</h4><p>Catatan: jika ada komponen bersarang, batas muka luar/cincin tidak lagi berupa satu walk tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kehati-hatian saat mendefinisikan graf dual bagi graf tak terhubung (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap cincin di antara dua siklus konsentris sebagai dua muka terpisah.</p>
  </details>

  <details>
  <summary><h3>C. Hutan ($F$) sebagai kasus khusus dan jumlah muka selalu 1</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan konsistensi formula $v - e + f = c + 1$ pada setiap hutan planar dengan $v$ simpul dan $c$ pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan konsistensi formula $v - e + f = c + 1$ pada setiap hutan planar dengan $v$ simpul dan $c$ pohon.</p>
  <h4>Poin bahasan</h4><p>Pada hutan $G$ dengan $c$ komponen pohon, berlaku identitas $e = v - c$.; Substitusi ke $v - e + f = c + 1$ memberikan $v - (v - c) + f = c + 1 \implies f = 1$.; Hasil ini membuktikan secara aljabar bahwa berapa pun banyaknya pohon atau titik terisolasi, hutan tidak pernah menciptakan muka terbatas. (Rujukan: Chartrand & Zhang (2012), Bab 9.1; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada hutan $G$ dengan $c$ komponen pohon, berlaku identitas $e = v - c$. Notasi baku mengikuti Chartrand & Zhang (2012), Bab 9.1; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap hutan $G$: $e = v - c$ dan $f = 1$, sehingga $v - e + f = c + 1$ identik dengan $v - (v-c) + 1 = c+1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 5 titik terisolasi ($v=5, e=0, c=5$) memenuhi $5 - 0 + 1 = 6 = 5 + 1$. Latihan: hutan memiliki 22 simpul dan 17 sisi; tentukan jumlah komponen dan mukanya! (jawab: $c = 22 - 17 = 5$ komponen dan $f = 1$ muka).</p>
  <h4>Batas Cakupan</h4><p>Sifat pohon rentang lebih rinci (MST, kode Prüfer) termasuk Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis langkah awal pembuktian induksi Formula Euler di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa titik terisolasi juga merupakan 1 komponen pohon tersendiri.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung jumlah komponen $c$ dari data $v, e, f$</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus yang dibalik ($c = v - e + f - 1$) untuk mendeteksi keterhubungan graf planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus yang dibalik ($c = v - e + f - 1$) untuk mendeteksi keterhubungan graf planar.</p>
  <h4>Poin bahasan</h4><p>Jika nilai $v, e, f$ suatu graf bidang diketahui, maka $c = v - e + f - 1$.; Graf terhubung jika dan hanya jika $c = 1$ (yakni $v - e + f = 2$).; Jika $v - e + f > 2$, graf pasti terpecah menjadi $c = (v - e + f) - 1$ komponen. (Rujukan: Rosen (2019), Bab 10.7; Wilson (1996), Bab 5, §13.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika nilai $v, e, f$ suatu graf bidang diketahui, maka $c = v - e + f - 1$. Notasi baku mengikuti Rosen (2019), Bab 10.7; Wilson (1996), Bab 5, §13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterhubungan: hitung $c = v - e + f - 1$; hasil $c=1$ berarti terhubung, $c \ge 2$ berarti tak terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah peta sirkuit planar memiliki $v=14$ simpul, $e=16$ sisi, dan $f=6$ muka; maka $c = 14 - 16 + 6 - 1 = 3$ komponen terpisah. Latihan: jika graf bidang punya $v=9, e=9, f=4$, apakah graf terhubung? (jawab: tidak; $c = 9 - 9 + 4 - 1 = 3$ komponen).</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat menentukan apakah graf terhubung bila hanya $v$ dan $e$ yang diketahui (perlu $f$).</p>
  <h4>Keterkaitan</h4><p>Berguna untuk audit konsistensi data peta dan verifikasi graf hasil penghapusan simpul.</p>
  <h4>Kesalahan umum</h4><p>Salah mengartikan nilai $v - e + f = 3$ sebagai kesalahan hitung padahal grafnya memang memiliki 2 komponen.</p>
  </details>

  <details>
  <summary><h3>E. Implikasi batas sisi untuk graf planar tak terhubung</h3></summary>

  <p><strong>Catatan:</strong> Memperiksa apakah batas sisi $e \le 3v - 6$ tetap sah bagi graf planar sederhana yang tak terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperiksa apakah batas sisi $e \le 3v - 6$ tetap sah bagi graf planar sederhana yang tak terhubung.</p>
  <h4>Poin bahasan</h4><p>Tambahkan $c-1$ sisi sederhana antar komponen berbeda sehingga graf menjadi terhubung dan tetap planar sederhana.; Graf baru memiliki $v$ simpul dan $e' = e + (c-1)$ sisi, sehingga $e' \le 3v - 6$ (untuk $v \ge 3$).; Oleh sebab itu $e \le 3v - 6 - (c - 1) \le 3v - 6$ tetap berlaku, bahkan lebih ketat ketika $c \ge 2$. (Rujukan: West (2001), Bab 6.1 (Corollary 6.1.23); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahkan $c-1$ sisi sederhana antar komponen berbeda sehingga graf menjadi terhubung dan tetap planar sederhana. Notasi baku mengikuti West (2001), Bab 6.1 (Corollary 6.1.23); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas ketat: $e \le 3v - 5 - c$ untuk graf planar sederhana dengan $v \ge 3$ dan $c$ komponen (setara $e \le 3v-6$ saat $c=1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua $K_4$ terpisah ($v=8, e=12, c=2$) memenuhi $e=12 \le 3(8)-6-1 = 17$. Latihan: batas atas sisi bagi graf planar sederhana dengan $v=10$ dan $c=3$ komponen? (jawab: $e \le 3(10) - 6 - (3-1) = 22$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian kecil: jika $v \lt 3$, gunakan batas langsung $e \le \binom{v}{2}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi generalisasi sebelum pembuktian penuh Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas sisi tak terhubung lebih longgar daripada graf terhubung padahal sebaliknya lebih ketat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pembuktian Formal Formula Euler (Induksi Sisi, Pohon Rentang, Dual)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan tiga jalur pembuktian klasik yang saling melengkapi: induksi terhadap jumlah sisi e, penghapusan sisi siklus hingga menjadi pohon rentang, serta argumen simetris berbasis pohon dual. Pembaca belajar membandingkan kekuatan asumsi di tiap bukti.</p>

  <details>
  <summary><h3>A. Bukti 1: Induksi terhadap banyak sisi $e$ (dasar pohon $e = v-1$)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti induksi penuh pada $e$ dengan kasus dasar graf pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti induksi penuh pada $e$ dengan kasus dasar graf pohon.</p>
  <h4>Poin bahasan</h4><p>Kasus dasar: graf bidang terhubung dengan $e = v - 1$ adalah pohon (tidak punya siklus), sehingga $f = 1$ dan $v - (v-1) + 1 = 2$.; Langkah induksi: anggap benar untuk semua graf bidang terhubung dengan $e-1$ sisi ($e \ge v$).; Karena $e \ge v$, graf $G$ pasti memuat minimal satu siklus $C$. Pilih satu sisi $x$ pada $C$.; Hapus $x$: graf $G - x$ tetap terhubung ($c=1$), $v$ tetap, $e' = e-1$, dan dua muka yang dipisahkan $x$ bergabung menjadi satu ($f' = f-1$). Maka $v - e + f = v - e' + f' = 2$. (Rujukan: Rosen (2019), Bab 10.7 (Proof of Theorem 1); West (2001), Bab 6.1 (Proof of Theorem 6.1.21).)</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus dasar: graf bidang terhubung dengan $e = v - 1$ adalah pohon (tidak punya siklus), sehingga $f = 1$ dan $v - (v-1) + 1 = 2$. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Proof of Theorem 1); West (2001), Bab 6.1 (Proof of Theorem 6.1.21).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema reduksi: $G$ (terhubung, $e \ge v$) $\xrightarrow{-x \in C} G-x$ (terhubung, $v'=v, e'=e-1, f'=f-1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$ ($4,6,4$), hapus satu sisi siklus $\to$ diamond ($4,5,3$) $\to$ $C_4$ ($4,4,2$) $\to$ $P_4$ ($4,3,1$). Latihan: dalam induksi ini, mengapa kita menghapus sisi pada siklus, bukan jembatan? (jawab: karena menghapus jembatan memecah keterhubungan graf sehingga hipotesis induksi terhubung gagal).</p>
  <h4>Batas Cakupan</h4><p>Alternatif induksi pada $v$ dibahas sekilas di subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung ke sifat pemisahan siklus Jordan pada Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menginduksi terhadap $e$ dari $e=0$ tanpa menjaga syarat graf tetap terhubung pada $G-x$.</p>
  </details>

  <details>
  <summary><h3>B. Bukti 2: Induksi terhadap banyak simpul $v$ dan kontraksi sisi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan Formula Euler dengan mereduksi jumlah simpul menggunakan penghapusan daun atau kontraksi sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Formula Euler dengan mereduksi jumlah simpul menggunakan penghapusan daun atau kontraksi sisi.</p>
  <h4>Poin bahasan</h4><p>Kasus dasar: $v = 1$. Graf terdiri dari 1 simpul dan $e$ loop. Setiap loop menambah 1 muka, sehingga $f = e + 1$ dan $1 - e + (e+1) = 2$.; Langkah induksi: untuk $v \ge 2$ dan $G$ terhubung, pilih satu sisi bukan-loop $e_0$ yang menghubungkan dua simpul berbeda $u \ne w$.; Kontraksikan $e_0$ menjadi satu simpul baru: $v' = v - 1$, $e' = e - 1$, dan jumlah muka tetap $f' = f$ (karena ujung $e_0$ menyatu tanpa menghapus pemisah muka).; Berdasarkan hipotesis induksi, $v' - e' + f' = 2 \implies (v-1) - (e-1) + f = 2 \implies v - e + f = 2$. (Rujukan: Diestel (2017), Bab 4.2 (Proof of Theorem 4.2.9); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus dasar: $v = 1$. Graf terdiri dari 1 simpul dan $e$ loop. Setiap loop menambah 1 muka, sehingga $f = e + 1$ dan $1 - e + (e+1) = 2$. Notasi baku mengikuti Diestel (2017), Bab 4.2 (Proof of Theorem 4.2.9); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi kontraksi sisi bukan-loop: $(\Delta v, \Delta e, \Delta f) = (-1, -1, 0) \implies \Delta(v-e+f) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengontraksikan satu sisi pada $C_4$ ($4,4,2$) menghasilkan $C_3$ ($3,3,2$); selisih $v-e+f$ tetap 2. Latihan: jika satu sisi pada $K_4$ ($4,6,4$) dikontraksikan (tanpa membuang sisi paralel yang terbentuk), berapa $(v', e', f')$? (jawab: $v'=3, e'=5, f'=4$; cek $3-5+4=2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas minor graf secara umum di sini (ditunda hingga Bab 16).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa memperbolehkan multigraf membuat induksi kontraksi lebih bersih.</p>
  <h4>Kesalahan umum</h4><p>Membuang sisi paralel yang muncul sesudah kontraksi tanpa menyesuaikan nilai $f$.</p>
  </details>

  <details>
  <summary><h3>C. Bukti 3: Pohon rentang primal dan pohon rentang dual (Bukti von Staudt / Cauchy)</h3></summary>

  <p><strong>Catatan:</strong> Memahami pembuktian elegan simetris menggunakan pasangan pohon rentang pada graf $G$ dan dualnya $G^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembuktian elegan simetris menggunakan pasangan pohon rentang pada graf $G$ dan dualnya $G^*$.</p>
  <h4>Poin bahasan</h4><p>Pilih pohon rentang $T$ pada graf bidang terhubung $G$: $T$ memiliki $v$ simpul dan $v - 1$ sisi.; Himpunan sisi komplemen $E^* = \{e^* : e \in E(G) \setminus E(T)\}$ pada graf dual $G^*$ tidak memuat siklus (karena tidak memisahkan simpul $T$).; Secara dual, $T^* = (F(G), E^*)$ juga terhubung sehingga membentuk pohon rentang bagi $G^*$ dengan $f$ simpul dan $f - 1$ sisi.; Jumlahkan sisi primal dan dual: $|E(T)| + |E(T^*)| = e \implies (v - 1) + (f - 1) = e \implies v - e + f = 2$. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Tree-cotree proof); Aigner/Wilson (1996), Bab 5, §13.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih pohon rentang $T$ pada graf bidang terhubung $G$: $T$ memiliki $v$ simpul dan $v - 1$ sisi. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Tree-cotree proof); Aigner/Wilson (1996), Bab 5, §13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dekomposisi partisi sisi: $E(G) = E(T) \sqcup E(G \setminus T)$, sehingga $e = (v-1) + (f-1) \iff v - e + f = 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$ ($4,6,4$), pohon rentang $T$ punya $4-1=3$ sisi; 3 sisi sisanya dalam $G^*$ membentuk pohon rentang $T^*$ atas 4 muka dengan $4-1=3$ sisi ($3+3=6$). Latihan: pada kubus $Q_3$ ($8,12,6$), berapa sisi masing-masing pada $T$ dan $T^*$? (jawab: $|E(T)| = 7$ sisi dan $|E(T^*)| = 5$ sisi, total $7+5=12$).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi lengkap graf dual $G^*$ dipelajari sistematis pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjembatani struktur pohon rentang (Rumpun 05) dan dualitas planar (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa ketidaksiklus-an $T^*$ mengandalkan fakta bahwa setiap siklus dual sesuai dengan potongan tepi (edge-cut) pada $G$.</p>
  </details>

  <details>
  <summary><h3>D. Bukti penambahan sisi berurutan (membangun graf dari pohon)</h3></summary>

  <p><strong>Catatan:</strong> Melihat Formula Euler secara konstruktif dari bawah ke atas (bottom-up) mulai dari 1 simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat Formula Euler secara konstruktif dari bawah ke atas (bottom-up) mulai dari 1 simpul.</p>
  <h4>Poin bahasan</h4><p>Mulai dari 1 simpul terisolasi: $(v,e,f) = (1,0,1) \implies v-e+f=2$.; Setiap langkah membangun graf terhubung terdiri dari salah satu dari dua operasi: (i) tambah simpul baru + 1 sisi baru ($\Delta v=+1, \Delta e=+1, \Delta f=0$); atau (ii) tambah 1 sisi baru antar dua simpul lama ($\Delta v=0, \Delta e=+1, \Delta f=+1$).; Kedua operasi menjaga nilai $\chi = v-e+f$ tetap konstan sebesar 2 di setiap tahap konstruksi.; Langkah (ii) mengandalkan fakta bahwa kurva baru dalam satu muka membelahnya menjadi tepat 2 muka (Teorema Kurva Jordan). (Rujukan: Rosen (2019), Bab 10.7 (Variasi bukti konstruktif); Wilson (1996), Bab 5, §13.)</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai dari 1 simpul terisolasi: $(v,e,f) = (1,0,1) \implies v-e+f=2$. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Variasi bukti konstruktif); Wilson (1996), Bab 5, §13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian: $\Delta(v-e+f) = 1 - 1 + 0 = 0$ (op. i) dan $0 - 1 + 1 = 0$ (op. ii).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membangun $C_4$ dari 1 simpul: 3 kali operasi (i) menuju $P_4$ ($4,3,1$), lalu 1 kali operasi (ii) menutup siklus menuju $C_4$ ($4,4,2$). Latihan: membangun $K_4$ ($4,6,4$) dari 1 simpul membutuhkan berapa operasi (i) dan berapa operasi (ii)? (jawab: 3 operasi (i) untuk mencapai pohon 4 simpul, lalu 3 operasi (ii) untuk menambah 3 sisi penutup).</p>
  <h4>Batas Cakupan</h4><p>Catatan: operasi (ii) harus memastikan sisi baru digambar di dalam satu muka tunggal tanpa menyilang sisi lama.</p>
  <h4>Keterkaitan</h4><p>Sangat intuitif untuk diprogram pada algoritma konstruksi embedding planar.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan sisi di antara dua simpul yang berada pada dua muka berbeda tanpa memotong batas muka.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan kelemahan dan kekuatan ketiga bukti</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis asumsi implisit yang tersembunyi pada tiap metode bukti agar penalarannya ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis asumsi implisit yang tersembunyi pada tiap metode bukti agar penalarannya ketat.</p>
  <h4>Poin bahasan</h4><p>Bukti induksi $e$ (6A) paling mudah diajarkan, tetapi diam-diam memakai Teorema Kurva Jordan saat menyatakan menghapus sisi siklus menggabungkan tepat dua muka berbeda.; Bukti kontraksi (6B) sangat singkat, tetapi harus menangani kemungkinan terbentuknya sisi paralel/loop.; Bukti tree–cotree (6C) sangat simetris dan langsung memperlihatkan dualitas, namun memerlukan konsep cut-set dan dual graf.; Memahami titik krusial topologi mencegah kesalahan 'pembuktian melingkar'. (Rujukan: Diestel (2017), Bab 4.2 (Catatan perbandingan bukti); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti induksi $e$ (6A) paling mudah diajarkan, tetapi diam-diam memakai Teorema Kurva Jordan saat menyatakan menghapus sisi siklus menggabungkan tepat dua muka berbeda. Notasi baku mengikuti Diestel (2017), Bab 4.2 (Catatan perbandingan bukti); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria banding: kesederhanaan (induksi $e$), kerapian aljabar (kontraksi), wawasan struktur (tree–cotree).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada permukaan torus, menghapus sisi siklus tidak selalu menggabungkan dua muka (misal siklus meridian torus). Itulah sebabnya bukti Euler bergantung pada topologi bola/bidang. Latihan: sifat apakah pada $\mathbb{R}^2$ yang menjamin siklus membelah muka menjadi dua komponen? (jawab: Teorema Kurva Jordan).</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut pembuktian homologi torus.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok Bab 4–6 (Formula Euler) dengan refleksi rigor matematis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua bukti graf planar murni kombinatorik tanpa asumsi topologis bidang sedikit pun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Batas Jumlah Sisi pada Graf Planar Sederhana (e ≤ 3v - 6)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan Formula Euler bersama identitas jabat tangan muka menjadi batas kerapatan sisi paling terkenal dalam teori graf planar: e <= 3v - 6 untuk v >= 3. Pembaca juga berlatih mengenali kapan ketidaksamaan ini tajam (equality) dan kapan ia gagal menyaring graf tak planar.</p>

  <details>
  <summary><h3>A. Penurunan $e \le 3v - 6$ untuk graf planar sederhana ($v \ge 3$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan batas atas sisi graf planar sederhana dari $v-e+f=2$ dan $3f \le 2e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas atas sisi graf planar sederhana dari $v-e+f=2$ dan $3f \le 2e$.</p>
  <h4>Poin bahasan</h4><p>Untuk graf planar sederhana terhubung dengan $v \ge 3$, jika $e \le 2$ maka $e \le 2 \le 3v - 6$ jelas benar (untuk $v\ge 3$, $3v-6\ge 3$).; Jika $e \ge 3$ dan terdapat siklus, setiap muka dibatasi minimal 3 sisi ($\deg(f_i) \ge 3$), sehingga $3f \le \sum \deg(f_i) = 2e \implies f \le \frac{2}{3}e$.; Substitusi ke $v - e + f = 2$ menghasilkan $2 = v - e + f \le v - e + \frac{2}{3}e = v - \frac{1}{3}e$.; Kalikan 3 dan atur ulang: $e \le 3v - 6$. (Rujukan: Rosen (2019), Bab 10.7 (Corollary 1); West (2001), Bab 6.1 (Theorem 6.1.23).)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf planar sederhana terhubung dengan $v \ge 3$, jika $e \le 2$ maka $e \le 2 \le 3v - 6$ jelas benar (untuk $v\ge 3$, $3v-6\ge 3$). Notasi baku mengikuti Rosen (2019), Bab 10.7 (Corollary 1); West (2001), Bab 6.1 (Theorem 6.1.23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema batas sisi: jika $G$ graf planar sederhana dengan $v \ge 3$, maka $e \le 3v - 6$, dengan kesamaan $e = 3v - 6$ jika dan hanya jika setiap muka adalah segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $v=6 \implies e \le 3(6)-6 = 12$ (dicapai oleh oktahedron). $v=10 \implies e \le 24$. Latihan: berapa batas atas jumlah sisi pada graf planar sederhana 15 simpul? (jawab: $e \le 3(15) - 6 = 39$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Kasus $v=1, 2$ dikecualikan karena $3(1)-6 = -3$ dan $3(2)-6 = 0$ tidak bermakna untuk batas atas sisi.</p>
  <h4>Keterkaitan</h4><p>Dasar pembuktian ketakplanaran $K_5$ (Bab 10A) dan karakterisasi triangulasi (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $e \le 3v - 6$ pada multigraf dengan sisi paralel (misal $v=3$ dengan 5 sisi paralel tetap planar meski $5 > 3$).</p>
  </details>

  <details>
  <summary><h3>B. Syarat kesamaan $e = 3v - 6$ dan hubungan dengan muka segitiga</h3></summary>

  <p><strong>Catatan:</strong> Menentukan secara tepat kapan graf planar sederhana mencapai batas maksimum sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara tepat kapan graf planar sederhana mencapai batas maksimum sisi.</p>
  <h4>Poin bahasan</h4><p>Kesamaan $e = 3v - 6$ terjadi tepat ketika $3f = 2e$, yaitu setiap muka $f_i$ memiliki derajat tepat $\deg(f_i) = 3$.; Jumlah muka saat kesamaan adalah $f = 2v - 4$.; Graf demikian disebut triangulasi (atau graf planar maksimal, dibahas penuh pada Bab 11).; Contoh: $K_3$ ($v=3,e=3,f=2$), $K_4$ ($v=4,e=6,f=4$), dan oktahedron ($v=6,e=12,f=8$). (Rujukan: Diestel (2017), Bab 4.2 (Cor. 4.2.10); Chartrand & Zhang (2012), Bab 9.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kesamaan $e = 3v - 6$ terjadi tepat ketika $3f = 2e$, yaitu setiap muka $f_i$ memiliki derajat tepat $\deg(f_i) = 3$. Notasi baku mengikuti Diestel (2017), Bab 4.2 (Cor. 4.2.10); Chartrand & Zhang (2012), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat $e = 3v - 6$: $f = 2v - 4$ dan $\deg(f_i) = 3$ untuk setiap $i = 1, \dots, f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $v=5$, batas maksimum $e = 3(5)-6 = 9$ sisi dicapai dengan menghapus 1 sisi dari $K_5$ ($K_5 - e$), dengan $f = 2(5)-4 = 6$ muka segitiga. Latihan: jika graf planar sederhana memiliki 12 simpul dan tepat 30 sisi, berapa jumlah mukanya dan apakah semua muka berbentuk segitiga? (jawab: $f = 30-12+2 = 20$ muka; karena $e=30=3(12)-6$, ya, seluruh 20 muka adalah segitiga — contohnya ikosahedron).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam triangulasi dilanjutkan pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Kunci memahami ikosahedron, oktahedron, dan tetrahedron pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap graf dengan $e = 3v-6$ otomatis planar (contoh tandingan: $K_{3,3}$ ditambah 3 sisi, $v=6, e=12$ tetap tak planar!).</p>
  </details>

  <details>
  <summary><h3>C. Arah implikasi logika: syarat perlu, BUKAN syarat cukup</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kekeliruan logika membalik implikasi teorema batas sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kekeliruan logika membalik implikasi teorema batas sisi.</p>
  <h4>Poin bahasan</h4><p>Pernyataan yang benar adalah: $G$ planar sederhana ($v\ge 3$) $\implies e \le 3v - 6$.; Kontrapositifnya valid untuk membuktikan ketakplanaran: $e > 3v - 6 \implies G$ tak planar.; Konversinya SALAH: memenuhi $e \le 3v - 6$ TIDAK menjamin graf tersebut planar.; Contoh tandingan paling terkenal adalah $K_{3,3}$ ($v=6, e=9 \le 12$) dan graf Petersen ($v=10, e=15 \le 24$). (Rujukan: Rosen (2019), Bab 10.7; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan yang benar adalah: $G$ planar sederhana ($v\ge 3$) $\implies e \le 3v - 6$. Notasi baku mengikuti Rosen (2019), Bab 10.7; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Logika: $(P \implies Q)$ ekuivalen $(\neg Q \implies \neg P)$, namun tidak ekuivalen $(Q \implies P)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf Petersen memiliki $v=10, e=15$; meskipun $15 \le 3(10)-6 = 24$ terpenuhi jauh di bawah batas, graf Petersen tak planar (memuat subdivisi/minor $K_{3,3}$). Latihan: sebuah graf sederhana punya $v=8, e=15$. Apakah $e \le 3v-6$ saja cukup memastikan graf ini planar? (jawab: tidak; $15 \le 18$ hanya syarat perlu, tidak cukup menjamin planaritas).</p>
  <h4>Batas Cakupan</h4><p>Uji cukup-perlu yang sebenarnya adalah Teorema Kuratowski (Bab 15) dan Wagner (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah kesimpulan paling sering dalam soal ujian teori graf.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'karena $e \le 3v-6$, maka graf planar'.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan pertumbuhan sisi: graf planar ($O(v)$) vs graf lengkap ($O(v^2)$)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa graf planar tergolong graf jarang (sparse) saat ukuran $v$ membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa graf planar tergolong graf jarang (sparse) saat ukuran $v$ membesar.</p>
  <h4>Poin bahasan</h4><p>Graf lengkap $K_v$ memiliki $\binom{v}{2} = \frac{v(v-1)}{2} = \Theta(v^2)$ sisi.; Graf planar sederhana dibatasi $e \le 3v - 6 = O(v)$, sehingga kerapatan (density) menuju 0 saat $v \to \infty$.; Batas persilangan mulai muncul tepat pada $v = 5$ karena $K_5$ memiliki 10 sisi sedangkan batas planar hanya 9.; Implikasi algoritmik: pada graf planar, matriks ketetanggaan boros ($O(v^2)$), sedangkan senarai ketetanggaan hanya butuh $O(v)$ memori. (Rujukan: Bondy & Murty (2008), Bab 10.2; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf lengkap $K_v$ memiliki $\binom{v}{2} = \frac{v(v-1)}{2} = \Theta(v^2)$ sisi. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerapatan maksimum graf planar: $\rho_{\max}(v) = \dfrac{3v-6}{v(v-1)/2} = \dfrac{6v-12}{v(v-1)} \to 0$ saat $v \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $v=100$, $K_{100}$ memiliki $4.950$ sisi, tetapi graf planar sederhana maksimal hanya memiliki $3(100)-6 = 294$ sisi (hanya $5,94\%$ dari total sisi mungkin!). Latihan: pada nilai $v$ terkecil berapa $\binom{v}{2}$ melampaui $3v-6$? (jawab: $v=5$, karena $\binom{5}{2}=10 > 3(5)-6=9$; sedangkan $v=4$ masih $6 \le 6$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompleksitas memori algoritma graf umum secara luas.</p>
  <h4>Keterkaitan</h4><p>Dasar mengapa algoritma planaritas (Bab 19) dapat berjalan dalam waktu linear $O(v)$.</p>
  <h4>Kesalahan umum</h4><p>Memperkirakan algoritma pengujian planaritas pada graf $v$ simpul membutuhkan waktu $\Theta(v^2)$ pada semua graf masukan (padahal bila $e>3v-6$, tolak seketika dalam $O(1)$).</p>
  </details>

  <details>
  <summary><h3>E. Sifat pewarisan batas sisi pada subgraf dan uji cepat penyaringan</h3></summary>

  <p><strong>Catatan:</strong> Memakai fakta bahwa setiap subgraf graf planar juga planar untuk memperketat penyaringan graf campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai fakta bahwa setiap subgraf graf planar juga planar untuk memperketat penyaringan graf campuran.</p>
  <h4>Poin bahasan</h4><p>Jika $G$ planar, maka setiap subgraf $H \subseteq G$ wajib planar dan memenuhi $e(H) \le 3v(H) - 6$ (bila $|V(H)| \ge 3$).; Satu graf besar yang tampak jarang secara global ($e(G) \le 3v(G)-6$) tetap dapat terbukti tak planar bila memuat satu klaster padat (subgraf) yang melanggar batas tersebut.; Contoh klasik: $K_5 \sqcup C_{10}$ ($v=15, e=20 \le 39$) tak planar karena subgraf $K_5$ memiliki $10 > 9$. (Rujukan: West (2001), Bab 6.2; Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $G$ planar, maka setiap subgraf $H \subseteq G$ wajib planar dan memenuhi $e(H) \le 3v(H) - 6$ (bila $|V(H)| \ge 3$). Notasi baku mengikuti West (2001), Bab 6.2; Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penyaringan lokal: $\exists H \subseteq G$ dengan $v(H)\ge 3$ dan $e(H) > 3v(H)-6 \implies G$ tak planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf gabungan $K_5$ dan pohon $P_{10}$ terhubung lewat 1 jembatan memiliki $v=15, e=20 \le 39$, namun tetap tak planar karena subgraf $K_5$ melanggar $e(H) \le 3v(H)-6$. Latihan: jika graf $G$ memuat subgraf $K_6$ plus 20 simpul terisolasi ($v=26, e=15$), apakah batas global $3v-6=72$ gagal mendeteksinya? (jawab: ya, batas global tidak menolak, namun subgraf $K_6$ memiliki $15 > 3(6)-6 = 12$ sehingga $G$ pasti tak planar).</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi penuh subgraf terlarang (subdivisi) ada di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengantisipasi jebakan pengujian planaritas hanya dari $(v, e)$ total.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa setelah menemukan $e(G) \le 3v(G)-6$ pada keseluruhan graf.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Graf Planar Bipartit dan Batas Lingkar (e ≤ 2v - 4, Girth g)</h2></summary>

<p><strong>Catatan:</strong> Jika graf tidak memiliki segitiga (khususnya seluruh graf bipartit), batas sisi mengetat tajam dari 3v - 6 menjadi 2v - 4. Bab ini memperluasnya menjadi rumus umum berbasis girth g sehingga dapat menyaring graf-graf jarang seperti Petersen dan K_{3,3}.</p>

  <details>
  <summary><h3>A. Penurunan batas sisi bebas segitiga $e \le 2v - 4$ ($v \ge 3$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan batas $e \le 2v - 4$ untuk setiap graf planar sederhana tanpa siklus $C_3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas $e \le 2v - 4$ untuk setiap graf planar sederhana tanpa siklus $C_3$.</p>
  <h4>Poin bahasan</h4><p>Pada graf sederhana bebas segitiga (triangle-free), setiap siklus memiliki panjang minimal 4, sehingga setiap muka graf bidangnya memenuhi $\deg(f_i) \ge 4$ (bila memuat siklus).; Dengan Teorema Jabat Tangan Muka: $4f \le \sum \deg(f_i) = 2e \implies f \le \frac{1}{2}e$.; Substitusikan ke $v - e + f = 2$: $2 \le v - e + \frac{1}{2}e = v - \frac{1}{2}e$.; Kalikan 2: $e \le 2v - 4$ (untuk $v \ge 3$). (Rujukan: Rosen (2019), Bab 10.7 (Corollary 3); West (2001), Bab 6.1 (Theorem 6.1.23).)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana bebas segitiga (triangle-free), setiap siklus memiliki panjang minimal 4, sehingga setiap muka graf bidangnya memenuhi $\deg(f_i) \ge 4$ (bila memuat siklus). Notasi baku mengikuti Rosen (2019), Bab 10.7 (Corollary 3); West (2001), Bab 6.1 (Theorem 6.1.23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas bebas segitiga: $G$ planar sederhana, tanpa $C_3$, $v \ge 3 \implies e \le 2v - 4$ (kesamaan bila semua muka segiempat, $f = v-2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_{3,3}$ memiliki $v=6, e=9$ dan bebas segitiga (bipartit); batasnya $2(6)-4 = 8$. Karena $9 > 8$, $K_{3,3}$ tak planar. Latihan: berapa batas atas sisi bagi graf planar bipartit sederhana 10 simpul? (jawab: $e \le 2(10) - 4 = 16$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Kasus $v \le 2$: $e \le 1$ (untuk $v=2$).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bukti langsung untuk ketakplanaran $K_{3,3}$ pada Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa syarat bebas segitiga sebelum memakai $e \le 2v - 4$ (misal pada $K_4$, $e=6 > 2(4)-4=4$ bukan berarti $K_4$ tak planar!).</p>
  </details>

  <details>
  <summary><h3>B. Rumus umum batas sisi dengan girth $g$: $e \le \dfrac{g}{g-2}(v - 2)$</h3></summary>

  <p><strong>Catatan:</strong> Memperumum batas sisi untuk sembarang panjang siklus terpendek $g \ge 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperumum batas sisi untuk sembarang panjang siklus terpendek $g \ge 3$.</p>
  <h4>Poin bahasan</h4><p>Jika graf planar sederhana terhubung memuat siklus dan memiliki girth $g$, maka $\deg(f_i) \ge g$ untuk setiap muka.; Dari $gf \le 2e$ diperoleh $f \le \frac{2}{g}e$.; Substitusi ke Formula Euler $v - e + f = 2$ menghasilkan $2 \le v - e\left(1 - \frac{2}{g}\right) = v - \frac{g-2}{g}e$.; Menyelesaikan $e$ memberikan batas umum $e \le \dfrac{g}{g-2}(v - 2)$. (Rujukan: West (2001), Bab 6.1 (Exercise / girth bound); Diestel (2017), Bab 4.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika graf planar sederhana terhubung memuat siklus dan memiliki girth $g$, maka $\deg(f_i) \ge g$ untuk setiap muka. Notasi baku mengikuti West (2001), Bab 6.1 (Exercise / girth bound); Diestel (2017), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum: $e \le \dfrac{g}{g-2}(v - 2)$ untuk $g \ge 3$ (syarat: $G$ sederhana, planar, memuat minimal satu siklus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: substitusi $g=3$ menghasilkan $3(v-2) = 3v-6$; substitusi $g=4$ menghasilkan $2(v-2) = 2v-4$; substitusi $g=5$ menghasilkan $\frac{5}{3}(v-2)$. Latihan: graf planar sederhana memiliki girth $g=6$ dan $v=14$ simpul; berapa batas maksimum sisinya? (jawab: $e \le \frac{6}{4}(14-2) = \frac{3}{2}(12) = 18$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk graf asiklik (pohon, $g=\infty$), karena pohon sudah dibatasi $e = v-1$.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk membuktikan ketakplanaran graf Petersen ($g=5$) pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis penyebut sebagai $g+2$ atau membalik rasio menjadi $(g-2)/g$.</p>
  </details>

  <details>
  <summary><h3>C. Uji batas sisi pada graf bipartit lengkap $K_{m,n}$</h3></summary>

  <p><strong>Catatan:</strong> Menentukan pasangan $(m, n)$ mana saja yang menghasilkan graf bipartit lengkap planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pasangan $(m, n)$ mana saja yang menghasilkan graf bipartit lengkap planar.</p>
  <h4>Poin bahasan</h4><p>Pada $K_{m,n}$, $v = m + n$, $e = mn$, dan graf bebas segitiga ($g=4$ bila $m,n \ge 2$).; Jika $m \le 2$ (atau $n \le 2$), $K_{m,n}$ selalu planar (dua simpul di kutub atas-bawah dan $n$ simpul berjajar di tengah).; Jika $m \ge 3$ dan $n \ge 3$, $K_{m,n}$ memuat $K_{3,3}$ sebagai subgraf sehingga selalu tak planar.; Uji $mn \le 2(m+n) - 4 \iff (m-2)(n-2) \le 0$ secara langsung mengonfirmasi tidak ada solusi untuk $m,n \ge 3$!. (Rujukan: Rosen (2019), Bab 10.7; Chartrand & Zhang (2012), Bab 9.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $K_{m,n}$, $v = m + n$, $e = mn$, dan graf bebas segitiga ($g=4$ bila $m,n \ge 2$). Notasi baku mengikuti Rosen (2019), Bab 10.7; Chartrand & Zhang (2012), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi aljabar: $mn \le 2m + 2n - 4 \iff (m-2)(n-2) \le 0 \iff \min(m,n) \le 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_{2,100}$ tetap planar ($e=200 \le 2(102)-4 = 200$), sedangkan $K_{3,3}$ ($9 > 8$) dan $K_{3,4}$ ($12 > 10$) tak planar. Latihan: apakah $K_{2,5}$ planar, dan berapa banyak mukanya? (jawab: ya planar, $v=7, e=10, f = 10-7+2 = 5$ muka segiempat).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian ketakplanaran penuh $K_{3,3}$ dari Kurva Jordan ditangani terpisah di Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan contoh langka di mana ketidaksamaan batas sisi $mn \le 2(m+n)-4$ menjadi syarat perlu sekaligus cukup.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa untuk $m=1$, $K_{1,n}$ adalah pohon bintang yang bahkan tidak punya siklus ($g=\infty$).</p>
  </details>

  <details>
  <summary><h3>D. Aplikasi rumus girth: membuktikan graf Petersen tak planar</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus $e \le \frac{g}{g-2}(v-2)$ untuk menolak planaritas graf Petersen dalam dua baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus $e \le \frac{g}{g-2}(v-2)$ untuk menolak planaritas graf Petersen dalam dua baris.</p>
  <h4>Poin bahasan</h4><p>Graf Petersen adalah graf 3-reguler dengan $v = 10$ simpul, $e = 15$ sisi, dan girth $g = 5$ (siklus terpendek adalah segilima).; Batas sisi umum ($g=3$) gagal menolak karena $15 \le 24$.; Batas bebas segitiga ($g=4$) juga gagal menolak karena $15 \le 16$.; Batas girth $g=5$ memberikan $e \le \frac{5}{3}(10-2) = \frac{40}{3} \approx 13,33$. Karena $15 > 13,33$, graf Petersen pasti TAK PLANAR. (Rujukan: West (2001), Bab 6.1 (Example: Petersen graph); Diestel (2017), Bab 4.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf Petersen adalah graf 3-reguler dengan $v = 10$ simpul, $e = 15$ sisi, dan girth $g = 5$ (siklus terpendek adalah segilima). Notasi baku mengikuti West (2001), Bab 6.1 (Example: Petersen graph); Diestel (2017), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan Petersen: $v=10, e=15, g=5 \implies \dfrac{5}{5-2}(10-2) = \dfrac{40}{3} \lt 15 \implies$ tak planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dodekahedron memiliki $v=20, e=30, g=5$, batasnya $\frac{5}{3}(18) = 30$; tepat sama sehingga dodekahedron tetap planar. Latihan: berapa batas maksimum sisi graf planar sederhana dengan $v=10$ dan $g=5$? (jawab: $\lfloor 40/3 \rfloor = 13$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kedua ketakplanaran Petersen via subdivisi/minor $K_{3,3}$ atau $K_5$ dibahas pada Bab 15–16.</p>
  <h4>Keterkaitan</h4><p>Contoh paling efektif untuk memperlihatkan daya guna perumuman girth.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\frac{40}{3}$ ke atas menjadi $14$ padahal batas atas bilangan bulat adalah lantai ($\lfloor 40/3 \rfloor = 13$).</p>
  </details>

  <details>
  <summary><h3>E. Quadrangulasi: graf planar maksimal tanpa segitiga ($e = 2v - 4$)</h3></summary>

  <p><strong>Catatan:</strong> Memahami struktur graf planar bebas segitiga yang seluruh mukanya berbentuk segiempat (4-gon).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami struktur graf planar bebas segitiga yang seluruh mukanya berbentuk segiempat (4-gon).</p>
  <h4>Poin bahasan</h4><p>Kesamaan $e = 2v - 4$ terjadi tepat saat setiap muka berderajat 4 ($4f = 2e$, $f = v-2$).; Setiap quadrangulasi planar sederhana pasti bersifat bipartit (tidak ada siklus ganjil).; Contoh utama adalah kubus $Q_3$ ($v=8, e=12, f=6$) serta seluruh $K_{2,n}$ untuk $n \ge 2$ ($v=n+2, e=2n, f=n$). (Rujukan: Bondy & Murty (2008), Bab 10.2 (Quadrangulations); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kesamaan $e = 2v - 4$ terjadi tepat saat setiap muka berderajat 4 ($4f = 2e$, $f = v-2$). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Quadrangulations); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat quadrangulasi planar: $v \ge 4$, $e = 2v - 4$, $f = v - 2$, dan $\deg(f_i)=4$ untuk setiap $i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $Q_3$, $e=12 = 2(8)-4$ dan $f=6 = 8-2$. Latihan: sebuah graf planar sederhana quadrangulasi memiliki 11 simpul; tentukan banyak sisi dan mukanya! (jawab: $e = 2(11)-4 = 18$ sisi dan $f = 11-2 = 9$ muka segiempat).</p>
  <h4>Batas Cakupan</h4><p>Sifat lanjut pewarnaan 2-warna quadrangulasi menjadi materi Buku 23.</p>
  <h4>Keterkaitan</h4><p>Sejajar langsung dengan konsep triangulasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ada quadrangulasi planar sederhana dengan $v=3$ (padahal $K_{2,1}=P_3$ bukan siklus tertutup).</p>
  </details>

  <details>
  <summary><h3>F. Batas sisi pada graf dengan girth besar ($g \ge 6$) dan keterbatasan kerapatan</h3></summary>

  <p><strong>Catatan:</strong> Melihat bagaimana rasio $g/(g-2)$ mendekati 1 saat $g$ membesar sehingga graf makin menyerupai pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana rasio $g/(g-2)$ mendekati 1 saat $g$ membesar sehingga graf makin menyerupai pohon.</p>
  <h4>Poin bahasan</h4><p>Saat $g$ naik, batas $e \le \frac{g}{g-2}(v-2)$ turun tajam: $g=3 \to 3v-6$, $g=4 \to 2v-4$, $g=5 \to 1,67v-3,33$, $g=6 \to 1,5v-3$, $g=8 \to 1,33v-2,67$.; Untuk $g \ge 6$, batas $\frac{g}{g-2} \le \frac{3}{2}$ memaksa derajat rata-rata $\bar{d} = \frac{2e}{v} \lt 3$, sehingga graf planar ber-girth $\ge 6$ wajib punya simpul berderajat $\le 2$.; Sifat ini memastikan tidak ada graf planar 3-reguler dengan girth $\ge 6$. (Rujukan: Diestel (2017), Bab 4.2; Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $g$ naik, batas $e \le \frac{g}{g-2}(v-2)$ turun tajam: $g=3 \to 3v-6$, $g=4 \to 2v-4$, $g=5 \to 1,67v-3,33$, $g=6 \to 1,5v-3$, $g=8 \to 1,33v-2,67$. Notasi baku mengikuti Diestel (2017), Bab 4.2; Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji reguler-girth: graf planar $k$-reguler dengan girth $g$ wajib memenuhi $\dfrac{kv}{2} \le \dfrac{g}{g-2}(v-2)$, sehingga $k \lt \dfrac{2g}{g-2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika graf planar 3-reguler punya $g=6$, maka $\frac{3v}{2} \le \frac{3}{2}(v-2) \implies 0 \le -3$ (kontradiksi!). Latihan: buktikan bahwa tidak ada graf planar sederhana 4-reguler dengan girth $g=4$! (jawab: $e=2v$, padahal batas $g=4$ adalah $e \le 2v-4$, kontradiksi $2v \le 2v-4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi cage / graf ekstremal girth tinggi non-planar.</p>
  <h4>Keterkaitan</h4><p>Langsung mengantar topik derajat minimum $\delta(G)$ di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa tanda ketidaksamaan ketat saat membuktikan kontradiksi reguleritas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat Derajat Minimum (δ(G) ≤ 5) dan Akibat Ekstremal</h2></summary>

<p><strong>Catatan:</strong> Salah satu akibat terindah batas e <= 3v - 6 adalah fakta bahwa setiap graf planar sederhana wajib memiliki minimal satu simpul berderajat paling banyak 5. Fakta sederhana ini menjadi kunci induksi dalam banyak teorema struktur dan menjadi jembatan ke pewarnaan 5-warna/6-warna pada Buku 23.</p>

  <details>
  <summary><h3>A. Bukti setiap graf planar sederhana memiliki $\delta(G) \le 5$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa derajat rata-rata graf planar sederhana selalu kurang dari 6 sehingga $\delta(G) \le 5$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa derajat rata-rata graf planar sederhana selalu kurang dari 6 sehingga $\delta(G) \le 5$.</p>
  <h4>Poin bahasan</h4><p>Jika $v \le 6$, setiap simpul di graf sederhana maksimal terhubung ke $v-1 \le 5$ simpul lain, jadi $\delta(G) \le 5$ otomatis benar.; Jika $v \ge 3$, batas sisi memberi $e \le 3v - 6$. Menurut Lemma Jabat Tangan, $\sum_{x \in V} \deg(x) = 2e \le 6v - 12$.; Maka derajat rata-rata adalah $\bar{d} = \frac{2e}{v} \le 6 - \frac{12}{v} \lt 6$.; Karena derajat minimum tidak pernah melampaui rata-rata, $\delta(G) \le \bar{d} \lt 6$. Karena bulat, $\delta(G) \le 5$. (Rujukan: Rosen (2019), Bab 10.7 (Corollary 2); West (2001), Bab 6.1 (Prop. 6.1.23).)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $v \le 6$, setiap simpul di graf sederhana maksimal terhubung ke $v-1 \le 5$ simpul lain, jadi $\delta(G) \le 5$ otomatis benar. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Corollary 2); West (2001), Bab 6.1 (Prop. 6.1.23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai ketidaksamaan: $\delta(G) \le \bar{d} = \dfrac{2e}{v} \le 6 - \dfrac{12}{v} \lt 6 \implies \delta(G) \le 5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ikosahedron ($v=12, e=30$) adalah graf planar 5-reguler sehingga $\delta(G) = 5$ tercapai tajam di setiap simpul. Latihan: mungkinkah ada graf planar sederhana 6-reguler (hingga)? (jawab: tidak, karena $\delta(G) = 6 > 5$, bertentangan dengan $\bar{d} \le 6 - 12/v \lt 6$).</p>
  <h4>Batas Cakupan</h4><p>Untuk graf tak hingga, kisi segitiga (triangular lattice) bisa 6-reguler planar, namun buku ini khusus graf hingga.</p>
  <h4>Keterkaitan</h4><p>Sifat $\delta(G) \le 5$ adalah prasyarat utama bukti Teorema 6-Warna di Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan tidak ada simpul berderajat $\ge 6$ pada graf planar (keliru! graf planar boleh punya simpul derajat 100 asalkan ada cukup banyak simpul berderajat $\le 5$ untuk menyeimbangkan rata-rata).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan batas lebih ketat untuk graf planar bebas segitiga ($\delta(G) \le 3$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika tidak ada segitiga ($g \ge 4$), pasti ada simpul berderajat paling banyak 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika tidak ada segitiga ($g \ge 4$), pasti ada simpul berderajat paling banyak 3.</p>
  <h4>Poin bahasan</h4><p>Untuk graf planar sederhana bebas segitiga ($v \ge 3$), $e \le 2v - 4$.; Jumlah derajat: $\sum \deg(x) = 2e \le 4v - 8$, sehingga $\bar{d} \le 4 - \frac{8}{v} \lt 4$.; Oleh sebab itu $\delta(G) \le 3$ selalu terpenuhi. (Rujukan: West (2001), Bab 6.1; Diestel (2017), Bab 4.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf planar sederhana bebas segitiga ($v \ge 3$), $e \le 2v - 4$. Notasi baku mengikuti West (2001), Bab 6.1; Diestel (2017), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rata-rata umum dari girth $g$: $\bar{d} \le \dfrac{2g}{g-2} - \dfrac{4g}{(g-2)v} \lt \dfrac{2g}{g-2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kubus $Q_3$ ($v=8, e=12$) adalah graf planar bipartit 3-reguler sehingga $\delta(G) = 3$ tercapai tajam. Latihan: buktikan tidak ada graf planar sederhana 4-reguler tanpa segitiga! (jawab: jika 4-reguler, $\delta=4$, bertentangan dengan $\delta \le 3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pewarnaan 4-warna graf bipartit (yang justru selalu 2-warnakan di Buku 23).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keteraturan pola: $g=3 \implies \delta \le 5$; $g=4 \implies \delta \le 3$; $g\ge 6 \implies \delta \le 2$.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas $\delta(G) \le 3$ berlaku bagi graf planar umum yang mengandung segitiga (tandingan: ikosahedron punya $\delta=5$).</p>
  </details>

  <details>
  <summary><h3>C. Ketidaksamaan defisiensi derajat: $\sum (6 - \deg(x)) \ge 12$</h3></summary>

  <p><strong>Catatan:</strong> Mengukur 'kekurangan derajat' di bawah 6 pada graf planar sebagai alat pembuktian berbasis muatan (discharging) sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur 'kekurangan derajat' di bawah 6 pada graf planar sebagai alat pembuktian berbasis muatan (discharging) sederhana.</p>
  <h4>Poin bahasan</h4><p>Dari $\sum_{x \in V} \deg(x) = 2e \le 6v - 12$, pindahkan suku untuk memperoleh $\sum_{x \in V} (6 - \deg(x)) \ge 12$.; Setiap simpul berderajat 5 menyumbang $+1$, derajat 4 menyumbang $+2$, derajat 3 menyumbang $+3$, sedangkan derajat 7 menyumbang $-1$.; Kesamaan $\sum(6-\deg(x)) = 12$ tercapai tepat pada triangulasi ($e=3v-6$).; Pada ikosahedron, ada 12 simpul derajat 5: $12 \times (6-5) = 12$.; Pada graf bola sepak (fullerene $C_{60}$, semua derajat 3): ada 12 muka segilima dan 20 segienam — versi dual persamaan muatan ini!. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Discharging motivation); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $\sum_{x \in V} \deg(x) = 2e \le 6v - 12$, pindahkan suku untuk memperoleh $\sum_{x \in V} (6 - \deg(x)) \ge 12$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Discharging motivation); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan defisiensi: $\sum_{x \in V} (6 - \deg(x)) = 12 + 2(3v - 6 - e) \ge 12$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah triangulasi planar hanya memiliki simpul berderajat 5 dan 6, jumlah simpul berderajat 5 WAJIB tepat 12! Latihan: sebuah triangulasi planar hanya memiliki simpul berderajat 4 dan 6; berapa jumlah simpul berderajat 4? (jawab: tiap simpul derajat 4 menyumbang $6-4=2$, derajat 6 menyumbang 0, maka $2 n_4 = 12 \implies n_4 = 6$ simpul — itulah oktahedron!).</p>
  <h4>Batas Cakupan</h4><p>Metode discharging modern penuh untuk Teorema Empat Warna tidak masuk cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Membantu pembuktian klasifikasi polihedron teratur dan fullerene pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah simpul berderajat 6 terbatas (simpul derajat 6 menyumbang 0 sehingga jumlahnya bebas secara aljabar).</p>
  </details>

  <details>
  <summary><h3>D. Batas jumlah simpul berderajat kecil pada triangulasi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jumlah minimal simpul berderajat $\le 5$ bila diketahui banyak simpul berderajat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah minimal simpul berderajat $\le 5$ bila diketahui banyak simpul berderajat tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada graf planar dengan $v$ simpul, misal $n_k$ menyatakan banyak simpul berderajat $k$.; Persamaan $\sum (6 - k) n_k \ge 12$ dapat ditulis: $6n_0 + 5n_1 + 4n_2 + 3n_3 + 2n_4 + n_5 \ge 12 + \sum_{k \ge 7} (k-6) n_k$.; Makin banyak simpul berderajat besar ($\ge 7$), makin besar pula kompensasi simpul berderajat kecil yang wajib ada. (Rujukan: West (2001), Bab 6.1; Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf planar dengan $v$ simpul, misal $n_k$ menyatakan banyak simpul berderajat $k$. Notasi baku mengikuti West (2001), Bab 6.1; Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Neraca derajat: $\sum_{k \lt 6} (6-k) n_k \ge 12 + \sum_{k > 6} (k-6) n_k$ (kesamaan bila triangulasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah graf planar sederhana memiliki 1 simpul pusat berderajat 10 dan seluruh simpul lain berderajat 5 atau 6. Maka $n_5 \ge 12 + (10-6)(1) = 16$ simpul derajat 5. Latihan: jika triangulasi hanya memuat simpul berderajat 3, 5, dan 7 dengan $n_7 = 5$ dan $n_3 = 2$, berapa nilai pasti $n_5$? (jawab: $3(2) + 1(n_5) = 12 + 1(5) \implies 6 + n_5 = 17 \implies n_5 = 11$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin graf selalu ada untuk setiap kombinasi $n_k$ yang memenuhi persamaan.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian numerik dalam pembuktian eksistensi kombinatorik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung koefisien untuk $k=7$ sebagai $6-7=-1$ namun menempatkannya di sisi yang salah dari persamaan.</p>
  </details>

  <details>
  <summary><h3>E. Degenerasi-5 (5-degeneracy) dan implikasi urutan penghapusan</h3></summary>

  <p><strong>Catatan:</strong> Memahami sifat rekursif: setiap subgraf graf planar punya simpul derajat $\le 5$, sehingga graf dapat dihabiskan dengan menghapus simpul derajat $\le 5$ satu demi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sifat rekursif: setiap subgraf graf planar punya simpul derajat $\le 5$, sehingga graf dapat dihabiskan dengan menghapus simpul derajat $\le 5$ satu demi satu.</p>
  <h4>Poin bahasan</h4><p>Karena setiap subgraf terinduksi $H$ dari graf planar juga planar, selalu ada simpul $x \in V(H)$ dengan $\deg_H(x) \le 5$.; Sifat ini disebut 5-degenerate (degenerasi paling banyak 5).; Dengan menghapus simpul berderajat $\le 5$ secara berulang, terbentuk urutan linier $v_1, v_2, \dots, v_n$ di mana tiap $v_i$ bertetangga dengan paling banyak 5 simpul sebelumnya.; Implikasi langsung: graf planar selalu memiliki $e \le 5v$ (versi lemah dari $3v-6$) dan algoritma greedy 6-pewarnaan selalu berhasil (dibahas di Buku 23). (Rujukan: Diestel (2017), Bab 4.2 & 5.1 (Sekilas kaitan degenerasi); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap subgraf terinduksi $H$ dari graf planar juga planar, selalu ada simpul $x \in V(H)$ dengan $\deg_H(x) \le 5$. Notasi baku mengikuti Diestel (2017), Bab 4.2 & 5.1 (Sekilas kaitan degenerasi); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi $k$-degenerate: $\forall H \subseteq G$ ($H$ tak kosong), $\delta(H) \le k$. Seluruh graf planar adalah 5-degenerate.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$, urutan hapus dapat dimulai dari simpul mana pun (derajat $3, 2, 1, 0$, semuanya $\le 5$). Latihan: pada graf planar sederhana dengan 10 simpul, berapa jumlah maksimum sisi yang mungkin menghubungkan simpul terakhir $v_{10}$ ke $v_1,\dots,v_9$ dalam urutan degenerasi-5? (jawab: paling banyak 5 sisi).</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma pewarnaan 5-warna / 6-warna dibahas di Buku 23 (Pewarnaan Graf).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis $\delta(G) \le 5$ bagi algoritma rekursif pada graf planar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap urutan penghapusan cukup menghitung derajat di graf awal $G$ tanpa memperbarui derajat pada subgraf sisa $H$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti Ketakplanaran K5 dan K3,3 dengan Formula Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup separuh pertama buku dengan dua pembuktian kanonis paling terkenal dalam matematika diskrit: K5 dan K3,3 tidak dapat digambar di bidang tanpa persilangan. Pembaca juga berlatih menyajikan dua gaya bukti — aljabar (batas sisi) dan geometris (Kurva Jordan).</p>

  <details>
  <summary><h3>A. Bukti aljabar ketakplanaran $K_5$ menggunakan $e \le 3v - 6$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa graf lengkap $K_5$ tak planar dalam empat baris aljabar menggunakan batas sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa graf lengkap $K_5$ tak planar dalam empat baris aljabar menggunakan batas sisi.</p>
  <h4>Poin bahasan</h4><p>Graf $K_5$ adalah graf sederhana terhubung dengan $v = 5$ simpul dan $e = \binom{5}{2} = 10$ sisi.; Andaikan $K_5$ planar. Karena $v = 5 \ge 3$, berlaku batas sisi $e \le 3v - 6$.; Substitusi $v = 5$ memberi batas $e \le 3(5) - 6 = 9$.; Kontradiksi: $10 \le 9$ salah. Jadi $K_5$ pasti TAK PLANAR. (Rujukan: Rosen (2019), Bab 10.7 (Example 2); Wilson (1996), Bab 5, §13.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf $K_5$ adalah graf sederhana terhubung dengan $v = 5$ simpul dan $e = \binom{5}{2} = 10$ sisi. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Example 2); Wilson (1996), Bab 5, §13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti kontradiksi: $v(K_5)=5, e(K_5)=10 > 3(5)-6 = 9 \implies K_5$ non-planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_5$ minus 1 sisi ($K_5 - e$, $v=5, e=9$) tepat memenuhi batas dan memang planar (dua segitiga disatukan sisi-ke-sisi dengan dua sisi pembungkus). Latihan: gunakan argumen sama untuk membuktikan $K_6$ tak planar! (jawab: $v=6, e=15$, batas planar $3(6)-6=12$; karena $15 > 12$, $K_6$ tak planar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas embedding $K_5$ pada torus (yang memiliki 0 persilangan di torus).</p>
  <h4>Keterkaitan</h4><p>K5 menjadi salah satu dari dua graf terlarang pada Teorema Kuratowski (Bab 15) dan Wagner (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $e \le 3v-6$ untuk membuktikan $K_{3,3}$ tak planar (gagal karena $9 \le 12$!).</p>
  </details>

  <details>
  <summary><h3>B. Bukti aljabar ketakplanaran $K_{3,3}$ menggunakan $e \le 2v - 4$</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan ketakplanaran $K_{3,3}$ menggunakan sifat bipartit (bebas segitiga) dan batas $2v - 4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketakplanaran $K_{3,3}$ menggunakan sifat bipartit (bebas segitiga) dan batas $2v - 4$.</p>
  <h4>Poin bahasan</h4><p>Graf $K_{3,3}$ adalah graf sederhana terhubung dengan $v = 6$ simpul dan $e = 3\times 3 = 9$ sisi.; Karena bipartit, $K_{3,3}$ tidak memuat siklus ganjil, khususnya bebas segitiga ($g = 4$).; Andaikan $K_{3,3}$ planar. Setiap muka wajib berderajat minimal 4, sehingga $e \le 2v - 4$.; Substitusi $v = 6$ memberi $e \le 2(6) - 4 = 8$. Kontradiksi karena $9 > 8$. (Rujukan: Rosen (2019), Bab 10.7 (Example 3); West (2001), Bab 6.1 (Prop. 6.1.23).)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf $K_{3,3}$ adalah graf sederhana terhubung dengan $v = 6$ simpul dan $e = 3\times 3 = 9$ sisi. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Example 3); West (2001), Bab 6.1 (Prop. 6.1.23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti kontradiksi: $K_{3,3}$ bipartit ($g=4$), $v=6, e=9 > 2(6)-4 = 8 \implies K_{3,3}$ non-planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghapus 1 sisi dari $K_{3,3}$ menghasilkan graf $v=6, e=8$ yang tepat memenuhi batas dan memang planar (dua segiempat berbagi dua sisi). Latihan: buktikan $K_{3,4}$ tak planar dengan batas bebas segitiga! (jawab: $v=7, e=12 > 2(7)-4 = 10$, kontradiksi).</p>
  <h4>Batas Cakupan</h4><p>K3,3 adalah satu-satunya graf non-planar minimal lain selain K5.</p>
  <h4>Keterkaitan</h4><p>K3,3 menjadi pasangan $K_5$ dalam karakterisasi Kuratowski (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyebutkan bahwa $K_{3,3}$ bebas segitiga/bipartit sebelum memanggil ketidaksamaan $e \le 2v - 4$.</p>
  </details>

  <details>
  <summary><h3>C. Bukti geometris ketakplanaran $K_5$ dan $K_{3,3}$ via Kurva Jordan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti geometris tanpa Formula Euler memakai siklus Hamilton sebagai pemisah bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti geometris tanpa Formula Euler memakai siklus Hamilton sebagai pemisah bidang.</p>
  <h4>Poin bahasan</h4><p>Pada $K_{3,3}$, gambar siklus $C_6$: $a_1-b_1-a_2-b_2-a_3-b_3-a_1$. Tersisa 3 diagonal: $a_1b_2, a_2b_3, a_3b_1$.; Menurut Kurva Jordan, tiap diagonal wajib diletakkan sepenuhnya di dalam atau di luar $C_6$. Dengan prinsip sarang merpati, minimal 2 diagonal berada di sisi yang sama.; Setiap pasang dari ketiga diagonal tersebut ujungnya berselang-seling di $C_6$, sehingga keduanya wajib berpotongan! Kontradiksi.; Pada $K_5$, siklus $C_5$ punya 5 diagonal yang ujung-ujungnya berselang-seling; maksimal 2 diagonal dapat muat di dalam dan 2 di luar ($2+2=4 \lt 5$). (Rujukan: Bondy & Murty (2008), Bab 10.1; Chartrand & Zhang (2012), Bab 9.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $K_{3,3}$, gambar siklus $C_6$: $a_1-b_1-a_2-b_2-a_3-b_3-a_1$. Tersisa 3 diagonal: $a_1b_2, a_2b_3, a_3b_1$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.1; Chartrand & Zhang (2012), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah maksimum tali tak bersilangan di interior $C_n$ adalah $n - 3$ (membagi $n$-gon menjadi $n-2$ segitiga). Untuk $K_5$, $2(5-3)=4 \lt 5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_5$ dengan urutan $1-2-3-4-5-1$, diagonal $1-3$ di dalam menghalangi $2-4$ dan $2-5$ di dalam. Maksimal hanya 2 diagonal tanpa silang di interior. Latihan: berapa banyak diagonal maksimum pada siklus $C_6$ yang bisa ditarik di interior tanpa saling berpotongan? (jawab: $6 - 3 = 3$ diagonal, membentuk triangulasi segi-6).</p>
  <h4>Batas Cakupan</h4><p>Prinsip argumen silang dua tali (alternating endpoints) tidak membutuhkan perhitungan $f$.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan hubungan erat antara teori graf planar dan Teorema Kurva Jordan (Bab 2A).</p>
  <h4>Kesalahan umum</h4><p>Hanya mencoba beberapa penempatan diagonal tanpa menggunakan prinsip sarang merpati untuk menutup semua kasus.</p>
  </details>

  <details>
  <summary><h3>D. Minimalitas: mengapa $K_5 - e$ dan $K_{3,3} - e$ selalu planar</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa $K_5$ dan $K_{3,3}$ adalah graf tak planar minimal terhadap penghapusan sisi maupun simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa $K_5$ dan $K_{3,3}$ adalah graf tak planar minimal terhadap penghapusan sisi maupun simpul.</p>
  <h4>Poin bahasan</h4><p>Pada $K_5$, semua sisi simetris; menghapus sembarang sisi $e$ menyisakan $K_5-e$ yang planar ($v=5, e=9, f=6$ segitiga).; Menghapus sembarang simpul $v$ menyisakan $K_4$ yang planar.; Pada $K_{3,3}$, semua sisi simetris; menghapus sembarang sisi $e$ menyisakan $K_{3,3}-e$ yang planar ($v=6, e=8, f=4$ segiempat).; Menghapus sembarang simpul $v$ menyisakan $K_{2,3}$ yang planar. (Rujukan: West (2001), Bab 6.2; Wilson (1996), Bab 5, §12.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $K_5$, semua sisi simetris; menghapus sembarang sisi $e$ menyisakan $K_5-e$ yang planar ($v=5, e=9, f=6$ segitiga). Notasi baku mengikuti West (2001), Bab 6.2; Wilson (1996), Bab 5, §12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji minimalitas: $\forall e \in E(G), G - e$ planar, dan $\forall u \in V(G), G - u$ planar (berlaku untuk $G \in \{K_5, K_{3,3}\}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_5 - e$ dapat digambar sebagai dua segitiga bertumpu pada sisi bersama plus dua sisi luar yang melingkupinya. Latihan: jika satu sisi dihapus dari $K_5 - e$ (tersisa 8 sisi), berapa jumlah mukanya? (jawab: $f = 8 - 5 + 2 = 5$ muka).</p>
  <h4>Batas Cakupan</h4><p>Sifat minimalitas terhadap kontraksi (graf minor) ditinjau lengkap di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan definisi obstruksi minimal (Kuratawski/Wagner) pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menghapus satu sisi dari $K_6$ langsung menghasilkan graf planar (salah: masih $14 > 12$).</p>
  </details>

  <details>
  <summary><h3>E. Mengidentifikasi ketakplanaran lewat subgraf $K_5$ atau $K_{3,3}$</h3></summary>

  <p><strong>Catatan:</strong> Mengenali graf besar tak planar dengan mencari salinan langsung $K_5$ atau $K_{3,3}$ di dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali graf besar tak planar dengan mencari salinan langsung $K_5$ atau $K_{3,3}$ di dalamnya.</p>
  <h4>Poin bahasan</h4><p>Karena sifat planar menurun ke subgraf, jika $G$ memuat subgraf isomorfik dengan $K_5$ atau $K_{3,3}$, $G$ pasti tak planar.; Subgraf tersebut tidak harus merupakan subgraf terinduksi (cukup membuang sisi tambahan yang tidak perlu).; Strategi pencarian cepat: cari 5 simpul yang saling terhubung penuh (klik $K_5$), atau cari dua kelompok 3 simpul yang terhubung penuh lintas kelompok ($K_{3,3}$). (Rujukan: Rosen (2019), Bab 10.7; Chartrand & Zhang (2012), Bab 9.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena sifat planar menurun ke subgraf, jika $G$ memuat subgraf isomorfik dengan $K_5$ atau $K_{3,3}$, $G$ pasti tak planar. Notasi baku mengikuti Rosen (2019), Bab 10.7; Chartrand & Zhang (2012), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertifikat cepat: temukan 5 simpul membentuk $K_5$ atau $3+3$ simpul membentuk $K_{3,3}$ tanpa mengharuskan $G$ sendiri padat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf oktahedron ditambah satu diagonal dalam ($v=6, e=13$) pasti tak planar (juga terlihat dari $13 > 12$). Graf prisma pentagonal ditambah 3 diagonal silang dapat memuat $K_{3,3}$. Latihan: berapa banyak salinan berbeda $K_5$ di dalam $K_7$? (jawab: $\binom{7}{5} = 21$ subgraf $K_5$).</p>
  <h4>Batas Cakupan</h4><p>Subdivisi (memasukkan simpul derajat 2 di tengah sisi) membutuhkan Teorema Kuratowski pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi langsung dari uji Euler (Bab 7–10) menuju karakterisasi struktural (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Menuntut subgraf $K_{3,3}$ harus terinduksi (bebas sisi ekstra di dalam partisi 3 simpul), padahal keberadaan sisi ekstra tidak menggugurkan bukti ketakplanaran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Graf Planar Maksimal, Triangulasi, dan Sifat Struktural</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji graf planar sederhana yang sudah 'penuh': penambahan satu sisi baru mana pun akan merusak keterplanarannya. Fokusnya adalah ekuivalensi triangulasi dengan e = 3v - 6, keterhubungan-3, serta konstruksi bertahap graf Apollonian.</p>

  <details>
  <summary><h3>A. Definisi graf planar maksimal dan ekuivalensi dengan triangulasi</h3></summary>

  <p><strong>Catatan:</strong> Memahami bahwa graf planar maksimal (untuk $v \ge 3$) identik dengan triangulasi bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa graf planar maksimal (untuk $v \ge 3$) identik dengan triangulasi bidang.</p>
  <h4>Poin bahasan</h4><p>Graf planar sederhana $G$ disebut planar maksimal bila penambahan sisi baru di antara dua simpul tak bertetangga mana pun selalu menghasilkan graf tak planar.; Untuk $v \ge 3$, suatu graf planar sederhana adalah planar maksimal jika dan hanya jika setiap mukanya (termasuk muka luar) dibatasi tepat oleh segitiga ($\deg(f_i) = 3$).; Syarat numerik ekuivalen: $e = 3v - 6$ dan $f = 2v - 4$.; Catatan: untuk $v=3$, satu-satunya graf planar maksimal adalah $K_3$; untuk $v=4$, $K_4$. (Rujukan: Diestel (2017), Bab 4.2 (Prop. 4.2.8 & Cor. 4.2.10); West (2001), Bab 6.1 (Prop. 6.1.24).)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf planar sederhana $G$ disebut planar maksimal bila penambahan sisi baru di antara dua simpul tak bertetangga mana pun selalu menghasilkan graf tak planar. Notasi baku mengikuti Diestel (2017), Bab 4.2 (Prop. 4.2.8 & Cor. 4.2.10); West (2001), Bab 6.1 (Prop. 6.1.24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekuivalensi ($v \ge 3$, $G$ planar sederhana): planar maksimal $\iff$ setiap muka segitiga $\iff e = 3v - 6 \iff f = 2v - 4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_4$ ($4,6,4$) dan oktahedron ($6,12,8$) adalah triangulasi karena setiap mukanya segitiga. Latihan: apakah $K_5 - e$ ($v=5, e=9$) merupakan graf planar maksimal? (jawab: ya, karena $e = 9 = 3(5)-6$ dan seluruh $f = 6$ mukanya adalah segitiga; menambah 1 sisi menghasilkan $K_5$ yang tak planar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas triangulasi Delaunay geometris yang memaksimalkan sudut minimum.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk memahami bangun Platonik segitiga (Bab 12) dan Teorema Fáry (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap suatu graf sederhana dengan $e=3v-6$ otomatis planar tanpa memeriksa keterplanarannya terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan embedding menjadi triangulasi (edge completion)</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan sisi-sisi baru ke dalam muka non-segitiga untuk mengubah sembarang graf planar menjadi triangulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan sisi-sisi baru ke dalam muka non-segitiga untuk mengubah sembarang graf planar menjadi triangulasi.</p>
  <h4>Poin bahasan</h4><p>Setiap graf planar sederhana terhubung dengan $v \ge 3$ dapat diperkaya sisi barunya hingga menjadi triangulasi tanpa menambah simpul.; Prosedur: jika terdapat muka $f_i$ berderajat $k \ge 4$, tarik diagonal di dalam $f_i$ antara dua simpul tak bertetangga pada batasnya.; Diagonal harus dipastikan belum menjadi sisi graf di luar muka $f_i$ agar tidak membentuk sisi paralel.; Jumlah sisi yang wajib ditambahkan adalah tepat $(3v - 6) - e$ sisi. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Triangulations); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap graf planar sederhana terhubung dengan $v \ge 3$ dapat diperkaya sisi barunya hingga menjadi triangulasi tanpa menambah simpul. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Triangulations); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Defisit triangulasi: $\Delta e = (3v - 6) - e = \sum_{i=1}^{f} (\deg(f_i) - 3)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siklus $C_5$ ($v=5, e=5$) membutuhkan $(3(5)-6) - 5 = 4$ diagonal (2 di dalam $C_5$ dan 2 di luar $C_5$) untuk menjadi triangulasi. Latihan: berapa sisi yang harus ditambahkan ke kubus $Q_3$ ($v=8, e=12$) agar menjadi triangulasi? (jawab: $(3(8)-6) - 12 = 18 - 12 = 6$ sisi — tepat satu diagonal pada masing-masing dari 6 muka persegi!).</p>
  <h4>Batas Cakupan</h4><p>Catatan: jika dua simpul pada muka yang sama sudah terhubung di luar, pilih pasangan simpul lain pada batas muka.</p>
  <h4>Keterkaitan</h4><p>Teknik augmentasi triangulasi digunakan dalam bukti Teorema Fáry (Bab 18) dan pengkodean peta.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan diagonal antar dua simpul yang sudah bertetangga di luar muka sehingga diam-diam menciptakan sisi ganda.</p>
  </details>

  <details>
  <summary><h3>C. Keterhubungan-3 dan ketiadaan titik potong pada triangulasi ($v \ge 4$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap triangulasi dengan minimal 4 simpul bersifat terhubung-3 ($\kappa(G) \ge 3$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap triangulasi dengan minimal 4 simpul bersifat terhubung-3 ($\kappa(G) \ge 3$).</p>
  <h4>Poin bahasan</h4><p>Setiap triangulasi dengan $v \ge 4$ tidak memiliki simpul berderajat $\le 2$, karena simpul derajat 2 harus berada pada muka segitiga namun tidak ada sisi penutup luar yang cukup tanpa merusak kesederhanaan.; Oleh sebab itu $\delta(G) \ge 3$ untuk setiap triangulasi $v \ge 4$.; Lebih kuat lagi, menghapus 1 atau 2 simpul mana pun tidak dapat memutus triangulasi ($\kappa(G) \ge 3$).; Menurut Teorema Whitney, implikasinya adalah setiap triangulasi ($v \ge 4$) memiliki embedding bola yang unik (sampai pembalikan cermin). (Rujukan: Diestel (2017), Bab 4.2 & 4.3; Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap triangulasi dengan $v \ge 4$ tidak memiliki simpul berderajat $\le 2$, karena simpul derajat 2 harus berada pada muka segitiga namun tidak ada sisi penutup luar yang cukup tanpa merusak kesederhanaan. Notasi baku mengikuti Diestel (2017), Bab 4.2 & 4.3; Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai keterhubungan triangulasi ($v \ge 4$): $3 \le \kappa(G) \le \delta(G) \le 5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$ ($v=4$), $\kappa(K_4) = 3$; pada oktahedron ($v=6$), $\kappa = 4$. Latihan: mengapa $K_3$ ($v=3$) dikecualikan dari pernyataan $\kappa(G) \ge 3$? (jawab: karena $K_3$ hanya memiliki 3 simpul dan $\kappa(K_3) = 2$).</p>
  <h4>Batas Cakupan</h4><p>Batas atas keterhubungan triangulasi planar adalah $\kappa(G) \le \delta(G) \le 5$.</p>
  <h4>Keterkaitan</h4><p>Menjamin keunikan embedding bola untuk seluruh polihedron segitiga pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua graf planar terhubung-3 pasti triangulasi (tandingan: kubus $Q_3$ terhubung-3 tetapi semua mukanya segiempat).</p>
  </details>

  <details>
  <summary><h3>D. Dual dari triangulasi adalah graf planar kubik (3-reguler)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan triangulasi dengan kelas graf kubik (3-reguler) tanpa jembatan melalui dualitas muka–simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan triangulasi dengan kelas graf kubik (3-reguler) tanpa jembatan melalui dualitas muka–simpul.</p>
  <h4>Poin bahasan</h4><p>Karena setiap muka triangulasi memiliki derajat tepat 3, setiap simpul pada graf dual $G^*$ berderajat tepat 3.; Jadi, dual suatu triangulasi selalu merupakan graf planar kubik (3-reguler) terhubung-2/3.; Contoh klasik: dual dari ikosahedron ($v=12, e=30, f=20$ segitiga) adalah dodekahedron ($v=20, e=30, f=12$ segilima, 3-reguler). (Rujukan: West (2001), Bab 6.1; Wilson (1996), Bab 5, §15.)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap muka triangulasi memiliki derajat tepat 3, setiap simpul pada graf dual $G^*$ berderajat tepat 3. Notasi baku mengikuti West (2001), Bab 6.1; Wilson (1996), Bab 5, §15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Korespondensi: $G$ triangulasi $(v, 3v-6, 2v-4) \iff G^*$ planar 3-reguler tanpa jembatan $(2v-4, 3v-6, v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dual dari oktahedron (8 segitiga) adalah kubus $Q_3$ (8 simpul, 3-reguler). Latihan: jika suatu triangulasi memiliki 10 simpul, berapa jumlah simpul, sisi, dan derajat tiap simpul pada graf dualnya? (jawab: $f = 2(10)-4 = 16$ simpul dual, $e = 3(10)-6 = 24$ sisi dual, semua simpul dual berderajat 3).</p>
  <h4>Batas Cakupan</h4><p>Sifat dual graf umum dibahas penuh pada Bab 13–14.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan simetri indah antara triangulasi dan peta 3-reguler (seperti sarang lebah dan fullerene).</p>
  <h4>Kesalahan umum</h4><p>Menghitung derajat simpul dual tanpa mengecek apakah semua muka primal berbentuk segitiga.</p>
  </details>

  <details>
  <summary><h3>E. Jaringan Apollonian (triangulasi tersarang dari $K_3$)</h3></summary>

  <p><strong>Catatan:</strong> Mengenal konstruksi rekursif triangulasi paling sederhana dengan menyisipkan simpul baru di dalam segitiga yang ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal konstruksi rekursif triangulasi paling sederhana dengan menyisipkan simpul baru di dalam segitiga yang ada.</p>
  <h4>Poin bahasan</h4><p>Mulai dari segitiga $K_3$ (atau $K_4$ di bola). Pada setiap langkah, pilih satu muka segitiga $ABC$ dan sisipkan simpul baru $x$ di dalamnya.; Hubungkan $x$ ke ketiga sudut $A, B, C$: operasi ini menambah $(\Delta v, \Delta e, \Delta f) = (+1, +3, +2)$.; Seluruh muka tetap berupa segitiga; graf hasil disebut jaringan Apollonian atau 3-tree planar.; Untuk setiap $v \ge 3$, jaringan Apollonian memiliki tepat $e = 3v-6$ sisi dan selalu punya simpul berderajat 3. (Rujukan: Bondy & Murty (2008), Bab 10.2; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai dari segitiga $K_3$ (atau $K_4$ di bola). Pada setiap langkah, pilih satu muka segitiga $ABC$ dan sisipkan simpul baru $x$ di dalamnya. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian langkah: $(v, e, f) \mapsto (v+1, e+3, f+2)$, menjaga $e = 3v-6$ dan $f = 2v-4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mulai dari $K_4$ ($4,6,4$), lakukan 3 kali penyisipan simpul baru: $v=7, e=15, f=10$. Cek: $15 = 3(7)-6$ dan $10 = 2(7)-4$. Latihan: mulai dari $K_3$ ($3,3,2$), berapa kali penyisipan diperlukan untuk membentuk jaringan Apollonian dengan $v=11$ simpul? (jawab: $11 - 3 = 8$ penyisipan, menghasilkan $e=27$ dan $f=18$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat fraktal lingkaran Apollonian di bidang kompleks.</p>
  <h4>Keterkaitan</h4><p>Memberi contoh konstruktif bahwa triangulasi ada untuk setiap $v \ge 3$.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap triangulasi adalah jaringan Apollonian (tandingan: oktahedron berderajat minimum 4 sehingga tidak punya simpul derajat 3!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Polihedron Cembung dan Klasifikasi Lima Bangun Platonik</h2></summary>

<p><strong>Catatan:</strong> Salah satu aplikasi teragung Formula Euler dalam sejarah matematika adalah pembuktian bahwa hanya terdapat tepat lima polihedron beraturan cembung (bangun Platonik). Bab ini menurunkan kelima solusi secara aljabar ketat dan mengaitkannya dengan graf dual serta fullerene.</p>

  <details>
  <summary><h3>A. Dari polihedron cembung ke graf bidang (proyeksi Schlegel)</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan kerangka (1-skeleton) setiap polihedron cembung 3D menjadi graf bidang terhubung-3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kerangka (1-skeleton) setiap polihedron cembung 3D menjadi graf bidang terhubung-3.</p>
  <h4>Poin bahasan</h4><p>Menurut Teorema Steinitz, suatu graf adalah kerangka polihedron cembung 3D jika dan hanya jika graf tersebut planar sederhana dan terhubung-3.; Dengan memproyeksikan seluruh titik dan rusuk dari titik dekat pusat salah satu muka (diagram Schlegel), diperoleh graf bidang tanpa persilangan.; Titik sudut polihedron menjadi simpul ($v$), rusuk menjadi sisi ($e$), dan sisi datar (termasuk muka dasar yang terproyeksi ke muka luar) menjadi muka ($f$).; Oleh sebab itu, setiap polihedron cembung wajib memenuhi $v - e + f = 2$. (Rujukan: Diestel (2017), Bab 4.2; Bondy & Murty (2008), Bab 10.1 (Schlegel diagrams).)</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Teorema Steinitz, suatu graf adalah kerangka polihedron cembung 3D jika dan hanya jika graf tersebut planar sederhana dan terhubung-3. Notasi baku mengikuti Diestel (2017), Bab 4.2; Bondy & Murty (2008), Bab 10.1 (Schlegel diagrams).</p>
  <h4>Rumus &amp; prosedur</h4><p>Korespondensi proyeksi: $\text{titik sudut} \leftrightarrow v$, $\text{rusuk} \leftrightarrow e$, $\text{muka} \leftrightarrow f$, $v - e + f = 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prisma segitiga ($v=6, e=9, f=5$) memiliki diagram Schlegel berupa dua segitiga konsentris yang dihubungkan tiga rusuk radial; $6-9+5=2$. Latihan: prisma segilima memiliki berapa $v, e, f$ pada diagram Schlegel-nya? (jawab: $v=10, e=15, f=7$, cek $10-15+7=2$).</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh Teorema Steinitz (arah balik dari graf planar terhubung-3 ke geometri 3D) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri ruang klasik langsung dengan Formula Euler Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung muka dasar tempat proyeksi dilakukan sebagai muka luar sehingga mendapat $v - e + f = 1$.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan ketidaksamaan $\dfrac{1}{k} + \dfrac{1}{r} > \dfrac{1}{2}$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan Diophantine yang membatasi pasangan $(k, r)$ pada seluruh bangun Platonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan Diophantine yang membatasi pasangan $(k, r)$ pada seluruh bangun Platonik.</p>
  <h4>Poin bahasan</h4><p>Pada polihedron beraturan, setiap simpul berderajat sama $k \ge 3$ dan setiap muka berupa poligon beraturan $r$-sisi dengan $r \ge 3$.; Dari jabat tangan simpul: $kv = 2e \implies v = \dfrac{2e}{k}$.; Dari jabat tangan muka: $rf = 2e \implies f = \dfrac{2e}{r}$.; Substitusi ke $v - e + f = 2$: $\dfrac{2e}{k} - e + \dfrac{2e}{r} = 2 \implies \dfrac{1}{k} + \dfrac{1}{r} = \dfrac{1}{2} + \dfrac{1}{e} > \dfrac{1}{2}$. (Rujukan: Wilson (1996), Bab 5, §13 (The five Platonic solids); Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada polihedron beraturan, setiap simpul berderajat sama $k \ge 3$ dan setiap muka berupa poligon beraturan $r$-sisi dengan $r \ge 3$. Notasi baku mengikuti Wilson (1996), Bab 5, §13 (The five Platonic solids); Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan kunci: $\dfrac{1}{k} + \dfrac{1}{r} - \dfrac{1}{2} = \dfrac{1}{e} > 0$, setara dengan $(k-2)(r-2) \lt 4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $k=3, r=3$: $\frac{1}{3}+\frac{1}{3} = \frac{2}{3} > \frac{1}{2}$, memberi $\frac{1}{e} = \frac{1}{6} \implies e = 6$ (tetrahedron). Latihan: uji pasangan $(k, r) = (4, 4)$! (jawab: $\frac{1}{4}+\frac{1}{4} = \frac{1}{2}$, tidak lebih besar dari $\frac{1}{2}$, sehingga tidak ada polihedron cembung 4-reguler bermuka segiempat).</p>
  <h4>Batas Cakupan</h4><p>Jika $\frac{1}{k}+\frac{1}{r}=\frac{1}{2}$ (yaitu $(3,6), (4,4), (6,3)$), hasilnya adalah pengubinan tak hingga bidang datar (tessellation).</p>
  <h4>Keterkaitan</h4><p>Membuktikan tuntas mengapa hanya ada 5 bangun Platonik tanpa gambar coba-coba.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan $(k,r) = (3,6)$ atau $(4,4)$ sebagai bangun Platonik padahal $\frac{1}{k}+\frac{1}{r} = \frac{1}{2}$ memberi $e=\infty$.</p>
  </details>

  <details>
  <summary><h3>C. Daftar lengkap $(k, r, v, e, f)$ lima bangun Platonik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung secara eksplisit semua parameter untuk kelima solusi bilangan bulat dari $(k-2)(r-2) \lt 4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara eksplisit semua parameter untuk kelima solusi bilangan bulat dari $(k-2)(r-2) \lt 4$.</p>
  <h4>Poin bahasan</h4><p>Karena $k, r \ge 3$, nilai $(k-2)(r-2) \in \{1, 2, 3\}$, yang menghasilkan tepat lima pasangan: $(3,3), (3,4), (4,3), (3,5), (5,3)$.; Tetrahedron $(3,3)$: $e=6, v=4, f=4$.; Kubus / Heksahedron $(3,4)$: $e=12, v=8, f=6$.; Oktahedron $(4,3)$: $e=12, v=6, f=8$.; Dodekahedron $(3,5)$: $e=30, v=20, f=12$.; Ikosahedron $(5,3)$: $e=30, v=12, f=20$. (Rujukan: Bondy & Murty (2008), Bab 10.2; Chartrand & Zhang (2012), Bab 9.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $k, r \ge 3$, nilai $(k-2)(r-2) \in \{1, 2, 3\}$, yang menghasilkan tepat lima pasangan: $(3,3), (3,4), (4,3), (3,5), (5,3)$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2; Chartrand & Zhang (2012), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus tertutup: $e = \dfrac{2kr}{2k+2r-kr}$, $v = \dfrac{2e}{k}$, $f = \dfrac{2e}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $(k,r)=(3,5)$: $\frac{1}{e} = \frac{1}{3}+\frac{1}{5}-\frac{1}{2} = \frac{10+6-15}{30} = \frac{1}{30} \implies e=30, v=2(30)/3=20, f=2(30)/5=12$. Latihan: verifikasi perhitungan yang sama untuk ikosahedron $(k,r)=(5,3)$! (jawab: $e=30, v=60/5=12, f=60/3=20$; cek $12-30+20=2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat simetri grup putaran $A_4, S_4, A_5$ bangun Platonik.</p>
  <h4>Keterkaitan</h4><p>Daftar lima bangun dipakai langsung sebagai contoh kanonis dualitas di Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai $v$ dan $f$ antara kubus ($v=8, f=6$) dan oktahedron ($v=6, f=8$), atau antara dodekahedron dan ikosahedron.</p>
  </details>

  <details>
  <summary><h3>D. Pasangan dualitas di antara lima bangun Platonik</h3></summary>

  <p><strong>Catatan:</strong> Melihat bagaimana menukar $k$ dan $r$ menukar $v$ dan $f$ sehingga mengelompokkan bangun Platonik dalam pasangan dual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana menukar $k$ dan $r$ menukar $v$ dan $f$ sehingga mengelompokkan bangun Platonik dalam pasangan dual.</p>
  <h4>Poin bahasan</h4><p>Menukar peran $(k, r) \leftrightarrow (r, k)$ mengubah $(v, e, f) \leftrightarrow (f, e, v)$.; Tetrahedron $(3,3)$ adalah dual diri (self-dual): graf dualnya isomorfik dengan dirinya sendiri ($K_4$).; Kubus $(3,4)$ dan oktahedron $(4,3)$ saling dual ($8,12,6 \leftrightarrow 6,12,8$).; Dodekahedron $(3,5)$ dan ikosahedron $(5,3)$ saling dual ($20,30,12 \leftrightarrow 12,30,20$). (Rujukan: Wilson (1996), Bab 5, §15; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Menukar peran $(k, r) \leftrightarrow (r, k)$ mengubah $(v, e, f) \leftrightarrow (f, e, v)$. Notasi baku mengikuti Wilson (1996), Bab 5, §15; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi dual Platonik: $(k,r,v,e,f) \longmapsto (r,k,f,e,v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghubungkan titik pusat 6 muka persegi kubus membentuk 8 segitiga yang bertemu 4 per titik sudut — tepat oktahedron. Latihan: bangun apakah yang terbentuk bila pusat ke-20 muka segitiga ikosahedron dihubungkan? (jawab: dodekahedron, dengan 20 titik sudut, 30 rusuk, dan 12 muka segilima).</p>
  <h4>Batas Cakupan</h4><p>Sifat umum graf dual diri dibahas tuntas di Bab 14B.</p>
  <h4>Keterkaitan</h4><p>Intuisi geometris terbaik sebelum mendefinisikan graf dual abstrak pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah sisi ($e$) ikut berubah saat melakukan dualisasi polihedron.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi pada fullerene dan bola sepak: 12 muka segilima wajib ada</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa setiap graf planar 3-reguler yang semua mukanya segilima atau segienam wajib punya tepat 12 muka segilima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa setiap graf planar 3-reguler yang semua mukanya segilima atau segienam wajib punya tepat 12 muka segilima.</p>
  <h4>Poin bahasan</h4><p>Misalkan $f_5$ adalah banyak muka segilima dan $f_6$ adalah banyak muka segienam pada graf planar 3-reguler ($3v = 2e$).; Jumlah muka $f = f_5 + f_6$, dan jumlah derajat muka $5f_5 + 6f_6 = 2e$.; Dari $v - e + f = 2$, kalikan 6: $6v - 6e + 6f = 12$. Karena $6v = 4e$, menjadi $6f - 2e = 12$.; Substitusi: $6(f_5 + f_6) - (5f_5 + 6f_6) = 12 \implies f_5 = 12$! Jumlah $f_6$ tidak terbatas oleh rumus ini. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Truncated icosahedron / fullerene); Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $f_5$ adalah banyak muka segilima dan $f_6$ adalah banyak muka segienam pada graf planar 3-reguler ($3v = 2e$). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Truncated icosahedron / fullerene); Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus fullerene: $f_5 = 12$ (tetap), $f = 12 + f_6$, $e = 30 + 3f_6$, $v = 20 + 2f_6$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bola sepak klasik (ikosahedron terpotong / fullerene $C_{60}$) memiliki $f_5 = 12$ segilima dan $f_6 = 20$ segienam, sehingga $2e = 5(12)+6(20)=180 \implies e=90, v=60$. Cek: $60-90+32=2$. Latihan: sebuah molekul fullerene hipotetis memiliki 12 segilima dan 15 segienam; berapa banyak atom karbon ($v$) dan ikatan ($e$)-nya? (jawab: $2e = 5(12)+6(15) = 150 \implies e = 75$, $v = 2(75)/3 = 50$ atom).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stabilitas kimia atau energi regangan ikatan fullerene.</p>
  <h4>Keterkaitan</h4><p>Versi dual dari persamaan defisiensi derajat $\sum(6-\deg(x)) = 12$ pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa nilai $f_6$ juga harus bernilai 20 pada semua bola fullerene.</p>
  </details>

  <details>
  <summary><h3>F. Pengubinan bidang tak hingga ($(3,6), (4,4), (6,3)$) sebagai kasus batas</h3></summary>

  <p><strong>Catatan:</strong> Memahami perbedaan geometris antara polihedron tertutup ($\frac{1}{k}+\frac{1}{r} > \frac{1}{2}$) dan pengubinan bidang ($\frac{1}{k}+\frac{1}{r} = \frac{1}{2}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan geometris antara polihedron tertutup ($\frac{1}{k}+\frac{1}{r} > \frac{1}{2}$) dan pengubinan bidang ($\frac{1}{k}+\frac{1}{r} = \frac{1}{2}$).</p>
  <h4>Poin bahasan</h4><p>Jika $(k-2)(r-2) = 4$, diperoleh tiga solusi tepat: $(3,6)$ segitiga, $(4,4)$ persegi, dan $(6,3)$ heksagonal (sarang lebah).; Pada kasus ini $\frac{1}{k}+\frac{1}{r} = \frac{1}{2}$, sehingga sudut-sudut poligon bertemu tepat $360^\circ$ di tiap simpul datar.; Hanya untuk $(k-2)(r-2) \lt 4$ jumlah sudut kurang dari $360^\circ$, memaksa permukaan melengkung menutup menjadi bola (polihedron cembung). (Rujukan: Bondy & Murty (2008), Bab 10.2; Wilson (1996), Bab 5, §13.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $(k-2)(r-2) = 4$, diperoleh tiga solusi tepat: $(3,6)$ segitiga, $(4,4)$ persegi, dan $(6,3)$ heksagonal (sarang lebah). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2; Wilson (1996), Bab 5, §13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi kelengkungan sudut: $\frac{1}{k}+\frac{1}{r} > \frac{1}{2}$ (bola/eliptik), $= \frac{1}{2}$ (bidang datar), $\lt \frac{1}{2}$ (hiperbolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sarang lebah heksagonal ($k=3, r=6$) memenuhi $\frac{1}{3}+\frac{1}{6} = \frac{1}{2}$ dan tidak dapat menutup menjadi polihedron cembung tanpa menambah segilima. Latihan: berapa derajat jumlah sudut interior 3 buah segienam beraturan yang bertemu di satu titik? (jawab: $3 \times 120^\circ = 360^\circ$, tepat datar).</p>
  <h4>Batas Cakupan</h4><p>Pengubinan hiperbolik ($(k-2)(r-2) > 4$) adalah kajian Geometri Hiperbolik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas solusi Diophantine Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kisi heksagonal hingga di bidang melanggar formula Euler (padahal di batas luarnya derajat muka luar sangat besar sehingga $v-e+f=2$ tetap berlaku).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Graf Dual Geometris (G*) dan Dualitas Sisi-Muka</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun graf dual geometris G* secara eksplisit dari suatu graf bidang G. Pembaca belajar aturan korespondensi simpul–muka, sisi–sisi, serta menangani munculnya loop dan sisi paralel yang sering terjadi walaupun graf awalnya sederhana.</p>

  <details>
  <summary><h3>A. Konstruksi graf dual $G^*$ dari graf bidang $G$</h3></summary>

  <p><strong>Catatan:</strong> Membangun graf dual $G^*$ langkah demi langkah dari sembarang embedding planar $G$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun graf dual $G^*$ langkah demi langkah dari sembarang embedding planar $G$.</p>
  <h4>Poin bahasan</h4><p>Tempatkan tepat 1 simpul dual $v_f^*$ di dalam setiap muka $f \in F(G)$ (termasuk muka luar!).; Untuk setiap sisi $e \in E(G)$ yang memisahkan muka $f_1$ dan $f_2$, gambar 1 sisi dual $e^*$ yang menghubungkan $v_{f_1}^*$ dan $v_{f_2}^*$ serta memotong tepat sisi $e$ saja (tidak memotong sisi $G$ lain maupun sisi dual lain).; Jika $e$ adalah jembatan (kedua sisinya menghadap muka $f$ yang sama), maka $e^*$ berupa loop di $v_f^*$.; Graf dual $G^*$ yang dihasilkan selalu merupakan graf bidang terhubung. (Rujukan: West (2001), Bab 6.1 (Dual Graphs); Wilson (1996), Bab 5, §15.)</p>
  <h4>Definisi &amp; notasi</h4><p>Tempatkan tepat 1 simpul dual $v_f^*$ di dalam setiap muka $f \in F(G)$ (termasuk muka luar!). Notasi baku mengikuti West (2001), Bab 6.1 (Dual Graphs); Wilson (1996), Bab 5, §15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Korespondensi dasar: $v(G^*) = f(G)$, $e(G^*) = e(G)$, dan jika $G$ terhubung maka $f(G^*) = v(G)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$ ($v=4, e=4, f=2$), dual $C_4^*$ terdiri dari 2 simpul (dalam dan luar) yang dihubungkan 4 sisi paralel. Latihan: bangun graf dual dari pohon bintang $K_{1,4}$ ($v=5, e=4, f=1$)! (jawab: 1 simpul dual di muka luar dengan 4 loop, sehingga $v^*=1, e^*=4$).</p>
  <h4>Batas Cakupan</h4><p>Graf dual bergantung pada embedding $G$ tertentu; satu graf planar non-3-terhubung dapat punya dua graf dual tak isomorfik.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi sifat aljabar dualitas (Bab 14) dan bukti tree–cotree Euler (Bab 6C).</p>
  <h4>Kesalahan umum</h4><p>Lupa meletakkan simpul dual di muka luar sehingga jumlah simpul dual kurang 1.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan derajat simpul dual dengan derajat muka primal</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bahwa $\deg_{G^*}(v_f^*) = \deg_G(f)$ untuk setiap muka $f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa $\deg_{G^*}(v_f^*) = \deg_G(f)$ untuk setiap muka $f$.</p>
  <h4>Poin bahasan</h4><p>Setiap sisi yang membatasi muka $f$ menghasilkan tepat satu ujung sisi dual yang menempel pada $v_f^*$.; Jika sisi tersebut adalah jembatan pada $f$, sisi dualnya adalah loop di $v_f^*$ yang menyumbang 2 pada $\deg_{G^*}(v_f^*)$ — persis sama dengan kontribusi 2 jembatan pada $\deg_G(f)$.; Oleh sebab itu, barisan derajat simpul $G^*$ identik dengan barisan derajat muka $G$. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Dual graph degrees); Diestel (2017), Bab 4.6.)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sisi yang membatasi muka $f$ menghasilkan tepat satu ujung sisi dual yang menempel pada $v_f^*$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Dual graph degrees); Diestel (2017), Bab 4.6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas: $\deg_{G^*}(v_f^*) = \deg_G(f)$, dan $\sum_{v^* \in V(G^*)} \deg_{G^*}(v^*) = \sum_{f \in F(G)} \deg_G(f) = 2e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf roda $W_4$ ($v=5, e=8, f=5$: 4 segitiga dan 1 segiempat luar), barisan derajat muka $W_4$ adalah $(4,3,3,3,3)$, yang persis menjadi barisan derajat simpul $W_4^*$. Latihan: sebuah graf planar terhubung punya muka berderajat $3, 3, 4, 5, 5$; berapa jumlah sisi $G^*$ dan derajat tertingginya? (jawab: $\sum \deg = 20 \implies e^* = 10$ sisi, dan $\Delta(G^*) = 5$).</p>
  <h4>Batas Cakupan</h4><p>Sifat ini berlaku penuh untuk multigraf dan graf berloop.</p>
  <h4>Keterkaitan</h4><p>Memastikan kebenaran dualitas triangulasi $\leftrightarrow$ kubik (Bab 11D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap derajat loop pada simpul dual bernilai 1 bukannya 2.</p>
  </details>

  <details>
  <summary><h3>C. Ketidakunikan graf dual abstrak untuk graf yang bukan terhubung-3</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dua embedding bidang berbeda dari satu graf planar yang sama bisa menghasilkan dua graf dual yang tidak isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa dua embedding bidang berbeda dari satu graf planar yang sama bisa menghasilkan dua graf dual yang tidak isomorfik.</p>
  <h4>Poin bahasan</h4><p>Konstruksi $G^*$ bergantung pada gambar bidang $G$, bukan semata-mata graf abstraknya.; Jika $G$ hanya terhubung-1 atau terhubung-2, bagian-bagian graf dapat diputar atau dipindahkan ke muka lain, mengubah derajat muka.; Akibatnya barisan derajat simpul $G^*$ dapat berbeda sehingga dua dual tersebut tidak isomorfik.; Contoh kanonis: sebuah graf terhubung-2 ber-6 simpul dapat digambar dengan derajat muka $(3,3,4,6)$ atau $(3,3,5,5)$. (Rujukan: West (2001), Bab 6.1 (Example: non-isomorphic duals); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi $G^*$ bergantung pada gambar bidang $G$, bukan semata-mata graf abstraknya. Notasi baku mengikuti West (2001), Bab 6.1 (Example: non-isomorphic duals); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema keunikan dual: jika $G$ terhubung-3 dan planar, maka seluruh dual geometris $G^*$ saling isomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu $C_3$ dan satu $C_4$ berbagi satu simpul potong (gambar 1: di luar satu sama lain; gambar 2: $C_3$ di dalam $C_4$). Pada gambar 1, muka berderajat $(3, 4, 7)$; pada gambar 2, muka berderajat $(3, 7, 4)$ — sama! Namun pada graf terhubung-2 (misal satu segitiga ditambah satu lintasan panjang 3 antara dua simpulnya dan cabang lain), urutan muka bisa berbeda. Latihan: kondisi keterhubungan apakah yang menjamin seluruh dual dari graf planar $G$ saling isomorfik? (jawab: keterhubungan-3 / $3$-connected, menurut Teorema Whitney).</p>
  <h4>Batas Cakupan</h4><p>Bukti keunikan Whitney tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pembaca agar selalu menulis 'dual dari embedding $D$' bukan hanya 'dual dari $G$'.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 'graf dual dari graf $G$' seolah-olah selalu tunggal untuk setiap graf planar.</p>
  </details>

  <details>
  <summary><h3>D. Dualitas siklus–cutset (set pemotong tepi)</h3></summary>

  <p><strong>Catatan:</strong> Memahami korespondensi struktural terpenting antara graf primal $G$ dan dual $G^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami korespondensi struktural terpenting antara graf primal $G$ dan dual $G^*$.</p>
  <h4>Poin bahasan</h4><p>Suatu himpunan sisi $C \subseteq E(G)$ membentuk siklus (atau gabungan lepas siklus) dalam $G$ jika dan hanya jika himpunan sisi dual bersesuaian $C^* \subseteq E(G^*)$ merupakan cut-set (bond/edge-cut minimal) dalam $G^*$.; Secara simetris, bond minimal di $G$ berkorespondensi dengan siklus sederhana di $G^*$.; Kasus ukuran 1: loop di $G$ (siklus panjang 1) $\leftrightarrow$ jembatan di $G^*$ (bond ukuran 1). (Rujukan: Diestel (2017), Bab 4.6 (Duality: cycles and cuts); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu himpunan sisi $C \subseteq E(G)$ membentuk siklus (atau gabungan lepas siklus) dalam $G$ jika dan hanya jika himpunan sisi dual bersesuaian $C^* \subseteq E(G^*)$ merupakan cut-set (bond/edge-cut minimal) dalam $G^*$. Notasi baku mengikuti Diestel (2017), Bab 4.6 (Duality: cycles and cuts); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Korespondensi: $C$ siklus sederhana di $G$ $\iff C^*$ minimal edge-cut (bond) di $G^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$, siklus $C_3$ (3 sisi) memisahkan 1 muka segitiga dalam dari 3 muka lain; ketiga sisi dualnya tepat membentuk himpunan 3 sisi insiden pada simpul dual muka dalam (edge-cut minimal). Latihan: pada graf bidang $G$, jika suatu sisi $e$ merupakan jembatan, apa jenis sisi $e^*$ di $G^*$? (jawab: loop).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ruang siklus (cycle space) dan matroid grafik di luar cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Dasar pembuktian elegan tree–cotree Euler (Bab 6C) dan sifat aljabar dual di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa dua siklus pada $G$ selalu berkorespondensi dengan dua siklus pada $G^*$ (sebenarnya berkorespondensi dengan edge-cut!).</p>
  </details>

  <details>
  <summary><h3>E. Multigraf dual: kapan $G^*$ merupakan graf sederhana?</h3></summary>

  <p><strong>Catatan:</strong> Menentukan syarat agar graf dual $G^*$ tidak memiliki loop maupun sisi paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat agar graf dual $G^*$ tidak memiliki loop maupun sisi paralel.</p>
  <h4>Poin bahasan</h4><p>$G^*$ bebas loop $\iff$ $G$ bebas jembatan (edge-connectivity $\lambda(G) \ge 2$).; $G^*$ bebas sisi paralel $\iff$ $G$ tidak memiliki dua muka berbeda yang berbagi dua sisi atau lebih (setara: $G$ tidak punya 2-edge-cut).; Jadi, $G^*$ adalah graf sederhana jika dan hanya jika $G$ terhubung-3 secara sisi ($\lambda(G) \ge 3$, dan tanpa loop/sisi paralel bila ingin keduanya sederhana). (Rujukan: West (2001), Bab 6.1; Diestel (2017), Bab 4.6.)</p>
  <h4>Definisi &amp; notasi</h4><p>$G^*$ bebas loop $\iff$ $G$ bebas jembatan (edge-connectivity $\lambda(G) \ge 2$). Notasi baku mengikuti West (2001), Bab 6.1; Diestel (2017), Bab 4.6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kesederhanaan dual: $G^*$ tanpa loop $\iff \lambda(G) \ge 2$; $G^*$ tanpa sisi paralel $\iff \lambda(G) \ge 3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $C_4$ punya $\lambda(C_4) = 2$, sehingga $C_4^*$ memuat sisi paralel (bukan sederhana). Sebaliknya, $K_4$ punya $\lambda(K_4) = 3$, sehingga $K_4^* = K_4$ tetap sederhana. Latihan: apakah dual dari graf bipartit $K_{2,3}$ ($v=5, e=6, f=3$) merupakan graf sederhana? (jawab: tidak; ketiga muka segiempat saling berbagi 2 sisi masing-masing, sehingga $K_{2,3}^*$ adalah segitiga $C_3$ dengan setiap sisi digandakan — memiliki sisi paralel!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matroid dual abstrak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan analisis dual-ganda pada Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa dual dari setiap graf sederhana pasti juga graf sederhana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Sifat Aljabar Dualitas, Dual Diri (Self-Dual), dan Jembatan vs Loop</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas sifat involusi dual ganda (G** isomorfik dengan G untuk graf terhubung), keluarga graf dual diri (seperti roda W_n dan K4), penghapusan vs kontraksi dual, serta keanggunan jembatan yang berubah menjadi loop.</p>

  <details>
  <summary><h3>A. Dual dari dual: $G^{**} \cong G$ untuk graf bidang terhubung</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa menerapkan konstruksi dual dua kali berturut-turut memulihkan kembali graf bidang semula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa menerapkan konstruksi dual dua kali berturut-turut memulihkan kembali graf bidang semula.</p>
  <h4>Poin bahasan</h4><p>Jika $G$ graf bidang terhubung, maka $G^*$ juga terhubung dan setiap muka dari $G^*$ memuat tepat satu simpul asli dari $G$.; Dua simpul asli $u, w$ bertetangga lewat sisi $e$ jika dan hanya jika dua muka $G^*$ yang memuat $u, w$ berbagi sisi dual $e^*$.; Oleh sebab itu, $(G^*)^*$ isomorfik secara bidang dengan $G$.; Peringatan: bila $G$ TAK terhubung, $G^{**}$ akan menyatukan komponen sehingga $G^{**} \not\cong G$. (Rujukan: West (2001), Bab 6.1 (Prop. 6.1.14 / Theorem); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $G$ graf bidang terhubung, maka $G^*$ juga terhubung dan setiap muka dari $G^*$ memuat tepat satu simpul asli dari $G$. Notasi baku mengikuti West (2001), Bab 6.1 (Prop. 6.1.14 / Theorem); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Involusi dual: $G$ bidang terhubung $\implies G^{**} \cong G$ dan $(v, e, f) \to (f, e, v) \to (v, e, f)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$, dualnya adalah dua simpul dengan 4 sisi paralel ($4$ muka derajat 2); dual keduanya mengembalikan 4 simpul pada satu siklus $C_4$. Latihan: apa yang terjadi jika kita mengambil dual ganda dari $G = 2K_3$ (dua segitiga terpisah)? (jawab: $G^*$ adalah 3 simpul dengan dua bundel 3 sisi paralel membentuk 1 pohon dengan 3 sisi paralel masing-masing, lalu $G^{**}$ akan menyatukan satu simpul dari tiap segitiga menjadi graf kupu-kupu — tidak isomorfik dengan $2K_3$!).</p>
  <h4>Batas Cakupan</h4><p>Dualitas untuk graf tak terhubung dapat diatasi lewat dual abstrak matroid (luar cakupan buku ini).</p>
  <h4>Keterkaitan</h4><p>Menjamin simetri penuh seluruh teorema primal–dual pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $G^{**} \cong G$ tanpa mencantumkan syarat keterhubungan graf $G$.</p>
  </details>

  <details>
  <summary><h3>B. Graf dual diri (self-dual) dan syarat $v = f$, $e = 2v - 2$</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi syarat numerik wajib dan keluarga tak hingga graf dual diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi syarat numerik wajib dan keluarga tak hingga graf dual diri.</p>
  <h4>Poin bahasan</h4><p>Graf bidang terhubung $G$ disebut dual diri (self-dual) bila $G \cong G^*$.; Karena $v(G^*) = f(G)$, syarat perlu adalah $v = f$.; Substitusi ke Formula Euler $v - e + v = 2$ memberi $e = 2v - 2$.; Keluarga tak hingga graf dual diri paling sederhana adalah seluruh graf roda $W_n$ ($v = n+1, e = 2n, f = n+1$), termasuk $W_3 = K_4$. (Rujukan: Rosen (2019), Bab 10.7 (Latihan self-dual); Wilson (1996), Bab 5, §15.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bidang terhubung $G$ disebut dual diri (self-dual) bila $G \cong G^*$. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Latihan self-dual); Wilson (1996), Bab 5, §15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat perlu self-dual terhubung: $v = f = \dfrac{e}{2} + 1 \iff e = 2v - 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $W_4$ (piramida segiempat, $v=5, e=8, f=5$) adalah self-dual: 4 segitiga di samping + 1 segiempat alas $\leftrightarrow$ 4 simpul derajat 3 + 1 simpul puncak derajat 4. Latihan: mungkinkah ada graf planar dual diri dengan 7 simpul dan 11 sisi? (jawab: tidak, karena syarat perlu $e = 2(7) - 2 = 12$ sisi, bukan 11).</p>
  <h4>Batas Cakupan</h4><p>Sama seperti batas sisi, $e = 2v - 2$ hanya syarat perlu, bukan cukup untuk self-dual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi temuan tetrahedron self-dual di Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa setiap graf planar dengan $v = f$ pasti self-dual.</p>
  </details>

  <details>
  <summary><h3>C. Dualitas operasi hapus sisi dan kontraksi sisi: $(G - e)^* \cong G^* / e^*$</h3></summary>

  <p><strong>Catatan:</strong> Memahami bagaimana penghapusan sisi primal identik dengan kontraksi sisi dual dan sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana penghapusan sisi primal identik dengan kontraksi sisi dual dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Misalkan $e$ bukan jembatan di $G$. Menghapus $e$ menggabungkan dua muka $f_1, f_2$ menjadi satu muka baru.; Di graf dual $G^*$, menggabungkan dua simpul $v_{f_1}^*, v_{f_2}^*$ dan membuang $e^*$ tepat adalah operasi kontraksi $G^* / e^*$.; Secara simetris, jika $e$ bukan loop, mengontraksikan $e$ di $G$ identik dengan menghapus $e^*$ di $G^*$: $(G / e)^* \cong G^* - e^*$. (Rujukan: Diestel (2017), Bab 4.6; Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $e$ bukan jembatan di $G$. Menghapus $e$ menggabungkan dua muka $f_1, f_2$ menjadi satu muka baru. Notasi baku mengikuti Diestel (2017), Bab 4.6; Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dualitas operasi: $(G - e)^* \cong G^* / e^*$ (untuk $e$ bukan jembatan); $(G / e)^* \cong G^* - e^*$ (untuk $e$ bukan loop).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$, menghapus satu sisi ($K_4 - e$) menggabungkan 2 segitiga menjadi 1 segiempat; pada $K_4^* = K_4$, mengontraksikan satu sisi menggabungkan 2 simpul menjadi 1 simpul derajat 4 dengan 2 sisi paralel ($v=3, e=5, f=4$). Latihan: pada graf bidang $G$, jika $e$ bukan jembatan dan $G - e$ masih terhubung, berapa banyak simpul dan sisi $(G-e)^*$? (jawab: $v^* = f(G) - 1$ simpul dan $e^* = e(G) - 1$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Dualitas ini juga merupakan dasar sifat minor graf pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna dalam bukti induksi dan pemrosesan struktur data graf planar.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah pasangan dengan menulis $(G - e)^* \cong G^* - e^*$ (salah!).</p>
  </details>

  <details>
  <summary><h3>D. Dualitas graf Eulerian dan graf bipartit planar</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan teorema klasik: graf bidang terhubung bersifat Eulerian jika dan hanya jika dualnya bersifat bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema klasik: graf bidang terhubung bersifat Eulerian jika dan hanya jika dualnya bersifat bipartit.</p>
  <h4>Poin bahasan</h4><p>Graf terhubung adalah Eulerian (Buku 20) $\iff$ setiap simpul berderajat genap.; Di graf dual $G^*$, derajat muka = derajat simpul primal. Jika semua derajat simpul primal genap, semua muka $G^*$ berderajat genap.; Pada graf bidang terhubung, semua muka berderajat genap $\iff$ semua siklus berpanjang genap $\iff$ graf tersebut bipartit!; Jadi: $G$ Eulerian $\iff$ $G^*$ bipartit. (Rujukan: West (2001), Bab 6.1 (Theorem 6.1.32); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf terhubung adalah Eulerian (Buku 20) $\iff$ setiap simpul berderajat genap. Notasi baku mengikuti West (2001), Bab 6.1 (Theorem 6.1.32); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema dualitas: untuk graf bidang terhubung $G$, $G$ Eulerian $\iff G^*$ bipartit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: oktahedron ($4$-reguler, jadi Eulerian) memiliki dual kubus $Q_3$ (bipartit!). Sebaliknya, $Q_3$ bipartit $\iff$ oktahedron Eulerian. Latihan: apakah dual dari graf bipartit $K_{2,4}$ bersifat Eulerian? (jawab: ya! $K_{2,4}$ memiliki 4 muka segiempat, sehingga setiap simpul $K_{2,4}^*$ berderajat 4 — semua genap, dan terhubung, jadi Eulerian).</p>
  <h4>Batas Cakupan</h4><p>Bukti menggunakan sifat bahwa batas muka membangkitkan seluruh ruang siklus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan erat materi Buku 20 (Jalur & Sirkuit Euler) dengan Buku 22 secara konseptual.</p>
  <h4>Kesalahan umum</h4><p>Menguji keter-Eulerian graf dual tanpa mengingat bahwa sisi paralel tetap dihitung sesuai multiplisitasnya pada derajat simpul.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria planaritas abstrak (sekilas dualitas Whitney)</h3></summary>

  <p><strong>Catatan:</strong> Mengenal secara ringkas gagasan Hassler Whitney bahwa keterplanaran dapat didefinisikan murni tanpa geometri lewat eksistensi dual abstrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal secara ringkas gagasan Hassler Whitney bahwa keterplanaran dapat didefinisikan murni tanpa geometri lewat eksistensi dual abstrak.</p>
  <h4>Poin bahasan</h4><p>Whitney (1932) mendefinisikan graf dual abstrak $G'$ lewat korespondensi bond–cycle tanpa menyebut gambar di bidang.; Teorema Whitney: suatu graf $G$ planar jika dan hanya jika $G$ memiliki dual abstrak (combinatorial dual).; Gagasan ini melahirkan teori matroid (grafik vs kografik) dan mengonfirmasi bahwa planaritas adalah sifat kombinatorik murni. (Rujukan: Diestel (2017), Bab 4.6 (Theorem 4.6.3); Wilson (1996), Bab 5, §15.)</p>
  <h4>Definisi &amp; notasi</h4><p>Whitney (1932) mendefinisikan graf dual abstrak $G'$ lewat korespondensi bond–cycle tanpa menyebut gambar di bidang. Notasi baku mengikuti Diestel (2017), Bab 4.6 (Theorem 4.6.3); Wilson (1996), Bab 5, §15.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pernyataan ringkas: $G$ planar $\iff \exists G'$ dengan bijeksi $\phi: E(G)\to E(G')$ sehingga $C$ siklus di $G \iff \phi(C)$ bond di $G'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_5$ dan $K_{3,3}$ tidak memiliki dual abstrak yang korespondensi bond–cycle-nya sah. Latihan: jika suatu graf terhubung punya 6 simpul dan 10 sisi, apakah otomatis memiliki dual abstrak? (jawab: tidak — jika $G$ adalah graf $K_5$ dengan 1 simpul terhubung atau $K_5+1$ ekor, ia tetap tak planar sehingga tidak punya dual abstrak).</p>
  <h4>Batas Cakupan</h4><p>Definisi formal aksioma matroid graf berada di luar cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup filosofis bab dualitas sebelum masuk ke Kuratowski (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan dual abstrak hanya dari kesamaan angka $(v,e,f) = (f',e',v')$ tanpa syarat bond–cycle.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Subdivisi Tepi, Homeomorfisme, dan Teorema Kuratowski</h2></summary>

<p><strong>Catatan:</strong> Formula Euler dan batas sisi hanya memberi syarat perlu. Bab ini memperkenalkan syarat perlu SEKALIGUS cukup pertama yang mengkarakterisasi seluruh graf planar: Teorema Kuratowski (1930) melalui konsep subdivisi tepi dan homeomorfisme graf.</p>

  <details>
  <summary><h3>A. Operasi subdivisi tepi (edge subdivision) dan pelestarian planaritas</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan subdivisi tepi dan membuktikan bahwa subdivisi maupun penghapusannya tidak mengubah keterplanaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan subdivisi tepi dan membuktikan bahwa subdivisi maupun penghapusannya tidak mengubah keterplanaran.</p>
  <h4>Poin bahasan</h4><p>Subdivisi elementer pada sisi $uv$ mengganti sisi $uv$ dengan lintasan $u - w - v$ melalui satu simpul baru $w$ berderajat 2.; Graf $H'$ disebut subdivisi dari $H$ (dilambangkan $TH$) bila diperoleh dari $H$ melalui nol atau lebih subdivisi elementer.; Secara geometris, menaruh titik $w$ di tengah kurva sisi $uv$ tidak menciptakan maupun menghilangkan persilangan.; Oleh sebab itu, $G$ planar $\iff$ subdivisi $G'$ planar. (Rujukan: Rosen (2019), Bab 10.7 (Elementary subdivision); Diestel (2017), Bab 4.4.)</p>
  <h4>Definisi &amp; notasi</h4><p>Subdivisi elementer pada sisi $uv$ mengganti sisi $uv$ dengan lintasan $u - w - v$ melalui satu simpul baru $w$ berderajat 2. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Elementary subdivision); Diestel (2017), Bab 4.4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efek satu subdivisi elementer: $(\Delta v, \Delta e) = (+1, +1)$, dan derajat simpul baru selalu $2$; jumlah muka tetap ($\Delta f = 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: subdivisi satu sisi pada $K_5$ menghasilkan graf dengan $v=6, e=11$ yang tetap tak planar (meski bukan $K_5$ lagi). Latihan: jika setiap sisi pada $K_4$ disubdivisi tepat 1 kali, berapa $v$ dan $e$ graf hasilnya? (jawab: $v = 4 + 6 = 10$ simpul, $e = 2(6) = 12$ sisi, dan tetap planar).</p>
  <h4>Batas Cakupan</h4><p>Subdivisi berbeda dari kontraksi sisi (yang dibahas pada Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa utama Teorema Kuratowski pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan operasi subdivisi dengan penambahan simpul daun atau penambahan sisi baru.</p>
  </details>

  <details>
  <summary><h3>B. Graf homeomorfik dan kelas ekuivalensi topologis</h3></summary>

  <p><strong>Catatan:</strong> Memahami kapan dua graf dikatakan homeomorfik (berbagi bentuk kurva topologis yang sama).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan dua graf dikatakan homeomorfik (berbagi bentuk kurva topologis yang sama).</p>
  <h4>Poin bahasan</h4><p>Dua graf $G_1$ dan $G_2$ disebut homeomorfik bila keduanya dapat diperoleh dari graf ketiga $H$ melalui urutan subdivisi elementer.; Secara praktis, kita dapat menghapus (smooth) seluruh simpul berderajat 2 (yang bukan pada loop/sisi paralel) untuk membandingkan kerangka intinya.; Dua graf homeomorfik selalu memiliki status planaritas yang identik. (Rujukan: Rosen (2019), Bab 10.7 (Homeomorphic graphs); Chartrand & Zhang (2012), Bab 9.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Dua graf $G_1$ dan $G_2$ disebut homeomorfik bila keduanya dapat diperoleh dari graf ketiga $H$ melalui urutan subdivisi elementer. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Homeomorphic graphs); Chartrand & Zhang (2012), Bab 9.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghalusan simpul (smoothing): jika $\deg(w)=2$ dengan tetangga $u \ne v$, ganti $u-w-v$ menjadi sisi langsung $uv$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semua siklus $C_3, C_4, C_5, \dots$ saling homeomorfik karena semuanya adalah subdivisi dari $C_3$. Latihan: apakah $K_{2,3}$ ($v=5, e=6$) homeomorfik dengan graf hasil subdivisi satu sisi pada $K_{2,2}=C_4$? (jawab: tidak; $K_{2,3}$ memiliki 2 simpul berderajat 3, sedangkan subdivisi $C_4$ seluruh simpulnya berderajat 2).</p>
  <h4>Batas Cakupan</h4><p>Homeomorfisme graf tetap lebih sederhana daripada homeomorfisme ruang topologi umum.</p>
  <h4>Keterkaitan</h4><p>Istilah 'memuat subgraf homeomorfik dengan $K_5$ atau $K_{3,3}$' dipakai identik dengan 'memuat subdivisi $K_5$ atau $K_{3,3}$'.</p>
  <h4>Kesalahan umum</h4><p>Menghapus simpul berderajat 2 yang terhubung ke dua sisi paralel tanpa sadar (membuat multigraf jika tidak diinginkan).</p>
  </details>

  <details>
  <summary><h3>C. Pernyataan resmi Teorema Kuratowski (1930) dan artinya</h3></summary>

  <p><strong>Catatan:</strong> Menguasai teorema karakterisasi utama keterplanaran beserta cara memakainya sebagai uji perlu-sekaligus-cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai teorema karakterisasi utama keterplanaran beserta cara memakainya sebagai uji perlu-sekaligus-cukup.</p>
  <h4>Poin bahasan</h4><p>Teorema Kuratowski: suatu graf hingga $G$ bersifat planar jika dan hanya jika $G$ tidak memuat subgraf yang merupakan subdivisi dari $K_5$ atau $K_{3,3}$.; Simpul bercabang (branch vertices) pada subdivisi $K_5$ adalah 5 simpul berderajat $\ge 4$ yang saling terhubung oleh 10 lintasan yang secara internal saling lepas (internally vertex-disjoint).; Simpul bercabang pada subdivisi $K_{3,3}$ adalah $3+3$ simpul berderajat $\ge 3$ yang saling terhubung silang oleh 9 lintasan internal saling lepas.; Keunggulan besar: untuk membuktikan graf tak planar, cukup pamerkan SATU subdivisi $K_5$ atau $K_{3,3}$ (sertifikat ringkas!). (Rujukan: Rosen (2019), Bab 10.7 (Theorem 2: Kuratowski's Theorem); Diestel (2017), Bab 4.4 (Theorem 4.4.6).)</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Kuratowski: suatu graf hingga $G$ bersifat planar jika dan hanya jika $G$ tidak memuat subgraf yang merupakan subdivisi dari $K_5$ atau $K_{3,3}$. Notasi baku mengikuti Rosen (2019), Bab 10.7 (Theorem 2: Kuratowski's Theorem); Diestel (2017), Bab 4.4 (Theorem 4.4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakterisasi Kuratowski: $G$ planar $\iff$ tidak ada $H \subseteq G$ dengan $H \cong TK_5$ atau $H \cong TK_{3,3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: arah 'hanya jika' mudah: jika $G$ memuat subdivisi $K_5$ atau $K_{3,3}$, maka $G$ tak planar karena sifat planar menurun ke subgraf dan subdivisi. Arah 'jika' (bukti konstruktif via graf terhubung-3) membuktikan tidak ada obstruksi ketiga. Latihan: berapakah derajat minimum yang wajib dimiliki setiap simpul bercabang pada subdivisi $K_5$? (jawab: minimal derajat 4).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap arah balik (via lemma Thomassen/Tutte) dirujuk ke Diestel Bab 4.4 dan West Bab 6.2.</p>
  <h4>Keterkaitan</h4><p>Sertifikat tak planar yang menjadi standar laporan di seluruh teori graf.</p>
  <h4>Kesalahan umum</h4><p>Membolehkan dua lintasan pada subdivisi berbagi simpul interior (bukan internally disjoint) sehingga menghasilkan bukti palsu.</p>
  </details>

  <details>
  <summary><h3>D. Strategi praktis menemukan subdivisi $K_{3,3}$ pada graf Petersen dan graf lain</h3></summary>

  <p><strong>Catatan:</strong> Melatih prosedur sistematis untuk mengekstrak sertifikat $TK_{3,3}$ (atau $TK_5$) dari graf berderajat 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih prosedur sistematis untuk mengekstrak sertifikat $TK_{3,3}$ (atau $TK_5$) dari graf berderajat 3.</p>
  <h4>Poin bahasan</h4><p>Jika graf berderajat maksimum $\Delta(G) \le 3$ (seperti graf Petersen), ia TIDAK MUNGKIN memuat $TK_5$ karena $TK_5$ butuh 5 simpul berderajat $\ge 4$. Jadi satu-satunya target adalah $TK_{3,3}$.; Hapus sisi atau simpul yang tidak esensial untuk menyederhanakan graf hingga tersisa 6 simpul bercabang (3+3) yang masing-masing terhubung silang melalui lintasan saling lepas.; Pada graf Petersen ($v=10, e=15$): hapus 1 simpul dan 3 sisinya $\to$ tersisa 9 simpul, 12 sisi; 3 simpul menjadi derajat 2 sehingga dapat dihaluskan, menyisakan tepat $K_{3,3}$ ($v=6, e=9$)!. (Rujukan: West (2001), Bab 6.2; Rosen (2019), Bab 10.7 (Example 4: Petersen graph).)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika graf berderajat maksimum $\Delta(G) \le 3$ (seperti graf Petersen), ia TIDAK MUNGKIN memuat $TK_5$ karena $TK_5$ butuh 5 simpul berderajat $\ge 4$. Jadi satu-satunya target adalah $TK_{3,3}$. Notasi baku mengikuti West (2001), Bab 6.2; Rosen (2019), Bab 10.7 (Example 4: Petersen graph).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek derajat cepat: jika $\Delta(G) \le 3$, cari $TK_{3,3}$ (abaikan $TK_5$). Bila $\ge 5$ simpul berderajat $\ge 4$, periksa $TK_5$ maupun $TK_{3,3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf Petersen dengan siklus luar $1-2-3-4-5-1$, bintang dalam $1'-3'-5'-2'-4'-1'$, dan sisi jari-jari $i-i'$, hapus simpul $5'$ beserta ketiga sisinya sehingga tersisa $v=9$ dan $e=12$. Ketiga tetangga $5'$ yaitu $5, 3', 2'$ turun menjadi berderajat 2; penghalusan ketiganya mengganti jalur $1-5-4$, $3-3'-1'$, dan $4'-2'-2$ dengan sisi langsung sehingga menghasilkan graf bipartit lengkap $K_{3,3}$ ($v=6, e=9$) dengan partisi $\{1, 3, 4'\}$ dan $\{1', 2, 4\}$. Latihan: apakah graf Petersen dapat memuat subdivisi $K_5$? (jawab: tidak, karena seluruh simpul graf Petersen hanya berderajat 3, kurang dari 4).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Petersen via minor $K_5$ berbeda dan dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memberikan keterampilan diagnostik wajib untuk soal ujian Kuratowski.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah 9 lintasan penghubung $TK_{3,3}$ benar-benar saling lepas di titik interiornya.</p>
  </details>

  <details>
  <summary><h3>E. Skema ide bukti arah cukup Teorema Kuratowski (via graf terhubung-3)</h3></summary>

  <p><strong>Catatan:</strong> Memahami alur logika utama pembuktian Kuratowski (Thomassen 1981) agar teorema tidak terasa sebagai kotak hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur logika utama pembuktian Kuratowski (Thomassen 1981) agar teorema tidak terasa sebagai kotak hitam.</p>
  <h4>Poin bahasan</h4><p>Strategi induksi pada $v$ atau $e$: ambil graf non-planar minimal $G$ (setiap subgraf sejati planar).; Tunjukkan $G$ harus terhubung-3 (bila tidak, ada pemisah $\le 2$ simpul yang menguraikan $G$ menjadi bagian lebih kecil yang planar dan dapat direkatkan kembali).; Kontraksikan satu sisi $e = xy$ menjadi $z$: graf $G/e$ lebih kecil sehingga planar; gambar $G/e$ di bidang.; Hapus simpul $z$ meninggalkan siklus $C$ yang melingkupinya; letak tetangga $x$ dan $y$ pada $C$ memaksa terbentuknya salah satu dari dua pola silang: $TK_5$ atau $TK_{3,3}$. (Rujukan: Diestel (2017), Bab 4.4 (Proof of Kuratowski's Theorem — Thomassen); West (2001), Bab 6.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi induksi pada $v$ atau $e$: ambil graf non-planar minimal $G$ (setiap subgraf sejati planar). Notasi baku mengikuti Diestel (2017), Bab 4.4 (Proof of Kuratowski's Theorem — Thomassen); West (2001), Bab 6.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan 3 pilar bukti: (1) reduksi ke non-planar minimal; (2) keterhubungan-3; (3) analisis siklus penutup $C$ pada $G/e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila $x$ dan $y$ masing-masing punya 3 tetangga berbeda berselang-seling di $C$, langsung muncul $TK_{3,3}$! Latihan: berapa banyak tetangga $x$ dan $y$ bersama pada siklus $C$ yang menghasilkan konfigurasi $TK_5$? (jawab: 3 tetangga bersama — membentuk 5 simpul bercabang $x, y$, dan 3 tetangga tersebut).</p>
  <h4>Batas Cakupan</h4><p>Detail analisis seluruh subkasus Thomassen dirujuk ke sumber primer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami ke kontraksi tepi dan Teorema Wagner (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap membuktikan satu kasus silang di siklus $C$ sudah cukup tanpa memeriksa semua kasus posisi tetangga $x$ dan $y$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kontraksi Tepi, Minor Graf, dan Teorema Wagner</h2></summary>

<p><strong>Catatan:</strong> Jika Kuratowski menggunakan subdivisi, Wagner (1937) menggunakan operasi yang lebih lentur: kontraksi tepi. Bab ini memperkenalkan graf minor, membuktikan ekuivalensi Wagner–Kuratowski, serta memperlihatkan mengapa graf Petersen memuat minor K5 meski tidak memuat subdivisi K5.</p>

  <details>
  <summary><h3>A. Definisi kontraksi tepi dan graf minor ($H \preceq G$)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kontraksi sisi (edge contraction) dan relasi minor graf secara formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan kontraksi sisi (edge contraction) dan relasi minor graf secara formal.</p>
  <h4>Poin bahasan</h4><p>Kontraksi sisi $e = uv$ (dilambangkan $G / e$) menghapus sisi $e$, melebur $u$ dan $v$ menjadi satu simpul baru $w$, dan menghubungkan $w$ ke seluruh tetangga lama $u$ maupun $v$ (pada graf sederhana, loop dan sisi paralel dibuang).; Graf $H$ disebut minor dari $G$ (ditulis $H \preceq G$) bila $H$ dapat diperoleh dari $G$ melalui rangkaian hingga tiga operasi: hapus simpul, hapus sisi, dan kontraksi sisi.; Setiap subdivisi otomatis merupakan minor (cukup kontraksikan sisi-sisi dari simpul derajat 2), tetapi TIDAK sebaliknya!. (Rujukan: Diestel (2017), Bab 1.7 & 4.4 (Minors); Bondy & Murty (2008), Bab 10.5.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kontraksi sisi $e = uv$ (dilambangkan $G / e$) menghapus sisi $e$, melebur $u$ dan $v$ menjadi satu simpul baru $w$, dan menghubungkan $w$ ke seluruh tetangga lama $u$ maupun $v$ (pada graf sederhana, loop dan sisi paralel dibuang). Notasi baku mengikuti Diestel (2017), Bab 1.7 & 4.4 (Minors); Bondy & Murty (2008), Bab 10.5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi minor: $H \preceq G \iff H$ diperoleh lewat $\{G-v, G-e, G/e\}^*$. Sifat planar tertutup di bawah minor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengontraksikan seluruh 5 sisi jari-jari penghubung luar-dalam pada graf Petersen ($v=10, e=15$) langsung menghasilkan $K_5$ ($v=5, e=10$). Latihan: jika satu sisi pada siklus $C_6$ dikontraksikan, graf apa yang dihasilkan? (jawab: $C_5$).</p>
  <h4>Batas Cakupan</h4><p>Teori Minor Graf Robertson–Seymour umum (ribuan graf terlarang pada permukaan bergenus tinggi) hanya disebut sebagai wawasan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Kuratowski (Bab 15) dengan perspektif yang lebih ringkas.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan relasi 'subdivisi' (hanya hapus + smoothing derajat 2) dengan 'minor' (boleh kontraksi simpul berderajat tinggi!).</p>
  </details>

  <details>
  <summary><h3>B. Pelestarian keterplanaran di bawah kontraksi sisi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika $G$ planar, maka setiap hasil kontraksi $G / e$ tetap planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika $G$ planar, maka setiap hasil kontraksi $G / e$ tetap planar.</p>
  <h4>Poin bahasan</h4><p>Dalam embedding bidang $G$, sisi $e = uv$ adalah kurva sederhana yang tidak memotong sisi lain.; Dengan mengerutkan kurva $e$ sepanjang dirinya sendiri hingga $u$ menyatu dengan $v$ dalam lingkungan kecil di sekitar $e$, seluruh sisi yang tadinya menyentuh $u$ dan $v$ ikut terseret tanpa pernah menyilang sisi lain.; Jika ada loop atau sisi paralel yang terbentuk, menghapusnya jelas menjaga keterplanaran.; Kesimpulan: kelas graf planar adalah kelas tertutup-minor (minor-closed family). (Rujukan: Diestel (2017), Bab 4.2 & 4.4; West (2001), Bab 6.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam embedding bidang $G$, sisi $e = uv$ adalah kurva sederhana yang tidak memotong sisi lain. Notasi baku mengikuti Diestel (2017), Bab 4.2 & 4.4; West (2001), Bab 6.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontrapositif praktis: $K_5 \preceq G$ atau $K_{3,3} \preceq G \implies G$ tak planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_4 / e$ menjadi segitiga $K_3$ yang planar; $Q_3 / e$ ($v=7, e=11$) juga tetap planar. Latihan: apakah $G$ yang memiliki minor tak planar mungkin bersifat planar? (jawab: tidak mungkin; karena jika $G$ planar maka seluruh minornya wajib planar — kontrapositif).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan kompleksitas topologis pada permukaan tak berorientasi.</p>
  <h4>Keterkaitan</h4><p>Memastikan arah mudah Teorema Wagner sah tanpa cacat.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa mengontraksikan sisi pada graf tak planar pasti tetap tak planar (salah! mengontraksikan satu sisi $K_{3,3}$ menghasilkan $K_{2,3}$+sisi yang planar!).</p>
  </details>

  <details>
  <summary><h3>C. Pernyataan resmi Teorema Wagner (1937)</h3></summary>

  <p><strong>Catatan:</strong> Menguasai karakterisasi graf planar berdasarkan dua minor terlarang $K_5$ dan $K_{3,3}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai karakterisasi graf planar berdasarkan dua minor terlarang $K_5$ dan $K_{3,3}$.</p>
  <h4>Poin bahasan</h4><p>Teorema Wagner: suatu graf hingga $G$ bersifat planar jika dan hanya jika $G$ tidak memuat $K_5$ maupun $K_{3,3}$ sebagai minor.; Bila dibanding Kuratowski, syarat 'tidak memuat minor $K_5$' dan 'tidak memuat minor $K_{3,3}$' sering jauh lebih cepat diuji secara visual pada graf besar.; Kuratowski dan Wagner adalah dua pernyataan yang secara logika ekuivalen untuk seluruh graf hingga. (Rujukan: Diestel (2017), Bab 4.4 (Theorem 4.4.6); Bondy & Murty (2008), Bab 10.5 (Wagner's Theorem).)</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Wagner: suatu graf hingga $G$ bersifat planar jika dan hanya jika $G$ tidak memuat $K_5$ maupun $K_{3,3}$ sebagai minor. Notasi baku mengikuti Diestel (2017), Bab 4.4 (Theorem 4.4.6); Bondy & Murty (2008), Bab 10.5 (Wagner's Theorem).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakterisasi Wagner: $G$ planar $\iff K_5 \not\preceq G$ dan $K_{3,3} \not\preceq G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf Petersen, cukup kontraksikan 5 sisi jari-jari untuk langsung melihat minor $K_5$ dalam satu langkah — jauh lebih cepat dibanding mencari $TK_{3,3}$. Latihan: graf Petersen memuat minor $K_5$; apakah ia juga memuat minor $K_{3,3}$? (jawab: ya! karena Petersen memuat subdivisi $K_{3,3}$, dan setiap subdivisi otomatis adalah minor).</p>
  <h4>Batas Cakupan</h4><p>Teorema Wagner juga memiliki versi struktur dekomposisi untuk graf bebas-$K_5$ minor (ranah lanjut).</p>
  <h4>Keterkaitan</h4><p>Dua minor terlarang $\{K_5, K_{3,3}\}$ disebut himpunan obstruksi minor bagi planaritas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa bila suatu graf memuat minor $K_5$, ia pasti juga memuat subdivisi $K_5$ (tandingan: graf Petersen!).</p>
  </details>

  <details>
  <summary><h3>D. Mengapa memuat minor $K_5$ belum tentu memuat subdivisi $K_5$</h3></summary>

  <p><strong>Catatan:</strong> Memahami secara tepat perbedaan halus antara $K_5 \preceq G$ dan $TK_5 \subseteq G$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami secara tepat perbedaan halus antara $K_5 \preceq G$ dan $TK_5 \subseteq G$.</p>
  <h4>Poin bahasan</h4><p>Pada subdivisi $TK_5$, setiap simpul bercabang harus memiliki derajat minimal 4.; Sebaliknya, saat mengontraksikan satu sisi $e = uv$ antara dua simpul berderajat 3, simpul hasil peleburannya berderajat $3 + 3 - 2 = 4$!; Oleh sebab itu, dua simpul derajat 3 yang bertetangga dapat menyatu membentuk satu simpul bercabang derajat 4 pada minor $K_5$.; Itulah mekanisme pasti yang terjadi pada graf Petersen: 5 pasang simpul derajat 3 dikontraksikan menjadi 5 simpul derajat 4 pembentuk $K_5$. (Rujukan: Diestel (2017), Bab 1.7 & 4.4; West (2001), Bab 6.2 (Proposition 6.2.15).)</p>
  <h4>Definisi &amp; notasi</h4><p>Pada subdivisi $TK_5$, setiap simpul bercabang harus memiliki derajat minimal 4. Notasi baku mengikuti Diestel (2017), Bab 1.7 & 4.4; West (2001), Bab 6.2 (Proposition 6.2.15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus derajat hasil kontraksi (tanpa tetangga bersama): $\deg(w_{uv}) = \deg(u) + \deg(v) - 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bukti umum: jika $G$ memuat minor $K_5$ namun $\Delta(G) \le 3$, maka $G$ WAJIB memuat subdivisi $K_{3,3}$ (bukan $TK_5$). Latihan: berapakah derajat simpul hasil kontraksi satu sisi antara simpul derajat 3 dan simpul derajat 4 tanpa tetangga bersama? (jawab: $3 + 4 - 2 = 5$).</p>
  <h4>Batas Cakupan</h4><p>Fakta ini hanya istimewa untuk derajat $\ge 4$; untuk graf berderajat maksimum 3, minor $H \iff$ subdivisi $TH$!</p>
  <h4>Keterkaitan</h4><p>Menghilangkan kebingungan klasik paling sering antara Kuratowski dan Wagner.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan secara ceroboh bahwa 'Kuratowski dan Wagner berarti minor $K_5$ sama dengan subdivisi $K_5$'.</p>
  </details>

  <details>
  <summary><h3>E. Ekuivalensi langsung Kuratowski $\iff$ Wagner</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti bahwa himpunan graf tanpa $\{TK_5, TK_{3,3}\}$ sama persis dengan graf tanpa minor $\{K_5, K_{3,3}\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti bahwa himpunan graf tanpa $\{TK_5, TK_{3,3}\}$ sama persis dengan graf tanpa minor $\{K_5, K_{3,3}\}$.</p>
  <h4>Poin bahasan</h4><p>Arah 1 (Kuratowski $\implies$ Wagner): jika $G$ tak memuat minor $K_5$ atau $K_{3,3}$, ia otomatis tak memuat subdivisi $TK_5$ atau $TK_{3,3}$, jadi planar.; Arah 2 (Wagner $\implies$ Kuratowski): cukup buktikan bahwa jika $G$ memuat minor $K_5$, maka $G$ pasti memuat $TK_5$ ATAU $TK_{3,3}$.; Inti bukti: pecah balik tiap simpul hasil kontraksi pada model cabang (branch set) $K_5$. Jika satu branch set membentuk pohon dengan derajat maksimum $\ge 3$, ia langsung menghasilkan struktur $TK_{3,3}$. (Rujukan: West (2001), Bab 6.2 (Theorem 6.2.17); Diestel (2017), Bab 4.4.)</p>
  <h4>Definisi &amp; notasi</h4><p>Arah 1 (Kuratowski $\implies$ Wagner): jika $G$ tak memuat minor $K_5$ atau $K_{3,3}$, ia otomatis tak memuat subdivisi $TK_5$ atau $TK_{3,3}$, jadi planar. Notasi baku mengikuti West (2001), Bab 6.2 (Theorem 6.2.17); Diestel (2017), Bab 4.4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci ekuivalensi: $K_{3,3} \preceq G \iff TK_{3,3} \subseteq G$; sedangkan $K_5 \preceq G \implies (TK_5 \subseteq G \lor TK_{3,3} \subseteq G)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memekarkan kembali 5 simpul $K_5$ pada graf Petersen ke 5 sisi jari-jari mengungkap $TK_{3,3}$ bila satu sisi dihapus. Latihan: bila $G$ hanya memuat $TK_{3,3}$, apakah perlu ada minor $K_5$? (jawab: tidak; $K_{3,3}$ sendiri tidak memuat minor $K_5$ karena $v=6, e=9$ — mengontraksi 1 sisi menyisakan $v=5, e=8 \lt 10$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian detail dekomposisi pohon branch set merujuk ke Diestel Bab 4.4.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi antara dua pilar teori graf planar.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan $K_5 \preceq G \implies TK_5 \subseteq G$ secara terpisah (pasti gagal!).</p>
  </details>

  <details>
  <summary><h3>F. Sekilas tentang Teorema Robertson–Seymour untuk permukaan umum</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan Teorema Wagner sebagai kasus paling sederhana ($g=0$) dalam teorema minor graf modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan Teorema Wagner sebagai kasus paling sederhana ($g=0$) dalam teorema minor graf modern.</p>
  <h4>Poin bahasan</h4><p>Kelas graf yang dapat digambar pada permukaan mana pun (torus, genus $g$, atau graf planar luar Bab 17) bersifat tertutup-minor.; Teorema Robertson–Seymour (1983–2004) membuktikan bahwa SETIAP kelas graf tertutup-minor selalu memiliki daftar obstruksi minor yang BERHINGGA.; Untuk bola/bidang ($g=0$): tepat 2 obstruksi ($K_5, K_{3,3}$).; Untuk graf planar luar (Bab 17): tepat 2 obstruksi ($K_4, K_{2,3}$).; Untuk bidang proyektif ($\mathbb{R}P^2$): tepat 35 obstruksi; untuk torus: lebih dari 17.000 obstruksi!. (Rujukan: Diestel (2017), Bab 12 (Ringkasan konteks); Bondy & Murty (2008), Bab 10.5.)</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas graf yang dapat digambar pada permukaan mana pun (torus, genus $g$, atau graf planar luar Bab 17) bersifat tertutup-minor. Notasi baku mengikuti Diestel (2017), Bab 12 (Ringkasan konteks); Bondy & Murty (2008), Bab 10.5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola obstruksi minor: outerplanar $\to \{K_4, K_{2,3}\}$; planar $\to \{K_5, K_{3,3}\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan $g=0$ (2 minor terlarang) vs planar luar (2 minor terlarang) menunjukkan betapa istimewanya kesederhanaan bidang $\mathbb{R}^2$. Latihan: mengapa mengetahui ada daftar obstruksi hingga tidak serta-merta mudah pada torus? (jawab: karena jumlah obstruksi minor pada torus mencapai ribuan, berbeda dengan hanya 2 pada bidang).</p>
  <h4>Batas Cakupan</h4><p>Hanya wawasan penutup; tidak mempelajari teori Robertson–Seymour secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16 ke graf planar luar (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya ada 2 obstruksi minor pada setiap permukaan topologi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Graf Planar Luar (Outerplanar) dan Kriteria K4 / K2,3</h2></summary>

<p><strong>Catatan:</strong> Kelas khusus graf planar yang seluruh simpulnya dapat diletakkan di tepi muka luar memiliki sifat lebih ketat dan sangat berguna dalam tata letak sirkuit, poligon ter-triangulasi, serta pemrograman dinamis.</p>

  <details>
  <summary><h3>A. Definisi graf planar luar (outerplanar) dan contoh dasarnya</h3></summary>

  <p><strong>Catatan:</strong> Membedakan graf planar biasa dari graf planar luar (semua simpul terletak pada batas muka luar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan graf planar biasa dari graf planar luar (semua simpul terletak pada batas muka luar).</p>
  <h4>Poin bahasan</h4><p>Graf $G$ disebut planar luar (outerplanar) bila memiliki gambar bidang di mana SELURUH simpulnya berada pada batas satu muka yang sama (muka luar).; Setiap pohon, setiap siklus $C_n$, serta setiap poligon dengan diagonal-diagonal tak bersilangan adalah graf planar luar.; Sebaliknya, $K_4$ ($v=4, e=6$) adalah planar tetapi BUKAN planar luar karena selalu ada 1 simpul terkurung di dalam segitiga tiga simpul lainnya. (Rujukan: West (2001), Bab 6.1 (Outerplanar graphs); Bondy & Murty (2008), Bab 10.3.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf $G$ disebut planar luar (outerplanar) bila memiliki gambar bidang di mana SELURUH simpulnya berada pada batas satu muka yang sama (muka luar). Notasi baku mengikuti West (2001), Bab 6.1 (Outerplanar graphs); Bondy & Murty (2008), Bab 10.3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi: $G$ outerplanar $\iff \exists$ embedding bidang $D$ sehingga $\forall v \in V(G), v \in \partial f_{\text{luar}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf $K_4 - e$ (diamond, $v=4, e=5$) adalah planar luar: gambar segiempat dengan 1 diagonal di dalam, seluruh 4 simpul menyentuh muka luar. Latihan: apakah graf roda $W_4$ ($v=5, e=8$) termasuk graf planar luar? (jawab: tidak, karena simpul pusat wajib terkurung di dalam siklus $C_4$ — bahkan memuat $K_4$ sebagai minor).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf $k$-outerplanar (lapisan konsentris umum).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran penting pemilihan muka luar yang selaras dengan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua graf planar dengan sedikit simpul otomatis outerplanar (tandingan: $K_4$).</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi obstruksi: bebas minor/subdivisi $K_4$ dan $K_{2,3}$</h3></summary>

  <p><strong>Catatan:</strong> Menguasai teorema karakterisasi outerplanar yang sejajar langsung dengan Kuratowski dan Wagner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai teorema karakterisasi outerplanar yang sejajar langsung dengan Kuratowski dan Wagner.</p>
  <h4>Poin bahasan</h4><p>Trik cerdas (apex vertex): tambahkan 1 simpul baru $x$ di muka luar dan hubungkan ke seluruh simpul $G$ membentuk $G + K_1$.; $G$ adalah outerplanar $\iff G + K_1$ adalah planar!; Menyisipkan $x$ ke $K_4$ menghasilkan $K_5$; menyisipkan $x$ ke $K_{2,3}$ menghasilkan $K_{3,3}$ (sebagai minor).; Oleh sebab itu, $G$ outerplanar $\iff G$ tidak memuat subdivisi (atau minor) dari $K_4$ maupun $K_{2,3}$. (Rujukan: Diestel (2017), Bab 4.4 (Exercise / Outerplanar); West (2001), Bab 6.1 (Prop. 6.1.34).)</p>
  <h4>Definisi &amp; notasi</h4><p>Trik cerdas (apex vertex): tambahkan 1 simpul baru $x$ di muka luar dan hubungkan ke seluruh simpul $G$ membentuk $G + K_1$. Notasi baku mengikuti Diestel (2017), Bab 4.4 (Exercise / Outerplanar); West (2001), Bab 6.1 (Prop. 6.1.34).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi apex: $G$ outerplanar $\iff G + K_1$ planar $\iff \{K_4, K_{2,3}\} \not\preceq G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$, graf sambungan $K_4 + K_1 = K_5$ bersifat tak planar sehingga $K_4$ bukan outerplanar. Pada $K_{2,3}$ dengan partisi $\{a_1, a_2\}$ dan $\{b_1, b_2, b_3\}$, penambahan simpul universal $x$ membentuk $K_{2,3} + K_1$ ($v=6, e=11$) yang memuat $K_{3,3}$ lengkap sebagai subgraf dengan partisi $\{a_1, a_2, x\}$ dan $\{b_1, b_2, b_3\}$ (seluruh 9 sisi penghubung tersedia), sehingga $K_{2,3}$ bukan outerplanar. Latihan: buktikan bahwa $K_4$ dan $K_{2,3}$ bukan outerplanar dengan uji $G + K_1$! (jawab: $K_4+K_1 = K_5$ tak planar dan $K_{2,3}+K_1$ memuat subgraf $K_{3,3}$ sehingga tak planar).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas karakterisasi $k$-outerplanar via minor terlarang.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Teorema Kuratowski dan Wagner dari Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mencari minor $K_5$ dan $K_{3,3}$ pada $G$ saat yang diuji sebenarnya adalah sifat outerplanar.</p>
  </details>

  <details>
  <summary><h3>C. Batas sisi graf planar luar ($e \le 2v - 3$) dan derajat minimum ($\delta \le 2$)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan batas sisi ketat dan derajat minimum bagi seluruh graf planar luar sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan batas sisi ketat dan derajat minimum bagi seluruh graf planar luar sederhana.</p>
  <h4>Poin bahasan</h4><p>Gunakan trik apex $H = G + K_1$: jika $G$ outerplanar ($v \ge 2$), maka $H$ planar sederhana dengan $v(H) = v + 1$ dan $e(H) = e + v$.; Terapkan batas sisi planar $e(H) \le 3v(H) - 6$: $e + v \le 3(v + 1) - 6 = 3v - 3$.; Kurangkan $v$: $e \le 2v - 3$ (untuk $v \ge 2$).; Akibat derajat minimum: $2e \le 4v - 6 \implies \bar{d} \le 4 - \frac{6}{v} \lt 4$. Lebih kuat lagi, setiap outerplanar sederhana selalu punya simpul berderajat $\delta(G) \le 2$!. (Rujukan: Bondy & Murty (2008), Bab 10.3; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan trik apex $H = G + K_1$: jika $G$ outerplanar ($v \ge 2$), maka $H$ planar sederhana dengan $v(H) = v + 1$ dan $e(H) = e + v$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.3; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas outerplanar ($v \ge 2$): $e \le 2v - 3$, dan $\delta(G) \le 2$ (bukti kuat dari dekomposisi telinga poligon ter-triangulasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $v=5 \implies e \le 2(5)-3 = 7$ sisi (dicapai oleh poligon segilima dengan 2 diagonal tak bersilangan). Latihan: berapa batas maksimum sisi graf outerplanar sederhana dengan 12 simpul? (jawab: $e \le 2(12) - 3 = 21$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Pada $v=1$, $e=0$ (dikecualikan dari $2v-3=-1$).</p>
  <h4>Keterkaitan</h4><p>Batas $2v-3$ membuat graf outerplanar selalu memiliki paling banyak $f = v - 1$ muka (termasuk muka luar).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan $e \le 2v-4$ (batas graf bipartit planar) pada outerplanar — salah, outerplanar bisa punya segitiga dan mencapai $2v-3$.</p>
  </details>

  <details>
  <summary><h3>D. Graf outerplanar maksimal dan triangulasi poligon (bilangan Catalan)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan graf outerplanar maksimal berlabel dengan triangulasi poligon cembung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan graf outerplanar maksimal berlabel dengan triangulasi poligon cembung.</p>
  <h4>Poin bahasan</h4><p>Graf outerplanar maksimal (terhubung-2, $v \ge 3$) memiliki tepat $e = 2v - 3$ sisi: siklus Hamilton luar ($v$ sisi) plus $v - 3$ diagonal interior tak bersilangan.; Diagonal tersebut membagi interior $v$-gon menjadi tepat $v - 2$ segitiga.; Dual lemah (tanpa muka luar) dari setiap outerplanar maksimal selalu berupa pohon (bahkan pohon biner jika tiap muka berderajat $\le 3$).; Banyak cara berbeda men-triangulasi $n$-gon berlabel dihitung oleh bilangan Catalan $C_{n-2}$. (Rujukan: West (2001), Bab 6.1; Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Graf outerplanar maksimal (terhubung-2, $v \ge 3$) memiliki tepat $e = 2v - 3$ sisi: siklus Hamilton luar ($v$ sisi) plus $v - 3$ diagonal interior tak bersilangan. Notasi baku mengikuti West (2001), Bab 6.1; Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter outerplanar maksimal ($v \ge 3$): $e = 2v - 3$, diagonal $= v - 3$, muka terbatas $= v - 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $n=5$ (segilima), ada $5-3=2$ diagonal dan $5-2=3$ segitiga, dengan $C_3 = 5$ cara triangulasi berbeda. Latihan: berapa banyak diagonal dan segitiga pada triangulasi segidelapan ($v=8$)? (jawab: $8-3 = 5$ diagonal, $8-2 = 6$ segitiga, dan total $e = 8 + 5 = 13 = 2(8)-3$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh barisan Catalan berada di Rumpun 02/03 (Kombinatorika Enumeratif).</p>
  <h4>Keterkaitan</h4><p>Struktur pohon dual lemah menjadikan banyak masalah sulit (seperti treewidth $\le 2$) mudah diselesaikan.</p>
  <h4>Kesalahan umum</h4><p>Mengikutsertakan muka luar dalam 'dual lemah' sehingga hasilnya bukan pohon.</p>
  </details>

  <details>
  <summary><h3>E. Sifat degenerasi-2 dan aplikasi pengenalan cepat</h3></summary>

  <p><strong>Catatan:</strong> Memakai fakta $\delta(G) \le 2$ untuk mengenali graf outerplanar maksimal secara rekursif dalam waktu linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai fakta $\delta(G) \le 2$ untuk mengenali graf outerplanar maksimal secara rekursif dalam waktu linear.</p>
  <h4>Poin bahasan</h4><p>Karena setiap outerplanar punya simpul berderajat $\le 2$, pada graf outerplanar maksimal ($v \ge 4$) selalu ada minimal 2 simpul derajat 2 ('telinga' segitiga) yang tak bertetangga.; Menghapus satu simpul derajat 2 pada outerplanar maksimal menghasilkan outerplanar maksimal lebih kecil ($v-1$ simpul).; Pengujian apakah graf planar adalah outerplanar juga dapat dijalankan dalam waktu linear $O(v)$ dengan menguji planaritas $G + K_1$!. (Rujukan: Bondy & Murty (2008), Bab 10.3; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap outerplanar punya simpul berderajat $\le 2$, pada graf outerplanar maksimal ($v \ge 4$) selalu ada minimal 2 simpul derajat 2 ('telinga' segitiga) yang tak bertetangga. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.3; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rekursif: graf outerplanar maksimal selalu memiliki $\ge 2$ simpul derajat 2 yang terhubung ke dua tetangga yang sudah bertetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segilima dengan 2 diagonal ($v=5, e=7$), terdapat 2 simpul derajat 2; menghapus satu menyisakan $K_4 - e$ ($v=4, e=5$). Latihan: jika suatu graf outerplanar maksimal punya 6 simpul, berapa jumlah maksimum sisi yang mungkin dihapus agar tetap menyisakan pohon rentang? (jawab: $e = 2(6)-3 = 9$, pohon rentang butuh $5$ sisi, jadi $9 - 5 = 4$ sisi dihapus).</p>
  <h4>Batas Cakupan</h4><p>Implementasi algoritma pewarnaan 3-warna outerplanar menjadi bagian Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian subkelas khusus graf planar sebelum kembali ke geometri garis lurus.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap graf dengan $\delta(G) \le 2$ adalah outerplanar (tandingan: $K_{2,3}$ punya $\delta=2$ namun bukan outerplanar).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Penggambaran Garis Lurus (Teorema Fáry) dan Representasi Kombinatorik</h2></summary>

<p><strong>Catatan:</strong> Apakah graf planar sederhana selalu bisa digambar rapi memakai garis lurus saja tanpa lengkungan? Bab ini membahas Teorema Fáry (1948), keunikan embedding Whitney, serta struktur data half-edge/DCEL yang menyimpan gambar bidang di komputer.</p>

  <details>
  <summary><h3>A. Pernyataan Teorema Fáry (1948) dan signifikansinya</h3></summary>

  <p><strong>Catatan:</strong> Memahami bahwa setiap graf planar sederhana dapat digambar tanpa persilangan menggunakan segmen garis lurus saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa setiap graf planar sederhana dapat digambar tanpa persilangan menggunakan segmen garis lurus saja.</p>
  <h4>Poin bahasan</h4><p>Teorema Fáry (juga dibuktikan oleh Wagner 1936 dan Stein 1951): setiap graf planar sederhana memiliki embedding bidang di mana setiap sisi adalah SATU segmen garis lurus.; Sifat ini gagal bila terdapat sisi paralel (dua garis lurus berbeda tidak bisa menghubungkan dua titik yang sama tanpa berimpit) atau loop.; Implikasi praktis: perangkat lunak visualisasi graf dan tata letak VLSI tidak perlu memakai busur lengkung rumit untuk graf sederhana. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Fáry's Theorem); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Fáry (juga dibuktikan oleh Wagner 1936 dan Stein 1951): setiap graf planar sederhana memiliki embedding bidang di mana setiap sisi adalah SATU segmen garis lurus. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Fáry's Theorem); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pernyataan: $G$ planar sederhana $\implies \exists$ pemetaan injektif $p: V \to \mathbb{R}^2$ sehingga segmen $\overline{p(u)p(v)}$ saling lepas secara internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_4$ dapat digambar sebagai segitiga luar dengan satu titik di pusat dihubungkan oleh 3 segmen garis lurus. $K_5 - e$ juga dapat digambar dengan garis lurus murni. Latihan: dapatkah graf dengan 1 sisi paralel (multigraf) digambar dengan segmen garis lurus tunggal tanpa tumpang tindih? (jawab: tidak, karena dua titik hanya menentukan satu segmen garis lurus).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas embedding garis lurus di grid integer ukuran $(v-2)\times(v-2)$ (Teorema Schnyder) secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjawab langsung pertanyaan dari Bab 2C mengenai kurva poligonal vs segmen lurus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa setiap penggambaran garis lurus graf planar akan memiliki panjang sisi yang seragam (tandingan: rasio panjang sisi dapat eksponensial bila tidak diatur).</p>
  </details>

  <details>
  <summary><h3>B. Skema bukti induksi Teorema Fáry pada triangulasi</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri langkah inti bukti Fáry menggunakan augmentasi triangulasi dan penghapusan simpul berderajat $\le 5$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri langkah inti bukti Fáry menggunakan augmentasi triangulasi dan penghapusan simpul berderajat $\le 5$.</p>
  <h4>Poin bahasan</h4><p>Pertama, perluas $G$ menjadi triangulasi planar $T$ tanpa menambah simpul (Bab 11B). Jika $T$ bisa digambar garis lurus, hapus kembali sisi tambahan untuk mendapatkan $G$.; Induksi pada $v$: untuk $v=3$ ($K_3$), gambar segitiga biasa.; Untuk $v \ge 4$, menurut Bab 9A ada simpul $x$ berderajat $k \in \{3, 4, 5\}$.; Hapus $x$: lubang di sekitar $x$ berupa poligon $k$-sisi. Retriangulasi lubang, terapkan hipotesis induksi agar mendapat gambar garis lurus $T'$, lalu cari titik di dalam kernel visibilitas poligon $k$-sisi (terjamin ada untuk $k\le 5$ dengan sedikit pergeseran) untuk menempatkan $x$. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Proof of Fáry's Theorem); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Pertama, perluas $G$ menjadi triangulasi planar $T$ tanpa menambah simpul (Bab 11B). Jika $T$ bisa digambar garis lurus, hapus kembali sisi tambahan untuk mendapatkan $G$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Proof of Fáry's Theorem); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap induksi: $G \subseteq T \xrightarrow{-x (\deg \le 5)} T' \xrightarrow{\text{induksi}} \text{gambar garis lurus } T' \xrightarrow{+x} T \xrightarrow{\text{hapus ekstra}} G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $k=3$, $x$ cukup diletakkan di titik berat (centroid) segitiga tetangganya; untuk $k=4$, di perpotongan diagonal segiempat cembung. Latihan: mengapa bukti Fáry tidak langsung menggunakan $G$ asli melainkan diperluas menjadi triangulasi dulu? (jawab: karena pada triangulasi, setiap simpul terhapus meninggalkan lubang poligon tertutup yang batasnya jelas berupa siklus sederhana).</p>
  <h4>Batas Cakupan</h4><p>Kasus $k=5$ yang sedikit non-cembung diselesaikan dengan memeriksa kernel visibilitas atau memilih titik di sisi dalam.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan tiga teorema bab sebelumnya: triangulasi (Bab 11B), $\delta \le 5$ (Bab 9A), dan Kurva Jordan (Bab 2A).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa titik berat (centroid) selalu berada di dalam poligon untuk $k=4$ atau $k=5$ (pada poligon cekung, centroid bisa jatuh di luar!).</p>
  </details>

  <details>
  <summary><h3>C. Teorema Keunikan Whitney untuk embedding graf terhubung-3</h3></summary>

  <p><strong>Catatan:</strong> Memahami kapan dua gambar bidang suatu graf planar wajib identik secara kombinatorik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan dua gambar bidang suatu graf planar wajib identik secara kombinatorik.</p>
  <h4>Poin bahasan</h4><p>Teorema Whitney (1933): setiap graf planar sederhana terhubung-3 memiliki embedding di permukaan bola $S^2$ yang UNIK hingga homeomorfisme (pembalikan orientasi cermin).; Implikasi praktis: urutan siklik tetangga tiap simpul dan daftar batas muka (kumpulan siklus muka) ditentukan secara tunggal oleh grafnya.; Untuk graf yang hanya terhubung-2, dua simpul pemisah (cut-pair) memungkinkan satu bagian graf 'dibalik' (flip) seperti engsel sehingga mengubah sistem rotasi. (Rujukan: Diestel (2017), Bab 4.3 (Theorem 4.3.2); Bondy & Murty (2008), Bab 10.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Whitney (1933): setiap graf planar sederhana terhubung-3 memiliki embedding di permukaan bola $S^2$ yang UNIK hingga homeomorfisme (pembalikan orientasi cermin). Notasi baku mengikuti Diestel (2017), Bab 4.3 (Theorem 4.3.2); Bondy & Murty (2008), Bab 10.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keunikan: $\kappa(G) \ge 3$ dan $G$ planar sederhana $\implies$ daftar muka $F(G)$ unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kubus $Q_3$ adalah terhubung-3, sehingga ke-6 muka segiempatnya selalu sama di semua gambar bidang. Latihan: jika satu persegi ($C_4$) dan satu segitiga ($C_3$) berbagi 1 sisi (graf house, $\kappa = 2$), dapatkah kita menukar posisi muka luar? (jawab: ya, dengan proyeksi stereografis, segitiga bisa jadi muka luar atau segiempat jadi muka luar; namun daftar siklus mukanya tetap sama: $C_3, C_4, C_5$).</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap Teorema Whitney menggunakan pemisahan siklus muka (peripheral cycles) merujuk ke Diestel.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar keunikan dual polihedron Platonik di Bab 12 dan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 'daftar muka unik' pada bola $S^2$ dengan 'muka luar tetap sama' pada bidang $\mathbb{R}^2$.</p>
  </details>

  <details>
  <summary><h3>D. Representasi Doubly Connected Edge List (DCEL / Half-Edge)</h3></summary>

  <p><strong>Catatan:</strong> Mengenal struktur data standar industri untuk menyimpan graf bidang secara efisien di memori komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal struktur data standar industri untuk menyimpan graf bidang secara efisien di memori komputer.</p>
  <h4>Poin bahasan</h4><p>Setiap sisi tak berarah $e = uv$ dipecah menjadi dua half-edge (dart) berarah berlawanan: $h$ ($u\to v$) dan $\operatorname{twin}(h)$ ($v\to u$).; Setiap half-edge menyimpan pointer: `origin`, `twin`, `next` (sisi berikutnya di sekeliling muka sama), `prev`, dan `incident_face`.; Menelusuri batas muka $f$ cukup mengikuti rantai `h = h.next` sampai kembali ke `h` awal — berjalan dalam waktu $O(\deg(f))$.; Total memori linear: $2e$ record half-edge, $v$ record simpul, dan $f$ record muka, semuanya $O(v)$!. (Rujukan: Bondy & Murty (2008), Bab 10.2 (Combinatorial maps / rotation systems); West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sisi tak berarah $e = uv$ dipecah menjadi dua half-edge (dart) berarah berlawanan: $h$ ($u\to v$) dan $\operatorname{twin}(h)$ ($v\to u$). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2 (Combinatorial maps / rotation systems); West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema record half-edge: `{origin, twin, next, prev, face}` dengan invarian `h.twin.twin == h` dan `h.next.prev == h`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk segitiga $K_3$ ($v=3, e=3, f=2$), DCEL menyimpan tepat $2\times 3 = 6$ half-edge: 3 mengelilingi muka dalam berlawanan arah jarum jam, dan 3 mengelilingi muka luar searah jarum jam. Latihan: berapa banyak objek half-edge yang tersimpan pada DCEL untuk oktahedron ($v=6, e=12, f=8$)? (jawab: $2e = 24$ half-edge).</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode CAD/GIS penuh di luar cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Struktur data langsung bagi algoritma planaritas dan pemrosesan peta (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa setiap sisi jembatan tetap memiliki 2 half-edge berbeda meskipun keduanya menunjuk ke `incident_face` yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Mengonversi koordinat Fáry menjadi tabel sisi & uji persilangan numerik</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi bahwa koordinat simpul hasil algoritma gambar garis lurus benar-benar bebas persilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa koordinat simpul hasil algoritma gambar garis lurus benar-benar bebas persilangan.</p>
  <h4>Poin bahasan</h4><p>Untuk menguji apakah dua segmen lurus $\overline{AB}$ dan $\overline{CD}$ berpotongan secara interior, gunakan uji orientasi (hasil kali silang 2D).; Orientasi $\operatorname{orient}(A,B,C) = (B_x-A_x)(C_y-A_y) - (B_y-A_y)(C_x-A_x)$ bernilai $>0$ (belok kiri), $\lt 0$ (belok kanan), atau $0$ (segaris).; Dua segmen berpotongan tegas jika dan hanya jika $\operatorname{orient}(A,B,C)\cdot\operatorname{orient}(A,B,D) \lt 0$ DAN $\operatorname{orient}(C,D,A)\cdot\operatorname{orient}(C,D,B) \lt 0$. (Rujukan: Bondy & Murty (2008), Bab 10.1; Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menguji apakah dua segmen lurus $\overline{AB}$ dan $\overline{CD}$ berpotongan secara interior, gunakan uji orientasi (hasil kali silang 2D). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.1; Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji persilangan 2D: hitung 4 determinan orientasi $2\times 2$ untuk tiap pasang sisi tanpa simpul bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segmen $(0,0)-(2,2)$ dan $(0,2)-(2,0)$: $\operatorname{orient}((0,0),(2,2),(0,2)) = 2(2)-2(0) = +4$; untuk $(2,0)$ bernilai $-4$; perkalian $-16 \lt 0$ (terjadi persilangan!). Latihan: apakah $(0,0)-(3,0)$ dan $(1,1)-(2,2)$ bersilangan? (jawab: $\operatorname{orient}((0,0),(3,0),(1,1)) = +3 > 0$ dan untuk $(2,2)$ bernilai $+6 > 0$; perkalian $+18 > 0$, jadi TIDAK bersilangan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus presisi floating-point tingkat lanjut (robust geometric predicates).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri gambar bidang dengan implementasi pemrograman graf (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus gradien $y = mx + b$ yang menyebabkan pembagian nol saat sisi berupa garis vertikal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Algoritma Pengujian Planaritas (DFS, Hopcroft-Tarjan, Penguraian Bikonet)</h2></summary>

<p><strong>Catatan:</strong> Untuk graf besar dengan ribuan simpul, memeriksa Kuratowski secara manual tidak praktis. Bab ini memaparkan alur algoritma pengujian planaritas klasik: pra-saring O(1), penguraian ke komponen bikonek, gagasan algoritma DMP (Demoucron-Malgrange-Pertuiset), hingga garis besar algoritma waktu linear Hopcroft-Tarjan (1974).</p>

  <details>
  <summary><h3>A. Tahap pra-saring $O(1)$ dan reduksi ke komponen terhubung-2 (biconnected)</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan sembarang graf masukan sebelum masuk ke algoritma pengujian planaritas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan sembarang graf masukan sebelum masuk ke algoritma pengujian planaritas utama.</p>
  <h4>Poin bahasan</h4><p>Langkah 1 (saring cepat): buang loop dan sisi paralel. Jika $v \le 4$, langsung kembalikan PLANAR.; Langkah 2 (uji batas Euler): jika $e > 3v - 6$, langsung kembalikan TAK PLANAR dalam $O(1)$.; Langkah 3 (penguraian blok): urai graf ke komponen terhubung-2 (biconnected components / blocks) menggunakan DFS Tarjan dalam $O(v+e)$.; Fakta fundamental: graf $G$ planar jika dan hanya jika SETIAP blok (komponen bikonek) dari $G$ planar. (Rujukan: Hopcroft & Tarjan (1974), JACM 21(4), §2 (Preprocessing); Bondy & Murty (2008), Bab 10.6.)</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah 1 (saring cepat): buang loop dan sisi paralel. Jika $v \le 4$, langsung kembalikan PLANAR. Notasi baku mengikuti Hopcroft & Tarjan (1974), JACM 21(4), §2 (Preprocessing); Bondy & Murty (2008), Bab 10.6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pipeline pra-uji: buang loop/paralel $\to$ cek $v\le 4$ $\to$ cek $e > 3v-6$ $\to$ urai ke blok $\kappa \ge 2$ $\to$ uji tiap blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah graf memiliki $v=100$ simpul, $e=310$ sisi; langkah 2 langsung menolak seketika karena $310 > 3(100)-6 = 294$. Jika $v=12$ dan terurai menjadi dua blok ($K_4$ dan $K_5$) melalui 1 simpul potong, cukup uji tiap blok secara terpisah. Latihan: apakah jembatan (blok ukuran $e=1$) pernah merusak keterplanaran graf? (jawab: tidak pernah; setiap blok ukuran 1 atau 2 selalu planar).</p>
  <h4>Batas Cakupan</h4><p>Kode lengkap penguraian Tarjan bicomponents tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu komputasi sebelum algoritma inti pada subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji planaritas pada graf yang punya $e > 3v - 6$ tanpa pra-saring sehingga membuang waktu komputasi.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma DMP (Demoucron–Malgrange–Pertuiset): konsep fragmen dan muka</h3></summary>

  <p><strong>Catatan:</strong> Memahami algoritma pengujian planaritas paling intuitif yang berjalan dalam waktu $O(v^2)$ dengan menanamkan siklus lalu menambahkan fragmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami algoritma pengujian planaritas paling intuitif yang berjalan dalam waktu $O(v^2)$ dengan menanamkan siklus lalu menambahkan fragmen.</p>
  <h4>Poin bahasan</h4><p>Mulai dengan menemukan satu siklus $C$ dalam graf bikonek $G$ dan menggambarnya di bidang (membagi bidang jadi 2 muka).; Pada tiap iterasi, sisa graf yang belum tertanam terpecah menjadi 'fragmen' (satu sisi penghubung luar, atau satu komponen $G - H$ beserta sisi pengaitnya ke graf tertanam $H$).; Untuk setiap fragmen $B$, hitung himpunan muka $F(B)$ tempat seluruh simpul kontaknya berada bersama.; Aturan paksa: jika $|F(B)| = 0$, graf TAK PLANAR. Jika $|F(B)| = 1$, tanam satu lintasan dari $B$ ke muka tunggal itu! Jika semua $|F(B)| \ge 2$, pilih sembarang fragmen dan muka. (Rujukan: Bondy & Murty (2008), Bab 10.6 (DMP algorithm); West (2001), Bab 6.2.)</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai dengan menemukan satu siklus $C$ dalam graf bikonek $G$ dan menggambarnya di bidang (membagi bidang jadi 2 muka). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.6 (DMP algorithm); West (2001), Bab 6.2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian DMP: selama tiap iterasi, graf tertanam $H$ selalu planar dan tiap fragmen sisa $B$ punya $|F(B)| \ge 1$; jika muncul $|F(B)| = 0$, hentikan dan laporkan TAK PLANAR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$, mulai dari $C_3$ (2 muka: dalam & luar); satu fragmen berisi simpul ke-4 dengan 3 kontak bisa masuk muka dalam atau luar (bebas, $|F(B)|=2$). Setelah tertanam, selesai! Latihan: pada $K_{3,3}$, setelah siklus $C_6$ ditanam dengan 2 tali sudah terpasang (1 di dalam, 1 di luar), berapa nilai $|F(B)|$ bagi tali ke-3? (jawab: $|F(B)| = 0$, karena kedua ujung tali ke-3 terpisah pada muka berbeda — langsung membuktikan tak planar!).</p>
  <h4>Batas Cakupan</h4><p>Detail struktur data pembaruan muka untuk mencapai $O(v^2)$ dirujuk ke Bondy & Murty.</p>
  <h4>Keterkaitan</h4><p>Mekanisme paling jelas untuk menjelaskan 'mengapa pengujian planaritas bisa diselesaikan secara algoritmik'.</p>
  <h4>Kesalahan umum</h4><p>Menanam fragmen dengan $|F(B)| = 2$ terlebih dahulu padahal masih ada fragmen paksa dengan $|F(B)| = 1$.</p>
  </details>

  <details>
  <summary><h3>C. Gagasan algoritma waktu linear Hopcroft–Tarjan (1974)</h3></summary>

  <p><strong>Catatan:</strong> Mengenal prinsip utama di balik algoritma pengujian planaritas pertama yang berjalan dalam waktu dan ruang $O(|V|)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal prinsip utama di balik algoritma pengujian planaritas pertama yang berjalan dalam waktu dan ruang $O(|V|)$.</p>
  <h4>Poin bahasan</h4><p>Hopcroft & Tarjan (1974) menggunakan penelusuran DFS (depth-first search) untuk mengurai graf bikonek menjadi lintasan-lintasan (ear/path decomposition) berurutan.; Nilai `lowpoint` setiap simpul menghitung leluhur DFS tertinggi yang dapat dicapai; urutan penjelajahan sisi diurutkan dalam waktu linear memakai bucket sort.; Algoritma menanam siklus dasar lalu secara rekursif menempatkan lintasan-lintasan baru di kiri atau kanan siklus sambil melacak konflik memakai tumpukan (stack) blok.; Batas waktu dan memori total dijamin $O(|V|)$ karena pra-saring membatasi $|E| \le 3|V| - 6$. (Rujukan: Hopcroft & Tarjan (1974), JACM 21(4), hlm. 549–568, DOI: 10.1145/321850.321852.)</p>
  <h4>Definisi &amp; notasi</h4><p>Hopcroft & Tarjan (1974) menggunakan penelusuran DFS (depth-first search) untuk mengurai graf bikonek menjadi lintasan-lintasan (ear/path decomposition) berurutan. Notasi baku mengikuti Hopcroft & Tarjan (1974), JACM 21(4), hlm. 549–568, DOI: 10.1145/321850.321852.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompleksitas: waktu $O(|V|)$, memori $O(|V|)$, dengan pra-saring $|E| \le 3|V| - 6$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam artikel asli Hopcroft & Tarjan (1974), implementasi ALGOL menguji graf hingga 900 simpul dalam waktu kurang dari 12 detik pada komputer era 1974. Latihan: mengapa algoritma yang membutuhkan $O(|V| + |E|)$ dapat ditulis $O(|V|)$ pada pengujian planaritas? (jawab: karena setelah pra-saring, setiap graf kandidat memiliki $|E| \le 3|V| - 6 = O(|V|)$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan kode lengkap penumpukan blok interlace karena sangat teknis.</p>
  <h4>Keterkaitan</h4><p>Tonggak sejarah ilmu komputer teoretis (penghargaan Turing bagi Hopcroft dan Tarjan).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa pengujian planaritas harus selalu mencari semua subgraf $K_5$ dan $K_{3,3}$ secara brute force ($O(v^6)$).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung sertifikat hasil: embedding planar vs sertifikat Kuratowski</h3></summary>

  <p><strong>Catatan:</strong> Memahami standar keluaran modern algoritma pengujian planaritas agar hasil dapat diverifikasi secara independen (certifying algorithm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami standar keluaran modern algoritma pengujian planaritas agar hasil dapat diverifikasi secara independen (certifying algorithm).</p>
  <h4>Poin bahasan</h4><p>Algoritma penguji modern tidak sekadar menjawab 'YA' atau 'TIDAK'.; Jika hasilnya PLANAR, ia mengembalikan embedding kombinatorik (sistem rotasi / DCEL) yang dapat dicek dalam $O(v)$ dengan memeriksa $v - e + f = 2$ dan validitas siklus muka.; Jika hasilnya TAK PLANAR, ia mengembalikan subgraf sertifikat Kuratowski ($TK_5$ atau $TK_{3,3}$) yang dapat dicek bebas bug dalam $O(v)$!. (Rujukan: Bondy & Murty (2008), Bab 10.6; Diestel (2017), Bab 4.4.)</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma penguji modern tidak sekadar menjawab 'YA' atau 'TIDAK'. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.6; Diestel (2017), Bab 4.4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit keluaran 'PLANAR': (1) tiap sisi muncul tepat di 2 half-edge; (2) telusuri semua siklus muka $\to f$; (3) uji $v - e + f = 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $v=100$, memverifikasi $v-e+f=2$ dari output sistem rotasi hanya butuh 1 kali penelusuran semua half-edge ($\le 588$ operasi). Latihan: sebuah program mengklaim graf bikonek $v=20, e=45$ planar dan mengeluarkan daftar 26 muka. Tanpa menggambar, apakah klaim itu langsung gugur? (jawab: ya, karena $v - e + f = 20 - 45 + 26 = 1 \ne 2$; seharusnya $f = 45 - 20 + 2 = 27$ muka!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail algoritma ekstraksi Kuratowski (Williamson 1984 / Boyer–Myrvold 2004).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan uji Formula Euler (Bab 4), DCEL (Bab 18D), dan Kuratowski (Bab 15) menjadi satu alur audit.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai jawaban boolean 'YA/TIDAK' dari program tanpa meminta sertifikat embedding atau Kuratowski.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan kompleksitas metode uji planaritas dari Euler hingga linear</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta keputusan memilih metode yang tepat menurut ukuran graf masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta keputusan memilih metode yang tepat menurut ukuran graf masukan.</p>
  <h4>Poin bahasan</h4><p>Uji manual batas Euler ($e \le 3v-6$, girth $g$): $O(1)$–$O(v)$, cocok untuk menolak cepat graf padat/ber-girth besar.; Brute force cek Kuratowski ($TK_5$/$TK_{3,3}$): tidak praktis untuk $v > 15$ kecuali graf sangat kecil/simetris.; Algoritma DMP: $O(v^2)$, mudah dipahami dan sangat cocok untuk pembelajaran serta graf kecil–menengah ($v \le 100$).; Algoritma Hopcroft–Tarjan / Boyer–Myrvold: $O(v)$, standar pustaka perangkat lunak (NetworkX, Boost Graph, LEDA). (Rujukan: Hopcroft & Tarjan (1974), JACM 21(4); Bondy & Murty (2008), Bab 10.6.)</p>
  <h4>Definisi &amp; notasi</h4><p>Uji manual batas Euler ($e \le 3v-6$, girth $g$): $O(1)$–$O(v)$, cocok untuk menolak cepat graf padat/ber-girth besar. Notasi baku mengikuti Hopcroft & Tarjan (1974), JACM 21(4); Bondy & Murty (2008), Bab 10.6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pemilihan: (1) batas Euler/girth; (2) cek blok kecil; (3) DMP untuk edukasi; (4) DFS linear $O(v)$ untuk skala besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk graf 5 simpul di lembar ujian, cukup pakai uji batas $e \le 3v-6$. Untuk jaringan peta kota 50.000 simpul, wajib pakai implementasi $O(v)$. Latihan: jika sebuah graf sederhana memiliki $v=1.000$ simpul dan $e=3.000$ sisi, metode mana yang paling cepat menyimpulkan statusnya? (jawab: uji batas sisi Euler $O(1)$ langsung menolak karena $3.000 > 3(1.000)-6 = 2.994$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pustaka perangkat lunak tertentu di luar contoh nama umum.</p>
  <h4>Keterkaitan</h4><p>Menyediakan sintesis algoritmik sebelum masuk ke bab penutup tentang graf hampir-planar (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Memakai brute force subgraf untuk graf skala besar saat batas sisi Euler saja sudah menolaknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Bilangan Persilangan (Crossing Number), Ketebalan, dan Studi Kasus Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memperluas perspektif bagi graf yang gagal planar: seberapa 'dekat' suatu graf dengan planar? Pembaca mempelajari bilangan persilangan cr(G), ketebalan graf (jumlah lapis PCB), batas bawah Euler untuk cr(G), serta studi kasus sintesis penuh yang mengaudit seluruh materi Buku 22.</p>

  <details>
  <summary><h3>A. Bilangan persilangan $\operatorname{cr}(G)$ dan batas bawah Euler</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan bilangan persilangan minimum suatu graf dan menurunkan batas bawah aljabar langsung dari $e \le 3v - 6$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan bilangan persilangan minimum suatu graf dan menurunkan batas bawah aljabar langsung dari $e \le 3v - 6$.</p>
  <h4>Poin bahasan</h4><p>Bilangan persilangan $\operatorname{cr}(G)$ adalah jumlah minimum persilangan interior antar pasangan sisi pada seluruh gambar bidang yang sah (tiap persilangan melibatkan hanya 2 sisi).; Graf $G$ planar $\iff \operatorname{cr}(G) = 0$.; Hapus 1 sisi dari tiap persilangan pada gambar optimal untuk memperoleh subgraf planar dengan paling banyak $e - \operatorname{cr}(G)$ sisi.; Dari $e - \operatorname{cr}(G) \le 3v - 6$ diperoleh batas bawah klasik: $\operatorname{cr}(G) \ge e - 3v + 6$ (dan untuk graf bebas segitiga: $\operatorname{cr}(G) \ge e - 2v + 4$). (Rujukan: Bondy & Murty (2008), Bab 10.7 (Crossing numbers); West (2001), Bab 6.3.)</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan persilangan $\operatorname{cr}(G)$ adalah jumlah minimum persilangan interior antar pasangan sisi pada seluruh gambar bidang yang sah (tiap persilangan melibatkan hanya 2 sisi). Notasi baku mengikuti Bondy & Murty (2008), Bab 10.7 (Crossing numbers); West (2001), Bab 6.3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas bawah dasar: $\operatorname{cr}(G) \ge \max(0, e - 3v + 6)$; khusus bebas segitiga: $\operatorname{cr}(G) \ge \max(0, e - 2v + 4)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $K_5$ ($v=5, e=10$), $\operatorname{cr}(K_5) \ge 10 - 15 + 6 = 1$, dan karena ada gambar dengan tepat 1 persilangan, maka $\operatorname{cr}(K_5) = 1$. Untuk $K_{3,3}$ ($v=6, e=9$, bebas segitiga): $\operatorname{cr}(K_{3,3}) \ge 9 - 12 + 4 = 1$, tercapai tepat sehingga $\operatorname{cr}(K_{3,3}) = 1$. Latihan: hitung batas bawah Euler untuk $\operatorname{cr}(K_6)$! (jawab: $v=6, e=15 \implies \operatorname{cr}(K_6) \ge 15 - 3(6) + 6 = 3$; nilai pastinya memang $\operatorname{cr}(K_6) = 3$).</p>
  <h4>Batas Cakupan</h4><p>Untuk graf padat besar, batas Euler menjadi lemah; Crossing Lemma ($\operatorname{cr}(G) \ge \frac{1}{64}\frac{e^3}{v^2}$) hanya dibahas ringkas di catatan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dari batas sisi Bab 7 dan Bab 8 untuk graf tak planar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa batas bawah $e - 3v + 6$ selalu sama persis dengan nilai $\operatorname{cr}(G)$ (tandingan: graf Petersen punya $\operatorname{cr}=2$, padahal $15-30+6=-9$).</p>
  </details>

  <details>
  <summary><h3>B. Bilangan persilangan $K_n$ dan $K_{m,n}$ (rumus Guy dan Zarankiewicz)</h3></summary>

  <p><strong>Catatan:</strong> Mengenal nilai eksak bilangan persilangan untuk graf lengkap dan bipartit lengkap berukuran kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal nilai eksak bilangan persilangan untuk graf lengkap dan bipartit lengkap berukuran kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk $K_5$: $\operatorname{cr}(K_5) = 1$; $K_6$: $\operatorname{cr}(K_6) = 3$; $K_7$: $\operatorname{cr}(K_7) = 9$; $K_8$: $\operatorname{cr}(K_8) = 18$.; Dugaan Guy (terbukti hingga $n \le 12$): $\operatorname{cr}(K_n) = \frac{1}{4}\lfloor\frac{n}{2}\rfloor\lfloor\frac{n-1}{2}\rfloor\lfloor\frac{n-2}{2}\rfloor\lfloor\frac{n-3}{2}\rfloor$.; Dugaan Zarankiewicz untuk $K_{m,n}$: $\operatorname{cr}(K_{m,n}) = \lfloor\frac{m}{2}\rfloor\lfloor\frac{m-1}{2}\rfloor\lfloor\frac{n}{2}\rfloor\lfloor\frac{n-1}{2}\rfloor$.; Menariknya, kedua rumus umum ini masih berstatus konjektur terbuka untuk nilai $n, m$ besar!. (Rujukan: West (2001), Bab 6.3 (Crossing number bounds); Bondy & Murty (2008), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $K_5$: $\operatorname{cr}(K_5) = 1$; $K_6$: $\operatorname{cr}(K_6) = 3$; $K_7$: $\operatorname{cr}(K_7) = 9$; $K_8$: $\operatorname{cr}(K_8) = 18$. Notasi baku mengikuti West (2001), Bab 6.3 (Crossing number bounds); Bondy & Murty (2008), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus atas konstruktif: Guy untuk $K_n$ dan Zarankiewicz untuk $K_{m,n}$ (selalu berlaku sebagai batas atas $\le$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji rumus Guy untuk $n=6$: $\frac{1}{4}(3)(2)(2)(1) = 3$. Uji Zarankiewicz untuk $K_{3,3}$: $(1)(1)(1)(1) = 1$. Latihan: menurut rumus Zarankiewicz, berapa prediksi $\operatorname{cr}(K_{4,4})$? (jawab: $\lfloor 4/2\rfloor\lfloor 3/2\rfloor\lfloor 4/2\rfloor\lfloor 3/2\rfloor = (2)(1)(2)(1) = 4$).</p>
  <h4>Batas Cakupan</h4><p>Status pembuktian konjektur terbuka tidak diperluas ke metode probabilistik Crossing Lemma.</p>
  <h4>Keterkaitan</h4><p>Memberi tolok ukur bagi graf padat dalam aplikasi tata letak.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan dugaan Guy dan Zarankiewicz sebagai teorema terbukti untuk semua $n$.</p>
  </details>

  <details>
  <summary><h3>C. Ketebalan graf (thickness $\theta(G)$) untuk PCB multilapis</h3></summary>

  <p><strong>Catatan:</strong> Menghitung batas bawah jumlah lapis planar yang diperlukan untuk mempartisi sisi graf tak planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas bawah jumlah lapis planar yang diperlukan untuk mempartisi sisi graf tak planar.</p>
  <h4>Poin bahasan</h4><p>Ketebalan $\theta(G)$ adalah jumlah minimum subgraf planar yang gabungan sisinya mencakup seluruh $E(G)$.; Setiap lapis planar sederhana maksimal menampung $3v - 6$ sisi ($v \ge 3$).; Batas bawah langsung: $\theta(G) \ge \left\lceil \dfrac{e}{3v - 6} \right\rceil$.; Untuk graf bebas segitiga: $\theta(G) \ge \left\lceil \dfrac{e}{2v - 4} \right\rceil$. (Rujukan: Bondy & Murty (2008), Bab 10.7; West (2001), Bab 6.3 (Thickness).)</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan $\theta(G)$ adalah jumlah minimum subgraf planar yang gabungan sisinya mencakup seluruh $E(G)$. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.7; West (2001), Bab 6.3 (Thickness).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus batas bawah: $\theta(G) \ge \left\lceil \dfrac{e}{3v-6} \right\rceil$ (umum, $v\ge 3$); $\left\lceil \dfrac{e}{2v-4} \right\rceil$ (bebas segitiga, $v\ge 3$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $K_5$ ($v=5, e=10$), $\theta(K_5) \ge \lceil 10/9 \rceil = 2$ lapis (dan memang bisa dipecah menjadi $C_5$ dan bintang dalam $C_5$, jadi $\theta(K_5) = 2$). Untuk $K_8$ ($v=8, e=28$): $\theta(K_8) \ge \lceil 28/18 \rceil = 2$ lapis. Latihan: hitung batas bawah ketebalan untuk graf lengkap $K_{10}$ ($v=10, e=45$)! (jawab: $\theta(K_{10}) \ge \lceil 45 / (3(10)-6) \rceil = \lceil 45/24 \rceil = 2$ lapis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus ketebalan eksak $K_n$ ($\lfloor (n+7)/6 \rfloor$ dengan pengecualian $n=9,10$).</p>
  <h4>Keterkaitan</h4><p>Menjawab langsung permasalahan rekayasa PCB multilapis dari Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membulatkan ke atas (ceiling) pada batas bawah $\theta(G)$ padahal jumlah lapis harus bilangan bulat.</p>
  </details>

  <details>
  <summary><h3>D. Sekilas planaritas permukaan lain (genus dan torus)</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui bagaimana formula Euler bergeser menjadi $v - e + f = 2 - 2g$ pada permukaan torus tanpa keluar dari batas cakupan buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bagaimana formula Euler bergeser menjadi $v - e + f = 2 - 2g$ pada permukaan torus tanpa keluar dari batas cakupan buku.</p>
  <h4>Poin bahasan</h4><p>Jika graf digambar tanpa persilangan di torus (genus $g=1$, bentuk donat), karakteristik Euler turun menjadi $v - e + f = 0$.; Akibatnya, batas sisi melonggar menjadi $e \le 3v$ (untuk $v \ge 3$).; Pada torus, baik $K_5$ ($10 \le 15$), $K_{3,3}$ ($9 \le 18$), maupun $K_7$ ($21 \le 21$) dapat digambar dengan 0 persilangan!. (Rujukan: Diestel (2017), Bab 4 (Lampiran permukaan); Wilson (1996), Bab 5, §14 (Graphs on other surfaces).)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika graf digambar tanpa persilangan di torus (genus $g=1$, bentuk donat), karakteristik Euler turun menjadi $v - e + f = 0$. Notasi baku mengikuti Diestel (2017), Bab 4 (Lampiran permukaan); Wilson (1996), Bab 5, §14 (Graphs on other surfaces).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sekilas rumus genus $g$: $v - e + f = 2 - 2g$, batas sisi $e \le 3v - 6 + 6g$ (dengan $v \ge 3$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K_7$ ($v=7, e=21$) tepat mencapai batas torus $3(7)=21$ dengan $f = 21 - 7 + 0 = 14$ muka segitiga. Latihan: jika suatu graf sederhana tergambar di torus ($g=1$) tanpa persilangan dengan $v=10$ dan $e=30$, berapa jumlah mukanya? (jawab: $f = e - v = 30 - 10 = 20$ muka segitiga).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh embedding pada permukaan bergenus tinggi menjadi ranah Topologi Graf / Geometri.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks utuh mengapa $v-e+f=2$ sangat spesifik pada bidang dan bola ($g=0$).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus torus $e \le 3v$ untuk mengklaim $K_5$ planar di bidang datar.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus sintesis 1: mengaudit jaringan 12 simpul dari nol hingga sertifikat</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan seluruh protokol audit planaritas buku (Euler $\to$ girth $\to$ dual $\to$ triangulasi) pada satu graf studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan seluruh protokol audit planaritas buku (Euler $\to$ girth $\to$ dual $\to$ triangulasi) pada satu graf studi kasus.</p>
  <h4>Poin bahasan</h4><p>Diberikan graf sederhana terhubung $G$ dengan $v = 12$, semua simpul berderajat 5 ($k$-reguler), tanpa sisi paralel.; Langkah 1: $e = 5(12)/2 = 30$.; Langkah 2: uji batas Euler $3v - 6 = 3(12) - 6 = 30$. Karena $e = 30$, jika planar maka $G$ adalah triangulasi!; Langkah 3: $f = 30 - 12 + 2 = 20$ muka, seluruhnya segitiga ($\deg(f_i)=3$).; Langkah 4: graf dual $G^*$ punya $v^*=20, e^*=30, f^*=12$, dan seluruh simpul berderajat 3 (dodekahedron!). (Rujukan: Bondy & Murty (2008), Bab 10.2; West (2001), Bab 6.1.)</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan graf sederhana terhubung $G$ dengan $v = 12$, semua simpul berderajat 5 ($k$-reguler), tanpa sisi paralel. Notasi baku mengikuti Bondy & Murty (2008), Bab 10.2; West (2001), Bab 6.1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan audit: (1) $e$; (2) bandingkan $3v-6$; (3) hitung $f$; (4) cek $\sum \deg(f)=2e$; (5) profil dual $(f, e, v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inilah verifikasi lengkap ikosahedron sebagai triangulasi reguler maksimal ($12, 30, 20$) dan dualnya dodekahedron ($20, 30, 12$). Latihan: jika satu sisi dihapus dari ikosahedron tersebut ($v=12, e=29$), berapa banyak muka yang terbentuk dan berapa derajat muka baru gabungan dua segitiga? (jawab: $f = 29-12+2 = 19$ muka, terdiri dari 18 segitiga dan 1 segiempat berderajat 4).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan graf teratur untuk merangkum bab-bab inti tanpa melampaui batas buku.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3, 4, 7, 9, 11, 12, dan 13 dalam satu alur kerja utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $G$ pasti ikosahedron hanya dari $v=12, e=30$ tanpa menyertakan syarat 5-reguler.</p>
  </details>

  <details>
  <summary><h3>F. Studi kasus sintesis 2: peta keputusan lengkap dan batas cakupan ke Buku 23</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan keputusan cepat bagi seluruh masalah graf planar dan menutup batas cakupan secara bersih menuju pewarnaan graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan keputusan cepat bagi seluruh masalah graf planar dan menutup batas cakupan secara bersih menuju pewarnaan graf.</p>
  <h4>Poin bahasan</h4><p>Jika $v \le 4$: pasti planar.; Jika $e > 3v-6$: pasti tak planar; bila butuh metrik, hitung $\operatorname{cr}(G) \ge e-3v+6$ dan $\theta(G) \ge \lceil e/(3v-6)\rceil$.; Jika bebas segitiga dan $e > 2v-4$, atau girth $g$ dan $e > \frac{g}{g-2}(v-2)$: pasti tak planar.; Jika lolos batas sisi: cari sertifikat Kuratowski ($TK_5$/$TK_{3,3}$) atau minor Wagner ($K_5$/$K_{3,3}$), atau jalankan DMP/Hopcroft–Tarjan ($O(v)$) untuk memperoleh DCEL.; Transisi keluar: setelah sifat planar dan $\delta(G) \le 5$ dikuasai, pewarnaan peta dan Teorema 4/5/6 Warna dibahas di **Buku 23: Pewarnaan Graf**. (Rujukan: West (2001), Bab 6; Diestel (2017), Bab 4; Rosen (2019), Bab 10.7.)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $v \le 4$: pasti planar. Notasi baku mengikuti West (2001), Bab 6; Diestel (2017), Bab 4; Rosen (2019), Bab 10.7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta keputusan: pra-saring $v, e, g$ $\to$ blok bikonek $\to$ Kuratowski/Wagner atau Hopcroft–Tarjan $\to$ jika non-planar hitung $\operatorname{cr}(G), \theta(G)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji $K_{4,4}$ ($v=8, e=16$, bipartit $g=4$): batas umum $16 \le 18$ lolos, tetapi batas bipartit $16 \le 2(8)-4 = 12$ GAGAL; ketebalan minimal $\lceil 16/12 \rceil = 2$ lapis PCB. Latihan: sebutkan batas sisi yang tepat untuk menolak graf sederhana $v=10, e=15, g=5$! (jawab: batas girth $g=5$, yakni $e \le \frac{5}{3}(10-2) = 13,33 \lt 15$).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan ulang bahwa pewarnaan simpul/sisi/peta (Buku 23) serta jalur Euler/Hamilton (Buku 20–21) tidak diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komprehensif seluruh **Blueprint Buku 22**.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan topik pewarnaan peta (Buku 23) sebagai bagian wajib bukti keterplanaran graf.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em> (Graduate Texts in Mathematics 244). Springer. ISBN 978-1-84628-969-9. DOI: https://doi.org/10.1007/978-1-84628-970-5.</li>
  <li>Chartrand, G., &amp; Zhang, P. (2012). <em>A First Course in Graph Theory</em>. Dover Publications. ISBN 978-0-486-48368-9.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed., Graduate Texts in Mathematics 173). Springer. ISBN 978-3-662-53621-6. DOI: https://doi.org/10.1007/978-3-662-53622-3.</li>
  <li>Hopcroft, J., &amp; Tarjan, R. (1974). Efficient Planarity Testing. <em>Journal of the ACM</em>, 21(4), 549–568. DOI: https://doi.org/10.1145/321850.321852.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-014400-3.</li>
  <li>Wilson, R. J. (1996). <em>Introduction to Graph Theory</em> (4th ed.). Longman. ISBN 0-582-24993-7.</li>
</ol>
