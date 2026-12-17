<h1>Bahasa Alami ke Rumus Predikat</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas penerjemahan kalimat, aturan, definisi matematika, dan paragraf Bahasa Indonesia ke rumus logika predikat orde pertama secara sistematis beserta kunci simbolisasi dan verifikasi terjemahan balik. Fondasi logika proposisional menjadi milik <strong>Buku 02–04</strong>, pengenalan predikat dan kuantor tunggal menjadi milik <strong>Buku 08–09</strong>, hukum penukaran dan negasi kuantor bersarang menjadi milik <strong>Buku 10</strong>, aturan inferensi dan pembuktian formal menjadi milik <strong>Buku 12–13</strong>, sedangkan penelaahan mendalam kekeliruan terjemahan dan penalaran lanjutan menjadi milik <strong>Buku 31</strong>.</p>

<details>
<summary><h2>Bab 1: Alur Sistematis Penerjemahan dan Kunci Simbolisasi</h2></summary>

<p><strong>Catatan:</strong> Membangun prosedur baku mengubah kalimat Bahasa Indonesia sehari-hari menjadi rumus logika predikat orde pertama yang tak ambigu.</p>

  <details>
  <summary><h3>A. Mengidentifikasi objek individu dan konstanta nama</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan nama diri atau objek tunggal dari frasa kategori umum sebelum membuat rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih konstanta huruf kecil yang tepat untuk menandai individu spesifik dalam kalimat bahasa alami.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan nama diri spesifik ('Andi', 'Jakarta', 'angka 7') dengan istilah umum ('mahasiswa', 'kota'); aturan satu konstanta merujuk tepat satu objek; kemungkinan dua konstanta berbeda menunjuk objek yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta individu dilambangkan huruf kecil $a, b, c, \dots$ yang masing-masing menunjuk tepat satu anggota domain $D$ dalam kunci simbolisasi. Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar seluruh frasa benda dalam kalimat. 2) Pisahkan frasa yang menunjuk objek tunggal tetap. 3) Tetapkan huruf kecil unik untuk tiap objek tunggal pada kunci simbolisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Budi membaca buku logika karya Rani' memuat dua nama spesifik: $b$: Budi dan $r$: Rani, sedangkan 'buku logika' adalah kategori umum (predikat). Latihan: Tentukan konstanta individu dari kalimat 'Siti mengirim surat kepada dosen wali di Bandung'. Kunci: $s$: Siti dan $d$: Bandung; frasa 'surat' serta 'dosen wali' menjadi predikat atau variabel terikat karena tidak menyebutkan nama tunggal tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identitas formal antar-konstanta ($a = b$) secara aksiomatis; dibahas di cabang Teori Model dan Aljabar Logika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengambil konsep dasar individu dari <strong>Buku 08</strong> dan menjadi langkah pertama sebelum menandai sifat pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan frasa 'seorang siswa' sebagai konstanta individu $s$ padahal kalimat tidak merujuk satu orang tertentu.</p>

  </details>

  <details>
  <summary><h3>B. Menandai sifat sebagai predikat satu tempat</h3></summary>

  <p><strong>Catatan:</strong> Mengubah kata sifat, nomina kelas, dan verba intransitif menjadi predikat uner.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstraksi sifat objek menjadi predikat beraritas satu beserta definisi kalimat terbukanya.</p>
  <h4>Poin bahasan</h4>
  <p>Pola frasa 'adalah seorang …', 'berwarna …', 'lulus', dan 'bilangan prima'; penulisan celah variabel $x$; larangan menyisipkan kuantor ke dalam definisi predikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat uner $P(x)$ memetakan satu objek $x \in D$ ke nilai benar atau salah tanpa mengikat variabel $x$ dengan kuantor di dalam kunci simbolisasi. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti subjek atau objek dengan penanda $x$. 2) Tulis kalimat terbuka ringkas seperti '$x$ adalah mahasiswa aktif'. 3) Beri simbol huruf kapital yang deskriptif, misalnya $M(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Rina rajin belajar dan tinggal di asrama' menghasilkan kunci predikat $R(x)$: '$x$ rajin belajar' dan $A(x)$: '$x$ tinggal di asrama', sehingga rumusnya $R(r) \land A(r)$. Latihan: Buat kunci predikat uner untuk 'Angka 13 adalah bilangan ganjil dan prima'. Kunci: Dengan $a$: $13$, $G(x)$: '$x$ ganjil', dan $P(x)$: '$x$ prima', rumusnya $G(a) \land P(a)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada predikat beraritas satu; relasi antar-dua atau lebih objek dipelajari pada Subbab 1.C.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan konstanta dari Subbab 1.A dan menyiapkan bahan baku untuk kunci simbolisasi utuh pada Subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis definisi predikat $S(x)$: 'Semua $x$ rajin', yang salah mencampur kuantor ke dalam predikat.</p>

  </details>

  <details>
  <summary><h3>C. Menandai hubungan sebagai predikat dua atau tiga tempat</h3></summary>

  <p><strong>Catatan:</strong> Menangkap struktur relasional seperti 'lebih besar dari', 'mengagumi', dan 'memberi X kepada Y'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan aritas dan urutan argumen yang konsisten untuk predikat biner dan terner.</p>
  <h4>Poin bahasan</h4>
  <p>Pola verba transitif dan ditransitif; sensitivitas urutan argumen ($M(x, y)$ versus $M(y, x)$); kalimat pasif yang membalik urutan pelaku dan penderita.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat beraritas $n$, ditulis $R(x_1, \dots, x_n)$, menyatakan hubungan terurut $n$ objek pada domain $D$; mengubah posisi argumen umumnya mengubah makna. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kata kerja penghubung atau kata perbandingan. 2) Hitung berapa objek yang wajib mengisi celahnya. 3) Tetapkan urutan tetap pada kunci simbolisasi sebelum menerjemahkan kalimat pasif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $K(x, y)$: '$x$ mengagumi $y$', kalimat 'Dina dikagumi oleh Eko' wajib ditulis $K(e, d)$, bukan $K(d, e)$. Latihan: Terjemahkan 'Tari meminjamkan kamus kepada Yoga' dengan kunci $M(x, y, z)$: '$x$ meminjamkan $y$ kepada $z$'. Kunci: Dengan $t$: Tari, $k$: kamus itu, $y$: Yoga, bentuknya $M(t, k, y)$ (atau $\exists z\,(K(z) \land M(t, z, y))$ jika 'kamus' tak spesifik).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat aljabar relasi (refleksif, simetris, transitif) yang menjadi pokok teori himpunan dan relasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.B dan langsung dipakai pada Bab 10 (perbandingan) serta Bab 11 (kepemilikan).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan argumen pada kalimat pasif sehingga subjek gramatikal selalu ditaruh di posisi pertama.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun kunci simbolisasi lengkap dan konsisten</h3></summary>

  <p><strong>Catatan:</strong> Mencegah ambiguitas dengan selalu menuliskan domain, konstanta, dan predikat dalam satu blok rapi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kunci simbolisasi yang cukup ringkas namun mampu menerjemahkan seluruh kalimat dalam satu wacana.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan standar blok kunci: domain $D$, daftar predikat beserta aritas, lalu daftar konstanta; konsistensi makna saat satu predikat dipakai ulang di beberapa kalimat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci simbolisasi $\mathcal{K} = (D, \mathcal{P}, \mathcal{C})$ memasangkan satu domain tak kosong $D$, himpunan predikat $\mathcal{P}$, dan himpunan konstanta $\mathcal{C}$. Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $D$ yang mencakup semua objek yang dibicarakan. 2) Daftarkan setiap predikat dengan variabel $x, y, \dots$. 3) Daftarkan konstanta bila ada nama diri. 4) Pastikan tidak ada satu simbol dipakai untuk dua arti berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Wacana 'Andi menyukai matematika dan semua teman Andi juga menyukai matematika': $D$ = semua orang; $a$: Andi; $M(x)$: '$x$ menyukai matematika'; $T(x, y)$: '$x$ teman $y$'. Latihan: Susun kunci simbolisasi untuk 'Setiap kucing di kota ini memiliki pemilik, dan Momo adalah kucing'. Kunci: $D$ = makhluk hidup di kota ini; $m$: Momo; $K(x)$: '$x$ kucing'; $P(x, y)$: '$x$ pemilik $y$'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengatur penyusunan kunci simbolisasi tingkat penerjemahan, bukan konstruksi model teoretis penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 1.A–1.C menjadi protokol tetap yang wajib dipakai di Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan domain $D$ pada kunci sehingga pembaca tidak tahu apakah $\forall x$ mencakup manusia, benda, atau bilangan.</p>

  </details>

  <details>
  <summary><h3>E. Strategi parafrasa bertahap dari kalimat ke rumus</h3></summary>

  <p><strong>Catatan:</strong> Menjembatani struktur Bahasa Indonesia yang luwes ke kerangka logis kanonik sebelum mengganti kata dengan simbol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan parafrasa kanonik bertahap (kalimat alami → bahasa semi-formal → rumus FOL).</p>
  <h4>Poin bahasan</h4>
  <p>Menempatkan frasa 'untuk setiap $x$' dan 'terdapat $x$ sedemikian sehingga' di depan; menampakkan konektif tersembunyi ('yang', 'tetapi', 'sehingga'); mengganti kata ganti dengan variabel eksplisit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parafrasa semi-formal adalah kalimat Bahasa Indonesia yang sudah memuat variabel eksplisit $x, y$ dan konektif standar ('jika … maka …', 'dan', 'atau', 'bukan') sebelum simbolisasi penuh. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Salin kalimat asli. 2) Parafrasa dengan kata baku 'untuk setiap $x$' / 'ada $x$ sehingga'. 3) Ganti tiap klausa dengan predikat dan konektif logis. 4) Periksa kembali makna dengan menerjemahkan balik (<em>back-translation</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Mahasiswa yang lulus ujian mendapat sertifikat' → 'Untuk setiap $x$, jika $x$ mahasiswa dan $x$ lulus ujian, maka $x$ mendapat sertifikat' → $\forall x\,((M(x) \land L(x)) \to S(x))$. Latihan: Lakukan parafrasa semi-formal lalu simbolisasikan 'Ada bilangan prima yang genap'. Kunci: 'Terdapat $x$ sedemikian sehingga $x$ bilangan prima dan $x$ genap' → $\exists x\,(P(x) \land G(x))$ dengan $D = \mathbb{Z}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur kalimat tunggal dan majemuk dasar; penerjemahan paragraf multi-kalimat dibahas khusus di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur kerja inti bagi seluruh bab terjemahan spesifik (Bab 3–Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti kata satu per satu dari kiri ke kanan tanpa membuat parafrasa kanonik.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi makna melalui terjemahan balik (back-translation)</h3></summary>

  <p><strong>Catatan:</strong> Menguji apakah rumus yang dihasilkan benar-benar setara dengan kalimat sumber dengan membacanya kembali ke bahasa alami.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kesalahan konektif, cakupan kurung, atau arah implikasi lewat pembacaan balik harfiah.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik membaca rumus secara kaku dari luar ke dalam; membandingkan nuansa kalimat hasil baca balik dengan kalimat asli; menguji satu skenario tandingan kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan balik adalah pemetaan dari rumus $\varphi$ kembali ke kalimat bahasa alami yang mengikuti urutan sintaksis $\varphi$ secara ketat untuk menguji kesetaraan makna. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca setiap kuantor dan konektif di $\varphi$ secara harfiah. 2) Cari satu situasi yang membuat kalimat asli benar tetapi $\varphi$ salah (atau sebaliknya). 3) Jika ditemukan selisih, perbaiki cakupan atau konektifnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus $\forall x\,(M(x) \land L(x))$ dibaca balik 'setiap orang adalah mahasiswa dan lulus' — jelas lebih kuat dari maksud 'setiap mahasiswa lulus' ($\forall x\,(M(x) \to L(x))$). Latihan: Lakukan terjemahan balik terhadap $\exists x\,(K(x) \to T(x))$ bila $K(x)$: '$x$ kucing' dan $T(x)$: '$x$ terbang', lalu nilai kelayakannya untuk 'Ada kucing yang terbang'. Kunci: Baca balik: 'ada $x$ sehingga jika $x$ kucing maka $x$ terbang'. Ini salah untuk maksud awal karena sebuah meja membuat anteseden salah sehingga implikasi otomatis benar! Perbaikan: $\exists x\,(K(x) \land T(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi kebenaran formal dalam model hingga lengkap tidak diulang di sini (sudah dibahas di <strong>Buku 09</strong>).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup alur kerja Bab 1 sekaligus menyiapkan mental uji mutu sebelum masuk ke Bab 2 tentang domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai rumus 'sudah tampak benar' hanya karena simbolnya memuat huruf yang cocok dengan kata di kalimat asli.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Memilih dan Menyesuaikan Domain Pembicaraan</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan bagaimana pilihan domain $D$ mengubah panjang rumus, kebutuhan predikat pembatas, dan kesetaraan dua simbolisasi.</p>

  <details>
  <summary><h3>A. Domain bilangan: membedakan ℕ, ℤ, ℚ, dan ℝ</h3></summary>

  <p><strong>Catatan:</strong> Memastikan klaim aritmetika tidak berubah nilai kebenarannya akibat pemilihan semesta bilangan yang terlalu sempit atau luas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih himpunan bilangan yang tepat dan menyesuaikan predikat pembatas saat domain diperluas.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan inklusi $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$; cara memakai domain terbatas langsung ($\forall x \in \mathbb{Z}$) versus predikat pembatas ($\forall x\,(Z(x) \to \dots)$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain bilangan menetapkan himpunan semesta angka yang dapat menggantikan variabel bebas/terikat; pada simbolisasi murni tanpa domain terketik, pembatasan ditulis dengan $\to$ untuk $\forall$ dan $\land$ untuk $\exists$. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca keterangan 'bilangan asli', 'bulat', 'rasional', atau 'real'. 2) Bila domain tunggal dipilih lebih luas (mis. $\mathbb{R}$), tambahkan predikat pembatas ($Z(x)$, $N(x)$) sesuai jenis kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap bilangan bulat memiliki lawan penjumlahan': pada $D = \mathbb{Z}$ ditulis $\forall x\,\exists y\,(x + y = 0)$; pada $D = \mathbb{R}$ ditulis $\forall x\,(Z(x) \to \exists y\,(Z(y) \land x + y = 0))$. Latihan: Ubah kalimat 'Ada bilangan rasional di antara 0 dan 1' ke rumus dengan domain $D = \mathbb{R}$ dan predikat $Q(x)$: '$x$ rasional'. Kunci: $\exists x\,(Q(x) \land 0 \lt x \land x \lt 1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi bilangan real Dedekind atau aksioma Peano; dibahas di cabang Analisis Real dan Fondasi Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pemahaman domain dari <strong>Buku 08</strong> pada konteks penerjemahan kalimat matematika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'ada bilangan asli yang kuadratnya 2' sebagai $\exists x\,(x^2 = 2)$ tanpa membatasi domain ke $\mathbb{N}$ sehingga salah menjadi benar di $\mathbb{R}$.</p>

  </details>

  <details>
  <summary><h3>B. Domain orang, profesi, dan kelompok sosial</h3></summary>

  <p><strong>Catatan:</strong> Menangani kalimat yang mencampur kategori seperti mahasiswa, dosen, warga, dan siswa dalam satu wacana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih domain umum 'semua orang' yang fleksibel dan membedakan kategori melalui predikat.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan domain tunggal $D$ = semua orang dibanding domain sempit 'semua mahasiswa'; penanganan konstanta nama orang yang harus tetap berada dalam $D$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain orang $D$, subkelompok seperti 'mahasiswa' ($M(x)$) atau 'dosen' ($D_s(x)$) dinyatakan sebagai predikat satu tempat agar relasi lintas kelompok mudah dirumuskan. Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan seluruh peran manusia dalam wacana. 2) Tetapkan $D$ = semua orang (atau warga sekolah). 3) Buat satu predikat per peran. 4) Pasangkan peran dengan $\to$ pada $\forall$ dan $\land$ pada $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $D$ = semua orang, 'Setiap dosen membimbing setidaknya satu mahasiswa' menjadi $\forall x\,(D_s(x) \to \exists y\,(M(y) \land B(x, y)))$. Latihan: Terjemahkan 'Beberapa mahasiswa tidak mengenal Budi' dengan $D$ = semua orang, $M(x)$: '$x$ mahasiswa', $K(x, y)$: '$x$ mengenal $y$', $b$: Budi. Kunci: $\exists x\,(M(x) \land \neg K(x, b))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan domain ke logika banyak-urut (<em>many-sorted logic</em>) formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.A dan menjadi landasan langsung bagi Bab 11 (kekerabatan) serta Bab 17 (aturan sekolah).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $D$ = semua mahasiswa padahal kalimat juga menyebut dosen, sehingga variabel tidak dapat merujuk dosen.</p>

  </details>

  <details>
  <summary><h3>C. Domain benda, buku, produk, dan semesta campuran</h3></summary>

  <p><strong>Catatan:</strong> Menghindari benturan kategori ketika satu kalimat berbicara sekaligus tentang manusia dan benda mati.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan dua jenis entitas ke dalam satu domain serba guna dengan predikat pemilah tipe.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh kalimat campuran 'Setiap pelanggan membeli sebuah buku'; bahaya menulis relasi tanpa pemilah tipe; penandaan predikat $O(x)$: '$x$ orang' dan $B(x)$: '$x$ buku'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain campuran $D = D_1 \cup D_2$ memuat seluruh jenis objek yang relevan, dan setiap kuantor dibatasi dengan predikat tipe $T_i(x)$ agar substitusi silang yang tak bermakna tidak menghasilkan klaim palsu. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi seluruh kelas entitas (mis. pembeli dan barang). 2) Ambil $D$ = gabungan semua entitas tersebut. 3) Tambahkan predikat tipe untuk setiap variabel terkuantifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap pelanggan membeli setidaknya satu buku': $D$ = orang dan buku; $\forall x\,(P(x) \to \exists y\,(B(y) \land L(x, y)))$ dengan $L(x, y)$: '$x$ membeli $y$'. Latihan: Terjemahkan 'Ada meja yang terbuat dari kayu jati' dalam domain $D$ = seluruh perabot dan bahan, dengan $M(x)$: '$x$ meja' dan $J(x)$: '$x$ terbuat dari kayu jati'. Kunci: $\exists x\,(M(x) \land J(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem tipe statis pada bahasa pemrograman fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.A–2.B agar pembaca siap menangani soal cerita nyata di Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi predikat tipe $B(y)$ pada $\exists y\,L(x, y)$ sehingga kalimat bisa terpenuhi jika pelanggan membeli kursi, bukan buku.</p>

  </details>

  <details>
  <summary><h3>D. Dampak perubahan domain terhadap nilai kebenaran dan bentuk rumus</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa satu rumus yang sama dapat berganti nilai kebenaran saat semesta pembicaraan diganti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perubahan rumus dan nilai kebenaran ketika domain dipersempit atau diperluas.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh perluasan domain pada klaim universal (makin mudah salah) dan eksistensial (makin mudah benar); kasus domain implisit dalam berita atau aturan kampus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $D_1 \subseteq D_2$, maka $\forall x \in D_2\,P(x) \models \forall x \in D_1\,P(x)$ dan $\exists x \in D_1\,P(x) \models \exists x \in D_2\,P(x)$, namun kebalikannya tidak selalu berlaku. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi apakah kalimat asal menggunakan domain tersirat. 2) Uji satu anggota baru di $D_2 \setminus D_1$. 3) Jika anggota baru merusak $\forall$ atau menjadi saksi $\exists$, catat perubahan nilai kebenarannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus $\forall x\,(x^2 \gt 0)$ bernilai <em>Benar</em> di $D_1 = \mathbb{N}$ (asumsi $\mathbb{N} = \{1, 2, \dots\}$), tetapi berubah menjadi <em>Salah</em> di $D_2 = \mathbb{Z}$ karena contoh penyangkal $x = 0$. Latihan: Bagaimana nilai kebenaran $\exists x\,(x^2 = 5)$ berubah saat domain digeser dari $\mathbb{Q}$ ke $\mathbb{R}$? Kunci: Di $\mathbb{Q}$ bernilai <em>Salah</em> ($\sqrt{5}$ irasional); di $\mathbb{R}$ bernilai <em>Benar</em> (saksi $x = \sqrt{5}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat formal domain kosong (<em>empty domain</em>) tidak diulas mendalam karena logika orde pertama klasik mewajibkan $D \ne \emptyset$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep domain dari <strong>Buku 09</strong> langsung dengan keputusan praktis saat menerjemahkan teks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap terjemahan $\forall x\,P(x)$ tetap benar ketika konteks pembicaraan diam-diam berpindah dari himpunan kecil ke himpunan besar.</p>

  </details>

  <details>
  <summary><h3>E. Menyederhanakan domain sempit versus domain luas</h3></summary>

  <p><strong>Catatan:</strong> Menimbang keterbacaan rumus saat memilih domain spesifik (tanpa predikat pembatas) versus domain umum (dengan predikat pembatas).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satu simbolisasi dari domain sempit ke domain luas dan sebaliknya tanpa mengubah makna.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi bolak-balik $\forall x \in S\,P(x)$ dan $\forall x \in U\,(S(x) \to P(x))$; konversi $\exists x \in S\,P(x)$ dan $\exists x \in U\,(S(x) \land P(x))$; kriteria praktis memilih salah satu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S = \{x \in U \mid S(x)\}$, relokasi domain memenuhi kesetaraan semantis: universal memakai implikasi pembatas, eksistensial memakai konjungsi pembatas. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan himpunan asal $S$ dan superset $U$. 2) Bila berpindah dari $S$ ke $U$, sisipkan $S(x) \to$ setelah $\forall x$ dan $S(x) \land$ setelah $\exists x$. 3) Lakukan kebalikannya saat mempersempit dari $U$ ke $S$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap segitiga sama sisi adalah segitiga sama kaki': pada $D$ = segitiga sama sisi cukup $\forall x\,K(x)$; pada $D$ = semua bangun datar menjadi $\forall x\,(S(x) \to K(x))$. Latihan: Ubah $\exists x \in \mathbb{Z}^+\,(x + 1 = x^2 - 1)$ ke domain $D = \mathbb{R}$ memakai predikat $Z^+(x)$: '$x$ bilangan bulat positif'. Kunci: $\exists x\,(Z^+(x) \land x + 1 = x^2 - 1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kuantor terbatas formal secara semantik himpunan berada di <strong>Buku 09</strong> Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menyiapkan aturan otomatis untuk menerjemahkan 'semua' dan 'ada' pada Bab 3 serta Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai implikasi saat memperluas domain untuk $\exists x$, misalnya $\exists x\,(Z^+(x) \to x + 1 = x^2 - 1)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Menerjemahkan Ungkapan Universal ('Semua', 'Setiap', 'Selalu')</h2></summary>

