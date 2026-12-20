<h1>Pengantar Probabilitas: Ruang Sampel, Peristiwa, dan Aksioma</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membangun fondasi teori peluang: percobaan acak dan ruang sampel, peristiwa sebagai himpunan hasil, ruang peluang dan aksioma Kolmogorov, sifat dasar peluang (komplemen, selisih, penjumlahan dua peristiwa, Boole-Bonferroni, kekontinuan monoton), peluang kejadian saling lepas dan partisi, ruang sampel berhingga versus tak berhingga (tercacah dan kontinu), ketiga tafsiran peluang (klasik, frekuentis, subjektif) beserta perbandingannya, audit kesalahan umum dasar peluang, latihan ruang sampel dan aksioma, soal cerita undian berhadiah, penaksiran peluang dari data kecil, tabel peristiwa dan peluang, kajian kasus kartu bridge standar 52 kartu, serta daftar periksa induk menuju Buku 02. Teknik pencacahan formal (permutasi dan kombinasi) berada pada Buku 02; prinsip inklusi-eksklusi banyak peristiwa berada pada Buku 03.</p>

<h2>Daftar Bab Buku 01</h2>
<ol>
<li>Bab 1: Percobaan acak dan ruang sampel</li>
<li>Bab 2: Peristiwa sebagai himpunan hasil</li>
<li>Bab 3: Aksioma Kolmogorov</li>
<li>Bab 4: Sifat dasar peluang</li>
<li>Bab 5: Peluang kejadian saling lepas</li>
<li>Bab 6: Ruang sampel berhingga dan tak berhingga</li>
<li>Bab 7: Peluang klasik</li>
<li>Bab 8: Tafsiran frekuentis</li>
<li>Bab 9: Tafsiran subjektif</li>
<li>Bab 10: Peluang kejadian mustahil dan pasti</li>
<li>Bab 11: Membandingkan ketiga tafsiran</li>
<li>Bab 12: Kesalahan umum dasar peluang</li>
<li>Bab 13: Latihan ruang sampel</li>
<li>Bab 14: Latihan aksioma dan sifat</li>
<li>Bab 15: Soal cerita undian berhadiah</li>
<li>Bab 16: Menaksir peluang dari data kecil</li>
<li>Bab 17: Tabel peristiwa dan peluang</li>
<li>Bab 18: Kajian kasus peluang pada kartu bridge</li>
<li>Bab 19: Daftar Periksa Induk dan Jembatan ke Buku 02</li>
</ol>

