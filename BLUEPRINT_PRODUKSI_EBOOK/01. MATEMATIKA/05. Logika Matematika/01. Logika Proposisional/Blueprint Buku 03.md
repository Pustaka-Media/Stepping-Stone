<h1>Kata Hubung: Negasi, Konjungsi, dan Disjungsi</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas secara mendalam tiga kata hubung dasar logika proposisional klasik—negasi ($\neg$), konjungsi ($\land$), dan disjungsi (inklusif $\lor$ serta eksklusif $\oplus$)—beserta tabel kebenaran, urutan pengerjaan lambang, hukum De Morgan dasar untuk negasi pernyataan majemuk, penerjemahan kalimat bahasa Indonesia, dan kajian kasus syarat pendaftaran. Konsep umum pernyataan dan argumen berada di <em>Buku 01 (Pengantar Logika: Pernyataan, Argumen, dan Kebenaran)</em>; pengenalan nilai kebenaran proposisi tunggal berada di <em>Buku 02 (Proposisi dan Nilai Kebenaran)</em>; implikasi dan biimplikasi berada di <em>Buku 04 (Implikasi dan Biimplikasi)</em>; pembuktian formal ekuivalensi logis menyeluruh berada di <em>Buku 06</em>; serta pemetaan ke operasi himpunan berada di <em>Buku 23</em>.</p>

<p><strong>Konvensi Notasi:</strong> Proposisi atomik dilambangkan dengan huruf kecil $p, q, r$. Nilai kebenaran dinyatakan dalam pasangan <strong>B</strong> (Benar) dan <strong>S</strong> (Salah), setara dengan <em>T/F</em> atau <em>1/0</em> dalam literatur berbahasa Inggris.</p>