<p><strong>Catatan:</strong> Memetakan ragam ungkapan keuniversalan dalam Bahasa Indonesia ke struktur kanonik $\forall x\,(A(x) \to B(x))$.</p>

  <details>
  <summary><h3>A. Ragam padanan Bahasa Indonesia untuk kuantor universal</h3></summary>

  <p><strong>Catatan:</strong> Mengenali penanda universal yang tidak selalu berbunyi 'semua' atau 'setiap'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali indikator keuniversalan eksplisit maupun implisit dalam kalimat Bahasa Indonesia.</p>
  <h4>Poin bahasan</h4>
  <p>Kata kunci 'semua', 'setiap', 'tiap-tiap', 'seluruh', 'masing-masing', 'barang siapa', 'apa pun', 'selalu', dan kalimat definisi tanpa penanda kata ('Kucing adalah mamalia').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat universal mengklaim predikat berlaku atas seluruh elemen kelas $A$ dalam domain $D$, ditulis $\forall x\,(A(x) \to B(x))$ bila $D$ lebih luas daripada $A$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari kata penanda kuantitas penuh atau pola subjek generik. 2) Uji apakah satu pengecualian menggugurkan kalimat. 3) Jika ya, gunakan kuantor $\forall$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Barang siapa melanggar aturan dikenai sanksi' = 'Untuk setiap $x$, jika $x$ melanggar aturan maka $x$ dikenai sanksi' → $\forall x\,(L(x) \to S(x))$. Latihan: Identifikasi apakah 'Burung memiliki sayap' (bila dimaksudkan hukum tanpa pengecualian) memerlukan $\forall$ atau $\exists$ dan tulis rumusnya. Kunci: Memerlukan $\forall$: $\forall x\,(B(x) \to S(x))$ dengan $D$ = semua hewan, $B(x)$: '$x$ burung', $S(x)$: '$x$ bersayap'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian eksplisit ('kecuali penguin') ditangani khusus di Bab 7; logika default/non-monoton tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 tentang domain dan langsung menjadi dasar pola kalimat berita di Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata 'selalu' atau 'setiap kali' yang sebenarnya berfungsi sebagai kuantor universal atas waktu atau kejadian.</p>

  </details>

  <details>
  <summary><h3>B. Menerjemahkan kalimat berita umum dan generik</h3></summary>

  <p><strong>Catatan:</strong> Mengolah judul berita, pernyataan kebijakan, dan kalimat pengetahuan umum yang sering menyembunyikan subjek kuantifikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan klausa subjek generik menjadi pasangan anteseden-konsekuen yang akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan subjek spesifik ('Dosen itu ramah') dari subjek generik ('Dosen wajib mengajar'); penanganan kata sandang 'seorang' yang bermakna universal ('Seorang dokter wajib jujur').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'seorang' atau 'sebuah' di posisi subjek pernyataan prinsip/aturan bersifat generik dan diterjemahkan dengan $\forall x$, bukan $\exists x$. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah kalimat dapat didahului 'Setiap' tanpa mengubah makna. 2) Bila ya, pakai $\forall x\,(S(x) \to P(x))$. 3) Bila hanya merujuk minimal satu kasus, pakai $\exists x\,(S(x) \land P(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Seorang peneliti yang teliti selalu mencatat sumber datanya' → $\forall x\,((P(x) \land T(x)) \to C(x))$. Latihan: Tentukan apakah 'Seorang mahasiswa menemukan bug di aplikasi' bersifat universal atau eksistensial, lalu simbolisasikan. Kunci: Eksistensial (kejadian khusus): $\exists x\,(M(x) \land F(x))$ dengan $M(x)$: '$x$ mahasiswa', $F(x)$: '$x$ menemukan bug'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis pragmatik atau implikatur percakapan Grice.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 3.A agar pembaca tidak tertipu oleh kata 'seorang' sebelum masuk ke Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'Seorang atlet butuh istirahat' sebagai $\exists x\,(A(x) \land I(x))$ karena melihat kata 'seorang'.</p>

  </details>

  <details>
  <summary><h3>C. Pola subjek berkondisi: 'Semua A yang B adalah C'</h3></summary>

  <p><strong>Catatan:</strong> Menentukan penempatan atribut penjelas ('yang B') di dalam anteseden implikasi universal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rumus untuk kalimat universal yang memuat klausa relatif pembatas.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $\forall x\,((A(x) \land B(x)) \to C(x))$ dengan $\forall x\,(A(x) \to (B(x) \land C(x)))$; peran kata penghubung 'yang' sebagai pemilah kelas subjek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klausa relatif pembatas 'yang $B$' pada subjek 'Semua $A$ yang $B$ adalah $C$' bergabung dengan $A(x)$ menggunakan konjungsi di sisi anteseden: $\forall x\,((A(x) \land B(x)) \to C(x))$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan subjek lengkap ($A$ yang $B$) dari predikat utama ($C$). 2) Gabungkan syarat subjek dengan $\land$. 3) Hubungkan subjek lengkap ke predikat utama dengan $\to$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Semua bilangan bulat yang habis dibagi 4 pasti genap' → $\forall x\,((Z(x) \land B_4(x)) \to G(x))$. Latihan: Terjemahkan 'Semua peserta yang hadir tepat waktu memperoleh poin tambahan'. Kunci: $\forall x\,((P(x) \land H(x)) \to T(x))$ dengan $P(x)$: '$x$ peserta', $H(x)$: '$x$ hadir tepat waktu', $T(x)$: '$x$ memperoleh poin tambahan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan dua kuantor sekaligus dalam klausa relatif ('semua buku yang dibaca oleh seseorang') dibahas di Bab 9 dan <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan Subbab 3.D mengenai pengecekan kekeliruan implikasi universal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh sifat 'hadir tepat waktu' di sisi konsekuen sehingga mengklaim semua peserta hadir tepat waktu.</p>

  </details>

  <details>
  <summary><h3>D. Menguji kekuatan implikasi universal versus konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Mencegah salah satu kesalahan paling sering: menerjemahkan 'Semua A adalah B' menjadi $\forall x\,(A(x) \land B(x))$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara semantis mengapa $\forall x\,(A(x) \land B(x))$ terlalu kuat dibandingkan maksud kalimat alami.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan nilai kebenaran pada satu objek di luar $A$; uji tabel kebenaran implikasi versus konjungsi pada objek bukan-$A$; strategi cepat memilih $\to$ untuk $\forall$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk objek $c \in D$ dengan $A(c)$ bernilai <em>Salah</em>, $A(c) \to B(c)$ tetap <em>Benar</em> (<em>vacuous truth</em>), sedangkan $A(c) \land B(c)$ bernilai <em>Salah</em>. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih satu anggota domain $c$ yang tidak termasuk $A$. 2) Periksa apakah kalimat asal melarang $c$ ada. 3) Bila $c$ boleh ada, wajib gunakan $\to$, bukan $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D$ = semua hewan, 'Semua kucing bertaring' menjadi $\forall x\,(K(x) \to T(x))$. Jika ditulis $\forall x\,(K(x) \land T(x))$, berarti ayam pun diklaim sebagai kucing! Latihan: Uji kalimat 'Semua persegi adalah persegi panjang' dengan objek $c$ = segitiga pada rumus $\forall x\,(P(x) \land R(x))$ vs $\forall x\,(P(x) \to R(x))$. Kunci: Pada $c$ = segitiga, $P(c)$ salah; $\forall x\,(P(x) \land R(x))$ langsung salah (tidak sesuai), sedangkan $P(c) \to R(c)$ bernilai benar sehingga $\forall x\,(P(x) \to R(x))$ tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori kebenaran hampa (<em>vacuous truth</em>) murni dibahas di <strong>Buku 09</strong> Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.C dan berpasangan simetris dengan uji konjungsi pada Subbab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\forall x\,(A(x) \land B(x))$ berarti 'semua $A$ memiliki sifat $B$'.</p>

  </details>

  <details>
  <summary><h3>E. Menulis ulang variasi 'Setiap A bukan B' dan universal bersyarat ganda</h3></summary>

  <p><strong>Catatan:</strong> Menangani kalimat universal yang memuat negasi di predikat atau dua klausa predikat sekaligus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memformalkan kalimat berbentuk 'Semua A adalah bukan B' serta 'Semua A adalah B dan C' secara presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan 'Semua $A$ tidak $B$' ($\forall x\,(A(x) \to \neg B(x))$) dengan 'Tidak semua $A$ adalah $B$' ($\neg \forall x\,(A(x) \to B(x))$); distribusi konsekuen $\forall x\,(A(x) \to (B(x) \land C(x)))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat universal dengan predikat negatif memiliki bentuk kanonik $\forall x\,(A(x) \to \neg B(x))$, setara dengan pernyataan 'tidak ada $A$ yang $B$' ($\neg \exists x\,(A(x) \land B(x))$). Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan letak kata 'tidak/bukan' (sebelum 'semua' atau di predikat). 2) Letakkan $\neg$ tepat di depan predikat $B(x)$ bila maknanya berlaku untuk setiap $A$. 3) Kurung seluruh konsekuen majemuk dengan rapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap bilangan prima yang lebih besar dari 2 bukanlah bilangan genap' → $\forall x\,((P(x) \land x \gt 2) \to \neg G(x))$. Latihan: Terjemahkan 'Semua berkas yang rusak tidak diunggah dan segera dihapus'. Kunci: $\forall x\,((B(x) \land R(x)) \to (\neg U(x) \land H(x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerjemahan menyeluruh 'Tidak ada A yang B' dan bentuk-bentuk negasi dibahas lengkap di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus dari Bab 3 menuju Bab 4 (eksistensial) dan Bab 5 (penyangkalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\neg \forall x\,(A(x) \to B(x))$ padahal maksud kalimat adalah 'semua $A$ bukan $B$'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Menerjemahkan Ungkapan Eksistensial ('Ada', 'Beberapa', 'Setidaknya Satu')</h2></summary>

