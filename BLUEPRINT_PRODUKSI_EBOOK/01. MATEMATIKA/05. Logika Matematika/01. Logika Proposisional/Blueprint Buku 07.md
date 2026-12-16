<h1>Bentuk Normal dan Fungsi Boolean</h1>

<h2>Daftar Bab Buku 07</h2>

<p><strong>Batas Cakupan:</strong> Buku <em>Bentuk Normal dan Fungsi Boolean</em> membahas representasi baku rumus proposisional dan fungsi Boolean pada rumpun <em>01. Logika Proposisional</em>, meliputi literal dan klausa, Bentuk Normal Negasi (NNF), DNF, CNF, konversi aljabar, minterm dan PDNF, maxterm dan PCNF, fungsi Boolean dua nilai, notasi indeks $\Sigma m$ dan $\Pi M$, kelengkapan fungsional (NAND/NOR), penyederhanaan ekspresi Boolean, peta Karnaugh dua dan tiga variabel, kondisi <em>don't-care</em> serta pengantar metode Quine-McCluskey, gerbang logika dasar, realisasi rangkaian dari bentuk normal, penerapan pada masalah SAT dan klausa Horn, serta kajian kasus lampu otomatis dan kunci kombinasi. Buku tetangga — yaitu <strong>Buku 05</strong> (<em>Tabel Kebenaran dan Keterpenuhan</em>, yang membahas konstruksi tabel kebenaran umum, tautologi, dan kontradiksi) dan <strong>Buku 06</strong> (<em>Ekuivalensi Logis dan Hukum De Morgan</em>, yang membuktikan hukum-hukum aljabar logika) — menjadi prasyarat dan tidak diulang pembuktian dasarnya di sini.</p>

