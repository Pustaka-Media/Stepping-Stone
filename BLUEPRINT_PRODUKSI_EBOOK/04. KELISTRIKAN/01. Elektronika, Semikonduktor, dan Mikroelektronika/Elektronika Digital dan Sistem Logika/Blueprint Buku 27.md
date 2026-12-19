<h1>Kanonik SOP dan POS: Sum of Products</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Minterm dan maxterm; canonical SOP/POS; konversi antarrepresentasi; ekspansi Shannon; minimisasi dengan Peta Karnaugh (K-map) hingga 6 variabel termasuk kondisi <em>don't care</em>; algoritma tabulasi Quine-McCluskey dan metode Petrick; serta minimisasi fungsi multi-keluaran. <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas <em>hazard/glitch</em> (statis maupun dinamis, kandidat buku baru di luar cakupan ini), tidak mengulang sistem bilangan atau aritmetika biner (Buku 25), tidak membahas ulang universalitas gerbang NAND/NOR (Buku 26), dan tidak menguraikan elemen memori sekuensial seperti flip-flop (Buku 28).</p>
<p><strong>Rujukan Utama:</strong> Mano, M. M., &amp; Ciletti, M. D. (2018), <em>Digital Design</em> (6th ed., ISBN 978-0-13-454989-7, Pearson); Roth, C. H., Jr., &amp; Kinney, L. L. (2014), <em>Fundamentals of Logic Design</em> (7th ed., ISBN 978-1-133-62847-7, Cengage Learning); Floyd, T. L. (2015), <em>Digital Fundamentals</em> (11th ed., ISBN 978-0-13-273796-8, Pearson); Harris, S., &amp; Harris, D. (2021), <em>Digital Design and Computer Architecture, RISC-V Edition</em> (ISBN 978-0-12-820064-3, Morgan Kaufmann); Texas Instruments <em>SN74LS138</em> (3-Line to 8-Line Decoders/Demultiplexers); Texas Instruments <em>SN74LS00</em> &amp; <em>SN74LS32</em> (Quad 2-Input NAND/OR Gates); Texas Instruments <em>SN74LS47</em> (BCD-to-Seven-Segment Decoders/Drivers).</p>