<p><strong>Catatan:</strong> Memetakan ragam penanda keberadaan dalam Bahasa Indonesia ke struktur kanonik $\exists x\,(A(x) \land B(x))$.</p>

  <details>
  <summary><h3>A. Ragam padanan Bahasa Indonesia untuk kuantor eksistensial</h3></summary>

  <p><strong>Catatan:</strong> Mengenali ekspresi keberadaan selain kata 'ada' dan meluruskan makna 'beberapa' dalam logika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kata 'ada', 'beberapa', 'sebagian', 'terdapat', 'paling sedikit satu', dan 'banyak' ke kuantor $\exists$.</p>
  <h4>Poin bahasan</h4>
  <p>Arti teknis 'beberapa' = minimal satu ($\ge 1$); perbedaan makna logika dengan nuansa percakapan sehari-hari ('paling tidak dua' atau 'tidak semua'); kata kunci 'banyak' dan 'sedikit' yang dalam FOL klasik umumnya disederhanakan menjadi $\exists$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantor eksistensial $\exists x\,(A(x) \land B(x))$ bernilai benar apabila terdapat setidaknya satu anggota $c \in D$ yang sekaligus memenuhi $A(c)$ dan $B(c)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari penanda keberadaan parsial. 2) Catat apakah teks membatasi 'tepat satu' atau 'minimal satu'. 3) Bila minimal satu, gunakan $\exists x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Terdapat beberapa kota di pulau ini yang memiliki bandara' → $\exists x\,(K(x) \land B(x))$. Latihan: Simbolisasikan 'Sebagian pengunjung museum mengambil foto'. Kunci: $\exists x\,(P(x) \land F(x))$ dengan $P(x)$: '$x$ pengunjung museum', $F(x)$: '$x$ mengambil foto'.</p>
  <h4>Batas Cakupan</h4>
  <p>Nuansa 'sebagian tidak sama dengan semua' sebagai implikatur percakapan tidak dimasukkan ke dalam FOL baku kecuali dinyatakan eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan dual bagi Subbab 3.A dalam membangun pola terjemahan kuantor dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan klausa 'dan ada yang tidak' padahal kalimat hanya mengatakan 'beberapa $A$ adalah $B$'.</p>

  </details>

  <details>
  <summary><h3>B. Menerjemahkan kalimat berita kejadian dan temuan kasus</h3></summary>

  <p><strong>Catatan:</strong> Menangani kalimat fakta empiris yang melaporkan keberadaan objek tanpa menyebut nama spesifiknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan laporan kejadian eksistensial dari pernyataan aturan universal dalam teks berita.</p>
  <h4>Poin bahasan</h4>
  <p>Pola kalimat berita 'Seorang penumpang tertinggal', 'Ditemukan dua kesalahan', 'Ada warga yang melapor'; konversi pasif ke aktif agar struktur predikat jelas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat berita yang melaporkan keberadaan satu atau lebih kasus tak bernama diformalkan dengan $\exists x\,(K(x) \land T(x))$, di mana $K(x)$ adalah kelas pelaku dan $T(x)$ adalah peristiwa. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah kalimat pasif atau inversi ('Ditemukan $A$ yang $B$') menjadi 'Ada $x$ yang merupakan $A$ dan $B$'. 2) Nyatakan dengan $\exists x\,(A(x) \land B(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ditemukan satu paket yang alamatnya tidak lengkap' → $\exists x\,(P(x) \land \neg L(x))$. Latihan: Terjemahkan 'Seorang atlet memecahkan rekor lari' dengan $A(x)$: '$x$ atlet' dan $R(x)$: '$x$ memecahkan rekor lari'. Kunci: $\exists x\,(A(x) \land R(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kardinalitas pasti seperti 'ditemukan tepat tiga paket' diulas khusus pada Subbab 4.E dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Subbab 3.B untuk membedakan 'seorang' generik dan 'seorang' eksistensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kata 'seorang' pada laporan kejadian menjadi $\forall x$.</p>

  </details>

  <details>
  <summary><h3>C. Pola 'Ada A yang B dan C' serta 'Ada A yang bukan B'</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh atribut yang melekat pada saksi yang sama berada di dalam satu cakupan $\exists x$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan beberapa sifat ke satu variabel terikat eksistensial tanpa memecahnya secara keliru.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan $\exists x\,(A(x) \land B(x) \land C(x))$ (satu saksi bersama) dengan $(\exists x\,(A(x) \land B(x))) \land (\exists x\,(A(x) \land C(x)))$ (saksi boleh berbeda); penempatan negasi pada 'Ada $A$ yang bukan $B$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klausa 'Ada $A$ yang $B$ dan $C$' mewajibkan satu saksi $x$ yang sama memenuhi ketiganya: $\exists x\,(A(x) \land B(x) \land C(x))$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah sifat $B$ dan $C$ dimiliki oleh objek yang sama. 2) Bila ya, gabungkan ketiganya dengan $\land$ di dalam satu $\exists x$. 3) Untuk 'bukan $B$', taruh $\neg$ tepat sebelum $B(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada buku di rak yang tipis dan berbahasa Inggris' → $\exists x\,(B(x) \land T(x) \land I(x))$. Latihan: Terjemahkan 'Beberapa siswa tidak membawa kartu pelajar'. Kunci: $\exists x\,(S(x) \land \neg K(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Alasan semantis mengapa $\exists$ tidak terdistribusi atas $\land$ telah dibahas di <strong>Buku 09</strong> Bab 3.F.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan pola Subbab 4.B ke struktur predikat majemuk yang akan diperluas di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah $\exists x\,(A(x) \land B(x) \land C(x))$ menjadi dua kuantor terpisah sehingga saksi boleh berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Menguji mengapa 'Ada A yang B' memakai konjungsi, bukan implikasi</h3></summary>

  <p><strong>Catatan:</strong> Menutup celah kesalahan klasik: menulis $\exists x\,(A(x) \to B(x))$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan dengan contoh tandingan mengapa $\exists x\,(A(x) \to B(x))$ terlalu lemah untuk kalimat eksistensial.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat implikasi $P \to Q$ bernilai benar saat $P$ salah; efek satu objek bukan-$A$ pada kalimat $\exists x\,(A(x) \to B(x))$; aturan praktis pasangan ($\forall, \to$) dan ($\exists, \land$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat satu objek $c \in D$ yang bukan $A$, maka $A(c) \to B(c)$ bernilai <em>Benar</em> walaupun tidak ada satu pun $A$ yang memenuhi $B$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil domain $D$ yang memuat minimal satu objek bukan-$A$. 2) Evaluasi $\exists x\,(A(x) \to B(x))$ pada objek itu. 3) Karena otomatis benar tanpa saksi $A$, ganti $\to$ dengan $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D$ = semua makhluk, 'Ada ikan yang bisa berbicara' jika ditulis $\exists x\,(I(x) \to B(x))$ menjadi <em>Benar</em> hanya karena ada seekor kucing (bukan ikan)! Latihan: Jelaskan mengapa $\exists x\,(P(x) \to G(x))$ pada $D = \mathbb{Z}$ tidak tepat untuk 'Ada bilangan prima genap'. Kunci: Angka $x = 4$ bukan prima ($P(4)$ salah), sehingga $P(4) \to G(4)$ otomatis benar; rumus yang tepat adalah $\exists x\,(P(x) \land G(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti kesetaraan formal $\exists x\,(A(x) \to B(x)) \equiv \forall x\,A(x) \to \exists x\,B(x)$ dibahas di cabang Teori Pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan simetris dari Subbab 3.D dan kunci penting sebelum mempelajari Bab 15 (diagnosis kesalahan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\exists x\,(A(x) \to B(x))$ karena melihat pola kalimat bersyarat semu seperti 'Ada orang yang jika lapar marah' tanpa mengecek syarat $A(x)$.</p>

  </details>

  <details>
  <summary><h3>E. Membedakan 'minimal satu', 'minimal dua', dan 'tepat satu'</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan ekspresi eksistensial berkardinalitas kecil menggunakan simbol ketidaksamaan $x \ne y$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'setidaknya dua' dan 'tepat satu' dengan syarat pembedaan variabel yang eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa $\exists x\,\exists y\,(P(x) \land P(y))$ belum menjamin dua objek berbeda; cara menyisipkan $x \ne y$; bentuk baku 'tepat satu' dengan $\exists! x$ dan uraian $\forall y$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>'Minimal dua $P$': $\exists x\,\exists y\,(P(x) \land P(y) \land x \ne y)$; 'Tepat satu $P$': $\exists x\,(P(x) \land \forall y\,(P(y) \to y = x))$, disingkat $\exists! x\,P(x)$. Sumber: Magnus dkk. (2025), Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk 'minimal dua', sebutkan dua variabel $x, y$ dan wajibkan $x \ne y$. 2) Untuk 'tepat satu', gabungkan syarat eksistensi ($P(x)$) dan syarat ketunggalan ($\forall y\,(P(y) \to y = x)$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada setidaknya dua bilangan bulat yang kuadratnya 9' → $\exists x\,\exists y\,(x^2 = 9 \land y^2 = 9 \land x \ne y)$ (saksi $x = 3, y = -3$). Latihan: Terjemahkan 'Tepat satu siswa menjadi ketua kelas' dengan $K(x)$: '$x$ siswa yang menjadi ketua kelas'. Kunci: $\exists x\,(K(x) \land \forall y\,(K(y) \to y = x))$, atau singkat $\exists! x\,K(x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan $\exists!$ secara mendalam pada domain bilangan telah dibahas di <strong>Buku 09</strong> Bab 3.D; di sini berfokus pada penerjemahan frasa kuantitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 6 ('hanya') dan Bab 10 (superlatif 'paling besar') yang sering memakai identitas $x = y$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $x \ne y$ saat menerjemahkan 'minimal dua', sehingga satu saksi yang sama dipakai dua kali.</p>

  </details>

  <details>
  <summary><h3>F. Mengenali ambiguitas 'ada' yang tercampur dengan kalimat definisi</h3></summary>

  <p><strong>Catatan:</strong> Memilah kalimat yang mengandung kata 'ada' sebagai penanda keberadaan sejati versus ungkapan idiomatik umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan kata 'ada' benar-benar diterjemahkan sebagai $\exists$ dan kapan perlu diparafrasa dulu.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan 'Ada bilangan genap yang prima' ($\exists$) dengan 'Bila ada kesalahan, laporkan' ($\forall$ tersembunyi atas kejadian); contoh 'Tak ada asap tanpa api'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat bersyarat berbentuk 'Jika ada $x$ yang $P(x)$, maka $Q$' diterjemahkan secara kanonik menjadi $\forall x\,(P(x) \to Q)$, bukan $\exists x\,(P(x) \to Q)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah klausa 'ada $x$' terletak di dalam anteseden 'jika … maka …'. 2) Jika ya, parafrasakan menjadi 'Untuk setiap $x$, jika $x$ … maka …'. 3) Terjemahkan memakai $\forall x\,(P(x) \to \dots)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika ada siswa yang terlambat, maka ia dicatat' → $\forall x\,((S(x) \land T(x)) \to C(x))$, bukan $\exists x\,((S(x) \land T(x)) \to C(x))$. Latihan: Terjemahkan 'Apabila ada buku yang hilang, perpustakaan menggantinya' dengan $B(x)$: '$x$ buku', $H(x)$: '$x$ hilang', $G(x)$: '$x$ diganti perpustakaan'. Kunci: $\forall x\,((B(x) \land H(x)) \to G(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah semantis <em>donkey anaphora</em> tingkat lanjut dalam linguistik formal di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sekaligus menjadi pengantar ideal untuk Bab 5 (penyangkalan) dan Bab 8 (syarat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kata 'ada' di dalam klausa 'jika ada …' secara mentah menjadi $\exists$ sehingga makna aturan berubah total.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Menerjemahkan Kalimat Penyangkalan ('Tidak Ada', 'Bukan Semua', 'Tiada')</h2></summary>

<p><strong>Catatan:</strong> Menguasai dua pasangan negasi utama dalam Bahasa Indonesia agar letak simbol $\neg$ tidak pernah tertukar.</p>

  <details>
  <summary><h3>A. Pola 'Tidak ada A yang B' dalam dua bentuk ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Memahami bahwa kalimat 'Tidak ada' dapat ditulis dengan $\neg \exists$ maupun $\forall \neg$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'Tidak ada A yang B' secara tepat ke dua rumus yang setara logis.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan kata 'tidak ada', 'tiada', 'tak satu pun', 'nihil'; kesetaraan $\neg \exists x\,(A(x) \land B(x)) \equiv \forall x\,(A(x) \to \neg B(x))$; alasan keduanya menghasilkan nilai kebenaran sama pada seluruh model.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>'Tidak ada $A$ yang $B$' berarti tidak ditemukan satu pun anggota domain yang memenuhi $A$ dan $B$ sekaligus: $\neg \exists x\,(A(x) \land B(x)) \equiv \forall x\,(A(x) \to \neg B(x))$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis bentuk paling dekat ke bacaan harfiah: $\neg \exists x\,(A(x) \land B(x))$. 2) Jika diperlukan bentuk universal, tarik $\neg$ ke dalam: $\forall x\,\neg(A(x) \land B(x)) \equiv \forall x\,(A(x) \to \neg B(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada bilangan ganjil yang habis dibagi 2': $\neg \exists x\,(G(x) \land B_2(x))$ atau $\forall x\,(G(x) \to \neg B_2(x))$ pada $D = \mathbb{Z}$. Latihan: Tuliskan dua bentuk ekuivalen untuk 'Tak satu pun siswa yang absen hari ini'. Kunci: $\neg \exists x\,(S(x) \land A(x))$ dan $\forall x\,(S(x) \to \neg A(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan hukum negasi multi-kuantor bersarang berada di <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan pola Bab 3 dan Bab 4 dengan menambahkan operator negasi di luar maupun di dalam kuantor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\neg \exists x\,(A(x) \to B(x))$ atau $\forall x\,(\neg A(x) \land \neg B(x))$.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan 'Tidak semua A adalah B' dari 'Tidak ada A yang B'</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan dua kalimat negatif yang terdengar mirip namun memiliki kekuatan logis jauh berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus yang tepat antara $\neg \forall$ dan $\neg \exists$ saat menerjemahkan kalimat sangkalan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan makna 'bukan semua' (= ada yang tidak) dengan 'tidak satu pun' (= semua tidak); tabel perbandingan keempat kalimat kategoris (A, E, I, O) dalam bentuk FOL.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>'Tidak semua $A$ adalah $B$' ditulis $\neg \forall x\,(A(x) \to B(x)) \equiv \exists x\,(A(x) \land \neg B(x))$, sedangkan 'Tidak ada $A$ yang $B$' ditulis $\neg \exists x\,(A(x) \land B(x))$. Sumber: Hammack (2018), Bab 2.8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah satu contoh positif $A$ yang juga $B$ masih diperbolehkan. 2) Bila masih boleh (hanya membantah 'semua'), pakai $\neg \forall$. 3) Bila melarang seluruh kasus, pakai $\neg \exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak semua buah berwarna merah' bernilai benar meski ada apel merah, sehingga rumusnya $\exists x\,(B(x) \land \neg M(x))$ (atau $\neg \forall x\,(B(x) \to M(x))$). Latihan: Terjemahkan 'Tidak semua peserta lulus tahap wawancara' ke dua bentuk yang setara. Kunci: $\neg \forall x\,(P(x) \to L(x))$ dan $\exists x\,(P(x) \land \neg L(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan bujur sangkar oposisi Aristotelian secara historis berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas pembedaan cakupan negasi sebelum masuk ke negasi gabungan di Subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'Semua siswa tidak lulus' dan 'Tidak semua siswa lulus' memiliki arti yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Negasi ganda tersirat dalam kalimat Bahasa Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Menangani kalimat seperti 'Tidak benar bahwa tidak ada yang hadir' atau 'Tidak seorang pun yang tidak setuju'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurai dua negasi berurutan secara berlapis tanpa kehilangan tanda kurung.</p>
  <h4>Poin bahasan</h4>
  <p>Penulisan harfiah dari luar ke dalam; penyederhanaan dengan hukum negasi ganda ($\neg \neg P \equiv P$) dan De Morgan kuantor; makna praktis kalimat litotes.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat 'Tidak ada $A$ yang tidak $B$' diterjemahkan sebagai $\neg \exists x\,(A(x) \land \neg B(x))$, yang setara logis dengan $\forall x\,(A(x) \to B(x))$. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun rumus lapis demi lapis mengikuti posisi kata 'tidak' dari kiri ke kanan. 2) Sederhanakan langkah demi langkah dengan menggeser $\neg$ melewati kuantor. 3) Cek kesesuaian arti dengan terjemahan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada dokter yang tidak lulus ujian profesi' → $\neg \exists x\,(D(x) \land \neg L(x)) \equiv \forall x\,(D(x) \to L(x))$ (semua dokter lulus). Latihan: Sederhanakan makna logis dari 'Tidak benar bahwa tak seorang pun hadir'. Kunci: $\neg(\neg \exists x\,H(x)) \equiv \exists x\,H(x)$ (ada setidaknya satu orang hadir).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai logika klasik (eliminasi negasi ganda sah); logika intuisionistik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 5.A–5.B dan melatih kelincahan manipulasi $\neg$ sebelum Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus dua kata 'tidak' secara sembarangan tanpa memeriksa apakah di antaranya ada kuantor yang berubah.</p>

  </details>

  <details>
  <summary><h3>D. Menyangkali klausa 'tidak pernah', 'mustahil', dan 'tanpa'</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan kata negatif non-standar yang menyembunyikan gabungan negasi dan kuantor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah ungkapan 'tanpa', 'gagal', 'mustahil', dan 'tidak pernah' menjadi struktur FOL eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Pola 'tanpa' sebagai negasi predikat ($\neg$) dalam konjungsi atau implikasi; pola 'tidak pernah' sebagai $\forall t\,\neg$ atau $\neg \exists t$; kata 'tiada $A$ yang $B$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Preposisi 'tanpa $B$' pada subjek $A$ memetakan negasi $\neg B(x)$: 'Tidak ada $A$ tanpa $B$' berarti $\neg \exists x\,(A(x) \land \neg B(x)) \equiv \forall x\,(A(x) \to B(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Parafrasa kata 'tanpa $B$' menjadi 'yang tidak memiliki $B$'. 2) Parafrasa 'tidak pernah' menjadi 'tidak ada waktu $t$ saat …'. 3) Bangun rumus sesuai pola Subbab 5.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada kesuksesan tanpa usaha' → $\neg \exists x\,(K(x) \land \neg U(x)) \equiv \forall x\,(K(x) \to U(x))$. Latihan: Terjemahkan 'Siswa masuk ujian tanpa membawa kalkulator' (merujuk satu siswa tertentu $a$: siswa itu). Kunci: $S(a) \land U(a) \land \neg B(a)$ (atau bila dimaksudkan ada siswa: $\exists x\,(S(x) \land U(x) \land \neg B(x))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Variabel waktu $t$ lebih rinci pada 'tidak pernah' dan 'selalu' akan dikupas khusus di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 5 ke Bab 6 ('hanya') dan Bab 7 ('kecuali') yang sama-sama sarat implikasi tersembunyi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan $\neg$ di luar seluruh kalimat ketika 'tanpa' hanya menyangkali satu predikat.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan uji diagnostik empat kalimat negatif dasar</h3></summary>

  <p><strong>Catatan:</strong> Memberikan daftar periksa cepat untuk membedakan 'tidak ada', 'tidak semua', 'semua tidak', dan 'beberapa tidak'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keempat pola kalimat negatif ke notasi FOL dan menguji contoh penyangkal tiap bentuk.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks 4-baris perbandingan sintaksis, bentuk ekuivalen, syarat benar, dan satu situasi pemisah antar-bentuk; latihan cepat memetakan kalimat harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pola dasar: (1) Semua $A$ tidak $B$ $\equiv$ Tidak ada $A$ yang $B$: $\forall x\,(A(x) \to \neg B(x))$; (2) Tidak semua $A$ adalah $B$ $\equiv$ Beberapa $A$ tidak $B$: $\exists x\,(A(x) \land \neg B(x))$. Sumber: Hammack (2018), Bab 2.8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari kata 'semua' atau 'ada'. 2) Periksa posisi 'tidak' (sebelum atau sesudah kuantor). 3) Pilih baris matriks yang cocok lalu lakukan terjemahan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada himpunan $D = \{1, 2, 3, 4\}$ dengan $G(x)$: '$x$ genap' dan $P(x)$: '$x$ prima': 'Tidak semua genap adalah prima' ($\exists x\,(G(x) \land \neg P(x))$) benar (saksi $4$), sedangkan 'Tidak ada genap yang prima' salah (saksi $2$). Latihan: Klasifikasikan kalimat 'Tak satu pun bilangan prima lebih besar dari 2 yang genap' dan tulis rumusnya. Kunci: Tipe (1) 'Tidak ada $A$ yang $B$': $\neg \exists x\,(P(x) \land x \gt 2 \land G(x))$ (setara $\forall x\,((P(x) \land x \gt 2) \to \neg G(x))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Negasi untuk kalimat berkuantor ganda/bersarang dipelajari secara terpisah di <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan tabel mental kokoh sebelum menghadapi jebakan arah implikasi pada Bab 6 ('hanya').</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'Tidak ada $A$ yang $B$' selalu benar ketika domain berisi banyak objek bukan-$A$ (itu benar hanya bila tidak ada irisan $A \cap B$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Menerjemahkan Pembatasan Cakupan ('Hanya', 'Saja', 'Cuma')</h2></summary>

<p><strong>Catatan:</strong> Menghindari jebakan terbesar penerjemahan: arah implikasi pada kalimat 'Hanya A yang B' yang berkebalikan dari 'Semua A adalah B'.</p>

  <details>
  <summary><h3>A. Membalik arah implikasi pada 'Hanya A yang B'</h3></summary>

  <p><strong>Catatan:</strong> Memahami bahwa 'Hanya A yang B' menempatkan $B(x)$ sebagai anteseden dan $A(x)$ sebagai konsekuen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'Hanya A yang B' ke $\forall x\,(B(x) \to A(x))$ tanpa terbalik.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa 'Hanya warga negara yang boleh memilih' bukan berarti semua warga negara boleh memilih (mis. anak-anak); kesetaraan dengan 'Tidak ada bukan-$A$ yang $B$' ($\neg \exists x\,(\neg A(x) \land B(x))$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat 'Hanya $A$ yang $B$' diterjemahkan menjadi $\forall x\,(B(x) \to A(x))$, yang setara logis dengan $\neg \exists x\,(\neg A(x) \land B(x))$. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi kelas pembatas ($A$) setelah kata 'hanya'. 2) Identifikasi sifat yang dibatasi ($B$). 3) Taruh $B(x)$ di kiri panah dan $A(x)$ di kanan panah: $\forall x\,(B(x) \to A(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya pemilik tiket yang boleh masuk' → $\forall x\,(M(x) \to T(x))$ (jika seseorang masuk, maka ia pasti punya tiket; pemilik tiket belum tentu sudah masuk). Latihan: Terjemahkan 'Hanya anggota perpustakaan yang dapat meminjam buku'. Kunci: $\forall x\,(P(x) \to A(x))$ dengan $P(x)$: '$x$ dapat meminjam buku', $A(x)$: '$x$ anggota perpustakaan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan implikasi 'hanya jika' pada logika proposisional tanpa kuantor sudah dibahas di <strong>Buku 02</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai teknik parafrasa Subbab 1.E dan kesetaraan negasi Bab 5 untuk mengunci arah implikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,(A(x) \to B(x))$ untuk 'Hanya $A$ yang $B$' sehingga membalik syarat perlu menjadi syarat cukup.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus: 'Hanya siswa kelas sepuluh yang ikut kemah'</h3></summary>

  <p><strong>Catatan:</strong> Membedah satu contoh sekolah secara tuntas dengan tiga skenario uji untuk membuktikan ketepatan arah panah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji suatu rumus 'hanya' terhadap situasi orang di luar kelas, di dalam kelas yang ikut, dan di dalam kelas yang tidak ikut.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis 4 kasus anggota domain (kelas 10 ikut, kelas 10 tidak ikut, kelas 11 ikut, kelas 11 tidak ikut); mengapa kasus 'kelas 10 tidak ikut' tetap sah menurut aturan 'hanya'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $K_{10}(x)$: '$x$ siswa kelas sepuluh' dan $I(x)$: '$x$ ikut kemah', kalimat 'Hanya siswa kelas sepuluh yang ikut kemah' bernilai benar iff tidak ada siswa dengan $\neg K_{10}(x) \land I(x)$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun rumus $\forall x\,(I(x) \to K_{10}(x))$. 2) Cek keempat kombinasi nilai kebenaran $(K_{10}, I)$. 3) Pastikan satu-satunya pelanggaran aturan adalah siswa kelas lain yang ikut kemah ($K_{10}$ salah, $I$ benar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Andi kelas 10 dan tidak ikut kemah, $I(a) \to K_{10}(a)$ menjadi $F \to T = T$ (tidak melanggar). Jika Bela kelas 11 dan ikut kemah, $I(b) \to K_{10}(b)$ menjadi $T \to F = F$ (melanggar). Latihan: Dengan aturan yang sama, tentukan apakah Cici (kelas 11, tidak ikut kemah) melanggar rumus $\forall x\,(I(x) \to K_{10}(x))$. Kunci: Tidak melanggar; $I(c) \to K_{10}(c)$ bernilai $F \to F = T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi tabel kebenaran multi-variabel penuh di luar empat kombinasi evaluasi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Subbab 6.A ke konteks konkret dan menjadi persiapan awal untuk Bab 17 (aturan sekolah).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak rumus benar karena mengira kalimat 'hanya' mewajibkan semua siswa kelas sepuluh ikut kemah.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan 'Hanya A yang B' dengan 'A hanya B'</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan betapa pergeseran posisi kata 'hanya' dalam kalimat membalik posisi anteseden dan konsekuen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kedua letak kata 'hanya' secara akurat sesuai fokus pembatasannya.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan 'Hanya anggota yang membayar' ($\forall x\,(B(x) \to A(x))$) versus 'Anggota hanya membayar' ($\forall x\,(A(x) \to B(x))$); aturan praktis mencari frasa tepat di sebelah kanan kata 'hanya'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada 'Hanya $A$ yang $B$', kata 'hanya' membatasi subjek ($B(x) \to A(x)$); pada '$A$ hanya $B$', kata 'hanya' membatasi predikat ($A(x) \to B(x)$). Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Garis bawahi frasa tepat sesudah kata 'hanya' (itu selalu menjadi konsekuen). 2) Jadikan sisa klausa sebagai anteseden. 3) Bungkus keduanya dengan $\forall x\,(\dots \to \dots)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya dosen yang mengakses portal' → $\forall x\,(K(x) \to D(x))$; 'Dosen hanya mengakses portal' (bila $L(x)$: 'melakukan aksi di luar portal') → $\forall x\,(D(x) \to \neg L(x))$. Latihan: Terjemahkan 'Hanya peserta terdaftar yang mendapat modul' dengan $T(x)$: '$x$ peserta terdaftar' dan $M(x)$: '$x$ mendapat modul'. Kunci: $\forall x\,(M(x) \to T(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis fokus prosodi/intonasi lisan bahasa Indonesia di luar cakupan teks logika tertulis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperhalus kepekaan posisi kata 'hanya' dari Subbab 6.A sebelum masuk ke kombinasi 'saja' di Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap letak kata 'hanya' tidak berpengaruh terhadap struktur logis kalimat.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan 'Hanya A saja', 'Cuma', dan implikasi dua arah 'Semua dan hanya A'</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan kata 'hanya' dengan penanda 'semua' ketika teks memuat syarat perlu sekaligus cukup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'cuma', 'semata-mata', dan 'semua dan hanya A yang B' menjadi bikondisional terkuantifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Sinonim 'hanya' ('cuma', 'melulu', 'khusus untuk'); makna gabungan 'Semua dan hanya $A$ yang $B$' sebagai $\forall x\,(A(x) \leftrightarrow B(x))$; perbedaan klaim satu arah dan dua arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi 'Semua dan hanya $A$ yang $B$' merupakan konjungsi $\forall x\,(A(x) \to B(x)) \land \forall x\,(B(x) \to A(x))$, ekuivalen dengan $\forall x\,(A(x) \leftrightarrow B(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji arah 'semua $A$ adalah $B$' ($A \to B$). 2) Uji arah 'hanya $A$ yang $B$' ($B \to A$). 3) Jika kedua arah berlaku, satukan menjadi $\forall x\,(A(x) \leftrightarrow B(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Cuma bilangan bulat genap yang habis dibagi 2, dan setiap bilangan bulat genap habis dibagi 2' → $\forall x\,(G(x) \leftrightarrow B_2(x))$ pada $D = \mathbb{Z}$. Latihan: Terjemahkan 'Semua dan hanya anggota aktif yang berhak memilih'. Kunci: $\forall x\,(A(x) \leftrightarrow M(x))$ dengan $A(x)$: '$x$ anggota aktif', $M(x)$: '$x$ berhak memilih'.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mendalam 'jika dan hanya jika' sebagai kalimat definisi matematis berada di Bab 8 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3 ('semua') dan Bab 6 ('hanya') menuju Bab 8 (syarat ganda).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\leftrightarrow$ untuk kalimat 'Hanya $A$ yang $B$' biasa padahal arah $A \to B$ tidak dijanjikan.</p>

  </details>

  <details>
  <summary><h3>E. Menyisipkan 'hanya' pada satu individu: 'Hanya Andi yang lulus'</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana pembatasan ke satu nama diri menggunakan simbol kesamaan ($x = a$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'Hanya $a$ yang $P$' dengan menyertakan identitas $x = a$ serta pilihan apakah $P(a)$ ikut diklaim.</p>
  <h4>Poin bahasan</h4>
  <p>Makna ketat $\forall x\,(P(x) \to x = a)$ (hanya Andi yang mungkin lulus, tanpa menjamin Andi lulus) versus makna kuat $P(a) \land \forall x\,(P(x) \to x = a)$ (Andi lulus dan tak ada selain dia).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim 'Hanya $a$ yang $P$' (dalam arti kuat, tepat $a$ yang memenuhi $P$) ditulis $P(a) \land \forall x\,(P(x) \to x = a)$, sedangkan arti lemahnya $\forall x\,(P(x) \to x = a)$. Sumber: Magnus dkk. (2025), Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan konstanta $a$. 2) Tulis syarat pembatas $\forall x\,(P(x) \to x = a)$. 3) Bila konteks menegaskan $a$ benar-benar melakukan $P$, konjungskan $P(a)$ di depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya Sinta yang berhasil memecahkan teka-teki itu' (arti kuat) → $P(s) \land \forall x\,(P(x) \to x = s)$. Latihan: Tuliskan versi lemah dan versi kuat untuk 'Cuma Riko yang hadir di rapat'. Kunci: Lemah: $\forall x\,(H(x) \to x = r)$; Kuat: $H(r) \land \forall x\,(H(x) \to x = r)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat formal logika dengan identitas (refleksivitas, substitusi Leibniz) diulas pada cabang Teori Pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep identitas dari Subbab 4.E dengan Bab 6 dan mempersiapkan Bab 10 (superlatif unik).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'Hanya Andi yang lulus' cukup dengan $L(a)$, mengabaikan syarat tidak ada orang lain yang lulus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Menerjemahkan Pengecualian ('Kecuali', 'Selain', 'Hanya Jika Bukan')</h2></summary>

<p><strong>Catatan:</strong> Mengubah kalimat yang memuat pengecualian kelas atau individu menjadi rumus konjungsi yang menanggung klaim ganda secara tegas.</p>

  <details>
  <summary><h3>A. Pola 'Semua A adalah B kecuali c' (pengecualian satu individu)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan syarat pengecualian dengan $x \ne c$ sekaligus memutuskan apakah $\neg B(c)$ ikut ditegaskan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'Semua A adalah B kecuali $c$' ke bentuk inklusif maupun eksklusif menggunakan identitas.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk lemah $\forall x\,((A(x) \land x \ne c) \to B(x))$ versus bentuk kuat $\forall x\,((A(x) \land x \ne c) \to B(x)) \land A(c) \land \neg B(c)$; kapan arti kuat dipakai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengecualian kuat untuk individu $c$ menuntut dua hal: (1) setiap $A$ selain $c$ memenuhi $B$, dan (2) $c$ memang anggota $A$ tetapi tidak memenuhi $B$. Sumber: Magnus dkk. (2025), Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan konstanta pengecualian $c$. 2) Tulis $\forall x\,((A(x) \land x \ne c) \to B(x))$. 3) Tambahkan $\land A(c) \land \neg B(c)$ bila teks menegaskan $c$ benar-benar dikecualikan dari $B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Semua bilangan prima adalah ganjil, kecuali 2' → $\forall x\,((P(x) \land x \ne 2) \to G(x)) \land P(2) \land \neg G(2)$ pada $D = \mathbb{Z}$. Latihan: Terjemahkan 'Semua siswa kelas A hadir kecuali Dodi' (arti kuat) dengan $S(x)$: '$x$ siswa kelas A', $H(x)$: '$x$ hadir', $d$: Dodi. Kunci: $\forall x\,((S(x) \land x \ne d) \to H(x)) \land S(d) \land \neg H(d)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian yang melibatkan kuantor ganda tidak diulas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai konsep identitas $x \ne c$ dari Subbab 4.E dan Subbab 6.E untuk memodelkan aturan pengecualian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,(A(x) \to B(x)) \land \neg B(c)$ yang langsung kontradiktif saat $A(c)$ benar.</p>

  </details>

  <details>
  <summary><h3>B. Pola 'Semua A adalah B kecuali yang C' (pengecualian subkelas)</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi pengecualian berupa kelompok atau kondisi, bukan sekadar satu nama diri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'Semua A adalah B kecuali yang C' memakai $\neg C(x)$ di dalam anteseden.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk dasar $\forall x\,((A(x) \land \neg C(x)) \to B(x))$; bentuk tegas bila ditambahkan $\forall x\,((A(x) \land C(x)) \to \neg B(x))$; penyatuan menjadi bikondisional pada subkelas $A$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pengecualian subkelas $C$ secara eksklusif di dalam $A$, berlaku $\forall x\,(A(x) \to (B(x) \leftrightarrow \neg C(x)))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kenali kelas induk $A$, predikat utama $B$, dan kondisi pengecualian $C$. 2) Bila hanya diketahui bukan-$C$ wajib $B$, tulis $\forall x\,((A(x) \land \neg C(x)) \to B(x))$. 3) Bila $C$ juga wajib tidak-$B$, tambahkan arah sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Semua kendaraan boleh masuk kecuali truk berat' (eksklusif) → $\forall x\,(K(x) \to (M(x) \leftrightarrow \neg T(x)))$. Latihan: Terjemahkan 'Semua pegawai wajib lembur kecuali yang sedang cuti' (versi eksklusif). Kunci: $\forall x\,(P(x) \to (L(x) \leftrightarrow \neg C(x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan implikasi dua arah lebih rinci berada di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengembangan alami dari Subbab 7.A dari pengecualian individu ke pengecualian himpunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan $\neg C(x)$ di dalam konsekuen tanpa menguji apakah anggota $C$ juga dilarang memiliki sifat $B$.</p>

  </details>

  <details>
  <summary><h3>C. Menerjemahkan kata 'selain' pada kalimat inklusif dan eksklusif</h3></summary>

  <p><strong>Catatan:</strong> Membedakan dua arti kata 'selain' dalam Bahasa Indonesia: pengecualian versus penambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali konteks 'selain' agar tidak salah menerjemahkannya sebagai negasi.</p>
  <h4>Poin bahasan</h4>
  <p>Makna pengecualian ('Selain Budi, semua lulus') versus makna aditif ('Selain pintar, ia juga ramah'); uji ganti dengan kata 'kecuali' vs 'di samping'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'selain' bermakna eksklusif jika dapat diganti 'kecuali' ($\forall x\,(x \ne c \to \dots)$), dan bermakna aditif jika dapat diganti 'di samping' ($P(a) \land Q(a)$). Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti kata 'selain' dengan 'kecuali'. 2) Bila kalimat tetap masuk akal dan mempertahankan maksud, gunakan pola Subbab 7.A/7.B. 3) Bila tidak, gunakan konjungsi $\land$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Selain Rina, semua anggota tim membawa laptop' (eksklusif) → $\forall x\,((T(x) \land x \ne r) \to L(x)) \land T(r) \land \neg L(r)$; 'Selain matematika, Rina menyukai fisika' (aditif) → $M(r) \land F(r)$. Latihan: Tentukan makna 'selain' pada 'Selain di pagi hari, taman ini tutup' (eksklusif terhadap waktu pagi) dan tulis rumusnya. Kunci: Eksklusif: $\forall t\,((\neg P(t)) \to T(t))$ (atau tegas: $\forall t\,(T(t) \leftrightarrow \neg P(t))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan variabel waktu $t$ diperdalam pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketajaman semantis kata penghubung bahasa Indonesia di tengah pola pengecualian Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kemunculan kata 'selain' selalu menuntut operator negasi $\neg$.</p>

  </details>

  <details>
  <summary><h3>D. Pengecualian bersyarat: 'A tidak akan B kecuali jika C'</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan kalimat pengecualian dengan bentuk proposisional 'kecuali jika' ($P \lor C$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan aturan 'A tidak B kecuali jika C' ke $\forall x\,((A(x) \land \neg C(x)) \to \neg B(x))$ atau bentuk ekuivalennya.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetaraan $\neg B \leftarrow \neg C$ dengan $B \to C$ (kontraposisi); perbandingan 'tidak akan lulus kecuali lulus ujian' ($\forall x\,(L(x) \to U(x))$) dengan 'lulus hanya jika lulus ujian'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika klasik, '$A$ tidak $B$ kecuali jika $C$' setara dengan $\forall x\,((A(x) \land \neg C(x)) \to \neg B(x))$, yang ekuivalen dengan $\forall x\,((A(x) \land B(x)) \to C(x))$. Sumber: Rosen (2019), Bab 1.1 &amp; 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah 'kecuali jika' menjadi 'jika tidak'. 2) Bangun implikasi $\forall x\,((A(x) \land \neg C(x)) \to \neg B(x))$. 3) Opsional: kontrapositifkan menjadi bentuk 'hanya jika' agar lebih ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Mahasiswa tidak boleh ikut sidang kecuali jika sudah menyelesaikan revisi' → $\forall x\,((M(x) \land \neg R(x)) \to \neg S(x)) \equiv \forall x\,((M(x) \land S(x)) \to R(x))$. Latihan: Terjemahkan 'Peserta tidak menerima sertifikat kecuali jika hadir penuh' dengan bentuk terpendek yang ekuivalen. Kunci: $\forall x\,((P(x) \land S(x)) \to H(x))$ (atau $\forall x\,((P(x) \land \neg H(x)) \to \neg S(x))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat dasar konektif 'unless' proposisional dibahas di <strong>Buku 02</strong>; di sini dipadukan dengan kuantor predikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 ('hanya') dan Bab 7 ('kecuali') sebagai persiapan langsung menuju Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,((A(x) \land C(x)) \to B(x))$ padahal teks tidak menjamin bahwa $C$ saja sudah cukup membuat $B$ terjadi.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membedakan 'hanya kecuali', 'semua kecuali', dan 'tidak ada kecuali'</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian ketika beberapa kata pembatas hadir bersamaan dalam satu kalimat aturan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat kombinasi pembatas-pengecualian yang sering muncul dalam regulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis 'Tidak ada $A$ yang $B$, kecuali $c$' ($\forall x\,((A(x) \land x \ne c) \to \neg B(x)) \land A(c) \land B(c)$); pola 'Tidak ada yang boleh masuk kecuali panitia'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus 'Tidak ada $x$ yang $B$ kecuali $A$' setara dengan 'Hanya $A$ yang $B$': $\forall x\,(B(x) \to A(x))$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti frasa 'Tidak ada yang … kecuali …' dengan 'Hanya … yang …'. 2) Terapkan pola Subbab 6.A. 3) Tambahkan klaim positif bagi kelas pengecualian hanya jika konteks menuntutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada siswa yang mendapat nilai sempurna kecuali Ani' → $\forall x\,((S(x) \land x \ne a) \to \neg N(x)) \land S(a) \land N(a)$. Latihan: Terjemahkan 'Tidak ada orang yang diizinkan membuka brankas kecuali direktur'. Kunci: $\forall x\,(B(x) \to D(x))$ (dengan $B(x)$: '$x$ diizinkan membuka brankas', $D(x)$: '$x$ direktur').</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi kalimat hukum multiparagraf yang dipelajari di bidang lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan gabungan Bab 5, Bab 6, dan Bab 7 lewat soal-soal yang mirip tata tertib Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan negasi ganda keliru $\neg \forall x\,(B(x) \to D(x))$ saat menerjemahkan 'Tidak ada yang boleh … kecuali …'.</p>

  </details>

  <details>
  <summary><h3>F. Uji kasus batas pengecualian pada domain kecil</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa apakah rumus pengecualian tidak salah meloloskan atau menolak kasus batas saat diuji pada himpunan beranggota 3–4 objek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit rumus pengecualian dengan membuat tabel uji cepat atas anggota domain kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Pengujian 3 peran elemen: anggota $A$ bukan pengecualian, anggota pengecualian $c$, dan anggota bukan-$A$; verifikasi syarat $\forall x\,((A(x) \land x \ne c) \to B(x))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model uji kecil $(D, \mathcal{I})$ dikatakan konsisten dengan aturan pengecualian bila tepat elemen pengecualian $c$ yang boleh melanggar $B(x)$ di antara anggota $A$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat domain uji $D$ dengan minimal 1 elemen $A$ biasa, 1 elemen $c$, dan 1 elemen luar $A$. 2) Cek nilai kebenaran rumus pada skenario sah dan skenario pelanggaran. 3) Revisi rumus jika ada skenario salah yang lolos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 'Semua bilangan prima ganjil kecuali 2' pada $D = \{2, 3, 4\}$: $x = 2$ (dikecualikan), $x = 3$ ($T \to T = T$), $x = 4$ (bukan prima, $F \to F = T$). Semua lolos. Latihan: Apakah $D = \{1, 2, 3, 5\}$ dengan predikat '$x$ prima' membuat rumus kuat $\forall x\,((P(x) \land x \ne 2) \to G(x)) \land P(2) \land \neg G(2)$ benar? Kunci: Ya, benar: $P(2)$ benar dan $\neg G(2)$ benar, sedangkan bilangan prima lain ($3, 5$) keduanya ganjil ($G$ benar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori model tak hingga; hanya memakai pengujian himpunan hingga 3–5 anggota.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan kebiasaan verifikasi praktis sebelum melangkah ke Bab 8 (syarat ganda).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan elemen di luar $A$ dalam model uji sehingga kesalahan $\land$ vs $\to$ tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Menerjemahkan Syarat, Akibat, dan Syarat Ganda</h2></summary>

<p><strong>Catatan:</strong> Memetakan kalimat 'jika', 'hanya jika', 'bila dan hanya bila', serta 'syarat perlu dan cukup' ke struktur implikasi dan bikondisional terkuantifikasi.</p>

  <details>
  <summary><h3>A. Membedakan syarat cukup ('jika') dari syarat perlu ('hanya jika')</h3></summary>

  <p><strong>Catatan:</strong> Menjaga arah panah yang konsisten pada aturan umum berbentuk kalimat bersyarat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'A jika B' dan 'A hanya jika B' ke arah implikasi yang benar.</p>
  <h4>Poin bahasan</h4>
  <p>Frasa 'syarat cukup' ($B \to A$) versus 'syarat perlu' ($A \to B$); variasi kata 'apabila', 'bilamana', 'asalkan', 'seandainya', dan 'berarti'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam cakupan $\forall x$: '$A(x)$ jika $B(x)$' ditulis $\forall x\,(B(x) \to A(x))$, sedangkan '$A(x)$ hanya jika $B(x)$' ditulis $\forall x\,(A(x) \to B(x))$. Sumber: Rosen (2019), Bab 1.1 &amp; 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai kata penghubung ('jika' atau 'hanya jika'). 2) Untuk 'jika', tempatkan klausa tepat sesudah 'jika' sebagai anteseden. 3) Untuk 'hanya jika', tempatkan klausa tepat sesudah 'hanya jika' sebagai konsekuen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Bilangan bulat habis dibagi 2 jika ia habis dibagi 6' → $\forall x\,(B_6(x) \to B_2(x))$; 'Bilangan bulat habis dibagi 6 hanya jika ia habis dibagi 2' → $\forall x\,(B_6(x) \to B_2(x))$. Latihan: Terjemahkan 'Sebuah segitiga adalah segitiga sama sisi hanya jika ketiga sudutnya sama besar' pada $D$ = semua segitiga. Kunci: $\forall x\,(S(x) \to A(x))$ dengan $S(x)$: '$x$ sama sisi', $A(x)$: '$x$ ketiga sudutnya sama besar'.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian tabel kebenaran murni $P \to Q$ sudah selesai di <strong>Buku 02</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep arah implikasi Bab 6 ('hanya') ke kosakata kondisional yang lebih umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan klausa tepat sesudah 'hanya jika' di kiri panah karena mengiranya sama dengan 'jika'.</p>

  </details>

  <details>
  <summary><h3>B. Menemukan syarat ganda ('jika dan hanya jika', 'tepat ketika')</h3></summary>

  <p><strong>Catatan:</strong> Mengenali penanda bikondisional yang sering tampil dalam bahasa formal, regulasi, dan definisi matematika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'jika dan hanya jika', 'bila dan hanya bila', dan 'syarat perlu dan cukup' ke $\leftrightarrow$.</p>
  <h4>Poin bahasan</h4>
  <p>Ragam frasa bikondisional ('iff', 'jika dan hanya jika', 'tepat apabila', 'adalah syarat perlu dan cukup bagi'); penguraian $\forall x\,(A(x) \leftrightarrow B(x))$ menjadi konjungsi dua implikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat berpola '$A$ berlaku jika dan hanya jika $B$ berlaku' atas seluruh anggota $D$ diterjemahkan sebagai $\forall x\,(A(x) \leftrightarrow B(x)) \equiv \forall x\,((A(x) \to B(x)) \land (B(x) \to A(x)))$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kedua arah ($A \to B$ dan $B \to A$) memang dimaksudkan oleh kalimat. 2) Bila benar, satukan dengan $\leftrightarrow$ di dalam cakupan $\forall x$. 3) Jika domain lebih luas, taruh pembatas domain di luar: $\forall x\,(D_s(x) \to (A(x) \leftrightarrow B(x)))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Suatu bilangan bulat genap jika dan hanya jika kuadratnya genap' → $\forall x\,(G(x) \leftrightarrow G(x^2))$ pada $D = \mathbb{Z}$. Latihan: Terjemahkan 'Bilangan bulat $n$ habis dibagi 10 tepat ketika angka satuannya 0' pada $D = \mathbb{Z}$. Kunci: $\forall n\,(B_{10}(n) \leftrightarrow S_0(n))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal bikondisional ($A \Rightarrow B$ dan $B \Rightarrow A$) dibahas di cabang Metode Pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 8.A langsung dengan penerjemahan definisi matematika pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,(D_s(x) \land (A(x) \leftrightarrow B(x)))$ saat memperluas domain ke semesta yang lebih besar.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah kalimat sebab-akibat ('karena', 'sehingga') secara hati-hati</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan kalimat sebab-akibat alami dapat direpresentasikan sebagai implikasi dan kapan kehilangan nuansa kausal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih implikasi plus konjungsi fakta atau implikasi universal sesuai maksud klaim sebab-akibat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan 'Jika $P$, maka $Q$' (kondisional murni) dengan '$Q$ karena $P$' (yang menegaskan fakta $P$ dan $Q$ sekaligus); batas ekspresi kausalitas dalam logika klasik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam logika predikat klasik (non-kausal), kalimat faktual '$Q(a)$ karena $P(a)$' umumnya dipetakan sebagai $P(a) \land Q(a)$, bukan sekadar $P(a) \to Q(a)$. Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah pembicara mengklaim kedua peristiwa benar-benar terjadi. 2) Jika ya, gunakan konjungsi $\land$. 3) Jika menyatakan aturan umum berulang ('setiap kali $P$ maka $Q$'), gunakan $\forall x\,(P(x) \to Q(x))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Andi lulus karena ia belajar giat' menyatakan fakta keduanya terjadi → $L(a) \land B(a)$ (atau disertai aturan umum $\forall x\,(B(x) \to L(x))$ bila dimaksudkan). Latihan: Terjemahkan 'Apabila suhu ruangan naik, alarm berbunyi' pada domain waktu $t$. Kunci: Aturan umum: $\forall t\,(N(t) \to B(t))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Logika kausal formal dan <em>counterfactual</em> berada di luar cakupan logika predikat orde pertama dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kejujuran semantis penerjemahan saat menghadapi teks naratif pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'Ia jatuh karena lantai licin' hanya dengan $L \to J$ padahal itu bernilai benar saat ia tidak jatuh.</p>

  </details>

  <details>
  <summary><h3>D. Kontraposisi alami: 'Kalau tidak B, maka tidak A'</h3></summary>

  <p><strong>Catatan:</strong> Mengenali kalimat kondisional yang ditulis dalam bentuk negatif terbalik agar tidak salah menaruh negasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bentuk 'jika tidak $B$, maka tidak $A$' dan membuktikan kesetaraannya dengan bentuk positif 'jika $A$, maka $B$'.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kontraposisi $\forall x\,(\neg B(x) \to \neg A(x)) \equiv \forall x\,(A(x) \to B(x))$; contoh aturan keseharian dan peringatan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi negatif $\forall x\,(\neg B(x) \to \neg A(x))$ selalu setara logis dengan $\forall x\,(A(x) \to B(x))$, namun tidak setara dengan konvers $\forall x\,(B(x) \to A(x))$. Sumber: Hammack (2018), Bab 2.2 &amp; 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis harfiah $\forall x\,(\neg B(x) \to \neg A(x))$. 2) Jika perlu penyederhanaan, tukar posisi dan buang kedua negasi menjadi $\forall x\,(A(x) \to B(x))$. 3) Bandingkan kembali dengan kalimat asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika tidak membawa SIM, pengendara tidak boleh menyetir' → $\forall x\,((P(x) \land \neg S(x)) \to \neg M(x))$, ekuivalen dengan $\forall x\,((P(x) \land M(x)) \to S(x))$. Latihan: Tuliskan bentuk positif ekuivalen untuk 'Bila suatu bilangan tidak habis dibagi 2, maka ia tidak habis dibagi 4' pada $D = \mathbb{Z}$. Kunci: $\forall x\,(B_4(x) \to B_2(x))$ ('jika habis dibagi 4, maka habis dibagi 2').</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan kontraposisi dalam pembuktian matematis formal dibahas di cabang Metode Pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 7.D ('tidak akan ... kecuali jika') dengan pola bikondisional Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $\neg B \to \neg A$ menjadi $B \to A$ (invers/konvers yang tidak setara).</p>

  </details>

  <details>
  <summary><h3>E. Memilah bikondisional bersarang di dalam pembatas domain</h3></summary>

  <p><strong>Catatan:</strong> Mengatur tanda kurung secara benar ketika aturan 'jika dan hanya jika' hanya berlaku bagi subkelompok tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan predikat pembatas domain di luar bikondisional dengan implikasi, bukan konjungsi atau bikondisional luar.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan $\forall x\,(S(x) \to (A(x) \leftrightarrow B(x)))$ dengan $\forall x\,((S(x) \land A(x)) \leftrightarrow B(x))$; studi kasus aturan nilai lulus mahasiswa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila syarat ganda '$A$ iff $B$' hanya berlaku bagi anggota kelas $S$, maka bentuk benarnya adalah $\forall x\,(S(x) \to (A(x) \leftrightarrow B(x)))$. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi siapa subjek berlakunya aturan ($S$). 2) Bungkus syarat ganda di dalam tanda kurung: $(A(x) \leftrightarrow B(x))$. 3) Hubungkan $S(x)$ ke kurung tersebut menggunakan $\to$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Bagi mahasiswa tingkat akhir, ia dinyatakan lulus yudisium jika dan hanya jika bebas pustaka' → $\forall x\,(T(x) \to (L(x) \leftrightarrow P(x)))$. Latihan: Terjemahkan 'Untuk setiap segitiga, ia siku-siku tepat ketika memenuhi teorema Pythagoras' pada $D$ = semua bangun datar. Kunci: $\forall x\,(S(x) \to (K(x) \leftrightarrow P(x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas satu lapis pembatas domain; aturan multi-kategori kompleks dibahas di Bab 17–18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan langsung menyiapkan kerangka ketat untuk Bab 14 (definisi matematika).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,(S(x) \leftrightarrow (A(x) \leftrightarrow B(x)))$ karena salah menduga seluruh konektif harus memakai $\leftrightarrow$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kalimat Majemuk, Pronomina, dan Kata Ganti Rujukan</h2></summary>

