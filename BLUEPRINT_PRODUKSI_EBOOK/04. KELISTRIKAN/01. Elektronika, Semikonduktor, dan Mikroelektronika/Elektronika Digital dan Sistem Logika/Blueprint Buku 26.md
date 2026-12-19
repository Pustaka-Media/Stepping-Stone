<h1>Gerbang Logika Dasar: NAND sebagai Gerbang Universal</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Tabel kebenaran; symbol logic; universal gate (NAND/NOR); XOR untuk parity; implementasi CMOS dan TTL. TIDAK membahas CMOS design detail (dibahas di rumpun Desain IC Digital, VLSI, dan FPGA (Elektronika, Semikonduktor, dan Mikroelektronika))</p>

<details>
<summary><h2>Bab 1: Sinyal Digital, Aras Logika, dan Peta Gerbang Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan perbedaan sinyal analog dan digital, konvensi logika positif serta negatif, dan kedudukan gerbang dasar (NOT, AND, OR, NAND, NOR, XOR, XNOR) dalam arsitektur sistem digital.</p>

  <details>
  <summary><h3>A. Representasi biner dari tegangan analog kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rentang tegangan kontinu ke simbol logika 0 dan 1 menggunakan pita ambang terlarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuantisasi dua aras tegangan (LOW dan HIGH)</li>
    <li>Fungsi daerah transisi terlarang dalam menolak derau</li>
    <li>Representasi gelombang pulsa digital ideal versus riil</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logika 0 (LOW, $V \le V_{IL,max}$), logika 1 (HIGH, $V \ge V_{IH,min}$), dan pita terlarang ($V_{IL,max} \lt V \lt V_{IH,min}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan status logika sinyal $V_{in}$: jika $V_{in} \le V_{IL,max}$ baca sebagai 0; jika $V_{in} \ge V_{IH,min}$ baca sebagai 1; di antara keduanya status tidak terdefinisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem CMOS 5 V standar ($V_{IL,max}=1{,}5\text{ V}$, $V_{IH,min}=3{,}5\text{ V}$), tegangan $0{,}4\text{ V}$ bernilai logika 0, tegangan $4{,}2\text{ V}$ bernilai logika 1, dan tegangan $2{,}5\text{ V}$ berada di daerah terlarang. Latihan: klasifikasikan sinyal $1{,}2\text{ V}$, $2{,}8\text{ V}$, dan $3{,}9\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi sinyal tegangan biner tunggal; tidak mencakup modulasi digital pita lebar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembahasan margin derau dan spesifikasi tegangan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setengah dari $V_{CC}$ ($2{,}5\text{ V}$) adalah batas sakelar ideal yang selalu aman untuk masukan gerbang.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi logika positif versus logika negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan fungsi gerbang fisik saat konvensi penandaan aktif-tinggi (active-high) ditukar menjadi aktif-rendah (active-low).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi logika positif: HIGH = 1, LOW = 0</li>
    <li>Definisi logika negatif: LOW = 1, HIGH = 0</li>
    <li>Dualitas fungsi AND/OR di antara kedua konvensi</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penanda sinyal aktif-rendah memakai garis atas ($\overline{RESET}$) atau akhiran _N / _L, sedangkan aktif-tinggi tanpa tanda negasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk berpindah dari konvensi positif ke negatif, tukar 0 dan 1 pada tabel tegangan sehingga gerbang AND positif berubah menjadi gerbang OR negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gerbang 7408 (AND positif: output HIGH hanya jika A=HIGH dan B=HIGH), bila dibaca dengan logika negatif, output LOW terjadi jika A=LOW atau B=LOW — persis fungsi gerbang OR negatif. Latihan: tentukan padanan negatif bagi gerbang 7432 (OR positif).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pemetaan logika pada gerbang kombinasional dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teknik bubble-pushing pada Bab 6 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sinyal aktif-rendah langsung ke masukan gerbang aktif-tinggi tanpa membalik makna logikanya.</p>
  </details>

  <details>
  <summary><h3>C. Taksonomi tujuh gerbang logika dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan ketujuh gerbang logika standar berdasarkan jumlah masukan, operasi dasar, dan sifat keuniversalannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok dasar: NOT, AND, OR</li>
    <li>Kelompok universal: NAND, NOR</li>
    <li>Kelompok eksklusif (paritas): XOR, XNOR</li>
    <li>Rujukan: Tocci, Widmer, &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masukan ($A, B$), keluaran ($Y$), operator NOT ($\overline{A}$), AND ($A\cdot B$), OR ($A+B$), dan XOR ($A \oplus B$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi gerbang dari ekspresi keluarannya: $Y=\overline{A}$ (NOT), $Y=AB$ (AND), $Y=A+B$ (OR), $Y=\overline{AB}$ (NAND), $Y=\overline{A+B}$ (NOR), $Y=A\oplus B$ (XOR), $Y=\overline{A\oplus B}$ (XNOR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pasangan masukan $(A,B) = (1,0)$, keluaran AND=0, OR=1, NAND=1, NOR=0, XOR=1, dan XNOR=0. Latihan: susun satu baris lengkap keluaran ketujuh gerbang untuk $(A,B) = (1,1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar menyeluruh tanpa rincian transistor internal.</p>

  <h4>Keterkaitan</h4>
  <p>Setiap kelompok dirinci mendalam pada Bab 4 hingga Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan simbol XOR dan OR atau melupakan gelembung inversi pada keluaran NAND/NOR.</p>
  </details>

  <details>
  <summary><h3>D. Rangkaian kombinasional versus rangkaian sekuensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sistem berbasis gerbang kombinasional murni dari rangkaian sekuensial yang memiliki memori keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluaran kombinasional hanya bergantung pada masukan saat ini</li>
    <li>Pengenalan konsep umpan balik dan elemen penyimpan (latch/flip-flop)</li>
    <li>Posisi buku ini pada fondasi kombinasional</li>
    <li>Rujukan: Harris &amp; Harris (2022), Digital Design and Computer Architecture</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kombinasional $Y(t) = f(X(t))$, versus sekuensial $Y(t) = f(X(t), Q(t))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah diagram memiliki jalur umpan balik dari keluaran ke masukan tanpa melewati elemen waktu; bila tidak ada, rangkaian bersifat kombinasional murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah dekoder alamat 3-ke-8 menggunakan gerbang AND dan NOT tanpa umpan balik sehingga keluaran berubah langsung setelah tunda propagasi (kombinasional). Latihan: klasifikasikan pencacah biner dan penjumlah penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku ini berfokus penuh pada gerbang logika kombinasional; rancangan flip-flop dan FSM dibahas pada buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan batas cakupan seluruh Bab 2 hingga Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rangkaian kombinasional mampu mengingat nilai masukan sebelumnya setelah masukan kembali ke nol.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi nyata gerbang logika dalam otomasi dan komputer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan kendali sakelar dan dekode alamat menjadi fungsi gerbang logika sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem interlocking pengaman mesin (logika AND)</li>
    <li>Detektor gangguan multipel (logika OR)</li>
    <li>Pengecekan paritas transmisi data (logika XOR)</li>
    <li>Rujukan: Kleitz (2012), Digital Electronics: A Practical Approach</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel sensor ($S_1, S_2$), aktuator/indikator ($L$), dan syarat aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan kalimat spesifikasi: kata 'dan sekaligus' menjadi AND, 'salah satu atau keduanya' menjadi OR, serta 'hanya salah satu' menjadi XOR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pres hanya boleh bergerak ($M=1$) bila pintu tertutup ($P=1$) dan dua tombol tangan ditekan ($T_1=1, T_2=1$): $M = P \cdot T_1 \cdot T_2$. Latihan: tuliskan fungsi alarm ($A=1$) bila suhu tinggi ($H=1$) atau tekanan lebih ($Pr=1$), kecuali mode perawatan aktif ($S=1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Translasi spesifikasi logika sederhana sebelum penyederhanaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke penyusunan tabel kebenaran Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung merangkai kabel sensor ke gerbang tanpa mendefinisikan apakah sensor aktif-tinggi atau aktif-rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tabel Kebenaran dan Ekspresi Boolean Formal</h2></summary>

<p><strong>Catatan:</strong> Tabel kebenaran adalah spesifikasi paling tegas dari perilaku gerbang logika. Bab ini membahas konstruksi sistematis tabel $2^n$ baris, bentuk kanonik minterm/maxterm, serta konversi bolak-balik menuju ekspresi Boolean.</p>

  <details>
  <summary><h3>A. Konstruksi tabel kebenaran untuk $n$ variabel masukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun seluruh $2^n$ kombinasi biner unik secara berurutan tanpa baris terlewat atau ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan biner standar dari $0$ hingga $2^n - 1$</li>
    <li>Aturan pergantian bit LSB, bit tengah, dan MSB</li>
    <li>Penggunaan nilai don't-care ($X$)</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah variabel ($n$), jumlah baris ($N = 2^n$), indeks baris desimal ($m_i$), dan status bebas ($X$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat $n$ kolom masukan. Pada kolom kanan (LSB) tukar 0,1 setiap baris; kolom kedua tukar tiap 2 baris; kolom ke-$k$ tukar tiap $2^{k-1}$ baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$ variabel $(A,B,C)$, terdapat $2^3 = 8$ baris dari $(0,0,0)$ sampai $(1,1,1)$. Jika suatu kondisi mustahil terjadi (misal tombol maju dan mundur ditekan fisik bersamaan), isi kolom output dengan $X$. Latihan: susun daftar indeks baris 4 variabel yang memiliki tepat dua angka 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fungsi logika biner dua-nilai dengan ekstensi praktis simbol don't-care.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada seluruh pembuktian kesetaraan gerbang di Bab 6–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kombinasi biner secara acak sehingga baris tertentu terduplikasi dan kombinasi lain terlewat.</p>
  </details>

  <details>
  <summary><h3>B. Minterm dan bentuk kanonik Sum-of-Products (SOP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ekspresi Sum-of-Products kanonik dari seluruh baris bernilai keluaran 1 pada tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi minterm ($m_i$): variabel 1 ditulis asli, 0 ditulis komplemen</li>
    <li>Penulisan ringkas $\sum m(\dots)$</li>
    <li>Konversi langsung SOP ke dua lapis gerbang AND-OR</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minterm ($m_i$), indeks desimal baris keluaran 1, dan notasi sigma ($\sum m$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil semua baris dengan $Y=1$. Untuk setiap baris, buat suku perkalian semua variabel (negasikan variabel bernilai 0). Jumlahkan seluruh suku tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $Y(A,B,C) = \sum m(1, 3, 6)$, maka ekspresi SOP kanonik ialah $Y = \overline{A}\overline{B}C + \overline{A}BC + AB\overline{C}$. Pengujian baris 3 ($A=0,B=1,C=1$) memberi $0 + 1 + 0 = 1$. Latihan: tuliskan SOP kanonik untuk $\sum m(0, 2, 5, 7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk kanonik sebelum minimasi aljabar atau peta Karnaugh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemetaan langsung SOP ke jaringan NAND-NAND di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menegasikan variabel bernilai 1 saat membentuk minterm (tertukar dengan aturan maxterm).</p>
  </details>

  <details>
  <summary><h3>C. Maxterm dan bentuk kanonik Product-of-Sums (POS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ekspresi Product-of-Sums kanonik dari seluruh baris bernilai keluaran 0 pada tabel kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi maxterm ($M_i$): variabel 0 ditulis asli, 1 ditulis komplemen</li>
    <li>Penulisan ringkas $\prod M(\dots)$</li>
    <li>Hubungan komplemen antara $\sum m$ dan $\prod M$</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maxterm ($M_i$), indeks desimal baris keluaran 0, dan notasi produk ($\prod M$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil semua baris dengan $Y=0$. Untuk setiap baris, buat suku penjumlahan semua variabel (negasikan variabel bernilai 1). Kalikan seluruh suku tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fungsi yang sama $Y = \sum m(1, 3, 6)$, indeks sisanya ialah $\prod M(0, 2, 4, 5, 7)$. Contoh maxterm $M_2$ ($0,1,0$) ialah $(A+\overline{B}+C)$ yang bernilai 0 tepat saat $(0,1,0)$. Latihan: konversi $\sum m(1, 5, 7)$ menjadi bentuk $\prod M$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk kanonik POS untuk sintesis logika dua tingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemetaan langsung POS ke jaringan NOR-NOR di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan indeks baris keluaran 1 ke dalam notasi produk maxterm.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi kesetaraan dua rangkaian dengan tabel kebenaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara matematis apakah dua rangkaian gerbang berbeda memiliki fungsi logika yang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi kolom per kolom untuk semua $2^n$ kombinasi</li>
    <li>Uji nilai keluaran pada kasus batas (all-0 dan all-1)</li>
    <li>Kelebihan bukti tabel kebenaran untuk $n \le 4$</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi pertama ($Y_1$), ekspresi kedua ($Y_2$), dan syarat kesetaraan ($Y_1 \equiv Y_2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu tabel gabungan berisi kolom masukan, variabel antara, kolom $Y_1$, dan kolom $Y_2$. Dua rangkaian ekuivalen bila dan hanya bila seluruh baris memenuhi $Y_1 = Y_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kesetaraan $Y_1 = \overline{A+B}$ terhadap $Y_2 = \overline{A}\cdot\overline{B}$: untuk $(0,0)$ keduanya 1; untuk $(0,1), (1,0), (1,1)$ keduanya 0. Karena keempat baris cocok, $Y_1 \equiv Y_2$. Latihan: buktikan $A + \overline{A}B \equiv A + B$ lewat tabel 4 baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Paling efisien untuk jumlah masukan kecil ($n \le 5$).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk memverifikasi seluruh konversi NAND/NOR di Bab 8–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua rangkaian ekuivalen hanya setelah menguji 2 dari 8 kombinasi masukan.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi prioritas operator Boolean dan penggunaan tanda kurung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi ekspresi Boolean majemuk dengan urutan prioritas operator yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan prioritas: Kurung, NOT, AND, XOR, OR</li>
    <li>Perbedaan $\overline{A \cdot B}$ terhadap $\overline{A} \cdot \overline{B}$</li>
    <li>Penggunaan garis atas penuh (vinculum) untuk kejelasan</li>
    <li>Rujukan: Tocci, Widmer, &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki evaluasi operator dalam aljabar Boolean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dari dalam tanda kurung terlebih dahulu, lanjutkan negasi lokal ($\overline{A}$), lalu AND ($AB$), kemudian OR ($A+B$), dan terakhir negasi garis penuh di atas kelompok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(A,B,C)=(1,0,1)$, ekspresi $A + B\cdot\overline{C}$ dihitung sebagai $1 + (0\cdot 0) = 1$, bukan $(1+0)\cdot 0 = 0$. Sedangkan $\overline{A\cdot B}$ bernilai $\overline{0}=1$, berbeda dari $\overline{A}\cdot\overline{B}=0\cdot 1 = 0$. Latihan: evaluasi $\overline{(A+B)\cdot \overline{C}}$ untuk $(0,1,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi aljabar Boolean standar buku teks.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan pembacaan rumus sebelum menggambar skematik di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua garis negasi terpisah $\overline{A}\cdot\overline{B}$ menjadi satu garis atas utuh $\overline{AB}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Simbol Logika Standar: ANSI/IEEE 91-1984 dan IEC 60617</h2></summary>

<p><strong>Catatan:</strong> Insinyur digital membaca skematik dari berbagai pabrikan dan negara. Bab ini membandingkan simbol bentuk distinktif klasik ANSI/IEEE dengan simbol kotak seragam IEC 60617 agar pembaca bebas salah tafsir saat membaca lembar data IC.</p>

  <details>
  <summary><h3>A. Simbol bentuk distinktif ANSI/IEEE 91-1984</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menggambar secara akurat ketujuh gerbang logika menggunakan simbol bentuk lengkung/datar klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri geometri: AND (belakang datar, depan lengkung), OR (belakang cekung, depan lancip)</li>
    <li>Penambahan gelembung inversi (bubble) untuk NOT, NAND, NOR, XNOR</li>
    <li>Standar skematik Amerika Utara dan mayoritas datasheet TI</li>
    <li>Rujukan: IEEE (1984), Std 91-1984 / ANSI/IEEE Std 91a-1991</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol distinktif, gelembung inversi (inversion bubble), dan garis penghubung masukan/keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas kurva jelas: gerbang OR memiliki sisi masukan melengkung masuk, sedangkan gerbang AND memiliki sisi masukan lurus vertikal. Beri lingkaran kecil tepat di ujung keluaran untuk inversi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IC 74HC00, keempat gerbang digambar sebagai empat simbol AND dengan gelembung inversi di keluaran (NAND). Pin 1 dan 2 menjadi masukan, pin 3 menjadi keluaran. Latihan: gambarkan simbol ANSI/IEEE untuk gerbang XNOR 2-masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup simbol gerbang kombinasional dasar tanpa register kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada seluruh diagram konversi Bab 8–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar gelembung inversi terlepas jauh atau terlalu kecil hingga menyerupai titik sambung.</p>
  </details>

  <details>
  <summary><h3>B. Simbol kotak seragam IEC 60617 (Dependency Notation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca simbol kotak persegi panjang IEC menggunakan penanda fungsi &amp;, &gt;=1, =1, dan tanda segitiga polaritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanda AND (&amp;), OR (≥1), XOR (=1), dan XNOR (=1 dengan inversi)</li>
    <li>Penggunaan indikator segitiga kecil (polarity indicator) untuk aktif-rendah</li>
    <li>Penggunaan luas pada dokumentasi Eropa dan standar IEC</li>
    <li>Rujukan: IEC 60617 (Graphical Symbols for Diagrams, ed. 2012)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Qualifying symbol (&amp;, ≥1, =1, 1) di dalam kotak persegi panjang standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan simbol di dalam kotak: 1 berarti buffer/NOT, &amp; berarti AND/NAND, ≥1 berarti OR/NOR, dan =1 berarti XOR (jumlah masukan bernilai 1 adalah ganjil — atau tepat 1 untuk 2 masukan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kotak berlabel &amp; dengan indikator polaritas/lingkaran di kanan mewakili gerbang NAND (ekuivalen 74HC00). Kotak berlabel =1 tanpa lingkaran mewakili gerbang XOR (ekuivalen 74HC86). Latihan: terjemahkan kotak berlabel ≥1 dengan lingkaran di kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas gerbang dasar; notasi ketergantungan bus kompleks (G, C, M) di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas literasi pembacaan lembar data lintas-standar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tanda =1 pada gerbang XOR 3-masukan berarti hanya tepat satu masukan bernilai 1 (di IEC, paritas ganjil sering ditulis =1 atau 2k+1).</p>
  </details>

  <details>
  <summary><h3>C. Simbol alternatif De Morgan (Active-Low Input Gates)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar bentuk alternatif gerbang NAND sebagai OR bermasukan aktif-rendah dan gerbang NOR sebagai AND bermasukan aktif-rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>NAND ≡ OR dengan bubble di masukan (inverted-input OR)</li>
    <li>NOR ≡ AND dengan bubble di masukan (inverted-input AND)</li>
    <li>Alasan peningkatan keterbacaan skematik (bubble matching)</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol ekuivalen De Morgan dan prinsip pencocokan gelembung (bubble-to-bubble matching).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pembacaan skematik cepat, kenali simbol OR bermasukan gelembung sebagai NAND fisik dan AND bermasukan gelembung sebagai NOR fisik; penurunan aljabar De Morgan dan latihan bubble-pushing lengkap dibahas pada Bab 14A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sinyal aktif-rendah FAULT_A_N dan FAULT_B_N masuk ke gerbang NAND 74HC00 untuk menghasilkan sinyal aktif-tinggi ALARM, menggambar 74HC00 sebagai OR bermasukan gelembung langsung memperlihatkan bahwa ALARM=1 bila salah satu gangguan aktif! Latihan: gambar bentuk alternatif gerbang NOR 2-masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencocokan visual skematik tanpa mengubah chip fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan secara sistematis pada Bab 14 (bubble-pushing).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira simbol OR bermasukan gelembung membutuhkan IC khusus yang berbeda dari IC NAND 74HC00.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi penandaan pin, daya ($V_{CC}$, GND), dan gerbang tak terpakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca penomoran pin paket DIP-14/SOIC-14 serta memahami penanganan masukan gerbang yang tidak digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi standar pin daya (pin 14 = $V_{CC}$, pin 7 = GND pada DIP-14 klasik)</li>
    <li>Simbol daya tersembunyi (hidden power pins) pada CAD skematik</li>
    <li>Kewajiban mengikat masukan CMOS tak terpakai ke $V_{CC}$ atau GND</li>
    <li>Rujukan: Texas Instruments SDYA009, CMOS Unused Inputs Guide (2018)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nomor pin ($1\dots 14$), suplai ($V_{CC}$/$V_{DD}$), dan ground (GND/$V_{SS}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara eksplisit pin daya tersembunyi ($V_{CC}$ = pin 14, GND = pin 7 pada DIP-14 standar) dan beri label terminasi pada skematik; rincian kelistrikan pengikatan masukan tak terpakai CMOS serta resistor pull-up TTL dibahas lengkap pada Bab 13D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>IC 74HC00 memiliki 4 gerbang NAND; bila hanya 3 dipakai, pin 12 dan 13 pada gerbang keempat wajib dihubungkan ke GND (atau $V_{CC}$) sedangkan pin 11 (keluaran) dibiarkan terbuka. Latihan: tentukan koneksi aman untuk pin tak terpakai pada 74HC04.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik skematik papan sirkuit untuk gerbang seri 74xx.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah lonjakan konsumsi arus statis yang dibahas pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan masukan gerbang CMOS yang menganggur mengambang (floating) di udara.</p>
  </details>

  <details>
  <summary><h3>E. Konvensi penamaan net dan label referensi skematik (U1A, U1B)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan skematik multi-gerbang secara rapi menggunakan sub-unit referensi dan nama sinyal bermakna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan satu IC 4-gerbang menjadi simbol U1A, U1B, U1C, U1D</li>
    <li>Aturan konsistensi akhiran _N atau garis atas untuk aktif-rendah</li>
    <li>Menghindari tabrakan nama net antar-lembar skematik</li>
    <li>Rujukan: IEEE / IPC-2612 Schematic Documentation Standard (2015)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Designator komponen (U1A–U1D), label sinyal (CLK, EN_N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan nama fungsional yang menggambarkan kondisi saat sinyal aktif (MOTOR_EN, RESET_N) bukan sekadar kode pin (NET12).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dekoder 74HC00 U2, gerbang U2A berfungsi sebagai pembalik EN_N menjadi EN, sedangkan U2B menggabungkan EN dengan DATA. Penamaan ini langsung menjelaskan maksud desainer. Latihan: perbaiki nama net N0045 pada satu rangkaian alarm.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi dokumentasi rekayasa elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah verifikasi rangkaian pada Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sinyal aktif-rendah dan aktif-tinggi tanpa penanda sehingga memicu bug logika saat perakitan atau pemrograman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gerbang NOT, Buffer, dan Buffer Tiga-Keadaan (Tri-State)</h2></summary>

<p><strong>Catatan:</strong> Gerbang satu masukan adalah blok paling sederhana sekaligus sangat krusial untuk membalik logika, menguatkan arus penggerak (fan-out), memperbaiki kemiringan tepi sinyal (Schmitt trigger), serta berbagi jalur bus data (tri-state).</p>

  <details>
  <summary><h3>A. Gerbang NOT (Inverter) dan hukum involusi ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis fungsi inverter tunggal dan pembatalan dua inverter seri menggunakan hukum involusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kebenaran inverter (0→1, 1→0)</li>
    <li>Hukum involusi $\overline{\overline{A}} = A$</li>
    <li>Fungsi tunda buatan dari rantai inverter genap</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masukan ($A$), keluaran ($Y = \overline{A}$), dan jumlah inverter seri ($k$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $k$ genap, keluaran logika sama dengan masukan ($Y = A$) namun tertunda $k \cdot t_{pd}$. Jika $k$ ganjil, keluaran terbalik ($Y = \overline{A}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga inverter 74HC04 seri ($t_{pd} = 8\text{ ns}$ per gerbang) menerima sinyal $A = 1$: keluaran akhir ialah $Y = 0$ dengan total waktu tunda $3 \times 8 = 24\text{ ns}$. Latihan: berapa keluaran dan tunda jika dirangkai 4 inverter seri?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan osilator cincin frekuensi tinggi (ring oscillator).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam metode penyederhanaan bubble-pushing Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus sepasang inverter seri tanpa memeriksa apakah pasangan tersebut sengaja dipakai sebagai penunda waktu.</p>
  </details>

  <details>
  <summary><h3>B. Buffer digital non-inverting untuk penguatan arus (fan-out)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapan sebuah sinyal lemah memerlukan buffer non-inverting guna menggerakkan banyak beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi logika identitas ($Y = A$)</li>
    <li>Peningkatan kapasitas arus sumber/tenggelam ($I_{OH}, I_{OL}$)</li>
    <li>Pengurangan pengaruh kapasitansi kabel panjang</li>
    <li>Rujukan: Texas Instruments SN74HC34 / SN74LS07 Datasheet (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus keluaran maksimum buffer ($I_{OL,max}$) dan arus masukan satu beban ($I_{IL}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang buffer ketika total arus beban melebihi kemampuan gerbang penggerak: $\sum I_{beban} \gt I_{OL,max}$ atau total kapasitansi melampaui spesifikasi tunda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal clock keluaran mikrokontroler hanya sanggup menggerakkan $4\text{ mA}$ tetapi harus mencabangkan sinyal ke 12 beban yang total menarik $10\text{ mA}$; menambahkan buffer 74HC244 ($I_{OL}=6\text{ mA}$ per kanal) membagi cabang menjadi 2 grup aman masing-masing $5\text{ mA}$. Latihan: hitung jumlah buffer paralel yang dibutuhkan untuk beban $18\text{ mA}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada buffer logika standar; bukan penguat arus analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi perhitungan fan-out Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap buffer tidak mengubah waktu tunda propagasi rangkaian.</p>
  </details>

  <details>
  <summary><h3>C. Inverter dan buffer Schmitt Trigger untuk pembersihan derau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih gerbang Schmitt trigger (seperti 74HC14) untuk mengubah sinyal lambat atau berderau menjadi gelombang kotak bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan ambang naik ($V_{T+}$) dan ambang turun ($V_{T-}$)</li>
    <li>Pita histeresis $\Delta V_T = V_{T+} - V_{T-}$</li>
    <li>Penghilangan pantulan tombol mekanis (debouncing)</li>
    <li>Rujukan: Texas Instruments SN74HC14 Datasheet (2022)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang positif ($V_{T+}$), ambang negatif ($V_{T-}$), dan lebar histeresis ($V_H = V_{T+} - V_{T-}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tegangan derau puncak-ke-puncak ($V_{noise,pp}$) lebih kecil dari pita histeresis ($V_{noise,pp} \lt V_H$) agar keluaran tidak mengalami osilasi ganda saat transisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 74HC14 ($V_{CC}=5\text{ V}$), nilai tipikal ialah $V_{T+}=2{,}9\text{ V}$ dan $V_{T-}=2{,}0\text{ V}$ sehingga $V_H = 0{,}9\text{ V}$. Sinyal sensor sinus berderau $0{,}3\text{ V}_{pp}$ tidak memicu transisi palsu saat melewati daerah ambang. Latihan: bandingkan respons dengan 74HC04 standar yang tanpa histeresis.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi pengkondisian sinyal digital lambat.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pelanggaran batas waktu naik/turun ($t_r, t_f$) pada Bab 18 dan Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumpankan keluaran RC lambat tombol tekan langsung ke inverter biasa sehingga memicu lonjakan arus tembak dan pulsa ganda.</p>
  </details>

  <details>
  <summary><h3>D. Buffer tiga-keadaan (Tri-State) dan berbagi jalur bus data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang bus data bersama menggunakan buffer tri-state (keadaan 0, 1, dan Hi-Z) tanpa terjadi tabrakan keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keadaan impedansi tinggi (Hi-Z)</li>
    <li>Sinyal kontrol output enable (OE / OE_N)</li>
    <li>Bahaya bus contention bila dua buffer aktif bersamaan</li>
    <li>Rujukan: Tocci, Widmer, &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga keadaan keluaran: LOW (0), HIGH (1), dan High-Impedance (Hi-Z / terputus elektrik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur dekode kontrol agar pada setiap saat paling banyak tepat satu buffer berstatus aktif (OE=1 atau OE_N=0), sementara semua buffer lain berada di status Hi-Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua sumber data $D_1, D_2$ berbagi satu jalur BUS lewat 74HC125 (OE_N aktif-rendah). Ketika SEL=0, gerbang 1 aktif (OE1_N=0) dan gerbang 2 Hi-Z (OE2_N=1); saat SEL=1, kondisi dibalik. Jika kedua OE_N sama-sama 0 dengan $D_1=1, D_2=0$, terjadi arus hubung singkat berbahaya. Latihan: buat tabel kebenaran 3-baris kontrol SEL.</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur bus paralel dasar tanpa protokol arbitrase kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa dua keluaran push-pull biasa tidak boleh disambung paralel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran dua gerbang AND biasa secara langsung ke satu kabel tanpa tri-state atau open-drain.</p>
  </details>

  <details>
  <summary><h3>E. Keluaran Open-Drain / Open-Collector dan resistor pull-up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang resistor pull-up pada gerbang open-collector/open-drain untuk logika wired-AND.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan push-pull versus open-drain/open-collector</li>
    <li>Mekanisme wired-AND saat beberapa keluaran disatukan</li>
    <li>Kompromi kecepatan naik terhadap konsumsi daya statis</li>
    <li>Rujukan: Texas Instruments SLVA689, Pull-Up Resistor Calculation (2015)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor pull-up minimum ($R_{p,min}$), maksimum ($R_{p,max}$), dan kapasitansi bus ($C_b$, pF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konsep logika wired-AND: keluaran bersama bernilai LOW bila minimal satu driver menarik ke LOW. Untuk rentang transisi 30%–70% (standar I2C UM10204, $\ln(0{,}7/0{,}3) \approx 0{,}8473$), batas atas resistansi pull-up memenuhi $t_r \approx 0{,}8473 R_p C_b$, sedangkan batas bawah DC mengikuti $R_{p,min} = (V_{CC} - V_{OL,max})/I_{OL,max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai ilustrasi cepat pada bus 5 V ($V_{OL,max}=0{,}4\text{ V}$, $I_{OL,max}=4\text{ mA}$, $C_b=50\text{ pF}$, $t_{r,max}=300\text{ ns}$ pada 30%–70%): $R_{p,min} = 1{,}15\text{ k}\Omega$ dan $R_{p,max} = 7{,}08\text{ k}\Omega$ sehingga dipilih $4{,}7\text{ k}\Omega$. Rincian arus DC TTL dibahas di Bab 17B dan perilaku kapasitif dinamis CMOS di Bab 18C. Latihan: tuliskan ekspresi logika wired-AND untuk tiga keluaran aktif-rendah.</p>

  <h4>Batas Cakupan</h4>
  <p>Antarmuka sinyal digital kecepatan rendah-menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan langsung dalam translasi level tegangan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor pull-up pada gerbang 74LS05 atau 74HC05 sehingga keluarannya tidak pernah mencapai logika HIGH.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gerbang AND dan OR: Operasi Logika dan Sifat Aljabar</h2></summary>

<p><strong>Catatan:</strong> Gerbang AND dan OR membentuk dasar operasi konjungsi dan disjungsi aljabar Boolean. Bab ini membahas sifat aljabar identitas, komutatif, asosiatif, distributif, dan penyerapan yang mendasari penyederhanaan rangkaian.</p>

  <details>
  <summary><h3>A. Gerbang AND: fungsi konjungsi, masking, dan gating sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan gerbang AND sebagai gerbang pengatur (enable/disable) aliran pulsa sinyal digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kebenaran AND: keluaran 1 hanya jika seluruh masukan 1</li>
    <li>Penggunaan satu masukan sebagai kontrol ENABLE</li>
    <li>Operasi bitwise AND masking pada bus data</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi $Y = A \cdot B$, elemen identitas (1), dan elemen pemaksa/annihilator (0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang sinyal data di $A$ dan kontrol EN di $B$: bila EN=1, maka $Y = A$; bila EN=0, maka $Y = 0$ (sinyal terblokir).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal detak CLK masuk ke gerbang AND bersama EN. Ketika EN=1 selama 4 siklus clock, tepat 4 pulsa muncul di keluaran; ketika EN=0, keluaran tertahan rendah. Latihan: gunakan operasi AND mask untuk mengambil 4 bit bawah dari byte 10110110.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas fungsi logika gating ideal tanpa analisis glitch tepi clock.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam seleksi kanal dan pembandingan dengan NAND Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan EN ke keluaran AND tanpa sinkronisasi sehingga memicu pulsa sempit terpotong (runt pulse).</p>
  </details>

  <details>
  <summary><h3>B. Gerbang OR: fungsi disjungsi dan penggabungan interupsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang penggabung sinyal peringatan aktif-tinggi menggunakan gerbang OR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kebenaran OR: keluaran 1 jika minimal satu masukan 1</li>
    <li>Penggunaan masukan 0 sebagai nilai netral</li>
    <li>Penggabungan beberapa sumber interupsi/alarm</li>
    <li>Rujukan: Tocci, Widmer, &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi $Y = A + B$, elemen identitas (0), dan elemen pemaksa (1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan $k$ sinyal aktif-tinggi ke gerbang OR $k$-masukan: $Y = S_1 + S_2 + \dots + S_k$. Keluaran aktif segera saat salah satu sumber aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga sensor asap ($S_1, S_2, S_3$) aktif-tinggi masuk ke gerbang OR 3-masukan. Hanya saat ketiganya 0 alarm mati ($Y=0$); selain itu (7 kombinasi) alarm aktif. Latihan: tuliskan nilai keluaran bila $S_1$ tertahan rusak pada logika 1 permanen.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika kombinasi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan operasi NOR pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan dua sinyal alarm aktif-rendah ke gerbang OR biasa padahal yang dibutuhkan adalah gerbang AND (atau OR bermasukan gelembung/NAND).</p>
  </details>

  <details>
  <summary><h3>C. Hukum identitas, null, idempoten, dan komplemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi Boolean redundan secara langsung menggunakan aksioma dasar aljabar switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas: $A \cdot 1 = A$ dan $A + 0 = A$</li>
    <li>Null/dominasi: $A \cdot 0 = 0$ dan $A + 1 = 1$</li>
    <li>Idempoten: $A \cdot A = A$ dan $A + A = A$</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma aljabar switching Huntington untuk himpunan $\{0, 1\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan substitusi aljabar untuk memangkas gerbang tak berguna: hilangkan masukan tetap 1 pada AND, masukan tetap 0 pada OR, dan pasangkan $A + \overline{A} = 1$ serta $A \cdot \overline{A} = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspresi $Y = A \cdot (B + \overline{B}) + C \cdot 0$ disederhanakan menjadi $Y = A \cdot 1 + 0 = A$ (memangkas 3 gerbang menjadi kabel langsung). Latihan: sederhanakan $(X + X) \cdot (X + 1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan aljabar murni tanpa efek tunda dinamis.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan manipulasi persamaan pada Bab 10 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka $A + A = 2A$ seperti pada aljabar bilangan riil.</p>
  </details>

  <details>
  <summary><h3>D. Hukum komutatif, asosiatif, dan distributif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan ekspresi Boolean untuk mengurangi jumlah total masukan gerbang (literal count).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komutatif dan asosiatif untuk pengurutan pin IC</li>
    <li>Distributif biasa: $A(B+C) = AB + AC$</li>
    <li>Distributif khas Boolean: $A + BC = (A+B)(A+C)$</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah literal (total kemunculan variabel) sebagai indikator biaya rangkaian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan variabel yang berulang menggunakan hukum distributif untuk meminimalkan jumlah gerbang AND/OR yang dibutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspresi $Y = AB + AC$ (2 AND + 1 OR = 3 gerbang, 4 literal) difaktorkan menjadi $Y = A(B+C)$ (1 OR + 1 AND = 2 gerbang, 3 literal). Selain itu, $(X+Y)(X+Z) = X + YZ$. Latihan: sederhanakan $A\overline{B} + AC + A\overline{B}C$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak selalu mengurangi kedalaman lapis logika (trade-off kecepatan vs luas).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan perbandingan pohon gerbang Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa hukum distributif $(A+BC)=(A+B)(A+C)$ berlaku di Boolean tetapi tidak di aljabar biasa.</p>
  </details>

  <details>
  <summary><h3>E. Teorema penyerapan (absorption) dan konsensus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menghilangkan suku redundan dengan teorema penyerapan dan teorema konsensus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyerapan: $A + AB = A$ dan $A(A+B) = A$</li>
    <li>Penyederhanaan komplemen: $A + \overline{A}B = A + B$</li>
    <li>Teorema konsensus: $AB + \overline{A}C + BC = AB + \overline{A}C$</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku konsensus ($BC$) yang dapat dihilangkan tanpa mengubah tabel kebenaran (walau tetap penting untuk mencegah hazard).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyederhanakan: periksa pasangan suku yang memiliki bentuk $X$ dan $\overline{X}$; suku ketiga yang dibentuk sisa literal keduanya bersifat redundan secara logika tunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $Y = AB + \overline{A}C + BC$, suku $BC$ redundant karena bila $B=1, C=1$, salah satu dari $A$ atau $\overline{A}$ pasti 1 sehingga $AB$ atau $\overline{A}C$ sudah aktif. Jadi $Y = AB + \overline{A}C$. Latihan: buktikan $A + \overline{A}B = A + B$ lewat tabel 4 baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid untuk penyederhanaan tunak; suku konsensus sengaja dipertahankan saat menghindari static-1 hazard (Bab 20).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke analisis hazard logika Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus suku konsensus tanpa menyadari bisa timbul pulsa glitch saat $A$ berpindah status.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gerbang NAND: Definisi, Tabel Kebenaran, dan Bubble-Pushing</h2></summary>

<p><strong>Catatan:</strong> Gerbang NAND (NOT-AND) adalah gerbang paling fundamental dalam fabrikasi CMOS karena transistor seri-paralelnya lebih cepat dan ringkas daripada gerbang AND. Bab ini mengulas sifat logika dan prinsip bubble-pushing gerbang NAND.</p>

  <details>
  <summary><h3>A. Tabel kebenaran dan ekspresi Boolean gerbang NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keluaran gerbang NAND untuk kombinasi masukan 2 hingga $n$ variabel secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluaran 0 hanya jika seluruh masukan bernilai 1</li>
    <li>Ekspresi $Y = \overline{A \cdot B}$</li>
    <li>Sifat tidak asosiatif gerbang NAND</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi Sheffer stroke ($A \uparrow B = \overline{A \cdot B}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan cepat: jika ada minimal satu masukan 0, keluaran NAND langsung 1; keluaran hanya 0 jika semua masukan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gerbang NAND 3-masukan $(A,B,C)$: pada $(1,1,0)$ keluaran adalah 1; hanya pada $(1,1,1)$ keluaran adalah 0. Penting: $\overline{\overline{AB}\cdot C} \ne \overline{A\cdot \overline{BC}}$ (tidak asosiatif). Latihan: uji $(A,B,C)=(0,0,1)$ pada kedua ekspresi tidak asosiatif tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku logika gerbang NAND standar seperti IC 74HC00/74LS00.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi konstruksi gerbang universal Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua gerbang NAND 2-masukan secara bertingkat langsung dan mengiranya setara dengan NAND 3-masukan.</p>
  </details>

  <details>
  <summary><h3>B. Penerapan teorema De Morgan pada gerbang NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa gerbang NAND identik dengan gerbang OR yang seluruh masukannya dinegasikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $\overline{AB} = \overline{A} + \overline{B}$</li>
    <li>Pemetaan fisik ke detektor kondisi LOW (active-low OR)</li>
    <li>Penerjemahan diagram simbol alternatif</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk NAND ($\overline{AB}$) dan bentuk dual negatif ($\overline{A} + \overline{B}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bacalah gerbang NAND dengan dua cara: (1) keluaran LOW jika semua masukan HIGH; (2) keluaran HIGH jika minimal satu masukan LOW.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem rem memiliki sensor OIL_LOW_N dan TEMP_HIGH_N (keduanya aktif-rendah). Menghubungkan keduanya ke gerbang NAND menghasilkan WARN = 1 jika salah satu gangguan aktif (0). Latihan: tuliskan tabel kebenaran pembuktian $\overline{AB} = \overline{A} + \overline{B}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada gerbang 2 hingga 4 masukan.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan luas pada Bab 10 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\overline{AB}$ sama dengan $\overline{A}\cdot\overline{B}$ (salah memetakan operator AND ke OR).</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan NAND sebagai gerbang ENABLE/INHIBIT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengendalikan aliran sinyal digital terbalik menggunakan satu masukan NAND sebagai kontrol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan kontrol = 1 menjadikan NAND bertindak sebagai inverter</li>
    <li>Masukan kontrol = 0 mengunci keluaran tetap HIGH</li>
    <li>Kelebihan gerbang pengunci aktif-tinggi pada bus data</li>
    <li>Rujukan: Tocci, Widmer, &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masukan data ($D$) dan masukan kontrol aktif-tinggi ($EN$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $EN=1$, maka $Y = \overline{D}$ (inverter aktif). Jika $EN=0$, maka $Y = 1$ (keluaran terkunci tinggi, tidak terpengaruh $D$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rangkaian pilih chip, sinyal CS_N perlu bernilai LOW hanya saat alamat cocok (ADDR_OK=1) dan sinyal tulis aktif (WR=1). Satu gerbang NAND 74HC00 langsung menghasilkan CS_N = NOT(ADDR_OK AND WR). Latihan: tentukan nilai CS_N ketika ADDR_OK=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan fungsi NAND tunggal tanpa gerbang tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan efisiensi dengan gating AND di Bab 5A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan NAND sebagai pengatur sinyal yang mengharapkan keluaran terkunci di 0 saat dinonaktifkan.</p>
  </details>

  <details>
  <summary><h3>D. IC keluarga NAND komersial standar (7400, 7410, 7420, 7430)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian IC gerbang NAND berdasarkan jumlah gerbang per kemasan dan jumlah masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>74HC00: quad 2-input NAND (14 pin)</li>
    <li>74HC10: triple 3-input NAND (14 pin)</li>
    <li>74HC20: dual 4-input NAND; 74HC30: single 8-input NAND</li>
    <li>Rujukan: Texas Instruments SN74HC00 / SN74HC10 / SN74HC20 Datasheet (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi paket DIP-14 / SOIC-14 dan jumlah gerbang independen per chip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jumlah masukan sesuai fungsi untuk meminimalkan kedalaman gerbang; misalnya detektor alamat 8-bit jauh lebih cepat menggunakan satu 74HC30 daripada pohon 74HC00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika desain membutuhkan satu gerbang NAND 3-masukan dan dua inverter, menggunakan satu IC 74HC10 (3 gerbang × 3 masukan) dapat memenuhi ketiga fungsi sekaligus dalam satu paket 14-pin dengan mengikat masukan tak terpakai ke $V_{CC}$. Latihan: hitung penghematan IC jika dibandingkan memakai 74HC00 + 74HC04.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan nomor komponen standar seri 74xx.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam perhitungan jumlah paket IC pada Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan masukan sisa gerbang 74HC10 mengambang saat dipakai sebagai inverter.</p>
  </details>

  <details>
  <summary><h3>E. Alasan fisik NAND mendominasi teknologi CMOS modern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara konseptual mengapa gerbang NAND lebih cepat dan ringkas daripada gerbang NOR atau AND di sirkuit terpadu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mobilitas elektron (NMOS) sekitar 2–3 kali lebih cepat dari hole (PMOS)</li>
    <li>NAND meletakkan NMOS secara seri (lebih cepat) dan PMOS paralel</li>
    <li>AND harus dibuat dari NAND ditambah inverter tambahan</li>
    <li>Rujukan: Weste &amp; Harris (2011), CMOS VLSI Design (4th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio mobilitas pembawa muatan ($\mu_n / \mu_p \approx 2\text{–}3$) dan jumlah transistor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah transistor CMOS statis: NAND 2-masukan hanya memakai 4 transistor (1 tingkat tunda), sedangkan AND 2-masukan memakai 6 transistor (2 tingkat tunda).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk gerbang 2-masukan, NAND memerlukan 4 transistor dan tunda lebih singkat daripada AND (6 transistor). Karena alasan inilah pustaka sel standar lebih memilih NAND daripada NOR untuk gerbang berjumlah masukan besar. Latihan: bandingkan jumlah transistor untuk NAND 4-masukan versus AND 4-masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan konseptual tanpa rincian tata letak difusi silikon atau sizing transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama fokus buku pada NAND sebagai gerbang universal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gerbang AND adalah blok paling sederhana secara fisik di dalam chip CMOS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gerbang NOR: Definisi, Dualitas, dan Penerapan Kontrol</h2></summary>

<p><strong>Catatan:</strong> Gerbang NOR (NOT-OR) adalah pasangan dual dari gerbang NAND yang sama-sama bersifat universal. Bab ini mengupas tabel kebenaran NOR, transformasi De Morgan, serta aplikasinya pada detektor nol dan penguncian aktif-rendah.</p>

  <details>
  <summary><h3>A. Tabel kebenaran dan ekspresi Boolean gerbang NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keluaran gerbang NOR untuk kombinasi masukan 2 hingga $n$ variabel secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluaran 1 hanya jika seluruh masukan bernilai 0</li>
    <li>Ekspresi $Y = \overline{A + B}$</li>
    <li>Sifat tidak asosiatif gerbang NOR</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi Peirce arrow ($A \downarrow B = \overline{A + B}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan cepat: jika ada minimal satu masukan bernilai 1, keluaran NOR langsung 0; keluaran hanya 1 saat seluruh masukan bernilai 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gerbang NOR 3-masukan $(A,B,C)$: hanya baris $(0,0,0)$ memberi keluaran 1; ketujuh baris lain memberi keluaran 0. Latihan: buktikan bahwa $\overline{\overline{A+B}+C} \ne \overline{A+\overline{B+C}}$ dengan menguji $(A,B,C)=(1,0,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku logika gerbang NOR standar (74HC02/74LS02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian NOR sebagai gerbang universal pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua gerbang NOR 2-masukan berurutan dan mengasumsikannya setara dengan NOR 3-masukan.</p>
  </details>

  <details>
  <summary><h3>B. Penerapan teorema De Morgan pada gerbang NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah simbol NOR menjadi gerbang AND bermasukan aktif-rendah untuk mendeteksi kondisi semua-rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $\overline{A+B} = \overline{A}\cdot\overline{B}$</li>
    <li>Detektor nol (all-zero detector) dan pembanding aktif-rendah</li>
    <li>Pencocokan visual skematik</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk NOR ($\overline{A+B}$) dan bentuk dual negatif ($\overline{A}\cdot\overline{B}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bacalah NOR dengan dua cara: (1) keluaran LOW bila salah satu masukan HIGH; (2) keluaran HIGH bila seluruh masukan LOW.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lampu hijau SYSTEM_READY hanya menyala jika kedua sinyal kesalahan ERR1 dan ERR2 bernilai 0. Menghubungkan ERR1 dan ERR2 langsung ke gerbang NOR 74HC02 langsung memberi SYSTEM_READY = NOT(ERR1 OR ERR2). Latihan: buktikan $\overline{A+B} = \overline{A}\cdot\overline{B}$ menggunakan tabel kebenaran 4 baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi logika gerbang 2 hingga 4 masukan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada konversi POS ke NOR-NOR di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gerbang NOR untuk sinyal yang justru butuh menyala saat salah satu masukan rendah (seharusnya memakai NAND).</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan NOR sebagai gerbang pengunci aktif-rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan satu masukan NOR sebagai sinyal pemaksa keluaran rendah untuk pemblokiran sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan kontrol = 0 menjadikan NOR sebagai inverter</li>
    <li>Masukan kontrol = 1 mengunci keluaran tetap LOW</li>
    <li>Perbandingan perilaku dengan gating NAND</li>
    <li>Rujukan: Tocci, Widmer, &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masukan data ($D$) dan masukan kontrol aktif-tinggi pemblokir ($INHIBIT$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $INHIBIT=0$, maka $Y = \overline{D}$ (inverter). Jika $INHIBIT=1$, maka $Y = 0$ (keluaran terkunci rendah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal penggerak relai aktif-tinggi akan langsung mati (Y=0) kapan saja tombol darurat ESTOP=1 ditekan jika ESTOP dihubungkan ke satu masukan NOR bersama sinyal kontrol terbalik. Latihan: bandingkan jumlah gerbang jika memakai AND + NOT.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi kombinasional murni tanpa latch.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan gating AND (Bab 5A) dan NAND (Bab 6C).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara masukan kontrol aktif-0 (pada NOR) dan aktif-1 (pada NAND) saat memaksa inverter.</p>
  </details>

  <details>
  <summary><h3>D. IC keluarga NOR komersial standar (7402, 7427) dan pinout unik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mewaspadai urutan pin berbeda pada IC 74HC02 dibanding gerbang 74xx lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>74HC02: quad 2-input NOR (keluaran di pin 1, bukan pin 3!)</li>
    <li>74HC27: triple 3-input NOR</li>
    <li>Pengecekan wajib lembar data sebelum menggambar jejak PCB</li>
    <li>Rujukan: Texas Instruments SN74HC02 Datasheet (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Susunan pin DIP-14 pada 74HC02: gerbang 1 menggunakan pin 2 &amp; 3 sebagai masukan dan pin 1 sebagai keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi pinout 7402 sebelum perakitan atau penggantian drop-in pada papan yang dirancang untuk 7400/7408/7432 (yang keluarannya di pin 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menancapkan IC 74HC02 langsung ke soket yang didesain untuk 74HC00 akan menghubungkan keluaran pin 1 ke jalur masukan sehingga tidak bekerja dan berisiko merusak driver lain. Latihan: catat perbedaan pin 1, 2, 3 pada 74HC00, 74HC02, dan 74HC08.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan praktis komponen keluarga 74xx.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan perakitan fisik pada verifikasi Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh IC gerbang 2-masukan DIP-14 memiliki urutan pin identik (pin 1,2 masuk, pin 3 keluar).</p>
  </details>

  <details>
  <summary><h3>E. Prinsip dualitas aljabar Boolean antara keluarga NAND dan NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan bentuk fungsi NOR yang setara dari persamaan NAND menggunakan aturan dualitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dual: tukar AND ↔ OR serta 0 ↔ 1</li>
    <li>Mengapa setiap teorema pada NAND memiliki pasangan kembar pada NOR</li>
    <li>Contoh dualitas hukum penyerapan dan De Morgan</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi asli ($F$) dan ekspresi dual ($F^D$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendapatkan bentuk dual: pertukarkan semua operator + dengan ·, serta konstanta 0 dengan 1, sambil mempertahankan posisi tanda kurung dan negasi variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dual dari teorema $A + AB = A$ adalah $A(A + B) = A$. Dual dari hukum De Morgan $\overline{AB} = \overline{A} + \overline{B}$ adalah $\overline{A+B} = \overline{A}\cdot\overline{B}$. Latihan: tentukan ekspresi dual dari $A + \overline{A}B = A + B$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep aljabar Boolean dua-nilai.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah pemahaman paralel antara Bab 8 (NAND universal) dan Bab 9 (NOR universal).</p>

  <h4>Kesalahan umum</h4>
  <p>Ikut menukar negasi variabel saat menerapkan aturan dualitas padahal hanya operator dan konstanta yang ditukar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Bukti dan Konstruksi NAND sebagai Gerbang Universal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan kelengkapan fungsional (functional completeness) gerbang NAND dua masukan serta merakit inverter, AND, OR, NOR, dan XOR hanya dari gerbang NAND.</p>

  <details>
  <summary><h3>A. Konsep kelengkapan fungsional dalam aljabar Boolean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan syarat suatu himpunan gerbang disebut lengkap secara fungsional menurut teorema Post.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan operator lengkap (universal set)</li>
    <li>Lima kelas fungsi Boolean yang harus dipatahkan (T0, T1, S, M, L)</li>
    <li>Alasan {AND, OR, NOT} merupakan himpunan lengkap standar</li>
    <li>Rujukan: Enderton (2001), A Mathematical Introduction to Logic (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan operator $G$ disebut lengkap secara fungsional apabila setiap fungsi Boolean $f:\{0,1\}^n \to \{0,1\}$ dapat direpresentasikan sebagai komposisi berhingga dari anggota $G$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $G=\{\text{NAND}\}$ mampu membentuk $\{ \text{NOT}, \text{AND}, \text{OR} \}$: jika ya, maka $G$ otomatis lengkap secara fungsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\text{NAND}(A,A) = \overline{A \cdot A} = \overline{A}$, gerbang NAND mematahkan kelas pelestarian 0 ($T_0$), pelestarian 1 ($T_1$), dan monotonisitas ($M$). Latihan: periksa apakah $\{ \text{AND}, \text{OR} \}$ tanpa NOT bersifat lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas bukti kombinasional dua nilai Boolean tanpa mengulas logika bernilai banyak (multi-valued logic).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi Bab 9 mengenai universalitas gerbang NOR.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan $\{ \text{AND}, \text{XOR} \}$ lengkap secara fungsional tanpa konstanta 1.</p>
  </details>

  <details>
  <summary><h3>B. Implementasi gerbang NOT dari NAND tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun inverter dari satu gerbang NAND dua masukan dengan dua konfigurasi pengawatan yang sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi penyatuan masukan: A dihubungkan ke kedua kaki</li>
    <li>Konfigurasi penarikan ke logika 1 (tie-high melalui resistor pull-up atau VCC)</li>
    <li>Perbandingan beban kapasitif dan konsumsi arus statis kedua konfigurasi</li>
    <li>Rujukan: Texas Instruments (2019), SN74HC00 Quadruple 2-Input Positive-NAND Gates Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inverter NAND: $Y = \overline{A \cdot A} = \overline{A}$ (metode tie-together) atau $Y = \overline{A \cdot 1} = \overline{A}$ (metode tie-high).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum idempoten: $A \cdot A = A \implies \overline{A \cdot A} = \overline{A}$; hukum identitas: $A \cdot 1 = A \implies \overline{A \cdot 1} = \overline{A}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IC 74HC00, menghubungkan pin 1 dan pin 2 bersama sebagai masukan $A$ memberi keluaran $\overline{A}$ di pin 3 dengan tunda propagasi tipikal $8\text{ ns}$ pada $5\text{ V}$. Latihan: gambarkan skema inverter memakai resistor pull-up $10\text{ k}\Omega$ untuk IC TTL 74LS00.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian gate-level; tidak membahas perancangan ukuran transistor inverter CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali sebagai blok pembentuk gerbang AND dan OR pada subbab C dan D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan salah satu masukan NAND yang tidak terpakai mengambang (floating) alih-alih diikat ke VCC atau ke masukan aktif.</p>
  </details>

  <details>
  <summary><h3>C. Implementasi gerbang AND menggunakan dua NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gerbang AND dua masukan dari tepat dua gerbang NAND beserta analisis tunda propagasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaskade NAND diikuti inverter berbasis NAND</li>
    <li>Verifikasi tabel kebenaran untuk keempat kombinasi (00, 01, 10, 11)</li>
    <li>Dampak penambahan satu tingkat gerbang terhadap waktu tunda total</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi AND berbasis NAND: $Y = \overline{\overline{A \cdot B} \cdot \overline{A \cdot B}} = A \cdot B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum involusi $\overline{\overline{X}} = X$ dengan $X = A \cdot B$. Tunda propagasi maksimum $t_{pd,\text{total}} = 2\,t_{pd,\text{NAND}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $A=1, B=1$: keluaran NAND pertama bernilai $\overline{1 \cdot 1}=0$; inverter NAND kedua membalik $0 \to 1$. Bila $t_{pd,\text{NAND}}=10\text{ ns}$, maka $t_{pd,\text{total}}=20\text{ ns}$. Latihan: hitung jumlah gerbang NAND untuk AND 3-masukan jika hanya tersedia NAND 2-masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup realisasi AND 2-masukan; ekspansi pohon gerbang multi-masukan dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 (gerbang AND) dan Bab 20 (tunda propagasi kaskade).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tiga gerbang NAND untuk AND karena keliru menambahkan inverter ganda yang tidak diperlukan.</p>
  </details>

  <details>
  <summary><h3>D. Implementasi gerbang OR menggunakan tiga NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memverifikasi realisasi gerbang OR dari tiga gerbang NAND melalui teorema De Morgan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inversi masing-masing masukan A dan B menggunakan dua NAND</li>
    <li>Penggabungan $\overline{A}$ dan $\overline{B}$ oleh NAND ketiga</li>
    <li>Pembuktian simbolik memakai hukum De Morgan dan involusi</li>
    <li>Rujukan: Tocci, Widmer &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi OR berbasis NAND: $Y = \overline{\overline{A} \cdot \overline{B}} = \overline{\overline{A}} + \overline{\overline{B}} = A + B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi: $X_1 = \overline{A \cdot A} = \overline{A}$, $X_2 = \overline{B \cdot B} = \overline{B}$, lalu $Y = \overline{X_1 \cdot X_2} = A + B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji $A=0, B=1$: $X_1 = 1$, $X_2 = 0$, sehingga $Y = \overline{1 \cdot 0} = 1$. Kedalaman logika adalah 2 tingkat NAND ($2\,t_{pd}$). Latihan: verifikasi sisa tiga kombinasi masukan dalam tabel kebenaran 4 baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas OR 2-masukan dengan NAND 2-masukan standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar konversi SOP ke jaringan NAND murni pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira OR membutuhkan tiga tingkat tunda propagasi padahal dua inverter masukan bekerja secara paralel.</p>
  </details>

  <details>
  <summary><h3>E. Implementasi gerbang NOR dan XOR dari jaringan NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit gerbang NOR (4 NAND) dan gerbang XOR (4 NAND optimal) beserta verifikasi efisiensi jumlah gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfigurasi NOR dengan menambahkan inverter NAND pada keluaran OR-NAND</li>
    <li>Konfigurasi XOR 4-NAND yang memanfaatkan simetri suku $\overline{A \cdot B}$</li>
    <li>Perbandingan jumlah gerbang antara XOR naif (5 NAND) dan optimal (4 NAND)</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>XOR 4-NAND: $M = \overline{A \cdot B}$, $P = \overline{A \cdot M}$, $Q = \overline{B \cdot M}$, dan $Y = \overline{P \cdot Q} = A \oplus B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aljabar: $P = \overline{A} + B$, $Q = A + \overline{B}$, sehingga $Y = \overline{(\overline{A}+B)(A+\overline{B})} = A\overline{B} + \overline{A}B = A \oplus B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji $A=1, B=1$: $M = 0$, $P = \overline{1 \cdot 0} = 1$, $Q = \overline{1 \cdot 0} = 1$, $Y = \overline{1 \cdot 1} = 0$. Satu IC 74HC00 (isi 4 NAND) cukup untuk membentuk tepat 1 gerbang XOR lengkap. Latihan: uji kasus $A=1, B=0$ dan $A=0, B=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi transistor transmission-gate XOR pada tingkat silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Bab 11 (sifat XOR/XNOR) dan Bab 12 (aplikasi paritas).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 5 gerbang NAND untuk XOR sehingga memerlukan dua buah IC quad-NAND 7400.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bukti dan Konstruksi NOR sebagai Gerbang Universal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas dualitas universalitas pada gerbang NOR dua masukan, mencakup sintesis NOT, OR, AND, NAND, dan XNOR dari satu jenis gerbang fisik.</p>

  <details>
  <summary><h3>A. Prinsip dualitas antara universalitas NAND dan NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kesetaraan fungsional gerbang NOR dengan NAND melalui prinsip dualitas aljabar Boolean.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertukaran operator AND/OR dan konstanta 0/1 dalam hukum dualitas</li>
    <li>Pembuktian bahwa NOR mampu mematahkan kelima kelas Post</li>
    <li>Alasan praktis pemilihan NOR versus NAND pada era IC TTL dan CMOS awal</li>
    <li>Rujukan: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang NOR dua masukan: $Y = \overline{A + B}$. Dual dari $\text{NAND}(A,B) = \overline{A \cdot B}$ adalah $\text{NOR}(A,B) = \overline{A + B}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap identitas sintesis berbasis NAND, tukar setiap gerbang NAND dengan NOR dan tukar peran AND dengan OR guna memperoleh identitas berbasis NOR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Identitas NAND $\overline{\overline{A} \cdot \overline{B}} = A + B$ memiliki dual NOR $\overline{\overline{A} + \overline{B}} = A \cdot B$. Latihan: tuliskan dual dari ekspresi XOR 4-NAND.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dualitas gerbang kombinasional; tidak mencakup analisis sel memori Flash NAND/NOR.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti universalitas pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran fisik gerbang NOR dan NAND pada CMOS tanpa memperhitungkan mobilitas pembawa muatan PMOS yang lebih rendah.</p>
  </details>

  <details>
  <summary><h3>B. Implementasi gerbang NOT dari NOR tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfigurasi gerbang NOR dua masukan menjadi inverter dengan menyatukan masukan atau mengikat masukan ke ground.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode tie-together: kedua masukan disambungkan ke sinyal A</li>
    <li>Metode tie-low: masukan tak terpakai dihubungkan langsung ke GND (logika 0)</li>
    <li>Keunggulan konsumsi daya pada TTL ketika masukan NOR diikat ke GND</li>
    <li>Rujukan: Texas Instruments (2020), SN74HC02 Quadruple 2-Input Positive-NOR Gates Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inverter NOR: $Y = \overline{A + A} = \overline{A}$ atau $Y = \overline{A + 0} = \overline{A}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum idempoten: $A + A = A \implies \overline{A + A} = \overline{A}$; hukum identitas: $A + 0 = A \implies \overline{A + 0} = \overline{A}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IC 74HC02, jika pin 2 adalah $A$ dan pin 3 dihubungkan ke GND ($0\text{ V}$), maka keluaran pin 1 adalah $\overline{A}$. Latihan: sebutkan perbedaan cara mengikat masukan tak terpakai antara 74HC00 (NAND) dan 74HC02 (NOR).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup gerbang NOR 2-masukan standar tanpa masukan Schmitt-trigger.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada subbab C dan D untuk merakit OR dan AND berbasis NOR.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat masukan NOR tak terpakai ke VCC sehingga keluaran terkunci permanen pada logika 0.</p>
  </details>

  <details>
  <summary><h3>C. Implementasi gerbang OR dan AND menggunakan NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun gerbang OR (2 NOR) dan gerbang AND (3 NOR) beserta hitungan kedalaman logikanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaskade dua NOR untuk membalik keluaran NOR menjadi OR</li>
    <li>Inversi kedua masukan lalu digabung NOR ketiga untuk membentuk AND</li>
    <li>Perbandingan jumlah gerbang dengan pasangan AND/OR berbasis NAND</li>
    <li>Rujukan: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OR berbasis NOR: $Y = \overline{\overline{A+B} + \overline{A+B}} = A+B$. AND berbasis NOR: $Y = \overline{\overline{A} + \overline{B}} = A \cdot B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk AND: $X_1 = \overline{A+A} = \overline{A}$, $X_2 = \overline{B+B} = \overline{B}$, dan $Y = \overline{X_1 + X_2} = \overline{\overline{A}+\overline{B}} = A \cdot B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada AND berbasis NOR dengan $A=1, B=0$: $X_1=0, X_2=1$, maka $Y = \overline{0+1}=0$. Kedalaman logika kedua rangkaian sama-sama $2\,t_{pd,\text{NOR}}$. Latihan: hitung total gerbang NOR untuk membentuk fungsi $F = (A+B)\cdot C$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada gerbang NOR dua masukan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan ke konversi POS menuju jaringan NOR murni di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira AND berbasis NOR hanya membutuhkan 2 gerbang NOR seperti halnya OR.</p>
  </details>

  <details>
  <summary><h3>D. Implementasi gerbang NAND dan XNOR dari NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun gerbang NAND (4 NOR) dan XNOR optimal (4 NOR) dari satu paket IC quad-NOR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan inverter NOR di keluaran AND-NOR untuk memperoleh NAND</li>
    <li>Rangkaian XNOR 4-NOR optimal yang simetris terhadap XOR 4-NAND</li>
    <li>Verifikasi keluaran XNOR pada empat kombinasi masukan biner</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>XNOR 4-NOR: $M = \overline{A+B}$, $P = \overline{A+M}$, $Q = \overline{B+M}$, $Y = \overline{P+Q} = \overline{A \oplus B}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi aljabar menghasilkan $Y = AB + \overline{A}\,\overline{B} = A \odot B$ menggunakan tepat 4 gerbang NOR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji $A=0, B=0$: $M = \overline{0+0} = 1$, $P = \overline{0+1} = 0$, $Q = \overline{0+1} = 0$, $Y = \overline{0+0} = 1$. Uji $A=1, B=0$: $M=0, P=0, Q=1, Y=0$. Latihan: tambahkan 1 NOR lagi untuk menghasilkan XOR dari XNOR.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sel SRAM berbasis cross-coupled NOR latch.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan konstruksi XOR 4-NAND di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira XNOR 4-NOR menghasilkan keluaran XOR tanpa membalik keluarannya.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan biaya gerbang dan pemilihan NAND versus NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih implementasi NAND murni atau NOR murni secara objektif berdasarkan bentuk ekspresi dan keluarga IC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria jumlah gerbang fisik dan jumlah paket IC (packing density)</li>
    <li>Faktor kecepatan transisi: NAND umumnya lebih cepat daripada NOR di CMOS</li>
    <li>Ketersediaan varian IC 74xx standar untuk NAND dan NOR multi-masukan</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi paket: $N_{\text{IC}} = \lceil N_{\text{gate}} / G_{\text{per IC}} \rceil$, dengan $G_{\text{per IC}} = 4$ untuk gerbang 2-masukan standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bentuk kanonik: SOP lebih hemat dengan jaringan NAND-NAND; POS lebih hemat dengan jaringan NOR-NOR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika fungsi SOP memakai 3 suku AND 2-masukan dan 1 OR 3-masukan, implementasi NAND memerlukan 4 gerbang (3 NAND2 + 1 NAND3). Jika dipaksakan ke NOR, jumlah gerbang melonjak menjadi lebih dari 8. Latihan: pilih jenis gerbang universal terbaik untuk $F = (A+B)(C+D)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis FPGA berbasis LUT atau optimasi area silikon nm-scale.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke Bab 10 (konversi SOP/POS) dan Bab 18 (implementasi CMOS).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih NOR untuk implementasi SOP besar hanya karena terbiasa dengan satu skema inverter.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Konversi Rangkaian SOP dan POS ke Jaringan NAND/NOR Murni</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis mengubah diagram logika AND-OR (SOP) menjadi NAND-NAND dan OR-AND (POS) menjadi NOR-NOR, termasuk kasus suku tunggal dan logika multi-tingkat.</p>

  <details>
  <summary><h3>A. Konversi bentuk Sum-of-Products (SOP) ke NAND-NAND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah fungsi SOP dua tingkat langsung menjadi jaringan NAND dua tingkat tanpa mengubah nilai kebenaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan involusi ganda pada keluaran tingkat AND dan masukan tingkat OR</li>
    <li>Aturan grafis: ganti gerbang AND dan OR dengan NAND secara langsung</li>
    <li>Penanganan variabel tunggal (single literal) yang masuk ke gerbang OR keluaran</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi SOP: $F = AB + CD = \overline{\overline{AB + CD}} = \overline{\overline{AB} \cdot \overline{CD}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan ekspresi dalam SOP minimal; (2) ubah setiap gerbang AND menjadi NAND; (3) ubah gerbang OR akhir menjadi NAND; (4) inversi setiap literal tunggal yang langsung masuk ke gerbang OR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $F = A + BC$: setelah konversi NAND-NAND, $F = \overline{\overline{A} \cdot \overline{BC}}$, sehingga literal tunggal $A$ wajib masuk sebagai $\overline{A}$. Latihan: konversikan $F = AB + \overline{C}D + E$ ke jaringan NAND murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup SOP dua tingkat; penyederhanaan K-map dianggap sudah dikuasai.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teorema De Morgan (Bab 14) secara terstruktur.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik literal tunggal $A$ saat mengganti gerbang OR tingkat kedua dengan NAND.</p>
  </details>

  <details>
  <summary><h3>B. Konversi bentuk Product-of-Sums (POS) ke NOR-NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi fungsi POS dua tingkat menjadi jaringan NOR-NOR murni yang ekuivalen secara logis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan involusi ganda pada keluaran tingkat OR dan masukan tingkat AND</li>
    <li>Aturan grafis: ganti seluruh gerbang OR dan AND dengan NOR</li>
    <li>Penanganan faktor literal tunggal (misalnya $A \cdot (B+C)$)</li>
    <li>Rujukan: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi POS: $F = (A+B)(C+D) = \overline{\overline{(A+B)(C+D)}} = \overline{\overline{A+B} + \overline{C+D}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tuliskan dalam POS minimal; (2) ubah semua gerbang OR menjadi NOR; (3) ubah gerbang AND keluaran menjadi NOR; (4) inversi setiap faktor literal tunggal sebelum masuk ke NOR akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $F = \overline{A}(B+C)$: hasil konversi NOR-NOR adalah $F = \overline{A + \overline{B+C}}$, karena komplemen dari $\overline{A}$ adalah $A$. Latihan: konversikan $F = (A+\overline{B})(C+D)E$ ke jaringan NOR.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ekspansi maxterm dari tabel kebenaran skala besar.</p>

  <h4>Keterkaitan</h4>
  <p>Dualitas langsung dari subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan literal tunggal $E$ tanpa inversi pada gerbang NOR keluaran.</p>
  </details>

  <details>
  <summary><h3>C. Konversi AND-OR-Invert (AOI) ke jaringan NAND/NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan fungsi berformat SOP atau POS terinversi (AOI/OAI) agar menghemat satu inverter keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi topologi AND-OR-Invert (AOI) dan OR-AND-Invert (OAI)</li>
    <li>Konversi $F' = \text{SOP}$ ke NAND-AND atau NAND-NAND tanpa gerbang ekstra</li>
    <li>Pemetaan langsung ke IC gerbang kompleks seperti 74LS51</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi AOI: $F = \overline{AB + CD} = \overline{\overline{\overline{AB} \cdot \overline{CD}}} = \overline{AB} \cdot \overline{CD}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika fungsi asal adalah $\overline{F}$ dalam bentuk SOP, implementasikan $F$ sebagai jaringan NAND-AND atau tambahkan satu inverter di akhir NAND-NAND.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi $F = \overline{AB + CD}$ dapat direalisasikan cukup dengan 2 gerbang NAND dan 1 gerbang AND (tanpa NOT di keluaran). Latihan: tulis ekspresi OAI $F = \overline{(A+B)(C+D)}$ dalam bentuk NOR dan OR.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika gerbang diskret 74xx; bukan perancangan cell library ASIC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan gerbang komposit pada keluarga TTL (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bentuk NAND-NAND polos untuk AOI padahal justru membalik polaritas keluaran.</p>
  </details>

  <details>
  <summary><h3>D. Konversi rangkaian logika multi-tingkat ke NAND murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi diagram logika 3 tingkat atau lebih menjadi jaringan NAND murni dengan aturan gelembung ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penomoran tingkat gerbang dari keluaran menuju masukan (level 1 = keluaran)</li>
    <li>Penempatan pasangan inverter (bubble-canceling) pada garis antar-tingkat</li>
    <li>Pengecekan polaritas masukan yang jatuh pada tingkat ganjil versus genap</li>
    <li>Rujukan: Tocci, Widmer &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tingkat: untuk setiap gerbang OR/AND, ganti simbolnya dengan NAND; kemudian balik setiap literal eksternal yang masuk ke tingkat genap (dari keluaran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri dari keluaran: bila keluaran berasal dari AND ubah ke simbol NAND diikuti inverter; bila dari OR ubah ke simbol OR-input-bubble (ekuivalen NAND) dengan gelembung di masukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $F = A(B + CD) + E\overline{F}$: konversi menghasilkan 4 gerbang NAND bertingkat dengan masukan $E\overline{F}$ dan $A$ menyesuaikan paritas gelembung. Latihan: gambar ulang $F = (A+B)C + D$ menjadi NAND murni dan uji 4 kombinasi masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk rangkaian asinkron kombinasional tanpa umpan balik (feedback loop).</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam secara visual pada Bab 14 (bubble-pushing).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda inversi pada sinyal masukan internal yang mencabang ke dua tingkat dengan paritas berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Eliminasi pasangan inverter redundan setelah konversi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi jumlah gerbang hasil konversi dengan menghapus inverter ganda berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi dua gelembung inversi seri pada satu kawat tunggal</li>
    <li>Pemanfaatan sinyal terkomplemen langsung apabila sudah tersedia dari flip-flop</li>
    <li>Pengukuran penurunan tunda propagasi dan konsumsi daya setelah optimasi</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi involusi lokal: $\text{NAND}(\text{NAND}(X,X), \text{NAND}(X,X)) \equiv X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah seluruh diagram dikonversi, hitung jumlah gelembung pada tiap segmen kawat tak bercabang; tiap pasangan genap (2, 4, ...) dapat dihapus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghapus 2 inverter NAND seri pada jalur kritis memangkas waktu tunda sekitar $16\text{–}20\text{ ns}$ pada seri 74HC dan menghemat setengah IC 74HC00. Latihan: temukan pasangan redundan pada hasil konversi $F = \overline{\overline{AB} + \overline{CD}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi hanya berlaku selama tidak mengubah beban fan-out melampaui batas spesifikasi IC.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan analisis fan-out pada Bab 16 dan tunda jalur kritis Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus inverter pada salah satu cabang sinyal yang sebenarnya juga mengumpani gerbang lain.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi ekuivalensi konversi melalui tabel kebenaran dan aljabar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara formal bahwa jaringan NAND/NOR hasil konversi identik dengan fungsi awal untuk seluruh kombinasi masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel kebenaran komparatif (kolom $F_{\text{awal}}$ vs $F_{\text{konversi}}$)</li>
    <li>Uji kasus batas: semua 0, semua 1, dan pola satu-bit bergeser (walking ones)</li>
    <li>Pengenalan konsep minterm mismatch untuk menemukan galat kabel dengan cepat</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi logis: $F_{\text{awal}}(x) = F_{\text{konversi}}(x)$ untuk seluruh $x \in \{0,1\}^n$, atau ekuivalen $F_{\text{awal}} \oplus F_{\text{konversi}} \equiv 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan $2^n$ baris untuk $n \le 4$; untuk $n \gt 4$, gunakan substitusi balik hukum De Morgan dari keluaran ke masukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3 variabel ($2^3=8$ baris), apabila baris $ABC = 101$ menghasilkan $F_{\text{awal}}=1$ tetapi $F_{\text{konversi}}=0$, galat biasanya berasal dari literal yang lupa dibalik. Latihan: verifikasi jaringan NAND dari $F = A\overline{B} + \overline{A}C$ pada seluruh 8 baris.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi statis fungsional; tidak memeriksa glitch atau hazard waktu nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pengujian akhir pada studi kasus terpadu Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji dua kombinasi acak lalu menganggap seluruh rangkaian telah terverifikasi benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Gerbang XOR dan XNOR: Sifat Paritas dan Perbandingan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas tuntas perilaku aljabar, sifat asosiatif/komutatif, dan representasi simbolik gerbang Exclusive-OR (XOR) serta Exclusive-NOR (XNOR) sebagai inti deteksi paritas dan pembanding kesetaraan.</p>

  <details>
  <summary><h3>A. Definisi, simbol, dan tabel kebenaran XOR serta XNOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keluaran XOR dan XNOR dua masukan menggunakan simbol ANSI maupun IEC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna ketaksamaan (inequality detector) pada XOR dan kesamaan (equality detector) pada XNOR</li>
    <li>Representasi simbolik ANSI (busur ganda) dan IEC (=1 serta =1 bergelembung)</li>
    <li>Ekspresi SOP kanonik untuk masing-masing gerbang</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>XOR: $A \oplus B = A\overline{B} + \overline{A}B$. XNOR: $A \odot B = \overline{A \oplus B} = AB + \overline{A}\,\overline{B}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran XOR bernilai 1 jika jumlah masukan bernilai 1 adalah ganjil; keluaran XNOR bernilai 1 jika jumlah masukan bernilai 1 adalah genap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(A,B) = (0,0), (0,1), (1,0), (1,1)$: nilai XOR berturut-turut $0, 1, 1, 0$, sedangkan nilai XNOR adalah $1, 0, 0, 1$. Latihan: identifikasi IC TTL 74LS86 dan CMOS 74HC266.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku biner logis; implementasi 4-NAND sudah dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar aplikasi paritas pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran gerbang XOR 3-masukan bernilai 1 hanya ketika tepat satu masukan bernilai 1 (padahal juga bernilai 1 saat ketiga masukan bernilai 1).</p>
  </details>

  <details>
  <summary><h3>B. Sifat aljabar XOR: komutatif, asosiatif, dan peniadaan diri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanipulasi ekspresi aljabar mengandung operator XOR tanpa selalu menurunkannya kembali ke SOP panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas dasar: $A \oplus 0 = A$, $A \oplus 1 = \overline{A}$, $A \oplus A = 0$, $A \oplus \overline{A} = 1$</li>
    <li>Sifat komutatif, asosiatif, dan distributif AND terhadap XOR</li>
    <li>Keterkaitan XOR dengan penjumlahan modulo-2 di medan Galois $\text{GF}(2)$</li>
    <li>Rujukan: Rosen (2019), Discrete Mathematics and Its Applications (8th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan modulo-2: $A \oplus B \equiv (A + B) \bmod 2$, dengan elemen identitas $0$ dan invers tiap elemen adalah dirinya sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat distributif: $A \cdot (B \oplus C) = (A \cdot B) \oplus (A \cdot C)$. Sifat pembatalan: jika $A \oplus B = C$, maka $A = B \oplus C$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan $Y = (A \oplus B) \oplus (B \oplus C)$: karena $B \oplus B = 0$, diperoleh $Y = A \oplus 0 \oplus C = A \oplus C$. Latihan: buktikan $A + B = (A \oplus B) \oplus (A \cdot B)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas identitas aljabar biner; tidak menguraikan kriptografi aliran (stream cipher) lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada rangkaian pengendali inverter terprogram (controlled inverter) di subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum distributif OR terhadap XOR ($A + (B \oplus C) \ne (A+B)\oplus(A+C)$).</p>
  </details>

  <details>
  <summary><h3>C. Fungsi paritas ganjil dan genap pada XOR/XNOR multi-masukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan keluaran pohon XOR dan XNOR dengan jumlah masukan genap maupun ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat XOR n-masukan sebagai fungsi paritas ganjil (odd parity function)</li>
    <li>Perbedaan perilaku XNOR untuk jumlah masukan genap versus ganjil</li>
    <li>Identitas: $A \oplus B \oplus C = \overline{A \odot B \odot C}$</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi paritas ganjil: $P_{\text{odd}}(x_1,\dots,x_n) = x_1 \oplus x_2 \oplus \dots \oplus x_n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n$ ganjil, $\text{XNOR}_n = \overline{\text{XOR}_n}$; untuk $n$ genap, $\overline{x_1} \oplus \overline{x_2} = x_1 \oplus x_2$, sehingga inversi berpasangan saling meniadakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kata 3-bit $111$: $1 \oplus 1 \oplus 1 = 1$ (jumlah bit-1 adalah 3, ganjil). Untuk kata 4-bit $1010$: $1 \oplus 0 \oplus 1 \oplus 0 = 0$ (jumlah bit-1 genap). Latihan: hitung $1 \oplus 1 \oplus 0 \oplus 1 \oplus 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis paritas satu bit; tidak mencakup kode koreksi galat Hamming atau CRC.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke desain perangkat keras generator dan pengecek paritas pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira XNOR 3-masukan bernilai 1 jika jumlah bit-1 genap pada semua konvensi tanpa mengecek tabel kebenaran 8 barisnya.</p>
  </details>

  <details>
  <summary><h3>D. Sifat XOR sebagai inverter terkendali (controlled inverter)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang jalur data yang dapat meneruskan atau membalik sinyal secara dinamis memakai satu sinyal kendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat pin kendali C = 0, keluaran Y = A (buffer non-inverting)</li>
    <li>Saat pin kendali C = 1, keluaran $Y = \overline{A}$ (inverter)</li>
    <li>Pemanfaatan praktis pada konversi komplemen satu/dua pada unit aritmetika</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inverter terkendali: $Y = A \oplus C$, dengan $A$ sebagai bit data dan $C$ sebagai bit kendali mode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bus data $n$-bit $D_{n-1}\dots D_0$, gunakan $n$ gerbang XOR paralel dengan seluruh masukan kendali diikat ke $C$: $Y_i = D_i \oplus C$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data 4-bit $D = 1011$: jika $C=0$ diperoleh $Y=1011$; jika $C=1$ diperoleh $Y=0100$ (komplemen satu). Latihan: jelaskan bagaimana menambah $+1$ pada $C$ ke penjumlah 4-bit membentuk pengurang komplemen dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan ALU lengkap atau pipeline prosesor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen penting pada subbab penjumlah/pengurang di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang XNOR dengan menganggap $C=0$ akan meneruskan data asli (padahal justru membaliknya).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan kesetaraan kata biner dengan gerbang XNOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pembanding identitas (equality comparator) untuk dua kata biner multi-bit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi kecocokan bit demi bit menggunakan larik gerbang XNOR</li>
    <li>Penggabungan seluruh keluaran XNOR dengan gerbang AND multi-masukan</li>
    <li>Perbandingan kompleksitas perangkat keras antara pembanding kesetaraan dan pembanding magnitudo</li>
    <li>Rujukan: Tocci, Widmer &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan kesetaraan $n$-bit: $EQ = \prod_{i=0}^{n-1} (A_i \odot B_i)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran $EQ = 1$ jika dan hanya jika $A_i = B_i$ untuk seluruh indeks $i \in \{0,\dots,n-1\}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membandingkan dua angka 4-bit $A = 1101$ dan $B = 1101$, keempat XNOR menghasilkan $(1,1,1,1)$ sehingga gerbang AND 4-masukan mengeluarkan $EQ = 1$. Latihan: modifikasi rangkaian agar aktif-rendah ($\overline{EQ}$) menggunakan NAND.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa kesamaan ($A = B$), bukan relasi lebih besar atau lebih kecil ($A \gt B$).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan langsung gerbang multi-masukan yang dibahas pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan keluaran XNOR dengan gerbang OR sehingga keluaran bernilai 1 walaupun hanya 1 bit yang cocok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi XOR: Generator Paritas, Pengecek Paritas, dan Penjumlah</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempraktikkan gerbang XOR dalam rangkaian sistem digital nyata: pembangkit dan pemeriksa bit paritas untuk komunikasi data serial/paralel serta sel penjumlah biner dasar.</p>

  <details>
  <summary><h3>A. Arsitektur generator paritas genap dan ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang rangkaian pembangkit bit paritas untuk kata data 4-bit atau 8-bit sesuai konvensi genap atau ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan penambahan 1 bit paritas pada frame data komunikasi</li>
    <li>Generator paritas genap: $P_{\text{even}} = D_3 \oplus D_2 \oplus D_1 \oplus D_0$</li>
    <li>Generator paritas ganjil: $P_{\text{odd}} = \overline{D_3 \oplus D_2 \oplus D_1 \oplus D_0}$</li>
    <li>Rujukan: Texas Instruments (2018), SN74LS280 9-Bit Odd/Even Parity Generator/Checker Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem paritas genap, total bit-1 dalam paket $(D_n\dots D_0, P)$ selalu bernilai genap; pada sistem paritas ganjil, total bit-1 selalu bernilai ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$P_{\text{even}} = \bigoplus_{i=0}^{n-1} D_i$, sedangkan $P_{\text{odd}} = \overline{P_{\text{even}}} = 1 \oplus \bigoplus_{i=0}^{n-1} D_i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data ASCII huruf A ($0100\,0001_2$, terdapat dua bit-1): $P_{\text{even}} = 0$ (total tetap 2, genap) dan $P_{\text{odd}} = 1$ (total menjadi 3, ganjil). Latihan: hitung $P_{\text{even}}$ dan $P_{\text{odd}}$ untuk data $1011\,0101_2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup paritas 1-bit untuk deteksi galat bit tunggal (single-bit error).</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan rangkaian pengecek paritas pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung bit paritas dengan menyertakan bit paritas itu sendiri saat transmisi dimulai.</p>
  </details>

  <details>
  <summary><h3>B. Arsitektur pengecek paritas di sisi penerima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun indikator kesalahan transmisi di sisi penerima serta menganalisis keterbatasannya terhadap galat genap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan seluruh bit data plus bit paritas (n+1 bit) ke pohon XOR</li>
    <li>Interpretasi bendera galat (ERR = 1 menandakan cacat data pada paritas genap)</li>
    <li>Kelemahan fundamental: galat dua bit simultan tidak terdeteksi</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bendera galat paritas genap: $ERR_{\text{even}} = D_{n-1} \oplus \dots \oplus D_0 \oplus P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tidak ada gangguan, $ERR_{\text{even}} = 0$; jika terjadi 1, 3, atau $2k+1$ bit terbalik, $ERR_{\text{even}} = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data $1011$ dikirim dengan $P_{\text{even}}=1$ (total 4 bit-1). Bila diterima sebagai $1001$ dan $P=1$ (total 3 bit-1), maka $ERR = 1$ (galat terdeteksi). Bila diterima sebagai $1000$ dan $P=1$ (galat 2 bit), $ERR = 0$ (lolos deteksi). Latihan: rancang indikator $ERR$ untuk sistem paritas ganjil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi galat otomatis (FEC) maupun checksum CRC-16/CRC-32.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan prinsip pohon gerbang XOR yang dioptimasi kedalamannya pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan bit paritas tunggal untuk menjamin integritas data pada kanal dengan derau burst.</p>
  </details>

  <details>
  <summary><h3>C. Rangkaian half adder berbasis gerbang XOR dan AND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi dan keterbatasan half adder dalam menjumlahkan dua bit biner tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan keluaran Sum (S) dan Carry (C)</li>
    <li>Verifikasi empat kombinasi penjumlahan biner 0+0, 0+1, 1+0, dan 1+1</li>
    <li>Alasan half adder tidak dapat langsung dikaskadekan untuk bit yang lebih tinggi</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Half Adder: $S = A \oplus B$ (bit jumlah) dan $C = A \cdot B$ (bit bawaan/carry-out).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $A, B \in \{0,1\}$, nilai aritmetika total memenuhi $2C + S = A + B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $A=1, B=1$: $S = 1 \oplus 1 = 0$ dan $C = 1 \cdot 1 = 1$, merepresentasikan $10_2 = 2_{10}$. Latihan: implementasikan half adder hanya dengan gerbang NAND 2-masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua masukan tanpa terminal carry-in ($C_{\text{in}}$).</p>

  <h4>Keterkaitan</h4>
  <p>Dua half adder dirangkai menjadi satu full adder pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran Sum dapat merepresentasikan nilai 2 tanpa membaca keluaran Carry.</p>
  </details>

  <details>
  <summary><h3>D. Rangkaian full adder dari dua half adder dan satu OR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun full adder 1-bit serta menghitung waktu tunda jalur kritis untuk S dan Cout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan dua half adder dengan satu gerbang OR untuk keluaran carry</li>
    <li>Persamaan Boolean $S = A \oplus B \oplus C_{\text{in}}$ dan $C_{\text{out}} = AB + C_{\text{in}}(A \oplus B)$</li>
    <li>Jalur kritis propagasi carry terhadap tunda propagasi total penjumlah ripple-carry</li>
    <li>Rujukan: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Full Adder menjumlahkan tiga bit $(A, B, C_{\text{in}})$ menjadi pasangan $(C_{\text{out}}, S)$ dengan $2C_{\text{out}} + S = A + B + C_{\text{in}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setengah penjumlah 1: $S_1 = A \oplus B, C_1 = AB$. Setengah penjumlah 2: $S = S_1 \oplus C_{\text{in}}, C_2 = S_1 C_{\text{in}}$. Akhir: $C_{\text{out}} = C_1 + C_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji $(A, B, C_{\text{in}}) = (1, 1, 1)$: $S_1=0, C_1=1$; $S=1, C_2=0$; $C_{\text{out}}=1$. Nilai total $2(1)+1 = 3$. Jika $t_{pd,\text{XOR}}=12\text{ ns}$, jalur $S$ membutuhkan $24\text{ ns}$. Latihan: hitung tunda jalur $C_{\text{out}}$ pada satu full adder.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur carry-lookahead adder (CLA) atau ALU kecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi blok dasar penjumlah 4-bit dan pengurang paralel.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti gerbang OR pembentuk $C_{\text{out}}$ dengan AND karena keliru membaca syarat bawaan.</p>
  </details>

  <details>
  <summary><h3>E. Detektor perubahan sinyal (edge detector) sederhana dengan XOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan tunda propagasi gerbang untuk membentuk pulsa deteksi tepi naik maupun tepi turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip perbandingan sinyal asli dengan versi tertunda menggunakan XOR</li>
    <li>Pembentukan pulsa singkat selebar total tunda rantai inverter/buffer</li>
    <li>Peringatan desain: risiko ketergantungan lebar pulsa terhadap suhu dan tegangan</li>
    <li>Rujukan: Horowitz &amp; Hill (2015), The Art of Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian detektor tepi ganda: $Y(t) = A(t) \oplus A(t - \Delta t)$, menghasilkan pulsa HIGH berdurasi $\Delta t$ setiap kali $A$ berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar pulsa nominal $t_w \approx N \cdot t_{pd,\text{buf}}$ dengan $N$ adalah jumlah buffer non-inverting (bebas ganjil atau genap) atau jumlah genap inverter pada salah satu kaki XOR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga gerbang buffer bertunda $10\text{ ns}$ per gerbang pada satu kaki XOR menghasilkan pulsa $30\text{ ns}$ baik saat tepi naik ($0 \to 1$) maupun tepi turun ($1 \to 0$). Latihan: jelaskan efek penurunan suhu ruang terhadap lebar pulsa keluaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai contoh aplikasi analog-digital batas; rangkaian sinkronisasi profesional menggunakan flip-flop ber-clock.</p>

  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan dampak fisik waktu tunda propagasi yang dibahas pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai detektor tepi berbasis tunda gerbang untuk memicu sinyal clock sensitif tanpa pengujian sudut PVT (Process-Voltage-Temperature).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Gerbang Multi-Masukan, Pohon Gerbang, dan Ekspansi Masukan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas strategi merakit fungsi AND, OR, NAND, NOR, dan XOR dengan banyak masukan dari gerbang 2-masukan standar serta perbandingan topologi rantai (chain) terhadap pohon seimbang (balanced tree).</p>

  <details>
  <summary><h3>A. Ekspansi gerbang AND dan OR dari 2 masukan ke n masukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi gerbang AND dan OR berjumlah masukan n menggunakan gerbang 2-masukan melalui sifat asosiatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah tepat gerbang 2-masukan yang dibutuhkan: n - 1 gerbang</li>
    <li>Perbedaan kedalaman logika antara kaskade linier dan pohon biner seimbang</li>
    <li>Penerapan pada decoding alamat memori lebar</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operator asosiatif $\star \in \{\cdot, +, \oplus\}$, $x_1 \star x_2 \star \dots \star x_n$ membutuhkan tepat $n - 1$ gerbang 2-masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedalaman logika rantai linier: $D_{\text{chain}} = n - 1$; kedalaman pohon seimbang: $D_{\text{tree}} = \lceil \log_2 n \rceil$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk AND 8-masukan: kedua topologi memakai $8 - 1 = 7$ gerbang AND2. Rantai linier berkedalaman 7 tingkat ($7\,t_{pd}$), sedangkan pohon biner berkedalaman $\lceil \log_2 8 \rceil = 3$ tingkat ($3\,t_{pd}$), lebih dari dua kali lipat lebih cepat. Latihan: hitung penghematan tunda untuk $n = 16$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh masukan tiba secara bersamaan pada waktu $t = 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Berpengaruh langsung pada analisis waktu tunda propagasi Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode ekspansi asosiatif yang sama dapat langsung diterapkan pada gerbang NAND atau NOR tanpa modifikasi.</p>
  </details>

  <details>
  <summary><h3>B. Peringatan non-asosiatif pada ekspansi NAND dan NOR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa gerbang NAND/NOR tidak bersifat asosiatif serta menyusun ekspansi multi-masukan yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti tandingan: $\overline{\overline{AB} \cdot C} = AB + \overline{C} \ne \overline{ABC}$</li>
    <li>Konstruksi NAND 4-masukan memakai dua NAND2, dua inverter, dan satu NAND2 akhir</li>
    <li>Konstruksi NOR 4-masukan yang simetris secara dualitas</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan asosiatif: $\text{NAND}(\text{NAND}(A,B), C) \ne \text{NAND}(A, \text{NAND}(B,C))$ secara umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk NAND 4-masukan dari gerbang 2-masukan: bentuk $\overline{(AB)(CD)}$ melalui $X = \overline{AB}$, $Y = \overline{CD}$, invert $X$ dan $Y$ jadi $AB$ dan $CD$, lalu masukkan ke NAND akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji $(A,B,C)=(1,0,1)$: nilai sejati $\text{NAND}_3(1,0,1) = 1$, tetapi kaskade kiri $\overline{\overline{1\cdot 0}\cdot 1} = \overline{1\cdot 1} = 0$ (salah). Kasus $(0,0,1)$ sebagai bukti aljabar awal telah dibahas pada Bab 6A. Latihan: buktikan ketaksamaan serupa untuk $\text{NOR}_3(1,1,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas gerbang NAND/NOR 2-masukan yang disusun menjadi multi-masukan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan fatal pada konversi rangkaian multi-tingkat di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan keluaran gerbang NAND2 langsung ke masukan NAND2 berikutnya dengan harapan memperoleh NAND3.</p>
  </details>

  <details>
  <summary><h3>C. Perancangan pohon paritas XOR seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pohon XOR 8-bit atau 16-bit untuk meminimalkan waktu tunda propagasi dan skew sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan penuh sifat asosiatif XOR untuk penataan pohon biner</li>
    <li>Penyamaan panjang jalur seluruh bit data agar meminimalkan glitch</li>
    <li>Implementasi praktis memakai dua IC 74HC86 (isi total 8 gerbang XOR2)</li>
    <li>Rujukan: Tocci, Widmer &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon paritas 8-bit: tingkat 1 berisi 4 gerbang XOR, tingkat 2 berisi 2 gerbang XOR, tingkat 3 berisi 1 gerbang XOR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total gerbang $7$, tunda propagasi total $3\,t_{pd,\text{XOR}}$, dengan ketimpangan jalur (skew) ideal $0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $t_{pd,\text{XOR}} = 14\text{ ns}$ (74HC86 pada $5\text{ V}$), pohon paritas 8-bit selesai dalam $42\text{ ns}$, dibanding $98\text{ ns}$ jika dirangkai berantai. Latihan: gambarkan topologi pohon untuk 6 bit data.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan tingkat gerbang; untuk 9-bit ke atas lazim digunakan IC khusus 74HC280.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kinerja generator/pengecek paritas dari Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan tunda propagasi internal antar-kaki masukan IC XOR riil.</p>
  </details>

  <details>
  <summary><h3>D. Penanganan masukan tidak terpakai (unused inputs)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengakhiri kaki masukan tak terpakai secara aman tanpa mengubah fungsi logis atau memicu konsumsi daya berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pengikatan ke logika 1 (AND/NAND) dan logika 0 (OR/NOR/XOR)</li>
    <li>Alternatif menghubungkan masukan tak terpakai ke masukan aktif lain (paritas kapasitas beban)</li>
    <li>Risiko masukan CMOS mengambang (floating) yang menyebabkan osilasi dan panas berlebih</li>
    <li>Rujukan: Texas Instruments (2016), Implications of Slow or Floating CMOS Inputs Application Report (SCBA004D)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai netral masukan: $1$ untuk AND/NAND (sebab $A \cdot 1 = A$), $0$ untuk OR/NOR/XOR (sebab $A + 0 = A$ dan $A \oplus 0 = A$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk IC TTL dengan resistor pull-up pengaman, gunakan $R_p \approx 1\text{–}10\text{ k}\Omega$ ke VCC saat mengikat ke HIGH guna mencegah kerusakan akibat lonjakan tegangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila IC 74HC20 (dual 4-input NAND) hanya memerlukan 3 masukan, ikat pin masukan ke-4 langsung ke VCC ($5\text{ V}$). Jangan biarkan terbuka karena tegangan tengah sekitar $2{,}5\text{ V}$ akan menyalakan NMOS dan PMOS serentak. Latihan: tentukan koneksi aman untuk pin tak terpakai pada gerbang NOR 4-input 74HC4002.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada keluarga logika CMOS dan TTL standar 5 V.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan karakteristik arus dan beban di Bab 16–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat masukan tak terpakai gerbang AND langsung ke GND sehingga keluaran permanen terkunci pada 0.</p>
  </details>

  <details>
  <summary><h3>E. Trade-off antara gerbang lebar tunggal versus pohon gerbang kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pilihan antara satu IC gerbang 8-masukan (mis. 74HC30) dan kombinasi beberapa gerbang 2-masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah paket IC pada papan PCB (board footprint) dan kerumitan routing</li>
    <li>Tunda propagasi internal gerbang CMOS tumpukan seri tinggi</li>
    <li>Ketersediaan stok komponen dan fleksibilitas pemanfaatan gerbang sisa</li>
    <li>Rujukan: Horowitz &amp; Hill (2015), The Art of Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerbang NAND CMOS statis $n$-masukan, $n$ transistor NMOS dipasang seri sehingga resistansi tarik-turun meningkat sebanding dengan $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu tunda naik/turun efektif dapat tumbuh kuadratik ($O(n^2)$) akibat kapasitansi parasitik simpul internal pada tumpukan transistor terlalu tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di desain IC digital, gerbang NAND/NOR lebih dari 4 masukan umumnya dipecah menjadi pohon gerbang 2–4 masukan agar lebih cepat dan hemat daya. Latihan: bandingkan jumlah kaki IC dan efisiensi antara satu 74HC30 dan jaringan 74HC00.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kualitatif dan orde besaran; pemodelan Elmore delay rinci berada di rumpun VLSI.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pertimbangan perangkat keras Bab 18 (keluarga CMOS).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menganggap satu gerbang 8-masukan lebih cepat daripada pohon dua tingkat hanya karena terlihat memiliki satu simbol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Teorema De Morgan dan Penyederhanaan Berbasis Bubble-Pushing</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguasai manipulasi visual diagram logika menggunakan teorema De Morgan dan teknik bubble-pushing agar rangkaian gerbang menjadi intuitif dan bebas kesalahan polaritas.</p>

  <details>
  <summary><h3>A. Representasi simbolik alternatif De Morgan (bubbled gates)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadankan setiap gerbang dasar dengan simbol alternatif bergelembung masukannya secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>NAND identik dengan bubbled-OR (active-LOW OR)</li>
    <li>NOR identik dengan bubbled-AND (active-LOW AND)</li>
    <li>AND identik dengan bubbled-NOR; OR identik dengan bubbled-NAND</li>
    <li>Rujukan: Katz &amp; Borriello (2005), Contemporary Logic Design (2nd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan De Morgan: $\overline{A \cdot B} \equiv \overline{A} + \overline{B}$ (NAND = bubbled-OR) dan $\overline{A + B} \equiv \overline{A} \cdot \overline{B}$ (NOR = bubbled-AND).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membentuk simbol alternatif sebuah gerbang: (1) tukar bentuk badan AND $\leftrightarrow$ OR; (2) balik status gelembung di seluruh masukan dan keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gerbang NAND memiliki badan AND + gelembung keluaran. Tukar badan jadi OR, balik semua gelembung menjadi: gelembung di setiap masukan dan tanpa gelembung di keluaran (bubbled-OR). Latihan: turunkan simbol alternatif untuk gerbang OR 3-masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada gerbang AND, OR, NAND, NOR; tidak langsung berlaku pada XOR/XNOR.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas cara membaca rangkaian aktif-rendah sejak Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar badan AND menjadi OR tanpa membalik gelembung pada sisi masukan.</p>
  </details>

  <details>
  <summary><h3>B. Aturan dasar teknik bubble-pushing pada skema logika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendorong gelembung inversi sepanjang kawat penghubung dan melintasi badan gerbang untuk membaca fungsi logika langsung dari gambar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelembung dapat digeser bebas sepanjang kawat lurus tak bercabang</li>
    <li>Dua gelembung yang bertemu di satu kawat saling meniadakan (cancellation)</li>
    <li>Satu gelembung yang menembus gerbang menukar AND/OR sekaligus membalik gelembung kaki lainnya</li>
    <li>Rujukan: Harris &amp; Harris (2021), Digital Design and Computer Architecture (ARM Edition)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi logika: menambahkan atau memindahkan pasangan inverter semu (gelembung berpasangan) tidak mengubah fungsi kebenaran titik keluaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan geser maju: $(A \text{ dan } B \text{ active-LOW}) \to \text{NAND} = (A \text{ atau } B \text{ active-HIGH})$ setelah gelembung masuk dan keluar saling meniadakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rangkaian dua tingkat NAND diikuti NAND: ubah NAND keluaran menjadi bubbled-OR; kini gelembung keluaran NAND tingkat-1 bertemu gelembung masukan bubbled-OR sehingga keduanya lenyap, menyisakan fungsi AND-OR (SOP) murni yang langsung terbaca. Latihan: gunakan bubble-pushing untuk membaca jaringan NOR-NOR.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik visual untuk analisis dan verifikasi; tetap wajib didukung pengecekan aljabar pada percabangan kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil konversi SOP/POS ke NAND/NOR pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan hanya satu gelembung di tengah kawat atau menggeser gelembung melewati titik cabang (node) hanya ke satu arah.</p>
  </details>

  <details>
  <summary><h3>C. Penyesuaian polaritas (active-high vs active-low) pada antarmuka sinyal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menata skema rangkaian kontrol agar gelembung antar-blok saling berpasangan secara visual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi penamaan sinyal aktif-rendah: tanda bar atas, akhiran _L atau _N, atau /CS</li>
    <li>Pemasangan bubbled-OR saat sinyal chip-select dan output-enable keduanya aktif-rendah</li>
    <li>Peningkatan keterbacaan skema papan PCB (schematic readability)</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecocokan polaritas (polarity matching): sinyal keluaran bergelembung (active-LOW) dihubungkan ke masukan bergelembung (active-LOW).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua sinyal aktif-rendah $\overline{CS}$ dan $\overline{RD}$ harus aktif bersama agar gerbang menyala, gunakan simbol bubbled-AND (fisiknya gerbang NOR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah chip memori hanya aktif bila $\overline{CS}=0$ DAN $\overline{OE}=0$. Menuliskannya sebagai gerbang NOR dengan simbol bubbled-AND membuat maksud 'aktif bila keduanya rendah' terlihat dalam sekejap. Latihan: pilih simbol dan IC fisik untuk syarat aktif apabila $\overline{A}=0$ ATAU $\overline{B}=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi gambar skematik dan penamaan sinyal digital.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar dokumentasi proyek rangkaian pada Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang gerbang AND fisik padahal yang dimaksud adalah aksi 'aktif-rendah dan aktif-rendah'.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan ekspresi terkomplemen bertingkat dengan De Morgan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi Boolean dengan banyak garis komplemen atas (overbar) menjadi bentuk SOP atau POS ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi memecah bar paling panjang terlebih dahulu (top-down)</li>
    <li>Pemakaian tanda kurung ketat agar tidak mengubah prioritas operator AND di atas OR</li>
    <li>Pemeriksaan akhir terhadap penyerapan (absorption) dan hukum konsensus</li>
    <li>Rujukan: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Generalisasi De Morgan $n$-variabel: $\overline{x_1 + x_2 + \dots + x_n} = \overline{x_1}\,\overline{x_2}\cdots\overline{x_n}$ dan $\overline{x_1 x_2 \cdots x_n} = \overline{x_1} + \overline{x_2} + \dots + \overline{x_n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali mematahkan satu garis bar di atas operator: (1) putus bar menjadi segmen per suku; (2) ubah operator $+$ menjadi $\cdot$ atau sebaliknya; (3) beri kurung pada suku hasil perubahan dari $\cdot$ ke $+$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan $F = \overline{\overline{AB} + \overline{C+D}}$: patahkan bar atas menjadi $\overline{\overline{AB}} \cdot \overline{\overline{C+D}} = AB(C+D) = ABC + ABD$. Latihan: sederhanakan $G = \overline{A + \overline{B(C + \overline{D})}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma minimisasi tabular Quine-McCluskey.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan hukum Boolean dasar dari Bab 5 dan prinsip dualitas dari Bab 7 ke dalam aplikasi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematahkan bar atas $\overline{A \cdot B + C}$ menjadi $\overline{A} + \overline{B} \cdot \overline{C}$ tanpa menambahkan tanda kurung pada $(\overline{A} + \overline{B})$.</p>
  </details>

  <details>
  <summary><h3>E. Menghindari jebakan kesalahan tanda kurung dan dekomposisi parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan memperbaiki kekeliruan umum penerapan De Morgan pada ekspresi gabungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan klasik: mematahkan bar di atas variabel tunggal namun lupa mengganti operator</li>
    <li>Kesalahan mengabaikan presedensi operator AND sebelum OR saat menyubstitusi</li>
    <li>Prosedur verifikasi cepat menggunakan substitusi 2 kombinasi uji kritis</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji pembeda cepat: $\overline{A \cdot B} \ne \overline{A} \cdot \overline{B}$ dan $\overline{A + B} \ne \overline{A} + \overline{B}$ (keduanya hanya sama pada kasus $A=B$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah penyederhanaan, uji titik di mana $A \ne B$ (misal $A=0, B=1$) untuk langsung membedakan kesalahan pertukaran operator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $A=0, B=1$: $\overline{A \cdot B} = \overline{0} = 1$, sedangkan versi salah $\overline{A} \cdot \overline{B} = 1 \cdot 0 = 0$ (langsung terdeteksi berbeda). Latihan: temukan kombinasi uji yang membedakan $\overline{A + BC}$ dari bentuk salah $\overline{A} + \overline{B}\,\overline{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan galat aljabar manual saat perancangan rangkaian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian analisis logika abstrak sebelum masuk ke karakteristik listrik riil pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji hasil transformasi De Morgan hanya pada titik $A=B=0$ dan $A=B=1$ yang kebetulan menyembunyikan kesalahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Karakteristik Listrik Gerbang: VOH, VOL, VIH, VIL, dan Margin Derau</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan logika biner abstrak dengan besaran listrik nyata: ambang tegangan keluaran/masukan, perhitungan noise margin (NMH dan NML), karakteristik alih tegangan (VTC), dan uji kompatibilitas sinyal.</p>

  <details>
  <summary><h3>A. Definisi VOH, VOL, VIH, dan VIL pada lembar data (datasheet)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca empat parameter tegangan logika utama dari lembar data IC TTL dan CMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna VOH(min) dan VOL(max) sebagai jaminan tegangan keluaran</li>
    <li>Makna VIH(min) dan VIL(max) sebagai batas pengenalan masukan</li>
    <li>Syarat keberhasilan transmisi logika: VOH(min) >= VIH(min) dan VOL(max) <= VIL(max)</li>
    <li>Rujukan: Texas Instruments (2019), Understanding and Interpreting Standard-Logic Data Sheets (SZZA036C)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$V_{OH}$: tegangan keluaran HIGH minimum terjamin; $V_{OL}$: tegangan keluaran LOW maksimum terjamin; $V_{IH}$: ambang masukan HIGH minimum; $V_{IL}$: ambang masukan LOW maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi kompatibilitas statis: $V_{OH,\min} \gt V_{IH,\min}$ dan $V_{OL,\max} \lt V_{IL,\max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 74LS (TTL, $V_{CC}=5\text{ V}$): $V_{OH,\min}=2{,}7\text{ V}$, $V_{OL,\max}=0{,}5\text{ V}$, $V_{IH,\min}=2{,}0\text{ V}$, $V_{IL,\max}=0{,}8\text{ V}$. Seluruh syarat kompatibilitas terpenuhi. Latihan: baca empat nilai yang sama untuk keluarga 74HC pada $V_{CC}=5\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter kondisi statis (DC); tidak mencakup efek transien pantulan kabel.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menghitung margin derau pada subbab B dan antarmuka lintas keluarga pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tipikal $V_{OH}$ (mis. $3{,}4\text{ V}$ pada TTL) alih-alih nilai terburuk terjamin $V_{OH,\min}$ ($2{,}7\text{ V}$).</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan margin derau HIGH (NMH) dan LOW (NML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketahanan rangkaian digital terhadap tegangan derau aditif pada kedua keadaan logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus NMH = VOH(min) - VIH(min) dan NML = VIL(max) - VOL(max)</li>
    <li>Perbandingan angka NMH/NML antara TTL (74LS) dan CMOS (74HC)</li>
    <li>Interpretasi sistem margin derau terkecil sebagai batas desain terlemah</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin derau (noise margin) adalah amplitudo derau tegangan DC maksimum yang masih dapat ditoleransi tanpa membuat penerima salah membaca bit logika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$NM_H = V_{OH,\min} - V_{IH,\min}$ dan $NM_L = V_{IL,\max} - V_{OL,\max}$. Margin efektif sistem $NM_{\text{eff}} = \min(NM_H, NM_L)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 74LS ($V_{CC}=5\text{ V}$): $NM_H = 2{,}7 - 2{,}0 = 0{,}7\text{ V}$ dan $NM_L = 0{,}8 - 0{,}5 = 0{,}3\text{ V}$ (sangat sempit pada LOW). Pada 74HC ($V_{CC}=5\text{ V}$): $V_{OH,\min}\approx 4{,}9\text{ V}$, $V_{IH,\min}=3{,}5\text{ V}$, $V_{IL,\max}=1{,}5\text{ V}$, $V_{OL,\max}=0{,}1\text{ V}$, sehingga $NM_H = 1{,}4\text{ V}$ dan $NM_L = 1{,}4\text{ V}$. Latihan: hitung $NM_H$ dan $NM_L$ untuk 74HC pada catu $3{,}3\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis DC kondisi tunak; derau pulsa frekuensi tinggi memiliki toleransi lebih besar karena kapasitansi masukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan apakah dua keluarga IC berbeda dapat dihubungkan langsung pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa $NM_L$ TTL 74LS hanya $0{,}3\text{ V}$ (bukan $0{,}7\text{ V}$), sehingga sangat peka terhadap ground bounce.</p>
  </details>

  <details>
  <summary><h3>C. Kurva karakteristik alih tegangan (VTC) gerbang logika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan grafik Vout terhadap Vin untuk mengidentifikasi titik ambang sakelar dan daerah penguatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi daerah datar LOW/HIGH dan lereng transisi curam</li>
    <li>Definisi titik tegangan ambang (switching threshold VM)</li>
    <li>Titik kemiringan dVout/dVin = -1 sebagai definisi analitis VIL dan VIH</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva alih tegangan (Voltage Transfer Characteristic, VTC) adalah grafik $V_{\text{out}}$ sebagai fungsi kontinu dari $V_{\text{in}}$ pada kondisi beban statis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gerbang pembalik ideal, $dV_{\text{out}}/dV_{\text{in}} = -1$ menentukan tepat dua titik batas: titik kiri ($V_{IL}$) dan titik kanan ($V_{IH}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada inverter CMOS simetris $5\text{ V}$, kurva VTC memotong garis $V_{\text{out}}=V_{\text{in}}$ tepat di $V_M = V_{CC}/2 = 2{,}5\text{ V}$, dengan pita transisi curam di sekitar $1{,}8\text{–}3{,}2\text{ V}$. Latihan: sketsakan bentuk VTC apabila transistor PMOS jauh lebih lemah dari NMOS.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pembacaan kurva VTC tingkat sistem; bukan penurunan persamaan MOSFET Shichman-Hodges.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep pita terlarang yang diperkenalkan pada Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva VTC merupakan garis lurus diagonal atau fungsi tangga vertikal sempurna pada gerbang riil.</p>
  </details>

  <details>
  <summary><h3>D. Masukan Schmitt-trigger dan fungsi histeresis terhadap derau</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat pita histeresis (VT+ dan VT-) dalam membersihkan sinyal masukan analog yang lambat atau berderau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ambang naik VT+ dan ambang turun VT-</li>
    <li>Tegangan histeresis VH = VT+ - VT-</li>
    <li>Pencegahan osilasi ganda (multiple triggering) saat transisi sinyal lambat</li>
    <li>Rujukan: Texas Instruments (2020), SN74HC14 Hex Schmitt-Trigger Inverter Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Histeresis masukan: keluaran baru berpindah bila $V_{\text{in}}$ melampaui $V_{T+}$ saat naik, atau turun di bawah $V_{T-}$ saat turun, dengan $V_H = V_{T+} - V_{T-}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selama derau puncak-ke-puncak memenuhi $V_{n,\text{pp}} \lt V_H$, tidak akan terjadi transisi palsu di sekitar ambang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IC 74HC14 ($V_{CC}=4{,}5\text{ V}$): nilai tipikal $V_{T+}\approx 2{,}5\text{ V}$ dan $V_{T-}\approx 1{,}6\text{ V}$, memberi histeresis $V_H \approx 0{,}9\text{ V}$ yang mampu meredam derau $0{,}5\text{ V}_{\text{pp}}$ dari tombol mekanis atau sensor analog. Latihan: pilih IC NAND dengan masukan Schmitt-trigger di seri 74HC.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan rangkaian komparator histeresis op-amp diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep logika dan debouncing Schmitt-trigger pada Bab 4C dengan pembacaan parameter datasheet serta menjadi solusi sinyal tepi lambat di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sinyal RC lambat langsung ke gerbang CMOS biasa (74HC00) yang tidak ber-histeresis sehingga memicu glitch dan panas.</p>
  </details>

  <details>
  <summary><h3>E. Dampak jatuh tegangan catu dan ground bounce terhadap ambang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pensaklaran simultan banyak keluaran dapat memangkas margin derau secara sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Induktansi parasitik jalur GND dan VCC pada paket IC (di/dt)</li>
    <li>Rumus tegangan lompatan tanah V = L * dI/dt</li>
    <li>Pentingnya kapasitor decoupling keramik 100 nF sedekat mungkin dengan pin VCC-GND</li>
    <li>Rujukan: Johnson &amp; Graham (1993), High-Speed Digital Design: A Handbook of Black Magic</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ground bounce adalah lonjakan tegangan sementara pada pin GND internal IC relatif terhadap bidang referensi PCB akibat arus transien pengosongan beban kapasitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{\text{bounce}} = L_{\text{pkg}} \frac{dI}{dt}$, dengan $L_{\text{pkg}}$ induktansi timah paket IC (tipikal $5\text{–}15\text{ nH}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 keluaran IC beralih bersama dengan $dI/dt = 40\text{ mA/ns}$ melalui induktansi $10\text{ nH}$, maka $V_{\text{bounce}} = 10\text{ nH} \times 40\text{ mA/ns} = 0{,}4\text{ V}$. Pada 74LS ($NM_L = 0{,}3\text{ V}$), lonjakan ini sudah cukup memicu false trigger. Latihan: hitung batas maksimum $dI/dt$ agar $V_{\text{bounce}} \le 0{,}2\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemahaman gejala tingkat sistem dan praktik decoupling dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis margin derau statis dari subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang satu kapasitor elektrolit besar di pojok PCB tanpa kapasitor keramik $100\text{ nF}$ di kaki tiap IC logika.</p>
  </details>

  <details>
  <summary><h3>F. Prosedur pengujian ambang dan margin derau di meja laboratorium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang langkah pengukuran statis empat parameter tegangan menggunakan sumber DC variabel dan multimeter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyiapan catu daya teregulasi dan beban uji representatif</li>
    <li>Penyisipan tegangan sweep 0 V ke VCC sambil mencatat Vout</li>
    <li>Pencatatan data untuk dibandingkan langsung terhadap spesifikasi datasheet</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji fungsional batas (corner verification): verifikasi apakah unit IC fisik bekerja dalam amplop $(V_{OH,\min}, V_{OL,\max}, V_{IH,\min}, V_{IL,\max})$ terjamin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung margin terukur: $NM_{H,\text{ukur}} = V_{OH,\text{ukur}} - V_{IH,\text{ukur}}$ dan $NM_{L,\text{ukur}} = V_{IL,\text{ukur}} - V_{OL,\text{ukur}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil ukur 74HC00 pada $5\text{ V}$ menunjukkan $V_{OH}=4{,}92\text{ V}$, $V_{OL}=0{,}05\text{ V}$, $V_{IH}=2{,}65\text{ V}$, dan $V_{IL}=2{,}25\text{ V}$, maka $NM_{H,\text{ukur}} = 4{,}92 - 2{,}65 = 2{,}27\text{ V}$ dan $NM_{L,\text{ukur}} = 2{,}25 - 0{,}05 = 2{,}20\text{ V}$; margin terlemah sebesar $2{,}20\text{ V}$ tetap jauh di atas jaminan terburuk datasheet ($1{,}4\text{ V}$). Latihan: susun tabel uji laboratorium untuk 1 buah IC 74LS00.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pengujian statis suhu ruang tanpa peralatan chamber suhu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari protokol verifikasi Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji IC hanya tanpa beban (open-circuit) lalu menyimpulkan tegangan keluaran akan tetap sama saat menggerakkan 10 gerbang lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Fan-Out, Fan-In, Arus Sumber/Tenggelam, dan Beban Masukan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batasan jumlah gerbang yang dapat digerakkan oleh satu keluaran (fan-out), perbedaan mendasar antara beban arus DC (TTL) dan beban kapasitif AC (CMOS), serta konsep unit load.</p>

  <details>
  <summary><h3>A. Konsep fan-in dan fan-out dalam perancangan digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan makna fan-in (jumlah masukan gerbang) dan fan-out (jumlah beban masukan yang sanggup digerakkan keluaran).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fan-in sebagai kapasitas penerimaan sinyal satu gerbang</li>
    <li>Definisi fan-out sebagai batas kipas keluaran tanpa melanggar VOH/VOL</li>
    <li>Alasan pelanggaran fan-out merusak margin derau dan memperlambat transisi</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fan-out DC: $N_{\text{fo}} = \min\!\left(\left\lfloor \frac{|I_{OH,\max}|}{|I_{IH,\max}|} \right\rfloor, \left\lfloor \frac{|I_{OL,\max}|}{|I_{IL,\max}|} \right\rfloor\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selalu nilai magnitudo arus maksimum yang dibutuhkan masukan ($I_{IH}, I_{IL}$) terhadap arus maksimum yang mampu diberikan keluaran ($I_{OH}, I_{OL}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 74LS00: $I_{OH}=-0{,}4\text{ mA}$, $I_{IH}=20\text{ }\mu\text{A}$ (rasio $=20$); $I_{OL}=8\text{ mA}$, $I_{IL}=-0{,}4\text{ mA}$ (rasio $=20$). Maka fan-out standar 74LS ke 74LS adalah $20$. Latihan: hitung fan-out saat satu 74LS00 menggerakkan gerbang 7400 TTL standar ($I_{IL}=-1{,}6\text{ mA}$, $I_{IH}=40\text{ }\mu\text{A}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas fan-out arus DC; batas dinamis kapasitif CMOS dibahas di subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan apakah diperlukan buffer/driver tambahan pada jaringan bercabang besar.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung fan-out dari kondisi HIGH ($I_{OH}/I_{IH}$) dan lupa memeriksa kondisi LOW ($I_{OL}/I_{IL}$).</p>
  </details>

  <details>
  <summary><h3>B. Arus sumber (sourcing) versus arus tenggelam (sinking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar arah aliran arus pada keadaan HIGH dan LOW serta menentukan konvensi tanda positif/negatif di lembar data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sourcing (HIGH): arus mengalir keluar dari pin keluaran menuju beban</li>
    <li>Sinking (LOW): arus mengalir masuk ke pin keluaran dari beban menuju GND</li>
    <li>Konvensi tanda datasheet: arus keluar bernilai negatif, arus masuk positif</li>
    <li>Rujukan: Horowitz &amp; Hill (2015), The Art of Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi HIGH, gerbang sumber arus sebesar $|I_{OH}|$ ke $V_{OH}$; pada kondisi LOW, gerbang menyerap arus sebesar $I_{OL}$ ke $V_{OL}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyalakan LED secara aktif-rendah: $R_{\text{lim}} = \frac{V_{CC} - V_F - V_{OL}}{I_{\text{LED}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>TTL 74LS00 jauh lebih kuat menyerap arus ($I_{OL}=8\text{ mA}$) dibanding menyuplai arus ($I_{OH}=-0{,}4\text{ mA}$). Karena itu LED indikator pada TTL wajib dipasang aktif-rendah (anoda ke VCC, katoda ke pin IC lewat resistor $390\text{ }\Omega$). Latihan: hitung $R_{\text{lim}}$ untuk LED merah ($V_F=2{,}0\text{ V}, I=5\text{ mA}$) pada $V_{CC}=5\text{ V}, V_{OL}=0{,}4\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas driver daya tinggi MOSFET diskret atau relay.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan langsung untuk antarmuka LED dan keluarga TTL pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang LED aktif-tinggi langsung dari keluaran TTL 74LS00 dan heran mengapa LED redup serta $V_{OH}$ jatuh di bawah $2\text{ V}$.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan unit load campuran lintas sub-keluarga TTL</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban total dalam satuan Unit Load (UL) apabila satu keluaran menggerakkan beberapa sub-keluarga TTL sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi 1 TTL standar unit load (1 UL = 40 uA HIGH, 1,6 mA LOW)</li>
    <li>Beban 74LS (0,5 UL HIGH, 0,25 UL LOW) dan 74ALS (0,5 UL HIGH, 0,0625 UL LOW)</li>
    <li>Penjumlahan beban arus seluruh gerbang tujuan sebelum dibandingkan dengan kemampuan penggerak</li>
    <li>Rujukan: Tocci, Widmer &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total beban arus: $I_{IH,\text{total}} = \sum_{k} n_k I_{IH,k}$ dan $I_{IL,\text{total}} = \sum_{k} n_k |I_{IL,k}|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian aman secara DC apabila $I_{IH,\text{total}} \le |I_{OH,\max}|$ dan $I_{IL,\text{total}} \le I_{OL,\max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu 74LS00 ($I_{OH}=400\text{ }\mu\text{A}, I_{OL}=8\text{ mA}$) menggerakkan 3 gerbang 7400 ($120\text{ }\mu\text{A}, 4{,}8\text{ mA}$) dan 4 gerbang 74LS ($80\text{ }\mu\text{A}, 1{,}6\text{ mA}$). Total beban: $200\text{ }\mu\text{A} \le 400\text{ }\mu\text{A}$ dan $6{,}4\text{ mA} \le 8\text{ mA}$ (AMAN!). Latihan: tentukan berapa gerbang 74LS tambahan yang masih bisa dihubungkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus beban arus bipolar; pada CMOS arus statis masukan hanya $\pm 1\text{ }\mu\text{A}$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah perancangan sistem campuran di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka fan-out tunggal '10' atau '20' tanpa mengecek jenis sub-keluarga beban.</p>
  </details>

  <details>
  <summary><h3>D. Beban kapasitif dan fan-out dinamis pada gerbang CMOS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa fan-out CMOS praktis dibatasi oleh waktu naik/turun (kapasitansi) bukan arus bocor DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus bocor masukan CMOS yang sangat kecil (sekitar <= 1 uA)</li>
    <li>Kapasitansi masukan per pin gerbang Cin (tipikal 3–10 pF)</li>
    <li>Penurunan kecepatan pensaklaran sebanding dengan konstanta waktu RC total</li>
    <li>Rujukan: Texas Instruments (2019), SN74HC00 Quadruple 2-Input Positive-NAND Gates Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi beban total: $C_{L,\text{total}} = C_{\text{trace}} + \sum_{k=1}^{N} C_{\text{in},k}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahan tunda propagasi proporsional terhadap beban: $\Delta t_{pd} \approx k_C \cdot (C_{L,\text{total}} - C_{L,\text{ref}})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 74HC00 memiliki $C_{\text{in}}=3{,}5\text{ pF}$ per pin dan jalur PCB menyumbang $10\text{ pF}$, maka menggerakkan 20 masukan CMOS memberikan $C_L = 10 + 70 = 80\text{ pF}$. Meskipun arus DC hanya $20\text{ }\mu\text{A}$, tunda propagasi akan membesar secara nyata dibanding rating $50\text{ pF}$. Latihan: hitung batas jumlah pin masukan jika anggaran $C_L$ maksimum $50\text{ pF}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model kapasitif terpusat (lumped capacitance); jalur panjang berkecepatan tinggi memerlukan teori saluran transmisi.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke rumus daya dinamis $P = C_L V^2 f$ pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu gerbang CMOS dapat menggerakkan 1.000 masukan CMOS lain tanpa penurunan kecepatan.</p>
  </details>

  <details>
  <summary><h3>E. Strategi buffering untuk mendistribusikan fan-out besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi beban fan-out besar menggunakan pohon buffer (misalnya 74HC244 atau 74HC14) secara seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan gerbang buffer arus tinggi untuk jalur clock atau reset</li>
    <li>Pohon buffer 2 tingkat untuk menjaga simetri tunda (skew minimal)</li>
    <li>Larangan memparalelkan keluaran push-pull dari dua IC berbeda sembarangan</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buffer distribusi membagi $N$ beban menjadi $M$ cabang sehingga tiap buffer hanya memikul $N/M$ beban kapasitif atau arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membagi 32 beban agar masing-masing cabang $\le 8$ beban, pasang 1 penggerak utama ke 4 buffer paralel (setiap buffer menggerakkan 8 beban).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur reset aktif-rendah untuk 16 IC TTL dapat dibagi menjadi 2 cabang memakai dua gerbang 74LS04 sehingga tiap inverter hanya melayani 8 beban. Latihan: rancang pohon buffer 2 tingkat untuk sinyal clock ke 24 masukan CMOS dengan batas 6 beban per gerbang.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas buffering logika diskret 74xx; tidak mencakup PLL clock tree synthesis pada FPGA/ASIC.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari solusi rekayasa praktis pada Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan dua keluaran NAND push-pull secara langsung untuk menggandakan arus keluaran (memicu arus hubung singkat/contention).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Implementasi Tingkat Sistem: Keluarga TTL (74LS / 74F)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas arsitektur fungsional tingkat sistem keluarga Transistor-Transistor Logic (TTL), meliputi keluaran totem-pole, open-collector, tri-state, serta perbandingan sub-keluarga 74LS dan 74F.</p>

  <details>
  <summary><h3>A. Gambaran arsitektur gerbang NAND TTL (totem-pole output)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja tiga blok fungsional gerbang NAND TTL (input multi-emitter, phase splitter, dan keluaran totem-pole).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran transistor masukan multi-emitter yang menjelaskan arus IL mengalir keluar</li>
    <li>Tahap pembagi fasa (phase splitter) untuk memicu transistor atas dan bawah</li>
    <li>Keunggulan tahap keluaran totem-pole berimpedansi rendah</li>
    <li>Rujukan: Sedra &amp; Smith (2020), Microelectronic Circuits (8th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran totem-pole menggunakan dua transistor BJT tersusun vertikal (pull-up aktif dan pull-down aktif) yang bekerja saling berlawanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan keluaran HIGH terbatasi oleh drop basis-emitor dan dioda geser: $V_{OH} \approx V_{CC} - 2V_{BE} \approx 3{,}4\text{ V}$ (tipikal pada $5\text{ V}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena transistor atas hanya terhubung lewat resistor pembatas dan dioda, $V_{OH}$ TTL tidak pernah mencapai penuh $5\text{ V}$. Saat keluaran berpindah dari LOW ke HIGH, lonjakan arus singkat dapat terjadi bila kedua transistor tumpang tindih konduksi. Latihan: sebutkan mengapa masukan TTL yang terbuka terbaca sebagai logika 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran fungsional tingkat blok; tidak melakukan analisis bias titik-Q DC transistor per transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik nilai $V_{OH}=2{,}7\text{ V}$ dan $I_{IL}=-0{,}4\text{ mA}$ dari Bab 15 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keluaran totem-pole dua gerbang TTL boleh dihubungkan bersama untuk melakukan fungsi wired-AND.</p>
  </details>

  <details>
  <summary><h3>B. Keluaran open-collector dan penerapan wired-AND</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistor pull-up untuk gerbang TTL open-collector serta menggunakannya untuk bus logika wired-AND.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan transistor pull-up internal pada gerbang seperti 74LS05/74LS01</li>
    <li>Kebutuhan wajib resistor pull-up eksternal ke tegangan rel tujuan</li>
    <li>Realisasi fungsi wired-AND tanpa menambah gerbang AND fisik</li>
    <li>Rujukan: Texas Instruments (2018), SN74LS05 Hex Inverters with Open-Collector Outputs Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran open-collector hanya mampu menarik jalur ke LOW (sinking); kondisi HIGH dihasilkan oleh resistor pull-up eksternal $R_p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas bawah: $R_{p,\min} = \frac{V_{CC} - V_{OL,\max}}{I_{OL,\max} - I_{IL,\text{load}}}$. Batas atas: $R_{p,\max} = \frac{V_{CC} - V_{OH,\min}}{n \cdot I_{OH,\text{leak}} + m \cdot I_{IH,\text{load}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghubungkan 3 keluaran open-collector 74LS01 ($I_{OL}=8\text{ mA}$) dengan 1 pull-up ke $5\text{ V}$ membentuk $Y = \overline{AB} \cdot \overline{CD} \cdot \overline{EF}$. Nilai praktis $R_p = 2{,}2\text{ k}\Omega$ hingga $4{,}7\text{ k}\Omega$ menyeimbangkan kecepatan naik dan batas arus LOW ($5/2200 \approx 2{,}3\text{ mA} \lt 8\text{ mA}$). Latihan: hitung $R_{p,\min}$ jika 1 keluaran juga menggerakkan LED $5\text{ mA}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus bus kecepatan rendah-menengah; bus I2C modern dibahas singkat sebagai analogi open-drain CMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada konversi level tegangan ke atas (mis. 5 V ke 12 V) dan antarmuka pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang resistor pull-up sehingga keluaran open-collector tidak pernah sanggup naik ke logika 1.</p>
  </details>

  <details>
  <summary><h3>C. Keluaran tiga keadaan (tri-state / 3-state) untuk berbagi bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca spesifikasi listrik keluaran tri-state keluarga TTL (arus bocor Hi-Z dan waktu enable/disable tPZH/tPZL) sebagai kelanjutan konsep bus Bab 4D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga status keluaran: LOW (0), HIGH (1), dan High-Impedance (Hi-Z / Z)</li>
    <li>Peran sinyal kendali Output Enable (/OE) aktif-rendah</li>
    <li>Bahaya bus contention bila dua gerbang aktif bersama mengeluarkan nilai berlawanan</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode Hi-Z melepaskan keluaran secara elektrik (arus bocor mikroampere) seolah-olah kabel tidak tersambung secara fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan eksklusivitas bus: untuk $k$ driver tri-state pada satu garis data, jumlah driver dengan $OE_i = 1$ harus $\le 1$ setiap saat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada buffer oktal 74LS244, saat $\overline{OE}=1$, kedelapan jalur keluaran berada di kondisi Hi-Z sehingga perangkat lain bebas memakai bus data. Latihan: gambarkan skema kendali dua buffer tri-state agar mustahil aktif serentak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip bus data 1-arah; tidak membahas protokol arbitrase bus PCI/AXI.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan antara wired-AND (open-collector) dan multiplexing bus (tri-state).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kondisi Hi-Z sama dengan logika 0 (padahal Hi-Z adalah status mengambang berimpedansi tinggi).</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan sub-keluarga TTL: 74LS versus 74F dan 74ALS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian sub-keluarga TTL secara tepat berdasarkan trade-off kecepatan dan konsumsi daya statis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran dioda Schottky dalam mencegah kejenuhan dalam (deep saturation) BJT</li>
    <li>Perbandingan tunda propagasi (tpd) dan disipasi daya per gerbang</li>
    <li>Produk Daya-Tunda (Power-Delay Product, PDP) sebagai metrik efisiensi energi</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Power-Delay Product: $\text{PDP} = P_{\text{avg}} \times t_{pd}$, dinyatakan dalam satuan pikojoule ($\text{pJ}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin kecil nilai PDP, semakin efisien suatu keluarga logika menukar daya dengan kecepatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan per gerbang: 74LS ($P\approx 2\text{ mW}$, $t_{pd}\approx 10\text{ ns}$, $\text{PDP}\approx 20\text{ pJ}$) versus 74F Fast ($P\approx 5{,}5\text{ mW}$, $t_{pd}\approx 3\text{ ns}$, $\text{PDP}\approx 16{,}5\text{ pJ}$) versus 74ALS ($P\approx 1{,}2\text{ mW}$, $t_{pd}\approx 4\text{ ns}$, $\text{PDP}\approx 4{,}8\text{ pJ}$). Latihan: hitung total daya diam 20 gerbang 74LS dibanding 20 gerbang 74F.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan karakteristik historis dan perawatan sistem 5 V; tidak mencakup ECL atau BiCMOS.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama sebelum masuk ke keluarga CMOS di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti IC 74LS dengan 74F tanpa memperhitungkan lonjakan arus catu dan refleksi sinyal akibat tepi yang jauh lebih cepat.</p>
  </details>

  <details>
  <summary><h3>E. Toleransi catu daya, rentang suhu, dan seri 54xx versus 74xx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kode awalan (74 vs 54) dan syarat regulasi tegangan catu pada implementasi TTL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang tegangan catu ketat TTL: 4,75 V hingga 5,25 V (+-5%)</li>
    <li>Perbedaan suhu kerja seri komersial 74xx (0–70 C) dan militer 54xx (-55–125 C)</li>
    <li>Kepekaan TTL terhadap tegangan lebih di atas 5,5 V</li>
    <li>Rujukan: Tocci, Widmer &amp; Moss (2017), Digital Systems: Principles and Applications (12th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi catu 74LS: $V_{CC} = 5{,}0\text{ V} \pm 5\%$ ($4{,}75\text{–}5{,}25\text{ V}$). Seri 54LS: $V_{CC} = 5{,}0\text{ V} \pm 10\%$ ($4{,}5\text{–}5{,}5\text{ V}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkaian tidak dijamin bekerja sesuai spesifikasi apabila tegangan catu jatuh di bawah $4{,}75\text{ V}$ atau melebihi $5{,}25\text{ V}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat baterai AA alkaline ($4 \times 1{,}5 = 6{,}0\text{ V}$) tidak boleh langsung dihubungkan ke IC 74LS00 tanpa regulator $5\text{ V}$ (misalnya LM7805 atau buck converter) karena berisiko merusak junction basis-emitor. Latihan: tentukan apakah IC 74LS cocok dipakai langsung pada ruang mesin kendaraan bersuhu $95^\circ\text{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas operasi lembar data tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan alasan CMOS berrentang catu lebar mendominasi perangkat baterai pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan IC 74LS langsung dari catu $3{,}3\text{ V}$ dengan harapan tetap berfungsi sebagai gerbang normal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Implementasi Tingkat Sistem: Keluarga CMOS (74HC / 74HCT / 4000)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas karakteristik sistem keluarga Complementary Metal-Oxide-Semiconductor (CMOS): konsumsi daya statis sangat rendah, rentang catu daya lebar, perlindungan ESD, dan varian 74HC, 74HCT, serta seri 4000.</p>

  <details>
  <summary><h3>A. Prinsip kerja CMOS tingkat sistem: jaringan pull-up dan pull-down komplementer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa gerbang CMOS statis hampir tidak menarik arus DC saat diam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan komplementer PMOS (ke VDD) dan NMOS (ke GND)</li>
    <li>Tidak pernah ada jalur arus DC langsung dari VDD ke GND pada kondisi stabil</li>
    <li>Tegangan keluaran penuh rail-to-rail (mendekati 0 V dan mendekati VDD)</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi statis tanpa beban arus DC, keluaran CMOS mencapai $V_{OH} \approx V_{DD}$ dan $V_{OL} \approx 0\text{ V}$ dengan arus diam $I_{DDQ}$ orde mikroampere atau kurang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daya statis: $P_{\text{statis}} = V_{DD} \cdot I_{DDQ}$. Pada $V_{DD}=5\text{ V}$ dan $I_{DDQ}=2\text{ }\mu\text{A}$, $P_{\text{statis}} = 10\text{ }\mu\text{W}$ per paket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kalkulator atau jam saku berbasis CMOS hanya memakan arus mikroampere saat siaga, sehingga satu baterai kancing mampu bertahan bertahun-tahun. Latihan: bandingkan daya statis satu IC 74HC00 ($10\text{ }\mu\text{W}$) dengan satu IC 74LS00 ($\approx 10\text{ mW}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Gambaran fungsional tingkat sistem; TIDAK membahas desain ukuran W/L transistor atau tata letak sel VLSI.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap TTL pada Bab 17 dan dasar perhitungan daya dinamis di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gerbang CMOS tidak mengonsumsi daya sama sekali pada frekuensi kerja puluhan megahertz.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan seri 4000, 74HC, dan 74HCT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian CMOS yang tepat untuk aplikasi baterai tegangan tinggi (4000), sistem cepat 2–6 V (74HC), atau kompatibel TTL (74HCT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri CD4000B: catu 3 V–15 V, lambat (~60–120 ns), tahan derau sangat tinggi</li>
    <li>Seri 74HC: catu 2 V–6 V, cepat (~8–10 ns pada 5 V), ambang simetris CMOS</li>
    <li>Seri 74HCT: catu 4,5 V–5,5 V, ambang masukan kompatibel TTL (VIL=0,8 V, VIH=2,0 V)</li>
    <li>Rujukan: Texas Instruments (2020), High-Speed CMOS Logic Data Book (SCLS100)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Huruf 'T' pada 74HCT menandakan Transistor-Transistor Logic input compatibility, sedangkan keluaran tetap rail-to-rail CMOS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 74HCT setiap kali keluaran TTL 5 V ($V_{OH,\min}=2{,}7\text{ V}$) harus dibaca dengan aman oleh sistem CMOS 5 V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gerbang 74HC00 ($V_{IH,\min}=3{,}5\text{ V}$) berisiko salah membaca keluaran HIGH $2{,}7\text{ V}$ dari 74LS00. Menggantinya dengan 74HCT00 ($V_{IH,\min}=2{,}0\text{ V}$) menuntaskan ketidakcocokan seketika. Latihan: pilih keluarga IC terbaik untuk sensor logika $12\text{ V}$ yang menggunakan baterai.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keluarga logika diskret through-hole dan SMD umum; tidak mengulas sub-seri tegangan sangat rendah (1,2 V).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembahasan antarmuka lintas keluarga pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur 74HC dan 74HCT di papan 5 V tanpa memeriksa ambang masukan saat ada sumber TTL.</p>
  </details>

  <details>
  <summary><h3>C. Keluaran open-drain CMOS dan resistor pull-up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan gerbang open-drain CMOS (mis. 74HC05/74LVC1G07) untuk level shifting naik dan bus bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan fungsional open-drain CMOS terhadap open-collector TTL</li>
    <li>Konfigurasi bus multi-perangkat (misalnya garis I2C SDA/SCL)</li>
    <li>Pengaruh ukuran resistor pull-up terhadap waktu naik t_r = 2,2 * R_p * C_bus</li>
    <li>Rujukan: NXP Semiconductors (2021), I2C-bus Specification and User Manual (UM10204)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran open-drain hanya menyediakan transistor NMOS pull-down; arus penarik ke HIGH ditentukan sepenuhnya oleh resistor pull-up $R_p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu naik 10% ke 90% ($\ln(0{,}9/0{,}1) \approx 2{,}2$): $t_r \approx 2{,}2\,R_p\,C_{\text{bus}}$. (Bandingkan dengan konvensi 30%–70% pada Bab 4E: $\ln(0{,}7/0{,}3) \approx 0{,}8473\,R_p\,C_{\text{bus}}$.) Arus saat LOW: $I_{\text{sink}} = V_{\text{pull}}/R_p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bus berkapasitansi $C_{\text{bus}}=100\text{ pF}$ dengan $R_p=4{,}7\text{ k}\Omega$, waktu naik $t_r \approx 2{,}2 \times 4700 \times 100\text{ pF} \approx 1{,}03\text{ }\mu\text{s}$. Jika $R_p$ diperkecil menjadi $1\text{ k}\Omega$, $t_r$ turun menjadi $220\text{ ns}$ namun arus LOW meningkat 4,7 kali. Latihan: hitung $R_p$ maksimum agar $t_r \le 300\text{ ns}$ pada $C_{\text{bus}}=50\text{ pF}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada rangkaian open-drain gerbang tunggal; bukan perancangan PHY bus kecepatan gigabit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya teknik konversi level tegangan pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan resistor pull-up $100\text{ k}\Omega$ untuk sinyal pulsa cepat sehingga bentuk gelombang berubah menjadi gigi gergaji.</p>
  </details>

  <details>
  <summary><h3>D. Bahaya masukan mengambang, sinyal tepi lambat, dan latch-up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah tiga mode kegagalan khas CMOS melalui disiplin tata letak dan terminasi masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus tembus (shoot-through current) saat masukan berada di daerah tengah 0,2–0,8 VDD</li>
    <li>Kebutuhan waktu transisi masukan maksimum (tipikal <= 500 ns pada 74HC 5 V)</li>
    <li>Fenomena latch-up akibat tegangan masukan melebihi VDD + 0,5 V atau di bawah GND - 0,5 V</li>
    <li>Rujukan: Texas Instruments (2016), Implications of Slow or Floating CMOS Inputs Application Report (SCBA004D)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latch-up adalah terpicunya struktur tiristor parasitik PNPN internal CMOS yang menciptakan jalur hubung singkat antara VDD dan GND.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga tegangan masukan setiap pin di dalam batas aman: $-0{,}5\text{ V} \le V_{\text{in}} \le V_{DD} + 0{,}5\text{ V}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghubungkan keluaran sensor $5\text{ V}$ ke IC CMOS $3{,}3\text{ V}$ tanpa tahanan seri atau level shifter dapat menyuntikkan arus lewat dioda klem ESD dan memicu pemanasan berlebih atau latch-up. Latihan: sebutkan 2 tindakan preventif saat menghubungkan sakelar mekanis ke pin masukan 74HC00.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan tingkat papan PCB (board-level); bukan tata letak guard ring silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan penanganan masukan tak terpakai di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin masukan gerbang sisa pada IC CMOS tidak tersambung (floating) saat pengujian prototipe.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan Electrostatic Discharge (ESD) saat perakitan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prosedur aman elektrostatik ketika menangani dan menyolder IC CMOS di meja kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Impedansi masukan sangat tinggi membuat oksida gerbang rentan tembus oleh tegangan ribuan volt</li>
    <li>Struktur dioda klem perlindungan ESD internal pada pin IC</li>
    <li>Praktik standar: gelang anti-statis (wrist strap), alas ESD, dan solder grounded</li>
    <li>Rujukan: JEDEC (2020), JS-001 Electrostatic Discharge Sensitivity Testing (HBM)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ESD adalah pelepasan muatan listrik statis bertegangan tinggi dalam waktu sangat singkat (nanodetik) yang dapat merusak lapisan oksida tipis MOSFET secara permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Energi pelepasan model tubuh manusia (HBM): $E = \frac{1}{2} C_{\text{HBM}} V^2$ (dengan $C_{\text{HBM}} = 100\text{ pF}$ standar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berjalan di atas karpet dapat menghasilkan muatan $V=10\text{ kV}$ ($E = \frac{1}{2}\cdot 100\text{ pF}\cdot 10^8 = 5\text{ mJ}$), jauh melampaui batas ketahanan lapisan gerbang CMOS tanpa proteksi. Latihan: susun daftar periksa 4 langkah penanganan aman sebelum mengambil IC 74HC dari kemasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pengujian pabrik CDM/MM secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol keselamatan perakitan pada studi kasus Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kerusakan ESD selalu mematikan IC seketika (padahal kerusakan laten sering baru muncul minggu-minggu berikutnya).</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Antarmuka Lintas Keluarga Logika: TTL, CMOS 5 V, dan 3,3 V</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan panduan praktis menghubungkan gerbang antar-keluarga dan antar-domain tegangan secara aman tanpa melanggar ambang logika maupun arus masukan/keluaran.</p>

  <details>
  <summary><h3>A. Antarmuka TTL 5 V menggerakkan CMOS 5 V (74HC vs 74HCT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah keluaran TTL boleh langsung masuk ke CMOS 5 V dan memperbaiki ketidakcocokan tegangan HIGH.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah klasik: VOH(min) TTL sebesar 2,7 V berada di bawah VIH(min) 74HC sebesar 3,5 V</li>
    <li>Solusi 1: menambahkan resistor pull-up eksternal (mis. 2,2 kOhm) ke 5 V</li>
    <li>Solusi 2: menggunakan keluarga penyangga 74HCT yang memiliki ambang kompatibel TTL</li>
    <li>Rujukan: Texas Instruments (2019), Logic Guide (SDYB001)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakcocokan arah TTL $\to$ 74HC: $V_{OH,\min,\text{TTL}} = 2{,}7\text{ V} \lt V_{IH,\min,\text{HC}} = 3{,}5\text{ V}$ (margin derau $NM_H = -0{,}8\text{ V}$, tidak valid).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan resistor pull-up $R_p$, keluaran TTL saat HIGH ditarik naik mendekati $V_{CC}=5\text{ V}$ sehingga memenuhi $V_{IH,\min}=3{,}5\text{ V}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika keluaran 74LS00 langsung dihubungkan ke masukan 74HC00, tegangan $2{,}8\text{ V}$ dapat terbaca acak dan menimbulkan arus tembus. Menggunakan gerbang 74HCT00 ($V_{IH,\min}=2{,}0\text{ V}$) memulihkan margin derau $NM_H = 0{,}7\text{ V}$. Latihan: hitung batas minimum $R_p$ bila 74LS00 menarik beban tambahan pull-up ke $5\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada dua IC yang berbagi satu rel catu daya $5\text{ V}$ bersama.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan angka spesifikasi tegangan yang telah diturunkan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh IC seri 74xx dapat dihubungkan langsung hanya karena sama-sama memakai catu $5\text{ V}$.</p>
  </details>

  <details>
  <summary><h3>B. Antarmuka CMOS 5 V menggerakkan TTL 5 V</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas fan-out arus ketika gerbang CMOS 5 V (74HC) menggerakkan beban masukan TTL (74LS atau 7400).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompatibilitas tegangan: VOH (~4,9 V) > VIH (2,0 V) dan VOL (~0,1 V) < VIL (0,8 V) sudah aman</li>
    <li>Kendala utama terletak pada kapasitas arus sinking IOL CMOS (biasanya 4 mA pada 74HC)</li>
    <li>Perhitungan tepat jumlah maksimum beban TTL yang boleh digerakkan</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesesuaian arah CMOS $\to$ TTL: batas kritis selalu arus LOW ($I_{OL,\text{CMOS}} \ge N \cdot |I_{IL,\text{TTL}}|$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah beban maksimum: $N_{\max} = \lfloor I_{OL,\max,\text{CMOS}} / |I_{IL,\max,\text{TTL}}| \rfloor$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu gerbang 74HC00 ($I_{OL}=4\text{ mA}$) menggerakkan 74LS ($|I_{IL}|=0{,}4\text{ mA}$) mampu melayani $\lfloor 4 / 0{,}4 \rfloor = 10$ masukan 74LS. Namun bila menggerakkan 7400 standar ($|I_{IL}|=1{,}6\text{ mA}$), maksimum hanya $\lfloor 4 / 1{,}6 \rfloor = 2$ masukan. Latihan: hitung fan-out seri CD4001B ($I_{OL}=0{,}51\text{ mA}$) ke beban 74LS.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup arus DC statis pada suhu ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep fan-out Bab 16 dan struktur keluaran Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran gerbang seri CD4000B langsung ke beban TTL standar dan terkejut saat $V_{OL}$ melonjak di atas $0{,}8\text{ V}$.</p>
  </details>

  <details>
  <summary><h3>C. Antarmuka sinyal 3,3 V menuju sistem 5 V (up-shifting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaikkan aras logika mikrokontroler 3,3 V agar aman dan andal dibaca gerbang 5 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji langsung: 3,3 V CMOS menggerakkan 74HCT 5 V (VIH = 2,0 V) umumnya langsung kompatibel</li>
    <li>Ketidakcocokan jika masuk ke 74HC 5 V (VIH = 3,5 V > 3,3 V)</li>
    <li>Penggunaan buffer 74HCT atau open-drain dengan pull-up 5 V</li>
    <li>Rujukan: Texas Instruments (2018), Voltage-Level Translation Guide (SLYY100)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Up-shifting memastikan tegangan logika HIGH dari domain tegangan rendah ($3{,}3\text{ V}$) melampaui $V_{IH,\min}$ domain tegangan tinggi ($5\text{ V}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $3{,}3\text{ V} \to 74\text{HCT}5\text{ V}$: $NM_H = V_{OH,\min,3{,}3\text{V}} - 2{,}0\text{ V} \approx 2{,}9 - 2{,}0 = 0{,}9\text{ V}$ (aman).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keluaran UART atau SPI dari papan $3{,}3\text{ V}$ dapat dilewatkan terlebih dahulu ke gerbang 74HCT125 ($V_{CC}=5\text{ V}$) untuk mendapatkan sinyal $5\text{ V}$ penuh ber-margin derau tinggi. Latihan: periksa apakah sinyal $3{,}3\text{ V}$ dapat langsung menggerakkan gerbang 74HC08 $5\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arah satu-arah (unidirectional) dari $3{,}3\text{ V}$ ke $5\text{ V}$.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan teknik down-shifting pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagi tegangan resistor untuk arah naik (tidak mungkin menaikkan tegangan).</p>
  </details>

  <details>
  <summary><h3>D. Antarmuka sinyal 5 V menuju sistem 3,3 V (down-shifting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan aras sinyal 5 V ke 3,3 V dengan aman memakai pembagi resistor, resistor seri + dioda klem, atau IC 5 V-tolerant.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode pembagi tegangan resistor (R1 dan R2) beserta hitung batas RC</li>
    <li>Penggunaan gerbang 5 V-tolerant (seperti seri 74LVC pada catu 3,3 V)</li>
    <li>Bahaya menyuntikkan tegangan 5 V langsung ke pin CMOS 3,3 V biasa</li>
    <li>Rujukan: Horowitz &amp; Hill (2015), The Art of Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembagi resistor: $V_{\text{out}} = V_{\text{in}} \cdot \frac{R_2}{R_1 + R_2}$. IC 5 V-tolerant dirancang tanpa dioda klem atas ke $V_{DD}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rasio $\frac{R_2}{R_1+R_2} \approx \frac{3{,}3}{5{,}0} = 0{,}66$; contoh standar $R_1 = 1{,}8\text{ k}\Omega$ dan $R_2 = 3{,}3\text{ k}\Omega$ menghasilkan $3{,}24\text{ V}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitansi masukan penerima $C_{\text{in}}=10\text{ pF}$ dengan paralel $R_1 \parallel R_2 = 1{,}17\text{ k}\Omega$, konstanta waktu RC adalah $11{,}7\text{ ns}$ (cukup cepat untuk sinyal hingga $\sim 10\text{ MHz}$). Untuk frekuensi lebih tinggi, gunakan buffer 74LVC1G17. Latihan: hitung $V_{\text{out}}$ untuk $R_1=1\text{ k}\Omega, R_2=2\text{ k}\Omega$ saat $V_{\text{in}}=5{,}2\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagi resistor tidak cocok untuk jalur bus dua-arah (bidirectional).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah fenomena latch-up dan kerusakan oksida yang dijelaskan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor sangat besar ($100\text{ k}\Omega$ dan $200\text{ k}\Omega$) untuk sinyal cepat sehingga tepi pulsa menjadi terlalu tumpul.</p>
  </details>

  <details>
  <summary><h3>E. Level shifter dua-arah berbasis MOSFET tunggal (metode NXP)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara kerja translator level dua-arah otomatis untuk bus open-drain seperti I2C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian 1 MOSFET N-channel (mis. BSS138) dan 2 resistor pull-up</li>
    <li>Aliran sinyal dari sisi rendah (3,3 V) ke tinggi (5 V) dan sebaliknya</li>
    <li>Syarat penting: tegangan ambang gerbang VGS(th) MOSFET harus di bawah 2,5 V</li>
    <li>Rujukan: NXP Semiconductors (2013), Bi-directional Level Shifter for I2C-bus (AN10441)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang MOSFET diikat ke rel tegangan rendah ($3{,}3\text{ V}$), sumber (source) ke sisi $3{,}3\text{ V}$, dan penguras (drain) ke sisi $5\text{ V}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat sisi $3{,}3\text{ V}$ ditarik LOW, $V_{GS} = 3{,}3\text{ V} \gt V_{GS(\text{th})}$ sehingga MOSFET menghantar dan menarik sisi $5\text{ V}$ ke LOW. Saat sisi $5\text{ V}$ ditarik LOW, dioda badan internal menarik sisi $3{,}3\text{ V}$ turun terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu modul kecil berisi dua MOSFET BSS138 dan empat resistor $10\text{ k}\Omega$ mampu menghubungkan bus I2C $3{,}3\text{ V}$ dan $5\text{ V}$ dua-arah tanpa pin kontrol arah. Latihan: jelaskan apa yang terjadi apabila pin gate MOSFET keliru dihubungkan ke $5\text{ V}$ alih-alih $3{,}3\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus bus open-drain kecepatan rendah-menengah (I2C/SMBus); bukan untuk push-pull SPI 50 MHz.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian topik antarmuka perangkat keras sebelum analisis waktu dan daya di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan MOSFET daya standar dengan $V_{GS(\text{th})} = 4\text{ V}$ sehingga gagal menyala pada sisi $3{,}3\text{ V}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Waktu Tunda Propagasi, Hazard Logika, dan Disipasi Daya Dinamis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis perilaku dinamis rangkaian gerbang nyata: tunda propagasi (tPHL/tPLH), analisis jalur kritis, kemunculan glitch/hazard kombinasional, serta perhitungan daya dinamis CMOS.</p>

  <details>
  <summary><h3>A. Definisi tPHL, tPLH, tpd, serta waktu naik/turun (tr/tf)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur dan membedakan empat parameter pewaktuan utama pada bentuk gelombang masukan dan keluaran gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran tPHL dan tPLH antara titik 50% masukan ke 50% keluaran</li>
    <li>Pengukuran waktu naik (tr) dan waktu turun (tf) antara titik 10% dan 90%</li>
    <li>Tunda propagasi rata-rata tpd = (tPHL + tPLH) / 2</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$t_{PHL}$: waktu tunda saat keluaran berpindah dari HIGH ke LOW; $t_{PLH}$: waktu tunda saat keluaran berpindah dari LOW ke HIGH.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda propagasi nominal: $t_{pd} = \frac{t_{PHL} + t_{PLH}}{2}$. Untuk perhitungan batas terburuk frekuensi kerja, gunakan $t_{pd,\max} = \max(t_{PHL,\max}, t_{PLH,\max})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gerbang 74HC00 pada $5\text{ V}, C_L=50\text{ pF}$ memiliki $t_{PHL,\max}=18\text{ ns}$ dan $t_{PLH,\max}=20\text{ ns}$, maka $t_{pd}=19\text{ ns}$ dan batas terburuk jalur tunggal adalah $20\text{ ns}$. Latihan: sketsakan bentuk gelombang keluaran terhadap pulsa masukan persegi dengan $t_{PHL} \lt t_{PLH}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter tingkat gerbang diskret; efek saluran transmisi dibahas pada rumpun desain PCB kecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan waktu tempuh jalur kritis pada subbab B dan glitch pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $t_{pd}$ dari ujung awal 0% ke ujung akhir 100% alih-alih titik referensi 50%.</p>
  </details>

  <details>
  <summary><h3>B. Analisis jalur kritis (critical path) dan frekuensi maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan lintasan sinyal paling lambat pada rangkaian kombinasional multi-tingkat untuk menghitung batas kecepatan sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran semua lintasan dari tiap masukan menuju tiap keluaran</li>
    <li>Penjumlahan tunda propagasi maksimum di sepanjang lintasan terpanjang</li>
    <li>Hubungan antara tunda jalur kritis dan periode clock minimum</li>
    <li>Rujukan: Harris &amp; Harris (2021), Digital Design and Computer Architecture (ARM Edition)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur kritis adalah lintasan logika berurutan dari masukan ke keluaran dengan total akumulasi waktu tunda paling besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$t_{\text{crit}} = \max_{\text{jalur } p} \sum_{g \in p} t_{pd,\max}(g)$, dan batas laju clock $f_{\max} \le \frac{1}{t_{\text{crit}} + t_{\text{setup}} + t_{\text{clk-q}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian dengan 3 tingkat gerbang NAND ($20\text{ ns}$) dan 1 tingkat XOR ($25\text{ ns}$) di jalur kritis memiliki $t_{\text{crit}} = 3(20) + 25 = 85\text{ ns}$. Mengabaikan register, batas laju kombinasional maksimum adalah $1/85\text{ ns} \approx 11{,}8\text{ MHz}$. Latihan: bandingkan $t_{\text{crit}}$ rantai 7 gerbang versus pohon 3 tingkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis blok kombinasional; analisis setup/hold time mendalam ada di rumpun Sistem Sekuensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dampak nyata optimasi pohon gerbang dari Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung frekuensi maksimum memakai tunda tipikal (bukan tunda maksimum terburuk pada lembar data).</p>
  </details>

  <details>
  <summary><h3>C. Hazard statis (static-1 dan static-0) serta glitch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi potensi kemunculan pulsa sempit palsu (glitch) saat satu masukan berubah pada rangkaian kombinasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab fisik: perbedaan panjang lintasan (race condition) menuju gerbang akhir</li>
    <li>Static-1 hazard: keluaran seharusnya tetap 1 tetapi turun sesaat ke 0</li>
    <li>Static-0 hazard: keluaran seharusnya tetap 0 tetapi melonjak sesaat ke 1</li>
    <li>Rujukan: Roth &amp; Kinney (2014), Fundamentals of Logic Design (7th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glitch adalah transisi keluaran sementara yang tidak diinginkan akibat ketidakserempakan kedatangan sinyal pada rangkaian kombinasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada peta Karnaugh untuk SOP, static-1 hazard terjadi apabila terdapat dua kotak bernilai 1 yang bertetanggaan namun tidak tercakup oleh satu lingkaran kelompok suku yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada fungsi $F = AB + \overline{A}C$ saat $B=1, C=1$ dan $A$ berubah $1 \to 0$: jika inverter $\overline{A}$ terlambat $10\text{ ns}$, kedua suku bernilai $0$ bersamaan selama $10\text{ ns}$ sehingga muncul glitch static-1 turun ke 0. Latihan: identifikasi pasangan suku penyebab glitch pada $F = XY + \overline{X}Z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada hazard satu-masukan berubah (single-input change); hazard fungsi multi-masukan tidak diuraikan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi penghilangannya dibahas langsung pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rangkaian yang sudah minimal menurut K-map otomatis bebas dari glitch.</p>
  </details>

  <details>
  <summary><h3>D. Penghilangan hazard dengan suku konsensus redundan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan suku konsensus pada fungsi SOP/POS guna mengeliminasi static hazard secara permanen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema konsensus: AB + A'C + BC = AB + A'C</li>
    <li>Penambahan jembatan lingkaran K-map di antara dua kelompok bertetanggaan</li>
    <li>Trade-off antara jumlah gerbang bertambah dan jaminan keluaran bebas glitch</li>
    <li>Rujukan: Wakerly (2018), Digital Design: Principles and Practices (5th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku konsensus menjamin setidaknya satu gerbang tetap aktif menahan keluaran di nilai konstan selama transisi masukan berlangsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghilangkan static-1 hazard pada $F = AB + \overline{A}C$, tambahkan suku konsensus $BC$ sehingga menjadi $F = AB + \overline{A}C + BC$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat $B=1, C=1$, suku baru $BC$ bernilai konstan $1$ tidak peduli kapan $A$ dan $\overline{A}$ berubah; glitch turun ke 0 lenyap seketika. Latihan: tentukan suku konsensus POS untuk mencegah static-0 hazard pada $F = (A+B)(\overline{A}+C)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rangkaian asinkron atau keluaran kombinasional yang langsung memicu pin clock/reset.</p>

  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan optimasi jumlah gerbang pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus suku konsensus sebagai 'redundan tak berguna' saat meninjau rangkaian asinkron sensitif.</p>
  </details>

  <details>
  <summary><h3>E. Perhitungan disipasi daya dinamis pada gerbang CMOS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsumsi daya total CMOS sebagai fungsi kapasitansi beban, kuadrat tegangan catu, dan frekuensi pensaklaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen daya dinamis pengisian/pengosongan kapasitor beban (CV^2f)</li>
    <li>Komponen daya hubung singkat transien (short-circuit power) dan daya bocor statis</li>
    <li>Dampak dramatis penurunan tegangan catu dari 5 V ke 3,3 V terhadap efisiensi energi</li>
    <li>Rujukan: Texas Instruments (2019), CMOS Power Consumption and Cpd Calculation (SCAA035B)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya dinamis satu keluaran CMOS: $P_{\text{dyn}} = \alpha \cdot C_L \cdot V_{DD}^2 \cdot f$, dengan $\alpha$ faktor aktivitas transisi ($0 \le \alpha \le 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total daya per gerbang: $P_{\text{total}} = V_{DD} I_{DDQ} + (C_{pd} + C_L) V_{DD}^2 f_{\text{sw}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu gerbang CMOS dengan $C_{pd}+C_L = 40\text{ pF}$ yang beralih di $f=10\text{ MHz}$ menarik daya $40\text{ pF} \times 5^2 \times 10^7 = 10\text{ mW}$ pada $5\text{ V}$. Saat diturunkan ke $3{,}3\text{ V}$, daya turun menjadi $4{,}36\text{ mW}$ (hemat lebih dari $56\%$). Latihan: hitung penghematan daya jika tegangan turun lagi ke $1{,}8\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model orde pertama tingkat papan PCB; tidak mencakup kebocoran sub-threshold node 5 nm.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif keunggulan CMOS hemat daya dari Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap daya CMOS berbanding lurus dengan $V_{DD}$ alih-alih kuadratnya ($V_{DD}^2$).</p>
  </details>

  <details>
  <summary><h3>F. Teknik pengukuran tunda propagasi dan glitch dengan osiloskop</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan kanal osiloskop dan probe 10x agar hasil ukur waktu nanodetik tidak terdistorsi beban probe.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan probe 10x berkompensasi untuk menekan kapasitansi ukur (~10–15 pF)</li>
    <li>Penggunaan pegas ground pendek (ground spring) guna meminimalkan ringing</li>
    <li>Pengaktifan pemicu lebar pulsa (pulse-width trigger) untuk menangkap glitch langka</li>
    <li>Rujukan: Keysight Technologies (2019), Oscilloscope Probe Fundamentals Application Note</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar pita minimum osiloskop: $BW_{\min} \approx \frac{0{,}35}{t_r}$ agar tepi naik sinyal digital terbaca akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengukur sinyal dengan $t_r = 3{,}5\text{ ns}$ (seperti 74F/74HC cepat), dibutuhkan osiloskop ber-bandwidth minimal $100\text{ MHz}$ (ideal $350\text{ MHz}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel klip ground panjang ($15\text{ cm}$) menambah induktansi parasitik yang menyebabkan osilasi palsu (ringing) pada tepi pulsa sehingga dapat disangka glitch logika. Memakai pegas ground pendek meredam osilasi palsu tersebut. Latihan: hitung bandwidth minimal osiloskop untuk sinyal bertunda naik $t_r = 1{,}4\text{ ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran meja kerja standar; bukan probing aktif diferensial multi-GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada protokol pengujian kasus terpadu Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai probe mode 1x yang menambahkan kapasitansi $>100\text{ pF}$ dan langsung mengubah tunda gerbang yang sedang diukur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus Terpadu dan Verifikasi Rangkaian Gerbang Logika</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh konsep buku ke dalam satu proyek desain utuh: pemodelan spesifikasi, sintesis NAND universal, verifikasi listrik, pengawatan praktis, dan evaluasi kegagalan.</p>

  <details>
  <summary><h3>A. Studi kasus 1: sistem deteksi paritas dan alarm berbasis NAND murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sistem pemeriksa paritas genap 4-bit yang hanya memakai satu jenis IC (74HC00 quad-NAND) dari awal sampai skematik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan spesifikasi masukan (D3..D0) dan keluaran indikator alarm aktif-rendah</li>
    <li>Konstruksi 3 buah XOR 4-NAND yang dirangkai sebagai pohon seimbang</li>
    <li>Hitung jumlah gerbang total (12 NAND = 3 paket IC 74HC00)</li>
    <li>Rujukan: Morris Mano &amp; Ciletti (2018), Digital Design (6th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi alarm paritas ganjil (error aktif saat genap gagal): $P_{\text{err}} = (D_3 \oplus D_2) \oplus (D_1 \oplus D_0)$, total 3 tingkat XOR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total tunda jalur kritis: $2 \times t_{pd,\text{XOR4NAND}} = 2 \times 3\,t_{pd,\text{NAND}} = 6\,t_{pd,\text{NAND}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan IC 74HC00 ($t_{pd,\max}=20\text{ ns}$ pada $5\text{ V}$), waktu respons maksimum dari perubahan data ke keluaran alarm adalah $120\text{ ns}$. Latihan: modifikasi agar indikator alarm berwujud LED aktif-rendah beserta nilai resistor pembatas arusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyek kombinasional murni tanpa register latch memori kesalahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 8 (XOR 4-NAND), Bab 12 (paritas), dan Bab 13 (pohon seimbang).</p>

  <h4>Kesalahan umum</h4>
  <p>Merakit 3 XOR secara berantai sehingga menambah kedalaman tunda kritis menjadi $9\,t_{pd,\text{NAND}}$.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: antarmuka sakelar sensor 3,3 V ke logika 5 V</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan sinyal masukan berderau dari domain 3,3 V ke rangkaian gerbang kendali 5 V dengan aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan buffer 74HCT14 (Schmitt-trigger sekaligus kompatibel TTL/3,3 V)</li>
    <li>Perhitungan konstanta filter RC debounce tombol mekanis</li>
    <li>Evaluasi margin derau pada batas terburuk tegangan catu</li>
    <li>Rujukan: Texas Instruments (2020), SN74HCT14 Hex Schmitt-Trigger Inverter Datasheet</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu RC debounce: $\tau = R \cdot C$ dipilih di rentang $10\text{–}30\text{ ms}$ untuk meredam pantulan kontak mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tegangan transisi aman: pastikan $V_{OH,\min,3{,}3\text{V}} \gt V_{T+,\max,\text{HCT14}}$ (contoh: $V_{OH,\min} \approx 2{,}9\text{ V}$ pada CMOS 3,3 V vs $V_{T+,\max} = 2{,}0\text{–}2{,}1\text{ V}$ pada SN74HCT14).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R=10\text{ k}\Omega$ dan $C=1\text{ }\mu\text{F}$ ($\tau=10\text{ ms}$), tepi sinyal yang lambat tetap bersih tanpa osilasi ganda berkat histeresis internal 74HCT14. Latihan: pilih jenis kapasitor decoupling di kaki pin 14 (VCC) dan pin 7 (GND).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup isolasi optocoupler untuk lingkungan industri bertegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 15 (Schmitt-trigger), Bab 18 (CMOS), dan Bab 19 (antarmuka 3,3 V–5 V).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan IC 74HC14 biasa untuk sinyal 3,3 V padahal $V_{T+,\max}$ dapat mencapai di atas $3{,}15\text{ V}$.</p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa (checklist) perakitan dan penelusuran kesalahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan inspeksi fisik dan listrik sistematis sebelum dan sesudah menyalakan prototipe gerbang logika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek polaritas catu VCC/GND dan keberadaan kapasitor decoupling 100 nF tiap IC</li>
    <li>Cek seluruh kaki masukan tak terpakai sudah diikat ke VCC atau GND</li>
    <li>Pengukuran tegangan diam dan arus total untuk mendeteksi hubung singkat atau masukan mengambang</li>
    <li>Rujukan: Horowitz &amp; Hill (2015), The Art of Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur bring-up aman: batasi arus catu daya laboratorium (current limit $\approx 100\text{ mA}$) saat penyalaan perdana prototipe.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arus diam wajar papan 4 IC 74HC00 adalah $\lt 0{,}1\text{ mA}$; jika arus melebihi $10\text{ mA}$, segera matikan dan periksa pin terbalik atau mengambang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gejala klasik IC CMOS hangat saat tidak ada pulsa kerja hampir selalu disebabkan satu kaki masukan yang lupa diikat atau dua keluaran yang saling bertubrukan (contention). Latihan: susun urutan pemeriksaan 5 langkah bila keluaran gerbang macet di tegangan tengah $2{,}5\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prototipe breadboard/PCB logika diskret skala kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh disiplin rekayasa dari Bab 13 hingga Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan prototipe langsung dari adaptor arus tinggi tanpa pembatas arus saat pengujian pertama.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi menyeluruh menggunakan tabel uji dan logic analyzer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun vektor uji otomatis (test vector) untuk membuktikan seluruh kombinasi masukan bekerja sesuai spesifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel uji 16 baris untuk sistem 4-bit lengkap</li>
    <li>Pembacaan gelombang multichannel memakai logic analyzer USB berbiaya rendah</li>
    <li>Perekaman tunda propagasi dan verifikasi ketiadaan glitch kritis</li>
    <li>Rujukan: Floyd (2015), Digital Fundamentals (11th ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan uji 100% kombinasional (exhaustive testing): menguji seluruh $2^n$ pola biner masukan satu per satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n=4$ masukan, jumlah vektor uji hanyalah $2^4 = 16$ pola, dapat disapu lengkap dalam kurang dari 1 milidetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kolom keluaran logic analyzer terhadap tabel kebenaran teoretis; ketidaksesuaian pada 1 baris saja langsung menunjuk bit atau gerbang yang tertukar. Latihan: tuliskan 16 baris vektor uji untuk studi kasus alarm paritas genap 4-bit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode verifikasi formal BDD atau simulasi HDL kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional dari metode verifikasi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan logic analyzer digital saja untuk mendeteksi masalah tegangan marginal analog (tetap butuh osiloskop untuk memeriksa aras VOH/VOL).</p>
  </details>

  <details>
  <summary><h3>E. Peta jalan lanjut menuju sistem sekuensial dan desain IC/FPGA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan transisi belajar dari gerbang kombinasional diskret menuju rangkaian flip-flop, pencacah, dan bahasa deskripsi perangkat keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah berikutnya: gerbang umpan balik menjadi SR latch dan D flip-flop</li>
    <li>Pengenalan rangkaian kombinasional skala menengah (MUX, decoder, ALU)</li>
    <li>Jembatan ke rumpun Desain IC Digital, VLSI, dan FPGA untuk desain transistor maupun HDL</li>
    <li>Rujukan: Brown &amp; Vranesic (2014), Fundamentals of Digital Logic with Verilog Design (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian sekuensial menambahkan elemen memori (berbasis gerbang NAND/NOR silang) sehingga keluaran bergantung pada masukan saat ini dan keadaan sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua gerbang NAND 2-masukan yang saling diumpan balik menghasilkan latch $\overline{S}\overline{R}$ aktif-rendah, blok penyusun dasar seluruh register dan memori statis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 2 gerbang NAND yang dipelajari pada Bab 8, pembaca kini siap membangun elemen memori 1-bit pertama, lalu melanjutkan ke flip-flop ber-clock dan mesin keadaan hingga sintesis FPGA. Latihan: gambar ulang rangkaian cross-coupled NAND latch dan prediksi keluarannya saat $\overline{S}=0, \overline{R}=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai Batas Cakupan buku, pembahasan mendalam transistor CMOS, Verilog, dan FPGA tidak dilakukan di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan buku ini ke buku-buku lanjutan di rumpun Elektronika Digital dan Sistem Logika.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke pemrograman FPGA tanpa menguasai dasar universalitas, De Morgan, fan-out, dan margin derau.</p>
  </details>

</details>

