<h1>Implikasi dan Biimplikasi</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas implikasi ($p \to q$) dan biimplikasi ($p \leftrightarrow q$) secara mendalam: tabel kebenaran, kasus anteseden salah (benar secara hampa), konvers, invers, dan kontraposisi, ekuivalensi implikasi dengan kontraposisinya, syarat perlu dan cukup, ungkapan 'hanya jika', negasi implikasi menjadi $p \land \neg q$, rangkaian implikasi, serta kajian kasus jaminan produk. Pembahasan operator dasar negasi, konjungsi, dan disjungsi berada di <em>Buku 03</em>; ekuivalensi logis menyeluruh berada di <em>Buku 06</em>; aturan inferensi formal berada di <em>Buku 12</em>; pola argumen keliru berada di <em>Buku 31</em>; serta pembahasan kuantor formal berada di <em>rumpun 02</em>.</p>

<p><strong>Konvensi Notasi:</strong> Proposisi atomik ditulis $p, q, r$. Nilai kebenaran dinyatakan dalam pasangan <strong>B</strong> (Benar) dan <strong>S</strong> (Salah). Simbol implikasi adalah $\to$ dan simbol biimplikasi adalah $\leftrightarrow$.</p>

<p><strong>Daftar Sumber Utama:</strong></p>
<ul>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill. (<a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">PDF</a>)</li>
  <li>Stanford Encyclopedia of Philosophy. <em>Propositional Logic</em> &amp; <em>Classical Logic</em>. (<a href="https://plato.stanford.edu/entries/logic-propositional/">SEP Propositional</a>, <a href="https://plato.stanford.edu/entries/logic-classical/">SEP Classical</a>)</li>
  <li>University of Portland (Wootton). <em>Section 1.2: Conditional Statements</em>. (<a href="http://faculty.up.edu/wootton/discrete/section1.2.pdf">PDF</a>)</li>
  <li>Philadelphia University (Taye). <em>Chapter 1: Logic and Proofs</em>. (<a href="https://www.philadelphia.edu.jo/academics/mtaye/uploads/Ch%201-Logic%20and%20Proofs.pdf">PDF</a>)</li>
  <li>Stanford CS103. <em>Mathematical Logic Lecture 05</em>. (<a href="https://web.stanford.edu/class/archive/cs/cs103/cs103.1156/lectures/05/Slides05.pdf">PDF</a>)</li>
  <li>Lumen Learning. <em>DeMorgan's Laws</em>. (<a href="https://courses.lumenlearning.com/waymakermath4libarts/chapter/demorgans-laws/">Web</a>)</li>
</ul>

<details>
<summary><h2>Bab 1: Implikasi dan arahnya</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan pernyataan kondisional (implikasi $p \to q$), peran anteseden dan konsekuen, sifat tidak komutatif (arah panah menentukan makna), serta alasan implikasi dipakai untuk memodelkan janji, aturan, dan pernyataan 'jika–maka'.</p>
  <details>
  <summary><h3>A. Pengertian implikasi, anteseden, dan konsekuen</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan struktur dasar kalimat 'jika $p$, maka $q$' beserta istilah baku kedua bagiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi anteseden (hipotesis) dan konsekuen (kesimpulan) pada berbagai kalimat bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi standar $p \to q$ dibaca 'jika $p$, maka $q$' atau '$p$ berimplikasi $q$'.</li>
    <li>Bagian $p$ disebut anteseden/hipotesis/sebab logis; bagian $q$ disebut konsekuen/kesimpulan.</li>
    <li>Analogi kontrak/janji untuk memahami kapan suatu aturan dilanggar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $p \to q$ adalah proposisi majemuk yang menyatakan bahwa setiap kali $p$ bernilai B, maka $q$ tidak boleh bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membedah kalimat bersyarat: pisahkan klausa pengantar syarat (anteseden $p$) dari klausa akibat/janji yang dijanjikan (konsekuen $q$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 'Jika saklar ditutup, maka lampu menyala', $p$ = 'saklar ditutup' (anteseden) dan $q$ = 'lampu menyala' (konsekuen), ditulis $p \to q$. Latihan: Tentukan anteseden dan konsekuen dari kalimat 'Budi lulus ujian jika ia belajar tekun'!</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas implikasi material klasik, bukan hubungan sebab-akibat fisik/kausalitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan operator dasar Buku 03 menuju pernyataan bersyarat. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menganggap kalimat pertama yang muncul dalam teks pasti menjadi anteseden (padahal pada '$q$ jika $p$', $p$ tetap berada di belakang).</p>
  </details>
  <details>
  <summary><h3>B. Arah panah: mengapa $p \to q$ tidak sama dengan $q \to p$</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan sifat tidak komutatif pada operator implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dengan contoh nyata bahwa membalik arah panah implikasi mengubah kebenaran pernyataan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konjungsi dan disjungsi bersifat komutatif, tetapi implikasi TIDAK komutatif.</li>
    <li>Contoh klasik geometri: persegi $\to$ persegi panjang (B), sedangkan persegi panjang $\to$ persegi (S).</li>
    <li>Risiko membalik arah aturan dalam penalaran sehari-hari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakkomutatifan implikasi berarti secara umum $p \to q \not\equiv q \to p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah arah panah dapat dibalik, cari satu contoh konkret yang membuat $q$ bernilai B tetapi $p$ bernilai S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika suatu bangun adalah persegi, maka keempat sudutnya siku-siku' bernilai B. Arah sebaliknya 'Jika keempat sudut suatu bangun siku-siku, maka ia adalah persegi' bernilai S karena bisa berupa persegi panjang bukan persegi. Latihan: Tentukan nilai kebenaran kedua arah dari pernyataan '$x = 3 \to x^2 = 9$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Istilah formal untuk $q \to p$ (konvers) dibahas tuntas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan pembalikan syarat yang menjadi ciri argumen keliru (Buku 31). (Sumber: University of Portland, Section 1.2: Conditional Statements).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila 'jika $p$ maka $q$' benar, maka otomatis 'jika $q$ maka $p$' juga benar.</p>
  </details>
  <details>
  <summary><h3>C. Padanan kalimat: jika, bila, apabila, setiap kali, maka</h3></summary>
  <p><strong>Catatan:</strong> Mengenali beragam ungkapan bahasa Indonesia yang seluruhnya bermakna $p \to q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan posisi kata 'jika' di awal maupun di tengah kalimat ke arah panah yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi awal: 'Jika $p$, maka $q$' $\to p \to q$.</li>
    <li>Posisi tengah: '$q$ jika $p$' $\to p \to q$ (arah panah tetap dari $p$ ke $q$).</li>
    <li>Sinonim umum: *bila, apabila, manakala, andaikata, setiap kali*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'jika' (<em>if</em>) selalu menempel tepat di depan <strong>anteseden</strong> ($p$), terlepas dari posisinya di awal atau di tengah kalimat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aman: cari klausa yang langsung mengikuti kata 'jika/bila/apabila', jadikan itu $p$, lalu jadikan klausa sisanya $q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Lampu taman menyala apabila hari mulai gelap'. Klausa tepat sesudah 'apabila' adalah 'hari mulai gelap' ($p$), sehingga simbolnya $p \to q$ (gelap $\to$ menyala). Latihan: Formalisasikan 'Angka $n$ habis dibagi $2$ bila digit terakhirnya genap'!</p>
  <h4>Batas Cakupan</h4>
  <p>Ungkapan 'hanya jika' (<em>only if</em>) memiliki arah berbeda dan dibahas khusus di Subbab 1.D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan penerjemahan kalimat dari Buku 03 Bab 12–13. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'lampu menyala $\to$ hari gelap' hanya karena klausa lampu berada di bagian depan kalimat.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan '$p$ jika $q$' dan '$p$ hanya jika $q$'</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi jebakan bahasa paling umum dalam menerjemahkan implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara tepat arah panah pada frasa 'jika' dibanding 'hanya jika'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'$p$ jika $q$' berarti $q \to p$ ($q$ adalah anteseden).</li>
    <li>'$p$ hanya jika $q$' berarti $p \to q$ ($q$ adalah konsekuen/syarat wajib).</li>
    <li>Alasan logis: jika $q$ gagal terjadi, maka $p$ mustahil terjadi ($\neg q \to \neg p \equiv p \to q$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frasa '$p$ hanya jika $q$' (<em>$p$ only if $q$</em>) menyatakan bahwa $q$ mutlak diperlukan agar $p$ dapat benar; secara logis ditulis $p \to q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua arah: 'jika' menarik panah MASUK dari klausa belakang ke depan ($q \to p$); 'hanya jika' menarik panah KELUAR dari klausa depan ke belakang ($p \to q$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kamu dapat lulus ujian hanya jika nilai akhirmu $\ge 70$'. Nilai $< 70$ membuat lulus mustahil, sehingga bentuknya $\text{lulus} \to (\text{nilai} \ge 70)$. Bandingkan dengan 'Kamu lulus jika nilai $\ge 70$': $(\text{nilai} \ge 70) \to \text{lulus}$. Latihan: Tentukan arah panah untuk 'Bangun itu adalah persegi hanya jika keempat sisinya sama panjang'!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan menjadi 'jika dan hanya jika' dibahas lengkap pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama konsep syarat perlu dan syarat cukup di Bab 8. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, Sec. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis '$p$ hanya jika $q$' sebagai $q \to p$ karena terkecoh kata 'jika'.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas operator implikasi terhadap $\neg, \land, \lor$</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan posisi $\to$ dalam tangga urutan pengerjaan lambang logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan memberi tanda kurung pada ekspresi campuran yang memuat $\to$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hierarki terbaru: `( )` $\to$ `¬` $\to$ `∧` $\to$ `∨` $\to$ `→`.</li>
    <li>Implikasi memiliki prioritas lebih rendah daripada $\neg, \land, \lor$.</li>
    <li>Contoh pembeda: $p \land q \to r$ dibaca $(p \land q) \to r$, bukan $p \land (q \to r)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konvensi standar logika proposisional, implikasi dievaluasi sesudah negasi, konjungsi, dan disjungsi (kecuali ada tanda kurung lain).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan dulu seluruh blok di sebelah kiri panah dan di sebelah kanan panah, baru kerjakan operator $\to$ paling akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi $\neg p \lor q \to r$ dibaca $((\neg p) \lor q) \to r$. Saat $p$=B, $q$=S, $r$=S: kiri $(\text{S} \lor \text{S}) = \text{S}$, sehingga $\text{S} \to \text{S} = \text{B}$. Latihan: Sisipkan tanda kurung penuh pada $p \to q \land \neg r$!</p>
  <h4>Batas Cakupan</h4>
  <p>Prioritas biimplikasi ($\leftrightarrow$) berada tepat di bawah $\to$ dan dibahas di Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aturan presedensi dari Buku 03 Bab 9. (Sumber: University of Portland, Section 1.2: Conditional Statements, Remark 1.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan $q \to r$ sebelum menggabungkan $\land$ pada ekspresi tanpa kurung $p \land q \to r$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tabel kebenaran implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan konstruksi tabel kebenaran 4 baris untuk $p \to q$, membedah satu-satunya baris bernilai Salah (B $\to$ S = S), membuktikan ekuivalensi material $p \to q \equiv \neg p \lor q$, serta melatih penyusunan tabel dengan kolom bantu negasi.</p>
  <details>
  <summary><h3>A. Tabel kebenaran 4 baris baku untuk $p \to q$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan standar BB–BS–SB–SS untuk implikasi material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi dan menghafal keempat nilai kebenaran $p \to q$ dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1 (BB): B $\to$ B = B.</li>
    <li>Baris 2 (BS): B $\to$ S = S (satu-satunya baris Salah).</li>
    <li>Baris 3 (SB): S $\to$ B = B.</li>
    <li>Baris 4 (SS): S $\to$ S = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $p \to q$ bernilai S <strong>jika dan hanya jika</strong> anteseden $p$ bernilai B dan konsekuen $q$ bernilai S secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ingat cepat: hanya janji yang syaratnya terpenuhi namun akibatnya diingkari (B $\to$ S) yang bernilai Salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Janji guru: 'Jika kamu juara 1, maka kamu dapat piala'. Jika Andi juara 1 (B) tapi tidak diberi piala (S), guru melanggar janji ($B \to S = S$). Latihan: Tentukan nilai kebenaran 'Jika $2+2=4$, maka $3$ adalah bilangan genap'!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam mengapa baris SB dan SS bernilai B dikhususkan pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pembuktian seluruh tabel di Bab 4, 5, 10, dan 16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi baris SB dan SS sebagai S karena terbawa intuisi sebab-akibat biasa.</p>
  </details>
  <details>
  <summary><h3>B. Analogi janji dan kondisi pelanggaran tunggal (B $\to$ S)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan contoh kontrak kehidupan nyata untuk menguji setiap baris tabel implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan alasan logis setiap baris tabel kebenaran implikasi tanpa sekadar menghafal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario janji: 'Jika nilai ulangan di atas 90, saya mentraktir makan siang'.</li>
    <li>Kapan pembuat janji terbukti berbohong? Hanya saat nilai ulangan di atas 90 tetapi tidak mentraktir makan siang.</li>
    <li>Ketiga keadaan lain tidak melanggar janji sehingga tetap dianggap Benar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi pemalsu (<em>falsifying case</em>) implikasi $p \to q$ bersifat tunggal, yaitu pasangan $(p, q) = (\text{B}, \text{S})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap kasus nyata dengan pertanyaan: 'Apakah janji tersebut resmi dilanggar?' Jika ya $\to$ S; jika tidak $\to$ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika saldo mencukupi, transaksi berhasil'. Saldo cukup (B) tetapi transaksi gagal (S) berarti sistem rusak (S). Saldo kurang (S) dan transaksi gagal (S) berarti sistem bekerja wajar (B). Latihan: Tentukan pada kondisi manakah aturan 'Jika baterai $< 10\%$, layar meredup' terbukti rusak!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup janji bersyarat dua arah (dibahas pada Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi sebelum membedah negasi implikasi di Bab 10. (Sumber: University of Portland, Section 1.2, Example 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai aturan 'Jika baterai $< 10\%$, layar meredup' rusak ketika baterai $80\%$ dan layar kebetulan meredup karena pengguna menekannya.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi material: $p \to q \equiv \neg p \lor q$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan operator baru $\to$ dengan operator dasar Buku 03 ($\neg$ dan $\lor$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lewat tabel 4 baris bahwa $p \to q$ identik dengan $\neg p \lor q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung kolom bantu $\neg p$ = (S, S, B, B).</li>
    <li>Menghitung kolom $\neg p \lor q$ = (B, S, B, B).</li>
    <li>Mencocokkan baris demi baris dengan kolom $p \to q$ = (B, S, B, B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi material dapat selalu ditulis ulang tanpa panah menggunakan disjungsi: $p \to q \equiv \neg p \lor q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus konversi cepat: negasikan bagian kiri panah, ganti $\to$ menjadi $\lor$, dan biarkan bagian kanan tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Jika tidak ada tiket, kamu dilarang masuk' ($\neg t \to \neg m$) dapat diubah menjadi $\neg(\neg t) \lor \neg m \equiv t \lor \neg m$ ('Kamu punya tiket atau dilarang masuk'). Latihan: Ubah ekspresi $p \to \neg q$ menjadi bentuk disjungsi tanpa panah!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan keluarga ekuivalensi lengkap berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan hukum negasi implikasi di Bab 10. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda bagian kiri sehingga menulis $p \to q \equiv p \lor q$.</p>
  </details>
  <details>
  <summary><h3>D. Tabel kebenaran untuk implikasi bernegasi: $\neg p \to q$ dan $p \to \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel 4 baris ketika salah satu sisi panah memuat negasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan baris tunggal bernilai S pada keempat variasi kombinasi negasi implikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel $\neg p \to q$: salah hanya saat $\neg p$=B ($p$=S) dan $q$=S (baris 4: SS).</li>
    <li>Tabel $p \to \neg q$: salah hanya saat $p$=B dan $\neg q$=S ($q$=B, baris 1: BB).</li>
    <li>Tabel $\neg p \to \neg q$: salah hanya saat $p$=S dan $q$=B (baris 3: SB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mencari baris Salah tunggal dari implikasi bernegasi mana pun, cukup cari kondisi yang membuat <strong>kiri = B</strong> dan <strong>kanan = S</strong>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kolom bantu untuk sisi kiri dan kanan yang bernegasi, lalu isi S hanya saat `(kiri=B, kanan=S)`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\neg p \to \neg q$: baris 1 (BB): S$\to$S=B; baris 2 (BS): S$\to$B=B; baris 3 (SB): B$\to$S=S; baris 4 (SS): B$\to$B=B. Latihan: Tentukan satu-satunya baris bernilai S pada tabel $p \to \neg q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan formal $\neg p \to \neg q$ sebagai invers dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kecepatan sebelum masuk tabel gabungan Bab 16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah melihat kolom $q$ asli alih-alih kolom bantu $\neg q$ saat mencari kasus B $\to$ S.</p>
  </details>
  <details>
  <summary><h3>E. Tabel kebenaran implikasi dengan operan majemuk</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi implikasi yang anteseden atau konsekuennya berupa konjungsi/disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel 4–8 baris untuk bentuk seperti $(p \land q) \to r$ atau $p \to (q \lor r)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $(p \land q) \to r$: salah hanya saat $p$=B, $q$=B, $r$=S.</li>
    <li>Evaluasi $p \to (q \lor r)$: salah hanya saat $p$=B, $q$=S, $r$=S.</li>
    <li>Pentingnya menyusun kolom bantu sebelum kolom panah akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $(p \land q) \to r$, syarat majemuk di sisi kiri harus seluruhnya B sementara $r$ bernilai S untuk menghasilkan S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan kolom `(p ∧ q)` atau `(q ∨ r)` lebih dulu, lalu terapkan aturan B $\to$ S = S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel 8 baris $(p \land q) \to r$, terdapat 7 baris B dan hanya 1 baris S, yakni baris ke-2 ($p$=B, $q$=B, $r$=S). Latihan: Berapa baris bernilai S pada tabel 8 baris $p \to (q \lor r)$, dan baris manakah itu?</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan komprehensif tabel campuran disediakan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis syarat gabungan di Bab 12 dan Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $(p \land q) \to r$ bernilai S jika hanya $p$ yang B dan $r$ yang S (padahal $p \land q$ masih S, sehingga hasil S $\to$ S = B).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Implikasi dengan anteseden salah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus fenomena yang paling sering membingungkan pemula: mengapa $p \to q$ selalu bernilai Benar apabila anteseden $p$ bernilai Salah (<em>vacuously true</em> / benar secara hampa), baik saat $q$ Benar maupun $q$ Salah.</p>
  <details>
  <summary><h3>A. Pengertian benar secara hampa (vacuously true)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kebenaran hampa saat syarat pemicu tidak pernah terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami makna logis mengapa S $\to$ B dan S $\to$ S keduanya bernilai B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi *vacuously true*: implikasi benar semata-mata karena antesedennya Salah.</li>
    <li>Aturan tersebut tidak pernah terpicu, sehingga tidak pernah dilanggar.</li>
    <li>Contoh kalimat klasik matematika yang tidak memiliki contoh penyangkal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu implikasi $p \to q$ dikatakan <em>benar secara hampa</em> (<em>vacuously true</em>) apabila $p$ bernilai S, sehingga nilai kebenaran $q$ tidak lagi memengaruhi hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika diketahui $p = \text{S}$, langsung simpulkan $p \to q = \text{B}$ tanpa perlu memeriksa apakah $q$ bernilai B atau S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika suatu bilangan prima lebih besar dari $2$ bersifat genap, maka $1 = 0$'. Karena tidak ada bilangan prima $> 2$ yang genap ($p$=S), kalimat bersyarat ini bernilai B secara hampa! Latihan: Tentukan nilai kebenaran 'Jika $1+1=5$, maka bulan terbuat dari besi'!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika proposisional klasik; tidak membahas logika relevansi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari alasan mengapa himpunan kosong adalah himpunan bagian dari semua himpunan (Buku 23). (Sumber: University of Portland, Section 1.2, Remark 1.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kalimat 'Jika $1+1=5$, maka $2+2=9$' sebagai Salah hanya karena kedua klausa tunggalnya sama-sama Salah.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa teorema matematika tetap benar untuk kasus yang tak memenuhi hipotesis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fungsi penting aturan S $\to$ B = B dan S $\to$ S = B pada generalisasi teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami bahwa bila S $\to$ q bernilai S, seluruh teorema matematika umum akan runtuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh teorema: 'Jika $n$ adalah kuadrat sempurna, maka $n$ bukan bilangan prima'.</li>
    <li>Uji $n = 3$ (SS): bukan kuadrat sempurna, dan memang prima (S $\to$ S = B).</li>
    <li>Uji $n = 6$ (SB): bukan kuadrat sempurna, dan bukan prima (S $\to$ B = B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan bersyarat umum harus bernilai B untuk seluruh nilai substitusi variabel, termasuk nilai yang gagal memenuhi hipotesis awalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan beberapa angka acak ke hipotesis dan kesimpulan; selama tidak ada angka yang menghasilkan `(B → S)`, pernyataan tetap sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teorema 'Jika $x > 5$, maka $x^2 > 25$' harus benar untuk semua $x$. Saat $x = -6$, $p$ ('$-6 > 5$') = S dan $q$ ('$36 > 25$') = B (S $\to$ B = B). Saat $x = 2$, keduanya S (S $\to$ S = B). Latihan: Uji teorema tersebut untuk $x = 5$!</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantor universal formal ($\forall x$) yang mengikat contoh ini dibahas di rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan implikasi material dengan pemakaiannya di Bab 9. (Sumber: University of Portland, Section 1.2, Example 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka nilai $x = -6$ adalah contoh penyangkal bagi pernyataan 'Jika $x > 5$, maka $x^2 > 25$'.</p>
  </details>
  <details>
  <summary><h3>C. Uji pelanggaran janji dan aturan hukum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep benar hampa dengan kepatuhan aturan di sekolah atau perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan aturan yang dipatuhi secara aktif dari aturan yang tidak terlanggar karena syaratnya tak terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan sekolah: 'Jika terlambat $> 15$ menit, siswa melapor ke guru piket'.</li>
    <li>Siswa datang tepat waktu ($p$=S) dan tidak melapor ($q$=S): patuh (B).</li>
    <li>Siswa datang tepat waktu ($p$=S) tetapi tetap melapor untuk urusan lain ($q$=B): tidak melanggar aturan (B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam hukum dan administrasi, aturan bersyarat $p \to q$ dipatuhi selama tidak ditemukan kasus $(p=\text{B}, q=\text{S})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan seseorang melanggar aturan, wajib dibuktikan dua hal sekaligus: syarat pemicu terpenuhi ($p$=B) DAN kewajiban diabaikan ($q$=S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengumuman: 'Jika nilai di bawah $60$, wajib ikut remedial'. Siswa bernilai $85$ ($p$=S) yang iseng tetap ikut latihan remedial ($q$=B) tidak melanggar aturan (S $\to$ B = B). Latihan: Mengapa panitia tidak dapat menghukum siswa yang bernilai $75$ dan tidak ikut remedial?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implikasi moral atau keadilan di luar struktur logika aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam kajian kasus jaminan produk di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuduh seseorang 'melanggar aturan' pada kasus S $\to$ B padahal kewajibannya memang tidak melarang $q$ terjadi.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari salah paham antara implikasi material dan sebab-akibat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa logika klasik membolehkan anteseden dan konsekuen yang tidak berkaitan makna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami perbedaan implikasi material (fungsi-kebenaran) dari kausalitas ilmiah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi material hanya menilai kombinasi B/S tanpa menuntut hubungan sebab-akibat fisik.</li>
    <li>Contoh absurd tapi sah secara klasik: 'Jika $2$ ganjil, maka ibu kota Indonesia di Bulan' (S $\to$ S = B).</li>
    <li>Mengapa pembatasan ini justru membuat matematika eksak dan mudah diautomasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi material ($p \to q$) bersifat <em>truth-functional</em>: nilai kebenarannya tidak bergantung pada keterkaitan topik antara $p$ dan $q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengerjakan soal logika formal, abaikan apakah kedua kalimat berhubungan di dunia nyata; fokus murni pada nilai B/S masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'Jika Jakarta di Kalimantan, maka $3 + 4 = 7$' bernilai B karena $p$=S dan $q$=B (S $\to$ B = B), meski tidak ada hubungan geografis dengan aritmetika. Latihan: Tentukan nilai kebenaran 'Jika $5$ genap, maka air membeku pada $0^\circ\text{C}$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Logika kausal dan modal berada jauh di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali sifat *truth-functionality* dari Buku 03 Bab 1.E. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari 'alasan ilmiah' di balik pernyataan bersyarat absurd lalu menjawab S.</p>
  </details>
  <details>
  <summary><h3>E. Contoh pernyataan bersyarat yang selalu benar pada program komputer</h3></summary>
  <p><strong>Catatan:</strong> Melihat penerapan nyata aturan S $\to$ q = B pada kode penjaga (*guard condition*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa blok `if false:` dalam kode selalu lolos tanpa pernah memicu kesalahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola `if (penyebut != 0) then hitung`: saat penyebut = 0, aturan tidak terpicu sehingga aman.</li>
    <li>Jaminan spesifikasi *precondition → postcondition*: bila prasyarat salah, spesifikasi tidak mengikat.</li>
    <li>Penggunaan contoh sederhana tanpa kode rumit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam spesifikasi perangkat lunak, kontrak `precondition → postcondition` dianggap terpenuhi secara hampa apabila masukan melanggar prasyarat awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu apakah prasyarat bernilai S; jika S, sistem bebas tidak menjalankan akibat yang dijanjikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Spesifikasi fungsi: 'Jika masukan $n \ge 0$, maka keluaran adalah akar kuadrat real'. Jika pengguna memasukkan $n = -4$ ($p$=S), fungsi mengembalikan pesan error tanpa dianggap melanggar kontrak. Latihan: Beri satu contoh syarat `if` lain yang aman secara hampa saat kondisi awalnya Salah!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman lanjutan atau verifikasi formal perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori logika murni dengan praktik komputasi dasar. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut sebuah fungsi mematuhi janji keluaran bahkan ketika masukan sudah melanggar prasyarat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konvers invers dan kontraposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tiga bentuk turunan dari implikasi $p \to q$: konvers ($q \to p$), invers ($\neg p \to \neg q$), dan kontraposisi ($\neg q \to \neg p$), lengkap dengan tabel perbandingan 4 baris dan cara membentuknya dari kalimat bahasa Indonesia.</p>
  <details>
  <summary><h3>A. Membentuk konvers ($q \to p$) dari implikasi asal</h3></summary>
  <p><strong>Catatan:</strong> Membalik posisi anteseden dan konsekuen tanpa menambahkan negasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis konvers suatu implikasi dan memeriksa bahwa nilai kebenarannya belum tentu sama dengan asalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konvers dari $p \to q$ adalah $q \to p$.</li>
    <li>Perubahan posisi murni (tukar tempat kiri dan kanan panah).</li>
    <li>Contoh kasus di mana asal B tetapi konvers S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvers (<em>converse</em>) dari implikasi $p \to q$ adalah pernyataan bersyarat $q \to p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: identifikasi $p$ (sebelum panah) dan $q$ (sesudah panah), lalu tukar posisinya menjadi '$q \to p$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asal: 'Jika bilangan bulat habis dibagi 6, maka bilangan itu genap' ($p \to q$). Konvers: 'Jika bilangan itu genap, maka habis dibagi 6' ($q \to p$). Konvers ini S pada contoh $n=4$ (genap tetapi tidak habis dibagi 6). Latihan: Tuliskan konvers dari 'Jika suhu air $100^\circ\text{C}$ pada tekanan 1 atm, maka air mendidih' dan tentukan apakah konversnya B atau S!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvers pada pernyataan biimplikasi (yang otomatis selalu sama).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan invers (Subbab 4.B) dan kontraposisi (Subbab 4.C). (Sumber: Philadelphia University, Ch 1: Logic and Proofs, p. 23–24).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konvers pasti memiliki nilai kebenaran sama dengan implikasi asalnya.</p>
  </details>
  <details>
  <summary><h3>B. Membentuk invers ($\neg p \to \neg q$) dan bedanya dengan negasi</h3></summary>
  <p><strong>Catatan:</strong> Menegasikan kedua sisi panah tanpa menukar posisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk invers serta membedakannya secara tegas dari negasi implikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi invers dari $p \to q$ adalah $\neg p \to \neg q$.</li>
    <li>Peringatan penting: invers BUKAN negasi dari $p \to q$ (negasi adalah $p \land \neg q$, Bab 10).</li>
    <li>Contoh konkret asal B tetapi invers S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers (<em>inverse</em>) dari implikasi $p \to q$ adalah $\neg p \to \neg q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: biarkan posisi kiri dan kanan tetap, lalu negasikan masing-masing sisi (gunakan involusi jika sudah ada $\neg$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asal: 'Jika $x$ adalah bilangan persegi, maka $x \ge 0$' ($p \to q$, B). Invers: 'Jika $x$ bukan bilangan persegi, maka $x < 0$' ($\neg p \to \neg q$, S karena $x = 3$ bukan persegi tetapi $3 \ge 0$). Latihan: Bentuk invers dari 'Jika tidak hujan, saya bersepeda' ($\neg p \to q$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan hukum De Morgan untuk negasi sejati dikhususkan pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah kaprah antara operasi invers dan negasi. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, p. 24).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis invers $\neg p \to \neg q$ ketika soal meminta 'negasi dari $p \to q$'.</p>
  </details>
  <details>
  <summary><h3>C. Membentuk kontraposisi ($\neg q \to \neg p$)</h3></summary>
  <p><strong>Catatan:</strong> Menukar posisi sekaligus menegasikan kedua sisi panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kontraposisi secara tepat untuk implikasi positif maupun bernegasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kontraposisi dari $p \to q$ adalah $\neg q \to \neg p$.</li>
    <li>Dua langkah serentak: tukar tempat (konvers) lalu negasikan keduanya (invers dari konvers).</li>
    <li>Contoh konkret yang selalu konsisten dengan nilai kebenaran asalnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontraposisi (<em>contrapositive</em>) dari implikasi $p \to q$ adalah $\neg q \to \neg p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: 1) Tukar $p$ dan $q$ menjadi $q \to p$. 2) Negasikan kedua sisinya menjadi $\neg q \to \neg p$ (hilangkan $\neg\neg$ bila ada).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asal: 'Jika lulus ujian, maka mendapat ijazah' ($p \to q$). Kontraposisi: 'Jika tidak mendapat ijazah, maka tidak lulus ujian' ($\neg q \to \neg p$). Latihan: Bentuk kontraposisi dari 'Jika tidak ada listrik, maka lampu padam' ($\neg p \to q$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal kesetaraan penuhnya dibahas mendalam pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan teknik pembuktian matematika paling sering dipakai sesudah bukti langsung. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menukar posisi tanpa menegasikan (menghasilkan konvers) atau hanya menegasikan tanpa menukar (menghasilkan invers).</p>
  </details>
  <details>
  <summary><h3>D. Tabel kebenaran perbandingan keempat bentuk sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Meletakkan implikasi asal, konvers, invers, dan kontraposisi dalam satu matriks 4 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan secara visual dua pasang ekuivalensi yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom asal ($p \to q$): (B, S, B, B) identik dengan kontraposisi ($\neg q \to \neg p$): (B, S, B, B).</li>
    <li>Kolom konvers ($q \to p$): (B, B, S, B) identik dengan invers ($\neg p \to \neg q$): (B, B, S, B).</li>
    <li>Alasan logis: invers adalah kontraposisi dari konvers.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari keempat bentuk implikasi, terbentuk tepat dua pasangan ekuivalen: $(p \to q) \equiv (\neg q \to \neg p)$ dan $(q \to p) \equiv (\neg p \to \neg q)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel `p | q | p→q | q→p | ¬p→¬q | ¬q→¬p`, lalu tandai baris pembeda (baris 2 dan baris 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 2 ($p$=B, $q$=S), implikasi asal dan kontraposisi sama-sama S, sedangkan konvers dan invers sama-sama B. Pada baris 3 ($p$=S, $q$=B), sebaliknya! Latihan: Tentukan pasangan nilai $(p, q)$ yang membuat $p \to q$ = B tetapi konversnya = S!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada 2 variabel proposisi atomik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan visual utama Bab 4 menuju Bab 5. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keempat bentuk memiliki kolom tabel kebenaran yang seluruhnya berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Membentuk konvers, invers, dan kontraposisi pada implikasi majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan keempat pola ketika sisi kiri atau kanan panah berupa konjungsi/disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan aturan Bab 4 dengan hukum De Morgan saat membalik implikasi majemuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh bentuk $(p \land q) \to r$.</li>
    <li>Kontraposisinya: $\neg r \to \neg(p \land q) \equiv \neg r \to (\neg p \lor \neg q)$.</li>
    <li>Menjaga ketelitian tanda kurung dan pembalikan $\land \leftrightarrow \lor$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menegasikan sisi majemuk pada invers atau kontraposisi, wajib menerapkan hukum De Morgan dari Buku 03.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu $\neg(\dots)$ di sekitar seluruh sisi kurung, baru buka kurung memakai De Morgan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asal: 'Jika membawa kartu dan berpakaian rapi, maka boleh masuk' ($(k \land r) \to m$). Kontraposisi: 'Jika tidak boleh masuk, maka tidak membawa kartu <em>atau</em> tidak berpakaian rapi' ($\neg m \to (\neg k \lor \neg r)$). Latihan: Bentuk invers dari $p \to (q \lor r)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup satu tingkat operator majemuk di masing-masing sisi panah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan Buku 03 Bab 10–11 dengan Bab 4 ini. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda $\land$ menjadi $\lor$ ketika menegasikan anteseden $(p \land q)$ pada langkah kontraposisi.</p>
  </details>
  <details>
  <summary><h3>F. Menguji kebenaran konvers dan invers pada pernyataan matematika nyata</h3></summary>
  <p><strong>Catatan:</strong> Latihan membedakan teorema yang konversnya salah dari teorema yang konversnya ikut benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah konvers/invers suatu pernyataan geometri atau aljabar bernilai B atau S beserta contoh penyangkalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema 1 (konvers salah): '$x = 2 \to x^2 = 4$' (konvers salah untuk $x = -2$).</li>
    <li>Teorema 2 (konvers benar): 'Segitiga sama sisi $\to$ ketiga sudutnya $60^\circ$' (konvers ikut benar).</li>
    <li>Prinsip: bila konvers benar, maka invers otomatis benar karena keduanya ekuivalen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema yang baik konversnya maupun asalnya sama-sama benar kelak menjadi bahan pembentuk biimplikasi (Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji konvers terlebih dahulu. Jika konvers terbukti salah lewat satu contoh penyangkal, maka invers juga otomatis salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Asal: 'Jika $n$ kelipatan $6$, maka $n$ kelipatan $3$' (B). Konvers: 'Jika $n$ kelipatan $3$, maka $n$ kelipatan $6$' (S, penyangkal: $n = 9$). Maka inversnya juga S ($n = 9$ bukan kelipatan $6$, tapi tetap kelipatan $3$). Latihan: Uji apakah konvers dari 'Jika dua segitiga kongruen, maka luasnya sama' bernilai B atau S!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun bukti geometri formal panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 4 ke Bab 6 (Biimplikasi). (Sumber: Philadelphia University, Ch 1: Logic and Proofs, p. 23–24).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari dua contoh penyangkal terpisah padahal cukup membantah konvers untuk membantah invers sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Ekuivalensi implikasi dan kontraposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada hukum fundamental $(p \to q) \equiv (\neg q \to \neg p)$: pembuktian aljabar lewat bentuk disjungsi, penggunaan praktis untuk membalik kalimat aturan yang kaku, pengantar intuisi bukti dengan kontraposisi, serta jebakan memakainya terbalik.</p>
  <details>
  <summary><h3>A. Pembuktian aljabar $(p \to q) \equiv (\neg q \to \neg p)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesamaan implikasi dan kontraposisi tanpa tabel, memakai sifat komutatif dan involusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\neg q \to \neg p$ dari $p \to q$ dalam tiga baris manipulasi simbol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: ubah $\neg q \to \neg p$ menjadi $\neg(\neg q) \lor \neg p$ (ekuivalensi material).</li>
    <li>Langkah 2: terapkan involusi menjadi $q \lor \neg p$.</li>
    <li>Langkah 3: terapkan komutatif menjadi $\neg p \lor q \equiv p \to q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pernyataan yang ekuivalen secara logis memiliki nilai kebenaran sama persis di setiap keadaan dunia yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rantai pembuktian: $\neg q \to \neg p \equiv \neg\neg q \lor \neg p \equiv q \lor \neg p \equiv \neg p \lor q \equiv p \to q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mulai dari 'Jika tidak lulus, maka tidak mendapat sertifikat' ($\neg l \to \neg s$). Ubah ke disjungsi: $l \lor \neg s \equiv \neg s \lor l \equiv s \to l$ ('Jika mendapat sertifikat, maka lulus'). Latihan: Buktikan secara aljabar bahwa konvers ($q \to p$) ekuivalen dengan invers ($\neg p \to \neg q$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal deduksi alami berada di rumpun 02 dan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai ekuivalensi material dari Bab 2.C. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan ini hanya berlaku bila kedua proposisi bersifat sebab-akibat.</p>
  </details>
  <details>
  <summary><h3>B. Menafsirkan ulang aturan menggunakan kontraposisi agar lebih mudah dicek</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kontraposisi untuk memeriksa pelanggaran atau kepatuhan aturan dari sisi akibat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah aturan rumit ke bentuk kontraposisinya untuk mempercepat verifikasi lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika akibat ($q$) mudah diamati tetapi syarat ($p$) tersembunyi, cek $\neg q$ lebih praktis.</li>
    <li>Contoh pemeriksaan dokumen, kelulusan, dan pengujian perangkat.</li>
    <li>Kedua bentuk memiliki nilai kebenaran identik sehingga sah dipakai bergantian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi pengecekan kontrapositif memanfaatkan fakta bahwa menemukan $\neg q$ secara pasti memaksa $\neg p$ apabila aturan $p \to q$ berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membaca pengumuman '$p \to q$', tuliskan versi kontraposisinya '$\neg q \to \neg p$' sebagai sudut pandang pemeriksaan kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan: 'Jika mahasiswa terdaftar resmi, ia menerima email konfirmasi' ($t \to e$). Jika Dita TIDAK menerima email konfirmasi ($\neg e$), kita langsung tahu ia belum terdaftar resmi ($\neg t$). Latihan: Tulis versi kontraposisi dari 'Jika mesin bekerja normal, lampu hijau menyala' untuk memudahkan teknisi!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan resmi aturan inferensi *Modus Tollens* berada di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4.C ke dalam verifikasi kasus nyata Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\neg p$ hanya dari informasi $\neg q$ tanpa memastikan aturan $p \to q$ benar-benar berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar intuisi pembuktian matematika lewat kontraposisi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa beberapa pernyataan bilangan jauh lebih mudah dibuktikan lewat kontraposisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pernyataan target bukti '$p \to q$' menjadi '$\neg q \to \neg p$' sebelum memulai perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik: 'Jika $n^2$ genap, maka $n$ genap'.</li>
    <li>Bukti langsung sulit (harus tarik akar), sedangkan kontraposisi ('Jika $n$ ganjil, maka $n^2$ ganjil') sangat mudah.</li>
    <li>Langkah singkat: tulis $n = 2k + 1$, kuadratkan menjadi $n^2 = 2(2k^2 + 2k) + 1$ (ganjil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti dengan kontraposisi membuktikan $p \to q$ secara tidak langsung dengan mengasumsikan $\neg q$ dan menurunkan $\neg p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan bentuk kontraposisi $\neg q \to \neg p$. 2) Misalkan $\neg q$ benar. 3) Gunakan aljabar sederhana hingga diperoleh $\neg p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan 'Jika $3n + 2$ ganjil, maka $n$ ganjil', buktikan kontraposisinya: 'Jika $n$ genap ($n=2k$), maka $3n+2 = 3(2k)+2 = 2(3k+1)$ genap'. Selesai! Latihan: Tuliskan pernyataan kontraposisi yang harus dibuktikan untuk teorema 'Jika $x + y$ ganjil, maka salah satu dari $x$ atau $y$ genap'!</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik pembuktian formal lengkap (kontradiksi, induksi, kasus) berada di rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran penting kontraposisi di seluruh cabang matematika. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai membuktikan dengan memisalkan $\neg p$ (malah mencoba membuktikan invers) bukan $\neg q$.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan: kapan kontraposisi sah vs konvers tidak sah</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas tegas antara kesimpulan yang terjamin benar dan tebakan yang bisa salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pasangan aturan ekuivalen ($\neg q \to \neg p$) dari pasangan tidak ekuivalen ($q \to p$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario aturan: 'Jika bangun datar adalah persegi, maka keempat sisinya sama panjang'.</li>
    <li>Sah: 'Jika keempat sisi suatu bangun tidak sama panjang, maka ia bukan persegi' (kontraposisi).</li>
    <li>Tidak sah: 'Jika keempat sisinya sama panjang, maka pasti persegi' (konvers; bisa belah ketupat) atau 'Jika bukan persegi, maka keempat sisinya tidak sama panjang' (invers).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti $p \to q$ dengan $q \to p$ atau $\neg p \to \neg q$ dalam sebuah argumen adalah kesalahan logika (fallacy).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa cepat: apakah kedua klausa ditukar **dan** dinegasikan? Jika hanya salah satunya, jangan pernah mengganti pernyataan asal dengannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari aturan 'Jika nilai $\ge 80$, siswa mendapat A', pernyataan 'Jika tidak mendapat A, maka nilai $< 80$' adalah SAH (kontraposisi), tetapi 'Jika tidak mendapat nilai $\ge 80$, tidak mendapat A' adalah INVERS (tidak otomatis sah jika nilai $78$ bisa dibulatkan). Latihan: Identifikasi mana yang sah dari dua klaim turunan 'Jika listrik padam, komputer mati'!</p>
  <h4>Batas Cakupan</h4>
  <p>Katalog lengkap argumen keliru (menegaskan konsekuen / menyangkal anteseden) dibahas di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.D dan menjadi bahan koreksi Bab 15. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menamakan 'Jika bukan persegi maka keempat sisinya tidak sama panjang' sebagai kontraposisi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan transformasi cepat ke kontraposisi berulang</h3></summary>
  <p><strong>Catatan:</strong> Melatih refleks siswa mengenali bahwa kontraposisi dari kontraposisi mengembalikan pernyataan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan dua kali transformasi kontraposisi kembali ke $p \to q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat involusi kontraposisi: $\text{kontraposisi}(\text{kontraposisi}(p \to q)) \equiv p \to q$.</li>
    <li>Aplikasi pada pernyataan yang memuat negasi ganda di kedua sisinya.</li>
    <li>Verifikasi kesamaan pada kalimat aturan sehari-hari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menerapkan operasi kontraposisi dua kali berturut-turut bertindak seperti cermin ganda yang mengembalikan kalimat persis ke bentuk semula.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $p \to q$ menjadi $\neg q \to \neg p$, lalu tukar dan negasikan lagi menjadi $\neg\neg p \to \neg\neg q \equiv p \to q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'Jika tidak hadir, maka tidak dapat nilai' ($\neg h \to \neg n$) bila dikontraposisikan sekali menjadi 'Jika dapat nilai, maka hadir' ($n \to h$) yang jauh lebih positif dan mudah dibaca! Latihan: Sederhanakan $\neg b \to \neg a$ menjadi implikasi positif!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada implikasi tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan baca cepat sebelum masuk ke biimplikasi (Bab 6). (Sumber: Philadelphia University, Ch 1: Logic and Proofs, p. 23–24).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kalimat penuh negasi ganda ketika bentuk kontraposisinya sebenarnya jauh lebih bersih dan ringkas.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Biimplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan operator biimplikasi ($p \leftrightarrow q$, 'jika dan hanya jika') sebagai konjungsi dua implikasi saling berkebalikan ($p \to q$ dan $q \to p$), sifat komutatifnya, padanan bahasa alami, serta posisinya dalam hierarki prioritas operator.</p>
  <details>
  <summary><h3>A. Pengertian biimplikasi dan notasi '$p \leftrightarrow q$'</h3></summary>
  <p><strong>Catatan:</strong> Memahami makna pernyataan dua arah 'jika dan hanya jika'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan biimplikasi dan membacanya dalam berbagai padanan bahasa baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $p \leftrightarrow q$ dibaca '$p$ jika dan hanya jika $q$' (disingkat <em>jhd</em> / <em>iff</em>).</li>
    <li>Makna dua arah: $p \to q$ DAN $q \to p$ berlaku sekaligus.</li>
    <li>Kondisi benar: $p$ dan $q$ memiliki nilai kebenaran sama (sama-sama B atau sama-sama S).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biimplikasi $p \leftrightarrow q$ adalah proposisi majemuk yang bernilai B jika dan hanya jika $p$ dan $q$ mempunyai nilai kebenaran yang identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisi terurai: $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Suatu segitiga sama sisi jika dan hanya jika ketiga sudutnya sama besar' ($p \leftrightarrow q$) bernilai B karena kedua arahnya benar. Latihan: Tentukan nilai kebenaran '$x = 4$ jika dan hanya jika $x^2 = 16$' untuk $x = -4$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal kesetaraan antar-rumus biimplikasi berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan implikasi satu arah dari Bab 1–5. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira '$p \leftrightarrow q$' hanya berarti '$p$ benar dan $q$ benar', padahal ketika keduanya Salah hasilnya juga Benar!</p>
  </details>
  <details>
  <summary><h3>B. Memecah biimplikasi menjadi dua arah ($p \to q$) dan ($q \to p$)</h3></summary>
  <p><strong>Catatan:</strong> Mengurai satu kalimat 'jika dan hanya jika' menjadi dua kewajiban terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah biimplikasi menjadi arah maju dan arah balik untuk keperluan pemeriksaan maupun pembuktian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju (<em>only if</em>): $p \to q$.</li>
    <li>Arah balik (<em>if</em>): $q \to p$.</li>
    <li>Keduanya harus sama-sama B agar $p \leftrightarrow q$ bernilai B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membuktikan $p \leftrightarrow q$ selalu menuntut dua bukti terpisah: membuktikan $p \to q$ dan membuktikan konversnya $q \to p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua kalimat terpisah: (1) Jika $p$, maka $q$; (2) Jika $q$, maka $p$. Jika salah satunya S, maka biimplikasi otomatis S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 'Bilangan bulat $n$ genap $\leftrightarrow n^2$ genap': arah maju '$n$ genap $\to n^2$ genap' (B), arah balik '$n^2$ genap $\to n$ genap' (B, terbukti di Bab 5.C), sehingga biimplikasinya B! Latihan: Pecah kalimat 'Pintu terbuka jika dan hanya jika alarm berbunyi' menjadi dua implikasi!</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik bukti formal kedua arah diperdalam pada rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan biimplikasi dalam definisi matematika pada Bab 9. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, Sec. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan satu arah ($p \to q$) lalu langsung menyimpulkan biimplikasi $p \leftrightarrow q$ benar.</p>
  </details>
  <details>
  <summary><h3>C. Padanan bahasa: jika dan hanya jika, ekuivalen dengan, berlaku sebaliknya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali frasa alternatif yang menandakan operator biimplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan beragam redaksi bahasa Indonesia dan Inggris ke simbol $\leftrightarrow$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frasa baku: '$p$ jika dan hanya jika $q$' (<em>$p$ iff $q$</em>).</li>
    <li>Frasa syarat: '$p$ adalah syarat perlu dan cukup bagi $q$' (diperdalam di Bab 8).</li>
    <li>Frasa pembuktian: 'jika $p$ maka $q$, dan berlaku sebaliknya'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh ungkapan yang menegaskan keberlakuan dua arah tanpa terkecuali dimodelkan sebagai $p \leftrightarrow q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji balik: pastikan teks memuat baik makna 'jika' maupun makna 'hanya jika' (tidak hanya salah satu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kupon dapat ditukar jika dan hanya jika masih dalam masa berlaku' memiliki makna sama dengan 'Jika kupon berlaku maka dapat ditukar, dan sebaliknya'. Latihan: Tuliskan tiga cara berbeda membaca $a \leftrightarrow b$ dalam bahasa Indonesia!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbedaan gaya penulisan hukum yang panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke Bab 8 (Syarat perlu dan cukup). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan kalimat 'hanya jika' sebagai biimplikasi padahal hanya satu arah ($p \to q$).</p>
  </details>
  <details>
  <summary><h3>D. Sifat komutatif biimplikasi dan prioritas terendah operator</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa $p \leftrightarrow q \equiv q \leftrightarrow p$ dan urutan pengerjaannya paling akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menukar urutan operan biimplikasi serta memberi tanda kurung yang tepat pada rumus campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat komutatif: $p \leftrightarrow q \equiv q \leftrightarrow p$ (berbeda dari $\to$).</li>
    <li>Hierarki prioritas penuh: `( )` $\to$ `¬` $\to$ `∧` $\to$ `∨` $\to$ `→` $\to$ `↔`.</li>
    <li>Contoh: $p \land q \leftrightarrow r$ dibaca $(p \land q) \leftrightarrow r$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biimplikasi memiliki prioritas evaluasi paling rendah di antara seluruh operator logika proposisional dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan dulu seluruh ekspresi $\neg, \land, \lor, \to$ di kiri dan kanan simbol $\leftrightarrow$, lalu bandingkan apakah kedua sisinya bernilai sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi $\neg p \to q \leftrightarrow p \lor q$ saat $p$=S, $q$=B. Kiri: $(\neg\text{S} \to \text{B}) = (\text{B} \to \text{B}) = \text{B}$. Kanan: $(\text{S} \lor \text{B}) = \text{B}$. Akhir: $\text{B} \leftrightarrow \text{B} = \text{B}$. Latihan: Sisipkan tanda kurung penuh pada $p \lor q \leftrightarrow \neg r \land s$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat asosiatif berantai tiga biimplikasi secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan tangga prioritas dari Buku 03 Bab 9 dan Buku 04 Bab 1.E. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan $\leftrightarrow$ lebih dulu daripada $\land$ atau $\lor$ saat tidak ada tanda kurung.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan biimplikasi dengan negasi disjungsi eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kembali biimplikasi dengan operator XOR ($\oplus$) yang dipelajari di Buku 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa $p \leftrightarrow q$ selalu berlawanan nilai dengan $p \oplus q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Buku 03 Bab 5, $p \oplus q$ bernilai B bila $p$ dan $q$ BERBEDA.</li>
    <li>Biimplikasi $p \leftrightarrow q$ bernilai B bila $p$ dan $q$ SAMA.</li>
    <li>Kesimpulan langsung: $p \leftrightarrow q \equiv \neg(p \oplus q)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biimplikasi adalah komplemen (negasi) tepat dari disjungsi eksklusif (XNOR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila nilai $p \oplus q$ diketahui, cukup balikkan (B $\leftrightarrow$ S) untuk memperoleh $p \leftrightarrow q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $p$=S, $q$=S: $p \oplus q = \text{S}$, sehingga $p \leftrightarrow q = \neg\text{S} = \text{B}$. Untuk $p$=B, $q$=S: $p \oplus q = \text{B}$, sehingga $p \leftrightarrow q = \text{S}$. Latihan: Tentukan nilai $(p \leftrightarrow q) \oplus (p \leftrightarrow q)$ untuk sembarang $p, q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi gerbang XNOR fisik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan secara utuh materi Buku 03 Bab 5.C & 11.D dengan Buku 04. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka $p \leftrightarrow q$ memiliki tabel yang sama dengan $p \oplus q$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tabel kebenaran biimplikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan tabel kebenaran 4 baris untuk biimplikasi ($p \leftrightarrow q$), pembuktian kesetaraannya dengan $(p \to q) \land (q \to p)$, perbandingan langsung dengan $\to$ dan $\oplus$, serta penyusunan tabel dengan negasi dan 3 variabel.</p>
  <details>
  <summary><h3>A. Tabel kebenaran 4 baris baku untuk $p \leftrightarrow q$</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pola hasil (B, S, S, B) pada urutan BB–BS–SB–SS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi kolom tabel kebenaran biimplikasi dengan cepat dan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1 (BB): B $\leftrightarrow$ B = B.</li>
    <li>Baris 2 (BS): B $\leftrightarrow$ S = S.</li>
    <li>Baris 3 (SB): S $\leftrightarrow$ B = S.</li>
    <li>Baris 4 (SS): S $\leftrightarrow$ S = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biimplikasi bernilai B pada dua baris bernilai kembar (BB dan SS) dan bernilai S pada dua baris berbeda (BS dan SB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ingat cepat: 'Sama = Benar, Beda = Salah'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan '$1+1=3 \leftrightarrow \text{Bumi datar}$' bernilai B karena kedua klausa bernilai S (S $\leftrightarrow$ S = B). Latihan: Tentukan nilai kebenaran '$5 > 2 \leftrightarrow 4$ ganjil'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas logika klasik dua nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar verifikasi seluruh rumus biimplikasi di Bab 16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi baris 4 (SS) sebagai S karena mengira dua pernyataan salah tidak mungkin membentuk pernyataan benar.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian tabel: $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesamaan kolom demi kolom antara biimplikasi dan konjungsi dua arah implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara visual lewat tabel 4 baris mengapa $\leftrightarrow$ identik dengan $(p \to q) \land (q \to p)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom $p \to q$: (B, S, B, B).</li>
    <li>Kolom $q \to p$: (B, B, S, B).</li>
    <li>Konjungsi keduanya: (B$\land$B, S$\land$B, B$\land$S, B$\land$B) = (B, S, S, B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan penuh kedua kolom di seluruh 4 baris membuktikan definisi operatif biimplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel `p | q | p→q | q→p | (p→q)∧(q→p) | p↔q` lalu bandingkan dua kolom terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 2 (BS), $p \to q = \text{S}$ dan $q \to p = \text{B}$, sehingga konjungsinya S — cocok dengan $p \leftrightarrow q = \text{S}$. Latihan: Pada baris manakah $q \to p$ yang menjadi penyebab konjungsi bernilai S?</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan bukti tabel kebenaran untuk definisi di Bab 6.B.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemeriksaan dua arah syarat di Bab 8 dan Bab 9. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan $p \to q$ dan $q \to p$ memakai disjungsi ($\lor$) bukan konjungsi ($\land$).</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan berdampingan: $p \to q$, $q \to p$, $p \leftrightarrow q$, dan $p \oplus q$</h3></summary>
  <p><strong>Catatan:</strong> Satu tabel ringkas yang membedakan keempat operator sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat melihat dengan jelas perbedaan baris demi baris di antara keempat kata hubung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\to$ salah hanya di BS; konversnya salah hanya di SB.</li>
    <li>$\leftrightarrow$ salah di BS dan SB (keduanya salah arah).</li>
    <li>$\oplus$ adalah kebalikan persis dari $\leftrightarrow$ di seluruh 4 baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel komparatif mencegah pencampuran makna antar-operator biner yang sering muncul berdampingan di ujian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat pola: jika jumlah baris B = 3 $\to$ implikasi; jika jumlah baris B = 2 (kembar) $\to$ biimplikasi; jika jumlah baris B = 2 (beda) $\to$ XOR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 4 (SS): $p \to q$ = B, $q \to p$ = B, $p \leftrightarrow q$ = B, sedangkan $p \oplus q$ = S. Latihan: Tentukan pasangan $(p, q)$ di mana $p \to q$ dan $p \leftrightarrow q$ memiliki nilai berbeda!</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum seluruh operator dari Buku 03 dan Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi cepat saat mengerjakan latihan Bab 16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar posisi baris salah antara $p \to q$ (BS) dan $q \to p$ (SB).</p>
  </details>
  <details>
  <summary><h3>D. Tabel kebenaran biimplikasi dengan negasi: $p \leftrightarrow \neg q$ dan $\neg p \leftrightarrow \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ketika salah satu atau kedua sisi biimplikasi memuat tanda negasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $\neg p \leftrightarrow \neg q$ selalu identik dengan $p \leftrightarrow q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg p \leftrightarrow \neg q$: bernilai B saat $\neg p$ dan $\neg q$ sama (yakni $p$ dan $q$ sama) $\implies$ identik $p \leftrightarrow q$.</li>
    <li>$p \leftrightarrow \neg q$: bernilai B saat $p$ dan $q$ berbeda $\implies$ identik $p \oplus q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menegasikan kedua sisi biimplikasi sekaligus tidak mengubah nilainya ($\neg p \leftrightarrow \neg q \equiv p \leftrightarrow q$), sedangkan menegasikan satu sisi membaliknya menjadi XOR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kolom bantu $\neg p$ dan $\neg q$, lalu beri B setiap kali nilai kedua sisi tanda $\leftrightarrow$ sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 2 ($p$=B, $q$=S), $\neg p$=S dan $\neg q$=B (berbeda $\to$ S). Pada baris 4 (SS), $\neg p$=B dan $\neg q$=B (sama $\to$ B). Latihan: Buatlah tabel 4 baris untuk membuktikan $\neg p \leftrightarrow q \equiv p \oplus q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Negasi luar penuh $\neg(p \leftrightarrow q)$ dibahas singkat di Bab 10.F.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan manipulasi negasi pada Buku 04. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\neg p \leftrightarrow \neg q$ bernilai berlawanan dengan $p \leftrightarrow q$.</p>
  </details>
  <details>
  <summary><h3>E. Tabel kebenaran 8 baris yang memuat biimplikasi dan tautologi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan biimplikasi di kolom akhir untuk menguji apakah dua rumus 3 variabel ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel 8 baris berbentuk $A \leftrightarrow B$ dan menafsirkan hasil semua B sebagai bukti ekuivalensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan penting: dua rumus $A$ dan $B$ ekuivalen secara logis $\iff A \leftrightarrow B$ adalah tautologi.</li>
    <li>Contoh uji: $(p \to q) \leftrightarrow (\neg p \lor q)$ dan $(p \to (q \to r)) \leftrightarrow ((p \land q) \to r)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji biimplikasi (<em>biconditional equivalence test</em>): jika seluruh 8 baris kolom $A \leftrightarrow B$ bernilai B, maka $A \equiv B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom untuk sisi kiri ($A$), sisi kanan ($B$), lalu kolom akhir $A \leftrightarrow B$. Jika muncul satu saja S, berarti $A \not\equiv B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $(p \to q) \leftrightarrow (\neg q \to \neg p)$: kedua sisi bernilai (B, S, B, B), sehingga seluruh baris $\leftrightarrow$ bernilai (B, B, B, B) — tautologi! Latihan: Tentukan apakah $(p \to q) \leftrightarrow (q \to p)$ termasuk tautologi atau kontingensi!</p>
  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi formal lanjutan berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik audit rumus pada Bab 16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua rumus ekuivalen padahal ada satu baris pada kolom $A \leftrightarrow B$ yang masih bernilai S.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Syarat perlu dan cukup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep syarat cukup (<em>sufficient condition</em>) dan syarat perlu (<em>necessary condition</em>) pada implikasi $p \to q$, syarat perlu dan cukup pada biimplikasi $p \leftrightarrow q$, serta cara membedakan keduanya dari contoh nyata.</p>
  <details>
  <summary><h3>A. Syarat cukup ($p$ cukup untuk $q$): makna $p \to q$</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa sebelum panah ($p$) adalah pemicu yang sudah memadai untuk menjamin $q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali anteseden sebagai syarat cukup dan membedakannya dari syarat mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $p$ adalah syarat cukup bagi $q$ artinya $p \to q$.</li>
    <li>Makna: terjadinya $p$ saja sudah cukup menjamin $q$ pasti terjadi.</li>
    <li>Catatan penting: meskipun $p$ tidak terjadi, $q$ mungkin masih bisa terjadi lewat cara lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $p \to q$, $p$ disebut <em>syarat cukup</em> (<em>sufficient condition</em>) bagi $q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kalimat: 'Apakah memiliki $p$ saja sudah langsung menjamin $q$?' Jika ya, arahnya $p \to q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Menang undian utama' adalah syarat cukup untuk 'mendapat uang hadiah', karena menang saja sudah menjamin dapat hadiah—meski mendapat hadiah juga bisa lewat kerja atau beasiswa. Latihan: Mengapa '$x = 5$' adalah syarat cukup bagi '$x^2 = 25$', tetapi bukan syarat satu-satunya?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sebab-akibat probabilistik.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan syarat perlu (Subbab 8.B). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'syarat cukup' berarti 'tidak ada cara lain untuk mencapai $q$'.</p>
  </details>
  <details>
  <summary><h3>B. Syarat perlu ($q$ perlu untuk $p$): tetap bermakna $p \to q$</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa di belakang panah ($q$) adalah kondisi wajib yang tak boleh absen agar $p$ terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kalimat '$q$ adalah syarat perlu bagi $p$' ke arah panah $p \to q$ (bukan terbalik!).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $q$ adalah syarat perlu bagi $p$ artinya $p \to q$ (setara $\neg q \to \neg p$).</li>
    <li>Makna: tanpa $q$, maka $p$ mustahil terjadi.</li>
    <li>Catatan: adanya $q$ saja belum tentu menjamin $p$ terjadi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $p \to q$, $q$ disebut <em>syarat perlu</em> (<em>necessary condition</em>) bagi $p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kalimat: 'Jika $q$ tidak ada, mungkinkah $p$ tetap terjadi?' Jika tidak mungkin, arahnya $p \to q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Memiliki oksigen' adalah syarat perlu bagi 'api menyala': tanpa oksigen api padam ($\neg q \to \neg p$), sehingga ditulis $\text{api} \to \text{oksigen}$. Namun oksigen saja tidak otomatis menyalakan api! Latihan: Tentukan arah panah dari kalimat 'Lulus tes tulis adalah syarat perlu bagi penerimaan pegawai'!</p>
  <h4>Batas Cakupan</h4>
  <p>Berhubungan langsung dengan frasa 'hanya jika' pada Bab 1.D.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas salah tafsir umum pada aturan administrasi Bab 12 dan Bab 18. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, Sec. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis '$q$ syarat perlu bagi $p$' sebagai $q \to p$ (kesalahan arah panah paling sering terjadi!).</p>
  </details>
  <details>
  <summary><h3>C. Syarat perlu dan cukup: $p \leftrightarrow q$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedua peran sekaligus menjadi hubungan setara dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan suatu kondisi bersifat perlu sekaligus cukup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$p$ perlu dan cukup untuk $q$ $\iff (p \to q) \land (q \to p) \iff p \leftrightarrow q$.</li>
    <li>Tanpa $p$, $q$ gagal; dengan $p$, $q$ langsung terjamin.</li>
    <li>Contoh klasik geometri dan aljabar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $p$ sekaligus merupakan syarat perlu dan syarat cukup bagi $q$, maka berlaku biimplikasi $p \leftrightarrow q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua pertanyaan: (1) Apakah $p$ menjamin $q$ ($p \to q$)? (2) Apakah tanpa $p$, $q$ mustahil ($q \to p$)? Bila keduanya ya, maka perlu dan cukup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sudut suatu segitiga berjumlah $180^\circ$' — atau lebih tepat 'Suatu bilangan bulat habis dibagi $6$' adalah syarat perlu dan cukup bagi 'bilangan itu habis dibagi $2$ sekaligus habis dibagi $3$'. Latihan: Apakah 'bangun adalah persegi' syarat perlu dan cukup bagi 'keempat sisinya sama panjang'?</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan dalam penulisan definisi resmi dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 8.A, 8.B, dan Bab 6. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut suatu syarat sebagai 'perlu dan cukup' padahal baru memeriksa salah satu arahnya.</p>
  </details>
  <details>
  <summary><h3>D. Tabel identifikasi 4 kategori hubungan (hanya cukup, hanya perlu, keduanya, tidak keduanya)</h3></summary>
  <p><strong>Catatan:</strong> Kerangka klasifikasi cepat untuk menilai hubungan dua pernyataan $A$ dan $B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan pasangan kalimat ke dalam tepat satu dari empat kategori syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya cukup: $A \to B$ (B), $B \to A$ (S).</li>
    <li>Hanya perlu: $A \to B$ (S), $B \to A$ (B).</li>
    <li>Perlu dan cukup: keduanya B. Tidak keduanya: keduanya S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks dua arah ($A \to B$ dan $B \to A$) secara lengkap mengklasifikasikan hubungan syarat antara $A$ dan $B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji kedua arah panah secara terpisah sebelum memilih label: (B,S)=cukup; (S,B)=perlu; (B,B)=perlu & cukup; (S,S)=bukan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan $A$: '$x > 10$' dan $B$: '$x > 0$'. Arah $A \to B$ bernilai B, arah $B \to A$ bernilai S (mis. $x = 5$). Jadi $A$ adalah <strong>hanya syarat cukup</strong> bagi $B$. Latihan: Klasifikasikan hubungan $A$: 'hujan lebat' dan $B$: 'jalan basah' serta $A$: 'punya SIM' dan $B$: 'lulus ujian tulis SIM'!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penalaran logis dua pernyataan terdefinisi jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menyelesaikan soal cerita syarat Bab 17. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak label 'perlu' atau 'cukup' tanpa menguji nilai kebenaran kedua arah panah.</p>
  </details>
  <details>
  <summary><h3>E. Latihan konversi redaksi: 'hanya jika', 'syarat perlu', 'syarat cukup'</h3></summary>
  <p><strong>Catatan:</strong> Menulis ulang satu implikasi $p \to q$ ke empat gaya bahasa yang seluruhnya ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan mengubah berbagai bentuk bahasa menjadi satu simbol baku yang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk 1: Jika $p$, maka $q$.</li>
    <li>Bentuk 2: $p$ hanya jika $q$.</li>
    <li>Bentuk 3: $p$ adalah syarat cukup bagi $q$.</li>
    <li>Bentuk 4: $q$ adalah syarat perlu bagi $p$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat ungkapan tersebut memiliki tabel kebenaran yang identik dengan $p \to q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Latih dengan mengambil satu fakta ($p$: bilangan kelipatan $4$, $q$: bilangan genap), lalu susun keempat kalimatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) Jika $n$ kelipatan $4$, maka $n$ genap. (2) $n$ kelipatan $4$ hanya jika $n$ genap. (3) Kelipatan $4$ syarat cukup bagi genap. (4) Genap syarat perlu bagi kelipatan $4$. Latihan: Susun keempat kalimat ekuivalen untuk $p$: 'tinggal di Bandung', $q$: 'tinggal di Jawa Barat'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup variasi gaya bahasa hukum yang bertele-tele.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi soal ujian berbasis parafrase kalimat. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar posisi $p$ dan $q$ ketika mengubah dari 'syarat cukup' ke 'syarat perlu'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Implikasi dalam definisi matematika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan peran konvensi definisi matematika: mengapa kalimat definisi yang ditulis dengan kata 'jika' sebenarnya bermakna biimplikasi ('jika dan hanya jika'), perbedaan antara definisi dan teorema satu arah, serta uji contoh penyangkal definisi.</p>
  <details>
  <summary><h3>A. Mengapa definisi matematika diam-diam bermakna biimplikasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami konvensi penulisan buku teks matematika untuk definisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kalimat definisi 'disebut $X$ jika ...' sebagai hubungan dua arah ($\leftrightarrow$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: 'Suatu bilangan disebut genap jika habis dibagi $2$'.</li>
    <li>Secara konvensi, definisi berlaku dua arah: habis dibagi $2 \iff$ genap.</li>
    <li>Alasan efisiensi: penulis tidak ingin terlalu sering mengulang frasa panjang 'jika dan hanya jika'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konvensi buku teks matematika, setiap definisi yang memakai kata 'jika' secara makna selalu diartikan sebagai biimplikasi ($\leftrightarrow$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kalimat adalah <em>definisi</em> (memperkenalkan istilah baru) atau <em>teorema</em> (klaim sifat yang harus dibuktikan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Segitiga disebut sama sisi jika ketiga sisinya sama panjang'. Baik 'sama sisi $\to$ 3 sisi sama' maupun '3 sisi sama $\to$ sama sisi' otomatis berlaku! Latihan: Tuliskan makna biimplikasi lengkap dari definisi 'Bilangan prima adalah bilangan bulat $> 1$ yang faktor positifnya hanya $1$ dan dirinya sendiri'!</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada konvensi definisi formal matematika, bukan teks berita sehari-hari.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan dari teorema satu arah pada Subbab 9.B. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan konvensi biimplikasi definisi ini pada teorema biasa (sehingga salah menganggap semua 'jika' bersifat dua arah).</p>
  </details>
  <details>
  <summary><h3>B. Membedakan definisi (dua arah) dari teorema (sering satu arah)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan menyamaratakan semua kalimat matematika sebagai biimplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu kalimat matematika merupakan definisi (dua arah) atau teorema satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema contoh: 'Jika $f$ terdiferensialkan, maka $f$ kontinu' (hanya satu arah; konvers salah).</li>
    <li>Definisi contoh: 'Bilangan $n$ ganjil jika $n = 2k+1$ untuk suatu bilangan bulat $k$' (dua arah).</li>
    <li>Ciri praktis: definisi memperkenalkan arti label/istilah, teorema menghubungkan dua konsep yang sudah didefinisikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema tidak boleh dibalik secara otomatis kecuali konversnya juga telah dibuktikan secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Apakah kedua istilah di kalimat ini sudah punya definisi sendiri sebelumnya?' Jika ya, kemungkinan besar ia teorema (uji satu arah dulu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika sudut siku-siku, maka besarnya $90^\circ$' (definisi, dua arah). 'Jika bangun berupa belah ketupat, maka kedua diagonalnya tegak lurus' (teorema; konversnya salah karena layang-layang juga punya diagonal tegak lurus!). Latihan: Klasifikasikan 'Jika dua garis sejajar, maka tidak berpotongan di bidang datar'!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan geometri Euclidean lanjut berada di cabang Geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.F dan Bab 6. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik teorema satu arah seolah-olah merupakan definisi resmi.</p>
  </details>
  <details>
  <summary><h3>C. Menguji definisi yang terlalu sempit atau terlalu luas</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji dua arah implikasi untuk mengevaluasi ketepatan sebuah definisi buatan siswa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan contoh penyangkal apabila sebuah definisi gagal pada salah satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi terlalu luas: memuat objek yang seharusnya bukan kategori tersebut (gagal arah $q \to p$).</li>
    <li>Definisi terlalu sempit: mengecualikan objek yang seharusnya masuk kategori (gagal arah $p \to q$).</li>
    <li>Contoh klasik pada bangun datar (persegi panjang vs persegi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi yang baik harus tepat mencakup seluruh anggota konsep tanpa kelebihan (<em>over-inclusion</em>) maupun kekurangan (<em>under-inclusion</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kandidat definisi: cari satu contoh yang cocok dengan definisi tapi bukan konsepnya, dan satu contoh konsepnya yang gagal memenuhi definisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kandidat definisi 'Persegi adalah segiempat yang keempat sisinya sama panjang' terlalu luas karena memasukkan belah ketupat bukan persegi! Perbaikan: tambahkan syarat 'dan keempat sudutnya siku-siku'. Latihan: Uji apakah definisi 'Bilangan prima adalah bilangan ganjil $> 1$' terlalu sempit, terlalu luas, atau keduanya!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan logika definisi, bukan gaya bahasa kamus.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kemampuan berpikir presisi saat menulis aturan Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima definisi 'bilangan prima adalah bilangan ganjil' tanpa menguji angka $2$ (terlalu sempit) dan angka $9$ (terlalu luas).</p>
  </details>
  <details>
  <summary><h3>D. Struktur 'jika dan hanya jika' pada teorema berpasangan</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan teorema penting sering diringkas sebagai satu kalimat biimplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kembali dua teorema saling berkebalikan menjadi satu teorema 'jika dan hanya jika'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Pythagoras dan konversnya menjadi satu pernyataan biimplikasi.</li>
    <li>Uji keterbagian: '$n$ habis dibagi $3 \iff$ jumlah digit $n$ habis dibagi $3$'.</li>
    <li>Pentingnya menyertakan penegasan dua arah secara eksplisit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema karakterisasi menyatakan sifat yang sepenuhnya menentukan suatu objek melalui bentuk biimplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan `Teorema A (p → q)` dan `Teorema B (q → p)` menjadi `p jika dan hanya jika q`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Segitiga $ABC$ siku-siku di $C$ jika dan hanya jika $a^2 + b^2 = c^2$'. Ini merangkum Teorema Pythagoras beserta kebalikannya dalam satu kalimat utuh. Latihan: Gabungkan '$n$ genap $\to n^2$ genap' dan '$n^2$ genap $\to n$ genap' menjadi satu pernyataan biimplikasi!</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal teorema Pythagoras berada di cabang Geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan puncak kegunaan biimplikasi dari Bab 6. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, Sec. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua pernyataan menjadi 'jika dan hanya jika' padahal hanya satu arah yang sudah terbukti.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi bersyarat bertingkat dalam definisi sifat</h3></summary>
  <p><strong>Catatan:</strong> Membaca definisi matematika yang mengandung kombinasi $\land$ dan $\to$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan definisi dua lapis seperti 'bilangan bulat $a$ membagi $b$' ke bentuk implikasi dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh definisi yang mengandung syarat awal domain (mis. 'untuk $a \neq 0$').</li>
    <li>Peran syarat domain sebagai anteseden terluar.</li>
    <li>Pencegahan kasus pembagian dengan nol akibat lupa syarat domain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak definisi matematika diawali syarat domain yang melindungi definisi agar tetap terdefinisi baik (<em>well-defined</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis syarat domain di sebelah kiri panah paling luar sebelum menuliskan isi sifat biimplikasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Untuk $b \neq 0$, bilangan $a/b$ adalah bilangan bulat jika dan hanya jika $b$ membagi habis $a$'. Jika $b = 0$, anteseden domain Salah sehingga pernyataan tidak memicu pembagian nol. Latihan: Sebutkan syarat domain yang wajib dipasang sebelum mendefinisikan rasio $\frac{x - 1}{x - 3} = 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi kuantor formal $\forall, \exists$ (milik rumpun 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan siswa membaca definisi analisis dan aljabar tingkat lanjut. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat awal $b \neq 0$ saat memanipulasi persamaan pecahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Negasi implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rumus penting negasi implikasi: $\neg(p \to q) \equiv p \land \neg q$, pembuktiannya memakai ekuivalensi material dan hukum De Morgan, penjelasan mengapa negasi implikasi bukan implikasi lagi, contoh penerapan untuk membantah aturan, serta pengantar negasi biimplikasi.</p>
  <details>
  <summary><h3>A. Menurunkan rumus $\neg(p \to q) \equiv p \land \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar dan tabel kebenaran mengapa negasi implikasi berupa konjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghafal bentuk negasi sejati dari implikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: ubah $p \to q$ menjadi $\neg p \lor q$ (Bab 2.C).</li>
    <li>Langkah 2: negasikan dengan De Morgan kedua: $\neg(\neg p \lor q) \equiv \neg\neg p \land \neg q$.</li>
    <li>Langkah 3: terapkan involusi: $p \land \neg q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi dari implikasi $p \to q$ adalah konjungsi $p \land \neg q$, yaitu satu-satunya kasus ketika janji $p \to q$ dilanggar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus wajib: $\neg(p \to q) \equiv p \land \neg q$. Verifikasi tabel 4 baris: $\neg$(B, S, B, B) = (S, B, S, S), identik dengan kolom $p \land \neg q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Jika baterai penuh, maka ponsel menyala' adalah 'Baterai penuh dan ponsel <em>tidak</em> menyala'. Latihan: Tuliskan negasi dari 'Jika $n$ habis dibagi $4$, maka $n$ habis dibagi $8$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum De Morgan yang dipakai merujuk langsung ke Buku 03 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi senjata utama untuk membantah pernyataan bersyarat di Bab 15 dan Bab 18. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis negasi $p \to q$ sebagai $p \to \neg q$ atau $\neg p \to \neg q$ (salah fatal: negasi implikasi bukan lagi implikasi!).</p>
  </details>
  <details>
  <summary><h3>B. Menegasi implikasi sebagai cara menemukan contoh penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus $p \land \neg q$ untuk membuktikan suatu klaim umum bernilai Salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari satu contoh nyata yang memenuhi $p \land \neg q$ untuk membantah sebuah pernyataan bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membantah aturan '$p \to q$' berarti membuktikan '$\neg(p \to q)$' bernilai B.</li>
    <li>Artinya cukup menemukan SATU kasus di mana $p$ = B sekaligus $q$ = S.</li>
    <li>Contoh penyangkal pada aljabar dan geometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah <em>counterexample</em> (contoh penyangkal) terhadap $p \to q$ adalah objek spesifik yang membuat $p \land \neg q$ bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membantah '$p \to q$', tuliskan syarat $p \land \neg q$ lalu cari satu angka/objek sederhana yang memenuhi kedua bagian tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim: 'Jika $x^2 > 9$, maka $x > 3$'. Syarat penyangkalnya: $x^2 > 9 \land x \le 3$. Pilih $x = -4$: $(-4)^2 = 16 > 9$ (B) dan $-4 \le 3$ (B). Klaim terbukti Salah! Latihan: Carilah satu contoh penyangkal untuk 'Jika suatu bilangan prima, maka ia ganjil'!</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian penyangkal untuk pernyataan berkuantor kompleks dibahas lebih dalam di rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 10.A ke dalam pembuktian matematis. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membantah klaim dengan memilih angka yang bahkan tidak memenuhi $p$ (bukan penyangkal!).</p>
  </details>
  <details>
  <summary><h3>C. Negasi implikasi yang sudah memuat negasi di dalam sisi-sisinya</h3></summary>
  <p><strong>Catatan:</strong> Menangani pola seperti $\neg(\neg p \to q)$ dan $\neg(p \to \neg q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan negasi implikasi bernegasi menggunakan involusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dasar: $\neg(A \to B) \equiv A \land \neg B$.</li>
    <li>Untuk $A = \neg p, B = q$: $\neg(\neg p \to q) \equiv \neg p \land \neg q$.</li>
    <li>Untuk $A = p, B = \neg q$: $\neg(p \to \neg q) \equiv p \land \neg\neg q \equiv p \land q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menerapkan $\neg(A \to B) \equiv A \land \neg B$, biarkan bagian kiri ($A$) utuh dan balikkan bagian kanan ($B$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi blok $A$ dan $B$ terlebih dahulu, tulis $A \land \neg B$, lalu bersihkan tanda $\neg\neg$ bila muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Jika tidak lulus, maka tidak dapat hadiah' ($\neg l \to \neg h$) adalah 'Tidak lulus dan tetap dapat hadiah' ($\neg l \land h$). Latihan: Tentukan negasi dari 'Jika saldo cukup, maka transaksi tidak ditolak' ($s \to \neg t$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya melibatkan satu panah utama.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan keterampilan involusi dari Buku 03 Bab 2.D. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut membalik tanda sisi kiri $A$ padahal pada $\neg(A \to B)$, sisi kiri tetap tidak dinegasikan.</p>
  </details>
  <details>
  <summary><h3>D. Negasi implikasi dengan anteseden atau konsekuen majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan rumus negasi implikasi dengan hukum De Morgan untuk blok majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan bentuk $(p \land q) \to r$ dan $p \to (q \lor r)$ secara rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\neg((p \land q) \to r) \equiv p \land q \land \neg r$.</li>
    <li>$\neg(p \to (q \lor r)) \equiv p \land \neg(q \lor r) \equiv p \land \neg q \land \neg r$.</li>
    <li>$\neg(p \to (q \land r)) \equiv p \land (\neg q \lor \neg r)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada negasi implikasi majemuk, terapkan $A \land \neg B$ lebih dahulu baru buka $\neg B$ dengan hukum De Morgan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh alur: $\neg(p \to (q \land r)) \equiv p \land \neg(q \land r) \equiv p \land (\neg q \lor \neg r)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan: 'Jika terdaftar, maka mendapat akun dan kartu akses' ($t \to (a \land k)$). Pelanggaran (negasi): 'Terdaftar, tetapi tidak mendapat akun <em>atau</em> tidak mendapat kartu akses' ($t \land (\neg a \lor \neg k)$). Latihan: Negasikan aturan 'Jika nilai $\ge 80$ dan hadir penuh, maka lulus'!</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai De Morgan dari Buku 03 Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk menganalisis pelanggaran jaminan produk di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis negasi $p \to (q \land r)$ sebagai $p \land \neg q \land \neg r$ (salah karena gagal mendapat salah satu saja sudah melanggar aturan).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan tegas: negasi vs invers vs kontraposisi</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kebingungan tiga istilah yang paling sering tertukar dalam ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menampilkan ketiga transformasi dari satu kalimat $p \to q$ tanpa satu pun kesalahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi: $p \land \neg q$ (berlawanan nilai kebenaran di seluruh 4 baris).</li>
    <li>Invers: $\neg p \to \neg q$ (setara konvers, BUKAN negasi).</li>
    <li>Kontraposisi: $\neg q \to \neg p$ (setara implikasi asal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga istilah tersebut memiliki fungsi berbeda: kontraposisi mempertahankan nilai, negasi membalik nilai sepenuhnya, dan invers membentuk pasangan konvers.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu kalimat '$p \to q$', tuliskan tabel 3 baris: `Negasi | Invers | Kontraposisi` dan cek baris BS sebagai penguji cepat (asal=S, negasi=B, kontraposisi=S, invers=B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 'Jika logam dipanaskan, maka ia memuai': Negasi = 'Logam dipanaskan dan tidak memuai'; Invers = 'Jika logam tidak dipanaskan, maka tidak memuai'; Kontraposisi = 'Jika logam tidak memuai, maka tidak dipanaskan'. Latihan: Susun ketiga bentuk tersebut untuk kalimat 'Jika $x = 3$, maka $x^2 = 9$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum tuntas perbandingan dari Bab 4 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi poin kunci pencegahan salah kaprah di Bab 15. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, p. 24).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Jika logam tidak dipanaskan, maka tidak memuai' ketika diminta negasi dari 'Jika logam dipanaskan, maka ia memuai'.</p>
  </details>
  <details>
  <summary><h3>F. Pengantar negasi biimplikasi: $\neg(p \leftrightarrow q)$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung negasi pernyataan dua arah memakai definisi $(p \to q) \land (q \to p)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menjelaskan bahwa $\neg(p \leftrightarrow q) \equiv p \oplus q \equiv (p \land \neg q) \lor (q \land \neg p)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uraikan $p \leftrightarrow q \equiv (p \to q) \land (q \to p)$.</li>
    <li>Terapkan De Morgan pertama: $\neg(p \to q) \lor \neg(q \to p)$.</li>
    <li>Substitusi negasi implikasi: $(p \land \neg q) \lor (q \land \neg p) \equiv p \oplus q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi dari biimplikasi menyatakan bahwa kedua komponen mempunyai nilai kebenaran yang berlawanan (satu B, satu S), identik dengan XOR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg(p \leftrightarrow q) \equiv (p \land \neg q) \lor (q \land \neg p) \equiv p \oplus q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Siswa lulus jika dan hanya jika hadir penuh' adalah 'Siswa lulus tetapi tidak hadir penuh, atau ia hadir penuh tetapi tidak lulus'. Latihan: Verifikasi $\neg(p \leftrightarrow q)$ dan $p \oplus q$ pada keempat baris tabel kebenaran!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup melengkapi negasi operator implikasi dan biimplikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara utuh Bab 6.E, Bab 7.B, dan Bab 10.A. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis negasi $p \leftrightarrow q$ sebagai $\neg p \leftrightarrow \neg q$ (salah, karena nilainya justru sama dengan $p \leftrightarrow q$!).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Rangkaian implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perangkaian beberapa implikasi berurutan ($p \to q$ dan $q \to r$), perbedaan antara implikasi bersarang $p \to (q \to r)$ dan $(p \to q) \to r$ (tidak asosiatif!), pengantar intuitif sifat transitif, serta siklus ekuivalensi melingkar ($p \to q \to r \to p$).</p>
  <details>
  <summary><h3>A. Sifat tidak asosiatif: $p \to (q \to r)$ vs $(p \to q) \to r$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa operator implikasi tidak bersifat asosiatif sehingga tanda kurung wajib diperhatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan baris pembeda antara kedua pengelompokan tanda kurung pada rangkaian tiga variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari $\land$ dan $\lor$, tanda kurung pada implikasi berantai mengubah nilai kebenaran.</li>
    <li>Baris pembeda cepat: saat $p$=S, $q$=B, $r$=S.</li>
    <li>Konvensi standar matematika: $p \to q \to r$ tanpa kurung biasanya dimaknai sebagai konjungsi $(p \to q) \land (q \to r)$ dalam rantai penurunan, atau asosiatif kanan $p \to (q \to r)$ dalam sintaksis formal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator implikasi bersifat tidak asosiatif karena secara umum $(p \to q) \to r \not\equiv p \to (q \to r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji baris $(p,q,r) = (\text{S}, \text{B}, \text{S})$: $p \to (q \to r) = \text{S} \to \text{S} = \text{B}$, sedangkan $(p \to q) \to r = \text{B} \to \text{S} = \text{S}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $(p,q,r) = (\text{S}, \text{S}, \text{S})$: $(S \to S) \to S = B \to S = S$, sedangkan $S \to (S \to S) = S \to B = B$. Latihan: Tentukan nilai kedua ekspresi tersebut saat $p$=B, $q$=B, $r$=S!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman fungsional (*currying*) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan prioritas dari Bab 1.E dan Bab 6.D. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda kurung pada $(p \to q) \to r$ karena mengira implikasi bersifat asosiatif seperti konjungsi.</p>
  </details>
  <details>
  <summary><h3>B. Konversi bersarang (ekspor): $(p \land q) \to r \equiv p \to (q \to r)$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah dua syarat bertahap menjadi satu konjungsi anteseden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan memakai hukum ekspor untuk menyederhanakan kalimat bersyarat ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kiri: 'Jika $p$ dan $q$, maka $r$'.</li>
    <li>Bentuk kanan: 'Jika $p$, maka (jika $q$, maka $r$)'.</li>
    <li>Bukti aljabar cepat lewat ekuivalensi material: $\neg p \lor (\neg q \lor r) \equiv \neg(p \land q) \lor r$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum ekspor (<em>exportation</em>) menyatakan bahwa dua implikasi bersarang $p \to (q \to r)$ ekuivalen dengan satu implikasi beranteseden konjungsi $(p \land q) \to r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$(p \land q) \to r \equiv \neg(p \land q) \lor r \equiv (\neg p \lor \neg q) \lor r \equiv \neg p \lor (\neg q \lor r) \equiv p \to (q \to r)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika Anda adalah anggota, maka jika Anda membeli $> \text{Rp}200\text{ ribu}$, Anda dapat diskon' identik dengan 'Jika Anda adalah anggota DAN membeli $> \text{Rp}200\text{ ribu}$, maka Anda dapat diskon'. Latihan: Ubah bentuk 'Jika hujan, maka jika jalanan licin, kendaraan harus melambat' ke satu implikasi tunggal!</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum inferensi turunannya tidak dibahas di sini (milik Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna dalam membedah kalimat hukum bertingkat di Bab 12 dan Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3, Table 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $p \to (q \to r)$ sama dengan $(p \to q) \to r$ (salah kaprah karena tertukar posisi kurung).</p>
  </details>
  <details>
  <summary><h3>C. Rantai transitif: $p \to q$ dan $q \to r$ menghasilkan $p \to r$</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara merangkai beberapa implikasi berurutan bagai efek domino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan hubungan langsung antara awal dan akhir dari suatu rantai implikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola berantai: $p \to q$, $q \to r$, maka bila $p$ benar otomatis $r$ benar ($p \to r$).</li>
    <li>Analogi domino: jatuhnya kartu pertama menjatuhkan kartu kedua lalu kartu ketiga.</li>
    <li>Catatan batas: silogisme hipotetik sebagai aturan inferensi formal dibahas penuh di Buku 12.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai implikasi menghubungkan konsekuen dari satu implikasi menjadi anteseden bagi implikasi berikutnya: $(p \to q) \land (q \to r) \implies (p \to r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan pasangan implikasi hingga sisi kanan satu pernyataan cocok persis dengan sisi kiri pernyataan berikutnya, lalu sambungkan awal ke akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) Jika rajin berlatih ($p$), maka nilai meningkat ($q$). (2) Jika nilai meningkat ($q$), maka lulus seleksi ($r$). Rantai langsung: $p \to r$ ('Jika rajin berlatih, maka lulus seleksi'). Latihan: Sambungkan rantai tiga langkah: $a \to b$, $c \to d$, $b \to c$ menjadi satu implikasi dari $a$ ke $d$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal validitas argumen berada di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan alasan mengapa rantai panjang sering dipakai dalam definisi dan penurunan rumus. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung $p \to q$ dengan $r \to q$ untuk menyimpulkan $p \to r$ (rantai terputus karena arah panah kedua terbalik).</p>
  </details>
  <details>
  <summary><h3>D. Kontraposisi dari rantai implikasi</h3></summary>
  <p><strong>Catatan:</strong> Membalik seluruh arah rantai implikasi menggunakan kontraposisi serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik rantai $p \to q \to r$ menjadi rantai ekuivalen $\neg r \to \neg q \to \neg p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontraposisi dari $p \to q$ adalah $\neg q \to \neg p$.</li>
    <li>Kontraposisi dari $q \to r$ adalah $\neg r \to \neg q$.</li>
    <li>Digabung menjadi rantai mundur: $\neg r \to \neg q \to \neg p$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rantai implikasi dapat dibalik arahnya dengan menegasi setiap suku dan membalik urutan panahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang dari belakang ke depan sambil menambahkan tanda $\neg$ di setiap proposisi (gunakan involusi bila sudah negatif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rantai 'Kabel putus ($p$) $\to$ listrik padam ($q$) $\to$ server mati ($r$)'. Dibalik menjadi 'Server menyala ($\neg r$) $\to$ listrik menyala ($\neg q$) $\to$ kabel utuh ($\neg p$)'. Latihan: Balik rantai implikasi $\neg a \to b \to \neg c$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk rantai konjungsi implikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5 dengan Bab 11.C. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, Sec. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan tetapi lupa menegasikan suku tengah ($q$).</p>
  </details>
  <details>
  <summary><h3>E. Siklus tertutup tiga pernyataan ekuivalen ($p \to q \to r \to p$)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara membuktikan bahwa tiga pernyataan seluruhnya saling ekuivalen hanya dengan 3 panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa siklus $p \to q \to r \to p$ cukup untuk menjamin semua pasang pernyataan saling biimplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daripada membuktikan 6 implikasi (3 pasang biimplikasi), cukup buktikan 3 implikasi melingkar.</li>
    <li>Dari siklus $p \to q$, $q \to r$, $r \to p$, otomatis didapat $p \to r$, $q \to p$, dan $r \to q$.</li>
    <li>Pola standar buku teks matematika ('Pernyataan berikut seluruhnya ekuivalen:').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah siklus implikasi tertutup ($p \to q$, $q \to r$, $r \to p$) secara logis ekuivalen dengan konjungsi semua biimplikasi berpasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $p \leftrightarrow q \leftrightarrow r$, cukup susun satu lintasan melingkar tertutup yang mengunjungi ketiga pernyataan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan segitiga $ABC$ sama sisi ($p$) $\iff$ sama sudut ($q$) $\iff$ semua sudut $60^\circ$ ($r$), cukup buktikan $p \to q$, $q \to r$, dan $r \to p$! Latihan: Jika diketahui $a \to b$, $b \to c$, dan $c \to a$, bagaimana cara menunjukkan $a \leftrightarrow c$?</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema lengkap graf berarah terhubung kuat berada di Matematika Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak efisiensi penggunaan rantai implikasi sebelum masuk ke aturan sehari-hari Bab 12. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan $p \to q$, $q \to r$, dan $p \to r$ lalu mengira siklus sudah tertutup (padahal tidak ada jalan kembali dari $r$ ke $p$!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Implikasi dan aturan sehari-hari</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep implikasi ke dalam pembacaan aturan sekolah, peraturan lalu lintas, ketentuan diskon, dan pengumuman publik—termasuk membedakan aturan yang mengikat satu arah dari aturan dua arah serta menganalisis kapan aturan benar-benar dilanggar.</p>
  <details>
  <summary><h3>A. Membedakan aturan satu arah dari aturan dua arah di dunia nyata</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir bahwa setiap peraturan otomatis berlaku sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pengumuman umum untuk menentukan apakah berlaku $\to$ atau $\leftrightarrow$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan satu arah: 'Jika nilai $\ge 75$, lulus' (bagaimana jika $< 75$? Apakah boleh ada ujian susulan?).</li>
    <li>Aturan dua arah: 'Peserta berhak mendapat sertifikat jika dan hanya jika hadir $\ge 80\%$'.</li>
    <li>Bahaya membuat asumsi tersirat di luar teks aturan tertulis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika dokumen resmi, aturan 'Jika $p$, maka $q$' hanya mengikat kondisi $p$; ia tidak otomatis mengatur keadaan saat $\neg p$ terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pisahkan apa yang <em>dinyatakan eksplisit</em> oleh teks ($p \to q$) dari apa yang sekadar diasumsikan pembaca ($\neg p \to \neg q$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Brosur: 'Jika belanja $\ge \text{Rp}100\text{ ribu}$, dapat gratis ongkir'. Aturan ini tidak melarang toko memberi gratis ongkir kepada pelanggan baru yang belanja $\text{Rp}50\text{ ribu}$! Latihan: Tentukan apakah kalimat 'Jika membawa kartu member, dapat diskon $10\%$' melarang non-member mendapat diskon lewat promo lain!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada analisis teks logis, bukan interpretasi hukum perdata.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.C dengan kajian kasus jaminan produk Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Otomatis menganggap 'Jika tidak belanja $\ge \text{Rp}100\text{ ribu}$, pasti tidak dapat gratis ongkir' padahal brosur tidak menulis 'hanya jika'.</p>
  </details>
  <details>
  <summary><h3>B. Aturan lalu lintas dan rambu bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tanda perintah dan larangan berkendara sebagai implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah rambu dan aturan jalan menjadi implikasi beserta kontraposisinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: 'Jika lampu merah menyala, kendaraan wajib berhenti'.</li>
    <li>Kontraposisi: 'Jika kendaraan tidak berhenti, maka lampu merah tidak menyala' (jika patuh aturan).</li>
    <li>Kondisi pelanggaran (negasi): lampu merah menyala DAN kendaraan tidak berhenti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan terhadap aturan lalu lintas berarti tidak pernah terjadi keadaan pelanggaran $p \land \neg q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis aturan sebagai $p \to q$, lalu tulis kondisi tilang/pelanggaran sebagai $p \land \neg q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika melaju di atas $60\text{ km/jam}$ di zona sekolah, pengendara ditilang'. Pengendara yang melaju $45\text{ km/jam}$ ($p$=S) patuh aturan. Pengendara melaju $70\text{ km/jam}$ ($p$=B) dan lolos tidak ditilang ($q$=S) menunjukkan penegakan aturan gagal. Latihan: Tuliskan kontraposisi dan negasi dari 'Jika mengendarai motor, wajib memakai helm'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail undang-undang lalu lintas negara.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.B dan Bab 10.A ke konteks keseharian. (Sumber: University of Portland, Section 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai pengendara yang melaju $40\text{ km/jam}$ dan tetap diberhentikan polisi untuk cek surat sebagai pelanggaran aturan kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Ketentuan promo, potongan harga, dan kupon</h3></summary>
  <p><strong>Catatan:</strong> Membedah syarat belanja menggunakan gabungan konjungsi, disjungsi, dan implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji siapa saja pembeli yang berhak mendapat promo dari teks iklan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali syarat berlapis: minimal belanja DAN metode bayar tertentu.</li>
    <li>Mengenali syarat 'hanya berlaku jika' sebagai panah keluar ($p \to q$).</li>
    <li>Menguji kasus batas seperti nilai belanja tepat di ambang batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teks promosi dagang sering menggabungkan $(s_1 \land s_2) \to d$ untuk syarat cukup dan $d \to s_3$ untuk syarat perlu ('hanya jika').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah setiap kalimat promo menjadi implikasi terpisah, lalu substitusikan profil keranjang belanja pembeli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Promo: 'Gratis ongkir berlaku hanya jika belanja $\ge \text{Rp}150\text{ ribu}$ ($b$)'. Jika pembeli mendapat gratis ongkir ($g$), pasti $b$ benar ($g \to b$). Namun belanja $\text{Rp}200\text{ ribu}$ ($b$) bisa saja tidak dapat gratis ongkir jika kuota harian habis. Latihan: Apa perbedaan antara 'Dapat hadiah jika belanja $100$ ribu' dan 'Dapat hadiah hanya jika belanja $100$ ribu'?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi logis teks promo tanpa kalkulasi persen diskon rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan baca kritis sebelum membedah garansi di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kata 'hanya jika' pada promo berarti 'pasti langsung dapat'.</p>
  </details>
  <details>
  <summary><h3>D. Menulis ulang peringatan larangan menjadi implikasi positif</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tanda peringatan negatif menjadi format implikasi terstruktur yang mudah dipahami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan aturan berbentuk larangan ('Dilarang ...') menjadi implikasi dan kontraposisinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: 'Dilarang masuk jika tidak memakai masker' ($\neg m \to \neg k$).</li>
    <li>Kontraposisi positif: 'Jika masuk, maka wajib memakai masker' ($k \to m$).</li>
    <li>Menghindari tumpukan kata negatif yang membingungkan pengunjung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kontraposisi positif sering kali jauh lebih jelas dan ringkas daripada bentuk negatif ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah larangan menjadi $\neg a \to \neg b$, lalu ambil kontraposisinya menjadi $b \to a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada pengembalian dana jika segel telah dibuka' ($\neg s \to \neg r$, dengan $s$: segel utuh, $r$: ada refund). Kontraposisi positifnya: 'Jika ada pengembalian dana, maka segel masih utuh' ($r \to s$). Latihan: Ubah 'Tidak boleh ikut praktikum tanpa jas lab' menjadi implikasi positif!</p>
  <h4>Batas Cakupan</h4>
  <p>Penerjemahan praktis tanpa analisis retorika iklan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.E ke dalam tata tulis dokumen operasional. (Sumber: Philadelphia University, Ch 1: Logic and Proofs, p. 23–24).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik arah panah saat mengubah kalimat larangan menjadi kalimat positif.</p>
  </details>
  <details>
  <summary><h3>E. Mendeteksi aturan yang saling bertentangan dalam satu pengumuman</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi dua atau lebih kalimat bersyarat yang berlaku bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan situasi ketika dua aturan berbeda menghasilkan konsekuensi yang saling menegasikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh benturan: Aturan 1 ($p \to q$) dan Aturan 2 ($p \to \neg q$).</li>
    <li>Jika $p$ terjadi, maka $q$ sekaligus $\neg q$ dituntut — kontradiksi!</li>
    <li>Cara penyelesaian: perjelas prioritas pengecualian atau tambahkan syarat pembeda pada anteseden.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sekumpulan aturan disebut <em>konsisten</em> jika terdapat minimal satu penugasan nilai kebenaran yang membuat seluruh aturan sekaligus bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah ada skenario yang membuat kedua anteseden sama-sama B sementara konsekuennya saling bertolak belakang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan 1: 'Jika tamu VIP ($v$), wajib lewat pintu timur ($t$)'. Aturan 2: 'Jika tidak bawa undangan ($u$), dilarang lewat pintu timur ($\neg t$)'. Jika seorang tamu VIP lupa membawa undangan ($v \land \neg u$), kedua aturan bertabrakan! Latihan: Tentukan syarat tambahan agar kedua aturan tersebut tidak lagi bertabrakan!</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan konsistensi formal (*SAT solver*) berada di luar cakupan buku dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung menuju audit klausul jaminan produk di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tidak ada masalah selama masing-masing aturan masuk akal jika dibaca sendirian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Mengubah kalimat menjadi implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kamus terjemahan lengkap berbagai ungkapan bahasa alami (seperti 'setiap kali', 'selama', 'kecuali', 'hanya jika', 'tidak bisa ... tanpa ...') menjadi bentuk standar $p \to q$, beserta uji verifikasi balik.</p>
  <details>
  <summary><h3>A. Daftar lengkap ungkapan yang berpola $p \to q$</h3></summary>
  <p><strong>Catatan:</strong> Katalog referensi cepat untuk mengubah berbagai gaya kalimat bahasa Indonesia ke bentuk $p \to q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan sekurangnya 8 variasi kalimat menjadi implikasi standar tanpa ragu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Jika $p$, maka $q$'; '$q$ jika $p$'; '$q$ apabila $p$'; 'Bila $p$, $q$'.</li>
    <li>'$p$ mengakibatkan $q$'; '$p$ hanya jika $q$'; 'Setiap kali $p$, $q$'.</li>
    <li>'$p$ cukup untuk $q$'; '$q$ perlu untuk $p$'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh ungkapan pada daftar di atas mempunyai nilai kebenaran identik dengan $p \to q$ setelah kamus $p, q$ ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan pola kata kunci dengan daftar, lalu pastikan klausa mana yang berperan sebagai syarat cukup ($p$) dan mana yang syarat perlu ($q$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap kali lampu indikator berkedip, baterai lemah' menjadi $k \to l$. 'Listrik menyala perlu bagi berjalannya komputer' menjadi $m \to s$ (komputer berjalan $\to$ listrik menyala). Latihan: Ubah 'Hadir tepat waktu cukup untuk mendapat poin kehadiran' ke simbol panah!</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan kamus linguistik umum; terbatas pada kalimat proposisional formal.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum dan memperluas Bab 1.C, 1.D, dan Bab 8.E. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal pola posisi kiri-kanan alih-alih peran klausa terhadap kata kunci.</p>
  </details>
  <details>
  <summary><h3>B. Mengubah pola '$p$, kecuali $q$' menjadi implikasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kata 'kecuali' secara akurat menggunakan $\neg q \to p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat pengecualian menjadi implikasi standar dan membuktikan kesetaraannya dengan $p \lor q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan baku: '$p$, kecuali $q$' berarti 'jika tidak $q$, maka $p$' ($\neg q \to p$).</li>
    <li>Bukti ekuivalensi: $\neg q \to p \equiv \neg\neg q \lor p \equiv q \lor p \equiv p \lor q$.</li>
    <li>Alternatif kontrapositif: $\neg p \to q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika standar, '$p$ kecuali $q$' (<em>$p$ unless $q$</em>) dimodelkan sebagai $\neg q \to p$ (setara dengan $p \lor q$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: jadikan klausa sesudah kata 'kecuali' sebagai $q$, negasikan menjadi $\neg q$, lalu arahkan panah menuju $p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pertandingan dilanjutkan, kecuali turun hujan lebat' ($l$: lanjut, $h$: hujan lebat) diterjemahkan menjadi $\neg h \to l$ ('Jika tidak hujan lebat, pertandingan dilanjutkan'). Latihan: Ubah 'Akses ditolak, kecuali memiliki izin khusus' menjadi bentuk implikasi $\neg q \to p$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menyelesaikan pengantar singkat kata 'kecuali' dari Buku 03 Bab 13.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan jembatan mulus antara operator disjungsi dan implikasi. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis '$p$ kecuali $q$' sebagai $q \to \neg p$ tanpa mengecek bahwa makna 'kecuali' pada konteks dasar justru memicu $p$ saat $\neg q$.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah pola 'tidak mungkin $p$ tanpa $q$' menjadi implikasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan larangan kombinasi menjadi pernyataan bersyarat $p \to q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat '$p$ tidak terjadi tanpa $q$' ke bentuk implikasi maupun kontraposisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Tidak mungkin $p$ tanpa $q$' berarti $\neg(p \land \neg q)$.</li>
    <li>Dengan hukum De Morgan pertama: $\neg p \lor q \equiv p \to q$.</li>
    <li>Artinya $q$ adalah syarat perlu bagi $p$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ungkapan 'tidak bisa $p$ tanpa $q$' melarang keadaan $p \land \neg q$, sehingga tepat ekuivalen dengan $p \to q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti pola 'tidak ada $p$ tanpa $q$' langsung menjadi $p \to q$ (atau $\neg q \to \neg p$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada sukses tanpa kerja keras' berarti $\text{sukses} \to \text{kerja keras}$ (kerja keras adalah syarat perlu untuk sukses, bukan jaminan tunggal!). Latihan: Ubah 'Siswa tidak boleh ujian tanpa kartu peserta' menjadi bentuk implikasi $p \to q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implikasi kausal yang lebih kuat dari implikasi material.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung negasi implikasi dari Bab 10.A secara terbalik. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'tidak ada sukses tanpa kerja keras' sebagai 'kerja keras $\to$ sukses' (terbalik arah panah).</p>
  </details>
  <details>
  <summary><h3>D. Mengubah kalimat disjungsi menjadi implikasi ($
eg p 	o q$)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan ekuivalensi material secara dua arah untuk mengubah 'atau' menjadi 'jika–maka'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pernyataan berbentuk $a \lor b$ menjadi implikasi yang setara maknanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari $a \lor b \equiv \neg(\neg a) \lor b \equiv \neg a \to b$.</li>
    <li>Dari komutatif: $a \lor b \equiv b \lor a \equiv \neg b \to a$.</li>
    <li>Setiap disjungsi selalu punya dua bentuk implikasi ekuivalen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pernyataan 'A atau B' dapat ditulis ulang sebagai 'Jika bukan A, maka B' maupun 'Jika bukan B, maka A'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih salah satu klausa untuk dinegasikan menjadi anteseden, ganti $\lor$ dengan $\to$, dan biarkan klausa lainnya menjadi konsekuen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kunci ada di saku atau di atas meja' ($s \lor m$) ekuivalen dengan 'Jika kunci tidak di saku, maka ia di atas meja' ($\neg s \to m$). Latihan: Tulis dua bentuk implikasi ekuivalen dari 'Kamu bayar tunai atau menggunakan kartu debit'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan ekuivalensi material dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan Bab 2.C ke dua arah konversi. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menegasikan klausa yang dipindah ke depan panah sehingga menulis $s \to m$.</p>
  </details>
  <details>
  <summary><h3>E. Uji verifikasi balik: memastikan arah panah tidak terbalik</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa ulang setiap hasil terjemahan kalimat dengan satu contoh penyangkal hipotetis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hasil konversinya benar-benar setia pada maksud kalimat asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah uji 1: tentukan satu skenario yang menurut kalimat asli bernilai S (melanggar).</li>
    <li>Langkah uji 2: masukkan skenario itu ke rumus panah Anda; nilainya wajib S (B $\to$ S).</li>
    <li>Jika rumus malah memberi B, berarti arah panah terbalik atau tanda negasi kurang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji pelanggaran adalah metode verifikasi paling cepat karena setiap implikasi hanya memiliki tepat satu baris Salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tanya: 'Skenario konkret apa yang membuat kalimat asli ini terbukti bohong?' Cocokkan dengan $p \land \neg q$ dari rumus Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Kamu dapat masuk taman hanya jika membawa tiket'. Kalimat ini dilanggar bila 'kamu masuk taman TANPA tiket' ($m \land \neg t$). Maka rumus benar adalah $m \to t$ (bukan $t \to m$). Latihan: Gunakan uji pelanggaran untuk memverifikasi terjemahan kalimat 'Setiap kali alarm mati, pintu terkunci'!</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi standar pemeriksaan mandiri di seluruh bab terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 10.A ke dalam rutinitas verifikasi terjemahan. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumpulkan jawaban terjemahan tanpa pernah menguji kasus pelanggarannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Implikasi berkuantor sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi jembatan ringan dari logika proposisional menuju rumpun 02 (Logika Predikat): mengenali kalimat 'Semua $A$ adalah $B$' sebagai implikasi umum, mengapa 'Tidak semua' bukan 'Semua bukan', serta peran contoh penyangkal tunggal.</p>
  <details>
  <summary><h3>A. Membaca 'Semua $A$ adalah $B$' sebagai pola implikasi umum</h3></summary>
  <p><strong>Catatan:</strong> Memahami hubungan intuitif antara himpunan semua objek dan kalimat bersyarat 'jika $x$ anggota $A$, maka $x$ anggota $B$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat 'Semua $A$ adalah $B$' menjadi pola bersyarat 'Untuk setiap $x$, jika $x \in A$, maka $x \in B$'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: 'Semua persegi adalah segiempat' $\equiv$ 'Jika suatu bangun persegi, maka ia segiempat'.</li>
    <li>Penggunaan variabel objek $x$ secara intuitif tanpa kalkulus kuantor formal.</li>
    <li>Konversnya ('Semua segiempat adalah persegi') jelas belum tentu benar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat universal positif 'Semua $A$ adalah $B$' secara struktural adalah implikasi yang berlaku bagi seluruh objek $x$ di semesta pembicaraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah 'Semua $A$ adalah $B$' menjadi 'Jika $x$ adalah $A$, maka $x$ adalah $B$'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Semua burung memiliki sayap' diubah menjadi 'Jika $x$ adalah burung, maka $x$ memiliki sayap'. Latihan: Ubah kalimat 'Setiap bilangan kelipatan $10$ pasti habis dibagi $5$' menjadi pola implikasi umum!</p>
  <h4>Batas Cakupan</h4>
  <p>Teori formal kuantor universal dan eksistensial ($\forall, \exists$) menjadi materi utama rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan materi implikasi Buku 04 dengan prasyarat rumpun 02. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan 'Semua $A$ adalah $B$' sebagai konjungsi '$x$ adalah $A$ dan $x$ adalah $B$'.</p>
  </details>
  <details>
  <summary><h3>B. Menegasikan 'Semua $A$ adalah $B$' menjadi 'Ada $A$ yang bukan $B$'</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan negasi implikasi ($p \land \neg q$) pada kalimat berpola 'semua'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk negasi tepat dari 'Semua $A$ adalah $B$' tanpa jatuh pada jebakan 'Semua $A$ bukan $B$'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi dari 'semua memenuhi $A \to B$' adalah 'ada minimal satu yang melanggar $A \to B$'.</li>
    <li>Karena negasi $A \to B$ adalah $A \land \neg B$, hasilnya: 'Ada $A$ yang bukan $B$'.</li>
    <li>Contoh: negasi 'Semua siswa hadir' adalah 'Ada minimal satu siswa yang tidak hadir'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi dari pernyataan universal positif ('Semua $A$ adalah $B$') adalah pernyataan eksistensial ('Ada $A$ yang tidak $B$').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti kata 'Semua' menjadi 'Ada' dan negasikan bagian konsekuennya saja (biarkan subjek $A$ tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Semua bilangan prima bersifat ganjil' adalah 'Ada bilangan prima yang tidak ganjil' (yakni angka $2$). Latihan: Tentukan negasi dari 'Setiap peserta membawa kartu pelajar'!</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan lengkap manipulasi negasi kuantor bertingkat berada di rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung rumus negasi implikasi dari Bab 10.A. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.4, Table 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan 'Semua siswa lulus' menjadi 'Semua siswa tidak lulus' (terlalu ekstrem!).</p>
  </details>
  <details>
  <summary><h3>C. Satu contoh penyangkal sudah cukup meruntuhkan 'Semua $A$ adalah $B$'</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan asimetri antara membuktikan 'semua' dan membantah 'semua'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa satu kasus $A \land \neg B$ cukup untuk menggugurkan klaim universal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk membuktikan 'Semua $A$ adalah $B$' benar, seluruh anggota $A$ tanpa kecuali harus diperiksa.</li>
    <li>Untuk membuktikannya Salah, cukup tunjukkan SATU anggota $A$ yang gagal memenuhi $B$.</li>
    <li>Contoh klasik: membantah 'Semua angsa berwarna putih' cukup dengan 1 angsa hitam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu contoh penyangkal tunggal sudah bernilai bukti sah bahwa pernyataan universal 'Semua $A$ adalah $B$' bernilai Salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu objek yang memenuhi syarat $A$ sekaligus melanggar $B$; jangan buang waktu mencari objek di luar $A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 'Untuk semua bilangan bulat $n$, nilai $n^2 + n + 41$ adalah prima' gagal karena saat $n = 41$, nilainya $41(43)$ yang bukan prima! Cukup 1 angka itu untuk mematahkan klaim. Latihan: Cari satu contoh penyangkal untuk klaim 'Semua segiempat bersisi sama panjang adalah persegi'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas induksi matematika (milik rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan *counterexample* pada Bab 10.B. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila 100 kasus pertama benar, maka klaim 'Semua $A$ adalah $B$' sudah pasti terbukti benar.</p>
  </details>
  <details>
  <summary><h3>D. Kontraposisi sederhana pada kalimat 'Semua $A$ adalah $B$'</h3></summary>
  <p><strong>Catatan:</strong> Membalik kalimat universal menjadi 'Semua bukan-$B$ adalah bukan-$A$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kontraposisi pada kalimat kategori 'Semua/Setiap'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola asal: 'Semua $A$ adalah $B$' ($x \in A \to x \in B$).</li>
    <li>Kontraposisi: 'Semua bukan-$B$ adalah bukan-$A$' ($x \notin B \to x \notin A$).</li>
    <li>Padanan bahasa: 'Tidak ada $A$ yang bukan $B$' dan 'Setiap bukan-$B$ bukan $A$'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sama seperti implikasi tunggal, kalimat 'Semua $A$ adalah $B$' selalu ekuivalen dengan 'Semua bukan-$B$ adalah bukan-$A$'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar posisi $A$ dan $B$ lalu tambahkan kata 'bukan/tidak' pada masing-masing kategori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Semua mamalia menyusui anaknya' ekuivalen dengan 'Semua hewan yang tidak menyusui anaknya bukan mamalia'. Latihan: Tuliskan bentuk kontraposisi dari 'Semua logam menghantarkan listrik'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas silogisme kategorik Aristotelian secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 5 ke dalam kalimat berkategori. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah 'Semua $A$ adalah $B$' menjadi 'Semua bukan-$A$ adalah bukan-$B$' (invers, tidak ekuivalen!).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Rumpun 02: kapan notasi $\forall$ dan $\exists$ dibutuhkan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas ekspresi kalimat tanpa kuantor agar pembaca siap naik tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa logika proposisional murni tidak cukup untuk membedah pernyataan bernilai variabel $x$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalimat '$x > 5$' belum menjadi proposisi sebelum $x$ diberi nilai atau diikat kuantor.</li>
    <li>Perbedaan makna '$\forall x (x > 0 \to x^2 > 0)$' dengan pernyataan tunggal tanpa $x$.</li>
    <li>Pratinjau topik rumpun 02 (*Logika Predikat dan Inferensi*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat terbuka (<em>predicate</em>) mengandung variabel bebas yang membutuhkan nilai spesifik atau pengikat kuantor ($\forall$ 'untuk semua' / $\exists$ 'ada') untuk menjadi proposisi bernilai B/S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi variabel yang masih bebas ($x, y, n$) sebelum mencoba menyusun tabel kebenaran proposisional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'Jika $x$ genap, maka $x^2$ genap' sebenarnya diam-diam berarti 'Untuk setiap bilangan bulat $x$, jika $x$ genap maka $x^2$ genap'. Latihan: Identifikasi mana dari dua kalimat ini yang merupakan kalimat terbuka: '$2 + 3 = 5$' atau '$x + 3 = 5$'?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai pengantar transisi; tidak menurunkan aturan inferensi kuantor.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup jembatan menuju Rumpun 02 dalam struktur seri Logika Matematika. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuat tabel kebenaran B/S untuk variabel bebas '$x$' seolah-olah ia adalah huruf proposisi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Kesalahan umum implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan yang paling sering muncul saat menalar dengan implikasi dan biimplikasi: membalik menjadi konvers, mengganti dengan invers, menegasikan secara keliru menjadi $p \to \neg q$, menuntut hubungan sebab-akibat fisis, serta mengacaukan arah syarat perlu dan syarat cukup. Seluruh analisis berhenti pada struktur nilai kebenaran; katalog formal sesat pikir menjadi milik Buku 31.</p>
  <details>
  <summary><h3>A. Menyamakan implikasi dengan konversnya ($p \to q$ vs. $q \to p$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan implikasi asli dari kebalikannya pada konteks harian dan matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan membantah anggapan keliru bahwa kebenaran $p \to q$ otomatis menjamin kebenaran $q \to p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan pasangan nilai kebenaran pembeda: saat $p$ salah dan $q$ benar, $p \to q$ bernilai B sedangkan $q \to p$ bernilai S.</li>
    <li>Menganalisis contoh matematika sederhana: '$x = 2 \to x^2 = 4$' benar, tetapi '$x^2 = 4 \to x = 2$' salah karena $x = -2$.</li>
    <li>Mengenali kapan konvers kebetulan ikut benar (yaitu pada pernyataan biimplikasi $p \leftrightarrow q$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi $p \to q$ tidak ekuivalen secara logis dengan konversnya $q \to p$ ($p \to q \not\equiv q \to p$). Keduanya berbeda pada baris $(p=\text{S}, q=\text{B})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan $q \to p$ tidak selalu benar meski $p \to q$ benar, cukup berikan satu contoh penyangkal (<em>counterexample</em>) dengan $q = \text{B}$ dan $p = \text{S}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika server mati, maka situs tidak dapat diakses' benar, tetapi situs tidak dapat diakses belum memastikan server mati (bisa jadi jaringan pengguna terputus). Latihan: Berikan satu contoh penyangkal untuk konvers dari 'Jika suatu bilangan habis dibagi 4, maka bilangan itu genap'!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketidakekuivalenan tabel kebenaran; nama dan analisis sesat pikir formal (<em>affirming the consequent</em>) menjadi cakupan Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4 dan Bab 5 tentang konvers serta kontraposisi. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.1; University of Portland, Section 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalimat 'Jika $p$ maka $q$' selalu bisa dibalik seenaknya hanya karena kedua frasa sering muncul bersamaan.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan implikasi dengan inversnya ($\neg p \to \neg q$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menyangkal anteseden tidak membatalkan konsekuen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dengan tabel kebenaran maupun contoh konkret bahwa $p \to q$ tidak ekuivalen dengan $\neg p \to \neg q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan kolom $p \to q$ dan $\neg p \to \neg q$ pada baris $(p=\text{S}, q=\text{B})$.</li>
    <li>Mengingatkan bahwa invers adalah kontraposisi dari konvers, sehingga invers selalu sejalan dengan konvers, bukan dengan implikasi awal.</li>
    <li>Menyajikan contoh keputusan sehari-hari agar jebakan invers mudah diingat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers $\neg p \to \neg q$ secara logis ekuivalen dengan konvers $q \to p$, bukan dengan $p \to q$. Baris pembeda dari $p \to q$ adalah $(p=\text{S}, q=\text{B})$, ketika $p \to q$ benar tetapi $\neg p \to \neg q$ salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mendengar aturan 'Jika $p$ maka $q$', jangan menyimpulkan 'Jika bukan $p$ maka bukan $q$'; periksa apakah $q$ masih bisa terjadi melalui sebab atau jalur lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan 'Jika membayar tunai, mendapat diskon 5%' tidak otomatis berarti 'Jika tidak membayar tunai, tidak mendapat diskon' (bisa saja kartu debit tertentu juga berdiskon). Latihan: Buatlah satu contoh situasi nyata di mana $p \to q$ benar tetapi inversnya $\neg p \to \neg q$ salah!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan inferensi formal <em>denying the antecedent</em> yang berada di Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4 dan Bab 5 serta menjadi pengantar bagi kewaspadaan membaca syarat pada Bab 17. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan 'tidak' di kedua sisi implikasi mempertahankan makna aslinya.</p>
  </details>
  <details>
  <summary><h3>C. Negasi implikasi yang keliru ($p \to \neg q$ atau $\neg p \to \neg q$)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan paling umum saat menulis ingkaran dari kalimat bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan negasi implikasi yang benar ($p \land \neg q$) dari dua bentuk ingkaran palsu ($p \to \neg q$ dan $\neg p \to \neg q$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji ketiga rumus pada baris $(p=\text{S}, q=\text{B})$ dan $(p=\text{S}, q=\text{S})$.</li>
    <li>Menegaskan bahwa negasi dari sebuah implikasi bukanlah implikasi baru, melainkan pernyataan fakta yang melanggar janji (konjungsi).</li>
    <li>Menghubungkan kembali ke hukum De Morgan melalui transformasi $p \to q \equiv \neg p \lor q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi baku implikasi adalah $\neg(p \to q) \equiv p \land \neg q$. Rumus $p \to \neg q$ bernilai B saat $p = \text{S}$, padahal $\neg(p \to q)$ wajib bernilai S saat $p = \text{S}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengingkari 'Jika $p$ maka $q$', pertahankan $p$ tetap benar lalu ingkari $q$, sambungkan dengan kata 'dan' (bukan 'jika... maka...').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Jika lampu hijau, kendaraan boleh jalan' adalah 'Lampu hijau dan kendaraan tidak boleh jalan', bukan 'Jika lampu hijau, kendaraan tidak boleh jalan'. Latihan: Tuliskan negasi yang benar dari 'Jika hari ini Jumat, perpustakaan tutup cepat'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke negasi kuantor kompleks yang berada di Rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan Bab 10 (*Negasi implikasi*) dan Buku 03 (Hukum De Morgan). (Sumber: Lumen Learning, DeMorgan's Laws; Rosen, Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mempertahankan kata 'jika... maka...' ketika diminta menegasikan kalimat implikasi.</p>
  </details>
  <details>
  <summary><h3>D. Menuntut hubungan sebab-akibat fisis pada implikasi material</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan makna logika material dari kausalitas ilmiah atau relevansi topik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerima nilai kebenaran implikasi material meski $p$ dan $q$ tidak berhubungan secara kausal di dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan kalimat 'Jika bulan terbuat dari keju, maka $2+2=4$' (benar secara material) dari pernyataan ilmiah sebab-akibat.</li>
    <li>Menjelaskan mengapa logika klasik hanya peduli pada kombinasi nilai kebenaran B/S, bukan mekanisme fisika.</li>
    <li>Menunjukkan peran definisi material ini dalam pembuktian matematika agar tetap konsisten tanpa celah kasus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi material $p \to q$ didefinisikan murni oleh fungsi kebenaran: salah hanya jika $p = \text{B}$ dan $q = \text{S}$. Ia tidak mensyaratkan $p$ menjadi penyebab fisis dari $q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengevaluasi implikasi dalam soal logika formal, abaikan apakah kedua klausa 'nyambung' secara topik; cukup tentukan nilai B/S masing-masing lalu baca baris tabel kebenaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika $7$ adalah bilangan genap, maka air membeku pada $0^\circ\text{C}$' bernilai B karena antesedennya S dan konsekuennya B. Latihan: Tentukan nilai kebenaran 'Jika $3 > 5$, maka segitiga memiliki empat sisi'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika relevansi atau logika kondisional non-klasik secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 2 dan Bab 3 tentang tabel kebenaran dan anteseden salah. (Sumber: Stanford Encyclopedia of Philosophy, <em>Propositional Logic</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kalimat implikasi bernilai 'salah' atau 'tidak masuk akal' hanya karena kedua bagiannya tidak saling berhubungan secara fisis.</p>
  </details>
  <details>
  <summary><h3>E. Mengacaukan syarat perlu dengan syarat cukup</h3></summary>
  <p><strong>Catatan:</strong> Membetulkan penukaran peran '$p$ syarat cukup bagi $q$' dan '$q$ syarat perlu bagi $p$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan ungkapan 'cukup untuk', 'perlu untuk', dan 'hanya jika' ke arah panah yang tepat tanpa tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghafal jangkar arah panah: Cukup $\to$ Perlu (anteseden = syarat cukup, konsekuen = syarat perlu).</li>
    <li>Menguji dengan kasus ekstrem: tanpa syarat perlu, hasil pasti gagal; dengan syarat cukup, hasil pasti tercapai.</li>
    <li>Membandingkan dua kalimat mirip: 'mendaftar adalah syarat perlu lulus' vs. 'nilai 100 adalah syarat cukup lulus'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $p \to q$, $p$ adalah syarat cukup bagi $q$ (kehadiran $p$ mencukupi untuk menjamin $q$), sedangkan $q$ adalah syarat perlu bagi $p$ (ketiadaan $q$ mustahil disertai $p$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kalimat '$A$ adalah syarat perlu bagi $B$' dengan bertanya: 'Bisakah $B$ terjadi tanpa $A$?' Jika tidak bisa, arah panahnya adalah $B \to A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memiliki tiket adalah syarat perlu untuk naik kereta ($T_{\text{naik}} \to T_{\text{tiket}}$), bukan syarat cukup (Anda masih harus datang tepat waktu). Latihan: Tentukan arah panah dari 'Lulus ujian teori adalah syarat perlu untuk memperoleh SIM'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian ekuivalensi dua arah yang memerlukan teorema matematika lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan Bab 8 (*Syarat perlu dan cukup*) untuk persiapan soal cerita di Bab 17. (Sumber: Stanford CS103, Mathematical Logic Lecture 05; Philadelphia University, Ch. 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan '$p$ hanya jika $q$' menjadi $q \to p$ alih-alih $p \to q$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan tabel implikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pelatihan terstruktur menyusun tabel kebenaran untuk ekspresi majemuk yang melibatkan implikasi, biimplikasi, negasi, konjungsi, dan disjungsi. Fokusnya adalah disiplin urutan operasi (presedensi), ketepatan kolom perantara, serta deteksi tautologi dan kontradiksi secara mandiri.</p>
  <details>
  <summary><h3>A. Tabel implikasi sederhana dan variasinya</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan dan ketelitian pada 4 baris untuk bentuk $p \to q$, $q \to p$, $\neg p \to q$, dan $p \to \neg q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi tabel 2 variabel dengan variasi negasi tanpa salah satu pun baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga urutan baku pasangan input $(p, q)$: BB, BS, SB, SS.</li>
    <li>Membuat kolom terpisah untuk $\neg p$ atau $\neg q$ sebelum mengevaluasi panah.</li>
    <li>Menandai satu-satunya baris bernilai S pada setiap variasi implikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tabel 2 variabel memiliki $2^2 = 4$ baris kombinasi nilai kebenaran; setiap implikasi tunggal $X \to Y$ bernilai S tepat pada baris di mana $X = \text{B}$ dan $Y = \text{S}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis kolom $p, q$, (2) tulis kolom negasi bila ada, (3) cari baris dengan anteseden B dan konsekuen S lalu isi S, (4) isi semua baris sisa dengan B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\neg p \to q$, kolom $\neg p$ adalah SSBB; baris dengan $\neg p=\text{B}$ dan $q=\text{S}$ hanya baris ke-4 (SS), sehingga hasil akhirnya BBB S. Latihan: Susun tabel kebenaran lengkap untuk $p \to \neg q$ dan tentukan baris mana yang bernilai S!</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 2 variabel proposisi; tabel 3 variabel dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang dan memperkuat keterampilan dari Bab 2 serta Buku 03. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak kolom implikasi bernegasi di kepala tanpa menuliskan kolom perantara $\neg p$ atau $\neg q$.</p>
  </details>
  <details>
  <summary><h3>B. Tabel ekspresi campuran dengan tanda kurung dan prioritas operator</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan urutan prioritas: $\neg$, lalu $\land/\lor$, lalu $\to$, lalu $\leftrightarrow$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rumus majemuk seperti $(p \land q) \to (p \lor q)$ dan $\neg p \lor q \leftrightarrow (p \to q)$ dengan urutan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meninjau aturan presedensi operator proposisional saat tanda kurung tidak lengkap.</li>
    <li>Memecah ekspresi panjang menjadi sub-ekspresi kolom demi kolom.</li>
    <li>Memeriksa apakah dua rumus berbeda memiliki kolom akhir identik (ekuivalensi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Presedensi baku (tertinggi ke terendah): tanda kurung $()$, negasi $\neg$, konjungsi $\land$, disjungsi $\lor$, implikasi $\to$, biimplikasi $\leftrightarrow$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi operator paling luar (terakhir dievaluasi), lalu bangun kolom dari komponen terkecil menuju operator utama tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\neg p \land q \to r$, evaluasi diartikan $((\neg p) \land q) \to r$, bukan $\neg(p \land (q \to r))$. Pada baris $(p, q, r) = (\text{S}, \text{B}, \text{S})$, diperoleh $\neg p = \text{B}$, lalu $\neg p \land q = \text{B} \land \text{B} = \text{B}$, dan hasil akhir $\text{B} \to \text{S} = \text{S}$; sedangkan pada $(p, q, r) = (\text{B}, \text{B}, \text{S})$, diperoleh $\neg p \land q = \text{S}$ sehingga $\text{S} \to \text{S} = \text{B}$. Latihan: Susun tabel kebenaran untuk $(p \lor q) \to (p \land q)$ dan bandingkan hasilnya dengan $p \leftrightarrow q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi Polandia atau parsing pohon sintaksis abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan aturan prioritas dari Bab 6 dan Buku 03. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi ekspresi selalu dari kiri ke kanan tanpa mengindahkan presedensi operator maupun tanda kurung.</p>
  </details>
  <details>
  <summary><h3>C. Menguji tautologi, kontradiksi, dan kontingensi dengan implikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan hasil akhir tabel kebenaran menjadi selalu benar, selalu salah, atau campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan status logis suatu ekspresi implikasi/biimplikasi melalui seluruh kolom akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek contoh tautologi penting: $(p \to q) \leftrightarrow (\neg q \to \neg p)$ dan $((p \to q) \land p) \to q$.</li>
    <li>Mengecek contoh kontradiksi penting: $(p \to q) \land (p \land \neg q)$.</li>
    <li>Membedakan kontingensi seperti $p \to q$ dan $p \leftrightarrow q$ yang bergantung pada nilai input.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tautologi: semua baris kolom akhir bernilai B. Kontradiksi: semua baris bernilai S. Kontingensi: memuat minimal satu B dan minimal satu S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel lengkap, lalu pindai kolom utama dari baris pertama hingga terakhir tanpa melewatkan satu pun baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(p \to q) \lor (q \to p)$ selalu bernilai B (tautologi) karena tidak mungkin $p=\text{B}, q=\text{S}$ sekaligus $q=\text{B}, p=\text{S}$. Latihan: Buktikan lewat tabel apakah $p \to (q \to p)$ merupakan tautologi, kontradiksi, atau kontingensi!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke aturan derivasi alami atau metode resolusi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5, Bab 7, dan Bab 10; menyiapkan pemahaman dasar sebelum masuk Buku 12 (Aturan Inferensi). (Sumber: Stanford Encyclopedia of Philosophy, <em>Classical Logic</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu rumus adalah tautologi hanya setelah mengecek 2 atau 3 baris tanpa memeriksa seluruh baris.</p>
  </details>
  <details>
  <summary><h3>D. Tabel 3 variabel: menguji rantai implikasi (8 baris)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel 8 baris untuk $p, q, r$ pada ekspresi $((p \to q) \land (q \to r)) \to (p \to r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun 8 kombinasi input secara sistematis dan memverifikasi sifat transitif implikasi secara tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pengisian baku 8 baris: $p$ = BBBB SSSS, $q$ = BB SS BB SS, $r$ = B S B S B S B S.</li>
    <li>Menghitung kolom $(p \to q)$, $(q \to r)$, konjungsinya, lalu $(p \to r)$.</li>
    <li>Menemukan bahwa kolom utama selalu B di kedelapan baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 3 variabel proposisi terdapat $2^3 = 8$ baris. Transitivitas implikasi menyatakan bahwa $((p \to q) \land (q \to r)) \to (p \to r)$ adalah tautologi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan per kolom dari kiri ke kanan; beri garis pembatas atau warna berbeda setiap 4 baris agar mata tidak melompat baris saat membandingkan nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris $(p=\text{B}, q=\text{S}, r=\text{S})$, $p \to q$ bernilai S sehingga anteseden konjungsi bernilai S, maka seluruh implikasi utama bernilai B. Latihan: Lengkapi tabel 8 baris untuk $((p \leftrightarrow q) \land (q \leftrightarrow r)) \to (p \leftrightarrow r)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel 4+ variabel (16+ baris) yang tidak praktis dikerjakan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuktian tabel bagi materi Bab 11 (*Rangkaian implikasi*). (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacak urutan kombinasi B/S sehingga ada baris yang terduplikasi atau terlewat dari total 8 baris.</p>
  </details>
  <details>
  <summary><h3>E. Trik cepat: menguji apakah suatu implikasi mungkin bernilai salah</h3></summary>
  <p><strong>Catatan:</strong> Mencari baris pelanggar secara langsung tanpa harus mengisi penuh seluruh 8 atau 16 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan metode penugasan mundur (<em>falsification</em>) untuk mengecek apakah ekspresi implikasi merupakan tautologi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya ada satu cara membuat $A \to B$ salah: paksa $A = \text{B}$ dan $B = \text{S}$ secara bersamaan.</li>
    <li>Jika $A$ dan $B$ memunculkan kontradiksi nilai pada salah satu variabel, berarti implikasi tidak pernah salah (tautologi).</li>
    <li>Jika tidak ada kontradiksi, maka penugasan tersebut langsung menjadi contoh penyangkal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode pemalsuan langsung: asumsikan ekspresi utama bernilai S, lalu turunkan nilai paksa untuk tiap variabel hingga ditemukan kontradiksi atau penugasan sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji $A \to B$: (1) tulis $A=\text{B}$ dan $B=\text{S}$, (2) pecah nilai $B$ dahulu bila $B$ sederhana, (3) substitusikan ke $A$, (4) periksa konsistensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $((p \to q) \land p) \to q$. Agar salah, paksa $q=\text{S}$ dan $(p \to q) \land p = \text{B}$, yang memaksa $p=\text{B}$. Namun saat $p=\text{B}, q=\text{S}$, nilai $p \to q$ menjadi S — kontradiksi! Jadi ekspresi selalu B. Latihan: Gunakan trik cepat untuk menguji apakah $(p \to (q \to r)) \to ((p \to q) \to (p \to r))$ bisa dibuat salah!</p>
  <h4>Batas Cakupan</h4>
  <p>Trik ini berfokus pada intuisi tabel kebenaran; pohon semantik formal (<em>tableau</em>) tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembaca menuju penalaran cepat pada Bab 17 dan Bab 18. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa jika ditemukan 1 penugasan sah tanpa kontradiksi, ekspresi tersebut terbukti bukan tautologi (bukan berarti kontradiksi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh perangkat implikasi dan biimplikasi ke dalam soal cerita berbasis aturan: tata tertib, syarat kelulusan, teka-teki siapa-berkata-benar, pemrograman kondisi sederhana (if-then), serta penerjemahan multi-kalimat menjadi rangkaian syarat yang bersih.</p>
  <details>
  <summary><h3>A. Aturan tata tertib dan syarat kelayakan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan peraturan sekolah, kantor, atau layanan publik menjadi daftar implikasi dan biimplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan paragraf aturan kelayakan menjadi himpunan ekspresi logika dan menguji kasus pelanggaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan aturan 'wajib' (implikasi) dari aturan 'satu-satunya cara / jika dan hanya jika' (biimplikasi).</li>
    <li>Mendeteksi kasus batas di mana peserta memenuhi sebagian syarat tetapi melanggar satu syarat wajib.</li>
    <li>Menerjemahkan ulang hasil evaluasi logika menjadi keputusan tertulis yang jelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap syarat kelayakan berbentuk konjungsi beberapa proposisi atau implikasi: lulus jika dan hanya jika semua syarat wajib terpenuhi ($L \leftrightarrow S_1 \land S_2 \land \dots$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi kata kunci syarat ('wajib', 'hanya jika', 'kecuali', 'setidaknya'), definisikan variabel ($S_1, S_2, L$), lalu tuliskan rumus dan uji profil peserta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Beasiswa diberikan jika dan hanya jika IPK $\ge 3{,}5$ dan tidak ada nilai D.' Jika Budi ber-IPK $3{,}7$ tetapi memiliki satu nilai D, maka $S_1 \land S_2$ bernilai S sehingga Budi tidak menerima beasiswa. Latihan: Tentukan kelayakan peserta jika syarat berbunyi 'Boleh ikut ujian susulan hanya jika memiliki surat dokter atau surat tugas resmi'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan proposisi Boolean tanpa bobot skor numerik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 8, Bab 12, dan Bab 13 dalam skenario praktis. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kata 'atau' dan 'dan' saat membaca syarat gabungan dari teks panjang.</p>
  </details>
  <details>
  <summary><h3>B. Teka-teki logika bersyarat sederhana (jujur dan bohong)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan teka-teki klasik dengan menguji konsistensi nilai kebenaran pernyataan para tokoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan teka-teki 2–3 tokoh menggunakan tabel asumsi dan mengeliminasi kemungkinan yang kontradiktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis pernyataan tiap tokoh sebagai implikasi atau biimplikasi atas variabel status tokoh (jujur/bohong).</li>
    <li>Menguji dua cabang awal (asumsikan tokoh A jujur vs. A bohong) lalu periksa konsistensi.</li>
    <li>Mengingat bahwa pernyataan orang yang berbohong harus bernilai S, termasuk saat pernyataannya berupa implikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tokoh jujur selalu menghasilkan proposisi bernilai B; tokoh pembohong selalu menghasilkan proposisi bernilai S (berarti jika ia mengucapkan $p \to q$, maka yang terjadi justru $p \land \neg q$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan variabel, (2) terjemahkan ucapan ke rumus, (3) buat tabel mini untuk menguji semua kombinasi identitas, (4) pilih satu-satunya baris yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ani berkata 'Jika saya jujur, maka Budi juga jujur.' Jika Ani berbohong, pernyataan implikasinya harus S, yang hanya terjadi jika Ani jujur dan Budi bohong — kontradiksi! Maka Ani pasti jujur, dan karena implikasinya benar, Budi juga harus jujur. Latihan: Jika Cici berkata 'Saya tidak pergi kecuali Dedi pergi', apa yang terjadi bila ucapan Cici terbukti bohong?</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 2–3 tokoh agar tetap dapat diselesaikan manual dengan tabel kebenaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10 (negasi implikasi) secara langsung dalam pemecahan masalah kreatif. (Sumber: Philadelphia University, Ch. 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalimat implikasi yang diucapkan seorang pembohong bernilai benar hanya karena bagian 'jika'-nya salah.</p>
  </details>
  <details>
  <summary><h3>C. Logika kondisi sederhana dalam alur keputusan (if-then)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan 'jika... maka... selain itu...' pada bagan alur atau instruksi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah dua aturan bersyarat tumpang tindih atau meninggalkan celah kasus yang tak tertangani.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan setiap cabang 'jika $A$, lakukan $X$' sebagai implikasi dan memeriksa kombinasi $(A, B)$.</li>
    <li>Mendeteksi kondisi 'jika bukan $A$' vs. cabang terpisah yang mungkin sama-sama bernilai benar.</li>
    <li>Menyederhanakan aturan ganda dengan bantuan kontraposisi atau hukum De Morgan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem aturan, dua implikasi $p \to r_1$ dan $q \to r_2$ disebut lengkap bila $p \lor q$ mencakup semua kemungkinan (tautologi), dan saling lepas bila $\neg(p \land q)$ selalu benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks 2x2 atau tabel 4 baris untuk memeriksa apakah setiap baris mendapat tepat satu keluaran aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan 1: 'Jika suhu $> 30^\circ\text{C}$, nyalakan AC.' Aturan 2: 'Jika suhu $\le 30^\circ\text{C}$ dan ada orang, nyalakan kipas.' Perhatikan celah: bagaimana jika suhu $\le 30^\circ\text{C}$ dan tidak ada orang? Latihan: Tulis kondisi komplemen untuk menutup celah tersebut secara lengkap!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis sintaksis bahasa pemrograman tertentu seperti Python atau C++; cukup bahasa aturan dan notasi logika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan implikasi dengan aplikasi sistem aturan di Buku 12 dan pengantar ilmu komputer. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daftar aturan 'jika... maka...' sudah mencakup semua situasi tanpa memeriksa baris (S, S).</p>
  </details>
  <details>
  <summary><h3>D. Menelusuri rantai syarat bertingkat dalam soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan konsekuensi dari 3–4 kalimat bersyarat yang tersebar secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan beberapa aturan bersyarat menjadi satu rantai deduksi yang valid dan mengetahui kapan tidak ada kesimpulan pasti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah setiap kalimat ke bentuk standar $X \to Y$ (termasuk yang memakai 'hanya jika' atau 'kecuali').</li>
    <li>Menambahkan bentuk kontraposisi $\neg Y \to \neg X$ di samping aturan asli untuk membantu penyambungan rantai.</li>
    <li>Membedakan kesimpulan yang pasti valid dari tebakan konvers/invers.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai deduksi valid mengikuti pola $p_1 \to p_2 \to \dots \to p_k$ sehingga jika $p_1 = \text{B}$ maka $p_k = \text{B}$, atau dengan kontraposisi jika $p_k = \text{S}$ maka $p_1 = \text{S}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua panah $\to$ yang diketahui, cari variabel yang muncul di kanan satu panah dan di kiri panah lain, lalu sambungkan menjadi satu lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) Jika alarm berbunyi, pintu terkunci. (2) Pintu terkunci hanya jika listrik menyala. Hari ini listrik padam. Dari kontraposisi (2), pintu tidak terkunci; dari kontraposisi (1), alarm tidak berbunyi. Latihan: Jika (1) dan (2) benar dan pintu terkunci, apakah alarm pasti berbunyi?</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan penyambungan panah intuitif; nama resmi aturan inferensi (<em>modus tollens</em>, silogisme hipotetis) dibahas resmi di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 5 dan Bab 11 pada narasi kehidupan nyata. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti saat melihat dua kalimat tidak bisa langsung disambung, lupa mengecek bentuk kontraposisinya.</p>
  </details>
  <details>
  <summary><h3>E. Merancang soal cerita bersyarat dan kunci pemeriksaannya</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman puncak dengan menyusun satu soal cerita orisinal lengkap dengan tabel kebenaran dan pembahasan jebakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menciptakan satu skenario aturan yang bebas ambigu serta menyediakan jawaban benar beserta alasan salahnya opsi pengecoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih konteks yang akrab (koperasi sekolah, tiket museum, aturan pinjam buku, jadwal piket).</li>
    <li>Menentukan minimal 3 variabel proposisi, 2 implikasi, dan 1 biimplikasi atau negasi implikasi.</li>
    <li>Menuliskan satu opsi jebakan berbasis konvers dan satu berbasis invers.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita logika yang baik bersifat deterministik: setiap kalimat memiliki tepat satu terjemahan simbolik standar tanpa ketergantungan pada asumsi tersembunyi di luar teks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun konteks $\to$ tulis variabel $\to$ susun aturan dalam kalimat alami $\to$ rumuskan pertanyaan (validitas/negasi/pelanggaran) $\to$ lampirkan verifikasi tabel atau pemalsuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk akses ruang laboratorium ($K$: membawa kartu, $I$: ada instruktur, $J$: memakai jas lab, $A$: boleh masuk), aturan jadi adalah $(K \land I \land J) \to A$. Bila Dinda membawa kartu ($K=\text{B}$), ada instruktur ($I=\text{B}$), memakai jas lab ($J=\text{B}$), tetapi dilarang masuk ($A=\text{S}$), maka $((K \land I \land J) \to A)$ bernilai S (petugas melanggar aturan). Bila Dinda lupa jas lab ($J=\text{S}$) lalu ditolak masuk ($A=\text{S}$), maka implikasi bernilai B. Latihan: Tambahkan aturan 'dilarang masuk kecuali sudah menandatangani tata tertib ($T$)' lalu uji kasus $K=\text{B}, I=\text{B}, J=\text{B}, T=\text{S}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada latihan penulis/pembaca mandiri; rubrik penilaian formal kelas berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca sebelum menangani studi kasus penuh di Bab 18. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan kata sifat kabur ('rajin', 'pantas') yang tidak memiliki kriteria B/S yang tegas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jaminan produk</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh materi Buku 04—implikasi, tabel kebenaran, anteseden salah, konvers/invers/kontraposisi, biimplikasi, syarat perlu dan cukup, serta negasi implikasi—ke dalam satu kajian kasus utuh: membaca, membedah, dan mengaudit klaim jaminan (garansi) produk elektronik dan jasa pengiriman.</p>
  <details>
  <summary><h3>A. Membedah klausul garansi menjadi proposisi atomik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah teks jaminan produk yang padat menjadi daftar variabel B/S yang bersih dan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan fakta klausa garansi menjadi variabel proposisi atomik sebelum menyusun rumus logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi kondisi kejadian kerusakan, syarat bukti pembelian, batas waktu garansi, dan tindakan ganti rugi.</li>
    <li>Menyingkirkan kalimat promosi yang tidak memiliki konsekuensi logis.</li>
    <li>Menetapkan kode huruf jelas seperti $P$ (kerusakan pabrik), $B$ (ada nota asli), $W$ (dalam 12 bulan), $G$ (berhak ganti baru).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proposisi atomik dalam klausul hukum/garansi adalah pernyataan faktual yang dapat diverifikasi bernilai B atau S pada satu klaim pelanggan tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca klausul satu kalimat per satu; tandai setiap kata kerja syarat dengan warna/nomor lalu susun glosarium variabel sebelum membuat rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klausul 'Jika barang mengalami cacat produksi dalam 12 bulan sejak pembelian dan pelanggan menunjukkan nota asli, maka toko mengganti unit baru' dipecah menjadi $(P \land W \land B) \to G$. Latihan: Pecah kalimat 'Garansi hangus jika segel rusak atau unit terkena cairan' menjadi variabel atomik!</p>
  <h4>Batas Cakupan</h4>
  <p>Ini adalah latihan pemodelan logika proposisional, bukan nasihat hukum konsumen atau tafsir undang-undang.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan Bab 13 dan Bab 17 pada dokumen kehidupan nyata. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua kondisi berbeda (misal 'cacat pabrik' dan 'jatuh') ke dalam satu variabel sehingga status klaim menjadi kabur.</p>
  </details>
  <details>
  <summary><h3>B. Memetakan syarat perlu, syarat cukup, dan klausa 'hanya jika' pada garansi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah memiliki nota adalah syarat perlu, cukup, atau biimplikasi untuk klaim garansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah klausa garansi menjanjikan penggantian otomatis atau sekadar memasang prasyarat minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan '$G$ hanya jika $B$' ($G \to B$, nota wajib tetapi belum menjamin ganti) dari 'Jika $B$ maka $G$' ($B \to G$).</li>
    <li>Mendeteksi kapan produsen menggunakan biimplikasi '$G$ jika dan hanya jika $(P \land W \land B)$'.</li>
    <li>Menjelaskan dampak praktis kedua perbedaan tersebut bagi hak pelanggan dan kewajiban toko.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klausul 'garansi berlaku jika dan hanya jika syarat terpenuhi' menutup seluruh celah interpretasi (pelanggan di luar syarat pasti ditolak), sedangkan 'garansi berlaku jika syarat terpenuhi' hanya menjamin satu arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kalimat dengan uji dua arah: (1) Jika syarat terpenuhi, apakah unit pasti diganti? (2) Jika unit diganti, apakah syarat pasti terpenuhi?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toko menulis 'Klaim diterima hanya jika kotak asli masih lengkap.' Pelanggan dengan kotak lengkap tetap bisa ditolak jika kerusakan akibat kelalaian sendiri karena kotak hanya syarat perlu ($G \to K$), bukan syarat cukup. Latihan: Tulis ulang klausa tersebut agar kotak lengkap bersifat syarat perlu tetapi tidak cukup!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum perdata maupun regulasi garansi negara tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6, Bab 7, dan Bab 8 secara menyeluruh. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap syarat tertulis pada kartu garansi otomatis menjadi jaminan penggantian unit begitu syarat itu dipenuhi.</p>
  </details>
  <details>
  <summary><h3>C. Kapan sebuah janji garansi terbukti dilanggar (negasi implikasi)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $\neg(A \to B) \equiv A \land \neg B$ untuk mengaudit skenario sengketa klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan tepat kondisi fakta yang membuktikan toko mengingkari janji garansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan bahwa jika produk tidak rusak ($A = \text{S}$), janji garansi tetap tidak dilanggar (anteseden salah).</li>
    <li>Membuktikan bahwa satu-satunya bukti wanprestasi logis adalah saat seluruh syarat klaim terpenuhi ($A = \text{B}$) namun toko menolak mengganti ($B = \text{S}$).</li>
    <li>Menghindari tuntutan keliru yang hanya berbasis konvers atau invers klausa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Janji garansi $S \to G$ dilanggar secara logis jika dan hanya jika $\neg(S \to G) \equiv S \land \neg G$ bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengaudit sengketa: periksa nilai kebenaran tiap variabel syarat $S$; jika semua benar lalu $G$ salah, janji terbukti dilanggar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Produk cacat pabrik ($P=\text{B}$), masih bulan ke-6 ($W=\text{B}$), ada nota asli ($B=\text{B}$), tetapi toko menolak mengganti ($G=\text{S}$). Maka $(P \land W \land B) \land \neg G = \text{B}$, janji resmi dilanggar! Latihan: Jika nota hilang ($B=\text{S}$) dan toko menolak mengganti ($G=\text{S}$), apakah janji $(P \land W \land B) \to G$ dilanggar?</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian bersifat logis berdasarkan teks klausa, bukan putusan sengketa hukum formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kembali Bab 3 (*Anteseden salah*) dan Bab 10 (*Negasi implikasi*). (Sumber: Lumen Learning, DeMorgan's Laws; Rosen, Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai toko melanggar janji ketika syarat belum lengkap, atau menilai janji 'salah' karena selama ini belum ada produk yang rusak.</p>
  </details>
  <details>
  <summary><h3>D. Kontraposisi dalam prosedur penolakan klaim yang adil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan ringkas agar petugas layanan hanya menarik kesimpulan penolakan yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah klausa garansi menjadi kalimat kontraposisi untuk memeriksa alasan penolakan klaim secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah $(P \land W \land B) \to G$ menjadi $\neg G \to \neg(P \land W \land B) \equiv \neg G \to (\neg P \lor \neg W \lor \neg B)$.</li>
    <li>Menjelaskan makna praktis: bila klaim sah ditolak ($\neg G$), maka minimal salah satu syarat wajib tidak terpenuhi.</li>
    <li>Mendeteksi kesalahan penolakan berbasis invers yang keliru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontraposisi dari implikasi bersyarat majemuk $(S_1 \land S_2 \land S_3) \to G$ adalah $\neg G \to (\neg S_1 \lor \neg S_2 \lor \neg S_3)$ berkat hukum De Morgan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) balik arah panah, (2) negasikan kedua sisi, (3) pecah negasi konjungsi menjadi disjungsi negasi agar alasan penolakan spesifik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah unit memang tidak berhak diganti menurut klausul $(P \land W \land B) \to G$, maka pasti bukan cacat pabrik, atau sudah lewat 12 bulan, atau tidak ada nota asli. Latihan: Tuliskan kontraposisi dari 'Jika pengiriman terlambat dan alamat valid, maka ongkos kirim dikembalikan'!</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada hukum De Morgan dan kontraposisi tingkat proposisional.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5 (*Ekuivalensi kontraposisi*) dengan hukum De Morgan dari Buku 03. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah $\neg(P \land W \land B)$ menjadi $\neg P \land \neg W \land \neg B$ (seolah semua syarat sekaligus harus gagal).</p>
  </details>
  <details>
  <summary><h3>E. Jebakan pemasaran: konvers, invers, dan janji kabur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahasa promosi seperti 'Gratis ongkir!' atau 'Garansi 100% uang kembali' agar pembaca kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali klaim bersyarat tersembunyi, kalimat ambigu, serta perbedaan antara janji satu arah dan dua arah pada iklan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi 'syarat dan ketentuan berlaku' yang mengubah klaim umum menjadi implikasi dengan banyak syarat konjungsi.</li>
    <li>Menemukan jebakan asumsi invers pada slogan 'Daftar member untuk harga spesial'.</li>
    <li>Menyarankan perumusan ulang klaim agar transparan dan bernilai kebenaran tegas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Slogan bersyarat yang tidak menyebutkan syarat eksplisit bersifat eliptis; sebelum dievaluasi sebagai $p \to q$, seluruh syarat tersembunyi harus ditambahkan ke anteseden $p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan tiga hal pada setiap janji iklan: (1) apa tepatnya anteseden $p$? (2) apa tepatnya konsekuen $q$? (3) apakah ini implikasi ($\to$) atau biimplikasi ($\leftrightarrow$)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Slogan 'Beli hari ini, dapat voucer Rp50.000' tidak merinci apakah berlaku untuk semua nominal transaksi; begitu dibuka catatan kecilnya ternyata $p$ memuat 'belanja minimal Rp500.000'. Latihan: Cari satu kalimat janji jaminan atau promo sehari-hari dan ubah menjadi notasi $p \to q$ yang jujur!</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada literasi logika; tidak membahas regulasi periklanan nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 12, Bab 15, dan Bab 17 sebagai bekal berpikir kritis konsumen. (Sumber: Stanford Encyclopedia of Philosophy, <em>Propositional Logic</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima kalimat promosi sepotong sebagai biimplikasi penuh tanpa memeriksa klausa syarat di baliknya.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup Buku 04 dan jembatan ke Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh penguasaan implikasi dan biimplikasi sebelum melangkah ke ekuivalensi dan tabel kebenaran lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri atas 18 bab Buku 04 dan memetakan kesiapan menuju buku berikutnya dalam rumpun 01.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa: memahami arah $p \to q$, baris tunggal S pada $(B, S)$, serta prinsip anteseden salah.</li>
    <li>Daftar periksa: membedakan konvers, invers, kontraposisi; menguasai biimplikasi $p \leftrightarrow q$, syarat perlu vs. cukup, dan negasi $p \land \neg q$.</li>
    <li>Gambaran jembatan menuju Buku 06 (ekuivalensi logis menyeluruh dan penyederhanaan ekspresi) dan Buku 12 (aturan inferensi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan Buku 04 dinyatakan tuntas bila pembaca dapat membedakan nilai kebenaran seluruh variasi $(p \to q, q \to p, \neg p \to \neg q, \neg q \to \neg p, p \leftrightarrow q, \neg(p \to q))$ tanpa tertukar pada 4 baris standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan uji diagnostik singkat 4 pertanyaan (satu translasi 'hanya jika', satu kontraposisi, satu negasi implikasi, satu evaluasi anteseden salah); jika ada salah, kembali ke bab rujukannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kasus mini garansi blender: (1) Jika motor cacat ($C$) dalam 12 bulan ($W$) dan ada nota ($N$), maka unit diganti ($G$): $(C \land W \land N) \to G$; (2) klaim diterima hanya jika segel utuh ($U$): $G \to U$. Profil 1 (Raka): $C=\text{B}, W=\text{B}, N=\text{B}, U=\text{B}, G=\text{S}$ melanggar aturan (1) karena $\text{B} \to \text{S} = \text{S}$. Profil 2 (Sari): $C=\text{B}, W=\text{B}, N=\text{S}, U=\text{B}, G=\text{S}$ tidak melanggar aturan (1) maupun (2) karena anteseden aturan (1) bernilai S ($\text{S} \to \text{S} = \text{B}$) dan $G \to U$ bernilai $\text{S} \to \text{B} = \text{B}$. Latihan: Tulis dalam satu lembar catatan pribadi perbandingan rumus $p \to q$, $\neg p \lor q$, $\neg q \to \neg p$, $p \leftrightarrow q$, dan $\neg(p \to q)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Rumpun 01 bagian implikasi & biimplikasi; tidak mendahului materi aturan inferensi (Buku 12) atau katalog sesat pikir (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 04; merujuk kembali Bab 1–17 serta membuka jalan ke buku berikutnya pada rumpun Logika Proposisional. (Sumber: Rosen, <em>Discrete Mathematics and Its Applications</em>, 8th ed., Ch. 1.1–1.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke pembuktian formal di buku berikutnya saat masih ragu menentukan arah panah pada kalimat 'hanya jika' atau bentuk negasi implikasi.</p>
  </details>
</details>

