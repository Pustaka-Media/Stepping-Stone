<h1>Partisi Himpunan</h1>

<p><strong>Bidang:</strong> 01. Matematika<br>
<strong>Cabang:</strong> 05. Logika Matematika<br>
<strong>Rumpun:</strong> 04. Teori Himpunan<br>
<strong>Buku:</strong> Blueprint Buku 25</p>

<p><strong>Batas Cakupan:</strong> pembagian partisi himpunan — bagian-bagian yang saling lepas beserta penutupannya; prinsip inklusi-eksklusi beserta rumus serta pembuktian umumnya menjadi milik cabang Matematika Diskrit Buku 09, perhitungan peluang kombinatorial menjadi milik cabang Probabilitas Buku 03, kelas ekuivalen dari relasi menjadi milik Buku 28, kombinatorika lanjut menjadi milik cabang Matematika Diskrit.</p>

<h2>Daftar Bab Buku 25</h2>

<ol>
  <li>Bab 1: Gagasan Partisi Himpunan</li>
  <li>Bab 2: Partisi Dua Bagian (Dikotomi)</li>
  <li>Bab 3: Partisi Tiga Bagian (Trikotomi)</li>
  <li>Bab 4: Syarat Bagian Saling Lepas Berpasangan</li>
  <li>Bab 5: Gabungan Bagian Menutup Semesta (Exhaustive)</li>
  <li>Bab 6: Banyak Cara Mempartisi: Stirling dan Bell</li>
  <li>Bab 7: Partisi dan Relasi Ekuivalen</li>
  <li>Bab 8: Partisi pada Himpunan Bilangan</li>
  <li>Bab 9: Partisi pada Data Siswa dan Populasi</li>
  <li>Bab 10: Partisi Kasar dan Halus (Penghalusan / Refinement)</li>
  <li>Bab 11: Partisi dan Irisan (Common Refinement)</li>
  <li>Bab 12: Kesalahan Umum dalam Menyusun Partisi</li>
  <li>Bab 13: Partisi dalam Pengelompokan Tugas dan Tim</li>
  <li>Bab 14: Latihan Terpandu Memeriksa Partisi</li>
  <li>Bab 15: Latihan Terpandu Menyusun dan Menghitung Partisi</li>
  <li>Bab 16: Partisi dan Diagram Venn</li>
  <li>Bab 17: Soal Cerita Pembagian Kelompok</li>
  <li>Bab 18: Kajian Kasus Pembagian Jadwal Piket</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Partisi Himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan partisi himpunan melalui tiga aksioma baku—tidak memuat himpunan kosong, saling lepas berpasangan, dan gabungannya menutup seluruh semesta—beserta pembedaannya dari koleksi himpunan bagian sembarang.</p>
  <details>
  <summary><h3>A. Definisi formal partisi dan tiga syarat wajib</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga syarat mutlak agar sebuah koleksi himpunan bagian layak disebut partisi atas himpunan $U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dan menguji tiga aksioma partisi terhadap suatu koleksi himpunan $\mathcal{P}$.</p>
  <h4>Poin bahasan</h4><p>Notasi keluarga blok $\mathcal{P} = \{B_i\}_{i \in I}$; syarat tak kosong ($\emptyset \notin \mathcal{P}$); saling lepas berpasangan ($B_i \cap B_j = \emptyset$ untuk $i \ne j$); menyeluruh/exhaustive ($\bigcup_{i \in I} B_i = U$).</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi $\mathcal{P}$ dari himpunan bagian $U$ disebut <em>partisi</em> dari $U$ jika dan hanya jika: (1) setiap $B \in \mathcal{P}$ memenuhi $B \ne \emptyset$; (2) untuk semua $B_1, B_2 \in \mathcal{P}$ dengan $B_1 \ne B_2$, berlaku $B_1 \cap B_2 = \emptyset$; dan (3) $\bigcup_{B \in \mathcal{P}} B = U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa satu per satu tidak ada blok bernilai $\emptyset$; (2) Periksa seluruh pasangan blok berbeda tidak berbagi elemen; (3) Bentuk gabungan seluruh blok lalu cocokkan persis dengan $U$ tanpa kurang maupun lebih.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1, 2, 3, 4, 5\}$, koleksi $\mathcal{P} = \{\{1, 3\}, \{2, 4\}, \{5\}\}$ adalah partisi: semua blok tak kosong, tidak ada elemen beririsan, dan $\{1,3\} \cup \{2,4\} \cup \{5\} = U$. <strong>Latihan:</strong> Tentukan apakah $\mathcal{Q} = \{\{1, 2\}, \{2, 3\}, \{4\}\}$ merupakan partisi dari $U = \{1, 2, 3, 4\}$, lalu sebutkan syarat mana yang gagal. <strong>Kunci:</strong> Bukan partisi. Syarat ke-2 (saling lepas) gagal karena $\{1, 2\} \cap \{2, 3\} = \{2\} \ne \emptyset$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang topologi atau partisi kesatuan (*partition of unity*) dalam kalkulus. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi utama seluruh Bab 2–18 dan prasyarat relasi ekuivalen pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat $\emptyset \notin \mathcal{P}$ dan menganggap $\{\{1, 2\}, \emptyset\}$ sah sebagai partisi dari $\{1, 2\}$.</p>
  </details>
  <details>
  <summary><h3>B. Istilah blok, sel, dan pemisahan tingkat himpunan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa partisi adalah himpunan yang anggotanya berupa himpunan (blok), bukan elemen dasar $U$ secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan hubungan keanggotaan $x \in B$, $B \in \mathcal{P}$, dan $B \subseteq U$ tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Blok (*block*) atau sel (*cell*); perbedaan notasi $\in$ vs $\subseteq$ pada $\mathcal{P} \subseteq \mathcal{P}_{\text{kuasa}}(U)$; jumlah blok $|\mathcal{P}|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{P}$ adalah partisi dari $U$, maka setiap blok $B$ memenuhi $B \in \mathcal{P}$ sekaligus $B \subseteq U$, sedangkan setiap elemen dasar $x \in U$ berada di dalam tepat satu blok $B \in \mathcal{P}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi elemen dasar $x$ dari $U$; (2) Identifikasi blok $B$ yang berupa himpunan bagian $U$; (3) Tuliskan $\mathcal{P}$ sebagai himpunan berisi blok-blok tersebut (dua lapis kurung kurawal).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $U = \{a, b, c\}$ dan $\mathcal{P} = \{\{a, b\}, \{c\}\}$, maka $a \in \{a, b\}$, $\{a, b\} \in \mathcal{P}$, dan $\{a, b\} \subseteq U$, tetapi $a \notin \mathcal{P}$ dan $|\mathcal{P}| = 2$ (bukan $3$). <strong>Latihan:</strong> Untuk $U = \{1,2,3,4\}$ dan $\mathcal{P} = \{\{1\}, \{2,3\}, \{4\}\}$, tentukan nilai kebenaran dari: (1) $2 \in \mathcal{P}$; (2) $\{2,3\} \in \mathcal{P}$; (3) $\{2,3\} \subseteq \mathcal{P}$; (4) $|\mathcal{P}| = 3$. <strong>Kunci:</strong> (1) Salah ($2 \notin \mathcal{P}$); (2) Benar; (3) Salah ($\{2,3\} \subseteq U$, bukan $\mathcal{P}$); (4) Benar.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam himpunan kuasa (*power set*) sudah dituntaskan pada Buku 24. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan notasi dua lapis kurung kurawal saat menulis jawaban Bab 6 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathcal{P} = \{1, 2, 3\}$ alih-alih $\mathcal{P} = \{\{1\}, \{2\}, \{3\}\}$ untuk partisi tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Contoh partisi dalam kehidupan sehari-hari</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan struktur partisi di luar angka murni agar pembaca memahami intuisi pemisahan tanpa tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi contoh partisi yang sah maupun bukan partisi dari konteks pengelompokan nyata.</p>
  <h4>Poin bahasan</h4><p>Partisi bulan dalam setahun menurut musim/kuartal; partisi rombongan belajar sekolah; non-partisi daftar keanggotaan klub olahraga.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah pengelompokan populasi membentuk partisi apabila setiap individu tercatat pada tepat satu kelompok dan tidak ada kelompok kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ajukan pertanyaan uji pertama: \"Apakah ada satu objek yang masuk dua kelompok sekaligus?\"; (2) Ajukan pertanyaan kedua: \"Apakah ada objek yang tidak masuk kelompok mana pun?\"; (3) Ajukan pertanyaan ketiga: \"Apakah ada kelompok kosong?\"; (4) Jika seluruh jawaban \"tidak\", pengelompokan tersebut adalah partisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembagian 365 hari pada tahun non-kabisat ke 12 bulan (Januari–Desember) membentuk partisi: tiap tanggal ada di tepat satu bulan, tidak ada bulan kosong, dan gabungannya mencakup seluruh 365 hari. <strong>Latihan:</strong> Apakah pembagian buku perpustakaan menurut *warna sampul* dan menurut *kata kunci topik* membentuk partisi? Jelaskan masing-masing. <strong>Kunci:</strong> Berdasarkan satu warna sampul dominan yang ditetapkan tegas: partisi (asalkan tidak ada kategori kosong). Berdasarkan kata kunci topik: bukan partisi karena satu buku dapat memiliki beberapa kata kunci sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Pengolahan data siswa secara kuantitatif dibahas lebih lanjut pada Bab 9 dan Bab 18. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Hammack (2018), Book of Proof, ed. ke-3.2, Bab 1 (§1.1, §1.5–§1.8).</p>
  <h4>Keterkaitan</h4><p>Membangun intuisi praktis sebelum klasifikasi dua dan tiga bagian di Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap tabel pengelompokan di laporan sekolah otomatis merupakan partisi padahal ada baris yang dihitung ganda.</p>
  </details>
  <details>
  <summary><h3>D. Partisi paling kasar (trivial) dan paling halus (diskret)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua ekstrem batas pada setiap himpunan tak kosong $U$: satu blok raksasa vs blok-blok tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan partisi trivial dan partisi diskret dari sembarang himpunan berhingga tak kosong $U$.</p>
  <h4>Poin bahasan</h4><p>Partisi trivial/paling kasar $\mathbf{0} = \{U\}$ (1 blok); partisi diskret/paling halus $\mathbf{1} = \{\{x\} : x \in U\}$ ($|U|$ blok).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $U$ dengan $|U| = n \ge 1$, partisi trivial memiliki tepat $1$ blok berukuran $n$, sedangkan partisi diskret memiliki tepat $n$ blok yang masing-masing berukuran $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk partisi trivial, bungkus $U$ dalam satu kurung kurawal tambahan: $\{U\}$; (2) Untuk partisi diskret, bungkus setiap elemen $x \in U$ sebagai himpunan tunggal $\{x\}$, lalu himpun semuanya; (3) Cek kasus $n = 1$ di mana keduanya berimpit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $U = \{p, q, r\}$, partisi trivialnya adalah $\{\{p, q, r\}\}$ (1 blok) dan partisi diskretnya adalah $\{\{p\}, \{q\}, \{r\}\}$ (3 blok). <strong>Latihan:</strong> Tentukan partisi trivial dan partisi diskret untuk $U = \{7\}$, lalu jelaskan apa yang terjadi pada jumlah blok keduanya. <strong>Kunci:</strong> Keduanya identik: $\{\{7\}\}$, masing-masing memiliki tepat $1$ blok karena $|U| = 1$.</p>
  <h4>Batas Cakupan</h4><p>Struktur kisi (*lattice*) dan urutan penghalusan penuh dibahas pada Bab 10. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal dan akhir pada urutan penghalusan (*refinement*) Bab 10 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menulis partisi trivial sebagai $U$ tanpa kurung pembungkus koleksi blok $\{U\}$.</p>
  </details>
  <details>
  <summary><h3>E. Kasus khusus himpunan semesta kosong (U = ∅)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi standar bahwa himpunan kosong memiliki tepat satu partisi, yaitu koleksi kosong $\emptyset$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara logis mengapa $\mathcal{P} = \emptyset$ memenuhi ketiga aksioma partisi bagi $U = \emptyset$.</p>
  <h4>Poin bahasan</h4><p>Kebenaran hampa (*vacuous truth*): tidak ada $B \in \emptyset$ yang kosong, tidak ada pasangan berbeda yang beririsan, dan $\bigcup_{B \in \emptyset} B = \emptyset$; nilai bilangan Bell $B_0 = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu-satunya partisi bagi $U = \emptyset$ adalah keluarga kosong $\mathcal{P} = \emptyset$ (berukuran $0$ blok). Koleksi $\{\emptyset\}$ <em>bukan</em> partisi karena memuat blok kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah $U = \emptyset$; (2) Jika ya, jawab $\mathcal{P} = \emptyset$ (0 blok); (3) Tolak $\{\emptyset\}$ karena melanggar aksioma pertama ($\emptyset \notin \mathcal{P}$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk nilai awal bilangan Bell: $B_0 = 1$ karena hanya ada satu cara mempartisi himpunan 0 elemen, yaitu dengan 0 blok ($\mathcal{P} = \emptyset$). <strong>Latihan:</strong> Jelaskan mengapa $\{\emptyset\}$ bukan merupakan partisi dari $U = \emptyset$ meskipun gabungan isinya sama dengan $\emptyset$. <strong>Kunci:</strong> Karena setiap blok dalam partisi wajib tak kosong ($\emptyset \notin \mathcal{P}$), sedangkan $\{\emptyset\}$ memiliki satu anggota yang merupakan himpunan kosong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perdebatan aksioma pilihan atau semantik teori himpunan ZFC lanjutan. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi nilai awal $B_0 = 1$ dan $S(0,0) = 1$ pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan himpunan kosong $\emptyset$ dengan himpunan berisi himpunan kosong $\{\emptyset\}$.</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan partisi dengan himpunan bagian dan penutup (covering)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan garis pemisah antara tiga konsep keluarga himpunan yang sering dikacaukan pemula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan suatu keluarga himpunan sebagai partisi, sekadar penutup (*cover*), koleksi saling lepas, atau keluarga sembarang.</p>
  <h4>Poin bahasan</h4><p>Penutup (*covering*): $\bigcup B_i = U$ (boleh bertumpuk); koleksi saling lepas: $B_i \cap B_j = \emptyset$ (boleh belum menutup $U$); partisi: keduanya sekaligus plus tanpa $\emptyset$.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi adalah irisan dari tiga sifat sekaligus: (tak kosong) $\land$ (saling lepas berpasangan) $\land$ (menutup $U$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat tiga kolom uji centang: [Tak kosong], [Saling lepas], [Menutup $U$]; (2) Isi benar/salah untuk tiap kolom; (3) Hanya keluarga dengan tiga centang benar yang merupakan partisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1, 2, 3, 4\}$: $\{\{1,2\}, \{2,3,4\}\}$ adalah penutup tetapi bukan partisi (tumpang tindih di $2$). Sementara $\{\{1,2\}, \{3\}\}$ saling lepas tetapi bukan partisi (kurang $4$). <strong>Latihan:</strong> Klasifikasikan koleksi $\{\{1, 3\}, \{3, 4\}, \{2\}\}$ terhadap $U = \{1, 2, 3, 4\}$ menggunakan tiga uji centang. <strong>Kunci:</strong> Tak kosong: Ya. Saling lepas: Tidak ($3$ di dua blok). Menutup $U$: Ya. Maka koleksi tersebut adalah <em>penutup</em> (bukan partisi).</p>
  <h4>Batas Cakupan</h4><p>Penanganan rinci syarat saling lepas dan penutup dibahas khusus di Bab 4 dan Bab 5. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menghindari kerancuan dengan konsep himpunan bagian (Buku 20) dan diagram Venn umum (Buku 21).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap koleksi blok yang gabungannya sama dengan $U$ pasti sudah membentuk partisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Partisi Dua Bagian (Dikotomi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk partisi paling sederhana untuk $|U| \ge 2$, yaitu dikotomi $\{A, A^c\}$, lengkap dengan syarat tak kosong, hitungan jumlah dikotomi $2^{n-1}-1$, dan aplikasinya pada klasifikasi biner.</p>
  <details>
  <summary><h3>A. Bentuk umum dikotomi {A, Aᶜ} dan syarat tidak kosong</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap partisi dua bagian selalu ditentukan sepenuhnya oleh satu himpunan bagian sejati tak kosong $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk dikotomi valid dari $U$ dan memverifikasi syarat $\emptyset \ne A \subsetneq U$.</p>
  <h4>Poin bahasan</h4><p>Pasangan komplemen $\{A, U \setminus A\}$; syarat $\emptyset \subsetneq A \subsetneq U$; simetri $\{A, A^c\} = \{A^c, A\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga dua himpunan $\{A, B\}$ merupakan partisi dari $U$ jika dan hanya jika $B = A^c = U \setminus A$, $A \ne \emptyset$, dan $A \ne U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih satu himpunan bagian $A \subseteq U$ yang memiliki minimal 1 elemen dan tidak memuat seluruh $U$; (2) Hitung $B = U \setminus A$; (3) Tulis $\mathcal{P} = \{A, B\}$ tanpa memedulikan urutan penulisan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari $U = \{1, 2, 3, 4\}$, memilih $A = \{1, 4\}$ menghasilkan $A^c = \{2, 3\}$, sehingga terbentuk dikotomi $\{\{1, 4\}, \{2, 3\}\}$. <strong>Latihan:</strong> Mengapa memilih $A = U$ pada $U = \{1, 2, 3\}$ gagal menghasilkan partisi dua bagian? <strong>Kunci:</strong> Karena $A^c = U \setminus U = \emptyset$, sehingga $\{U, \emptyset\}$ melanggar aksioma tak kosong dan tidak dapat dihitung sebagai dikotomi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang probabilitas Bernoulli atau distribusi binomial. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus dasar ($k = 2$) sebelum memperluas ke trikotomi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\{A, A^c\}$ dan $\{A^c, A\}$ sebagai dua partisi berbeda padahal partisi tak berlabel tidak peka urutan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung banyaknya partisi dua bagian: 2ⁿ⁻¹ − 1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup banyaknya dikotomi tak berlabel dari sebuah himpunan beranggotakan $n$ elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menjelaskan asal pembagian $2$ serta pengurangan $1$ pada rumus $S(n,2) = 2^{n-1} - 1$.</p>
  <h4>Poin bahasan</h4><p>Jumlah himpunan bagian sejati tak kosong $= 2^n - 2$; pembagian $2$ karena pasangan $\{A, A^c\}$ identik; rumus $S(n,2) = 2^{n-1} - 1$ untuk $n \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 1$, banyaknya cara mempartisi himpunan $n$ elemen menjadi tepat $2$ blok tak kosong tak berlabel adalah $S(n, 2) = \frac{2^n - 2}{2} = 2^{n-1} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung semua pilihan $A \subseteq U$ ($2^n$); (2) Buang $A = \emptyset$ dan $A = U$ (tersisa $2^n - 2$); (3) Bagi 2 karena memilih $A$ dan memilih $A^c$ menghasilkan pasangan blok yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n = 3$ ($U = \{a,b,c\}$): $S(3,2) = 2^{3-1} - 1 = 3$ dikotomi, yaitu $\{\{a\},\{b,c\}\}$, $\{\{b\},\{a,c\}\}$, dan $\{\{c\},\{a,b\}\}$. <strong>Latihan:</strong> Hitung banyaknya partisi dua bagian tak berlabel dari himpunan beranggotakan $n = 5$ dan $n = 6$ elemen. <strong>Kunci:</strong> Untuk $n = 5$: $S(5,2) = 2^4 - 1 = 15$. Untuk $n = 6$: $S(6,2) = 2^5 - 1 = 31$.</p>
  <h4>Batas Cakupan</h4><p>Untuk tim berlabel (mis. Tim Merah vs Tim Biru), kalikan dengan $2!$ sehingga menjadi $2^n - 2$. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan rumus umum $S(n, k)$ pada Bab 6 subbab A–B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 2 sehingga menghitung $2^n - 2$ untuk partisi tak berlabel.</p>
  </details>
  <details>
  <summary><h3>C. Dikotomi berdasarkan sifat tunggal (kriteria ya/tidak)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan dikotomi pada pemisahan elemen menurut terpenuhi atau tidaknya satu predikat logis $P(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk dikotomi dari predikat tunggal sekaligus memeriksa apakah salah satu blok ternyata kosong.</p>
  <h4>Poin bahasan</h4><p>Blok positif $A = \{x \in U : P(x)\}$ dan blok negatif $A^c = \{x \in U : \neg P(x)\}$; kasus ketika semua elemen memenuhi $P(x)$ (menghasilkan partisi trivial, bukan dikotomi).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah kriteria biner $P(x)$ mempartisi $U$ menjadi dua blok sah hanya jika terdapat minimal satu elemen yang memenuhi $P$ dan minimal satu elemen yang tidak memenuhi $P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji sifat $P(x)$ untuk setiap elemen di $U$; (2) Kumpulkan yang bernilai benar ke blok $A$ dan yang salah ke blok $B$; (3) Pastikan keduanya tak kosong sebelum menyebutnya dikotomi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1, 2, 3, 4, 5, 6\}$, sifat \"$x$ genap\" menghasilkan dikotomi $\{\{2, 4, 6\}, \{1, 3, 5\}\}$. Namun sifat \"$x \lt 10$\" menghasilkan $A = U$ dan $B = \emptyset$ (gagal menjadi dikotomi). <strong>Latihan:</strong> Tentukan apakah sifat \"$x$ habis dibagi 5\" membentuk dikotomi sah pada $U = \{5, 10, 15, 20\}$. <strong>Kunci:</strong> Tidak, karena seluruh elemen habis dibagi 5 sehingga blok negatifnya kosong ($\emptyset$). Yang terbentuk adalah partisi trivial $\{U\}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan logika predikat berkuantor secara formal berada di Buku 8–11. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Hammack (2018), Book of Proof, ed. ke-3.2, Bab 1 (§1.1, §1.5–§1.8).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi pembentuk himpunan (Buku 20) dengan partisi bilangan (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap setiap pertanyaan ya/tidak selalu membagi populasi menjadi dua blok tak kosong tanpa mengecek datanya.</p>
  </details>
  <details>
  <summary><h3>D. Peran dikotomi dalam klasifikasi biner dan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kegunaan dikotomi pada penyaringan awal seperti lulus/belum lulus, valid/tidak valid, dan kontrol/perlakuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai batas ambang (*threshold*) suatu aturan keputusan biner agar tepat mempartisi data.</p>
  <h4>Poin bahasan</h4><p>Aturan batas tegas ($\ge c$ vs $\lt c$); penanganan nilai tepat di garis batas $x = c$; penghindaran celah dan tumpang tindih batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua interval keputusan berbasis ambang $c$ membentuk dikotomi valid pada data bilangan apabila satu memakai pertidaksamaan lemah ($\ge c$ atau $\le c$) dan pasangannya memakai pertidaksamaan ketat sebaliknya ($\lt c$ atau $\gt c$), dengan keduanya memuat anggota.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan nilai ambang keputusan $c$; (2) Pastikan nilai tepat sama dengan $c$ dimasukkan ke tepat satu sisi (mis. \"$\ge c$ lulus\", \"$\lt c$ mengulang\"); (3) Periksa ada data di kedua sisi ambang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada daftar nilai $\{55, 68, 70, 82, 90\}$ dengan ambang lulus $70$: aturan \"lulus jika $\ge 70$\" dan \"belum lulus jika $\lt 70$\" mempartisi menjadi $\{\{70, 82, 90\}, \{55, 68\}\}$. Nilai $70$ masuk tepat satu blok. <strong>Latihan:</strong> Mengapa aturan \"nilai $\gt 70$ lulus\" dan \"nilai $\lt 70$ tidak lulus\" gagal mempartisi data nilai $\{60, 70, 80\}$? <strong>Kunci:</strong> Karena nilai $70$ tidak masuk kedua kelompok sehingga gabungannya hanya $\{60, 80\} \ne \{60, 70, 80\}$ (gagal syarat menutup semesta).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi ambang klasifikasi ROC/AUC dalam pembelajaran mesin. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan batas interval pada Bab 8 subbab E dan Bab 9 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan \"$\ge 70$\" sekaligus \"$\le 70$\" sehingga nilai batas $70$ terhitung ganda.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validitas partisi dua bagian</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemeriksaan cepat empat langkah untuk memastikan sebuah dikotomi bebas cacat sebelum dipakai dalam analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit suatu klaim pembagian dua kelompok secara menyeluruh.</p>
  <h4>Poin bahasan</h4><p>Uji $|A| \ge 1$ dan $|B| \ge 1$; uji $|A| + |B| = |U|$; uji $A \cap B = \emptyset$; uji $A \cup B = U$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua himpunan berhingga $A, B \subseteq U$, keduanya membentuk dikotomi jika dan hanya jika $|A| \ge 1$, $|B| \ge 1$, $A \cap B = \emptyset$, dan $|A| + |B| = |U|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek ukuran kedua blok tidak ada yang nol; (2) Cek tidak ada elemen bersama; (3) Jumlahkan $|A| + |B|$ lalu bandingkan dengan $|U|$; (4) Pastikan tak ada elemen asing di luar $U$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1, 2, 3, 4, 5, 6\}$, klaim $A = \{1, 2, 3\}$ dan $B = \{4, 5, 6\}$: $|A|=3 \ge 1, |B|=3 \ge 1$, irisan kosong, dan $3+3=6=|U|$. Valid. <strong>Latihan:</strong> Pada $U$ berisi 10 elemen, diketahui $|A| = 6$, $|B| = 4$, dan terdapat 1 elemen di $A \cap B$. Hitung berapa elemen $U$ yang belum tercakup di $A \cup B$. <strong>Kunci:</strong> $|A \cup B| = 6 + 4 - 1 = 9$, sehingga ada $10 - 9 = 1$ elemen $U$ yang belum tercakup.</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan dua bagian sebelum memperluas ke tiga bagian pada Bab 3. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan aturan inklusi–eksklusi dua himpunan (Buku 21 Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek $|A| + |B| = |U|$ tanpa mengecek $A \cap B = \emptyset$; satu elemen ganda dapat menutupi satu elemen yang hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Partisi Tiga Bagian (Trikotomi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas partisi ke tepat tiga blok tak kosong $\{A, B, C\}$, menguraikan hitungan $S(n,3)$, serta menunjukkan bagaimana trikotomi dapat disederhanakan menjadi dikotomi lewat penggabungan dua blok.</p>
  <details>
  <summary><h3>A. Bentuk umum trikotomi {A, B, C} dan syarat lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan jumlah uji pasangan dari 1 pasangan (pada dikotomi) menjadi 3 pasangan (pada trikotomi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelayakan sebuah partisi tiga bagian dengan memeriksa seluruh tiga pasangan blok.</p>
  <h4>Poin bahasan</h4><p>Tiga blok tak kosong $A, B, C$; tiga uji saling lepas: $A \cap B = \emptyset$, $A \cap C = \emptyset$, $B \cap C = \emptyset$; uji gabung $A \cup B \cup C = U$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi $\{A, B, C\}$ dari himpunan bagian $U$ ($|U| \ge 3$) merupakan trikotomi jika dan hanya jika ketiga blok tak kosong, ketiga irisan pasangan kosong, dan $A \cup B \cup C = U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek $|A|, |B|, |C| \ge 1$; (2) Cek tiga pasangan: $(A,B), (A,C), (B,C)$ semuanya saling lepas; (3) Cek $A \cup B \cup C = U$; (4) Untuk himpunan berhingga, verifikasi $|A| + |B| + |C| = |U|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1,2,3,4,5,6\}$, $\mathcal{P} = \{\{1,4\}, \{2,5\}, \{3,6\}\}$ lolos ketiga uji irisan pasangan dan jumlahnya $2+2+2=6=|U|$. <strong>Latihan:</strong> Periksa apakah $\{\{1,2\}, \{3,4\}, \{2,5,6\}\}$ merupakan trikotomi dari $U = \{1,2,3,4,5,6\}$. <strong>Kunci:</strong> Bukan trikotomi karena pasangan pertama dan ketiga berbagi elemen $2$ ($\{1,2\} \cap \{2,5,6\} = \{2\} \ne \emptyset$).</p>
  <h4>Batas Cakupan</h4><p>Bahasan khusus tentang syarat saling lepas berpasangan untuk $k$ blok umum berada di Bab 4. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Memperluas struktur Bab 2 dan menyiapkan contoh bagi hitungan $S(n,3)$ di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji $A \cap B \cap C = \emptyset$ tanpa memeriksa tiap pasangan irisan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung banyaknya partisi tiga bagian: S(n, 3)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus tertutup bilangan Stirling $S(n, 3)$ untuk $n \ge 3$ sebagai langkah transisi menuju rumus umum Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $S(n, 3)$ menggunakan rumus tertutup maupun enumerasi langsung untuk $n$ kecil.</p>
  <h4>Poin bahasan</h4><p>Rumus tertutup $S(n, 3) = \frac{1}{6}(3^n - 3 \cdot 2^n + 3)$; kaitan dengan penempatan $n$ elemen berbeda ke 3 kotak tak berlabel tanpa kotak kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 3$, banyaknya partisi himpunan $n$ elemen menjadi tepat $3$ blok tak kosong tak berlabel adalah $S(n, 3) = \frac{3^n - 3 \cdot 2^n + 3}{6}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung fungsi menuju 3 kotak berlabel ($3^n$); (2) Kurangi penempatan yang menyisakan minimal 1 kotak kosong lewat inklusi–eksklusi ($3 \cdot 2^n - 3$); (3) Bagi $3! = 6$ untuk menghapus label kotak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n = 4$: $S(4, 3) = \frac{81 - 48 + 3}{6} = \frac{36}{6} = 6$. Ke-6 partisi dari $\{1,2,3,4\}$ masing-masing memiliki pola ukuran $(2,1,1)$ sebanyak $\binom{4}{2} = 6$ cara. <strong>Latihan:</strong> Hitung nilai $S(3, 3)$ dan $S(5, 3)$ menggunakan rumus tertutup tersebut. <strong>Kunci:</strong> $S(3,3) = \frac{27 - 24 + 3}{6} = 1$. $S(5,3) = \frac{243 - 96 + 3}{6} = \frac{150}{6} = 25$.</p>
  <h4>Batas Cakupan</h4><p>Bukti umum $S(n,k)$ dengan inklusi–eksklusi dan rekurensi dibahas di Bab 6. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan hitungan $S(n,2)$ dari Bab 2 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $3! = 6$ sehingga memperoleh jumlah pembagian ke 3 kotak berlabel ($36$ atau $150$), bukan tak berlabel.</p>
  </details>
  <details>
  <summary><h3>C. Contoh trikotomi kategori: tinggi, sedang, rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembuatan tiga kategori berurutan dari data numerik menggunakan dua nilai ambang batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang dua batas pemotong ($t_1 \lt t_2$) agar menghasilkan tepat tiga blok interval yang bebas tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Tiga interval berurutan: rendah ($x \lt t_1$), sedang ($t_1 \le x \lt t_2$), tinggi ($x \ge t_2$); pemeriksaan tiap blok berisi minimal satu data.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua ambang batas $t_1 \lt t_2$ mempartisi data menjadi trikotomi sah apabila ketiga interval yang terbentuk saling lepas, mencakup $\min(x)$ hingga $\max(x)$, dan tidak ada blok kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urutkan data dari terkecil ke terbesar; (2) Pilih $t_1$ dan $t_2$ di antara rentang data dengan aturan batas setengah terbuka yang konsisten; (3) Pastikan ada data di bawah $t_1$, di antara $[t_1, t_2)$, dan $\ge t_2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk skor $\{42, 58, 65, 74, 83, 91\}$ dengan $t_1 = 60, t_2 = 80$: Rendah ($\lt 60$) $= \{42, 58\}$, Sedang ($60 \le x \lt 80$) $= \{65, 74\}$, Tinggi ($\ge 80$) $= \{83, 91\}$. <strong>Latihan:</strong> Jika skor berubah menjadi $\{62, 68, 75, 84, 90\}$ dengan batas tetap $t_1 = 60, t_2 = 80$, apakah masih terbentuk trikotomi? Jelaskan. <strong>Kunci:</strong> Tidak, karena blok Rendah ($\lt 60$) menjadi kosong ($\emptyset$). Yang terbentuk adalah dikotomi (2 blok).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode kuantil/kuartil statistik lanjutan untuk memilih ambang optimal. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung ke pengelompokan nilai siswa di Bab 9 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis kategori \"Sedang: 60–80\" dan \"Tinggi: 80–100\" sehingga nilai $80$ tidak jelas masuk mana.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan dua blok trikotomi menjadi dikotomi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan hubungan pengasaran (*coarsening*): setiap trikotomi $\{A, B, C\}$ dapat diubah menjadi tepat tiga dikotomi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan seluruh dikotomi hasil penggabungan dua blok dari sebuah trikotomi.</p>
  <h4>Poin bahasan</h4><p>Tiga penggabungan yang mungkin: $\{A \cup B, C\}$, $\{A \cup C, B\}$, dan $\{B \cup C, A\}$; sifat ukuran blok baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\{A, B, C\}$ adalah partisi 3 bagian dari $U$, maka menggabungkan dua blok sembarang selalu mempertahankan ketiga aksioma partisi dan menghasilkan partisi 2 bagian.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih satu blok untuk dibiarkan utuh (mis. $C$); (2) Gabungkan dua blok sisanya menjadi satu blok baru ($A \cup B$); (3) Ulangi untuk dua pilihan blok tunggal lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari trikotomi $\{\text{Rendah}, \text{Sedang}, \text{Tinggi}\}$: penggabungan $\{\text{Rendah} \cup \text{Sedang}, \text{Tinggi}\}$ menghasilkan dikotomi \"Belum Tinggi vs Tinggi\". <strong>Latihan:</strong> Dari trikotomi $\{\{1, 2\}, \{3\}, \{4, 5\}\}$, tuliskan seluruh tiga dikotomi yang dapat dibentuk dengan menggabungkan dua blok. <strong>Kunci:</strong> (1) $\{\{1,2,3\}, \{4,5\}\}$; (2) $\{\{1,2,4,5\}, \{3\}\}$; (3) $\{\{1,2\}, \{3,4,5\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Teori umum penghalusan dan pengasaran partisi dibahas penuh pada Bab 10. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi awal untuk relasi $\sigma \succeq \pi$ pada Bab 10 subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan sebagian elemen dari blok $B$ ke $A$ dan sebagian lain ke $C$ — itu bukan pengasaran murni karena membelah blok lama.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan trikotomi dengan tabel frekuensi tiga kelas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep aljabar partisi tiga bagian dengan ringkasan data tabel frekuensi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keabsahan suatu tabel frekuensi tiga kategori memakai syarat jumlah total dan persen $100\%$.</p>
  <h4>Poin bahasan</h4><p>Kolom frekuensi $f_i = |B_i| \ge 1$; frekuensi relatif $f_i / |U|$; syarat $\sum_{i=1}^3 f_i = |U|$ dan $\sum p_i = 100\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel distribusi frekuensi dengan tiga baris mewakili trikotomi valid hanya bila setiap baris memiliki $f_i \ge 1$, kategori saling lepas secara definisi, dan total frekuensi sama dengan $N = |U|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan definisi ketiga kategori tidak tumpang tindih; (2) Periksa tidak ada baris bernilai $0$; (3) Jumlahkan frekuensi seluruh baris dan bandingkan dengan $N$; (4) Hitung persen tiap baris terhadap $N$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tabel status paket: Diproses $18$, Dikirim $22$, Selesai $10$ (Total $50$ paket). Karena setiap paket punya tepat satu status aktif dan $18+22+10=50$, tabel tersebut adalah trikotomi valid ($36\%, 44\%, 20\%$). <strong>Latihan:</strong> Sebuah laporan mencatat $N = 40$ responden dengan distribusi: Setuju $19$, Netral $12$, Tidak Setuju $11$. Apakah tabel ini valid sebagai trikotomi? <strong>Kunci:</strong> Tidak valid karena $19 + 12 + 11 = 42 \ne 40$ (terjadi kelebihan hitung $2$ responden).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji goodness-of-fit chi-kuadrat; fokus pada konsistensi partisi diskrit. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju analisis data siswa pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menerima tabel yang total persentasenya $105\%$ tanpa menyadari ada responden yang dihitung di dua kategori.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Syarat Bagian Saling Lepas Berpasangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara tegas makna 'saling lepas berpasangan' (pairwise disjoint) pada koleksi $k$ himpunan, membedakannya dari syarat lemah irisan serentak kosong, dan memperlihatkan prinsip penjumlahan kardinalitas yang dihasilkannya.</p>
  <details>
  <summary><h3>A. Definisi saling lepas berpasangan vs saling lepas serentak</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan umum menyamakan $\bigcap_{i=1}^k B_i = \emptyset$ dengan $B_i \cap B_j = \emptyset$ untuk setiap pasangan $i \ne j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kedua definisi tersebut menggunakan notasi kuantor formal dan contoh himpunan kecil.</p>
  <h4>Poin bahasan</h4><p>Saling lepas berpasangan: $\forall i \ne j,\, B_i \cap B_j = \emptyset$; saling lepas serentak: $\bigcap_{i=1}^k B_i = \emptyset$; hubungan implikasi satu arah (berpasangan $\implies$ serentak, tetapi tidak sebaliknya).</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\{B_1, \dots, B_k\}$ disebut <em>saling lepas berpasangan</em> (<em>pairwise disjoint</em>) jika setiap dua blok berbeda tidak memiliki elemen bersama ($B_i \cap B_j = \emptyset$ untuk semua $i \ne j$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan semua pasangan indeks $(i, j)$ dengan $i \lt j$; (2) Hitung irisan setiap pasangan satu per satu; (3) Pastikan seluruh hasilnya tepat $\emptyset$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A = \{1, 2\}, B = \{2, 3\}, C = \{1, 3\}$: irisan serentaknya $A \cap B \cap C = \emptyset$, tetapi $A \cap B = \{2\} \ne \emptyset$, jadi koleksi ini <em>tidak</em> saling lepas berpasangan. <strong>Latihan:</strong> Berikan satu contoh tiga himpunan $X, Y, Z$ yang memenuhi $X \cap Y \cap Z = \emptyset$ tetapi memiliki tepat dua pasangan yang beririsan tak kosong. <strong>Kunci:</strong> Ambil $X = \{1\}, Y = \{1, 2\}, Z = \{2\}$. Maka $X \cap Y \cap Z = \emptyset$ dan $X \cap Z = \emptyset$, tetapi $X \cap Y = \{1\}$ dan $Y \cap Z = \{2\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang probabilitas dan perbedaan kejadian saling bebas vs saling lepas. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengaman utama sebelum menguji partisi multi-blok di Bab 14 dan kesalahan umum Bab 12 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Berhenti mengecek begitu melihat tidak ada elemen yang muncul di ketiga himpunan sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung banyaknya uji pasangan: C(k, 2)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan laju pertumbuhan banyaknya pemeriksaan pasangan blok saat jumlah blok $k$ bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah pasangan blok yang wajib diuji untuk $k$ blok menggunakan rumus $\binom{k}{2} = \frac{k(k-1)}{2}$.</p>
  <h4>Poin bahasan</h4><p>Uji pasangan untuk $k=2$ (1 pasang), $k=3$ (3 pasang), $k=4$ (6 pasang), $k=5$ (10 pasang), $k=6$ (15 pasang).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memeriksa saling lepas berpasangan secara langsung pada $k$ blok berbeda, terdapat tepat $\binom{k}{2} = \frac{k(k-1)}{2}$ pasangan irisan yang harus bernilai $\emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah blok $k$; (2) Gunakan rumus $\frac{k(k-1)}{2}$ untuk mengetahui banyak pasangan; (3) Susun daftar pasangan secara leksikografis agar tak ada pasangan terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $k = 5$ divisi kepanitiaan, ada $\frac{5 \times 4}{2} = 10$ pasangan divisi yang harus dipastikan tidak berbagi satu pun anggota agar menjadi partisi. <strong>Latihan:</strong> Berapa banyak pasangan blok yang harus diperiksa pada sebuah usulan partisi dengan $k = 7$ blok? <strong>Kunci:</strong> Sebanyak $\binom{7}{2} = \frac{7 \times 6}{2} = 21$ pasangan.</p>
  <h4>Batas Cakupan</h4><p>Untuk $n$ elemen kecil, metode penandaan tabel frekuensi kemunculan tiap elemen (subbab F) jauh lebih cepat daripada uji pasangan. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan lonjakan dari 1 pasangan (Bab 2) dan 3 pasangan (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek pasangan berurutan $(B_1, B_2), (B_2, B_3), (B_3, B_4)$ dan melupakan pasangan non-tetangga seperti $(B_1, B_4)$.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip penjumlahan kardinalitas blok saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa syarat saling lepas berpasangan memungkinkan kita menjumlahkan ukuran tiap blok secara langsung tanpa inklusi–eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus $|U| = \sum_{i=1}^k |B_i|$ untuk menghitung total populasi maupun ukuran satu blok yang hilang.</p>
  <h4>Poin bahasan</h4><p>Aturan penjumlahan (*sum rule*): jika $\{B_1, \dots, B_k\}$ partisi dari $U$ berhingga, maka $|U| = |B_1| + |B_2| + \dots + |B_k|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang partisi berhingga $\mathcal{P} = \{B_1, \dots, B_k\}$ dari $U$, berlaku $|U| = \sum_{i=1}^k |B_i|$, dan karena setiap blok tak kosong, $|B_i| \ge 1$ sehingga $k \le |U|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan koleksi sudah diketahui saling lepas berpasangan dan menutup $U$; (2) Jumlahkan seluruh $|B_i|$ yang diketahui; (3) Bila satu blok tidak diketahui ukurannya, hitung sebagai $|U| - \sum_{j \ne m} |B_j|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah universitas mempartisi 1.200 mahasiswa baru ke 4 fakultas: 380, 290, 310, dan sisanya. Maka ukuran blok keempat adalah $1.200 - (380+290+310) = 220$ mahasiswa. <strong>Latihan:</strong> Jika 500 berkas dipartisi ke 5 rak dengan isi 95, 112, 88, 105, dan $r_5$, tentukan $r_5$ dan periksa apakah syarat $k \le |U|$ terpenuhi. <strong>Kunci:</strong> $r_5 = 500 - (95+112+88+105) = 500 - 400 = 100 \ge 1$. Karena $k = 5 \le 500$, partisi sah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus himpunan tak berhingga (*cardinal arithmetic*). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip hitung utama pada seluruh soal data (Bab 9), tim (Bab 13), dan kajian kasus (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan penjumlahan pada koleksi yang ternyata bertumpuk sehingga menghasilkan $|U|$ terlalu besar.</p>
  </details>
  <details>
  <summary><h3>D. Contoh tandingan: tiga himpunan yang gagal saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan mengonstruksi bukti penolakan cepat dengan menunjuk satu elemen bersama pada satu pasangan blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak klaim saling lepas berpasangan dengan menyebut pasangan indeks dan satu elemen saksi (*witness*).</p>
  <h4>Poin bahasan</h4><p>Konsep elemen saksi $x \in B_i \cap B_j$ ($i \ne j$); contoh bilangan (kelipatan 2, 3, 5) dan contoh bangun/data.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan bahwa $\mathcal{P}$ tidak saling lepas berpasangan, cukup menemukan satu elemen $x$ dan dua blok berbeda $B_i, B_j \in \mathcal{P}$ sehingga $x \in B_i$ sekaligus $x \in B_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih satu pasangan blok yang mencurigakan; (2) Cari satu elemen yang memenuhi syarat keduanya (mis. KPK dua bilangan untuk kelipatan); (3) Tulis pernyataan bantahan tegas: \"$x \in B_i \cap B_j \ne \emptyset$\".</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Keluarga himpunan kelipatan 2, kelipatan 3, dan kelipatan 5 di dalam $\{1, \dots, 20\}$ bukan saling lepas berpasangan. Saksi: $6 \in K_2 \cap K_3$, $10 \in K_2 \cap K_5$, dan $15 \in K_3 \cap K_5$ meskipun $K_2 \cap K_3 \cap K_5 = \emptyset$ di bawah 20. <strong>Latihan:</strong> Tolak klaim bahwa $A = \{x \in \mathbb{N} : x \le 10\}$, $B = \{\text{bilangan genap}\}$, dan $C = \{\text{bilangan ganjil}\}$ saling lepas berpasangan dengan menyebutkan satu saksi. <strong>Kunci:</strong> Saksi: $2 \in A \cap B$ (atau $1 \in A \cap C$). Karena $A \cap B \ne \emptyset$, keluarga tersebut tidak saling lepas berpasangan.</p>
  <h4>Batas Cakupan</h4><p>Teknik contoh tandingan umum pada pembuktian logika dipelajari di Buku 17. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada latihan pemeriksaan partisi Bab 14 subbab E.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis \"tidak saling lepas\" tanpa menyebut pasangan blok dan elemen saksinya.</p>
  </details>
  <details>
  <summary><h3>E. Dampak tumpang tindih satu elemen pada penghitungan total</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana kebocoran satu elemen tunggal antar-dua blok langsung merusak kesamaan $\sum |B_i| = |U|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur selisih $\sum |B_i| - |U|$ sebagai detektor awal adanya elemen ganda pada pengelompokan.</p>
  <h4>Poin bahasan</h4><p>Selisih positif $\sum |B_i| - |U| \gt 0$ (bukti pasti ada elemen ganda jika seluruh blok $\subseteq U$); kasus berbahaya ketika 1 elemen ganda tertutupi 1 elemen hilang sehingga $\sum |B_i| = |U|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\bigcup B_i \subseteq U$ dan $\sum |B_i| \gt |U|$, maka berdasarkan prinsip sarang merpati (*pigeonhole principle*), sedikitnya terdapat satu elemen $x \in U$ yang muncul pada minimal dua blok berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $T = \sum |B_i|$; (2) Bandingkan $T$ dengan $|U|$; (3) Jika $T \gt |U|$, simpulkan pasti gagal saling lepas; (4) Jika $T = |U|$, tetap lakukan uji keunikan elemen agar tak tertipu pembatalan ganda–hilang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3,4,5\}$, usulan $\{\{1,2\}, \{2,3\}, \{4\}\}$ memiliki jumlah ukuran $2+2+1 = 5 = |U|$, padahal gagal menjadi partisi karena $2$ muncul dua kali sementara $5$ hilang! <strong>Latihan:</strong> Sebanyak 30 siswa dikelompokkan ke 3 tim berukuran 12, 11, dan 9 orang. Tanpa melihat nama siswa, apa yang pasti terjadi menurut prinsip sarang merpati? <strong>Kunci:</strong> Total $= 12+11+9 = 32 \gt 30$, sehingga minimal ada $2$ entri tumpang tindih (setidaknya 1 siswa terdaftar di lebih dari satu tim).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prinsip sarang merpati bentuk umum; pembahasan penuh terdapat pada Matematika Diskrit. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kewaspadaan audit pada Bab 12 subbab B dan Bab 14 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah total ukuran blok yang sama dengan $|U|$ sudah membuktikan tidak ada tumpang tindih.</p>
  </details>
  <details>
  <summary><h3>F. Protokol audit keunikan elemen dengan tabel frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode efisien berkecepatan $O(|U| + \sum |B_i|)$ untuk memeriksa saling lepas sekaligus kelengkapan dalam satu kali pindai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat tabel cacah kemunculan untuk setiap elemen $x \in U$ guna membuktikan apakah suatu keluarga adalah partisi.</p>
  <h4>Poin bahasan</h4><p>Kolom elemen $x \in U$; kolom daftar blok pemuat $x$; kolom frekuensi kemunculan $f(x)$; kriteria partisi: $f(x) = 1$ untuk setiap $x \in U$ dan tiap blok dikunjungi minimal sekali.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\mathcal{P}$ adalah partisi dari $U$ jika dan hanya jika untuk setiap $x \in U$, frekuensi kemunculannya $f(x) = |\{B \in \mathcal{P} : x \in B\}|$ tepat sama dengan $1$, tidak ada elemen di luar $U$, dan tidak ada blok kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis baris untuk tiap elemen $x \in U$; (2) Pindai setiap blok $B_i$ dan tambahkan hitungan $+1$ pada tiap elemen yang ada di dalamnya; (3) Periksa tiga hasil: semua $f(x) = 1$? (jika $0$: kurang menutup; jika $\ge 2$: gagal saling lepas); semua blok tak kosong?</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{a,b,c,d\}$ dan $\{\{a,c\}, \{b\}, \{d\}\}$: $f(a)=1, f(b)=1, f(c)=1, f(d)=1$, ketiga blok berukuran $2,1,1 \ge 1$. Lulus sempurna dalam satu kali pindai! <strong>Latihan:</strong> Jalankan tabel frekuensi pada $U = \{1,2,3,4,5\}$ untuk $\{\{1,3\}, \{2,4\}, \{3,5\}\}$ dan simpulkan pelanggarannya. <strong>Kunci:</strong> $f(1)=1, f(2)=1, f(3)=2, f(4)=1, f(5)=1$. Gagal pada elemen $3$ ($f(3)=2$, muncul di blok 1 dan 3).</p>
  <h4>Batas Cakupan</h4><p>Diterapkan pada himpunan berhingga berukuran kecil–menengah; untuk himpunan tak berhingga gunakan pembuktian aljabar. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai alat uji cepat di Bab 5, Bab 14, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencatat elemen asing (mis. $x = 6 \notin U$) yang menyelip masuk ke salah satu blok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gabungan Bagian Menutup Semesta (Exhaustive)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aksioma ketiga partisi—$\bigcup_{B \in \mathcal{P}} B = U$—serta cara membedakan penutup (*cover*) dari partisi, mengelola elemen tersisa, dan memvalidasi kelengkapan via selisih $U \setminus \bigcup B_i$.</p>
  <details>
  <summary><h3>A. Arti matematis syarat ⋃Bᵢ = U</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa setiap elemen semesta wajib memiliki tepat satu lokasi dan tidak ada elemen asing di luar semesta yang ikut masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dua inklusi $\bigcup B_i \subseteq U$ dan $U \subseteq \bigcup B_i$ sebagai syarat kesamaan gabungan dengan semesta.</p>
  <h4>Poin bahasan</h4><p>Notasi gabungan berindeks $\bigcup_{i=1}^k B_i = U$; syarat \"setiap $x \in U$ berada di minimal satu $B_i$\" dan \"tidak ada $y \notin U$ di dalam blok mana pun\".</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\mathcal{P}$ dikatakan <em>menutup semesta</em> (<em>exhaustive</em> / <em>jointly exhaustive</em>) pada $U$ apabila $\bigcup_{B \in \mathcal{P}} B = U$, artinya $\forall x \in U, \exists B \in \mathcal{P}$ sehingga $x \in B$, dan $\forall B \in \mathcal{P}, B \subseteq U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek semua elemen pada seluruh blok memang berasal dari $U$ (inklusif ke dalam); (2) Cek setiap elemen $x \in U$ muncul setidaknya pada satu blok (inklusif ke luar); (3) Nyatakan hasilnya secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1,2,3,4\}$, koleksi $\{\{1,2\}, \{3,5\}\}$ gagal memenuhi $\bigcup B_i = U$ meskipun memiliki 4 elemen berbeda, karena $4$ hilang dan $5 \notin U$ menyelip masuk. <strong>Latihan:</strong> Diberikan $U = \{p, q, r, s\}$ dan blok $B_1 = \{p, q\}$, $B_2 = \{r\}$. Apakah $\{B_1, B_2\}$ menutup $U$? <strong>Kunci:</strong> Tidak, karena $s \in U$ tetapi $s \notin B_1 \cup B_2$.</p>
  <h4>Batas Cakupan</h4><p>Konsep gabungan umum dua atau tiga himpunan sudah dipelajari pada Buku 21 dan Buku 22. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pelengkap aksioma saling lepas Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek apakah setiap elemen $U$ muncul tanpa memeriksa adanya elemen asing di luar $U$.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan penutup (covering) dari partisi sejati</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat praktis *covering* pada situasi yang mengizinkan tumpang tindih (seperti jangkauan sinyal atau tugas ganda) sekaligus mengapa ia bukan partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kasus nyata yang membutuhkan *covering* dari kasus yang mewajibkan partisi.</p>
  <h4>Poin bahasan</h4><p>Definisi *set cover*; contoh menara BTS yang sinyalnya tumpang tindih (*covering* baik) vs nomor kamar hotel (*partisi* wajib).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap partisi dari $U$ selalu merupakan penutup dari $U$, tetapi sebuah penutup dari $U$ menjadi partisi hanya bila seluruh bloknya tak kosong dan saling lepas berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah konteks membolehkan satu elemen berada di dua blok (tumpang tindih); (2) Jika ya, cukup rancang *covering* ($\bigcup B_i = U$); (3) Jika tidak, wajib penuhi *partisi* (tambahkan syarat saling lepas berpasangan dan tanpa blok kosong).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Daftar buku wajib per semester di 3 mata kuliah menutup seluruh bacaan ($U$), tetapi merupakan *covering* bila satu buku dipakai oleh dua mata kuliah sekaligus. <strong>Latihan:</strong> Dari tiga blok $A = \{1,2,3\}, B = \{3,4\}, C = \{4,5\}$ pada $U = \{1,2,3,4,5\}$, sebutkan sifat apa yang terpenuhi dan bagaimana memperbaikinya agar menjadi partisi. <strong>Kunci:</strong> Koleksi ini tak kosong dan menutup $U$ (merupakan penutup), tetapi gagal saling lepas di $3$ dan $4$. Salah satu perbaikan: $A'=\{1,2\}, B'=\{3,4\}, C'=\{5\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah optimasi *NP-hard set cover* dalam ilmu komputer. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Memperjelas klasifikasi yang diperkenalkan di Bab 1 subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengubah definisi \"penutup\" menjadi \"partisi\" tanpa menghilangkan elemen tumpang tindih.</p>
  </details>
  <details>
  <summary><h3>C. Menangani elemen tersisa melalui kategori 'Lainnya'</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan solusi operasional ketika kategori utama belum mencakup seluruh populasi semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk blok sisa $R = U \setminus \bigcup_{i=1}^{k} B_i$ sehingga koleksi menjadi partisi utuh apabila $R \ne \emptyset$.</p>
  <h4>Poin bahasan</h4><p>Blok sisa/residu $R = U \setminus (B_1 \cup \dots \cup B_k)$; syarat penting: hanya tambahkan blok \"Lainnya\" ke partisi jika $|R| \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\{B_1, \dots, B_k\}$ adalah blok-blok tak kosong saling lepas di dalam $U$ namun $\bigcup_{i=1}^k B_i \subsetneq U$, maka menambahkan $R = U \setminus \bigcup_{i=1}^k B_i$ mengubahnya menjadi partisi $k+1$ blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gabungan seluruh kategori utama; (2) Hitung residu $R = U \setminus \bigcup B_i$; (3) Jika $R \ne \emptyset$, tambahkan $R$ sebagai blok \"Lainnya\"; (4) Jika $R = \emptyset$, jangan tambahkan blok kosong tersebut ke partisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pendataan kendaraan di parkiran ($U = 50$): motor $30$, mobil $17$. Residu $R = 50 - 47 = 3$ (mis. sepeda). Menambah blok \"Lainnya: 3\" melengkapi partisi 3 bagian ($30+17+3=50$). <strong>Latihan:</strong> Dari 40 siswa, 22 memakai Android dan 18 memakai iOS (masing-masing hanya satu ponsel). Bolehkah menambahkan blok \"Lainnya\" ke dalam partisi? <strong>Kunci:</strong> Tidak boleh, karena residunya $R = 40 - (22+18) = 0$ ($\emptyset$). Menambahkan blok kosong akan melanggar aksioma pertama partisi.</p>
  <h4>Batas Cakupan</h4><p>Pada laporan survei umum, baris \"Lainnya: 0\" boleh ditampilkan untuk informasi pembaca, tetapi secara formal tidak dihitung sebagai blok partisi. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan pengelolaan wilayah luar $R_{000}$ pada diagram Venn (Buku 21 Bab 11 subbab C).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan blok \"Lainnya\" secara membabi buta padahal tidak ada satu pun elemen yang tersisa di dalamnya.</p>
  </details>
  <details>
  <summary><h3>D. Dampak perubahan ukuran semesta U pada status penutup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa koleksi yang sudah menjadi partisi pada $U_1$ belum tentu menutup $U_2$ jika ada anggota baru masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi ulang status partisi ketika semesta diperluas ($U_1 \subset U_2$) atau dipersempit ($U_2 \subset U_1$).</p>
  <h4>Poin bahasan</h4><p>Stabilitas syarat saling lepas saat $U$ diperluas vs kegagalan syarat menutup; kebutuhan memperbarui salah satu blok atau menambah blok baru untuk anggota baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{P}$ adalah partisi dari $U_1$ dan $U_1 \subset U_2$, maka $\mathcal{P}$ masih saling lepas dan tak kosong pada $U_2$, tetapi <em>selalu</em> gagal menutup $U_2$ karena elemen di $U_2 \setminus U_1$ belum tertampung.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi elemen baru $D = U_2 \setminus U_1$; (2) Putuskan apakah $D$ dimasukkan ke blok yang ada atau menjadi blok baru; (3) Jika semesta menyusut ($U_2 \subset U_1$), potong tiap blok dengan $U_2$ lalu hapus blok yang menjadi kosong.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Partisi $\{\{1,2\}, \{3,4\}\}$ sah atas $U_1 = \{1,2,3,4\}$. Saat elemen $5$ masuk ($U_2 = \{1,2,3,4,5\}$), ia gagal menutup $U_2$ sampai $5$ ditambahkan ke blok lama atau dibuat blok $\{5\}$. <strong>Latihan:</strong> Jika partisi $\{\{1,2\}, \{3\}, \{4,5\}\}$ pada $U_1=\{1,\dots,5\}$ dipersempit menjadi $U_2=\{1,2,4,5\}$, apa partisi baru yang terbentuk? <strong>Kunci:</strong> Potong tiap blok dengan $U_2$: $\{1,2\}, \emptyset, \{4,5\}$. Buang blok kosong $\emptyset$, sehingga terbentuk partisi 2 blok $\{\{1,2\}, \{4,5\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur data dinamis *disjoint-set union* (*Union-Find*) secara algoritmik. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2. Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4).</p>
  <h4>Keterkaitan</h4><p>Mengingatkan sensitivitas perubahan semesta yang juga muncul pada komplemen (Buku 21 Bab 7 subbab F).</p>
  <h4>Kesalahan umum</h4><p>Lupa membuang blok lama yang seluruh anggotanya keluar saat semesta dipersempit.</p>
  </details>
  <details>
  <summary><h3>E. Uji kelengkapan menggunakan selisih U \ ⋃Bᵢ = ∅</h3></summary>
  <p><strong>Catatan:</strong> Memberikan satu persamaan uji langsung untuk memverifikasi kelengkapan tanpa harus menebak-nebak elemen yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai operasi selisih himpunan guna mengaudit kelengkapan penutup dan mendaftar elemen yang terlewat.</p>
  <h4>Poin bahasan</h4><p>Rumus uji $U \setminus \bigcup B_i = \emptyset$; identifikasi elemen terlewat $x \in U \setminus \bigcup B_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan asumsi seluruh $B_i \subseteq U$, keluarga $\{B_i\}$ menutup $U$ jika dan hanya jika $U \setminus \bigcup_{i=1}^k B_i = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gabungan sementara $G = \bigcup_{i=1}^k B_i$; (2) Hitung selisih $U \setminus G$; (3) Jika hasilnya $\emptyset$, kelengkapan terpenuhi; (4) Jika tidak kosong, isi hasilnya adalah daftar tepat seluruh elemen yang lupa dimasukkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{10, 20, 30, 40, 50\}$, $B_1 = \{10, 30\}$, $B_2 = \{20, 50\}$: $G = \{10, 20, 30, 50\}$, maka $U \setminus G = \{40\} \ne \emptyset$. Elemen $40$ terlewat. <strong>Latihan:</strong> Lakukan uji selisih pada $U = \{a,b,c,d,e,f\}$ dengan $B_1=\{a,d\}, B_2=\{b,e\}, B_3=\{a,f\}$. <strong>Kunci:</strong> $G = \{a,b,d,e,f\}$, sehingga $U \setminus G = \{c\} \ne \emptyset$. Selain itu $B_1 \cap B_3 = \{a\} \ne \emptyset$ (gagal kedua syarat sekaligus).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan tiga aksioma sebelum memasuki kombinatorika partisi (Stirling dan Bell) di Bab 6. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan operasi selisih Buku 21–22 dengan audit partisi Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung $|U| - |G|$ padahal $G$ bisa saja berisi elemen di luar $U$ yang mengacaukan selisih jumlah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Banyak Cara Mempartisi: Stirling dan Bell</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan dasar kombinatorika partisi himpunan berhingga: bilangan Stirling jenis kedua $S(n,k)$, relasi rekurensnya, bilangan Bell $B_n$, serta pembedaan tegas antara partisi tak berlabel dan pembagian tim berlabel.</p>
  <details>
  <summary><h3>A. Bilangan Stirling jenis kedua S(n, k) dan maknanya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $S(n, k)$ sebagai jumlah partisi himpunan $n$ elemen berbeda menjadi tepat $k$ blok tak kosong tak berlabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan $S(n,k)$ dan menentukan nilai batas $S(n,0), S(n,1), S(n,n),$ serta $S(n,k)$ saat $k \gt n$.</p>
  <h4>Poin bahasan</h4><p>Notasi $S(n,k)$ atau $\left\{{n \atop k}\right\}$; nilai dasar $S(0,0)=1$, $S(n,0)=0$ ($n \ge 1$), $S(n,1)=1$, $S(n,n)=1$, $S(n,k)=0$ bila $k \gt n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Stirling jenis kedua $S(n, k)$ menyatakan banyaknya partisi himpunan beranggotakan $n$ elemen menjadi tepat $k$ blok tak kosong yang tidak dibedakan labelnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan soal menanyakan pembagian *objek berbeda* ke *blok tak berlabel tanpa blok kosong*; (2) Cek nilai batas langsung ($k=1 \to 1$, $k=n \to 1$, $k \gt n \to 0$); (3) Untuk $1 \lt k \lt n$, gunakan rekurensi subbab B.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Nilai $S(4, 1) = 1$ (partisi trivial $\{\{1,2,3,4\}\}$), $S(4, 4) = 1$ (partisi diskret $\{\{1\},\{2\},\{3\},\{4\}\}$), dan $S(4, 5) = 0$ karena mustahil membagi 4 elemen ke 5 blok tak kosong. <strong>Latihan:</strong> Tentukan nilai dari $S(6, 1)$, $S(6, 6)$, $S(6, 7)$, dan $S(6, 2)$. <strong>Kunci:</strong> $S(6,1)=1$, $S(6,6)=1$, $S(6,7)=0$, dan $S(6,2) = 2^{6-1}-1 = 31$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan Stirling jenis pertama (permutasi bersiklus). <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi umum dari kasus $S(n,2)$ (Bab 2) dan $S(n,3)$ (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menukar $S(n,k)$ dengan kombinasi $\binom{n}{k}$ yang hanya memilih satu himpunan bagian berukuran $k$, bukan mempartisi seluruh $n$ elemen.</p>
  </details>
  <details>
  <summary><h3>B. Relasi rekurens Stirling: S(n,k) = k·S(n−1,k) + S(n−1,k−1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan mempraktikkan cara membangun tabel bilangan Stirling tanpa menghafal rumus tertutup rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan intuisi kombinatoris relasi rekurens Stirling dan mengisi tabel hingga $n = 6$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan dua kasus untuk elemen ke-$n$: (1) masuk ke salah satu dari $k$ blok yang sudah ada ($k \cdot S(n-1,k)$ cara); (2) membentuk blok tunggal baru $\{n\}$ ($S(n-1,k-1)$ cara).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $1 \le k \le n$ dengan $n \ge 1$, berlaku $S(n, k) = k \cdot S(n-1, k) + S(n-1, k-1)$ dengan syarat batas $S(0,0)=1$ dan $S(n,0)=S(0,k)=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun tabel baris $n = 1 \dots 6$ dan kolom $k = 1 \dots n$; (2) Isi ujung kiri $k=1$ dan diagonal $k=n$ dengan angka $1$; (3) Isi tiap sel dalam dengan rumus: $k \times (\text{sel tepat di atas}) + (\text{sel kiri atas})$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung $S(4, 2)$ dari baris $n=3$ ($S(3,1)=1, S(3,2)=3, S(3,3)=1$): $S(4,2) = 2 \cdot S(3,2) + S(3,1) = 2(3) + 1 = 7$. Dan $S(4,3) = 3 \cdot S(3,3) + S(3,2) = 3(1) + 3 = 6$. <strong>Latihan:</strong> Dengan baris $n=4$ bernilai $(1, 7, 6, 1)$, hitung seluruh baris $n = 5$: $S(5,1), S(5,2), S(5,3), S(5,4), S(5,5)$. <strong>Kunci:</strong> $S(5,1)=1$; $S(5,2)=2(7)+1=15$; $S(5,3)=3(6)+7=25$; $S(5,4)=4(1)+6=10$; $S(5,5)=1$. Baris $n=5$ adalah $(1, 15, 25, 10, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian rumus eksplisit $S(n,k) = \frac{1}{k!}\sum_{j=0}^k (-1)^j \binom{k}{j}(k-j)^n$ berada pada mata kuliah kombinatorika lanjut. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk menghitung bilangan Bell di subbab C dan latihan Bab 15 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan sel di atas dengan faktor $k$ sehingga salah menjumlahkan seolah-olah seperti segitiga Pascal.</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Bell Bₙ: total seluruh partisi yang mungkin</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh baris tabel Stirling untuk mengetahui berapa total cara mempartisi himpunan $n$ elemen tanpa membatasi jumlah blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Bell $B_0$ hingga $B_6$ dan mengenali pertumbuhannya yang sangat cepat.</p>
  <h4>Poin bahasan</h4><p>Definisi $B_n = \sum_{k=0}^n S(n, k)$; nilai awal $B_0=1, B_1=1, B_2=2, B_3=5, B_4=15, B_5=52, B_6=203$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Bell $B_n$ adalah banyaknya seluruh partisi yang mungkin atas himpunan beranggotakan $n$ elemen: $B_n = \sum_{k=0}^n S(n, k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil baris ke-$n$ pada tabel bilangan Stirling jenis kedua; (2) Jumlahkan seluruh entri dari $k = 1$ sampai $k = n$ (untuk $n \ge 1$); (3) Catat $B_0 = 1$ untuk himpunan kosong.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari baris $n = 4$: $(1, 7, 6, 1)$, diperoleh $B_4 = 1+7+6+1 = 15$. Dari baris $n = 5$: $(1, 15, 25, 10, 1)$, diperoleh $B_5 = 1+15+25+10+1 = 52$. <strong>Latihan:</strong> Hitung baris Stirling $n = 6$ dari baris $n = 5$ lalu tentukan bilangan Bell $B_6$. <strong>Kunci:</strong> $S(6,1)=1, S(6,2)=2(15)+1=31, S(6,3)=3(25)+15=90, S(6,4)=4(10)+25=65, S(6,5)=5(1)+10=15, S(6,6)=1$. Jadi $B_6 = 1+31+90+65+15+1 = 203$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus Dobinski atau fungsi pembangkit eksponensial $e^{e^x - 1}$. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke banyaknya relasi ekuivalen pada himpunan $n$ elemen di Bab 7 subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyangka jumlah partisi tumbuh sebesar $2^n$ (padahal $B_n$ jauh lebih cepat dari $2^n$ untuk $n \ge 4$, mis. $B_5 = 52 \gt 2^5 = 32$).</p>
  </details>
  <details>
  <summary><h3>D. Partisi tak berlabel vs pembagian kelompok berlabel (k! · S(n,k))</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertanyaan \"dibagi menjadi 3 kelompok\" (identik) dari \"dibagi menjadi Tim A, Tim B, dan Tim C\" (berbeda label).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dengan tepat apakah faktor pengali $k!$ harus diterapkan pada suatu soal cerita pembagian tim.</p>
  <h4>Poin bahasan</h4><p>Blok tak berlabel = $S(n,k)$; blok berlabel tanpa blok kosong (fungsi surjektif) = $k! \cdot S(n,k)$; blok berlabel boleh kosong = $k^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $n$ elemen berbeda ditempatkan ke dalam $k$ kotak <em>berlabel</em> tanpa kotak kosong, setiap partisi tak berlabel dapat diurutkan ke label kotak dalam $k!$ cara, sehingga hasilnya tepat $k! \cdot S(n, k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah kelompok memiliki nama/fungsi berbeda (Tim A vs Tim B, atau shift pagi vs sore); (2) Periksa apakah kelompok boleh kosong; (3) Gunakan: tak berlabel &amp; tak kosong $\to S(n,k)$; berlabel &amp; tak kosong $\to k! S(n,k)$; berlabel &amp; boleh kosong $\to k^n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagi 4 siswa menjadi 2 kelompok tanpa nama: $S(4,2) = 7$ cara. Membagi 4 siswa ke 2 kelompok bernama *Tim Alpha* dan *Tim Beta* (keduanya tak kosong): $2! \times 7 = 14$ cara. <strong>Latihan:</strong> Hitung banyak cara menempatkan 5 tugas berbeda ke dalam 3 orang pekerja berbeda jika setiap pekerja harus mendapat minimal 1 tugas. <strong>Kunci:</strong> Pekerja berbeda = berlabel, minimal 1 tugas = tak kosong. Jumlah cara $= 3! \cdot S(5,3) = 6 \times 25 = 150$ cara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penempatan objek identik (*stars and bars*). <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Sangat krusial untuk mencegah kesalahan umum Bab 12 subbab E dan soal cerita Bab 17 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan dengan $k!$ pada pembagian ke divisi/pekerja berlabel sehingga jawaban mengecil sebesar faktor $k!$.</p>
  </details>
  <details>
  <summary><h3>E. Segitiga Bell (Aitken) sebagai alat hitung cepat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan trik penyusunan segitiga Bell untuk memperoleh nilai $B_n$ berurutan tanpa membangun seluruh tabel Stirling dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun segitiga Bell sampai baris ke-6 untuk memverifikasi bilangan Bell.</p>
  <h4>Poin bahasan</h4><p>Aturan segitiga Bell: baris 1 adalah $[1]$; setiap baris baru dimulai dengan menyalin elemen *terakhir* baris sebelumnya; tiap elemen berikutnya adalah jumlah elemen di sebelah kiri dan elemen di atas kirinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika baris ke-$n$ segitiga Bell adalah $(a_{n,1}, \dots, a_{n,n})$, maka $a_{n,1} = B_{n-1}$ dan $a_{n,n} = B_n$, dengan aturan $a_{n,j} = a_{n,j-1} + a_{n-1,j-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis baris 1: $1$; (2) Baris 2 mulai dengan angka terakhir baris 1 ($1$), lalu $1+1=2 \to (1,2)$; (3) Baris 3 mulai dari $2$: $(2, 2+1=3, 3+2=5)$; (4) Lanjutkan sesuai kebutuhan; angka paling kanan baris ke-$n$ adalah $B_n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Baris 4 mulai dari $5$: $5$, $5+2=7$, $7+3=10$, $10+5=15 \to (5, 7, 10, 15)$. Maka $B_4 = 15$. <strong>Latihan:</strong> Lanjutkan segitiga Bell dari baris 4 $(5, 7, 10, 15)$ untuk mendapatkan baris 5 dan nilai $B_5$. <strong>Kunci:</strong> Mulai dari $15$: $15$, $15+5=20$, $20+7=27$, $27+10=37$, $37+15=52 \to (15, 20, 27, 37, 52)$. Maka $B_5 = 52$.</p>
  <h4>Batas Cakupan</h4><p>Segitiga Bell hanya memberi total $B_n$, tidak langsung merinci tiap $S(n,k)$ per ukuran blok. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel Stirling pada subbab B sebagai metode pengecekan silang.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin elemen *pertama* baris sebelumnya alih-alih elemen *terakhir* saat memulai baris baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Partisi dan Relasi Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori partisi dengan relasi ekuivalen: setiap relasi ekuivalen menginduksi tepat satu partisi (himpunan kelas ekuivalen) dan sebaliknya, tanpa mengambil alih kajian penuh relasi pada Buku 26–30.</p>
  <details>
  <summary><h3>A. Gagasan 'sama jenis' dan teorema fundamental partisi–ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan korespondensi satu-satu antara partisi pada $U$ dan relasi ekuivalen pada $U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dua arah teorema fundamental partisi dan relasi ekuivalen secara tepat.</p>
  <h4>Poin bahasan</h4><p>Definisi ringkas relasi ekuivalen (refleksif, simetris, transitif); bijeksi antara $\mathrm{Eq}(U)$ dan $\mathrm{Part}(U)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap relasi ekuivalen $\sim$ pada $U$ menghasilkan satu partisi berupa koleksi seluruh kelas ekuivalennya; sebaliknya, setiap partisi $\mathcal{P}$ dari $U$ mendefinisikan satu relasi ekuivalen \"$x \sim_{\mathcal{P}} y \iff \exists B \in \mathcal{P}$ dengan $x, y \in B$\".</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dari relasi ke partisi: kumpulkan semua elemen yang saling ekuivalen menjadi satu blok; (2) Dari partisi ke relasi: nyatakan dua elemen berelasi tepat bila keduanya berada di blok yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3,4\}$, partisi $\mathcal{P} = \{\{1,3\}, \{2,4\}\}$ bersesuaian tepat dengan relasi \"memiliki paritas sama\" ($x \equiv y \pmod 2$). <strong>Latihan:</strong> Tentukan apakah dua elemen $2$ dan $4$ berelasi menurut $\sim_{\mathcal{P}}$ untuk $\mathcal{P} = \{\{1, 2\}, \{3, 4\}, \{5\}\}$, dan jelaskan alasannya. <strong>Kunci:</strong> Tidak berelasi, karena $2 \in \{1,2\}$ sedangkan $4 \in \{3,4\}$ (keduanya berada di blok berbeda).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal ketiga sifat relasi umum (matriks relasi, graf berarah) menjadi fokus cabang 05 (Buku 26–30). <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Rumpun 04 (Teori Himpunan) ke Rumpun 05 (Relasi dan Fungsi).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap relasi refleksif dan simetris saja sudah cukup membentuk partisi tanpa sifat transitif.</p>
  </details>
  <details>
  <summary><h3>B. Membentuk partisi dari kelas ekuivalen [a]</h3></summary>
  <p><strong>Catatan:</strong> Melatih cara menurunkan blok-blok partisi secara eksplisit dari sebuah aturan ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kelas ekuivalen $[a] = \{x \in U : x \sim a\}$ dan menghapus duplikasi kelas yang sama.</p>
  <h4>Poin bahasan</h4><p>Definisi kelas ekuivalen $[a]$; himpunan hasil bagi (*quotient set*) $U / {\sim} = \{[a] : a \in U\}$; sifat $[a] = [b] \iff a \sim b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk relasi ekuivalen $\sim$ pada $U$, dua kelas ekuivalen $[a]$ dan $[b]$ selalu memenuhi salah satu dari tepat dua kemungkinan: identik ($[a] = [b]$) atau saling lepas ($[a] \cap [b] = \emptyset$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih elemen pertama $a_1 \in U$ dan hitung $[a_1]$; (2) Pilih elemen berikutnya yang belum muncul di blok mana pun; (3) Ulangi hingga seluruh $U$ tercover; (4) Tulis $U/{\sim}$ sebagai partisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{\text{ani, budi, citra, dewi, eko}\}$ dengan aturan \"memiliki huruf awal vokal/konsonan yang sama\": $[\text{ani}] = \{\text{ani, eko}\}$ dan $[\text{budi}] = \{\text{budi, citra, dewi}\}$. Partisi yang terbentuk: $\{\{\text{ani, eko}\}, \{\text{budi, citra, dewi}\}\}$. <strong>Latihan:</strong> Pada $U = \{1, 2, 3, 4, 5, 6\}$, definisikan $a \sim b$ jika $a$ dan $b$ memiliki sisa yang sama saat dibagi $3$. Tulis partisi $U / {\sim}$. <strong>Kunci:</strong> $[1] = \{1, 4\}$, $[2] = \{2, 5\}$, $[3] = \{3, 6\}$. Maka $U / {\sim} = \{\{1,4\}, \{2,5\}, \{3,6\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang hasil bagi grup (*quotient group*) dalam aljabar abstrak. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 8 (§8.3). Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi partisi kelas sisa modulo di Bab 8 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis $[1]$ dan $[4]$ sebagai dua blok berbeda padahal keduanya merupakan himpunan $\{1, 4\}$ yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Membentuk pasangan terurut relasi dari blok partisi</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan arah kebalikan: menuliskan relasi ekuivalen $R_{\mathcal{P}} \subseteq U \times U$ langsung dari sebuah partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan mendaftarkan pasangan terurut $(x, y) \in R_{\mathcal{P}}$ sebagai gabungan $\bigcup_{B \in \mathcal{P}} (B \times B)$.</p>
  <h4>Poin bahasan</h4><p>Rumus $R_{\mathcal{P}} = \bigcup_{B \in \mathcal{P}} (B \times B)$; kardinalitas relasi $|R_{\mathcal{P}}| = \sum_{B \in \mathcal{P}} |B|^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\mathcal{P} = \{B_1, \dots, B_k\}$ adalah partisi dari $U$, maka relasi ekuivalen pasangannya adalah $R_{\mathcal{P}} = (B_1 \times B_1) \cup \dots \cup (B_k \times B_k)$, yang memiliki tepat $\sum_{i=1}^k |B_i|^2$ pasangan terurut.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk tiap blok $B_i$, bentuk seluruh pasangan terurut $B_i \times B_i$ (termasuk pasangan diri $(x,x)$); (2) Gabungkan seluruh himpunan pasangan tersebut; (3) Periksa jumlah pasangan sama dengan $\sum |B_i|^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $\mathcal{P} = \{\{a, b\}, \{c\}\}$: $B_1 \times B_1 = \{(a,a),(a,b),(b,a),(b,b)\}$ ($2^2=4$ pasang) dan $B_2 \times B_2 = \{(c,c)\}$ ($1^2=1$ pasang). Total $|R_{\mathcal{P}}| = 4 + 1 = 5$ pasangan. <strong>Latihan:</strong> Hitung jumlah pasangan terurut $|R_{\mathcal{P}}|$ untuk partisi $\mathcal{P} = \{\{1,2,3\}, \{4,5\}, \{6\}\}$ atas $U = \{1,\dots,6\}$. <strong>Kunci:</strong> $|R_{\mathcal{P}}| = 3^2 + 2^2 + 1^2 = 9 + 4 + 1 = 14$ pasangan terurut.</p>
  <h4>Batas Cakupan</h4><p>Operasi perkalian Kartesian $A \times B$ secara umum sudah dibahas tuntas pada Buku 24. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 8 (§8.3).</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa setiap blok menyumbang satu kuadrat penuh $|B_i|^2$ ke dalam relasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan pasangan refleksif $(x, x)$ sehingga jumlah pasangan menjadi terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa sifat transitif gagal jika blok bertumpuk</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dengan satu contoh tiga elemen bahwa tumpang tindih satu elemen antar-blok langsung menghancurkan transitivitas relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan kegagalan sifat transitif pada relasi yang dibentuk dari penutup (*covering*) non-partisi.</p>
  <h4>Poin bahasan</h4><p>Rantai $x \sim y$ dan $y \sim z$ dengan $y$ berada di irisan dua blok, sedangkan $x \not\sim z$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika dua blok berbeda $B_1, B_2$ berbagi elemen $y$ (dengan $x \in B_1 \setminus B_2$ dan $z \in B_2 \setminus B_1$), maka relasi \"berada pada blok yang sama\" memenuhi $(x,y)$ dan $(y,z)$ tetapi gagal pada $(x,z)$, sehingga bukan relasi ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari elemen $y$ yang muncul di dua blok $B_1, B_2$; (2) Ambil $x \in B_1$ yang tidak ada di $B_2$ dan $z \in B_2$ yang tidak ada di $B_1$; (3) Tunjukkan $(x,y) \in R$ dan $(y,z) \in R$, tetapi $(x,z) \notin R$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3\}$ dengan penutup $\{\{1,2\}, \{2,3\}\}$: $1$ satu blok dengan $2$, dan $2$ satu blok dengan $3$, tetapi $1$ tidak satu blok dengan $3$. Gagal transitif! <strong>Latihan:</strong> Berikan satu contoh tiga bahasa atau tiga mata pelajaran di mana relasi \"punya pengajar yang sama\" gagal transitif jika ada dosen yang mengajar lebih dari satu kelas. <strong>Kunci:</strong> Jika dosen $D_1$ mengajar $M_1, M_2$ dan dosen $D_2$ mengajar $M_2, M_3$, maka $M_1 \sim M_2$ (sama-sama $D_1$) dan $M_2 \sim M_3$ (sama-sama $D_2$), tetapi $M_1$ dan $M_3$ tidak memiliki dosen bersama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penutupan transitif (*transitive closure*) dengan algoritma Warshall. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 8 (§8.3). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan struktural mengapa syarat saling lepas di Bab 4 tidak dapat ditawar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap relasi \"memiliki minimal satu atribut sama\" otomatis merupakan relasi ekuivalen.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah relasi ekuivalen pada himpunan n elemen = Bₙ</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan secara langsung bilangan Bell (Bab 6) dengan banyaknya relasi ekuivalen yang mungkin pada sebuah himpunan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyaknya relasi ekuivalen unik pada himpunan berukuran $n \le 6$ menggunakan $B_n$.</p>
  <h4>Poin bahasan</h4><p>Bijeksi $|\mathrm{Eq}(U)| = |\mathrm{Part}(U)| = B_n$; perbandingan dengan total semua relasi biner ($2^{n^2}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan berhingga $U$ dengan $|U| = n$, banyaknya relasi ekuivalen yang berbeda pada $U$ tepat sama dengan bilangan Bell $B_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $n = |U|$; (2) Ambil nilai $B_n$ dari tabel Stirling atau segitiga Bell (Bab 6); (3) Catat bahwa angka ini jauh lebih kecil daripada total seluruh relasi biner $2^{n^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1, 2, 3\}$ ($n=3$), total semua relasi biner adalah $2^{3^2} = 512$, namun hanya tepat $B_3 = 5$ di antaranya yang merupakan relasi ekuivalen. <strong>Latihan:</strong> Berapa banyak relasi ekuivalen yang dapat didefinisikan pada himpunan beranggotakan $4$ elemen, dan berapa bagian di antaranya yang memiliki tepat $2$ kelas ekuivalen? <strong>Kunci:</strong> Total relasi ekuivalen $= B_4 = 15$. Yang memiliki tepat 2 kelas ekuivalen $= S(4, 2) = 7$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung banyaknya relasi urutan parsial (*posets*) pada $n$ elemen. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Mempertemukan hasil kombinatorika Bab 6 dengan konsep relasi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah relasi ekuivalen sebagai $2^n$ atau $n!$.</p>
  </details>
  <details>
  <summary><h3>F. Relasi pembeda (komplemen ekuivalen / ditset)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sudut pandang dual dari David Ellerman: memandang partisi bukan lewat elemen yang 'sama', melainkan lewat pasangan yang 'terpisah' blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan himpunan pembeda (*ditset*) $\mathrm{dit}(\mathcal{P})$ sebagai komplemen dari relasi ekuivalen $R_{\mathcal{P}}$.</p>
  <h4>Poin bahasan</h4><p>Relasi pembeda $\mathrm{dit}(\mathcal{P}) = (U \times U) \setminus R_{\mathcal{P}}$; sifat irrefleksif, simetris, dan kotransitif (komplemen dari sifat transitif relasi ekuivalen); kardinalitas $|\mathrm{dit}(\mathcal{P})| = |U|^2 - \sum |B_i|^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua elemen $(u, u') \in U \times U$ merupakan satu *pembeda* (*distinction*) dari partisi $\mathcal{P}$ jika dan hanya jika $u$ dan $u'$ berada di dua blok berbeda dari $\mathcal{P}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung total pasangan $|U|^2$; (2) Hitung pasangan seblok $|R_{\mathcal{P}}| = \sum |B_i|^2$; (3) Kurangkan $|U|^2 - |R_{\mathcal{P}}|$ untuk memperoleh jumlah pasangan terpisah; (4) Gunakan pembeda ini untuk memeriksa penghalusan di Bab 10.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{a,b,c\}$ dan $\mathcal{P} = \{\{a,b\}, \{c\}\}$: $|U|^2 = 9$, $|R_{\mathcal{P}}| = 4+1 = 5$, sehingga $|\mathrm{dit}(\mathcal{P})| = 9-5 = 4$, yaitu $\{(a,c),(c,a),(b,c),(c,b)\}$. <strong>Latihan:</strong> Hitung banyak pembeda $|\mathrm{dit}(\mathcal{P})|$ untuk partisi trivial $\{U\}$ dan partisi diskret $\{\{x\}:x\in U\}$ jika $|U| = 4$. <strong>Kunci:</strong> Trivial: $4^2 - 4^2 = 0$ pembeda. Diskret: $4^2 - 4(1^2) = 12$ pembeda.</p>
  <h4>Batas Cakupan</h4><p>Logika partisi penuh (*partition logic*) milik Ellerman tidak dibahas di buku pengantar ini. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive.</p>
  <h4>Keterkaitan</h4><p>Menjadi sudut pandang alternatif yang memperjelas urutan penghalusan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembeda $(a, c)$ dan $(c, a)$ dihitung satu kali saat memakai himpunan pasangan terurut $U \times U$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Partisi pada Himpunan Bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep partisi pada domain bilangan bulat dan bilangan real: paritas, kelas sisa modulo $m$, tanda bilangan, klasifikasi prima/komposit, serta pemotongan interval setengah terbuka.</p>
  <details>
  <summary><h3>A. Partisi paritas: genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dikotomi paling fundamental pada himpunan bilangan bulat $\mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa himpunan bilangan genap dan ganjil membentuk partisi dua blok atas $\mathbb{Z}$.</p>
  <h4>Poin bahasan</h4><p>$E = \{2k : k \in \mathbb{Z}\}$, $O = \{2k+1 : k \in \mathbb{Z}\}$; status $0 = 2(0) \in E$ dan bilangan negatif seperti $-3 = 2(-2)+1 \in O$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\{E, O\}$ adalah partisi dari $\mathbb{Z}$ karena keduanya tak kosong, saling lepas ($E \cap O = \emptyset$), dan $E \cup O = \mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk menguji bilangan bulat $n$, hitung sisa pembagian $n \bmod 2$; (2) Bila $0$, masukkan ke blok genap $E$; (3) Bila $1$, masukkan ke blok ganjil $O$; (4) Pastikan bilangan negatif tetap dikelompokkan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{-4, -3, 0, 1, 2, 7\}$, partisi paritasnya adalah $E = \{-4, 0, 2\}$ dan $O = \{-3, 1, 7\}$. <strong>Latihan:</strong> Mengapa $0$ tidak boleh dipisahkan menjadi blok ketiga jika kita sedang membuat *partisi paritas* atas $\mathbb{Z}$? <strong>Kunci:</strong> Karena $0 = 2 \cdot 0$ memenuhi definisi bilangan genap ($0 \in E$). Memisahkan $0$ ke blok sendiri akan membuat $0$ beririsan dengan $E$ kecuali definisi $E$ diubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmetika biner atau gerbang logika XOR. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 8 (§8.3). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus khusus $m = 2$ dari partisi modulo $m$ pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $0$ bukan bilangan genap atau ragu mengklasifikasikan bilangan bulat negatif.</p>
  </details>
  <details>
  <summary><h3>B. Partisi kelas sisa modulo m</h3></summary>
  <p><strong>Catatan:</strong> Memperluas paritas menjadi $m$ blok berdasarkan teorema pembagian Euclidean ($a = qm + r$ dengan $0 \le r \lt m$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun partisi $m$ kelas sisa pada $\mathbb{Z}$ maupun pada rentang bilangan bulat terbatas.</p>
  <h4>Poin bahasan</h4><p>Kelas sisa $[r]_m = \{km + r : k \in \mathbb{Z}\}$ untuk $r = 0, 1, \dots, m-1$; verifikasi seluruh $m$ blok tak kosong dan saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat positif $m \ge 1$, himpunan kelas sisa modulo $m$, yaitu $\{[0]_m, [1]_m, \dots, [m-1]_m\}$, membentuk partisi tepat $m$ blok atas $\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan pembagi $m \ge 1$; (2) Untuk tiap elemen $x$, hitung sisa tak negatif $r \in \{0, \dots, m-1\}$ sehingga $x - r$ habis dibagi $m$; (3) Kumpulkan elemen dengan sisa sama ke blok $[r]_m$; (4) Buang blok kosong jika $U$ sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1, 2, \dots, 10\}$ dan $m = 4$: $[0]_4 = \{4,8\}$, $[1]_4 = \{1,5,9\}$, $[2]_4 = \{2,6,10\}$, $[3]_4 = \{3,7\}$. Keempat blok saling lepas dan menutup $U$. <strong>Latihan:</strong> Tentukan partisi kelas sisa modulo $3$ untuk $U = \{-2, -1, 0, 1, 2, 3, 4\}$. <strong>Kunci:</strong> $[0]_3 = \{0, 3\}$, $[1]_3 = \{-2, 1, 4\}$, $[2]_3 = \{-1, 2\}$ (periksa: $-2 = (-1)\cdot 3 + 1$, $-1 = (-1)\cdot 3 + 2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur gelanggang $\mathbb{Z}/m\mathbb{Z}$ atau invers modulo. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4).</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi langsung dari teorema kelas ekuivalen Bab 7 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisa pembagian $-1$ oleh $3$ adalah $-1$ (menambah blok baru) alih-alih $2 \in \{0, 1, 2\}$.</p>
  </details>
  <details>
  <summary><h3>C. Partisi tanda pada bilangan bulat dan real</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trikotomi hukum tanda ($\mathbb{Z}^-, \{0\}, \mathbb{Z}^+$) pada $\mathbb{Z}$ dan $\mathbb{R}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempartisi himpunan bilangan berdasarkan tanda sambil memastikan posisi tepat bilangan nol.</p>
  <h4>Poin bahasan</h4><p>Tiga blok: negatif ($x \lt 0$), nol ($\{0\}$), positif ($x \gt 0$); sifat hukum trikotomi bilangan real.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga $\{\mathbb{R}^-, \{0\}, \mathbb{R}^+\}$ adalah partisi tiga bagian atas $\mathbb{R}$, demikian pula $\{\mathbb{Z}^-, \{0\}, \mathbb{Z}^+\}$ atas $\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah $0$ termasuk dalam semesta $U$; (2) Jika ya, jangan gabungkan $\{0\}$ ke positif dan negatif sekaligus; (3) Pastikan seluruh tiga blok memiliki minimal satu anggota sebelum menyebutnya trikotomi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{-5, -2, 0, 3, 8\}$: Negatif $= \{-5, -2\}$, Nol $= \{0\}$, Positif $= \{3, 8\}$. <strong>Latihan:</strong> Apakah aturan \"bilangan tak negatif ($x \ge 0$)\" dan \"bilangan tak positif ($x \le 0$)\" membentuk partisi atas $\mathbb{Z}$? <strong>Kunci:</strong> Tidak, karena bilangan $0$ berada di kedua blok sekaligus ($\{x \ge 0\} \cap \{x \le 0\} = \{0\} \ne \emptyset$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan kompleks $\mathbb{C}$ (yang tidak memiliki urutan tanda alami). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Mempertegas kembali kehati-hatian batas $0$ seperti pada dikotomi Bab 2 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bilangan $0$ ke dalam kategori positif sekaligus negatif atau lupa memasukkannya sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Partisi bilangan bulat positif: {1}, prima, dan komposit</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesalahan paling sering dalam teori bilangan dasar: menganggap bilangan bulat positif terpartisi menjadi prima dan komposit saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan tiga blok saling lepas $\{1\}$, himpunan prima, dan himpunan komposit pada $\mathbb{Z}^+$.</p>
  <h4>Poin bahasan</h4><p>Definisi prima ($p \gt 1$ dengan pembagi positif tepat $\{1, p\}$); komposit ($n \gt 1$ non-prima); status khusus angka $1$ (unit, bukan prima dan bukan komposit).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\mathbb{Z}^+ = \{1, 2, 3, \dots\}$, partisi baku berdasarkan sifat keprimaan terdiri atas tepat tiga blok: $\{\{1\}, P, K\}$, di mana $P$ himpunan bilangan prima dan $K$ himpunan bilangan komposit.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan $1$ ke blok $\{1\}$; (2) Uji apakah bilangan $n \gt 1$ memiliki pembagi selain $1$ dan $n$; (3) Jika tidak ada, masukkan ke $P$; jika ada, masukkan ke $K$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$: Unit $= \{1\}$, Prima $= \{2, 3, 5, 7\}$, Komposit $= \{4, 6, 8, 9, 10\}$. Cek jumlah: $1 + 4 + 5 = 10$. <strong>Latihan:</strong> Jika semesta dipersempit menjadi $U = \{2, 3, 4, 5, 6\}$, berapa banyak blok partisi yang terbentuk oleh klasifikasi prima vs komposit? <strong>Kunci:</strong> Tepat $2$ blok: $\{2, 3, 5\}$ dan $\{4, 6\}$, karena $1$ tidak berada di dalam $U$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji keprimaan probabilistik atau faktorisasi prima besar. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan definisi batas elemen yang juga ditekankan pada Buku 21 Bab 13 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka $1$ ke dalam himpunan bilangan prima atau menghilangkannya dari gabungan.</p>
  </details>
  <details>
  <summary><h3>E. Partisi interval kontinu menggunakan selang setengah terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik memotong garis bilangan real $[a, b)$ tanpa menimbulkan titik batas ganda maupun celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun partisi $k$ interval yang saling lepas dan menutup penuh rentang $[a, b)$ atau $[a, b]$.</p>
  <h4>Poin bahasan</h4><p>Selang setengah terbuka $[x_{i-1}, x_i)$; penutupan titik ujung kanan pada blok terakhir $[x_{k-1}, x_k]$ untuk interval tertutup $[a, b]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik potong $a = x_0 \lt x_1 \lt \dots \lt x_k = b$, keluarga $\{[x_0, x_1), [x_1, x_2), \dots, [x_{k-1}, x_k]\}$ adalah partisi $k$ blok atas interval tertutup $[a, b]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih titik batas urut naik $x_0 \lt x_1 \lt \dots \lt x_k$; (2) Buat semua blok awal bersifat tertutup di kiri dan terbuka di kanan ($[x_{i-1}, x_i)$); (3) Untuk blok terakhir, tutup kanan ($[x_{k-1}, x_k]$) bila $x_k$ ikut dalam $U$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mempartisi $[0, 100]$ menjadi 4 kuartal rata: $[0, 25), [25, 50), [50, 75), [75, 100]$. Titik $25$ hanya di blok 2, titik $50$ hanya di blok 3, dan titik $100$ tertampung di blok 4. <strong>Latihan:</strong> Perbaiki usulan partisi atas $[0, 30]$ berikut yang cacat: $[0, 10], [10, 20], [20, 30]$. <strong>Kunci:</strong> Perbaikan: $[0, 10), [10, 20), [20, 30]$ (agar titik $10$ dan $20$ tidak beririsan di dua blok sekaligus).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran Lebesgue atau partisi Riemann untuk integral tentu. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar teknis penyusunan rentang nilai ujian di Bab 9 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis seluruh interval tertutup $[a, b], [b, c], [c, d]$ sehingga setiap titik batas masuk dua blok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Partisi pada Data Siswa dan Populasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep partisi pada data administratif dan demografis nyata—rombongan belajar, rentang nilai, status kehadiran—dan memisahkan atribut tunggal (partisi) dari atribut multi-label (bukan partisi).</p>
  <details>
  <summary><h3>A. Partisi populasi sekolah berdasarkan tingkat kelas dan rombel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan struktur partisi alami berjenjang pada sistem administrasi siswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa daftar presensi tiap rombel membentuk partisi atas seluruh siswa aktif sekolah.</p>
  <h4>Poin bahasan</h4><p>Aturan satu siswa satu rombel aktif; penghindaran siswa pindah kelas yang tercatat ganda; verifikasi total seluruh rombel $= N$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar rombel $\{K_1, K_2, \dots, K_m\}$ membentuk partisi dari populasi siswa aktif $U$ hanya jika setiap siswa terdaftar di tepat satu rombel dan tidak ada rombel tanpa siswa.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan nomor induk siswa (NIS) unik sebagai kunci; (2) Periksa tidak ada NIS muncul di dua daftar rombel; (3) Jumlahkan seluruh siswa per rombel dan cocokkan dengan jumlah siswa aktif sekolah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah sekolah memiliki 3 rombel kelas X: X-1 ($32$ siswa), X-2 ($31$), X-3 ($33$). Total $= 96$ siswa aktif, tanpa NIS ganda. Ketiganya membentuk partisi atas populasi kelas X. <strong>Latihan:</strong> Ditemukan seorang siswa pindahan tercatat di X-1 (awal semester) dan X-2 (tengah semester) pada laporan akhir. Aksioma partisi mana yang dilanggar? <strong>Kunci:</strong> Aksioma saling lepas berpasangan dilanggar karena siswa tersebut berada di $K_{\text{X-1}} \cap K_{\text{X-2}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan skema basis data relasional (SQL *primary key*). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi ilustrasi nyata bagi struktur penghalusan (tingkat $\to$ rombel) di Bab 10 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan siswa di X-1 sampai X-3 tanpa mengecek status siswa yang sudah mutasi keluar.</p>
  </details>
  <details>
  <summary><h3>B. Partisi rentang nilai ujian bebas tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan interval setengah terbuka dari Bab 8 subbab E ke sistem penilaian huruf (A, B, C, D, E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang rubrik rentang skor desimal maupun bulat sehingga setiap skor ujian masuk ke tepat satu nilai huruf.</p>
  <h4>Poin bahasan</h4><p>Skor bulat (0–59, 60–69, 70–79, 80–89, 90–100) vs skor kontinu/desimal ($[0,60), [60,70), [70,80), [80,90), [90,100]$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada skor yang dapat memuat pecahan desimal (mis. $79{,}5$), rentang bulat `70–79` dan `80–89` meninggalkan celah. Gunakan batas setengah terbuka $[a, b)$ agar mencakup seluruh skor real di $[0, 100]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan apakah nilai ujian berupa bilangan bulat murni atau desimal; (2) Gunakan interval setengah terbuka $[t_{i-1}, t_i)$ untuk nilai desimal; (3) Pastikan seluruh batas mencakup nilai $0$ dan $100$; (4) Periksa tak ada kategori nilai kosong bila disebut partisi data.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk nilai desimal $79{,}5$, aturan $[70, 80)$ untuk C dan $[80, 90)$ untuk B menempatkan $79{,}5$ tegas di C (karena $79{,}5 \lt 80$). <strong>Latihan:</strong> Pada rubrik \"A: 85–100, B: 70–85, C: 0–70\", sebutkan dua skor batas yang menyebabkan rubrik gagal menjadi partisi. <strong>Kunci:</strong> Skor $85$ (masuk A sekaligus B) dan skor $70$ (masuk B sekaligus C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penilaian berbasis norma (*grading on a curve*). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teori interval Bab 8 subbab E dengan kebutuhan guru.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas yang tumpang tindih di angka kelipatan 5 atau 10.</p>
  </details>
  <details>
  <summary><h3>C. Partisi status kehadiran dan status administrasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pentingnya kategori tunggal saling eksklusif pada pencatatan presensi harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun partisi status harian siswa (Hadir, Izin, Sakit, Alpa) dan memeriksa konsistensi rekapitulasi.</p>
  <h4>Poin bahasan</h4><p>Prinsip satu status dominan per hari per siswa; jumlah baris status harian $= N$; penanganan siswa dispensasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Status kehadiran pada satu sesi rapat/pelajaran membentuk partisi apabila aturan penetapan status menjamin setiap peserta diberi tepat satu label dari himpunan status.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan hierarki aturan bila terjadi kasus batas (mis. hadir setengah hari dicatat Hadir atau Izin); (2) Hitung frekuensi masing-masing status; (3) Pastikan jumlah seluruh status $= N$ peserta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada 36 siswa: Hadir $31$, Izin $2$, Sakit $2$, Alpa $1$. Total $= 36$. Bila tidak ada status bernilai $0$, keempat blok membentuk partisi atas daftar hadir hari itu. <strong>Latihan:</strong> Jika hari itu tidak ada siswa Alpa ($f_{\text{Alpa}} = 0$), bagaimana koleksi blok partisi kehadiran seharusnya ditulis secara formal? <strong>Kunci:</strong> Tulis hanya tiga blok tak kosong: $\{\text{Hadir}, \text{Izin}, \text{Sakit}\}$ (buang blok Alpa kosong agar memenuhi aksioma $\emptyset \notin \mathcal{P}$).</p>
  <h4>Batas Cakupan</h4><p>Pada aplikasi absensi sekolah, kolom Alpa tetap boleh tercetak `0` untuk pelaporan rutin. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan aturan penanganan blok kosong di Bab 1 subbab A dan Bab 5 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencatat satu siswa sebagai Sakit sekaligus Izin pada satu hari yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Menjamin jumlah frekuensi = N dan persentase = 100%</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan penjumlahan kardinalitas untuk mengaudit tabel ringkasan populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa konsistensi jumlah frekuensi dan total persentase (dengan toleransi pembulatan) pada tabel partisi.</p>
  <h4>Poin bahasan</h4><p>Frekuensi $f_i = |B_i|$; proporsi $p_i = f_i / N \times 100\%$; efek pembulatan desimal sehingga total tampak $99{,}9\%$ atau $100{,}1\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap partisi atas populasi berukuran $N$, berlaku eksak $\sum_{i=1}^k f_i = N$ dan $\sum_{i=1}^k \frac{f_i}{N} = 1$ ($100\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi jumlah frekuensi mentah $\sum f_i$ tepat sama dengan $N$; (2) Hitung persen tiap baris hingga 1 desimal; (3) Bila hasil pembulatan berbeda $0{,}1\%$, cantumkan catatan \"selisih pembulatan\".</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga blok sama besar dari $N = 3$ siswa: masing-masing $1/3 \approx 33{,}3\%$. Total terbulat $= 99{,}9\%$, bukan kesalahan partisi karena frekuensi eksaknya $1+1+1 = 3 = N$. <strong>Latihan:</strong> Sebuah tabel melaporkan $N = 200$ dengan empat blok berpersen $40\%, 25\%, 20\%, 18\%$. Hitung jumlah frekuensi tersiratnya dan tentukan kesimpulannya. <strong>Kunci:</strong> Total persen $= 103\%$, menyiratkan $206$ orang (kelebihan $6$ orang). Ini bukan sekadar pembulatan, melainkan bukti kegagalan saling lepas atau kesalahan input.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode *largest remainder* (*Hamilton method*) untuk pembulatan paksa $100\%$. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Membedakan selisih pembulatan kecil dari kontradiksi partisi yang nyata.</p>
  <h4>Kesalahan umum</h4><p>Membuang salah satu entri nyata hanya demi memaksa persen bulat berjumlah $100\%$.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan atribut multi-label yang bukan partisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kontras atribut siswa yang tidak dapat dijadikan partisi karena satu orang bisa memiliki banyak label.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan alat representasi yang tepat: partisi untuk atribut tunggal vs diagram Venn/tabel biner untuk multi-label.</p>
  <h4>Poin bahasan</h4><p>Contoh multi-label: hobi, bahasa yang dikuasai, ekstrakurikuler, perangkat yang dimiliki; perbandingan dengan atribut tunggal (tanggal lahir, golongan darah).</p>
  <h4>Definisi &amp; notasi</h4><p>Atribut multi-label menghasilkan blok-blok yang berpotensi tumpang tindih sehingga secara umum merupakan *covering* (atau koleksi sembarang), bukan partisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tanyakan: \"Dapatkah satu responden memiliki lebih dari satu nilai untuk atribut ini?\"; (2) Jika ya, jangan gunakan partisi/diagram lingkaran (*pie chart*); (3) Gunakan diagram Venn (bila $\le 3$ kategori) atau diagram batang frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> \"Menguasai bahasa Inggris / Mandarin / Arab\" adalah atribut multi-label (seorang siswa bisa menguasai keduanya). \"Golongan darah ABO+Rhesus\" adalah atribut tunggal (mempartisi populasi menjadi maksimal 8 blok). <strong>Latihan:</strong> Dari empat atribut berikut, manakah yang layak disajikan sebagai partisi: (1) bulan lahir; (2) akun media sosial yang dimiliki; (3) provinsi tempat tinggal KTP; (4) jenis alergi makanan? <strong>Kunci:</strong> Layak sebagai partisi: (1) bulan lahir dan (3) provinsi KTP. Bukan partisi (multi-label): (2) akun media sosial dan (4) jenis alergi makanan.</p>
  <h4>Batas Cakupan</h4><p>Analisis atribut multi-label tiga kategori sudah dibahas tuntas pada Buku 21 Bab 11. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi data dengan mempertegas batas antara domain Buku 21 dan Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan diagram pie (*pie chart*) $100\%$ pada data multi-label sehingga persentase tiap irisan menjadi menyesatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Partisi Kasar dan Halus (Penghalusan / Refinement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua partisi pada semesta yang sama melalui relasi urutan parsial penghalusan (*refinement*): kapan satu partisi lebih halus daripada lainnya, ekstrem paling kasar dan paling halus, serta pengaruhnya terhadap jumlah blok.</p>
  <details>
  <summary><h3>A. Definisi formal penghalusan (π menghaluskan σ)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat inklusi blok yang menentukan apakah partisi $\pi$ merupakan pemecahan lebih lanjut dari partisi $\sigma$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji secara tepat apakah satu partisi menghaluskan partisi lainnya pada semesta $U$ yang sama.</p>
  <h4>Poin bahasan</h4><p>Notasi penghalusan: $\forall A \in \pi, \exists B \in \sigma$ sehingga $A \subseteq B$; akibat ekuivalen: setiap blok $\sigma$ adalah gabungan satu atau lebih blok $\pi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi $\pi$ dikatakan <em>menghaluskan</em> (<em>refines</em>) partisi $\sigma$ — atau $\sigma$ lebih <em>kasar</em> dari $\pi$ — apabila setiap blok $A \in \pi$ seluruhnya termuat di dalam suatu blok $B \in \sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil satu blok $A \in \pi$; (2) Cari apakah ada blok tunggal $B \in \sigma$ sehingga $A \subseteq B$; (3) Ulangi untuk seluruh blok $A \in \pi$; (4) Jika ada satu saja blok $A$ yang memotong dua blok berbeda di $\sigma$, maka $\pi$ <em>tidak</em> menghaluskan $\sigma$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3,4\}$, $\pi = \{\{1\}, \{2\}, \{3,4\}\}$ menghaluskan $\sigma = \{\{1,2\}, \{3,4\}\}$ karena $\{1\} \subseteq \{1,2\}$, $\{2\} \subseteq \{1,2\}$, dan $\{3,4\} \subseteq \{3,4\}$. <strong>Latihan:</strong> Periksa apakah $\pi = \{\{1,3\}, \{2,4\}\}$ menghaluskan $\sigma = \{\{1,2\}, \{3,4\}\}$. Jelaskan alasannya. <strong>Kunci:</strong> Tidak. Blok $\{1,3\} \in \pi$ tidak termuat di $\{1,2\}$ maupun di $\{3,4\}$. Kedua partisi tersebut tidak saling menghaluskan (*incomparable*).</p>
  <h4>Batas Cakupan</h4><p>Arah notasi $\preceq$ bisa berbeda antarbuku (kisi partisi klasik vs Ellerman); selalu tuliskan definisi teks \"$\pi$ menghaluskan $\sigma$\" secara eksplisit. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi operasi irisan bersama (*common refinement*) pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira $|\pi| \gt |\sigma|$ saja sudah cukup menjamin bahwa $\pi$ menghaluskan $\sigma$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh hierarki penghalusan di dunia nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan penghalusan berantai melalui struktur organisasi dan pembagian wilayah administratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rantai 3 tingkat partisi dari yang paling kasar menuju yang paling halus.</p>
  <h4>Poin bahasan</h4><p>Contoh wilayah (provinsi $\to$ kabupaten/kota $\to$ kecamatan); contoh sekolah (tingkat kelas $\to$ rombel $\to$ kelompok meja); contoh waktu (tahun $\to$ bulan $\to$ hari).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam hierarki administratif yang bersih, setiap tingkat lebih rendah membelah blok tingkat di atasnya tanpa ada unit yang terbelah lintas batas wilayah induk.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan populasi dasar $U$ (mis. seluruh penduduk Indonesia); (2) Definisikan partisi tingkat 1 (kasar); (3) Pastikan tiap blok tingkat 2 hanya mengambil elemen dari satu blok tingkat 1; (4) Lanjutkan ke tingkat 3.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada data waktu satu tahun (365 hari): {1 tahun} dihaluskan oleh {4 kuartal} yang dihaluskan lagi menjadi {12 bulan}, lalu menjadi {365 hari}. Catatan penting: {52 minggu} *tidak* menghaluskan {12 bulan} karena satu minggu bisa terbelah melintasi batas bulan! <strong>Latihan:</strong> Apakah pembagian siswa menurut *tingkat kelas* (X, XI, XII) dihaluskan oleh pembagian menurut *ekstrakurikuler*? Jelaskan. <strong>Kunci:</strong> Tidak. Satu ekstrakurikuler (mis. Basket) memuat siswa dari kelas X, XI, dan XII sekaligus, serta bukan partisi jika ada siswa ikut lebih dari satu klub.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram pohon keputusan atau klasifikasi taksonomi biologi penuh. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan contoh sekolah Bab 9 dengan teori penghalusan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap \"minggu\" menghaluskan \"bulan\" hanya karena durasi minggu lebih pendek daripada bulan.</p>
  </details>
  <details>
  <summary><h3>C. Batas ekstrem: partisi paling kasar dan paling halus</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan $\mathbf{0} = \{U\}$ dan $\mathbf{1} = \{\{x\} : x \in U\}$ sebagai batas bawah dan atas bagi seluruh partisi atas $U$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa setiap partisi $\pi$ berada di antara partisi trivial dan partisi diskret dalam urutan penghalusan.</p>
  <h4>Poin bahasan</h4><p>$\mathbf{1}$ menghaluskan $\pi$, dan $\pi$ menghaluskan $\mathbf{0}$ untuk setiap $\pi \in \mathrm{Part}(U)$; makna pembeda: $\mathrm{dit}(\mathbf{0}) = \emptyset \subseteq \mathrm{dit}(\pi) \subseteq \mathrm{dit}(\mathbf{1})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan tak kosong $U$, partisi diskret $\mathbf{1}$ menghaluskan semua partisi lain, sedangkan semua partisi menghaluskan partisi trivial $\mathbf{0} = \{U\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji $\mathbf{1}$ terhadap $\pi$: setiap blok tunggal $\{x\}$ pasti termuat di blok $\pi$ yang memuat $x$; (2) Uji $\pi$ terhadap $\mathbf{0}$: setiap blok $A \in \pi$ pasti termuat di $U$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{a,b,c\}$, partisi $\{\{a,b\}, \{c\}\}$ lebih halus daripada $\{\{a,b,c\}\}$ dan lebih kasar daripada $\{\{a\}, \{b\}, \{c\}\}$. <strong>Latihan:</strong> Pada $U = \{1, 2, 3\}$, tuliskan seluruh 5 partisi ($B_3 = 5$) dan kelompokkan menurut posisinya: paling kasar, menengah, dan paling halus. <strong>Kunci:</strong> Paling kasar (1 blok): $\{\{1,2,3\}\}$. Menengah (2 blok): $\{\{1,2\},\{3\}\}, \{\{1,3\},\{2\}\}, \{\{2,3\},\{1\}\}$. Paling halus (3 blok): $\{\{1\},\{2\},\{3\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggambaran diagram Hasse lengkap untuk $n \ge 4$. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengenalan Bab 1 subbab D dengan kaitan formal urutan parsial.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua partisi menengah berukuran 2 blok (mis. $\{\{1,2\},\{3\}\}$ dan $\{\{1,3\},\{2\}\}$) saling menghaluskan.</p>
  </details>
  <details>
  <summary><h3>D. Sifat urutan parsial pada penghalusan partisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa relasi \"menghaluskan\" memenuhi refleksif, antisimetris, dan transitif sehingga membentuk *poset* pada $\mathrm{Part}(U)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketiga sifat urutan parsial pada relasi penghalusan dengan contoh partisi kecil.</p>
  <h4>Poin bahasan</h4><p>Refleksif ($\pi$ menghaluskan $\pi$); antisimetris (jika $\pi$ menghaluskan $\sigma$ dan $\sigma$ menghaluskan $\pi$, maka $\pi = \sigma$); transitif (jika $\pi$ menghaluskan $\tau$ dan $\tau$ menghaluskan $\sigma$, maka $\pi$ menghaluskan $\sigma$).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi \"menghaluskan\" merupakan urutan parsial (*partial order*) pada himpunan seluruh partisi $\mathrm{Part}(U)$, namun bukan urutan total (*total order*) bila $|U| \ge 3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk refleksif: tiap blok $A \subseteq A$; (2) Untuk antisimetris: tiap $A \subseteq B \subseteq A'$ memaksa $A = A' = B$ karena blok saling lepas; (3) Untuk transitif: terapkan inklusi $A \subseteq C \subseteq B$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3\}$, rantai $\{\{1\},\{2\},\{3\}\} \to \{\{1,2\},\{3\}\} \to \{\{1,2,3\}\}$ menunjukkan transitivitas. Namun $\{\{1,2\},\{3\}\}$ dan $\{\{1,3\},\{2\}\}$ tak terbandingkan (bukti bukan urutan total). <strong>Latihan:</strong> Mengapa sifat antisimetris tidak membiarkan dua partisi berbeda $\pi \ne \sigma$ saling menghaluskan satu sama lain? <strong>Kunci:</strong> Karena jika $\pi$ menghaluskan $\sigma$ maka setiap blok $\pi$ berada dalam satu blok $\sigma$, sehingga $|\pi| \ge |\sigma|$. Jika sebaliknya juga berlaku, maka $|\pi| = |\sigma|$, memaksa setiap blok $\pi$ sama persis dengan satu blok $\sigma$, sehingga $\pi = \sigma$.</p>
  <h4>Batas Cakupan</h4><p>Struktur umum urutan parsial dan diagram Hasse dibahas lebih lanjut pada Cabang 05 (Relasi). <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hubungan pembeda $\mathrm{dit}(\sigma) \subseteq \mathrm{dit}(\pi)$ dari Bab 7 subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap dua partisi atas himpunan yang sama pasti salah satunya lebih halus dari yang lain.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung banyak blok saat pemecahan dan penggabungan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan kuantitatif ketat $|\pi| \ge |\sigma|$ ketika $\pi$ menghaluskan $\sigma$, beserta syarat kesamaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penambahan jumlah blok saat satu blok dipecah dan pengurangan blok saat beberapa blok digabung.</p>
  <h4>Poin bahasan</h4><p>Jika $\pi$ menghaluskan $\sigma$ (dengan $U$ berhingga), maka $|\pi| \ge |\sigma|$ dengan kesamaan jika dan hanya jika $\pi = \sigma$; efek memecah 1 blok menjadi $m$ bagian ($+(m-1)$ blok).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat satu blok $B \in \sigma$ dipecah menjadi $m \ge 2$ sub-blok tak kosong saling lepas, jumlah total blok partisi naik tepat sebesar $m - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah blok awal $|\sigma|$; (2) Untuk tiap blok $B_i$ yang dipecah menjadi $m_i$ sub-blok, tambahkan $(m_i - 1)$; (3) Untuk penggabungan $r$ blok menjadi 1 blok, kurangi $(r - 1)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Partisi awal $\{\{1,2,3\}, \{4,5,6\}, \{7,8\}\}$ memiliki 3 blok. Blok pertama dipecah jadi 3 blok tunggal ($+2$) dan blok kedua dipecah jadi 2 blok ($+1$). Jumlah blok baru $= 3 + 2 + 1 = 6$ blok. <strong>Latihan:</strong> Sebuah partisi berisi 8 blok digabung: tiga blok dijadikan satu grup, lalu dua blok lainnya dijadikan satu grup terpisah. Berapa jumlah blok pada partisi baru? <strong>Kunci:</strong> Penggabungan 3 blok mengurangi $3-1=2$ blok; penggabungan 2 blok mengurangi $2-1=1$ blok. Jadi sisa blok $= 8 - 2 - 1 = 5$ blok.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemecahan partisi tak berhingga. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggabungan trikotomi $\to$ dikotomi di Bab 3 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira memecah 1 blok menjadi 3 sub-blok menambah 3 blok (seharusnya hanya bertambah $3 - 1 = 2$ blok karena blok lama hilang).</p>
  </details>
  <details>
  <summary><h3>F. Pengantar irisan bersama (common refinement) dua partisi</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan intuisi bahwa ketika dua partisi tidak saling menghaluskan, kita dapat membentuk satu partisi lebih halus yang menghaluskan keduanya sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif kegunaan partisi irisan bersama $\pi_1 \wedge \pi_2$ sebelum perhitungan rincinya di Bab 11.</p>
  <h4>Poin bahasan</h4><p>Dua partisi $\pi_1, \pi_2$; pembentukan sub-blok $A \cap B$ tak kosong; sifat bahwa $\pi_1 \wedge \pi_2$ menghaluskan $\pi_1$ sekaligus $\pi_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan bersama (*common refinement*) $\pi_1 \wedge \pi_2 = \{A \cap B : A \in \pi_1, B \in \pi_2, A \cap B \ne \emptyset\}$ adalah partisi paling kasar yang menghaluskan baik $\pi_1$ maupun $\pi_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasangkan setiap blok $\pi_1$ dengan setiap blok $\pi_2$; (2) Ambil irisannya; (3) Buang hasil yang kosong $\emptyset$; (4) Kumpulan blok tersisa adalah $\pi_1 \wedge \pi_2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menggabungkan partisi siswa menurut *Jenis Kelamin* dan menurut *Tingkat Kelas* menghasilkan partisi irisan bersama berisi kombinasi (Laki-laki Kelas X, Perempuan Kelas X, Laki-laki Kelas XI, dst.). <strong>Latihan:</strong> Jika $\pi_1 = \{\{1,2\}, \{3,4\}\}$ dan $\pi_2 = \{\{1,3\}, \{2,4\}\}$, berapa banyak blok yang dihasilkan oleh irisan bersama $\pi_1 \wedge \pi_2$? <strong>Kunci:</strong> Keempat irisan tak kosong adalah $\{1\}, \{2\}, \{3\}, \{4\}$, sehingga menghasilkan tepat $4$ blok (partisi diskret).</p>
  <h4>Batas Cakupan</h4><p>Rincian prosedur, tabel silang, dan batas ukuran blok diuraikan penuh pada Bab 11. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung dari Bab 10 ke Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan irisan kosong $\emptyset$ ke dalam koleksi hasil $\pi_1 \wedge \pi_2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Partisi dan Irisan (Common Refinement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoperasionalkan pembentukan partisi baru dari irisan dua partisi yang berbeda, termasuk aturan pembuangan blok kosong, kaitannya dengan tabel silang (*cross-tabulation*), serta batas maksimum jumlah blok.</p>
  <details>
  <summary><h3>A. Membentuk irisan dua partisi: π₁ ∧ π₂</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan prosedur baku pembentukan *common refinement* dari dua partisi atas semesta $U$ yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh blok irisan tak kosong dari dua partisi berhingga dan memverifikasi bahwa hasilnya merupakan partisi atas $U$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\pi_1 \wedge \pi_2 = \{A \cap B : A \in \pi_1, B \in \pi_2, A \cap B \ne \emptyset\}$; verifikasi bahwa setiap $x \in U$ berada di tepat satu irisan $A \cap B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua partisi $\pi_1$ dan $\pi_2$ atas $U$, koleksi seluruh irisan pasangan blok yang tidak kosong selalu memenuhi tiga aksioma partisi atas $U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun tabel dengan baris = blok $\pi_1$ dan kolom = blok $\pi_2$; (2) Isi tiap sel dengan irisan $A_i \cap B_j$; (3) Coreti sel kosong $\emptyset$; (4) Kumpulkan seluruh sel tak kosong sebagai $\pi_1 \wedge \pi_2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3,4,5\}$, misalkan $\pi_1 = \{\{1,2,3\}, \{4,5\}\}$ dan $\pi_2 = \{\{1,4\}, \{2,3,5\}\}$. Irisan: $\{1\}, \{2,3\}, \{4\}, \{5\}$. Semuanya tak kosong, saling lepas, dan menutup $U$. <strong>Latihan:</strong> Tentukan $\pi_1 \wedge \pi_2$ untuk $U = \{a,b,c,d,e,f\}$ dengan $\pi_1 = \{\{a,b,c\}, \{d,e,f\}\}$ dan $\pi_2 = \{\{a,d\}, \{b,c\}, \{e,f\}\}$. <strong>Kunci:</strong> Irisan tak kosong: $\{a\}, \{b,c\}, \{d\}, \{e,f\}$. (Sel $\{a,b,c\} \cap \{e,f\} = \emptyset$ dan $\{d,e,f\} \cap \{b,c\} = \emptyset$ dibuang).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kisi lengkap (*lattice join* $\pi_1 \vee \pi_2$ sebagai *coarsest common coarsening*) tidak diperdalam. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4).</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung pembuatan tabel silang pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuang sel kosong $\emptyset$ dari daftar blok $\pi_1 \wedge \pi_2$.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa irisan kosong wajib dibuang dari hasil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akibat langsung bila sel irisan yang bernilai $\emptyset$ ikut dihitung sebagai blok partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan kapan sebuah sel irisan menjadi kosong dan mengapa pembuangannya menjaga validitas aksioma pertama.</p>
  <h4>Poin bahasan</h4><p>Sifat $\emptyset \notin \mathcal{P}$; pengaruh pada jumlah blok $|\pi_1 \wedge \pi_2| \le |\pi_1| \cdot |\pi_2|$; contoh dua blok yang sepenuhnya terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya blok dari $\pi_1 \wedge \pi_2$ selalu paling sedikit $\max(|\pi_1|, |\pi_2|)$ dan paling banyak $|\pi_1| \cdot |\pi_2|$. Selisihnya berasal dari pasangan blok yang irisannya kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung kapasitas maksimum tabel $|\pi_1| \times |\pi_2|$; (2) Identifikasi sel bernilai $\emptyset$; (3) Kurangkan banyaknya sel kosong dari $|\pi_1| \cdot |\pi_2|$ untuk mendapatkan $|\pi_1 \wedge \pi_2|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $\pi_1 = \{\{1,2\}, \{3,4\}\}$ dan $\pi_2 = \{\{1,2\}, \{3\}, \{4\}\}$: tabel berukuran $2 \times 3 = 6$ sel, tetapi 3 sel kosong, sehingga $|\pi_1 \wedge \pi_2| = 6 - 3 = 3$ blok (persis sama dengan $\pi_2$). <strong>Latihan:</strong> Bila $|\pi_1| = 3$, $|\pi_2| = 4$, dan terdapat 5 pasangan blok yang saling lepas, berapakah ukuran $|\pi_1 \wedge \pi_2|$? <strong>Kunci:</strong> Jumlah pasangan total $= 3 \times 4 = 12$. Buang 5 pasangan kosong, tersisa $|\pi_1 \wedge \pi_2| = 12 - 5 = 7$ blok.</p>
  <h4>Batas Cakupan</h4><p>Pada penyajian tabel silang statistik, sel kosong tetap ditulis `0`, tetapi secara himpunan ia bukan blok partisi. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip penolakan blok kosong sejak Bab 1 subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menulis $|\pi_1 \wedge \pi_2| = |\pi_1| \cdot |\pi_2|$ seolah-olah semua kombinasi kategori pasti memiliki anggota.</p>
  </details>
  <details>
  <summary><h3>C. Tabel silang (cross-tabulation) dua faktor sebagai partisi irisan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep teoritis $\pi_1 \wedge \pi_2$ dengan tabel kontingensi dua arah yang umum dalam statistika deskriptif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca total baris, total kolom, dan sel dalam dari tabel silang sebagai kardinalitas partisi asal dan partisi irisan.</p>
  <h4>Poin bahasan</h4><p>Baris = $\pi_1$, kolom = $\pi_2$, isi sel = $|A_i \cap B_j|$, *grand total* = $|U|$; syarat konsistensi jumlah margin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tabel silang dua partisi atas $N$ objek: jumlah tiap baris $i$ tepat sama dengan $|A_i|$, jumlah tiap kolom $j$ tepat sama dengan $|B_j|$, dan jumlah seluruh sel dalam tepat sama dengan $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan baik variabel baris maupun variabel kolom masing-masing merupakan partisi; (2) Isikan cacah objek $|A_i \cap B_j|$ di setiap sel dalam; (3) Hitung jumlah baris dan kolom; (4) Verifikasi total baris = total kolom = $N$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Survei 50 siswa menurut Tingkat (X: 28, XI: 22) dan Transportasi (Sepeda: 20, Jalan Kaki: 30). Bila sel (X, Sepeda)=12, maka (X, Jalan)=16, (XI, Sepeda)=8, (XI, Jalan)=14. Seluruh 4 sel dalam membentuk partisi 4 blok. <strong>Latihan:</strong> Pada tabel silang 100 karyawan, partisi Shift (Pagi: 60, Sore: 40) diiriskan dengan Departemen (Produksi: 70, Gudang: 30). Jika sel (Pagi, Produksi)=45, hitung tiga sel lainnya. <strong>Kunci:</strong> (Pagi, Gudang) $= 60-45 = 15$; (Sore, Produksi) $= 70-45 = 25$; (Sore, Gudang) $= 40-25 = 15$. Cek: $45+15+25+15 = 100$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji independensi chi-kuadrat atau koefisien kontingensi. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5). Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi pemaduan jadwal & keterampilan pada Bab 18 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Membangun tabel silang dari atribut multi-label sehingga jumlah sel dalam melebihi $N$.</p>
  </details>
  <details>
  <summary><h3>D. Batas bawah dan batas atas jumlah blok |π₁ ∧ π₂|</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan irisan bersama tidak menambah blok sama sekali (jika satu menghaluskan yang lain) dan kapan mencapai maksimum perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi rentang $\max(|\pi_1|, |\pi_2|) \le |\pi_1 \wedge \pi_2| \le \min(|U|, |\pi_1|\cdot|\pi_2|)$.</p>
  <h4>Poin bahasan</h4><p>Batas bawah tercapai bila salah satu menghaluskan yang lain; batas atas tidak pernah melampaui $|U|$ karena tiap blok tak kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua partisi $\pi_1, \pi_2$ atas $U$ berhingga: $\max(|\pi_1|, |\pi_2|) \le |\pi_1 \wedge \pi_2| \le \min(|U|, |\pi_1| \cdot |\pi_2|)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $|\pi_1|, |\pi_2|,$ dan $|U|$; (2) Ambil $\max(|\pi_1|, |\pi_2|)$ sebagai batas bawah; (3) Ambil nilai terkecil antara $|U|$ dan $|\pi_1| \cdot |\pi_2|$ sebagai batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $|U| = 10$, $|\pi_1| = 4$, dan $|\pi_2| = 3$: batas bawah $= 4$, dan batas atas $= \min(10, 12) = 10$ (mustahil ada 12 blok tak kosong pada 10 elemen!). <strong>Latihan:</strong> Tentukan batas bawah dan batas atas $|\pi_1 \wedge \pi_2|$ bila $|U| = 8$, $|\pi_1| = 3$, dan $|\pi_2| = 5$. <strong>Kunci:</strong> Batas bawah $= \max(3, 5) = 5$; batas atas $= \min(8, 15) = 8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspektasi jumlah blok untuk dua partisi acak. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan kardinalitas $|P| \le |U|$ dari Bab 4 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas $|U|$ sehingga menulis batas atas $15$ untuk semesta yang hanya berisi $8$ elemen.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi kelengkapan irisan bersama atas semesta U</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil $\pi_1 \wedge \pi_2$ tidak kehilangan satu elemen pun saat pembuangan sel kosong dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan cek cepat jumlah elemen dan kesesuaian terhadap partisi induk $\pi_1$ serta $\pi_2$.</p>
  <h4>Poin bahasan</h4><p>Cek $\sum_{C \in \pi_1 \wedge \pi_2} |C| = |U|$; cek bahwa setiap blok $\pi_1$ merupakan gabungan sel pada barisnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan bersama valid apabila tidak ada blok kosong, seluruh sel berpasangan saling lepas, dan jumlah seluruh kardinalitas sel sama persis dengan $|U|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa seluruh sel tersisa memiliki $|C| \ge 1$; (2) Jumlahkan seluruh $|C|$ dan bandingkan dengan $|U|$; (3) Pastikan gabungan tiap baris kembali menghasilkan blok $\pi_1$ asalnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari contoh subbab A ($\{1\}, \{2,3\}, \{4\}, \{5\}$): ukuran $1+2+1+1=5=|U|$. Gabungan baris 1 ($\{1\} \cup \{2,3\} = \{1,2,3\}$) dan baris 2 ($\{4\} \cup \{5\} = \{4,5\}$) cocok persis dengan $\pi_1$. <strong>Latihan:</strong> Seorang siswa mengklaim $\pi_1 \wedge \pi_2 = \{\{1,2\}, \{3\}\}$ untuk $\pi_1 = \{\{1,2\}, \{3,4\}\}$ dan $\pi_2 = \{\{1,3\}, \{2,4\}\}$. Tunjukkan mengapa klaim ini gagal. <strong>Kunci:</strong> Gagal di dua tempat: $\{1,2\}$ memotong dua blok berbeda di $\pi_2$ (bukan irisan), dan jumlah elemennya $2+1=3 \ne 4$ (elemen $4$ hilang).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok teoritis struktur partisi sebelum masuk ke bab kesalahan umum (Bab 12). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa untuk merancang tabel irisan jadwal piket di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin satu elemen dari blok $\pi_1$ sehingga elemen tersebut hilang dari irisan bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dalam Menyusun Partisi</h2></summary>
<p><strong>Catatan:</strong> Bab diagnostik ini menghimpun lima kesalahan paling sering dalam teori dan aplikasi partisi himpunan, lengkap dengan contoh penyangkal konkret dan langkah perbaikannya.</p>
  <details>
  <summary><h3>A. Memasukkan himpunan kosong ∅ ke dalam partisi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kebiasaan membiarkan kategori bernilai nol tetap terdaftar sebagai blok resmi dalam partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pelanggaran $\emptyset \notin \mathcal{P}$ dan memperbaikinya dengan membuang blok kosong tersebut.</p>
  <h4>Poin bahasan</h4><p>Perbedaan $\{\{1,2\}, \emptyset\}$ (bukan partisi) vs $\{\{1,2\}\}$ (partisi valid); dampak salah hitung nilai $S(n,k)$ bila blok kosong diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut definisi baku, setiap blok dalam partisi harus berisi minimal satu elemen ($\forall B \in \mathcal{P}, B \ne \emptyset$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa daftar blok untuk menemukan $\emptyset$ atau kelompok berukuran $0$; (2) Hapus blok tersebut dari koleksi $\mathcal{P}$; (3) Perbarui jumlah blok $k$ yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{a, b\}$, jika seseorang mendaftar $\{\{a,b\}, \emptyset\}$ sebagai partisi 2 blok, maka itu salah. Hapus $\emptyset$, tersisa partisi 1 blok $\{\{a,b\}\}$. <strong>Latihan:</strong> Mengapa mengizinkan himpunan kosong dalam partisi akan membuat banyaknya \"partisi\" suatu himpunan menjadi tak berhingga atau tidak unik? <strong>Kunci:</strong> Karena orang dapat menambahkan $\emptyset$ terus-menerus tanpa mengubah gabungan maupun irisan, merusak korespondensi unik dengan relasi ekuivalen dan definisi $S(n,k)$ serta $B_n$.</p>
  <h4>Batas Cakupan</h4><p>Tidak melarang tabel laporan bisnis menampilkan baris `0` selama tidak disebut blok partisi formal. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang aksioma pertama dari Bab 1 subbab A dan Bab 5 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menulis `S(3, 4) = 1` karena mengira boleh menambah satu blok kosong.</p>
  </details>
  <details>
  <summary><h3>B. Mengira ⋃Bᵢ = U sudah cukup tanpa menguji saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan menyamakan konsep penutup (*cover*) dengan partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi elemen tumpang tindih pada suatu penutup dan memperbaikinya agar menjadi partisi sejati.</p>
  <h4>Poin bahasan</h4><p>Gejala: elemen muncul lebih dari sekali; total $\sum |B_i| \gt |U|$; perbaikan dengan memindahkan elemen ganda ke tepat satu blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Menutup $U$ saja hanya menjamin setiap elemen tercover *minimal sekali*, sedangkan partisi menuntut *tepat sekali*.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan tabel frekuensi kemunculan (Bab 4 subbab F); (2) Tandai setiap elemen dengan frekuensi $\ge 2$; (3) Putuskan satu blok tujuan unik bagi elemen tersebut dan hapus dari blok lainnya; (4) Pastikan tak ada blok menjadi kosong.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Klaim \"Pembagian $\{1,2,3\}$ menjadi $\{1,2\}$ dan $\{2,3\}$ adalah partisi karena gabungannya $\{1,2,3\}$\" gagal karena $2$ muncul dua kali. Perbaikan: $\{\{1,2\}, \{3\}\}$ atau $\{\{1\}, \{2,3\}\}$. <strong>Latihan:</strong> Ubah koleksi $\{\{a,b,c\}, \{b,d\}, \{d,e\}\}$ pada $U = \{a,b,c,d,e\}$ menjadi satu partisi 3 blok valid dengan perubahan seminimal mungkin. <strong>Kunci:</strong> Hapus $b$ dari blok pertama dan $d$ dari blok ketiga: $\{\{a,c\}, \{b,d\}, \{e\}\}$. Seluruh blok tak kosong, saling lepas, dan menutup $U$.</p>
  <h4>Batas Cakupan</h4><p>Menekankan kembali pemisahan *cover* vs partisi dari Bab 5 subbab B. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Sangat relevan pada audit pembagian tim Bab 13 dan jadwal piket Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan \"Valid\" setelah melihat semua elemen $U$ muncul di dalam gabungan.</p>
  </details>
  <details>
  <summary><h3>C. Salah menempatkan titik batas interval (tumpang tindih atau celah)</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan klasik penulisan rentang `0–50, 50–100` dan `0–59, 60–100` pada data kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki kedua tipe kesalahan batas interval menggunakan notasi selang setengah terbuka.</p>
  <h4>Poin bahasan</h4><p>Kesalahan tumpang tindih (batas tertutup ganda `[a,b], [b,c]`); kesalahan celah (mengabaikan nilai desimal antara `59` dan `60`).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik potong $t$ antara dua interval berurutan harus dimiliki oleh *tepat satu* interval: masuk kanan ($[a, t)$ dan $[t, b]$) atau masuk kiri ($[a, t]$ dan $(t, b]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa pasangan ujung yang berdekatan di setiap transisi kelas; (2) Jika titik ujung sama tertutup di kedua sisi, buka salah satunya; (3) Jika ada celah untuk skor desimal (mis. $59{,}5$), perluas batas menjadi setengah terbuka $[0, 60)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rubrik usia `0–12, 12–18, 18+` membuat usia tepat `12` dan `18` ambigu. Perbaikan tegas: $[0, 12), [12, 18), [18, \infty)$. <strong>Latihan:</strong> Identifikasi cacat pada dua skema berikut untuk skor desimal di $[0, 100]$: (1) $[0, 70], [70, 100]$; (2) $[0, 69], [70, 100]$. <strong>Kunci:</strong> (1) Tumpang tindih di titik $70$; (2) Meninggalkan celah $(69, 70)$ sehingga skor seperti $69{,}5$ tidak masuk kategori mana pun.</p>
  <h4>Batas Cakupan</h4><p>Penerapan penuh pada penilaian huruf sudah dibahas di Bab 9 subbab B. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan operasional saat mengolah data nilai dan rentang skor Bab 17 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai desimal $69{,}5$ tidak pernah muncul padahal sistem ujian otomatis dapat menghasilkan pecahan.</p>
  </details>
  <details>
  <summary><h3>D. Menganggap A ∩ B ∩ C = ∅ menjamin saling lepas berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kembali perbedaan kuantitatif antara irisan tiga serentak kosong dan tiga irisan pasangan kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak argumen keliru tersebut secara cepat menggunakan contoh tiga himpunan.</p>
  <h4>Poin bahasan</h4><p>Kesalahan logis: $A \cap B \cap C = \emptyset \not\implies (A \cap B = \emptyset \land A \cap C = \emptyset \land B \cap C = \emptyset)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga blok saling lepas berpasangan menuntut ketiga irisan pasangan kosong. Irisan ketiganya kosong hanya melarang wilayah pusat $R_{111}$, bukan ketiga kelopak $R_{110}, R_{101}, R_{011}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek seluruh $\binom{3}{2} = 3$ irisan pasangan; (2) Bila ada satu saja yang tak kosong, hentikan dan tolak klaim saling lepas; (3) Gunakan contoh $\{1,2\}, \{2,3\}, \{1,3\}$ sebagai pengingat standar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga regu piket berisi $\{A, B\}$, $\{B, C\}$, dan $\{A, C\}$ tidak memiliki satu orang pun yang bertugas di ketiga regu sekaligus, tetapi <em>semua</em> orang bertugas dua kali sehingga gagal membentuk partisi. <strong>Latihan:</strong> Jika 3 himpunan memenuhi $A \cap B = \emptyset$ dan $B \cap C = \emptyset$, apakah itu sudah cukup menjamin ketiganya saling lepas berpasangan? <strong>Kunci:</strong> Belum cukup, karena pasangan $(A, C)$ belum diuji; bisa saja $A \cap C \ne \emptyset$ (mis. $A=\{1\}, B=\{2\}, C=\{1\}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci jumlah uji pasangan $\binom{k}{2}$ ada di Bab 4 subbab B. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian pada latihan pemeriksaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melupakan satu pasangan non-berurutan $(A, C)$ saat memeriksa daftar tiga blok.</p>
  </details>
  <details>
  <summary><h3>E. Mencampuradukkan partisi tak berlabel dan tim berlabel</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi salah hitung faktor $k!$ pada soal kombinatorika pembagian kelompok/tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dengan jernih apakah sebuah soal harus diselesaikan dengan $S(n,k)$, $k! \cdot S(n,k)$, atau $k^n$.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan 2×2: (Berlabel vs Tak berlabel) × (Boleh kosong vs Wajib tak kosong).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih antara pembagian ke $k$ blok berlabel tak kosong ($k! S(n,k)$) dan tak berlabel tak kosong ($S(n,k)$) selalu merupakan faktor permutasi label $k!$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek apakah label blok berbeda (mis. \"Meja 1, Meja 2\" atau \"Divisi Acara, Logistik\"); (2) Cek apakah blok kosong diizinkan; (3) Pilih rumus dari matriks: Tak berlabel/tak kosong $\to S(n,k)$; Berlabel/tak kosong $\to k!S(n,k)$; Berlabel/boleh kosong $\to k^n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagi 4 relawan ke 2 tim berbeda *Tim Medis* dan *Tim Logistik* (tiap tim minimal 1 orang): $2! \cdot S(4,2) = 2 \times 7 = 14$ cara, bukan $7$. <strong>Latihan:</strong> Dari 3 soal berikut, pasangkan dengan rumusnya ($S(4,2)$, $2!S(4,2)$, atau $2^4$): (1) bagi 4 bola berbeda ke 2 kotak identik tanpa kosong; (2) bagi 4 siswa ke Grup A dan B tanpa kosong; (3) bagi 4 surat ke 2 kotak pos berbeda (boleh kosong). <strong>Kunci:</strong> (1) $S(4,2) = 7$; (2) $2!S(4,2) = 14$; (3) $2^4 = 16$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus objek identik (*stars and bars* / partisi bilangan bulat $p(n)$). <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menutup bab kesalahan umum dan menjadi pengingat bagi Bab 13 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai $S(n,k)$ untuk semua soal pembagian kelompok tanpa membaca apakah kelompok tersebut diberi nama berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Partisi dalam Pengelompokan Tugas dan Tim</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan partisi pada penugasan proyek dan pembentukan tim: menyeimbangkan ukuran kelompok memakai pembagian Euclidean, memisahkan tanggung jawab tanpa tumpang tindih, dan mengaudit kapasitas.</p>
  <details>
  <summary><h3>A. Membagi n anggota ke k kelompok seimbang (floor dan ceiling)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran kelompok paling merata ketika $n$ tidak habis dibagi $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung berapa kelompok berukuran $\lfloor n/k \rfloor$ dan berapa berukuran $\lceil n/k \rceil$.</p>
  <h4>Poin bahasan</h4><p>Teorema pembagian $n = qk + r$ ($0 \le r \lt k$); hasil: $r$ kelompok berukuran $(q + 1)$ dan $(k - r)$ kelompok berukuran $q$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada partisi paling seimbang (*equitable partition*) dari $n$ elemen menjadi $k$ blok, selisih ukuran antara blok terbesar dan terkecil paling banyak $1$: $r$ blok berisi $q+1$ anggota dan $k-r$ blok berisi $q$ anggota.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi $n$ dengan $k$ untuk memperoleh hasil bagi bulat $q = \lfloor n/k \rfloor$ dan sisa $r = n \bmod k$; (2) Bentuk $r$ kelompok berukuran $q+1$; (3) Bentuk $k-r$ kelompok berukuran $q$; (4) Verifikasi: $r(q+1) + (k-r)q = qk + r = n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagi $n = 26$ siswa ke dalam $k = 4$ kelompok: $26 = 6(4) + 2$ ($q=6, r=2$). Maka terbentuk 2 kelompok berisi $7$ siswa dan 2 kelompok berisi $6$ siswa. Cek: $2(7) + 2(6) = 26$. <strong>Latihan:</strong> Tentukan komposisi ukuran kelompok paling seimbang saat membagi $35$ peserta menjadi $6$ tim. <strong>Kunci:</strong> $35 = 5(6) + 5$ ($q=5, r=5$). Maka terdapat $5$ tim berisi $6$ peserta dan $1$ tim berisi $5$ peserta. Cek: $5(6) + 1(5) = 35$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyeimbangan bobot keahlian atau skor kemampuan (*knapsack/bin-packing*). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada pembagian ruang kelas (Bab 17) dan jadwal piket (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh sisa $r$ ke satu kelompok saja (mis. $6, 6, 6, 8$) sehingga ketimpangan ukuran menjadi $2$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung pembagian tim berukuran sama (tak berlabel vs berlabel)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rumus pembagian $n$ anggota menjadi $k$ tim berukuran tetap $m$ ($n = km$) baik berlabel maupun tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak cara membentuk tim berukuran sama menggunakan multinomial dibagi $k!$ untuk tim tak berlabel.</p>
  <h4>Poin bahasan</h4><p>Tim berlabel: $\frac{n!}{(m!)^k}$; tim tak berlabel: $\frac{n!}{(m!)^k \cdot k!}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $n = km$ orang berbeda dibagi menjadi $k$ tim berukuran persis $m$: banyak cara untuk tim berlabel adalah $\binom{n}{m, m, \dots, m} = \frac{n!}{(m!)^k}$, dan untuk tim tak berlabel adalah $\frac{n!}{(m!)^k k!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan ukuran tiap blok tetap ($m_1, \dots, m_k$); (2) Hitung koefisien multinomial $\frac{n!}{m_1! m_2! \dots m_k!}$; (3) Bila ada $t$ blok berukuran sama yang tidak berlabel, bagi hasilnya dengan $t!$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagi 6 pemain menjadi 2 tim basket berisi 3 orang tanpa nama: $\frac{6!}{3!3!\cdot 2!} = \frac{720}{36 \cdot 2} = 10$ cara. Jika tim bernama *Tim Merah* dan *Tim Putih*: $\frac{6!}{3!3!} = 20$ cara. <strong>Latihan:</strong> Hitung banyak cara membagi $8$ siswa menjadi $2$ kelompok belajar berisi $4$ orang (1) tak berlabel dan (2) berlabel *Kelompok Pagi* dan *Kelompok Sore*. <strong>Kunci:</strong> (1) Tak berlabel: $\frac{8!}{4!4! \cdot 2!} = \frac{70}{2} = 35$ cara. (2) Berlabel: $\frac{8!}{4!4!} = 70$ cara.</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya berlaku untuk ukuran blok yang telah ditentukan sebelumnya, bukan seluruh partisi $S(n,k)$. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembedaan berlabel vs tak berlabel Bab 6 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $k!$ pada tim berukuran sama tak berlabel sehingga hasilnya menjadi dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan tanggung jawab tugas tanpa tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan struktur partisi pada pembagian paket kerja proyek agar setiap tugas memiliki tepat satu penanggung jawab (*single owner*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit daftar pembagian tugas agar bebas tugas ganda maupun tugas terlantar.</p>
  <h4>Poin bahasan</h4><p>Pemetaan paket kerja $U = \{t_1, \dots, t_n\}$ ke divisi $\{D_1, \dots, D_k\}$; prinsip *single accountability*; pencegahan celah kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian daftar tugas $U$ ke $k$ divisi membentuk partisi kerja bersih hanya bila setiap tugas tercantum di tepat satu divisi dan setiap divisi menerima minimal satu tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun seluruh daftar tugas proyek $U$; (2) Tetapkan tepat satu divisi pemilik untuk tiap tugas; (3) Jalankan audit frekuensi (Bab 4 subbab F) untuk mencari tugas tanpa pemilik ($f=0$) atau pemilik ganda ($f \ge 2$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada acara seminar ($6$ tugas: undangan, konsumsi, slide, moderator, absensi, dokumentasi): Acara = {slide, moderator}, Logistik = {konsumsi, absensi}, Humas = {undangan, dokumentasi}. Semua tugas terbagi rata tanpa bentrok. <strong>Latihan:</strong> Pada proyek berisi 5 tugas $\{t_1, t_2, t_3, t_4, t_5\}$ dengan pembagian $D_1 = \{t_1, t_2\}, D_2 = \{t_2, t_3, t_4\}$, sebutkan dua masalah partisi yang terjadi. <strong>Kunci:</strong> (1) Tugas $t_2$ dimiliki ganda oleh $D_1$ dan $D_2$ (gagal saling lepas); (2) Tugas $t_5$ tidak memiliki penanggung jawab (gagal menutup $U$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks manajemen RACI yang membedakan *Responsible* dan *Consulted*. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi organisasional langsung dari ketiga aksioma partisi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menaruh satu tugas penting di dua tim sekaligus dengan harapan lebih aman padahal justru memicu lempar tanggung jawab.</p>
  </details>
  <details>
  <summary><h3>D. Menangani anggota tersisa saat n tidak habis dibagi k</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan keputusan yang jelas bagi sisa anggota $r = n \bmod k$ agar tidak melanggar kesetaraan kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu dari tiga skema distribusi sisa ($r$ anggota) sesuai konteks ukuran ruang dan tugas.</p>
  <h4>Poin bahasan</h4><p>Tiga skema: (1) sebar rata (+1 ke $r$ blok pertama); (2) tambah satu kelompok baru jika $r \ge m_{\min}$; (3) jadikan koordinator/cadangan (*floaters*) di luar blok tetap sebagai blok terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Apa pun skema yang dipilih, anggota sisa wajib tetap tertampung dalam partisi akhir agar tidak melanggar syarat $\bigcup B_i = U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $q = \lfloor n/k \rfloor$ dan sisa $r = n \bmod k$; (2) Cek apakah ada batas kapasitas maksimum $C_{\max}$ tiap blok; (3) Jika $q + 1 \le C_{\max}$, sebar sisa ke $r$ kelompok; (4) Jika melanggar kapasitas, tambah 1 blok baru.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n = 21$ peserta dan ruang berkapasitas maksimum $5$ orang: jika dibagi $k=4$ ruang ($q=5, r=1$), menyebar sisa menghasilkan 1 ruang berisi 6 (melanggar batas 5!). Maka wajib memakai $k=5$ ruang (empat ruang isi 4, satu ruang isi 5). <strong>Latihan:</strong> Jika 29 siswa harus naik mobil berkapasitas maksimal 6 siswa per mobil, berapa jumlah mobil minimal yang membentuk partisi valid? <strong>Kunci:</strong> $\lceil 29/6 \rceil = 5$ mobil (mis. empat mobil isi 6, satu mobil isi 5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya transportasi atau penjadwalan rute. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Memperluas perhitungan *floor/ceiling* subbab A dengan kendala kapasitas maksimum.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah $\lfloor 29/6 \rfloor = 4$ mobil lalu meninggalkan 5 siswa tanpa kendaraan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi kapasitas minimum dan maksimum per kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menguji kelayakan partisi ketika setiap blok harus memenuhi rentang ukuran $m_{\min} \le |B_i| \le m_{\max}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu rencana partisi $k$ blok layak secara kapasitas menggunakan pertidaksamaan $k \cdot m_{\min} \le n \le k \cdot m_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu dan cukup kelayakan: $k \cdot m_{\min} \le n \le k \cdot m_{\max}$; kasus tanpa solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat partisi $n$ elemen ke dalam $k$ blok yang seluruhnya berukuran di $[m_{\min}, m_{\max}]$ jika dan hanya jika $k \cdot m_{\min} \le n \le k \cdot m_{\max}$ (dengan $m_{\min} \ge 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung batas bawah $L = k \cdot m_{\min}$ dan batas atas $H = k \cdot m_{\max}$; (2) Periksa apakah $L \le n \le H$; (3) Jika ya, konstruksi ukuran mulai dari semua $m_{\min}$ lalu distribusikan sisa $n - L$ ke blok-blok tanpa melewati $m_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagi $n = 25$ siswa ke $k = 5$ kelompok dengan syarat $4 \le |B_i| \le 6$: $L = 20 \le 25 \le 30 = H$ (layak, mis. $(5,5,5,5,5)$ atau $(6,6,5,4,4)$). <strong>Latihan:</strong> Apakah mungkin membagi $n = 22$ peserta ke dalam $k = 4$ kelompok jika setiap kelompok wajib berukuran minimal $4$ dan maksimal $5$ orang? <strong>Kunci:</strong> Tidak mungkin, karena batas atasnya $H = 4 \times 5 = 20 \lt 22$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman bilangan bulat (*integer linear programming*). <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kelayakan ukuran kelompok pada soal cerita Bab 17 subbab A dan D.</p>
  <h4>Kesalahan umum</h4><p>Mengecek kapasitas per kelompok satu arah saja (hanya batas maksimum) dan lupa memeriksa batas minimum.</p>
  </details>
  <details>
  <summary><h3>F. Audit kesetaraan beban kerja pada blok partisi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ukuran sederhana kesenjangan ukuran blok (rentang $\max - \min$) untuk mengevaluasi keadilan pembagian tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang selisih beban dan menyusun pertukaran elemen agar pembagian lebih adil.</p>
  <h4>Poin bahasan</h4><p>Rentang $\Delta = \max |B_i| - \min |B_i|$; kondisi optimal seimbang $\Delta \le 1$; operasi pemindahan 1 elemen dari blok terbesar ke terkecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu partisi berukuran $k$ blok disebut *seimbang* apabila $\Delta = \max_i |B_i| - \min_j |B_j| \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung ukuran tiap blok; (2) Hitung $\Delta = \max - \min$; (3) Jika $\Delta \ge 2$, pindahkan satu elemen dari blok terbesar ke blok terkecil; (4) Ulangi hingga $\Delta \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Partisi 4 blok berukuran $(9, 5, 4, 6)$ memiliki $\Delta = 9 - 4 = 5$. Pindahkan 2 elemen dari blok 9 ke blok 4, dan 1 ke blok 5: menjadi $(6, 6, 6, 6)$ dengan $\Delta = 0$. <strong>Latihan:</strong> Sebanyak 3 kelompok memiliki ukuran $(10, 7, 4)$. Berapa minimal pemindahan anggota antar-kelompok agar tercapai kondisi seimbang $\Delta = 0$? <strong>Kunci:</strong> Ukuran rata-rata $= 21/3 = 7$. Cukup pindahkan $3$ anggota dari kelompok $10$ langsung ke kelompok $4$, sehingga menjadi $(7, 7, 7)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur keseimbangan cacah anggota, bukan bobot jam kerja berbeda antar-anggota. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Dipakai pada langkah audit akhir jadwal piket di Bab 18 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan banyak pemindahan bolak-balik antar-kelompok sehingga menyia-nyiakan langkah redistribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terpandu Memeriksa Partisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji ketajaman diagnostik pembaca dalam memutuskan apakah suatu koleksi himpunan atau aturan pengelompokan merupakan partisi sah, sekaligus menyusun alasan penolakan yang tepat.</p>
  <details>
  <summary><h3>A. Latihan menguji tiga aksioma pada koleksi himpunan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan soal latihan campuran yang masing-masing gagal pada satu aksioma berbeda atau lolos ketiganya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan status partisi setiap koleksi dengan uji tiga syarat berurutan.</p>
  <h4>Poin bahasan</h4><p>Kasus lolos, kasus gagal $\emptyset$, kasus gagal saling lepas, dan kasus gagal menutup $U$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah koleksi $\mathcal{P}$ atas $U$ hanya berstatus *ya* (partisi) bila seluruh 3 aksioma bernilai benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji ada tidaknya $\emptyset$; (2) Uji keunikan elemen menggunakan tabel frekuensi (Bab 4 subbab F); (3) Uji apakah semua elemen $U$ muncul dan tidak ada elemen luar $U$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3,4,5\}$: koleksi $\{\{1,4\}, \{2,3\}, \{5\}\}$ lolos (partisi). Koleksi $\{\{1,4\}, \{2,3,5\}, \emptyset\}$ gagal di aksioma 1. <strong>Latihan:</strong> Tentukan status masing-masing terhadap $U = \{1,2,3,4,5,6\}$: (1) $\{\{1,6\}, \{2,5\}, \{3,4\}\}$; (2) $\{\{1,2\}, \{3,4\}, \{5\}\}$; (3) $\{\{1,2,3\}, \{3,4,5,6\}\}$. <strong>Kunci:</strong> (1) Partisi valid; (2) Bukan partisi (kurang elemen $6$); (3) Bukan partisi (elemen $3$ ganda).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan berhingga eksplisit; kasus aturan/interval dilatih pada subbab B dan C. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung protokol dari Bab 1, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis \"salah\" tanpa menyebutkan aksioma mana yang dilanggar.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menguji partisi pada rentang interval bilangan real</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menangkap celah titik maupun tumpang tindih batas pada interval garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan memperbaiki usulan partisi interval pada $\mathbb{R}$ maupun $[a, b]$.</p>
  <h4>Poin bahasan</h4><p>Interval setengah terbuka, terbuka penuh $(a, b)$, dan tertutup penuh $[a, b]$; pencarian titik uji di batas sambungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik sambungan $c$ antara dua interval bersebelahan wajib dimiliki oleh tepat satu dari kedua interval tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar seluruh titik batas sambungan; (2) Uji status keanggotaan titik $c$ pada interval kiri dan interval kanan; (3) Pastikan jumlah keanggotaan $= 1$ untuk setiap titik sambungan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Usulan $\{(-\infty, 0), (0, \infty)\}$ pada $\mathbb{R}$ gagal karena titik sambungan $0$ tidak ada di kedua interval (celah di $\{0\}$). <strong>Latihan:</strong> Uji apakah $\{[0, 5), [5, 10), (10, 15]\}$ membentuk partisi atas $[0, 15]$. <strong>Kunci:</strong> Tidak. Pada titik sambungan $10$, interval kedua terbuka di kanan ($10 \notin [5,10)$) dan interval ketiga terbuka di kiri ($10 \notin (10,15]$), sehingga elemen $10$ hilang.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan partisi Riemann atau ukuran himpunan tak terukur berada di luar cakupan. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 2.1–2.2. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Memperkuat penguasaan Bab 8 subbab E dan Bab 12 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan tanda kurung siku `[` dan kurung lengkung `(` saat membaca interval.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menguji partisi modulo dan sifat bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menguji keabsahan aturan pengelompokan bilangan berbasis sisa bagi, faktor, dan keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan elemen saksi apabila aturan klasifikasi bilangan gagal membentuk partisi.</p>
  <h4>Poin bahasan</h4><p>Pembagi $m$, kelipatan 2/3/4/5, bilangan prima/komposit/unit, serta bilangan kuadrat sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan klasifikasi bilangan membentuk partisi hanya bila setiap bilangan di $U$ memenuhi tepat satu definisi kategori.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji elemen kecil dan batas ($0, 1, 2, 4, 6, 12$); (2) Cek apakah ada elemen memenuhi dua definisi sekaligus (seperti KPK); (3) Cek apakah ada elemen tidak memenuhi definisi mana pun.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Aturan \"bilangan kelipatan 2\", \"bilangan kelipatan 3\", dan \"lainnya\" pada $\{1,\dots,10\}$ gagal karena $6$ memenuhi dua syarat pertama sekaligus. <strong>Latihan:</strong> Tentukan apakah tiga aturan berikut mempartisi $\mathbb{Z}^+$: (a) habis dibagi 2; (b) habis dibagi 3 tapi tidak habis dibagi 2; (c) tidak habis dibagi 2 maupun 3. <strong>Kunci:</strong> Ya, membentuk partisi! Ketiga syarat saling lepas (syarat (b) membuang kelipatan 6) dan seluruh $\mathbb{Z}^+$ tercakup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat aljabar teori bilangan lanjut. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 8 (§8.3).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan kembali materi Bab 8 subbab A–D.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyadari bahwa pembatasan \"tetapi tidak habis dibagi 2\" memang diperlukan agar kelipatan 6 tidak ganda.</p>
  </details>
  <details>
  <summary><h3>D. Latihan mendeteksi kesalahan tersembunyi pada klasifikasi siswa</h3></summary>
  <p><strong>Catatan:</strong> Menguji kasus dunia nyata di mana jumlah total tampak cocok dengan $N$, tetapi sebenarnya ada pembatalan elemen ganda dan hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi penyimpangan tersembunyi lewat audit baris daftar nama maupun pengecekan aturan definisi.</p>
  <h4>Poin bahasan</h4><p>Kasus total cocok tapi gagal saling lepas; kasus kategori bertumpuk; kasus siswa baru belum terdaftar.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat $\sum |B_i| = |U|$ adalah syarat *perlu*, bukan syarat *cukup*, untuk membuktikan sebuah koleksi merupakan partisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jangan puas hanya karena total $= N$; (2) Periksa definisi kategori apakah saling eksklusif; (3) Cari contoh seorang siswa yang berpotensi masuk dua blok atau tidak masuk satu pun.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kelas berjumlah $30$ siswa dibagi menjadi: \"Rumah dekat ($\le 2$ km): 18 siswa\" dan \"Naik angkot: 12 siswa\". Jumlahnya memang $30$, tetapi ini bukan partisi karena siswa bisa tinggal dekat *sekaligus* naik angkot! <strong>Latihan:</strong> Berikan alasan mengapa pengelompokan 40 siswa menjadi \"Pria: 20\", \"Perempuan: 18\", dan \"Siswa pindahan: 2\" gagal menjadi partisi meskipun $20+18+2=40$. <strong>Kunci:</strong> Karena \"siswa pindahan\" tidak saling eksklusif dengan jenis kelamin (pasti pria atau perempuan), sehingga terjadi tumpang tindih definisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit privasi data pendidikan. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kewaspadaan Bab 4 subbab E dengan data populasi Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan valid hanya karena penjumlahan baris tabel tepat sama dengan $N$.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun alasan penolakan berbasis elemen saksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan jawaban argumentatif singkat yang presisi saat menolak suatu klaim partisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kalimat penolakan standar satu kalimat yang menyebut aksioma gagal dan satu bukti konkret.</p>
  <h4>Poin bahasan</h4><p>Templat penolakan: (a) \"Bukan partisi karena memuat $\emptyset$\"; (b) \"Bukan partisi karena $x \in B_i \cap B_j$\"; (c) \"Bukan partisi karena $x \in U$ tidak berada di blok mana pun\".</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah sanggahan partisi dikatakan lengkap dan tak terbantahkan bila menyebut aksioma yang dilanggar dan menyertakan tepat satu elemen saksi terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih kegagalan paling jelas (urutan: $\emptyset$, ganda, hilang); (2) Tulis nama blok dan elemen saksinya; (3) Periksa ulang kebenaran keanggotaan saksi tersebut di soal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sanggahan kuat: \"Koleksi $\{\{1,2,3\}, \{3,4\}\}$ bukan partisi dari $\{1,2,3,4\}$ karena gagal syarat saling lepas: elemen $3$ berada di kedua blok sekaligus.\" <strong>Latihan:</strong> Tuliskan satu kalimat sanggahan berbasis elemen saksi untuk menolak $\{\{2,4\}, \{6,8\}, \emptyset\}$ sebagai partisi dari $\{2,4,6,8\}$. <strong>Kunci:</strong> \"Bukan partisi karena melanggar aksioma blok tak kosong: himpunan kosong $\emptyset$ termuat sebagai salah satu blok.\"</p>
  <h4>Batas Cakupan</h4><p>Menutup blok pemeriksaan sebelum masuk ke latihan penyusunan dan perhitungan di Bab 15. <strong>Sumber:</strong> Hammack (2018), Book of Proof, ed. ke-3.2, Bab 11 (§11.3–§11.4). Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip contoh tandingan pada Buku 17 dan Bab 4 subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menulis alasan kabur seperti \"kurang tepat\" atau \"terlalu besar\" tanpa menyebutkan elemen saksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terpandu Menyusun dan Menghitung Partisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan konstruktif: mendaftar seluruh partisi himpunan kecil ($B_3, B_4$), menghitung tabel Stirling, membuat penghalusan bertingkat, menyusun irisan dua faktor, dan memenuhi kuota kelompok.</p>
  <details>
  <summary><h3>A. Latihan mendaftar seluruh partisi dari himpunan 3 dan 4 elemen</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian enumerasi sistematis tanpa duplikat maupun partisi yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan seluruh $B_3 = 5$ dan $B_4 = 15$ partisi dengan mengelompokkannya menurut tipe ukuran blok.</p>
  <h4>Poin bahasan</h4><p>Tipe ukuran blok untuk $n=4$: $(4)$ sebanyak $1$, $(3,1)$ sebanyak $4$, $(2,2)$ sebanyak $3$, $(2,1,1)$ sebanyak $6$, $(1,1,1,1)$ sebanyak $1$. Total $= 15$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah partisi menurut tipe ukuran $(m_1, \dots, m_k)$ selalu sesuai jumlah total Stirling: $S(4,1)=1, S(4,2)=4+3=7, S(4,3)=6, S(4,4)=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kelompokkan berdasarkan jumlah blok $k = 1, \dots, n$; (2) Di dalam tiap $k$, pecah berdasarkan pola ukuran blok (partisi bilangan bulat); (3) Daftarkan tiap kombinasi secara leksikografis agar bebas duplikat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga partisi pola $(2,2)$ dari $\{1,2,3,4\}$ cukup ditetapkan dari pasangan elemen $1$: $\{\{1,2\},\{3,4\}\}$, $\{\{1,3\},\{2,4\}\}$, dan $\{\{1,4\},\{2,3\}\}$. <strong>Latihan:</strong> Daftarkan seluruh $S(4,3) = 6$ partisi dari $\{a, b, c, d\}$ menjadi tepat 3 blok (pola ukuran $(2,1,1)$). <strong>Kunci:</strong> Cukup pilih satu pasangan berukuran 2 ($\binom{4}{2} = 6$ cara): $\{\{a,b\},\{c\},\{d\}\}$, $\{\{a,c\},\{b\},\{d\}\}$, $\{\{a,d\},\{b\},\{c\}\}$, $\{\{b,c\},\{a\},\{d\}\}$, $\{\{b,d\},\{a\},\{c\}\}$, dan $\{\{c,d\},\{a\},\{b\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Enumerasi manual dibatasi hingga $n = 4$ (untuk $n = 5$ terdapat $52$ partisi sehingga lebih tepat dihitung secara rekurens). <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman konkret atas bilangan Bell $B_3$ dan $B_4$ dari Bab 6 subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pola $(2,2)$ sebanyak $\binom{4}{2} = 6$ karena lupa bahwa memilih $\{1,2\}$ sama saja dengan memilih $\{3,4\}$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung S(n, k) dan Bₙ lewat tabel rekurens</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat penguasaan relasi rekurens Stirling dan penjumlahan baris untuk mendapatkan bilangan Bell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $S(n,k)$ dan $B_n$ untuk $n$ hingga $7$ tanpa kesalahan hitung.</p>
  <h4>Poin bahasan</h4><p>Penerapan $S(n,k) = kS(n-1,k) + S(n-1,k-1)$ dan cek silang dengan segitiga Bell.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri $S(n,k)$ pada baris ke-$n$ hanya bergantung pada dua sel di baris ke-$(n-1)$, dan jumlah seluruh baris tepat sama dengan $B_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai dari baris $n=6$ yang sudah diketahui $(1, 31, 90, 65, 15, 1)$; (2) Hitung tiap sel $k=1\dots 7$; (3) Jumlahkan seluruh baris untuk $B_7$; (4) Cek apakah $S(7,2) = 2^6 - 1 = 63$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung sebagian baris $n=7$: $S(7,2) = 2(31)+1 = 63$ (cocok dengan $2^6-1$); $S(7,3) = 3(90)+31 = 301$; $S(7,4) = 4(65)+90 = 350$. <strong>Latihan:</strong> Lanjutkan sisa baris $n=7$: hitung $S(7,5), S(7,6), S(7,7)$ lalu tentukan nilai total $B_7$. <strong>Kunci:</strong> $S(7,5) = 5(15)+65 = 140$; $S(7,6) = 6(1)+15 = 21$; $S(7,7) = 1$; $S(7,1)=1$. Total $B_7 = 1+63+301+350+140+21+1 = 877$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komputasi bilangan Bell besar dengan modul pemrograman. <strong>Sumber:</strong> Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Mengonsolidasikan seluruh keterampilan kombinatorika Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor $(k-1)$ alih-alih $k$ saat mengalikan sel di atasnya.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menyusun penghalusan bertingkat dari satu partisi kasar</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembentukan rantai 3–4 partisi berurutan dari $\mathbf{0}$ ke $\mathbf{1}$ dengan aturan pemecahan satu blok per langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun rantai penghalusan sah dan memastikan setiap langkah benar-benar menambah minimal 1 blok.</p>
  <h4>Poin bahasan</h4><p>Rantai penghalusan maksimal pada $|U| = n$ memiliki panjang tepat $n$ partisi (jumlah blok bertambah 1 di tiap langkah: $1, 2, 3, \dots, n$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai penghalusan $\pi_1, \pi_2, \dots, \pi_m$ sah bila untuk setiap $j$, $\pi_{j+1}$ menghaluskan $\pi_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai dari partisi awal $\sigma$; (2) Pilih satu blok berukuran $\ge 2$ dan pecah menjadi 2 sub-blok tak kosong; (3) Ulangi langkah 2 sampai mencapai jumlah blok yang diminta atau partisi diskret.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $U = \{1,2,3,4\}$: $\{\{1,2,3,4\}\} \leftarrow \{\{1,2\},\{3,4\}\} \leftarrow \{\{1,2\},\{3\},\{4\}\} \leftarrow \{\{1\},\{2\},\{3\},\{4\}\}$. <strong>Latihan:</strong> Susun satu partisi 3 blok yang menghaluskan $\{\{1,2,3\}, \{4,5\}\}$ sekaligus dihaluskan oleh $\{\{1\},\{2\},\{3\},\{4\},\{5\}\}$. <strong>Kunci:</strong> Contoh sah: $\{\{1,2\}, \{3\}, \{4,5\}\}$ (atau $\{\{1,2,3\}, \{4\}, \{5\}\}$, atau $\{\{1\}, \{2,3\}, \{4,5\}\}$, atau $\{\{1,3\}, \{2\}, \{4,5\}\}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jumlah total rantai maksimal dalam kisi partisi. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung dari konsep Bab 10 subbab A–E.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan satu elemen antar-blok lama sambil memecah blok sehingga partisi baru tidak lagi menghaluskan partisi lama.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menyusun irisan dua partisi faktor (tabel silang)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keterampilan Bab 11 pada skenario pengelompokan dua atribut tunggal sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk tabel silang $2 \times 3$, membuang sel kosong, dan memverifikasi hasil $\pi_1 \wedge \pi_2$.</p>
  <h4>Poin bahasan</h4><p>Atribut baris dan kolom masing-masing berupa partisi; pengisian sel irisan; penghitungan $|\pi_1 \wedge \pi_2|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan dua partisi faktor atas $N$ siswa menghasilkan maksimal $|\pi_1| \cdot |\pi_2|$ blok aktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buat kisi baris $\pi_1$ dan kolom $\pi_2$; (2) Tempatkan setiap siswa ke tepat satu sel; (3) Buang sel bernilai $0$ saat menulis daftar blok formal; (4) Verifikasi total baris dan kolom.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1,2,3,4,5,6\}$, $\pi_1 = \{\{1,2,3\}, \{4,5,6\}\}$ dan $\pi_2 = \{\{1,4\}, \{2,5\}, \{3,6\}\}$ menghasilkan 6 blok tunggal $\{1\}, \{2\}, \{3\}, \{4\}, \{5\}, \{6\}$. <strong>Latihan:</strong> Hitung $\pi_1 \wedge \pi_2$ untuk $\pi_1 = \{\{1,2,3,4\}, \{5,6\}\}$ dan $\pi_2 = \{\{1,2,5\}, \{3,4,6\}\}$, lalu sebutkan apakah ada sel kosong. <strong>Kunci:</strong> Hasil: $\{\{1,2\}, \{3,4\}, \{5\}, \{6\}\}$ (4 blok). Tidak ada sel kosong karena $2 \times 2 = 4$ sel seluruhnya terisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel kontingensi tiga arah. <strong>Sumber:</strong> Ellerman (2010), The Logic of Partitions: Introduction to the Dual of the Logic of Subsets, PhilSci-Archive. Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung materi Bab 11 subbab A–C.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan satu elemen ke dua sel berbeda karena salah membaca batas kolom.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merancang partisi berbasis kuota kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menyusun partisi yang tidak hanya lolos tiga aksioma, tetapi juga memenuhi kendala kapasitas minimum dan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah kelompok dan pembagian ukuran blok yang memenuhi seluruh batasan soal.</p>
  <h4>Poin bahasan</h4><p>Kendala $m_{\min} \le |B_i| \le m_{\max}$; jumlah blok $k$ yang layak; distribusi seimbang $\Delta \le 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang nilai $k$ yang layak untuk $n$ elemen dengan kapasitas $[m_{\min}, m_{\max}]$ memenuhi $\lceil n / m_{\max} \rceil \le k \le \lfloor n / m_{\min} \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung $k_{\min} = \lceil n / m_{\max} \rceil$ dan $k_{\max} = \lfloor n / m_{\min} \rfloor$; (2) Pilih satu nilai $k$ dalam rentang tersebut; (3) Bagi $n$ ke $k$ blok secara seimbang (Bab 13 subbab A).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n = 28$ siswa dengan ukuran kelompok antara $4$ dan $6$ orang: $k_{\min} = \lceil 28/6 \rceil = 5$ dan $k_{\max} = \lfloor 28/4 \rfloor = 7$. Jadi $k$ boleh $5, 6,$ atau $7$. <strong>Latihan:</strong> Jika dipilih $k = 6$ pada contoh $n = 28$ di atas, tuliskan ukuran blok seimbang yang memenuhi $[4, 6]$. <strong>Kunci:</strong> $28 = 4(6) + 4$. Maka 4 kelompok berisi $5$ siswa dan 2 kelompok berisi $4$ siswa: $(5,5,5,5,4,4)$.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok latihan sebelum menghubungkan partisi ke diagram Venn di Bab 16. <strong>Sumber:</strong> Epp (2020), Discrete Mathematics with Applications, ed. ke-5, Bab 9 (§9.5). Rosen (2019), Discrete Mathematics and Its Applications, ed. ke-8, Bab 6.3–6.5.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 13 subbab A dan E ke dalam satu latihan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\lceil n/m_{\max} \rceil$ ke bawah sehingga ada kelompok yang kelebihan beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Partisi dan Diagram Venn</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan ketiga syarat partisi—tak kosong, saling lepas berpasangan, dan menutup semesta—ke dalam representasi visual diagram Venn. Pembaca dilatih membaca daerah terpisah, memverifikasi kekosongan irisan serta kelengkapan gabungan, dan mencatat struktur blok secara sistematis. Visualisasi diagram Venn secara umum dibahas pada Buku 21, sedangkan bab ini memfokuskan pemakaiannya khusus untuk memverifikasi keabsahan partisi.</p>
  <details>
  <summary><h3>A. Menggambar Bagian Terpisah dalam Diagram Venn</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara merepresentasikan partisi dua hingga beberapa blok sebagai daerah yang tidak bertumpang tindih di dalam kotak semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca mampu menggambar diagram Venn untuk suatu partisi $\mathcal{P} = \{B_1, B_2, \dots, B_k\}$ dari semesta $U$ dengan blok-blok terpisah tanpa ruang sisa di luar partisi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara diagram Venn umum yang beririsan dan diagram partisi yang membelah kotak semesta menjadi petak-petak terpisah; penempatan label elemen di tepat satu blok; representasi untuk $k=2$, $k=3$, dan $k=4$ blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam diagram partisi, semesta $U$ digambar sebagai persegi panjang penuh yang terbelah tepat menjadi $k$ wilayah interior tertutup yang saling asing $B_1, \dots, B_k$, dengan setiap wilayah memuat paling sedikit satu tanda elemen atau label kardinalitas $|B_i| \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar kotak semesta $U$. 2. Bagi kotak dengan garis pemisah tegas menjadi $k$ sel terpisah. 3. Pastikan tidak ada area arsir sisa di luar seluruh sel. 4. Tuliskan anggota masing-masing blok di dalam selnya atau cantumkan $|B_i|$ untuk himpunan besar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{1,2,3,4,5,6\}$ dan $\mathcal{P} = \{\{1,4\},\{2,5\},\{3,6\}\}$, kotak semesta dibagi tiga lajur vertikal berisi $\{1,4\}$, $\{2,5\}$, dan $\{3,6\}$ tanpa elemen di luar lajur. <strong>Latihan:</strong> Gambarkan tata letak partisi untuk $U = \{a,b,c,d,e\}$ dengan $\mathcal{P} = \{\{a,c\},\{b\},\{d,e\}\}$ dan tuliskan kardinalitas tiap daerah. <strong>Kunci:</strong> Kotak $U$ terbagi tiga sel terpisah: sel $B_1 = \{a,c\}$ ($|B_1|=2$), sel $B_2 = \{b\}$ ($|B_2|=1$), dan sel $B_3 = \{d,e\}$ ($|B_3|=2$); jumlah $2+1+2=5=|U|$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas representasi diagram untuk partisi; aljabar daerah beririsan umum dibahas pada Buku 21. <strong>Sumber:</strong> Hammack (2018), Bab 1 (§1.5); Rosen (2019), Bab 2.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi aksiomatik partisi pada Bab 1–5 dengan keterampilan pemeriksaan visual pada Subbab 16.B dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggambar lingkaran saling beririsan lalu membiarkan ruang di luar lingkaran tanpa mengisi atau menandainya sebagai blok tersendiri, sehingga tampak seolah ada anggota $U$ yang tertinggal.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa Daerah Irisan dan Daerah Sisa</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan visual menuntut verifikasi dua daerah rawan: daerah irisan antarblok yang harus kosong dan daerah luar gabungan blok yang juga harus kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi pelanggaran syarat saling lepas dan syarat penutupan semesta hanya dengan meninjau daerah irisan serta daerah komplemen gabungan pada diagram Venn.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tanda silang atau label nol pada daerah $B_i \cap B_j$ ($i \ne j$); pemeriksaan daerah $U \setminus \bigcup B_i$; pemeriksaan bahwa tidak ada sel blok yang kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu koleksi $\{B_1, \dots, B_k\}$ pada diagram Venn membentuk partisi jika dan hanya jika: (1) setiap daerah blok memiliki minimal satu anggota ($B_i \ne \emptyset$), (2) setiap daerah irisan berpasangan kosong ($B_i \cap B_j = \emptyset$ untuk $i \ne j$), dan (3) daerah di luar gabungan blok kosong ($U \setminus \bigcup_{i=1}^k B_i = \emptyset$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai setiap irisan dua atau lebih himpunan; pastikan bernilai $0$ atau kosong. 2. Tandai wilayah di luar seluruh himpunan dalam $U$; pastikan bernilai $0$ atau kosong. 3. Periksa setiap wilayah blok murni; pastikan bernilai $\ge 1$. 4. Hitung total anggota tercantum dan bandingkan dengan $|U|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Diagram tiga himpunan $A, B, C$ dalam $U$ ($|U|=20$) menunjukkan $|A \setminus (B\cup C)|=7$, $|B \setminus (A\cup C)|=6$, $|C \setminus (A\cup B)|=5$, semua irisan bernilai $0$, tetapi daerah luar berisi $2$. Karena daerah luar tidak kosong, $\{A,B,C\}$ bukan partisi. <strong>Latihan:</strong> Jika $|U|=15$, $|A|=6$, $|B|=5$, $|C|=5$, diketahui $|A\cap B|=1$, $|A\cap C|=|B\cap C|=0$, dan daerah luar kosong. Apakah $\{A,B,C\}$ partisi? <strong>Kunci:</strong> Bukan partisi. Karena $|A\cap B|=1 \ne 0$, syarat saling lepas berpasangan dilanggar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi daerah partisi; rumus cacah umum inklusi-eksklusi dibahas pada cabang Matematika Diskrit Buku 09. <strong>Sumber:</strong> Epp (2020), Bab 6 (§6.1); Rosen (2019), Bab 2.2.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 4 (saling lepas) dan Bab 5 (penutupan semesta) dalam bentuk uji visual cepat.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $|A|+|B|+|C|$ saja tanpa memeriksa daerah irisan dan daerah luar; misalnya $7+6+7=20$ bisa tetap gagal jika ada irisan sekaligus ada anggota di luar.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Terurai: Menerjemahkan Diagram ke Koleksi Blok</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan alur kerja utuh dari membaca sebuah diagram berlabel hingga menuliskan koleksi partisi resmi dan memverifikasi ketiga syaratnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca diagram Venn/kotak beranggota atau berkardinalitas dan menuliskan himpunan partisi $\mathcal{P}$ secara baku beserta alasan keabsahannya.</p>
  <h4>Poin bahasan</h4><p>Pembacaan elemen dari tiap daerah; penyatuan daftar anggota per blok; verifikasi ulang dengan aturan formal; penanganan diagram yang memuat daerah kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan diagram berpartisi atas semesta $U$, blok $B_i$ didefinisikan sebagai himpunan seluruh titik atau label yang berada di dalam batas wilayah ke-$i$, sedangkan $\mathcal{P} = \{B_i : B_i \ne \emptyset\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh anggota semesta $U$ dari seluruh wilayah diagram. 2. Kelompokkan anggota menurut wilayahnya menjadi $B_1, B_2, \dots, B_k$. 3. Uji apakah ada anggota yang tercantum di dua wilayah sekaligus. 4. Tulis $\mathcal{P}$ dan hitung $\sum |B_i| = |U|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Semesta huruf $U = \{p,q,r,s,t,u,v\}$ tampak terbagi menjadi tiga wilayah: $\{p,r,u\}$, $\{q,t\}$, dan $\{s,v\}$, tanpa elemen di batas atau di luar. Diperoleh $\mathcal{P} = \{\{p,r,u\},\{q,t\},\{s,v\}\}$ yang sah karena setiap blok tak kosong, irisan kosong, dan jumlah anggota $3+2+2=7=|U|$. <strong>Latihan:</strong> Sebuah diagram kotak semesta $U = \{10,20,30,40,50,60\}$ memuat empat petak: $\{10,30\}$, $\emptyset$, $\{20,50\}$, dan $\{40,60\}$. Apakah keempat petak tersebut membentuk partisi 4-blok? <strong>Kunci:</strong> Tidak. Petak kedua kosong ($\emptyset$), sehingga tidak sah sebagai blok partisi. Jika petak kosong dibuang, tiga petak sisanya membentuk partisi 3-blok $\{\{10,30\},\{20,50\},\{40,60\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi contoh pada partisi hingga yang mudah ditelusuri pada diagram. <strong>Sumber:</strong> Hammack (2018), Bab 1 (§1.5, §1.8); Epp (2020), Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi model jawaban bagi Subbab 16.D–16.F dan soal cerita pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan wilayah yang ditandai kosong ($\emptyset$) ke dalam daftar blok $\mathcal{P}$, atau mengabaikan anggota yang tertulis tepat di garis batas antarwilayah.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Keabsahan Partisi dari Bukti Visual</h3></summary>
  <p><strong>Catatan:</strong> Setelah daerah diperiksa, pembaca perlu merumuskan simpulan tertulis yang ringkas, tegas, dan langsung merujuk syarat mana yang terpenuhi atau gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis simpulan keputusan (sah atau tidak sah sebagai partisi) lengkap dengan bukti daerah spesifik pada diagram.</p>
  <h4>Poin bahasan</h4><p>Format simpulan tiga butir; menyebut syarat spesifik yang dilanggar saat keputusan negatif; membedakan perbaikan minimal (membuang blok kosong atau menggeser anggota ganda) agar menjadi partisi sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan keabsahan partisi menyatakan status boolean (merupakan partisi atau bukan partisi) disertai verifikasi eksplisit atas: (i) ketakkosongan semua blok, (ii) kekosongan setiap irisan $B_i \cap B_j$, dan (iii) kekosongan $U \setminus \bigcup B_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis status akhir di kalimat pertama. 2. Cantumkan bukti untuk syarat yang gagal (bila tidak sah) atau ringkasan ketiga syarat beserta cek $\sum |B_i| = |U|$ (bila sah). 3. Bila diminta, sarankan satu koreksi paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Simpulan contoh negatif: Koleksi $\{A,B,C\}$ bukan partisi dari $U$ karena daerah $A \cap C$ memuat elemen $x$ (melanggar syarat saling lepas), meskipun ketiga blok tak kosong dan seluruh anggota $U$ tercakup. <strong>Latihan:</strong> Diagram menunjukkan tiga blok tak kosong $P,Q,R$ dalam $U$ ($|U|=12$) dengan semua irisan kosong, $|P|=4$, $|Q|=3$, $|R|=3$, serta dua elemen $y,z$ di luar $P\cup Q\cup R$. Tulis simpulan keabsahan beserta koreksi minimalnya. <strong>Kunci:</strong> Bukan partisi karena daerah $U\setminus(P\cup Q\cup R)=\{y,z\}$ tidak kosong (melanggar syarat penutupan semesta). Koreksi minimal: tambahkan blok keempat $S=\{y,z\}$ sehingga menjadi partisi 4-blok.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penyimpulan berbasis bukti visual dan numerik sederhana, tanpa pembuktian formal aksioma teori himpunan lanjut. <strong>Sumber:</strong> Epp (2020), Bab 6 (§6.1); Rosen (2019), Bab 2.2.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin argumentasi matematis dari Bab 14–15 ke konteks visual.</p>
  <h4>Kesalahan umum</h4><p>Menulis simpulan kabur seperti 'kurang rapi' atau 'hampir partisi' tanpa menyebutkan syarat formal mana yang dilanggar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Memeriksa Syarat Partisi pada Diagram</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan latihan terarah untuk melatih ketelitian mata dan logika dalam menguji beberapa konfigurasi diagram sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi beberapa kasus diagram berkardinalitas atau beranggota dan mengklasifikasikan masing-masing sebagai partisi sah atau bukan partisi beserta alasannya.</p>
  <h4>Poin bahasan</h4><p>Kasus irisan tersembunyi; kasus blok kosong; kasus elemen tertinggal di luar kotak/lingkaran; kasus penumpukan label ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap soal menyajikan semesta $U$ dan keluarga himpunan $\mathcal{F}$ melalui deskripsi daerah Venn sehingga ketiga syarat uji ($B_i \ne \emptyset$, $B_i \cap B_j = \emptyset$, $\bigcup B_i = U$) harus diperiksa satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa jumlah anggota di setiap daerah murni dan irisan. 2. Pastikan tidak ada angka negatif atau elemen ganda. 3. Uji ketiga syarat dalam urutan tetap: tak kosong $\to$ saling lepas $\to$ menutup semesta. 4. Tulis alasan singkat per kasus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kasus uji: $U=\{1,2,3,4\}$, diagram membagi $U$ menjadi $B_1=\{1,2\}$, $B_2=\{3\}$, $B_3=\{4\}$ dengan semua irisan dan daerah luar kosong. Hasil: partisi sah 3-blok. <strong>Latihan:</strong> Uji tiga kasus pada $U=\{1,2,3,4,5\}$: (a) $\{1,2\},\{3,4\}$ dengan $5$ di luar; (b) $\{1,2,3\},\{3,4,5\}$ dengan irisan $\{3\}$; (c) $\{1,5\},\{2,3,4\}$ tanpa irisan dan tanpa sisa. <strong>Kunci:</strong> (a) Bukan partisi (melanggar penutupan karena $5$ tertinggal). (b) Bukan partisi (melanggar saling lepas karena $3$ di dua blok). (c) Partisi sah 2-blok.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan verifikasi partisi melalui diagram; tidak mencakup perhitungan peluang bersyarat pada diagram Venn (Probabilitas Buku 03). <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.3); Epp (2020), Bab 6 (§6.1).</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jembatan evaluasi sebelum pencatatan terstruktur pada Subbab 16.F dan soal cerita Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa setelah menemukan satu syarat terpenuhi (misalnya sudah melihat irisan kosong lalu langsung menyimpulkan sah tanpa memeriksa daerah luar).</p>
  </details>
  <details>
  <summary><h3>F. Mencatat Bagian yang Terbentuk Secara Sistematis</h3></summary>
  <p><strong>Catatan:</strong> Temuan visual dari diagram perlu disalin ke format catatan tabel atau daftar kanonik agar mudah diperiksa ulang, dibagikan, atau dibandingkan dengan partisi lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan hasil pembacaan diagram menjadi daftar blok kanonik, kardinalitas per blok, dan ringkasan pemeriksaan syarat yang bebas ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Pengurutan anggota dalam tiap blok dan pengurutan blok menurut anggota terkecil (bentuk kanonik); pencatatan kolom $|B_i|$ dan proporsi; pengecekan integritas total $\sum |B_i| = |U|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi kanonik partisi $\mathcal{P}$ atas himpunan terurut menuliskan setiap blok dengan anggota terurut naik dan mengurutkan blok-bloknya berdasarkan elemen terkecil masing-masing blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Salin seluruh elemen tiap daerah diagram. 2. Urutkan elemen di dalam setiap blok. 3. Urutkan blok berdasarkan elemen terkecil. 4. Buat tabel ringkas (Nomor Blok, Anggota, $|B_i|$) dan tutup dengan baris Total $= |U|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari diagram $U=\{1,2,3,4,5,6\}$ dengan blok terbaca acak $\{6,2\}$, $\{4\}$, $\{5,1,3\}$, pencatatan kanoniknya adalah $\{\{1,3,5\},\{2,6\},\{4\}\}$ dengan kardinalitas $(3,2,1)$ dan total $6$. <strong>Latihan:</strong> Ubah pembacaan diagram acak $\{d,b\},\{e\},\{c,a,f\}$ pada $U=\{a,b,c,d,e,f\}$ ke dalam bentuk kanonik beserta pemeriksaan jumlah anggota. <strong>Kunci:</strong> Bentuk kanonik: $\{\{a,c,f\},\{b,d\},\{e\}\}$ dengan kardinalitas $(3,2,1)$ dan total $3+2+1=6=|U|$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pencatatan manual dan tabel sederhana; struktur data disjoint-set komputer dibahas di cabang Ilmu Komputer. <strong>Sumber:</strong> Rosen (2019), Bab 6.3, Bab 9.5; Hammack (2018), Bab 1 (§1.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan hasil untuk Subbab 17.E dan kajian kasus piket Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua partisi $\{\{2,1\},\{3\}\}$ dan $\{\{3\},\{1,2\}\}$ sebagai berbeda karena lupa bahwa himpunan tidak memedulikan urutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal Cerita Pembagian Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep partisi himpunan pada soal cerita pembagian kelompok sehari-hari: pembagian peserta kegiatan, pengelompokan buku, hingga alokasi ruang ujian. Fokus utama adalah menerjemahkan kalimat berbahasa alami menjadi aturan semesta, batas ukuran blok, dan syarat tak kosong/saling lepas/menutup semesta.</p>
  <details>
  <summary><h3>A. Membaca Aturan Pembagian dari Soal Cerita</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pada soal cerita partisi paling sering bermula dari salah menafsirkan siapa semestanya dan apakah setiap objek wajib masuk tepat satu kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstraksi semesta $U$, banyak blok $k$ (jika ditentukan), syarat ukuran blok, dan kendala khusus (seperti pasangan yang tidak boleh satu kelompok) dari teks soal cerita.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kata kunci 'semua tanpa terkecuali' (penutupan semesta), 'tidak boleh merangkap' (saling lepas), 'minimal satu orang' (tak kosong), serta kendala larangan gabung atau wajib gabung.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi soal cerita partisi dinyatakan sebagai tupel $(U, k, C)$ dengan $U$ semesta objek/peserta, $k$ jumlah kelompok (bila tetap), dan $C$ himpunan kendala tambahan atas blok $B_1, \dots, B_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Garis bawahi seluruh objek yang dibagi untuk menetapkan $U$ dan $|U|$. 2. Catat apakah setiap objek harus masuk tepat satu kelompok. 3. Daftar seluruh syarat ukuran (mis. tiap kelompok minimal $2$ orang) dan kendala relasional. 4. Cek apakah kendala konsisten (mis. $k \cdot m_{\min} \le |U|$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Soal: 'Sebanyak 9 siswa dibagi menjadi 3 kelompok belajar tanpa ada yang merangkap dan tanpa ada yang tidak kebagian kelompok. Setiap kelompok minimal 2 siswa, dan Ani serta Budi tidak boleh sekelompok.' Diekstraksi: $|U|=9$, $k=3$, $|B_i| \ge 2$, serta Ani dan Budi berada di blok berbeda. <strong>Latihan:</strong> Dari kalimat: '8 buku berbeda diletakkan ke 3 kotak tak berlabel tanpa kotak kosong, dengan buku A dan B harus satu kotak', tuliskan spesifikasi $(U, k, C)$. <strong>Kunci:</strong> $|U|=8$ buku berbeda, $k=3$ blok tak berlabel (partisi), $C$: $|B_i| \ge 1$ untuk semua $i$ serta $A$ dan $B$ berada dalam blok yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan soal cerita sebagai partisi; perhitungan peluang penempatan acak dibahas pada cabang Probabilitas Buku 03. <strong>Sumber:</strong> Epp (2020), Bab 9 (§9.5); Rosen (2019), Bab 6.3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan aplikasi tim pada Bab 13 dan menyiapkan input bagi Subbab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap '3 kotak' selalu berlabel berbeda sehingga menghitung permutasi blok, padahal soal meminta pembagian kelompok tak berlabel.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Partisi Sesuai Kendala Soal</h3></summary>
  <p><strong>Catatan:</strong> Setelah aturan diekstraksi, pembaca menyusun satu atau seluruh partisi yang memenuhi kendala soal dengan pola yang sistematis agar tidak ada kasus yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun susunan partisi valid yang memenuhi seluruh kendala ukuran serta kendala wajib-gabung atau larangan-gabung.</p>
  <h4>Poin bahasan</h4><p>Menempatkan elemen berkendala lebih dahulu; menyusun pola ukuran blok (komposisi bilangan bulat tak terurut); menguji konsistensi dengan total $|U|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola ukuran blok (tipe partisi) adalah multihimpunan ukuran $\{|B_1|, |B_2|, \dots, |B_k|\}$ yang jumlahnya sama dengan $|U|$ dan tiap nilainya $\ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan seluruh pola ukuran yang memenuhi batas minimal/maksimal dan jumlahnya $|U|$. 2. Tempatkan elemen yang terikat kendala wajib-gabung sebagai satu paket, atau pisahkan elemen larangan-gabung ke blok berbeda. 3. Isi sisa slot dengan anggota yang belum ditempatkan. 4. Catat kandidat partisi yang terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $|U|=6$, $k=2$, tiap kelompok minimal $2$ siswa, dan $A,B$ harus dipisah: pola ukuran yang mungkin adalah $(4,2)$ dan $(3,3)$. Salah satu partisi valid berpola $(3,3)$ adalah $\{\{A,C,D\},\{B,E,F\}\}$. <strong>Latihan:</strong> Susun satu partisi valid untuk $U=\{A,B,C,D,E,F,G\}$ menjadi $k=3$ kelompok dengan tiap kelompok minimal $2$ anggota, serta $A$ dan $B$ wajib satu kelompok. <strong>Kunci:</strong> Pola ukuran yang memenuhi $k=3$, $|B_i|\ge 2$, jumlah $7$ adalah $(3,2,2)$. Contoh partisi valid: $\{\{A,B,C\},\{D,E\},\{F,G\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada konstruksi manual ukuran kecil dan pola ukuran sederhana; optimasi penjadwalan lanjut dibahas pada cabang Riset Operasi. <strong>Sumber:</strong> Epp (2020), Bab 9 (§9.5); Rosen (2019), Bab 6.5.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan Stirling pada Bab 6 dengan penyusunan konkret yang dibatasi kendala.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan tipe ukuran yang valid dan malah menempatkan sisa anggota secara sembarangan sehingga muncul blok berukuran $1$ yang melanggar batas minimal.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Syarat Partisi dan Kendala Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Sebuah pembagian kelompok bisa lolos semua syarat kendala soal cerita tetapi gagal sebagai partisi, atau sebaliknya memenuhi definisi partisi tetapi melanggar larangan gabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan daftar periksa dua lapis: lapis definisi partisi dan lapis kendala cerita.</p>
  <h4>Poin bahasan</h4><p>Lapis 1 (definisi partisi): tak kosong, saling lepas berpasangan, menutup semesta. Lapis 2 (kendala cerita): batas ukuran blok, syarat wajib-gabung, syarat larangan-gabung, dan tidak menghitung duplikasi akibat urutan blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu kandidat $\mathcal{P}$ dinyatakan valid penuh jika $\mathcal{P}$ adalah partisi atas $U$ sekaligus memenuhi seluruh predikat kendala $c \in C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek $|B_i| \ge 1$ dan batas ukuran soal. 2. Cek setiap elemen $x \in U$ muncul tepat sekali (mencegah anggota hilang atau merangkap). 3. Cek tiap pasangan wajib-gabung berada di blok yang sama. 4. Cek tiap pasangan larangan-gabung berada di blok berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada kasus 9 siswa ($k=3$, $|B_i|\ge 2$, Ani dan Budi pisah), kandidat $\{\{\text{Ani},\text{Citra},\text{Dina}\},\{\text{Budi},\text{Eka},\text{Citra}\},\{\text{Fani},\text{Gita},\text{Hani},\text{Irwan}\}\}$ gagal pada Lapis 1 karena Citra merangkap di dua kelompok (dan total muncul 10 nama). <strong>Latihan:</strong> Uji kandidat $\{\{A,C\},\{B,D\},\{E,F,G\}\}$ terhadap syarat: $U=\{A,B,C,D,E,F,G\}$, $k=3$, $|B_i|\ge 2$, dan $A,C$ tidak boleh sekelompok. <strong>Kunci:</strong> Lapis 1 (partisi): LULUS (semua blok tak kosong, tak ada rangkap, menutup seluruh 7 elemen). Lapis 2 (kendala): GAGAL karena $A$ dan $C$ justru berada di blok yang sama.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi manual berbasis himpunan hingga; verifikasi algoritmik skala besar berada di luar cakupan buku ini. <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.3); Epp (2020), Bab 8 (§8.3).</p>
  <h4>Keterkaitan</h4><p>Memperluas daftar periksa Bab 14 dengan lapis kendala cerita dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah kendala 'jangan gabung' terpenuhi sambil melewatkan fakta bahwa ada satu peserta yang tidak tertulis di kelompok mana pun.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Jawaban Soal Cerita secara Utuh</h3></summary>
  <p><strong>Catatan:</strong> Jawaban akhir soal cerita harus menjawab pertanyaan secara tepat—apakah yang diminta satu contoh partisi, banyak cara mempartisi, atau pembuktian bahwa pembagian tidak mungkin dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kesimpulan yang selaras dengan jenis pertanyaan soal cerita serta menyertakan justifikasi kuantitatif singkat.</p>
  <h4>Poin bahasan</h4><p>Tiga bentuk kesimpulan: (1) menyajikan partisi sah (soal konstruksi), (2) menyatakan jumlah cara/banyak partisi (soal pencacahan berbasis Stirling/Bell), (3) membuktikan ketidakmungkinan dengan argumen ukuran/kontradiksi (soal eksistensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika himpunan solusi $\mathcal{S} = \emptyset$ akibat kendala yang saling bertentangan (misalnya $k \cdot m_{\min} \gt |U|$), maka kesimpulan yang benar adalah tidak ada partisi yang memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca ulang kalimat tanya akhir soal. 2. Pilih bentuk kesimpulan yang sesuai (konstruksi/cacah/eksistensi). 3. Sertakan bukti ringkas (daftar blok atau rumus $S(n,k)$). 4. Pastikan satuan dan istilah sesuai konteks cerita.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika diminta membagi $7$ siswa ke dalam $4$ kelompok dengan tiap kelompok minimal $2$ siswa, kesimpulannya: tidak mungkin, karena jumlah minimal anggota yang dibutuhkan adalah $4 \times 2 = 8 \gt 7$. <strong>Latihan:</strong> Berapa banyak cara membagi $4$ siswa berbeda menjadi tepat $2$ kelompok belajar tak berlabel tanpa kelompok kosong? Tuliskan kesimpulan lengkapnya. <strong>Kunci:</strong> Banyak cara adalah $S(4,2) = 7$ cara partisi, karena kelompok tak berlabel dan setiap kelompok wajib berisi minimal $1$ siswa.</p>
  <h4>Batas Cakupan</h4><p>Pencacahan terbatas pada rumus $S(n,k)$ dan $B_n$ dasar (Bab 6); teknik pencacahan lanjut seperti fungsi pembangkit menjadi milik cabang Matematika Diskrit. <strong>Sumber:</strong> Rosen (2019), Bab 6.5; Epp (2020), Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 (Stirling dan Bell) serta Bab 15 ke penutup soal cerita.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka $2^4 - 2 = 14$ (kelompok berlabel berbeda) padahal soal menyebut kelompok tak berlabel sehingga seharusnya dibagi $2! = 2$ menjadi $7$.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Bagian yang Terbentuk dari Solusi</h3></summary>
  <p><strong>Catatan:</strong> Pencatatan hasil soal cerita dalam bentuk tabel ringkas memudahkan verifikasi oleh guru, pengawas kegiatan, atau anggota tim yang terlibat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan hasil partisi soal cerita dalam format tabel kelompok bernomor sementara beserta kolom anggota, jumlah anggota, dan tanda lulus kendala.</p>
  <h4>Poin bahasan</h4><p>Header tabel seragam; bentuk kanonik nama anggota (alfabetis); kolom verifikasi kendala; catatan total akhir yang cocok dengan $|U|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel dokumentasi partisi memuat $k$ baris (satu per blok $B_i$) dengan invariant $\sum_{i=1}^k |B_i| = |U|$ dan status seluruh kendala bernilai terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri label sementara Kelompok 1 s.d. Kelompok $k$ untuk kemudahan baca (sambil menegaskan label bukan pembeda partisi). 2. Isi daftar anggota urut alfabetis. 3. Tuliskan $|B_i|$ tiap baris dan jumlahkan di baris bawah. 4. Centang kendala khusus per baris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hasil pembagian 6 siswa $\{$Ayu, Beni, Cici, Doni, Eka, Feri$\}$ ke 2 tim seimbang dicatat sebagai: Kelompok 1 = $\{$Ayu, Cici, Eka$\}$ ($3$), Kelompok 2 = $\{$Beni, Doni, Feri$\}$ ($3$); Total = $6$ (sesuai $|U|$). <strong>Latihan:</strong> Catat partisi $\{\{$Budi, Dina$\},\{$Alya, Citra, Eko$\}\}$ dalam tabel rapi beserta cek jumlah anggota. <strong>Kunci:</strong> Baris 1: $\{$Alya, Citra, Eko$\}$ ($|B_1|=3$); Baris 2: $\{$Budi, Dina$\}$ ($|B_2|=2$); Total: $3+2=5$ anggota unik.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan manual/tabel ringkas; tidak membahas manajemen basis data atau format JSON/SQL. <strong>Sumber:</strong> Hammack (2018), Bab 1 (§1.1); Rosen (2019), Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menjadi format pelaporan langsung untuk kajian kasus jadwal piket pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa menegaskan apakah label kelompok hanya alat bantu baca atau memang membedakan solusi ketika menghitung banyak cara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Pembagian Jadwal Piket</h2></summary>
<p><strong>Catatan:</strong> Sebagai bab penutup buku, kajian kasus ini menerapkan seluruh konsep partisi himpunan pada satu masalah nyata yang akrab: membagi hari-hari aktif sekolah atau kerja ke dalam kelompok jadwal piket. Setiap hari kerja harus tertangani tepat oleh satu regu tanpa hari yang kosong atau tumpang tindih.</p>
  <details>
  <summary><h3>A. Membaca Kebutuhan Jadwal Piket</h3></summary>
  <p><strong>Catatan:</strong> Tahap awal kajian kasus adalah memetakan semesta hari piket dan jumlah regu petugas yang tersedia beserta aturan operasionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan semesta hari piket $U$, banyaknya regu $k$, aturan apakah satu hari hanya dipegang satu regu, serta batas beban hari per regu.</p>
  <h4>Poin bahasan</h4><p>Definisi semesta $U$ (mis. 5 hari kerja, 6 hari sekolah, atau 7 hari seminggu); jumlah regu $k$; aturan keadilan beban ($\lfloor |U|/k \rfloor$ atau $\lceil |U|/k \rceil$ hari per regu); kendala ketersediaan hari tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah jadwal piket sebagai partisi memiliki semesta $U = \{h_1, h_2, \dots, h_n\}$ berupa himpunan hari unik yang harus dipartisi menjadi $k$ blok jadwal $J_1, \dots, J_k$ dengan $J_i \ne \emptyset$, $J_i \cap J_j = \emptyset$ ($i \ne j$), dan $\bigcup_{i=1}^k J_i = U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh hari layanan menjadi himpunan $U$. 2. Tetapkan jumlah regu aktif $k$ ($1 \le k \le |U|$). 3. Hitung rentang beban merata: minimal $\lfloor n/k \rfloor$ hari dan maksimal $\lceil n/k \rceil$ hari per regu. 4. Catat hari terlarang atau hari wajib untuk regu tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sebuah perpustakaan buka $6$ hari (Senin–Sabtu) dan memiliki $3$ regu piket. Karena $6/3 = 2$, partisi seimbang mensyaratkan setiap regu memegang tepat $2$ hari, tanpa hari kosong dan tanpa dua regu bentrok di hari yang sama. <strong>Latihan:</strong> Sebuah laboratorium beroperasi $5$ hari (Senin–Jumat) dan dilayani oleh $2$ regu piket. Tentukan $|U|$, $k$, serta beban hari merata untuk tiap regu. <strong>Kunci:</strong> $|U|=5$, $k=2$. Karena $\lfloor 5/2 \rfloor = 2$ dan $\lceil 5/2 \rceil = 3$, satu regu memegang $3$ hari dan satu regu memegang $2$ hari.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembagian himpunan hari (setiap hari tepat satu regu); penjadwalan sif ganda beririsan atau rotasi antarpekan dibahas dalam mata kuliah penjadwalan operasional. <strong>Sumber:</strong> Epp (2020), Bab 8 (§8.3); Rosen (2019), Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan Bab 13 dan Subbab 17.A ke kasus operasional spesifik.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan semesta hari ($U$) dengan semesta orang petugas, padahal jika satu hari tepat dipegang satu regu maka yang dipartisi adalah himpunan hari kerja.</p>
  </details>
  <details>
  <summary><h3>B. Membagi Hari Piket ke dalam Blok Regu</h3></summary>
  <p><strong>Catatan:</strong> Pada tahap ini hari-hari dalam semesta dialokasikan ke dalam blok-blok regu sehingga menghasilkan kandidat partisi jadwal yang adil dan realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pembagian hari piket yang memenuhi seluruh kendala operasional sekaligus membentuk partisi sah atas $U$.</p>
  <h4>Poin bahasan</h4><p>Alokasi hari dengan beban seimbang; pemisahan hari puncak (mis. Senin dan Jumat); alternatif jadwal bila ada regu yang berhalangan pada hari tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasi hari membentuk partisi adil (equitable partition) apabila selisih ukuran antara dua blok mana pun paling banyak $1$, yakni $||J_i| - |J_j|| \le 1$ untuk semua $1 \le i, j \le k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah blok berukuran $\lceil n/k \rceil$ (sebanyak $r = n \bmod k$) dan blok berukuran $\lfloor n/k \rfloor$ (sebanyak $k - r$). 2. Tetapkan hari yang memiliki kendala tetap lebih dulu. 3. Sebar sisa hari secara merata agar hari berurutan tidak menumpuk bila diinginkan jeda. 4. Tulis koleksi partisi $\mathcal{P} = \{J_1, \dots, J_k\}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $U = \{\text{Sen},\text{Sel},\text{Rab},\text{Kam},\text{Jum},\text{Sab}\}$ dan $k=3$ regu dengan jeda antarhari: $\mathcal{P} = \{\{\text{Sen},\text{Kam}\},\{\text{Sel},\text{Jum}\},\{\text{Rab},\text{Sab}\}\}$. <strong>Latihan:</strong> Susun satu partisi adil untuk $U = \{\text{Sen},\text{Sel},\text{Rab},\text{Kam},\text{Jum}\}$ menjadi $k=3$ regu dengan syarat tidak ada regu yang bertugas dua hari berturut-turut bila memungkinkan. <strong>Kunci:</strong> Karena $5 = 2+2+1$, satu contoh partisi adil tanpa hari berurutan adalah $\{\{\text{Sen},\text{Rab}\},\{\text{Sel},\text{Jum}\},\{\text{Kam}\}\}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada satu siklus pekan tunggal tanpa algoritma optimasi bobot biaya. <strong>Sumber:</strong> Rosen (2019), Bab 6.5, Bab 9.5; Epp (2020), Bab 9 (§9.5).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan konstruksi Subbab 17.B dan pola ukuran bilangan bulat pada kasus piket nyata.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan hari yang sama di dua blok sekaligus agar terlihat merata (mis. sama-sama $3$ hari untuk $n=5, k=2$), yang justru merusak syarat saling lepas.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Jumlah Hari dan Beban Kerja</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan aritmetika cepat memastikan tidak ada hari yang terlewat atau dihitung ganda serta beban kerja tiap regu sesuai rencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kesamaan $\sum_{i=1}^k |J_i| = |U|$ sekaligus memeriksa apakah distribusi $|J_i|$ memenuhi batas keadilan dan batas minimum $|J_i| \ge 1$.</p>
  <h4>Poin bahasan</h4><p>Uji penjumlahan kardinalitas; uji batas bawah tak kosong; uji selisih beban maksimum-minimum; pengecekan ulang jika terjadi revisi hari libur.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh blok saling lepas berpasangan, maka $|\bigcup_{i=1}^k J_i| = \sum_{i=1}^k |J_i|$. Persamaan $\sum |J_i| = |U|$ perlu disertai bukti tak ada irisan agar sah menjadi uji penutupan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $|J_i|$ untuk setiap regu. 2. Jumlahkan $\sum |J_i|$ dan bandingkan dengan $|U|$. 3. Periksa $\min |J_i| \ge 1$. 4. Hitung selisih $\max |J_i| - \min |J_i|$ untuk mengecek keadilan beban.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada jadwal $6$ hari dengan blok $\{\text{Sen},\text{Kam}\}$, $\{\text{Sel},\text{Jum}\}$, $\{\text{Rab},\text{Sab}\}$: jumlah $|J_1|+|J_2|+|J_3|=2+2+2=6=|U|$, $\min=2\ge 1$, dan selisih beban $2-2=0$ (merata penuh). <strong>Latihan:</strong> Jadwal $7$ hari dibagi $3$ regu menghasilkan $|J_1|=3$, $|J_2|=3$, $|J_3|=2$. Tanpa melihat daftar harinya, apa yang pasti terjadi? <strong>Kunci:</strong> Karena $3+3+2 = 8 \gt 7 = |U|$, pasti terdapat paling sedikit satu hari yang muncul di lebih dari satu blok (prinsip sarang merpati sederhana / melanggar syarat saling lepas).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemeriksaan jumlah hari dan beban kerja dasar; tidak membahas analisis probabilitas ketidakhadiran petugas (Probabilitas Buku 03). <strong>Sumber:</strong> Epp (2020), Bab 6 (§6.1), Bab 9 (§9.5); Rosen (2019), Bab 2.2.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip aditivitas blok pada Bab 5 dan teknik pemeriksaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan total jumlah hari semata ($\sum |J_i|=|U|$) sebagai bukti tunggal; bisa saja satu hari ganda dan satu hari lain hilang sehingga jumlahnya tetap kebetulan cocok.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Rancangan Jadwal Piket</h3></summary>
  <p><strong>Catatan:</strong> Kesimpulan kajian kasus merangkum keputusan akhir jadwal beserta argumen bahwa rancangan sah sebagai partisi dan layak dijalankan secara operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan ringkasan eksekutif singkat mengenai kelayakan jadwal piket, alasan keabsahan partisi, dan opsi penyesuaian jika jumlah hari aktif berubah.</p>
  <h4>Poin bahasan</h4><p>Pernyataan kelayakan jadwal; ringkasan verifikasi tiga syarat partisi; perbandingan singkat jika ada dua alternatif jadwal sah; catatan sensitivitas bila terdapat hari libur nasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan kasus menyatakan pasangan $(\text{Jadwal}, \text{Status Validasi})$ beserta ringkasan kuantitatif $(|U|, k, \text{pola beban})$ dan bukti singkat bahwa tidak ada konflik maupun kekosongan tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan jadwal final yang dipilih beserta pola bebannya. 2. Konfirmasi ketiga syarat partisi (tak kosong, saling lepas, menutup semesta). 3. Tambahkan catatan adaptasi bila $|U|$ berkurang (mis. hari libur).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kesimpulan kasus perpustakaan 6 hari: jadwal $\{\{\text{Sen},\text{Kam}\},\{\text{Sel},\text{Jum}\},\{\text{Rab},\text{Sab}\}\}$ sah sebagai partisi 3-blok atas $U$, merata penuh (2 hari/regu), dan siap digunakan. Jika Sabtu libur ($|U|=5$), jadwal menyesuaikan ke pola $(2,2,1)$. <strong>Latihan:</strong> Tuliskan kesimpulan singkat untuk jadwal 5 hari kerja dengan 2 regu jika diketahui hari Rabu ternyata libur sehingga hanya tersisa 4 hari aktif. <strong>Kunci:</strong> Semesta menyusut menjadi $|U|=4$ hari (Sen, Sel, Kam, Jum) untuk $k=2$ regu. Partisi berubah menjadi merata penuh $(2,2)$, misalnya $\{\{\text{Sen},\text{Kam}\},\{\text{Sel},\text{Jum}\}\}$, yang memenuhi seluruh syarat partisi.</p>
  <h4>Batas Cakupan</h4><p>Menyimpulkan kelayakan logis dan operasional dasar berdasarkan teori partisi; aspek psikologis/anggaran piket berada di luar cakupan buku. <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.3); Epp (2020), Bab 8 (§8.3).</p>
  <h4>Keterkaitan</h4><p>Menyatukan pola penyimpulan Subbab 16.D dan 17.D ke dalam penutup kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyusun kesimpulan yang hanya berisi daftar hari tanpa menyatakan alasan mengapa jadwal tersebut bebas konflik dan bebas kekosongan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Kelengkapan Akhir Seluruh Hari</h3></summary>
  <p><strong>Catatan:</strong> Tahap verifikasi terakhir adalah audit silang berbasis daftar hari ($U \to \mathcal{P}$) untuk memastikan setiap elemen semesta benar-benar memiliki tepat satu pemilik blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan audit kelengkapan dua arah (dari hari ke regu dan dari regu ke hari) untuk menutup kajian kasus tanpa celah kesalahan.</p>
  <h4>Poin bahasan</h4><p>Matriks atau daftar centang hari-ke-regu; verifikasi tidak ada baris kosong maupun baris berisi dua tanda; verifikasi tidak ada kolom regu kosong; refleksi kaitan kembali ke definisi partisi Bab 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan induk $f: U \to \mathcal{P}$ yang memetakan setiap hari $h \in U$ ke blok $J_i$ yang memuatnya bersifat terdefinisi baik (tepat satu blok per hari) dan surjektif (setiap blok memiliki minimal satu hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun daftar seluruh hari $h \in U$ secara berurutan. 2. Di samping tiap hari, tulis tepat satu regu yang ditugaskan. 3. Pastikan tidak ada hari tanpa regu (tutup/exhaustive) dan tidak ada hari dengan dua regu (saling lepas). 4. Pastikan setiap regu tercantum minimal sekali di daftar (tak kosong).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Audit dua arah untuk perpustakaan: Sen $\to J_1$, Sel $\to J_2$, Rab $\to J_3$, Kam $\to J_1$, Jum $\to J_2$, Sab $\to J_3$. Setiap hari muncul tepat sekali, setiap regu muncul dua kali: audit lulus penuh. <strong>Latihan:</strong> Lakukan audit kelengkapan pada usulan jadwal $U=\{\text{Sen},\text{Sel},\text{Rab},\text{Kam},\text{Jum}\}$: $J_1=\{\text{Sen},\text{Kam}\}$, $J_2=\{\text{Sel},\text{Jum}\}$, $J_3=\{\text{Kam}\}$. Di mana letak kegagalannya? <strong>Kunci:</strong> Pada audit hari-ke-regu: Kamis muncul di dua regu ($J_1$ dan $J_3$, melanggar saling lepas) dan Rabu tidak muncul di regu mana pun (melanggar penutupan semesta).</p>
  <h4>Batas Cakupan</h4><p>Audit manual sederhana pada himpunan hingga; kajian relasi fungsi surjektif secara formal dibahas pada cabang Logika Matematika Buku 26 dan Buku 28. <strong>Sumber:</strong> Ellerman (2010), Bab 1–2; Epp (2020), Bab 8 (§8.3); Rosen (2019), Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 25 sekaligus mengantar pembaca ke topik relasi dan fungsi pada Buku 26.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa dari sisi regu (apakah tiap regu sudah punya hari) tanpa mengecek balik dari sisi hari (apakah tiap hari sudah punya tepat satu regu).</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Ellerman, D. (2010). <em>The Logic of Partitions: Introduction to the Dual of the Logic of Subsets</em>. PhilSci-Archive. <a href="https://philsci-archive.pitt.edu/id/eprint/8966/1/Logic-of-partitions5.pdf">https://philsci-archive.pitt.edu/id/eprint/8966/1/Logic-of-partitions5.pdf</a></li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (ed. ke-5, Metric Version). Cengage Learning. (Bab 6 §6.1, Bab 8 §8.3, Bab 9 §9.5)</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (ed. ke-3.2). Virginia Commonwealth University. <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">https://richardhammack.github.io/BookOfProof/Main.pdf</a> (Bab 1 §1.1, §1.5–§1.8; Bab 11 §11.3–§11.4)</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill. <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a> (Bab 2.1–2.2, Bab 6.3–6.5, Bab 9.5)</li>
</ul>
