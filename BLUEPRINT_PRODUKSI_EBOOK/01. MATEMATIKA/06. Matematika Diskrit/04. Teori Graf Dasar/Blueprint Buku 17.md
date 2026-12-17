<h1>Graf: Definisi dan Terminologi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika · Cabang 06. Matematika Diskrit · Rumpun 04. Teori Graf Dasar · Buku 17 dari seri terstruktur Matematika Diskrit.</p>
<p><strong>Level &amp; Prasyarat:</strong> Dasar hingga Menengah Awal (mahasiswa tahun pertama Matematika/Ilmu Komputer/Teknik serta pembelajar mandiri). Prasyarat: teori himpunan dasar (anggota, himpunan bagian, pasangan terurut dan tak terurut), relasi biner, serta penjumlahan dan paritas bilangan bulat.</p>
<p><strong>Batas Cakupan Buku:</strong> Buku ini membahas definisi formal dan terminologi inti teori graf: simpul, sisi, orde, ukuran, ketetanggaan, insidensi, derajat, Lemma Jabat Tangan, graf sederhana, multigraf, pseudograf, graf berarah, graf berbobot, graf lengkap K_n, graf bipartit K_{r,s}, subgraf, komplemen graf, jalan/jejak/lintasan/siklus dasar, graf k-teratur, serta uji kewajaran barisan derajat. Representasi graf (matriks ketetanggaan, daftar ketetanggaan, matriks insidensi) menjadi milik <strong>Buku 18</strong> (<em>Representasi Graf: Matriks dan Daftar Ketetanggaan</em>), sifat serta teorema lanjut (isomorfisme mendalam, konektivitas lanjut, planaritas, pewarnaan, Euler/Hamilton) menjadi milik <strong>Buku 19–23</strong>, dan teori matriks/nilai eigen sebagai struktur menjadi milik cabang <strong>Aljabar</strong>.</p>

<details>
<summary><h2>Daftar Bab Buku 17</h2></summary>
<p><strong>Catatan:</strong> Peta ringkas 18 bab (94 subbab) yang membangun penguasaan definisi dan terminologi graf dari konsep himpunan dasar hingga kajian kasus jejaring pertemanan kelas.</p>
<ul>
  <li><strong>Bab 1:</strong> Gagasan dan Definisi Formal Graf (6 subbab)</li>
  <li><strong>Bab 2:</strong> Terminologi Dasar Ketetanggaan, Insidensi, dan Derajat (5 subbab)</li>
  <li><strong>Bab 3:</strong> Derajat dan Lemma Jabat Tangan (5 subbab)</li>
  <li><strong>Bab 4:</strong> Graf Sederhana, Multigraf, dan Pseudograf (6 subbab)</li>
  <li><strong>Bab 5:</strong> Graf Berarah (Digraf) (5 subbab)</li>
  <li><strong>Bab 6:</strong> Graf Berbobot dan Pelabelan Jaringan (5 subbab)</li>
  <li><strong>Bab 7:</strong> Graf Lengkap (Complete Graph) (6 subbab)</li>
  <li><strong>Bab 8:</strong> Graf Bipartit (Dua Sisi Awal) (5 subbab)</li>
  <li><strong>Bab 9:</strong> Subgraf dan Komplemen Graf (5 subbab)</li>
  <li><strong>Bab 10:</strong> Jalan, Lintasan, dan Siklus Dasar (6 subbab)</li>
  <li><strong>Bab 11:</strong> Graf Teratur (Regular Graph) (5 subbab)</li>
  <li><strong>Bab 12:</strong> Kesalahan Umum Terminologi dan Klinik Perbaikan (5 subbab)</li>
  <li><strong>Bab 13:</strong> Latihan Membaca Graf dari Diagram dan Notasi (5 subbab)</li>
  <li><strong>Bab 14:</strong> Latihan Menggambar Graf dari Data dan Derajat (5 subbab)</li>
  <li><strong>Bab 15:</strong> Soal Cerita Jaringan Jalan dan Infrastruktur (5 subbab)</li>
  <li><strong>Bab 16:</strong> Memeriksa Kewajaran Barisan Derajat (5 subbab)</li>
  <li><strong>Bab 17:</strong> Gabungan Terminologi dalam Satu Masalah Utuh (5 subbab)</li>
  <li><strong>Bab 18:</strong> Kajian Kasus Terpadu: Jejaring Pertemanan Kelas (5 subbab)</li>
</ul>
</details>