<details>
<summary><h2>Bab 1: Kata hubung logika</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan konsep kata hubung (operator) logika sebagai pembentuk proposisi majemuk dari proposisi atomik, membedakan aritas uner dan biner, memetakan lambang baku internasional, serta menunjukkan peran sifat fungsi-kebenaran (truth-functionality).</p>
  <details>
  <summary><h3>A. Fungsi penghubung dalam proposisi majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran operator logika dalam menggabungkan atau memodifikasi pernyataan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan proposisi atomik dan proposisi majemuk serta menjelaskan fungsi kata hubung sebagai pembentuk pernyataan baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan proposisi atomik (tidak memuat kata hubung) dan proposisi majemuk (gabungan melalui operator).</li>
    <li>Prinsip fungsi-kebenaran (truth-functionality): nilai kebenaran hasil bergantung penuh pada nilai komponen.</li>
    <li>Peran konteks logika formal dibanding nuansa retoris bahasa sehari-hari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proposisi atomik $p$ adalah pernyataan deklaratif paling sederhana yang bernilai tunggal B atau S. Kata hubung logika adalah operator pembentuk proposisi majemuk yang bersifat <em>truth-functional</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pernyataan dasar terlebih dahulu, beri simbol $p, q, r$, lalu pisahkan kata hubung seperti <em>tidak</em>, <em>dan</em>, atau <em>atau</em> untuk menyusun bentuk simbolisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Jakarta adalah ibu kota dan hujan turun' dipecah menjadi $p$: 'Jakarta adalah ibu kota' dan $q$: 'hujan turun', membentuk proposisi majemuk dengan kata hubung 'dan'. Jika $p$ = B dan $q$ = S, maka nilai gabungannya menjadi S. Latihan: Tentukan apakah kalimat '7 adalah bilangan prima dan ganjil' termasuk proposisi atomik atau majemuk, lalu pecah komponennya!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas operator fungsi-kebenaran klasik dua nilai (B/S), bukan modalitas atau waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi proposisi pada Buku 02 dan menjadi fondasi seluruh Bab 2–18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kata hubung gramatikal seperti 'karena' atau 'meskipun' selalu dapat dimodelkan sama persis dengan 'dan' secara nilai kebenaran.</p>
  </details>
  <details>
  <summary><h3>B. Jenis utama kata hubung: uner vs biner</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan operator logika berdasarkan jumlah proposisi masukan (aritas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan negasi sebagai operator uner dan konjungsi/disjungsi sebagai operator biner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian aritas operator (jumlah operan yang dibutuhkan).</li>
    <li>Operator uner (aritas 1): bekerja pada tepat satu proposisi ($\neg p$).</li>
    <li>Operator biner (aritas 2): menggabungkan tepat dua proposisi ($p \land q$, $p \lor q$, $p \oplus q$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aritas adalah banyaknya argumen atau proposisi masukan yang diterima oleh sebuah kata hubung logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menentukan banyak baris tabel kebenaran dasar, operator uner membutuhkan $2^1 = 2$ baris, sedangkan operator biner membutuhkan $2^2 = 4$ baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ekspresi $\neg(p \land q)$, operator $\land$ adalah biner (menerima $p$ dan $q$), sedangkan $\neg$ adalah uner (menerima satu hasil utuh $(p \land q)$). Latihan: Sebutkan aritas masing-masing operator pada ekspresi $(\neg p) \lor q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator kuantor pada logika predikat.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari aturan urutan pengerjaan lambang pada Bab 9. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ekspresi tidak valid seperti $p \neg q$ karena memperlakukan operator uner negasi seolah-olah operator biner.</p>
  </details>
  <details>
  <summary><h3>C. Lambang masing-masing operator dan padanan literatur</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan notasi matematis, pemrograman, dan teks klasik untuk negasi, konjungsi, dan disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menggunakan lambang standar $\neg, \land, \lor, \oplus$ serta memadankannya dengan notasi alternatif di buku lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi standar buku ini: $\neg$ (negasi), $\land$ (konjungsi), $\lor$ (disjungsi inklusif), $\oplus$ (disjungsi eksklusif).</li>
    <li>Padanan literatur lain: $\sim$ atau $'$ untuk negasi; $\cdot$ atau $\&$ untuk konjungsi; $+$ untuk disjungsi.</li>
    <li>Pentingnya konsistensi notasi dalam satu dokumen pembuktian atau jawaban ujian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol standar matematika: $\neg$ (baca: <em>bukan/tidak</em>), $\land$ (baca: <em>dan</em>), $\lor$ (baca: <em>atau inklusif</em>), dan $\oplus$ (baca: <em>atau eksklusif</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam penulisan formal, gunakan satu keluarga simbol secara konsisten. Jangan mencampur $\sim p \land q$ dengan $\neg p \cdot q$ dalam satu baris jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Notasi pemrograman `!(A && B)` setara secara struktur logika dengan notasi matematika $\neg(p \land q)$. Latihan: Ubahlah ekspresi teks `(~p) + q` ke dalam notasi standar buku ini!</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi gerbang listrik fisik dibahas ringkas sebatas padanan simbol, bukan perancangan rangkaian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kamus simbol tunggal yang digunakan mulai Bab 2 hingga Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara lambang $\land$ (menghadap ke atas seperti huruf A pada <em>And</em>) dan $\lor$ (menghadap ke bawah seperti huruf V).</p>
  </details>
  <details>
  <summary><h3>D. Contoh kalimat sehari-hari berstruktur majemuk</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kalimat bahasa Indonesia sederhana ke bentuk lambang kata hubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali struktur logika di balik kalimat aturan, deskripsi fakta, dan pengumuman sehari-hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi klausa deklaratif positif sebagai atom $p, q$.</li>
    <li>Contoh penggabungan memakai kata 'tidak', 'dan', serta 'atau'.</li>
    <li>Pemisahan antara makna tersirat konteks dan struktur logis formal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan kalimat ke simbol disebut <em>formalisasi</em>, yaitu proses menerjemahkan kalimat alami menjadi rumus proposisional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: 1) Daftar semua klausa deklaratif yang berdiri sendiri. 2) Beri label huruf ($p, q$). 3) Ganti kata hubung dengan simbol $\neg, \land, \lor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Siswa membawa kartu pelajar atau tidak diperbolehkan masuk' dipetakan dengan $p$: 'siswa membawa kartu pelajar' dan $q$: 'siswa diperbolehkan masuk' menjadi $p \lor \neg q$. Latihan: Formalisasikan kalimat 'Angka 12 habis dibagi 3 dan habis dibagi 4'!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kalimat majemuk bertingkat dengan ambigu bahasa alami dibahas tuntas pada Bab 12 dan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi soal cerita pada Bab 15. (Sumber: Lumen Learning, Mathematics for the Liberal Arts: Logic).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kata negatif 'tidak' ke dalam definisi atom $p$, sehingga menyulitkan penerapan hukum negasi nantinya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan sifat fungsi-kebenaran klasik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan tiga asumsi dasar logika klasik yang menopang seluruh kata hubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami prinsip bivalensi, non-kontradiksi, dan ketergantungan nilai kebenaran pada komponen atomiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip bivalensi: setiap proposisi bernilai tepat B atau S.</li>
    <li>Independensi makna semantik luar: nilai kebenaran gabungan hanya ditentukan oleh tabel kebenaran.</li>
    <li>Prinsip penyusunan tabel kombinasi $2^n$ untuk $n$ proposisi berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip bivalensi menyatakan himpunan nilai kebenaran klasik adalah $\{\text{B}, \text{S}\}$ tanpa nilai ketiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n$ proposisi berbeda, jumlah baris tabel kebenaran lengkap adalah $2^n$ ($n=1 \to 2$, $n=2 \to 4$, $n=3 \to 8$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Hujan turun atau bulan terbuat dari keju' tetap bernilai B secara klasik jika 'hujan turun' bernilai B, meskipun kedua klausa tidak berhubungan makna. Latihan: Berapa baris tabel kebenaran untuk pernyataan majemuk yang memuat 4 proposisi berbeda?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika nilai banyak (fuzzy logic) atau logika intuisionistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pembuktian tabel kebenaran pada Bab 6, Bab 7, dan Bab 8. (Sumber: Stanford Encyclopedia of Philosophy, Classical Logic, Sec. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak pernyataan gabungan bernilai benar hanya karena kedua kalimat atomiknya terasa aneh bila digabung bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Negasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kata hubung uner negasi ($\neg$) secara mendalam: definisi dan tabel kebenaran dua baris, aturan negasi ganda (involusi), teknik membentuk negasi kalimat berpredikat dan pertidaksamaan tanpa mengubah makna menjadi sekadar antonim sempit, serta penempatan tanda kurung pada negasi.</p>
  <details>
  <summary><h3>A. Definisi negasi dan tabel kebenaran dua baris</h3></summary>
  <p><strong>Catatan:</strong> Memahami operasi pembalik nilai kebenaran pada satu proposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai kebenaran $\neg p$ untuk setiap kondisi nilai $p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resmi negasi sebagai pembalik nilai kebenaran (B menjadi S, S menjadi B).</li>
    <li>Penyusunan tabel kebenaran 2 baris untuk $p$ dan $\neg p$.</li>
    <li>Pembacaan formal 'tidak benar bahwa $p$' dibanding 'bukan $p$'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $p$ adalah proposisi, maka negasinya $\neg p$ bernilai S apabila $p$ bernilai B, dan bernilai B apabila $p$ bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel kebenaran negasi: baris 1 ($p=\text{B} \Rightarrow \neg p=\text{S}$); baris 2 ($p=\text{S} \Rightarrow \neg p=\text{B}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $p$: '$\sqrt{16} = 4$' (bernilai B), maka $\neg p$: '$\sqrt{16} \neq 4$' (bernilai S). Latihan: Tentukan nilai kebenaran $\neg q$ jika $q$: 'Indonesia memiliki 2 musim, yaitu panas dan salju'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas negasi proposisional tunggal tanpa kuantifikasi universal/eksistensial.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan berulang kali pada Bab 10 dan Bab 11 (hukum De Morgan). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun negasi dengan menulis 'tidak mungkin terjadi' yang mengubah makna faktual menjadi pernyataan modal.</p>
  </details>
  <details>
  <summary><h3>B. Negasi kalimat bernilai dan antonim yang keliru</h3></summary>
  <p><strong>Catatan:</strong> Membedakan negasi logis sejati dari lawan kata (antonim) semantik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk negasi kalimat berkategori majemuk atau berpredikat sifat tanpa jatuh pada jebakan antonim ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa lawan kata 'tinggi' bukan selalu 'pendek' dalam logika.</li>
    <li>Cara aman membentuk negasi: gunakan awalan 'tidak benar bahwa ...' lalu sederhanakan.</li>
    <li>Uji eksklusivitas: $p$ dan $\neg p$ tidak boleh sama-sama S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pernyataan merupakan negasi satu sama lain jika dan hanya jika keduanya selalu berlawanan nilai kebenaran pada setiap keadaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji validitas negasi: tanyakan apakah mungkin $p$ dan kandidat negasinya sama-sama Salah. Jika mungkin sama-sama S, berarti kandidat tersebut bukan negasi sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $p$: 'Nilai ujian Budi adalah 80', negasinya adalah 'Nilai ujian Budi bukan 80' (bukan 'Nilai ujian Budi adalah 0'). Untuk $q$: 'Baju ini berwarna merah', negasinya 'Baju ini tidak berwarna merah' (bukan 'berwarna biru'). Latihan: Tentukan negasi tepat dari 'Semua kursi di kelas penuh' (gunakan 'tidak benar bahwa...')!</p>
  <h4>Batas Cakupan</h4>
  <p>Negasi formal kuantor ($\forall, \exists$) mendalam dibahas pada rumpun 02 (Logika Predikat).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan terjemahan pada Bab 12 dan Bab 13. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan 'Ani lulus' menjadi 'Ani belum pernah sekolah', atau menegasikan 'lampu menyala terang' menjadi 'lampu padam' (padahal bisa redup).</p>
  </details>
  <details>
  <summary><h3>C. Negasi pada pertidaksamaan matematika</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lambang lawan yang presisi untuk relasi urutan bilangan real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik seluruh simbol relasi $=, \neq, <, \le, >, \ge$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel pasangan negasi relasi urutan pada himpunan bilangan real.</li>
    <li>Pentingnya menyertakan atau membuang tanda sama dengan ($=$).</li>
    <li>Contoh pada syarat batas kelulusan dan rentang usia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada garis bilangan real (hukum trikotomi), untuk dua bilangan real $a$ dan $b$, tepat satu dari $a < b$, $a = b$, atau $a > b$ yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan balik simbol: $\neg(a = b) \equiv (a \neq b)$; $\neg(a < b) \equiv (a \ge b)$; $\neg(a \le b) \equiv (a > b)$; $\neg(a > b) \equiv (a \le b)$; $\neg(a \ge b) \equiv (a < b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat $x \ge 75$ memiliki negasi $x < 75$ (bukan $x \le 75$, sebab nilai $x=75$ masuk ke syarat awal). Latihan: Tentukan negasi dari pertidaksamaan $2x - 1 < 9$!</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bilangan real terurut total, bukan himpunan parsial atau bilangan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam kajian syarat pendaftaran pada Bab 14 dan Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menegasikan $x > 10$ menjadi $x < 10$ sehingga melupakan kasus batas $x = 10$.</p>
  </details>
  <details>
  <summary><h3>D. Negasi ganda (hukum involusi)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan dua tanda negasi berurutan kembali ke proposisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami bahwa $\neg(\neg p)$ selalu memiliki nilai kebenaran identik dengan $p$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian hukum involusi memakai tabel kebenaran 2 baris.</li>
    <li>Makna negasi ganda dalam matematika vs bahasa lisan informal.</li>
    <li>Penyederhanaan berantai untuk 3 atau 4 tanda negasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum involusi (negasi ganda) menyatakan bahwa negasi dari negasi suatu proposisi ekuivalen secara logis dengan proposisi itu sendiri: $\neg(\neg p) \equiv p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah tanda negasi berurutan $k$: jika $k$ genap, hasilnya setara $p$; jika $k$ ganjil, hasilnya setara $\neg p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\neg\neg\neg p$ memiliki $k = 3$ (ganjil), sehingga nilainya sama dengan $\neg p$. Jika $p$ = B, maka $\neg p$ = S, $\neg\neg p$ = B, $\neg\neg\neg p$ = S. Latihan: Sederhanakan nilai $\neg\neg(\neg\neg q)$ jika $q$ = S!</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku dalam logika klasik; logika intuisionistik tidak selalu menerima $\neg\neg p \to p$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah penyederhanaan wajib sesudah menerapkan hukum De Morgan di Bab 10–11. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'tidak mungkin ia tidak hadir' berarti penekanan rasa negatif yang semakin kuat, padahal secara logis berarti 'ia hadir'.</p>
  </details>
  <details>
  <summary><h3>E. Cakupan tanda kurung pada negasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir antara $\neg p \land q$ dan $\neg(p \land q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan negasi lokal yang hanya mengenai satu atom dengan negasi global yang mengenai seluruh pernyataan kurung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas tinggi operator negasi terhadap operator biner.</li>
    <li>Perbandingan tabel kebenaran $\neg p \land q$ dengan $\neg(p \land q)$.</li>
    <li>Penggunaan tanda kurung untuk kejelasan struktur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan (<em>scope</em>) negasi adalah sub-rumus tepat di sebelah kanan simbol $\neg$ yang nilainya dibalik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanpa tanda kurung, $\neg p \land q$ dibaca $(\neg p) \land q$. Untuk membalik gabungan, tanda kurung wajib ditulis: $\neg(p \land q)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kondisi $p$ = B dan $q$ = B, $(\neg p) \land q = \text{S} \land \text{B} = \text{S}$, sementara untuk $p$ = S dan $q$ = S, $(\neg p) \land q = \text{B} \land \text{S} = \text{S}$ tetapi $\neg(p \land q) = \neg\text{S} = \text{B}$! Latihan: Hitung nilai kedua ekspresi tersebut saat $p$ = S dan $q$ = S!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan prioritas lengkap seluruh operator dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah baca ekspresi sebelum mempelajari hukum De Morgan (Bab 10–11). (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\neg p \lor q$ ketika maksud sebenarnya adalah 'tidak benar bahwa $p$ atau $q$' ($\neg(p \lor q)$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konjungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kata hubung biner konjungsi ($\land$, 'dan') yang bernilai Benar hanya ketika kedua komponennya sama-sama Benar, sifat komutatif-asosiatif-idempotennya, kata penghubung setara dalam bahasa Indonesia (seperti 'tetapi' dan 'meskipun'), serta penerapannya pada syarat berganda.</p>
  <details>
  <summary><h3>A. Definisi konjungsi dan syarat nilai benar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip 'semua harus terpenuhi' pada operator DAN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan konjungsi $p \land q$ serta menentukan nilainya pada keempat kombinasi kebenaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resmi: $p \land q$ bernilai B hanya jika $p$ = B dan $q$ = B sekaligus.</li>
    <li>Kondisi gugur (falsifying case): cukup satu komponen S untuk membuat konjungsi S.</li>
    <li>Analogi sakelar listrik seri (dua sakelar harus sama-sama tertutup).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjungsi $p \land q$ (baca: '$p$ dan $q$') adalah operator biner yang bernilai B jika dan hanya jika kedua proposisi $p$ dan $q$ bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ringkas: $\text{B} \land \text{B} = \text{B}$; tiga kombinasi lainnya ($\text{B}\land\text{S}, \text{S}\land\text{B}, \text{S}\land\text{S}$) seluruhnya bernilai S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan $p$: '$10$ genap' (B) dan $q$: '$10$ habis dibagi $3$' (S). Maka $p \land q$ bernilai S karena syarat $q$ gagal. Latihan: Tentukan nilai kebenaran '$5 > 2$ dan $5$ adalah bilangan ganjil'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel kebenaran formal 4 baris dibahas lengkap di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan sifat dengan disjungsi inklusif di Bab 4. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pernyataan $p \land q$ 'setengah benar' jika satu benar dan satu salah; logika klasik hanya mengenal B atau S.</p>
  </details>
  <details>
  <summary><h3>B. Konjungsi berantai untuk tiga pernyataan atau lebih</h3></summary>
  <p><strong>Catatan:</strong> Memperluas syarat 'semua benar' ke rangkaian $p \land q \land r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi konjungsi majemuk panjang secara cepat dengan mencari satu saja komponen yang bernilai Salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat asosiatif konjungsi: $(p \land q) \land r \equiv p \land (q \land r)$.</li>
    <li>Strategi evaluasi cepat (*short-circuit*): berhenti dan nyatakan S saat menemukan satu S.</li>
    <li>Jumlah kombinasi benar pada $n$ variabel konjungsi selalu tepat 1 dari $2^n$ baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjungsi $n$ pernyataan $p_1 \land p_2 \land \dots \land p_n$ bernilai B jika dan hanya jika seluruh $p_i$ bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa ekspresi panjang, cari komponen paling mudah diverifikasi terlebih dahulu. Jika ditemukan satu S, hasil akhir langsung S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada syarat masuk: usia $\ge 17$ (B) $\land$ punya kartu identitas (B) $\land$ tidak melanggar aturan (S), seluruh syarat langsung bernilai S. Latihan: Dari 8 baris tabel kebenaran $p \land q \land r$, berapa baris yang bernilai S?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas probabilitas gabungan peristiwa bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam penyusunan tabel syarat seleksi di Bab 14 dan Bab 18. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira urutan tanda kurung mengubah nilai kebenaran pada deretan yang seluruhnya menggunakan $\land$.</p>
  </details>
  <details>
  <summary><h3>C. Padanan bahasa Indonesia: tetapi, namun, meskipun, selain itu</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kata hubung kontrastif bahasa alami yang secara logika tetap berupa konjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat bertentangan retoris seperti 'tetapi' dan 'walaupun' menjadi simbol $\land$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 'tetapi' secara nilai kebenaran sama dengan 'dan'.</li>
    <li>Daftar kata hubung konjungtif setara: *dan, serta, tetapi, namun, melainkan, meskipun, walaupun, sedangkan*.</li>
    <li>Perbedaan nuansa penekanan rasa bahasa dengan kesamaan tabel kebenaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata hubung kontrastif adalah kata hubung yang memberi nuansa pertentangan harapan bagi pembaca, tetapi menuntut kedua klausa sama-sama terjadi (benar) secara faktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memformalkan kalimat 'A, tetapi B', ganti kata 'tetapi' dengan $\land$ sehingga menjadi $p \land q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Hari ini cerah, tetapi angin bertiup kencang' menuntut kedua hal benar terjadi. Dengan $p$: 'hari ini cerah' dan $q$: 'angin bertiup kencang', simbolnya adalah $p \land q$. Latihan: Formalisasikan kalimat 'Rina rajin belajar, meskipun nilainya belum maksimal'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis nilai kebenaran proposisional tanpa pragmatika gaya bahasa.</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam lagi pada Bab 13 (Kata hubung dalam bahasa Indonesia). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari pemakaian simbol $\land$ ketika melihat kata 'tetapi' lalu mengiranya sebagai negasi.</p>
  </details>
  <details>
  <summary><h3>D. Sifat dasar konjungsi: komutatif, identitas, dan dominasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan hukum aljabar dasar yang hanya melibatkan operator $\land$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ungkapan konjungsi yang mengandung konstanta B, S, atau pengulangan atom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutatif: $p \land q \equiv q \land p$.</li>
    <li>Idempoten: $p \land p \equiv p$.</li>
    <li>Identitas: $p \land \text{B} \equiv p$ dan dominasi: $p \land \text{S} \equiv \text{S}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum dominasi menyatakan nilai S menyerap seluruh ekspresi konjungsi, sedangkan nilai B bersifat netral (identitas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan penyederhanaan langsung: bila terlihat $\land \text{S}$, ganti seluruh blok menjadi S; bila terlihat $\land \text{B}$, hapus $\land \text{B}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi $(p \land \text{B}) \land (q \land \text{S})$ langsung disederhanakan menjadi $p \land \text{S} \equiv \text{S}$ tanpa perlu membuat tabel kebenaran. Latihan: Sederhanakan $(r \land r) \land \text{B}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal seluruh keluarga hukum ekuivalensi berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menyederhanakan kombinasi tiga hubung pada Bab 8. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar hukum identitas dan dominasi dengan menulis $p \land \text{S} \equiv p$.</p>
  </details>
  <details>
  <summary><h3>E. Konjungsi dalam syarat rentang interval bilangan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan notasi matematika terpadu seperti $a < x < b$ sebagai konjungsi tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah pertidaksamaan ganda menjadi dua proposisi konjungsi agar dapat dinegasikan dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna tersirat notasi $a \le x \le b$ sebagai $(a \le x) \land (x \le b)$.</li>
    <li>Uji nilai $x$ di dalam interval, di batas, dan di luar interval.</li>
    <li>Jebakan penulisan batas yang terbalik atau tidak konsisten.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertidaksamaan ganda $a < x < b$ adalah singkatan dari konjungsi $(a < x) \land (x < b)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah sebuah nilai $x$ memenuhi interval, uji kedua ketaksamaan secara terpisah lalu gabungkan hasilnya dengan aturan $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat suhu ruang server $18 \le T \le 24$ berarti $(T \ge 18) \land (T \le 24)$. Untuk $T = 26$: B $\land$ S = S (di luar syarat). Latihan: Pecah syarat $0 < x \le 10$ menjadi konjungsi dua pernyataan, lalu uji untuk $x = 0$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas interval real tunggal; gabungan beberapa interval dibahas pada Bab 4 (Disjungsi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum menegasikan syarat interval memakai De Morgan pada Bab 10. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis notasi salah seperti $10 < x < 5$ yang secara konjungsi selalu bernilai S (kontradiksi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Disjungsi inklusif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kata hubung biner disjungsi inklusif ($\lor$, 'atau' dalam arti minimal satu benar), syarat bernilai Salah satu-satunya, analogi rangkaian paralel, sifat aljabar dasar, serta pemakaian frasa 'dan/atau' pada syarat teknis.</p>
  <details>
  <summary><h3>A. Definisi disjungsi inklusif dan satu-satunya syarat Salah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep 'setidaknya satu benar' yang dipakai sebagai standar 'atau' dalam matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai kebenaran $p \lor q$ serta mengingat bahwa ia bernilai S hanya saat kedua komponen S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resmi disjungsi inklusif ($\lor$): benar bila $p$ benar, $q$ benar, atau keduanya benar.</li>
    <li>Kasus salah tunggal: $p \lor q = \text{S}$ hanya jika $p = \text{S}$ dan $q = \text{S}$.</li>
    <li>Analogi dua sakelar listrik paralel (lampu menyala jika minimal satu sakelar tertutup).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Disjungsi inklusif $p \lor q$ bernilai B apabila sekurang-kurangnya satu dari $p$ atau $q$ bernilai B, dan bernilai S jika dan hanya jika keduanya S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ringkas: $\text{S} \lor \text{S} = \text{S}$; tiga kombinasi lainnya ($\text{B}\lor\text{B}, \text{B}\lor\text{S}, \text{S}\lor\text{B}$) bernilai B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat beasiswa: 'IPK $\ge 3{,}5$ atau aktif organisasi'. Jika siswa memiliki IPK $3{,}7$ (B) dan juga aktif organisasi (B), maka ia tetap memenuhi syarat ($B \lor B = B$). Latihan: Tentukan nilai kebenaran '$2 > 5$ atau $3$ adalah bilangan genap'!</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan langsung dengan disjungsi eksklusif berada di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Tabel kebenaran penuh 4 baris disusun pada Bab 7. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak kasus 'keduanya benar' pada simbol $\lor$ karena terbawa kebiasaan kata 'atau' di menu restoran.</p>
  </details>
  <details>
  <summary><h3>B. Makna 'dan/atau' dalam kontrak, aturan, dan matematika</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani ambiguitas bahasa sehari-hari dengan kejelasan simbol inklusif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan kata 'atau' dalam peraturan maupun dokumen resmi bermakna inklusif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa teks hukum dan akademik sering menulis eksplisit 'dan/atau'.</li>
    <li>Contoh kasus di mana kedua pilihan boleh diambil bersamaan (diskon, syarat keahlian).</li>
    <li>Konvensi default matematika: setiap kata 'atau' tanpa keterangan tambahan dianggap inklusif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika matematika formal, 'dan/atau' adalah penegasan bahasa untuk operator disjungsi inklusif $\lor$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dengan pertanyaan: 'Apakah kalimat tetap berlaku jika kedua pernyataan benar bersamaan?' Jika ya, gunakan $\lor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pelamar menguasai Python atau SQL' pada lowongan kerja menganggap pelamar yang menguasai keduanya justru lebih baik, sehingga bermakna inklusif ($p \lor q$). Latihan: Tentukan apakah kalimat 'Anda boleh memilih bonus tunai atau voucer, tidak keduanya' termasuk inklusif!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kalimat aturan yang ambigu secara semantik diperdalam pada Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bekal penting saat membedah kajian kasus pendaftaran Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'dan/atau' memerlukan simbol baru di luar $\lor$.</p>
  </details>
  <details>
  <summary><h3>C. Sifat dasar disjungsi: komutatif, asosiatif, identitas, dan dominasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan hukum penyederhanaan ekspresi yang hanya memakai operator $\lor$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan disjungsi yang melibatkan konstanta B, S, atau pengulangan variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutatif ($p \lor q \equiv q \lor p$) dan asosiatif ($(p \lor q) \lor r \equiv p \lor (q \lor r)$).</li>
    <li>Idempoten ($p \lor p \equiv p$).</li>
    <li>Identitas ($p \lor \text{S} \equiv p$) dan dominasi ($p \lor \text{B} \equiv \text{B}$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada disjungsi inklusif, nilai B mendominasi (menyerap seluruh ungkapan menjadi B), sedangkan S bersifat netral (identitas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila terlihat $\lor \text{B}$ pada rangkaian murni disjungsi, hasil akhir langsung B; bila terlihat $\lor \text{S}$, cukup buang bagian $\lor \text{S}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(p \lor \text{S}) \lor (\text{B} \lor q)$ langsung disederhanakan menjadi $p \lor \text{B} \equiv \text{B}$. Latihan: Sederhanakan ekspresi $r \lor (r \lor \text{S})$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum distributif antara $\land$ dan $\lor$ dibahas sekilas di Bab 8 dan formal di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan secara dual dengan sifat konjungsi pada Bab 3.D. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar hukum dominasi dengan menulis $p \lor \text{S} \equiv \text{S}$.</p>
  </details>
  <details>
  <summary><h3>D. Disjungsi berantai untuk banyak alternatif</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pernyataan panjang seperti $p \lor q \lor r \lor s$ secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah kombinasi benar dan menggunakan strategi evaluasi cepat untuk disjungsi majemuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip 'cukup satu benar untuk membuat seluruh kalimat benar'.</li>
    <li>Jumlah baris bernilai B pada disjungsi $n$ variabel adalah $2^n - 1$.</li>
    <li>Strategi *short-circuit*: berhenti saat menemukan satu komponen B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Disjungsi $p_1 \lor p_2 \lor \dots \lor p_n$ bernilai B jika minimal satu $p_i$ bernilai B, dan S hanya saat seluruh $p_i$ bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $n$ variabel berbeda, hanya ada 1 kombinasi yang menghasilkan S (semua S), sehingga $2^n - 1$ kombinasi menghasilkan B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada syarat masuk 'bawa KTP $\lor$ SIM $\lor$ Paspor', seseorang yang hanya membawa Paspor (S $\lor$ S $\lor$ B) tetap lolos. Latihan: Untuk 4 variabel disjungsi berantai, berapa banyak baris tabel kebenaran yang bernilai B?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas probabilitas gabungan kejadian saling lepas.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pengerjaan soal cerita syarat alternatif pada Bab 14–15. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi seluruh klausa panjang padahal klausa pertama sudah bernilai B, atau salah menghitung $2^n - 1$.</p>
  </details>
  <details>
  <summary><h3>E. Disjungsi dalam gabungan selang pertidaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana himpunan bagian terpisah seperti $x < 2$ atau $x > 8$ ditulis secara logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan syarat di luar suatu rentang sebagai disjungsi dua pertidaksamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa syarat 'di luar rentang 2 hingga 8' tidak boleh ditulis memakai 'dan'.</li>
    <li>Pola umum: $x < a \lor x > b$ (untuk $a < b$).</li>
    <li>Uji titik dalam, batas, dan luar terhadap gabungan selang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan dua selang terpisah dinyatakan sebagai disjungsi inklusif $(x < a) \lor (x > b)$ dengan $a < b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu titik uji di tiap wilayah garis bilangan ($x < a$, $a \le x \le b$, $x > b$) lalu evaluasi hasil $\lor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alarm berbunyi jika suhu $T < 10^\circ\text{C}$ atau $T > 35^\circ\text{C}$. Pada $T = 40^\circ\text{C}$: S $\lor$ B = B (alarm menyala). Pada $T = 20^\circ\text{C}$: S $\lor$ S = S (aman). Latihan: Tentukan nilai $(x \le -3) \lor (x \ge 5)$ saat $x = -3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi himpunan gabungan ($\cup$) formalnya berada di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan alami bagi hasil negasi konjungsi interval (Bab 3.E) lewat hukum De Morgan (Bab 10). (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis notasi keliru '$x < 2$ dan $x > 8$' yang tidak pernah dipenuhi oleh bilangan real mana pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Disjungsi eksklusif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas disjungsi eksklusif ($\oplus$, XOR — 'tepat satu benar, tidak keduanya'), perbedaannya dengan disjungsi inklusif pada baris B-B, penyusunan rumus ekspresinya memakai $\neg, \land, \lor$, serta contoh pemakaiannya pada pilihan tunggal di kehidupan nyata.</p>
  <details>
  <summary><h3>A. Definisi disjungsi eksklusif (XOR) dan kondisi nilai benar</h3></summary>
  <p><strong>Catatan:</strong> Memahami makna 'salah satu saja, tidak boleh keduanya' pada operator $\oplus$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai kebenaran $p \oplus q$ pada keempat pasangan nilai kebenaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resmi XOR: bernilai B hanya jika tepat satu di antara $p$ atau $q$ bernilai B.</li>
    <li>Perbedaan utama dengan OR inklusif: pada baris B-B, XOR bernilai S.</li>
    <li>Aturan cepat: XOR bernilai B jika kedua masukan berbeda nilai, dan S jika sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Disjungsi eksklusif $p \oplus q$ (dibaca '$p$ atau $q$, tetapi tidak keduanya') bernilai B jika nilai kebenaran $p$ dan $q$ berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil $\oplus$: $\text{B}\oplus\text{B} = \text{S}$, $\text{B}\oplus\text{S} = \text{B}$, $\text{S}\oplus\text{B} = \text{B}$, $\text{S}\oplus\text{S} = \text{S}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menu paket 'nasi goreng atau mi goreng' (pilih satu). Memilih keduanya sekaligus melanggar ketentuan paket ($B \oplus B = S$). Latihan: Tentukan nilai kebenaran $p \oplus q$ ketika $p$ = B dan $q$ = S!</p>
  <h4>Batas Cakupan</h4>
  <p>Penjumlahan biner modulo-2 multi-bit dibahas lebih lanjut pada Ilmu Komputer/Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan kasus kritis dari disjungsi inklusif di Bab 4. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol $\lor$ untuk kasus 'tidak boleh keduanya', sehingga kasus B-B salah dianggap sah.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan baris demi baris: inklusif vs eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam satu baris pembeda antara $\lor$ dan $\oplus$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji suatu kalimat aturan untuk memutuskan apakah tepat dimodelkan dengan $\lor$ atau $\oplus$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan langsung $p \lor q$ dan $p \oplus q$ pada 4 baris.</li>
    <li>Sorotan baris pertama ($p=\text{B}, q=\text{B}$): $\lor$ memberi B, $\oplus$ memberi S.</li>
    <li>Penanda bahasa: 'atau salah satunya saja', 'tidak keduanya', 'antara A atau B'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua operator hanya berbeda pada keadaan ketika kedua proposisi sama-sama benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji dua langkah: 1) Jika keduanya S, pasti S (sama). 2) Jika keduanya B, apakah situasi mengizinkan? Jika ya $\to \lor$; jika dilarang $\to \oplus$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap peserta wajib memilih kelas pagi atau kelas sore (satu slot)'. Jika Andi mendaftar kedua slot ($p$ = B, $q$ = B), sistem menolak karena melanggar aturan $\oplus$. Latihan: Tentukan apakah kalimat 'Hari ini hujan atau berangin' dalam prakiraan cuaca bersifat inklusif atau eksklusif!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implikasi eksklusif di luar definisi tabel kebenaran dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada klasifikasi aturan pendaftaran di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kata 'atau' di soal cerita otomatis berarti $\oplus$.</p>
  </details>
  <details>
  <summary><h3>C. Menyatakan disjungsi eksklusif memakai negasi, konjungsi, dan disjungsi</h3></summary>
  <p><strong>Catatan:</strong> Membangun operator XOR hanya dari tiga operator dasar $\neg, \land, \lor$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan memverifikasi rumus ekuivalen $p \oplus q \equiv (p \lor q) \land \neg(p \land q)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi 'minimal satu benar AND tidak keduanya benar'.</li>
    <li>Bentuk alternatif: $(p \land \neg q) \lor (\neg p \land q)$.</li>
    <li>Verifikasi kesamaan nilai kedua bentuk melalui tabel kebenaran 4 baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator $\oplus$ dapat didefinisikan ulang menggunakan himpunan operator lengkap $\{\neg, \land, \lor\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua bentuk standar: $p \oplus q \equiv (p \lor q) \land \neg(p \land q) \equiv (p \land \neg q) \lor (\neg p \land q)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $p$ = B dan $q$ = B: $(B \lor B) \land \neg(B \land B) = B \land \neg B = B \land S = S$, cocok dengan definisi XOR. Latihan: Uji bentuk kedua $(p \land \neg q) \lor (\neg p \land q)$ pada kondisi $p$ = S dan $q$ = B!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal kesetaraan antar-rumus dibahas sistematis pada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan seluruh tiga hubung dasar dari Bab 2–4 secara terpadu. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan tanda kurung pada $\neg(p \land q)$ saat menulis definisi XOR.</p>
  </details>
  <details>
  <summary><h3>D. Sifat dasar XOR: komutatif, identitas, dan pembatalan diri</h3></summary>
  <p><strong>Catatan:</strong> Mengenal sifat unik operator $\oplus$ seperti sifat pembatalan diri ($p \oplus p \equiv \text{S}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan rangkaian XOR sederhana menggunakan sifat netral S dan pembalikan oleh B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutatif ($p \oplus q \equiv q \oplus p$) dan asosiatif ($(p \oplus q) \oplus r \equiv p \oplus (q \oplus r)$).</li>
    <li>Identitas: $p \oplus \text{S} \equiv p$; pembatalan diri: $p \oplus p \equiv \text{S}$.</li>
    <li>Hubungan dengan negasi: $p \oplus \text{B} \equiv \neg p$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak seperti $\land$ dan $\lor$ yang idempoten ($p \land p \equiv p$), operator XOR bersifat <em>nilpoten diri</em> ($p \oplus p \equiv \text{S}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rangkaian $p_1 \oplus p_2 \oplus \dots \oplus p_n$: hasilnya bernilai B jika dan hanya jika banyaknya komponen bernilai B adalah <strong>ganjil</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi $B \oplus B \oplus B$: ada 3 buah B (ganjil), sehingga hasilnya B. Dengan pasangan: $(B \oplus B) \oplus B = S \oplus B = B$. Latihan: Hitung nilai dari $S \oplus B \oplus S \oplus B$!</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi kriptografi XOR tingkat lanjut berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman sifat operator di Bab 3.D dan Bab 4.C. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $p \oplus p$ sama dengan $p$ karena menyamakan sifatnya dengan idempoten pada $\lor$.</p>
  </details>
  <details>
  <summary><h3>E. Contoh pilihan tunggal dan sakelar lampu tangga</h3></summary>
  <p><strong>Catatan:</strong> Mengamati penerapan nyata operator XOR dalam sistem pengambilan keputusan dan kelistrikan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memodelkan situasi kehidupan nyata yang mengikuti aturan paritas XOR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sakelar lampu dua arah (sakelar tangga): mengubah satu sakelar membalik status lampu.</li>
    <li>Pilihan moda transportasi atau kuota sesi ujian tunggal.</li>
    <li>Pemeriksaan benturan jadwal pada sistem pendaftaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sakelar dua arah bekerja mengikuti logika XOR: lampu menyala jika posisi kedua sakelar berbeda (satu ke atas, satu ke bawah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan $s_1$: sakelar bawah ditekan, $s_2$: sakelar atas ditekan. Kondisi lampu $L = s_1 \oplus s_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Awalnya $s_1$ = S, $s_2$ = S (lampu mati, S). Saat sakelar bawah ditekan ($s_1$ = B), lampu menyala ($B \oplus S = B$). Saat naik dan sakelar atas ditekan ($s_2$ = B), lampu padam ($B \oplus B = S$). Latihan: Jika awalnya lampu menyala dengan $s_1$ = S, $s_2$ = B, apa yang terjadi saat $s_1$ ditekan?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan perilaku logis biner, bukan tegangan atau daya rangkaian listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi abstrak Bab 5 dengan kajian aturan nyata Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sakelar tangga menggunakan logika $\lor$ sehingga lampu tetap menyala meskipun kedua sakelar ditekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tabel kebenaran konjungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan tabel kebenaran lengkap untuk konjungsi: urutan baku kombinasi nilai 4 baris, pembacaan baris Benar tunggal, penambahan kolom negasi pada salah satu atau kedua operan, serta perluasan ke 8 baris untuk tiga variabel.</p>
  <details>
  <summary><h3>A. Penyusunan tabel 4 baris baku untuk dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan kombinasi B/S yang konsisten agar tidak ada baris yang terlewat atau ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kolom masukan $p$ dan $q$ lengkap 4 baris secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi urutan standar: BB, BS, SB, SS.</li>
    <li>Pola pengisian kolom: kolom pertama (B, B, S, S), kolom kedua (B, S, B, S).</li>
    <li>Keunggulan urutan baku saat membandingkan jawaban antarkelas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kebenaran adalah matriks yang mendaftar seluruh kemungkinan kombinasi nilai kebenaran proposisi atomik beserta nilai proposisi majemuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 2 variabel ($2^2 = 4$ baris): bagi dua blok baris untuk $p$ (2 B, 2 S), lalu selang-seling tunggal untuk $q$ (B, S, B, S). Isi kolom $p \land q$ menjadi (B, S, S, S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris 1 ($p$=B, $q$=B $\to$ B); Baris 2 ($p$=B, $q$=S $\to$ S); Baris 3 ($p$=S, $q$=B $\to$ S); Baris 4 ($p$=S, $q$=S $\to$ S). Latihan: Tulis urutan nilai kebenaran kolom $p \land q$ jika urutan baris dimulai dari SS menuju BB!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas tabel kebenaran klasik dua nilai (B/S).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris bagi tabel kebenaran disjungsi di Bab 7. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi pasangan kombinasi secara acak sehingga baris SB tertinggal atau baris BS tertulis dua kali.</p>
  </details>
  <details>
  <summary><h3>B. Membaca satu baris Benar dan tiga baris Salah</h3></summary>
  <p><strong>Catatan:</strong> Menginterpretasikan pola hasil tabel konjungsi untuk menganalisis kegagalan syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan arti setiap baris tabel konjungsi dalam konteks verifikasi fakta atau syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa hanya ada tepat 1 baris B pada $p \land q$.</li>
    <li>Tiga mode kegagalan: hanya $p$ gagal, hanya $q$ gagal, atau keduanya gagal.</li>
    <li>Membalik pembacaan: bila diketahui $p \land q$ = B, maka otomatis $p$ = B dan $q$ = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inferensi balik (<em>simplifikasi</em>): jika $p \land q$ bernilai B, maka dapat dipastikan kedua komponennya bernilai B secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika diketahui $p \land q = \text{S}$ dan $p = \text{B}$, maka tanpa melihat tabel penuh kita dapat langsung menyimpulkan $q = \text{S}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sistem menampilkan pesan error 'Akses ditolak' untuk syarat $u \land k$ ($u$: username benar, $k$: kata sandi benar). Jika pengguna yakin $u$ = B, maka pasti $k$ = S. Latihan: Jika $p \land q$ = B, tentukan nilai $\neg p$!</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan inferensi formal (simplifikasi dan konjungsi) dibahas lengkap di rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung analisis kegagalan syarat pendaftaran di Bab 14 dan Bab 18. (Sumber: Stanford Encyclopedia of Philosophy, Classical Logic, Sec. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $p$ pasti S ketika hanya diketahui $p \land q$ = S (padahal bisa saja $p$ = B dan $q$ = S).</p>
  </details>
  <details>
  <summary><h3>C. Kolom bantu negasi: tabel untuk $\neg p \land q$ dan $p \land \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kolom perantara untuk menghindari kesalahan mental saat mengevaluasi negasi dalam konjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel kebenaran ekspresi konjungsi yang salah satu operannya dinegasikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan kolom bantu $\neg p$ atau $\neg q$ sebelum menghitung kolom akhir.</li>
    <li>Menentukan baris tunggal yang menghasilkan B pada $\neg p \land q$ (yaitu $p$=S, $q$=B).</li>
    <li>Perbandingan pola hasil keempat bentuk: $p\land q$, $\neg p\land q$, $p\land\neg q$, $\neg p\land\neg q$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom bantu (<em>auxiliary column</em>) adalah kolom perantara di tabel kebenaran yang menampilkan nilai sub-ekspresi sebelum digabungkan menjadi hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\neg p \land q$: 1) Salin $p, q$. 2) Hitung kolom $\neg p$ (S, S, B, B). 3) Konjungsikan kolom $\neg p$ dengan kolom $q$ baris demi baris: (S, S, B, S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ekspresi $p \land \neg q$, baris 1 (BB): B$\land$S = S; baris 2 (BS): B$\land$B = B; baris 3 (SB): S$\land$S = S; baris 4 (SS): S$\land$B = S. Latihan: Tentukan baris mana yang bernilai B untuk $\neg p \land \neg q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup kombinasi 2 variabel dengan satu tingkat negasi.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun keterampilan teknis sebelum tabel 3 hubung di Bab 8. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membaca kolom $p$ (bukan $\neg p$) saat menghitung kolom akhir $\neg p \land q$.</p>
  </details>
  <details>
  <summary><h3>D. Tabel kebenaran tiga variabel (8 baris) untuk $p \land q \land r$</h3></summary>
  <p><strong>Catatan:</strong> Memperluas susunan sistematis ke tiga proposisi atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi tabel 8 baris lengkap tanpa melewatkan satu pun kombinasi nilai kebenaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pembagian biner: $p$ (4B, 4S), $q$ (2B, 2S, 2B, 2S), $r$ (B, S berselang-seling).</li>
    <li>Evaluasi bertahap: buat kolom $(p \land q)$, lalu gabungkan dengan $r$.</li>
    <li>Verifikasi: tepat 1 baris (BBB) yang bernilai B dan 7 baris bernilai S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n = 3$ variabel, ruang kombinasi lengkap memiliki $2^3 = 8$ baris berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom $(p \land q)$ bernilai (B, B, S, S, S, S, S, S). Konjungsikan dengan $r$ (B, S, B, S, B, S, B, S) menghasilkan (B, S, S, S, S, S, S, S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi $p \land \neg q \land r$ pada baris ke-3 ($p$=B, $q$=S, $r$=B): B $\land$ ($\neg$S) $\land$ B = B $\land$ B $\land$ B = B. Latihan: Tentukan nomor baris (dari 1–8 urutan baku) yang membuat $\neg p \land q \land \neg r$ bernilai B!</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel di atas 4 variabel (16+ baris) tidak praktis dibuat manual dan disarankan memakai kode/penyederhanaan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 8 (Gabungan tiga hubung). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hanya 6 baris untuk 3 variabel karena menebak kombinasi secara acak alih-alih memakai aturan $2^3 = 8$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kesamaan ekspresi lewat kolom hasil tabel</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kesamaan penuh kolom hasil tabel untuk membuktikan sifat dasar konjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi secara visual apakah dua bentuk konjungsi memiliki nilai kebenaran yang selalu sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip ekuivalensi tabel: dua kolom identik di seluruh baris.</li>
    <li>Contoh verifikasi $p \land q \equiv q \land p$ pada tabel 4 baris.</li>
    <li>Cara membantah kesamaan ekspresi cukup dengan menunjuk 1 baris pembeda (*counterexample*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ekspresi proposisional disebut ekuivalen menurut tabel jika kolom nilai akhirnya sama persis di setiap baris kombinasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan baris demi baris dari baris 1 hingga baris terakhir. Jika ada satu saja baris berbeda (B vs S), keduanya <strong>tidak ekuivalen</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan $p \land \neg q$ (S, B, S, S) dengan $\neg p \land q$ (S, S, B, S) langsung terlihat berbeda di baris 2 dan baris 3, sehingga keduanya tidak ekuivalen. Latihan: Gunakan tabel 4 baris untuk memverifikasi apakah $p \land (p \lor q)$ sama dengan $p$!</p>
  <h4>Batas Cakupan</h4>
  <p>Uji ekuivalensi formal dengan hukum aljabar dibahas menyeluruh di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode verifikasi utama hukum De Morgan di Bab 10 dan Bab 11. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua rumus ekuivalen hanya karena cocok pada baris 1 (BB) tanpa memeriksa baris lainnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tabel kebenaran disjungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi dan pembacaan tabel kebenaran untuk disjungsi inklusif ($\lor$) dan disjungsi eksklusif ($\oplus$), termasuk penambahan kolom bantu negasi, analisis baris pembeda, serta perluasan tabel ke tiga variabel.</p>
  <details>
  <summary><h3>A. Tabel 4 baris disjungsi inklusif vs disjungsi eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan tabel $\lor$ dan $\oplus$ berdampingan untuk menonjolkan perbedaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi dan membandingkan kolom $p \lor q$ serta $p \oplus q$ dalam satu tabel 4 baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan standar BB, BS, SB, SS.</li>
    <li>Hasil kolom $p \lor q$: (B, B, B, S).</li>
    <li>Hasil kolom $p \oplus q$: (S, B, B, S) — hanya berbeda di baris BB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris penentu pembeda (<em>distinguishing row</em>) antara $\lor$ dan $\oplus$ adalah baris 1 ($p=\text{B}, q=\text{B}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun 4 kolom: `p | q | p ∨ q | p ⊕ q`. Tandai baris 1 tempat B dan S berbeda sebagai bukti ketidaksetaraan kedua operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 1 ($p$=B, $q$=B), kolom $p \lor q$ bernilai B, sedangkan $p \oplus q$ bernilai S. Tiga baris lainnya identik (B, B, S). Latihan: Buatlah tabel 4 baris untuk membandingkan $p \lor q$ dengan $q \lor p$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator implikasi maupun NOR/NAND (ditujukan di Buku 04/06).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi Bab 4 dan Bab 5 ke dalam format matriks tabel. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Tables 3–4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan baris pertama sehingga mengisi (B, B, B, S) untuk keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Membaca satu baris Salah pada disjungsi inklusif</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keunikan baris SS pada tabel $p \lor q$ untuk inferensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menarik kesimpulan pasti apabila diketahui nilai kebenaran $p \lor q$ adalah Salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $p \lor q$ = S, maka dapat dipastikan $p$ = S dan $q$ = S.</li>
    <li>Jika $p \lor q$ = B dan salah satu diketahui S, maka yang lain pasti B.</li>
    <li>Mengapa dari $p \lor q$ = B saja tidak dapat disimpulkan apakah keduanya B atau hanya satu B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan silogisme disjungtif (pengantar intuitif): bila diketahui $p \lor q$ benar namun $p$ salah, maka $q$ wajib benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari baris tempat kolom $p \lor q$ bernilai B dan kolom $p$ bernilai S; hanya tersisa satu baris (baris 3), di mana $q$ = B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kunci berada di meja atau di dalam laci' diketahui B. Ternyata di meja tidak ada ($p$ = S), sehingga dipastikan kunci ada di dalam laci ($q$ = B). Latihan: Jika diketahui $p \lor q$ = S, berapa nilai $(\neg p) \land (\neg q)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisasi kaidah inferensi silogisme disjungtif berada di rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemecahan soal cerita syarat alternatif pada Bab 15. (Sumber: Stanford Encyclopedia of Philosophy, Classical Logic, Sec. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $q$ pasti S ketika mengetahui $p \lor q$ = B dan $p$ = B (padahal $q$ bisa saja B atau S).</p>
  </details>
  <details>
  <summary><h3>C. Tabel kebenaran untuk $\neg p \lor q$ dan $p \lor \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kolom bantu negasi dalam menyusun tabel disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel kebenaran disjungsi bernegasi dan menemukan satu-satunya baris yang bernilai S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangunan kolom bantu $\neg p$ dan $\neg q$.</li>
    <li>Baris salah tunggal pada $\neg p \lor q$: terjadi saat $p$=B dan $q$=S.</li>
    <li>Catatan sekilas bahwa $\neg p \lor q$ kelak menjadi dasar implikasi di Buku 04.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom $\neg p \lor q$ bernilai S hanya ketika $\neg p = \text{S}$ ($p = \text{B}$) dan $q = \text{S}$ secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\neg p \lor q$: kolom $\neg p$ = (S, S, B, B), kolom $q$ = (B, S, B, S). Hasil $\neg p \lor q$ = (B, S, B, B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $p \lor \neg q$: baris 1 (BB): B$\lor$S = B; baris 2 (BS): B$\lor$B = B; baris 3 (SB): S$\lor$S = S; baris 4 (SS): S$\lor$B = B. Latihan: Tentukan hasil 4 baris untuk $\neg p \lor \neg q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan formal $\neg p \lor q \equiv p \to q$ hanya disinggung singkat sebagai pengantar Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi hasil penting saat menegasikan konjungsi lewat De Morgan di Bab 10. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\neg p \lor q$ memiliki hasil yang sama dengan $\neg(p \lor q)$.</p>
  </details>
  <details>
  <summary><h3>D. Tabel kebenaran 8 baris untuk $p \lor q \lor r$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel lengkap disjungsi berantai tiga variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi 8 baris tabel $p \lor q \lor r$ dan memastikan hanya baris terakhir (SSS) yang bernilai S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan standar 8 baris untuk $(p, q, r)$.</li>
    <li>Pengisian kolom bantu $(p \lor q)$ diikuti $(p \lor q) \lor r$.</li>
    <li>Verifikasi jumlah: 7 baris B dan 1 baris S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada disjungsi tiga variabel, satu-satunya baris pemalsu adalah $(p, q, r) = (\text{S}, \text{S}, \text{S})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil $p \lor q \lor r$ pada urutan baku BBB hingga SSS adalah (B, B, B, B, B, B, B, S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi $\neg p \lor q \lor \neg r$. Baris salah tunggal terjadi saat $\neg p$=S ($p$=B), $q$=S, dan $\neg r$=S ($r$=B), yakni baris ke-3 (BSB). Latihan: Pada baris manakah $p \lor \neg q \lor r$ bernilai S?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel 4+ variabel secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel 8 baris konjungsi pada Bab 6.D. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan baris S pada baris selain kombinasi yang membuat seluruh suku bernilai S.</p>
  </details>
  <details>
  <summary><h3>E. Tabel kebenaran untuk $\neg(p \lor q)$ dan $\neg(p \oplus q)$</h3></summary>
  <p><strong>Catatan:</strong> Menegasi hasil akhir kolom disjungsi secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik seluruh isi kolom hasil $p \lor q$ dan $p \oplus q$ serta mengenali makna hasil tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuat kolom $p \lor q$ dulu lalu membalik tiap baris menjadi $\neg(p \lor q)$ (S, S, S, B).</li>
    <li>Membalik kolom $p \oplus q$ menjadi $\neg(p \oplus q)$ (B, S, S, B).</li>
    <li>Pengenalan bahwa $\neg(p \oplus q)$ bernilai B saat kedua masukan bernilai sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\neg(p \lor q)$ (disebut NOR) bernilai B hanya saat keduanya S; $\neg(p \oplus q)$ (disebut XNOR) bernilai B saat nilai $p$ dan $q$ identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: 1) Selesaikan ekspresi di dalam kurung penuh. 2) Balik setiap nilai B menjadi S dan S menjadi B di kolom akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $p \oplus q$ = (S, B, B, S), kita balik menjadi $\neg(p \oplus q)$ = (B, S, S, B). Perhatikan bahwa nilainya B pada baris BB dan SS (keduanya sama). Latihan: Bandingkan kolom $\neg(p \lor q)$ dengan kolom $\neg p \land \neg q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan XNOR dengan biimplikasi ($\leftrightarrow$) menjadi bagian utama Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk langsung pembuktian hukum De Morgan di Bab 11. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi tanda negasi ke dalam kurung tanpa mengubah simbol $\lor$ menjadi $\land$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Gabungan tiga hubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca mengevaluasi dan menyusun tabel kebenaran ekspresi majemuk yang menggabungkan negasi ($\neg$), konjungsi ($\land$), dan disjungsi ($\lor$) secara bersamaan, mengenal sifat distributif dasar, serta mengidentifikasi tautologi, kontradiksi, dan kontingensi sederhana.</p>
  <details>
  <summary><h3>A. Membangun tabel kebenaran bertahap dengan beberapa kolom bantu</h3></summary>
  <p><strong>Catatan:</strong> Strategi memecah ekspresi majemuk panjang agar minim risiko salah hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan rumus majemuk menjadi sub-ekspresi kecil dalam kolom-kolom berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip dekomposisi dari tanda kurung terdalam ke terluar.</li>
    <li>Memberi judul kolom yang jelas agar mudah diperiksa ulang.</li>
    <li>Evaluasi satu baris sekaligus vs satu kolom sekaligus (disarankan per kolom).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon urutan evaluasi (<em>subformula</em>) memecah ekspresi besar menjadi langkah biner dan uner tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $(p \land \neg q) \lor r$: susun kolom `p | q | r | ¬q | p ∧ ¬q | (p ∧ ¬q) ∨ r`. Kerjakan satu kolom penuh dari atas ke bawah sebelum berpindah ke kolom berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris $(p,q,r) = (\text{B}, \text{S}, \text{S})$: $\neg q = \text{B}$, lalu $p \land \neg q = \text{B} \land \text{B} = \text{B}$, sehingga $(\text{B}) \lor \text{S} = \text{B}$. Latihan: Tuliskan urutan kolom bantu untuk mengevaluasi $\neg(p \lor q) \land \neg r$!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada ekspresi hingga 3 variabel agar tabel tetap dapat dikerjakan manual (maksimal 8 baris).</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan keterampilan Bab 6 dan Bab 7. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung seluruh rumus panjang dalam satu langkah mental di satu kolom sehingga rawan salah baris.</p>
  </details>
  <details>
  <summary><h3>B. Mengevaluasi satu baris tertentu tanpa tabel lengkap</h3></summary>
  <p><strong>Catatan:</strong> Teknik substitusi langsung ketika nilai kebenaran $p, q, r$ sudah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir ekspresi majemuk untuk satu penugasan nilai tertentu secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah substitusi nilai B/S menggantikan setiap huruf variabel.</li>
    <li>Penyederhanaan bertahap: kurung terdalam $\to$ negasi $\to$ operator biner.</li>
    <li>Penerapan strategi *short-circuit* untuk mempercepat evaluasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penugasan nilai (<em>truth assignment</em>) adalah penetapan satu nilai B atau S kepada setiap variabel dalam rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap variabel dengan B atau S di dalam tanda kurung, lalu sederhanakan lapis demi lapis hingga tersisa satu huruf B atau S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung $\neg(p \land q) \lor (\neg p \land r)$ untuk $p$=B, $q$=S, $r$=B. Substitusi: $\neg(B \land S) \lor (\neg B \land B) = \neg S \lor (S \land B) = B \lor S = B$. Latihan: Evaluasi $(p \lor \neg r) \land \neg(q \lor r)$ saat $p$=S, $q$=S, $r$=B!</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik substitusi berlaku pada semua rumus tanpa memperhatikan ukuran variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Sering muncul pada soal pilihan ganda ujian maupun evaluasi syarat perangkat lunak (Bab 14). (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda negasi di depan kurung setelah menghitung isi di dalam kurung.</p>
  </details>
  <details>
  <summary><h3>C. Hukum distributif antara konjungsi dan disjungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengenal cara mendistribusikan $\land$ ke dalam $\lor$ serta sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memakai kedua bentuk hukum distributif pada penyederhanaan rumus tiga hubung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distributif konjungsi terhadap disjungsi: $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$.</li>
    <li>Distributif disjungsi terhadap konjungsi: $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$.</li>
    <li>Perbedaan penting dari aljabar bilangan (di bilangan, $+$ tidak distributif atas $\times$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari aritmetika biasa, pada logika proposisional kedua operator $\land$ dan $\lor$ saling distributif satu sama lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membuka kurung $p \land (q \lor r)$, distribusikan '$p \land$' ke $q$ dan ke $r$, lalu hubungkan hasilnya dengan $\lor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $(p,q,r) = (\text{S}, \text{B}, \text{B})$: ruas kiri $S \lor (B \land B) = S \lor B = B$; ruas kanan $(S \lor B) \land (S \lor B) = B \land B = B$ (cocok!). Latihan: Buka tanda kurung dari $r \land (\neg p \lor q)$ memakai hukum distributif!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal lengkap seluruh 8 baris serta keluarga hukum serapan berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menyederhanakan kalimat syarat majemuk pada Bab 14. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3, Table 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $p \lor (q \land r)$ dapat diubah menjadi $(p \lor q) \lor (p \lor r)$ (salah operator penghubung).</p>
  </details>
  <details>
  <summary><h3>D. Mengenali tautologi, kontradiksi, dan kontingensi sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan pernyataan majemuk berdasarkan isi kolom hasil tabel kebenarannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rumus yang selalu Benar, selalu Salah, atau bergantung nilai masukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tautologi: seluruh baris kolom akhir bernilai B (contoh: $p \lor \neg p$).</li>
    <li>Kontradiksi: seluruh baris kolom akhir bernilai S (contoh: $p \land \neg p$).</li>
    <li>Kontingensi: memuat campuran nilai B dan S di kolom akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum tengah terkecuali: $p \lor \neg p$ selalu B (tautologi). Hukum non-kontradiksi: $p \land \neg p$ selalu S (kontradiksi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel kebenaran lengkap, lalu periksa kolom akhir: semua B $\to$ tautologi; semua S $\to$ kontradiksi; ada B dan S $\to$ kontingensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi $(p \land q) \land \neg p$ menghasilkan S pada keempat baris (karena memuat $p \land \neg p$), sehingga termasuk kontradiksi. Latihan: Tentukan apakah $(p \lor q) \lor \neg p$ termasuk tautologi, kontradiksi, atau kontingensi!</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan tautologi dalam validitas argumen dan deduksi formal dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna mendeteksi syarat pendaftaran yang mustahil terpenuhi (kontradiksi) di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pernyataan '$p$ atau $q$' sebagai tautologi karena memiliki banyak baris B (padahal baris SS bernilai S, sehingga kontingensi).</p>
  </details>
  <details>
  <summary><h3>E. Latihan integrasi tabel 3 hubung dengan verifikasi silang</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketelitian penyusunan tabel dengan memeriksa baris acak memakai substitusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri atas tabel kebenaran 8 baris yang baru disusun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan 2 baris sampel acak memakai substitusi langsung.</li>
    <li>Menghitung jumlah baris B dan membandingkannya dengan aturan syarat rumus.</li>
    <li>Pengecekan keselarasan kolom bantu negasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit tabel kebenaran adalah pengecekan ulang independen atas beberapa baris tabel untuk mendeteksi kekeliruan salin atau tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih baris ganjil dan genap dari tabel. 2) Evaluasi ulang memakai metode substitusi langsung (Subbab 8.B). 3) Jika cocok, tabel lebih tepercaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $(p \lor q) \land \neg(p \land q)$ (rumus XOR), audit baris 1 (BB): B$\land$S = S; audit baris 4 (SS): S$\land$B = S; hasil seluruh 4 baris adalah (S, B, B, S). Latihan: Buatlah tabel 4 baris untuk $(\neg p \land q) \lor (p \land \neg q)$ lalu audit baris ke-2 (BS)!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tabel manual hingga 3 variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok tabel kebenaran sebelum memasuki aturan prioritas operator (Bab 9). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai kolom bantu dari baris di atas atau di bawahnya tanpa sadar saat tabel menjadi lebar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Urutan pengerjaan lambang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan presedensi (urutan prioritas) operator logika saat tanda kurung tidak dituliskan secara penuh, aturan asosiatifitas dari kiri ke kanan, serta teknik menyisipkan tanda kurung penjelas agar tidak terjadi salah tafsir.</p>
  <details>
  <summary><h3>A. Hierarki prioritas standar: kurung, negasi, konjungsi, disjungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui urutan resmi pengerjaan operator seperti aturan BODMAS/PEMDAS dalam aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan prioritas evaluasi dari tingkat tertinggi hingga terendah pada rumus tanpa kurung penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat 1 (Tertinggi): tanda kurung `( )`.</li>
    <li>Tingkat 2: negasi (`¬`).</li>
    <li>Tingkat 3: konjungsi (`∧`).</li>
    <li>Tingkat 4 (Terendah): disjungsi inklusif (`∨`) dan eksklusif (`⊕`).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Presedensi operator (<em>operator precedence</em>) adalah aturan baku yang menentukan operator mana yang harus dikerjakan lebih dulu dalam sebuah ekspresi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: `( )` $\to$ `¬` $\to$ `∧` $\to$ `∨` (atau `⊕`). Jika hanya ada dua operator berbeda tingkat, kerjakan yang tingkatannya lebih tinggi terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi $\neg p \land q \lor r$ dikerjakan sesuai urutan: pertama $\neg p$, kedua $(\neg p) \land q$, ketiga $((\neg p) \land q) \lor r$. Latihan: Tentukan operator mana yang dikerjakan paling akhir pada ekspresi $p \lor \neg q \land r$!</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan prioritas implikasi ($\to$) dan biimplikasi ($\leftrightarrow$) berada di bawah disjungsi dan dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan pengikat saat memproses seluruh rumus di Bab 10–18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan ekspresi murni dari kiri ke kanan sehingga menghitung $p \lor q$ lebih dulu pada $p \lor q \land r$.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan makna $p \lor q \land r$ vs $(p \lor q) \land r$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lewat tabel bahwa salah prioritas menghasilkan nilai kebenaran berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menemukan baris pembeda antara kedua penafsiran tanda kurung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa kurung, $p \lor q \land r$ selalu dibaca $p \lor (q \land r)$.</li>
    <li>Menunjukkan baris pembeda konkret ketika $p$=B, $q$=B, $r$=S.</li>
    <li>Analogi aritmetika: $2 + 3 \times 4$ sama dengan $2 + (3 \times 4)$, bukan $(2 + 3) \times 4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua peletakan tanda kurung yang berbeda pada operator berbeda tingkat umumnya membentuk proposisi yang <strong>tidak ekuivalen</strong>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keduanya pada penugasan yang membuat $p = \text{B}$ dan $r = \text{S}$ untuk melihat perbedaannya secara cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat $p$=B, $q$=B, $r$=S: ekspresi $p \lor (q \land r) = B \lor (B \land S) = B \lor S = B$, sedangkan $(p \lor q) \land r = (B \lor B) \land S = B \land S = S$. Latihan: Cari satu kombinasi $(p, q, r)$ yang membuat $\neg(p \lor q) \land r$ dan $\neg p \lor (q \land r)$ bernilai berbeda!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi Polandia (prefix/postfix).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan mengapa tanda kurung krusial pada syarat gabungan Bab 14. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda kurung pada kombinasi $\land$ dan $\lor$ bersifat bebas seperti pada rangkaian $\land$ saja.</p>
  </details>
  <details>
  <summary><h3>C. Asosiatifitas kiri-ke-kanan untuk operator setingkat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan aturan pengikatan ketika operator yang sama atau setingkat muncul berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah pengikatan yang tepat untuk rangkaian $\neg\neg p$ maupun $p \lor q \lor r$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator biner setingkat ($\land$ dengan $\land$, $\lor$ dengan $\lor$) bersifat asosiatif sehingga arah kurung tidak mengubah hasil.</li>
    <li>Operator uner negasi ($\neg$) dievaluasi dari kanan ke kiri (negasi terdalam menempel ke variabel lebih dulu).</li>
    <li>Penggunaan tanda kurung eksplisit saat mencampur $\lor$ dan $\oplus$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Asosiatifitas menentukan urutan pengelompokan ketika dua operator memiliki tingkat prioritas yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\neg\neg p$, baca sebagai $\neg(\neg p)$ dari dalam ke luar. Pada campuran $\lor$ dan $\oplus$, selalu tulis tanda kurung eksplisit agar tidak membingungkan pembaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ekspresi $p \oplus q \lor r$, jika dimaksudkan 'p XOR (q OR r)', wajib ditulis $p \oplus (q \lor r)$. Untuk $(p,q,r) = (\text{B},\text{B},\text{B})$: $B \oplus (B \lor B) = B \oplus B = S$, sedangkan $(B \oplus B) \lor B = S \lor B = B$. Latihan: Evaluasi kedua bentuk tersebut pada $(p,q,r) = (\text{S},\text{B},\text{B})$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterbacaan standar buku teks dan jawaban ujian.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari ambiguitas pada gabungan simbol di Bab 8 dan Bab 17. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ekspresi campuran $p \lor q \oplus r$ tanpa tanda kurung.</p>
  </details>
  <details>
  <summary><h3>D. Menyisipkan tanda kurung eksplisit pada ekspresi tanpa kurung</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan mengubah notasi ringkas menjadi bentuk terkungkung penuh (fully parenthesized).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah sembarang rumus proposisional pendek menjadi ekspresi dengan tanda kurung lengkap sesuai prioritas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: kurungi setiap negasi yang langsung menempel pada variabel.</li>
    <li>Langkah 2: kurungi setiap pasang konjungsi (`∧`).</li>
    <li>Langkah 3: kurungi setiap pasang disjungsi (`∨`).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk berkurung penuh (<em>fully parenthesized formula</em>) membungkus setiap operasi biner atau uner dengan tepat satu pasang tanda kurung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan penyisipan kurung dari prioritas tertinggi ke terendah agar tidak pernah merusak urutan baca standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mulai dari $\neg p \land q \lor r \land \neg s$. Langkah 1: $(\neg p) \land q \lor r \land (\neg s)$. Langkah 2: $((\neg p) \land q) \lor (r \land (\neg s))$. Langkah 3: $(((\neg p) \land q) \lor (r \land (\neg s)))$. Latihan: Beri tanda kurung penuh pada $\neg p \lor q \land \neg r$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup operator $\neg, \land, \lor$.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis pohon ekspresi dan penyederhanaan pada Bab 10–11. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh kurung di sekitar seluruh $\neg p \land q$ menjadi $\neg(p \land q)$ padahal awalnya tidak ada kurung.</p>
  </details>
  <details>
  <summary><h3>E. Penerjemahan prioritas ke kode syarat (Python/Spreadsheet)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan presedensi matematika dengan penulisan logika di komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami padanan prioritas `not` > `and` > `or` serta manfaat menulis kurung demi keamanan pembacaan kode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan kata kunci: `not` ($\neg$), `and` ($\land$), `or` ($\lor$).</li>
    <li>Prioritas identik: `not` tertinggi, diikuti `and`, lalu `or`.</li>
    <li>Praktik terbaik: selalu tambahkan tanda kurung saat menggabung `and` dan `or` di rumus Excel/kode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bahasa pemrograman seperti Python dan SQL, presedensi operator logika mengikuti urutan baku matematika: `not` $\to$ `and` $\to$ `or`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspresi `A or B and not C` dievaluasi sebagai `A or (B and (not C))`. Untuk logika `(A or B) and (not C)`, tanda kurung wajib dipasang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam aturan diskon: `member or belanja >= 500000 and not promo`. Jika seorang non-member belanja $600{,}000$ tanpa promo, `and` dikerjakan lebih dulu sehingga `False or (True and True)` = `True`. Latihan: Tuliskan bentuk ber-kurung penuh dari `not x and y or z`!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator bitwise (`&`, `|`) atau evaluasi *short-circuit* mesin kompiler secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan langsung dengan aturan sistem pendaftaran otomatis di Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komputer selalu membaca syarat `and` dan `or` murni dari kiri ke kanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Negasi konjungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hukum De Morgan pertama: cara menegasikan pernyataan konjungsi ($\neg(p \land q) \equiv \neg p \lor \neg q$), pembuktian memakai tabel kebenaran 4 baris, jebakan umum membiarkan simbol $\land$ tidak berubah, serta penerapan praktisnya pada kalimat syarat dan pertidaksamaan interval.</p>
  <details>
  <summary><h3>A. Hukum De Morgan pertama: $\neg(p \land q) \equiv \neg p \lor \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa negasi dari 'keduanya benar' adalah 'minimal satu salah'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan, membuktikan, dan menerapkan hukum De Morgan pertama untuk menegasikan konjungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna intuitif: agar pernyataan '$p$ dan $q$' tidak benar, cukup salah satu gagal.</li>
    <li>Perubahan operator: tanda $\neg$ masuk ke masing-masing atom dan mengubah $\land$ menjadi $\lor$.</li>
    <li>Bukti kesamaan penuh pada tabel kebenaran 4 baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan pertama menyatakan: $\neg(p \land q) \equiv \neg p \lor \neg q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti tabel 4 baris: kolom $\neg(p \land q)$ = (S, B, B, B). Kolom $\neg p \lor \neg q$ = (S$\lor$S, S$\lor$B, B$\lor$S, B$\lor$B) = (S, B, B, B). Keduanya identik di seluruh baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Saya lulus matematika dan fisika' bukan 'Saya tidak lulus matematika dan tidak lulus fisika', melainkan 'Saya tidak lulus matematika <em>atau</em> saya tidak lulus fisika'. Latihan: Tuliskan negasi logis dari 'Bilangan $x$ genap dan lebih dari $10$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum De Morgan kedua untuk negasi disjungsi dibahas terpisah di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan negasi disjungsi (Bab 11) dan menjadi inti logika pembuktian di Buku 06. (Sumber: Lumen Learning, Mathematics for the Liberal Arts: DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Mendistribusikan $\neg$ ke $p$ dan $q$ tetapi lupa membalik $\land$ menjadi $\lor$ (kesalahan paling sering di ujian!).</p>
  </details>
  <details>
  <summary><h3>B. Menegasikan konjungsi yang sudah memuat negasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hukum De Morgan pertama dengan hukum negasi ganda (involusi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi seperti $\neg(\neg p \land q)$ menjadi bentuk tanpa kurung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: terapkan De Morgan pertama sehingga tanda $\land$ menjadi $\lor$.</li>
    <li>Langkah 2: terapkan negasi ganda ($\neg\neg p \equiv p$) pada atom yang sebelumnya negatif.</li>
    <li>Verifikasi dengan satu contoh nilai kebenaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyerapan ganda: saat menegasikan atom negatif $\neg p$, diperoleh $\neg(\neg p) \equiv p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg(\neg p \land q) \equiv (\neg\neg p) \lor \neg q \equiv p \lor \neg q$. Pola serupa: $\neg(p \land \neg q) \equiv \neg p \lor q$ dan $\neg(\neg p \land \neg q) \equiv p \lor q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Ani tidak hadir dan rapat dibatalkan' ($\neg p \land q$) adalah 'Ani hadir atau rapat tidak dibatalkan' ($p \lor \neg q$). Uji saat $p$=B, $q$=B: awal $\neg(\text{S}\land\text{B}) = \text{B}$; hasil $\text{B}\lor\text{S} = \text{B}$. Latihan: Sederhanakan $\neg(p \land \neg q)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas negasi satu lapis pada konjungsi dua atau tiga suku.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hukum involusi dari Bab 2.D. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil $\neg(\neg p \land q)$ sebagai $\neg p \lor \neg q$ karena lupa menegasikan tanda negatif awal pada $p$.</p>
  </details>
  <details>
  <summary><h3>C. Menegasikan syarat interval ganda $a \le x \le b$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan De Morgan pertama untuk menemukan wilayah di luar suatu rentang bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan pertidaksamaan ganda menjadi disjungsi dua selang terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah dulu interval ganda menjadi konjungsi: $(x \ge a) \land (x \le b)$.</li>
    <li>Terapkan De Morgan pertama: $\neg(x \ge a) \lor \neg(x \le b)$.</li>
    <li>Balik relasi urutan sesuai Bab 2.C: $(x < a) \lor (x > b)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $x$ berada di luar selang $[a, b]$ jika dan hanya jika $x < a$ atau $x > b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg(a \le x \le b) \equiv (x < a) \lor (x > b)$. Untuk selang terbuka: $\neg(a < x < b) \equiv (x \le a) \lor (x \ge b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat lolos tekanan ban $30 \le P \le 36$ psi. Negasinya (kondisi tidak lolos) adalah $P < 30$ atau $P > 36$. Uji $P = 30$: masuk syarat (B), negasi bernilai S. Uji $P = 28$: tidak lolos (S), negasi bernilai B. Latihan: Tentukan negasi dari syarat suhu $15 < T \le 25$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyelesaian pertidaksamaan kuadrat atau nilai mutlak kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.C, Bab 3.E, dan Bab 4.E secara utuh. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil negasi sebagai '$x < 30$ dan $x > 36$' (tidak ada bilangan yang memenuhi keduanya sekaligus).</p>
  </details>
  <details>
  <summary><h3>D. Menegasikan konjungsi tiga pernyataan berantai</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum De Morgan pertama ke $n$ komponen: $\neg(p \land q \land r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan syarat tiga atau lebih komponen tanpa kesalahan kurung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum: $\neg(p_1 \land p_2 \land \dots \land p_n) \equiv \neg p_1 \lor \neg p_2 \lor \dots \lor \neg p_n$.</li>
    <li>Pembuktian bertahap memakai sifat asosiatif: $\neg((p \land q) \land r)$.</li>
    <li>Contoh praktis pada syarat kelayakan pendaftaran berlapis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan tergeneralisasi mengubah negasi konjungsi $n$-suku menjadi disjungsi dari negasi setiap sukunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg((p \land q) \land r) \equiv \neg(p \land q) \lor \neg r \equiv (\neg p \lor \neg q) \lor \neg r \equiv \neg p \lor \neg q \lor \neg r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menggugurkan syarat 'WNI $\land$ usia $\ge 17$ $\land$ sehat jasmani', cukup berlaku: bukan WNI $\lor$ usia $< 17$ $\lor$ tidak sehat jasmani. Latihan: Negasikan pernyataan '$(p \land \neg q) \land r$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada operator $\neg, \land, \lor$ tanpa kuantor.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada kajian syarat gugur di Bab 18. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengubah satu tanda $\land$ menjadi $\lor$ sementara tanda $\land$ lainnya dibiarkan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kesalahan umum negasi konjungsi</h3></summary>
  <p><strong>Catatan:</strong> Menguji hasil negasi siswa menggunakan tabel atau kasus uji ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi sendiri kekeliruan saat menegasikan kalimat 'dan' menggunakan satu baris uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $\neg(p \land q)$ (S, B, B, B) vs bentuk keliru $\neg p \land \neg q$ (S, S, S, B).</li>
    <li>Uji cepat baris campuran ($p$=B, $q$=S): negasi sah wajib bernilai B.</li>
    <li>Menghindari pengubahan 'dan' menjadi 'tetapi tidak'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk salah $\neg p \land \neg q$ hanya bernilai B saat keduanya salah, padahal seharusnya negasi konjungsi juga bernilai B saat tepat satu salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji kandidat negasi dengan memasukkan kasus 'satu benar, satu salah'. Kandidat benar wajib memberi nilai B; jika memberi S, berarti hukum De Morgan salah diterapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada syarat 'lulus teori DAN lulus praktik', seorang siswa lulus teori (B) tapi gagal praktik (S) jelas TIDAK memenuhi syarat (negasi = B). Rumus keliru $\neg p \land \neg q$ memberi S$\land$B = S (salah!). Rumus benar $\neg p \lor \neg q$ memberi S$\lor$B = B. Latihan: Buatlah satu kasus nyata untuk membantah anggapan bahwa negasi dari 'kaya dan jujur' adalah 'miskin dan tidak jujur'!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kesalahan konseptual utama Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Diulas kembali bersama kesalahan disjungsi pada Bab 16. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira negasi dari 'keduanya terjadi' adalah 'keduanya tidak terjadi'.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi negasi konjungsi pada gerbang NAND dan pemrograman</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hukum De Morgan pertama dengan gerbang logika digital NAND serta syarat `if` negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa gerbang NAND identik dengan $\neg(p \land q)$ dan menyederhanakan syarat `not (A and B)` dalam kode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi gerbang NAND sebagai $\neg(p \land q)$.</li>
    <li>Penerapan hukum De Morgan pertama pada penulisan syarat berhenti perulangan (*loop*).</li>
    <li>Keterbacaan kode: kapan `not A or not B` lebih jelas daripada `not (A and B)`.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang NAND (<em>Not-AND</em>) menghasilkan keluaran S hanya jika seluruh masukannya bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam kode program: `not (A and B)` ekuivalen dengan `(not A) or (not B)`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar perulangan berhenti jika stok habis atau waktu selesai, syarat lanjut `stok > 0 and waktu > 0` dinegasikan menjadi kondisi berhenti `stok <= 0 or waktu <= 0`. Uji saat stok = $5$, waktu = $0$: syarat lanjut S, kondisi berhenti B. Latihan: Ubahlah `not (umur >= 17 and punya_ktp)` menjadi bentuk tanpa kurung luar!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas padanan logis biner gerbang NAND, bukan perancangan rangkaian transistor fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi hukum De Morgan pertama ke ilmu komputer dasar. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 12.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kondisi berhenti `not (stok > 0 and waktu > 0)` menjadi `stok <= 0 and waktu <= 0` sehingga program berjalan terus saat waktu habis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Negasi disjungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hukum De Morgan kedua: menegasikan disjungsi inklusif ($\neg(p \lor q) \equiv \neg p \land \neg q$), pembuktian dengan tabel 4 baris, penegasan makna 'tidak keduanya' vs 'bukan salah satu pun', negasi gabungan dua selang terpisah, serta negasi disjungsi eksklusif.</p>
  <details>
  <summary><h3>A. Hukum De Morgan kedua: $\neg(p \lor q) \equiv \neg p \land \neg q$</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa negasi dari 'minimal satu benar' adalah 'keduanya harus salah'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan, membuktikan dengan tabel 4 baris, dan menerapkan hukum De Morgan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna intuitif: agar '$p$ atau $q$' bernilai Salah, baik $p$ maupun $q$ keduanya wajib Salah.</li>
    <li>Perubahan operator: tanda $\neg$ masuk ke masing-masing atom dan membalik $\lor$ menjadi $\land$.</li>
    <li>Bukti kesamaan penuh tabel kebenaran 4 baris (S, S, S, B).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum De Morgan kedua menyatakan: $\neg(p \lor q) \equiv \neg p \land \neg q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti tabel 4 baris: kolom $\neg(p \lor q)$ = (S, S, S, B). Kolom $\neg p \land \neg q$ = (S$\land$S, S$\land$B, B$\land$S, B$\land$B) = (S, S, S, B). Identik di seluruh 4 baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Saya pergi ke bioskop atau ke taman' adalah 'Saya tidak pergi ke bioskop <em>dan</em> saya tidak pergi ke taman'. Latihan: Tentukan negasi dari 'Bilangan $n$ habis dibagi 2 atau habis dibagi 5'!</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan pasangan dual langsung dari hukum De Morgan pertama pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada negasi gabungan selang dan bahasa 'tidak ... maupun ...'. (Sumber: Lumen Learning, Mathematics for the Liberal Arts: DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil negasi $\neg(p \lor q)$ sebagai $\neg p \lor \neg q$ (lupa membalik operator $\lor$ menjadi $\land$).</p>
  </details>
  <details>
  <summary><h3>B. Menegasikan disjungsi yang memuat atom negatif</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hukum De Morgan kedua dengan involusi ($\neg\neg p \equiv p$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi seperti $\neg(\neg p \lor q)$ secara bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: distribusi $\neg$ dan ubah $\lor$ menjadi $\land$.</li>
    <li>Langkah 2: hilangkan negasi ganda $\neg\neg$ menjadi bentuk positif.</li>
    <li>Contoh verifikasi nilai kebenaran pada baris campuran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan De Morgan dengan involusi menghilangkan seluruh tanda kurung negasi terluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg(\neg p \lor q) \equiv (\neg\neg p) \land \neg q \equiv p \land \neg q$. Bentuk serupa: $\neg(p \lor \neg q) \equiv \neg p \land q$ dan $\neg(\neg p \lor \neg q) \equiv p \land q$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'Server tidak aktif atau koneksi terputus' ($\neg p \lor q$) adalah 'Server aktif dan koneksi tidak terputus' ($p \land \neg q$). Uji saat $p$=B, $q$=S: awal $\neg(\text{S}\lor\text{S}) = \text{B}$; akhir $\text{B}\land\text{B} = \text{B}$. Latihan: Sederhanakan $\neg(p \lor \neg q)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan singkat: kelak di Buku 04 bentuk $\neg(p \to q) \equiv p \land \neg q$ tepat berasal dari pola ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan keterampilan manipulasi negasi dari Bab 10.B. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tanda negatif lama pada $p$ setelah negasi masuk ke dalam kurung.</p>
  </details>
  <details>
  <summary><h3>C. Menegasikan gabungan dua selang terpisah menjadi interval tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mengubah syarat 'di luar rentang' kembali menjadi syarat 'di dalam rentang' menggunakan De Morgan kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan ekspresi $(x < a) \lor (x > b)$ menjadi interval tunggal $a \le x \le b$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan De Morgan kedua pada $(x < a) \lor (x > b)$.</li>
    <li>Pembalikan tanda relasi: $\neg(x < a) \to x \ge a$ dan $\neg(x > b) \to x \le b$.</li>
    <li>Penggabungan konjungsi $(x \ge a) \land (x \le b)$ menjadi notasi ringkas $a \le x \le b$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi dari dua selang ekor terpisah adalah satu selang tengah tertutup (atau terbuka, bergantung tanda batas awal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg((x < a) \lor (x > b)) \equiv (x \ge a) \land (x \le b) \equiv a \le x \le b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kondisi bahaya mesin adalah $T < 10^\circ\text{C}$ atau $T > 35^\circ\text{C}$, maka kondisi aman (negasinya) adalah $T \ge 10^\circ\text{C}$ dan $T \le 35^\circ\text{C}$, ditulis $10 \le T \le 35$. Latihan: Tentukan negasi dari $(x \le -2) \lor (x \ge 7)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $a < b$ pada garis bilangan real.</p>
  <h4>Keterkaitan</h4>
  <p>Operasi kebalikan eksak dari Subbab 10.C. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil negasi sebagai $10 < T < 35$ sehingga mengabaikan batas $T = 10$ dan $T = 35$.</p>
  </details>
  <details>
  <summary><h3>D. Menegasikan disjungsi eksklusif ($\neg(p \oplus q)$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa negasi XOR bukan sekadar memakai De Morgan biasa secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan bentuk ekuivalen $\neg(p \oplus q)$ dengan menguraikan definisi XOR terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uraikan dulu $p \oplus q \equiv (p \lor q) \land \neg(p \land q)$ (dari Bab 5.C).</li>
    <li>Terapkan De Morgan pertama dan involusi untuk memperoleh $(p \land q) \lor (\neg p \land \neg q)$.</li>
    <li>Makna intuitif: negasi dari 'berbeda' adalah 'sama' (keduanya B atau keduanya S).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\neg(p \oplus q)$ bernilai B jika dan hanya jika nilai kebenaran $p$ dan $q$ identik (keduanya B atau keduanya S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg(p \oplus q) \equiv \neg((p \lor q) \land \neg(p \land q)) \equiv (\neg p \land \neg q) \lor (p \land q)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris 1 ($p$=B, $q$=B): $\neg(B \oplus B) = \neg S = B$; ruas kanan $(S \land S) \lor (B \land B) = S \lor B = B$. Pada baris 2 (BS): kedua ruas memberi S. Latihan: Verifikasi kesamaan kedua ruas pada baris 4 ($p$=S, $q$=S)!</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan simbol ini dengan biimplikasi ($p \leftrightarrow q$) dibahas menyeluruh di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5.C, Bab 10.A, dan Bab 11.A secara utuh. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\neg(p \oplus q)$ dapat diubah menjadi $\neg p \land \neg q$ (salah, karena kasus BB harus bernilai B).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan berpasangan kedua hukum De Morgan dan aplikasi bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kedua hukum De Morgan untuk menegasikan ekspresi campuran 3 variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasikan ekspresi bertingkat seperti $\neg((p \land q) \lor r)$ secara rapi langkah demi langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkasan dualitas kedua hukum De Morgan.</li>
    <li>Prinsip 'kupas bawang': terapkan De Morgan mulai dari operator paling luar ke dalam kurung.</li>
    <li>Verifikasi dengan satu contoh penugasan nilai kebenaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspresi bertingkat, hukum De Morgan diterapkan berulang kali dari lapisan tanda kurung terluar menuju atom terdalam hingga seluruh $\neg$ hanya menempel pada variabel tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh pola: $\neg((p \land q) \lor r) \equiv \neg(p \land q) \land \neg r \equiv (\neg p \lor \neg q) \land \neg r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $\neg(p \land (q \lor \neg r))$. Langkah 1: $\neg p \lor \neg(q \lor \neg r)$. Langkah 2: $\neg p \lor (\neg q \land \neg\neg r) \equiv \neg p \lor (\neg q \land r)$. Uji $(p,q,r)=(\text{B},\text{B},\text{S})$: awal $\neg(\text{B}\land(\text{B}\lor\text{B})) = \text{S}$; akhir $\text{S}\lor(\text{S}\land\text{S}) = \text{S}$. Latihan: Negasikan $(p \lor q) \land \neg r$ hingga tanda $\neg$ hanya menempel pada atom!</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi sistematis ke CNF/DNF lengkap berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penguasaan manipulasi simbol sebelum masuk ke bab penerjemahan bahasa alami (Bab 12–13). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3, Table 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda kurung terlalu dini saat melakukan dua langkah De Morgan sehingga mengubah prioritas antara $\land$ dan $\lor$.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi negasi disjungsi pada gerbang NOR dan filter pengecualian</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hukum De Morgan kedua dengan gerbang logika digital NOR dan penyaringan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gerbang NOR sebagai $\neg(p \lor q)$ dan menerapkannya pada aturan penyaringan data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi gerbang NOR sebagai $\neg(p \lor q)$.</li>
    <li>Penerapan De Morgan kedua pada filter pengecualian (misalnya mengecualikan dua kategori sekaligus).</li>
    <li>Verifikasi baris tunggal B pada saat kedua masukan bernilai S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang NOR (<em>Not-OR</em>) menghasilkan keluaran B hanya ketika seluruh masukannya bernilai S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam filter sistem: `not (A or B)` ekuivalen dengan `(not A) and (not B)`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem email menyaring pesan yang bukan spam ($p$=S) dan bukan promosi ($q$=S) untuk masuk kotak utama: $\neg(p \lor q) \equiv \neg p \land \neg q$. Jika sebuah email berlabel promosi ($q$=B), hasilnya $\text{B} \land \text{S} = \text{S}$ (tidak masuk kotak utama). Latihan: Ubahlah syarat blokir `not (terdaftar or tamu)` menjadi bentuk konjungsi!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ekuivalensi logis dasar gerbang NOR, bukan fisika semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan aplikasi gerbang NAND pada Subbab 10.F. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 12.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan `not A or not B` untuk mengecualikan dua label sekaligus sehingga email berlabel promosi tetap lolos masuk kotak utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menerjemahkan kalimat sehari-hari</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan pemodelan logika (formalisasi): mengubah kalimat bahasa alami sehari-hari menjadi rumus proposisional menggunakan $\neg, \land, \lor, \oplus$ serta menerjemahkan kembali rumus menjadi kalimat bahasa Indonesia yang natural dan tepat makna.</p>
  <details>
  <summary><h3>A. Langkah sistematis formalisasi: pecah atom, definisi kamus, lalu rangkai</h3></summary>
  <p><strong>Catatan:</strong> Prosedur 3 tahap agar terjemahan kalimat tidak meleset atau kehilangan makna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kamus proposisi ($p, q, r$) yang bersih dan merangkai simbol logisnya secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: identifikasi klausa deklaratif positif (hindari menaruh 'tidak' di dalam definisi $p$).</li>
    <li>Tahap 2: tulis kamus definisi huruf variabel secara eksplisit.</li>
    <li>Tahap 3: susun rumus memakai $\neg, \land, \lor, \oplus$ dan pasang tanda kurung pengaman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kamus proposisi (<em>translation key</em>) adalah daftar pemetaan tegas antara huruf variabel logika dan kalimat deklaratif positif yang diwakilinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu definisikan $p$ secara positif (mis. $p$: 'lampu menyala', bukan 'lampu tidak menyala'), sehingga versi negatifnya selalu rapi ditulis $\neg p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Tidak benar bahwa toko buka dan diskon berlaku'. Kamus: $p$ = 'toko buka', $q$ = 'diskon berlaku'. Simbol: $\neg(p \land q)$. Latihan: Buat kamus proposisi dan formalisasikan 'Angga tidak datang atau ia datang terlambat'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalimat tanya, perintah, atau kalimat bersyarat 'jika–maka' (milik Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan latihan ringan dari Bab 1.D menjadi prosedur standar kerja. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kata 'tidak' ke dalam definisi $p$, lalu secara tidak sadar menambahkan $\neg$ lagi di depan $p$.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi kalimat bermakna ganda (ambigu) karena koma dan jeda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana posisi jeda dalam bahasa lisan menentukan letak tanda kurung dalam logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua tafsiran berbeda dari kalimat tanpa pengelompokan tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambiguitas struktural pada kalimat 'A atau B dan C'.</li>
    <li>Tafsiran 1: $(p \lor q) \land r$ vs Tafsiran 2: $p \lor (q \land r)$.</li>
    <li>Cara menghilangkan ambiguitas dengan kata 'baik ... maupun ...' atau 'salah satu dari ...'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambiguitas struktural terjadi ketika satu kalimat alami dapat dipetakan ke dua atau lebih pohon tanda kurung yang tidak ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kedua tafsir pada satu situasi nyata di mana nilainya berbeda, lalu tanyakan mana yang sesuai maksud penulis aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Peserta mendapatkan sertifikat atau piagam dan uang saku'. Tanpa penjelasan, bisa berarti (sertifikat $\lor$ piagam) $\land$ uang saku, atau sertifikat $\lor$ (piagam $\land$ uang saku). Latihan: Buat dua terjemahan tanda kurung berbeda untuk 'Anda boleh memilih kopi atau teh dan roti'!</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan kaidah urutan pengerjaan lambang pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah sengketa tafsir pada dokumen aturan di Bab 14 dan Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalimat bahasa sehari-hari selalu memiliki tepat satu terjemahan simbolik.</p>
  </details>
  <details>
  <summary><h3>C. Menerjemahkan kalimat berpola 'tidak ... dan tidak ...' serta 'baik ... maupun ... tidak ...'</h3></summary>
  <p><strong>Catatan:</strong> Menangani struktur negasi ganda alami yang sering muncul dalam pengumuman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pola kalimat penolakan ganda ke bentuk $\neg p \land \neg q$ atau $\neg(p \lor q)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola 'bukan A dan bukan B' $\to \neg p \land \neg q$.</li>
    <li>Pola 'tidak A maupun B' $\to \neg(p \lor q) \equiv \neg p \land \neg q$.</li>
    <li>Perbedaan tegas dengan 'tidak keduanya' ($\neg(p \land q) \equiv \neg p \lor \neg q$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frasa 'tidak keduanya' (<em>not both</em>) berarti $\neg(p \land q)$, sedangkan 'bukan salah satu pun' (<em>neither ... nor ...</em>) berarti $\neg(p \lor q)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa contoh kasus: jika seseorang mengambil A saja (tidak B), 'tidak keduanya' bernilai B, sedangkan 'bukan salah satu pun' bernilai S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Budi tidak membeli buku maupun pena' berarti $\neg p \land \neg q$ (setara $\neg(p \lor q)$). Sebaliknya, 'Budi tidak membeli buku dan pena sekaligus' berarti $\neg(p \land q)$ (setara $\neg p \lor \neg q$). Latihan: Bedakan makna simbolik 'tidak makan nasi atau roti' vs 'tidak makan nasi dan roti sekaligus'!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis khusus kosakata bahasa Indonesia diperdalam pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung kedua hukum De Morgan (Bab 10 dan Bab 11) ke teks nyata. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan makna 'tidak keduanya' dengan 'tidak salah satu pun'.</p>
  </details>
  <details>
  <summary><h3>D. Menerjemahkan kalimat kompleks tiga proposisi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga atom proposisi beserta negasi dan tanda kurung dari satu paragraf pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pernyataan tiga klausa menjadi ekspresi terstruktur yang utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan penghubung utama (operator terluar) dari struktur kalimat.</li>
    <li>Menggunakan tanda baca titik koma atau kata 'sedangkan' sebagai pemisah blok kurung.</li>
    <li>Melakukan uji balik (terjemahkan ulang ke bahasa biasa) untuk memeriksa kesesuaian makna.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghubung utama (<em>main connective</em>) adalah operator logika yang mengikat dua bagian terbesar kalimat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca kalimat utuh untuk menemukan titik potong utama, beri kurung pada tiap belahan, lalu konversikan isi masing-masing belahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kantin buka dan menjual makanan hangat, atau siswa membawa bekal sendiri'. Dengan $p$: kantin buka, $q$: menjual makanan hangat, $r$: siswa membawa bekal, hasilnya $(p \land q) \lor r$. Latihan: Formalisasikan 'Pintu terkunci tetapi alarm tidak berbunyi, dan lampu tetap menyala'!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pernyataan majemuk tanpa kalimat bersyarat bertingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung menuju Bab 15 (Soal cerita dua hubung). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran koma utama sehingga meletakkan tanda kurung di pasangan klausa yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Penerjemahan balik: dari simbol logika ke bahasa Indonesia yang luwes</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca tidak hanya hafal simbol, tetapi juga mampu mengomunikasikan hasilnya ke pembaca awam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah ekspresi simbolik ber-kurung menjadi kalimat bahasa Indonesia yang baku, jelas, dan tidak kaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari bacaan harfiah kaku seperti 'tidak buka kurung p dan q tutup kurung'.</li>
    <li>Menggunakan frasa baku seperti 'tidak benar bahwa ... sekaligus ...' atau 'minimal salah satu dari ...'.</li>
    <li>Memeriksa konsistensi makna dengan menguji 1–2 skenario nilai B/S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penerjemahan balik (<em>back-translation</em>) adalah uji mutu dengan mengubah rumus simbolik kembali menjadi kalimat alami untuk memastikan tidak ada makna yang bergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan dari operator utama ke dalam. Gunakan 'dan/atau' bila perlu menegaskan disjungsi inklusif, atau 'keduanya sekaligus' untuk konjungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $p$: 'hujan turun' dan $q$: 'jalan licin', rumus $\neg(p \land q)$ diterjemahkan luwes menjadi 'Tidak benar bahwa hujan turun sekaligus jalan licin' atau 'Hujan tidak turun atau jalan tidak licin'. Latihan: Terjemahkan balik $(\neg p) \land (q \lor r)$ dengan $p$: 'tiket habis', $q$: 'bayar tunai', $r$: 'bayar transfer'!</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kejelasan makna logis, bukan gaya sastra.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan keterampilan komunikasi pada laporan analisis aturan Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca $\neg(p \land q)$ sebagai 'tidak $p$ dan $q$' yang terdengar ambigu dalam bahasa Indonesia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kata hubung dalam bahasa Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kekhasan kata hubung bahasa Indonesia (konjungtor) yang sering menjebak saat diformalkan: 'tetapi', 'melainkan', 'sedangkan', 'namun', 'maupun', 'atau', dan 'baik ... maupun ...', serta pengaruh penempatan kata 'tidak', 'bukan', dan 'belum'.</p>
  <details>
  <summary><h3>A. Padanan konjungsi dalam bahasa Indonesia: dan, serta, tetapi, namun, meskipun</h3></summary>
  <p><strong>Catatan:</strong> Membedakan nuansa gaya bahasa (kontras/penambahan) dari kesamaan fungsi kebenaran $\land$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kelompok konjungtor bahasa Indonesia yang seluruhnya dimodelkan sebagai $\land$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konjungtor penjumlahan: *dan, serta, lagi pula, selain itu*.</li>
    <li>Konjungtor pertentangan/konsesif: *tetapi, namun, melainkan, sedangkan, padahal, meskipun, walaupun*.</li>
    <li>Mengapa 'meskipun $p$, $q$' secara nilai kebenaran tetap menuntut $p$ = B dan $q$ = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika proposisional klasik, konjungtor pertentangan bahasa Indonesia tetap bersifat konjungtif ($p \land q$) karena pembicara menegaskan kedua fakta sama-sama terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji substitusi: ganti kata 'tetapi/meskipun/namun' dengan 'dan'. Jika fakta bahwa kedua klausa benar tidak berubah, gunakan $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Walaupun baterai hampir habis, ponsel tetap menyala' menuntut $p$ (baterai hampir habis) = B dan $q$ (ponsel menyala) = B, sehingga dimodelkan $p \land q$. Latihan: Tentukan apakah kata 'padahal' dalam 'Ia tidak membawa payung, padahal cuaca mendung' termasuk $\land$ atau $\lor$!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis pragmatik unsur kejutan atau harapan pembicara berada di ranah linguistik, bukan nilai kebenaran klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pengenalan awal dari Bab 3.C. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kata 'tetapi' berarti operasi pengurangan atau negasi pada klausa kedua.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi 'baik ... maupun ...' sebagai konjungsi terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah kira bahwa kata 'maupun' selalu berarti disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemakaian 'baik $p$ maupun $q$' (konjungsi) dari 'tidak $p$ maupun $q$' (negasi disjungsi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola positif: 'Baik A maupun B hadir' $\equiv p \land q$.</li>
    <li>Pola negatif: 'Tidak A maupun B hadir' $\equiv \neg(p \lor q) \equiv \neg p \land \neg q$.</li>
    <li>Uji dengan kasus 'hanya A hadir': kedua pola bernilai S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjungtor berpasangan 'baik ... maupun ...' menegaskan bahwa kedua unsur sama-sama tercakup (setara dengan 'keduanya').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lihat apakah ada kata negasi ('tidak/bukan/tanpa') di awal kalimat sebelum menentukan simbolnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Baik siswa kelas X maupun kelas XI wajib mengikuti upacara' berarti $p \land q$. Jika hanya kelas X yang hadir, pernyataan tersebut dilanggar. Latihan: Formalisasikan 'Baik laptop maupun tablet tidak boleh dibawa ke ruang ujian'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur sintaksis kalimat bahasa Indonesia baku secara menyeluruh di luar kebutuhan logika.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menghindari jebakan terjemahan pada soal cerita Bab 15 dan 16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengartikan kata 'maupun' sebagai $\lor$ sehingga meloloskan kasus ketika hanya satu pihak yang memenuhi syarat.</p>
  </details>
  <details>
  <summary><h3>C. Kata 'atau' di bahasa Indonesia: kapan inklusif vs kapan eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan petunjuk konteks dan kata penguat untuk menentukan $\lor$ vs $\oplus$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis konteks kalimat bahasa Indonesia ber-kata 'atau' untuk memilih simbol paling akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanda inklusif: 'atau keduanya', 'dan/atau', 'sekurang-kurangnya salah satu'.</li>
    <li>Penanda eksklusif: 'atau ... saja', 'salah satu di antara ... (tidak keduanya)', 'harus memilih satu'.</li>
    <li>Aturan baku matematika jika tidak ada petunjuk konteks: gunakan inklusif ($\lor$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bahasa Indonesia alami, kata 'atau' bersifat polisemi (bisa inklusif maupun eksklusif); pemodelan wajib memanfaatkan konteks aturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan secara eksplisit: 'Apakah pelanggaran terjadi jika kedua pernyataan bernilai benar bersamaan?' Jika melanggar $\to \oplus$, jika boleh $\to \lor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Peserta berhak mendapat potongan harga bagi pelajar atau pengguna kartu kredit' (biasanya eksklusif jika ada klausul tidak dapat digabung promo, inklusif jika boleh digabung). Latihan: Klasifikasikan 'Kaos tersedia dalam warna hitam atau putih' ketika seseorang membeli satu kaos vs memilih stok!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perbandingan formal tabel kebenarannya berada di Bab 5.B dan Bab 7.A.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat menentukan ketepatan aturan seleksi pendaftaran pada Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan secara membabi buta bahwa setiap kata 'atau' pada soal cerita berarti XOR.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan kata negasi: tidak, bukan, belum, dan tanpa</h3></summary>
  <p><strong>Catatan:</strong> Memahami padanan gramatikal berbagai kata penyangkal dalam bahasa Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan kata negasi bahasa Indonesia yang paling tepat secara tata bahasa maupun logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Tidak' menyangkal verba/adjektiva; 'bukan' menyangkal nomina; 'tanpa' setara dengan 'dan tidak'.</li>
    <li>Nuansa waktu pada kata 'belum' dibanding 'tidak' (untuk logika klasik statis sering dipetakan ke $\neg p$).</li>
    <li>Kata bermakna negatif tersembunyi: *gagal, absen, dilarang, mustahil*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'tanpa' berfungsi sebagai gabungan konjungsi dan negasi sekaligus: '$p$ tanpa $q$' berarti $p \land \neg q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menjumpai kata '$p$ tanpa $q$', terjemahkan langsung ke $p \land \neg q$ dan tetap perhatikan bahwa negasinya memakai De Morgan pertama ($\neg p \lor q$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Masuk ruang lab tanpa jas lab' ($p$: masuk ruang lab, $q$: memakai jas lab) dimodelkan $p \land \neg q$. Latihan: Formalisasikan kalimat 'Ia berhasil menyelesaikan proyek tanpa bantuan alat otomatis'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika temporal untuk kata 'belum' vs 'sudah'.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan melewatkan negasi implisit pada Bab 14–16. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata 'tanpa' sehingga hanya menulis $p \land q$ dan membalik makna kalimat.</p>
  </details>
  <details>
  <summary><h3>E. Kata 'hanya' dan 'kecuali' dalam kalimat aturan sehari-hari</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola pengecualian sederhana yang sering dijumpai di pengumuman publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pola '$p$, kecuali $q$' ke bentuk disjungsi dasar $p \lor q$ (atau $p \land \neg q$ sesuai konteks).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna umum 'A, kecuali B': pada keadaan biasa A berlaku apabila tidak terjadi B.</li>
    <li>Pembatasan fokus: kalimat dengan 'kecuali' dibedah sebatas padanan $\neg, \land, \lor$ tanpa teori implikasi.</li>
    <li>Contoh uji pada aturan jam buka dan syarat tiket.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam banyak pengumuman, '$p$ kecuali $q$' berarti bila $q$ tidak terjadi maka $p$ berlaku, yang dalam bentuk disjungsi ekuivalen dengan $p \lor q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji makna dengan skenario: 'Toko buka setiap hari kecuali hari libur nasional'. Jika bukan libur nasional ($\neg q$), toko wajib buka ($p$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Layanan beroperasi, kecuali listrik padam' ($p$: layanan beroperasi, $q$: listrik padam) setidaknya memenuhi $p \lor q$ (bila tidak padam, layanan harus jalan). Latihan: Jelaskan apa yang terjadi bila pada suatu hari listrik tidak padam ($\neg q$ = B) tetapi layanan juga tidak beroperasi ($p$ = S)!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal bentuk kondisional 'unless' ($\\neg q \\to p$) berada di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju Buku 04 (Implikasi dan Biimplikasi). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'kecuali' dengan $\land$ biasa sehingga mengartikan aturan menjadi kedua hal harus terjadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konjungsi dan disjungsi dalam syarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan operator $\neg, \land, \lor, \oplus$ ke dalam perumusan syarat nyata: syarat kelulusan, syarat wajib vs syarat alternatif, penggunaan tabel centang (checklist) syarat, serta cara merumuskan alasan penolakan menggunakan hukum De Morgan.</p>
  <details>
  <summary><h3>A. Syarat kumulatif (wajib semua) vs syarat alternatif (cukup salah satu)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur logika dari dua jenis persyaratan paling umum dalam administrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan syarat wajib-semua dengan $\land$ dan syarat alternatif dengan $\lor$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kumulatif: seluruh poin daftar wajib berstatus terpenuhi ($s_1 \land s_2 \land s_3$).</li>
    <li>Syarat alternatif: cukup satu jalur dari beberapa pilihan terpenuhi ($j_1 \lor j_2$).</li>
    <li>Kombinasi bertingkat: syarat wajib + kelompok syarat alternatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kumulatif menggunakan konjungsi ($\land$), sedangkan syarat alternatif menggunakan disjungsi inklusif ($\lor$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai kata 'wajib seluruhnya/semua' dengan $\land$ dan kata 'salah satu dari/minimal satu' dengan $\lor$, lalu kelompokkan memakai tanda kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat beasiswa: wajib WNI ($w$) DAN nilai rata-rata $\ge 85$ ($n$), serta minimal salah satu dari prestasi lomba ($l$) ATAU surat rekomendasi ($r$). Model: $w \land n \land (l \lor r)$. Latihan: Evaluasi apakah seorang WNI dengan nilai $88$, tanpa lomba, tetapi membawa surat rekomendasi dinyatakan lolos!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada evaluasi biner lolos/tidak lolos tanpa sistem bobot skor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pondasi langsung kajian kasus pendaftaran pada Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memberi tanda kurung sehingga menulis $w \land n \land l \lor r$ yang secara prioritas salah meloloskan non-WNI jika punya surat rekomendasi!</p>
  </details>
  <details>
  <summary><h3>B. Menyusun syarat penolakan (gugur) memakai hukum De Morgan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah aturan 'siapa yang diterima' menjadi aturan otomatis 'siapa yang ditolak'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan syarat gagal seleksi secara tepat dari rumus syarat kelulusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip: syarat ditolak adalah negasi utuh dari syarat diterima.</li>
    <li>Penerapan De Morgan bertahap pada kombinasi $\land$ dan $\lor$.</li>
    <li>Kegunaan praktis untuk menulis pesan alasan penolakan otomatis di sistem.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus syarat gugur didefinisikan sebagai $\neg(\text{Syarat Lolos})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan De Morgan: $\neg(w \land n \land (l \lor r)) \equiv \neg w \lor \neg n \lor (\neg l \land \neg r)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari contoh Subbab 14.A, seorang pendaftar dinyatakan DITOLAK jika: bukan WNI, ATAU nilai $< 85$, ATAU (tidak punya prestasi lomba SEKALIGUS tidak punya surat rekomendasi). Latihan: Turunkan syarat penolakan dari syarat lolos $a \land (b \lor \neg c)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan aturan De Morgan yang sudah dibuktikan pada Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Diaplikasikan secara menyeluruh pada formulir pendaftaran Bab 18. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis alasan penolakan syarat $w \land n$ sebagai 'bukan WNI dan nilai $< 85$' sehingga orang yang hanya kurang nilai tidak masuk kategori ditolak.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan daftar periksa (checklist) sebagai baris tabel kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda centang ($\checkmark$) dan silang ($\times$) pada formulir dengan nilai B dan S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan berkas nyata dengan memetakan formulir ke evaluasi rumus logika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan visual: centang ($\checkmark$) = B, silang ($\times$) = S.</li>
    <li>Evaluasi formulir berkas dengan cepat memakai strategi *short-circuit*.</li>
    <li>Audit kesalahan verifikasi manual oleh panitia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulir verifikasi berkas adalah penerapan nyata satu baris tabel kebenaran untuk seorang pendaftar tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan setiap kolom centang/silang ke B/S, substitusikan ke rumus syarat dengan tanda kurung lengkap, lalu hitung hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada syarat $w \land n \land (l \lor r)$, berkas Ani berisi: $w$=$\checkmark$ (B), $n$=$\times$ (S), $l$=$\checkmark$ (B), $r$=$\checkmark$ (B). Hasil: $\text{B} \land \text{S} \land (\text{B} \lor \text{B}) = \text{S}$ (Ditolak karena $n$ gagal). Latihan: Uji berkas Budi: $w$=$\checkmark$, $n$=$\checkmark$, $l$=$\times$, $r$=$\times$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika boolean sederhana tanpa validasi keaslian dokumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metode evaluasi cepat Bab 8.B dengan tugas panitia seleksi. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan berkas Ani hanya karena '3 dari 4 kolom tercentang' padahal kolom wajib $n$ bernilai S.</p>
  </details>
  <details>
  <summary><h3>D. Syarat eksklusif dan larangan syarat ganda (benturan aturan)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan klausul $\neg(p \land q)$ atau $\oplus$ ketika dua jalur pilihan tidak boleh diambil bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan syarat yang melarang pemilihan rangkap sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh larangan rangkap: peserta boleh ikut jalur prestasi atau jalur zonasi, tidak keduanya.</li>
    <li>Pemodelan memakai $p \oplus q$ maupun $(p \lor q) \land \neg(p \land q)$.</li>
    <li>Deteksi kontradiksi jika dua syarat wajib justru saling menegasikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan saling eksklusif memastikan tidak ada satu pendaftar pun memenuhi kedua kategori yang dilarang digabung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan blok $\land \neg(x \land y)$ pada akhir rumus syarat untuk melarang kombinasi $x$ dan $y$ terjadi bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Boleh mengambil beasiswa A ($a$) atau B ($b$), tetapi tidak keduanya, dan wajib aktif kuliah ($k$)'. Rumus: $k \land (a \oplus b)$. Jika mahasiswa aktif dan dapat keduanya: $\text{B} \land (\text{B} \oplus \text{B}) = \text{B} \land \text{S} = \text{S}$ (melanggar aturan). Latihan: Tulis rumus syarat jika tidak wajib mengambil keduanya tetapi dilarang menerima keduanya bersamaan!</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep eksklusivitas dasar merujuk langsung ke Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian kunci verifikasi aturan pada kajian kasus Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\lor$ untuk jalur pilihan tunggal sehingga sistem tidak menolak pendaftar ganda.</p>
  </details>
  <details>
  <summary><h3>E. Menyederhanakan syarat bertele-tele memakai hukum dasar</h3></summary>
  <p><strong>Catatan:</strong> Memangkas redundansi pada teks aturan yang ditulis panjang tanpa mengubah keputusan lolos/tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi syarat mubazir menggunakan hukum idempoten, dominasi, dan distributif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghapus syarat yang terulang dua kali ($p \land p \equiv p$).</li>
    <li>Mendeteksi syarat yang selalu salah/kontradiksi ($p \land \neg p \equiv \text{S}$).</li>
    <li>Menyederhanakan pola $p \land (p \lor q) \equiv p$ (hukum serapan intuitif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan yang bersih dan bebas redundansi meminimalkan kesalahan tafsir petugas maupun bug pada sistem komputer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu aturan ke bentuk simbolik, periksa apakah ada variabel berulang atau pasangan $p$ dan $\neg p$, lalu sederhanakan tanpa mengubah tabel kebenaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat '$(w \land n) \lor (w \land \neg n)$' (harus WNI dan nilai cukup, atau WNI dan nilai kurang) dapat disederhanakan memakai distributif menjadi $w \land (n \lor \neg n) \equiv w \land \text{B} \equiv w$ (sebenarnya syarat nilai tidak berpengaruh!). Latihan: Sederhanakan syarat $p \land (p \lor q)$ menggunakan tabel kebenaran 4 baris!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal lengkap seluruh hukum serapan berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan perancangan aturan bersih sebelum kajian kasus Bab 18. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 2.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan klausa kontradiktif ($x > 10 \land x < 5$) di dokumen aturan sehingga tidak ada satu pun pendaftar yang lolos.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita dua hubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyelesaian masalah berbentuk soal cerita pendek yang menggabungkan dua kata hubung (seperti negasi–konjungsi, negasi–disjungsi, serta konjungsi–disjungsi) dengan alur empat langkah: identifikasi fakta, susun kamus, evaluasi simbolik, dan uji kewajaran.</p>
  <details>
  <summary><h3>A. Pola pemecahan masalah 4 langkah pada soal cerita logika</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kerangka kerja baku agar siswa tidak menebak jawaban secara intuitif semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal cerita logika secara sistematis dari teks mentah hingga kesimpulan akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: garis bawahi fakta diketahui (nilai B/S) dan pertanyaan utama.</li>
    <li>Langkah 2: buat kamus proposisi ($p, q, r$) yang bersih dan positif.</li>
    <li>Langkah 3: terjemahkan pernyataan aturan menjadi rumus dua hubung.</li>
    <li>Langkah 4: substitusikan nilai fakta dan tafsirkan kembali hasilnya ke bahasa biasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pemecahan 4 langkah mencegah loncatan kesimpulan yang sering memicu kesalahan pada soal ujian berbelit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: `Fakta → Kamus → Rumus → Evaluasi & Verifikasi`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan: 'Alarm tidak aktif jika tidak ada gerakan dan pintu terkunci' (sederhanakan evaluasi untuk status 'pintu terkunci dan ada gerakan'). Dengan $g$: ada gerakan (B), $k$: pintu terkunci (B), nilai 'tidak ada gerakan dan pintu terkunci' = $\neg g \land k = \text{S} \land \text{B} = \text{S}$. Latihan: Terapkan 4 langkah untuk menentukan apakah pernyataan 'Tidak benar bahwa $12$ ganjil dan prima' bernilai B atau S!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada soal cerita proposisional dua hubung tanpa implikasi kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik formalisasi Bab 12 dan evaluasi Bab 8.B. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak B atau S dari kesan bahasa tanpa menuliskan kamus variabel dan tanda kurung.</p>
  </details>
  <details>
  <summary><h3>B. Soal cerita gabungan negasi dan konjungsi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan skenario yang memuat klausa 'tidak benar bahwa A dan B' atau 'A tetapi tidak B'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kedua struktur dan mengevaluasinya pada berbagai skenario fakta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola 1: $\neg(p \land q)$ (tidak keduanya sekaligus).</li>
    <li>Pola 2: $p \land \neg q$ (p terjadi tetapi q gagal).</li>
    <li>Uji perbandingan pada fakta $p$=S, $q$=S.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Letak tanda negasi di luar atau di dalam kurung mengubah jumlah kondisi yang membuat cerita bernilai benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu tanda kurung yang sesuai maksud cerita sebelum memasukkan nilai B/S dari masing-masing fakta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siska mengaku 'Saya tidak mengerjakan PR dan tidak bermain gim' ($\neg p \land \neg q$). Ternyata ia bermain gim ($q$=B) dan tidak mengerjakan PR ($p$=S). Nilai pengakuan: $\text{B} \land \text{S} = \text{S}$ (bohong). Bandingkan bila ia berkata 'Tidak benar saya mengerjakan PR sekaligus bermain gim' ($\neg(p \land q)$): nilainya $\neg(\text{S}\land\text{B}) = \text{B}$ (jujur). Latihan: Evaluasi kedua pengakuan bila Siska mengerjakan PR dan tidak bermain gim!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup soal teka-teki *knights and knaves* tingkat lanjut multi-pelaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hukum De Morgan pertama (Bab 10). (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'tidak A dan tidak B' setara dengan 'tidak benar bahwa A dan B'.</p>
  </details>
  <details>
  <summary><h3>C. Soal cerita gabungan negasi dan disjungsi</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus 'tidak A atau B', 'bukan A maupun B', serta pernyataan pembalikan alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pernyataan cerita berbasis $\neg(p \lor q)$, $\neg p \lor q$, dan $p \lor \neg q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola 1: $\neg(p \lor q)$ (keduanya harus gagal).</li>
    <li>Pola 2: $\neg p \lor q$ (jika p benar, maka q harus benar agar tidak S).</li>
    <li>Langkah evaluasi tercepat dengan mencari satu komponen pemalsu atau pembenar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pola $\neg(p \lor q)$, cukup satu fakta bernilai B di dalam kurung untuk langsung mematahkan seluruh pernyataan menjadi S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi fakta ke dalam kurung terlebih dahulu, hitung nilai $\lor$, lalu balikkan nilai akhirnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panitia menyatakan 'Peserta tidak pernah membatalkan jadwal atau terlambat' ($\neg(p \lor q)$). Data menunjukkan Dini tidak membatalkan ($p$=S) tetapi terlambat ($q$=B). Evaluasi: $\neg(\text{S}\lor\text{B}) = \neg\text{B} = \text{S}$ (pernyataan terbantah). Latihan: Evaluasi $\neg p \lor q$ saat $p$=B dan $q$=S!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ekuivalensi penuh dengan implikasi berada di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hukum De Morgan kedua (Bab 11). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyimpulkan pernyataan $\neg(p \lor q)$ bernilai B ketika salah satu di dalam kurung masih bernilai B.</p>
  </details>
  <details>
  <summary><h3>D. Soal cerita gabungan konjungsi dan disjungsi dengan kasus batas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan cerita berpola $(p \land q) \lor r$ maupun $p \land (q \lor r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji siapa saja tokoh dalam cerita yang memenuhi atau melanggar aturan gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan perbedaan mendasar antara syarat utama ditambah opsi alternatif vs dua jalur terpisah.</li>
    <li>Evaluasi tabel kecil berisi 3–4 nama tokoh sekaligus.</li>
    <li>Menandai kasus batas saat tepat satu syarat alternatif terpenuhi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengelompokan tanda kurung menentukan apakah sebuah klausa merupakan kewajiban mutlak atau sekadar jalur cadangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah nama-nama tokoh cerita menjadi baris-baris tabel evaluasi ringkas: `Nama | p | q | r | Hasil`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan akses ruang baca: 'Membawa kartu anggota ($k$) DAN (memakai sepatu tertutup ($s$) ATAU punya izin khusus ($i$))'. Budi membawa kartu ($k$=B), memakai sandal ($s$=S), punya izin ($i$=B): $\text{B} \land (\text{S} \lor \text{B}) = \text{B}$ (boleh masuk). Citra tidak bawa kartu ($k$=S), bersepatu ($s$=B), punya izin ($i$=B): $\text{S} \land (\text{B} \lor \text{B}) = \text{S}$ (ditolak). Latihan: Uji aturan jika tanda kurungnya diubah menjadi $(k \land s) \lor i$ untuk Citra!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan basis data SQL (di luar cakupan Matematika Dasar).</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan aturan prioritas Bab 9 dan syarat nyata Bab 14. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan urutan evaluasi antara nama tokoh dengan syarat utama.</p>
  </details>
  <details>
  <summary><h3>E. Soal cerita deduksi sederhana dari fakta tunggal yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menalar mundur nilai variabel yang hilang apabila hasil akhir gabungan sudah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai komponen tak diketahui (atau menyatakan 'tidak dapat ditentukan') dari nilai akhir pernyataan majemuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $p \land q$ = B, nilai $p$ dan $q$ pasti keduanya B.</li>
    <li>Jika $p \lor q$ = S, nilai $p$ dan $q$ pasti keduanya S.</li>
    <li>Mengenali kasus tidak pasti (ambiguitas) saat hanya diketahui $p \land q$ = S atau $p \lor q$ = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penalaran mundur (<em>backward evaluation</em>) menyimpulkan nilai komponen atomik yang mungkin agar rumus menghasilkan nilai akhir yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel kebenaran sebagai saringan: buang semua baris yang tidak cocok dengan fakta akhir, lalu lihat apakah nilai variabel yang ditanya unik di seluruh baris tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui 'Rina tidak belajar atau ia lulus ujian' ($\neg p \lor q$) bernilai S. Satu-satunya baris yang membuat disjungsi bernilai S adalah $\neg p$=S ($p$=B) dan $q$=S. Jadi pasti Rina belajar tetapi tidak lulus ujian! Latihan: Jika diketahui $p \lor q$ = B dan $p$ = B, apakah nilai $q$ dapat dipastikan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan sistem pembuktian formal pohon semantik (tableau).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi inferensi menuju rumpun 02 (Logika Predikat dan Inferensi). (Sumber: Stanford Encyclopedia of Philosophy, Classical Logic, Sec. 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu jawaban tunggal pada kasus yang sebenarnya masih memiliki lebih dari satu baris kemungkinan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan umum kata hubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum dan membedah kesalahan paling sering terjadi dalam penggunaan negasi, konjungsi, dan disjungsi—mulai dari salah menerapkan hukum De Morgan, tertukar inklusif vs eksklusif, mengabaikan prioritas operator, hingga kekeliruan memodelkan antonim dan pertidaksamaan.</p>
  <details>
  <summary><h3>A. Salah menerapkan hukum De Morgan (lupa membalik operator)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kekeliruan klasik $\neg(p \land q) \neq \neg p \land \neg q$ dan $\neg(p \lor q) \neq \neg p \lor \neg q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali, membantah dengan contoh penyangkal, dan memperbaiki kesalahan De Morgan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 'tanda negasi masuk' tidak sama dengan sifat distributif aljabar biasa.</li>
    <li>Contoh penyangkal singkat (counterexample) untuk kedua kesalahan.</li>
    <li>Jembatan keledai: 'Pisahkan negasi, balikkan tandanya' ($\land \leftrightarrow \lor$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh penyangkal (<em>counterexample</em>) adalah satu kombinasi nilai B/S yang membuktikan dua ekspresi tidak ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa pada baris campuran ($p$=B, $q$=S) segera setelah menegasikan pernyataan majemuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim keliru $\neg(p \land q) \equiv \neg p \land \neg q$ langsung gugur saat $p$=B, $q$=S: ruas kiri $\neg(\text{B}\land\text{S}) = \text{B}$, sedangkan ruas kanan $\text{S}\land\text{B} = \text{S}$. Bentuk benarnya adalah $\neg p \lor \neg q$ ($\text{S}\lor\text{B} = \text{B}$). Latihan: Berikan satu baris penyangkal untuk klaim keliru $\neg(p \lor q) \equiv \neg p \lor \neg q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum dan mendiagnosis kesalahan yang dipelajari pada Bab 10 dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kehilangan poin besar pada soal ekuivalensi Buku 06. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\neg(p \land q) = \neg p \land \neg q$ karena mengira tanda $\neg$ bekerja seperti tanda minus pada $-(a+b)$ tanpa mengubah operator tengah.</p>
  </details>
  <details>
  <summary><h3>B. Tertukar disjungsi inklusif ($\lor$) dan eksklusif ($\oplus$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak nyata salah memilih jenis 'atau' pada kasus ketika keduanya benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kesalahan pemodelan 'atau' dalam soal cerita dan dokumen syarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala kesalahan: menolak kombinasi B-B pada aturan inklusif, atau meloloskan B-B pada aturan eksklusif.</li>
    <li>Uji wajib: selalu periksa skenario kedua pernyataan benar bersamaan.</li>
    <li>Kaitan dengan konvensi buku matematika (default = inklusif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan jenis disjungsi hanya tampak pada baris pertama tabel kebenaran ($p$=B, $q$=B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu kalimat uji untuk kasus B-B; jika kalimat itu dianggap sah $\to$ pakai $\lor$; jika dianggap melanggar $\to$ pakai $\oplus$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam aturan 'Diskon diberikan bagi pemegang kartu pelajar atau lansia', jika seseorang keduanya tidak mungkin (batal B-B), sedangkan pada 'Peserta mahir Excel atau Word', kandidat mahir keduanya jelas harus lolos (pakai $\lor$, bukan $\oplus$). Latihan: Perbaiki kesalahan seseorang yang menilai '$4$ genap atau $4 > 2$' bernilai Salah karena keduanya benar!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan salah pilih operator pada Bab 4, 5, dan 7.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketepatan pemodelan kasus nyata Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pertanyaan yang memakai kata 'atau' harus dijawab S apabila kedua bagian benar.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan tanda kurung dan urutan prioritas</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana kelalaian memasang tanda kurung mengubah keputusan logika secara total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit ekspresi panjang untuk mendeteksi ambiguitas kurung dan memperbaiki salah baca.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan paling umum: membaca $\neg p \land q$ sebagai $\neg(p \land q)$.</li>
    <li>Kesalahan kedua: membaca $p \lor q \land r$ sebagai $(p \lor q) \land r$.</li>
    <li>Solusi aman: biasakan menulis tanda kurung penuh pada setiap campuran $\land$ dan $\lor$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas baku tanpa kurung selalu mengikat $\neg$ lebih kuat dari $\land$, dan $\land$ lebih kuat dari $\lor$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisipkan kurung sesuai aturan Bab 9 terlebih dahulu sebelum menghitung satu pun nilai B/S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ekspresi $p \lor q \land r$ dengan $p$=B, $q$=S, $r$=S: cara benar $B \lor (S \land S) = B \lor S = B$; cara salah kiri-ke-kanan $(B \lor S) \land S = B \land S = S$. Latihan: Tunjukkan satu pasangan nilai $(p, q)$ di mana $\neg p \land q$ dan $\neg(p \land q)$ menghasilkan nilai berbeda!</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan kaidah urutan pengerjaan pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari bug logika pada aturan bersyarat spreadsheet atau kode program. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1, Table 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai ekspresi campuran panjang murni dari kiri ke kanan tanpa memperhatikan prioritas.</p>
  </details>
  <details>
  <summary><h3>D. Antonim ekstrem dan kesalahan batas pertidaksamaan saat negasi</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kebiasaan menyamakan negasi dengan lawan kata ekstrem atau melupakan tanda sama dengan ($=$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi celah logika pada negasi sifat dan rentang bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan antonim: menegasikan 'panas' menjadi 'dingin' (mengabaikan kondisi 'hangat/suam-suam kuku').</li>
    <li>Jebakan batas: menegasikan $x \ge 5$ menjadi $x \le 5$ (melibatkan $x = 5$ di kedua sisi).</li>
    <li>Uji cakupan: gabungan $p$ dan $\neg p$ wajib mencakup 100% kemungkinan tanpa tumpang tindih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi yang sah wajib bersifat saling lepas ($p \land \neg p \equiv \text{S}$) dan saling menghabiskan ($p \lor \neg p \equiv \text{B}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pertidaksamaan, uji nilai batasnya persis ($x = a$); nilai itu wajib benar di salah satu saja—tidak boleh benar di keduanya atau salah di keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika syarat lulus adalah $x \ge 70$, menegasikannya menjadi $x \le 70$ membuat siswa bernilai $70$ disebut 'lulus sekaligus tidak lulus' (kontradiksi!). Negasi benarnya adalah $x < 70$. Latihan: Perbaiki negasi keliru 'warna baju merah' $\to$ 'warna baju biru' dan '$x < 0$' $\to$ '$x > 0$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Mengulas kembali ketelitian Bab 2.B dan Bab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah celah aturan ambang batas nilai pada Bab 18. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda sama dengan ($=$) atau menggandakannya pada kedua sisi negasi.</p>
  </details>
  <details>
  <summary><h3>E. Salah menafsirkan kata 'tetapi', 'tanpa', dan 'tidak keduanya'</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa cepat untuk menghindari jebakan kosakata bahasa Indonesia pada soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan meluruskan salah tafsir yang dipicu oleh nuansa bahasa sehari-hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyalahartikan 'tetapi' sebagai $\neg$ atau $\oplus$ (padahal $\land$).</li>
    <li>Melewatkan kata 'tanpa' yang berarti $\land \neg$.</li>
    <li>Menyamakan 'tidak keduanya' ($\neg(p \land q)$) dengan 'tidak satu pun' ($\neg(p \lor q)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel koreksi cepat kosakata Indonesia menghilangkan kesenjangan antara makna komunikatif dan makna truth-functional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengoreksi terjemahan sendiri, selalu tanya: 'Pada skenario apa kalimat asli ini benar, dan pada skenario apa rumus saya benar?'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Hadir tetapi tidak mengumpulkan tugas' sering salah ditulis $p \lor \neg q$ oleh pemula; bentuk benarnya adalah $p \land \neg q$ karena kedua fakta terjadi. Latihan: Koreksi terjemahan salah dari 'Budi tidak membawa pena maupun pensil' yang ditulis $\neg p \lor \neg q$!</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman kesalahan dari Bab 12 dan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi latihan campuran Bab 17. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kalimat kata demi kata secara kaku tanpa memverifikasi kondisi benar-salahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Latihan campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan terpadu bertingkat dari mudah hingga menantang yang mencampur seluruh materi Bab 1–16: evaluasi simbolik cepat, penyusunan tabel kebenaran 4 dan 8 baris, penyederhanaan dengan De Morgan, formalisasi kalimat bahasa Indonesia, serta deteksi kesalahan.</p>
  <details>
  <summary><h3>A. Paket 1: Evaluasi nilai kebenaran cepat dan urutan prioritas</h3></summary>
  <p><strong>Catatan:</strong> Latihan inti mengevaluasi ekspresi majemuk untuk satu penugasan nilai tanpa tabel penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal evaluasi campuran $\neg, \land, \lor, \oplus$ dengan ketepatan 100%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi 1–2 variabel memakai substitusi langsung.</li>
    <li>Evaluasi 3 variabel dengan prioritas implisit (tanpa tanda kurung penuh).</li>
    <li>Uji kesadaran posisi negasi di dalam vs di luar kurung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi cepat: selalu selesaikan tanda kurung terdalam, lalu $\neg$, lalu $\land$, lalu $\lor/\oplus$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan soal per baris langkah yang jelas agar setiap perubahan nilai mudah ditelusuri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui $p$=B, $q$=S, $r$=B. Evaluasi $\neg p \lor q \land \neg r$: langkah 1 ($\neg$): $\text{S} \lor \text{S} \land \text{S}$; langkah 2 ($\land$): $\text{S} \lor \text{S}$; langkah 3 ($\lor$): S. Latihan: Evaluasi $(p \oplus r) \land (\neg q \lor \neg r)$ untuk nilai $p$=B, $q$=S, $r$=B!</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan difokuskan pada keterampilan berhitung logis tanpa kalkulator atau perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2–5 dan Bab 9. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1 Exercises).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan penulisan langkah antara sehingga salah membalik satu tanda di kepala.</p>
  </details>
  <details>
  <summary><h3>B. Paket 2: Konstruksi tabel kebenaran lengkap dan klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun tabel 4 baris dan 8 baris serta mengklasifikasikan hasilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel lengkap yang rapi dan menentukan apakah rumus termasuk tautologi, kontradiksi, atau kontingensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel 4 baris membandingkan dua rumus kandidat ekuivalen.</li>
    <li>Tabel 8 baris untuk ekspresi 3 variabel gabungan.</li>
    <li>Klasifikasi akhir kolom hasil (tautologi/kontradiksi/kontingensi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi dilakukan murni dari seluruh isi kolom terakhir: semua B (tautologi), semua S (kontradiksi), campuran (kontingensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan baku BB–BS–SB–SS (4 baris) atau BBB–SSS (8 baris) dan sertakan kolom bantu untuk setiap negasi dan tanda kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Susun tabel 4 baris untuk $(p \land q) \lor (\neg p \lor \neg q)$. Karena $\neg p \lor \neg q \equiv \neg(p \land q)$, seluruh 4 baris bernilai (B, B, B, B), sehingga termasuk tautologi! Latihan: Susun tabel 4 baris untuk $(p \lor q) \land (\neg p \land \neg q)$ dan tentukan klasifikasinya!</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga 3 variabel berbeda (8 baris).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6–8. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.3 Exercises).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyertakan kolom bantu sehingga kehilangan jejak evaluasi di tengah tabel.</p>
  </details>
  <details>
  <summary><h3>C. Paket 3: Manipulasi hukum De Morgan dan negasi ganda</h3></summary>
  <p><strong>Catatan:</strong> Latihan membentuk negasi bersih tanpa kurung luar dari rumus simbolik maupun pertidaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kedua hukum De Morgan dan involusi berantai secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Negasi konjungsi/disjungsi dasar dua variabel.</li>
    <li>Negasi ekspresi bertingkat tiga variabel.</li>
    <li>Negasi interval bilangan ganda dan gabungan dua selang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk negasi sederhana disebut bersih apabila tanda $\neg$ hanya menempel langsung pada proposisi atomik (atau sudah dibalik menjadi simbol relasi lawan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kupas kurung dari luar ke dalam menggunakan De Morgan, lalu hilangkan seluruh $\neg\neg$ dengan hukum involusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasikan $(\neg p \lor q) \land r$: langkah 1 $\neg(\neg p \lor q) \lor \neg r$; langkah 2 $(\neg\neg p \land \neg q) \lor \neg r$; langkah 3 $(p \land \neg q) \lor \neg r$. Latihan: Tentukan negasi bersih dari pernyataan '$x \le 2$ atau $(x > 5 \text{ dan } x \le 10)$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan lanjutan ke bentuk normal (CNF/DNF) dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2, Bab 10, dan Bab 11. (Sumber: Lumen Learning, DeMorgan's Laws Practice).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membalik operator paling luar tetapi lupa membalik operator di dalam tanda kurung kedua.</p>
  </details>
  <details>
  <summary><h3>D. Paket 4: Formalisasi kalimat dan pemecahan soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengubah kalimat bahasa Indonesia kaya kata hubung menjadi simbol dan menarik kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal terapan teks bahasa Indonesia lengkap dengan kamus variabel dan pembuktian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalimat memuat 'tetapi', 'meskipun', 'tanpa', 'maupun', atau 'tidak keduanya'.</li>
    <li>Pengujian siapa saja yang lolos pada soal cerita syarat berlapis.</li>
    <li>Penerjemahan balik rumus hasil negasi ke bahasa Indonesia yang luwes.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban formalisasi selalu dinilai dari tiga komponen: ketepatan kamus positif, ketepatan operator, dan kelengkapan tanda kurung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis `Kamus → Simbol → Uji 1 Kasus` pada setiap soal agar tidak terjadi salah tafsir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Karyawan dapat cuti jika masa kerja $\ge 1$ tahun ($m$) dan tidak memiliki catatan pelanggaran ($p$), tetapi tidak sedang masa sibuk ($s$)'. Model: $m \land \neg p \land \neg s$. Latihan: Tuliskan syarat karyawan DITOLAK cuti dalam bahasa Indonesia luwes memakai De Morgan!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kalimat bersyarat 'jika–maka' (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 12–15. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan kamus variabel tidak tertulis sehingga pembaca tidak tahu arti $p, q, s$.</p>
  </details>
  <details>
  <summary><h3>E. Paket 5: Audit jawaban salah dan refleksi perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Latihan tingkat lanjut: bertindak sebagai pemeriksa yang menemukan kesalahan dalam solusi orang lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penyebab kesalahan, memberi contoh penyangkal, dan menuliskan solusi korektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendiagnosis kesalahan De Morgan, prioritas, antonim, dan XOR.</li>
    <li>Menyusun satu baris *counterexample* ringkas sebagai bukti.</li>
    <li>Memperbaiki jawaban hingga lulus uji tabel kebenaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan mengaudit kesalahan orang lain menandakan penguasaan konsep di tingkat tertinggi (evaluasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format 3 baris: `Lokasi Salah | Bukti Penyangkal (B/S) | Perbaikan Benar`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jawaban salah: 'Negasi dari $x > 4$ dan $y \le 2$ adalah $x \le 4$ dan $y > 2$'. Audit: pada $x = 5, y = 5$, pernyataan awal S (negasi wajib B), namun jawaban salah memberi $\text{S}\land\text{B} = \text{S}$. Perbaikan: ganti 'dan' menjadi 'atau' ($x \le 4 \lor y > 2$). Latihan: Audit jawaban salah 'Negasi dari $(p \lor q) \land r$ adalah $(\neg p \land \neg q) \land \neg r$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum seluruh pola kesalahan di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi audit menyeluruh pada kajian kasus Bab 18. (Sumber: Stanford CS103, Mathematical Logic Lecture 05).</p>
  <h4>Kesalahan umum</h4>
  <p>Sekadar mengatakan 'salah rumus' tanpa memberikan satu contoh kasus konkret yang membuktikannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus aturan pendaftaran</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh materi buku dalam satu kajian kasus nyata yang utuh: membedah teks aturan pendaftaran beasiswa/pelatihan, memformalkan syarat lolos dan syarat gugur, menguji berkas 6 pendaftar fiktif pada tabel keputusan, mendeteksi benturan aturan, serta menyusun rekomendasi revisi teks aturan yang bebas ambiguitas.</p>
  <details>
  <summary><h3>A. Membedah teks aturan pendaftaran dan membangun kamus proposisi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dokumen aturan alami dan mengurai seluruh klausa syarat menjadi variabel atomik bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah paragraf aturan pendaftaran menjadi kamus variabel positif yang lengkap dan bebas tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teks aturan kasus: Beasiswa Pelatihan Teknologi Pemuda.</li>
    <li>Identifikasi syarat wajib (usia $17\text{--}25$, WNI, belum pernah menerima beasiswa sejenis).</li>
    <li>Identifikasi syarat jalur alternatif (nilai rapor $\ge 85$ atau sertifikat lomba) dan aturan eksklusif (pilih tepat satu bidang: Desain atau Data).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi aturan formal adalah hasil konversi teks pengumuman publik menjadi daftar variabel biner ($p_1, p_2, \dots$) beserta hubungan logisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan huruf singkat bermakna: $w$ (WNI), $u$ ($17 \le \text{usia} \le 25$), $b$ (pernah terima beasiswa sebelumnya), $n$ (nilai $\ge 85$), $l$ (punya sertifikat lomba), $d_1$ (pilih Desain), $d_2$ (pilih Data).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat 'belum pernah menerima beasiswa sejenis' ditulis sebagai $\neg b$ dengan definisi positif $b$: 'pernah menerima beasiswa sejenis'. Dengan demikian, seluruh 7 variabel bersih bernilai positif. Latihan: Mengapa syarat usia $17 \le \text{usia} \le 25$ boleh dipecah lagi menjadi dua atom $u_1 \land u_2$?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus bersifat simulasi edukatif agar seluruh langkah mudah direproduksi pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 12 dan Bab 13 secara langsung pada dokumen realistis. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua syarat berbeda (mis. WNI dan usia) ke dalam satu huruf variabel sehingga tidak bisa diaudit terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun rumus syarat diterima dan menurunkan syarat ditolak (De Morgan)</h3></summary>
  <p><strong>Catatan:</strong> Membangun ekspresi tunggal lengkap untuk kelulusan administrasi sekaligus rumus alasan penolakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan rumus penuh syarat lolos beserta negasinya memakai De Morgan bertingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Syarat Lolos: $L = w \land u \land \neg b \land (n \lor l) \land (d_1 \oplus d_2)$.</li>
    <li>Penurunan Syarat Ditolak: $T = \neg L$ memakai De Morgan pertama, kedua, dan involusi.</li>
    <li>Penerjemahan ulang $T$ menjadi daftar alasan penolakan yang jelas untuk panitia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan rumus $(L, \neg L)$ menjamin setiap berkas pendaftar jatuh tepat ke salah satu keputusan: Diterima atau Ditolak (tidak ada berkas menggantung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\neg L \equiv \neg w \lor \neg u \lor b \lor (\neg n \land \neg l) \lor \neg(d_1 \oplus d_2)$, di mana $\neg(d_1 \oplus d_2) \equiv (d_1 \land d_2) \lor (\neg d_1 \land \neg d_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas otomatis DITOLAK apabila minimal satu dari 5 hal ini terjadi: bukan WNI, usia di luar $17\text{--}25$, pernah dapat beasiswa, (nilai $< 85$ sekaligus tidak punya sertifikat), atau (memilih kedua bidang sekaligus atau tidak memilih sama sekali). Latihan: Sederhanakan alasan penolakan bila klausul $(d_1 \oplus d_2)$ diganti menjadi inklusif $(d_1 \lor d_2)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan seluruh aturan Bab 5.C, Bab 10, Bab 11, dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti analisis kasus dari buku ini. (Sumber: Lumen Learning, DeMorgan's Laws).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda $\oplus$ secara benar saat menurunkan syarat penolakan sehingga kasus memilih keduanya tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Uji tabel keputusan terhadap enam pendaftar fiktif</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan proses verifikasi administrasi nyata menggunakan tabel kebenaran selektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi 6 profil pendaftar termasuk kasus batas dan mencantumkan alasan pasti bagi yang ditolak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendaftar 1 (Sari): lolos seluruh syarat dan memilih tepat 1 bidang $\to$ Diterima.</li>
    <li>Pendaftar 2 (Raka): nilai $82$ tapi punya sertifikat lomba $\to$ cek disjungsi $(n \lor l)$.</li>
    <li>Pendaftar 3–6: masing-masing gagal pada usia batas, beasiswa ganda, tidak pilih bidang, atau pilih dua bidang sekaligus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel keputusan (<em>decision table</em>) memetakan kombinasi nilai variabel dari setiap pendaftar ke hasil akhir `Diterima` / `Ditolak` beserta kode alasan kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi tiap blok kurung satu per satu: $W = w \land u \land \neg b$, $A = n \lor l$, dan $P = d_1 \oplus d_2$, lalu hitung $L = W \land A \land P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Raka ($w$=B, $u$=B, $b$=S, $n$=S, $l$=B, $d_1$=B, $d_2$=S): $W$=B, $A$=S$\lor$B=B, $P$=B$\oplus$S=B $\implies L$=B (Diterima). Dimas ($w$=B, $u$=B, $b$=S, $n$=B, $l$=S, $d_1$=B, $d_2$=B): $W$=B, $A$=B, $P$=B$\oplus$B=S $\implies L$=S (Ditolak karena memilih dua bidang sekaligus). Latihan: Evaluasi berkas Maya dengan usia $26$, WNI, belum pernah beasiswa, nilai $92$, punya sertifikat, hanya memilih Data!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian logika evaluasi tanpa proses wawancara atau pemeringkatan kuota.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan simulasi baris tabel (Bab 6–8) ke aplikasi administrasi nyata (Bab 14.C). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan Dimas hanya karena ia berprestasi tinggi tanpa menyadari pelanggaran syarat eksklusif $d_1 \oplus d_2$.</p>
  </details>
  <details>
  <summary><h3>D. Mendeteksi ambiguitas dan potensi celah pada teks aturan asli</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit redaksi pengumuman untuk menemukan frasa yang berpotensi memicu sengketa tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kalimat aturan yang rawan disalahpahami serta menjelaskan dua tafsir yang mungkin muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah 1: penulisan 'usia 17–25 tahun' tanpa keterangan apakah tepat 25 tahun 1 hari masih masuk.</li>
    <li>Celah 2: penulisan 'atau' tanpa penegasan inklusif/eksklusif pada jalur nilai vs lomba.</li>
    <li>Celah 3: tidak adanya tanda kurung tekstual pada kalimat gabungan syarat wajib dan alternatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit teks aturan memeriksa kesesuaian antara spesifikasi formal $(L)$ dan redaksi bahasa Indonesia yang dibaca masyarakat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap kata 'dan', 'atau', dan angka batas di pengumuman, lalu periksa apakah ada lebih dari satu tafsir logis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika panitia menulis 'Nilai $\ge 85$ atau sertifikat lomba dan memilih bidang Data', tafsir $(n \lor l) \land d_2$ berbeda dengan $n \lor (l \land d_2)$ bagi pendaftar bernilai $88$ yang tidak memilih bidang apa pun! Latihan: Tunjukkan celah tafsir dari frasa 'usia di bawah 25 tahun' vs 'usia maksimal 25 tahun'!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek hukum perdata atau gugatan administrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pelajaran ambiguitas dari Bab 12.B dan Bab 16 secara konkret. (Sumber: Stanford Encyclopedia of Philosophy, Propositional Logic, Sec. 1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pembaca akan menafsirkan kata 'atau' sama persis seperti maksud panitia.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun ulang teks aturan final yang tegas dan bebas ambiguitas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kembali pengumuman pendaftaran versi revisi serta panduan implementasi ke formulir digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang aturan logika menjadi daftar butir bahasa Indonesia yang jelas, terstruktur, dan langsung dapat diprogram.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti paragraf panjang dengan daftar bernomor dan sub-butir berindentasi.</li>
    <li>Menegaskan kata 'SEMUA syarat berikut wajib dipenuhi', 'MINIMAL SATU dari...', dan 'TEPAT SATU (tidak keduanya)'.</li>
    <li>Penutup buku: jembatan menuju Buku 04 (Implikasi dan Biimplikasi) untuk memodelkan aturan 'Jika diterima, maka wajib daftar ulang'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Redaksi aturan ramah logika menggunakan penanda eksplisit untuk $\land$ ('seluruhnya'), $\lor$ ('minimal satu / dan/atau'), $\oplus$ ('tepat satu, tidak keduanya'), dan batas inklusif/eksklusif bilangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji teks final dengan menerjemahkan balik (Subbab 12.E) oleh orang kedua; jika rumus yang dihasilkan identik dengan $L$, teks dinyatakan lolos audit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh revisi final: (1) Wajib memenuhi SELURUHnya: WNI, usia inklusif $17 \le \text{umur} \le 25$ pada tanggal penutupan, dan belum pernah menerima beasiswa sejenis. (2) Wajib memenuhi MINIMAL SATU: nilai rapor $\ge 85{,}00$ dan/atau memiliki sertifikat lomba. (3) Wajib memilih TEPAT SATU bidang (tidak boleh keduanya atau kosong): Desain atau Data. Latihan: Tuliskan satu aturan tambahan 'Jika pendaftar lolos tahap administrasi, maka ia mengikuti tes wawancara' dan identifikasi mengapa buku berikutnya (Buku 04) diperlukan untuk memodelkannya!</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup tuntas seluruh rangkaian Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke Buku 04 (*Implikasi dan Biimplikasi*) serta Buku 06 (*Ekuivalensi Logis*). (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang aturan menggunakan kalimat panjang bersambung tanpa pemisah daftar dan tanpa penegasan inklusif/eksklusif.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa audit mandiri dan jembatan menuju Buku 04</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen evaluasi akhir bagi pembaca sebelum melangkah ke implikasi dan biimplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi penguasaan seluruh 18 bab Buku 03 serta mengenali batas tempat Buku 04 dibutuhkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa 5 kompetensi utama (operator, tabel, prioritas, De Morgan, formalisasi).</li>
    <li>Contoh aturan yang tidak dapat dimodelkan akurat hanya dengan $\neg, \land, \lor$ tanpa memahami implikasi.</li>
    <li>Peta lanjut ke Buku 04 (*Implikasi dan Biimplikasi*) dan Buku 06 (*Ekuivalensi Logis*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kesiapan belajar adalah pengecekan mandiri bahwa seluruh prasyarat logika penghubung dasar telah dikuasai tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji 3 butir akhir: (1) Buat tabel 4 baris XOR; (2) Negasikan $p \land (q \lor \neg r)$; (3) Formalisasikan 'tidak keduanya' vs 'bukan salah satu pun'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh transisi ke Buku 04: kalimat 'Jika pendaftar lolos administrasi ($L$), maka ia wajib mengikuti wawancara ($W$)' memiliki sifat kebenaran yang berbeda dari $L \land W$, sebab pendaftar yang tidak lolos ($L$=S) tetap patuh aturan walaupun tidak diwawancarai! Latihan: Tuliskan satu aturan pendaftaran nyata yang memerlukan kata hubung 'jika dan hanya jika'!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup orientatif tanpa memasuki pembuktian formal implikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan tuntas Buku 03 dengan lanjutan seri di rumpun 01 Logika Proposisional. (Sumber: Rosen, Discrete Mathematics and Its Applications, 8th ed., Ch. 1.1–1.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan aturan 'jika–maka' dimodelkan sebagai konjungsi $\land$ biasa.</p>
  </details>
</details>