<details>
<summary><h2>Bab 1: Kedudukan, Peta Alur Desain, dan Batas Cakupan Kanonik SOP/POS</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memposisikan bentuk kanonik Sum of Products (SOP) dan Product of Sums (POS) sebagai jembatan formal antara spesifikasi tabel kebenaran dan rangkaian kombinasional minimum, sekaligus mengunci batas cakupan buku terhadap hazard/glitch serta buku tetangga.</p>

  <details>
  <summary><h3>A. Peran bentuk kanonik dalam alur sintesis kombinasional</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi kanonik SOP dan POS sebagai tahap baku penerjemahan spesifikasi lisan ke persamaan Boolean siap minimisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan posisi kanonik SOP dan POS sebagai tahap baku penerjemahan spesifikasi lisan ke persamaan Boolean siap minimisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap spesifikasi, tabel kebenaran, ekstraksi bentuk kanonik SOP/POS, penyederhanaan aljabar/K-map/Quine-McCluskey, dan verifikasi kesetaraan logika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur sintesis: <code>S -&gt; T -&gt; F_can -&gt; F_min -&gt; V</code> dengan <code>S</code> spesifikasi, <code>T</code> tabel kebenaran, <code>F_can</code> fungsi kanonik, dan <code>F_min</code> fungsi minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 5 langkah: (1) tetapkan variabel masukan dan keluaran; (2) bangun tabel kebenaran 2^n baris; (3) turunkan ekspresi kanonik; (4) minimisasi; (5) uji ulang seluruh baris tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Spesifikasi mayoritas 3-bit menghasilkan 4 baris keluaran 1 dari 8 baris; setelah diminimisasi diperoleh <code>F = AB + BC + AC</code>. Latihan: Susun alur 5 langkah untuk detektor bilangan ganjil 3-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan alur sintesis kombinasional dari spesifikasi ke ekspresi minimum; tidak membahas implementasi fisik PCB atau hazard. Sumber: Mano &amp; Ciletti (2018), Bab 4.4 Design Procedure; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prasyarat Buku 25 dan Buku 26; mengarah ke Bab 1.B (Perbedaan representasi kanonik, standar, dan minimum).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak gerbang logika dari deskripsi kalimat tanpa membuat tabel kebenaran terlebih dahulu sehingga kombinasi tepi terlewat.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan representasi kanonik, standar, dan minimum</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga bentuk ekspresi Boolean secara tegas agar pembaca tidak mencampuradukkan istilah kanonik dan standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ketiga bentuk ekspresi Boolean secara tegas agar pembaca tidak mencampuradukkan istilah kanonik dan standar.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk kanonik (setiap suku memuat seluruh n variabel), bentuk standar (jumlah/produk tidak harus memuat semua variabel), dan bentuk minimum (biaya literal/gerbang terendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 3 variabel <code>(A,B,C)</code>: <code>A'BC + ABC'</code> adalah kanonik SOP; <code>AB + C'</code> adalah standar SOP; jumlah literal <code>L</code> dihitung dari seluruh kemunculan variabel termasuk komplemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keunikan: bentuk kanonik bersifat unik untuk satu fungsi Boolean tertentu, sedangkan bentuk standar dan minimum dapat memiliki lebih dari satu solusi ekivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = AB + A'BC</code> berstatus standar SOP (5 literal) namun bukan kanonik karena suku <code>AB</code> tidak memuat <code>C</code>; ekspansi ke kanonik menghasilkan <code>ABC + ABC' + A'BC</code> (9 literal). Latihan: Klasifikasikan <code>(A+B)(A'+B+C)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi bentuk ekspresi dua-level; tidak masuk ke optimasi multi-level. Sumber: Mano &amp; Ciletti (2018), Bab 2.6 Canonical and Standard Forms.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.A (Peran bentuk kanonik dalam alur sintesis kombinasional); mengarah ke Bab 1.C (Keterkaitan dengan buku tetangga dalam seri Elektronika Digital).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap bentuk penjumlahan suku produk sebagai kanonik padahal ada variabel yang hilang dalam suku tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Keterkaitan dengan buku tetangga dalam seri Elektronika Digital</h3></summary>
  <p><strong>Catatan:</strong> Memetakan prasyarat dari Buku 25 dan 26 serta batas penyerahan ke Buku 28 hingga Buku 32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan prasyarat dari Buku 25 dan 26 serta batas penyerahan ke Buku 28 hingga Buku 32.</p>
  <h4>Poin bahasan</h4>
  <p>Prasyarat biner/tabel (Buku 25) dan aljabar gerbang dasar/NAND universal (Buku 26); transisi ke flip-flop (Buku 28), MUX (Buku 30), ROM (Buku 31), dan PLA/PAL/CPLD (Buku 32).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi indeks baris biner: <code>(b_{n-1}...b_0)_2 = i</code> dengan <code>0 &lt;= i &lt;= 2^n - 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan bobot bit paling signifikan (MSB) ke paling rendah (LSB) secara konsisten di seluruh tabel kebenaran, minterm, maxterm, dan K-map.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 3 variabel <code>(A,B,C)</code> dengan <code>A</code> sebagai MSB, baris <code>101</code> berindeks <code>i = 5</code>. Latihan: Tentukan indeks desimal untuk kombinasi <code>(A,B,C,D) = (1,0,1,1)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan batas kurikulum antar-buku seri 04. KELISTRIKAN; tidak mengulang isi buku lain. Sumber: Dokumen kurikulum bidang 04. KELISTRIKAN (2026); Mano &amp; Ciletti (2018), Bab 1 dan Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.B (Perbedaan representasi kanonik, standar, dan minimum); mengarah ke Bab 1.D (Pengecualian tegas: hazard dan glitch di luar cakupan buku).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan MSB dan LSB saat berpindah dari tabel kebenaran ke indeks minterm sehingga menghasilkan fungsi logika yang berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Pengecualian tegas: hazard dan glitch di luar cakupan buku</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa analisis waktu propagasi, hazard statis-1, statis-0, dan hazard dinamis berada di luar cakupan buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan bahwa analisis waktu propagasi, hazard statis-1, statis-0, dan hazard dinamis berada di luar cakupan buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi buku ini adalah logika kombinasional ideal (keadaan tunak / <em>steady-state</em>); tunda gerbang dan transien peralihan dicadangkan untuk kandidat buku khusus analisis pewaktuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model ideal: <code>F(t) = F(x(t))</code> tanpa tunda propagasi <code>t_pd</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menilai minimisasi dengan K-map atau Quine-McCluskey dalam buku ini, kriteria optimasi murni didasarkan pada jumlah suku, literal, dan masukan gerbang pada keadaan tunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>F = AB + A'C</code> dinilai optimal secara biaya literal (4 literal, 2 suku produk) tanpa menambahkan suku konsensus <code>BC</code>. Latihan: Sebutkan dua alasan mengapa buku ini menunda pembahasan tunda propagasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pernyataan batas ruang lingkup; tidak menurunkan teknik pencegahan hazard melalui suku konsensus tambahan. Sumber: Dokumen Batas Cakupan Buku 27; Roth &amp; Kinney (2014), Unit 8 (sebagai pembanding luar cakupan).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.C (Keterkaitan dengan buku tetangga dalam seri Elektronika Digital); mengarah ke Bab 1.E (Konvensi notasi, alfabet variabel, dan kriteria verifikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku konsensus tak perlu pada jawaban soal minimisasi murni sehingga hasil tidak lagi minimum secara jumlah suku dan literal.</p>
  </details>

  <details>
  <summary><h3>E. Konvensi notasi, alfabet variabel, dan kriteria verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan notasi komplemen, perkalian logika, penjumlahan logika, dan uji kesetaraan pada seluruh 18 bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menstandarkan notasi komplemen, perkalian logika, penjumlahan logika, dan uji kesetaraan pada seluruh 18 bab.</p>
  <h4>Poin bahasan</h4>
  <p>Aksen petik tunggal <code>A'</code> untuk komplemen, penulisan berdempetan <code>AB</code> untuk AND, tanda <code>+</code> untuk OR, <code>m_i</code> untuk minterm, dan <code>M_i</code> untuk maxterm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>A' = NOT A</code>; <code>A * B = AB = A AND B</code>; <code>A + B = A OR B</code>; <code>F(A,B,C) = Sigma m(...)</code>; <code>F(A,B,C) = Pi M(...)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap transformasi dengan substitusi minimal 2 titik ekstrem (misal semua 0 dan semua 1) serta seluruh baris kritis yang berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>(A + B)' = A'B'</code> diverifikasi pada <code>(0,0): 1 = 1</code> dan <code>(0,1): 0 = 0</code>. Latihan: Uji kesetaraan <code>A + A'B</code> dan <code>A + B</code> pada 4 kombinasi masukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesepakatan notasi internal buku; tidak membahas sintaksis bahasa HDL secara mendalam. Sumber: Floyd (2015), Bab 4 Boolean Algebra and Logic Simplification.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.D (Pengecualian tegas: hazard dan glitch di luar cakupan buku); mengarah ke Bab 2.A (Aksioma Huntington untuk aljabar Boolean dua-nilai).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi <code>!A</code>, <code>~A</code>, dan <code>A'</code> dalam satu penurunan sehingga menyulitkan pembacaan suku panjang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fondasi Aljabar Boolean untuk Bentuk Normal Disjungtif dan Konjungtif</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum aksioma dan teorema aljabar Boolean dua-nilai yang secara langsung dipakai untuk membuktikan eksistensi, keunikan, dan konversi bentuk kanonik SOP maupun POS.</p>

  <details>
  <summary><h3>A. Aksioma Huntington untuk aljabar Boolean dua-nilai</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan hukum komutatif, distributif, identitas, dan komplemen untuk memanipulasi ekspresi SOP dan POS secara sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan hukum komutatif, distributif, identitas, dan komplemen untuk memanipulasi ekspresi SOP dan POS secara sah.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum ketertutupan pada <code>{0,1}</code>, komutatif, distributif ganda (termasuk <code>A + BC = (A+B)(A+C)</code>), identitas (<code>0</code> dan <code>1</code>), serta komplemen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Distributif ke-2: <code>A + (B * C) = (A + B) * (A + C)</code>; Identitas: <code>A + 0 = A</code>, <code>A * 1 = A</code>; Komplemen: <code>A + A' = 1</code>, <code>A * A' = 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ekspansi ke POS wajib mengandalkan hukum distributif kedua yang tidak berlaku pada aritmetika bilangan real biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>X + Y'Z = (X + Y')(X + Z)</code> memfaktorkan penjumlahan menjadi POS 2 faktor. Latihan: Ubah <code>AB + C</code> menjadi bentuk POS menggunakan distributif kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hukum operasional yang relevan dengan kanonik dan minimisasi; tidak mengulas teori kisi abstrak. Sumber: Mano &amp; Ciletti (2018), Bab 2.3 Axiomatic Definition of Boolean Algebra.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.E (Konvensi notasi, alfabet variabel, dan kriteria verifikasi); mengarah ke Bab 2.B (Prinsip dualitas dalam pasangan SOP dan POS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hanya perkalian yang distributif terhadap penjumlahan seperti pada aljabar sekolah sehingga gagal membentuk POS.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip dualitas dalam pasangan SOP dan POS</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip dualitas untuk menurunkan teorema POS langsung dari teorema SOP tanpa pembuktian ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip dualitas untuk menurunkan teorema POS langsung dari teorema SOP tanpa pembuktian ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan dual <code>F^D</code> dengan menukar <code>+</code> dan <code>*</code> serta menukar <code>0</code> dan <code>1</code> sambil membiarkan literal tetap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual: <code>(A + B)^D = AB</code>; <code>(A * 1)^D = A + 0</code>. Perhatikan bahwa <code>F^D != F'</code> secara umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperoleh dual sebuah identitas sah, tukar seluruh operator OR/AND dan konstanta 0/1 di kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari hukum absorpsi <code>A + AB = A</code>, dualnya adalah <code>A(A + B) = A</code>. Latihan: Tentukan dual dari <code>A + A'B = A + B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dualitas ekspresi switching; tidak mengacaukan dual fungsi dengan komplemen fungsi. Sumber: Roth &amp; Kinney (2014), Unit 2 Boolean Algebra.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.A (Aksioma Huntington untuk aljabar Boolean dua-nilai); mengarah ke Bab 2.C (Teorema De Morgan untuk negasi ekspresi majemuk).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegaskan komplemen setiap literal saat membentuk dual sehingga yang didapat sebenarnya adalah komplemen <code>F'</code>, bukan dual <code>F^D</code>.</p>
  </details>

  <details>
  <summary><h3>C. Teorema De Morgan untuk negasi ekspresi majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teorema De Morgan secara berulang untuk memindahkan inversi ke level literal tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan teorema De Morgan secara berulang untuk memindahkan inversi ke level literal tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Negasi hasil penjumlahan menjadi perkalian negasi, dan negasi hasil perkalian menjadi penjumlahan negasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>(A + B)' = A'B'</code> dan <code>(AB)' = A' + B'</code>; untuk <code>n</code> variabel: <code>(Sum x_i)' = Prod x_i'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur negasi terstruktur: (1) tandai seluruh tanda kurung; (2) ubah setiap operator luar; (3) terapkan inversi ke tiap sub-ekspresi hingga mencapai literal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>(AB' + C)' = (AB')' * C' = (A' + B)C' = A'C' + BC'</code>. Latihan: Negasikan <code>(A + B')(B + C)</code> dan nyatakan sebagai SOP.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk ekspresi aljabar SOP/POS; pemetaan gerbang NAND/NOR berada di Buku 26. Sumber: Mano &amp; Ciletti (2018), Bab 2.4 Basic Theorems; Floyd (2015), Bab 4.4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.B (Prinsip dualitas dalam pasangan SOP dan POS); mengarah ke Bab 2.D (Teorema idempoten, absorpsi, dan penyatuan (adjasensi)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda kurung saat menegasikan suku produk sehingga urutan prioritas AND lebih tinggi daripada OR merusak hasil.</p>
  </details>

  <details>
  <summary><h3>D. Teorema idempoten, absorpsi, dan penyatuan (adjasensi)</h3></summary>
  <p><strong>Catatan:</strong> Menguasai tiga teorema inti yang mendasari penyederhanaan K-map dan tahap kombinasi Quine-McCluskey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai tiga teorema inti yang mendasari penyederhanaan K-map dan tahap kombinasi Quine-McCluskey.</p>
  <h4>Poin bahasan</h4>
  <p>Idempoten (<code>A+A=A</code>, <code>AA=A</code>), absorpsi (<code>A+AB=A</code>), dan penyatuan/adjasensi (<code>AB+AB'=A</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Adjasensi SOP: <code>XY + XY' = X</code>; Adjasensi POS: <code>(X+Y)(X+Y') = X</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pasangan suku yang identik kecuali satu variabel muncul dalam bentuk asli di satu suku dan komplemen di suku lain, lalu eliminasi variabel pembeda tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>A'BC + A'BC' = A'B(C + C') = A'B</code>. Latihan: Sederhanakan <code>(A+B+C)(A+B+C')(A+B')</code> menggunakan adjasensi dan absorpsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya teorema penyatuan langsung; konsensus dibahas tersendiri pada subbab berikutnya. Sumber: Roth &amp; Kinney (2014), Unit 3 Boolean Algebra (Continued).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.C (Teorema De Morgan untuk negasi ekspresi majemuk); mengarah ke Bab 2.E (Teorema konsensus dalam penyederhanaan bentuk standar).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeliminasi dua variabel sekaligus ketika dua suku berbeda pada dua posisi bit (kesalahan jarak Hamming 2 dianggap 1).</p>
  </details>

  <details>
  <summary><h3>E. Teorema konsensus dalam penyederhanaan bentuk standar</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dan menghilangkan suku konsensus redundan pada ekspresi SOP dan POS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dan menghilangkan suku konsensus redundan pada ekspresi SOP dan POS.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk SOP <code>XY + X'Z + YZ = XY + X'Z</code> dan bentuk POS <code>(X+Y)(X'+Z)(Y+Z) = (X+Y)(X'+Z)</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku konsensus dari <code>XY</code> dan <code>X'Z</code> adalah <code>YZ</code> (produk dua sub-suku sisa tanpa variabel <code>X</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian cepat: <code>YZ = (X + X')YZ = XYZ + X'YZ</code>; masing-masing suku terserap oleh <code>XY</code> dan <code>X'Z</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>AB + A'C + BC</code>, suku <code>BC</code> redundan sehingga bentuk sederhana adalah <code>AB + A'C</code> (4 literal, hemat 2 literal). Latihan: Identifikasi suku konsensus pada <code>(A+B')(A'+C)(B'+C)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada eliminasi suku redundan untuk minimisasi literal; bukan penambahan suku konsensus untuk anti-hazard. Sumber: Mano &amp; Ciletti (2018), Bab 2.4; Roth &amp; Kinney (2014), Unit 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.D (Teorema idempoten, absorpsi, dan penyatuan (adjasensi)); mengarah ke Bab 3.A (Literal dan variabel switching biner).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus <code>AB</code> alih-alih <code>BC</code> sehingga fungsi kehilangan cakupan pada kombinasi <code>(A,B,C) = (1,1,0)</code>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Literal, Suku Produk, Suku Jumlah, dan Fungsi Switching n-Variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan struktur dasar fungsi switching ber-n variabel, cara menghitung total fungsi yang mungkin, dan metrik biaya literal untuk menilai kualitas ekspresi Boolean.</p>

  <details>
  <summary><h3>A. Literal dan variabel switching biner</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jumlah variabel unik dari jumlah kemunculan literal dalam sebuah ekspresi Boolean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan jumlah variabel unik dari jumlah kemunculan literal dalam sebuah ekspresi Boolean.</p>
  <h4>Poin bahasan</h4>
  <p>Variabel adalah sinyal masukan unik, sedangkan literal adalah setiap kemunculan variabel baik dalam bentuk normal (<code>X</code>) maupun komplemen (<code>X'</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <code>F(A,B,C) = A'B + AC' + A'C</code>: jumlah variabel <code>n = 3</code>, jumlah literal <code>L = 6</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <code>L</code> dengan menjumlahkan banyaknya literal pada seluruh suku produk atau faktor jumlah (komplemen tidak menambah hitungan variabel unik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F = AB' + A'B</code> memiliki 2 variabel dan 4 literal. Latihan: Hitung jumlah variabel dan jumlah literal dari <code>(A+B'+C)(A'+C)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada domain biner <code>{0,1}</code>; tidak membahas logika bernilai banyak (multi-valued logic). Sumber: Harris &amp; Harris (2021), Bab 2.1 Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.E (Teorema konsensus dalam penyederhanaan bentuk standar); mengarah ke Bab 3.B (Suku produk (product term) dan suku jumlah (sum term)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah literal dengan jumlah variabel sehingga meremehkan kompleksitas implementasi sebuah fungsi.</p>
  </details>

  <details>
  <summary><h3>B. Suku produk (product term) dan suku jumlah (sum term)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi pengaktifan (evaluasi 1) untuk suku produk dan kondisi pematikan (evaluasi 0) untuk suku jumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kondisi pengaktifan (evaluasi 1) untuk suku produk dan kondisi pematikan (evaluasi 0) untuk suku jumlah.</p>
  <h4>Poin bahasan</h4>
  <p>Suku produk bernilai 1 hanya jika seluruh literalnya bernilai 1; suku jumlah bernilai 0 hanya jika seluruh literalnya bernilai 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku produk <code>P = x_1 x_2 ... x_k</code> (<code>k &lt;= n</code>); suku jumlah <code>S = x_1 + x_2 + ... + x_k</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah baris tabel kebenaran yang dicakup sebuah suku produk <code>k</code>-literal pada fungsi <code>n</code>-variabel adalah tepat <code>2^{n-k}</code> baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 variabel <code>(A,B,C,D)</code>, suku <code>AB'</code> (<code>k=2</code>) bernilai 1 pada <code>2^{4-2} = 4</code> baris (<code>1000, 1001, 1010, 1011</code>). Latihan: Berapa baris yang membuat <code>(A+C'+D)</code> bernilai 0?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan matematis murni fungsi Boolean; tidak membahas arus atau tegangan transistor. Sumber: Floyd (2015), Bab 4.5 Boolean Analysis of Logic Circuits.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.A (Literal dan variabel switching biner); mengarah ke Bab 3.C (Ruang fungsi switching untuk n variabel masukan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suku produk dengan lebih sedikit literal mencakup lebih sedikit baris, padahal justru mencakup lebih banyak baris.</p>
  </details>

  <details>
  <summary><h3>C. Ruang fungsi switching untuk n variabel masukan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah baris tabel kebenaran dan total fungsi Boolean berbeda untuk <code>n</code> variabel masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah baris tabel kebenaran dan total fungsi Boolean berbeda untuk <code>n</code> variabel masukan.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk <code>n</code> variabel ada <code>2^n</code> kombinasi masukan dan <code>2^{2^n}</code> fungsi Boolean unik; pertumbuhan sangat cepat untuk <code>n &gt;= 4</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>|Domain| = 2^n</code>; <code>|F_n| = 2^{2^n}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pertumbuhan: <code>n=1 -&gt; 4</code>; <code>n=2 -&gt; 16</code>; <code>n=3 -&gt; 256</code>; <code>n=4 -&gt; 65.536</code>; <code>n=5 -&gt; 4.294.967.296</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 variabel terdapat 65.536 fungsi berbeda yang masing-masing direpresentasikan unik oleh satu himpunan minterm dari <code>{m_0..m_{15}}</code>. Latihan: Tentukan berapa banyak fungsi 3-variabel yang memiliki tepat 2 buah minterm (<code>C(8,2)</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kombinatorika ruang fungsi switching sebagai dasar motivasi minimisasi otomatis. Sumber: Mano &amp; Ciletti (2018), Bab 2.7 Other Logic Operations.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.B (Suku produk (product term) dan suku jumlah (sum term)); mengarah ke Bab 3.D (Penggunaan vektor kebenaran dan tabel kebenaran ringkas).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah fungsi <code>n</code>-variabel sebagai <code>2^n</code> alih-alih <code>2^{2^n}</code>.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan vektor kebenaran dan tabel kebenaran ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel kebenaran dalam urutan biner baku dan membaca vektor keluaran secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel kebenaran dalam urutan biner baku dan membaca vektor keluaran secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurutan baris dari <code>0</code> sampai <code>2^n - 1</code>, penandaan baris keluaran <code>1</code> (on-set), keluaran <code>0</code> (off-set), dan kondisi bebas <code>X</code> (dc-set).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi domain: <code>ON(F) union OFF(F) union DC(F) = {0, 1, ..., 2^n - 1}</code> dan saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fungsi sepenuhnya terdefinisi (<em>completely specified</em>), <code>DC(F) = empty</code> sehingga <code>|ON(F)| + |OFF(F)| = 2^n</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>n = 3</code> dan <code>ON(F) = {1,3,5}</code> dengan <code>DC(F) = {7}</code>, maka <code>OFF(F) = {0,2,4,6}</code>. Latihan: Tentukan <code>OFF(F)</code> untuk <code>n = 4</code> dengan <code>ON = {0,2,4,6,8,10}</code> dan <code>DC = {12,14}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari redundansi dengan Buku 25; fokus pada pemetaan langsung ke vektor fungsi Boolean. Sumber: Roth &amp; Kinney (2014), Unit 4 Minterm and Maxterm Expansions.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.C (Ruang fungsi switching untuk n variabel masukan); mengarah ke Bab 3.E (Metrik biaya ekspresi: suku, literal, dan masukan gerbang).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan elemen <em>don't care</em> ke dalam <code>ON(F)</code> maupun <code>OFF(F)</code> secara bersamaan sehingga partisi tidak lagi saling lepas.</p>
  </details>

  <details>
  <summary><h3>E. Metrik biaya ekspresi: suku, literal, dan masukan gerbang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi dua ekspresi ekuivalen menggunakan metrik biaya objektif dua-level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi dua ekspresi ekuivalen menggunakan metrik biaya objektif dua-level.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah suku (gerbang level-1), jumlah literal (masukan gerbang level-1), dan biaya total masukan gerbang termasuk gerbang level-2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk SOP dengan <code>T &gt;= 2</code> suku dan total <code>L</code> literal: biaya masukan gerbang <code>G_in = L + T</code> (dengan asumsi literal berkomplemen tersedia langsung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih solusi dengan <code>T</code> terkecil, atau <code>L</code> terkecil bila jumlah suku sama, sesuai kriteria optimasi yang ditetapkan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F_1 = AB + BC + AC</code> memiliki <code>T=3, L=6, G_in=9</code>; sedangkan bentuk kanoniknya memiliki <code>T=4, L=12, G_in=16</code> (hemat 7 masukan gerbang). Latihan: Hitung <code>T</code>, <code>L</code>, dan <code>G_in</code> untuk <code>F = A'B + AC' + D</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya dievaluasi pada tingkat gerbang ideal tanpa memasukkan panjang kabel atau luas silikon. Sumber: Roth &amp; Kinney (2014), Unit 5; Mano &amp; Ciletti (2018), Bab 3.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.D (Penggunaan vektor kebenaran dan tabel kebenaran ringkas); mengarah ke Bab 4.A (Definisi minterm dan pemetaan indeks biner).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung masukan gerbang OR level-2 (atau AND level-2 pada POS) ketika membandingkan biaya masukan gerbang total.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Minterm dan Notasi Kanonik Sigma m(...)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami definisi minterm sebagai suku produk paling spesifik yang bernilai 1 pada tepat satu baris tabel kebenaran, beserta cara menuliskan fungsi sepenuhnya dalam bentuk Canonical Sum of Products (SOP).</p>

  <details>
  <summary><h3>A. Definisi minterm dan pemetaan indeks biner</h3></summary>
  <p><strong>Catatan:</strong> Membentuk suku produk minterm <code>m_i</code> langsung dari representasi biner indeks <code>i</code> untuk sembarang <code>n</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk suku produk minterm <code>m_i</code> langsung dari representasi biner indeks <code>i</code> untuk sembarang <code>n</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan pembentukan: bit <code>1</code> ditulis sebagai variabel tak berkomplemen, bit <code>0</code> ditulis sebagai variabel berkomplemen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <code>n = 3</code> <code>(A,B,C)</code>: <code>m_0 = A'B'C'</code>, <code>m_5 = AB'C</code>, <code>m_7 = ABC</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: konversi <code>i</code> ke biner <code>n</code>-bit <code>(b_{n-1}...b_0)_2</code>; jika <code>b_j = 1</code> tulis <code>x_j</code>, jika <code>b_j = 0</code> tulis <code>x_j'</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>(A,B,C,D)</code>, <code>i = 10 = (1010)_2</code> menghasilkan <code>m_{10} = AB'CD'</code>. Latihan: Tuliskan minterm <code>m_3</code> dan <code>m_{12}</code> untuk fungsi 4 variabel <code>(W,X,Y,Z)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada minterm standar; tidak membahas maxterm (Bab 5). Sumber: Mano &amp; Ciletti (2018), Bab 2.6, Tabel 2.3 Minterms and Maxterms.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.E (Metrik biaya ekspresi: suku, literal, dan masukan gerbang); mengarah ke Bab 4.B (Sifat ortogonalitas dan partisi minterm).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan POS secara keliru pada minterm dengan menulis bit 0 sebagai variabel tanpa komplemen.</p>
  </details>

  <details>
  <summary><h3>B. Sifat ortogonalitas dan partisi minterm</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tidak ada dua minterm berbeda yang bernilai 1 pada baris masukan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak ada dua minterm berbeda yang bernilai 1 pada baris masukan yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Produk dua minterm berbeda selalu 0; jumlah seluruh <code>2^n</code> minterm selalu bernilai 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>m_i * m_j = 0</code> untuk <code>i != j</code>; <code>m_i * m_i = m_i</code>; <code>Sigma_{i=0}^{2^n - 1} m_i = 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ortogonalitas untuk menguji apakah dua ekspresi kanonik saling lepas atau tumpang tindih secara langsung melalui irisan himpunan indeksnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F = Sigma m(1,3,5)</code> dan <code>G = Sigma m(2,3,6)</code> memiliki irisan <code>F * G = Sigma m(3) = m_3</code>. Latihan: Tentukan hasil <code>Sigma m(0,2,4) + Sigma m(2,5,7)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat aljabar minterm pada satu ruang variabel yang sama. Sumber: Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.A (Definisi minterm dan pemetaan indeks biner); mengarah ke Bab 4.C (Ekspansi aljabar ekspresi sembarang ke kanonik SOP).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penjumlahan dua daftar minterm harus menggandakan indeks yang muncul dua kali; hukum idempoten memastikan tiap indeks cukup ditulis satu kali.</p>
  </details>

  <details>
  <summary><h3>C. Ekspansi aljabar ekspresi sembarang ke kanonik SOP</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ekspresi Boolean tak lengkap menjadi canonical SOP tanpa menggambar tabel kebenaran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah ekspresi Boolean tak lengkap menjadi canonical SOP tanpa menggambar tabel kebenaran penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk setiap suku produk yang kehilangan variabel <code>x_j</code>, kalikan suku tersebut dengan <code>(x_j + x_j')</code> lalu distribusikan dan hapus suku duplikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>P = P * (x_j + x_j') = Px_j + Px_j'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftar variabel yang absen pada tiap suku; (2) sisipkan <code>(v + v')</code> satu per satu; (3) kembangkan distribusi; (4) urutkan literal; (5) eliminasi duplikat dan tuliskan indeks <code>Sigma m(...)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = A + B'C</code>. Suku <code>A = A(B+B')(C+C') = ABC+ABC'+AB'C+AB'C' = m_7+m_6+m_5+m_4</code>; suku <code>B'C = (A+A')B'C = m_5+m_1</code>. Gabungan tanpa duplikat: <code>Sigma m(1,4,5,6,7)</code>. Latihan: Ekspansikan <code>F(A,B,C) = A'B + C</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ekspansi aljabar murni menggunakan identitas <code>X + X' = 1</code>. Sumber: Mano &amp; Ciletti (2018), Bab 2.6, Example 2.4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.B (Sifat ortogonalitas dan partisi minterm); mengarah ke Bab 4.D (Ekstraksi canonical SOP langsung dari tabel kebenaran).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghapus suku duplikat seperti <code>m_5</code> saat merangkai daftar minterm hasil ekspansi.</p>
  </details>

  <details>
  <summary><h3>D. Ekstraksi canonical SOP langsung dari tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel kebenaran dan langsung menuliskan ekspresi canonical SOP dari seluruh baris bernilai 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca tabel kebenaran dan langsung menuliskan ekspresi canonical SOP dari seluruh baris bernilai 1.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap baris <code>i</code> dengan <code>F = 1</code> menyumbang tepat satu minterm <code>m_i</code> ke penjumlahan canonical SOP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F = Sigma_{i in ON(F)} m_i</code>; dengan tambahan <em>don't care</em>: <code>F = Sigma m(...) + d(...)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua baris dengan keluaran 1, baca kombinasi biner <code>(x_{n-1}...x_0)</code>, konversi ke desimal <code>i</code>, lalu urutkan menaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baris <code>001, 011, 110, 111</code> menghasilkan <code>F = 1</code>, maka <code>F(A,B,C) = Sigma m(1,3,6,7) = A'B'C + A'BC + ABC' + ABC</code>. Latihan: Tuliskan canonical SOP untuk fungsi mayoritas 3-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi terdefinisi penuh; kondisi <em>don't care</em> ditandai terpisah. Sumber: Floyd (2015), Bab 4.6 Standard Forms of Boolean Expressions.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.C (Ekspansi aljabar ekspresi sembarang ke kanonik SOP); mengarah ke Bab 4.E (Peran minterm pada dekoder biner (konteks TI SN74LS138)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan baris bernilai 0 ke dalam notasi <code>Sigma m(...)</code> sehingga sebenarnya menghasilkan komplemen fungsi <code>F'</code>.</p>
  </details>

  <details>
  <summary><h3>E. Peran minterm pada dekoder biner (konteks TI SN74LS138)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep matematis minterm dengan keluaran unik dekoder biner 3-ke-8 nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan konsep matematis minterm dengan keluaran unik dekoder biner 3-ke-8 nyata.</p>
  <h4>Poin bahasan</h4>
  <p>TI SN74LS138 menghasilkan 8 keluaran aktif-rendah <code>Y_0'..Y_7'</code>; tiap keluaran aktif-rendah setara dengan komplemen minterm <code>m_i'</code> (yaitu maxterm <code>M_i</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk SN74LS138 aktif (<code>G1=1, G2A'=0, G2B'=0</code>): <code>Y_i = m_i' = M_i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membentuk fungsi <code>F = Sigma m(i_1, i_2, ...)</code> menggunakan dekoder aktif-rendah, gabungkan keluaran <code>Y_{i_1}, Y_{i_2}, ...</code> ke gerbang NAND (karena <code>(m_a' * m_b')' = m_a + m_b</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = Sigma m(1,4,7)</code> diwujudkan pada SN74LS138 dengan menghubungkan pin <code>Y_1, Y_4, Y_7</code> ke sebuah gerbang NAND 3-masukan. Latihan: Pilih pin keluaran SN74LS138 dan gerbang luar untuk <code>F = Sigma m(0,2,5)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyoroti pemetaan minterm ke jalur keluaran aktif-rendah; desain penuh dekoder ada di buku komponen kombinasional. Sumber: Texas Instruments <em>SN74LS138</em> Datasheet (3-Line to 8-Line Decoders/Demultiplexers).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.D (Ekstraksi canonical SOP langsung dari tabel kebenaran); mengarah ke Bab 5.A (Definisi maxterm dan aturan inversi indeks biner).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang OR pada keluaran aktif-rendah SN74LS138 tanpa menyadari bahwa keluarannya bernilai 0 saat aktif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Maxterm dan Notasi Kanonik Pi M(...)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep dual dari minterm, yaitu maxterm sebagai suku jumlah paling spesifik yang bernilai 0 pada tepat satu baris tabel kebenaran, serta pembentukan Canonical Product of Sums (POS).</p>

  <details>
  <summary><h3>A. Definisi maxterm dan aturan inversi indeks biner</h3></summary>
  <p><strong>Catatan:</strong> Membentuk suku jumlah maxterm <code>M_i</code> secara tepat dari representasi biner indeks <code>i</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk suku jumlah maxterm <code>M_i</code> secara tepat dari representasi biner indeks <code>i</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan maxterm kebalikan dari minterm: bit <code>0</code> ditulis tanpa komplemen, bit <code>1</code> ditulis berkomplemen agar suku jumlah bernilai <code>0</code> tepat pada baris <code>i</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <code>n = 3</code> <code>(A,B,C)</code>: <code>M_0 = A + B + C</code>, <code>M_5 = A' + B + C'</code>, <code>M_7 = A' + B' + C'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: tulis <code>i</code> dalam biner <code>n</code>-bit; untuk tiap bit <code>b_j = 0</code> tulis <code>x_j</code>, untuk tiap bit <code>b_j = 1</code> tulis <code>x_j'</code>, lalu hubungkan dengan <code>+</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>(A,B,C,D)</code>, <code>i = 6 = (0110)_2</code> menghasilkan <code>M_6 = A + B' + C' + D</code>. Uji di <code>(0,1,1,0)</code>: <code>0+0+0+0 = 0</code>. Latihan: Tuliskan <code>M_1</code> dan <code>M_{13}</code> untuk 4 variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembentukan dan sifat aljabar maxterm. Sumber: Mano &amp; Ciletti (2018), Bab 2.6, Tabel 2.3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.E (Peran minterm pada dekoder biner (konteks TI SN74LS138)); mengarah ke Bab 5.B (Identitas hubungan komplemen M_i = m_i&#x27;).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan bit 1 tanpa komplemen pada maxterm sehingga suku tersebut bernilai 1 (bukan 0) pada baris indeksnya.</p>
  </details>

  <details>
  <summary><h3>B. Identitas hubungan komplemen M_i = m_i&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan fundamental antara minterm dan maxterm berindeks sama melalui hukum De Morgan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan hubungan fundamental antara minterm dan maxterm berindeks sama melalui hukum De Morgan.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap maxterm <code>M_i</code> tepat merupakan komplemen dari minterm <code>m_i</code>, dan sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>M_i = m_i'</code> dan <code>m_i = M_i'</code>; serta <code>M_i + M_j = 1</code> untuk <code>i != j</code>; <code>Pi_{i=0}^{2^n-1} M_i = 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti untuk <code>n=2</code>, <code>i=2 (10)</code>: <code>m_2 = AB'</code> sehingga <code>m_2' = (AB')' = A' + B = M_2</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>m_{11}' = (AB'CD)' = A' + B + C' + D' = M_{11}</code>. Latihan: Buktikan bahwa <code>M_4 + M_6 = 1</code> secara aljabar untuk 3 variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hubungan per-indeks; konversi fungsi penuh dibahas pada Bab 6. Sumber: Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.A (Definisi maxterm dan aturan inversi indeks biner); mengarah ke Bab 5.C (Ekspansi aljabar ekspresi sembarang ke canonical POS).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>M_i = m_{2^n - 1 - i}</code>; sebenarnya indeksnya tetap sama, hanya bentuk literalnya yang saling dikomplemenkan.</p>
  </details>

  <details>
  <summary><h3>C. Ekspansi aljabar ekspresi sembarang ke canonical POS</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ekspresi Boolean tak lengkap ke bentuk canonical POS memakai identitas <code>X * X' = 0</code> dan distributif kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah ekspresi Boolean tak lengkap ke bentuk canonical POS memakai identitas <code>X * X' = 0</code> dan distributif kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk tiap faktor jumlah yang kehilangan variabel <code>x_j</code>, tambahkan <code>(x_j * x_j')</code> lalu gunakan distributif <code>S + x_j x_j' = (S + x_j)(S + x_j')</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>S = S + 0 = S + x_j x_j' = (S + x_j)(S + x_j')</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi variabel hilang di tiap suku jumlah; (2) tambahkan produk komplemennya; (3) distribusikan; (4) hapus faktor duplikat; (5) ubah tiap faktor menjadi <code>M_i</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = (A + B)(A' + C)</code>. Faktor 1: <code>(A+B+C)(A+B+C') = M_0 M_1</code>. Faktor 2: <code>(A'+B+C)(A'+B'+C) = M_4 M_6</code>. Hasil: <code>Pi M(0,1,4,6)</code>. Latihan: Ekspansikan <code>F(A,B,C) = A'(B + C')</code> ke canonical POS.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode aljabar murni tanpa perantara tabel kebenaran. Sumber: Mano &amp; Ciletti (2018), Bab 2.6, Example 2.5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.B (Identitas hubungan komplemen M_i = m_i&#x27;); mengarah ke Bab 5.D (Ekstraksi canonical POS langsung dari tabel kebenaran).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan suku jumlah dengan <code>(x_j + x_j')</code> seperti metode SOP sehingga hanya memutar bentuk tanpa memunculkan maxterm.</p>
  </details>

  <details>
  <summary><h3>D. Ekstraksi canonical POS langsung dari tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Menyusun canonical POS dari himpunan baris tabel kebenaran yang menghasilkan keluaran <code>0</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun canonical POS dari himpunan baris tabel kebenaran yang menghasilkan keluaran <code>0</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh baris <code>OFF(F)</code> menyumbang satu faktor <code>M_i</code> pada perkalian canonical POS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F = Pi_{i in OFF(F)} M_i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua baris bernilai <code>F = 0</code>, catat indeks desimalnya dalam urutan menaik, lalu tuliskan <code>Pi M(...)</code> dan jabarkan tiap faktornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>F(A,B,C) = 0</code> hanya pada baris <code>000, 010, 101</code>, maka <code>F = Pi M(0,2,5) = (A+B+C)(A+B'+C)(A'+B+C')</code>. Latihan: Tuliskan canonical POS untuk fungsi XOR 2-variabel <code>A xor B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi terdefinisi penuh. Sumber: Floyd (2015), Bab 4.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.C (Ekspansi aljabar ekspresi sembarang ke canonical POS); mengarah ke Bab 5.E (Kapan memilih canonical POS dibanding canonical SOP).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil baris keluaran <code>1</code> alih-alih <code>0</code> ketika menulis notasi <code>Pi M(...)</code>.</p>
  </details>

  <details>
  <summary><h3>E. Kapan memilih canonical POS dibanding canonical SOP</h3></summary>
  <p><strong>Catatan:</strong> Menentukan representasi kanonik yang lebih ringkas berdasarkan rasio jumlah 1 dan 0 pada tabel kebenaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan representasi kanonik yang lebih ringkas berdasarkan rasio jumlah 1 dan 0 pada tabel kebenaran.</p>
  <h4>Poin bahasan</h4>
  <p>Jika <code>|OFF(F)| &lt; |ON(F)|</code> maka canonical POS memiliki lebih sedikit faktor; sebaliknya canonical SOP lebih ringkas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah suku kanonik SOP: <code>|ON(F)|</code>; jumlah faktor kanonik POS: <code>|OFF(F)|</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan <code>|ON(F)|</code> dan <code>|OFF(F)|</code> terhadap ambang <code>2^{n-1}</code> sebelum menulis ekspansi lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 variabel, jika <code>|ON(F)| = 13</code> maka <code>|OFF(F)| = 3</code>; canonical POS hanya memuat 3 faktor dibandingkan 13 minterm. Latihan: Tentukan bentuk kanonik lebih ringkas untuk detektor <code>x &gt;= 2</code> pada 3 variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan awal representasi; perbandingan biaya akhir pasca-minimisasi dibahas di Bab 11. Sumber: Mano &amp; Ciletti (2018), Bab 2.6; Harris &amp; Harris (2021), Bab 2.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.D (Ekstraksi canonical POS langsung dari tabel kebenaran); mengarah ke Bab 6.A (Konversi langsung Sigma m ke Pi M dan sebaliknya).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memaksa penggunaan SOP meski 14 dari 16 baris bernilai 1 sehingga pengerjaan menjadi jauh lebih panjang dan rawan salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Konversi Kanonik antara Tabel Kebenaran, SOP, dan POS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan prosedur konversi instan antar-notasi kanonik (Sigma m, Pi M, dan komplemen fungsi) tanpa kehilangan informasi.</p>

  <details>
  <summary><h3>A. Konversi langsung Sigma m ke Pi M dan sebaliknya</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi ekspresi dari bentuk kanonik SOP ke POS (dan sebaliknya) menggunakan sifat komplemen himpunan indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi ekspresi dari bentuk kanonik SOP ke POS (dan sebaliknya) menggunakan sifat komplemen himpunan indeks.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks maxterm tepat adalah seluruh indeks dalam <code>{0, ..., 2^n - 1}</code> yang tidak muncul pada daftar minterm.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Sigma m(S) = Pi M(U \ S)</code> dengan <code>U = {0, 1, ..., 2^n - 1}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan nilai <code>n</code> agar semesta <code>U</code> benar; (2) tulis semua indeks yang absen dari <code>S</code>; (3) ganti simbol <code>Sigma m</code> menjadi <code>Pi M</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>n = 3</code>, <code>F(A,B,C) = Sigma m(0,1,3,5,7)</code> langsung setara dengan <code>Pi M(2,4,6)</code>. Latihan: Konversi <code>G(A,B,C,D) = Pi M(1,3,5,7,9,11,13,15)</code> ke bentuk <code>Sigma m(...)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk fungsi sepenuhnya terdefinisi; fungsi dengan <em>don't care</em> ditangani pada subbab 6.E. Sumber: Mano &amp; Ciletti (2018), Bab 2.6 Conversion Between Canonical Forms.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.E (Kapan memilih canonical POS dibanding canonical SOP); mengarah ke Bab 6.B (Konversi ke bentuk komplemen F&#x27; dalam notasi kanonik).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menetapkan batas semesta <code>U</code> (misal menggunakan 0..7 padahal fungsi 4 variabel bersemesta 0..15).</p>
  </details>

  <details>
  <summary><h3>B. Konversi ke bentuk komplemen F&#x27; dalam notasi kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi kanonik <code>F'</code> dalam bentuk SOP maupun POS secara instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ekspresi kanonik <code>F'</code> dalam bentuk SOP maupun POS secara instan.</p>
  <h4>Poin bahasan</h4>
  <p><code>F'</code> bernilai 1 tepat pada baris saat <code>F</code> bernilai 0, sehingga himpunan minterm <code>F'</code> sama dengan himpunan maxterm <code>F</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>F = Sigma m(S) = Pi M(U \ S)</code>, maka <code>F' = Sigma m(U \ S) = Pi M(S)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi ini ketika ingin meminimisasi <code>F'</code> lewat K-map SOP lalu menegasikan kembali menjadi POS untuk <code>F</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = Sigma m(1,4,5,6)</code> memiliki <code>F' = Sigma m(0,2,3,7) = Pi M(1,4,5,6)</code>. Latihan: Tentukan kedua bentuk kanonik dari <code>F'</code> jika <code>F(A,B,C) = Pi M(0,3,6)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pada himpunan indeks kanonik. Sumber: Mano &amp; Ciletti (2018), Bab 2.6; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.A (Konversi langsung Sigma m ke Pi M dan sebaliknya); mengarah ke Bab 6.C (Konversi bentuk standar ke tabel kebenaran tanpa ekspansi penuh).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan indeks saat membentuk <code>F'</code> atau mengira <code>(Sigma m(S))' = Pi M(U \ S)</code> padahal seharusnya <code>Pi M(S)</code>.</p>
  </details>

  <details>
  <summary><h3>C. Konversi bentuk standar ke tabel kebenaran tanpa ekspansi penuh</h3></summary>
  <p><strong>Catatan:</strong> Mengisi tabel kebenaran secara cepat dari ekspresi standar SOP atau POS dengan metode penandaan pola bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisi tabel kebenaran secara cepat dari ekspresi standar SOP atau POS dengan metode penandaan pola bit.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk SOP, tiap suku produk langsung menandai <code>1</code> pada baris yang cocok (tanda don't care <code>-</code> pada variabel hilang). Untuk POS, tiap faktor jumlah menandai <code>0</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola <code>A'C</code> pada <code>(A,B,C)</code> adalah <code>0-1</code>, yaitu baris <code>001 (1)</code> dan <code>011 (3)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah tiap suku menjadi pola triner <code>{0,1,-}</code>, ekspansikan tanda <code>-</code>, dan gabungkan seluruh indeks (OR untuk SOP, AND/0 untuk POS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = A'C + BC'</code> memberi pola <code>0-1 -&gt; {1,3}</code> dan <code>-10 -&gt; {2,6}</code>; maka <code>ON(F) = {1,2,3,6}</code>. Latihan: Tentukan <code>OFF(F)</code> untuk <code>F(A,B,C) = (A+B')(B+C)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi analisis fungsi 3 hingga 5 variabel. Sumber: Floyd (2015), Bab 4.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.B (Konversi ke bentuk komplemen F&#x27; dalam notasi kanonik); mengarah ke Bab 6.D (Uji kesetaraan dua ekspresi Boolean menggunakan kanonik).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca pola faktor jumlah POS seolah menandai nilai <code>1</code>, padahal faktor jumlah menandai nilai <code>0</code>.</p>
  </details>

  <details>
  <summary><h3>D. Uji kesetaraan dua ekspresi Boolean menggunakan kanonik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara pasti apakah dua ekspresi berbeda (SOP vs POS vs campuran) merepresentasikan fungsi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara pasti apakah dua ekspresi berbeda (SOP vs POS vs campuran) merepresentasikan fungsi yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Karena bentuk kanonik SOP bersifat unik, dua ekspresi ekuivalen jika dan hanya jika himpunan minterm keduanya identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F_1 == F_2  &lt;=&gt;  ON(F_1) == ON(F_2)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah <code>F_1</code> dan <code>F_2</code> ke bentuk <code>Sigma m(...)</code> dengan urutan variabel sama, lalu bandingkan himpunan indeksnya elemen demi elemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F_1 = AB + A'C + BC</code> dan <code>F_2 = (A+C)(A'+B)</code> keduanya menghasilkan <code>Sigma m(1,3,6,7)</code> sehingga terbukti ekuivalen. Latihan: Uji kesetaraan <code>A'B' + AB</code> dan <code>(A+B')(A'+B)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kesetaraan aljabar penuh melalui bentuk kanonik tunggal. Sumber: Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.C (Konversi bentuk standar ke tabel kebenaran tanpa ekspansi penuh); mengarah ke Bab 6.E (Konversi fungsi tidak sepenuhnya terdefinisi (dengan don&#x27;t care)).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan ekspresi dengan urutan variabel berbeda (misal <code>F_1(A,B,C)</code> vs <code>F_2(C,B,A)</code>) sehingga indeks tidak sebanding.</p>
  </details>

  <details>
  <summary><h3>E. Konversi fungsi tidak sepenuhnya terdefinisi (dengan don&#x27;t care)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi notasi <code>Sigma m + d</code> menjadi <code>Pi M + D</code> tanpa menghilangkan himpunan kondisi <em>don't care</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi notasi <code>Sigma m + d</code> menjadi <code>Pi M + D</code> tanpa menghilangkan himpunan kondisi <em>don't care</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan indeks <em>don't care</em> tetap sama pada kedua representasi; hanya himpunan <code>ON</code> dan <code>OFF</code> yang saling melengkapi sisanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Sigma m(ON) + d(DC) == Pi M(U \ (ON union DC)) * D(DC)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sisihkan <code>DC</code> terlebih dahulu, baru hitung <code>OFF = U \ (ON union DC)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 4 variabel BCD (<code>DC = {10,11,12,13,14,15}</code>), jika <code>ON = {0,2,4,6,8}</code> maka <code>OFF = {1,3,5,7,9}</code>, sehingga <code>Pi M(1,3,5,7,9) * D(10,11,12,13,14,15)</code>. Latihan: Konversi <code>Sigma m(0,3,4) + d(2,7)</code> untuk 3 variabel ke bentuk <code>Pi M</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan pada fungsi yang memiliki kombinasi masukan mustahil atau tidak digunakan (seperti BCD 10..15). Sumber: Mano &amp; Ciletti (2018), Bab 3.6 Don't-Care Conditions.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.D (Uji kesetaraan dua ekspresi Boolean menggunakan kanonik); mengarah ke Bab 7.A (Anatomi rangkaian dua-level AND-OR dan OR-AND).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan indeks <em>don't care</em> ke daftar maxterm wajib <code>OFF</code> sehingga kebebasan optimasi hilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Standar (Non-Kanonik) SOP/POS dan Komplemen Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur dua-level non-kanonik (standar SOP dan standar POS) serta teknik aljabar konversi dua-level melalui komplemen dan faktorisasi.</p>

  <details>
  <summary><h3>A. Anatomi rangkaian dua-level AND-OR dan OR-AND</h3></summary>
  <p><strong>Catatan:</strong> Memetakan langsung bentuk standar SOP ke struktur AND-OR dan bentuk standar POS ke struktur OR-AND.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan langsung bentuk standar SOP ke struktur AND-OR dan bentuk standar POS ke struktur OR-AND.</p>
  <h4>Poin bahasan</h4>
  <p>Standar SOP membentuk gerbang AND pada level-1 dan satu gerbang OR pada level-2; standar POS membentuk gerbang OR level-1 dan satu gerbang AND level-2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SOP: <code>F = Sum_{j=1}^{T} P_j</code>; POS: <code>F = Prod_{j=1}^{T} S_j</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah suku hanya memiliki 1 literal (misal <code>A</code>), literal tersebut langsung masuk ke gerbang level-2 tanpa membutuhkan gerbang level-1 tersendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F = A + B'C + CD'</code> memerlukan 2 gerbang AND 2-masukan dan 1 gerbang OR 3-masukan (total 7 masukan gerbang). Latihan: Gambarkan struktur gerbang dua-level untuk <code>F = (A+B)(C'+D)E</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan konseptual dua-level; detail IC dan fan-in dibahas pada Buku 26. Sumber: Mano &amp; Ciletti (2018), Bab 2.6 dan Bab 3.7.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.E (Konversi fungsi tidak sepenuhnya terdefinisi (dengan don&#x27;t care)); mengarah ke Bab 7.B (Mengubah ekspresi sembarang (multi-level) ke standar SOP).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan gerbang AND 1-masukan untuk suku tunggal <code>A</code> saat menghitung jumlah gerbang pada SOP.</p>
  </details>

  <details>
  <summary><h3>B. Mengubah ekspresi sembarang (multi-level) ke standar SOP</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum De Morgan dan hukum distributif pertama untuk meratakan ekspresi bertingkat menjadi standar SOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum De Morgan dan hukum distributif pertama untuk meratakan ekspresi bertingkat menjadi standar SOP.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah baku: (1) turunkan semua tanda komplemen hingga ke literal; (2) distribusikan seluruh perkalian terhadap penjumlahan; (3) sederhanakan dengan idempoten dan absorpsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>(A + B)(C + D) = AC + AD + BC + BD</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil akhir: tidak boleh ada tanda kurung tersisa dan tidak boleh ada komplemen yang menaungi lebih dari satu variabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>((A+B')C)' + D = (A'B + C') + D = A'B + C' + D</code>. Latihan: Ubah <code>(A + B(C' + D))'</code> ke bentuk standar SOP.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi aljabar murni tanpa menghilangkan variabel. Sumber: Floyd (2015), Bab 4.6; Roth &amp; Kinney (2014), Unit 2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.A (Anatomi rangkaian dua-level AND-OR dan OR-AND); mengarah ke Bab 7.C (Mengubah ekspresi sembarang ke standar POS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan ekspansi pada bentuk bertingkat seperti <code>A(B+C) + D</code> lalu melaporkannya sebagai SOP.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah ekspresi sembarang ke standar POS</h3></summary>
  <p><strong>Catatan:</strong> Meratakan ekspresi Boolean menjadi perkalian suku jumlah memakai hukum distributif kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meratakan ekspresi Boolean menjadi perkalian suku jumlah memakai hukum distributif kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) turunkan komplemen ke level literal; (2) terapkan <code>X + YZ = (X+Y)(X+Z)</code> berulang kali; (3) hapus faktor duplikat dan faktor terserap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>AB + CD = (AB + C)(AB + D) = (A+C)(B+C)(A+D)(B+D)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ekspresi kompleks, bandingkan cara langsung dengan metode cepat: cari SOP dari <code>F'</code> lalu terapkan De Morgan sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F = A'B + C' = (A' + C')(B + C')</code> (2 faktor, 4 literal). Latihan: Ubah <code>AB + C'D</code> menjadi standar POS.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi dua-level; dapat dibandingkan dengan metode negasi ganda. Sumber: Mano &amp; Ciletti (2018), Bab 3.5 Product-of-Sums Simplification.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.B (Mengubah ekspresi sembarang (multi-level) ke standar SOP); mengarah ke Bab 7.D (Trik De Morgan untuk beralih cepat antara SOP dan POS).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil <code>(A+C)(B+D)</code> sama dengan <code>AB + CD</code> (mengabaikan dua faktor silang <code>(A+D)(B+C)</code>).</p>
  </details>

  <details>
  <summary><h3>D. Trik De Morgan untuk beralih cepat antara SOP dan POS</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi bentuk minimum SOP milik <code>F'</code> menjadi bentuk minimum POS milik <code>F</code> dalam satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi bentuk minimum SOP milik <code>F'</code> menjadi bentuk minimum POS milik <code>F</code> dalam satu langkah.</p>
  <h4>Poin bahasan</h4>
  <p>Karena <code>F = (F')'</code>, setiap suku produk pada SOP(<code>F'</code>) berubah menjadi faktor jumlah pada POS(<code>F</code>) dengan semua literal terbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F' = AB' + C =&gt; F = (F')' = (A' + B)C'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kumpulkan 0 dari fungsi <code>F</code>; (2) sederhanakan <code>F'</code> dalam SOP; (3) negasikan hasil dengan De Morgan untuk memperoleh POS(<code>F</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>F' = A'B + BC'</code>, maka <code>F = (A + B')(B' + C)</code>. Latihan: Jika <code>F'(W,X,Y,Z) = W'X + YZ' + WZ</code>, tentukan POS untuk <code>F</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode paling praktis dan minim galat untuk desain POS. Sumber: Mano &amp; Ciletti (2018), Bab 3.5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.C (Mengubah ekspresi sembarang ke standar POS); mengarah ke Bab 7.E (Bentuk standar degenerate dan non-degenerate).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda komplemen pada salah satu literal saat menegasikan suku produk ke suku jumlah.</p>
  </details>

  <details>
  <summary><h3>E. Bentuk standar degenerate dan non-degenerate</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bentuk dua-level yang benar-benar memerlukan dua tahap dari bentuk yang merosot menjadi satu gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bentuk dua-level yang benar-benar memerlukan dua tahap dari bentuk yang merosot menjadi satu gerbang.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi 1-suku (seperti <code>F = ABC</code>) atau konstanta (<code>F = 0</code>, <code>F = 1</code>) disebut bentuk merosot (degenerate) karena tidak membutuhkan gerbang level-2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F = 1</code> (konstanta tinggi), <code>F = 0</code> (konstanta rendah), <code>F = P_1</code> (tunggal AND), <code>F = S_1</code> (tunggal OR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ekspresi memuat tepat 1 suku sebelum merancang logika dua-level agar tidak memboroskan gerbang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F = Sigma m(0,1,2,3)</code> untuk 3 variabel menyederhana menjadi <code>F = A'</code> (0 gerbang). Latihan: Identifikasi apakah <code>F(A,B,C) = Pi M(0,1,2,3)</code> merosot ke literal tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi struktur ekspresi Boolean dua-level. Sumber: Mano &amp; Ciletti (2018), Bab 3.8 Other Two-Level Implementations.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.D (Trik De Morgan untuk beralih cepat antara SOP dan POS); mengarah ke Bab 8.A (Rumusan teorema ekspansi Shannon untuk satu variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan fungsi konstan 0 atau 1 sebagai kasus error saat minimisasi padahal keduanya valid sebagai hasil akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema Ekspansi Shannon dan Dekomposisi Fungsi Boolean</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teorema ekspansi Shannon sebagai landasan teoretis dekomposisi fungsi SOP/POS menjadi sub-fungsi yang lebih kecil dan sebagai dasar representasi keputusan biner.</p>

  <details>
  <summary><h3>A. Rumusan teorema ekspansi Shannon untuk satu variabel</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sembarang fungsi Boolean <code>F</code> terhadap satu variabel pemisah (<em>splitting variable</em>) <code>x_i</code> menjadi kofaktor positif dan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan sembarang fungsi Boolean <code>F</code> terhadap satu variabel pemisah (<em>splitting variable</em>) <code>x_i</code> menjadi kofaktor positif dan negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Kofaktor negatif <code>F_{x_i'} = F(..., x_i=0, ...)</code> dan kofaktor positif <code>F_{x_i} = F(..., x_i=1, ...)</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk SOP: <code>F = x_i' * F_{x_i'} + x_i * F_{x_i}</code>. Bentuk POS: <code>F = (x_i + F_{x_i'})(x_i' + F_{x_i})</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pilih variabel <code>x_i</code>; (2) substitusi <code>x_i = 0</code> untuk kofaktor negatif; (3) substitusi <code>x_i = 1</code> untuk kofaktor positif; (4) gabungkan sesuai rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F(A,B,C) = AB + A'C + BC</code>, ekspansi terhadap <code>A</code> memberi <code>F_{A'} = C + BC = C</code> dan <code>F_A = B + BC = B</code>, sehingga <code>F = A'C + AB</code>. Latihan: Ekspansikan <code>F = AB' + BC + A'C</code> terhadap <code>B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ekspansi aljabar SOP dan POS; tidak membahas BDD tingkat lanjut. Sumber: Roth &amp; Kinney (2014), Unit 9; Harris &amp; Harris (2021), Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.E (Bentuk standar degenerate dan non-degenerate); mengarah ke Bab 8.B (Kaitan langsung ekspansi Shannon dengan minterm dan maxterm).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pasangan kofaktor pada bentuk POS sehingga menulis <code>(x_i + F_{x_i})</code> alih-alih <code>(x_i + F_{x_i'})</code>.</p>
  </details>

  <details>
  <summary><h3>B. Kaitan langsung ekspansi Shannon dengan minterm dan maxterm</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa penerapan ekspansi Shannon secara rekursif pada seluruh <code>n</code> variabel menghasilkan bentuk kanonik SOP dan POS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa penerapan ekspansi Shannon secara rekursif pada seluruh <code>n</code> variabel menghasilkan bentuk kanonik SOP dan POS.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah ekspansi dilakukan terhadap semua variabel <code>x_1, ..., x_n</code>, setiap kofaktor mengecil menjadi konstanta <code>0</code> atau <code>1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F = Sum_{b in {0,1}^n} F(b) * m_{val(b)}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya kofaktor bernilai <code>1</code> yang mempertahankan mintermnya pada bentuk SOP; hanya kofaktor bernilai <code>0</code> yang mempertahankan maxtermnya pada bentuk POS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspansi rekursif 2-variabel <code>F(A,B)</code> memberi <code>A'B'F(0,0) + A'BF(0,1) + AB'F(1,0) + ABF(1,1)</code>. Latihan: Turunkan bentuk POS rekursif 2-variabel dari rumus dual Shannon.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan teoretis rekursif yang mengukuhkan keunikan bentuk kanonik. Sumber: Mano &amp; Ciletti (2018), Bab 2.6; Roth &amp; Kinney (2014), Unit 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.A (Rumusan teorema ekspansi Shannon untuk satu variabel); mengarah ke Bab 8.C (Pemilihan variabel pemisah dan penyederhanaan kofaktor).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kedalaman <code>n-1</code> sehingga menyisakan variabel tak terekspansi pada ekspresi kanonik.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan variabel pemisah dan penyederhanaan kofaktor</h3></summary>
  <p><strong>Catatan:</strong> Memilih variabel pemisah yang menghasilkan kofaktor paling sederhana atau saling bergantung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih variabel pemisah yang menghasilkan kofaktor paling sederhana atau saling bergantung.</p>
  <h4>Poin bahasan</h4>
  <p>Variabel yang muncul paling sering (baik asli maupun komplemen) biasanya paling efektif menurunkan jumlah literal kofaktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keunikan: jika <code>F_{x_i'} == F_{x_i}</code>, maka <code>F</code> tidak bergantung pada <code>x_i</code> (variabel redundan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji variabel kandidat satu per satu; jika dua kofaktor identik, buang variabel tersebut dari ekspresi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = AB + AB' + A'C</code> diekspansi terhadap <code>B</code> menghasilkan <code>F_{B'} = A + A'C = A + C</code> dan <code>F_B = A + A'C = A + C</code>; karena identik, <code>B</code> redundan sehingga <code>F = A + C</code>. Latihan: Uji independensi variabel <code>C</code> pada <code>F = ABC + A'C + AB</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Heuristik dekomposisi manual untuk fungsi 3 hingga 5 variabel. Sumber: Roth &amp; Kinney (2014), Unit 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.B (Kaitan langsung ekspansi Shannon dengan minterm dan maxterm); mengarah ke Bab 8.D (Ekspansi Shannon multi-variabel untuk tabel fungsi 4+ variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyederhanakan kofaktor dengan absorpsi sebelum membandingkan <code>F_{x_i'}</code> dan <code>F_{x_i}</code>.</p>
  </details>

  <details>
  <summary><h3>D. Ekspansi Shannon multi-variabel untuk tabel fungsi 4+ variabel</h3></summary>
  <p><strong>Catatan:</strong> Memecah fungsi 4 variabel menjadi 4 kofaktor 2-variabel untuk analisis cepat atau implementasi berstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah fungsi 4 variabel menjadi 4 kofaktor 2-variabel untuk analisis cepat atau implementasi berstruktur.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi 2 variabel <code>(A,B)</code> membagi tabel kebenaran 16 baris menjadi 4 blok masing-masing 4 baris <code>F_{00}, F_{01}, F_{10}, F_{11}</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F = A'B'F_{00} + A'BF_{01} + AB'F_{10} + ABF_{11}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan baris berdasarkan dua MSB <code>(A,B)</code> lalu sederhanakan tiap sub-fungsi 2-variabel <code>(C,D)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F(A,B,C,D) = Sigma m(0,1,2,3,5,7,14,15)</code>: <code>F_{00}=1</code>, <code>F_{01}=D</code>, <code>F_{10}=0</code>, <code>F_{11}=C</code>, maka <code>F = A'B' + A'BD + ABC</code>. Latihan: Dekomposisikan <code>Sigma m(2,3,4,6,8,9,10,11)</code> terhadap <code>(A,B)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya teknik dekomposisi aljabar; rangkaian multiplexer dibahas di Buku 30. Sumber: Harris &amp; Harris (2021), Bab 2.8 Multiplexers (sebagai landasan teori kofaktor).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.C (Pemilihan variabel pemisah dan penyederhanaan kofaktor); mengarah ke Bab 8.E (Sifat kofaktor: sifat monotonik (unate) dan konsensus).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin indeks baris global (0..15) tanpa menguranginya dengan offset blok (<code>4*k</code>) saat membaca kofaktor <code>(C,D)</code>.</p>
  </details>

  <details>
  <summary><h3>E. Sifat kofaktor: sifat monotonik (unate) dan konsensus</h3></summary>
  <p><strong>Catatan:</strong> Mengenali fungsi unate positif/negatif dari kofaktor Shannon untuk mempercepat verifikasi minimisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali fungsi unate positif/negatif dari kofaktor Shannon untuk mempercepat verifikasi minimisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi unate positif dalam <code>x_i</code> jika <code>F_{x_i'} &lt;= F_{x_i}</code>; semua bentuk minimum SOP fungsi unate positif bebas dari <code>x_i'</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi implisit: <code>F_{x_i'} &lt;= F_{x_i}  &lt;=&gt;  F_{x_i'} * F_{x_i}' = 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemeriksaan unate untuk langsung mendeteksi jika sebuah ekspresi mengandung komplemen yang tidak perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F = AB + BC + AC</code> bersifat unate positif terhadap semua variabel sehingga mustahil memiliki literal berkomplemen di bentuk SOP minimumnya. Latihan: Periksa apakah <code>F = A'B + AC</code> bersifat unate pada <code>A</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar praktis fungsi unate sebagai sifat pendukung verifikasi. Sumber: Roth &amp; Kinney (2014), Unit 3 dan Unit 6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.D (Ekspansi Shannon multi-variabel untuk tabel fungsi 4+ variabel); mengarah ke Bab 9.A (Prinsip kode Gray dan adjasensi geometris (Hamming 1)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi yang memiliki solusi tanpa komplemen otomatis berbentuk konstanta.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Struktur Peta Karnaugh (K-Map) 2 dan 3 Variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metode grafis Peta Karnaugh (K-map) berdasarkan pengkodean Gray agar dua sel bertetangga selalu memiliki jarak Hamming 1 sehingga adjasensi aljabar terlihat langsung.</p>

  <details>
  <summary><h3>A. Prinsip kode Gray dan adjasensi geometris (Hamming 1)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa urutan kolom K-map harus memakai kode Gray <code>00, 01, 11, 10</code> dan bukan urutan biner biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa urutan kolom K-map harus memakai kode Gray <code>00, 01, 11, 10</code> dan bukan urutan biner biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Dua sel yang bersebelahan secara horizontal, vertikal, atau melingkar (<em>wrap-around</em>) tepat berbeda pada 1 bit variabel sehingga langsung dapat disatukan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan Gray 2-bit: <code>(00, 01, 11, 10)</code>; jarak Hamming antar elemen berurutan dan ujung-ke-ujung selalu <code>d_H = 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menggunakan urutan <code>00, 01, 10, 11</code> karena <code>01</code> dan <code>10</code> berjarak Hamming 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 3 variabel <code>A \ BC</code>, sel <code>m_0 (000)</code> bertetangga langsung dengan <code>m_2 (010)</code> di sisi kanan-kiri melingkar sehingga <code>m_0 + m_2 = A'C'</code>. Latihan: Daftar 3 tetangga langsung sel <code>m_5 (101)</code> pada K-map 3 variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri adjasensi K-map; sifat lengkap Gray code ada di Buku 25. Sumber: Mano &amp; Ciletti (2018), Bab 3.2 The Map Method.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.E (Sifat kofaktor: sifat monotonik (unate) dan konsensus); mengarah ke Bab 9.B (Pemetaan tabel kebenaran ke K-map 2 variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun sumbu kolom secara biner <code>00, 01, 10, 11</code> sehingga pasangan minterm bertetangga tidak sah.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan tabel kebenaran ke K-map 2 variabel</h3></summary>
  <p><strong>Catatan:</strong> Mengisi dan membaca seluruh bentuk pengelompokan optimal pada K-map 2 variabel (4 sel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengisi dan membaca seluruh bentuk pengelompokan optimal pada K-map 2 variabel (4 sel).</p>
  <h4>Poin bahasan</h4>
  <p>Susunan indeks: baris <code>A=0</code> berisi <code>m_0, m_1</code>; baris <code>A=1</code> berisi <code>m_2, m_3</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran kelompok valid adalah perpangkatan dua: <code>1, 2, 4</code> sel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompok 1 sel = 2 literal; kelompok 2 sel = 1 literal; kelompok 4 sel = konstanta <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B) = Sigma m(0,1,2)</code> memiliki dua kelompok 2-sel: <code>{m_0,m_1} = A'</code> dan <code>{m_0,m_2} = B'</code>, hasil <code>F = A' + B'</code>. Latihan: Minimisasi <code>F(A,B) = Sigma m(1,2)</code> dan jelaskan mengapa tidak bisa dikelompokkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus dasar 2 variabel <code>(A,B)</code>. Sumber: Floyd (2015), Bab 4.8 The Karnaugh Map.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.A (Prinsip kode Gray dan adjasensi geometris (Hamming 1)); mengarah ke Bab 9.C (Pemetaan indeks K-map 3 variabel (orientasi A \ BC)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan sel diagonal <code>m_1</code> dan <code>m_2</code> padahal jarak Hamming antara <code>01</code> dan <code>10</code> adalah 2.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan indeks K-map 3 variabel (orientasi A \ BC)</h3></summary>
  <p><strong>Catatan:</strong> Menghafal dan memverifikasi peta indeks 8 sel 3 variabel agar bebas galat transposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghafal dan memverifikasi peta indeks 8 sel 3 variabel agar bebas galat transposisi.</p>
  <h4>Poin bahasan</h4>
  <p>Baris <code>A=0</code>: <code>m_0, m_1, m_3, m_2</code>; Baris <code>A=1</code>: <code>m_4, m_5, m_7, m_6</code>. Perhatikan kolom 3 dan 4 ditukar posisinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran kelompok valid: <code>1, 2, 4, 8</code> sel dengan jumlah literal berturut-turut <code>3, 2, 1, 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis label biner dan indeks desimal kecil di sudut tiap kotak saat latihan untuk mencegah salah letak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C) = Sigma m(0,2,4,6)</code> membentuk satu kelompok 4-sel di kolom <code>00</code> dan <code>10</code> melingkar, menghasilkan <code>F = C'</code>. Latihan: Minimisasi <code>F(A,B,C) = Sigma m(1,3,5,6,7)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Orientasi standar baris 1-variabel dan kolom 2-variabel. Sumber: Mano &amp; Ciletti (2018), Bab 3.2, Fig. 3.3 Three-Variable K-Map.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.B (Pemetaan tabel kebenaran ke K-map 2 variabel); mengarah ke Bab 9.D (Aturan pengelompokan optimal: implikant, prima, dan esensial).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi <code>m_2</code> dan <code>m_3</code> (lupa bahwa kolom Gray menempatkan <code>11</code> sebelum <code>10</code>).</p>
  </details>

  <details>
  <summary><h3>D. Aturan pengelompokan optimal: implikant, prima, dan esensial</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi implikant prima (PI) dan implikant prima esensial (EPI) secara ketat pada K-map.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi implikant prima (PI) dan implikant prima esensial (EPI) secara ketat pada K-map.</p>
  <h4>Poin bahasan</h4>
  <p>Implikant prima adalah kelompok persegi panjang berpangkat dua sebesar mungkin; implikant prima esensial adalah PI yang mencakup setidaknya satu minterm yang tidak tercakup PI lain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>EPI</code> wajib dipilih dalam setiap solusi SOP minimum (untuk fungsi tanpa tie-breaking kompleks).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cari seluruh kelompok maksimal (PI); (2) tandai minterm yang hanya dilingkupi 1 PI (EPI); (3) pilih PI tambahan seminimal mungkin untuk menutup sisa minterm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>F(A,B,C) = Sigma m(0,2,3,5,7)</code>, <code>{m_0,m_2}=A'C'</code> (EPI karena <code>m_0</code>), <code>{m_5,m_7}=AC</code> (EPI karena <code>m_5</code>), sedangkan <code>{m_2,m_3}=A'B</code> dan <code>{m_3,m_7}=BC</code> berebut menutup <code>m_3</code>. Solusi: <code>A'C' + AC + A'B</code> atau <code>A'C' + AC + BC</code>. Latihan: Tentukan seluruh PI dan EPI dari <code>Sigma m(0,1,2,5,6,7)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi formal dan visual; algoritma tabulasi dibahas di Bab 13 dan 14. Sumber: Roth &amp; Kinney (2014), Unit 5 Karnaugh Maps.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.C (Pemetaan indeks K-map 3 variabel (orientasi A \ BC)); mengarah ke Bab 9.E (Menggunakan tumpang tindih (overlap) secara sah untuk ukuran maksimal).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kelompok yang masih dapat diperbesar menjadi 2x lipat sehingga menghasilkan suku yang berlebih literalnya.</p>
  </details>

  <details>
  <summary><h3>E. Menggunakan tumpang tindih (overlap) secara sah untuk ukuran maksimal</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kembali sel 1 yang sudah tercakup guna memperbesar ukuran kelompok sel 1 yang belum tercakup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan kembali sel 1 yang sudah tercakup guna memperbesar ukuran kelompok sel 1 yang belum tercakup.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam aljabar Boolean berlaku <code>X + X = X</code>, sehingga tumpang tindih sel tidak mengubah fungsi tetapi memangkas jumlah literal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Idempotensi: <code>m_i + m_i = m_i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perbesar setiap kelompok ke ukuran <code>2^k</code> terbesar yang mungkin meski menabrak kelompok lain, lalu pada akhir proses buang kelompok yang seluruh anggotanya sudah tercakup penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>F(A,B,C) = Sigma m(1,3,5,7,6)</code>, sel <code>m_7</code> digunakan bersama oleh kelompok 4-sel <code>{1,3,5,7} = C</code> dan kelompok 2-sel <code>{6,7} = AB</code>; hasil <code>F = C + AB</code> (3 literal, lebih hemat dari <code>C + ABC'</code>). Latihan: Sederhanakan <code>Sigma m(0,2,4,5,6)</code> menggunakan overlap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperbolehkan kelompok redundan (semua selnya sudah dicakup penuh oleh kelompok lain yang terpilih). Sumber: Floyd (2015), Bab 4.9 Karnaugh Map SOP Minimization.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.D (Aturan pengelompokan optimal: implikant, prima, dan esensial); mengarah ke Bab 10.A (Peta indeks dan topologi torus K-map 4 variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari tumpang tindih karena mengira tiap sel hanya boleh dilingkari satu kali sehingga menghasilkan literal lebih banyak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Peta Karnaugh 4 Variabel dan Pengelompokan Optimal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas K-map ke 4 variabel (16 sel), menyoroti seluruh bentuk geometri pengelompokan termasuk sudut-ke-sudut dan tepi melingkar dua arah (toroidal).</p>

  <details>
  <summary><h3>A. Peta indeks dan topologi torus K-map 4 variabel</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan seluruh 16 minterm <code>m_0..m_{15}</code> pada K-map 4 variabel <code>(AB \ CD)</code> secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan seluruh 16 minterm <code>m_0..m_{15}</code> pada K-map 4 variabel <code>(AB \ CD)</code> secara presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Kedua sumbu memakai kode Gray <code>00, 01, 11, 10</code>; tepi atas menyatu dengan tepi bawah, dan tepi kiri menyatu dengan tepi kanan (topologi torus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris <code>00</code>: <code>0,1,3,2</code>; <code>01</code>: <code>4,5,7,6</code>; <code>11</code>: <code>12,13,15,14</code>; <code>10</code>: <code>8,9,11,10</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hafal pola tukar ganda: kolom ke-3/4 bertukar dan baris ke-3/4 bertukar sehingga setiap perpindahan langkah orthogonal selalu <code>d_H = 1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sel <code>m_0 (0000)</code> memiliki tepat 4 tetangga: <code>m_1, m_2, m_4, m_8</code>. Latihan: Sebutkan 4 tetangga langsung dari sel <code>m_{10} (1010)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada orientasi baku baris <code>AB</code> dan kolom <code>CD</code>. Sumber: Mano &amp; Ciletti (2018), Bab 3.3 Four-Variable K-Map, Fig. 3.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.E (Menggunakan tumpang tindih (overlap) secara sah untuk ukuran maksimal); mengarah ke Bab 10.B (Pengelompokan 16, 8, 4, 2, dan 1 sel beserta eliminasi literal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan kolom namun lupa menukar urutan baris <code>11</code> dan <code>10</code> sehingga <code>m_8</code> dan <code>m_{12}</code> tertukar.</p>
  </details>

  <details>
  <summary><h3>B. Pengelompokan 16, 8, 4, 2, dan 1 sel beserta eliminasi literal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara langsung berapa literal yang tersisa untuk setiap ukuran kelompok pada 4 variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan secara langsung berapa literal yang tersisa untuk setiap ukuran kelompok pada 4 variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran kelompok <code>2^k</code> mengeliminasi tepat <code>k</code> variabel, menyisakan <code>4 - k</code> literal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>16 sel -&gt; 0 lit</code>; <code>8 sel -&gt; 1 lit</code>; <code>4 sel -&gt; 2 lit</code>; <code>2 sel -&gt; 3 lit</code>; <code>1 sel -&gt; 4 lit</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa variabel yang tidak pernah berubah nilainya di seluruh sel anggota kelompok; variabel itulah yang dipertahankan dalam suku produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kelompok 8-sel pada kolom <code>CD = 01</code> dan <code>11</code> hanya menyisakan <code>D</code> (konstan 1), sedangkan <code>A,B,C</code> semuanya berubah. Latihan: Tentukan suku produk dari kelompok 4-sel <code>{m_5, m_7, m_{13}, m_{15}}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis ukuran dan eliminasi literal pada <code>n = 4</code>. Sumber: Floyd (2015), Bab 4.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.A (Peta indeks dan topologi torus K-map 4 variabel); mengarah ke Bab 10.C (Pola pengelompokan tepi melingkar dan empat sudut).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kelompok 6 sel atau 12 sel yang bukan perpangkatan dua sehingga tidak dapat diwakili satu suku produk.</p>
  </details>

  <details>
  <summary><h3>C. Pola pengelompokan tepi melingkar dan empat sudut</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pengelompokan lintas batas kiri-kanan, atas-bawah, dan empat sudut <code>{m_0, m_2, m_8, m_{10}}</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pengelompokan lintas batas kiri-kanan, atas-bawah, dan empat sudut <code>{m_0, m_2, m_8, m_{10}}</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Empat sudut peta saling bertetangga secara toroidal karena <code>(0000, 0010, 1000, 1010)</code> memiliki nilai tetap <code>B = 0</code> dan <code>D = 0</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>{m_0, m_2, m_8, m_{10}} = B'D'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek secara sistematis setiap kali ada sel 1 di tepi kiri/kanan, atas/bawah, atau keempat sudut sebelum mengunci kelompok kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C,D) = Sigma m(0,2,4,6,8,10,12,14)</code> menyatu menjadi 2 kelompok 4-sel yang bergabung menjadi 8-sel <code>D'</code>. Latihan: Minimisasi <code>F(A,B,C,D) = Sigma m(0,2,5,7,8,10)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola geometri non-kontigu secara visual di K-map 4 variabel. Sumber: Mano &amp; Ciletti (2018), Bab 3.3, Example 3.5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.B (Pengelompokan 16, 8, 4, 2, dan 1 sel beserta eliminasi literal); mengarah ke Bab 10.D (Menangani fungsi multi-solusi dan penentuan penutup minimum).</p>
  <h4>Kesalahan umum</h4>
  <p>Melingkari empat sudut sebagai dua pasangan terpisah (<code>B'C'D' + B'CD'</code>) alih-alih satu kuad <code>B'D'</code>.</p>
  </details>

  <details>
  <summary><h3>D. Menangani fungsi multi-solusi dan penentuan penutup minimum</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan K-map yang tidak memiliki cukup EPI (termasuk pola siklis tanpa EPI sama sekali).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan K-map yang tidak memiliki cukup EPI (termasuk pola siklis tanpa EPI sama sekali).</p>
  <h4>Poin bahasan</h4>
  <p>Setelah semua EPI dipilih, jika masih ada sel 1 sisa dengan dua atau lebih opsi PI berbiaya sama, bentuk setiap solusi valid dan catat ekuivalensinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh klasik siklis 4-variabel: <code>Sigma m(0,1,3,7,15,14,12,8)</code> (pola cincin 8 sel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah suku <code>T</code> dan total literal <code>L</code> dari setiap kombinasi penutup yang tersisa; pilih yang terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cincin <code>Sigma m(0,1,3,7,15,14,12,8)</code> memiliki 8 buah PI 2-sel dan 0 EPI; dua solusi minimum saling lepas sama-sama membutuhkan 4 suku (12 literal), misalnya <code>A'B'C' + A'CD + ABC + AC'D'</code>. Latihan: Temukan solusi kedua yang ekuivalen untuk cincin tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyelesaian visual K-map 4 variabel; metode aljabar siklis formal ada di Bab 15. Sumber: Roth &amp; Kinney (2014), Unit 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.C (Pola pengelompokan tepi melingkar dan empat sudut); mengarah ke Bab 10.E (Strategi verifikasi cepat hasil K-map 4 variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih 5 suku karena mengambil kelompok secara acak tanpa memeriksa pola penutup bergantian.</p>
  </details>

  <details>
  <summary><h3>E. Strategi verifikasi cepat hasil K-map 4 variabel</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi ekspresi minimum hasil K-map terhadap daftar minterm awal agar bebas kehilangan sel atau kelebihan sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi ekspresi minimum hasil K-map terhadap daftar minterm awal agar bebas kehilangan sel atau kelebihan sel.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung ulang himpunan indeks dari tiap suku minimum; gabungannya harus tepat sama dengan <code>ON(F)</code> awal (tanpa elemen asing di luar <code>ON</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dua arah: (1) tidak ada false negative (semua <code>m_i in ON</code> tercakup); (2) tidak ada false positive (tidak ada <code>m_j in OFF</code> tercakup).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi pola biner setiap suku hasil; pastikan jumlah indeks unik cocok tepat dengan <code>|ON(F)|</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil <code>B'D' + A'BD</code> mencakup <code>{0,2,8,10}</code> dan <code>{5,7}</code> (total 6 sel); cocokkan satu per satu dengan <code>Sigma m(0,2,5,7,8,10)</code>. Latihan: Periksa apakah <code>AC' + B'D</code> valid untuk <code>Sigma m(1,3,8,9,12,13)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi manual sistematis di atas kertas. Sumber: Harris &amp; Harris (2021), Bab 2.7 Karnaugh Maps.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.D (Menangani fungsi multi-solusi dan penentuan penutup minimum); mengarah ke Bab 11.A (Asal fisik dan makna logika kondisi don&#x27;t care).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung total jumlah sel 1 tanpa memeriksa identitas indeksnya (bisa saja salah tempat namun jumlah kebetulan sama).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Minimisasi SOP dan POS pada K-Map dengan Kondisi Don&#x27;t Care</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara mengeksploitasi kondisi don't care (X) secara cerdas untuk memperbesar kelompok K-map baik pada minimisasi SOP (lingkari 1) maupun POS (lingkari 0).</p>

  <details>
  <summary><h3>A. Asal fisik dan makna logika kondisi don&#x27;t care</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan suatu kombinasi masukan sah diperlakukan sebagai <code>X</code> (bebas bernilai 0 atau 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan suatu kombinasi masukan sah diperlakukan sebagai <code>X</code> (bebas bernilai 0 atau 1).</p>
  <h4>Poin bahasan</h4>
  <p>Dua sumber utama: kombinasi masukan yang secara fisik tidak pernah terjadi (misal BCD 1010..1111) dan kombinasi saat keluaran sistem diabaikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi: <code>F = Sigma m(ON) + d(DC)</code> atau <code>F = Pi M(OFF) * D(DC)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap sel <code>X</code> dapat dianggap <code>1</code> jika membantu memperbesar kelompok SOP, atau dianggap <code>0</code> jika tidak membantu; tidak pernah wajib dicakup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kode BCD 4-bit, hanya 10 dari 16 baris valid; 6 baris <code>{10,11,12,13,14,15}</code> merupakan <em>don't care</em> permanen. Latihan: Sebutkan kondisi <em>don't care</em> pada sistem kontrol 3 sensor di mana suhu tidak mungkin sekaligus di atas 100 C dan di bawah 0 C.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi sintesis kombinasional; tidak membahas don't care sekuensial. Sumber: Mano &amp; Ciletti (2018), Bab 3.6 Don't-Care Conditions.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.E (Strategi verifikasi cepat hasil K-map 4 variabel); mengarah ke Bab 11.B (Prosedur minimisasi SOP optimal dengan don&#x27;t care).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat lingkaran khusus yang isinya hanya sel <code>X</code> saja tanpa satu pun sel <code>1</code> (atau <code>0</code> pada POS).</p>
  </details>

  <details>
  <summary><h3>B. Prosedur minimisasi SOP optimal dengan don&#x27;t care</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan inklusi selektif sel <code>X</code> saat menentukan PI dan EPI pada K-map SOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aturan inklusi selektif sel <code>X</code> saat menentukan PI dan EPI pada K-map SOP.</p>
  <h4>Poin bahasan</h4>
  <p>PI dibentuk dari gabungan sel <code>1</code> dan <code>X</code>, tetapi status esensial (EPI) hanya diuji berdasarkan cakupan sel <code>1</code> sejati.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat penutup: <code>ON(F) subset Union(PI terpilih) subset (ON(F) union DC(F))</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) isi <code>1</code> dan <code>X</code>; (2) lingkari kelompok terbesar yang memuat minimal satu sel <code>1</code>; (3) tentukan EPI hanya dari sel <code>1</code> yang terisolasi; (4) abaikan sisa <code>X</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(W,X,Y,Z) = Sigma m(1,3,7,11,15) + d(0,2,5)</code>. Kelompok 8-sel tidak ada, tetapi <code>{0,1,2,3} = W'X'</code> (memakai <code>d(0,2)</code>) dan <code>{1,3,5,7} = W'Z</code> (memakai <code>d(5)</code>) bersama <code>{3,7,11,15} = YZ</code>; solusi minimum adalah <code>W'X' + YZ</code> atau <code>W'Z + YZ</code> (hemat karena <code>W'Z</code> tidak butuh <code>d(0,2)</code>, bahkan <code>YZ + W'X'</code> sama-sama 4 literal). Latihan: Minimisasi <code>Sigma m(0,2,5,8,10) + d(4,6,12,14)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk SOP dua-level. Sumber: Mano &amp; Ciletti (2018), Bab 3.6, Example 3.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.A (Asal fisik dan makna logika kondisi don&#x27;t care); mengarah ke Bab 11.C (Prosedur minimisasi POS langsung dengan mengelompokkan sel 0).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah PI bersifat esensial hanya karena mencakup sel <code>X</code> secara tunggal.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur minimisasi POS langsung dengan mengelompokkan sel 0</h3></summary>
  <p><strong>Catatan:</strong> Meminimisasi POS langsung pada K-map dengan melingkari seluruh sel <code>0</code> (plus <code>X</code> seperlunya) untuk memperoleh <code>F'</code> lalu menerapkan De Morgan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meminimisasi POS langsung pada K-map dengan melingkari seluruh sel <code>0</code> (plus <code>X</code> seperlunya) untuk memperoleh <code>F'</code> lalu menerapkan De Morgan.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kelompok sel <code>0</code> menghasilkan satu suku produk pada <code>F'</code>; menegasikannya langsung menghasilkan faktor jumlah pada POS(<code>F</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sel <code>0</code> pada kelompok memiliki variabel tetap <code>v=1</code>, tulis <code>v'</code> di faktor POS; jika <code>v=0</code>, tulis <code>v</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) isi sel kosong sebagai <code>0</code>; (2) lingkari semua <code>0</code> dengan bantuan <code>X</code>; (3) tuliskan <code>F'</code> sebagai SOP; (4) negasikan dengan De Morgan menjadi POS(<code>F</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F(A,B,C,D) = Sigma m(0,1,2,5,8,9,10)</code> menyisakan 9 sel <code>0</code>. Mengelompokkan sel <code>0</code> memberi <code>F' = AB + CD + BD'</code> sehingga <code>F = (A'+B')(C'+D')(B'+D)</code> (3 faktor, 6 literal). Latihan: Cari POS minimum untuk <code>F(A,B,C,D) = Sigma m(1,3,5,7,13,15) + d(0,2,4,6)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kelebihan metode POS langsung dibanding mencari SOP terlebih dulu. Sumber: Mano &amp; Ciletti (2018), Bab 3.5 Product-of-Sums Simplification.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.B (Prosedur minimisasi SOP optimal dengan don&#x27;t care); mengarah ke Bab 11.D (Perbandingan biaya SOP minimum vs POS minimum pada fungsi yang sama).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca polaritas literal faktor POS seperti SOP sehingga seluruh literal dalam hasil POS terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan biaya SOP minimum vs POS minimum pada fungsi yang sama</h3></summary>
  <p><strong>Catatan:</strong> Memilih bentuk implementasi paling hemat (SOP atau POS) dengan membandingkan biaya setelah kedua bentuk diminimisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih bentuk implementasi paling hemat (SOP atau POS) dengan membandingkan biaya setelah kedua bentuk diminimisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak selalu bentuk kanonik yang lebih pendek menghasilkan bentuk minimum yang lebih pendek; keduanya wajib diuji bila margin biaya tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik: <code>G_in = L + T</code> (dengan <code>T &gt;= 2</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimisasi SOP dan POS secara terpisah, hitung <code>(T, L, G_in)</code> untuk masing-masing, lalu pilih yang paling rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F = Sigma m(0,1,2,5,8,9,10)</code>: SOP minimum <code>B'D' + B'C' + A'C'D</code> (<code>T=3, L=7, G_in=10</code>) sedangkan POS minimum <code>(A'+B')(C'+D')(B'+D)</code> (<code>T=3, L=6, G_in=9</code>), sehingga POS lebih hemat 1 literal. Latihan: Bandingkan biaya SOP vs POS untuk <code>Sigma m(0,2,4,6,8,10,12,13,14)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria keputusan murni berbasis jumlah suku <code>T</code>, literal <code>L</code>, dan masukan gerbang <code>G_in</code>. Sumber: Roth &amp; Kinney (2014), Unit 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.C (Prosedur minimisasi POS langsung dengan mengelompokkan sel 0); mengarah ke Bab 11.E (Perangkap perbedaan fungsi akhir akibat pemanfaatan don&#x27;t care berbeda).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan SOP pasti lebih murah hanya karena sudah biasa dipakai tanpa mengecek bentuk POS-nya.</p>
  </details>

  <details>
  <summary><h3>E. Perangkap perbedaan fungsi akhir akibat pemanfaatan don&#x27;t care berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa SOP minimum dan POS minimum dari fungsi dengan <em>don't care</em> dapat bernilai berbeda pada baris <code>X</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyadari bahwa SOP minimum dan POS minimum dari fungsi dengan <em>don't care</em> dapat bernilai berbeda pada baris <code>X</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Dua implementasi sama-sama benar selama identik pada seluruh baris <code>ON</code> dan <code>OFF</code>; perbedaan hanya pada baris <code>DC</code> sepenuhnya sah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F_SOP(i) = F_POS(i)</code> wajib untuk semua <code>i in ON union OFF</code>; boleh berbeda untuk <code>i in DC</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menguji dua jawaban berbeda pada soal ber-<em>don't care</em>, uji hanya pada himpunan <code>ON</code> dan <code>OFF</code> (abaikan keluaran pada baris <code>DC</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>Sigma m(1,3,7) + d(0,2)</code>, SOP bisa mengambil <code>d(0,2)</code> sehingga <code>F(0)=1</code>, sedangkan POS bisa membiarkan <code>d(0)=0</code> sehingga <code>F(0)=0</code>. Keduanya sah. Latihan: Jelaskan mengapa tabel kebenaran hasil akhir <code>F_SOP</code> dan <code>F_POS</code> tidak harus identik 100% bila ada <code>d</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek verifikasi penting pada fungsi tidak sepenuhnya terdefinisi. Sumber: Floyd (2015), Bab 4.10; Mano &amp; Ciletti (2018), Bab 3.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.D (Perbandingan biaya SOP minimum vs POS minimum pada fungsi yang sama); mengarah ke Bab 12.A (Konstruksi dua lapis K-map 5 variabel (32 sel)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jawaban salah hanya karena saat disubstitusi pada kombinasi <em>don't care</em> nilainya berbeda dengan solusi kunci.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Peta Karnaugh 5 dan 6 Variabel serta Batas Visualisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi berlapis (layering) K-map untuk 5 dan 6 variabel serta mengidentifikasi batas praktis metode visual sehingga memotivasi algoritma tabulasi Quine-McCluskey.</p>

  <details>
  <summary><h3>A. Konstruksi dua lapis K-map 5 variabel (32 sel)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun K-map 5 variabel <code>(A,B,C,D,E)</code> sebagai dua K-map 4 variabel yang bertumpuk pada dimensi <code>A=0</code> dan <code>A=1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun K-map 5 variabel <code>(A,B,C,D,E)</code> sebagai dua K-map 4 variabel yang bertumpuk pada dimensi <code>A=0</code> dan <code>A=1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Dua sel berada pada jarak Hamming 1 jika bertetangga pada satu lapisan yang sama ATAU menempati posisi baris-kolom yang identik pada lapisan <code>A=0</code> dan <code>A=1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan 0 (<code>A=0</code>): indeks <code>m_0..m_{15}</code>; Lapisan 1 (<code>A=1</code>): indeks <code>m_{16}..m_{31}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai kelompok antar-lapisan menggunakan warna atau nomor kelompok yang sama agar variabel <code>A</code> tereliminasi dengan jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kelompok 4-sel <code>{m_5, m_7, m_{21}, m_{23}}</code> berada di posisi yang sama pada kedua lapisan; untuk urutan <code>A,B,C,D,E</code> (<code>5=00101, 7=00111, 21=10101, 23=10111</code>), variabel tetap adalah <code>B'CE</code>. Latihan: Sederhanakan <code>F(A,B,C,D,E) = Sigma m(0,2,4,6,16,18,20,22)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya teknik visualisasi 2 lapisan; optimasi otomatis berada di Bab 13. Sumber: Mano &amp; Ciletti (2018), Bab 3.4 Five-Variable Map.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.E (Perangkap perbedaan fungsi akhir akibat pemanfaatan don&#x27;t care berbeda); mengarah ke Bab 12.B (Alternatif K-map 5 variabel dengan variabel pemetaan (Map-Entered Variable)).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kesesuaian sel identik antar-lapisan sehingga melewatkan pengeliminasian variabel <code>A</code>.</p>
  </details>

  <details>
  <summary><h3>B. Alternatif K-map 5 variabel dengan variabel pemetaan (Map-Entered Variable)</h3></summary>
  <p><strong>Catatan:</strong> Menyusutkan peta 5 variabel ke dalam satu kisi 4 variabel menggunakan variabel <code>E</code> di dalam sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusutkan peta 5 variabel ke dalam satu kisi 4 variabel menggunakan variabel <code>E</code> di dalam sel.</p>
  <h4>Poin bahasan</h4>
  <p>Tiap kotak mewakili pasangan <code>(2k, 2k+1)</code>: isi <code>0</code> (keduanya 0), <code>1</code> (keduanya 1), <code>E</code> (hanya ganjil 1), atau <code>E'</code> (hanya genap 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan penutup MEV: sel berisi <code>E</code> dapat dikelompokkan dengan sesama <code>E</code> atau dengan <code>1</code> (karena <code>1 = E + E'</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat kelompok untuk semua sel <code>1</code> tanpa memperhatikan <code>E</code>; (2) lingkari semua sel <code>E</code> sisa (boleh menumpang pada <code>1</code>) dan kalikan hasilnya dengan <code>E</code>; (3) ulangi untuk <code>E'</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>m_0=0, m_1=1</code> maka sel <code>0</code> diisi <code>E</code>; jika <code>m_2=1, m_3=1</code> maka sel <code>1</code> diisi <code>1</code>. Pengelompokan sel <code>(0,1)</code> memberi <code>A'B'C'E</code>. Latihan: Tentukan isi kotak MEV untuk pasangan <code>(m_8=1, m_9=0)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik ringkas praktis untuk fungsi jarang (sparse) pada 5 variabel. Sumber: Roth &amp; Kinney (2014), Unit 5 (pembahasan penghematan ukuran peta).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.A (Konstruksi dua lapis K-map 5 variabel (32 sel)); mengarah ke Bab 12.C (Struktur empat lapis K-map 6 variabel (64 sel)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan sel <code>E</code> dengan sel <code>E'</code> secara langsung sehingga menghasilkan suku kontradiksi <code>EE' = 0</code>.</p>
  </details>

  <details>
  <summary><h3>C. Struktur empat lapis K-map 6 variabel (64 sel)</h3></summary>
  <p><strong>Catatan:</strong> Memahami arsitektur 4 kisi 4 variabel <code>(AB = 00, 01, 11, 10)</code> dalam tata letak 2x2 berurutan Gray.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami arsitektur 4 kisi 4 variabel <code>(AB = 00, 01, 11, 10)</code> dalam tata letak 2x2 berurutan Gray.</p>
  <h4>Poin bahasan</h4>
  <p>Dua sel bertetangga jika berada pada posisi identik antar-kisi yang bersebelahan secara horizontal atau vertikal (bukan diagonal <code>00</code> ke <code>11</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kisi kuadran: kiri-atas <code>AB=00 (0..15)</code>, kanan-atas <code>AB=01 (16..31)</code>, kanan-bawah <code>AB=11 (48..63)</code>, kiri-bawah <code>AB=10 (32..47)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa adjasensi antar-kuadran persis seperti kode Gray 2-bit: <code>00</code> bertetangga dengan <code>01</code> dan <code>10</code>, namun tidak langsung dengan <code>11</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sel <code>m_3</code> pada <code>00</code> dan <code>m_{19}</code> pada <code>01</code> membentuk pasangan <code>A'C'D'EF</code>. Latihan: Tentukan kuadran mana saja yang bertetangga langsung dengan kuadran <code>AB = 11</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemahaman konseptual batas atas K-map manual; bukan alat utama desain industri. Sumber: Roth &amp; Kinney (2014), Unit 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.B (Alternatif K-map 5 variabel dengan variabel pemetaan (Map-Entered Variable)); mengarah ke Bab 12.D (Analisis galat manusia dan kompleksitas visual untuk n &amp;gt;= 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan kuadran <code>AB = 00</code> langsung dengan kuadran <code>AB = 11</code> (diagonal, jarak Hamming 2).</p>
  </details>

  <details>
  <summary><h3>D. Analisis galat manusia dan kompleksitas visual untuk n &amp;gt;= 5</h3></summary>
  <p><strong>Catatan:</strong> Mengukur alasan teknis mengapa K-map manual berhenti efektif pada 5–6 variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur alasan teknis mengapa K-map manual berhenti efektif pada 5–6 variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah sel tumbuh eksponensial <code>2^n</code> sementara pola adjasensi tidak dapat direpresentasikan rata secara 2D tanpa melompat lapisan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>n=4: 16 sel</code> (4 tetangga/sel); <code>n=5: 32 sel</code> (5 tetangga/sel); <code>n=6: 64 sel</code> (6 tetangga/sel); <code>n=7: 128 sel</code> (7 tetangga/sel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ambang praktis: <code>n &lt;= 4</code> pakai K-map; <code>n = 5</code> pertimbangkan K-map 2-lapis atau Quine-McCluskey; <code>n &gt;= 6</code> wajib gunakan Quine-McCluskey / perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi 6 variabel dengan 20 minterm mudah melewatkan 1 pengelompokan lintas-lapisan pada K-map sehingga membuang 1 gerbang. Latihan: Hitung jumlah maksimum pasangan 2-sel berbeda pada kubus Boolean <code>n=5</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Justifikasi transisi ke metode tabulasi Quine-McCluskey (Bab 13–14). Sumber: Mano &amp; Ciletti (2018), Bab 3.4.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.C (Struktur empat lapis K-map 6 variabel (64 sel)); mengarah ke Bab 12.E (Jembatan transisi menuju kubus Boolean dan metode tabulasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan pengerjaan K-map 6 variabel untuk sistem multi-keluaran besar tanpa verifikasi tabulasi.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan transisi menuju kubus Boolean dan metode tabulasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri sel K-map dengan notasi tanda strip <code>-</code> (don't care posisi) pada representasi kubus Quine-McCluskey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan geometri sel K-map dengan notasi tanda strip <code>-</code> (don't care posisi) pada representasi kubus Quine-McCluskey.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali dua sel <code>d_H = 1</code> disatukan pada K-map, bit yang berbeda digantikan tanda <code>-</code> (artinya variabel tereliminasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh kubus 4-variabel: <code>0100 + 0101 = 010- = A'BC'</code>; <code>010- + 110- = -10- = BC'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua suku hanya dapat digabungkan bila memiliki jumlah dan posisi tanda <code>-</code> yang persis sama, dan berbeda pada tepat 1 posisi bit <code>0</code> vs <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>0-10</code> dan <code>1-10</code> dapat digabung menjadi <code>--10</code> (<code>CD'</code>), tetapi <code>0-10</code> dan <code>01-0</code> tidak dapat digabung. Latihan: Gabungkan <code>1001, 1011, 1101, 1111</code> menjadi satu notasi kubus.</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan notasi untuk Bab 13. Sumber: Roth &amp; Kinney (2014), Unit 6 Quine-McCluskey Method.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.D (Analisis galat manusia dan kompleksitas visual untuk n &amp;gt;= 5); mengarah ke Bab 13.A (Pengelompokan minterm awal menurut bobot Hamming (jumlah bit 1)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua kubus dengan jumlah tanda strip berbeda sehingga menghasilkan ekspresi tidak valid.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Algoritma Quine-McCluskey Tahap 1: Pengelompokan dan Implikant Prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tahap pertama algoritma tabulasi Quine-McCluskey (Q-M) untuk menemukan seluruh implikant prima (PI) secara pasti, deterministik, dan dapat diprogram untuk n variabel.</p>

  <details>
  <summary><h3>A. Pengelompokan minterm awal menurut bobot Hamming (jumlah bit 1)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel awal Quine-McCluskey dengan mengelompokkan seluruh minterm (<code>ON + DC</code>) berdasarkan banyaknya angka <code>1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel awal Quine-McCluskey dengan mengelompokkan seluruh minterm (<code>ON + DC</code>) berdasarkan banyaknya angka <code>1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot Hamming <code>w(m)</code> adalah jumlah bit <code>1</code> dalam representasi biner <code>n</code>-bit; dua minterm hanya mungkin berbeda 1 bit jika selisih bobotnya tepat <code>1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok <code>G_k = {m in ON union DC | popcount(m) = k}</code> untuk <code>k = 0, 1, ..., n</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kelompok dari <code>G_0</code> hingga <code>G_n</code>; tandai asal indeks desimal setiap minterm di samping binernya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F(A,B,C,D) = Sigma m(0,1,2,5,6,7,8,9,10,14)</code>: <code>G_0={0}</code>, <code>G_1={1,2,8}</code>, <code>G_2={5,6,9,10}</code>, <code>G_3={7,14}</code>. Latihan: Kelompokkan <code>Sigma m(0,1,3,7,8,9,11,15)</code> ke <code>G_0..G_4</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tahap pengelompokan awal (Kolom I). Sumber: Roth &amp; Kinney (2014), Unit 6.1 Determination of Prime Implicants.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.E (Jembatan transisi menuju kubus Boolean dan metode tabulasi); mengarah ke Bab 13.B (Iterasi perbandingan antar-kelompok berurutan (Kolom II, III, ...)).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan minterm <em>don't care</em> pada tahap pencarian PI sehingga peluang penggabungan lebih besar hilang.</p>
  </details>

  <details>
  <summary><h3>B. Iterasi perbandingan antar-kelompok berurutan (Kolom II, III, ...)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pasangan biner/kubus dari kelompok <code>G_k</code> dan <code>G_{k+1}</code> yang berbeda pada tepat 1 posisi bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan pasangan biner/kubus dari kelompok <code>G_k</code> dan <code>G_{k+1}</code> yang berbeda pada tepat 1 posisi bit.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pasangan yang berhasil digabung menghasilkan entri baru di kolom berikutnya dengan tanda <code>-</code> pada bit pembeda, serta kedua entri induknya diberi tanda centang (<code>*</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan selisih desimal cepat: dua minterm tunggal berurutan dapat digabung jika <code>m_b - m_a = 2^p</code> (pangkat dua positif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tanda centang <code>*</code> pada setiap suku induk yang pernah ikut bergabung; suku duplikat di kolom baru digabung cukup ditulis sekali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>m_1 (0001)</code> dan <code>m_5 (0101)</code> selisih <code>4 = 2^2</code>, menghasilkan <code>0-01 (1,5)</code>; keduanya diberi centang. Latihan: Lakukan perbandingan penuh antara <code>G_1={1,2,8}</code> dan <code>G_2={5,6,9,10}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme tabulasi hingga tidak ada lagi penggabungan baru. Sumber: Roth &amp; Kinney (2014), Unit 6.1, Table 6-1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.A (Pengelompokan minterm awal menurut bobot Hamming (jumlah bit 1)); mengarah ke Bab 13.C (Ekstraksi seluruh implikant prima (entri tanpa centang)).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua suku dalam kelompok <code>G_k</code> yang sama atau melompati ke <code>G_{k+2}</code> (keduanya pasti berbeda minimal 2 bit).</p>
  </details>

  <details>
  <summary><h3>C. Ekstraksi seluruh implikant prima (entri tanpa centang)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi himpunan lengkap implikant prima dari seluruh kolom tabel Q-M yang sudah berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi himpunan lengkap implikant prima dari seluruh kolom tabel Q-M yang sudah berhenti.</p>
  <h4>Poin bahasan</h4>
  <p>Semua baris di seluruh kolom yang tidak pernah memperoleh tanda centang <code>*</code> merupakan implikant prima (PI) karena tidak dapat digabungkan dengan suku mana pun lagi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi: <code>PI = (indeks tercakup, pola kubus, suku produk)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan dari kolom terakhir mundur ke kolom pertama agar PI terbesar langsung berada di urutan atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>Sigma m(0,1,2,5,6,7,8,9,10,14)</code>, seluruh entri tanpa centang menghasilkan 7 PI: <code>(0,1,8,9)=-00-</code>, <code>(0,2,8,10)=-0-0</code>, <code>(1,5)=0-01</code>, <code>(2,6)=0-10</code>, <code>(5,7)=01-1</code>, <code>(6,7)=011-</code>, <code>(6,14)=-110</code>. Latihan: Konversi tiap pola kubus tersebut ke suku produk <code>(A,B,C,D)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Ekstraksi daftar PI sebelum tahap tabel penutup. Sumber: Roth &amp; Kinney (2014), Unit 6.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.B (Iterasi perbandingan antar-kelompok berurutan (Kolom II, III, ...)); mengarah ke Bab 13.D (Mengeliminasi duplikasi kombinatorial pada kolom lanjutan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus duplikat dengan salah sehingga menghilangkan catatan indeks minterm yang berbeda saat menggabungkan dua urutan penggabungan.</p>
  </details>

  <details>
  <summary><h3>D. Mengeliminasi duplikasi kombinatorial pada kolom lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ledakan baris kembar pada kolom 4-sel, 8-sel, dan seterusnya dengan pengecekan pola strip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah ledakan baris kembar pada kolom 4-sel, 8-sel, dan seterusnya dengan pengecekan pola strip.</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah kuad <code>(0,1,8,9)</code> selalu terbentuk melalui dua jalur berbeda: <code>(0,1)+(8,9)</code> dan <code>(0,8)+(1,9)</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gabungan menghasilkan kubus identik bila himpunan indeksnya sama dan posisi tanda <code>-</code> identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetap beri tanda centang pada keempat suku induknya meski kubus hasilnya hanya dicatat satu kali di kolom baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>(0,1,8,9)</code>, baik <code>(0,1)</code>, <code>(8,9)</code>, <code>(0,8)</code>, maupun <code>(1,9)</code> tetap harus dicentang agar tidak salah terbaca sebagai PI. Latihan: Tulis tiga jalur penggabungan yang menghasilkan kubus 8-sel.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi pencatatan tabel manual dan implementasi skrip Python/C. Sumber: Roth &amp; Kinney (2014), Unit 6.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.C (Ekstraksi seluruh implikant prima (entri tanpa centang)); mengarah ke Bab 13.E (Adaptasi algoritma Q-M untuk pencarian implikant prima POS).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencentang induk jalur kedua ketika kubus hasil sudah lebih dulu ditulis dari jalur pertama.</p>
  </details>

  <details>
  <summary><h3>E. Adaptasi algoritma Q-M untuk pencarian implikant prima POS</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Tahap 1 Q-M secara langsung pada himpunan <code>OFF(F) union DC(F)</code> untuk menghasilkan seluruh implikant prima POS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Tahap 1 Q-M secara langsung pada himpunan <code>OFF(F) union DC(F)</code> untuk menghasilkan seluruh implikant prima POS.</p>
  <h4>Poin bahasan</h4>
  <p>Karena maxterm <code>M_i</code> adalah komplemen minterm <code>m_i</code>, mengelompokkan indeks <code>OFF union DC</code> menghasilkan PI SOP dari <code>F'</code>, yang bila dinegasikan menjadi faktor jumlah prima dari <code>F</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: kubus <code>1-0-</code> pada <code>OFF(F)</code> berarti <code>AC'</code> di <code>F'</code> sehingga menjadi faktor POS <code>(A' + C)</code> di <code>F</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prosedur Q-M persis sama, cukup ganti input awal dari <code>ON</code> ke <code>OFF</code> lalu negasikan suku akhir dengan De Morgan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F(A,B,C,D) = Pi M(0,1,2,3,4,6)</code>, jalankan Q-M pada <code>{0,1,2,3,4,6}</code> sehingga diperoleh <code>(0,1,2,3)=00-- (A'B')</code> dan <code>(0,2,4,6)=0--0 (A'D')</code>; negasi menghasilkan POS <code>(A+B)(A+D)</code>. Latihan: Verifikasi bahwa <code>(A+B)(A+D) = 0</code> tepat pada baris <code>{0,1,2,3,4,6}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemakaian ulang algoritma yang sama tanpa modifikasi logika biner. Sumber: Roth &amp; Kinney (2014), Unit 6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.D (Mengeliminasi duplikasi kombinatorial pada kolom lanjutan); mengarah ke Bab 14.A (Konstruksi Tabel Implikant Prima (eksklusi kolom don&#x27;t care)).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan minterm <code>ON</code> ke Q-M lalu menegasikan hasilnya sambil berharap mendapat POS dari <code>F</code>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Algoritma Quine-McCluskey Tahap 2: Tabel Implikant Prima dan Implikant Esensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun Tabel Implikant Prima (Prime Implicant Chart) untuk memilih subset minimum dari seluruh PI hasil Tahap 1 guna menutup tepat seluruh minterm wajib ON(F).</p>

  <details>
  <summary><h3>A. Konstruksi Tabel Implikant Prima (eksklusi kolom don&#x27;t care)</h3></summary>
  <p><strong>Catatan:</strong> Membangun matriks dengan baris berupa seluruh PI dan kolom hanya berupa minterm <code>ON(F)</code> (tanpa kolom <code>DC</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun matriks dengan baris berupa seluruh PI dan kolom hanya berupa minterm <code>ON(F)</code> (tanpa kolom <code>DC</code>).</p>
  <h4>Poin bahasan</h4>
  <p>Don't care telah selesai membantu pembesaran PI di Tahap 1; pada Tahap 2 kolom <code>DC</code> dibuang agar algoritma tidak membuang biaya untuk menutup baris yang bebas nilainya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sel <code>(r, c)</code> diberi tanda <code>X</code> bila PI pada baris <code>r</code> mencakup minterm wajib <code>c in ON(F)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang setiap baris PI terhadap indeks tercakupnya dan pastikan hanya indeks yang termasuk <code>ON(F)</code> yang menjadi kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>ON={1,5,7}</code> dan <code>DC={0,3}</code>, sebuah PI <code>(0,1,3,5)</code> tetap tertulis sebagai baris penuh (murah: 2 literal), tetapi di tabel hanya menandai kolom <code>1</code> dan <code>5</code>. Latihan: Susun matriks PI untuk <code>Sigma m(0,1,2,5,6,7,8,9,10,14)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap persiapan matriks penutup himpunan (<em>set cover</em>). Sumber: Roth &amp; Kinney (2014), Unit 6.2 The Prime Implicant Chart.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.E (Adaptasi algoritma Q-M untuk pencarian implikant prima POS); mengarah ke Bab 14.B (Ekstraksi implikant prima esensial (kolom bertanda X tunggal)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan minterm <em>don't care</em> sebagai kolom tabel sehingga algoritma memaksa memilih PI ekstra untuk menutupnya.</p>
  </details>

  <details>
  <summary><h3>B. Ekstraksi implikant prima esensial (kolom bertanda X tunggal)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan seluruh EPI secara mekanis dengan memindai kolom yang tepat memiliki satu tanda <code>X</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan seluruh EPI secara mekanis dengan memindai kolom yang tepat memiliki satu tanda <code>X</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Jika sebuah kolom <code>m_j</code> hanya memiliki satu tanda <code>X</code> pada baris <code>PI_r</code>, maka <code>PI_r</code> mutlak wajib masuk solusi akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>|{r | X_{r,j} = 1}| = 1  =&gt;  PI_r in EPI</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap EPI terpilih: (1) masukkan ke himpunan solusi; (2) coret baris <code>PI_r</code>; (3) coret seluruh kolom yang juga bertanda <code>X</code> pada baris <code>PI_r</code> tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kolom <code>m_14</code> hanya bertanda <code>X</code> pada baris <code>(6,14)</code>, maka <code>(6,14)=BCD'</code> adalah EPI; coret kolom <code>6</code> dan <code>14</code> sekaligus. Latihan: Identifikasi seluruh EPI pada tabel hasil <code>Sigma m(0,2,5,6,7,8,10,12,13,14,15)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah reduksi wajib pertama pada matriks penutup. Sumber: Roth &amp; Kinney (2014), Unit 6.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.A (Konstruksi Tabel Implikant Prima (eksklusi kolom don&#x27;t care)); mengarah ke Bab 14.C (Reduksi dominasi kolom (column dominance)).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencoret kolom-kolom lain yang ikut tertutup oleh EPI terpilih sehingga kembali memilih PI redundan.</p>
  </details>

  <details>
  <summary><h3>C. Reduksi dominasi kolom (column dominance)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kolom yang didominasi untuk menyederhanakan tabel PI tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghapus kolom yang didominasi untuk menyederhanakan tabel PI tersisa.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom <code>c_2</code> mendominasi kolom <code>c_1</code> jika setiap baris yang menutup <code>c_1</code> juga menutup <code>c_2</code>; akibatnya, penutup mana pun untuk <code>c_1</code> pasti otomatis menutup <code>c_2</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Rows(c_1) subset Rows(c_2)  =&gt;  hapus kolom c_2</code> (pertahankan kolom yang LEBIH SULIT ditutup).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan kolom tersisa; selalu hapus kolom yang memuat lebih banyak tanda <code>X</code> (superset).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kolom <code>m_2</code> bertanda <code>X</code> di baris <code>{P_1, P_2}</code> dan kolom <code>m_6</code> bertanda <code>X</code> di baris <code>{P_1, P_2, P_3}</code>, maka <code>m_6</code> dapat dihapus. Latihan: Jelaskan mengapa menghapus <code>m_2</code> (yang lebih sempit) justru berbahaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan reduksi aman untuk masalah biaya seragam maupun berbobot. Sumber: Roth &amp; Kinney (2014), Unit 6.3 Petrick's Method / Reduction Rules.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.B (Ekstraksi implikant prima esensial (kolom bertanda X tunggal)); mengarah ke Bab 14.D (Reduksi dominasi baris (row dominance)).</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik menghapus kolom yang didominasi (lebih sedikit <code>X</code>) alih-alih menghapus kolom yang mendominasi.</p>
  </details>

  <details>
  <summary><h3>D. Reduksi dominasi baris (row dominance)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus baris PI yang kalah cakupan dan tidak lebih murah dari baris PI lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghapus baris PI yang kalah cakupan dan tidak lebih murah dari baris PI lain.</p>
  <h4>Poin bahasan</h4>
  <p>Baris <code>r_1</code> mendominasi baris <code>r_2</code> jika <code>Cols(r_2) subset Cols(r_1)</code> dan <code>Biaya(r_1) &lt;= Biaya(r_2)</code>; maka <code>r_2</code> dapat dihapus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hapus <code>r_2</code> (yang cakupannya lebih sempit dan biayanya minimal sama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan reduksi kolom dan baris secara bergantian dengan pencarian kolom X tunggal (<em>secondary essential PI</em>) hingga tabel kosong atau mencapai inti siklis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baris <code>P_a</code> (3 literal) menutup <code>{m_5}</code> dan baris <code>P_b</code> (2 literal) menutup <code>{m_5, m_7}</code>, maka <code>P_a</code> dihapus karena kalah segalanya. Latihan: Apa yang harus dicek bila <code>P_a</code> hanya 2 literal sedangkan <code>P_b</code> 3 literal?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku ketat jika biaya baris yang mendominasi kurang dari atau sama dengan biaya baris yang terdominasi. Sumber: Roth &amp; Kinney (2014), Unit 6.3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.C (Reduksi dominasi kolom (column dominance)); mengarah ke Bab 14.E (Evaluasi kelengkapan penutup dan tabel inti siklis).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus baris PI berbiaya lebih murah hanya karena cakupannya lebih kecil ketika mencari solusi minimum literal.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kelengkapan penutup dan tabel inti siklis</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kondisi berhenti Tahap 2: tuntas (tabel kosong) atau berhenti pada tabel inti siklis (<em>cyclic core</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kondisi berhenti Tahap 2: tuntas (tabel kosong) atau berhenti pada tabel inti siklis (<em>cyclic core</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Tabel inti siklis terjadi saat setiap kolom tersisa memiliki minimal 2 tanda <code>X</code> dan tidak ada lagi dominasi baris maupun kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status akhir: (a) kosong =&gt; solusi unik optimal tercapai; (b) siklis =&gt; selesaikan dengan Metode Petrick atau <em>branch-and-bound</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh fungsi tidak kehilangan satu pun minterm dari <code>ON(F)</code> dengan menggabungkan kembali daftar indeks EPI dan baris terpilih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>Sigma m(0,1,2,5,6,7,8,9,10,14)</code> justru tuntas tanpa inti siklis: setelah tiga EPI (<code>P7(6,14)</code>, <code>P1(0,1,8,9)</code>, dan <code>P2(0,2,8,10)</code>) dicoret, tersisa kolom <code>{5,7}</code> yang langsung tertutup oleh <code>P5(5,7)</code> (dominasi baris atas <code>P3(1,5)</code> dan <code>P6(6,7)</code>) sehingga menghasilkan <code>F = BCD' + B'C' + B'D' + A'BD</code>. Sebaliknya, inti siklis murni muncul pada <code>Sigma m(0,2,3,4,5,7)</code> (4 variabel): keenam PI-nya (<code>A'B'D'(0,2)</code>, <code>A'C'D'(0,4)</code>, <code>A'B'C(2,3)</code>, <code>A'CD(3,7)</code>, <code>A'BC'(4,5)</code>, dan <code>A'BD(5,7)</code>) masing-masing menutup tepat 2 kolom sehingga setiap kolom tepat memiliki 2 tanda <code>X</code> tanpa EPI maupun dominasi. Latihan: Tunjukkan dua solusi minimum 3-suku untuk <code>Sigma m(0,2,3,4,5,7)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan menuju Metode Petrick pada Bab 15. Sumber: Roth &amp; Kinney (2014), Unit 6.2 dan 6.3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.D (Reduksi dominasi baris (row dominance)); mengarah ke Bab 15.A (Formulasi fungsi penutup POS dari tabel PI tersisa).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih baris dengan jumlah <code>X</code> terbanyak secara <em>greedy</em> tanpa menyadari bahwa metode <em>greedy</em> tidak selalu menjamin solusi minimum global.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Metode Petrick untuk Penutup Minimum Siklis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan Metode Petrick sebagai algoritma aljabar eksak untuk menemukan SELURUH solusi penutup minimum pada tabel implikant prima siklis tanpa tebak-tebakan.</p>

  <details>
  <summary><h3>A. Formulasi fungsi penutup POS dari tabel PI tersisa</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan seluruh kolom tersisa pada tabel PI menjadi satu persamaan Boolean berbentuk POS <code>P</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan seluruh kolom tersisa pada tabel PI menjadi satu persamaan Boolean berbentuk POS <code>P</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap baris <code>PI_k</code> direpresentasikan oleh variabel Boolean <code>P_k</code> (1 = dipilih, 0 = tidak dipilih). Setiap kolom membentuk satu faktor jumlah berisi semua <code>P_k</code> yang menutupnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>P = Prod_{j in Kolom tersisa} (Sum_{k: X_{k,j}=1} P_k) = 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: beri nama pendek <code>P_1, P_2, ...</code> untuk setiap baris tersisa, lalu tulis satu kurung OR untuk setiap kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kolom <code>m_1</code> ditutup <code>{P_1,P_2}</code>, <code>m_2</code> oleh <code>{P_2,P_3}</code>, dan <code>m_3</code> oleh <code>{P_3,P_1}</code>, maka <code>P = (P_1+P_2)(P_2+P_3)(P_3+P_1)</code>. Latihan: Susun fungsi <code>P</code> untuk cincin 4 kolom <code>{P_1,P_2}, {P_2,P_3}, {P_3,P_4}, {P_4,P_1}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan fungsi penutup <code>P</code>. Sumber: Roth &amp; Kinney (2014), Unit 6.3 Petrick's Method.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.E (Evaluasi kelengkapan penutup dan tabel inti siklis); mengarah ke Bab 15.B (Ekspansi POS ke SOP memakai aturan (X+Y)(X+Z) = X + YZ).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat faktor jumlah berdasarkan baris (PI) alih-alih berdasarkan kolom (minterm yang harus ditutup).</p>
  </details>

  <details>
  <summary><h3>B. Ekspansi POS ke SOP memakai aturan (X+Y)(X+Z) = X + YZ</h3></summary>
  <p><strong>Catatan:</strong> Mengembangkan persamaan POS <code>P</code> menjadi daftar seluruh kombinasi penutup valid dalam bentuk SOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengembangkan persamaan POS <code>P</code> menjadi daftar seluruh kombinasi penutup valid dalam bentuk SOP.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan <code>(X+Y)(X+Z) = X + YZ</code> untuk menghindari ledakan suku kembar dan hapus segera suku supersets memakai absorpsi <code>X + XY = X</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ekspansi cepat: <code>(P_1+P_2)(P_2+P_3) = P_2 + P_1 P_3</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan faktor dua per dua, langsung serap setiap suku yang mengandung suku lebih pendek di hasil sementara, lalu lanjutkan ke faktor berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>P = (P_2 + P_1 P_3)(P_3 + P_1) = P_2 P_3 + P_1 P_2 + P_1 P_3 + P_1 P_3 = P_1 P_2 + P_2 P_3 + P_1 P_3</code>. Latihan: Ekspansikan fungsi cincin 4 kolom dari Subbab A menjadi SOP tersederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan hukum distributif kedua, idempoten, dan absorpsi selama ekspansi. Sumber: Roth &amp; Kinney (2014), Unit 6.3, Example.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.A (Formulasi fungsi penutup POS dari tabel PI tersisa); mengarah ke Bab 15.C (Memilih suku berbiaya minimum (jumlah suku lalu literal)).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perkalian buta semua faktor sekaligus tanpa menyerap suku redundan sehingga jumlah suku membengkak.</p>
  </details>

  <details>
  <summary><h3>C. Memilih suku berbiaya minimum (jumlah suku lalu literal)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi seluruh suku produk pada hasil SOP <code>P</code> untuk menentukan solusi global optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi seluruh suku produk pada hasil SOP <code>P</code> untuk menentukan solusi global optimum.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap suku produk pada <code>P</code> mewakili satu himpunan penutup sah tanpa redundansi; jumlah variabel di suku tersebut adalah jumlah PI tambahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Biaya(T) = (|T|, Sum_{P_k in T} lit(P_k))</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari seluruh suku dengan jumlah faktor <code>|T|</code> terkecil; jika ada lebih dari satu kandidat, hitung jumlah total literal masing-masing dan pilih terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>P = P_1 P_2 + P_2 P_3 + P_1 P_3</code>, bila <code>lit(P_1)=3, lit(P_2)=2, lit(P_3)=3</code>, maka <code>P_1 P_2</code> (5 lit) dan <code>P_2 P_3</code> (5 lit) mengalahkan <code>P_1 P_3</code> (6 lit). Latihan: Bandingkan solusi cincin 4 kolom jika seluruh PI berbobot 3 literal.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria dua tahap: minimalkan jumlah PI, lalu minimalkan total literal. Sumber: Roth &amp; Kinney (2014), Unit 6.3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.B (Ekspansi POS ke SOP memakai aturan (X+Y)(X+Z) = X + YZ); mengarah ke Bab 15.D (Kasus biaya tak seragam dan penggabungan kembali dengan EPI).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti segera setelah menemukan suku pertama yang pendek tanpa memeriksa apakah suku seukuran lainnya memiliki total literal lebih kecil.</p>
  </details>

  <details>
  <summary><h3>D. Kasus biaya tak seragam dan penggabungan kembali dengan EPI</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ekspresi Boolean final yang lengkap dengan menggabungkan EPI dari Tahap 2 bersama himpunan terbaik Metode Petrick.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ekspresi Boolean final yang lengkap dengan menggabungkan EPI dari Tahap 2 bersama himpunan terbaik Metode Petrick.</p>
  <h4>Poin bahasan</h4>
  <p>Jika semua PI yang dipilih Metode Petrick berbobot 4 literal sementara ada solusi dengan 3 PI masing-masing 2 literal (total 6 literal vs 8 literal), catat prioritas optimasi soal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F_min = (Sum EPI) + (Sum PI_{Petrick})</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kembali ekspresi gabungan terhadap seluruh minterm <code>ON(F)</code> awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika EPI adalah <code>{A'B'C'}</code> dan Petrick memilih <code>{P_1, P_2} = {CD, B'D}</code>, maka <code>F_min = A'B'C' + CD + B'D</code>. Latihan: Gabungkan hasil Subbab C jika EPI adalah <code>{ACD'}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perangkaian solusi akhir dan verifikasi tidak ada duplikasi suku. Sumber: Roth &amp; Kinney (2014), Unit 6.3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.C (Memilih suku berbiaya minimum (jumlah suku lalu literal)); mengarah ke Bab 15.E (Strategi cabang-dan-batas (branching) sebagai alternatif praktis).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan kembali himpunan EPI dari Tahap 2 pada jawaban akhir sehingga banyak minterm tidak tertutup.</p>
  </details>

  <details>
  <summary><h3>E. Strategi cabang-dan-batas (branching) sebagai alternatif praktis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan heuristik pemilihan cabang (<em>branching</em>) pada satu kolom ber-X minimum ketika tabel inti siklis terlalu besar untuk ekspansi Petrick manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan heuristik pemilihan cabang (<em>branching</em>) pada satu kolom ber-X minimum ketika tabel inti siklis terlalu besar untuk ekspansi Petrick manual.</p>
  <h4>Poin bahasan</h4>
  <p>Pilih satu kolom dengan sedikit tanda <code>X</code> (misal 2 baris <code>P_a, P_b</code>); coba dua cabang: (1) paksa <code>P_a</code> masuk solusi, (2) paksa <code>P_b</code> masuk solusi, lalu bandingkan biaya total terbaiknya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Opt(T) = min(Biaya(P_a) + Opt(T | P_a=1), Biaya(P_b) + Opt(T | P_b=1))</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode cabang bila fungsi <code>P</code> memiliki lebih dari 6 faktor sehingga ekspansi manual menjadi rawan kesalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cincin 6 kolom, memilih <code>P_1</code> langsung mengurangi tabel menjadi rantai lurus yang mudah diselesaikan lewat EPI berantai. Latihan: Selesaikan cincin 4 kolom menggunakan percabangan pada kolom pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar ringkas algoritma <em>branch-and-bound</em> sebagai pendamping Metode Petrick. Sumber: Roth &amp; Kinney (2014), Unit 6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.D (Kasus biaya tak seragam dan penggabungan kembali dengan EPI); mengarah ke Bab 16.A (Motivasi berbagi suku produk (shared terms) antar-keluaran).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengevaluasi satu cabang saja tanpa membandingkan cabang alternatifnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Minimisasi Fungsi Multi-Keluaran dan Evaluasi Biaya Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa meminimisasi beberapa fungsi keluaran secara terpisah belum tentu menghasilkan rangkaian paling hemat; berbagi suku produk antar-keluaran secara sistematis memangkas jumlah gerbang level-1.</p>

  <details>
  <summary><h3>A. Motivasi berbagi suku produk (shared terms) antar-keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan biaya ketika dua atau lebih fungsi keluaran <code>F_1, F_2, ...</code> berbagi variabel masukan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan biaya ketika dua atau lebih fungsi keluaran <code>F_1, F_2, ...</code> berbagi variabel masukan yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah gerbang AND cukup dibangun satu kali untuk menyuplai beberapa gerbang OR keluaran sekaligus bila suku produknya identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total sistem: <code>T_unik = |Union_i Suku(F_i)|</code> (hanya suku unik yang dihitung sebagai gerbang AND).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan <code>T_unik</code> hasil optimasi bersama dengan <code>Sum T_i</code> hasil optimasi terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>F_1 = A'BC + ABC'</code> dan <code>F_2 = A'BC + A'B'C</code> berbagi suku <code>A'BC</code> sehingga hanya butuh 3 gerbang AND (bukan 4). Latihan: Hitung penghematan gerbang bila 3 fungsi sama-sama mengandung <code>AC'D</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sistem dua-level multi-keluaran; detail struktur larik PLA berada di Buku 32. Sumber: Roth &amp; Kinney (2014), Unit 7 / Multi-Output Minimization; Mano &amp; Ciletti (2018), Bab 7.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.E (Strategi cabang-dan-batas (branching) sebagai alternatif praktis); mengarah ke Bab 16.B (Metode K-map multi-keluaran melalui irisan F_1 * F_2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan tiap fungsi sendiri-sendiri lalu gagal menyadari adanya suku bersama yang bisa memangkas gerbang.</p>
  </details>

  <details>
  <summary><h3>B. Metode K-map multi-keluaran melalui irisan F_1 * F_2</h3></summary>
  <p><strong>Catatan:</strong> Menemukan suku bersama optimal antara dua fungsi <code>F_1</code> dan <code>F_2</code> dengan menggambar peta irisan <code>F_1 * F_2</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan suku bersama optimal antara dua fungsi <code>F_1</code> dan <code>F_2</code> dengan menggambar peta irisan <code>F_1 * F_2</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Suku produk yang dapat dipakai bersama harus seluruh selnya bernilai <code>1</code> (atau <code>X</code>) pada peta irisan <code>F_1 * F_2</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>ON(F_1 * F_2) = ON(F_1) intersect ON(F_2)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat K-map <code>F_1</code>, <code>F_2</code>, dan <code>F_1*F_2</code>; (2) lingkari suku bersama terbesar di peta irisan terlebih dulu; (3) tutup sisa sel <code>1</code> di peta masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F_1 = Sigma m(0,1,3,5)</code> dan <code>F_2 = Sigma m(1,3,6,7)</code>, peta irisan <code>F_1*F_2 = {1,3} = A'C</code>. Suku <code>A'C</code> dipakai bersama oleh <code>F_1 = A'C + A'B' + B'C</code> (atau <code>A'B' + B'C</code> lebih hemat; evaluasi tetap harus dilakukan!). Latihan: Gambar peta irisan untuk <code>F_1 = Sigma m(2,3,6,7)</code> dan <code>F_2 = Sigma m(3,7,11,15)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode grafis praktis untuk 2 hingga 3 keluaran pada <code>n &lt;= 4</code>. Sumber: Roth &amp; Kinney (2014), Unit 7.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.A (Motivasi berbagi suku produk (shared terms) antar-keluaran); mengarah ke Bab 16.C (Perluasan Quine-McCluskey dengan tag keluaran (output tags)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sebuah suku bersama selalu wajib dipilih meskipun menambah jumlah gerbang secara keseluruhan.</p>
  </details>

  <details>
  <summary><h3>C. Perluasan Quine-McCluskey dengan tag keluaran (output tags)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana metode Q-M dimodifikasi dengan menempelkan label fungsi keluaran pada setiap minterm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana metode Q-M dimodifikasi dengan menempelkan label fungsi keluaran pada setiap minterm.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap minterm diberi bit-tag <code>(t_1 t_2 ... t_m)</code>; dua suku dapat digabung hanya jika irisan tag keluarannya tidak kosong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Tag(A gabung B) = Tag(A) bitwise-AND Tag(B) != 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda centang pada suku induk hanya jika seluruh bit-tag induknya sudah ikut masuk ke hasil gabungan (tidak ada keluaran yang kehilangan cakupan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>m_1</code> pada <code>(F_1, F_2)</code> bertag <code>11</code>; <code>m_5</code> hanya pada <code>F_1</code> bertag <code>10</code>; gabungannya <code>0-01</code> bertag <code>10</code> sehingga <code>m_1 (11)</code> belum dicentang untuk <code>F_2</code>. Latihan: Tentukan tag gabungan dari <code>m_2 (101)</code> dan <code>m_6 (111)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar algoritmik multi-keluaran; skala kecil untuk contoh terhitung. Sumber: Roth &amp; Kinney (2014), Unit 6 dan 7.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.B (Metode K-map multi-keluaran melalui irisan F_1 * F_2); mengarah ke Bab 16.D (Penggunaan selektif polaritas keluaran (TRUE vs COMPLEMENT)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencentang induk secara penuh padahal bit-tag gabungan kehilangan satu atau lebih keluaran yang sebelumnya aktif.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan selektif polaritas keluaran (TRUE vs COMPLEMENT)</h3></summary>
  <p><strong>Catatan:</strong> Memilih apakah tiap fungsi keluaran sebaiknya dibangun dalam bentuk SOP (<code>F</code>) atau komplemennya (<code>F'</code> diikuti inverter) demi memperbesar berbagi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih apakah tiap fungsi keluaran sebaiknya dibangun dalam bentuk SOP (<code>F</code>) atau komplemennya (<code>F'</code> diikuti inverter) demi memperbesar berbagi suku.</p>
  <h4>Poin bahasan</h4>
  <p>Kadang <code>F_2'</code> berbagi lebih banyak suku dengan <code>F_1</code> daripada <code>F_2</code> sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan biaya <code>{F_1, F_2}</code> vs <code>{F_1, F_2'}</code> plus 1 inverter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji polaritas komplemen terutama bila <code>|ON(F_i)|</code> jauh lebih besar dari <code>|OFF(F_i)|</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>F_1 = AB + CD</code> dan <code>F_2 = (AB + CD)'</code>, membangun <code>F_2</code> sebagai komplemen <code>F_1</code> hanya memerlukan 1 inverter dibanding 4 gerbang terpisah. Latihan: Evaluasi polaritas <code>F_1 = A + B</code> dan <code>F_2 = A'B'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi konseptual polaritas keluaran yang banyak dipakai pada implementasi logika terprogram. Sumber: Mano &amp; Ciletti (2018), Bab 7.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.C (Perluasan Quine-McCluskey dengan tag keluaran (output tags)); mengarah ke Bab 16.E (Menghitung biaya total rangkaian dua-level multi-keluaran).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kemungkinan keluaran kedua merupakan komplemen langsung atau sebagian dari keluaran pertama.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung biaya total rangkaian dua-level multi-keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel audit biaya sistem yang menghitung jumlah gerbang level-1 unik, gerbang level-2, total masukan gerbang, dan jumlah literal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel audit biaya sistem yang menghitung jumlah gerbang level-1 unik, gerbang level-2, total masukan gerbang, dan jumlah literal.</p>
  <h4>Poin bahasan</h4>
  <p>Gerbang level-1 dihitung sekali per suku unik; gerbang level-2 dihitung satu per fungsi keluaran yang memuat minimal 2 suku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Total_Gate = T_unik + |{i : |Suku(F_i)| &gt;= 2}|</code>; <code>Total_In = Sum_{p in U} lit(p) + Sum_i |Suku(F_i)|</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar suku unik terlebih dulu, tandai keluaran mana saja yang memakainya, lalu jumlahkan gerbang dan masukannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem 2 keluaran dengan 3 suku unik (masing-masing 2 literal) dan masing-masing keluaran memakai 2 suku membutuhkan <code>3 + 2 = 5</code> gerbang dan <code>(2+2+2) + (2+2) = 10</code> masukan. Latihan: Hitung biaya total untuk <code>F_1 = AB + BC</code>, <code>F_2 = BC + AC</code>, dan <code>F_3 = AB + AC</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar perbandingan objektif sebelum implementasi fisik. Sumber: Roth &amp; Kinney (2014), Unit 7.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.D (Penggunaan selektif polaritas keluaran (TRUE vs COMPLEMENT)); mengarah ke Bab 17.A (Studi Kasus 1: Segmen a dan b pada dekoder BCD ke 7-segmen (SN74LS47)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang masukan gerbang AND dari suku bersama untuk setiap keluaran yang menggunakannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Terhitung End-to-End</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh metode buku (tabel kebenaran, canonical SOP/POS, K-map dengan don't care, dan Quine-McCluskey) pada lima studi kasus nyata yang terhitung penuh dari spesifikasi hingga verifikasi.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Segmen a dan b pada dekoder BCD ke 7-segmen (SN74LS47)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan SOP minimum untuk keluaran segmen <code>a</code> dan <code>b</code> dari kode BCD 4-bit lengkap dengan 6 kondisi <em>don't care</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan SOP minimum untuk keluaran segmen <code>a</code> dan <code>b</code> dari kode BCD 4-bit lengkap dengan 6 kondisi <em>don't care</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Digit 0..9 menentukan <code>ON</code>; kode 10..15 adalah <code>d(10,11,12,13,14,15)</code>. Untuk segmen <code>a</code>: aktif pada <code>0,2,3,5,6,7,8,9</code>. Untuk segmen <code>b</code>: aktif pada <code>0,1,2,3,4,7,8,9</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>a = Sigma m(0,2,3,5,6,7,8,9) + d(10..15)</code>; <code>b = Sigma m(0,1,2,3,4,7,8,9) + d(10..15)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan K-map 4 variabel <code>(W,X,Y,Z)</code> dengan <code>W</code> MSB untuk memaksimalkan kelompok 8-sel dan 4-sel memakai <code>d(10..15)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil segmen <code>a</code>: <code>{8,9,10..15}=W</code>, <code>{2,3,6,7,10,11,14,15}=Y</code>, <code>{5,7,13,15}=XZ</code>, <code>{0,2,8,10}=X'Z'</code> =&gt; <code>a = W + Y + XZ + X'Z'</code>. Hasil segmen <code>b</code>: <code>{0..3,8..11}=X'</code>, <code>{0,4,8,12}=Y'Z'</code>, <code>{3,7,11,15}=YZ</code> =&gt; <code>b = X' + Y'Z' + YZ</code>. Latihan: Turunkan persamaan minimum untuk segmen <code>c</code> (mati hanya pada digit 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengambil konteks fungsional aktif-tinggi segmen <code>a</code> dan <code>b</code> (catatan: IC SN74LS47 asli berjenis aktif-rendah / <em>common anode</em>); tidak membahas arus LED. Sumber: Texas Instruments <em>SN74LS47</em> Datasheet; Floyd (2015), Bab 4.10.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.E (Menghitung biaya total rangkaian dua-level multi-keluaran); mengarah ke Bab 17.B (Studi Kasus 2: Detektor bilangan prima 4-bit (0..15)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin fungsi segmen <code>a</code> aktif-tinggi langsung ke LED <em>common anode</em> SN74LS47 tanpa membalik polaritasnya.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Detektor bilangan prima 4-bit (0..15)</h3></summary>
  <p><strong>Catatan:</strong> Merancang fungsi SOP dan POS minimum untuk mendeteksi bilangan prima dalam rentang <code>0..15</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang fungsi SOP dan POS minimum untuk mendeteksi bilangan prima dalam rentang <code>0..15</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan prima 0..15 adalah <code>{2,3,5,7,11,13}</code> (perhatikan: 0 dan 1 bukan bilangan prima).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>P(A,B,C,D) = Sigma m(2,3,5,7,11,13) = Pi M(0,1,4,6,8,9,10,12,14,15)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan K-map SOP (6 sel 1) dan POS (10 sel 0) untuk menemukan implementasi termurah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh SOP minimum: <code>{2,3}=A'B'C</code> (EPI), <code>{5,7}=A'BD</code>, <code>{3,7}=A'CD</code>, <code>{3,11}=B'CD</code>, <code>{5,13}=BC'D</code> =&gt; <code>P = A'B'C + A'BD + B'CD + BC'D</code> (4 suku, 12 literal; cek <code>m_2:1, m_3:1, m_5:1, m_7:1, m_{11}:1, m_{13}:1</code>). Latihan: Verifikasi apakah <code>A'CD</code> dibutuhkan atau sudah tertutup oleh ketiga suku lainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi 4 variabel sepenuhnya terdefinisi tanpa <em>don't care</em>. Sumber: Mano &amp; Ciletti (2018), Bab 3.3; Roth &amp; Kinney (2014), Unit 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.A (Studi Kasus 1: Segmen a dan b pada dekoder BCD ke 7-segmen (SN74LS47)); mengarah ke Bab 17.C (Studi Kasus 3: Komparator magnitudo 2-bit (A &amp;gt; B dan A = B)).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka <code>1</code> sebagai bilangan prima sehingga menghasilkan <code>m_1</code> yang salah di dalam desain.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Komparator magnitudo 2-bit (A &amp;gt; B dan A = B)</h3></summary>
  <p><strong>Catatan:</strong> Merancang persamaan SOP minimum untuk dua keluaran komparator 2-bit: <code>G (A &gt; B)</code> dan <code>E (A = B)</code> dari masukan <code>(A_1, A_0, B_1, B_0)</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang persamaan SOP minimum untuk dua keluaran komparator 2-bit: <code>G (A &gt; B)</code> dan <code>E (A = B)</code> dari masukan <code>(A_1, A_0, B_1, B_0)</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Ada 4 kasus <code>E=1</code> (<code>0000,0101,1010,1111</code>) dan 6 kasus <code>G=1</code> (<code>0100,1000,1001,1100,1101,1110</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>G = Sigma m(4,8,9,12,13,14)</code>; <code>E = Sigma m(0,5,10,15)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi K-map 4 variabel <code>(A_1 A_0 \ B_1 B_0)</code>; perhatikan tidak ada dua minterm <code>E</code> yang bertetangga sehingga <code>E</code> tetap 4 suku 4-literal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil <code>G</code>: <code>{8,9,12,13}=A_1 B_1'</code>, <code>{12,14}=A_1 A_0 B_0'</code>, <code>{4,12}=A_0 B_1' B_0'</code> =&gt; <code>G = A_1 B_1' + A_0 B_1' B_0' + A_1 A_0 B_0'</code> (3 suku, 8 literal). Latihan: Turunkan persamaan <code>L (A &lt; B)</code> dengan menukar posisi <code>A</code> dan <code>B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi SOP dua-level langsung dari tabel kebenaran 16 baris. Sumber: Mano &amp; Ciletti (2018), Bab 4.8 Magnitude Comparator.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.B (Studi Kasus 2: Detektor bilangan prima 4-bit (0..15)); mengarah ke Bab 17.D (Studi Kasus 4: Minimisasi 5-variabel dengan Quine-McCluskey penuh).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keempat diagonal <code>E = Sigma m(0,5,10,15)</code> dapat dikelompokkan dalam K-map padahal saling berjarak Hamming 2.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Minimisasi 5-variabel dengan Quine-McCluskey penuh</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan fungsi 5 variabel memakai Tahap 1 dan Tahap 2 Quine-McCluskey secara runtut dan bebas galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan fungsi 5 variabel memakai Tahap 1 dan Tahap 2 Quine-McCluskey secara runtut dan bebas galat.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kasus: <code>F(A,B,C,D,E) = Sigma m(0,1,2,8,9,15,17,21,24,25,27,31)</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok bobot 0: <code>{0}</code>; 1: <code>{1,2,8}</code>; 2: <code>{9,17,24}</code>; 3: <code>{21,25}</code>; 4: <code>{15,27}</code>; 5: <code>{31}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan antar-kelompok dengan lebar 5-bit hingga membentuk kuad <code>(0,1,8,9) = 0-00- = A'C'D'</code>; serta <code>(8,9,24,25)=-100- = BC'D'</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi EPI: <code>m_2</code> hanya dicakup <code>(0,2)=A'B'C'E'</code>; <code>m_{15}</code> hanya dicakup <code>(15,31)=-1111 = BCDE</code>; <code>m_{21}</code> hanya dicakup <code>(17,21) = 10-01 = AB'D'E</code> (<code>17=10001, 21=10101</code>). Latihan: Lengkapi tabel PI untuk seluruh 12 minterm dan periksa apakah tersisa kolom tak tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Demonstrasi end-to-end tabel bobot Hamming hingga tabel PI. Sumber: Roth &amp; Kinney (2014), Unit 6.1–6.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.C (Studi Kasus 3: Komparator magnitudo 2-bit (A &amp;gt; B dan A = B)); mengarah ke Bab 17.E (Studi Kasus 5: Konverter kode BCD ke Excess-3 (multi-keluaran)).</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong bit ke-5 (MSB) saat menulis pola biner sehingga <code>m_{17}</code> tercampur dengan <code>m_1</code>.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus 5: Konverter kode BCD ke Excess-3 (multi-keluaran)</h3></summary>
  <p><strong>Catatan:</strong> Merancang fungsi keluaran bit terendah <code>E_0</code> dan <code>E_1</code> dari konverter BCD ke Excess-3 menggunakan <em>don't care</em> <code>10..15</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang fungsi keluaran bit terendah <code>E_0</code> dan <code>E_1</code> dari konverter BCD ke Excess-3 menggunakan <em>don't care</em> <code>10..15</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Excess-3 = BCD + 3. Sehingga <code>E_0 = Z'</code> (selalu kebalikan LSB) dan berdasarkan <code>0+3=3(0011), 1+3=4(0100), 2+3=5(0101), 3+3=6(0110), 4+3=7(0111), 5+3=8(1000), 6+3=9(1001), 7+3=10(1010), 8+3=11(1011), 9+3=12(1100)</code> diperoleh <code>E_1 = 1</code> pada <code>{0,3,4,7,8}</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>E_0 = Sigma m(0,2,4,6,8) + d(10..15)</code>; <code>E_1 = Sigma m(0,3,4,7,8) + d(10..15)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimisasi dengan K-map 4 variabel memakai <code>d(10..15)</code> untuk melihat langsung sifat XNOR/XOR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil: <code>E_0 = Z'</code> (0 gerbang AND, 1 inverter) dan <code>E_1 = YZ + Y'Z' = (Y xnor Z)</code> (2 suku produk 2-literal). Latihan: Turunkan persamaan SOP minimum untuk <code>E_2</code> (aktif pada <code>{1,2,3,4,9}</code>) dan <code>E_3</code> (aktif pada <code>{5,6,7,8,9}</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Dua bit terendah sebagai ilustrasi praktis konversi kode dengan berbagi literal. Sumber: Mano &amp; Ciletti (2018), Bab 4.4, Code Conversion Example.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.D (Studi Kasus 4: Minimisasi 5-variabel dengan Quine-McCluskey penuh); mengarah ke Bab 18.A (Matriks pemilihan metode: Aljabar vs K-map vs Quine-McCluskey).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>E_0</code> dan <code>E_1</code> membutuhkan 4 literal penuh karena lupa mengecek baris <code>10..15</code> sebagai <em>don't care</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Batas Transisi ke Implementasi Gerbang dan Perangkat Logika, serta Daftar Pustaka Terverifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka kerja pemilihan metode minimisasi, memetakan serah terima resmi ke buku-buku lanjutan di Elektronika Digital, memuat daftar periksa kualitas produksi naskah, serta menyajikan bibliografi primer lengkap.</p>

  <details>
  <summary><h3>A. Matriks pemilihan metode: Aljabar vs K-map vs Quine-McCluskey</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat memilih metode minimisasi yang paling tepat sesuai jumlah variabel dan kebutuhan solusi eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan panduan cepat memilih metode minimisasi yang paling tepat sesuai jumlah variabel dan kebutuhan solusi eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi berdasarkan <code>n</code>, keberadaan <em>don't care</em>, jumlah keluaran, dan kebutuhan eksekusi manual vs otomatis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>n &lt;= 3</code>: aljabar/K-map; <code>n = 4</code>: K-map; <code>n = 5</code>: K-map 2-lapis atau Q-M; <code>n &gt;= 6</code>: Q-M / skrip otomasi; siklis: Petrick.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi hasil akhir terhadap tabel kebenaran awal <code>ON</code> dan <code>OFF</code> apa pun metode yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi 4 variabel dengan 2 <em>don't care</em>, K-map memakan waktu 2 menit dibanding tabel Q-M 10 menit. Latihan: Tentukan metode utama dan metode verifikasi untuk sistem 6-variabel 2-keluaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan keputusan tingkat perancang untuk seluruh metode yang dibahas di Buku 27. Sumber: Mano &amp; Ciletti (2018), Bab 3; Roth &amp; Kinney (2014), Unit 5–6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.E (Studi Kasus 5: Konverter kode BCD ke Excess-3 (multi-keluaran)); mengarah ke Bab 18.B (Batas transisi ke Buku 26, 28, 30, 31, dan 32).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan aljabar ad-hoc pada fungsi 5 variabel sehingga tidak yakin apakah hasil yang didapat benar-benar minimum.</p>
  </details>

  <details>
  <summary><h3>B. Batas transisi ke Buku 26, 28, 30, 31, dan 32</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan cara keluaran SOP/POS minimum buku ini dikonsumsi oleh modul lain pada seri Elektronika Digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan cara keluaran SOP/POS minimum buku ini dikonsumsi oleh modul lain pada seri Elektronika Digital.</p>
  <h4>Poin bahasan</h4>
  <p>Implementasi NAND-NAND / NOR-NOR (Buku 26); logika generasi next-state flip-flop (Buku 28); pemilihan data MUX (Buku 30); ROM lookup minterm (Buku 31); pemetaan langsung SOP ke matriks AND-OR terprogram PLA/PAL/CPLD (Buku 32).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dualitas implementasi: SOP minimum -&gt; <code>NAND-NAND</code> atau <code>PLA</code>; POS minimum -&gt; <code>NOR-NOR</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menyerahkan persamaan ke tahap implementasi, lampirkan daftar variabel (MSB ke LSB), status polaritas keluaran, dan tabel kebenaran acuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Persamaan <code>F = AB + A'C</code> dari buku ini menjadi input langsung untuk menggambar 3 gerbang NAND 2-masukan di Buku 26 atau menyalakan 2 <em>product line</em> di PLA Buku 32. Latihan: Jelaskan mengapa fungsi tanpa minimisasi boros <em>product line</em> pada PLA.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan arsitektur kurikulum tanpa mengulang isi buku tujuan. Sumber: Dokumen kurikulum bidang 04. KELISTRIKAN (2026); Mano &amp; Ciletti (2018), Bab 3.7 dan 7.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.A (Matriks pemilihan metode: Aljabar vs K-map vs Quine-McCluskey); mengarah ke Bab 18.C (Catatan batas tegas untuk topik hazard/glitch (kandidat buku baru)).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan materi karakteristik waktu flip-flop atau konfigurasi fusi CPLD ke dalam bab akhir Buku 27.</p>
  </details>

  <details>
  <summary><h3>C. Catatan batas tegas untuk topik hazard/glitch (kandidat buku baru)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan kembali secara formal mengapa pencegahan <em>hazard/glitch</em> tidak menjadi bagian dari kriteria minimisasi buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan kembali secara formal mengapa pencegahan <em>hazard/glitch</em> tidak menjadi bagian dari kriteria minimisasi buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Optimasi di Buku 27 murni menyasar kebenaran keadaan tunak (<em>steady-state</em>) dan minimisasi biaya suku/literal; analisis tunda propagasi <code>t_pd</code> dan penambahan suku konsensus anti-hazard dialokasikan terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model ideal Buku 27: <code>t_pd = 0</code> untuk seluruh gerbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pembaca menemui kebutuhan desain bebas transien pada sistem asinkron nyata, rujuk literatur analisis pewaktuan di luar buku ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua suku <code>AB + A'C</code> tetap dianggap optimal pada Buku 27 meskipun secara fisik dapat memunculkan transien sesaat ketika <code>A</code> berubah saat <code>B=C=1</code>. Latihan: Identifikasi 1 kalimat peringatan yang tepat untuk ditaruh pada pengantar bab proyek.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencegahan kebocoran cakupan sesuai Batas Cakupan Buku 27. Sumber: Dokumen Batas Cakupan Buku 27; Roth &amp; Kinney (2014), Unit 8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.B (Batas transisi ke Buku 26, 28, 30, 31, dan 32); mengarah ke Bab 18.D (Daftar periksa penjaminan mutu naskah (QA Blueprint Buku 27)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim bahwa ekspresi minimum K-map otomatis bebas dari gangguan transien pada rangkaian fisik nyata.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa penjaminan mutu naskah (QA Blueprint Buku 27)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar verifikasi akhir bagi penulis sebelum memproduksi naskah lengkap dari blueprint ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan daftar verifikasi akhir bagi penulis sebelum memproduksi naskah lengkap dari blueprint ini.</p>
  <h4>Poin bahasan</h4>
  <p>Keakuratan indeks MSB-LSB; konsistensi notasi <code>Sigma m</code> dan <code>Pi M</code>; ketepatan seluruh contoh K-map dan Q-M; kelengkapan <em>don't care</em>; tidak adanya kebocoran ke hazard/glitch; dan sitasi sumber primer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target ambang produksi: <code>0</code> kesalahan numerik pada contoh terhitung, <code>0</code> duplikasi contoh, dan <code>100%</code> kepatuhan batas cakupan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit hitung ulang independen (misal lewat skrip Python kecil) untuk setiap contoh K-map dan Quine-McCluskey saat menulis naskah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi otomatis <code>Sigma m(2,3,5,7,11,13) == A'B'C + A'BD + B'CD + BC'D</code> pada seluruh 16 kombinasi bit <code>(0..15)</code>. Latihan: Tulis langkah pengujian manual 4 titik untuk memeriksa konversi SOP ke POS.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar cek kualitas internal untuk produksi ebook. Sumber: Mano &amp; Ciletti (2018); Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.C (Catatan batas tegas untuk topik hazard/glitch (kandidat buku baru)); mengarah ke Bab 18.E (Daftar pustaka primer terverifikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tabel kebenaran atau K-map tanpa mengecek ulang baris indeks <code>11</code> dan <code>10</code> yang tertukar.</p>
  </details>

  <details>
  <summary><h3>E. Daftar pustaka primer terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh sumber teks baku dan lembar data pabrikan yang dirujuk oleh seluruh 18 bab Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh sumber teks baku dan lembar data pabrikan yang dirujuk oleh seluruh 18 bab Buku 27.</p>
  <h4>Poin bahasan</h4>
  <p>Empat buku teks standar desain logika digital internasional dan tiga lembar data resmi Texas Instruments seri SN74LS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format bibliografi baku: Penulis (Tahun). <em>Judul</em> (Edisi, ISBN). Penerbit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan nomor edisi dan ISBN pada halaman daftar pustaka naskah akhir konsisten dengan sitasi dalam teks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sitasi: Mano, M. M., &amp; Ciletti, M. D. (2018). <em>Digital Design</em> (6th ed., ISBN 978-0-13-454989-7). Pearson. Roth, C. H., Jr., &amp; Kinney, L. L. (2014). <em>Fundamentals of Logic Design</em> (7th ed., ISBN 978-1-133-62847-7). Cengage Learning. Floyd, T. L. (2015). <em>Digital Fundamentals</em> (11th ed., ISBN 978-0-13-273796-8). Pearson. Harris, S., &amp; Harris, D. (2021). <em>Digital Design and Computer Architecture, RISC-V Edition</em> (ISBN 978-0-12-820064-3). Morgan Kaufmann. Texas Instruments: <em>SN74LS138</em>, <em>SN74LS00</em>, <em>SN74LS32</em>, dan <em>SN74LS47</em> (Datasheets). Latihan: Verifikasi ISBN dan edisi setiap rujukan sebelum rilis naskah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pustaka terverifikasi yang dipakai langsung di dalam bab. Sumber: Mano &amp; Ciletti (2018); Roth &amp; Kinney (2014); Floyd (2015); Harris &amp; Harris (2021); Texas Instruments Datasheets.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.D (Daftar periksa penjaminan mutu naskah (QA Blueprint Buku 27)); mengarah ke Bab 18.F (Glosarium istilah inti kanonik SOP dan POS).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan sumber yang tidak pernah dikutip di dalam isi bab atau menggunakan nomor edisi/ISBN yang tidak terverifikasi.</p>
  </details>

  <details>
  <summary><h3>F. Glosarium istilah inti kanonik SOP dan POS</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan definisi ringkas yang seragam untuk istilah teknis utama di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan acuan definisi ringkas yang seragam untuk istilah teknis utama di seluruh buku.</p>
  <h4>Poin bahasan</h4>
  <p>Minterm, maxterm, canonical SOP, canonical POS, literal, jarak Hamming, kode Gray, kofaktor Shannon, implikant prima (PI), implikant prima esensial (EPI), kondisi don't care, dan inti siklis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Padanan baku: <em>minterm</em> (suku produk kanonik), <em>maxterm</em> (suku jumlah kanonik), <em>prime implicant</em> (implikant prima), <em>cyclic core</em> (inti siklis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan istilah Inggris miring hanya pada kemunculan pertama atau saat memperjelas notasi internasional, lalu gunakan istilah baku Indonesia secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Essential Prime Implicant</em> (EPI) adalah implikant prima yang mencakup sekurang-kurangnya satu minterm wajib yang tidak dicakup oleh implikant prima lain. Latihan: Bedakan definisi <em>implikant</em> dan <em>implikant prima</em> dalam satu kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya istilah dalam cakupan kanonik SOP/POS dan minimisasi dua-level. Sumber: Mano &amp; Ciletti (2018), Glosarium &amp; Bab 2–3; Roth &amp; Kinney (2014), Unit 4–6.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 27: Kanonik SOP dan POS: Sum of Products; menjadi acuan serah terima menuju Buku 26, 28, 30, 31, dan 32.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar penggunaan istilah minterm dan suku produk biasa pada soal latihan maupun pembahasan.</p>
  </details>

</details>
