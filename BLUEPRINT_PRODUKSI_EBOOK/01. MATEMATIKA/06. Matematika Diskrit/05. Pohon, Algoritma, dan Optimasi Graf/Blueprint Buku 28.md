<h1>Penelusuran Graf: BFS dan DFS</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> penelusuran graf lewat Breadth-First Search (BFS) dan Depth-First Search (DFS) beserta pohon penelusuran, jarak tak berbobot, deteksi siklus, graf terputus, klasifikasi sisi graf berarah, DAG, pengurutan topologis, perbandingan kompleksitas, serta kajian kasus penyebaran informasi. Penelusuran pohon berakar khusus menjadi milik Buku 25, algoritma Dijkstra (bobot tak negatif) menjadi milik Buku 27, representasi matriks/daftar menjadi milik Buku 18, dan implementasi pemrograman penuh berada di cabang Ilmu Komputer.</p>

<p><strong>Pustaka Rujukan Utama:</strong> <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen, Leiserson, Rivest, &amp; Stein (2001), <em>Introduction to Algorithms</em> (2nd ed., Ch. 22)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011), <em>Algorithms</em> (4th ed., Ch. 4.1)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed.)</a>.</p>

<details>
<summary><h2>Bab 1: Gagasan Penelusuran Graf</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menjelaskan tujuan sistematis penelusuran graf: mengunjungi setiap simpul dan memeriksa sisi yang terjangkau tanpa mengulang kunjungan. Konsep penandaan status simpul, pilihan struktur data antrean vs tumpukan, serta pembedaan batas dari Buku 25 dan Buku 27 meletakkan dasar bagi BFS dan DFS. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Tujuan penelusuran sistematis simpul dan sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penelusuran graf dibutuhkan untuk menemukan keterjangkauan, jalur, dan struktur keterhubungan secara lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunjungan tepat satu kali per simpul terjangkau.</li>
    <li>Pemeriksaan sisi insiden guna menemukan tetangga baru.</li>
    <li>Menjamin terminasi pada graf yang memuat siklus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan graf G = (V, E) dan simpul asal s ∈ V, penelusuran graf (graph traversal) memetakan himpunan semua simpul v yang memiliki lintasan dari s ke v (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari simpul asal s, periksa seluruh tetangga yang belum pernah ditandai, lalu lanjutkan mengikuti aturan antrean atau tumpukan hingga habis.</p>
  <ul>
    <li>Tetapkan simpul awal s.</li>
    <li>Catat setiap simpul yang baru ditemukan agar tidak dikunjungi ulang.</li>
    <li>Berhenti ketika tidak ada lagi simpul aktif yang dapat dieksplorasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf lintasan P_4 = (A - B - C - D) mulai dari A, penelusuran sistematis mengunjungi keempat simpul {A, B, C, D} tepat satu kali dan memeriksa 3 sisi {AB, BC, CD}.</p>
  <ul>
    <li>Latihan: daftar semua simpul yang terjangkau dari A pada graf G = ({A,B,C,D}, {AB, CD}) (hanya {A, B}).</li>
    <li>Latihan: sebutkan mengapa tanpa penanda kunjungan, graf segitiga A-B-C-A dapat berputar tanpa henti.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas gagasan umum penelusuran graf; penelusuran pohon berakar khusus (preorder, inorder, postorder) menjadi milik Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum membedakan mekanisme BFS (Bab 2) dan DFS (Bab 3). Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Penanda tiga warna: belum dikunjungi, sedang diproses, selesai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konvensi tiga status simpul (putih, abu-abu, hitam) untuk melacak kemajuan penelusuran secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Putih: simpul belum ditemukan sama sekali.</li>
    <li>Abu-abu: simpul sudah ditemukan dan sedang berada di antrean atau tumpukan rekursi.</li>
    <li>Hitam: seluruh tetangga simpul telah selesai diperiksa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi CLRS memberi status color[u] ∈ {PUTIH, ABU-ABU, HITAM} pada setiap simpul u ∈ V sehingga tepat saat u ditemukan pertama kali, warnanya berubah dari putih menjadi abu-abu (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui status simpul tepat ketika ia dimasukkan ke struktur kerja (bukan saat dikeluarkan) guna mencegah duplikasi entri.</p>
  <ul>
    <li>Inisialisasi seluruh simpul ke warna PUTIH.</li>
    <li>Ubah PUTIH → ABU-ABU saat simpul pertama kali ditemukan.</li>
    <li>Ubah ABU-ABU → HITAM setelah seluruh daftar tetangganya selesai dipindai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf segitiga {A, B, C}, saat mulai dari A: A menjadi ABU-ABU; ketika B dan C ditemukan dari A, keduanya menjadi ABU-ABU sebelum A berubah menjadi HITAM.</p>
  <ul>
    <li>Latihan: hitung berapa kali setiap simpul dapat berubah dari PUTIH menjadi ABU-ABU (tepat satu kali).</li>
    <li>Latihan: jelaskan arti jika masih ada simpul berwarna PUTIH saat penelusuran dari A selesai (simpul tersebut tak terjangkau dari A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model konseptual status tiga warna; tidak membahas optimasi bit-mask memori.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai seragam pada BFS (Bab 2), DFS (Bab 3), dan deteksi siklus berarah (Bab 6 dan Bab 8). Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan lazim adalah baru menandai simpul sebagai dikunjungi saat dikeluarkan dari antrean; akibatnya satu simpul dapat dimasukkan berkali-kali oleh tetangga berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh urutan daftar ketetanggaan (adjacency list)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bahwa urutan kunjungan penelusuran tidak selalu tunggal karena bergantung pada urutan tetangga pada tiap simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi alfabetis atau numerik menaik membuat jejak penelusuran deterministik.</li>
    <li>Dua urutan berbeda sama-sama sah selama mematuhi aturan antrean/tumpukan.</li>
    <li>Struktur pohon penelusuran dapat berubah tanpa mengubah keterjangkauan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Representasi daftar ketetanggaan Adj[u] menentukan urutan tetangga v yang diperiksa ketika simpul u diproses (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memulai penelusuran manual, urutkan setiap daftar tetangga secara alfabetis (A, B, C, ...) agar langkah mudah diaudit.</p>
  <ul>
    <li>Tulis daftar tetangga tiap simpul dalam urutan menaik.</li>
    <li>Ikuti urutan itu secara konsisten di seluruh langkah penelusuran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf bintang dengan pusat A dan daun {B, C, D}, urutan Adj[A] = [B, C, D] memberi kunjungan A-B-C-D, sedangkan [D, C, B] memberi A-D-C-B. Keduanya benar.</p>
  <ul>
    <li>Latihan: berikan dua urutan kunjungan BFS yang sama-sama sah dari A pada siklus C_4 (A-B-C-D-A): A, B, D, C dan A, D, B, C.</li>
    <li>Latihan: jelaskan apa yang tetap tidak berubah walau urutan tetangga diacak (jarak minimum tiap simpul dari A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cara membangun struktur data daftar ketetanggaan dalam kode program.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin urutan baku untuk tabel langkah Bab 9 dan latihan Bab 13–14. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan prinsip antrean FIFO dan tumpukan LIFO</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua struktur kendali utama yang membedakan BFS (melebar) dan DFS (mendalam).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FIFO (First-In, First-Out): simpul tertua di antrean diproses lebih dulu → penelusuran berlapis (BFS).</li>
    <li>LIFO (Last-In, First-Out): simpul terbaru di tumpukan diproses lebih dulu → penelusuran menukik (DFS).</li>
    <li>Pergantian struktur kendali saja sudah mengubah pola penelusuran secara menyeluruh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Antrean Q melayani operasi enqueue di belakang dan dequeue di depan (FIFO), sedangkan tumpukan S melayani push dan pop di puncak yang sama (LIFO) (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih antrean saat Anda ingin menjamin lapisan jarak terdekat; pilih tumpukan saat ingin menelusuri satu cabang sampai ujung sebelum mundur.</p>
  <ul>
    <li>Catat isi antrean/tumpukan pada setiap langkah.</li>
    <li>Pastikan ujung pengambilan sesuai aturan (depan untuk BFS, puncak untuk DFS).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika B lalu C dimasukkan ke wadah dari A, antrean (BFS) akan mengeluarkan B lebih dulu dan kemudian C sebelum anak-anak B diproses. Tumpukan (DFS) dengan urutan push C lalu B juga mengambil B, tetapi langsung menyelami tetangga B sebelum menyentuh C.</p>
  <ul>
    <li>Latihan: dari isi wadah [B, C, D] (B masuk pertama, D masuk terakhir), sebutkan elemen yang keluar duluan pada antrean (B) dan pada tumpukan (D).</li>
    <li>Latihan: hubungkan BFS dengan gelombang air dan DFS dengan penjelajahan lorong labirin.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan logika konseptual FIFO/LIFO; implementasi array/linked list berada di cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda inti antara Bab 2 (BFS) dan Bab 3 (DFS). Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan terhadap Dijkstra dan penelusuran pohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan kapan penelusuran BFS/DFS sudah cukup dan kapan harus beralih ke algoritma berbobot atau penelusuran pohon.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>BFS menjamin jalur terpendek hanya bila semua sisi tak berbobot (bobot seragam = 1).</li>
    <li>Jalur terpendek graf berbobot tak negatif menjadi milik Dijkstra (Buku 27).</li>
    <li>Penelusuran khusus pohon biner/berakar menjadi milik Buku 25.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika bobot sisi bervariasi w(e) &gt; 0, jumlah sisi paling sedikit (BFS) belum tentu sama dengan jumlah bobot terkecil (Dijkstra) (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa label sisi sebelum memilih BFS: jika semua sisi tanpa bobot, pakai BFS; jika berbobot berbeda, pindah ke Buku 27.</p>
  <ul>
    <li>Cek apakah graf berlabel bobot numerik tidak seragam.</li>
    <li>Jika ya, catat bahwa Buku 28 tidak menjamin optimalitas bobot.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalur A-C langsung memiliki bobot 10 (1 sisi), sedangkan A-B-C memiliki bobot 2 + 3 = 5 (2 sisi). BFS memilih A-C (1 sisi), padahal jalur terpendek berbobot adalah A-B-C (bobot 5).</p>
  <ul>
    <li>Latihan: tentukan algoritma yang tepat untuk mencari rute transit paling sedikit antar stasiun (BFS).</li>
    <li>Latihan: tentukan algoritma yang tepat untuk mencari rute tol termurah (Dijkstra, Buku 27).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kebersihan batas materi antar buku dalam rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar pembaca langsung ke mekanisme BFS pada Bab 2. Sumber: Sedgewick &amp; Wayne (2011).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan memakai BFS mentah untuk mengklaim jarak terpendek pada peta berbobot kilometer berbeda; selalu periksa asumsi bobot seragam.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan notasi baku penelusuran graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan simbol G = (V, E), color[u], d[u], f[u], π[u], Q, dan S agar konsisten sepanjang seluruh bab.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V dan E: himpunan simpul dan sisi; |V| = n dan |E| = m.</li>
    <li>Adj[u]: daftar tetangga yang dapat dijangkau satu langkah dari u.</li>
    <li>color, d, f, π: empat atribut status utama tiap simpul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi notasi mencegah ambiguitas saat beralih dari pseudokode konseptual ke tabel pelacakan manual (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu tabel legenda notasi di tepi catatan bila mengerjakan soal graf berukuran ≥ 7 simpul.</p>
  <ul>
    <li>Tulis definisi d[u] (jarak pada BFS, waktu temuan pada DFS).</li>
    <li>Bedakan antrean Q (FIFO) dan tumpukan S (LIFO).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemakaian: pada graf K_4, n = |V| = 4, m = |E| = 6, sehingga setiap Adj[u] berisi tepat 3 simpul.</p>
  <ul>
    <li>Latihan: sebutkan dua arti berbeda simbol d[u] antara Bab 2 (jarak) dan Bab 3 (waktu temuan).</li>
    <li>Latihan: cek berapa nilai m pada graf bintang 6 simpul (5 sisi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyeragamkan notasi untuk lingkup Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan standar simbol yang dipakai di seluruh Bab 2–18. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: BFS Langkah demi Langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara kerja Breadth-First Search (BFS) secara operasional menggunakan antrean FIFO, dari inisialisasi simpul asal hingga pelacakan gerak antrean, pencatatan jarak d[v], dan pohon pendahulu π[v]. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Inisialisasi antrean, jarak d[s] = 0, dan pendahulu π[u]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan empat larik status BFS secara bersih sebelum iterasi pertama dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>d[s] = 0 dan d[u] = ∞ untuk semua u ≠ s.</li>
    <li>color[s] = ABU-ABU dan color[u] = PUTIH untuk semua u ≠ s.</li>
    <li>π[u] = NIL untuk semua u ∈ V, dan Q = [s].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi awal BFS(G, s), hanya simpul asal s yang berstatus ABU-ABU di dalam antrean Q dengan jarak d[s] = 0 (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel berisi kolom Simpul, Warna, d[u], dan π[u], lalu isi baris inisialisasi sebelum masuk perulangan.</p>
  <ul>
    <li>Tulis d[s] = 0 dan warna ABU-ABU pada simpul asal.</li>
    <li>Pastikan seluruh simpul lain masih PUTIH, jarak ∞, dan pendahulu NIL.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf 5 simpul {A, B, C, D, E} mulai dari A: Q = [A], d = {A:0, B:∞, C:∞, D:∞, E:∞}, π = {semua: NIL}.</p>
  <ul>
    <li>Latihan: tuliskan keadaan awal BFS(G, C) untuk graf 4 simpul {A, B, C, D} (Q = [C], d[C] = 0, lainnya ∞).</li>
    <li>Latihan: sebutkan mengapa jarak awal u ≠ s diset ∞ alih-alih 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas tahap inisialisasi satu simpul asal.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dilanjutkan oleh aturan iterasi antrean pada Subbab 2B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Siklus dequeue, pemindaian tetangga, dan enqueue simpul baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah inti BFS dengan mengeluarkan simpul depan u dan memasukkan semua tetangga putihnya ke belakang antrean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil u = dequeue(Q).</li>
    <li>Untuk tiap v ∈ Adj[u]: jika color[v] = PUTIH, set color[v] = ABU-ABU, d[v] = d[u] + 1, π[v] = u, lalu enqueue(Q, v).</li>
    <li>Setelah semua tetangga u diperiksa, set color[u] = HITAM.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sisi tak berarah dipindai paling banyak dua kali (sekali dari tiap ujung), dan setiap simpul masuk-keluar antrean paling banyak satu kali (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga antrean selalu terurut dari jarak terkecil ke terbesar di setiap iterasi.</p>
  <ul>
    <li>Selalu perbarui d[v], π[v], dan warna SEBELUM melanjutkan ke tetangga berikutnya.</li>
    <li>Tandai u HITAM tepat ketika loop tetangga u berakhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf G = ({A,B,C,D,E}, {AB, AC, BD, CE}), mulai dari A. Langkah 1: dequeue A → enqueue B, C (d[B]=1, d[C]=1, π=A), Q=[B, C]. Langkah 2: dequeue B → enqueue D (d[D]=2, π[D]=B), Q=[C, D]. Langkah 3: dequeue C → enqueue E (d[E]=2, π[E]=C), Q=[D, E].</p>
  <ul>
    <li>Latihan: lanjutkan langkah 4 dan 5 hingga antrean kosong (dequeue D, lalu dequeue E; tidak ada simpul putih baru).</li>
    <li>Latihan: sebutkan urutan kunjungan lengkap (A, B, C, D, E).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penelusuran manual tanpa kode bahasa tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti ekspansi berlapis pada Subbab 2C. Sumber: Rosen (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan lupa mengubah warna tetangga v menjadi ABU-ABU saat enqueue; jika ditunda, simpul yang memiliki dua orang tua akan masuk antrean dua kali.</p>

  </details>

  <details>
  <summary><h3>C. Jaminan penjelajahan berlapis (level-by-level)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sifat kunci BFS bahwa seluruh simpul berjarak k diproses tuntas sebelum simpul berjarak k + 1 dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian antrean: Q selalu hanya memuat nilai jarak d dan d + 1 secara berurutan.</li>
    <li>Urutan penemuan simpul selalu tak menurun menurut jarak d[v].</li>
    <li>Lapisan L_0 = {s}, L_1 = tetangga s, L_2 = tetangga baru dari L_1, dst.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat FIFO memastikan jika v_1 ditemukan sebelum v_2 maka d[v_1] ≤ d[v_2] sepanjang seluruh eksekusi BFS (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan simpul menurut nilai d[v] untuk memvisualisasikan cincin gelombang BFS.</p>
  <ul>
    <li>Catat lapisan L_k = {v ∈ V : d[v] = k}.</li>
    <li>Pastikan tidak ada sisi graf tak berarah yang melompati dua lapisan (selisih |d[u] - d[v]| ≤ 1).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari graf Subbab 2B: L_0 = {A}, L_1 = {B, C}, L_2 = {D, E}. Setiap sisi {AB, AC, BD, CE} hanya menghubungkan lapisan bersebelahan.</p>
  <ul>
    <li>Latihan: tambahkan sisi {BC} pada graf tadi; cek selisih lapisan |d[B] - d[C]| = |1 - 1| = 0 (sah!).</li>
    <li>Latihan: jelaskan mengapa sisi {AD} tidak mungkin ada bila d[D] = 2 (seharusnya D ditemukan di L_1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada graf tak berarah; pada digraf sisi mundur dapat melompat kembali ke lapisan lebih kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pembuktian jarak terpendek Bab 5. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Jejak lengkap pada graf contoh 6 simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan satu penelusuran BFS utuh pada graf tak berarah 6 simpul yang memuat siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf: V = {A, B, C, D, E, F}, E = {AB, AC, BC, BD, CE, DF, EF}.</li>
    <li>Urutan alfabetis pada setiap daftar tetangga.</li>
    <li>Verifikasi status akhir: 6 simpul HITAM, Q kosong.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penelusuran lengkap menghasilkan urutan kunjungan deterministik A → B → C → D → E → F beserta nilai d dan π tunggal (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat kolom Langkah, Simpul Dequeue, Tetangga Baru Enqueue, dan Isi Antrean Sesudahnya.</p>
  <ul>
    <li>Dequeue A → tambah B(1,A), C(1,A); Q=[B,C].</li>
    <li>Dequeue B → C sudah abu-abu (lewati), tambah D(2,B); Q=[C,D].</li>
    <li>Dequeue C → tambah E(2,C); Q=[D,E].</li>
    <li>Dequeue D → tambah F(3,D); Q=[E,F].</li>
    <li>Dequeue E → F sudah abu-abu (lewati); Q=[F]. Dequeue F → selesai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil akhir: d = {A:0, B:1, C:1, D:2, E:2, F:3} dan π = {A:NIL, B:A, C:A, D:B, E:C, F:D}. Jalur dari A ke F adalah A-B-D-F (3 sisi).</p>
  <ul>
    <li>Latihan: periksa apakah ada jalur lain panjang 3 dari A ke F (ada: A-C-E-F).</li>
    <li>Latihan: sebutkan sisi mana yang tidak masuk pohon BFS ({BC, EF}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Satu contoh utama sebagai acuan perbandingan dengan DFS pada Bab 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan rujukan silang bagi Bab 4 (pohon penelusuran) dan Bab 11 (perbandingan BFS vs DFS). Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>E. Rekonstruksi jalur dari s ke t melalui pendahulu π</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri balik penunjuk orang tua π[v] untuk membangun jalur terpendek eksplisit dari simpul asal s ke tujuan t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari t, lalu bergerak ke π[t], π[π[t]], hingga mencapai s.</li>
    <li>Balikkan urutan simpul agar terbaca dari s ke t.</li>
    <li>Jika d[t] = ∞ (π[t] = NIL dan t ≠ s), maka t tak terjangkau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang jalur hasil telusur balik pendahulu π selalu tepat sama dengan d[t] sisi (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti rantai π mundur dari tujuan sampai menemukan s, lalu balik arah panahnya.</p>
  <ul>
    <li>Periksa d[t] &lt; ∞ terlebih dahulu.</li>
    <li>Telusuri mundur t → π[t] → ... → s dan balik urutannya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari graf 6 simpul Subbab 2D dengan tujuan t = F: F ← π[F]=D ← π[D]=B ← π[B]=A. Dibalik menjadi A → B → D → F (panjang 3 = d[F]).</p>
  <ul>
    <li>Latihan: rekonstruksi jalur A ke E pada graf 2D (A → C → E, panjang 2).</li>
    <li>Latihan: jelaskan apa yang terjadi bila π[t] = NIL saat t ≠ s (tidak ada jalur).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rekonstruksi menghasilkan satu jalur terpendek; pencacahan seluruh jalur terpendek tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka pembandingan dengan penelusuran mendalam DFS pada Bab 3. Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan urutan jalur dibalik dari tujuan ke asal; kesalahan umum ialah melaporkan F-D-B-A sebagai jalur dari A ke F.</p>

  </details>

  <details>
  <summary><h3>F. Uji variasi urutan simpul asal BFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati bagian mana dari hasil BFS yang berubah dan mana yang tetap invarian saat simpul awal diganti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kunjungan dan pohon pendahulu π berubah mengikuti simpul asal s.</li>
    <li>Jumlah simpul terjangkau |V_s| dalam komponen yang sama tetap sama.</li>
    <li>Jarak d[v] = δ(s, v) selalu mengukur jarak dari sumber s yang baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah simpul awal pada komponen terhubung tetap menjangkau seluruh anggota komponen dalam waktu O(|V| + |E|) (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan BFS singkat dari simpul lain pada graf yang sama lalu bandingkan dua tabel profil jaraknya.</p>
  <ul>
    <li>Pilih simpul ujung sebagai sumber kedua.</li>
    <li>Bandingkan nilai eksentrisitas ε(s_1) dan ε(s_2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf 6 simpul Bab 2D: dari s = A diperoleh d[F] = 3 dan ε(A) = 3; jika dimulai dari s = B (Adj[B]=[A,C,D]), didapat d[F] = 2 (B-D-F) dan ε(B) = 2.</p>
  <ul>
    <li>Latihan: cek jarak simetris δ(A, F) vs δ(F, A) pada graf tak berarah (sama-sama 3).</li>
    <li>Latihan: apakah simetri berlaku pada digraf? (tidak selalu).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada graf tak berarah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan intuisi diameter graf untuk Bab 5. Sumber: Rosen (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: DFS Langkah demi Langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme Depth-First Search (DFS) yang menelusuri satu cabang sedalam mungkin sebelum melakukan backtrack. Pembahasan mencakup versi rekursif maupun tumpukan iteratif, pencatatan waktu temuan/selesai (d[u]/f[u]), serta perbandingan jejak langsung dengan graf 6 simpul Bab 2D. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Mekanisme menyelam dalam dan kembali (backtracking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alur dasar DFS: pilih satu tetangga putih, teruskan hingga buntu, lalu mundur ke simpul sebelumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari BFS, DFS tidak menyelesaikan seluruh tetangga simpul asal dulu.</li>
    <li>Backtrack terjadi ketika seluruh tetangga simpul aktif sudah tidak berwarna putih.</li>
    <li>Proses berlanjut dari simpul sebelumnya sampai tumpukan kembali kosong.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip DFS adalah selalu memperluas sisi dari simpul yang paling baru ditemukan selama masih memiliki tetangga putih yang belum dijelajahi (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti rantai tetangga pertama yang masih putih secara berurutan; hanya mundur satu langkah bila menemui jalan buntu.</p>
  <ul>
    <li>Kunjungi simpul u dan tandai ABU-ABU.</li>
    <li>Lompat langsung ke tetangga putih pertama v dari Adj[u].</li>
    <li>Jika tidak ada tetangga putih tersisa, tandai u HITAM dan kembali ke π[u].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan bercabang A-B-C dan A-D: mulai dari A, DFS menyelam A → B → C (buntu, tandai C hitam), backtrack ke B (hitam), backtrack ke A, baru menyelam ke D (hitam), lalu A (hitam).</p>
  <ul>
    <li>Latihan: bandingkan urutan kunjungan contoh di atas terhadap BFS (BFS: A, B, D, C; DFS: A, B, C, D).</li>
    <li>Latihan: sebutkan titik backtrack pertama pada pohon contoh.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada intuisi gerak menyelam dan kembali; implementasi kode berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi bentuk rekursif dan iteratif pada Subbab 3B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. DFS rekursif dan DFS iteratif dengan tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pemanggilan rekursif DFS-VISIT(u) dengan simulasi tumpukan eksplisit LIFO.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekursi menggunakan call stack otomatis untuk mengingat titik backtrack.</li>
    <li>Versi iteratif memakai tumpukan eksplisit S dengan urutan push terbalik agar sesuai alfabet.</li>
    <li>Perbedaan kecil: versi iteratif kadang memasukkan simpul yang sama dua kali bila penandaan dilakukan saat pop.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DFS-VISIT(u) menandai u ABU-ABU, memanggil DFS-VISIT(v) secara rekursif untuk setiap v putih di Adj[u], lalu menandai u HITAM saat kembali (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pengerjaan manual, ikuti struktur call stack vertikal atau catat push/pop secara konsisten.</p>
  <ul>
    <li>Tulis daftar simpul yang sedang aktif di tumpukan.</li>
    <li>Untuk menyamai urutan alfabet versi rekursif dalam versi iteratif, push tetangga dari urutan terbesar ke terkecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika Adj[A] = [B, C], pada versi iteratif kita push C dulu lalu B sehingga tumpukan [C, B] (puncak B). Pop pertama langsung mengeluarkan B, persis seperti panggilan rekursif pertama DFS-VISIT(B).</p>
  <ul>
    <li>Latihan: jika Adj[A] = [B, D, E], tuliskan urutan push agar pop pertama adalah B (E, D, B).</li>
    <li>Latihan: jelaskan kapan tumpukan iteratif menyusut (saat tidak ada tetangga putih tersisa).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko stack overflow memori spesifik bahasa pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca mencatat cap waktu pada Subbab 3C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menukar urutan push pada DFS iteratif bila tujuannya mencocokkan jejak rekursif alfabetis.</p>

  </details>

  <details>
  <summary><h3>C. Cap waktu penemuan d[u] dan penyelesaian f[u]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat pasangan cap waktu (d[u]/f[u]) untuk menangkap struktur kurung bersarang (parenthesis structure) dalam DFS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penghitung global time dimulai dari 0 dan naik 1 setiap kali simpul ditemukan atau diselesaikan.</li>
    <li>d[u]: waktu saat u berubah PUTIH → ABU-ABU.</li>
    <li>f[u]: waktu saat u berubah ABU-ABU → HITAM (selalu berlaku d[u] &lt; f[u]).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Kurung (Parenthesis Theorem): untuk setiap dua simpul u dan v, interval [d[u], f[u]] dan [d[v], f[v]] saling lepas sepenuhnya atau salah satunya termuat penuh di dalam yang lain (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan time tepat dua kali per simpul, sehingga pada graf |V| simpul nilai f terbesar tepat sama dengan 2|V|.</p>
  <ul>
    <li>Set time += 1; d[u] = time saat masuk ke u.</li>
    <li>Set time += 1; f[u] = time tepat sebelum keluar dari u.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan A-B-C: masuk A (1), masuk B (2), masuk C (3), keluar C (4), keluar B (5), keluar A (6). Interval: A=[1,6], B=[2,5], C=[3,4]. Nilai akhir time = 6 = 2×3.</p>
  <ul>
    <li>Latihan: cek apakah interval [2,5] dan [3,4] bersarang (ya, C adalah keturunan B).</li>
    <li>Latihan: berapa nilai f terbesar pada graf 6 simpul (12).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghitungan d[u]/f[u]; penerapannya untuk klasifikasi sisi berarah dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat kunci bagi deteksi siklus (Bab 6) dan klasifikasi sisi graf berarah (Bab 8). Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Sering terjadi salah hitung lupa menaikkan time ketika backtrack; ingat bahwa setiap simpul wajib memakan tepat dua angka (satu masuk, satu keluar).</p>

  </details>

  <details>
  <summary><h3>D. Jejak lengkap pada graf contoh 6 simpul yang sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri graf 6 simpul yang sama persis dengan Bab 2D menggunakan DFS agar kontrasnya terlihat tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf: V = {A,B,C,D,E,F}, E = {AB, AC, BC, BD, CE, DF, EF}.</li>
    <li>Aturan urutan alfabetis.</li>
    <li>Pencatatan d[u]/f[u] dan perbandingan jalur A ke F dibanding BFS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DFS menyelam dalam satu lintasan panjang A → B → C → E → F → D sebelum kembali ke A (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat waktu masuk dan keluar setiap simpul secara berurutan.</p>
  <ul>
    <li>A(1) → B(2) → C(3) → E(4) → F(5) → D(6).</li>
    <li>D tidak punya tetangga putih → tutup D(7).</li>
    <li>Kembali ke F → tutup F(8), E(9), C(10), B(11), A(12).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil akhir: urutan temuan A, B, C, E, F, D. Jalur pohon DFS dari A ke F adalah A-B-C-E-F (4 sisi), lebih panjang dibanding jalur terpendek BFS (A-B-D-F, 3 sisi)!</p>
  <ul>
    <li>Latihan: sebutkan sisi mana yang bukan sisi pohon DFS ({AC, BD}).</li>
    <li>Latihan: verifikasi bahwa interval D=[6,7] berada di dalam F=[5,8].</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memakai graf contoh yang sama dengan Bab 2D untuk perbandingan langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Dianalisis lebih lanjut sebagai perbandingan struktur pohon pada Bab 4 dan Bab 11. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Sifat urutan kunjungan DFS dan ketidakjaminan jalur terpendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan mengapa DFS tidak boleh dipakai untuk mencari jalur terpendek meski tetap andal menentukan keterjangkauan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DFS menemukan satu jalur sah dari s ke t, tetapi bukan tentu yang terpendek.</li>
    <li>Pada contoh 6 simpul, DFS menemukan jalur panjang 4 alih-alih panjang 3.</li>
    <li>Kekuatan DFS terletak pada deteksi siklus, struktur bersarang, dan efisiensi memori cabang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena DFS memilih cabang pertama hingga buntu tanpa membandingkan jarak, ia tidak memiliki sifat optimalitas lapisan jarak (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan DFS untuk pertanyaan ya/tidak ('apakah t terjangkau?') dan BFS untuk pertanyaan kuantitatif ('berapa jarak minimum ke t?').</p>
  <ul>
    <li>Cocokkan tujuan masalah sebelum memilih algoritma.</li>
    <li>Pada graf ber-siklus, jangan anggap jalur pertama DFS sebagai rute terpendek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf C_4 = (A-B-C-D-A), DFS dari A dengan urutan [B, D] menghasilkan jalur ke D sepanjang 3 (A-B-C-D), padahal jarak sebenarnya hanya 1 (A-D).</p>
  <ul>
    <li>Latihan: berikan contoh graf 3 simpul tempat DFS dari A ke C menghasilkan panjang 2 alih-alih 1 (segitiga A-B-C-A).</li>
    <li>Latihan: sebutkan satu keunggulan DFS dibanding BFS pada graf pohon sangat lebar (pemakaian memori lebih kecil).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas iterative deepening DFS (IDDFS).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan mempersiapkan pembangunan pohon penelusuran pada Bab 4. Sumber: Sedgewick &amp; Wayne (2011).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengira penambahan tanda kunjungan otomatis membuat DFS menemukan jalur terpendek; penandaan hanya mencegah putaran tak hingga.</p>

  </details>

  <details>
  <summary><h3>F. Membaca struktur rekursi melalui pohon panggilan DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan urutan masuk-keluar pemanggilan DFS-VISIT sebagai pohon panggilan bersarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pemanggilan rekursif menjadi satu simpul dalam pohon panggilan.</li>
    <li>Daun pohon adalah simpul tanpa tetangga putih tersisa.</li>
    <li>Tinggi pohon panggilan menentukan pemakaian memori call stack.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon panggilan rekursi DFS berkorespondensi satu-ke-satu dengan pohon rentang DFS pada komponen terhubung (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis indentasi vertikal untuk memvisualisasikan kedalaman call stack selama penelusuran.</p>
  <ul>
    <li>Tambah satu tab indentasi tiap kali memanggil DFS-VISIT(v).</li>
    <li>Kurangi satu tab saat menutup simpul v.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan A-B-C: DFS(A) → indent DFS(B) → indent DFS(C) → tutup C → tutup B → tutup A. Kedalaman maksimum = 3 bingkai.</p>
  <ul>
    <li>Latihan: gambar indentasi untuk pohon bintang pusat A dengan daun B, C, D (kedalaman maksimum = 2 bingkai).</li>
    <li>Latihan: hubungkan jumlah bingkai maksimum dengan risiko stack overflow pada rantai sangat panjang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tanpa pembahasan optimasi tail-recursion compiler.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan menjembatani struktur pohon penelusuran pada Bab 4. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pohon Penelusuran</h2></summary>

<p><strong>Catatan:</strong> Setiap penelusuran BFS maupun DFS pada graf terhubung otomatis membentuk subgraf merentang berupa pohon (spanning tree). Bab ini membedah struktur pohon BFS, pohon DFS, pemisahan sisi pohon dari sisi bukan pohon, serta cara membaca leluhur dan kedalaman simpul. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Pembentukan pohon rentang dari array pendahulu π</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun subgraf pohon penelusuran G_π = (V_π, E_π) langsung dari pasangan (π[v], v).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul akar pohon adalah simpul asal s (π[s] = NIL).</li>
    <li>Himpunan sisi pohon: E_π = {(π[v], v) : v ∈ V dan π[v] ≠ NIL}.</li>
    <li>Pada graf terhubung berorde |V|, jumlah sisi pohon selalu tepat |V| - 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgraf pendahulu G_π bebas siklus dan terhubung dari akar s sehingga selalu berupa pohon berakar (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil semua baris tabel hasil BFS/DFS yang memiliki π[v] ≠ NIL lalu gambar sisi dari π[v] ke v.</p>
  <ul>
    <li>Hitung banyak simpul yang terjangkau r = |V_π|.</li>
    <li>Verifikasi bahwa tepat terdapat r - 1 sisi di dalam E_π.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari BFS Bab 2D (6 simpul): E_π = {AB, AC, BD, CE, DF}. Banyak sisi = 5 = 6 - 1. Sisa sisi graf asal = {BC, EF}.</p>
  <ul>
    <li>Latihan: bangun E_π dari DFS Bab 3D ({AB, BC, CE, EF, FD}; 5 sisi).</li>
    <li>Latihan: sebutkan mengapa pohon penelusuran tidak mungkin memuat siklus.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada komponen terhubung yang memuat s; hutan penelusuran untuk graf terputus dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan sifat tinggi pohon BFS vs DFS pada Subbab 4B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan bentuk dan tinggi pohon BFS vs pohon DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan geometri kedua pohon: pohon BFS cenderung pendek dan lebar, sedangkan pohon DFS cenderung tinggi dan ramping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi pohon BFS sama dengan jarak terjauh max d[v] dari akar s.</li>
    <li>Tinggi pohon DFS dapat mencapai |V| - 1 pada graf padat sekalipun.</li>
    <li>Bentuk pohon sangat memengaruhi kedalaman rekursi dan memori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf contoh 6 simpul Subbab 2D/3D, pohon BFS memiliki tinggi 3 sementara pohon DFS membentuk satu rantai tunggal setinggi 5 (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang lintasan terpanjang dari akar ke daun pada masing-masing pohon hasil penelusuran.</p>
  <ul>
    <li>Ukur tinggi h_BFS = max d[v].</li>
    <li>Ukur tinggi h_DFS = panjang lintasan akar-daun terpanjang di G_π.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh perbandingan pada graf lengkap K_5 mulai dari A: pohon BFS ber-tinggi 1 (semua {B,C,D,E} langsung anak A), sedangkan pohon DFS ber-tinggi 4 (rantai A-B-C-D-E).</p>
  <ul>
    <li>Latihan: tentukan tinggi pohon BFS dan DFS pada graf siklus C_6 (h_BFS = 3, h_DFS = 5).</li>
    <li>Latihan: jelaskan kasus graf di mana pohon BFS dan pohon DFS tepat identik (graf pohon itu sendiri).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan geometris kualitatif untuk membangun intuisi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke pemilahan sisi pohon dan bukan pohon pada Subbab 4C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Sisi pohon dan sisi bukan pohon (sisi silang vs sisi balik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan sisi yang menemukan simpul putih (sisi pohon) dari sisi yang mengarah ke simpul non-putih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf tak berarah BFS, semua sisi bukan pohon disebut sisi silang (cross edge) dan hanya menghubungkan lapisan bersebelahan atau sama.</li>
    <li>Pada graf tak berarah DFS, semua sisi bukan pohon adalah sisi balik (back edge) yang menghubungkan simpul ke leluhurnya.</li>
    <li>Tidak ada sisi silang dalam DFS graf tak berarah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada DFS graf tak berarah, setiap sisi (u, v) selalu berupa sisi pohon atau sisi balik; keberadaan minimal satu sisi balik menandakan adanya siklus (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kedua ujung sisi bukan pohon berada dalam satu garis leluhur-keturunan.</p>
  <ul>
    <li>Tandai semua sisi di E_π sebagai sisi pohon.</li>
    <li>Untuk tiap sisi sisa (u, v), cek apakah u leluhur v (sisi balik) atau bukan (sisi silang).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh BFS Bab 2D: sisi sisa {BC, EF} keduanya menghubungkan simpul pada lapisan sama (L_1 dan L_2) sehingga berupa sisi silang. Contoh DFS Bab 3D: sisi sisa {AC, BD} menghubungkan keturunan ke leluhurnya (A leluhur C, B leluhur D), keduanya sisi balik!</p>
  <ul>
    <li>Latihan: buktikan pada graf tak berarah segitiga A-B-C-A, sisi C-A adalah sisi balik pada DFS dari A.</li>
    <li>Latihan: hitung jumlah sisi bukan pohon pada graf terhubung berorde n dan ukuran m (tepat m - n + 1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi lengkap 4 jenis sisi (termasuk forward edge) pada digraf dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian algoritma deteksi siklus pada Bab 6. Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Sisi balik dan sisi pohon harus dihitung pada graf tak berarah tanpa menganggap sisi dari anak ke orang tua langsung (u → π[u]) sebagai sisi balik palsu.</p>

  </details>

  <details>
  <summary><h3>D. Membaca kedalaman simpul dan relasi leluhur-keturunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan interval cap waktu DFS atau rantai π untuk memutuskan hubungan leluhur dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>v keturunan w jika w terletak di jalur dari akar s menuju v.</li>
    <li>Uji cepat via DFS: v keturunan w ⇔ d[w] &lt; d[v] &lt; f[v] &lt; f[w].</li>
    <li>Kedalaman BFS = d[v] = jarak minimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Jalan Putih (White-Path Theorem) menjamin v adalah keturunan w di hutan DFS jika dan hanya jika pada waktu d[w] terdapat jalur dari w ke v yang seluruhnya berisi simpul putih (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa posisi pasangan angka [d[v], f[v]] terhadap [d[w], f[w]] tanpa perlu menggambar ulang pohon.</p>
  <ul>
    <li>Tulis interval [d, f] tiap simpul dari hasil DFS.</li>
    <li>Jika interval v berada penuh di dalam interval w, simpulkan w adalah leluhur v.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari DFS Bab 3D: interval A=[1,12], B=[2,11], C=[3,10], E=[4,9], F=[5,8], D=[6,7]. Karena [6,7] ⊂ [3,10], D adalah keturunan C.</p>
  <ul>
    <li>Latihan: cek apakah E dan D memiliki hubungan leluhur pada pohon DFS Bab 3D (ya, [6,7] ⊂ [4,9], E leluhur D).</li>
    <li>Latihan: cek hubungan B dan C pada pohon BFS Bab 2D (saudara sekandung, keduanya anak A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pembacaan pohon hasil penelusuran graf.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk memeriksa deteksi siklus di Bab 6. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa keabsahan pohon rentang hasil penelusuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan 3 uji cepat untuk memastikan gambar pohon penelusuran bebas dari kesalahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: jumlah sisi tepat sama dengan (jumlah simpul terjangkau) - 1.</li>
    <li>Uji 2: semua sisi pohon benar-benar ada dalam graf asal G.</li>
    <li>Uji 3: tidak ada siklus dan setiap simpul selain akar punya tepat satu orang tua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subgraf dengan r simpul dan r - 1 sisi yang terhubung dijamin merupakan pohon yang sah (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan ketiga pengecekan tersebut pada setiap jawaban tabel BFS maupun DFS.</p>
  <ul>
    <li>Hitung jumlah nilai π[v] ≠ NIL.</li>
    <li>Periksa bahwa setiap pasangan (π[v], v) tercantum di E.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada BFS Bab 2D, r = 6 simpul, |E_π| = 5 = 6 - 1, seluruh sisi {AB, AC, BD, CE, DF} ada di E, dan setiap simpul selain A punya tepat satu π.</p>
  <ul>
    <li>Latihan: temukan kesalahan pada kandidat pohon E_π = {AB, AC, BC, BD} untuk 5 simpul (memuat siklus A-B-C-A dan tidak menjangkau simpul kelima).</li>
    <li>Latihan: perbaiki banyak sisi yang sah untuk 7 simpul terhubung (6 sisi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Validasi dasar untuk satu komponen terhubung.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan melangkah ke aplikasi utama BFS: jarak tak berbobot pada Bab 5. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: BFS dan Jarak Tak Berbobot</h2></summary>

<p><strong>Catatan:</strong> Kekuatan terbesar BFS adalah jaminannya menemukan jarak lintasan terpendek δ(s, v) pada setiap graf tak berbobot. Bab ini menguraikan arti jarak graf, bukti intuitif optimalitas BFS, tabel jarak dari satu sumber, diameter graf, serta kapan jaminan jarak gagal. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Definisi jarak graf δ(s, v) dan eksentrisitas simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan jarak graf (jumlah sisi minimum) dari jarak geometris bidang gambar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>δ(s, v) = jumlah sisi terkecil dari semua jalur s ke v.</li>
    <li>Jika tidak ada jalur, didefinisikan δ(s, v) = ∞.</li>
    <li>Eksentrisitas ε(s) = max_{v ∈ V} δ(s, v) untuk graf terhubung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf tak berbobot G = (V, E), BFS(G, s) menghitung tepat d[v] = δ(s, v) bagi setiap simpul v ∈ V (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak berdasarkan banyaknya sisi yang dilalui, bukan panjang garis visual pada diagram.</p>
  <ul>
    <li>Jalankan BFS dari s.</li>
    <li>Baca d[v] untuk tiap simpul v, lalu ambil maksimumnya sebagai ε(s).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf 6 simpul Bab 2D: δ(A, A)=0, δ(A, B)=1, δ(A, C)=1, δ(A, D)=2, δ(A, E)=2, δ(A, F)=3. Eksentrisitas ε(A) = 3.</p>
  <ul>
    <li>Latihan: hitung δ(s, s) untuk setiap simpul (selalu 0).</li>
    <li>Latihan: hitung eksentrisitas simpul tengah B pada lintasan A-B-C (ε(B) = 1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada graf tak berbobot (seluruh sisi dianggap berbobot 1).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pembuktian kebenaran jarak pada Subbab 5B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Bukti intuitif mengapa BFS selalu menemukan jarak terpendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami argumen induksi sederhana bahwa tidak ada simpul berjarak k yang bisa terlambat ditemukan di lapisan k + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketimpangan segitiga: δ(s, v) ≤ δ(s, u) + 1 untuk setiap sisi (u, v).</li>
    <li>Batas atas: selalu berlaku d[v] ≥ δ(s, v).</li>
    <li>Karena antrean FIFO memproses seluruh simpul L_{k-1} lebih dulu, simpul L_k pasti ditemukan tepat saat d = k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Kebenaran BFS: saat BFS berakhir, d[v] = δ(s, v) untuk semua v ∈ V, baik yang terjangkau maupun yang tak terjangkau (d[v] = ∞) (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan dengan analogi gelombang melingkar: gelombang jari-jari k selalu menyentuh titik berjarak k sebelum meluas ke jari-jari k + 1.</p>
  <ul>
    <li>Buktikan tidak mungkin ada jalan pintas panjang &lt; k ke simpul v yang belum disentuh L_{k-1}.</li>
    <li>Simpulkan d[v] = δ(s, v).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sanggahan: andaikan v berjarak sebenarnya δ(s, v) = 2 lewat jalur s-u-v, tetapi BFS salah memberi d[v] = 3. Karena u berjarak 1, u diproses di L_1 sebelum simpul L_2 mana pun sehingga saat u dipindai, v langsung ditemukan dengan d[v] = 1 + 1 = 2 (kontradiksi!).</p>
  <ul>
    <li>Latihan: periksa ketimpangan segitiga pada sisi (C, E) di Bab 2D (δ(A, E) = 2 ≤ δ(A, C) + 1 = 2).</li>
    <li>Latihan: jelaskan mengapa penghapusan FIFO (diganti LIFO) meruntuhkan argumen ini.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian konseptual padat; bukti induksi formal lengkap merujuk CLRS Bagian 22.2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan seluruh perhitungan jarak pada Subbab 5C–D. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>C. Menghitung tabel jarak dari satu sumber dan graf multi-sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel jarak lengkap dari satu simpul s dan mengenal ide BFS multi-sumber sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kali BFS memberi vektor jarak untuk seluruh simpul sekaligus.</li>
    <li>BFS multi-sumber: inisialisasi beberapa simpul asal sekaligus ke dalam Q dengan jarak 0.</li>
    <li>Cocok untuk masalah jarak ke stasiun pemadam/rumah sakit terdekat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan BFS dengan antrean awal Q = {s_1, s_2, ..., s_r} (d[s_i] = 0) menghasilkan jarak minimum tiap simpul ke himpunan sumber {s_1, ..., s_r} (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan semua simpul sumber pada tahap inisialisasi sebelum iterasi pertama dimulai.</p>
  <ul>
    <li>Tandai semua simpul sumber ABU-ABU dengan d = 0.</li>
    <li>Jalankan siklus dequeue/enqueue seperti BFS biasa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan A-B-C-D-E dengan dua sumber {A, E}: inisialisasi Q = [A, E], d[A]=d[E]=0. Iterasi memberi d[B]=1 (dari A), d[D]=1 (dari E), dan d[C]=2.</p>
  <ul>
    <li>Latihan: hitung jarak tiap simpul ke {A, D} pada graf 6 simpul Bab 2D (d = {A:0, B:1, C:1, D:0, E:2, F:1}).</li>
    <li>Latihan: berapa kali BFS diperlukan untuk mencari jarak semua pasangan simpul (|V| kali).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pencarian jarak semua pasangan berbobot (Floyd-Warshall) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan BFS dengan soal cerita infrastruktur di Bab 15. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>D. Menaksir diameter dan radius graf terhubung via BFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hasil BFS dari beberapa atau semua simpul untuk menentukan jarak terjauh antar pasangan simpul (diameter).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diameter diam(G) = max_{u, v ∈ V} δ(u, v) = max_u ε(u).</li>
    <li>Radius rad(G) = min_u ε(u).</li>
    <li>Pusat graf adalah simpul dengan eksentrisitas sama dengan radius.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap graf terhubung berlaku ketidaksamaan rad(G) ≤ diam(G) ≤ 2·rad(G) (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan BFS dari tiap simpul untuk mendapatkan eksentrisitas ε(u), lalu ambil nilai minimum dan maksimumnya.</p>
  <ul>
    <li>Catat max d[v] untuk tiap sumber u.</li>
    <li>Ambil min ε(u) sebagai radius dan max ε(u) sebagai diameter.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan 5 simpul P_5 = (A-B-C-D-E): ε(A)=4, ε(B)=3, ε(C)=2, ε(D)=3, ε(E)=4. Jadi radius = 2 (pusat di C) dan diameter = 4.</p>
  <ul>
    <li>Latihan: tentukan radius dan diameter graf siklus C_6 (rad = 3, diam = 3).</li>
    <li>Latihan: tentukan diameter graf lengkap K_n untuk n ≥ 2 (selalu 1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada graf kecil yang dapat dihitung manual.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pada batas berlakunya BFS terhadap graf berbobot di Subbab 5E. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>E. Kapan BFS gagal memberi jarak terpendek (graf berbobot)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan contoh tandingan nyata yang membuktikan BFS tidak optimal pada graf berbobot non-seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur lebih sedikit sisi bisa jauh lebih mahal total bobotnya.</li>
    <li>Solusi benar untuk bobot tak negatif adalah algoritma Dijkstra (Buku 27).</li>
    <li>BFS tetap sah jika bobot sisi seragam positif c &gt; 0 (dikalikan c).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf berbobot tak seragam, jumlah sisi minimum tidak meminimalkan Σ w(e), sehingga asumsi dasar BFS gugur (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu audit label bobot sisi sebelum menjalankan BFS untuk tujuan optimasi jarak.</p>
  <ul>
    <li>Periksa apakah semua bobot bernilai sama.</li>
    <li>Jika berbeda, rujuk Buku 27 (Dijkstra) atau Bellman-Ford.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga berbobot w(A,B) = 1, w(B,C) = 2, w(A,C) = 9. BFS memilih A → C (1 sisi, bobot 9). Jalur terpendek sesungguhnya A → B → C (2 sisi, bobot 3).</p>
  <ul>
    <li>Latihan: buat satu contoh tandingan graf 4 simpul di mana BFS kalah bobot oleh jalur 3 sisi.</li>
    <li>Latihan: sebutkan syarat pada bobot sisi agar hasil jalur BFS tetap optimal (semua bobot bernilai sama c &gt; 0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma Dijkstra secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan beralih ke aplikasi khas DFS: deteksi siklus pada Bab 6. Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bobot sisi pada graf jaringan jalan adalah salah satu kekeliruan pemodelan paling umum di lapangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: DFS dan Deteksi Siklus</h2></summary>

<p><strong>Catatan:</strong> Salah satu aplikasi klasik DFS adalah mendeteksi apakah graf memuat siklus secara efisien dalam waktu O(|V| + |E|). Bab ini membedakan aturan deteksi siklus pada graf tak berarah dan graf berarah, membuktikan peran sisi balik, serta melatih pelacakan satu siklus eksplisit. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Ciri siklus lewat keberadaan sisi balik pada graf tak berarah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai aturan sederhana DFS: jika ditemukan tetangga yang sudah dikunjungi DAN bukan orang tua langsung π[u], graf pasti bersiklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat v ≠ π[u] wajib agar sisi balik ke orang tua sendiri tidak dianggap siklus palsu.</li>
    <li>Keberadaan satu sisi balik sudah cukup membuktikan graf memiliki minimal satu siklus.</li>
    <li>Graf tak berarah tanpa siklus adalah pohon atau hutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf tak berarah G memiliki siklus jika dan hanya jika penelusuran DFS menemukan sisi (u, v) ke simpul non-putih v dengan v ≠ π[u] (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memindai setiap tetangga v dari simpul aktif u, periksa dua kondisi: sudah dikunjungi dan bukan π[u].</p>
  <ul>
    <li>Jika v PUTIH, lanjutkan DFS-VISIT(v) dengan π[v] = u.</li>
    <li>Jika v bukan PUTIH dan v ≠ π[u], laporkan 'SIKLUS DITEMUKAN'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf segitiga {A,B,C}: A → B (π[B]=A) → C (π[C]=B). Dari C, tetangga A bukan putih dan A ≠ π[C]=B, maka sisi (C, A) adalah sisi balik → siklus C-B-A-C ditemukan!</p>
  <ul>
    <li>Latihan: jelaskan mengapa sisi (B, A) saat memeriksa B bukan sisi balik (karena A = π[B]).</li>
    <li>Latihan: tentukan apakah graf P_5 memiliki siklus (tidak ada sisi balik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada graf sederhana tak berarah; pada multigraf, sisi ganda langsung membentuk siklus panjang 2.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi pembedaan siklus graf berarah di Subbab 6B. Sumber: Sedgewick &amp; Wayne (2011).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling fatal pada deteksi siklus graf tak berarah adalah melupakan syarat v ≠ π[u], sehingga setiap sisi tunggal langsung dituduh siklus.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan deteksi siklus pada graf berarah (status abu-abu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa syarat 'bukan orang tua' tidak cukup pada digraf, sehingga kita harus memeriksa status warna ABU-ABU.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada digraf, sisi ke simpul HITAM (cross/forward edge) bukan siklus.</li>
    <li>Siklus berarah ada jika dan hanya jika ditemukan sisi ke simpul ABU-ABU (sedang ada di call stack).</li>
    <li>Contoh diamond A → B, A → C, B → D, C → D bukan siklus meski D dikunjungi dua jalur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Digraf G bersifat asiklik (DAG) jika dan hanya jika DFS pada G tidak menemukan satu pun sisi balik yang menunjuk ke simpul berstatus ABU-ABU (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah tetangga v saat ini sedang berada di tumpukan rekursi aktif (color[v] = ABU-ABU).</p>
  <ul>
    <li>Jika v PUTIH, lanjutkan rekursi.</li>
    <li>Jika v ABU-ABU, laporkan siklus berarah.</li>
    <li>Jika v HITAM, abaikan (itu bukan siklus).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh diamond A → B → D dan A → C → D: saat menyelam dari C ke D, D sudah berstatus HITAM (bukan ABU-ABU), sehingga tidak ada siklus! Sebaliknya, bila ada sisi D → A, A sedang ABU-ABU → siklus A-B-D-A.</p>
  <ul>
    <li>Latihan: uji apakah {A→B, B→C, A→C} memuat siklus berarah (tidak, C sudah HITAM saat diperiksa dari A).</li>
    <li>Latihan: ubah satu arah agar muncul siklus (balik menjadi C→A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi penuh sisi digraf diulas mendalam pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari kesalahan memakai aturan graf tak berarah pada graf berarah. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>C. Pelacakan ulang satu siklus konkret saat sisi balik ditemukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar simpul siklus utuh dengan menelusuri rantai π dari ujung u kembali ke tujuan v.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat sisi balik (u, v) terdeteksi, v adalah leluhur u di pohon DFS.</li>
    <li>Telusuri mundur u → π[u] → π[π[u]] → ... → v.</li>
    <li>Tutup lintasan dengan kembali ke u (v → ... → u → v).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang siklus yang direkonstruksi dari sisi balik (u, v) sama dengan selisih kedalaman pohon (depth[u] - depth[v]) + 1 (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan telusur balik π tepat ketika tiba di simpul v, lalu balik urutannya.</p>
  <ul>
    <li>Mulai dari u, ikuti π hingga mencapai v.</li>
    <li>Tambahkan sisi penutup u → v.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari DFS Bab 3D: saat di simpul C (π[C]=B, π[B]=A), ditemukan sisi balik (C, A). Telusur balik: C → B → A. Dibalik + penutup: A - B - C - A (panjang 3).</p>
  <ul>
    <li>Latihan: temukan siklus yang ditutup oleh sisi balik (D, B) pada DFS Bab 3D (D-F-E-C-B-D, panjang 5).</li>
    <li>Latihan: verifikasi semua sisi siklus tersebut ada di graf asal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menampilkan satu siklus yang terdeteksi lebih dulu; pencacahan seluruh siklus sederhana di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna dalam audit keterhubungan dan debugging graf pada Bab 12 dan Bab 14. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>D. Bukti mengapa tidak ada siklus yang luput dari DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa pemeriksaan DFS menyeluruh (termasuk graf terputus) menjamin setiap siklus pasti terdeteksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil simpul v pertama dari suatu siklus C yang ditemukan oleh DFS.</li>
    <li>Seluruh simpul lain pada C pasti putih saat d[v] dan terjangkau dari v.</li>
    <li>Menurut Teorema Jalan Putih, seluruh C berada di subpohon v sehingga sisi terakhir menuju v pasti menjadi sisi balik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu komponen memuat siklus C, maka penelusuran DFS wajib menemukan minimal satu sisi balik di dalam komponen tersebut (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat satu kunci logis: simpul siklus pertama yang berubah ABU-ABU tetap menunggu di tumpukan hingga simpul siklus terakhir menunjuk balik ke arahnya.</p>
  <ul>
    <li>Tandai simpul pertama siklus v.</li>
    <li>Amati bahwa simpul tetangga u di siklus tidak mungkin menjadi HITAM sebelum sisi (u, v) diperiksa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada siklus 4 simpul A-B-C-D-A: simpul A pertama kali ABU-ABU; ketika DFS merambat A→B→C→D, saat berada di D simpul A masih ABU-ABU sehingga sisi balik (D, A) tidak mungkin terlewat.</p>
  <ul>
    <li>Latihan: sebutkan mengapa deteksi siklus graf terputus wajib mengulang DFS dari setiap simpul yang masih putih.</li>
    <li>Latihan: apakah dua sisi balik terpisah selalu berarti ada dua siklus berbeda? (ya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Disajikan dalam bentuk argumen naratif yang mudah diikuti.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan graf terputus pada Bab 7. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Kompleksitas cek siklus dan perbedaan dengan metode Union-Find</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui biaya waktu O(|V| + |E|) dari deteksi siklus DFS dan membandingkannya singkat dengan konteks pohon rentang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DFS cukup memeriksa setiap simpul dan sisi satu kali: O(|V| + |E|).</li>
    <li>Cek siklus berhenti lebih dini segera setelah satu sisi balik pertama ditemukan.</li>
    <li>Pada graf berarah asiklik (DAG), DFS sekaligus menghasilkan urutan topologis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas jumlah sisi pada graf sederhana tak berarah tanpa siklus adalah |V| - 1; bila |E| ≥ |V|, graf pasti memuat siklus tanpa perlu menelusuri habis (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan cepat |E| ≥ |V| pada graf sederhana tak berarah sebelum menjalankan DFS penuh.</p>
  <ul>
    <li>Hitung |V| dan |E| terlebih dahulu.</li>
    <li>Jika graf sederhana tak berarah dan |E| ≥ |V|, langsung simpulkan ada siklus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf 5 simpul dengan 6 sisi sederhana tak berarah pasti bersiklus karena 6 ≥ 5. Pada graf 5 simpul dengan 4 sisi, cek dengan DFS (bisa berupa pohon atau gabungan siklus + simpul terisolasi).</p>
  <ul>
    <li>Latihan: simpulkan cepat apakah graf sederhana tak berarah 10 simpul dan 12 sisi bersiklus (ya, 12 ≥ 10).</li>
    <li>Latihan: sebutkan batas maksimum sisi hutan 10 simpul (9 sisi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur data Disjoint-Set Union (Union-Find) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan penanganan graf terputus pada Bab 7. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: BFS pada Graf Terputus</h2></summary>

<p><strong>Catatan:</strong> Graf nyata sering kali tidak terhubung utuh, melainkan terpecah menjadi beberapa pulau (komponen). Bab ini menjelaskan mengapa satu kali pemanggilan BFS(G, s) tidak cukup, bagaimana membungkusnya dengan perulangan luar, dan bagaimana membentuk hutan penelusuran beserta daftar komponen. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Mengapa satu kali BFS(G, s) meninggalkan simpul putih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kondisi graf terputus ketika antrean sudah kosong tetapi masih tersisa simpul yang belum berwarna hitam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul yang tetap PUTIH berada di komponen berbeda dari s.</li>
    <li>Jarak d[u] untuk simpul tersebut tetap bernilai ∞.</li>
    <li>Penelusuran tunggal hanya menjamin cakupan satu komponen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf tak berarah G, himpunan simpul yang berubah HITAM setelah BFS(G, s) tepat sama dengan komponen terhubung yang memuat s (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah antrean Q kosong, selalu pindai daftar seluruh simpul V untuk memastikan apakah ada simpul berstatus PUTIH tersisa.</p>
  <ul>
    <li>Bandingkan jumlah simpul yang dikunjungi dengan |V|.</li>
    <li>Jika kurang dari |V|, graf dipastikan terputus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G = ({A,B,C,D,E}, {AB, BC, DE}). BFS(G, A) mengunjungi {A, B, C} lalu berhenti dengan Q kosong. Simpul D dan E tetap PUTIH (d[D]=d[E]=∞).</p>
  <ul>
    <li>Latihan: sebutkan jarak d[D] dari A pada contoh di atas (∞).</li>
    <li>Latihan: berapa banyak komponen graf tersebut (2 komponen: {A,B,C} dan {D,E}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada deteksi keterputusan lewat BFS pada graf tak berarah.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mengarah pada solusi perulangan luar di Subbab 7B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Algoritma pembungkus perulangan luar untuk seluruh simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan loop luar 'untuk setiap u ∈ V: jika color[u] = PUTIH, jalankan BFS(G, u)' agar seluruh graf terpetakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pemanggilan baru BFS menandai dimulainya satu komponen baru.</li>
    <li>Penghitung komponen c naik tepat satu kali tiap loop luar memicu BFS.</li>
    <li>Kompleksitas total tetap O(|V| + |E|).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya pemanggilan BFS dari loop luar tepat sama dengan jumlah komponen terhubung dalam graf tak berarah G (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inisialisasi seluruh simpul ke PUTIH satu kali di awal (jangan di-reset saat berpindah komponen).</p>
  <ul>
    <li>Set comp_count = 0.</li>
    <li>Loop tiap u ∈ V sesuai urutan alfabet: bila PUTIH, naikkan comp_count dan jalankan BFS(G, u).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada G = ({A,B,C,D,E,F}, {AB, DE}): loop luar memicu BFS(A) → {A,B} (K1), lewati B, picu BFS(C) → {C} (K2), picu BFS(D) → {D,E} (K3), lewati E, picu BFS(F) → {F} (K4). Total: 4 komponen.</p>
  <ul>
    <li>Latihan: hitung jumlah pemanggilan BFS jika graf berisi 5 simpul tanpa satu pun sisi (5 kali).</li>
    <li>Latihan: jelaskan apa yang rusak bila warna seluruh simpul di-reset ke PUTIH tiap iterasi loop luar (mengulang komponen sama terus-menerus).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf tak berarah; komponen terhubung kuat digraf memakai Kosaraju/Tarjan (di luar buku).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pelabelan nomor komponen pada Subbab 7C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan lupa memeriksa simpul terisolasi (derajat 0); tiap simpul terisolasi tetap sah membentuk satu komponen beranggotakan 1 simpul.</p>

  </details>

  <details>
  <summary><h3>C. Pelabelan nomor komponen id[v] pada setiap simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam nomor identitas komponen pada setiap simpul sehingga uji keterhubungan antar dua simpul menjadi O(1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan id[v] = comp_count saat v pertama kali ditemukan.</li>
    <li>Dua simpul u dan v terhubung jika dan hanya jika id[u] == id[v].</li>
    <li>Sangat berguna untuk kueri keterhubungan berulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah BFS menyeluruh selesai, fungsi id: V → {1, ..., k} mempartisi V menjadi tepat k kelas ekuivalensi keterhubungan (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat array id[v] berdampingan dengan tabel warna dan jarak.</p>
  <ul>
    <li>Tetapkan id[u] = comp_count saat memulai BFS baru di u.</li>
    <li>Salin id[v] = id[u] ke setiap tetangga putih yang masuk antrean.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari Subbab 7B: id = {A:1, B:1, C:2, D:3, E:3, F:4}. Untuk menguji apakah B dan E terhubung, cukup cek id[B] (1) == id[E] (3) → salah (tidak terhubung).</p>
  <ul>
    <li>Latihan: uji keterhubungan A–B dan D–E memakai array id di atas.</li>
    <li>Latihan: sebutkan ukuran masing-masing komponen (2, 1, 2, 1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada partisi statis graf yang tidak berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan rangkuman komponen pada Bab 10. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>D. Hutan BFS (breadth-first forest) dan hitung jumlah sisi pohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeneralisasi rumus banyak sisi pohon rentang menjadi rumus hutan penelusuran pada k komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap komponen membentuk satu pohon BFS terpisah.</li>
    <li>Jika G memiliki n simpul dan k komponen, total sisi hutan tepat n - k.</li>
    <li>Seluruh akar hutan memiliki π[r] = NIL.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya akar yang memenuhi π[r] = NIL tepat sama dengan banyaknya komponen k, sehingga |E_forest| = |V| - k (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berapa banyak simpul ber-nilai π = NIL lalu cocokkan dengan rumus |E_forest| = |V| - k.</p>
  <ul>
    <li>Jumlahkan sisi seluruh pohon komponen.</li>
    <li>Verifikasi sama dengan |V| - k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada G = ({A,B,C,D,E,F}, {AB, DE}) dengan n = 6 dan k = 4: hutan memiliki 2 sisi ({AB, DE}) dan 4 akar ({A, C, D, F}). Cek: 6 - 4 = 2 (cocok!).</p>
  <ul>
    <li>Latihan: graf 12 simpul terpecah atas 3 komponen; berapa total sisi hutan BFS-nya (9 sisi).</li>
    <li>Latihan: jika hutan BFS 8 simpul memiliki 5 sisi, berapa jumlah komponennya (3 komponen).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas sifat hitung hutan pada graf tak berarah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas rumus Bab 4A ke graf tak terhubung. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Contoh pelacakan lengkap graf 7 simpul tiga komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu kasus graf terputus 7 simpul secara lengkap dari loop luar hingga tabel id dan jarak per komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V = {A,B,C,D,E,F,G}, E = {AB, AC, DE, EF, DF}.</li>
    <li>Komponen 1: {A, B, C} (pohon); Komponen 2: {D, E, F} (segitiga); Komponen 3: {G} (terisolasi).</li>
    <li>Jarak d dihitung relatif terhadap akar masing-masing komponen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen memperoleh satu nilai akar sendiri dengan d[akar] = 0 dan jarak terpendek lokal di dalam pulau tersebut (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan hasil penelusuran dalam blok tabel K1, K2, dan K3 agar keterbacaannya jelas.</p>
  <ul>
    <li>K1 (akar A): d = {A:0, B:1, C:1}.</li>
    <li>K2 (akar D): d = {D:0, E:1, F:1}.</li>
    <li>K3 (akar G): d = {G:0}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan akhir: jumlah komponen k = 3, jumlah sisi hutan = 7 - 3 = 4 ({AB, AC, DE, DF}), dan sisi bukan pohon = {EF}.</p>
  <ul>
    <li>Latihan: periksa apakah ada sisi antara {A,B,C} dan {D,E,F} (tidak ada).</li>
    <li>Latihan: sebutkan jarak dari A ke E (∞) dan dari D ke F (1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kajian BFS graf terputus dalam satu contoh terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan perbandingan sebelum beralih ke DFS graf berarah di Bab 8. Sumber: Rosen (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: DFS pada Graf Berarah</h2></summary>

<p><strong>Catatan:</strong> Pada graf berarah (digraf), sisi hanya boleh dilalui mengikuti arah panah. Bab ini memperkenalkan klasifikasi empat jenis sisi DFS (tree, back, forward, cross), kriteria DAG, serta pengantar pengurutan topologis berbasis waktu selesai f[u]. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Aturan mengikuti arah panah dan simpul sumber/tenggelam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan pemindaian tetangga DFS agar hanya menempuh sisi keluar (out-edge) u → v.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi masuk v → u tidak boleh dilalui mundur dari u.</li>
    <li>Simpul tanpa sisi keluar (sink) langsung berubah HITAM.</li>
    <li>Loop luar tetap wajib karena tidak semua simpul dapat dijangkau dari satu titik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada digraf G = (V, E), daftar ketetanggaan Adj[u] hanya berisi simpul v sedemikian rupa sehingga pasangan terurut (u, v) ∈ E (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan arah panah diperiksa sebelum memasukkan tetangga v ke pemanggilan rekursif DFS-VISIT.</p>
  <ul>
    <li>Tulis daftar out-neighbors untuk tiap simpul.</li>
    <li>Jalankan loop luar DFS bila masih ada simpul PUTIH.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: digraf {A→B, C→B, B→D}. Mulai dari A: A(1) → B(2) → D(3), tutup D(4), B(5), A(6). Simpul C tetap PUTIH sehingga loop luar memulai DFS(C): C(7) → (B sudah hitam), tutup C(8).</p>
  <ul>
    <li>Latihan: sebutkan mengapa C tidak terjangkau dari A (panah C→B mengarah masuk ke B).</li>
    <li>Latihan: sebutkan simpul sink pada contoh (D).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penelusuran dasar digraf.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi klasifikasi 4 jenis sisi pada Subbab 8B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Klasifikasi empat jenis sisi: tree, back, forward, dan cross</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan setiap sisi berarah (u, v) saat pertama kali dipindai berdasarkan warna v dan hubungan interval [d, f].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tree edge: v berstatus PUTIH saat ditemukan.</li>
    <li>Back edge: v berstatus ABU-ABU (v leluhur u, termasuk self-loop u → u).</li>
    <li>Forward edge: v berstatus HITAM dan d[u] &lt; d[v].</li>
    <li>Cross edge: v berstatus HITAM dan d[v] &lt; d[u].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam setiap penelusuran DFS pada digraf, seluruh sisi (u, v) ∈ E terpartisi tepat ke salah satu dari empat kelas: tree, back, forward, atau cross (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat status warna simpul tujuan v tepat sebelum memproses sisi (u, v).</p>
  <ul>
    <li>PUTIH → tree edge.</li>
    <li>ABU-ABU → back edge.</li>
    <li>HITAM → bandingkan d[u] dan d[v] untuk memisahkan forward dan cross.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada Bab 8A: sisi A→B dan B→D adalah tree edge; sisi C→B saat dipindai di t=7 melihat B HITAM dengan d[B]=2 &lt; d[C]=7, sehingga C→B adalah cross edge!</p>
  <ul>
    <li>Latihan: klasifikasikan sisi A→D pada digraf {A→B, B→D, A→D} bila A→B dieksplorasi dulu (A→D melihat D HITAM dengan d[A]=1 &lt; d[D]=3 → forward edge).</li>
    <li>Latihan: klasifikasikan self-loop u→u (back edge).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi hanya berlaku tepat untuk urutan DFS yang sedang dijalankan.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi pembuktian DAG dan urutan topologis di Subbab 8C–D. Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Perhatikan bahwa sisi forward maupun cross sama-sama melihat simpul tujuan berwarna HITAM; jangan menganggap keduanya sebagai siklus.</p>

  </details>

  <details>
  <summary><h3>C. Graf berarah asiklik (DAG) dan ketiadaan back edge</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hasil klasifikasi sisi Subbab 8B untuk mengenali DAG secara pasti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DAG (Directed Acyclic Graph): digraf tanpa siklus berarah.</li>
    <li>Model alami bagi prasyarat mata kuliah dan jadwal ketergantungan tugas.</li>
    <li>Uji pasti: jalankan DFS menyeluruh; DAG ⇔ 0 back edge.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah digraf G bersifat asiklik (DAG) jika dan hanya jika DFS pada G tidak menghasilkan satu pun back edge (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selama menelusuri digraf, langsung beri tanda 'ADA SIKLUS' jika melihat sisi menuju simpul ABU-ABU.</p>
  <ul>
    <li>Abaikan forward dan cross edge dalam keputusan asiklik.</li>
    <li>Hanya back edge (termasuk u → u) yang membatalkan status DAG.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh prasyarat kuliah: Kalkulus1 → Kalkulus2 → PersDiff dan Kalkulus1 → Fisika1. Seluruh sisi membentuk tree/forward/cross tanpa back edge → DAG valid.</p>
  <ul>
    <li>Latihan: apa artinya bila ada back edge dalam daftar prasyarat kuliah? (kebuntuan melingkar/circular dependency).</li>
    <li>Latihan: uji apakah {A→B, B→C, C→A} DAG (bukan, C→A back edge).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencarian himpunan umpan balik minimum (feedback arc set).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi pengurutan topologis pada Subbab 8D. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Pengantar pengurutan topologis lewat urutan f[u] menurun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan linear simpul-simpul DAG sehingga setiap sisi (u, v) selalu bergerak dari kiri ke kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan emas: jika ada sisi u → v, maka u muncul sebelum v.</li>
    <li>Cara DFS: urutkan semua simpul berdasarkan waktu selesai f[u] dari terbesar ke terkecil.</li>
    <li>Urutan topologis tidak selalu tunggal pada satu DAG.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada DAG, setiap sisi (u, v) memenuhi f[u] &gt; f[v], sehingga daftar simpul berurut f[u] menurun selalu merupakan urutan topologis yang sah (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah DFS selesai penuh, baca kembali simpul dari f terbesar hingga f terkecil.</p>
  <ul>
    <li>Verifikasi tidak ada back edge (pastikan DAG).</li>
    <li>Urutkan simpul berdasarkan kolom f[u] secara menurun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari Bab 8A: f[C]=8, f[A]=6, f[B]=5, f[D]=4. Urutan topologis: C, A, B, D. Cek semua panah: C→B (C kiri B), A→B (A kiri B), B→D (B kiri D). Semua sah!</p>
  <ul>
    <li>Latihan: sebutkan urutan topologis lain yang sah untuk contoh di atas (A, C, B, D).</li>
    <li>Latihan: mengapa urutan topologis mustahil dibuat bila ada siklus (tidak ada simpul yang bisa diletakkan paling kiri).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengurutan topologis versi algoritma Kahn (indegree/antrean) cukup disebut sebagai catatan tanpa menggantikan DFS.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan praktis terpenting dari cap waktu f[u] DFS Bab 3C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan DFS graf tak berarah vs berarah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perbedaan utama sifat sisi dan interpretasi hasil DFS pada kedua jenis graf.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf tak berarah hanya punya tree &amp; back edge; digraf punya 4 kelas sisi.</li>
    <li>Uji siklus tak berarah: v non-putih &amp; v ≠ π[u]; digraf: v ABU-ABU.</li>
    <li>Digraf membuka konsep DAG dan urutan topologis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan arah sisi mengubah simetri keterjangkauan sehingga pemeriksaan warna ABU-ABU mutlak diperlukan pada digraf (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tentukan jenis graf (tak berarah vs berarah) di baris pertama lembar kerja sebelum memulai DFS.</p>
  <ul>
    <li>Cek panah pada diagram.</li>
    <li>Pilih aturan deteksi siklus yang sesuai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kontras: segitiga A-B-C tak berarah selalu bersiklus, sedangkan digraf A→B, B→C, A→C adalah DAG bebas siklus.</p>
  <ul>
    <li>Latihan: sebutkan satu jenis sisi yang ada di digraf tapi tidak ada di DFS tak berarah (cross edge / forward edge).</li>
    <li>Latihan: tuliskan aturan cek siklus singkat untuk masing-masing jenis graf.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup kajian digraf dasar sebelum masuk format tabel langkah Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat ketika beralih antara latihan graf tak berarah dan berarah. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>F. Contoh utuh klasifikasi dan pengurutan topologis digraf 5 simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan satu latihan mini lengkap pada digraf 5 simpul mulai dari DFS, klasifikasi sisi, uji DAG, hingga urutan topologis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V = {P, Q, R, S, T}, E = {P→Q, P→R, Q→S, R→S, R→T, S→T}.</li>
    <li>Seluruh sisi mengarah maju sehingga merupakan DAG.</li>
    <li>Hitung nilai d/f, klasifikasikan ke-6 sisi, lalu tulis urutan topologis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada DAG berurut indeks topologis, jumlah back edge selalu nol dan setiap sisi memenuhi f[u] &gt; f[v] (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan DFS alfabetis dari P, klasifikasikan sisi sisa, lalu urutkan simpul berdasarkan f menurun.</p>
  <ul>
    <li>P(1)→Q(2)→S(3)→T(4), tutup T(5), S(6), Q(7).</li>
    <li>Dari P ke R(8): R→S (hitam, d[R]=8 &gt; d[S]=3 → cross), R→T (hitam, d[R]=8 &gt; d[T]=4 → cross), tutup R(9), P(10).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: nilai f = P(10), R(9), Q(7), S(6), T(5) → urutan topologis P, R, Q, S, T. Ke-6 sisi: 4 tree (PQ, QS, ST, PR) + 2 cross (RS, RT), 0 back edge (sah DAG!).</p>
  <ul>
    <li>Latihan: periksa apakah P, Q, R, S, T juga merupakan urutan topologis yang sah (ya).</li>
    <li>Latihan: tambahkan sisi T→P dan jelaskan jenis sisi barunya (back edge → merusak DAG).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh terpadu berorde kecil untuk menutup Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung memperkuat kemampuan mengerjakan Bab 14C–D. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel Langkah Penelusuran</h2></summary>

<p><strong>Catatan:</strong> Pengerjaan manual BFS dan DFS sangat rentan galat jika dicatat acak di pinggir kertas. Bab ini menetapkan format tabel baku yang mudah diaudit ulang—baik untuk antrean BFS, tumpukan/rekursi DFS, maupun tabel akhir status simpul. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>.</p>

  <details>
  <summary><h3>A. Template kolom baku tabel pelacakan BFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan lima kolom standar untuk merekam setiap iterasi dequeue BFS tanpa kehilangan informasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Langkah | Simpul u (Dequeue) | Tetangga Baru Enqueue | Isi Antrean Q | Urutan Kunjungan.</li>
    <li>Setiap baris mewakili tepat satu operasi dequeue.</li>
    <li>Baris 0 digunakan khusus untuk kondisi awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel iterasi berbaris tunggal per operasi dequeue menjaga konsistensi antara isi Q dan array jarak d[v] (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan header lima kolom sebelum memindai tetangga pertama.</p>
  <ul>
    <li>Isi Baris 0 dengan u = '-', Enqueue = s, Q = [s].</li>
    <li>Berhenti saat kolom Isi Antrean Q bertuliskan kosong [].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Baris 0–2 pada graf P_3 (A-B-C): (0 | - | A | [A] | A), (1 | A | B | [B] | A,B), (2 | B | C | [C] | A,B,C), (3 | C | - | [] | A,B,C).</p>
  <ul>
    <li>Latihan: tambahkan Baris 1–3 untuk graf Bintang pusat A dengan daun {B, C, D}.</li>
    <li>Latihan: cek bahwa jumlah baris iterasi (tanpa Baris 0) selalu sama dengan jumlah simpul terjangkau.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format tabel kerja manual untuk graf kecil hingga ~10 simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai seragam di seluruh paket latihan BFS pada Bab 13. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>B. Template kolom baku tabel pelacakan DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan format tabel pelacakan DFS yang mencatat waktu masuk/keluar serta isi call stack.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Waktu (t) | Aksi (Masuk/Tutup) | Simpul u | Stack Aktif | Keterangan Sisi.</li>
    <li>Setiap simpul menghasilkan tepat dua baris (satu Masuk, satu Tutup).</li>
    <li>Nilai akhir t tepat sama dengan 2|V|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format baris ganda per simpul mencegah lupa menaikkan penghitung waktu saat proses backtrack berlangsung (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi satu aksi per kenaikan nilai t; catat sisi balik segera di kolom Keterangan Sisi.</p>
  <ul>
    <li>Mulai dari t = 1 saat masuk ke simpul asal.</li>
    <li>Akhiri dengan stack kosong dan t = 2×(jumlah simpul).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan A-B: (1 | Masuk | A | [A] | akar), (2 | Masuk | B | [A,B] | tree AB), (3 | Tutup | B | [A] | selesai), (4 | Tutup | A | [] | selesai).</p>
  <ul>
    <li>Latihan: perluas tabel menjadi 6 baris untuk lintasan A-B-C.</li>
    <li>Latihan: cek posisi baris Tutup C (harus di t = 4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pencatatan manual rekursif.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai seragam pada paket latihan DFS Bab 14. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>C. Tabel ringkasan akhir: warna, d, f, π, dan komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum hasil akhir penelusuran menjadi satu tabel profil per simpul yang siap diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk BFS: Simpul | Warna | d[v] | π[v] | id.</li>
    <li>Untuk DFS: Simpul | Warna | d[v] | f[v] | π[v].</li>
    <li>Memudahkan verifikasi silang antar kolom dalam hitungan detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyajikan tabel profil akhir terpisah dari tabel langkah mencegah kekeliruan membaca nilai sementara sebagai hasil akhir (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris simpul secara alfabetis agar pembaca langsung menemukan simpul mana pun.</p>
  <ul>
    <li>Salin nilai d, f, π terakhir dari tabel langkah.</li>
    <li>Pastikan seluruh simpul terjangkau berstatus HITAM.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ringkasan BFS Bab 2D: A(H, 0, NIL, 1), B(H, 1, A, 1), C(H, 1, A, 1), D(H, 2, B, 1), E(H, 2, C, 1), F(H, 3, D, 1).</p>
  <ul>
    <li>Latihan: buat tabel ringkasan DFS untuk Bab 3D (6 simpul).</li>
    <li>Latihan: verifikasi tidak ada satu pun sel kosong pada kolom d dan f.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format tabel ringkas siap pakai untuk laporan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi utama sebelum menjawab pertanyaan jalur atau komponen. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>D. Mencatat langkah penolakan tetangga yang sudah dikunjungi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pencatatan eksplisit saat tetangga dilewati karena sudah ABU-ABU atau HITAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis catatan singkat seperti 'B (sudah ABU-ABU, lewati)'.</li>
    <li>Mencegah keraguan saat mengaudit ulang apakah tetangga itu terlupa atau sengaja dilewati.</li>
    <li>Pada DFS, kolom ini langsung menangkap sisi balik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi eksplisit alasan penolakan sisi membuat jejak audit penelusuran dapat direproduksi oleh pembaca lain tanpa tebak-tebakan (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan tanda kurung ringkas di kolom Tetangga/Keterangan setiap kali melihat simpul non-putih.</p>
  <ul>
    <li>Tulis status warnanya.</li>
    <li>Tulis apakah sisi tersebut pohon, silang, atau balik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada Bab 2D baris Dequeue B: Adj[B] = [A, C, D] → 'A (HITAM), C (ABU-ABU, cross), D (PUTIH → enqueue)'.</p>
  <ul>
    <li>Latihan: tuliskan catatan pemindaian Adj[F] = [D, E] pada baris terakhir BFS Bab 2D.</li>
    <li>Latihan: sebutkan manfaat catatan ini untuk pemeriksaan ujian.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konvensi pencatatan praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu mempercepat diagnosis kesalahan umum pada Bab 12. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit tabel sebelum menyimpulkan jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pemeriksaan 4 butir akhir pada tabel langkah dan tabel ringkasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: semua simpul V muncul tepat satu kali di urutan kunjungan.</li>
    <li>Cek 2: jumlah sisi pohon = |V| - k.</li>
    <li>Cek 3: pada BFS, jarak tidak pernah melompat lebih dari +1.</li>
    <li>Cek 4: pada DFS, nilai max f[u] = 2|V|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat aturan kekekalan ini hampir selalu langsung menangkap kesalahan ketik atau simpul yang terlewat (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang keempat aturan di tepi tabel sebelum menulis kesimpulan naratif.</p>
  <ul>
    <li>Hitung total simpul yang keluar dari Q/stack.</li>
    <li>Bandingkan max f[u] terhadap 2|V|.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit DFS 6 simpul: 6 simpul masuk &amp; 6 tutup, max f = 12 = 2×6, 5 sisi pohon = 6 - 1. Lolos seluruh uji.</p>
  <ul>
    <li>Latihan: temukan pelanggaran jika tabel DFS 5 simpul berhenti di t = 9 (ada 1 simpul belum ditutup).</li>
    <li>Latihan: cek pelanggaran bila BFS memiliki A→B(1)→D(3) (jarak melompat +2, salah!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebagai standar kendali mutu pencatatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pencatatan tabel ke analisis komponen Bab 10. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penelusuran dan Komponen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan BFS maupun DFS untuk membedah struktur keterhubungan graf secara praktis: menghitung jumlah komponen, menentukan ukuran komponen terbesar, menguji apakah dua simpul saling terhubung, hingga mengecek graf bipartit melalui pewarnaan dua warna. Rujukan utama bab: <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Menghitung jumlah komponen terhubung pada graf tak berarah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai loop luar BFS/DFS untuk memperoleh bilangan komponen k secara eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>k = 1 berarti graf terhubung utuh.</li>
    <li>k &gt; 1 berarti graf terputus atas k pulau terpisah.</li>
    <li>Hasil k sama persis baik memakai BFS maupun DFS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah komponen terhubung adalah invarian graf yang sama sekali tidak bergantung pada pilihan algoritma (BFS/DFS) maupun simpul awal (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan loop luar dan naikkan penghitung komponen tiap kali menemukan simpul berstatus PUTIH.</p>
  <ul>
    <li>Verifikasi bahwa semua simpul masuk tepat ke satu komponen.</li>
    <li>Cek rumus |E_forest| = |V| - k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: graf 8 simpul dengan sisi {1-2, 2-3, 4-5, 6-7, 7-8, 6-8} menghasilkan 3 komponen: {1,2,3}, {4,5}, dan {6,7,8}.</p>
  <ul>
    <li>Latihan: hitung jumlah komponen bila sisi {3-4} ditambahkan (turun menjadi 2).</li>
    <li>Latihan: berapa banyak sisi minimum untuk menghubungkan k komponen menjadi 1 (k - 1 sisi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada komponen terhubung graf tak berarah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke perhitungan ukuran komponen pada Subbab 10B. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>B. Menentukan ukuran tiap komponen dan komponen terbesar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung |K_i| selama penelusuran dan memilih komponen raksasa (terbesar) untuk analisis jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Siapkan penghitung lokal size = 0 di tiap awal BFS/DFS komponen baru.</li>
    <li>Naikkan size += 1 setiap kali simpul baru ditandai.</li>
    <li>Jumlah seluruh ukuran wajib sama dengan |V|: Σ |K_i| = |V|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partisi komponen terhubung menjaga identitas jumlah Σ_{i=1}^k |K_i| = |V| sebagai audit kelengkapan (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pasangan (id, anggota, ukuran) dalam daftar ringkas setelah loop luar selesai.</p>
  <ul>
    <li>Bandingkan nilai |K_i| untuk menemukan maksimum.</li>
    <li>Laporkan daftar anggota komponen terbesar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari Subbab 10A: K1 = {1,2,3} (ukuran 3), K2 = {4,5} (ukuran 2), K3 = {6,7,8} (ukuran 3). Jumlah: 3+2+3 = 8 = |V|. Ukuran terbesar: 3 (seri antara K1 dan K3).</p>
  <ul>
    <li>Latihan: jika 10 simpul terbagi menjadi 3 komponen berukuran 4, 5, ?, tentukan ukuran komponen ketiga (1).</li>
    <li>Latihan: sebutkan dampak penghapusan sisi jembatan terhadap ukuran komponen (terbelah dua).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis ukuran sederhana untuk graf statis.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk kajian penyebaran informasi Bab 18. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>C. Uji keterhubungan sepasang simpul (s–t connectivity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjawab pertanyaan cepat apakah terdapat lintasan dari s ke t memakai BFS/DFS tunggal atau tabel id.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 1 kueri: jalankan BFS/DFS dari s dan berhenti segera saat t ditemukan (early exit).</li>
    <li>Untuk banyak kueri: bangun array id sekali (O(|V|+|E|)), lalu jawab tiap kueri dalam O(1).</li>
    <li>Dua simpul beda komponen tidak mungkin memiliki lintasan penghubung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian keterhubungan s–t adalah bentuk keputusan paling dasar dari penelusuran graf (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih early exit jika hanya bertanya satu pasang; pilih pra-hitung id jika terdapat puluhan kueri.</p>
  <ul>
    <li>Cek id[s] == id[t] bila tabel id tersedia.</li>
    <li>Jika tidak, jalankan penelusuran dari s hingga t muncul atau wadah kosong.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada Subbab 10A: kueri (1, 3) → terhubung (id sama = 1); kueri (1, 5) → tidak terhubung (id 1 ≠ 2).</p>
  <ul>
    <li>Latihan: pada graf 100 simpul dengan 50 kueri keterhubungan, strategi mana lebih hemat? (pra-hitung tabel id sekali).</li>
    <li>Latihan: sebutkan batas atas kueri bila kita memakai early exit BFS (bisa berhenti di langkah pertama jika s-t bertetangga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kueri dinamis dengan penyisipan/penghapusan sisi online.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke uji keterhubungan dua sisi / bipartit pada Subbab 10D. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>D. Uji graf bipartit dengan pewarnaan dua warna BFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodifikasi BFS agar menugaskan dua warna bergantian (merah/biru) pada tiap lapisan jarak untuk menguji apakah graf bipartit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf bipartit ⇔ dapat diwarnai 2 warna tanpa dua simpul bertetangga berwarna sama.</li>
    <li>BFS memberi warna 0 pada L_genap dan warna 1 pada L_ganjil.</li>
    <li>Konflik warna (dua tetangga berwarna sama) membuktikan adanya siklus ganjil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema klasik menyatakan graf tak berarah bersifat bipartit jika dan hanya jika tidak memuat siklus berpanjang ganjil, yang terdeteksi langsung saat BFS menemukan sisi di lapisan yang sama (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi pewarnaan BFS pada setiap komponen bila graf terputus.</p>
  <ul>
    <li>Warnai akar s dengan warna 0.</li>
    <li>Tiap tetangga putih v diberi warna (1 - warna[u]).</li>
    <li>Jika v sudah berwarna sama dengan warna[u], simpulkan BUKAN bipartit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: siklus C_4 (A-B-C-D-A): A(0) → B(1), D(1) → C(0). Semua sisi menghubungkan warna berbeda → BIPARTIT! Pada segitiga C_3: A(0) → B(1), C(1); sisi BC menghubungkan 1–1 → BUKAN bipartit.</p>
  <ul>
    <li>Latihan: uji apakah siklus C_6 bipartit (ya, panjang genap).</li>
    <li>Latihan: uji apakah graf lengkap K_4 bipartit (tidak, memuat segitiga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan BFS untuk uji 2-pewarnaan saja; pewarnaan umum k-warna milik Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas BFS di luar masalah jarak. Sumber: Rosen (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Pada graf terputus, satu komponen bisa bipartit sementara komponen lain memuat segitiga; pastikan loop luar memeriksa seluruh komponen.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan jembatan konseptual dari komponen ke konektivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal singkat peran penghapusan satu simpul atau sisi terhadap bertambahnya jumlah komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi jembatan (bridge): jika dihapus, jumlah komponen k naik 1.</li>
    <li>Simpul potong (cut vertex): jika dihapus, komponen terbelah.</li>
    <li>Penjelasan intuitif sebagai pengantar teori konektivitas lanjut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf pohon, seluruh n - 1 sisinya merupakan jembatan karena penghapusan satu sisi mana pun menaikkan jumlah komponen dari 1 menjadi 2 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu sisi kandidat dengan memeriksa apakah masih ada jalur alternatif (siklus) yang menghubungkan kedua ujungnya.</p>
  <ul>
    <li>Jika sisi berada pada suatu siklus, ia BUKAN jembatan.</li>
    <li>Jika tidak berada pada siklus mana pun, ia adalah jembatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf 6 simpul {A,B,C,D,E,F} dengan sisi {AB, BC, CA, CD, DE, EF, FD}: sisi CD adalah satu-satunya jembatan. Menghapus CD memecah graf menjadi 2 komponen: {A,B,C} dan {D,E,F}.</p>
  <ul>
    <li>Latihan: sebutkan semua jembatan pada graf lintasan P_4 (ketiga sisinya: AB, BC, CD).</li>
    <li>Latihan: berapa banyak jembatan pada siklus C_5 (0 jembatan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Tarjan low-link secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menuju perbandingan menyeluruh BFS vs DFS pada Bab 11. Sumber: Rosen (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Membandingkan BFS dan DFS</h2></summary>

<p><strong>Catatan:</strong> Memilih antara BFS dan DFS bergantung pada tujuan masalah, bentuk graf, dan batasan memori. Bab ini menyusun perbandingan terstruktur di lima dimensi utama beserta panduan keputusan cepat. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Tabel perbandingan struktur data, waktu, memori, dan jalur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan spesifikasi inti BFS dan DFS secara berdampingan dalam satu ringkasan padat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur data: antrean FIFO (BFS) vs tumpukan/rekursi LIFO (DFS).</li>
    <li>Waktu (adjacency list): sama-sama O(|V| + |E|).</li>
    <li>Memori puncak: lebar maksimum graf (BFS) vs kedalaman maksimum graf (DFS).</li>
    <li>Jalur terpendek tak berbobot: dijamin (BFS) vs tidak dijamin (DFS).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walau memiliki kompleksitas waktu asimtotik identik O(|V| + |E|), BFS dan DFS sangat berbeda dalam penggunaan memori serta sifat jalur yang dihasilkan (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel pembanding empat dimensi sebelum memilih algoritma pada soal aplikasi.</p>
  <ul>
    <li>Cocokkan kebutuhan jalur terpendek.</li>
    <li>Pertimbangkan lebar vs kedalaman graf.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pohon biner sempurna setinggi h = 10 (2.047 simpul), lapisan terbawah BFS menampung 1.024 simpul sekaligus, sedangkan stack DFS hanya menampung paling banyak 11 simpul!</p>
  <ul>
    <li>Latihan: kebalikannya, pada graf lintasan panjang 1.000 simpul, berapa isi maksimum antrean BFS (1 simpul) vs stack DFS (1.000 simpul).</li>
    <li>Latihan: sebutkan kesamaan waktu tempuh keduanya pada adjacency list.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perbandingan konseptual dan skala teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis memori lebih rinci di Subbab 11B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan pemakaian memori pada graf lebar vs graf dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kapan memori menjadi penentu utama antara memilih antrean BFS atau tumpukan DFS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf bercabang lebar (breadth-heavy): BFS memakan memori jauh lebih besar.</li>
    <li>Graf rantai panjang (depth-heavy): DFS memakan memori jauh lebih besar.</li>
    <li>Batas atas terburuk keduanya tetap O(|V|).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf berfaktor cabang b dan kedalaman d, memori BFS berskala O(b^d) sedangkan memori DFS berskala O(b·d) atau O(d) untuk rekursi murni (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan rasio lebar terhadap tinggi graf sebelum memilih struktur kerja.</p>
  <ul>
    <li>Jika jumlah tetangga tiap simpul besar &amp; dangkal → DFS lebih hemat RAM.</li>
    <li>Jika graf panjang seperti koridor tunggal → BFS lebih hemat RAM.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pohon dengan faktor cabang b = 4 dan kedalaman d = 5, lapisan terakhir memuat 4^5 = 1.024 simpul (antrean BFS besar), sedangkan rekursi DFS hanya menahan 6 bingkai tumpukan.</p>
  <ul>
    <li>Latihan: hitung ukuran lapisan terakhir pohon biner (b = 2) pada kedalaman d = 8 (256 simpul).</li>
    <li>Latihan: jelaskan mengapa dalam graf kisi m×n BFS menyimpan sekitar min(m, n) hingga m+n simpul di garis depan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tanpa pembahasan teknik pembatasan memori seperti IDDFS.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pada perbandingan kemampuan aplikasi di Subbab 11C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Kesesuaian algoritma menurut jenis masalah graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan enam persoalan graf populer ke algoritma yang paling cocok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak/rute terpendek tak berbobot → BFS.</li>
    <li>Uji bipartit dua warna → BFS.</li>
    <li>Deteksi siklus berarah &amp; urutan topologis → DFS.</li>
    <li>Komponen terhubung &amp; keterjangkauan → BFS maupun DFS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih algoritma sesuai sifat invarian yang dibutuhkan menghindari kerja ganda dan kegagalan logika (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan keluaran inti soal terlebih dahulu: jarak minimum, struktur dependensi, atau sekadar daftar anggota komponen.</p>
  <ul>
    <li>Jika soal menyebut 'langkah minimum' → BFS.</li>
    <li>Jika soal menyebut 'prasyarat/urutan tugas/siklus berarah' → DFS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) langkah minimum papan catur untuk kuda → BFS. (2) mendeteksi referensi melingkar antar berkas → DFS. (3) menghitung jumlah pulau di peta kisi → keduanya sah.</p>
  <ul>
    <li>Latihan: pilih algoritma terbaik untuk mencari derajat pemisahan jejaring sosial (BFS).</li>
    <li>Latihan: pilih algoritma terbaik untuk menyusun urutan kompilasi modul (DFS topologis).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada masalah yang dicakup Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai panduan cepat sebelum latihan cerita Bab 15. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan pada contoh yang sama: urutan kunjungan &amp; pohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kembali kontras hasil BFS vs DFS pada graf 6 simpul dari Bab 2D dan Bab 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kunjungan BFS: A, B, C, D, E, F.</li>
    <li>Urutan kunjungan DFS: A, B, C, E, F, D.</li>
    <li>Panjang jalur A→F: BFS = 3 (optimal), DFS = 4 (tidak optimal).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf yang sama dan simpul awal yang sama tetap menghasilkan pohon rentang serta jarak yang jauh berbeda saat strategi antrean diganti tumpukan (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan kedua gambar pohon berdampingan untuk memeriksa tinggi dan lokasi sisi bukan pohon.</p>
  <ul>
    <li>Bandingkan d[F]: BFS 3 vs jalur DFS 4.</li>
    <li>Bandingkan jenis sisi sisa: BFS cross ({BC, EF}) vs DFS back ({AC, BD}).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan kontras pada graf 6 simpul: BFS melebar dengan dua cabang utama (B dan C), sedangkan DFS melurus menjadi satu rantai tunggal A-B-C-E-F-D tanpa percabangan.</p>
  <ul>
    <li>Latihan: sebutkan satu simpul yang posisinya jauh lebih awal di BFS dibanding DFS pada graf tersebut (D: ke-4 di BFS, ke-6 di DFS).</li>
    <li>Latihan: sebutkan mengapa sisi EF menjadi tree edge di DFS tapi cross edge di BFS.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan ulang contoh baku Bab 2D/3D.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan pemahaman konseptual sebelum masuk diagnosis kesalahan umum Bab 12. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>E. Pohon keputusan singkat memilih BFS atau DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum aturan pilih 3 langkah praktis untuk digunakan saat membaca soal baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek apakah butuh jarak/lapisan minimum (ya → BFS).</li>
    <li>Langkah 2: cek apakah butuh urutan topologis/deteksi siklus berarah (ya → DFS).</li>
    <li>Langkah 3: jika bebas (komponen/keterjangkauan), pilih yang lebih hemat memori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan sederhana menghilangkan keraguan saat menghadapi soal gabungan seperti pada Bab 17 (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jawab ketiga pertanyaan biner secara berurutan sebelum mulai menggambar tabel langkah.</p>
  <ul>
    <li>Tandai kata kunci 'minimum/terpendek/lapisan'.</li>
    <li>Tandai kata kunci 'siklus berarah/prasyarat/topologis'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal 'apakah ada rute dari gudang ke toko dan berapa perpindahan minimumnya?' memuat kata 'minimum' → langsung pilih BFS.</p>
  <ul>
    <li>Latihan: tentukan pilihan untuk 'apakah semua simpul terhubung?' (bebas; pilih salah satu).</li>
    <li>Latihan: tentukan pilihan untuk 'susun jadwal tugas berprasyarat' (DFS).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan algoritma berbobot (Dijkstra) yang sudah dipetakan di Bab 1E.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan melangkah ke klinik kesalahan umum Bab 12. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Penelusuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kekeliruan yang paling sering merusak hasil BFS dan DFS manual: terlambat menandai simpul, mencampur aturan FIFO/LIFO, salah mendeteksi siklus palsu, melupakan graf terputus, dan salah hitung cap waktu DFS. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Baru menandai simpul saat dikeluarkan dari antrean (BFS ganda)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan menaruh tanda dikunjungi saat dequeue sehingga satu simpul masuk antrean berkali-kali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: isi antrean membengkak dan simpul muncul ganda dalam Q.</li>
    <li>Dampak: nilai d[v] dan π[v] berisiko tertimpa.</li>
    <li>Koreksi: ubah warna PUTIH → ABU-ABU tepat saat enqueue.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penandaan saat enqueue menjamin setiap simpul masuk antrean tepat satu kali sepanjang eksekusi BFS (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan empat aksi serentak dalam satu paket: warna=ABU-ABU, d=d[u]+1, π=u, enqueue.</p>
  <ul>
    <li>Jangan memisahkan perintah enqueue dari pengubahan warna.</li>
    <li>Periksa Q tiap langkah: tidak boleh ada huruf simpul duplikat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada diamond {A-B, A-C, B-D, C-D}: jika D tidak diwarnai saat dimasukkan oleh B, maka saat C diproses D akan dimasukkan lagi → Q berisi [D, D] dan D dikunjungi dua kali!</p>
  <ul>
    <li>Latihan: audit antrean [C, D, D, E] dan identifikasi tanda bahayanya (D duplikat).</li>
    <li>Latihan: perbaiki urutan langkah untuk menghindari duplikasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada BFS antrean.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah galat terbesar pada latihan Bab 13. Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Aturan praktis: bila di dalam kolom Antrean Q Anda melihat satu simpul muncul dua kali, segera hentikan dan cek kembali langkah penandaan warna.</p>

  </details>

  <details>
  <summary><h3>B. Mencampur perilaku antrean dan tumpukan di tengah langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi saat pengerjaan BFS tiba-tiba mengambil elemen dari belakang (atau DFS mengambil dari depan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: jarak BFS tidak berurut naik (mis. d = 0, 1, 2, 1).</li>
    <li>Penyebab: kehilangan fokus antara ujung kiri dan kanan daftar.</li>
    <li>Koreksi: tandai label 'DEPAN → ... ← BELAKANG' di atas kolom antrean.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kali kesalahan mengambil elemen dari belakang antrean merusak seluruh jaminan jarak terpendek BFS (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret simpul yang diambil dari sisi kiri antrean BFS (atau dari sisi kanan tumpukan DFS).</p>
  <ul>
    <li>Beri tanda panah arah keluar-masuk pada wadah.</li>
    <li>Cek bahwa jarak simpul yang di-dequeue pada BFS tidak pernah turun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: Q = [B, C], lalu dequeue B → tambah D sehingga Q = [C, D]. Jika pembaca keliru mengambil D (belakang) alih-alih C (depan), ia sedang menjalankan DFS terselubung.</p>
  <ul>
    <li>Latihan: perbaiki urutan yang salah dari contoh Q = [C, D] (ambil C terlebih dahulu).</li>
    <li>Latihan: cek indikator jarak tak menurun untuk mengaudit apakah langkah Anda murni BFS.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsistensi mekanik penelusuran manual.</p>

  <h4>Keterkaitan</h4>
  <p>Berlaku pada seluruh latihan Bab 13 dan Bab 14. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Menganggap sisi ke orang tua sebagai siklus pada graf tak berarah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari alarm siklus palsu ketika DFS memindai kembali sisi yang baru saja dilalui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf tak berarah, sisi (u, v) tercatat di Adj[u] maupun Adj[v].</li>
    <li>Saat memproses v, u pasti muncul di Adj[v] dengan status ABU-ABU.</li>
    <li>Itu bukan siklus karena u adalah π[v].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecualian v ≠ π[u] wajib diterapkan pada setiap pemeriksaan sisi balik graf tak berarah (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai π[u] di samping simpul aktif sebelum mulai memindai daftar tetangganya.</p>
  <ul>
    <li>Tandai tetangga yang sama dengan π[u] sebagai 'orang tua (lewati)'.</li>
    <li>Laporkan siklus hanya jika v non-putih DAN v ≠ π[u].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada lintasan dua simpul A-B: mulai A → B (π[B]=A). Saat di B, melihat A ABU-ABU bukanlah siklus karena A = π[B].</p>
  <ul>
    <li>Latihan: periksa graf bintang K_{1,3}: berapa siklus sesungguhnya? (0 siklus).</li>
    <li>Latihan: tentukan kapan sisi menuju A benar-benar berarti siklus (jika π[u] ≠ A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus graf sederhana tak berarah.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan aturan Bab 6A. Sumber: Sedgewick &amp; Wayne (2011).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya pada multigraf dengan sisi ganda sejajar (dua sisi berbeda menghubungkan A dan B) barulah sisi kedua menuju π[u] membentuk siklus panjang 2.</p>

  </details>

  <details>
  <summary><h3>D. Melupakan loop luar pada graf terputus atau digraf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kecenderungan menghentikan penelusuran begitu wadah kosong tanpa memeriksa simpul putih tersisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: hasil urutan kunjungan berisi lebih sedikit simpul dari |V|.</li>
    <li>Dampak: jumlah komponen dihitung kurang dari sebenarnya dan siklus di komponen lain terlewat.</li>
    <li>Koreksi: akhiri setiap soal dengan cek 'panjang urutan == |V|?'.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa perulangan luar di seluruh V, BFS/DFS dapat melewatkan seluruh komponen terpisah atau simpul terisolasi (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selalu banyaknya simpul yang telah ditandai HITAM dengan total |V| pada soal.</p>
  <ul>
    <li>Coret setiap simpul di daftar V saat selesai.</li>
    <li>Jika masih ada simpul belum tercoret, mulai BFS/DFS baru dari simpul itu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada digraf {A→B, C→D}, berhenti setelah A→B menyisakan {C, D} tak terlaporkan. Dengan loop luar, DFS(C) langsung dijalankan untuk melengkapi {C, D}.</p>
  <ul>
    <li>Latihan: hitung simpul yang terlewat bila berhenti setelah BFS(A) pada Bab 7E (4 simpul: D, E, F, G).</li>
    <li>Latihan: tulis kriteria penghentian benar (seluruh V berstatus HITAM).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada BFS maupun DFS.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingat kembali aturan Bab 7B dan Bab 8A. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Salah cap waktu DFS akibat lupa menaikkan penghitung saat backtrack</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan tidak menaikkan time ketika menutup simpul sehingga nilai f[u] bertabrakan atau max f &lt; 2|V|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: terdapat dua simpul dengan waktu sama atau f terbesar ≠ 2|V|.</li>
    <li>Penyebab: menganggap hanya saat masuk (d[u]) yang memakan waktu.</li>
    <li>Koreksi: setiap event Masuk dan Tutup wajib menaikkan t sebesar +1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam penelusuran DFS standar, seluruh 2|V| angka bulat dari 1 sampai 2|V| harus terpakai tepat satu kali sebagai nilai d[u] atau f[u] (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cek cepat: susun semua nilai d dan f yang Anda tulis dan pastikan membentuk himpunan lengkap {1, 2, ..., 2|V|}.</p>
  <ul>
    <li>Periksa tidak ada angka ganda.</li>
    <li>Pastikan d[u] &lt; f[u] pada setiap baris simpul.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit pada 3 simpul A-B-C: himpunan nilai d dan f adalah {1, 2, 3, 4, 5, 6} → valid! Jika muncul {1, 2, 3, 3, 4, 5}, pasti terjadi kesalahan penghitung waktu saat backtrack.</p>
  <ul>
    <li>Latihan: audit pasangan d/f {A:1/5, B:2/4, C:3/4} (salah: angka 4 ganda dan max f = 5 ≠ 6).</li>
    <li>Latihan: perbaiki nilai f[B] dan f[A] (f[B]=5, f[A]=6).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketelitian pencatatan cap waktu manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan membekali pembaca sebelum latihan intensif Bab 13–14. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan BFS</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi paket latihan terstruktur BFS dari graf kecil 5 simpul, graf ber-siklus 7 simpul, graf kisi 2×3, hingga verifikasi tabel jarak dan pembahasan kunci bertahap. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>.</p>

  <details>
  <summary><h3>A. Latihan BFS graf tak berarah 5 simpul sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kelancaran membuat tabel antrean 5 kolom pada graf kecil dengan satu siklus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf: V = {A,B,C,D,E}, E = {AB, AC, BD, CD, DE}, mulai dari A.</li>
    <li>Gunakan urutan alfabetis di seluruh daftar tetangga.</li>
    <li>Hitung urutan kunjungan, jarak d[v], dan pohon BFS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu siklus 4 simpul (A-B-D-C-A) menguji kedisiplinan menandai simpul D tepat saat enqueue agar tidak masuk antrean dua kali (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti template tabel Bab 9A secara lengkap hingga antrean kosong.</p>
  <ul>
    <li>Baris 1 dequeue A → enqueue B, C.</li>
    <li>Baris 2 dequeue B → enqueue D.</li>
    <li>Baris 3 dequeue C → D sudah abu-abu (lewati).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: Q bergerak [A] → [B,C] → [C,D] → [D] → [E] → []. Urutan kunjungan: A, B, C, D, E. Jarak: d = {A:0, B:1, C:1, D:2, E:3}. Pohon BFS: {AB, AC, BD, DE}.</p>
  <ul>
    <li>Latihan lanjutan: mulai BFS dari E dan hitung jarak baru d[A] (tetap 3).</li>
    <li>Latihan lanjutan: sebutkan sisi bukan pohon saat mulai dari A ({CD}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan pemanasan berorde 5 simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran sebelum meningkat ke graf 7 simpul pada Subbab 13B. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>B. Latihan BFS graf bercabang 7 simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan BFS pada graf yang lebih padat untuk menguji pencatatan sisi silang dan rekonstruksi jalur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf: V = {1,2,3,4,5,6,7}, E = {1-2, 1-3, 2-4, 2-5, 3-5, 3-6, 4-7, 5-7, 6-7}.</li>
    <li>Mulai dari simpul 1 dengan urutan numerik menaik.</li>
    <li>Cari seluruh jarak d[v] dan satu jalur terpendek dari 1 ke 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf berlapis rapat, simpul 5 dan 7 sama-sama dapat dicapai lewat beberapa jalur berbeda sehingga disiplin urutan numerik menentukan π[v] (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak setiap langkah dequeue dan tandai tiap sisi silang yang terdeteksi.</p>
  <ul>
    <li>L_0 = {1}, L_1 = {2, 3}.</li>
    <li>L_2 = {4, 5, 6} (5 masuk lewat 2; dari 3 dilewati).</li>
    <li>L_3 = {7} (7 masuk lewat 4; dari 5 dan 6 dilewati).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: urutan kunjungan 1, 2, 3, 4, 5, 6, 7. Jarak d = {1:0, 2:1, 3:1, 4:2, 5:2, 6:2, 7:3}. Jalur terpendek: 1 → 2 → 4 → 7 (3 sisi). Sisi bukan pohon: {3-5, 5-7, 6-7}.</p>
  <ul>
    <li>Latihan: hitung berapa banyak jalur terpendek panjang 3 dari 1 ke 7 (ada 4: 1-2-4-7, 1-2-5-7, 1-3-5-7, 1-3-6-7).</li>
    <li>Latihan: verifikasi jumlah sisi pohon = 6 = 7 - 1.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada graf tak berarah terhubung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pada representasi kisi di Subbab 13C. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>C. Latihan BFS pada graf kisi 2×3 (grid)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan BFS pada peta petak 2 baris × 3 kolom di mana tiap petak bertetangga secara ortogonal (atas/bawah/kiri/kanan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul: (1,1), (1,2), (1,3), (2,1), (2,2), (2,3).</li>
    <li>Tidak ada gerak diagonal; jarak Manhattan sama dengan jarak BFS.</li>
    <li>Mulai dari sudut kiri atas (1,1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf kisi m×n tanpa rintangan, jarak BFS dari (r_1, c_1) ke (r_2, c_2) tepat sama dengan jarak Manhattan |r_1 - r_2| + |c_1 - c_2| (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah petak menjadi label pendek agar antrean tetap rapi (mis. r1c1 atau A..F).</p>
  <ul>
    <li>L_0 = {(1,1)}.</li>
    <li>L_1 = {(1,2), (2,1)}.</li>
    <li>L_2 = {(1,3), (2,2)}.</li>
    <li>L_3 = {(2,3)}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: d(1,1→2,3) = |1-2| + |1-3| = 3 sisi. Semua petak memiliki selisih |d[u]-d[v]| = 1 sehingga graf kisi otomatis bersifat bipartit!</p>
  <ul>
    <li>Latihan: jika petak (1,2) dan (2,2) ditutup (tembok), apakah (2,3) terjangkau dari (1,1)? (tidak).</li>
    <li>Latihan: jika hanya (2,2) ditutup, hitung jarak baru ke (2,3) (tetap 3 lewat (1,1)-(1,2)-(1,3)-(2,3)).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya graf kisi kecil tanpa diagonal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan penyelesaian soal labirin jaringan pada Bab 15. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>D. Latihan BFS graf terputus dengan simpul terisolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji penerapan loop luar BFS pada graf 6 simpul yang memuat satu simpul terisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V = {A,B,C,D,E,F}, E = {AB, BC, DE}.</li>
    <li>Tentukan urutan komponen, array id, dan sisi hutan.</li>
    <li>Pastikan simpul F tidak terlewat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpul F berderajat 0 wajib tetap tercatat sebagai komponen ke-3 berukuran 1 dengan d[F] = 0 (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan loop luar alfabetis A sampai F.</p>
  <ul>
    <li>BFS(A) → K1 = {A, B, C}.</li>
    <li>BFS(D) → K2 = {D, E}.</li>
    <li>BFS(F) → K3 = {F}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: k = 3 komponen, id = {A:1, B:1, C:1, D:2, E:2, F:3}, total sisi hutan = 6 - 3 = 3 ({AB, BC, DE}).</p>
  <ul>
    <li>Latihan: tambahkan sisi {CF} dan hitung ulang jumlah komponen (2 komponen).</li>
    <li>Latihan: uji apakah A dan E terhubung (tidak).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memperkuat prosedur Bab 7B–D.</p>

  <h4>Keterkaitan</h4>
  <p>Diikuti pembahasan audit mandiri pada Subbab 13E. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan kunci dan verifikasi silang jarak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan daftar periksa verifikasi cepat terhadap seluruh kunci latihan Subbab 13A–D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: semua |V| simpul dikunjungi tepat satu kali.</li>
    <li>Cek 2: pada setiap sisi (u, v), |d[u] - d[v]| ≤ 1.</li>
    <li>Cek 3: |E_tree| = |V| - k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit |d[u] - d[v]| ≤ 1 pada seluruh sisi graf tak berarah adalah uji matematis terkuat untuk membuktikan tabel jarak BFS bebas galat (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu per satu sisi bukan pohon hasil latihan 13A–C.</p>
  <ul>
    <li>13A sisi CD: |d[C] - d[D]| = |1 - 2| = 1 ≤ 1 (sah).</li>
    <li>13B sisi 3-5: |1 - 2| = 1; sisi 5-7: |2 - 3| = 1; sisi 6-7: |2 - 3| = 1 (sah).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh latihan 13A–D lolos ketiga aturan kekekalan: tidak ada duplikasi antrean, tidak ada loncatan jarak ≥ 2, dan jumlah sisi hutan tepat |V| - k.</p>
  <ul>
    <li>Latihan: cari kesalahan pada klaim jarak d = {A:0, B:1, D:3} untuk graf {AB, BD} (melanggar |1-3|=2 &gt; 1).</li>
    <li>Latihan: perbaiki menjadi d[D] = 2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dan membuka paket latihan DFS di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penyeimbang langsung bagi paket latihan DFS Bab 14. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan DFS</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pengerjaan DFS lengkap pada graf tak berarah, deteksi siklus, digraf berklasifikasi sisi, serta pengurutan topologis DAG menggunakan format tabel waktu d[u]/f[u] Bab 9B. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Latihan DFS graf tak berarah 5 simpul dengan cap waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat urutan masuk/keluar d[u]/f[u] lengkap pada graf 5 simpul yang sama dengan Latihan 13A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf: V = {A,B,C,D,E}, E = {AB, AC, BD, CD, DE}, mulai dari A.</li>
    <li>Gunakan urutan alfabetis.</li>
    <li>Hitung d[u], f[u], dan identifikasi sisi balik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena semua simpul terhubung dari A, nilai waktu selesai terbesar tepat f[A] = 2×5 = 10 (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti alur menyelam A → B → D → C (tutup C!) lalu kembali ke D → E.</p>
  <ul>
    <li>Masuk: A(1) → B(2) → D(3) → C(4).</li>
    <li>C lihat A abu-abu (back edge CA), tutup C(5).</li>
    <li>Dari D ke E(6) → tutup E(7), D(8), B(9), A(10).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: d/f = {A:1/10, B:2/9, C:4/5, D:3/8, E:6/7}. Sisi balik: {CA}. Siklus ditemukan: A - B - D - C - A (panjang 4).</p>
  <ul>
    <li>Latihan: bandingkan jalur pohon DFS dari A ke C (A-B-D-C, panjang 3) terhadap BFS (A-C, panjang 1).</li>
    <li>Latihan: verifikasi bahwa interval {1..10} lengkap tanpa ganda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memakai graf yang sama dengan Bab 13A untuk kontras langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pada latihan deteksi siklus digraf di Subbab 14B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Latihan deteksi siklus pada digraf 5 simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kemampuan membedakan back edge (siklus) dari cross/forward edge pada graf berarah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Digraf 1: {A→B, B→C, C→D, D→B, A→E}.</li>
    <li>Digraf 2: {A→B, B→C, A→C, C→D, B→D}.</li>
    <li>Tentukan mana yang DAG dan mana yang memuat siklus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya sisi yang menunjuk simpul berstatus ABU-ABU yang membuktikan adanya siklus berarah (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat stack aktif pada tiap langkah dan periksa warna tujuan setiap sisi.</p>
  <ul>
    <li>Pada Digraf 1: A→B→C→D, sisi D→B menunjuk B yang sedang ABU-ABU → SIKLUS!</li>
    <li>Pada Digraf 2: seluruh sisi menuju simpul putih atau hitam → DAG.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: Digraf 1 memuat siklus B → C → D → B (panjang 3). Digraf 2 adalah DAG murni (A→C adalah forward edge dan B→D adalah cross/forward edge tergantung urutan).</p>
  <ul>
    <li>Latihan: ubah arah satu sisi pada Digraf 2 sehingga tercipta siklus panjang 3 (mis. balik A→C menjadi C→A).</li>
    <li>Latihan: sebutkan semua simpul yang tetap terjangkau dari A di Digraf 1 (semua 5 simpul).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada deteksi siklus digraf berorde kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan pengurutan topologis pada Subbab 14C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Latihan pengurutan topologis DAG prasyarat tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan pengerjaan 6 tugas berprasyarat menggunakan urutan f[u] menurun hasil DFS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tugas: {A,B,C,D,E,F}, panah prasyarat: {A→C, B→C, B→D, C→E, D→E, E→F}.</li>
    <li>Jalankan DFS mulai dari A sesuai alfabet dengan loop luar.</li>
    <li>Urutkan hasil berdasarkan f menurun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan topologis valid memastikan seluruh prasyarat setiap tugas selesai sebelum tugas tersebut dimulai (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan DFS(A), lalu lanjutkan loop luar ke B yang masih putih.</p>
  <ul>
    <li>DFS(A): A(1)→C(2)→E(3)→F(4), tutup F(5), E(6), C(7), A(8).</li>
    <li>DFS(B): B(9)→D(10)→(E hitam), tutup D(11), B(12).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci nilai f: B(12), D(11), A(8), C(7), E(6), F(5). Urutan topologis: B, D, A, C, E, F. Cek seluruh 6 panah: semuanya mengarah ke kanan!</p>
  <ul>
    <li>Latihan: berikan satu urutan topologis lain yang sah (mis. A, B, C, D, E, F).</li>
    <li>Latihan: verifikasi apakah B, A, C, D, E, F juga sah (ya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan metode DFS waktu selesai f[u].</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan klasifikasi penuh sisi digraf di Subbab 14D. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Latihan klasifikasi lengkap seluruh sisi digraf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketelitian melabeli keempat kelas sisi (tree, back, forward, cross) pada satu hasil DFS utuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan digraf Subbab 14B (Digraf 2) ditambah sisi E→B dan B→B.</li>
    <li>Jalankan DFS mulai dari A dengan urutan alfabet.</li>
    <li>Labeli setiap sisi tepat satu dari 4 kategori.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sisi digraf harus diuji berdasarkan kondisi warna simpul tujuan tepat pada saat sisi tersebut pertama kali dipindai (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar semua sisi lalu tulis kolom (Warna v, d[u] vs d[v], Jenis Sisi).</p>
  <ul>
    <li>A(1)→B(2)→C(3)→D(4), tutup D(5), C(6), B(7), A(8).</li>
    <li>A→C (C hitam, d[A]=1 &lt; d[C]=3) → forward.</li>
    <li>B→D (D hitam, d[B]=2 &lt; d[D]=4) → forward.</li>
    <li>B→B (B abu-abu) → back.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ditambah simpul E(9) dengan sisi E→B (B hitam, d[B]=2 &lt; d[E]=9) → E→B adalah cross edge. Seluruh 4 jenis sisi muncul tepat dalam satu latihan!</p>
  <ul>
    <li>Latihan: hitung jumlah tree edge dari contoh 5 simpul (A,B,C,D,E) dengan 2 komponen (3 tree edge: A→B, B→C, C→D).</li>
    <li>Latihan: buktikan mengapa tidak ada cross edge yang menuju simpul putih.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menekankan presisi waktu evaluasi warna.</p>

  <h4>Keterkaitan</h4>
  <p>Diikuti pembahasan audit Teorema Kurung pada Subbab 14E. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan kunci dan uji Teorema Kurung pada hasil DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi seluruh pasangan [d[u], f[u]] pada latihan Subbab 14A–D memakai Teorema Kurung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interval dua simpul harus saling lepas penuh atau bersarang penuh.</li>
    <li>Tidak boleh terjadi tumpang tindih parsial seperti [1, 4] dan [3, 6].</li>
    <li>Total angka tepat {1..2|V|}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Kurung menjamin struktur rekursi DFS sahih secara matematis (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis rentang sederhana untuk mengecek apakah ada interval yang saling menyilang.</p>
  <ul>
    <li>14A: A=[1,10], B=[2,9], D=[3,8], C=[4,5], E=[6,7] — semua bersarang bersih.</li>
    <li>14C: [1,8] dan [9,12] saling lepas penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh kunci latihan 14A–D memenuhi Teorema Kurung tanpa satu pun tumpang tindih parsial dan nilai f maksimum selalu sama dengan 2|V|.</p>
  <ul>
    <li>Latihan: temukan pelanggaran Teorema Kurung pada {[1,4], [2,5]} (tumpang tindih parsial — mustahil terjadi pada DFS sah).</li>
    <li>Latihan: periksa apakah [4,5] dan [6,7] di 14A saling lepas (ya, C dan E bersaudara).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 dan siap memasuki aplikasi soal cerita Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang menuju soal cerita jaringan pada Bab 15. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Penelusuran Jaringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario nyata ke dalam graf, memilih strategi penelusuran yang tepat (BFS atau DFS), menjalankan langkah penyelesaian ringkas, dan menafsirkan hasilnya kembali ke bahasa masalah. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Transit kereta minimum antar stasiun (BFS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan jaringan stasiun kereta tanpa bobot waktu dan mencari rute dengan jumlah perhentian paling sedikit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul: stasiun; sisi: jalur langsung antar dua stasiun.</li>
    <li>Karena yang dicari adalah minimum transit/perhentian, BFS adalah pilihan tepat.</li>
    <li>Hasil akhir: rute eksplisit dan banyaknya perhentian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan transit tak berbobot, setiap sisi mewakili satu segmen perjalanan sehingga BFS langsung menghasilkan rute minimum transit (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan BFS dari stasiun asal hingga stasiun tujuan ditemukan, lalu rekonstruksi jalur memakai π.</p>
  <ul>
    <li>Stasiun: {S1..S6}, jalur: {S1-S2, S1-S3, S2-S4, S3-S5, S4-S6, S5-S6}.</li>
    <li>Asal S1, tujuan S6.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil BFS: S1(0) → S2(1), S3(1) → S4(2), S5(2) → S6(3). Rute minimum transit: S1 → S2 → S4 → S6 (3 segmen, 2 stasiun transit).</p>
  <ul>
    <li>Latihan: jika jalur langsung S2-S6 dibuka, berapa jumlah segmen minimum baru (2 segmen).</li>
    <li>Latihan: sebutkan mengapa DFS tidak cocok untuk jaminan transit minimum.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan waktu tempuh berbeda (ranah Dijkstra Buku 27).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke skenario jaringan komputer pada Subbab 15B. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi keterjangkauan paket pada jaringan lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah dua komputer dalam jaringan kabel dapat saling berkomunikasi dan mengidentifikasi komputer terisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul: perangkat komputer/router; sisi: tautan kabel aktif.</li>
    <li>Gunakan BFS/DFS loop luar untuk memetakan subnet terpisah.</li>
    <li>Laporkan apakah komputer sumber dan tujuan berada di satu komponen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji keterjangkauan paket antar perangkat setara langsung dengan uji keterhubungan s–t pada graf jaringan (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun array id komponen dari daftar tautan kabel aktif.</p>
  <ul>
    <li>Perangkat: {R1, PC1, PC2, PC3, PC4, PC5}.</li>
    <li>Tautan aktif: {R1-PC1, R1-PC2, PC2-PC3, PC4-PC5}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: K1 = {R1, PC1, PC2, PC3}, K2 = {PC4, PC5}. PC1 dapat menjangkau PC3 (id sama = 1), tetapi tidak dapat menjangkau PC5 (id 1 ≠ 2). Tambahan 1 kabel saja (mis. PC3-PC4) langsung menyatukan jaringan.</p>
  <ul>
    <li>Latihan: sebutkan jalur dari PC1 ke PC3 (PC1 - R1 - PC2 - PC3).</li>
    <li>Latihan: hitung minimum kabel baru agar seluruh 6 perangkat saling terhubung (1 kabel).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada topologi fisik biner aktif/mati tanpa kapasitas bandwidth.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori komponen Bab 10 ke masalah dunia nyata. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Deteksi kebuntuan dependensi paket perangkat lunak (DFS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan dependensi antar pustaka perangkat lunak sebagai digraf dan memakai DFS untuk menangkap ketergantungan melingkar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul: modul; panah A→B artinya modul A membutuhkan B.</li>
    <li>Siklus berarah berarti instalasi mustahil diurutkan (deadlock).</li>
    <li>Gunakan status warna ABU-ABU DFS untuk mendeteksi siklus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketergantungan modul perangkat lunak bebas konflik tepat ketika graf dependensinya merupakan DAG (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan DFS berarah; jika tidak ada back edge, susun urutan instalasi dari f menaik/menurun sesuai konvensi arah panah.</p>
  <ul>
    <li>Modul: {App, Auth, DB, Net}.</li>
    <li>Ketergantungan: {App→Auth, App→Net, Auth→DB, Net→Auth}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil DFS dari App: App(1) → Auth(2) → DB(3) tutup(4), tutup Auth(5), Net(6) → (Auth hitam, cross edge), tutup Net(7), App(8). Tidak ada back edge → DAG sah! Urutan instalasi (dari dasar ke atas): DB, Auth, Net, App.</p>
  <ul>
    <li>Latihan: jika ditambah DB→App, apa yang terjadi? (muncul back edge DB→App → siklus instalasi gagal!).</li>
    <li>Latihan: verifikasi tidak ada ketergantungan melingkar pada graf awal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan konseptual dependensi tanpa manajer paket tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 8C–D. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>D. Menavigasi labirin petak dengan BFS jarak terpendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah peta labirin sederhana menjadi graf kisi untuk menentukan langkah keluar tercepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Petak kosong = simpul; dinding = tidak ada simpul.</li>
    <li>Gerak hanya horizontal atau vertikal (bobot 1 per langkah).</li>
    <li>BFS menjamin jumlah langkah keluar terkecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah jalur keluar tercepat di labirin diskrit adalah kasus khusus BFS pada subgraf kisi (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai simpul awal dengan 0 dan isi lapisan angka 1, 2, 3 langsung pada peta petak.</p>
  <ul>
    <li>Mulai dari petak S (d = 0).</li>
    <li>Sebarkan angka k+1 ke seluruh petak kosong tetangga yang belum terisi sampai menyentuh T.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh labirin 3×3 dengan dinding di (1,2) dan (2,2), S di (1,1), T di (1,3): S(1,1)=0 → (2,1)=1 → (3,1)=2 → (3,2)=3 → (3,3)=4 → (2,3)=5 → T(1,3)=6 langkah. Tidak ada rute lebih pendek.</p>
  <ul>
    <li>Latihan: bila dinding (2,2) dibuka, berapa langkah minimum baru dari S ke T? (4 langkah: (1,1)-(2,1)-(2,2)-(2,3)-(1,3)).</li>
    <li>Latihan: jelaskan mengapa DFS bisa tersesat lebih lama di jalan buntu sebelum menemukan T.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ukuran labirin kecil untuk simulasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan langsung dari graf kisi Latihan 13C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>E. Validasi model graf sebelum menarik kesimpulan dunia nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah asumsi pemodelan (arah, bobot, simpul hilang) benar-benar cocok dengan situasi soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: apakah jalan satu arah sudah digambar berarah?</li>
    <li>Cek 2: apakah bobot waktu/biaya memang seragam?</li>
    <li>Cek 3: apakah hasil jalur benar-benar dapat dilewati di kenyataan?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma BFS/DFS yang dieksekusi sempurna tetap memberi jawaban menyesatkan bila representasi graf asalnya tidak akurat (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satu kalimat verifikasi asumsi tepat di bawah jawaban numerik akhir.</p>
  <ul>
    <li>Cocokkan aturan satu arah/dua arah.</li>
    <li>Cocokkan arti satuan 1 sisi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada soal kereta Subbab 15A, hasil 2 transit akurat untuk meminimalkan jumlah pemberhentian, tetapi bila jalur S1-S2 macet 60 menit sedangkan jalur lain 5 menit, asumsi tak berbobot tidak lagi memadai.</p>
  <ul>
    <li>Latihan: sebutkan satu asumsi tersembunyi pada model kabel Subbab 15B (semua kabel menyala dua arah tanpa kegagalan paket).</li>
    <li>Latihan: perbaiki kesimpulan bila terdapat jalan satu arah pada labirin.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dan mempersiapkan analisis kuantitatif langkah pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi penerapan teori graf dalam praktik. Sumber: Rosen (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Banyak Langkah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung secara konkret berapa kali operasi dasar dilakukan pada BFS dan DFS—mengapa keduanya sama-sama berjalan dalam waktu O(|V| + |E|) dengan adjacency list, tetapi membengkak ke O(|V|^2) bila memakai adjacency matrix. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Menghitung kerja simpul dan sisi pada daftar ketetanggaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan jumlah operasi total dengan menjumlahkan biaya inisialisasi simpul dan biaya pemindaian sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisialisasi warna, d, π: tepat |V| operasi.</li>
    <li>Operasi antrean/tumpukan: paling banyak |V| masuk dan |V| keluar.</li>
    <li>Pemindaian sisi: Σ_{u ∈ V} deg(u) = 2|E| (tak berarah) atau |E| (berarah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan representasi daftar ketetanggaan, total waktu BFS maupun DFS adalah Θ(|V| + |E|) pada seluruh graf yang terhubung (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |V| + 2|E| untuk memperkirakan langkah kerja pada graf tak berarah.</p>
  <ul>
    <li>Catat |V| dan |E|.</li>
    <li>Gunakan Lemma Jabat Tangan: Σ deg(u) = 2|E|.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf 10 simpul dan 15 sisi tak berarah: inisialisasi 10 langkah, enqueue/dequeue maks 20 langkah, pemindaian sisi 2×15 = 30 langkah. Total sekitar 60 operasi dasar.</p>
  <ul>
    <li>Latihan: hitung banyak pemindaian sisi pada digraf 10 simpul dan 15 sisi berarah (tepat 15).</li>
    <li>Latihan: sebutkan mengapa pada graf padat (|E| ≈ |V|^2), O(|V| + |E|) disederhanakan menjadi O(|V|^2).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstanta mesin mikroprosesor nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan terhadap matriks ketetanggaan di Subbab 16B. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>B. Dampak representasi matriks ketetanggaan O(|V|^2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa mengganti adjacency list menjadi adjacency matrix memaksa pemindaian seluruh baris meski tetangga sedikit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap simpul u yang diproses wajib memindai |V| kolom baris ke-u.</li>
    <li>Untuk |V| simpul, total pemeriksaan sel matriks = |V|^2.</li>
    <li>Boros untuk graf jarang (sparse) seperti jaringan jalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks ketetanggaan, kompleksitas waktu BFS dan DFS menjadi Θ(|V|^2) terlepas dari seberapa kecil nilai |E| (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan angka |V|^2 terhadap |V| + 2|E| untuk memilih representasi paling hemat.</p>
  <ul>
    <li>Jika |E| jauh lebih kecil dari |V|^2 → pakai adjacency list.</li>
    <li>Jika graf hampir lengkap (|E| ≈ |V|^2/2) → matriks kompetitif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf jarang 1.000 simpul dan 2.000 sisi: adjacency list memindai 1.000 + 4.000 = 5.000 elemen, sedangkan matriks ketetanggaan wajib memindai 1.000 × 1.000 = 1.000.000 sel (200 kali lebih banyak!).</p>
  <ul>
    <li>Latihan: bandingkan biaya pada graf 50 simpul dan 60 sisi (list: 170 vs matriks: 2.500).</li>
    <li>Latihan: hitung rasio penghematan pada graf 100 simpul dan 100 sisi (list: 300 vs matriks: 10.000 → ~33×).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Representasi matriks ketetanggaan merujuk Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan struktur data dengan efisiensi algoritma. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Taksiran batas bawah dan atas untuk pohon vs graf lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya penelusuran pada dua ekstrem: graf paling jarang yang terhubung (pohon) dan graf paling padat (graf lengkap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon berorde n: |E| = n - 1 → total langkah O(n).</li>
    <li>Graf lengkap K_n: |E| = n(n-1)/2 → total langkah O(n^2).</li>
    <li>Graf terputus tanpa sisi: tetap O(n) akibat loop luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf sederhana terhubung berorde n, jumlah sisi memenuhi n - 1 ≤ |E| ≤ n(n-1)/2 sehingga waktu BFS/DFS berada di antara Θ(n) dan Θ(n^2) (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan rumus |E| untuk masing-masing kelas graf ke ekspresi |V| + 2|E|.</p>
  <ul>
    <li>Pohon n = 20: |E| = 19 → pemindaian sisi = 38.</li>
    <li>Lengkap K_{20}: |E| = 190 → pemindaian sisi = 380 (10 kali lipat!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh konkret: pada n = 100, pohon hanya butuh 100 + 198 = 298 langkah, sedangkan K_{100} butuh 100 + 9.900 = 10.000 langkah (≈ 33,5 kali lebih besar).</p>
  <ul>
    <li>Latihan: hitung jumlah pemindaian sisi pada siklus C_{50} (100).</li>
    <li>Latihan: hitung jumlah pemindaian sisi pada K_{10} (90).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan asimtotik pada adjacency list.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas rentang kinerja algoritma pada berbagai kepadatan graf. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Menaksir puncak isi antrean BFS dan stack DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan kebutuhan ruang ekstra O(|V|) berdasarkan lebar atau tinggi maksimum graf.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Antrean BFS: puncak sama dengan ukuran lapisan terbesar plus sebagian lapisan berikutnya.</li>
    <li>Stack DFS: puncak sama dengan panjang lintasan rekursi terdalam.</li>
    <li>Total ruang mencakup larik warna/d/π/id: tetap Θ(|V|).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walau ukuran antrean atau stack dapat bervariasi tajam, larik status per simpul memastikan memori total kedua algoritma selalu Θ(|V|) (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir lebar puncak untuk BFS dan kedalaman puncak untuk DFS sebelum mengalokasikan memori.</p>
  <ul>
    <li>Pada pohon biner seimbang 1.023 simpul: lebar BFS ≈ 512, kedalaman DFS ≈ 10.</li>
    <li>Pada lintasan 1.000 simpul: lebar BFS = 1, kedalaman DFS = 1.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menelusuri graf grid persegi 100×100 (10.000 simpul). Garis depan BFS paling lebar hanya sekitar 100–141 simpul (diagonal grid), sedangkan DFS bisa melingkar sedalam hampir 10.000 simpul!</p>
  <ul>
    <li>Latihan: hitung lebar puncak BFS pada graf bintang 100 daun (100 simpul di L_1).</li>
    <li>Latihan: hitung kedalaman puncak DFS pada graf bintang yang sama (2 simpul: pusat + 1 daun).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada taksiran ruang bantu tanpa overhead bahasa pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel perbandingan memori Bab 11B. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menaksir biaya saat graf diperbesar dua kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi penskalaan: apa yang terjadi pada waktu penelusuran ketika ukuran graf (n dan m) digandakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf jarang (m = c·n): menggandakan n hanya menggandakan waktu (~2×).</li>
    <li>Pada graf padat (m ≈ n^2/2): menggandakan n melipatempatkan waktu (~4×).</li>
    <li>Pada matriks ketetanggaan: selalu melipatempatkan waktu (~4×).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat linear O(|V| + |E|) menjadikan BFS/DFS amat skalabel untuk jaringan besar yang jarang seperti web dan jejaring sosial (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan 2n ke rumus biaya masing-masing kasus lalu hitung rasio terhadap biaya awal.</p>
  <ul>
    <li>Rasio jarang: (2n + 2m)/(n + m) = 2.</li>
    <li>Rasio padat: (2n)^2 / n^2 = 4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jejaring kota dengan rata-rata 4 jalan per persimpangan (graf jarang, m ≈ 2n). Jika jumlah persimpangan naik dari 10.000 ke 20.000, waktu BFS hanya naik ~2 kali lipat (bukan 4 kali lipat).</p>
  <ul>
    <li>Latihan: hitung faktor kenaikan waktu BFS bila n naik 10× pada graf pohon (10×).</li>
    <li>Latihan: hitung faktor kenaikan waktu pada graf K_n bila n naik 10× (~100×).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum menggabungkan BFS dan DFS pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bekal efisiensi untuk kajian kasus Bab 18. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan BFS dan DFS</h2></summary>

<p><strong>Catatan:</strong> Banyak persoalan graf kompleks memadukan kekuatan BFS dan DFS dalam satu alur kerja: misalnya memakai DFS untuk mendeteksi siklus atau mengurutkan tugas, lalu memakai BFS untuk mengukur jarak minimum atau memvalidasi lapisan keterhubungan. Rujukan utama bab: <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>; <a href="https://algs4.cs.princeton.edu/">Sedgewick &amp; Wayne (2011)</a>.</p>

  <details>
  <summary><h3>A. Mendeteksi komponen &amp; siklus (DFS) lalu jarak minimum (BFS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai dua fase penelusuran berurutan pada satu graf tak berarah untuk memperoleh profil struktural lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (DFS): hitung jumlah komponen k dan cek keberadaan siklus (sisi balik).</li>
    <li>Fase 2 (BFS): dari simpul asal s pada komponen utama, hitung jarak terpendek d[v] dan diameter lokal.</li>
    <li>Total biaya gabungan tetap O(|V| + |E|).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan satu kali DFS dilanjutkan satu kali BFS hanya menggandakan faktor konstanta tanpa mengubah orde asimtotik O(|V| + |E|) (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reset array warna ke PUTIH sebelum memulai Fase 2 agar BFS tidak melewati simpul yang sudah HITAM dari DFS.</p>
  <ul>
    <li>Simpan hasil k dan status siklus dari Fase 1.</li>
    <li>Reset warna dan jalankan BFS pada Fase 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf 6 simpul {A,B,C,D,E,F}, E = {AB, BC, CA, DE, EF}: Fase 1 DFS menemukan k = 2 komponen dan 1 siklus (A-B-C-A). Fase 2 BFS dari A memberi jarak lokal {A:0, B:1, C:1} dan mengonfirmasi D, E, F tak terjangkau (∞).</p>
  <ul>
    <li>Latihan: jelaskan apa yang terjadi bila lupa mereset array warna antara Fase 1 dan Fase 2 (BFS langsung berhenti kosong!).</li>
    <li>Latihan: sebutkan batas maksimum jarak lokal komponen K1 (1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penggabungan dua fase sekuensial.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi pola validasi silang di Subbab 17B–C. Sumber: Cormen dkk. (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Ingat selalu mereset warna ke PUTIH di antara dua penelusuran terpisah; ini kesalahan integrasi paling sering pada alur multi-fase.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa konsistensi hasil komponen BFS dan DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai kedua algoritma untuk saling mengaudit ketepatan partisi komponen pada graf manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan simpul komponen K_i harus identik antara BFS dan DFS.</li>
    <li>Jumlah total komponen k wajib sama.</li>
    <li>Perbedaan sekecil apa pun menandakan ada sisi terlewat atau salah penandaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat invarian keterhubungan menjamin partisi komponen hasil BFS selalu berimpit sempurna dengan partisi komponen hasil DFS (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan daftar anggota komponen dari BFS dan DFS setelah mengurutkan tiap daftar.</p>
  <ul>
    <li>Urutkan anggota K_i hasil BFS.</li>
    <li>Urutkan anggota K_i hasil DFS lalu bandingkan satu per satu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada Bab 17A: BFS memberi komponen {{A,B,C}, {D,E,F}} dan DFS juga memberi {{A,B,C}, {D,E,F}}. Walau urutan kunjungan internal berbeda (A,B,C vs A,C,B), himpunannya identik.</p>
  <ul>
    <li>Latihan: audit bila BFS memberi {{A,B},{C,D,E}} sementara DFS memberi {{A,B,C},{D,E}} (pasti ada salah satu penelusuran yang salah membaca sisi BC atau CD).</li>
    <li>Latihan: sebutkan hal yang tidak wajib sama di antara keduanya (nilai jarak/tinggi pohon).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur audit silang manual.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pada alur kerja gabungan untuk digraf di Subbab 17C. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>C. Alur gabungan digraf: uji DAG (DFS) lalu jarak lapisan (BFS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan asiklik dengan DFS diikuti perhitungan jarak tahapan minimum dengan BFS pada proyek DAG.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1 (DFS): pastikan tidak ada ketergantungan melingkar (back edge = 0).</li>
    <li>Langkah 2 (DFS): catat urutan topologis f[u] menurun.</li>
    <li>Langkah 3 (BFS): hitung kedalaman tahapan minimum dari simpul awal proyek s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan validasi DAG dari DFS dengan lapis jarak BFS memungkinkan kita mengetahui sekaligus kelayakan jadwal dan panjang tahapan kritis tak berbobot (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan alur di Langkah 1 bila ditemukan siklus berarah; perbaiki dulu dependensinya.</p>
  <ul>
    <li>Pastikan DAG sebelum menghitung lapisan BFS.</li>
    <li>Bandingkan posisi di urutan topologis dengan lapisan BFS d[v].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh proyek {A→B, A→C, B→D, C→D}: Langkah 1 bebas siklus (DAG). Langkah 2 urutan topologis A, C, B, D. Langkah 3 BFS dari A memberi lapisan d = {A:0, B:1, C:1, D:2} (minimal 2 gelombang pengerjaan paralel).</p>
  <ul>
    <li>Latihan: tambahkan sisi D→A; langkah mana yang langsung berhenti? (Langkah 1, siklus berarah).</li>
    <li>Latihan: hitung banyak gelombang minimum bila ada sisi A→E→F→D (tetap 2 gelombang ke D karena BFS mengambil jalur terpendek lewat B/C; untuk lintasan terpanjang proyek dipakai CPM/bobot).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Jarak terpanjang jalur kritis proyek berbobot tidak dicakup di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas gabungan BFS+DFS pada digraf. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan jalur hasil BFS dan DFS pada satu pasangan (s, t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi selisih panjang jalur antara keluaran BFS dan keluaran DFS untuk sepasang simpul yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung selisih panjang: ΔL = |P_DFS| - |P_BFS| ≥ 0.</li>
    <li>Selisih nol terjadi pada graf pohon atau saat DFS kebetulan menempuh jalur terpendek.</li>
    <li>Selisih besar sering muncul pada graf padat berorde tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap graf tak berarah dan setiap pasangan terhubung (s, t), panjang jalur pohon BFS selalu kurang dari atau sama dengan jalur pohon DFS (Sedgewick &amp; Wayne, 2011).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rekonstruksi kedua jalur memakai masing-masing array π, lalu hitung jumlah sisinya.</p>
  <ul>
    <li>Catat |P_BFS| = d[t].</li>
    <li>Catat |P_DFS| = jumlah sisi dari s ke t di pohon DFS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada graf 6 simpul Bab 2D/3D (s=A, t=F): |P_BFS| = 3 (A-B-D-F) sedangkan |P_DFS| = 4 (A-B-C-E-F). Selisih ΔL = 1 sisi.</p>
  <ul>
    <li>Latihan: hitung ΔL pada graf lengkap K_6 mulai dari A ke F dengan urutan alfabet (|P_BFS| = 1, |P_DFS| = 5 → ΔL = 4).</li>
    <li>Latihan: sebutkan kapan ΔL selalu 0 untuk semua pasangan (graf pohon).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan kuantitatif sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian perbandingan dan siap masuk kajian kasus utama Bab 18. Sumber: Sedgewick &amp; Wayne (2011).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan kesiapan menuju kajian kasus dan buku berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan penguasaan seluruh konsep Buku 28 sekaligus menghubungkannya ke buku lanjutan di rumpun 05.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep inti tuntas: BFS, DFS, pohon penelusuran, jarak tak berbobot, deteksi siklus, graf terputus, digraf/DAG, dan kompleksitas.</li>
    <li>Penerapan akhir dirangkum pada kajian kasus penyebaran informasi (Bab 18).</li>
    <li>Optimasi jalur berbobot dilanjutkan ke Buku 27 (Dijkstra).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan penuh penelusuran dasar menjadi prasyarat esensial bagi seluruh algoritma graf tingkat lanjut dalam kurikulum Matematika Diskrit (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau daftar 4 indikator kesiapan sebelum masuk Bab 18.</p>
  <ul>
    <li>Mampu membuat tabel BFS lengkap bebas duplikasi.</li>
    <li>Mampu membuat tabel DFS dengan d/f sesuai Teorema Kurung.</li>
    <li>Mampu mendeteksi siklus tak berarah maupun berarah.</li>
    <li>Mampu menghitung biaya O(|V|+|E|) vs O(|V|^2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua 4 indikator akan diuji langsung sekaligus dalam kajian kasus penyebaran informasi 8 simpul pada Bab 18.</p>
  <ul>
    <li>Latihan: pilih satu konsep paling menantang dan ulang satu contoh dari Bab 13 atau 14.</li>
    <li>Latihan: catat perbedaan batas Buku 25, Buku 27, dan Buku 28.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman transisi sebelum bab studi kasus akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 17 langsung ke kajian kasus Bab 18. Sumber: Cormen dkk. (2001).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Penyebaran Informasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alat Buku 28 pada satu studi kasus terpadu: memodelkan penyebaran informasi di jaringan komunikasi 8 orang (2 klaster terpisah), menghitung gelombang sebaran per jam via BFS, mendeteksi jalur putaran via DFS, mengevaluasi biaya, dan merumuskan rekomendasi penambahan tautan. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://users.dcc.uchile.cl/~voyanede/cc4102/introduction.to.Algorithms.pdf">Cormen dkk. (2001)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi jaringan komunikasi dan pemodelan graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan data pertemanan 8 orang ke dalam graf tak berarah G = (V, E) beserta asumsi laju penyebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V = {A, B, C, D, E, F, G, H} (8 anggota).</li>
    <li>E = {AB, AC, BC, BD, CE, DE, FG, GH} (8 saluran langsung).</li>
    <li>Asumsi: pesan diteruskan ke seluruh kontak langsung dalam tepat 1 jam (bobot seragam = 1 jam).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan asumsi waktu penerusan seragam 1 jam per saluran, lapisan jarak BFS d[v] persis sama dengan jam pertama anggota v menerima informasi (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis daftar ketetanggaan alfabetis seluruh 8 anggota sebelum memulai penelusuran.</p>
  <ul>
    <li>Cek derajat tiap simpul dan verifikasi Lemma Jabat Tangan: Σ deg = 16 = 2×8.</li>
    <li>Tetapkan pengirim pertama s = A pada jam t = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar tetangga: A:[B,C], B:[A,C,D], C:[A,B,E], D:[B,E], E:[C,D], F:[G], G:[F,H], H:[G]. Terlihat 2 kelompok terpisah sejak pemeriksaan awal!</p>
  <ul>
    <li>Latihan: sebutkan anggota dengan kontak terbanyak (B dan C, masing-masing 3).</li>
    <li>Latihan: hitung rata-rata derajat graf (16/8 = 2).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model deterministik ideal tanpa penolakan pesan atau jeda acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk simulasi gelombang BFS Subbab 18B. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>B. Simulasi gelombang sebaran informasi dengan BFS dari A</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak jam penerimaan pesan tiap anggota memakai tabel antrean BFS 5 kolom hingga antrean kosong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>t = 0 jam: {A}.</li>
    <li>t = 1 jam: {B, C}.</li>
    <li>t = 2 jam: {D, E}.</li>
    <li>Simpul {F, G, H} tetap PUTIH (tidak terjangkau dari A).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi BFS membuktikan 5 dari 8 anggota menerima pesan dalam maksimum 2 jam, sedangkan 3 anggota sisanya tidak pernah menerima info tanpa jembatan eksternal (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan tabel antrean mulai Q = [A] hingga kosong; catat setiap sisi silang.</p>
  <ul>
    <li>Dequeue A → B(1,A), C(1,A).</li>
    <li>Dequeue B → D(2,B); C dilewati (cross).</li>
    <li>Dequeue C → E(2,C). Dequeue D → E dilewati (cross). Dequeue E → selesai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil waktu tiba (d): A=0 jam, B=1 jam, C=1 jam, D=2 jam, E=2 jam, F=∞, G=∞, H=∞. Jalur tercepat ke E: A → C → E (2 jam).</p>
  <ul>
    <li>Latihan: sebutkan dua sisi silang dalam komponen pertama ({BC, DE}).</li>
    <li>Latihan: jika informasi dimulai dari D, berapa jam maksimum agar {A,B,C,D,E} tahu? (2 jam).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Simulasi berfokus pada satu sumber awal A.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan oleh analisis siklus dan komponen via DFS pada Subbab 18C. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>C. Audit komponen dan siklus redundansi dengan DFS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan DFS menyeluruh (loop luar) untuk memastikan jumlah klaster dan menemukan siklus penguat jalur cadangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen 1 (akar A): {A, B, C, D, E} — mengandung siklus.</li>
    <li>Komponen 2 (akar F): {F, G, H} — berupa lintasan tanpa siklus (pohon).</li>
    <li>Siklus menjamin pesan tetap sampai walau satu saluran putus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan DFS loop luar memetakan struktur redundansi sekaligus mengonfirmasi hasil partisi komponen BFS (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan DFS alfabetis dari A, lalu lanjutkan loop luar dari F.</p>
  <ul>
    <li>DFS(A): A(1)→B(2)→C(3)→E(4)→D(5), tutup D(6), E(7), C(8), B(9), A(10). Back edge: {CA, DB}.</li>
    <li>DFS(F): F(11)→G(12)→H(13), tutup H(14), G(15), F(16). Tanpa siklus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan DFS: max f = 16 = 2×8 (sah). K1 memiliki 2 sisi balik ({CA, DB}), sehingga aman dari putusnya 1 tautan. K2 tidak memiliki siklus sama sekali (putus 1 tautan membelah K2).</p>
  <ul>
    <li>Latihan: sebutkan siklus yang ditutup back edge CA (A-B-C-A, panjang 3).</li>
    <li>Latihan: sebutkan satu tautan paling rentan di K2 (FG dan GH, keduanya jembatan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit berbatas pada analisis topologi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rekomendasi intervensi pada Subbab 18D. Sumber: Cormen dkk. (2001).</p>

  </details>

  <details>
  <summary><h3>D. Rekomendasi penambahan satu tautan untuk cakupan penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih lokasi satu tautan baru paling efektif agar pesan dari A menjangkau seluruh 8 orang dengan waktu maksimum terpendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambah 1 tautan antar K1 dan K2 menyatukan graf menjadi k = 1.</li>
    <li>Opsi 1: hubungkan D–F (simpul terjauh ke ujung K2) → waktu ke H = 2+1+2 = 5 jam.</li>
    <li>Opsi 2: hubungkan C–G (simpul tengah ke pusat K2) → waktu ke F dan H = 1+1+1 = 3 jam!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghubungkan simpul tengah komponen sumber (C) ke pusat komponen terpisah (G) meminimalkan jarak maksimum global (eksentrisitas A turun dari ∞ menjadi 3 jam) (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai max d[v] dari A pada beberapa kandidat tautan penghubung.</p>
  <ul>
    <li>Uji opsi tautan E–F: d[H] = 2 + 1 + 2 = 5 jam.</li>
    <li>Uji opsi tautan B–G: d[F] = d[H] = 1 + 1 + 1 = 3 jam.</li>
    <li>Uji opsi tautan C–G: d[F] = d[H] = 1 + 1 + 1 = 3 jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi terbaik: tambahkan tautan B–G atau C–G. Seluruh 8 anggota menerima pesan dari A dalam maksimal 3 jam (hemat 2 jam penuh dibanding tautan ujung D–F atau E–F!).</p>
  <ul>
    <li>Latihan: jika tautan yang ditambahkan adalah A–G, berapa waktu maksimum baru dari A ke seluruh 8 anggota? (2 jam: B,C,G di jam 1; D,E,F,H di jam 2!).</li>
    <li>Latihan: jelaskan mengapa A–G lebih optimal bila sumber selalu A.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis berbasis sumber tetap A; untuk sumber acak dipertimbangkan pusat graf.</p>

  <h4>Keterkaitan</h4>
  <p>Mendemonstrasikan nilai praktis analisis BFS/DFS dalam perancangan jaringan. Sumber: Rosen (2019).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi keterbatasan model, biaya skala, dan penutup Buku 28</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi biaya komputasi bila jaringan membesar serta menutup batas cakupan Buku 28 dengan rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya kasus 8 simpul: |V| + 2|E| = 8 + 16 = 24 operasi dasar (adjacency list).</li>
    <li>Bila jaringan tumbuh 1.000× (n = 8.000, jarang): waktu tetap linear ~24.000 operasi.</li>
    <li>Batas akhir: jika saluran punya waktu tunda berbeda (mis. 5 menit vs 40 menit), beralih ke Dijkstra (Buku 27).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan pemodelan graf, simulasi BFS, audit siklus DFS, dan analisis biaya linear O(|V| + |E|) memberikan kerangka analisis jaringan yang lengkap dan terukur (Cormen dkk., 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpulkan seluruh capaian kajian kasus dalam satu paragraf akhir yang menyebut batas asumsi.</p>
  <ul>
    <li>Catat bahwa model mengasumsikan laju seragam 1 jam.</li>
    <li>Petakan langkah lanjutan ke Buku 27 (jalur terpendek berbobot).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penutup kasus: dengan tautan baru C–G, 8/8 simpul terjangkau (100%), max waktu sebar dari A turun dari ∞ menjadi 3 jam, dan 24 operasi dasar cukup untuk memverifikasi seluruh jaringan.</p>
  <ul>
    <li>Latihan: hitung banyak operasi dasar jika jaringan diperluas menjadi 80 simpul dan 80 saluran (240 operasi).</li>
    <li>Latihan: sebutkan perbedaan paling pokok antara hasil Buku 28 (BFS) dan Buku 27 (Dijkstra).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 28 secara utuh tanpa mencuri algoritma Dijkstra Buku 27.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup resmi Buku 28 (Penelusuran Graf: BFS dan DFS). Sumber: Cormen dkk. (2001).</p>

  </details>

</details>
