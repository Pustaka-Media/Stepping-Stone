<h1>Prinsip Dasar Penghitungan: Aturan Jumlah dan Kali</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 06. Matematika Diskrit | Rumpun 01. Prinsip dan Pemilihan Dasar | Berkas: Blueprint Buku 01.md | Sasaran Pembaca: Mahasiswa tahun pertama matematika, ilmu komputer, dan pembelajar mandiri yang memulai kombinatorika enumeratif | Prasyarat: Operasi himpunan dasar (gabungan, irisan, selisih, komplemen), notasi sigma, dan aritmetika bilangan bulat taknegatif.</p>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip dasar penghitungan berupa aturan jumlah, aturan kali, penggabungan keduanya, representasi pohon keputusan dan tabel kemungkinan, aturan pengurangan (komplemen), syarat saling lepas serta koreksi irisan dua himpunan, pembatasan posisi pada penyusunan digit dan kata sandi, serta pemodelan soal cerita pemilihan menu dan jadwal. Teknik klasifikasi objek serupa dan penghindaran hitung ganda umum diserahkan ke Buku 02; permutasi linear menjadi milik Buku 03; permutasi lingkaran dan bersyarat menjadi milik Buku 04; kombinasi dan multiset menjadi milik Buku 05; prinsip sarang merpati menjadi milik Buku 06; serta teori peluang dasar menjadi milik cabang 10. Probabilitas.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>[S1] Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill, Bab 6 (§6.1 The Basics of Counting). <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a></li>
<li>[S2] Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2015), Bab 14 (Counting: Sum Rule, Product Rule, Generalized Product Rule). <a href="https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf">https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</a></li>
<li>[S3] Levin, O. (2016). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-2), §1.1 Additive and Multiplicative Principles. <a href="https://discrete.openmathbooks.org/dmoi2/sec_counting-addmult.html">https://discrete.openmathbooks.org/dmoi2/sec_counting-addmult.html</a></li>
<li>[S4] Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2018). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2018). <a href="https://courses.csail.mit.edu/6.042/spring18/mcs.pdf">https://courses.csail.mit.edu/6.042/spring18/mcs.pdf</a></li>
</ul>