<p><strong>Catatan:</strong> Menjaga konsistensi pengikatan variabel saat satu kalimat panjang memuat kata 'tetapi', 'atau', dan kata ganti 'ia/nya/tersebut'.</p>

  <details>
  <summary><h3>A. Konjungsi dan disjungsi predikat pada satu subjek</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kalimat 'Siswa rajin dan tepat waktu' dari kalimat dengan dua klausa terpisah yang memakai kuantor berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan $\land$ dan $\lor$ di dalam cakupan satu kuantor ketika kedua predikat merujuk subjek yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan 'Semua siswa rajin atau pandai' ($\forall x\,(S(x) \to (R(x) \lor P(x)))$) versus 'Semua siswa rajin atau semua siswa pandai'; kata 'tetapi' dan 'namun' sebagai konjungsi logis ($\land$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'dan', 'serta', 'tetapi', 'namun', dan 'walaupun' dalam logika predikat klasik semuanya diterjemahkan menggunakan operator konjungsi $\land$. Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah dua predikat berbagi satu subjek yang sama. 2) Ganti 'tetapi'/'namun' dengan $\land$. 3) Bungkus $(B(x) \land C(x))$ atau $(B(x) \lor C(x))$ dengan tanda kurung di dalam cakupan kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada siswa yang rajin tetapi sering terlambat' → $\exists x\,(S(x) \land R(x) \land T(x))$ (kata 'tetapi' tetap $\land$). Latihan: Terjemahkan 'Setiap peserta wajib membawa alat tulis atau menggunakan komputer'. Kunci: $\forall x\,(P(x) \to (A(x) \lor K(x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nuansa 'atau' eksklusif hanya dipakai bila teks menyatakan tegas 'salah satu saja, tidak keduanya'.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3–4 ke struktur predikat gabungan sebelum mengurai rujukan pronomina di Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kata 'tetapi' memerlukan simbol khusus atau negasi otomatis pada klausa kedua.</p>

  </details>

  <details>
  <summary><h3>B. Menelusuri pronomina 'ia', 'nya', dan 'tersebut' sebagai variabel terikat</h3></summary>

  <p><strong>Catatan:</strong> Memastikan kata ganti rujukan kembali ke variabel yang benar di dalam cakupan kuantor yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pronomina ke variabel terikat yang tepat dan mencegah lahirnya variabel bebas liar.</p>
  <h4>Poin bahasan</h4>
  <p>Pronomina 'ia', 'dia', 'mereka', 'nya', dan frasa 'orang tersebut'; aturan tidak menutup tanda kurung kuantor terlalu dini sebelum pronomina selesai dirujuk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pronomina yang merujuk kembali pada anteseden terkuantifikasi wajib memakai huruf variabel yang sama di dalam cakupan kuantor tersebut. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Garis bawahi setiap pronomina ('ia', 'nya', 'itu'). 2) Tarik panah ke frasa benda yang dirujuknya. 3) Gunakan variabel yang persis sama dan pastikan tanda kurung kuantor mencakup keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap dosen menyukai mahasiswa yang menghormatinya' → $\forall x\,(D(x) \to \forall y\,((M(y) \land H(y, x)) \to S(x, y)))$ (kata 'nya' merujuk ke $x$, yaitu dosen). Latihan: Identifikasi variabel yang dirujuk kata 'ia' pada 'Jika seorang pelanggan komplain, ia segera dihubungi' dan tulis rumusnya. Kunci: 'ia' merujuk ke pelanggan $x$: $\forall x\,((P(x) \land K(x)) \to H(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ambiguitas rujukan wacana panjang multi-paragraf disederhanakan pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai disiplin cakupan variabel dari <strong>Buku 08</strong> dan <strong>Buku 10</strong> untuk mencegah variabel bebas tak sengaja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $(\forall x\,(D(x) \to \dots)) \land S(x)$ sehingga kemunculan kedua $x$ menjadi variabel bebas di luar kuantor.</p>

  </details>

  <details>
  <summary><h3>C. Mengurai ambiguitas klausa relatif bertingkat ('yang ... yang ...')</h3></summary>

  <p><strong>Catatan:</strong> Memecah kalimat panjang dengan dua klausa 'yang' bertumpuk agar urutan kuantor tidak terbalik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan klausa relatif sejajar dari klausa relatif bersarang melalui pohon frasa ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh 'Semua buku yang ditulis oleh penulis yang terkenal'; penempatan dua variabel $x$ (buku) dan $y$ (penulis) dalam cakupan berurutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klausa relatif bersarang memperkenalkan variabel baru $y$ yang dihubungkan ke variabel induk $x$ melalui relasi biner $R(x, y)$ di dalam anteseden $\forall$ atau konjungsi $\exists$. Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan nomina utama ($x$) dan nomina dalam klausa 'yang' ($y$). 2) Tulis predikat masing-masing dan relasi penghubungnya. 3) Pastikan urutan pengikat menempatkan variabel luar di depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap siswa yang membaca buku yang direkomendasikan mendapat nilai baik' → $\forall x\,((S(x) \land \exists y\,(B(y) \land R(y) \land M(x, y))) \to N(x))$. Latihan: Terjemahkan 'Ada mahasiswa yang menyukai semua lagu yang dinyanyikan Budi' dengan $M(x)$: '$x$ mahasiswa', $L(y)$: '$y$ lagu', $D(b, y)$: 'Budi menyanyikan $y$', $S(x, y)$: '$x$ menyukai $y$'. Kunci: $\exists x\,(M(x) \land \forall y\,((L(y) \land D(b, y)) \to S(x, y)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pola formal pembalikan kuantor bersarang ($\forall\exists$ vs $\exists\forall$) telah dibahas mendalam di <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani kalimat kuantor tunggal ke kalimat dua kuantor alami yang akan diuji di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\forall y$ di luar $\exists x$ padahal yang dimaksud adalah satu mahasiswa yang menyukai semua lagu tersebut.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga kejelasan 'keduanya', 'salah satu', dan 'tidak keduanya'</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan kata pengelompokan pasangan agar sesuai dengan konektif biner di dalam kalimat predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 'salah satu (inklusif/eksklusif)', 'keduanya', dan 'tidak keduanya' ke kombinasi $\land, \lor, \neg$.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel padanan: 'keduanya' ($P \land Q$), 'tidak keduanya' ($\neg(P \land Q)$), 'keduanya tidak' ($\neg P \land \neg Q$), 'salah satu saja' ($(P \lor Q) \land \neg(P \land Q)$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ungkapan 'tidak keduanya $P$ dan $Q$' ($\neg(P \land Q) \equiv \neg P \lor \neg Q$) berbeda arti dari 'keduanya bukan $P$ maupun $Q$' ($\neg P \land \neg Q$). Sumber: Epp (2020), Bab 2.1 &amp; 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan apakah kedua sifat boleh sama-sama benar atau sama-sama salah. 2) Pilih formula konektif yang cocok. 3) Pasangkan ke variabel $x$ dalam cakupan kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada siswa yang sekaligus menjadi ketua dan bendahara' → $\forall x\,(S(x) \to \neg(K(x) \land B(x)))$. Latihan: Terjemahkan 'Setiap peserta memilih tepat satu dari bahasa Inggris atau bahasa Arab'. Kunci: $\forall x\,(P(x) \to ((I(x) \lor A(x)) \land \neg(I(x) \land A(x))))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk XOR sebagai operator tersendiri tidak diwajibkan karena cukup dinyatakan dengan $\land, \lor, \neg$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.A untuk konteks aturan pendaftaran dan pilihan ganda di Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'tidak keduanya lulus' dengan 'keduanya tidak lulus'.</p>

  </details>

  <details>
  <summary><h3>E. Merapikan tanda kurung dan cakupan konektif pada kalimat panjang</h3></summary>

  <p><strong>Catatan:</strong> Mengeliminasi ambiguitas prioritas operator agar dua pembaca berbeda selalu menafsirkan rumus yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hierarki prioritas operator ($\neg, \land, \lor, \to, \leftrightarrow$) dan menambah kurung seperlunya untuk keterbacaan.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan prioritas baku: $\neg$ terkuat, diikuti $\land, \lor$, lalu $\to, \leftrightarrow$; konvensi tanda kurung wajib saat mencampur $\land$ dan $\lor$ atau dua $\to$ berurutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurung berpasangan $( \dots )$ menetapkan batas cakupan eksplisit kuantor dan konektif sehingga tidak bergantung pada asumsi pembaca. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai konektif utama (<em>main connective</em>) pada kalimat. 2) Kurung setiap anak klausa di kiri dan kanannya. 3) Pastikan jumlah kurung buka sama persis dengan kurung tutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan $\forall x\,(P(x) \to Q(x)) \land R(x)$ ($x$ di $R(x)$ bebas) dengan $\forall x\,((P(x) \to Q(x)) \land R(x))$ (seluruh $x$ terikat). Latihan: Tambahkan tanda kurung yang tepat pada rumus 'Jika semua anggota hadir maka rapat dimulai, atau acara ditunda' dengan $A(x)$: '$x$ anggota', $H(x)$: '$x$ hadir', $M$: 'rapat dimulai', $T$: 'acara ditunda'. Kunci: $(\forall x\,(A(x) \to H(x)) \to M) \lor T$.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma parsing formal pohon sintaksis abstrak (AST) berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan memberi disiplin penulisan rumus bersih untuk Bab 10–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda kurung luar setelah $\forall x$ sehingga hanya predikat pertama yang terikat kuantor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kalimat Perbandingan, Superlatif, dan Kesamaan</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan frasa perbandingan ('lebih besar dari', 'setinggi', 'paling tinggi', 'terkecil') memakai predikat biner dan kuantor.</p>

  <details>
  <summary><h3>A. Perbandingan biner: 'lebih besar', 'lebih tua', dan 'lebih cepat'</h3></summary>

  <p><strong>Catatan:</strong> Memetakan perbandingan antara dua objek ke predikat biner asimetris beserta aturan pembalikan arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat komparatif dengan menjaga urutan argumen dan kesetaraan pembalikan.</p>
  <h4>Poin bahasan</h4>
  <p>Predikat $L(x, y)$: '$x$ lebih besar dari $y$'; hubungan kebalikan $x \gt y \iff y \lt x$; kalimat pasif 'lebih kecil dari'; perbandingan dengan konstanta ('lebih tua dari Budi').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat komparatif memakai predikat biner tak simetris $L(x, y)$: '$x$ lebih ... dari $y$'; menukar argumen membalik arti perbandingan. Sumber: Magnus dkk. (2025), Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan satu arah perbandingan tetap (mis. $L(x, y)$: '$x$ lebih tinggi dari $y$'). 2) Konversi frasa 'lebih pendek' menjadi urutan terbalik $L(y, x)$. 3) Tambahkan pembatas kelas bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Andi lebih tinggi dari semua pemain tim' → $\forall x\,((P(x) \land x \ne a) \to L(a, x))$. Latihan: Terjemahkan 'Ada bilangan bulat yang lebih besar dari 10 tetapi lebih kecil dari 15' pada $D = \mathbb{Z}$. Kunci: $\exists x\,(x \gt 10 \land x \lt 15)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat urutan parsial/total abstrak dibahas di cabang Teori Himpunan dan Relasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pengenalan predikat dua tempat dari Subbab 1.C dan identitas dari Subbab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan $x \ne a$ pada kalimat 'Andi lebih tinggi dari semua pemain lain' padahal Andi adalah anggota pemain.</p>

  </details>

  <details>
  <summary><h3>B. Superlatif: 'paling besar', 'tertinggi', dan 'terkecil'</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan klaim peringkat teratas menggunakan bentuk $\forall y$ disertai syarat $y \ne x$ atau tanda $\ge$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan superlatif kuat (strict/tunggal) dari superlatif lemah (non-strict/boleh seri).</p>
  <h4>Poin bahasan</h4>
  <p>Superlatif lemah ('terbesar' boleh seri): $A(x) \land \forall y\,(A(y) \to x \ge y)$; superlatif kuat (tepat satu terbesar): $A(x) \land \forall y\,((A(y) \land y \ne x) \to x \gt y)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam domain terurut, $x \in A$ adalah elemen maksimum unik jika $A(x) \land \forall y\,((A(y) \land y \ne x) \to L(x, y))$. Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan apakah seri diperbolehkan. 2) Bila boleh seri, gunakan $\ge$ tanpa $y \ne x$. 3) Bila harus tunggal ('satu-satunya yang tertinggi'), gunakan $\gt $ disertai syarat $y \ne x$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada bilangan bulat positif terkecil' → $\exists x\,(Z^+(x) \land \forall y\,(Z^+(y) \to x \le y))$ (benar, saksi $x = 1$). Latihan: Terjemahkan 'Tidak ada bilangan real terbesar' pada $D = \mathbb{R}$. Kunci: $\neg \exists x\,\forall y\,(x \ge y)$, atau setara $\forall x\,\exists y\,(y \gt x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal supremum dan kelengkapan bilangan real berada di cabang Analisis Real.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi penerjemahan definisi batas maksimum/minimum pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall y\,(x \gt y)$ tanpa $y \ne x$ sehingga saat $y = x$ muncul kontradiksi $x \gt x$.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan dua himpunan: 'Setiap A lebih besar dari setiap B'</h3></summary>

  <p><strong>Catatan:</strong> Menyusun dua kuantor universal atau campuran untuk membandingkan kelompok dengan kelompok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 'setiap A lebih besar dari setiap B' dari 'setiap A lebih besar dari suatu B'.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan empat pola: $\forall x\,\forall y$ (seluruh pasangan), $\forall x\,\exists y$ (tiap $A$ kalahkan minimal satu $B$), $\exists x\,\forall y$ (satu $A$ kalahkan seluruh $B$), $\exists x\,\exists y$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>'Setiap $A$ lebih besar dari setiap $B$' ditulis $\forall x\,\forall y\,((A(x) \land B(y)) \to L(x, y))$. Sumber: Epp (2020), Bab 3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai kuantor melekat pada kelompok pertama ($A$) dan kelompok kedua ($B$). 2) Susun dari kiri ke kanan mengikuti arah ketergantungan. 3) Pasangkan pembatas kelas dengan $\to$ untuk $\forall$ dan $\land$ untuk $\exists$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap siswa kelas 12 lebih tua dari setiap siswa kelas 10' → $\forall x\,\forall y\,((K_{12}(x) \land K_{10}(y)) \to T(x, y))$. Latihan: Terjemahkan 'Ada satu pemain tim A yang lebih cepat dari semua pemain tim B'. Kunci: $\exists x\,(A(x) \land \forall y\,(B(y) \to C(x, y)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum penukaran urutan kuantor bersarang secara umum sudah dikupas di <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pemahaman urutan kuantor ke soal cerita perbandingan nyata di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,\forall y\,((A(x) \to B(y)) \to L(x, y))$ alih-alih menggabungkan syarat kelas dengan $\land$.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan 'sama dengan', 'berbeda dari', dan 'setidaknya sama'</h3></summary>

  <p><strong>Catatan:</strong> Menangani frasa kesetaraan nilai atau sifat tanpa keliru menyamakannya dengan identitas objek ($x = y$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan identitas objek ($x = y$) dari kesamaan atribut ($S(x, y)$: 'berusia sama').</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa 'Andi seumur dengan Budi' bukan $a = b$; penggunaan predikat relasi ekivalen $S(x, y)$ untuk 'sama tingginya' atau 'sama nilainya'; ketidaksamaan $x \ne y$ untuk 'orang lain'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas $x = y$ menyatakan dua ekspresi merujuk <em>satu objek yang sama</em>, sedangkan predikat $S(x, y)$ menyatakan dua objek (mungkin berbeda) berbagi nilai atribut yang sama. Sumber: Magnus dkk. (2025), Bab 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah kedua objek bisa berada di dua tempat berbeda. 2) Bila ya, buat predikat kesamaan atribut $S(x, y)$ atau fungsi nilai. 3) Gunakan $x = y$ hanya bila memang satu entitas identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada dua siswa berbeda yang memperoleh nilai sama' → $\exists x\,\exists y\,(S(x) \land S(y) \land x \ne y \land N(x, y))$. Latihan: Mengapa rumus $u(a) = u(b)$ lebih baik atau setara dengan $S(a, b)$ untuk 'Andi dan Budi punya umur sama', dan apa salahnya menulis $a = b$? Kunci: $a = b$ salah karena menyatakan Andi dan Budi adalah orang yang sama; memakai $S(a, b)$ ('$a$ seumur $b$') atau kesamaan fungsi umur menjaga keduanya tetap dua individu berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori fungsi simbolik formal (<em>function symbols</em>) di FOL tidak diperluas jauh di luar contoh aritmetika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep identitas dari Subbab 4.E dan 6.E dengan perbandingan kuantitatif Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'Dua kota memiliki populasi yang sama' sebagai $k_1 = k_2$.</p>

  </details>

  <details>
  <summary><h3>E. Kalimat perbandingan selisih dan bilangan berurutan</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan perbandingan matematis terukur seperti 'dua lebih besar dari', 'kelipatan dari', dan 'tepat di antara'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah relasi perbandingan numerik ke persamaan atau pertidaksamaan aljabar di dalam kuantor.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk $y = x + 2$, $y = 2x$, dan $x \lt z \lt y$ (ditulis $x \lt z \land z \lt y$); perbedaan antara urutan diskret ($\mathbb{Z}$) dan padat ($\mathbb{Q}, \mathbb{R}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertidaksamaan berantai $x \lt z \lt y$ dalam logika predikat selalu diuraikan menjadi konjungsi $x \lt z \land z \lt y$. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terjemahkan setiap hubungan perbandingan ke persamaan/pertidaksamaan biner. 2) Pecah rantai $a \lt b \lt c$ menjadi $(a \lt b) \land (b \lt c)$. 3) Nyatakan domain bilangan secara tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Di antara dua bilangan rasional berbeda selalu ada bilangan rasional lain' → $\forall x\,\forall y\,(x \lt y \to \exists z\,(x \lt z \land z \lt y))$ pada $D = \mathbb{Q}$. Latihan: Terjemahkan 'Setiap bilangan bulat genap merupakan dua kali suatu bilangan bulat' pada $D = \mathbb{Z}$. Kunci: $\forall x\,(G(x) \to \exists k\,(x = 2k))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal sifat kerapatan $\mathbb{Q}$ berada di cabang Pengantar Analisis Real.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk menerjemahkan definisi matematika formal pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menetapkan domain $D = \mathbb{Z}$ pada $\forall x\,\exists k\,(x = 2k)$ sehingga di $\mathbb{R}$ semua bilangan malah tampak genap.</p>

  </details>

  <details>
  <summary><h3>F. Uji perbedaan makna dengan membandingkan tabel kasus domain kecil</h3></summary>

  <p><strong>Catatan:</strong> Melatih verifikasi rumus perbandingan menggunakan himpunan tiga angka konkret.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua rumus perbandingan yang mirip dengan mengujinya pada $D = \{1, 2, 3\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi langsung keempat kombinasi kuantor atas $x \lt y$, $x \le y$, dan $x = y$ pada domain hingga $D = \{1, 2, 3\}$; melacak saksi atau penyangkal dengan cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian pada domain kecil $D = \{1, 2, 3\}$ memvalidasi syarat tepi seperti ketidaksamaan tegas ($\lt $) versus tak tegas ($\le$). Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih $D = \{1, 2, 3\}$. 2) Hitung nilai kebenaran tiap pasangan $(x, y)$ dalam tabel $3 \times 3$. 3) Evaluasi kuantor dari dalam ke luar untuk memastikan kecocokan makna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{1, 2, 3\}$, $\forall x\,\exists y\,(x \lt y)$ bernilai <em>Salah</em> (gagal saat $x = 3$), sedangkan $\forall x\,\exists y\,(x \le y)$ bernilai <em>Benar</em> (pilih $y = x$). Latihan: Evaluasi kebenaran $\exists x\,\forall y\,(x \lt y)$ vs $\exists x\,\forall y\,(x \le y)$ pada $D = \{1, 2, 3\}$. Kunci: $\exists x\,\forall y\,(x \lt y)$ bernilai <em>Salah</em> (tak ada yang lebih kecil dari dirinya sendiri); $\exists x\,\forall y\,(x \le y)$ bernilai <em>Benar</em> (saksi $x = 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai uji ketelitian terjemahan; bukan pembuktian umum untuk domain tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sekaligus mengulang disiplin evaluasi dari <strong>Buku 09</strong> dalam konteks perbandingan dua variabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu sifat berlaku untuk semua bilangan bulat hanya karena lolos pada uji $\{1, 2, 3\}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Relasi Kepemilikan, Kekerabatan, dan Urutan Sosial</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan kalimat hubungan manusia sehari-hari seperti 'punya ibu', 'saudara', 'atasan', dan 'kenalan' tanpa terjebak ambiguitas.</p>

  <details>
  <summary><h3>A. Menerjemahkan 'Setiap orang punya ibu' dan batas ketunggalan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan klaim keberadaan minimal satu ibu dari klaim tepat satu ibu biologis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara $\exists y$ dan $\exists! y$ saat menerjemahkan relasi kepemilikan dan keluarga.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk dasar $\forall x\,\exists y\,I(y, x)$ ('$y$ ibu dari $x$') versus bentuk ketat $\forall x\,\exists! y\,I(y, x)$; perbedaan antara 'setiap orang punya ibu' dan 'ada satu ibu bagi semua orang'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi '$y$ adalah ibu dari $x$' ($I(y, x)$) mewajibkan ketergantungan $y$ pada $x$: $\forall x\,\exists y\,I(y, x)$. Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan arah relasi ($I(y, x)$: '$y$ ibu $x$'). 2) Taruh $\forall x$ di luar $\exists y$. 3) Gunakan $\exists! y$ jika keunikan ibu ikut ditegaskan oleh kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap orang memiliki tepat satu ibu kandung' → $\forall x\,\exists y\,(I(y, x) \land \forall z\,(I(z, x) \to z = y))$. Latihan: Terjemahkan 'Tidak semua orang memiliki kakak' dengan $D$ = semua orang dan $K(y, x)$: '$y$ kakak dari $x$'. Kunci: $\neg \forall x\,\exists y\,K(y, x)$ atau setara $\exists x\,\forall y\,\neg K(y, x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi fungsi skolem seperti $\text{ibu}(x)$ berada di luar cakupan pengantar simbolisasi ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin urutan kuantor dari <strong>Buku 10</strong> ke relasi kekerabatan sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan menjadi $\exists y\,\forall x\,I(y, x)$ yang berarti satu perempuan menjadi ibu bagi seluruh manusia di dunia.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun definisi relasi keluarga turunan (nenek, paman, saudara)</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan predikat dasar orang tua dan jenis kelamin untuk membangun relasi kekerabatan majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat 'saudara kandung', 'kakek/nenek', dan 'sepupu' dari predikat primitif $O(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi 'kakek' memakai variabel perantara $z$: $\exists z\,(L(x) \land O(x, z) \land O(z, y))$; syarat $x \ne y$ pada definisi saudara kandung agar seseorang tidak dihitung saudara dirinya sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi turunan 'saudara kandung' dari relasi orang tua $O(p, x)$ mengharuskan syarat tak identik: $x \ne y \land \exists p\,(O(p, x) \land O(p, y))$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar predikat primitif minimal ($O(x, y)$: '$x$ orang tua $y$', $L(x)$: '$x$ laki-laki', $P(x)$: '$x$ perempuan'). 2) Perkenalkan variabel perantara $z$ untuk setiap generasi. 3) Tambahkan $x \ne y$ bila relasi menolak refleksivitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Budi adalah kakek dari Siti' → $\exists z\,(L(b) \land O(b, z) \land O(z, s))$. Latihan: Terjemahkan 'Andi dan Rina adalah saudara kandung' dengan kunci $O(p, x)$: '$p$ orang tua dari $x$'. Kunci: $a \ne r \land \exists p\,(O(p, a) \land O(p, r))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem basis data Prolog atau kueri rekursif leluhur (<em>transitive closure</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan komposisi predikat yang melengkapi Subbab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $x \ne y$ sehingga setiap orang otomatis diklaim bersaudara dengan dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>C. Kalimat kepemilikan: 'memiliki', 'meminjam', dan 'milik satu orang'</h3></summary>

  <p><strong>Catatan:</strong> Menangani domain campuran orang-dan-benda pada kalimat kepemilikan seperti 'Setiap siswa memiliki buku'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan kepemilikan unik maupun bersama dengan predikat tipe dan relasi biner.</p>
  <h4>Poin bahasan</h4>
  <p>Pola kepemilikan umum $\forall x\,(S(x) \to \exists y\,(B(y) \land M(x, y)))$; kepemilikan eksklusif (tidak berbagi): tambahkan $\forall z\,(M(z, y) \to z = x)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi kepemilikan $M(x, y)$ ('$x$ memiliki $y$') pada domain campuran wajib membatasi tipe pemilik ($x$) dan tipe barang ($y$). Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $D$ = orang dan benda. 2) Definisikan predikat tipe ($S, B$) dan kepemilikan ($M$). 3) Tambahkan syarat tak berbagi bila kalimat menyebut 'miliknya sendiri / khusus'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap mahasiswa memiliki akun portal tersendiri' → $\forall x\,(S(x) \to \exists y\,(A(y) \land M(x, y) \land \forall z\,(M(z, y) \to z = x)))$. Latihan: Terjemahkan 'Ada sebuah buku yang tidak dimiliki siapa pun' dengan $B(y)$: '$y$ buku', $O(x)$: '$x$ orang', $M(x, y)$: '$x$ memiliki $y$'. Kunci: $\exists y\,(B(y) \land \forall x\,(O(x) \to \neg M(x, y)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan perubahan status kepemilikan dari waktu ke waktu (transaksi) di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan domain campuran Subbab 2.C dengan keunikan Subbab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\neg \exists x\,(O(x) \land M(x, y))$ di luar cakupan $\exists y$ sehingga kalimat kehilangan pengikat buku $y$.</p>

  </details>

  <details>
  <summary><h3>D. Relasi saling berbalasan: 'saling mengenal' dan 'teman'</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kalimat 'A mengenal B' dari 'A dan B saling mengenal' serta 'setiap orang punya teman'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspresikan simetri eksplisit ($R(x, y) \land R(y, x)$) ketika relasi tidak otomatis simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan relasi simetris ('teman') dan tak simetris ('mengenal', 'mengagumi'); penggunaan $K(x, y) \land K(y, x)$ untuk 'saling mengenal'; syarat $x \ne y$ untuk 'teman lain'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat 'saling $R$' antara $x$ dan $y$ selalu ditulis eksplisit sebagai konjungsi $R(x, y) \land R(y, x)$. Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah $R(a, b)$ otomatis menjamin $R(b, a)$. 2) Jika tidak, tuliskan kedua arah dengan $\land$. 3) Bila merujuk dua orang berbeda, tambahkan $x \ne y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada dua orang yang saling mengagumi' → $\exists x\,\exists y\,(x \ne y \land K(x, y) \land K(y, x))$. Latihan: Terjemahkan 'Semua orang mengenal Budi, tetapi tidak semua orang saling mengenal'. Kunci: $\forall x\,K(x, b) \land \neg \forall x\,\forall y\,(x \ne y \to (K(x, y) \land K(y, x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aksioma simetri dan refleksivitas dalam teori graf dibahas di cabang Matematika Diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 11.B–11.C sebelum masuk ke ekspresi waktu pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'saling mencintai' cukup dengan $C(x, y)$ saja.</p>

  </details>

  <details>
  <summary><h3>E. Hierarki organisasi: 'atasan', 'bawahan', dan 'pemimpin tunggal'</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan struktur organisasi seperti sekolah atau perusahaan ke dalam kalimat predikat terukur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan aturan rantai komando dan pemimpin tunggal dari predikat biner $A(x, y)$.</p>
  <h4>Poin bahasan</h4>
  <p>Kalimat 'Setiap pegawai memiliki atasan langsung'; 'Ada satu pimpinan tertinggi yang tidak punya atasan'; aturan anti-lingkaran sederhana ($A(x, y) \to \neg A(y, x)$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $A(x, y)$: '$x$ atasan dari $y$', 'pimpinan tertinggi' didefinisikan sebagai objek $x$ yang memenuhi $\forall z\,\neg A(z, x)$. Sumber: Epp (2020), Bab 3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih arah konsisten $A(x, y)$: '$x$ atasan $y$'. 2) Nyatakan 'tak punya atasan' dengan $\forall z\,\neg A(z, x)$. 3) Gabungkan dengan $\exists!$ jika pimpinan tertinggi harus tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap karyawan kecuali direktur memiliki setidaknya satu atasan' → $\forall x\,((K(x) \land x \ne d) \to \exists y\,(K(y) \land A(y, x))) \land \forall z\,\neg A(z, d)$. Latihan: Terjemahkan 'Tepat satu orang tidak memiliki atasan di perusahaan ini' dengan domain $D$ = seluruh pegawai perusahaan. Kunci: $\exists! x\,\forall z\,\neg A(z, x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur pohon hierarkis penuh dan penelusuran graf berada di bidang Algoritma dan Struktur Data.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan pola yang langsung berulang pada analisis tata tertib Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,\exists y\,A(y, x)$ tanpa mengecualikan pimpinan tertinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Ekspresi Waktu, Jadwal, dan Frekuensi</h2></summary>