<details>
<summary><h2>Bab 1: Literal, Klausa, dan Suku Konjungtif</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini meletakkan kosakata sintaktis yang menjadi fondasi seluruh bentuk normal: literal positif dan negatif, literal komplementer, suku konjungtif (<em>elementary product</em>), dan klausa disjungtif (<em>elementary sum</em>). Pembahasan merujuk pada kerangka sintaksis proposisional Huth &amp; Ryan (2004) dan Magnus dkk. (2023).</p>
  <details>
  <summary><h3>A. Pengertian literal positif dan literal negatif</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan unit terkecil pada bentuk normal yaitu variabel atomik dan negasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan literal positif, literal negatif, dan rumus majemuk yang bukan literal.</p>
  <h4>Poin bahasan</h4><p>Pengertian atom proposisional $p, q, r$; literal positif ($p$); literal negatif ($\neg p$); alasan mengapa $\neg\neg p$ dan $\neg(p \land q)$ tidak termasuk literal.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan literal $\mathcal{L} = \{p, \neg p \mid p \in \mathcal{P}\}$; notasi alternatif Boolean $x$ dan $\bar{x}$ atau $x'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah suatu ekspresi merupakan tepat satu atom atau tepat satu tanda negasi yang langsung menempel pada satu atom. Selain itu, ekspresi tersebut bukan literal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $\{p, \neg q, \neg\neg r, p \land q, \neg(p \lor q)\}$, hanya $p$ (literal positif) dan $\neg q$ (literal negatif) yang merupakan literal; $\neg\neg r$ harus disederhanakan dulu menjadi $r$. Latihan: Tentukan mana saja yang merupakan literal dari $\{\neg a, b, a \lor b, \neg\neg b, \neg c\}$. Kunci: Literal adalah $\neg a, b, \neg c$ (tiga item); $a \lor b$ dan $\neg\neg b$ bukan literal.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sintaksis literal proposisional; literal predikat berkuantor berada pada cabang 02. Logika Predikat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep atom proposisional dari Buku 02 dan negasi dari Buku 03. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ekspresi bernegasi di luar tanda kurung seperti $\neg(p \land q)$ sebagai literal negatif.</p>
  </details>

  <details>
  <summary><h3>B. Pasangan literal komplementer dan sifat nilainya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara suatu literal $\ell$ dan komplemennya $\bar{\ell}$ beserta dampaknya terhadap konjungsi dan disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan literal komplementer dan mengevaluasi konjungsi maupun disjungsinya tanpa membuat tabel kebenaran penuh.</p>
  <h4>Poin bahasan</h4><p>Definisi komplemen literal ($\bar{p} = \neg p$ dan $\overline{\neg p} = p$); sifat $p \land \neg p \equiv \bot$ (selalu salah) dan $p \lor \neg p \equiv \top$ (selalu benar).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan komplementer $\{\ell, \bar{\ell}\}$; konstanta kebenaran $\top$ (1) dan $\bot$ (0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali menemukan $\ell$ dan $\bar{\ell}$ dalam satu suku konjungtif, ganti seluruh suku dengan $\bot$. Jika keduanya berada dalam satu klausa disjungtif, ganti seluruh klausa dengan $\top$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suku $(p \land q \land \neg p)$ memuat pasangan $\{p, \neg p\}$, sehingga ekuivalen dengan $\bot$; klausa $(\neg q \lor r \lor q)$ memuat $\{q, \neg q\}$, sehingga ekuivalen dengan $\top$. Latihan: Tentukan nilai tetap dari (a) $a \land b \land \neg b \land c$ dan (b) $\neg a \lor c \lor a$. Kunci: (a) $\bot$ (salah mutlak); (b) $\top$ (benar mutlak).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian tabel hukum komplemen yang telah dituntaskan di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat penyaring tautologi dan kontradiksi langsung pada Bab 3 dan Bab 4. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara efek pasangan komplementer pada konjungsi ($\bot$) dan pada disjungsi ($\top$).</p>
  </details>

  <details>
  <summary><h3>C. Suku konjungtif (elementary product) dan syarat penyederhanaannya</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hasil konjungsi dari satu atau lebih literal sebagai blok pembangun DNF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun, mengidentifikasi, dan membersihkan duplikat pada suatu suku konjungtif.</p>
  <h4>Poin bahasan</h4><p>Suku konjungtif tunggal ($p$) dan majemuk ($p \land \neg q \land r$); hukum idempoten ($\ell \land \ell \equiv \ell$); suku konjungtif trivial ($\bot$) akibat literal komplementer; notasi perkalian Boolean $p\bar{q}r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku konjungtif $K = \bigwedge_{i=1}^{k} \ell_i$ dengan $k \ge 1$ dan $\ell_i \in \mathcal{L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus literal kembar dalam satu suku (idempoten). Jika terdapat pasangan komplementer $\ell, \bar{\ell}$, seluruh suku bernilai $\bot$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suku $(p \land \neg q \land p \land r)$ disederhanakan menjadi $(p \land \neg q \land r)$, yang hanya bernilai benar pada valuasi $p=1, q=0, r=1$. Latihan: Sederhanakan (a) $(\neg a \land b \land \neg a)$ dan (b) $(a \land \neg b \land \neg a \land c)$. Kunci: (a) $\neg a \land b$; (b) $\bot$ karena memuat $a$ dan $\neg a$.</p>
  <h4>Batas Cakupan</h4><p>Suku konjungtif lengkap yang memuat tepat satu literal untuk setiap variabel dibahas khusus sebagai minterm pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok pembangun utama Bentuk Normal Disjungtif pada Bab 3. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Huth &amp; Ryan (2004), Bab 1.5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan operator disjungsi atau implikasi ke dalam definisi suku konjungtif.</p>
  </details>

  <details>
  <summary><h3>D. Klausa disjungtif (elementary sum) dan klausa satuan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan hasil disjungsi dari satu atau lebih literal sebagai blok pembangun CNF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi klausa disjungtif, klausa satuan (<em>unit clause</em>), klausa kosong ($\square$), dan klausa tautologis.</p>
  <h4>Poin bahasan</h4><p>Klausa sebagai disjungsi literal ($p \lor \neg q \lor r$); klausa satuan ($k = 1$, misalnya $\neg r$); klausa kosong ($k = 0$, bernilai $\bot$); representasi himpunan literal $\{p, \neg q, r\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Klausa $C = \bigvee_{j=1}^{m} \ell_j$ dengan $m \ge 0$; himpunan literal $C = \{\ell_1, \dots, \ell_m\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus literal duplikat dalam klausa. Jika muncul $\ell$ dan $\bar{\ell}$, klausa bersifat tautologis ($\top$) dan dapat dibuang dari konjungsi klausa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klausa $(p \lor \neg q \lor p)$ disederhanakan menjadi $(p \lor \neg q)$, bernilai salah hanya ketika $p=0$ dan $q=1$. Klausa $\{\neg r\}$ adalah klausa satuan. Latihan: Tentukan jenis dan valuasi pembuat salah dari (a) $(\neg p \lor q \lor \neg r)$ dan (b) $(p \lor \neg p \lor q)$. Kunci: (a) klausa tiga literal, salah hanya saat $p=1, q=0, r=1$; (b) klausa tautologis ($\top$), tidak pernah salah.</p>
  <h4>Batas Cakupan</h4><p>Penerapan klausa satuan dalam propagasi SAT dibahas mendalam pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok pembangun utama Bentuk Normal Konjungtif pada Bab 4 dan komputasi SAT di Bab 17. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Mengira klausa kosong ($\square$) bernilai benar ($\top$), padahal disjungsi kosong adalah elemen identitas disjungsi yaitu $\bot$.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung valuasi pembuat benar/salah pada suku dan klausa</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan semantik langsung bahwa suku konjungtif mengunci nilai benar sedangkan klausa disjungtif mengunci nilai salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan secara tepat banyak valuasi (baris tabel) yang membuat sebuah suku bernilai benar atau sebuah klausa bernilai salah untuk $n$ variabel.</p>
  <h4>Poin bahasan</h4><p>Untuk $n$ variabel: suku konjungtif tak-trivial berpanjang $k$ literal berbeda bernilai benar pada tepat $2^{n-k}$ baris; klausa disjungtif tak-trivial berpanjang $k$ literal berbeda bernilai salah pada tepat $2^{n-k}$ baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak variabel total $n$; panjang literal berbeda $k$ ($1 \le k \le n$); jumlah baris terpengaruh $2^{n-k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada literal kembar maupun komplementer, hitung $k$, lalu gunakan rumus $2^{n-k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ruang $n = 4$ variabel $(p, q, r, s)$, suku $(p \land \neg r)$ memiliki $k = 2$, sehingga benar pada $2^{4-2} = 4$ valuasi. Klausa $(p \lor \neg q \lor s)$ memiliki $k = 3$, sehingga salah pada $2^{4-3} = 2$ valuasi. Latihan: Untuk $n = 5$ variabel, hitung banyak valuasi yang membuat suku $(a \land \neg b \land c)$ bernilai benar dan klausa $(\neg a \lor d)$ bernilai salah. Kunci: Suku benar pada $2^{5-3} = 4$ valuasi; klausa salah pada $2^{5-2} = 8$ valuasi.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada satu suku atau satu klausa tunggal; gabungan banyak suku dibahas melalui tabel/peta di Bab 6–13.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman mengapa minterm ($k=n$) tepat benar di $2^0 = 1$ baris dan maxterm ($k=n$) tepat salah di $2^0 = 1$ baris (Bab 6–7). Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Huth &amp; Ryan (2004), Bab 1.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $2^k$ alih-alih $2^{n-k}$ sehingga hasil membesar ketika literal diperketat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk Normal Negasi (NNF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Bentuk Normal Negasi (<em>Negation Normal Form</em> / NNF) sebagai jembatan sintaktis paling rapi sebelum mengubah rumus sembarang ke DNF maupun CNF, mengacu pada Huth &amp; Ryan (2004, Bab 1.5). Seluruh operator implikasi dan biimplikasi dihilangkan, dan seluruh negasi didorong masuk hingga hanya menempel pada atom.</p>
  <details>
  <summary><h3>A. Definisi dan ciri struktural Bentuk Normal Negasi (NNF)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dua syarat sintaktis tegas yang harus dipenuhi agar sebuah rumus proposisional sah disebut NNF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah sebuah rumus proposisional sudah berada dalam Bentuk Normal Negasi atau belum.</p>
  <h4>Poin bahasan</h4><p>Dua syarat NNF: (1) operator yang diizinkan hanya $\neg, \land, \lor$ (tanpa $\to, \leftrightarrow, \oplus$); (2) operator $\neg$ hanya boleh diterapkan langsung pada variabel atomik (membentuk literal).</p>
  <h4>Definisi &amp; notasi</h4><p>Tata bahasa induktif NNF: $\varphi ::= \top \mid \bot \mid p \mid \neg p \mid (\varphi \land \varphi) \mid (\varphi \lor \varphi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai pohon sintaksis (<em>parse tree</em>) rumus: pastikan tidak ada simpul $\to$ atau $\leftrightarrow$, dan setiap simpul $\neg$ hanya memiliki anak berupa satu atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(\neg p \lor q) \land (p \lor \neg r)$ sudah dalam NNF, sedangkan $\neg(p \land \neg q)$ dan $(p \to \neg q)$ belum dalam NNF. Latihan: Tentukan mana yang termasuk NNF dari: (a) $\neg p \land (q \lor \neg r)$, (b) $\neg\neg p \lor q$, (c) $p \lor (q \to r)$. Kunci: Hanya (a) yang sudah NNF; (b) gagal karena negasi ganda; (c) gagal karena memuat implikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut urutan tetap antara $\land$ dan $\lor$; penataan lapis dua level dibahas pada Bab 3 (DNF) dan Bab 4 (CNF).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat teknis algoritma konversi NNF ke DNF/CNF pada Bab 5. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus yang tidak lagi mengandung $\to$ otomatis sudah NNF padahal masih terdapat $\neg(p \lor q)$.</p>
  </details>

  <details>
  <summary><h3>B. Tahap penghapusan implikasi dan biimplikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah seluruh operator turunan menjadi kombinasi $\neg, \land, \lor$ secara tepat sebelum mendorong negasi masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeliminasi seluruh operator $\to$, $\leftrightarrow$, dan $\oplus$ dari rumus majemuk dengan tetap menjaga ekuivalensi logis.</p>
  <h4>Poin bahasan</h4><p>Aturan eliminasi: $p \to q \equiv \neg p \lor q$; $p \leftrightarrow q \equiv (\neg p \lor q) \land (\neg q \lor p)$ atau $(p \land q) \lor (\neg p \land \neg q)$; $p \oplus q \equiv (p \land \neg q) \lor (\neg p \land q)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi terjemahan `IMPL_FREE(φ)` yang bekerja secara rekursif pada subrumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi semua $\leftrightarrow$ dan $\oplus$ dari luar ke dalam (atau dalam ke luar), lalu ubah semua $\to$ menjadi $\neg(\text{anteseden}) \lor (\text{konsekuen})$ dengan selalu mempertahankan tanda kurung pengelompokan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $(p \to q) \to r$ menjadi bebas implikasi: langkah 1, $\neg(p \to q) \lor r$; langkah 2, $\neg(\neg p \lor q) \lor r$. Latihan: Hilangkan operator implikasi dan biimplikasi dari $\neg(p \to (q \leftrightarrow r))$ tanpa mendorong negasi keluar dulu. Kunci: $\neg(\neg p \lor ((\neg q \lor r) \land (\neg r \lor q)))$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian tabel kebenaran untuk aturan eliminasi implikasi sudah dibahas di Buku 04 dan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Merupakan langkah pertama algoritma `NNF(φ)` pada Subbab 2.D. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Melepas tanda kurung saat mengganti $p \to q$ di dalam $\neg(p \to q)$ sehingga salah menjadi $\neg\neg p \lor q$ alih-alih $\neg(\neg p \lor q)$.</p>
  </details>

  <details>
  <summary><h3>C. Mendorong negasi ke dalam (hukum De Morgan dan negasi ganda)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan dorong-negasi berulang kali hingga setiap tanda $\neg$ hanya menempel pada atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan `NNF_PUSH` untuk menghilangkan negasi ganda dan negasi di depan kurung konjungsi/disjungsi.</p>
  <h4>Poin bahasan</h4><p>Aturan reduksi: $\neg\neg\varphi \equiv \varphi$; $\neg(\varphi \land \psi) \equiv \neg\varphi \lor \neg\psi$; $\neg(\varphi \lor \psi) \equiv \neg\varphi \land \neg\psi$; $\neg\top \equiv \bot$ dan $\neg\bot \equiv \top$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi penulisan ulang (<em>rewrite rules</em>) menuju NNF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan penulisan ulang dari luar ke dalam sampai tidak ada lagi subrumus berbentuk $\neg\neg\varphi$, $\neg(\varphi \land \psi)$, atau $\neg(\varphi \lor \psi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dorong negasi pada $\neg(\neg p \lor (q \land \neg r))$ menjadi $\neg\neg p \land \neg(q \land \neg r) \equiv p \land (\neg q \lor \neg\neg r) \equiv p \land (\neg q \lor r)$. Latihan: Ubah $\neg((p \land \neg q) \lor \neg(\neg p \lor r))$ ke NNF. Kunci: $(\neg p \lor q) \land (\neg p \lor r)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian keabsahan hukum De Morgan tidak diulang karena sudah menjadi isi utama Buku 06 Bab 8–9.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan hasil eliminasi implikasi Subbab 2.B menjadi NNF penuh. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda kurung bagian dalam namun lupa membalik operator $\land \leftrightarrow \lor$ saat negasi melintasi tanda kurung.</p>
  </details>

  <details>
  <summary><h3>D. Algoritma rekursif konversi rumus sembarang ke NNF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur dua tahap terurut `NNF(IMPL_FREE(φ))` yang dijamin berhenti dalam waktu linear terhadap ukuran rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri pohon sintaksis rumus majemuk untuk menghasilkan NNF secara sistematis dan tepat.</p>
  <h4>Poin bahasan</h4><p>Alur dua tahap: `IMPL_FREE` diikuti `NNF_PUSH`; catatan penting bahwa mengganti $p \leftrightarrow q$ sebagai $(p \land q) \lor (\neg p \land \neg q)$ dapat menggandakan ukuran subrumus jika bersarang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran rumus $|\varphi|$ (banyak simbol operator dan atom); pertumbuhan linear untuk rumus tanpa $\leftrightarrow$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan `IMPL_FREE` pada seluruh rumus. 2) Jalankan `NNF_PUSH` dari akar pohon ke daun. 3) Periksa setiap kemunculan $\neg$ hanya menempel pada atom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konversikan $\neg((p \to q) \land (q \to r))$ ke NNF. Tahap 1: $\neg((\neg p \lor q) \land (\neg q \lor r))$. Tahap 2: $\neg(\neg p \lor q) \lor \neg(\neg q \lor r) \equiv (p \land \neg q) \lor (q \land \neg r)$. Latihan: Konversikan $((p \to q) \to p) \to p$ (hukum Peirce) ke NNF. Kunci: $(p \land \neg q \land \neg p) \lor p$. (Catatan: nilainya tautologi, nanti terbukti lewat DNF/tabel).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan ledakan ukuran eksponensial akibat biimplikasi bersarang menggunakan pengkodean Tseitin dibahas sekilas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan masukan bersih bagi prosedur distributif DNF/CNF di Bab 5. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan dorong-negasi sebelum menghapus implikasi sehingga muncul kesalahan saat menegasi $p \to q$.</p>
  </details>

  <details>
  <summary><h3>E. Ketidaktunggalan NNF dan sifat dualitasnya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu rumus logis dapat memiliki lebih dari satu representasi NNF yang ekuivalen namun berbeda bentuk pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua NNF yang berbeda dan memahami konsep dual dari suatu rumus NNF.</p>
  <h4>Poin bahasan</h4><p>Ketidaktunggalan NNF akibat kebebasan memilih versi ekspansi biimplikasi atau menyisipkan hukum distributif; definisi dual $\varphi^d$ (menukar $\land \leftrightarrow \lor$ dan $\top \leftrightarrow \bot$).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator dual $\varphi^d$; hubungan negasi dan dual: $\neg\varphi(p_1, \dots, p_n) \equiv \varphi^d(\neg p_1, \dots, \neg p_n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk dual dari NNF, tukar seluruh $\land$ dengan $\lor$ serta $\top$ dengan $\bot$ (literal tetap). Untuk menegasi NNF, tukar seluruh $\land \leftrightarrow \lor$, $\top \leftrightarrow \bot$, dan komplemenkan setiap literal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Negasi dari NNF $(p \land \neg q) \lor r$ adalah langsung $(\neg p \lor q) \land \neg r$. Latihan: Tentukan NNF dari negasi rumus $\varphi = (\neg p \lor q) \land (p \lor \neg r)$ secara langsung dengan prinsip dualitas. Kunci: $(p \land \neg q) \lor (\neg p \land r)$.</p>
  <h4>Batas Cakupan</h4><p>Dualitas aljabar Boolean abstrak diulas singkat di sini; bentuk kanonik tunggal dibahas di Bab 6 dan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Prinsip negasi NNF ini mempermudah konversi timbal-balik antara DNF dan CNF di Bab 5. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengomplemenkan literal saat menghitung negasi NNF, atau malah mengomplemenkan literal saat diminta membentuk dual $\varphi^d$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk Normal Disjungtif (DNF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Bentuk Normal Disjungtif (<em>Disjunctive Normal Form</em> / DNF), yaitu disjungsi dari satu atau lebih suku konjungtif (<em>sum of products</em> / SOP). DNF sangat strategis untuk menguji keterpenuhan (<em>satisfiability</em>) suatu rumus secara instan hanya dengan melihat ada tidaknya satu suku konjungtif yang konsisten.</p>
  <details>
  <summary><h3>A. Definisi Bentuk Normal Disjungtif (DNF) dan padanan SOP</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan DNF sebagai bentuk dua lapis: lapis luar berupa OR ($\lor$), lapis dalam berupa AND ($\land$), dan lapis terdalam berupa literal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali rumus DNF yang sah serta membedakannya dari NNF umum maupun CNF.</p>
  <h4>Poin bahasan</h4><p>Definisi formal DNF; istilah padanan teknik digital: <em>Sum of Products</em> (SOP); suku tunggal maupun satu literal tunggal ($p$) tetap sah disebut DNF.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku DNF: $\varphi = \bigvee_{i=1}^{m} \left(\bigwedge_{j=1}^{k_i} \ell_{i,j}\right)$ dengan $m \ge 1, k_i \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah rumus berada dalam NNF dan tidak ada operator $\lor$ yang berada di dalam cakupan operator $\land$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(p \land \neg q) \lor (q \land r) \lor \neg r$ adalah DNF (tiga suku), sedangkan $p \land (\neg q \lor r)$ bukan DNF karena $\lor$ bersarang di dalam $\land$. Latihan: Tentukan mana yang merupakan DNF dari: (a) $a \lor (\neg b \land c)$, (b) $(a \lor b) \land c$, (c) $\neg a \land b$. Kunci: (a) dan (c) adalah DNF; (b) bukan DNF (itu CNF).</p>
  <h4>Batas Cakupan</h4><p>Bentuk DNF lengkap yang setiap sukunya memuat semua variabel dibahas sebagai PDNF di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menggunakan suku konjungtif dari Bab 1 dan NNF dari Bab 2. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Huth &amp; Ryan (2004), Bab 1.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap rumus DNF wajib memiliki minimal dua suku atau wajib memuat operator $\lor$ secara eksplisit.</p>
  </details>

  <details>
  <summary><h3>B. Membaca kebenaran DNF dan uji keterpenuhan waktu linear</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan komputasional DNF: menentukan apakah rumus dapat dipenuhi (<em>satisfiable</em>) cukup dilakukan dalam waktu linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu rumus DNF bersifat <em>satisfiable</em> atau kontradiksi tanpa menyusun tabel kebenaran.</p>
  <h4>Poin bahasan</h4><p>Teorema uji keterpenuhan DNF: sebuah rumus DNF bersifat <em>satisfiable</em> jika dan hanya jika minimal satu suku konjungtifnya tidak mengandung pasangan literal komplementer.</p>
  <h4>Definisi &amp; notasi</h4><p>Valuasi pembuat benar $v$ yang memenuhi salah satu suku $K_i$ ($v \models K_i \implies v \models \text{DNF}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap suku $K_i$ satu per satu: jika $K_i$ bebas dari pasangan $\{p, \neg p\}$, tetapkan nilai $1$ untuk setiap literal positif dan $0$ untuk literal negatif di $K_i$. Jika seluruh suku memuat kontradiksi, DNF bernilai $\bot$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada DNF $(p \land \neg p) \lor (q \land \neg r \land p) \lor (r \land \neg r)$, suku kedua bebas kontradiksi sehingga rumus <em>satisfiable</em> dengan valuasi $p=1, q=1, r=0$. Latihan: Uji keterpenuhan DNF $(a \land b \land \neg a) \lor (\neg b \land c \land b) \lor (a \land \neg c)$. Kunci: <em>Satisfiable</em> karena suku ketiga bebas kontradiksi (misalnya $a=1, c=0$, dan $b$ bebas).</p>
  <h4>Batas Cakupan</h4><p>Uji validitas/tautologi pada DNF tidak mudah dilakukan dalam waktu linear (masalah co-NP-complete); hal itu justru mudah pada CNF (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsep keterpenuhan dari Buku 05 Bab 5 melalui sudut pandang struktur sintaksis. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan DNF selalu <em>satisfiable</em> hanya karena bentuknya panjang, padahal tiap sukunya bisa saja memuat pasangan komplementer.</p>
  </details>

  <details>
  <summary><h3>C. Membentuk DNF dari baris bernilai benar pada tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan representasi DNF langsung dari fungsi kebenaran dengan menerjemahkan setiap baris beroutput $1$ menjadi sebuah konjungsi literal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun rumus DNF dari sembarang tabel kebenaran yang memiliki minimal satu baris bernilai benar (T/1).</p>
  <h4>Poin bahasan</h4><p>Korespondensi baris benar: variabel bernilai $1$ ditulis sebagai literal positif ($p$), variabel bernilai $0$ ditulis sebagai literal negatif ($
eg p$); penggabungan seluruh konjungsi dengan $\lor$; kasus kontradiksi (nol baris benar).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar baris benar $I_1 = \{i \mid f(v_i) = 1\}$; suku konjungtif $m_i$ untuk setiap $i \in I_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai semua baris dengan keluaran $1$. 2) Untuk tiap baris tersebut, bentuk konjungsi semua variabel ($p$ jika 1, $\neg p$ jika 0). 3) Gabungkan semua suku dengan operator $\lor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f(p, q) = 1$ hanya pada baris $(1, 0)$ dan $(0, 1)$, DNF yang terbentuk adalah $(p \land \neg q) \lor (\neg p \land q)$ (fungsi XOR). Latihan: Susun DNF dari tabel kebenaran 2 variabel $g(p, q)$ yang bernilai $1$ pada baris $(1, 1)$, $(1, 0)$, dan $(0, 0)$. Kunci: $(p \land q) \lor (p \land \neg q) \lor (\neg p \land \neg q)$.</p>
  <h4>Batas Cakupan</h4><p>Notasi indeks biner resmi dan keunikan PDNF diperdalam khusus pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keterampilan membaca tabel Buku 05 langsung ke konstruksi bentuk normal. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Huth &amp; Ryan (2004), Bab 1.5.</p>
  <h4>Kesalahan umum</h4><p>Menulis literal negatif untuk nilai $1$ dan literal positif untuk nilai $0$ (itu aturan untuk CNF/maxterm, bukan DNF/minterm).</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan suku dan eliminasi redundansi pada DNF</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan DNF dari suku kontradiksi, literal duplikat, dan suku terserap (absorpsi) agar bentuknya ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan rumus DNF dengan membuang suku $\bot$, literal kembar, dan menerapkan hukum absorpsi antar-suku.</p>
  <h4>Poin bahasan</h4><p>Pembersihan suku $\bot$; eliminasi duplikat suku ($K \lor K \equiv K$); absorpsi ($K_1 \lor (K_1 \land K_2) \equiv K_1$); penggabungan suku kembar beda satu literal ($K \land p) \lor (K \land \neg p) \equiv K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi subsumsi suku: jika himpunan literal $K_1 \subseteq K_2$, maka $K_1$ menyerap $K_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buang suku yang memuat $p \land \neg p$. 2) Hapus literal kembar di dalam suku. 3) Jika seluruh literal suku $K_1$ termuat dalam $K_2$, buang $K_2$. 4) Jika dua suku berbeda tepat satu literal komplementer, gabungkan dengan menghapus literal tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: DNF $(p \land q) \lor (p \land q \land \neg r) \lor (p \land \neg q) \lor (r \land \neg r)$. Buang $(r \land \neg r)$; $(p \land q)$ menyerap $(p \land q \land \neg r)$; gabungkan $(p \land q) \lor (p \land \neg q) \equiv p$. Hasil akhir: $p$. Latihan: Sederhanakan DNF $(a \land \neg b) \lor (a \land \neg b \land c) \lor (\neg a \land \neg b) \lor (b \land \neg b)$. Kunci: $\neg b$.</p>
  <h4>Batas Cakupan</h4><p>Metode sistematis minimasi DNF untuk banyak variabel dibahas melalui Peta Karnaugh (Bab 12–13) dan Quine-McCluskey (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menggunakan hukum absorpsi dan komplemen Buku 06 secara terarah pada struktur DNF. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Huth &amp; Ryan (2004), Bab 1.5.</p>
  <h4>Kesalahan umum</h4><p>Menghapus suku yang lebih pendek ($K_1$) alih-alih suku yang lebih panjang ($K_2$) saat menerapkan hukum absorpsi.</p>
  </details>

  <details>
  <summary><h3>E. Ketidaktunggalan DNF dan masalah ledakan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa satu fungsi dapat memiliki banyak DNF ekuivalen dan konversi ke DNF dapat menggandakan ukuran rumus secara eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberi contoh dua DNF berbeda yang ekuivalen dan mengenali rumus CNF pendek yang DNF-nya meledak eksponensial.</p>
  <h4>Poin bahasan</h4><p>Ketidaktunggalan DNF (misalnya $(p \land q) \lor (\neg p \land r) \lor (q \land r) \equiv (p \land q) \lor (\neg p \land r)$); rumus $(x_1 \lor y_1) \land \dots \land (x_n \lor y_n)$ berukuran $O(n)$ tetapi DNF-nya memiliki $2^n$ suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak suku DNF hasil ekspansi distributif $\prod_{i=1}^n k_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perkalian banyak literal pada tiap klausa CNF sebelum melakukan distribusi ke DNF untuk memprediksi ukuran keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rumus CNF $(a \lor b) \land (c \lor d) \land (e \lor f)$ hanya memuat $6$ literal, tetapi saat didistribusikan ke DNF menghasilkan $2 \times 2 \times 2 = 8$ suku konjungtif (24 kemunculan literal). Latihan: Berapa banyak suku konjungtif pada DNF hasil ekspansi penuh dari $(p_1 \lor q_1) \land (p_2 \lor q_2) \land (p_3 \lor q_3) \land (p_4 \lor q_4)$? Kunci: $2^4 = 16$ suku konjungtif.</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas NP-lengkap secara formal dipelajari pada mata kuliah Teori Komputasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi mengapa komputasi SAT modern memilih CNF (Bab 4 & Bab 17) dibanding DNF. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Mengira DNF selalu lebih pendek daripada CNF atau bahwa setiap rumus hanya punya tepat satu bentuk DNF.</p>
  </details>

</details>
<details>
<summary><h2>Bab 4: Bentuk Normal Konjungtif (CNF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Bentuk Normal Konjungtif (<em>Conjunctive Normal Form</em> / CNF), yaitu konjungsi dari satu atau lebih klausa disjungtif (<em>product of sums</em> / POS). CNF merupakan format standar bagi pemecah SAT modern, pembuktian resolusi, dan verifikasi tautologi waktu linear.</p>
  <details>
  <summary><h3>A. Definisi Bentuk Normal Konjungtif (CNF) dan padanan POS</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan CNF sebagai bentuk dua lapis yang dual terhadap DNF: lapis luar berupa AND ($\land$) dan lapis dalam berupa OR ($\lor$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali rumus CNF yang sah serta membedakannya dari NNF umum maupun DNF.</p>
  <h4>Poin bahasan</h4><p>Definisi formal CNF; padanan teknik digital: <em>Product of Sums</em> (POS); satu klausa tunggal maupun satu literal tunggal ($p$) tetap sah disebut CNF.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku CNF: $\varphi = \bigwedge_{i=1}^{m} \left(\bigvee_{j=1}^{k_i} \ell_{i,j}\right)$ dengan $m \ge 1, k_i \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah rumus berada dalam NNF dan tidak ada operator $\land$ yang berada di dalam cakupan operator $\lor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(p \lor \neg q) \land (\neg p \lor q \lor r) \land \neg r$ adalah CNF (tiga klausa), sedangkan $(p \land q) \lor r$ bukan CNF karena $\land$ bersarang di dalam $\lor$. Latihan: Tentukan mana yang merupakan CNF dari: (a) $(\neg a \lor b) \land (a \lor c)$, (b) $a \lor (b \land c)$, (c) $\neg a \lor b$. Kunci: (a) dan (c) adalah CNF; (b) bukan CNF (itu DNF).</p>
  <h4>Batas Cakupan</h4><p>Bentuk CNF lengkap yang setiap klausanya memuat semua variabel dibahas sebagai PCNF pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menggunakan klausa disjungtif dari Bab 1 dan NNF dari Bab 2. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap rumus CNF wajib memuat tanda kurung atau minimal dua klausa.</p>
  </details>

  <details>
  <summary><h3>B. Uji tautologi (validitas) waktu linear pada CNF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan dual CNF terhadap DNF: validitas/tautologi sebuah rumus CNF dapat diperiksa langsung per klausa dalam waktu linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu rumus CNF merupakan tautologi atau bukan tanpa menyusun tabel kebenaran penuh.</p>
  <h4>Poin bahasan</h4><p>Teorema validitas CNF: sebuah rumus CNF adalah tautologi jika dan hanya jika setiap klausanya memuat minimal satu pasangan literal komplementer ($\{p, \neg p\}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Klausa tautologis $C_i \equiv \top$; penyangkalan validitas melalui satu valuasi yang menggugurkan salah satu klausa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai setiap klausa $C_i$: jika semua klausa memuat pasangan komplementer, CNF adalah tautologi. Jika ada satu klausa $C_k$ tanpa pasangan komplementer, tetapkan setiap literal $C_k$ bernilai $0$ untuk membentuk contoh penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CNF $(p \lor \neg p \lor q) \land (q \lor \neg r \lor \neg q)$ adalah tautologi karena kedua klausanya memuat pasangan komplementer. Sebaliknya, $(p \lor \neg p) \land (\neg p \lor q)$ bukan tautologi karena klausa kedua gagal saat $p=1, q=0$. Latihan: Uji apakah $(\neg a \lor a \lor b) \land (b \lor \neg c \lor c) \land (a \lor c \lor \neg a)$ merupakan tautologi. Kunci: Ya, tautologi karena ketiga klausanya masing-masing memuat $\{a, \neg a\}$ atau $\{c, \neg c\}$.</p>
  <h4>Batas Cakupan</h4><p>Sebaliknya, uji keterpenuhan pada CNF sulit (masalah NP-lengkap) dan membutuhkan algoritma seperti DPLL (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap dual bagi uji keterpenuhan DNF (Bab 3.B) dan metode tabel Buku 05 Bab 6. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu klausa tautologis sudah cukup membuat seluruh CNF menjadi tautologi.</p>
  </details>

  <details>
  <summary><h3>C. Membentuk CNF dari baris bernilai salah pada tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan representasi CNF langsung dari baris-baris tabel kebenaran yang menghasilkan keluaran $0$ (F/Salah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rumus CNF dari sembarang tabel kebenaran yang memiliki minimal satu baris bernilai salah.</p>
  <h4>Poin bahasan</h4><p>Korespondensi baris salah: variabel bernilai $0$ ditulis sebagai literal positif ($p$), variabel bernilai $1$ ditulis sebagai literal negatif ($\neg p$); penggabungan seluruh klausa dengan $\land$; kasus tautologi (nol baris salah).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar baris salah $I_0 = \{i \mid f(v_i) = 0\}$; klausa disjungtif $M_i$ untuk setiap $i \in I_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai semua baris beroutput $0$. 2) Untuk tiap baris tersebut, bentuk disjungsi semua variabel ($p$ jika 0, $\neg p$ jika 1). 3) Gabungkan semua klausa dengan operator $\land$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f(p, q) = p \to q$, satu-satunya baris bernilai $0$ adalah $(p=1, q=0)$, sehingga CNF-nya adalah $(\neg p \lor q)$. Latihan: Susun CNF dari tabel kebenaran $h(p, q)$ yang bernilai $0$ hanya pada baris $(0, 1)$ dan $(1, 1)$. Kunci: $(p \lor \neg q) \land (\neg p \lor \neg q)$ (yang ekuivalen dengan $\neg q$).</p>
  <h4>Batas Cakupan</h4><p>Indeks resmi maxterm dan pembuktian ketunggalan PCNF dibahas mendalam pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan analisis baris salah tabel Buku 05 langsung ke konstruksi POS/CNF. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Membalik aturan penulisan literal sehingga menggunakan pola DNF ($1 \to p, 0 \to \neg p$) pada baris salah.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan klausa dan eliminasi subsumsi pada CNF</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan CNF dari klausa tautologis, literal duplikat, dan klausa berlebih yang terserap oleh klausa lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan rumus CNF dengan membuang klausa $\top$, aturan subsumsi, dan penggabungan klausa kembar beda satu literal.</p>
  <h4>Poin bahasan</h4><p>Pembersihan klausa $\top$ ($C \land \top \equiv C$); subsumsi ($C_1 \subseteq C_2 \implies C_1 \land C_2 \equiv C_1$); penggabungan $(C \lor p) \land (C \lor \neg p) \equiv C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Klausa subsumsi: $C_1$ menyerap $C_2$ bila setiap literal di $C_1$ juga berada di $C_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buang klausa yang memuat $p \lor \neg p$. 2) Hapus literal kembar dalam klausa. 3) Jika $C_1 \subseteq C_2$, buang $C_2$. 4) Gabungkan pasangan $(C \lor p) \land (C \lor \neg p)$ menjadi $C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CNF $(p \lor \neg q) \land (p \lor \neg q \lor r) \land (p \lor q) \land (r \lor \neg r)$. Buang $(r \lor \neg r)$; $(p \lor \neg q)$ menyerap $(p \lor \neg q \lor r)$; gabungkan $(p \lor \neg q) \land (p \lor q) \equiv p$. Hasil akhir: $p$. Latihan: Sederhanakan CNF $(\neg a \lor b) \land (\neg a \lor b \lor \neg c) \land (\neg a \lor \neg b) \land (a \lor \neg a)$. Kunci: $\neg a$.</p>
  <h4>Batas Cakupan</h4><p>Resolusi umum antar-klausa yang tidak kembar identik diulas sebagai dasar SAT pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan penyederhanaan DNF (Bab 3.D) dengan pasangan dualnya pada CNF. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Menghapus klausa lebih pendek saat menerapkan subsumsi sehingga malah memperlemah batasan rumus.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan strategis antara representasi DNF dan CNF</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off DNF vs CNF dari sisi kemudahan uji validitas, uji keterpenuhan, ukuran ekspansi, dan aplikasi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi DNF atau CNF yang paling sesuai dengan tujuan analisis logis atau perancangan rangkaian.</p>
  <h4>Poin bahasan</h4><p>DNF mudah untuk SAT (linear) tetapi sulit untuk validitas; CNF mudah untuk validitas (linear) tetapi sulit untuk SAT; representasi CNF standar DIMACS pada pemecah SAT.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas cek langsung $O(|\varphi|)$ versus potensi ledakan ukuran $O(2^n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan CNF bila hendak mengintegrasikan ke solver SAT, pembuktian resolusi, atau saat jumlah baris salah sedikit. Gunakan DNF bila jumlah baris benar sedikit atau hendak membuat rangkaian SOP langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi AND $n$ variabel $x_1 \land x_2 \land \dots \land x_n$ hanya punya $1$ baris benar ($1$ minterm DNF), tetapi memiliki $2^n - 1$ baris salah ($2^n - 1$ maxterm PCNF). Latihan: Untuk fungsi 4 variabel yang hanya bernilai $0$ pada tepat $2$ baris dan bernilai $1$ pada $14$ baris, bentuk kanonik mana yang jauh lebih ringkas dan berapa banyak suku/klausanya? Kunci: PCNF (CNF kanonik) jauh lebih ringkas karena hanya memiliki $2$ klausa dibanding PDNF yang memiliki $14$ minterm.</p>
  <h4>Batas Cakupan</h4><p>Studi lengkap keterkaitan ukuran dengan gerbang digital dibahas pada Bab 15 dan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Merangkum kontras struktural Bab 3 dan Bab 4 sebagai pengantar algoritma konversi Bab 5. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk kanonik DNF dan CNF suatu rumus selalu sama panjang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Konversi Aljabar Menuju DNF dan CNF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur aljabar murni untuk mengubah sembarang rumus proposisional menjadi DNF maupun CNF tanpa perlu menyusun tabel kebenaran (sangat efisien saat jumlah variabel besar). Metode utama menggunakan NNF diikuti hukum distributif yang tepat sasaran.</p>
  <details>
  <summary><h3>A. Algoritma konversi NNF ke DNF menggunakan hukum distributif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum distribusi $\land$ terhadap $\lor$ berulang kali sampai tidak ada lagi operator $\lor$ yang bersarang di dalam $\land$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah sembarang rumus NNF menjadi DNF melalui distribusi bertahap.</p>
  <h4>Poin bahasan</h4><p>Aturan distribusi ke DNF: $\varphi \land (\psi \lor \chi) \equiv (\varphi \land \psi) \lor (\varphi \land \chi)$ dan $(\psi \lor \chi) \land \varphi \equiv (\psi \land \varphi) \lor (\chi \land \varphi)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi `NNF_TO_DNF` berbasis aturan penulisan ulang terminatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah rumus ke NNF (Bab 2). 2) Selama masih ada subrumus berbentuk $A \land (B \lor C)$ atau $(B \lor C) \land A$, distribusikan $\land$ ke dalam $\lor$. 3) Sederhanakan suku hasil (Bab 3.D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konversikan $(p \lor q) \land (\neg p \lor r)$ ke DNF: distribusikan menjadi $(p \land \neg p) \lor (p \land r) \lor (q \land \neg p) \lor (q \land r)$; buang $(p \land \neg p)$ sehingga diperoleh $(p \land r) \lor (\neg p \land q) \lor (q \land r)$. Latihan: Konversikan $p \to (q \land (r \lor \neg s))$ ke DNF secara aljabar. Kunci: $\neg p \lor (q \land r) \lor (q \land \neg s)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan hukum distributif, tidak menyusun tabel kebenaran.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan keluaran algoritma NNF Bab 2.D menjadi DNF penuh. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Lupa mendistribusikan kedua cabang ketika mengalikan dua kurung disjungsi $(A \lor B) \land (C \lor D)$.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma konversi NNF ke CNF menggunakan hukum distributif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum distribusi dual ($\lor$ terhadap $\land$) sampai tidak ada lagi operator $\land$ di dalam $\lor$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah sembarang rumus NNF menjadi CNF secara sistematis dan tepat.</p>
  <h4>Poin bahasan</h4><p>Aturan distribusi ke CNF: $\varphi \lor (\psi \land \chi) \equiv (\varphi \lor \psi) \land (\varphi \lor \chi)$ dan $(\psi \land \chi) \lor \varphi \equiv (\psi \lor \varphi) \land (\chi \lor \varphi)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi `NNF_TO_CNF` yang dijamin berhenti karena setiap langkah menurunkan kedalaman bersarang $\land$ di dalam $\lor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah rumus ke NNF (Bab 2). 2) Selama masih ada subrumus $A \lor (B \land C)$ atau $(B \land C) \lor A$, distribusikan $\lor$ ke dalam $\land$. 3) Sederhanakan klausa hasil (Bab 4.D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konversikan $(p \land q) \lor r$ ke CNF: distribusikan menjadi $(p \lor r) \land (q \lor r)$. Untuk $(p \land q) \lor (\neg p \land r)$: hasil distribusi $((p \lor \neg p) \land (p \lor r) \land (q \lor \neg p) \land (q \lor r))$; buang $(p \lor \neg p)$ menjadi $(p \lor r) \land (\neg p \lor q) \land (q \lor r)$. Latihan: Konversikan $(p \to q) \to r$ ke CNF secara aljabar. Kunci: $(p \lor r) \land (\neg q \lor r)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengkodean Tseitin pada bab ini; hal tersebut disajikan pada Bab 17.C.</p>
  <h4>Keterkaitan</h4><p>Pasangan dual dari Subbab 5.A yang menjadi inti prosedur pembuktian resolusi. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Membiasakan distribusi seperti perkalian aljabar biasa ($\land$ terhadap $\lor$) saat seharusnya mendistribusikan $\lor$ terhadap $\land$.</p>
  </details>

  <details>
  <summary><h3>C. Konversi timbal-balik DNF dan CNF melalui negasi ganda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik cepat mengubah DNF ke CNF (atau sebaliknya) dengan menegasi rumus, menukar bentuknya melalui De Morgan, lalu menegasi kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat $\varphi \equiv \neg(\neg\varphi)$ untuk berpindah antara DNF dan CNF secara efisien.</p>
  <h4>Poin bahasan</h4><p>Jika $\neg\varphi$ ditulis dalam DNF $\bigvee K_i$, maka $\varphi \equiv \bigwedge \neg K_i$ langsung berwujud CNF melalui hukum De Morgan; demikian pula sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Dualitas konversi: $\text{CNF}(\varphi) = \text{DeMorgan}(\neg(\text{DNF}(\neg\varphi)))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\neg\varphi$ menggunakan NNF. 2) Ubah $\neg\varphi$ ke DNF. 3) Negasikan seluruh DNF tersebut dengan membalik $\lor \leftrightarrow \land$ dan mengomplemenkan tiap literal sehingga langsung menjadi CNF dari $\varphi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cari CNF dari $\varphi = \neg((p \land q) \lor (\neg p \land r))$. Karena $\neg\varphi = (p \land q) \lor (\neg p \land r)$ sudah DNF, langsung negasikan tiap suku: $\varphi \equiv (\neg p \lor \neg q) \land (p \lor \neg r)$. Latihan: Ubah $\psi = (p \lor \neg q) \land (q \lor r)$ menjadi DNF dari $\neg\psi$ dengan satu langkah De Morgan. Kunci: $\neg\psi \equiv (\neg p \land q) \lor (\neg q \land \neg r)$.</p>
  <h4>Batas Cakupan</h4><p>Teknik ini terutama menghemat langkah ketika negasi rumus awal sudah berbentuk normal.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip negasi NNF yang dipelajari pada Bab 2.E. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda operator dalam suku ketika menegasi kembali dari DNF ke CNF.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi hasil konversi aljabar dengan uji sampel valuasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih disiplin verifikasi ekuivalensi antara rumus awal dan hasil DNF/CNF tanpa harus membuat seluruh tabel $2^n$ baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketepatan konversi aljabar melalui pemeriksaan sampel valuasi ekstrem dan penentuan nilai pembuat salah/benar.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan titik uji kritis (semua $0$, semua $1$, serta valuasi yang menggugurkan tepat satu klausa CNF atau memenuhi tepat satu suku DNF).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor valuasi uji $v \in \{0, 1\}^n$; uji kesamaan $v(\varphi) = v(\varphi_{\text{NF}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih minimal 3–4 valuasi strategis termasuk valuasi pembuat $0$ pada rumus awal, lalu substitusi ke rumus DNF/CNF hasil konversi. Jika berbeda pada satu saja valuasi, pasti ada galat distribusi atau tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji konversi $(p \to q) \to r \equiv (p \lor r) \land (\neg q \lor r)$ pada $p=1, q=0, r=0$: rumus awal $(1 \to 0) \to 0 = 0 \to 0 = 1$; hasil CNF $(1 \lor 0) \land (1 \lor 0) = 1$. Pada $p=0, q=0, r=0$: awal $(0 \to 0) \to 0 = 0$; CNF $(0 \lor 0) \land (1 \lor 0) = 0$ (cocok). Latihan: Verifikasi apakah $(p \lor q) \land (\neg p \lor r)$ ekuivalen dengan $(p \land r) \lor (\neg p \land q)$ pada valuasi $p=1, q=1, r=0$ dan $p=0, q=1, r=1$. Kunci: Pada $(1,1,0)$ keduanya bernilai $0$; pada $(0,1,1)$ keduanya bernilai $1$ (sesuai, dan sebenarnya keduanya ekuivalen penuh karena suku $q \land r$ bersifat konsensus redundan).</p>
  <h4>Batas Cakupan</h4><p>Uji sampel hanya mampu membuktikan ketidak-ekuivalenan jika ada selisih; bukti penuh tetap memerlukan aljabar atau tabel lengkap.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan hitung halus sebelum hasil konversi dipakai untuk PDNF/PCNF di Bab 6–7. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Magnus dkk. (2023), forall x: Calgary.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji pada valuasi semua $1$ atau semua $0$ sehingga galat pada variabel berbeda nilai lolos tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus konversi rumus implikasi dan biimplikasi bersarang</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh langkah `IMPL_FREE` $\to$ `NNF_PUSH` $\to$ distribusi pada rumus bertingkat yang memuat $\to$ dan $\leftrightarrow$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi rumus kompleks seperti distributivitas atau hukum silogisme ke DNF dan CNF tanpa galat tanda.</p>
  <h4>Poin bahasan</h4><p>Strategi ekspansi bertahap: gunakan bentuk $(p \to q) \land (q \to p)$ untuk konversi ke CNF dan $(p \land q) \lor (\neg p \land \neg q)$ untuk konversi ke DNF.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan ekspansi biimplikasi adaptif: bentuk konjungtif untuk target CNF, bentuk disjungtif untuk target DNF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memulai konversi, lihat target akhir (CNF atau DNF) agar memilih versi ekspansi biimplikasi yang langsung sejajar dengan target tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $p \leftrightarrow (q \lor r)$ ke CNF: gunakan versi konjungtif $(p \to (q \lor r)) \land ((q \lor r) \to p) \equiv (\neg p \lor q \lor r) \land (\neg(q \lor r) \lor p) \equiv (\neg p \lor q \lor r) \land (\neg q \lor p) \land (\neg r \lor p)$. Latihan: Ubah $p \leftrightarrow (q \land r)$ ke DNF menggunakan versi ekspansi disjungtif. Kunci: $(p \land q \land r) \lor (\neg p \land \neg q) \lor (\neg p \land \neg r)$.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian konversi otomatis dengan program tidak dibahas di sini; fokus pada penguasaan aljabar manual.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian bentuk normal tak-kanonik (Bab 2–5) menuju bentuk kanonik tunggal (Bab 6–7). Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih versi ekspansi disjungtif biimplikasi saat ingin membentuk CNF sehingga pekerjaan distribusi menjadi berlipat ganda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Minterm dan Bentuk Normal Disjungtif Utama (PDNF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas minterm dan Bentuk Normal Disjungtif Utama (<em>Principal Disjunctive Normal Form</em> / PDNF atau <em>canonical SOP</em>), yaitu representasi DNF yang <strong>unik secara sintaktis</strong> (hingga urutan suku dan literal) bagi setiap fungsi Boolean tak-kontradiktif, merujuk pada Rosen (2019, Bab 12.2) dan Roth &amp; Kinney (2014, Unit 4).</p>
  <details>
  <summary><h3>A. Definisi minterm pada ruang n variabel</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan suku konjungtif lengkap yang memuat tepat satu literal untuk setiap variabel pada domain $n$ variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali minterm yang sah untuk $n$ variabel dan menghitung total minterm yang tersedia yaitu $2^n$.</p>
  <h4>Poin bahasan</h4><p>Syarat minterm: tepat $n$ literal berbeda, masing-masing variabel muncul tepat satu kali (sebagai $x_i$ atau $\bar{x}_i$); banyak minterm untuk $n$ variabel adalah $2^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Minterm $m_k$ adalah suku konjungtif lengkap yang bernilai $1$ tepat pada baris ke-$k$ (indeks biner $k \in \{0, \dots, 2^n - 1\}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk $m_k$ dengan urutan variabel $(x_1, x_2, \dots, x_n)$, tulis $k$ dalam biner $n$ bit: bit $1 \to x_i$, bit $0 \to \bar{x}_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $n = 3$ variabel $(x, y, z)$, indeks $k = 5 = (101)_2$ memberi minterm $m_5 = x \land \neg y \land z$ (atau $x\bar{y}z$), yang bernilai $1$ hanya saat $(x,y,z) = (1,0,1)$. Latihan: Tuliskan minterm $m_2$ dan $m_6$ untuk urutan variabel $(p, q, r)$. Kunci: $m_2 = (010)_2 = \neg p \land q \land \neg r$; $m_6 = (110)_2 = p \land q \land \neg r$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pasangan dualnya (maxterm) disajikan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengkhususkan konsep suku konjungtif Bab 1.C menjadi atom kanonik fungsi Boolean. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menyebut suku $(x \land \neg z)$ pada ruang $3$ variabel $(x, y, z)$ sebagai minterm padahal variabel $y$ hilang.</p>
  </details>

  <details>
  <summary><h3>B. Sifat ortogonalitas dan ketepatan tunggal minterm</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua minterm berbeda bersifat saling lepas ($m_i \land m_j \equiv \bot$) dan disjungsi semua $2^n$ minterm adalah tautologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan sifat $m_i \land m_j \equiv \bot$ ($i \neq j$) dan $\bigvee_{k=0}^{2^n-1} m_k \equiv \top$ untuk menyederhanakan ekspresi.</p>
  <h4>Poin bahasan</h4><p>Sifat utama minterm: (1) setiap minterm bernilai $1$ di tepat satu valuasi; (2) $m_i \land m_j \equiv \bot$ untuk $i \neq j$; (3) $\bigvee_{k=0}^{2^n-1} m_k \equiv \top$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ortogonalitas semantik minterm pada ruang valuasi $\{0, 1\}^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua indeks berbeda $i \neq j$ pasti berbeda minimal pada satu bit posisi $r$, sehingga satu minterm memuat $x_r$ dan lainnya $\bar{x}_r$, maka konjungsinya memuat $x_r \land \bar{x}_r \equiv \bot$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n = 2$ variabel $(p, q)$: $m_1 = \bar{p}q$ dan $m_2 = p\bar{q}$, maka $m_1 \land m_2 = (\bar{p}q)(p\bar{q}) \equiv \bot$. Sementara $m_0 \lor m_1 \lor m_2 \lor m_3 \equiv \top$. Latihan: Sederhanakan $(m_0 \lor m_2 \lor m_5) \land (m_2 \lor m_3 \lor m_5)$ untuk $n = 3$ variabel. Kunci: $m_2 \lor m_5$ (hanya irisan indeks yang bertahan karena $m_i \land m_j = \bot$ untuk $i \neq j$).</p>
  <h4>Batas Cakupan</h4><p>Sifat ini mendasari keunikan PDNF yang dibuktikan pada Subbab 6.E.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip literal komplementer Bab 1.B ke level suku lengkap. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira $(m_1 \lor m_2) \land (m_2 \lor m_3)$ harus didistribusikan panjang tanpa memakai sifat saling lepas minterm.</p>
  </details>

  <details>
  <summary><h3>C. Membentuk PDNF dari tabel kebenaran dan notasi Sigma m</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan PDNF dalam bentuk ekspansi lengkap maupun notasi ringkas $\Sigma m(\dots)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan tabel kebenaran $n$ variabel ke PDNF dan notasi indeks $\Sigma m$.</p>
  <h4>Poin bahasan</h4><p>Notasi standar $f(x, y, z) = \Sigma m(i_1, i_2, \dots, i_k)$; aturan pengurutan indeks menaik; kasus khusus fungsi nol ($f \equiv \bot$ tidak punya minterm, ditulis $\Sigma m() = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan minterm aktif $I_1 = \{k \mid f(k) = 1\}$; bentuk kanonik $f = \bigvee_{k \in I_1} m_k = \Sigma m(I_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan urutan biner variabel secara konsisten (MSB ke LSB). 2) Catat semua nomor baris $k$ beroutput $1$. 3) Tuliskan $\Sigma m(\dots)$ dan ekspansi mintermnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi mayoritas 3 variabel $M(x, y, z) = 1$ bila minimal dua variabel bernilai $1$. Baris aktifnya $(011)_2=3, (101)_2=5, (110)_2=6, (111)_2=7$. Maka $M(x, y, z) = \Sigma m(3, 5, 6, 7) = \bar{x}yz \lor x\bar{y}z \lor xy\bar{z} \lor xyz$. Latihan: Tuliskan PDNF lengkap dan notasi $\Sigma m$ untuk $f(p, q, r) = 1$ hanya pada $(0,0,1), (1,0,0), (1,1,1)$. Kunci: $\Sigma m(1, 4, 7) = (\neg p \land \neg q \land r) \lor (p \land \neg q \land \neg r) \lor (p \land q \land r)$.</p>
  <h4>Batas Cakupan</h4><p>Urutan variabel $(p, q, r)$ wajib dijaga karena menukar urutan variabel akan mengubah indeks desimal minterm.</p>
  <h4>Keterkaitan</h4><p>Mengresmikan DNF tabel Bab 3.C menjadi representasi kanonik berindeks. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan bobot bit (LSB vs MSB) di tengah soal sehingga nomor indeks minterm kacau.</p>
  </details>

  <details>
  <summary><h3>D. Ekspansi aljabar DNF menjadi PDNF (melengkapi variabel hilang)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah DNF yang sukunya belum lengkap menjadi PDNF murni dengan menyisipkan $(v \lor \bar{v})$ untuk setiap variabel $v$ yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperluas sembarang DNF ke bentuk PDNF tanpa harus menyusun seluruh tabel kebenaran.</p>
  <h4>Poin bahasan</h4><p>Identitas penyisipan: $K \equiv K \land (v \lor \bar{v}) \equiv (K \land v) \lor (K \land \bar{v})$; eliminasi minterm duplikat melalui hukum idempoten.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel hilang pada suku $K$: $V_{\text{hilang}} = \{v_1, \dots, v_n\} \setminus \text{var}(K)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap suku $K$ pada DNF, kalikan/konjungsi dengan $(v \lor \bar{v})$ untuk setiap variabel $v$ yang hilang, distribusikan, buang minterm kembar, lalu urutkan indeks minterm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ruang $(p, q, r)$, perluas $f = p \lor (\neg q \land r)$ ke PDNF. Suku $p$ kekurangan $q, r$: $p(q \lor \bar{q})(r \lor \bar{r}) = pqr \lor pq\bar{r} \lor p\bar{q}r \lor p\bar{q}\bar{r} = \Sigma m(7, 6, 5, 4)$. Suku $\bar{q}r$ kekurangan $p$: $(p \lor \bar{p})\bar{q}r = p\bar{q}r \lor \bar{p}\bar{q}r = \Sigma m(5, 1)$. Gabungkan dan buang duplikat $m_5$: $\Sigma m(1, 4, 5, 6, 7)$. Latihan: Perluas $g(a, b, c) = (a \land b) \lor \neg c$ ke notasi $\Sigma m$. Kunci: $ab$ memberi $\Sigma m(6, 7)$; $\bar{c}$ memberi $\Sigma m(0, 2, 4, 6)$; gabungan tanpa duplikat adalah $\Sigma m(0, 2, 4, 6, 7)$.</p>
  <h4>Batas Cakupan</h4><p>Metode aljabar ini cepat untuk suku yang hanya kekurangan 1–2 variabel; jika banyak variabel hilang, tabel lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan DNF umum Bab 3 dengan kanonisitas PDNF Bab 6. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus minterm duplikat (seperti $m_5$ atau $m_6$) sehingga indeks muncul dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Teorema ketunggalan PDNF untuk membuktikan ekuivalensi rumus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua rumus pada $n$ variabel yang sama bersifat ekuivalen logis jika dan hanya jika keduanya memiliki himpunan minterm yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan atau menyangkal ekuivalensi dua rumus proposisional cukup dengan membandingkan himpunan indeks $\Sigma m$ keduanya.</p>
  <h4>Poin bahasan</h4><p>Teorema ketunggalan: $f \equiv g \iff \text{PDNF}(f) = \text{PDNF}(g)$ (sampai urutan suku dan literal); uji selisih simetris himpunan indeks sebagai pencari contoh penyangkal.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan indeks $I_f$ dan $I_g$; jika $I_f \neq I_g$, maka setiap $k \in I_f \triangle I_g$ adalah contoh penyangkal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan $f$ dan $g$ dalam $\Sigma m$ pada urutan variabel yang sama. 2) Bandingkan kedua himpunan indeks: jika sama persis maka $f \equiv g$; jika berbeda, indeks pembedanya langsung menjadi valuasi penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buktikan $f(p, q, r) = (p \to q) \land r$ ekuivalen dengan $g = (\neg p \land r) \lor (q \land r)$. Untuk $f$: $p \to q$ benar saat $(0,0), (0,1), (1,1)$ dan $r=1 \implies I_f = \{1, 3, 7\}$. Untuk $g$: $\bar{p}r \implies \{1, 3\}$, $qr \implies \{3, 7\}$, gabungan $I_g = \{1, 3, 7\}$. Karena $I_f = I_g$, terbukti $f \equiv g$. Latihan: Tentukan apakah $h_1 = p \lor (q \land r)$ dan $h_2 = (p \lor q) \land (p \lor r)$ ekuivalen menggunakan PDNF. Kunci: Keduanya menghasilkan $\Sigma m(3, 4, 5, 6, 7)$, sehingga terbukti ekuivalen.</p>
  <h4>Batas Cakupan</h4><p>Untuk jumlah variabel besar ($n \ge 6$), perbandingan PDNF tidak praktis secara manual; metode aljabar atau BDD lebih unggul.</p>
  <h4>Keterkaitan</h4><p>Memberikan cara kanonik baru untuk verifikasi ekuivalensi selain tabel (Buku 05) dan hukum (Buku 06). Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $\Sigma m$ dua rumus tanpa menyertakan variabel yang tampak tidak muncul di salah satu rumus.</p>
  </details>

  <details>
  <summary><h3>F. Operasi Boolean langsung pada himpunan indeks minterm</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa operasi AND, OR, dan NOT antar fungsi Boolean berubah menjadi irisan, gabungan, dan komplemen himpunan indeks $\Sigma m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hasil $f \land g$, $f \lor g$, $\neg f$, dan $f \oplus g$ langsung dari daftar indeks mintermnya.</p>
  <h4>Poin bahasan</h4><p>Aturan himpunan indeks pada semesta $U = \{0, 1, \dots, 2^n-1\}$: $I_{f \lor g} = I_f \cup I_g$; $I_{f \land g} = I_f \cap I_g$; $I_{\neg f} = U \setminus I_f$; $I_{f \oplus g} = I_f \triangle I_g$.</p>
  <h4>Definisi &amp; notasi</h4><p>Isomorfisme aljabar Boolean antara fungsi $n$ variabel dan himpunan bagian dari $\{0, 1, \dots, 2^n-1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah operasi logika menjadi operasi himpunan pada daftar indeks: gabungan untuk OR, irisan untuk AND, komplemen terhadap $U$ untuk NOT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n = 3$ ($U = \{0,\dots,7\}$), jika $f = \Sigma m(1, 2, 5, 7)$ dan $g = \Sigma m(2, 3, 5, 6)$, maka $f \land g = \Sigma m(2, 5)$, $f \lor g = \Sigma m(1, 2, 3, 5, 6, 7)$, dan $\neg f = \Sigma m(0, 3, 4, 6)$. Latihan: Dengan $f, g$ di atas, tentukan notasi $\Sigma m$ dari $f \oplus g$ dan $f \to g$. Kunci: $f \oplus g = \Sigma m(1, 3, 6, 7)$; $f \to g = (\neg f) \lor g = \Sigma m(0, 2, 3, 4, 5, 6)$.</p>
  <h4>Batas Cakupan</h4><p>Hubungan komplemen minterm dengan indeks maxterm ($\Pi M$) dibahas langsung pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani PDNF menuju Teori Himpunan dan persiapan notasi Peta Karnaugh (Bab 12–13). Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa komplemen indeks $\neg f$ diambil terhadap $U = \{0, \dots, 2^n-1\}$, bukan terhadap $I_f \cup I_g$.</p>
  </details>

</details>
<details>
<summary><h2>Bab 7: Maxterm dan Bentuk Normal Konjungtif Utama (PCNF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pasangan dual dari minterm dan PDNF, yaitu maxterm dan Bentuk Normal Konjungtif Utama (<em>Principal Conjunctive Normal Form</em> / PCNF atau <em>canonical POS</em>), beserta hukum komplemen $\overline{m_k} = M_k$ dan konversi instan $\Sigma m \leftrightarrow \Pi M$, mengacu pada Rosen (2019) dan Roth &amp; Kinney (2014).</p>
  <details>
  <summary><h3>A. Definisi maxterm pada ruang n variabel</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan klausa disjungtif lengkap yang memuat tepat satu literal untuk setiap variabel dan bernilai $0$ pada tepat satu valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun maxterm $M_k$ untuk indeks biner $k$ tertentu pada $n$ variabel.</p>
  <h4>Poin bahasan</h4><p>Syarat maxterm: tepat $n$ literal berbeda terhubung oleh $\lor$; aturan biner maxterm (berkebalikan dengan minterm): bit $0 \to x_i$, bit $1 \to \bar{x}_i$; total maxterm ada $2^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Maxterm $M_k$ adalah klausa lengkap yang bernilai $0$ hanya pada baris biner ke-$k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis indeks $k$ dalam biner $n$ bit untuk urutan $(x_1, \dots, x_n)$: bit $0$ ditulis sebagai variabel positif $x_i$, bit $1$ ditulis sebagai negasi $\bar{x}_i$, lalu gabungkan dengan $\lor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n = 3$ variabel $(x, y, z)$, indeks $k = 5 = (101)_2$ memberi maxterm $M_5 = \bar{x} \lor y \lor \bar{z}$, yang bernilai $0$ hanya saat $(x,y,z) = (1,0,1)$. Latihan: Tuliskan maxterm $M_1$ dan $M_6$ untuk urutan variabel $(p, q, r)$. Kunci: $M_1 = (001)_2 = p \lor q \lor \neg r$; $M_6 = (110)_2 = \neg p \lor \neg q \lor r$.</p>
  <h4>Batas Cakupan</h4><p>Definisi minterm sudah dituntaskan pada Bab 6.A.</p>
  <h4>Keterkaitan</h4><p>Pasangan dual dari minterm (Bab 6.A) untuk menyusun representasi kanonik CNF. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan minterm ($1 \to x_i, 0 \to \bar{x}_i$) saat menulis maxterm sehingga indeksnya terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan dualitas dan komplemen antara minterm dan maxterm</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas fundamental $\neg m_k \equiv M_k$ dan $\neg M_k \equiv m_k$ melalui hukum De Morgan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah minterm ke maxterm berindeks sama (dan sebaliknya) secara langsung dengan negasi De Morgan.</p>
  <h4>Poin bahasan</h4><p>Penurunan De Morgan: $\overline{m_k} = M_k$ dan $\overline{M_k} = m_k$; sifat $M_i \lor M_j \equiv \top$ untuk $i \neq j$ dan $\bigwedge_{k=0}^{2^n-1} M_k \equiv \bot$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas komplemen berindeks sama: $M_k = \neg m_k$ dan $m_k = \neg M_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menegasi minterm $m_k$, cukup ubah tanda $\land$ menjadi $\lor$ dan komplemenkan setiap literal; hasilnya tepat maxterm $M_k$ dengan indeks $k$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $(x,y,z)$, $m_3 = \bar{x}yz \implies \neg m_3 = x \lor \bar{y} \lor \bar{z} = M_3$. Uji pada $(0,1,1)$: $m_3 = 1$ dan $M_3 = 0$. Latihan: Tentukan negasi dari $M_4$ pada ruang $(p, q, r)$ dan nyatakan dalam indeks minterm. Kunci: $M_4 = \neg p \lor q \lor r$, sehingga $\neg M_4 = p \land \neg q \land \neg r = m_4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian umum hukum De Morgan dari Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konversi langsung $\Sigma m \leftrightarrow \Pi M$ pada Subbab 7.D. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira komplemen dari $m_k$ adalah $m_{2^n - 1 - k}$ (yang merupakan pencerminan bit, bukan komplemen logika).</p>
  </details>

  <details>
  <summary><h3>C. Membentuk PCNF dari tabel kebenaran dan notasi Pi M</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan PCNF secara lengkap dan ringkas menggunakan notasi produk indeks $\Pi M(\dots)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan tabel kebenaran ke PCNF dan notasi $\Pi M$ secara tepat.</p>
  <h4>Poin bahasan</h4><p>Notasi standar $f(x, y, z) = \Pi M(j_1, j_2, \dots, j_r)$; kasus khusus tautologi ($f \equiv \top$ tidak punya maxterm, ditulis $\Pi M() = 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan maxterm aktif $I_0 = \{k \mid f(k) = 0\}$; bentuk kanonik $f = \bigwedge_{k \in I_0} M_k = \Pi M(I_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai semua baris dengan keluaran $0$. 2) Urutkan indeks baris secara menaik. 3) Tulis sebagai $\Pi M(\dots)$ dan jabarkan setiap $M_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi XOR dua variabel $p \oplus q$ bernilai $0$ pada $(0,0)$ dan $(1,1)$, sehingga PCNF-nya adalah $\Pi M(0, 3) = (p \lor q) \land (\neg p \lor \neg q)$. Latihan: Tuliskan PCNF dan notasi $\Pi M$ untuk fungsi $f(a, b, c) = 0$ hanya pada baris $(0,0,0), (0,1,1), (1,1,0)$. Kunci: $\Pi M(0, 3, 6) = (a \lor b \lor c) \land (a \lor \neg b \lor \neg c) \land (\neg a \lor \neg b \lor c)$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tabel kebenaran berhingga $n \le 4$ untuk pengerjaan manual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi PDNF $\Sigma m$ Bab 6.C dengan bentuk kanonik dualnya. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil baris beroutput $1$ saat menulis indeks $\Pi M$.</p>
  </details>

  <details>
  <summary><h3>D. Konversi instan antara notasi Sigma m dan Pi M</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan partisi semesta indeks $\{0, \dots, 2^n - 1\} = I_1 \sqcup I_0$ untuk berpindah antarbentuk kanonik dalam hitungan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah fungsi dari notasi $\Sigma m$ ke $\Pi M$ (dan sebaliknya) serta menemukan komplemen $\neg f$ dalam kedua notasi.</p>
  <h4>Poin bahasan</h4><p>Aturan partisi: jika $f = \Sigma m(I_1)$, maka $f = \Pi M(U \setminus I_1)$; sementara $\neg f = \Sigma m(U \setminus I_1) = \Pi M(I_1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Semesta indeks $U = \{0, 1, \dots, 2^n - 1\}$; pasangan komplemen $I_0 = U \setminus I_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan nilai $n$ (jumlah variabel). 2) Bentuk daftar semua indeks $0 \dots 2^n - 1$. 3) Ambil semua indeks yang tidak tercantum di $\Sigma m$ untuk membentuk $\Pi M$ (dan sebaliknya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n = 3$ ($U = \{0,\dots,7\}$), jika $f = \Sigma m(0, 2, 5, 7)$, maka $f = \Pi M(1, 3, 4, 6)$, dan komplemennya $\neg f = \Sigma m(1, 3, 4, 6) = \Pi M(0, 2, 5, 7)$. Latihan: Diketahui $g(w, x, y, z) = \Pi M(0, 2, 4, 6, 8, 10, 12, 14)$. Nyatakan $g$ dalam $\Sigma m$ dan sederhanakan artinya. Kunci: $g = \Sigma m(1, 3, 5, 7, 9, 11, 13, 15)$, yang berarti $g \equiv z$ (semua indeks ganjil).</p>
  <h4>Batas Cakupan</h4><p>Wajib mengetahui $n$ secara eksplisit; indeks $\Sigma m(1, 2)$ bermakna berbeda pada $n=2$ versus $n=3$.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teorema komplemen indeks dari Bab 6.F dan dualitas Bab 7.B. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $n = 3$ ketika soal sebenarnya mendefinisikan fungsi $4$ variabel ($U = \{0, \dots, 15\}$).</p>
  </details>

  <details>
  <summary><h3>E. Ekspansi aljabar CNF menjadi PCNF (melengkapi variabel hilang)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah CNF yang klausanya belum lengkap menjadi PCNF dengan menyisipkan $(v \land \bar{v})$ di dalam klausa lalu mendistribusikan $\lor$ ke $\land$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperluas sembarang CNF ke bentuk PCNF murni secara aljabar tanpa membuat tabel kebenaran penuh.</p>
  <h4>Poin bahasan</h4><p>Identitas penyisipan: $C \equiv C \lor (v \land \bar{v}) \equiv (C \lor v) \land (C \lor \bar{v})$; eliminasi maxterm duplikat (hukum idempoten).</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel hilang pada klausa $C$: $V_{\text{hilang}} = \{v_1, \dots, v_n\} \setminus \text{var}(C)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap klausa $C$, disjungsi dengan $(v \land \bar{v})$ bagi tiap variabel $v$ yang hilang, pecah menjadi dua klausa per variabel, buang maxterm kembar, lalu urutkan indeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $(p, q, r)$, perluas $f = (p \lor \neg q) \land r$ ke PCNF. Klausa $(p \lor \neg q)$ kekurangan $r \implies (p \lor \neg q \lor r) \land (p \lor \neg q \lor \neg r) = M_2 \land M_3$. Klausa $r$ kekurangan $p, q \implies M_0 \land M_2 \land M_4 \land M_6$. Gabungan unik: $\Pi M(0, 2, 3, 4, 6)$. Latihan: Perluas $g(a, b, c) = (a \lor b) \land (\neg b \lor c)$ ke notasi $\Pi M$. Kunci: $(a \lor b)$ memberi $M_0, M_1$; $(\neg b \lor c)$ memberi $M_2, M_6$; gabungan unik adalah $\Pi M(0, 1, 2, 6)$.</p>
  <h4>Batas Cakupan</h4><p>Metode aljabar ini menjadi pasangan dual ekspansi PDNF pada Bab 6.D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan CNF umum Bab 4 dengan representasi kanonik PCNF. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan $(v \lor \bar{v})$ di dalam klausa sehingga klausa langsung berubah menjadi tautologi $\top$.</p>
  </details>

  <details>
  <summary><h3>F. Teorema ketunggalan PCNF dan pemilihan bentuk kanonik optimal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keunikan PCNF dan menyusun pedoman memilih PDNF vs PCNF berdasarkan rasio jumlah baris $1$ terhadap $0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi kanonik terpendek (PDNF atau PCNF) dan membuktikan ekuivalensi dua rumus lewat PCNF.</p>
  <h4>Poin bahasan</h4><p>Teorema ketunggalan: $f \equiv g \iff \text{PCNF}(f) = \text{PCNF}(g)$; kriteria pemilihan: gunakan PDNF jika $|I_1| \le 2^{n-1}$, gunakan PCNF jika $|I_0| < 2^{n-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah suku PDNF $= |I_1|$; jumlah klausa PCNF $= |I_0|$; selalu berlaku $|I_1| + |I_0| = 2^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $|I_1|$ dan $|I_0|$ dari tabel atau notasi indeks, lalu pilih bentuk yang memuat jumlah suku/klausa lebih sedikit untuk efisiensi penulisan dan rangkaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi $f(a,b,c,d)$ memiliki $13$ baris bernilai $1$ dan $3$ baris bernilai $0$, yaitu $I_0 = \{2, 7, 14\}$. PCNF hanya butuh $3$ maxterm ($\Pi M(2, 7, 14)$), jauh lebih ringkas daripada PDNF yang butuh $13$ minterm. Latihan: Tentukan apakah lebih ringkas PDNF atau PCNF bagi fungsi $4$ variabel yang bernilai $1$ hanya pada baris $0, 5, 10, 15$, dan sebutkan jumlah sukunya. Kunci: PDNF lebih ringkas karena hanya membutuhkan $4$ minterm dibanding PCNF yang membutuhkan $12$ maxterm.</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan bentuk normal kanonik sebelum masuk ke teori fungsi Boolean abstrak di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan perbandingan DNF vs CNF (Bab 4.E) pada ranah bentuk kanonik utama. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan PDNF untuk fungsi seperti OR $4$ variabel ($15$ minterm) padahal PCNF-nya hanya $1$ maxterm ($M_0$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Fungsi Boolean dan Ruang Kemungkinan 2^(2^n)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat sudut pandang dari rumus logika menuju objek matematis abstrak yaitu <em>fungsi Boolean</em> $f: \{0, 1\}^n \to \{0, 1\}$. Penekanan diberikan pada struktur domain-kodomain biner, penghitungan eksak jumlah fungsi $2^{2^n}$, katalog lengkap 16 fungsi dua variabel, serta kelas fungsi khusus (monoton, self-dual, dan linear).</p>
  <details>
  <summary><h3>A. Definisi fungsi Boolean, variabel, dan kesamaan ekstensional</h3></summary>
  <p><strong>Catatan:</strong> Membedakan antara ekspresi/rumus Boolean (sintaksis) dan fungsi Boolean (pemetaan nilai masukan ke keluaran biner).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan fungsi Boolean $n$ variabel dan menentukan kapan dua ekspresi berbeda menyatakan fungsi yang sama.</p>
  <h4>Poin bahasan</h4><p>Domain $B^n = \{0, 1\}^n$, kodomain $B = \{0, 1\}$; kesamaan ekstensional: $f = g \iff \forall x \in B^n, f(x) = g(x)$; banyak ekspresi berbeda dapat merepresentasikan fungsi yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Boolean ber-aritas $n$: $f: \{0, 1\}^n \to \{0, 1\}$; derajat (<em>degree</em>) atau jumlah variabel $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua ekspresi pada seluruh titik domain $\{0, 1\}^n$ (atau bandingkan bentuk kanonik PDNF/PCNF-nya). Jika seluruh nilai keluaran sama, keduanya adalah fungsi Boolean yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekspresi $E_1 = x(y \lor z)$ dan $E_2 = xy \lor xz$ berbeda secara sintaktis tetapi merepresentasikan satu fungsi Boolean 3 variabel yang sama, yaitu $\Sigma m(5, 6, 7)$. Latihan: Evaluasi fungsi $f(x, y, z) = \bar{x}y \lor z$ pada $(1, 0, 1)$ dan $(1, 1, 0)$. Kunci: $f(1,0,1) = 0 \lor 1 = 1$; $f(1,1,0) = 0 \lor 0 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Aksioma aljabar Boolean abstrak umum di luar $\{0, 1\}$ tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani logika proposisional Buku 01–07 menuju aplikasi rangkaian digital Bab 15–16. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua rumus yang susunan simbolnya berbeda pasti menghasilkan fungsi Boolean yang berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung jumlah fungsi Boolean n variabel: 2^(2^n)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan perkalian kombinatorika untuk menunjukkan ledakan ganda eksponensial jumlah fungsi Boolean terhadap $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak fungsi Boolean berbeda untuk nilai $n$ tertentu dan membedakannya dari jumlah baris tabel ($2^n$).</p>
  <h4>Poin bahasan</h4><p>Baris tabel untuk $n$ variabel ada $2^n$; tiap baris punya $2$ pilihan keluaran ($0$ atau $1$); total fungsi berbeda $= 2^{2^n}$; nilai untuk $n=0$ ($2$), $n=1$ ($4$), $n=2$ ($16$), $n=3$ ($256$), $n=4$ ($65.536$).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak fungsi Boolean ber-aritas $n$: $|F_n| = 2^{2^n}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung terlebih dahulu banyak baris domain $R = 2^n$, lalu hitung banyak kemungkinan kolom keluaran $2^R = 2^{2^n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n = 3$ variabel, ada $2^3 = 8$ baris tabel kebenaran, sehingga terdapat $2^8 = 256$ fungsi Boolean berbeda. Latihan: Berapa banyak fungsi Boolean berbeda untuk $n = 4$ variabel, dan berapa banyak di antaranya yang bernilai $1$ tepat pada satu baris (minterm)? Kunci: Total $2^{16} = 65.536$ fungsi; yang bernilai $1$ tepat pada satu baris berjumlah $16$ fungsi (tepat banyak minterm).</p>
  <h4>Batas Cakupan</h4><p>Untuk $n = 5$ ($2^{32} \approx 4{,}29 \times 10^9$), penghitungan manual katalog fungsi sudah tidak relevan.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks skala mengapa teknik minimasi (Bab 11–14) sangat dibutuhkan. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus $2^{2^n}$ menjadi $(2^2)^n = 4^n$ sehingga salah mendapat $16$ (bukan $256$) untuk $n = 3$.</p>
  </details>

  <details>
  <summary><h3>C. Katalog lengkap 16 fungsi Boolean dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh $2^{2^2} = 16$ fungsi biner $f(x, y)$ ke dalam nama logis dan simbol gerbangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi ke-16 fungsi Boolean dua variabel beserta sifat ketergantungannya pada masukan.</p>
  <h4>Poin bahasan</h4><p>Konstanta ($0, 1$); proyeksi dan negasinya ($x, y, \bar{x}, \bar{y}$); operasi dasar ($x \land y$, $x \lor y$, $\text{NAND}$, $\text{NOR}$); implikasi dan konversnya ($x \to y, y \to x$) beserta negasinya (inhibisi); XOR dan XNOR/biimplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi vektor kebenaran 4 bit $(f(0,0), f(0,1), f(1,0), f(1,1))$ untuk mengkodekan setiap fungsi $f_0 \dots f_{15}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan baris $(0,0), (0,1), (1,0), (1,1)$ lalu baca 4 bit keluaran sebagai bilangan biner: misalnya $0001 = \text{AND}$, $0111 = \text{OR}$, $0110 = \text{XOR}$, $1001 = \text{XNOR}$, $1110 = \text{NAND}$, $1000 = \text{NOR}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi dengan vektor keluaran $(1, 1, 0, 1)$ bernilai $0$ hanya pada $(1, 0)$, sehingga merupakan implikasi $x \to y$ ($\bar{x} \lor y$). Latihan: Identifikasi nama dan rumus sederhana untuk fungsi dua variabel bervektor keluaran $(0, 1, 0, 0)$ dan $(1, 0, 0, 0)$. Kunci: $(0,1,0,0) = \bar{x} \land y$ (inhibisi); $(1,0,0,0) = \overline{x \lor y}$ (NOR).</p>
  <h4>Batas Cakupan</h4><p>Sifat universal NAND dan NOR dalam katalog ini dibahas mendalam pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh penghubung biner Buku 03–04 ke dalam satu peta utuh. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya ada 4–6 fungsi Boolean dua variabel (AND, OR, IMPL, BIIMPL) karena mengabaikan konstanta, proyeksi, NAND, NOR, dan inhibisi.</p>
  </details>

  <details>
  <summary><h3>D. Komplemen, jumlah (OR), dan hasil kali (AND) fungsi Boolean</h3></summary>
  <p><strong>Catatan:</strong> Memperlakukan fungsi-fungsi Boolean sebagai elemen aljabar yang dapat dijumlahkan, dikalikan, dan dikomplemenkan secara titik demi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi baru hasil $\bar{f}$, $f + g$, dan $f \cdot g$ dari rumus maupun vektor tabel kebenaran.</p>
  <h4>Poin bahasan</h4><p>Definisi titik demi titik: $\bar{f}(v) = \overline{f(v)}$; $(f+g)(v) = \max(f(v), g(v))$; $(f \cdot g)(v) = \min(f(v), g(v))$; aksioma aljabar Boolean pada himpunan $F_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi teknik digital: penjumlahan $+$ untuk OR ($\lor$), perkalian $\cdot$ atau tanpa tanda untuk AND ($\land$), dan garis atas $\bar{f}$ atau $f'$ untuk NOT ($\neg$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan operasi pada setiap posisi bit vektor kebenaran secara sejajar (bitwise) tanpa memengaruhi posisi bit lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f = (1, 0, 1, 0)$ dan $g = (1, 1, 0, 0)$, diperoleh $f \cdot g = (1, 0, 0, 0)$, $f + g = (1, 1, 1, 0)$, dan $\bar{f} = (0, 1, 0, 1)$. Latihan: Jika $f = \bar{x}y$ dan $g = x + \bar{y}$ pada $n=2$, hitung vektor kebenaran $f \cdot g$ dan $f + g$. Kunci: $f = (0,1,0,0)$, $g = (1,0,1,1)$; maka $f \cdot g = (0,0,0,0) = 0$ dan $f + g = (1,1,1,1) = 1$.</p>
  <h4>Batas Cakupan</h4><p>Operasi aljabar ini dipakai langsung pada penyederhanaan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan notasi logika ($\land, \lor, \neg$) dengan notasi teknik elektro ($+, \cdot, '$). Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan bit sebagai penjumlahan aritmatika biner ($1 + 1 = 10_2$) padahal penjumlahan Boolean memenuhi $1 + 1 = 1$.</p>
  </details>

  <details>
  <summary><h3>E. Kelas khusus fungsi Boolean: self-dual, monoton, dan afin</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sekilas tiga kelas fungsional penting yang mendasari Teorema Post tentang kelengkapan fungsional (Bab 10).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu fungsi Boolean sederhana bersifat self-dual atau mempertahankan konstanta $0/1$.</p>
  <h4>Poin bahasan</h4><p>Fungsi mempertahankan $0$ ($f(0,\dots,0)=0$); mempertahankan $1$ ($f(1,\dots,1)=1$); self-dual ($f(\bar{x}_1,\dots,\bar{x}_n) = \overline{f(x_1,\dots,x_n)}$); fungsi monoton (menaikkan input dari $0$ ke $1$ tak pernah menurunkan output).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi self-dual: bit keluaran baris $k$ dan baris $(2^n - 1 - k)$ selalu berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji self-dual dengan memasangkan baris simetris dari atas dan bawah tabel kebenaran: $(k, 2^n - 1 - k)$; pastikan nilainya selalu berbeda ($0$ vs $1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi mayoritas 3 variabel $M(x,y,z) = \Sigma m(3,5,6,7)$ bersifat self-dual karena pasangan $(0,7) \to (0,1)$, $(1,6) \to (0,1)$, $(2,5) \to (0,1)$, $(3,4) \to (1,0)$ seluruhnya berlawanan. Latihan: Uji apakah $f(x, y) = \bar{x}$ dan $g(x, y) = x \land y$ bersifat self-dual. Kunci: $f(x,y) = \bar{x}$ self-dual karena pasangan $(0,3) \to (1,0)$ dan $(1,2) \to (1,0)$; $g(x,y) = x \land y$ tidak self-dual karena pasangan $(1,2) \to (0,0)$ bernilai sama.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh Teorema Post berada di luar cakupan buku pengantar ini; hanya sifat intinya yang dimanfaatkan di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman mengapa himpunan seperti $\{\land, \lor\}$ saja tidak lengkap secara fungsional (Bab 10). Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi mempertahankan $0$ otomatis mempertahankan $1$, padahal fungsi konstan $0$ hanya mempertahankan $0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Menyusun Fungsi Boolean dari Tabel dan Notasi Sigma-Pi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah keterampilan sintesis: mengubah spesifikasi verbal atau tabel kebenaran dunia nyata menjadi fungsi Boolean yang lengkap dalam notasi $\Sigma m$ maupun $\Pi M$, termasuk menangani variabel masukan tak terpakai dan urutan bit biner yang berbeda.</p>
  <details>
  <summary><h3>A. Menetapkan urutan variabel (MSB ke LSB) dan konvensi biner</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pentingnya konsistensi urutan variabel agar indeks minterm dan maxterm tidak tertukar antar perancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung indeks biner suatu baris dengan tepat untuk sembarang urutan variabel yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Konvensi <em>Most Significant Bit</em> (MSB) di kiri ke <em>Least Significant Bit</em> (LSB) di kanan; dampak menukar urutan variabel $(A, B, C)$ menjadi $(C, B, A)$ terhadap daftar indeks $\Sigma m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot biner posisi: untuk $(x_{n-1}, \dots, x_1, x_0)$, indeks $k = \sum_{i=0}^{n-1} x_i 2^i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan header tabel sesuai urutan variabel pada notasi $f(x_{n-1}, \dots, x_0)$. Evaluasi nilai desimal baris dengan menjumlahkan bobot $2^i$ bagi bit yang bernilai $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B, C)$, baris $A=1, B=0, C=0$ berindeks $(100)_2 = 4$. Jika urutan diubah menjadi $f(C, B, A)$, titik yang sama terbaca $(001)_2 = 1$. Latihan: Diketahui $f(x, y, z) = \Sigma m(1, 4, 6)$. Tentukan indeks $\Sigma m$ jika urutan variabel diubah menjadi $g(z, y, x)$. Kunci: Pembalikan bit 3-digit: $001 \to 100 (4)$, $100 \to 001 (1)$, $110 \to 011 (3)$; jadi $g(z, y, x) = \Sigma m(1, 3, 4)$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada urutan biner standar menaik ($0$ sampai $2^n - 1$); urutan kode Gray dibahas saat masuk Peta Karnaugh Bab 12–13.</p>
  <h4>Keterkaitan</h4><p>Memperkokoh ketelitian penggunaan notasi $\Sigma m$ dan $\Pi M$ dari Bab 6–7. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan variabel antara header soal dan rumus tanpa menyesuaikan pembalikan indeks biner.</p>
  </details>

  <details>
  <summary><h3>B. Menerjemahkan spesifikasi kondisi verbal menjadi tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur penerjemahan kalimat aturan (seperti syarat alarm, lampu, atau hak suara) menjadi fungsi Boolean biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan variabel biner $0/1$ dengan makna jelas lalu mengisi seluruh $2^n$ baris tabel kebenaran sesuai spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Pendefinisian arti nilai $1$ (aktif/menyala/terpenuhi) dan $0$ (nonaktif/mati/tidak terpenuhi); penerjemahan kata kunci 'dan', 'atau', 'kecuali', 'tepat satu', 'minimal dua'.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan variabel keputusan $A, B, C \in \{0, 1\}$ menuju fungsi keluaran $Y(A, B, C) \in \{0, 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan arti logis $1$ dan $0$ untuk tiap variabel masukan dan keluaran. 2) Buat tabel semua $2^n$ kombinasi. 3) Isi kolom keluaran $Y$ per baris berdasarkan kalimat syarat. 4) Ekstrak $\Sigma m$ atau $\Pi M$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem suara mayoritas 3 juri $(J_1, J_2, J_3)$ menyetujui ($Y=1$) jika dan hanya jika minimal dua juri memilih setuju ($1$). Hasil tabel memberi $Y = \Sigma m(3, 5, 6, 7) = \Pi M(0, 1, 2, 4)$. Latihan: Buat notasi $\Sigma m$ dan $\Pi M$ untuk detektor bilangan ganjil yang menerima input 3-bit $(A, B, C)$ dan bernilai $1$ bila nilai desimal input ganjil dan lebih dari $2$. Kunci: Indeks yang memenuhi adalah $3, 5, 7$, sehingga $\Sigma m(3, 5, 7)$ dan $\Pi M(0, 1, 2, 4, 6)$.</p>
  <h4>Batas Cakupan</h4><p>Kajian kasus multi-perangkat (lampu otomatis dan kunci kombinasi) diperdalam pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan awal dari masalah nyata menuju perancangan rangkaian Bab 15–16. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Tidak mendefinisikan secara eksplisit arti $1$ dan $0$ untuk masukan aktif-rendah (<em>active-low</em>) sehingga logika terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Sintesis fungsi aritmatika kecil: half-adder dan komparator 1-bit</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan penyusunan fungsi Boolean dari tabel pada blok aritmatika digital nyata yang ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan fungsi Boolean Sum ($S$) dan Carry ($C$) pada <em>half-adder</em> serta keluaran komparator 1-bit ($A>B$, $A=B$, $A<B$).</p>
  <h4>Poin bahasan</h4><p>Rangkaian penjumlah setengah (<em>half-adder</em>): $S = A \oplus B = \Sigma m(1, 2)$ dan $C = A \cdot B = \Sigma m(3)$; komparator 1-bit: $G = A\bar{B} = \Sigma m(2)$, $E = \overline{A \oplus B} = \Sigma m(0, 3)$, $L = \bar{A}B = \Sigma m(1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi multi-keluaran (satu set input menghasilkan lebih dari satu kolom output).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun satu tabel kebenaran bersama dengan beberapa kolom keluaran; tulis $\Sigma m$ atau $\Pi M$ untuk setiap kolom secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada <em>half-adder</em>, input $(1,1)$ menghasilkan $1+1 = 10_2$, sehingga $S = 0$ dan $C = 1$. Maka $S(A, B) = \Sigma m(1, 2)$ dan $C(A, B) = \Sigma m(3)$. Latihan: Tuliskan notasi $\Sigma m$ untuk bit Sum ($S$) pada <em>full-adder</em> 3 input $(A, B, C_{\text{in}})$ di mana $S = 1$ bila jumlah bit bernilai $1$ ganjil. Kunci: $S(A, B, C_{\text{in}}) = \Sigma m(1, 2, 4, 7)$ (fungsi paritas ganjil / XOR 3 input).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan fungsi Boolean; implementasi fisik transistor dan gerbang multi-bit dipelajari di Arsitektur Komputer.</p>
  <h4>Keterkaitan</h4><p>Contoh konkret multi-keluaran yang nanti direalisasikan dengan gerbang logika pada Bab 15–16. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kolom Sum dan Carry ke dalam satu daftar indeks $\Sigma m$.</p>
  </details>

  <details>
  <summary><h3>D. Menangani variabel semu (dummy variable) dan fungsi independen</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi ketika keluaran fungsi ternyata tidak bergantung pada salah satu variabel masukannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi variabel semu dari daftar indeks $\Sigma m$ dan menyederhanakan aritas fungsi.</p>
  <h4>Poin bahasan</h4><p>Uji ketidaktergantungan terhadap variabel $x_i$: fungsi $f$ tidak bergantung pada $x_i$ jika untuk setiap valuasi, menukar nilai $x_i$ dari $0$ ke $1$ tidak mengubah keluaran $f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan indeks berpasangan pada bit $x_i$ (berbeda tepat $2^i$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk variabel paling kanan (LSB, bobot $1$): $f$ bebas dari $x_0$ jika setiap indeks genap $2k$ dan ganjil $2k+1$ selalu muncul atau absen berpasangan. Untuk MSB (bobot $2^{n-1}$): paruh atas dan paruh bawah tabel identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi $f(A, B, C) = \Sigma m(0, 1, 4, 5)$ memuat pasangan $(0,1)$ dan $(4,5)$, sehingga bebas dari $C$. Selanjutnya paruh bawah $(0,1)$ identik dengan paruh atas $(4,5)$, sehingga bebas dari $A$. Jadi $f(A, B, C) \equiv \bar{B}$. Latihan: Periksa variabel semu pada $g(A, B, C) = \Sigma m(2, 3, 6, 7)$. Kunci: Bebas dari $A$ dan $C$; $g(A, B, C) \equiv B$.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan variabel semu secara visual sangat mudah dilakukan di Peta Karnaugh (Bab 12–13).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju pengelompokan sel pada Peta Karnaugh Bab 12. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira variabel yang hadir di daftar indeks pasti memengaruhi keluaran padahal muncul berpasangan simetris.</p>
  </details>

  <details>
  <summary><h3>E. Latihan terpadu sintesis dan konversi representasi tabel</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh alur Bab 6–9: tabel $\to$ $\Sigma m$ $\to$ $\Pi M$ $\to$ evaluasi titik uji $\to$ deteksi variabel semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu berpindah secara lancar antara spesifikasi bahasa, tabel kebenaran, $\Sigma m$, $\Pi M$, dan ekspresi Boolean ringkas.</p>
  <h4>Poin bahasan</h4><p>Alur verifikasi 4 arah: spesifikasi verbal, tabel kebenaran, ekspansi PDNF, dan ekspansi PCNF harus sepakat di semua $2^n$ baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi representasi ganda: $|I_1| + |I_0| = 2^n$ dan $I_1 \cap I_0 = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menyusun $\Sigma m$ dan $\Pi M$, hitung jumlah indeks keduanya dan pastikan sama dengan $2^n$ tanpa irisan, lalu uji minimal 2 baris terhadap kalimat spesifikasi asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Detektor bilangan prima 3-bit $(A, B, C)$ bernilai $1$ untuk indeks $\{2, 3, 5, 7\}$. Maka $f = \Sigma m(2, 3, 5, 7)$ dan $f = \Pi M(0, 1, 4, 6)$. Uji jumlah: $4 + 4 = 8 = 2^3$. Uji $5 = (101)_2$: prima, masuk $\Sigma m$, tidak ada di $\Pi M$. Latihan: Untuk detektor kelipatan $3$ pada input 3-bit $(A, B, C)$ (termasuk $0$? Tetapkan: hanya $\{3, 6\}$), tuliskan $\Sigma m$, $\Pi M$, dan ekspansi PDNF-nya. Kunci: $\Sigma m(3, 6) = (\bar{A}BC) \lor (AB\bar{C})$; $\Pi M(0, 1, 2, 4, 5, 7)$.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok dasar representasi kanonik sebelum memasuki kelengkapan fungsional (Bab 10) dan minimasi (Bab 11–14).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh teknik Bab 6–9 menjadi bekal kuat untuk Bab 10–18. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek syarat $0$ (apakah dianggap kelipatan $3$ atau tidak) sebelum menulis baris tabel.</p>
  </details>

</details>
<details>
<summary><h2>Bab 10: Kelengkapan Fungsional dan Operator Universal NAND/NOR</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep kelengkapan fungsional (<em>functional completeness</em>): himpunan penghubung logis mana saja yang sanggup mengekspresikan <strong>seluruh</strong> $2^{2^n}$ fungsi Boolean. Fokus utama adalah pembuktian bahwa $\{\neg, \land, \lor\}$, $\{\neg, \land\}$, $\{\neg, \lor\}$, serta operator tunggal NAND ($\uparrow$) dan NOR ($\downarrow$) bersifat lengkap secara fungsional.</p>
  <details>
  <summary><h3>A. Definisi kelengkapan fungsional dan teorema dasar PDNF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keberadaan PDNF bagi setiap fungsi Boolean langsung membuktikan $\{\neg, \land, \lor\}$ lengkap secara fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan definisi himpunan operator lengkap secara fungsional dan membuktikan kelengkapan $\{\neg, \land, \lor\}$ menggunakan ekspansi minterm.</p>
  <h4>Poin bahasan</h4><p>Definisi himpunan penghubung <em>functionally complete</em> (memadai secara fungsional); bukti langsung: setiap fungsi $f \not\equiv \bot$ punya PDNF yang hanya memakai $\neg, \land, \lor$, dan $\bot \equiv p \land \neg p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan operator $S$ disebut lengkap secara fungsional jika setiap fungsi Boolean $n$ variabel dapat dibangun hanya dari operator di dalam $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan himpunan $S$ lengkap secara fungsional, cukup tunjukkan bahwa $S$ dapat mensimulasikan himpunan yang sudah terbukti lengkap (misalnya $\neg, \land, \lor$ atau salah satu pasangan $\{\neg, \land\}$ / $\{\neg, \lor\}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan $\{\neg, \to\}$ lengkap secara fungsional karena $p \lor q \equiv (\neg p) \to q$ dan $p \land q \equiv \neg(p \to \neg q)$. Latihan: Tunjukkan bahwa $\{\neg, \land\}$ lengkap secara fungsional dengan menuliskan $p \lor q$ hanya menggunakan $\neg$ dan $\land$. Kunci: Menurut hukum De Morgan, $p \lor q \equiv \neg(\neg p \land \neg q)$.</p>
  <h4>Batas Cakupan</h4><p>Penggolongan penuh lima kelas Post hanya disinggung konseptual pada Subbab 10.E.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan eksistensi PDNF dari Bab 6 sebagai bukti konstruktif kelengkapan fungsional. Sumber: Magnus dkk. (2023), forall x: Calgary; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2–12.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup menunjukkan operator $S$ mampu membentuk fungsi AND dan OR tanpa memeriksa kemampuan membentuk NOT.</p>
  </details>

  <details>
  <summary><h3>B. Operator NAND (Sheffer stroke) sebagai operator universal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa satu gerbang/operator tunggal NAND ($\uparrow$ atau $|$) sanggup membentuk NOT, AND, dan OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan ekspresi Boolean biasa menjadi ekspresi NAND-murni secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Definisi $p \uparrow q \equiv \neg(p \land q)$; simulasi: $\neg p \equiv p \uparrow p$; $p \land q \equiv (p \uparrow q) \uparrow (p \uparrow q)$; $p \lor q \equiv (p \uparrow p) \uparrow (q \uparrow q)$; sifat tak-asosiatif NAND.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol Sheffer stroke $p \mid q$ atau $p \uparrow q$ atau $\overline{pq}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap $\neg x$ dengan $(x \uparrow x)$, setiap $x \land y$ dengan $(x \uparrow y) \uparrow (x \uparrow y)$, dan setiap $x \lor y$ dengan $(x \uparrow x) \uparrow (y \uparrow y)$, lalu hapus pasangan negasi ganda $(A \uparrow A) \uparrow (A \uparrow A) \equiv A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bentuk $p \lor q$ dalam NAND adalah $(p \uparrow p) \uparrow (q \uparrow q)$. Uji pada $(0, 0)$: $(1) \uparrow (1) = 0$; pada $(0, 1)$: $(1) \uparrow (0) = 1$ (valid). Latihan: Ekspresikan implikasi $p \to q$ hanya menggunakan operator NAND. Kunci: $p \to q \equiv \neg p \lor q \equiv p \uparrow (q \uparrow q)$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan fisik gerbang NAND dua level dibahas lebih lanjut pada Bab 16.B.</p>
  <h4>Keterkaitan</h4><p>Menggunakan bukti simulasi dari Subbab 10.A untuk menegaskan universalitas NAND. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan NAND bersifat asosiatif sehingga salah memindahkan tanda kurung pada $(p \uparrow q) \uparrow r$.</p>
  </details>

  <details>
  <summary><h3>C. Operator NOR (Peirce arrow) sebagai operator universal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan universalitas operator tunggal NOR ($\downarrow$) yang menjadi pasangan dual NAND.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah ekspresi logika biasa menjadi ekspresi NOR-murni dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Definisi $p \downarrow q \equiv \neg(p \lor q)$; simulasi: $\neg p \equiv p \downarrow p$; $p \lor q \equiv (p \downarrow q) \downarrow (p \downarrow q)$; $p \land q \equiv (p \downarrow p) \downarrow (q \downarrow q)$; sifat tak-asosiatif NOR.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol Peirce arrow $p \downarrow q$ atau $\overline{p + q}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan substitusi dasar NOT/OR/AND berbasis NOR, lalu sederhanakan setiap negasi ganda $(A \downarrow A) \downarrow (A \downarrow A)$ menjadi $A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekspresi $p \land q$ dalam NOR adalah $(p \downarrow p) \downarrow (q \downarrow q)$. Uji pada $(1,1)$: $0 \downarrow 0 = 1$; pada $(1,0)$: $0 \downarrow 1 = 0$ (valid). Latihan: Ekspresikan $p \to q$ hanya menggunakan operator NOR. Kunci: $p \to q \equiv \neg p \lor q \equiv ((p \downarrow p) \downarrow q) \downarrow ((p \downarrow p) \downarrow q)$.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian gerbang NOR dua level dibahas pada Bab 16.C.</p>
  <h4>Keterkaitan</h4><p>Pasangan dual dari Subbab 10.B untuk perancangan sirkuit CMOS/NOR. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara rumus $p \land q$ dan $p \lor q$ dalam versi NOR.</p>
  </details>

  <details>
  <summary><h3>D. Konversi cepat dua level dari SOP ke NAND-NAND dan POS ke NOR-NOR</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan trik negasi ganda De Morgan untuk langsung mengubah DNF menjadi rangkaian NAND-murni dan CNF menjadi NOR-murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah DNF menjadi ekspresi NAND dua lapis dan CNF menjadi ekspresi NOR dua lapis dalam satu langkah aljabar.</p>
  <h4>Poin bahasan</h4><p>Untuk DNF: $\overline{\overline{AB + CD}} = \overline{\overline{AB} \cdot \overline{CD}}$ (NAND dari NAND); untuk CNF: $\overline{\overline{(A+B)(C+D)}} = \overline{\overline{A+B} + \overline{C+D}}$ (NOR dari NOR).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema negasi ganda De Morgan dua lapis pada struktur SOP dan POS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk SOP $\to$ NAND: tambahkan dua garis negasi di atas seluruh rumus, lalu pecah garis bawah dengan De Morgan sehingga semua operator berubah menjadi NAND. Untuk POS $\to$ NOR: lakukan hal serupa sehingga semua operator berubah menjadi NOR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f = AB + \bar{A}C$ diubah menjadi $\overline{\overline{AB} \cdot \overline{\bar{A}C}} = (A \uparrow B) \uparrow ((A \uparrow A) \uparrow C)$. Latihan: Ubah CNF $g = (A + \bar{B})(C + D)$ menjadi bentuk NOR-NOR. Kunci: $\overline{\overline{A + \bar{B}} + \overline{C + D}} = (A \downarrow (B \downarrow B)) \downarrow (C \downarrow D)$.</p>
  <h4>Batas Cakupan</h4><p>Implementasi skema diagram gerbangnya divisualisasikan pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan DNF/CNF (Bab 3–4) dengan universalitas NAND/NOR (Bab 10.B–C). Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus: mencoba mengubah POS langsung menjadi NAND-NAND tanpa terlebih dahulu mengonversi ke SOP atau menambah inverter.</p>
  </details>

  <details>
  <summary><h3>E. Membuktikan suatu himpunan operator TIDAK lengkap secara fungsional</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik pembuktian ketidaklengkapan menggunakan sifat invarian seperti mempertahankan $0$, mempertahankan $1$, atau monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa $\{\land, \lor\}$, $\{\to, \lor\}$, dan $\{\neg, \leftrightarrow\}$ tidak lengkap secara fungsional.</p>
  <h4>Poin bahasan</h4><p>Invarian penutup: jika semua operator di $S$ mempertahankan $1$ (seperti $\land, \lor, \to$), maka komposisinya tak pernah bisa membentuk $\neg p$ (karena $\neg 1 = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Properti invarian (<em>truth-preserving / falsity-preserving / monotonic / affine</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan satu sifat yang dimiliki oleh seluruh operator dalam $S$ dan tertutup terhadap komposisi, lalu tunjukkan satu fungsi target (biasanya $\neg p$ atau $p \land q$) yang melanggar sifat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Himpunan $\{\land, \lor\}$ tidak lengkap karena semua fungsinya mempertahankan $0$ ($f(0,\dots,0)=0$) dan monoton, sehingga mustahil membentuk $\neg p$ (sebab $\neg 0 = 1$). Latihan: Buktikan bahwa himpunan $\{\to, \top\}$ tidak lengkap secara fungsional. Kunci: Baik $\to$ maupun $\top$ mempertahankan nilai $1$ (saat semua variabel bernilai $1$, hasilnya selalu $1$), sehingga tidak dapat membentuk $\neg p$ atau $\bot$.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh kriteria Post tidak dibahas; hanya tiga invarian dasar yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kelengkapan fungsional menggunakan sifat kelas khusus fungsi Bab 8.E. Sumber: Magnus dkk. (2023), forall x: Calgary; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.2–12.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan tak lengkap hanya bisa dibuktikan dengan mencoba semua kombinasi rumus satu per satu (yang tak mungkin selesai).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Penyederhanaan Ekspresi Boolean Secara Aljabar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum-hukum aljabar Boolean untuk meminimalkan jumlah literal dan jumlah suku pada ekspresi Boolean sebelum masuk ke metode visual Peta Karnaugh. Fokus utama adalah teorema konsensus, penggabungan suku bersebelahan, dan metrik biaya rangkaian.</p>
  <details>
  <summary><h3>A. Metrik biaya rangkaian dan definisi bentuk minimal SOP/POS</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria objektif kapan suatu ekspresi Boolean disebut lebih sederhana atau minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah suku, jumlah literal, dan biaya gerbang (<em>gate-input cost</em>) dari dua ekspresi ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Biaya utama: banyak suku/klausa (gerbang lapis 1) dan total kemunculan literal (masukan gerbang); definisi ekspresi SOP minimal (jumlah suku minimum, lalu literal minimum).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah suku $T$, total literal $L$, estimasi biaya $C = T + L$ (atau total input gerbang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak suku/klausa dan total kemunculan literal (abaikan tanda negasi bila inverter diasumsikan tersedia, atau catat terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan $f_1 = \bar{x}yz + x\bar{y}z + xyz$ ($T=3, L=9$) versus $f_2 = xz + yz$ ($T=2, L=4$). Jelas $f_2$ jauh lebih minimal. Latihan: Hitung jumlah suku dan total literal dari $g = AB + A\bar{B}C + \bar{A}BC + \bar{A}B\bar{C}$, lalu bandingkan dengan $h = AB + AC + \bar{A}B$. Kunci: $g$ memiliki $4$ suku dan $11$ literal; $h$ memiliki $3$ suku dan $6$ literal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada minimasi dua level SOP/POS; optimasi multi-level tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur keberhasilan seluruh teknik penyederhanaan Bab 11–14. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ekspresi paling sedikit variabelnya selalu paling sedikit literalnya tanpa menghitung ulang total kemunculan.</p>
  </details>

  <details>
  <summary><h3>B. Teknik pemfaktoran, komplemen, dan absorpsi berulang</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur penyederhanaan aljabar langsung dengan mencari faktor sekutu agar muncul $x + \bar{x} = 1$ atau $x + xy = x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi Boolean 3–4 variabel menggunakan pemfaktoran dan hukum absorpsi.</p>
  <h4>Poin bahasan</h4><p>Aturan andalan: $AB + A\bar{B} = A$; $A + \bar{A}B = A + B$; $A + AB = A$; $\bar{A} + AB = \bar{A} + B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas penyerapan lanjutan (<em>elimination law</em>): $x + \bar{x}y = x + y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari suku yang hanya beda satu literal komplemen lalu faktorkan. 2) Cari suku yang memuat sub-suku lain lalu serap. 3) Terapkan $x + \bar{x}y = x + y$ pada pasangan literal berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sederhanakan $f = \bar{A}\bar{B}C + \bar{A}BC + A\bar{B}C + ABC$. Faktorkan $C$: $C(\bar{A}(\bar{B}+B) + A(\bar{B}+B)) = C(\bar{A}+A) = C$. Latihan: Sederhanakan $g = x + \bar{x}y + yz$ secara aljabar. Kunci: Gunakan $x + \bar{x}y = x + y \implies x + y + yz$; lalu absorpsi $y + yz = y \implies x + y$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian dasar setiap aksioma yang telah dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi pengelompokan yang nanti divisualisasikan pada Peta Karnaugh Bab 12–13. Sumber: Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.1–12.2; Roth &amp; Kinney (2014), Unit 4.</p>
  <h4>Kesalahan umum</h4><p>Salah menyederhanakan $x + \bar{x}y$ menjadi $y$ alih-alih $x + y$.</p>
  </details>

  <details>
  <summary><h3>C. Teorema konsensus untuk menghapus suku redundan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teorema konsensus $xy + \bar{x}z + yz \equiv xy + \bar{x}z$ sebagai alat ampuh mendeteksi suku tersembunyi yang tidak terlihat oleh absorpsi biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan menghapus suku konsensus redundan pada bentuk SOP maupun klausa konsensus pada POS.</p>
  <h4>Poin bahasan</h4><p>Versi SOP: $xy + \bar{x}z + yz \equiv xy + \bar{x}z$; versi dual POS: $(x+y)(\bar{x}+z)(y+z) \equiv (x+y)(\bar{x}+z)$; bukti via penyisipan $(x + \bar{x})$ pada suku $yz$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku konsensus dari $(x\alpha)$ dan $(\bar{x}\beta)$ adalah produk $(\alpha\beta)$ (bila bebas kontradiksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai pasangan suku yang memiliki satu variabel berlawanan tanda ($x$ dan $\bar{x}$). Bentuk produk sisa literalnya; jika produk itu sudah ada (atau menyerap) suku ketiga, hapus suku ketiga tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f = AB + \bar{A}C + BC$, suku $BC$ adalah konsensus dari $AB$ dan $\bar{A}C$ (lewat variabel $A$), sehingga $BC$ redundan dan $f \equiv AB + \bar{A}C$. Latihan: Hapus suku konsensus redundan dari $g = \bar{x}y + xz + yz + \bar{x}yz$. Kunci: $\bar{x}yz$ terserap oleh $\bar{x}y$; kemudian $yz$ adalah konsensus dari $\bar{x}y$ dan $xz$, sehingga hasil akhir $g = \bar{x}y + xz$.</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan suku konsensus untuk mencegah <em>static hazard</em> pada rangkaian digital berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik penyederhanaan DNF (Bab 3.D) dengan aturan yang tidak tercakup oleh absorpsi sederhana. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Menghapus $AB$ atau $\bar{A}C$ alih-alih suku konsensus $BC$, yang justru mengubah nilai fungsi.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan bentuk POS secara dual</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum penyederhanaan versi dual pada ekspresi <em>Product of Sums</em> (CNF) untuk mengecilkan klausa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi POS tanpa harus terlebih dahulu mengonversinya ke SOP.</p>
  <h4>Poin bahasan</h4><p>Aturan dual: $(A+B)(A+\bar{B}) = A$; $A(\bar{A}+B) = AB$; $A(A+B) = A$; $(A+B)(\bar{A}+C)(B+C) = (A+B)(\bar{A}+C)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip dualitas aljabar Boolean pada manipulasi klausa POS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas dual langsung pada pasangan klausa berdekatan atau pada klausa tunggal yang mengalikan klausa lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sederhanakan $(x + y)(x + \bar{y})(\bar{x} + z)$. Dua klausa pertama menjadi $x$, lalu $x(\bar{x} + z) = xz$. Latihan: Sederhanakan $(A + B)(\bar{A} + C)(B + C)$ menggunakan konsensus dual. Kunci: Klausa $(B + C)$ adalah konsensus dual dan dapat dihapus, menghasilkan $(A + B)(\bar{A} + C)$.</p>
  <h4>Batas Cakupan</h4><p>Alternatif lain yaitu meminimalkan $\bar{f}$ dalam SOP lalu mendemorgankannya dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi manipulasi SOP (Bab 11.B–C) agar pembaca seimbang pada kedua bentuk normal. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Salah menyederhanakan $x(\bar{x} + y)$ menjadi $x + y$ alih-alih $xy$.</p>
  </details>

  <details>
  <summary><h3>E. Batas kelemahan aljabar manual dan kebutuhan metode grafis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterbatasan penyederhanaan aljabar murni: ketiadaan jaminan visual bahwa hasil sudah paling minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan suatu hasil aljabar masih belum minimal dan memahami mengapa Peta Karnaugh dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Sifat heuristik aljabar Boolean manual; contoh ekspresi yang tampak sudah sederhana padahal masih bisa direduksi lewat konsensus tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Implikan prima (<em>prime implicant</em>) sebagai konsep jembatan menuju Bab 12–14.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah hasil aljabar masih memuat dua suku yang dapat menghasilkan konsensus penyerap; jika sulit dipastikan pada $3$–$4$ variabel, pindah ke Peta Karnaugh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ekspresi $f = \bar{A}\bar{B}C + \bar{A}B\bar{C} + AB\bar{C} + ABC$ mudah disederhanakan acak menjadi $\bar{A}\bar{B}C + B\bar{C} + AB$, padahal dengan pengelompokan optimal cukup $\bar{A}\bar{B}C + \bar{A}B\bar{C} + AB$ atau $\bar{A}\bar{B}C + B\bar{C} + AC$ (uji: keduanya $3$ suku $7$ literal — tapi cek $\bar{A}C$! Sebenarnya $ABC$ dan $\bar{A}\bar{B}C$ tidak bertetangga). Latihan: Sederhanakan $h = \bar{x}yz + x\bar{y}\bar{z} + x\bar{y}z + xyz$ lalu hitung jumlah literalnya. Kunci: $h = x\bar{y} + yz$ ($2$ suku, $4$ literal; suku $x\bar{y}z$ dipakai dua kali lewat idempoten).</p>
  <h4>Batas Cakupan</h4><p>Menjadi pengantar langsung menuju Peta Karnaugh dua variabel di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan motivasi transisi dari aljabar (Bab 11) ke metode tabel visual (Bab 12–13). Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 3 &amp; Unit 7; Rosen (2019), Bab 12.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap minterm hanya boleh dipakai satu kali saat memfaktorkan (padahal boleh diduplikasi berkat $A + A = A$).</p>
  </details>

</details>
<details>
<summary><h2>Bab 12: Peta Karnaugh Dua Variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Peta Karnaugh (<em>K-map</em>) sebagai cara visual yang sistematis untuk meminimalkan fungsi Boolean dengan mengelompokkan minterm-minterm bersebelahan secara kode Gray. Peta dua variabel ($2 \times 2$) menjadi ruang latihan awal untuk menguasai aturan pengelompokan pangkat dua dan pembacaan implikat prima.</p>
  <details>
  <summary><h3>A. Struktur kisi 2x2 dan pemetaan indeks minterm</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata letak kisi $2 \times 2$ di mana setiap sel tepat mewakili satu minterm dari $m_0$ hingga $m_3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar Peta Karnaugh 2 variabel dan menempatkan nilai $1$ dan $0$ sesuai tabel kebenaran atau notasi $\Sigma m$.</p>
  <h4>Poin bahasan</h4><p>Baris diberi label $A=0$ ($\bar{A}$) dan $A=1$ ($A$); kolom diberi label $B=0$ ($\bar{B}$) dan $B=1$ ($B$); posisi indeks: kiri atas $m_0$, kanan atas $m_1$, kiri bawah $m_2$, kanan bawah $m_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kisi $2 \times 2$ dengan 4 sel bertetangga ortogonal (atas-bawah dan kiri-kanan, bukan diagonal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin setiap indeks dari $\Sigma m$ ke sel yang sesuai dengan menulis angka $1$; biarkan sel sisanya bernilai $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi $f(A, B) = \Sigma m(1, 2, 3)$ menempatkan angka $1$ di sel $m_1$ (baris 0, kol 1), $m_2$ (baris 1, kol 0), dan $m_3$ (baris 1, kol 1), serta $0$ di sel $m_0$. Latihan: Tentukan nilai tiap sel $(m_0, m_1, m_2, m_3)$ untuk fungsi $g(A, B) = \bar{A} + B$. Kunci: $m_0=1, m_1=1, m_2=0, m_3=1$ ($\Sigma m(0, 1, 3)$).</p>
  <h4>Batas Cakupan</h4><p>Peta Karnaugh 3 variabel dibahas pada Bab 13; peta 4 variabel dikenalkan sebagai perluasan singkat pada Bab 13.F.</p>
  <h4>Keterkaitan</h4><p>Memvisualisasikan notasi $\Sigma m$ dari Bab 6.C ke dalam bidang kisi. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $m_1$ dan $m_2$ tanpa menyesuaikan label baris ($A$) dan kolom ($B$).</p>
  </details>

  <details>
  <summary><h3>B. Aturan ketetanggaan dan pengelompokan pangkat dua</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat sah pembentukan blok persegi panjang berukuran $1$, $2$, atau $4$ sel berisi angka $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk seluruh pengelompokan sah berukuran maksimal pada Peta Karnaugh 2 variabel.</p>
  <h4>Poin bahasan</h4><p>Ukuran kelompok sah: $2^0=1$, $2^1=2$, $2^2=4$ (kelompok 3 sel dilarang!); ketetanggaan hanya secara horizontal atau vertikal (diagonal tidak boleh); sel $1$ boleh masuk ke lebih dari satu kelompok (tumpang tindih).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan sel bertetangga berbeda tepat satu bit (jarak Hamming $1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu prioritaskan kelompok terbesar terlebih dahulu (cek blok $4$, lalu blok $2$, terakhir sel tunggal $1$). Hentikan ketika seluruh sel bernilai $1$ sudah tercakup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B) = \Sigma m(1, 2, 3)$, ada dua kelompok ukuran 2: $\{m_1, m_3\}$ dan $\{m_2, m_3\}$ (sel $m_3$ dipakai ulang agar keduanya berukuran maksimal, bukan $\{m_2\}$ sendirian). Latihan: Tentukan kelompok sah maksimal untuk fungsi XOR $h(A, B) = \Sigma m(1, 2)$. Kunci: Tidak ada pasangan bertetangga (diagonal terlarang), sehingga hanya ada dua kelompok tunggal $\{m_1\}$ dan $\{m_2\}$.</p>
  <h4>Batas Cakupan</h4><p>Pengelompokan 3 sel tidak pernah sesuai dengan penyederhanaan satu suku konjungtif karena tidak berbentuk $2^k$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara geometris sifat penyederhanaan $AB + A\bar{B} = A$ dari Bab 11.B. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan dua sel secara diagonal ($m_1$ dan $m_2$) atau membuat satu kelompok berbentuk huruf L berisi 3 sel.</p>
  </details>

  <details>
  <summary><h3>C. Membaca suku hasil pengelompokan ke bentuk SOP minimal</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan setiap kelompok sel $1$ menjadi satu suku konjungtif dengan mempertahankan hanya variabel yang nilainya tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ekspresi SOP minimal langsung dari peta 2 variabel.</p>
  <h4>Poin bahasan</h4><p>Aturan baca kelompok: variabel yang berubah nilai ($0 \to 1$) tereliminasi; variabel yang konstan $1$ ditulis positif; konstan $0$ ditulis negasi; kelompok ukuran 4 menghasilkan konstanta $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran kelompok $2^k$ pada peta $n$ variabel menghasilkan suku berpanjang $n - k$ literal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap kelompok, periksa nilai $A$ dan $B$ di seluruh sel kelompok tersebut. Buang variabel yang memuat $0$ sekaligus $1$, lalu gabungkan suku-suku dengan operator $+$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B) = \Sigma m(1, 2, 3)$: kelompok $\{m_1, m_3\}$ memiliki $A$ berubah ($0,1$) dan $B=1$ tetap $\implies B$; kelompok $\{m_2, m_3\}$ memiliki $A=1$ tetap dan $B$ berubah $\implies A$. Hasil minimal: $f = A + B$. Latihan: Tentukan ekspresi SOP minimal dari K-map 2 variabel $g(A, B) = \Sigma m(0, 1, 2)$. Kunci: Kelompok $\{m_0, m_1\} = \bar{A}$ dan $\{m_0, m_2\} = \bar{B}$, jadi $g = \bar{A} + \bar{B}$.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini selalu identik dengan hukum aljabar minimal pada ruang 2 variabel.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pembacaan cepat bagi 16 fungsi dua variabel Bab 8.C. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan variabel yang berubah nilai atau lupa menegasikan variabel yang nilainya tetap $0$.</p>
  </details>

  <details>
  <summary><h3>D. Membaca bentuk POS minimal dengan mengelompokkan sel 0</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara memperoleh bentuk POS (CNF) minimal langsung dari peta yang sama dengan mengelompokkan angka $0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk ekspresi POS minimal dari K-map 2 variabel dengan aturan literal terbalik (maxterm).</p>
  <h4>Poin bahasan</h4><p>Kelompokkan sel bernilai $0$ (ukuran $1, 2, 4$); aturan baca POS: variabel tetap $0$ ditulis positif ($A$), tetap $1$ ditulis negasi ($\bar{A}$); hubungkan literal dalam klausa dengan $+$ dan antar-klausa dengan perkalian.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi komplemen $\bar{f}$ dibaca dalam SOP lalu didemorgankan menghasilkan POS minimal $f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan semua sel $0$ menjadi blok pangkat dua terbesar. 2) Untuk tiap blok, tulis klausa OR dengan konvensi $0 \to v, 1 \to \bar{v}$. 3) Kalikan seluruh klausa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B) = \Sigma m(1, 2, 3)$, hanya ada satu sel $0$ di $m_0 (0,0)$, sehingga POS minimalnya adalah $A + B$. Pada $h = \Sigma m(0, 3)$, sel $0$ di $m_1(0,1)$ dan $m_2(1,0)$ memberi $(A + \bar{B})(\bar{A} + B)$. Latihan: Cari POS minimal dari $k(A, B) = \Sigma m(0, 2)$ dengan mengelompokkan sel $0$. Kunci: Sel $0$ di $\{m_1, m_3\}$ memiliki $B=1$ tetap $\implies \bar{B}$, sehingga $k = \bar{B}$.</p>
  <h4>Batas Cakupan</h4><p>Uji kesamaan dapat dilakukan dengan membandingkan hasil POS terhadap SOP minimalnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi maxterm $\Pi M$ Bab 7 dengan teknik visualisasi K-map. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan SOP ($1 \to v, 0 \to \bar{v}$) saat mengelompokkan sel $0$, yang justru menghasilkan $\bar{f}$ bukan $f$.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi hasil K-map 2 variabel terhadap aljabar Boolean</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca tidak sekadar mengikuti resep visual tetapi paham hubungan langsungnya dengan hukum aljabar dan tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil SOP/POS dari K-map dengan substitusi balik ke keempat sel $(0,0)$ sampai $(1,1)$.</p>
  <h4>Poin bahasan</h4><p>Uji silang hasil K-map dengan hukum absorpsi/komplemen serta daftar minterm awal; kasus peta penuh $1$ ($\top$) dan peta penuh $0$ ($\bot$).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi ekspansi PDNF hasil K-map dengan $\Sigma m$ asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rumus minimal hasil K-map pada 4 titik input $(0,0), (0,1), (1,0), (1,1)$ dan pastikan persis sama dengan isi kisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f = \Sigma m(0, 2, 3)$, K-map memberi $\bar{B} + A$. Uji: $(0,0) \to 1$, $(0,1) \to 0$, $(1,0) \to 1$, $(1,1) \to 1$, tepat cocok $\Sigma m(0, 2, 3)$. Latihan: Sederhanakan $p(A, B) = \Sigma m(0, 1, 2, 3)$ dan $q(A, B) = \Sigma m()$ dengan K-map serta beri nama konstanta logisnya. Kunci: $p = 1$ ($\top$, tautologi); $q = 0$ ($\bot$, kontradiksi).</p>
  <h4>Batas Cakupan</h4><p>Menjadi latihan penutup sebelum naik ke topologi silinder 3 variabel pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali metode visual Bab 12 ke metode aljabar Bab 11. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa bila seluruh sel $0$ atau $1$ terisi penuh, jawabannya adalah konstanta $0$ atau $1$, bukan variabel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Peta Karnaugh Tiga Variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas Peta Karnaugh ke kisi $2 \times 4$ untuk tiga variabel dengan menggunakan <strong>kode Gray</strong> ($00, 01, 11, 10$) dan ketetanggaan melingkar (<em>wrap-around</em>) antara kolom kiri dan kanan. Selain itu, diperkenalkan konsep implikat prima (<em>prime implicant</em>) dan implikat prima esensial (<em>essential prime implicant</em>).</p>
  <details>
  <summary><h3>A. Tata letak 2x4 dan pentingnya urutan kode Gray (00, 01, 11, 10)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa urutan biner biasa $(00, 01, 10, 11)$ gagal pada K-map dan harus diganti dengan kode Gray.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar K-map 3 variabel yang benar beserta urutan indeks minterm $m_0 \dots m_7$ di setiap sel.</p>
  <h4>Poin bahasan</h4><p>Baris $A \in \{0, 1\}$; kolom $BC$ berurutan $00, 01, 11, 10$; perpindahan antarkolom bertetangga hanya mengubah tepat $1$ bit; peta indeks: baris atas $(m_0, m_1, m_3, m_2)$, baris bawah $(m_4, m_5, m_7, m_6)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode Gray 2-bit: $(00, 01, 11, 10)$ dengan sifat jarak Hamming $1$ antarkolom bersebelahan dan antara kolom pertama-keempat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tulis header kolom $00, 01, 11, 10$ (ingat: kolom $m_3$ mendahului $m_2$, dan $m_7$ mendahului $m_6$!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B, C) = \Sigma m(0, 2, 5, 7)$, angka $1$ terletak di baris 0 kolom $00$ ($m_0$) dan $10$ ($m_2$), serta baris 1 kolom $01$ ($m_5$) dan $11$ ($m_7$). Latihan: Sebutkan urutan indeks minterm pada baris $A = 1$ dari kolom paling kiri ke paling kanan pada K-map 3 variabel $f(A, B, C)$. Kunci: $m_4, m_5, m_7, m_6$.</p>
  <h4>Batas Cakupan</h4><p>Posisi indeks bergantung pada apakah $A$ ditaruh sebagai baris atau $AB$ sebagai baris; konsistenkan label sumbu.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan tata letak 2 variabel Bab 12.A ke dimensi 3 variabel. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis kolom dengan urutan biner $(00, 01, 10, 11)$ sehingga melanggar syarat jarak Hamming $1$.</p>
  </details>

  <details>
  <summary><h3>B. Ketetanggaan melingkar (wrap-around) tepi kiri dan kanan</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kisi $2 \times 4$ sebagai permukaan silinder di mana kolom $00$ bertetangga langsung dengan kolom $10$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan dan kuad (4 sel) yang melintasi tepi kiri-kanan K-map 3 variabel.</p>
  <h4>Poin bahasan</h4><p>Sel $m_0$ ($000$) bertetangga dengan $m_2$ ($010$) karena hanya bit $B$ berubah; demikian pula $m_4$ ($100$) dengan $m_6$ ($110$); keempat sel pojok $\{m_0, m_2, m_4, m_6\}$ membentuk satu kuad berukuran 4 ($\bar{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi silinder K-map 3 variabel: kolom pertama ($BC=00$) $\sim$ kolom terakhir ($BC=10$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah sel di kolom paling kiri dan kolom paling kanan pada baris yang sama keduanya bernilai $1$ (dapat digabung!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B, C) = \Sigma m(0, 2, 4, 6)$, empat sel di tepi kiri dan kanan membentuk satu kuad $\bar{C}$ ($A$ dan $B$ berubah, $C=0$ tetap). Latihan: Sederhanakan $g(A, B, C) = \Sigma m(0, 2, 3, 6)$ menggunakan K-map. Kunci: Tidak ada kuad sah (3 sel $\{m_0, m_2, m_6\}$ dilarang). Bentuk pasangan $\{m_0, m_2\} = \bar{A}\bar{C}$, $\{m_2, m_6\} = B\bar{C}$, dan $\{m_2, m_3\} = \bar{A}B$. Karena $m_2$ tertutup dua lainnya, cukup $\{m_0, m_2\}$ dan $\{m_2, m_6\}$ dan $\{m_2, m_3\}$? Cek: $m_0$ butuh $\bar{A}\bar{C}$, $m_6$ butuh $B\bar{C}$, $m_3$ butuh $\bar{A}B$, sehingga $g = \bar{A}\bar{C} + B\bar{C} + \bar{A}B$.</p>
  <h4>Batas Cakupan</h4><p>Pada K-map 4 variabel, tepi atas dan bawah juga bertetangga (topologi torus).</p>
  <h4>Keterkaitan</h4><p>Memperkaya aturan pengelompokan Bab 12.B dengan geometri silinder kode Gray. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengelompokan tepi kiri-kanan $\{m_0, m_2\}$ sehingga menyisakan suku tak-minimal.</p>
  </details>

  <details>
  <summary><h3>C. Pengelompokan ukuran 1, 2, 4, dan 8 beserta reduksi literalnya</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan langsung ukuran blok $2^k$ dengan jumlah literal yang berhasil dihilangkan pada suku hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang literal setiap suku dari ukuran kelompoknya pada peta 3 variabel.</p>
  <h4>Poin bahasan</h4><p>Untuk $n = 3$: kelompok 1 sel $\to$ 3 literal (minterm); 2 sel (pasangan) $\to$ 2 literal; 4 sel (kuad) $\to$ 1 literal; 8 sel (oktet penuh) $\to$ konstanta $1$ (0 literal).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus panjang literal $= n - k = 3 - k$ untuk kelompok berukuran $2^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari blok $8$, lalu blok $4$ (bisa berupa satu baris penuh, persegi $2 \times 2$, atau wrap-around $2 \times 2$ tepi kiri-kanan), lalu blok $2$, terakhir sel tunggal $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi $f(A, B, C) = \Sigma m(1, 3, 5, 7)$ membentuk persegi $2 \times 2$ di dua kolom tengah ($BC=01, 11$), sehingga $A$ dan $B$ berubah, $C=1$ tetap $\implies f = C$ (1 literal). Latihan: Tentukan ekspresi SOP minimal dari $h(A, B, C) = \Sigma m(2, 3, 6, 7)$ dan hitung ukuran bloknya. Kunci: Satu blok kuad (4 sel) di dua kolom kanan ($BC=11, 10$), menghasilkan $h = B$ (1 literal).</p>
  <h4>Batas Cakupan</h4><p>Ukuran kelompok seperti 3, 5, 6, atau 7 sel tidak sah.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi rumus ukuran kelompok dari Bab 12.C. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang literal masih 2 pada kelompok 4 sel karena lupa memeriksa semua variabel yang berubah.</p>
  </details>

  <details>
  <summary><h3>D. Implikat prima (PI) dan implikat prima esensial (EPI)</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan cara memilih himpunan kelompok minimum agar tidak ada kelompok redundan yang terbawa masuk ke jawaban akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi seluruh PI, membedakan EPI, dan membangun penutup SOP minimal dari K-map.</p>
  <h4>Poin bahasan</h4><p><em>Prime Implicant</em> (PI): kelompok pangkat dua sebesar mungkin yang tidak bisa diperluas lagi. <em>Essential Prime Implicant</em> (EPI): PI yang memuat minimal satu sel $1$ yang <strong>hanya</strong> tercakup oleh PI tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutup minimal = semua EPI $\cup$ pilihan minimal PI non-esensial untuk menutup sel $1$ yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan seluruh PI (lingkaran terbesar yang mungkin). 2) Cari sel $1$ yang hanya masuk tepat 1 lingkaran; lingkaran itu adalah EPI (wajib masuk). 3) Tutup sisa sel $1$ dengan PI paling sedikit/terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B, C) = \Sigma m(0, 1, 2, 5, 6, 7)$, semua enam PI-nya adalah $P_1=\{m_0,m_2\}=\bar{A}\bar{C}$, $P_2=\{m_0,m_1\}=\bar{A}\bar{B}$, $P_3=\{m_1,m_5\}=\bar{B}C$, $P_4=\{m_5,m_7\}=AC$, $P_5=\{m_6,m_7\}=AB$, dan $P_6=\{m_2,m_6\}=B\bar{C}$. Karena tidak ada EPI (kasus siklik), tersedia dua penutup minimal: $P_1 + P_3 + P_5 = \bar{A}\bar{C} + \bar{B}C + AB$ atau $P_2 + P_4 + P_6 = \bar{A}\bar{B} + AC + B\bar{C}$ (keduanya 3 suku, 6 literal). Latihan: Tentukan EPI dan penutup SOP minimal untuk $g(A, B, C) = \Sigma m(0, 2, 3, 4, 7)$. Kunci: EPI adalah $\bar{B}\bar{C}$ ($\{m_0, m_4\}$, wajib karena $m_4$) dan $BC$ ($\{m_3, m_7\}$, wajib karena $m_7$). Sel tersisa $m_2$ dapat ditutup oleh $\bar{A}B$ ($\{m_2, m_3\}$) atau $\bar{A}\bar{C}$ ($\{m_0, m_2\}$), sehingga penutup minimalnya $g = \bar{B}\bar{C} + BC + \bar{A}B$ atau $g = \bar{B}\bar{C} + BC + \bar{A}\bar{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan PI/EPI ini penting karena mendasari algoritma Quine-McCluskey di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjamin bahwa hasil K-map benar-benar minimal secara matematis dan bebas suku redundan. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan semua PI ke dalam jawaban akhir padahal salah satu PI sudah seluruhnya tertutup oleh dua EPI lain (suku redundan).</p>
  </details>

  <details>
  <summary><h3>E. Mencari POS minimal pada Peta Karnaugh 3 variabel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode pengelompokan sel $0$ dengan aturan literal maxterm pada kisi $2 \times 4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperoleh bentuk POS minimal dari K-map 3 variabel dan membandingkan biayanya terhadap SOP minimal.</p>
  <h4>Poin bahasan</h4><p>Langkah identik dengan Bab 12.D tetapi pada kisi $2 \times 4$ dengan wrap-around kiri-kanan; setiap kelompok $2^k$ sel $0$ menjadi satu klausa OR berpanjang $3 - k$ literal.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya SOP vs biaya POS (pilih yang jumlah gerbang/literalnya lebih kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan semua angka $0$ secara maksimal (termasuk wrap-around), tulis tiap blok dengan konvensi $0 \to v, 1 \to \bar{v}$, lalu kalikan semua klausa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f(A, B, C) = \Sigma m(0, 1, 2, 3, 4, 6)$, sel $0$ hanya ada di $m_5(101)$ dan $m_7(111)$. Keduanya membentuk pasangan $\{m_5, m_7\}$ dengan $A=1, C=1$ tetap $\implies$ klausa $(\bar{A} + \bar{C})$. Jadi POS minimalnya hanya $1$ klausa: $f = \bar{A} + \bar{C}$. Latihan: Cari POS minimal dari $h(A, B, C) = \Sigma m(1, 2, 3, 5, 7)$ dengan mengelompokkan sel $0$. Kunci: Sel $0$ berada di $\{m_0, m_4\}$ (kolom $00$) dan $\{m_4, m_6\}$ (wrap-around baris $A=1$), menghasilkan $(B + C)(\bar{A} + C)$.</p>
  <h4>Batas Cakupan</h4><p>Uji perbandingan dapat dilakukan dengan mengekspansi hasil POS ke $\Sigma m$ atau mengecek titik $0$-nya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan minimasi dua jalur (SOP dan POS) pada 3 variabel. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan wrap-around sel $0$ pada kolom paling kiri dan paling kanan.</p>
  </details>

  <details>
  <summary><h3>F. Gambaran perluasan ke Peta Karnaugh 4 variabel (torus 4x4)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pengenalan singkat struktur K-map 4 variabel ($4 \times 4$) agar pembaca siap menghadapi kasus 4 bit bila diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami prinsip kode Gray pada baris $AB$ maupun kolom $CD$ serta ketetanggaan 4 arah (atas-bawah dan kiri-kanan) pada peta $4 \times 4$.</p>
  <h4>Poin bahasan</h4><p>Kisi $4 \times 4$ (16 sel): baris $AB$ ($00, 01, 11, 10$), kolom $CD$ ($00, 01, 11, 10$); keempat sudut $\{m_0, m_2, m_8, m_{10}\}$ bertetangga membentuk satu kuad ($\bar{B}\bar{D}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi torus: baris pertama bertetangga dengan baris keempat, dan kolom pertama bertetangga dengan kolom keempat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 4 variabel, terapkan aturan ukuran kelompok $2^k$ ($1, 2, 4, 8, 16$) dengan panjang literal $4 - k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f(A, B, C, D) = \Sigma m(0, 2, 8, 10)$, empat sel sudut membentuk satu kuad dengan $B=0$ dan $D=0$ tetap $\implies f = \bar{B}\bar{D}$. Latihan: Berapa panjang literal suku yang dihasilkan oleh kelompok berukuran 8 sel (oktet) pada K-map 4 variabel? Kunci: $4 - 3 = 1$ literal.</p>
  <h4>Batas Cakupan</h4><p>Untuk $n \ge 5$ variabel, Peta Karnaugh manual menjadi tidak praktis dan digantikan metode tabular Quine-McCluskey (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar menuju minimasi multi-variabel di Bab 14 dan desain sistem digital lanjut. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa keempat sel sudut peta $4 \times 4$ sebenarnya dapat digabung menjadi satu kuad berukuran $4$.</p>
  </details>

</details>
<details>
<summary><h2>Bab 14: Kondisi Tak Peduli (Don't-Care) dan Pengantar Quine-McCluskey</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas minimasi Boolean untuk fungsi tak-lengkap (<em>incompletely specified functions</em>) melalui kondisi tak peduli (<em>don't-care</em>, dilambangkan $d$ atau $\times$), serta memperkenalkan algoritma tabular Quine-McCluskey sebagai metode mekanis bagi komputer untuk $n \ge 4$ variabel.</p>
  <details>
  <summary><h3>A. Makna kondisi tak peduli (don't-care) pada spesifikasi nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal munculnya kombinasi masukan yang tidak pernah terjadi (misalnya kode BCD $10$–$15$) sehingga nilainya bebas dipilih $0$ atau $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi dengan kondisi tak peduli dalam notasi $\Sigma m(\dots) + d(\dots)$ atau $\Pi M(\dots) \cdot D(\dots)$.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik: masukan 4-bit BCD hanya sah pada $0$–$9$, sehingga kombinasi $10$–$15$ ($1010$–$1111$) bertanda $d$; tidak semua $d$ wajib dipakai sebagai $1$ maupun $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi baku: $f = \Sigma m(I_1) + d(I_d)$ dengan syarat $I_1 \cap I_d = \emptyset$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan indeks menjadi tiga himpunan saling lepas: $I_1$ (wajib $1$), $I_0$ (wajib $0$), dan $I_d$ (bebas $0$ atau $1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Detektor angka genap pada kode BCD $(A, B, C, D)$ memiliki $I_1 = \{0, 2, 4, 6, 8\}$ dan $I_d = \{10, 11, 12, 13, 14, 15\}$, ditulis $f = \Sigma m(0, 2, 4, 6, 8) + d(10, 11, 12, 13, 14, 15)$. Latihan: Tuliskan notasi $\Sigma m + d$ untuk fungsi 3 variabel $(A, B, C)$ yang bernilai $1$ pada $\{1, 3\}$, bernilai $0$ pada $\{0, 4, 6\}$, dan tak peduli pada sisanya. Kunci: $f(A, B, C) = \Sigma m(1, 3) + d(2, 5, 7)$.</p>
  <h4>Batas Cakupan</h4><p>Memanfaatkan don't-care untuk memperbesar kelompok K-map dibahas langsung di Subbab 14.B.</p>
  <h4>Keterkaitan</h4><p>Melengkapi notasi $\Sigma m$ dan $\Pi M$ Bab 6–7 untuk kasus fungsi tak-lengkap. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5–6; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh sel $d$ wajib dimasukkan ke dalam kelompok (padahal hanya digunakan jika memperbesar blok yang memuat sel $1$).</p>
  </details>

  <details>
  <summary><h3>B. Memanfaatkan don't-care pada Peta Karnaugh SOP dan POS</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan dua aturan emas penggunaan sel $\times$: boleh ikut dikelompokkan bila memperbesar kelompok sel $1$, tetapi tidak boleh membentuk kelompok yang seluruhnya berisi $\times$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meminimalkan fungsi dengan kondisi don't-care pada K-map 3 variabel untuk SOP maupun POS.</p>
  <h4>Poin bahasan</h4><p>Perlakuan fleksibel: untuk SOP, perlakukan $\times$ sebagai $1$ bila membantu memperbesar kelompok $1$ dan sebagai $0$ selainnya; untuk POS, lakukan kebalikannya terhadap kelompok $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kewajiban cakupan: hanya sel $I_1$ (untuk SOP) atau $I_0$ (untuk POS) yang wajib tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lingkari kelompok terbesar yang memuat minimal satu sel wajib ($1$ untuk SOP, $0$ untuk POS) dengan memanfaatkan sel $\times$ seperlunya. Abaikan sel $\times$ tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f(A, B, C) = \Sigma m(1, 3) + d(5, 7)$, sel $1$ di $\{m_1, m_3\}$ dapat digabung dengan sel $d$ di $\{m_5, m_7\}$ membentuk kuad 4 sel $\{m_1, m_3, m_5, m_7\} = C$ (jauh lebih ringkas daripada $\bar{A}C$ tanpa don't-care). Latihan: Sederhanakan $g(A, B, C) = \Sigma m(0, 2, 4) + d(6, 7)$ dalam bentuk SOP minimal. Kunci: Gabungkan $\{m_0, m_2, m_4, m_6\}$ (memanfaatkan $d_6$, mengabaikan $d_7$) menjadi $g = \bar{C}$.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan bahwa versi SOP dan POS dengan don't-care dapat berbeda nilainya pada sel $d$, dan keduanya tetap sah sesuai spesifikasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik K-map 3 variabel Bab 13 dengan fleksibilitas sel $\times$. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5–6; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Membuat lingkaran tambahan hanya untuk menutupi sel $\times$ yang terisolasi sehingga menambah suku tak berguna.</p>
  </details>

  <details>
  <summary><h3>C. Tahap pengelompokan biner pada metode Quine-McCluskey</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan langkah pertama algoritma tabular Quine-McCluskey: mengelompokkan minterm menurut jumlah bit $1$ lalu menggabungkan pasangan yang berbeda tepat satu bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan iterasi penggabungan biner Quine-McCluskey untuk menghasilkan seluruh implikat prima (PI).</p>
  <h4>Poin bahasan</h4><p>Konversi minterm (dan don't-care) ke biner $n$ bit; pengurutan ke dalam grup berdasarkan banyaknya bit $1$; penggabungan dua suku dari grup berurutan yang berbeda tepat 1 posisi bit (diganti tanda hubung `-`); penandaan centang (`✓`) bagi suku yang tergabung.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks bobot Hamming (jumlah bit $1$); representasi <em>cube</em> menggunakan alfabet $\{0, 1, -\}$ (misalnya `1-0` $= A\bar{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan semua biner $I_1 \cup I_d$ menurut jumlah angka $1$. 2) Bandingkan grup $k$ dengan grup $k+1$: jika dua biner beda tepat 1 bit (dengan posisi `-` identik), tulis hasil gabungannya di tabel baru dan centang keduanya. 3) Ulangi sampai tak ada lagi pasangan; semua baris tak tercentang adalah PI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f(A, B, C) = \Sigma m(0, 1, 2, 5, 6, 7)$: Grup 0 (`000`); Grup 1 (`001`, `010`); Grup 2 (`101`, `110`); Grup 3 (`111`). Penggabungan tahap 1 menghasilkan `00-` (0,1), `0-0` (0,2), `-01` (1,5), `-10` (2,6), `1-1` (5,7), `11-` (6,7). Semua tercentang dan tak ada gabungan tahap 2, sehingga keenam baris tahap 1 adalah PI. Latihan: Gabungkan dua biner `01-0` dan `11-0` dalam format Quine-McCluskey dan tuliskan bentuk sukunya untuk variabel $(A, B, C, D)$. Kunci: Berbeda tepat pada bit pertama ($A$), hasilnya `-1-0` yaitu $B\bar{D}$.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian tahap kedua (tabel penutup PI) dibahas pada Subbab 14.D.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan prinsip visual ketetanggaan K-map (Bab 12–13) menjadi algoritma terstruktur untuk komputer. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5–6; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menggabungkan dua suku dari grup yang berbeda 2 bit atau memiliki posisi tanda hubung `-` yang tidak sejajar.</p>
  </details>

  <details>
  <summary><h3>D. Tabel implikat prima (PI chart) dan pemilihan EPI</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan tahap kedua Quine-McCluskey dengan memilih himpunan PI minimal yang menutup seluruh minterm wajib $I_1$ (tanpa perlu menutup $I_d$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel PI, menandai kolom dengan satu tanda silang (`×`) sebagai EPI, dan menentukan penutup SOP minimal.</p>
  <h4>Poin bahasan</h4><p>Baris = semua PI hasil Subbab 14.C; kolom = <strong>hanya</strong> minterm wajib $I_1$ (indeks $I_d$ tidak masuk kolom!); kolom ber-`×` tunggal menentukan EPI; eliminasi baris EPI dan kolom yang sudah tercakup; metode Petrick singkat untuk sisa siklik.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks cakupan PI-ke-minterm $M_{ij} \in \{0, 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai `×` di perpotongan baris PI dan kolom minterm yang dicakupnya. 2) Cari kolom dengan tepat satu `×`; barisnya adalah EPI. 3) Masukkan EPI ke solusi lalu coret semua kolom yang tercakup EPI tersebut. 4) Tutup kolom tersisa dengan PI paling sedikit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $f(A, B, C) = \Sigma m(0, 1, 2, 5, 7)$ punya PI `00-` (0,1), `0-0` (0,2), `-01` (1,5), `1-1` (5,7), kolom $m_2$ hanya punya `×` di `0-0` (EPI) dan kolom $m_7$ hanya di `1-1` (EPI). Setelah mencoret kolom $0, 2, 5, 7$, tersisa $m_1$, yang dapat ditutup oleh `00-` atau `-01`. Jadi SOP minimal: $\bar{A}\bar{C} + AC + \bar{A}\bar{B}$ atau $\bar{A}\bar{C} + AC + \bar{B}C$. Latihan: Pada tabel PI dengan kolom tersisa $\{m_3, m_4\}$ setelah EPI diambil, terdapat kandidat $P_1$ mencakup $\{m_3\}$, $P_2$ mencakup $\{m_4\}$, dan $P_3$ mencakup $\{m_3, m_4\}$. PI mana yang harus dipilih agar minimal? Kunci: Pilih $P_3$ karena satu suku sudah menutup kedua kolom tersisa.</p>
  <h4>Batas Cakupan</h4><p>Analisis metode Petrick lengkap dan masalah penutup himpunan (<em>set cover</em>) lanjutan berada pada Riset Operasi.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan algoritma minimasi eksak Quine-McCluskey. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5–6; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan minterm don't-care ($I_d$) sebagai kolom pada tabel PI sehingga memaksa pemilihan suku tambahan yang tidak perlu.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan aljabar, Peta Karnaugh, dan Quine-McCluskey</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kapan sebaiknya menggunakan penyederhanaan aljabar, K-map, atau algoritma tabular sesuai jumlah variabel $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode minimasi paling tepat untuk persoalan $2$ hingga $6+$ variabel.</p>
  <h4>Poin bahasan</h4><p>Aljabar: cepat untuk ekspresi pendek/terstruktur; K-map: terbaik secara visual untuk $n = 2$–$4$ variabel; Quine-McCluskey: sistematis dan mudah diprogram untuk $n \ge 5$, tetapi kompleksitas kasus terburuk eksponensial sehingga untuk $n$ besar industri memakai heuristik seperti Espresso.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis manusia ($n \le 4$ K-map) versus otomatisasi komputer ($n \ge 5$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aljabar bila pola faktor terlihat jelas; gunakan K-map untuk $n = 2, 3, 4$; gunakan Quine-McCluskey untuk soal $n \ge 5$ atau verifikasi programatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $f(x,y) = xy + x\bar{y}$, aljabar selesai dalam 1 baris ($x$). Untuk $f(A,B,C,D)$ dengan 11 minterm acak, K-map $4 \times 4$ paling cepat dan minim galat. Latihan: Sebutkan metode minimasi paling cocok untuk fungsi Boolean 6 variabel dengan kondisi don't-care dalam tugas pemrograman. Kunci: Metode Quine-McCluskey (atau heuristik berbasis komputer seperti Espresso), karena K-map 6 variabel sangat sulit digambar manual.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok minimasi Boolean (Bab 11–14) sebelum memasuki gerbang logika fisik di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh jalur penyederhanaan yang telah dibahas sejak Bab 11. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5–6; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan menggambar K-map datar untuk 5 atau 6 variabel sehingga melewatkan ketetanggaan antar-lapisan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Gerbang Logika Dasar dan Gerbang Turunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani fungsi Boolean abstrak menuju perangkat keras digital dengan memetakan setiap operator logika ke simbol gerbang standar (IEEE/ANSI), tabel kebenaran, serta karakteristik jumlah masukan (<em>fan-in</em>) dan tunda propagasi konseptual.</p>
  <details>
  <summary><h3>A. Gerbang dasar: NOT, AND, dan OR beserta simbol standarnya</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tiga blok bangunan dasar rangkaian kombinasional sesuai standar simbol logika internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali simbol, persamaan aljabar, dan tabel kebenaran gerbang NOT (inverter), AND, dan OR.</p>
  <h4>Poin bahasan</h4><p>NOT (segitiga dengan gelembung inversi, 1 input); AND (bentuk D, $Y = A \cdot B$); OR (ujung runcing melengkung, $Y = A + B$); perluasan AND dan OR menjadi 3 atau lebih input ($Y = ABC$, $Y = A+B+C$).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi gelembung inversi ($\circ$) menandakan negasi logika pada masukan maupun keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Trace keluaran setiap gerbang dari kiri (input) ke kanan (output) dengan menerapkan operasi Boolean sesuai bentuk gerbangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gerbang AND 3-input dengan masukan $(A=1, B=1, C=0)$ menghasilkan keluaran $Y = 1 \cdot 1 \cdot 0 = 0$; gerbang OR 3-input dengan masukan sama menghasilkan $Y = 1$. Latihan: Tentukan keluaran rangkaian sederhana di mana $A=1, B=0$ masuk ke gerbang OR lalu keluarannya masuk ke gerbang NOT. Kunci: $\overline{1 + 0} = \bar{1} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Aspek kelistrikan tegangan (TTL/CMOS, level voltase, disipasi daya) dipelajari pada Elektronika Digital.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan operator dasar Buku 03 dan kelengkapan fungsional $\{\neg, \land, \lor\}$ Bab 10.A ke bentuk diagram. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lingkaran kecil (gelembung inversi) pada ujung gerbang sehingga membaca NOR sebagai OR atau NAND sebagai AND.</p>
  </details>

  <details>
  <summary><h3>B. Gerbang universal: NAND dan NOR serta simbol ekuivalen De Morgan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua representasi visual sah untuk setiap gerbang NAND dan NOR berkat hukum De Morgan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan membaca simbol alternatif De Morgan bagi gerbang NAND (<em>bubbled-OR</em>) dan NOR (<em>bubbled-AND</em>).</p>
  <h4>Poin bahasan</h4><p>NAND = AND + gelembung output $\equiv$ OR dengan gelembung pada semua input ($\overline{AB} = \bar{A} + \bar{B}$); NOR = OR + gelembung output $\equiv$ AND dengan gelembung pada semua input ($\overline{A+B} = \bar{A}\bar{B}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan simbol gerbang De Morgan untuk memudahkan pembacaan rangkaian dua lapis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika dua gelembung inversi bertemu pada satu kawat penghubung (output gerbang 1 ke input gerbang 2), keduanya saling meniadakan ($\overline{\overline{X}} = X$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian dua lapis dengan dua gerbang NAND di lapis 1 masuk ke satu gerbang NAND di lapis 2: ganti NAND lapis 2 menjadi simbol <em>bubbled-OR</em>, maka gelembung pada input lapis 2 meniadakan gelembung pada output lapis 1 sehingga rangkaian langsung terbaca sebagai AND-OR (SOP)! Latihan: Berapa keluaran gerbang NOR 2-input untuk seluruh 4 kombinasi masukan $(A, B)$? Kunci: $(0,0)\to 1, (0,1)\to 0, (1,0)\to 0, (1,1)\to 0$.</p>
  <h4>Batas Cakupan</h4><p>Hukum universalitas aljabar NAND/NOR sudah dibuktikan pada Bab 10.B–C.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat visualisasi utama untuk realisasi rangkaian NAND-NAND dan NOR-NOR pada Bab 16. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gerbang NAND 3-input $\overline{ABC}$ ekuivalen dengan dua gerbang NAND 2-input berantai $\overline{\overline{AB} \cdot C}$ (salah karena NAND tak-asosiatif!).</p>
  </details>

  <details>
  <summary><h3>C. Gerbang XOR dan XNOR serta sifat paritasnya</h3></summary>
  <p><strong>Catatan:</strong> Membahas gerbang eksklusif yang berperan sentral dalam penjumlahan biner, pembanding bit, dan deteksi kesalahan paritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi gerbang XOR ($\oplus$) dan XNOR ($\odot$) untuk 2 maupun 3 input.</p>
  <h4>Poin bahasan</h4><p>XOR 2-input: $A \oplus B = \bar{A}B + A\bar{B}$ (output $1$ jika beda); XNOR 2-input: $A \odot B = AB + \bar{A}\bar{B}$ (output $1$ jika sama); perluasan XOR $n$-input berfungsi sebagai detektor paritas ganjil (output $1$ jika jumlah bit $1$ ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat asosiatif &amp; komutatif XOR: $A \oplus B \oplus C = (A \oplus B) \oplus C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk XOR $n$-input, hitung banyak masukan yang bernilai $1$: jika ganjil, output $1$; jika genap, output $0$. Untuk XNOR 2-input, kebalikan dari XOR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk masukan $(1, 1, 1)$, gerbang XOR 3-input menghasilkan $1 \oplus 1 \oplus 1 = 0 \oplus 1 = 1$ (jumlah bit $1$ ada tiga, ganjil). Latihan: Tentukan keluaran $(1 \oplus 0 \oplus 1)$ dan nilai dari $A \oplus 1$ serta $A \oplus 0$. Kunci: $1 \oplus 0 \oplus 1 = 0$; $A \oplus 1 = \bar{A}$ (inverter terkendali); $A \oplus 0 = A$ (buffer).</p>
  <h4>Batas Cakupan</h4><p>Peringatan penting: untuk 3 input, XNOR 3-input (gerbang XOR 3-input diikuti NOT) bernilai $1$ bila jumlah bit $1$ genap, <em>bukan</em> hanya bila ketiganya sama!</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan fungsi XOR/XNOR dari katalog Bab 8.C dan sum <em>full-adder</em> Bab 9.C. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan XNOR 3-input dengan uji kesamaan $A=B=C$ (padahal pada input $(1,1,0)$, $(1\oplus 1\oplus 0)' = 0' = 1$).</p>
  </details>

  <details>
  <summary><h3>D. Membaca persamaan Boolean dari diagram rangkaian logika</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan analisis (arah balik): dari gambar rangkaian multi-gerbang menuju ekspresi Boolean lalu disederhanakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan keluaran dari sembarang rangkaian kombinasional sederhana dan mengecek fungsinya.</p>
  <h4>Poin bahasan</h4><p>Metode pelabelan kawat antara (<em>intermediate node labeling</em>); penyederhanaan ekspresi hasil pembacaan untuk menemukan rangkaian setara yang lebih hemat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal keluaran antara $W_1, W_2, \dots, Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri nama kawat keluaran setiap gerbang dari sisi paling kiri (input) ke kanan (output). 2) Substitusikan bertahap hingga seluruh ekspresi $Y$ hanya memuat variabel input. 3) Sederhanakan $Y$ (Bab 11–13).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat $W_1 = AB$, $W_2 = \bar{A} + B$, dan gerbang akhir $Y = W_1 + W_2 = AB + \bar{A} + B$. Sederhanakan: $AB + B = B$, lalu $B + \bar{A} = \bar{A} + B$. Rangkaian yang semula 4 gerbang cukup 2 gerbang! Latihan: Tentukan persamaan keluaran $Y$ jika $W_1 = \overline{A + B}$, $W_2 = A \cdot B$, dan $Y = \overline{W_1 \cdot W_2}$. Kunci: $Y = \overline{\overline{A+B} \cdot AB}$; karena $\overline{A+B} \cdot AB = (\bar{A}\bar{B})(AB) = 0$, maka $Y = \bar{0} = 1$ (selalu $1$!).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup rangkaian kombinasional asiklik (tanpa umpan balik / <em>flip-flop</em>).</p>
  <h4>Keterkaitan</h4><p>Keterampilan analisis sebelum melakukan sintesis rangkaian dari bentuk normal pada Bab 16. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda kurung saat mensubstitusi kawat antara ke gerbang berikutnya.</p>
  </details>

  <details>
  <summary><h3>E. Metrik praktis rangkaian: jumlah gerbang, level, dan tunda propagasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alasan rekayasa mengapa rangkaian dua lapis minimal (SOP/POS) lebih cepat daripada rangkaian berantai dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman logika (<em>circuit depth</em> / level) dan membandingkan kecepatan konseptual dua rangkaian ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Jumlah gerbang total; jumlah masukan gerbang (<em>gate-input cost</em>); kedalaman level = lintasan terpanjang dari input ke output; setiap gerbang menambah tunda propagasi $t_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunda lintasan kritis $T_{\text{krit}} = L_{\text{maks}} \cdot t_p$ (asumsi sederhana tunda seragam per gerbang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri seluruh jalur dari setiap input menuju output; hitung gerbang terbanyak yang dilewati pada satu jalur sebagai level rangkaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian SOP $Y = AB + CD + EF$ memiliki kedalaman $2$ level (1 lapis AND + 1 lapis OR, total 4 gerbang), sehingga tunda kritis $2t_p$ bila komplemen tersedia. Rangkaian AND berantai $((((A\cdot B)\cdot C)\cdot D)\cdot E)$ memiliki kedalaman $4$ level ($4t_p$). Latihan: Hitung banyak gerbang dan level kritis rangkaian $Y = \overline{A \cdot B} + C$ (asumsi gerbang NAND 2-input dan OR 2-input bertunda $t_p$ masing-masing). Kunci: 2 gerbang (1 NAND, 1 OR); level kritis $= 2$ ($2t_p$).</p>
  <h4>Batas Cakupan</h4><p>Model tunda di sini bersifat ideal konseptual; perhitungan tunda kapasitansi fisik berada pada Elektronika Digital.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik biaya ekspresi Bab 11.A dengan kinerja fisik rangkaian pada Bab 16. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah total gerbang sebagai tunda propagasi padahal gerbang-gerbang di lapis yang sama bekerja secara paralel.</p>
  </details>

</details>
<details>
<summary><h2>Bab 16: Realisasi Rangkaian dari Bentuk Normal dan Optimasi NAND/NOR</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan ekspresi DNF/SOP dan CNF/POS hasil minimasi menjadi skema rangkaian dua lapis nyata, meliputi struktur AND-OR, OR-AND, optimasi NAND-NAND dan NOR-NOR, serta rangkaian multi-keluaran dengan berbagi suku (<em>shared terms</em>).</p>
  <details>
  <summary><h3>A. Implementasi langsung AND-OR (SOP) dan OR-AND (POS)</h3></summary>
  <p><strong>Catatan:</strong> Membangun rangkaian dua level langsung dari bentuk normal: setiap suku SOP menjadi satu gerbang AND, setiap klausa POS menjadi satu gerbang OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan spesifikasi gerbang (jumlah dan banyak input per gerbang) dari sebuah ekspresi SOP atau POS minimal.</p>
  <h4>Poin bahasan</h4><p>SOP $\to$ lapis 1 berisi gerbang AND (tiap suku $\ge 2$ literal), lapis 2 berisi satu gerbang OR; POS $\to$ lapis 1 berisi gerbang OR (tiap klausa $\ge 2$ literal), lapis 2 berisi satu gerbang AND; penggunaan inverter bila input komplemen belum tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi <em>double-rail input</em> ($x, \bar{x}$ tersedia) vs <em>single-rail</em> (butuh inverter tambahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap suku berpanjang $\ge 2$, alokasikan 1 gerbang AND; untuk literal tunggal, hubungkan langsung ke gerbang OR akhir (tanpa gerbang AND 1-input).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $Y = A + \bar{B}C + ABD$ membutuhkan 1 inverter (untuk $\bar{B}$), 1 gerbang AND 2-input ($\bar{B}C$), 1 gerbang AND 3-input ($ABD$), dan 1 gerbang OR 3-input (menerima $A$, $\bar{B}C$, dan $ABD$); total 4 gerbang (dengan inverter). Latihan: Sebutkan gerbang yang dibutuhkan untuk merealisasikan POS $Z = (A + \bar{B})(\bar{A} + C + D)$ dalam mode <em>single-rail</em>. Kunci: 2 inverter ($\bar{A}, \bar{B}$), 1 gerbang OR 2-input, 1 gerbang OR 3-input, dan 1 gerbang AND 2-input (total 5 gerbang).</p>
  <h4>Batas Cakupan</h4><p>Optimasi penggantian menjadi NAND/NOR dibahas langsung pada Subbab 16.B dan 16.C.</p>
  <h4>Keterkaitan</h4><p>Mengimplementasikan ekspresi minimal K-map Bab 12–14 menggunakan gerbang dasar Bab 15.A. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7–8; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan gerbang AND 1-input untuk literal tunggal atau lupa menghitung kebutuhan inverter pada mode <em>single-rail</em>.</p>
  </details>

  <details>
  <summary><h3>B. Implementasi NAND-NAND dua level dari bentuk SOP</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rangkaian AND-OR menjadi rangkaian NAND-NAND murni agar seluruh chip hanya menggunakan satu jenis gerbang universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi sembarang rangkaian SOP menjadi rangkaian NAND dua level termasuk menangani literal tunggal dengan benar.</p>
  <h4>Poin bahasan</h4><p>Penggantian AND lapis 1 $\to$ NAND lapis 1; OR lapis 2 $\to$ NAND lapis 2 (<em>bubbled-OR</em>); <strong>peringatan penting</strong>: literal tunggal $A$ yang langsung masuk ke gerbang NAND lapis 2 wajib diberi inverter ($\bar{A}$) agar tidak terinversi salah!</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas: $A + BC = \overline{\bar{A} \cdot \overline{BC}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar AND-OR dari SOP. 2) Ganti semua AND lapis 1 dan OR lapis 2 menjadi NAND. 3) Untuk setiap jalur literal tunggal yang langsung menuju lapis 2, sisipkan inverter (atau NAND 1-input) sehingga menjadi komplemennya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $Y = A + \bar{B}C$, versi NAND-NAND adalah $\overline{\bar{A} \cdot \overline{\bar{B}C}}$, sehingga masukan gerbang NAND lapis 2 adalah $\bar{A}$ dan $\overline{\bar{B}C}$ (bukan $A$!). Uji pada $(A=1, B=1, C=0)$: $\overline{0 \cdot 1} = 1$ (cocok). Latihan: Ubah $W = \bar{A} + BC$ menjadi ekspresi NAND-NAND dua level dan sebutkan masukan gerbang NAND akhirnya. Kunci: $W = \overline{A \cdot \overline{BC}}$; masukan gerbang NAND akhir adalah $A$ (tidak perlu inverter!) dan $\overline{BC}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk konversi POS ke NOR-NOR, lihat Subbab 16.C.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan teorema negasi ganda Bab 10.D dan simbol ekuivalen De Morgan Bab 15.B. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7–8; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $A$ langsung (tanpa komplemen $\bar{A}$) ke gerbang NAND lapis 2 sehingga hasilnya menjadi $\bar{A} + BC$.</p>
  </details>

  <details>
  <summary><h3>C. Implementasi NOR-NOR dua level dari bentuk POS</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rangkaian OR-AND menjadi rangkaian NOR-NOR murni sebagai pasangan dual implementasi NAND-NAND.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi ekspresi POS menjadi rangkaian NOR dua level beserta penanganan literal tunggal.</p>
  <h4>Poin bahasan</h4><p>Penggantian OR lapis 1 $\to$ NOR lapis 1; AND lapis 2 $\to$ NOR lapis 2 (<em>bubbled-AND</em>); literal tunggal $A$ yang langsung masuk ke gerbang NOR lapis 2 wajib dikomplemenkan menjadi $\bar{A}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas: $A(B + C) = \overline{\bar{A} + \overline{B + C}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari bentuk POS minimal. 2) Ganti seluruh OR lapis 1 dan AND lapis 2 menjadi NOR. 3) Komplemenkan setiap literal tunggal yang langsung terhubung ke lapis 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $F = \bar{A}(B + \bar{C})$ diubah ke NOR-NOR menjadi $\overline{A + \overline{B + \bar{C}}}$. Uji pada $(A=0, B=1, C=0)$: $\overline{0 + \overline{1 + 1}} = \overline{0 + 0} = 1$ (cocok). Latihan: Konversikan $G = (A + B)(\bar{A} + C)$ ke bentuk NOR-NOR. Kunci: $G = \overline{\overline{A + B} + \overline{\bar{A} + C}}$ (2 gerbang NOR lapis 1, 1 gerbang NOR lapis 2, plus 1 inverter untuk $\bar{A}$).</p>
  <h4>Batas Cakupan</h4><p>Bila soal memberi bentuk SOP namun menuntut NOR-NOR, cari dulu POS minimalnya dari sel $0$ K-map (Bab 13.E).</p>
  <h4>Keterkaitan</h4><p>Pasangan dual dari Subbab 16.B. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7–8; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik literal tunggal yang langsung masuk ke gerbang NOR lapis 2.</p>
  </details>

  <details>
  <summary><h3>D. Rangkaian SOP minimal menggunakan multiplexer atau decoder (pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara lain merealisasikan fungsi Boolean secara langsung dari daftar minterm $\Sigma m$ menggunakan <em>decoder</em> $n$-ke-$2^n$ dan satu gerbang OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan saluran keluaran <em>decoder</em> mana saja yang harus dihubungkan ke gerbang OR untuk merealisasikan notasi $\Sigma m$.</p>
  <h4>Poin bahasan</h4><p><em>Decoder</em> $n$-ke-$2^n$ menghasilkan seluruh $2^n$ minterm secara serentak (masing-masing aktif-tinggi pada satu kombinasi biner); cukup sambungkan pin minterm yang tercantum di $\Sigma m$ ke satu gerbang OR.</p>
  <h4>Definisi &amp; notasi</h4><p>Realisasi kanonik langsung: $f = \Sigma m(I_1) \iff \text{OR}(\text{Decoder}[I_1])$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(A, B, C) = \Sigma m(i_1, i_2, \dots)$, gunakan decoder $3$-ke-$8$, lalu hubungkan jalur output $D_{i_1}, D_{i_2}, \dots$ ke satu gerbang OR.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi mayoritas $M(A, B, C) = \Sigma m(3, 5, 6, 7)$ dapat dibangun dengan 1 decoder $3$-ke-$8$ dan 1 gerbang OR 4-input pada jalur $D_3, D_5, D_6, D_7$. Jika lebih banyak nol, hubungkan jalur $I_0$ ke gerbang NOR! Latihan: Jalur decoder $3$-ke-$8$ mana yang dihubungkan ke gerbang OR untuk mewujudkan <em>full-adder</em> Carry $C = \Sigma m(3, 5, 6, 7)$ dan Sum $S = \Sigma m(1, 2, 4, 7)$ secara bersamaan? Kunci: Satu decoder yang sama dipakai bersama: $S$ dari OR$(D_1, D_2, D_4, D_7)$ dan $C$ dari OR$(D_3, D_5, D_6, D_7)$.</p>
  <h4>Batas Cakupan</h4><p>Desain internal multiplexer dan decoder multi-level dipelajari di Sistem Digital lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi fisik paling langsung dari ekspansi PDNF Bab 6.C. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7–8; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Membeli dua decoder terpisah untuk dua fungsi yang memakai variabel masukan yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Berbagi suku (shared terms) pada rangkaian multi-keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa meminimalkan tiap fungsi secara terpisah belum tentu menghasilkan total gerbang paling sedikit bila dua fungsi berbagi suku bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali suku bersama pada dua fungsi Boolean dan menghitung penghematan gerbang yang diperoleh.</p>
  <h4>Poin bahasan</h4><p>Minimasi individual vs minimasi bersama (<em>multiple-output minimization</em>); contoh penggunaan bersama suku produk $BC$ atau $AC$ pada dua keluaran $F_1$ dan $F_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan gerbang $\Delta G = G_{\text{terpisah}} - G_{\text{berbagi}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan K-map kedua fungsi berdampingan: identifikasi kelompok yang dapat dipakai oleh keduanya sekaligus walaupun mungkin bukan pilihan termudah jika sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $F_1 = \Sigma m(1, 3, 5, 7) = C$ dan $F_2 = \Sigma m(0, 1, 5, 7)$: jika dipisah $F_2 = \bar{A}\bar{B} + C$, keduanya berbagi sinyal $C$ (tidak perlu gerbang tambahan). Pada kasus $F_1 = \bar{A}B + AC$ dan $F_2 = B\bar{C} + AC$, suku $AC$ cukup dibangun dengan <strong>1</strong> gerbang AND lalu bercabang ke OR milik $F_1$ dan $F_2$ (hemat 1 gerbang AND). Latihan: Diketahui $F_1 = AB + \bar{B}C$ dan $F_2 = AB + A\bar{C}$. Berapa banyak gerbang AND 2-input dan OR 2-input yang dibutuhkan bila berbagi suku versus terpisah (abaikan inverter)? Kunci: Terpisah: 4 AND + 2 OR = 6 gerbang; berbagi suku $AB$: 3 AND + 2 OR = 5 gerbang (hemat 1 gerbang AND).</p>
  <h4>Batas Cakupan</h4><p>Algoritma multi-output Quine-McCluskey lengkap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem multi-keluaran Bab 9.C dengan optimasi biaya perangkat keras. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7–8; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan potensi berbagi gerbang ketika merancang rangkaian dengan dua atau lebih lampu/indikator keluaran.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa verifikasi skema rangkaian terhadap tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur audit sistematis agar skema rangkaian akhir bebas salah sambung, salah gelembung inversi, atau salah beban input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketepatan skema rangkaian dengan membaca balik persamaan dan menguji titik batas.</p>
  <h4>Poin bahasan</h4><p>Tiga tahap verifikasi: (1) tulis ulang persamaan Boolean dari diagram kawat demi kawat; (2) cocokkan dengan fungsi target pada minimal 4 titik uji termasuk kasus ekstrem $(0,0,0)$ dan $(1,1,1)$; (3) pastikan tidak ada input mengambang (<em>floating input</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 3 butir verifikasi desain rangkaian kombinasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pembacaan balik dari diagram final (bukan dari catatan rancangan awal!) untuk menangkap kesalahan gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mengubah $Y = A + \bar{B}C$ ke NAND-NAND, pembacaan balik menemukan jika kabel $A$ masuk langsung ke NAND akhir maka terbaca $\overline{A \cdot \overline{\bar{B}C}} = \bar{A} + \bar{B}C$ (salah!); perbaikan: sisipkan inverter pada $A$ sehingga terbaca benar $A + \bar{B}C$. Latihan: Suatu rangkaian 2-input untuk $F = \bar{A} + B$ dibuat dengan gerbang NAND di mana masukannya $A$ dan $\bar{B}$. Verifikasi apakah benar dengan menguji $(A, B) = (1, 0)$ dan $(0, 0)$. Kunci: $\overline{A \cdot \bar{B}} = \bar{A} + B$; uji $(1,0) \to \overline{1 \cdot 1} = 0$ (benar); uji $(0,0) \to \overline{0 \cdot 1} = 1$ (benar).</p>
  <h4>Batas Cakupan</h4><p>Menjadi bekal langsung untuk merancang lampu otomatis dan kunci kombinasi di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup blok desain perangkat keras (Bab 15–16) sebelum beralih ke aplikasi komputasi perangkat lunak di Bab 17. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 7–8; Kemendikbudristek (2022), Informatika SMA/MA Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan rangkaian selesai tanpa membaca ulang diagram gerbang finalnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Bentuk Normal dalam Komputasi: SAT dan Klausa Horn</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan peran strategis bentuk normal (khususnya CNF) dalam ilmu komputer modern: masalah keterpenuhan Boolean (<em>SAT</em>), format standar DIMACS, pengkodean Tseitin untuk menghindari ledakan eksponensial, propagasi satuan (<em>unit propagation</em>), serta klausa Horn yang dapat diselesaikan dalam waktu linear.</p>
  <details>
  <summary><h3>A. Masalah Boolean Satisfiability (SAT) dalam format CNF</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan masalah SAT sebagai persoalan fundamental komputasi: mencari apakah ada valuasi yang membuat rumus CNF bernilai benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan suatu teka-teki kendala logis dalam format CNF dan menguji apakah solusi memenuhi seluruh klausa.</p>
  <h4>Poin bahasan</h4><p>Definisi SAT (masalah keputusan NP-lengkap pertama yang dibuktikan Cook-Levin); representasi CNF sebagai daftar klausa; satu klausa saja bernilai $0$ menggugurkan seluruh valuasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus CNF $\varphi = C_1 \land C_2 \land \dots \land C_m$; tugas SAT: cari $v: \text{var}(\varphi) \to \{0, 1\}$ sehingga $\forall i, v(C_i) = 1$ (atau buktikan UNSAT).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap klausa dengan valuasi kandidat; jika semua klausa memuat minimal satu literal bernilai $1$, maka SAT dengan saksi valuasi $v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\varphi = (p \lor q) \land (\neg p \lor r) \land (\neg q \lor \neg r)$. Uji $(p=1, q=0, r=1)$: klausa 1 ($1$), klausa 2 ($1$), klausa 3 ($1$) $\implies$ SAT. Latihan: Tentukan apakah $\psi = (a \lor b) \land (\neg a \lor b) \land (a \lor \neg b) \land (\neg a \lor \neg b)$ bersifat SAT atau UNSAT. Kunci: UNSAT karena memuat seluruh $4$ maxterm 2 variabel sehingga tidak ada valuasi yang tersisa.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Teorema Cook-Levin berada pada Teori Kompleksitas.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan konsep keterpenuhan Buku 05 Bab 5 menjadi format algoritma industri berbasis CNF Bab 4. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 1.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup memenuhi mayoritas klausa untuk menyatakan SAT, padahal <em>seluruh</em> klausa wajib bernilai $1$.</p>
  </details>

  <details>
  <summary><h3>B. Propagasi satuan (unit propagation) dan penghapusan literal murni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua aturan penyederhanaan tercepat yang menjadi jantung algoritma DPLL pada pemecah SAT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan langkah propagasi satuan (<em>unit propagation</em>) secara berantai hingga mencapai solusi atau konflik (klausa kosong $\square$).</p>
  <h4>Poin bahasan</h4><p>Klausa satuan $\{\ell\}$ memaksa $\ell = 1$: hapus seluruh klausa yang memuat $\ell$, dan hapus $\bar{\ell}$ dari semua klausa lain; literal murni (<em>pure literal</em>) hanya muncul satu polaritas sehingga dapat langsung disetel $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Klausa satuan $C = \{\ell\}$; klausa kosong $\square$ menandakan kontradiksi/UNSAT pada cabang saat ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari klausa berpanjang 1, katakan $\{\ell\}$. 2) Tetapkan $\ell = 1$. 3) Hapus semua klausa berisi $\ell$ dan coret $\bar{\ell}$ dari klausa tersisa. 4) Ulangi hingga tidak ada lagi klausa satuan atau muncul $\square$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\{p\} \land \{\neg p, q\} \land \{\neg q, r\} \land \{\neg r, s\}$: dari $\{p\}$ tetapkan $p=1 \implies \{q\} \land \{\neg q, r\} \land \{\neg r, s\}$; lalu $q=1 \implies \{r\} \land \{\neg r, s\}$; lalu $r=1 \implies \{s\}$; lalu $s=1 \implies$ semua klausa terhapus (SAT!). Latihan: Jalankan propagasi satuan pada $\{\neg a\} \land \{a, b\} \land \{a, \neg b, c\} \land \{\neg c\}$. Kunci: $a=0 \implies \{b\} \land \{\neg b, c\} \land \{\neg c\}$; $b=1 \implies \{c\} \land \{\neg c\}$; $c=1 \implies \square$ (konflik/UNSAT!).</p>
  <h4>Batas Cakupan</h4><p>Implementasi penuh DPLL dengan <em>backtracking</em> dan CDCL (<em>Conflict-Driven Clause Learning</em>) dipelajari pada Kecerdasan Buatan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan konsep klausa satuan dari Bab 1.D dalam penalaran otomatis. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 1.3.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh klausa yang memuat $\bar{\ell}$ alih-alih hanya menghapus literal $\bar{\ell}$ dari dalam klausa tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Klausa Horn dan algoritma keterpenuhan waktu linear</h3></summary>
  <p><strong>Catatan:</strong> Membahas fragmen CNF yang sangat efisien yaitu klausa Horn (minimal maksimal satu literal positif per klausa), dasar bahasa pemrograman logika Prolog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali klausa Horn serta menentukan keterpenuhan himpunan klausa Horn dengan penandaan maju (<em>forward chaining</em>).</p>
  <h4>Poin bahasan</h4><p>Definisi klausa Horn: paling banyak $1$ literal positif ($\neg p_1 \lor \dots \lor \neg p_k \lor q \equiv (p_1 \land \dots \land p_k) \to q$); fakta ($q$); tujuan/larangan ($\neg p_1 \lor \dots \lor \neg p_k \equiv (p_1 \land \dots \land p_k) \to \bot$).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk implikasi Horn: $\bigwedge p_i \to q$ (definite clause) dan $\bigwedge p_i \to \bot$ (goal clause).</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma Horn-SAT: mulai dengan menandai semua fakta positif sebagai `T`. Ulangi: jika seluruh premis suatu aturan `p1 ∧ ... ∧ pk → q` sudah bertanda `T`, tandai `q` sebagai `T`. Jika ada aturan `→ ⊥` yang seluruh premisnya `T`, output UNSAT; jika tidak sampai titik tetap, setel semua variabel sisa ke `F` (SAT).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem aturan $p$, $p \to q$, $(q \land r) \to s$, $q \to r$, $(r \land s) \to \bot$. Tandai $p$, lalu $q$, lalu $r$, lalu $s$; karena $r$ dan $s$ bertanda `T`, tujuan $(r \land s) \to \bot$ terpicu $\implies$ UNSAT! Latihan: Tentukan mana yang termasuk klausa Horn dari: (a) $\neg a \lor \neg b \lor c$, (b) $a \lor b \lor \neg c$, (c) $\neg a \lor \neg b$. Kunci: (a) dan (c) adalah klausa Horn; (b) bukan karena memuat $2$ literal positif ($a$ dan $b$).</p>
  <h4>Batas Cakupan</h4><p>Bahasa Prolog dan pemrograman logika predikat diperdalam pada cabang 02. Logika Predikat.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa membatasi bentuk sintaktis CNF membuat masalah NP-lengkap turun menjadi waktu linear $O(n)$. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 1.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap klausa tanpa literal positif ($\neg a \lor \neg b$) bukan klausa Horn (padahal jumlah literal positifnya $0 \le 1$, jadi sah).</p>
  </details>

  <details>
  <summary><h3>D. Gagasan transformasi Tseitin untuk mencegah ledakan CNF</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ide cerdas memperkenalkan variabel bantu baru ($z_i$) agar sembarang rumus (termasuk DNF atau rangkaian gerbang) dapat diubah ke CNF berukuran <strong>linear</strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami perbedaan antara ekuivalensi logis dan ekui-keterpenuhan (<em>equisatisfiability</em>) pada transformasi Tseitin.</p>
  <h4>Poin bahasan</h4><p>Transformasi Tseitin menamai tiap subrumus dengan variabel baru $z_i \leftrightarrow (x \circ y)$ lalu mengubah tiap definisi kecil menjadi 3–4 klausa CNF; ukuran keluaran linear $O(|\varphi|)$; hasilnya <em>equisatisfiable</em> (SAT jika dan hanya jika rumus awal SAT), bukan ekuivalen pada variabel baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengkodean gerbang AND: $z \leftrightarrow (x \land y) \equiv (\bar{x} \lor \bar{y} \lor z) \land (x \lor \bar{z}) \land (y \lor \bar{z})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label $z_i$ untuk setiap operator di pohon sintaksis, tulis klausa CNF lokal untuk $z_i \leftrightarrow \text{operasi}$, lalu tambahkan klausa satuan $\{z_{\text{akar}}\}$ di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memaksa keluaran $z = x \land y$ bernilai benar, Tseitin menghasilkan 4 klausa: $(\bar{x} \lor \bar{y} \lor z) \land (x \lor \bar{z}) \land (y \lor \bar{z}) \land z$. Latihan: Tuliskan 3 klausa CNF lokal untuk mendefinisikan gerbang NOT yaitu $z \leftrightarrow \neg x$ dan tambahkan fakta akar $z$. Kunci: $(x \lor z) \land (\bar{x} \lor \bar{z}) \land z$ (yang via propagasi satuan langsung memaksa $z=1, x=0$).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan bagaimana industri semikonduktor mengubah rangkaian jutaan gerbang menjadi file CNF tanpa ledakan memori.</p>
  <h4>Keterkaitan</h4><p>Menjawab masalah ledakan eksponensial distribusi yang telah diperlihatkan pada Bab 3.E dan Bab 5. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 1.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil transformasi Tseitin memiliki tabel kebenaran yang identik (padahal hanya <em>equisatisfiable</em> karena memuat variabel bantu $z_i$).</p>
  </details>

  <details>
  <summary><h3>E. Format representasi teks CNF (standar DIMACS) dan penalaran otomatis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bagaimana klausa CNF disimpan secara sederhana sebagai daftar bilangan bulat bertanda agar mudah diproses perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan rumus CNF sederhana ke format baris DIMACS dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Baris header `p cnf <jumlah_var> <jumlah_klausa>`; variabel diberi nomor $1, 2, 3, \dots$; literal negatif ditulis dengan tanda minus (`-2`); setiap klausa diakhiri angka `0`.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintaksis baris klausa DIMACS: `l1 l2 ... lk 0`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan tiap nama variabel ke bilangan bulat positif (`p→1, q→2, r→3`), ubah $\neg$ menjadi `-`, dan tutup tiap klausa dengan `0` di akhir baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rumus $(p \lor \neg q) \land (\neg p \lor q \lor r)$ ditulis dalam DIMACS sebagai header `p cnf 3 2` diikuti baris `1 -2 0` dan `-1 2 3 0`. Latihan: Terjemahkan file DIMACS berikut ke notasi logika $(p, q, r)$: `p cnf 3 3` / `1 2 0` / `-2 3 0` / `-1 -3 0`. Kunci: $(p \lor q) \land (\neg q \lor r) \land (\neg p \lor \neg r)$.</p>
  <h4>Batas Cakupan</h4><p>Pengetahuan dasar ini menutup sisi perangkat lunak sebelum kajian kasus perangkat keras di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori bentuk normal Bab 4 dan Bab 17.A–D dengan standar pertukaran data nyata. Sumber: Huth &amp; Ryan (2004), Logic in Computer Science, Bab 1.5; Rosen (2019), Discrete Mathematics and Its Applications, Bab 1.3.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan angka terminator `0` di akhir setiap baris klausa.</p>
  </details>

</details>
<details>
<summary><h2>Bab 18: Kajian Kasus Terapan: Lampu Otomatis dan Kunci Kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alur rekayasa logika dari Buku 07—spesifikasi verbal, tabel kebenaran, notasi $\Sigma m/\Pi M$, minimasi K-map dengan kondisi don't-care, realisasi NAND/NOR, serta verifikasi balik—dalam dua kajian kasus lengkap: pengendali lampu otomatis berbasis sensor dan sistem kunci kombinasi pengaman.</p>
  <details>
  <summary><h3>A. Perumusan spesifikasi dan tabel kebenaran lampu otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mengubah aturan kerja lampu taman/koridor berbasis tiga sensor (gelap, gerak, dan sakelar paksa manual) menjadi tabel kebenaran dan notasi $\Sigma m/\Pi M$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan logika kontrol lampu otomatis 3-input ke dalam tabel kebenaran dan ekspresi kanonik yang presisi.</p>
  <h4>Poin bahasan</h4><p>Variabel masukan: $G$ ($1$ = lingkungan gelap), $P$ ($1$ = ada pergerakan orang), $M$ ($1$ = mode paksa manual aktif); keluaran $L$ ($1$ = lampu menyala). Aturan: lampu menyala jika mode manual aktif ($M=1$) ATAU saat lingkungan gelap sekaligus ada gerakan ($G=1 \land P=1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kontrol $L(G, P, M) \in \{0, 1\}$ dengan urutan bit $(G, P, M)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa semua 8 kombinasi $(G, P, M)$: beri $L = 1$ untuk setiap baris dengan $M=1$ (indeks $1, 3, 5, 7$) dan untuk baris $(G=1, P=1, M=0)$ (indeks $6$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diperoleh $L(G, P, M) = \Sigma m(1, 3, 5, 6, 7)$ dan $L = \Pi M(0, 2, 4)$. Uji pada $(1, 0, 0)$ (gelap, tidak ada orang, manual mati): $L = 0$ (hemat energi). Uji pada $(0, 0, 1)$ (siang, manual aktif): $L = 1$. Latihan: Jika aturan diubah agar lampu hanya menyala saat gelap <em>dan</em> (ada gerakan <em>atau</em> manual aktif), tuliskan notasi $\Sigma m$ dan $\Pi M$ baru $L_2(G, P, M)$. Kunci: Baris aktif adalah $(1,0,1)=5, (1,1,0)=6, (1,1,1)=7$, sehingga $L_2 = \Sigma m(5, 6, 7)$ dan $\Pi M(0, 1, 2, 3, 4)$.</p>
  <h4>Batas Cakupan</h4><p>Tahap minimasi dan realisasi rangkaian lampu otomatis dikerjakan pada Subbab 18.B.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan keterampilan penerjemahan spesifikasi verbal dari Bab 9.B pada kasus nyata. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5 &amp; Unit 7; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3–12.4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menetapkan arti biner $1$ vs $0$ untuk sensor cahaya (apakah $1$ berarti terang atau gelap).</p>
  </details>

  <details>
  <summary><h3>B. Minimasi K-map dan realisasi NAND untuk pengendali lampu otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan fungsi lampu otomatis Bab 18.A menggunakan K-map 3 variabel lalu mengubahnya menjadi rangkaian gerbang universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan SOP/POS minimal dan skema NAND-NAND dua level untuk pengendali lampu otomatis.</p>
  <h4>Poin bahasan</h4><p>Kelompok kuad $\{m_1, m_3, m_5, m_7\} = M$ dan pasangan $\{m_6, m_7\} = GP$; hasil SOP minimal $L = M + GP$; versi POS minimal dari sel $0$ $\{m_0, m_2, m_4\}$: $\{m_0, m_2\} = \bar{G} + M$? Cek: $m_0(000), m_2(010), m_4(100) \implies \{m_0, m_2\} \to G+M$, $\{m_0, m_4\} \to P+M$, sehingga POS minimal $(G + M)(P + M)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk SOP minimal $L = M + GP$; bentuk NAND-NAND $L = \overline{\bar{M} \cdot \overline{GP}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya SOP ($1$ AND 2-input + $1$ OR 2-input = 2 gerbang) dan POS ($2$ OR 2-input + $1$ AND 2-input = 3 gerbang); pilih SOP lalu konversi ke NAND-NAND dengan memberi inverter pada jalur literal tunggal $M$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $L = M + GP$ dikonversi ke NAND-NAND menjadi $L = \overline{\bar{M} \cdot \overline{GP}}$ (1 inverter + 2 gerbang NAND 2-input). Uji pada $(G=1, P=1, M=0)$: $\overline{1 \cdot \overline{1 \cdot 1}} = \overline{1 \cdot 0} = 1$ (lampu menyala). Latihan: Sederhanakan fungsi alternatif $L_2(G, P, M) = \Sigma m(5, 6, 7)$ dari Bab 18.A menjadi SOP minimal dan konversikan ke NAND-NAND. Kunci: SOP minimal $L_2 = GM + GP$ (2 pasangan $\{m_5,m_7\}$ dan $\{m_6,m_7\}$); versi NAND-NAND: $L_2 = \overline{\overline{GM} \cdot \overline{GP}}$ (3 gerbang NAND 2-input tanpa inverter).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan mikrokontroler atau relai fisik berada di luar cakupan logika kombinasional buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan K-map Bab 13 dan optimasi NAND-NAND Bab 16.B dalam satu rancangan tuntas. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5 &amp; Unit 7; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3–12.4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik sinyal $M$ menjadi $\bar{M}$ saat masuk ke gerbang NAND lapis kedua pada $L = M + GP$.</p>
  </details>

  <details>
  <summary><h3>C. Spesifikasi kunci kombinasi 3-bit dan penanganan kode darurat (don't-care)</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem kunci brankas digital 3-sakelar $(S_2, S_1, S_0)$ yang hanya membuka pintu ($U=1$) pada kode rahasia tertentu dan memicu alarm ($A=1$) pada kode salah yang berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan tabel kebenaran multi-keluaran (Buka $U$ dan Alarm $A$) lengkap dengan pemanfaatan kode tak terpakai ($d$).</p>
  <h4>Poin bahasan</h4><p>Aturan contoh: input $(S_2, S_1, S_0)$ membuka kunci ($U=1$) pada kode `101` ($5$) dan kode cadangan `111` ($7$); kombinasi `000` ($0$) adalah posisi netral/siaga ($U=0, A=0$); seluruh kode lain ($1, 2, 3, 4, 6$) memicu indikator peringatan salah ($A=1$); variasi dengan satu kombinasi terlarang fisik bertanda $d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua fungsi keluaran pada ruang 3-bit: $U(S_2, S_1, S_0)$ dan $A(S_2, S_1, S_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kolom $U$ dan $A$ secara terpisah pada tabel 8 baris, lalu tuliskan $\Sigma m$ dan $\Pi M$ masing-masing serta periksa apakah keduanya saling lepas ($U \cdot A = 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $U = \Sigma m(5, 7)$ dan $A = \Sigma m(1, 2, 3, 4, 6)$. Cek keamanan: $U \cap A = \emptyset$ (pintu tak pernah terbuka bersamaan dengan alarm menyala). Jika posisi `011` ($3$) dicegah secara mekanis sehingga tak mungkin ditekan, $U = \Sigma m(5, 7) + d(3)$. Latihan: Dengan don't-care $d(3)$, sederhanakan $U = \Sigma m(5, 7) + d(3)$ dalam SOP minimal. Kunci: Kelompok $\{m_3, m_7\} = S_1 S_0$ dan $\{m_5, m_7\} = S_2 S_0$, atau cukup $\{m_5, m_7\} = S_2 S_0$ (1 suku saja! Karena $d_3$ tidak wajib ditutup).</p>
  <h4>Batas Cakupan</h4><p>Kunci kombinasi berurutan waktu (memerlukan <em>state machine</em> / <em>flip-flop</em>) dibahas pada Sistem Digital Sekuensial.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep multi-keluaran (Bab 9.C) dan don't-care (Bab 14.A–B) pada masalah keamanan sederhana. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5 &amp; Unit 7; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3–12.4.</p>
  <h4>Kesalahan umum</h4><p>Mengikutsertakan kelompok $\{m_3, m_7\}$ saat $m_7$ sudah tertutup oleh $\{m_5, m_7\}$, yang justru melanggar prinsip don't-care.</p>
  </details>

  <details>
  <summary><h3>D. Minimasi bersama dan penguncian silang pada rangkaian kunci kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sinyal alarm $A$ dapat disederhanakan jauh lebih hemat bila memanfaatkan keluaran $U$ dan deteksi posisi siaga `000`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan optimasi berbagi sinyal pada rangkaian kunci kombinasi dua keluaran ($U$ dan $A$).</p>
  <h4>Poin bahasan</h4><p>Dari Bab 18.C: $U = S_2 S_0$ (2 literal); $A$ bernilai $1$ untuk semua kode selain `000`, `101`, `111`, artinya $A = \overline{U + \bar{S}_2 \bar{S}_1 \bar{S}_0} = \bar{U} \cdot (S_2 + S_1 + S_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspresi berelasi: $A = \bar{U} \cdot (S_2 + S_1 + S_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah gerbang bila $A = \Sigma m(1, 2, 3, 4, 6)$ diminimalkan sendiri via K-map versus memanfaatkan sinyal $\bar{U}$ yang sudah tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila disederhanakan terpisah, $A = \bar{S}_2 S_0 + S_1 \bar{S}_0 + S_2 \bar{S}_0$? Cek: $m_1(001), m_3(011) \to \bar{S}_2 S_0$; $m_2(010), m_6(110) \to S_1 \bar{S}_0$; $m_4(100), m_6(110) \to S_2 \bar{S}_0$ (total 3 AND 2-input + 1 OR 3-input = 4 gerbang). Dengan berbagi sinyal $U$, $A = \bar{U}(S_2 + S_1 + S_0)$ hanya butuh 1 NOT + 1 OR 3-input + 1 AND 2-input = 3 gerbang! Latihan: Uji kedua rumus alarm $A$ pada input $(0, 0, 0)$, $(1, 0, 1)$, dan $(1, 1, 0)$. Kunci: $(0,0,0) \to 0$ (siaga); $(1,0,1) \to 0$ (kunci terbuka); $(1,1,0) \to 1$ (alarm berbunyi) pada kedua rumus.</p>
  <h4>Batas Cakupan</h4><p>Mengilustrasikan efisiensi berbagi keluaran yang sebelumnya dikenalkan pada Bab 16.E.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik minimasi K-map (Bab 13) dengan trik rekayasa logika berbagi sinyal (Bab 16.E). Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5 &amp; Unit 7; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3–12.4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi siaga `000` sehingga salah menulis $A = \bar{U}$ (yang membuat alarm berbunyi terus saat sakelar belum ditekan).</p>
  </details>

  <details>
  <summary><h3>E. Validasi keamanan dengan SAT/CNF terhadap syarat kunci kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi spesifikasi kunci kombinasi menggunakan metode klausa CNF dan propagasi satuan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan syarat keselamatan (misalnya 'pintu tidak boleh terbuka dan alarm berbunyi bersamaan') ke klausa CNF lalu membuktikan tidak adanya celah konflik.</p>
  <h4>Poin bahasan</h4><p>Syarat keselamatan: $\neg(U \land A) \equiv (\neg U \lor \neg A)$. Uji apakah himpunan klausa definisi $U \leftrightarrow (S_2 \land S_0)$, $A \leftrightarrow (\neg U \land (S_2 \lor S_1 \lor S_0))$, dan negasi keselamatan $(U \land A)$ bersifat UNSAT.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi formal berbasis SAT: sifat aman terjamin $\iff (\text{Model} \land \neg\text{Aman})$ bernilai UNSAT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis asumsi pelanggaran ($U = 1$ dan $A = 1$) sebagai klausa satuan, jalankan propagasi satuan pada definisi $A$: jika muncul kontradiksi $\square$, maka pelanggaran mustahil terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan terjadi pelanggaran $U = 1$ dan $A = 1$. Dari definisi $A \to \neg U$, tambahkan klausa $(\neg A \lor \neg U)$. Propagasi $A = 1$ memaksa $\neg U = 1$, bertentangan langsung dengan klausa satuan $U = 1 \implies \square$ (UNSAT). Maka sistem terbukti aman secara matematis. Latihan: Buktikan dengan propagasi satuan bahwa tidak mungkin $U = 1$ saat $S_2 = 0$ pada model $U = S_2 \land S_0$. Kunci: Tambahkan klausa $(\neg U \lor S_2)$, $U$, dan $\neg S_2$; dari $U=1$ diperoleh $S_2=1$, konflik dengan $\neg S_2$ ($\square$, UNSAT).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan verifikasi formal ini menjadi jembatan alami menuju mata kuliah Verifikasi Perangkat Keras &amp; Logika Komputasi.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan modul komputasi SAT Bab 17.A–B ke dalam proyek perangkat keras Bab 18. Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5 &amp; Unit 7; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3–12.4.</p>
  <h4>Kesalahan umum</h4><p>Menguji $(Model \land Aman)$ bukan $(Model \land \neg Aman)$ saat ingin membuktikan bahwa kondisi aman berlaku untuk <em>semua</em> kombinasi input.</p>
  </details>

  <details>
  <summary><h3>F. Sintesis akhir buku dan daftar periksa produksi fungsi Boolean</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 07 dengan satu alur kerja 6 langkah dari spesifikasi bahasa alami hingga verifikasi rangkaian akhir dan daftar periksa komprehensif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengerjakan proyek perancangan fungsi Boolean 2–4 variabel dari awal sampai akhir secara mandiri dan teruji.</p>
  <h4>Poin bahasan</h4><p>Alur 6 langkah: (1) definisi variabel &amp; arti $0/1$; (2) tabel kebenaran &amp; identifikasi don't-care; (3) notasi $\Sigma m/\Pi M$; (4) minimasi (Aljabar / K-map / Quine-McCluskey); (5) konversi implementasi (AND-OR, NAND-NAND, NOR-NOR, atau CNF-SAT); (6) verifikasi titik uji dan klausa keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 6 langkah baku untuk setiap proyek logika kombinasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti keenam langkah secara berurutan; setiap kali selesai menyederhanakan atau mengonversi gerbang, selalu lakukan pembacaan balik ke tabel kebenaran asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpadu: Sebuah mesin penyeleksi paket memiliki 3 sensor $(B, T, L)$ dengan $B=1$ berat berlebih, $T=1$ tinggi berlebih, $L=1$ label rusak. Paket ditolak ($R=1$) jika label rusak atau (berat dan tinggi sama-sama berlebih). Diperoleh $R = \Sigma m(1, 3, 5, 6, 7) = \Pi M(0, 2, 4)$; K-map memberi SOP minimal $R = L + BT$ (1 AND + 1 OR) dan NAND-NAND $R = \overline{\bar{L} \cdot \overline{BT}}$. Uji ekstrem: $(0,0,0) \to 0$ (lolos), $(1,1,0) \to 1$ (tolak), $(0,0,1) \to 1$ (tolak). Latihan akhir buku: Mesin kopi menyalakan peringatan ($W=1$) jika air habis ($A=1$) atau biji kopi habis ($K=1$) selama mesin aktif ($M=1$). Tuliskan $\Sigma m$, SOP minimal, dan ekspresi NAND-NAND untuk $W(M, A, K)$. Kunci: $W = \Sigma m(5, 6, 7)$; SOP minimal $W = MA + MK$; NAND-NAND $W = \overline{\overline{MA} \cdot \overline{MK}}$ (3 gerbang NAND 2-input).</p>
  <h4>Batas Cakupan</h4><p>Menjadi penutup resmi Buku 07 dan akhir rumpun 01. Logika Proposisional sebelum melangkah ke rumpun 02. Logika Predikat dan Inferensi.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur belajar Buku 07 dari Bab 1 (literal) hingga Bab 18 (sistem terpadu). Sumber: Roth &amp; Kinney (2014), Fundamentals of Logic Design, Unit 5 &amp; Unit 7; Rosen (2019), Discrete Mathematics and Its Applications, Bab 12.3–12.4.</p>
  <h4>Kesalahan umum</h4><p>Melompati langkah definisi biner dan verifikasi balik sehingga hasil rangkaian tampak ringkas tetapi terbalik logikanya di lapangan.</p>
  </details>

</details>
