<h1>Kuantor Bersarang dan Negasi Kalimat Berkuantor</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas kuantor bersarang ($\forall x\,\forall y$, $\exists x\,\exists y$, $\forall x\,\exists y$, $\exists x\,\forall y$), pengaruh urutan kuantor terhadap nilai kebenaran, negasi kalimat berkuantor majemuk (hukum De Morgan untuk kuantor), penerjemahan kalimat bersarang, pemakaian implikasi dan konjungsi sebagai pembatas domain, domain kosong, relasi ekuivalen, pembacaan pernyataan matematis, serta kajian kasus jadwal kelas. Kuantor tunggal dasar menjadi milik <em>Buku 09</em>; aturan inferensi berkuantor (UI, UG, EI, EG) menjadi milik <em>Buku 13</em>; dan penerapan negasi pada definisi limit $\varepsilon$-$\delta$ menjadi milik cabang <em>Calculus Buku 03</em>.</p>

<p><strong>Konvensi Notasi:</strong> Variabel domain ditulis $x, y, z$; domain semesta ditulis $D$ atau himpunan baku ($\mathbb{N}, \mathbb{Z}, \mathbb{R}$); predikat biner ditulis $P(x, y), Q(x, y)$. Nilai kebenaran dinyatakan dalam pasangan <strong>B</strong> (Benar) dan <strong>S</strong> (Salah).</p>