<details>
<summary><h2>Bab 1: Aturan jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab ini meresmikan prinsip aditif untuk menghitung kardinalitas gabungan dua atau lebih himpunan berhingga yang saling lepas, lalu memvalidasinya lewat model partisi kasus [S1, S3].</p>

  <details>
  <summary><h3>A. Pilihan alternatif yang terpisah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kata hubung 'atau' eksklusif dari 'dan' pada pemilihan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi situasi yang menuntut tepat satu pilihan dari dua himpunan alternatif yang tidak beririsan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan tugas tunggal ke dua kategori terpisah; alasan kardinalitas dijumlahkan; interpretasi himpunan elemen yang dapat dipilih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan berhingga $A$ dan $B$ dengan kardinalitas $|A|=m$ dan $|B|=n$; pilihan tunggal $x \in A \cup B$ saat $A \cap B = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan himpunan $A$ dan $B$. 2) Uji apakah ada elemen $x$ yang memenuhi $x \in A$ sekaligus $x \in B$. 3) Jika tidak ada, hitung $|A \cup B| = |A| + |B| = m + n$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang mahasiswa memilih tepat satu buku dari 11 buku teori graf atau 7 buku aljabar (tidak ada buku ganda). Total pilihan: $11 + 7 = 18$. Latihan: Sebuah loket menyediakan 9 tiket bus malam atau 6 tiket kereta pagi untuk satu perjalanan. Hitung banyak pilihan (kunci: $9+6=15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas tepat dua kategori yang benar-benar terpisah tanpa tumpang tindih; kasus tiga kategori atau lebih dibahas pada Subbab 1.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Subbab 1.B yang membuktikan syarat formal saling lepas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $11 \times 7 = 77$ karena terbiasa menggabungkan dua angka tanpa memeriksa apakah tugas meminta satu objek atau sepasang objek.</p>
  </details>

  <details>
  <summary><h3>B. Syarat himpunan saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara formal kondisi $A \cap B = \emptyset$ sebelum menerapkan penjumlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keterpisahan dua himpunan secara aljabar atau dengan bukti kontradiksi sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian saling lepas (*disjoint*); cara mencari saksi irisan $x \in A \cap B$; akibat matematis jika irisan tidak kosong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua himpunan $A$ dan $B$ disebut saling lepas jika $A \cap B = \emptyset$, sehingga $|A \cap B| = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keanggotaan ganda: susun klaim "$x \in A$ dan $x \in B$". Jika mustahil (kontradiksi), maka $A \cap B = \emptyset$ dan $|A \cup B| = |A| + |B|$ sah [S1]. Jika ada minimal satu saksi $x$, aturan jumlah polos tidak boleh dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan $A$ = bilangan genap dalam $\{1,\dots,10\}$ ($|A|=5$) dan $B$ = bilangan ganjil dalam $\{1,\dots,10\}$ ($|B|=5$). Tidak ada bilangan bulat yang sekaligus genap dan ganjil, jadi $|A \cup B| = 5+5=10$. Latihan: Uji apakah himpunan kelipatan 3 dan kelipatan 5 dalam $\{1,\dots,30\}$ saling lepas (kunci: tidak, saksi 15 dan 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan koreksi numerik saat $|A \cap B| > 0$ ditunda ke Bab 7 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai definisi pilihan tunggal dari Subbab 1.A dan menyiapkan pembuktian kasus pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kategori saling lepas hanya karena diberi nama berbeda pada soal cerita.</p>
  </details>

  <details>
  <summary><h3>C. Pemodelan pilihan tunggal lintas kategori</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan jumlah pada pemilihan satu item dari beberapa rak atau menu berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan deskripsi naratif satu pilihan lintas kategori menjadi notasi himpunan dan menghitung totalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi semesta pilihan; pelabelan objek agar tidak dianggap identik; pemeriksaan keutuhan kategori.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategori $K_1, K_2$ dengan label unik $K_1 = \{a_1,\dots,a_m\}$ dan $K_2 = \{b_1,\dots,b_n\}$ sehingga $K_1 \cap K_2 = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tuliskan himpunan label untuk tiap kategori. (2) Pastikan tidak ada label yang muncul di kedua daftar. (3) Jumlahkan $|K_1|+|K_2|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kantin menawarkan 14 jenis donat manis atau 16 jenis roti gurih; pembeli hanya mengambil satu buah [S3]. Total pilihan adalah $14+16=30$. Latihan: Rak perpustakaan menyimpan 12 majalah sains dan 8 jurnal teknik yang semuanya ber-ISSN unik. Berapa pilihan untuk meminjam satu terbitan? (kunci: $20$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengambilan lebih dari satu item (misalnya paket satu donat dan satu minuman) menjadi bahasan Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan uji keterpisahan Subbab 1.B menuju bentuk umum $k$ kategori di Subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan item yang tercantum di dua subkategori sekaligus tanpa mencabut duplikasinya dari salah satu daftar.</p>
  </details>

  <details>
  <summary><h3>D. Generalisasi untuk k kategori saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan jumlah dari dua himpunan menjadi $k$ himpunan yang saling lepas berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan memakai rumus aturan jumlah umum dengan notasi sigma untuk sembarang $k \ge 2$ kategori.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi saling lepas berpasangan (*pairwise disjoint*); penulisan $\sum_{i=1}^k |A_i|$; sketsa bukti induktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga himpunan $A_1, A_2, \dots, A_k$ saling lepas berpasangan jika $A_i \cap A_j = \emptyset$ untuk setiap $i \ne j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $A_1,\dots,A_k$ saling lepas berpasangan, maka $\left|\bigcup_{i=1}^k A_i\right| = \sum_{i=1}^k |A_i|$ [S1, S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang peserta memilih tepat satu lokakarya dari 4 topik jaringan, 5 topik basis data, atau 3 topik keamanan siber yang waktunya sama. Total: $4+5+3=12$. Latihan: Pemilihan satu perwakilan dari 4 kelas beranggotakan 21, 19, 23, dan 17 siswa tanpa siswa rangkap kelas (kunci: $21+19+23+17=80$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip inklusi-eksklusi untuk $k \ge 3$ himpunan beririsan (materi lanjut cabang kombinatorika).</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Subbab 1.A–1.C dan menjadi dasar partisi pada Bab 3 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa $A_1 \cap A_2 \cap A_3 = \emptyset$ dan mengira itu cukup untuk saling lepas berpasangan.</p>
  </details>

  <details>
  <summary><h3>E. Aturan jumlah pada partisi semesta</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan himpunan bagian yang memartisi semesta $S$ untuk menghitung $|S|$ lewat subkasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah semesta masalah menjadi beberapa subkasus lengkap dan saling lepas, lalu menjumlahkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep partisi: lengkap (*exhaustive*) dan saling lepas (*mutually exclusive*); manfaat membagi masalah sulit menjadi submasalah mudah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga $\{S_1,\dots,S_k\}$ adalah partisi dari $S$ jika $S_i \ne \emptyset$, $S_i \cap S_j = \emptyset$ ($i\ne j$), dan $\bigcup_{i=1}^k S_i = S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $|S_i|$ untuk tiap subkasus, pastikan tidak ada elemen $S$ yang terlewat dan tidak ada yang terhitung dua kali, lalu jumlahkan $|S|=\sum_{i=1}^k |S_i|$. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung banyak bilangan asli $n \le 25$ yang merupakan kelipatan 10 atau berakhir digit 7. $S_1=\{10,20\}$ ($|S_1|=2$), $S_2=\{7,17\}$ ($|S_2|=2$). Karena digit satuan berbeda, $S_1 \cap S_2 = \emptyset$, total $2+2=4$. Latihan: Pecah himpunan huruf kapital A–Z menjadi vokal dan konsonan lalu hitung totalnya (kunci: $5+21=26$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemartisian berbasis urutan posisi kompleks dengan pembatasan bertingkat dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan jumlah Subbab 1.D dengan analisis kasus di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu kasus tepi (misalnya bilangan 0 atau string kosong) sehingga $\bigcup S_i \subsetneq S$.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi kewajaran dan batas hasil penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Mengecek hasil aturan jumlah menggunakan batas bawah, batas atas, dan daftar kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan uji kewajaran cepat pada hasil aturan jumlah untuk mendeteksi kesalahan tambah atau hitung ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Batas trivial $\max_i |A_i| \le |\bigcup_i A_i| \le \sum_i |A_i|$; uji korespondensi pada kasus berukuran kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertidaksamaan kardinalitas gabungan: $\max_{1\le i\le k}|A_i| \le \left|\bigcup_{i=1}^k A_i\right| \le \sum_{i=1}^k |A_i|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan hasil terhadap ukuran himpunan terbesar. 2) Cek apakah hasil melebihi ukuran semesta $S$ (jika ya, pasti ada hitung ganda). 3) Daftar eksplisit versi kecil ($n \le 10$). [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu kelas memiliki 28 siswa, jawaban '32 siswa memilih basket atau futsal' mustahil benar karena $32 > 28$, tanda ada siswa yang terhitung dua kali. Latihan: Tentukan batas bawah dan atas untuk $|A \cup B|$ bila $|A|=13$ dan $|B|=19$ dalam semesta 30 elemen (kunci: $19 \le |A\cup B| \le 30$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan uji probabilitas; cukup kardinalitas murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi kontrol mutu wajib sebelum melangkah ke Aturan Kali di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa operasi penjumlahan aritmetika tanpa menguji kelogisan nilai hasil terhadap ukuran semesta.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Aturan kali</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan prinsip multiplikatif untuk tugas berurutan dan pasangan terurut, lengkap dengan syarat independensi jumlah pilihan antar-tahap [S1, S2].</p>

  <details>
  <summary><h3>A. Tugas berurutan dan pasangan terurut</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan prosedur dua tahap sebagai elemen produk Kartesian $A \times B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil pemilihan berurutan dua tahap sebagai pasangan terurut $(a,b)$ dan menghitung kardinalitasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pemilihan berurutan ('dan') dengan pemilihan tunggal ('atau'); struktur pasangan terurut $(a,b) \ne (b,a)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk Kartesian $A \times B = \{(a,b) \mid a \in A \land b \in B\}$ dengan $|A|=m$ dan $|B|=n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap satu pilihan $a \in A$, tersedia tepat $n$ pilihan $b \in B$. Secara aturan jumlah atas $m$ baris berukuran $n$, $|A \times B| = n + \dots + n = m \cdot n$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kemeja dipilih dari 9 model dan celana dari 5 model. Pasangan setelan berjumlah $9 \times 5 = 45$ [S3]. Latihan: Seorang analis memilih satu basis data dari 4 opsi dan satu bahasa kueri dari 3 opsi. Hitung total pasangan konfigurasi (kunci: $4 \times 3 = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengurutan objek dalam satu himpunan yang sama tanpa pengembalian sebagai permutasi formal (milik Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lawan langsung Subbab 1.A dan pembuka konsep produk Kartesian di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $9 + 5 = 14$ ketika soal jelas meminta satu paket lengkap (satu kemeja dan satu celana).</p>
  </details>

  <details>
  <summary><h3>B. Independensi jumlah cabang antar-tahap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa aturan kali menuntut *jumlah* pilihan tahap kedua konstan, bukan himpunan pilihannya harus sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan independensi jumlah pilihan dari independensi identitas elemen.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep pencabangan seragam (*constant branching factor*); situasi ketika aturan kali tetap sah meski pilihan yang tersedia berubah mengikuti tahap pertama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap 1 memiliki $n_1$ pilihan; untuk setiap pilihan $x_1$ pada tahap 1, himpunan pilihan sah tahap 2 adalah $B(x_1)$ dengan $|B(x_1)| = n_2$ konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $|B(x_1)|$ sama untuk seluruh $x_1$. Jika sama (= $n_2$), total tetap $n_1 \cdot n_2$ meskipun $B(x_1) \ne B(x_1')$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun kode 2 huruf berbeda dari $\{P,Q,R,S\}$. Huruf pertama ada 4 opsi; apa pun yang dipilih, huruf kedua selalu menyisakan 3 opsi, sehingga total $4 \times 3 = 12$. Latihan: Memilih ketua lalu wakil ketua dari 8 anggota berbeda (kunci: $8 \times 7 = 56$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $|B(x_1)|$ yang *tidak* konstan tidak boleh memakai aturan kali polos; ditangani lewat pohon keputusan (Bab 5) atau partisi kasus (Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Memperhalus syarat Subbab 2.A agar pembaca tidak keliru menolak aturan kali pada pemilihan tanpa pengembalian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa aturan kali gagal setiap kali tahap kedua bergantung pada tahap pertama, padahal yang wajib konstan adalah *banyaknya* pilihan.</p>
  </details>

  <details>
  <summary><h3>C. Generalisasi untuk k tahap berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan kali ke barisan $k$-tupel terurut $(a_1, a_2, \dots, a_k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak urutan $k$ tahap menggunakan hasil kali $\prod_{i=1}^k n_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi produk Kartesian $A_1 \times \dots \times A_k$; syarat banyak pilihan tetap $n_i$ pada setiap langkah ke-$i$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tupel terurut $(a_1,\dots,a_k)$ dengan $a_i \in A_i$ dan $|A_i|=n_i$; rumus $\left|\prod_{i=1}^k A_i\right| = \prod_{i=1}^k n_i$ [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pecah tugas menjadi $k$ slot berurutan. (2) Tentukan banyak pilihan sah $n_i$ untuk tiap slot $i$ dengan mengasumsikan slot sebelumnya telah terisi. (3) Kalikan seluruh $n_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nomor registrasi ruang terdiri atas 1 huruf dari $\{A,B,C\}$, 1 lantai dari $\{1,2,3,4\}$, dan 1 nomor bilik dari 1 hingga 6. Total: $3 \times 4 \times 6 = 72$. Latihan: Paket seragam terdiri atas 2 warna topi, 3 jenis jaket, 4 ukuran baju, dan 2 warna sepatu (kunci: $2 \times 3 \times 4 \times 2 = 48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan kompleksitas kombinatorial saat $k$ sangat besar dengan larangan berpasangan dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.A–2.B dan menjadi fondasi penghitungan kata sandi di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan satu tahap implisit dalam urutan atau mengalikan faktor yang sama dua kali.</p>
  </details>

  <details>
  <summary><h3>D. String biner dan fungsi antar-himpunan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan kali untuk menghitung string panjang $n$ dan jumlah fungsi $f: A \to B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak string dari alfabet berukuran $q$ dan banyak fungsi dari himpunan berhingga $A$ ke $B$.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi string sebagai $n$-tupel; definisi fungsi total sebagai pemilihan satu nilai $f(a) \in B$ untuk setiap $a \in A$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alfabet $\Sigma$ dengan $|\Sigma|=q$ menghasilkan $|\Sigma^n| = q^n$. Himpunan fungsi $B^A = \{f: A \to B\}$ memiliki $|B^A| = |B|^{|A|}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk string panjang $n$, isi $n$ slot dengan masing-masing $q$ opsi: $q \cdot q \cdots q = q^n$. Untuk fungsi $f: A \to B$, ada $|A|$ elemen domain yang masing-masing dipetakan ke $|B|$ pilihan kodomain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak string biner sepanjang 7 bit adalah $2^7 = 128$. Banyak fungsi dari $A=\{1,2,3\}$ ke $B=\{w,x,y,z\}$ adalah $4^3 = 64$. Latihan: Hitung banyak string terner (alfabet $\{0,1,2\}$) sepanjang 5 (kunci: $3^5 = 243$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya fungsi total umum; fungsi injektif/bijektif dibahas rinci di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan kali umum Subbab 2.C dengan aplikasi ilmu komputer dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik basis dan pangkat pada jumlah fungsi, yaitu menulis $|A|^{|B|}$ alih-alih $|B|^{|A|}$.</p>
  </details>

  <details>
  <summary><h3>E. Himpunan kuasa melalui aturan kali</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $|\mathcal{P}(A)| = 2^{|A|}$ menggunakan korespondensi dengan string biner keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa himpunan dengan $n$ elemen memiliki tepat $2^n$ himpunan bagian lewat aturan kali.</p>
  <h4>Poin bahasan</h4>
  <p>Keputusan biner (masukkan / jangan masukkan) untuk tiap elemen; korespondensi satu-satu antara subhimpunan dan string biner panjang $n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kuasa $\mathcal{P}(A) = \{X \mid X \subseteq A\}$; vektor karakteristik $\chi_X \in \{0,1\}^n$ dengan $|\mathcal{P}(A)| = 2^n$ [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan elemen $A=\{a_1,\dots,a_n\}$. Untuk membentuk $X \subseteq A$, putuskan 2 opsi (ya/tidak) bagi tiap $a_i$. Aturan kali memberi $2 \times 2 \times \dots \times 2 = 2^n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan fitur $F=\{\text{GPS}, \text{NFC}, \text{WiFi}, \text{BT}\}$ memiliki $2^4 = 16$ kombinasi fitur aktif (termasuk tidak ada fitur sama sekali). Latihan: Berapa banyak subhimpunan takkosong dari himpunan beranggotakan 6 elemen? (kunci: $2^6 - 1 = 63$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembagian subhimpunan menurut ukuran $k$ (koefisien binomial menjadi milik Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan Subbab 2.D dan menyiapkan jembatan ke aturan pengurangan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan himpunan kosong $\emptyset$ atau himpunan $A$ sendiri ketika menghitung $|\mathcal{P}(A)|$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Aturan jumlah dan kali bergabung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguraian masalah campuran yang membutuhkan dekomposisi kasus saling lepas (jumlah) sekaligus urutan tahap (kali) [S1, S3].</p>

  <details>
  <summary><h3>A. Hierarki dekomposisi kasus lalu tahap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pola umum 'jumlah dari hasil kali' (*sum of products*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ekspresi $\sum_i \prod_j n_{i,j}$ untuk masalah yang memiliki cabang kasus dengan panjang atau ukuran berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Pola pemisahan kasus di tingkat terluar; penerapan aturan kali di dalam tiap cabang terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi tugas menjadi $k$ kasus saling lepas $C_1,\dots,C_k$, di mana kasus $C_i$ dipecah atas $r_i$ tahap dengan faktor $n_{i,1},\dots,n_{i,r_i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{Total} = \sum_{i=1}^k \left(\prod_{j=1}^{r_i} n_{i,j}\right)$. Pastikan setiap kemungkinan hasil akhir jatuh ke tepat satu kasus $C_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode label barang berupa 1 huruf kapital saja (26) ATAU 1 huruf kapital diikuti 1 digit desimal ($26 \times 10 = 260$). Karena panjang berbeda, keduanya saling lepas: $26 + 260 = 286$ [S1]. Latihan: Nama pendek terdiri atas 2 huruf atau 2 digit (huruf dari A–E, digit 1–4). Hitung totalnya (kunci: $5^2 + 4^2 = 41$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ekspansi aljabar polinom kombinatorial menjadi materi Buku 05 dan fungsi pembangkit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1 dan Bab 2 menjadi teknik utama Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur penjumlahan dan perkalian tanpa tanda kurung yang jelas sehingga salah urutan operasi.</p>
  </details>

  <details>
  <summary><h3>B. Pola hasil kali dari penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Menangani tahap berurutan yang salah satu atau beberapa tahapnya menawarkan pilihan gabungan kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan ekspresi hitungan ke bentuk $\prod_j \left(\sum_i m_{j,i}\right)$ ketika pilihan tiap tahap bebas dikombinasikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kesesuaian distributif perkalian atas penjumlahan; pengenalan kapan pemfaktoran jauh lebih ringkas daripada memecah kasus satu per satu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tahap 1 berisi gabungan saling lepas $A_1 \cup A_2$ dan tahap 2 berisi $B_1 \cup B_2$, maka total $= (|A_1|+|A_2|)(|B_1|+|B_2|)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan semua alternatif sah untuk slot 1, lalu jumlahkan. 2) Lakukan hal sama untuk slot 2. 3) Kalikan kedua jumlah apabila pilihan slot 1 dan slot 2 independen. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tautan terdiri atas 1 karakter awal (huruf vokal 5 atau digit ganjil 5) diikuti 1 simbol khusus (4 opsi). Total: $(5+5) \times 4 = 40$. Latihan: Pilih satu lauk (3 ayam atau 4 ikan) dan satu minuman (2 teh atau 3 jus). Hitung totalnya (kunci: $(3+4)(2+3)=35$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika pilihan di slot 2 bergantung pada subkategori yang dipilih di slot 1.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pola Subbab 3.A dengan sudut pandang distributif.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pemfaktoran $(|A_1|+|A_2|)(|B_1|+|B_2|)$ padahal ada pasangan terlarang antara $A_2$ dan $B_1$.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan kasus akibat ketergantungan pilihan</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi tahap kedua yang jumlah opsinya berubah bergantung pada pilihan di tahap pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah tahap pertama menjadi beberapa subkasus sehingga di dalam tiap subkasus aturan kali kembali berlaku sah.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi pemicu ketergantungan (*splitting variable*); verifikasi bahwa setiap subkasus kini memiliki faktor cabang konstan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|B(x_1)|$ bernilai $n_a$ untuk $x_1 \in A_a$ dan $n_b$ untuk $x_1 \in A_b$ (dengan $A_a \cap A_b = \emptyset$), maka total $= |A_a|\cdot n_a + |A_b|\cdot n_b$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan pilihan tahap 1 berdasarkan kesamaan ukuran himpunan tahap 2. 2) Hitung tiap kelompok dengan aturan kali. 3) Jumlahkan seluruh kelompok dengan aturan jumlah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil 2 kartu berurutan dari dek 52 kartu: kartu pertama merah (26), kartu kedua kartu wajah (12, yaitu J/Q/K pada 4 jenis). Bagi kasus kartu 1: (a) merah bukan wajah ($20 \times 12 = 240$); (b) merah wajah ($6 \times 11 = 66$). Total $240 + 66 = 306$ [S3]. Latihan: Bentuk pasangan $(x,y)$ dengan $x \in \{1,2,3,4\}$, $y \in \{2,4,6\}$, dan $x \ne y$ (kunci: $x$ ganjil $2\times 3=6$ ditambah $x$ genap $2\times 2=4$, total $10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian serupa yang menggunakan komplemen (total tanpa syarat dikurangi yang terlarang) dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peringatan Subbab 2.B ke dalam prosedur nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata pilihan tahap kedua lalu mengalikannya dengan tahap pertama (hanya sah jika semua kelompok berukuran sama).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung string dengan panjang bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung himpunan string dengan panjang di dalam interval $[L_1, L_2]$ menggunakan jumlah dan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan dan mengevaluasi total string sepanjang paling banyak atau di antara dua batas panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Pemartisian berdasarkan panjang string $l$; deret geometri sederhana $\sum_{l=L_1}^{L_2} q^l$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan string $\bigcup_{l=L_1}^{L_2} \Sigma^l$ saling lepas karena dua string berpanjang berbeda tidak pernah sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk alfabet berukuran $q$, hitung $q^l$ untuk setiap panjang sah $l$, lalu jumlahkan $\sum_{l=L_1}^{L_2} q^l$. Jika $q \ne 1$, gunakan rumus deret geometri $\frac{q^{L_2+1}-q^{L_1}}{q-1}$. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode PIN 1 sampai 3 digit biner ($\Sigma=\{0,1\}$): $2^1 + 2^2 + 2^3 = 2+4+8 = 14$. Latihan: Kode alfabet $\{A,B,C\}$ sepanjang 2 hingga 4 karakter (kunci: $9+27+81=117$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan karakter khusus seperti 'minimal satu angka' ditambahkan pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan hasil Subbab 2.D di dalam kerangka jumlah Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap string '01' sama dengan '001' karena bernilai numerik sama (dalam teori string, panjang tetap membedakan).</p>
  </details>

  <details>
  <summary><h3>E. Representasi ekspresi hitung dalam blok kode keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan aturan jumlah dan kali dengan blok percabangan (`if/else`) dan perulangan bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak keluaran berbeda dari sebuah algoritma pencacah sederhana berstruktur percabangan dan loop.</p>
  <h4>Poin bahasan</h4>
  <p>Perulangan bersarang independen sebagai aturan kali; percabangan saling eksklusif sebagai aturan jumlah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok `if C: A else: B` memetakan jumlah jalur $N(A)+N(B)$; dua loop independen berukuran $m, n$ memetakan $m \cdot n$ iterasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri pohon eksekusi: setiap `for` independen mengalikan jumlah iterasi, setiap `if/elif/else` menjumlahkan jumlah keluaran cabang yang terpisah. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Loop luar $i=1..4$; jika $i$ ganjil loop dalam jalan 3 kali, jika $i$ genap jalan 5 kali. Total eksekusi badan loop: $(2 \times 3) + (2 \times 5) = 16$. Latihan: Loop luar $i=1..3$ dengan $j=1..i$ (kunci: $1+2+3=6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas asimtotik Big-O menjadi milik cabang Algoritma / Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan relevansi praktis aturan dasar di ilmu komputer sebelum masuk ke Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung iterasi loop bersarang dengan menjumlahkan batas loop luar dan dalam alih-alih mengalikannya.</p>
  </details>

  <details>
  <summary><h3>F. Uji ekuivalensi dua strategi dekomposisi</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah yang sama dengan dua urutan dekomposisi berbeda untuk verifikasi silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi jawaban kombinatorika dengan membandingkan hasil dari dua sudut pemartisian yang berlainan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip penghitungan ganda (*double counting*) versi elementer: dua partisi sah dari himpunan yang sama wajib menghasilkan angka sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $P = \{S_i\}$ dan $Q = \{T_j\}$ keduanya partisi dari $S$, maka $\sum |S_i| = |S| = \sum |T_j|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan masalah dengan memartisi berdasarkan variabel pertama. 2) Ulangi dengan memartisi berdasarkan variabel kedua. 3) Bila berbeda, temukan elemen yang masuk dua kali atau terlewat. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak pasangan $(a,b)$ dengan $a,b \in \{1,2,3,4\}$ dan $a<b$. Cara 1 (menurut $a$): $3+2+1+0=6$. Cara 2 (menurut $b$): $0+1+2+3=6$. Keduanya cocok. Latihan: Hitung pasangan $(x,y)$ dengan $x\in\{1,2,3\}$, $y\in\{1,2,3,4\}$, $x+y$ genap menggunakan dua cara partisi (kunci: $6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas binomial dari penghitungan ganda dibahas di Buku 07–08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin verifikasi diri untuk seluruh bab pemodelan selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah satu perhitungan selesai tanpa melakukan pemeriksaan konsistensi alternatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Prinsip dasar menghitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum arsitektur metodologis penghitungan kombinatorika, termasuk pemilihan strategi, pemetaan korespondensi satu-satu (bijeksi) awal, dan pembedaan urutan [S1, S2].</p>

  <details>
  <summary><h3>A. Pengenalan masalah: urutan dan pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan setiap soal hitung ke dalam matriks dua sumbu: urutan diperhatikan/tidak dan pengulangan diizinkan/tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan secara tepat apakah suatu persoalan melibatkan urutan dan/atau pengulangan sebelum memilih rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Uji tukar posisi: apakah $(a,b)$ dan $(b,a)$ dianggap hasil berbeda; uji pakai ulang: apakah $(a,a)$ diperbolehkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat kuadran: (1) urut & ulang ($n^k$), (2) urut & tak ulang (Bab 2/Buku 03), (3) tak urut & tak ulang (Buku 05), (4) tak urut & ulang (Buku 05).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan dua pertanyaan wajib: (a) 'Apakah mengubah urutan mengubah hasil?' (b) 'Apakah elemen yang sama boleh muncul lebih dari sekali?'. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode gembok 3 digit $(1,2,3)$ vs $(3,2,1)$ berbeda dan $(2,2,2)$ sah -> urut & ulang ($10^3$). Memilih 2 buah berbeda dari 5 untuk salad -> tak urut & tak ulang (Buku 05). Latihan: Klasifikasikan penyusunan tim ketua-sekretaris dari 10 orang (kunci: urut & tak ulang).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum untuk kuadran tak terurut dibahas mendalam pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi peta kompas agar pembaca tidak tersesat saat mulai memakai aturan jumlah dan kali.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal satu rumus lalu menerapkannya pada seluruh soal tanpa menguji sumbu urutan dan pengulangan.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip bijeksi dasar dalam pencacahan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan padanan satu-satu (*bijection*) untuk memindahkan perhitungan dari himpunan rumit ke himpunan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $|A| = |B|$ dengan menunjukkan setiap elemen $A$ terpasangkan tepat satu dengan elemen $B$.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian fungsi injektif, surjektif, dan bijektif secara intuitif; penggunaan bijeksi untuk mengganti representasi masalah [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada bijeksi $f: A \to B$, maka $|A| = |B|$ (*Bijection Rule*) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rancang pemetaan dari objek yang sulit dihitung ke kode sederhana (mis. string biner). 2) Pastikan setiap kode sah berasal dari tepat satu objek. 3) Hitung banyak kode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak jalur terpendek sepanjang 4 langkah ke kanan (R) atau atas (U) di kisi adalah bijeksi dengan string 4 karakter dari $\{R,U\}$ (jika tujuan bebas jarak 4), yaitu $2^4 = 16$. Latihan: Tunjukkan bijeksi antara pembagi positif $12$ dengan pasangan $(a,b)$ eksponen $2^a 3^b$ ($0\le a\le 2, 0\le b\le 1$) lalu hitung jumlah pembaginya (kunci: $3\times 2=6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bijeksi lanjutan pada identitas kombinatorial menjadi bahasan Buku 07–08.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan kali Subbab 2.E dengan kerangka pembuktian modern [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim dua himpunan berukuran sama tanpa memeriksa apakah pemetaannya satu-satu dan meliputi seluruh target.</p>
  </details>

  <details>
  <summary><h3>C. Aturan pembagian versi awal untuk simetri seragam</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pembagian dengan $k$ bila tiap objek unik terhitung tepat $k$ kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali hitung ganda yang seragam (*k-to-1*) dan membagi total sementara dengan faktor $k$ [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kapan pembagian dengan $k$ sah (hanya jika *semua* elemen terhitung tepat $k$ kali); bahaya hitung ganda tak seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pemetaan $f: A \to B$ bersifat $k$-ke-1 (setiap $b \in B$ memiliki tepat $k$ prapeta di $A$), maka $|B| = |A|/k$ (*Division Rule*) [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $|A|$ dengan aturan kali. 2) Buktikan bahwa setiap konfigurasi unik di $B$ dihasilkan oleh tepat $k$ cara di $A$. 3) Hitung $|A|/k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 5 titik di bidang (tak 3 segaris), berapa ruas garis yang terbentuk? Memilih titik awal lalu akhir memberi $5\times 4=20$ pasangan berurut, tetapi tiap ruas dihitung tepat 2 kali ($PQ$ dan $QP$), maka ada $20/2 = 10$ ruas garis. Latihan: Berapa jabat tangan jika 8 orang masing-masing berjabat tangan tepat sekali dengan setiap orang lain? (kunci: $(8\times 7)/2=28$).</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi hitung ganda dan objek identik dikupas tuntas di Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 01 dengan Buku 02 (penghindaran hitung ganda).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $k$ padahal sebagian objek terhitung $k$ kali dan sebagian lainnya kurang dari $k$ kali.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan ruang sampel kecil dengan enumerasi sistematis</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar hasil secara terurut (leksikografis) untuk memeriksa rumus analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat enumerasi leksikografis lengkap untuk kasus kecil guna memvalidasi hasil aturan dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan leksikografis (seperti kamus); manfaat enumerasi sistematis untuk mencegah terlewat atau duplikat saat verifikasi manual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tupel $(a_1, a_2) <_{\text{lex}} (b_1, b_2)$ jika $a_1 < b_1$, atau ($a_1 = b_1$ dan $a_2 < b_2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan urutan nilai di tiap slot. Mulai dari kombinasi terkecil, lalu naikkan slot paling kanan terlebih dahulu sebelum membawa naik slot di kirinya. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String biner 3 bit tanpa '11': 000, 001, 010, 100, 101 (total 5). Latihan: Daftarkan secara leksikografis semua bilangan 2 digit berbeda dari $\{1,3,5\}$ (kunci: 13, 15, 31, 35, 51, 53; total $3\times 2=6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Enumerasi hanya layak sebagai uji skala kecil (misalnya $\le 30$ item), bukan menggantikan rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat uji kewajaran Subbab 1.F sebelum memasuki visualisasi pohon di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis daftar hasil secara acak sehingga rawan melewatkan satu elemen atau menulis item yang sama dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja lima langkah pemecahan soal hitung</h3></summary>
  <p><strong>Catatan:</strong> Merangkum SOP pemecahan masalah enumerasi dari pembacaan soal sampai validasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti prosedur baku lima langkah untuk memecahkan soal hitung tingkat dasar secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Dekonstruksi kalimat soal; pemilihan aturan (jumlah/kali/kurang/bagi); eksekusi; verifikasi silang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima tahap: (1) Pahami objek & syarat, (2) Uji urutan/pengulangan, (3) Pilih dekomposisi, (4) Hitung, (5) Validasi kasus kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis definisi himpunan yang dihitung secara eksplisit dalam satu kalimat 'Kita menghitung himpunan ...' sebelum menulis angka apa pun. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soal 'berapa kode 2 digit ganjil?', langkah (1) tulis $S=\{(d_1,d_2) \mid d_1\in\{1..9\}, d_2\in\{1,3,5,7,9\}\}$; langkah (4) $9\times 5=45$. Latihan: Terapkan 5 langkah untuk kode 2 huruf dari $\{A,B,C,D\}$ yang dimulai vokal (kunci: $1\times 4=4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pemodelan probabilitas kondisional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman metodologi Bagian I (Bab 1–4) sebelum visualisasi (Bab 5–6).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perhitungan angka sebelum menuliskan definisi objek yang sebenarnya sedang dihitung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pohon keputusan menghitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan diagram pohon sebagai alat visualisasi berjenjang untuk aturan kali, percabangan tak seragam, dan pemangkasan kasus terlarang [S1, S2].</p>

  <details>
  <summary><h3>A. Anatomi diagram pohon keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali akar, simpul dalam, cabang, dan daun sebagai peta seluruh kemungkinan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar dan membaca diagram pohon untuk prosedur 2 hingga 3 tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Akar (*root*) = kondisi awal; cabang (*branch*) = satu pilihan tahap; daun (*leaf*) = satu hasil akhir unik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon berakar dengan kedalaman $d$ (banyak tahap); himpunan daun $L$ berbijeksi dengan himpunan semua hasil sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari satu simpul akar. 2) Buat satu cabang untuk setiap pilihan tahap 1. 3) Ulangi di ujung tiap cabang untuk tahap berikutnya. 4) Hitung banyak daun. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih ukuran kopi (S, M) lalu susu (sapi, oat, kedelai) menghasilkan pohon dengan 2 cabang tingkat pertama dan masing-masing 3 cabang tingkat kedua, total $2\times 3=6$ daun. Latihan: Gambar pohon lemparan uang logam diikuti lemparan dadu bersisi 4 lalu hitung banyak daunnya (kunci: $2\times 4=8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma pencarian pohon (*DFS/BFS*) dan pohon rentang dibahas pada cabang Teori Graf (Buku 24–31).</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan pasangan terurut Bab 2 menjadi bentuk grafis yang mudah diaudit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua cabang yang memiliki hasil akhir sama ke satu simpul daun sehingga hitungan menjadi kurang.</p>
  </details>

  <details>
  <summary><h3>B. Membaca aturan kali dari pohon simetris</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan simetri derajat keluar (*out-degree*) setiap tingkat pohon dengan perkalian faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah daun pohon seragam tanpa harus menggambar seluruh cabangnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pohon simetris (*regular tree*): setiap simpul pada kedalaman $i$ memiliki tepat $n_{i+1}$ anak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tingkat ke-$0$ bercabang $n_1$, tiap simpul tingkat $1$ bercabang $n_2$, dan seterusnya, maka $|L| = \prod_{i=1}^d n_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup gambar satu cabang perwakilan dari akar ke daun, catat banyak pilihan di setiap kedalaman, lalu kalikan. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kuis 4 soal benar/salah direpresentasikan oleh pohon biner kedalaman 4; tanpa menggambar 16 daun, kita langsung peroleh $2^4=16$. Latihan: Pohon dengan 3 cabang di akar, tiap simpul tingkat 1 memiliki 5 cabang, dan tiap simpul tingkat 2 memiliki 2 cabang (kunci: $3\times 5\times 2=30$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika derajat keluar berubah-ubah di tingkat yang sama (ditangani Subbab 5.C).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi visual Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira banyak daun adalah jumlah total simpul dalam pohon (akar + simpul dalam + daun).</p>
  </details>

  <details>
  <summary><h3>C. Pohon tak simetris untuk pilihan bergantung</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pohon tidak beraturan ketika banyak pilihan tahap kedua bergantung pada keputusan tahap pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total hasil pohon tak simetris dengan menjumlahkan daun tiap cabang utama.</p>
  <h4>Poin bahasan</h4>
  <p>Cabang terhenti lebih awal (*early termination*); cabang dengan panjang atau faktor berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika akar bercabang ke subpohon $T_1, \dots, T_k$, maka $|L(T)| = \sum_{i=1}^k |L(T_i)|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar cabang tingkat 1. 2) Untuk tiap cabang, periksa aturan lanjutan secara mandiri. 3) Hitung daun di masing-masing subpohon, lalu jumlahkan. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertandingan 'terbaik dari tiga' (maksimal 2 kemenangan) antara tim A dan B. Cabang menang berturut-turut berakhir di kedalaman 2 (AA, BB: 2 daun); cabang lain berakhir di kedalaman 3 (ABA, ABB, BAA, BAB: 4 daun). Total 6 skenario hasil akhir. Latihan: Jika pemain melempar koin: dapat Angka lalu selesai, atau Gambar lalu lempar dadu 6 sisi; hitung total daun (kunci: $1+6=7$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghitung peluang tiap daun dengan bobot probabilitas menjadi milik cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan visualisasi langsung untuk pemisahan kasus Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksakan perkalian pada pohon yang berhenti pada kedalaman berbeda-beda.</p>
  </details>

  <details>
  <summary><h3>D. Pemangkasan cabang terlarang</h3></summary>
  <p><strong>Catatan:</strong> Menghapus jalur yang melanggar syarat soal sedini mungkin agar pohon tetap ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas (*prune*) cabang tidak sah pada pohon keputusan tanpa menghilangkan solusi valid.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pemangkasan: jika simpul perantara sudah melanggar syarat wajib, seluruh subpohon di bawahnya ikut dibuang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika syarat lokal $P$ dilanggar pada kedalaman $i$, jumlah daun sah dari simpul itu adalah 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memperpanjang simpul $v$, uji syarat soal. Jika sudah mustahil terpenuhi, tandai '×' dan hentikan ekspansi. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String biner 3 bit tanpa '00'. Pada bit pertama '0', pilihan '0' di bit kedua langsung dipangkas. Hasil daun sah: 010, 011, 101, 110, 111 (total 5). Latihan: Buat pohon digit dari $\{1,2,3\}$ panjang 3 tanpa digit bersebelahan sama (kunci: $3\times 2\times 2=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemangkasan optimasi (*branch and bound*) menjadi bahasan kursus Algoritma.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi penghitungan dengan pembatasan di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas cabang lebih awal padahal syarat soal masih mungkin dipenuhi di tahap berikutnya (mis. 'minimal satu angka').</p>
  </details>

  <details>
  <summary><h3>E. Memilih urutan tahap yang menyederhanakan pohon</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menukar urutan tahap dapat mengubah pohon tak simetris menjadi jauh lebih rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan variabel yang paling membatasi pada akar pohon untuk meminimalkan jumlah percabangan.</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi jumlah daun terhadap urutan penentuan variabel; heuristik 'pilih yang paling ketat lebih dulu'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan konfigurasi $S$, pohon berdasarkan urutan $(X,Y)$ dan $(Y,X)$ memiliki banyak daun identik $|L_{XY}|=|L_{YX}|=|S|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kedua urutan secara ringkas. Pilih tahap dengan opsi paling sedikit atau syarat paling ketat sebagai akar. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih pasangan $(x,y)$ dengan $x\in\{1..6\}$, $y\in\{1..6\}$, dan $x$ genap serta $y > x$. Memulai dari $x\in\{2,4,6\}$ langsung memangkas setengah pohon sejak akar, menyisakan $4+2+0=6$ daun. Latihan: Cari banyak pasangan $(a,b)$ dengan $a\in\{1,2,3\}$, $b\in\{1,2,3,4,5\}$, $b=2a$ dengan dua urutan pohon (kunci: 2 daun: $(1,2)$ dan $(2,4)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pohon keputusan untuk pembelajaran mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip verifikasi silang Subbab 3.F secara grafis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pohon dari tahap paling bebas sehingga harus menggambar banyak cabang kosong yang nanti dibuang.</p>
  </details>

  <details>
  <summary><h3>F. Batas ukuran pohon dan peralihan ke rumus</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan pohon tidak lagi praktis digambar tangan dan harus beralih ke rumus aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan pohon hanya untuk sketsa pola pada 2–3 tingkat pertama lalu mengekstrapolasi rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Ledakan eksponensial jumlah daun ($q^d$); penggunaan 'pohon skematik' bertitik-titik elipsis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $q=10$ dan $d=4$, jumlah daun $10^4=10.000$ tidak mungkin digambar penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar 2 cabang wakil untuk memastikan struktur lokal konsisten, catat faktor percabangan, lalu hitung totalnya secara aljabar. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk PIN 4 digit dari 0–9 tanpa pengulangan, cukup sketsa cabang '0' punya 9 anak, tiap anak punya 8, tiap cucu punya 7 -> $10\times 9\times 8\times 7 = 5.040$. Latihan: Tentukan berapa banyak daun pohon 5 tahap dengan faktor berturut-turut $2,3,4,5,6$ (kunci: $720$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi struktur data pohon di memori komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan mengalir ke representasi dua dimensi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menggambar puluhan hingga ratusan daun secara manual sehingga rentan hilang fokus dan salah hitung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Tabel kemungkinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan matriks baris-kolom dua dimensi sebagai alternatif pohon untuk memetakan pasangan terurut, mengarsir sel terlarang, dan menghitung subtotal per baris/kolom [S3].</p>

  <details>
  <summary><h3>A. Konstruksi matriks hasil dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel $m \times n$ untuk mewakili produk Kartesian $A \times B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan semua pasangan terurut dari dua himpunan berhingga ke dalam tabel baris-kolom.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks baris = elemen $A$; indeks kolom = elemen $B$; setiap sel $(i,j)$ merepresentasikan satu pasangan unik $(a_i, b_j)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel berukuran $|A| \times |B|$ memiliki tepat $m \cdot n$ sel isi (tidak termasuk baris/kolom judul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis seluruh elemen $A$ sebagai label baris. 2) Tulis seluruh elemen $B$ sebagai label kolom. 3) Isi tiap sel perpotongan dengan pasangan $(a_i,b_j)$ atau nilai turunannya. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasangkan 3 pilihan topping es krim $\times$ 4 pilihan wadah menghasilkan matriks $3\times 4$ berisi 12 sel. Latihan: Susun matriks jumlah mata dua dadu: satu dadu tetrahedron (1–4) dan satu dadu kubus (1–6); berapa total sel? (kunci: $24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efektif untuk tepat dua variabel (2D); tiga variabel atau lebih beralih ke pohon atau rumus aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap dua dimensi untuk diagram pohon Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung baris judul dan kolom judul sebagai bagian dari total pasangan kemungkinan.</p>
  </details>

  <details>
  <summary><h3>B. Penandaan sel terlarang dan diagonal utama</h3></summary>
  <p><strong>Catatan:</strong> Menyaring syarat seperti $a \ne b$, $a < b$, atau $a + b = c$ langsung pada tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai sel yang memenuhi syarat dan menghitung hasilnya secara cepat lewat pola geometris tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Diagonal utama ($i=j$); segitiga atas ($i<j$); segitiga bawah ($i>j$); anti-diagonal ($i+j=\text{konstan}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam tabel $n \times n$, diagonal berisi $n$ sel, segitiga atas berisi $\frac{n(n-1)}{2}$ sel, segitiga bawah $\frac{n(n-1)}{2}$ sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsir sel yang melanggar syarat. Hitung sel tersisa baik secara langsung maupun via $m\cdot n - (\text{sel terlarang})$. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan dua dadu 6 sisi dengan mata dadu berbeda: arsir 6 sel diagonal, tersisa $36-6=30$ sel. Latihan: Pada tabel pasangan $(a,b)$ dengan $a,b \in \{1,2,3,4,5\}$, hitung banyak sel dengan $a < b$ (kunci: $\frac{5\times 4}{2}=10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke pembuktian aljabar umum $\binom{n}{2}$ (milik Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi visual untuk aturan pengurangan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru membedakan syarat $a < b$ (tanpa diagonal) dengan $a \le b$ (dengan diagonal).</p>
  </details>

  <details>
  <summary><h3>C. Subtotal baris, subtotal kolom, dan jumlah total</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jumlah marginal untuk memeriksa konsistensi hasil tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah kejadian menggunakan penjumlahan subtotal baris maupun subtotal kolom dan memverifikasi kesamaannya.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi marginal; identitas $\sum_i R_i = \sum_j C_j = T$ (*row-sum = column-sum*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal $I(i,j)\in\{0,1\}$ penanda sel valid. $R_i=\sum_j I(i,j)$, $C_j=\sum_i I(i,j)$, total $T=\sum_i R_i=\sum_j C_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiap sel valid dengan 1, kosongkan sisanya. Jumlahkan ke kanan untuk $R_i$, ke bawah untuk $C_j$, lalu pastikan kedua jumlah total identik. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel dua dadu 6 sisi dengan jumlah mata $\ge 10$: baris 4 punya 1 sel (4,6), baris 5 punya 2 sel (5,5),(5,6), baris 6 punya 3 sel (6,4),(6,5),(6,6); subtotal baris $=1+2+3=6$. Kolom 4,5,6 memberi $1+2+3=6$. Latihan: Hitung sel $(a,b)$ dengan $a\in\{1..4\}, b\in\{1..4\}$ dan $a+b\le 5$ dengan subtotal baris dan kolom (kunci: $4+3+2+1=10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Matriks probabilitas gabungan dan tabel kontingensi inferensial dibahas di Statistika/Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan metode *double counting* Subbab 3.F dalam format visual tabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi jumlah kolom terhadap jumlah baris sehingga salah catat satu sel tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>D. Tabel dua arah untuk irisan dan komplemen himpunan</h3></summary>
  <p><strong>Catatan:</strong> Memakai tabel kontingensi $2 \times 2$ untuk melacak $|A|$, $|B|$, $|A \cap B|$, dan $|\overline{A\cup B}|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi seluruh sel tabel $2\times 2$ dari informasi sebagian tentang dua himpunan dalam semesta $U$.</p>
  <h4>Poin bahasan</h4>
  <p>Empat sel dasar saling lepas: $A\cap B$, $A\setminus B$, $B\setminus A$, dan $(A\cup B)^c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah baris 1 $= |A|$, baris 2 $= |A^c|$; jumlah kolom 1 $= |B|$, kolom 2 $= |B^c|$; grand total $= |U|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Masukkan angka yang diketahui ke sel atau total pinggir. 2) Cari sel kosong dengan pengurangan $|A|-|A\cap B|$, dst. 3) Verifikasi seluruh baris dan kolom. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 50 mahasiswa, 28 ambil Algoritma ($A$), 24 ambil Basis Data ($B$), dan 10 ambil keduanya. Maka hanya $A=18$, hanya $B=14$, dan tidak keduanya $=50-(18+14+10)=8$. Latihan: Dalam semesta 40 buku, 22 bersampul keras, 15 berbahasa asing, 7 keduanya. Berapa buku bersampul lunak dan berbahasa Indonesia? (kunci: $40-(15+8+7)=10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan tiga kategori ($2\times 2\times 2$) beralih ke diagram Venn 3 lingkaran atau PIE.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan visual tabel ke aturan pengurangan Bab 7 dan kasus irisan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka total $|A|$ langsung ke sel '$A$ saja' padahal $|A|$ masih mencakup $|A\cap B|$.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan efektivitas tabel, pohon, dan rumus</h3></summary>
  <p><strong>Catatan:</strong> Menentukan representasi terbaik berdasarkan jumlah tahap dan ukuran himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara rasional antara daftar, tabel, pohon, atau rumus aljabar untuk suatu masalah hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria pemilihan: jumlah dimensi (2 vs $\ge 3$), simetri cabang, ukuran domain, dan kepadatan syarat terlarang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus tunggal; gunakan aturan praktis: 2 tahap kecil $\to$ tabel; 3–4 tahap asimetris $\to$ pohon; $\ge 4$ tahap atau besar $\to$ rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan tiga uji cepat: apakah ada tepat 2 tahap? Apakah total sel $&lt; 50$? Apakah syarat mudah dilihat secara geometris? [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasangkan 2 dadu 6 sisi paling jelas dengan tabel $6\times 6$; menyusun urutan pertandingan 'terbaik dari tiga' paling jelas dengan pohon; menghitung sandi 8 karakter harus memakai rumus aljabar [S1, S4]. Latihan: Tentukan alat paling efisien untuk (a) kode 6 huruf, (b) memilih 1 kemeja & 1 dasi dari 4 dan 5 opsi (kunci: (a) rumus, (b) tabel/rumus kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi data statistik dan grafik komputer di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan transisi ke aturan pengurangan di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan tabel pada masalah 3 tahap yang menghasilkan irisan dimensi membingungkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Aturan pengurangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini meresmikan prinsip komplemen dan aturan pengurangan dua himpunan (inklusi-eksklusi awal) sebagai strategi ampuh ketika menghitung kejadian yang diinginkan lebih rumit daripada menghitung komplemennya [S1, S3].</p>

  <details>
  <summary><h3>A. Prinsip komplemen pada semesta berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $|A|$ melalui $|U| - |A^c|$ saat himpunan pelengkap jauh lebih sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi komplemen suatu syarat dan memakainya untuk memperoleh jumlah kasus sah.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan semesta $U$; komplemen $A^c = U \setminus A$; partisi biner $U = A \sqcup A^c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $A \cap A^c = \emptyset$ dan $A \cup A^c = U$, berlaku $|A| = |U| - |A^c|$ (*Complement Principle*) [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan semesta $U$ tanpa pembatasan rumit. 2) Negasikan syarat soal untuk merumuskan $A^c$. 3) Hitung $|U|$ dan $|A^c|$, lalu kurangkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berapa string biner panjang 6 yang memuat minimal satu digit '1'? Komplemennya adalah string tanpa '1' sama sekali (hanya '000000', ada 1). Maka $|A| = 2^6 - 1 = 63$. Latihan: Hitung bilangan 3 digit (100–999) yang memiliki minimal satu digit kembar (kunci: $900 - 9\times 9\times 8 = 900 - 648 = 252$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan satu syarat komplemen sederhana; gabungan beberapa larangan ditangani di Bab 7.C–D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami dari aturan jumlah Bab 1 ke pemecahan soal pembatasan Bab 11–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah merumuskan negasi syarat, misalnya menganggap komplemen dari 'minimal satu' adalah 'minimal nol' atau 'semuanya'.</p>
  </details>

  <details>
  <summary><h3>B. Kapan strategi komplemen lebih unggul</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kata kunci seperti 'minimal satu', 'tidak semua', dan 'bukan keduanya' sebagai sinyal kuat metode komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan sebelum berhitung apakah metode langsung atau metode komplemen yang menghasilkan lebih sedikit kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan beban kasus: meminimalkan banyak subkasus saling lepas yang harus dijumlahkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika menghitung $A$ membutuhkan $m$ kasus terpisah sedangkan $A^c$ hanya 1 kasus, gunakan $|U| - |A^c|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah kata kunci negasi dan kasus: 'paling tidak satu dari $k$ syarat' langsung berbalik menjadi 'tidak satu pun dari $k$ syarat'. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 4 huruf kapital (A–Z) yang memuat *paling sedikit satu* huruf vokal. Hitung langsung butuh banyak kasus (1, 2, 3, atau 4 vokal). Komplemen (semua konsonan) hanya 1 kasus: $26^4 - 21^4 = 456.976 - 194.481 = 262.495$. Latihan: Bandingkan jumlah kasus menghitung string terner panjang 5 dengan minimal satu '2' secara langsung vs komplemen (kunci: langsung 5 kasus, komplemen 1 kasus: $3^5 - 2^5 = 211$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika semesta $U$ sendiri belum bisa dihitung secara mudah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 7.A sebagai heuristik pemilihan strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksakan metode komplemen walau $|A^c|$ justru terdiri dari lebih banyak kasus daripada $|A|$.</p>
  </details>

  <details>
  <summary><h3>C. Aturan pengurangan dua himpunan (PIE 2)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $|A \cup B| = |A| + |B| - |A \cap B|$ untuk dua himpunan yang beririsan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kardinalitas gabungan dua himpunan tak saling lepas secara tepat [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Hitung ganda pada elemen $x \in A \cap B$; satu kali pengurangan untuk mengembalikan bobot hitung menjadi 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|A \cup B| = |A| + |B| - |A \cap B|$ (*Subtraction Rule* / *Inclusion-Exclusion* untuk 2 himpunan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan $A$ dan $B$. 2) Hitung $|A|$ dan $|B|$. 3) Hitung elemen yang memenuhi kedua sifat sekaligus ($|A\cap B|$). 4) Evaluasi $|A|+|B|-|A\cap B|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 52 kartu bridge standar, berapa kartu yang merah ($A$, 26) atau kartu wajah ($B$, 12)? Irisan (merah dan wajah) ada 6 (J, Q, K hati dan wajik). Total: $26+12-6=32$ [S3]. Latihan: Hitung string biner panjang 8 yang mulai dengan '1' atau berakhir dengan '00' (kunci: $2^7 + 2^6 - 2^5 = 128+64-32=160$) [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum inklusi-eksklusi untuk $k \ge 3$ himpunan hanya disinggung sebatas batas cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.B dan Subbab 6.D dengan rumus tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan irisan atau justru menambahkan irisan dua kali sehingga hasil jauh membengkak.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung elemen yang gagal kedua syarat (De Morgan)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan aturan pengurangan dua himpunan dengan hukum De Morgan untuk mencari $|A^c \cap B^c|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak elemen semesta yang tidak memenuhi $A$ dan juga tidak memenuhi $B$.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas De Morgan: $A^c \cap B^c = (A \cup B)^c$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|A^c \cap B^c| = |U| - |A \cup B| = |U| - |A| - |B| + |A \cap B|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $|U|$. 2) Hitung $|A|$, $|B|$, dan $|A \cap B|$. 3) Substitusi ke $|U| - |A| - |B| + |A \cap B|$ (perhatikan tanda tambah sebelum $|A\cap B|$). [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di antara bilangan $1$ sampai $100$, berapa yang tidak habis dibagi 2 dan tidak habis dibagi 5? $|U|=100$, $|A|=50$, $|B|=20$, $|A\cap B|=10$. Hasil: $100 - 50 - 20 + 10 = 40$. Latihan: Dari 1 sampai 60, hitung yang tidak habis dibagi 3 maupun 4 (kunci: $60 - 20 - 15 + 5 = 30$).</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke 3 pembagi (fungsi Euler/PIE-3) menjadi bagian Teori Bilangan atau Buku 08–09.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan logika negasi dengan pengurangan kardinalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda menjadi $|U| - |A| - |B| - |A \cap B|$ karena mengira semua suku setelah $|U|$ harus bertanda minus.</p>
  </details>

  <details>
  <summary><h3>E. Hitung selektif: tepat satu dari dua sifat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $|A \triangle B|$ (beda simetris) dari $|A|$, $|B|$, dan $|A \cap B|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah elemen yang memenuhi tepat satu dari dua syarat (eksklusif-atau / XOR).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan antara 'A atau B' inklusif ($A \cup B$) dan 'tepat satu dari A atau B' eksklusif ($A \triangle B$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A \triangle B = (A \setminus B) \cup (B \setminus A)$; $|A \triangle B| = |A| + |B| - 2|A \cap B|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena irisan masuk ke $|A|$ dan ke $|B|$, kurangkan $|A \cap B|$ sebanyak dua kali agar elemen irisan keluar seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 52 kartu standar, banyak kartu merah ATAU wajah tetapi BUKAN keduanya: $26 + 12 - 2(6) = 26$. Latihan: Hitung bilangan 1–30 yang kelipatan 2 atau 3, tetapi bukan keduanya (kunci: $15 + 10 - 2(5) = 15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengertian beda simetris untuk tiga himpunan di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertajam ketelitian bahasa soal dibandingkan Subbab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengurangkan sekali ($|A|+|B|-|A\cap B|$) sehingga elemen irisan masih tetap terhitung satu kali.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi hasil pengurangan terhadap hasil negatif</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi ketidaksamaan $|A \cap B| \le \min(|A|, |B|)$ dan batas $|A \cup B| \le |U|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi data soal yang mustahil atau salah hitung melalui uji batas pengurangan.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kelayakan angka dalam soal hitung: seluruh 4 sel diagram Venn 2 himpunan harus $\ge 0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat nilai wajib taknegatif: $|A\cap B|\ge 0$, $|A|-|A\cap B|\ge 0$, $|B|-|A\cap B|\ge 0$, $|U|-|A\cup B|\ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menyimpulkan jawaban, substitusikan kembali angka ke empat sel terpisah dan cek tidak ada bilangan negatif. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kelompok 30 orang, klaim '$|A|=22, |B|=18, |A\cap B|=5$' mustahil karena $|A\cup B|=22+18-5=35 > 30$. Latihan: Tentukan nilai minimum yang mungkin bagi $|A\cap B|$ jika $|U|=40, |A|=27, |B|=25$ (kunci: $27+25-40=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi linier untuk batas multihimpunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan melengkapi perangkat kendali mutu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil akhir yang positif padahal salah satu sel tersembunyi (seperti 'hanya A' atau 'tidak keduanya') bernilai negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Syarat saling lepas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperdalam analisis kelengkapan dan keterpisahan dalam pemecahan kasus agar aturan jumlah bekerja tanpa kebocoran atau tumpang tindih [S1, S2].</p>

  <details>
  <summary><h3>A. Pengujian dua syarat sekaligus: terpisah dan lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menguji dua pilar partisi secara sistematis pada setiap pemecahan masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa sekumpulan subkasus sekaligus saling lepas dan mencakup 100% semesta.</p>
  <h4>Poin bahasan</h4>
  <p>Beda antara *saling lepas* (tidak ada tumpang tindih) dan *lengkap* (tidak ada yang terlewat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga $\{C_1,\dots,C_k\}$ sah untuk aturan jumlah jika: (1) $\forall i\ne j,\, C_i\cap C_j = \emptyset$, dan (2) $\bigcup_{i=1}^k C_i = S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel cek dua kolom: kolom 1 bukti kontradiksi untuk tiap pasangan $(C_i,C_j)$, kolom 2 argumen setiap elemen $s\in S$ jatuh ke minimal satu $C_i$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk bilangan bulat $n$, kasus '$n < 0$', '$n = 0$', '$n > 0$' saling lepas dan lengkap. Jika kasus '$n=0$' dihilangkan, kasus tetap saling lepas tetapi *tidak* lengkap. Latihan: Evaluasi kasus '$n$ kelipatan 2' dan '$n$ kelipatan 3' untuk bilangan 1–12 (kunci: tidak saling lepas karena 6 & 12; tidak lengkap karena 1,5,7,11).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep partisi himpunan sebagai relasi ekuivalensi formal dibahas di Buku 25–26 cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan disiplin Subbab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kalimat yang terdengar berlawanan (misalnya 'semua genap' dan 'semua ganjil') mencakup seluruh himpunan padahal masih ada kasus campuran 'sebagian genap sebagian ganjil'.</p>
  </details>

  <details>
  <summary><h3>B. Memilih variabel pemartisian terbaik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kasus yang semula beririsan menjadi saling lepas lewat penentuan kriteria pembeda tunggal (*single partition key*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sifat unik (misalnya posisi pertama munculnya angka 0) sebagai dasar partisi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemartisian menurut indeks *pertama* atau *terakhir* kemunculan suatu pola; eliminasi irisan secara struktural.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal $C_i =$ 'elemen pertama yang memenuhi syarat $P$ berada di posisi tepat $i$'. Karena posisi pertama bersifat unik, $C_i \cap C_j = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti label 'mengandung $P$ di posisi $i$' menjadi 'posisi **pertama** yang mengandung $P$ adalah $i$' untuk menjamin keterpisahan. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String biner panjang 4 yang memuat minimal satu '0'. Partisi menurut posisi *pertama* '0': pos 1 ($2^3=8$), pos 2 ($1\times 2^2=4$), pos 3 ($1\times 1\times 2=2$), pos 4 ($1=1$). Total $8+4+2+1=15$. Cocok dengan $2^4-1=15$. Latihan: Lakukan partisi serupa untuk string biner panjang 3 dengan minimal satu '1' (kunci: $4+2+1=7$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penguraian rekurensi dari partisi posisi pertama menjadi bahasan cabang Rekursi (Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan teknik profesional untuk mencegah kesalahan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kriteria 'memuat 0 di posisi $i$' yang langsung membuat string seperti '0011' masuk ke kasus 1 sekaligus kasus 2.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah irisan menjadi subkasus eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi dua sifat umum $A, B$ menjadi tiga blok saling lepas: $A\setminus B$, $B\setminus A$, dan $A\cap B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan $A \cup B$ menjadi tepat tiga komponen yang tidak pernah beririsan.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi disjunktif (*disjoint union*): $A \cup B = (A \setminus B) \sqcup (B \setminus A) \sqcup (A \cap B)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A$ dan $B$ diketahui dan $|A\cap B|$ dihitung lebih mudah, setiap blok dapat dicari satu per satu dan dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari irisan $A\cap B$. 2) Hitung bagian eksklusif $A\setminus B$ dan $B\setminus A$. 3) Pastikan ketiga blok tak beririsan lalu jumlahkan. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String panjang 3 dari $\{0,1\}$ yang mulai '0' ($A$) atau berakhir '1' ($B$). Blok 1 (mulai 0, akhir 0): 2 (`000,010`). Blok 2 (mulai 1, akhir 1): 2 (`101,111`). Blok 3 (mulai 0, akhir 1): 2 (`001,011`). Total $2+2+2=6$. Latihan: Pecah kelipatan 3 atau 4 dalam $\{1..24\}$ menjadi tiga blok eksklusif lalu jumlahkan (kunci: $6+4+2=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan langsung dari Bab 7 ke audit kesalahan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan diagram Venn dua himpunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung blok ketiga ($A\cap B$) ketika sudah selesai menghitung blok 'hanya $A$' dan 'hanya $B$'.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria kasus berdasar rentang numerik tak tumpang tindih</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas interval (tanda $<$ lawan $\le$) tidak menyebabkan nilai batas masuk dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas rentang bilangan bulat maupun kontinu tanpa duplikasi atau celah pada titik sambung.</p>
  <h4>Poin bahasan</h4>
  <p>Interval setengah terbuka $[a, b)$ dan tertutup diskret $\{a,\dots,b\}$; kesalahan *off-by-one* di titik batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak bilangan bulat dalam $\{a, a+1, \dots, b\}$ adalah $b - a + 1$ (untuk $a \le b$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membagi $\{1,\dots,N\}$ di titik $m$, gunakan $\{1,\dots,m\}$ dan $\{m+1,\dots,N\}$ sehingga $(m)+(N-m)=N$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi skor 0 sampai 100 menjadi $<60$ (0–59: 60 nilai) dan $\ge 60$ (60–100: 41 nilai). Total $60+41=101$ (karena 0 ikut terhitung). Latihan: Berapa bilangan bulat antara 25 dan 40 inklusif? (kunci: $40-25+1=16$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis integral kontinu dan distribusi probabilitas berada di Kalkulus/Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi kesalahan batas yang kerap muncul pada soal digit Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung banyak bilangan bulat dari $a$ sampai $b$ sebagai $b-a$ saja (lupa menambahkan 1 untuk menyertakan ujung pertama).</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit sebelum menjumlah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan daftar periksa ringkas tiga pertanyaan sebelum menerapkan tanda $+$ antar-nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring kesalahan pemecahan kasus sebelum hasil akhir dijumlahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga uji pra-penjumlahan: (1) Bisakah satu objek berada di dua kategori? (2) Adakah objek sah yang belum masuk? (3) Apakah setiap kategori menghitung jenis objek yang sama?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kesamaan tipe elemen: kita hanya boleh menjumlah $|A| + |B|$ jika elemen $A$ dan elemen $B$ adalah objek sejenis dalam semesta yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan secara berurutan: apakah beririsan? Apakah ada yang ketinggalan? Apakah satuannya sama (mis. sama-sama string 3 digit)?. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Salah menjumlah 'banyak memilih 1 baju' (5) + 'banyak memilih 1 celana' (4) = 9 jika pertanyaannya meminta *setelan lengkap* (bukan satu potong pakaian). Latihan: Evaluasi apakah sah menjumlah banyak jalur kota A–B (3) dan banyak jalur kota B–C (4) untuk perjalanan A–B–C (kunci: tidak sah, harus dikali $3\times 4=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi pintu masuk langsung ke pembahasan mendalam kesalahan di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Meringkas seluruh Bab 8 menjadi kebiasaan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlah dua angka semata-mata karena muncul berurutan di kalimat soal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kesalahan menjumlah kasus beririsan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara klinis pola hitung ganda yang paling sering terjadi saat aturan jumlah dipakai pada himpunan yang ternyata beririsan, lengkap dengan protokol koreksinya [S1, S3].</p>

  <details>
  <summary><h3>A. Anatomi kesalahan hitung ganda dua kategori</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis mengapa $|A|+|B|$ melampaui ukuran sebenarnya tepat sebesar $|A\cap B|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan secara persis elemen mana yang terhitung dua kali pada sebuah perhitungan yang keliru.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi indeks bobot hitung; bukti aljabar sederhana $|A|+|B| = |A\cup B| + |A\cap B|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hitung ganda: $\text{Galat} = (|A|+|B|) - |A\cup B| = |A\cap B|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari minimal satu saksi $x$ yang muncul di kedua daftar. 2) Definisikan seluruh himpunan irisan $A\cap B$. 3) Kurangkan $|A\cap B|$ sekali. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung kartu 'As atau Sekop' dengan $4 + 13 = 17$ salah karena **As Sekop** masuk di daftar As dan di daftar Sekop. Galat $=1$, hasil benar $=16$. Latihan: Tunjukkan saksi hitung ganda saat menjumlah bilangan 1–20 yang habis dibagi 2 atau 4 (kunci: semua kelipatan 4; $|A|=10, |B|=5, |A\cap B|=5$, hasil benar $10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembobotan berulang pada multihimpunan (milik Buku 02/05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi diagnosa balik bagi Subbab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira besar galat selalu 1 atau 2 padahal bisa sebesar seluruh himpunan yang lebih kecil (saat $B \subseteq A$).</p>
  </details>

  <details>
  <summary><h3>B. Jebakan kategori bersarang (himpunan bagian)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ekstrem ketika $B \subseteq A$ sehingga menjumlah $|A|+|B|$ hampir menggandakan hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi hubungan inklusi $B \subseteq A$ dan langsung menyimpulkan $|A\cup B| = |A|$.</p>
  <h4>Poin bahasan</h4>
  <p>Absorpsi gabungan: $B \subseteq A \implies A \cup B = A$ dan $A \cap B = B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|A| + |B| - |A \cap B| = |A| + |B| - |B| = |A|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah setiap elemen $B$ otomatis memenuhi sifat $A$. Jika ya, abaikan $B$ dalam perhitungan gabungan. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak bilangan bulat $1..50$ yang habis dibagi 3 ($A$, 16) atau habis dibagi 6 ($B$, 8). Karena setiap kelipatan 6 pasti kelipatan 3 ($B \subseteq A$), total tetap 16, bukan 24. Latihan: Banyak persegi ($B$) atau persegi panjang ($A$) dalam sebuah katalog bangun datar berisi 25 persegi panjang termasuk 7 persegi (kunci: $25$, bukan $32$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan hirarki taksonomi penuh berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori himpunan dasar ke kewaspadaan hitung ganda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung subkategori khusus sebagai kategori tambahan terpisah yang berdiri di samping kategori induknya.</p>
  </details>

  <details>
  <summary><h3>C. Hitung ganda pada pemilihan 'tepat satu' vs 'minimal satu'</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesalahan pada soal kombinatorial bertipe 'mengandung tepat satu $X$' dan 'mengandung minimal satu $X$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki perhitungan yang salah akibat memperlakukan syarat 'minimal satu' seolah posisi kemunculannya selalu unik.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klasik: memilih 1 kartu hati lalu 1 kartu lain berbeda dari dek 52 kartu ($13\times 51$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pasangan $(c_1, c_2)$ dengan $c_1 \in \text{Hati}$, pasangan `(2 Hati, 5 Hati)` terhitung dua kali jika soal tak membedakan urutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kasus 'tepat satu hati' ($13 \times 39$ berurut) dari kasus 'dua hati' ($13 \times 12$ berurut) sehingga tak ada tumpang tindih. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun kode 2 huruf dari $\{A,B,C\}$ yang memuat minimal satu 'A'. Kesalahan klasik: 'A di pos 1 (3) + A di pos 2 (3) = 6'. Irisan `'AA'` terhitung dua kali! Jawaban benar: $3 + 3 - 1 = 5$. Latihan: Perbaiki klaim 'string biner panjang 4 dengan minimal satu 0 berjumlah $4 \times 8 = 32$' (kunci: salah, melebihi $2^4=16$; benar $16-1=15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi umum masalah 'paling sedikit $k$' dikaji lebih lanjut di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 8.B dan 7.A dengan contoh galat nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan 'banyak posisi yang bisa diisi syarat' dengan 'sisa posisi bebas' tanpa memeriksa kasus ketika syarat muncul di lebih dari satu posisi.</p>
  </details>

  <details>
  <summary><h3>D. Galat dari pemakaian dua atribut berbeda</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi tumpang tindih ketika satu kelompok dibagi menurut atribut A (mis. warna) sekaligus atribut B (mis. ukuran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan pencampuran kriteria klasifikasi dalam satu penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat satu sumbu klasifikasi (*single-axis partition*); perbandingan dengan tabel kontingensi Bab 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan atribut $X$ dan $Y$ yang tidak saling lepas mewajibkan koreksi $|X\cap Y|$ atau pemecahan ke tabel $|X|\times |Y|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap kategori memakai atribut pemilah yang sama. Jika berbeda, pindahkan ke matriks $2\times 2$ sebelum menjumlah. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang manajer menjumlah '12 proyek mendesak' + '15 proyek beranggaran besar' = 27 proyek aktif, padahal 6 proyek sekaligus mendesak dan beranggaran besar. Total nyata: $12+15-6=21$. Latihan: Dalam survei, 18 memilih kopi dan 11 memilih gula, padahal 9 memilih kopi bergula; hitung total responden yang memilih minimal salah satunya (kunci: $20$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan analisis data multivariat bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung dengan tabel $2\times 2$ Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jumlah berdasarkan warna, ukuran, dan lokasi dalam satu kolom penjumlahan tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur forensik memperbaiki perhitungan yang sudah salah</h3></summary>
  <p><strong>Catatan:</strong> Mengikuti langkah sistematis untuk mengaudit solusi yang dicurigai berhitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi sumber kesalahan dalam jawaban orang lain dan menuliskan koreksi yang dapat dibuktikan.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah forensik: (1) uji batas semesta, (2) uji kasus kecil eksplisit, (3) temukan saksi duplikat, (4) tulis ulang partisi bersih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saksi $x$ disebut duplikat jika ia tercatat lebih dari 1 kali pada skema penghitungan yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan langsung mengganti rumus. Tunjukkan satu contoh konkret $x$ yang terhitung ganda, jelaskan mengapa prosedur semula menghitungnya dua kali, lalu perbaiki. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 2 buah dadu, seseorang menjawab 'ada $6+6=12$ hasil yang memuat angka 6'. Uji saksi: `(6,6)` muncul di kedua kelompok 'dadu 1 = 6' dan 'dadu 2 = 6'. Koreksi: $6+6-1=11$. Latihan: Audit klaim 'banyak bilangan 2 digit (10–99) yang memuat digit 5 adalah $9+10=19$' (kunci: `55` ganda; benar $9+10-1=18$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk galat yang disebabkan kekurangan hitung (*undercounting*).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kemampuan tinjauan sejawat (*peer audit*) matematis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoreksi angka akhir saja tanpa memverifikasi apakah metode perbaikannya tetap bebas galat pada kasus lebih besar.</p>
  </details>

  <details>
  <summary><h3>F. Bandingkan irisan dua himpunan vs tiga himpunan (pengantar batas)</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan mengapa rumus $|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|$ masih salah tanpa suku $+|A\cap B\cap C|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alasan di balik suku koreksi ketiga pada PIE-3 agar tidak memotong rumus secara keliru.</p>
  <h4>Poin bahasan</h4>
  <p>Pelacakan bobot hitung elemen $x \in A \cap B \cap C$: masuk $+3$, dikurangi $-3$, sehingga menjadi $0$ bila tak ditambah $+1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|A\cup B\cup C| = |A|+|B|+|C| - (|A\cap B|+|A\cap C|+|B\cap C|) + |A\cap B\cap C|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak kontribusi satu elemen di irisan pusat melalui setiap suku: $1+1+1-1-1-1+1 = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1 hingga 30, bilangan habis dibagi 2 (15), 3 (10), atau 5 (6). Irisan ganda: 6 (5), 10 (3), 15 (2). Irisan tiga: 30 (1). Total: $15+10+6 - (5+3+2) + 1 = 22$. Latihan: Lacak bobot elemen `30` apabila suku $+1$ dihilangkan (kunci: $3-3=0$, terbuang).</p>
  <h4>Batas Cakupan</h4>
  <p>Buku ini membatasi aplikasi utama pada 2 himpunan; PIE umum dipelajari di buku kombinatorika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sekaligus memberi peringatan batas cakupan yang jelas sebelum Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pola dari 2 himpunan lalu langsung mengurangkan seluruh irisan ganda untuk 3 himpunan tanpa mengembalikan irisan pusat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Aturan jumlah pada penyusunan digit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aturan jumlah dan aturan kali secara terpadu pada penyusunan bilangan bulat basis 10 dengan syarat digit depan, paritas, dan panjang berbeda [S1].</p>

  <details>
  <summary><h3>A. Pembedaan bilangan valid dan string digit</h3></summary>
  <p><strong>Catatan:</strong> Membedakan aturan digit terdepan nol pada bilangan bulat ($d_1 \ne 0$) dibandingkan kode digit ($d_1$ boleh $0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan himpunan pilihan digit pertama yang tepat sesuai konteks 'bilangan' versus 'kode/PIN'.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan digit $D = \{0,1,\dots,9\}$ ($|D|=10$) versus $D^* = \{1,\dots,9\}$ ($|D^*|=9$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan $k$ digit: $d_1 \in D^*$, $d_2,\dots,d_k \in D$ sehingga berjumlah $9 \cdot 10^{k-1}$. Kode $k$ digit: $10^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah `'042'` dianggap bilangan 2 digit (42) atau kode 3 digit sah. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak bilangan asli 4 digit adalah $9 \times 10^3 = 9.000$ (dari 1000 sampai 9999), sedangkan banyak kode loker 4 digit adalah $10^4 = 10.000$. Latihan: Hitung banyak bilangan asli 5 digit yang seluruh digitnya boleh berulang (kunci: $9 \times 10^4 = 90.000$).</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi basis biner dan heksadesimal dikaji ringkas hanya jika relevan; konversi bilangan menjadi bahasan Sistem Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka penerapan praktis Bab 1–9 pada objek numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $10^k$ untuk menghitung bilangan $k$ digit sehingga bilangan berawal nol seperti 0123 ikut terhitung.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung bilangan dengan jumlah digit berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan jumlah untuk menghitung bilangan dalam rentang 'paling banyak $k$ digit' atau 'antara $a$ dan $b$ digit'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memartisi rentang nilai bilangan bulat menurut banyak digitnya tanpa tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Partisi berdasarkan panjang: 1 digit ($9$), 2 digit ($90$), 3 digit ($900$), dst.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak bilangan asli dengan paling banyak $k$ digit (1 sampai $10^k - 1$) adalah $\sum_{j=1}^k 9 \cdot 10^{j-1} = 10^k - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah per panjang digit, hitung tiap kelas dengan aturan kali, lalu jumlahkan dengan aturan jumlah. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan asli kurang dari 1000: 1 digit (9) + 2 digit (90) + 3 digit (900) = 999. Latihan: Hitung bilangan asli antara 10 dan 9999 yang semua digitnya berasal dari $\{2,4,6,8\}$ (kunci: $4^2 + 4^3 + 4^4 = 16+64+256=336$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan negatif dan desimal berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan Subbab 3.D khusus untuk nilai numerik tanpa nol di depan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung bilangan 'paling banyak 3 digit' sebagai $9 \times 10^2 = 900$ sehingga bilangan 1 dan 2 digit terbuang.</p>
  </details>

  <details>
  <summary><h3>C. Syarat digit satuan: genap, ganjil, dan kelipatan 5</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan bilangan berdasarkan digit terakhir untuk memisahkan kasus terlarang nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bilangan $k$ digit (dengan atau tanpa pengulangan) yang habis dibagi 2 atau 5.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbagian oleh 2 ($d_k \in \{0,2,4,6,8\}$); keterbagian oleh 5 ($d_k \in \{0,5\}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa pengulangan digit, syarat $d_1 \ne 0$ dan $d_k$ tertentu berinteraksi bila $0$ termasuk calon $d_k$. Pecah menjadi 2 kasus saling lepas: $d_k = 0$ dan $d_k \ne 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kasus $d_k = 0$ (digit nol sudah terpakai, $d_1$ bebas 9 opsi). 2) Kasus $d_k \ne 0$ ($d_1$ tak boleh 0 dan tak boleh sama dengan $d_k$, jadi 8 opsi). 3) Jumlahkan keduanya. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 3 digit berbeda yang genap. Kasus $d_3=0$: $9 \times 8 \times 1 = 72$. Kasus $d_3 \in \{2,4,6,8\}$: $4 \times 8 \times 8 = 256$. Total $72 + 256 = 328$. Latihan: Hitung bilangan 3 digit berbeda yang habis dibagi 5 (kunci: akhiran 0 ada $9\times 8=72$, akhiran 5 ada $8\times 8=64$; total $136$).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji keterbagian modular lanjut (mis. habis dibagi 3, 7, 11) masuk cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pemisahan kasus Subbab 3.C ke soal klasik penyusunan digit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi slot $d_3$ dengan 5 opsi genap lalu langsung mengisi $d_1$ dengan 8 opsi tanpa memisahkan kasus ketika $d_3 = 0$.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung bilangan yang mengandung tepat satu digit khusus</h3></summary>
  <p><strong>Catatan:</strong> Memecah posisi digit khusus menjadi subkasus saling lepas menurut posisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bilangan $k$ digit yang memuat tepat satu kemunculan sebuah digit sasaran (mis. angka 7).</p>
  <h4>Poin bahasan</h4>
  <p>Pemartisian menurut posisi tunggal digit sasaran: posisi 1 ($d_1=7$) berbeda faktor dengan posisi $2..k$ (karena $d_1 \ne 0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan 3 digit dengan tepat satu digit 7: pos 1 ($1\times 9\times 9=81$), pos 2 ($8\times 1\times 9=72$), pos 3 ($8\times 9\times 1=72$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh kasus posisi tunggal secara saling lepas: $81 + 72 + 72 = 225$. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 digit (nol di depan boleh) yang memuat tepat satu digit '9': karena tidak ada larangan nol di depan, 3 posisi simetris sehingga $3 \times (1 \times 9 \times 9) = 243$. Bandingkan dengan bilangan 3 digit (225) akibat larangan $d_1=0$. Latihan: Hitung bilangan 4 digit yang memuat tepat satu digit '0' (kunci: 0 tak boleh di depan, jadi 3 posisi $\times 9^3 = 3\times 729 = 2.187$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus 'minimal $r$ digit khusus' dengan $r \ge 2$ dan $k$ besar, gunakan distribusi binomial di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan jumlah dengan kesimetrisan posisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kasus $d_1=7$ dengan kasus $d_2=7$ pada bilangan bulat sehingga faktor $d_1$ keliru dipakai 9 (bukan 8).</p>
  </details>

  <details>
  <summary><h3>E. Palindrom numerik dan simetri digit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan palindrom dengan memodelkan separuh digit bebas yang menentukan separuh sisanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak palindrom $k$ digit menggunakan aturan kali pada posisi bebas saja.</p>
  <h4>Poin bahasan</h4>
  <p>Palindrom: string digit yang sama dibaca dari kiri maupun kanan ($d_i = d_{k+1-i}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak digit bebas untuk palindrom panjang $k$ adalah $\lceil k/2 \rceil$; untuk bilangan bulat $d_1 \in \{1..9\}$ dan digit bebas sisanya $\in \{0..9\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $\lceil k/2 \rceil$ digit paruh kiri (termasuk digit tengah bila $k$ ganjil). Banyak palindrom $= 9 \cdot 10^{\lceil k/2 \rceil - 1}$. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Palindrom 5 digit ($d_1 d_2 d_3 d_2 d_1$): pilih $d_1$ (9), $d_2$ (10), $d_3$ (10), sisanya terkunci. Total $9\times 10\times 10 = 900$. Latihan: Hitung banyak palindrom 6 digit yang habis dibagi 5 (kunci: $d_1=d_6=5$ terkunci 1 cara, $d_2,d_3$ bebas 10 cara -> $1\times 10\times 10=100$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat primality bilangan palindrom.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum berpindah ke penyusunan kata sandi alfanumerik di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan juga pilihan untuk digit cerminan di paruh kanan, padahal digit tersebut sudah ditentukan sepenuhnya oleh paruh kiri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Aturan kali pada kata sandi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aturan kali, jumlah, dan komplemen pada pembentukan kata sandi, kode OTP, dan pengenal sistem di ilmu komputer [S1, S2].</p>

  <details>
  <summary><h3>A. Ruang kata sandi alfanumerik dengan pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total kemungkinan kata sandi untuk panjang tetap dari gabungan set karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran ruang kata sandi berdasarkan alfabet yang diizinkan dan panjang string.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran alfabet: huruf kecil (26), huruf besar (26), digit (10), simbol khusus (mis. 8 atau 32); kepekaan huruf (*case sensitivity*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk panjang $L$ dan alfabet total $|\Sigma| = q$, ruang kata sandi $= q^L$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan ukuran subalfabet yang saling lepas untuk memperoleh $q$. 2) Pangkatkan dengan panjang $L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata sandi 6 karakter yang peka huruf besar-kecil dari huruf (52) dan digit (10): $q=62$, total $62^6 = 56.800.235.584$. Latihan: Bandingkan jumlah kata sandi 4 karakter dari digit saja ($10^4$) dengan huruf kecil + digit ($36^4$) (kunci: $10.000$ vs $1.679.616$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan serangan *brute-force* praktis dan laju *hash* berada di cabang Keamanan Siber.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 2.C dan 3.B pada sistem pengenal nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan jumlah huruf (menjadi 52) ketika soal menyatakan kata sandi peka terhadap huruf besar dan kecil.</p>
  </details>

  <details>
  <summary><h3>B. Kata sandi dengan panjang dalam rentang tertentu</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan aturan kali dan aturan jumlah saat panjang kata sandi boleh berada di antara $L_{\min}$ dan $L_{\max}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jumlah total kata sandi untuk rentang panjang dan mengevaluasinya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Gabungan saling lepas panjang string $\Sigma^{L_{\min}} \sqcup \dots \sqcup \Sigma^{L_{\max}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= \sum_{L=L_{\min}}^{L_{\max}} q^L = q^{L_{\min}} \cdot \frac{q^{L_{\max}-L_{\min}+1}-1}{q-1}$ ($q \ne 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung masing-masing panjang sebagai kasus terpisah, lalu jumlahkan dengan aturan jumlah. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata sandi panjang 2 sampai 4 dari alfabet 26 huruf kecil: $26^2 + 26^3 + 26^4 = 676 + 17.576 + 456.976 = 475.228$. Latihan: PIN perbankan boleh 4 atau 6 digit desimal (kunci: $10^4 + 10^6 = 1.010.000$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan kata sandi berbasis entropi Shannon (milik cabang Teori Informasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung pola Subbab 3.D ke domain keamanan akun.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung panjang maksimum $q^{L_{\max}}$ dan mengabaikan kata sandi yang lebih pendek dari batas maksimum.</p>
  </details>

  <details>
  <summary><h3>C. Syarat wajib minimal satu digit atau karakter khusus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip komplemen untuk menghitung kata sandi yang wajib memuat minimal satu digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak kata sandi valid dengan syarat 'minimal satu digit' tanpa terjebak hitung ganda [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Semesta $U$ = semua karakter; komplemen $A^c$ = tanpa satu pun digit (hanya huruf/simbol).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal alfabet huruf (26) + digit (10) = 36, panjang $L$. Total wajib minimal 1 digit $= 36^L - 26^L$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $|U| = q^L$. 2) Hapus digit dari alfabet untuk memperoleh $|A^c| = (q - 10)^L$. 3) Kurangkan $|U| - |A^c|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata sandi 5 karakter dari huruf kecil + digit yang memuat minimal satu digit: $36^5 - 26^5 = 60.466.176 - 11.881.376 = 48.584.800$. Latihan: Kode akses 4 karakter dari huruf kapital (26) dan simbol `@#$` (3) dengan minimal satu simbol (kunci: $29^4 - 26^4 = 707.281 - 456.976 = 250.305$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk dua syarat 'minimal satu' sekaligus (mis. wajib huruf besar dan wajib digit), gunakan PIE-2 di Subbab 11.D.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan langsung metode komplemen Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih satu posisi untuk digit ($L \times 10 \times 36^{L-1}$), yang merupakan hitung ganda berat.</p>
  </details>

  <details>
  <summary><h3>D. Dua syarat wajib sekaligus dengan pengurangan PIE-2</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kata sandi yang wajib memuat minimal satu huruf besar *dan* minimal satu digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hukum De Morgan dan aturan pengurangan dua himpunan pada aturan keamanan kata sandi.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen dari '$A$ dan $B$' adalah '$A^c$ atau $B^c$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal total alfabet $q$, tanpa huruf besar $q_1$, tanpa digit $q_2$, tanpa keduanya $q_{12}$. Total $= q^L - q_1^L - q_2^L + q_{12}^L$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan $q, q_1, q_2, q_{12}$. 2) Evaluasi $|A^c \cup B^c| = q_1^L + q_2^L - q_{12}^L$. 3) Kurangkan dari $q^L$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sandi 3 karakter dari `{a,b}` (2 kecil), `{A,B}` (2 besar), `{1,2}` (2 digit), $q=6$. Wajib minimal satu besar DAN minimal satu digit: $6^3 - 4^3 - 4^3 + 2^3 = 216 - 64 - 64 + 8 = 96$. Latihan: Uji apakah rumus bekerja benar untuk $L=1$ (kunci: $6-4-4+2=0$, benar karena panjang 1 tak bisa memuat dua jenis berbeda).</p>
  <h4>Batas Cakupan</h4>
  <p>Tiga syarat wajib sekaligus (besar, kecil, digit) membutuhkan PIE-3.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 7.D dengan studi kasus nyata Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $(q_1^L + q_2^L)$ dari $q^L$ tanpa menambahkan kembali $q_{12}^L$, sehingga sandi yang hanya berisi huruf kecil terkurangkan dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Kata sandi tanpa pengulangan karakter dan karakter berurutan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan larangan 'tidak boleh ada karakter sama sama sekali' dari 'tidak boleh dua karakter bersebelahan sama'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor pilihan slot dengan tepat untuk kedua jenis larangan pengulangan.</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa pengulangan global ($q(q-1)(q-2)\cdots$) vs tanpa pengulangan bersebelahan ($q(q-1)^{L-1}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Global (panjang $L \le q$): $\prod_{i=0}^{L-1} (q - i)$. Bersebelahan saja: $q \cdot (q-1)^{L-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk larangan global, kurangi pilihan 1 setiap kali melangkah. Untuk larangan bersebelahan, pilihan slot ke-$i$ hanya menghindari karakter di slot ke-$(i-1)$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 4 huruf dari `{A,B,C,D,E}` ($q=5$). Tanpa pengulangan global: $5\times 4\times 3\times 2 = 120$. Tanpa pengulangan bersebelahan: $5\times 4\times 4\times 4 = 320$. Latihan: Hitung string biner panjang 5 tanpa dua bit sama bersebelahan (kunci: $2\times 1^4 = 2$, yaitu `01010` dan `10101`).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus notasi faktorial $P(n,r)$ dibahas lengkap pada Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ketelitian baca kata kunci 'berulang' vs 'berurutan sama'.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus tanpa pengulangan global pada soal yang hanya melarang dua karakter bertetangga sama.</p>
  </details>

  <details>
  <summary><h3>F. Format pengenal terstruktur: plat nomor, IPv4, dan kode pos</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ruang pengenal nyata yang tersusun atas beberapa segmen berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas sistem penomoran nyata dan memperkirakan apakah cukup bagi suatu populasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Segmen independen (prefix + tengah + suffix); konversi jumlah bit alamat ke jumlah host total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alamat IPv4 memiliki 4 oktet masing-masing 8 bit ($2^8=256$ nilai), total $2^{32} = 4.294.967.296$ alamat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah kode menjadi segmen-segmen independen, hitung kapasitas tiap segmen, lalu kalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Plat nomor berformat 2 huruf kapital diikuti 3 digit angka (huruf I dan O dilarang, digit pertama tak boleh 0): $(24^2) \times (9 \times 10 \times 10) = 576 \times 900 = 518.400$ plat. Latihan: Format kode inventaris 1 huruf (A–F), tanda hubung, 2 digit ganjil (1,3,5,7,9), 1 huruf vokal (kunci: $6 \times 5 \times 5 \times 5 = 750$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengalamatan *subnetting* CIDR dan alamat khusus IPv4 dipelajari di Jaringan Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan aplikasi sistem skala nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda pemisah tetap seperti `-` atau spasi sebagai pilihan acak yang ikut mengalikan hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Menghitung dengan pembatasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penggabungan aturan jumlah, kali, dan komplemen saat beberapa posisi mendapat syarat berbeda secara bersamaan.</p>

  <details>
  <summary><h3>A. Prinsip mengisi posisi paling terbatasi lebih dulu</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan heuristik prioritas slot agar faktor pilihan di setiap langkah tidak berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan pengisian slot yang tepat pada soal dengan pembatasan posisi tanpa pengulangan.</p>
  <h4>Poin bahasan</h4>
  <p>Slot ketat (*constrained slot*) memiliki himpunan pilihan lebih kecil dibandingkan slot bebas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pengisian slot $\pi(1), \pi(2), \dots, \pi(k)$ sah jika $|A_{\pi(i)}|$ konstan terlepas dari pilihan sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar jumlah kandidat sah untuk tiap slot. 2) Urutkan dari yang paling sedikit kandidatnya. 3) Isi satu per satu dan kurangi opsi slot berikutnya bila ada elemen bersama. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun kode 3 huruf berbeda dari `{A,B,C,D,E}` dengan huruf *terakhir* harus vokal (`A` atau `E`). Isi slot 3 dulu (2 cara), lalu slot 1 (4 sisa), lalu slot 2 (3 sisa): $2\times 4\times 3 = 24$. Latihan: Susun kode 4 digit berbeda dari `{0,1,2,3,4}` dengan syarat digit pertama 1 atau 2 (kunci: $2\times 4\times 3\times 2=48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus beberapa slot ketat yang saling tumpang tindih membutuhkan pemisahan kasus (Subbab 12.B).</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan intuisi Subbab 5.E ke dalam prosedur aljabar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi slot bebas lebih dulu (mis. slot 1 dengan 5 opsi) lalu bingung menentukan sisa vokal pada slot terakhir.</p>
  </details>

  <details>
  <summary><h3>B. Pembatasan tumpang tindih pada dua posisi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memecah kasus ketika elemen yang diizinkan di posisi A juga boleh dipakai di posisi B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dengan benar saat dua slot memiliki syarat keanggotaan yang beririsan tanpa pengulangan.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan syarat $S_1$ dan $S_2$ dengan $S_1 \cap S_2 \ne \emptyset$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah slot 1 menjadi $(S_1 \setminus S_2)$ dan $(S_1 \cap S_2)$ agar banyak pilihan slot 2 di masing-masing cabang menjadi konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi elemen irisan $I = S_1 \cap S_2$. 2) Kasus 1: slot 1 dari $S_1 \setminus I$ (slot 2 masih punya $|S_2|$ opsi). 3) Kasus 2: slot 1 dari $I$ (slot 2 berkurang menjadi $|S_2|-1$ opsi). 4) Jumlahkan. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 digit berbeda dari `{0,1,2,3,4,5}` dengan syarat $d_1 \in \{1,2,3\}$ dan $d_3$ genap (`{0,2,4}`). Irisan adalah `{2}`. Kasus 1 ($d_1 \in \{1,3\}$): $2\times 3\times 4 = 24$. Kasus 2 ($d_1=2$): $1\times 2\times 4 = 8$. Total $24+8=32$. Latihan: Kode 2 huruf berbeda dari `{A,E,I,B,C}` dengan huruf 1 vokal dan huruf 2 dari `{A,B,C}` (kunci: $1$ jika $A$ lalu $2$ -> $2$; $2$ jika $E,I$ lalu $3$ -> $6$; total $8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Permasalahan larangan kompleks multi-posisi (polinom benteng/*rook polynomials*) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 10.C dan 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan $|S_1|\cdot |S_2|\cdot (n-2)$ padahal saat elemen irisan terambil di slot 1, pilihan slot 2 berkurang 1.</p>
  </details>

  <details>
  <summary><h3>C. Pembatasan blok berdampingan sederhana (pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung urutan kecil ketika dua elemen wajib selalu tampil berdekatan dengan memperlakukannya sebagai satu paket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak konfigurasi sederhana saat sepasang objek digabung menjadi satu blok super.</p>
  <h4>Poin bahasan</h4>
  <p>Metode pengikatan blok (*block/glue method*): dua objek $(X,Y)$ dianggap 1 blok yang dapat dibalik urutan internalnya ($2$ cara).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 2 objek terikat di dalam barisan 3 objek total berbeda: ada 2 posisi blok (1–2 atau 2–3), 2 urutan internal blok, dan 1 sisa: $2\times 2\times 1 = 4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ikat elemen yang harus berdekatan menjadi satu unit. 2) Hitung posisi blok + unit bebas. 3) Kalikan dengan banyak susunan internal di dalam blok. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 4 berkas berbeda (`A,B,C,D`) di rak dengan `A` dan `B` harus selalu berdampingan. Paket `(AB)` + `C` + `D` = 3 unit ($3\times 2\times 1 = 6$ cara), lalu urutan internal `AB`/`BA` (2 cara). Total $6\times 2=12$. Latihan: Hitung jika urutan wajib tepat `A` di kiri `B` (kunci: $6\times 1=6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengikatan banyak blok dan syarat tak berdampingan umum menjadi materi utama Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan pengantar ke Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor urutan internal di dalam blok ketika soal hanya mengatakan 'berdampingan' tanpa menetapkan siapa di kiri.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari dua elemen saling bersebelahan via komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kasus 'tidak berdampingan' dengan mengurangkan kasus 'berdampingan' dari total seluruh susunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan prinsip komplemen bersama metode blok untuk 2 objek terlarang bersebelahan.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan negasi tepat: $N(\text{tak berdampingan}) = N(\text{total}) - N(\text{berdampingan})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya berlaku eksak untuk tepat dua elemen yang dilarang berdampingan (atau satu pasangan khusus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung total susunan tanpa syarat. 2) Hitung susunan dengan kedua elemen itu terikat berdampingan (Subbab 12.C). 3) Kurangkan. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 4 berkas (`A,B,C,D`), banyak susunan agar `A` dan `B` *tidak* berdampingan: total $4\times 3\times 2\times 1 = 24$, berdampingan $12$, maka tak berdampingan $24 - 12 = 12$. Latihan: Untuk 3 objek (`X,Y,Z`), hitung susunan agar `X` dan `Y` tidak berdampingan (kunci: $6 - (2\times 2) = 2$, yaitu `XZY` dan `YZX`).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $\ge 3$ objek yang semuanya tak boleh bersebelahan, metode komplemen gagal langsung; gunakan metode sisip/celah di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 7.A dan 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'tiga orang A, B, C tidak boleh semua berdampingan' sama dengan 'tidak ada dua dari A, B, C yang berdampingan'.</p>
  </details>

  <details>
  <summary><h3>E. Pembatasan jumlah elemen total pada masalah kecil</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tupel bilangan bulat taknegatif kecil dengan jumlah konstan melalui pencacahan kasus terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi persamaan $x_1 + x_2 = s$ dan $x_1 + x_2 + x_3 = s$ berukuran kecil dengan pemartisian nilai $x_1$.</p>
  <h4>Poin bahasan</h4>
  <p>Batasan domain bilangan bulat (mis. $1 \le x_i \le 6$ untuk mata dadu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua variabel dengan batas $1\le x_i\le 6$, perhatikan rentang valid $x_1$ agar $x_2 = s - x_1$ tetap berada di $[1,6]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan nilai $x_1$ dari batas bawah yang layak sampai batas atas yang layak; tiap nilai $x_1$ menentukan tepat satu $x_2$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak hasil 3 dadu (1–6) berjumlah tepat 6: bagi kasus $d_1$. Jika $d_1=1$, $(d_2,d_3)$ jumlah 5 -> 4 cara (`(1,4)..(4,1)`); $d_1=2$, jumlah 4 -> 3 cara; $d_1=3$, jumlah 3 -> 2 cara; $d_1=4$, jumlah 2 -> 1 cara. Total $4+3+2+1=10$. Latihan: Hitung pasangan $(a,b)$ dengan $a,b \in \{0,1,\dots,5\}$ dan $a+b=4$ (kunci: $5$ pasangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum *stars and bars* untuk $s$ besar berada pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menyiapkan soal cerita terpadu di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas atas domain (mis. memasukkan nilai $x_2 = 7$ pada dadu 6 sisi).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Gabungan aturan pada soal cerita</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerjemahan soal cerita kehidupan nyata ke model himpunan formal sebelum memilih kombinasi aturan jumlah, kali, dan pengurangan [S1, S3].</p>

  <details>
  <summary><h3>A. Menerjemahkan kata kunci bahasa sehari-hari ke operasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ungkapan 'atau', 'dan', 'kecuali', 'minimal', 'tepat', dan 'baik... maupun...' dengan operator hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kalimat soal berbahasa Indonesia menjadi ekspresi kombinatorika tanpa bias bahasa.</p>
  <h4>Poin bahasan</h4>
  <p>Kamus kata kunci: 'salah satu/atau eksklusif' $\to +$; 'serta/diikuti/paket' $\to \times$; 'tidak/selain/minimal satu' $\to |U|-|A^c|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji semantik: cek apakah kata 'atau' di soal bermakna inklusif ($A \cup B$) atau eksklusif ($A \triangle B$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi semua kata hubung dan syarat batas pada soal. Terjemahkan menjadi spesifikasi himpunan sebelum menulis angka. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'memilih satu minuman dingin atau satu camilan hangat' $\to +$. Kalimat 'memilih satu minuman dingin dan satu camilan hangat' $\to \times$. Latihan: Terjemahkan 'memilih satu kelas bahasa atau satu kelas seni, tetapi tidak kedua jadwal yang bentrok' (kunci: aturan pengurangan / eksklusi jadwal bentrok).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika predikat formal berkuantor (milik cabang Logika Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kepekaan bahasa dari Bab 1–9 dalam konteks soal cerita.</p>
  <h4>Kesalahan umum</h4>
  <p>Terpaku pada satu kata kunci secara mekanis (misalnya selalu mengalikan setiap kali melihat kata 'dan') tanpa memeriksa makna kalimat.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung pilihan rute perjalanan multi-kota</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan jalur transportasi antar-kota dengan rute langsung dan rute transit menggunakan aturan jumlah dan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak rute unik perjalanan dari kota asal ke tujuan melalui beberapa opsi transit.</p>
  <h4>Poin bahasan</h4>
  <p>Graf berarah sederhana antar-kota; jalur langsung (1 segmen) saling lepas dengan jalur transit (2 segmen atau lebih).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute $A \to C = N(A\to C) + N(A\to B)\cdot N(B\to C)$ (bila hanya opsi langsung atau lewat B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar sketsa simpul kota dan panah rute. 2) Kelompokkan berdasarkan urutan kota yang dilalui (mis. langsung, lewat B, lewat D). 3) Kali di dalam jalur, jumlah antar-jalur. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari kota P ke Q ada 2 kereta langsung; dari P ke R ada 3 bus; dari R ke Q ada 4 pesawat. Total rute P ke Q: $2 + (3\times 4) = 14$. Latihan: Hitung rute pulang-pergi P–R–Q–R–P bila tidak boleh memakai bus/pesawat yang persis sama saat pulang (kunci: $(3\times 4)\times (3\times 2) = 72$).</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah jalur terpendek berbobot (Dijkstra) dan siklus Euler/Hamilton berada di Teori Graf (Buku 17–31).</p>
  <h4>Keterkaitan</h4>
  <p>Menghadirkan contoh klasik aturan gabungan yang langsung tampak pada peta panah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan rute langsung dengan rute transit ($2 \times 12 = 24$) padahal keduanya merupakan jalur alternatif.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan buku, modul, dan paket materi kuliah</h3></summary>
  <p><strong>Catatan:</strong> Menangani soal cerita pengambilan satu atau beberapa item dari beberapa rak mata kuliah berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kombinasi pilihan judul tunggal maupun pasangan lintas kategori.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan '1 buku dari salah satu rak' vs '1 buku dari masing-masing rak' vs '2 buku dari kategori berbeda'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 3 rak berukuran $a, b, c$: 1 buku $= a+b+c$; 1 per rak $= a\cdot b\cdot c$; tepat 2 buku dari 2 rak berbeda $= ab + ac + bc$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tepat berapa rak yang harus menyumbang item, lalu susun jumlah dari hasil kali tiap pasangan rak. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rak Matematika (4 buku), Fisika (5 buku), Kimia (3 buku). Memilih 2 buku dari mata kuliah *berbeda*: Mat+Fis ($20$) + Mat+Kim ($12$) + Fis+Kim ($15$) = $47$. Latihan: Hitung banyak cara memilih tepat 1 buku Mat atau 1 buku Fis (kunci: $4+5=9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Memilih 2 buku dari rak *yang sama* tanpa memperhatikan urutan memakai kombinasi (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju kombinasi di Buku 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'memilih 2 buku dari 3 rak berbeda' sama dengan $(a+b+c)(a+b+c-1)$ (memasukkan pasangan satu rak dan urutan ganda).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung hasil survei dan klasifikasi keanggotaan klub</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tabel $2\times 2$ dan aturan pengurangan pada soal cerita keanggotaan organisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal cerita dua himpunan yang memberikan data sebagian (mis. hanya yang tidak ikut keduanya).</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan kardinalitas $|A| + |B| - |A\cap B| = |U| - |(A\cup B)^c|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Susun persamaan untuk besaran yang tak diketahui (sering kali $|A\cap B|$) dari total semesta dan data yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan $|U|$ dan semua angka diketahui. 2) Cari $|A\cup B| = |U| - |\text{tidak keduanya}|$. 3) Selesaikan $|A\cap B| = |A| + |B| - |A\cup B|$. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 60 peserta seminar, 38 mengikuti sesi pagi, 29 mengikuti sesi sore, dan 7 tidak mengikuti sesi inti (hanya registrasi). Maka peserta yang mengikuti kedua sesi $= (38+29) - (60-7) = 67 - 53 = 14$. Latihan: Dari 45 warga, 24 suka lari, 20 suka bersepeda, 9 tidak keduanya. Berapa yang *hanya* suka bersepeda? (kunci: irisan $24+20-36=8$, hanya bersepeda $20-8=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Survei dengan tiga atau lebih irisan organisasi dibahas dengan PIE umum.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 6.D dan 7.C pada konteks sosiologis sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka $|U|$ langsung tanpa mengurangi mereka yang tidak mengikuti kedua kegiatan terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Dekomposisi soal cerita berlapis tanpa rumus jadi</h3></summary>
  <p><strong>Catatan:</strong> Memecah masalah cerita non-standar menjadi pohon submasalah terurut langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun strategi sendiri untuk soal cerita baru yang tidak menyerupai contoh baku.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi *top-down*: buat subkasus besar, selesaikan tiap kotak kecil secara terpisah, lalu gabungkan kembali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kotak submasalah wajib menyebut secara tertulis 'hitung ini = ... dengan syarat ...'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis diagram kotak-kasus. 2) Pastikan kotak saling lepas dan lengkap. 3) Isi angka di setiap kotak beserta rumus ringkasnya. 4) Jumlahkan dan cek batas kewajaran. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panitia memberi hadiah: pemenang memilih (1 voucher bernilai 100 ribu dari 3 toko) ATAU (1 paket buku + 1 pulpen dari 4 buku dan 5 pulpen). Total opsi hadiah: $3 + (4\times 5) = 23$. Latihan: Seorang kurir mengirim 1 paket ke kota X (2 jalur udara) atau 2 paket berbeda ke kota Y lalu Z (3 jalur darat ke Y, 4 jalur darat Y ke Z). Hitung total rencana (kunci: $2 + 12 = 14$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi biaya atau penentuan rute minimum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengarahkan pembaca ke audit kesalahan menyeluruh di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjumlah atau mengalikan semua angka yang tertulis di paragraf soal tanpa memahami peran masing-masing angka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan umum aturan dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan sistematis dalam penerapan aturan jumlah, kali, pengurangan, dan pembagian beserta cara pencegahannya [S1, S2].</p>

  <details>
  <summary><h3>A. Tertukar antara aturan jumlah dan aturan kali</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis penyebab paling sering kekeliruan pemula: salah memilih $+$ vs $\times$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan apakah dua himpunan opsi menghasilkan pasangan (perkalian) atau satu pilihan tunggal (penjumlahan).</p>
  <h4>Poin bahasan</h4>
  <p>Uji bahasa sederhana: 'ambil satu saja' ($+$) vs 'ambil satu dari sini DAN satu dari sana' ($\times$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kardinalitas gabungan lepas $= m + n$; kardinalitas produk Kartesian $= m \cdot n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan satu contoh konkret hasil akhir. Jika hasil berupa satu objek (`kemeja biru`), pakai $+$. Jika berupa pasangan/tupel (`(kemeja biru, celana hitam)`), pakai $\times$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membeli 1 laptop dari 5 merek Windows atau 2 model Mac -> 1 benda -> $5+2=7$. Membeli 1 laptop (7 opsi) dan 1 tas (4 opsi) -> 1 paket pasangan -> $7\times 4=28$. Latihan: Perbaiki kesalahan seseorang yang menjawab 'ada $3+4=7$ cara memilih pembuka dan penutup acara dari 3 MC dan 4 pengisi' (kunci: harus $3\times 4=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi audit dasar sebelum kesalahan yang lebih halus pada Subbab 14.B–E.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap soal pendek dengan dua angka diselesaikan dengan perkalian karena hasilnya tampak lebih besar.</p>
  </details>

  <details>
  <summary><h3>B. Hitung ganda akibat lupa membagi faktor simetri</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kapan urutan sebenarnya tidak dipedulikan tetapi metode slot sudah menghitung setiap urutan sebagai berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi faktor overcount $k$ pada masalah simetri seragam dan mengoreksinya.</p>
  <h4>Poin bahasan</h4>
  <p>Beda antara pasangan terurut $(A,B)$ dan himpunan tak terurut $\{A,B\}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memilih 2 objek tak terurut dari $n$ objek berbeda, aturan kali memberi $n(n-1)$ sehingga tiap pasangan terhitung tepat 2 kali; hasil benar $\frac{n(n-1)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua contoh hasil berbeda dari metode slot Anda. Tanyakan: 'apakah soal menganggap kedua hasil ini *berbeda* atau *sama*?' Jika sama, cari berapa kali tiap hasil unik muncul. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 2 wakil (status setara) dari 6 mahasiswa. Jawaban $6\times 5=30$ salah karena `(Ani, Budi)` sama dengan `(Budi, Ani)`. Hasil benar: $30/2 = 15$. Latihan: Perbaiki klaim 'ada $7\times 6=42$ pertandingan liga setengah kompetisi antar 7 tim' (kunci: $42/2=21$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan umum untuk $r$ objek tak terurut ($r!$) dipelajari pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 4.C dan menyiapkan Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 2 untuk kasus pemilihan 2 jabatan *berbeda* (ketua dan wakil), padahal di sana `(Ani, Budi)` benar-benar berbeda dari `(Budi, Ani)`.</p>
  </details>

  <details>
  <summary><h3>C. Kekurangan hitung (undercounting) karena syarat tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi hilangnya subkasus sah akibat asumsi implisit yang tidak tertulis di soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan elemen sah yang terlewat akibat mengabaikan kasus tepi seperti angka 0, string kosong, atau pilihan kembar.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus tepi umum: bilangan 0, pengulangan diperbolehkan jika tidak dilarang, kasus kedua kejadian terjadi bersamaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji keutuhan: tulis daftar kecil lalu cocokkan apakah setiap elemen dalam daftar benar-benar terwakili dalam rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang soal kata demi kata dan tandai apakah ada larangan 'berbeda' atau 'tak nol'. Jika tidak tertulis, pengulangan dan nol harus ikut dihitung (sesuai konteks). [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal 'banyak bilangan 2 digit yang *dapat dibentuk* dari 1, 2, 3'. Jika tidak ada kata 'berbeda', jawaban bukan $3\times 2=6$, melainkan $3\times 3=9$ (termasuk 11, 22, 33). Latihan: Sebutkan 3 angka yang terlewat bila seseorang menjawab $3\times 2=6$ pada contoh di atas (kunci: 11, 22, 33).</p>
  <h4>Batas Cakupan</h4>
  <p>Ketaksaan linguistik soal ujian ditangani dengan selalu menyatakan asumsi eksplisit pada awal solusi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.E (yang berfokus pada *overcounting*).</p>
  <h4>Kesalahan umum</h4>
  <p>Secara otomatis membuang pengulangan walau soal sama sekali tidak menyebut kata 'berbeda' atau 'tanpa pengulangan'.</p>
  </details>

  <details>
  <summary><h3>D. Salah negasi pada metode komplemen</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan logika umum saat mengubah kalimat soal menjadi komplemen $A^c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan negasi tepat dari 'minimal satu', 'paling banyak satu', 'semua', dan 'tidak ada'.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan negasi: 'semua' $\leftrightarrow$ 'minimal satu tidak'; 'minimal satu' $\leftrightarrow$ 'tidak ada sama sekali'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi($\exists x, P(x)$) $\equiv \forall x, \neg P(x)$; Negasi($\forall x, P(x)$) $\equiv \exists x, \neg P(x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dengan satu contoh kasus yang harus jatuh tepat ke $A$ atau tepat ke $A^c$, tidak mungkin keduanya atau tidak kedua-duanya. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komplemen dari 'semua digit genap' bukan 'semua digit ganjil', melainkan 'minimal satu digit ganjil' (karena bilangan seperti `23` memuat campuran). Latihan: Tuliskan komplemen tepat dari 'paling sedikit satu kartu adalah As' (kunci: tidak ada satu pun kartu yang As).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan hukum kuantor formal berada di cabang Logika Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas peringatan Subbab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap komplemen dari 'semuanya benar' adalah 'semuanya salah' sehingga kasus campuran hilang dari perhitungan.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan aritmetika akhir dan hilangnya verifikasi skala</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi galat tanda, eksponen, atau perkalian pada langkah terakhir dan menerapkan pemeriksaan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa digit terakhir, orde besaran, dan tanda pada hasil evaluasi numerik besar.</p>
  <h4>Poin bahasan</h4>
  <p>Uji digit satuan (*last-digit check*), uji modulo 9 (*casting out nines*), dan perbandingan batas atas/bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan $0 \le |A| \le |U|$ dan cek konsistensi paritas/digit satuan tiap suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup jawaban, taksir kasar orde besaran ($10^k$) dan hitung ulang digit satuan secara mandiri. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil $26^3 - 21^3$ harus berujung digit $6 - 1 = 5$ (benar: $17.576 - 9.261 = 8.315$). Jika seseorang menulis `8.317`, langsung terdeteksi keliru. Latihan: Gunakan uji digit satuan untuk mengecek $36^2 - 16^2 = 1.040$ (kunci: $6 - 6 = 0$, cocok; $1296-256=1040$).</p>
  <h4>Batas Cakupan</h4>
  <p>Komputasi presisi tinggi untuk angka ratusan digit dikerjakan dengan perangkat lunak aljabar/Python.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum memasuki 4 bab latihan terpadu dan kajian kasus (Bab 15–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima hasil kalkulator tanpa memeriksa apakah tombol pangkat atau kurung ditekan pada posisi yang benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan aturan jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur dan bertingkat untuk mengokohkan penguasaan aturan jumlah, partisi kasus, serta uji saling lepas.</p>

  <details>
  <summary><h3>A. Latihan tingkat dasar: pilihan tunggal saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Melatih refleks identifikasi dua hingga empat kategori terpisah tanpa jebakan irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal pilihan tunggal lintas kategori secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi kategori saling lepas; verifikasi tak ada label ganda; penjumlahan tepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terapkan $|A_1 \cup \dots \cup A_k| = \sum_{i=1}^k |A_i|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan soal dengan menuliskan terlebih dahulu nama setiap himpunan kategori dan bukti singkat keterpisahannya. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Perpustakaan digital menyediakan 14 modul PDF statistik, 9 video rekaman kalkulus, dan 12 lembar soal aljabar (tidak ada berkas rangkap). Total pilihan belajar satu materi: $14+9+12=35$. Latihan mandiri: Seorang siswa memilih 1 alat tulis dari 6 pulpen, 4 pensil, atau 3 spidol warna berbeda (kunci: $13$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat pertanyaan multi-tahap perkalian (dipisahkan ke Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali konsep Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjumlah tanpa menuliskan verifikasi bahwa kategori benar-benar tidak beririsan.</p>
  </details>

  <details>
  <summary><h3>B. Latihan pemartisian rentang bilangan dan himpunan diskret</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan subkasus numerik berbasis interval atau digit tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah semesta angka menjadi subinterval saling lepas dan bebas kesalahan *off-by-one*.</p>
  <h4>Poin bahasan</h4>
  <p>Batas inklusif vs eksklusif; rumus cacah elemen $b - a + 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah himpunan sasaran menjadi blok berurutan tanpa titik sambung ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji batas bawah dan batas atas tiap blok dengan menuliskan elemen pertama dan terakhir setiap blok. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Hitung bilangan bulat antara 1 dan 50 yang bernilai $<12$ (1–11: 11) atau $>42$ (43–50: 8). Total: $11+8=19$. Latihan mandiri: Hitung bilangan asli 1–40 yang merupakan kelipatan 11 atau bilangan prima satu digit (kunci: $\{11,22,33\}$ ada 3 dan $\{2,3,5,7\}$ ada 4; saling lepas, total $7$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan pecahan dan irasional tidak termasuk dalam latihan enumerasi diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Subbab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan angka ujung saat menghitung 'antara 10 dan 20 inklusif' sebagai 10 alih-alih 11.</p>
  </details>

  <details>
  <summary><h3>C. Latihan pengenalan dan koreksi irisan dua kategori</h3></summary>
  <p><strong>Catatan:</strong> Memadukan soal saling lepas dengan soal beririsan agar pembaca tidak otomatis menjumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan soal yang membutuhkan $+$ polos dari soal yang membutuhkan $|A|+|B|-|A\cap B|$.</p>
  <h4>Poin bahasan</h4>
  <p>Uji keberadaan saksi irisan sebelum memilih rumus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $|A \cup B| = |A| + |B| - |A \cap B|$; saat $|A \cap B| = 0$ otomatis tereduksi menjadi $|A|+|B|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kalimat: 'Elemen di $A \cap B$ adalah ...' sebelum menghitung. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Dari bilangan 1 hingga 40, banyak kelipatan 5 (8) atau kelipatan 8 (5). Irisan adalah kelipatan 40 (1, yaitu 40). Total: $8+5-1=12$. Latihan mandiri: Hitung huruf pada abjad Inggris A–Z yang termasuk huruf vokal (`A,E,I,O,U`: 5) atau berada di 6 huruf pertama (`A..F`: 6) (kunci: irisan `A,E`=2; total $5+6-2=9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua himpunan beririsan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kelipatan 5 dan kelipatan 8 pada 1–40 langsung sebagai $8+5=13$ tanpa memeriksa 40.</p>
  </details>

  <details>
  <summary><h3>D. Latihan pemilihan kriteria partisi terbaik</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan kasus menggunakan posisi kemunculan pertama atau atribut tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun partisi bersih tanpa tumpang tindih pada soal string maupun angka.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan variabel pemilah unik (*first occurrence* / *exact count*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buktikan bahwa dua subkasus berbeda tidak dapat berbagi elemen yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun minimal 2 cara partisi pada kertas coretan, lalu pilih yang paling pendek dan paling jelas keterpisahannya. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Berapa bilangan 2 digit (10–99) yang jumlah digitnya tepat 4 atau tepat 5? Jumlah 4: `13,22,31,40` (4). Jumlah 5: `14,23,32,41,50` (5). Karena jumlah digit tak mungkin sekaligus 4 dan 5, total $4+5=9$. Latihan mandiri: Hitung bilangan 2 digit yang *selisih mutlak* kedua digitnya 7 atau 8 (kunci: selisih 7: `18,29,70,81,92` (5); selisih 8: `19,80,91` (3); total $8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Partisi rekursif umum menjadi topik Buku 12–16.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur dua kriteria berbeda sehingga menghasilkan solusi tumpang tindih.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi mandiri dan rubrik kesalahan Bab 15</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket cek akhir aturan jumlah lengkap dengan kriteria diagnosis mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi ketepatan strategi dan perhitungan sendiri sebelum lanjut ke Bab 16.</p>
  <h4>Poin bahasan</h4>
  <p>Rubrik cek: (1) definisi himpunan jelas, (2) uji saling lepas tertulis, (3) batas ujung terverifikasi, (4) hasil dicek terhadap ukuran semesta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor mandiri biner (ya/tidak) pada 4 indikator rubrik untuk setiap nomor soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu saja indikator 'tidak', ulangi soal tanpa melihat kunci dan perbaiki struktur argumen. [S1, S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Uji apakah seorang siswa yang memilih satu mata kuliah pilihan (4 teori, 3 praktikum, 1 bentrok jadwal dihitung terpisah) telah menyusun partisi benar. Latihan mandiri: Rancang sendiri 1 soal cerita aturan jumlah dengan 3 kategori saling lepas dan 1 versi beririsan lalu selesaikan keduanya (kunci: verifikasi $|A\cup B\cup C| \le |U|$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian formatif mandiri, bukan bank soal ujian terstandar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi prasyarat kelancaran Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencocokkan angka akhir dengan kunci tanpa memeriksa apakah alasan pemisahannya sah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan aturan kali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur untuk menguasai produk Kartesian, banyak string/fungsi, kata sandi, dan pembatasan posisi dengan aturan kali.</p>

  <details>
  <summary><h3>A. Latihan tugas berurutan independen</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengenalan struktur $k$-tupel terurut dan perkalian faktor tiap tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total hasil prosedur 2 sampai 5 tahap independen tanpa salah operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan slot $\times$ banyak opsi tiap slot.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= \prod_{i=1}^k n_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis kotak sejumlah tahap, tulis label tiap kotak (mis. `kota`, `jam`, `kelas`), isi angka opsi, lalu kalikan. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Sebuah laboratorium mengatur jadwal dengan 3 hari (Sen, Rab, Jum), 4 slot jam, dan 2 ruang berbeda. Total pilihan sesi: $3\times 4\times 2=24$. Latihan mandiri: Paket komputer terdiri atas 3 opsi CPU, 2 opsi RAM, 3 opsi SSD, dan 2 warna casing (kunci: $3\times 2\times 3\times 2=36$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan syarat larangan pasangan antar-tahap.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $3+4+2=9$ karena membayangkan memilih satu opsi dari seluruh daftar.</p>
  </details>

  <details>
  <summary><h3>B. Latihan string, kode, dan fungsi berhingga</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan string alfabet tetap dan fungsi $f: A \to B$ berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $q^L$ dan $|B|^{|A|}$ secara akurat pada berbagai ukuran alfabet dan domain.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi mana yang berperan sebagai slot/domain (pangkat) dan mana yang berperan sebagai opsi nilai/kodomain (basis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>String panjang $L$ dari $q$ simbol: $q^L$; fungsi dari $m$ elemen ke $n$ elemen: $n^m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dengan kasus kecil $m=1, n=3$: jelas ada 3 fungsi, maka rumusnya $n^m = 3^1$, bukan $m^n = 1^3$. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Berapa banyak pemetaan total dari himpunan 4 tombol ke 3 mode kerja? Tiap tombol memilih 1 dari 3 mode: $3^4 = 81$. Latihan mandiri: Hitung banyak kode warna heksadesimal 3 digit (tiap digit 16 pilihan `0–9, A–F`) (kunci: $16^3 = 4.096$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi surjektif (onto) dibahas pada cabang Kombinatorika Lanjut / Bilangan Stirling.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar basis dan pangkat pada soal fungsi berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Latihan tanpa pengulangan dan pembatasan posisi tunggal</h3></summary>
  <p><strong>Catatan:</strong> Melatih penurunan faktor pilihan ketika elemen tidak boleh dipakai ulang dan satu slot dibatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan pengisian dari slot yang paling ketat menuju slot paling bebas.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan pilihan 1 per slot setelah slot ketat terisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tentukan slot dengan syarat paling kecil, kalikan dengan sisa pilihan pada slot lain secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan daftar himpunan sisa di atas masing-masing slot agar tidak lupa apakah elemen syarat ikut berkurang. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Berapa banyak bilangan 4 digit berbeda dari `{1,2,3,4,5,6}` yang dimulai digit ganjil (`1,3,5`)? Slot 1: 3 cara; slot 2: 5 sisa; slot 3: 4 sisa; slot 4: 3 sisa. Total $3\times 5\times 4\times 3 = 180$. Latihan mandiri: Kode 3 huruf berbeda dari `{K,L,M,N,O}` yang *diakhiri* `O` (kunci: $1\times 4\times 3 = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pembatasan dua slot yang beririsan, gunakan teknik pemecahan kasus Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Subbab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi sisa pilihan pada slot kedua sebanyak 2 padahal baru 1 elemen yang digunakan pada slot pertama.</p>
  </details>

  <details>
  <summary><h3>D. Latihan kata sandi dengan metode komplemen</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan kata sandi bersyarat 'minimal satu' menggunakan $|U| - |A^c|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan aturan kali langsung gagal dan segera beralih ke komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Semesta $U$ dikurangi himpunan pelengkap tanpa karakter wajib.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= q^L - (q - s)^L$ untuk syarat minimal satu karakter dari subset berukuran $s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek terlebih dahulu dengan $L=2$ apakah hasil $q^2 - (q-s)^2$ cocok dengan enumerasi langsung. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Kode 3 karakter dari `{a,b,c,1,2}` ($q=5$) yang memuat minimal satu angka (`1` atau `2`, $s=2$). Total: $5^3 - 3^3 = 125 - 27 = 98$. Latihan mandiri: Berapa string 4 digit (`0–9`) yang memuat minimal satu digit prima (`2,3,5,7`)? (kunci: $10^4 - 6^4 = 10.000 - 1.296 = 8.704$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat satu syarat minimal satu jenis karakter.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7 dan Subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 'minimal satu angka' pada contoh terpandu sebagai $3 \times 2 \times 5^2 = 150$, melampaui total semesta $125$.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi mandiri dan uji kewajaran aturan kali</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa verifikasi hasil kali dan soal integrasi singkat aturan kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kesalahan pengalian faktor, pangkat tertukar, atau lupa syarat pengembalian.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa 4 langkah: (1) uji apakah tahap berurutan, (2) uji konstansi cabang, (3) uji urutan pengisian, (4) uji kasus kecil $L=1$ atau $L=2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas solusi dinyatakan sah hanya jika lulus keempat uji pada kertas kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan parameter kecil ($L=1$ atau $n=2$) ke rumus umum buatan sendiri sebagai cek cepat. [S1, S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh latihan terpandu: Pada soal string 2 digit tanpa pengulangan dari 3 digit, pastikan rumus $n(n-1)$ memberi $6$, bukan $n^2=9$. Latihan mandiri: Rancang 1 soal kata sandi 4 karakter yang membutuhkan baik aturan kali maupun komplemen, lalu verifikasi jawabannya dengan batas $0 < |A| < |U|$ (kunci: konsisten dengan $|U|-|A^c|$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian mandiri sebelum masuk dua bab kajian kasus penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji batas $|A| < |U|$ pada soal berbatas syarat sehingga hasil yang terlalu besar tidak tertangkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Soal cerita pemilihan menu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi kajian kasus terapan yang membedah seluruh ragam aturan hitung melalui satu domain akrab: pemesanan menu makanan, paket hemat, dan batasan diet [S3].</p>

  <details>
  <summary><h3>A. Pemesanan satu hidangan vs paket lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam aturan jumlah dan aturan kali dalam buku menu restoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan semua varian pesanan dasar dari sebuah daftar menu beberapa kategori.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori menu: pembuka ($p$), utama ($u$), penutup ($d$), minuman ($m$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1 hidangan tunggal $= p+u+d+m$; paket lengkap 4 bagian $= p\cdot u\cdot d\cdot m$; paket 2 bagian utama+minuman $= u\cdot m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar terstruktur ukuran tiap kategori menu terlebih dahulu sebelum membaca varian pertanyaan. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menu rumah makan memiliki 4 pembuka, 7 utama, 3 penutup, dan 5 minuman. Jika hanya membeli 1 item bebas: $4+7+3+5=19$. Jika memesan paket lengkap 4 item: $4\times 7\times 3\times 5=420$. Latihan: Jika pelanggan memesan 1 utama dan (1 pembuka ATAU 1 penutup) serta 1 minuman: hitung totalnya (kunci: $7\times (4+3)\times 5 = 245$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan 2 lauk berbeda dari kategori yang *sama* tanpa urutan (milik Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menghadirkan aplikasi lengkap Bab 1–3 pada satu konteks konsisten.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh kategori menu ketika pelanggan sebenarnya hanya membeli 1 jenis makanan.</p>
  </details>

  <details>
  <summary><h3>B. Paket kombo dan pembatasan ukuran atau level pedas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ruang varian pesanan yang di dalamnya terdapat tahap penyesuaian wajib dan opsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan opsi 'tidak memilih tambahan' sebagai 1 pilihan sah pada aturan kali.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep pilihan nol (*opt-out option*) pada *topping*/saus/ekstra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada $t$ saus opsional (boleh tidak pakai saus sama sekali), faktor pilihan tahap saus adalah $t + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap kategori opsional, selalu tanyakan: 'apakah boleh dilewati?' Jika ya, tambahkan 1 ke jumlah opsi; jika wajib dipilih tepat satu, jangan tambah 1. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memesan 1 mangkuk ramen: 3 jenis kuah wajib, 2 pilihan mi wajib, 4 tingkat pedas wajib, dan boleh pilih 1 dari 5 topping ekstra atau tanpa topping. Total: $3\times 2\times 4\times (5+1) = 144$. Latihan: Jika tersedia 3 tambahan independen yang masing-masing boleh ditambah atau tidak (boleh lebih dari 1), berapa varian tambahannya? (kunci: $2^3 = 8$ varian).</p>
  <h4>Batas Cakupan</h4>
  <p>Diskon dan optimasi harga paket berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 2.E (keputusan biner ya/tidak) dengan layanan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan opsi 'tanpa topping' sehingga jumlah varian opsional kurang satu faktor.</p>
  </details>

  <details>
  <summary><h3>C. Menu dengan larangan pasangan tidak cocok (alergi/diet)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pesanan valid ketika beberapa kombinasi tertentu dilarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan pembatasan pasangan terlarang baik lewat metode komplemen maupun pemisahan kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan pasangan terlarang $F \subset A \times B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total valid $= |A|\cdot |B| - |F|$ bila daftar larangan sedikit; atau partisi menurut menu utama jika larangan cukup banyak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyak pasangan terlarang $|F|$. Pastikan setiap pasangan terlarang benar-benar ada di ruang sampel awal sebelum dikurangkan. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terdapat 5 makanan utama (1 pedas, 4 tidak pedas) dan 4 minuman (1 susu, 3 non-susu). Aturan dapur melarang memadukan makanan pedas dengan susu (1 pasangan terlarang). Total: $5\times 4 - 1 = 19$. Verifikasi kasus: pedas ($1\times 3=3$) + tidak pedas ($4\times 4=16$) = $19$. Latihan: Dari 4 kopi dan 3 kue, 2 pasangan tertentu tidak tersedia; hitung total pesanan sah (kunci: $12-2=10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kompatibilitas graf bipartit besar dibahas di Teori Graf (Buku 21–23).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan verifikasi silang Subbab 3.F dan 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan jumlah menu pedas + jumlah minuman susu, bukan hasil kali pasangan terlarangnya.</p>
  </details>

  <details>
  <summary><h3>D. Paket promo bersyarat 'minimal satu item segar'</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pesanan multi-item yang wajib memenuhi minimal satu syarat kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan komplemen untuk paket yang berisi beberapa slot makanan sejenis.</p>
  <h4>Poin bahasan</h4>
  <p>Pelanggan memilih 2 jenis buah berturut-turut untuk jus (boleh sama) dari 3 buah lokal dan 4 impor, minimal 1 lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= (3+4)^2 - 4^2 = 49 - 16 = 33$ (jika urutan lapisan jus diperhitungkan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan terlebih dahulu apakah urutan pencampuran jus diperhatikan. Jika tidak, catat batas bahwa buku ini fokus pada pasangan berurut (untuk tak terurut rujuk Buku 05). [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meracik smoothie 2 lapis berurut (lapis bawah, lapis atas) dari 2 bahan manis dan 3 bahan asam, minimal 1 manis. Total: $5^2 - 3^2 = 25 - 9 = 16$. Latihan: Hitung banyak susunan 3 lapis berurut dari 2 rasa buah dan 2 rasa sayur dengan minimal 1 rasa sayur (kunci: $4^3 - 2^3 = 64 - 8 = 56$).</p>
  <h4>Batas Cakupan</h4>
  <p>Campuran multiset tanpa urutan lapis menjadi materi Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan buku terhadap Buku 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan pesanan `(mangga, stroberi)` dan `(stroberi, mangga)` ketika menggunakan rumus $q^2 - r^2$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan strategi pemodelan menu multi-kendala</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua jenis pilihan menu (wajib, alternatif, opsional, larangan) dalam satu kajian soal utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ekspresi akhir tunggal untuk satu skenario menu restoran penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Dekonstruksi paket menu ke dalam pohon subpaket saling lepas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selesaikan tiap paket promo terpisah (Paket Hemat A, Paket Keluarga B), periksa apakah kedua paket mungkin identik (irisan), lalu jumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji: 'bisakah kombinasi dari Paket A sama persis dengan kombinasi dari Paket B?' Jika ya, kurangkan irisannya. [S3, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kafe menawarkan Paket Pagi (kopi 3 opsi + roti 2 opsi = 6) dan Paket Siang (teh 4 opsi + roti 2 opsi = 8). Tidak ada kopi yang sekaligus teh, sehingga total $=6+8=14$. Latihan: Hitung total jika tersedia tambahan 'Paket Kombo Bebas' (pilih 1 minuman dari 3 kopi/4 teh + 1 roti dari 2 opsi) tanpa hitung ganda terhadap Pagi/Siang (kunci: seluruhnya sudah tercakup, total tetap $14$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terakhir (penyusunan jadwal) di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kewaspadaan himpunan bagian Subbab 9.B pada soal nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan isi Paket Kombo Bebas ke atas Paket Pagi dan Paket Siang padahal seluruh elemennya sudah termasuk di keduanya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penyusunan jadwal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh perkakas aturan jumlah, kali, pohon, tabel, dan pengurangan ke dalam penyusunan jadwal kursus, ujian, dan rotasi kerja skala kecil.</p>

  <details>
  <summary><h3>A. Pemilihan slot waktu dan ruang untuk satu acara</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pemilihan satu jadwal tunggal dengan beberapa ruang kelas yang tidak semuanya tersedia di semua jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tabel ketersediaan waktu-ruang dan menghitung total slot sah.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks biner ketersediaan: baris = jam, kolom = ruang, nilai 1 = kosong, 0 = terpakai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jadwal sah $= \sum_{i,j} \text{Tersedia}(i,j) = \sum_i R_i = \sum_j C_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena ketersediaan ruang tidak seragam, jangan mengalikan (banyak jam $\times$ banyak ruang) begitu saja; hitung jumlah sel kosong atau gunakan subtotal baris. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hari Kamis ada 3 sesi (08.00, 10.00, 13.00) dan 3 ruang (R1, R2, R3). Sesi 08.00 hanya R1 kosong (1); sesi 10.00 R1 & R3 kosong (2); sesi 13.00 semua kosong (3). Total jadwal sah: $1+2+3=6$. Latihan: Jika jadwal R2 wajib dipakai pada salah satu sesi, hitung sisa pilihan jadwal di atas (kunci: 1 jadwal pada sesi 13.00).</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah optimasi penjadwalan skala universitas (integer programming/graph coloring) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 6.C ke domain penjadwalan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan $3\times 3=9$ padahal 3 sel ruang sudah dipakai acara lain.</p>
  </details>

  <details>
  <summary><h3>B. Penjadwalan dua sesi berurutan tanpa bentrok ruang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cara menempatkan 2 rapat berbeda ke beberapa slot waktu dengan syarat tidak terjadi bentrok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat 'tidak boleh di jam sama' dari 'boleh di jam sama asal beda ruang'.</p>
  <h4>Poin bahasan</h4>
  <p>Dua rapat berbeda $M_1, M_2$; slot waktu $T$; ruang $R$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika beda jam wajib: $(|T|\cdot|R|) \cdot ((|T|-1)\cdot|R|)$. Jika boleh jam sama beda ruang: $(|T|\cdot|R|) \cdot (|T|\cdot|R| - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih slot dan ruang untuk $M_1$ terlebih dahulu, lalu hitung dengan teliti berapa pasang (jam, ruang) yang tersisa untuk $M_2$. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 jam tersedia (`09.00, 11.00`), 3 ruang (`A, B, C`) -> total 6 slot-ruang. Rapat $M_1$ lalu $M_2$ boleh di jam sama asal beda ruang: $6 \times 5 = 30$. Wajib beda jam: $6 \times (1\times 3) = 18$. Latihan: Ubah ke 3 jam dan 2 ruang, wajib beda jam (kunci: $6\times 4 = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penjadwalan 3+ rapat serentak dengan graf bentrok menjadi bagian Pewarnaan Graf (Buku 21–22).</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas pengaruh rumusan syarat terhadap faktor aturan kali.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $6\times 5=30$ untuk syarat 'beda jam', melupakan 2 ruang lain yang masih di jam yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Penyusunan jadwal kursus bebas bentrok waktu</h3></summary>
  <p><strong>Catatan:</strong> Memilih satu kelas per mata kuliah dari beberapa kelas paralel yang memiliki sebagian irisan jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah jadwal berdasarkan kelas paralel yang bentrok untuk memperoleh rencana studi sah.</p>
  <h4>Poin bahasan</h4>
  <p>Mata kuliah $K_1, K_2$ dengan pilihan sesi waktu; bentrok terjadi jika kedua sesi beririsan pada hari dan jam yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan metode komplemen: $(\text{total pasangan kelas}) - (\text{banyak pasangan bentrok})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh opsi sesi tiap mata kuliah. 2) Cek pasangan mana yang memiliki hari & jam tumpang tindih. 3) Kurangkan pasangan bentrok dari hasil kali. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matematika ada 3 kelas (Sen-08, Sel-08, Rab-10). Bahasa Inggris ada 2 kelas (Sel-08, Kam-08). Satu pasangan bentrok: `(Sel-08, Sel-08)`. Total rencana studi sah: $3\times 2 - 1 = 5$. Latihan: Tambah 1 mata kuliah Fisika dengan 2 kelas (Rab-10, Jum-08); hitung banyak rencana 3 mata kuliah sah (kunci: cek lewat pohon dari Matematika: Sen-08 punya $2\times 2=4$, Sel-08 punya $1\times 2=2$, Rab-10 punya $2\times 1=2$; total $8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian sistem kendala KRS otomatis berbasis algoritma SAT/CSP berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pohon keputusan (Bab 5) dan pengurangan (Bab 7) dalam konteks kehidupan mahasiswa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $3\times 2\times 2=12$ lalu hanya mengurangkan 2 pasangan bentrok tanpa menghitung apakah satu bentrok menghalangi 2 cabang sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Rotasi shift harian dengan syarat tidak dua kali berturut-turut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung urutan penugasan petugas jaga selama beberapa hari ketika orang yang sama dilarang bertugas dua hari berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan kali berantai dengan faktor pengurangan lokal pada penjadwalan bergilir.</p>
  <h4>Poin bahasan</h4>
  <p>Petugas $P$ berukuran $n$; hari ke-$1..d$; larangan lokal $p_t \ne p_{t-1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total jadwal rotasi $d$ hari tanpa jaga berturut-turut $= n \cdot (n-1)^{d-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi hari ke-1 dengan seluruh $n$ petugas; tiap hari berikutnya dapat memilih siapa saja kecuali petugas hari sebelumnya ($n-1$ pilihan). [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 petugas piket (`A,B,C,D`) selama 3 hari tanpa jaga dua hari berturut-turut: $4 \times 3 \times 3 = 36$. Jika petugas hari ke-3 juga tidak boleh sama dengan hari ke-1 (siklus tertutup), pecah kasus: hari 3=hari 1 ($0$) sehingga hari 3 tidak boleh sama dgn hari 2 maupun hari 1 -> $4\times 3\times 2 = 24$. Latihan: 3 petugas selama 4 hari tanpa jaga berturut-turut (kunci: $3\times 2^3 = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk penjadwalan siklis sepanjang $d \ge 4$ hari dengan syarat akhir $\ne$ awal, gunakan relasi rekurensi (Buku 12–16).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan Subbab 11.E pada dunia kerja nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jadwal tanpa berturut-turut berarti setiap petugas hanya boleh bertugas maksimal sekali selama seminggu.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi lengkap dan jembatan menuju Buku 02</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta penguasaan seluruh 18 bab dan memetakan transisi menuju topik klasifikasi objek dan penghindaran hitung ganda (Buku 02).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau ketuntasan solusi penjadwalan lengkap serta mengenali batas tempat Buku 01 berakhir dan Buku 02 dimulai.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi seluruh alat Buku 01: jumlah, kali, pengurangan, pohon, tabel, dan verifikasi ganda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa penutup: (1) ruang sampel & syarat eksplisit, (2) pembuktian saling lepas/konstansi cabang, (3) koreksi irisan/komplemen jika ada, (4) verifikasi dengan batas atau metode kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kajian kasus akhir dengan dua metode (misalnya pohon vs komplemen), verifikasi hasil keduanya identik, dan tuliskan catatan batas bila persoalan mulai menuntut pemisahan objek identik atau rumus permutasi. [S1, S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penutup: Jika 3 pembicara harus mengisi 3 slot pagi, siang, sore dengan syarat pembicara A tak boleh pagi: metode langsung $2\times 2\times 1 = 4$, komplemen $6 - (1\times 2\times 1) = 4$. Latihan penutup: Identifikasi dari soal 'ada berapa cara membagikan 5 bola identik ke 3 kotak' mengapa aturan kali polos tidak memadai dan harus menunggu Buku 02 dan Buku 05 (kunci: objek identik menyebabkan hitung ganda tak seragam).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh cakupan Buku 01 (*Prinsip Dasar Penghitungan: Aturan Jumlah dan Kali*).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Buku 02 (*Klasifikasi Objek dan Penghindaran Hitung Ganda*), Buku 03 (*Permutasi Linear*), Buku 04 (*Permutasi Lingkaran dan Bersyarat*), Buku 05 (*Kombinasi*), dan Buku 06 (*Prinsip Sarang Merpati*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memaksakan rumus aturan kali dasar pada masalah objek identik tanpa mekanisme koreksi hitung ganda.</p>
  </details>

</details>