<details>
<summary><h2>Bab 1: Percobaan acak dan ruang sampel</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mengenalkan konsep percobaan acak, hasil elementer, serta berbagai cara mendefinisikan ruang sampel yang lengkap dan tidak ambigu.</p>
  <details>
  <summary><h3>A. Ciri percobaan acak dan ketidaktentuan hasil</h3></summary>
  <p><strong>Catatan:</strong> Membedakan percobaan deterministik dari percobaan acak berdasarkan keterulangan dan ketidakpastian hasil tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi apakah suatu prosedur merupakan percobaan acak dan menuliskan himpunan seluruh kemungkinan hasilnya [S2].</p>
  <h4>Poin bahasan</h4><p>Tiga syarat percobaan acak: prosedur dapat diulang pada kondisi serupa, seluruh kemungkinan hasil dapat didaftarkan sebelumnya, dan hasil tunggal tidak dapat dipastikan sebelum percobaan selesai; perbandingan dengan eksperimen fisika deterministik.</p>
  <h4>Definisi &amp; notasi</h4><p>Percobaan acak (random experiment) adalah proses pengamatan yang menghasilkan tepat satu keluaran elementer $\omega$ dari himpunan semua keluaran mungkin yang disebut ruang sampel $\Omega$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat ruang sampel dalam notasi himpunan: $\Omega = \{\omega_1, \omega_2, ..., \omega_n\}$ (ditulis eksplisit tanpa elipsis jika berhingga kecil, misal $\Omega = \{A, G\}$ untuk satu koin).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelemparan satu dadu enam sisi, $\Omega = \{1, 2, 3, 4, 5, 6\}$ dengan $|\Omega| = 6$. Mengukur waktu tunggu bus hingga 15 menit memiliki $\Omega = [0, 15]$. Latihan: tuliskan ruang sampel untuk pemeriksaan dua baut berurutan (baik $B$ atau cacat $C$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penugasan bobot peluang pada tiap hasil; pembahasan dibatasi pada identifikasi ruang sampel.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat mutlak sebelum mendefinisikan peristiwa sebagai himpunan bagian pada Bab 2 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menuliskan hasil tunggal (misal angka 4) sebagai ruang sampel alih-alih mendaftarkan seluruh himpunan hasil yang mungkin.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun ruang sampel berurut dan tak berurut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh pencatatan urutan pada ukuran dan sifat sama-peluang ruang sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi ruang sampel pasangan terurut $(a, b)$ saat urutan penting bagi model peluang [S1].</p>
  <h4>Poin bahasan</h4><p>Perbedaan $\{A, G\}$ dan $\{(A,G), (G,A)\}$ pada pelemparan dua koin; kasus dua dadu berbeda warna vs identik; pentingnya menjaga agar setiap anggota ruang sampel mewakili hasil yang benar-benar terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan terurut $(x_1, x_2)$ membedakan posisi pertama dan kedua sehingga $(1, 2) \neq (2, 1)$ dalam ruang sampel hasil kali Kartesius $\Omega_1 \times \Omega_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika percobaan terdiri atas dua tahap dengan himpunan hasil $\Omega_1$ dan $\Omega_2$, maka ruang sampel berurutnya adalah $\Omega = \Omega_1 \times \Omega_2 = \{(x, y) : x \in \Omega_1, y \in \Omega_2\}$ dengan $|\Omega| = |\Omega_1| \cdot |\Omega_2|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelemparan dua koin seimbang, $\Omega = \{(A,A), (A,G), (G,A), (G,G)\}$ memiliki 4 anggota sama-peluang. Jika ditulis sebagai jumlah angka $\{0, 1, 2\}$, ketiga hasil tersebut tidak lagi sama-peluang ($1/4, 2/4, 1/4$). Latihan: tuliskan $|\Omega|$ berurut untuk pelemparan satu dadu dan satu koin.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus umum permutasi dan kombinasi; teknik pencacahan lanjut dibahas pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Dasar penting untuk menghindari kesalahan klasik peluang sama besar pada Bab 7 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah mata dadu dua lemparan $\{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12\}$ sebagai 11 hasil sama-peluang.</p>
  </details>
  <details>
  <summary><h3>C. Diagram pohon untuk percobaan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram pohon untuk memvisualisasikan percobaan multi-tahap dengan syarat berhenti yang beragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun diagram pohon lengkap untuk mendaftar semua lintasan ruang sampel percobaan hingga tiga tahap [S2].</p>
  <h4>Poin bahasan</h4><p>Pembuatan simpul akar, cabang tahap 1, cabang tahap 2, dan daun hasil akhir; kasus percobaan berhenti lebih awal (misal berhenti jika muncul angka $A$); pembacaan langsung kardinalitas $|\Omega|$ dari jumlah daun.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram pohon adalah graf berakar tanpa siklus tempat setiap lintasan dari akar menuju daun merepresentasikan tepat satu titik sampel $\omega \in \Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri setiap cabang secara sistematis; catat hasil akhir sebagai tupel lintasan $(c_1, c_2, ..., c_k)$ (khususnya jika panjang lintasan berbeda akibat aturan berhenti).</p>
  <h4>Contoh &amp; latihan</h4><p>Percobaan melempar koin sampai muncul angka $A$ atau maksimum 3 kali lemparan menghasilkan $\Omega = \{A, (G,A), (G,G,A), (G,G,G)\}$ yang berisi tepat 4 titik sampel. Latihan: gambar pohon untuk mengambil bola dari kantong berisi 1 merah ($M$) dan 1 biru ($B$) dua kali tanpa pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Diagram pohon manual hanya praktis untuk ruang sampel kecil (kurang dari sekitar 30 daun).</p>
  <h4>Keterkaitan</h4><p>Membantu pemodelan ruang sampel dengan jumlah tahap variabel sebelum Bab 6 membahas ruang sampel tak berhingga tercacah.</p>
  <h4>Kesalahan umum</h4><p>Menghapus cabang yang sudah memenuhi syarat berhenti di tengah atau lupa menyertakan cabang gagal terakhir.</p>
  </details>
  <details>
  <summary><h3>D. Memilih tingkat ketelitian (granularitas) ruang sampel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu fenomena fisis dapat memiliki beberapa ruang sampel sah bergantung pada pertanyaan yang ingin dijawab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih ruang sampel yang paling tepat antara terlalu kasar (gagal memuat peristiwa target) dan terlalu rinci (tidak perlu rumit) [S3].</p>
  <h4>Poin bahasan</h4><p>Kriteria kecukupan ruang sampel: setiap peristiwa yang diminati harus dapat ditulis sebagai himpunan bagian dari $\Omega$; perbandingan mencatat nomor seri komponen vs hanya status lulus/gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang sampel $\Omega_1$ disebut lebih halus (finer) daripada $\Omega_2$ apabila setiap hasil di $\Omega_2$ merupakan gabungan dari satu atau lebih hasil di $\Omega_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan: untuk setiap pertanyaan peluang $E$, periksa apakah ada himpunan bagian $E \subseteq \Omega$ yang secara tegas menentukan kapan $E$ terjadi dan kapan tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengetahui peluang kartu yang ditarik berwarna merah, $\Omega_1 = \{\text{Merah}, \text{Hitam}\}$ sudah memadai. Namun jika ditanya peluang kartu hati bernilai genap, dibutuhkan $\Omega_2$ berisi 52 kartu lengkap. Latihan: tentukan ruang sampel terhemat untuk mengecek apakah total dua dadu bernilai ganjil.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau ruang sampel statis untuk satu percobaan; evolusi waktu stokastik berada di rumpun lain.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke pemetaan peristiwa sebagai himpunan bagian pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih ruang sampel terlalu kasar sehingga tidak mampu membedakan peristiwa yang sedang ditanyakan.</p>
  </details>
  <details>
  <summary><h3>E. Notasi baku dan audit kelengkapan ruang sampel</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa dua syarat wajib ruang sampel: saling lepas (mutually exclusive outcomes) dan lengkap (collectively exhaustive).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit usulan daftar ruang sampel dan memperbaiki tumpang tindih atau hasil yang terlewat [S2].</p>
  <h4>Poin bahasan</h4><p>Syarat saling lepas antar titik sampel (satu percobaan tidak boleh menghasilkan dua titik sampel sekaligus); syarat lengkap (tidak ada keluaran fisik yang hilang); contoh kesalahan tumpang tindih pada interval numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar keluaran disebut lengkap dan saling lepas apabila setiap realisasi percobaan acak termasuk ke dalam tepat satu anggota $\omega \in \Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa untuk interval kontinu: gunakan batas setengah terbuka $[0, 5), [5, 10), [10, \infty)$ agar titik batas seperti $5$ tidak tercatat ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasi umur lampu menjadi $\{[0, 100], [100, 500], [500, \infty)\}$ salah karena lampu berumur tepat 100 jam masuk ke dua kategori sekaligus. Perbaikannya adalah $\{[0, 100), [100, 500), [500, \infty)\}$. Latihan: audit pembagian skor ujian $\{<60, 60\text{ sampai }80, >80\}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada validasi definisi himpunan, bukan pengukuran empiris.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan memastikan fondasi bersih sebelum operasi aljabar peristiwa Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ketidaksamaan $\le$ dan $\ge$ pada nilai ambang yang sama saat mengelompokkan data numerik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Peristiwa sebagai himpunan hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kalimat peristiwa acak sehari-hari ke dalam operasi teori himpunan: gabungan, irisan, komplemen, selisih, serta hukum De Morgan.</p>
  <details>
  <summary><h3>A. Peristiwa elementer dan peristiwa majemuk</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kejadian yang hanya berisi satu titik sampel dari kejadian yang menghimpun beberapa titik sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan peristiwa verbal sebagai himpunan bagian $E \subseteq \Omega$ dan membedakan peristiwa elementer dari majemuk [S2].</p>
  <h4>Poin bahasan</h4><p>Notasi $E \subseteq \Omega$; arti terjadinya peristiwa $E$ (hasil percobaan $\omega$ memenuhi $\omega \in E$); peristiwa elementer $\{\omega\}$; peristiwa majemuk (kardinalitas $\ge 2$); peristiwa kosong $\emptyset$ dan pasti $\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa (event) adalah himpunan bagian dari ruang sampel $\Omega$ (pada ruang tak terhitung, terbatas pada keluarga terukur $\mathcal{F}$). Peristiwa elementer memiliki tepat satu anggota [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ruang sampel berhingga berukuran $n = |\Omega|$, banyaknya seluruh himpunan bagian (himpunan kuasa $\mathcal{P}(\Omega)$) adalah $2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu $\Omega = \{1,2,3,4,5,6\}$: peristiwa muncul angka 5 adalah $E_1 = \{5\}$ (elementer), sedangkan muncul bilangan genap adalah $E_2 = \{2,4,6\}$ (majemuk). Banyaknya total peristiwa yang dapat dibentuk adalah $2^6 = 64$. Latihan: daftarkan peristiwa bilangan prima pada satu dadu.</p>
  <h4>Batas Cakupan</h4><p>Pada ruang sampel kontinu tak terhitung, detail aljabar sigma dijelaskan seperlunya pada Bab 3 tanpa pembuktian teori ukuran penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung ruang sampel Bab 1 menuju aksioma Kolmogorov Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peristiwa elementer $\{5\}$ dengan bilangan $5$ itu sendiri sehingga keliru saat menerapkan operasi himpunan.</p>
  </details>
  <details>
  <summary><h3>B. Operasi gabungan, irisan, dan selisih peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kata hubung logika (atau, dan, tetapi bukan) dengan operator himpunan $A \cup B$, $A \cap B$, dan $A \setminus B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat majemuk menjadi ekspresi himpunan dan menentukan anggotanya secara eksak [S1].</p>
  <h4>Poin bahasan</h4><p>Gabungan $A \cup B$ (minimal satu terjadi, atau inklusif); irisan $A \cap B$ (keduanya terjadi serentak); selisih $A \setminus B = A \cap B^c$ ($A$ terjadi tanpa $B$); perbedaan atau inklusif versus eksklusif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A, B \subseteq \Omega$: $A \cup B = \{\omega : \omega \in A \text{ atau } \omega \in B\}$; $A \cap B = \{\omega : \omega \in A \text{ dan } \omega \in B\}$; $A \setminus B = \{\omega : \omega \in A \text{ dan } \omega \notin B\}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk peristiwa eksklusif tepat satu dari $A$ atau $B$, gunakan selisih simetris: $A \triangle B = (A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu, misal $A = \{2, 4, 6\}$ (genap) dan $B = \{4, 5, 6\}$ (minimal 4). Maka $A \cup B = \{2, 4, 5, 6\}$, $A \cap B = \{4, 6\}$, $A \setminus B = \{2\}$, dan $A \triangle B = \{2, 5\}$. Latihan: hitung $B \setminus A$ dan nyatakan maknanya dalam kalimat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung peluang gabungan secara kuantitatif; fokus pada keanggotaan himpunan.</p>
  <h4>Keterkaitan</h4><p>Dasar sifat dasar peluang Bab 4 dan prinsip inklusi-eksklusi pada Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan kata 'atau' dalam teori peluang sebagai eksklusif padahal maknanya baku adalah inklusif ($A \cup B$).</p>
  </details>
  <details>
  <summary><h3>C. Komplemen dan hukum De Morgan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan komplemen $A^c$ dan hukum De Morgan untuk menyederhanakan negasi dari peristiwa gabungan maupun irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan negasi peristiwa majemuk memakai $(A \cup B)^c = A^c \cap B^c$ dan $(A \cap B)^c = A^c \cup B^c$ [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi komplemen $A^c = \Omega \setminus A$; hukum involusi $(A^c)^c = A$; hukum De Morgan untuk dua peristiwa dan $n$ peristiwa; penerjemahan kalimat 'tidak ada satu pun' dan 'tidak keduanya'.</p>
  <h4>Definisi &amp; notasi</h4><p>Komplemen $A^c$ adalah himpunan seluruh titik sampel di $\Omega$ yang tidak berada di dalam $A$, sehingga $A \cup A^c = \Omega$ dan $A \cap A^c = \emptyset$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum De Morgan: $(\bigcup_{i=1}^n A_i)^c = \bigcap_{i=1}^n A_i^c$ dan $(\bigcap_{i=1}^n A_i)^c = \bigcup_{i=1}^n A_i^c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $A_i$ adalah peristiwa komponen ke-$i$ rusak ($i=1,2,3$). Peristiwa 'tidak ada komponen rusak' adalah $A_1^c \cap A_2^c \cap A_3^c = (A_1 \cup A_2 \cup A_3)^c$. Peristiwa 'tidak semua komponen rusak' adalah $(A_1 \cap A_2 \cap A_3)^c = A_1^c \cup A_2^c \cup A_3^c$. Latihan: terapkan hukum De Morgan untuk menyederhanakan $((A \cup B)^c \cap C)^c$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian induksi transfinite; fokus pada gabungan berhingga dan tercacah.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi aturan komplemen $P(A^c) = 1 - P(A)$ pada Bab 4 dan strategi 'paling sedikit satu' di Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menulis $(A \cup B)^c = A^c \cup B^c$ atau $(A \cap B)^c = A^c \cap B^c$ tanpa membalik operator himpunan.</p>
  </details>
  <details>
  <summary><h3>D. Diagram Venn untuk memvalidasi relasi peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram Venn 2 dan 3 lingkaran untuk memetakan daerah saling lepas dan menguji kesetaraan identitas himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempartisi diagram Venn menjadi wilayah atomik yang saling lepas dan memverifikasi identitas distributif [S1].</p>
  <h4>Poin bahasan</h4><p>Empat wilayah atomik pada diagram Venn 2 himpunan ($A\cap B, A\cap B^c, A^c\cap B, A^c\cap B^c$); delapan wilayah atomik pada 3 himpunan; pemetaan arsiran untuk menguji hukum distributif $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi ruang sampel oleh $A$ dan $B$ membagi $\Omega$ menjadi $2^2 = 4$ daerah saling lepas yang gabungannya sama dengan $\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji $L = R$, beri nomor setiap daerah atomik ($1$ sampai $4$ atau $1$ sampai $8$), lalu daftar himpunan nomor yang termasuk di $L$ dan $R$. Identitas sah jika dan hanya jika daftar nomor identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua himpunan, beri label: (1) $A \cap B^c$, (2) $A \cap B$, (3) $A^c \cap B$, (4) $A^c \cap B^c$. Maka $A = \{1,2\}$, $B = \{2,3\}$, $A \cup B = \{1,2,3\}$, dan $(A \cup B)^c = \{4\} = A^c \cap B^c$. Latihan: verifikasi $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$ memakai 8 nomor daerah.</p>
  <h4>Batas Cakupan</h4><p>Diagram Venn lingkaran sederhana sulit dibaca untuk lebih dari 3 peristiwa; untuk $n \ge 4$ gunakan aljabar himpunan.</p>
  <h4>Keterkaitan</h4><p>Alat bantu visual langsung bagi Bab 5 (kejadian saling lepas) dan Bab 17 (tabel peristiwa).</p>
  <h4>Kesalahan umum</h4><p>Menggambar dua lingkaran terpisah untuk peristiwa umum yang sebenarnya mungkin memiliki irisan tak kosong.</p>
  </details>
  <details>
  <summary><h3>E. Relasi himpunan bagian dan peristiwa berimplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan makna logis 'jika $A$ terjadi maka $B$ pasti terjadi' dengan relasi $A \subseteq B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali implikasi antarperistiwa dan menyederhanakan $A \cap B$ serta $A \cup B$ ketika $A \subseteq B$ [S3].</p>
  <h4>Poin bahasan</h4><p>Arti $A \subseteq B$; konsekuensi aljabar $A \cap B = A$ dan $A \cup B = B$; sifat monotonisitas yang kelak memberi $P(A) \le P(B)$; dekomposisi $B = A \cup (B \setminus A)$ sebagai gabungan saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa $A$ mengimplikasikan peristiwa $B$ (ditulis $A \subseteq B$) apabila setiap titik sampel $\omega \in A$ juga memenuhi $\omega \in B$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $A \subseteq B$, maka $B$ selalu dapat dipecah menjadi dua bagian saling lepas: $B = A \sqcup (B \setminus A)$, dengan $A \cap (B \setminus A) = \emptyset$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu, misal $A = \{6\}$ (muncul 6) dan $B = \{2, 4, 6\}$ (muncul genap). Jelas $A \subseteq B$, sehingga $A \cap B = \{6\} = A$, $A \cup B = \{2, 4, 6\} = B$, dan $B \setminus A = \{2, 4\}$. Latihan: jika $A$ adalah lulus dengan nilai $\ge 85$ dan $B$ adalah lulus dengan nilai $\ge 70$, nyatakan $A \cup B$ dan $A \cap B$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implikasi kausalitas fisik; hanya relasi keanggotaan himpunan.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung pembuktian sifat monotonisitas $P(A) \le P(B)$ pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah inklusi $A \subseteq B$ menjadi $B \subseteq A$ (misal menganggap setiap bilangan genap pasti sama dengan 6).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aksioma Kolmogorov</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka aksiomatik modern teori peluang oleh Andrey Kolmogorov (1933) yang menyatukan seluruh tafsiran peluang dalam satu fondasi matematis konsisten.</p>
  <details>
  <summary><h3>A. Ruang peluang $(\Omega, \mathcal{F}, P)$ dan peran aljabar sigma</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tiga komponen pembentuk ruang peluang modern agar ukuran peluang terdefinisi secara bebas paradoks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga syarat aljabar sigma $\mathcal{F}$ dan peran masing-masing komponen dalam tripel $(\Omega, \mathcal{F}, P)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Ruang sampel $\Omega$; keluarga peristiwa $\mathcal{F}$ (algebra sigma: memuat $\Omega$, tertutup terhadap komplemen, tertutup terhadap gabungan tercacah); fungsi peluang $P: \mathcal{F} \to [0,1]$; mengapa untuk ruang berhingga cukup dipakai $\mathcal{F} = \mathcal{P}(\Omega)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\mathcal{F} \subseteq \mathcal{P}(\Omega)$ adalah aljabar sigma ($\sigma$-algebra) apabila: (1) $\Omega \in \mathcal{F}$, (2) jika $A \in \mathcal{F}$ maka $A^c \in \mathcal{F}$, dan (3) jika $A_1, A_2, ... \in \mathcal{F}$ maka $\bigcup_{i=1}^\infty A_i \in \mathcal{F}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sebuah koleksi $\mathcal{F}$ merupakan $\sigma$-algebra: uji ketiga syarat satu per satu; misalnya untuk $\Omega = \{1,2,3\}$, $\mathcal{F} = \{\emptyset, \{1\}, \{2,3\}, \Omega\}$ sah, sedangkan $\{\emptyset, \{1\}, \Omega\}$ gagal syarat komplemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\Omega = \{a, b, c, d\}$, keluarga terkecil yang memuat $\{a\}$ dan $\{b\}$ adalah $\sigma(\{a\}, \{b\}) = \{\emptyset, \{a\}, \{b\}, \{a,b\}, \{c,d\}, \{a,c,d\}, \{b,c,d\}, \Omega\}$ yang berisi $2^3 = 8$ peristiwa (partisi oleh $\{a\}, \{b\}, \{c,d\}$). Latihan: berapa anggota aljabar sigma terkecil pada $\Omega = \{1,2,3\}$ yang memuat $\{1,2\}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan keberadaan himpunan non-terukur Vitali; pembahasan bersifat pengantar intuitif menuju teori ukuran.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan definisi peristiwa Bab 2 menjadi domain resmi bagi fungsi $P$ pada subbab berikut [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan kuasa selalu cukup untuk menetapkan peluang seragam kontinu pada interval $[0, 1]$ tanpa aljabar Borel.</p>
  </details>
  <details>
  <summary><h3>B. Tiga aksioma Kolmogorov</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aksioma non-negativitas, normalisasi, dan aditivitas tercacah sebagai hukum dasar seluruh teori peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ketiga aksioma Kolmogorov dan memeriksa apakah suatu fungsi bobot memenuhi ketiganya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Aksioma 1 (Non-negativitas): $P(A) \ge 0$; Aksioma 2 (Normalisasi): $P(\Omega) = 1$; Aksioma 3 (Aditivitas tercacah): untuk barisan $A_1, A_2, ...$ saling lepas berpasangan, $P(\bigcup_{i=1}^\infty A_i) = \sum_{i=1}^\infty P(A_i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi peluang (probability measure) adalah pemetaan $P: \mathcal{F} \to \mathbb{R}$ yang memenuhi ketiga aksioma Kolmogorov [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek validitas pada ruang berhingga $\Omega = \{\omega_1, ..., \omega_n\}$: cukup verifikasi $p_i = P(\{\omega_i\}) \ge 0$ untuk semua $i$ dan $\sum_{i=1}^n p_i = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dadu tidak seimbang dengan bobot $p_1=0{,}10$, $p_2=0{,}15$, $p_3=0{,}20$, $p_4=0{,}20$, $p_5=0{,}15$, $p_6=0{,}20$: semua $p_i \ge 0$ dan jumlahnya $0{,}10+0{,}15+0{,}20+0{,}20+0{,}15+0{,}20 = 1{,}00$, maka sah. Peluang genap adalah $0{,}15+0{,}20+0{,}20 = 0{,}55$. Latihan: tentukan nilai $k$ agar $p_i = k i$ untuk $i=1,2,3,4$ menjadi ukuran peluang yang sah.</p>
  <h4>Batas Cakupan</h4><p>Aksioma tidak menentukan nilai angka $p_i$ mana yang 'benar' di dunia nyata; penugasan angka berasal dari tafsiran klasik, frekuentis, atau subjektif (Bab 7 sampai 9).</p>
  <h4>Keterkaitan</h4><p>Menjadi satu-satunya sumber penurunan seluruh sifat dasar pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang gabungan dengan menjumlahkan $P(A) + P(B)$ padahal $A$ dan $B$ tidak saling lepas.</p>
  </details>
  <details>
  <summary><h3>C. Aditivitas berhingga sebagai akibat aksioma ketiga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan $P(A \cup B) = P(A) + P(B)$ untuk dua kejadian saling lepas dari aditivitas tercacah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $P(\emptyset) = 0$ dan aditivitas berhingga langsung dari ketiga aksioma Kolmogorov [S3].</p>
  <h4>Poin bahasan</h4><p>Trik memilih $A_i = \emptyset$ untuk seluruh $i$; pembuktian $P(\emptyset) = \sum_{i=1}^\infty P(\emptyset) \implies P(\emptyset) = 0$; pembuktian $P(\bigcup_{i=1}^n A_i) = \sum_{i=1}^n P(A_i)$ dengan mengisi ekor himpunan kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Aditivitas berhingga menyatakan bahwa untuk sejumlah berhingga peristiwa saling lepas berpasangan $A_1, ..., A_n$, peluang gabungannya sama dengan jumlah peluang masing-masing [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih barisan $A_1 = A, A_2 = B, A_3 = A_4 = ... = \emptyset$. Semua saling lepas berpasangan. Aksioma 3 memberi $P(A \cup B) = P(A) + P(B) + \sum_{i=3}^\infty 0 = P(A) + P(B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dadu tak seimbang di subbab sebelumnya, peristiwa $A=\{1,2\}$ dan $B=\{5,6\}$ saling lepas, sehingga $P(A \cup B) = (0{,}10+0{,}15) + (0{,}15+0{,}20) = 0{,}25 + 0{,}35 = 0{,}60$. Latihan: buktikan $P(A \cup B \cup C) = P(A) + P(B) + P(C)$ bila ketiganya saling lepas berpasangan.</p>
  <h4>Batas Cakupan</h4><p>Sebaliknya, aditivitas berhingga saja belum tentu menjamin aditivitas tercacah pada ruang sampel tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyambung aksioma di subbab sebelumnya ke Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $P(\emptyset) = 0$ sebagai aksioma keempat yang berdiri sendiri padahal ia adalah teorema turunan dari Aksioma 3.</p>
  </details>
  <details>
  <summary><h3>D. Menugaskan bobot peluang pada ruang diskrit tercacah</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa barisan peluang tak hingga seperti $p_k = (1/2)^k$ memenuhi aksioma normalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi ukuran peluang sah pada ruang $\Omega = \mathbb{N}$ menggunakan deret konvergen tak negatif [S2].</p>
  <h4>Poin bahasan</h4><p>Penggunaan deret geometri $\sum_{k=1}^\infty p (1-p)^{k-1} = 1$; penggunaan deret Poisson $\sum_{k=0}^\infty e^{-\lambda} \frac{\lambda^k}{k!} = 1$; ketiadaan distribusi seragam pada $\mathbb{N}$ akibat kontradiksi aditivitas tercacah.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi massa peluang (probability mass function) diskrit adalah barisan $(p_k)_{k \in \Omega}$ dengan $p_k \ge 0$ dan $\sum_{k \in \Omega} p_k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $A \subseteq \mathbb{N}$, tetapkan $P(A) = \sum_{k \in A} p_k$. Karena deret tak negatif, urutan penjumlahan tidak memengaruhi nilai akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk percobaan melempar koin seimbang hingga muncul angka pertama kali, $p_k = (1/2)^k$ ($k = 1, 2, 3, ...$). Jumlah totalnya $\frac{1/2}{1 - 1/2} = 1$. Peluang muncul angka pada lemparan genap adalah $\sum_{m=1}^\infty (1/2)^{2m} = \frac{1/4}{1 - 1/4} = 1/3$. Latihan: hitung peluang angka pertama muncul pada lemparan $\ge 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi variabel acak secara penuh; fokus pada verifikasi aksioma Kolmogorov.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan ruang sampel tak berhingga tercacah pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menetapkan bobot sama $p_k = c > 0$ untuk seluruh bilangan asli $k \in \mathbb{N}$ sehingga jumlahnya divergen ke tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Menguji konsistensi penugasan peluang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar uji tiga detik untuk menolak klaim penugasan peluang yang bertentangan dengan aksioma Kolmogorov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan kontradiksi aksioma pada tabel atau kalimat peluang yang tidak konsisten [S1].</p>
  <h4>Poin bahasan</h4><p>Uji nilai di luar $[0,1]$; uji jumlah partisi $\neq 1$; uji pelanggaran $P(A) \le P(B)$ saat $A \subseteq B$; uji pelanggaran $P(A \cap B) \le \min(P(A), P(B))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penugasan peluang disebut inkonsisten (incoherent) apabila ia melanggar minimal satu aksioma atau teorema turunan Kolmogorov.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $P(A) + P(B) > 1$, maka $A$ dan $B$ tidak mungkin saling lepas dan harus memenuhi $P(A \cap B) \ge P(A) + P(B) - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan menyatakan peluang hujan di pagi hari $0{,}70$, sore hari $0{,}60$, dan peluang hujan pada pagi sekaligus sore hanya $0{,}20$. Ini mustahil karena $P(A \cap B) \ge 0{,}70 + 0{,}60 - 1 = 0{,}30 > 0{,}20$. Latihan: periksa apakah $P(A)=0{,}4$, $P(B)=0{,}5$, $P(A \cup B)=0{,}95$ konsisten.</p>
  <h4>Batas Cakupan</h4><p>Uji konsistensi hanya mengecek koherensi matematis, bukan akurasi prediksi terhadap kenyataan.</p>
  <h4>Keterkaitan</h4><p>Dasar penting untuk audit kesalahan umum Bab 12 dan penilaian subjektif Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek setiap angka berada di $[0,1]$ tanpa menguji batas bawah irisan $P(A)+P(B)-1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sifat dasar peluang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan sifat-sifat operasional utama dari aksioma Kolmogorov: aturan komplemen, batas atas 1, monotonisitas, aturan selisih, serta rumus gabungan dua peristiwa.</p>
  <details>
  <summary><h3>A. Aturan komplemen $P(A^c) = 1 - P(A)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan menerapkan aturan komplemen untuk menyederhanakan perhitungan peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $P(A^c) = 1 - P(A)$ dan menggunakannya pada masalah peluang tidak terjadi [S2].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\Omega = A \cup A^c$ dengan $A \cap A^c = \emptyset$; penerapan Aksioma 2 dan 3; akibat langsung $P(A) \le 1$ untuk setiap peristiwa $A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang komplemen $P(A^c)$ adalah peluang bahwa peristiwa $A$ tidak terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$1 = P(\Omega) = P(A \cup A^c) = P(A) + P(A^c) \implies P(A^c) = 1 - P(A)$. Karena $P(A^c) \ge 0$, diperoleh $0 \le P(A) \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang sebuah paket tiba terlambat adalah $0{,}18$, maka peluang tiba tepat waktu atau lebih cepat adalah $1 - 0{,}18 = 0{,}82$. Latihan: jika peluang tidak ada kesalahan cetak adalah $0{,}93$, berapa peluang muncul minimal satu kesalahan cetak?</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan strategi komplemen untuk gabungan $n$ peristiwa (dibahas khusus di Buku 03).</p>
  <h4>Keterkaitan</h4><p>Turunan langsung pertama dari aksioma Bab 3 dan dipakai luas di seluruh seri Probabilitas.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan komplemen selalu mudah dihitung padahal pada kasus tertentu justru peristiwa langsungnya lebih sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Aturan selisih dan sifat monotonisitas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $P(B \setminus A) = P(B) - P(A \cap B)$ serta implikasi $A \subseteq B \implies P(A) \le P(B)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang tepat satu peristiwa terjadi dan membandingkan peluang peristiwa berinklusi [S3].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi saling lepas $B = (A \cap B) \sqcup (B \setminus A)$; penurunan $P(B \setminus A) = P(B) - P(A \cap B)$; kasus khusus $A \subseteq B$ memberi $P(B \setminus A) = P(B) - P(A) \ge 0 \implies P(A) \le P(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Monotonisitas ukuran peluang menyatakan bahwa peristiwa yang lebih sempit ($A \subseteq B$) tidak pernah memiliki peluang lebih besar daripada peristiwa yang lebih luas ($B$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(B \setminus A) = P(B) - P(A \cap B)$. Jika $A \subseteq B$, maka $P(A) \le P(B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui peluang pelanggan membeli kopi $P(K) = 0{,}65$, membeli roti $P(R) = 0{,}40$, dan membeli keduanya $P(K \cap R) = 0{,}25$. Peluang pelanggan membeli kopi saja tanpa roti adalah $P(K \setminus R) = 0{,}65 - 0{,}25 = 0{,}40$. Latihan: hitung $P(R \setminus K)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ruang peluang Kolmogorov tunggal; tidak berlaku pada fungsi keanggotaan fuzzy tanpa penyesuaian.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan dekomposisi himpunan Bab 2 dan mempersiapkan rumus gabungan subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(B \setminus A) = P(B) - P(A)$ tanpa memeriksa apakah $A \subseteq B$ benar berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Aturan penjumlahan dua peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ untuk sebarang dua peristiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menghitung peluang gabungan dua peristiwa tanpa menghitung ganda irisannya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $A \cup B = A \sqcup (B \setminus A)$; substitusi $P(B \setminus A) = P(B) - P(A \cap B)$; alasan pengurangan $P(A \cap B)$ karena terhitung dua kali pada $P(A) + P(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penjumlahan umum (general addition rule) menghitung peluang terjadinya sekurang-kurangnya satu dari dua peristiwa $A$ dan $B$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Akibatnya, $P(A \cup B) \le P(A) + P(B)$ (subaditivitas untuk dua peristiwa).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari satu dek 52 kartu remi, peluang menarik kartu As ($A$, $4/52$) atau kartu Sekop ($B$, $13/52$) dengan irisan As Sekop ($1/52$) adalah $P(A \cup B) = \frac{4}{52} + \frac{13}{52} - \frac{1}{52} = \frac{16}{52} = \frac{4}{13}$. Latihan: hitung peluang menarik kartu merah atau kartu bergambar ($J, Q, K$).</p>
  <h4>Batas Cakupan</h4><p>Perluasan penuh ke tiga dan $n$ peristiwa (prinsip inklusi-eksklusi) dibahas mendalam pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Jembatan utama menuju perbandingan dengan peristiwa saling lepas di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi irisan saat kedua peristiwa memiliki tumpang tindih sehingga hasil peluang dapat melebihi $1$.</p>
  </details>
  <details>
  <summary><h3>D. Pertidaksamaan Boole dan Bonferroni sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memberikan batas atas dan batas bawah peluang gabungan serta irisan saat informasi irisan tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan interval nilai mungkin untuk $P(A \cup B)$ dan $P(A \cap B)$ memakai batas Boole-Bonferroni [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Batas atas union bound (Boole): $P(\bigcup_{i=1}^n A_i) \le \sum_{i=1}^n P(A_i)$; batas bawah Bonferroni untuk irisan dua peristiwa: $P(A \cap B) \ge P(A) + P(B) - 1$; gabungan batas atas dan bawah $\max(0, P(A)+P(B)-1) \le P(A \cap B) \le \min(P(A), P(B))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertidaksamaan Boole (union bound) menyatakan peluang gabungan tidak pernah melebihi jumlah peluang masing-masing anggota, terlepas dari ketergantungan antarperistiwa [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\max(P(A), P(B)) \le P(A \cup B) \le \min(1, P(A) + P(B))$ dan $\max(0, P(A) + P(B) - 1) \le P(A \cap B) \le \min(P(A), P(B))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $P(A) = 0{,}65$ dan $P(B) = 0{,}55$, tanpa mengetahui ketergantungan keduanya kita tetap pasti bahwa $0{,}20 \le P(A \cap B) \le 0{,}55$ dan $0{,}65 \le P(A \cup B) \le 1{,}00$. Latihan: tentukan rentang nilai $P(A \cap B)$ jika $P(A) = 0{,}80$ dan $P(B) = 0{,}70$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam pertidaksamaan probabilistik lanjut (Markov, Chebyshev) dibahas di rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung sifat monotonisitas dan penjumlahan untuk mengaudit data tak lengkap pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas Bonferroni $P(A)+P(B)-1$ hanya berlaku jika $A$ dan $B$ saling bebas.</p>
  </details>
  <details>
  <summary><h3>E. Kekontinuan ukuran peluang untuk barisan monoton</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sifat $\lim P(A_n) = P(\lim A_n)$ bagi barisan peristiwa naik dan turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan sifat kekontinuan dari bawah dan dari atas untuk menghitung peluang kejadian batas [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Barisan naik $A_1 \subseteq A_2 \subseteq ...$ dengan limit $\bigcup_{n=1}^\infty A_n$; barisan turun $B_1 \supseteq B_2 \supseteq ...$ dengan limit $\bigcap_{n=1}^\infty B_n$; bukti singkat dengan mendekomposisi menjadi cincin saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi peluang $P$ disebut kontinu dari bawah bila $P(\bigcup_{n=1}^\infty A_n) = \lim_{n\to\infty} P(A_n)$ untuk setiap barisan peristiwa naik [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $C_1 = A_1$ dan $C_k = A_k \setminus A_{k-1}$ ($k \ge 2$): $P(\bigcup A_n) = \sum P(C_k) = \lim_{n\to\infty} \sum_{k=1}^n P(C_k) = \lim_{n\to\infty} P(A_n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang terjadinya kegagalan dalam selang $[0, n]$ adalah $P(A_n) = 1 - e^{-n/10}$, maka peluang kegagalan pada akhirnya terjadi ($\bigcup_{n=1}^\infty A_n$) adalah $\lim_{n\to\infty} (1 - e^{-n/10}) = 1$. Latihan: hitung peluang sistem bertahan selamanya jika $P(B_n) = \frac{1}{n+1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lema Borel-Cantelli penuh maupun limit superior/inferior kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyambung aditivitas tercacah Bab 3 menuju ruang sampel tak berhingga Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda limit dan peluang pada barisan himpunan yang tidak monoton tanpa verifikasi teorema kekontinuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Peluang kejadian saling lepas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami sifat kejadian saling lepas (mutually exclusive) dan partisi ruang sampel, serta membedakannya secara tegas dari kejadian saling bebas (independent).</p>
  <details>
  <summary><h3>A. Definisi dan uji kejadian saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kapan dua atau lebih peristiwa tidak dapat terjadi bersamaan ($A \cap B = \emptyset$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah sekelompok peristiwa saling lepas berpasangan dan menghitung peluang gabungannya [S2].</p>
  <h4>Poin bahasan</h4><p>Kondisi $A \cap B = \emptyset$; perbedaan saling lepas berpasangan (pairwise disjoint) versus irisan bersama kosong ($A \cap B \cap C = \emptyset$); sifat $P(A \cup B) = P(A) + P(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua peristiwa $A$ dan $B$ disebut saling lepas (mutually exclusive) apabila irisan keduanya kosong: $A \cap B = \emptyset$, yang mengakibatkan $P(A \cap B) = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k$ peristiwa saling lepas berpasangan $A_1, ..., A_k$: $P(A_1 \cup ... \cup A_k) = \sum_{i=1}^k P(A_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu, $A = \{1, 2\}$, $B = \{3, 4\}$, dan $C = \{5\}$ saling lepas berpasangan sehingga $P(A \cup B \cup C) = 2/6 + 2/6 + 1/6 = 5/6$. Namun pada dua pelemparan koin, $A = \{\text{koin 1 } A\}$, $B = \{\text{koin 2 } A\}$, $C = \{\text{hasil sama}\}$ memiliki $A \cap B \cap C = \{(A,A)\} \neq \emptyset$ dan jelas tidak saling lepas. Latihan: beri contoh tiga peristiwa yang $A \cap B \cap C = \emptyset$ tetapi tidak saling lepas berpasangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi formal saling bebas bersyarat; pembedaan awal dibahas pada subbab 5.D.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung aturan penjumlahan Bab 4 pada kasus irisan kosong.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa $P(A \cap B) = 0$ selalu berarti $A \cap B = \emptyset$; pada ruang kontinu, satu titik punya peluang nol namun bukan himpunan kosong.</p>
  </details>
  <details>
  <summary><h3>B. Partisi ruang sampel dan jumlah peluang satu</h3></summary>
  <p><strong>Catatan:</strong> Membagi ruang sampel menjadi kelompok-kelompok saling lepas yang mencakup seluruh kemungkinan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk partisi $\{B_1, ..., B_m\}$ dari $\Omega$ dan mendekomposisi sebarang peristiwa $A$ ke dalam partisi tersebut [S1].</p>
  <h4>Poin bahasan</h4><p>Dua syarat partisi: $B_i \cap B_j = \emptyset$ ($i \neq j$) dan $\bigcup_{i=1}^m B_i = \Omega$; dekomposisi $A = \bigsqcup_{i=1}^m (A \cap B_i)$; identitas $P(A) = \sum_{i=1}^m P(A \cap B_i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\{B_1, ..., B_m\}$ disebut partisi dari $\Omega$ apabila setiap dua anggotanya saling lepas dan gabungan seluruh anggotanya sama dengan $\Omega$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap peristiwa $A \subseteq \Omega$ dan partisi $\{B_i\}$: $P(A) = \sum_{i=1}^m P(A \cap B_i)$ serta $\sum_{i=1}^m P(B_i) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dek 52 kartu, keempat jenis kartu $\{\text{Sekop}, \text{Hati}, \text{Wajik}, \text{Keriting}\}$ membentuk partisi dengan peluang masing-masing $13/52 = 1/4$. Untuk peristiwa $A = \{\text{kartu bergambar}\}$, $P(A) = 3/52 + 3/52 + 3/52 + 3/52 = 12/52 = 3/13$. Latihan: bentuk partisi dua kelompok untuk ruang sampel dua dadu.</p>
  <h4>Batas Cakupan</h4><p>Belum menggunakan bentuk peluang bersyarat $P(A|B_i)P(B_i)$ (dibahas di rumpun/buku peluang bersyarat).</p>
  <h4>Keterkaitan</h4><p>Dasar penting bagi tabel peristiwa Bab 17 dan hukum peluang total di buku selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan peluang kelompok yang tumpang tindih atau melewatkan satu kategori sisa sehingga jumlahnya tidak sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung peluang gabungan kategori berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Memecah peristiwa berjenjang (seperti 'skor minimal 80' atau 'umur 20 sampai 40') menjadi kategori saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang rentang nilai diskrit maupun kontinu dari distribusi kategori saling lepas [S2].</p>
  <h4>Poin bahasan</h4><p>Penyusunan rentang nilai tak tumpang tindih; contoh distribusi nilai huruf, golongan cacat produksi, dan jumlah klaim asuransi; penggunaan komplemen bila rentang target terlalu panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi kategori berjenjang menyatakan suatu peristiwa sebagai gabungan berhingga interval atau kelas yang saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\Omega$ terpartisi atas kelas $C_1, ..., C_k$, maka $P(\text{minimal kelas } r) = \sum_{i=r}^k P(C_i) = 1 - \sum_{i=1}^{r-1} P(C_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Distribusi cacat pada papan sirkuit: 0 cacat ($0{,}72$), 1 cacat ($0{,}18$), 2 cacat ($0{,}07$), dan $\ge 3$ cacat ($0{,}03$). Peluang maksimal 1 cacat adalah $0{,}72 + 0{,}18 = 0{,}90$. Peluang minimal 1 cacat adalah $1 - 0{,}72 = 0{,}28$. Latihan: hitung peluang tepat 1 atau 2 cacat.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bobot kategori telah diberikan atau diestimasi secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar intuitif bagi fungsi distribusi kumulatif (CDF) di rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik batas (seperti $1$ cacat) ke dalam dua penjumlahan bertetangga saat menghitung peluang 'kurang dari atau lebih dari'.</p>
  </details>
  <details>
  <summary><h3>D. Saling lepas versus saling bebas (pembedaan konseptual)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan salah kaprah paling umum dalam pengantar peluang antara saling lepas dan saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa dua peristiwa berpeluang positif yang saling lepas tidak pernah saling bebas [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Saling lepas adalah sifat himpunan ($A \cap B = \emptyset$); saling bebas adalah sifat ukuran peluang ($P(A \cap B) = P(A) P(B)$); bukti singkat: jika $P(A) > 0, P(B) > 0$ dan $A \cap B = \emptyset$, maka $P(A \cap B) = 0 \neq P(A)P(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua peristiwa disebut saling bebas secara statistik apabila $P(A \cap B) = P(A) P(B)$, sedangkan saling lepas berarti $A \cap B = \emptyset$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $P(A) > 0$ dan $P(B) > 0$: jika saling lepas, terjadinya $A$ membuat peluang terjadinya $B$ menjadi tepat $0$ (sangat bergantung negatif!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu, $A = \{1, 2\}$ ($P=1/3$) dan $B = \{3, 4\}$ ($P=1/3$) saling lepas ($P(A \cap B) = 0$), namun tidak saling bebas karena $P(A)P(B) = 1/9 \neq 0$. Sebaliknya, $C = \{2, 4, 6\}$ ($P=1/2$) dan $D = \{1, 2\}$ ($P=1/3$) memiliki $P(C \cap D) = P(\{2\}) = 1/6 = (1/2)(1/3)$ sehingga saling bebas namun tidak saling lepas. Latihan: kapan dua peristiwa dapat sekaligus saling lepas dan saling bebas?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam kebebasan bersyarat dan barisan peristiwa bebas ditempatkan di buku khusus peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kesalahan fatal pada Bab 12 dan seluruh perhitungan peluang majemuk.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $P(A \cup B) = P(A) + P(B)$ untuk dua peristiwa saling bebas, atau $P(A \cap B) = P(A)P(B)$ untuk dua peristiwa saling lepas.</p>
  </details>
  <details>
  <summary><h3>E. Peluang komplementer dan batas kesalahan total</h3></summary>
  <p><strong>Catatan:</strong> Memecah peristiwa kegagalan total ke dalam mode kegagalan saling lepas untuk audit mutu dan keandalan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempartisi kejadian gagal menjadi sub-mode saling lepas dan menghitung peluang sukses sistem [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi mode kegagalan tunggal eksklusif; pengecekan apakah dua mode kegagalan dapat muncul bersamaan; penerapan aturan $P(\text{sukses}) = 1 - \sum P(\text{mode gagal}_i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi mode kegagalan saling lepas membagi peristiwa gagal sistem menjadi kategori penyebab utama yang tidak tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah produk ditolak karena tepat salah satu alasan $D_1, D_2, D_3$ yang saling lepas, maka $P(\text{ditolak}) = P(D_1) + P(D_2) + P(D_3)$ dan $P(\text{diterima}) = 1 - P(\text{ditolak})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian kabel mencatat cacat putus ($0{,}02$), cacat isolasi ($0{,}03$), dan cacat konektor ($0{,}01$) yang tidak pernah terjadi bersamaan pada satu sampel. Peluang kabel diterima adalah $1 - (0{,}02 + 0{,}03 + 0{,}01) = 0{,}94$. Latihan: mengapa rumus itu gagal jika 0,005 sampel mengalami cacat putus dan isolasi sekaligus?</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan diagram blok keandalan seri-paralel dengan komponen saling bebas.</p>
  <h4>Keterkaitan</h4><p>Aplikasi industri sederhana yang menyiapkan kajian kasus kerusakan Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase kategori cacat yang diperoleh dari survei multi-jawaban (bukan saling lepas).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ruang sampel berhingga dan tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan ruang sampel berhingga, tak berhingga tercacah, dan tak berhingga tak tercacah (kontinu), serta implikasinya terhadap penugasan peluang.</p>
  <details>
  <summary><h3>A. Ruang sampel berhingga dan fungsi massa berhingga</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji ruang sampel dengan $|\Omega| = n < \infty$ dan syarat cukup untuk menentukan ukuran peluangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan keabsahan model peluang pada ruang berhingga hanya dari vektor bobot $(p_1, ..., p_n)$ [S1].</p>
  <h4>Poin bahasan</h4><p>Sifat tertutup terhadap semua operasi himpunan bagian; penentuan $P(A) = \sum_{\omega \in A} P(\{\omega\})$; perbandingan kasus seragam $p_i = 1/n$ versus non-seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang sampel $\Omega$ disebut berhingga (finite) apabila terdapat bilangan asli $n$ dan bijeksi antara $\Omega$ dan $\{1, 2, ..., n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan $\Omega = \{\omega_1, ..., \omega_n\}$ dan $p_i \ge 0$ dengan $\sum_{i=1}^n p_i = 1$, maka untuk setiap $A \subseteq \Omega$, $P(A) = \sum_{\omega_i \in A} p_i$ membentuk ukuran peluang unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemintal tiga warna dengan luas sudut $90^\circ, 120^\circ, 150^\circ$, bobot peluangnya adalah $(1/4, 1/3, 5/12)$ yang berjumlah tepat $1$. Peluang bukan warna pertama adalah $1/3 + 5/12 = 3/4$. Latihan: hitung peluang muncul warna kedua atau ketiga jika sudutnya $60^\circ, 100^\circ, 200^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompleksitas algoritma pencacahan untuk $n$ sangat besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi wadah resmi peluang klasik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai bobot seragam $1/3$ pada pemintal dengan luas juring tidak sama.</p>
  </details>
  <details>
  <summary><h3>B. Ruang sampel tak berhingga tercacah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis percobaan tanpa batas atas jumlah langkah seperti melempar koin sampai muncul angka pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar ruang sampel tak berhingga tercacah dan menghitung peluang memakai deret geometri atau teleskopik [S2].</p>
  <h4>Poin bahasan</h4><p>Pengertian kardinalitas tercacah (dapat dipasangkan satu-satu dengan $\mathbb{N}$); contoh percobaan waktu tunggu diskrit; konvergensi jumlah bobot ke $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang sampel $\Omega$ disebut tak berhingga tercacah (countably infinite) apabila dapat didaftar sebagai barisan tak berakhir $\{\omega_1, \omega_2, \omega_3, ...\}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk percobaan gagal-hingga-sukses dengan peluang sukses $p \in (0,1)$, $P(\{k\}) = (1-p)^{k-1} p$ untuk $k \in \mathbb{N}$. Cek: $\sum_{k=1}^\infty (1-p)^{k-1} p = \frac{p}{1-(1-p)} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dadu seimbang dilempar hingga muncul angka 6 ($p = 1/6$), peluang butuh paling banyak 3 lemparan adalah $P(\{1,2,3\}) = \frac{1}{6} + \frac{5}{36} + \frac{25}{216} = \frac{91}{216} \approx 0{,}4213$. Latihan: hitung peluang angka 6 baru muncul setelah minimal 4 lemparan.</p>
  <h4>Batas Cakupan</h4><p>Sifat ekspektasi dan varians distribusi geometrik dibahas mendalam pada rumpun 02 (Variabel Acak Diskrit).</p>
  <h4>Keterkaitan</h4><p>Menerapkan aditivitas tercacah Bab 3 dalam model waktu tunggu nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang tidak pernah muncul angka 6 bernilai positif kecil padahal limit $(5/6)^n$ menuju tepat $0$.</p>
  </details>
  <details>
  <summary><h3>C. Ruang sampel kontinu (tak tercacah)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan ruang sampel berupa interval real $[a,b]$ atau wilayah bidang $\mathbb{R}^2$ tempat setiap titik tunggal berpeluang nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa peluang pada interval kontinu dihitung dari rasio panjang/luas (peluang geometris), bukan jumlah titik [S3].</p>
  <h4>Poin bahasan</h4><p>Pengertian tak tercacah; paradoks mengapa $P(\{x\}) = 0$ tetap menghasilkan $P([a,b]) > 0$; pengenalan awal peluang geometris seragam sebagai rasio ukuran Lebesgue (panjang, luas, atau volume).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang sampel kontinu $\Omega \subseteq \mathbb{R}^d$ bervolume terbatas positif, peluang geometris seragam untuk daerah terukur $A \subseteq \Omega$ didefinisikan sebagai $P(A) = \frac{\text{ukuran}(A)}{\text{ukuran}(\Omega)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk interval 1D $\Omega = [a, b]$: $P([c, d]) = \frac{d - c}{b - a}$ dengan $a \le c \le d \le b$. Untuk 2D: gunakan rasio luas daerah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kereta tiba secara seragam pada selang $[0, 12]$ menit, peluang kereta tiba tepat di menit ke-5 adalah $0$, sedangkan peluang tiba antara menit ke-3 dan ke-7 adalah $\frac{7-3}{12} = \frac{1}{3}$. Latihan: dua titik dipilih seragam di $[0, 1]$; apa rasio luas untuk masalah pertemuan (masalah dua sahabat)?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral Lebesgue atau densitas tak seragam (dibahas di rumpun 03).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3 mengenai perbedaan $P(A)=0$ dan $A=\emptyset$ ke Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa peristiwa berpeluang $0$ pada ruang kontinu pasti mustahil terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan ketiga jenis ruang sampel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan terpadu antara ruang sampel berhingga, tercacah, dan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan berbagai contoh percobaan acak ke dalam salah satu dari tiga jenis ruang sampel beserta alat hitungnya [S3].</p>
  <h4>Poin bahasan</h4><p>Kriteria: kardinalitas, jenis aljabar sigma lazim, apakah titik tunggal boleh berpeluang nol atau positif, alat hitung utama (penjumlahan berhingga, deret tak hingga, integral/rasio ukuran).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelas ruang sampel membedakan strategi penentuan peluang: pencacahan (berhingga), deret (tercacah), dan rasio ukuran/integral (kontinu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan: Berhingga $\to P(A) = \sum_{i \in A} p_i$; Tercacah $\to P(A) = \sum_{k \in A} p_k$; Kontinu $\to P(A) = \int_A f(x)\,dx$ (atau rasio luas untuk kasus seragam).</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasi tiga kasus: (1) warna kartu ditarik: berhingga ($|\Omega|=4$); (2) jumlah pengunjung web per hari: tak berhingga tercacah ($\mathbb{N}_0$); (3) suhu maksimum kota: kontinu (interval real). Latihan: klasifikasikan waktu reaksi pengemudi dan jumlah percobaan masuk kata sandi.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ruang campuran (hybrid) yang menggabungkan massa titik dan densitas kontinu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks pemilihan tafsiran peluang pada Bab 7 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio panjang $\frac{b-a}{N}$ untuk menghitung peluang himpunan bilangan bulat diskrit.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari kesalahan diskretisasi pada ruang kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan hasil bila batas interval dibulatkan secara sembarangan versus memakai titik batas eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perlakuan titik batas $[a,b]$ versus $(a,b)$ pada ruang diskrit dan kontinu [S3].</p>
  <h4>Poin bahasan</h4><p>Pada ruang diskrit, $P(X \le 5)$ berbeda dari $P(X < 5)$ sebesar $P(X=5)$; pada ruang kontinu, $P(X \le 5) = P(X < 5)$ karena $P(X=5)=0$; contoh uji mutu toleransi panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas titik batas menyatakan apakah penyertaan titik ujung interval mengubah nilai peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskrit: $P(a \le X \le b) - P(a < X < b) = P(X=a) + P(X=b)$. Kontinu: $P(a \le X \le b) = P(a < X < b)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu, $P(2 \le X \le 4) = 3/6 = 1/2$, sedangkan $P(2 < X < 4) = 1/6$. Namun untuk peubah seragam kontinu di $[1, 6]$, keduanya bernilai sama $\frac{4-2}{6-1} = 0{,}40$. Latihan: hitung selisih $P(X \le 3)$ dan $P(X < 3)$ untuk satu dadu.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan sifat dasar interval, belum mencakup koreksi kekontinuan CLT.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum masuk ke tafsiran klasik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan atau menambahkan satu satuan secara sembarangan pada batas interval kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peluang klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas definisi peluang klasik Laplace berdasarkan asumsi hasil sama-peluang (equally likely outcomes), lengkap dengan syarat keabsahan dan batas penerapannya.</p>
  <details>
  <summary><h3>A. Rumus peluang klasik Laplace $P(A) = |A|/|\Omega|$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $|A|/|\Omega|$ langsung dari aksioma Kolmogorov di bawah asumsi simetri bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan dan membuktikan rumus peluang klasik pada ruang sampel berhingga sama-peluang [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi bobot sama $P(\{\omega\}) = 1/|\Omega|$; pembuktian bahwa $P(A) = |A|/|\Omega|$ memenuhi ketiga aksioma Kolmogorov; syarat wajib: ruang sampel berhingga dan simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang klasik (naive definition of probability) menetapkan bahwa pada ruang sampel berhingga $\Omega$ dengan seluruh hasil sama-peluang, $P(A) = \frac{|A|}{|\Omega|}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $|\Omega| = N$ dan tiap hasil punya bobot $p$, maka $N p = 1 \implies p = 1/N$. Dengan aditivitas berhingga, $P(A) = \sum_{\omega \in A} \frac{1}{N} = \frac{|A|}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelemparan dua dadu seimbang ($N = 36$), peristiwa jumlah mata dadu sama dengan 7 adalah $A = \{(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)\}$ dengan $|A|=6$, sehingga $P(A) = 6/36 = 1/6$. Latihan: hitung peluang jumlah mata dadu minimal 10.</p>
  <h4>Batas Cakupan</h4><p>Gagal total bila ruang sampel tak berhingga atau hasil tidak simetris secara fisis.</p>
  <h4>Keterkaitan</h4><p>Dasar utama pencacahan Buku 02 dan kajian kartu bridge Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $|A|/|\Omega|$ tanpa memverifikasi bahwa setiap anggota $\Omega$ benar-benar sama-peluang.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip simetri dan alasan fisik hasil sama-peluang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria fisik (geometri, pencampuran acak, ketakterbedaan) untuk membenarkan asumsi sama-peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah suatu alat acak nyata (koin, dadu, kartu, mesin undian) layak dimodelkan sama-peluang [S2].</p>
  <h4>Poin bahasan</h4><p>Simetri massa dan geometri dadu/koin; pengocokan menyeluruh pada kartu; pemilihan acak tanpa bias (simple random sampling); contoh kegagalan simetri seperti dadu berbeban atau undian tidak merata.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip ketidakberbedaan (principle of indifference) menetapkan peluang sama bagi hasil-hasil yang tidak memiliki alasan fisik maupun informasi untuk dibedakan kemungkinannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan simetri: periksa apakah menukar label dua hasil elementer mengubah sifat fisik atau aturan percobaan; jika tidak berubah, bobot keduanya harus sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Menarik satu kartu dari dek 52 kartu yang dikocok baik memiliki simetri penuh ($1/52$ tiap kartu). Sebaliknya, peluang seseorang lulus ujian tidak simetris ($1/2, 1/2$) karena bergantung pada penguasaan materi. Latihan: beri alasan mengapa melempar dua botol plastik tidak layak memakai peluang klasik $1/3$ untuk berdiri, rebah kiri, rebah kanan.</p>
  <h4>Batas Cakupan</h4><p>Simetri sempurna di alam nyata selalu merupakan idealisasi model.</p>
  <h4>Keterkaitan</h4><p>Menjembatani tafsiran klasik Bab 7 dengan verifikasi empiris frekuentis Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua hasil biner (sukses/gagal, menang/kalah) otomatis masing-masing berpeluang $1/2$.</p>
  </details>
  <details>
  <summary><h3>C. Bahaya sirkularitas dan pemilihan partisi yang salah</h3></summary>
  <p><strong>Catatan:</strong> Mengkritisi kelemahan teoretis definisi klasik yang memakai kata 'sama mungkin' untuk mendefinisikan peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kesalahan definisi sirkular dan contoh paradoks klasik akibat ruang sampel yang keliru [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Sirkularitas frasa 'equally likely'; kasus sejarah d'Alembert pada dua koin ($\{AA, AG, GG\}$ vs 4 hasil); bahaya memodelkan dua bola identik sebagai tidak terbedakan saat menghitung peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan labelisasi terjadi ketika dua atau lebih titik sampel digabung menjadi satu kelas tanpa memperhitungkan bobotnya yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi praktis: selalu beri label penanda pada objek fisik yang semula tampak kembar (misal bola merah $M_1, M_2$) agar ruang sampel menjadi terbedakan dan sama-peluang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kantong berisi 2 bola merah dan 1 bola biru, jika ditulis tanpa label $\{MM, MB, BB\}$ (salah karena bola hanya 1 biru dan bobot tidak sama). Dengan label $M_1, M_2, B$, pasangan pengambilan tanpa pengembalian adalah 6 pasangan berurut sama-peluang, sehingga peluang keduanya merah adalah $2/6 = 1/3$. Latihan: mengapa d'Alembert keliru menyebut peluang minimal satu angka pada dua koin adalah $2/3$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paradoks Bertrand kontinu secara penuh (cukup sebagai wawasan batas).</p>
  <h4>Keterkaitan</h4><p>Pencegahan kesalahan utama pada Bab 12 dan pencacahan Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menghapus label objek identik sebelum menghitung peluang klasik.</p>
  </details>
  <details>
  <summary><h3>D. Peluang klasik dengan ruang sampel terreduksi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan penyederhanaan simetri untuk menghindari perhitungan seluruh dek kartu bila cukup melacak posisi target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang posisi kartu tertentu atau orang tertentu menggunakan argumen simetri langsung [S1].</p>
  <h4>Poin bahasan</h4><p>Kesamaan peluang tiap kartu berada di posisi ke-$k$; independensi dari urutan penarikan saat tidak ada informasi kartu sebelumnya; percepatan perhitungan tanpa faktorial besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Argumen simetri (symmetry argument) menyimpulkan peluang satu posisi atau elemen tanpa menghitung seluruh permutasi ruang sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $N$ objek diacak seragam, peluang objek tertentu menempati posisi ke-$k$ ($1 \le k \le N$) selalu tepat $1/N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dek 52 kartu yang dikocok acak, peluang kartu ke-17 adalah As Sekop tepat $1/52$, dan peluang kartu ke-17 berupa kartu As adalah $4/52 = 1/13$, sama persis dengan kartu paling atas. Latihan: tanpa menghitung $10!$, berapa peluang seseorang menjadi juara ke-3 dari 10 pelari berkemampuan persis sama?</p>
  <h4>Batas Cakupan</h4><p>Argumen simetri rusak seketika bila ada informasi tambahan tentang kartu lain yang sudah dibuka.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kekuatan intuisi klasik dibandingkan perhitungan mekanis pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang kartu kedua menjadi As berbeda dari $1/13$ ketika kartu pertama tidak dibuka.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan peluang klasik dalam sains dan rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jenis masalah nyata yang tidak dapat diselesaikan hanya dengan menghitung rasio $|A|/|\Omega|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan analisis wajib beralih dari peluang klasik ke tafsiran frekuentis atau subjektif [S2].</p>
  <h4>Poin bahasan</h4><p>Keterbatasan pada cuaca, mortalitas asuransi, cacat pabrik, dan keandalan mesin; tidak adanya simetri atau ruang sampel berhingga yang diketahui; perlunya data pengamatan dan opini pakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah non-klasik adalah situasi acak tempat bobot peluang tidak dapat ditentukan secara a priori lewat simetri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria keputusan: pakai klasik bila sistem fisis simetris dan terkontrol; pakai frekuentis bila ada data ulangan besar; pakai subjektif bila peristiwa unik tanpa ulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang seorang pasien pulih dari operasi tidak bisa dihitung sebagai $1/2$ hanya karena ada dua keluaran (pulih/tidak pulih). Harus dipakai data uji klinis historis. Latihan: tentukan apakah peluang hujan besok, peluang dadu muncul 4, dan peluang tim memenangkan laga final bersifat klasik, frekuentis, atau subjektif.</p>
  <h4>Batas Cakupan</h4><p>Hanya menetapkan peta keputusan; detail tafsiran lain diuraikan pada Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung menuju Bab 8 (Tafsiran frekuentis).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus $1/k$ pada fenomena sosial atau medis yang memiliki $k$ kategori hasil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Tafsiran frekuentis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tafsiran frekuentis yang mendefinisikan peluang sebagai limit frekuensi relatif peristiwa dalam percobaan berulang independen jangka panjang.</p>
  <details>
  <summary><h3>A. Frekuensi relatif dan kestabilan empiris</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana rasio $n_A / n$ berfluktuasi saat $n$ kecil lalu mengumpul di sekitar satu nilai saat $n$ membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi relatif dari data eksperimen dan menjelaskan sifat kestabilan statistiknya [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi frekuensi absolut $n_A$ dan frekuensi relatif $f_n(A) = n_A / n$; verifikasi bahwa $f_n$ memenuhi aksioma non-negativitas, normalisasi, dan aditivitas berhingga; ilustrasi eksperimen lempar koin.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi relatif peristiwa $A$ dalam $n$ pengulangan percobaan adalah $f_n(A) = \frac{n_A}{n}$, tempat $n_A$ adalah banyak terjadinya $A$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$0 \le f_n(A) \le 1$, $f_n(\Omega) = 1$, dan jika $A \cap B = \emptyset$, maka $f_n(A \cup B) = \frac{n_A + n_B}{n} = f_n(A) + f_n(B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pengujian $n = 200$ lampu LED, 6 lampu gagal sebelum 1.000 jam. Frekuensi relatif kegagalan adalah $f_{200}(G) = 6/200 = 0{,}03$. Dalam batch kedua $n = 1.000$, ditemukan 28 gagal ($0{,}028$). Nilai gabungan keduanya adalah $34/1.200 \approx 0{,}0283$. Latihan: hitung frekuensi relatif tidak gagal pada data gabungan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Frekuensi relatif $f_n(A)$ adalah taksiran empiris dari sampel, bukan nilai parameter peluang sejati $P(A)$.</p>
  <h4>Keterkaitan</h4><p>Dasar praktis bagi penaksiran peluang dari data kecil Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil 10 lemparan koin dengan 7 angka pasti membuktikan koin tersebut berat sebelah ($P(A)=0{,}7$).</p>
  </details>
  <details>
  <summary><h3>B. Definisi limit jangka panjang dan syarat pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan gagasan von Mises mengenai $P(A) = \lim_{n\to\infty} n_A / n$ beserta asumsi kondisi identik dan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua syarat agar tafsiran frekuentis sah serta keterbatasan logisnya [S3].</p>
  <h4>Poin bahasan</h4><p>Syarat pengulangan identik (homogeneous conditions) dan saling bebas; perbedaan antara limit matematis deterministik dan konvergensi stokastik (Hukum Bilangan Besar); ketidakmungkinan melakukan $n = \infty$ secara fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut tafsiran frekuentis, peluang suatu peristiwa $A$ adalah nilai limit jangka panjang tempat frekuensi relatif $n_A/n$ menstabil saat $n$ menuju tak hingga [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A) = \lim_{n \to \infty} \frac{n_A}{n}$ (dipahami secara ketat lewat Hukum Bilangan Besar dalam teori Kolmogorov, bukan limit kalkulus biasa).</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang muncul angka 6 pada dadu tidak seimbang hanya dapat didekati secara akurat lewat ratusan atau ribuan lemparan; setelah $n = 6.000$ lemparan muncul 1.210 kali, taksiran frekuentisnya $1.210/6.000 \approx 0{,}2017$. Latihan: mengapa suhu harian di satu kota tidak boleh diperlakukan sebagai lemparan ulang identik sepanjang tahun?</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal Hukum Bilangan Besar berada di rumpun 04 (Ketidaksetaraan dan Teorema Batas).</p>
  <h4>Keterkaitan</h4><p>Menyambung tafsiran klasik Bab 7 dan menjadi kontras tajam terhadap tafsiran subjektif Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memahami $\lim_{n\to\infty} n_A/n = p$ sebagai jaminan bahwa $|n_A - n p|$ ikut menuju nol (sebenarnya selisih absolut justru cenderung membesar seorde $\sqrt{n}$!).</p>
  </details>
  <details>
  <summary><h3>C. Mengenali kekeliruan penjudi (gambler's fallacy)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa frekuensi relatif stabil melalui pengenceran oleh $n$, bukan melalui mekanisme balas dendam atau penyeimbangan aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membongkar mitos kekeliruan penjudi menggunakan aritmatika frekuensi relatif [S1].</p>
  <h4>Poin bahasan</h4><p>Contoh 5 kali gambar berturut-turut pada koin seimbang; mengapa lemparan ke-6 tetap berpeluang $1/2$; bukti numerik bahwa pengenceran tanpa kompensasi tetap mendorong $n_A/n \to 0{,}5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekeliruan penjudi (gambler's fallacy) adalah keyakinan keliru bahwa setelah serangkaian kejadian acak bebas berturut-turut, kejadian kebalikannya menjadi 'lebih mungkin' untuk menyeimbangkan rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika 100 lemparan pertama memberi 60 angka dan 40 gambar ($60/100 = 0{,}60$), lalu 900 lemparan berikutnya persis seimbang (450 angka, 450 gambar), rasio total menjadi $(60+450)/1.000 = 0{,}510$ tanpa satu pun 'balas dendam' gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah 10.000 lemparan yang seimbang setelah penyimpangan awal $+20$, frekuensi relatifnya menjadi $5.020/10.000 = 0{,}502$. Koin tidak memiliki memori sehingga $P(A) = 1/2$ tetap konstan setiap saat. Latihan: hitung rasio baru bila 400 lemparan berikutnya seimbang.</p>
  <h4>Batas Cakupan</h4><p>Pada pengambilan tanpa pengembalian (seperti kartu), kejadian memang saling bergantung sehingga koreksi proporsi benar terjadi.</p>
  <h4>Keterkaitan</h4><p>Pencegahan salah tafsir utama yang kembali disorot di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fenomena penarikan kartu tanpa pengembalian dengan lemparan dadu/koin bebas.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Monte Carlo sederhana sebagai bukti empiris</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan gagasan pengulangan berbantuan komputer untuk memverifikasi hasil peluang analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang alur simulasi frekuensi relatif sederhana untuk menaksir peluang peristiwa [S1].</p>
  <h4>Poin bahasan</h4><p>Langkah simulasi: bangkitkan $N$ percobaan acak, hitung indikator kejadian $I_k \in \{0,1\}$, ambil rata-rata $\hat{p}_N = \frac{1}{N} \sum I_k$; orde galat sampling $O(1/\sqrt{N})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran Monte Carlo adalah pendekatan frekuensi relatif terhadap $P(A)$ menggunakan bilangan acak semu yang dihasilkan komputer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Standar deviasi galat taksiran $\hat{p}_N$ sekitar $\sqrt{\frac{p(1-p)}{N}} \le \frac{1}{2\sqrt{N}}$. Untuk memangkas galat menjadi sepersepuluh, $N$ harus dinaikkan $100$ kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperkirakan peluang dengan batas galat kasar sekitar $\pm 0{,}01$ (pada tingkat kepercayaan umum ~95%, sekitar $2 \times \frac{1}{2\sqrt{N}} = \frac{1}{\sqrt{N}}$), diperlukan $N \approx 10.000$ pengulangan simulasi. Latihan: berapa simulasi kasar yang dibutuhkan agar galat turun menjadi $\pm 0{,}005$?</p>
  <h4>Batas Cakupan</h4><p>Tidak menulis skrip pemrograman kompleks; fokus pada prinsip kerja dan skala ukuran sampel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori analitis Bab 7 dengan validasi empiris dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan presisi tinggi dari simulasi berjumlah hanya $N = 50$ kali.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan dan kelemahan tafsiran frekuentis</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan tafsiran frekuentis sangat kokoh dan kapan ia tidak dapat diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua kelebihan (objektif, teruji data) dan dua kelemahan (peristiwa unik, masalah kelas referensi) dari frekuentis [S3].</p>
  <h4>Poin bahasan</h4><p>Kelebihan: berbasis data terukur, independen dari pendapat pribadi; kelemahan: tidak mampu memberi peluang untuk peristiwa tunggal yang tak dapat diulang (misal kejadian sejarah atau misi antariksa perdana) serta ambiguitas memilih kelompok referensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah kelas referensi adalah ketidakpastian dalam memilih sub-populasi historis yang paling tepat untuk menghitung frekuensi relatif suatu kasus spesifik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit penggunaan: tanyakan (1) apakah percobaan dapat diulang? (2) apakah kondisi antar-ulangan tetap sama? Jika tidak, pertimbangkan tafsiran subjektif Bab 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaksir peluang seorang warga 45 tahun mengalami risiko tertentu dapat berbeda bila dihitung dari kelas 'seluruh warga', 'warga usia 40 sampai 50', atau 'warga usia 40 sampai 50 non-perokok'. Latihan: mengapa peluang sebuah start-up tunggal menjadi unicorn sulit diartikan secara frekuentis murni?</p>
  <h4>Batas Cakupan</h4><p>Tidak memihak salah satu aliran filsafat statistik secara dogmatis.</p>
  <h4>Keterkaitan</h4><p>Jembatan kritis menuju Bab 9 (Tafsiran subjektif).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tafsiran frekuentis dapat diterapkan langsung tanpa penyesuaian pada semua prediksi bisnis satu kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tafsiran subjektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan tafsiran peluang Bayesian/subjektif sebagai ukuran derajat keyakinan rasional yang tetap wajib mematuhi aksioma koherensi Kolmogorov.</p>
  <details>
  <summary><h3>A. Peluang sebagai derajat keyakinan rasional</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti $P(A)$ untuk peristiwa unik yang hanya terjadi sekali berdasarkan informasi yang tersedia saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep peluang subjektif (personalistic probability) dan mengapa nilainya bergantung pada informasi pengamat [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa peristiwa unik (laga final, peluncuran produk baru, kondisi ekonomi tahun depan) tetap dapat diberi bobot peluang; perbedaan 'keyakinan rasional berbasis bukti' dari sekadar tebakan emosional.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang subjektif adalah ukuran numerik derajat keyakinan seseorang terhadap terjadinya peristiwa $A$ berdasarkan seluruh bukti dan pengetahuan yang dimilikinya saat penilaian [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua pengamat rasional dengan informasi berbeda $I_1 \neq I_2$ sah menetapkan $P(A|I_1) \neq P(A|I_2)$, tetapi masing-masing tetap wajib menjaga $0 \le P(A) \le 1$ dan aditivitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang insinyur menetapkan peluang peluncuran roket perdana berhasil sebesar $0{,}85$ berdasarkan hasil uji statis komponen dan pengalaman desain serupa, meskipun roket itu sendiri belum pernah terbang sebelumnya. Latihan: sebutkan dua bukti yang dapat menurunkan atau menaikkan keyakinan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembaruan Bayes formal memakai likelihood dan posterior (dibahas pada buku peluang bersyarat).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tafsiran klasik Bab 7 dan frekuentis Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan 'subjektif' sebagai bebas menetapkan sembarangan angka peluang berapa pun tanpa konsistensi matematis.</p>
  </details>
  <details>
  <summary><h3>B. Taruhan adil dan konsep koherensi (Dutch book)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengukur derajat keyakinan lewat kesediaan menerima taruhan adil dan mengapa ketidakkoherenan memicu kerugian pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah nilai peluang subjektif menjadi rasio peluang taruhan (odds) dan menguji konsistensi melalui skema Dutch book [S1].</p>
  <h4>Poin bahasan</h4><p>Definisi odds $o = p / (1 - p)$; hubungan terbalik $p = o / (1 + o)$; makna Dutch book (kombinasi taruhan yang menjamin rugi terlepas dari hasil); teorema de Finetti bahwa terhindar dari Dutch book ekuivalen dengan memenuhi aksioma Kolmogorov.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio odds dari peristiwa $A$ berpeluang $p \in (0, 1)$ adalah perbandingan peluang terjadi terhadap tidak terjadi, yaitu $o(A) = \frac{p}{1 - p}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika seseorang menilai $P(A) = 0{,}6$ dan $P(A^c) = 0{,}6$ (melanggar $P(A) + P(A^c) = 1$), bandar menjual tiket menang Rp100.000 untuk $A$ seharga Rp60.000 dan untuk $A^c$ seharga Rp60.000. Pembeli membayar Rp120.000 tetapi pasti hanya menerima kembali Rp100.000 (rugi pasti Rp20.000).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang tim A menang adalah $0{,}75$, odds kemenangannya adalah $\frac{0{,}75}{0{,}25} = 3$ (ditulis $3:1$). Sebaliknya, odds $2:3$ berarti $p = \frac{2}{2+3} = 0{,}40$. Latihan: hitung kerugian pasti Dutch book bila seseorang menetapkan $P(A) = 0{,}4$ dan $P(A^c) = 0{,}4$ (untuk sisi pembeli/penerima taruhan).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengasumsikan nilai uang linier (netral risiko) pada nilai taruhan kecil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali tafsiran subjektif ke ketiga aksioma Kolmogorov Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan odds $3:1$ dengan peluang $1/3$ alih-alih $3/(3+1) = 3/4$.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi penilaian peluang dan bias umum</h3></summary>
  <p><strong>Catatan:</strong> Menilai mutu prediksi peluang subjektif menggunakan skor kalibrasi dan mengenali bias terlalu percaya diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah sekumpulan ramalan peluang subjektif terkalibrasi baik memakai contoh skor Brier sederhana [S3].</p>
  <h4>Poin bahasan</h4><p>Arti terkalibrasi baik (dari peristiwa yang diberi peluang 70%, sekitar 70% benar-benar terjadi); bias overconfidence (sering memberi angka 95% padahal hanya 75% terjadi); skor Brier sebagai ukuran akurasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor Brier untuk $m$ prediksi peluang $(p_1, ..., p_m)$ dengan hasil biner aktual $(y_1, ..., y_m) \in \{0,1\}^m$ adalah $BS = \frac{1}{m} \sum_{i=1}^m (p_i - y_i)^2$ (makin kecil makin baik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan dua peramal: $BS = 0$ berarti sempurna; meramal $p_i = 0{,}5$ terus-menerus selalu memberi $BS = 0{,}25$.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang analis memprediksi 4 peristiwa dengan $p = (0{,}8, 0{,}2, 0{,}9, 0{,}4)$ dan hasil aktualnya $y = (1, 0, 1, 0)$. Skor Brier-nya adalah $\frac{(0{,}8-1)^2 + (0{,}2-0)^2 + (0{,}9-1)^2 + (0{,}4-0)^2}{4} = \frac{0{,}04 + 0{,}04 + 0{,}01 + 0{,}16}{4} = \frac{0{,}25}{4} = 0{,}0625$. Latihan: hitung skor Brier bila analis lain selalu menebak $0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi skor Brier menjadi reliabilitas, resolusi, dan ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Menyambung tafsiran subjektif dengan evaluasi akurasi data kecil Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menilai ketepatan ramalan peluang dari satu kejadian tunggal saja (kejadian berpeluang $0{,}8$ tetap wajar gagal 1 dari 5 kali).</p>
  </details>
  <details>
  <summary><h3>D. Pembaruan keyakinan secara kualitatif saat ada bukti baru</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana peluang subjektif bergerak naik atau turun ketika informasi baru masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah perubahan peluang subjektif berdasarkan relevansi bukti baru tanpa menghitung rumus Bayes lengkap [S1].</p>
  <h4>Poin bahasan</h4><p>Pembedaan keyakinan awal (prior) dan keyakinan sesudah bukti baru (posterior); konsistensi dengan informasi tambahan; pengabaian bukti tidak relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keyakinan awal (prior probability) adalah peluang subjektif sebelum informasi baru diamati; keyakinan mutakhir (posterior) adalah peluang setelah mempertimbangkan bukti baru [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah kualitatif: jika bukti $E$ lebih sering muncul saat $A$ benar daripada saat $A$ salah, maka $P(A \mid E) > P(A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang awal sebuah proyek selesai tepat waktu adalah $0{,}60$. Saat diketahui pemasok utama mengalami gangguan pengiriman (bukti yang jauh lebih mungkin muncul jika proyek terlambat), penilaian rasional harus diturunkan (misal ke $0{,}35$). Latihan: bagaimana jika ternyata pemasok cadangan sudah siap beroperasi?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak $P(A \mid E)$ memakai Teorema Bayes berada di buku peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca secara intuitif ke topik peluang bersyarat pada buku-buku berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengubah keyakinan awal terlalu drastis berdasarkan satu anekdot lemah (bias ketersediaan).</p>
  </details>
  <details>
  <summary><h3>E. Penerapan peluang subjektif dalam pengambilan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan peran peluang subjektif dalam manajemen risiko proyek, cuaca ekstrem, dan strategi bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengombinasikan peluang subjektif dengan nilai dampak untuk memilih keputusan yang rasional [S2].</p>
  <h4>Poin bahasan</h4><p>Perhitungan nilai harapan kerugian/keuntungan sederhana $p \cdot D_1 + (1-p) \cdot D_2$; analisis sensitivitas terhadap perubahan nilai $p$ di sekitar titik impas.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang ambang batas (threshold probability) adalah nilai $p^*$ tempat dua alternatif keputusan menghasilkan nilai harapan yang persis sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $p^* \cdot U_1 + (1-p^*) \cdot U_2 = V$ untuk menentukan seberapa tinggi keyakinan yang diperlukan agar opsi berisiko layak dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya asuransi pengiriman barang adalah Rp2 juta untuk melindungi kerugian Rp50 juta jika barang rusak. Asuransi menguntungkan dalam nilai harapan apabila peluang kerusakan $p > 2/50 = 0{,}04$ (4%). Latihan: hitung ambang $p^*$ jika premi naik menjadi Rp3 juta.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pengambil keputusan bersikap netral risiko (belum memakai fungsi utilitas cekung).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat praktis Bab 9 di luar perhitungan permainan dadu/kartu.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan hanya berdasarkan besaran peluang tanpa mempertimbangkan besarnya dampak kerugian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peluang kejadian mustahil dan pasti</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan secara tajam kejadian mustahil ($\emptyset$) dengan kejadian berpeluang nol ($P(A)=0$), serta kejadian pasti ($\Omega$) dengan kejadian hampir pasti ($P(B)=1$).</p>
  <details>
  <summary><h3>A. Bukti dan makna $P(\emptyset) = 0$ serta $P(\Omega) = 1$</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kembali kejadian mustahil dan kejadian pasti sebagai dua titik ekstrem skala peluang $[0, 1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kejadian mustahil dan pasti dalam berbagai konteks percobaan serta membuktikan nilai peluangnya [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi $\emptyset$ (tak ada titik sampel memenuhi) dan $\Omega$ (seluruh titik sampel memenuhi); kaitan komplemen $\emptyset^c = \Omega$; arti operasional peluang 0 dan 1 pada ruang berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Kejadian mustahil adalah himpunan kosong $\emptyset$ yang tidak memuat satu pun anggota ruang sampel; kejadian pasti adalah seluruh ruang sampel $\Omega$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Aksioma 2 dan 3: $P(\Omega) = 1$ dan $P(\emptyset) = 1 - P(\Omega) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelemparan satu dadu enam sisi, muncul angka $7$ adalah kejadian mustahil ($\emptyset, P=0$), sedangkan muncul bilangan bulat antara $1$ dan $6$ adalah kejadian pasti ($\Omega, P=1$). Latihan: berikan masing-masing satu contoh kejadian mustahil dan pasti pada penarikan 2 kartu remi.</p>
  <h4>Batas Cakupan</h4><p>Pada ruang berhingga dengan semua bobot positif ($p_i > 0$), $P(A)=0 \iff A=\emptyset$. Kesetaraan ini gagal pada ruang tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Memperdalam konsekuensi Bab 3 dan menyiapkan pembedaan kontinu subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap peristiwa dengan $P(A) = 0$ pasti tidak dapat terjadi di ruang sampel kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Kejadian mungkin tetapi berpeluang nol</h3></summary>
  <p><strong>Catatan:</strong> Membedah contoh klasik mengapa satu titik pada interval kontinu memiliki $P(\{x_0\}) = 0$ meski tidak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara ringkas bahwa $P(\{x_0\}) = 0$ pada distribusi seragam kontinu $[0, 1]$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pembentukan barisan interval mengecil $I_n = [x_0 - 1/n, x_0 + 1/n] \cap [0,1]$; penggunaan monotonisitas $0 \le P(\{x_0\}) \le P(I_n) \le 2/n$; pengambilan limit $n \to \infty$ menghasilkan $P(\{x_0\}) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kejadian null (null event) adalah peristiwa tak kosong $A \neq \emptyset$ yang memenuhi $P(A) = 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sebarang $x_0 \in [0, 1]$ dengan peluang seragam kontinu: $0 \le P(\{x_0\}) \le \frac{2}{n}$ untuk setiap $n \in \mathbb{N}$. Karena $\lim_{n\to\infty} 2/n = 0$, diperoleh $P(\{x_0\}) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sebuah jarum penunjuk diputar pada lingkaran $[0, 360^\circ)$, berhenti tepat di sudut $123{,}456...^\circ$ adalah hasil yang sah (pasti jarum berhenti di suatu sudut), tetapi peluangnya tepat $0$. Demikian pula, himpunan seluruh bilangan rasional di $[0, 1]$ bersifat tak berhingga tercacah sehingga $P(\mathbb{Q} \cap [0,1]) = \sum_{q} 0 = 0$. Latihan: buktikan $P(\{0{,}5\}) = 0$ untuk interval $[0, 2]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas himpunan Cantor atau ukuran Lebesgue lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 (ruang sampel kontinu) dengan pemahaman limit aksioma Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa jika sebuah jarum berhenti di titik tertentu, peluangnya tidak mungkin nol.</p>
  </details>
  <details>
  <summary><h3>C. Kejadian hampir pasti (almost surely)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti $P(A) = 1$ ketika masih ada himpunan kecil berpeluang nol yang membuat $A \neq \Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peristiwa pasti ($A = \Omega$) dari peristiwa hampir pasti ($P(A) = 1$ dengan $A \subsetneq \Omega$) [S3].</p>
  <h4>Poin bahasan</h4><p>Komplemen dari kejadian null adalah kejadian hampir pasti; contoh melempar koin selamanya: muncul minimal satu angka ($P=1$), meski barisan tak hingga seluruh gambar $(G, G, G, ...)$ ada di $\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa $A$ disebut terjadi hampir pasti (almost surely, disingkat a.s.) apabila $P(A) = 1$, yaitu $P(A^c) = 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk melempar koin seimbang selamanya, peluang seluruh $n$ lemparan pertama berupa gambar adalah $(1/2)^n$. Maka $P(\text{semua gambar}) = \lim_{n\to\infty} (1/2)^n = 0$, sehingga $P(\text{minimal satu angka}) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memilih satu bilangan real acak seragam di $[0, 1]$, peristiwa terpilihnya bilangan irasional terjadi hampir pasti ($P(\text{irasional}) = 1 - P(\mathbb{Q} \cap [0,1]) = 1 - 0 = 1$), walaupun bilangan rasional seperti $1/2$ tetap ada di ruang sampel. Latihan: tentukan $P(X \neq 0{,}25)$ untuk $X$ seragam kontinu di $[0, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Konsep hampir pasti (almost surely) pada konvergensi peubah acak dibahas mendalam di rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menutup spektrum ekstrem peluang $0$ dan $1$ sebelum perbandingan tiga tafsiran di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pernyataan 'hampir pasti terjadi' dalam matematika dengan 'pasti tanpa ada satu pun pengecualian di $\Omega$'.</p>
  </details>
  <details>
  <summary><h3>D. Implikasi operasional nilai peluang sangat kecil atau besar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kejadian berpeluang nol murni dengan kejadian langka seperti $10^{-6}$ yang tetap mungkin terjadi pada populasi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang kejadian langka terjadi minimal sekali dalam $n$ pengulangan memakai aturan komplemen [S1].</p>
  <h4>Poin bahasan</h4><p>Perbedaan $p = 0$ vs $p = 10^{-4}$; akumulasi risiko saat jumlah pengulangan $n$ sangat besar; perhitungan $1 - (1 - p)^n$ (dan taksiran cepat $1 - e^{-np}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kejadian langka (rare event) memiliki peluang positif kecil $0 < p \ll 1$, bukan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n$ percobaan independen dengan peluang kejadian $p$ tiap percobaan, peluang muncul minimal sekali adalah $1 - (1 - p)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cacat langka hanya berpeluang $p = 0{,}001$ per unit ($0{,}1\%$). Jika pabrik hanya memproduksi 10 unit, peluang minimal satu cacat hanya $1 - 0{,}999^{10} \approx 0{,}00996$ ($1\%$). Namun pada produksi $n = 1.000$ unit, peluangnya melonjak menjadi $1 - 0{,}999^{1000} \approx 1 - e^{-1} \approx 0{,}6323$ ($63{,}2\%$). Latihan: hitung untuk $n = 2.000$ unit.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau contoh ilustratif; penurunan distribusi Poisson berada di rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya membedakan nol matematis dari peluang sangat kecil dalam rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan risiko berpeluang $0{,}001$ dengan menganggapnya 'sama dengan nol' padahal skalanya diulang ribuan kali.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan akibat memotong rentang peluang ke nol atau satu</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bahaya pembulatan terlalu dini nilai peluang kecil atau besar dalam perhitungan berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjaga presisi angka peluang ekstrem hingga langkah akhir perhitungan [S2].</p>
  <h4>Poin bahasan</h4><p>Contoh pembulatan $0{,}996$ menjadi $1{,}00$ sebelum dipangkatkan $100$ ($0{,}996^{100} \approx 0{,}670$, jauh dari $1{,}00$); aturan menyimpan minimal 4 sampai 6 angka signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pemotongan dini terjadi ketika nilai antara $p$ dibulatkan ke $0$ atau $1$ sebelum operasi pangkat atau pembagian akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan logaritma natural saat memangkatkan angka sangat dekat ke 1: $\ln(p^n) = n \ln p$ untuk menghindari underflow atau kesalahan pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p = 0{,}995$ dibulatkan ke $1{,}00$ lalu dipangkatkan $200$, hasilnya tampak $1{,}00$, padahal nilai sebenarnya $0{,}995^{200} = e^{200 \ln(0{,}995)} \approx e^{-1{,}0025} \approx 0{,}3670$. Latihan: hitung nilai eksak $0{,}99^{100}$ dan bandingkan dengan pembulatan dini $1{,}00^{100}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmatika titik kambang IEEE 754 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Disiplin perhitungan kuantitatif untuk seluruh soal cerita Bab 14 sampai 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembulatan dua desimal di setiap baris perhitungan antara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Membandingkan ketiga tafsiran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyandingkan tafsiran klasik, frekuentis, dan subjektif secara sistematis agar pembaca mampu memilih tafsiran yang tepat untuk setiap konteks pemodelan nyata.</p>
  <details>
  <summary><h3>A. Matriks perbandingan klasik, frekuentis, dan subjektif</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan asumsi dasar, kebutuhan data, cakupan peristiwa, dan titik kelemahan ketiga tafsiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketiga tafsiran pada enam aspek utama (definisi, syarat data, peristiwa unik, objektivitas, contoh khas, keterbatasan) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Klasik: simetri a priori; Frekuentis: limit data ulangan; Subjektif: derajat keyakinan koheren; kesamaan ketiganya: seluruhnya wajib memenuhi ketiga aksioma Kolmogorov.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi aksiomatik adalah fakta bahwa ketiga tafsiran peluang menggunakan rumus aljabar yang identik begitu angka $P(A)$ telah ditetapkan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan praktis: (1) Simetri terjamin $\to$ Klasik; (2) Data ulangan identik tersedia ($n$ besar) $\to$ Frekuentis; (3) Peristiwa tunggal dengan bukti beragam $\to$ Subjektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu dadu baru dari pabrik: klasik memberi $P(6)=1/6$. Jika dadu dilempar 6.000 kali dan muncul 1.320 kali, frekuentis memberi $0{,}22$. Sebelum ada data, analis yang mencurigai dadu berbeban mungkin menetapkan subjektif $0{,}20$. Latihan: tentukan tafsiran paling cocok untuk memodelkan peluang banjir 100 tahunan di bendungan baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran filsafat probabilitas propensi Popper atau logika induktif Carnap.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 7, Bab 8, dan Bab 9 ke dalam satu kerangka operasional.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa ketiga tafsiran menghasilkan hukum hitung yang berbeda (seperti rumus penjumlahan yang berlainan).</p>
  </details>
  <details>
  <summary><h3>B. Titik temu pada percobaan seimbang jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana ketiga tafsiran saling mengonfirmasi pada percobaan fisik ideal seperti koin atau dadu seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa ketiga tafsiran menghasilkan nilai $P(A)$ yang identik pada sistem simetris teruji [S1].</p>
  <h4>Poin bahasan</h4><p>Prior simetris ($1/2$) diperkuat oleh data ribuan lemparan ($n_A/n \to 0{,}50$); validasi silang model klasik dengan uji empiris frekuentis; contoh deteksi dadu cacat saat klasik dan frekuentis berselisih.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian klasik-empiris terjadi ketika frekuensi relatif pengamatan mendekati nilai teoretis klasik dalam batas fluktuasi acak normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $n$ lemparan koin seimbang ($p = 0{,}5$), simpangan baku frekuensi relatif adalah $\sigma = \frac{0{,}5}{\sqrt{n}}$. Untuk $n = 100$, $\sigma = 0{,}05$, sehingga hasil $0{,}45$ sampai $0{,}55$ masih sangat wajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 100 lemparan koin memberi 54 angka ($0{,}54$), selisihnya hanya $+0{,}04 = 0{,}8\sigma$ (selaras dengan klasik). Namun jika memberi 75 angka ($0{,}75$), selisihnya $+5\sigma$ sehingga asumsi klasik patut ditolak. Latihan: cek apakah 580 angka dari 1.000 lemparan selaras dengan $\pm 2\sigma$.</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis formal (nilai-p, chi-kuadrat) berada di ranah Statistika, bukan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori klasik Bab 7 dengan verifikasi data Bab 8 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menuntut $n_A/n$ tepat sama dengan $0{,}500$ pada $n = 100$ sebelum menerima bahwa koin itu seimbang.</p>
  </details>
  <details>
  <summary><h3>C. Konflik antar-tafsiran pada kasus nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji situasi ketika asumsi simetri bentrok dengan data historis atau penilaian pakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis akar konflik nilai peluang antar-pengamat yang memakai tafsiran berbeda [S2].</p>
  <h4>Poin bahasan</h4><p>Contoh cacat produksi: desain mengklaim peluang gagal $0{,}01$ (prior), data awal pabrik memberi $0{,}05$ (frekuentis); contoh ramalan cuaca dan peristiwa langka tanpa histori.</p>
  <h4>Definisi &amp; notasi</h4><p>Konflik tafsiran muncul ketika perbedaan metode penetapan bobot peluang menghasilkan angka yang bertolak belakang untuk peristiwa yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol resolusi: (1) Periksa apakah ruang sampel dan definisi peristiwa sama persis; (2) Periksa kecukupan ukuran sampel $n$; (3) Nyatakan asumsi secara eksplisit sebelum membandingkan angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah situs berita menyebut peluang gempa besar tahun ini $50\%$ ('terjadi atau tidak'), sedangkan badan geologi menyebut $2\%$ berdasarkan katalog historis 100 tahun. Konflik muncul karena situs memakai simetri biner keliru sementara badan geologi memakai frekuensi relatif. Latihan: analisis konflik serupa pada peluang pasien menerima obat baru.</p>
  <h4>Batas Cakupan</h4><p>Resolusi kuantitatif formal dengan bobot prior-likelihood memakai Teorema Bayes (di buku berikutnya).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kepekaan analisis kritis terhadap angka peluang di media dan laporan teknis.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata sederhana antara angka klasik yang salah dan data frekuentis yang sah.</p>
  </details>
  <details>
  <summary><h3>D. Menyatukan tafsiran lewat kerangka aksiomatik Kolmogorov</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peran aksioma Kolmogorov sebagai 'bahasa mesin' universal bagi seluruh cabang teori peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan mengapa perdebatan asal nilai $P(A)$ terpisah dari validitas teorema yang diturunkan dari $P$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pemisahan tahap 1 (pemodelan/penetapan nilai dasar) dan tahap 2 (deduksi matematis memakai aksioma); contoh aturan komplemen dan penjumlahan yang berlaku sama bagi semua tafsiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Netralitas aksiomatik berarti teorema probabilistik tidak peduli apakah nilai awal $P(A)$ berasal dari simetri, data sampel, atau keyakinan pakar, selama aksioma terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Apa pun tafsirannya, jika $P(A) = 0{,}3$ dan $P(B) = 0{,}5$ dengan $A \cap B = \emptyset$, maka pasti $P(A \cup B) = 0{,}8$ dan $P((A \cup B)^c) = 0{,}2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang aktuaris (frekuentis) dan seorang investor (subjektif) sama-sama menghitung peluang 'minimal satu dari dua peristiwa saling lepas terjadi' dengan menjumlahkan peluang masing-masing. Latihan: jelaskan mengapa aturan Boole berlaku pada peluang subjektif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan teori ukuran non-aditif (seperti kapasitas Choquet).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 3 ke seluruh bagian aplikasi di paruh kedua buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kritik terhadap sumber angka peluang dengan validitas rumus penjumlahannya.</p>
  </details>
  <details>
  <summary><h3>E. Studi singkat: memilih tafsiran untuk lima skenario</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman klasifikasi melalui lima skenario beragam dari laboratorium, industri, olahraga, hingga meteorologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tafsiran utama yang paling tepat dan menuliskan asumsi batasnya untuk lima masalah berbeda [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Skenario: (1) undian lotre 6/49; (2) kerusakan mesin bor dari catatan 5.000 jam; (3) keberhasilan ekspedisi ilmiah pertama; (4) suhu besok di atas $32^\circ$C; (5) penarikan bola dari guci tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian tafsiran adalah keselarasan antara sifat fisik percobaan dengan syarat dasar definisi peluang yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka jawab tiga baris: Tafsiran utama $\to$ Alasan kesesuaian syarat $\to$ Potensi risiko asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk undian lotre 6/49: klasik (mesin pengocok simetris, ruang sampel berhingga); risikonya bila bola memiliki bobot tidak seragam. Untuk kerusakan mesin bor: frekuentis (data historis panjang); risikonya bila pola pemakaian atau perawatan berubah. Latihan: lengkapi kerangka tiga baris untuk tiga skenario sisanya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bersifat konseptual terstruktur tanpa menghitung nilai numerik rumit.</p>
  <h4>Keterkaitan</h4><p>Menutup blok tafsiran (Bab 7 sampai 11) sebelum audit kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu tafsiran saja untuk semua masalah nyata tanpa memeriksa ketersediaan simetri atau data ulangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum dasar peluang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling sering muncul pada tahap fondasi peluang, lengkap dengan contoh tandingan numerik dan prosedur perbaikan.</p>
  <details>
  <summary><h3>A. Peluang negatif atau melebihi satu</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi salah rumus yang menghasilkan nilai peluang di luar interval wajib $[0, 1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali penyebab utama munculnya peluang $< 0$ atau $> 1$ (lupa irisan, salah komplemen, atau salah pembilang/penyebut) [S2].</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan otomatis $0 \le P(A) \le 1$; contoh salah menjumlah $0{,}7 + 0{,}6 = 1{,}3$; contoh membalik $|\Omega|/|A|$ menjadi lebih dari $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji batas dasar peluang memastikan setiap keluaran hitungan peluang berada di dalam selang tertutup $[0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil perhitungan $> 1$, segera cek: (1) apakah ada irisan yang belum dikurangi? (2) apakah pembilang tertukar dengan penyebut? (3) apakah kategori saling tumpang tindih?</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang lulus matematika $0{,}75$ dan lulus fisika $0{,}60$. Menulis $P(M \cup F) = 0{,}75 + 0{,}60 = 1{,}35$ salah karena mengabaikan irisan. Minimal irisan yang wajib ada adalah $0{,}75 + 0{,}60 - 1 = 0{,}35$. Latihan: jika $P(M \cap F) = 0{,}50$, hitung nilai benar $P(M \cup F)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fungsi kepadatan peluang (PDF) kontinu yang memang sah bernilai $> 1$ pada satu titik.</p>
  <h4>Keterkaitan</h4><p>Pengamanan langsung terhadap pelanggaran aksioma Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan jawaban $1{,}05$ ke $1{,}00$ secara diam-diam alih-alih mencari sumber galat aljabarnya.</p>
  </details>
  <details>
  <summary><h3>B. Salah menganggap semua hasil sama-peluang</h3></summary>
  <p><strong>Catatan:</strong> Membedah jebakan menyamakan peluang pada hasil agregat (seperti jumlah dua dadu atau urutan lahir anak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi bias sama-peluang dengan menyusun ulang ruang sampel elementer yang benar-benar simetris [S1].</p>
  <h4>Poin bahasan</h4><p>Contoh dua dadu: 11 nilai jumlah tidak sama-peluang; contoh keluarga dua anak (4 pasangan berurut vs 3 jumlah anak laki-laki); contoh dua koin tidak seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias sama-peluang (equiprobability bias) adalah kekeliruan menetapkan bobot $1/k$ pada $k$ hasil ringkasan yang berasal dari banyak titik sampel berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung bobot tiap hasil ringkasan dengan menjumlahkan titik sampel elementer penyusunnya: $P(S = s) = \frac{|\{\omega : S(\omega)=s\}|}{|\Omega|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah dua dadu bernilai $2$ hanya berasal dari $(1,1)$ sehingga $P(2)=1/36$, sedangkan jumlah $7$ berasal dari 6 pasangan sehingga $P(7)=6/36=1/6$, bukan sama-sama $1/11$. Latihan: bandingkan peluang mendapat tepat 1 anak laki-laki dari 2 anak memakai ruang sampel berurut vs agregat.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk ruang sampel diskrit; kasus kontinu (seperti paradoks Bertrand) dibahas singkat sebagai catatan.</p>
  <h4>Keterkaitan</h4><p>Meluruskan kembali peringatan pada Bab 1 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang menang dari 'jumlah kategori yang tampak' alih-alih dari ruang sampel berurut.</p>
  </details>
  <details>
  <summary><h3>C. Mencampuradukkan saling lepas dan saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit kekeliruan menukar rumus $P(A \cup B) = P(A)+P(B)$ dengan $P(A \cap B) = P(A)P(B)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan memperbaiki salah tukar rumus antara sifat saling lepas dan saling bebas [S2].</p>
  <h4>Poin bahasan</h4><p>Tabel kontras: saling lepas ($A \cap B = \emptyset \implies P(A \cap B) = 0, P(A \cup B) = P(A)+P(B)$) vs saling bebas ($P(A \cap B) = P(A)P(B), P(A \cup B) = P(A)+P(B)-P(A)P(B)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat tukar lepas-bebas terjadi ketika syarat ketakterkaitan geometris ($A \cap B = \emptyset$) disamakan dengan ketakterkaitan probabilistik ($P(A \cap B) = P(A)P(B)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dua peristiwa independen sama-sama berpeluang $0{,}5$, maka $P(A \cap B) = 0{,}25$ dan $P(A \cup B) = 0{,}5 + 0{,}5 - 0{,}25 = 0{,}75$ (bukan $1{,}00$!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua lemparan koin seimbang, $A = \{\text{lemparan 1 } A\}$ dan $B = \{\text{lemparan 2 } A\}$ saling bebas ($P=0{,}5$ masing-masing). Peluang minimal satu angka adalah $0{,}5 + 0{,}5 - 0{,}25 = 0{,}75$, bukan $0{,}5 + 0{,}5 = 1{,}00$. Latihan: hitung $P(A \cup B)$ jika keduanya saling bebas dengan $P(A)=0{,}4$ dan $P(B)=0{,}3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas independensi tiga peristiwa (pairwise vs mutual independence).</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 5 sebelum masuk ke latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua peristiwa berbeda waktu (lemparan 1 dan lemparan 2) bersifat 'saling lepas' karena tidak terjadi bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan menafsirkan komplemen majemuk</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan menegasikan 'semua berhasil' menjadi 'semua gagal' alih-alih 'minimal satu gagal'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan negasi tepat bagi kalimat berkuantor 'semua', 'minimal satu', dan 'tidak ada' [S1].</p>
  <h4>Poin bahasan</h4><p>Negasi 'semua lulus' adalah 'minimal satu tidak lulus' (bukan 'semua gagal'); negasi 'minimal satu rusak' adalah 'tidak ada yang rusak'; penerapan langsung hukum De Morgan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat negasi kuantor adalah kesalahan membalik 'semua' menjadi 'tidak ada' ketika mengambil komplemen $A^c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan negasi sah: (1) $(\text{semua } A_i)^c = \text{minimal satu } A_i^c$. (2) $(\text{minimal satu } A_i)^c = \text{tidak ada } A_i$ (semua $A_i^c$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang setiap mesin dari 3 mesin bebas bekerja baik adalah $0{,}9$, peluang 'semua bekerja baik' adalah $0{,}9^3 = 0{,}729$. Maka peluang 'minimal satu rusak' adalah $1 - 0{,}729 = 0{,}271$, jauh berbeda dari peluang 'semua rusak' ($0{,}1^3 = 0{,}001$). Latihan: tuliskan negasi dan peluang dari 'tidak ada lampu yang mati' untuk 2 lampu berpeluang mati $0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kalimat kuantifikasi dasar; perhitungan banyak peristiwa dibahas lanjut di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti hukum De Morgan Bab 2 dan aturan komplemen Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(\text{tidak semua baik}) = P(\text{semua rusak})$ sehingga meremehkan risiko kegagalan sistem secara ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Kekeliruan penjudi dan salah baca data sampel kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit anggapan 'setelah 5 kali merah, berikutnya pasti hitam' dan penarikan kesimpulan gegabah dari $n$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak argumen kekeliruan penjudi dan menghitung fluktuasi normal pada sampel kecil [S2].</p>
  <h4>Poin bahasan</h4><p>Peluang barisan $AAAAAG$ sama persis dengan $AAAAAA$ ($1/64$); tidak ada memori pada proses bebas; lebarnya ketidakpastian estimasi saat $n = 10$ atau $n = 20$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias hukum bilangan kecil adalah kecenderungan menganggap sampel kecil sudah harus mencerminkan rasio populasi sejati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $n = 6$ lemparan koin seimbang, peluang hasil ekstrem (6 angka atau 6 gambar) adalah $2/64 = 3{,}125\%$; kemunculannya tidak otomatis membuktikan koin rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah koin dilempar 5 kali dan seluruhnya menghasilkan angka ($A$). Peluang lemparan ke-6 menghasilkan angka tetap $1/2 = 0{,}50$, sama persis dengan lemparan ke-1. Latihan: mengapa seorang penjudi yang selalu bertaruh berlawanan setelah 4 kali hasil sama tetap memiliki peluang menang $1/2$ pada roda rolet ideal?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk percobaan independen; tidak berlaku untuk proses dengan umpan balik fisik atau keausan alat.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 8 dan mempersiapkan analisis sampel kecil Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frasa 'seimbang dalam jangka panjang' berarti alam wajib memaksa penyimpangan segera terbayar pada putaran berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan ruang sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank latihan terstruktur untuk mengasah keterampilan mendaftar ruang sampel, menggambar diagram pohon, dan memetakan peristiwa himpunan.</p>
  <details>
  <summary><h3>A. Latihan koin, dadu, dan objek kombinasi kecil</h3></summary>
  <p><strong>Catatan:</strong> Menulis ruang sampel berurut lengkap dan menghitung ukuran himpunan bagian untuk dua sampai tiga percobaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan $\Omega$, $|\Omega|$, dan anggota peristiwa target secara bebas kesalahan [S2].</p>
  <h4>Poin bahasan</h4><p>Soal 3 koin; soal 1 koin + 1 dadu; soal 2 dadu (jumlah, selisih mutlak, nilai maksimum); pemetaan syarat genap, prima, dan minimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan pemetaan ruang sampel menuntut daftar anggota eksplisit sebelum menghitung rasio peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel matriks $6 \times 6$ untuk dua dadu agar tidak ada satu pun dari $36$ pasangan $(d_1, d_2)$ yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelemparan 2 dadu, peristiwa $A = \{\max(d_1, d_2) = 4\}$ berisi 7 pasangan: $(1,4),(2,4),(3,4),(4,4),(4,3),(4,2),(4,1)$, sehingga $P(A) = 7/36$. Latihan: daftarkan semua pasangan dengan $|d_1 - d_2| = 2$ dan hitung peluangnya.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada ruang sampel kecil ($|\Omega| \le 50$) agar dapat didaftar manual tanpa teknik Buku 02.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung dari Bab 1 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pasangan $(4,4)$ dua kali saat mendaftar baris ke-4 dan kolom ke-4 matriks dua dadu.</p>
  </details>
  <details>
  <summary><h3>B. Latihan pengambilan bola dengan dan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ukuran serta anggota ruang sampel pada penarikan dua tahap dengan dan tanpa pengembalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan diagram pohon dengan pengembalian versus tanpa pengembalian secara tepat [S2].</p>
  <h4>Poin bahasan</h4><p>Kantong berisi 3 bola berbeda label ($M_1, M_2, B$); daftar 9 pasangan dengan pengembalian vs 6 pasangan tanpa pengembalian; perbandingan peluang terambil warna sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengambilan tanpa pengembalian melarang elemen diagonal $(x, x)$ muncul pada ruang sampel berurut dua tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $N$ bola berbeda: dengan pengembalian $|\Omega| = N^2$; tanpa pengembalian $|\Omega| = N(N-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kantong $\{M_1, M_2, B\}$ diambil 2 bola berurutan: dengan pengembalian ada 9 hasil dan 5 berwarna sama ($P = 5/9$); tanpa pengembalian ada 6 hasil dan 2 berwarna sama ($P = 2/6 = 1/3$). Latihan: ulangi untuk kantong berisi 2 merah dan 2 biru.</p>
  <h4>Batas Cakupan</h4><p>Penarikan berukuran besar ($k \ge 4$) diselesaikan dengan rumus permutasi/kombinasi di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi sebelum transisi ke kombinatorika formal Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan label bola kembar sehingga salah menghitung peluang warna sama.</p>
  </details>
  <details>
  <summary><h3>C. Latihan percobaan dengan aturan berhenti dini</h3></summary>
  <p><strong>Catatan:</strong> Membangun pohon hasil untuk permainan atau inspeksi yang berhenti saat syarat tertentu tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ruang sampel tak seragam panjang lintasan dari permainan berseri hingga maksimum 4 langkah [S1].</p>
  <h4>Poin bahasan</h4><p>Pertandingan 'best of 3' (berhenti begitu satu tim menang 2 kali); inspeksi barang hingga menemukan 2 barang cacat atau 4 barang diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan berhenti (stopping rule) menghentikan percobaan bertahap segera setelah kondisi terminal terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pertandingan 'best of 3' antara tim $A$ dan $B$, ruang sampelnya memiliki tepat 6 lintasan: $\{AA, BB, ABA, ABB, BAA, BAB\}$ (bukan $2^3 = 8$).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kedua tim sama kuat ($p = 0{,}5$), peluang pertandingan selesai tepat dalam 2 gim adalah $P(AA) + P(BB) = 1/4 + 1/4 = 1/2$, dan selesai dalam 3 gim adalah $4 \times (1/8) = 1/2$. Latihan: susun ruang sampel inspeksi berhenti saat menemukan 1 cacat atau telah memeriksa 3 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bobot berbeda pada setiap panjang lintasan secara umum (dibahas pada distribusi geometrik/binomial negatif).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung diagram pohon Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memakai peluang $1/6$ untuk tiap lintasan pada 'best of 3' padahal panjang 2 gim berpeluang $1/4$ sedangkan panjang 3 gim berpeluang $1/8$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menerjemahkan kalimat ke operasi himpunan</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi deskripsi tiga peristiwa ($A, B, C$) ke notasi gabungan, irisan, selisih, dan komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan delapan pola kalimat logis ke dalam simbol teori himpunan dengan tepat [S3].</p>
  <h4>Poin bahasan</h4><p>'Hanya $A$'; 'minimal satu'; 'tepat satu'; 'tepat dua'; 'tidak ada satu pun'; 'paling banyak dua'; '$A$ tetapi bukan $B$'; 'keduanya $A$ dan $B$ tetapi bukan $C$'.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspresi kanonik memisahkan suatu kalimat majemuk menjadi irisan atau gabungan saling lepas dari wilayah atomik diagram Venn.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tepat satu dari $(A,B,C)$: $(A\cap B^c\cap C^c) \cup (A^c\cap B\cap C^c) \cup (A^c\cap B^c\cap C)$. Paling banyak dua: $(A \cap B \cap C)^c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk peristiwa 'tepat dua dari $A, B, C$ terjadi', rumusnya adalah $(A\cap B\cap C^c) \cup (A\cap B^c\cap C) \cup (A^c\cap B\cap C)$. Ketiga suku di dalam kurung saling lepas sehingga peluangnya langsung dapat dijumlahkan. Latihan: tuliskan simbol himpunan untuk 'minimal $A$ terjadi bersama tepat satu dari $B$ atau $C$'.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan rumus inklusi-eksklusi tiga himpunan (materi Buku 03).</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 2 dan persiapan Bab 17 (tabel peristiwa).</p>
  <h4>Kesalahan umum</h4><p>Menulis $A \cap B$ untuk 'tepat $A$ dan $B$' padahal $A \cap B$ masih memuat $A \cap B \cap C$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan ruang sampel geometris dua dimensi sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memetakan ruang sampel berupa persegi $[0, T] \times [0, T]$ untuk masalah waktu kedatangan dan pemotongan tali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengarsir daerah peristiwa di bidang Kartesius dan menghitung peluangnya dari rasio luas [S1].</p>
  <h4>Poin bahasan</h4><p>Masalah pertemuan dua orang yang datang acak dalam selang 1 jam dan menunggu maksimal 15 menit; masalah memotong tali menjadi dua bagian dengan rasio tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Model bidang pertemuan menggunakan $\Omega = [0, T]^2$ dengan daerah temu $E = \{(x,y) \in \Omega : |x - y| \le w\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas komplemen $E^c$ terdiri atas dua segitiga siku-siku kongruen bersisi $T - w$, sehingga $P(E) = 1 - \frac{(T - w)^2}{T^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $T = 60$ menit dan waktu tunggu $w = 15$ menit, dua segitiga di luar pita memiliki sisi $45$ menit. Peluang mereka bertemu adalah $1 - \left(\frac{45}{60}\right)^2 = 1 - \frac{9}{16} = \frac{7}{16} = 0{,}4375$. Latihan: berapa waktu tunggu $w$ minimal agar peluang bertemu tepat $75\%$?</p>
  <h4>Batas Cakupan</h4><p>Khusus dua variabel seragam independen pada daerah poligon sederhana.</p>
  <h4>Keterkaitan</h4><p>Penerapan visual langsung Bab 6 (ruang sampel kontinu).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan kasus $|x - y| \le w$ untuk dua sisi garis diagonal ($x - y \le w$ dan $y - x \le w$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan aksioma dan sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keterampilan aljabar peluang: pembuktian sifat turunan dari aksioma, pengisian nilai peluang yang hilang, serta pemakaian batas Boole-Bonferroni.</p>
  <details>
  <summary><h3>A. Latihan menentukan konstanta normalisasi ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Mencari nilai konstanta $c$ agar fungsi bobot memenuhi aksioma normalisasi $\sum p_i = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan konstanta normalisasi pada ruang berhingga dan tercacah serta memverifikasi non-negativitas [S2].</p>
  <h4>Poin bahasan</h4><p>Variasi bobot linier $p_k = c k$; kuadratik $p_k = c k^2$; eksponensial $p_k = c (1/3)^k$ untuk $k \ge 0$ atau $k \ge 1$; pengecekan apakah ada bobot negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta normalisasi adalah bilangan $c > 0$ yang membuat jumlah seluruh bobot fungsi massa sama dengan $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k = 1, ..., n$: $\sum k = \frac{n(n+1)}{2}$. Untuk deret geometri $k = 0, 1, ...$: $\sum r^k = \frac{1}{1-r}$ ($|r|<1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p_k = c / 2^k$ untuk $k = 1, 2, 3, ...$, maka $c \cdot \frac{1/2}{1 - 1/2} = c = 1$. Jika $k$ dimulai dari $0$, maka $c \cdot 2 = 1 \implies c = 1/2$. Latihan: cari $c$ agar $p_k = c(5 - k)$ untuk $k = 1, 2, 3, 4$ sah sebagai ukuran peluang.</p>
  <h4>Batas Cakupan</h4><p>Deret khusus tingkat lanjut (seperti fungsi zeta) cukup disebutkan tanpa penurunan analitis.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar batas awal indeks penjumlahan ($k = 0$ versus $k = 1$) saat menggunakan rumus deret geometri.</p>
  </details>
  <details>
  <summary><h3>B. Latihan aljabar dua peristiwa (gabungan, selisih, komplemen)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan teka-teki aritmatika peluang ketika tiga besaran diketahui dan besaran lain ditanyakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi seluruh 4 wilayah atomik diagram Venn dua peristiwa dari data parsial [S2].</p>
  <h4>Poin bahasan</h4><p>Menghitung $P(A \cup B)$, $P(A \setminus B)$, $P(A^c \cap B^c)$, dan $P(A \triangle B)$ dari tiga masukan seperti $P(A)$, $P(B)$, dan $P(A \cap B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat peluang atomik $p_{11} = P(A\cap B)$, $p_{10} = P(A\cap B^c)$, $p_{01} = P(A^c\cap B)$, dan $p_{00} = P(A^c\cap B^c)$ sepenuhnya menentukan peluang semua kombinasi boolean $A$ dan $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_{10} = P(A) - p_{11}$, $p_{01} = P(B) - p_{11}$, dan $p_{00} = 1 - P(A \cup B) = 1 - (p_{11} + p_{10} + p_{01})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $P(A) = 0{,}52$, $P(B) = 0{,}38$, dan $P(A^c \cap B^c) = 0{,}25$. Maka $P(A \cup B) = 0{,}75$, $p_{11} = 0{,}52 + 0{,}38 - 0{,}75 = 0{,}15$, $p_{10} = 0{,}37$, dan $p_{01} = 0{,}23$. Cek total: $0{,}15 + 0{,}37 + 0{,}23 + 0{,}25 = 1{,}00$. Peluang tepat satu terjadi adalah $0{,}37 + 0{,}23 = 0{,}60$. Latihan: ulangi bila $P(A \triangle B) = 0{,}50$ diberikan sebagai pengganti $P(A^c \cap B^c)$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada dua peristiwa utama.</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 4 dan pengantar tabel kontingensi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek apakah semua empat angka atomik bernilai non-negatif.</p>
  </details>
  <details>
  <summary><h3>C. Latihan batas Boole dan Bonferroni tanpa informasi irisan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan interval nilai mungkin untuk $P(A \cup B)$, $P(A \cap B)$, dan $P(A \cap B \cap C)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas dan bawah ketat untuk gabungan dan irisan saat hanya peluang marginal diketahui [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Batas dua peristiwa; batas tiga peristiwa $P(A \cap B \cap C) \ge P(A) + P(B) + P(C) - 2$; pembuktian kasus ekstrem saat batas tersebut tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ketat (sharp bound) adalah batas yang benar-benar dapat dicapai oleh suatu konfigurasi ruang peluang yang sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiga peristiwa: $\max(0, P(A)+P(B)+P(C)-2) \le P(A\cap B\cap C) \le \min(P(A), P(B), P(C))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam survei, $85\%$ warga punya ponsel pintar ($A$), $80\%$ punya akses internet ($B$), dan $75\%$ punya rekening bank ($C$). Paling sedikit berapa persen yang memiliki ketiganya? $P(A \cap B \cap C) \ge 0{,}85 + 0{,}80 + 0{,}75 - 2 = 0{,}40$ ($40\%$). Latihan: tentukan batas bawah untuk empat peristiwa masing-masing berpeluang $0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pertidaksamaan Bonferroni tingkat tinggi berbasis jumlah irisan berpasangan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 4 dan persiapan penaksiran irisan pada Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi dengan angka $1$ alih-alih $k - 1$ pada batas bawah irisan $k$ peristiwa.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pembuktian identitas pendek dari aksioma</h3></summary>
  <p><strong>Catatan:</strong> Melatih penalaran deduktif dengan membuktikan sifat-sifat peluang seperti subaditivitas dan ketidaksamaan selisih simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun bukti formal 3 sampai 5 baris dengan menyebut aksioma atau sifat yang dipakai pada setiap langkah [S3].</p>
  <h4>Poin bahasan</h4><p>Membuktikan $P(A \triangle B) = P(A) + P(B) - 2P(A \cap B)$; membuktikan $P(A \cap B) \ge P(A) + P(B) - 1$; membuktikan jika $P(A)=1$ maka $P(A \cap B) = P(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti aksiomatik hanya mengizinkan manipulasi himpunan sah, ketiga aksioma Kolmogorov, dan teorema yang sudah dibuktikan sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh struktur bukti $P(A) = 1 \implies P(A \cap B) = P(B)$: karena $P(A^c)=0$ dan $A^c \cap B \subseteq A^c$, monotonisitas memberi $0 \le P(A^c \cap B) \le 0 \implies P(A^c \cap B) = 0$. Lalu $P(B) = P(A \cap B) + P(A^c \cap B) = P(A \cap B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti $P(A \triangle B) = P(A) + P(B) - 2P(A \cap B)$: tulis $A \triangle B = (A \setminus B) \sqcup (B \setminus A)$. Dengan aditivitas, $P(A \triangle B) = [P(A) - P(A\cap B)] + [P(B) - P(A\cap B)] = P(A) + P(B) - 2P(A\cap B)$. Latihan: buktikan $P(A \cup B \cup C) \le P(A) + P(B) + P(C)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teori ukuran abstrak memakai lema Dynkin.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh teori Bab 3 sampai Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membuktikan teorema umum dengan hanya mencoba satu contoh angka tertentu (bukan bukti sah).</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit konsistensi tabel peluang</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan angka pada laporan atau tabel survei yang melanggar aksioma peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan minimal satu kontradiksi aksioma pada tiap kasus tabel yang diberikan [S1].</p>
  <h4>Poin bahasan</h4><p>Memeriksa jumlah baris/kolom; memeriksa batas Bonferroni; memeriksa apakah $P(A \cap B) \le P(A)$ terpenuhi; mengusulkan revisi paling kecil agar konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit konsistensi tabel adalah pemeriksaan sistematis seluruh kendala aljabar dan ketidaksamaan pada sekumpulan nilai peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek: (1) $0 \le p \le 1$; (2) jumlah partisi $= 1$; (3) $P(A\cap B) \le \min(P(A), P(B))$; (4) $P(A\cup B) = P(A)+P(B)-P(A\cap B) \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah klaim menyatakan: $P(A) = 0{,}40$, $P(B) = 0{,}30$, dan $P(A \cap B) = 0{,}35$. Ini langsung gugur karena $P(A \cap B) = 0{,}35 > P(B) = 0{,}30$ (melanggar monotonisitas $A \cap B \subseteq B$). Latihan: audit klaim $P(A) = 0{,}60$, $P(B) = 0{,}50$, $P(A^c \cap B^c) = 0{,}20$, $P(A \cap B) = 0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Audit hanya menjamin koherensi internal angka, bukan kebenaran pengumpulan data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dan Bab 12 sebelum masuk ke soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan jumlah komplemen $1 - P(A \cup B) = P(A^c \cap B^c)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita undian berhadiah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario undian berhadiah sehari-hari (kupon, tiket bernomor, roda hadiah, undian berlapis) ke model ruang sampel dan menghitung peluang menang secara akurat.</p>
  <details>
  <summary><h3>A. Undian satu pemenang dari kupon bernomor</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pemilihan acak seragam satu kupon dan memeriksa kasus satu peserta membeli beberapa kupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang menang, kalah, dan keadilan harga tiket pada undian satu pemenang [S2].</p>
  <h4>Poin bahasan</h4><p>Ruang sampel $N$ kupon berlabel; peluang satu peserta dengan $k$ kupon adalah $k/N$; nilai harapan kasar tiket $k \cdot H / N$ dibanding harga bayar $k \cdot B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Undian adil (fair lottery) adalah undian dengan harga tiket per lembar sama dengan rasio total hadiah dibagi total tiket terjual ($B = H/N$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terjual $N$ kupon dan seorang pembeli memiliki $k$ kupon, maka $P(\text{menang}) = \frac{k}{N}$ dan $P(\text{kalah}) = 1 - \frac{k}{N} = \frac{N-k}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada undian amal berisi $500$ kupon seharga Rp10.000 dengan satu hadiah utama Rp3.000.000, pembeli 15 kupon memiliki peluang menang $15/500 = 0{,}03$ ($3\%$). Nilai harapan hadiah per kupon hanya Rp6.000 (sisa Rp4.000 menjadi donasi). Latihan: berapa kupon yang harus dibeli agar peluang menang minimal $10\%$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pajak hadiah atau strategi pemilihan nomor populer.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung peluang klasik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang menang dua peserta yang masing-masing membeli 5 kupon saling bebas sehingga $P(\text{salah satu menang}) = 1 - (1-5/N)^2$ (sebenarnya saling lepas karena hanya ada 1 pemenang!).</p>
  </details>
  <details>
  <summary><h3>B. Undian beberapa hadiah (hadiah utama dan hiburan)</h3></summary>
  <p><strong>Catatan:</strong> Mempartisi tiket menjadi kelas pemenang hadiah utama, hadiah kedua, hiburan, dan tidak menang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang meraih minimal satu kategori hadiah menggunakan sifat saling lepas [S2].</p>
  <h4>Poin bahasan</h4><p>Satu kupon hanya boleh menang maksimal satu hadiah (ditarik tanpa pengembalian); penjumlahan kategori hadiah yang saling lepas; peluang zonk sebagai komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi hadiah membagi $N$ kupon ke dalam kelas-kelas pemenang dan satu kelas tidak menang sehingga total jumlah kupon tepat $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ada $h_1$ hadiah utama, $h_2$ hadiah kedua, dan $h_3$ hiburan dari $N$ kupon (1 kupon maksimal 1 hadiah), maka $P(\text{menang hadiah}) = \frac{h_1 + h_2 + h_3}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $1.000$ tiket undian, tersedia 1 hadiah utama, 4 hadiah kedua, dan 15 hadiah hiburan. Bagi pemegang 1 tiket: $P(\text{menang sesuatu}) = \frac{1+4+15}{1000} = 0{,}02$ ($2\%$), dan $P(\text{tidak menang}) = 0{,}98$. Latihan: hitung peluang menang jika ada 2 hadiah utama dan 18 hiburan.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk 1 tiket per orang; kepemilikan banyak tiket tanpa pengembalian memerlukan kombinatorika Buku 02.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5 (kejadian saling lepas).</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang menang dari banyak jenis hadiah dengan menjumlahkan peluang seolah-olah selalu berlaku tanpa cek aturan 'satu tiket boleh menang dua kali atau tidak'.</p>
  </details>
  <details>
  <summary><h3>C. Posisi undian dan mitos giliran mengambil tiket</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara elementer bahwa urutan giliran mengambil kupon tertutup tidak mengubah peluang menang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesamaan peluang menang antara pengambil pertama dan pengambil kedua tanpa pengembalian [S1].</p>
  <h4>Poin bahasan</h4><p>Bukti lengkap untuk 3 sampai 4 tiket dengan 1 tiket berhadiah; dekomposisi kasus pengambil pertama menang atau kalah; generalisasi argumen simetri untuk $N$ tiket.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakbergantungan urutan pada penarikan tertutup berarti peluang menang posisi ke-$k$ sama untuk seluruh $k \in \{1, ..., N\}$ sebelum hasil sebelumnya dibuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $N$ kupon dengan $1$ berhadiah: daftar semua $N$ permutasi posisi kupon berhadiah; kupon berhadiah berada di posisi ke-$k$ pada tepat 1 dari $N$ kemungkinan $\implies P(\text{ke-}k) = 1/N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga tiket $\{H, K_1, K_2\}$ diambil bergiliran tanpa dibuka. Ada 6 urutan sama-peluang: $(H,K_1,K_2)$, $(H,K_2,K_1)$, $(K_1,H,K_2)$, $(K_2,H,K_1)$, $(K_1,K_2,H)$, $(K_2,K_1,H)$. Tiket $H$ muncul di posisi 1 sebanyak 2 kali ($2/6=1/3$), posisi 2 sebanyak 2 kali ($1/3$), dan posisi 3 sebanyak 2 kali ($1/3$). Latihan: periksa peluang posisi ke-3 bila tiket berhadiah berjumlah 2 dari 4 tiket.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan peluang rusak segera bila orang ke-1 membuka tiketnya dan mengumumkan hasilnya kepada orang ke-2.</p>
  <h4>Keterkaitan</h4><p>Penerapan argumen simetri Bab 7 dan pencegahan mitos giliran Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Meyakini bahwa mengambil tiket paling awal memberi peluang lebih tinggi karena 'tiket hadiah belum diambil orang'.</p>
  </details>
  <details>
  <summary><h3>D. Undian bertingkat dengan roda putar dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang hadiah pada undian yang mewajibkan peserta lolos babak kualifikasi sebelum memutar roda hadiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan undian dua tahap menggunakan diagram pohon berbobot [S2].</p>
  <h4>Poin bahasan</h4><p>Tahap 1: lolos kualifikasi ($p_1$) atau gagal ($1-p_1$); tahap 2: memilih amplop hadiah ($p_2$); perkalian bobot sepanjang lintasan independen untuk ruang sampel pohon kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon peluang bertahap mencatat bobot bersyarat di tiap cabang dan mengalikan sepanjang lintasan dari akar ke daun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tahap 1 memberi juring emas sebesar $90^\circ/360^\circ = 1/4$ dan tahap 2 berisi 1 hadiah besar dari 5 amplop ($1/5$), maka $P(\text{hadiah besar}) = (1/4)(1/5) = 1/20 = 0{,}05$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bazar sekolah, peserta melempar satu dadu: jika muncul 5 atau 6 ($2/6=1/3$), ia berhak memutar roda berisi 2 segmen 'Hadiah' dan 6 segmen 'Coba Lagi' ($2/8=1/4$). Peluang meraih hadiah adalah $(1/3)(1/4) = 1/12 \approx 0{,}0833$. Latihan: hitung peluang lolos babak pertama namun gagal di roda putar.</p>
  <h4>Batas Cakupan</h4><p>Notasi dan teori peluang bersyarat umum dibahas penuh pada buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Perluasan diagram pohon Bab 1 ke pohon berbobot sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $1/3 + 1/4 = 7/12$ untuk dua tahap berurutan alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kewajaran promosi undian dari sudut pandang peluang</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit klaim pemasaran seperti 'peluang menang tinggi' atau 'setiap 100 pembeli pasti 1 menang'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi klaim peluang menyesatkan pada promosi ritel dan undian konsumen [S1].</p>
  <h4>Poin bahasan</h4><p>Perbedaan '1 pemenang dijamin per 100 tiket' versus 'tiap tiket punya peluang independen $1/100$'; perbandingan peluang tidak menang pada 100 tiket independen ($0{,}99^{100} \approx 36{,}6\%$); dampak kuota jumlah peserta maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi peluang undian menyatakan secara eksplisit ukuran ruang sampel $N$, mekanisme pengembalian, dan kepastian jumlah hadiah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada undian gosok independen dengan $p = 1/100$ per bungkus, membeli $100$ bungkus tidak memberi peluang $100\%$, melainkan $1 - (0{,}99)^{100} \approx 0{,}6340$ ($63{,}4\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 50 pembeli masing-masing membeli 1 bungkus berhadiah independen $p = 0{,}02$, peluang tidak satu pun menang adalah $0{,}98^{50} \approx 0{,}3642$. Jadi peluang minimal satu pemenang hanya $63{,}58\%$, bukan $100\%$. Latihan: berapa bungkus independen yang harus dibeli agar peluang menang minimal satu melebihi $50\%$ untuk $p = 0{,}01$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum regulasi undian berhadiah di yurisdiksi tertentu.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan aturan komplemen Bab 4 dan kewaspadaan peluang kecil Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $n \times p$ untuk kejadian independen (misal $100 \times 0{,}01 = 1{,}00$) sehingga menyimpulkan kemenangan pasti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang dari data kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan kehati-hatian saat memperkirakan peluang dari sampel pengamatan berukuran kecil ($n \le 30$), termasuk fenomena nol kejadian dan penghalusan Laplace.</p>
  <details>
  <summary><h3>A. Mengapa $n_A / n$ berisiko tinggi pada sampel kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lebarnya variasi acak frekuensi relatif ketika $n$ hanya 5, 10, atau 20 pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan simpangan baku galat taksiran $f_n(A)$ pada $n = 10$ versus $n = 100$ dan $n = 1.000$ [S2].</p>
  <h4>Poin bahasan</h4><p>Rumus standar deviasi proporsi $\sqrt{p(1-p)/n}$; tabel perbandingan pada $p = 0{,}5$; mengapa satu perubahan hasil tunggal pada $n = 5$ menggeser taksiran sebesar $0{,}20$ ($20\%$!).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat sampling (sampling error) adalah selisih acak antara frekuensi relatif sampel $f_n(A)$ dan peluang sejati $P(A)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $p = 0{,}5$: $\sigma_n = \frac{0{,}5}{\sqrt{n}}$. Untuk $n = 10$, $\sigma \approx 0{,}158$; untuk $n = 100$, $\sigma = 0{,}050$; untuk $n = 1.000$, $\sigma \approx 0{,}016$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari pengujian $n = 10$ prototipe baterai, 8 berhasil ($f_{10} = 0{,}80$). Jika satu saja berubah menjadi gagal, taksiran anjlok ke $0{,}70$. Dengan margin kasar $\pm 2\sigma \approx \pm 0{,}25$, data ini belum cukup untuk membedakan kualitas $0{,}60$ dari $0{,}95$. Latihan: hitung $\sigma_n$ untuk $p = 0{,}2$ dan $n = 25$.</p>
  <h4>Batas Cakupan</h4><p>Interval kepercayaan eksak (Wilson/Clopper-Pearson) dipelajari di bidang Statistika Inferensial.</p>
  <h4>Keterkaitan</h4><p>Pengembangan kritis dari Bab 8 (Tafsiran frekuentis).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka $f_{10} = 0{,}8000$ dengan empat desimal seolah-olah taksiran itu memiliki presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya kesimpulan nol kejadian (0 dari $n$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mengamati 0 kegagalan dalam 10 atau 30 uji coba tidak membuktikan peluang gagal sama dengan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan aturan praktis tiga (rule of three) untuk menaksir batas atas peluang dari 0 kejadian [S1].</p>
  <h4>Poin bahasan</h4><p>Peluang melihat 0 kejadian dalam $n$ uji bila $p > 0$ adalah $(1-p)^n$; penurunan aturan tiga: $(1-p)^n = 0{,}05 \implies p \approx \frac{\ln 20}{n} \approx \frac{3}{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tiga (rule of three) menyatakan bahwa bila 0 kejadian tercatat dalam $n$ pengamatan independen ($n \ge 20$), batas atas kasar ~95% peluang kejadian adalah sekitar $3/n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $(1 - p_{\max})^n = 0{,}05 \implies p_{\max} = 1 - 0{,}05^{1/n} \approx \frac{2{,}996}{n} \approx \frac{3}{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perangkat baru diuji pada $n = 30$ siklus tanpa satu pun kerusakan ($0/30$). Alih-alih mengklaim 'mustahil rusak ($P=0$)', aturan tiga memperingatkan bahwa peluang rusak masih mungkin mencapai sekitar $3/30 = 0{,}10$ ($10\%$). Latihan: bandingkan hasil eksak $1 - 0{,}05^{1/50}$ dengan aturan tiga $3/50$ untuk $n = 50$.</p>
  <h4>Batas Cakupan</h4><p>Aturan tiga adalah pendekatan kasar untuk $n$ cukup besar ($n \ge 20$); untuk $n < 10$ gunakan rumus eksak $1 - 0{,}05^{1/n}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung peringatan memotong peluang ke nol pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $P(\text{gagal}) = 0$ dalam analisis risiko hanya karena kegagalan belum terjadi pada beberapa percobaan awal.</p>
  </details>
  <details>
  <summary><h3>C. Aturan suksesi Laplace sebagai penghalusan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan estimator $(k + 1) / (n + 2)$ untuk menghindari taksiran ekstrem $0$ atau $1$ pada data kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan taksiran penghalusan Laplace untuk data biner berukuran kecil [S1].</p>
  <h4>Poin bahasan</h4><p>Perbandingan $k/n$ versus $(k+1)/(n+2)$; makna intuitif menambah 1 sukses semu dan 1 gagal semu; perilaku saat $n$ membesar (kembali mendekati $k/n$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan suksesi Laplace (add-one smoothing) menaksir peluang sukses dari $k$ sukses dalam $n$ percobaan sebagai $\hat{p}_L = \frac{k + 1}{n + 2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k$ kategori hasil yang mungkin (bukan hanya biner): $\hat{p}_i = \frac{n_i + 1}{n + k}$. Cek jumlah: $\sum_{i=1}^k \frac{n_i + 1}{n + k} = \frac{n + k}{n + k} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 3 percobaan pertama seluruhnya sukses ($k=3, n=3$), taksiran frekuensi relatif memberi $3/3 = 1{,}00$ (terlalu yakin), sedangkan aturan suksesi Laplace memberi $\frac{3+1}{3+2} = \frac{4}{5} = 0{,}80$. Saat $k=300, n=300$, nilainya $\frac{301}{302} \approx 0{,}9967$ (pengaruh penghalusan memudar). Latihan: hitung taksiran Laplace bila 0 dari 4 uji gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan distribusi Beta-Binomial formal (dibahas di rumpun statistika Bayesian).</p>
  <h4>Keterkaitan</h4><p>Menjembatani tafsiran frekuentis Bab 8 dan tafsiran subjektif Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai $(k+1)/(n+2)$ pada masalah dengan $k = 4$ kategori sehingga jumlah seluruh peluang kategori melebihi $1$.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan dua sampel kecil tanpa bias Simpson sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan agar tidak merata-ratakan dua frekuensi relatif secara polos ketika ukuran sampel berbeda jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi relatif gabungan yang benar memakai jumlah kejadian total dibagi total percobaan [S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan rata-rata terbobot $\frac{k_1 + k_2}{n_1 + n_2}$ versus rata-rata polos $\frac{k_1/n_1 + k_2/n_2}{2}$; kapan penggabungan dua sampel justru keliru akibat perbedaan populasi (pengantar kualitatif paradoks Simpson).</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi gabungan (pooled proportion) dari dua kelompok sejenis adalah $\hat{p}_{\text{gab}} = \frac{k_1 + k_2}{n_1 + n_2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu jumlahkan pembilang dan penyebut secara terpisah: $\frac{k_1 + k_2}{n_1 + n_2}$, bukan $\frac{1}{2}(\frac{k_1}{n_1} + \frac{k_2}{n_2})$ kecuali $n_1 = n_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji lab A mencatat $1/2$ sukses ($50\%$) dan uji lab B (dengan protokol identik) mencatat $18/20$ sukses ($90\%$). Rata-rata polos memberi $70\%$ (salah), sedangkan proporsi gabungan yang tepat adalah $\frac{1 + 18}{2 + 20} = \frac{19}{22} \approx 86{,}4\%$. Latihan: hitung proporsi gabungan jika lab A mencatat $4/10$ dan lab B mencatat $24/40$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci paradoks Simpson terkait peluang bersyarat ada pada buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis konsistensi data Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata persentase dua laporan tanpa memeriksa bobot ukuran sampel masing-masing.</p>
  </details>
  <details>
  <summary><h3>E. Menyajikan taksiran peluang secara jujur dan transparan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun praktik terbaik melaporkan angka peluang dari data kecil agar tidak menyesatkan pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan laporan taksiran peluang yang mencantumkan rasio asli ($k/n$), pembulatan wajar, dan catatan ketidakpastian [S3].</p>
  <h4>Poin bahasan</h4><p>Selalu cantumkan $k$ dan $n$ asli bersama persentase; hindari desimal berlebihan; catat asumsi kondisi percobaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan peluang transparan menyebutkan ukuran sampel, definisi tepat peristiwa, dan metode taksiran (frekuensi relatif vs penghalusan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format pelaporan baku: 'Dari $n$ pengamatan, peristiwa $A$ muncul $k$ kali ($f_n = k/n \approx X\%$; batas ketidakpastian kasar $\pm ...$ atau penghalusan Laplace $\hat{p}_L$).'</p>
  <h4>Contoh &amp; latihan</h4><p>Alih-alih menulis 'tingkat keberhasilan metode baru adalah 75%', tulis 'pada uji awal $n = 8$ sampel, 6 berhasil ($6/8 = 75\%$; penghalusan Laplace $7/10 = 70\%$, ukuran sampel masih kecil)'. Latihan: perbaiki kalimat '0% kemungkinan gagal' untuk uji 15 unit tanpa cacat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan format tabel publikasi jurnal tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum menyusun tabel peristiwa Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan nilai $n$ saat menyampaikan persentase kemenangan atau keberhasilan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel peristiwa dan peluang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengorganisasikan ruang sampel, partisi, peluang atomik, dan fungsi komplementer ke dalam tabel terstruktur untuk mempercepat verifikasi aksioma dan perhitungan.</p>
  <details>
  <summary><h3>A. Tabel distribusi peluang diskrit berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel tiga kolom standar: titik sampel/kelas, bobot peluang, dan peluang kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel distribusi peluang lengkap dan memverifikasi bahwa jumlah kolom bobot tepat $1$ [S2].</p>
  <h4>Poin bahasan</h4><p>Kolom peristiwa elementer $\omega_i$; kolom bobot $P(\{\omega_i\})$; kolom kumulatif $F_i = \sum_{j \le i} p_j$; baris total sebagai audit normalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel distribusi peluang adalah penyajian matriks dari pasangan $(x_i, p_i)$ untuk seluruh nilai yang mungkin pada ruang sampel berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat validitas tabel: setiap $p_i \ge 0$, jumlah $\sum_{i=1}^n p_i = 1$, dan nilai kumulatif terakhir $F_n = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jumlah mata 2 dadu ($2$ sampai $12$), baris nilai $2, 3, 4$ memiliki peluang $1/36, 2/36, 3/36$ dan kumulatif $1/36, 3/36, 6/36$. Nilai $P(\text{jumlah} \le 4)$ langsung terbaca $= 6/36 = 1/6$. Latihan: susun tabel serupa untuk banyak angka pada pelemparan 3 koin seimbang.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan formal variabel acak dan fungsi massa peluang (PMF) dibahas mendalam di rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3, Bab 5, dan Bab 6 ke format kerja cepat.</p>
  <h4>Kesalahan umum</h4><p>Menulis pembilang tidak konsisten sehingga jumlah pecahan tidak tepat $1$ akibat galat pembulatan.</p>
  </details>
  <details>
  <summary><h3>B. Tabel silang $2 \times 2$ untuk dua peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan tabel kontingensi peluang bersama dan marginal guna menghitung gabungan, irisan, dan selisih tanpa menghafal rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi seluruh sel dalam dan margin dari tabel peluang $2 \times 2$ hanya dari tiga sel bebas [S1].</p>
  <h4>Poin bahasan</h4><p>Empat sel dalam: $P(A\cap B), P(A\cap B^c), P(A^c\cap B), P(A^c\cap B^c)$; dua margin baris $P(A), P(A^c)$; dua margin kolom $P(B), P(B^c)$; pojok kanan bawah wajib $1{,}00$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel peluang bersama $2 \times 2$ menyusun partisi empat wilayah atomik ruang sampel ke dalam matriks baris-kolom beserta jumlah marginalnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap baris dan kolom memenuhi penjumlahan lokal: $P(A\cap B) + P(A\cap B^c) = P(A)$, dan $P(A) + P(A^c) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $P(A) = 0{,}60$, $P(B) = 0{,}45$, dan $P(A \cap B) = 0{,}25$: tabel langsung memberi $P(A\cap B^c) = 0{,}35$, $P(A^c\cap B) = 0{,}20$, dan $P(A^c\cap B^c) = 0{,}20$. Dari tabel terbaca $P(A \cup B) = 1 - 0{,}20 = 0{,}80$. Latihan: lengkapi tabel bila diketahui $P(A^c) = 0{,}30$, $P(B) = 0{,}50$, dan $P(A^c \cap B) = 0{,}12$.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup perhitungan rasio baris $P(A \mid B)$ (peluang bersyarat).</p>
  <h4>Keterkaitan</h4><p>Representasi matriks langsung dari diagram Venn Bab 2 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan keempat sel dalam beserta marginnya sehingga menghasilkan total $2{,}00$ atau $3{,}00$.</p>
  </details>
  <details>
  <summary><h3>C. Tabel rangkuman sifat dan rumus dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu halaman referensi cepat untuk seluruh hukum Bab 1 sampai Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan perhitungan (komplemen, gabungan, selisih, batas) langsung ke rumus yang sah beserta syarat berlakunya [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Kolom: nama sifat, rumus, syarat berlaku, dan peringatan jebakan umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel referensi cepat memadatkan definisi, aksioma, dan teorema turunan beserta syarat penerapan agar bebas salah pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Komplemen: $P(A^c) = 1 - P(A)$ (selalu). 2) Saling lepas: $P(A\cup B) = P(A)+P(B)$ (hanya jika $A\cap B=\emptyset$). 3) Umum: $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ (selalu). 4) Klasik: $|A|/|\Omega|$ (berhingga &amp; simetris). 5) Boole: $P(\bigcup A_i) \le \sum P(A_i)$ (selalu).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat diminta $P(A \cup B)$ dengan informasi 'tidak saling lepas', tabel langsung menunjuk rumus (3) alih-alih rumus (2). Latihan: tambahkan baris untuk aturan selisih $P(B \setminus A)$ dan batas Bonferroni dua peristiwa.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat rumus kombinatorika Buku 02 maupun inklusi-eksklusi tiga himpunan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Panduan navigasi menjelang kajian kasus kartu bridge Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kolom 'syarat berlaku' di sebelah kanan rumus.</p>
  </details>
  <details>
  <summary><h3>D. Audit pembulatan dan rekonsiliasi jumlah baris</h3></summary>
  <p><strong>Catatan:</strong> Menangani selisih kecil seperti $0{,}999$ atau $1{,}001$ yang sering muncul saat membulatkan tabel peluang desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonsiliasi galat pembulatan tabel desimal dan menjaga konsistensi margin [S2].</p>
  <h4>Poin bahasan</h4><p>Penggunaan pecahan eksak selama perhitungan antara; konversi desimal hanya pada kolom tampilan akhir; catatan kaki bila jumlah tampilan meleset $0{,}001$ karena pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat rekonsiliasi pembulatan adalah selisih kecil antara $\sum \text{round}(p_i)$ dan $1{,}000$ akibat pembulatan independen tiap sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiga kejadian sama-peluang $1/3$: masing-masing dibulatkan menjadi $0{,}333$, sehingga jumlah tampilan $0{,}999$. Wajib sertakan catatan 'jumlah tidak tepat $1{,}000$ karena pembulatan'.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel frekuensi $n = 15$ dengan hitungan $(4, 6, 5)$, pecahan eksaknya $(4/15, 6/15, 5/15)$ berjumlah tepat $1$. Jika ditampilkan dua desimal $(0{,}27, 0{,}40, 0{,}33)$, jumlahnya kebetulan tepat $1{,}00$. Latihan: periksa apakah $(1/7, 2/7, 4/7)$ berjumlah tepat $1{,}00$ bila dibulatkan dua desimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pembulatan kuota terbesar (largest remainder method).</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik pelaporan jujur Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengubah salah satu angka secara besar-besaran tanpa catatan agar totalnya dipaksa menjadi $1{,}00$.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah diagram pohon ke tabel peluang</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan representasi visual pohon (Bab 1) dengan representasi matriks tabel (Bab 17) untuk masalah yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi daun diagram pohon berurut menjadi baris tabel distribusi peluang tanpa kehilangan satu pun titik sampel [S1].</p>
  <h4>Poin bahasan</h4><p>Pengelompokan daun dengan hasil agregat sama; penjumlahan bobot tiap kelompok; verifikasi total seluruh daun $= 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Agregasi pohon ke tabel adalah pemetaan banyak-ke-satu dari ruang sampel berurut $\Omega$ ke kelas peristiwa ringkasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap nilai kelas $y$, $P(Y = y) = \sum_{\omega : Y(\omega) = y} P(\{\omega\})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3 lemparan koin seimbang (8 daun masing-masing $1/8$), agregasi menurut jumlah angka memberi tabel: 0 angka ($1/8$), 1 angka ($3/8$), 2 angka ($3/8$), 3 angka ($1/8$). Totalnya $8/8 = 1$. Latihan: ubah pohon pertandingan 'best of 3' Bab 13 menjadi tabel peluang durasi gim (2 gim vs 3 gim).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ruang sampel diskrit berukuran kecil.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1, Bab 13, dan Bab 17 sebagai persiapan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan atau menjumlahkan semua cabang daun yang bermuara ke nilai agregat yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus peluang pada kartu bridge</h2></summary>
<p><strong>Catatan:</strong> Bab puncak terpadu ini menerapkan seluruh konsep dasar buku (ruang sampel simetris, operasi peristiwa, komplemen, saling lepas, dan batas peluang) pada dek standar 52 kartu permainan bridge.</p>
  <details>
  <summary><h3>A. Anatomi ruang sampel dek 52 kartu bridge</h3></summary>
  <p><strong>Catatan:</strong> Memetakan struktur dua dimensi dek standar (4 jenis x 13 nilai) sebagai model klasik paling kaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan seluruh partisi utama dek 52 kartu beserta kardinalitas masing-masing tanpa ragu [S2].</p>
  <h4>Poin bahasan</h4><p>4 jenis (suit): Sekop ($\spadesuit$), Hati ($\heartsuit$), Wajik ($\diamondsuit$), Keriting ($\clubsuit$) masing-masing 13 kartu; 2 warna (Merah 26, Hitam 26); 13 peringkat ($2$ sampai $10$, $J, Q, K, A$); kartu kehormatan/honour ($10, J, Q, K, A$ = 20 kartu).</p>
  <h4>Definisi &amp; notasi</h4><p>Dek bridge standar adalah himpunan terstruktur $\Omega = S \times R$ dengan $|S| = 4$ jenis dan $|R| = 13$ peringkat, sehingga $|\Omega| = 52$ kartu berbeda [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena setiap kartu unik dan pengocokan dianggap seragam, untuk penarikan satu kartu berlaku $P(A) = |A|/52$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu kehormatan (honour: $A, K, Q, J, 10$) berjumlah $4 \times 5 = 20$ kartu, sehingga $P(\text{honour}) = 20/52 = 5/13$. Kartu bergambar (face: $J, Q, K$) berjumlah $4 \times 3 = 12$ kartu, memberi $P(\text{face}) = 12/52 = 3/13$. Latihan: hitung peluang menarik kartu merah bernilai bilangan genap ($2, 4, 6, 8, 10$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kartu joker.</p>
  <h4>Keterkaitan</h4><p>Penerapan terpadu Bab 1, Bab 2, dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kartu As atau angka 10 ke dalam hitungan 'kartu bergambar' ($J, Q, K$).</p>
  </details>
  <details>
  <summary><h3>B. Peluang gabungan dan irisan jenis serta peringkat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang peristiwa majemuk seperti 'Sekop atau As' dan 'Merah atau kartu bergambar' pada penarikan satu kartu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan penjumlahan, selisih, dan komplemen pada partisi ortogonal dek kartu [S1].</p>
  <h4>Poin bahasan</h4><p>Gabungan jenis dan peringkat; pembuktian independensi antara jenis ($S$) dan peringkat ($R$) pada penarikan satu kartu ($P(S_i \cap R_j) = 1/52 = (1/4)(1/13)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi ortogonal jenis dan peringkat berarti setiap pasangan satu jenis dan satu peringkat beririsan tepat pada satu kartu tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{Hati} \cup \text{Honour}) = \frac{13}{52} + \frac{20}{52} - \frac{5}{52} = \frac{28}{52} = \frac{7}{13}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang menarik kartu bukan Hati dan bukan kartu As adalah $P(H^c \cap A^c) = 1 - P(H \cup A) = 1 - \left(\frac{13+4-1}{52}\right) = 1 - \frac{16}{52} = \frac{36}{52} = \frac{9}{13}$. Latihan: hitung $P(\text{Hitam} \setminus \text{kartu } \le 5)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk penarikan satu kartu acak dari dek penuh.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 4, Bab 5, dan tabel $2 \times 2$ Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi irisan saat menghitung $P(\text{Merah} \cup \text{Wajik})$ (karena Wajik $\subseteq$ Merah, jawabannya tetap $26/52 = 1/2$!).</p>
  </details>
  <details>
  <summary><h3>C. Peluang penarikan dua kartu berurutan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ruang sampel berurut $52 \times 51 = 2.652$ untuk menghitung peluang pasangan kartu awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang sepasang As, sepasang Sekop, dan minimal satu As pada penarikan dua kartu [S2].</p>
  <h4>Poin bahasan</h4><p>Penentuan $|\Omega| = 52 \times 51 = 2.652$; pasangan As berjumlah $4 \times 3 = 12$; pasangan Sekop berjumlah $13 \times 12 = 156$; penggunaan komplemen untuk minimal satu As.</p>
  <h4>Definisi &amp; notasi</h4><p>Penarikan dua kartu berurutan tanpa pengembalian memakai himpunan pasangan $(c_1, c_2)$ dengan $c_1 \neq c_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{keduanya As}) = \frac{4 \times 3}{52 \times 51} = \frac{12}{2.652} = \frac{1}{221}$. $P(\text{tanpa As}) = \frac{48 \times 47}{52 \times 51} = \frac{2.256}{2.652} = \frac{188}{221}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan aturan komplemen, peluang memperoleh minimal satu kartu As pada dua kartu pertama adalah $1 - \frac{188}{221} = \frac{33}{221} \approx 0{,}1493$ ($14{,}9\%$). Latihan: hitung peluang kedua kartu memiliki jenis (suit) yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan rumus kombinasi $\binom{52}{13}$ untuk tangan penuh 13 kartu (dikerjakan di Buku 02).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 13 dan pengantar kebutuhan kombinatorika Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Memakai penyebut $52 \times 52 = 2.704$ untuk pengambilan kartu tanpa pengembalian.</p>
  </details>
  <details>
  <summary><h3>D. Sistem poin kartu kehormatan (High Card Points / HCP)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan distribusi nilai poin Milton Work ($A=4, K=3, Q=2, J=1$, lainnya $0$) pada satu kartu acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel distribusi peluang HCP satu kartu dan memverifikasi total peluangnya [S2].</p>
  <h4>Poin bahasan</h4><p>Bobot poin: $0$ (36 kartu), $1$ (4 kartu $J$), $2$ (4 kartu $Q$), $3$ (4 kartu $K$), $4$ (4 kartu $A$); perhitungan peluang mendapat kartu bernilai minimal $2$ poin.</p>
  <h4>Definisi &amp; notasi</h4><p>High Card Points (HCP) adalah sistem penilaian kekuatan tangan standar dalam permainan bridge (total seluruh dek $= 4 \times (4+3+2+1) = 40$ poin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Distribusi satu kartu: $P(0) = 36/52 = 9/13$; $P(1) = P(2) = P(3) = P(4) = 4/52 = 1/13$. Cek jumlah: $9/13 + 4(1/13) = 13/13 = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang menarik satu kartu bernilai HCP minimal 2 poin ($Q, K,$ atau $A$) adalah $1/13 + 1/13 + 1/13 = 3/13 \approx 0{,}2308$. Peluang kartu tidak bernilai poin adalah $9/13 \approx 0{,}6923$. Latihan: hitung peluang menarik dua kartu tanpa pengembalian yang keduanya bernilai poin $> 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan distribusi total HCP pada tangan 13 kartu dilakukan setelah menguasai kombinatorika Buku 02 dan variabel acak rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan tabel distribusi Bab 17 dengan aplikasi nyata permainan strategi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kartu 10 sebagai bernilai 1 HCP (dalam sistem HCP Milton Work, kartu 10 bernilai 0).</p>
  </details>
  <details>
  <summary><h3>E. Simetri pembagian tangan dan posisi pemain</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa setiap pemain bridge (Utara, Timur, Selatan, Barat) memiliki peluang identik memperoleh kartu As Sekop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan argumen simetri untuk menghitung peluang distribusi kartu tunggal antar 4 pemain tanpa faktorial besar [S1].</p>
  <h4>Poin bahasan</h4><p>Setiap pemain menerima 13 dari 52 kartu; simetri pembagian seragam memberi $P(\text{As Sekop di Utara}) = 13/52 = 1/4$; sifat serupa untuk posisi tertentu pada urutan pembagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri pembagian (dealing symmetry) menyatakan bahwa tidak ada satu kursi pemain pun yang diuntungkan selama pengocokan acak merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah kartu spesifik dibagi ke 4 pemain sama banyak (masing-masing 13 kartu), peluang kartu itu berada di satu pemain tertentu adalah tepat $\frac{13}{52} = \frac{1}{4}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pemain bridge bernama Utara pasti menerima tepat 13 kartu. Apa pun kartu spesifik yang dipilih (misal Raja Hati), peluang kartu itu berada di tangan Utara selalu $1/4$, di Timur $1/4$, di Selatan $1/4$, dan di Barat $1/4$. Latihan: jika satu pemain telah melihat 13 kartunya dan tidak ada As Sekop di sana, berapakah peluang As Sekop berada di tangan pasangannya (Selatan) dari 39 kartu sisanya?</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas satu kartu spesifik atau informasi parsial dasar; perhitungan peluang split 3-2 membutuhkan kombinasi Buku 02.</p>
  <h4>Keterkaitan</h4><p>Penerapan puncak argumen simetri Bab 7 dan perbandingan batas tanpa/dengan informasi baru Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira kartu yang dibagikan pertama (urutan ke-1) lebih sering menjadi kartu bernilai tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Audit batas peluang pada klaim strategi bridge</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah sebuah klaim peluang kombinasi dua peristiwa pada kartu bridge mematuhi batas Boole-Bonferroni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji keabsahan pernyataan peluang gabungan/irisan pada skenario kartu bridge memakai batas Bab 4 [S1].</p>
  <h4>Poin bahasan</h4><p>Uji batas bawah $P(A \cap B) \ge P(A) + P(B) - 1$; uji batas atas Boole $P(A \cup B) \le P(A) + P(B)$; pemeriksaan apakah dua peristiwa dapat terjadi bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kelayakan klaim memastikan pernyataan peluang kualitatif maupun numerik pemain tidak melanggar aksioma Kolmogorov.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu $P(A \cap B) \in [\max(0, P(A)+P(B)-1), \min(P(A), P(B))]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal dalam suatu model pembagian tangan, peluang pemain memiliki minimal 1 As adalah $A$ ($\approx 0{,}696$) dan minimal 1 Raja adalah $B$ ($\approx 0{,}696$). Klaim bahwa peluang ia memiliki keduanya hanya $0{,}25$ langsung terbukti salah karena batas Bonferroni mewajibkan $P(A \cap B) \ge 0{,}696 + 0{,}696 - 1 = 0{,}392$. Latihan: tentukan rentang nilai yang sah untuk $P(A \cup B)$ pada data tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan angka eksak $0{,}696$ memakai kombinatorika di bab ini; angka diberikan sebagai data audit.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus Bab 18 dan menghubungkan kembali ke seluruh prinsip dasar buku.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas Bonferroni hanya valid untuk penarikan 1 kartu dan tidak valid untuk tangan 13 kartu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Daftar Periksa Induk dan Jembatan ke Buku 02</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kompetensi fondasi peluang yang wajib dikuasai sebelum melangkah ke pencacahan kombinatorika formal pada Buku 02.</p>
  <details>
  <summary><h3>A. Daftar periksa ruang sampel, himpunan, dan aksioma</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi penguasaan teknis Bab 1 sampai Bab 6 sebelum masuk ke teknik perhitungan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kesiapan dirinya sendiri dalam memodelkan ruang sampel dan menerapkan ketiga aksioma Kolmogorov [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Mampu membedakan $\Omega$ berurut vs tak berurut; mampu menerapkan hukum De Morgan; mampu memeriksa $\sigma$-algebra sederhana; mampu menurunkan $P(\emptyset)=0$ dan $P(A^c)=1-P(A)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan fondasi berarti pembaca dapat menerjemahkan masalah verbal menjadi model $(\Omega, \mathcal{F}, P)$ yang konsisten sebelum memulai perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: jika $P(A) = 0{,}4$, $P(B) = 0{,}5$, dan $A \cap B = \emptyset$, verifikasi $P(A^c \cap B^c) = 0{,}1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek tiga pernyataan: (a) $\Omega = \{1,2,3,4,5,6\}$ lengkap dan saling lepas; (b) $(A \cup B)^c = A^c \cap B^c$; (c) $P(\text{nilai } = 0{,}5) = 0$ pada interval kontinu $[0,1]$ tidak berarti mustahil. Latihan: buat satu contoh barisan naik untuk uji kekontinuan peluang.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada cakupan fondasi Buku 01.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 1 sampai Bab 6 sebagai prasyarat utama seri Probabilitas.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke rumus kombinasi Buku 02 tanpa memahami mengapa ruang sampel berurut diperlukan untuk bobot sama-peluang.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa tiga tafsiran dan audit kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca mampu membedakan klasik, frekuentis, dan subjektif serta kebal terhadap bias klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari seluruh jebakan utama Bab 7 sampai Bab 12 dalam soal terapan nyata [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tidak menyamakan saling lepas dengan saling bebas; tidak terjebak kekeliruan penjudi; sadar keterbatasan sampel kecil (aturan tiga $3/n$); sadar perbedaan $P(A)=0$ vs $A=\emptyset$.</p>
  <h4>Definisi &amp; notasi</h4><p>Literasi probabilistik adalah kemampuan membaca, menilai, dan mengaudit klaim peluang dalam kehidupan sehari-hari maupun literatur teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat 4 pertanyaan: (1) Apa $\Omega$-nya? (2) Apakah benar sama-peluang? (3) Apakah ada irisan? (4) Apakah sampel $n$ cukup besar?</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika membaca 'uji coba 20 pasien tidak ada efek samping, berarti risiko 0%', pembaca langsung memakai aturan tiga ($3/20 = 15\%$) untuk menilai batas ketidakpastiannya. Latihan: jelaskan mengapa koin yang jatuh angka 6 kali beruntun tidak meningkatkan peluang muncul gambar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup inferensi statistik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 7 sampai Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ukuran sampel $n$ saat membandingkan dua persentase keberhasilan.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa pencacahan manual tidak lagi memadai</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas praktis diagram pohon dan daftar manual ketika $|\Omega|$ melonjak menjadi ribuan atau jutaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kebutuhan mutlak terhadap prinsip pencacahan, permutasi, dan kombinasi pada Buku 02 [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan $|\Omega|$ untuk 2 kartu ($2.652$), 5 kartu ($311.875.200$ berurut), dan 13 kartu ($> 6 \times 10^{11}$ tak berurut); tidak mungkin menggambar pohon manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Ledakan kombinatorial adalah pertumbuhan sangat cepat kardinalitas ruang sampel seiring bertambahnya ukuran percobaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penarikan $k$ kartu berurut dari 52 kartu memiliki $52 \times 51 \times ... \times (52-k+1)$ kemungkinan. Pada $k = 5$, nilainya mencapai $311.875.200$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung peluang mendapatkan satu pasangan kembar (one pair) pada 5 kartu poker, mendaftar satu per satu tidak mungkin dilakukan manusia. Buku 02 akan menurunkan alat pencacahan cepat sehingga peluang itu dapat dihitung dalam satu baris rumus. Latihan: hitung banyak susunan 3 kartu berurut dari dek 52 kartu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus umum $P(n,r)$ dan $C(n,r)$ di sini.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 1 Buku 02 (Aturan Perkalian Pencacahan) [S2].</p>
  <h4>Kesalahan umum</h4><p>Mencoba terus memperluas diagram pohon manual untuk masalah berdimensi besar.</p>
  </details>
  <details>
  <summary><h3>D. Peta keterhubungan ke Buku 02 dan Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 01 sebagai fondasi seluruh rumpun *01. Fondasi dan Penghitungan Peluang*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan alur belajar dari aksioma (Buku 01) ke pencacahan (Buku 02) dan inklusi-eksklusi (Buku 03) [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Buku 01: bahasa himpunan, aksioma, tiga tafsiran. Buku 02: aturan perkalian, permutasi, kombinasi untuk menghitung $|A|$ dan $|\Omega|$. Buku 03: prinsip inklusi-eksklusi untuk gabungan banyak peristiwa dan masalah derangement.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri rumpun memastikan setiap teorema lanjutan berdiri di atas definisi ruang peluang yang kokoh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur studi: Buku 01 (aksioma &amp; ruang sampel) $\to$ Buku 02 (kombinatorika peluang) $\to$ Buku 03 (inklusi-eksklusi) $\to$ Buku berikutnya (peluang bersyarat &amp; variabel acak).</p>
  <h4>Contoh &amp; latihan</h4><p>Kajian kartu bridge pada Bab 18 Buku 01 baru menyentuh 1 sampai 2 kartu; pada Buku 02 pembaca akan dapat menghitung peluang pembagian 13 kartu penuh. Latihan: tinjau kembali daftar bab Buku 02 untuk melihat topik mana yang langsung menjawab pertanyaan tertunda di Bab 18.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci silabus rumpun 02 sampai 06.</p>
  <h4>Keterkaitan</h4><p>Menutup kesatuan arsitektur awal cabang Probabilitas.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan Buku 01 dan menganggap teori peluang hanyalah sekumpulan rumus faktorial.</p>
  </details>
  <details>
  <summary><h3>E. Latihan sintesis penutup dan rujukan bacaan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Memberikan satu soal sintesis menyeluruh yang menggabungkan aksioma, tabel $2 \times 2$, komplemen, dan batas Bonferroni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan minimal empat kompetensi Buku 01 dalam satu kasus terpadu [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Soal sintesis audit sistem peringatan dini; penelusuran lanjut ke Blitzstein &amp; Hwang (2019) Bab 1 [S1], Ross (2018) Bab 2 [S2], dan Grimmett &amp; Stirzaker (2020) Bab 1 [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Soal sintesis menguji apakah konsep yang dipelajari di bab-bab terpisah dapat dihubungkan tanpa kebingungan notasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Soal: dua sensor kebakaran $A$ dan $B$ memiliki peluang mendeteksi asap $P(A) = 0{,}82$ dan $P(B) = 0{,}76$, serta peluang keduanya gagal bersama $P(A^c \cap B^c) = 0{,}04$. (a) Susun tabel peluang $2 \times 2$ lengkap. (b) Hitung $P(A \cup B)$ dan $P(A \cap B)$. (c) Periksa apakah $P(A \cap B)$ memenuhi batas Bonferroni. (d) Nyatakan apakah $A$ dan $B$ saling lepas atau saling bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci ringkas: (a) $P(A\cup B) = 1 - 0{,}04 = 0{,}96$, maka $P(A\cap B) = 0{,}82 + 0{,}76 - 0{,}96 = 0{,}62$; $P(A\cap B^c) = 0{,}20$; $P(A^c\cap B) = 0{,}14$. (b) $0{,}96$ dan $0{,}62$. (c) Batas bawah Bonferroni $0{,}82 + 0{,}76 - 1 = 0{,}58 \le 0{,}62 \le 0{,}76$ (sah). (d) Tidak saling lepas ($0{,}62 \neq 0$); cek saling bebas: $P(A)P(B) = 0{,}82 \times 0{,}76 = 0{,}6232 \approx 0{,}62$ (hampir bebas, tidak persis). Latihan: uji apa yang terjadi jika $P(A^c \cap B^c) = 0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan lanjut mengenai teori ukuran formal memerlukan buku teks pascasarjana.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Blueprint Buku 01 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $A$ dan $B$ pasti saling bebas secara eksak hanya karena $0{,}62$ dekat dengan $0{,}6232$.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Sumber primer dan buku teks baku teori peluang yang digunakan pada buku ini.</p>
<ol>
<li><strong>[S1]</strong> Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (ed. ke-2). Chapman &amp; Hall/CRC Press. ISBN 978-1-138-36991-7. <a href="https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ">https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ</a></li>
<li><strong>[S2]</strong> Ross, S. M. (2018). <em>A First Course in Probability</em> (ed. ke-10). Pearson. ISBN 978-0-13-475311-9. <a href="https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889">https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889</a></li>
<li><strong>[S3]</strong> Grimmett, G., &amp; Stirzaker, D. (2020). <em>Probability and Random Processes</em> (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1. <a href="https://global.oup.com/academic/product/probability-and-random-processes-9780198847601">https://global.oup.com/academic/product/probability-and-random-processes-9780198847601</a></li>
</ol>
</details>