<p><strong>Daftar Sumber Utama:</strong></p>
<ul>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.), Ch. 1.4–1.5. McGraw-Hill. (<a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">PDF</a>)</li>
  <li>University of Hawaiʻi, ICS 141. <em>Section 1.5: Nested Quantifiers</em>. (<a href="http://courses.ics.hawaii.edu/ReviewICS141/morea/predicate-logic/NestedQuantifiers-QA.pdf">PDF</a>)</li>
  <li>Piñeiro, J., Bronx Community College (CUNY). <em>Lecture 5: Nested Quantifiers</em>. (<a href="https://fsw01.bcc.cuny.edu/jorge.pineiro/Lecture%205%20Nested%20quantifiers.pdf">PDF</a>)</li>
  <li>Nakhleh, L., Rice University. <em>COMP 182: Sets, Propositional Logic, Predicates, and Quantifiers</em>. (<a href="https://www.cs.rice.edu/~nakhleh/COMP182/Logic.pdf">PDF</a>)</li>
  <li>Stanford Encyclopedia of Philosophy. <em>Classical Logic</em>. (<a href="https://plato.stanford.edu/entries/logic-classical/">Web</a>)</li>
</ul>

<details>
<summary><h2>Bab 1: Kuantor bersarang</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan konsep dua kuantor yang berada dalam cakupan satu sama lain, cara membacanya dari kiri ke kanan (luar ke dalam), serta gambaran awal perbedaan pola 'setiap-ada' dan 'ada-setiap'.</p>
  <details>
  <summary><h3>A. Dua kuantor berturut dalam satu predikat</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bentuk $Q_1 x\, Q_2 y\, P(x, y)$ ketika satu kuantor terletak di dalam cakupan kuantor lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kuantor dalam cakupan kuantor lain dari dua kalimat berkuantor yang terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi kuantor luar ($Q_1 x$) dan kuantor dalam ($Q_2 y$) pada predikat dua variabel $P(x, y)$.</li>
    <li>Memandang ekspresi dalam $\exists y\, P(x, y)$ sebagai satu fungsi proposisional baru $R(x)$.</li>
    <li>Menghitung jumlah variabel bebas yang tersisa (harus nol agar menjadi proposisi bernilai B/S).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantor bersarang (<em>nested quantifiers</em>) terjadi apabila satu kuantor berada di dalam ruang lingkup (<em>scope</em>) kuantor lainnya, seperti $\forall x\, \exists y\, P(x, y) \equiv \forall x\, R(x)$ dengan $R(x) \equiv \exists y\, P(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: (1) identifikasi domain masing-masing variabel, (2) bungkus kuantor dalam sebagai predikat $R(x)$, (3) evaluasi kuantor luar atas $R(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{Z}$, kalimat $\forall x\, \exists y\, (x + y = 0)$ memiliki $R(x) \equiv \exists y\, (x + y = 0)$. Untuk $x = 7$, pilih $y = -7$ sehingga $7 + (-7) = 0$ (B). Karena tiap $x \in \mathbb{Z}$ memiliki $y = -x$, kalimat bernilai B. Latihan: Tentukan mana kuantor luar dan predikat dalam pada $\exists m\, \forall n\, (m \le n)$ di domain $\mathbb{N}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua kuantor berturut; penggunaan tiga kuantor atau lebih diperkenalkan sebagai perluasan pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan materi kuantor tunggal dari Buku 09. (Sumber: Rosen 2019, Ch. 1.5; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua kuantor berturut bekerja independen tanpa ketergantungan variabel dalam terhadap variabel luar.</p>
  </details>
  <details>
  <summary><h3>B. Membaca kuantor bersarang dari luar ke dalam</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan evaluasi baku dari kiri (luar) ke kanan (dalam) seperti perulangan bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan makna kalimat berkuantor bersarang dengan analogi dua lapis perulangan (<em>nested loop</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun urutan pemilihan nilai: nilai $x$ dipilih lebih dahulu, baru nilai $y$ dipilih dengan mengetahui $x$.</li>
    <li>Membandingkan peran dua pemain: 'Lawan' memilih variabel $\forall$ dan 'Anda' memilih variabel $\exists$.</li>
    <li>Memastikan tanda kurung ruang lingkup terbaca jelas sebelum mengevaluasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $Q_1 x\, Q_2 y\, P(x, y)$, pilihan nilai variabel terikat $y$ boleh bergantung pada nilai $x$ yang sudah dipilih lebih dahulu, tetapi tidak sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang sebagai kalimat bertingkat: 'Untuk [kuantor luar $x$], berlaku [kuantor dalam $y$, sedemikian sehingga $P(x, y)$]'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baca $\forall x \in \mathbb{R}\, \exists y \in \mathbb{R}\, (y^2 = x)$. Dari luar: 'Pilih sembarang $x \in \mathbb{R}$ terlebih dahulu.' Ambil $x = -4$. Dari dalam: 'Apakah ada $y \in \mathbb{R}$ dengan $y^2 = -4$?' Tidak ada, karena $y^2 \ge 0$. Jadi pernyataan bernilai S. Latihan: Evaluasi ulang kalimat yang sama bila domain diganti menjadi $x \in [0, \infty)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan interpretasi standar logika orde pertama klasik; semantik permainan formal tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan urutan kuantor di Bab 2. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca dari kanan ke kiri sehingga variabel yang bergantung justru dianggap dipilih lebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Contoh awal pola setiap-ada ($\forall x\, \exists y\, P(x, y)$)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi di mana setiap anggota $x$ cukup memiliki pasangan $y$ sendiri yang boleh berbeda-beda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh konkret dan membuktikan nilai kebenaran pola $\forall x\, \exists y\, P(x, y)$ pada domain bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan bahwa pasangan $y$ untuk $x_1$ boleh berbeda dari pasangan $y$ untuk $x_2$.</li>
    <li>Menulis fungsi saksi $y = f(x)$ yang memenuhi $P(x, f(x))$ untuk tiap $x$.</li>
    <li>Menguji apakah ada satu nilai $x$ yang gagal menemukan pasangan $y$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan $\forall x\, \exists y\, P(x, y)$ bernilai B jika dan hanya jika untuk setiap $x \in D$, himpunan $\{y \in D \mid P(x, y)\}$ tidak kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan B, nyatakan $y$ sebagai rumus dari $x$ (misal $y = x + 1$) dan periksa $y \in D$. Untuk membuktikan S, cukup berikan satu $x_0$ yang tidak punya pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{N} = \{1, 2, 3, \dots\}$, uji $\forall x\, \exists y\, (y > x)$. Untuk setiap $x \in \mathbb{N}$, pilih $y = x + 1 \in \mathbb{N}$ sehingga $x + 1 > x$ (B). Jadi pernyataan bernilai B. Latihan: Uji $\forall x \in \mathbb{Z}\, \exists y \in \mathbb{Z}\, (2y = x)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam mengenai fungsi saksi Skolem berada di luar cakupan Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 5 (*Pola setiap ada*). (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut satu nilai $y$ yang sama harus cocok bagi seluruh $x$.</p>
  </details>
  <details>
  <summary><h3>D. Contoh awal pola ada-setiap ($\exists y\, \forall x\, P(x, y)$)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali syarat yang jauh lebih ketat: harus ada satu nilai tunggal $y$ yang bekerja untuk semua $x$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pola $\exists y\, \forall x\, P(x, y)$ dengan mencari satu saksi tunggal (<em>single witness</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan bahwa $y$ dipilih satu kali di awal sebelum $x$ berubah-ubah.</li>
    <li>Menghubungkan contoh klasik: elemen identitas penjumlahan ($0$) dan elemen identitas perkalian ($1$).</li>
    <li>Menguji kegagalan bila tidak ada satu konstanta pun yang berlaku universal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan $\exists y\, \forall x\, P(x, y)$ bernilai B jika dan hanya jika terdapat minimal satu konstanta $y_0 \in D$ sehingga $P(x, y_0)$ bernilai B untuk setiap $x \in D$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu kandidat tetap $y_0$ (biasanya $0, 1$, atau nilai batas domain), lalu substitusikan $y_0$ dan periksa apakah predikat benar tanpa memandang $x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{R}$, uji $\exists y\, \forall x\, (x + y = x)$. Pilih $y_0 = 0 \in \mathbb{R}$; untuk setiap $x \in \mathbb{R}$, berlaku $x + 0 = x$ (B). Jadi pernyataan bernilai B. Latihan: Uji apakah $\exists y \in \mathbb{N}\, \forall x \in \mathbb{N}\, (y \le x)$ bernilai B atau S pada $\mathbb{N} = \{1, 2, 3, \dots\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan inferensi penarikan saksi (<em>existential instantiation</em>) yang berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 6 (*Pola ada setiap*). (Sumber: Rosen 2019, Ch. 1.5; Rice COMP 182).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti nilai $y$ setiap kali nilai $x$ diganti.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tabel empat kombinasi dua kuantor</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kapan $\forall\forall, \forall\exists, \exists\forall, \exists\exists$ bernilai B dan kapan bernilai S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kriteria benar dan salah untuk keempat susunan dua kuantor pada satu predikat $P(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel 4 baris yang memuat kalimat kondisi B dan kalimat kondisi S.</li>
    <li>Menghubungkan setiap kolom kondisi S ke negasi logisnya sebagai pemanasan Bab 7.</li>
    <li>Mempraktikkan keempat susunan pada domain hingga $D = \{1, 2\}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pola dasar: (1) $\forall x\,\forall y\, P$: B bila semua pasangan B; (2) $\forall x\,\exists y\, P$: B bila tiap $x$ punya minimal satu $y$; (3) $\exists x\,\forall y\, P$: B bila ada satu $x$ untuk semua $y$; (4) $\exists x\,\exists y\, P$: B bila ada minimal satu pasangan $(x, y)$ yang B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada domain hingga $D = \{a, b\}$, petakan $P(x, y)$ ke matriks $2 \times 2$: $\forall x\,\exists y$ berarti tiap baris memuat minimal satu B; $\exists y\,\forall x$ berarti ada minimal satu kolom berisi seluruh B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $P(x, y)$ di $D = \{1, 2\}$ bernilai B hanya untuk $(1, 2)$ dan $(2, 1)$. Matriks baris-kolom: baris 1 = [S, B], baris 2 = [B, S]. Maka $\forall x\,\forall y\, P$ = S, $\forall x\,\exists y\, P$ = B (tiap baris punya B), $\exists x\,\forall y\, P$ = S (tak ada baris penuh B), dan $\exists x\,\exists y\, P$ = B. Latihan: Tentukan nilai keempat pola jika $P(x, y)$ bernilai B hanya pada $(1, 1)$ dan $(1, 2)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi matriks hanya dipakai untuk domain hingga kecil sebagai alat bantu intuisi.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi bagi seluruh Bab 2–6 dan Bab 15. (Sumber: Rosen 2019, Ch. 1.5, Table 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan baris 'ada satu baris penuh B' dengan 'setiap baris punya minimal satu B'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Urutan kuantor mempengaruhi arti</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kapan dua kuantor dapat ditukar tanpa mengubah makna (sejenis) dan kapan penukaran kuantor mengubah nilai kebenaran secara drastis (berbeda jenis).</p>
  <details>
  <summary><h3>A. Mengapa $\forall x\, \exists y\, P(x, y)$ tidak sama dengan $\exists y\, \forall x\, P(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketergantungan variabel: pada $\forall x\,\exists y$, $y$ boleh bergantung pada $x$; pada $\exists y\,\forall x$, $y$ harus konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara formal maupun dengan contoh numerik bahwa $\forall x\,\exists y\, P(x, y) \not\equiv \exists y\,\forall x\, P(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji predikat aritmetika $x + y = 0$ pada $\mathbb{R}$.</li>
    <li>Menguji predikat pertidaksamaan $x < y$ pada $\mathbb{Z}$.</li>
    <li>Menunjukkan bahwa $\exists y\,\forall x\, P(x, y)$ lebih kuat daripada $\forall x\,\exists y\, P(x, y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi satu arah selalu berlaku: $\exists y\,\forall x\, P(x, y) \to \forall x\,\exists y\, P(x, y)$ adalah valid (jika satu $y_0$ berlaku bagi semua $x$, maka tiap $x$ tinggal memakai $y_0$), tetapi konversnya tidak berlaku umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membedakan dua kalimat: (1) uji apakah satu konstanta $y_0$ bekerja untuk semua $x$, (2) uji apakah kita bisa menulis rumus $y = f(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}$, $P(x, y): x < y$. Kalimat $\forall x\,\exists y\,(x < y)$ bernilai B (ambil $y = x + 1$). Namun $\exists y\,\forall x\,(x < y)$ bernilai S karena tidak ada bilangan bulat terbesar yang melampaui semua $x$ (jika diusulkan $y_0$, ambil $x = y_0$ sehingga $y_0 < y_0$ salah). Latihan: Bandingkan kedua urutan untuk $P(x, y): x \cdot y = 0$ pada $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal implikasi satu arah menggunakan aturan inferensi ada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.E dan memperkuat pembedaan Bab 5 vs. Bab 6. (Sumber: Rosen 2019, Ch. 1.5; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menukar posisi dua kuantor yang berbeda jenis hanya mengubah gaya bahasa tanpa mengubah nilai kebenaran.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa kuantor sejenis boleh ditukar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat komutatif pada pasangan $\forall x\,\forall y$ dan pasangan $\exists x\,\exists y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hukum pertukaran kuantor sejenis dengan tepat dan mengenali syaratnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan kesetaraan $\forall x\,\forall y\, P(x, y) \equiv \forall y\,\forall x\, P(x, y)$.</li>
    <li>Menjelaskan kesetaraan $\exists x\,\exists y\, P(x, y) \equiv \exists y\,\exists x\, P(x, y)$.</li>
    <li>Menekankan syarat penting: tidak ada kuantor jenis lain yang menyelip di antara keduanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pertukaran kuantor sejenis berlaku apabila dua kuantor sejenis berdampingan langsung: $\forall x\,\forall y\, P(x, y) \equiv \forall y\,\forall x\, P(x, y)$ dan $\exists x\,\exists y\, P(x, y) \equiv \exists y\,\exists x\, P(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menukar $Q_1 x$ dan $Q_2 y$, pastikan keduanya sama-sama $\forall$ atau sama-sama $\exists$ serta berdampingan tanpa diselipi kuantor lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, $\forall x\,\forall y\,(x + y = y + x)$ dan $\forall y\,\forall x\,(x + y = y + x)$ sama-sama bernilai B. Demikian pula $\exists x\,\exists y\,(x^2 + y^2 = 5)$ dan $\exists y\,\exists x\,(x^2 + y^2 = 5)$ sama-sama B (misal $x=1, y=2$). Latihan: Apakah $\forall x\,\exists y\,\forall z\, P(x, y, z)$ boleh ditukar menjadi $\forall z\,\exists y\,\forall x\, P(x, y, z)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada domain tetap yang tidak bergantung pada variabel luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar Bab 3 dan Bab 4. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $\forall x$ dan $\forall z$ melompati $\exists y$ yang berada di tengah sehingga ketergantungan $y$ terhadap $x$ dan $z$ berubah.</p>
  </details>
  <details>
  <summary><h3>C. Analogi bahasa sehari-hari untuk urutan kuantor</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalimat seperti 'Setiap orang menyukai seseorang' dari 'Ada seseorang yang disukai semua orang'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan nuansa kalimat alami ke urutan kuantor yang tepat tanpa tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganalisis pasangan kalimat 'Setiap kota memiliki bandara' vs. 'Ada satu bandara yang berada di setiap kota'.</li>
    <li>Menganalisis pasangan kalimat 'Setiap kunci membuka satu pintu' vs. 'Ada satu pintu yang dibuka semua kunci'.</li>
    <li>Mengenali ambiguitas kalimat pasif dalam bahasa Indonesia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola alami 'Setiap $A$ [relasi] suatu $B$' biasanya bermakna $\forall x\,\exists y\, R(x, y)$, sedangkan 'Ada satu $B$ yang [relasi] oleh semua $A$' bermakna $\exists y\,\forall x\, R(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah benda $B$ boleh berbeda-beda untuk tiap $A$ (pakai $\forall\exists$) atau wajib satu benda tunggal (pakai $\exists\forall$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal domain siswa = {Ani, Budi} dan buku = {Novel, Komik}. Jika Ani meminjam Novel dan Budi meminjam Komik, maka 'Setiap siswa meminjam suatu buku' ($\forall x\,\exists y\, P(x, y)$) bernilai B, sedangkan 'Ada satu buku yang dipinjam semua siswa' ($\exists y\,\forall x\, P(x, y)$) bernilai S. Latihan: Buatlah satu kasus nyata pada domain mahasiswa dan mata kuliah di mana $\exists y\,\forall x$ bernilai S tetapi $\forall x\,\exists y$ bernilai B!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pragmatika linguistik tingkat lanjut; fokus pada representasi logika predikat baku.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konteks translasi di Bab 8. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'Semua orang memiliki ibu' sebagai $\exists y\,\forall x\, M(y, x)$ seolah semua manusia beribu satu orang yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Dampak pergantian domain terhadap perbandingan urutan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana kalimat $\exists y\,\forall x\, P(x, y)$ bisa berubah dari S menjadi B saat domain dipersempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi ulang pasangan urutan kuantor ketika domain diubah antara $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan $\exists y\,\forall x\,(y \le x)$ pada $\mathbb{Z}$ (S) vs. $\mathbb{N} = \{1, 2, 3, \dots\}$ (B, dengan $y=1$).</li>
    <li>Membandingkan $\forall x\,\exists y\,(x \cdot y = 1)$ pada $\mathbb{Z}$ (S) vs. $\mathbb{R} \setminus \{0\}$ (B).</li>
    <li>Menegaskan bahwa nilai kebenaran kuantor tidak bermakna tanpa domain yang jelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kebenaran kalimat berkuantor bergantung pada pasangan (rumus, domain). Mengubah domain dapat mengubah hasil $\forall x\,\exists y$ maupun $\exists y\,\forall x$ secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan domain tepat di samping kuantor atau di awal soal sebelum mengevaluasi pasangan saksi/penyangkal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\forall x\,\exists y\,(x = 2y)$. Pada domain $\mathbb{R}$, kalimat B (pilih $y = x/2$). Pada domain $\mathbb{Z}$, kalimat S (ambil $x = 3$, tidak ada $y \in \mathbb{Z}$ dengan $2y = 3$). Latihan: Uji $\exists y\,\forall x\,(x \ge y)$ pada domain $\mathbb{N}$ dan pada domain $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas domain non-kosong; kasus domain kosong diulas khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kewaspadaan domain dari Buku 09 ke Bab 11. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal nilai kebenaran sebuah rumus tanpa memeriksa apakah saksi berada di dalam domain yang diminta.</p>
  </details>
  <details>
  <summary><h3>E. Membuktikan ketidaksamaan dua urutan dengan satu model kecil</h3></summary>
  <p><strong>Catatan:</strong> Membangun domain kecil 2 elemen sebagai cara tercepat membuktikan bahwa dua urutan kuantor tidak ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang model hingga 2 elemen di mana $\forall x\,\exists y\, P(x, y)$ bernilai B tetapi $\exists y\,\forall x\, P(x, y)$ bernilai S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan domain $D = \{a, b\}$ dan menentukan nilai B/S untuk 4 pasangan terurut.</li>
    <li>Menunjukkan dengan matriks identitas bahwa $\forall x\,\exists y$ = B dan $\exists y\,\forall x$ = S.</li>
    <li>Menyimpulkan ketidakekuivalenan logis dari satu model pembeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua formula logika dikatakan tidak ekuivalen ($A \not\equiv B$) bila terdapat minimal satu model (domain + tafsir predikat) yang memberi nilai B pada salah satunya dan S pada lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memisahkan $\forall x\,\exists y\, P(x, y)$ dan $\exists y\,\forall x\, P(x, y)$, gunakan relasi kesamaan $P(x, y) \equiv (x = y)$ pada domain $D = \{a, b\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil $D = \{0, 1\}$ dan $P(x, y): (x = y)$. Pasangan benar hanya $(0, 0)$ dan $(1, 1)$. Cek $\forall x\,\exists y\,(x=y)$: untuk $0$ ada $0$, untuk $1$ ada $1$ $\to$ B. Cek $\exists y\,\forall x\,(x=y)$: jika $y=0$, gagal pada $x=1$; jika $y=1$, gagal pada $x=0$ $\to$ S. Latihan: Cari satu relasi $Q(x, y)$ pada $D = \{0, 1\}$ yang membuat keduanya bernilai B!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori model formal tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan teknik contoh penyangkal pada Bab 14 dan Bab 16. (Sumber: Stanford Encyclopedia of Philosophy, <em>Classical Logic</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan $\forall x\,\exists y\, P \not\equiv \exists y\,\forall x\, P$ menggunakan domain 1 elemen (karena pada 1 elemen keduanya selalu identik!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kuantor universal ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada pola $\forall x\,\forall y\, P(x, y)$: artinya berlaku untuk seluruh pasangan $(x, y)$, metode pembuktian dengan variabel sembarang, dan cara meruntuhkannya dengan satu pasangan penyangkal.</p>
  <details>
  <summary><h3>A. Makna $\forall x\,\forall y\, P(x, y)$ pada seluruh pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kuantor universal ganda sebagai pernyataan atas produk Kartesius $D_x \times D_y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah pasangan yang harus diperiksa pada domain hingga dan menafsirkan maknanya pada domain tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan hubungan $\forall x\,\forall y\, P(x, y)$ dengan seluruh anggota $D_x \times D_y$.</li>
    <li>Membedakan pasangan $(x, y)$ dengan $x = y$ yang ikut diperiksa kecuali secara eksplisit dikecualikan.</li>
    <li>Mengilustrasikan contoh sifat aljabar dasar seperti komutatif dan distributif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat $\forall x \in D_x\, \forall y \in D_y\, P(x, y)$ bernilai B jika dan hanya jika $P(x, y)$ bernilai B untuk setiap pasangan terurut $(x, y) \in D_x \times D_y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika domain hingga berukuran $|D_x| = m$ dan $|D_y| = n$, maka total kasus yang wajib bernilai B adalah $m \times n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{1, 2\}$, uji $\forall x\,\forall y\,(x + y \ge 2)$. Keempat pasangan: $(1,1) \to 2 \ge 2$ (B), $(1,2) \to 3 \ge 2$ (B), $(2,1) \to 3 \ge 2$ (B), $(2,2) \to 4 \ge 2$ (B). Hasil: B. Latihan: Jika $D = \{0, 1, 2\}$, berapa banyak pasangan yang harus diuji pada $\forall x\,\forall y\,(x \cdot y \ge 0)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi formal produk Kartesius diulas lebih lengkap pada rumpun Teori Himpunan (Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.B tentang sifat tukar kuantor sejenis. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji pasangan dengan $x \neq y$ padahal rumus tidak memuat syarat $x \neq y$.</p>
  </details>
  <details>
  <summary><h3>B. Mengecualikan pasangan sama ($x \neq y$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan implikasi sebagai pagar syarat agar sifat hanya diuji pada dua elemen berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis pernyataan 'untuk setiap dua elemen berbeda' dengan notasi $\forall x\,\forall y\,((x \neq y) \to P(x, y))$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan mengapa konjungsi $(x \neq y) \land P(x, y)$ keliru dipakai di bawah $\forall x\,\forall y$.</li>
    <li>Menguji pasangan $(x, x)$ pada implikasi: anteseden S membuat implikasi bernilai B secara hampa.</li>
    <li>Menerapkan pada contoh jarak dua titik berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ungkapan 'untuk setiap $x$ dan $y$ yang berbeda berlaku $P(x, y)$' ditulis $\forall x\,\forall y\,((x \neq y) \to P(x, y))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan panah $\to$ (bukan $\land$) untuk menempelkan syarat $x \neq y$ di bawah kuantor universal ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{R}$, jarak dua titik berbeda selalu positif: $\forall x\,\forall y\,((x \neq y) \to |x - y| > 0)$. Saat $x = y$, anteseden $(x \neq y)$ bernilai S sehingga implikasi B; saat $x \neq y$, $|x - y| > 0$ bernilai B. Latihan: Uji apakah $\forall x\,\forall y\,((x \neq y) \land |x - y| > 0)$ bernilai B atau S pada $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan implikasi dengan pembatas domain diperdalam di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 04 (implikasi) dengan kuantor bersarang. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,\forall y\,((x \neq y) \land P(x, y))$ yang langsung gugur begitu memilih $x = y$.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun contoh penyangkal untuk $\forall x\,\forall y\, P(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu pasangan tunggal $(x_0, y_0)$ yang melanggar $P$ sudah cukup membantah seluruh klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari dan memverifikasi satu pasangan penyangkal untuk pernyataan universal ganda yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari pasangan khusus (nol, negatif, pecahan, atau batas domain) yang berpotensi mematahkan predikat.</li>
    <li>Menghitung kedua sisi pertidaksamaan atau persamaan secara eksplisit untuk pasangan $(x_0, y_0)$.</li>
    <li>Menegaskan kaitan dengan negasi $\exists x\,\exists y\,\neg P(x, y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan $\forall x\,\forall y\, P(x, y)$ bernilai S jika dan hanya jika terdapat minimal satu pasangan $(x_0, y_0) \in D_x \times D_y$ sehingga $P(x_0, y_0)$ bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bantahan: (1) usulkan nilai spesifik $x_0$ dan $y_0$, (2) pastikan keduanya anggota domain, (3) hitung nilai predikat hingga jelas S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\forall x \in \mathbb{R}\,\forall y \in \mathbb{R}\,((x + y)^2 = x^2 + y^2)$. Ambil $x_0 = 1, y_0 = 2 \in \mathbb{R}$. Ruas kiri: $(1 + 2)^2 = 9$. Ruas kanan: $1^2 + 2^2 = 5$. Karena $9 \neq 5$, pernyataan bernilai S. Latihan: Berikan satu pasangan penyangkal pada $\mathbb{Z}$ untuk $\forall x\,\forall y\,(x - y = y - x)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup strategi pembuktian umum dengan induksi (dibahas di rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan teknik bukti singkat pada Bab 16. (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyanggah klaim universal ganda hanya dengan mengatakan 'tidak selalu sama' tanpa menyebut pasangan angka konkret.</p>
  </details>
  <details>
  <summary><h3>D. Pasangan variabel dengan dua domain berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menangani $\forall x \in A\, \forall y \in B\, P(x, y)$ ketika himpunan $A$ dan $B$ tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi universal ganda atas dua himpunan berbeda dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga asal domain tiap variabel ($x \in A$, $y \in B$) tanpa tertukar.</li>
    <li>Menghitung kasus produk $A \times B$ yang mungkin asimetris.</li>
    <li>Menerapkan pada contoh himpunan bilangan ganjil dan genap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\forall x \in A\,\forall y \in B\, P(x, y)$, penukaran menjadi $\forall y \in B\,\forall x \in A\, P(x, y)$ tetap sah selama masing-masing variabel tetap terikat ke domain asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Labeli domain secara eksplisit tepat setelah nama variabel: $\forall x \in A\,\forall y \in B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $A = \{2, 4, 6\}$ (genap) dan $B = \{1, 3, 5\}$ (ganjil). Uji $\forall x \in A\,\forall y \in B\,(x + y \text{ ganjil})$. Total $3 \times 3 = 9$ pasangan: misalnya $2+1=3, 4+3=7, 6+5=11$, semuanya ganjil (B). Latihan: Apakah $\forall x \in A\,\forall y \in B\,(x \cdot y \text{ genap})$ juga bernilai B?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai himpunan bilangan dasar; definisi operasi himpunan formal berada di Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk studi kasus jadwal (domain dosen & ruang) di Bab 18. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $x$ dan $y$ tanpa ikut memindahkan label domain $A$ dan $B$.</p>
  </details>
  <details>
  <summary><h3>E. Sifat aljabar dan ketidaksamaan dalam bentuk $\forall x\,\forall y$</h3></summary>
  <p><strong>Catatan:</strong> Menulis ulang aksioma dan identitas matematika populer memakai kuantor universal ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat sifat aljabar menjadi notasi $\forall x\,\forall y$ dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutatif penjumlahan/perkalian: $\forall x\,\forall y\,(x + y = y + x)$.</li>
    <li>Sifat hasil kali nol: $\forall x\,\forall y\,(xy = 0 \leftrightarrow (x = 0 \lor y = 0))$.</li>
    <li>Menghindari pemakaian kuantor tunggal ketika ada dua huruf bebas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap identitas aljabar yang memuat dua huruf bebas $x, y$ secara implisit membawa kuantor universal ganda $\forall x\,\forall y$ di depannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi semua variabel huruf pada identitas, tentukan domainnya (misal $\mathbb{R}$), lalu tambahkan $\forall$ di depan setiap huruf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Untuk semua bilangan real $x, y$, berlaku $|xy| = |x|\cdot|y|$' ditulis $\forall x \in \mathbb{R}\,\forall y \in \mathbb{R}\,(|xy| = |x||y|)$. Uji cepat $x=-3, y=4$: $|-12| = 12$ dan $|-3||4| = 3 \cdot 4 = 12$ (B). Latihan: Tuliskan sifat 'kuadrat selisih sama dengan selisih kuadrat ditambah suku silang' dalam notasi $\forall x\,\forall y$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal aksioma lapangan real tidak dilakukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk Bab 13 (*Membaca pernyataan matematis*). (Sumber: Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan syarat $y \neq 0$ ketika memformalkan sifat pembagian $\forall x\,\forall y\,((y \neq 0) \to (x/y) \cdot y = x)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kuantor eksistensial ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pola $\exists x\,\exists y\, P(x, y)$: syarat minimal satu pasangan saksi, perbedaan dengan syarat dua objek berbeda ($x \neq y$), penukaran urutan sejenis, dan cara membuktikan nilai salahnya.</p>
  <details>
  <summary><h3>A. Makna $\exists x\,\exists y\, P(x, y)$ sebagai keberadaan pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan eksistensial ganda sebagai 'ada minimal satu pasangan $(x, y)$ yang memenuhi predikat'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan nilai B sebuah kalimat $\exists x\,\exists y\, P(x, y)$ cukup dengan satu pasangan angka valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan bahwa $x$ dan $y$ boleh bernilai sama kecuali ada syarat $x \neq y$.</li>
    <li>Menekankan bahwa satu saksi pasangan sudah menyelesaikan pembuktian B.</li>
    <li>Menghubungkan dengan sifat pertukaran $\exists x\,\exists y\, P \equiv \exists y\,\exists x\, P$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat $\exists x \in D_x\,\exists y \in D_y\, P(x, y)$ bernilai B jika dan hanya jika terdapat minimal satu pasangan $(x_0, y_0) \in D_x \times D_y$ sehingga $P(x_0, y_0)$ bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan B: sebutkan $x_0$ dan $y_0$, pastikan keduanya anggota domain, lalu verifikasi kebenaran $P(x_0, y_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}$, uji $\exists x\,\exists y\,(x^2 + y^2 = 13)$. Pilih $x_0 = 2, y_0 = 3 \in \mathbb{Z}$. Hitung $2^2 + 3^2 = 4 + 9 = 13$ (B). Jadi pernyataan bernilai B. Latihan: Cari satu pasangan $(x_0, y_0) \in \mathbb{Z}^+$ yang memenuhi $\exists x\,\exists y\,(x^2 - y^2 = 15)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi keberadaan; algoritma sistematis mencari akar persamaan Diophantine di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.B tentang sifat tukar kuantor sejenis. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika $x_0$ dan $y_0$ sama (misal $x_0 = y_0 = 0$), pasangan tersebut tidak sah padahal syarat $x \neq y$ tidak ditulis.</p>
  </details>
  <details>
  <summary><h3>B. Syarat dua objek berbeda pada $\exists x\,\exists y$</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pemakaian konjungsi $\land$ (bukan implikasi $\to$) untuk membatasi kuantor eksistensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat 'terdapat dua bilangan berbeda sedemikian sehingga...' menjadi $\exists x\,\exists y\,((x \neq y) \land P(x, y))$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan bahaya menulis $\exists x\,\exists y\,((x \neq y) \to P(x, y))$ (otomatis B jika $x = y$!).</li>
    <li>Menguji pasangan saksi pada syarat $x \neq y$ dan predikat $P(x, y)$ sekaligus.</li>
    <li>Menerapkan pada klaim 'minimal ada dua solusi berbeda'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ungkapan 'ada dua elemen berbeda yang memenuhi $P$' ditulis $\exists x\,\exists y\,((x \neq y) \land P(x, y))$ (untuk satu properti: $(x \neq y) \land P(x) \land P(y)$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan operator $\land$ untuk memasang pembatas di dalam cakupan $\exists$; periksa kedua syarat (berbeda dan memenuhi $P$) pada saksi Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada dua bilangan bulat berbeda yang kuadratnya sama' ditulis $\exists x \in \mathbb{Z}\,\exists y \in \mathbb{Z}\,((x \neq y) \land (x^2 = y^2))$. Pilih $x_0 = 5, y_0 = -5$: benar $5 \neq -5$ dan $25 = 25$ (B). Latihan: Mengapa $\exists x \in \mathbb{R}\,\exists y \in \mathbb{R}\,((x \neq y) \to (x^2 + y^2 < 0))$ bernilai B secara menyesatkan?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum kuantor dengan implikasi vs. konjungsi dilanjutkan pada Bab 9 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan kontras bagi Bab 3.B. (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda panah $\to$ di dalam $\exists$ sehingga pasangan $(x, x)$ membuat kalimat bernilai B secara palsu.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan $\exists x\,\exists y\, P(x, y)$ bernilai salah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menyangkal eksistensial ganda menuntut pembuktian atas seluruh pasangan $(x, y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa satu contoh gagal tidak cukup untuk membantah $\exists x\,\exists y\, P(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan negasi $\neg(\exists x\,\exists y\, P) \equiv \forall x\,\forall y\,\neg P$.</li>
    <li>Menggunakan sifat paritas, tanda positif/negatif, atau batas nilai untuk menyingkirkan semua pasangan sekaligus.</li>
    <li>Memverifikasi domain hingga kecil dengan memeriksa seluruh pasangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan $\exists x\,\exists y\, P(x, y)$ bernilai S jika dan hanya jika $P(x, y)$ bernilai S untuk setiap pasangan $(x, y) \in D_x \times D_y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen umum (seperti $x^2 \ge 0$ untuk semua $x \in \mathbb{R}$) atau tabel penuh bila domain hingga kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\exists x \in \mathbb{R}\,\exists y \in \mathbb{R}\,(x^2 + y^2 = -1)$. Karena untuk setiap $x, y \in \mathbb{R}$ berlaku $x^2 \ge 0$ dan $y^2 \ge 0$, maka $x^2 + y^2 \ge 0 > -1$. Tidak ada pasangan yang memenuhi; pernyataan bernilai S. Latihan: Buktikan bahwa $\exists x \in \mathbb{Z}\,\exists y \in \mathbb{Z}\,(2x + 4y = 7)$ bernilai S menggunakan argumen genap/ganjil!</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti ketidakmungkinan berlanjut ke Bab 16; metode bukti formal lanjutan di rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.C (membantah universal ganda). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji $(1, 1)$ lalu gagal dan langsung menyimpulkan tidak ada pasangan sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Eksistensial ganda pada domain dua himpunan berbeda</h3></summary>
  <p><strong>Catatan:</strong> Mencari pasangan saksi $(x, y)$ dengan $x \in A$ dan $y \in B$ yang memenuhi syarat bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keberadaan pasangan lintas-himpunan seperti penjumlahan bilangan prima dan komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan $x_0$ benar-benar berasal dari $A$ dan $y_0$ dari $B$.</li>
    <li>Menghindari pertukaran pasangan yang melanggar keanggotaan himpunan.</li>
    <li>Menerapkan pada masalah pasangan sederhana (ukuran, jadwal, nilai).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\exists x \in A\,\exists y \in B\, P(x, y)$, pasangan saksi wajib memenuhi $(x_0, y_0) \in A \times B$ serta $P(x_0, y_0) = \text{B}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar kandidat kecil dari $A$, lalu cari pasangan yang cocok di $B$ hingga satu kecocokan ditemukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $A = \{3, 5, 7\}$ dan $B = \{4, 9, 12\}$. Uji $\exists x \in A\,\exists y \in B\,(x \mid y)$. Pilih $x_0 = 3 \in A$ dan $y_0 = 12 \in B$; karena $12 = 3 \times 4$, maka $3 \mid 12$ (B). Latihan: Dengan $A, B$ yang sama, uji $\exists x \in A\,\exists y \in B\,(x + y = 10)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan graf bipartit.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.D dan membantu pemahaman Bab 18. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil saksi $(4, 12)$ padahal $4 \notin A$.</p>
  </details>
  <details>
  <summary><h3>E. Menyatakan 'tepat satu' vs. 'minimal dua' dengan $\exists x\,\exists y$</h3></summary>
  <p><strong>Catatan:</strong> Mengenali cara klasik menuliskan jumlah saksi menggunakan kuantor eksistensial ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pernyataan 'minimal dua', 'paling banyak satu', dan 'tepat satu' menggunakan $\exists$ dan $\forall$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Minimal dua': $\exists x\,\exists y\,((x \neq y) \land P(x) \land P(y))$.</li>
    <li>'Paling banyak satu': $\forall x\,\forall y\,((P(x) \land P(y)) \to x = y)$.</li>
    <li>'Tepat satu' ($\exists!x\, P(x)$): gabungan minimal satu dan paling banyak satu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan $\exists! x\, P(x)$ dapat diuraikan menjadi $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$, sedangkan 'minimal dua' memakai $\exists x\,\exists y\,((x \neq y) \land P(x) \land P(y))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi frasa jumlah ('setidaknya dua', 'tepat satu', 'tidak lebih dari satu') sebelum memilih $\exists\exists$ atau $\forall\forall$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{Z}$, 'ada minimal dua akar persamaan $x^2 = 9$' adalah $\exists x\,\exists y\,((x \neq y) \land x^2 = 9 \land y^2 = 9)$. Saksi: $x = 3, y = -3$ (B). Latihan: Tuliskan 'ada tepat satu bilangan bulat $x$ sehingga $2x = 6$' dalam bentuk $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$!</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi $\exists!x$ sudah dikenalkan di Buku 09; di sini difokuskan pada ekspansi dua kuantornya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Buku 09 dengan pola bersarang pada Bab 12 dan Bab 13. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'ada minimal dua' hanya dengan $\exists x\,\exists y\,(P(x) \land P(y))$ tanpa syarat $x \neq y$.</p>
  </details>
  <details>
  <summary><h3>F. Latihan terpadu: membedakan $\forall\forall$ dan $\exists\exists$ pada satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman komparatif kedua pola sejenis pada domain kecil yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pasangan $\forall\forall$ dan $\exists\exists$ pada matriks kebenaran $3 \times 3$ secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menandai apakah seluruh sel matriks B ($\forall\forall$).</li>
    <li>Menandai apakah minimal satu sel matriks B ($\exists\exists$).</li>
    <li>Mengidentifikasi bahwa $\forall\forall$ benar otomatis memaksa $\exists\exists$ benar pada domain tak kosong.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain tak kosong $D$, selalu berlaku $\forall x\,\forall y\, P(x, y) \to \exists x\,\exists y\, P(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa diagonal, baris, dan kolom: satu sel S langsung mematikan $\forall\forall$; satu sel B langsung mengesahkan $\exists\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{1, 2, 3\}$, definisikan $P(x, y): (x + y = 4)$. Pasangan B: $(1,3), (2,2), (3,1)$. Maka $\exists x\,\exists y\, P(x, y)$ = B (ada 3 sel B), tetapi $\forall x\,\forall y\, P(x, y)$ = S (misal $(1,1)$ memberi $2 \neq 4$). Latihan: Uji kedua kalimat untuk $Q(x, y): (x \cdot y \le 9)$ pada $D = \{1, 2, 3\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada domain hingga kecil agar seluruh sel dapat diperiksa manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok kuantor sejenis (Bab 3–4) sebelum masuk kuantor campuran (Bab 5–6). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika ada beberapa sel B sekaligus beberapa sel S maka $\exists\exists$ bernilai S.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pola setiap ada</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mendalam pola $\forall x\,\exists y\, P(x, y)$: bagaimana $y$ dapat berubah mengikuti $x$, cara membangun fungsi saksi, serta cara membantahnya dengan menemukan satu $x_0$ buntu.</p>
  <details>
  <summary><h3>A. Memahami ketergantungan $y$ terhadap $x$ pada $\forall x\,\exists y$</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa dalam $\forall x\,\exists y\, P(x, y)$, pilihan $y$ boleh ditulis sebagai fungsi $y = f(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan nilai saksi $y$ dalam bentuk rumus dari $x$ untuk membuktikan klaim setiap-ada.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan bahwa setelah $x$ ditetapkan, masalah berubah menjadi kuantor eksistensial tunggal $\exists y\, P(x, y)$.</li>
    <li>Menulis fungsi eksplisit seperti $y = -x$, $y = 1/x$, atau $y = x/2$.</li>
    <li>Memeriksa bahwa $f(x)$ selalu jatuh kembali ke dalam domain yang diminta.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi saksi untuk $\forall x \in D_x\,\exists y \in D_y\, P(x, y)$: tentukan aturan $y = f(x)$ sehingga untuk setiap $x \in D_x$ berlaku $f(x) \in D_y$ dan $P(x, f(x))$ bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis 'Ambil sembarang $x \in D_x$', (2) susun rumus $y$ dalam $x$, (3) cek $y \in D_y$, (4) substitusikan ke $P(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, buktikan $\forall x\,\exists y\,(x + y = 5)$. Ambil sembarang $x \in \mathbb{R}$; pilih $y = 5 - x \in \mathbb{R}$. Maka $x + y = x + (5 - x) = 5$ (B). Jadi pernyataan bernilai B. Latihan: Buktikan $\forall x \in \mathbb{Q}\,\exists y \in \mathbb{Q}\,(2y - x = 1)$ dengan menentukan rumus $y$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma pemilihan (<em>axiom of choice</em>) untuk konstruksi tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.C dan Bab 2.A. (Sumber: Rosen 2019, Ch. 1.5; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $y = 1/x$ pada domain $\mathbb{R}$ tanpa menyadari pembagian dengan nol gagal saat $x = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Ketika kasus $x$ perlu dipecah (definisi per cabang)</h3></summary>
  <p><strong>Catatan:</strong> Memilih saksi $y$ yang berbeda rumusnya untuk kondisi $x$ yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun saksi per cabang untuk membuktikan $\forall x\,\exists y\, P(x, y)$ ketika satu rumus tunggal tidak cukup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangani kasus khusus seperti $x = 0$ atau $x < 0$ secara terpisah.</li>
    <li>Memastikan semua cabang saling melengkapi (mencakup seluruh domain $D_x$).</li>
    <li>Memverifikasi kedua cabang memenuhi predikat akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saksi $y = f(x)$ tidak harus berupa satu rumus aljabar tunggal; ia boleh didefinisikan secara sepotong-sepotong (<em>piecewise</em>) asalkan setiap $x \in D_x$ masuk ke salah satu cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi domain $D_x$ menjadi kasus-kasus (misal $x \ge 0$ dan $x < 0$), lalu berikan satu saksi $y$ sah pada tiap kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, uji $\forall x\,\exists y\,(x \cdot y = |x|)$. Jika $x \ge 0$, pilih $y = 1$ (maka $x \cdot 1 = x = |x|$). Jika $x < 0$, pilih $y = -1$ (maka $x \cdot (-1) = -x = |x|$). Keduanya di $\mathbb{R}$, sehingga pernyataan bernilai B. Latihan: Cari saksi per cabang pada $\mathbb{Z}$ untuk $\forall x\,\exists y\,(|x - y| = 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai pemecahan kasus sederhana (2–3 cabang).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan strategi bukti di Bab 16. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek kasus batas $x = 0$ ketika membagi kasus menjadi $x > 0$ dan $x < 0$.</p>
  </details>
  <details>
  <summary><h3>C. Membantah pola $\forall x\,\exists y\, P(x, y)$ dengan satu $x_0$ buntu</h3></summary>
  <p><strong>Catatan:</strong> Menemukan tepat satu nilai $x_0$ yang tidak memiliki pasangan $y$ sama sekali di domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan nilai S bagi kalimat $\forall x\,\exists y\, P(x, y)$ melalui argumen umum terhadap $y$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan bentuk bantahan $\exists x\,\forall y\,\neg P(x, y)$.</li>
    <li>Memilih $x_0$ yang ekstrem (misal $0$, bilangan ganjil, atau bilangan negatif).</li>
    <li>Menunjukkan bahwa tak satu pun $y$ dalam domain dapat memuaskan $P(x_0, y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat $\forall x\,\exists y\, P(x, y)$ bernilai S jika dan hanya jika ada satu $x_0 \in D_x$ sehingga untuk seluruh $y \in D_y$ berlaku $\neg P(x_0, y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bantahan: (1) tetapkan satu angka $x_0 \in D_x$, (2) substitusikan $x_0$ ke $P$, (3) buktikan persamaan/pertidaksamaan sisa mustahil bagi semua $y \in D_y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\forall x \in \mathbb{R}\,\exists y \in \mathbb{R}\,(x \cdot y = 1)$. Pilih $x_0 = 0 \in \mathbb{R}$. Untuk setiap $y \in \mathbb{R}$, diperoleh $0 \cdot y = 0 \neq 1$. Maka tidak ada $y$ yang cocok untuk $x_0 = 0$; pernyataan bernilai S. Latihan: Bantah $\forall x \in \mathbb{N}\,\exists y \in \mathbb{N}\,(y < x)$ pada $\mathbb{N} = \{1, 2, 3, \dots\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bukti non-konstruktif lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung bagi Bab 7 (negasi kuantor bersarang). (Sumber: Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membantah dengan memilih pasangan $(x_0, y_0)$ saja tanpa membuktikan tidak ada $y$ lain yang berhasil.</p>
  </details>
  <details>
  <summary><h3>D. Pola setiap-ada pada relasi invers dan pasangan grafis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan $\forall x\,\exists y\, P(x, y)$ dengan syarat 'setiap baris matriks/graf memiliki minimal satu keluaran'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek apakah sebuah relasi memenuhi sifat total (setiap input punya minimal satu pasangan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menafsirkan pasangan pada diagram panah: setiap titik di kiri punya minimal satu panah keluar.</li>
    <li>Menghubungkan dengan syarat fungsi (tiap $x$ punya tepat satu $y$).</li>
    <li>Mendeteksi titik 'buntu' tanpa panah keluar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara relasional, $\forall x \in A\,\exists y \in B\, R(x, y)$ menyatakan bahwa domain efektif relasi $R$ mencakup seluruh himpunan $A$ (tidak ada $x \in A$ yang terisolasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada daftar pasangan terurut $R \subseteq A \times B$, periksa apakah seluruh elemen $A$ muncul minimal satu kali sebagai komponen pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $A = \{1, 2, 3\}, B = \{a, b\}$ dan $R = \{(1, a), (2, b), (3, a)\}$. Komponen pertama yang muncul adalah $\{1, 2, 3\} = A$, maka $\forall x \in A\,\exists y \in B\, R(x, y)$ bernilai B. Jika $(3, a)$ dihapus, maka $x_0 = 3$ buntu sehingga bernilai S. Latihan: Uji relasi $S = \{(1, b), (1, a), (2, b)\}$ pada $A, B$ yang sama!</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep formal fungsi injektif/surjektif dibahas penuh di rumpun Teori Himpunan (Buku 22–23).</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan Bab 5 sebelum masuk Bab 6. (Sumber: Rice COMP 182).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memeriksa komponen kedua ($B$) alih-alih komponen pertama ($A$).</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi cepat pola setiap-ada pada kalimat definisi dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola 'setiap bilangan bulat positif memiliki...' atau 'setiap simpul terhubung ke...' sebagai $\forall\exists$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi pernyataan eksistensi bergantung menjadi rumus $\forall x\,\exists y$ yang rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi 'setiap $x$ memiliki invers aditif' sebagai $\forall x\,\exists y\,(x + y = 0)$.</li>
    <li>Mengidentifikasi 'tidak ada bilangan bulat terbesar' sebagai $\forall x\,\exists y\,(y > x)$.</li>
    <li>Mengidentifikasi 'setiap bilangan real positif punya akar kuadrat' sebagai $\forall x > 0\,\exists y\,(y^2 = x)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak pernyataan 'tidak ada nilai terbesar/terkecil' ekuivalen dengan pernyataan $\forall x\,\exists y$ (untuk setiap kandidat, selalu ada yang lebih besar/kecil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah kalimat 'tidak ada batas maksimum di $D$' menjadi 'untuk setiap $x \in D$, ada $y \in D$ sehingga $y > x$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada bilangan prima terbesar' bermakna $\forall x \in \mathbb{P}\,\exists y \in \mathbb{P}\,(y > x)$, yang berbeda makna dari $\exists y \in \mathbb{P}\,\forall x \in \mathbb{P}\,(y > x)$ (mustahil). Latihan: Terjemahkan 'Setiap bilangan genap dapat ditulis sebagai dua kali suatu bilangan bulat' ke notasi $\forall\exists$!</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti Euclid mengenai ketakterhinggaan prima menjadi ranah rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 8 (*Menerjemahkan kalimat kompleks*). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan pembatas $x > 0$ dengan konjungsi alih-alih implikasi di dalam $\forall x$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pola ada setiap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mendalam pola $\exists x\,\forall y\, P(x, y)$: kekuatan satu saksi tunggal yang bekerja untuk semua $y$, contoh elemen identitas/nol/minimum, serta strategi membuktikan ketidakadaan saksi tunggal.</p>
  <details>
  <summary><h3>A. Mencari satu saksi tunggal $x_0$ yang berlaku untuk semua $y$</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa $x_0$ harus ditetapkan satu kali sebelum $y$ bervariasi di seluruh domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan nilai B bagi pernyataan $\exists x\,\forall y\, P(x, y)$ menggunakan satu konstanta tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan urutan pilih: $x_0$ tidak boleh mengandung huruf $y$.</li>
    <li>Mengenali kandidat favorit: $0$, $1$, $-1$, atau elemen batas terkecil/terbesar.</li>
    <li>Menyederhanakan $P(x_0, y)$ untuk menunjukkan hasil B bagi setiap $y$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat $\exists x \in D_x\,\forall y \in D_y\, P(x, y)$ bernilai B jika dan hanya jika terdapat satu konstanta tetap $x_0 \in D_x$ sehingga untuk seluruh $y \in D_y$ berlaku $P(x_0, y) = \text{B}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis: 'Pilih $x_0 = c \in D_x$. Ambil sembarang $y \in D_y$. Substitusikan $x_0 = c$ ke dalam $P(x_0, y)$ dan tunjukkan hasilnya selalu benar.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, uji $\exists x\,\forall y\,(x \cdot y = x)$. Pilih $x_0 = 0 \in \mathbb{R}$. Untuk setiap $y \in \mathbb{R}$, diperoleh $0 \cdot y = 0 = x_0$ (B). Jadi pernyataan bernilai B. Latihan: Cari saksi tunggal $x_0$ pada $\mathbb{R}$ untuk $\exists x\,\forall y\,(x \cdot y = y)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian menggunakan aturan inferensi eksistensial ada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan kontras langsung bagi Bab 5. (Sumber: Rosen 2019, Ch. 1.5; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan saksi yang bergantung pada $y$ (misal 'pilih $x = -y$') padahal $x$ harus dipilih sebelum $y$.</p>
  </details>
  <details>
  <summary><h3>B. Elemen identitas dan penyerap sebagai contoh klasik $\exists\forall$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat aljabar elemen nol, satu, dan minimum himpunan dengan bentuk $\exists x\,\forall y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran elemen identitas, elemen penyerap, dan elemen batas bawah dalam notasi $\exists\forall$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas tambah: $\exists e \in \mathbb{Z}\,\forall x \in \mathbb{Z}\,(x + e = x)$ dengan saksi $e = 0$.</li>
    <li>Identitas kali: $\exists e \in \mathbb{R}\,\forall x \in \mathbb{R}\,(x \cdot e = x)$ dengan saksi $e = 1$.</li>
    <li>Elemen terkecil: $\exists m \in \mathbb{N}\,\forall n \in \mathbb{N}\,(m \le n)$ dengan saksi $m = 1$ (pada $\mathbb{N}=\{1,2,3,\dots\}$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu elemen $c \in D$ disebut elemen batas bawah universal terhadap relasi $\le$ bila memenuhi $\forall y \in D\,(c \le y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan pernyataan dengan tiga pola klasik: penjumlahan ($e=0$), perkalian ($e=1$ atau penyerap $z=0$), serta urutan ($\min$/$\max$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $D = \{2, 4, 6, 8, 10\}$, uji $\exists d \in D\,\forall n \in D\,(d \mid n)$. Pilih $d = 2 \in D$; semua anggota $D$ adalah kelipatan $2$ ($2\mid 2, 2\mid 4, \dots, 2\mid 10$), sehingga bernilai B. Latihan: Jika $D$ ditambah angka $9$, apakah $\exists d \in D\,\forall n \in D\,(d \mid n)$ masih bernilai B?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke aksioma grup/ring abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dengan materi Bab 3.E dan Bab 13. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap bilangan positif punya elemen terkecil pada $\mathbb{R}^+ = (0, \infty)$ padahal $0 \notin \mathbb{R}^+$.</p>
  </details>
  <details>
  <summary><h3>C. Membantah $\exists x\,\forall y\, P(x, y)$: setiap $x$ memiliki $y$ penggagalan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa bantahan terhadap $\exists\forall$ justru berbentuk $\forall x\,\exists y\,\neg P(x, y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan nilai S bagi kalimat $\exists x\,\forall y\, P(x, y)$ dengan memberi rumus penggagalan $y = g(x)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan negasi $\neg(\exists x\,\forall y\, P) \equiv \forall x\,\exists y\,\neg P$.</li>
    <li>Memilih $y$ yang bergantung pada kandidat $x$ untuk meruntuhkan klaim universal.</li>
    <li>Menguji argumen umum agar tidak ada satu pun $x$ yang lolos.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat $\exists x\,\forall y\, P(x, y)$ bernilai S jika dan hanya jika untuk sembarang $x \in D_x$, dapat ditemukan minimal satu $y = g(x) \in D_y$ sehingga $P(x, g(x))$ bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bantahan: tulis 'Andaikan ada sembarang $x \in D_x$. Pilih $y = g(x)$ (misal $x+1$ atau $x-1$). Tunjukkan $P(x, g(x))$ bernilai S.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\exists x \in \mathbb{Z}\,\forall y \in \mathbb{Z}\,(x \le y)$. Ambil sembarang $x \in \mathbb{Z}$; pilih $y = x - 1 \in \mathbb{Z}$. Maka $x \le x - 1$ bernilai S. Jadi tak ada bilangan bulat terkecil; pernyataan bernilai S. Latihan: Bantah $\exists x \in \mathbb{R}\,\forall y \in \mathbb{R}\,(x + y = y + 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian kontradiksi formal bertingkat (rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan strategi negasi pada Bab 7 dan Bab 16. (Sumber: Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji $x = 0$ dan $x = 1$, gagal menemukan $y$ yang cocok, lalu menyimpulkan tak ada $x$ lain yang berhasil.</p>
  </details>
  <details>
  <summary><h3>D. Pola ada-setiap dalam matriks dan graf sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membaca $\exists x\,\forall y\, P(x, y)$ sebagai keberadaan 'satu baris penuh bernilai B' pada tabel relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa klaim ada-setiap secara visual pada matriks relasi berukuran hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memindai baris demi baris untuk mencari satu baris tanpa satu pun nilai S.</li>
    <li>Membedakan dengan $\exists y\,\forall x$ yang mencari satu kolom penuh bernilai B.</li>
    <li>Menghubungkan dengan simpul pusat (<em>universal hub</em>) pada graf berarah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks kebenaran relasi $R(x, y)$ dengan baris $x$ dan kolom $y$, $\exists x\,\forall y\, R(x, y)$ bernilai B jika dan hanya jika ada minimal satu baris yang seluruh entrinya bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa baris pertama; segera berhenti dan nyatakan B bila satu baris penuh B. Bila semua baris punya minimal satu S, nyatakan S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal domain $D = \{1, 2, 3\}$ dan $R(x, y): (x \ge y)$. Baris 1: [B, S, S]; Baris 2: [B, B, S]; Baris 3: [B, B, B]. Karena Baris 3 penuh B, $\exists x\,\forall y\,(x \ge y)$ bernilai B (saksi $x = 3$). Latihan: Dengan matriks yang sama, tentukan apakah $\exists y\,\forall x\,(x \ge y)$ juga bernilai B (cari kolom penuh B)!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma graf tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan visual bagi Bab 5.D. (Sumber: Rice COMP 182).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah pembacaan baris dan kolom sehingga salah menentukan saksi $x$ vs. $y$.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi satu arah $\exists x\,\forall y\, P(x, y) \to \forall y\,\exists x\, P(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara intuitif bahwa jika ada satu kunci induk untuk semua pintu, maka setiap pintu punya minimal satu kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah implikasi yang valid saat urutan $\exists$ dan $\forall$ dibalik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji keabsahan $\exists x\,\forall y\, P(x, y) \to \forall y\,\exists x\, P(x, y)$ pada domain tak kosong.</li>
    <li>Menjelaskan mengapa saksi universal $x_0$ bisa dipakai kembali untuk tiap $y$.</li>
    <li>Menegaskan kembali konversnya $\forall y\,\exists x\, P(x, y) \to \exists x\,\forall y\, P(x, y)$ tidak valid.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\exists x\,\forall y\, P(x, y)$ bernilai B dengan saksi $x_0$, maka untuk setiap $y$ kita cukup memilih $x = x_0$, sehingga $\forall y\,\exists x\, P(x, y)$ pasti bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat tangga kekuatan: $\forall\forall \implies \exists\forall \implies \forall\exists \implies \exists\exists$ (pada domain tak kosong).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain manusia dan bahasa, bila 'Ada satu bahasa yang dikuasai semua orang' (B, misal bahasa isyarat universal tertentu $x_0$), maka otomatis 'Setiap orang menguasai minimal satu bahasa' (B, cukup pilih $x_0$). Sebaliknya, setiap orang menguasai suatu bahasa tidak menjamin ada satu bahasa yang dikuasai semua orang. Latihan: Susun contoh serupa untuk domain bilangan dan faktor pembagi!</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi formal memakai aturan inferensi UI/UG/EI/EG berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh perbandingan Bab 2, Bab 5, dan Bab 6. (Sumber: Rosen 2019, Ch. 1.5; SEP Classical Logic).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah implikasi sehingga mengira $\forall y\,\exists x\, P$ otomatis menyiratkan $\exists x\,\forall y\, P$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Negasi kuantor bersarang</h2></summary>
<p><strong>Catatan:</strong> Bab inti ini membahas hukum De Morgan untuk kuantor ($\neg\forall x \equiv \exists x\,\neg$ dan $\neg\exists x \equiv \forall x\,\neg$) saat didorong melewati beberapa lapis kuantor secara berurutan dari kiri ke kanan tanpa mengubah urutan variabel.</p>
  <details>
  <summary><h3>A. Mendorong negasi satu lapis demi satu lapis</h3></summary>
  <p><strong>Catatan:</strong> Aturan emas: setiap kali $\neg$ melewati satu kuantor, kuantor itu dibalik ($\forall \leftrightarrow \exists$) dan urutan variabel tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan negasi bentuk dua maupun tiga kuantor secara bertahap tanpa melompati satu langkah pun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(\forall x\,\exists y\, P(x, y)) \equiv \exists x\,\neg(\exists y\, P(x, y)) \equiv \exists x\,\forall y\,\neg P(x, y)$.</li>
    <li>$\neg(\exists x\,\forall y\, P(x, y)) \equiv \forall x\,\neg(\forall y\, P(x, y)) \equiv \forall x\,\exists y\,\neg P(x, y)$.</li>
    <li>$\neg(\forall x\,\forall y\, P(x, y)) \equiv \exists x\,\exists y\,\neg P(x, y)$ dan $\neg(\exists x\,\exists y\, P(x, y)) \equiv \forall x\,\forall y\,\neg P(x, y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan tergeneralisasi untuk kuantor menyatakan bahwa tanda $\neg$ dapat digeser ke kanan melewati tiap kuantor dengan membalik jenis kuantornya sambil mempertahankan urutan variabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 langkah: (1) geser $\neg$ melewati kuantor paling kiri sambil membaliknya, (2) ulangi untuk kuantor berikutnya hingga $\neg$ tepat berada di depan predikat, (3) sederhanakan $\neg P$ memakai hukum logika proposisional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $\forall x\,\exists y\,(x + y = 0)$ pada $\mathbb{Z}$. Langkah 1: $\exists x\,\neg\exists y\,(x + y = 0)$. Langkah 2: $\exists x\,\forall y\,\neg(x + y = 0)$. Langkah 3: $\exists x\,\forall y\,(x + y \neq 0)$. Karena kalimat awal B, negasinya pasti S. Latihan: Negasikan $\exists x\,\forall y\,\exists z\,(x < y < z)$ langkah demi langkah!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk normal preneks secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas hukum De Morgan dari Buku 03 dan Buku 09. (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membalik kuantor terluar lalu lupa membalik kuantor di dalamnya.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga urutan variabel tetap saat menegasi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa menegasi $\forall x\,\exists y\, P(x, y)$ menghasilkan $\exists x\,\forall y\,\neg P(x, y)$, bukan $\forall y\,\exists x\,\neg P(x, y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara numerik bahaya menukar urutan variabel ketika membalik kuantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan $\exists x\,\forall y\,\neg P(x, y)$ vs. $\forall y\,\exists x\,\neg P(x, y)$.</li>
    <li>Menunjukkan bahwa keduanya tidak ekuivalen meski sama-sama memuat $\exists$ dan $\forall$.</li>
    <li>Mengingatkan bahwa urutan variabel hanya boleh ditukar setelah negasi selesai jika kuantornya sejenis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi negasi hanya membalik jenis kuantor ($\forall \leftrightarrow \exists$) pada posisinya masing-masing; ia tidak pernah memindah posisi variabel $x$ dan $y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin nama variabel tepat di bawah posisi aslinya saat mengganti simbol $\forall$ menjadi $\exists$ atau sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, kalimat $S: \forall x\,\exists y\,(x + y = 0)$ bernilai B, sehingga $\neg S$ wajib S. Negasi benar: $\exists x\,\forall y\,(x + y \neq 0)$ (S). Bandingkan dengan bentuk salah $\forall y\,\exists x\,(x + y \neq 0)$: untuk sembarang $y$, ambil $x = 1 - y$ sehingga $x + y = 1 \neq 0$ (B — bertentangan!). Latihan: Tunjukkan bahwa $\neg(\exists x\,\forall y\,(x \le y))$ pada $\mathbb{N}$ tidak sama dengan $\exists y\,\forall x\,(x > y)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan sintaksis dan verifikasi model kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 (*Urutan kuantor*) dengan Bab 7.A. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $x$ dan $y$ bersamaan dengan membalik kuantor sehingga menghasilkan kalimat yang bernilai sama dengan kalimat aslinya.</p>
  </details>
  <details>
  <summary><h3>C. Negasi predikat majemuk di dalam kuantor bersarang</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika $\neg$ sampai di predikat yang mengandung $\land$, $\lor$, $\to$, atau $\leftrightarrow$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendorong negasi hingga menempel hanya pada predikat atomik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan $\neg(A \land B) \equiv \neg A \lor \neg B$ dan $\neg(A \lor B) \equiv \neg A \land \neg B$.</li>
    <li>Menggunakan $\neg(A \to B) \equiv A \land \neg B$ (sangat penting pada kuantor universal!).</li>
    <li>Menggunakan negasi ganda $\neg\neg P \equiv P$ untuk merapikan ekspresi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu ekspresi dikatakan dalam bentuk negasi terdorong penuh apabila tidak ada tanda $\neg$ yang berada di luar kuantor maupun di luar penghubung majemuk ($\land, \lor, \to, \leftrightarrow$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah seluruh kuantor dibalik, terapkan hukum De Morgan proposisional dan hukum negasi implikasi dari dalam tanda kurung terdalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $\forall x\,\exists y\,((x \neq 0) \to (xy = 1))$. Geser $\neg$: $\exists x\,\forall y\,\neg((x \neq 0) \to (xy = 1))$. Terapkan negasi implikasi: $\exists x\,\forall y\,((x \neq 0) \land (xy \neq 1))$. Latihan: Dorong negasi hingga paling dalam pada $\neg(\exists x\,\forall y\,(P(x, y) \land \neg Q(x, y)))$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman khusus negasi kuantor berimplikasi dilanjutkan di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Buku 03, Buku 04, dan Bab 7.A. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah $\neg(A \to B)$ menjadi $\neg A \to \neg B$ atau $A \to \neg B$ di dalam kuantor.</p>
  </details>
  <details>
  <summary><h3>D. Membaca negasi kalimat berkuantor dalam bahasa Indonesia alami</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil negasi simbolik kembali ke kalimat bahasa Indonesia yang luwes dan bebas janggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan negasi seperti 'tidak benar bahwa setiap siswa menyukai semua pelajaran' menjadi kalimat positif setara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari kalimat kaku 'Untuk setiap $x$, tidak benar bahwa...'.</li>
    <li>Mengubah 'Tidak semua $x$ memiliki $y$' menjadi 'Ada $x$ yang tidak memiliki $y$ sama sekali'.</li>
    <li>Mengubah 'Tidak ada $x$ yang berlaku untuk semua $y$' menjadi 'Untuk setiap $x$, ada $y$ yang gagal'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk negatif alami 'tidak ada satu pun $x$ sehingga ...' ekuivalen dengan $\neg\exists x\,(\dots) \equiv \forall x\,\neg(\dots)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah kalimat asli ke simbol $\to$ dorong $\neg$ ke predikat atomik $\to$ baca kembali simbol baru dalam bahasa sehari-hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan 'Setiap pelanggan menerima diskon pada semua produk.' Simbol: $\forall c\,\forall p\, D(c, p)$. Negasi: $\exists c\,\exists p\,\neg D(c, p)$. Bahasa alami: 'Ada setidaknya satu pelanggan yang tidak menerima diskon pada setidaknya satu produk.' Latihan: Tuliskan negasi alami dari 'Ada seorang dosen yang mengajar seluruh kelas'!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan logis terjemahan, bukan gaya sastra.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 15 (*Latihan negasi berkuantor*). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Tidak ada pelanggan yang menerima diskon pada produk mana pun' (itu $\forall\forall\neg$, bukan $\exists\exists\neg$).</p>
  </details>
  <details>
  <summary><h3>E. Negasi berurutan dengan pertidaksamaan rantai ($x < z < y$)</h3></summary>
  <p><strong>Catatan:</strong> Mengurai pertidaksamaan ganda menjadi konjungsi sebelum menegasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan pernyataan kerapatan bilangan atau kisaran nilai tanpa salah membalik tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah $x < z < y$ menjadi $(x < z) \land (z < y)$.</li>
    <li>Mengingat $\neg(a < b) \equiv (a \ge b)$ dan $\neg(a \le b) \equiv (a > b)$.</li>
    <li>Menerapkan hukum De Morgan: $\neg(x < z < y) \equiv (z \le x) \lor (z \ge y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi dari pertidaksamaan rantai $a < b < c$ bukanlah $a \ge b \ge c$, melainkan disjungsi $(b \le a) \lor (b \ge c)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis ulang rantai menjadi konjungsi dua pertidaksamaan, (2) balik seluruh kuantor, (3) terapkan $\neg(A \land B) \equiv \neg A \lor \neg B$, (4) balik tiap tanda ketaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sifat kerapatan bilangan rasional berbunyi $\forall x\,\forall y\,((x < y) \to \exists z\,(x < z \land z < y))$. Negasinya: $\exists x\,\exists y\,((x < y) \land \forall z\,(z \le x \lor z \ge y))$ — artinya ada dua bilangan $x < y$ tanpa satu pun bilangan $z$ di antara keduanya (benar di $\mathbb{Z}$ misal $x=1, y=2$, salah di $\mathbb{Q}$). Latihan: Negasikan $\forall x\,\exists y\,(0 \le y \le x)$ pada $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Negasi definisi limit $\varepsilon$-$\delta$ diulas penuh di cabang Calculus Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 13 dan cabang Calculus Buku 03. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasi $x < z < y$ menjadi $x \ge z \ge y$ yang jauh lebih sempit daripada disjungsi yang benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Menerjemahkan kalimat kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih konversi dua arah antara kalimat bahasa alami bertingkat (dua atau lebih objek) dan notasi logika predikat berkuantor bersarang.</p>
  <details>
  <summary><h3>A. Langkah sistematis menerjemahkan kalimat ke kuantor bersarang</h3></summary>
  <p><strong>Catatan:</strong> Memilih domain, mendefinisikan predikat biner, mendeteksi jumlah variabel, lalu menyusun urutan kuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat Indonesia berstruktur dua variabel ke simbol predikat tanpa kehilangan syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan domain eksplisit untuk setiap jenis objek.</li>
    <li>Mendefinisikan predikat sederhana (misal $K(x, y)$: '$x$ mengenal $y$').</li>
    <li>Mengecek kata kuantor ('setiap', 'beberapa', 'tidak ada', 'kecuali', 'lainnya').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kalimat alami dengan $k$ kata kuantor berbeda umumnya membutuhkan $k$ variabel terikat yang ditempatkan dari luar ke dalam sesuai ketergantungan objeknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) tulis domain, (2) daftar predikat, (3) tandai objek yang bebas berubah vs. bergantung, (4) terjemahkan ulang simbol ke kalimat untuk uji balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap karyawan mengirim laporan kepada setidaknya satu manajer.' Domain: $K$ (karyawan), $M$ (manajer); $L(x, y)$: '$x$ mengirim laporan ke $y$'. Rumus: $\forall x \in K\,\exists y \in M\, L(x, y)$. Uji balik: untuk setiap karyawan $x$, ada manajer $y$ yang dikirimi laporan oleh $x$. Latihan: Terjemahkan 'Ada satu manajer yang menerima laporan dari semua karyawan'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrosesan bahasa alami otomatis (NLP).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.C dan Bab 5–6. (Sumber: Rosen 2019, Ch. 1.5, Example 5–10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua hal berbeda ke dalam satu predikat tunggal sehingga relasi antar-variabel hilang.</p>
  </details>
  <details>
  <summary><h3>B. Menangani frasa 'seseorang lainnya' ($x \neq y$) dan 'dirinya sendiri' ($x = y$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalimat yang mengizinkan relasi refleksif dari yang melarangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan syarat $x \neq y$ dengan operator yang tepat ($\to$ untuk $\forall$, $\land$ untuk $\exists$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Semua orang menghargai diri sendiri': $\forall x\, H(x, x)$.</li>
    <li>'Semua orang menghargai orang lain': $\forall x\,\forall y\,((x \neq y) \to H(x, y))$.</li>
    <li>'Ada orang yang hanya menghargai dirinya sendiri': $\exists x\,(H(x, x) \land \forall y\,((y \neq x) \to \neg H(x, y)))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'lain' atau 'berbeda' menuntut predikat ketaksamaan $x \neq y$ antara dua variabel terikat dari domain yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah pelaku boleh merujuk ke dirinya sendiri; bila tidak boleh, tambahkan syarat $x \neq y$ dengan $\to$ di bawah $\forall$ atau $\land$ di bawah $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada mahasiswa yang pernah mengirim surel ke mahasiswa lain.' Rumus: $\exists x\,\exists y\,((x \neq y) \land E(x, y))$. Sedangkan 'Setiap mahasiswa menerima surel dari semua mahasiswa lain': $\forall x\,\forall y\,((x \neq y) \to E(y, x))$. Latihan: Terjemahkan 'Ada mahasiswa yang tidak pernah mengirim surel kepada siapa pun selain dirinya sendiri'!</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada relasi biner sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 3.B dan Bab 4.B ke dalam konteks bahasa alami. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan argumen $(y, x)$ vs. $(x, y)$ saat menerjemahkan kalimat pasif ('menerima dari').</p>
  </details>
  <details>
  <summary><h3>C. Menerjemahkan kata 'tidak ada', 'tidak semua', dan 'hanya'</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi jebakan negasi terselubung dalam kalimat dua kuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 'tidak ada orang yang mengenal semua orang' dari 'semua orang tidak mengenal siapa pun'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Tidak ada $x$ yang memenuhi semua $y$': $\neg\exists x\,\forall y\, P(x, y) \equiv \forall x\,\exists y\,\neg P(x, y)$.</li>
    <li>'Tidak semua $x$ memenuhi beberapa $y$': $\neg\forall x\,\exists y\, P(x, y) \equiv \exists x\,\forall y\,\neg P(x, y)$.</li>
    <li>'$x$ hanya menyukai $y$': $\forall z\,(S(x, z) \to z = y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'tidak ada' di awal kalimat setara dengan $\neg\exists$; kata 'tidak semua' setara dengan $\neg\forall$; kata 'hanya $y_0$' membatasi seluruh objek lain dengan implikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah kalimat berawalan 'tidak ada' atau 'tidak semua' ke bentuk $\neg(\dots)$ terlebih dahulu, baru dorong negasinya ke dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada siswa yang lulus semua mata kuliah.' Rumus awal: $\neg\exists s\,\forall m\, L(s, m)$. Dorong negasi: $\forall s\,\exists m\,\neg L(s, m)$ ('setiap siswa gagal minimal satu mata kuliah'). Latihan: Terjemahkan 'Tidak semua dosen mengampu seluruh mata kuliah pilihan' dalam dua bentuk ekuivalen!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada terjemahan logika predikat orde pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7.D. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'tidak ada yang mengenal semua orang' sebagai $\forall x\,\forall y\,\neg K(x, y)$ (terlalu kuat).</p>
  </details>
  <details>
  <summary><h3>D. Menerjemahkan kalimat bersarang tiga lapis</h3></summary>
  <p><strong>Catatan:</strong> Menangani kalimat seperti 'Ada dua orang berbeda yang memiliki tepat satu teman yang sama'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ekspresi tiga variabel $x, y, z$ dengan tanda kurung ruang lingkup yang rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menandai tiap kata benda baru dengan huruf variabel berbeda ($x, y, z$).</li>
    <li>Menggunakan dua kuantor $\exists x\,\exists y$ diikuti syarat $x \neq y$ dan satu kuantor dalam untuk $z$.</li>
    <li>Menguji balik hasil simbolik menjadi kalimat biasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menerjemahkan kalimat tiga objek, pastikan setiap variabel bebas di predikat terdalam terikat oleh tepat satu kuantor di sebelah kirinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun dari luar ke dalam: tulis pasangan objek pertama, tulis hubungannya, lalu tempelkan kuantor ketiga untuk syarat bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap dua siswa berbeda memiliki setidaknya satu kelas yang sama' (domain siswa & kelas; $M(s, c)$: '$s$ mengambil kelas $c$'). Rumus: $\forall s_1\,\forall s_2\,((s_1 \neq s_2) \to \exists c\,(M(s_1, c) \land M(s_2, c)))$. Latihan: Terjemahkan 'Ada satu kelas yang diambil oleh tepat dua siswa' menggunakan tiga variabel atau syarat keunikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada maksimal tiga variabel terikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk Bab 13 dan Bab 17. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kembali huruf variabel $x$ di dalam cakupan $x$ (penimpaan/<em>shadowing</em> variabel yang membingungkan).</p>
  </details>
  <details>
  <summary><h3>E. Menerjemahkan balik simbol logika ke kalimat Indonesia ringkas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rumus simbolik kaku menjadi kalimat alami yang langsung dapat dipahami orang awam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca rumus berkuantor bersarang dan merangkum intinya dalam satu kalimat jernih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengelompokkan pola $\forall x\,\exists y$ sebagai 'setiap ... memiliki ...'.</li>
    <li>Mengenali pola $\exists x\,\forall y\,(x \neq y \to \neg R(x, y))$ sebagai 'ada yang terisolasi / tidak berhubungan dengan siapa pun'.</li>
    <li>Menghapus ungkapan huruf $x, y$ dari kalimat hasil akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan balik yang baik menghilangkan seluruh huruf variabel sementara ($x, y, z$) tanpa mengubah satu pun hubungan ketergantungan kuantornya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca terlebih dahulu terjemahan harfiah dengan huruf variabel, lalu rapikan kata benda dan kata kerja agar tidak ada huruf tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan $S(x, y)$: '$x$ telah mengunjungi situs $y$'. Terjemahkan $\exists x\,\forall y\,((x \neq \text{Budi}) \land (S(\text{Budi}, y) \to S(x, y)))$. Harfiah: ada orang $x$ selain Budi sehingga setiap situs yang dikunjungi Budi juga dikunjungi $x$. Alami: 'Ada orang lain selain Budi yang telah mengunjungi semua situs yang pernah dikunjungi Budi.' Latihan: Terjemahkan balik $\exists y\,\forall x\,(S(x, y))$ dalam satu kalimat ringkas!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stilistika penulisan panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi translasi maju di Bab 8.A–D. (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan kata 'untuk setiap $x$' dalam kalimat akhir sehingga pembaca awam bingung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kuantor dengan implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada pasangan alami $\forall x\,(P(x) \to Q(x))$ dan versi bersarangnya, mengapa implikasi adalah pembatas domain baku bagi kuantor universal, serta bentuk negasinya yang berubah menjadi konjungsi.</p>
  <details>
  <summary><h3>A. Mengapa kuantor universal berpasangan dengan implikasi ($\forall\to$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa 'Setiap $A$ adalah $B$' berarti 'Untuk semua $x$ di semesta, jika $x$ memenuhi $A$ maka $x$ memenuhi $B$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih operator $\to$ secara konsisten ketika membatasi domain di bawah $\forall$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan bahwa untuk $x$ yang bukan $A$, anteseden bernilai S sehingga implikasi bernilai B secara hampa.</li>
    <li>Menjelaskan efek buruk bila memakai $\land$: menuntut seluruh anggota semesta harus berupa $A$ sekaligus $B$.</li>
    <li>Menerapkan pada domain dua variabel: $\forall x\,\forall y\,(A(x, y) \to B(x, y))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku pembatasan domain universal: 'Untuk setiap $x$ yang memenuhi $P(x)$, berlaku $Q(x)$' ditulis $\forall x\,(P(x) \to Q(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pilihan operator dengan memilih satu objek $x_0$ di luar kategori $P$: jika ia seharusnya tidak menggugurkan klaim, wajib pakai $\to$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Domain seluruh manusia; $M(x)$: '$x$ mahasiswa', $K(x)$: '$x$ punya kartu perpustakaan'. Kalimat 'Semua mahasiswa punya kartu perpustakaan' ditulis $\forall x\,(M(x) \to K(x))$. Seorang dosen ($M=\text{S}$) tidak menggugurkan aturan karena $\text{S} \to K$ bernilai B. Latihan: Mengapa $\forall x\,(M(x) \land K(x))$ salah bila ada satu saja dosen di domain?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan implikasi dasar (tabel kebenaran) sudah tuntas di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas materi Buku 04 dan Buku 09 ke kuantor bersarang. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Semua mahasiswa punya kartu' menjadi $\forall x\,(M(x) \land K(x))$.</p>
  </details>
  <details>
  <summary><h3>B. Implikasi bersarang dengan kuantor di dalam konsekuen</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis struktur $\forall x\,(P(x) \to \exists y\, R(x, y))$ dan syarat domain bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan mengevaluasi kalimat di mana kuantor kedua muncul sesudah tanda panah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: 'Setiap bilangan real tak nol memiliki invers perkalian' $\equiv \forall x\,((x \neq 0) \to \exists y\,(x \cdot y = 1))$.</li>
    <li>Menjelaskan bahwa $x = 0$ tidak mematahkan klaim karena anteseden $(0 \neq 0)$ bernilai S.</li>
    <li>Membandingkan dengan penulisan domain terbatas $\forall x \neq 0\,\exists y\,(x \cdot y = 1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus $\forall x\,(P(x) \to \exists y\, R(x, y))$ ekuivalen dengan $\forall x\,\exists y\,(P(x) \to R(x, y))$ pada domain tak kosong (karena $y$ tidak muncul bebas di $P(x)$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dari luar: hanya fokus pada objek $x$ yang memenuhi $P(x)$, lalu temukan pasangan $y$ yang memuaskan $R(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, uji $\forall x\,((x > 0) \to \exists y\,(y^2 = x))$. Saat $x = -9$, anteseden S $\to$ implikasi B. Saat $x = 9$, pilih $y = 3$ sehingga $3^2 = 9$ (B). Jadi seluruh pernyataan bernilai B. Latihan: Uji $\forall x \in \mathbb{Z}\,((x \text{ genap}) \to \exists y \in \mathbb{Z}\,(x = 2y))$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori pembuktian preneks formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.E dan Bab 9.A. (Sumber: Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberadaan invers pada $x \neq 0$ juga menuntut $x = 0$ harus punya invers.</p>
  </details>
  <details>
  <summary><h3>C. Menegasikan kuantor bersarang berimplikasi ($\neg(\forall\to) \equiv \exists\land\neg$)</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa tanda panah $\to$ lenyap saat dinegasikan dan berubah menjadi konjungsi $\land$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan negasi pernyataan bersyarat berkuantor dengan benar tanpa meninggalkan panah $\to$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(\forall x\,(P(x) \to Q(x))) \equiv \exists x\,(P(x) \land \neg Q(x))$.</li>
    <li>$\neg(\forall x\,\forall y\,(P(x, y) \to Q(x, y))) \equiv \exists x\,\exists y\,(P(x, y) \land \neg Q(x, y))$.</li>
    <li>$\neg(\forall x\,(P(x) \to \exists y\, R(x, y))) \equiv \exists x\,(P(x) \land \forall y\,\neg R(x, y))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi dari klaim universal bersyarat 'setiap yang memenuhi syarat $P$ pasti memenuhi $Q$' adalah satu contoh penyangkal nyata yang memenuhi $P$ sekaligus melanggar $Q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) balik semua kuantor di luar panah, (2) ubah $\to$ menjadi $\land$, (3) biarkan anteseden tetap positif dan negasikan konsekuennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan 'Setiap bilangan prima lebih besar dari 2 adalah ganjil': $\forall n\,((P(n) \land n > 2) \to G(n))$. Hasil: $\exists n\,(P(n) \land n > 2 \land \neg G(n))$ ('ada bilangan prima lebih besar dari 2 yang tidak ganjil'). Latihan: Negasikan $\forall x\,\forall y\,((x < y) \to \exists z\,(x < z < y))$!</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar hukum $\neg(p \to q) \equiv p \land \neg q$ sudah diturunkan di Buku 04 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 04 dan Bab 7.C. (Sumber: Rosen 2019, Ch. 1.5; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis negasi sebagai $\exists x\,(P(x) \to \neg Q(x))$ yang bernilai B secara palsu begitu ada satu objek yang bukan $P$.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari salah ketik pembatas pada $\forall x \in A$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pembatas himpunan pada $\forall x \in A\, P(x)$ tidak ikut dibalik menjadi $x \notin A$ saat dinegasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasi kuantor berdomain terbatas tanpa membalik kondisi domainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(\forall x > 0\, P(x)) \equiv \exists x > 0\,\neg P(x)$, bukan $\exists x \le 0\,\neg P(x)$.</li>
    <li>$\neg(\forall x \in \mathbb{N}\,\exists y > x\, R(x, y)) \equiv \exists x \in \mathbb{N}\,\forall y > x\,\neg R(x, y)$.</li>
    <li>Menjelaskan alasannya: tulis ulang $\forall x > 0\, P(x)$ sebagai $\forall x\,((x > 0) \to P(x))$ lalu negasikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembatas yang menempel pada kuantor ($\forall x \in S$ atau $\exists y > 0$) menyatakan semesta pencarian variabel; ia tetap utuh ketika kuantor dibalik oleh negasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ragu, bongkar pembatas menjadi implikasi (untuk $\forall$) atau konjungsi (untuk $\exists$), negasikan, lalu bungkus kembali ke bentuk berdomain terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi $\forall x > 0\,\exists y > 0\,(y < x)$ adalah $\exists x > 0\,\forall y > 0\,(y \ge x)$. Bukti pembongkaran: $\neg\forall x\,(x>0 \to \exists y\,(y>0 \land y<x)) \equiv \exists x\,(x>0 \land \forall y\,(y>0 \to y \ge x))$. Latihan: Negasikan $\forall x \ge 1\,\exists y \le 0\,(x + y = 0)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh pada definisi limit $\varepsilon$-$\delta$ menjadi cakupan cabang Calculus Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan penting bagi Bab 14 (kesalahan umum) dan Bab 15 (latihan negasi). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut membalik $x > 0$ menjadi $x \le 0$ saat mendorong negasi melewati $\forall x > 0$.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi berkuantor pada syarat dua variabel (definisi sifat)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk $\forall x\,\forall y\,(R(x, y) \to R(y, x))$ dan $\forall x\,\forall y\,\forall z\,((R(x, y) \land R(y, z)) \to R(x, z))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menegasikan pola definisi sifat relasi dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat simetri: $\forall x\,\forall y\,(R(x, y) \to R(y, x))$. Negasi: $\exists x\,\exists y\,(R(x, y) \land \neg R(y, x))$.</li>
    <li>Sifat transitif: $\forall x\,\forall y\,\forall z\,((R(x, y) \land R(y, z)) \to R(x, z))$. Negasi: $\exists x\,\exists y\,\exists z\,(R(x, y) \land R(y, z) \land \neg R(x, z))$.</li>
    <li>Menguji contoh penyangkal non-simetri pada relasi '$x < y$'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan sebuah relasi tidak simetris atau tidak transitif, cukup berikan satu pasangan atau tripel penyangkal yang membuat anteseden implikasi B dan konsekuennya S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu definisi sifat memakai $\forall$ dan $\to$; untuk menguji kegagalan, pakai negasinya yang berupa $\exists$ dan $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi '$x \mid y$' (habis membagi) pada $\mathbb{N}$ tidak simetris karena ada $x = 2, y = 6$ sehingga $2 \mid 6$ (B) dan $6 \nmid 2$ (B). Latihan: Tunjukkan bahwa relasi '$x \neq y$' pada $\mathbb{Z}$ tidak transitif dengan mencari satu tripel $(x, y, z)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Relasi ekuivalen lengkap diulas khusus pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung bagi Bab 12 (*Kuantor pada relasi ekuivalen*). (Sumber: Rosen 2019, Ch. 1.5; Ch. 9.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut relasi 'tidak simetris' seolah berarti 'selalu searah' (asimetris), padahal cukup ada satu pasangan yang gagal dibalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kuantor dengan konjungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada pasangan alami $\exists x\,(P(x) \land Q(x))$ dan distribusi kuantor terhadap konjungsi maupun disjungsi: mana yang ekuivalen dan mana yang hanya berlaku satu arah.</p>
  <details>
  <summary><h3>A. Mengapa kuantor eksistensial berpasangan dengan konjungsi ($\exists\land$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa 'Ada $A$ yang merupakan $B$' menuntut satu objek saksi yang memenuhi kedua predikat sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih operator $\land$ secara konsisten ketika membatasi domain di bawah $\exists$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan bahwa $\exists x\,(P(x) \land Q(x))$ bernilai B hanya bila ada saksi $x_0$ dengan $P(x_0)=\text{B}$ dan $Q(x_0)=\text{B}$.</li>
    <li>Menunjukkan jebakan fatal bila memakai $\to$ di bawah $\exists$: objek di luar $P$ otomatis membuat implikasi bernilai B.</li>
    <li>Menerapkan pada domain dua variabel: $\exists x\,\exists y\,(P(x, y) \land Q(x, y))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku pembatasan domain eksistensial: 'Ada $x$ di kategori $P$ yang memenuhi $Q$' ditulis $\exists x\,(P(x) \land Q(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu objek yang tidak termasuk kategori $P$ tidak boleh dianggap sebagai saksi sah, wajib gunakan $\land$ (bukan $\to$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Domain $\mathbb{Z}$; $P(x)$: '$x$ prima', $G(x)$: '$x$ genap'. 'Ada bilangan prima yang genap' ditulis $\exists x\,(P(x) \land G(x))$, bernilai B dengan saksi $x_0 = 2$. Bandingkan dengan $\exists x\,(P(x) \to G(x))$ yang bernilai B secara menyesatkan lewat $x = 4$ (bukan prima!). Latihan: Terjemahkan 'Ada bilangan bulat negatif yang kuadratnya lebih kecil dari $10$' memakai $\exists\land$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pasangan kontras bagi Bab 9.A.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Buku 09 dan Bab 4.B. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Ada siswa yang rajin' sebagai $\exists x\,(\text{Siswa}(x) \to \text{Rajin}(x))$ yang langsung benar cukup dengan menemukan satu kursi kayu!</p>
  </details>
  <details>
  <summary><h3>B. Distribusi $\forall$ terhadap konjungsi ($\forall(P \land Q) \equiv \forall P \land \forall Q$)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa kuantor universal dapat didistribusikan secara penuh ke dalam operator $\land$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah satu kalimat $\forall x\,(P(x) \land Q(x))$ menjadi dua klaim universal terpisah dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan kesetaraan $\forall x\,(P(x) \land Q(x)) \equiv \forall x\, P(x) \land \forall x\, Q(x)$.</li>
    <li>Memperluas ke dua kuantor: $\forall x\,\forall y\,(P(x, y) \land Q(x, y)) \equiv \forall x\,\forall y\, P(x, y) \land \forall x\,\forall y\, Q(x, y)$.</li>
    <li>Mencatat bahwa variabel $x$ pada kedua suku terpisah bersifat lokal (terikat masing-masing).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantor universal $\forall$ bersifat distributif terhadap konjungsi $\land$: setiap $x$ memenuhi $P$ dan $Q$ jika dan hanya jika setiap $x$ memenuhi $P$ sekaligus setiap $x$ memenuhi $Q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah atau gabungkan dua klaim $\forall x$ yang berada di domain yang sama dengan tanda $\land$ tanpa ragu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{R}$, $\forall x\,(x^2 \ge 0 \land |x| \ge 0)$ ekuivalen dengan $(\forall x\,(x^2 \ge 0)) \land (\forall x\,(|x| \ge 0))$; keduanya B sehingga gabungannya B. Latihan: Pecah $\forall x \in \mathbb{Z}\,((x \text{ genap}) \to (2 \mid x \land x^2 \text{ genap}))$ menjadi konjungsi dua implikasi universal!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi $\forall$ terhadap $\lor$ sebagai ekuivalensi (dibahas di Subbab D).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan hukum distributif pada Buku 03 ke tingkat predikat. (Sumber: Rosen 2019, Ch. 1.4, Ex. 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aturan yang sama otomatis berlaku untuk $\exists$ dan $\land$.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa $\exists(P \land Q)$ TIDAK ekuivalen dengan $\exists P \land \exists Q$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa saksi untuk $P$ dan saksi untuk $Q$ bisa merupakan dua objek yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan contoh penyangkal terhadap pemisahan keliru $\exists x\,(P(x) \land Q(x)) \not\equiv \exists x\, P(x) \land \exists x\, Q(x)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi valid hanya satu arah: $\exists x\,(P(x) \land Q(x)) \to (\exists x\, P(x) \land \exists x\, Q(x))$.</li>
    <li>Konversnya salah: ada bilangan genap dan ada bilangan ganjil tidak berarti ada bilangan yang genap sekaligus ganjil.</li>
    <li>Menyarankan mengganti nama variabel menjadi $\exists x\, P(x) \land \exists y\, Q(y)$ bila saksinya boleh berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantor eksistensial $\exists$ tidak distributif terhadap konjungsi $\land$; memisahkan keduanya memperlemah syarat karena mengizinkan dua saksi terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kedua sifat wajib dimiliki oleh satu objek tunggal yang sama (pakai $\exists x\,(P(x) \land Q(x))$) atau boleh objek berbeda (pakai $\exists x\, P(x) \land \exists y\, Q(y)$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain $\mathbb{Z}$, $P(x)$: '$x > 10$', $Q(x)$: '$x < 5$'. Jelas $\exists x\, P(x)$ = B (misal $x=12$) dan $\exists x\, Q(x)$ = B (misal $x=3$), sehingga $\exists x\, P(x) \land \exists x\, Q(x)$ = B. Namun $\exists x\,(x > 10 \land x < 5)$ = S karena tidak ada bilangan tunggal yang memenuhi keduanya. Latihan: Cari satu contoh serupa pada domain mahasiswa dan predikat 'tinggi $> 180$ cm' vs. 'tinggi $< 150$ cm'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan skolemisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10.B. (Sumber: Rice COMP 182).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah $\exists x\,(P(x) \land Q(x))$ menjadi $\exists x\, P(x) \land \exists x\, Q(x)$ saat menyederhanakan rumus.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan cepat: $\forall$ dengan $\lor$ dan $\exists$ dengan $\lor$</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi tabel distribusi kuantor dengan operator disjungsi agar pola simetris utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan empat hubungan distribusi utama antara $\{\forall, \exists\}$ dan $\{\land, \lor\}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\exists x\,(P(x) \lor Q(x)) \equiv \exists x\, P(x) \lor \exists x\, Q(x)$ (ekuivalen penuh!).</li>
    <li>$\forall x\, P(x) \lor \forall x\, Q(x) \to \forall x\,(P(x) \lor Q(x))$ (hanya satu arah!).</li>
    <li>Merangkum tabel $2 \times 2$: $\forall$ menyatu dengan $\land$, sedangkan $\exists$ menyatu dengan $\lor$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan distribusi: $\forall$ terdistribusi penuh atas $\land$ (satu arah atas $\lor$); $\exists$ terdistribusi penuh atas $\lor$ (satu arah atas $\land$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat analogi: $\forall$ seperti konjungsi raksasa ($P(a)\land P(b)\land\dots$), $\exists$ seperti disjungsi raksasa ($P(a)\lor P(b)\lor\dots$). Operator sejenis selalu bebas didistribusikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}$, setiap bilangan bulat adalah genap atau ganjil: $\forall x\,(\text{Genap}(x) \lor \text{Ganjil}(x))$ bernilai B. Namun $(\forall x\,\text{Genap}(x)) \lor (\forall x\,\text{Ganjil}(x))$ bernilai $\text{S} \lor \text{S} = \text{S}$. Latihan: Uji kebenaran dua sisi untuk $\exists x\,(x^2 = 1 \lor x^2 = 4)$ pada $\mathbb{Z}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manipulasi aljabar Boolean tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10.B–C menjadi satu peta utuh. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka $\forall x\,(P(x) \lor Q(x)) \equiv \forall x\, P(x) \lor \forall x\, Q(x)$.</p>
  </details>
  <details>
  <summary><h3>E. Negasi kuantor eksistensial berkonjungsi ($\neg(\exists\land) \equiv \forall\lor\neg$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk negasi dari 'Ada $x$ yang memenuhi $P$ dan $Q$' menjadi kalimat universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah $\neg\exists x\,(P(x) \land Q(x))$ menjadi dua bentuk setara: $\forall x\,(\neg P(x) \lor \neg Q(x))$ dan $\forall x\,(P(x) \to \neg Q(x))$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendorong negasi: $\neg\exists x\,(P(x) \land Q(x)) \equiv \forall x\,\neg(P(x) \land Q(x)) \equiv \forall x\,(\neg P(x) \lor \neg Q(x))$.</li>
    <li>Mengubah disjungsi ke implikasi: $\forall x\,(P(x) \to \neg Q(x))$.</li>
    <li>Membaca maknanya: 'Tidak ada $P$ yang $Q$' sama dengan 'Setiap $P$ bukan $Q$'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bentuk setara negasi eksistensial berkonjungsi: $\neg\exists x\,(P(x) \land Q(x)) \equiv \forall x\,(\neg P(x) \lor \neg Q(x)) \equiv \forall x\,(P(x) \to \neg Q(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dorong $\neg$ melewati $\exists$, terapkan De Morgan pada $\land$, lalu ubah $\neg P \lor \neg Q$ menjadi $P \to \neg Q$ bila ingin dibaca dalam kalimat 'Setiap $P$ tidak $Q$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi 'Ada segitiga siku-siku yang memiliki sudut tumpul' adalah 'Setiap segitiga siku-siku tidak memiliki sudut tumpul' ($\forall t\,(\text{Siku}(t) \to \neg\text{Tumpul}(t))$). Latihan: Tuliskan dua bentuk negasi simbolik dari $\exists x\,\exists y\,(x \neq y \land x + y = 0 \land x > 0 \land y > 0)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesetaraan logis tanpa derivasi tabel kebenaran panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cermin langsung bagi Bab 9.C. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah $\neg\exists x\,(P(x) \land Q(x))$ menjadi $\forall x\,(\neg P(x) \land \neg Q(x))$ (lupa mengubah $\land$ menjadi $\lor$).</p>
  </details>
  <details>
  <summary><h3>F. Latihan memadukan $\forall\to$ dan $\exists\land$ dalam satu kalimat</h3></summary>
  <p><strong>Catatan:</strong> Menangani kalimat campuran seperti 'Setiap bilangan genap adalah jumlah dua bilangan ganjil'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ekspresi bersarang yang memadukan $\forall\to$ di luar dan $\exists\land$ di dalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapis luar (universal): $\forall n\,(\text{Genap}(n) \to \dots)$.</li>
    <li>Lapis dalam (eksistensial): $\exists a\,\exists b\,(\text{Ganjil}(a) \land \text{Ganjil}(b) \land n = a + b)$.</li>
    <li>Menegasikan seluruh kalimat untuk melihat apa yang diperlukan jika klaim salah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kalimat bersarang campuran, pembatas variabel $\forall$ selalu memakai $\to$, sedangkan pembatas variabel $\exists$ selalu memakai $\land$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun lapis luar lebih dulu menggunakan $\to$, lalu bangun lapis dalam di dalam konsekuen menggunakan $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap bilangan bulat positif lebih dari 1 memiliki pembagi prima.' Rumus: $\forall n \in \mathbb{Z}\,((n > 1) \to \exists p\,(\text{Prima}(p) \land p \mid n))$. Negasi: $\exists n \in \mathbb{Z}\,((n > 1) \land \forall p\,(\text{Prima}(p) \to p \nmid n))$. Latihan: Uji apakah $n = 15$ memenuhi klaim tersebut dengan menyebut saksi $p$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema fundamental aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok operator campuran (Bab 9–10). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda $\to$ dan $\land$ di antara kedua lapis kuantor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Domain kosong dan kebenaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji perilaku kuantor tunggal maupun bersarang ketika domain semesta bernilai kosong ($D = \emptyset$): mengapa $\forall x\, P(x)$ bernilai B secara hampa, mengapa $\exists x\, P(x)$ bernilai S, serta bagaimana kombinasi bersarang dihitung.</p>
  <details>
  <summary><h3>A. Nilai kebenaran $\forall x\, P(x)$ dan $\exists x\, P(x)$ pada domain kosong</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan baku logika klasik ketika $D = \emptyset$ tidak memiliki satu pun anggota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dan menjelaskan alasan nilai B untuk $\forall$ dan S untuk $\exists$ pada himpunan kosong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\forall x \in \emptyset\, P(x)$ bernilai B karena tidak ada contoh penyangkal di $\emptyset$.</li>
    <li>$\exists x \in \emptyset\, P(x)$ bernilai S karena tidak ada saksi di $\emptyset$.</li>
    <li>Menghubungkan dengan sifat konsisten negasi: $\neg\forall x \in \emptyset\, P(x) \equiv \exists x \in \emptyset\,\neg P(x) = \text{S}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain kosong $D = \emptyset$, setiap kalimat universal $\forall x \in D\, P(x)$ bernilai B secara hampa (<em>vacuously true</em>), sedangkan setiap kalimat eksistensial $\exists x \in D\, P(x)$ bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengevaluasi kuantor tunggal pada $\emptyset$, langsung lihat jenis kuantor terluarnya: $\forall \to \text{B}$, $\exists \to \text{S}$, tanpa mempedulikan isi predikat $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $D = \{n \in \mathbb{N} \mid n < 0\} = \emptyset$. Kalimat $\forall x \in D\,(x^2 = -5)$ bernilai B (tak ada anggota $D$ yang melanggar), sedangkan $\exists x \in D\,(x = x)$ bernilai S (tak ada anggota $D$ yang bisa dipilih sebagai saksi). Latihan: Tentukan nilai $\forall x \in \emptyset\,(x \neq x)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika bebas (<em>free logic</em>) yang mengizinkan istilah tanpa rujukan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep benar secara hampa dari Buku 04 Bab 3 ke ranah kuantor. (Sumber: SEP Classical Logic; Rosen 2019, Ch. 1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\forall x \in \emptyset\,(x = x)$ bernilai S karena tidak ada objek untuk dibandingkan.</p>
  </details>
  <details>
  <summary><h3>B. Kuantor bersarang pada dua domain kosong ($\emptyset \times \emptyset$)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan domain kosong dari luar ke dalam pada keempat kombinasi $\forall\forall, \forall\exists, \exists\forall, \exists\exists$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keempat susunan dua kuantor ketika $D_x = D_y = \emptyset$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\forall x \in \emptyset\,\forall y \in \emptyset\, P(x, y)$ = B.</li>
    <li>$\forall x \in \emptyset\,\exists y \in \emptyset\, P(x, y)$ = B (kuantor luar $\forall$ di $\emptyset$ langsung B!).</li>
    <li>$\exists x \in \emptyset\,\forall y \in \emptyset\, P(x, y)$ = S dan $\exists x \in \emptyset\,\exists y \in \emptyset\, P(x, y)$ = S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain kosong $D = \emptyset$, nilai kebenaran kalimat $Q_1 x \in \emptyset\, Q_2 y \in \emptyset\, P(x, y)$ ditentukan sepenuhnya oleh kuantor terluar $Q_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dari paling kiri: jika kuantor terluar adalah $\forall$ atas $\emptyset$, berhenti dan tulis B; jika $\exists$ atas $\emptyset$, berhenti dan tulis S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $D = \emptyset$ dan $P(x, y): (x < y)$. Maka $\forall x \in D\,\exists y \in D\,(x < y)$ bernilai B karena tak ada satu pun $x \in D$ yang bisa gagal mencari pasangan $y$. Sebaliknya $\exists x \in D\,\forall y \in D\,(x < y)$ bernilai S karena tak ada $x$ di $D$. Latihan: Periksa konsistensi negasi dari $\forall x \in \emptyset\,\exists y \in \emptyset\, P(x, y)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan domain kosong sebagai uji batas logika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11.A dengan struktur luar-ke-dalam di Bab 1.B. (Sumber: SEP Classical Logic).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi $\exists y \in \emptyset$ menjadi S lebih dulu lalu menyimpulkan $\forall x \in \emptyset\,\text{S}$ bernilai S (salah!).</p>
  </details>
  <details>
  <summary><h3>C. Satu domain non-kosong dan satu domain kosong</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus asimetris $D_x \neq \emptyset, D_y = \emptyset$ dan sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nilai kebenaran $\forall x \in A\,\exists y \in \emptyset\, P(x, y)$ dari $\forall x \in \emptyset\,\exists y \in A\, P(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $A = \{1, 2\}$ dan $B = \emptyset$: $\forall x \in A\,\exists y \in B\, P(x, y)$ = S (karena $x=1$ tidak menemukan saksi di $\emptyset$).</li>
    <li>Jika $A = \emptyset$ dan $B = \{1, 2\}$: $\forall x \in A\,\exists y \in B\, P(x, y)$ = B (tidak ada $x$ yang gagal).</li>
    <li>$\exists x \in \emptyset\,\forall y \in B\, P(x, y)$ = S, tetapi $\exists x \in B\,\forall y \in \emptyset\, P(x, y)$ = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika hanya satu domain yang kosong, kuantor dalam atas $\emptyset$ berubah menjadi konstanta logis (B untuk $\forall y \in \emptyset$, S untuk $\exists y \in \emptyset$) yang kemudian dievaluasi oleh kuantor luar atas himpunan non-kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan dari dalam bila domain luar tidak kosong: ganti $\forall y \in \emptyset\,(\dots)$ menjadi B dan $\exists y \in \emptyset\,(\dots)$ menjadi S, lalu evaluasi kuantor luarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $A = \{5\}$ dan $B = \emptyset$. Evaluasi $\exists x \in A\,\forall y \in B\,(x > y)$: bagian dalam $\forall y \in \emptyset\,(x > y)$ bernilai B; lalu $\exists x \in \{5\}\,\text{B}$ bernilai B (saksi $x=5$). Namun $\forall x \in A\,\exists y \in B\,(x > y)$ memberi $\forall x \in \{5\}\,\text{S} = \text{S}$. Latihan: Tentukan nilai $\forall y \in \emptyset\,\exists x \in \{5\}\,(x > y)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implikasi sintaksis logika orde pertama bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali pentingnya urutan evaluasi luar-ke-dalam di Bab 1–2. (Sumber: SEP Classical Logic).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan bahwa asal ada satu domain kosong, seluruh rumus otomatis bernilai B.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa aturan $\forall x\, P(x) \to \exists x\, P(x)$ gagal di domain kosong</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat 'domain tidak kosong' pada hukum inferensi logika klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara ringkas mengapa $\forall x\, P(x)$ tidak menyiratkan $\exists x\, P(x)$ bila $D = \emptyset$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di $D = \emptyset$: anteseden $\forall x\, P(x)$ bernilai B, konsekuen $\exists x\, P(x)$ bernilai S.</li>
    <li>Implikasi $\text{B} \to \text{S}$ bernilai S.</li>
    <li>Mengapa buku teks standar mengasumsikan domain semesta selalu tidak kosong ($D \neq \emptyset$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum penurunan $\forall x\, P(x) \to \exists x\, P(x)$ dan $\exists x\,\forall y\, P(x, y) \to \forall y\,\exists x\, P(x, y)$ mensyaratkan domain tidak kosong (pada $\emptyset$, $\forall\exists$ = B sementara $\exists\forall$ = S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah asumsi $D \neq \emptyset$ tertulis di awal soal sebelum menerapkan penurunan dari $\forall$ ke $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\forall x \in \emptyset\,\forall y \in \emptyset\, P(x, y) \to \exists x \in \emptyset\,\exists y \in \emptyset\, P(x, y)$. Ruas kiri bernilai B, ruas kanan bernilai S, sehingga implikasi bernilai $\text{B} \to \text{S} = \text{S}$. Latihan: Uji apakah $\exists x \in \emptyset\,\forall y \in \emptyset\, P(x, y) \to \forall y \in \emptyset\,\exists x \in \emptyset\, P(x, y)$ tetap bernilai B pada domain kosong!</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan inferensi formal di Buku 13 mengadopsi asumsi baku $D \neq \emptyset$.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi catatan pengaman bagi Bab 6.E dan Buku 13. (Sumber: SEP Classical Logic).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan argumen 'ambil satu $x_0$ di domain' saat domain belum dijamin tidak kosong.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi praktis: aturan 'tidak ada pelanggar' pada daftar kosong</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kebenaran hampa domain kosong dengan pemrograman dasar dan audit data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami perilaku fungsi pengecekan `all([]) == True` dan `any([]) == False` dari sudut pandang logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyamakan `all(predikat, koleksi)` dengan $\forall x \in \text{koleksi}\, P(x)$.</li>
    <li>Menyamakan `any(predikat, koleksi)` dengan $\exists x \in \text{koleksi}\, P(x)$.</li>
    <li>Menerapkan pada contoh audit daftar tugas yang sudah kosong.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara komputasional, kuantor universal atas himpunan kosong mengembalikan `True` (identitas operasi AND), sedangkan kuantor eksistensial mengembalikan `False` (identitas operasi OR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika daftar bernilai kosong: tanyakan 'apakah ada item yang melanggar?' (tidak $\to \forall$ = B) dan 'apakah ada item yang cocok?' (tidak $\to \exists$ = S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem akademik memeriksa syarat 'semua nilai yang belum lulus sudah mengikuti remedial'. Jika seorang siswa tidak punya nilai yang belum lulus (himpunan kosong $\emptyset$), maka sistem mengembalikan B (lulus syarat). Latihan: Jika syarat diganti 'ada minimal satu nilai yang sudah diremedial', apa keluarannya bagi siswa tanpa nilai gagal?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis kode bahasa pemrograman kompleks; hanya konsep Boolean.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori domain kosong ke konteks praktis Bab 18. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap `all([])` seharusnya mengembalikan `False` karena 'tidak ada yang diperiksa'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kuantor pada relasi ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kuantor bersarang untuk membaca, menguji, dan menegasikan tiga aksioma klasik relasi ekuivalen: refleksif, simetris, dan transitif.</p>
  <details>
  <summary><h3>A. Sifat refleksif ($\forall x\, R(x, x)$) dan cara membantahnya</h3></summary>
  <p><strong>Catatan:</strong> Menulis dan menguji apakah setiap elemen berhubungan dengan dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi sifat refleksif pada relasi angka maupun graf kecil serta menemukan satu penyangkal bila gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi simbolik: $\forall x \in D\, R(x, x)$.</li>
    <li>Negasi (tidak refleksif): $\exists x \in D\,\neg R(x, x)$.</li>
    <li>Membedakan tidak refleksif dari irrefleksif ($\forall x\,\neg R(x, x)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi $R$ pada himpunan $D$ disebut refleksif apabila untuk setiap $x \in D$, pasangan $(x, x)$ termasuk dalam $R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa diagonal utama matriks relasi atau uji langsung dengan mengganti $y$ menjadi $x$ pada rumus $R(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi '$x \le y$' pada $\mathbb{Z}$ bersifat refleksif karena untuk setiap $x \in \mathbb{Z}$ berlaku $x \le x$ (B). Relasi '$x < y$' tidak refleksif (misal $x = 3$, $3 < 3$ bernilai S). Latihan: Uji sifat refleksif relasi '$x + y$ genap' pada $\mathbb{Z}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan partisi kelas ekuivalen secara penuh berada di rumpun Teori Himpunan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9.E ke tiga aksioma utuh. (Sumber: Rosen 2019, Ch. 9.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu elemen $a$ yang memenuhi $R(a, a)$ sudah cukup untuk menyebut relasi refleksif.</p>
  </details>
  <details>
  <summary><h3>B. Sifat simetris ($\forall x\,\forall y\,(R(x, y) \to R(y, x))$) dan negasinya</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kuantor universal ganda berimplikasi untuk sifat bolak-balik relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesimetrisan relasi maupun membantahnya dengan satu pasangan $(x_0, y_0)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $\forall x\,\forall y\,(R(x, y) \to R(y, x))$.</li>
    <li>Negasi: $\exists x\,\exists y\,(R(x, y) \land \neg R(y, x))$.</li>
    <li>Contoh matriks simetris: entri $(i, j)$ sama dengan $(j, i)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi $R$ pada $D$ disebut simetris apabila setiap kali $(x, y) \in R$, pasangan kebalikannya $(y, x)$ juga berada di $R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan $R(x, y)$ benar, lalu turunkan bahwa $R(y, x)$ pasti benar; jika gagal, tunjukkan pasangan konkret $(x_0, y_0)$ di mana $(x_0, y_0) \in R$ tetapi $(y_0, x_0) \notin R$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi '$x \equiv y \pmod 3$' pada $\mathbb{Z}$ simetris: jika $3 \mid (x - y)$, maka $3 \mid (y - x)$ karena $y - x = -(x - y)$ (B). Sebaliknya relasi '$x$ lebih tua dari $y$' tidak simetris (jika Ani lebih tua dari Budi, Budi tidak lebih tua dari Ani). Latihan: Uji sifat simetris relasi '$xy \ge 0$' pada $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutupan simetris (<em>symmetric closure</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.B dan Bab 9.E. (Sumber: Rosen 2019, Ch. 9.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya kasus $x = y$ (diagonal) lalu menyimpulkan relasi simetris.</p>
  </details>
  <details>
  <summary><h3>C. Sifat transitif ($\forall x\,\forall y\,\forall z\,((R(x, y) \land R(y, z)) \to R(x, z))$)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola tiga kuantor universal berturut untuk menguji rantai penghubung dua langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan transitivitas relasi dan mencari tripel penyangkal $(x_0, y_0, z_0)$ saat gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tiga variabel: $\forall x\,\forall y\,\forall z\,((R(x, y) \land R(y, z)) \to R(x, z))$.</li>
    <li>Negasi: $\exists x\,\exists y\,\exists z\,(R(x, y) \land R(y, z) \land \neg R(x, z))$.</li>
    <li>Catatan penting: tripel dengan $x = z$ ikut tercakup jika $R(x, y)$ dan $R(y, x)$ benar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi $R$ bersifat transitif apabila tidak ada satu pun jalan dua langkah $(x, y) \in R, (y, z) \in R$ yang tidak memiliki jalan pintas $(x, z) \in R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sembarang $x, y, z$ dengan $R(x, y)$ dan $R(y, z)$ benar, lalu buktikan $R(x, z)$ benar. Jika gagal, tulis eksplisit tripel $(x_0, y_0, z_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi '$|x - y| \le 1$' pada $\mathbb{Z}$ tidak transitif. Ambil tripel $(x_0, y_0, z_0) = (1, 2, 3)$: $|1-2|=1 \le 1$ (B) dan $|2-3|=1 \le 1$ (B), tetapi $|1-3|=2 \not\le 1$ (S). Latihan: Buktikan bahwa relasi '$x$ habis membagi $y$' pada $\mathbb{Z}^+$ bersifat transitif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Warshall untuk <em>transitive closure</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung tiga kuantor universal di Bab 8.D. (Sumber: Rosen 2019, Ch. 9.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek kasus $x = z$ pada relasi hingga kecil seperti $R = \{(1, 2), (2, 1)\}$ (butuh $(1, 1)$ dan $(2, 2)$ agar transitif).</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan tiga syarat menjadi satu definisi relasi ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun konjungsi dari tiga kalimat berkuantor dan menegasikannya secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat 'bukan relasi ekuivalen' sebagai disjungsi dari kegagalan salah satu aksioma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalen $\equiv$ Refleksif $\land$ Simetris $\land$ Transitif.</li>
    <li>Bukan ekuivalen $\equiv$ ($\neg$Refleksif) $\lor$ ($\neg$Simetris) $\lor$ ($\neg$Transitif).</li>
    <li>Cukup meruntuhkan satu aksioma untuk membuktikan suatu relasi bukan ekuivalen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan $R$ adalah relasi ekuivalen, ketiga aksioma wajib dibuktikan B. Untuk membantahnya, cukup tunjukkan satu contoh penyangkal pada salah satu aksioma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji berurutan dari yang paling cepat: refleksif (1 variabel) $\to$ simetris (2 variabel) $\to$ transitif (3 variabel). Segera berhenti bila satu gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi '$x - y$ genap' pada $\mathbb{Z}$ adalah ekuivalen: refleksif ($x-x=0$ genap), simetris (jika $x-y=2k$ maka $y-x=-2k$ genap), dan transitif (jika $x-y=2k, y-z=2m$ maka $x-z=2(k+m)$ genap). Latihan: Tunjukkan aksioma mana yang pertama kali gagal pada relasi '$x \cdot y > 0$' di $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema fundamental partisi relasi ekuivalen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 12.A–C dan hukum De Morgan dari Buku 03. (Sumber: Rosen 2019, Ch. 9.1; 9.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira untuk membuktikan 'bukan relasi ekuivalen' harus menggagalkan ketiga aksioma sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan klasik: 'bukti' refleksif dari simetris + transitif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa tidak semua relasi simetris dan transitif otomatis refleksif (unsur terisolasi!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cacat argumen 'karena $R(x, y) \to R(y, x)$, pakai transitif maka $R(x, x)$' menggunakan kuantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Argumen salah itu hanya membuktikan: $\forall x\,(\exists y\, R(x, y) \to R(x, x))$.</li>
    <li>Jika ada elemen $x_0$ tanpa satu pun pasangan $y$, maka $R(x_0, x_0)$ tidak wajib benar.</li>
    <li>Contoh penyangkal: $D = \{1, 2\}$ dan $R = \{(1, 1)\}$ (simetris & transitif, tapi tidak refleksif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $(\text{Simetris} \land \text{Transitif}) \to \text{Refleksif}$ bernilai S; ia baru sah bila ditambah syarat $\forall x\,\exists y\, R(x, y)$ (setiap elemen terhubung ke minimal satu elemen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah variabel $y$ yang dipakai pada langkah 'ambil $y$ sehingga $R(x, y)$' benar-benar dijamin ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{a, b\}$, relasi kosong $R = \emptyset$ bersifat simetris (B secara hampa) dan transitif (B secara hampa), tetapi tidak refleksif karena $(a, a) \notin R$. Latihan: Tambahkan satu pasangan pada $R = \{(1, 1)\}$ di $D = \{1, 2\}$ agar relasi menjadi ekuivalen!</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tingkat menengah sebagai puncak literasi kuantor.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5, Bab 11, dan Bab 12.A–C. (Sumber: Rosen 2019, Ch. 9.1, Exercise 31).</p>
  <h4>Kesalahan umum</h4>
  <p>Diam-diam mengasumsikan $\forall x\,\exists y\, R(x, y)$ padahal tidak tertulis di definisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Membaca pernyataan matematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih membaca dan membedah definisi serta teorema matematika populer yang memuat 2 hingga 3 kuantor bersarang (batas himpunan, kelipatan, fungsi konstan/naik, kerapatan bilangan) — tanpa masuk ke penerapan limit $\varepsilon$-$\delta$ yang menjadi milik cabang Calculus Buku 03.</p>
  <details>
  <summary><h3>A. Membaca definisi fungsi injektif (satu-ke-satu) dan surjektif (pada)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan struktur $\forall\forall\to$ pada injektif vs. $\forall\exists$ pada surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis definisi serta negasi injektif dan surjektif dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Injektif: $\forall x_1\,\forall x_2\,(f(x_1) = f(x_2) \to x_1 = x_2)$. Negasi: $\exists x_1\,\exists x_2\,(f(x_1) = f(x_2) \land x_1 \neq x_2)$.</li>
    <li>Surjektif ($f: A \to B$): $\forall y \in B\,\exists x \in A\,(f(x) = y)$. Negasi: $\exists y \in B\,\forall x \in A\,(f(x) \neq y)$.</li>
    <li>Membedakan bukti 'gagal injektif' (2 input sama output) dari 'gagal surjektif' (1 output tanpa input).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f: A \to B$ disebut injektif bila setiap pasangan input berbeda menghasilkan output berbeda, dan surjektif bila setiap anggota kodomain $B$ menjadi output minimal satu anggota domain $A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membantah injektif, cari dua angka $x_1 \neq x_2$ dengan $f(x_1) = f(x_2)$. Untuk membantah surjektif, cari satu $y_0 \in B$ yang tak punya prapeta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $f: \mathbb{R} \to \mathbb{R}$ dengan $f(x) = x^2$. Tidak injektif: $x_1 = 2, x_2 = -2$ memberi $f(2)=f(-2)=4$. Tidak surjektif: pilih $y_0 = -1 \in \mathbb{R}$; tak ada $x \in \mathbb{R}$ dengan $x^2 = -1$. Latihan: Tentukan apakah $g: \mathbb{Z} \to \mathbb{Z}$, $g(x) = 2x$ bersifat injektif dan/atau surjektif!</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat fungsi lanjutan (komposisi, invers, bijektif) dibahas penuh pada Buku 22–23.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3, Bab 5, Bab 7, dan Bab 9. (Sumber: Rosen 2019, Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacaukan kodomain $B$ dengan daerah hasil sehingga mengira $f(x) = x^2$ selalu surjektif.</p>
  </details>
  <details>
  <summary><h3>B. Membaca definisi himpunan terbatas di atas dan elemen maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membedakan $\exists M\,\forall x\,(x \le M)$ (terbatas di atas) dengan $\exists M \in S\,\forall x \in S\,(x \le M)$ (memiliki maksimum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas atas yang boleh berada di luar himpunan dari maksimum yang wajib di dalam himpunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbatas di atas di $\mathbb{R}$: $\exists M \in \mathbb{R}\,\forall x \in S\,(x \le M)$.</li>
    <li>Memiliki maksimum: $\exists M \in S\,\forall x \in S\,(x \le M)$.</li>
    <li>Negasi terbatas di atas: $\forall M \in \mathbb{R}\,\exists x \in S\,(x > M)$ (tidak terbatas di atas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan kuantor antara $M \in \mathbb{R}$ dan $M \in S$ menentukan apakah himpunan terbuka seperti $(0, 1)$ terbatas (ya, $M=1$) atau memiliki maksimum (tidak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa domain variabel $M$ tepat setelah tanda $\exists$: apakah wajib anggota $S$ atau boleh sembarang anggota semesta $\mathbb{R}$?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $S = (0, 1) \subset \mathbb{R}$, $\exists M \in \mathbb{R}\,\forall x \in S\,(x \le M)$ bernilai B (pilih $M = 1$). Namun $\exists M \in S\,\forall x \in S\,(x \le M)$ bernilai S karena untuk setiap $M \in (0, 1)$, pilih $x = (M+1)/2 \in (0, 1)$ sehingga $x > M$. Latihan: Tulis negasi 'terbatas di bawah' untuk $S \subseteq \mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma kelengkapan supremum secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 6 (*Pola ada setiap*). (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap himpunan terbatas di atas pasti memiliki elemen terbesar di dalam himpunan itu sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Membaca definisi keterbagian dan kelipatan persekutuan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola $\exists k$ di dalam pernyataan teori bilangan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'setiap kelipatan 6 adalah kelipatan 3' dan 'bilangan ganjil' menjadi kuantor bersarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $a \mid b$: $\exists k \in \mathbb{Z}\,(b = a \cdot k)$.</li>
    <li>'$n$ adalah kelipatan persekutuan dari $a$ dan $b$': $\exists k_1 \in \mathbb{Z}\,(n = a k_1) \land \exists k_2 \in \mathbb{Z}\,(n = b k_2)$.</li>
    <li>Nama variabel pengali $k_1$ dan $k_2$ wajib dibedakan!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua kondisi eksistensi muncul dalam satu definisi, setiap klaim harus memiliki variabel pengali terpisah ($k_1, k_2$) agar tidak memaksa nilai pengali yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap kalimat '$a$ membagi $b$' dengan '$\exists k \in \mathbb{Z}\,(b = ak)$' memakai huruf $k$ baru yang belum terpakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika $a \mid b$ dan $a \mid c$, maka $a \mid (b + c)$' ditulis $\forall a\,\forall b\,\forall c\,((\exists k_1\,(b = ak_1) \land \exists k_2\,(c = ak_2)) \to \exists k_3\,(b+c = ak_3))$. Saksi penutupnya jelas: $k_3 = k_1 + k_2 \in \mathbb{Z}$. Latihan: Tulis definisi 'bilangan bulat $a$ dan $b$ memiliki faktor persekutuan lebih dari 1' memakai kuantor!</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Euclid dan FPB penuh berada pada cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10.C (saksi berbeda) ke matematika sekolah. (Sumber: Rosen 2019, Ch. 4.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu huruf $k$ yang sama untuk $b = ak$ dan $c = ak$, seolah memaksa $b = c$.</p>
  </details>
  <details>
  <summary><h3>D. Membaca definisi fungsi naik dan fungsi konstan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur $\forall x_1\,\forall x_2$ pada sifat global fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis definisi serta negasi fungsi naik tegas dan fungsi konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Naik tegas: $\forall x_1\,\forall x_2\,(x_1 < x_2 \to f(x_1) < f(x_2))$.</li>
    <li>Konstan: $\exists c\,\forall x\,(f(x) = c)$ (setara dengan $\forall x_1\,\forall x_2\,(f(x_1) = f(x_2))$).</li>
    <li>Negasi konstan: $\exists x_1\,\exists x_2\,(f(x_1) \neq f(x_2))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyatakan fungsi konstan dapat memakai dua pola ekuivalen: $\exists c\,\forall x\,(f(x) = c)$ atau $\forall x_1\,\forall x_2\,(f(x_1) = f(x_2))$ (pada domain tak kosong).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan definisi dua titik ($x_1, x_2$) untuk membantah konstan atau naik tegas dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji apakah $f(x) = x^2$ naik tegas pada $\mathbb{R}$. Ambil $x_1 = -2, x_2 = 1$: benar $-2 < 1$, tetapi $f(-2) = 4$ dan $f(1) = 1$, sehingga $f(-2) < f(1)$ salah. Jadi $f$ tidak naik tegas. Latihan: Tuliskan definisi simbolik untuk 'fungsi $f$ turun lemah (tak naik)'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai turunan kalkulus $f'(x)$.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 dan Bab 9. (Sumber: Rosen 2019, Ch. 1.5; Ch. 2.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis fungsi konstan sebagai $\forall x\,\exists c\,(f(x) = c)$ (itu selalu benar untuk semua fungsi, cukup pilih $c = f(x)$!).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan singkat menuju negasi pernyataan analisis ($\forall\exists\forall$)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pola umum tiga lapis $\forall\varepsilon\,\exists\delta\,\forall x\,(P \to Q)$ sebagai latihan pembacaan sintaksis murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan struktur luar-ke-dalam dan bentuk negasi sintaksis dari pola tiga kuantor $\forall\exists\forall$ tanpa masuk ke teori limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur pola: $\forall a\,\exists b\,\forall c\,(A(a, b, c) \to B(a, b, c))$.</li>
    <li>Langkah negasi: balik ketiga kuantor ($\exists a\,\forall b\,\exists c$), ubah $\to$ menjadi $\land$, dan negasikan $B$.</li>
    <li>Hasil: $\exists a\,\forall b\,\exists c\,(A(a, b, c) \land \neg B(a, b, c))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pernyataan berbentuk $\forall a > 0\,\exists b > 0\,\forall c\,(A \to B)$ memiliki negasi sintaksis baku $\exists a > 0\,\forall b > 0\,\exists c\,(A \land \neg B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan Bab 7.A dan Bab 9.C secara mekanis sambil mempertahankan seluruh pembatas ($>0$) tetap positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan pola sintaksis $\forall a > 0\,\exists b > 0\,\forall c\,(c > b \to |f(c) - L| < a)$. Hasilnya: $\exists a > 0\,\forall b > 0\,\exists c\,(c > b \land |f(c) - L| \ge a)$. Latihan: Identifikasi mana variabel yang boleh bergantung pada $a$ dan $b$ pada pernyataan tersebut!</p>
  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan, penerapan mendalam negasi definisi limit $\varepsilon$-$\delta$ berada pada cabang <em>Calculus Buku 03</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan lintas-cabang menuju Calculus Buku 03. (Sumber: Piñeiro, Lecture 5; Rosen 2019, Ch. 1.5, Example 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasi pembatas $a > 0$ menjadi $a \le 0$ atau meninggalkan tanda panah $\to$ di dalam negasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan umum kuantor bersarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling sering terjadi saat memanipulasi kuantor bersarang: menukar kuantor berbeda jenis, menegasi sebagian saja, membalik pembatas domain, menimpa nama variabel, serta salah memilih operator $\to$ vs. $\land$.</p>
  <details>
  <summary><h3>A. Menukar $\forall x\,\exists y$ menjadi $\exists y\,\forall x$ tanpa sadar</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi jebakan 'setiap orang punya satu ...' yang diam-diam ditafsirkan 'ada satu ... untuk semua'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memperbaiki argumen yang diam-diam menukar ketergantungan saksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan kesalahan logis klasik pada kalimat fungsi konstan: $\forall x\,\exists c\,(f(x) = c)$ vs. $\exists c\,\forall x\,(f(x) = c)$.</li>
    <li>Menguji dengan domain 2 elemen ($D = \{1, 2\}$) sebagai detektor instan.</li>
    <li>Menyarankan penulisan catatan eksplisit '$y$ bergantung pada $x$'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan penukaran kuantor (<em>quantifier shift fallacy</em>) terjadi saat menyimpulkan $\exists y\,\forall x\, P(x, y)$ dari premis $\forall x\,\exists y\, P(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali selesai menyusun saksi $y$, periksa: apakah rumus $y$ memuat huruf $x$? Jika ya, $\exists y$ tidak boleh dipindah ke sebelah kiri $\forall x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Premis benar: 'Setiap bilangan bulat memiliki bilangan bulat yang lebih besar darinya' ($\forall x\,\exists y\,(y > x)$). Kesimpulan keliru: 'Ada satu bilangan bulat yang lebih besar dari seluruh bilangan bulat' ($\exists y\,\forall x\,(y > x)$). Latihan: Identifikasi mana variabel yang bergantung dalam 'Setiap segitiga memiliki lingkaran dalam'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daftar lengkap sesat pikir informal (cakupan Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan Bab 2 dan Bab 6.E. (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua kalimat dengan kata 'setiap' dan 'ada' selalu bisa dibalik posisinya untuk kemudahan membaca.</p>
  </details>
  <details>
  <summary><h3>B. Negasi setengah jalan dan lupa membalik semua kuantor</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit hasil negasi seperti $\neg(\forall x\,\exists y\, P) \equiv \exists x\,\exists y\,\neg P$ yang lupa membalik kuantor kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil negasi menggunakan uji paritas jumlah tanda $\neg$ dan pembalikan tiap kuantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan 1: hanya membalik kuantor paling luar.</li>
    <li>Kesalahan 2: membalik semua kuantor tetapi lupa menegasikan predikat terdalam.</li>
    <li>Kesalahan 3: ikut membalik urutan variabel ($x, y \to y, x$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam negasi penuh atas $k$ kuantor berturut, seluruh $k$ kuantor wajib berubah jenis ($\forall \leftrightarrow \exists$), urutan variabel tetap sama, dan predikat terdalam wajib dinegasikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 3 poin setiap selesai menegasi: (1) apakah semua $k$ kuantor terbalik? (2) apakah urutan variabel sama? (3) apakah $\neg$ sudah di dalam predikat?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi salah dari $\forall x\,\exists y\,(x \cdot y = 0)$ adalah $\exists x\,\exists y\,(x \cdot y \neq 0)$ (kuantor dalam lupa dibalik). Negasi benar: $\exists x\,\forall y\,(x \cdot y \neq 0)$. Latihan: Temukan dua kesalahan pada klaim bahwa negasi $\exists a\,\forall b\,\forall c\,(a + b = c)$ adalah $\forall a\,\forall b\,\exists c\,(a + b = c)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan manipulasi simbol.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7.A–B. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang hasil negasi terlalu cepat tanpa menghitung satu demi satu kuantor yang dilewati $\neg$.</p>
  </details>
  <details>
  <summary><h3>C. Salah memilih $\land$ vs. $\to$ pada pembatas kuantor</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan klasik $\forall x\,(P(x) \land Q(x))$ dan $\exists x\,(P(x) \to Q(x))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung mengenali pasangan operator terbalik dan memperbaikinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\forall x\,(P(x) \land Q(x))$ terlalu kuat karena menuntut seluruh semesta memenuhi $P$.</li>
    <li>$\exists x\,(P(x) \to Q(x))$ terlalu lemah karena langsung B bila ada satu saja objek di luar $P$.</li>
    <li>Aturan cepat: $\forall$ selalu berpasangan dengan $\to$; $\exists$ selalu berpasangan dengan $\land$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika predikat orde pertama, dua kombinasi pembatas yang sah adalah $\forall x\,(P(x) \to Q(x))$ dan $\exists x\,(P(x) \land Q(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dengan satu objek di luar kategori $P$: untuk $\forall$, objek luar harus memberi nilai B; untuk $\exists$, objek luar tidak boleh membuat kalimat B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain manusia, kalimat keliru $\exists x\,(\text{Dokter}(x) \to \text{Terbang}(x))$ bernilai B hanya karena ada satu orang non-dokter! Bentuk yang benar untuk 'ada dokter yang bisa terbang' adalah $\exists x\,(\text{Dokter}(x) \land \text{Terbang}(x))$. Latihan: Perbaiki $\forall x\,(\text{Kucing}(x) \land \text{Mamalia}(x))$ pada domain semua hewan!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengecualian semantik khusus di luar logika klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 9.A dan Bab 10.A. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kata 'dan' pada 'Ada $A$ dan $B$' benar, lalu meniru $\land$ pula untuk 'Setiap $A$ adalah $B$'.</p>
  </details>
  <details>
  <summary><h3>D. Penimpaan nama variabel (<em>variable shadowing</em>) dan salah cakupan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kebingungan yang muncul bila huruf $x$ dipakai dua kali oleh dua kuantor bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merapikan ekspresi dengan mengganti nama variabel terikat yang bertabrakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh membingungkan: $\forall x\,(P(x) \to \exists x\, Q(x, x))$.</li>
    <li>Aturan penggantian nama variabel terikat (<em>alpha-renaming</em>): ganti variabel dalam menjadi huruf baru ($y$) yang belum dipakai.</li>
    <li>Pentingnya tanda kurung saat kuantor dicampur dengan $\land$ atau $\lor$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kemunculan variabel terikat selalu mengacu pada kuantor terdekat yang melingkupinya; penggunaan ulang nama huruf yang sama sebaiknya dihindari dengan mengganti namanya menjadi huruf berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit huruf: pastikan setiap kuantor yang bersarang memakai huruf variabel berbeda ($x, y, z, w$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah $\forall x\,(x > 0 \to \exists x\,(x^2 = 9))$ menjadi $\forall x\,(x > 0 \to \exists y\,(y^2 = 9))$ agar jelas bahwa $x$ di luar dan $y$ di dalam independen. Latihan: Perbaiki penamaan variabel pada $\exists x\,\forall x\,(x + x = 0)$ dengan hati-hati!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori lambda calculus secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan kebersihan notasi sebelum menulis bukti pada Bab 16. (Sumber: SEP Classical Logic).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua $x$ pada $\forall x\,(P(x) \to \exists x\, Q(x))$ merujuk ke objek yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Membuktikan $\forall\forall$ dengan contoh atau membantah $\exists\exists$ dengan satu gagal</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit kesalahan strategi pembuktian dasar pada dua kuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi bukti yang tepat (variabel umum vs. contoh konkret) sesuai jenis kuantornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\forall$ dibuktikan dengan variabel sembarang (bukan 1–2 angka), dibantah dengan 1 contoh penyangkal.</li>
    <li>$\exists$ dibuktikan dengan 1 saksi konkret, dibantah dengan argumen umum atas seluruh domain.</li>
    <li>Menyusun tabel cepat strategi bukti/bantah untuk keempat pola $\forall\forall, \forall\exists, \exists\forall, \exists\exists$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian strategi pembuktian ditentukan oleh kuantor luar: bukti eksistensial bersifat konstruktif (cukup satu saksi), sedangkan bukti universal harus berlaku umum (atau mencakup seluruh elemen domain hingga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum memulai bukti, lihat kuantor paling kiri: $\forall \implies$ 'Ambil sembarang ...'; $\exists \implies$ 'Pilih ... secara spesifik'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim salah $\forall x \in \mathbb{N}\,\forall y \in \mathbb{N}\,(x + y < 10)$ tidak sah 'dibuktikan' dengan menguji $(1, 2)$ dan $(3, 4)$, melainkan mudah dibantah dengan $(5, 6)$ karena $5 + 6 = 11 \not< 10$. Latihan: Tentukan strategi pembuktian B dan S untuk $\exists x \in \mathbb{R}\,\forall y \in \mathbb{R}\,(x + y > 0)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Metode bukti formal lengkap berada di rumpun 03 (*Pembuktian Matematis*).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 16 (*Kuantor dan bukti singkat*). (Sumber: Rosen 2019, Ch. 1.5; Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tiga contoh sukses untuk 'membuktikan' pernyataan universal atas domain tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan negasi berkuantor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pelatihan intensif menegasi pernyataan berkuantor satu lapis, dua lapis, tiga lapis, serta gabungan dengan implikasi, konjungsi, disjungsi, dan biimplikasi hingga tidak ada tanda $\neg$ tersisa di luar predikat atomik.</p>
  <details>
  <summary><h3>A. Latihan negasi dua kuantor dasar ($\forall\forall, \forall\exists, \exists\forall, \exists\exists$)</h3></summary>
  <p><strong>Catatan:</strong> Melatih refleks cepat membalik seluruh pasangan kuantor dan menegasikan predikat sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis negasi keempat kombinasi dasar secara akurat dan menentukan nilai kebenarannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(\forall x\,\forall y\,(x^2 + y^2 \ge 0)) \equiv \exists x\,\exists y\,(x^2 + y^2 < 0)$.</li>
    <li>$\neg(\exists x\,\forall y\,(x \cdot y = y)) \equiv \forall x\,\exists y\,(x \cdot y \neq y)$.</li>
    <li>Memverifikasi bahwa nilai kebenaran negasi selalu berlawanan dari pernyataan asal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap pernyataan tertutup $S$, nilai kebenaran $\neg S$ wajib tepat kebalikan dari $S$ (B $\leftrightarrow$ S) pada domain yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai menegasi, lakukan cek silang: bila $S$ diketahui B, pastikan hasil negasi Anda bernilai S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $S: \forall x \in \mathbb{Z}\,\exists y \in \mathbb{Z}\,(x - y = 3)$ (B, pilih $y = x - 3$). Hasil: $\exists x \in \mathbb{Z}\,\forall y \in \mathbb{Z}\,(x - y \neq 3)$ (S). Latihan: Negasikan $\exists x \in \mathbb{R}\,\exists y \in \mathbb{R}\,(x^2 + y^2 = -4)$ dan tentukan nilai kebenaran asal maupun negasinya!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai aturan derivasi formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penerapan langsung Bab 7.A. (Sumber: Rosen 2019, Ch. 1.5, Exercise 32–33).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek ulang konsistensi nilai B/S antara kalimat asli dan negasinya.</p>
  </details>
  <details>
  <summary><h3>B. Latihan negasi tiga kuantor ($\forall\exists\forall$, $\exists\forall\exists$, dll.)</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ketelitian menggeser $\neg$ melewati tiga lapis kuantor berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan pernyataan tiga variabel dengan tepat tanpa kehilangan urutan maupun syarat batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(\forall x\,\exists y\,\forall z\, P(x, y, z)) \equiv \exists x\,\forall y\,\exists z\,\neg P(x, y, z)$.</li>
    <li>$\neg(\exists x\,\exists y\,\forall z\, Q(x, y, z)) \equiv \forall x\,\forall y\,\exists z\,\neg Q(x, y, z)$.</li>
    <li>Menjaga tanda kurung ruang lingkup agar jelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah langkah pergeseran negasi sama dengan jumlah kuantor berturut; tiap pergeseran membalik satu kuantor dari kiri ke kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu baris untuk tiap kuantor yang dibalik hingga tanda $\neg$ tepat menyentuh predikat paling dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $\exists x\,\forall y\,\exists z\,(x + y = z)$ pada $\mathbb{Z}$. Baris 1: $\forall x\,\neg\forall y\,\exists z\,(x+y=z)$. Baris 2: $\forall x\,\exists y\,\neg\exists z\,(x+y=z)$. Baris 3: $\forall x\,\exists y\,\forall z\,(x+y \neq z)$. Asli B (ambil $x=0$ lalu $z=y$), negasi S. Latihan: Negasikan $\forall x\,\forall y\,\exists z\,(x + y + z = 0)$ pada $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada maksimal tiga lapis kuantor.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 7.A dan Bab 13.E. (Sumber: Rice COMP 182).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan salah satu variabel saat menyalin ulang baris demi baris.</p>
  </details>
  <details>
  <summary><h3>C. Latihan negasi kombinasi konjungsi dan disjungsi di luar kuantor</h3></summary>
  <p><strong>Catatan:</strong> Menangani rumus seperti $\neg(\forall x\, P(x) \land \exists y\, Q(y))$ atau $\neg(\exists x\, P(x) \lor \forall y\, Q(y))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan hukum De Morgan proposisional lebih dulu sebelum mendorong $\neg$ melewati tiap kuantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(\forall x\, P(x) \land \exists y\, Q(y)) \equiv (\exists x\,\neg P(x)) \lor (\forall y\,\neg Q(y))$.</li>
    <li>$\neg(\exists x\, P(x) \lor \forall y\, Q(y)) \equiv (\forall x\,\neg P(x)) \land (\exists y\,\neg Q(y))$.</li>
    <li>Mengubah tanda $\land \leftrightarrow \lor$ tepat saat $\neg$ membelah ekspresi luar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tanda $\neg$ berada di luar dua klaim berkuantor yang dihubungkan $\land$ atau $\lor$, terapkan hukum De Morgan proposisional dahulu sebelum menggeser $\neg$ masuk ke masing-masing kuantor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi operator utama (paling luar): belah dahulu $\land/\lor$, baru dorong $\neg$ ke dalam tiap suku kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $(\exists x\,\exists y\,\neg P(x, y)) \land (\forall x\,\forall y\, Q(x, y))$. Langkah 1 (De Morgan): $(\neg\exists x\,\exists y\,\neg P(x, y)) \lor (\neg\forall x\,\forall y\, Q(x, y))$. Langkah 2 (balik kuantor): $(\forall x\,\forall y\, P(x, y)) \lor (\exists x\,\exists y\,\neg Q(x, y))$. Latihan: Sederhanakan $\neg(\forall x\,(x \ge 0) \lor \exists y\,(y^2 = 2))$ pada $\mathbb{Q}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi CNF/DNF.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Buku 03 dan Bab 7.C. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser $\neg$ ke dalam kedua kuantor tetapi lupa mengubah penghubung tengah $\land$ menjadi $\lor$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan negasi campuran implikasi dan biimplikasi di dalam kuantor</h3></summary>
  <p><strong>Catatan:</strong> Menguji bentuk $\forall x\,\forall y\,(P(x, y) \to Q(x, y))$ serta $\forall x\,\forall y\,(P(x, y) \leftrightarrow Q(x, y))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendorong negasi ke dalam implikasi dan biimplikasi di bawah kuantor bersarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg(A \to B) \equiv A \land \neg B$.</li>
    <li>$\neg(A \leftrightarrow B) \equiv (A \land \neg B) \lor (\neg A \land B)$ (tepat satu yang benar).</li>
    <li>Menerapkan pada klaim ketaksamaan dan keterbagian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biimplikasi $A \leftrightarrow B$ bernilai S tepat ketika $A$ dan $B$ memiliki nilai kebenaran berlawanan, yaitu $(A \land \neg B) \lor (\neg A \land B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $\neg(A \leftrightarrow B)$ menjadi disjungsi dua kasus pelanggaran, atau tulis singkat '$A$ tidak setara dengan $B$' sebelum diuraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $\forall x\,\forall y\,(x \cdot y = 0 \leftrightarrow (x = 0 \lor y = 0))$. Hasil: $\exists x\,\exists y\,(((xy = 0) \land x \neq 0 \land y \neq 0) \lor ((xy \neq 0) \land (x = 0 \lor y = 0)))$. Latihan: Negasikan $\forall x\,\forall y\,((x^2 = y^2) \to (x = y))$ dan berikan satu pasangan saksi penyangkal di $\mathbb{R}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan manipulasi negasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 04 (biimplikasi & negasinya) dengan Bab 7.C. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan $A \leftrightarrow B$ menjadi $\neg A \leftrightarrow \neg B$ (padahal itu ekuivalen dengan $A \leftrightarrow B$!).</p>
  </details>
  <details>
  <summary><h3>E. Uji silang negasi: menerjemahkan hasil kembali ke kalimat Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Memastikan negasi simbolik selaras secara makna dengan kalimat penyangkal sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi negasi atas 5 kalimat dunia nyata dan menulis bantahan alaminya tanpa huruf $x, y$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa apakah negasi menyangkal tepat bagian klaim yang dijanjikan kalimat asal.</li>
    <li>Menghilangkan kata kaku 'tidak benar bahwa...'.</li>
    <li>Menguji kecocokan dengan satu contoh situasi yang melanggar klaim asal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi suatu kalimat alami dianggap tuntas dan benar apabila mustahil kedua kalimat (asal dan negasi) sama-sama benar atau sama-sama salah pada skenario nyata apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu skenario hipotetis yang meruntuhkan kalimat asal, lalu cek apakah skenario itu membuat kalimat negasi Anda bernilai B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asal: 'Setiap dokter memeriksa setidaknya satu pasien setiap hari' ($\forall d\,\forall h\,\exists p\, M(d, p, h)$). Negasi: $\exists d\,\exists h\,\forall p\,\neg M(d, p, h)$ $\to$ 'Ada seorang dokter yang pada suatu hari tidak memeriksa satu pun pasien.' Skenario uji: Dokter A cuti pada hari Senin $\to$ asal S, negasi B (cocok!). Latihan: Lakukan uji silang serupa pada negasi 'Ada satu obat yang cocok untuk semua pasien'!</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada latihan mandiri pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menyiapkan transisi ke Bab 16. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis negasi yang secara logis tidak saling meniadakan dengan kalimat asal (misal mengganti 'semua' dengan 'tidak ada').</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kuantor dan bukti singkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menerjemahkan struktur kuantor bersarang menjadi kerangka bukti singkat (2–5 baris): bukti langsung universal, konstruksi saksi eksistensial, dan contoh penyangkal — tanpa mendahului aturan inferensi formal Buku 13 atau teknik bukti lengkap rumpun 03.</p>
  <details>
  <summary><h3>A. Kerangka bukti singkat untuk $\forall x\,\forall y\, P(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Menulis pembuka standar 'Ambil sembarang $x, y \in D$' lalu menurunkan $P(x, y)$ secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti langsung ringkas untuk klaim universal ganda sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: nyatakan variabel sembarang $x, y$ beserta domainnya.</li>
    <li>Baris 2–3: gunakan definisi atau manipulasi aljabar sah.</li>
    <li>Baris akhir: simpulkan $P(x, y)$ terpenuhi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka bukti $\forall x \in D_x\,\forall y \in D_y\, P(x, y)$ bersifat umum: tidak boleh mengasumsikan nilai numerik khusus bagi $x$ atau $y$ selain keanggotaan domainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 'Misal $x, y \in D$ sembarang', jabarkan rumus kiri hingga identik atau memenuhi ketaksamaan kanan, lalu tutup kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $\forall x \in \mathbb{Z}\,\forall y \in \mathbb{Z}\,((x \text{ genap} \land y \text{ genap}) \to (x + y \text{ genap}))$. Bukti: Ambil sembarang $x, y \in \mathbb{Z}$ genap; maka $x = 2k$ dan $y = 2m$ untuk suatu $k, m \in \mathbb{Z}$. Diperoleh $x + y = 2(k + m)$. Karena $k + m \in \mathbb{Z}$, $x + y$ genap. Latihan: Susun bukti 3 baris serupa untuk hasil kali dua bilangan genap!</p>
  <h4>Batas Cakupan</h4>
  <p>Metode pembuktian lengkap (induksi, kontradiksi, kasus) berada di rumpun 03 (*Pembuktian Matematis*).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan praktik pembuktian awal. (Sumber: Rosen 2019, Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Diam-diam mengganti $x = 2, y = 4$ lalu mengira sudah membuktikan seluruh $\mathbb{Z}$.</p>
  </details>
  <details>
  <summary><h3>B. Kerangka bukti singkat untuk $\forall x\,\exists y\, P(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Menulis 'Ambil sembarang $x \in D$, lalu pilih $y = f(x)$' dan membuktikan dua syarat: $y \in D$ serta $P(x, y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti eksistensi bergantung yang lengkap dan tidak melompati verifikasi domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan $x$ terlebih dahulu sebelum menyebut $y$.</li>
    <li>Menulis eksplisit rumus $y$ dalam $x$.</li>
    <li>Memverifikasi keanggotaan $y \in D$ (misal bilangan bulat atau rasional) dan menghitung $P(x, y)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti konstruktif untuk $\forall x\,\exists y\, P(x, y)$ dinyatakan tuntas bila menunjukkan baik keanggotaan saksi $y = f(x)$ di domain maupun kebenaran $P(x, f(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Template 3 kalimat: (1) 'Ambil sembarang $x \in D_x$.' (2) 'Pilih $y = \dots$; jelas $y \in D_y$ karena ...' (3) 'Substitusikan ke $P(x, y)$ dan peroleh ... (B).'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $\forall x \in \mathbb{Q}\,\exists y \in \mathbb{Q}\,(3y + x = 6)$. Bukti: Ambil sembarang $x \in \mathbb{Q}$. Pilih $y = (6 - x)/3$. Karena $x, 6 \in \mathbb{Q}$ dan $3 \neq 0$, maka $y \in \mathbb{Q}$. Substitusi: $3((6 - x)/3) + x = 6 - x + x = 6$ (B). Latihan: Buktikan $\forall n \in \mathbb{Z}\,\exists m \in \mathbb{Z}\,(n + m = 2n - 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti eksistensi non-konstruktif.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan strategi saksi dari Bab 5.A. (Sumber: Rosen 2019, Ch. 1.7; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $y = (6 - x)/3$ tanpa memeriksa apakah $y$ berada di domain yang diminta (misal gagal jika domainnya $\mathbb{Z}$!).</p>
  </details>
  <details>
  <summary><h3>C. Kerangka bukti singkat untuk $\exists x\,\forall y\, P(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Menulis 'Pilih satu konstanta $x_0 = c \in D$, lalu untuk sembarang $y \in D$ ...'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tata urutan deklarasi variabel antara bukti $\exists\forall$ dan bukti $\forall\exists$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: tetapkan konstanta spesifik $x_0$ (tanpa menyebut $y$!).</li>
    <li>Baris 2: 'Ambil sembarang $y \in D$.'</li>
    <li>Baris 3: verifikasi $P(x_0, y)$ benar untuk seluruh $y$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan kalimat dalam bukti harus mengikuti urutan kuantor dari kiri ke kanan: $x_0$ dideklarasikan dan ditetapkan nilainya sebelum $y$ diperkenalkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menulis 'Ambil sembarang $y$' di kalimat pertama ketika membuktikan $\exists x\,\forall y$ — itu justru urutan bukti $\forall y\,\exists x$!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $\exists x \in \mathbb{R}\,\forall y \in \mathbb{R}\,(x + y^2 \ge y^2)$. Bukti: Pilih $x_0 = 0 \in \mathbb{R}$. Ambil sembarang $y \in \mathbb{R}$. Maka $0 + y^2 = y^2 \ge y^2$ (B). Jadi pernyataan bernilai B. Latihan: Susun bukti 3 baris untuk $\exists m \in \mathbb{N}\,\forall n \in \mathbb{N}\,(m \mid n)$ pada $\mathbb{N} = \{1, 2, 3, \dots\}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bukti konstruktif singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang perbedaan Bab 5 dan Bab 6 dalam gaya tulis bukti. (Sumber: Rosen 2019, Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Pilih $x = y$' setelah memperkenalkan $y$, sehingga secara keliru membuktikan $\forall y\,\exists x$.</p>
  </details>
  <details>
  <summary><h3>D. Membantah klaim berkuantor melalui pembuktian negasinya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan prinsip baku: untuk membuktikan $S$ salah, cukup buktikan $\neg S$ benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hasil negasi Bab 7 dan Bab 15 sebagai rencana kerja langsung untuk menyanggah suatu teorema salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bantah $\forall\forall$ = buktikan $\exists\exists\neg$ (1 pasangan penyangkal).</li>
    <li>Bantah $\forall\exists$ = buktikan $\exists\forall\neg$ (1 nilai $x_0$ yang gagal untuk semua $y$).</li>
    <li>Bantah $\exists\forall$ = buktikan $\forall\exists\neg$ (tiap $x$ punya $y$ penggagalan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tugas 'Buktikan pernyataan $S$ bernilai salah' ekuivalen secara logis dengan tugas 'Buktikan pernyataan $\neg S$ bernilai benar'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis $\neg S$ dalam bentuk negasi terdorong penuh, (2) jalankan template bukti yang sesuai dengan kuantor paling kiri pada $\neg S$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bantah $S: \forall x \in \mathbb{R}\,\exists y \in \mathbb{R}\,(y^2 = x - 1)$. Tulis $\neg S: \exists x \in \mathbb{R}\,\forall y \in \mathbb{R}\,(y^2 \neq x - 1)$. Pilih $x_0 = 0 \in \mathbb{R}$. Ambil sembarang $y \in \mathbb{R}$. Karena $y^2 \ge 0$ dan $0 - 1 = -1 < 0$, maka $y^2 \neq -1$ (B). Jadi $\neg S$ benar, maka $S$ salah. Latihan: Bantah $\exists x \in \mathbb{R}\,\forall y \in \mathbb{R}\,(x > y)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bukti dengan kontradiksi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Bab 7, Bab 15, dan Bab 16.A–C. (Sumber: Rosen 2019, Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari penyangkal tanpa menuliskan negasinya lebih dulu sehingga syarat bantahan tidak lengkap.</p>
  </details>
  <details>
  <summary><h3>E. Membaca dan memeriksa alur deklarasi variabel pada bukti singkat</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit mikro pada bukti 4–5 baris untuk mendeteksi cacat urutan variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah sebuah bukti pendek sah atau mengandung lompatan kuantor tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek apakah setiap variabel yang dipakai sudah dideklarasikan sebelumnya.</li>
    <li>Mengecek apakah ada pembagian oleh nol yang tidak terjaga.</li>
    <li>Mengecek apakah bukti benar-benar menggunakan domain yang diminta soal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bukti dikatakan cacat urutan apabila sebuah saksi eksistensial bergantung pada variabel universal yang berada di sebelah kanannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiap kalimat dengan [Pilih $x$], [Sembarang $y$], lalu bandingkan urutan kemunculannya dengan urutan kuantor pada pernyataan target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit klaim 'Buktikan $\exists x \in \mathbb{Z}\,\forall y \in \mathbb{Z}\,(x + y = 0)$' dengan 'bukti': 'Ambil sembarang $y \in \mathbb{Z}$, pilih $x = -y$, maka $(-y)+y=0$'. Cacat: urutan [Sembarang $y$], [Pilih $x$] hanya membuktikan $\forall y\,\exists x\,(x+y=0)$, bukan $\exists x\,\forall y\,(x+y=0)$! Latihan: Tunjukkan cacat pada bukti 'Buktikan $\forall x \in \mathbb{Z}\,\exists y \in \mathbb{Z}\,(2y = x)$' yang hanya memilih $x = 4, y = 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validitas deklarasi kuantor, bukan aturan inferensi Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan menuju pemahaman formal di Buku 13 (*Aturan Inferensi Berkuantor*). (Sumber: Rosen 2019, Ch. 1.6–1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Terpukau oleh aljabar yang benar ($-y + y = 0$) tanpa memeriksa siapa yang dipilih terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita kuantor bersarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kuantor bersarang dan negasinya ke dalam soal cerita praktis: klub sekolah, jaringan komputer/surel, peminjaman buku perpustakaan, survei pelanggan, dan perancangan teka-teki logika.</p>
  <details>
  <summary><h3>A. Pemodelan jaringan sosial dan komunikasi (surel/pesan)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan aturan pengiriman pesan antar-pengguna menggunakan predikat biner $K(x, y)$ dan syarat $x \neq y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan dan menguji 4 kalimat aturan komunikasi pada kelompok kecil 3–4 orang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Setiap orang mengirim pesan ke minimal satu orang lain': $\forall x\,\exists y\,(x \neq y \land K(x, y))$.</li>
    <li>'Ada satu orang yang menerima pesan dari semua orang lain': $\exists y\,\forall x\,(x \neq y \to K(x, y))$.</li>
    <li>Mengevaluasi keempat kalimat pada satu daftar catatan pesan konkret.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam graf komunikasi berarah, $K(x, y)$ tidak otomatis simetris ($K(x, y)$ tidak menjamin $K(y, x)$) dan umumnya tidak refleksif ($x \neq y$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel/daftar pasangan pengirim $\to$ penerima, lalu periksa klaim satu per satu dari kuantor paling luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grup {A, B, C} dengan pesan: A$\to$B, B$\to$C, C$\to$B. Uji $\exists y\,\forall x\,(x \neq y \to K(x, y))$: coba $y = B$. Untuk $x = A$, A$\to$B (B); untuk $x = C$, C$\to$B (B). Maka bernilai B (Budi menerima dari semua anggota lain!). Latihan: Pada data yang sama, apakah 'Ada satu orang yang mengirim pesan ke semua anggota lain' bernilai B?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori graf tingkat lanjut (derajat simpul/konektivitas).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8.B dan Bab 12 pada skenario nyata. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan $x = y$ sehingga menuntut setiap orang mengirim pesan ke dirinya sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan aturan perpustakaan (anggota dan buku)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan dua domain berbeda ($A$: anggota, $B$: buku) untuk membaca aturan pinjaman dan mencari pelanggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan aturan dua domain dan menegasikannya untuk merumuskan bukti pelanggaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Predikat $P(a, b)$: 'anggota $a$ pernah meminjam buku $b$'.</li>
    <li>Aturan: 'Tidak ada anggota yang meminjam seluruh buku' $\equiv \neg\exists a\,\forall b\, P(a, b) \equiv \forall a\,\exists b\,\neg P(a, b)$.</li>
    <li>Bukti pelanggaran: satu anggota $a_0$ yang meminjam semua buku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem dua domain $A$ dan $B$, urutan variabel pada predikat $P(a, b)$ harus dijaga konsisten (misal selalu anggota di kiri, buku di kanan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks baris = anggota ($A$) dan kolom = buku ($B$), lalu centang sel B untuk tiap pinjaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A = \{\text{Ani}, \text{Budi}\}$, $B = \{\text{Fisika}, \text{Kimia}, \text{Sejarah}\}$. Ani meminjam Fisika & Kimia; Budi meminjam Sejarah. Cek 'Setiap buku pernah dipinjam minimal satu anggota' ($\forall b\,\exists a\, P(a, b)$): kolom Fisika (Ani), Kimia (Ani), Sejarah (Budi) $\to$ B! Cek 'Ada satu anggota yang meminjam semua buku' ($\exists a\,\forall b\, P(a, b)$): tak ada baris penuh $\to$ S. Latihan: Jika Budi juga meminjam Fisika, apakah $\forall a\,\exists b\, P(a, b)$ dan $\exists b\,\forall a\, P(a, b)$ sama-sama B?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema basis data SQL.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3.D, Bab 4.D, Bab 5.D, dan Bab 6.D. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur baris dan kolom saat membaca $\forall b\,\exists a\, P(a, b)$.</p>
  </details>
  <details>
  <summary><h3>C. Survei preferensi dan aturan pemilihan menu</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kalimat 'ada menu yang disukai semua peserta' vs. 'setiap peserta punya menu favorit'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis hasil survei kecil untuk menyimpulkan klaim mana yang benar dan mana yang terbantahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun matriks preferensi 3 peserta $\times$ 3 menu.</li>
    <li>Menguji klaim $\forall p\,\exists m\, S(p, m)$ vs. $\exists m\,\forall p\, S(p, m)$.</li>
    <li>Menulis negasi atas klaim yang gagal lengkap dengan saksi/alasan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam perencanaan acara bersama, $\exists m\,\forall p\, S(p, m)$ (satu menu cocok untuk semua) jauh lebih kuat daripada $\forall p\,\exists m\, S(p, m)$ (tiap orang punya setidaknya satu pilihan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu kolom penuh centang terlebih dahulu untuk menguji $\exists m\,\forall p$; jika gagal, cari apakah tiap baris punya minimal satu centang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peserta {Rina, Tono, Wati}; menu {Soto, Bakso, Sate}. Rina suka Soto & Sate; Tono suka Bakso & Sate; Wati suka Soto & Bakso. Cek $\forall p\,\exists m\, S(p, m)$: B (tiap baris punya 2 centang). Cek $\exists m\,\forall p\, S(p, m)$: S (Soto kurang Tono, Bakso kurang Rina, Sate kurang Wati). Latihan: Tambah satu centang agar $\exists m\,\forall p\, S(p, m)$ menjadi B!</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika biner suka/tidak suka, bukan skor peringkat numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2.A–C pada keputusan sehari-hari. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena setiap peserta sudah memiliki minimal satu pilihan favorit, otomatis ada satu menu yang disukai semua peserta.</p>
  </details>
  <details>
  <summary><h3>D. Soal cerita syarat tiga lapis (siswa, tugas, tenggat)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tiga domain atau dua domain dengan syarat tambahan (nilai/status).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca syarat bertingkat dan memeriksa kapan seluruh kelas memenuhi aturan pengumpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun kalimat 'Untuk setiap siswa $s$ dan setiap tugas $t$, jika $t$ wajib maka $s$ mengumpulkan $t$ sebelum tenggat'.</li>
    <li>Rumus: $\forall s\,\forall t\,(W(t) \to K(s, t))$.</li>
    <li>Negasi (aturan dilanggar): $\exists s\,\exists t\,(W(t) \land \neg K(s, t))$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran atas aturan universal 'semua siswa mengerjakan semua tugas wajib' cukup dibuktikan oleh satu pasangan $(s_0, t_0)$ di mana $t_0$ wajib dan $s_0$ tidak mengumpulkannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji semua baris $(s, t)$ hanya pada tugas yang bertanda wajib ($W(t)=\text{B}$); abaikan tugas bonus ($W(t)=\text{S}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tugas 1 (wajib), Tugas 2 (bonus). Budi tidak mengumpulkan Tugas 2, tetapi semua siswa mengumpulkan Tugas 1. Apakah $\forall s\,\forall t\,(W(t) \to K(s, t))$ bernilai B? Ya, karena untuk $t = \text{Tugas 2}$, $W(t)$ bernilai S sehingga implikasi bernilai B! Latihan: Tentukan pasangan $(s_0, t_0)$ yang membuat aturan gagal jika Ani terlambat pada Tugas 1!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bobot nilai akademik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9.C dan Bab 11.E. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap siswa yang melewatkan tugas bonus melanggar aturan tugas wajib.</p>
  </details>
  <details>
  <summary><h3>E. Merancang soal cerita kuantor bersarang sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan minimal dua domain, satu pola $\forall\exists$, satu pola $\exists\forall$, dan satu negasi menjadi soal utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat satu kasus aturan terukur lengkap dengan matriks kecil dan kunci jawabannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan 2 domain masing-masing 2–3 elemen (misal tim & kota, dokter & klinik).</li>
    <li>Menyusun tepat 1 matriks kebenaran $3 \times 3$ yang memisahkan $\forall\exists$ (B) dari $\exists\forall$ (S).</li>
    <li>Menulis 1 pertanyaan negasi beserta jawaban alami dan simboliknya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita kuantor bersarang yang baik bersifat deterministik: setiap predikat dapat diuji secara tegas B atau S pada tiap sel matriks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan domain $\to$ isi matriks $3 \times 3$ $\to$ tulis 3 klaim (satu B, satu S, satu negasi) $\to$ lampirkan kunci verifikasi per baris/kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Domain dokter $D = \{\text{dr. A}, \text{dr. B}\}$, klinik $K = \{\text{K1}, \text{K2}\}$, $J(d, k)$: '$d$ bertugas di $k$'. Isi: A di K1, B di K2. Maka $\forall d\,\exists k\, J(d, k)$ = B (tiap baris punya B), $\exists k\,\forall d\, J(d, k)$ = S (tak ada kolom penuh B), dan negasi klaim kedua adalah $\forall k\,\exists d\,\neg J(d, k)$ (setiap klinik tidak dijaga oleh setidaknya satu dokter) = B. Latihan: Tambah satu entri pada jadwal agar $\exists k\,\forall d\, J(d, k)$ berubah menjadi B!</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan perancangan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan akhir sebelum kajian kasus jadwal kelas pada Bab 18. (Sumber: UH ICS 141, Section 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi matriks tanpa mengecek apakah kedua klaim $\forall\exists$ dan $\exists\forall$ benar-benar berbeda nilainya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jadwal kelas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep Buku 10—kuantor bersarang, perbedaan urutan $\forall\exists$ vs. $\exists\forall$, pembatas $\to$ dan $\land$, domain kosong, serta negasi untuk mencari bentrok—ke dalam satu kajian kasus nyata: audit aturan penjadwalan kelas, dosen, ruang, dan slot waktu.</p>
  <details>
  <summary><h3>A. Menetapkan domain dan predikat atomik jadwal kelas</h3></summary>
  <p><strong>Catatan:</strong> Memecah sistem jadwal menjadi empat domain tegas: dosen ($D$), mata kuliah ($M$), ruang ($R$), dan slot waktu ($T$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan predikat biner dan terner yang bersih untuk memodelkan satu tabel jadwal kuliah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain: $D$ (dosen), $M$ (kelas/mata kuliah), $R$ (ruang), $T$ (slot waktu).</li>
    <li>Predikat: $A(d, m)$ ('$d$ mengajar $m$'), $L(m, r)$ ('$m$ memakai ruang $r$'), $W(m, t)$ ('$m$ berlangsung pada slot $t$').</li>
    <li>Aturan batas: tidak mencampur dua arti dalam satu predikat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model jadwal yang baik merepresentasikan setiap jadwal sebagai kumpulan nilai kebenaran B/S atas predikat $A, L, W$ tanpa ambiguitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan domain terlebih dahulu $\to$ daftarkan predikat beserta arti eksak argumennya $\to$ petakan satu tabel jadwal mini (3 kelas) ke fakta B/S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal mini: $m_1$ (Logika, dr. Ani, R101, Sen-08), $m_2$ (Aljabar, dr. Budi, R102, Sen-08), $m_3$ (Kalkulus, dr. Ani, R101, Sen-10). Fakta benar: $A(\text{Ani}, m_1), A(\text{Ani}, m_3), L(m_1, \text{R101}), W(m_1, \text{Sen-08})$, dst. Latihan: Tuliskan 3 fakta predikat lengkap untuk $m_2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan logika untuk audit manual, bukan perangkat lunak solver SAT/CSP.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8.A dan Bab 17.D pada kasus terpadu. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu predikat $J(x, y)$ untuk dua arti berbeda (dosen-kelas dan kelas-ruang).</p>
  </details>
  <details>
  <summary><h3>B. Aturan anti-bentrok ruang dan anti-bentrok dosen</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan syarat wajib jadwal tanpa bentrok menggunakan kuantor universal ganda berimplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan aturan bebas bentrok ruang dan bebas bentrok dosen beserta bentuk negasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anti-bentrok ruang: $\forall m_1\,\forall m_2\,\forall r\,\forall t\,((m_1 \neq m_2 \land L(m_1, r) \land L(m_2, r) \land W(m_1, t)) \to \neg W(m_2, t))$.</li>
    <li>Anti-bentrok dosen: $\forall m_1\,\forall m_2\,\forall d\,\forall t\,((m_1 \neq m_2 \land A(d, m_1) \land A(d, m_2) \land W(m_1, t)) \to \neg W(m_2, t))$.</li>
    <li>Menegasikan keduanya untuk mendapatkan definisi 'terjadi bentrok!'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kelas berbeda $m_1 \neq m_2$ dikatakan bentrok ruang apabila menempati ruang $r$ yang sama pada slot waktu $t$ yang sama: $\exists m_1\,\exists m_2\,\exists r\,\exists t\,(m_1 \neq m_2 \land L(m_1, r) \land L(m_2, r) \land W(m_1, t) \land W(m_2, t))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit bentrok: cari pasangan kelas berbeda pada slot waktu $t$ yang sama, lalu cek apakah $r$ sama atau $d$ sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jadwal mini Subbab A, satu-satunya slot kembar adalah Sen-08 ($m_1$ dan $m_2$). Cek ruang: $m_1$ di R101, $m_2$ di R102 (berbeda $\to$ aman). Cek dosen: $m_1$ oleh dr. Ani, $m_2$ oleh dr. Budi (berbeda $\to$ aman). Latihan: Jika $m_3$ dipindah ke Sen-08 di R101, sebutkan dua aturan sekaligus yang langsung dilanggar!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi jarak antar-gedung atau kapasitas kursi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3.B, Bab 9.C, dan Bab 15.B. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan syarat $m_1 \neq m_2$ sehingga setiap kelas dianggap bentrok dengan dirinya sendiri!</p>
  </details>
  <details>
  <summary><h3>C. Aturan cakupan: setiap kelas punya dosen, ruang, dan waktu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pola $\forall m\,\exists r\, L(m, r)$ (setiap kelas kebagian ruang) dari $\exists r\,\forall m\, L(m, r)$ (semua kelas ditumpuk di satu ruang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan aturan kelengkapan jadwal tanpa salah menukar urutan kuantor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan ruang: $\forall m\,\exists r\, L(m, r)$.</li>
    <li>Kelengkapan dosen: $\forall m\,\exists d\, A(d, m)$.</li>
    <li>Kelengkapan waktu: $\forall m\,\exists t\, W(m, t)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas wajib memiliki minimal satu dosen, satu ruang, dan satu slot waktu — ketiga syarat merupakan pola $\forall\exists$ yang independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu baris kelas $m$ demi satu baris: apakah kolom dosen, ruang, dan waktu seluruhnya terisi?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan $\forall m\,\exists r\, L(m, r)$ (B pada jadwal mini: $m_1\to\text{R101}, m_2\to\text{R102}, m_3\to\text{R101}$) dengan $\exists r\,\forall m\, L(m, r)$ (S pada jadwal mini: tidak ada satu ruang yang menampung ketiga kelas sekaligus). Latihan: Apa arti $\forall t\,\exists m\, W(m, t)$ pada jadwal kampus?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai aturan inferensi formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2.A, Bab 5, dan Bab 6 secara langsung. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\exists t\,\forall m\, W(m, t)$ saat bermaksud mengatakan 'setiap kelas memiliki jadwal waktu'.</p>
  </details>
  <details>
  <summary><h3>D. Aturan batas beban dan kondisi ruang kosong</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan syarat keunikan 'tepat satu ruang' dan kebenaran hampa saat slot waktu tertentu kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat 'satu kelas hanya menempati tepat satu ruang' dan mengecek aturan pada ruang tak terpakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tepat satu ruang: $\forall m\,\exists! r\, L(m, r)$ (minimal satu dan paling banyak satu).</li>
    <li>Aturan ruang kosong: jika ruang R103 tidak digunakan oleh kelas mana pun ($L(m, \text{R103}) = \text{S}$ untuk semua $m$), maka aturan 'semua kelas di R103 memiliki proyektor' bernilai B secara hampa.</li>
    <li>Menghubungkan dengan Bab 11 (domain kosong).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan ruang tiap kelas ditulis $\forall m\,\exists r\,(L(m, r) \land \forall r'\,(L(m, r') \to r' = r))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit dua tahap: (1) pastikan tidak ada kelas tanpa ruang, (2) pastikan tidak ada kelas yang terdaftar di dua ruang sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jadwal mini, ruang R103 tidak ada kelasnya. Uji klaim 'Setiap kelas yang dijadwalkan di R103 wajib diajarkan oleh dr. Budi': $\forall m\,(L(m, \text{R103}) \to A(\text{Budi}, m))$. Karena anteseden $L(m, \text{R103})$ selalu S untuk $m_1, m_2, m_3$, maka implikasi bernilai B secara hampa! Latihan: Tuliskan negasi dari $\forall m\,\forall r_1\,\forall r_2\,((L(m, r_1) \land L(m, r_2)) \to r_1 = r_2)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketepatan model logika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4.E dan Bab 11.A. (Sumber: Rosen 2019, Ch. 1.4–1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap klaim tentang ruang kosong otomatis bernilai S padahal secara logika bernilai B secara hampa.</p>
  </details>
  <details>
  <summary><h3>E. Audit pelanggaran jadwal menggunakan negasi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alur kerja admin akademik: ubah tiap aturan $\forall$ menjadi pencarian saksi $\exists$ pelanggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu draf jadwal bermasalah dengan menuliskan tepat saksi pelanggaran dari hasil negasi aturan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar aturan: kelengkapan ($\forall m\,\exists r$), anti-bentrok ruang ($\forall\to$), anti-bentrok dosen ($\forall\to$).</li>
    <li>Saksi pelanggaran kelengkapan: $m_0$ tanpa ruang ($\exists m\,\forall r\,\neg L$).</li>
    <li>Saksi pelanggaran bentrok: pasangan $(m_1, m_2, r_0, t_0)$ atau $(m_1, m_2, d_0, t_0)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu draf jadwal dinyatakan sah (bebas pelanggaran) jika dan hanya jika seluruh negasi aturan bernilai S pada jadwal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh aturan menjadi daftar kueri 'cari saksi pelanggaran'; jika satu saja saksi ditemukan, laporkan saksi tersebut secara tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal bermasalah: $m_1$ (dr. Ani, R101, Sen-08), $m_2$ (dr. Ani, R102, Sen-08). Kueri pelanggaran anti-bentrok dosen menemukan saksi $(m_1, m_2, \text{dr. Ani}, \text{Sen-08})$ sehingga jadwal ditolak. Perbaikan minimal: pindahkan $m_2$ ke Sen-10 atau ganti dosen $m_2$. Latihan: Jika $m_2$ dipindah ke Sen-10 di R101, apakah masih muncul saksi bentrok baru?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun algoritma penjadwalan otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 7, Bab 15, dan Bab 16.D dalam simulasi audit nyata. (Sumber: Rosen 2019, Ch. 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'jadwal bermasalah' secara umum tanpa menyebut tupel saksi pelanggaran yang pasti.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup Buku 10 dan jembatan ke Buku 11–13</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh penguasaan kuantor bersarang dan negasinya sebelum masuk aturan inferensi berkuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kesiapan diri atas 18 bab Buku 10 dan mengetahui batas menuju Buku 11–13 serta Calculus Buku 03.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek mandiri 1: dapat membedakan $\forall x\,\exists y$ dari $\exists y\,\forall x$ dan memberi model pembeda 2 elemen.</li>
    <li>Cek mandiri 2: dapat menegasi 2–3 kuantor berturut, menjaga urutan variabel, dan mengubah $\to$ menjadi $\land$ tanpa membalik pembatas domain.</li>
    <li>Cek mandiri 3: siap melangkah ke Buku 11–12 serta aturan inferensi berkuantor di Buku 13; penerapan limit $\varepsilon$-$\delta$ berada di cabang Calculus Buku 03.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan Buku 10 tuntas bila pembaca dapat mengaudit empat pola ($\forall\forall, \forall\exists, \exists\forall, \exists\exists$) beserta negasinya secara konsisten pada domain bilangan maupun studi kasus jadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan uji diagnostik singkat: (1) nilai $\forall x\,\exists y\,(x + y = 0)$ vs. $\exists y\,\forall x\,(x + y = 0)$ di $\mathbb{Z}$, (2) negasikan $\forall x > 0\,\exists y > 0\,(y < x)$, (3) tentukan nilai $\forall x \in \emptyset\,\exists y \in \emptyset\, P(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh jawaban diagnostik: (1) $\forall\exists$ = B ($y = -x$), $\exists\forall$ = S (tak ada $y_0$ tunggal yang memenuhi semua $x$); (2) negasi = $\exists x > 0\,\forall y > 0\,(y \ge x)$; (3) nilai = B (kuantor luar $\forall$ atas domain kosong). Latihan: Susun satu kalimat dua variabel buatan sendiri, tulis rumusnya, negasikan, lalu buktikan salah satu dari keduanya!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 10; aturan inferensi berkuantor (UI, UG, EI, EG) dimulai di <em>Buku 13</em> dan penerapan limit $\varepsilon$-$\delta$ di cabang <em>Calculus Buku 03</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 10; merangkum Bab 1–17 serta membuka jalan menuju Buku 13. (Sumber: Rosen 2019, Ch. 1.5; UH ICS 141; Piñeiro, Lecture 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke aturan inferensi Buku 13 saat masih ragu membedakan $\forall\exists$ dan $\exists\forall$ atau masih meninggalkan tanda $\to$ di dalam negasi.</p>
  </details>
</details>