<p><strong>Catatan:</strong> Mengubah kata keterangan waktu ('selalu', 'pernah', 'kadang-kadang', 'setiap hari', 'sebelum') menjadi variabel waktu terkuantifikasi.</p>

  <details>
  <summary><h3>A. Kata 'selalu', 'setiap saat', dan 'tidak pernah' sebagai kuantor waktu</h3></summary>

  <p><strong>Catatan:</strong> Memperlakukan waktu $t$ sebagai variabel domain terpisah agar frekuensi tidak hilang dalam terjemahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 'selalu', 'senantiasa', dan 'tidak pernah' ke $\forall t$ dan $\neg \exists t$.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan domain waktu $D_t$ (jam, hari, atau momen); padanan 'selalu' ($\forall t$), 'tidak pernah' ($\neg \exists t \equiv \forall t\,\neg$), dan 'tidak selalu' ($\neg \forall t \equiv \exists t\,\neg$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan variabel waktu $t$ dan predikat $P(a, t)$ ('$a$ memenuhi $P$ pada waktu $t$'), '$a$ selalu $P$' ditulis $\forall t\,P(a, t)$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tambahkan slot argumen waktu $t$ ke predikat kejadian. 2) Tetapkan jenis domain waktu (hari/jam/momen). 3) Pilih kuantor sesuai tabel frekuensi ('selalu' → $\forall t$, 'tidak pernah' → $\neg \exists t$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Toko itu selalu buka pada hari Minggu' → $\forall t\,(M(t) \to B(a, t))$ dengan $t$ = hari, $M(t)$: '$t$ hari Minggu', $B(a, t)$: 'toko $a$ buka pada hari $t$'. Latihan: Terjemahkan 'Budi tidak pernah terlambat ke kelas' dengan $T(b, t)$: 'Budi terlambat pada pertemuan $t$'. Kunci: $\neg \exists t\,T(b, t)$ (atau $\forall t\,\neg T(b, t)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Logika temporal formal ($\Box, \Diamond$ dalam LTL/CTL) berada di cabang Verifikasi Formal Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pola Bab 3 ('selalu') dan Bab 5 ('tidak pernah') ke dalam domain waktu eksplisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'selalu' sebagai predikat tunggal tanpa menambahkan variabel waktu sehingga tak dapat dinegasikan dengan benar.</p>

  </details>

  <details>
  <summary><h3>B. Kata 'pernah', 'kadang-kadang', dan 'suatu hari'</h3></summary>

  <p><strong>Catatan:</strong> Memetakan keberadaan kejadian dalam waktu ke kuantor eksistensial $\exists t$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 'pernah' ($\exists t$), 'kadang-kadang' ($\exists t$ disertai konteks 'tidak selalu'), dan 'selalu' ($\forall t$).</p>
  <h4>Poin bahasan</h4>
  <p>Padanan 'pernah', 'suatu saat', 'adakalanya', 'kadang-kadang'; perbandingan 'Budi pernah pergi ke Bali' ($\exists t\,P(b, t)$) vs 'Budi selalu di Bali' ($\forall t\,P(b, t)$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ungkapan 'pernah' menegaskan keberadaan minimal satu momen $t$: $\exists t\,P(a, t)$; ungkapan 'kadang-kadang' dalam konteks kontras dapat ditulis $\exists t\,P(a, t) \land \exists t\,\neg P(a, t)$. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan apakah pernyataan cukup benar jika terjadi minimal sekali. 2) Bila ya, gunakan $\exists t\,P(a, t)$. 3) Bila teks menekankan 'tidak selalu demikian', konjungskan dengan $\exists t\,\neg P(a, t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada saatnya server mengalami gangguan' → $\exists t\,G(s, t)$. Latihan: Terjemahkan 'Rina kadang-kadang datang pagi' dalam arti paling lemah (minimal satu hari Rina datang pagi). Kunci: $\exists t\,(H(t) \land P(r, t))$ dengan $H(t)$: '$t$ hari kerja', $P(r, t)$: 'Rina datang pagi pada hari $t$'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantifikasi probabilistik ('sering = 80% waktu') di luar logika biner.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Subbab 12.A untuk melengkapi spektrum frekuensi dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\exists t\,(H(t) \to P(r, t))$ alih-alih konjungsi $\land$.</p>

  </details>

  <details>
  <summary><h3>C. Mengolah jadwal dan urutan waktu ('sebelum', 'sesudah', 'bersamaan')</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan relasi urutan $t_1 \lt t_2$ untuk memodelkan ketergantungan waktu antar-kejadian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan aturan jadwal seperti 'A harus selesai sebelum B dimulai' ke FOL.</p>
  <h4>Poin bahasan</h4>
  <p>Predikat urutan $t_1 \lt t_2$ ('$t_1$ lebih awal dari $t_2$'); pemodelan prasyarat waktu; kejadian bersamaan ($t_1 = t_2$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klausa 'setiap kali $P$ terjadi, sesudahnya $Q$ terjadi' ditulis $\forall t_1\,(P(t_1) \to \exists t_2\,(t_1 \lt t_2 \land Q(t_2)))$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri variabel waktu berbeda ($t_1, t_2$) untuk dua peristiwa berbeda. 2) Hubungkan dengan $t_1 \lt t_2$ untuk 'sebelum/sesudah' atau $t_1 = t_2$ untuk 'bersamaan'. 3) Pastikan pembatas $t_1 \lt t_2$ masuk di dalam cakupan $\exists t_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap pesan yang dikirim akhirnya akan dibalas' → $\forall t_1\,(K(t_1) \to \exists t_2\,(t_1 \lt t_2 \land B(t_2)))$. Latihan: Terjemahkan 'Tidak ada pembayaran yang dapat dikonfirmasi sebelum faktur diterbitkan' dengan $K(t)$: 'pembayaran dikonfirmasi pada $t$', $F(t)$: 'faktur diterbitkan pada $t$'. Kunci: $\forall t_2\,(K(t_2) \to \exists t_1\,(t_1 \lt t_2 \land F(t_1)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Interval waktu kontinu (Durasi, Allen's Interval Algebra) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai konsep urutan $\lt $ dari Bab 10 pada domain waktu Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan $t_1 \lt t_2$ sehingga balasan yang terjadi sebelum pesan dikirim ikut lolos.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan kuantor orang dan kuantor waktu dalam satu kalimat</h3></summary>

  <p><strong>Catatan:</strong> Membedakan dua kalimat yang sangat mirip namun berbeda urutan antara $\forall x$ dan $\exists t$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat gabungan orang-waktu dan menguji perbedaan urutan kuantornya.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan 'Setiap orang pernah melakukan kesalahan' ($\forall x\,\exists t\,K(x, t)$) dengan 'Ada satu waktu saat semua orang melakukan kesalahan' ($\exists t\,\forall x\,K(x, t)$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan $\forall x\,\exists t\,K(x, t)$ membolehkan waktu $t$ berbeda untuk tiap orang $x$, sedangkan $\exists t\,\forall x\,K(x, t)$ mewajibkan satu momen serentak $t$ bagi seluruh orang. Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan dua jenis variabel berbeda ($x$ untuk orang, $t$ untuk waktu). 2) Tentukan apakah waktu kejadian harus serentak bagi semua orang. 3) Tempatkan $\exists t$ di depan bila serentak, di belakang $\forall x$ bila boleh berbeda-beda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Anda dapat menipu semua orang pada suatu waktu, tetapi tidak selamanya' (parafrasa satu waktu serentak) → $\exists t\,\forall x\,T(x, t) \land \neg \forall t\,\forall x\,T(x, t)$. Latihan: Terjemahkan 'Setiap mahasiswa pernah tidak hadir setidaknya satu kali dalam semester ini'. Kunci: $\forall x\,(M(x) \to \exists t\,(P(t) \land \neg H(x, t)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pola formal penukaran kuantor bersarang diulas lengkap pada <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin dua-variabel untuk membedakan pernyataan serentak dan individual.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $\forall x\,\exists t$ menjadi $\exists t\,\forall x$ sehingga menuntut semua mahasiswa absen di hari yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa konsistensi aturan jadwal sekolah atau transportasi</h3></summary>

  <p><strong>Catatan:</strong> Menguji beberapa kalimat jadwal sekaligus agar tidak saling bertentangan dalam satu sistem waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kumpulan 2–3 aturan jadwal dan mengecek apakah keduanya konsisten pada satu contoh jadwal mini.</p>
  <h4>Poin bahasan</h4>
  <p>Kumpulan aturan jadwal bus/ruang kelas; penerjemahan ke 2–3 rumus dengan satu kunci simbolisasi bersama; pencarian satu contoh jadwal yang memenuhi semua rumus sekaligus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sekumpulan kalimat jadwal $\{\varphi_1, \varphi_2, \dots, \varphi_k\}$ konsisten jika terdapat minimal satu model jadwal (himpunan slot waktu) yang membenarkan seluruh $\varphi_i$ bersamaan. Sumber: Epp (2020), Bab 3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan satu kunci simbolisasi bersama (slot waktu, ruang/armada). 2) Terjemahkan tiap aturan jadwal menjadi satu rumus terpisah. 3) Uji terhadap satu contoh jadwal nyata 2–3 slot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan 1: 'Bus berangkat setiap jam genap' ($\forall t\,(G(t) \to B(t))$). Aturan 2: 'Tak ada bus pada pukul 24' ($\neg B(24)$). Kedua aturan ini bertentangan jika $24$ masuk domain jam genap. Latihan: Apakah aturan 'Lab dibuka setiap hari Senin' ($\forall t\,(S(t) \to B(t))$) dan 'Lab selalu tutup pada hari libur' ($\forall t\,(L(t) \to \neg B(t))$) bertentangan bila Senin depan adalah hari libur? Kunci: Ya, bertentangan pada hari Senin libur $t_0$: menuntut $B(t_0)$ sekaligus $\neg B(t_0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Deteksi konflik jadwal otomatis (SAT/SMT solver) berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi jembatan langsung ke Bab 13 (menerjemahkan paragraf utuh).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan tiap kalimat jadwal dengan kunci waktu berbeda sehingga kontradiksi tidak terlihat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Menerjemahkan Paragraf Utuh dan Argumen Ringkas</h2></summary>

<p><strong>Catatan:</strong> Mengubah paragraf multi-kalimat menjadi sekumpulan rumus predikat yang berbagi satu kunci simbolisasi terpadu.</p>

  <details>
  <summary><h3>A. Memecah paragraf menjadi unit proposisi dan klausa atomik</h3></summary>

  <p><strong>Catatan:</strong> Menjaga agar kalimat panjang tidak dipaksakan menjadi satu rumus raksasa yang sulit dibaca.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah paragraf 3–5 kalimat menjadi daftar kalimat tunggal bernomor siap simbolisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan berdasarkan tanda titik dan kata sambung ('oleh karena itu', 'selain itu', 'sementara'); pemisahan premis dan simpulan pada argumen ringkas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Segmentasi wacana memetakan satu paragraf menjadi daftar kalimat $\{K_1, K_2, \dots, K_m\}$ dengan penanda jelas antara premis ($P_i$) dan simpulan ($C$). Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri nomor pada tiap kalimat dalam paragraf. 2) Pecah kalimat majemuk bertingkat bila perlu agar tiap klausa mudah diperiksa. 3) Tandai kata simpulan ('jadi', 'maka', 'oleh sebab itu').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paragraf 'Semua siswa rajin lulus. Budi adalah siswa rajin. Jadi, Budi lulus.' dipecah menjadi $P_1, P_2 \vdash C$. Latihan: Pecah paragraf 'Beberapa buku di rak itu tipis. Semua buku tipis mudah dibawa. Karena itu, beberapa buku di rak itu mudah dibawa' menjadi daftar premis dan simpulan. Kunci: $P_1$: 'Beberapa buku di rak itu tipis'; $P_2$: 'Semua buku tipis mudah dibawa'; $C$: 'Beberapa buku di rak itu mudah dibawa'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian kesahihan formal argumen tersebut menggunakan aturan inferensi dibahas lengkap di <strong>Buku 13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas prosedur satu kalimat Bab 1 ke teks paragraf multi-kalimat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kata pengantar simpulan sehingga kesimpulan dicampur sebagai premis biasa.</p>

  </details>

  <details>
  <summary><h3>B. Menyeragamkan domain dan daftar predikat lintas kalimat</h3></summary>

  <p><strong>Catatan:</strong> Menghindari pergeseran diam-diam arti predikat atau domain antara kalimat pertama dan kalimat terakhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang satu kunci simbolisasi bersama yang menampung seluruh entitas dalam satu paragraf.</p>
  <h4>Poin bahasan</h4>
  <p>Audit kata benda dan kata kerja berulang lintas kalimat; penyatuan sinonim ('siswa', 'pelajar', 'murid' → satu predikat $S(x)$); penanganan nama diri yang muncul belakangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci simbolisasi terpadu $\mathcal{K}$ mewajibkan satu domain $D$ dan satu arti tetap untuk setiap predikat $P_i$ di seluruh kalimat $K_1, \dots, K_m$ dalam paragraf. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan semua nomina/verba dari kalimat 1 sampai terakhir. 2) Satukan sinonim ke satu simbol predikat. 3) Pilih $D$ yang cukup luas mencakup seluruh entitas paragraf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kalimat 1 menyebut 'murid' dan kalimat 2 menyebut 'pelajar', gunakan satu predikat $S(x)$: '$x$ siswa/murid/pelajar' agar hubungan inferensi tidak putus. Latihan: Mengapa memakai $M(x)$ untuk 'mahasiswa' di kalimat 1 dan $P(x)$ untuk 'peserta didik' di kalimat 2 merusak penerjemahan argumen yang membicarakan kelompok yang sama? Kunci: Karena secara sintaksis $M(x)$ dan $P(x)$ adalah dua predikat berbeda tanpa jaminan kesetaraan, sehingga hubungan antar-kalimat hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Ontologi formal (OWL/RDF) berada di bidang Rekayasa Pengetahuan dan Web Semantik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin Bab 1.D dan Bab 2 pada skala wacana utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kunci simbolisasi baru yang berbeda-beda di setiap kalimat paragraf.</p>

  </details>

  <details>
  <summary><h3>C. Mengikat referensi lintas kalimat dengan konstanta dan variabel</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kasus rujukan nama diri lintas kalimat dari kasus pronomina lintas kalimat ('Ia ...').</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyambungkan kalimat kedua yang memakai 'Ia' kembali ke kuantor eksistensial atau universal di kalimat pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa $(\exists x\,P(x)) \land Q(x)$ tidak sah (variabel $x$ lepas!); cara menggabungkan kedua kalimat ke satu cakupan $\exists x\,(P(x) \land Q(x))$ bila merujuk satu saksi yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kalimat $K_2$ memakai pronomina yang merujuk balik ke objek berkuantor pada kalimat $K_1$, keduanya wajib digabung dalam satu cakupan kuantor yang sama. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah kalimat kedua dimulai dengan 'Ia/Itu/Orang tersebut'. 2) Bila merujuk individu bernama, gunakan konstanta sama ($a$). 3) Bila merujuk objek eksistensial/universal dari kalimat pertama, gabungkan kedua kalimat di dalam satu kurung kuantor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada siswa yang tidak mengumpulkan tugas. Ia mendapat teguran.' → $\exists x\,(S(x) \land \neg K(x) \land T(x))$. Latihan: Perbaiki terjemahan keliru $(\exists x\,(B(x) \land H(x))) \land D(x)$ untuk 'Ada buku yang hilang. Buku itu dicari pustakawan.' Kunci: $\exists x\,(B(x) \land H(x) \land D(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori Representasi Wacana (DRT) lanjutan di luar cakupan pengantar FOL ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan penanganan pronomina dalam satu kalimat pada Subbab 9.B ke tingkat antar-kalimat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup tanda kurung kuantor di akhir kalimat 1 sehingga variabel $x$ pada kalimat 2 menjadi bebas.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun blok premis dan menguji keterbacaan balik paragraf</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi hasil terjemahan paragraf penuh dengan menerjemahkannya kembali secara berurutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar rumus bersih (Kunci + $P_1, P_2, \dots \vdash C$) dan menguji kelengkapannya.</p>
  <h4>Poin bahasan</h4>
  <p>Format penyajian standar blok terjemahan; uji kelengkapan fakta (tidak ada klausa paragraf yang hilang); pembacaan balik harfiah untuk mencocokkan alur makna.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi terjemahan paragraf dilakukan dengan memetakan setiap kalimat rumus $K_i'$ kembali ke bahasa alami dan memeriksa apakah tidak ada informasi yang hilang atau ditambahkan. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis Kunci Simbolisasi di atas. 2) Tulis tiap kalimat terjemahan berurutan ($P_1, P_2, \dots$, garis pemisah, $C$). 3) Baca balik satu per satu dan coret kata asli yang sudah terwakili.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $D$ = orang, $M(x)$: '$x$ mahasiswa', $L(x)$: '$x$ lulus', $a$: Ani: $P_1: \forall x\,(M(x) \to L(x))$, $P_2: M(a)$, $C: L(a)$. Latihan: Periksa terjemahan paragraf 'Semua dokter sibuk. Tidak ada orang sibuk yang sempat berlibur. Jadi, tak seorang dokter pun sempat berlibur.' Kunci: $P_1: \forall x\,(D(x) \to S(x))$, $P_2: \neg \exists x\,(S(x) \land L(x))$, $C: \neg \exists x\,(D(x) \land L(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal bahwa $P_1, P_2 \models C$ dibahas di <strong>Buku 13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh langkah Bab 1–13 menjadi templat kerja siap pakai untuk Bab 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan asumsi tambahan yang tidak tertulis di dalam paragraf asli.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpandu menerjemahkan paragraf informatif</h3></summary>

  <p><strong>Catatan:</strong> Melatih alur penuh pada teks pendek bergaya pengumuman atau artikel ilmiah populer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan paragraf 3–4 kalimat tanpa bantuan kerangka terisi.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh paragraf tentang aturan pinjaman buku; langkah identifikasi entitas, kata pembatas ('hanya', 'kecuali'), dan kesimpulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengumuman faktual diterjemahkan sebagai konjungsi aturan universal ($\forall$) dan pernyataan keberadaan ($\exists$) dalam satu semesta bersama. Sumber: Epp (2020), Bab 3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai semua kata kunci kuantor dan pembatas ('setiap', 'hanya', 'tidak ada'). 2) Tulis kunci terpadu. 3) Terjemahkan satu per satu kalimat. 4) Lakukan uji terjemahan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya dosen yang boleh meminjam jurnal langka. Setiap jurnal langka disimpan di lantai tiga. Ada jurnal langka yang sedang diperbaiki.' → $\forall x\,(P(x) \to D(x))$, $\forall y\,(J(y) \to L(y))$, $\exists y\,(J(y) \land R(y))$. Latihan: Terjemahkan kalimat penutup: 'Tidak ada dosen yang boleh meminjam jurnal yang sedang diperbaiki' dengan $M(x, y)$: '$x$ meminjam $y$'. Kunci: $\neg \exists x\,\exists y\,(D(x) \land J(y) \land R(y) \land M(x, y))$ (atau $\forall x\,\forall y\,((D(x) \land J(y) \land R(y)) \to \neg M(x, y))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi informasi otomatis berbasis pemrosesan bahasa alami (NLP).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan praktik langsung menuju teks definisi matematika pada Bab 14 dan studi kasus Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan variabel $x$ (orang) dan $y$ (jurnal) sehingga kedua kategori bercampur.</p>

  </details>

  <details>
  <summary><h3>F. Mengidentifikasi informasi yang tidak perlu atau terlalu abstrak diformalkan</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui batas pragmatis logika orde pertama ketika teks memuat metafora, opini kabur, atau ungkapan rasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah kalimat mana yang layak diterjemahkan ke FOL dan mana yang perlu disederhanakan atau dicatat di luar model.</p>
  <h4>Poin bahasan</h4>
  <p>Kalimat berpredikat kabur ('cukup baik', 'sangat tinggi'), metafora, kalimat tanya, dan perintah; cara menuliskan catatan asumsi bila penyederhanaan diperlukan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Logika predikat orde pertama klasik hanya memodelkan kalimat deklaratif yang bernilai benar atau salah secara tegas (<em>bivalent</em>). Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buang atau tandai kalimat tanya/seru non-deklaratif. 2) Untuk sifat relatif ('tinggi', 'mahal'), tetapkan ambang eksplisit atau perlakukan sebagai predikat biner sementara. 3) Catat penyederhanaan di samping kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Nilai ujiannya lumayan' perlu diperjelas menjadi ambang (mis. '$x \ge 75$') sebelum dimasukkan ke sistem aturan formal. Latihan: Dari kalimat 'Harap tutup pintu!' dan 'Setiap pintu ruangan dikunci pukul 18.00', mana yang dapat diterjemahkan ke FOL? Kunci: Hanya kalimat kedua (deklaratif): $\forall x\,(P(x) \to K(x))$; kalimat pertama adalah kalimat perintah sehingga tidak bernilai benar/salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Logika kabur (<em>fuzzy logic</em>) dan logika imperatif berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan kesadaran kritis atas batas penerapan FOL pada bahasa alami.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan kalimat perintah atau seruan menjadi predikat tanpa nilai kebenaran jelas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Menerjemahkan Definisi Matematika Formal</h2></summary>

