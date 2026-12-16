<h1>Kuantor Universal dan Eksistensial</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas kuantor universal ($\forall$), kuantor eksistensial ($\exists$), kuantor keunikan ($\exists!$), cakupan dan pengikatan variabel tunggal, ketergantungan pada domain ($\emptyset$, singleton, hingga, tak hingga), strategi bukti serta contoh penyangkal/saksi, dasar negasi kuantor tunggal, kuantor terbatas pada himpunan, keterkaitan dengan himpunan kebenaran, dan kajian kasus sistem aturan perpustakaan. Dasar predikat dan variabel bebas tanpa kuantor dibahas di <em>Buku 08</em>; kuantor bersarang beserta negasi sistematis kalimat berkuantor majemuk diserahkan ke <em>Buku 10</em>; terjemahan bahasa alami kompleks menjadi milik <em>Buku 11</em>; aturan inferensi proposisional dan predikat masing-masing berada di <em>Buku 12</em> dan <em>Buku 13</em>.</p>

<details>
<summary><h2>Bab 1: Gagasan Dasar Kuantor dan Pengikatan Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara mengubah kalimat terbuka bervariabel dari Buku 08 menjadi pernyataan tertutup bernilai benar atau salah menggunakan kuantor universal dan eksistensial.</p>

  <details>
  <summary><h3>A. Dari kalimat terbuka ke pernyataan berkuantor</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kebutuhan mekanisme kuantifikasi ketika domain terlalu besar untuk didata satu per satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kalimat terbuka $P(x)$ yang belum bernilai kebenaran dari pernyataan berkuantor yang sudah dapat dinilai benar atau salah.</p>
  <h4>Poin bahasan</h4>
  <p>Review singkat kalimat terbuka $x + 2 = 5$; dua cara menutup variabel bebas (substitusi konstanta vs kuantifikasi); motivasi kuantifikasi pada domain tak hingga $\mathbb{Z}$ dan $\mathbb{R}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat terbuka $P(x)$ memuat variabel bebas $x$; kuantifikasi mengikat $x$ dengan operator $\forall$ (untuk setiap) atau $\exists$ (ada setidaknya satu). Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi variabel bebas pada $P(x)$ dan domain $D$. 2) Tentukan apakah Anda mengklaim $P(x)$ berlaku bagi seluruh $x \in D$ atau cukup satu $x \in D$. 3) Tambahkan kuantor yang sesuai di depan $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P(x)$: "$x^2 \ge 0$" pada $D = \mathbb{R}$ belum berupa proposisi; setelah diberi kuantor $\forall x \in \mathbb{R},\; x^2 \ge 0$, ia menjadi pernyataan bernilai benar. Latihan: Ubah kalimat terbuka $Q(n)$: "$n$ habis dibagi $3$" pada $D = \{2, 4, 6, 8\}$ menjadi satu pernyataan eksistensial lalu tentukan nilainya. Kunci: $\exists n \in D,\; Q(n)$; bernilai benar karena $n = 6$ habis dibagi $3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas transisi kalimat terbuka satu variabel ke pernyataan berkuantor tunggal; konstruksi predikat dan domain umum sudah dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan variabel bebas pada Buku 08 dan menjadi pintu masuk ke sintaksis formal $\forall$ pada Bab 2 serta $\exists$ pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $P(x)$ sudah otomatis berarti $\forall x\, P(x)$ tanpa menuliskan kuantor secara eksplisit.</p>

  </details>

  <details>
  <summary><h3>B. Cakupan (scope) kuantor dan pengikatan variabel</h3></summary>

  <p><strong>Catatan:</strong> Menentukan batas pengaruh sebuah kuantor dalam ekspresi majemuk agar tidak terjadi salah tafsir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan cakupan (*scope*) kuantor serta membedakan variabel terikat dan variabel bebas dalam rumus berkuantor.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan tanda kurung untuk cakupan kuantor; perbandingan $\forall x (P(x) \to Q(x))$ versus $(\forall x\, P(x)) \to Q(x)$; kemunculan variabel terikat dan bebas pada rumus yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $\forall x\, \varphi$, rumus $\varphi$ disebut cakupan kuantor; setiap kemunculan $x$ di dalam $\varphi$ terikat (*bound*), sedangkan kemunculan di luar $\varphi$ bebas (*free*). Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari kuantor paling kiri. 2) Jika diikuti tanda kurung, cakupannya adalah seluruh isi di dalam pasangan kurung tersebut. 3) Jika tanpa kurung, cakupannya hanya predikat atomik terdekat. 4) Tandai setiap variabel di dalam cakupan yang namanya sama dengan variabel kuantor sebagai terikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $(\forall x\, (x > 0)) \to (x = 2)$, kemunculan $x$ di kiri terikat oleh $\forall x$, sedangkan $x$ di kanan bersifat bebas. Latihan: Tentukan variabel bebas dan cakupan pada $\exists y\, (y + x = 7) \land P(y)$. Kunci: Cakupan $\exists y$ hanya $(y + x = 7)$; $y$ pertama terikat, sedangkan $x$ dan $y$ pada $P(y)$ bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup cakupan kuantor tunggal tak bersarang; kasus pengikatan bertumpuk dengan kuantor bersarang diserahkan ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk aturan presedensi operator pada Bab 1.C dan menghindari kekeliruan pengikatan pada Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda kurung sehingga $(\forall x\, P(x)) \land Q(x)$ salah dibaca sebagai $\forall x\, (P(x) \land Q(x))$.</p>

  </details>

  <details>
  <summary><h3>C. Presedensi kuantor terhadap perangkai logika</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan urutan baca standar antara $\forall, \exists$ dan perangkai $\neg, \land, \lor, \to, \leftrightarrow$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan tanda kurung yang tepat sesuai aturan presedensi baku saat membaca rumus tanpa kurung penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki presedensi: $\forall, \exists$ lebih tinggi daripada $\neg, \land, \lor, \to, \leftrightarrow$; alasan mengapa $\forall x\, P(x) \lor Q(x)$ bermakna $(\forall x\, P(x)) \lor Q(x)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi Rosen (2019), Bab 1.4: kuantor $\forall$ dan $\exists$ memiliki presedensi tertinggi di antara seluruh operator logika proposisional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ikat setiap kuantor ke atom/subrumus bertanda kurung tepat di kanannya terlebih dahulu. 2) Evaluasi $\neg$. 3) Evaluasi $\land$ lalu $\lor$. 4) Evaluasi $\to$ lalu $\leftrightarrow$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x\, P(x) \to Q(x)$ tanpa kurung dibaca $(\forall x\, P(x)) \to Q(x)$, bukan $\forall x\, (P(x) \to Q(x))$. Latihan: Beri tanda kurung lengkap pada $\exists x\, A(x) \land \neg B(x)$. Kunci: $(\exists x\, A(x)) \land (\neg B(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi alternatif dari sistem pembuktian lain secara mendalam selain catatan ringkas di sumber rujukan.</p>
  <h4>Keterkaitan</h4>
  <p>Berlandaskan hierarki operator proposisional (Buku 03–04) dan langsung dipakai saat membaca pernyataan majemuk di Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca $\forall x\, P(x) \to Q(x)$ sebagai kalimat kondisional berkuantor penuh padahal tanpa kurung cakupannya berhenti di $P(x)$.</p>

  </details>

  <details>
  <summary><h3>D. Penggantian nama variabel terikat (alpha-equivalence)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa huruf variabel terikat hanyalah penampung sementara (*dummy variable*).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti nama variabel terikat secara aman tanpa mengubah makna logis suatu pernyataan berkuantor.</p>
  <h4>Poin bahasan</h4>
  <p>Analogi variabel indeks pada notasi sigma $\sum_{i=1}^n i = \sum_{k=1}^n k$; syarat variabel pengganti harus *fresh* (tidak muncul bebas di dalam cakupan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pernyataan $\forall x\, P(x)$ dan $\forall y\, P(y)$ bersifat ekuivalen alfa jika $y$ tidak muncul bebas dalam $P(x)$. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh variabel bebas dalam cakupan kuantor. 2) Pilih huruf baru $y$ yang tidak ada di daftar tersebut. 3) Ganti huruf variabel kuantor dan semua kemunculan terikatnya dengan $y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\exists x\, (x + 4 = 9)$ ekuivalen dengan $\exists t\, (t + 4 = 9)$, tetapi $\exists x\, (x > y)$ TIDAK ekuivalen dengan $\exists y\, (y > y)$ karena $y$ tertangkap (*variable capture*). Latihan: Ganti variabel terikat pada $\forall x\, (x + z = 10)$ dengan nama lain yang aman. Kunci: $\forall w\, (w + z = 10)$ (aman karena $w \ne z$).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas substitusi aman pada tingkat kuantor tunggal; substitusi istilah kompleks pada bukti formal diserahkan ke Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani analogi notasi matematika SMA/kuliah dan mencegah kesalahan penangkapan variabel pada Bab 9 &amp; 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $x$ dengan huruf yang sudah menjadi variabel bebas di dalam cakupan sehingga mengubah arti rumus secara total.</p>

  </details>

  <details>
  <summary><h3>E. Kalimat tertutup versus ekspresi campuran</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kalimat (*sentence*) yang siap dinilai kebenarannya dari rumus terbuka yang masih menunggu nilai parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan suatu ekspresi predikat berkuantor sebagai kalimat tertutup atau rumus terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kalimat (*sentence*): nol variabel bebas; perbandingan contoh aritmetika dan keanggotaan himpunan; efek satu variabel bebas tersisa pada nilai kebenaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu rumus $\varphi$ disebut kalimat tertutup (*closed formula* / *sentence*) jika himpunan variabel bebasnya $FV(\varphi) = \emptyset$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar semua variabel yang muncul dalam $\varphi$. 2) Hapus variabel yang berada dalam cakupan kuantor yang sesuai. 3) Jika sisanya $\emptyset$, maka $\varphi$ kalimat tertutup; jika tidak, ia rumus terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall n\, (n^2 \ge n)$ adalah kalimat tertutup; $\forall n\, (n^2 \ge k)$ adalah rumus terbuka karena $k$ bebas. Latihan: Tentukan apakah $\exists x\, (x = y) \land \forall y\, (y \ge 0)$ tertutup atau terbuka. Kunci: Terbuka, karena $y$ pada $(x = y)$ tidak berada dalam cakupan $\forall y$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengenalan sintaksis dasar; penentuan model formal penuh $M \models \varphi$ dibahas singkat pada Bab 4 dan diperdalam di cabang Teori Model.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup fondasi Bab 1 sebelum masuk ke semantik detail $\forall$ pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberadaan satu simbol kuantor di awal baris otomatis membuat seluruh rumus menjadi kalimat tertutup.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kuantor Universal (∀): Sintaksis dan Pembacaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara khusus makna, cara baca baku, ekuivalensi konjungsi hingga, serta struktur kondisional pada kuantor universal.</p>

  <details>
  <summary><h3>A. Arti dan lambang kuantor universal</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan simbol $\forall$ dan berbagai ungkapan bahasa Indonesia yang tepat untuk membacanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan membaca pernyataan $\forall x\, P(x)$ dengan tepat dalam konteks matematika maupun bahasa baku.</p>
  <h4>Poin bahasan</h4>
  <p>Asal-usul tipografi huruf A terbalik (Gentzen); padanan bacaan: 'untuk setiap', 'untuk semua', 'bagi sembarang', 'setiap'; perbedaan nuansa dengan 'rata-rata' atau 'umumnya'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\forall x \in D,\; P(x)$ bernilai benar tepat ketika $P(a)$ bernilai benar untuk setiap elemen $a \in D$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali subjek himpunan/domain $D$. 2) Rumuskan sifat $P(x)$ dalam bentuk kalimat tunggal. 3) Baca dari kiri ke kanan sebagai 'untuk setiap $x$ anggota $D$, berlaku $P(x)$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall n \in \mathbb{N},\; 2n$ genap dibaca 'untuk setiap bilangan asli $n$, $2n$ adalah bilangan genap'. Latihan: Tuliskan simbolik 'setiap bilangan bulat yang lebih dari $5$ bernilai positif' dengan domain $\mathbb{Z}$. Kunci: $\forall x \in \mathbb{Z},\; (x > 5 \to x > 0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan pembacaan satu kuantor universal; kalimat berkuantor ganda seperti 'setiap orang menyukai seseorang' diserahkan ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1 dan berpasangan langsung dengan kuantor eksistensial pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan kata 'umumnya' atau 'hampir semua' sebagai $\forall$, padahal $\forall$ tidak menoleransi satu pengecualian pun.</p>

  </details>

  <details>
  <summary><h3>B. Kuantor universal sebagai konjungsi pada domain hingga</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan logika predikat dengan logika proposisional melalui ekspansi konjungsi berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan $\forall x \in D,\; P(x)$ menjadi konjungsi eksplisit saat $D$ berhingga dan mengevaluasi nilainya.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi $P(d_1) \land P(d_2) \land \dots \land P(d_n)$; alasan mengapa satu komponen salah langsung menggugurkan seluruh konjungsi; batas metode ini pada domain tak hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $D = \{d_1, d_2, \dots, d_n\}$, maka $\forall x \in D,\; P(x) \equiv \bigwedge_{i=1}^{n} P(d_i)$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh elemen $D = \{d_1, \dots, d_n\}$. 2) Evaluasi nilai kebenaran $P(d_i)$ satu per satu. 3) Konjungsi bernilai benar hanya jika semua hasil bernilai benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $D = \{1, 2, 3\}$ dan $P(x)$: "$x^2 < 10$", ekspansinya adalah $(1 < 10) \land (4 < 10) \land (9 < 10) \equiv \top \land \top \land \top = \top$. Latihan: Uji $\forall x \in \{2, 3, 5, 9\},\; x$ prima. Kunci: $P(2) \land P(3) \land P(5) \land P(9) \equiv \top \land \top \land \top \land \bot = \bot$.</p>
  <h4>Batas Cakupan</h4>
  <p>Ekspansi eksplisit hanya sah bila $D$ berhingga; untuk domain tak hingga seperti $\mathbb{R}$, pembaca diarahkan ke Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan konjungsi dari Buku 03 dengan konsep semantik universal pada Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguraikan $\forall x \in \mathbb{N},\; P(x)$ dengan mendaftar semua bilangan asli padahal tidak akan pernah berakhir.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk standar 'Setiap A adalah B' (implikasi universal)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa frasa 'semua A adalah B' wajib ditulis memakai implikasi $\to$, bukan konjungsi $\land$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat universal bersyarat ke bentuk $\forall x\, (A(x) \to B(x))$ dan menjelaskan kegagalan bentuk konjungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $\forall x\, (A(x) \to B(x))$ dengan $\forall x\, (A(x) \land B(x))$; contoh absurd saat memakai $\land$ ('setiap benda di dunia adalah A dan B'); peran hipotesis $A(x)$ sebagai penyaring.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan kategorik universal A ('Semua $A$ adalah $B$') diformalkan sebagai $\forall x \in D,\; (A(x) \to B(x))$. Sumber: Hammack (2018), Bab 2.8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan domain luas $D$. 2) Pisahkan subjek syarat sebagai anteseden $A(x)$ dan sifat sebagai konsekuen $B(x)$. 3) Hubungkan dengan $\to$ di dalam cakupan $\forall x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di $D = \mathbb{Z}$, 'setiap kelipatan $4$ adalah genap' ditulis $\forall x \in \mathbb{Z},\; (4 \mid x \to 2 \mid x)$, bukan $\forall x \in \mathbb{Z},\; (4 \mid x \land 2 \mid x)$ (yang salah karena $x=3$ bukan kelipatan $4$). Latihan: Formalisasi 'setiap bilangan prima lebih besar dari $2$ adalah ganjil' pada $\mathbb{N}$. Kunci: $\forall p \in \mathbb{N},\; ((p \text{ prima} \land p > 2) \to p \text{ ganjil})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerjemahan ragam kalimat bahasa alami yang rumit dan ambigu dibahas lengkap di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai tabel kebenaran implikasi (Buku 04) dan berpasangan dengan bentuk $\exists x\, (A(x) \land B(x))$ di Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\land$ untuk kalimat 'setiap $A$ adalah $B$', sehingga secara tidak sengaja mengklaim seluruh objek di domain adalah $A$.</p>

  </details>

  <details>
  <summary><h3>D. Kebenaran hampa (vacuous truth) pada implikasi universal</h3></summary>

  <p><strong>Catatan:</strong> Memahami kasus khusus ketika anteseden $A(x)$ selalu salah untuk seluruh elemen domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $\forall x \in D,\; (A(x) \to B(x))$ saat tidak ada satu pun $x$ yang memenuhi $A(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai implikasi $\bot \to q \equiv \top$; makna 'tidak ada contoh penyangkal'; contoh klasik 'semua bilangan bulat yang sekaligus genap dan ganjil lebih besar dari $100$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\{x \in D \mid A(x)\} = \emptyset$, maka $\forall x \in D,\; (A(x) \to B(x))$ bernilai benar secara hampa (*vacuously true*). Sumber: Hammack (2018), Bab 2.8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek himpunan $S_A = \{x \in D \mid A(x)\}$. 2) Jika $S_A = \emptyset$, maka tidak mungkin ada $x$ dengan $A(x) = \top$ dan $B(x) = \bot$. 3) Simpulkan pernyataan universal bernilai benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \mathbb{R}$, $\forall x \in \mathbb{R},\; (x^2 < 0 \to x = 99)$ bernilai benar secara hampa karena tidak ada bilangan real dengan $x^2 < 0$. Latihan: Tentukan nilai $\forall n \in \{2, 4, 6\},\; (n \text{ ganjil} \to n > 100)$. Kunci: Benar secara hampa karena tak ada anggota domain yang ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kebenaran hampa dari implikasi universal; kasus domain benar-benar kosong $D = \emptyset$ diuraikan terpisah di Bab 4.B.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman implikasi universal di Bab 2.C dan menjadi prasyarat membuktikan penyertaan himpunan kosong $\emptyset \subseteq B$ di cabang Teori Himpunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pernyataan bernilai salah hanya karena syarat $A(x)$ tidak pernah terpenuhi.</p>

  </details>

  <details>
  <summary><h3>E. Distribusi kuantor universal terhadap konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan sifat aljabar dasar antara $\forall$ dan $\land$ sekaligus memperingatkan ketakberlakuan terhadap $\lor$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan ekuivalensi $\forall x\, (P(x) \land Q(x)) \equiv (\forall x\, P(x)) \land (\forall x\, Q(x))$ dan menyangkal versi disjungsinya.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti intuitif lewat ekspansi konjungsi hingga; contoh penyangkal untuk $\forall x\, (P(x) \lor Q(x))$ versus $(\forall x\, P(x)) \lor (\forall x\, Q(x))$ menggunakan bilangan genap/ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu berlaku $\forall x\, (P(x) \land Q(x)) \equiv (\forall x\, P(x)) \land (\forall x\, Q(x))$; secara umum $(\forall x\, P(x)) \lor (\forall x\, Q(x)) \Rightarrow \forall x\, (P(x) \lor Q(x))$ tetapi kebalikannya gagal. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk memecah $\forall x\, (P(x) \land Q(x))$, distribusikan $\forall x$ ke kedua suku dengan tanda $\land$. 2) Jangan pernah memecah $\forall x\, (P(x) \lor Q(x))$ menjadi dua klaim universal terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}$, $\forall n\, (n \text{ genap} \lor n \text{ ganjil})$ benar, tetapi $(\forall n\, n \text{ genap}) \lor (\forall n\, n \text{ ganjil})$ salah ($\bot \lor \bot = \bot$). Latihan: Tentukan apakah $\forall x \in \mathbb{Z},\; (x > 0 \lor x \le 0)$ ekuivalen dengan $(\forall x\, x > 0) \lor (\forall x\, x \le 0)$. Kunci: Tidak; ruas kiri benar, ruas kanan salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas hukum distribusi untuk satu kuantor universal; dualnya untuk $\exists$ dibahas di Bab 3.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke pembuktian ekuivalensi rumus predikat pada Buku 10 dan Buku 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendistribusikan $\forall$ secara sembarangan melintasi operator disjungsi $\lor$ atau implikasi $\to$.</p>

  </details>

  <details>
  <summary><h3>F. Mengapa kuantor universal tidak terdistribusi terhadap disjungsi</h3></summary>

  <p><strong>Catatan:</strong> Memperjelas asimetri distribusi kuantor universal atas disjungsi agar pembaca tidak menyamakan $\forall x\,(P(x)\lor Q(x))$ dengan $(\forall x\,P(x))\lor(\forall x\,Q(x))$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan implikasi satu arah dari disjungsi dua kalimat universal ke kuantor universal atas disjungsi, serta menyangkal kebalikannya dengan contoh penyangkal eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan makna kalimat $(\forall x\,P(x))\lor(\forall x\,Q(x))$ (semua elemen memenuhi sifat yang sama) dengan $\forall x\,(P(x)\lor Q(x))$ (setiap elemen memenuhi salah satu sifat, boleh berbeda antar-elemen); hubungan implikasi satu arah yang sah; konstruksi contoh penyangkal minimal beranggota dua pada bilangan bulat; ringkasan matriks distribusi kuantor universal terhadap $\land$ versus $\lor$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi <em>Implikasi Satu Arah</em>: $(\forall x\,P(x))\lor(\forall x\,Q(x)) \models \forall x\,(P(x)\lor Q(x))$; ekspresi <em>Non-ekuivalensi</em>: $\forall x\,(P(x)\lor Q(x)) \not\models (\forall x\,P(x))\lor(\forall x\,Q(x))$; notasi domain hingga $D = \{a, b\}$ untuk menguji nilai kebenaran kedua rumus secara langsung. Sumber: Rosen (2019), Bab 1.4; Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kebenaran kedua bentuk pada domain hingga: (1) Hitung himpunan kebenaran $T_P = \{x \in D \mid P(x)\}$ dan $T_Q = \{x \in D \mid Q(x)\}$; (2) $\forall x\,(P(x)\lor Q(x))$ benar jika dan hanya jika $T_P \cup T_Q = D$; (3) $(\forall x\,P(x))\lor(\forall x\,Q(x))$ benar jika dan hanya jika $T_P = D$ atau $T_Q = D$; (4) Bandingkan: syarat (3) selalu menjamin syarat (2), tetapi syarat (2) dapat terpenuhi tanpa (3) saat keduanya himpunan bagian sejati yang saling melengkapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada domain $D = \{1, 2\}$, definisikan $P(x)$: '$x$ genap' dan $Q(x)$: '$x$ ganjil'. Diperoleh $T_P = \{2\}$ dan $T_Q = \{1\}$. Maka $T_P \cup T_Q = \{1, 2\} = D$ sehingga $\forall x\,(P(x)\lor Q(x))$ bernilai <em>Benar</em>. Sebaliknya, $T_P \ne D$ dan $T_Q \ne D$, sehingga $(\forall x\,P(x))\lor(\forall x\,Q(x))$ bernilai <em>Salah</em>. Pada contoh kedua $D = \mathbb{Z}$, setiap bilangan bulat positif, nol, atau negatif, tetapi tidak benar bahwa semua bilangan bulat nonnegatif atau semua bilangan bulat negatif. Latihan: tentukan nilai kebenaran kedua rumus pada $D = \{2, 3, 5, 7\}$ untuk $P(x)$: '$x$ genap' dan $Q(x)$: '$x$ ganjil'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada satu variabel terikat dan konektif disjungsi biner; distribusi kuantor bersarang (mis. $\forall x\,\exists y$) dibahas di <strong>Buku 10</strong>, sedangkan derivasi formal dalam sistem deduksi alami dibahas di <strong>Buku 13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapkan Subbab 2.E (distribusi $\forall$ atas $\land$) dan berpasangan langsung dengan Subbab 3.F (non-distribusi $\exists$ atas $\land$), serta mempersiapkan Bab 15 tentang himpunan kebenaran predikat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebar $\forall x$ ke dalam disjungsi seperti hukum distributif perkalian atas penjumlahan; menganggap pernyataan 'semua bilangan bulat genap atau ganjil' sama dengan 'semua bilangan bulat genap, atau semua bilangan bulat ganjil'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kuantor Eksistensial (∃): Sintaksis dan Pembacaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas secara lengkap kuantor eksistensial $\exists$, ekspansi disjungsi hingga, struktur 'Ada A yang B', serta varian kuantor keunikan $\exists!$.</p>

  <details>
  <summary><h3>A. Arti dan lambang kuantor eksistensial</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan simbol $\exists$ dan padanan bahasa Indonesianya yang akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan membaca pernyataan $\exists x \in D,\; P(x)$ tanpa salah mengartikannya sebagai 'hanya satu'.</p>
  <h4>Poin bahasan</h4>
  <p>Asal-usul huruf E terbalik (Peano/Gentzen); bacaan 'ada', 'terdapat', 'setidaknya satu', 'beberapa'; penegasan bahwa 'ada' berarti $\ge 1$ (boleh dua, sepuluh, atau semua).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\exists x \in D,\; P(x)$ bernilai benar tepat ketika terdapat paling sedikit satu elemen $c \in D$ sehingga $P(c)$ benar. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan domain $D$. 2) Nyatakan syarat $P(x)$. 3) Baca sebagai 'terdapat setidaknya satu $x \in D$ sedemikian sehingga $P(x)$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\exists x \in \mathbb{R},\; x^2 = 9$ bernilai benar karena $x = 3$ (dan juga $x = -3$) memenuhinya; keberadaan dua solusi tidak menggugurkan $\exists$. Latihan: Tentukan nilai $\exists n \in \mathbb{Z},\; 2n = 7$. Kunci: Salah, karena tidak ada bilangan bulat $n$ dengan $2n = 7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian eksistensi non-konstruktif lanjutan seperti argumen kardinalitas Cantor; hal tersebut ada di buku Pembuktian Matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 2.A untuk melengkapi pasangan kuantor dasar logika predikat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\exists x\, P(x)$ salah bila ternyata ada lebih dari satu elemen yang memenuhi $P(x)$.</p>

  </details>

  <details>
  <summary><h3>B. Kuantor eksistensial sebagai disjungsi pada domain hingga</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan dualitas antara $\exists$ dan operator disjungsi $\lor$ saat domain berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan $\exists x \in D,\; P(x)$ menjadi disjungsi eksplisit dan mengevaluasi nilainya.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi $P(d_1) \lor P(d_2) \lor \dots \lor P(d_n)$; cukup satu nilai benar untuk membuat seluruh disjungsi benar; perbandingan simetri dengan konjungsi pada Bab 2.B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain hingga $D = \{d_1, \dots, d_n\}$, berlaku $\exists x \in D,\; P(x) \equiv \bigvee_{i=1}^{n} P(d_i)$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan seluruh anggota $D$. 2) Substitusi satu per satu ke $P(x)$. 3) Hentikan segera jika satu nilai benar ditemukan (nilai pernyataan = $\top$); bernilai $\bot$ hanya bila seluruhnya salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{4, 6, 8, 9\}$, $\exists x \in D,\; x$ prima adalah $P(4) \lor P(6) \lor P(8) \lor P(9) \equiv \bot \lor \bot \lor \bot \lor \bot = \bot$. Latihan: Ekspansi dan evaluasi $\exists x \in \{-1, 0, 2\},\; x^3 = x$. Kunci: $(-1 = -1) \lor (0 = 0) \lor (8 = 2) \equiv \top \lor \top \lor \bot = \top$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada domain berhingga; evaluasi pada domain tak hingga menggunakan strategi saksi di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan disjungsi (Buku 03) dengan dualitas kuantor yang akan digunakan pada Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah menemukan satu elemen yang salah lalu menyimpulkan $\exists x\, P(x)$ salah.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk standar 'Ada A yang B' (konjungsi eksistensial)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa pernyataan eksistensial bersyarat wajib memakai $\land$, bukan implikasi $\to$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan kalimat 'beberapa $A$ adalah $B$' ke $\exists x\, (A(x) \land B(x))$ dan menghindari jebakan implikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan kegagalan $\exists x\, (A(x) \to B(x))$ (cukup satu objek bukan-$A$ agar implikasi menjadi benar secara hampa); contoh konkret dengan himpunan bilangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan kategorik partikular I ('Beberapa/Ada $A$ yang $B$') diformalkan sebagai $\exists x \in D,\; (A(x) \land B(x))$. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi domain $D$. 2) Tuliskan kedua syarat yang harus dipenuhi oleh objek yang sama sebagai $A(x)$ dan $B(x)$. 3) Gabungkan dengan $\land$ di bawah $\exists x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \mathbb{N}$, 'ada bilangan prima yang genap' ditulis $\exists p \in \mathbb{N},\; (p \text{ prima} \land p \text{ genap})$, benar dengan saksi $p = 2$. Jika ditulis $\exists p\, (p \text{ prima} \to p \text{ genap})$, maka $p = 9$ (bukan prima) sudah membuatnya benar secara keliru! Latihan: Tulis simbolik 'ada bilangan bulat negatif yang kuadratnya $25$'. Kunci: $\exists x \in \mathbb{Z},\; (x < 0 \land x^2 = 25)$ (saksi $x = -5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk satu kuantor; pola penerjemahan paragraf panjang diserahkan ke Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Berkontras langsung dengan Bab 2.C agar pembaca menguasai pasangan emas $\forall\to$ dan $\exists\land$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\exists x\, (A(x) \to B(x))$ untuk kalimat 'ada $A$ yang $B$', yang nilainya sangat mudah menjadi benar secara tak sengaja.</p>

  </details>

  <details>
  <summary><h3>D. Kuantor keunikan (∃!)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perluasan kuantor eksistensial untuk menyatakan keberadaan tepat satu objek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca, menilai, dan memformalkan pernyataan $\exists! x\, P(x)$ ke bentuk $\exists$ dan $\forall$ biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi dua syarat: eksistensi ($\ge 1$) dan ketunggalan ($\le 1$); notasi $\exists! x$ atau $\exists_1 x$; contoh persamaan linear vs kuadrat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\exists! x \in D,\; P(x) \equiv (\exists x \in D,\; P(x)) \land (\forall y, z \in D,\; (P(y) \land P(z) \to y = z))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buktikan atau cari satu saksi $c \in D$ dengan $P(c)$ benar. 2) Asumsikan $P(y)$ dan $P(z)$ benar lalu periksa apakah harus $y = z$. 3) Jika kedua tahap lulus, maka $\exists! x\, P(x)$ benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, $\exists! x\, (x^2 = 9)$ salah karena $3 \ne -3$, tetapi $\exists! x \in \mathbb{R},\; (x > 0 \land x^2 = 9)$ benar (satu-satunya saksi $x = 3$). Latihan: Uji kebenaran $\exists! n \in \mathbb{N},\; (n \text{ prima} \land n \text{ genap})$. Kunci: Benar, karena hanya $n = 2$ yang memenuhi kedua syarat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ekspansi $\forall y, z$ hanya diberikan sebagai definisi standar; manipulasi kuantor bersarang di dalamnya dibahas lebih lanjut di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kosakata kuantor eksistensial pada Bab 3.A dan langsung dipakai dalam definisi invers unik pada aljabar.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan ketunggalan tanpa menunjukkan eksistensi (contoh: $\exists! x \in \mathbb{R},\; x^2 = -1$ salah karena tidak ada saksi).</p>

  </details>

  <details>
  <summary><h3>E. Distribusi kuantor eksistensial terhadap disjungsi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan dualitas sifat aljabar antara $\exists$ dan $\lor$ serta ketakberlakuan penuh pada $\land$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $\exists x\, (P(x) \lor Q(x)) \equiv (\exists x\, P(x)) \lor (\exists x\, Q(x))$ dan membedakannya dari kasus konjungsi.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti intuitif lewat ekspansi disjungsi hingga; contoh penyangkal $\exists x\, (P(x) \land Q(x))$ vs $(\exists x\, P(x)) \land (\exists x\, Q(x))$ dengan bilangan genap dan ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu berlaku $\exists x\, (P(x) \lor Q(x)) \equiv (\exists x\, P(x)) \lor (\exists x\, Q(x))$; sebaliknya, $\exists x\, (P(x) \land Q(x)) \Rightarrow (\exists x\, P(x)) \land (\exists x\, Q(x))$ tidak dapat dibalik secara umum. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Anda boleh memisahkan $\exists x$ melintasi $\lor$. 2) Jangan pisahkan $\exists x$ melintasi $\land$ menjadi dua klaim eksistensial terpisah tanpa verifikasi saksi yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}$, $(\exists x\, x \text{ genap}) \land (\exists x\, x \text{ ganjil})$ benar ($x=2$ dan $x=3$), namun $\exists x\, (x \text{ genap} \land x \text{ ganjil})$ salah! Latihan: Uji kesetaraan $\exists n \in \mathbb{N},\; (n^2 = 4 \lor n^2 = 9)$ dengan $(\exists n\, n^2 = 4) \lor (\exists n\, n^2 = 9)$. Kunci: Keduanya benar dan ekuivalen.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat distribusi satu variabel; bentuk pra-prenex dan normalisasi kuantor majemuk dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Berkontras simetris dengan Bab 2.E dan menutup paket dasar kuantor eksistensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua saksi berbeda ($a$ untuk $P$ dan $b$ untuk $Q$) cukup untuk membuktikan $\exists x\, (P(x) \land Q(x))$.</p>

  </details>

  <details>
  <summary><h3>F. Mengapa kuantor eksistensial tidak terdistribusi terhadap konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan sifat dual dari Subbab 2.F agar pembaca tidak menyamakan $\exists x\,(P(x)\land Q(x))$ dengan $(\exists x\,P(x))\land(\exists x\,Q(x))$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan klaim keberadaan satu saksi bersama dari klaim dua saksi yang boleh terpisah, membuktikan implikasi satu arah yang sah, dan membangun contoh penyangkal untuk kebalikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan semantis 'ada satu objek yang sekaligus memenuhi $P$ dan $Q$' dengan 'ada objek yang memenuhi $P$ dan ada objek (mungkin berbeda) yang memenuhi $Q$'; bukti implikasi satu arah menggunakan saksi tunggal; konstruksi contoh penyangkal beranggota dua pada bilangan bulat; ringkasan matriks distribusi kuantor eksistensial terhadap $\lor$ versus $\land$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi <em>Implikasi Satu Arah</em>: $\exists x\,(P(x)\land Q(x)) \models (\exists x\,P(x))\land(\exists x\,Q(x))$; ekspresi <em>Non-ekuivalensi</em>: $(\exists x\,P(x))\land(\exists x\,Q(x)) \not\models \exists x\,(P(x)\land Q(x))$; pembedaan nama variabel terikat $(\exists x\,P(x))\land(\exists y\,Q(y))$ untuk memperjelas bahwa kedua saksi tidak wajib sama. Sumber: Rosen (2019), Bab 1.4; Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kebenaran melalui himpunan kebenaran pada domain $D$: (1) Bentuk $T_P = \{x \in D \mid P(x)\}$ dan $T_Q = \{x \in D \mid Q(x)\}$; (2) $\exists x\,(P(x)\land Q(x))$ benar jika dan hanya jika $T_P \cap T_Q \ne \emptyset$; (3) $(\exists x\,P(x))\land(\exists x\,Q(x))$ benar jika dan hanya jika $T_P \ne \emptyset$ dan $T_Q \ne \emptyset$; (4) Apabila $T_P \cap T_Q \ne \emptyset$, keduanya pasti tak kosong, tetapi dua himpunan tak kosong dapat saling lepas ($T_P \cap T_Q = \emptyset$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: pada domain $D = \{1, 2, 3, 4\}$, misalkan $P(x)$: '$x$ habis dibagi $2$' dan $Q(x)$: '$x$ habis dibagi $3$'. Diperoleh $T_P = \{2, 4\}$ dan $T_Q = \{3\}$. Maka $T_P \ne \emptyset$ dan $T_Q \ne \emptyset$, sehingga $(\exists x\,P(x))\land(\exists x\,Q(x))$ bernilai <em>Benar</em>. Namun $T_P \cap T_Q = \emptyset$, sehingga $\exists x\,(P(x)\land Q(x))$ bernilai <em>Salah</em> (saksi pertama untuk kelipatan $6$ baru muncul jika $D$ diperluas hingga memuat $6$). Latihan: pada $D = \{1, 2, 3, 4, 5\}$, tentukan nilai kebenaran kedua rumus untuk $P(x)$: '$x$ genap' dan $Q(x)$: '$x$ prima'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penarikan simpulan formal dengan aturan <em>Existential Instantiation</em> dan <em>Existential Generalization</em> (dibahas di <strong>Buku 13</strong>) maupun penggabungan kuantor bersarang (dibahas di <strong>Buku 10</strong>).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.E (distribusi $\exists$ atas $\lor$), berpasangan dual dengan Subbab 2.F, dan langsung memperlihatkan mengapa penggantian nama variabel (<em>variable renaming</em>) pada Bab 1 penting saat memisahkan cakupan kuantor.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu saksi $x$ yang berbeda untuk dua klaim dalam konjungsi yang masih berada di dalam satu cakupan $\exists x$; menyimpulkan bahwa bila ada bilangan prima genap dan ada bilangan prima ganjil maka ada bilangan yang sekaligus prima, genap, dan ganjil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pengaruh Domain Pembicaraan pada Nilai Kebenaran Kuantor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa nilai kebenaran pernyataan berkuantor sangat bergantung pada pilihan semesta pembicaraan (domain $D$), termasuk domain kosong, hingga, dan tak hingga.</p>

  <details>
  <summary><h3>A. Ketergantungan nilai kebenaran pada domain</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa satu rumus sintaktis yang sama dapat berubah dari benar menjadi salah hanya dengan mengganti domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rumus berkuantor yang sama pada dua atau tiga domain berbeda ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh rumus $x^2 = 2$, $2x = 1$, $x^2 > 0$, dan $x \ge 0$ pada berbagai semesta bilangan; pentingnya menuliskan domain secara eksplisit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(D, I)$ yang menafsirkan domain dan predikat disebut struktur atau model; nilai kebenaran $\varphi$ ditulis $M \models \varphi$. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 26.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca ulang domain $D$ yang ditetapkan. 2) Cari kandidat elemen hanya dari dalam $D$ (dilarang meminjam dari luar $D$). 3) Uji syarat kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\exists x\, (x^2 = 2)$ bernilai salah pada $D = \mathbb{Q}$, tetapi benar pada $D = \mathbb{R}$ (saksi $\sqrt{2}$). Latihan: Evaluasi $\forall x,\; (x^2 \ge x)$ pada $D = \mathbb{Z}$ dan pada $D = \mathbb{R}$. Kunci: Benar pada $\mathbb{Z}$; salah pada $\mathbb{R}$ (penyangkal $x = 0{,}5$ karena $0{,}25 < 0{,}5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan konsep ketergantungan domain secara operasional; metateori kelengkapan semantik diserahkan ke cabang Logika Formal Lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan konsep domain dari Buku 08 ke dalam konteks kuantor Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan contoh penyangkal atau saksi yang sebenarnya bukan anggota domain yang sedang dibahas.</p>

  </details>

  <details>
  <summary><h3>B. Perilaku kuantor pada domain kosong (∅)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kasus batas ketika himpunan semesta $D = \emptyset$ tidak memiliki satu pun anggota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai kebenaran $\forall x \in \emptyset,\; P(x)$ dan $\exists x \in \emptyset,\; P(x)$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi himpunan kosong: konjungsi kosong bernilai $\top$, disjungsi kosong bernilai $\bot$; catatan bahwa logika orde pertama klasik sering mensyaratkan $D \ne \emptyset$ sedangkan matematika diskrit mengizinkan $D = \emptyset$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain kosong $D = \emptyset$: $\forall x \in \emptyset,\; P(x) \equiv \top$ (benar hampa) dan $\exists x \in \emptyset,\; P(x) \equiv \bot$ (salah karena tak ada saksi). Sumber: Huth &amp; Ryan (2004), Bab 2.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah $D = \emptyset$. 2) Jika ya, tetapkan setiap pernyataan $\forall x \in \emptyset,\; P(x)$ bernilai benar dan setiap $\exists x \in \emptyset,\; P(x)$ bernilai salah, apa pun isi $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x \in \emptyset,\; (x \ne x)$ bernilai benar secara hampa, sementara $\exists x \in \emptyset,\; (x = x)$ bernilai salah. Latihan: Tentukan nilai $\forall x \in S,\; (x > 10)$ bila $S = \{n \in \mathbb{N} \mid n^2 = 3\}$. Kunci: Karena $S = \emptyset$, pernyataan bernilai benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan semantik domain kosong; konsekuensi pada aturan inferensi $\forall E \to \exists I$ dibahas di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kebenaran hampa dari Bab 2.D pada level semesta pembicaraan penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka $\forall x \in D,\; P(x) \to \exists x \in D,\; P(x)$ selalu valid bahkan saat domainnya kosong.</p>

  </details>

  <details>
  <summary><h3>C. Domain berhingga satu elemen (singleton)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan fenomena unik saat domain $D = \{a\}$ hanya berisi tepat satu unsur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa pada domain singleton, kuantor universal dan eksistensial memiliki nilai kebenaran yang identik.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi $\forall x \in \{a\},\; P(x) \equiv P(a) \equiv \exists x \in \{a\},\; P(x)$; aplikasi pada pemeriksaan kondisi batas dalam pengujian algoritma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|D| = 1$ dengan $D = \{a\}$, maka $\forall x \in D,\; P(x) \equiv \exists x \in D,\; P(x) \equiv P(a)$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kardinalitas $|D| = 1$. 2) Ganti variabel terikat dengan satu-satunya elemen $a$. 3) Evaluasi $P(a)$ sekali saja untuk kedua kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{0\}$, baik $\forall x\, (x = x^2)$ maupun $\exists x\, (x = x^2)$ sama-sama bernilai benar karena $0 = 0^2$. Latihan: Pada $D = \{7\}$, evaluasi $\forall x\, (x \text{ genap})$ dan $\exists x\, (x \text{ genap})$. Kunci: Keduanya bernilai salah karena $7$ ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekadar membahas sifat domain singleton; tidak membahas konstruksi aljabar struktur 1-elemen.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 2.B dan Bab 3.B pada kasus khusus $n = 1$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pernyataan universal dan eksistensial selalu berbeda arti pada setiap ukuran domain.</p>

  </details>

  <details>
  <summary><h3>D. Domain tak hingga: bilangan asli, bulat, rasional, dan real</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perbedaan cakupan himpunan bilangan standar yang paling sering dipakai sebagai domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih contoh saksi atau penyangkal sesuai inklusi $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R}$.</p>
  <h4>Poin bahasan</h4>
  <p>Efek perluasan domain: klaim $\exists$ menjadi lebih mudah benar (atau tetap benar), sedangkan klaim $\forall$ menjadi lebih mudah salah (atau tetap salah); tabel komparatif 4 kalimat uji.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $D_1 \subseteq D_2$, maka $(\forall x \in D_2,\; P(x)) \to (\forall x \in D_1,\; P(x))$ dan $(\exists x \in D_1,\; P(x)) \to (\exists x \in D_2,\; P(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambarkan rantai inklusi $D_1 \subseteq D_2$. 2) Saat domain diperbesar, cek apakah muncul elemen baru yang menjadi penyangkal $\forall$ atau saksi $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x,\; (x > 0 \to x \ge 1)$ benar pada $\mathbb{Z}$, tetapi salah pada $\mathbb{Q}$ (penyangkal $x = 1/2$). Latihan: Jika $\exists x \in \mathbb{Z},\; x^3 = -8$ benar, apa nilainya pada $\mathbb{R}$ dan pada $\mathbb{N}$? Kunci: Benar pada $\mathbb{R}$ (monotonisitas $\exists$), salah pada $\mathbb{N}$ (karena $-2 \notin \mathbb{N}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kelengkapan topologi $\mathbb{R}$ maupun aritmetika bilangan kompleks $\mathbb{C}$ secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan himpunan bilangan dasar dengan aturan bukti pada Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pernyataan universal yang benar pada $\mathbb{N}$ otomatis tetap benar saat diperluas ke $\mathbb{Z}$ atau $\mathbb{R}$.</p>

  </details>

  <details>
  <summary><h3>E. Implikasi perubahan domain pada spesifikasi program</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan konsep domain kuantor pada kasus tipe data komputasi seperti `uint`, `int`, dan `float`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi bug spesifikasi akibat ketidakcocokan domain tipe data.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan asumsi matematika ideal $\mathbb{Z}$ vs bilangan bulat 8-bit tak bertanda ($0$–$255$); overflow pada `x + 1 > x`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tipe data tak bertanda $8$-bit $U_8 = \{0, 1, \dots, 255\}$, penjumlahan dihitung modulo $256$, sehingga $\forall x \in U_8,\; (x + 1 > x)$ gagal pada $x = 255$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi rentang nilai riil tipe data (batas minimum &amp; maksimum). 2) Uji nilai batas (*boundary value*) sebagai kandidat penyangkal. 3) Dokumentasikan prasyarat agar domain aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada `uint8`, $255 + 1 \equiv 0 < 255$, sehingga klaim universal `x + 1 > x` salah! Latihan: Uji apakah $\forall x \in \{0, \dots, 127\},\; 2x \le 255$ benar pada `uint8`. Kunci: Benar karena nilai maksimum $2 \cdot 127 = 254 \le 255$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis logika domain tipe data; tidak membahas arsitektur CPU maupun detail implementasi bahasa tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan logika kuantor dengan keamanan tipe data pada ilmu komputer dan dilanjutkan ke studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sifat aljabar bilangan bulat tak hingga selalu berlaku pada tipe data komputer berkapasitas terbatas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Membuktikan dan Menyangkal Pernyataan Universal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan asimetri kerja antara membuktikan kebenaran $\forall x \in D,\; P(x)$ dan menyangkalnya cukup dengan satu contoh penyangkal.</p>

  <details>
  <summary><h3>A. Strategi bukti universal: elemen sembarang</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan kerangka berpikir *pick an arbitrary element* untuk domain besar maupun tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai alasan mengapa memilih satu unsur sembarang (tanpa asumsi tambahan) sah membuktikan sifat untuk seluruh domain.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan unsur khusus (*specific*) vs unsur sembarang (*arbitrary*); pengenalan kalimat pembuka 'Ambil sembarang $x \in D$' dan penutup 'karena $x$ sembarang, maka $\forall x \in D,\; P(x)$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan $\forall x \in D,\; P(x)$, buktikan $P(c)$ dengan $c$ melambangkan anggota $D$ yang tidak dibatasi sifat tambahan apa pun selain keanggotaannya di $D$. Sumber: Hammack (2018), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis: 'Ambil sembarang $x \in D$'. 2) Gunakan hanya definisi $D$ untuk menurunkan $P(x)$. 3) Hindari mengganti $x$ dengan angka tertentu seperti $x = 2$. 4) Simpulkan berlaku untuk semua $x \in D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $\forall n \in \mathbb{Z},\; (2n + 1)^2$ ganjil. Ambil sembarang $n \in \mathbb{Z}$: $(2n+1)^2 = 4n^2 + 4n + 1 = 2(2n^2 + 2n) + 1$, yang jelas ganjil. Latihan: Buktikan $\forall x \in \mathbb{R},\; x^2 + 1 > 0$. Kunci: Untuk sembarang $x \in \mathbb{R}$, $x^2 \ge 0$, sehingga $x^2 + 1 \ge 1 > 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur argumen kuantor universal; teknik pembuktian formal lanjutan (induksi, kontradiksi, kontrapositif) dibahas di cabang 03. Pembuktian Matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan makna semantik Bab 2 ke metode verifikasi praktis dan kontras dengan Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap verifikasi pada 3 atau 5 contoh angka (mis. $n=1, 2, 3$) sudah cukup membuktikan pernyataan universal.</p>

  </details>

  <details>
  <summary><h3>B. Konsep contoh penyangkal (counterexample)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekuatan satu elemen tunggal untuk meruntuhkan pernyataan universal apa pun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan syarat sah contoh penyangkal dan membuktikan kesalahan $\forall x \in D,\; P(x)$ secara ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Asimetri pembuktian: jutaan contoh benar tidak cukup membuktikan $\forall$, sedangkan satu penyangkal langsung menjatuhkannya; syarat $c \in D$ dan $P(c) = \bot$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen $c$ adalah contoh penyangkal bagi $\forall x \in D,\; P(x)$ jika dan hanya jika $c \in D$ dan $\neg P(c)$ bernilai benar. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek syarat anggota domain: pastikan $c \in D$. 2) Evaluasi $P(c)$ secara eksplisit. 3) Tunjukkan bahwa hasil $P(c)$ salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim '$\forall n \in \mathbb{N},\; n^2 + n + 41$ prima' benar untuk $n = 0, 1, \dots, 39$, namun runtuh dengan penyangkal $n = 40$ karena $40^2 + 40 + 41 = 41^2$ (komposit). Latihan: Cari satu penyangkal untuk $\forall x \in \mathbb{R},\; (x^2 > x)$. Kunci: $x = 1$ (sebab $1^2 = 1 \not> 1$) atau $x = 0{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencari penyangkal otomatis (SMT solver/property-based testing) secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan makna negasi universal pada Bab 7 dan kontras dengan peran saksi pada Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih contoh penyangkal di luar domain $D$ (mis. memakai $x = -1$ untuk menyangkal klaim pada $\mathbb{N}$).</p>

  </details>

  <details>
  <summary><h3>C. Menyangkal implikasi universal ∀x (A(x) → B(x))</h3></summary>

  <p><strong>Catatan:</strong> Menentukan dua syarat yang wajib dipenuhi agar sebuah contoh penyangkal implikasi universal dinyatakan sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari $c \in D$ yang membuat $A(c)$ benar sekaligus $B(c)$ salah.</p>
  <h4>Poin bahasan</h4>
  <p>Mengingat tabel kebenaran implikasi: $p \to q$ hanya salah saat $p = \top$ dan $q = \bot$; contoh penyangkal tidak boleh sekadar membuat $A(c)$ salah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh penyangkal bagi $\forall x \in D,\; (A(x) \to B(x))$ adalah $c \in D$ yang memenuhi $A(c) \land \neg B(c)$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih $c \in D$ yang memenuhi hipotesis $A(c) = \top$. 2) Hitung dan pastikan kesimpulan $B(c) = \bot$. 3) Sajikan kedua fakta tersebut secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyangkal $\forall n \in \mathbb{Z},\; (n \text{ prima} \to n \text{ ganjil})$, ambil $n = 2$: $2$ adalah bilangan prima ($A(2) = \top$), tetapi $2$ tidak ganjil ($B(2) = \bot$). Latihan: Beri penyangkal sah untuk $\forall x \in \mathbb{R},\; (x^2 = 4 \to x = 2)$. Kunci: $x = -2$, sebab $(-2)^2 = 4$ (benar) namun $-2 \ne 2$ (salah).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori umum hukum negasi De Morgan untuk kuantor dibahas ringkas di Bab 7 dan dikupas lengkap di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai kembali bentuk implikasi universal Bab 2.C dan nilai hampa Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menawarkan $x = 3$ untuk menyangkal $\forall x,\; (x^2 = 4 \to x = 2)$ padahal $3^2 \ne 4$.</p>

  </details>

  <details>
  <summary><h3>D. Bukti dengan pemeriksaan kasus lengkap (exhaustion)</h3></summary>

  <p><strong>Catatan:</strong> Menangani pernyataan universal pada domain hingga kecil atau terpartisi menjadi beberapa kasus jelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $\forall x \in D,\; P(x)$ dengan memecahnya menjadi kasus-kasus yang saling melengkapi dan tuntas.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pembagian kasus (mis. bilangan bulat terbagi menjadi genap/ganjil, atau sisa bagi 3); verifikasi seluruh elemen tanpa satu pun yang terlewat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $D = D_1 \cup D_2 \cup \dots \cup D_k$, maka $\forall x \in D,\; P(x)$ benar tepat jika $\forall x \in D_i,\; P(x)$ benar untuk setiap $i = 1, \dots, k$. Sumber: Hammack (2018), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan gabungan seluruh kasus mencakup $100\%$ domain $D$. 2) Buktikan $P(x)$ pada masing-masing kasus secara terpisah. 3) Tutup dengan kesimpulan universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $\forall n \in \mathbb{Z},\; n^2 + n$ genap. Kasus 1: $n = 2k \implies n^2+n = 2(2k^2+k)$ genap. Kasus 2: $n = 2k+1 \implies n^2+n = (2k+1)(2k+2) = 2(2k+1)(k+1)$ genap. Latihan: Buktikan $\forall n \in \{1, 2, 3, 4\},\; n^2 \le 4n$. Kunci: $n=1: 1\le 4$; $n=2: 4\le 8$; $n=3: 9\le 12$; $n=4: 16\le 16$ (semua benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pembagian kasus ringan; formalisasi metode *proof by cases* menyeluruh berada di cabang 03.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ekspansi konjungsi hingga (Bab 2.B) ke domain tak hingga lewat partisi berhingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan celah kasus (mis. hanya menguji $x > 0$ dan $x < 0$ tetapi melupakan $x = 0$).</p>

  </details>

  <details>
  <summary><h3>E. Jebakan induksi naif dan generalisasi terburu-buru</h3></summary>

  <p><strong>Catatan:</strong> Melatih kewaspadaan terhadap pola angka awal yang ternyata patah pada bilangan yang lebih besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola bilangan yang tampak universal di beberapa suku pertama namun sebenarnya salah.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klasik polinomial Euler $n^2 + n + 41$, bilangan Fermat $F_n = 2^{2^n} + 1$ (gagal di $n=5$ oleh Euler: $641 \mid F_5$), serta klaim pembagian ruang lingkaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Generalisasi dari sampel berhingga $S \subsetneq D$ tidak sah sebagai bukti $\forall x \in D,\; P(x)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan berhenti pada pola numerik 3–5 suku awal. 2) Cari faktor aljabar atau nilai batas yang berpotensi mematahkan klaim. 3) Wajibkan bukti umum atau pengakuan bahwa klaim masih berupa konjektur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah bagian lingkaran dari $n$ titik adalah $1, 2, 4, 8, 16$ untuk $n = 1, 2, 3, 4, 5$, tetapi untuk $n = 6$ hasilnya $31$, bukan $32$! Latihan: Uji klaim $\forall n \in \mathbb{N},\; 2^n > n^2$ untuk $n = 1, 2, 3, 4, 5$. Kunci: Gagal di $n = 2$ ($4 \not> 4$), $n = 3$ ($8 \not> 9$), dan $n = 4$ ($16 \not> 16$), meski benar lagi mulai $n \ge 5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sejarah teori bilangan maupun pembuktian faktor $641 \mid F_5$ secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan alasan kuat mengapa Bab 5.A dan 5.B harus dipatuhi secara disiplin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut suatu pernyataan 'pasti benar untuk semua $n$' hanya karena tabel uji 1 sampai 10 semuanya cocok.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Membuktikan dan Menyangkal Pernyataan Eksistensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara membuktikan $\exists x \in D,\; P(x)$ lewat satu saksi nyata dan mengapa menyangkalnya menuntut bukti universal.</p>

  <details>
  <summary><h3>A. Strategi saksi (witness) pada bukti eksistensial</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa satu contoh sah sudah cukup untuk membuktikan kebenaran pernyataan eksistensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti konstruktif singkat untuk $\exists x \in D,\; P(x)$ dengan memverifikasi keanggotaan domain dan predikat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi saksi (*witness*); format bukti dua baris: tunjukkan $c \in D$, lalu hitung $P(c) = \top$; perbedaan cara menulis saksi vs penyangkal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan $\exists x \in D,\; P(x)$, cukup temukan satu $c \in D$ sehingga $P(c)$ bernilai benar. Sumber: Hammack (2018), Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih atau hitung kandidat $c$. 2) Tulis pembuktian bahwa $c \in D$. 3) Substitusikan $c$ ke $P(x)$ dan pastikan bernilai benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $\exists x \in \mathbb{Z},\; x^2 - 5x + 6 = 0$. Pilih saksi $x = 2$: jelas $2 \in \mathbb{Z}$ dan $2^2 - 5(2) + 6 = 4 - 10 + 6 = 0$. Latihan: Berikan satu saksi sah untuk $\exists n \in \mathbb{N},\; (n > 10 \land n \text{ kuadrat sempurna} \land n \text{ ganjil})$. Kunci: $n = 25$ ($25 > 10$, $25 = 5^2$, dan ganjil).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bukti eksistensial konstruktif dasar; pembuktian non-konstruktif dibahas singkat di subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Berkebalikan secara simetris dengan strategi penyangkal pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'ada $x$ yang memenuhi' tanpa menuliskan nilai konkret $c$ dan tanpa memeriksa $c \in D$.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan persamaan untuk mencari saksi</h3></summary>

  <p><strong>Catatan:</strong> Memakai aljabar dasar dan pembatasan domain untuk membangun saksi eksistensial secara sistematis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan saksi dari persamaan linear/kuadrat atau menyimpulkan tidak ada saksi di dalam domain.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik isolasi variabel; pemeriksaan apakah akar persamaan jatuh di dalam domain ($\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}$); kasus akar ganda/irrasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika himpunan solusi persamaan di $\mathbb{R}$ adalah $S$, maka klaim $\exists x \in D,\; P(x)$ benar tepat jika $S \cap D \ne \emptyset$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan persamaan untuk memperoleh seluruh kandidat akar. 2) Iris kandidat tersebut dengan domain $D$. 3) Bila irisan tak kosong, pilih salah satu sebagai saksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\exists x \in \mathbb{Z},\; 3x - 7 = 5$, selesaikan $3x = 12 \implies x = 4 \in \mathbb{Z}$ (benar). Sebaliknya, pada $\exists x \in \mathbb{Z},\; 3x - 7 = 4$, diperoleh $x = 11/3 \notin \mathbb{Z}$ (salah). Latihan: Uji $\exists x \in \mathbb{Q},\; 2x^2 - 1 = 0$. Kunci: Solusi $x = \pm 1/\sqrt{2} \notin \mathbb{Q}$, maka pernyataan salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan aljabar SMA dasar; tidak membahas metode numerik akar polinomial derajat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan ketergantungan domain Bab 4.D pada masalah eksistensi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\exists x \in \mathbb{Z},\; P(x)$ benar hanya karena persamaan punya akar real tanpa mengecek apakah akar tersebut bulat.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa menyangkal eksistensial sulit</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa tidak menemukan satu saksi bukanlah bukti bahwa saksi tidak ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $\exists x \in D,\; P(x)$ salah dengan membuktikan pernyataan universal $\forall x \in D,\; \neg P(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Kekeliruan argumen 'saya sudah mencoba $x = 1, 2, 3$ dan gagal, jadi tidak ada'; kebutuhan argumen paritas, ketidaksamaan, atau keterbagian untuk mencakup semua $x \in D$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyangkal $\exists x \in D,\; P(x)$ ekuivalen dengan membuktikan $\forall x \in D,\; \neg P(x)$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah target dari 'tunjukkan tak ada saksi' menjadi 'ambil sembarang $x \in D$, tunjukkan $P(x)$ salah'. 2) Gunakan sifat struktural $D$ (mis. $x^2 \ge 0$ di $\mathbb{R}$, atau modulo $2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyangkal $\exists n \in \mathbb{Z},\; 4n + 2 = 100$, buktikan untuk semua $n \in \mathbb{Z}$, $4n + 2 \equiv 2 \pmod 4$, sedangkan $100 \equiv 0 \pmod 4$, mustahil sama. Latihan: Buktikan $\exists x \in \mathbb{R},\; x^2 + 4 = 0$ salah. Kunci: Untuk sembarang $x \in \mathbb{R}$, $x^2 \ge 0$, sehingga $x^2 + 4 \ge 4 > 0 \ne 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyangkalan eksistensial langsung; teori formal negasi berkuantor dibahas di Bab 8 dan Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Membalik asimetri Bab 5: kini membuktikan $\exists$ mudah, menyangkalnya setara membuktikan $\forall$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu persamaan tidak memiliki solusi hanya karena gagal menebaknya dalam beberapa kali percobaan.</p>

  </details>

  <details>
  <summary><h3>D. Sekilas bukti eksistensi tak konstruktif</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan fakta bahwa keberadaan objek kadang dapat dijamin tanpa menyebutkan nilainya secara eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bukti konstruktif (menyebut saksi konkret) dari bukti tak konstruktif (menjamin ada tanpa menunjuk nilainya).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh sederhana prinsip sarang merpati (*pigeonhole*): di antara $13$ orang pasti ada dua yang lahir di bulan yang sama; contoh klasik bilangan irasional $a^b$ rasional ($\sqrt{2}^{\sqrt{2}}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti eksistensial tak konstruktif membuktikan $\exists x \in D,\; P(x)$ benar tanpa mengidentifikasi secara tunggal saksi $c$ tertentu. Sumber: Rosen (2019), Bab 1.8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi kemungkinan menjadi dua kasus atau bandingkan jumlah objek dengan jumlah wadah. 2) Tunjukkan bahwa di setiap skenario pasti ada setidaknya satu unsur yang memenuhi $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil $a = \sqrt{2}, b = \sqrt{2}$. Jika $\sqrt{2}^{\sqrt{2}}$ rasional, ia saksinya; jika irasional, maka $(\sqrt{2}^{\sqrt{2}})^{\sqrt{2}} = 2$ rasional, sehingga dalam kedua kasus pasti ada irasional $a, b$ dengan $a^b$ rasional. Latihan: Mengapa di antara $8$ hari kerja acak pasti ada dua hari yang jatuh pada nama hari yang sama? Kunci: Hanya ada $7$ nama hari, jadi menurut prinsip sarang merpati pasti ada pasangan yang sama (tak perlu tahu hari mana).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan konseptual satu contoh; penerapan lanjutan *pigeonhole* dan pembuktian tak konstruktif berada di Kombinatorika &amp; Pembuktian Matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sudut pandang bukti saksi pada Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak bukti eksistensi hanya karena tidak menyebutkan angka spesifik dari saksinya.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan asimetri bukti dan penyangkalan</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh tabel keputusan pembuktian dan penyangkalan untuk $\forall$ maupun $\exists$ dalam satu kerangka operasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi kerja (elemen sembarang vs saksi/penyangkal) secara tepat begitu melihat kuantor suatu klaim.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks $2 \times 2$: membuktikan $\forall$ (sembarang $x$), menyangkal $\forall$ (satu penyangkal), membuktikan $\exists$ (satu saksi), menyangkal $\exists$ (sembarang $x$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran $\forall$ dan kesalahan $\exists$ bersifat universal (butuh seluruh $D$); kesalahan $\forall$ dan kebenaran $\exists$ bersifat eksistensial (cukup satu $c \in D$). Sumber: Hammack (2018), Bab 9.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kuantor utama ($\forall$ atau $\exists$). 2) Identifikasi target (membuktikan atau menyangkal). 3) Pilih metode tunggal yang sesuai dari matriks $2 \times 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyangkal $\forall n \in \mathbb{N},\; 2^n > 100$ cukup $n = 1$; untuk menyangkal $\exists x \in \mathbb{R},\; |x| < 0$ wajib memakai argumen umum bahwa $|x| \ge 0$ untuk semua $x \in \mathbb{R}$. Latihan: Tentukan strategi paling hemat untuk (i) membuktikan $\exists x \in \mathbb{Z},\; x^3 = 64$, (ii) menyangkal $\forall x \in \mathbb{R},\; \sqrt{x^2} = x$. Kunci: (i) saksi $x = 4$; (ii) penyangkal $x = -3$ ($\sqrt{9} = 3 \ne -3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum Bab 5–6 sebelum memasuki hubungan negasi kuantor pada Bab 7–8.</p>
  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai jembatan evaluasi langsung menuju Bab 7 (negasi kuantor universal) dan Bab 8 (negasi kuantor eksistensial).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara strategi satu-contoh dengan strategi elemen-sembarang ketika berhadapan dengan tugas menyangkal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Dasar Negasi Kuantor Universal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan makna intuitif dan aturan dasar menegasikan satu pernyataan universal $\forall x\, P(x)$ menjadi eksistensial $\exists x\, \neg P(x)$, tanpa memasuki teori negasi kuantor bersarang milik Buku 10.</p>

  <details>
  <summary><h3>A. Mengapa lawan dari 'semua' adalah 'ada yang tidak'</h3></summary>

  <p><strong>Catatan:</strong> Mematahkan kesalahpahaman umum bahwa lawan dari 'semua $P$' adalah 'tidak ada $P$'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan negasi $\neg(\forall x\, P(x))$ dari lawan ekstrem $\forall x\, \neg P(x)$ (contrary).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kontradiksi (pasti berlawanan nilai) vs kontrari (bisa sama-sama salah); contoh 'semua lampu menyala' vs 'tidak semua lampu menyala' vs 'semua lampu mati'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pernyataan berlawanan ekstrem ($\forall x\, P(x)$ dan $\forall x\, \neg P(x)$) dapat sama-sama bernilai salah; negasi sejati dari $\forall x\, P(x)$ adalah $\exists x\, \neg P(x)$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti $\forall$ menjadi $\exists$. 2) Geser tanda $\neg$ ke dalam cakupan kuantor menjadi $\neg P(x)$. 3) Verifikasi dengan skenario sebagian benar dan sebagian salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kelas berisi 2 nilai 90 dan 1 nilai 50, maka 'semua siswa lulus' ($\forall$) salah dan 'semua siswa tidak lulus' ($\forall \neg$) juga salah; yang benar adalah negasi sejatinya: 'ada siswa yang tidak lulus' ($\exists \neg$). Latihan: Tulis negasi sejati dari 'semua mobil di parkir berwarna hitam'. Kunci: 'Ada setidaknya satu mobil di parkir yang tidak berwarna hitam'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas satu kuantor universal; negasi kalimat dengan dua atau lebih kuantor diserahkan sepenuhnya ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Berlandaskan aturan contoh penyangkal Bab 5.B dan berpasangan simetris dengan Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan 'semua $x$ memenuhi $P$' menjadi 'tidak ada $x$ yang memenuhi $P$'.</p>

  </details>

  <details>
  <summary><h3>B. Aturan dasar ¬(∀x P(x)) ≡ ∃x ¬P(x)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan hukum De Morgan versi kuantor universal pada domain hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara ringkas dan menerapkan ekuivalensi $\neg(\forall x \in D,\; P(x)) \equiv \exists x \in D,\; \neg P(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan langsung dari ekspansi konjungsi hingga $\neg(P(d_1) \land \dots \land P(d_n)) \equiv \neg P(d_1) \lor \dots \lor \neg P(d_n)$ memakai hukum De Morgan proposisional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap domain $D$ dan predikat $P$: $\neg(\forall x \in D,\; P(x)) \equiv \exists x \in D,\; \neg P(x)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari $\neg(\forall x \in D,\; P(x))$. 2) Balik kuantor $\forall \mapsto \exists$. 3) Negasikan predikat $P(x) \mapsto \neg P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari $\forall x \in \mathbb{R},\; x^2 > x$ adalah $\exists x \in \mathbb{R},\; x^2 \le x$ (benar dengan saksi $x = 0{,}5$). Latihan: Tulis negasi dari $\forall n \in \mathbb{N},\; n + 3 > 10$. Kunci: $\exists n \in \mathbb{N},\; n + 3 \le 10$ (benar, mis. $n = 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengulas penerapan pada predikat tunggal/sederhana; negasi rumus berkuantor bersarang berada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hukum De Morgan dari Buku 06 pada bentuk ekspansi Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda ketidaksamaan $>$ menjadi $<$ dan melupakan kemungkinan sama dengan ($\le$).</p>

  </details>

  <details>
  <summary><h3>C. Negasi dasar implikasi universal</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan aturan negasi implikasi proposisional dengan pernyataan 'Tidak semua A adalah B'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan $\forall x\, (A(x) \to B(x))$ menjadi $\exists x\, (A(x) \land \neg B(x))$.</p>
  <h4>Poin bahasan</h4>
  <p>Dua langkah aljabar: geser $\neg$ ke dalam $\forall \to \exists$, lalu pakai $\neg(p \to q) \equiv p \land \neg q$; kesesuaian dengan definisi contoh penyangkal Bab 5.C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\neg(\forall x \in D,\; (A(x) \to B(x))) \equiv \exists x \in D,\; (A(x) \land \neg B(x))$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah $\forall x$ menjadi $\exists x$. 2) Pertahankan anteseden $A(x)$. 3) Ubah $\to$ menjadi $\land$. 4) Negasikan konsekuen $B(x)$ menjadi $\neg B(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'semua bilangan prima ganjil' ($\forall p\, (p\text{ prima} \to p\text{ ganjil})$) adalah 'ada bilangan prima yang tidak ganjil' ($\exists p\, (p\text{ prima} \land \neg(p\text{ ganjil}))$), benar untuk $p = 2$. Latihan: Negasikan $\forall x \in \mathbb{Z},\; (6 \mid x \to 4 \mid x)$. Kunci: $\exists x \in \mathbb{Z},\; (6 \mid x \land 4 \nmid x)$ (benar, mis. $x = 6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu implikasi universal; rantai implikasi bersarang dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi secara aljabar metode penyangkalan implikasi pada Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil negasi sebagai $\exists x\, (A(x) \to \neg B(x))$ atau $\exists x\, (\neg A(x) \to \neg B(x))$.</p>

  </details>

  <details>
  <summary><h3>D. Negasi universal pada domain kosong</h3></summary>

  <p><strong>Catatan:</strong> Memastikan hukum $\neg(\forall x \in D,\; P(x)) \equiv \exists x \in D,\; \neg P(x)$ tetap konsisten saat $D = \emptyset$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek nilai kebenaran kedua ruas ekuivalensi negasi universal ketika $D = \emptyset$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada $D = \emptyset$: ruas kiri $\neg(\top) = \bot$; ruas kanan $\exists x \in \emptyset,\; \neg P(x) = \bot$; keduanya sama-sama salah!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas $\neg(\forall x \in \emptyset,\; P(x)) \equiv \exists x \in \emptyset,\; \neg P(x)$ tetap memegang nilai $\bot \equiv \bot$. Sumber: Huth &amp; Ryan (2004), Bab 2.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi $\forall x \in \emptyset,\; P(x) = \top$. 2) Ambil negasinya menjadi $\bot$. 3) Evaluasi $\exists x \in \emptyset,\; \neg P(x) = \bot$. 4) Bandingkan kedua nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $S = \{x \in \mathbb{R} \mid x^2 = -5\} = \emptyset$. Klaim $\forall x \in S,\; x > 0$ bernilai benar, sedangkan negasinya $\exists x \in S,\; x \le 0$ bernilai salah. Latihan: Tentukan nilai $\neg(\forall x \in \emptyset,\; x = 0)$. Kunci: Salah ($\bot$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa konsistensi pada domain kosong; tidak membahas logika bebas (*free logic*).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman kasus batas dari Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira terdapat pengecualian hukum De Morgan kuantor pada himpunan kosong.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mengubah ungkapan 'tidak semua' menjadi formal</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca menerjemahkan frasa negasi universal bahasa Indonesia ke simbol baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali variasi kalimat 'tidak setiap', 'bukan semua', dan 'gagal berlaku untuk semua' lalu menegasikannya dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar frasa setara: 'tidak semua $x$...', 'tak seluruh $x$...', 'ada pengecualian bagi...'; perbedaan peletakan kata 'tidak' di depan kalimat vs di depan predikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frasa 'tidak semua $A$ adalah $B$' selalu diterjemahkan $\exists x\, (A(x) \land \neg B(x))$, bukan $\forall x\, (A(x) \to \neg B(x))$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Temukan posisi kata negasi ('tidak'/'bukan'). 2) Jika berada sebelum kata 'semua'/'setiap', bungkus rumus dengan $\neg(\forall x\, \dots)$. 3) Terapkan aturan Bab 7.B atau 7.C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak setiap bilangan genap habis dibagi $4$' berarti $\exists n \in \mathbb{Z},\; (2 \mid n \land 4 \nmid n)$ (saksi $n = 6$). Latihan: Bedakan arti 'tidak semua siswa hadir' dan 'semua siswa tidak hadir'. Kunci: Pertama $\exists x\, (S(x) \land \neg H(x))$; kedua $\forall x\, (S(x) \to \neg H(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Cukup pada ungkapan dasar satu kuantor; analisis ragam bahasa alami lanjut ada di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 7 sebelum melangkah ke negasi eksistensial pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kalimat 'tidak semua orang setuju' dengan 'semua orang menolak'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Dasar Negasi Kuantor Eksistensial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menegasikan pernyataan eksistensial $\exists x\, P(x)$ menjadi pernyataan universal $\forall x\, \neg P(x)$ dan memeriksa batas penerapannya.</p>

  <details>
  <summary><h3>A. Aturan dasar ¬(∃x P(x)) ≡ ∀x ¬P(x)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk dual hukum De Morgan kuantor dari ekspansi disjungsi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai $\neg(\exists x \in D,\; P(x)) \equiv \forall x \in D,\; \neg P(x)$ dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan langsung: $\neg(P(d_1) \lor \dots \lor P(d_n)) \equiv \neg P(d_1) \land \dots \land \neg P(d_n)$; makna 'tidak ada satu pun yang memenuhi $P$' = 'semuanya gagal memenuhi $P$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap domain $D$ dan predikat $P$: $\neg(\exists x \in D,\; P(x)) \equiv \forall x \in D,\; \neg P(x)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari $\neg(\exists x \in D,\; P(x))$. 2) Balik kuantor $\exists \mapsto \forall$. 3) Negasikan predikat $P(x) \mapsto \neg P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari $\exists x \in \mathbb{R},\; x^2 = -1$ adalah $\forall x \in \mathbb{R},\; x^2 \ne -1$ (benar). Latihan: Negasikan $\exists n \in \mathbb{Z},\; n^2 = 5$. Kunci: $\forall n \in \mathbb{Z},\; n^2 \ne 5$ (benar, sebab $\sqrt{5} \notin \mathbb{Z}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satu kuantor eksistensial; negasi majemuk bersarang berada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan pasangan dual dari Bab 7.B dan melandasi teknik penyangkalan eksistensial pada Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan $\exists x\, P(x)$ menjadi $\exists x\, \neg P(x)$ (salah, keduanya sering sama-sama benar!).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa 'ada yang tidak' bukan lawan dari 'ada'</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan jebakan klasik bahwa $\exists x\, P(x)$ dan $\exists x\, \neg P(x)$ bersifat saling bertentangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh domain di mana $\exists x\, P(x)$ dan $\exists x\, \neg P(x)$ keduanya benar bersamaan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan subkontrari (bisa sama-sama benar) vs kontradiksi; contoh pada $\mathbb{Z}$ untuk bilangan genap/ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan $\exists x\, P(x)$ dan $\exists x\, \neg P(x)$ tidak ekuivalen dengan negasi satu sama lain; pada domain berisi minimal dua tipe unsur, keduanya sama-sama benar. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 26.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari $a \in D$ dengan $P(a) = \top$. 2) Cari $b \in D$ dengan $P(b) = \bot$. 3) Simpulkan baik $\exists x\, P(x)$ maupun $\exists x\, \neg P(x)$ bernilai benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \mathbb{Z}$, 'ada bilangan bulat genap' benar ($x=2$) sekaligus 'ada bilangan bulat tidak genap' benar ($x=3$). Jadi yang satu bukan negasi yang lain. Latihan: Tentukan nilai $\exists x \in \{1, 2\},\; x > 1$ dan $\exists x \in \{1, 2\},\; x \le 1$. Kunci: Keduanya benar ($x=2$ dan $x=1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep subkontrari secara ringkas; tidak membahas seluruh diagram *Square of Opposition* Aristotelian.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan analisis kontrari pada Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika 'beberapa siswa suka matematika' benar, maka 'beberapa siswa tidak suka matematika' otomatis salah (atau sebaliknya).</p>

  </details>

  <details>
  <summary><h3>C. Negasi pernyataan 'Ada A yang B'</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan aturan negasi pada konjungsi eksistensial untuk mendapatkan bentuk universal implikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah $\neg(\exists x\, (A(x) \land B(x)))$ menjadi $\forall x\, (A(x) \to \neg B(x))$.</p>
  <h4>Poin bahasan</h4>
  <p>Dua langkah ekuivalensi: $\neg(\exists x\, (A(x) \land B(x))) \equiv \forall x\, \neg(A(x) \land B(x)) \equiv \forall x\, (\neg A(x) \lor \neg B(x)) \equiv \forall x\, (A(x) \to \neg B(x))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\neg(\exists x \in D,\; (A(x) \land B(x))) \equiv \forall x \in D,\; (A(x) \to \neg B(x))$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Balik $\exists x$ menjadi $\forall x$. 2) Ubah $A(x) \land B(x)$ menjadi $\neg A(x) \lor \neg B(x)$. 3) Tuliskan dalam bentuk kondisional setara $A(x) \to \neg B(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'ada bilangan prima genap yang lebih dari $2$' adalah 'setiap bilangan prima genap tidak lebih dari $2$'. Latihan: Negasikan 'ada bilangan bulat kelipatan $5$ yang berakhir dengan digit $3$'. Kunci: $\forall n \in \mathbb{Z},\; (5 \mid n \to \text{digit akhir}(n) \ne 3)$ (benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pola kategorik dasar; negasi rumus berlapis diserahkan ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus transformasi antara bentuk Bab 2.C dan Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil negasi sebagai $\forall x\, (\neg A(x) \land \neg B(x))$, yang berarti tidak ada objek $A$ sama sekali.</p>

  </details>

  <details>
  <summary><h3>D. Negasi kuantor keunikan (∃!)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana menegasikan klaim 'ada tepat satu' menjadi 'tidak ada, atau ada lebih dari satu'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kegagalan $\exists! x\, P(x)$ menjadi dua kasus yang saling lepas.</p>
  <h4>Poin bahasan</h4>
  <p>Pecah definisi $\exists! x\, P(x)$ (ada $\ge 1$ dan paling banyak $1$); negasinya: jumlah solusi $= 0$ atau jumlah solusi $\ge 2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\neg(\exists! x \in D,\; P(x)) \equiv (\forall x \in D,\; \neg P(x)) \lor (\exists y, z \in D,\; (y \ne z \land P(y) \land P(z)))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menyangkal $\exists! x\, P(x)$, pilih salah satu: buktikan tak ada saksi sama sekali, ATAU sajikan dua saksi berbeda $y \ne z$ yang keduanya memenuhi $P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$, $\exists! x\, (x^2 = 16)$ salah karena ada dua saksi berbeda ($y = 4, z = -4$). Sementara $\exists! x \in \mathbb{R},\; (x^2 = -16)$ salah karena nol saksi. Latihan: Tunjukkan mengapa $\exists! n \in \mathbb{N},\; (n < 3 \land n \text{ prima})$ benar atau salah. Kunci: Benar, hanya $n = 2$ yang memenuhi (tidak ada kasus 0 maupun $\ge 2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Memperluas definisi Bab 3.D; manipulasi lanjutan kuantor ganda di sisi kanan tidak diperdalam di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan kuantor keunikan dari Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira untuk menyangkal 'tepat satu solusi' harus selalu mencari dua solusi berbeda (padahal nol solusi juga menyangkalnya).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan negasi kuantor tunggal dan nilai kebenarannya</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh pasangan negasi tunggal ($\forall, \exists, \exists!$) beserta nilai kebenaran pada domain tak kosong maupun kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai kebenaran pernyataan dan negasinya tanpa keraguan tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel komparatif 4 pola: $\forall x\, P$, $\exists x\, P$, $\forall x\, (A\to B)$, $\exists x\, (A\land B)$ beserta bentuk negasi sejatinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum involusi negasi tetap berlaku: $\neg\neg(\forall x\, P(x)) \equiv \forall x\, P(x)$ dan $\neg\neg(\exists x\, P(x)) \equiv \exists x\, P(x)$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi pola pernyataan asal. 2) Ambil bentuk negasinya dari tabel ringkas. 3) Cek selalu bahwa pernyataan asal dan negasinya bernilai kebalikan ($\top$ vs $\bot$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\forall x \in \mathbb{Z},\; x^2 \ge 0$ benar, maka $\exists x \in \mathbb{Z},\; x^2 < 0$ pasti salah. Latihan: Tuliskan negasi dari $\exists x \in \mathbb{R},\; (x > 0 \land \ln x < 0)$ lalu tentukan nilainya. Kunci: Negasi $\forall x \in \mathbb{R},\; (x > 0 \to \ln x \ge 0)$; bernilai salah karena untuk $x = 1/e$, $\ln(1/e) = -1 < 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan batas akhir pembahasan negasi di Buku 09; seluruh topik negasi kuantor bersarang diserahkan ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7–8 ke Bab 9 (predikat dua tempat dengan satu parameter).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda pertidaksamaan tegas ($<$) menjadi tak tegas ($\ge$) saat menegasikan predikat numerik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kuantor pada Predikat Dua Tempat dengan Parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan satu kuantor pada predikat dua tempat $R(x, y)$ ketika salah satu argumennya diisi konstanta atau diperlakukan sebagai parameter tetap, tanpa masuk ke kuantor bersarang.</p>

  <details>
  <summary><h3>A. Membekukan satu argumen dengan konstanta</h3></summary>

  <p><strong>Catatan:</strong> Mengubah predikat dua tempat $R(x, y)$ menjadi predikat satu tempat lewat substitusi konstanta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan menilai $\forall x\, R(x, c)$ dan $\exists y\, R(c, y)$ pada relasi nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Arti konstanta $c$ pada argumen pertama vs argumen kedua; contoh relasi '$x$ membagi $y$' ($x \mid y$) dan '$x < y$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi konstanta $c \in D$ ke predikat biner $R(x, y)$ menghasilkan predikat uner $R_c(x) = R(x, c)$ atau $R^c(y) = R(c, y)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih posisi argumen yang dibekukan oleh konstanta $c$. 2) Ikat variabel yang tersisa dengan $\forall$ atau $\exists$. 3) Baca arti kalimat secara alami dari kiri ke kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \mathbb{Z}$ dan $R(x, y): x \mid y$, maka $\forall y\, R(1, y)$ berarti '$1$ membagi setiap bilangan bulat' (benar), sedangkan $\forall x\, R(x, 1)$ berarti 'setiap bilangan bulat membagi $1$' (salah, penyangkal $x = 2$). Latihan: Evaluasi $\exists x \in \mathbb{N},\; (x < 1)$ dan $\forall y \in \mathbb{N},\; (0 \le y)$ (dengan $\mathbb{N} = \{0, 1, 2, \dots\}$). Kunci: Keduanya benar ($x=0$ saksi pertama; $0 \le y$ berlaku untuk semua $y \in \mathbb{N}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membekukan satu argumen agar tersisa satu kuantor; pengikatan kedua argumen sekaligus dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan predikat dua tempat Buku 08 ke dalam mekanisme kuantor Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan argumen $R(c, x)$ dengan $R(x, c)$ pada relasi yang tidak simetris seperti '$<$' atau '$\mid$'.</p>

  </details>

  <details>
  <summary><h3>B. Parameter bebas pada pernyataan berkuantor</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan rumus seperti $\exists k \in \mathbb{Z},\; n = 2k$ di mana $n$ berperan sebagai parameter bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran parameter bebas $n$ dari variabel terikat $k$ saat mengevaluasi definisi matematika.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa $\exists k \in \mathbb{Z},\; n = 2k$ bernilai benar untuk $n = 8$ ($k=4$) dan salah untuk $n = 7$; sifat rumus terbuka satu variabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus $\exists k \in \mathbb{Z},\; (n = 2k)$ adalah predikat uner atas $n$ yang mendefinisikan sifat 'genap'. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan variabel terikat (setelah $\forall/\exists$) dan parameter bebas (tidak ada kuantornya). 2) Isi nilai konkret untuk parameter bebas. 3) Cari saksi atau lakukan verifikasi atas variabel terikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi predikat $D(n) \equiv \exists k \in \mathbb{Z},\; n = 3k$ pada $n = 12$ dan $n = 10$. Kunci: $D(12)$ benar (saksi $k = 4$), $D(10)$ salah (tak ada $k \in \mathbb{Z}$). Latihan: Nilai rumus $\forall x \in \mathbb{R},\; x^2 \ge c$ saat $c = -2$ dan $c = 1$. Kunci: Benar saat $c = -2$; salah saat $c = 1$ (penyangkal $x = 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggabungkan kuantor kedua pada parameter $n$; penulisan definisi tertutup penuh dengan $\forall n$ ada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk definisi keterbagian dan bilangan genap/ganjil di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap saksi $k$ harus selalu sama untuk semua nilai $n$ yang diuji.</p>

  </details>

  <details>
  <summary><h3>C. Kuantor diagonal pada predikat dua tempat R(x, x)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kondisi ketika kedua argumen predikat biner diisi variabel terikat yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai pernyataan refleksif $\forall x\, R(x, x)$ dan $\exists x\, R(x, x)$ pada berbagai relasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengikatan simultan kedua slot $x$ oleh satu kuantor; contoh relasi '$\le$', '$<$', '$\mid$', dan 'mengenal diri sendiri'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $\forall x \in D,\; R(x, x)$, satu kuantor tunggal mengikat kedua kemunculan $x$ secara bersamaan (sifat refleksivitas relasi). Sumber: Rosen (2019), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kedua slot memiliki nama variabel sama ($x$). 2) Substitusi setiap elemen $a \in D$ ke kedua slot sekaligus ($R(a, a)$). 3) Evaluasi sesuai kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{Z}$, $\forall x\, (x \le x)$ benar (refleksif), sedangkan $\forall x\, (x < x)$ salah (irrefleksif). Latihan: Pada $D = \mathbb{Z} \setminus \{0\}$, evaluasi $\forall x\, (x \mid x)$ dan $\exists x\, (x + x = x)$. Kunci: Pertama benar ($x \mid x$ berlaku bagi semua $x \ne 0$); kedua salah karena satu-satunya solusi $x + x = x$ adalah $x = 0$, sedangkan $0 \notin \mathbb{Z} \setminus \{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan bentuk diagonal satu kuantor; klasifikasi lengkap sifat relasi dibahas di cabang Relasi &amp; Fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep pengikatan ganda oleh satu kuantor tunggal (Bab 1.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\forall x\, R(x, x)$ mengizinkan pengisian dua elemen berbeda seperti $R(a, b)$.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan R(x, c) pada domain terbatas</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara membaca grafik/tabel relasi berhingga dengan mengunci satu baris atau satu kolom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $\forall x\, R(x, c)$ (seluruh kolom $c$) dan $\exists y\, R(c, y)$ (minimal satu sel di baris $c$) dari matriks relasi.</p>
  <h4>Poin bahasan</h4>
  <p>Interpretasi visual matriks biner $0/1$: $\forall$ menuntut seluruh entri $1$, $\exists$ menuntut minimal satu entri $1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan matriks relasi $M$ dengan baris $x$ dan kolom $y$, $\forall x\, R(x, c)$ benar tepat jika kolom $c$ berisi seluruhnya $1$, dan $\exists y\, R(c, y)$ benar tepat jika baris $c$ memuat minimal satu $1$. Sumber: Rosen (2019), Bab 9.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari baris atau kolom yang sesuai dengan konstanta $c$. 2) Pindai seluruh entri pada irisan tersebut. 3) Putuskan nilai kebenaran sesuai kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $S = \{1, 2, 3\}$ dan $R = \{(1,2), (2,2), (3,2), (1,3)\}$. Cek $\forall x \in S,\; R(x, 2)$: kolom $2$ berisi $(1,2),(2,2),(3,2)$ — seluruhnya ada, maka benar! Latihan: Dari relasi $R$ tersebut, nilai $\exists y \in S,\; R(2, y)$ dan $\forall y \in S,\; R(1, y)$. Kunci: Pertama benar ($y=2$); kedua salah (pasangan $(1,1) \notin R$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembacaan satu baris/kolom; komposisi relasi dan operasi matriks berada di cabang Relasi &amp; Fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ekspansi hingga Bab 2.B dan Bab 3.B dengan representasi tabel/matriks.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih baris padahal soal meminta pengecekan pada kolom konstanta.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membedakan kuantor tunggal vs bersarang</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembaca mengenali kapan satu kuantor cukup dan kapan soal sebenarnya membutuhkan kuantor bersarang (Buku 10).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah mana kalimat relasi yang cukup memakai satu kuantor (dengan parameter/konstanta) dan mana yang wajib diserahkan ke kuantor bersarang.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri pembeda: jumlah subjek umum ('setiap', 'ada'); perbandingan 'semua orang menghormati guru Budi' ($1$ kuantor) vs 'semua orang menghormati seseorang' ($2$ kuantor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kemunculan frasa kuantifikasi independen memerlukan satu simbol kuantor tersendiri. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Garis bawahi setiap kata kuantifikasi ('setiap', 'semua', 'ada', 'beberapa'). 2) Jika hanya satu dan objek lainnya berupa nama/konstanta tertentu, gunakan satu kuantor. 3) Jika dua atau lebih, tandai sebagai kuantor bersarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada kota yang lebih besar dari Bandung' hanya perlu 1 kuantor: $\exists c,\; \text{LebihBesar}(c, \text{Bandung})$. Sebaliknya, 'Setiap kota lebih besar dari suatu desa' perlu 2 kuantor. Latihan: Tentukan apakah 'Ani mengenal semua peserta lomba' butuh 1 atau 2 kuantor. Kunci: 1 kuantor: $\forall p,\; \text{Mengenal}(\text{Ani}, p)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan cara mengevaluasi kuantor bersarang; topik itu merupakan cakupan utama Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pagar batas yang jernih antara Buku 09 dan Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kuantor kedua pada kalimat yang memuat dua kata kuantifikasi berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Membaca Kalimat Sehari-hari ke Bentuk Kuantor Tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberi pengantar ringkas memformalkan kalimat sehari-hari berkuantor tunggal dan membaca rumus kembali ke bahasa Indonesia yang wajar; penerjemahan kompleks diserahkan ke Buku 11.</p>

  <details>
  <summary><h3>A. Kata kunci penanda universal dalam Bahasa Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Menginventarisasi variasi kosakata yang menandakan kuantor $\forall$ selain kata 'semua'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali indikator universal tersembunyi dalam aturan atau kalimat fakta sehari-hari.</p>
  <h4>Poin bahasan</h4>
  <p>Penanda eksplisit: 'setiap', 'seluruh', 'semua', 'masing-masing', 'tiap'; penanda implisit: 'barang siapa', 'apa pun', 'seorang dokter harus...' (generik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan hukum atau aturan umum tanpa kata 'semua' sering bermakna universal $\forall x\, (A(x) \to B(x))$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah kalimat mengizinkan pengecualian tunggal. 2) Jika tidak, susun dalam pola $\forall x\, (A(x) \to B(x))$. 3) Tentukan domain konteksnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Peserta wajib membawa kartu identitas' diformalkan $\forall x,\; (\text{Peserta}(x) \to \text{BawaKartu}(x))$. Latihan: Formalisasi 'Barang siapa terlambat akan dikenai denda' pada domain orang. Kunci: $\forall x,\; (\text{Terlambat}(x) \to \text{Denda}(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas kalimat tunggal sederhana; kalimat bersarang atau ambigu lintas klausa diserahkan ke Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan pembacaan Bab 2.A dengan kasus praktis pada Bab 18 (aturan perpustakaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata kunci implisit seperti 'barang siapa' atau kalimat normatif tanpa subjek kuantifikasi.</p>

  </details>

  <details>
  <summary><h3>B. Kata kunci penanda eksistensial dalam Bahasa Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi frasa sehari-hari yang bermakna kuantor $\exists$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan kalimat berpenanda 'ada', 'beberapa', 'sebagian', dan 'setidaknya satu' ke $\exists x\, (A(x) \land B(x))$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan makna logika 'beberapa' ($\ge 1$) vs makna percakapan (biasanya $\ge 2$ dan tidak semua); penanda 'pernah', 'suatu saat', 'minimal satu'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika formal, 'sebagian' atau 'beberapa' diartikan secara standar sebagai 'setidaknya satu' ($\exists$). Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi frasa penanda eksistensial. 2) Ambil kedua predikat yang melekat pada objek tersebut. 3) Gabungkan dengan $\land$ di bawah $\exists x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sebagian buku di rak berbahasa Inggris' ditulis $\exists b \in \text{Rak},\; \text{Inggris}(b)$. Latihan: Formalisasi 'Ada hari libur yang jatuh pada hari Senin'. Kunci: $\exists h,\; (\text{Libur}(h) \land \text{Senin}(h))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat terjemahan satu kuantor; kajian pragmatik bahasa alami penuh berada di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 10.A dan menerapkan Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'sebagian $A$ adalah $B$' dengan implikasi $\exists x\, (A(x) \to B(x))$.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk 'Tidak ada A yang B' (negasi eksistensial)</h3></summary>

  <p><strong>Catatan:</strong> Mengenali dua bentuk penulisan setara untuk menyatakan ketiadaan objek berpredikat ganda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan kalimat 'tak satu pun $A$ adalah $B$' baik memakai $\neg\exists$ maupun $\forall\to\neg$.</p>
  <h4>Poin bahasan</h4>
  <p>Dua rumus ekuivalen: $\neg \exists x\, (A(x) \land B(x))$ dan $\forall x\, (A(x) \to \neg B(x))$; contoh 'tidak ada ikan yang menyusui'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat kategorik E ('Tidak ada $A$ yang $B$') dapat ditulis $\neg\exists x\, (A(x) \land B(x)) \equiv \forall x\, (A(x) \to \neg B(x))$. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali penanda 'tidak ada', 'tiada', 'tak satu pun'. 2) Pilih salah satu bentuk standar: $\neg\exists(A \land B)$ atau $\forall(A \to \neg B)$. 3) Pastikan keduanya konsisten saat diuji pada contoh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada bilangan genap yang berakhir dengan angka $5$' ditulis $\forall n \in \mathbb{Z},\; (\text{Genap}(n) \to \neg\text{Akhir5}(n))$. Latihan: Tulis bentuk $\neg\exists$ dari 'Tak satu pun siswa yang absen hari ini'. Kunci: $\neg\exists s,\; (\text{Siswa}(s) \land \text{Absen}(s))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas silogisme kategorik tradisional secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil negasi Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'tidak ada $A$ yang $B$' sebagai $\forall x\, (\neg A(x) \land \neg B(x))$.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk 'Hanya A yang B' (arah implikasi terbalik)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa kata 'hanya' membalik arah implikasi dibandingkan kata 'semua'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 'Semua $A$ adalah $B$' dari 'Hanya $A$ yang $B$'.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $\forall x\, (A(x) \to B(x))$ ('semua $A$ adalah $B$') versus $\forall x\, (B(x) \to A(x))$ ('hanya $A$ yang $B$'); makna syarat perlu vs syarat cukup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>'Hanya $A$ yang $B$' bermakna jika sesuatu memiliki sifat $B$, ia pasti berasal dari golongan $A$: $\forall x\, (B(x) \to A(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila ada kata 'hanya' di depan $A$, letakkan $A(x)$ sebagai <strong>konsekuen</strong> (kanan tanda $\to$). 2) Letakkan $B(x)$ sebagai <strong>anteseden</strong> (kiri tanda $\to$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya anggota terdaftar yang boleh meminjam buku' berarti $\forall x,\; (\text{Meminjam}(x) \to \text{Anggota}(x))$ — bukan sebaliknya (tidak semua anggota wajib meminjam!). Latihan: Formalisasi 'Hanya kelipatan $2$ yang habis dibagi $4$' pada $\mathbb{Z}$. Kunci: $\forall n \in \mathbb{Z},\; (4 \mid n \to 2 \mid n)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kalimat 'hanya jika' berlapis atau gabungan 'kecuali' diperdalam di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk aturan bersyarat ketat pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah implikasi sehingga membaca 'hanya anggota boleh masuk' sebagai 'semua anggota harus masuk'.</p>

  </details>

  <details>
  <summary><h3>E. Membaca balik simbol ke Bahasa Indonesia alami</h3></summary>

  <p><strong>Catatan:</strong> Melatih kemampuan menerjemahkan dua arah agar rumus simbolik tidak terasa asing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kembali rumus formal berkuantor tunggal menjadi kalimat bahasa Indonesia baku yang bebas ambiguitas.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi dua tahap: bacaan literal kaku dulu untuk menjamin akurasi logis, lalu rapikan gaya bahasanya tanpa mengubah nilai kebenaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan balik dianggap sah bila memiliki nilai kebenaran identik dengan rumus asal pada setiap kemungkinan model $M$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca kuantor, domain, dan operator secara harfiah. 2) Haluskan susunan kalimat agar enak dibaca. 3) Cek ulang apakah arah $\to$ dan jenis kuantor tidak bergeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x \in \mathbb{R},\; (x > 0 \to x^2 > 0)$ dibaca 'kuadrat setiap bilangan real positif selalu positif'. Latihan: Baca $\exists n \in \mathbb{Z},\; (n^2 = 9 \land n < 0)$ dalam kalimat alami. Kunci: 'Ada bilangan bulat negatif yang kuadratnya sama dengan $9$'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai kuantor tunggal; penyusunan narasi untuk rumus bersarang ada di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebagai jembatan menuju definisi matematika formal di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan syarat domain atau mengubah 'ada' menjadi 'semua' saat merapikan kalimat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kuantor Tunggal dalam Definisi Matematika Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana definisi bilangan genap, ganjil, keterbagian, prima, serta himpunan bagian dibangun langsung dari kuantor tunggal.</p>

  <details>
  <summary><h3>A. Definisi bilangan genap dan ganjil</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan peran kuantor eksistensial $\exists k \in \mathbb{Z}$ di balik definisi paritas bilangan bulat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi formal bilangan genap dan ganjil serta menggunakannya untuk mengecek keanggotaan.</p>
  <h4>Poin bahasan</h4>
  <p>Genap: $n$ genap $\iff \exists k \in \mathbb{Z},\; n = 2k$; ganjil: $n$ ganjil $\iff \exists k \in \mathbb{Z},\; n = 2k + 1$; verifikasi untuk bilangan negatif dan nol ($0 = 2 \cdot 0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \in \mathbb{Z}$: $\text{Genap}(n) \equiv \exists k \in \mathbb{Z},\; (n = 2k)$ dan $\text{Ganjil}(n) \equiv \exists k \in \mathbb{Z},\; (n = 2k + 1)$. Sumber: Epp (2020), Bab 4.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menunjukkan $n$ genap, temukan saksi $k = n/2$ dan pastikan $k \in \mathbb{Z}$. 2) Untuk menunjukkan $n$ ganjil, temukan saksi $k = (n-1)/2$ dan pastikan $k \in \mathbb{Z}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $-6$ genap karena ada saksi $k = -3 \in \mathbb{Z}$ sehingga $-6 = 2(-3)$. $0$ genap karena $k = 0 \in \mathbb{Z}$. Latihan: Berikan saksi formal bahwa $-7$ adalah bilangan ganjil. Kunci: $k = -4 \in \mathbb{Z}$, karena $2(-4) + 1 = -8 + 1 = -7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas bentuk definisi; pembuktian teorema aritmetika paritas secara menyeluruh ada di cabang Pembuktian Matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan parameter bebas Bab 9.B ke dalam definisi inti teori bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $0$ bukan bilangan genap atau lupa menuliskan syarat $k \in \mathbb{Z}$ (sehingga $n=3$ salah dianggap genap lewat $k=1{,}5$).</p>

  </details>

  <details>
  <summary><h3>B. Definisi keterbagian (a | b)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan definisi formal relasi keterbagian tanpa memakai operasi pembagian pecahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi $a \mid b$ lewat pencarian saksi bilangan bulat $k$ pada $\exists k \in \mathbb{Z},\; b = ak$.</p>
  <h4>Poin bahasan</h4>
  <p>Makna $a \mid b$ ('a membagi habis b'); alasan mengapa definisi perkalian $b = ak$ menghindari pembagian dengan nol; uji kasus $a = 0$ dan $b = 0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a, b \in \mathbb{Z}$: $a \mid b \iff \exists k \in \mathbb{Z},\; (b = ak)$. Sumber: Hammack (2018), Bab 4.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek persamaan $b = a \cdot k$. 2) Tentukan apakah ada $k \in \mathbb{Z}$ yang memenuhinya. 3) Bila ya, tulis $a \mid b$; bila tidak, tulis $a \nmid b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3 \mid 15$ benar karena $k = 5 \in \mathbb{Z}$ memenuhi $15 = 3 \cdot 5$; $5 \mid 0$ benar karena $k = 0$ memenuhi $0 = 5 \cdot 0$; $0 \mid 5$ salah karena tak ada $k$ dengan $5 = 0 \cdot k$. Latihan: Tentukan nilai $0 \mid 0$ menurut definisi $\exists k \in \mathbb{Z},\; 0 = 0 \cdot k$. Kunci: Benar secara definisi perkalian (mis. $k = 1$), meski sebagian buku membatasi $a \ne 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Euclidean maupun kongruensi modulo lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan penggunaan saksi Bab 6.A ke dalam teori bilangan dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan notasi vertikal $a \mid b$ dengan pecahan $a / b$ atau membalik posisi pembagi dan yang dibagi.</p>

  </details>

  <details>
  <summary><h3>C. Definisi bilangan prima dan komposit</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan struktur kuantor universal pada prima versus kuantor eksistensial pada komposit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi formal bilangan prima dan komposit serta melihat hubungan negasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Prima: $p > 1 \land \forall d \in \mathbb{N},\; (d \mid p \to (d = 1 \lor d = p))$; komposit: $n > 1 \land \exists a, b \in \mathbb{N},\; (n = ab \land 1 < a < n \land 1 < b < n)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \in \mathbb{N}$ dengan $n > 1$: $n$ prima $\iff \forall d \in \mathbb{N},\; (d \mid n \to (d = 1 \lor d = n))$. Sumber: Epp (2020), Bab 4.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan dulu $n > 1$ (sehingga $0$ dan $1$ bukan prima maupun komposit). 2) Untuk membuktikan komposit, cukup berikan satu faktorisasi non-trivial. 3) Untuk membuktikan prima, periksa semua pembagi $d \le \sqrt{n}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $15$ komposit karena saksi $(a, b) = (3, 5)$ memenuhi $1 < 3 < 15$ dan $3 \cdot 5 = 15$. Latihan: Jelaskan mengapa $n = 1$ tidak memenuhi definisi prima maupun komposit. Kunci: Karena syarat awal keduanya mewajibkan $n > 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai definisi berkuantor; uji primalitas lanjut dan teorema dasar aritmetika berada di Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan dualitas nyata $\forall$ (prima) versus $\exists$ (komposit) dari Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan angka $1$ sebagai bilangan prima karena hanya memiliki faktor $1$ dan dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>D. Definisi himpunan bagian (A ⊆ B)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa inklusi himpunan adalah implikasi universal murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $A \subseteq B$ memakai strategi elemen sembarang dan menyangkal $A \subseteq B$ lewat satu penyangkal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $A \subseteq B \iff \forall x,\; (x \in A \to x \in B)$; akibat langsung bahwa $\emptyset \subseteq B$ selalu benar secara hampa (Bab 2.D); penyangkalan $A \not\subseteq B \iff \exists x,\; (x \in A \land x \notin B)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $A$ merupakan himpunan bagian dari $B$ jika dan hanya jika $\forall x,\; (x \in A \to x \in B)$. Sumber: Hammack (2018), Bab 1.3 &amp; 8.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk membuktikan $A \subseteq B$, ambil sembarang $x \in A$ lalu turunkan $x \in B$. 2) Untuk membuktikan $A \not\subseteq B$, sebut satu elemen $c$ dengan $c \in A$ dan $c \notin B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $A = \{x \in \mathbb{Z} \mid 6 \mid x\}$ dan $B = \{x \in \mathbb{Z} \mid 2 \mid x\}$. Ambil sembarang $x \in A$: maka $x = 6k = 2(3k)$, jadi $x \in B$, terbukti $A \subseteq B$. Latihan: Buktikan $B \not\subseteq A$. Kunci: Pilih penyangkal $x = 4$; jelas $4 \in B$ ($2 \mid 4$) tetapi $4 \notin A$ ($6 \nmid 4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai definisi inklusi dan kesamaan dasar; aljabar himpunan dan *power set* berada di cabang Teori Himpunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan implikasi universal (Bab 2.C), kebenaran hampa (Bab 2.D), dan negasi implikasi (Bab 7.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan $A \subseteq B$ hanya dengan mengecek dua atau tiga elemen milik $A$.</p>

  </details>

  <details>
  <summary><h3>E. Definisi bilangan rasional (ℚ)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan peran kuantor eksistensial gabungan dua variabel integer dengan syarat penyebut tak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis definisi formal bilangan rasional dan mengecek apakah suatu bilangan termasuk $\mathbb{Q}$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $r \in \mathbb{Q} \iff \exists p, q \in \mathbb{Z},\; (q \ne 0 \land r = p/q)$; contoh desimal berulang dan bilangan bulat sebagai anggota $\mathbb{Q}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan real $r$ adalah rasional tepat jika $\exists p \in \mathbb{Z}\, \exists q \in \mathbb{Z},\; (q \ne 0 \land r = p/q)$. Sumber: Epp (2020), Bab 4.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan $r$ sebagai pecahan $p/q$. 2) Pastikan pembilang $p$ dan penyebut $q$ keduanya bilangan bulat. 3) Pastikan $q \ne 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $0{,}75$ rasional dengan saksi $(p, q) = (3, 4)$. $-5$ rasional dengan saksi $(p, q) = (-5, 1)$. Latihan: Apakah $\sqrt{4}$ rasional? Berikan saksinya. Kunci: Ya, $\sqrt{4} = 2 = 2/1$ dengan saksi $(p, q) = (2, 1) \in \mathbb{Z} \times (\mathbb{Z}\setminus\{0\})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti irasionalitas $\sqrt{2}$ secara penuh (itu menjadi contoh klasik kontradiksi di cabang 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penggabungan dua syarat dalam konjungsi eksistensial (Bab 3.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan syarat $q \ne 0$ saat menuliskan definisi bilangan rasional.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kuantor Terbatas pada Himpunan (Bounded Quantifiers)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas notasi ringkas $\forall x \in S,\; P(x)$ dan $\exists x \in S,\; P(x)$ beserta aturan ekspansi baku dan negasinya.</p>

  <details>
  <summary><h3>A. Notasi kuantor terbatas pada himpunan S</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan singkatan standar yang menyatukan domain dan kondisi keanggotaan di depan rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan mengurai notasi $\forall x \in S,\; P(x)$ serta $\exists x \in S,\; P(x)$ ke bentuk tak terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi baku: $\forall x \in S,\; P(x) \equiv \forall x\, (x \in S \to P(x))$ dan $\exists x \in S,\; P(x) \equiv \exists x\, (x \in S \land P(x))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kuantor terbatas (*restricted/bounded quantifier*) meringkas implikasi universal dan konjungsi eksistensial terhadap suatu himpunan syarat $S \subseteq D$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk $\forall x \in S,\; P(x)$, uraikan menjadi $\forall x\, (x \in S \to P(x))$. 2) Untuk $\exists x \in S,\; P(x)$, uraikan menjadi $\exists x\, (x \in S \land P(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x \in \mathbb{R}^+,\; x > 0$ adalah singkatan dari $\forall x \in \mathbb{R},\; (x > 0 \to x > 0)$. $\exists n \in \text{Prima},\; n$ genap adalah singkatan dari $\exists n \in \mathbb{N},\; (n \in \text{Prima} \land n$ genap$)$. Latihan: Uraikan $\forall x \in \{x \in \mathbb{Z} \mid x > 10\},\; x^2 > 100$. Kunci: $\forall x \in \mathbb{Z},\; (x > 10 \to x^2 > 100)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembatasan satu himpunan; kuantor terbatas bertingkat dibahas pada Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum aturan emas Bab 2.C ($\forall\to$) dan Bab 3.C ($\exists\land$) ke dalam satu notasi praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurai $\forall x \in S,\; P(x)$ memakai tanda $\land$ atau $\exists x \in S,\; P(x)$ memakai tanda $\to$.</p>

  </details>

  <details>
  <summary><h3>B. Menjaga himpunan batas saat menegasikan kuantor terbatas</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan sifat praktis bahwa tanda keanggotaan $x \in S$ tidak ikut dinegasikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $\neg(\forall x \in S,\; P(x)) \equiv \exists x \in S,\; \neg P(x)$ dan $\neg(\exists x \in S,\; P(x)) \equiv \forall x \in S,\; \neg P(x)$.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuktian satu baris dari ekspansi Bab 12.A dan hukum De Morgan Bab 7–8; mengapa domain batas $S$ tetap utuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi kuantor terbatas selalu membalik kuantor dan menegasikan isi predikat, sambil mempertahankan $x \in S$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Biarkan bagian '$x \in S$' tidak berubah. 2) Ganti $\forall \leftrightarrow \exists$. 3) Negasikan $P(x)$ menjadi $\neg P(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari $\forall x \in [0, 1],\; x^2 \le x$ adalah $\exists x \in [0, 1],\; x^2 > x$ (bukan $\exists x \notin [0, 1]$!). Latihan: Negasikan $\exists n \in \{2, 4, 6\},\; n > 5$. Kunci: $\forall n \in \{2, 4, 6\},\; n \le 5$ (salah karena $6 > 5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu kuantor terbatas; negasi pada rangkaian $\forall \varepsilon > 0\, \exists \delta > 0$ adalah cakupan Buku 10 dan Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan penerapan Bab 7.C dan Bab 8.C dalam perhitungan sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut menegasikan $x \in S$ menjadi $x \notin S$ ketika menegasikan pernyataan berkuantor terbatas.</p>

  </details>

  <details>
  <summary><h3>C. Kuantor terbatas pada interval bilangan real</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kuantor terbatas pada selang terbuka $(a, b)$ dan selang tertutup $[a, b]$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai klaim universal dan eksistensial pada interval bilangan real dengan memperhatikan titik ujung.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan ketelitian titik ujung ($a < x < b$ vs $a \le x \le b$); kandidat uji paling rawan di batas interval.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interval tertutup $[a, b] = \{x \in \mathbb{R} \mid a \le x \le b\}$, titik ujung $a$ dan $b$ ikut diuji; pada interval terbuka $(a, b)$, keduanya tidak ikut. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah tanda kurung siku $[\,]$ atau biasa $(\,)$. 2) Evaluasi titik ujung dan nilai dalam selang (mis. titik tengah atau $1/2$). 3) Tarik kesimpulan sesuai kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x \in (0, 1),\; x > 0$ benar, sedangkan $\forall x \in [0, 1],\; x > 0$ salah (penyangkal $x = 0$). Latihan: Uji $\exists x \in (1, 2),\; x^2 = 4$ dan $\exists x \in [1, 2],\; x^2 = 4$. Kunci: Salah pada $(1, 2)$ karena $2 \notin (1, 2)$; benar pada $[1, 2]$ dengan saksi $x = 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kompak/supremum interval real (dibahas di Analisis Real).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sensitivitas domain Bab 4.A ke dalam notasi interval kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik ujung $a$ atau $b$ sebagai saksi atau penyangkal pada interval terbuka $(a, b)$.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan himpunan batas: penyempitan dan perluasan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis hubungan implikasi antar-pernyataan ketika himpunan batas diperkecil atau diperbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan kebenaran $\forall$ atau $\exists$ terpelihara saat $S_1 \subseteq S_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Arah pewarisan: universal turun ke himpunan bagian ($S_1 \subseteq S_2$); eksistensial naik ke superhimpunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S_1 \subseteq S_2$, maka $(\forall x \in S_2,\; P(x)) \to (\forall x \in S_1,\; P(x))$ dan $(\exists x \in S_1,\; P(x)) \to (\exists x \in S_2,\; P(x))$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan arah inklusi $S_1 \subseteq S_2$. 2) Bila klaimnya $\forall$, kebenaran di himpunan besar menjamin kebenaran di himpunan kecil. 3) Bila klaimnya $\exists$, kebenaran di himpunan kecil menjamin kebenaran di himpunan besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena $\{4, 8, 12\} \subseteq \{2n \mid n \in \mathbb{N}\}$ dan setiap bilangan genap habis dibagi $2$, pasti $\forall x \in \{4, 8, 12\},\; 2 \mid x$ benar. Latihan: Jika $\exists x \in (0, 1),\; f(x) = 0$ benar, apakah $\exists x \in [0, 2],\; f(x) = 0$ pasti benar? Kunci: Ya, karena $(0, 1) \subseteq [0, 2]$, saksi yang sama tetap berlaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Menerapkan sifat monotonisitas dasar; tidak membahas teori filter/ultrafilter.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan perumusan ulang yang presisi dari prinsip domain Bab 4.D pada himpunan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\exists x \in S_2,\; P(x)$ menjamin $\exists x \in S_1,\; P(x)$ padahal saksinya bisa saja berada di $S_2 \setminus S_1$.</p>

  </details>

  <details>
  <summary><h3>E. Kasus himpunan batas kosong S = ∅</h3></summary>

  <p><strong>Catatan:</strong> Mengecek konsistensi kuantor terbatas ketika tidak ada anggota yang memenuhi syarat batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan nilai $\forall x \in S,\; P(x) = \top$ dan $\exists x \in S,\; P(x) = \bot$ bila $S = \emptyset$.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetaraan antara kuantor terbatas atas $S = \emptyset$ dengan kebenaran hampa Bab 2.D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap predikat $P$: jika $S = \emptyset$, maka $\forall x \in S,\; P(x)$ bernilai $\top$ dan $\exists x \in S,\; P(x)$ bernilai $\bot$. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 26.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan dulu syarat batas untuk memastikan apakah $S$ kosong. 2) Bila $S = \emptyset$, langsung terapkan nilai $\top$ untuk $\forall$ dan $\bot$ untuk $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $S = \{x \in \mathbb{R} \mid x > 5 \land x < 2\} = \emptyset$. Maka $\forall x \in S,\; x^2 < 0$ bernilai benar (hampa) dan $\exists x \in S,\; x = 3$ bernilai salah. Latihan: Nilai $\forall n \in S,\; n$ prima bila $S = \{n \in \mathbb{Z} \mid 2n = 9\}$. Kunci: Benar secara hampa karena $S = \emptyset$.</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi studi kuantor terbatas di Bab 12 sebelum masuk ke evaluasi kesalahan umum di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2.D (kebenaran hampa) dan Bab 4.B (domain kosong) dalam satu notasi praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak kebenaran $\forall x \in S,\; P(x)$ pada himpunan kosong dengan alasan 'tidak ada contoh yang bisa dicek'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Diagnosis Kesalahan Umum dalam Kuantor</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan lima jebakan paling sering terjadi saat menulis, menegasikan, dan membuktikan pernyataan berkuantor tunggal beserta prosedur perbaikannya.</p>

  <details>
  <summary><h3>A. Tertukar pasangan operator (∀ dengan ∧, ∃ dengan →)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan dampak fatal ketika operator kategorik universal dan eksistensial tertukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki rumus $\forall x\, (A(x) \land B(x))$ serta $\exists x\, (A(x) \to B(x))$ yang salah niat.</p>
  <h4>Poin bahasan</h4>
  <p>Audit cepat dua langkah: jika domain punya objek non-$A$, $\forall(A \land B)$ langsung salah dan $\exists(A \to B)$ langsung benar secara hampa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku kategorik adalah $\forall x\, (A(x) \to B(x))$ dan $\exists x\, (A(x) \land B(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah terdapat elemen $d \in D$ dengan $A(d) = \bot$. 2) Evaluasi ulang rumus yang dicurigai. 3) Ganti $\land \to \to$ pada $\forall$ dan $\to \to \land$ pada $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 'semua segitiga punya 3 sisi' pada domain bangun datar, rumus $\forall x\, (\text{Segitiga}(x) \land \text{Sisi3}(x))$ salah karena lingkaran bukan segitiga; perbaikannya $\forall x\, (\text{Segitiga}(x) \to \text{Sisi3}(x))$. Latihan: Perbaiki rumus salah $\exists x \in \mathbb{Z},\; (x > 10 \to x = 5)$ untuk menyatakan 'ada bilangan bulat lebih dari $10$ yang sama dengan $5$'. Kunci: $\exists x \in \mathbb{Z},\; (x > 10 \land x = 5)$ (yang jelas bernilai salah!).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesalahan operator di satu kuantor; kesalahan pertukaran urutan dua kuantor dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pelajaran dari Bab 2.C dan Bab 3.C ke dalam satu daftar periksa audit rumus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima $\exists x\, (A(x) \to B(x))$ sebagai 'benar' padahal saksinya bukan anggota $A$.</p>

  </details>

  <details>
  <summary><h3>B. Menyamakan pembuktian dengan daftar contoh numerik</h3></summary>

  <p><strong>Catatan:</strong> Membedakan bukti deduktif umum dari verifikasi parsial pada beberapa angka saja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim bukti universal yang hanya bertumpu pada sampel berhingga ketika domain jauh lebih besar.</p>
  <h4>Poin bahasan</h4>
  <p>Klasifikasi argumen: sah (deduktif menyeluruh / exhaustion penuh) versus cacat (sampel parsial); contoh konkret kegagalan pola.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu sampel $S \subsetneq D$ hanya dapat menyangkal $\forall x \in D,\; P(x)$ atau membuktikan $\exists x \in D,\; P(x)$, tidak sebaliknya. Sumber: Hammack (2018), Bab 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ukuran himpunan yang benar-benar diuji $|S|$. 2) Bandingkan dengan $|D|$. 3) Jika $|S| < |D|$ dan klaimnya $\forall$ bernilai benar, nyatakan argumen tidak lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim '$\forall n \in \mathbb{N},\; n^2 < 10n$' tampak benar untuk $n = 1, 2, \dots, 9$, namun gugur di $n = 10$ ($100 \not< 100$). Latihan: Tentukan apakah verifikasi pada $x = 1, 2, 3$ sah untuk membuktikan $\forall x \in \{1, 2, 3\},\; x^2 \le 9$ dan untuk $\forall x \in \mathbb{N},\; x^2 \le 9$. Kunci: Sah untuk domain pertama (exhaustion penuh); tidak sah untuk $\mathbb{N}$ (penyangkal $x = 4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode statistika inferensial atau uji hipotesis empiris.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas batas antara Bab 2.B (exhaustion sah) dan Bab 5.E (induksi naif).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu sifat berlaku untuk seluruh bilangan asli setelah melihat 5 contoh pertama berhasil.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan domain implisit saat menilai rumus</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan konflik jawaban yang muncul akibat dua pembaca memakai domain berbeda secara diam-diam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pernyataan ambigu tanpa domain dan menuliskan ulang nilainya pada minimal dua domain berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh 'ada bilangan yang kuadratnya $-1$' ($\mathbb{R}$ vs $\mathbb{C}$), 'setiap bilangan punya invers perkalian' ($\mathbb{Z}$ vs $\mathbb{Q} \setminus \{0\}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa penetapan domain $D$ yang jelas, suatu rumus berkuantor tidak memiliki nilai kebenaran tunggal. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 26.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika soal tidak menyebut domain, tanyakan atau nyatakan asumsi $D$ di baris pertama. 2) Evaluasi nilai kebenaran secara terpisah bila ada dua kandidat domain lazim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x,\; (x \ne 0 \to \exists y,\; xy = 1)$ salah pada $\mathbb{Z}$ ($x = 2$ tak punya invers bulat), tetapi benar pada $\mathbb{Q}$ dan $\mathbb{R}$. Latihan: Evaluasi $\exists x,\; (x + 5 = 2)$ pada $D = \mathbb{N}$ dan $D = \mathbb{Z}$. Kunci: Salah pada $\mathbb{N}$; benar pada $\mathbb{Z}$ (saksi $x = -3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kejelasan domain tunggal; spesifikasi model formal bertipe banyak (*many-sorted logic*) dibahas di logika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin Bab 4.A di seluruh konteks pemecahan masalah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai soal 'benar' atau 'salah' tanpa memeriksa himpunan semesta yang disyaratkan soal.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan memindahkan negasi ke dalam kuantor</h3></summary>

  <p><strong>Catatan:</strong> Merangkum tiga bentuk kesalahan negasi paling umum dalam ujian logika dasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi negasi yang tidak membalik kuantor, melupakan batas tanda ($< vs \le$), atau mengubah arah $\to$.</p>
  <h4>Poin bahasan</h4>
  <p>Audit kesalahan: (1) $\neg\forall P \to \forall\neg P$; (2) $\neg\exists P \to \exists\neg P$; (3) $\neg(x > 3) \to x < 3$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi kuantor selalu menukar $\forall \leftrightarrow \exists$ dan menegasikan keseluruhan cakupan secara eksak. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah simbol kuantor sudah bertukar. 2) Periksa apakah komplemen pertidaksamaan menyertakan tanda sama dengan jika perlu. 3) Verifikasi dengan satu domain kecil bahwa hasil negasi selalu berlawanan nilai dengan asalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari $\forall x \in \mathbb{R},\; x \ge 0$ bukanlah $\forall x \in \mathbb{R},\; x < 0$, melainkan $\exists x \in \mathbb{R},\; x < 0$. Latihan: Temukan dan perbaiki kesalahan pada klaim negasi '$\neg(\exists x \in \mathbb{R},\; x = 5) \equiv \exists x \in \mathbb{R},\; x \ne 5$'. Kunci: Kuantor harus dibalik menjadi $\forall x \in \mathbb{R},\; x \ne 5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat kesalahan negasi satu kuantor; kesalahan negasi kuantor bersarang dianalisis di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum pengamanan bagi Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai negasi hanya dengan menyelipkan kata 'tidak' tanpa membalik $\forall$ dan $\exists$.</p>

  </details>

  <details>
  <summary><h3>E. Penangkapan variabel dan cakupan tanda kurung</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kurangnya tanda kurung menyebabkan variabel yang sama tertangkap atau terlepas dari kuantor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki rumus berkuantor dengan penempatan tanda kurung eksplisit yang tidak ambigu.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan $(\forall x\, P(x)) \land Q(x)$ (variabel $x$ kedua bebas) dengan $\forall x\, (P(x) \land Q(x))$ (kedua $x$ terikat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan tanda kurung secara eksplisit kapan pun cakupan kuantor mencakup operator biner $\land, \lor, \to, \leftrightarrow$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai setiap kuantor dan batas kanan cakupannya. 2) Tambahkan pasangan kurung di sekeliling subrumus cakupan. 3) Ganti nama variabel bebas yang bertabrakan dengan variabel terikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ingin menyatakan 'ada bilangan yang lebih besar dari $3$ dan parameter $k$ bernilai positif', tulis $(\exists x\, x > 3) \land (k > 0)$, bukan $\exists x\, (x > 3 \land x > 0)$. Latihan: Tambahkan kurung agar kalimat 'jika semua $x$ genap maka $x$ habis dibagi $2$' bebas salah baca (maksud universal penuh). Kunci: $\forall x\, (\text{Genap}(x) \to 2 \mid x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada higienitas sintaksis kuantor tunggal; penyusunan *prenex normal form* berada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup diagnosis Bab 13 dengan mengaitkan kembali ke Bab 1.B dan 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan spasi visual untuk menandai cakupan kuantor alih-alih tanda kurung formal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Menilai Kalimat Berkuantor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan protokol verifikasi sistematis lintas topik: aritmetika, geometri dasar, aljabar himpunan, dan himpunan berhingga.</p>

  <details>
  <summary><h3>A. Protokol lima langkah evaluasi kalimat berkuantor</h3></summary>

  <p><strong>Catatan:</strong> Menyusun alur baku untuk menilai sembarang kalimat berkuantor tunggal tanpa menebak-nebak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan protokol 5 langkah secara konsisten pada soal campuran $\forall, \exists, \exists!$.</p>
  <h4>Poin bahasan</h4>
  <p>Lima langkah: (1) identifikasi domain $D$; (2) identifikasi kuantor &amp; cakupan; (3) periksa kasus ekstrem ($D = \emptyset$ atau anteseden selalu salah); (4) pilih strategi bukti/sangkalan; (5) tulis justifikasi lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Justifikasi formal dianggap lengkap bila memuat verifikasi keanggotaan domain serta pembuktian/sangkalan eksplisit. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat $D$. 2) Tulis ulang dengan kurung penuh. 3) Cek kasus kosong/hampa. 4) Eksekusi strategi matriks $2 \times 2$ (Bab 6.E). 5) Tutup dengan status Benar/Salah + alasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $\forall x \in \{0, 1\},\; (x^2 = x)$. $D = \{0, 1\}$, tak kosong; uji $0^2 = 0$ (benar) dan $1^2 = 1$ (benar) $\implies$ Benar. Latihan: Terapkan 5 langkah untuk menilai $\exists x \in \mathbb{Z},\; (x > 2 \land x^2 = 16)$. Kunci: $D = \mathbb{Z}$, kuantor $\exists$, saksi $x = 4 \in \mathbb{Z}$ ($4 > 2$ dan $4^2 = 16$) $\implies$ Benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satu kalimat berkuantor; verifikasi argumen multi-premis berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh alur kerja Bab 1–13 menjadi satu daftar periksa siap pakai.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjawab Benar/Salah tanpa mencatat domain dan tanpa menuliskan saksi/penyangkal.</p>

  </details>

  <details>
  <summary><h3>B. Paket evaluasi aritmetika dan keterbagian</h3></summary>

  <p><strong>Catatan:</strong> Melatih kepekaan terhadap bilangan negatif, nol, dan pembagi pada klaim aritmetika berkuantor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai klaim $\forall$ dan $\exists$ pada $\mathbb{N}$ dan $\mathbb{Z}$ yang melibatkan paritas, kuadrat, dan modulo.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian batas $n = 0, -1, 1, 2$; penggunaan identitas aljabar sederhana $(n+1)^2 - n^2 = 2n+1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathbb{Z}$, tiga nilai batas paling sering mematahkan klaim palsu adalah $0$, $-1$, dan $1$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji kandidat batas $\{-1, 0, 1, 2\}$ terlebih dahulu. 2) Bila belum patah, coba bukti aljabar atau pencarian faktor. 3) Tulis justifikasi rapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall n \in \mathbb{Z},\; n^2 > 0$ salah pada nilai batas $n = 0$ ($0^2 = 0 \not> 0$). Latihan: Nilai $\exists n \in \mathbb{Z},\; (n^2 - 1 \text{ prima})$ dan $\forall n \in \mathbb{N},\; (n^2 + n \text{ genap})$. Kunci: Pertama benar (saksi $n = 2 \implies 2^2 - 1 = 3$ prima); kedua benar (dua bilangan berurutan selalu memuat satu bilangan genap).</p>
  <h4>Batas Cakupan</h4>
  <p>Berhenti pada aritmetika bulat dasar; pembuktian kongruensi lanjutan berada di Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi Bab 11.A–C dalam latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji $n = 0$ atau bilangan bulat negatif saat domainnya adalah $\mathbb{Z}$.</p>

  </details>

  <details>
  <summary><h3>C. Paket evaluasi aljabar bilangan real</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemakaian nilai pecahan, akar, dan nilai mutlak sebagai penyangkal atau saksi pada $\mathbb{R}$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pertidaksamaan dan persamaan berkuantor di $\mathbb{R}$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian bilangan di antara $0$ dan $1$ (mis. $x = 1/2$), bilangan negatif (mis. $x = -2$), dan bilangan irasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat kunci di $\mathbb{R}$: untuk $0 < x < 1$ berlaku $x^2 < x < \sqrt{x}$, berkebalikan dengan $x > 1$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek tanda ekspresi di tiga wilayah: $x < 0$, $x = 0$, $0 < x < 1$, dan $x \ge 1$. 2) Gunakan manipulasi aljabar atau diskriminan $b^2 - 4ac$ untuk persamaan kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\forall x \in \mathbb{R},\; (x > 0 \to \sqrt{x} \le x)$ salah dengan penyangkal $x = 1/4$ ($\sqrt{1/4} = 1/2 > 1/4$). Latihan: Nilai $\exists x \in \mathbb{R},\; (x^2 + 2x + 5 = 0)$. Kunci: Diskriminan $\Delta = 4 - 20 = -16 < 0$, sehingga tidak ada akar real (Salah).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai aljabar SMA; tidak mencakup analisis limit atau kontinuitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam sensitivitas domain real dari Bab 4.D dan interval Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji bilangan bulat positif saat domainnya $\mathbb{R}$, sehingga gagal menemukan penyangkal di selang $(0, 1)$.</p>

  </details>

  <details>
  <summary><h3>D. Paket evaluasi pernyataan geometri dasar</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kuantor universal dan eksistensial pada sifat poligon, segitiga, dan lingkaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari bangun penyangkal (*counterexample figure*) atau bangun saksi untuk pernyataan geometri.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: 'setiap persegi panjang adalah persegi' (salah, penyangkal $2 \times 4$), 'ada segitiga siku-siku sama kaki' (benar, sudut $45^\circ$-$45^\circ$-$90^\circ$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain bangun datar Euclidean, penyangkal sah cukup ditentukan oleh ukuran sisi/sudut yang memenuhi syarat bangun. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan ukuran penyangkal memenuhi ketaksamaan segitiga atau definisi bangun. 2) Periksa bahwa hipotesis terpenuhi dan kesimpulan gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyangkal 'setiap belah ketupat memiliki sudut siku-siku', berikan belah ketupat dengan sisi $4$ dan sudut $60^\circ, 120^\circ, 60^\circ, 120^\circ$. Latihan: Tentukan nilai 'setiap segitiga memiliki paling sedikit dua sudut lancip'. Kunci: Benar, karena jumlah sudut $180^\circ$ sehingga mustahil ada dua sudut $\ge 90^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekadar menggunakan geometri Euclidean dasar sebagai konteks evaluasi kuantor; pembuktian geometri formal berada di bidang Geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan lintas-penerapan logika kuantor di luar aljabar dan aritmetika.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan contoh ukuran sisi yang melanggar ketaksamaan segitiga (mis. sisi $1, 2, 5$) sebagai saksi.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi klaim keunikan (∃!) lintas domain</h3></summary>

  <p><strong>Catatan:</strong> Melatih pengecekan serentak syarat eksistensi ($\ge 1$) dan syarat ketunggalan ($\le 1$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji $\exists! x \in D,\; P(x)$ dan mengklasifikasikan kegagalannya (nol solusi vs banyak solusi).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: $\exists! x \in \mathbb{N},\; x^2 = 9$ (benar, hanya $3$); $\exists! x \in \mathbb{Z},\; x^2 = 9$ (salah, $\{-3, 3\}$); $\exists! x \in \mathbb{Z},\; x^2 = 3$ (salah, $\emptyset$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim $\exists! x \in D,\; P(x)$ ekuivalen dengan kardinalitas himpunan solusi $|\{x \in D \mid P(x)\}| = 1$. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 27.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk himpunan kebenaran $T_P = \{x \in D \mid P(x)\}$. 2) Hitung $|T_P|$. 3) Benar tepat jika $|T_P| = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\exists! x \in \mathbb{R},\; x^3 = -8$, himpunan solusi hanya $\{-2\}$, maka $|T_P| = 1$ (Benar). Latihan: Klasifikasikan kebenaran $\exists! x \in \mathbb{R},\; |x - 2| = 0$ dan $\exists! x \in \mathbb{R},\; |x - 2| = -1$. Kunci: Pertama benar ($T = \{2\}$); kedua salah ($T = \emptyset$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan transisi langsung ke konsep himpunan kebenaran formal pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3.D dan Bab 8.D dalam latihan komparatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan $\exists! x\, P(x)$ benar padahal himpunan solusinya memuat dua nilai berbeda ($\pm a$).</p>

  </details>

  <details>
  <summary><h3>F. Audit mandiri kebenaran kalimat berkuantor dengan rubrik evaluasi</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan rubrik pemeriksaan terstruktur agar pembaca dapat menguji ketelitian sendiri sebelum menyatakan suatu klaim berkuantor benar atau salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pemeriksaan mandiri atas solusi evaluasi kalimat berkuantor menggunakan empat kriteria rubrik: kejelasan domain, ketepatan cakupan kuantor, kelengkapan bukti atau penyangkal, dan verifikasi keunikan.</p>
  <h4>Poin bahasan</h4>
  <p>Empat kriteria audit mandiri dan indikator kelulusan tiap kriteria; deteksi kekeliruan halus seperti memakai satu contoh untuk membuktikan $\forall x$ atau menggugurkan $\exists x$; pemeriksaan kasus batas domain kosong dan domain tunggal; penerapan rubrik pada dua kasus uji aljabar dan aritmetika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rubrik Empat Kriteria</em>: (K1) Spesifikasi domain $D$ eksplisit, (K2) Parsing kuantor dan cakupan tanda kurung tepat, (K3) Justifikasi lengkap (bukti umum untuk $\forall$ benar, saksi valid dalam $D$ untuk $\exists$ benar, contoh penyangkal dalam $D$ untuk $\forall$ salah, bukti ketidakadaan untuk $\exists$ salah), (K4) Verifikasi ganda (eksistensi dan ketunggalan) bila muncul $\exists!$. Sumber: Hammack (2018), Bab 2.7–2.9 &amp; 7; Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit solusi: (1) Periksa apakah domain $D$ dinyatakan jelas (mis. $\mathbb{Z}$ versus $\mathbb{R}$ versus $\mathbb{N}$); (2) Tandai batas cakupan setiap $\forall, \exists, \exists!$ dan konektif dominan; (3) Cocokkan jenis argumen dengan tuntutan kuantor sesuai kriteria K3; (4) Untuk $\exists! x \in D,\,P(x)$, periksa apakah keduanya terbukti: $\exists x \in D,\,P(x)$ dan $\forall a, b \in D,\,(P(a) \land P(b) \to a = b)$; (5) Catat status <em>Lolos</em> atau <em>Perlu Revisi</em> pada setiap kriteria.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: audit klaim pertama $\forall x \in \mathbb{Z},\,(x^2 = x \to x \in \{0, 1\})$. Domain $D = \mathbb{Z}$ jelas (K1 lolos); cakupan mencakup implikasi penuh (K2 lolos); bukti umum: $x^2 - x = 0 \iff x(x - 1) = 0$, sehingga dalam $\mathbb{Z}$ diperoleh $x = 0$ atau $x = 1$ (K3 lolos); bukan $\exists!$ sehingga K4 tidak berlaku — kesimpulan <em>Benar</em>. Audit klaim kedua $\exists! x \in \mathbb{R},\,x^3 = 8$: domain $\mathbb{R}$ jelas (K1 lolos); cakupan jelas (K2 lolos); eksistensi $x = 2 \in \mathbb{R}$ dengan $2^3 = 8$ (K3 lolos); ketunggalan: $x^3 - 8 = (x - 2)(x^2 + 2x + 4) = 0$, faktor kuadrat memiliki diskriminan $\Delta = 2^2 - 4(1)(4) = -12 &lt; 0$ sehingga tidak punya akar real, maka $x = 2$ satu-satunya akar real (K4 lolos) — kesimpulan <em>Benar</em>. Latihan: audit klaim '$\exists! x \in \mathbb{R},\,x^2 = 9$' dan temukan kriteria mana yang gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Rubrik berfokus pada audit kebenaran evaluasi kalimat kuantor tunggal; penyusunan bukti formal multi-kuantor bersarang dan analisis argumen berkuantor lengkap berada di <strong>Buku 10</strong> dan <strong>Buku 13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum prosedur Subbab 14.A hingga 14.E dan memadukan diagnosis kesalahan pada Bab 13 sebagai daftar periksa pra-Bab 15 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati verifikasi $\Delta &lt; 0$ saat mengklaim ketunggalan akar polinom; menganggap klaim $\exists! x \in \mathbb{R},\,x^2 = 9$ benar hanya karena $x = 3$ memenuhi persamaan (mengabaikan saksi kedua $x = -3$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kuantor dan Himpunan Kebenaran Predikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan semantik kuantor $\forall, \exists, \exists!$ secara eksak ke dalam bahasa kardinalitas dan kesamaan himpunan kebenaran $T_P$ yang diperkenalkan di Buku 08.</p>

  <details>
  <summary><h3>A. Karakterisasi ∀, ∃, dan ∃! lewat himpunan kebenaran</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan logika predikat berkuantor secara langsung dengan operasi himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kebenaran $\forall x \in D,\; P(x)$, $\exists x \in D,\; P(x)$, dan $\exists! x \in D,\; P(x)$ dalam bentuk $T_P$.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan kebenaran $T_P = \{x \in D \mid P(x)\}$; padanan: $\forall \iff T_P = D$; $\exists \iff T_P \ne \emptyset$; $\exists! \iff |T_P| = 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain $D$ dan predikat $P$: $\forall x \in D,\; P(x) \iff T_P = D$; $\exists x \in D,\; P(x) \iff T_P \ne \emptyset$; $\exists! x \in D,\; P(x) \iff |T_P| = 1$. Sumber: Rosen (2019), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan $T_P = \{x \in D \mid P(x)\}$. 2) Bandingkan $T_P$ dengan $D$, $\emptyset$, atau cek $|T_P| = 1$ sesuai kuantornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $D = \{1, 2, 3, 4\}$ dan $P(x): x^2 < 20$, maka $T_P = \{1, 2, 3, 4\} = D$, sehingga $\forall x \in D,\; P(x)$ benar. Latihan: Misal $D = \{2, 4, 6, 8\}$ dan $Q(x): x > 7$. Tentukan $T_Q$ lalu nilai $\forall, \exists, \exists!$. Kunci: $T_Q = \{8\}$; maka $\forall$ salah ($T_Q \ne D$), $\exists$ benar ($T_Q \ne \emptyset$), dan $\exists!$ benar ($|T_Q| = 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas predikat satu tempat; perluasan ke pasangan berurut dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung konsep himpunan kebenaran dari Buku 08 Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $T_P \ne \emptyset$ dengan $T_P = D$.</p>

  </details>

  <details>
  <summary><h3>B. Komplemen himpunan kebenaran dan negasi kuantor</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa hukum negasi kuantor Bab 7–8 selaras dengan komplemen himpunan $T_{\neg P} = D \setminus T_P$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan $\neg(\forall x \in D,\; P(x))$ dan $\neg(\exists x \in D,\; P(x))$ ke dalam sifat komplemen himpunan.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan: $T_P \ne D \iff (D \setminus T_P) \ne \emptyset$ (negasi $\forall$); $T_P = \emptyset \iff (D \setminus T_P) = D$ (negasi $\exists$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $T_{\neg P} = D \setminus T_P$, berlaku $T_P \ne D \iff T_{\neg P} \ne \emptyset$ dan $T_P = \emptyset \iff T_{\neg P} = D$. Sumber: Hammack (2018), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung himpunan komplemen $T_{\neg P} = D \setminus T_P$. 2) Nilai klaim negasi menggunakan aturan Bab 15.A terhadap $T_{\neg P}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $D = \{1, 2, 3, 4, 5\}$ dan $P(x): x$ ganjil, sehingga $T_P = \{1, 3, 5\}$ dan $T_{\neg P} = \{2, 4\}$. Jelas $T_P \ne D$ dan $T_{\neg P} \ne \emptyset$. Latihan: Jika $D = \{10, 20, 30\}$ dan $T_Q = D$, tentukan $T_{\neg Q}$ dan nilai $\exists x \in D,\; \neg Q(x)$. Kunci: $T_{\neg Q} = \emptyset$; maka $\exists x \in D,\; \neg Q(x)$ salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat aljabar Boolean himpunan kuasa (*power set*) secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi visualisasi himpunan yang jernih bagi hukum De Morgan kuantor Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung komplemen $T_{\neg P}$ terhadap himpunan yang salah (bukan terhadap domain $D$).</p>

  </details>

  <details>
  <summary><h3>C. Irisan dan gabungan pada predikat majemuk</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan $\forall(A \to B)$, $\exists(A \land B)$, dan $\exists(A \lor B)$ dengan inklusi, irisan, dan gabungan himpunan kebenaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pernyataan berkuantor majemuk memakai diagram Venn dan operasi $T_A \cap T_B, T_A \cup T_B, T_A \subseteq T_B$.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan: $\forall x\, (A(x) \to B(x)) \iff T_A \subseteq T_B$; $\exists x\, (A(x) \land B(x)) \iff T_A \cap T_B \ne \emptyset$; $\forall x\, (A(x) \land B(x)) \iff T_A \cap T_B = D$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain $D$: $T_{A \land B} = T_A \cap T_B$, $T_{A \lor B} = T_A \cup T_B$, dan $T_{A \to B} = (D \setminus T_A) \cup T_B = D \iff T_A \subseteq T_B$. Sumber: Rosen (2019), Bab 2.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $T_A$ dan $T_B$ terpisah. 2) Untuk $\forall(A \to B)$, periksa apakah seluruh anggota $T_A$ termuat dalam $T_B$. 3) Untuk $\exists(A \land B)$, cek apakah irisan $T_A \cap T_B$ tak kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal $D = \{1, \dots, 10\}$, $T_A = \{4, 8\}$ (kelipatan 4), $T_B = \{2, 4, 6, 8, 10\}$ (genap). Karena $T_A \subseteq T_B$, maka $\forall x \in D,\; (A(x) \to B(x))$ benar. Latihan: Tentukan nilai $\exists x \in D,\; (A(x) \land C(x))$ jika $T_C = \{3, 6, 9\}$. Kunci: $T_A \cap T_C = \emptyset$, sehingga pernyataan salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai dua predikat; manipulasi diagram Venn 3–4 himpunan berada di cabang Teori Himpunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.C, 3.C, dan 11.D dalam satu kerangka himpunan yang seragam.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek $\forall x\, (A(x) \to B(x))$ dengan syarat $T_B \subseteq T_A$ (arah terbalik).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung ukuran himpunan solusi untuk kuantor numerik</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan kardinalitas $|T_P|$ untuk membedakan 'tidak ada', 'setidaknya satu', 'tepat satu', dan 'semua'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan $|T_P| = 0, \ge 1, = 1, = |D|$ pada domain berhingga dan menangani syarat batas '$\ge k$'.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan '$|T_P| = 0$' ($\neg\exists$), '$|T_P| \ge 1$' ($\exists$), '$|T_P| = 1$' ($\exists!$), '$|T_P| = |D|$' ($\forall$), dan '$|T_P| \ge 2$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain berhingga $D$ dengan $|D| = n$, terdapat $n + 1$ kemungkinan nilai kardinalitas $|T_P| \in \{0, 1, \dots, n\}$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung tepat banyak elemen $D$ yang memenuhi $P(x)$ untuk memperoleh $k = |T_P|$. 2) Bandingkan $k$ dengan syarat kuantor ($0, 1, \ge 1, n$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $D = \{1, 2, 3, 4, 5, 6\}$ dan $P(x): x$ faktor dari $6$, maka $T_P = \{1, 2, 3, 6\}$ ($|T_P| = 4$). Jadi $\exists$ benar, $\exists!$ salah, $\forall$ salah. Latihan: Cari $|T_P|$ dan nilai $\exists!, \exists, \forall$ untuk $D = \{1, 2, 3, 4\}$ dan $P(x): x^2 - 5x + 4 = 0$. Kunci: $T_P = \{1, 4\}$ ($|T_P| = 2$); $\exists$ benar, $\exists!$ salah, $\forall$ salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantor terhitung umum (*counting quantifiers* $\exists^{\ge k}$) secara axiomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan $|T_P| = 1$ dari Bab 14.E ke seluruh spektrum kardinalitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $|T_P| = 2$ membuat $\exists x\, P(x)$ menjadi salah.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi relasi antar-kuantor dengan diagram Venn</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan diagram Venn dua lingkaran sebagai alat bantu verifikasi cepat untuk empat bentuk kategorik (A, E, I, O).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarsir atau memberi tanda silang pada diagram Venn untuk memverifikasi nilai kebenaran kalimat kategorik.</p>
  <h4>Poin bahasan</h4>
  <p>A (Semua $A$ adalah $B$: area $A \setminus B$ kosong); E (Tak ada $A$ yang $B$: area $A \cap B$ kosong); I (Ada $A$ yang $B$: tanda $\times$ di $A \cap B$); O (Ada $A$ yang bukan $B$: tanda $\times$ di $A \setminus B$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan diagram Venn: arsiran menandai area kosong ($\emptyset$), tanda $\times$ menandai area berisi minimal satu unsur ($\ne \emptyset$). Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar dua lingkaran $A$ dan $B$ dalam semesta $D$. 2) Petakan pernyataan ke arsiran/tanda $\times$ yang tepat. 3) Cek konsistensi antara kalimat dan negasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan A ('Semua $A$ adalah $B$') mengarsir $A \setminus B$ sebagai kosong; negasinya O ('Ada $A$ yang bukan $B$') menaruh tanda $\times$ di tepat area $A \setminus B$ yang sama! Latihan: Area mana yang diarsir untuk 'Tidak ada $A$ yang $B$' dan area mana yang diberi $\times$ untuk negasinya? Kunci: Keduanya merujuk ke irisan $A \cap B$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai diagram 2 himpunan untuk kuantor tunggal; pengujian silogisme 3 lingkaran berada di logika kategorik terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum melangkah ke pasangan berurut di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan tanda $\times$ untuk 'semua' padahal $\forall$ hanya menyatakan ketiadaan penyangkal (bisa hampa).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kuantor pada Pasangan Berurut dan Produk Kartesius</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan <strong>satu</strong> kuantor tunggal atas variabel pasangan $z = (x, y) \in A \times B$, sehingga berbeda dari kuantor bersarang $\forall x\,\exists y$ yang dibahas di Buku 10.</p>

  <details>
  <summary><h3>A. Variabel tunggal atas produk Kartesius A × B</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana satu kuantor $\forall p \in A \times B$ atau $\exists p \in A \times B$ bekerja atas pasangan berurut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pernyataan berkuantor tunggal atas domain pasangan berurut $A \times B$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $A \times B = \{(a, b) \mid a \in A, b \in B\}$; kardinalitas $|A \times B| = |A| \cdot |B|$; contoh pasangan angka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kuantor atas $A \times B$ mengikat satu variabel pasangan $p = (a, b)$ sekaligus: $\forall (a, b) \in A \times B,\; R(a, b)$ dan $\exists (a, b) \in A \times B,\; R(a, b)$. Sumber: Rosen (2019), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan seluruh pasangan $(a, b) \in A \times B$ (sebanyak $|A| \cdot |B|$). 2) Uji predikat $R(a, b)$ pada tiap pasangan. 3) Putuskan nilai sesuai kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $A = \{1, 2\}, B = \{3, 4\}$, maka $A \times B = \{(1,3),(1,4),(2,3),(2,4)\}$. Klaim $\forall (a, b) \in A \times B,\; (a + b \le 6)$ benar karena nilai maksimumnya $2 + 4 = 6$. Latihan: Evaluasi $\exists (a, b) \in A \times B,\; (a \cdot b = 5)$. Kunci: Salah, karena hasil kali yang mungkin hanya $\{3, 4, 6, 8\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satu kuantor atas pasangan (seluruhnya $\forall$ atau seluruhnya $\exists$); urutan kuantor campuran $\forall x\,\exists y$ vs $\exists y\,\forall x$ diserahkan ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas domain elemen tunggal Bab 2–4 ke domain pasangan berurut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $(1, 3)$ sama dengan $(3, 1)$ padahal urutan elemen pada pasangan berurut bersifat penting.</p>

  </details>

  <details>
  <summary><h3>B. Penyangkal dan saksi berupa pasangan (a, b)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa satu pasangan berurut $(a, b)$ bertindak sebagai satu saksi atau penyangkal utuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan pasangan saksi $(a, b) \in A \times B$ atau pasangan penyangkal untuk klaim dua variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klaim $\forall (x, y) \in \mathbb{R} \times \mathbb{R},\; (x + y)^2 = x^2 + y^2$; penyangkal $(x, y) = (1, 1)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(a, b) \in A \times B$ menyangkal $\forall (x, y) \in A \times B,\; R(x, y)$ tepat jika $R(a, b) = \bot$. Sumber: Hammack (2018), Bab 9.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $a \in A$ dan $b \in B$. 2) Substitusikan keduanya serentak ke ruas kiri dan kanan $R(a, b)$. 3) Tunjukkan ketidaksesuaian (penyangkal) atau kesesuaian (saksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyangkal $\forall (x, y) \in \mathbb{R}^2,\; (x + y)^2 = x^2 + y^2$ dengan $(1, 1)$: ruas kiri $(1+1)^2 = 4$, ruas kanan $1^2 + 1^2 = 2 \ne 4$. Latihan: Beri satu saksi untuk $\exists (a, b) \in \mathbb{N} \times \mathbb{N},\; (a^2 + b^2 = 25 \land a < b)$ (dengan $\mathbb{N}$ mulai dari $1$). Kunci: $(a, b) = (3, 4)$ karena $9 + 16 = 25$ dan $3 < 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada klaim pasangan sejenis; bukan klaim ketergantungan $y$ terhadap $x$ di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan matriks strategi Bab 6.E pada domain pasangan berurut.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyebutkan satu angka (mis. '$x = 1$') saat menyangkal klaim bervariabel pasangan $(x, y)$.</p>

  </details>

  <details>
  <summary><h3>C. Negasi kuantor atas pasangan berurut</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan aturan De Morgan kuantor secara langsung pada domain $A \times B$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan $\forall (x, y) \in A \times B,\; R(x, y)$ menjadi $\exists (x, y) \in A \times B,\; \neg R(x, y)$ dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <p>Perlakuan $(x, y)$ sebagai satu kesatuan variabel tunggal pada produk Kartesius; contoh sifat komutatif vs tak komutatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\neg(\forall (x, y) \in A \times B,\; R(x, y)) \equiv \exists (x, y) \in A \times B,\; \neg R(x, y)$ dan $\neg(\exists (x, y) \in A \times B,\; R(x, y)) \equiv \forall (x, y) \in A \times B,\; \neg R(x, y)$. Sumber: Epp (2020), Bab 3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pertahankan domain pasangan $(x, y) \in A \times B$. 2) Balik kuantor tunggalnya. 3) Negasikan isi predikat $R(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari $\forall (a, b) \in \mathbb{Z}^2,\; (a - b = b - a)$ adalah $\exists (a, b) \in \mathbb{Z}^2,\; (a - b \ne b - a)$ (benar, saksi $(2, 1)$). Latihan: Negasikan $\exists (x, y) \in \mathbb{R}^2,\; (x^2 + y^2 < 0)$. Kunci: $\forall (x, y) \in \mathbb{R}^2,\; (x^2 + y^2 \ge 0)$ (benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negasi kuantor berselang-seling $\neg(\forall x\,\exists y\, R(x,y))$ yang dibahas khusus di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 7–8 ke domain produk Kartesius.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan tanda kuantor saat menegasikan rumus satu-kuantor atas pasangan.</p>

  </details>

  <details>
  <summary><h3>D. Kaitan dengan diagonal dan simetri pada himpunan A × A</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan evaluasi klaim $\forall (x, y) \in A^2,\; (R(x, y) \to R(y, x))$ sebagai sifat simetri relasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sifat simetri dan antisimetri dasar dengan mencari pasangan penyangkal $(a, b)$.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat simetri: bila $(a, b) \in R$ maka wajib $(b, a) \in R$; contoh pada relasi '$=$', '$\le$', dan '$\mid$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu relasi $R \subseteq A \times A$ bersifat simetris tepat jika $\forall (x, y) \in A \times A,\; (R(x, y) \to R(y, x))$. Sumber: Rosen (2019), Bab 9.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menyangkal simetri, cari pasangan $(a, b) \in A^2$ dengan $R(a, b)$ benar tetapi $R(b, a)$ salah. 2) Untuk membuktikan simetri, ambil sembarang $(x, y)$ dengan $R(x, y)$ benar lalu turunkan $R(y, x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi '$\le$' pada $\mathbb{Z}$ tidak simetris karena pasangan $(1, 2)$ memenuhi $1 \le 2$ tetapi tidak memenuhi $2 \le 1$. Latihan: Tentukan apakah relasi $R = \{(1,2), (2,1), (3,3)\}$ pada $A = \{1, 2, 3\}$ simetris. Kunci: Ya, setiap $(x, y) \in R$ memiliki pasangan baliknya $(y, x) \in R$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai pengujian simetri sebagai contoh implikasi atas $A^2$; kelas ekuivalensi dan urutan parsial berada di cabang Relasi &amp; Fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan refleksivitas diagonal di Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangkal simetri dengan memakai pasangan diagonal $(a, a)$, padahal $(a, a)$ selalu memiliki balikan dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>E. Contoh aplikasi: koordinat dan kisi titik (grid)</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan domain pasangan berurut sebagai kisi titik $(x, y)$ di bidang Kartesius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai klaim $\forall$ dan $\exists$ pada himpunan titik kisi berhingga $G = \{0, 1, 2\} \times \{0, 1, 2\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Pembacaan visual: $\forall$ berarti seluruh 9 titik berwarna benar; $\exists$ berarti minimal 1 titik benar; garis/lingkaran sebagai himpunan kebenaran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kisi titik $m \times n$ memiliki tepat $mn$ pasangan koordinat yang masing-masing dapat diuji terhadap predikat geometris $R(x, y)$. Sumber: Hammack (2018), Bab 1.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gambar atau daftar $mn$ titik kisi. 2) Tandai titik yang memenuhi $R(x, y)$. 3) Nilai klaim sesuai kuantornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi $G = \{0, 1, 2\}^2$, klaim $\forall (x, y) \in G,\; (x + y \le 4)$ benar (nilai maks di $(2,2)$). Klaim $\exists (x, y) \in G,\; (x^2 + y^2 = 5)$ benar (saksi $(1,2)$ dan $(2,1)$). Latihan: Pada $G$, nilai $\exists! (x, y) \in G,\; (x + y = 4)$ dan sebutkan saksinya. Kunci: Benar, hanya titik $(2, 2)$ yang memenuhi $x + y = 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan penerapan visual ringan sebelum soal cerita di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan himpunan kebenaran Bab 15.A dengan koordinat pasangan Bab 16.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan titik sumbu $(0, y)$ atau $(x, 0)$ saat mendata kisi mulai dari $0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Soal Cerita Berkuantor dalam Berbagai Konteks</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca membaca pernyataan sehari-hari dalam berita, aturan sekolah, jadwal kerja, dan bisnis, lalu memformalkannya ke kuantor tunggal dan mengujinya.</p>

  <details>
  <summary><h3>A. Menganalisis klaim kebijakan dan peraturan sekolah</h3></summary>

  <p><strong>Catatan:</strong> Menguji apakah suatu aturan sekolah dilanggar oleh data absensi atau nilai nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan aturan sekolah ke $\forall x\, (A(x) \to B(x))$ dan menemukan siswa penyangkal pelanggaran aturan.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan kehadiran, ketuntasan nilai KKM, dan persyaratan mengikuti ujian; membedakan pelanggaran aturan (negasi $\forall$) dari kepatuhan penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu aturan universal $R \equiv \forall x \in S,\; P(x)$ dinyatakan dilanggar tepat jika ditemukan minimal satu subjek $c \in S$ dengan $\neg P(c)$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah teks aturan ke bentuk $\forall x \in S,\; (A(x) \to B(x))$. 2) Cek tabel data siswa. 3) Bila ada satu baris memenuhi $A$ tetapi gagal $B$, nyatakan aturan dilanggar dan sebut namanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan: 'Setiap siswa yang nilainya di bawah $75$ wajib mengikuti remedial'. Data: Rina ($70$, ikut remedial), Budi ($68$, tidak ikut), Sari ($82$, tidak ikut). Aturan dilanggar oleh Budi ($68 < 75$ namun tidak remedial); Sari bukan pelanggar. Latihan: Mengapa Dodi ($80$, ikut remedial) juga tidak melanggar aturan? Kunci: Karena anteseden $A(\text{Dodi})$ salah ($80 \not< 75$), sehingga implikasi tetap benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis satu aturan tunggal; konsistensi gabungan banyak aturan majemuk dipelajari di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.C dan Bab 10.A pada situasi keseharian nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai siswa yang lolos syarat ($A = \bot$) sebagai pelanggar atau penunjang bukti yang keliru.</p>

  </details>

  <details>
  <summary><h3>B. Mengevaluasi klaim iklan dan statistik sederhana</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca memeriksa kata kunci absolut ('semua', 'selalu', 'pasti', 'tidak pernah') pada klaim produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membongkar kelemahan klaim absolut menggunakan satu contoh penyangkal dan membedakannya dari klaim 'sebagian'.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan klaim 'semua pengguna puas' ($\forall$), 'ada pengguna puas' ($\exists$), dan 'tidak semua pengguna puas' ($\exists\neg$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim pemasaran absolut berbentuk $\forall$ secara logis jauh lebih rapuh daripada klaim eksistensial $\exists$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekstrak klaim inti dan kuantornya (eksplisit maupun tersirat). 2) Tentukan data minimal yang diperlukan untuk membuktikan atau menyangkal klaim tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Iklan menyebut 'Baterai selalu tahan minimal $10$ jam'. Jika 1 dari 50 unit pengujian hanya bertahan $8{,}5$ jam, klaim universalnya langsung gugur. Latihan: Jika ada 1 pengguna yang memberi bintang 5 dan 4 pengguna memberi bintang 2, nilai kebenaran (i) 'semua pengguna puas', (ii) 'ada pengguna puas', (iii) 'tidak ada pengguna puas'. Kunci: (i) Salah; (ii) Benar; (iii) Salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode sampling statistik, margin error, atau uji signifikansi ($p$-value).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan asimetri bukti Bab 6.E pada literasi informasi sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bantahan terhadap 'tidak semua puas' sama dengan 'semua tidak puas'.</p>

  </details>

  <details>
  <summary><h3>C. Jadwal transportasi dan jendela waktu</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan aturan keberangkatan, keterlambatan, dan ketersediaan kursi sebagai pernyataan berkuantor atas domain berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai pernyataan $\forall, \exists, \exists!$ pada tabel jadwal perjalanan nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Domain berhingga daftar perjalanan (mis. 5 jadwal bus); evaluasi syarat 'tiba sebelum 09.00', 'tarif di bawah Rp50.000', dan keunikan jadwal tercepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel jadwal $J = \{j_1, \dots, j_n\}$ berperan sebagai domain berhingga yang memungkinkan evaluasi eksak lewat pemindaian baris. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan pertanyaan dalam kuantor + predikat numerik waktu/biaya. 2) Saring baris yang memenuhi predikat. 3) Hitung $|T_P|$ untuk memutuskan nilai $\forall, \exists, \exists!$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal bus: B1 (tiba 08:30, Rp40.000), B2 (tiba 08:50, Rp45.000), B3 (tiba 09:15, Rp35.000). Klaim 'ada tepat satu bus tiba sebelum 08:45' benar (hanya B1). Latihan: Nilai 'semua bus bertarif di bawah Rp45.000 tiba setelah 08:45'. Kunci: Salah, penyangkal B1 (tarif Rp40.000 &lt; Rp45.000 tetapi tiba 08:30).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimisasi rute graf atau algoritma penjadwalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12.A (kuantor terbatas) dan Bab 15.D (kardinalitas $|T_P|$) pada data tabular.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membaca tanda batas '<' vs '<=' pada tarif atau waktu tempuh.</p>

  </details>

  <details>
  <summary><h3>D. Validasi kueri sederhana pada tabel data</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kesepadanan langsung antara kuantor logika dan kondisi penyaringan tabel/basis data (SQL `ALL`, `EXISTS`, `COUNT`).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pertanyaan bisnis atas tabel kecil ke pernyataan berkuantor dan memverifikasi hasilnya.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan: `EXISTS` / `COUNT(*) >= 1` $\leftrightarrow \exists$; `COUNT(*) == 1` $\leftrightarrow \exists!$; `NOT EXISTS (NOT P)` $\leftrightarrow \forall$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan baris tabel $R$, klaim universal $\forall r \in R,\; P(r)$ ekuivalen dengan kueri `SELECT * FROM R WHERE NOT P(r)` yang mengembalikan $0$ baris. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan tabel sebagai domain $R$. 2) Ubah syarat `WHERE` menjadi predikat $P(r)$. 3) Untuk menguji $\forall$, cari baris pelanggar (`NOT P`); untuk $\exists$, cari satu baris cocok (`P`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel Produk: P1 (stok 5), P2 (stok 0), P3 (stok 12). Cek $\forall p,\; \text{stok}(p) > 0$: kueri `stok <= 0` mengembalikan P2 (1 baris $\ne 0$), sehingga klaim universal salah. Latihan: Tentukan nilai $\exists! p,\; \text{stok}(p) > 10$. Kunci: Benar, hanya P3 (stok 12) yang memenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekadar memakai konsep baris tabel sebagai analogi; sintaksis SQL lanjutan (`JOIN`, `GROUP BY`, `HAVING`) berada di bidang Basis Data.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori negasi Bab 7.B dengan teknik debugging data nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kueri kosong `WHERE NOT P` menandakan kesalahan padahal justru membuktikan $\forall P$ benar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan integrasi multi-kuantor tunggal dari satu teks</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketajaman memilah beberapa pernyataan terpisah dalam satu paragraf soal cerita.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak 3–4 klaim independen ($\forall, \exists, \neg\exists, \exists!$) dari satu skenario dan menentukan mana yang benar/salah.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah dekomposisi paragraf menjadi kalimat atomik berkuantor; verifikasi silang antar-klaim agar konsisten.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kalimat dalam spesifikasi diuji secara independen terhadap domain dan fakta skenario yang sama. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pecah paragraf menjadi kalimat tunggal. 2) Formalisasi tiap kalimat secara terpisah. 3) Verifikasi seluruh klaim terhadap himpunan fakta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah tim terdiri atas 4 orang: Andi (Python), Bima (SQL), Citra (Python, SQL), Dika (Desain). Klaim (1) 'ada tepat satu anggota menguasai keduanya' benar (Citra); (2) 'tidak ada anggota menguasai Desain' salah (Dika). Latihan: Tentukan nilai 'semua anggota yang menguasai SQL juga menguasai Python'. Kunci: Salah, penyangkal Bima (menguasai SQL namun tidak Python).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada klaim terpisah satu-kuantor; pembuktian kesimpulan dari premis berada di Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pemanasan langsung menuju kajian kasus penuh Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua klaim yang seharusnya independen menjadi satu implikasi yang tidak diminta soal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus: Sistem Aturan dan Validasi Perpustakaan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep Buku 09 — domain, $\forall$, $\exists$, $\exists!$, kuantor terbatas, negasi tunggal, dan contoh penyangkal — untuk memodelkan serta mengaudit aturan perpustakaan nyata.</p>

  <details>
  <summary><h3>A. Menetapkan domain dan kamus predikat perpustakaan</h3></summary>

  <p><strong>Catatan:</strong> Merancang model domain yang bersih agar tidak terjadi tumpang tindih atau ambiguitas objek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan himpunan domain ($M$ anggota, $B$ buku) serta predikat dasar yang akan dipakai sepanjang studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan himpunan $M = \{\text{Ayu}, \text{Budi}, \text{Citra}, \text{Dodi}\}$ dan $B = \{\text{L1}, \text{L2}, \text{L3}, \text{R1}\}$ (R1 = referensi); predikat `Aktif(m)`, `Denda(m)`, `Referensi(b)`, `Tersedia(b)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi sistem dianggap terdefinisi baik (*well-defined*) apabila seluruh domain dan predikat memiliki ekstensi (himpunan kebenaran) yang tegas pada suatu keadaan sistem $S$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan himpunan anggota $M$ dan katalog buku $B$. 2) Definisikan predikat dasar sebagai himpunan bagian $M$ atau $B$. 3) Catat status terkini setiap objek dalam tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal pada hari Senin: `Aktif` $= \{\text{Ayu}, \text{Budi}, \text{Citra}\}$ (Dodi nonaktif), `Denda` $= \{\text{Budi}\}$, `Referensi` $= \{\text{R1}\}$, `Tersedia` $= \{\text{L1}, \text{L3}, \text{R1}\}$. Latihan: Tentukan himpunan anggota aktif yang bebas denda pada keadaan tersebut. Kunci: $\text{Aktif} \setminus \text{Denda} = \{\text{Ayu}, \text{Citra}\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan satu *snapshot* waktu (statis); perubahan transaksi seiring waktu berada di pemodelan sistem temporal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin penetapan domain Bab 4.A dan himpunan kebenaran Bab 15.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan buku dan anggota dalam satu domain tak bertipe tanpa predikat pembeda.</p>

  </details>

  <details>
  <summary><h3>B. Formalisasi aturan peminjaman dengan ∀ dan 'hanya'</h3></summary>

  <p><strong>Catatan:</strong> Mengubah teks tata tertib perpustakaan menjadi rumus universal yang ketat dan tidak ambigu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan aturan 'semua', 'hanya', dan 'tidak ada' pada tata tertib perpustakaan.</p>
  <h4>Poin bahasan</h4>
  <p>R1: 'Hanya anggota aktif yang boleh meminjam'; R2: 'Tidak ada buku referensi yang boleh dibawa pulang'; R3: 'Setiap anggota yang memiliki denda dibekukan sementara'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 'hanya $A$ boleh $B$' ditulis $\forall x,\; (B(x) \to A(x))$, sedangkan 'tidak ada $A$ yang $B$' ditulis $\forall x,\; (A(x) \to \neg B(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan subjek dan konsekuensi hukum di tiap aturan. 2) Pilih pola $\forall\to$, $\forall\to\neg$, atau arah terbalik untuk kata 'hanya'. 3) Pastikan domain setiap variabel sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R1 ditulis $\forall m \in M,\; (\text{BolehPinjam}(m) \to \text{Aktif}(m))$; R2 ditulis $\forall b \in B,\; (\text{Referensi}(b) \to \neg\text{BawaPulang}(b))$. Latihan: Formalisasi R4: 'Setiap buku yang tersedia dan bukan referensi boleh dipinjam'. Kunci: $\forall b \in B,\; ((\text{Tersedia}(b) \land \neg\text{Referensi}(b)) \to \text{BolehPinjamBuku}(b))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai aturan satu-kuantor; aturan bersarang seperti 'setiap anggota boleh meminjam maksimal 3 buku' berada di Buku 10/11.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10.A, 10.C, dan 10.D ke dalam satu spesifikasi konsisten.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik implikasi R1 sehingga salah berarti 'setiap anggota aktif wajib meminjam'.</p>

  </details>

  <details>
  <summary><h3>C. Mengaudit pelanggaran aturan lewat contoh penyangkal</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan negasi universal Bab 7 untuk membangun laporan audit pelanggaran otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kondisi pelanggaran ($\exists\neg$) dari aturan perpustakaan dan memverifikasinya terhadap data transaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pelanggaran R1: $\exists m \in M,\; (\text{Pinjam}(m) \land \neg\text{Aktif}(m))$; Pelanggaran R2: $\exists b \in B,\; (\text{Referensi}(b) \land \text{BawaPulang}(b))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu keadaan sistem dinyatakan tidak patuh (*non-compliant*) terhadap aturan universal $R$ jika dan hanya jika kondisi negasinya $\neg R$ bernilai benar. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Negasikan setiap aturan universal Bab 18.B menjadi bentuk eksistensial. 2) Cocokkan setiap kondisi negasi dengan log transaksi. 3) Laporkan semua saksi pelanggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika log mencatat Dodi (nonaktif) sedang meminjam `L2`, maka Dodi adalah saksi pelanggaran R1 ($\text{Pinjam}(\text{Dodi}) \land \neg\text{Aktif}(\text{Dodi})$). Latihan: Tulis kondisi pelanggaran untuk aturan R3 ('Setiap anggota berdenda dibekukan'). Kunci: $\exists m \in M,\; (\text{Denda}(m) \land \neg\text{Dibekukan}(m))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit kepatuhan terhadap aturan tunggal; resolusi konflik antar-aturan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.C dan Bab 7.C pada skenario audit nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa apakah `Dodi` meminjam buku dengan melupakan syarat bahwa dia juga harus `nonaktif`.</p>

  </details>

  <details>
  <summary><h3>D. Mengecek ketersediaan dan keunikan layanan dengan ∃ dan ∃!</h3></summary>

  <p><strong>Catatan:</strong> Memakai kuantor eksistensial dan keunikan untuk mengevaluasi pertanyaan layanan harian perpustakaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjawab pertanyaan 'apakah ada buku tersedia?', 'apakah hanya ada satu buku referensi?', dan negasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi Q1: $\exists b \in B,\; (\text{Tersedia}(b) \land \neg\text{Referensi}(b))$; Q2: $\exists! b \in B,\; \text{Referensi}(b)$; Q3: $\exists! m \in M,\; \text{Denda}(m)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim layanan ketersediaan dimodelkan dengan $\exists$, sedangkan klaim keberadaan tepat satu objek (seperti kepala perpustakaan atau buku referensi tunggal) dimodelkan dengan $\exists!$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terjemahkan pertanyaan layanan ke $\exists$ atau $\exists!$. 2) Bentuk himpunan kebenaran $T$ pada snapshot Bab 18.A. 3) Bandingkan $|T|$ dengan syarat ($\ge 1$ atau $= 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari snapshot Bab 18.A, $T_{\text{Q1}} = \{\text{L1}, \text{L3}\}$ ($|T| = 2 \ge 1$), sehingga Q1 benar; $T_{\text{Q2}} = \{\text{R1}\}$ ($|T| = 1$), sehingga Q2 benar. Latihan: Tentukan nilai Q3 ('hanya ada tepat satu anggota berdenda') dan bagaimana jika Citra juga terkena denda? Kunci: Semula benar ($T = \{\text{Budi}\}$); jika Citra ikut berdenda, $T = \{\text{Budi}, \text{Citra}\}$ ($|T| = 2$), sehingga Q3 menjadi salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kueri statis satu variabel; laporan agregasi bulanan di luar cakupan logika predikat dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3.C, Bab 3.D, dan Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Q1 menjadi salah hanya karena ada 2 buku non-referensi yang tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan audit sistem dan transisi ke Buku 10</h3></summary>

  <p><strong>Catatan:</strong> Merangkum hasil verifikasi penuh sistem perpustakaan serta menunjukkan batas alami yang memicu kebutuhan kuantor bersarang (Buku 10).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan status akhir aturan ($\forall, \exists, \exists!$) dan mengenali aturan lanjutan yang membutuhkan kuantor bersarang.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist 4 aturan + 3 kueri layanan; identifikasi kebutuhan baru: 'setiap anggota aktif sedang meminjam setidaknya satu buku' ($\forall m\,\exists b$) sebagai pengantar Buku 10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan menyatakan hubungan lintas dua domain berbeda secara bersamaan ('setiap $m$ terkait ke suatu $b$') menandai batas kuantor tunggal dan awal kuantor bersarang. Sumber: Magnus dkk. (2025), *forall x: Calgary*, Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekap seluruh status lulus/gagal aturan Bab 18.B–D. 2) Identifikasi kalimat kebutuhan baru yang memiliki lebih dari satu kata kuantifikasi. 3) Serahkan pemodelannya ke Buku 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'tidak ada buku yang dipinjam oleh lebih dari satu anggota' dan 'setiap anggota aktif meminjam minimal satu buku' masing-masing memerlukan $\ge 2$ kuantor. Latihan: Klasifikasikan dua kalimat ini — (i) 'Ada buku referensi yang rusak', (ii) 'Setiap rak menyimpan setidaknya satu buku referensi' — mana yang cukup dengan Buku 09 dan mana yang butuh Buku 10? Kunci: (i) cukup 1 kuantor (Buku 09); (ii) butuh 2 kuantor bersarang $\forall r\,\exists b$ (Buku 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 09 secara tuntas dan menetapkan batas transisi bersih ke Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju <strong>Buku 10</strong> (*Kuantor Bersarang dan Negasi Kalimat Berkuantor*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan aturan dua-domain kompleks ke dalam satu kuantor tunggal sehingga kehilangan ketepatan makna.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed.). Cengage Learning. (Bab 3.1–3.3, 4.1–4.2)</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (3rd ed.). Virginia Commonwealth University. https://richardhammack.github.io/BookOfProof/Main.pdf (Bab 1, 2.7–2.9, 4, 7–9)</li>
  <li>Huth, M., &amp; Ryan, M. (2004). <em>Logic in Computer Science: Modelling and Reasoning about Systems</em> (2nd ed.). Cambridge University Press. (Bab 2.1–2.2)</li>
  <li>Magnus, P. D., Button, T., Thomas-Bolduc, A., &amp; Zach, R. (2025). <em>forall x: Calgary. An Introduction to Formal Logic</em>. Open Logic Project. https://forallx.openlogicproject.org/ (Bab 23–27)</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. (Bab 1.4, 1.8, 2.1–2.2, 9.1, 9.3)</li>
</ul>