<details>
<summary><h2>Bab 1: Gagasan dan Definisi Formal Graf</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun transisi dari intuisi jaringan sehari-hari menuju definisi himpunan G = (V, E) yang presisi, termasuk pembedaan objek abstrak dan diagram gambarnya.</p>
  <details>
  <summary><h3>A. Simpul, Sisi, dan Pasangan Terurut/Tak Terurut</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan komponen atomik graf tak berarah melalui himpunan simpul V dan himpunan sisi E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan graf tak berarah G = (V, E), menyebutkan orde |V| dan ukuran |E|, serta mendaftar anggota V dan E dari suatu model jaringan.</p>
  <h4>Poin bahasan</h4><p>Konsep simpul (vertex/node) sebagai entitas diskret dan sisi (edge) sebagai pasangan tak terurut {u, v}. Pengertian orde n = |V| dan ukuran m = |E| beserta batas ukuran graf sederhana. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana G = (V, E) terdiri atas himpunan tak kosong V (simpul) dan himpunan E beranggotakan pasangan tak terurut dua simpul berbeda dari V. Orde graf adalah |V| dan ukuran graf adalah |E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca graf: (1) identifikasi seluruh titik objek ke dalam himpunan V; (2) catat setiap hubungan dua arah sebagai {u, v} di E tanpa duplikasi; (3) hitung |V| dan |E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan V = {A, B, C, D} dan E = {{A, B}, {B, C}, {C, D}, {A, D}, {A, C}}. Orde |V| = 4 dan ukuran |E| = 5. Latihan: tambahkan sisi {B, D}, lalu hitung orde dan ukuran baru (|V| = 4, |E| = 6).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas definisi dasar simpul dan sisi; tidak membahas representasi matriks ketetanggaan atau daftar ketetanggaan (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh bab pada Buku 17, khususnya pemodelan peta kota pada Subbab 1B dan terminologi ketetanggaan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis sisi tak terurut sebagai pasangan terurut (u, v) sehingga menghitung {A, B} dan {B, A} sebagai dua sisi berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Peta Kota dan Pemodelan Abstrak</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persimpangan dan ruas jalan nyata menjadi diagram graf dengan mengabaikan skala geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan peta kota sederhana menjadi graf dengan membedakan informasi topologis dari informasi jarak atau bentuk jalan.</p>
  <h4>Poin bahasan</h4><p>Proses abstraksi peta menjadi simpul (persimpangan atau kota) dan sisi (ruas jalan penghubung). Invariansi hubungan terhadap perubahan tata letak titik di bidang. Sumber: Trudeau, 1994; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram graf adalah gambar dua dimensi dari G = (V, E) dengan titik mewakili simpul dan kurva mewakili sisi; panjang garis, kelengkungan, maupun sudut tidak mengubah definisi graf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) beri label tiap persimpangan sebagai simpul; (2) tarik kurva antara dua simpul bila ada ruas jalan langsung tanpa persimpangan lain di antaranya; (3) pastikan tidak ada titik potong kurva yang dianggap simpul baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat kota P, Q, R, S dihubungkan jalan P-Q, Q-R, R-S, S-P, dan jalan layang P-R serta Q-S yang bersilangan di udara. Diagram memiliki 1 titik silang visual, tetapi graf tetap memiliki |V| = 4 dan |E| = 6, bukan 5 simpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembobotan jarak kilometer (dibahas pada Bab 6) maupun kriteria planaritas formal dan rumus Euler (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan definisi abstrak Subbab 1A dengan aplikasi nyata sebelum masuk ke model hubungan umum pada Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perpotongan dua garis sisi di tengah gambar sebagai simpul baru meskipun tidak diberi label entitas.</p>
  </details>
  <details>
  <summary><h3>C. Model Hubungan Biner dan Jejaring</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep graf dengan relasi matematika pada himpunan hingga untuk beragam konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan relasi biner simetris (pertemanan, kolaborasi, tautan kabel) ke dalam graf tak berarah dan menentukan apakah suatu relasi cocok dimodelkan tanpa arah.</p>
  <h4>Poin bahasan</h4><p>Kaitan graf dengan relasi simetris dan irrefleksif pada himpunan V. Identifikasi kapan model membutuhkan arah (pengikut media sosial) dan kapan cukup tak berarah (pertemanan timbal balik). Sumber: Rosen, 2019; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi biner R pada V bersifat simetris jika (u, v) di R berakibat (v, u) di R, dan irrefleksif jika (u, u) tidak pernah di R; relasi semacam ini berkorespondensi langsung dengan graf sederhana tak berarah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kecocokan model: (1) tanyakan apakah objek dapat berelasi dengan dirinya sendiri; (2) tanyakan apakah relasi A ke B selalu berarti B ke A; (3) jika ya untuk (2) dan tidak untuk (1), gunakan graf sederhana tak berarah.</p>
  <h4>Contoh &amp; latihan</h4><p>Relasi 'satu kelompok praktikum' di antara 5 mahasiswa {m1, m2, m3, m4, m5} dengan kelompok {m1, m2, m3} dan {m4, m5} menghasilkan 3 sisi pada kelompok pertama dan 1 sisi pada kelompok kedua, total |V| = 5 dan |E| = 4.</p>
  <h4>Batas Cakupan</h4><p>Graf berarah untuk relasi tak simetris hanya diisyaratkan sebagai motivasi; definisi formalnya dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Meneruskan intuisi peta pada Subbab 1B ke konteks non-spasial seperti jejaring sosial dan sistem komputer.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan relasi 'mengikuti akun' di media sosial sebagai graf tak berarah sehingga kehilangan informasi siapa pengikut dan siapa yang diikuti.</p>
  </details>
  <details>
  <summary><h3>D. Kegunaan Teori Graf dan Ragam Diagram</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa satu graf yang sama dapat digambar dengan banyak wujud visual yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kesamaan daftar simpul dan sisi dari dua diagram graf berbeda serta menjelaskan empat ranah aplikasi utama graf.</p>
  <h4>Poin bahasan</h4><p>Empat ranah aplikasi: transportasi, komunikasi, penjadwalan konflik, dan biologi/kimia molekuler. Prinsip bahwa satu graf memiliki banyak penggambaran yang setara secara himpunan. Sumber: Bondy &amp; Murty, 1976; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua diagram mewakili graf berlabel yang sama jika dan hanya jika keduanya memiliki himpunan simpul V yang sama dan himpunan sisi E yang sama persis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi kesamaan dua diagram berlabel: (1) daftarkan seluruh nama simpul pada Diagram 1 dan Diagram 2; (2) buat daftar pasangan sisi {u, v} masing-masing; (3) bandingkan kedua himpunan sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram 1 menggambar bujur sangkar 1-2-3-4-1 dengan diagonal 1-3; Diagram 2 menggambar segitiga 1-2-3 dengan titik 4 terhubung ke 1 dan 3. Keduanya sama-sama memiliki E = {{1,2},{2,3},{3,4},{4,1},{1,3}} sehingga merepresentasikan graf yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian isomorfisme graf tak berlabel maupun invariannya secara mendalam (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi latihan pembacaan graf beragam tata letak pada Subbab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menilai dua graf berbeda hanya karena satu digambar simetris sebagai persegi dan satu lagi digambar menyilang.</p>
  </details>
  <details>
  <summary><h3>E. Graf Kosong, Graf Trivial, dan Graf Nol</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kasus batas graf dengan jumlah sisi nol atau simpul tunggal agar definisi tetap ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan graf trivial (1 simpul, 0 sisi), graf edgeless/kosong-sisi (n simpul, 0 sisi), dan konvensi graf nol.</p>
  <h4>Poin bahasan</h4><p>Definisi graf trivial K1, graf kosong-sisi Nn (n simpul tanpa sisi), serta perbedaan konvensi antar penulis mengenai apakah V boleh kosong. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf trivial memiliki |V| = 1 dan |E| = 0. Graf kosong-sisi (edgeless graph) orde n memiliki |V| = n dan |E| = 0. Bondy dan Murty (1976) mensyaratkan V tak kosong, sehingga graf trivial adalah kasus terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi kasus batas: (1) hitung |V| dan |E|; (2) jika |V| = 1 dan |E| = 0, labeli graf trivial; (3) jika |V| lebih dari 1 dan |E| = 0, labeli graf kosong-sisi berorde n.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat komputer baru diletakkan di laboratorium sebelum satu pun kabel LAN dipasang. Model jaringan awalnya adalah graf kosong-sisi N4 dengan |V| = 4 dan |E| = 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kasus batas definisi; tidak membahas operasi disjoint union kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman ruang lingkup V dan E dari Subbab 1A sebelum berlatih membaca daftar simpul-sisi pada Subbab 1F.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan istilah 'graf kosong' antara buku teks tanpa menyebutkan apakah yang kosong adalah himpunan sisi E atau juga himpunan simpul V.</p>
  </details>
  <details>
  <summary><h3>F. Latihan Membaca Data Graf dari Tabel dan Narasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian mengekstrak pasangan {V, E} dari uraian kalimat maupun tabel hubungan mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi deskripsi verbal atau daftar pasangan menjadi notasi formal G = (V, E) sekaligus memverifikasi tidak ada sisi ganda tak sengaja.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi entitas unik menjadi V, penghapusan pasangan duplikat terbalik ({u, v} sama dengan {v, u}), dan pencatatan simpul terisolasi yang tidak muncul pada daftar sisi. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul terisolasi adalah anggota V yang tidak menjadi titik ujung sisi mana pun di E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi: (1) tulis himpunan V dari daftar entitas utama (bukan hanya dari daftar koneksi); (2) normalisasi tiap koneksi menjadi pasangan urut abjad {min, max}; (3) buang duplikat untuk memperoleh E.</p>
  <h4>Contoh &amp; latihan</h4><p>Terdapat 5 stasiun {A, B, C, D, E} dengan jalur tercatat: A ke B, B ke A, B ke C, C ke D. Setelah normalisasi, E = {{A, B}, {B, C}, {C, D}} sehingga |V| = 5, |E| = 3, dan stasiun E adalah simpul terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun matriks insidensi atau adjacency list (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dengan keterampilan teknis membaca graf yang langsung dipakai untuk terminologi ketetanggaan di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membentuk V hanya dari daftar sisi sehingga melupakan simpul terisolasi yang tidak memiliki koneksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Terminologi Dasar Ketetanggaan, Insidensi, dan Derajat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan kosakata inti graf tak berarah: bertetangga (adjacent), bersisian (incident), lingkungan (neighborhood), dan derajat simpul (degree).</p>
  <details>
  <summary><h3>A. Simpul Bertetangga dan Lingkungan Simpul</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hubungan antar-simpul yang terhubung langsung melalui satu sisi serta mendefinisikan himpunan tetangga N(v).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah dua simpul bertetangga dan menyusun himpunan tetangga terbuka N(v) serta tetangga tertutup N[v].</p>
  <h4>Poin bahasan</h4><p>Istilah adjacent vertices (simpul bertetangga), open neighborhood N(v), dan closed neighborhood N[v] = N(v) gabung {v}. Pembedaan antara 'bertetangga' (1 langkah) dan 'terjangkau' (lebih dari 1 langkah). Sumber: Diestel, 2017; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua simpul u dan v bertetangga (ditulis u ~ v atau uv di E) jika {u, v} adalah anggota E. Himpunan tetangga terbuka N(v) = {u di V : {u, v} di E}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mencari N(v): (1) pindai seluruh sisi di E yang memuat v; (2) kumpulkan semua simpul pasangan lainnya; (3) urutkan secara abjad atau indeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf V = {a, b, c, d, e} dan E = {{a, b}, {a, c}, {b, d}, {c, d}, {d, e}}, tetangga d adalah N(d) = {b, c, e}, sehingga N[d] = {b, c, d, e}. Simpul a dan d tidak bertetangga meski terhubung melalui b.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencarian tetangga dengan indeks struktur data array/linked list (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Dasar bagi pengertian derajat simpul pada Subbab 2C karena |N(v)| = deg(v) pada graf sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan dua simpul bertetangga padahal keduanya hanya terhubung lewat simpul perantara.</p>
  </details>
  <details>
  <summary><h3>B. Sisi Bersisian dan Titik Ujung</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hubungan antara sebuah simpul dan sisi yang menempel padanya, serta dua sisi yang berbagi simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan seluruh sisi yang bersisian dengan simpul v dan menentukan pasangan sisi yang saling bertetangga.</p>
  <h4>Poin bahasan</h4><p>Definisi incident (bersisian) antara simpul dan sisi, titik ujung (endpoints) suatu sisi, serta adjacent edges (dua sisi berbagi minimal satu simpul ujung). Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi e = {u, v} dikatakan bersisian (incident) dengan simpul u dan v; sebaliknya u dan v adalah titik ujung dari e. Dua sisi e1 dan e2 bertetangga jika keduanya memiliki titik ujung bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) untuk sisi e = {u, v}, catat u dan v sebagai titik ujung; (2) cari sisi lain di E yang memuat u atau v; (3) sisi-sisi itulah yang bertetangga dengan e.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan sisi e1 = {a, b}, e2 = {b, c}, e3 = {c, d}, sisi e1 dan e2 bersisian dengan b sehingga e1 bertetangga dengan e2; sementara e1 dan e3 tidak memiliki titik ujung bersama sehingga tidak bertetangga.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas insidensi secara konseptual; tidak menyusun matriks insidensi (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep simpul bertetangga pada Subbab 2A untuk mempersiapkan hitungan derajat pada Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menukar istilah 'bertetangga' dan 'bersisian', misalnya menyebut simpul u 'bersisian' dengan simpul v padahal seharusnya 'bertetangga'.</p>
  </details>
  <details>
  <summary><h3>C. Derajat Simpul pada Graf Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyaknya sisi yang bersisian dengan suatu simpul serta mengenal simpul terisolasi dan simpul anting (leaf/pendant).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung deg(v), menentukan derajat minimum δ(G) dan derajat maksimum Δ(G), serta mengenali simpul terisolasi dan simpul berderajat 1.</p>
  <h4>Poin bahasan</h4><p>Notasi deg(v) atau d(v), kesamaan deg(v) = |N(v)| pada graf sederhana, batas 0 hingga n - 1, serta istilah simpul terisolasi (deg = 0) dan simpul anting/daun (deg = 1). Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana G, derajat simpul v adalah deg(v) = |{e di E : v di e}| = |N(v)|. Derajat minimum δ(G) = min deg(v) dan derajat maksimum Δ(G) = max deg(v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menghitung tabel derajat: (1) buat baris untuk setiap v di V; (2) hitung kemunculan v pada daftar sisi E; (3) periksa nilai terkecil untuk δ(G) dan terbesar untuk Δ(G).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf V = {1, 2, 3, 4, 5} dan E = {{1, 2}, {2, 3}, {2, 4}, {3, 4}}, diperoleh deg(1) = 1 (anting), deg(2) = 3, deg(3) = 2, deg(4) = 2, deg(5) = 0 (terisolasi). Maka δ(G) = 0 dan Δ(G) = 3.</p>
  <h4>Batas Cakupan</h4><p>Konvensi gelang (loop) yang menyumbang 2 pada derajat dibahas khusus pada Bab 4 dan Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi data utama bagi Lemma Jabat Tangan di Bab 3 dan uji kewajaran barisan derajat di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas maksimum derajat pada graf sederhana adalah n, bukan n - 1.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Barisan Derajat dan Statistik Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun derajat seluruh simpul ke dalam satu daftar terurut dan menafsirkan profil keterhubungan graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis barisan derajat (degree sequence) graf dalam urutan tak naik dan menghitung rata-rata derajat graf.</p>
  <h4>Poin bahasan</h4><p>Pengertian barisan derajat d(G) = (d1, d2, ..., dn) dengan d1 tidak kurang dari d2 dan seterusnya, serta rata-rata derajat d_rata = (jumlah derajat) / |V|. Sumber: Diestel, 2017; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan derajat graf berorde n adalah daftar terurut tak naik berisi deg(v) untuk semua v di V. Derajat rata-rata graf adalah (1/n) dikalikan jumlah seluruh deg(v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) hitung deg(v) setiap simpul; (2) urutkan dari nilai terbesar ke terkecil (pertahankan angka kembar); (3) hitung rata-rata dengan membagi jumlah derajat oleh |V|.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari graf pada Subbab 2C dengan derajat 1, 3, 2, 2, 0, barisan derajat tak naiknya adalah (3, 2, 2, 1, 0). Jumlah derajat = 8 dan |V| = 5, sehingga derajat rata-rata adalah 8/5 = 1,6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Havel-Hakimi tingkat lanjut secara penuh; uji kewajaran paritas dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis jumlah derajat pada Bab 3 dan klasifikasi graf teratur pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghapus nilai derajat yang berulang dari barisan derajat sehingga panjang barisan menjadi kurang dari |V|.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Integrasi Terminologi Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan penggunaan seluruh istilah Bab 2 pada satu graf contoh lengkap tanpa salah istilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjawab pertanyaan campuran tentang ketetanggaan, insidensi, N(v), deg(v), δ(G), Δ(G), dan barisan derajat secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Sintesis istilah: simpul bertetangga, sisi bertetangga, sisi bersisian, simpul terisolasi, simpul anting, derajat minimum/maksimum. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh ukuran lokal (N(v), deg(v)) dan global (|V|, |E|, δ(G), Δ(G)) harus konsisten satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit mandiri: (1) hitung |V| dan |E|; (2) susun N(v) dan deg(v); (3) pastikan panjang barisan derajat sama dengan |V|; (4) pastikan jumlah semua deg(v) bernilai genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf V = {p, q, r, s, t, u} dan E = {{p, q}, {p, r}, {q, r}, {r, s}, {s, t}}: N(r) = {p, q, s}, deg(r) = 3, t adalah simpul anting (deg = 1), u adalah simpul terisolasi (deg = 0), barisan derajat (3, 2, 2, 2, 1, 0), δ = 0, Δ = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyentuh graf berarah atau berbobot (Bab 5 dan Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan pola pikir verifikasi yang menjadi inti Lemma Jabat Tangan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis δ(G) = 1 karena lupa memasukkan simpul terisolasi u yang memiliki deg(u) = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Derajat dan Lemma Jabat Tangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dan menerapkan Lemma Jabat Tangan (Handshaking Lemma) beserta akibat paritas banyaknya simpul berderajat ganjil.</p>
  <details>
  <summary><h3>A. Pernyataan dan Bukti Lemma Jabat Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan fundamental bahwa jumlah seluruh derajat simpul selalu sama dengan dua kali banyaknya sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan Lemma Jabat Tangan dan menjelaskan bukti pencacahan ganda (double counting) di baliknya.</p>
  <h4>Poin bahasan</h4><p>Alasan setiap sisi {u, v} menyumbang 1 ke deg(u) dan 1 ke deg(v) sehingga total kontribusinya tepat 2. Notasi penjumlahan sigma deg(v) = 2|E|. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf tak berarah G = (V, E), berlaku jumlah deg(v) untuk semua v di V sama dengan 2|E|. Berlaku juga untuk multigraf dan pseudograf dengan gelang dihitung 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian pencacahan ganda: (1) pandang daftar semua pasangan (v, e) dengan v bersisian e; (2) hitung dari sisi simpul menghasilkan jumlah deg(v); (3) hitung dari sisi e menghasilkan 2|E|; (4) samakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf memiliki 9 sisi. Tanpa mengetahui bentuk diagramnya, jumlah derajat seluruh simpul pasti 2 × 9 = 18. Jika terdapat 6 simpul berderajat sama k, maka 6k = 18 sehingga k = 3.</p>
  <h4>Batas Cakupan</h4><p>Versi berarah (jumlah derajat masuk sama dengan jumlah derajat keluar sama dengan |E|) dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hitungan lokal derajat Bab 2 dengan ukuran global |E| untuk semua bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira lemma ini hanya berlaku pada graf sederhana tanpa gelang padahal juga berlaku pada pseudograf asal gelang dihitung 2.</p>
  </details>
  <details>
  <summary><h3>B. Akibat: Banyaknya Simpul Berderajat Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa setiap graf tak berarah selalu memiliki jumlah simpul berderajat ganjil yang genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan akibat paritas dari Lemma Jabat Tangan dan memakainya untuk menolak skenario jaringan yang mustahil.</p>
  <h4>Poin bahasan</h4><p>Pemisahan himpunan simpul menjadi V_genap dan V_ganjil. Fakta bahwa jumlah bilangan genap selalu genap, sehingga jumlah derajat simpul ganjil juga harus genap. Sumber: Rosen, 2019; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam setiap graf tak berarah, kardinalitas himpunan {v di V : deg(v) ganjil} selalu merupakan bilangan genap (0, 2, 4, ...).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) pisahkan jumlah deg(v) menjadi jumlahan atas V_genap dan jumlahan atas V_ganjil; (2) karena total = 2|E| genap dan jumlahan V_genap genap, jumlahan V_ganjil harus genap; (3) jumlahan bilangan ganjil bernilai genap hanya jika banyaknya suku genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Mungkinkah sebuah pertemuan beranggotakan 7 orang di mana setiap orang berjabat tangan dengan tepat 3 orang lainnya? Total derajat seharusnya 7 × 3 = 21 (ganjil), yang melanggar Lemma Jabat Tangan sehingga mustahil.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas syarat perlu paritas; belum membahas syarat cukup grafis seperti teorema Erdős-Gallai.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan langsung uji kewajaran derajat pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa banyaknya simpul berderajat genap juga harus genap (padahal boleh ganjil, contohnya segitiga K3 atau lintasan P3 yang punya 1 simpul berderajat 2).</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Ukuran Graf dari Profil Derajat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan banyaknya sisi |E| atau simpul yang belum diketahui derajatnya menggunakan persamaan jumlah derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal aljabar sederhana untuk mencari |E|, banyaknya simpul berderajat tertentu, atau nilai derajat yang hilang.</p>
  <h4>Poin bahasan</h4><p>Persamaan linear dari 2|E| = jumlah(frekuensi × derajat). Pengecekan nilai |E| harus bilangan bulat non-negatif dan memenuhi batas atas graf sederhana n(n-1)/2. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat n_k simpul berderajat k, maka jumlah n_k = |V| dan jumlah (k × n_k) = 2|E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) tulis dua persamaan: total simpul dan total derajat; (2) substitusi nilai yang diketahui; (3) pecahkan untuk variabel yang dicari; (4) verifikasi bahwa |E| bulat non-negatif dan tidak melebihi C(|V|, 2) untuk graf sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf sederhana memiliki 12 sisi dan hanya memiliki simpul berderajat 3 atau 4. Jika terdapat 4 simpul berderajat 3, misalkan x adalah banyak simpul berderajat 4. Maka 4(3) + 4x = 2(12) = 24, sehingga 12 + 4x = 24 dan x = 3. Total simpul |V| = 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi program linear pada jaringan besar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar linear sederhana dengan pemeriksaan konsistensi graf pada Subbab 3D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan |E| dengan 2 saat menyusun persamaan total derajat.</p>
  </details>
  <details>
  <summary><h3>D. Contoh Graf Kecil dan Tabel Verifikasi Ganda</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pencocokan dua kolom (total derajat vs 2|E|) pada beberapa keluarga graf kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel verifikasi Lemma Jabat Tangan untuk graf lintasan, siklus, bintang, dan graf umum berorde 4 hingga 6.</p>
  <h4>Poin bahasan</h4><p>Verifikasi empiris pada graf P4, C5, S4 (bintang 5 simpul), dan graf campuran 6 simpul. Memeriksa pula banyaknya simpul berderajat ganjil pada tiap kasus. Sumber: West, 2001; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap tabel verifikasi, kolom 'jumlah derajat' harus persis sama dengan 2 kali kolom '|E|', dan kolom 'cacah simpul ganjil' harus bernilai genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) hitung |V| dan |E| dari daftar sisi; (2) hitung deg(v) tiap simpul; (3) jumlahkan semua deg(v) dan bandingkan dengan 2|E|; (4) hitung berapa simpul berderajat ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lintasan P4 (|V| = 4, |E| = 3): derajat (2, 2, 1, 1), jumlah 6 = 2×3, simpul ganjil = 2. Untuk siklus C5 (|V| = 5, |E| = 5): derajat (2, 2, 2, 2, 2), jumlah 10 = 2×5, simpul ganjil = 0. Untuk bintang S4 (|V| = 5, |E| = 4): derajat (4, 1, 1, 1, 1), jumlah 8 = 2×4, simpul ganjil = 4.</p>
  <h4>Batas Cakupan</h4><p>Keluarga graf lengkap Kn dan bipartit dibahas terpisah pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan praktis sebelum pembaca menghadapi soal cerita jaringan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pemeriksaan pada jumlah derajat tanpa memeriksa apakah tiap derajat tidak melebihi |V| - 1 pada graf sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Lemma: Syarat Perlu Bukan Syarat Cukup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jumlah derajat genap belum menjamin sebuah graf sederhana dapat digambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi contoh tandingan barisan bilangan berjumlah genap yang tetap tidak dapat diwujudkan sebagai graf sederhana.</p>
  <h4>Poin bahasan</h4><p>Perbedaan syarat perlu dan syarat cukup. Contoh klasik barisan dengan nilai derajat terlalu besar (melebihi n - 1) atau kombinasi derajat yang saling bertentangan seperti (3, 3, 2, 0). Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan bilangan bulat non-negatif disebut grafis (graphic) jika ada graf sederhana yang mewujudkannya. Jumlah genap hanyalah syarat perlu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji cepat penolakan: (1) cek paritas jumlah; (2) cek apakah ada nilai derajat melebihi n - 1; (3) cek konflik ekstrem seperti simpul berderajat n - 1 bersamaan dengan simpul berderajat 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (3, 3, 2, 0) memiliki panjang 4 dan jumlah 8 (genap), serta semua suku berada dalam rentang 0 hingga 3. Namun simpul berderajat 3 harus terhubung ke ketiga simpul lain sehingga tidak mungkin ada simpul berderajat 0. Maka barisan ini tidak grafis.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam algoritma realisasi dari derajat dibahas ringkas pada Bab 14 dan uji kewajaran pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Membangun sikap kritis agar pembaca tidak mengklaim graf ada hanya karena jumlah derajatnya genap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap barisan berjumlah genap otomatis dapat digambar menjadi graf sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Graf Sederhana, Multigraf, dan Pseudograf</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan tiga kelas utama graf tak berarah berdasarkan keberadaan gelang (loop) dan sisi ganda (parallel edges).</p>
  <details>
  <summary><h3>A. Gelang (Loop) dan Kontribusi Derajat</h3></summary>
  <p><strong>Catatan:</strong> Memahami sisi yang kedua titik ujungnya sama serta konvensi kontribusinya sebesar 2 pada derajat simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi gelang pada daftar sisi maupun diagram dan menghitung derajat simpul yang memiliki satu atau beberapa gelang.</p>
  <h4>Poin bahasan</h4><p>Definisi loop sebagai sisi e = {u, u}. Mengapa sebuah gelang menyumbang 2 pada deg(u) agar Lemma Jabat Tangan tetap sah. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelang (loop) adalah sisi yang kedua titik ujungnya berimpit pada satu simpul v. Setiap gelang pada v menambah deg(v) sebesar 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung derajat dengan gelang: (1) hitung banyaknya sisi non-gelang yang bersisian dengan v (masing-masing bernilai 1); (2) hitung banyaknya gelang pada v dan kalikan 2; (3) jumlahkan kedua hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah simpul v memiliki 2 sisi biasa ke simpul lain dan 1 gelang pada dirinya sendiri. Maka deg(v) = 2 + 2(1) = 4. Jika graf hanya memiliki 1 simpul dan 1 gelang, maka |V| = 1, |E| = 1, dan jumlah derajat 2 = 2×1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas self-loop pada otomata berhingga atau rantai Markov.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pembandingan pseudograf terhadap graf sederhana pada Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gelang hanya bernilai 1 pada derajat sehingga merusak identitas jumlah derajat sama dengan 2|E|.</p>
  </details>
  <details>
  <summary><h3>B. Sisi Ganda (Parallel Edges) dan Multigraf</h3></summary>
  <p><strong>Catatan:</strong> Mengenal keadaan ketika dua simpul dihubungkan lebih dari satu sisi berbeda dalam jaringan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan multigraf dari graf sederhana, memberi nama unik untuk tiap sisi sejajar, dan menghitung derajat simpul pada multigraf.</p>
  <h4>Poin bahasan</h4><p>Definisi sisi ganda (parallel/multiple edges) yang memiliki pasangan titik ujung sama. Kebutuhan struktur multiset atau fungsi insidensi saat sisi ganda hadir. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Multigraf adalah graf tak berarah yang membolehkan sisi ganda antara pasangan simpul yang sama, tetapi tidak membolehkan gelang (dalam konvensi Rosen, 2019). Setiap sisi ganda dihitung terpisah pada |E| dan derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah notasi multigraf: (1) jangan hanya menulis pasangan {u, v} jika ada lebih dari satu sisi; (2) beri label e1, e2, ..., ek dengan titik ujung masing-masing; (3) hitung semua sisi yang menyentuh v untuk memperoleh deg(v).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pulau A dan B dihubungkan 3 rute feri berbeda (e1, e2, e3), sedangkan B dan C dihubungkan 1 jembatan (e4). Maka |V| = 3, |E| = 4, dengan deg(A) = 3, deg(B) = 4, deg(C) = 1. Jumlah derajat = 8 = 2×4.</p>
  <h4>Batas Cakupan</h4><p>Masalah jembatan Königsberg yang dimodelkan sebagai multigraf hanya disinggung sebagai ilustrasi; teorema lintasan Euler menjadi milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa himpunan pasangan {u, v} tidak cukup lagi untuk multigraf, sekaligus melengkapi konsep gelang pada Subbab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua sisi ganda menjadi satu sisi saat menghitung derajat atau ukuran |E|.</p>
  </details>
  <details>
  <summary><h3>C. Pseudograf dan Fungsi Insidensi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kebebasan memiliki gelang sekaligus sisi ganda dalam definisi umum pseudograf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan pseudograf menggunakan tripel (V, E, phi) dan memeriksa konsistensi Lemma Jabat Tangan pada pseudograf.</p>
  <h4>Poin bahasan</h4><p>Definisi formal Bondy dan Murty (1976) serta West (2001): graf sebagai tripel (V, E, phi) dengan phi memetakan setiap sisi ke pasangan tak terurut simpul (boleh kembar). Sumber: Bondy &amp; Murty, 1976; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Pseudograf adalah graf tak berarah yang memperbolehkan baik gelang maupun sisi ganda. Fungsi insidensi phi: E ke pasangan tak terurut (u, v) dengan u, v di V (boleh u = v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pendataan pseudograf: (1) daftarkan V dan E sebagai himpunan terpisah; (2) tuliskan phi(e) untuk setiap e di E; (3) hitung deg(v) dengan menambahkan 1 untuk tiap ujung berbeda dan 2 untuk tiap gelang.</p>
  <h4>Contoh &amp; latihan</h4><p>V = {x, y}, E = {e1, e2, e3}, phi(e1) = {x, x}, phi(e2) = {x, y}, phi(e3) = {x, y}. Ini pseudograf dengan 1 gelang dan 2 sisi ganda. deg(x) = 2 + 1 + 1 = 4, deg(y) = 1 + 1 = 2. Total derajat = 6 = 2×3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pewarnaan atau minor pada pseudograf.</p>
  <h4>Keterkaitan</h4><p>Memberi landasan teoretis bagi tabel perbandingan tiga kelas graf pada Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua pseudograf wajib memiliki baik gelang maupun sisi ganda sekaligus (padahal 'memperbolehkan' berarti boleh 0, 1, atau lebih).</p>
  </details>
  <details>
  <summary><h3>D. Tabel Pembanding: Sederhana, Multigraf, dan Pseudograf</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria pembeda ketiga kelas graf tak berarah berdasarkan gelang, sisi ganda, dan batas jumlah sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan sembarang graf tak berarah ke dalam kelas paling ketat yang sesuai (sederhana, multigraf murni, atau pseudograf).</p>
  <h4>Poin bahasan</h4><p>Perbandingan gelang (ya/tidak), sisi ganda (ya/tidak), inklusi himpunan (sederhana adalah bagian dari multigraf, multigraf adalah bagian dari pseudograf), serta batas atas |E|. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana: tanpa gelang, tanpa sisi ganda, |E| paling banyak n(n-1)/2. Multigraf: tanpa gelang, boleh sisi ganda, |E| tak terbatas di atas. Pseudograf: boleh gelang dan boleh sisi ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi ketat: (1) cek apakah ada gelang; jika ya, paling ketat adalah pseudograf; (2) jika tidak ada gelang, cek apakah ada sisi ganda; jika ya, multigraf; (3) jika tidak keduanya, graf sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan 3 graf: G1 memiliki 4 simpul dan 6 sisi berbeda tanpa gelang (sederhana); G2 memiliki 3 simpul dan 5 sisi tanpa gelang (multigraf, karena 5 melebihi C(3,2) = 3); G3 memiliki 1 simpul dan 1 gelang (pseudograf).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi graf berarah dibahas sejajar pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghindari salah asumsi kelas graf saat membaca soal cerita di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melabeli graf sederhana sebagai 'bukan multigraf' secara inklusif tanpa menjelaskan konvensi inklusi yang dipakai penulis.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi Istilah 'Graf' di Berbagai Buku Teks</h3></summary>
  <p><strong>Catatan:</strong> Menyadari perbedaan definisi kata 'graf' di literatur matematika diskrit dan teori graf murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali apakah sebuah buku teks mengasumsikan 'graf' berarti sederhana (Diestel) atau boleh memiliki gelang/sisi ganda (West, Bondy &amp; Murty).</p>
  <h4>Poin bahasan</h4><p>Perbandingan konvensi: Diestel (2017) mendefinisikan graph selalu sederhana; Rosen (2019) membedakan simple graph, multigraph, pseudograph; West (2001) dan Bondy &amp; Murty (1976) memakai definisi umum dengan fungsi insidensi. Sumber: Diestel, 2017; West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebelum membuktikan suatu sifat, selalu nyatakan asumsi kelas graf (misalnya: 'Misalkan G adalah graf sederhana').</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan literatur: (1) cek definisi Bab 1 buku sumber; (2) periksa apakah rumus deg(v) = |N(v)| dipakai (tanda asumsi sederhana); (3) sesuaikan tafsir teorema jika bekerja pada multigraf.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan 'deg(v) paling banyak |V| - 1' benar menurut konvensi sederhana (Diestel), tetapi salah jika graf memiliki gelang atau sisi ganda (West) seperti 2 simpul yang dihubungkan 3 sisi sejajar (deg = 3 melebihi 2 - 1 = 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan konvensi definisi dasar; tidak membahas perbedaan definisi graf hiper atau graf tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin literasi matematis pembaca saat merujuk lebih dari satu buku sumber.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus dari buku berasumsi graf sederhana (seperti batas sisi n(n-1)/2) langsung pada soal multigraf.</p>
  </details>
  <details>
  <summary><h3>F. Latihan Klasifikasi dan Hitung Derajat Campuran</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan membedakan gelang, sisi ganda, dan menghitung derajat pada graf campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan 3 kasus graf dari daftar insidensi serta memverifikasi identitas jumlah derajat pada masing-masingnya.</p>
  <h4>Poin bahasan</h4><p>Latihan terpadu yang memadukan identifikasi gelang, sisi ganda, simpul terisolasi, serta pengecekan Lemma Jabat Tangan. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sisi non-gelang menyumbang 2 ke jumlah derajat total (1 ke tiap ujung), dan setiap gelang menyumbang 2 ke satu simpul ujungnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tandai gelang dan sisi ganda; (2) tentukan kelas graf paling ketat; (3) hitung deg(v) tiap simpul; (4) verifikasi jumlah deg(v) = 2|E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf H memiliki V = {1, 2, 3, 4}, E = {e1={1,1}, e2={1,2}, e3={1,2}, e4={2,3}}. Kelas: pseudograf (ada gelang e1 dan sisi ganda e2, e3). Derajat: deg(1) = 4, deg(2) = 3, deg(3) = 1, deg(4) = 0. Jumlah derajat = 8 = 2×4. Simpul ganjil: 2 (simpul 2 dan 3).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan arah pada sisi (dimulai pada Bab 5).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok graf tak berarah dasar sebelum beralih ke graf berarah pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan simpul 4 yang terisolasi dalam daftar derajat atau salah mengira e1 bernilai 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Graf Berarah (Digraf)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arah pada sisi (busur/arc), derajat masuk, derajat keluar, serta Lemma Jabat Tangan versi berarah.</p>
  <details>
  <summary><h3>A. Busur, Pasangan Terurut, dan Titik Asal-Tujuan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan graf berarah D = (V, A) dengan sisi berupa pasangan terurut (u, v).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan busur (u, v) dari (v, u), menyebutkan simpul ekor (tail/asal) dan kepala (head/tujuan), serta membedakan digraf sederhana dan multigraf berarah.</p>
  <h4>Poin bahasan</h4><p>Definisi digraf sebagai pasangan himpunan simpul V dan busur A berupa pasangan terurut. Istilah ekor (u) dan kepala (v) untuk busur (u, v). Sisi anti-paralel (u, v) dan (v, u) diperbolehkan dalam digraf sederhana. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berarah (digraf) D = (V, A) terdiri atas himpunan simpul V dan himpunan busur A berisi pasangan terurut (u, v). Pada digraf sederhana, tidak ada gelang (u, u) dan tidak ada busur kembar searah, tetapi (u, v) dan (v, u) boleh hadir bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membaca digraf: (1) periksa arah panah setiap busur; (2) tulis sebagai (ekor, kepala); (3) hitung |V| dan |A| dengan tetap menghitung (u, v) dan (v, u) sebagai dua busur berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga halaman web X, Y, Z memiliki tautan: X ke Y, Y ke X, dan Y ke Z. Maka A = {(X, Y), (Y, X), (Y, Z)}, sehingga |V| = 3 dan |A| = 3. Pasangan (X, Y) dan (Y, X) bukan duplikat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konektivitas kuat maupun algoritma komponen terhubung kuat (milik Buku 19–23 dan Buku 28).</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep pasangan tak terurut pada Bab 1 ke relasi asimetris yang sering muncul di alur kerja dan jejaring web.</p>
  <h4>Kesalahan umum</h4><p>Menganggap (X, Y) dan (Y, X) sebagai busur ganda sehingga menghapus salah satunya.</p>
  </details>
  <details>
  <summary><h3>B. Derajat Masuk dan Derajat Keluar</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan ukuran lokal simpul berarah menjadi banyaknya panah masuk dan banyaknya panah keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung deg-(v) (derajat masuk), deg+(v) (derajat keluar), serta mengenali simpul sumber (source) dan muara (sink).</p>
  <h4>Poin bahasan</h4><p>Notasi deg-(v) untuk in-degree, deg+(v) untuk out-degree, derajat total deg(v) = deg-(v) + deg+(v). Pengertian sumber (deg- = 0, deg+ lebih dari 0) dan muara (deg+ = 0, deg- lebih dari 0). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat masuk deg-(v) adalah banyaknya busur dengan kepala v. Derajat keluar deg+(v) adalah banyaknya busur dengan ekor v. Pada gelang berarah (v, v), keduanya sama-sama bertambah 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung pada digraf: (1) pisahkan kolom deg- dan deg+ pada tabel; (2) untuk setiap busur (u, v), tambahkan 1 ke deg+(u) dan 1 ke deg-(v); (3) identifikasi simpul sumber dan muara.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digraf A = {(X, Y), (Y, X), (Y, Z)}: X memiliki deg- = 1, deg+ = 1; Y memiliki deg- = 1, deg+ = 2; Z memiliki deg- = 1, deg+ = 0 (muara). Tidak ada simpul sumber murni pada contoh ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konsep aliran jaringan (flow conservation) secara kuantitatif (milik Buku 24–31).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data bagi Lemma Jabat Tangan versi digraf pada Subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menukar pengertian deg- dan deg+ atau lupa menambah kedua nilai tersebut untuk sebuah gelang berarah (v, v).</p>
  </details>
  <details>
  <summary><h3>C. Lemma Jabat Tangan untuk Graf Berarah</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesamaan jumlah seluruh derajat masuk, jumlah seluruh derajat keluar, dan ukuran busur |A|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dan menggunakan identitas jumlah deg-(v) = jumlah deg+(v) = |A| untuk memeriksa kebenaran tabel derajat digraf.</p>
  <h4>Poin bahasan</h4><p>Alasan setiap busur (u, v) berkontribusi tepat 1 pada jumlah derajat keluar dan tepat 1 pada jumlah derajat masuk. Batas atas ukuran digraf sederhana: |A| paling banyak n(n-1). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap digraf D = (V, A), berlaku: jumlah deg-(v) = jumlah deg+(v) = |A|. Jika D sederhana berorde n, maka |A| tidak melebihi n(n-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi digraf: (1) jumlahkan kolom deg-; (2) jumlahkan kolom deg+; (3) pastikan kedua jumlah persis sama dengan |A|; (4) periksa bahwa untuk digraf sederhana, deg- dan deg+ masing-masing tidak melebihi n - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turnamen 4 tim di mana setiap pasang tim bertanding sekali dan tidak ada hasil seri, ada C(4, 2) = 6 pertandingan (busur). Jumlah kemenangan (deg+) seluruh tim selalu 6, dan jumlah kekalahan (deg-) seluruh tim selalu 6.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas batas ukuran dan jumlah derajat; tidak membahas eksistensi lintasan Hamilton pada turnamen.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Lemma Jabat Tangan tak berarah di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah deg-(v) sama dengan 2|A| (keliru menyalin faktor 2 dari graf tak berarah).</p>
  </details>
  <details>
  <summary><h3>D. Contoh Alur Kerja dan Diagram Prasyarat</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan urutan tugas atau mata kuliah prasyarat sebagai digraf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun himpunan V dan A dari daftar ketergantungan tugas serta mengidentifikasi tugas awal (sumber) dan tugas akhir (muara).</p>
  <h4>Poin bahasan</h4><p>Arah busur (u, v) berarti 'u harus selesai sebelum v dimulai'. Pemetaan sumber sebagai tugas yang bisa langsung dikerjakan dan muara sebagai tonggak akhir. Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf ketergantungan tugas adalah digraf D = (V, A) dengan (u, v) di A apabila tugas u merupakan prasyarat langsung tugas v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan prasyarat: (1) jadikan tiap kode tugas sebagai simpul; (2) tarik panah dari prasyarat ke tugas lanjutan; (3) cari tugas dengan deg- = 0 sebagai titik mulai dan deg+ = 0 sebagai titik selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Mata kuliah: M1 tanpa prasyarat; M2 butuh M1; M3 butuh M1; M4 butuh M2 dan M3. Diperoleh A = {(M1, M2), (M1, M3), (M2, M4), (M3, M4)}. M1 adalah sumber (deg- = 0, deg+ = 2) dan M4 adalah muara (deg- = 2, deg+ = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pengurutan topologis atau metode jalur kritis CPM (milik Buku 28–31).</p>
  <h4>Keterkaitan</h4><p>Memberi contoh nyata bagi pemodelan berarah sebelum masuk ke graf berbobot pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah panah sehingga membuat ketergantungan terbaca terbalik dari tugas akhir ke tugas awal.</p>
  </details>
  <details>
  <summary><h3>E. Graf Berarah yang Mendasari Graf Tak Berarah</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara menghilangkan arah (underlying undirected graph) untuk membandingkan struktur koneksi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan graf tak berarah yang mendasari suatu digraf dengan menghapus arah panah dan merapikan sisi ganda bila diminta.</p>
  <h4>Poin bahasan</h4><p>Konsep underlying undirected graph: mengganti busur (u, v) menjadi sisi {u, v}. Pembedaan antara mempertahankan dua sisi sejajar (dari busur anti-paralel) atau menyederhanakannya menjadi satu sisi. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf tak berarah pendasar (underlying graph) dari digraf D diperoleh dengan mengabaikan arah seluruh busur pada A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) salin semua simpul V; (2) ubah setiap panah (u, v) menjadi {u, v}; (3) bila diminta graf sederhana pendasar, gabungkan pasangan sisi yang identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari digraf A = {(X, Y), (Y, X), (Y, Z)}, mengabaikan arah tanpa penyederhanaan menghasilkan multigraf dengan 2 sisi {X, Y} dan 1 sisi {Y, Z}; dengan penyederhanaan menghasilkan graf sederhana E = {{X, Y}, {Y, Z}}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konektivitas lemah vs kuat secara formal (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 5 dengan kosakata graf tak berarah Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa dua busur anti-paralel (u, v) dan (v, u) akan menghasilkan sisi ganda bila tidak disederhanakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Graf Berbobot dan Pelabelan Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menambahkan fungsi bobot numerik pada sisi (atau simpul) untuk memodelkan jarak, biaya, waktu tempuh, dan kapasitas jaringan.</p>
  <details>
  <summary><h3>A. Fungsi Bobot pada Sisi dan Simpul</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan graf berbobot G = (V, E, w) secara formal beserta domain nilai bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi bobot w: E ke bilangan real, membaca bobot suatu sisi w(u, v), dan membedakan bobot sisi dari bobot simpul.</p>
  <h4>Poin bahasan</h4><p>Pengertian edge-weighted graph dan vertex-weighted graph. Kemungkinan bobot bilangan bulat positif, real non-negatif, atau real negatif (misalnya perubahan skor/laba). Sumber: Bondy &amp; Murty, 1976; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berbobot adalah graf G = (V, E) yang dilengkapi fungsi bobot w: E ke R. Untuk sisi e = {u, v}, nilai w(e) atau w(u, v) menyatakan besar kuantitatif sisi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pendataan graf berbobot: (1) catat V dan E; (2) pasangkan setiap sisi e dengan nilai w(e) beserta satuannya (km, menit, rupiah); (3) periksa apakah bobot boleh nol atau negatif sesuai konteks.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan 3 gudang {G1, G2, G3} dengan biaya kirim: w(G1, G2) = Rp150.000, w(G2, G3) = Rp200.000, w(G1, G3) = Rp310.000. Total bobot seluruh sisi graf adalah Rp660.000.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas definisi dan interpretasi bobot; algoritma lintasan terpendek (Dijkstra) dan pohon rentang minimum (Kruskal/Prim) menjadi milik Buku 24–31.</p>
  <h4>Keterkaitan</h4><p>Memperluas model peta kota Bab 1 dengan besaran jarak dan biaya nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran graf |E| dengan jumlah seluruh bobot sisi, atau lupa mencantumkan satuan bobot.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Jaringan Jarak Antarkota dan Total Bobot</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang berbobot dari suatu rute sederhana serta membandingkan dua rute alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total bobot sebuah lintasan dan membandingkannya dengan banyaknya sisi (panjang hop).</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara jumlah sisi (hop count) dan jumlah bobot (total jarak/biaya). Mengapa rute dengan lebih banyak sisi bisa memiliki total bobot lebih kecil. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Total bobot dari suatu urutan sisi e1, e2, ..., ek adalah W = w(e1) + w(e2) + ... + w(ek).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membandingkan rute: (1) tuliskan urutan sisi tiap rute; (2) jumlahkan bobot tiap sisi secara terpisah; (3) bandingkan baik jumlah hop maupun total bobot W.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kota A ke D: rute langsung melalui B adalah A-B-D dengan w(A, B) = 45 km dan w(B, D) = 50 km (2 sisi, total 95 km); rute memutar A-C-E-D memiliki bobot 20 + 25 + 30 = 75 km (3 sisi, total 75 km). Rute kedua lebih pendek 20 km meski melewati lebih banyak ruas jalan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan rute yang diberikan; pencarian otomatis rute optimum menjadi milik Buku 28–31.</p>
  <h4>Keterkaitan</h4><p>Mengenalkan intuisi yang kelak digunakan saat mendefinisikan panjang lintasan pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira rute dengan sisi paling sedikit selalu menjadi rute dengan total jarak atau biaya paling kecil.</p>
  </details>
  <details>
  <summary><h3>C. Derajat Berbobot (Kekuatan Simpul)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur total intensitas koneksi yang menempel pada suatu simpul melalui penjumlahan bobot sisi bersisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kekuatan (weighted degree/strength) simpul s(v) dan memverifikasi identitas jumlah kekuatan = 2 × total bobot sisi.</p>
  <h4>Poin bahasan</h4><p>Definisi strength s(v) = jumlah w(e) untuk semua sisi e bersisian v. Analogi langsung Lemma Jabat Tangan untuk graf berbobot tak berarah. Sumber: Bondy &amp; Murty, 1976; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berbobot tak berarah, kekuatan simpul v adalah s(v) = jumlah w(e) atas semua e yang bersisian dengan v. Identitas keseimbangan: jumlah s(v) = 2 × jumlah w(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) daftarkan semua sisi yang menyentuh v beserta bobotnya; (2) jumlahkan bobot tersebut untuk memperoleh s(v); (3) periksa jumlah semua s(v) terhadap dua kali total bobot E.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf 3 gudang di Subbab 6A: s(G1) = 150 + 310 = 460; s(G2) = 150 + 200 = 350; s(G3) = 200 + 310 = 510 (dalam ribuan rupiah). Jumlah = 1.320 = 2 × 660.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik sentralitas berbobot tingkat lanjut (eigenvector/betweenness).</p>
  <h4>Keterkaitan</h4><p>Memperluas Lemma Jabat Tangan Bab 3 ke konteks jaringan berbobot.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan deg(v) (banyaknya sisi) dengan s(v) (jumlah bobot sisi) tanpa memberi simbol berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Graf Berarah Berbobot dan Asimetri Biaya</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan jaringan satu arah yang memiliki biaya atau kapasitas berbeda untuk arah pergi dan pulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca pasangan (u, v) dengan w(u, v) berbeda dari w(v, u) dan menghitung jumlah bobot masuk serta keluar tiap simpul.</p>
  <h4>Poin bahasan</h4><p>Asimetri biaya perjalanan (misalnya kemiringan jalan, tarif pesawat, arus angin). Perbedaan kekuatan masuk s-(v) dan kekuatan keluar s+(v). Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada digraf berbobot D = (V, A, w), bobot w(u, v) tidak harus sama dengan w(v, u). Berlaku identitas: jumlah s-(v) = jumlah s+(v) = jumlah w(a) untuk semua busur a di A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis digraf berbobot: (1) catat setiap busur beserta arah dan bobotnya; (2) hitung s+(v) dari busur keluar dan s-(v) dari busur masuk; (3) uji apakah total s+ = total s-.</p>
  <h4>Contoh &amp; latihan</h4><p>Tarif tiket bus antara kota P dan Q: w(P, Q) = Rp120.000, w(Q, P) = Rp100.000, w(Q, R) = Rp80.000. Diperoleh s+(P) = 120, s-(P) = 100; s+(Q) = 180, s-(Q) = 120; s+(R) = 0, s-(R) = 80 (dalam ribuan). Total s+ = 300 = total s-.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks bobot untuk komputasi (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan gagasan arah dari Bab 5 dengan bobot numerik dari Bab 6A–C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan w(v, u) selalu otomatis sama dengan w(u, v) pada graf berarah berbobot.</p>
  </details>
  <details>
  <summary><h3>E. Pelabelan Graf Non-Numerik dan Tabel Pemeriksaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan label kategori pada sisi/simpul (nama jalan, tipe kabel) dari bobot numerik terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar lengkap atribut graf yang memisahkan nama simpul, label kategori sisi, dan bobot numerik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan graf berlabel (labeled graph) secara umum dan graf berbobot (weighted graph). Pentingnya memisahkan kategori seperti 'serat optik' vs bobot numerik seperti '100 Mbps'. Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berlabel memasangkan atribut (teks atau simbol) ke simpul atau sisi; graf berbobot adalah kasus khusus ketika atribut tersebut berupa bilangan yang dapat dioperasikan secara aritmetika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dokumentasi atribut: (1) buat tabel dengan kolom Simpul Ujung, Label Kategori, dan Bobot Numerik + Satuan; (2) pastikan hanya kolom bobot yang dijumlahkan dalam perhitungan panjang/biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga ruas jaringan: {A, B} bertipe 'FO' dengan kapasitas 1.000 Mbps; {B, C} bertipe 'UTP' dengan kapasitas 100 Mbps. Label 'FO'/'UTP' bersifat kategori, sedangkan 1.000 dan 100 adalah bobot numerik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pewarnaan graf (proper coloring) yang menjadi topik khusus Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok definisi dasar Bab 1–6 sebelum memasuki keluarga graf khusus pada Bab 7–11.</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua graf berlabel otomatis sebagai graf berbobot padahal label nama jalan tidak dapat dijumlahkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Graf Lengkap (Complete Graph)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah keluarga graf lengkap K_n ketika setiap pasang simpul berbeda dihubungkan tepat satu sisi, termasuk penurunan ukuran C(n, 2) dan sifat derajatnya.</p>
  <details>
  <summary><h3>A. Definisi Graf Lengkap K_n</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan graf sederhana dengan konektivitas maksimum antarsimpul berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan graf lengkap K_n, menggambar contoh K1 sampai K5, dan membedakannya dari graf biasa.</p>
  <h4>Poin bahasan</h4><p>Notasi K_n (dari bahasa Jerman Komplett atau Kuratowski). Setiap pasangan dua simpul berbeda {u, v} selalu menjadi anggota E. Tidak ada gelang maupun sisi ganda. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf lengkap K_n adalah graf sederhana berorde n di mana setiap pasang simpul berbeda saling bertetangga. Setiap simpul pada K_n memiliki derajat tepat n - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan apakah graf sederhana G adalah K_n: (1) pastikan tidak ada gelang dan sisi ganda; (2) periksa apakah setiap simpul memiliki deg(v) = |V| - 1; (3) atau cek apakah |E| = n(n - 1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>K1 memiliki 1 simpul dan 0 sisi; K2 berupa 1 ruas garis (|E| = 1); K3 berupa segitiga (|E| = 3); K4 berupa bujur sangkar dengan kedua diagonalnya (|E| = 6); K5 memiliki 5 simpul dengan 10 sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian non-planaritas K5 dengan teorema Kuratowski (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan maksimum ukuran graf sederhana serta pembanding bagi komplemen graf pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap K4 harus digambar tanpa perpotongan diagonal untuk disebut lengkap (padahal definisi hanya bergantung pada himpunan sisi).</p>
  </details>
  <details>
  <summary><h3>B. Banyak Sisi K_n: Penurunan C(n, 2)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus banyaknya sisi graf lengkap baik melalui kombinatorika maupun Lemma Jabat Tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung |E(K_n)| = n(n - 1)/2 menggunakan dua cara berbeda dan menggunakannya sebagai batas atas ukuran graf sederhana.</p>
  <h4>Poin bahasan</h4><p>Penurunan 1 (Lemma Jabat Tangan): n simpul × derajat (n - 1) dibagi 2. Penurunan 2 (Kombinatorika): memilih 2 simpul berbeda dari n simpul, yaitu C(n, 2). Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat n tidak kurang dari 1, jumlah sisi graf lengkap adalah |E(K_n)| = C(n, 2) = n(n - 1)/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemakaian: (1) substitusi orde n ke n(n - 1)/2; (2) bandingkan hasil dengan jumlah sisi graf yang diketahui; (3) jika |E| melebihi n(n - 1)/2, graf tersebut bukan graf sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turnamen round-robin 8 tim, setiap pasang tim bertanding tepat satu kali. Modelnya adalah K8 dengan |E(K8)| = 8 × 7 / 2 = 28 pertandingan. Jika ada 10 tim, jumlah sisi K10 adalah 10 × 9 / 2 = 45.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan rekursif maupun fungsi pembangkit untuk C(n, 2) (milik Buku 14–16).</p>
  <h4>Keterkaitan</h4><p>Menguatkan Lemma Jabat Tangan Bab 3 melalui rumus tertutup yang sering dipakai dalam analisis kepadatan jaringan.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi n(n - 1) dengan 2 sehingga memperoleh banyaknya pasangan terurut, bukan sisi tak terurut.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Nilai K1 hingga K8 dan Derajatnya</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan cepat hubungan antara orde n, derajat setiap simpul, dan jumlah sisi pada graf lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan tabel K_n untuk menentukan orde minimum agar jumlah koneksi mencapai ambang tertentu.</p>
  <h4>Poin bahasan</h4><p>Pola pertambahan sisi dari K_n ke K_{n+1} sebesar n (karena simpul baru dihubungkan ke n simpul lama). Laju pertumbuhan kuadratik O(n^2). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan 1 simpul ke K_n memerlukan tepat n sisi baru untuk membentuk K_{n+1}, karena C(n+1, 2) - C(n, 2) = n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mencari n minimum untuk target M sisi: (1) uji nilai n secara bertahap pada n(n - 1)/2; (2) pilih n terkecil sehingga n(n - 1)/2 tidak kurang dari M.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel K_n: K1 (d=0, m=0), K2 (d=1, m=1), K3 (d=2, m=3), K4 (d=3, m=6), K5 (d=4, m=10), K6 (d=5, m=15), K7 (d=6, m=21), K8 (d=7, m=28). Untuk membangun minimal 20 koneksi langsung antar-server, diperlukan minimal 7 server (K7 punya 21 sisi, K6 baru 15 sisi).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas nilai diskret n kecil; analisis kompleksitas asimtotik formal menjadi milik rumpun kompleksitas (Buku 32–35).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman kepadatan graf pada Subbab 7E dan konsep komplemen Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan jumlah simpul hanya menggandakan jumlah sisi (padahal meningkat hampir empat kali lipat).</p>
  </details>
  <details>
  <summary><h3>D. Contoh Graf Kecil: Jaringan Mesh Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep K_n pada topologi jaringan komputer full-mesh dan menilai biaya penambahan node.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah kabel pada topologi full-mesh serta selisih kabel ketika beberapa perangkat baru ditambahkan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan langsung biaya kabel jaringan full-mesh ketika n bertambah dari 4 ke 6 atau dari 6 ke 10. Kaitan dengan jumlah port per perangkat (deg = n - 1). Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jaringan full-mesh berorde n, setiap perangkat membutuhkan n - 1 port aktif dan seluruh jaringan memerlukan n(n - 1)/2 kabel fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan ekspansi: (1) hitung m_awal = n_awal(n_awal - 1)/2; (2) hitung m_akhir = n_akhir(n_akhir - 1)/2; (3) kurangkan m_akhir - m_awal untuk memperoleh jumlah kabel tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang server memiliki 5 router dalam topologi full-mesh (10 kabel, 4 port per router). Saat ditambah 3 router baru menjadi 8 router, dibutuhkan 28 kabel total sehingga perlu 28 - 10 = 18 kabel baru dan tiap router wajib memiliki 7 port.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol routing maupun redundansi tingkat paket.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori graf lengkap dengan keputusan rekayasa jaringan sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tambahan kabel untuk 3 router baru hanya sebanyak 3 atau 5 kabel, padahal setiap router baru terhubung ke semua router lama dan sesama router baru (5×3 + 3 = 18).</p>
  </details>
  <details>
  <summary><h3>E. Kepadatan Graf (Density) Terhadap K_n</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat suatu graf sederhana dengan graf lengkap melalui rasio ukuran terhadap C(n, 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kepadatan graf D = 2|E| / (n(n - 1)) untuk n minimal 2 dan membedakan graf jarang (sparse) dari graf padat (dense).</p>
  <h4>Poin bahasan</h4><p>Rumus kepadatan graf tak berarah sederhana D = |E| / C(n, 2) = 2|E| / (n(n - 1)), rentang nilai 0 hingga 1. Nilai 0 terjadi pada graf kosong-sisi N_n dan nilai 1 terjadi pada K_n. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana berorde n (n tidak kurang dari 2), kepadatan graf didefinisikan sebagai D(G) = 2|E| / (n(n - 1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung kepadatan: (1) hitung |V| = n dan |E| = m; (2) hitung sisi maksimum m_max = n(n - 1)/2; (3) bagi m dengan m_max dan nyatakan sebagai pecahan atau desimal/persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf sederhana G memiliki n = 6 dan m = 6. Sisi maksimumnya m_max = C(6, 2) = 15, sehingga D(G) = 6/15 = 0,40 (40%). Jika dibandingkan dengan K6 (15 sisi, D = 100%), G memiliki 9 sisi yang hilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ambang batas statistik formal untuk menyebut jaringan sosial 'sparse' atau 'dense' secara universal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju definisi komplemen graf pada Bab 9 (jumlah sisi G + komplemen G = m_max).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kepadatan 2m/(n(n-1)) pada graf berarah (padahal digraf sederhana memiliki maksimum n(n-1) sisi sehingga rumusnya m/(n(n-1))).</p>
  </details>
  <details>
  <summary><h3>F. Latihan Memeriksa Kelengkapan dan Menghitung Sisi Hilang</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menentukan berapa sisi yang harus ditambahkan agar suatu graf sederhana berubah menjadi K_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar seluruh pasangan simpul yang belum terhubung pada graf berorde kecil dan memverifikasi jumlah sisi hilang sama dengan C(n, 2) - |E|.</p>
  <h4>Poin bahasan</h4><p>Perhitungan sisi hilang langsung dari derajat tiap simpul (kekurangan derajat tiap v adalah (n - 1) - deg(v)) dibagi dua. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya sisi yang perlu ditambahkan agar graf sederhana G menjadi K_n adalah C(n, 2) - |E| = (1/2) × jumlah ((n - 1) - deg(v)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) hitung kekurangan derajat k_v = (n - 1) - deg(v) untuk tiap simpul; (2) jumlahkan semua k_v lalu bagi 2; (3) daftarkan pasangan {u, v} yang belum ada di E dan pastikan jumlahnya sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G memiliki V = {1, 2, 3, 4, 5} dan E = {{1, 2}, {1, 3}, {2, 3}, {3, 4}, {4, 5}}. Karena |E| = 5 dan |E(K5)| = 10, ada 5 sisi hilang: {1, 4}, {1, 5}, {2, 4}, {2, 5}, {3, 5}. Cek kekurangan derajat: (5-1)-deg masing-masing adalah 2, 2, 1, 2, 3; jumlah = 10, dibagi 2 = 5.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi himpunan sisi hilang ini akan diformalkan sebagai komplemen graf pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sekaligus memperkenalkan intuisi komplemen graf.</p>
  <h4>Kesalahan umum</h4><p>Menyebut graf memiliki jumlah sisi cukup untuk K_n padahal ada sisi ganda (sehingga sebagian pasangan simpul tetap belum terhubung).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Graf Bipartit (Dua Sisi Awal)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan graf bipartit dan graf bipartit lengkap K_{r,s}, yaitu graf yang simpulnya terbagi ke dalam dua kelompok tanpa sisi di dalam kelompok yang sama.</p>
  <details>
  <summary><h3>A. Partisi Dua Kelompok Simpul (U, W)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan graf bipartit secara formal sebagai graf yang simpulnya dapat dipartisi menjadi dua himpunan bebas sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan graf bipartit G = (V, E) dengan V = U gabung W saling lepas dan menguji apakah sebuah partisi yang diberikan valid.</p>
  <h4>Poin bahasan</h4><p>Definisi partisi V = U gabung W dengan U irisan W kosong. Syarat mutlak: setiap sisi e di E memiliki satu ujung di U dan satu ujung di W. Tidak boleh ada sisi internal di dalam U maupun di dalam W. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana G = (V, E) disebut bipartit jika V dapat dipartisi menjadi dua himpunan tak kosong saling lepas U dan W (disebut himpunan bagian/partite sets) sedemikian hingga setiap sisi menghubungkan satu simpul di U dengan satu simpul di W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji partisi (U, W) yang diberikan: (1) pastikan U dan W tidak beririsan serta gabungannya sama dengan V; (2) periksa setiap sisi {x, y} di E; (3) jika ada satu saja sisi dengan x, y sama-sama di U atau sama-sama di W, partisi gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>V = {a, b, c, d, e} dengan E = {{a, d}, {a, e}, {b, d}, {c, e}}. Partisi U = {a, b, c} dan W = {d, e} valid karena keempat sisi semuanya menghubungkan anggota U dengan anggota W. Tidak ada sisi di antara {a, b, c} maupun antara {d, e}.</p>
  <h4>Batas Cakupan</h4><p>Karakterisasi lanjut graf bipartit dengan teorema 'tidak memuat siklus ganjil' hanya disinggung ringkas sebagai fakta pengantar di Subbab 8C; pembuktian mendalam milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan graf bipartit lengkap K_{r,s} pada Subbab 8B dan pemodelan dua jenis entitas pada Subbab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap graf tidak bipartit hanya karena gambar awalnya tidak disusun dalam dua kolom sejajar.</p>
  </details>
  <details>
  <summary><h3>B. Graf Bipartit Lengkap K_{r,s}</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan keluarga K_{r,s} ketika setiap simpul di kelompok pertama terhubung ke semua simpul di kelompok kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung orde, ukuran, dan derajat simpul pada K_{r,s}, termasuk mengenali graf bintang K_{1,s}.</p>
  <h4>Poin bahasan</h4><p>Notasi K_{r,s} dengan |U| = r dan |W| = s. Orde |V| = r + s, ukuran |E| = r × s. Setiap simpul di U berderajat s dan setiap simpul di W berderajat r. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bipartit lengkap K_{r,s} adalah graf bipartit dengan |U| = r dan |W| = s di mana setiap u di U bertetangga dengan setiap w di W. Jumlah sisinya |E| = r × s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung properti K_{r,s}: (1) jumlahkan r + s untuk orde; (2) kalikan r × s untuk ukuran; (3) catat r simpul berderajat s dan s simpul berderajat r; (4) verifikasi Lemma Jabat Tangan: r(s) + s(r) = 2rs.</p>
  <h4>Contoh &amp; latihan</h4><p>K_{2,3} memiliki 2 + 3 = 5 simpul dan 2 × 3 = 6 sisi; barisan derajatnya (3, 3, 2, 2, 2), jumlah = 12 = 2×6. K_{3,3} memiliki 6 simpul, 9 sisi, dan semua simpul berderajat 3. K_{1,4} adalah graf bintang 5 simpul dan 4 sisi dengan barisan derajat (4, 1, 1, 1, 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian non-planaritas K_{3,3} (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap K_n pada Bab 7 untuk kasus graf dengan struktur dua kelompok.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan r + s untuk mendapatkan jumlah sisi (padahal seharusnya mengalikan r × s).</p>
  </details>
  <details>
  <summary><h3>C. Uji Cepat Bipartit dengan Dua Warna (Merah-Biru)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur pewarnaan dua warna bergantian untuk memeriksa apakah graf kecil bersifat bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji suatu graf berorde hingga 7 dengan memberi label warna U/W secara bergantian dan mendeteksi konflik sisi sewarna (termasuk segitiga K3).</p>
  <h4>Poin bahasan</h4><p>Prosedur label dua warna: mulai dari satu simpul (warna U), semua tetangganya wajib berwarna W, lalu tetangga W wajib berwarna U, dan seterusnya. Adanya siklus ganjil (seperti K3 atau C5) selalu menimbulkan konflik warna. Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu graf sederhana bersifat bipartit jika dan hanya jika simpul-simpulnya dapat diberi tepat dua warna sehingga tidak ada dua simpul bertetangga yang memiliki warna sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji dua warna: (1) pilih simpul awal, beri label A; (2) beri label B pada seluruh tetangga yang belum berlabel; (3) beri label A pada tetangga dari simpul B yang belum berlabel; (4) ulangi hingga selesai atau ditemukan sisi yang menghubungkan dua simpul berlabel sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus C4 (1-2-3-4-1): label 1=A, 2=B, 3=A, 4=B. Tidak ada konflik sehingga C4 bipartit (bahkan C4 sama dengan K_{2,2}). Pada segitiga K3 (1-2-3-1): 1=A, 2=B, 3=A, tetapi sisi {1, 3} menghubungkan A dengan A (konflik). Jadi K3 bukan bipartit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma BFS terprogram atau pewarnaan kromatik umum k warna (milik Buku 19–23 dan Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi partisi Subbab 8A dengan contoh siklus pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pelabelan setelah satu komponen selesai sehingga melupakan komponen terpisah lain yang mungkin memuat konflik.</p>
  </details>
  <details>
  <summary><h3>D. Contoh Pemodelan: Pelamar dan Lowongan Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan graf bipartit untuk memetakan relasi antara dua himpunan entitas berbeda jenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan masalah penugasan, mata kuliah-mahasiswa, atau pelamar-lowongan ke dalam graf bipartit serta membaca derajat pada masing-masing kelompok.</p>
  <h4>Poin bahasan</h4><p>Penafsiran deg(u) untuk u di kelompok pelamar (jumlah lowongan yang diminati) dan deg(w) untuk w di kelompok lowongan (jumlah pelamar yang berminat). Keseimbangan jumlah derajat kedua kelompok sama dengan |E|. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf bipartit dengan partisi (U, W), selalu berlaku identitas: jumlah deg(u) untuk u di U = jumlah deg(w) untuk w di W = |E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan dua himpunan: (1) pisahkan entitas jenis pertama ke U dan jenis kedua ke W; (2) gambar sisi hanya antar-kelompok sesuai data kecocokan; (3) periksa jumlah deg pada U sama dengan jumlah deg pada W.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelamar U = {Ani, Budi, Citra}; lowongan W = {Desain, Analis}. Kecocokan: Ani-{Desain, Analis}, Budi-{Desain}, Citra-{Analis}. Diperoleh |E| = 4. Jumlah derajat U = 2 + 1 + 1 = 4; jumlah derajat W = 2 + 2 = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pencocokan maksimum (maximum matching/Hungarian/Hall's theorem) yang menjadi milik Buku 19–23 dan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Memperluas model hubungan Bab 1 untuk relasi heterogen antar dua kategori objek.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan sisi di antara dua pelamar yang sama-sama melamar pekerjaan yang sama, sehingga merusak sifat bipartit graf.</p>
  </details>
  <details>
  <summary><h3>E. Graf Pembanding: Bipartit vs Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jumlah sisi maksimum dan struktur derajat antara graf bipartit K_{r,s} dan graf lengkap K_n pada orde n yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas sisi maksimum graf bipartit berorde n dan menjelaskan mengapa nilainya sekitar separuh dari K_n.</p>
  <h4>Poin bahasan</h4><p>Untuk orde genap n = 2k, bipartit dengan sisi terbanyak adalah K_{k,k} dengan k^2 = n^2/4 sisi. Untuk orde ganjil n = 2k+1, sisi terbanyak adalah K_{k,k+1} dengan k(k+1) = (n^2 - 1)/4 sisi. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran maksimum graf bipartit berorde n adalah lantai dari n^2/4 (kasus khusus teorema Mantel untuk graf bebas segitiga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan pada orde n: (1) hitung sisi K_n = n(n - 1)/2; (2) hitung sisi bipartit seimbang lantai(n^2/4); (3) hitung selisih kedua ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 6: K6 memiliki 15 sisi (setiap simpul berderajat 5), sedangkan K_{3,3} hanya memiliki 9 sisi (setiap simpul berderajat 3). Selisihnya 6 sisi, yaitu 3 sisi internal dalam kelompok U dan 3 sisi internal dalam kelompok W.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian umum teorema Turán untuk graf bebas K_r (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dan Bab 8 dalam satu kerangka batas ukuran graf sederhana.</p>
  <h4>Kesalahan umum</h4><p>Mengira untuk n = 6, K_{1,5} (5 sisi) memiliki lebih banyak sisi daripada K_{3,3} (9 sisi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Subgraf dan Komplemen Graf</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengambil bagian dari suatu graf (subgraf, subgraf rentang, subgraf terinduksi) serta membentuk komplemen graf terhadap K_n.</p>
  <details>
  <summary><h3>A. Definisi Subgraf (Subgraph)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan graf H yang seluruh simpul dan sisinya berasal dari graf induk G.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah sebuah graf H merupakan subgraf dari G melalui tiga syarat: V(H) subset V(G), E(H) subset E(G), dan semua ujung sisi di E(H) berada di V(H).</p>
  <h4>Poin bahasan</h4><p>Notasi H adalah subgraf dari G (H subset G). Pentingnya syarat bahwa tidak boleh ada sisi 'menggantung' yang salah satu ujungnya telah dibuang dari V(H). Sumber: Diestel, 2017; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf H = (V_H, E_H) adalah subgraf dari graf G = (V, E) jika V_H subset V, E_H subset E, dan untuk setiap e = {u, v} di E_H berlaku u, v di V_H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi subgraf: (1) cek apakah setiap simpul di V_H ada di V; (2) cek apakah setiap sisi di E_H ada di E; (3) cek apakah kedua ujung tiap sisi di E_H benar-benar tercantum di V_H.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan G dengan V = {1, 2, 3, 4} dan E = {{1, 2}, {2, 3}, {3, 4}, {1, 4}}. H1 dengan V_H = {1, 2, 3} dan E_H = {{1, 2}, {2, 3}} adalah subgraf sah. Sebaliknya, H2 dengan V_H = {1, 2} dan E_H = {{1, 2}, {2, 3}} bukan subgraf sah karena simpul 3 tidak ada di V_H.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf minor atau subgraf homeomorfik (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep payung bagi subgraf rentang dan subgraf terinduksi pada Subbab 9B serta siklus/lintasan pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sisi ke dalam H yang tidak pernah ada di G, atau membuang simpul tanpa membuang sisi yang menempel padanya.</p>
  </details>
  <details>
  <summary><h3>B. Subgraf Rentang dan Subgraf Terinduksi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua jenis subgraf paling penting: yang mempertahankan seluruh simpul vs yang mempertahankan seluruh sisi antar-simpul terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan spanning subgraph (subgraf rentang) dari induced subgraph G[S] dan menyusun keduanya dari graf induk G.</p>
  <h4>Poin bahasan</h4><p>Subgraf rentang: V(H) = V(G) dan E(H) subset E(G). Subgraf terinduksi G[S] untuk S subset V(G): memuat tepat semua sisi di E(G) yang kedua ujungnya berada di S. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>H adalah subgraf rentang dari G jika V(H) = V(G). H = G[S] adalah subgraf terinduksi oleh S subset V(G) jika V(H) = S dan E(H) = {{u, v} di E(G) : u di S dan v di S}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membentuk G[S]: (1) tulis himpunan simpul S yang dipilih; (2) periksa seluruh sisi di E(G); (3) masukkan setiap sisi yang kedua ujungnya sama-sama berada di S.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari G pada Subbab 9A (siklus C4: 1-2-3-4-1) dan S = {1, 2, 4}, subgraf terinduksi G[S] memiliki sisi {{1, 2}, {1, 4}} (lintasan P3). Subgraf dengan V = {1, 2, 3, 4} dan E = {{1, 2}, {2, 3}, {3, 4}} adalah subgraf rentang (berupa lintasan P4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pohon rentang minimum (milik Buku 24–31).</p>
  <h4>Keterkaitan</h4><p>Memberi kosakata presisi ketika mendeskripsikan klik (induced K_k) atau himpunan bebas (induced N_k) pada buku lanjut.</p>
  <h4>Kesalahan umum</h4><p>Membuang sebagian sisi yang kedua ujungnya berada di S lalu tetap menyebut hasilnya 'subgraf terinduksi' (seharusnya subgraf biasa).</p>
  </details>
  <details>
  <summary><h3>C. Komplemen Graf Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan komplemen G-bar yang memuat tepat semua sisi yang tidak hadir di G terhadap graf lengkap K_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk komplemen dari graf sederhana berorde hingga 6 serta menghitung derajat tiap simpul dan ukuran |E(G-bar)|.</p>
  <h4>Poin bahasan</h4><p>Definisi komplemen G-bar pada himpunan simpul V yang sama: {u, v} di E(G-bar) jika dan hanya jika {u, v} bukan di E(G) (untuk u berbeda v). Sifat involusi: komplemen dari G-bar adalah G kembali. Sumber: West, 2001; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana G = (V, E), komplemennya adalah graf sederhana G-bar = (V, E-bar) dengan E-bar berisi seluruh pasangan dua simpul berbeda dari V yang tidak ada di E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membentuk komplemen: (1) pertahankan semua simpul V; (2) daftarkan seluruh C(n, 2) pasangan simpul berbeda; (3) buang sisi yang ada di E; sisanya adalah E-bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lintasan P4 dengan V = {1, 2, 3, 4} dan E = {{1, 2}, {2, 3}, {3, 4}}, sisi komplemennya adalah E-bar = {{1, 3}, {1, 4}, {2, 4}}. Perhatikan urutan 2-4-1-3 membentuk lintasan P4 lagi (P4 bersifat komplemen-diri/self-complementary).</p>
  <h4>Batas Cakupan</h4><p>Konsep komplemen di sini dikhususkan untuk graf sederhana; komplemen multigraf tidak dibahas karena |E| tak terbatas.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung rumus |E(K_n)| dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan gelang {v, v} ke dalam komplemen G-bar karena tidak ada di G (padahal komplemen graf sederhana tetap sederhana).</p>
  </details>
  <details>
  <summary><h3>D. Identitas Ukuran dan Derajat pada Komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran dan derajat suatu graf sederhana dengan ukuran dan derajat komplemennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung |E(G-bar)| dan deg_{G-bar}(v) langsung secara aljabar tanpa harus menggambar ulang komplemen.</p>
  <h4>Poin bahasan</h4><p>Identitas ukuran: |E(G)| + |E(G-bar)| = n(n - 1)/2. Identitas derajat: deg_G(v) + deg_{G-bar}(v) = n - 1. Contoh ekstrem: komplemen K_n adalah graf kosong-sisi N_n. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana G berorde n, berlaku: (1) deg_{G-bar}(v) = (n - 1) - deg_G(v) untuk setiap v di V; (2) |E(G-bar)| = n(n - 1)/2 - |E(G)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung cepat: (1) hitung n = |V| dan m = |E(G)|; (2) hitung |E(G-bar)| = C(n, 2) - m; (3) hitung setiap derajat komplemen dengan mengurangkan deg_G(v) dari n - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G berorde n = 6 memiliki 8 sisi dan barisan derajat (4, 3, 3, 2, 2, 2). Maka komplemen G-bar memiliki |E(G-bar)| = 15 - 8 = 7 sisi, dan derajat tiap simpul menjadi (5-4, 5-3, 5-3, 5-2, 5-2, 5-2) = (1, 2, 2, 3, 3, 3), terurut (3, 3, 3, 2, 2, 1). Cek jumlah = 14 = 2×7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema graf komplemen-diri secara umum (n kongruen 0 atau 1 mod 4 hanya disinggung sebagai catatan opsional).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan barisan derajat Bab 2 dengan rumus sisi lengkap Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan derajat dari n alih-alih n - 1 ketika menghitung derajat simpul pada graf komplemen.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Istilah: Klik dan Himpunan Bebas (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan istilah klik dan himpunan bebas sebagai subgraf terinduksi khusus dari K_k dan N_k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali klik dan himpunan bebas pada graf kecil serta melihat hubungan keduanya lewat komplemen graf.</p>
  <h4>Poin bahasan</h4><p>Klik adalah himpunan simpul yang saling bertetangga berpasangan; himpunan bebas (independent set) adalah himpunan simpul yang tidak memiliki sisi di antara sesamanya. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>S subset V disebut klik di G jika subgraf terinduksi G[S] adalah graf lengkap. S disebut himpunan bebas di G jika subgraf terinduksi G[S] adalah graf kosong-sisi (tanpa sisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengenalan: (1) pilih subset S; (2) bentuk G[S]; (3) jika semua pasangan di S terhubung, S klik; jika tidak ada sisi sama sekali di S, S himpunan bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus C4 (1-2-3-4-1), {1, 3} dan {2, 4} adalah himpunan bebas berukuran 2, dan tidak ada klik berukuran 3 (segitiga). Pada komplemennya (dua sisi terpisah {1, 3} dan {2, 4}), {1, 3} dan {2, 4} berubah menjadi klik berukuran 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengenalkan definisi; masalah pencarian klik maksimum dan himpunan bebas maksimum menjadi topik algoritmik Buku 28–35.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kegunaan nyata konsep subgraf terinduksi dan komplemen dalam satu contoh.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan klik dengan komponen terhubung penuh (padahal segitiga di dalam graf 5 simpul tetap disebut klik berukuran 3).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Jalan, Lintasan, dan Siklus Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan empat istilah navigasi di dalam graf: jalan (walk), jejak (trail), lintasan (path), dan siklus (cycle), beserta cara menghitung panjangnya.</p>
  <details>
  <summary><h3>A. Jalan (Walk), Jejak (Trail), dan Lintasan (Path)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun hierarki ketat dari urutan simpul dan sisi yang paling bebas hingga paling terbatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan walk (boleh ulang simpul dan sisi), trail (tanpa ulang sisi), dan path (tanpa ulang simpul maupun sisi) dari sebuah urutan simpul.</p>
  <h4>Poin bahasan</h4><p>Definisi berurutan: walk = barisan v0, e1, v1, ..., ek, vk; trail = walk tanpa sisi berulang; path = trail tanpa simpul berulang. Panjang = banyaknya sisi k, bukan banyaknya simpul k+1. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana, sebuah jalan sepanjang k dapat ditulis sebagai urutan k+1 simpul (v0, v1, ..., vk) dengan {v_{i-1}, v_i} di E. Panjang jalan adalah k (banyaknya sisi yang dilalui).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi urutan simpul: (1) cek setiap pasangan berturutan benar-benar merupakan sisi di E; (2) cek apakah ada sisi yang dipakai lebih dari sekali (jika ada, hanya walk); (3) jika tidak ada sisi berulang, cek apakah ada simpul yang berulang (jika tidak, path; jika ada, trail).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dengan sisi {1,2}, {2,3}, {3,4}, {2,4}: urutan 1-2-3-4-2-1 memiliki sisi {1,2} dua kali (walk saja, panjang 5). Urutan 1-2-3-4-2 tidak mengulang sisi tetapi mengulang simpul 2 (trail, panjang 4). Urutan 1-2-3-4 tidak mengulang simpul maupun sisi (path, panjang 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema Euler maupun Hamilton (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat utama bagi definisi siklus pada Subbab 10B dan latihan pembacaan lintasan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang lintasan 1-2-3-4 sebagai 4 (jumlah simpul), padahal panjangnya adalah 3 (jumlah sisi).</p>
  </details>
  <details>
  <summary><h3>B. Siklus Sederhana (Cycle) dan Sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rute tertutup yang kembali ke titik awal tanpa mengulang sisi maupun simpul tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan jalan tertutup, sirkuit (trail tertutup), dan siklus sederhana (cycle) serta mengetahui panjang minimum siklus pada graf sederhana.</p>
  <h4>Poin bahasan</h4><p>Jalan tertutup (v0 = vk). Sirkuit = trail tertutup dengan panjang minimal 1. Siklus sederhana = walk tertutup dengan panjang minimal 3 pada graf sederhana di mana satu-satunya simpul berulang adalah v0 = vk. Sumber: Diestel, 2017; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus C_n (n tidak kurang dari 3) adalah graf sederhana (atau subgraf) dengan n simpul dan n sisi yang membentuk lintasan tertutup tanpa pengulangan simpul antara. Panjang siklus adalah n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji siklus sederhana: (1) pastikan simpul awal sama dengan simpul akhir; (2) pastikan panjang minimal 3 untuk graf sederhana; (3) pastikan tidak ada simpul lain yang muncul dua kali di bagian tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf persegi 1-2-3-4-1 dengan diagonal 1-3: urutan 1-2-3-1 adalah siklus panjang 3 (segitiga); urutan 1-2-3-4-1 adalah siklus panjang 4. Sementara urutan 1-2-1 bukanlah siklus pada graf sederhana karena mengulang sisi {1, 2}.</p>
  <h4>Batas Cakupan</h4><p>Pada multigraf, dua sisi sejajar dapat membentuk siklus panjang 2 dan pada pseudograf sebuah gelang membentuk siklus panjang 1; hal ini dicatat sebagai pengecualian.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman mengapa siklus ganjil merusak sifat bipartit pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menulis bolak-balik di atas satu sisi (u-v-u) sebagai siklus panjang 2 pada graf sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Jarak Antarsimpul dan Diameter (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kedekatan dua simpul melalui panjang lintasan terpendek yang menghubungkan keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jarak d(u, v) pada graf tak berbobot kecil dan menyebutkan apakah dua simpul tidak terhubung (jarak tak hingga).</p>
  <h4>Poin bahasan</h4><p>Definisi jarak d(u, v) sebagai panjang lintasan terpendek antara u dan v; d(u, u) = 0; jika tidak ada lintasan, d(u, v) = tak hingga. Definisi singkat diameter graf sebagai jarak maksimum antar pasangan simpul. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf tak berarah G, jarak d(u, v) adalah panjang minimum dari lintasan yang menghubungkan u dan v. Diameter diam(G) = max d(u, v) atas semua pasangan u, v di V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mencari jarak pada graf kecil: (1) cari apakah u bertetangga langsung dengan v (jika ya, d = 1); (2) jika tidak, periksa rute lewat 1 simpul tengah (d = 2), lalu 2 simpul tengah (d = 3), dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan P5 (1-2-3-4-5): d(1, 2) = 1, d(1, 3) = 2, d(1, 5) = 4. Pasangan terjauh adalah (1, 5) sehingga diam(P5) = 4. Pada graf lengkap K_n (n minimal 2), setiap pasang simpul berbeda berjarak 1 sehingga diam(K_n) = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma BFS maupun Floyd-Warshall untuk mencari jarak pada graf besar (milik Buku 28–31).</p>
  <h4>Keterkaitan</h4><p>Membedakan jarak topologis (jumlah sisi) pada Bab 10 ini dari jarak berbobot (jumlah km/biaya) pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengambil panjang jalan memutar (bukan lintasan terpendek) sebagai nilai d(u, v).</p>
  </details>
  <details>
  <summary><h3>D. Lintasan dan Siklus pada Graf Berarah</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan definisi jalan, lintasan, dan siklus agar selalu mengikuti arah anak panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa validitas lintasan berarah dan siklus berarah serta membedakannya dari lintasan pada graf pendasar.</p>
  <h4>Poin bahasan</h4><p>Pada digraf, urutan (v0, v1, ..., vk) sah hanya jika setiap pasangan berurutan (v_{i-1}, v_i) adalah busur searah di A. Pada digraf sederhana, siklus berarah terpendek bisa memiliki panjang 2 (v0 ke v1 ke v0). Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan berarah dari u ke v mengharuskan seluruh busur sepanjang urutan menghadap dari simpul sebelumnya ke simpul berikutnya. Siklus berarah kembali ke simpul asal dengan arah konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi pada digraf: (1) periksa setiap transisi v_i ke v_{i+1} ada dalam himpunan busur A; (2) tolak langkah yang melawan arah panah; (3) klasifikasikan apakah mengulang sisi/simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Digraf memiliki busur A = {(1, 2), (2, 3), (3, 1), (2, 1)}. Urutan 1-2-3-1 adalah siklus berarah panjang 3. Urutan 1-2-1 adalah siklus berarah panjang 2 (karena (1, 2) dan (2, 1) adalah dua busur berbeda). Urutan 1-3-2 tidak sah karena tidak ada busur (1, 3) maupun (3, 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma deteksi siklus DFS atau komponen terhubung kuat (milik Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep arah Bab 5 dengan kosakata navigasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melawan arah panah saat membaca siklus pada digraf sehingga salah menyimpulkan sebuah segitiga sebagai siklus berarah.</p>
  </details>
  <details>
  <summary><h3>E. Graf Terhubung Sederhana dan Komponen (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan keberadaan lintasan untuk membagi graf ke dalam satu atau beberapa potongan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah graf kecil bersifat terhubung (connected) dan menghitung banyaknya komponen terhubung (connected components).</p>
  <h4>Poin bahasan</h4><p>Definisi terhubung: setiap pasang simpul u, v memiliki minimal satu lintasan penghubung. Graf tak terhubung terpecah menjadi beberapa komponen maksimal yang saling lepas. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf G disebut terhubung jika untuk setiap dua simpul berbeda u, v di V terdapat lintasan dari u ke v. Komponen terhubung adalah subgraf terhubung maksimal dari G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung komponen: (1) pilih satu simpul yang belum dikunjungi, tandai semua simpul yang terjangkau lewat lintasan sebagai Komponen 1; (2) jika masih ada simpul belum bertanda, ulangi untuk Komponen 2, dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan V = {1, 2, 3, 4, 5, 6} dan E = {{1, 2}, {2, 3}, {4, 5}} memiliki 3 komponen terhubung: {1, 2, 3}, {4, 5}, dan simpul terisolasi {6}.</p>
  <h4>Batas Cakupan</h4><p>Konektivitas simpul/sisi tingkat lanjut (cut-vertex, bridge, k-connectivity) menjadi milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk menghindari jebakan saat mencari diameter atau menguji sifat bipartit pada graf tak terhubung.</p>
  <h4>Kesalahan umum</h4><p>Melupakan simpul terisolasi sehingga menghitung jumlah komponen menjadi 2, bukan 3.</p>
  </details>
  <details>
  <summary><h3>F. Latihan Membedakan Jalan, Jejak, Lintasan, dan Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketelitian pembaca mengklasifikasikan 4 urutan simpul berbeda pada satu graf acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi jenis navigasi (tidak sah, walk, trail, path, sirkuit, atau siklus) beserta panjang sisinya.</p>
  <h4>Poin bahasan</h4><p>Latihan pencocokan definisi secara ketat pada graf 'amplop tanpa tutup' (persegi dengan 1 diagonal dan 1 ekor). Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap urutan yang mengandung pasangan simpul tak bertetangga diklasifikasikan sebagai 'bukan jalan (tidak sah)'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) uji semua sisi berturutan; (2) catat panjang k = jumlah simpul - 1; (3) periksa pengulangan sisi dan pengulangan simpul; (4) cek apakah tertutup (awal = akhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf V = {a, b, c, d, e} dan E = {{a,b},{b,c},{c,d},{d,a},{a,c},{c,e}}: (1) a-b-c-e adalah path panjang 3; (2) a-b-c-d-a adalah siklus panjang 4; (3) e-c-a-b-c-d adalah trail panjang 5 (simpul c diulang, sisi berbeda semua); (4) a-b-e tidak sah karena {b, e} bukan sisi.</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung jumlah total lintasan menggunakan metode aljabar matriks A^k (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok sifat struktural dasar sebelum masuk ke graf teratur pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa apakah setiap langkah benar-benar memiliki sisi penghubung sebelum mengklasifikasikannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Graf Teratur (Regular Graph)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah graf k-teratur (k-regular) di mana setiap simpul memiliki derajat sama persis k, termasuk rumus ukuran dan contoh graf kubus.</p>
  <details>
  <summary><h3>A. Definisi Graf k-Teratur dan Rumus Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan keteraturan derajat dan menurunkan syarat paritas untuk keberadaan graf k-teratur berorde n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu graf bersifat k-teratur, menghitung |E| = nk/2, dan menolak pasangan (n, k) yang mustahil.</p>
  <h4>Poin bahasan</h4><p>Definisi k-regular: deg(v) = k untuk setiap v di V (ekuivalen dengan δ(G) = Δ(G) = k). Dari Lemma Jabat Tangan, n × k harus genap dan k paling banyak n - 1 untuk graf sederhana. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana G berorde n disebut k-teratur (k-regular) jika setiap simpulnya memiliki derajat k. Syarat perlu keberadaannya: 0 tidak melebihi k tidak melebihi n - 1, dan hasil kali n × k genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji keberadaan graf sederhana k-teratur berorde n: (1) pastikan k berada di antara 0 dan n - 1; (2) periksa apakah n × k genap; (3) jika kedua syarat terpenuhi, hitung |E| = nk/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dapatkah ada graf sederhana 3-teratur dengan 5 simpul? Karena n × k = 5 × 3 = 15 (ganjil), mustahil ada. Sebaliknya, graf 3-teratur (disebut graf kubik) dengan 6 simpul mungkin ada, dengan |E| = 6 × 3 / 2 = 9 sisi (contoh: K_{3,3} atau prisma segitiga).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema konstruksi sirkulan umum untuk semua (n, k) yang layak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep δ(G) dan Δ(G) dari Bab 2 dengan Lemma Jabat Tangan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa syarat bahwa n dan k tidak boleh sama-sama ganjil.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Graf Kubus (Hypercube Q3) dan Prisma</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari graf kubus Q3 sebagai contoh klasik graf 3-teratur yang terkenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung orde, ukuran, dan derajat graf kubus Q2, Q3, serta memperluas pola ke Q_d berorde 2^d.</p>
  <h4>Poin bahasan</h4><p>Graf kubus Q_d: simpul berupa string biner panjang d; dua simpul bertetangga jika berbeda tepat 1 bit. Sifat: orde 2^d, d-teratur, ukuran d × 2^{d-1}, serta bersifat bipartit (paritas jumlah angka 1). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf hiperkubus Q_d memiliki |V| = 2^d, setiap simpul berderajat d (sehingga d-teratur), dan |E| = d × 2^{d-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung Q_d: (1) hitung orde = 2^d; (2) derajat tiap simpul = d; (3) kalikan orde × derajat lalu bagi 2 untuk memperoleh |E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Q1 (garis): 2 simpul, 1 sisi, 1-teratur. Q2 (persegi C4): 4 simpul, 4 sisi, 2-teratur. Q3 (kubus biasa): 8 simpul, 12 sisi, 3-teratur. Q4 (hiperkubus 4D): 16 simpul, 32 sisi, 4-teratur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan kode Gray atau arsitektur paralel hiperkubus secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keterkaitan graf teratur dengan graf bipartit Bab 8 (semua Q_d bersifat bipartit).</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah sisi Q3 sebagai 8 (tertukar dengan jumlah simpul atau jumlah sisi alas+tutup).</p>
  </details>
  <details>
  <summary><h3>C. Keluarga Graf Teratur yang Sudah Dikenal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bahwa banyak graf khusus dari bab sebelumnya merupakan kasus istimewa graf k-teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan nilai keteraturan k dari graf kosong-sisi N_n, siklus C_n, graf lengkap K_n, dan graf bipartit seimbang K_{m,m}.</p>
  <h4>Poin bahasan</h4><p>N_n adalah 0-teratur; pasangan terpisah mK2 adalah 1-teratur; C_n adalah 2-teratur; K_{m,m} adalah m-teratur; K_n adalah (n-1)-teratur. Graf Petersen (10 simpul, 15 sisi, 3-teratur) sebagai pengenalan visual. Sumber: Bondy &amp; Murty, 1976; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu graf sederhana yang semua komponennya adalah siklus C_i (i minimal 3) selalu merupakan graf 2-teratur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi keteraturan keluarga: (1) tulis orde n dan derajat tiap simpul; (2) pastikan semua derajat sama k; (3) cocokan |E| dengan nk/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6: N6 (0-teratur, 0 sisi); 3K2 (1-teratur, 3 sisi); C6 atau dua segitiga terpisah 2K3 (2-teratur, 6 sisi); K_{3,3} (3-teratur, 9 sisi); oktahedron (4-teratur, 12 sisi); K6 (5-teratur, 15 sisi).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengenalkan graf Petersen sebagai contoh 3-teratur; sifat non-Hamilton atau kromatiknya milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali graf dari Bab 1, 7, 8, dan 10 ke dalam satu taksonomi keteraturan derajat.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan setiap graf 2-teratur pasti berupa satu siklus tunggal C_n (padahal boleh berupa gabungan beberapa siklus terpisah seperti 2K3).</p>
  </details>
  <details>
  <summary><h3>D. Komplemen Graf Teratur</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara singkat bahwa komplemen dari graf k-teratur selalu tetap teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung derajat dan ukuran komplemen dari graf k-teratur berorde n tanpa menggambarnya.</p>
  <h4>Poin bahasan</h4><p>Dari rumus deg_{G-bar}(v) = (n - 1) - deg_G(v), jika semua deg_G(v) = k, maka semua deg_{G-bar}(v) = n - 1 - k. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G adalah graf sederhana k-teratur berorde n, maka komplemennya G-bar adalah graf sederhana (n - 1 - k)-teratur berorde n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan sifat komplemen: (1) hitung k' = n - 1 - k; (2) hitung ukuran |E(G-bar)| = n × k' / 2; (3) periksa jumlah |E(G)| + |E(G-bar)| = n(n - 1)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf siklus C5 berorde 5 bersifat 2-teratur (5 sisi). Komplemennya bersifat (5 - 1 - 2) = 2-teratur dengan 5 × 2 / 2 = 5 sisi (juga berupa C5). Untuk kubus Q3 (n=8, k=3, 12 sisi), komplemennya 4-teratur dengan 8 × 4 / 2 = 16 sisi (total 12 + 16 = 28 = C(8,2)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf teratur kuat (strongly regular graphs).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung identitas komplemen Bab 9 pada kelas graf teratur.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi 1 sehingga menyebut komplemen 3-teratur berorde 8 sebagai 5-teratur alih-alih 4-teratur.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Cepat dan Ringkasan Sifat</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan definisi keteraturan, jumlah sisi, dan komplemen pada soal-soal verifikasi singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa klaim keteraturan beberapa graf dari barisan derajat dan menentukan apakah graf tersebut kubik atau bukan.</p>
  <h4>Poin bahasan</h4><p>Latihan membaca barisan derajat konstan vs tak konstan, mengenali istilah 'graf kubik' (3-teratur), dan menghitung |E| serta |E(G-bar)|. Sumber: Diestel, 2017; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah 'graf kubik' merujuk pada graf 3-teratur (setiap simpul berderajat 3), bukan hanya pada graf kubus Q3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) cek barisan derajat apakah seluruh sukunya bernilai sama k; (2) pastikan nk genap; (3) hitung |E| = nk/2 dan |E(G-bar)| = n(n-1-k)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (3, 3, 3, 3, 3, 3) adalah graf kubik berorde 6 dengan |E| = 9; komplemennya 2-teratur dengan 6 sisi. Barisan (3, 3, 3, 3, 2) bukan graf teratur karena ada nilai 2 di antara nilai 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi matriks ketetanggaan graf teratur (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok teori &amp; keluarga graf Bab 1–11 sebelum memasuki klinik kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira istilah 'graf kubik' berarti graf tersebut wajib berbentuk kubus 8 simpul Q3 (padahal K4 dan K_{3,3} juga graf kubik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Terminologi dan Klinik Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kekeliruan paling sering dalam definisi dan hitungan dasar graf dengan format perbandingan 'salah vs benar' yang langsung bisa dipakai sebagai daftar periksa.</p>
  <details>
  <summary><h3>A. Tertukar Sisi-Simpul serta Bertetangga-Bersisian</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan kosakata paling dasar yang membuat pembacaan soal dan bukti menjadi rancu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki kalimat definisi yang salah pakai istilah simpul, sisi, bertetangga, dan bersisian.</p>
  <h4>Poin bahasan</h4><p>Pasangan salah-kaprah: 'simpul u bersisian dengan simpul v' (salah) vs 'bertetangga' (benar); 'sisi e bertetangga dengan simpul u' (salah) vs 'bersisian' (benar); menulis 'graf berorde 5' untuk graf dengan 5 sisi (salah, orde = |V|, ukuran = |E|). Sumber: Bondy &amp; Murty, 1976; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Bertetangga menghubungkan dua objek sejenis (simpul-simpul atau sisi-sisi). Bersisian menghubungkan dua objek berbeda jenis (simpul-sisi). Orde = |V|; ukuran = |E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit kalimat: (1) identifikasi dua objek yang disebut; (2) jika sama jenis, gunakan 'bertetangga'; jika beda jenis, gunakan 'bersisian'; (3) periksa orde merujuk ke |V| dan ukuran merujuk ke |E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan keliru: 'Graf G berorde 6 dan bersisian antara A dan B.' Jika yang dimaksud ada 4 simpul dan 6 sisi serta A dan B terhubung langsung, perbaikan bakunya: 'Graf G berorde 4 dan berukuran 6, dengan simpul A dan B saling bertetangga.'</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas padanan istilah bahasa Inggris di luar kosakata inti Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar koreksi bagi seluruh istilah dari Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'panjang graf' ketika maksud sebenarnya adalah ukuran |E| atau diameter diam(G).</p>
  </details>
  <details>
  <summary><h3>B. Salah Menghitung Derajat dan Lupa Simpul Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kesalahan pencacahan derajat saat satu simpul dilewati atau satu sisi terhitung dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan baris pertama yang salah pada sebuah tabel derajat dengan memakai Lemma Jabat Tangan.</p>
  <h4>Poin bahasan</h4><p>Dua sumber galat utama: (1) lupa mencantumkan simpul berderajat 0 saat menghitung |V| dan δ(G); (2) menghitung sisi {u, v} hanya di deg(u) tetapi lupa di deg(v). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji silang wajib: jumlah seluruh baris pada tabel derajat harus persis sama dengan 2|E|, dan jumlah baris tabel harus sama dengan |V|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah melacak galat tabel derajat: (1) cocokkan banyak baris dengan |V|; (2) bandingkan jumlah derajat dengan 2|E|; (3) jika selisihnya 1, curigai satu ujung sisi terlewat; jika selisihnya 2, curigai satu sisi atau gelang terlewat seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf memiliki V = {1, 2, 3, 4, 5} dan E = {{1, 2}, {2, 3}, {3, 4}}. Pengerjaan salah mencatat derajat 1, 2, 2, 0 (lupa simpul 5 dan salah hitung deg(4)=0). Pengerjaan benar mencatat deg(1)=1, deg(2)=2, deg(3)=2, deg(4)=1, deg(5)=0; jumlah = 6 = 2×3.</p>
  <h4>Batas Cakupan</h4><p>Khusus membahas galat pencacahan manual; verifikasi otomatis lewat baris matriks ketetanggaan milik Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Lemma Jabat Tangan Bab 3 sebagai alat pendeteksi kesalahan praktis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tabel sudah benar jika jumlah derajatnya kebetulan genap meski belum sama dengan 2|E|.</p>
  </details>
  <details>
  <summary><h3>C. Lupa Gelang Bernilai 2 dan Sisi Ganda Terhapus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengurangan ukuran dan derajat secara tidak sah pada multigraf serta pseudograf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi perhitungan derajat yang menghitung gelang bernilai 1 dan menghitung sisi ganda sebagai 1 sisi.</p>
  <h4>Poin bahasan</h4><p>Mengapa gelang bernilai 2: bayangkan ujung panah keluar dan masuk ke simpul yang sama. Mengapa sisi ganda harus diberi label e1, e2 agar tidak tertelan notasi himpunan {u, v}. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pseudograf, deg(v) = (cacah sisi biasa bersisian v) + 2 × (cacah gelang di v). Pada multigraf, dua sisi berbeda dengan ujung sama tetap dihitung 2 pada |E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) lingkari semua gelang pada diagram; (2) hitung masing-masing gelang sebesar 2; (3) beri label terpisah e1, e2, ... pada semua sisi sejajar sebelum menjumlahkan |E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Simpul A memiliki 1 gelang dan 2 sisi sejajar ke simpul B. Hitungan salah: |E| = 2, deg(A) = 2, deg(B) = 1 (jumlah 3, ganjil!). Hitungan benar: |E| = 3, deg(A) = 4, deg(B) = 2 (jumlah 6 = 2×3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengubahan multigraf menjadi graf sederhana dalam konteks pemrosesan data komputasi.</p>
  <h4>Keterkaitan</h4><p>Mengulang poin krusial Bab 4 dalam format diagnostik kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan notasi himpunan E = {{A, B}, {A, B}} yang secara matematika otomatis menciut menjadi {{A, B}}.</p>
  </details>
  <details>
  <summary><h3>D. Salah Panjang Lintasan dan Siklus</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kecenderungan menghitung jumlah titik alih-alih jumlah sisi pada panjang jalan, lintasan, dan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi klaim panjang lintasan/siklus dan memastikan aturan tidak mengulang simpul terpenuhi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan k sisi vs k+1 simpul pada lintasan P_{k+1}. Kekeliruan menyebut lintasan tertutup u-v-u sebagai siklus di graf sederhana. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah lintasan ditulis dengan t simpul, maka panjang lintasan tersebut adalah t - 1. Jika sebuah siklus C_m ditulis dengan m + 1 simpul (ujung awal diulang di akhir), maka panjang siklusnya adalah m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) hitung banyaknya tanda hubung (-) atau panah (→) di antara simpul; (2) angka itulah panjang jalannya; (3) pastikan tidak ada simpul tengah yang berulang sebelum menyebutnya path atau siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan 1-2-3-4-5 memuat 5 simpul tetapi hanya 4 tanda hubung, sehingga panjangnya 4 (bukan 5). Urutan 1-2-3-1 memuat 4 tulisan simpul tetapi hanya 3 sisi, sehingga merupakan siklus panjang 3 (segitiga C3).</p>
  <h4>Batas Cakupan</h4><p>Catatan konvensi: beberapa penulis menyebut lintasan 4 simpul sebagai P4 (panjang 3); selalu perjelas apakah indeks merujuk jumlah simpul atau panjang.</p>
  <h4>Keterkaitan</h4><p>Menguatkan definisi navigasi Bab 10 agar bebas galat pada latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'panjang siklus 1-2-3-1 adalah 4' karena menghitung simbol '1' dua kali.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Diagnostik 7 Poin Sebelum Finalisasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh pencegahan kesalahan Buku 17 ke dalam satu prosedur pemeriksaan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit 7 poin terhadap setiap jawaban soal definisi dan terminologi graf.</p>
  <h4>Poin bahasan</h4><p>Tujuh poin cek: (1) kelas graf dinyatakan; (2) V mencakup simpul terisolasi; (3) pasangan tak terurut vs terurut benar; (4) gelang=2 &amp; sisi ganda terpisah; (5) jumlah deg = 2|E| (atau deg- = deg+ = |A|); (6) batas sederhana deg tidak lebih dari n-1 &amp; |E| tidak lebih dari C(n,2); (7) panjang dihitung dari jumlah sisi. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit mandiri 7 poin menjamin konsistensi antara diagram, notasi himpunan, tabel derajat, dan pernyataan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaksanaan: kerjakan cek 1 hingga 7 secara berurutan pada lembar jawaban dan perbaiki langsung jika ada satu poin bertanda 'tidak'.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan pada satu soal campuran: ditemukan graf berarah 4 simpul dengan 5 busur, tetapi siswa menulis jumlah deg- = 10. Cek poin 5 langsung menangkap galat: seharusnya jumlah deg- = jumlah deg+ = |A| = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit penulisan matriks ketetanggaan (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari bab teori (Bab 1–12) menuju bab latihan terbimbing dan pemodelan (Bab 13–18).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan batas atas derajat n - 1 pada graf sederhana sehingga kesalahan berlanjut ke analisis berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Membaca Graf dari Diagram dan Notasi</h2></summary>
<p><strong>Catatan:</strong> Bab latihan terbimbing untuk menguasai keterampilan mengekstrak derajat, lintasan, siklus, dan komponen dari beragam diagram graf.</p>
  <details>
  <summary><h3>A. Soal Derajat dan Lingkungan Simpul</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menghitung N(v), deg(v), δ(G), Δ(G), dan barisan derajat dari graf berorde 6 hingga 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel derajat lengkap beserta N(v) dan memverifikasi hasilnya dengan Lemma Jabat Tangan.</p>
  <h4>Poin bahasan</h4><p>Set latihan terstruktur pada graf tak berarah sederhana yang memuat simpul anting, simpul pusat berderajat tinggi, dan satu simpul terisolasi. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jawaban soal derajat wajib mencantumkan: N(v), deg(v), δ(G), Δ(G), barisan derajat tak naik, dan cek jumlah = 2|E|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) tandai simpul satu per satu; (2) catat semua tetangga langsung; (3) jumlahkan derajat dan bandingkan dengan 2|E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G1: V = {A, B, C, D, E, F}, E = {{A, B}, {A, C}, {B, C}, {C, D}, {D, E}}. Hasil: N(C) = {A, B, D}, deg(A)=2, deg(B)=2, deg(C)=3, deg(D)=2, deg(E)=1, deg(F)=0. Barisan derajat (3, 2, 2, 2, 1, 0), δ=0, Δ=3, jumlah = 10 = 2×5.</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta representasi matriks ketetanggaan (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menerapkan kosakata Bab 2 dan verifikasi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan simpul F yang tidak terhubung garis sehingga menulis |V| = 5 dan δ = 1.</p>
  </details>
  <details>
  <summary><h3>B. Soal Lintasan, Siklus, dan Jarak</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketepatan identifikasi jalan, jejak, lintasan, siklus terpendek, dan jarak antarsimpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jenis 4 urutan simpul serta mencari jarak d(u, v) dan panjang siklus terpendek (girth) pada graf kecil.</p>
  <h4>Poin bahasan</h4><p>Latihan membaca rute pada graf yang memiliki segitiga dan segiempat bersisian. Pengenalan singkat istilah girth (panjang siklus terpendek). Sumber: Diestel, 2017; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang siklus terpendek (girth) g(G) pada graf sederhana yang memuat siklus adalah panjang minimum di antara seluruh siklusnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) uji keberadaan setiap sisi berturutan; (2) periksa pengulangan sisi/simpul; (3) cari rute terpendek dengan memeriksa panjang 1, lalu 2, lalu 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf G1 di Subbab 13A: siklus satu-satunya adalah A-B-C-A (panjang 3, sehingga girth = 3). Jarak d(A, E) = 3 (melalui A-C-D-E). Jarak d(A, F) = tak hingga karena F berada pada komponen berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pencarian jarak pada graf besar.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 10 pada graf contoh yang sama dengan Subbab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menjawab d(A, E) = 4 dengan mengambil rute memutar A-B-C-D-E alih-alih A-C-D-E.</p>
  </details>
  <details>
  <summary><h3>C. Soal Campuran: Multigraf dan Digraf</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca berpindah konteks dengan lancar antara graf tak berarah bergelang/ganda dan graf berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan kelas graf, menghitung deg/deg-/deg+, dan memverifikasi identitas jumlah masing-masing.</p>
  <h4>Poin bahasan</h4><p>Dua soal berdampingan: satu pseudograf 4 simpul dengan 1 gelang dan 2 sisi ganda, satu digraf 4 simpul dengan busur anti-paralel. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pseudograf berlaku jumlah deg(v) = 2|E|; pada digraf berlaku jumlah deg-(v) = jumlah deg+(v) = |A|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) identifikasi apakah graf berarah atau tak berarah; (2) hitung derajat sesuai aturan kelas graf; (3) lakukan cek silang terhadap ukuran |E| atau |A|.</p>
  <h4>Contoh &amp; latihan</h4><p>Digraf D1: V = {1, 2, 3, 4}, A = {(1,2), (2,1), (2,3), (3,4), (4,2)}. Hasil: 1 (deg-=1, deg+=1), 2 (deg-=2, deg+=2), 3 (deg-=1, deg+=1), 4 (deg-=1, deg+=1). Jumlah deg- = 5 = jumlah deg+ = |A|. Siklus terpendek: 1-2-1 (panjang 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas keterhubungan kuat (milik Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan Bab 4 dan Bab 5 dalam satu sesi latihan.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus 2|A| untuk jumlah deg- pada digraf D1.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan Lengkap dan Rubrik Skor Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kunci langkah demi langkah serta kriteria penilaian mandiri agar pembaca dapat mengukur kesiapannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai sendiri ketepatan jawaban pada Subbab 13A–C menggunakan rubrik 4 kriteria.</p>
  <h4>Poin bahasan</h4><p>Rubrik mandiri: (1) ketepatan |V| dan |E|/|A|, (2) ketepatan tabel derajat, (3) ketepatan klasifikasi jalan/lintasan/siklus, (4) keberadaan cek silang Lemma Jabat Tangan. Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor sempurna (100%) tercapai bila tidak hanya jawaban akhir benar, tetapi setiap klaim disertai verifikasi ukuran dan batas derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: cocokkan tiap poin pengerjaan dengan rubrik; ulangi satu subbab spesifik jika ada kesalahan di kriteria tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada Subbab 13A seorang siswa menulis N(C) = {A, B, D}, deg(C)=3, dan jumlah derajat = 10, ia mendapat skor penuh. Jika lupa simpul F tetapi tetap menulis jumlah = 10, kurangi skor pada kriteria (1) dan (2).</p>
  <h4>Batas Cakupan</h4><p>Rubrik hanya untuk evaluasi mandiri terminologi dasar Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari latihan membaca (Bab 13) ke latihan menggambar (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan angka akhir tanpa memeriksa apakah alasan dan batas cakupannya tepat.</p>
  </details>
  <details>
  <summary><h3>E. Variasi Latihan: Graf dari Gambar Tak Simetris</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketahanan membaca graf yang sengaja digambar menyilang agar pembaca tidak tertipu estetika visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa dua gambar berbeda dari graf yang sama memiliki himpunan sisi dan barisan derajat identik.</p>
  <h4>Poin bahasan</h4><p>Dua penggambaran graf K4 (bujur sangkar bersilang vs segitiga dengan titik pusat). Verifikasi daftar 6 sisi dan barisan derajat (3, 3, 3, 3). Sumber: Trudeau, 1994; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berlabel identik ditentukan oleh kesamaan himpunan V dan E, bukan oleh kemiripan bentuk geometris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) ekstrak himpunan sisi E dari gambar pertama; (2) ekstrak E dari gambar kedua; (3) bandingkan pasangan demi pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gambar 1: persegi 1-2-3-4-1 dengan diagonal 1-3 dan 2-4. Gambar 2: segitiga luar 1-2-3 dengan titik 4 di dalam terhubung ke 1, 2, dan 3. Keduanya memiliki E = {{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}}, sama-sama K4.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk graf berlabel; uji isomorfisme graf tak berlabel milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menguatkan prinsip invariansi diagram dari Subbab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung perpotongan diagonal 1-3 dan 2-4 pada Gambar 1 sebagai simpul ke-5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Menggambar Graf dari Data dan Derajat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah keterampilan dari membaca menjadi membangun/menggambar graf yang memenuhi deskripsi data atau barisan derajat tertentu.</p>
  <details>
  <summary><h3>A. Menggambar Graf dari Daftar Pasangan Sisi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data mentah {V, E} menjadi diagram rapi dengan persilangan sisi seminimal mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar graf sederhana maupun digraf dari daftar pasangan dengan memastikan tidak ada sisi hilang atau bertambah.</p>
  <h4>Poin bahasan</h4><p>Penataan simpul secara melingkar (cocok untuk graf padat) atau dua kolom (cocok untuk graf bipartit). Pengecekan ulang satu per satu terhadap daftar E. Sumber: Trudeau, 1994; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah gambar graf dinyatakan sah terhadap spesifikasi (V, E) jika tepat memiliki |V| simpul berlabel dan tepat memiliki |E| kurva yang sesuai dengan pasangan di E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah menggambar: (1) letakkan seluruh simpul V membentuk lingkaran atau dua kolom; (2) gambar sisi satu per satu sambil memberi tanda centang pada daftar E; (3) hitung ulang derajat tiap simpul di gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari V = {a, b, c, d, e} dan E = {{a,c},{a,d},{b,c},{b,e},{c,e}}, susun {a, b} di kiri dan {c, d, e} di kanan? Cek {c, e} ada di sisi kanan, sehingga bukan bipartit. Tata melingkar a-c-b-e-d-a memudahkan pembacaan tanpa persilangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma tata letak graf planar otomatis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan ekstraksi data Bab 1F dengan keterampilan konstruksi visual.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis tambahan yang tidak diminta atau melewatkan satu sisi ketika banyak garis saling silang.</p>
  </details>
  <details>
  <summary><h3>B. Menggambar Graf dari Barisan Derajat Grafis</h3></summary>
  <p><strong>Catatan:</strong> Membangun satu contoh graf sederhana yang memenuhi barisan derajat yang diberikan melalui pemasangan derajat terbesar terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi graf sederhana berorde 4 hingga 6 dari barisan derajat yang layak dan menunjukkan bahwa satu barisan kadang punya lebih dari satu wujud.</p>
  <h4>Poin bahasan</h4><p>Intuisi langkah demi langkah (versi manual Havel-Hakimi): sambungkan simpul berderajat terbesar d1 ke d1 simpul berikutnya yang memiliki sisa derajat terbesar. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi berhasil jika seluruh sisa derajat semua simpul tepat mencapai 0 tanpa ada gelang atau sisi ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi: (1) urutkan simpul beserta target derajatnya; (2) pilih simpul dengan kebutuhan terbesar d1 dan hubungkan ke d1 simpul lain berkebutuhan tertinggi; (3) kurangi kebutuhan simpul yang tersambung sebesar 1; (4) ulangi hingga semua nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Target barisan (3, 2, 2, 1, 0) berorde 5. Hubungkan v1 (butuh 3) ke v2, v3, v4. Sisa kebutuhan: v2=1, v3=1, v4=0, v5=0. Hubungkan v2 ke v3. Sisa semua 0. Hasil: segitiga {v1,v2,v3}, ekor {v1,v4}, dan simpul terisolasi v5. Cek derajat: (3, 2, 2, 1, 0).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal teorema Havel-Hakimi dan Erdős-Gallai menjadi milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan konstruktif bagi uji penolakan derajat di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan simpul berkebutuhan terbesar ke simpul yang memiliki sisa kebutuhan 0.</p>
  </details>
  <details>
  <summary><h3>C. Menggambar Graf dengan Syarat Khusus</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi graf yang harus memenuhi lebih dari satu atribut sekaligus (misalnya sederhana, bipartit, dan berderajat tertentu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang graf sederhana yang memenuhi gabungan syarat orde, ukuran, keteraturan, atau sifat bipartit.</p>
  <h4>Poin bahasan</h4><p>Contoh syarat gabungan: 'bipartit 2-teratur berorde 6' (wujud: C6), 'graf sederhana 5 simpul tepat 1 segitiga dan 4 sisi' (wujud: K3 dengan 1 sisi tambahan ke simpul ke-4 dan 1 simpul terisolasi), serta 'graf sederhana 4 simpul dengan 2 simpul ganjil'. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memenuhi beberapa syarat sekaligus, periksa kompatibilitas syarat terlebih dahulu sebelum mulai menggambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi bersyarat: (1) terjemahkan tiap kata kunci (sederhana, bipartit, teratur, jumlah sisi) menjadi batasan numerik; (2) mulai dari kerangka wajib (misalnya dua kolom untuk bipartit); (3) lengkapi sisi dan verifikasi semua syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Permintaan: 'Graf sederhana bipartit berorde 6 dengan setiap simpul berderajat 2.' Jumlah sisi = 6×2/2 = 6. Susun U = {1, 2, 3} dan W = {4, 5, 6}, lalu tarik sisi siklus 1-4-2-5-3-6-1 (yaitu C6). Semua syarat terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi graf ekstrem untuk batas Turán umum.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan Bab 7, 8, 10, dan 11 dalam tugas desain graf.</p>
  <h4>Kesalahan umum</h4><p>Menggambar 2K3 untuk syarat 'bipartit 2-teratur berorde 6' (keliru karena segitiga K3 bukan bipartit).</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan: Menangani Ketidaktunggalan Gambar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa satu barisan derajat atau satu daftar syarat dapat menghasilkan lebih dari satu graf yang benar-benar berbeda strukturnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan dua graf tak sama struktur yang tetap berbagi barisan derajat identik.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik barisan (2, 2, 2, 2, 2, 2) berorde 6: bisa berupa satu siklus tunggal C6 (terhubung) atau dua segitiga terpisah 2K3 (tak terhubung, punya siklus ganjil). Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan derajat tidak selalu menentukan graf secara unik (hingga isomorfisme).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mencari dua wujud berbeda: (1) buat wujud pertama yang terhubung; (2) coba pecah menjadi dua komponen lebih kecil dengan derajat tetap sama (atau ubah konfigurasi sisi tengah).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk barisan (2, 2, 2, 2, 2, 2): Graf A = C6 (1 komponen, girth 6, bipartit). Graf B = 2K3 (2 komponen, girth 3, bukan bipartit). Keduanya sama-sama memiliki barisan derajat (2,2,2,2,2,2) dan |E| = 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian formal non-isomorfisme (hanya memakai ciri jumlah komponen dan girth).</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pembaca agar tidak mengklaim 'satu-satunya graf yang benar' dari barisan derajat.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua graf dengan barisan derajat sama pasti identik strukturnya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Konstruksi Komplemen dan Subgraf</h3></summary>
  <p><strong>Catatan:</strong> Melatih menggambar komplemen G-bar serta subgraf terinduksi G[S] secara langsung dari graf yang baru dibangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan diagram H = G[S] dan diagram G-bar dari graf awal G berorde 5 dengan ketepatan 100%.</p>
  <h4>Poin bahasan</h4><p>Transisi konstruksi dari G ke G[S] (menghapus simpul di luar S beserta semua sisinya) dan dari G ke G-bar (membalik keberadaan setiap pasangan sisi berbeda). Sumber: Trudeau, 1994; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap pasangan dua simpul berbeda di V, sisi {u, v} muncul tepat di salah satu antara G dan G-bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) gambar G beserta label simpul; (2) salin hanya simpul S dan sisi di antara mereka untuk G[S]; (3) salin semua simpul V lalu gambar semua sisi yang tadinya tidak ada untuk G-bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G adalah siklus C5 (1-2-3-4-5-1). Subgraf terinduksi G[{1,2,3}] adalah lintasan P3 (sisi {1,2}, {2,3}). Komplemen G-bar memiliki sisi {{1,3}, {3,5}, {5,2}, {2,4}, {4,1}}, yang membentuk bintang lima sudut (juga berupa C5).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan graf sederhana berorde kecil.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali konsep Bab 9 secara visual dan praktis.</p>
  <h4>Kesalahan umum</h4><p>Menggambar sisi yang sudah ada di G ke dalam G-bar karena salah membaca pasangan simpul yang berseberangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal Cerita Jaringan Jalan dan Infrastruktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca memodelkan narasi kehidupan nyata tentang ruas jalan, jembatan, atau jalur distribusi menjadi graf beserta interpretasi derajat dan kesimpulannya.</p>
  <details>
  <summary><h3>A. Membaca Data Jalan Dua Arah dan Satu Arah</h3></summary>
  <p><strong>Catatan:</strong> Memilah informasi penting (persimpangan, ruas jalan, arah, jarak) dari narasi soal cerita dan membuang detail yang tidak relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu soal cerita jalan sebaiknya dimodelkan sebagai graf sederhana, multigraf, digraf, atau graf berbobot.</p>
  <h4>Poin bahasan</h4><p>Pembedaan kata kunci: 'jalan dua arah' (tak berarah), 'jalan satu arah' (berarah), 'dua rute alternatif paralel' (multigraf), 'jarak dalam km' (berbobot). Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan kelas graf harus diturunkan langsung dari bunyi kalimat narasi sebelum mulai menulis himpunan V dan E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi narasi: (1) garis bawahi semua nama lokasi/kota (calon V); (2) garis bawahi semua penghubung beserta atribut arah, paralel, dan bobot; (3) pilih kelas graf paling sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Narasi: 'Antara terminal T1 dan T2 terdapat dua rute bus berbeda (jalur tol 15 km dan jalur arteri 22 km); antara T2 dan T3 hanya ada satu jalan satu arah dari T2 ke T3 sejauh 10 km.' Model yang tepat adalah multigraf berarah/campuran berbobot (jika kedua rute dua arah, bagian T1-T2 tak berarah paralel; jika semua diberi arah, gunakan pasangan busur berlawanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan lampu lalu lintas atau kapasitas lajur.</p>
  <h4>Keterkaitan</h4><p>Menyatukan aturan pemilihan model dari Bab 1, 4, 5, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh soal cerita jalan masuk ke graf sederhana sehingga kehilangan informasi arah satu jalur atau rute alternatif paralel.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Graf Jaringan Antar-Kecamatan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan satu skenario lengkap jaringan 6 kecamatan menjadi himpunan V, E, fungsi bobot w, dan diagram graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi lengkap G = (V, E, w) dari tabel jarak jalan antarkecamatan.</p>
  <h4>Poin bahasan</h4><p>Contoh tabel jarak 6 kecamatan (K1–K6) dengan 8 ruas jalan dua arah. Mencatat bahwa pasangan tanpa data jalan langsung tidak digambar sebagai sisi. Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam graf jaringan jalan, sisi hanya dipasang untuk ruas jalan langsung tanpa melewati kecamatan lain di tabel koneksi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) daftar V = {K1, K2, K3, K4, K5, K6}; (2) pindahkan tiap baris tabel ke pasangan {u, v} dan bobot w(u, v); (3) cek tidak ada baris terbalik yang tercatat dua kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruas langsung: K1-K2 (8 km), K1-K3 (12 km), K2-K3 (7 km), K2-K4 (10 km), K3-K5 (15 km), K4-K5 (9 km), K4-K6 (11 km), K5-K6 (6 km). Diperoleh |V| = 6, |E| = 8, total panjang jaringan jalan = 8+12+7+10+15+9+11+6 = 78 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pohon rentang minimum untuk pengaspalan termurah (milik Buku 24–31).</p>
  <h4>Keterkaitan</h4><p>Menjadi studi data utama yang dipakai ulang pada Subbab 15C dan 15D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan pasangan rute tidak langsung (seperti K1 ke K4 lewat K2) sebagai sisi baru.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Derajat, Kekuatan, dan Titik Penghubung</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan derajat simpul dan total bobot bersisian sebagai tingkat keterhubungan tiap kecamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung deg(v) dan kekuatan berbobot s(v) seluruh kecamatan serta memverifikasi identitas 2|E| dan 2 × total jarak.</p>
  <h4>Poin bahasan</h4><p>Makna praktis deg(v) (banyaknya jalur keluar langsung dari kecamatan v) dan s(v) (total km ruas jalan yang berujung di v). Sumber: Bondy &amp; Murty, 1976; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul dengan derajat tertinggi adalah simpul penghubung (hub) lokal terbesar secara jumlah koneksi langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) hitung deg dan s untuk setiap K1 sampai K6; (2) jumlahkan semua deg (cek = 2×8 = 16); (3) jumlahkan semua s (cek = 2×78 = 156 km).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Subbab 15B: K1 (deg=2, s=20), K2 (deg=3, s=25), K3 (deg=3, s=34), K4 (deg=3, s=30), K5 (deg=3, s=30), K6 (deg=2, s=17). Cek jumlah deg = 2+3+3+3+3+2 = 16 = 2×8; cek jumlah s = 20+25+34+30+30+17 = 156 = 2×78 km.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks sentralitas betweenness atau closeness.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Lemma Jabat Tangan Bab 3 dan kekuatan simpul Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kesamaan total s(v) dengan 2 kali total panjang jaringan jalan.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan Rute Alternatif dan Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menarik simpulan operasional dari graf jaringan jalan berdasarkan jumlah hop dan total jarak tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rute perjalanan antar dua kecamatan dan membedakan rute paling sedikit transit dari rute terpendek dalam kilometer.</p>
  <h4>Poin bahasan</h4><p>Analisis perjalanan K1 ke K6 melalui beberapa lintasan berbeda. Menjelaskan mengapa suatu rute bisa lebih sedikit ruas jalan tetapi lebih jauh secara jarak. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi rute dalam soal cerita wajib menyebutkan dasar kriteria (minimum jumlah ruas/hop atau minimum total jarak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kesimpulan: (1) daftarkan 2–3 lintasan sederhana dari simpul asal ke tujuan; (2) hitung hop dan total jarak km masing-masing; (3) nyatakan simpulan secara tegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari K1 ke K6: Rute 1 (K1-K2-K4-K6): 3 ruas, 8+10+11 = 29 km. Rute 2 (K1-K3-K5-K6): 3 ruas, 12+15+6 = 33 km. Rute 3 (K1-K2-K3-K5-K6): 4 ruas, 8+7+15+6 = 36 km. Rute 1 terbaik baik menurut jumlah ruas maupun jarak (29 km).</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan rute kandidat yang ditelusuri manual; algoritma Dijkstra milik Buku 28–31.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat nyata pemodelan graf berbobot Bab 6 pada keputusan perjalanan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rute K1 ke K6 terbaik tanpa mencantumkan satuan km maupun jumlah ruas pembanding.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Istilah dan Batas Model Jalan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi asumsi yang dibuat saat menyederhanakan jaringan jalan nyata ke dalam graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan minimal tiga informasi dunia nyata yang hilang dalam model graf berbobot sederhana (seperti kemacetan, batas kecepatan, atau kondisi jalan).</p>
  <h4>Poin bahasan</h4><p>Refleksi pemodelan matematika: kekuatan abstraksi graf sekaligus batasannya ketika faktor waktu tempuh dinamis dan lebar jalan diabaikan. Sumber: Trudeau, 1994; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap model graf adalah penyederhanaan terpilih dari realitas; keabsahan simpulan bergantung pada kesesuaian asumsi bobot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah refleksi model: (1) daftar atribut yang dimasukkan ke V, E, w; (2) daftar faktor nyata yang tidak dimodelkan; (3) sarankan perubahan model bila faktor tersebut menjadi penting (misalnya ganti bobot km menjadi menit).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ruas K1-K2 (8 km) sering macet sehingga butuh 40 menit sementara K1-K3 (12 km) lancar hanya 20 menit, mengganti bobot dari 'jarak km' ke 'waktu tempuh menit' akan mengubah kesimpulan rute terbaik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan stokastik waktu tempuh.</p>
  <h4>Keterkaitan</h4><p>Menutup studi soal cerita jalan dengan sikap kritis terhadap asumsi model.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil model graf statis selalu mutlak berlaku tanpa memeriksa apakah asumsi bobotnya masih relevan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Memeriksa Kewajaran Barisan Derajat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada uji kelayakan barisan derajat menggunakan paritas, batas maksimum, serta pengecekan konflik struktural dasar sebelum menggambar graf.</p>
  <details>
  <summary><h3>A. Syarat 1 dan 2: Paritas Genap dan Batas Rentang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan dua penyaring paling cepat untuk menolak barisan derajat yang mustahil menjadi graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menolak barisan derajat yang berjumlah ganjil atau memuat nilai di luar rentang 0 hingga n - 1.</p>
  <h4>Poin bahasan</h4><p>Uji 1 (Paritas): jumlah semua d_i harus genap (ekuivalen banyaknya d_i ganjil harus genap). Uji 2 (Rentang sederhana): setiap d_i bernilai minimal 0 dan maksimal n - 1. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana berorde n, barisan derajat (d1, ..., dn) hanya mungkin grafis jika: (a) 0 tidak melebihi d_i tidak melebihi n - 1 untuk semua i; (b) jumlah d_i genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji cepat: (1) hitung panjang barisan n; (2) cek nilai maksimum (jika melebihi n - 1, tolak) dan minimum (jika negatif, tolak); (3) hitung banyaknya suku ganjil (jika ganjil, tolak).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (4, 3, 2, 1) berorde n = 4 gagal Uji 2 karena nilai maksimum 4 melebihi n - 1 = 3. Barisan (3, 2, 2, 1, 1) berorde n = 5 memiliki 3 suku ganjil (jumlah = 9), gagal Uji 1.</p>
  <h4>Batas Cakupan</h4><p>Kedua uji ini berlaku untuk graf sederhana; untuk multigraf batas atas n - 1 tidak berlaku, tetapi uji paritas tetap berlaku.</p>
  <h4>Keterkaitan</h4><p>Merupakan operasionalisasi langsung dari Lemma Jabat Tangan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerima barisan (4, 3, 2, 1) hanya karena jumlahnya 10 (genap) tanpa mengecek batas maksimum n - 1 = 3.</p>
  </details>
  <details>
  <summary><h3>B. Syarat 3: Konflik Simpul Penuh dan Simpul Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kontradiksi lokal ketika sebuah barisan sekaligus memuat derajat n - 1 dan derajat 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa tidak ada graf sederhana berorde n yang memiliki sekaligus simpul berderajat n - 1 dan simpul berderajat 0.</p>
  <h4>Poin bahasan</h4><p>Prinsip lubang merpati / kontradiksi langsung: simpul berderajat n - 1 terhubung ke seluruh n - 1 simpul lain, sehingga tidak menyisakan satu pun simpul terisolasi. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam graf sederhana berorde n (n minimal 2), nilai 0 dan nilai n - 1 tidak dapat muncul bersamaan dalam barisan derajat yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah deteksi: (1) setelah lolos paritas dan rentang, periksa apakah ada angka n - 1; (2) jika ada, pastikan tidak ada angka 0 di barisan tersebut; (3) secara umum, periksa apakah jumlah simpul berderajat n - 1 tidak melebihi derajat minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5, barisan (4, 2, 2, 2, 0) berjumlah 10 (genap) dan semua dalam [0, 4], tetapi memuat 4 dan 0 sekaligus sehingga mustahil. Contoh lain: (4, 4, 2, 1, 1) berjumlah 12 (genap), tetapi dua simpul berderajat 4 menuntut semua simpul lain berderajat minimal 2, padahal ada simpul berderajat 1!</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pemeriksaan kontradiksi langsung dan pengantar reduksi; pembuktian penuh Erdős-Gallai milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa uji paritas Bab 3 perlu dilengkapi uji struktural.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada uji jumlah genap sehingga salah menerima (4, 2, 2, 2, 0) sebagai grafis.</p>
  </details>
  <details>
  <summary><h3>C. Uji Reduksi Bertahap (Intuisi Havel-Hakimi)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menurunkan barisan derajat menjadi lebih pendek satu elemen demi satu elemen hingga jelas layak atau jelas gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan langkah reduksi hapus-dan-kurangi untuk menguji barisan derajat berorde 5 atau 6.</p>
  <h4>Poin bahasan</h4><p>Aturan reduksi: buang nilai terbesar d1, kurangi d1 nilai terbesar berikutnya masing-masing sebesar 1, lalu urutkan kembali. Ulangi hingga semua 0 (grafis) atau muncul bilangan negatif/tidak cukup elemen (tidak grafis). Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan tak naik (d1, d2, ..., dn) bersifat grafis jika dan hanya jika barisan hasil pengurangan 1 pada d1 suku berikutnya (d2 - 1, ..., d_{d1+1} - 1, d_{d1+2}, ..., dn) bersifat grafis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah reduksi: (1) urutkan tak naik; (2) jika d1 melebihi sisa banyaknya elemen, tolak; (3) buang d1 dan kurangi d1 suku terdepan sebesar 1; (4) jika muncul angka negatif, tolak; (5) urutkan ulang dan ulangi hingga semua nol (terima).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji barisan (3, 3, 2, 2, 2): buang 3, kurangi 3 suku depan menjadi (2, 1, 1, 2), urutkan jadi (2, 2, 1, 1). Buang 2, kurangi 2 suku depan menjadi (1, 0, 1), urutkan jadi (1, 1, 0). Buang 1, kurangi 1 suku depan menjadi (0, 0). Semua nol, jadi grafis!</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap kebenaran dua arah algoritma Havel-Hakimi menjadi milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi tepat sebelum menggambar graf dari derajat seperti pada Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurutkan ulang barisan dari terbesar ke terkecil setelah setiap langkah pengurangan.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Klasifikasi Kasus Uji (Layak vs Mustahil)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan 4 barisan derajat sekaligus untuk melatih kecepatan diagnosis kelayakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi putusan 'grafis' atau 'tidak grafis' beserta alasan uji yang memutusnya untuk 4 barisan derajat.</p>
  <h4>Poin bahasan</h4><p>Kombinasi kasus: gagal paritas, gagal batas rentang, gagal konflik reduksi, dan lolos semua uji (grafis). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap putusan penolakan wajib menyebut syarat spesifik mana yang dilanggar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: jalankan berurutan Uji Paritas, Uji Rentang, Uji Konflik 0 vs n-1, dan Uji Reduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>1) (3, 3, 3, 2): jumlah 11 (ganjil) -&gt; TIDAK GRAFIS (paritas). 2) (5, 2, 2, 1, 0): n=5, 5 melebihi 4 -&gt; TIDAK GRAFIS (rentang). 3) (3, 3, 1, 1): buang 3 -&gt; (2, 0, 0) -&gt; buang 2 -&gt; (-1, -1) -&gt; TIDAK GRAFIS (negatif). 4) (3, 2, 2, 1): buang 3 -&gt; (1, 1, 0) -&gt; (0, 0) -&gt; GRAFIS.</p>
  <h4>Batas Cakupan</h4><p>Hanya fokus pada graf sederhana tak berarah.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Subbab 16A–C menjadi latihan diagnosis cepat.</p>
  <h4>Kesalahan umum</h4><p>Salah menyebut (3, 3, 1, 1) grafis karena jumlahnya 8 (genap) dan semua nilai di bawah 4.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan Uji Kewajaran pada Multigraf dan Digraf</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan syarat kelayakan derajat ketika gelang, sisi ganda, atau arah diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan syarat kelayakan barisan derajat untuk multigraf/pseudograf serta pasangan (deg-, deg+) untuk digraf.</p>
  <h4>Poin bahasan</h4><p>Pada pseudograf tak berarah, syarat jumlah genap sudah cukup (cukup pasang gelang atau sisi ganda). Pada digraf sederhana, syarat perlu adalah jumlah deg- sama dengan jumlah deg+ dan tiap nilai maksimal n - 1. Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pseudograf, setiap barisan bilangan bulat non-negatif berjumlah genap selalu dapat diwujudkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek kelas lain: (1) jika pseudograf, cukup cek semua nilai non-negatif dan jumlah genap; (2) jika digraf, cek jumlah deg- = jumlah deg+ dan tiap nilai berada pada [0, n - 1] untuk digraf sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan (3, 3, 1, 1) tidak mungkin untuk graf sederhana, tetapi sangat mungkin untuk multigraf: buat 2 sisi sejajar antara simpul 1 dan 2, lalu hubungkan simpul 1-3 dan 2-4. Diperoleh derajat (3, 3, 1, 1) tanpa gelang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema Gale-Ryser untuk realisasi pasangan derajat digraf sederhana.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa asumsi kelas graf Bab 4 dan Bab 5 menentukan keabsahan uji derajat.</p>
  <h4>Kesalahan umum</h4><p>Menolak barisan (5, 1) secara mutlak padahal pada multigraf 2 simpul (atau pseudograf) barisan tersebut layak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan Terminologi dalam Satu Masalah Utuh</h2></summary>
<p><strong>Catatan:</strong> Bab sintesis yang menggabungkan seluruh kosakata, keluarga graf, komplemen, navigasi, dan uji derajat dalam satu alur analisis rapi.</p>
  <details>
  <summary><h3>A. Protokol Membaca Graf Menyeluruh (5 Tahap)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan alur baku 5 tahap untuk menganalisis sembarang graf baru secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan urutan analisis: (1) Kelas &amp; Orde/Ukuran, (2) Derajat &amp; Verifikasi, (3) Keluarga Khusus, (4) Navigasi &amp; Komponen, (5) Subgraf &amp; Komplemen.</p>
  <h4>Poin bahasan</h4><p>Lima tahap standar agar tidak ada properti penting yang terlewat saat mendeskripsikan sebuah graf. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Deskripsi teknis lengkap sebuah graf selalu mencakup kelas, (|V|, |E|), barisan derajat, status keterhubungan, dan kepadatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi 5 tahap: selesaikan tahap 1–5 secara berurutan pada satu lembar kerja terstruktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf oktahedron (6 simpul, 12 sisi): Tahap 1 sederhana, n=6, m=12. Tahap 2 barisan (4,4,4,4,4,4), jumlah=24=2×12. Tahap 3 4-teratur, bukan bipartit (ada segitiga), D=12/15=0,80. Tahap 4 terhubung, girth=3, diam=2. Tahap 5 komplemen 1-teratur (3 sisi terpisah, 3K2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun matriks ketetanggaan atau daftar ketetanggaan (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh Bab 1–16 menjadi satu prosedur kerja terpadu.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan sifat keterhubungan atau bipartit sebelum memastikan seluruh simpul V telah didata.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Profil Graf Gabungan (Union) Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bagaimana orde, ukuran, dan derajat berubah saat dua graf sederhana digabungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung |V|, |E|, jumlah komponen, dan barisan derajat dari gabungan saling lepas (disjoint union) G1 + G2.</p>
  <h4>Poin bahasan</h4><p>Definisi disjoint union G1 + G2 ketika V(G1) irisan V(G2) kosong: |V| dijumlahkan, |E| dijumlahkan, dan barisan derajat digabungkan lalu diurutkan ulang. Sumber: Diestel, 2017; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua graf saling lepas G1 dan G2: |V(G1 + G2)| = |V(G1)| + |V(G2)| dan |E(G1 + G2)| = |E(G1)| + |E(G2)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung gabungan: (1) jumlahkan orde; (2) jumlahkan ukuran; (3) gabung kedua daftar derajat dan urutkan tak naik; (4) jumlahkan banyaknya komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan saling lepas K3 + C4 memiliki |V| = 3 + 4 = 7, |E| = 3 + 4 = 7, 2 komponen terhubung, dan barisan derajat (2, 2, 2, 2, 2, 2, 2). Graf gabungan ini 2-teratur, tetapi bukan bipartit karena memuat komponen K3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas produk Kartesius graf atau join graf secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa sifat seperti '2-teratur' tetap bertahan pada gabungan saling lepas sementara sifat 'terhubung' tidak.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan derajat dari simpul berbeda padahal himpunan simpulnya saling lepas.</p>
  </details>
  <details>
  <summary><h3>C. Menarik Simpulan Struktural dari Fakta Lokal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penalaran deduktif sederhana dari barisan derajat dan ukuran ke sifat global graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi atau membantah klaim sifat graf hanya dengan memakai fakta ukuran, derajat, dan contoh tandingan.</p>
  <h4>Poin bahasan</h4><p>Aturan deduksi dasar: jika |E| = C(n, 2) (graf sederhana), graf pasti K_n; jika seluruh deg = 0, graf kosong-sisi; jika semua deg = k dan graf terhubung dengan k = 2, graf pasti siklus C_n. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap simpulan yang mengklaim suatu pernyataan 'selalu benar' membutuhkan bukti umum, sedangkan klaim 'tidak selalu benar' cukup dibantah dengan satu contoh tandingan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi klaim: (1) terjemahkan klaim ke syarat formal; (2) uji apakah ada contoh kecil (n = 3 hingga 6) yang melanggarnya; (3) jika tidak, tunjukkan deduksi dari definisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim: 'Setiap graf sederhana 2-teratur adalah graf bipartit.' Salah! Contoh tandingan: K3 adalah graf sederhana 2-teratur, namun tidak bipartit karena merupakan siklus ganjil panjang 3.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian teorema lanjut seperti Euler, Kuratowski, atau Brooks menjadi milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian penalaran matematis yang dibutuhkan pada buku-buku teori graf berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menerima klaim umum hanya karena benar pada contoh pertama (seperti C4 yang memang 2-teratur dan bipartit).</p>
  </details>
  <details>
  <summary><h3>D. Menuliskan Laporan Analisis Graf Secara Rapi</h3></summary>
  <p><strong>Catatan:</strong> Membakukan format penulisan ringkas untuk menyajikan hasil analisis sebuah graf agar mudah diperiksa pembaca lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis laporan analisis graf 1 halaman yang konsisten memuat notasi himpunan, tabel derajat, uji Lemma Jabat Tangan, klasifikasi keluarga, dan catatan batas cakupan.</p>
  <h4>Poin bahasan</h4><p>Struktur laporan standar: Identitas &amp; Kelas Graf, Spesifikasi (V, E), Tabel Derajat &amp; Verifikasi 2|E|, Sifat Khusus (bipartit/teratur/kepadatan/komponen/komplemen), serta Batas Model. Sumber: Rosen, 2019; Bondy &amp; Murty, 1976.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan graf yang baik selalu memisahkan fakta terukur (|V|, |E|, deg) dari tafsir aplikasi (hub utama, kelemahan jalur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: isi setiap blok laporan secara berurutan, pastikan tidak ada angka yang saling bertentangan antar-blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Template ringkas terisi untuk graf prisma segitiga (6 simpul, 9 sisi): kelas sederhana, barisan derajat (3,3,3,3,3,3), cek 18 = 2×9, 3-teratur (kubik), bukan bipartit (girth 3), terhubung, diam = 2, D = 9/15 = 0,60, komplemen 2-teratur (6 sisi, berupa C6).</p>
  <h4>Batas Cakupan</h4><p>Format teks laporan; tidak membahas penyimpanan berkas JSON/edge-list komputasi (milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menyusun kajian kasus utuh pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur notasi himpunan sisi tanpa tanda kurung kurawal dengan kalimat naratif sehingga sulit diverifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Konseptual Menuju Representasi Graf (Buku 18)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa ketika orde graf membesar, gambar diagram dan daftar manual tidak lagi praktis sehingga dibutuhkan representasi terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keterbatasan diagram gambar untuk graf berorde besar dan menyebutkan tiga representasi komputasi yang akan dipelajari di Buku 18.</p>
  <h4>Poin bahasan</h4><p>Masalah skala: pada n = 100 simpul, graf lengkap punya 4.950 sisi — mustahil dibaca dari diagram. Sekilas pengantar nama: matriks ketetanggaan, daftar ketetanggaan, dan matriks insidensi (tanpa mendalami operasinya). Sumber: Rosen, 2019; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi graf berbeda (diagram, daftar pasangan, matriks) menyimpan informasi objek V dan E yang sama, tetapi berbeda kemudahan baca dan efisiensi penyimpanannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transisi: simpan daftar V dan E yang rapi dari Buku 17 sebagai masukan bersih untuk menyusun representasi di Buku 18.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf sederhana berorde 100 dengan 200 sisi, diagram akan penuh garis silang; pencatatan terstruktur seperti yang dibahas di Buku 18 memungkinkan komputer memeriksa tetangga dan derajat secara otomatis.</p>
  <h4>Batas Cakupan</h4><p>Batas tegas: tidak mengajarkan cara mengisi atau mengalikan matriks ketetanggaan, daftar ketetanggaan, atau matriks insidensi (sepenuhnya milik Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 17 langsung ke kelanjutannya, Buku 18 (*Representasi Graf: Matriks dan Daftar Ketetanggaan*).</p>
  <h4>Kesalahan umum</h4><p>Mulai mengajarkan prosedur penulisan matriks 0-1 di bab ini sehingga melanggar batas cakupan Buku 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Jejaring Pertemanan Kelas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh terminologi, verifikasi, subgraf, komplemen, dan analisis jalur Buku 17 pada satu dataset nyata hubungan pertemanan 8 siswa.</p>
  <details>
  <summary><h3>A. Mendata Hubungan dan Asumsi Model Pertemanan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan tegas kapan dua siswa dianggap berteman (simetris/timbal balik) dan mendata seluruh pasangan mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi data survei pertemanan 8 siswa menjadi himpunan V dan daftar sisi tak berarah yang bersih dari duplikat.</p>
  <h4>Poin bahasan</h4><p>Asumsi 'saling berteman' sebagai relasi simetris dan irrefleksif (graf sederhana). Penanganan kasus siswa yang belum memiliki teman timbal balik (simpul terisolasi). Sumber: Rosen, 2019; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf pertemanan G = (V, E) memiliki V = himpunan siswa dan {u, v} di E jika dan hanya jika u dan v saling mencantumkan nama satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembersihan data: (1) tulis semua 8 nama/kode siswa ke V; (2) cocokkan daftar dua arah untuk menyaring hubungan timbal balik; (3) urutkan pasangan dan hapus duplikat {u, v} vs {v, u}.</p>
  <h4>Contoh &amp; latihan</h4><p>V = {A, B, C, D, E, F, G, H}. Hubungan timbal balik menghasilkan 10 sisi: E = {{A,B}, {A,C}, {A,D}, {B,C}, {B,D}, {C,D}, {D,E}, {E,F}, {F,G}, {E,G}}. Maka |V| = 8, |E| = 10, dan H adalah simpul terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis data sentimen media sosial atau bobot frekuensi chat (bisa diperluas mandiri sebagai graf berbobot).</p>
  <h4>Keterkaitan</h4><p>Menjadi dataset tunggal yang konsisten dipakai pada Subbab 18B hingga 18E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan siswa yang hanya mengaku berteman sepihak ke dalam graf tak berarah (padahal hubungan sepihak membutuhkan digraf).</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Graf, Menggambar, dan Menghitung Derajat</h3></summary>
  <p><strong>Catatan:</strong> Mewujudkan dataset pertemanan ke dalam tabel derajat lengkap beserta verifikasi Lemma Jabat Tangan dan kepadatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung deg(v), barisan derajat, kepadatan graf, dan memverifikasi identitas jumlah derajat = 2|E| pada kasus 8 siswa.</p>
  <h4>Poin bahasan</h4><p>Identifikasi dua kelompok rapat (klik K4 {A,B,C,D} dan segitiga K3 {E,F,G}) yang dihubungkan satu jembatan pertemanan {D,E}, serta satu siswa terisolasi H. Sumber: West, 2001; Rosen, 2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada dataset ini: |V| = 8, |E| = 10, sisi maksimum C(8,2) = 28, kepadatan D(G) = 10/28 = 5/14 (sekitar 35,7%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) hitung deg(v) untuk A sampai H; (2) urutkan menjadi barisan derajat; (3) periksa jumlah deg = 2×10 = 20; (4) hitung simpul ganjil (harus genap).</p>
  <h4>Contoh &amp; latihan</h4><p>Derajat tiap siswa: A=3, B=3, C=3, D=4, E=3, F=2, G=2, H=0. Barisan derajat: (4, 3, 3, 3, 3, 2, 2, 0). Jumlah = 20 = 2×10. Banyak simpul ganjil = 4 (A, B, C, E — genap!). δ(G) = 0, Δ(G) = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung eigenvector centrality atau community detection algoritmik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2, Bab 3, dan kepadatan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung deg(D) = 3 karena lupa menambahkan sisi jembatan {D, E} ke tiga sisi dalam kelompok {A, B, C, D}.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Subgraf, Komponen, dan Jarak Pertemanan</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi struktur kelompok (klik), komponen terhubung, dan jarak perkenalan terpendek antar siswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi komponen terhubung, subgraf terinduksi kelompok inti, dan jarak d(A, G) pada jaringan pertemanan.</p>
  <h4>Poin bahasan</h4><p>Konsep klik (K4 pada {A,B,C,D} dan K3 pada {E,F,G}), komponen terhubung ({A..G} dan {H}), serta jarak terpendek antarsiswa. Sumber: West, 2001; Diestel, 2017.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgraf terinduksi G[{A, B, C, D}] memiliki semua 6 pasangan sisi sehingga membentuk klik berukuran 4 (K4). G[{E, F, G}] membentuk klik berukuran 3 (K3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis struktur: (1) pisahkan komponen terhubung; (2) identifikasi kelompok yang semua anggotanya saling berteman (klik); (3) hitung jarak d(u, v) sebagai jumlah minimum perantara + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Terdapat 2 komponen terhubung: {A, B, C, D, E, F, G} dan {H}. Jarak d(A, G) = 3 (melalui A-D-E-G atau A-D-E-F-G sepanjang 4, jadi terpendek adalah 3). Jarak d(A, H) = tak hingga. Siswa D dan E adalah penghubung satu-satunya antara kelompok 1 dan kelompok 2.</p>
  <h4>Batas Cakupan</h4><p>Istilah jembatan (bridge) hanya dipakai secara intuitif; karakterisasi formal cut-edge dan konektivitas milik Buku 19–23.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep subgraf terinduksi Bab 9 dan jarak/komponen Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa graf pertemanan tersebut terhubung penuh karena lupa simpul terisolasi H.</p>
  </details>
  <details>
  <summary><h3>D. Komplemen Graf: Peta Pasangan yang Belum Berteman</h3></summary>
  <p><strong>Catatan:</strong> Memakai komplemen G-bar untuk memetakan seluruh pasangan siswa yang belum saling berteman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran komplemen |E(G-bar)|, derajat tiap siswa di G-bar, dan mengidentifikasi siswa yang belum punya teman dengan siapa pun.</p>
  <h4>Poin bahasan</h4><p>Interpretasi nyata komplemen G-bar: sisi pada G-bar berarti 'pasangan yang berpotensi diperkenalkan'. H memiliki deg_{G-bar}(H) = 7 karena belum berteman dengan satu pun dari 7 siswa lain. Sumber: West, 2001; Trudeau, 1994.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf pertemanan berorde n = 8 dan |E(G)| = 10, komplemen G-bar memiliki |E(G-bar)| = C(8,2) - 10 = 28 - 10 = 18 sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung komplemen: (1) hitung |E(G-bar)| = 28 - 10 = 18; (2) hitung deg_{G-bar}(v) = 7 - deg_G(v) untuk setiap siswa; (3) verifikasi jumlah = 2×18 = 36.</p>
  <h4>Contoh &amp; latihan</h4><p>Derajat pada G-bar (jumlah siswa yang belum dikenal): A=4, B=4, C=4, D=3, E=4, F=5, G=5, H=7. Barisan derajat G-bar: (7, 5, 5, 4, 4, 4, 4, 3). Cek jumlah = 7+5+5+4+4+4+4+3 = 36 = 2×18.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan pasangan belum berteman; sistem rekomendasi teman berbasis bobot bukan cakupan Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konkret teori komplemen Bab 9 dengan skenario sosial nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi derajat dari 8 (bukan n - 1 = 7) sehingga memperoleh deg_{G-bar}(H) = 8.</p>
  </details>
  <details>
  <summary><h3>E. Simpulan Kajian Kasus dan Daftar Pustaka Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kesimpulan ringkas studi kasus 8 siswa sekaligus menutup Buku 17 dengan daftar pustaka terverifikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum temuan jaringan pertemanan secara utuh (penghubung utama, kelompok rapat, siswa terisolasi) dan merujuk pustaka baku teori graf.</p>
  <h4>Poin bahasan</h4><p>Ringkasan akhir kasus: D menjadi penghubung terbesar (deg=4), H perlu dilibatkan (deg=0), serta rekomendasi pengenalan lintas kelompok antara {A,B,C} dan {F,G}. Sumber: Bondy &amp; Murty, 1976; Diestel, 2017; Rosen, 2019; Trudeau, 1994; West, 2001.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan kasus selalu memisahkan metrik matematis terverifikasi dari rekomendasi tindakan praktis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) sajikan 3 temuan angka utama; (2) rumuskan 2 rekomendasi berbasis struktur graf; (3) cantumkan 5 pustaka utama secara lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Temuan terverifikasi: (a) 2 kelompok rapat (K4 dan K3) hanya bertumpu pada satu tautan {D, E}; (b) siswa D memiliki derajat terbesar (4) dan 3 teman belum dikenal di G-bar; (c) siswa H terisolasi (deg=0). Daftar Pustaka: (1) Bondy, J. A., &amp; Murty, U. S. R. (1976). Graph Theory with Applications (Ch. 1). New York: Elsevier Science Publishing. ISBN 0-444-19451-7. (2) Diestel, R. (2017). Graph Theory (5th ed., Ch. 1: The Basics, GTM 173). Berlin: Springer. ISBN 978-3-662-53621-6. (3) Rosen, K. H. (2019). Discrete Mathematics and Its Applications (8th ed., Ch. 10: Graphs, Sec. 10.1-10.8). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2. (4) Trudeau, R. J. (1994). Introduction to Graph Theory (Ch. 2: Graphs). New York: Dover Publications. ISBN 978-0-486-67870-2. (5) West, D. B. (2001). Introduction to Graph Theory (2nd ed., Ch. 1, Sec. 1.1). Upper Saddle River: Prentice Hall. ISBN 978-0-13-014400-3.</p>
  <h4>Batas Cakupan</h4><p>Tidak melangkah ke pembuatan matriks ketetanggaan dari studi kasus ini (dijadikan latihan pembuka pada Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 17 secara tuntas dan membuka jalur langsung ke Buku 18 (*Representasi Graf: Matriks dan Daftar Ketetanggaan*).</p>
  <h4>Kesalahan umum</h4><p>Menyertakan referensi yang tidak relevan dengan teori graf atau menghilangkan nomor ISBN/bab dari daftar pustaka.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Lima rujukan buku teks akademik terverifikasi yang menjadi acuan utama definisi, notasi, contoh, dan batas cakupan pada Buku 17.</p>
<ol>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (1976). <em>Graph Theory with Applications</em> (Chapter 1: Graphs and Subgraphs). New York: Elsevier Science Publishing. ISBN 0-444-19451-7.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed., Chapter 1: The Basics; Graduate Texts in Mathematics Vol. 173). Berlin: Springer. ISBN 978-3-662-53621-6.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., Chapter 10: Graphs, Sections 10.1–10.8). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>Trudeau, R. J. (1994). <em>Introduction to Graph Theory</em> (Chapter 2: Graphs). New York: Dover Publications. ISBN 978-0-486-67870-2.</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (2nd ed., Chapter 1: Fundamental Concepts, Section 1.1: What Is a Graph?). Upper Saddle River: Prentice Hall. ISBN 978-0-13-014400-3.</li>
</ol>
</details>