<p><strong>Catatan:</strong> Mengonversi definisi buku teks matematika (fungsi naik, bilangan prima, keterbagian, batas atas) menjadi rumus kuantor eksak.</p>

  <details>
  <summary><h3>A. Definisi fungsi naik, naik tegas, dan injektif</h3></summary>

  <p><strong>Catatan:</strong> Mengubah definisi kalkulus dan aljabar ke pasangan $\forall x_1\,\forall x_2$ yang akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan definisi fungsi naik tegas ($x_1 \lt x_2 \to f(x_1) \lt f(x_2)$) dan fungsi satu-satu (injektif).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan naik ($\le$) versus naik tegas ($\lt $); definisi injektif $\forall x_1\,\forall x_2\,(f(x_1) = f(x_2) \to x_1 = x_2)$ dan bentuk kontrapositifnya ($x_1 \ne x_2 \to f(x_1) \ne f(x_2)$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f: \mathbb{R} \to \mathbb{R}$ disebut <em>naik tegas</em> jika $\forall x_1 \in \mathbb{R}\,\forall x_2 \in \mathbb{R}\,(x_1 \lt x_2 \to f(x_1) \lt f(x_2))$. Sumber: Rosen (2019), Bab 1.5 &amp; 2.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan domain asal fungsi. 2) Perkenalkan dua variabel domain ($x_1, x_2$). 3) Sambungkan syarat input ke akibat output dengan $\to$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi $f(x) = 2x + 1$ naik tegas karena jika $x_1 \lt x_2$, maka $2x_1 + 1 \lt 2x_2 + 1$. Latihan: Tuliskan rumus definisi fungsi $f: \mathbb{R} \to \mathbb{R}$ bersifat <em>surjektif</em> (pada). Kunci: $\forall y \in \mathbb{R}\,\exists x \in \mathbb{R}\,(f(x) = y)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap sifat fungsi komposisi atau invers berada di bidang Aljabar dan Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin perbandingan Bab 10 pada bahasa matematika formal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\exists x_1\,\exists x_2$ alih-alih $\forall x_1\,\forall x_2$ pada definisi injektif atau naik.</p>

  </details>

  <details>
  <summary><h3>B. Definisi bilangan prima, genap, ganjil, dan keterbagian</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan definisi teori bilangan elementer tanpa menyembunyikan syarat domain $\mathbb{Z}$ atau $n \gt 1$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan definisi 'habis dibagi', 'bilangan genap', dan 'bilangan prima' ke rumus FOL.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi keterbagian $a \mid b \iff \exists k \in \mathbb{Z}\,(b = ak)$; definisi genap/ganjil; definisi prima $p \gt 1 \land \forall d \in \mathbb{Z}^+\,(d \mid p \to (d = 1 \lor d = p))$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $p$ adalah <em>prima</em> jika $p \gt 1$ dan satu-satunya pembagi bulat positifnya adalah $1$ dan $p$ sendiri: $p \gt 1 \land \forall d \in \mathbb{Z}^+\,(d \mid p \to (d = 1 \lor d = p))$. Sumber: Epp (2020), Bab 4.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis syarat batas awal (mis. $p \gt 1$). 2) Uraikan kata 'hanya pembagi ...' memakai pola $\forall d\,(d \mid p \to \dots)$. 3) Nyatakan domain $\mathbb{Z}$ atau $\mathbb{Z}^+$ secara tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan $1$ bukan prima karena melanggar syarat $p \gt 1$; $9$ bukan prima karena $d = 3$ membagi $9$ namun $3 \ne 1$ dan $3 \ne 9$. Latihan: Terjemahkan definisi bilangan bulat $n$ bersifat <em>komposit</em> ke rumus kuantor pada domain $\mathbb{Z}^+$. Kunci: $n \gt 1 \land \exists a \in \mathbb{Z}^+\,\exists b \in \mathbb{Z}^+\,(n = ab \land a \gt 1 \land b \gt 1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Fundamental Aritmetika dan pembuktian tak terhingganya bilangan prima berada di Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan pola 'hanya' Bab 6 dan identitas Bab 4.E pada konteks aritmetika.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa syarat $p \gt 1$ pada definisi prima sehingga $1$ (bahkan $0$ atau bilangan negatif) ikut lolos.</p>

  </details>

  <details>
  <summary><h3>C. Definisi batas atas, batas bawah, dan himpunan terbatas</h3></summary>

  <p><strong>Catatan:</strong> Mengubah konsep keterbatasan himpunan bagian $S \subseteq \mathbb{R}$ ke bentuk kuantor bersarang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan 'terbatas di atas', 'terbatas di bawah', dan 'tidak terbatas' secara eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi batas atas $\exists M \in \mathbb{R}\,\forall x \in S\,(x \le M)$; negasinya ('tidak terbatas di atas') $\forall M \in \mathbb{R}\,\exists x \in S\,(x \gt M)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $S \subseteq \mathbb{R}$ disebut <em>terbatas di atas</em> jika $\exists M \in \mathbb{R}\,\forall x \in S\,(x \le M)$. Sumber: Hammack (2018), Bab 2.7 &amp; 2.9.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Letakkan keberadaan batas ($\exists M$) di luar semua anggota himpunan ($\forall x \in S$). 2) Pastikan tanda pertidaksamaan tak tegas ($\le$). 3) Untuk 'terbatas' penuh, gabungkan batas atas dan batas bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan $S = \{x \in \mathbb{R} \mid x \lt 5\}$ terbatas di atas karena saksi $M = 5$ memenuhi $x \le 5$ untuk semua $x \in S$. Latihan: Terjemahkan pernyataan 'Himpunan $S \subseteq \mathbb{R}$ tidak terbatas di atas' dalam bentuk kuantor positif (tanpa $\neg$ di luar). Kunci: $\forall M \in \mathbb{R}\,\exists x \in S\,(x \gt M)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep supremum (batas atas terkecil) dan aksioma kelengkapan $\mathbb{R}$ dibahas di Analisis Real.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan superlatif Subbab 10.B dan penerapan negasi kuantor <strong>Buku 10</strong>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x \in S\,\exists M \in \mathbb{R}\,(x \le M)$ yang selalu benar bahkan untuk $S = \mathbb{R}$ (cukup pilih $M = x$).</p>

  </details>

  <details>
  <summary><h3>D. Mengenal struktur kuantor tiga lapis pada definisi limit ($\epsilon$–$\delta$)</h3></summary>

  <p><strong>Catatan:</strong> Membaca dan menerjemahkan definisi klasik limit fungsi sebagai puncak latihan urutan kuantor matematika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi $\lim_{x \to a} f(x) = L$ beserta arti ketergantungan $\delta$ terhadap $\epsilon$.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kuantor berurutan $\forall \epsilon \gt 0\,\exists \delta \gt 0\,\forall x$; syarat $0 \lt |x - a| \lt \delta$ mengecualikan $x = a$; akibat $|f(x) - L| \lt \epsilon$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi formal limit: $\lim_{x \to a} f(x) = L \iff \forall \epsilon \gt 0\,\exists \delta \gt 0\,\forall x \in D\,(0 \lt |x - a| \lt \delta \to |f(x) - L| \lt \epsilon)$. Sumber: Rosen (2019), Bab 1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca urutan dari kiri ke kanan: pilih sebarang $\epsilon \gt 0$, cari $\delta \gt 0$ yang boleh bergantung pada $\epsilon$, lalu uji semua $x$ dekat $a$ selain $a$. 2) Hubungkan syarat jarak $x$ ke jarak $f(x)$ dengan $\to$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f(x) = 2x$ saat $a = 3, L = 6$, setiap $\epsilon \gt 0$ cukup dilayani oleh $\delta = \epsilon/2$. Latihan: Mengapa kita wajib menulis $0 \lt |x - a| \lt \delta$ dan bukan hanya $|x - a| \lt \delta$? Kunci: Karena nilai fungsi tepat di titik $x = a$ tidak memengaruhi nilai limit (bahkan $f(a)$ boleh tak terdefinisi).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penerjemahan struktur logika definisi limit; perhitungan teknik limit dan pembuktian kalkulus berada di bidang Kalkulus/Analisis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis tertinggi definisi matematika dalam Bab 14 sebelum masuk ke diagnosis kesalahan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar $\exists \delta$ ke depan $\forall \epsilon$ sehingga menuntut satu nilai $\delta$ konstan berlaku untuk seluruh $\epsilon$.</p>

  </details>

  <details>
  <summary><h3>E. Definisi himpunan bagian, kesamaan himpunan, dan saling lepas</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan relasi antar-himpunan ke bentuk kalimat berkuantor satu variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan $A \subseteq B$, $A = B$, dan $A \cap B = \emptyset$ ke rumus predikat.</p>
  <h4>Poin bahasan</h4>
  <p>$A \subseteq B \iff \forall x\,(x \in A \to x \in B)$; $A = B \iff \forall x\,(x \in A \leftrightarrow x \in B)$; $A \cap B = \emptyset \iff \neg \exists x\,(x \in A \land x \in B)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua himpunan $A$ dan $B$ disebut <em>saling lepas</em> jika tidak memiliki anggota bersama: $\neg \exists x\,(x \in A \land x \in B)$. Sumber: Hammack (2018), Bab 1 &amp; 8.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perkenalkan variabel anggota $x$. 2) Nyatakan keanggotaan sebagai predikat $x \in A$ dan $x \in B$. 3) Hubungkan sesuai definisi himpunan ($\to$ untuk subset, $\leftrightarrow$ untuk sama, $\neg\exists\dots\land$ untuk saling lepas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan bilangan genap $G$ dan ganjil $O$ saling lepas karena $\neg \exists x \in \mathbb{Z}\,(x \in G \land x \in O)$. Latihan: Terjemahkan definisi '$A$ adalah himpunan bagian sejati dari $B$' ($A \subsetneq B$) ke rumus kuantor. Kunci: $\forall x\,(x \in A \to x \in B) \land \exists x\,(x \in B \land x \notin A)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori himpunan aksiomatis (ZFC) berada di cabang Fondasi Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan simbol himpunan dengan pola 'semua', 'semua dan hanya', dan 'tidak ada' (Bab 3, 5, 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $A \subsetneq B$ sebagai $\forall x\,(x \in A \to x \in B) \land A \ne B$ tanpa menguraikan arti $A \ne B$ saat diminta dalam bentuk kuantor murni.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Diagnosis Pola Kesalahan Terjemahan ke FOL</h2></summary>

<p><strong>Catatan:</strong> Mengenali, mengklasifikasi, dan memperbaiki lima pola kesalahan terjemahan paling sering terjadi sebelum melangkah ke latihan bertingkat.</p>

  <details>
  <summary><h3>A. Kesalahan domain tidak konsisten dan kategori bocor</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi saat satu rumus diam-diam mengubah semesta pembicaraan atau melupakan predikat tipe.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki rumus yang salah nilai kebenarannya akibat domain implisit yang berubah di tengah rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda-tanda domain bocor: predikat tipe $B(y)$ hilang, variabel $x$ dipakai untuk orang sekaligus barang, dan konstanta di luar $D$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan domain terjadi bila himpunan nilai sah variabel tidak sesuai dengan objek yang dirujuk kalimat asli. Sumber: Magnus dkk. (2025), Bab 23.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar setiap variabel dan konstanta dalam rumus. 2) Cek apakah seluruhnya berasal dari domain $D$ yang tertulis. 3) Tambahkan predikat pembatas tipe bila $D$ bersifat campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus $\forall x\,\exists y\,M(x, y)$ untuk 'Setiap siswa meminjam sebuah buku' gagal jika $D$ memuat semua orang dan benda tanpa predikat $S(x)$ dan $B(y)$. Latihan: Perbaiki $\forall x\,(x^2 \ge 0)$ agar tepat untuk klaim 'Setiap bilangan real memiliki kuadrat tak negatif' bila konteksnya di domain kompleks $\mathbb{C}$. Kunci: $\forall x\,(R(x) \to x^2 \ge 0)$ dengan $R(x)$: '$x$ bilangan real' (karena di $\mathbb{C}$, $i^2 = -1 \lt 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penelaahan kekeliruan penalaran (<em>fallacies</em>) umum lebih luas menjadi cakupan <strong>Buku 31</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaudit ulang aturan Bab 2 dalam bentuk daftar periksa kesalahan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan domain selalu cukup jelas dari konteks tanpa menuliskannya di kunci simbolisasi.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan tertukar konektif ∧ dan → di dalam kuantor</h3></summary>

  <p><strong>Catatan:</strong> Mengobati kekeliruan refleks memasangkan $\forall$ dengan $\land$ atau $\exists$ dengan $\to$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala kesalahan konektif utama dan memperbaikinya dalam hitungan detik.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel refleks pasangan kanonik ($\forall \leftrightarrow \to$, $\exists \leftrightarrow \land$); kapan pengecualian benar-benar sah (mis. $\forall x\,P(x) \land Q(x)$ pada domain yang sudah dibatasi tepat ke kelas $A$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam domain umum $D$ yang lebih luas dari kelas subjek $A$, $\forall x\,(A(x) \land B(x))$ selalu terlalu kuat, sedangkan $\exists x\,(A(x) \to B(x))$ selalu terlalu lemah. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lingkari setiap $\forall$ dan $\exists$ beserta konektif utama tepat di dalam kurungnya. 2) Jika terlihat $\forall x\,(A \land B)$ atau $\exists x\,(A \to B)$, segera lakukan uji objek bukan-$A$. 3) Perbaiki sesuai pola Bab 3 dan Bab 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus salah $\exists x\,(M(x) \to L(x))$ untuk 'Ada mahasiswa yang lulus' diperbaiki menjadi $\exists x\,(M(x) \land L(x))$. Latihan: Perbaiki $\forall x\,(G(x) \land B_2(x))$ untuk 'Semua bilangan genap habis dibagi 2' pada $D = \mathbb{Z}$. Kunci: $\forall x\,(G(x) \to B_2(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan terjemahan; aturan deduksi logika dibahas di <strong>Buku 12–13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan temuan Subbab 3.D dan 4.D ke dalam satu protokol koreksi cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti semua $\land$ dengan $\to$ di dalam $\forall$ tanpa mengecek apakah konjungsi itu ada di anteseden.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan arah implikasi pada 'hanya' dan salah letak negasi</h3></summary>

  <p><strong>Catatan:</strong> Menangkap dua sumber kekeliruan halus: membalik panah 'hanya' dan menempelkan $\neg$ di tempat yang keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pembalikan panah 'hanya' serta perbedaan $\neg \forall$ vs $\forall \neg$.</p>
  <h4>Poin bahasan</h4>
  <p>Audit 'Hanya $A$ yang $B$' ($\forall x\,(B(x) \to A(x))$, bukan $A \to B$); audit 'Tidak semua $A$ adalah $B$' ($\neg \forall$, bukan $\forall \neg$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan arah implikasi membalik syarat perlu menjadi syarat cukup, sedangkan salah letak negasi mengubah klaim parsial menjadi klaim universal. Sumber: Epp (2020), Bab 3.2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari kata 'hanya', 'kecuali', dan 'tidak semua' di kalimat asli. 2) Uji rumus terhadap satu contoh tandingan yang diketahui pasti melanggar atau mematuhi aturan. 3) Tukar arah panah atau geser $\neg$ hingga cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya mahasiswa yang boleh masuk lab' salah bila ditulis $\forall x\,(M(x) \to L(x))$ karena artinya semua mahasiswa wajib masuk lab; perbaikan: $\forall x\,(L(x) \to M(x))$. Latihan: Perbaiki $\forall x\,(P(x) \to \neg L(x))$ bila kalimat aslinya adalah 'Tidak semua peserta lulus'. Kunci: $\neg \forall x\,(P(x) \to L(x))$ (atau $\exists x\,(P(x) \land \neg L(x))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penurunan hukum De Morgan multi-kuantor dari <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyaring ulang materi Bab 5 dan Bab 6 sebagai jaring pengaman sebelum Bab 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $\neg \forall x\,P(x)$ sama artinya dengan $\forall x\,\neg P(x)$.</p>

  </details>

  <details>
  <summary><h3>D. Prosedur empat langkah merevisi rumus yang gagal uji</h3></summary>

  <p><strong>Catatan:</strong> Memberikan algoritma koreksi terurut saat terjemahan balik tidak cocok dengan kalimat sumber.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki rumus yang salah secara sistematis tanpa menebak-nebak dari nol.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan koreksi: (1) periksa domain $D$, (2) periksa kuantor dan urutannya, (3) periksa konektif utama ($\to$ vs $\land$) serta arah panah, (4) periksa kurung dan negasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Revisi terstruktur mengisolasi satu lapisan kesalahan sintaksis-semantis pada setiap iterasi agar perbaikan tidak memicu kesalahan baru. Sumber: Hammack (2018), Bab 2.7–2.9.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan terjemahan balik dan tandai bagian yang melenceng. 2) Perbaiki lapisan paling luar dulu (domain → kuantor → konektif → negasi/kurung). 3) Ulangi terjemahan balik setelah tiap revisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberi 'Setiap siswa punya satu buku favorit' dengan rumus salah $\exists y\,\forall x\,(S(x) \to (B(y) \land F(x, y)))$: cek lapisan kuantor → tukar menjadi $\forall x\,(S(x) \to \exists y\,(B(y) \land F(x, y)))$. Latihan: Lapisan mana yang salah pada $\forall x\,(A(x) \land B(x)) \to C(x)$ untuk 'Semua $A$ yang $B$ adalah $C$'? Kunci: Lapisan kurung: kurang tanda kurung luar $\forall x\,((A(x) \land B(x)) \to C(x))$, sehingga $x$ pada $C(x)$ menjadi bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kesalahan pembuktian deduktif berada di <strong>Buku 13</strong> dan <strong>Buku 31</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 15.A–15.C menjadi satu alur perbaikan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh rumus lalu menulis ulang tanpa melacak bagian spesifik mana yang salah.</p>

  </details>

  <details>
  <summary><h3>E. Menulis ulang rumus kaku menjadi bentuk standar yang ringkas</h3></summary>

  <p><strong>Catatan:</strong> Membersihkan rumus hasil terjemahan mentah dari negasi ganda atau tanda kurung berlebih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan rumus terjemahan yang benar secara logis agar lebih jernih dan mudah diaudit.</p>
  <h4>Poin bahasan</h4>
  <p>Penghilangan negasi ganda ($\neg \neg P \to P$), penyeragaman $\neg \exists x\,(A \land \neg B)$ ke $\forall x\,(A \to B)$, dan perapian tanda kurung berlebih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan sintaksis menjaga kesetaraan logis ($\varphi \equiv \psi$) sambil memperkecil jumlah operator dan kurung. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hapus pasangan $\neg \neg$. 2) Geser $\neg$ melewati kuantor jika menghasilkan kalimat positif yang lebih jelas. 3) Cek kesetaraan dengan satu skenario uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\neg \exists x\,(S(x) \land \neg L(x))$ dapat ditulis lebih ringkas dan jelas sebagai $\forall x\,(S(x) \to L(x))$. Latihan: Sederhanakan rumus $\neg \forall x\,(A(x) \to \neg B(x))$ menjadi bentuk eksistensial positif. Kunci: $\exists x\,(A(x) \land B(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk normal preneks (PNF) dan Skolemisasi formal berada di cabang Logika Komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menyiapkan transisi ke latihan bertingkat penuh pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan $\forall x\,(A(x) \to B(x))$ menjadi $\forall x\,(\neg A(x) \land B(x))$ (lupa membalik $\lor$ dan $\land$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terjemahan Bertingkat dan Evaluasi Semantik</h2></summary>

<p><strong>Catatan:</strong> Menguji kelancaran penerjemahan dari kalimat satu kuantor hingga paragraf multi-kuantor dengan rubrik pemeriksaan mandiri.</p>

  <details>
  <summary><h3>A. Paket latihan tingkat 1: kalimat satu kuantor dan negasi</h3></summary>

  <p><strong>Catatan:</strong> Memantapkan kecepatan dan akurasi pada pola dasar Bab 3–6 sebelum naik ke kalimat dua kuantor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan lima variasi kalimat satu kuantor (universal, eksistensial, negatif, hanya) tanpa kesalahan konektif.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan campuran 'Semua', 'Ada', 'Tidak ada', 'Tidak semua', dan 'Hanya'; penggunaan satu kunci simbolisasi kampus bersama; refleksi pola pasangan kanonik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci bersama: $D$ = semua orang; $M(x)$: '$x$ mahasiswa'; $P(x)$: '$x$ peserta seminar'; $L(x)$: '$x$ lulus kuis'; $R(x)$: '$x$ rajin membaca'. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai kata kuantitas dan posisi kata 'tidak'/'hanya'. 2) Pilih pasangan kanonik yang tepat. 3) Tulis rumus, lalu lakukan terjemahan balik singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hanya mahasiswa yang lulus kuis' → $\forall x\,(L(x) \to M(x))$; 'Tidak semua peserta seminar rajin membaca' → $\neg \forall x\,(P(x) \to R(x)) \equiv \exists x\,(P(x) \land \neg R(x))$. Latihan: Terjemahkan dengan kunci yang sama: 'Tidak ada peserta seminar yang tidak lulus kuis'. Kunci: $\neg \exists x\,(P(x) \land \neg L(x))$, setara dengan $\forall x\,(P(x) \to L(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan bukti formal dari premis latihan tersebut (dipelajari di <strong>Buku 13</strong>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pemanasan terpadu dari Bab 3 sampai Bab 6 sebelum naik ke dua kuantor di Subbab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\forall x\,(M(x) \land L(x))$ atau membalik arah implikasi pada kalimat 'Hanya mahasiswa ...'.</p>

  </details>

  <details>
  <summary><h3>B. Paket latihan tingkat 2: kalimat dua kuantor dan relasi biner</h3></summary>

  <p><strong>Catatan:</strong> Melatih penempatan urutan kuantor yang tepat pada kalimat hubungan sosial dan matematika dua variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat berkuantor ganda dengan memperhatikan ketergantungan antar-variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci relasi $K(x, y)$: '$x$ mengenal $y$'; kontras 'Semua orang mengenal seseorang', 'Ada seseorang yang dikenal semua orang', dan 'Tidak ada yang mengenal semua orang'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan cakupan urutan kuantor menentukan apakah saksi $y$ bergantung pada $x$ ($\forall x\,\exists y$) atau berlaku serentak untuk seluruh $x$ ($\exists y\,\forall x$). Sumber: Epp (2020), Bab 3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan berapa entitas berbeda yang terlibat (gunakan $x, y$). 2) Tentukan apakah satu saksi $y$ berlaku bagi semua $x$. 3) Susun kuantor dari kiri ke kanan sesuai urutan ketergantungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Setiap mahasiswa mengenal minimal satu dosen' → $\forall x\,(M(x) \to \exists y\,(D(y) \land K(x, y)))$. Latihan: Terjemahkan 'Ada satu dosen yang mengenal semua mahasiswa' dengan kunci $M(x)$: '$x$ mahasiswa', $D(y)$: '$y$ dosen', $K(y, x)$: '$y$ mengenal $x$'. Kunci: $\exists y\,(D(y) \land \forall x\,(M(x) \to K(y, x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kebenaran formal penukaran kuantor bersarang diulas di <strong>Buku 10</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan keterampilan Bab 9–11 pada satu set soal terstruktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan $\exists y\,(D(y) \to \dots)$ di dalam kalimat eksistensial.</p>

  </details>

  <details>
  <summary><h3>C. Paket latihan tingkat 3: menerjemahkan paragraf pendek multi-aturan</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan tiga hingga empat kalimat yang saling merujuk ke satu kunci simbolisasi bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan paragraf kebijakan singkat tanpa kehilangan rujukan pronomina atau konsistensi domain.</p>
  <h4>Poin bahasan</h4>
  <p>Paragraf kompetisi robotik (peserta, robot, juri, aturan kelulusan); penyatuan domain campuran; verifikasi bahwa tiap kalimat punya satu rumus lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan paragraf menghasilkan himpunan rumus $\{R_1, R_2, \dots, R_k\}$ di atas satu kunci $\mathcal{K} = (D, \mathcal{P}, \mathcal{C})$ bersama. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rancang satu kunci untuk seluruh entitas. 2) Pecah paragraf menjadi kalimat bernomor. 3) Terjemahkan tiap kalimat sambil menjaga konsistensi predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Semua peserta membuat sebuah robot. Hanya robot yang lolos uji keselamatan yang boleh bertanding. Ada peserta yang robotnya tidak lolos.' → (1) $\forall x\,(P(x) \to \exists y\,(B(y) \land M(x, y)))$; (2) $\forall y\,(T(y) \to (B(y) \land S(y)))$; (3) $\exists x\,\exists y\,(P(x) \land B(y) \land M(x, y) \land \neg S(y))$. Latihan: Tuliskan kalimat (4): 'Tidak ada robot yang lolos uji keselamatan yang rusak' dengan $K(y)$: '$y$ rusak'. Kunci: $\neg \exists y\,(B(y) \land S(y) \land K(y))$ (setara $\forall y\,((B(y) \land S(y)) \to \neg K(y))$).</p>
  <h4>Batas Cakupan</h4>
  <p>Validasi formal argumen lintas premis berada di <strong>Buku 13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Bab 13 secara menyeluruh sebagai pemanasan menuju studi kasus Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu huruf variabel $x$ yang berbeda arti antar-kalimat tanpa memperjelas predikat tipenya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan perbandingan dua alternatif terjemahan yang sama-sama sah</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bahwa satu kalimat Bahasa Indonesia sering memiliki lebih dari satu terjemahan ekuivalen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua rumus berbeda (mis. $\neg \exists$ dan $\forall \neg$) sama-sama tepat untuk satu kalimat.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan ekuivalen umum: $\neg \exists x\,(A \land B) \equiv \forall x\,(A \to \neg B)$, $\forall x\,(A \to (B \land C)) \equiv \forall x\,(A \to B) \land \forall x\,(A \to C)$, dan penukaran kuantor sejenis ($\forall x\,\forall y \equiv \forall y\,\forall x$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua rumus $\varphi$ dan $\psi$ disebut <em>ekuivalen logis</em> ($\varphi \equiv \psi$) jika memiliki nilai kebenaran sama pada seluruh model domain $D$. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis kedua alternatif terjemahan berdampingan. 2) Ubah salah satu memakai hukum De Morgan kuantor, definisi implikasi, atau distributif. 3) Bila menghasilkan rumus kedua, keduanya sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada bilangan ganjil yang kelipatan 4': versi A $\neg \exists x\,(G(x) \land K_4(x))$ dan versi B $\forall x\,(G(x) \to \neg K_4(x))$ sama-sama sah. Latihan: Apakah $\forall x\,\forall y\,(x + y = y + x)$ dan $\forall y\,\forall x\,(y + x = x + y)$ ekuivalen logis pada $D = \mathbb{R}$? Kunci: Ya, ekuivalen logis karena dua kuantor universal dapat ditukar urutan dan persamaan bersifat simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian kesetaraan formal dengan pohon semantik atau tabel kebenaran diperdalam di cabang Logika Formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih fleksibilitas membaca jawaban alternatif saat mencocokkan hasil kerja dengan buku teks berbeda.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suatu jawaban salah hanya karena susunan simbolnya berbeda dari kunci jawaban.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membedakan kalimat yang tampak mirip namun berbeda arti</h3></summary>

  <p><strong>Catatan:</strong> Mengasah ketelitian pada pasangan kalimat minimal (<em>minimal pairs</em>) yang hanya beda satu kata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan dan memisahkan makna pasangan kalimat mirip seperti 'hanya' vs 'semua', dan 'tidak semua' vs 'tidak ada'.</p>
  <h4>Poin bahasan</h4>
  <p>Empat pasang kalimat minimal: (1) 'Semua $A$ adalah $B$' vs 'Hanya $A$ yang $B$'; (2) 'Tidak semua' vs 'Tidak ada'; (3) 'Semua $A$ punya $B$' vs 'Ada satu $B$ milik semua $A$'; (4) 'Setiap saat ada' vs 'Ada saat setiap'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan minimal adalah dua kalimat yang hanya berbeda satu kata penanda atau urutan kata, namun menghasilkan rumus dengan nilai kebenaran berbeda pada model pemisah. Sumber: Hammack (2018), Bab 2.7–2.9.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terjemahkan kalimat pertama dan kedua. 2) Bangun satu model kecil (2–3 objek) yang membuat kalimat pertama benar tetapi kalimat kedua salah. 3) Jelaskan kata mana yang memicu perbedaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $D = \{1, 2\}$ dengan $G(x)$: '$x$ genap' dan $P(x)$: '$x$ prima': 'Tidak semua genap prima' benar? Salah ($2$ prima). Pada $D = \{2, 4\}$: 'Tidak semua genap prima' ($\exists x\,(G \land \neg P)$) benar (saksi $4$), sedangkan 'Tidak ada genap prima' ($\neg \exists x\,(G \land P)$) salah (saksi $2$). Latihan: Buat satu model kecil yang memisahkan 'Semua $A$ adalah $B$' dari 'Hanya $A$ yang $B$'. Kunci: $D = \{1, 2\}$ dengan $A = \{1\}$ dan $B = \{1, 2\}$: $\forall x\,(A(x) \to B(x))$ benar, tetapi $\forall x\,(B(x) \to A(x))$ salah (elemen $2$ ada di $B$ tetapi bukan $A$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi model pemisah hingga sederhana, bukan klasifikasi teori model umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan teknis Bab 16 sebelum masuk ke dua bab konteks dunia nyata (Bab 17 dan Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjelaskan perbedaan dua kalimat hanya secara verbal tanpa berani membuat satu contoh himpunan pemisah.</p>

  </details>

  <details>
  <summary><h3>F. Rubrik audit mandiri mutu terjemahan sebelum dipakai</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan daftar periksa lima poin untuk menilai kualitas rumus predikat yang telah dibuat sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil terjemahannya sendiri menggunakan lima kriteria terukur.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria K1 (domain $D$ dan kunci simbolisasi lengkap), K2 (kuantor dan urutan tepat), K3 (konektif utama sesuai $\forall\to$ dan $\exists\land$), K4 (cakupan kurung &amp; rujukan variabel bebas nol), K5 (lolos uji terjemahan balik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu terjemahan dianggap memenuhi standar mutu bila seluruh kriteria K1–K5 berstatus lolos tanpa variabel bebas tak disengaja ($FV(\varphi) = \emptyset$ untuk kalimat tertutup). Sumber: Magnus dkk. (2025), Bab 23–25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa K1–K5 satu per satu. 2) Beri tanda lulus/revisi pada tiap kriteria. 3) Bila ada kriteria gagal, ikuti langkah revisi Subbab 15.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus $\forall x\,(M(x) \to L(x))$ dengan $D$ = semua orang lulus K1–K5; rumus $\forall x\,(M(x) \to L(x)) \land R(x)$ gagal K4 karena $x$ pada $R(x)$ bebas. Latihan: Kriteria mana yang gagal pada rumus $\exists x\,(S(x) \to T(x))$ untuk 'Ada siswa yang telat' dengan kunci $D$ = semua orang? Kunci: Gagal pada K3 (salah konektif utama: seharusnya $\land$, bukan $\to$) dan K5 (terjemahan balik meleset karena objek bukan siswa otomatis membenarkan implikasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Rubrik khusus untuk penerjemahan; audit pembuktian dan kebenaran teoretis murni berada di <strong>Buku 09</strong> dan <strong>Buku 13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai standar mutu yang langsung dipakai dalam Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan variabel bebas (K4) saat menerjemahkan kalimat majemuk panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Soal Cerita Tata Tertib dan Kebijakan Sekolah</h2></summary>

<p><strong>Catatan:</strong> Menerapkan seluruh keterampilan terjemahan untuk memformalkan tata tertib sekolah nyata dan menguji kepatuhan siswa secara objektif.</p>

  <details>
  <summary><h3>A. Membaca dan memilah pasal tata tertib sekolah</h3></summary>

  <p><strong>Catatan:</strong> Mengubah dokumen aturan tertulis sekolah menjadi daftar aturan deklaratif siap simbolisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah pasal wajib ('wajib'), larangan ('dilarang'), izin ('hanya boleh'), dan pengecualian ('kecuali').</p>
  <h4>Poin bahasan</h4>
  <p>Teks contoh 4 pasal tata tertib perpustakaan &amp; laboratorium; pemetaan modalitas aturan sehari-hari ('wajib' → $\forall \to$, 'dilarang' → $\forall \to \neg$ atau $\neg\exists\land$, 'hanya boleh' → arah balik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan sekolah: 'Siswa wajib $B$' $\equiv \forall x\,(S(x) \to B(x))$; 'Siswa dilarang $B$' $\equiv \forall x\,(S(x) \to \neg B(x))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri nomor pasal $T_1, T_2, \dots$. 2) Tandai kata 'wajib', 'dilarang', 'hanya', dan 'kecuali'. 3) Pisahkan ketentuan administrasi non-logis (mis. format nama file) dari aturan perilaku yang dapat diuji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasal $T_1$: 'Semua siswa wajib memakai seragam pada hari Senin' → wajib ($\forall \to$); Pasal $T_2$: 'Siswa dilarang membawa makanan ke laboratorium' → larangan ($\forall \to \neg$). Latihan: Identifikasi jenis aturan dari 'Hanya anggota OSIS yang boleh meminjam kunci ruang rapat'. Kunci: Aturan pembatasan ('hanya'): arah implikasi terbalik $\forall x\,(P(x) \to O(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Logika deontik formal ($OB, PE$) berada di luar cakupan logika orde pertama buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pola Bab 3, 5, 6, dan 7 dalam satu skenario kehidupan sekolah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kalimat larangan 'Siswa dilarang merokok' berarti $\neg \forall x\,(S(x) \to R(x))$ (padahal itu artinya 'tidak semua merokok').</p>

  </details>

  <details>
  <summary><h3>B. Menyusun kunci simbolisasi dan memformalkan empat pasal aturan</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan seluruh pasal ke himpunan rumus $\{T_1, T_2, T_3, T_4\}$ di bawah satu kunci terpadu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis empat pasal tata tertib sekolah sebagai rumus predikat yang konsisten satu sama lain.</p>
  <h4>Poin bahasan</h4>
  <p>Domain $D$ = seluruh warga sekolah (siswa, guru, staf); predikat $S(x)$ siswa, $G(x)$ guru, $U(x)$ berseragam, $M(x)$ membawa makanan ke lab, $O(x)$ anggota OSIS, $K(x)$ meminjam kunci rapat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kebijakan formal $\mathcal{T} = \{T_1, T_2, T_3, T_4\}$ menyatakan syarat kepatuhan penuh bagi seluruh warga sekolah $x \in D$. Sumber: Magnus dkk. (2025), Bab 23–24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $D$ = warga sekolah. 2) Buat predikat untuk tiap peran dan tindakan. 3) Terjemahkan tiap pasal sesuai tipenya (Subbab 17.A). 4) Cek silang tiap simbol tidak bertabrakan arti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T_1: \forall x\,(S(x) \to U(x))$; $T_2: \forall x\,(S(x) \to \neg M(x))$; $T_3: \forall x\,(K(x) \to O(x))$; $T_4$ ('Setiap guru boleh membawa minuman ke lab' / pengecualian ruang): tulis jelas predikat pembedanya. Latihan: Formalkan pasal pengecualian: 'Semua siswa wajib mengikuti upacara kecuali yang sedang sakit' dengan $I(x)$: '$x$ sakit' dan $C(x)$: '$x$ mengikuti upacara'. Kunci: $\forall x\,((S(x) \land \neg I(x)) \to C(x))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan basis data aturan (<em>business rules engine</em>) berada di bidang Rekayasa Perangkat Lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin Bab 13.B (kunci seragam) pada satu dokumen tata tertib utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai domain $D$ = siswa saja sehingga pasal tentang guru atau tamu tidak bisa diwakili.</p>

  </details>

  <details>
  <summary><h3>C. Menguji kasus pelanggaran siswa pada rumus tata tertib</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa apakah seorang siswa konkret memenuhi atau melanggar tiap pasal aturan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi status kepatuhan profil siswa nyata terhadap setiap rumus $T_i$ melalui substitusi konstanta.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga profil uji: Andi (siswa, berseragam, tidak bawa makanan, bukan OSIS, tidak pinjam kunci), Bela (siswa, berseragam, bawa makanan ke lab), Cici (guru, pinjam kunci rapat, bukan OSIS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Individu $c \in D$ <em>melanggar</em> pasal universal $T_i$ jika substitusi $x := c$ membuat matriks implikasi $T_i$ bernilai <em>Salah</em>. Sumber: Epp (2020), Bab 3.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan fakta tiap individu sebagai konjungsi literal. 2) Substitusikan nama individu ke tiap pasal $T_1$–$T_4$. 3) Catat pasal mana yang bernilai <em>Salah</em> (terjadi pelanggaran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Bela ($S(b) \land M(b)$), pasal $T_2: S(b) \to \neg M(b)$ menjadi $T \to F = F$, sehingga Bela melanggar $T_2$. Latihan: Apakah Cici ($G(c) \land K(c) \land \neg O(c)$) melanggar $T_3: \forall x\,(K(x) \to O(x))$? Kunci: Ya, melanggar $T_3$ karena $K(c)$ benar dan $O(c)$ salah ($T \to F = F$); aturan $T_3$ tidak mengecualikan guru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sanksi hukum atau kebijakan disiplin di luar logika formal rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan praktis penerjemahan untuk mendeteksi celah kebijakan (seperti kasus Cici di atas).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap guru otomatis kebal dari aturan 'Hanya anggota OSIS ...' padahal pengecualian itu belum tertulis di pasal.</p>

  </details>

  <details>
  <summary><h3>D. Menemukan aturan yang tumpang tindih atau saling bertentangan</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit dokumen tata tertib untuk mendeteksi kontradiksi terselubung antar-pasal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua pasal yang bertentangan ketika satu profil warga sekolah memenuhi syarat keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh konflik: Pasal $T_3$ ('Hanya anggota OSIS boleh masuk ruang rapat') vs Pasal $T_5$ ('Semua guru wajib masuk ruang rapat') saat ada guru yang bukan OSIS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pasal $T_i$ dan $T_j$ bertentangan pada suatu skenario jika tidak ada nilai kebenaran tindakan yang dapat membenarkan keduanya sekaligus untuk individu tersebut. Sumber: Huth &amp; Ryan (2004), Bab 2.1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari dua pasal yang mengatur tindakan sama ($K(x)$). 2) Bentuk profil individu yang memicu keduanya sekaligus. 3) Bila satu pasal menuntut $K(x)$ dan pasal lain menuntut $\neg K(x)$, catat konflik aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $d$ adalah guru bukan OSIS ($G(d) \land \neg O(d)$), $T_5$ menuntut $K(d)$ benar sedangkan $T_3$ menuntut $K(d)$ salah — kontradiksi! Latihan: Bagaimana memperbaiki $T_3$ ('Hanya anggota OSIS boleh masuk ruang rapat') agar tidak bentrok dengan kewajiban guru ($T_5$)? Kunci: Tambahkan pengecualian guru: $\forall x\,(K(x) \to (O(x) \lor G(x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode resolusi formal untuk deteksi kontradiksi otomatis berada di cabang Logika Komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan semangat uji konsistensi Subbab 12.E pada peraturan sekolah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan konflik aturan tanpa merevisi salah satu pasal.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan simpulan kepatuhan dan rekomendasi revisi aturan</h3></summary>

  <p><strong>Catatan:</strong> Mengembalikan hasil analisis formal kembali ke bahasa pengumuman sekolah yang jelas bagi pembaca awam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hasil uji rumus menjadi simpulan bahasa alami yang tegas dan tidak ambigu.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur laporan singkat: ringkasan pasal formal, daftar pelanggaran terdeteksi, celah/konflik aturan yang ditemukan, serta usulan redaksi pasal revisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Redaksi revisi aturan adalah kalimat Bahasa Indonesia baku yang terjemahan FOL-nya telah bebas kontradiksi pada seluruh kasus uji. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kumpulkan hasil uji Subbab 17.C–17.D. 2) Terjemahkan balik rumus yang sudah direvisi ke Bahasa Indonesia lugas. 3) Pastikan kata 'hanya', 'kecuali', dan 'wajib' dipakai secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Redaksi revisi: 'Hanya anggota OSIS dan guru yang boleh masuk ruang rapat' → $\forall x\,(K(x) \to (O(x) \lor G(x)))$. Latihan: Ubah rumus revisi $\forall x\,((S(x) \land \neg I(x)) \to C(x))$ menjadi satu kalimat tata tertib yang jelas dan mudah dibaca siswa. Kunci: 'Setiap siswa yang tidak sedang sakit wajib mengikuti upacara.'</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata naskah dinas hukum resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan pola kerja yang lebih kompleks untuk kajian kasus puncak Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rekomendasi revisi yang kembali memakai kalimat ambigu seperti 'Umumnya ruang rapat untuk OSIS'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Pengumuman dan Seleksi Beasiswa</h2></summary>

<p><strong>Catatan:</strong> Menguji seluruh keterampilan dari Bab 1–17 pada sebuah pengumuman beasiswa multi-syarat lengkap hingga putusan kelayakan tiap pelamar.</p>

  <details>
  <summary><h3>A. Membaca pengumuman beasiswa dan mengidentifikasi semua syarat</h3></summary>

  <p><strong>Catatan:</strong> Mengekstrak syarat akademik, syarat ekonomi/status, syarat dokumen, dan pengecualian dari satu paragraf pengumuman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah pengumuman beasiswa menjadi syarat wajib ($W$), syarat pilihan/alternatif ($A$), dan syarat gugur otomatis ($G$).</p>
  <h4>Poin bahasan</h4>
  <p>Teks pengumuman beasiswa fiktif: (1) mahasiswa aktif, (2) IPK $\ge 3{,}25$ atau berprestasi nasional, (3) tidak sedang menerima beasiswa lain kecuali tunjangan buku, (4) melengkapi berkas rekomendasi sebelum tenggat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengumuman seleksi memetakan setiap syarat sebagai predikat atas pelamar $x \in D$: kelayakan $L(x)$ berlaku jika dan hanya jika seluruh syarat wajib terpenuhi. Sumber: Rosen (2019), Bab 1.4–1.5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Garis bawahi setiap syarat pada teks pengumuman. 2) Klasifikasikan sebagai wajib ($\land$), alternatif ($\lor$), atau pengecualian ($\neg C \to$). 3) Catat kata 'hanya jika' / 'berhak bila dan hanya bila'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat (2) 'IPK $\ge 3{,}25$ atau juara tingkat nasional' bersifat disjungsi inklusif ($I(x) \lor J(x)$). Latihan: Apakah syarat 'melampirkan surat rekomendasi sebelum tenggat' merupakan syarat wajib ($\land$) atau pilihan ($\lor$)? Kunci: Syarat wajib ($\land$): semua pelamar harus memenuhinya, sehingga ditulis dengan $\exists y\,(R(y) \land M(x, y) \land T(y))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan skor bobot/ranking numerik (AHP/TOPSIS) berada di luar cakupan logika predikat biner.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh alat analisis teks (Bab 1, 6, 7, 8, 9, 12, 13) ke dalam satu proyek puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan klausa pengecualian 'kecuali tunjangan buku' saat mendaftar syarat gugur.</p>

  </details>

  <details>
  <summary><h3>B. Menulis kunci simbolisasi terpadu dan rumus kelayakan penuh</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan seluruh syarat menjadi satu rumus bikondisional utama bagi pelamar beasiswa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rumus kelayakan lengkap $\forall x\,(L(x) \leftrightarrow \dots)$ dengan tanda kurung seimbang.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap: $D$ = semua pendaftar; $M(x)$ mahasiswa aktif; $I(x)$ IPK $\ge 3{,}25$; $J(x)$ juara nasional; $B(x)$ menerima beasiswa lain selain tunjangan buku; $R(x)$ rekomendasi lengkap tepat waktu; $L(x)$ layak lolos.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus kelayakan penuh: $\forall x\,(L(x) \leftrightarrow (M(x) \land (I(x) \lor J(x)) \land \neg B(x) \land R(x)))$. Sumber: Epp (2020), Bab 3.2–3.3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun blok kunci simbolisasi lengkap. 2) Rangkai semua syarat dengan $\land$ dan beri kurung tegas untuk $(I(x) \lor J(x))$. 3) Pasangkan ke $L(x)$ menggunakan $\leftrightarrow$ karena syarat tersebut bersifat perlu sekaligus cukup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika syarat 'tidak menerima beasiswa lain kecuali tunjangan buku' dipecah: $B_u(x)$ menerima beasiswa umum, $B_t(x)$ tunjangan buku, maka syaratnya $\neg(B_u(x) \land \neg B_t(x))$ atau cukup $\neg B(x)$ (bila $B$ didefinisikan khusus non-tunjangan buku). Latihan: Tambahkan syarat 'Hanya warga negara Indonesia ($W(x)$) yang dapat lolos' ke dalam rumus kelayakan penuh. Kunci: $\forall x\,(L(x) \leftrightarrow (W(x) \land M(x) \land (I(x) \lor J(x)) \land \neg B(x) \land R(x)))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi SQL atau skrip Python otomatis untuk seleksi data besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pola bikondisional Bab 8.B, disjungsi Bab 9.A, dan pengecualian Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi kurung pada $(I(x) \lor J(x))$ sehingga prioritas $\land$ membuat $J(x)$ saja cukup meloloskan pelamar non-mahasiswa.</p>

  </details>

  <details>
  <summary><h3>C. Menguji empat profil pelamar beasiswa secara sistematis</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi kelayakan empat kandidat dengan kombinasi fakta berbeda untuk menguji ketepatan rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai kebenaran $L(x)$ tiap pelamar dan menamai syarat persis yang menggugurkan pelamar gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Empat kandidat: Nadia ($M, I, \neg J, \neg B, R$), Raka ($M, \neg I, J, \neg B, R$), Tari ($M, I, \neg J, B, R$), Dimas ($\neg M, I, J, \neg B, R$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi profil pelamar dilakukan dengan substitusi nilai kebenaran tiap predikat atomik ke dalam sisi kanan rumus kelayakan $\forall x\,(L(x) \leftrightarrow \Psi(x))$. Sumber: Magnus dkk. (2025), Bab 24.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis tabel kebenaran ringkas per kandidat untuk $(M, I, J, \neg B, R)$. 2) Evaluasi $(I \lor J)$ terlebih dulu. 3) Hitung konjungsi penuh untuk menentukan nilai $L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Raka: $M=T, (I \lor J)=(F \lor T)=T, \neg B=T, R=T \Rightarrow L(r)=T$ (Lolos berkat jalur prestasi). Tari: $\neg B=F \Rightarrow L(t)=F$ (Gugur karena beasiswa lain). Latihan: Evaluasi kelayakan Nadia dan Dimas berdasarkan rumus Bab 18.B. Kunci: Nadia: $T \land (T \lor F) \land T \land T = T$ (Lolos). Dimas: $F \land (T \lor T) \land T \land T = F$ (Gugur karena bukan mahasiswa aktif).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan penilaian kualitatif esai wawancara di luar predikat yang sudah ditentukan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik uji kasus Bab 17.C pada rumus bikondisional majemuk.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan Dimas karena memiliki IPK tinggi dan juara nasional sambil melupakan syarat $M(d)$.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun kesimpulan seleksi dan audit kejelasan pengumuman</h3></summary>

  <p><strong>Catatan:</strong> Menulis putusan resmi berbasis hasil evaluasi logis dan menyarankan klarifikasi bila ada pasal kabur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat laporan simpulan seleksi yang dapat dipertanggungjawabkan serta menunjuk frasa pengumuman yang berpotensi membingungkan.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan siapa yang lolos/gugur beserta alasan spesifik; deteksi potensi ambiguitas (mis. apakah 'surat rekomendasi dari dosen' boleh lebih dari satu atau tepat satu, apakah tenggat pukul 23.59 WIB inklusif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Putusan seleksi dikatakan transparan bila setiap status $L(c) = F$ disertai minimal satu predikat syarat $P_i(c) = F$ sebagai bukti penggugur. Sumber: Hammack (2018), Bab 2.7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar pelamar lolos dan gugur. 2) Cantumkan alasan penggugur tepat sesuai hasil evaluasi Subbab 18.C. 3) Ajukan daftar klarifikasi singkat untuk frasa ambigu pada pengumuman asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil seleksi: Nadia dan Raka lolos; Tari gugur ($\neg B(t)$ gagal); Dimas gugur ($M(d)$ gagal). Catatan audit: perjelas definisi 'berprestasi nasional' agar tidak kabur. Latihan: Mengapa frasa 'berprestasi tingkat nasional' sebaiknya diperjelas batas waktunya (mis. 'dalam 2 tahun terakhir') dalam pengumuman resmi? Kunci: Agar predikat $J(x)$ tegas bernilai benar atau salah (bivalen) tanpa sengketa penafsiran antara juara lama dan juara baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit kejelasan bahasa logis, bukan prosedur administrasi keuangan kampus.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan kepekaan batas FOL dari Subbab 13.F dengan penyimpulan terstruktur Subbab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak pelamar hanya dengan alasan umum 'tidak memenuhi kriteria' tanpa menyebut syarat mana yang bernilai salah.</p>

  </details>

  <details>
  <summary><h3>E. Menulis ulang rumus kelayakan untuk versi beasiswa bersyarat ganda</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan rumus ketika pengumuman diperluas dengan tambahan kuota atau syarat penulisan ulang bentuk negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan ulang rumus 'siapa saja yang tidak lolos' menggunakan hukum De Morgan tanpa kesalahan tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Negasi dari kelayakan penuh: $\neg L(x) \leftrightarrow (\neg M(x) \lor (\neg I(x) \land \neg J(x)) \lor B(x) \lor \neg R(x))$; latihan menerjemahkan kembali kriteria gugur ke bahasa yang ramah pelamar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria gugur adalah negasi penuh dari syarat lolos: $\forall x\,(\neg L(x) \leftrightarrow (\neg M(x) \lor (\neg I(x) \land \neg J(x)) \lor B(x) \lor \neg R(x)))$. Sumber: Rosen (2019), Bab 1.4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Negasikan kedua sisi bikondisional. 2) Terapkan De Morgan: ubah $\land$ menjadi $\lor$ dan $\lor$ menjadi $\land$ di dalam $(I \lor J)$. 3) Hapus negasi ganda $\neg\neg B(x) \equiv B(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klausa 'tidak memenuhi IPK dan tidak juara nasional' muncul sebagai $(\neg I(x) \land \neg J(x))$, bukan $(\neg I(x) \lor \neg J(x))$. Latihan: Jika syarat '$x$ belum pernah menerima beasiswa' ($B$) diganti menjadi 'minimal satu syarat akademik ($I$ atau $J$) tidak terpenuhi', apakah rumus gugurnya memakai $\land$ atau $\lor$? Kunci: Kriteria gugur akademik memakai $\land$ ($\neg I(x) \land \neg J(x)$), sebab jika hanya salah satu yang gagal, pelamar masih tertolong oleh syarat satunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh bahasan <strong>Buku 11</strong>; langkah deduksi dan pembuktian formal argumen berkuantor dilanjutkan pada <strong>Buku 12–13</strong>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penerjemahan bahasa alami ke rumus predikat langsung dengan kelancaran negasi <strong>Buku 10</strong> dan aturan inferensi <strong>Buku 13</strong>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menegaskan $\neg(I(x) \lor J(x))$ menjadi $\neg I(x) \lor \neg J(x)$ (lupa hukum De Morgan).</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Rujukan buku teks standar internasional dan sumber akses terbuka yang mendasari definisi, notasi, prosedur simbolisasi, serta contoh terhitung pada seluruh 18 bab.</p>

<ul>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (ed. ke-5). Cengage Learning. (Bab 2.1, 3.1–3.3, 4.1)</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (ed. ke-3). Virginia Commonwealth University. https://richardhammack.github.io/BookOfProof/Main.pdf (Bab 1, 2.2, 2.7–2.9, 8)</li>
  <li>Huth, M., &amp; Ryan, M. (2004). <em>Logic in Computer Science: Modelling and Reasoning about Systems</em> (ed. ke-2). Cambridge University Press. (Bab 2.1)</li>
  <li>Magnus, P. D., Button, T., Thomas-Bolduc, A., &amp; Zach, R. (2025). <em>forall x: Calgary</em>. Open Logic Project. https://forallx.openlogicproject.org/ (Bab 23–25)</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill. https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf (Bab 1.1, 1.4, 1.5, 2.3)</li>
</ul>

</details>
