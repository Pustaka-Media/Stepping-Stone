<h1>Masalah Klasik: Tukang Pos dan Pedagang Keliling</h1>

<p><strong>Catatan:</strong> Blueprint ini merancang struktur buku <em>Masalah Klasik: Tukang Pos dan Pedagang Keliling</em> (Bidang 01. MATEMATIKA — Cabang 06. Matematika Diskrit — Rumpun 05. Pohon, Algoritma, dan Optimasi Graf). Cakupan buku meliputi Masalah Tukang Pos Tiongkok (Chinese Postman Problem / CPP) dari Mei-Ko Kwan, syarat keterhubungan dan pendataan simpul ganjil O(G), reduksi gang buntu dan jembatan, penggandaan lintasan terpendek dan evaluasi pasangan matching, Teorema Kwan, penelusuran sirkuit Euler akhir, Masalah Pedagang Keliling (Traveling Salesperson Problem / TSP) simetris, asimetris, dan metrik, enumerasi penuh n = 3..5 dengan cek kontrol, batas pencarian dan batas bawah (LB derajat-2, LB 1-tree, dan 2x MST), heuristik tetangga terdekat, multi-start, sisi termurah, penyisipan terdekat, serta perbaikan lokal 2-opt, perbandingan kuantitatif rute, CPP pada peta nyata (blok kisi, jalan satu arah, zona kerja, RPP), tabel kasus klasik, kesalahan umum, latihan bertahap, soal cerita rute sampah, penaksiran biaya, tinjauan algoritme (Edmonds-Johnson, double-tree, Christofides), gabungan dua masalah (makro TSP + mikro CPP), serta kajian kasus rute kurir.</p>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> masalah tukang pos dan pedagang keliling sebagai studi kasus graf; sirkuit Euler dasar menjadi milik Buku 20, siklus Hamilton dasar menjadi milik Buku 21, algoritma Kruskal serta Dijkstra menjadi milik Buku 26–27, penelusuran BFS/DFS menjadi milik Buku 28, graf dua sisi dan kecocokan menjadi milik Buku 30, aliran jaringan menjadi milik Buku 31, serta penyelesaian komputasi berat menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan tukang pos</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan Masalah Tukang Pos Tiongkok (Chinese Postman Problem / CPP) yang dirumuskan Guan Meigu (Mei-Ko Kwan, 1962) sebagai perluasan praktis dari sirkuit Euler ketika tidak semua simpul berderajat genap.</p>

  <details>
  <summary><h3>A. Mengenal masalah tukang pos: melewati semua ruas minimal sekali</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tujuan utama CPP: menemukan rute tertutup terpendek yang menelusuri setiap sisi graf minimal satu kali lalu kembali ke kantor pos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan masalah sirkuit Euler (tepat satu kali) dari masalah tukang pos (minimal satu kali dengan pengulangan sisi sependek mungkin).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal nama: makalah Mei-Ko Kwan (Guan Meigu) pada tahun 1960/1962.</li>
    <li>Tujuan: memulai di depot v_0, melewati seluruh sisi e in E(G) minimal satu kali, lalu kembali ke v_0.</li>
    <li>Fungsi objektif: meminimalkan total bobot seluruh sisi yang dilalui (termasuk sisi yang diulang).</li>
    <li>Bila graf sudah Eulerian, tidak ada sisi yang perlu diulang.</li>
    <li>Aplikasi nyata: pengiriman surat, penyapuan jalan, inspeksi pipa, dan pembacaan meteran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf terhubung berbobot tak berarah G = (V, E, w) dengan w(e) &gt;= 0, Masalah Tukang Pos Tiongkok (CPP) mencari jalan tertutup (closed walk) yang memuat setiap sisi di E(G) sedikitnya satu kali dengan total bobot minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total bobot rute CPP = W(G) + W(R), dengan W(G) = sum_{e in E(G)} w(e) adalah jumlah bobot seluruh sisi asli dan W(R) adalah jumlah bobot sisi-sisi yang diulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jaringan jalan memiliki total panjang semua ruas W(G) = 24 km dan tidak Eulerian sehingga harus mengulang satu ruas sepanjang 3 km, maka panjang rute CPP minimum adalah 24 + 3 = 27 km. Latihan: Bila total bobot seluruh sisi graf Eulerian adalah 40 km, berapa panjang rute tukang pos minimum? Kunci: 40 + 0 = 40 km (tidak perlu mengulang sisi apa pun).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan konsep CPP pada graf tak berarah terhubung; teori dasar sirkuit Euler murni menjadi milik Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk seluruh bagian CPP (Bab 1–3, 9, 12, 14). Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira panjang rute tukang pos hanya sama dengan jumlah bobot sisi yang diulang W(R), bukan W(G) + W(R).</p>
  </details>

  <details>
  <summary><h3>B. Peran simpul, sisi, dan bobot pada jaringan jalan pos</h3></summary>
  <p><strong>Catatan:</strong> Memetakan peta lingkungan nyata (persimpangan, ruas jalan, panjang jalan) menjadi graf berbobot sederhana atau multigraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun representasi graf G = (V, E, w) dari sketsa lingkungan pengiriman surat beserta derajat setiap simpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul V merepresentasikan persimpangan, ujung jalan buntu, dan kantor pos.</li>
    <li>Sisi E merepresentasikan ruas jalan dua arah yang wajib dilalui tukang pos.</li>
    <li>Bobot w(e) merepresentasikan jarak (meter/km) atau waktu tempuh.</li>
    <li>Sisi ganda (multigraf) boleh muncul bila dua persimpangan dihubungkan dua jalan berbeda.</li>
    <li>Pengecekan dasar Handshaking Lemma: sum deg(v) = 2|E|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan jalan pos adalah graf (atau multigraf) berbobot terhubung G = (V, E, w) dengan bobot non-negatif pada setiap ruas jalan yang wajib dilayani.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan konsistensi: sum_{v in V} deg(v) == 2*|E|; setiap jalan buntu menghasilkan simpul berderajat 1 (ganjil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lingkungan dengan 4 persimpangan (A, B, C, D) dan ruas AB(4), BC(5), CD(3), DA(6), AC(2) memiliki total 5 sisi dan derajat A=3, B=2, C=3, D=2 (jumlah derajat = 10 = 2*5). Latihan: Jika ada satu gang buntu dari B ke rumah ujung E sepanjang 100 m, berapa derajat baru simpul B dan E? Kunci: deg(B) naik menjadi 3 (ganjil) dan deg(E) = 1 (ganjil).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada jalan dua arah (graf tak berarah); varian jalan satu arah (CPP berarah) hanya disinggung sebagai catatan arah di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kasus peta nyata di Bab 9 dan studi kasus kurir di Bab 18. Sumber: Rosen (2019), §10.5; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan jalan buntu sebagai simpul berderajat 1 sehingga jumlah pengulangan jalan buntu tidak terhitung dua kali (pergi dan pulang).</p>
  </details>

  <details>
  <summary><h3>C. Mengapa pengulangan sisi tidak selalu dapat dihindari</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif bahwa setiap kali masuk-keluar persimpangan dalam rute tertutup, kita memakai sisi berpasangan (genap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan struktural mengapa simpul berderajat ganjil memaksa setidaknya satu sisi yang menempel padanya dilalui dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam rute tertutup, setiap kunjungan ke simpul v memakai 1 sisi masuk dan 1 sisi keluar.</li>
    <li>Oleh sebab itu, jumlah total lintasan sisi (dengan multiplisitas) di tiap simpul WAJIB genap.</li>
    <li>Simpul berderajat ganjil tidak dapat ditutupi secara tepat tanpa mengulang minimal satu sisi.</li>
    <li>Akibat Handshaking Lemma, banyaknya simpul berderajat ganjil pada setiap graf SELALU genap (0, 2, 4, 6, ...).</li>
    <li>Penambahan sisi duplikat (eulerisasi) memasangkan simpul-simpul ganjil tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eulerisasi adalah proses menggandakan sejumlah sisi tertentu pada graf G untuk membentuk multigraf G' di mana setiap simpul berderajat genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak simpul berderajat ganjil |O(G)| selalu genap; setiap pengulangan satu lintasan antara dua simpul ganjil menurunkan |O| sebesar 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf 4 simpul dengan A dan C berderajat 3 (ganjil) sementara B dan D berderajat 2 (genap), tidak mungkin keluar-masuk A dengan jumlah langkah ganjil. Menggandakan sisi A-C membuat deg(A)=4 dan deg(C)=4 (semua genap!). Latihan: Mungkinkah suatu graf memiliki tepat 3 simpul berderajat ganjil? Kunci: Tidak mungkin; Handshaking Lemma menjamin jumlah simpul ganjil selalu genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan konsep eulerisasi; teknik pemilihan pasangan optimal dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk syarat rute tukang pos di Bab 2. Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menambahkan sisi baru yang TIDAK ada di graf asli (memotong jalan lewat udara) saat melakukan eulerisasi.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan awal: rute tertutup versus rute terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membedakan CPP tertutup (wajib pulang ke kantor pos) dari CPP terbuka (boleh berakhir di persimpangan berbeda).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan pengulangan sisi masih bisa dihemat bila titik akhir rute tidak harus sama dengan titik awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPP tertutup: seluruh simpul wajib genap -&gt; semua |O| simpul ganjil harus dipasangkan.</li>
    <li>CPP terbuka: dua simpul ganjil (awal dan akhir) boleh dibiarkan ganjil -&gt; hanya |O| - 2 simpul ganjil yang dipasangkan.</li>
    <li>Untuk |O| = 2: rute tertutup mengulang lintasan terpendek antara keduanya; rute terbuka tidak mengulang sisi sama sekali!</li>
    <li>Untuk |O| = 4: rute terbuka dapat memilih 2 simpul sebagai awal-akhir sehingga hanya mengulang 1 lintasan terpendek saja.</li>
    <li>Penghematan rute terbuka tepat sebesar panjang lintasan terpendek yang tak perlu diulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CPP terbuka mencari jalan terbuka (open walk) terpendek yang melewati setiap sisi di E(G) minimal satu kali tanpa mewajibkan simpul akhir sama dengan simpul awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk |O| = 2 (u, v): Tertutup = W(G) + dist(u, v); Terbuka = W(G) (mulai di u, berakhir di v).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf dengan W(G) = 35 km dan tepat dua simpul ganjil A dan C berjarak terpendek 3 km: rute tertutup berpanjang 35 + 3 = 38 km, sedangkan rute terbuka dari A ke C hanya 35 km (hemat 3 km). Latihan: Jika ada 4 simpul ganjil, berapa pasang simpul ganjil yang perlu dihubungkan pada CPP terbuka (ujung bebas)? Kunci: Hanya 1 pasang (2 simpul tersisa menjadi titik awal dan titik akhir).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan varian terbuka; fokus utama buku tetap CPP tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke latihan Bab 12 dan soal cerita rute sampah Bab 14. Sumber: Lippman (2022), §6.5; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus rute tertutup saat soal menyatakan 'awal dan akhir perjalanan boleh berbeda'.</p>
  </details>

  <details>
  <summary><h3>E. Menempatkan tukang pos berdampingan dengan pedagang keliling</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran utuh mengapa kedua masalah klasik ini dipasangkan dalam satu buku meski sifat optimasinya sangat berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan objek wajib kunjung, pengulangan yang diizinkan, dan tingkat kesulitan komputasi antara CPP dan TSP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tukang pos (CPP): wajib melewati setiap SISI (jalan) minimal sekali; simpul boleh diulang.</li>
    <li>Pedagang keliling (TSP): wajib mengunjungi setiap SIMPUL (kota) tepat sekali; sisi tidak wajib semua dilewati.</li>
    <li>CPP memiliki solusi polinomial tepat (Edmonds &amp; Johnson, 1973).</li>
    <li>TSP bersifat sangat sulit (NP-hard) sehingga ukuran besar mengandalkan heuristik.</li>
    <li>Keduanya bertemu pada masalah optimasi biaya rute minimum di jaringan nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CPP adalah masalah perutean busur (arc routing), sedangkan TSP adalah masalah perutean simpul (node routing).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan: CPP &lt;-&gt; semua sisi, bobot = W(G) + W(R); TSP &lt;-&gt; semua simpul, bobot = sum_{e in C} w(e) untuk |C| = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Petugas baca meteran air tiap rumah di sepanjang jalan memodelkan masalah CPP; kurir paket kilat antar 6 cabang toko di kota berbeda memodelkan masalah TSP. Latihan: Seorang penyapu jalan memakai truk penyapu untuk membersihkan seluruh 18 ruas jalan perumahan. Apakah ini CPP atau TSP? Kunci: CPP (karena setiap ruas jalan wajib disapu).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya peta pengantar; gabungan dua masalah secara mendalam dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani bagian CPP (Bab 1–3) dengan bagian TSP (Bab 4–8). Sumber: Bondy &amp; Murty (1976), Ch. 4; Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode penggandaan sisi untuk menyelesaikan soal kunjungan kota TSP.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Syarat rute tukang pos</h2></summary>
<p><strong>Catatan:</strong> Membahas syarat perlu agar rute tukang pos ada (keterhubungan graf), pemeriksaan derajat tiap simpul, serta cara menemukan himpunan simpul ganjil O(G) secara teliti.</p>

  <details>
  <summary><h3>A. Syarat keterhubungan graf pada jaringan layanan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan semua sisi berada dalam satu komponen terhubung agar satu tukang pos dapat melayani seluruh ruas jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah jaringan jalan terhubung (mengabaikan simpul terisolasi tanpa sisi) dan menangani graf yang terpisah menjadi beberapa komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu rute tukang pos tunggal ada &lt;=&gt; seluruh sisi graf berada dalam satu komponen terhubung.</li>
    <li>Simpul terisolasi (derajat 0) boleh diabaikan karena tidak punya ruas jalan.</li>
    <li>Jika ada dua komponen bersisi yang terpisah jembatan putus, satu rute tunggal mustahil.</li>
    <li>Pada kasus terputus, tiap komponen harus diselesaikan terpisah sebagai dua armada/rute.</li>
    <li>Pengecekan cepat keterhubungan sebelum menghitung derajat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf G disebut terhubung-sisi (edge-connected component tunggal) apabila untuk sebarang dua sisi e_1, e_2 in E(G) terdapat jalan (walk) yang menghubungkan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat eksistensi CPP tunggal: tepat 1 komponen terhubung yang memuat sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika wilayah utara dan wilayah selatan terhubung sebuah jembatan utama yang runtuh, maka tidak ada satu rute tukang pos pun yang melintasi kedua wilayah sekaligus. Latihan: Graf terdiri dari segitiga A-B-C dan satu titik terpencil D (tanpa sisi). Apakah rute CPP ada? Kunci: Ya; abaikan D karena tidak ada sisi yang menempel padanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemeriksaan keterhubungan dasar; algoritma penelusuran komponen BFS/DFS menjadi milik Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke contoh jembatan Königsberg di Buku 20 dan pemetaan Bab 9. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang simpul berderajat 1 (seperti jalan buntu) seolah-olah ia simpul terisolasi padahal ia memiliki sisi wajib.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung derajat dan mendata simpul ganjil O(G)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan prosedur sistematis mendata derajat setiap simpul agar tidak ada satu pun simpul ganjil yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel derajat simpul, memverifikasi jumlah derajat = 2m, dan menuliskan himpunan O(G) dengan ukuran genap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis semua simpul dalam satu tabel dan hitung berapa sisi yang menyentuh masing-masing.</li>
    <li>Jumlahkan seluruh derajat; hasilnya wajib tepat sama dengan 2 kali banyak sisi (2m).</li>
    <li>Tandai seluruh simpul dengan deg(v) ganjil ke dalam himpunan O(G).</li>
    <li>Cek paritas: banyak anggota |O(G)| WAJIB genap (0, 2, 4, 6, ...).</li>
    <li>Jika |O(G)| ganjil, pasti terjadi salah hitung derajat!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan simpul ganjil O(G) = {v in V(G) | deg(v) mod 2 = 1} memuat seluruh titik yang membutuhkan penambahan derajat lewat penggandaan sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontrol ganda: (1) sum deg(v) = 2|E|; (2) |O(G)| mod 2 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf n=5, m=6 dengan sisi AB, BC, CD, DA, AC, CE: deg(A)=3, deg(B)=2, deg(C)=4, deg(D)=2, deg(E)=1. Jumlah = 12 = 2*6 (cocok!). Himpunan O(G) = {A, E} dengan |O| = 2 (genap). Latihan: Jika sebuah graf memiliki 5 simpul berderajat (4, 3, 2, 2, 2), kesalahan apa yang terjadi? Kunci: Jumlah derajat = 13 (ganjil) dan |O| = 1 (ganjil); mustahil terjadi pada graf valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada graf tak berarah sederhana atau multigraf (bila ada loop, tiap loop menyumbang +2 ke derajat simpul).</p>
  <h4>Keterkaitan</h4>
  <p>Langkah wajib pertama pada setiap penyelesaian CPP di Bab 3 dan Bab 12. Sumber: Lippman (2022), §6.5; West (2001), §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasangkan simpul ganjil tanpa memverifikasi sum deg(v) = 2m sehingga satu simpul ganjil terlewat.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi cepat: 0, 2, 4, atau &gt;= 6 simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Memetakan banyak simpul ganjil ke beban kerja penyelesaian CPP (dari langsung selesai hingga pembandingan banyak pasangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyaknya kemungkinan pasangan sempurna (double factorial (k-1)!!) untuk |O| = k simpul ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>|O| = 0: graf sudah Eulerian -&gt; 0 pengulangan, panjang = W(G).</li>
    <li>|O| = 2: tepat 1 cara memasangkan -&gt; ulang lintasan terpendek di antara keduanya.</li>
    <li>|O| = 4: tepat 3 cara memasangkan -&gt; (A-B, C-D), (A-C, B-D), (A-D, B-C).</li>
    <li>|O| = 6: tepat 5*3*1 = 15 cara memasangkan.</li>
    <li>Rumus umum: untuk |O| = 2p simpul ganjil, ada (2p - 1)!! = (2p-1)*(2p-3)*...*1 pasangan sempurna.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan sempurna (perfect matching) pada O(G) membagi seluruh 2p simpul ganjil menjadi p pasang saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>M(2p) = (2p - 1)!! = (2p)! / (2^p * p!). Nilai kecil: M(2)=1, M(4)=3, M(6)=15, M(8)=105.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika terdapat 4 simpul ganjil {P, Q, R, S}, kita hanya perlu mengevaluasi 3 kemungkinan pasangan: PQ+RS, PR+QS, dan PS+QR. Latihan: Berapa banyak cara memasangkan bila sebuah peta lingkungan memiliki 8 simpul ganjil? Kunci: 7*5*3*1 = 105 cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya enumerasi untuk k kecil (k &lt;= 6) secara manual; untuk k besar diperlukan algoritma matching berbobot minimum (Edmonds).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke metode penggandaan sisi di Bab 3. Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung banyak pasangan untuk 4 simpul sebagai 4! = 24 atau C(4,2) = 6 (sebenarnya hanya 3 pasangan sempurna).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung panjang rute dari bobot total dan kasus tanpa bobot</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan CPP menjadi meminimalkan BANYAKNYA sisi yang diulang bila seluruh ruas jalan dianggap berbobot 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang total W(G) dan menangani soal CPP tak berbobot (minimalkan jumlah ruas yang dilalui dua kali).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf berbobot: W(G) = jumlah bobot seluruh sisi asli (wajib dihitung sekali saja).</li>
    <li>Pada graf tak berbobot: setarakan w(e) = 1 sehingga W(G) = |E|.</li>
    <li>Jika tiap simpul ganjil saling bertetangga langsung dengan bobot 1, biaya ulang minimum adalah |O|/2.</li>
    <li>Namun jika dua simpul ganjil terpisah jarak k sisi, pengulangan lintasan menambah k ke total.</li>
    <li>Uji kewajaran: panjang rute CPP selalu &gt;= W(G).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus tak berbobot dari CPP menetapkan w(e) = 1 untuk setiap sisi, sehingga optimasinya setara dengan meminimalkan banyaknya sisi tambahan pada eulerisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tak berbobot: panjang rute minimum = |E(G)| + min sum dist(u_i, v_i) atas seluruh pasangan sempurna di O(G).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf K_4 tak berbobot (n=4, m=6, semua 4 simpul berderajat 3 ganjil) memiliki |O| = 4. Tiap pasang terhubung langsung jarak 1, jadi minimum ulang adalah 2 sisi. Total rute = 6 + 2 = 8 sisi. Latihan: Pada graf bintang K_{1,3} tak berbobot (3 sisi, semua 4 simpul ganjil), berapa panjang rute CPP minimum? Kunci: Setiap jalan buntu harus pergi-pulang, sehingga ketiga sisi wajib diulang =&gt; total 3 + 3 = 6 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk bobot non-negatif; tidak mencakup bobot negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani soal Eulerisasi dasar ke CPP berbobot di Bab 3. Sumber: Lippman (2022), §6.5; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira untuk K_{1,3} cukup mengulang 2 sisi karena ada 4 simpul ganjil (padahal dua daun tak bertetangga berjarak 2 sisi, sehingga total jarak pasangan adalah 1 + 2 = 3 sisi!).</p>
  </details>

  <details>
  <summary><h3>E. Syarat keamanan jalan buntu dan jembatan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat penting bahwa setiap sisi jembatan (cut edge) dan setiap jalan buntu wajib diulang tepat satu kali pada rute tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi jembatan/jalan buntu secara cepat sehingga segera mengetahui sisi mana yang otomatis masuk ke himpunan pengulangan R.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jembatan membagi graf menjadi dua wilayah; rute tertutup yang masuk ke wilayah B wajib kembali lewat jembatan yang sama.</li>
    <li>Artinya setiap jembatan (termasuk semua sisi pohon dan jalan buntu) PASTI dilalui dalam jumlah genap (minimum 2 kali!).</li>
    <li>Pada graf pohon lengkap, setiap sisi wajib dilalui tepat 2 kali sehingga panjang CPP = 2 * W(T).</li>
    <li>Pemangkasan cerdas: untuk menghitung pasangan simpul ganjil, gandakan dulu semua jalan buntu sehingga ujungnya langsung hilang dari O(G).</li>
    <li>Menghemat banyak pasangan pada peta perumahan nyata di Bab 9.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan (bridge/cut edge) adalah sisi e yang penghapusannya menambah jumlah komponen terhubung graf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat mutlak CPP tertutup: setiap jembatan e wajib masuk minimal 2 kali ke rute (menyumbang +w(e) ekstra). Untuk pohon T: CPP(T) = 2 * W(T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rumah di ujung gang buntu B-E sepanjang 150 m terhubung ke persimpangan B, maka sisi B-E pasti ditempuh pergi-pulang (+150 m). Setelah B-E digandakan, E berderajat 2 (genap) dan B bertambah 1 derajatnya. Latihan: Sebuah taman berbentuk pohon dengan total panjang seluruh jalan setapak 500 m harus disapu seluruhnya lalu kembali ke pintu masuk. Berapa jarak tempuh minimum? Kunci: 2 * 500 = 1.000 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rute tertutup (CPP terbuka dapat menghindari mengulang beberapa jembatan pada lintasan utama dari start ke finish).</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan langsung langkah penggandaan sisi Bab 3 dan soal sampah Bab 14. Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +w(e) untuk jalan buntu yang sudah digandakan ketika menjumlahkan total biaya rute.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Penggandaan sisi</h2></summary>
<p><strong>Catatan:</strong> Bab inti enam subbab yang menguraikan prosedur eksak CPP: mencari jarak terpendek antar simpul ganjil, membandingkan semua pasangan, menggandakan lintasan terpilih, dan menelusuri sirkuit Euler akhir.</p>

  <details>
  <summary><h3>A. Mengapa harus menggandakan lintasan terpendek, bukan sisi tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa dua simpul ganjil u dan v boleh tidak bertetangga langsung, sehingga yang digandakan adalah seluruh sisi pada lintasan terpendek u-v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan antara jarak sisi langsung w(u, v) dan jarak lintasan terpendek dist(u, v) yang melewati simpul perantara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul perantara pada lintasan u-x-v menerima +2 derajat (1 dari sisi ux, 1 dari sisi xv), sehingga paritasnya TETAP tidak berubah!</li>
    <li>Sementara kedua ujung u dan v masing-masing menerima +1 derajat sehingga berubah dari ganjil menjadi genap.</li>
    <li>Bahkan bila sisi langsung {u, v} ada, lintasan tak langsung u-x-v bisa lebih pendek (bila tidak memenuhi ketaksamaan segitiga).</li>
    <li>Alat bantu resmi untuk graf besar: algoritma Dijkstra (dipelajari di Buku 27).</li>
    <li>Selalu cek semua rute 2-langkah dan 3-langkah untuk setiap pasangan simpul ganjil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak terpendek dist(u, v) adalah total bobot minimum dari semua lintasan sederhana antara u dan v di graf G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menggandakan lintasan P(u -&gt; v): deg'(u) = deg(u)+1, deg'(v) = deg(v)+1, dan deg'(x) = deg(x)+2 untuk setiap simpul tengah x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ada sisi langsung A-D berbobot 10 km, tetapi lewat A-B(3)-C(2)-D(3) hanya 8 km, maka lintasan terpendek yang wajib dipakai untuk memasangkan A dan D adalah A-B-C-D (bobot 8 km, bukan 10 km!). Latihan: Mengapa menggandakan lintasan A-B-C-D tidak membuat simpul B dan C menjadi berderajat ganjil? Kunci: Karena masing-masing simpul tengah B dan C mendapat tambahan tepat 2 sisi (genap), sehingga paritas derajatnya tidak berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan konsep lintasan terpendek sebatas pemakaian dalam CPP; detail algoritma Dijkstra menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Pilar utama untuk seluruh perhitungan CPP di Bab 3, 9, 12, dan 14. Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengambil bobot sisi langsung A-D (10 km) tanpa mengecek apakah jalur memutar A-B-C-D lebih pendek (8 km).</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel jarak terpendek antar simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Merapikan data ke dalam tabel simetris berukuran |O| x |O| berisi pasangan jarak terpendek beserta lintasan asalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks jarak antar simpul ganjil lengkap dengan catatan lintasan (misal '7 via B') agar tidak salah saat penggandaan akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila O(G) = {A, C, D, F}, buat tabel 4x4 (cukup isi 6 entri segitiga atas).</li>
    <li>Di setiap sel, tulis nilai jarak terpendek sekaligus simpul perantaranya.</li>
    <li>Periksa apakah seluruh jalur benar-benar ada di graf asli.</li>
    <li>Tandai jarak termurah sebagai pemandu awal (tetap uji seluruh pasangan lengkap!).</li>
    <li>Tabel ini menjadi input langsung bagi langkah pencocokan pasangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf reduksi simpul ganjil G_O adalah graf lengkap berbobot pada himpunan simpul O(G) dengan bobot sisi sama dengan dist_G(u, v).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak entri segitiga atas = C(|O|, 2) = |O|*(|O| - 1)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 4 simpul ganjil {P, Q, R, S}, terdapat C(4, 2) = 6 jarak terpendek: PQ=12, PR=8, PS=14, QR=10, QS=6, RS=9. Latihan: Jika sebuah graf memiliki 6 simpul ganjil, berapa entri jarak terpendek yang harus disusun pada segitiga atas tabel? Kunci: C(6, 2) = 15 entri.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penyusunan tabel manual kecil; penemuan pasangan bobot minimum skala besar dibahas di Buku 30 / Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke evaluasi semua pasangan di Subbab 3.C. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hanya angkanya saja tanpa mencatat jalur perantara sehingga lupa sisi mana yang harus digandakan di peta.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi menyeluruh 3 pasangan pada kasus 4 simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan kasus paling sering di ujian dan praktik lapangan: |O| = 4 simpul ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar ketiga pasangan sempurna, menjumlahkan biayanya, memilih pasangan minimum, dan menghitung W(G) + W_min.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk O = {P, Q, R, S}, ketiga pasangan adalah: (1) PQ + RS, (2) PR + QS, (3) PS + QR.</li>
    <li>Wajib hitung ketiganya tanpa melompati satu pun.</li>
    <li>Hati-hati: pasangan yang berisi satu sisi termurah belum tentu menang total!</li>
    <li>Pilih pasangan dengan jumlah biaya paling kecil sebagai W(R).</li>
    <li>Jumlahkan W(G) + W(R) sebagai panjang rute CPP optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matching sempurna berbobot minimum pada G_O memilih himpunan sisi yang mencakup seluruh simpul O(G) tepat sekali dengan total bobot terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(R) = min { dist(P,Q) + dist(R,S), dist(P,R) + dist(Q,S), dist(P,S) + dist(Q,R) }.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan PQ=12, PR=8, PS=14, QR=10, QS=6, RS=9 dan W(G)=65: (1) PQ+RS = 12+9 = 21; (2) PR+QS = 8+6 = 14; (3) PS+QR = 14+10 = 24. Minimum adalah PR+QS = 14. Total rute CPP = 65 + 14 = 79. Latihan: Jika PQ=4, PR=7, PS=9, QR=8, QS=6, RS=11, pasangan mana yang optimal? Kunci: PQ+RS = 15, PR+QS = 13, PS+QR = 17 =&gt; optimal PR+QS (13).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada evaluasi manual 4 simpul ganjil (3 pasangan); untuk 6 simpul ganjil (15 pasangan) gunakan pohon pasangan terurut.</p>
  <h4>Keterkaitan</h4>
  <p>Inti utama perhitungan CPP di Bab 12 dan Bab 14. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pasangan termurah secara tamak (greedy: ambil QS=6 lalu terpaksa PR=8 — kebetulan cocok di sini, tetapi bila RS=25 dan PQ=5, tamak pada PQ bisa gagal!).</p>
  </details>

  <details>
  <summary><h3>D. Teorema Mei-Ko Kwan: tidak ada sisi digandakan lebih dari sekali</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan sifat indah bahwa pada solusi CPP optimal, setiap sisi asli hanya perlu dilewati maksimal 2 kali (digandakan 0 atau 1 kali) dan pada tiap siklus total bobot sisi ganda &lt;= setengah bobot siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai dua syarat optimalitas Guan Meigu sebagai uji cepat apakah sebuah hasil eulerisasi sudah optimal atau masih bisa diperpendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: tidak ada satu pun sisi yang digandakan 2 kali (kalau digandakan 2 kali, buang keduanya — paritas tetap sama dan rute lebih pendek!).</li>
    <li>Syarat 2: pada setiap siklus C di graf, total bobot sisi yang digandakan di C tidak boleh melebihi 1/2 * W(C).</li>
    <li>Bila melanggar Syarat 2, balik status seluruh sisi di siklus C (yang digandakan dibuang, yang belum digandakan jadi digandakan).</li>
    <li>Perbaikan ini secara ketat memperpendek total rute sambil tetap menjaga semua simpul genap!</li>
    <li>Menjadi cara audit cerdas tanpa mengulang semua pencocokan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi penggandaan sisi R disebut optimal menurut Teorema Kwan (1962) jika dan hanya jika (1) tidak ada sisi berulang &gt;= 2 kali di R, dan (2) untuk setiap siklus C di G, W(R intersect C) &lt;= W(C)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan tukar siklus: jika W(R intersect C) &gt; W(C)/2, ganti R dengan beda simetris R △ C = (R \ C) union (C \ R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus segiempat C berpanjang keliling 20 km (sisi 6, 4, 5, 5), bila hasil coba-coba menggandakan sisi 6 dan 5 (total 11 &gt; 20/2 = 10), tukar ke dua sisi sisanya 4 dan 5 (total 9 &lt;= 10). Hemat 2 km! Latihan: Jika suatu sisi e terpaksa digandakan 2 kali (dilalui 3 kali), apa yang harus dilakukan? Kunci: Hapus kedua duplikatnya sehingga e hanya dilalui 1 kali (derajat kedua ujung tetap sama paritasnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan konseptual dan audit siklus; bukti penuh menggunakan teori matching berbobot minimum (Edmonds-Johnson).</p>
  <h4>Keterkaitan</h4>
  <p>Alat verifikasi kualitas rute di Bab 11 dan Bab 12. Sumber: Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu sisi yang digandakan 2 kali pada lintasan berbeda adalah hal wajar (sebenarnya kedua duplikatnya langsung saling membatalkan!).</p>
  </details>

  <details>
  <summary><h3>E. Menelusuri sirkuit Euler akhir pada multigraf hasil penggandaan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah terakhir CPP: setelah multigraf G' seluruhnya berderajat genap, telusuri satu sirkuit Euler utuh sebagai jadwal jalan tukang pos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan urutan rute lengkap dari kantor pos v_0 kembali ke v_0 pada multigraf G' dan mencocokkan total bobotnya terhadap W(G) + W(R).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambarkan sisi yang digandakan sebagai garis putus-putus atau lengkung kedua.</li>
    <li>Pastikan setiap simpul di G' kini berderajat genap.</li>
    <li>Mulai di depot v_0 dan telusuri sirkuit Euler (jangan memutus jembatan sisa lebih awal — aturan Hierholzer/Fleury dari Buku 20).</li>
    <li>Cek jumlah sisi tertulis tepat sama dengan |E(G)| + |R|.</li>
    <li>Cek jumlah bobot tertulis tepat sama dengan W(G) + W(R).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multigraf eulerisasi G' = (V, E union R) memuat seluruh sisi asli dan salinan sisi terpilih sehingga seluruh simpul berderajat genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit akhir rute CPP: |langkah tertulis| == |E(G)| + |R| dan sum bobot == W(G) + W(R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada segitiga A-B(3), B-C(4), C-A(5) dengan tambahan jalan buntu C-D(2): O = {C, D}, gandakan C-D(2). Total W(G) = 14, W(R) = 2, target 16. Rute dari A: A-B-C-D-C-A (3+4+2+2+5 = 16, 5 sisi = 4 asli + 1 duplikat). Latihan: Mengapa pada rute akhir kita perlu mencoret setiap sisi (termasuk garis putus-putus) saat ditelusuri? Kunci: Untuk memastikan tidak ada sisi asli yang terlewat dan tidak ada duplikat yang terpakai berlebihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma Fleury/Hierholzer lengkap menjadi milik Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan hasil CPP langsung ke rute kerja nyata di Bab 14 dan Bab 18. Sumber: Rosen (2019), §10.5; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung W(G) + W(R) dengan benar tetapi lupa menulis urutan perjalanan aktual dari depot kembali ke depot.</p>
  </details>

  <details>
  <summary><h3>F. Kapan cara tamak (greedy matching) gagal pada CPP</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh nyata ketika langsung memasangkan dua simpul ganjil terdekat justru menghasilkan total biaya lebih mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa seluruh 3 pasangan pada kasus |O| = 4 (atau 15 pada |O| = 6) wajib dibandingkan, bukan sekadar memilih pasangan terdekat dulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Misalkan 4 simpul ganjil A, B, C, D membentuk garis jarak: A - B (2), B - C (1), C - D (2) sehingga AC=3, BD=3, AD=5.</li>
    <li>Cara tamak: ambil B-C (jarak 1, paling murah!), terpaksa sisa A-D (jarak 5) -&gt; total = 1 + 5 = 6!</li>
    <li>Cara optimal: ambil A-B (2) dan C-D (2) -&gt; total = 2 + 2 = 4 (hemat 2 satuan!).</li>
    <li>Kesimpulan: keputusan lokal termurah dapat memaksa pasangan sisa melewati jarak sangat jauh.</li>
    <li>Alasan praktis mengapa enumerasi semua pasangan wajib dilakukan pada latihan manual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan pencocokan tamak terjadi ketika mengambil sisi terpendek terlebih dulu memaksa pasangan sisa memiliki bobot sangat besar sehingga melampaui biaya total solusi optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontra-contoh: BC=1, AB=2, CD=2, AD=5 =&gt; Tamak: BC+AD = 6 &gt; Optimal: AB+CD = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat persimpangan ganjil pada satu jalan lurus A---(2)---B-(1)-C---(2)---D: cara tamak menggandakan B-C(1) lalu terpaksa menggandakan seluruh A-D(5) total 6. Pasangan optimal adalah AB+CD = 2+2 = 4. Latihan: Mengapa pada contoh di atas solusi tamak juga langsung melanggar Teorema Mei-Ko Kwan? Kunci: Karena pada ruas B-C, solusi tamak menyebabkan A-D ikut melewati B-C sehingga B-C digandakan DUA KALI (dilalui 3 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk demonstrasi kegagalan greedy matching pada CPP.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kesalahan umum Bab 11 dan alasan diperlukannya algoritma Edmonds. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasangkan dua simpul ganjil yang paling dekat di gambar tanpa mengecek konsekuensinya pada simpul ganjil sisa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Gagasan pedagang keliling</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan Masalah Pedagang Keliling (Traveling Salesperson Problem / TSP) sebagai optimasi siklus Hamilton berbobot minimum, lengkap dengan formulasi, varian asimetris, dan batas pemakaiannya.</p>

  <details>
  <summary><h3>A. Definisi masalah pedagang keliling (TSP) berbobot</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan TSP sebagai pencarian siklus Hamilton dengan jumlah bobot jarak/waktu/biaya paling kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan input, syarat sah solusi, dan fungsi tujuan dari masalah TSP pada graf lengkap berbobot (K_n, w).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: n kota sebagai simpul dan matriks jarak/biaya antar pasangan kota.</li>
    <li>Solusi sah: urutan tertutup yang mengunjungi setiap kota tepat satu kali lalu kembali ke kota asal.</li>
    <li>Objektif: meminimalkan total bobot seluruh n sisi yang dipilih.</li>
    <li>Berbeda dari CPP: sisi lain yang tidak perlu boleh dilewati begitu saja.</li>
    <li>Aplikasi: distribusi barang, rute teknisi, pengeboran papan sirkuit (PCB), dan pengiriman paket.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf lengkap berbobot (K_n, w) dengan w(e) &gt;= 0, TSP mencari siklus Hamilton C = (v_1, v_2, ..., v_n, v_1) yang meminimalkan W(C) = sum_{i=1}^{n-1} w(v_i, v_{i+1}) + w(v_n, v_1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W*(TSP) = min_{C siklus Hamilton di K_n} sum_{e in C} w(e).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mobil logistik harus mengunjungi 5 toko lalu pulang ke gudang; tidak semua jalan penghubung wajib dilewati, hanya kelima toko itu yang wajib disinggahi tepat sekali dengan total jarak terpendek. Ini adalah model TSP. Latihan: Jika ada n = 6 kota, berapa banyak sisi yang dipakai oleh sebuah solusi TSP? Kunci: Tepat n = 6 sisi (bukan C(6,2) = 15 sisi!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar pemodelan dan optimasi manual ukuran kecil; teori dasar siklus Hamilton menjadi milik Buku 21, sedangkan komputasi berat menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh Bab 4–8, 13, 15, dan 18. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh sisi ke dalam perhitungan biaya atau lupa menjumlahkan sisi penutup pulang ke kota awal.</p>
  </details>

  <details>
  <summary><h3>B. TSP simetris versus asimetris (ATSP)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kasus jarak A-&gt;B sama dengan B-&gt;A dari kasus jalan satu arah atau tanjakan/turunan di mana biaya kedua arah berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali matriks jarak simetris vs tak simetris dan menghitung jumlah kandidat rute pada masing-masing kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetris (STSP): w(u, v) = w(v, u) untuk semua pasangan kota; arah bolak-balik identik.</li>
    <li>Asimetris (ATSP): w(u, v) != w(v, u) karena jalan satu arah, angin, atau tarif berbeda.</li>
    <li>Pada STSP, jumlah kandidat siklus unik adalah (n - 1)!/2.</li>
    <li>Pada ATSP, pembalikan arah mengubah biaya sehingga jumlah kandidat adalah (n - 1)! (dua kali lipat).</li>
    <li>Pengecekan cepat: periksa apakah matriks jarak sama dengan transposnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TSP simetris memenuhi matriks bobot w_{ij} = w_{ji}, sedangkan TSP asimetris memiliki minimal satu pasang kota dengan w_{ij} != w_{ji}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kandidat STSP = (n - 1)!/2; Kandidat ATSP = (n - 1)! (untuk n &gt;= 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiket pesawat kota A ke B bisa Rp600 ribu sedangkan B ke A Rp850 ribu, sehingga rute A-B-C-A berbeda biayanya dengan A-C-B-A (ATSP). Latihan: Untuk n = 4 kota dengan biaya jalan satu arah berbeda, berapa rute unik yang harus dibandingkan? Kunci: (4 - 1)! = 6 rute berarah (bukan 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus utama buku ini adalah STSP; ATSP diperkenalkan untuk kesadaran pemodelan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke perhitungan rute kecil di Bab 5. Sumber: Rosen (2019), §10.6; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan 2 pada soal ATSP sehingga melewatkan arah perjalanan yang lebih murah.</p>
  </details>

  <details>
  <summary><h3>C. TSP metrik dan ketaksamaan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat wajar peta dunia nyata: perjalanan langsung dari A ke C selalu tidak lebih jauh daripada memutar lewat B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ketaksamaan segitiga w(A, C) &lt;= w(A, B) + w(B, C) pada tabel jarak kecil dan memahami manfaatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan segitiga: untuk setiap tiga kota A, B, C berlaku w(A, C) &lt;= w(A, B) + w(B, C).</li>
    <li>Jika berlaku di seluruh graf, TSP disebut TSP metrik (Euclidean di peta adalah contohnya).</li>
    <li>Keunggulan: jalan memutar tidak pernah lebih murah, sehingga rute tak boleh mengunjungi kota dua kali.</li>
    <li>Memungkinkan batas aproksimasi seperti pohon rentang (2x optimal) dan Christofides (1,5x optimal).</li>
    <li>Jika ketaksamaan segitiga dilanggar (misal tarif promo pesawat transit), definisi rute diperlonggar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Instansi TSP memenuhi ketaksamaan segitiga apabila w(u, w) &lt;= w(u, v) + w(v, w) untuk setiap tiga simpul u, v, w in V(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek metrik: tidak ada pasangan (u, w) dengan w(u, w) &gt; w(u, v) + w(v, w).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika AB = 4, BC = 5, dan AC = 12, maka ketaksamaan segitiga DILANGGAR karena 12 &gt; 4 + 5 = 9. Dalam perjalanan nyata, seorang kurir akan melewati A-B-C alih-alih A-C langsung. Latihan: Apakah jarak garis lurus antar 5 titik pada bidang datar selalu memenuhi ketaksamaan segitiga? Kunci: Ya (sifat dasar metrik Euclidean).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan konsep; bukti aproksimasi 1,5x (Christofides) dijelaskan secara konseptual di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan estimasi batas bawah dan kualitas rute di Bab 8 dan Bab 15. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua tabel bobot abstrak otomatis memenuhi ketaksamaan segitiga tanpa memeriksanya.</p>
  </details>

  <details>
  <summary><h3>D. Membaca matriks jarak dan mengonversinya ke graf</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan penerjemahan tabel jarak n x n menjadi daftar sisi terurut untuk mempermudah perhitungan manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca bobot w(u, v) dari matriks jarak, memeriksa simetri dan diagonal nol, lalu menggambar graf berbobotnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagonal utama w(i, i) selalu 0 atau tanda '-'.</li>
    <li>Untuk STSP, cukup baca segitiga atas matriks (sebanyak C(n, 2) sisi).</li>
    <li>Tanda tak hingga (∞) atau '-' di luar diagonal berarti tidak ada jalan langsung.</li>
    <li>Pengurutan sisi dari terkecil ke terbesar langsung membantu heuristik sisi termurah.</li>
    <li>Verifikasi tidak ada salah baris/kolom saat membaca entri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks bobot W berukuran n x n menyimpan nilai W[i][j] = w(v_i, v_j) untuk seluruh pasangan simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah sisi unik matriks simetris lengkap = n(n - 1)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks simetris 4 kota memiliki 6 sisi unik di segitiga atas. Jika W[1][3] = 8, maka W[3][1] juga 8. Latihan: Pada matriks 5 kota, berapa banyak entri di luar diagonal yang bernilai unik bila matriks simetris? Kunci: 5*4/2 = 10 entri.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pembacaan dan konversi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung untuk latihan Bab 13 dan kajian kasus Bab 18. Sumber: Rosen (2019), §10.6; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca baris i kolom j lalu tertukar menyalin bobot untuk simpul lain pada matriks yang padat.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa TSP tergolong jauh lebih sulit dari CPP</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kontras algoritmik: CPP cukup memasangkan simpul ganjil (polinomial), sedangkan TSP tidak punya rumus lokal sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara ringkas perbedaan sifat lokal CPP dan sifat global TSP yang memicu ledakan faktorial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPP mengizinkan pengulangan sisi dan tidak melarang kunjungan ulang simpul.</li>
    <li>TSP melarang keras pengulangan simpul dan menuntut satu siklus tunggal merentang.</li>
    <li>Menghitung semua rute TSP pada K_n membutuhkan pemeriksaan (n-1)!/2 kandidat.</li>
    <li>Pada graf tidak lengkap, sekadar memeriksa apakah ada siklus Hamilton saja sudah sulit.</li>
    <li>Implikasi: buku ini menekankan enumerasi kecil (n &lt;= 5) + heuristik cerdas (n &gt;= 6).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah optimasi polinomial (seperti CPP) dapat diselesaikan eksak dengan efisien untuk graf besar, sedangkan masalah NP-hard (seperti TSP) tidak diketahui punya algoritma polinomial eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan skala: pada n = 20, CPP hanya perlu matching pada &lt;= 20 simpul ganjil, sedangkan TSP memiliki 19!/2 ≈ 6,08 x 10^{16} rute.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 15 kota, memeriksa 14!/2 = 43,6 miliar rute dengan kecepatan 1 juta rute/detik memakan &gt; 12 jam; untuk 25 kota memakan ratusan miliar tahun! Latihan: Jika suatu algoritma membutuhkan pemeriksaan (n-1)!/2 rute, berapa kali lebih lama waktunya saat n naik dari 10 ke 12? Kunci: 10 * 11 = 110 kali lebih lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan konseptual; teori formal kelas kompleksitas P vs NP menjadi milik cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks langsung bagi Bab 5 (rute kecil) dan Bab 6 (batas pencarian). Sumber: Bondy &amp; Murty (1976), Ch. 4; Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka metode penggandaan sisi atau Dijkstra dapat langsung dipakai mencari rute TSP optimal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung rute keliling kecil</h2></summary>
<p><strong>Catatan:</strong> Berlatih menyelesaikan TSP secara eksak pada n = 3, 4, dan 5 kota menggunakan enumerasi penuh (n-1)!/2 serta teknik pencatatan tabel bobot bebas duplikat.</p>

  <details>
  <summary><h3>A. Kasus dasar n = 3 kota (tepat satu siklus unik)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa untuk tiga kota hanya terdapat satu rute keliling tak berarah sehingga tidak ada pilihan optimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi mengapa seluruh urutan 3 kota pada STSP selalu menghasilkan total jarak identik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus (3 - 1)!/2 = 2/2 = 1 siklus unik.</li>
    <li>Keenam permutasi (ABC, ACB, BAC, BCA, CAB, CBA) seluruhnya menggambarkan segitiga yang sama.</li>
    <li>Total jarak selalu w(A,B) + w(B,C) + w(C,A).</li>
    <li>Pengecualian terjadi bila asimetris (ATSP): ada 2 rute berarah berbeda.</li>
    <li>Menjadi titik awal induksi penghitungan rute.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 3 simpul pada K_3 simetris, seluruh siklus Hamilton memiliki himpunan sisi yang identik {AB, BC, CA}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W*(K_3) = w(A,B) + w(B,C) + w(C,A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga kota dengan AB=5, BC=7, CA=9 memiliki rute tunggal A-B-C-A berpanjang 21 km. Latihan: Bila perjalanan asimetris dengan AB=5, BC=7, CA=9 dan BA=6, CB=8, AC=4, rute arah mana yang lebih murah? Kunci: A-B-C-A = 21 km vs A-C-B-A = 4+8+6 = 18 km (A-C-B-A lebih murah).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n = 3 kota.</p>
  <h4>Keterkaitan</h4>
  <p>Titik dasar sebelum enumerasi n = 4 dan n = 5. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari rute alternatif pada K_3 simetris padahal secara struktur hanya ada satu siklus.</p>
  </details>

  <details>
  <summary><h3>B. Enumerasi penuh n = 4 kota (tepat 3 siklus unik)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan daftar baku 3 siklus Hamilton pada K_4 yang wajib diperiksa lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar tepat 3 siklus unik pada K_4, menjumlahkan 4 bobot sisi masing-masing, dan memilih minimum global.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci simpul A di depan dan buang arah kebalikan.</li>
    <li>Daftar baku 3 rute: (1) A-B-C-D-A, (2) A-B-D-C-A, (3) A-C-B-D-A.</li>
    <li>Perhatikan ketiga pasangan diagonal yang dipakai tiap rute (AB+CD, AB+DC, AC+BD).</li>
    <li>Tulis rincian penjumlahan keempat sisi untuk menghindari salah hitung.</li>
    <li>Tentukan apakah terdapat seri (dua rute sama optimal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Enumerasi K_4 mengelompokkan seluruh 4! = 24 permutasi ke dalam 3 kelas siklus tak berarah yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R1 = AB+BC+CD+DA; R2 = AB+BD+DC+CA; R3 = AC+CB+BD+DA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan AB=3, AC=5, AD=7, BC=4, BD=6, CD=2: R1 = 3+4+2+7 = 16; R2 = 3+6+2+5 = 16; R3 = 5+4+6+7 = 22. Terjadi seri optimal antara R1 dan R2 (16 km). Latihan: Jika bobot AD diturunkan dari 7 menjadi 4, rute mana yang menjadi optimal tunggal? Kunci: R1 = 13, R2 = 16, R3 = 19 =&gt; optimal tunggal R1 (13 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n = 4 kota.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4.A dan Bab 4.D. Sumber: Rosen (2019), §10.6; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa dua rute atau menghitung A-B-C-D-A dan A-D-C-B-A sebagai dua rute berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Menata tabel enumerasi n = 5 kota (12 siklus unik)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka urut leksikografis agar tepat 12 siklus unik K_5 diperiksa tanpa ada yang terlewat atau ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun seluruh 12 rute unik K_5 secara sistematis menggunakan aturan posisi kedua &lt; posisi keempat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci kota A di awal: A - x - y - z - w - A.</li>
    <li>Aturan anti-duplikat: wajibkan urutan alfabet x &lt; w (langsung membuang pasangan cermin!).</li>
    <li>Terdapat tepat C(4, 2) = 6 pasangan (x, w), masing-masing memberi 2 pilihan urutan (y, z) -&gt; total 12 rute!</li>
    <li>Tabel rapi dengan kolom: Rute, 5 bobot sisi, Total.</li>
    <li>Bandingkan hasil minimum global dengan heuristik tetangga terdekat di Bab 7.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter kanonik x &lt; w pada A-x-y-z-w-A memetakan tepat satu wakil unik untuk setiap siklus Hamilton tak berarah di K_5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak pasangan (x, w) dengan x &lt; w = C(n-1, 2) = 6; kali (n-3)! = 2 untuk tengah =&gt; 6*2 = 12 siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika x = B dan w = C, maka (y, z) adalah (D, E) dan (E, D), menghasilkan dua rute unik: A-B-D-E-C-A dan A-B-E-D-C-A. Ulangi untuk (B,D), (B,E), (C,D), (C,E), (D,E). Latihan: Mengapa rute A-E-D-B-C-A tidak perlu dimasukkan ke tabel? Kunci: Karena itu adalah cermin tepat dari A-C-B-D-E-A (dan melanggar syarat x &lt; w sebab E &gt; C).</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis secara manual hingga n = 5 (12 siklus); untuk n = 6 (60 siklus) beralih ke pemangkasan/heuristik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani enumerasi penuh ke batas pencarian Bab 6. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyalin satu pasang simpul sehingga menulis 11 atau 13 rute alih-alih tepat 12.</p>
  </details>

  <details>
  <summary><h3>D. Membaca kasus sisi tidak tersedia pada rute keliling kecil</h3></summary>
  <p><strong>Catatan:</strong> Menangani graf tidak lengkap di mana beberapa pasangan kota tidak terhubung jalan langsung sehingga sebagian kandidat gugur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencoret kandidat siklus yang memuat sisi hilang dan menentukan apakah rute optimal masih ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beri tanda silang (X / tidak sah) pada setiap siklus yang memakai sisi tak tersedia.</li>
    <li>Menghapus 1 sisi pada K_4 menyisakan tepat 1 siklus Hamilton (C_4).</li>
    <li>Menghapus 1 sisi pada K_5 menyisakan 12 - 6 = 6 siklus valid.</li>
    <li>Periksa kemungkinan dua rute tersisa memiliki bobot berbeda jauh.</li>
    <li>Jika seluruh kandidat gugur, nyatakan graf tidak Hamiltonian (bukan bobot 0!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf tak lengkap, himpunan kandidat TSP hanyalah sub-himpunan dari siklus K_n yang seluruh sisinya berada di E(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa kandidat bila 1 sisi e hilang dari K_n = (n - 1)!/2 - (n - 2)!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4, jika sisi {A, C} ditutup, hanya tersisa 1 rute valid yaitu A-B-C-D-A (karena A-B-D-C-A dan A-C-B-D-A keduanya membutuhkan sisi {A, C}). Latihan: Jika sisi {B, D} juga ditutup dari K_4 (menyisakan C_4), berapa rute valid yang tersisa? Kunci: Tetap 1 rute (A-B-C-D-A).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemangkasan graf kecil n &lt;= 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan penghitungan H(K_n - e) di Buku 21. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memasukkan rute yang melintasi sisi yang tidak ada dengan menganggap bobotnya 0.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kewajaran dan mencegah salah jumlah pada tabel rute</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan dua teknik kontrol silang agar penjumlahan 12 rute tidak meleset satu angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai cek frekuensi kemunculan tiap sisi pada seluruh tabel enumerasi K_n sebagai kontrol ketepatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada K_4 (3 rute, total 12 sisi), setiap sisi dari 6 sisi muncul tepat 2 kali di tabel.</li>
    <li>Pada K_5 (12 rute, total 60 sisi), setiap sisi dari 10 sisi muncul tepat 6 kali di tabel.</li>
    <li>Akibatnya: jumlah seluruh total jarak di tabel K_5 WAJIB sama dengan 6 * W(K_5).</li>
    <li>Cek ini langsung menangkap salah salin atau salah tambah satu angka!</li>
    <li>Terapkan selalu sesudah menyelesaikan enumerasi K_4 atau K_5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas jumlah bobot enumerasi menyatakan bahwa jumlah bobot seluruh (n-1)!/2 siklus Hamilton di K_n sama dengan (n - 2)! * W(K_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kontrol K_4: sum_{i=1}^{3} W(R_i) == 2 * W(K_4). Kontrol K_5: sum_{i=1}^{12} W(R_i) == 6 * W(K_5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 dengan W(K_4) = 3+5+7+4+6+2 = 27, jumlah ketiga rute di Subbab 5.B adalah 16 + 16 + 22 = 54 = 2 * 27 (terbukti bebas galat!). Latihan: Bila jumlah semua bobot sisi di K_5 adalah 50, berapa seharusnya jumlah seluruh total jarak dari ke-12 siklus di tabel? Kunci: 6 * 50 = 300.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk enumerasi penuh pada graf lengkap simetris K_n.</p>
  <h4>Keterkaitan</h4>
  <p>Alat audit ampuh untuk latihan TSP Bab 13. Sumber: Rosen (2019), §6.3 &amp; §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil tabel benar tanpa memeriksa apakah total seluruh baris sesuai kelipatan W(K_n).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Batas pencarian rute</h2></summary>
<p><strong>Catatan:</strong> Membahas ledakan faktorial jumlah rute TSP, batas bawah sederhana untuk menguji seberapa dekat sebuah solusi ke optimal, dan prinsip pemangkasan cabang.</p>

  <details>
  <summary><h3>A. Ledakan faktorial (n - 1)!/2 saat jumlah kota bertambah</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dengan angka konkret mengapa pencarian menyeluruh tak mungkin dipakai untuk n = 15 atau n = 20 kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak rute TSP hingga n = 12 serta memperkirakan waktu komputasi pada kecepatan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel: n=4 (3), n=5 (12), n=6 (60), n=7 (360), n=8 (2.520), n=10 (181.440), n=12 (19.958.400).</li>
    <li>Setiap tambahan 1 kota mengalikan jumlah rute dengan n.</li>
    <li>Perbandingan visual terhadap pertumbuhan polinomial n^2 dan eksponensial 2^n.</li>
    <li>Alasan fundamental mengapa praktik logistik memakai heuristik (Bab 7) dan batas bawah.</li>
    <li>Kaitan dengan pembatasan waktu nyata pada aplikasi navigasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ledakan kombinatorial (combinatorial explosion) terjadi saat ukuran ruang pencarian tumbuh lebih cepat daripada fungsi polinomial maupun eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_brute(n) = [(n - 1)!/2] * t_per_rute.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan kecepatan evaluasi 1.000 rute/detik: n=8 butuh 2,52 detik; n=10 butuh 3 menit; n=12 butuh 5,5 jam; n=14 butuh &gt; 36 hari! Latihan: Jika sebuah komputer mengevaluasi 10^6 rute/detik, berapa detik dibutuhkan untuk menyelesaikan TSP n = 11 secara penuh? Kunci: 10!/2 = 1.814.400 rute =&gt; sekitar 1,81 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Ilustrasi skala pencarian; analisis kompleksitas formal menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan argumen Bab 4.E dan memotivasi Bab 7 (Pendekatan rute terdekat). Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan kecepatan komputer 2 kali memungkinkan kita menyelesaikan n yang dua kali lebih besar (faktanya bahkan n hanya naik &lt; 1 langkah!).</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah sederhana dari dua sisi termurah tiap simpul</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas bawah cepat (LB) dengan mengamati bahwa setiap siklus Hamilton menggunakan tepat 2 sisi di tiap simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah derajat-2 (LB = 1/2 * sum dua sisi termurah di tiap simpul) dan memakainya untuk menilai kualitas rute.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap simpul v memiliki tepat 2 sisi yang menempel padanya di dalam siklus optimal.</li>
    <li>Jumlah bobot kedua sisi tersebut minimal sama dengan jumlah 2 bobot sisi terkecil di v.</li>
    <li>Menjumlahkan untuk semua simpul menghitung tiap sisi 2 kali -&gt; bagi 2.</li>
    <li>Hasilnya: W*(TSP) &gt;= ceil(1/2 * sum_v (w_1(v) + w_2(v))).</li>
    <li>Jika ada rute layak yang bobotnya tepat sama dengan LB, rute itu DIJAMIN optimal global!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah (lower bound) adalah bilangan LB yang dijamin memenuhi LB &lt;= W*(TSP) bagi seluruh solusi yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB_deg2 = (1/2) * sum_{v in V(G)} (sisi_terkecil_1(v) + sisi_terkecil_2(v)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 (AB=2, BC=3, CD=4, DA=5, AC=6, BD=7): dua sisi terkecil tiap simpul adalah A(2+5=7), B(2+3=5), C(3+4=7), D(4+5=9). Jumlah = 28 =&gt; LB = 28/2 = 14. Karena rute A-B-C-D-A berjarak 14, rute itu TERBUKTI optimal global tanpa memeriksa rute lain! Latihan: Jika LB = 20 dan sebuah heuristik menghasilkan rute 25, berapa persen paling jauh deviasi dari optimal? Kunci: Paling banyak (25 - 20)/20 = 25% di atas optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku sebagai batas bawah; bila hasil &gt; LB belum tentu rute belum optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk membandingkan rute di Bab 8 dan menaksir biaya di Bab 15. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi jumlah bobot dengan 2 sehingga menghasilkan batas bawah yang jauh lebih besar dari bobot rute aktual.</p>
  </details>

  <details>
  <summary><h3>C. Batas bawah memakai pohon rentang minimum (1-tree)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan batas bawah lebih tajam dengan menghapus satu simpul v, mencari MST sisa (rujuk Kruskal/Prim Buku 26), lalu menambah 2 sisi termurah dari v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah penghapusan satu simpul (LB_1tree) pada graf kecil 4–5 simpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghapus 1 simpul v dari siklus Hamilton menyisakan satu jalur merentang pada G - v (yang merupakan pohon rentang!).</li>
    <li>Bobot jalur itu &gt;= bobot pohon rentang minimum MST(G - v).</li>
    <li>Simpul v terhubung ke siklus lewat 2 sisi, bobotnya &gt;= jumlah 2 sisi terkecil dari v.</li>
    <li>Jadi W*(TSP) &gt;= MST(G - v) + w_1(v) + w_2(v).</li>
    <li>Uji untuk beberapa pilihan v lalu ambil nilai LB terbesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur 1-tree (berakar di v) terdiri dari sebuah pohon rentang pada G - v ditambah dua sisi yang menempel pada simpul v.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB_1tree(v) = W(MST(G - v)) + w_1(v) + w_2(v) &lt;= W*(TSP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 (AB=2, BC=3, CD=4, DA=5, AC=6, BD=7), hapus D: MST({A,B,C}) memakai AB(2)+BC(3)=5. Dua sisi terkecil dari D adalah CD(4)+DA(5)=9. Maka LB = 5 + 9 = 14 (cocok tepat dengan optimal!). Latihan: Bila diketahui MST(G - v) = 18 dan dua sisi terkecil dari v adalah 4 dan 7, berapa batas bawah TSP? Kunci: 18 + 4 + 7 = 29.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma Kruskal dan Prim secara rinci menjadi milik Buku 26; di sini MST hanya dipakai sebagai alat bantu batas bawah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 26 (MST) ke penilaian kualitas rute TSP di Bab 8 dan Bab 15. Sumber: Bondy &amp; Murty (1976), Ch. 4; Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah hanya 1 sisi terkecil dari v (itu memberi MST penuh, bukan batas siklus tertutup).</p>
  </details>

  <details>
  <summary><h3>D. Batas atas dari dua kali bobot pohon rentang minimum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jaminan klasik pada TSP metrik bahwa rute keliling yang baik selalu &lt;= 2 * W(MST).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan MST(G) untuk membangun batas atas cepat sekaligus jaminan faktor 2 pada TSP metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bangun pohon rentang minimum MST(G) (Buku 26).</li>
    <li>Gandakan setiap sisi MST sehingga semua simpul genap (total bobot = 2 * W(MST)).</li>
    <li>Telusuri sirkuit Euler dan ambil jalan pintas melewati simpul yang sudah dikunjungi.</li>
    <li>Akibat ketaksamaan segitiga (TSP metrik), jalan pintas tidak pernah memperpanjang rute.</li>
    <li>Hasilnya: W*(TSP) &lt;= 2 * W(MST) (dan selalu ada rute &lt;= 2 * W*(TSP)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas (upper bound) UB menjamin bahwa solusi optimal memenuhi W*(TSP) &lt;= UB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada TSP metrik: W(MST) &lt;= W*(TSP) &lt;= W(rute jalan pintas) &lt;= 2 * W(MST).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu peta kota Euclidean memiliki W(MST) = 12 km, maka dijamin rute TSP optimal terletak di antara 12 km dan 24 km (rentang jepit [12, 24]). Latihan: Apakah jaminan &lt;= 2*W(MST) tetap berlaku jika ketaksamaan segitiga dilanggar? Kunci: Tidak, karena jalan pintas langsung bisa jadi jauh lebih mahal daripada melewati simpul perantara.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk TSP metrik; implementasi penuh algoritma aproksimasi menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 4.C (metrik) dan Bab 16 (algoritme klasik). Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 2 * W(MST) sebagai batas bawah alih-alih batas atas.</p>
  </details>

  <details>
  <summary><h3>E. Prinsip pemangkasan cabang (branch and bound sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menghentikan perluasan rute parsial segera setelah bobot sementaranya melampaui rute terbaik yang sudah ditemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas cabang pencarian manual dengan membandingkan biaya parsial saat ini terhadap rekor sementara (incumbent UB).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan satu rute lengkap terbaik sementara dengan bobot UB (misal dari tetangga terdekat).</li>
    <li>Saat membangun jalur parsial P, hitung bobot sementaranya w(P).</li>
    <li>Jika semua bobot sisi non-negatif dan w(P) &gt;= UB, langsung hentikan cabang P!</li>
    <li>Bisa diperkuat dengan menambah batas bawah sisa: w(P) + LB_sisa &gt;= UB.</li>
    <li>Memangkas banyak cabang buruk tanpa mengorbankan jaminan optimalitas global.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemangkasan batas (bounding) membuang seluruh sub-pohon pencarian yang biaya minimumnya sudah dipastikan tidak dapat mengalahkan solusi terbaik saat ini UB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkas jalur parsial P bila w(P) &gt;= UB (atau lebih ketat: w(P) + min_sisa &gt;= UB).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4, sudah diketahui rute R1 berjarak UB = 14. Saat mencoba jalur parsial A-D(5)-B(7), jumlah sementara sudah 12; sisa 2 sisi ke C dan kembali ke A minimal &gt;= 2+2 = 4 =&gt; total minimal &gt;= 16 &gt; 14. Cabang langsung dipangkas. Latihan: Mengapa syarat semua bobot w(e) &gt;= 0 mutlak diperlukan untuk aturan pangkas w(P) &gt;= UB? Kunci: Jika ada bobot negatif, sisi sisa bisa menurunkan kembali total bobot di bawah UB.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan prinsip manual; versi terprogram menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani enumerasi penuh Bab 5 menuju heuristik Bab 7. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang cabang parsial padahal total bobot sementaranya belum melampaui UB.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pendekatan rute terdekat</h2></summary>
<p><strong>Catatan:</strong> Bab inti enam subbab yang mengupas heuristik praktis untuk TSP: tetangga terdekat (nearest neighbor), multi-start, sisi termurah, penyisipan terdekat, serta perbaikan lokal 2-opt.</p>

  <details>
  <summary><h3>A. Algoritma tetangga terdekat (nearest neighbor)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah demi langkah heuristik tamak paling populer yang selalu memilih kota terdekat berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan algoritma tetangga terdekat dari kota awal v_0 pada matriks jarak 4–6 kota hingga kembali ke v_0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai di kota awal v_0 dan tandai v_0 sudah dikunjungi.</li>
    <li>Di kota sekarang u, pilih kota belum dikunjungi v dengan w(u, v) terkecil.</li>
    <li>Pindah ke v, tandai sudah dikunjungi, dan ulangi sampai seluruh n kota terlewati.</li>
    <li>Tutup rute dengan kembali dari kota terakhir ke v_0.</li>
    <li>Catat aturan seri (tie-breaking): pilih urutan alfabet/indeks terkecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma tetangga terdekat (Nearest Neighbor / NN) membangun siklus Hamilton secara sekuensial dengan meminimalkan bobot satu sisi keluar di setiap langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>v_{k+1} = argmin_{v belum dikunjungi} w(v_k, v); setelah k = n - 1, tutup dengan {v_{n-1}, v_0}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 kota (A,B,C,D) dengan AB=2, AC=6, AD=5, BC=3, BD=7, CD=4: mulai A -&gt; B(2) -&gt; C(3) -&gt; D(4) -&gt; A(5). Total = 14 km. Latihan: Jalankan NN mulai dari C pada graf yang sama. Kunci: C-&gt;B(3)-&gt;A(2)-&gt;D(5)-&gt;C(4) dengan total 14 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Heuristik konstruktif saja; tidak menjamin solusi optimal global.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada perbandingan Bab 8 dan kajian kasus Bab 18. Sumber: Rosen (2019), §10.6; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencoret kota yang sudah dikunjungi sehingga bolak-balik antara dua kota terdekat.</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh kota awal dan strategi multi-start</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana mengganti titik awal dapat menghasilkan rute dengan total jarak jauh lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan NN dari beberapa (atau seluruh) kota awal lalu memilih hasil terbaik (best-of-NN).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NN mulai A dapat terjebak sisi penutup mahal di langkah akhir.</li>
    <li>NN mulai B atau C bisa menemukan rute yang sama sekali berbeda.</li>
    <li>Strategi multi-start: jalankan NN dari seluruh n kota awal, lalu ambil minimumnya.</li>
    <li>Karena siklus simetris boleh diputar, rute terbaik dari C tetap dapat dimulai dari depot A!</li>
    <li>Biaya kerja manual meningkat n kali namun hasil sering jauh lebih mendekati optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Multi-start Nearest Neighbor mengevaluasi n keluaran NN (masing-masing berawal di v_i) lalu memilih siklus dengan bobot terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W_{multi-NN} = min_{i=1..n} W(NN(v_i)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 kota dengan AB=1, BC=1, CD=10, DA=2, AC=3, BD=4: NN dari A memberi A-B(1)-C(1)-D(10)-A(2) = 14. NN dari D memberi D-A(2)-B(1)-C(1)-D(10) = 14. Namun bila AC=2 dan CD=10, coba rute D-A(2)-C(2)-B(1)-D(4) = 9 (jauh lebih murah dari 14!). Latihan: Jika NN terbaik dimulai dari kota C, bolehkah kurir di gudang A tetap memakai siklus tersebut? Kunci: Ya; cukup putar titik berangkat siklus ke A (total bobot tetap sama pada STSP).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk TSP simetris (dan ATSP dengan rotasi konsisten).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan evaluasi rute Bab 8. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik mulai heuristik NN mengunci titik mulai fisik kurir sehingga menolak rute yang lebih pendek dari titik awal lain.</p>
  </details>

  <details>
  <summary><h3>C. Contoh jebakan sisi penutup mahal pada NN</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kelemahan utama pendekatan tamak lokal: langkah-langkah awal tampak murah tetapi terpaksa pulang melalui sisi raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dan mengenali contoh kasus di mana NN menghasilkan rute jauh di atas optimal akibat efek 'terjebak di akhir'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NN tidak memperhitungkan biaya pulang kembali ke kota awal.</li>
    <li>Bila bobot satu sisi sangat besar (misal 100) diletakkan di antara dua kota terakhir, NN terpaksa memakainya.</li>
    <li>Kasus klasik: 4 kota dengan satu sisi bernilai 100 yang dihindari oleh optimal namun dipaksa oleh NN.</li>
    <li>Menjelaskan secara jelas bahwa 'termurah di setiap langkah' != 'termurah secara total'.</li>
    <li>Motivasi langsung untuk memakai metode global sisi termurah (7.D) atau perbaikan 2-opt (7.F).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jebakan myopic (picik) terjadi bila keputusan lokal terbaik memaksa pengambilan sisi sangat mahal pada tahap penutupan siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila rute NN terpaksa memakai sisi penutup w(v_n, v_1) &gt;&gt; rata-rata bobot, curigai adanya rute lebih pendek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 dengan AB=1, BC=1, CD=1, DA=100, AC=2, BD=2: NN dari A memilih A-B(1)-C(1)-D(1)-A(100) = 103! Padahal rute A-B(1)-D(2)-C(1)-A(2) hanya berjarak 6! Latihan: Mengapa NN mengambil jalur 103 pada contoh di atas? Kunci: Karena NN tidak melihat biaya sisi penutup DA=100 saat memilih dari C ke D.</p>
  <h4>Batas Cakupan</h4>
  <p>Ilustrasi kelemahan heuristik lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kesalahan umum Bab 11 dan perbaikan 2-opt Bab 7.F. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa NN selalu menghasilkan rute dalam rentang 10% dari optimal (bahkan pada graf umum deviasinya bisa tak terbatas!).</p>
  </details>

  <details>
  <summary><h3>D. Heuristik sisi termurah (sorted edges / cheapest link)</h3></summary>
  <p><strong>Catatan:</strong> Memilih sisi secara global dari yang terkecil sambil menjaga aturan derajat &lt;= 2 dan melarang sub-siklus prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan heuristik sisi termurah pada tabel sisi terurut dan membandingkannya dengan NN.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan seluruh sisi dari bobot terkecil ke terbesar.</li>
    <li>Ambil sisi e jika: (1) kedua ujungnya masih memiliki derajat &lt; 2 di H, dan (2) menambah e tidak menutup sub-siklus panjang &lt; n.</li>
    <li>Hentikan tepat setelah terkumpul n sisi (membentuk satu siklus lengkap).</li>
    <li>Tidak bergantung pada pilihan kota awal (sifat global).</li>
    <li>Sering menghindari jebakan sisi penutup mahal yang menimpa NN.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma sisi termurah (Sorted Edges) membangun siklus Hamilton secara global dengan memasukkan sisi berurutan menaik yang memenuhi kendala faktor-2 terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan terima sisi e={u,v}: deg_H(u) &lt; 2, deg_H(v) &lt; 2, dan (tidak membuat siklus k &lt; n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 di Subbab 7.C (AB=1, BC=1, CD=1, AC=2, BD=2, DA=100): ambil AB(1), BC(1), CD(1). Selanjutnya AC(2) ditolak (membentuk sub-siklus segitiga A-B-C-A), dan BD(2) ditolak (membuat deg(B) = 3). Maka metode ini terpaksa mengambil DA(100) — menunjukkan bahkan sorted edges pun tidak selalu optimal (total 103 vs optimal 6). Latihan: Jika ada 5 kota dan 4 sisi terpilih adalah AB, BC, CD, DE, sisi mana yang wajib diambil terakhir? Kunci: Sisi penutup EA (satu-satunya pasangan dua simpul berderajat 1 tersisa).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya heuristik cepat; tidak menjamin optimalitas global.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari prinsip faktor-2 Buku 21 dan pembanding utama Bab 8. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima sisi yang membuat salah satu simpul memiliki derajat 3.</p>
  </details>

  <details>
  <summary><h3>E. Heuristik penyisipan terdekat (nearest insertion)</h3></summary>
  <p><strong>Catatan:</strong> Membangun siklus mulai dari segitiga kecil lalu menyisipkan kota tersisa satu per satu di posisi dengan tambahan jarak terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan penyisipan satu kota r ke antara dua kota berurutan {u, v} dengan menghitung tambahan biaya Delta = w(u,r) + w(r,v) - w(u,v).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari sub-siklus 2 atau 3 kota (misal segitiga dari 3 kota terdekat).</li>
    <li>Pilih kota r belum masuk yang terdekat ke salah satu kota di sub-siklus.</li>
    <li>Untuk setiap sisi {u, v} pada sub-siklus, hitung biaya sisip Delta(u, r, v) = w(u,r) + w(r,v) - w(u,v).</li>
    <li>Ganti sisi {u, v} dengan dua sisi {u, r} dan {r, v} pada posisi yang memberi Delta terkecil.</li>
    <li>Ulangi hingga semua n kota berada di dalam siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya penyisipan simpul r pada sisi {u, v} adalah pertambahan bersih panjang siklus: Delta(u, r, v) = w(u, r) + w(r, v) - w(u, v).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisi terbaik dipilih oleh argmin_{{u,v} in C} [w(u, r) + w(r, v) - w(u, v)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sub-siklus A-B-C-A dengan AB=4, BC=5, CA=6. Akan disisipkan D dengan DA=3, DB=2, DC=7. Sisip di AB: 3+2-4 = +1; di BC: 2+7-5 = +4; di CA: 7+3-6 = +4. Pilih AB =&gt; rute baru A-D-B-C-A (panjang 15 + 1 = 16). Latihan: Mengapa biaya sisip pada TSP metrik tidak pernah negatif? Kunci: Karena w(u, r) + w(r, v) &gt;= w(u, v) menurut ketaksamaan segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n kecil manual; kualitas pada TSP metrik umumnya sangat baik (&lt;= 2x optimal).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan evaluasi rute Bab 8. Sumber: Bondy &amp; Murty (1976), Ch. 4; Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan bobot sisi lama w(u, v) yang diputus saat menghitung tambahan jarak.</p>
  </details>

  <details>
  <summary><h3>F. Perbaikan lokal 2-opt untuk memangkas silangan rute</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki keluaran NN atau sisi termurah dengan menukar dua sisi tak berdekatan apabila total bobot berkurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan iterasi 2-opt pada satu siklus Hamilton hingga tercapai rute bebas perbaikan 2-opt (2-optimal).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil dua sisi tak berdekatan {a, b} dan {c, d} pada siklus saat ini.</li>
    <li>Hitung selisih Delta = [w(a, c) + w(b, d)] - [w(a, b) + w(c, d)].</li>
    <li>Jika Delta &lt; 0, lakukan penukaran dan balik arah segmen jalur di antara b dan c.</li>
    <li>Jika tidak ada lagi pasangan dengan Delta &lt; 0, rute disebut 2-optimal.</li>
    <li>Peningkatan sangat ampuh pada peta Euclidean (menghilangkan semua persilangan garis!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi 2-opt adalah pencarian lokal yang memutus dua sisi non-adjasen dan menyambungkannya ulang secara unik agar tetap membentuk satu siklus tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar jika w(a, c) + w(b, d) &lt; w(a, b) + w(c, d); panjang baru = panjang lama + Delta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rute A-B(1)-C(1)-D(1)-A(100) = 103 (jebakan NN di Bab 7.C!), pilih sisi {B, C}(1) dan {D, A}(100). Tukar menjadi {B, D}(2) dan {C, A}(2): Delta = (2+2) - (1+100) = -97! Rute baru (dengan segmen C-D dibalik) menjadi A-B-D-C-A dengan panjang 103 - 97 = 6 (langsung optimal!). Latihan: Apa tanda visual paling mudah di peta Euclidean bahwa suatu rute belum 2-optimal? Kunci: Ada dua ruas jalan yang saling bersilangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencapai optimum lokal (belum tentu global pada kasus umum).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke perbaikan rute di Bab 8 dan Bab 18. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung ulang menjadi {a, d} dan {b, c} tanpa membalik segmen sehingga terbentuk dua siklus terpisah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Membandingkan rute</h2></summary>
<p><strong>Catatan:</strong> Membandingkan keluaran enumerasi penuh, NN, multi-start NN, sisi termurah, dan 2-opt memakai selisih mutlak, persentase galat terhadap batas bawah/optimal, serta trade-off kecepatan.</p>

  <details>
  <summary><h3>A. Menghitung galat mutlak dan persentase terhadap optimal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ukuran kuantitatif objektif untuk menilai seberapa bagus suatu rute heuristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih mutlak (W - W*), rasio aproksimasi (W / W*), dan persentase kelebihan biaya ((W - W*)/W* * 100%).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat mutlak: E = W_heuristik - W* (selalu &gt;= 0).</li>
    <li>Persentase galat relatif: %E = (W_heuristik - W*) / W* * 100%.</li>
    <li>Rasio aproksimasi: rho = W_heuristik / W* (nilai 1,00 berarti tepat optimal).</li>
    <li>Bila W* belum diketahui, gunakan batas bawah LB sebagai pengganti pesimistis.</li>
    <li>Menghitung celah optimalitas (optimality gap): (UB - LB) / LB * 100%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah optimalitas (optimality gap) mengukur batas atas persentase selisih antara rute terbaik ditemukan (UB) dan batas bawah terbukti (LB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gap &lt;= (UB - LB) / LB * 100%; jika UB = LB, maka gap = 0% (terbukti optimal!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila rute optimal W* = 20 km dan NN menghasilkan 23 km, maka galat mutlak 3 km, persentase galat = 3/20 * 100% = 15%, dan rasio = 1,15. Latihan: Jika LB = 40 dan rute terbaik hasil 2-opt adalah 44, berapa batas atas persentase kelebihannya dari optimal? Kunci: (44 - 40)/40 * 100% = 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk evaluasi kuantitatif solusi berbobot positif.</p>
  <h4>Keterkaitan</h4>
  <p>Alat ukur utama untuk Bab 13, 15, dan 18. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih (W - W*) dengan W_heuristik alih-alih W* (atau LB) sehingga merendahkan nilai galat.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan langsung NN versus sisi termurah pada graf yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel berdampingan untuk menunjukkan bahwa tidak ada satu heuristik yang selalu menang di semua peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan kedua heuristik pada satu matriks jarak 5 kota lalu menyimpulkan pemenang beserta selisih persennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat rute dan bobot total NN dari tiap titik awal.</li>
    <li>Catat rute dan bobot total sisi termurah.</li>
    <li>Bandingkan keduanya terhadap optimal sejati (atau LB).</li>
    <li>Catat kasus ketika NN menang dan kasus ketika sisi termurah menang.</li>
    <li>Rekomendasi praktis: selalu jalankan lebih dari satu heuristik bila waktunya singkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan lintas-heuristik menguji beberapa metode berbeda pada instansi graf yang identik guna memilih solusi UB terendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>UB_gabungan = min { W(multi-NN), W(sisi termurah), W(penyisipan) }.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pada suatu peta 5 kota, NN memberi 38 km, sisi termurah memberi 34 km, dan penyisipan memberi 35 km, maka solusi awal terbaik adalah 34 km (hemat 4 km dari NN). Latihan: Mengapa menjalankan tiga heuristik cepat sekaligus lebih aman daripada mengandalkan satu? Kunci: Karena masing-masing memiliki pola jebakan berbeda sehingga nilai minimum ketiganya menekan risiko rute buruk.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perbandingan empiris manual graf kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh metode Bab 7. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi dari satu contoh soal bahwa satu heuristik pasti selalu lebih baik dari yang lain.</p>
  </details>

  <details>
  <summary><h3>C. Dampak 2-opt terhadap kualitas rute heuristik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur persentase penurunan jarak sesudah perbaikan 2-opt diterapkan pada hasil NN maupun sisi termurah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan bobot sebelum dan sesudah 2-opt serta menghitung persentase penghematan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung persentase penghematan = (W_awal - W_2opt) / W_awal * 100%.</li>
    <li>2-opt tidak pernah memperburuk bobot rute (monoton turun atau tetap).</li>
    <li>Penghematan terbesar biasanya terjadi pada keluaran NN yang memiliki sisi penutup mahal.</li>
    <li>Bila rute awal sudah 2-optimal, perubahan = 0%.</li>
    <li>Strategi populer: multi-start NN + 2-opt.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan pasca-optimasi mengukur reduksi biaya yang dihasilkan tahap pencarian lokal 2-opt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hemat(%) = (W_sebelum - W_sesudah) / W_sebelum * 100% &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila NN menghasilkan 50 km dan 2-opt memangkas dua silangan menjadi 42 km, penghematannya adalah 8/50 * 100% = 16%. Latihan: Jika rute hasil 2-opt sudah sama dengan batas bawah LB = 42 km, masih perlukah kita mencari perbaikan 3-opt? Kunci: Tidak perlu; rute sudah terbukti optimal global.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perbaikan 2-opt manual.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.F dan Bab 8.A. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan memakai penyebut W_sesudah alih-alih W_sebelum.</p>
  </details>

  <details>
  <summary><h3>D. Memilih metode berdasarkan ukuran masalah n</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan praktis pemilihan algoritma sesuai jumlah kota n dan ketersediaan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pendekatan paling tepat untuk n = 4, n = 8, n = 20, hingga n = 100.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>n &lt;= 5: enumerasi penuh (pasti optimal, cepat secara manual).</li>
    <li>6 &lt;= n &lt;= 10: branch-and-bound sederhana atau multi-start NN + 2-opt + cek LB.</li>
    <li>11 &lt;= n &lt;= 50: heuristik + 2-opt / penyisipan dengan bantuan komputer.</li>
    <li>n &gt; 50: metaheuristik atau pemecah khusus TSP (ranah Ilmu Komputer).</li>
    <li>Bandingkan trade-off waktu kerja terhadap kepastian optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off waktu-kualitas mempertimbangkan biaya komputasi/kerja manual dibandingkan dekatnya hasil ke solusi optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n &lt;= 5 =&gt; eksak manual; n &gt;= 6 =&gt; heuristik + 2-opt + evaluasi LB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pengiriman ke 4 toko terdekat, enumerasi 3 rute memastikan hasil optimal dalam 1 menit; untuk 25 toko, memakai multi-start NN + 2-opt dengan komputer jauh lebih masuk akal daripada memeriksa 10^{23} rute. Latihan: Metode manual mana yang paling cocok untuk 5 kota jika wajib dijamin optimal? Kunci: Enumerasi penuh 12 siklus unik (Bab 5.C) lengkap dengan cek 6 * W(K_5).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan praktis umum tanpa benchmark perangkat keras spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 6.A dan Bab 16. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba enumerasi manual untuk n = 7 (360 rute) atau puas dengan satu kali NN untuk n = 4.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan stabilitas rute terhadap perubahan satu bobot</h3></summary>
  <p><strong>Catatan:</strong> Menguji sensitivitas rute pemenang bila satu ruas jalan macet (bobotnya naik) atau mendapat jalan pintas (bobotnya turun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa besar kenaikan bobot satu sisi sebelum rute pemenang berpindah ke rute peringkat kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil selisih Delta = W(rute_2) - W(rute_1).</li>
    <li>Jika sisi e hanya dipakai di rute_1, rute_1 tetap menang selama kenaikan w(e) &lt;= Delta.</li>
    <li>Jika sisi e dipakai di kedua rute, kenaikan w(e) tidak mengubah pemenang!</li>
    <li>Penting dalam perencanaan nyata ketika lalu lintas berubah harian.</li>
    <li>Konsep ini merupakan analisis sensitivitas diskrit paling sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin ketahanan rute pemenang terhadap suatu sisi e adalah kenaikan maksimum Delta w(e) yang masih mempertahankan keoptimalannya terhadap kandidat alternatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila e in R1 \ R2, maka R1 tetap &lt;= R2 selama w'(e) &lt;= w(e) + (W(R2) - W(R1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute optimal R1 = 30 km, alternatif terbaik R2 = 34 km. Jika sebuah sisi yang hanya ada di R1 macet sehingga panjang efektifnya naik 5 km, R1 naik jadi 35 km dan R2 (34 km) mengambil alih! Latihan: Jika sisi yang macet (+10 km) ternyata dilewati oleh R1 maupun R2, siapa pemenangnya? Kunci: Tetap R1 (keduanya sama-sama naik 10 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perubahan satu bobot sisi tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis langsung untuk kajian kasus kurir Bab 18. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan bobot sisi mana pun selalu menggeser urutan peringkat seluruh rute.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tukang pos pada peta nyata</h2></summary>
<p><strong>Catatan:</strong> Mengadaptasi model teoritis CPP ke realitas peta kota: blok perumahan, jalan buntu, gang sempit, jalan satu arah (CPP berarah secara konseptual), serta pemecahan zona.</p>

  <details>
  <summary><h3>A. Membaca blok perumahan dan kisi jalan sebagai graf</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi denah blok kota berbentuk kisi segiempat m x n menjadi graf lengkap dengan derajat sudut, tepi, dan tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi simpul ganjil secara instan pada peta blok kisi m x n (hanya simpul tepi bukan sudut!).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul sudut memiliki derajat 2 (genap — tidak masuk O(G)).</li>
    <li>Simpul tepi (bukan sudut) memiliki derajat 3 (GANJIL — seluruhnya masuk O(G)!).</li>
    <li>Simpul persimpangan dalam (interior) memiliki derajat 4 (genap — tidak masuk O(G)).</li>
    <li>Jumlah simpul ganjil pada kisi blok m x n (m, n &gt;= 2) adalah 2(m - 2) + 2(n - 2).</li>
    <li>Pengenalan pola ini langsung mempercepat eulerisasi blok kota!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf blok kota adalah kisi m x n dengan m baris persimpangan dan n kolom persimpangan di mana jalan horizontal dan vertikal seluruhnya dua arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak simpul ganjil pada kisi m x n (m, n &gt;= 2): |O| = 2(m + n - 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta blok 3 x 4 (12 persimpangan): 4 sudut (deg 2), 2 persimpangan dalam (deg 4), dan 2(3+4-4) = 6 simpul tepi (deg 3, ganjil). Latihan: Berapa banyak simpul ganjil pada blok kisi 2 x 2 (satu blok tunggal)? Kunci: 2(2+2-4) = 0 (langsung Eulerian!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kisi jalan seragam dua arah tanpa jalan buntu.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.B dan Bab 3 pada peta kota. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung simpul sudut (derajat 2) atau persimpangan 4-arah (derajat 4) sebagai simpul ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Menangani gang buntu dan putaran balik kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ujung jalan buntu yang memaksa petugas masuk lalu putar balik keluar lewat ruas yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong beban gang buntu di awal perhitungan dengan menggandakannya lebih dulu sebelum mencari pasangan sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap gang buntu menghasilkan simpul daun berderajat 1.</li>
    <li>Gang buntu selalu berupa jembatan sehingga wajib dilalui tepat 2 kali.</li>
    <li>Trik reduksi: gandakan gang buntu, hapus ujung daun dari O(G), catat biayanya di W(R_buntu).</li>
    <li>Derajat persimpangan induk bertambah +1 (menjadi genap!), lalu hitung ulang sisa O(G).</li>
    <li>Memperkecil drastis jumlah pasangan yang perlu dicek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi gang buntu memindahkan seluruh sisi daun yang wajib diulang ke dalam biaya tetap W(R_buntu) sebelum matching pada sisa jaringan dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(CPP) = W(G) + W(R_buntu) + W(matching sisa O').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika persimpangan A (derajat 3) punya satu gang buntu A-E sepanjang 120 m, gandakan A-E (+120 m). Kini deg(E)=2 (genap) dan deg(A)=4 (genap) — kedua simpul sekaligus hilang dari O(G)! Latihan: Jika satu persimpangan B (derajat 4) punya dua gang buntu masing-masing 80 m, berapa biaya wajib tambahan? Kunci: 80 + 80 = 160 m, dan paritas deg(B) tetap genap (4 + 2 = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rute tertutup; tidak mencakup larangan putar balik truk besar.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.E. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus gang buntu dari gambar dan lupa menjumlahkan panjangnya baik di W(G) maupun di W(R).</p>
  </details>

  <details>
  <summary><h3>C. Dampak jalan satu arah (konsep CPP berarah)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas aturan derajat-masuk = derajat-keluar pada jalan satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ketidakseimbangan pada jalan satu arah (deg_in != deg_out) dari simpul ganjil pada jalan dua arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada jalan satu arah, syarat Euler berarah adalah deg_in(v) = deg_out(v) untuk tiap simpul.</li>
    <li>Simpul surplus memiliki deg_out &gt; deg_in; simpul defisit memiliki deg_in &gt; deg_out.</li>
    <li>Jumlah total surplus selalu sama dengan jumlah total defisit.</li>
    <li>Pengulangan dilakukan dengan mengirim lintasan berarah terpendek dari simpul defisit ke simpul surplus.</li>
    <li>Syarat mutlak: graf berarah harus terhubung kuat (strongly connected).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada digraf terhubung kuat D = (V, A), ketidakseimbangan simpul adalah b(v) = deg_in(v) - deg_out(v). CPP berarah mengulang lintasan berarah agar seluruh b(v) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{b(v) &gt; 0} b(v) == sum_{b(v) &lt; 0} |b(v)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika persimpangan A punya 2 jalan masuk &amp; 1 keluar (b = +1) dan B punya 1 jalan masuk &amp; 2 keluar (b = -1), ulangi lintasan berarah terpendek dari B ke A agar keduanya seimbang (2 masuk, 2 keluar). Latihan: Mengapa pada jalan satu arah kita tidak boleh mengulang jalan dari A ke B melawan arah panah? Kunci: Karena aturan lalu lintas satu arah melarang melintas berlawanan arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual saja; metode aliran biaya minimum untuk CPP berarah besar menjadi milik Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani peta kota nyata menuju konsep jaringan berarah di Buku 31. Sumber: Bondy &amp; Murty (1976), Ch. 4; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung derajat total (in + out) genap pada jalan satu arah padahal syaratnya adalah in == out.</p>
  </details>

  <details>
  <summary><h3>D. Membagi peta besar menjadi beberapa zona kerja kurir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi praktis membagi kota besar menjadi dua atau tiga klaster jalan agar beban tiap petugas seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi graf jaringan menjadi dua zona kecil, menghitung biaya rute tiap zona, dan menjumlahkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu petugas menangani seluruh kota bisa melebihi jam kerja harian.</li>
    <li>Pemisahan di sepanjang jembatan/sungai meminimalkan tumpang tindih rute antar zona.</li>
    <li>Setiap zona menyelesaikan CPP-nya sendiri mulai dan kembali ke depot atau titik serah.</li>
    <li>Bandingkan keseimbangan beban kerja (km dan waktu) antar petugas.</li>
    <li>Total jarak gabungan dua zona mungkin sedikit lebih besar dari 1 rute tunggal karena perjalanan menuju/pulang dari depot.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi zona (sectorization) membagi himpunan sisi wajib E(G) menjadi k sub-himpunan saling lepas E_1, ..., E_k dengan beban kerja relatif seimbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban total k petugas = sum_{i=1}^{k} CPP(G_i); rasio keseimbangan = max(beban) / min(beban).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 1 wilayah besar memiliki W(G) = 32 km dan dibagi menjadi Zona Barat (15 km + ulang 2 km = 17 km) serta Zona Timur (17 km + ulang 1 km = 18 km), beban kedua petugas sangat seimbang (17 vs 18 km). Latihan: Sebutkan keuntungan utama membagi wilayah tepat pada satu jembatan penghubung tunggal. Kunci: Tidak ada petugas yang perlu bolak-balik menyeberangi jembatan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya strategi pembagian manual sederhana; optimasi armada berkapasitas besar (CARP) berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis di soal cerita rute sampah Bab 14. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan satu ruas jalan perbatasan ke kedua zona sekaligus sehingga disapu/diantar dua kali tanpa perlu.</p>
  </details>

  <details>
  <summary><h3>E. Menangani ruas jalan yang boleh dilewati tanpa wajib dilayani</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gagasan Rural Postman Problem (RPP): hanya sebagian ruas jalan yang wajib dilayani, ruas penghubung lain opsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ruas wajib (harus dilalui &gt;= 1 kali) dari ruas penghubung bebas (boleh 0 kali, boleh dipakai sebagai jalan pintas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Misal tukang pos hanya melayani perumahan (wajib) namun boleh melintasi jalan raya penghubung (bebas).</li>
    <li>Ruas bebas hanya dimasukkan jika memperpendek lintasan antar simpul ganjil atau menghubungkan blok terpisah.</li>
    <li>Jika semua ruas wajib terhubung dan sudah genap -&gt; selesai tanpa ruas bebas.</li>
    <li>Bila ada dua klaster wajib terpisah -&gt; wajib tambah ruas penghubung terpendek di antara keduanya.</li>
    <li>Menghindari pengulangan yang tidak perlu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Tukang Pos Pedesaan (Rural Postman Problem / RPP) mencari jalan tertutup terpendek yang melewati seluruh sisi wajib R subset E(G) dengan izin memakai sisi bebas E(G) \ R sebagai penghubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(RPP) = W(R) + W(sisi penghubung/duplikat terpilih).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua komplek perumahan (masing-masing Eulerian, panjang 4 km dan 5 km) dihubungkan jalan bebas sepanjang 2 km. Jalan bebas harus dilalui pergi-pulang untuk menghubungkan keduanya =&gt; total 4 + 5 + 2*2 = 13 km. Latihan: Jika ada satu ruas jalan raya bebas sepanjang 1 km yang bisa memotong jarak antar dua simpul ganjil dari 3 km menjadi 1 km, apakah boleh digunakan? Kunci: Ya, dalam model RPP ruas bebas itu sangat dianjurkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan konsep; varian RPP umum tergolong sulit (NP-hard).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan gabungan dua masalah di Bab 17. Sumber: Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung bobot jalan bebas yang tidak dipakai ke dalam W(G) wajib.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel kasus masalah klasik</h2></summary>
<p><strong>Catatan:</strong> Merangkum perbandingan lengkap CPP versus TSP, ciri tiap metode, batas cakupan algoritma pendukung, serta rumus cepat pada keluarga graf klasik.</p>

  <details>
  <summary><h3>A. Tabel perbandingan inti: Tukang Pos (CPP) vs Pedagang Keliling (TSP)</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan 7 dimensi pembeda agar tidak pernah tertukar saat membaca soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan CPP dan TSP dari objek wajib, izin pengulangan, struktur solusi, kesulitan, dan contoh nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek wajib: CPP = semua SISI; TSP = semua SIMPUL.</li>
    <li>Izin ulang simpul: CPP = Boleh; TSP = Dilarang (kecuali tutup awal-akhir).</li>
    <li>Izin lewati sisi: CPP = Dilarang (min 1x); TSP = Boleh.</li>
    <li>Kaitan teori dasar: CPP -&gt; Euler (Buku 20); TSP -&gt; Hamilton (Buku 21).</li>
    <li>Tingkat kesulitan: CPP = Polinomial (eksak cepat); TSP = NP-hard (heuristik untuk n besar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan klasik merangkum perbedaan struktural dan algoritmik antara arc routing (CPP) dan node routing (TSP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: 'melewati semua jalan' =&gt; CPP; 'mengunjungi semua kota/titik' =&gt; TSP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Petugas PLN memeriksa gardu di 10 kelurahan -&gt; TSP. Petugas PLN mengecek seluruh kabel sepanjang 25 ruas jalan -&gt; CPP. Latihan: Tentukan jenis masalah untuk truk pemadam yang menyemprot seluruh ruas jalan hutan -&gt; CPP atau TSP? Kunci: CPP (semua ruas jalan harus dilewati).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk model standar tak berarah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1 dan Bab 4. Sumber: Rosen (2019), §10.5-10.6; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa kedua masalah sama-sama tidak dapat diselesaikan secara polinomial.</p>
  </details>

  <details>
  <summary><h3>B. Tabel kasus CPP pada graf khusus (Eulerian, pohon, K_n, kisi)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus langsung panjang rute CPP minimum tanpa perlu matching panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan hasil CPP langsung untuk graf Eulerian, pohon T, K_{2k}, K_{2k+1}, dan blok kisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf Eulerian (0 simpul ganjil): panjang = W(G).</li>
    <li>Graf pohon T (semua sisi jembatan): panjang = 2 * W(T).</li>
    <li>Graf lengkap ganjil K_{2k+1} (semua derajat genap 2k): panjang = W(G).</li>
    <li>Graf lengkap genap K_{2k} (semua 2k simpul ganjil): ulang k sisi matching minimum.</li>
    <li>Blok kisi 2 x 2 (semua sudut derajat 2): panjang = W(G).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar rumus cepat CPP untuk keluarga graf beraturan yang sering muncul dalam latihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>CPP(Eulerian) = W(G); CPP(Pohon) = 2*W(T); CPP(K_4, tak berbobot) = 6 + 2 = 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_5 tak berbobot (10 sisi, semua derajat 4 genap), CPP = 10. Pada K_4 tak berbobot (6 sisi, semua derajat 3 ganjil), CPP = 6 + 2 = 8. Latihan: Pada graf K_6 tak berbobot (15 sisi, semua 6 simpul berderajat 5 ganjil), berapa panjang rute CPP minimum? Kunci: Pasangkan 6 simpul menjadi 3 pasang langsung jarak 1 =&gt; 15 + 3 = 18 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus cepat K_{2k} berlaku langsung bila bobot seragam = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 2 dan Bab 3. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai CPP = W(G) untuk K_6 karena keliru mengira graf lengkap selalu Eulerian.</p>
  </details>

  <details>
  <summary><h3>C. Tabel jumlah pasangan CPP dan jumlah rute TSP menurut n</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju pertumbuhan ruang enumerasi pasangan CPP ((2p-1)!!) terhadap siklus TSP ((n-1)!/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan tabel referensi skala kecil untuk menaksir beban kerja manual sebelum memulai perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPP untuk |O| = 2p: p=1 -&gt; 1; p=2 -&gt; 3; p=3 -&gt; 15; p=4 -&gt; 105; p=5 -&gt; 945.</li>
    <li>TSP untuk n kota: n=3 -&gt; 1; n=4 -&gt; 3; n=5 -&gt; 12; n=6 -&gt; 60; n=7 -&gt; 360; n=8 -&gt; 2.520.</li>
    <li>Pada n = 4 (K_4): kebetulan sama-sama 3.</li>
    <li>Saat ukuran naik, TSP jauh melampaui CPP (bahkan CPP punya algoritma Edmonds polinomial!).</li>
    <li>Acuan praktis batas hitung manual di kertas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel skala enumerasi mencatat banyaknya konfigurasi kandidat manual sebagai fungsi parameter ukuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>CPP(|O|=2p) = (2p - 1)!!; TSP(n) = (n - 1)!/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan 6 simpul ganjil (p=3), masih hanya 15 pasangan CPP yang perlu dicek; sebaliknya untuk 6 kota TSP, sudah ada 60 siklus. Latihan: Bila |O| = 10 simpul ganjil (p=5), berapa banyak pasangan sempurna yang ada? Kunci: 9*7*5*3*1 = 945 pasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perencanaan enumerasi manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 2.C dan Bab 6.A. Sumber: Rosen (2019), §10.6; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus (2p-1)!! dengan (n-1)!/2 saat soal menanyakan jumlah pasangan matching CPP.</p>
  </details>

  <details>
  <summary><h3>D. Tabel perbandingan empat metode TSP (Enumerasi, NN, Sisi Termurah, 2-opt)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelebihan, kelemahan, jaminan optimalitas, dan cocoknya pemakaian tiap metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi metode TSP terbaik sesuai syarat soal (wajib optimal vs cukup cepat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enumerasi penuh: pasti optimal, sangat lambat (n &lt;= 5 manual).</li>
    <li>Tetangga terdekat (NN): sangat cepat, bisa jebakan sisi penutup mahal.</li>
    <li>Sisi termurah (Sorted Edges): global cepat, tak tergantung kota awal, perlu cek sub-siklus.</li>
    <li>Penyisipan terdekat: bagus untuk TSP metrik, butuh hitung Delta sisip.</li>
    <li>2-opt: perbaikan lokal pasca-heuristik, hapus semua silangan peta.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kapabilitas metode memetakan sifat algoritma TSP ke skenario penggunaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekomendasi standar: n &lt;= 5 =&gt; Enumerasi; n &gt;= 6 =&gt; (NN / Sisi Termurah) + 2-opt + cek LB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila soal meminta 'rute optimal terbukti pada 4 kota', pilih Enumerasi penuh. Bila meminta 'pendekatan cepat pada 8 kota', pilih NN/Sisi Termurah lalu perbaiki dengan 2-opt. Latihan: Metode mana yang TIDAK mungkin memperburuk bobot rute yang sudah ada? Kunci: 2-opt (hanya menerima tukar bila Delta &lt; 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya metode yang diajarkan di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 5, 7, dan 8. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil NN tanpa menyertakan catatan bahwa hasilnya adalah pendekatan heuristik, bukan jaminan optimal.</p>
  </details>

  <details>
  <summary><h3>E. Tabel alat bantu lintas-buku (Buku 20, 21, 26, 27, 28, 30, 31)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peta keterhubungan dan batas cakupan seluruh rumpun teori graf dan pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami buku mana yang menangani algoritma pendukung yang dipakai di Buku 29.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 20: dasar sirkuit Euler dan aturan Fleury/Hierholzer.</li>
    <li>Buku 21: dasar jalur dan siklus Hamilton (Dirac/Ore).</li>
    <li>Buku 26: MST (Kruskal &amp; Prim) untuk batas bawah/atas TSP.</li>
    <li>Buku 27: Dijkstra untuk mencari lintasan terpendek antar simpul ganjil CPP.</li>
    <li>Buku 28: BFS/DFS; Buku 30: kecocokan maksimum; Buku 31: aliran jaringan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta batas cakupan lintas-buku menjaga agar setiap topik dibahas mendalam tepat di buku pemiliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>CPP pakai Buku 20 + 27 (+ 30 untuk matching besar); TSP pakai Buku 21 + 26 (untuk MST).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika perlu mencari jarak terpendek antar 6 simpul ganjil di peta besar sebelum menjalankan CPP, algoritma Dijkstra dari Buku 27 dipakai sebagai alat bantu. Latihan: Buku mana yang membahas aliran jaringan dan bukan cakupan Buku 29? Kunci: Buku 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Navigasi batas cakupan resmi rumpun 04–05.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan memandu pembacaan lanjutan. Sumber: Rosen (2019), §10.5-10.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjelaskan ulang pembuktian penuh algoritma Kruskal atau Dijkstra di dalam naskah Buku 29.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum masalah klasik</h2></summary>
<p><strong>Catatan:</strong> Katalog kesalahan paling sering saat mengerjakan CPP dan TSP: lupa menambah W(G), salah memilih jarak langsung, salah pasangan matching, tertukar objek, dan jebakan heuristik.</p>

  <details>
  <summary><h3>A. Pada CPP: melaporkan W(R) saja atau lupa menggandakan lintasan tak langsung</h3></summary>
  <p><strong>Catatan:</strong> Dua galat angka terbesar pada perhitungan jarak rute tukang pos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki jawaban CPP yang hanya menulis panjang sisi duplikat atau salah memakai sisi langsung yang lebih mahal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jawaban akhir panjang rute CPP WAJIB = W(G) + W(R), bukan W(R) saja!</li>
    <li>Selalu cek apakah dua simpul ganjil punya jalur memutar lebih pendek daripada sisi langsungnya.</li>
    <li>Jika mengulang lintasan 2 sisi u-x-v, kedua sisi ux dan xv sama-sama ditambahkan ke W(R).</li>
    <li>Cek kewajaran: panjang rute CPP tidak mungkin lebih kecil dari W(G).</li>
    <li>Hitung ulang W(G) dengan mencoret setiap sisi di tabel satu per satu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat kelengkapan bobot CPP terjadi saat sisi asli atau sebagian sisi lintasan ulang tidak ikut dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek wajib: W(CPP) &gt;= W(G) dan W(CPP) == W(G) + sum_{p in matching} dist_terpendek(p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika W(G) = 42 km dan pasangan ganjil terbaik berjarak 7 km, menulis 'total rute = 7 km' adalah salah besar (seharusnya 49 km). Latihan: Pada segitiga A-B(3), B-C(3), A-C(10), berapa jarak terpendek A ke C yang harus dipakai jika A dan C ganjil? Kunci: 6 (lewat A-B-C), bukan 10!</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan perhitungan CPP.</p>
  <h4>Keterkaitan</h4>
  <p>Peringatan langsung terhadap Bab 3.A dan 3.C. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi duplikat ke dalam W(G) lalu menambahkannya lagi sehingga terhitung 3 kali.</p>
  </details>

  <details>
  <summary><h3>B. Pada CPP: hanya mengecek 1 pasangan tamak tanpa mengecek ketiga pasangan</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali jebakan greedy matching saat terdapat 4 atau 6 simpul ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca terbiasa menuliskan daftar lengkap 3 pasangan (untuk |O|=4) sebelum memilih biaya minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan pasangan pertama yang tampak kecil sering membuat terburu-buru berhenti.</li>
    <li>Sisi terpendek 1 bisa memaksa sisa pasangan 10 (total 11), kalah oleh dua pasangan sedang 4 + 4 = 8.</li>
    <li>Wajib tulis ketiga baris: (1) AB+CD, (2) AC+BD, (3) AD+BC.</li>
    <li>Cek Teorema Kwan: apakah ada sisi yang digandakan 2 kali?</li>
    <li>Lampirkan verifikasi derajat genap pada multigraf akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pencocokan parsial terjadi ketika solusi optimal terlewat akibat menghentikan perbandingan pasangan terlalu dini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib evaluasi seluruh (2p - 1)!! pasangan untuk p &lt;= 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan jarak PQ=1, RS=12, PR=4, QS=5: pasangan tamak (ambil PQ=1) memberi 1+12=13, sedangkan PR+QS = 4+5 = 9 (hemat 4 km!). Latihan: Jika ada 4 simpul ganjil, berapa baris penjumlahan minimal yang wajib ditulis di lembar jawaban? Kunci: 3 baris lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk enumerasi manual CPP.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 3.C dan Bab 3.F. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan pasangan yang berbagi simpul (misal menulis PQ + PR) sehingga simpul S tidak tertangani.</p>
  </details>

  <details>
  <summary><h3>C. Pada TSP: lupa sisi penutup kembali ke kota awal</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti galat paling klasik saat menghitung total jarak siklus Hamilton: hanya menjumlahkan n - 1 sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca terbiasa menghitung banyak suku bobot yang dijumlahkan wajib tepat sama dengan n (bukan n - 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n = 5 kota, rute tertutup selalu berisi 5 angka bobot sisi.</li>
    <li>Rute terbuka (4 sisi) selalu lebih pendek sehingga tampak 'terbaik' jika salah dihitung.</li>
    <li>Selalu tulis kota awal di akhir urutan: A-B-C-D-E-A.</li>
    <li>Cocokkan jumlah tanda '+' sebanyak n - 1 (n suku).</li>
    <li>Periksa kembali apakah sisi penutup memang tersedia pada graf tak lengkap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat jalur terbuka terjadi ketika bobot siklus TSP dilaporkan tanpa menyertakan sisi kembali {v_n, v_1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah sisi dijumlahkan pada TSP n kota == n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada A-B(3)-C(4)-D(2)-A(8), menulis total = 3+4+2 = 9 adalah keliru (itu jalur terbuka); total siklus TSP sebenarnya 9 + 8 = 17. Latihan: Jika sebuah rute TSP pada 6 kota ditulis sebagai penjumlahan 5 angka, apa yang pasti terlewat? Kunci: Satu sisi penutup dari kota ke-6 kembali ke kota ke-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus TSP tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 4.A dan Bab 5.B. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan satu rute lengkap (n sisi) terhadap rute lain yang lupa dijumlahkan sisi penutupnya.</p>
  </details>

  <details>
  <summary><h3>D. Mencampuradukkan aturan CPP dan TSP pada satu soal</h3></summary>
  <p><strong>Catatan:</strong> Membedah kebingungan fatal ketika soal perutean jalan diselesaikan dengan NN, atau soal kunjungan kota diselesaikan dengan penggandaan sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi salah pilih model hanya dari kata kunci 'semua ruas/jalan' versus 'semua kota/titik'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala salah: mencari simpul ganjil pada soal TSP.</li>
    <li>Gejala salah: mencoret sisi yang tidak dipakai pada soal CPP.</li>
    <li>Uji cepat: gambar solusi calon lalu tanya 'apakah semua kewajiban soal sudah terpenuhi?'</li>
    <li>CPP: apakah setiap ruas jalan sudah dicoret minimal sekali?</li>
    <li>TSP: apakah setiap kota sudah dicoret tepat sekali?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pemilihan model adalah penerapan algoritma node routing pada masalah arc routing (atau sebaliknya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kata kunci: 'jalan/jembatan/kabel/pipa' =&gt; CPP; 'kota/toko/pelanggan/menara' =&gt; TSP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang petugas harus membaca meteran listrik di kedua sisi seluruh ruas jalan komplek dan siswa memakai Nearest Neighbor antar persimpangan, beberapa jalan samping akan terlewat — salah model! Seharusnya pakai CPP. Latihan: Pada soal kunjungan 5 klinik kesehatan tanpa keharusan melewati seluruh jalan raya, mengapa kita tidak menggandakan simpul ganjil? Kunci: Karena itu masalah TSP, bukan CPP.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pemodelan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Tabel Bab 10.A. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah 'sirkuit Hamilton' saat sebenarnya sedang menyelesaikan eulerisasi tukang pos.</p>
  </details>

  <details>
  <summary><h3>E. Menganggap heuristik TSP pasti optimal tanpa bukti batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Menekankan batas klaim: tanpa enumerasi penuh atau kecocokan dengan LB, rute heuristik tidak boleh disebut 'optimal'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyunting klaim 'rute ini terpendek' menjadi klaim tepat 'rute ini hasil heuristik (celah &lt;= X% dari LB)'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NN, sisi termurah, penyisipan, dan 2-opt semuanya adalah heuristik (pendekatan).</li>
    <li>Satu-satunya bukti optimalitas instan tanpa enumerasi penuh adalah W(rute) == LB.</li>
    <li>Bila W(rute) &gt; LB, tuliskan secara jujur 'rute terbaik ditemukan sejauh ini'.</li>
    <li>Selalu laporkan nilai LB atau hasil 2-opt di samping hasil heuristik.</li>
    <li>Kebiasaan ini menjaga ketepatan akademik laporan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim optimalitas berlebih terjadi ketika output algoritma pendekatan dinyatakan sebagai minimum global tanpa pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya boleh menulis 'optimal global' jika: (1) enumerasi penuh selesai, atau (2) W(rute) == LB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika NN memberi 45 km dan LB = 40 km, klaim benar adalah 'rute 45 km merupakan solusi layak dengan selisih maksimal 5 km (12,5%) dari optimal'. Latihan: Bila sisi termurah menghasilkan 28 km dan LB_deg2 bernilai 28 km, bolehkah kita mengklaim 28 km optimal global? Kunci: Ya, karena tidak mungkin ada siklus Hamilton bernilai &lt; 28 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan ketepatan matematis di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke Bab 6.B dan Bab 8.A. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'rute optimal' hanya karena 2-opt sudah tidak menemukan perbaikan lagi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan tukang pos</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap CPP: graf Eulerian, 2 simpul ganjil, 4 simpul ganjil, jalan buntu, dan penulisan rute sirkuit akhir lengkap dengan kunci terverifikasi.</p>

  <details>
  <summary><h3>A. Latihan dasar: graf Eulerian dan 2 simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Soal awal melatih penghitungan W(G), pendataan O(G), dan pemilihan lintasan terpendek antar dua titik ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal CPP dengan 0 atau 2 simpul ganjil beserta rute tertutup akhirnya secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi sum deg(v) = 2m.</li>
    <li>Pastikan tidak salah mengambil sisi langsung bila jalur 2-langkah lebih pendek.</li>
    <li>Tulis total panjang W(G) + W(R).</li>
    <li>Tulis satu rute tertutup valid dari simpul asal kembali ke asal.</li>
    <li>Bandingkan pula dengan varian CPP terbuka (hemat dist(u,v)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe A berfokus pada kasus |O(G)| in {0, 2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|O|=0 =&gt; W(G); |O|=2 =&gt; W(G) + dist(u, v) (tertutup) atau W(G) (terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf segiempat A-B(4), B-C(3), C-D(5), D-A(2) dengan diagonal A-C(8): W(G) = 22. Derajat: A=3, B=2, C=3, D=2 sehingga O = {A, C}. Jarak terpendek A ke C adalah 7 (lewat A-B-C = 4+3 = 7 atau A-D-C = 2+5 = 7, lebih pendek dari diagonal 8). Jadi CPP tertutup = 22 + 7 = 29. Latihan: Hitung jarak CPP terbuka pada graf di atas. Kunci: 22 (mulai di A dan berakhir di C tanpa mengulang sisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk |O| &lt;= 2.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1.D, 2.B, dan 3.A. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan diagonal A-C(8) tanpa memeriksa jalur memutar A-B-C(7) atau A-D-C(7) yang lebih pendek.</p>
  </details>

  <details>
  <summary><h3>B. Latihan menengah: 4 simpul ganjil (evaluasi 3 pasangan)</h3></summary>
  <p><strong>Catatan:</strong> Soal lengkap evaluasi 3 kemungkinan matching untuk menemukan pasangan biaya minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga pasangan matching dengan tepat, menentukan minimum, dan menjumlahkannya ke W(G).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat keempat simpul ganjil secara eksplisit.</li>
    <li>Hitung seluruh 6 jarak terpendek di segitiga atas tabel.</li>
    <li>Bandingkan ketiga pasangan sempurna: (1), (2), dan (3).</li>
    <li>Tandai sisi yang digandakan di peta.</li>
    <li>Cek hasil dengan Teorema Kwan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe B menguji ketelitian evaluasi matching pada |O(G)| = 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(CPP) = W(G) + min { AB+CD, AC+BD, AD+BC }.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 dengan AB=3, AC=5, AD=7, BC=4, BD=6, CD=2: W(G) = 27. Semua 4 simpul ganjil. Pasangan: AB+CD = 3+2 = 5; AC+BD = 5+6 = 11; AD+BC = 7+4 = 11. Minimum = 5 (AB &amp; CD). Total CPP = 27 + 5 = 32. Latihan: Cek ulang apakah jarak terpendek dari setiap pasangan benar tidak bisa diperpendek jalur memutar. Kunci: Ya (AB=3 &lt; 5+4=9; CD=2 &lt; 5+7=12, dst.).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk |O| = 4.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3.B dan 3.C. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyalin bobot satu sisi ke dalam salah satu pasangan sehingga menghasilkan pemenang keliru.</p>
  </details>

  <details>
  <summary><h3>C. Latihan reduksi gang buntu dan jembatan</h3></summary>
  <p><strong>Catatan:</strong> Soal peta perumahan yang memiliki 2–3 gang buntu sebelum menyisakan 2 atau 4 simpul ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi gang buntu terlebih dulu untuk menyederhanakan tabel jarak simpul ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi seluruh simpul berderajat 1 dan gandakan sisinya.</li>
    <li>Catat biaya tetap W(R_buntu).</li>
    <li>Perbarui derajat simpul induknya.</li>
    <li>Lanjutkan matching hanya pada simpul yang masih ganjil.</li>
    <li>Total akhir = W(G) + W(R_buntu) + W(matching sisa).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe C menggabungkan reduksi jembatan dengan pencocokan simpul ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(CPP) = W(G) + W(R_buntu) + W(R_sisa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Segitiga A-B(5), B-C(5), C-A(5) dengan gang buntu A-D(2) dan B-E(3): W(G)=20. Gandakan A-D(2) dan B-E(3) =&gt; W(R_buntu)=5; kini derajat A=4 (genap), B=4 (genap), C=2 (genap), D=2, E=2. Sisa simpul ganjil kosong! Total CPP = 20 + 5 = 25. Latihan: Jika ditambah satu lagi gang buntu C-F(4), apa yang terjadi? Kunci: Gandakan C-F(4); semua simpul kembali genap, total CPP = 20 + 5 + 4 + 4 = 33.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rute tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.E dan Bab 9.B. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan bobot gang buntu ke dalam W(G) asli (hanya menambahkannya sekali di W(R)).</p>
  </details>

  <details>
  <summary><h3>D. Latihan audit optimalitas memakai Teorema Mei-Ko Kwan</h3></summary>
  <p><strong>Catatan:</strong> Soal mengkritisi draf solusi eulerisasi orang lain apakah sudah optimal atau masih bisa diperpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan sisi yang digandakan ganda (&gt;= 2x) atau siklus yang sisi duplikatnya melebihi setengah keliling siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa apakah ada sisi berulang 2 kali (kalau ada, hapus keduanya).</li>
    <li>Periksa tiap siklus: apakah W(R intersect C) &gt; W(C)/2?</li>
    <li>Jika ada pelanggaran, lakukan pertukaran beda simetris R △ C.</li>
    <li>Hitung besarnya penghematan biaya.</li>
    <li>Pastikan seluruh simpul tetap berderajat genap sesudah ditukar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit Teorema Kwan menguji dua syarat perlu dan cukup optimalitas dari himpunan penggandaan sisi R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan tukar siklus C = 2*W(R intersect C) - W(C) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah draf menggandakan dua sisi (6 dan 8) pada siklus segiempat berbobot (6, 8, 3, 5; keliling 22). Karena 6 + 8 = 14 &gt; 11 (= 22/2), tukar ke dua sisi sisanya (3 dan 5; total 8 &lt;= 11). Hemat 14 - 8 = 6 satuan! Latihan: Hitung penghematan dengan rumus 2*14 - 22. Kunci: 28 - 22 = 6 satuan (cocok!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk audit solusi eulerisasi manual.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3.D. Sumber: Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar hanya satu sisi dari siklus C sehingga dua simpul berubah kembali menjadi ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri sirkuit Euler lengkap hasil penggandaan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan urutan rute kerja lengkap dari kantor pos kembali ke kantor pos sesudah W(R) ditemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi multigraf hasil eulerisasi menjadi jadwal jalan eksplisit dengan panjang dan bobot terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari simpul depot yang ditentukan soal.</li>
    <li>Coret setiap sisi yang dilewati (termasuk sisi salinan).</li>
    <li>Hindari mengambil jembatan sisa selama masih ada sisi siklus lain.</li>
    <li>Verifikasi jumlah langkah == |E(G)| + |R|.</li>
    <li>Verifikasi jumlah bobot == W(G) + W(R).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonstruksi jadwal jalan mengubah himpunan sisi multigraf G' menjadi urutan simpul berurutan tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: |langkah| = m + |R| dan sum w(langkah) = W(G) + W(R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf K_4 Bab 12.B (W(G)=27, duplikat AB=3 dan CD=2, target 32, total 8 sisi): rute mulai A adalah A-B-A-C-D-C-B-D-A (bobot: 3+3+5+2+2+4+6+7 = 32, tepat 8 sisi!). Latihan: Pastikan seluruh 6 sisi asli K_4 tercakup minimal 1 kali pada rute tersebut. Kunci: AB(2x), CD(2x), AC(1x), CB(1x), BD(1x), DA(1x) — seluruhnya lengkap!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada multigraf kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi modal utama soal sampah Bab 14. Sumber: Rosen (2019), §10.5; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Terlalu cepat pulang ke simpul depot A saat masih ada sisi tersisa yang belum dicoret.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pedagang keliling</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap TSP: enumerasi 4 dan 5 kota, tetangga terdekat, sisi termurah, perbaikan 2-opt, serta perhitungan batas bawah LB.</p>

  <details>
  <summary><h3>A. Latihan enumerasi penuh n = 4 kota dengan cek kontrol</h3></summary>
  <p><strong>Catatan:</strong> Soal penyelesaian eksak 3 rute unik pada K_4 lengkap dengan verifikasi jumlah bobot 2 * W(K_4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga siklus unik K_4, memeriksa kebenaran hitung memakai rumus kontrol, dan memilih pemenang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis rincian 4 bobot sisi untuk R1, R2, dan R3.</li>
    <li>Jumlahkan W(R1) + W(R2) + W(R3) dan cocokkan dengan 2 * W(K_4).</li>
    <li>Tentukan pemenang (atau seri jika ada dua rute minimum sama).</li>
    <li>Tulis urutan rute dalam bentuk tertutup v_1-...-v_4-v_1.</li>
    <li>Hitung persentase selisih rute terburuk terhadap rute terbaik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe A melatih ketelitian penuh pada instansi STSP 4 kota.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek wajib: W(R1) + W(R2) + W(R3) == 2 * W(K_4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 (AB=6, AC=4, AD=9, BC=5, BD=7, CD=8; W(K_4)=39): R1(A-B-C-D-A) = 6+5+8+9 = 28; R2(A-B-D-C-A) = 6+7+8+4 = 25; R3(A-C-B-D-A) = 4+5+7+9 = 25. Kontrol: 28+25+25 = 78 = 2*39 (sah!). Optimal seri R2 dan R3 = 25. Latihan: Berapa persen lebih mahal rute terburuk R1 dibanding optimal 25? Kunci: (28 - 25)/25 * 100% = 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n = 4 kota simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.B dan Bab 5.E. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan kontrol 2*W(K_4) sehingga satu penjumlahan meleset tanpa disadari.</p>
  </details>

  <details>
  <summary><h3>B. Latihan enumerasi n = 5 kota (tabel 12 rute kanonik)</h3></summary>
  <p><strong>Catatan:</strong> Soal penyusunan tabel 12 rute unik K_5 memakai syarat x &lt; w dan kontrol 6 * W(K_5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata tabel 12 rute tanpa duplikat, mengonfirmasi jumlah totalnya sama dengan 6 * W(K_5), dan menentukan rute optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan urutan baku A-x-y-z-w-A dengan x &lt; w.</li>
    <li>Kelompokkan menjadi 6 pasangan (x, w), masing-masing 2 baris.</li>
    <li>Tulis semua 5 angka bobot pada tiap baris.</li>
    <li>Lakukan kontrol total == 6 * W(K_5).</li>
    <li>Bandingkan dengan hasil heuristik NN.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe B menguji ketelitian enumerasi sistematis pada instansi K_5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kontrol K_5: sum_{i=1}^{12} W(R_i) == 6 * W(K_5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 5 kota memiliki bobot total seluruh 10 sisi W(K_5) = 60, maka rata-rata panjang sebuah siklus Hamilton adalah (6*60)/12 = 30. Latihan: Buktikan bahwa nilai rata-rata bobot seluruh siklus di K_n selalu sama dengan (n / C(n,2)) * W(K_n) = 2/(n-1) * W(K_n). Kunci: Total bobot = (n-2)!*W(K_n) dibagi jumlah siklus (n-1)!/2 menghasilkan 2/(n-1) * W(K_n).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n = 5 kota simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.C dan Bab 5.E. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan dua rute yang saling cermin sehingga hanya 11 rute berbeda yang benar-benar diperiksa.</p>
  </details>

  <details>
  <summary><h3>C. Latihan multi-start NN dan sisi termurah</h3></summary>
  <p><strong>Catatan:</strong> Soal membandingkan keluaran NN dari beberapa titik awal terhadap metode global sisi termurah pada satu matriks 5 kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan NN, multi-start NN, dan sorted edges secara rapi lalu melaporkan pemenang dan celahnya dari LB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat aturan tie-breaking alfabetis.</li>
    <li>Jalankan NN dari kota A dan kota B.</li>
    <li>Urutkan 10 sisi dan jalankan sorted edges (cegah deg 3 dan sub-siklus).</li>
    <li>Bandingkan seluruh total jarak yang didapat.</li>
    <li>Laporkan apakah hasil terbaik sudah sama dengan LB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe C mempraktikkan alur perbandingan heuristik Bab 7 dan Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih UB = min { W(NN(v_i)), W(SortedEdges) }.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 dengan AB=2, AC=6, AD=5, BC=3, BD=7, CD=4: NN(A) memberi A-B(2)-C(3)-D(4)-A(5) = 14; Sorted Edges mengambil AB(2), BC(3), CD(4), lalu menutup DA(5) = 14. Latihan: Jika ada satu sisi DA bernilai 99, metode mana yang tetap aman? Kunci: Tidak keduanya (lihat Bab 7.C-7.D); perbaikan 2-opt langsung menyelamatkannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk matriks kecil 4–5 kota.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.A, 7.B, dan 7.D. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil sisi penutup lebih awal sehingga membentuk sub-siklus panjang 3 pada graf 5 kota.</p>
  </details>

  <details>
  <summary><h3>D. Latihan perbaikan 2-opt langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Soal mendeteksi sepasang sisi yang bisa ditukar untuk memperpendek rute dan membalik segmen di antaranya dengan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Delta = [w(a,c)+w(b,d)] - [w(a,b)+w(c,d)], menuliskan rute baru yang valid, dan mengulangi sampai 2-optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar seluruh pasangan sisi tak berdekatan (untuk n=4 ada 2 pasang; untuk n=5 ada 5 pasang).</li>
    <li>Hitung Delta masing-masing pasangan.</li>
    <li>Lakukan pertukaran dengan Delta negatif terbesar.</li>
    <li>Periksa kembali bahwa rute baru tetap satu siklus tunggal n simpul.</li>
    <li>Ulangi sampai tidak ada Delta &lt; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe D melatih keterampilan pencarian lokal 2-opt manual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Delta = w(a, c) + w(b, d) - w(a, b) - w(c, d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus A-C(8)-B(3)-D(7)-A(4) = 22, tukar {A,C}(8) dan {B,D}(7) menjadi {A,B}(2) dan {C,D}(5): Delta = (2+5) - (8+7) = -8. Segmen C-B dibalik =&gt; siklus baru A-B-C-D-A (2+3+5+4 = 14). Latihan: Jika sebuah rute pada K_4 sudah 2-optimal, apakah ia pasti optimal global? Kunci: Ya; karena di K_4 hanya ada 3 siklus unik dan keduanya yang lain langsung dicapai oleh satu langkah 2-opt!</p>
  <h4>Batas Cakupan</h4>
  <p>Pada n &gt;= 5, rute 2-optimal belum tentu optimal global.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.F dan Bab 8.C. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasangkan {a, d} dan {b, c} sehingga siklus terpecah menjadi dua lingkaran.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung batas bawah LB dan celah optimalitas</h3></summary>
  <p><strong>Catatan:</strong> Soal menghitung LB_deg2 dan LB_1tree lalu mengukur persentase deviasi maksimum sebuah rute terhadap optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas bawah paling ketat dari dua metode LB dan menghitung celah optimalitas dalam persen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung LB_deg2 = 1/2 * sum (2 sisi termurah tiap simpul).</li>
    <li>Hitung LB_1tree(v) = MST(G - v) + 2 sisi termurah dari v.</li>
    <li>Pilih LB = max(LB_deg2, LB_1tree).</li>
    <li>Hitung gap = (UB - LB) / LB * 100%.</li>
    <li>Simpulkan 'terbukti optimal' bila UB == LB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe E melatih pembuktian kualitas rute tanpa enumerasi penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB_terbaik = max(ceil(LB_deg2), LB_1tree); Gap &lt;= (UB - LB_terbaik) / LB_terbaik * 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika LB_deg2 = 22,5 (dibulatkan ke atas jadi 23 bila semua bobot bulat!), LB_1tree = 24, dan rute 2-opt memberi UB = 24, maka LB_terbaik = 24 == UB =&gt; gap = 0% (terbukti optimal!). Latihan: Bila semua bobot bulat dan LB_deg2 = 17,5, berapa batas bawah bilangan bulat yang sah? Kunci: 18 (sebab bobot siklus selalu bilangan bulat).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan LB_deg2 dan LB_1tree sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 6.B, 6.C, dan 8.A. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan LB_deg2 ke bawah (17,5 menjadi 17) alih-alih ke atas (18) saat seluruh bobot bilangan bulat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita rute sampah</h2></summary>
<p><strong>Catatan:</strong> Menerapkan model CPP secara utuh pada layanan pengangkutan sampah perumahan, penyapuan jalan, dan inspeksi jaringan utilitas dengan kendala kapasitas dan zona.</p>

  <details>
  <summary><h3>A. Pemodelan rute truk sampah di kompleks perumahan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pengangkutan sampah pintu-ke-pintu di setiap gang adalah masalah CPP klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan peta kompleks (depot TPA, ruas jalan, gang buntu, panjang ruas) sebagai graf CPP siap hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Truk sampah harus melewati seluruh ruas jalan yang memiliki rumah pelanggan (minimal sekali).</li>
    <li>Biaya diukur dari total jarak tempuh (km) atau konsumsi bahan bakar (liter).</li>
    <li>Jalan buntu berarti truk harus masuk lalu mundur/memutar balik (bobot ganda).</li>
    <li>Pencatatan derajat persimpangan untuk menemukan himpunan O(G).</li>
    <li>Total biaya BBM = (W(G) + W(R)) * tarif_per_km.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute pengangkutan sampah adalah solusi CPP pada jaringan jalan perumahan yang dimulai dan berakhir di depot truk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya BBM = [W(G) + W(R)] * (liter_per_km * harga_per_liter).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kompleks memiliki W(G) = 12 km dan W(R) = 2 km pengulangan. Dengan konsumsi 0,5 liter/km dan harga solar Rp10.000/liter, biaya bahan bakar sekali putaran adalah 14 * 0,5 * Rp10.000 = Rp70.000. Latihan: Bila pengulangan dapat dipangkas dari 4 km menjadi 2 km lewat matching optimal, berapa penghematan per bulan (30 hari)? Kunci: 30 * 2 * 0,5 * Rp10.000 = Rp300.000/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh jalan dapat dilalui satu truk dalam satu perjalanan tanpa melebihi kapasitas bak.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1–3 dan Bab 9. Sumber: Lippman (2022), §6.5; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodelkan rute truk sampah sebagai TSP antar persimpangan sehingga ruas jalan di antara persimpangan terlewat.</p>
  </details>

  <details>
  <summary><h3>B. Rute penyapuan jalan dengan dua sisi jalan terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus truk penyapu yang harus menyapu jalur kiri dan jalur kanan secara terpisah pada jalan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan jalan besar dua lajur wajib sapu sebagai dua sisi sejajar (multigraf) sehingga paritas simpul otomatis tetap genap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalan kecil sempit cukup disapu sekali (1 sisi tak berarah).</li>
    <li>Jalan protokol lebar butuh disapu dua arah (2 sisi sejajar — satu pergi, satu pulang!).</li>
    <li>Menambah dua sisi sejajar antara u dan v menambah +2 derajat di u dan di v (paritas tak berubah!).</li>
    <li>Artinya jalan protokol lebar otomatis menaikkan W(G) sebesar 2 * panjangnya tanpa menciptakan simpul ganjil baru.</li>
    <li>Perbedaan jelas dengan pengulangan tak perlu pada jalan sempit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalan protokol dua-arah wajib-sapu direpresentasikan sebagai pasangan dua busur berlawanan (atau dua sisi sejajar pada multigraf).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontribusi jalan lebar panjang L: +2L pada W(G), +2 pada deg(u) dan deg(v) (paritas tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 4 ruas jalan protokol sepanjang total 3 km wajib disapu kiri-kanan, maka ruas-ruas itu langsung menyumbang 6 km ke W(G) dan tidak mengubah himpunan O(G). Latihan: Bila satu jembatan besar harus disapu pada kedua sisinya (panjang 0,5 km), berapa jarak tempuh wajib untuk jembatan tersebut? Kunci: 2 * 0,5 = 1 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemodelan dasar sisi sejajar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 1.B dan Bab 9.C. Sumber: Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan jalan dua-lajur wajib-sapu hanya sebagai satu sisi tunggal sehingga sisi seberangnya tidak pernah disapu.</p>
  </details>

  <details>
  <summary><h3>C. Pembagian dua truk sampah (dua zona) untuk membagi beban</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan partisi zona Bab 9.D ketika satu truk tidak sanggup menampung seluruh sampah dalam satu shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah jaringan menjadi dua sub-jaringan (Utara dan Selatan), menyelesaikan CPP masing-masing, dan membandingkan total jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan peta di jalan raya utama atau jembatan agar tidak tumpang tindih.</li>
    <li>Pastikan kedua truk memiliki jalur kembali ke depot yang sama (atau depot terdekat).</li>
    <li>Hitung CPP(Zona 1) dan CPP(Zona 2) secara terpisah.</li>
    <li>Bandingkan beban masing-masing truk terhadap batas waktu shift (misal &lt;= 4 jam).</li>
    <li>Catat tradeoff: efisiensi total jarak vs kepatuhan batas kapasitas/shift.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi dua armada membagi himpunan ruas wajib E menjadi E_1 union E_2 yang saling lepas sehingga kedua truk memenuhi batas waktu kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total armada = CPP(G_1) + CPP(G_2); waktu tiap truk = jarak / kecepatan_sapu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu kompleks membutuhkan total 28 km (melebihi batas shift 18 km). Dibagi menjadi Zona A (13 km + ulang 2 km = 15 km) dan Zona B (15 km + ulang 1 km = 16 km). Keduanya kini di bawah batas 18 km meski total gabungan naik dari 28 menjadi 31 km. Latihan: Bila kecepatan truk 10 km/jam, berapa lama waktu kerja Zona A dan Zona B? Kunci: 1,5 jam dan 1,6 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 2 zona manual tanpa optimasi pemrograman integer.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 9.D. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa membagi graf menjadi 2 selalu menghasilkan total jarak lebih kecil daripada 1 rute tunggal.</p>
  </details>

  <details>
  <summary><h3>D. Rute inspeksi pipa gas/air dengan ujung mulai dan berakhir bebas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan varian CPP terbuka (Bab 1.D) ketika inspektur diantar di satu titik dan dijemput di titik lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan penghematan biaya CPP terbuka terhadap CPP tertutup pada kasus 2 dan 4 simpul ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk |O| = 2: hemat 100% biaya ulang (mulai di satu ganjil, selesai di yang lain).</li>
    <li>Untuk |O| = 4: dari 6 pasangan jarak terpendek, pilih SATU pasangan terpendek untuk diulang; dua simpul sisanya menjadi titik awal dan titik akhir!</li>
    <li>Hitung selisih penghematan = W(R_tertutup) - W(R_terbuka).</li>
    <li>Periksa apakah tersedia biaya jemputan tambahan (bila ya, masukkan ke keputusan).</li>
    <li>Berguna untuk layanan jalan kaki dan drone inspeksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada CPP terbuka dengan |O| = 4, solusi optimal mengulang tepat satu lintasan terpendek di antara dua simpul ganjil dan membiarkan dua simpul ganjil lainnya sebagai ujung terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk |O| = 4: W(R_terbuka) = min_{{u,v} subset O} dist(u, v).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan W(G)=50 dan jarak antar 4 simpul ganjil PQ=12, PR=8, PS=14, QR=10, QS=6, RS=9: tertutup mengulang PR+QS = 14 (total 64). Terbuka cukup mengulang QS = 6 (mulai P, selesai R =&gt; total 56, hemat 8 km!). Latihan: Berapa penghematan rute terbuka bila |O| = 2 dengan jarak antar keduanya 11 km? Kunci: Tepat 11 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk |O| in {2, 4}.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1.D dan Bab 3.C. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada |O| = 4 terbuka, tetap menjumlahkan dua pasangan alih-alih cukup satu pasangan termurah.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi penghematan biaya tahunan dari rute optimal vs asal-asalan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan penghematan beberapa kilometer per hari menjadi dampak anggaran nyata per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan bisnis sederhana membandingkan rute CPP optimal terhadap rute coba-coba.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat panjang rute lama (W_lama) vs panjang rute CPP optimal (W_opt).</li>
    <li>Hitung selisih harian, mingguan, dan tahunan (misal 300 hari kerja/tahun).</li>
    <li>Konversikan ke liter bahan bakar dan rupiah.</li>
    <li>Perhitungkan pula pengurangan jam kerja dan emisi kendaraan.</li>
    <li>Menunjukkan nilai ekonomi langsung dari matematika diskrit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis penghematan tahunan mengalikan selisih biaya satu siklus dengan frekuensi operasional tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hemat_tahun = (W_lama - W_opt) * biaya_per_km * jumlah_siklus_per_tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memangkas pengulangan sebesar 3 km/hari pada tarif operasional truk Rp5.000/km selama 300 hari kerja menghasilkan penghematan 3 * 5.000 * 300 = Rp4.500.000/tahun per truk. Latihan: Untuk armada 10 truk dengan penghematan sama, berapa penghematan tahunan total? Kunci: Rp45.000.000/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hitung linear sederhana tanpa diskon nilai uang waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum masuk ke penaksiran biaya umum Bab 15. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan penghematan harian dengan jumlah kendaraan ketika laporan menanyakan total seluruh armada.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir biaya rute</h2></summary>
<p><strong>Catatan:</strong> Membahas teknik estimasi cepat biaya total rute CPP maupun TSP sebelum atau sesudah optimasi penuh menggunakan batas bawah, batas atas, dan rasio kepadatan.</p>

  <details>
  <summary><h3>A. Rentang jepit biaya CPP dari W(G) hingga 2 * W(G)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas paling dasar bahwa setiap rute CPP tertutup yang baik berada di antara W(G) dan 2 * W(G).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir cepat rentang biaya rute tukang pos tanpa menghitung seluruh pasangan matching.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah mutlak: W*(CPP) &gt;= W(G) (tercapai bila graf Eulerian).</li>
    <li>Batas atas dari pohon/DFS ganda: setiap sisi bahkan tak perlu diulang &gt; 1x pada solusi optimal (Teorema Kwan) =&gt; W*(CPP) &lt;= 2 * W(G).</li>
    <li>Pada graf padat/kisi, pengulangan biasanya jauh lebih kecil dari 0,5 * W(G).</li>
    <li>Pada graf pohon, tepat mencapai batas atas 2 * W(G).</li>
    <li>Taksiran awal ini sangat berguna untuk anggaran sementara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang jepit universal CPP menyatakan bahwa pada sebarang graf terhubung berbobot non-negatif, biaya rute optimal selalu terletak di dalam interval [W(G), 2*W(G)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(G) &lt;= W*(CPP) &lt;= 2 * W(G) (batas atas lebih ketat: W(G) + W(MST_sisa)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika total seluruh ruas jalan komplek baru adalah 20 km dan bentuknya belum selesai dipetakan detail derajatnya, anggaran awal aman berada di antara 20 km dan 40 km. Latihan: Untuk kasus jaringan berbentuk pohon dengan W(G) = 20 km, titik mana pada rentang [20, 40] yang tercapai? Kunci: Tepat di batas atas 40 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk bobot non-negatif dan rute tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 1.A dan Bab 3.D. Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi dengan W(CPP) = 2,5 * W(G) masih bisa optimal (pasti ada sisi yang digandakan ganda!).</p>
  </details>

  <details>
  <summary><h3>B. Rentang jepit biaya TSP dari LB derajat-2/1-tree hingga 2 * MST</h3></summary>
  <p><strong>Catatan:</strong> Merangkum cara menjepit biaya optimal TSP metrik tanpa harus menyelesaikan enumerasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan LB_deg2, LB_1tree, dan UB (2*MST atau hasil 2-opt) menjadi satu interval estimasi biaya yang ketat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah: LB = max(LB_deg2, LB_1tree, W(MST)).</li>
    <li>Batas atas (metrik): UB = min(2 * W(MST), W(heuristik + 2-opt)).</li>
    <li>Semakin sempit interval [LB, UB], semakin yakin kita akan kualitas anggaran.</li>
    <li>Rasio UB/LB menunjukkan batas atas ketidakefisienan terburuk.</li>
    <li>Bila LB = UB, estimasi menjadi nilai eksak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval jepit TSP [LB, UB] menjamin nilai optimal sejati W*(TSP) memenuhi LB &lt;= W*(TSP) &lt;= UB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>max(LB_deg2, LB_1tree) &lt;= W*(TSP) &lt;= min(2*W(MST), W(2-opt)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah proyek distribusi memiliki W(MST) = 15 km, LB_1tree = 18 km, dan hasil NN + 2-opt = 20 km. Rentang jepit ketatnya adalah [18, 20] km (celah &lt;= 2 km atau 11,1%). Latihan: Jika sebuah rancangan anggaran menetapkan biaya 16 km pada contoh di atas, apakah angka itu realistis? Kunci: Tidak mungkin tercapai karena berada di bawah LB = 18 km.</p>
  <h4>Batas Cakupan</h4>
  <p>UB = 2*W(MST) hanya berlaku pada TSP metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 6.B, 6.C, 6.D, dan 8.A. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan anggaran berdasarkan W(MST) langsung seolah-olah pohon dapat menjadi siklus tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir pengaruh tambahan satu kota atau satu ruas jalan</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan kenaikan biaya marjinal saat jaringan berkembang oleh 1 lokasi pelanggan baru atau 1 jalan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir tambahan jarak akibat menambah 1 kota ke siklus TSP memakai rumus biaya sisip Delta minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada TSP: menambah 1 kota r ke siklus C yang sudah ada menambah biaya ≈ min_{{u,v} in C} [w(u,r)+w(r,v)-w(u,v)].</li>
    <li>Jika kota baru berada tepat di dekat jalur lama, tambahan biaya hampir 0.</li>
    <li>Jika kota baru jauh di pinggiran, tambahan biaya mendekati 2 * jarak_ke_jalur_terdekat.</li>
    <li>Pada CPP: menambah 1 gang buntu sepanjang L menambah tepat 2L.</li>
    <li>Berguna untuk menetapkan tarif ongkir tambahan secara adil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya marjinal ekspansi adalah pertambahan biaya rute optimal saat satu simpul (TSP) atau satu sisi (CPP) ditambahkan ke jaringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>TSP (sisip kota r): Delta ≈ min_{e in C} [w(u,r)+w(r,v)-w(u,v)]. CPP (gang buntu L): Delta = +2L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika rute truk melewati jalan lurus A-B sepanjang 10 km dan pelanggan baru R berada 2 km tegak lurus di sisi tengahnya (AR≈5,4 km, RB≈5,4 km), tambahan jarak hanya ≈ 5,4 + 5,4 - 10 = 0,8 km. Latihan: Bila sebuah gang buntu baru sepanjang 300 m ditambahkan ke area penyapuan jalan CPP, berapa tambahan jarak tepat truk penyapu? Kunci: 2 * 300 = 600 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada TSP, rumus sisip adalah batas atas biaya marjinal (re-optimasi penuh bisa sedikit lebih murah).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.E dan Bab 9.B. Sumber: Rosen (2019), §10.6; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengenakan tambahan biaya sebesar 2 * jarak ke depot pusat padahal lokasi baru sangat dekat ke salah satu titik di tengah rute.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir biaya rute pada peta persegi (aturan akar n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan intuisi pertumbuhan rute TSP saat n kota tersebar merata di bidang persegi luas A (scaling ~ c * sqrt(n * A)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan perubahan total jarak TSP bila jumlah titik di area tetap dilipatgandakan 4 kali (jarak hanya berlipat ~ 2 kali!).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak rata-rata antar titik tetangga di area luas A sebanding dengan sqrt(A / n).</li>
    <li>Ada n langkah dalam siklus =&gt; total jarak ~ c * n * sqrt(A / n) = c * sqrt(n * A).</li>
    <li>Implikasi mengejutkan: bila jumlah pelanggan di kota yang sama naik 4x lipat, total jarak hanya naik ~2x lipat!</li>
    <li>Semakin padat titik, semakin hemat jarak per pelanggan (sebanding 1/sqrt(n)).</li>
    <li>Membandingkan efisiensi kepadatan kota vs desa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum skala Euclidean (Beardwood-Halton-Hammersley) menyatakan bahwa untuk n titik tersebar merata pada bidang luas A, panjang optimal TSP tumbuh sebanding dengan sqrt(n * A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W*(TSP) ≈ k * sqrt(n * A) (sehingga W(4n) ≈ 2 * W(n) pada luas A tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kurir melayani 25 titik di wilayah seluas 10 km^2 dengan total rute 30 km. Bila jumlah titik naik menjadi 100 titik (4x lipat) di area yang sama, perkiraan total rute barunya sekitar 2 * 30 = 60 km (jarak per titik turun separuh!). Latihan: Bila luas area diperbesar 4x lipat sementara jumlah titik n tetap, kira-kira berapa kali lipat panjang rute TSP membesar? Kunci: sqrt(4) = 2 kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya taksiran kasar untuk sebaran titik merata pada bidang Euclidean.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani intuisi matematis ke keputusan ekspansi bisnis. Sumber: West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bila jumlah titik pelanggan di kota yang sama naik 4 kali lipat maka total jarak tempuh truk otomatis ikut naik 4 kali lipat.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung komponen waktu tetap (henti) versus waktu jalan</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi model jarak dengan waktu berhenti layanan di tiap titik agar estimasi total waktu shift tetap realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan total waktu perjalanan = (total_jarak / kecepatan) + (jumlah_henti * waktu_per_henti).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu jalan dikendalikan oleh optimasi CPP/TSP (jarak minimum).</li>
    <li>Waktu berhenti (serah terima paket / baca meter) bernilai tetap n * t_henti.</li>
    <li>Jika n sangat padat, waktu berhenti sering mendominasi total jam kerja.</li>
    <li>Estimasi bahan bakar tetap bergantung pada jarak (dan sedikit pada waktu idle).</li>
    <li>Menghindari janji jadwal yang terlalu ketat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model waktu total rute menjumlahkan waktu tempuh bergerak dan total waktu layanan di setiap simpul/sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_total = W(rute) / v_rata + n * t_henti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rute TSP 30 km dengan kecepatan rata-rata 30 km/jam (1 jam jalan) dan 12 titik berhenti masing-masing 5 menit (1 jam berhenti) membutuhkan total 2 jam kerja. Latihan: Bila optimasi 2-opt memangkas jarak dari 30 km ke 24 km (hemat 20% jarak), berapa menit penghematan total waktu kerja pada contoh di atas? Kunci: Hemat 6 km / 30 km/jam = 0,2 jam = 12 menit (waktu berhenti tetap 60 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Model rata-rata deterministik tanpa variasi kemacetan jam sibuk.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi kasus nyata Bab 14 dan Bab 18. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung durasi kerja kurir hanya dari jarak dibagi kecepatan tanpa memasukkan waktu berhenti di tiap pelanggan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Masalah klasik dan algoritme</h2></summary>
<p><strong>Catatan:</strong> Menyajikan tinjauan tingkat tinggi mengenai mengapa CPP memiliki algoritma polinomial eksak (Edmonds-Johnson) sedangkan TSP mengandalkan algoritma aproksimasi (MST-2x, Christofides 1,5x) dan pemecah komputasional.</p>

  <details>
  <summary><h3>A. Ringkasan algoritma Edmonds-Johnson untuk CPP</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan 4 tahap konseptual algoritma polinomial eksak yang menyelesaikan CPP untuk graf besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan urutan 4 tahap Edmonds-Johnson dan mengenali keterkaitannya dengan Buku 20, 27, dan 30.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: temukan himpunan simpul ganjil O(G) (bila kosong, langsung ke Tahap 4).</li>
    <li>Tahap 2: hitung jarak terpendek semua pasangan di O(G) (memakai Dijkstra — Buku 27).</li>
    <li>Tahap 3: cari matching sempurna bobot minimum di G_O (algoritma Blossom Edmonds — polinomial!).</li>
    <li>Tahap 4: gandakan lintasan terpilih dan cari sirkuit Euler akhir (Hierholzer — Buku 20).</li>
    <li>Keseluruhan berjalan dalam waktu polinomial terhadap ukuran graf.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Edmonds-Johnson (1973) menggabungkan pencarian lintasan terpendek dan matching sempurna berbobot minimum untuk menyelesaikan CPP secara eksak dalam waktu polinomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur: O(G) -&gt; Dijkstra semua pasang -&gt; Minimum-Weight Perfect Matching -&gt; Sirkuit Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk peta kota dengan 500 persimpangan dan 40 simpul ganjil, algoritma Edmonds-Johnson mampu menemukan solusi optimal mutlak dalam sepersekian detik, jauh dari kebutuhan enumerasi 39!! pasangan. Latihan: Tahap mana dalam algoritma Edmonds-Johnson yang memanfaatkan materi Buku 27? Kunci: Tahap 2 (pencarian jarak terpendek dengan algoritma Dijkstra).</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan konseptual; implementasi kode dan pembuktian algoritma Blossom menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 29 ke Buku 27 dan Buku 30. Sumber: Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira matching pada Tahap 3 dapat diganti dengan greedy matching tanpa kehilangan jaminan optimalitas.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma aproksimasi 2-faktor berbasis MST untuk TSP metrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alur 3 langkah membangun rute TSP yang dijamin tidak pernah lebih dari 2 kali optimal pada peta metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri ide 'MST -&gt; gandakan sisi -&gt; shortcutting' dan menjelaskan syarat metrik yang wajib dipenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: hitung pohon rentang minimum MST(G) (Buku 26).</li>
    <li>Tahap 2: gandakan seluruh sisi MST sehingga terbentuk graf Eulerian berbobot 2*W(MST).</li>
    <li>Tahap 3: telusuri sirkuit Euler dan lewati simpul yang sudah pernah dikunjungi (shortcutting).</li>
    <li>Bukti rasio: W(rute) &lt;= 2 * W(MST) &lt;= 2 * W*(TSP).</li>
    <li>Jaminan kualitas ini jauh lebih kuat dari NN biasa (yang tak punya rasio jaminan konstan!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma aproksimasi faktor-2 (double-tree) menjamin panjang solusi yang dihasilkan pada TSP metrik paling banyak dua kali panjang solusi optimal sejati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(rute_double_tree) &lt;= 2 * W(MST) &lt;= 2 * W*(TSP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu peta kota memenuhi ketaksamaan segitiga dan memiliki W(MST) = 100 km, algoritma double-tree pasti menghasilkan rute &lt;= 200 km, dan karena W*(TSP) &gt;= 100 km, rasio errornya maksimal 2x. Latihan: Mengapa saat melakukan shortcutting (melompati simpul berulang) panjang rute tidak bertambah? Kunci: Karena ketaksamaan segitiga menjamin w(u, w) &lt;= w(u, v) + w(v, w).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk TSP metrik; implementasi pemrograman penuh berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 6.D dan MST Buku 26. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira double-tree menghasilkan rute &lt;= 2 * W*(TSP) pada graf yang melanggar ketaksamaan segitiga.</p>
  </details>

  <details>
  <summary><h3>C. Gagasan algoritma Christofides (aproksimasi 1,5-faktor)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perpaduan menakjubkan antara CPP (matching simpul ganjil!) dan MST untuk menekan rasio kesalahan TSP metrik dari 2x menjadi 1,5x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan kunci Christofides dibanding double-tree (tidak menggandakan semua sisi MST, melainkan hanya matching simpul ganjilnya).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: bangun MST(G) (bobot &lt;= W*(TSP)).</li>
    <li>Tahap 2: cari himpunan simpul ganjil O dari MST tersebut.</li>
    <li>Tahap 3: cari matching sempurna berbobot minimum M pada O (bobot &lt;= 0,5 * W*(TSP)!).</li>
    <li>Tahap 4: gabungkan MST + M (semua simpul jadi genap!), buat sirkuit Euler, lalu lakukan shortcutting.</li>
    <li>Total jaminan: W(rute) &lt;= 1,0 * W*(TSP) + 0,5 * W*(TSP) = 1,5 * W*(TSP).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Christofides-Serdyukov (1976) menghasilkan rute TSP metrik dengan jaminan rasio paling banyak 3/2 (1,5) kali optimal dalam waktu polinomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(Christofides) &lt;= W(MST) + W(M) &lt;= W*(TSP) + 0,5*W*(TSP) = 1,5 * W*(TSP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika W*(TSP) = 200 km pada peta Euclidean, algoritma double-tree menjamin &lt;= 400 km, sedangkan Christofides menjamin &lt;= 300 km (hemat hingga 100 km pada jaminan terburuk!). Latihan: Mengapa algoritma Christofides disebut perpaduan MST dan metode Tukang Pos (CPP)? Kunci: Karena ia membuat MST menjadi Eulerian dengan memasangkan simpul ganjilnya memakai matching berbobot minimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan konseptual; pembuktian penuh W(M) &lt;= 0,5*W*(TSP) berada di Ilmu Komputer lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis CPP, MST, dan TSP menjadi satu ide besar. Sumber: Bondy &amp; Murty (1976) / catatan Christofides; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan seluruh sisi MST lalu tetap menambahkan matching M (sehingga bobotnya justru melonjak ke 2,5x).</p>
  </details>

  <details>
  <summary><h3>D. Kapan cukup pakai kertas, kapan perlu bantuan program</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas realistis antara pengerjaan manual matematika diskrit dan penggunaan komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas ukuran masalah yang masih layak dihitung manual vs yang harus diserahkan ke perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CPP manual: nyaman hingga |O| &lt;= 4 (3 pasangan) atau |O| = 6 (15 pasangan dengan tabel rapi).</li>
    <li>TSP eksak manual: nyaman hingga n &lt;= 5 (12 siklus).</li>
    <li>TSP heuristik manual: nyaman hingga n &lt;= 8 (NN / sisi termurah + 2-opt).</li>
    <li>Skala kota nyata (ratusan ruas/titik): wajib memakai algoritma terprogram.</li>
    <li>Pentingnya memahami teori manual agar mampu memvalidasi kewajaran output program.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas keterlaksanaan manual membedakan instansi belajar yang cocok dianalisis tangan dari instansi operasional besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Manual aman: CPP |O| &lt;= 4–6; TSP eksak n &lt;= 5; TSP heuristik n &lt;= 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika aplikasi rute perusahaan mengeluarkan hasil TSP sepanjang 120 km padahal LB_deg2 Anda hanya 150 km, Anda langsung tahu ada bug pada program tersebut! Latihan: Mengapa tetap berguna menghitung LB_deg2 secara manual sebelum memesan perangkat lunak mahal? Kunci: Sebagai acuan independen untuk memeriksa apakah rute dari vendor sudah cukup dekat ke optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode pemrograman (milik Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 8.D. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai mentah-mentah keluaran perangkat lunak tanpa menguji apakah syarat wajib soal (semua sisi/simpul) benar-benar terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Catatan tentang kompleksitas (polinomial vs sulit/NP-hard)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas pengetahuan teoretis mengenai CPP dan TSP tanpa memasuki pembuktian formal reduksi NP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami arti praktis bahwa CPP berada di kelas mudah (P) sedangkan TSP berada di kelas sulit (NP-hard).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial (CPP): waktu tumbuh lembut (misal n^3), masih cepat untuk ribuan simpul.</li>
    <li>NP-hard (TSP): tidak diketahui algoritma eksak berwaktu polinomial bagi graf umum.</li>
    <li>Alasan mengapa hadiah/riset optimasi TSP tetap aktif puluhan tahun.</li>
    <li>Penggunaan praktis kombinasi aproksimasi + pencarian lokal 2-opt/3-opt.</li>
    <li>Rujukan cabang Ilmu Komputer untuk teori formal P vs NP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah polinomial dapat diselesaikan dalam waktu yang dibatasi fungsi pangkat n^k; masalah NP-hard setidaknya sesulit masalah paling sulit di kelas NP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan kelas: CPP in P (eksak cepat); TSP = NP-hard (andalkan heuristik/aproksimasi untuk n besar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah ukuran graf 10 kali lipat membuat algoritma n^3 sekitar 1.000 kali lebih lama (masih dapat diatasi komputer), sedangkan (n-1)!/2 meledak tak terkendali. Latihan: Apakah fakta bahwa TSP sulit berarti tak pernah ada solusi baik untuk 100 kota? Kunci: Tidak; heuristik + 2-opt/Christofides mampu memberi solusi yang sangat dekat ke optimal dalam hitungan detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan konseptual; tidak membuktikan reduksi NP-completeness secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka Bab 17. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa masalah NP-hard berarti 'tidak memiliki solusi sama sekali' (solusinya selalu ada pada K_n, hanya mahal untuk dicari secara eksak!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan dua masalah</h2></summary>
<p><strong>Catatan:</strong> Membahas skenario nyata yang memadukan elemen CPP dan TSP secara berdampingan atau bertahap (model hibrida logistik kota).</p>

  <details>
  <summary><h3>A. Memecah masalah campuran menjadi tahap makro (TSP) dan mikro (CPP)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pengiriman di mana truk bergerak antar kelurahan (TSP) lalu menyusuri semua gang di tiap kelurahan (CPP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan satu masalah besar menjadi dua tingkat: urutan antar klaster (TSP) dan rute dalam klaster (CPP).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat makro: tentukan urutan kunjungan klaster kelurahan (A -&gt; B -&gt; C -&gt; D -&gt; A) memakai TSP.</li>
    <li>Tingkat mikro: di dalam setiap klaster kelurahan, layani seluruh gang memakai CPP.</li>
    <li>Total jarak = W_makro(TSP) + sum_i W_mikro(CPP_i).</li>
    <li>Penyederhanaan luar biasa dibanding menggabungkan seluruh peta jadi satu graf raksasa.</li>
    <li>Dipakai luas oleh jasa pos, pengiriman paket, dan inspeksi utilitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perutean hierarkis dua tingkat memisahkan perpindahan antar-zona (node routing / TSP) dari layanan internal tiap zona (arc routing / CPP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W_total ≈ W(TSP antar-klaster) + sum_{i=1}^{k} W(CPP di klaster i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mobil pos melayani 4 perumahan terpisah. Rute antar-gerbang perumahan (TSP) sepanjang 12 km; rute internal CPP masing-masing perumahan adalah 3 km, 4 km, 2 km, dan 5 km. Total jarak = 12 + (3+4+2+5) = 26 km. Latihan: Bila satu perumahan terisolasi berjarak 4 km dari gerbang utama tetapi rute internalnya hanya 1 km, tingkat mana yang paling menguntungkan untuk dioptimalkan? Kunci: Tingkat makro (TSP antar-gerbang).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dekomposisi hierarkis konseptual; penentuan titik gerbang optimal di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh bagian CPP dan TSP. Sumber: Bondy &amp; Murty (1976), Ch. 4; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rute internal klaster dengan TSP antar-sudut padahal seluruh ruas jalan di dalam klaster wajib dilayani.</p>
  </details>

  <details>
  <summary><h3>B. Kapan jarak terpendek mengubah dua soal berbeda menjadi serupa</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana mengubah graf tak lengkap menjadi graf jarak lengkap membantu memodelkan TSP di atas jaringan jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks jarak terpendek (penutup metrik) dari peta jalan yang jarang sebelum menjalankan heuristik TSP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta jalan nyata jarang berupa graf lengkap K_n (tidak semua toko terhubung jalan lurus).</li>
    <li>Gunakan lintasan terpendek antar setiap pasangan toko untuk mengisi matriks jarak lengkap K_n.</li>
    <li>Matriks hasil otomatis memenuhi ketaksamaan segitiga (menjadi TSP metrik!).</li>
    <li>Setelah urutan kunjungan toko ditemukan, terjemahkan kembali tiap lompatan ke lintasan jalan sebenarnya.</li>
    <li>Keterhubungan langsung antara metode jarak terpendek (dipakai juga pada CPP) dan TSP.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan metrik (metric closure) mengubah graf berbobot terhubung G menjadi graf lengkap K_n di mana bobot tiap sisi {u, v} sama dengan dist_G(u, v).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W_metrik(u, v) = dist_G(u, v) &gt;= 0 (dijamin memenuhi ketaksamaan segitiga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 4 toko terhubung seperti huruf Y atau jalur lintasan A-B(2)-C(3)-D(4), tidak ada sisi langsung A-D. Pada penutupan metrik, w(A,D) diisi 2+3+4 = 9 km, sehingga seluruh metode TSP (termasuk NN &amp; 2-opt) langsung dapat diterapkan. Latihan: Jika suatu kurir memakai rute A-D di penutupan metrik, jalan mana yang sebenarnya dilalui di peta? Kunci: Jalan A-B-C-D (sepanjang 9 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pembentukan matriks; detail algoritma Dijkstra menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3.A, Bab 4.C, dan Buku 27. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyatakan 'tidak ada rute keliling' saat dua toko tak punya jalan langsung, padahal kendaraan boleh lewat jalan perantara.</p>
  </details>

  <details>
  <summary><h3>C. Menangani perbandingan biaya: layani semua jalan (CPP) vs hanya pelanggan (TSP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif berapa kilometer yang dihemat bila perusahaan berpindah dari layanan menyusuri semua jalan (CPP) ke hanya mendatangi titik pemesan (TSP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih jarak dan persentase penghematan antara model layanan rutin CPP dan model layanan sesuai pesanan TSP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada layanan rutin (misal pamflet ke semua rumah): CPP wajib.</li>
    <li>Pada layanan pesanan (misal kurir paket ke 5 alamat tertentu): cukup TSP pada penutupan metrik.</li>
    <li>Semakin sedikit titik pemesan dibanding total jalan, semakin besar penghematan TSP vs CPP.</li>
    <li>Sebaliknya, bila hampir setiap rumah memesan, jarak TSP mulai mendekati jarak CPP.</li>
    <li>Membantu manajemen memutuskan ambang peralihan mode operasional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penghematan layanan membandingkan biaya rute sesuai pesanan W(TSP_pesanan) terhadap biaya sapu seluruh wilayah W(CPP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hemat(%) = [W(CPP) - W(TSP_pesanan)] / W(CPP) * 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika menyusuri seluruh jalan lingkungan (CPP) berjarak 25 km tetapi hari itu hanya ada 4 pelanggan dengan rute TSP penutupan metrik 14 km, perusahaan menghemat 11 km (44%). Latihan: Jika hari berikutnya hampir semua rumah di seluruh jalan memesan barang, model mana yang lebih akurat? Kunci: Model CPP (mendekati layanan seluruh ruas jalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan konseptual dan aritmetika sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat relevan dengan kajian kasus rute kurir di Bab 18. Sumber: Rosen (2019), §10.5-10.6; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan TSP selalu lebih murah pada setiap situasi tanpa mengecek apakah semua ruas memang wajib dilayani.</p>
  </details>

  <details>
  <summary><h3>D. Skenario hibrida: layanan surat jalan + pengambilan paket khusus</h3></summary>
  <p><strong>Catatan:</strong> Memadukan keduanya ketika petugas harus melewati semua jalan sekaligus menjemput barang di beberapa titik prioritas di awal rute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan dua tahap sederhana (jemput prioritas -&gt; sisanya CPP) dan menghitung total biayanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila tidak ada kendala urutan waktu: cukup selesaikan CPP (semua titik pasti terlewati!).</li>
    <li>Bila ada kendala titik prioritas sebelum jam tertentu: kunjungi titik prioritas dengan jalur TSP pendek dulu, lalu lanjutkan sisa jalan dengan CPP.</li>
    <li>Catat ruas jalan yang sudah terlewati pada tahap prioritas agar tidak dihitung ulang sebagai kewajiban.</li>
    <li>Bandingkan selisih jarak akibat kendala waktu prioritas.</li>
    <li>Praktis untuk operasional kurir harian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute hibrida berprioritas memisahkan perjalanan menjadi segmen penjemputan berbatas waktu diikuti penyelesaian sisa ruas wajib.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W_hibrida = W(segmen prioritas) + W(RPP untuk ruas sisa yang belum terlewati).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf W(G) = 20 km (Eulerian), jika ada 2 titik prioritas di awal yang memaksa pengulangan 2 km untuk kembali ke cabang yang belum terlewati, biaya 'harga prioritas' adalah tepat 2 km (total 22 km). Latihan: Jika tidak ada kendala urutan waktu, apakah semua simpul otomatis sudah dikunjungi oleh rute CPP pada graf terhubung? Kunci: Ya (selama tidak ada simpul terisolasi berderajat 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Skenario manual kecil tanpa algoritma VRPTW lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan konsep RPP Bab 9.E. Sumber: Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan dua perjalanan terpisah penuh (TSP lalu CPP ulang dari nol) sehingga jalan yang sama ditempuh berulang tanpa perlu.</p>
  </details>

  <details>
  <summary><h3>E. Lembar kerja diagnosis cepat masalah perutean</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa satu halaman untuk mengenali jenis soal (CPP, TSP, terbuka/tertutup, metrik/umum) lalu memilih metode penyelesaian tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis soal perutean tak dikenal dalam 30 detik dan menyusun rencana penyelesaian lengkap tanpa salah model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: yang wajib dilewati semua SISI (CPP) atau semua SIMPUL (TSP)?</li>
    <li>Pertanyaan 2: wajib kembali ke awal (tertutup) atau bebas berakhir di mana saja (terbuka)?</li>
    <li>Pertanyaan 3: apakah jalan satu arah (berarah) atau dua arah (tak berarah)?</li>
    <li>Pertanyaan 4: untuk CPP -&gt; cek O(G) &amp; gang buntu; untuk TSP -&gt; cek n, simetri, &amp; LB.</li>
    <li>Pertanyaan 5: jalankan verifikasi akhir (derajat genap &amp; W(G)+W(R) untuk CPP; n sisi &amp; penutup untuk TSP).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar diagnosis perutean adalah prosedur klasifikasi baku sebelum memulai perhitungan numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Objek -&gt; Tertutup/Terbuka -&gt; Arah -&gt; Metode -&gt; Verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal meminta rute truk pengantar galon ke 5 depot lalu pulang ke pabrik (dua arah, tidak wajib lewat semua jalan). Diagnosis: TSP tertutup simetris, n=5 =&gt; enumerasi 12 rute + cek 6*W(K_5). Latihan: Diagnosis soal inspeksi jalan setapak taman untuk kembali ke gerbang utama. Kunci: CPP tertutup tak berarah =&gt; hitung O(G), reduksi jalan buntu, matching minimum, lalu W(G)+W(R).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat bantu disiplin kerja untuk seluruh materi Buku 29.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi kajian kasus utuh di Bab 18. Sumber: Rosen (2019), §10.5-10.6; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai menghitung jarak sebelum memastikan apakah soal meminta rute tertutup atau terbuka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rute kurir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup enam subbab yang membandingkan kedua masalah klasik (CPP dan TSP) pada satu wilayah pengiriman kurir yang sama: layanan sebar brosur ke seluruh ruas jalan (CPP) versus antar paket ke 5 alamat tetap (TSP).</p>

  <details>
  <summary><h3>A. Deskripsi peta wilayah layanan dan dua skenario kurir</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan satu jaringan jalan 6 persimpangan (A, B, C, D, E, F) dengan 9 ruas jalan dua arah beserta bobot panjang dalam km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan jaringan jalan wilayah layanan ke graf berbobot, menghitung W(G), dan memisahkan dua kebutuhan operasional kurir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul: A (kantor kurir), B, C, D, E, F.</li>
    <li>Ruas jalan (9 sisi): AB(2), BC(3), CD(2), DE(4), EF(3), FA(2), BE(5), CF(4), dan CE(2).</li>
    <li>Cek total bobot seluruh ruas: W(G) = 2+3+2+4+3+2+5+4+2 = 27 km.</li>
    <li>Skenario 1 (CPP): kurir menyebar brosur ke seluruh rumah di sepanjang seluruh 9 ruas jalan lalu kembali ke A.</li>
    <li>Skenario 2 (TSP): kurir mengantar paket kilat hanya ke 4 pelanggan (B, C, E, F) plus kantor A (n=5 simpul).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah layanan bersama adalah graf G = (V, E, w) yang dianalisis melalui dua lensa berbeda: CPP (semua sisi) dan TSP (subset simpul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Derajat tiap simpul: A=2 (B,F), B=3 (A,C,E), C=4 (B,D,E,F), D=2 (C,E), E=4 (B,C,D,F), F=3 (A,C,E). Cek: 2+3+4+2+4+3 = 18 = 2*9 sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari perhitungan derajat langsung terlihat himpunan simpul ganjil hanya O(G) = {B, F} (tepat 2 simpul!). Latihan: Mengapa simpul C dan E tidak masuk O(G)? Kunci: Karena keduanya berderajat 4 (genap).</p>
  <h4>Batas Cakupan</h4>
  <p>Jaringan dua arah dengan jarak tetap tanpa kemacetan waktu nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1.B, 2.B, dan 17.C. Sumber: Rosen (2019), §10.5-10.6; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung derajat C atau E sehingga jumlah derajat tidak sama dengan 2*9 = 18.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan Skenario 1 (sebar brosur seluruh jalan — CPP)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintasan terpendek antara dua simpul ganjil {B, F}, menggandakannya, dan menuliskan rute lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan CPP secara eksak pada peta kurir dan memverifikasi bobot seluruh langkahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>O(G) = {B, F} -&gt; hanya ada 1 cara memasangkan (B dengan F).</li>
    <li>Cek kandidat jarak B ke F: B-A-F (2+2 = 4 km), B-C-F (3+4 = 7 km), B-C-E-F (3+2+3 = 8 km), B-E-F (5+3 = 8 km).</li>
    <li>Lintasan terpendek adalah B-A-F sepanjang 4 km (2 sisi: AB dan FA).</li>
    <li>Total jarak CPP minimum = W(G) + W(R) = 27 + 4 = 31 km.</li>
    <li>Pengulangan AB dan FA menaikkan deg(B)=4, deg(F)=4, deg(A)=4 (semua genap!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi CPP wilayah layanan menggandakan ruas AB(2) dan FA(2) sehingga seluruh 6 simpul berderajat genap (A=4, B=4, C=4, D=2, E=4, F=4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W*(CPP) = W(G) + dist(B, F) = 27 + 4 = 31 km (total 9 + 2 = 11 langkah sisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu rute valid mulai dan pulang di A: A-B(2)-C(3)-D(2)-E(4)-B(5)-A(2)-F(2)-C(4)-E(2)-F(3)-A(2). Cek jumlah sisi: 11 sisi (9 asli + duplikat AB dan FA). Cek bobot: 2+3+2+4+5+2+2+4+2+3+2 = 31 km. Latihan: Jika kurir boleh selesai di F dengan mulai di B, berapa jarak minimumnya? Kunci: Tepat W(G) = 27 km (CPP terbuka, hemat 4 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada model satu kurir.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3.A, 3.E, dan 12.A. Sumber: Lippman (2022), §6.5; Bondy &amp; Murty (1976), Ch. 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih jalan pintas lewat B-C-F (7 km) alih-alih jalur terpendek B-A-F (4 km).</p>
  </details>

  <details>
  <summary><h3>C. Menyusun penutupan metrik untuk Skenario 2 (paket 5 titik — TSP)</h3></summary>
  <p><strong>Catatan:</strong> Membangun tabel jarak terpendek antar 5 titik {A, B, C, E, F} (D dilewati jika lebih pendek lewat C-E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi matriks jarak terpendek 5x5 sebagai input bagi metode TSP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak langsung: AB=2, AF=2, BC=3, BE=5, CE=2, CF=4, EF=3.</li>
    <li>Pasangan tanpa sisi langsung: AC via B (5) vs via F (6) =&gt; dist(A,C) = 5.</li>
    <li>AE via B (7) vs via F (5) =&gt; dist(A,E) = 5 (lewat A-F-E!).</li>
    <li>BF via A (4) vs via C (7) =&gt; dist(B,F) = 4 (lewat B-A-F!).</li>
    <li>Periksa apakah seluruh entri memenuhi ketaksamaan segitiga (pasti ya!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks penutupan metrik pada V' = {A, B, C, E, F} memuat 10 jarak terpendek unik antar pasangan titik layanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>10 bobot K_5: AB=2, AC=5, AE=5, AF=2, BC=3, BE=5, BF=4, CE=2, CF=4, EF=3. Total W(K_5) = 35 km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jarak A ke E lewat A-F(2)-E(3) = 5 km lebih pendek daripada lewat A-B(2)-E(5) = 7 km. Latihan: Cek ulang apakah jarak C ke E (2 km) dapat diperpendek lewat D. Kunci: Tidak; lewat C-D(2)-E(4) = 6 km &gt; 2 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya penutupan metrik untuk 5 simpul terpilih.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 17.B. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan jarak AE = 7 (lewat B) tanpa memeriksa jalur A-F-E yang hanya 5 km.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan Skenario 2 dengan NN, batas bawah LB, dan 2-opt</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan heuristik tetangga terdekat dari A lalu membuktikan kualitasnya memakai LB_deg2 dan enumerasi ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan rute TSP optimal A-B-C-E-F-A (12 km) dan membuktikan optimalitasnya lewat LB_deg2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NN dari A: A -&gt; B(2) -&gt; C(3) -&gt; E(2) -&gt; F(3) -&gt; A(2). Total = 12 km.</li>
    <li>Hitung LB_deg2 untuk K_5: A(2+2=4), B(2+3=5), C(2+3=5), E(2+3=5), F(2+3=5).</li>
    <li>Jumlah = 4 + 5 + 5 + 5 + 5 = 24 =&gt; LB_deg2 = 24 / 2 = 12 km!</li>
    <li>Karena W(NN) = 12 km tepat sama dengan LB_deg2 = 12 km, rute A-B-C-E-F-A TERBUKTI optimal global!</li>
    <li>Periksa: semua sisi pada A-B-C-E-F-A adalah jalan asli langsung tanpa perlu melompati perantara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti optimalitas lewat batas bawah terjadi ketika solusi layak mencapai nilai LB sehingga tidak ada rute lain yang dapat lebih pendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB_deg2 = (4 + 5 + 5 + 5 + 5) / 2 = 12 km == W(A-B-C-E-F-A) =&gt; optimal global (gap = 0%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh 5 langkah rute (A-B=2, B-C=3, C-E=2, E-F=3, F-A=2) merupakan sisi langsung di peta asli. Tidak ada jalan yang diulang dan kelima titik dikunjungi tepat sekali. Latihan: Jika ada paket keenam muncul di simpul D (antara C dan E), bagaimana Anda menyisipkannya? Kunci: Ganti sisi C-E(2) dengan C-D(2)-E(4) =&gt; tambahan jarak tepat (2+4)-2 = 4 km (total baru 16 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk skenario 5 titik terpilih.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 6.B, 7.A, dan 8.A. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan enumerasi 12 rute panjang padahal cek LB_deg2 = 12 km sudah membuktikan optimalitas dalam 15 detik.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan hasil CPP (31 km) versus TSP (12 km) dan analisis biaya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kedua skenario secara ekonomi dan waktu kerja menggunakan model biaya tetap + jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan selisih biaya dan waktu antara menyapu seluruh wilayah (CPP) dan mengantar ke titik pesanan (TSP).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak tempuh: CPP = 31 km vs TSP = 12 km (TSP menghemat 19 km atau 61,3%!).</li>
    <li>Dengan tarif BBM Rp2.000/km: CPP = Rp62.000 vs TSP = Rp24.000 (hemat Rp38.000/hari).</li>
    <li>Dengan kecepatan 20 km/jam: waktu jalan CPP = 93 menit vs TSP = 36 menit.</li>
    <li>Perluasan bila D ikut memesan (n=6): TSP menjadi 16 km (masih hemat 15 km / 48,4% dibanding CPP).</li>
    <li>Kesimpulan operasional: jangan pernah menyuruh kurir paket memakai rute brosur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi komparatif dua mode memetakan perbedaan jarak, biaya bahan bakar, dan durasi jalan pada wilayah geografis yang identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hemat_persen = (31 - 12) / 31 * 100% = 61,3%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selama 25 hari kerja sebulan, memilih model TSP (12 km) alih-alih mengikuti jalur rutin CPP (31 km) menghemat 25 * Rp38.000 = Rp950.000/bulan untuk satu kurir. Latihan: Bila ada 5 kurir paket dengan pola yang sama, berapa penghematan tahunan (12 bulan)? Kunci: 5 * 12 * Rp950.000 = Rp57.000.000/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tarif BBM konstan per km.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 14.E, 15.E, dan 17.C. Sumber: Rosen (2019), §10.5-10.6; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan biaya kedua mode tanpa memperhitungkan apakah titik D ikut dilayani atau tidak.</p>
  </details>

  <details>
  <summary><h3>F. Dampak penutupan ruas jalan dan penutup cakupan Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan kedua skenario ketika satu ruas utama (misalnya jembatan C-E sepanjang 2 km) ditutup untuk perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbarui solusi CPP dan TSP akibat penutupan satu sisi serta menandai batas cakupan menuju Buku 30 dan 31.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila C-E(2) ditutup: total sisi asli turun menjadi W(G) = 25 km (8 sisi).</li>
    <li>Derajat baru: C turun ke 3 (ganjil!), E turun ke 3 (ganjil!), sementara B=3 dan F=3 tetap ganjil =&gt; O(G) = {B, C, E, F} (4 simpul ganjil!).</li>
    <li>Evaluasi 3 pasangan pada G - CE: dist(B,C)=3, dist(E,F)=3, dist(B,F)=4, dist(C,E)=6 (via C-D-E), dist(B,E)=5, dist(C,F)=4.</li>
    <li>Pasangan: (1) BC+EF = 3+3 = 6; (2) BF+CE = 4+6 = 10; (3) BE+CF = 5+4 = 9. Optimal = BC+EF (6 km) =&gt; CPP baru = 25 + 6 = 31 km (tetap sama!).</li>
    <li>Untuk TSP {A,B,C,E,F}: tanpa sisi CE(2), rute lama A-B-C-E-F-A terputus; jalur alternatif A-B(2)-C(3)-D(2)-E(4)-F(3)-A(2) = 16 km (naik +4 km!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji ketahanan penutupan sisi menilai perubahan biaya optimal CPP maupun TSP saat satu ruas jalan dihapus dari graf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup C-E(2): CPP = 25 + (3+3) = 31 km; TSP baru = A-B-C-D-E-F-A = 16 km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menariknya, penutupan ruas C-E membuat W(G) turun 2 km tetapi menambah matching dari 4 km ke 6 km sehingga total jarak CPP tetap 31 km, sedangkan TSP langsung naik 4 km (dari 12 ke 16 km). Latihan: Sebutkan buku lanjutan untuk belajar kecocokan maksimum (matching) skala besar dan aliran jaringan. Kunci: Graf dua sisi &amp; kecocokan di Buku 30; aliran jaringan di Buku 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh cakupan Buku 29; algoritma Dijkstra dan Kruskal menjadi milik Buku 26–27, graf dua sisi dan kecocokan menjadi milik Buku 30, aliran jaringan menjadi milik Buku 31, dan komputasi berat NP-hard menjadi milik cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh Bab 1 hingga Bab 17. Sumber: Bondy &amp; Murty (1976), Ch. 4; Rosen (2019), §10.5-10.6; Lippman (2022), §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui himpunan simpul ganjil O(G) saat satu ruas jalan dihapus pada uji ketahanan CPP.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (1976). <em>Graph Theory with Applications</em>. Macmillan / North-Holland. ISBN 978-0-444-19451-4.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em>, ed. 5. Cengage Learning. ISBN 978-0-357-11408-7.</li>
  <li>Lippman, D. (2022). <em>Math in Society</em>, ed. 2.5 — Chapter 6: Graph Theory (§6.5 Eulerization and the Chinese Postman Problem). LibreTexts (CC BY-SA 3.0). https://math.libretexts.org/Bookshelves/Applied_Mathematics/Math_in_Society_(Lippman)/06%3A_Graph_Theory/6.05%3A_Eulerization_and_the_Chinese_Postman_Problem</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em>, ed. 8. McGraw-Hill Education. ISBN 978-1-259-67651-2. https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em>, ed. 2. Prentice Hall. ISBN 978-0-13-014400-3.</li>
</ul>
