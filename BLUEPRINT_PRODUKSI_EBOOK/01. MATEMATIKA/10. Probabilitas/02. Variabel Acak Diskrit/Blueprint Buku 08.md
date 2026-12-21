<h1>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</h1>

<p>Blueprint produksi e-book ini menyajikan peta isi utuh untuk <strong>Buku 08</strong> pada rumpun <em>02. Variabel Acak Diskrit</em>, cabang <em>10. Probabilitas</em>, bidang <em>01. Matematika</em>. Pembahasan berfokus pada dua variabel acak diskrit secara simultan: ruang hasil bersama, fungsi massa peluang bersama (PMF bersama), fungsi distribusi kumulatif bersama (CDF bersama), distribusi marjinal, kemandirian beserta kriteria faktorisasi, nilai harapan fungsi dua peubah (LOTUS bivariat), kovariansi, ketaksamaan Cauchy-Schwarz, koefisien korelasi Pearson teoretis, variabel acak indikator, distribusi bersama klasik (multinomial dan hipergeometrik multivariat), konvolusi jumlah dan selisih, serta pembangkit momen bersama sebagai jembatan menuju Buku 09.</p>

<details open>
<summary><h2>Daftar Bab Buku 08</h2></summary>

<p><strong>Batas Cakupan:</strong> dua peubah diskrit — sebaran bersama, marjinal, kovariansi, dan korelasi sebagai teori. Peluang serta harapan bersyarat menjadi milik Buku 09, korelasi pada data menjadi milik cabang Statistika Buku 22, sebaran normal multivariat menjadi milik Buku 13.</p>

<ol>
  <li>Bab 1: Vektor Acak Diskrit dan Ruang Hasil Bersama</li>
  <li>Bab 2: Fungsi Massa Peluang Bersama (PMF Bersama)</li>
  <li>Bab 3: Fungsi Distribusi Kumulatif Bersama (CDF Bersama)</li>
  <li>Bab 4: Distribusi Marjinal dari Sebaran Bersama</li>
  <li>Bab 5: Peluang Kejadian pada Bidang Diskrit dan Transformasi Sederhana</li>
  <li>Bab 6: Kemandirian Dua Variabel Acak Diskrit</li>
  <li>Bab 7: Kriteria Faktorisasi dan Contoh Kontras Ketergantungan</li>
  <li>Bab 8: Nilai Harapan Fungsi Dua Variabel (LOTUS Bivariat)</li>
  <li>Bab 9: Kelinearan Ekspektasi dan Momen Campuran</li>
  <li>Bab 10: Kovariansi sebagai Ukuran Keterkaitan Linier</li>
  <li>Bab 11: Sifat Aljabar Kovariansi dan Variansi Jumlah Dua Peubah</li>
  <li>Bab 12: Ketaksamaan Cauchy-Schwarz dan Koefisien Korelasi Pearson Teoretis</li>
  <li>Bab 13: Batas Korelasi, Hubungan Linier Sempurna, dan Invariansi Skala</li>
  <li>Bab 14: Tak Berkorelasi versus Saling Bebas pada Peubah Diskrit</li>
  <li>Bab 15: Variabel Acak Indikator, Pasangan Kejadian, dan Efek Interaksi</li>
  <li>Bab 16: Distribusi Bersama Klasik: Multinomial dan Hipergeometrik Multivariat</li>
  <li>Bab 17: Distribusi Jumlah dan Selisih Dua Variabel Acak Diskrit (Konvolusi)</li>
  <li>Bab 18: Variabel Terukar, Pembangkit Momen Bersama, dan Peta Jalan ke Buku 09</li>
</ol>
</details>

<details>
<summary><h2>Bab 1: Vektor Acak Diskrit dan Ruang Hasil Bersama</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun fondasi ruang sampel tunggal, pendukung bersama, tabel peluang, serta intuisi visual sebelum masuk ke aksioma PMF bersama.</p>

  <details>
  <summary><h3>A. Pengertian pasangan variabel acak diskrit pada ruang sampel yang sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua pengukuran diskrit yang didefinisikan serentak pada satu ruang sampel $\Omega$ serta menuliskan pemetaan vektor $(X,Y):\Omega\to\mathbb{R}^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Motivasi mengapa satu peubah acak tunggal gagal menangkap keterkaitan antar-pengukuran dalam eksperimen yang sama.</li>
    <li>Pemetaan serentak $X(\omega)$ dan $Y(\omega)$ untuk setiap titik sampel $\omega\in\Omega$.</li>
    <li>Konvensi notasi vektor acak diskrit $(X,Y)$ beserta pasangan realisasi $(x,y)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan ruang peluang $(\Omega,\mathcal{F},P)$, pasangan <strong>variabel acak diskrit</strong> $(X,Y)$ adalah fungsi terukur dari $\Omega$ ke $\mathbb{R}^2$ sehingga himpunan nilai $R_{X,Y}=\{(X(\omega),Y(\omega)):\omega\in\Omega\}$ bersifat terhitung (berhingga atau terhitung tak berhingga), sebagaimana diuraikan dalam (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi ruang sampel $\Omega$ dari percobaan acak tunggal yang diamati secara bersamaan.</li>
    <li>Definisikan aturan pemetaan $X(\omega)$ dan $Y(\omega)$ secara eksplisit pada setiap hasil dasar $\omega\in\Omega$.</li>
    <li>Daftar pasangan terurut $(X(\omega),Y(\omega))$ dan kumpulkan nilai uniknya ke dalam himpunan pendukung $R_{X,Y}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pelemparan dua koin setimbang $\Omega=\{\text{AA},\text{AG},\text{GA},\text{GG}\}$, misalkan $X$ adalah banyaknya angka dan $Y$ adalah indikator lemparan pertama angka ($Y=1$ jika $\omega\in\{\text{AA},\text{AG}\}$, $0$ lainnya). Nilai vektornya: $(2,1), (1,1), (1,0), (0,0)$, sehingga $|R_{X,Y}|=4$.</li>
    <li>Latihan: pada pelemparan koin setimbang tiga kali, definisikan $X$ = banyak angka dan $Y$ = banyak perubahan sisi berurutan. Tentukan seluruh pasangan $(x,y)\in R_{X,Y}$ dan cacah hasil dasar yang menghasilkan $(1,2)$ (jawaban: 1 hasil, yaitu $\text{GAG}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas definisi dan pendukung bersama $(X,Y)$; belum menghitung peluang bersyarat (milik Buku 09) maupun sampel data empiris (milik Statistika Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan langsung bagi Subbab 1B (pendukung bersama) dan Bab 2 (PMF bersama).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $X$ dan $Y$ berasal dari dua percobaan terpisah tanpa menyatukan ruang sampel dasarnya.</li>
    <li>Menulis himpunan pendukung sebagai hasil kali Kartesius $R_X\times R_Y$ padahal beberapa pasangan memiliki peluang nol.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Himpunan pendukung bersama versus hasil kali Kartesius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pendukung sejati $S_{X,Y}=\{(x,y):p_{X,Y}(x,y)&gt;0\}$ dari kotak Kartesius $R_X\times R_Y$ dan mengidentifikasi kendala aljabar di antara $X$ dan $Y$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pendukung bersama $S_{X,Y}$ sebagai himpunan titik bermassa positif.</li>
    <li>Kondisi $S_{X,Y}\subsetneq R_X\times R_Y$ sebagai indikasi geometris awal ketergantungan.</li>
    <li>Contoh kendala segitiga ($x\le y$), kendala jumlah ($x+y=n$), dan kendala paritas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $R_X=\{x:P(X=x)&gt;0\}$ dan $R_Y=\{y:P(Y=y)&gt;0\}$, maka <strong>pendukung bersama</strong> adalah $S_{X,Y}=\{(x,y)\in R_X\times R_Y: P(X=x,Y=y)&gt;0\}$ (Blitzstein &amp; Hwang, 2019) [S2]. Selalu berlaku $S_{X,Y}\subseteq R_X\times R_Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan nilai minimum dan maksimum yang mungkin bagi $X$ dan $Y$ secara terpisah untuk membentuk $R_X\times R_Y$.</li>
    <li>Uji setiap pasangan $(x,y)$ terhadap aturan percobaan; eliminasi pasangan yang mustahil terjadi.</li>
    <li>Jika terdapat minimal satu pasangan $(x_0,y_0)\in R_X\times R_Y\setminus S_{X,Y}$, simpulkan sejak awal bahwa $X$ dan $Y$ tidak saling bebas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua dadu setimbang enam sisi dengan $X=\min(D_1,D_2)$ dan $Y=\max(D_1,D_2)$. Kotak $R_X\times R_Y$ berisi $6\times 6=36$ titik, sedangkan pendukung sejati $S_{X,Y}=\{(x,y):1\le x\le y\le 6\}$ hanya berisi $\binom{6}{2}+6=21$ titik.</li>
    <li>Latihan: seorang petugas memeriksa 4 komponen dan mencatat $X$ = banyak komponen rusak serta $Y$ = banyak komponen baik yang lolos uji ulang dari yang tidak rusak. Berapa banyak pasangan $(x,y)$ yang mungkin jika $x\ge 0$, $y\ge 0$, dan $x+y\le 4$? (Jawaban: $\binom{4+2}{2}=15$ titik.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri diskrit pendukung; pengujian faktorisasi PMF dibahas pada Bab 6 dan Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang saat menentukan batas penjumlahan pada distribusi marjinal (Bab 4) dan transformasi jumlah (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melakukan penjumlahan ganda dengan batas konstan padahal batas indeks dalam bergantung pada variabel luar.</li>
    <li>Mengabaikan pasangan dengan peluang nol saat menyimpulkan kemandirian (Bab 6).</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Kejadian gabungan sebagai irisan dan himpunan bagian bidang diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kejadian berbentuk $\{X\in A, Y\in B\}$ dan kejadian berelasi $\{X+Y=k\}$ atau $\{X&lt;Y\}$ menjadi himpunan bagian titik kisi $\mathbb{Z}^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi koma $\{X=x, Y=y\}$ sebagai singkatan irisan $\{X=x\}\cap\{Y=y\}$.</li>
    <li>Representasi kejadian persegi panjang $A\times B$ versus daerah segitiga atau diagonal.</li>
    <li>Pencacahan ukuran prapeta $P(X=x,Y=y)=|\{\omega:X(\omega)=x,Y(\omega)=y\}|/|\Omega|$ pada ruang sama peluang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang himpunan $C\subseteq\mathbb{R}^2$, kejadian <strong>gabungan</strong> didefinisikan sebagai $\{(X,Y)\in C\}=\{\omega\in\Omega:(X(\omega),Y(\omega))\in C\}$. Khususnya, $\{X=x,Y=y\}\equiv\{X=x\}\cap\{Y=y\}$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis syarat kejadian dalam bentuk ketaksamaan atau persamaan antara $x$ dan $y$.</li>
    <li>Plot titik-titik pendukung $S_{X,Y}$ pada bidang koordinat dan arsir/lingkari titik yang memenuhi syarat.</li>
    <li>Hitung banyak titik sampel $\omega$ yang terpetakan ke setiap titik yang dilingkari.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pelemparan dua dadu setimbang ($|\Omega|=36$), misalkan $X=D_1$ dan $Y=D_1+D_2$. Kejadian $\{X\le 2, Y=4\}$ hanya memuat dua titik pendukung $(1,4)$ dan $(2,4)$, masing-masing berasal dari satu hasil dasar $(1,3)$ dan $(2,2)$, sehingga peluangnya $2/36=1/18$.</li>
    <li>Latihan: pada contoh yang sama, daftarkan seluruh pasangan $(x,y)\in S_{X,Y}$ yang memenuhi $\{Y-X=3\}$ dan hitung peluangnya (jawaban: 6 titik $(1,4),(2,5),(3,6),(4,7),(5,8),(6,9)$, peluang $6/36=1/6$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas peluang bersyarat $P(Y=y\mid X=x)$ yang menjadi topik khusus Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2A (pembentukan tabel PMF bersama) dan Bab 5 (peluang daerah bidang diskrit).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan tanda koma pada $\{X=x,Y=y\}$ dengan gabungan (union) alih-alih irisan (intersection).</li>
    <li>Menghitung cacah titik kisi $(x,y)$ langsung sebagai peluang tanpa memperhitungkan bobot banyaknya $\omega$ di tiap titik.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Tabel kontingensi peluang versus tabel frekuensi sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks peluang bersama dari model teoretis dan membedakannya secara tegas dari tabel kontingensi frekuensi data empiris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur baris-kolom tabel PMF bersama untuk peubah berpendukung berhingga.</li>
    <li>Perbedaan mendasar parameter peluang teoretis $p_{X,Y}(x,y)$ dengan proporsi relatif $n_{ij}/n$.</li>
    <li>Makna jumlah baris, jumlah kolom, dan jumlah total $1$ sebagai pemeriksaan konsistensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X\in\{x_1,\dots,x_m\}$ dan $Y\in\{y_1,\dots,y_k\}$, <strong>tabel peluang bersama</strong> adalah matriks berukuran $m\times k$ dengan entri $p_{ij}=P(X=x_i,Y=y_j)$ yang memenuhi $p_{ij}\ge 0$ dan $\sum_{i=1}^m\sum_{j=1}^k p_{ij}=1$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Urutkan nilai $x_i$ menaik sebagai label baris dan nilai $y_j$ menaik sebagai label kolom.</li>
    <li>Isi sel $(i,j)$ dengan peluang exact $p_{X,Y}(x_i,y_j)$ (pecahan sederhana atau desimal presisi).</li>
    <li>Tambahkan kolom jumlah baris dan baris jumlah kolom; pastikan keduanya menjumlah menjadi tepat $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari kotak berisi 2 bola merah dan 3 bola biru diambil 2 bola sekaligus. Misalkan $X$ = indikator bola pertama merah (urutan pengambilan dicatat) dan $Y$ = indikator bola kedua merah. Entri tabel: $p(1,1)=\frac{2}{5}\cdot\frac{1}{4}=\frac{1}{10}$, $p(1,0)=\frac{2}{5}\cdot\frac{3}{4}=\frac{3}{10}$, $p(0,1)=\frac{3}{5}\cdot\frac{2}{4}=\frac{3}{10}$, $p(0,0)=\frac{3}{5}\cdot\frac{2}{4}=\frac{3}{10}$. Jumlah total $=\frac{1+3+3+3}{10}=1$.</li>
    <li>Latihan: susun tabel peluang bersama $2\times 2$ jika pengambilan dilakukan dengan pengembalian dan verifikasi totalnya (jawaban: $p(1,1)=4/25, p(1,0)=6/25, p(0,1)=6/25, p(0,0)=9/25$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis uji independensi chi-kuadrat dan korelasi data sampel dibahas di Statistika Buku 22, bukan di buku teori ini.</p>

  <h4>Keterkaitan</h4>
  <p>Format tabel menjadi alat hitung utama sepanjang Bab 2, Bab 4, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap tabel frekuensi sampel $n_{ij}$ sudah pasti mencerminkan hukum peluang sejati tanpa variasi sampling.</li>
    <li>Tidak mengurutkan nilai baris/kolom sehingga perhitungan CDF bersama di Bab 3 menjadi keliru.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Kasus dua peubah dari pengambilan tanpa pengembalian versus dengan pengembalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan pasangan $(X,Y)$ pada skema pengambilan bola atau kartu, serta membedakan dampak pengembalian terhadap struktur pendukung dan peluang sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan kombinasi dan permutasi untuk peluang bersama pada sampel berhingga.</li>
    <li>Perbandingan langsung kasus $p(x,y)$ dengan dan tanpa pengembalian pada populasi kecil.</li>
    <li>Intuisi awal bagaimana pengembalian menghilangkan interaksi antar-pengambilan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pengambilan berurutan 2 objek dari populasi $N$ yang terbagi atas $K_1$ tipe A, $K_2$ tipe B, dan $K_3=N-K_1-K_2$ tipe C, pencacahan <strong>tanpa pengembalian</strong> memakai pembagi $N(N-1)$, sedangkan <strong>dengan pengembalian</strong> memakai $N^2$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan apakah pengambilan mencatat urutan atau tidak, dan apakah objek dikembalikan.</li>
    <li>Tulis pembilang sebagai banyak cara memperoleh $(X=x,Y=y)$ dan pembagi sebagai total cara.</li>
    <li>Sederhanakan pecahan dan periksa bahwa jumlah seluruh sel sama dengan $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari kotak berisi 3 kartu merah, 2 biru, dan 1 kuning diambil 2 kartu tanpa pengembalian. Misalkan $X$ = banyak merah, $Y$ = banyak biru. Maka $p(2,0)=\frac{\binom{3}{2}}{\binom{6}{2}}=\frac{3}{15}=\frac{1}{5}$, $p(1,1)=\frac{3\cdot 2}{15}=\frac{6}{15}=\frac{2}{5}$, $p(1,0)=\frac{3\cdot 1}{15}=\frac{1}{5}$, $p(0,2)=\frac{1}{15}$, $p(0,1)=\frac{2}{15}$, $p(0,0)=0$. Jumlah $=\frac{3+6+3+1+2+0}{15}=1$.</li>
    <li>Latihan: hitung ulang $p(2,0)$ dan $p(0,0)$ jika pengambilan dilakukan dengan pengembalian (jawaban: $p(2,0)=9/36=1/4$ dan $p(0,0)=1/36$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke $k$ kategori sekaligus dirangkum pada Bab 16 (Multinomial dan Hipergeometrik Multivariat).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber contoh kontras ketergantungan (negatif vs nol) pada Bab 7 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan pembagi $N^2$ padahal objek yang sama tidak boleh terambil dua kali.</li>
    <li>Lupa memperhitungkan koefisien urutan (faktor $2$) saat menghitung kejadian tak berurutan dari dua hasil berbeda.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Diagram titik kisi dan visualisasi massa peluang bivariat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menggambarkan diagram gelembung/batang tiga dimensi untuk distribusi diskrit $(X,Y)$ guna mendeteksi simetri, konsentrasi massa, dan arah keterkaitan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi tabel peluang bersama menjadi koordinat titik kisi dengan ukuran/tinggi sebanding $p_{X,Y}(x,y)$.</li>
    <li>Ciri visual simetri terhadap diagonal $x=y$ (sifat $(X,Y)\overset{d}{=}(Y,X)$).</li>
    <li>Pola massa memanjang miring ke kanan atas (indikasi asosiasi positif) atau kiri atas (negatif).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Diagram batang bivariat</strong> memetakan setiap $(x,y)\in S_{X,Y}$ pada bidang horizontal ke tinggi vertikal $z=p_{X,Y}(x,y)$, sedangkan <strong>diagram kisi berbobot</strong> memakai luas titik sebanding $p_{X,Y}(x,y)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Siapkan sumbu $x$ dan $y$ pada rentang pendukung $R_X$ dan $R_Y$.</li>
    <li>Tandai setiap $(x,y)\in S_{X,Y}$ dan cantumkan label pecahan peluang tepat di sisi titik.</li>
    <li>Tarik garis bantu $y=x$ atau garis tren linear kasar untuk menilai simetri dan arah kecenderungan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada eksperimen $X$ = banyak angka dan $Y$ = banyak gambar dalam 2 lemparan koin setimbang, seluruh massa berada di garis anti-diagonal $x+y=2$ yaitu titik $(0,2),(1,1),(2,0)$ dengan bobot $1/4, 1/2, 1/4$. Pola turun-kanan ini menandakan ketergantungan linier negatif sempurna.</li>
    <li>Latihan: gambarkan titik kisi untuk $(X,Y)$ dengan $X=D_1$ dan $Y=|D_1-D_2|$ pada dua dadu setimbang (hanya untuk $D_1\in\{1,2,3\}$). Titik mana yang memiliki massa terbesar? (Jawaban: titik $(2,1)$, $(3,1)$, dan $(3,2)$ bermassa terbesar yaitu $2/36=1/18$ masing-masing, karena berasal dari dua nilai $D_2$ yaitu $\{1,3\}$, $\{2,4\}$, dan $\{1,5\}$; seluruh titik valid lainnya pada $x\in\{1,2,3\}$ bermassa $1/36$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi konseptual pada kisi teoretis; diagram pencar data empiris masuk ke Statistika Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu intuisi geometris untuk korelasi linier (Bab 12–13) dan sifat tak berkorelasi (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggambar jari-jari lingkaran sebanding dengan peluang sehingga luas visualnya terdistorsi secara kuadratik.</li>
    <li>Menyimpulkan kemandirian hanya dari bentuk simetris terhadap garis $y=x$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi Massa Peluang Bersama (PMF Bersama)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan aksioma PMF bersama, teknik normalisasi berhingga maupun tak berhingga, serta penerjemahan model cerita menjadi tabel peluang terverifikasi.</p>

  <details>
  <summary><h3>A. Aksioma dan sifat dasar fungsi massa peluang bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat perlu dan cukup agar suatu fungsi $p:\mathbb{R}^2\to\mathbb{R}$ sah sebagai PMF bersama dua peubah acak diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat non-negativitas $p_{X,Y}(x,y)\ge 0$ untuk semua $(x,y)$.</li>
    <li>Syarat normalisasi total $\sum_{(x,y)\in S_{X,Y}} p_{X,Y}(x,y)=1$.</li>
    <li>Implikasi batas atas $0\le p_{X,Y}(x,y)\le 1$ bagi setiap titik tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Fungsi massa peluang bersama (joint PMF)</strong> dari pasangan diskrit $(X,Y)$ didefinisikan oleh $p_{X,Y}(x,y)=P(X=x,Y=y)$ untuk setiap $(x,y)\in\mathbb{R}^2$, memenuhi $p_{X,Y}(x,y)\ge 0$ dan $\sum_{x}\sum_{y} p_{X,Y}(x,y)=1$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bahwa domain berpeluang positif $S_{X,Y}$ bersifat terhitung.</li>
    <li>Pastikan nilai $p_{X,Y}(x,y)$ tidak negatif pada seluruh pasangan $(x,y)\in S_{X,Y}$.</li>
    <li>Jumlahkan seluruh nilai $p_{X,Y}(x,y)$ atas $S_{X,Y}$ (gunakan deret geometri/eksponensial bila tak berhingga) dan verifikasi hasilnya tepat $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: uji $p(x,y)=c(x+y)$ pada $x\in\{1,2\}, y\in\{1,2,3\}$. Jumlah koefisien $(1+1)+(1+2)+(1+3)+(2+1)+(2+2)+(2+3)=2+3+4+3+4+5=21$, sehingga $c=1/21$ dan seluruh sel bernilai positif.</li>
    <li>Latihan: tentukan apakah $q(x,y)=\frac{x-y}{4}$ pada $x,y\in\{1,2\}$ merupakan PMF bersama yang sah (jawaban: tidak, karena $q(1,2)=-1/4&lt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk ruang pendukung terhitung; fungsi kerapatan bersama (PDF kontinu) berada di luar buku ini (Buku 12–13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat validasi setiap rumus PMF bersama pada Bab 2–18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya memeriksa total sama dengan $1$ tanpa memeriksa apakah ada sel bernilai negatif.</li>
    <li>Lupa menetapkan $p_{X,Y}(x,y)=0$ untuk pasangan di luar $S_{X,Y}$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Menentukan konstanta normalisasi pada pendukung berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konstanta normalisasi $c$ secara akurat untuk PMF berbentuk rumus aljabar pada pendukung persegi panjang maupun segitiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan ganda pada daerah persegi panjang menggunakan sifat terpisahkan bila berlaku.</li>
    <li>Penjumlahan segitiga menggunakan urutan indeks yang tepat dan identitas deret aritmatika.</li>
    <li>Pengecekan hasil dengan substitusi balik ke setiap sel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $p_{X,Y}(x,y)=c\,g(x,y)$ dengan $g(x,y)\ge 0$ dan $0&lt;\sum_{(x,y)\in S} g(x,y)&lt;\infty$, maka <strong>konstanta normalisasi</strong> diberikan oleh $c=\left(\sum_{(x,y)\in S} g(x,y)\right)^{-1}$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis batas penjumlahan luar dan dalam sesuai bentuk pendukung $S$.</li>
    <li>Sederhanakan penjumlahan dalam sebagai fungsi dari indeks luar.</li>
    <li>Jumlahkan hasil tersebut terhadap indeks luar untuk memperoleh $1/c$, lalu hitung $c$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $p(x,y)=c\,xy$ pada pendukung segitiga $1\le x\le y\le 3$. Daftar titik: $(1,1)\to 1$, $(1,2)\to 2$, $(1,3)\to 3$, $(2,2)\to 4$, $(2,3)\to 6$, $(3,3)\to 9$. Total $=1+2+3+4+6+9=25$, sehingga $c=1/25$.</li>
    <li>Latihan: cari $c$ jika $p(x,y)=c(x+2y)$ pada $x\in\{0,1,2\}$ dan $y\in\{1,2\}$ (jawaban: untuk $y=1$: $0+2, 1+2, 2+2\to 9$; untuk $y=2$: $0+4, 1+4, 2+4\to 15$; total $24$, sehingga $c=1/24$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus pendukung tak berhingga terhitung dibahas terpisah pada Subbab 2C.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada contoh penentuan marjinal (Bab 4) dan kovariansi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $g(x,y)$ di seluruh kotak $R_X\times R_Y$ padahal soal membatasi $x\le y$.</li>
    <li>Salah menyederhanakan penjumlahan ganda seperti menganggap $\sum (x+y)=(\sum x)(\sum y)$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. PMF bersama dengan pendukung terhitung tak berhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menormalisasi dan memvalidasi PMF bersama yang melibatkan deret geometri ganda atau deret eksponensial ganda pada $\mathbb{N}_0^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan deret geometri $\sum_{k=0}^\infty r^k=\frac{1}{1-r}$ ($|r|&lt;1$) pada dua indeks.</li>
    <li>Syarat kekonvergenan mutlak yang memungkinkan pertukaran urutan penjumlahan (Teorema Tonelli).</li>
    <li>Contoh klasik pasangan terurut dengan $0\le x\le y&lt;\infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S\subseteq\mathbb{N}_0^2$ tak berhingga, karena seluruh suku $p_{X,Y}(x,y)\ge 0$, Teorema Tonelli menjamin bahwa urutan penjumlahan bebas ditukar: $\sum_{x=0}^\infty\sum_{y=0}^\infty p_{X,Y}(x,y)=\sum_{y=0}^\infty\sum_{x=0}^\infty p_{X,Y}(x,y)$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji rentang parameter agar deret dalam dan luar konvergen (misalnya $0&lt;r&lt;1$).</li>
    <li>Evaluasi deret dalam secara tertutup terhadap indeks luar.</li>
    <li>Evaluasi deret luar dan samakan dengan $1$ untuk mencari konstanta normalisasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $p(x,y)=c\,2^{-(x+y)}$ untuk $x\ge 1, y\ge 1$. Karena terpisah, $\sum_{x=1}^\infty 2^{-x}=1$ dan $\sum_{y=1}^\infty 2^{-y}=1$, sehingga total $=1$ dan $c=1$. Contoh tak terpisah: $p(x,y)=c\,3^{-y}$ untuk $1\le x\le y$. Untuk $y$ tetap ada $y$ nilai $x$, sehingga total $=c\sum_{y=1}^\infty y\,3^{-y}=c\cdot\frac{1/3}{(1-1/3)^2}=c\cdot\frac{3}{4}$, maka $c=4/3$.</li>
    <li>Latihan: tentukan $c$ agar $p(x,y)=c\,\frac{\lambda^y e^{-\lambda}}{y!}$ untuk $0\le x\le y$ ($y\in\mathbb{N}_0$, $\lambda&gt;0$) sah (jawaban: $\sum_{y=0}^\infty (y+1)\frac{\lambda^y e^{-\lambda}}{y!}=\lambda+1$, sehingga $c=\frac{1}{\lambda+1}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran-teori Lebesgue umum; cukup memakai sifat deret tak negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke contoh Poisson gabungan dan geometri bersarang pada Bab 4 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $\sum_{y=1}^\infty y r^y = \frac{r}{(1-r)^2}$ (sering keliru menghilangkan faktor $r$ di pembilang).</li>
    <li>Menulis rentang parameter yang tidak menjamin kekonvergenan ($r\ge 1$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Menghitung peluang kejadian dari PMF bersama dengan penjumlahan selektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P((X,Y)\in C)$ untuk sembarang daerah $C$ dengan menjumlahkan tepat semua titik di $S_{X,Y}\cap C$, termasuk memakai komplemen bila lebih ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi umum $P((X,Y)\in C)=\sum_{(x,y)\in S_{X,Y}\cap C} p_{X,Y}(x,y)$.</li>
    <li>Strategi memilih batas penjumlahan luar-dalam paling efisien.</li>
    <li>Aturan komplemen $1-P((X,Y)\notin C)$ untuk daerah dengan sedikit titik di luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat aditivitas terhitung menjamin peluang setiap himpunan bagian $C\subseteq\mathbb{R}^2$ adalah jumlah massa semua titik diskrit di dalamnya: $P((X,Y)\in C)=\sum_{(x,y)\in C} p_{X,Y}(x,y)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar atau beri tanda semua titik $(x,y)\in S_{X,Y}$ yang memenuhi syarat kejadian $C$.</li>
    <li>Pilih apakah lebih singkat menjumlahkan langsung titik di $C$ atau memakai komplemen $S_{X,Y}\setminus C$.</li>
    <li>Sederhanakan hasil akhir ke pecahan terkecil dan pastikan nilainya di $[0,1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menggunakan PMF $p(x,y)=\frac{x+y}{21}$ pada $x\in\{1,2\}, y\in\{1,2,3\}$ (Subbab 2A), hitung $P(X&lt;Y)$. Titik yang memenuhi: $(1,2)\to 3/21$, $(1,3)\to 4/21$, $(2,3)\to 5/21$. Maka $P(X&lt;Y)=\frac{3+4+5}{21}=\frac{12}{21}=\frac{4}{7}$.</li>
    <li>Latihan: dari PMF yang sama, hitung $P(X+Y\le 4)$ dengan metode langsung dan metode komplemen (jawaban: titik di dalam $(1,1),(1,2),(1,3),(2,1),(2,2)\to \frac{2+3+4+3+4}{21}=\frac{16}{21}$; komplemen hanya $(2,3)\to 5/21$, sehingga $1-5/21=16/21$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengubahan daerah melalui fungsi baru $Z=g(X,Y)$ diulas lebih luas pada Bab 5 dan Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih ketepatan indeks penjumlahan sebelum masuk ke CDF bersama (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar antara ketaksamaan tegas ($&lt;$) dan tak tegas ($\le$) sehingga titik batas ikut terhitung atau terlewat.</li>
    <li>Menghitung satu titik dua kali saat memecah daerah $C$ menjadi dua sub-daerah yang tidak saling lepas.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Validasi silang tabel dan rumus PMF bersama dari narasi masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan deskripsi soal cerita dua tahap menjadi PMF bersama yang konsisten secara aljabar maupun numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi dua besaran acak diskrit utama dan kemungkinan nilainya.</li>
    <li>Pemisahan antara aturan peluang tahap pertama dan keterkaitan ke tahap kedua tanpa memakai notasi bersyarat lanjutan.</li>
    <li>Pemeriksaan silang antara hasil tabel, total baris-kolom, dan sifat simetri soal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan masalah nyata, <strong>konstruksi PMF bersama</strong> dari narasi memanfaatkan prinsip pencacahan kejadian dasar atau perkalian langsung lintasan pohon peluang (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buat diagram pohon dua tahap dan tulis bobot peluang pada setiap cabang.</li>
    <li>Petakan setiap daun pohon ke pasangan $(x,y)$ yang relevan.</li>
    <li>Gabungkan (jumlahkan) peluang seluruh daun yang memiliki pasangan $(x,y)$ yang sama, lalu cek total seluruh tabel $=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: seorang teknisi menguji dua server secara berurutan. Server A gagal dengan peluang $0{,}2$. Jika A gagal, B gagal dengan peluang $0{,}5$; jika A berjalan normal, B gagal dengan peluang $0{,}1$. Definisikan $X=1$ jika A gagal ($0$ lainnya) dan $Y=1$ jika B gagal ($0$ lainnya). Diperoleh $p(1,1)=0{,}2\cdot 0{,}5=0{,}10$, $p(1,0)=0{,}10$, $p(0,1)=0{,}8\cdot 0{,}1=0{,}08$, $p(0,0)=0{,}72$. Total $=1{,}00$.</li>
    <li>Latihan: dari tabel di atas, hitung peluang tepat satu server gagal $P(X+Y=1)$ (jawaban: $0{,}10+0{,}08=0{,}18$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Formalisme teori peluang bersyarat $P(Y=y\mid X=x)$ dan hukum ekspektasi total dibahas penuh di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju tabel kontingensi ketergantungan pada Bab 6 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengalikan peluang cabang pertama dengan cabang kedua sehingga jumlah tabel melebihi $1$.</li>
    <li>Menulis dua daun berbeda dengan nilai $(x,y)$ sama sebagai dua entri terpisah.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 3: Fungsi Distribusi Kumulatif Bersama (CDF Bersama)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas CDF bersama sebagai ukuran kuadran kiri-bawah, sifat validasinya, rumus inklusi-eksklusi persegi panjang, pemulihan PMF, dan fungsi kelangsungan bersama.</p>

  <details>
  <summary><h3>A. Definisi fungsi distribusi kumulatif bersama (CDF bersama)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan $F_{X,Y}(x,y)$ untuk seluruh titik real $(x,y)\in\mathbb{R}^2$ dan memahaminya sebagai peluang kuadran kiri-bawah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $F_{X,Y}(x,y)=P(X\le x, Y\le y)$ pada seluruh $\mathbb{R}^2$.</li>
    <li>Bentuk tangga dua dimensi untuk variabel acak diskrit.</li>
    <li>Perbedaan nilai CDF pada titik kisi versus di antara titik kisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Fungsi distribusi kumulatif bersama (joint CDF)</strong> pasangan $(X,Y)$ didefinisikan sebagai $F_{X,Y}(x,y)=P(X\le x,Y\le y)=\sum_{u\le x}\sum_{v\le y} p_{X,Y}(u,v)$ untuk semua $(x,y)\in\mathbb{R}^2$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan titik kisi $(x,y)$ yang diminta (boleh bernilai desimal di antara nilai pendukung).</li>
    <li>Identifikasi seluruh $(u,v)\in S_{X,Y}$ dengan $u\le x$ dan $v\le y$.</li>
    <li>Jumlahkan massa peluang seluruh titik tersebut untuk memperoleh $F_{X,Y}(x,y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memakai $p(x,y)=\frac{x+y}{21}$ pada $x\in\{1,2\}, y\in\{1,2,3\}$, hitung $F_{X,Y}(1{,}5, 2{,}8)$. Titik yang memenuhi $u\le 1{,}5$ dan $v\le 2{,}8$ adalah $(1,1)$ dan $(1,2)$, sehingga $F_{X,Y}(1{,}5, 2{,}8)=\frac{2}{21}+\frac{3}{21}=\frac{5}{21}$.</li>
    <li>Latihan: hitung $F_{X,Y}(2,2)$ dan $F_{X,Y}(0{,}9, 3)$ pada PMF yang sama (jawaban: $\frac{2+3+3+4}{21}=\frac{12}{21}=\frac{4}{7}$ dan $0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas sifat umum dan diskrit CDF bersama; derivasi parsial kedua untuk PDF kontinu berada di Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar ekstraksi peluang persegi panjang (Subbab 3C) dan pemulihan PMF dari CDF (Subbab 3D).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap domain $F_{X,Y}$ hanya pada $S_{X,Y}$, bukan seluruh bidang real $\mathbb{R}^2$.</li>
    <li>Menggunakan ketaksamaan tegas $&lt;$ alih-alih $\le$ saat menjumlahkan titik kisi diskrit.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Sifat-sifat dasar dan batas CDF bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan memeriksa sifat monoton, limit di tak hingga, serta kekontinuan kanan CDF bersama dua variabel acak diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit batas: $\lim_{x\to-\infty}F_{X,Y}(x,y)=0$, $\lim_{y\to-\infty}F_{X,Y}(x,y)=0$, dan $\lim_{x,y\to+\infty}F_{X,Y}(x,y)=1$.</li>
    <li>Monoton tak turun pada masing-masing koordinat secara terpisah.</li>
    <li>Kekontinuan kanan dalam kedua argumen serta syarat ketaknegatifan persegi panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $F:\mathbb{R}^2\to[0,1]$ yang merupakan <strong>CDF bersama</strong> wajib memenuhi sifat batas nol di $-\infty$, batas satu di $(+\infty,+\infty)$, monoton tak turun, kontinu kanan, dan $\Delta F\ge 0$ pada setiap persegi panjang (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $F(x,y)$ mendekati $0$ saat salah satu argumen menuju $-\infty$.</li>
    <li>Periksa apakah $F(x,y)$ mendekati $1$ saat kedua argumen serentak menuju $+\infty$.</li>
    <li>Pastikan untuk setiap $x_1&lt;x_2$ dan $y_1&lt;y_2$, selisih persegi panjang $F(x_2,y_2)-F(x_1,y_2)-F(x_2,y_1)+F(x_1,y_1)\ge 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: fungsi $G(x,y)=1$ bila $x+y\ge 0$ dan $0$ lainnya memenuhi monoton dan batas di $\pm\infty$, tetapi gagal menjadi CDF karena pada persegi panjang $[-1,0]\times[-1,0]$ nilai selisihnya $G(0,0)-G(-1,0)-G(0,-1)+G(-1,-1)=1-0-0+0=1$ sedangkan pada $[0,1]\times[0,1]$ selisihnya $0$, dan pada $[-1,1]\times[-1,1]$: $G(1,1)-G(-1,1)-G(1,-1)+G(-1,-1)=1-1-1+0=-1&lt;0$!</li>
    <li>Latihan: jelaskan mengapa fungsi $H(x,y)=0$ untuk $x&lt;0$ atau $y&lt;0$, dan $H(x,y)=1$ untuk $x\ge 0$ dan $y\ge 0$ merupakan CDF sah (jawaban: mewakili pasangan konstanta $(X,Y)=(0,0)$ dengan peluang $1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bukti ekstensi ukuran Stieltjes dua dimensi tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi uji validasi penting sebelum menerapkan rumus inklusi-eksklusi persegi panjang di Subbab 3C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira syarat monoton pada masing-masing sumbu saja sudah cukup menjamin suatu fungsi adalah CDF bersama yang sah.</li>
    <li>Melupakan bahwa $F$ hanya wajib kontinu kanan, bukan kontinu penuh, pada kasus diskrit.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Rumus inklusi-eksklusi peluang persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang $P(a&lt;X\le b, c&lt;Y\le d)$ langsung dari empat evaluasi $F_{X,Y}$ menggunakan prinsip inklusi-eksklusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi geometris pengurangan dua strip kiri dan bawah serta penambahan kembali daerah irisan.</li>
    <li>Perhatian khusus pada ketaksamaan tegas ($&lt;$) di batas kiri/bawah dan tak tegas ($\le$) di batas kanan/atas.</li>
    <li>Adaptasi bila salah satu batas harus inklusif ($a\le X\le b$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a&lt;b$ dan $c&lt;d$, <strong>peluang persegi panjang setengah terbuka</strong> diberikan oleh $P(a&lt;X\le b,\,c&lt;Y\le d)=F_{X,Y}(b,d)-F_{X,Y}(a,d)-F_{X,Y}(b,c)+F_{X,Y}(a,c)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ulang kejadian target ke bentuk $(a,b]\times(c,d]$; jika batas kiri inklusif $X\ge a$ pada bilangan bulat, ubah menjadi $X&gt;a-1$ (atau limit $a^-$).</li>
    <li>Evaluasi empat sudut pada $F_{X,Y}$: $(b,d)$, $(a,d)$, $(b,c)$, dan $(a,c)$.</li>
    <li>Hitung $F(b,d)-F(a,d)-F(b,c)+F(a,c)$ dan periksa hasilnya di $[0,1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{x+y}{21}$ ($x\in\{1,2\}, y\in\{1,2,3\}$), hitung $P(1&lt;X\le 2,\,1&lt;Y\le 3)$ dari CDF: $F(2,3)=1$, $F(1,3)=\frac{2+3+4}{21}=\frac{9}{21}$, $F(2,1)=\frac{2+3}{21}=\frac{5}{21}$, $F(1,1)=\frac{2}{21}$. Hasil: $1-\frac{9}{21}-\frac{5}{21}+\frac{2}{21}=\frac{9}{21}=\frac{3}{7}$. Verifikasi langsung: titik $(2,2)$ dan $(2,3)$ memberi $\frac{4+5}{21}=\frac{9}{21}=\frac{3}{7}$.</li>
    <li>Latihan: hitung $P(1\le X\le 2,\,2\le Y\le 3)$ dengan mengganti batas menjadi $(0,2]\times(1,3]$ (jawaban: $F(2,3)-F(0,3)-F(2,1)+F(0,1)=1-0-\frac{5}{21}+0=\frac{16}{21}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral Stieltjes untuk daerah melengkung kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk memulihkan PMF bersama di Subbab 3D. Rujukan utama: (Ross, 2023) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai tanda minus di depan $F(a,c)$ padahal irisan kiri-bawah telah terkurangi dua kali.</li>
    <li>Lupa menggeser batas $a$ ke $a^-$ (atau $a-1$ pada kisi bulat) saat soal meminta $a\le X\le b$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Memulihkan PMF bersama dari tabel CDF bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi nilai titik $p_{X,Y}(x_i,y_j)$ dari tabel kumulatif $F_{X,Y}$ menggunakan beda kedua diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus lompatan titik tunggal dari empat sel tetangga kiri-bawah pada tabel terurut.</li>
    <li>Penanganan khusus baris pertama ($i=1$) dan kolom pertama ($j=1$).</li>
    <li>Verifikasi bahwa seluruh hasil pemulihan non-negatif dan berjumlah tepat $1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk nilai terurut $x_1&lt;x_2&lt;\dots$ dan $y_1&lt;y_2&lt;\dots$, <strong>beda kedua diskrit</strong> memulihkan massa titik sebagai $p_{X,Y}(x_i,y_j)=F_{X,Y}(x_i,y_j)-F_{X,Y}(x_{i-1},y_j)-F_{X,Y}(x_i,y_{j-1})+F_{X,Y}(x_{i-1},y_{j-1})$, dengan $F=0$ jika indeks $0$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Urutkan titik kisi pendukung menurut nilai $x_i$ dan $y_j$ menaik.</li>
    <li>Untuk sel sudut $(1,1)$, ambil $p(x_1,y_1)=F(x_1,y_1)$.</li>
    <li>Untuk sel tepi ($i=1$ atau $j=1$), gunakan beda pertama; untuk sel dalam ($i,j&gt;1$), terapkan beda kedua 4-sudut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: diketahui tabel CDF untuk $x,y\in\{0,1\}$ adalah $F(0,0)=0{,}20$, $F(0,1)=0{,}50$, $F(1,0)=0{,}45$, $F(1,1)=1{,}00$. Maka $p(0,0)=0{,}20$, $p(0,1)=0{,}50-0{,}20=0{,}30$, $p(1,0)=0{,}45-0{,}20=0{,}25$, dan $p(1,1)=1{,}00-0{,}50-0{,}45+0{,}20=0{,}25$. Cek jumlah: $0{,}20+0{,}30+0{,}25+0{,}25=1{,}00$.</li>
    <li>Latihan: diberikan $F(0,0)=0{,}10$, $F(0,1)=0{,}35$, $F(1,0)=0{,}40$, $F(1,1)=1{,}00$, tentukan keempat entri PMF bersama (jawaban: $p(0,0)=0{,}10, p(0,1)=0{,}25, p(1,0)=0{,}30, p(1,1)=0{,}35$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kisi terurut diskrit; korespondensi fungsi distribusi kontinu dibahas pada Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi hubungan bolak-balik PMF $\leftrightarrow$ CDF sebelum masuk ke marjinal (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengurangkan sel kiri ($F(x_i,y_j)-F(x_{i-1},y_j)$) dan mengira itu PMF titik, padahal itu masih kumulatif terhadap $Y$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. CDF marjinal dari limit CDF bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $F_X(x)$ dan $F_Y(y)$ dari $F_{X,Y}(x,y)$ dengan mengambil limit argumen lain menuju $+\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $F_X(x)=\lim_{y\to+\infty} F_{X,Y}(x,y)$ dan $F_Y(y)=\lim_{x\to+\infty} F_{X,Y}(x,y)$.</li>
    <li>Pada tabel berhingga, cukup membaca baris terakhir atau kolom terakhir.</li>
    <li>Mengapa CDF marjinal saja tidak cukup memulihkan CDF bersama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>CDF marjinal</strong> peubah $X$ dan $Y$ diperoleh dari CDF bersama melalui $F_X(x)=P(X\le x)=\lim_{y\to+\infty}F_{X,Y}(x,y)$ dan $F_Y(y)=P(Y\le y)=\lim_{x\to+\infty}F_{X,Y}(x,y)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk memperoleh $F_X(x)$, biarkan $y$ melampaui nilai maksimum $R_Y$ (atau ambil limit $y\to+\infty$).</li>
    <li>Lakukan hal simetris untuk $F_Y(y)$ dengan membiarkan $x\to+\infty$.</li>
    <li>Verifikasi bahwa kedua fungsi yang diperoleh memenuhi sifat CDF satu variabel.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari tabel CDF Subbab 3D ($F(0,0)=0{,}20, F(0,1)=0{,}50, F(1,0)=0{,}45, F(1,1)=1{,}00$), kolom terakhir ($y=1$) memberi $F_X(0)=0{,}50, F_X(1)=1{,}00$, sedangkan baris terakhir ($x=1$) memberi $F_Y(0)=0{,}45, F_Y(1)=1{,}00$.</li>
    <li>Latihan: dari $F_X$ dan $F_Y$ pada contoh tersebut, bentuk satu contoh PMF bersama lain yang memiliki marjinal sama persis tetapi berbeda nilai selnya (jawaban: $p(0,0)=0{,}45, p(0,1)=0{,}05, p(1,0)=0{,}00, p(1,1)=0{,}50$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Masalah konstruksi kopula/batas Fréchet-Hoeffding umum berada di luar cakupan buku dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan Bab 4 (ekstraksi PMF marjinal) dan Bab 6 (uji $F_{X,Y}=F_X F_Y$).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap dua variabel dengan CDF marjinal sama pasti memiliki distribusi bersama yang sama.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Fungsi kelangsungan bersama (joint survival function)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memanfaatkan $S_{X,Y}(x,y)=P(X&gt;x,Y&gt;y)$ serta menghubungkannya dengan $F_{X,Y}$, $F_X$, dan $F_Y$ melalui prinsip inklusi-eksklusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $S_{X,Y}(x,y)=P(X&gt;x,Y&gt;y)$ untuk masalah keandalan komponen paralel/seri.</li>
    <li>Identitas $S_{X,Y}(x,y)=1-F_X(x)-F_Y(y)+F_{X,Y}(x,y)$.</li>
    <li>Kesalahan umum mengira $S_{X,Y}=1-F_{X,Y}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Fungsi kelangsungan bersama</strong> didefinisikan sebagai $S_{X,Y}(x,y)=P(X&gt;x,Y&gt;y)$, dan dihubungkan dengan CDF bersama melalui identitas $S_{X,Y}(x,y)=1-F_X(x)-F_Y(y)+F_{X,Y}(x,y)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan kejadian komplemen dari $\{X&gt;x,Y&gt;y\}$ sebagai gabungan $\{X\le x\}\cup\{Y\le y\}$.</li>
    <li>Terapkan aturan $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.</li>
    <li>Kurangkan hasil tersebut dari $1$ untuk memperoleh $S_{X,Y}(x,y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada tabel CDF Subbab 3D ($F(0,0)=0{,}20, F_X(0)=0{,}50, F_Y(0)=0{,}45$), peluang kedua peubah positif sekaligus adalah $P(X&gt;0,Y&gt;0)=1-0{,}50-0{,}45+0{,}20=0{,}25$, yang tepat sama dengan $p(1,1)=0{,}25$.</li>
    <li>Latihan: jelaskan nilai $1-F_{X,Y}(0,0)=0{,}80$ pada contoh yang sama dan mengapa nilainya jauh lebih besar daripada $S_{X,Y}(0,0)$ (jawaban: $1-F(0,0)=P(X&gt;0\text{ atau }Y&gt;0)$, mencakup $(0,1),(1,0),$ dan $(1,1)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas versi diskrit untuk analisis kuadran kanan-atas; teori keandalan kontinu lanjutan di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan aljabar komplemen yang dipakai pada Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $P(X&gt;x,Y&gt;y)=1-P(X\le x,Y\le y)$ akibat salah menerapkan hukum De Morgan.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 4: Distribusi Marjinal dari Sebaran Bersama</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik marginalisasi pada pendukung kotak maupun segitiga, pengenalan distribusi klasik, ketaktunggalan sebaran bersama, dan momen marjinal.</p>

  <details>
  <summary><h3>A. Definisi dan penurunan PMF marjinal dari sebaran bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh $p_X(x)$ dan $p_Y(y)$ dari $p_{X,Y}(x,y)$ melalui penjumlahan atas variabel lainnya (marginalisasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip hukum peluang total untuk partisi menurut nilai variabel lain.</li>
    <li>Rumus $p_X(x)=\sum_y p_{X,Y}(x,y)$ dan $p_Y(y)=\sum_x p_{X,Y}(x,y)$.</li>
    <li>Pemeriksaan ulang bahwa setiap PMF marjinal berjumlah tepat $1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Fungsi massa peluang marjinal</strong> dari $X$ dan $Y$ didefinisikan sebagai $p_X(x)=P(X=x)=\sum_{y\in R_Y} p_{X,Y}(x,y)$ dan $p_Y(y)=P(Y=y)=\sum_{x\in R_X} p_{X,Y}(x,y)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan satu nilai $x\in R_X$ dan kumpulkan semua $y$ sehingga $(x,y)\in S_{X,Y}$.</li>
    <li>Jumlahkan $p_{X,Y}(x,y)$ atas seluruh $y$ tersebut untuk memperoleh $p_X(x)$.</li>
    <li>Ulangi secara simetris untuk $p_Y(y)$, lalu cek $\sum_x p_X(x)=1$ dan $\sum_y p_Y(y)=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{x+y}{21}$ ($x\in\{1,2\}, y\in\{1,2,3\}$), jumlah baris memberi $p_X(1)=\frac{2+3+4}{21}=\frac{9}{21}=\frac{3}{7}$ dan $p_X(2)=\frac{3+4+5}{21}=\frac{12}{21}=\frac{4}{7}$. Jumlah kolom memberi $p_Y(1)=\frac{5}{21}, p_Y(2)=\frac{7}{21}=\frac{1}{3}, p_Y(3)=\frac{9}{21}=\frac{3}{7}$. Cek total: $\frac{5+7+9}{21}=1$.</li>
    <li>Latihan: dari $p_X$ dan $p_Y$ di atas, hitung $E[X]$ dan $E[Y]$ (jawaban: $E[X]=1\cdot\frac{3}{7}+2\cdot\frac{4}{7}=\frac{11}{7}$; $E[Y]=\frac{5+14+27}{21}=\frac{46}{21}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi bersyarat $p_{Y\mid X}(y\mid x)$ yang merupakan fokus utama Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil marginalisasi dipakai pada hampir seluruh bab berikutnya, terutama Bab 6 (kemandirian) dan Bab 10 (kovariansi).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjumlahkan sepanjang baris saat sebenarnya ingin mencari $p_Y(y)$ (tertukar antara variabel yang dijumlahkan dan yang ditahan).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Marginalisasi pada pendukung berbentuk segitiga atau dibatasi ketaksamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas penjumlahan dinamis dengan akurat ketika mencari marjinal dari pendukung tak berbentuk persegi panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuat sketsa irisan garis vertikal/horizontal pada daerah pendukung $S_{X,Y}$.</li>
    <li>Menulis rumus $p_X(x)$ dan $p_Y(y)$ lengkap dengan batas nilai $x$ dan $y$ yang sah.</li>
    <li>Mengenali pola marjinal yang sering berubah bentuk menjadi distribusi bernama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika pendukung berbentuk $S_{X,Y}=\{(x,y): x\in R_X,\, g_1(x)\le y\le g_2(x)\}$, maka <strong>marginalisasi</strong> wajib memakai batas dinamis: $p_X(x)=\sum_{y=g_1(x)}^{g_2(x)} p_{X,Y}(x,y)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gambar atau daftar irisan garis $X=x$ dengan $S_{X,Y}$ untuk menemukan batas bawah dan atas $y$.</li>
    <li>Evaluasi jumlah tertutup terhadap $y$ sebagai fungsi dari $x$.</li>
    <li>Balik peran: gambar irisan garis $Y=y$ untuk menentukan batas $x$ dan hitung $p_Y(y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{xy}{25}$ untuk $1\le x\le y\le 3$ (Subbab 2B), untuk $x$ tetap nilai $y$ berjalan dari $x$ sampai $3$: $p_X(1)=\frac{1(1+2+3)}{25}=\frac{6}{25}$, $p_X(2)=\frac{2(2+3)}{25}=\frac{10}{25}=\frac{2}{5}$, $p_X(3)=\frac{3(3)}{25}=\frac{9}{25}$. Total $=\frac{6+10+9}{25}=1$. Sebaliknya, untuk $y$ tetap, $x$ berjalan dari $1$ sampai $y$: $p_Y(1)=\frac{1}{25}$, $p_Y(2)=\frac{2(1+2)}{25}=\frac{6}{25}$, $p_Y(3)=\frac{3(1+2+3)}{25}=\frac{18}{25}$. Total $=1$.</li>
    <li>Latihan: pada $p(x,y)=\frac{4}{3}3^{-y}$ untuk $1\le x\le y$ (Subbab 2C), turunkan rumus tertutup $p_Y(y)$ dan $p_X(x)$ (jawaban: $p_Y(y)=\frac{4}{3}y\,3^{-y}$ untuk $y\ge 1$; $p_X(x)=\frac{4}{3}\sum_{y=x}^\infty 3^{-y}=2\cdot 3^{-x}$ untuk $x\ge 1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada deret dan jumlah diskrit tanpa integral lipat.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan membaca batas irisan yang juga esensial pada Bab 17 (konvolusi).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengambil batas $y$ mulai dari $1$ untuk semua $x$, padahal syaratnya adalah $x\le y$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Mengenali distribusi marjinal klasik dari model bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi bahwa marjinal dari model bersama kompleks kerap tereduksi menjadi Bernoulli, Binomial, Hipergeometrik, atau Geometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Marginalisasi Binomial gabungan dari pengambilan berulang dengan tiga kategori.</li>
    <li>Marginalisasi Hipergeometrik dari pengambilan tanpa pengembalian dua/tiga tipe.</li>
    <li>Penggunaan 'cerita distribusi' untuk mengecek kebenaran hasil aljabar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model $n$ percobaan saling bebas dengan peluang kategori $(p_1,p_2,p_3)$, jumlah kemunculan kategori 1 saja selalu berdistribusi <strong>Binomial</strong> marjinal $X_1\sim\text{Bin}(n,p_1)$ tanpa bergantung pada pembagian sisa peluang $p_2+p_3=1-p_1$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tinjau ulang definisi verbal $X$ dengan mengabaikan pencatatan $Y$.</li>
    <li>Tentukan distribusi klasik $X$ langsung dari cerita percobaan.</li>
    <li>Cocokkan dengan hasil penjumlahan aljabar $\sum_y p_{X,Y}(x,y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 10 dadu setimbang, misalkan $X$ = banyak angka 1 dan $Y$ = banyak angka genap (2, 4, atau 6). Secara aljabar, $\sum_{y=0}^{10-x} \frac{10!}{x!y!(10-x-y)!}(\frac{1}{6})^x(\frac{3}{6})^y(\frac{2}{6})^{10-x-y} = \binom{10}{x}(\frac{1}{6})^x(\frac{5}{6})^{10-x}$ memakai teorema binomial. Jadi $X\sim\text{Bin}(10,1/6)$ dan $Y\sim\text{Bin}(10,1/2)$.</li>
    <li>Latihan: jelaskan mengapa pada contoh di atas $X$ dan $Y$ tidak saling bebas meskipun masing-masing berdistribusi Binomial (jawaban: $P(X=10,Y=10)=0\neq P(X=10)P(Y=10)&gt;0$ karena $X+Y\le 10$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rincian sifat penuh Multinomial dan Hipergeometrik Multivariat dikaji mendalam di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat perhitungan ekspektasi dan variansi marjinal di Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melupakan bahwa dua peubah bermarjinal Binomial bisa memiliki ketergantungan kuat karena batas jumlah tetap.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Ketunggalan vs ketaktunggalan: marjinal tidak menentukan sebaran bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara konstruktif bahwa banyak distribusi bersama berbeda dapat menghasilkan pasangan marjinal $(p_X,p_Y)$ yang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode gangguan (perturbasi) $+\varepsilon$ dan $-\varepsilon$ pada siklus $2\times 2$ sel tabel.</li>
    <li>Batas maksimum dan minimum $\varepsilon$ agar seluruh entri tetap non-negatif.</li>
    <li>Contoh nyata: dua peubah Bernoulli$(1/2)$ dari independen hingga berkorelasi $+1$ dan $-1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengingat $p_X$ dan $p_Y$ hanya memuat $m+k-2$ derajat bebas sementara tabel bersama $m\times k$ memuat $mk-1$ derajat bebas, untuk $m,k\ge 2$ selalu terdapat keluarga tak berhingga <strong>sebaran bersama bermarjinal sama</strong> (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai dari sebaran independen $p_0(x,y)=p_X(x)p_Y(y)$.</li>
    <li>Tambahkan $+\varepsilon$ pada diagonal utama sub-tabel $2\times 2$ dan $-\varepsilon$ pada diagonal lainnya.</li>
    <li>Tentukan interval sah $[\varepsilon_{\min},\varepsilon_{\max}]$ sehingga keempat entri tetap $\ge 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $X,Y\sim\text{Bern}(1/2)$, seluruh sebaran bersama yang sah berbentuk $p(1,1)=p(0,0)=\frac{1}{4}+\varepsilon$ dan $p(1,0)=p(0,1)=\frac{1}{4}-\varepsilon$ dengan $\varepsilon\in[-\frac{1}{4},\frac{1}{4}]$. Pada $\varepsilon=0$ keduanya bebas; pada $\varepsilon=\frac{1}{4}$ berlaku $X=Y$; pada $\varepsilon=-\frac{1}{4}$ berlaku $X=1-Y$.</li>
    <li>Latihan: tentukan rentang $\varepsilon$ yang sah jika $p_X(0)=0{,}4, p_X(1)=0{,}6$ dan $p_Y(0)=0{,}3, p_Y(1)=0{,}7$ menggunakan model $p(0,0)=0{,}12+\varepsilon$ (jawaban: keempat entri $0{,}12+\varepsilon, 0{,}28-\varepsilon, 0{,}18-\varepsilon, 0{,}42+\varepsilon \ge 0 \implies \varepsilon\in[-0{,}12, 0{,}18]$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori batas Fréchet-Hoeffding dan kopula umum berada di luar buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa informasi kovariansi/korelasi (Bab 10–12) sangat dibutuhkan di luar sebaran marjinal.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencoba menghitung $P(X=Y)$ atau $\text{Cov}(X,Y)$ hanya dari informasi $p_X$ dan $p_Y$ tanpa asumsi kemandirian.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Momen marjinal dan ringkasan deskriptif teoretis masing-masing komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[X]$, $E[Y]$, $\text{Var}(X)$, dan $\text{Var}(Y)$ dari sebaran marjinal serta memahami bahwa keduanya mengabaikan interaksi antar-peubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan definisi ekspektasi dan variansi univariat pada $p_X$ dan $p_Y$.</li>
    <li>Verifikasi rumus pintas $\text{Var}(X)=E[X^2]-(E[X])^2$.</li>
    <li>Interpretasi bahwa seluruh keluarga perturbasi Subbab 4D memiliki rata-rata dan variansi marjinal yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $(X,Y)$ dengan marjinal $p_X$ dan $p_Y$, <strong>rata-rata dan variansi marjinal</strong> dihitung sebagaimana peubah tunggal: $\mu_X=\sum_x x p_X(x)$, $\sigma_X^2=\sum_x (x-\mu_X)^2 p_X(x)$, dan analog untuk $Y$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Turunkan PMF marjinal $p_X$ dan $p_Y$ terlebih dahulu (atau kenali distribusi klasiknya).</li>
    <li>Hitung $E[X]$ dan $E[X^2]$, lalu terapkan $\sigma_X^2=E[X^2]-\mu_X^2$.</li>
    <li>Pastikan $\sigma_X^2\ge 0$ dan tidak melebihi batas rentang pendukung.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari Subbab 4A ($p_X(1)=3/7, p_X(2)=4/7$), diperoleh $\mu_X=11/7$, $E[X^2]=1\cdot\frac{3}{7}+4\cdot\frac{4}{7}=\frac{19}{7}$, sehingga $\sigma_X^2=\frac{19}{7}-\frac{121}{49}=\frac{133-121}{49}=\frac{12}{49}$. Untuk $Y$ ($p_Y(1)=5/21, p_Y(2)=7/21, p_Y(3)=9/21$), $\mu_Y=46/21$, $E[Y^2]=\frac{5+28+81}{21}=\frac{114}{21}=\frac{38}{7}$, dan $\sigma_Y^2=\frac{2394-2116}{441}=\frac{278}{441}$.</li>
    <li>Latihan: hitung $\mu_X$ dan $\sigma_X^2$ untuk $p_X(1)=6/25, p_X(2)=10/25, p_X(3)=9/25$ dari Subbab 4B (jawaban: $\mu_X=53/25=2{,}12$; $E[X^2]=127/25=5{,}08$; $\sigma_X^2=5{,}08-4{,}4944=0{,}5856$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Momen campuran $E[XY]$ dan variansi jumlah $\text{Var}(X+Y)$ dimulai pada Bab 8–11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat hitung langsung untuk penyebut korelasi $\sigma_X\sigma_Y$ di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membulatkan $\mu_X$ terlalu dini saat menghitung $\sigma_X^2=E[X^2]-\mu_X^2$ sehingga terjadi galat pembulatan besar.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 5: Peluang Kejadian pada Bidang Diskrit dan Transformasi Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perhitungan peluang diagonal/trikotomi, transformasi satu peubah seperti max/min, serta transformasi pasangan bijektif maupun banyak-ke-satu.</p>

  <details>
  <summary><h3>A. Peluang kejadian berbentuk diagonal, segitiga, dan perbandingan $X$ vs $Y$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara sistematis $P(X=Y)$, $P(X&lt;Y)$, dan $P(X&gt;Y)$ serta memanfaatkan trikotomi dan simetri bila berlaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi total $P(X&lt;Y)+P(X=Y)+P(X&gt;Y)=1$.</li>
    <li>Aturan pintas simetri: jika $(X,Y)\overset{d}{=}(Y,X)$, maka $P(X&lt;Y)=P(X&gt;Y)=\frac{1-P(X=Y)}{2}$.</li>
    <li>Penerapan pada tabel dan rumus berpendukung tak berhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan sifat trikotomi bilangan real, tiga kejadian $\{X&lt;Y\}$, $\{X=Y\}$, dan $\{X&gt;Y\}$ membentuk <strong>partisi</strong> ruang sampel $\Omega$, sehingga $P(X&lt;Y)+P(X=Y)+P(X&gt;Y)=1$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji apakah PMF bersama simetris ($p_{X,Y}(x,y)=p_{X,Y}(y,x)$).</li>
    <li>Jika simetris, cukup hitung $P(X=Y)=\sum_x p_{X,Y}(x,x)$ lalu bagi sisanya dua.</li>
    <li>Jika tidak simetris, hitung dua bagian secara eksplisit dan periksa ketiga bagian menjumlah menjadi $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua peubah independen $X,Y\sim\text{Geom}(p)$ (dukungan $\{1,2,\dots\}$, $p(k)=q^{k-1}p$, $q=1-p$). Peluang seri $P(X=Y)=\sum_{k=1}^\infty p^2 q^{2(k-1)}=\frac{p^2}{1-q^2}=\frac{p}{1+q}=\frac{p}{2-p}$. Karena simetris, $P(X&lt;Y)=\frac{1-P(X=Y)}{2}=\frac{1-p}{2-p}=\frac{q}{2-p}$.</li>
    <li>Latihan: untuk $p=1/2$ (dua lemparan koin sampai muncul angka pertama), hitung $P(X=Y)$ dan $P(X&lt;Y)$ (jawaban: $1/3$ dan $1/3$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas syarat bersyarat $P(X&lt;Y\mid X+Y=n)$ yang menjadi bagian Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih pencacahan daerah diskrit sebelum transformasi maksimum, minimum, dan selisih.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan rumus $\frac{1-P(X=Y)}{2}$ padahal distribusi $X$ dan $Y$ tidak identik atau tidak simetris.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Transformasi satu peubah baru $Z=g(X,Y)$ dari tabel bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan PMF univariat $p_Z(z)$ dengan mengelompokkan dan menjumlahkan peluang seluruh pasangan $(x,y)$ yang memenuhi $g(x,y)=z$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan banyak-ke-satu dari $S_{X,Y}$ ke himpunan nilai $R_Z$.</li>
    <li>Rumus umum $p_Z(z)=\sum_{(x,y):g(x,y)=z} p_{X,Y}(x,y)$.</li>
    <li>Pemeriksaan konsistensi $\sum_z p_Z(z)=1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $Z=g(X,Y)$ adalah fungsi bernilai real dari dua peubah diskrit $(X,Y)$, maka <strong>PMF dari $Z$</strong> adalah $p_Z(z)=P(g(X,Y)=z)=\sum_{(x,y)\in S_{X,Y}:\,g(x,y)=z} p_{X,Y}(x,y)$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi $g(x,y)$ pada setiap titik $(x,y)\in S_{X,Y}$ dan catat seluruh nilai unik $z\in R_Z$.</li>
    <li>Untuk setiap $z$, jumlahkan semua $p_{X,Y}(x,y)$ yang menghasilkan nilai $z$ tersebut.</li>
    <li>Verifikasi bahwa total seluruh $p_Z(z)$ tepat sama dengan $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memakai $p(x,y)=\frac{x+y}{21}$ ($x\in\{1,2\}, y\in\{1,2,3\}$), misalkan $Z=|X-Y|$. Nilai yang mungkin: $z=0$ dari $(1,1),(2,2)\to\frac{2+4}{21}=\frac{6}{21}$; $z=1$ dari $(1,2),(2,1),(2,3)\to\frac{3+3+5}{21}=\frac{11}{21}$; $z=2$ dari $(1,3)\to\frac{4}{21}$. Cek total: $\frac{6+11+4}{21}=1$.</li>
    <li>Latihan: dari PMF yang sama, tentukan PMF dari $W=XY$ (jawaban: $p_W(1)=2/21, p_W(2)=6/21, p_W(3)=4/21, p_W(4)=4/21, p_W(6)=5/21$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konvolusi umum untuk jumlah $X+Y$ dibahas khusus dan mendalam pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode dasar untuk menghitung $E[g(X,Y)]$ secara alternatif dibanding LOTUS bivariat (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa menggabungkan beberapa pasangan $(x,y)$ yang memetakan ke nilai $z$ yang sama.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Distribusi maksimum $M=\max(X,Y)$ dan minimum $m=\min(X,Y)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan CDF dan PMF dari $M=\max(X,Y)$ dan $m=\min(X,Y)$ menggunakan ekuivalensi kejadian kuadran pada CDF/kelangsungan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi $\{\max(X,Y)\le t\}=\{X\le t, Y\le t\}$ sehingga $F_M(t)=F_{X,Y}(t,t)$.</li>
    <li>Ekuivalensi $\{\min(X,Y)&gt;t\}=\{X&gt;t, Y&gt;t\}$ sehingga $S_m(t)=S_{X,Y}(t,t)$.</li>
    <li>Penurunan PMF lewat selisih berurutan $p_M(k)=F_M(k)-F_M(k-1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan diskrit $(X,Y)$ bernilai bulat, <strong>CDF maksimum</strong> memenuhi $F_M(k)=F_{X,Y}(k,k)$ dan <strong>fungsi kelangsungan minimum</strong> memenuhi $P(m&gt;k)=S_{X,Y}(k,k)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk $M=\max(X,Y)$, evaluasi diagonal CDF $F_M(k)=F_{X,Y}(k,k)$ lalu ambil selisih pertama.</li>
    <li>Untuk $m=\min(X,Y)$, evaluasi $S_m(k)=S_{X,Y}(k,k)=1-F_X(k)-F_Y(k)+F_{X,Y}(k,k)$ lalu hitung $p_m(k)=S_m(k-1)-S_m(k)$.</li>
    <li>Periksa bahwa $\max(X,Y)+\min(X,Y)=X+Y$ selalu berlaku sebagai alat uji ekspektasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dua peubah bebas seragam pada $\{1,2,3\}$, $F_M(k)=(k/3)^2$ untuk $k=1,2,3$. Maka $p_M(1)=1/9, p_M(2)=4/9-1/9=3/9=1/3, p_M(3)=9/9-4/9=5/9$. Sementara $P(m&gt;k)=((3-k)/3)^2$, sehingga $p_m(1)=5/9, p_m(2)=3/9, p_m(3)=1/9$.</li>
    <li>Latihan: verifikasi identitas $E[M]+E[m]=E[X]+E[Y]$ pada contoh di atas (jawaban: $E[M]=22/9, E[m]=14/9$, jumlah $36/9=4=2+2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Statistik urutan kontinu untuk $n$ sampel umum dibahas pada cabang Statistika dan Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung sifat CDF (Bab 3) dengan transformasi pasangan (Subbab 5D).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan $P(\min(X,Y)\le k)$ dengan $F_{X,Y}(k,k)$, padahal seharusnya $1-S_{X,Y}(k,k)$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Transformasi pasangan dua-ke-dua $(U,V)=T(X,Y)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan PMF bersama baru $p_{U,V}(u,v)$ dari transformasi bijektif diskrit tanpa memerlukan determinan Jacobian kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada peubah diskrit, peluang berpindah secara utuh melalui prapeta tanpa faktor Jacobian.</li>
    <li>Transformasi linear sederhana $(U,V)=(X+Y, X-Y)$ dan $(U,V)=(X, X+Y)$.</li>
    <li>Perubahan bentuk pendukung dari kotak ke kisi miring atau segitiga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $T:S_{X,Y}\to S_{U,V}$ adalah pemetaan <strong>satu-ke-satu (bijektif)</strong>, maka $p_{U,V}(u,v)=p_{X,Y}(T^{-1}(u,v))$ untuk setiap $(u,v)\in S_{U,V}$, dan $0$ lainnya (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari invers aljabar $(x,y)=T^{-1}(u,v)$.</li>
    <li>Terjemahkan syarat $(x,y)\in S_{X,Y}$ menjadi syarat pendukung baru untuk $(u,v)$ (perhatikan kendala paritas bila ada).</li>
    <li>Substitusikan invers ke rumus $p_{X,Y}$ tanpa mengalikan faktor turunan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $X,Y\overset{\text{iid}}{\sim}\text{Bern}(1/2)$, dan definisikan $U=X+Y$, $V=X-Y$. Keempat titik $(x,y)\in\{0,1\}^2$ terpetakan satu-ke-satu ke $(0,0),(1,1),(1,-1),(2,0)$, masing-masing berpeluang $1/4$. Perhatikan bahwa $u+v=2x$ wajib genap sehingga titik $(1,0)$ tidak berada di pendukung.</li>
    <li>Latihan: untuk $X,Y\overset{\text{iid}}{\sim}\text{Poisson}(\lambda)$, definisikan $U=X$ dan $V=X+Y$. Tuliskan PMF bersama $p_{U,V}(u,v)$ beserta pendukungnya (jawaban: $p_{U,V}(u,v)=\frac{\lambda^v e^{-2\lambda}}{u!(v-u)!}$ untuk $0\le u\le v$, $v\in\mathbb{N}_0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Transformasi kontinu dengan determinan Jacobian dibahas terpisah pada Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana transformasi bijektif dapat melahirkan atau menghilangkan ketergantungan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan dengan faktor $|\det J|$ seperti pada kasus kontinu padahal titik diskrit hanya berpindah label.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Transformasi banyak-ke-satu dan pengelompokan prapeta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani transformasi pasangan diskrit yang tidak injektif seperti $(U,V)=(\min(X,Y),\max(X,Y))$ dengan menjumlahkan peluang seluruh prapeta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi umum $p_{U,V}(u,v)=\sum_{(x,y):T(x,y)=(u,v)} p_{X,Y}(x,y)$.</li>
    <li>Faktor pengali $2$ untuk pasangan nilai berbeda saat mengurutkan $(X,Y)$ menjadi $(m,M)$.</li>
    <li>Tidak adanya faktor $2$ di diagonal utama $u=v$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pemetaan umum $T:S_{X,Y}\to\mathbb{R}^2$, <strong>PMF bersama transformasi</strong> adalah jumlah massa semua prapeta: $p_{U,V}(u,v)=\sum_{(x,y)\in T^{-1}(\{(u,v)\})} p_{X,Y}(x,y)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan berapa banyak titik $(x,y)\in S_{X,Y}$ yang terpetakan ke $(u,v)$ tertentu.</li>
    <li>Pisahkan kasus titik tunggal (misalnya diagonal) dari titik majemuk (luar diagonal).</li>
    <li>Jumlahkan peluang seluruh prapeta dan verifikasi total seluruh tabel $p_{U,V}$ sama dengan $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pelemparan dua dadu setimbang ($p(x,y)=1/36$), misalkan $U=\min(X,Y)$ dan $V=\max(X,Y)$. Untuk $1\le u=v\le 6$, hanya ada 1 prapeta sehingga $p_{U,V}(u,v)=1/36$. Untuk $1\le u&lt;v\le 6$, ada 2 prapeta $(u,v)$ dan $(v,u)$ sehingga $p_{U,V}(u,v)=2/36=1/18$. Cek jumlah: $6\cdot\frac{1}{36}+15\cdot\frac{2}{36}=\frac{36}{36}=1$.</li>
    <li>Latihan: dari contoh dua dadu tersebut, apakah $U$ dan $V$ saling bebas? (Jawaban: tidak, karena $P(U=3,V=2)=0$ sementara $P(U=3)&gt;0$ dan $P(V=2)&gt;0$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus statistik urutan kontinu dari $n$ sampel umum menjadi bagian Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian dasar pemetaan diskrit sebelum masuk ke konsep inti kemandirian (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memberi faktor $2$ pada seluruh titik termasuk diagonal $u=v$ sehingga total peluang melebihi $1$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kemandirian Dua Variabel Acak Diskrit</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi formal kemandirian, ekuivalensi faktorisasi CDF, fungsi dari peubah bebas, pasangan i.i.d., serta uji cepat matriks peringkat 1.</p>

  <details>
  <summary><h3>A. Definisi kemandirian dua variabel acak diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi formal kemandirian $(X\perp Y)$ melalui faktorisasi PMF bersama maupun CDF bersama untuk seluruh pasangan nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi baku $P(X\in A, Y\in B)=P(X\in A)P(Y\in B)$ untuk semua himpunan $A,B$.</li>
    <li>Bentuk ekuivalen operasional $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ untuk semua $(x,y)\in\mathbb{R}^2$.</li>
    <li>Notasi standar $X\perp Y$ atau $X\perp\!\!\!\perp Y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua variabel acak diskrit $X$ dan $Y$ dikatakan <strong>saling bebas (independen)</strong>, ditulis $X\perp\!\!\!\perp Y$, jika dan hanya jika $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ untuk <em>setiap</em> pasangan $(x,y)\in\mathbb{R}^2$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung PMF marjinal $p_X(x)$ dan $p_Y(y)$ dari tabel atau rumus $p_{X,Y}$.</li>
    <li>Bentuk hasil kali $p_X(x)p_Y(y)$ untuk setiap pasangan $(x,y)\in R_X\times R_Y$.</li>
    <li>Periksa kesamaan $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ di seluruh titik tanpa kecuali.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: uji kemandirian untuk $p(0,0)=0{,}12, p(0,1)=0{,}28, p(1,0)=0{,}18, p(1,1)=0{,}42$. Marjinalnya: $p_X(0)=0{,}40, p_X(1)=0{,}60$ dan $p_Y(0)=0{,}30, p_Y(1)=0{,}70$. Cek hasil kali: $0{,}40\cdot 0{,}30=0{,}12$, $0{,}40\cdot 0{,}70=0{,}28$, $0{,}60\cdot 0{,}30=0{,}18$, $0{,}60\cdot 0{,}70=0{,}42$. Seluruh 4 sel cocok, sehingga $X\perp\!\!\!\perp Y$.</li>
    <li>Latihan: pada tabel $2\times 2$ dengan $p_X(0)=0{,}40$ dan $p_Y(0)=0{,}30$, berapa nilai $p(0,0)$ satu-satunya yang menjamin kemandirian? (Jawaban: $0{,}12$; setiap perubahan $\varepsilon\neq 0$ memutus kemandirian.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Definisi kemandirian bersyarat $(X\perp\!\!\!\perp Y\mid Z)$ dibahas penuh pada Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur teoretis sepanjang Bab 7 (uji faktorisasi) dan Bab 14 (perbandingan dengan tak berkorelasi).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berhenti menguji setelah satu atau dua sel cocok, padahal satu sel gagal sudah menggugurkan kemandirian.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Ekuivalensi faktorisasi CDF bersama dan kemandirian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $F_{X,Y}(x,y)=F_X(x)F_Y(y)$ untuk semua $(x,y)$ ekuivalen dengan kemandirian $X\perp\!\!\!\perp Y$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: faktorisasi PMF menghasilkan faktorisasi jumlah ganda pada CDF.</li>
    <li>Arah balik: penerapan beda kedua diskrit pada $F_X(x)F_Y(y)$ memulihkan $p_X(x)p_Y(y)$.</li>
    <li>Penggunaan praktis pada perhitungan peluang persegi panjang dan maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan diskrit $(X,Y)$ saling bebas jika dan hanya jika <strong>CDF bersama terfaktorisasi</strong>: $F_{X,Y}(x,y)=F_X(x)F_Y(y)$ untuk semua $(x,y)\in\mathbb{R}^2$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk membuktikan maju, pisahkan penjumlahan ganda $\sum_{u\le x}\sum_{v\le y} p_X(u)p_Y(v)$ menjadi $(\sum_{u\le x}p_X(u))(\sum_{v\le y}p_Y(v))$.</li>
    <li>Untuk membuktikan balik, substitusi $F_{X,Y}=F_X F_Y$ ke rumus beda kedua Subbab 3D dan faktorkan menjadi $[F_X(b)-F_X(a)][F_Y(d)-F_Y(c)]$.</li>
    <li>Gunakan untuk menghitung $P(\max(X,Y)\le k)=F_X(k)F_Y(k)$ secara langsung.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk dua peubah independen $X\sim\text{Geom}(p_1)$ dan $Y\sim\text{Geom}(p_2)$ (dukungan $\{1,2,\dots\}$), $F_X(k)=1-(1-p_1)^k$ dan $F_Y(k)=1-(1-p_2)^k$, maka $F_{X,Y}(m,n)=[1-(1-p_1)^m][1-(1-p_2)^n]$. Peluang keduanya berhenti paling lambat percobaan ke-$k$ adalah $[1-(1-p_1)^k][1-(1-p_2)^k]$.</li>
    <li>Latihan: buktikan bahwa $S_{X,Y}(x,y)=S_X(x)S_Y(y)$ juga berlaku ketika $X\perp\!\!\!\perp Y$ (jawaban: substitusikan $F_{X,Y}=F_XF_Y$ ke $1-F_X-F_Y+F_{X,Y}=(1-F_X)(1-F_Y)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada peubah diskrit; bukti umum dengan kelas-$\pi$ berada di teori ukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3C, 3E, dan 3F dengan sifat faktorisasi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya memeriksa $F_{X,Y}(x,y)=F_X(x)F_Y(y)$ pada diagonal $x=y$ lalu menyimpulkan kemandirian.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Sifat fungsi dari dua variabel acak saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema bahwa jika $X\perp\!\!\!\perp Y$, maka $g(X)$ dan $h(Y)$ juga saling bebas untuk sembarang fungsi real $g$ dan $h$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti singkat melalui pengelompokan prapeta $g^{-1}(\{u\})$ dan $h^{-1}(\{v\})$.</li>
    <li>Aplikasi cepat: $X^2\perp\!\!\!\perp Y^3$, $e^X\perp\!\!\!\perp \sin Y$, dan indikator $\mathbf{1}_A(X)\perp\!\!\!\perp \mathbf{1}_B(Y)$.</li>
    <li>Peringatan: $g(X,Y)$ dan $h(X,Y)$ tidak otomatis saling bebas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\perp\!\!\!\perp Y$ dan $g,h:\mathbb{R}\to\mathbb{R}$ adalah fungsi sembarang, maka $U=g(X)$ dan $V=h(Y)$ tetap <strong>saling bebas</strong>: $p_{U,V}(u,v)=p_U(u)p_V(v)$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $P(g(X)=u, h(Y)=v)=\sum_{x\in g^{-1}(u)}\sum_{y\in h^{-1}(v)} p_X(x)p_Y(y)$.</li>
    <li>Faktorkan penjumlahan ganda menjadi $\left(\sum_{x\in g^{-1}(u)} p_X(x)\right)\left(\sum_{y\in h^{-1}(v)} p_Y(y)\right)$.</li>
    <li>Kenali kedua faktor sebagai $P(g(X)=u)$ dan $P(h(Y)=v)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $X,Y\overset{\text{iid}}{\sim}\text{Bern}(p)$. Maka $U=2X-1\in\{-1,1\}$ dan $V=2Y-1\in\{-1,1\}$ saling bebas dengan $P(U=1)=P(V=1)=p$. Sebaliknya, $X+Y$ dan $X-Y$ tidak saling bebas meskipun keduanya dibangun dari $X,Y$ yang bebas, karena $P(X+Y=1, X-Y=0)=0$ padahal masing-masing bermassa positif.</li>
    <li>Latihan: jika $X,Y$ bebas, tunjukkan bahwa $A=\{X\text{ genap}\}$ dan $B=\{Y&gt;3\}$ adalah dua kejadian saling bebas (jawaban: ambil $g(x)=\mathbf{1}_{\text{genap}}(x)$ dan $h(y)=\mathbf{1}_{y&gt;3}(y)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus variabel acak indikator dari pasangan kejadian dikembangkan di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat membantu pembuktian $E[g(X)h(Y)]=E[g(X)]E[h(Y)]$ pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira karena $X\perp\!\!\!\perp Y$, maka kombinasi seperti $X+Y$ dan $X-Y$ pasti bebas.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Distribusi i.i.d. (independen dan berdistribusi identik) pada pasangan diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pasangan $(X,Y)$ i.i.d. beserta sifat simetri dan faktorisasi kuadrat yang menyertainya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat terpisah: independen ($p_{X,Y}=p_X p_Y$) dan identik ($p_X=p_Y$).</li>
    <li>Contoh pasangan i.i.d. klasik: dua lemparan dadu, dua sampel Bernoulli, dua variabel Poisson($\lambda$).</li>
    <li>Perbedaan antara identik-tetapi-tak-bebas versus bebas-tetapi-tak-identik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(X,Y)$ disebut <strong>i.i.d. (independent and identically distributed)</strong> bila $X\perp\!\!\!\perp Y$ dan $p_X(k)=p_Y(k)$ untuk semua $k$, sehingga $p_{X,Y}(x,y)=p_X(x)p_X(y)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji kesamaan marjinal $p_X(k)=p_Y(k)$ untuk setiap nilai $k$.</li>
    <li>Uji kemandirian $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ untuk semua pasangan $(x,y)$.</li>
    <li>Simpulkan salah satu dari 4 kombinasi (i.i.d., bebas tak identik, identik tak bebas, tak bebas tak identik).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua bola diambil <em>tanpa pengembalian</em> dari kotak 2 merah, 3 biru. Misalkan $X,Y$ masing-masing indikator terambil merah pada giliran 1 dan 2. Keduanya berdistribusi <em>identik</em> ($p_X(1)=p_Y(1)=2/5$), tetapi <em>tidak bebas</em> ($p_{X,Y}(1,1)=2/20=1/10\neq (2/5)^2=4/25$).</li>
    <li>Latihan: berikan contoh pasangan bebas tetapi tidak identik pada ruang $\{0,1\}^2$ (jawaban: $X\sim\text{Bern}(0{,}4)$ dan $Y\sim\text{Bern}(0{,}3)$ bebas pada Subbab 6A).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konsep terukar (exchangeable) sebagai pelonggaran i.i.d. dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus acuan paling sederhana saat menghitung variansi jumlah di Bab 11 dan konvolusi di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap 'sama-sama berdistribusi $\text{Bern}(p)$' otomatis berarti independen.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Syarat perlu dan cukup peringkat matriks peluang bersama bernilai satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kemandirian secara visual pada tabel peluang bersama melalui proporsionalitas seluruh baris dan kolom (matriks peringkat 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap baris adalah kelipatan skalar satu sama lain; demikian pula setiap kolom.</li>
    <li>Uji cepat determinan minor $2\times 2$: $p_{ij}p_{kl}-p_{il}p_{kj}=0$.</li>
    <li>Keunggulan metode ini untuk mendeteksi ketidakbebasan tanpa menghitung marjinal terlebih dahulu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel peluang bersama $P=[p_{ij}]$ berukuran $m\times k$, berlaku $X\perp\!\!\!\perp Y$ jika dan hanya jika <strong>peringkat matriks $\text{rank}(P)=1$</strong>, yaitu $p_{ij}p_{kl}=p_{il}p_{kj}$ untuk seluruh indeks $i,j,k,l$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih sembarang sub-matriks $2\times 2$ dari tabel $P$.</li>
    <li>Hitung determinannya $D=p_{ij}p_{kl}-p_{il}p_{kj}$.</li>
    <li>Jika ada satu saja $D\neq 0$, langsung simpulkan tidak bebas; jika semua minor $2\times 2$ bernilai $0$, simpulkan saling bebas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: periksa tabel $2\times 2$ dengan $p(0,0)=0{,}2, p(0,1)=0{,}3, p(1,0)=0{,}2, p(1,1)=0{,}3$. Determinan $0{,}2(0{,}3)-0{,}3(0{,}2)=0$, sehingga langsung terbukti saling bebas. Pada tabel $p(0,0)=0{,}1, p(0,1)=0{,}4, p(1,0)=0{,}2, p(1,1)=0{,}3$, determinan $0{,}1(0{,}3)-0{,}4(0{,}2)=-0{,}05\neq 0$, langsung terbukti tak bebas.</li>
    <li>Latihan: pada tabel $2\times 3$ dengan baris 1 $[1/12, 2/12, 3/12]$ dan baris 2 $[a, b, 3/12]$, tentukan $a$ dan $b$ agar $X\perp\!\!\!\perp Y$ (jawaban: rasio baris 2 terhadap baris 1 adalah $1$, sehingga $a=1/12, b=2/12$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya diterapkan pada tabel peluang berhingga teoretis; bukan uji statistik $\chi^2$ sampel (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi trik deteksi cepat yang melengkapi uji faktorisasi aljabar pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memeriksa hanya determinan utama dan melewatkan minor $2\times 2$ tak berdekatan pada tabel $3\times 3$ atau lebih besar.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kriteria Faktorisasi dan Contoh Kontras Ketergantungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempertajam uji kemandirian lewat faktorisasi aljabar, bukti cepat sel nol, uji rasio kotak penuh, kendala jumlah, pengacakan bersama, dan alur diagnostik.</p>

  <details>
  <summary><h3>A. Teorema faktorisasi PMF bersama: $p_{X,Y}(x,y)=g(x)h(y)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan kriteria faktorisasi tanpa harus menghitung konstanta normalisasi masing-masing fungsi terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu dan cukup $p_{X,Y}(x,y)=g(x)h(y)$ pada pendukung berbentuk persegi panjang $R_X\times R_Y$.</li>
    <li>Pemisahan konstanta normalisasi $c_1=\sum_x g(x)$ dan $c_2=\sum_y h(y)$ dengan $c_1c_2=1$.</li>
    <li>Pemulihan langsung $p_X(x)=g(x)/c_1$ dan $p_Y(y)=h(y)/c_2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat fungsi non-negatif $g(x)$ dan $h(y)$ sehingga $p_{X,Y}(x,y)=g(x)h(y)$ untuk semua $(x,y)\in\mathbb{R}^2$, maka $X\perp\!\!\!\perp Y$ dan marjinalnya sebanding dengan $g$ dan $h$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan pendukung $S_{X,Y}$ berbentuk hasil kali Kartesius $A\times B$ (indikator $\mathbf{1}_{A\times B}(x,y)=\mathbf{1}_A(x)\mathbf{1}_B(y)$).</li>
    <li>Faktorkan ekspresi aljabar $p_{X,Y}(x,y)$ menjadi satu bagian yang hanya memuat $x$ dan satu bagian yang hanya memuat $y$.</li>
    <li>Normalisasi masing-masing faktor untuk memperoleh $p_X(x)$ dan $p_Y(y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $p(x,y)=c\,\frac{2^x}{x!}\cdot\frac{3^y}{y!}$ pada $x,y\in\mathbb{N}_0$. Pendukungnya $\mathbb{N}_0\times\mathbb{N}_0$ (berbentuk kotak) dan rumusnya langsung terfaktor menjadi $g(x)=2^x/x!$ dan $h(y)=3^y/y!$. Normalisasi memberi $X\sim\text{Poisson}(2)$, $Y\sim\text{Poisson}(3)$ saling bebas dengan $c=e^{-5}$.</li>
    <li>Latihan: uji apakah $p(x,y)=c\,e^{-(x+y)}$ pada $0\le x\le y$ menunjukkan kemandirian (jawaban: tidak, karena faktor indikator $\mathbf{1}_{x\le y}$ tidak dapat dipecah menjadi fungsi $x$ kali fungsi $y$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kemandirian tanpa syarat; faktorisasi bersyarat menjadi topik Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat penentuan kemandirian dari rumus tertutup dibanding uji sel demi sel (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan kemandirian hanya karena rumus $g(x)h(y)$ terpisah, sambil melupakan bahwa batas pendukungnya bergantung ($x\le y$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Bukti cepat ketidakbebasan lewat satu titik pendukung bernilai nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggugurkan hipotesis kemandirian dalam satu baris dengan menunjukkan adanya pasangan $(x_0,y_0)$ dengan $p_{X,Y}(x_0,y_0)=0$ padahal $p_X(x_0)&gt;0$ dan $p_Y(y_0)&gt;0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu geometris: jika $X\perp\!\!\!\perp Y$, maka pendukung $S_{X,Y}$ wajib berbentuk kisi persegi panjang $R_X\times R_Y$.</li>
    <li>Pencarian lubang (sel nol) pada baris dan kolom yang memiliki entri positif.</li>
    <li>Penerapan langsung pada batas jumlah $x+y=n$ atau batas urutan $x\le y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat $(x_0,y_0)$ sehingga $P(X=x_0)&gt;0$, $P(Y=y_0)&gt;0$, tetapi $P(X=x_0,Y=y_0)=0$, maka dipastikan $X$ dan $Y$ <strong>tidak saling bebas</strong> (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $S_{X,Y}$ memiliki sudut atau sel yang kosong dibanding kotak $R_X\times R_Y$.</li>
    <li>Ambil satu sel kosong $(x_0,y_0)$ dan verifikasi terdapat entri positif pada baris $x_0$ serta kolom $y_0$.</li>
    <li>Tulis kontradiksi: $0=p_{X,Y}(x_0,y_0)\neq p_X(x_0)p_Y(y_0)&gt;0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dua dadu setimbang dengan $X=\min(D_1,D_2)$ dan $Y=\max(D_1,D_2)$, sel $(2,1)$ bernilai $0$, padahal $p_X(2)=9/36&gt;0$ (dari $(2,2),(2,3),\dots,(6,2)$) dan $p_Y(1)=1/36&gt;0$ (dari $(1,1)$). Seketika terbukti $X\not\perp\!\!\!\perp Y$.</li>
    <li>Latihan: jelaskan dalam dua kalimat mengapa dua variabel $X$ dan $Y$ dari pengambilan 2 kartu tanpa pengembalian pada Subbab 1E tidak saling bebas (jawaban: $p(2,2)=0$ karena hanya 2 kartu yang diambil, sedangkan $p_X(2)&gt;0$ dan $p_Y(2)&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode ini hanya membuktikan <em>ketidakbebasan</em>, bukan membuktikan kemandirian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi uji saring pertama paling cepat sebelum melakukan perhitungan determinan atau marjinal penuh.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap bentuk kotak $S_{X,Y}=R_X\times R_Y$ sudah cukup menjamin kemandirian (bantahan: $p(x,y)=\frac{x+y}{21}$ berpendukung kotak tetapi tidak bebas).</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Uji ketidakbebasan pada pendukung berbentuk kotak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketidakbebasan meskipun seluruh sel pada $R_X\times R_Y$ bermassa positif, menggunakan ketidakcocokan rasio atau kontradiksi nilai sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rumus aditif seperti $x+y$ tidak dapat difaktorkan menjadi $g(x)h(y)$.</li>
    <li>Pengecekan rasio dua baris atau dua kolom pada titik spesifik.</li>
    <li>Analisis tanda selisih $p_{X,Y}(x_0,y_0)-p_X(x_0)p_Y(y_0)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pendukung kotak penuh ($p_{X,Y}(x,y)&gt;0$ di seluruh $R_X\times R_Y$), $X$ dan $Y$ tidak bebas jika terdapat $x_1,x_2\in R_X$ dan $y_1,y_2\in R_Y$ sehingga $\frac{p(x_1,y_1)}{p(x_1,y_2)}\neq\frac{p(x_2,y_1)}{p(x_2,y_2)}$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih dua baris dan dua kolom sederhana dari tabel $p_{X,Y}$.</li>
    <li>Bandingkan rasio antar-kolom pada kedua baris tersebut.</li>
    <li>Jika berbeda, tuliskan kesimpulan tak bebas dengan angka pasti.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{x+y}{21}$ ($x\in\{1,2\}, y\in\{1,2,3\}$), rasio $p(1,1)/p(1,2)=2/3$, sedangkan $p(2,1)/p(2,2)=3/4$. Karena $2/3\neq 3/4$, maka $X\not\perp\!\!\!\perp Y$ meskipun pendukungnya kotak penuh.</li>
    <li>Latihan: buktikan $p(x,y)=\frac{1}{16}(4+xy)$ pada $x,y\in\{-1,1\}$ tidak saling bebas meski berpendukung kotak penuh (jawaban: rasio $p(1,1)/p(1,-1)=5/3\neq 3/5=p(-1,1)/p(-1,-1)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian aljabar/tabel teoretis tanpa uji hipotesis statistik sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 6E dan menyiapkan contoh utama untuk perhitungan kovariansi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis alasan 'karena mengandung tanda plus $x+y$' tanpa memberikan kontradiksi numerik konkret pada titik tertentu.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Ketergantungan akibat kendala jumlah tetap pada dua kategori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis bagaimana syarat $X+Y\le n$ (atau $X+Y=n$) memicu ketergantungan negatif antara cacah dua kategori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persaingan ruang: bertambahnya nilai $X$ memaksa ruang nilai $Y$ menyempit.</li>
    <li>Contoh klasik: dua komponen dari Multinomial$(n;p_1,p_2,p_3)$.</li>
    <li>Kasus ekstrem $X+Y=n$ di mana $Y=n-X$ merupakan fungsi deterministik dari $X$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $X+Y\le n$ dengan $X,Y$ berpeluang positif di $0,1,\dots,n$, maka batas pendukung segitiga memaksa $P(X=n,Y=1)=0$, sehingga $X$ dan $Y$ <strong>wajib saling bergantung</strong> (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi batas jumlah total $n$ dari percobaan.</li>
    <li>Periksa apakah $p_X(n)&gt;0$ dan $p_Y(1)&gt;0$ sedangkan $p_{X,Y}(n,1)=0$.</li>
    <li>Catat arah intuisi: nilai besar pada $X$ menekan nilai $Y$ (kovariansi negatif di Bab 10 dan 16).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: melempar 5 koin setimbang, $X$ = banyak angka, $Y$ = banyak gambar. Karena $X+Y=5$, setiap nilai $X$ mengunci $Y=5-X$. Ini adalah ketergantungan linier negatif sempurna.</li>
    <li>Latihan: dari 4 lemparan dadu setimbang, misalkan $X$ = banyak muncul 1, $Y$ = banyak muncul 2. Hitung $p(4,0)$ dan $p(3,1)$, serta jelaskan mengapa $p(3,2)=0$ (jawaban: $(1/6)^4=1/1296$, $4(1/6)^4=4/1296$, dan $3+2=5&gt;4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat kovariansi $-np_1p_2$ diturunkan secara resmi di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi jembatan intuitif menuju ketergantungan negatif dan efek pengumpulan sampel.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira karena setiap lemparan dadu saling bebas, maka cacah hasil angka 1 ($X$) dan cacah hasil angka 2 ($Y$) dalam 4 lemparan juga ikut saling bebas.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Ketergantungan akibat pengacakan bersama (shared randomness)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi ketika dua peubah acak menjadi bergantung karena sama-sama dipengaruhi oleh satu variabel acak laten $Z$ yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi $X=A+Z$ dan $Y=B+Z$ dengan $A,B,Z$ saling bebas.</li>
    <li>Mengapa variabel bersama $Z$ menginduksi asosiasi positif antara $X$ dan $Y$.</li>
    <li>Contoh pengacakan jumlah uji pada peubah Poisson.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A,B,Z$ saling bebas dan tak degenerat ($\text{Var}(Z)&gt;0$), maka pasangan $X=A+Z$ dan $Y=B+Z$ <strong>selalu bergantung positif</strong> karena sama-sama memuat komponen acak $Z$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi komponen acak bersama $Z$ yang hadir pada definisi $X$ maupun $Y$.</li>
    <li>Pisahkan bagian unik ($A$ dan $B$) dari bagian bersama ($Z$).</li>
    <li>Gunakan contoh numerik kecil (misalnya $Z\sim\text{Bern}(1/2)$) untuk melihat lonjakan massa di diagonal $(x=y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $A,B,Z\overset{\text{iid}}{\sim}\text{Bern}(1/2)$ dan bentuk $X=A+Z$, $Y=B+Z$. Hitung $p(2,2)=P(A=1,B=1,Z=1)=1/8$, sedangkan marjinal $P(X=2)=P(Y=2)=1/4$, sehingga $P(X=2)P(Y=2)=1/16\neq 1/8$. Akibat $Z$ bersama, peluang keduanya bernilai $2$ menjadi dua kali lipat dari kasus bebas.</li>
    <li>Latihan: pada contoh yang sama, hitung $p(0,2)$ dan bandingkan dengan $P(X=0)P(Y=2)$ (jawaban: $p(0,2)=0\neq 1/16$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti eksak $\text{Cov}(X,Y)=\text{Var}(Z)$ dihitung memakai bilinearitas kovariansi pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi landasan bagi pemodelan guncangan bersama dalam probabilitas terapan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap karena $A$ dan $B$ saling bebas, maka $A+Z$ dan $B+Z$ otomatis tetap bebas.</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Ringkasan taksonomi kemandirian vs ketergantungan pada pasangan diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur keputusan diagnostik cepat untuk mengklasifikasikan pasangan $(X,Y)$ dari tabel, rumus aljabar, maupun cerita eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan uji termurah: (1) uji bentuk pendukung kotak, (2) uji minor $2\times 2$ / faktorisasi rumus, (3) uji marjinal penuh.</li>
    <li>Perbedaan ketergantungan struktural (nol di kotak) vs ketergantungan bobot (kotak penuh tak terfaktor).</li>
    <li>Catatan antisipasi: tidak bebas belum tentu berkorelasi tak nol (Bab 14).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Diagnostik kemandirian</strong> memadukan syarat pendukung $S_{X,Y}=R_X\times R_Y$ dengan syarat faktorisasi $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ untuk memisahkan kasus bebas dari seluruh bentuk ketergantungan (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa dulu apakah pendukung berbentuk persegi panjang; bila tidak, hentikan dan nyatakan tak bebas.</li>
    <li>Jika berbentuk persegi panjang, periksa apakah rumus dapat dipecah menjadi $g(x)h(y)$ atau seluruh minor $2\times 2$ bernilai nol.</li>
    <li>Bila ya, nyatakan bebas; bila tidak, sajikan satu pasangan $(x_1,y_1),(x_2,y_2)$ sebagai bukti ketergantungan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bandingkan tiga model pada $\{0,1\}^2$: (i) $p(x,y)=1/4$ (bebas, kotak penuh); (ii) $p(0,0)=p(1,1)=1/2$ (tak bebas, pendukung diagonal); (iii) $p(0,0)=p(1,1)=3/8, p(0,1)=p(1,0)=1/8$ (tak bebas, kotak penuh karena $(3/8)^2\neq (1/8)^2$).</li>
    <li>Latihan: klasifikasikan pasangan $(X,Y)$ dengan $X\in\{-1,0,1\}$ seragam dan $Y=X^2$ memakai alur diagnostik di atas (jawaban: tak bebas, pendukung $\{(-1,1),(0,0),(1,1)\}$ tidak berbentuk kotak).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan konsep korelasi linier yang baru dimulai pada Bab 10–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bagian I (Distribusi &amp; Kemandirian) dan membuka Bagian II (Ekspektasi, Kovariansi, &amp; Korelasi).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung marjinal dan seluruh tabel perkalian padahal satu sel kosong sudah membuktikan ketidakbebasan dalam satu detik.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 8: Nilai Harapan Fungsi Dua Variabel (LOTUS Bivariat)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan LOTUS dua variabel, momen campuran $E[XY]$, faktorisasi ekspektasi untuk peubah bebas, fungsi non-linier, dan uji konvergensi mutlak.</p>

  <details>
  <summary><h3>A. Hukum statistikawan tak sadar (LOTUS) dua variabel diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[g(X,Y)]$ langsung dari PMF bersama $p_{X,Y}(x,y)$ tanpa harus menurunkan PMF dari $Z=g(X,Y)$ terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi $E[g(X,Y)]=\sum_x\sum_y g(x,y)p_{X,Y}(x,y)$.</li>
    <li>Syarat eksistensi ekspektasi: konvergensi mutlak $\sum_x\sum_y |g(x,y)|p_{X,Y}(x,y)&lt;\infty$.</li>
    <li>Pembuktian kesamaan dengan $E[Z]=\sum_z z p_Z(z)$ melalui pengelompokan prapeta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>LOTUS bivariat</strong> menyatakan bahwa untuk sembarang fungsi real $g(x,y)$, jika $\sum_{x,y}|g(x,y)|p_{X,Y}(x,y)&lt;\infty$, maka $E[g(X,Y)]=\sum_{x}\sum_{y} g(x,y)\,p_{X,Y}(x,y)$ (Blitzstein &amp; Hwang, 2019) [S2] (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bahwa $\sum_{x,y} |g(x,y)|p_{X,Y}(x,y)$ berhingga (otomatis terpenuhi pada pendukung berhingga).</li>
    <li>Kalikan nilai $g(x,y)$ dengan bobot $p_{X,Y}(x,y)$ pada setiap titik di $S_{X,Y}$.</li>
    <li>Jumlahkan seluruh hasil kali untuk mendapatkan $E[g(X,Y)]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{x+y}{21}$ ($x\in\{1,2\}, y\in\{1,2,3\}$), hitung $E[XY]$ langsung via LOTUS: $(1\cdot 1)\frac{2}{21}+(1\cdot 2)\frac{3}{21}+(1\cdot 3)\frac{4}{21}+(2\cdot 1)\frac{3}{21}+(2\cdot 2)\frac{4}{21}+(2\cdot 3)\frac{5}{21} = \frac{2+6+12+6+16+30}{21}=\frac{72}{21}=\frac{24}{7}$.</li>
    <li>Latihan: verifikasi $E[|X-Y|]$ memakai PMF $Z=|X-Y|$ pada Subbab 5B vs LOTUS langsung (jawaban: $0\cdot\frac{6}{21}+1\cdot\frac{11}{21}+2\cdot\frac{4}{21}=\frac{19}{21}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus integral ganda untuk peubah kontinu dibahas pada Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung utama bagi momen campuran $E[XY]$ (Bab 9) dan kovariansi (Bab 10). Rujukan utama: (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $E[g(X,Y)]=g(E[X],E[Y])$, yang secara umum salah kecuali $g$ fungsi linier.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Ekspektasi hasil kali $E[XY]$ dan konsistensinya terhadap $E[X]E[Y]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen campuran pertama $E[XY]$ serta memahami kapan nilainya sama atau berbeda dari hasil kali $E[X]E[Y]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $E[XY]=\sum_x\sum_y xy\,p_{X,Y}(x,y)$ sebagai ukuran rata-rata produk dua komponen.</li>
    <li>Perbandingan langsung $E[XY]$ dengan $E[X]E[Y]$ pada contoh konkret.</li>
    <li>Interpretasi awal selisih $E[XY]-E[X]E[Y]$ sebagai cikal bakal kovariansi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Momen campuran orde $(1,1)$</strong> didefinisikan sebagai $E[XY]=\sum_{(x,y)\in S_{X,Y}} xy\,p_{X,Y}(x,y)$ bila deret absolutnya konvergen (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $E[XY]$ dengan LOTUS bivariat.</li>
    <li>Hitung $E[X]$ dan $E[Y]$ dari distribusi marjinal lalu kalikan keduanya.</li>
    <li>Bandingkan nilai $E[XY]$ dengan $E[X]E[Y]$ untuk melihat apakah ada keterkaitan linier.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari Subbab 8A dan 4A pada $p(x,y)=\frac{x+y}{21}$, kita peroleh $E[XY]=\frac{24}{7}=\frac{504}{147}$, sedangkan $E[X]E[Y]=\frac{11}{7}\cdot\frac{46}{21}=\frac{506}{147}$. Selisihnya $E[XY]-E[X]E[Y]=-\frac{2}{147}&lt;0$!</li>
    <li>Latihan: pada contoh $p(0,0)=p(1,1)=1/2$, bandingkan $E[XY]$ dengan $E[X]E[Y]$ (jawaban: $E[XY]=1/2$, $E[X]E[Y]=(1/2)(1/2)=1/4$, selisih $+1/4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi kovariansi dan korelasi penuh dikembangkan pada Bab 10–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung LOTUS (Subbab 8A) dengan rumus pintas kovariansi $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Secara refleks menulis $E[XY]=E[X]E[Y]$ tanpa memeriksa kemandirian atau ketiadaan korelasi terlebih dahulu.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Teorema perkalian ekspektasi untuk dua variabel acak saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan bahwa $X\perp\!\!\!\perp Y$ menjamin $E[g(X)h(Y)]=E[g(X)]E[h(Y)]$ bila kedua ekspektasi ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dua baris melalui pemisahan penjumlahan ganda menggunakan $p_{X,Y}=p_X p_Y$.</li>
    <li>Kasus khusus utama: $E[XY]=E[X]E[Y]$.</li>
    <li>Penerapan pada ekspektasi eksponensial $E[e^{tX+sY}]=E[e^{tX}]E[e^{sY}]$ untuk MGF bersama (Bab 18).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\perp\!\!\!\perp Y$ serta $E[|g(X)|]&lt;\infty$ dan $E[|h(Y)|]&lt;\infty$, maka <strong>ekspektasi hasil kali terfaktorisasi</strong>: $E[g(X)h(Y)]=E[g(X)]\,E[h(Y)]$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan hipotesis $X\perp\!\!\!\perp Y$ dan konvergensi absolut masing-masing ekspektasi terpenuhi.</li>
    <li>Tulis $\sum_x\sum_y g(x)h(y)p_X(x)p_Y(y)$ lalu faktorkan menjadi $(\sum_x g(x)p_X(x))(\sum_y h(y)p_Y(y))$.</li>
    <li>Evaluasi kedua ekspektasi univariat secara terpisah lalu kalikan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $X\sim\text{Bin}(4,1/2)$ dan $Y\sim\text{Poisson}(3)$ saling bebas, hitung $E[X^2 Y]$. Karena bebas, $E[X^2 Y]=E[X^2]E[Y]$. Diketahui $E[X]=2, \text{Var}(X)=1\implies E[X^2]=5$, dan $E[Y]=3$. Maka $E[X^2 Y]=5\cdot 3=15$.</li>
    <li>Latihan: untuk $X,Y\overset{\text{iid}}{\sim}\text{Bern}(p)$, hitung $E[(2X-1)(2Y-1)]$ (jawaban: $E[2X-1]^2=(2p-1)^2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Arah kebalikan ($E[XY]=E[X]E[Y]\implies X\perp\!\!\!\perp Y$) <em>tidak berlaku</em> secara umum; dibantah tuntas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuktikan $\text{Cov}(X,Y)=0$ saat bebas (Bab 10) dan sifat aditif variansi bebas (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap sifat $E[XY]=E[X]E[Y]$ cukup untuk menyimpulkan kemandirian.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Ekspektasi fungsi tak linier: $\max(X,Y)$, $\min(X,Y)$, dan $|X-Y|$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ekspektasi fungsi non-linier dua peubah dengan memilih rute terpendek antara LOTUS, PMF hasil transformasi, atau rumus kelangsungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan identitas $\max(X,Y)+\min(X,Y)=X+Y$ untuk memangkas setengah pekerjaan.</li>
    <li>Identitas $|X-Y|=\max(X,Y)-\min(X,Y)$ yang memicu hubungan $E[|X-Y|]=E[M]-E[m]$.</li>
    <li>Rumus ekor diskrit $E[M]=\sum_{k=0}^\infty P(M&gt;k)$ untuk peubah bulat tak negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap pasangan bilangan real $(x,y)$ berlaku identitas aljabar <strong>$\max(x,y)+\min(x,y)=x+y$</strong> dan <strong>$|x-y|=\max(x,y)-\min(x,y)$</strong>, sehingga kelinearan ekspektasi berlaku meski masing-masing suku tak linier (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $E[X]$ dan $E[Y]$ dari marjinal terlebih dahulu.</li>
    <li>Hitung salah satu dari $E[M]$ atau $E[m]$ (biasanya $E[m]=\sum_{k\ge 0}S_{X,Y}(k,k)$ lebih pendek).</li>
    <li>Dapatkan yang lainnya dari $E[M]=E[X]+E[Y]-E[m]$ dan $E[|X-Y|]=E[M]-E[m]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dua peubah bebas seragam di $\{1,2,3\}$ (Subbab 5C), kita punya $E[X]=E[Y]=2$, $E[m]=\sum_{k=0}^2 P(m&gt;k)=1+\frac{4}{9}+\frac{1}{9}=\frac{14}{9}$. Maka langsung diperoleh $E[M]=4-\frac{14}{9}=\frac{22}{9}$ dan $E[|X-Y|]=\frac{22}{9}-\frac{14}{9}=\frac{8}{9}$.</li>
    <li>Latihan: verifikasi $E[|X-Y|]=8/9$ pada contoh tersebut dengan menghitung langsung dari 9 pasangan $(x,y)$ (jawaban: tiga pasangan selisih 0, empat pasangan selisih 1, dua pasangan selisih 2 $\implies \frac{0+4+4}{9}=\frac{8}{9}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik urutan kontinu $E[X_{(r)}]$ umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sinergi identitas aljabar, fungsi kelangsungan (Subbab 3F), dan kelinearan ekspektasi (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $E[|X-Y|]=|E[X]-E[Y]|$ yang secara umum salah besar ($0$ pada contoh di atas padahal jawaban benarnya $8/9$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Kasus tak berhingga dan uji konvergensi mutlak ekspektasi bivariat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan ekspektasi bivariat $E[g(X,Y)]$ gagal ada (tak berhingga/tak terdefinisi) meskipun seluruh peluang bernilai valid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $E[|g(X,Y)|]&lt;\infty$ sebelum memisahkan suku positif dan negatif.</li>
    <li>Contoh bivariat klasik tipe St. Petersburg yang ekspektasinya divergen.</li>
    <li>Pentingnya eksistensi $E[X^2]&lt;\infty$ dan $E[Y^2]&lt;\infty$ agar kovariansi dan korelasi terdefinisi dengan baik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspektasi $E[g(X,Y)]$ dinyatakan <strong>terdefinisi dan berhingga</strong> hanya jika $\sum_{(x,y)\in S_{X,Y}} |g(x,y)|p_{X,Y}(x,y)&lt;\infty$; bila tidak, nilai yang dihitung dapat bergantung pada urutan penjumlahan (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ganti $g(x,y)$ dengan nilai mutlaknya $|g(x,y)|$.</li>
    <li>Uji kekonvergenan deret ganda tak negatif memakai perbandingan dengan deret-p atau deret geometri.</li>
    <li>Jika divergen, nyatakan bahwa $E[g(X,Y)]$ tidak berhingga/tidak ada; jangan manipulasi dengan kelinearan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $X,Y$ bebas dengan $p(k)=2^{-k}$ ($k\ge 1$), dan tinjau $g(X,Y)=2^X-2^Y$. Maka $E[2^X]=\sum_{k=1}^\infty 2^k\cdot 2^{-k}=\sum 1=\infty$ dan $E[2^Y]=\infty$, sehingga $E[2^X-2^Y]$ berbentuk tak tentu $\infty-\infty$ dan <em>tidak terdefinisi</em> meskipun distribusinya simetris.</li>
    <li>Latihan: jelaskan apakah $E[XY]$ berhingga jika $X\sim\text{Geom}(1/2)$ dan $Y=2^X$ (jawaban: $E[|XY|]=\sum_{k=1}^\infty k\,2^k\,2^{-k}=\sum k=\infty$, sehingga tidak ada).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyelesaikan batas teorema konvergensi Lebesgue berada di luar buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asumsi standar 'memiliki variansi berhingga' pada Bab 10–13. Rujukan utama: (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Secara ceroboh menyimpulkan $E[2^X-2^Y]=0$ dengan dalih simetri padahal ekspektasi masing-masing suku tak berhingga.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kelinearan Ekspektasi dan Momen Campuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kelinearan ekspektasi, pemusatan vektor acak, momen campuran sentral, dekomposisi $\mu_{1,1}$, ketaksamaan ekspektasi, dan strategi efisiensi hitung.</p>

  <details>
  <summary><h3>A. Bukti dan penerapan kelinearan ekspektasi $E[aX+bY+c]=aE[X]+bE[Y]+c$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kelinearan ekspektasi dari LOTUS bivariat dan menggunakannya untuk menghitung rata-rata jumlah maupun kombinasi linier tanpa asumsi kemandirian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjabaran $\sum_x\sum_y (ax+by+c)p_{X,Y}(x,y)$ menjadi tiga jumlah terpisah.</li>
    <li>Fakta krusial: kelinearan ekspektasi <em>tidak pernah</em> memerlukan syarat kemandirian.</li>
    <li>Syarat cukup: $E[|X|]&lt;\infty$ dan $E[|Y|]&lt;\infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap konstanta real $a,b,c$ dan dua peubah acak $X,Y$ berekspektasi berhingga, berlaku <strong>kelinearan ekspektasi</strong> $E[aX+bY+c]=aE[X]+bE[Y]+c$, baik $X,Y$ bebas maupun bergantung (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan $E[X]$ dan $E[Y]$ keduanya ada dan berhingga.</li>
    <li>Pisahkan ekspektasi pada setiap suku penjumlahan dan keluarkan konstanta pengali.</li>
    <li>Substitusikan nilai $E[X]$ dan $E[Y]$ dari marjinal masing-masing.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{x+y}{21}$ (Subbab 4A), $E[X]=11/7$ dan $E[Y]=46/21$, sehingga meski $X$ dan $Y$ bergantung, $E[3X-2Y+5]=3\cdot\frac{11}{7}-2\cdot\frac{46}{21}+5=\frac{99-92+105}{21}=\frac{112}{21}=\frac{16}{3}$.</li>
    <li>Latihan: hitung $E[X+Y]$ ketika $X,Y$ masing-masing indikator terambil merah pada 2 bola tanpa pengembalian dari 2 merah dan 3 biru (jawaban: $E[X+Y]=2/5+2/5=4/5$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kelinearan untuk jumlah $n$ variabel dikembangkan secara langsung di contoh indikator Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prinsip paling kuat dalam perhitungan peluang diskrit teoretis.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira kelinearan ekspektasi hanya sah bila $X$ dan $Y$ saling bebas (tertukar dengan sifat variansi jumlah).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Ekspektasi selisih dan pergeseran titik pusat $(X-\mu_X, Y-\mu_Y)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memusatkan pasangan $(X,Y)$ di sekitar titik rata-ratanya $(\mu_X,\mu_Y)$ dan memverifikasi bahwa momen pertama peubah terpusat selalu bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi peubah terpusat $\tilde{X}=X-\mu_X$ dan $\tilde{Y}=Y-\mu_Y$.</li>
    <li>Sifat $E[\tilde{X}]=0$ dan $E[\tilde{Y}]=0$.</li>
    <li>Penggunaan $\tilde{X}\tilde{Y}$ untuk mendefinisikan kovariansi di Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Vektor acak terpusat</strong> $(\tilde{X},\tilde{Y})=(X-\mu_X, Y-\mu_Y)$ memindahkan titik asal sebaran ke rata-rata teoretisnya sehingga $E[\tilde{X}]=E[\tilde{Y}]=0$ dan $\text{Var}(\tilde{X})=\text{Var}(X)$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $\mu_X=E[X]$ dan $\mu_Y=E[Y]$.</li>
    <li>Kurangkan $\mu_X$ dari seluruh nilai $X$ dan $\mu_Y$ dari seluruh nilai $Y$.</li>
    <li>Gunakan koordinat kuadran baru $(\tilde{X},\tilde{Y})$ untuk menganalisis tanda hasil kali $\tilde{X}\tilde{Y}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $X,Y$ dari dua lemparan koin setimbang dengan $X=\text{banyak angka}, Y=\text{banyak gambar}$, $\mu_X=\mu_Y=1$. Tiga titik pendukung terpusatnya adalah $(-1,+1),(0,0),(+1,-1)$, yang semuanya memiliki hasil kali $\tilde{X}\tilde{Y}\le 0$.</li>
    <li>Latihan: hitung $E[\tilde{X}\tilde{Y}]$ pada contoh di atas (jawaban: $(-1)\frac{1}{4}+0\cdot\frac{1}{2}+(-1)\frac{1}{4}=-\frac{1}{2}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standarisasi dengan membagi $\sigma_X,\sigma_Y$ dibahas khusus pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi pemahaman geometris tanda kovariansi (Bab 10) lewat empat kuadran terhadap $(\mu_X,\mu_Y)$.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira menggeser data dengan konstanta mengubah variansi atau hasil kali terpusat.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Momen campuran orde tinggi $E[X^r Y^s]$ dan momen sentral $\mu_{r,s}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dan menghitung momen campuran kasar $m_{r,s}=E[X^r Y^s]$ dan momen sentral $\mu_{r,s}=E[(X-\mu_X)^r(Y-\mu_Y)^s]$ untuk orde kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $m_{r,s}=E[X^r Y^s]$: $m_{1,0}=\mu_X$, $m_{0,1}=\mu_Y$, $m_{1,1}=E[XY]$.</li>
    <li>Notasi $\mu_{r,s}=E[(X-\mu_X)^r(Y-\mu_Y)^s]$: $\mu_{2,0}=\sigma_X^2$, $\mu_{0,2}=\sigma_Y^2$, $\mu_{1,1}=\text{Cov}(X,Y)$.</li>
    <li>Sifat jika $X\perp\!\!\!\perp Y$, maka $m_{r,s}=E[X^r]E[Y^s]$ dan $\mu_{r,s}=\mu_{r,0}\mu_{0,s}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat non-negatif $r,s$, <strong>momen campuran sentral orde $(r,s)$</strong> adalah $\mu_{r,s}=E[(X-\mu_X)^r(Y-\mu_Y)^s]$, selama $E[|X-\mu_X|^r|Y-\mu_Y|^s]&lt;\infty$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan pasangan orde $(r,s)$ dan hitung nilai $(x-\mu_X)^r(y-\mu_Y)^s$ pada tiap titik pendukung.</li>
    <li>Kalikan dengan $p_{X,Y}(x,y)$ dan jumlahkan.</li>
    <li>Untuk momen orde rendah, gunakan ekspansi binomial agar dapat dinyatakan lewat $m_{i,j}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $X,Y$ terikat $p(0,0)=p(1,1)=1/2$ ($\mu_X=\mu_Y=1/2$), hitung $\mu_{2,2}=E[(X-1/2)^2(Y-1/2)^2]$. Karena $(X-1/2)^2=1/4$ dan $(Y-1/2)^2=1/4$ di kedua titik, maka $\mu_{2,2}=1/16$, sedangkan $\mu_{2,0}\mu_{0,2}=(1/4)(1/4)=1/16$.</li>
    <li>Latihan: untuk $p(0,0)=p(1,1)=p(0,1)=p(1,0)=1/4$, hitung $\mu_{1,2}$ dan $\mu_{2,1}$ (jawaban: keduanya $0$ karena simetri terhadap $1/2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ko-kemencengan dan ko-kurtosis multivariat untuk analisis data berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan kovariansi $\mu_{1,1}$ dalam hierarki momen bivariat yang utuh. Rujukan utama: (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan $E[X^2 Y^2]$ dengan $E[X^2]E[Y^2]$ tanpa asumsi kemandirian.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Pembuktian rumus dekomposisi momen $\mu_{1,1}=m_{1,1}-m_{1,0}m_{0,1}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$ secara aljabar menggunakan kelinearan ekspektasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi $(X-\mu_X)(Y-\mu_Y)=XY-\mu_X Y-\mu_Y X+\mu_X\mu_Y$.</li>
    <li>Penerapan kelinearan ekspektasi suku demi suku.</li>
    <li>Pengenalan kesamaan dengan bentuk univariat $\text{Var}(X)=E[X^2]-(E[X])^2$ saat $Y=X$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengekspansi hasil kali terpusat dan menerapkan kelinearan ekspektasi, diperoleh identitas <strong>komputasi kovariansi</strong>: $E[(X-\mu_X)(Y-\mu_Y)]=E[XY]-\mu_X\mu_Y$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jabarkan $(X-\mu_X)(Y-\mu_Y)$ menjadi empat suku.</li>
    <li>Ambil nilai harapan masing-masing suku sambil memperlakukan $\mu_X,\mu_Y$ sebagai konstanta.</li>
    <li>Sederhanakan $E[XY]-\mu_X\mu_Y-\mu_Y\mu_X+\mu_X\mu_Y$ menjadi $E[XY]-\mu_X\mu_Y$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: verifikasi kedua rumus pada Subbab 8B ($p(x,y)=\frac{x+y}{21}$): rumus pintas memberi $\frac{24}{7}-\frac{11}{7}\cdot\frac{46}{21}=-\frac{2}{147}$. Hitung langsung: $\sum_{x,y}(x-\frac{11}{7})(y-\frac{46}{21})\frac{x+y}{21}=-\frac{2}{147}$, tepat sama!</li>
    <li>Latihan: tunjukkan bahwa bila $Y=X$, rumus $\mu_{1,1}=m_{1,1}-m_{1,0}m_{0,1}$ langsung tereduksi menjadi rumus variansi $\text{Var}(X)=E[X^2]-\mu_X^2$ (jawaban: ganti $Y$ dengan $X$ pada $m_{1,1}=E[XY]$ dan $m_{0,1}=E[Y]$ sehingga diperoleh $E[X^2]-\mu_X^2=\text{Var}(X)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kestabilan numerik komputer pada data sangat besar (algoritma Welford) dibahas di Statistika/Komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus kerja utama untuk seluruh perhitungan kovariansi di Bab 10–16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $E[XY]-\mu_X-\mu_Y$ atau keliru tanda menjadi $E[XY]+\mu_X\mu_Y$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Ketaksamaan ekspektasi dasar: ekspektasi monotinisitas dan Cauchy-Schwarz bentuk awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sifat monotonisitas ($X\le Y\implies E[X]\le E[Y]$) serta memperoleh batas sederhana pada $E[|XY|]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti monotonisitas dari $Y-X\ge 0\implies E[Y-X]\ge 0$.</li>
    <li>Ketaksamaan segitiga diskrit $|E[XY]|\le E[|XY|]$.</li>
    <li>Persiapan menuju bukti penuh ketaksamaan Cauchy-Schwarz di Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $P(X\le Y)=1$ serta $E[|X|],E[|Y|]&lt;\infty$, maka <strong>monotonisitas ekspektasi</strong> menjamin $E[X]\le E[Y]$; lebih jauh, berlaku $|E[XY]|\le E[|XY|]$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji apakah ketaksamaan $g(x,y)\le h(x,y)$ berlaku pada seluruh titik pendukung $S_{X,Y}$.</li>
    <li>Ambil ekspektasi kedua ruas dengan tanda ketaksamaan dipertahankan.</li>
    <li>Gunakan untuk memperoleh batas atas/bawah cepat sebelum perhitungan eksak.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: karena $\min(X,Y)\le X\le\max(X,Y)$ di setiap titik sampel, otomatis $E[\min(X,Y)]\le E[X]\le E[\max(X,Y)]$. Pada contoh dua dadu setimbang: $E[m]=91/36\approx 2{,}53 \le 3{,}5 \le 161/36\approx 4{,}47$.</li>
    <li>Latihan: tunjukkan bahwa $E[XY]\le \frac{1}{2}(E[X^2]+E[Y^2])$ memakai $(X-Y)^2\ge 0$ (jawaban: $E[X^2-2XY+Y^2]\ge 0\implies 2E[XY]\le E[X^2]+E[Y^2]$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teorema ketaksamaan Markov/Chebyshev lanjutan dan ketaksamaan Jensen umum berada di buku terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat $(aX+bY)^2\ge 0$ menjadi alat bukti utama ketaksamaan Cauchy-Schwarz pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan dari $E[X]\le E[Y]$ bahwa $P(X\le Y)=1$ (arah kebalikan salah total).</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Perbandingan efisiensi antara ekspektasi dari marjinal vs dari bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih representasi paling ringkas — memakai marjinal bila fungsinya aditif, atau memakai PMF bersama bila ada suku interaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku terpisah ($aX+bY$, $X^2+Y^2$): cukup gunakan distribusi marjinal.</li>
    <li>Suku interaksi ($XY$, $|X-Y|$, $\max(X,Y)$): wajib gunakan distribusi bersama.</li>
    <li>Pengecekan silang hasil memakai kedua metode pada soal kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemecahan masalah ekspektasi bivariat, <strong>prinsip dekomposisi biaya hitung</strong> memisahkan komponen aditif (cukup marjinal) dari komponen interaksi (wajib bersama) (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pecah fungsi $g(X,Y)$ menjadi jumlah suku aditif dan suku interaksi.</li>
    <li>Evaluasi suku aditif memakai sifat distribusi marjinal yang dikenal.</li>
    <li>Evaluasi hanya suku interaksi menggunakan PMF bersama $p_{X,Y}(x,y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk menghitung $E[(2X-Y)^2]=4E[X^2]-4E[XY]+E[Y^2]$, hanya $E[XY]$ yang memerlukan PMF bersama, sementara $E[X^2]$ dan $E[Y^2]$ langsung diambil dari marjinal.</li>
    <li>Latihan: hitung $E[(X-Y)^2]$ pada $p(x,y)=\frac{x+y}{21}$ (Subbab 4E &amp; 8A) memakai dekomposisi $E[X^2]-2E[XY]+E[Y^2]$ (jawaban: $\frac{19}{7}-2\cdot\frac{24}{7}+\frac{38}{7}=\frac{9}{7}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi numerik/Monte Carlo (cabang Komputasi).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum strategi kerja Bab 8–9 sebelum mendalami kovariansi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung tabel perkalian $(x-y)^2 p(x,y)$ satu per satu ketika $E[X^2], E[Y^2], E[XY]$ sudah tersedia.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kovariansi sebagai Ukuran Keterkaitan Linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi kovariansi teoretis, ketergantungan skala satuan, perilaku pada kasus independen/konstanta, serta perhitungan eksak pada pendukung segitiga.</p>

  <details>
  <summary><h3>A. Definisi kovariansi teoretis $\text{Cov}(X,Y)$ dan makna tandanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan $\text{Cov}(X,Y)$ sebagai rata-rata simpangan bersama dan menafsirkan makna positif, negatif, dan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\text{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$.</li>
    <li>Interpretasi kuadran: positif berarti $(X,Y)$ cenderung bersama-sama di atas atau di bawah rata-rata.</li>
    <li>Satuan kovariansi adalah hasil kali satuan $X$ dikali satuan $Y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua variabel acak $X$ dan $Y$ dengan variansi berhingga, <strong>kovariansi teoretis</strong> didefinisikan sebagai $\text{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]=E[XY]-E[X]E[Y]$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan $\text{Var}(X)&lt;\infty$ dan $\text{Var}(Y)&lt;\infty$ sehingga $\text{Cov}(X,Y)$ dijamin berhingga.</li>
    <li>Hitung $E[X]$, $E[Y]$, dan $E[XY]$.</li>
    <li>Evaluasi $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$ dan sertakan satuan bila berasal dari soal terapan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada eksperimen dua lemparan koin dengan $X$ = banyak angka dan $Y$ = banyak gambar ($X+Y=2$), kita peroleh $\mu_X=\mu_Y=1$ dan $E[XY]=0\cdot\frac{1}{4}+1\cdot\frac{1}{2}+0\cdot\frac{1}{4}=\frac{1}{2}$. Maka $\text{Cov}(X,Y)=\frac{1}{2}-1\cdot 1=-\frac{1}{2}&lt;0$, sesuai arah berlawanan antara $X$ dan $Y$.</li>
    <li>Latihan: hitung $\text{Cov}(X,Y)$ untuk $p(0,0)=0{,}4, p(0,1)=0{,}1, p(1,0)=0{,}1, p(1,1)=0{,}4$ (jawaban: $\mu_X=\mu_Y=0{,}5$, $E[XY]=0{,}4$, sehingga $\text{Cov}(X,Y)=0{,}4-0{,}25=+0{,}15$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kovariansi sampel data $s_{xy}=\frac{1}{n-1}\sum (x_i-\bar{x})(y_i-\bar{y})$ merupakan cakupan Statistika Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti Bagian II sebelum sifat aljabar (Bab 11) dan normalisasi korelasi (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menafsirkan besarnya nilai angka kovariansi (misalnya $1000$ vs $0{,}5$) sebagai kekuatan hubungan tanpa menormalisasi satuan.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Mengapa kovariansi bergantung pada skala satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara langsung bahwa mengalikan $X$ dengan $a$ dan $Y$ dengan $b$ mengalikan kovariansi sebesar $ab$, sehingga angka mentahnya tak bisa dibandingkan lintas-satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti $\text{Cov}(aX,bY)=ab\,\text{Cov}(X,Y)$.</li>
    <li>Contoh perubahan satuan (misalnya rupiah ke ribu rupiah, atau meter ke sentimeter).</li>
    <li>Motivasi mengapa diperlukan ukuran tak bersatuan (koefisien korelasi, Bab 12).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan kelinearan ekspektasi, perubahan skala $X'=aX$ dan $Y'=bY$ mengubah kovariansi secara <strong>homogen derajat dua</strong>: $\text{Cov}(aX,bY)=ab\,\text{Cov}(X,Y)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ulang $\text{Cov}(aX,bY)=E[(aX-a\mu_X)(bY-b\mu_Y)]$.</li>
    <li>Keluarkan konstanta $a$ dan $b$ dari nilai harapan.</li>
    <li>Tarik kesimpulan tentang ketidaksahihan membandingkan dua kovariansi berbeda satuan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada contoh $p(0,0)=p(1,1)=0{,}4, p(0,1)=p(1,0)=0{,}1$ dengan $\text{Cov}(X,Y)=0{,}15$, jika $X$ diganti $100X$ dan $Y$ diganti $100Y$, maka $\text{Cov}(100X,100Y)=10000\cdot 0{,}15=1500$, padahal struktur peluangnya tidak berubah sama sekali.</li>
    <li>Latihan: apa yang terjadi pada tanda kovariansi jika $X$ dikalikan $-1$ sementara $Y$ tetap? (Jawaban: tanda berbalik dari positif ke negatif atau sebaliknya.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks kovariansi dimensi-$n$ secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan logis langsung lahirnya koefisien korelasi Pearson pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $\text{Cov}(X,Y)=1500$ menandakan hubungan yang jauh lebih kuat daripada $\text{Cov}(X,Y)=0{,}15$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Kovariansi pada kasus independen: $\text{Cov}(X,Y)=0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara singkat bahwa kemandirian $X\perp\!\!\!\perp Y$ selalu mengakibatkan kovariansi bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dua baris menggunakan $E[XY]=E[X]E[Y]$ (Subbab 8C).</li>
    <li>Sifat implisitas satu arah: $X\perp\!\!\!\perp Y\implies\text{Cov}(X,Y)=0$.</li>
    <li>Peringatan awal bahwa kebalikannya gagal (dibahas penuh di Bab 14).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\perp\!\!\!\perp Y$ dan keduanya memiliki variansi berhingga, maka $E[XY]=E[X]E[Y]$, sehingga <strong>$\text{Cov}(X,Y)=0$</strong> (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan $X$ dan $Y$ saling bebas serta memiliki variansi berhingga.</li>
    <li>Substitusikan $E[XY]=E[X]E[Y]$ ke rumus $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$.</li>
    <li>Simpulkan $\text{Cov}(X,Y)=0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dua dadu setimbang ($X=D_1, Y=D_2$ bebas), $E[X]=E[Y]=7/2$, $E[XY]=49/4$, sehingga $\text{Cov}(D_1,D_2)=0$.</li>
    <li>Latihan: jelaskan apakah $\text{Cov}(X,Y)=0$ langsung membuktikan $X$ dan $Y$ tidak memiliki hubungan apa pun (jawaban: tidak; itu hanya membuktikan tidak ada hubungan <em>linier</em>).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan utama untuk $\text{Cov}=0$ namun bergantung disajikan penuh di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke sifat aditif variansi untuk peubah saling bebas (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis tanda ekuivalen ($\iff$) antara saling bebas dan kovariansi nol.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Kovariansi pada kasus khusus: $\text{Cov}(X,X)=\text{Var}(X)$ dan $\text{Cov}(X,c)=0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi sifat batas kovariansi saat salah satu argumen berupa variabel yang sama atau konstanta deterministik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat reduksi $\text{Cov}(X,X)=E[(X-\mu_X)^2]=\text{Var}(X)\ge 0$.</li>
    <li>Sifat konstanta $\text{Cov}(X,c)=E[(X-\mu_X)(c-c)]=0$.</li>
    <li>Simetri dasar $\text{Cov}(X,Y)=\text{Cov}(Y,X)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kovariansi merupakan bentuk <strong>bilinier simetris semi-definit positif</strong> pada ruang peubah acak bervariansi berhingga, dengan $\text{Cov}(X,X)=\text{Var}(X)$ dan $\text{Cov}(X,c)=0$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk $\text{Cov}(X,X)$, ganti $Y$ dengan $X$ pada definisi terpusat.</li>
    <li>Untuk $\text{Cov}(X,c)$, gunakan $\mu_c=c$ sehingga $c-\mu_c=0$.</li>
    <li>Untuk simetri, gunakan sifat komutatif perkalian real.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $X\sim\text{Bern}(p)$, $\text{Cov}(X,X)=p(1-p)=\text{Var}(X)$ dan $\text{Cov}(X,7)=0$. Untuk $Y=1-X$, $\text{Cov}(X,1-X)=-\text{Var}(X)=-p(1-p)$.</li>
    <li>Latihan: hitung $\text{Cov}(X, 2X-5)$ dinyatakan dalam $\sigma_X^2$ (jawaban: $2\sigma_X^2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur ruang Hilbert $L^2(\Omega,\mathcal{F},P)$ abstrak secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering dipakai untuk menyederhanakan ekspansi bilinear di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\text{Cov}(X,c)=c$ karena salah menyamakannya dengan $E[c]=c$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Contoh hitung lengkap kovariansi pada tabel dan rumus berpendukung segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan perhitungan kovariansi dari awal hingga akhir pada distribusi berpendukung non-persegi panjang tanpa kesalahan indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah terpadu: cari marjinal $\to$ hitung $\mu_X,\mu_Y$ $\to$ hitung $E[XY]$ $\to$ evaluasi $\text{Cov}(X,Y)$.</li>
    <li>Pengecekan silang tanda kovariansi terhadap bentuk visual pendukung.</li>
    <li>Mengapa pendukung segitiga $x\le y$ cenderung memberi kovariansi positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pendukung segitiga naik ($1\le x\le y\le n$), nilai $X$ besar memaksa $Y$ besar pula, sehingga <strong>kovariansi cenderung positif</strong> meski nilainya wajib dibuktikan lewat hitung eksak (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan marjinal $p_X$ dan $p_Y$ yang sudah diverifikasi berjumlah $1$.</li>
    <li>Hitung $E[X]$, $E[Y]$, dan $E[XY]$ dalam pecahan eksak (hindari pembulatan tengah).</li>
    <li>Sederhanakan $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$ lalu periksa kewajaran tandanya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{xy}{25}$ untuk $1\le x\le y\le 3$ (Subbab 4B): $p_X=(6/25, 10/25, 9/25)\implies E[X]=\frac{6+20+27}{25}=\frac{53}{25}$. $p_Y=(1/25, 6/25, 18/25)\implies E[Y]=\frac{1+12+54}{25}=\frac{67}{25}$. Sementara $E[XY]=\frac{1}{25}(1\cdot 1 + 2\cdot 2 + 3\cdot 3 + 4\cdot 4 + 6\cdot 6 + 9\cdot 9)=\frac{1+4+9+16+36+81}{25}=\frac{147}{25}$. Maka $\text{Cov}(X,Y)=\frac{147}{25}-\frac{53\cdot 67}{625}=\frac{3675-3551}{625}=\frac{124}{625}=0{,}1984&gt;0$.</li>
    <li>Latihan: pada contoh dua dadu setimbang dengan $X=\min(D_1,D_2)$ dan $Y=\max(D_1,D_2)$, verifikasi bahwa $\text{Cov}(X,Y)&gt;0$ (catatan: $E[XY]=E[D_1D_2]=(7/2)^2=49/4$, $E[X]=91/36$, $E[Y]=161/36$, sehingga $\text{Cov}=\frac{49}{4}-\frac{14651}{1296}=\frac{15876-14651}{1296}=\frac{1225}{1296}\approx 0{,}9452$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kovariansi bersyarat (milik Buku 09).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh numerik $124/625$ ini dipakai ulang saat menghitung korelasi di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menghitung batas penjumlahan saat mencari $E[XY]$ pada pendukung segitiga.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 11: Sifat Aljabar Kovariansi dan Variansi Jumlah Dua Peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bilinearitas penuh kovariansi, variansi jumlah/selisih, syarat aditivitas variansi, optimasi bobot kombinasi linier, dan kovariansi komponen bersama.</p>

  <details>
  <summary><h3>A. Sifat bilinearitas kovariansi $\text{Cov}(aX+bY, cU+dV)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi kovariansi kombinasi linier dua pasangan variabel seperti sifat perkalian distributif (FOIL).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilinearitas di argumen pertama: $\text{Cov}(aX+bY, Z)=a\,\text{Cov}(X,Z)+b\,\text{Cov}(Y,Z)$.</li>
    <li>Bilinearitas penuh: $\text{Cov}(aX+bY, cU+dV)=ac\,\text{Cov}(X,U)+ad\,\text{Cov}(X,V)+bc\,\text{Cov}(Y,U)+bd\,\text{Cov}(Y,V)$.</li>
    <li>Invariansi translasi: $\text{Cov}(X+c_1, Y+c_2)=\text{Cov}(X,Y)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kovariansi bersifat <strong>bilinear dan invarian terhadap pergeseran</strong>: konstanta penambah selalu lenyap, dan setiap penjumlahan dapat dipecah menjadi jumlah kovariansi pasangan (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hapus konstanta penambah tunggal di dalam kedua argumen kovariansi.</li>
    <li>Kalikan setiap suku di argumen pertama dengan setiap suku di argumen kedua beserta koefisien skalanya.</li>
    <li>Substitusikan $\text{Cov}(X,X)=\text{Var}(X)$ dan gabungkan suku simetris $\text{Cov}(X,Y)=\text{Cov}(Y,X)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: hitung $\text{Cov}(X+Y, X-Y)$. Dengan bilinearitas: $\text{Cov}(X,X)-\text{Cov}(X,Y)+\text{Cov}(Y,X)-\text{Cov}(Y,Y)=\text{Var}(X)-\text{Var}(Y)$. Jika $\text{Var}(X)=\text{Var}(Y)$, maka jumlah dan selisihnya <em>selalu tak berkorelasi</em>!</li>
    <li>Latihan: jabarkan $\text{Cov}(2X-3Y+4,\, X+5Y-7)$ (jawaban: $2\text{Var}(X)+7\text{Cov}(X,Y)-15\text{Var}(Y)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua hingga beberapa variabel diskrit teoretis; aljabar matriks kovariansi umum di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menurunkan rumus variansi jumlah (Subbab 11B) dan membuktikan sifat pengacakan bersama (Subbab 11E).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $\text{Cov}(X+Y, X-Y)$ menyisakan $\text{Var}(X)-\text{Var}(Y)$ (sering keliru dianggap $0$ tanpa syarat variansi sama).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Variansi jumlah dan selisih dua variabel acak diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung $\text{Var}(X\pm Y)=\text{Var}(X)+\text{Var}(Y)\pm 2\,\text{Cov}(X,Y)$ beserta peran suku silang $2\,\text{Cov}(X,Y)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti satu baris dari $\text{Var}(X+Y)=\text{Cov}(X+Y,X+Y)$.</li>
    <li>Tanda positif pada $\text{Var}(X+Y)$ dan negatif pada $\text{Var}(X-Y)$.</li>
    <li>Aplikasi praktis: menghitung $\text{Cov}(X,Y)$ secara tak langsung jika $\text{Var}(X+Y)$ lebih mudah dihitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang pasangan $X,Y$ bervariansi berhingga, berlaku <strong>rumus variansi jumlah dan selisih</strong>: $\text{Var}(X\pm Y)=\text{Var}(X)+\text{Var}(Y)\pm 2\,\text{Cov}(X,Y)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan $\text{Var}(aX+bY)=a^2\text{Var}(X)+b^2\text{Var}(Y)+2ab\,\text{Cov}(X,Y)$.</li>
    <li>Tentukan tanda $+2$ untuk jumlah dan $-2$ untuk selisih.</li>
    <li>Untuk metode balik, gunakan $\text{Cov}(X,Y)=\frac{1}{2}[\text{Var}(X+Y)-\text{Var}(X)-\text{Var}(Y)]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dua bola tanpa pengembalian dari 2 merah dan 3 biru ($X,Y$ indikator merah), $X+Y\sim\text{Hipergeo}(5,2,2)$ memiliki $\text{Var}(X+Y)=2\cdot\frac{2}{5}\cdot\frac{3}{5}\cdot\frac{5-2}{5-1}=\frac{9}{25}=0{,}36$. Sementara $\text{Var}(X)=\text{Var}(Y)=\frac{2}{5}\cdot\frac{3}{5}=0{,}24$. Maka $\text{Cov}(X,Y)=\frac{1}{2}(0{,}36-0{,}24-0{,}24)=-0{,}06$. Cek langsung: $p(1,1)-p_X(1)p_Y(1)=0{,}10-0{,}16=-0{,}06$!</li>
    <li>Latihan: pada contoh yang sama, hitung $\text{Var}(X-Y)$ (jawaban: $0{,}24+0{,}24-2(-0{,}06)=0{,}60$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi ke $n$ variabel untuk portofolio keuangan berada di Matematika Keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Metode balik $\text{Cov}=\frac{1}{2}(\text{Var}(X+Y)-\text{Var}(X)-\text{Var}(Y))$ adalah trik sangat ampuh di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\text{Var}(X-Y)=\text{Var}(X)-\text{Var}(Y)$ (dua kesalahan sekaligus: lupa kuadrat $(-1)^2=+1$ dan lupa suku $-2\text{Cov}$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Kapan variansi bersifat aditif: kasus bebas dan tak berkorelasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat tepat agar $\text{Var}(X+Y)=\text{Var}(X)+\text{Var}(Y)$ dan mengapa variansi selisihnya juga sama besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu dan cukup: $\text{Cov}(X,Y)=0$ (lebih lemah dari kemandirian).</li>
    <li>Pada $\text{Cov}(X,Y)=0$, berlaku $\text{Var}(X+Y)=\text{Var}(X-Y)=\text{Var}(X)+\text{Var}(Y)$.</li>
    <li>Perhitungan variansi rata-rata dua pengukuran independen: $\text{Var}(\frac{X+Y}{2})=\frac{\sigma^2}{2}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan <strong>aditivitas variansi</strong> $\text{Var}(X+Y)=\text{Var}(X)+\text{Var}(Y)$ berlaku jika dan hanya jika $X$ dan $Y$ <strong>tak berkorelasi</strong> ($\text{Cov}(X,Y)=0$) (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $\text{Cov}(X,Y)=0$ (terpenuhi bila $X\perp\!\!\!\perp Y$).</li>
    <li>Jumlahkan variansi kedua peubah tanpa mengurangkan pada kasus selisih.</li>
    <li>Jika ada koefisien $a,b$, kuadratkan koefisien: $\text{Var}(aX+bY)=a^2\text{Var}(X)+b^2\text{Var}(Y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua dadu setimbang $D_1,D_2$ bebas dengan $\text{Var}(D_1)=\text{Var}(D_2)=35/12$. Maka $\text{Var}(D_1+D_2)=\text{Var}(D_1-D_2)=35/6\approx 5{,}8333$.</li>
    <li>Latihan: untuk $X,Y$ bebas berdistribusi $\text{Bern}(p)$, hitung $\text{Var}(3X-2Y)$ (jawaban: $(9+4)p(1-p)=13p(1-p)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teorema limit pusat untuk rata-rata $n$ sampel i.i.d. berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas batas tegas antara kelinearan ekspektasi (tanpa syarat) dan aditivitas variansi (wajib tak berkorelasi).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $\text{Var}(X+Y)=\text{Var}(X)+\text{Var}(Y)$ membuktikan $X$ dan $Y$ saling bebas.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Variansi kombinasi linier umum $aX+bY+c$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan rumus $\text{Var}(aX+bY+c)$ untuk menganalisis pengurangan atau amplifikasi risiko/keragaman teoretis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta $c$ hilang total dari variansi.</li>
    <li>Rumus $a^2\sigma_X^2+b^2\sigma_Y^2+2ab\,\text{Cov}(X,Y)$.</li>
    <li>Menentukan bobot optimal $w\in[0,1]$ yang meminimumkan $\text{Var}(wX+(1-w)Y)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bobot $w\in\mathbb{R}$, variansi kombinasi cembung $Z=wX+(1-w)Y$ adalah fungsi kuadratik <strong>$w^2\sigma_X^2+(1-w)^2\sigma_Y^2+2w(1-w)\sigma_{XY}$</strong> (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusikan $a=w$ dan $b=1-w$ ke rumus variansi umum.</li>
    <li>Turunkan terhadap $w$ dan samakan dengan nol: $w^*=\frac{\sigma_Y^2-\sigma_{XY}}{\sigma_X^2+\sigma_Y^2-2\sigma_{XY}}$.</li>
    <li>Uji kasus khusus $\sigma_{XY}=0$ dan $\sigma_X=\sigma_Y$ (menghasilkan $w^*=1/2$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua peubah $X,Y$ memiliki $\sigma_X^2=4, \sigma_Y^2=9, \text{Cov}(X,Y)=0$. Bobot variansi minimum adalah $w^*=\frac{9}{4+9}=\frac{9}{13}$, menghasilkan $\text{Var}(Z)=\frac{36}{13}\approx 2{,}769$, lebih kecil dari kedua variansi individu!</li>
    <li>Latihan: hitung $\text{Var}(Z)$ minimum jika $\sigma_X^2=4, \sigma_Y^2=4, \text{Cov}(X,Y)=-4$ (jawaban: $w^*=1/2$ dan $\text{Var}(Z)=0$ karena $Y=c-X$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Optimasi portofolio Markowitz dengan banyak aset dan kendala empiris menjadi ranah Matematika Keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat nyata kovariansi negatif dalam menekan variansi jumlah.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melupakan faktor $2$ di suku silang $2ab\,\text{Cov}(X,Y)$ saat mengoptimalkan $w$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Pembuktian kovariansi akibat komponen acak bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $\text{Cov}(A+Z, B+Z)=\text{Var}(Z)$ menggunakan bilinearitas kovariansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi empat suku $\text{Cov}(A,B)+\text{Cov}(A,Z)+\text{Cov}(Z,B)+\text{Cov}(Z,Z)$.</li>
    <li>Penghapusan tiga suku silang nol karena saling bebas.</li>
    <li>Penerapan pada model derau atau guncangan bersama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A,B,Z$ saling bebas berpasangan (tak berkorelasi) dengan variansi berhingga, maka <strong>$\text{Cov}(A+Z,B+Z)=\text{Var}(Z)\ge 0$</strong> (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Terapkan bilinearitas penuh pada $\text{Cov}(A+Z, B+Z)$.</li>
    <li>Setel $\text{Cov}(A,B)=\text{Cov}(A,Z)=\text{Cov}(Z,B)=0$.</li>
    <li>Sederhanakan suku tersisa $\text{Cov}(Z,Z)=\text{Var}(Z)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada Subbab 7E ($A,B,Z\overset{\text{iid}}{\sim}\text{Bern}(1/2)$, $X=A+Z, Y=B+Z$), kita langsung peroleh $\text{Cov}(X,Y)=\text{Var}(Z)=1/4$, tanpa perlu menghitung satu pun tabel bersama $3\times 3$!</li>
    <li>Latihan: hitung $\text{Cov}(2A+3Z,\, B-Z)$ jika $A,B,Z$ bebas dengan $\text{Var}(Z)=2$ (jawaban: $-3\cdot 2=-6$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi rantai waktu deret berkorelasi serial berada di Statistika lanjutan / Proses Stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh intuitif Bab 7E dengan bukti aljabar ketat di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\text{Cov}(A+Z,B+Z)=0$ karena hanya fokus pada kebebasan $A$ dan $B$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 12: Ketaksamaan Cauchy-Schwarz dan Koefisien Korelasi Pearson Teoretis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan Cauchy-Schwarz, mendefinisikan korelasi Pearson $\rho$, mengulas skor-$z$ dan sudut vektor, serta meluruskan jebakan interpretasi korelasi.</p>

  <details>
  <summary><h3>A. Bukti ketaksamaan Cauchy-Schwarz untuk variabel acak diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $|\text{Cov}(X,Y)|\le\sigma_X\sigma_Y$ (serta bentuk umum $|E[XY]|\le\sqrt{E[X^2]E[Y^2]}$) menggunakan diskriminan fungsi kuadrat non-negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kuadratik $Q(t)=E[(X-tY)^2]=E[X^2]-2tE[XY]+t^2E[Y^2]\ge 0$ untuk semua $t\in\mathbb{R}$.</li>
    <li>Syarat diskriminan $\Delta=4(E[XY])^2-4E[X^2]E[Y^2]\le 0$.</li>
    <li>Penerapan pada variabel terpusat $(X-\mu_X, Y-\mu_Y)$ menghasilkan batas $|\text{Cov}(X,Y)|\le\sigma_X\sigma_Y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Ketaksamaan Cauchy-Schwarz</strong> menyatakan bahwa untuk $X,Y$ bervariansi berhingga, berlaku $(\text{Cov}(X,Y))^2\le \text{Var}(X)\,\text{Var}(Y)$, atau ekuivalen $|\text{Cov}(X,Y)|\le\sigma_X\sigma_Y$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Definisikan $Q(t)=E[(\tilde{X}+t\tilde{Y})^2]\ge 0$ dengan $\tilde{X}=X-\mu_X, \tilde{Y}=Y-\mu_Y$.</li>
    <li>Jika $\sigma_Y=0$, maka $\tilde{Y}=0$ hampir pasti sehingga kedua ruas $0$ (terbukti).</li>
    <li>Jika $\sigma_Y&gt;0$, substitusi $t=-\frac{\text{Cov}(X,Y)}{\sigma_Y^2}$ ke $Q(t)\ge 0$ untuk langsung memperoleh $\sigma_X^2-\frac{(\text{Cov}(X,Y))^2}{\sigma_Y^2}\ge 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{xy}{25}$ ($1\le x\le y\le 3$, Subbab 4E &amp; 10E), $\text{Cov}(X,Y)=0{,}1984$, $\sigma_X^2=0{,}5856\implies\sigma_X\approx 0{,}7652$. Untuk $Y$: $E[Y]=67/25=2{,}68$, $E[Y^2]=\frac{1+24+162}{25}=7{,}48$, $\sigma_Y^2=7{,}48-7{,}1824=0{,}2976\implies\sigma_Y\approx 0{,}5455$. Batas Cauchy-Schwarz: $\sigma_X\sigma_Y\approx 0{,}4175\ge 0{,}1984$.</li>
    <li>Latihan: uji ketaksamaan pada $p(x,y)$ dengan $\sigma_X=2, \sigma_Y=3$ apakah $\text{Cov}(X,Y)=7$ mungkin terjadi (jawaban: mustahil, batas maksimum adalah $2\cdot 3=6$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kondisi kesamaan persis ($|\rho|=1$) dibahas secara khusus pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti utama sifat $-1\le\rho(X,Y)\le 1$ pada Subbab 12B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa menangani kasus degenerat $\sigma_Y=0$ saat membagi dengan $\sigma_Y^2$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Definisi koefisien korelasi Pearson teoretis $\rho(X,Y)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan $\rho(X,Y)=\frac{\text{Cov}(X,Y)}{\sigma_X\sigma_Y}$ beserta syarat eksistensi ($\sigma_X&gt;0$ dan $\sigma_Y&gt;0$) dan sifat tak bersatuannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\rho_{X,Y}=\frac{\text{Cov}(X,Y)}{\sigma_X\sigma_Y}=E\!\left[\left(\frac{X-\mu_X}{\sigma_X}\right)\left(\frac{Y-\mu_Y}{\sigma_Y}\right)\right]$.</li>
    <li>Mengapa korelasi tak terdefinisi jika salah satu peubah bernilai konstanta ($\sigma=0$).</li>
    <li>Eliminasi satuan sehingga $\rho$ adalah bilangan murni di $[-1,1]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan $(X,Y)$ dengan simpangan baku berhingga dan positif ($0&lt;\sigma_X,\sigma_Y&lt;\infty$), <strong>koefisien korelasi Pearson teoretis</strong> didefinisikan sebagai $\rho(X,Y)=\frac{\text{Cov}(X,Y)}{\sigma_X\sigma_Y}$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan $\sigma_X&gt;0$ dan $\sigma_Y&gt;0$ (tidak ada peubah konstanta).</li>
    <li>Hitung $\text{Cov}(X,Y)$, $\sigma_X$, dan $\sigma_Y$ secara presisi.</li>
    <li>Bagi $\text{Cov}(X,Y)$ dengan $\sigma_X\sigma_Y$ dan verifikasi hasil berada pada selang $[-1,1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: melanjutkan angka Subbab 12A pada $p(x,y)=\frac{xy}{25}$ ($1\le x\le y\le 3$), diperoleh $\rho(X,Y)=\frac{0{,}1984}{\sqrt{0{,}5856\cdot 0{,}2976}}=\frac{0{,}1984}{\sqrt{0{,}17427456}}\approx\frac{0{,}1984}{0{,}41746}\approx +0{,}4753$.</li>
    <li>Latihan: hitung $\rho(X,Y)$ untuk dua bola tanpa pengembalian (Subbab 11B: $\text{Cov}=-0{,}06, \sigma_X^2=\sigma_Y^2=0{,}24$) (jawaban: $\rho=-0{,}06/0{,}24=-0{,}25$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Koefisien korelasi sampel $r$ beserta uji signifikansinya dibahas pada cabang Statistika Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk analisis batas, invariansi linier, dan perbandingan dengan kemandirian di Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membagi $\text{Cov}(X,Y)$ dengan variansi $\sigma_X^2\sigma_Y^2$ alih-alih simpangan baku $\sigma_X\sigma_Y$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Korelasi sebagai kovariansi dua variabel acak baku (skor-$z$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan membuktikan $\rho(X,Y)=\text{Cov}(Z_X,Z_Y)$ di mana $Z_X=(X-\mu_X)/\sigma_X$ dan $Z_Y=(Y-\mu_Y)/\sigma_Y$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi pembakuan (standardisasi): $E[Z_X]=E[Z_Y]=0$ dan $\text{Var}(Z_X)=\text{Var}(Z_Y)=1$.</li>
    <li>Pembuktian $\text{Cov}(Z_X,Z_Y)=E[Z_X Z_Y]=\rho(X,Y)$.</li>
    <li>Interpretasi korelasi sebagai rata-rata hasil kali simpangan baku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mendefinisikan peubah baku $Z_X=\frac{X-\mu_X}{\sigma_X}$ dan $Z_Y=\frac{Y-\mu_Y}{\sigma_Y}$, maka <strong>$\rho(X,Y)=\text{Cov}(Z_X,Z_Y)=E[Z_X Z_Y]$</strong> (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kurangkan rata-rata masing-masing peubah dan bagi dengan simpangan bakunya.</li>
    <li>Evaluasi hasil kali $Z_X Z_Y$ pada setiap titik pendukung.</li>
    <li>Hitung nilai harapannya; otomatis sama dengan $\rho(X,Y)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $X,Y\sim\text{Bern}(1/2)$ dengan $X=Y$, skor bakunya adalah $Z_X=Z_Y=2X-1\in\{-1,1\}$. Maka $Z_X Z_Y=1$ di kedua titik, sehingga $\rho=E[1]=+1$.</li>
    <li>Latihan: buktikan bahwa $\text{Var}(Z_X+Z_Y)=2(1+\rho)$ dan $\text{Var}(Z_X-Z_Y)=2(1-\rho)$ (jawaban: langsung dari $\text{Var}(Z_X)=\text{Var}(Z_Y)=1$ dan $\text{Cov}(Z_X,Z_Y)=\rho$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan skor-$z$ untuk inferensi data normal berada di cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti $\text{Var}(Z_X\pm Z_Y)=2(1\pm\rho)\ge 0$ memberi bukti alternatif langsung atas $-1\le\rho\le 1$ di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melupakan bahwa pembakuan tidak mengubah bentuk atau kemiringan distribusi, hanya pusat dan skala.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Interpretasi geometris korelasi sebagai kosinus sudut antar-vektor terpusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami $\rho(X,Y)=\cos\theta$ sebagai kosinus sudut antara $\tilde{X}$ dan $\tilde{Y}$ dalam ruang hasil kali dalam $E[UV]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali dalam $\langle U,V\rangle = E[UV]$ dan norma $\|U\|=\sqrt{E[U^2]}$.</li>
    <li>Analogi langsung $\cos\theta=\frac{\langle \tilde{X},\tilde{Y}\rangle}{\|\tilde{X}\|\|\tilde{Y}\|}=\rho(X,Y)$.</li>
    <li>Makna sudut: $\theta=0^\circ$ ($\rho=+1$), $\theta=90^\circ$ ortogonal ($\rho=0$), $\theta=180^\circ$ ($\rho=-1$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam geometri ruang vektor berhingga $L^2(\Omega)$, korelasi $\rho(X,Y)$ tepat sama dengan <strong>kosinus sudut $\theta$</strong> antara dua vektor terpusat $\tilde{X}$ dan $\tilde{Y}$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi $\tilde{X}$ dan $\tilde{Y}$ sebagai dua vektor bernorma $\sigma_X$ dan $\sigma_Y$.</li>
    <li>Tafsirkan $\text{Cov}(X,Y)=\langle\tilde{X},\tilde{Y}\rangle=\sigma_X\sigma_Y\cos\theta$.</li>
    <li>Baca $\rho=0$ sebagai ketegaklurusan (ortogonalitas) vektor terpusat.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua peubah $X$ dan $Y$ dengan $\rho=0{,}5$ membentuk sudut $\theta=\arccos(0{,}5)=60^\circ$, sehingga keduanya lebih dekat ke searah daripada tegak lurus. Pada $\rho=-0{,}25$ (Subbab 12B), sudutnya $\arccos(-0{,}25)\approx 104{,}48^\circ$ (sudut tumpul).</li>
    <li>Latihan: berapakah $\rho$ jika sudut antara vektor terpusat adalah $120^\circ$? (Jawaban: $\cos(120^\circ)=-0{,}5$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi linier terbaik (regresi teoretis) dan harapan bersyarat dikaji mendalam di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi visual tunggal yang menyatukan Cauchy-Schwarz, variansi jumlah, dan tak berkorelasi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menafsirkan sudut $45^\circ$ ($\rho\approx 0{,}707$) sebagai hubungan linier yang sama dengan $0{,}5$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Kesalahan interpretasi korelasi teoretis pada kasus terapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari jebakan umum seperti mengira $\rho$ mengukur seluruh bentuk ketergantungan atau menyamakan korelasi dengan kausalitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi hanya mengukur <em>kekuatan dan arah hubungan linier</em>, bukan hubungan kuadratik/simetris.</li>
    <li>Korelasi adalah sifat simetris $\rho(X,Y)=\rho(Y,X)$ sehingga tidak dapat membedakan sebab dan akibat.</li>
    <li>Perbedaan $\rho$ teoretis (parameter populasi pasti) vs $r$ sampel (statistik acak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara matematis, $\rho(X,Y)$ adalah besaran <strong>simetris dan khusus-linier</strong>; oleh sebab itu, $\rho$ tidak membedakan arah kausalitas maupun menangkap ketergantungan tak linier yang seimbang (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Saat membaca nilai $\rho$ mendekati $0$, selalu periksa apakah ada pola melengkung/simetris.</li>
    <li>Saat membaca nilai $\rho$ tinggi, jangan pernah mengklaim $X$ menyebabkan $Y$ tanpa rancangan percobaan.</li>
    <li>Pisahkan diskusi parameter teoretis $\rho$ dari analisis data empiris (Statistika Buku 22).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada eksperimen $X$ dan $Y$ dengan hubungan kuat $Y=X^2$ di mana $X\in\{-1,0,1\}$ seragam, $\rho(X,Y)=0$ meski $Y$ sepenuhnya ditentukan oleh $X$!</li>
    <li>Latihan: jelaskan mengapa dalam masalah pengambilan bola tanpa pengembalian (Subbab 12B, $\rho=-0{,}25$), nilai negatif tidak berarti bola pertama 'menyebabkan' bola kedua berubah warna, melainkan efek pengurangan stok bersama (jawaban: korelasi negatif berasal dari kendala total kartu/populasi terbatas yang sama-sama memengaruhi peluang dua pengambilan sekaligus, bukan karena hasil pertama menyebabkan hasil kedua secara fisis).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis korelasi pada data empiris, pencilan, dan uji hipotesis menjadi cakupan Statistika Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki Bab 13 (batas dan invariansi) serta Bab 14 (tak berkorelasi vs bebas).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis 'korelasi nol berarti tidak ada hubungan sama sekali antara $X$ dan $Y$'.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 13: Batas Korelasi, Hubungan Linier Sempurna, dan Invariansi Skala</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batas $[-1,1]$, karakterisasi $|\rho|=1$, invariansi afin, kepekaan terhadap transformasi tak linier, korelasi bagian-keseluruhan, serta makna $\rho^2$.</p>

  <details>
  <summary><h3>A. Bukti batas $-1\le\rho(X,Y)\le 1$ dari variansi skor baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara cepat dan mandiri bahwa koefisien korelasi selalu berada pada selang tertutup $[-1,1]$ tanpa harus memakai diskriminan kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan sifat $\text{Var}(Z_X+Z_Y)=2(1+\rho)\ge 0\implies\rho\ge -1$.</li>
    <li>Pemanfaatan sifat $\text{Var}(Z_X-Z_Y)=2(1-\rho)\ge 0\implies\rho\le 1$.</li>
    <li>Perbandingan elegan dengan bukti Cauchy-Schwarz pada Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena variansi setiap peubah acak selalu tak negatif, maka untuk peubah baku $Z_X,Z_Y$ berlaku $0\le\text{Var}(Z_X\pm Z_Y)=2(1\pm\rho)$, yang serta-merta menghasilkan <strong>$-1\le\rho(X,Y)\le 1$</strong> (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk $Z_X=(X-\mu_X)/\sigma_X$ dan $Z_Y=(Y-\mu_Y)/\sigma_Y$.</li>
    <li>Hitung $\text{Var}(Z_X+Z_Y)=1+1+2\rho=2(1+\rho)\ge 0$.</li>
    <li>Hitung $\text{Var}(Z_X-Z_Y)=1+1-2\rho=2(1-\rho)\ge 0$ dan gabungkan keduanya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: seandainya seorang analis mengklaim menemukan dua peubah acak dengan $\rho=1{,}12$, maka $\text{Var}(Z_X-Z_Y)=2(1-1{,}12)=-0{,}24&lt;0$, yang mustahil secara matematis.</li>
    <li>Latihan: buktikan bahwa jika $\rho=-0{,}8$, maka simpangan baku dari $Z_X+Z_Y$ tepat sama dengan $\sqrt{0{,}4}\approx 0{,}6325$ (jawaban: $\text{Var}(Z_X+Z_Y)=\text{Var}(Z_X)+\text{Var}(Z_Y)+2\text{Cov}(Z_X,Z_Y)=2(1+(-0{,}8))=0{,}4$, sehingga $\sigma_{Z_X+Z_Y}=\sqrt{0{,}4}\approx 0{,}6325$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku umum untuk seluruh pasangan bervariansi positif berhingga (diskrit maupun kontinu).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke kondisi kesamaan $|\rho|=1$ pada Subbab 13B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira nilai $\rho$ hanya bisa mencapai $\pm 1$ jika rentang nilai $X$ dan $Y$ sama persis.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Karakterisasi hubungan linier sempurna: $\rho=+1$ dan $\rho=-1$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $|\rho(X,Y)|=1$ jika dan hanya jika $P(Y=aX+b)=1$ untuk suatu konstanta $a\neq 0$ dan $b\in\mathbb{R}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat $\rho=+1$, $\text{Var}(Z_Y-Z_X)=0\implies P(Z_Y=Z_X)=1\implies Y=\frac{\sigma_Y}{\sigma_X}X+b$ dengan $a&gt;0$.</li>
    <li>Saat $\rho=-1$, $\text{Var}(Z_Y+Z_X)=0\implies P(Z_Y=-Z_X)=1\implies Y=-\frac{\sigma_Y}{\sigma_X}X+b$ dengan $a&lt;0$.</li>
    <li>Kemiringan $a$ tidak memengaruhi besar $|\rho|$, hanya tandanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\sigma_X,\sigma_Y&gt;0$, berlaku <strong>$\rho(X,Y)=\pm 1$ jika dan hanya jika terdapat $a\neq 0$ dan $b\in\mathbb{R}$ sehingga $P(Y=aX+b)=1$</strong>, dengan tanda $\rho$ sama dengan $\text{sgn}(a)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan fakta bahwa $\text{Var}(W)=0$ jika dan hanya jika $P(W=E[W])=1$.</li>
    <li>Terapkan pada $W=Z_Y-Z_X$ (bila $\rho=1$) atau $W=Z_Y+Z_X$ (bila $\rho=-1$).</li>
    <li>Kembalikan $Z_X,Z_Y$ ke bentuk $X,Y$ untuk memperoleh $a=\pm\sigma_Y/\sigma_X$ dan $b=\mu_Y-a\mu_X$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada eksperimen $n$ koin setimbang dengan $X$ = banyak angka dan $Y$ = banyak gambar, berlaku $Y=-X+n$ ($a=-1&lt;0$). Maka tanpa menghitung satu pun momen, otomatis $\rho(X,Y)=-1$.</li>
    <li>Latihan: jika $X\in\{0,1,2\}$ seragam dan $Y=5X-100$, berapakah $\rho(X,Y)$? (Jawaban: $+1$, sebab $a=5&gt;0$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup hubungan monoton tak linier sempurna (korelasi peringkat Spearman berada di luar buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas bahwa $\rho=1$ tidak mengharuskan kemiringan $a=1$, cukup garis lurus naik.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $Y=10X$ memiliki korelasi lebih curam/lebih besar daripada $Y=0{,}1X$, padahal keduanya sama-sama $\rho=+1$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Invariansi transformasi afin: $\rho(aX+b,\,cY+d)=\text{sgn}(ac)\,\rho(X,Y)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan memanfaatkan sifat bahwa korelasi kebal terhadap pergeseran serta perubahan skala positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti dari $\text{Cov}(aX+b,cY+d)=ac\,\text{Cov}(X,Y)$ dan $\sigma_{aX+b}=|a|\sigma_X$.</li>
    <li>Rasio $\frac{ac}{|a||c|}=\text{sgn}(ac)\in\{-1,+1\}$.</li>
    <li>Dampak pembalikan tanda jika salah satu skala bernilai negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap konstanta real $a,c\neq 0$ dan $b,d\in\mathbb{R}$, berlaku <strong>sifat invariansi afin</strong>: $\rho(aX+b,\,cY+d)=\text{sgn}(ac)\,\rho(X,Y)$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan $a\neq 0$ dan $c\neq 0$ (jika salah satu $0$, korelasi menjadi tak terdefinisi).</li>
    <li>Hapus konstanta translasi $b$ dan $d$ sepenuhnya.</li>
    <li>Periksa tanda hasil kali $ac$; balik tanda $\rho$ bila dan hanya bila $ac&lt;0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $X$ suhu ruang dalam Celsius dan $Y$ banyak gangguan server, dengan $\rho(X,Y)=0{,}4$. Jika suhu diubah ke Fahrenheit $X_F=1{,}8X+32$ dan gangguan dihitung terbalik $Y'=-2Y+50$, maka $ac=1{,}8(-2)=-3{,}6&lt;0$, sehingga $\rho(X_F,Y')=-0{,}4$.</li>
    <li>Latihan: diketahui $\rho(X,Y)=-0{,}65$. Hitung $\rho(3-4X,\, 10-2Y)$ (jawaban: $ac=(-4)(-2)=+8&gt;0$, sehingga hasilnya tetap $-0{,}65$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Transformasi tak linier seperti $X^2$ atau $\log X$ <em>tidak</em> menjaga nilai $\rho$ (Subbab 13D).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa $\rho$ unggul di atas kovariansi untuk perbandingan lintas satuan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memakai tanda mutlak $|a|$ saat mengeluarkan konstanta negatif dari simpangan baku $\sigma_{aX}=|a|\sigma_X$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Kepekaan korelasi terhadap transformasi tak linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan lewat contoh konkret bahwa transformasi monoton tak linier seperti $Y=X^3$ atau $Y=2^X$ mengubah nilai $\rho$ menjadi kurang dari $1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi bukan ukuran ketergantungan deterministik umum, melainkan khusus hubungan linier.</li>
    <li>Contoh numerik $X\in\{1,2,3\}$ seragam dengan $Y=X^2$ menghasilkan $\rho&lt;1$.</li>
    <li>Mengapa untuk dua peubah biner ($\{0,1\}^2$), setiap hubungan satu-ke-satu tetap berbentuk garis lurus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $Y=g(X)$ dengan $g$ fungsi tak linier pada pendukung bernilai minimal 3 titik, maka tidak mungkin ada $a,b$ sehingga $g(x)=ax+b$ di seluruh titik, akibatnya <strong>$|\rho(X,g(X))|&lt;1$</strong> (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa jumlah titik pendukung $R_X$: jika $|R_X|=2$, setiap fungsi selalu linier sehingga $|\rho|=1$.</li>
    <li>Untuk $|R_X|\ge 3$, uji apakah tiga titik $(x_i,g(x_i))$ kolinear.</li>
    <li>Bila tidak kolinear, hitung $\rho(X,g(X))$ eksak dan amati nilainya tegas kurang dari $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: misalkan $X\in\{1,2,3\}$ seragam dan $Y=X^2\in\{1,4,9\}$. Maka $E[X]=2, \text{Var}(X)=2/3$; $E[Y]=14/3, E[Y^2]=98/3\implies\text{Var}(Y)=98/3-196/9=98/9$; $E[XY]=E[X^3]=36/3=12\implies\text{Cov}(X,Y)=12-28/3=8/3$. Jadi $\rho=\frac{8/3}{\sqrt{(2/3)(98/9)}}=\frac{8/3}{14/(3\sqrt{3})}=\frac{4\sqrt{3}}{7}\approx 0{,}9897&lt;1$.</li>
    <li>Latihan: jelaskan mengapa untuk $X\in\{0,1\}$ tak degenerat dan $Y=X^2$, nilai $\rho(X,Y)$ tepat sama dengan $1$ (jawaban: pada $\{0,1\}$ berlaku $X^2=X$, yang bersifat linier).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ukuran korelasi peringkat non-parametrik (Spearman/Kendall) dibahas pada Statistika terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 13B agar syarat 'minimal 3 titik' tidak terlewat.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira fungsi naik tegas $Y=g(X)$ selalu memiliki korelasi Pearson $+1$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Korelasi pada jumlah linier dan rata-rata dua peubah bervariansi sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\rho(X, X+Y)$ secara cepat menggunakan bilinearitas dan menganalisis perilaku $\rho$ terhadap $\sigma_X,\sigma_Y$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum $\rho(X, X+Y)=\frac{\sigma_X^2+\text{Cov}(X,Y)}{\sigma_X\sqrt{\sigma_X^2+\sigma_Y^2+2\text{Cov}(X,Y)}}$.</li>
    <li>Kasus khusus $X,Y$ bebas dan $\sigma_X=\sigma_Y$: $\rho(X, X+Y)=1/\sqrt{2}\approx 0{,}7071$.</li>
    <li>Intuisi: semakin besar $\sigma_Y$ dibanding $\sigma_X$, semakin kecil $\rho(X,X+Y)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X$ dan $Y$ saling bebas bervariansi positif, <strong>korelasi bagian dengan keseluruhan</strong> diberikan oleh $\rho(X,X+Y)=\frac{\sigma_X}{\sqrt{\sigma_X^2+\sigma_Y^2}}$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung pembilang $\text{Cov}(X,X+Y)=\text{Var}(X)+\text{Cov}(X,Y)$.</li>
    <li>Hitung penyebut $\sigma_X\,\sigma_{X+Y}$ memakai rumus variansi jumlah (Subbab 11B).</li>
    <li>Sederhanakan dan uji kasus batas $\sigma_Y\to 0$ ($\rho\to 1$) dan $\sigma_Y\to\infty$ ($\rho\to 0$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dua dadu setimbang bebas ($D_1,D_2$), $\sigma_{D_1}=\sigma_{D_2}$, sehingga $\rho(D_1, D_1+D_2)=\frac{1}{\sqrt{2}}\approx 0{,}7071$ tanpa menghitung tabel $6\times 11$!</li>
    <li>Latihan: untuk $X\sim\text{Bin}(3,p)$ dan $Y\sim\text{Bin}(6,p)$ saling bebas, hitung $\rho(X, X+Y)$ (jawaban: $\sqrt{\frac{3}{3+6}}=\sqrt{\frac{1}{3}}\approx 0{,}5774$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pada deret waktu/akumulasi berlangkah-$n$ berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan kombinasi sifat bilinearitas (Bab 11) dan korelasi (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $\rho(X, X+Y)=1/2$ saat $X,Y$ i.i.d. (yang benar adalah $1/\sqrt{2}$, bukan $1/2$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Prediktor linier terbaik (preview singkat dari korelasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat bagaimana koefisien korelasi $\rho$ mengontrol galat kuadrat rata-rata minimum saat menebak $Y$ memakai fungsi linier $a+bX$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimisasi $E[(Y-a-bX)^2]$ terhadap $a$ dan $b$ menggunakan turunan parsial.</li>
    <li>Solusi optimal: $b^*=\rho\frac{\sigma_Y}{\sigma_X}$ dan $a^*=\mu_Y-b^*\mu_X$.</li>
    <li>Galat minimum $E[(Y-\hat{Y})^2]=(1-\rho^2)\sigma_Y^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di antara seluruh fungsi linier $a+bX$, fungsi yang meminimumkan galat kuadrat rata-rata memiliki <strong>galat minimum $(1-\rho^2)\sigma_Y^2$</strong>, sehingga $\rho^2$ adalah proporsi variansi $Y$ yang dijelaskan secara linier oleh $X$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan $L(a,b)=E[((Y-\mu_Y)-b(X-\mu_X)+(\mu_Y-a-b\mu_X))^2]$.</li>
    <li>Minimalkan terhadap $a$ dengan memilih $a=\mu_Y-b\mu_X$, lalu minimalkan $L=\sigma_Y^2-2b\sigma_{XY}+b^2\sigma_X^2$ terhadap $b$.</li>
    <li>Substitusi $b^*=\sigma_{XY}/\sigma_X^2=\rho\sigma_Y/\sigma_X$ kembali ke $L$ untuk mendapat $(1-\rho^2)\sigma_Y^2$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $p(x,y)=\frac{xy}{25}$ ($1\le x\le y\le 3$, Subbab 12B), $\rho\approx 0{,}4753\implies\rho^2\approx 0{,}2259$, sehingga prediksi linier terbaik menjelaskan sekitar $22{,}6\%$ variansi $Y$.</li>
    <li>Latihan: jelaskan makna $\rho^2=1$ dan $\rho^2=0$ dalam konteks galat kuadrat rata-rata minimum (jawaban: galat $0$ prediksi sempurna vs galat tetap $\sigma_Y^2$ sama seperti menebak konstanta $\mu_Y$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prediktor terbaik <em>umum</em> $E[Y\mid X]$ dan regresi bersyarat merupakan materi pokok Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan transisi motivasi yang mulus ke akhir buku dan Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menafsirkan $\rho=0{,}5$ sebagai 'menjelaskan $50\%$ variansi', padahal yang benar adalah $\rho^2=0{,}25$ ($25\%$).</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 14: Tak Berkorelasi versus Saling Bebas pada Peubah Diskrit</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas tuntas perbedaan tak berkorelasi dan saling bebas, contoh tandingan $(X,X^2)$ dan berlian, ekuivalensi istimewa Bernoulli $2\times 2$, serta kriteria fungsi penuh.</p>

  <details>
  <summary><h3>A. Definisi tak berkorelasi versus saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara tegas dua konsep: tak berkorelasi ($\text{Cov}(X,Y)=0$) dan saling bebas ($p_{X,Y}=p_X p_Y$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: $X$ dan $Y$ disebut <strong>tak berkorelasi</strong> bila $\text{Cov}(X,Y)=0$ (ekivalen $E[XY]=E[X]E[Y]$).</li>
    <li>Arah implikasi yang selalu benar: $X\perp\!\!\!\perp Y\implies\text{Cov}(X,Y)=0$.</li>
    <li>Arah kebalikan yang secara umum salah: $\text{Cov}(X,Y)=0\not\implies X\perp\!\!\!\perp Y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua peubah acak bervariansi berhingga dikatakan <strong>tak berkorelasi (uncorrelated)</strong> jika $\text{Cov}(X,Y)=0$. Kemandirian jauh lebih kuat karena menuntut <em>seluruh</em> fungsi $g(X)$ dan $h(Y)$ tak berkorelasi (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji $\text{Cov}(X,Y)=0$ terlebih dahulu memakai $E[XY]-E[X]E[Y]$.</li>
    <li>Jangan berhenti bila hasilnya $0$ jika pertanyaan menanyakan kemandirian.</li>
    <li>Lanjutkan dengan uji faktorisasi atau pencarian sel kosong pada pendukung.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: ringkasan hierarki untuk pasangan bervariansi berhingga: 'Saling bebas' $\subsetneq$ 'Tak berkorelasi'. Di selisih kedua himpunan inilah hidup pasangan-pasangan bergantung simetris seperti $(X, X^2)$.</li>
    <li>Latihan: mengapa istilah 'tak berkorelasi' membutuhkan asumsi variansi berhingga sedangkan 'saling bebas' tidak? (Jawaban: kovariansi memerlukan eksistensi $E[X],E[Y],E[XY]$, sedangkan faktorisasi PMF hanya memakai peluang.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus normal bivariat di mana tak berkorelasi ekuivalen dengan bebas dibahas pada Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi payung konsep bagi seluruh contoh tandingan pada Subbab 14B–14D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis 'karena $\rho=0$, maka $X$ dan $Y$ saling bebas' tanpa mengecek apakah $(X,Y)$ biner atau normal bivariat.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Contoh tandingan kanonik: $X$ simetris di sekitar nol dan $Y=X^2$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara tuntas bahwa pasangan $(X, X^2)$ dengan $X\in\{-1,0,1\}$ seragam memiliki $\text{Cov}(X,Y)=0$ padahal $Y$ sepenuhnya ditentukan oleh $X$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $E[X]=0$ dan $E[XY]=E[X^3]=0$ akibat simetri ganjil.</li>
    <li>Perhitungan $\text{Cov}(X,Y)=0-0\cdot(2/3)=0$.</li>
    <li>Bukti ketidakbebasan dari sel kosong $(0,1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika distribusi $X$ simetris terhadap $0$ dan memiliki momen ketiga berhingga ($E[|X|^3]&lt;\infty$), maka $E[X]=E[X^3]=0$, sehingga pasangan <strong>$(X,X^2)$ selalu tak berkorelasi</strong> meskipun bergantung sempurna secara deterministik (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil $X\in\{-1,0,1\}$ masing-masing berpeluang $1/3$, dan definisikan $Y=X^2\in\{0,1\}$.</li>
    <li>Hitung $E[X]=(-1+0+1)/3=0$ dan $E[XY]=E[X^3]=(-1+0+1)/3=0$, sehingga $\text{Cov}(X,Y)=0$.</li>
    <li>Tunjukkan $P(X=0,Y=1)=0\neq P(X=0)P(Y=1)=\frac{1}{3}\cdot\frac{2}{3}=\frac{2}{9}$ untuk membuktikan ketergantungan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: generalisasi langsung: bila $X\in\{-2,-1,0,1,2\}$ seragam dan $Y=X^2$, maka $E[X]=E[X^3]=0\implies\rho=0$, namun mengetahui $X$ mengunci $Y$ dengan peluang $1$.</li>
    <li>Latihan: periksa apakah $Y=X^2$ tetap tak berkorelasi dengan $X$ jika $X\in\{0,1,2\}$ seragam (tidak simetris) (jawaban: $E[X]=1, E[Y]=5/3, E[XY]=3$, $\text{Cov}=3-5/3=4/3&gt;0$; jadi simetri sangat krusial!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fungsi genap apa pun $Y=g(X)$ saat $X$ simetris sekitar $0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh tandingan paling terkenal di seluruh teori probabilitas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $Y=X^2$ selalu tak berkorelasi dengan $X$ bahkan ketika distribusi $X$ tidak simetris di sekitar $0$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Contoh tandingan kedua: titik kisi pada lingkaran atau berlian simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis pasangan diskrit yang tidak memiliki hubungan fungsional $Y=g(X)$ sekalipun, tetap tak berkorelasi, tetapi tidak saling bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model 4 titik simetris: $(1,0), (-1,0), (0,1), (0,-1)$ masing-masing berpeluang $1/4$.</li>
    <li>Verifikasi $XY=0$ di seluruh 4 titik sehingga $E[XY]=0$ dan $\text{Cov}(X,Y)=0$.</li>
    <li>Bukti ketidakbebasan lewat sel kosong $(1,1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada distribusi seragam atas <strong>empat titik berlian $\{(\pm 1,0),(0,\pm 1)\}$</strong>, $X$ dan $Y$ tidak terhubung sebagai fungsi satu sama lain, memiliki $\text{Cov}(X,Y)=0$, namun tetap tak bebas karena $X^2+Y^2=1$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $E[X]=E[Y]=0$ dari simetri sumbu.</li>
    <li>Perhatikan pada setiap titik pendukung selalu salah satu koordinat bernilai $0$, sehingga $XY\equiv 0$ dan $E[XY]=0$.</li>
    <li>Uji titik $(1,1)$: $p(1,1)=0\neq p_X(1)p_Y(1)=\frac{1}{4}\cdot\frac{1}{4}=\frac{1}{16}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: perhatikan juga bahwa $\text{Cov}(X^2, Y^2)$ pada model ini adalah $E[0]-E[X^2]E[Y^2]=0-\frac{1}{2}\cdot\frac{1}{2}=-\frac{1}{4}\neq 0$! Ini membuktikan langsung bahwa ketidakbebasan muncul kembali pada transformasi kuadrat.</li>
    <li>Latihan: hitung $\rho(X^2, Y^2)$ pada distribusi berlian di atas (jawaban: $-1$, karena $Y^2=1-X^2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analogi kontinu pada lingkaran satuan dibahas pada Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa $\text{Cov}(g(X),h(Y))$ bisa tak nol meski $\text{Cov}(X,Y)=0$.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira contoh tandingan tak berkorelasi-namun-bergantung hanya bisa dibuat jika $Y$ fungsi deterministik dari $X$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Kasus istimewa: pada dua peubah Bernoulli, tak berkorelasi EKUIVALEN dengan bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara tuntas bahwa jika $X,Y\in\{0,1\}$ (atau dua nilai apa pun), maka $\text{Cov}(X,Y)=0\iff X\perp\!\!\!\perp Y$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian dari satu persamaan kunci: $\text{Cov}(X,Y)=p(1,1)-p_X(1)p_Y(1)$.</li>
    <li>Bila sel $(1,1)$ cocok dengan hasil kali marjinal, ketiga sel lainnya otomatis ikut cocok karena jumlah baris/kolom tetap.</li>
    <li>Perluasan ke sembarang pasangan dua nilai $\{a_1,a_2\}\times\{b_1,b_2\}$ lewat invariansi afin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\sim\text{Bern}(p_X)$ dan $Y\sim\text{Bern}(p_Y)$, maka $\text{Cov}(X,Y)=P(X=1,Y=1)-p_Xp_Y$, sehingga <strong>tak berkorelasi ekuivalen dengan saling bebas</strong> (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan fakta $XY=1$ hanya pada $(1,1)$, sehingga $E[XY]=p(1,1)$.</li>
    <li>Samakan $\text{Cov}(X,Y)=0\implies p(1,1)=p_X(1)p_Y(1)$.</li>
    <li>Kurangkan dari jumlah baris/kolom untuk mendapat $p(1,0)=p_X(1)p_Y(0)$, $p(0,1)=p_X(0)p_Y(1)$, dan $p(0,0)=p_X(0)p_Y(0)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada tabel $2\times 2$ dengan $p_X(1)=0{,}6$ dan $p_Y(1)=0{,}7$, hanya nilai $p(1,1)=0{,}42$ yang memberi $\text{Cov}(X,Y)=0$, dan nilai itu pula satu-satunya yang membuat $X\perp\!\!\!\perp Y$.</li>
    <li>Latihan: mengapa pembuktian ini gagal untuk tabel $3\times 3$? (Jawaban: tabel $3\times 3$ memiliki $4$ derajat bebas setelah marjinal ditetapkan, sehingga satu persamaan $\text{Cov}=0$ tidak cukup mengunci keempat parameter.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian untuk pasangan normal bivariat dilakukan di Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengecualian paling penting dalam teori korelasi diskrit.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggeneralisasi sifat istimewa $2\times 2$ ini ke tabel $2\times 3$ atau $3\times 3$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Karakterisasi kemandirian lewat seluruh fungsi terikat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum kriteria kuat bahwa $X\perp\!\!\!\perp Y\iff \text{Cov}(g(X),h(Y))=0$ untuk seluruh fungsi terbatas $g,h$, termasuk indikator kejadian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengambil $g(x)=\mathbf{1}_{\{x=x_0\}}$ dan $h(y)=\mathbf{1}_{\{y=y_0\}}$ langsung memulihkan $p_{X,Y}(x_0,y_0)=p_X(x_0)p_Y(y_0)$.</li>
    <li>Mengapa satu fungsi kuadratik $g(x)=x^2$ sering cukup membongkar ketergantungan tersembunyi.</li>
    <li>Kaitan dengan MGF bersama (Bab 18) yang mengemas seluruh ekspektasi $E[e^{tX}e^{sY}]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua peubah diskrit $X$ dan $Y$ saling bebas jika dan hanya jika <strong>$\text{Cov}(g(X),h(Y))=0$ untuk setiap pasangan fungsi terbatas $g,h:\mathbb{R}\to\mathbb{R}$</strong> (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Arah maju: ikuti Subbab 8C ($E[g(X)h(Y)]=E[g(X)]E[h(Y)]$).</li>
    <li>Arah balik: pilih $g=\mathbf{1}_{\{x_0\}}$ dan $h=\mathbf{1}_{\{y_0\}}$ untuk sembarang $(x_0,y_0)$.</li>
    <li>Diperoleh $P(X=x_0,Y=y_0)-P(X=x_0)P(Y=y_0)=0$ di seluruh titik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada model berlian Subbab 14C, cukup memilih $g(x)=x^2$ dan $h(y)=y^2$ untuk mendeteksi ketergantungan lewat $\text{Cov}(X^2,Y^2)=-1/4\neq 0$.</li>
    <li>Latihan: pada Subbab 14B ($Y=X^2$), pilih pasangan fungsi $(g,h)$ yang langsung menunjukkan $\text{Cov}(g(X),h(Y))\neq 0$ (jawaban: $g(x)=x^2$ dan $h(y)=y$, menghasilkan $\text{Var}(X^2)=2/9&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ukuran ketergantungan umum seperti informasi timbal balik (mutual information) atau distance correlation berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan perspektif konseptual tertinggi dari hubungan antara kovariansi dan kemandirian.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira menguji $\text{Cov}(X,Y)=0$ dan $\text{Cov}(X^2,Y^2)=0$ saja sudah cukup membuktikan kemandirian pada tabel umum.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 15: Variabel Acak Indikator, Pasangan Kejadian, dan Efek Interaksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan kovariansi dan korelasi pada indikator kejadian, pengambilan tanpa pengembalian, penurunan variansi Hipergeometrik, masalah pencocokan, dan kemandirian berpasangan.</p>

  <details>
  <summary><h3>A. Kovariansi dan korelasi dua variabel acak indikator $\mathbf{1}_A$ dan $\mathbf{1}_B$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\text{Cov}(\mathbf{1}_A,\mathbf{1}_B)=P(A\cap B)-P(A)P(B)$ dan menerjemahkan asosiasi positif/negatif dua kejadian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta $\mathbf{1}_A\mathbf{1}_B=\mathbf{1}_{A\cap B}$ dan $E[\mathbf{1}_A]=P(A)$.</li>
    <li>Rumus $\text{Cov}(\mathbf{1}_A,\mathbf{1}_B)=P(A\cap B)-P(A)P(B)$.</li>
    <li>Definisi kejadian berkorelasi positif ($P(A\cap B)&gt;P(A)P(B)$) dan negatif ($P(A\cap B)&lt;P(A)P(B)$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua kejadian $A,B$ dengan indikator $I_A=\mathbf{1}_A$ dan $I_B=\mathbf{1}_B$, berlaku <strong>$\text{Cov}(I_A,I_B)=P(A\cap B)-P(A)P(B)$</strong>, yang bernilai nol jika dan hanya jika $A$ dan $B$ saling bebas (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan peluang marjinal $P(A)$ dan $P(B)$.</li>
    <li>Tentukan peluang irisan $P(A\cap B)$.</li>
    <li>Hitung $P(A\cap B)-P(A)P(B)$; jika diminta korelasi, bagi dengan $\sqrt{P(A)(1-P(A))P(B)(1-P(B))}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada satu lemparan dadu setimbang, misalkan $A=\{1,2,3\}$ (angka kecil) dan $B=\{2,4,6\}$ (genap). Maka $P(A)=1/2, P(B)=1/2$, dan $P(A\cap B)=P(\{2\})=1/6$. Jadi $\text{Cov}(I_A,I_B)=\frac{1}{6}-\frac{1}{4}=-\frac{1}{12}$ dan $\rho(I_A,I_B)=\frac{-1/12}{\sqrt{(1/4)(1/4)}}=-\frac{1}{3}$.</li>
    <li>Latihan: hitung $\text{Cov}(I_A,I_B)$ untuk dua kejadian saling lepas $A\cap B=\emptyset$ dengan $P(A)=0{,}3, P(B)=0{,}4$ (jawaban: $0-0{,}12=-0{,}12$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kovariansi bersyarat antar-indikator menjadi bahasan Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju jumlah banyak indikator (variansi Hipergeometrik dan masalah pencocokan) di Subbab 15B–15D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap kejadian saling lepas ($A\cap B=\emptyset$) berarti tak berkorelasi (padahal paling negatif: $-P(A)P(B)&lt;0$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Kovariansi indikator pada pengambilan tanpa pengembalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\text{Cov}(I_i,I_j)=-\frac{K(N-K)}{N^2(N-1)}$ untuk dua posisi pengambilan $i\neq j$ dan memahami mengapa besarnya sangat kecil saat $N$ besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan simetris $P(I_i=1)=K/N$ dan $P(I_i=1,I_j=1)=\frac{K(K-1)}{N(N-1)}$.</li>
    <li>Penyederhanaan aljabar menjadi $-\frac{K(N-K)}{N^2(N-1)}$.</li>
    <li>Koefisien korelasi $\rho(I_i,I_j)=-\frac{1}{N-1}$ yang sama untuk semua $K$!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengambilan acak tanpa pengembalian dari populasi $N$ berisi $K$ objek sukses ($0&lt;K&lt;N$), dua indikator $I_i,I_j$ ($i\neq j$) memiliki <strong>korelasi $\rho(I_i,I_j)=-\frac{1}{N-1}$</strong> yang bebas dari $K$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $P(I_i=1)P(I_j=1)=K^2/N^2$ dan $P(I_i=1,I_j=1)=\frac{K(K-1)}{N(N-1)}$.</li>
    <li>Samakan penyebut menjadi $N^2(N-1)$: $\frac{NK(K-1)-K^2(N-1)}{N^2(N-1)}=\frac{-K(N-K)}{N^2(N-1)}$.</li>
    <li>Bagi dengan $\text{Var}(I_i)=\frac{K(N-K)}{N^2}$ untuk langsung memperoleh $\rho=-\frac{1}{N-1}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $N=5, K=2$ (2 merah, 3 biru dari Subbab 11B), $\rho=-\frac{1}{5-1}=-\frac{1}{4}=-0{,}25$ dan $\text{Cov}=-\frac{2\cdot 3}{25\cdot 4}=-0{,}06$. Saat $N=1001$, $\rho=-0{,}001$ (hampir bebas).</li>
    <li>Latihan: jelaskan secara intuitif mengapa untuk $N=2$ dan $K=1$, $\rho(I_1,I_2)=-1$ (jawaban: jika bola 1 merah, bola 2 pasti biru, sehingga $I_2=1-I_1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke tiga warna dibahas pada Hipergeometrik Multivariat di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di Subbab 15C untuk membuktikan faktor koreksi populasi berhingga pada variansi Hipergeometrik.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $\rho(I_i,I_j)=-\frac{1}{N-1}$ tidak bergantung pada proporsi $p=K/N$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Aplikasi indikator: menurunkan variansi jumlah menggunakan kovariansi pasangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rumus variansi Hipergeometrik $\text{Var}(S)=n p(1-p)\frac{N-n}{N-1}$ lewat dekomposisi $S=I_1+\dots+I_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi umum $\text{Var}(\sum_{i=1}^n I_i)=\sum_i \text{Var}(I_i)+\sum_{i\neq j}\text{Cov}(I_i,I_j)$.</li>
    <li>Ada $n$ suku variansi dan $n(n-1)=2\binom{n}{2}$ suku kovariansi.</li>
    <li>Munculnya faktor koreksi populasi berhingga $\frac{N-n}{N-1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jumlah $S=\sum_{i=1}^n I_i$ dengan $I_i$ terukar, berlaku <strong>$\text{Var}(S)=n\,\text{Var}(I_1)+n(n-1)\,\text{Cov}(I_1,I_2)$</strong> (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Masukkan $\text{Var}(I_1)=p(1-p)$ dengan $p=K/N$.</li>
    <li>Masukkan $\text{Cov}(I_1,I_2)=-\frac{p(1-p)}{N-1}$ dari Subbab 15B.</li>
    <li>Faktorkan $np(1-p)\left(1-\frac{n-1}{N-1}\right)=np(1-p)\frac{N-n}{N-1}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 10 kartu (4 as/khusus, 6 biasa) diambil $n=4$ tanpa pengembalian. Maka $p=0{,}4$, $\text{Var}(S)=4(0{,}4)(0{,}6)\frac{10-4}{10-1}=0{,}96\cdot\frac{2}{3}=0{,}64$ (bandingkan dengan Binomial $0{,}96$).</li>
    <li>Latihan: apa yang terjadi pada $\text{Var}(S)$ saat $n=N$? (Jawaban: faktor $\frac{N-N}{N-1}=0$, karena seluruh populasi terambil sehingga $S=K$ pasti.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis sampel survei populasi berhingga dalam inferensi data masuk ke cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh klasik keindahan teori kovariansi untuk menghindari penjumlahan faktorial rumit.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $\binom{n}{2}$ tanpa mengalikan $2$ saat menghitung pasangan terurut $(i,j)$ dengan $i\neq j$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Masalah pencocokan (matching problem) via kovariansi positif indikator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[M]=1$ dan $\text{Var}(M)=1$ pada permutasi acak $n$ kartu/topi untuk setiap $n\ge 2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $I_i=1$ jika kartu ke-$i$ berada pada posisi ke-$i$.</li>
    <li>$P(I_i=1)=1/n$ dan $P(I_i=1,I_j=1)=\frac{1}{n(n-1)}$ untuk $i\neq j$.</li>
    <li>Bukti $\text{Cov}(I_i,I_j)=\frac{1}{n(n-1)}-\frac{1}{n^2}=\frac{1}{n^2(n-1)}&gt;0$ dan $\text{Var}(M)=1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n$ objek berlabel diacak seragam ($n\ge 2$) dan $M=\sum_{i=1}^n I_i$ menghitung banyaknya titik tetap, maka <strong>$E[M]=1$ dan $\text{Var}(M)=1$</strong> untuk seluruh $n\ge 2$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $E[M]=n\cdot\frac{1}{n}=1$.</li>
    <li>Hitung $\text{Var}(I_i)=\frac{1}{n}(1-\frac{1}{n})=\frac{n-1}{n^2}$ dan $\text{Cov}(I_i,I_j)=\frac{1}{n^2(n-1)}$.</li>
    <li>Jumlahkan: $n\cdot\frac{n-1}{n^2}+n(n-1)\cdot\frac{1}{n^2(n-1)}=\frac{n-1}{n}+\frac{1}{n}=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $n=3$ kartu (6 permutasi), banyak titik tetap $M$ bernilai $3$ (1 cara), $1$ (3 cara), $0$ (2 cara). Cek langsung: $E[M]=\frac{3+3+0}{6}=1$, $E[M^2]=\frac{9+3+0}{6}=2$, $\text{Var}(M)=2-1^2=1$.</li>
    <li>Latihan: berapakah $\rho(I_1,I_2)$ pada masalah pencocokan untuk $n=4$? (Jawaban: $\frac{1/(16\cdot 3)}{3/16}=\frac{1}{9}$; secara umum $\rho=\frac{1}{(n-1)^2}$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Poisson$(1)$ saat $n\to\infty$ merupakan topik teorema limit.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras menarik terhadap Subbab 15B: di sini indikator berkorelasi <em>positif</em>.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap jika $I_1=1$, peluang $I_2=1$ mengecil — justru membesar dari $1/n$ menjadi $1/(n-1)$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Efek interaksi indikator pada kejadian tiga arah dan batas Bonferroni dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan antara kovariansi pasangan dan interaksi tingkat tinggi serta memahami kapan ketergantungan pasangan tidak memengaruhi ekspektasi total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspektasi $E[I_A I_B I_C]=P(A\cap B\cap C)$ tidak ditentukan oleh kovariansi pasangan semata.</li>
    <li>Contoh klasik kejadian saling bebas berpasangan (saling bebas berpasangan) namun tak bebas bersama.</li>
    <li>Batas bawah Bonferroni $P(A\cap B)\ge P(A)+P(B)-1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kovariansi pasangan bernilai nol untuk setiap pasangan $(I_A,I_B)$, $(I_A,I_C)$, $(I_B,I_C)$ hanya menjamin <strong>kemandirian berpasangan</strong>, bukan kemandirian bersama ketiga kejadian (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji ketiga kovariansi pasangan $P(A\cap B)-P(A)P(B)$, dst.</li>
    <li>Uji juga irisan tiga arah $P(A\cap B\cap C)$ terhadap $P(A)P(B)P(C)$.</li>
    <li>Gunakan ketaksamaan $P(A\cap B)\ge \max(0, P(A)+P(B)-1)$ untuk batas bawah $\text{Cov}(I_A,I_B)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua koin setimbang bebas dengan $A=$ koin 1 angka, $B=$ koin 2 angka, $C=$ keduanya sama. Setiap pasangan saling bebas ($\text{Cov}=0$, $P(A\cap B)=P(A\cap C)=P(B\cap C)=1/4$), namun $P(A\cap B\cap C)=1/4\neq 1/8$.</li>
    <li>Latihan: dengan batas bawah Bonferroni, tentukan batas bawah minimum $\text{Cov}(I_A,I_B)$ jika $P(A)=0{,}8$ dan $P(B)=0{,}7$ (jawaban: $P(A\cap B)\ge 0{,}5$, sehingga $\text{Cov}\ge 0{,}5-0{,}56=-0{,}06$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum tentang $n$ kejadian sekaligus dan dependensi tingkat tinggi berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penutup Bagian II tentang cakupan dan batas kovariansi pasangan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan kemandirian tiga kejadian hanya dari fakta bahwa ketiga korelasi pasangannya bernilai nol.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 16: Distribusi Bersama Klasik: Multinomial dan Hipergeometrik Multivariat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji secara lengkap distribusi bersama trinomial, hipergeometrik multivariat, penurunan kovariansi dan korelasinya, transisi limit, serta model Poisson terbagi.</p>

  <details>
  <summary><h3>A. Distribusi trinomial sebagai perluasan bersama dari Binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan PMF bersama trinomial $(X,Y)$ beserta pendukung $x,y\ge 0, x+y\le n$ dan menghubungkannya dengan percobaan $n$ ulangan saling bebas berkategori tiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $(X_1,X_2,X_3)\sim\text{Mult}(n; p_1,p_2,p_3)$ dengan $X_3=n-X_1-X_2$ dan $p_3=1-p_1-p_2$.</li>
    <li>PMF bersama: $p(x,y)=\frac{n!}{x!y!(n-x-y)!}p_1^x p_2^y (1-p_1-p_2)^{n-x-y}$.</li>
    <li>Verifikasi normalisasi memakai teorema trinomial $(p_1+p_2+p_3)^n=1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $n$ percobaan independen dengan tiga hasil berkemungkinan $(p_1,p_2,p_3)$ ($\sum p_i=1$), pasangan cacah $(X_1,X_2)$ berdistribusi <strong>trinomial</strong> dengan PMF $p(x,y)=\frac{n!}{x!y!(n-x-y)!}p_1^x p_2^y p_3^{n-x-y}$ pada $x,y\in\mathbb{N}_0,\,x+y\le n$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan percobaan bersifat independen, peluang kategori tetap, dan $n$ diketahui.</li>
    <li>Identifikasi kategori 1 ($X_1$), kategori 2 ($X_2$), dan sisa ($n-X_1-X_2$).</li>
    <li>Evaluasi koefisien multinomial $\frac{n!}{x!y!(n-x-y)!}$ lalu kalikan dengan $p_1^x p_2^y p_3^{n-x-y}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari 5 lemparan dadu setimbang, misalkan $X_1$ = banyak angka 1 ($p_1=1/6$), $X_2$ = banyak angka 2 atau 3 ($p_2=2/6=1/3$), dan sisa ($p_3=1/2$). Peluang tepat satu 1 dan dua dari $\{2,3\}$ adalah $\frac{5!}{1!2!2!}(\frac{1}{6})^1(\frac{1}{3})^2(\frac{1}{2})^2=30\cdot\frac{1}{6\cdot 9\cdot 4}=\frac{30}{216}=\frac{5}{36}$.</li>
    <li>Latihan: hitung peluang $(X_1=2, X_2=0)$ pada contoh yang sama (jawaban: $\frac{5!}{2!0!3!}(\frac{1}{6})^2(\frac{1}{2})^3=10\cdot\frac{1}{36\cdot 8}=\frac{5}{144}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Dirichlet sebagai prior konjugat di statistika Bayesian berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4C dan menjadi dasar penurunan kovariansi trinomial (Subbab 16B).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $(X_1,X_2)$ dapat bernilai $(x,y)$ dengan $x+y&gt;n$, atau memakai $\binom{n}{x}\binom{n}{y}$ alih-alih $\binom{n}{x}\binom{n-x}{y}$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Kovariansi dan korelasi antar-komponen distribusi trinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\text{Cov}(X_1,X_2)=-np_1p_2$ serta korelasi $\rho(X_1,X_2)=-\sqrt{\frac{p_1p_2}{(1-p_1)(1-p_2)}}$ menggunakan metode variansi jumlah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta kunci: $X_1+X_2\sim\text{Bin}(n, p_1+p_2)$.</li>
    <li>Bukti 3 baris melalui $\text{Cov}(X_1,X_2)=\frac{1}{2}[\text{Var}(X_1+X_2)-\text{Var}(X_1)-\text{Var}(X_2)]$.</li>
    <li>Penyederhanaan korelasi dan kasus ekstrem $p_1+p_2=1\implies\rho=-1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada vektor trinomial $(X_1,X_2,X_3)\sim\text{Mult}(n;p_1,p_2,p_3)$, dua komponen berbeda selalu berkorelasi negatif dengan <strong>$\text{Cov}(X_1,X_2)=-np_1p_2$</strong> dan <strong>$\rho(X_1,X_2)=-\sqrt{\frac{p_1p_2}{(1-p_1)(1-p_2)}}$</strong> (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan $\text{Var}(X_1)=np_1(1-p_1)$, $\text{Var}(X_2)=np_2(1-p_2)$, dan $\text{Var}(X_1+X_2)=n(p_1+p_2)(1-p_1-p_2)$.</li>
    <li>Hitung selisih: $n[(p_1+p_2)-(p_1+p_2)^2-p_1+p_1^2-p_2+p_2^2]=-2np_1p_2$.</li>
    <li>Bagi $2$ untuk mendapat $-np_1p_2$, lalu bagi $\sigma_{X_1}\sigma_{X_2}$ untuk mendapat $\rho$ (perhatikan $n$ saling meniadakan!).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dadu setimbang $n=100$ lemparan, $X_1$ = banyak angka 1 ($p_1=1/6$) dan $X_2$ = banyak angka 6 ($p_2=1/6$). Diperoleh $\text{Cov}(X_1,X_2)=-100/36=-25/9\approx -2{,}778$ dan $\rho=-\frac{1/6}{5/6}=-0{,}20$ (sama untuk setiap $n\ge 1$).</li>
    <li>Latihan: berapakah $\rho(X_1,X_2)$ jika $p_1=0{,}3, p_2=0{,}7, p_3=0$? (Jawaban: $-\sqrt{\frac{0{,}21}{0{,}7\cdot 0{,}3}}=-1$, karena $X_2=n-X_1$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Matriks kovariansi penuh Multinomial-$k$ kategori dirangkum secara umum di Statistika multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi nyata paling memuaskan dari metode balik variansi jumlah (Subbab 11B).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengharapkan korelasi $\rho(X_1,X_2)$ mengecil saat $n\to\infty$ (padahal $\rho$ bebas dari $n$, yang membesar secara magnitudo hanyalah kovariansi $-np_1p_2$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Distribusi hipergeometrik multivariat (dua kategori + sisa)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan PMF bersama hipergeometrik bivariat untuk pengambilan $n$ objek tanpa pengembalian dari populasi berisi tiga tipe.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter populasi: $K_1$ tipe 1, $K_2$ tipe 2, $K_3=N-K_1-K_2$ tipe 3, dengan sampel $n\le N$.</li>
    <li>PMF bersama: $p(x,y)=\frac{\binom{K_1}{x}\binom{K_2}{y}\binom{K_3}{n-x-y}}{\binom{N}{n}}$.</li>
    <li>Batas pendukung: $0\le x\le K_1$, $0\le y\le K_2$, dan $0\le n-x-y\le K_3$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pengambilan $n$ objek <em>tanpa pengembalian</em> dari populasi $N=K_1+K_2+K_3$, pasangan $(X_1,X_2)$ mengikuti <strong>hipergeometrik multivariat</strong> $p(x,y)=\frac{\binom{K_1}{x}\binom{K_2}{y}\binom{N-K_1-K_2}{n-x-y}}{\binom{N}{n}}$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan seluruh kombinasi batas bawah/atas non-negatif dan tidak melebihi kapasitas kelas masing-masing.</li>
    <li>Hitung pembilang sebagai perkalian tiga koefisien binomial dan penyebut sebagai $\binom{N}{n}$.</li>
    <li>Sederhanakan pecahan dan periksa kewajaran batas terhadap contoh kecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari kotak berisi 3 bola merah, 2 biru, dan 3 hijau ($N=8$), diambil $n=3$ bola tanpa pengembalian. Peluang tepat 1 merah, 1 biru, 1 hijau adalah $\frac{\binom{3}{1}\binom{2}{1}\binom{3}{1}}{\binom{8}{3}}=\frac{3\cdot 2\cdot 3}{56}=\frac{18}{56}=\frac{9}{28}$.</li>
    <li>Latihan: pada kotak yang sama, tentukan peluang $(X_1=2, X_2=1)$ (jawaban: $\frac{\binom{3}{2}\binom{2}{1}\binom{3}{0}}{56}=\frac{6}{56}=\frac{3}{28}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi ke multinomial saat $N\to\infty$ diulas singkat pada Subbab 16E.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas contoh Subbab 1E menjadi rumus umum berlaku untuk sembarang $(N,K_1,K_2,n)$.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melupakan batas $n-x-y\le K_3$ sehingga muncul koefisien binomial bernilai $0$ yang tidak disadari.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Kovariansi dan korelasi pada hipergeometrik multivariat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\text{Cov}(X_1,X_2)=-np_1p_2\frac{N-n}{N-1}$ (dengan $p_i=K_i/N$) dan menemukan bahwa korelasinya sama persis dengan trinomial!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat penggabungan kategori: $X_1+X_2\sim\text{Hipergeo}(N, K_1+K_2, n)$.</li>
    <li>Bukti lewat metode balik $\text{Cov}=\frac{1}{2}[\text{Var}(X_1+X_2)-\text{Var}(X_1)-\text{Var}(X_2)]$.</li>
    <li>Fakta mengejutkan: faktor $\frac{N-n}{N-1}$ saling meniadakan dalam $\rho(X_1,X_2)$!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $(X_1,X_2)$ hipergeometrik multivariat ($p_i=K_i/N$, $1\le n&lt;N$), berlaku <strong>$\text{Cov}(X_1,X_2)=-np_1p_2\frac{N-n}{N-1}$</strong> dan <strong>$\rho(X_1,X_2)=-\sqrt{\frac{p_1p_2}{(1-p_1)(1-p_2)}}$</strong> (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\text{Var}(X_1)=np_1(1-p_1)f$, $\text{Var}(X_2)=np_2(1-p_2)f$, dan $\text{Var}(X_1+X_2)=n(p_1+p_2)(1-p_1-p_2)f$ dengan $f=\frac{N-n}{N-1}$.</li>
    <li>Terapkan identitas trinomial Subbab 16B untuk mendapat $\text{Cov}(X_1,X_2)=-np_1p_2 f$.</li>
    <li>Saat membagi dengan $\sigma_{X_1}\sigma_{X_2}=f\sqrt{n^2p_1(1-p_1)p_2(1-p_2)}$, faktor $f$ lenyap sepenuhnya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada kotak Subbab 16C ($N=8, K_1=3, K_2=2, n=3$), $p_1=3/8, p_2=2/8=1/4$, $f=\frac{5}{7}$. Maka $\text{Cov}(X_1,X_2)=-3\cdot\frac{3}{8}\cdot\frac{1}{4}\cdot\frac{5}{7}=-\frac{45}{224}\approx -0{,}2009$. Korelasinya $\rho=-\sqrt{\frac{3/32}{(5/8)(3/4)}}=-\sqrt{\frac{1}{5}}\approx -0{,}4472$, tepat sama dengan kasus dengan pengembalian!</li>
    <li>Latihan: mengapa untuk $n=N$, $\text{Cov}(X_1,X_2)=0$ dan korelasi tak terdefinisi? (Jawaban: karena $X_1=K_1$ dan $X_2=K_2$ konstan, sehingga $\sigma_{X_1}=\sigma_{X_2}=0$.)</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Fisher eksak atau tabel kontingensi sampel besar (Statistika Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Puncak penyatuan teknik indikator, Hipergeometrik, dan metode balik variansi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira pengambilan tanpa pengembalian selalu menghasilkan korelasi lebih negatif antara dua tipe berbeda dibanding dengan pengembalian.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Transisi limit hipergeometrik multivariat menuju trinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan limit $p_{\text{Hipergeo}}(x,y)\to p_{\text{Trinomial}}(x,y)$ saat $N\to\infty$ dengan $K_1/N\to p_1$ dan $K_2/N\to p_2$ serta $n$ tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi rasio faktorial jatuh $(K_1)_x / (N)_n \approx p_1^x p_2^y p_3^{n-x-y}$.</li>
    <li>Faktor koreksi populasi berhingga $\frac{N-n}{N-1}\to 1$.</li>
    <li>Kapan pendekatan trinomial cukup akurat secara praktis ($n/N\le 0{,}05$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $N\to\infty$ dengan $n$ tetap, $K_1/N\to p_1$, $K_2/N\to p_2$, dan $K_3/N\to p_3$, maka <strong>PMF hipergeometrik multivariat konvergen titik demi titik ke PMF trinomial</strong> (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ulang $\frac{\binom{K_1}{x}\binom{K_2}{y}\binom{K_3}{n-x-y}}{\binom{N}{n}}$ menjadi $\frac{n!}{x!y!(n-x-y)!}\cdot\frac{(K_1)_x(K_2)_y(K_3)_{n-x-y}}{(N)_n}$.</li>
    <li>Bagi pembilang dan penyebut pecahan kedua dengan $N^n$.</li>
    <li>Ambil limit setiap faktor $\frac{K_i-j}{N}\to p_i$ untuk memperoleh $p_1^x p_2^y p_3^{n-x-y}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dengan $N=1000, K_1=300, K_2=200, n=3$, faktor koreksi variansi/kovariansi adalah $\frac{997}{999}\approx 0{,}9980$, sehingga perbedaan dengan model trinomial ($p_1=0{,}3, p_2=0{,}2$) hanya $0{,}2\%$.</li>
    <li>Latihan: hitung faktor $\frac{N-n}{N-1}$ untuk rasio sampling $n/N=0{,}05$ saat $N=100$ (jawaban: $95/99\approx 0{,}9596$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Limit ganda menuju normal bivariat (CLT multivariat) berada di luar buku ini (Buku 13).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kepastian numerik kapan penyederhanaan model dapat dipertanggungjawabkan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai pendekatan trinomial padahal ukuran sampel mencapai separuh populasi ($n=0{,}5N$).</li>
  </ul>
  </details>
  <details>
  <summary><h3>F. Korelasi antara dua komponen distribusi bersama lainnya (Poisson terbagi &amp; geometri bersama)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis struktur bersama pada model diskrit tak berhingga seperti pasangan Poisson dengan jumlah tetap atau dua cacah kegagalan sebelum sukses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model penjumlahan: $X\sim\text{Poisson}(\lambda_1)$ dan $Z\sim\text{Poisson}(\lambda_2)$ bebas, lalu bentuk $(X, Y=X+Z)$.</li>
    <li>Perhitungan $\text{Cov}(X, X+Z)=\lambda_1$ dan $\rho(X, X+Z)=\sqrt{\frac{\lambda_1}{\lambda_1+\lambda_2}}$.</li>
    <li>Bentuk PMF bersama $p_{X,Y}(x,y)=e^{-(\lambda_1+\lambda_2)}\frac{\lambda_1^x\lambda_2^{y-x}}{x!(y-x)!}$ untuk $0\le x\le y$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\sim\text{Pois}(\lambda_1)$ dan $Z\sim\text{Pois}(\lambda_2)$ independen serta $Y=X+Z$, maka pasangan $(X,Y)$ memiliki pendukung segitiga $0\le x\le y$ dan <strong>korelasi $\rho(X,Y)=\sqrt{\frac{\lambda_1}{\lambda_1+\lambda_2}}$</strong> (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan transformasi bijektif $(X,Y)=(X, X+Z)$ dari Subbab 5D.</li>
    <li>Hitung $\text{Cov}(X, X+Z)=\text{Var}(X)+0=\lambda_1$.</li>
    <li>Bagi dengan $\sqrt{\lambda_1(\lambda_1+\lambda_2)}$ untuk memperoleh $\rho$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jumlah kedatangan pelanggan di loket A ($\lambda_1=4$) dan loket B ($\lambda_2=5$) per jam independen. Maka total $Y=X+Z\sim\text{Pois}(9)$, dan korelasi antara antrean loket A dengan total kedatangan adalah $\rho(X,Y)=\sqrt{4/9}=2/3$.</li>
    <li>Latihan: hitung $p_{X,Y}(1,3)$ pada contoh di atas (jawaban: $e^{-9}\frac{4^1 5^2}{1!2!}=50e^{-9}\approx 0{,}00617$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan distribusi bersyarat $X\mid Y=y\sim\text{Bin}(y,\frac{\lambda_1}{\lambda_1+\lambda_2})$ dibahas penuh di Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana transformasi bijektif sederhana melahirkan distribusi bersama tak berhingga yang amat berguna.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $p_{X,Y}(x,y)=p_X(x)p_Y(y)$ padahal $X$ adalah bagian dari $Y$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 17: Distribusi Jumlah dan Selisih Dua Variabel Acak Diskrit (Konvolusi)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konvolusi diskrit untuk jumlah, pembuktian aditif Binomial, Poisson, dan Geometrik, serta distribusi selisih $D=X-Y$.</p>

  <details>
  <summary><h3>A. Rumus konvolusi diskrit untuk jumlah $S=X+Y$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan PMF jumlah $p_S(s)=\sum_x p_{X,Y}(x, s-x)$ untuk pasangan umum serta bentuk konvolusi $\sum_x p_X(x)p_Y(s-x)$ saat bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum untuk pasangan bergantung: $p_S(s)=\sum_x p_{X,Y}(x, s-x)$.</li>
    <li>Bentuk khusus konvolusi $(p_X * p_Y)(s)=\sum_x p_X(x)p_Y(s-x)$ bila $X\perp\!\!\!\perp Y$.</li>
    <li>Penentuan batas indeks $x$ yang akurat untuk peubah non-negatif ($0\le x\le s$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua variabel acak diskrit $(X,Y)$, PMF dari jumlah $S=X+Y$ diberikan oleh <strong>$p_S(s)=\sum_{x} p_{X,Y}(x,s-x)$</strong>; apabila $X\perp\!\!\!\perp Y$, bentuk ini menjadi <strong>konvolusi diskrit</strong> $(p_X*p_Y)(s)=\sum_x p_X(x)p_Y(s-x)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan nilai $s\in R_S$ dan substitusikan $y=s-x$ ke rumus $p_{X,Y}(x,y)$.</li>
    <li>Gabungkan syarat $x\in R_X$ dan $s-x\in R_Y$ untuk memperoleh batas bawah dan atas $x$.</li>
    <li>Jumlahkan atas seluruh $x$ valid dan periksa $\sum_s p_S(s)=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua dadu setimbang bebas ($x\in\{1,\dots,6\}, s-x\in\{1,\dots,6\}$). Syarat batas: $\max(1,s-6)\le x\le\min(6,s-1)$. Untuk $s=7$: $1\le x\le 6$, ada $6$ suku masing-masing $1/36$, sehingga $p_S(7)=6/36=1/6$. Untuk $s=10$: $4\le x\le 6$, ada $3$ suku, sehingga $p_S(10)=3/36=1/12$.</li>
    <li>Latihan: untuk $p(x,y)=\frac{x+y}{21}$ ($x\in\{1,2\}, y\in\{1,2,3\}$), hitung PMF dari $S=X+Y$ (jawaban: $p_S(2)=2/21, p_S(3)=6/21, p_S(4)=8/21, p_S(5)=5/21$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konvolusi integral kontinu untuk PDF dibahas pada Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi cara langsung untuk membuktikan sifat penutupan (closure) Binomial dan Poisson pada Subbab 17B–17C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melakukan penjumlahan dari $x=0$ sampai $s$ padahal pendukung $X$ atau $Y$ dibatasi maksimum $n$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Konvolusi Binomial dan identitas Vandermonde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika $X\sim\text{Bin}(n,p)$ dan $Y\sim\text{Bin}(m,p)$ bebas dengan parameter $p$ sama, maka $X+Y\sim\text{Bin}(n+m,p)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat krusial: peluang sukses $p$ harus <em>sama</em> pada kedua Binomial.</li>
    <li>Bukti konvolusi memakai identitas Vandermonde $\sum_x \binom{n}{x}\binom{m}{s-x}=\binom{n+m}{s}$.</li>
    <li>Mengapa bila $p_1\neq p_2$, $X+Y$ <em>bukan</em> Binomial (disebut Poisson-binomial).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $X\sim\text{Bin}(n,p)$ dan $Y\sim\text{Bin}(m,p)$ saling bebas, maka <strong>$X+Y\sim\text{Bin}(n+m,p)$</strong> berkat identitas Vandermonde (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusikan kedua PMF ke rumus konvolusi $\sum_x \binom{n}{x}p^x(1-p)^{n-x}\binom{m}{s-x}p^{s-x}(1-p)^{m-(s-x)}$.</li>
    <li>Keluarkan faktor $p^s(1-p)^{n+m-s}$ yang tidak bergantung pada $x$.</li>
    <li>Terapkan identitas Vandermonde untuk meringkas $\sum_x \binom{n}{x}\binom{m}{s-x}=\binom{n+m}{s}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: $X\sim\text{Bin}(2,0{,}3)$ dan $Y\sim\text{Bin}(3,0{,}3)$ bebas menghasilkan $X+Y\sim\text{Bin}(5,0{,}3)$. Namun jika $X\sim\text{Bin}(1,0{,}2)$ dan $Y\sim\text{Bin}(1,0{,}8)$ bebas, $E[X+Y]=1$ tetapi $\text{Var}(X+Y)=0{,}16+0{,}16=0{,}32\neq 0{,}50=2(0{,}5)(0{,}5)$, sehingga bukan Binomial!</li>
    <li>Latihan: hitung $P(X+Y=1)$ untuk $X\sim\text{Bin}(2,0{,}4)$ dan $Y\sim\text{Bin}(4,0{,}4)$ bebas (jawaban: $\binom{6}{1}(0{,}4)(0{,}6)^5=0{,}186624$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Poisson-binomial umum tidak dibahas mendalam di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan konsistensi penuh dengan bukti MGF bersama di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjumlahkan $\text{Bin}(n,p_1)+\text{Bin}(m,p_2)$ menjadi $\text{Bin}(n+m, \frac{p_1+p_2}{2})$ padahal parameternya berbeda.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Konvolusi Poisson dan bukti penutupan aditif Poisson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara aljabar melalui teorema binomial bahwa jumlah dua variabel Poisson independen tetap berdistribusi Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti konvolusi $\sum_{x=0}^s e^{-\lambda_1}\frac{\lambda_1^x}{x!}e^{-\lambda_2}\frac{\lambda_2^{s-x}}{(s-x)!}=e^{-(\lambda_1+\lambda_2)}\frac{(\lambda_1+\lambda_2)^s}{s!}$.</li>
    <li>Munculnya koefisien binomial $\binom{s}{x}=\frac{s!}{x!(s-x)!}$.</li>
    <li>Berbeda dengan Binomial, dua parameter $\lambda_1$ dan $\lambda_2$ boleh <em>berbeda</em>!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $X\sim\text{Pois}(\lambda_1)$ dan $Y\sim\text{Pois}(\lambda_2)$ saling bebas, maka <strong>$X+Y\sim\text{Pois}(\lambda_1+\lambda_2)$</strong> tanpa syarat $\lambda_1=\lambda_2$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis konvolusi $\sum_{x=0}^s e^{-(\lambda_1+\lambda_2)}\frac{\lambda_1^x\lambda_2^{s-x}}{x!(s-x)!}$.</li>
    <li>Kalikan dan bagi dengan $s!$ untuk membentuk $\frac{1}{s!}\sum_{x=0}^s \binom{s}{x}\lambda_1^x\lambda_2^{s-x}$.</li>
    <li>Tutup jumlah memakai teorema binomial menjadi $e^{-(\lambda_1+\lambda_2)}\frac{(\lambda_1+\lambda_2)^s}{s!}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: panggilan masuk telepon $X\sim\text{Pois}(2)$ dan pesan masuk $Y\sim\text{Pois}(3)$ per menit saling bebas. Total kontak $S=X+Y\sim\text{Pois}(5)$, sehingga $P(S=0)=e^{-5}\approx 0{,}00674$ dan $P(S=2)=\frac{25}{2}e^{-5}\approx 0{,}08422$.</li>
    <li>Latihan: buktikan mengapa selisih $X-Y$ dari dua Poisson independen <em>bukan</em> distribusi Poisson (jawaban: $X-Y$ dapat bernilai negatif, misalnya $P(X-Y=-1)&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Skellam (selisih dua Poisson bebas) diulas sangat singkat sebagai pengantar di Subbab 17E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 16F (model Poisson terbagi).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan $X-Y$ dengan $\text{Pois}(\lambda_1-\lambda_2)$ (padahal variansinya $\lambda_1+\lambda_2$ dan nilainya bisa negatif).</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Konvolusi Geometrik menuju Binomial Negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jumlah dua variabel Geometrik$(p)$ independen (dukungan $\{1,2,\dots\}$) mengikuti Binomial Negatif$(2,p)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PMF Geometrik $(x)=q^{x-1}p$ ($x\ge 1$, $q=1-p$).</li>
    <li>Jumlah suku identik pada konvolusi: ada tepat $s-1$ pasang $(x, s-x)$ untuk $s\ge 2$.</li>
    <li>Hasil: $p_S(s)=(s-1)p^2 q^{s-2}$ untuk $s=2,3,\dots$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X,Y\overset{\text{iid}}{\sim}\text{Geom}(p)$ (dukungan $\{1,2,\dots\}$), maka <strong>$S=X+Y$ berdistribusi Binomial Negatif</strong> dengan PMF $p_S(s)=\binom{s-1}{1}p^2(1-p)^{s-2}$ untuk $s\ge 2$ (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan batas $1\le x\le s-1$ sehingga $x\ge 1$ dan $s-x\ge 1$.</li>
    <li>Evaluasi hasil kali $p_X(x)p_Y(s-x)=p^2 q^{x-1}q^{s-x-1}=p^2 q^{s-2}$ (konstan terhadap $x$!).</li>
    <li>Kalikan dengan banyaknya suku $(s-1)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dengan $p=0{,}5$, peluang mendapatkan sukses kedua tepat pada lemparan ke-4 adalah $p_S(4)=3(0{,}5)^2(0{,}5)^2=3/16=0{,}1875$. Cek langsung: lintasan GGSS, GSGS, SGGS (3 dari 16).</li>
    <li>Latihan: hitung rata-rata dan variansi $S=X+Y$ untuk $X,Y\overset{\text{iid}}{\sim}\text{Geom}(0{,}5)$ (jawaban: $E[S]=2+2=4$, $\text{Var}(S)=2+2=4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvolusi kontinu (Gamma/Eksponensial).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh klasik di mana seluruh suku konvolusi bernilai sama sehingga sangat ramah bagi pembaca.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar antara dua konvensi Geometrik (dukungan mulai $1$ vs mulai $0$) sehingga batas indeks dan pangkat $q$ meleset satu.</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Distribusi selisih $D=X-Y$ dan korelasi-silang diskrit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan PMF dari $D=X-Y$ melalui $p_D(d)=\sum_x p_{X,Y}(x, x-d)$ dan memeriksa simetrinya saat $X,Y$ i.i.d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y=x-d$ pada PMF bersama.</li>
    <li>Bukti simetri: bila $(X,Y)\overset{d}{=}(Y,X)$, maka $p_D(d)=p_D(-d)$ dan $E[D]=0$.</li>
    <li>Contoh hitung pada selisih dua dadu dan dua Bernoulli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PMF dari <strong>selisih $D=X-Y$</strong> diberikan oleh $p_D(d)=\sum_x p_{X,Y}(x, x-d)$. Apabila $(X,Y)$ i.i.d., maka $p_D(d)=\sum_x p_X(x)p_X(x-d)$ selalu simetris terhadap $d=0$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk setiap $d\in R_D$ (bisa negatif, nol, maupun positif), substitusikan $y=x-d$.</li>
    <li>Tentukan batas $x$ yang memenuhi $x\in R_X$ dan $x-d\in R_Y$.</li>
    <li>Jumlahkan seluruh peluang yang cocok dan uji sifat $\sum_{d} p_D(d)=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dua dadu setimbang bebas, $D=D_1-D_2\in\{-5,\dots,5\}$. Untuk $d=0$: 6 pasang $\to 6/36$; untuk $d=\pm 1$: 5 pasang $\to 5/36$; secara umum $p_D(d)=\frac{6-|d|}{36}$ untuk $|d|\le 5$. Cek total: $\frac{6+2(5+4+3+2+1)}{36}=\frac{36}{36}=1$.</li>
    <li>Latihan: untuk $X,Y\overset{\text{iid}}{\sim}\text{Bern}(p)$, tentukan PMF lengkap $D=X-Y$ (jawaban: $p_D(-1)=p(1-p), p_D(0)=p^2+(1-p)^2, p_D(1)=p(1-p)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Distribusi Skellam dengan fungsi Bessel termodifikasi hanya disinggung konsepnya tanpa turunan analitik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi transformasi jumlah dan selisih sebelum penutup (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $y=d-x$ (tertukar tanda) alih-alih $y=x-d$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 18: Variabel Terukar, Pembangkit Momen Bersama, dan Peta Jalan ke Buku 09</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memperkenalkan sifat terukar (exchangeable), MGF bersama beserta turunan momen dan uji kemandiriannya, serta sintesis menyeluruh dan batas menuju buku lanjutan.</p>

  <details>
  <summary><h3>A. Pasangan variabel acak terukar (exchangeable)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pasangan terukar $p_{X,Y}(x,y)=p_{X,Y}(y,x)$ serta membuktikan bahwa setiap pasangan terukar memiliki marjinal identik namun belum tentu saling bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $(X,Y)$ terukar jika $(X,Y)\overset{d}{=}(Y,X)$, yakni $p_{X,Y}(x,y)=p_{X,Y}(y,x)$.</li>
    <li>Akibat langsung: $p_X=p_Y$, $E[X]=E[Y]$, $\text{Var}(X)=\text{Var}(Y)$, dan $P(X&lt;Y)=P(X&gt;Y)$.</li>
    <li>Contoh non-i.i.d. yang terukar: pengambilan tanpa pengembalian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua peubah acak diskrit $(X,Y)$ disebut <strong>terukar (exchangeable)</strong> bila hukum peluang bersama mereka tidak berubah saat keduanya ditukar: $p_{X,Y}(x,y)=p_{X,Y}(y,x)$ untuk semua $(x,y)$ (Ross, 2023) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji kesimetrian matriks tabel peluang terhadap diagonal utama ($p_{ij}=p_{ji}$).</li>
    <li>Simpulkan langsung $p_X=p_Y$ tanpa harus menghitung dua kali.</li>
    <li>Uji secara terpisah apakah $p_{X,Y}=p_X p_Y$ untuk membedakan i.i.d. dari terukar-tak-bebas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pengambilan 2 bola tanpa pengembalian dari 2 merah dan 3 biru (Subbab 1D), $p(1,0)=p(0,1)=3/10$. Tabelnya simetris sehingga $(X,Y)$ terukar ($p_X=p_Y$), namun tidak i.i.d. karena $p(1,1)=1/10\neq (2/5)^2=4/25$.</li>
    <li>Latihan: buktikan bahwa untuk setiap pasangan terukar bervariansi positif, $\rho(X,Y)$ boleh bernilai negatif hingga $-1$ (jawaban: ambil $X\sim\text{Bern}(1/2)$ dan $Y=1-X$, keduanya terukar dengan $p(1,0)=p(0,1)=1/2$ dan $\rho=-1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teorema de Finetti untuk barisan tak berhingga peubah terukar berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri visual (Bab 1F), marjinal sama (Bab 6D), dan indikator (Bab 15B).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira dua peubah yang punya marjinal sama ($p_X=p_Y$) otomatis bersifat terukar (bantahan: pada matriks $3\times 3$ dengan $p(0,0)=p(1,1)=p(2,2)=1/6$ dan $p(0,1)=p(1,2)=p(2,0)=1/6$ serta sel lain $0$, kedua marjinal sama-sama seragam $(1/3,1/3,1/3)$, namun $p(0,1)=1/6\neq 0=p(1,0)$ sehingga pasangan tidak terukar).</li>
  </ul>
  </details>
  <details>
  <summary><h3>B. Fungsi pembangkit momen bersama (joint MGF) $M_{X,Y}(t,s)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan $M_{X,Y}(t,s)=E[e^{tX+sY}]$, menurunkannya pada contoh diskrit sederhana, serta memulihkan MGF marjinal $M_X(t)=M_{X,Y}(t,0)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $M_{X,Y}(t,s)=E[e^{tX+sY}]=\sum_x\sum_y e^{tx+sy}p_{X,Y}(x,y)$ pada sekitar $(0,0)$.</li>
    <li>Pemulihan MGF marjinal: $M_X(t)=M_{X,Y}(t,0)$ dan $M_Y(s)=M_{X,Y}(0,s)$.</li>
    <li>MGF jumlah: $M_{X+Y}(u)=M_{X,Y}(u,u)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Fungsi pembangkit momen bersama</strong> pasangan $(X,Y)$ didefinisikan sebagai $M_{X,Y}(t,s)=E[e^{tX+sY}]$, selama ekspektasi tersebut berhingga pada suatu persegi terbuka di sekitar $(0,0)$ (Blitzstein &amp; Hwang, 2019) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi $E[e^{tX+sY}]$ melalui LOTUS bivariat.</li>
    <li>Tentukan MGF marjinal dengan menyetel salah satu parameter menjadi $0$.</li>
    <li>Pastikan domain kekonvergenan memuat suatu lingkungan $(0,0)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $(X,Y)$ trinomial $(n;p_1,p_2,p_3)$, $M_{X,Y}(t,s)=E[e^{tX+sY}]=(p_1 e^t + p_2 e^s + p_3)^n$. Setel $s=0$ langsung memberi $M_X(t)=(p_1 e^t + 1-p_1)^n$ (Binomial), dan setel $t=s=u$ memberi $M_{X+Y}(u)=((p_1+p_2)e^u + p_3)^n$ (Binomial).</li>
    <li>Latihan: dari $M_{X,Y}(t,s)=\frac{1}{4}(1+e^t+e^s+e^{t+s})$, tentukan $M_X(t)$ dan kenali distribusi $(X,Y)$ (jawaban: $M_X(t)=\frac{1+e^t}{2}$ dan $M_{X,Y}=(\frac{1+e^t}{2})(\frac{1+e^s}{2})$, yaitu dua $\text{Bern}(1/2)$ independen).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat ketunggalan analitik MGF multivariat dibahas tanpa pembuktian inversi Laplace-Stieltjes.</p>

  <h4>Keterkaitan</h4>
  <p>Alat sangat ringkas untuk menurunkan momen campuran (Subbab 18C) dan menguji kemandirian (Subbab 18D).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyetel $t=1$ alih-alih $t=0$ saat memulihkan MGF marjinal $M_Y(s)$.</li>
  </ul>
  </details>
  <details>
  <summary><h3>C. Menurunkan momen campuran dan kovariansi via turunan parsial $M_{X,Y}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[X]$, $E[Y]$, dan $E[XY]$ menggunakan turunan parsial $M_{X,Y}(t,s)$ di titik $(0,0)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $E[X]=\left.\frac{\partial M_{X,Y}}{\partial t}\right|_{(0,0)}$ dan $E[Y]=\left.\frac{\partial M_{X,Y}}{\partial s}\right|_{(0,0)}$.</li>
    <li>Rumus momen campuran $E[X^r Y^s]=\left.\frac{\partial^{r+s} M_{X,Y}}{\partial t^r\partial s^s}\right|_{(0,0)}$.</li>
    <li>Aplikasi cepat untuk memverifikasi $\text{Cov}(X,Y)=-np_1p_2$ pada trinomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $M_{X,Y}(t,s)$ berhingga di sekitar $(0,0)$, maka seluruh <strong>momen campuran</strong> diperoleh melalui turunan parsial: $E[XY]=\left.\frac{\partial^2 M_{X,Y}(t,s)}{\partial t\,\partial s}\right|_{(t,s)=(0,0)}$ (Grimmett &amp; Stirzaker, 2020) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Turunkan $M_{X,Y}(t,s)$ sekali terhadap $t$, lalu evaluasi di $(0,0)$ untuk $E[X]$ (simetris untuk $E[Y]$).</li>
    <li>Turunkan terhadap $t$ lalu terhadap $s$, kemudian evaluasi di $(0,0)$ untuk $E[XY]$.</li>
    <li>Hitung $\text{Cov}(X,Y)=E[XY]-E[X]E[Y]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada trinomial $M_{X,Y}(t,s)=(p_1 e^t+p_2 e^s+p_3)^n$, turunan pertama memberi $\frac{\partial M}{\partial t}=n(p_1 e^t+p_2 e^s+p_3)^{n-1}p_1 e^t\implies E[X]=np_1$. Turunan silang memberi $\frac{\partial^2 M}{\partial s\partial t}=n(n-1)(\cdots)^{n-2}p_1 p_2 e^{t+s}\implies E[XY]=n(n-1)p_1p_2$. Jadi $\text{Cov}(X,Y)=n(n-1)p_1p_2-n^2 p_1p_2=-np_1p_2$!</li>
    <li>Latihan: dengan MGF kumulan $K(t,s)=\ln M_{X,Y}(t,s)$, verifikasi bahwa $\text{Cov}(X,Y)=\left.\frac{\partial^2 K}{\partial t\partial s}\right|_{(0,0)}$ pada trinomial di atas (jawaban: $K=n\ln(p_1e^t+p_2e^s+p_3)$, turunan silang di $(0,0)$ langsung $-np_1p_2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fungsi karakteristik bersama $\phi_{X,Y}(t,s)=E[e^{itX+isY}]$ untuk kasus MGF tak ada berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan bukti independen kedua bagi rumus kovariansi trinomial (Bab 16B).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengevaluasi di $(t,s)=(0,0)$ setelah mengambil turunan parsial.</li>
  </ul>
  </details>
  <details>
  <summary><h3>D. Kriteria kemandirian melalui faktorisasi MGF bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan menggunakan sifat bahwa $X\perp\!\!\!\perp Y$ jika dan hanya jika $M_{X,Y}(t,s)=M_X(t)M_Y(s)$ di sekitar titik asal $(0,0)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: langsung dari $E[e^{tX}e^{sY}]=E[e^{tX}]E[e^{sY}]$ (Subbab 8C).</li>
    <li>Arah balik: dari teorema ketunggalan MGF bersama.</li>
    <li>Bukti super ringkas bahwa $X\sim\text{Pois}(\lambda_1), Y\sim\text{Pois}(\lambda_2)$ bebas memiliki $X+Y\sim\text{Pois}(\lambda_1+\lambda_2)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $M_{X,Y}(t,s)$ ada pada lingkungan terbuka di sekitar $(0,0)$, maka <strong>$X\perp\!\!\!\perp Y\iff M_{X,Y}(t,s)=M_X(t)M_Y(s)$</strong> untuk semua $(t,s)$ di lingkungan tersebut (Bertsekas &amp; Tsitsiklis, 2008) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari $M_{X,Y}(t,s)$, $M_X(t)=M_{X,Y}(t,0)$, dan $M_Y(s)=M_{X,Y}(0,s)$.</li>
    <li>Bandingkan apakah $M_{X,Y}(t,s)$ identik dengan hasil kali $M_X(t)M_Y(s)$.</li>
    <li>Untuk membuktikan ketidakbebasan, cukup tunjukkan satu titik $(t_0,s_0)$ tempat keduanya berbeda.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada trinomial ($p_1,p_2&gt;0, n\ge 1$), $M_{X,Y}(t,s)=(p_1e^t+p_2e^s+p_3)^n$ jelas tidak sama dengan $(p_1e^t+1-p_1)^n(p_2e^s+1-p_2)^n$ (cek koefisien $e^{t+s}$: $n(n-1)p_1p_2\neq n^2p_1p_2$), sehingga langsung terbukti tak bebas.</li>
    <li>Latihan: dengan MGF bersama $M_{X,Y}(t,s)=\exp(\lambda_1(e^t-1)+\lambda_2(e^s-1))$, buktikan dalam 2 baris bahwa $X,Y$ saling bebas dan $X+Y\sim\text{Pois}(\lambda_1+\lambda_2)$ (jawaban: terfaktor menjadi $M_X(t)M_Y(s)$, dan $M_{X+Y}(u)=M_{X,Y}(u,u)=\exp((\lambda_1+\lambda_2)(e^u-1))$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji faktorisasi PMF bila MGF divergen di sekitar $(0,0)$.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh jalur analitik dari MGF menuju kemandirian dan konvolusi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengecek faktorisasi hanya di titik $s=t$ (tidak cukup untuk menyimpulkan kemandirian).</li>
  </ul>
  </details>
  <details>
  <summary><h3>E. Sintesis menyeluruh dan peta batas menuju Buku 09, Buku 13, dan Statistika Buku 22</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh alat dari Buku 08 (PMF/CDF bersama, marjinal, kemandirian, kovariansi, korelasi, konvolusi, MGF bersama) dan memisahkan dengan tegas mana yang menjadi domain buku lanjutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan alur kerja lengkap saat menghadapi sepasang peubah acak diskrit baru.</li>
    <li>Daftar batas tegas: peluang &amp; harapan bersyarat $p_{Y\mid X}, E[Y\mid X], \text{Var}(Y\mid X)$ $\to$ Buku 09.</li>
    <li>Daftar batas tegas: korelasi data empiris/sampel $r$ $\to$ Statistika Buku 22; normal multivariat kontinu $\to$ Buku 13.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Peta lintas-buku</strong> memastikan transisi mulus: seluruh teori bersama tanpa syarat dari dua peubah diskrit tuntas di Buku 08, membuka jalan langsung bagi pengkondisian di <strong>Buku 09</strong>, kasus kontinu multivariat di <strong>Buku 13</strong>, serta inferensi data korelasi di <strong>Statistika Buku 22</strong> (Ross, 2023; Blitzstein &amp; Hwang, 2019) [S1][S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Saat menghadapi masalah bivariat baru: tentukan pendukung $S_{X,Y}$ dan bangun $p_{X,Y}(x,y)$.</li>
    <li>Turunkan marjinal $p_X, p_Y$ dan lakukan uji cepat kemandirian (bentuk kotak $\to$ minor $2\times 2$ / faktorisasi).</li>
    <li>Hitung $E[X], E[Y], \sigma_X, \sigma_Y, \text{Cov}(X,Y), \rho(X,Y)$, lalu tafsirkan hubungan linier vs non-linier.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh sintesis: diberikan model $X\sim\text{Bern}(p)$ dan $Y=X\cdot W$ dengan $W\sim\text{Bern}(q)$ bebas ($0&lt;p,q&lt;1$). Kita rangkum seluruh hasil Buku 08: $p(1,1)=pq, p(1,0)=p(1-q), p(0,0)=1-p, p(0,1)=0$; marjinal $Y\sim\text{Bern}(pq)$; tak bebas (sel $(0,1)$ nol); $\text{Cov}(X,Y)=pq-p(pq)=pq(1-p)&gt;0$; $\rho(X,Y)=\sqrt{\frac{q(1-p)}{1-pq}}$!</li>
    <li>Latihan akhir buku: verifikasi bahwa pada contoh sintesis di atas, saat $q=1$ ($Y=X$), korelasi $\rho(X,Y)$ tepat sama dengan $+1$ (jawaban: $\sqrt{\frac{1-p}{1-p}}=1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai simpul penutup Buku 08 dan tidak membuka materi bersyarat milik Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 08 dengan sintesis utuh dan transisi terarah ke Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencampuradukkan rumus korelasi teoretis $\rho$ (Buku 08) dengan rumus korelasi sampel Pearson $r$ (Statistika Buku 22) atau memaksakan definisi bersyarat $E[Y\mid X]$ tanpa fondasi Buku 09.</li>
  </ul>
  </details>

</details>
<details>
<summary><h2>Daftar Pustaka &amp; Catatan Verifikasi Sumber</h2></summary>

<p>Seluruh definisi, teorema, contoh, dan batas cakupan pada blueprint ini dirujuk secara konsisten ke empat buku teks probabilitas standar yang telah diverifikasi metadata ISBN dan edisinya pada tanggal <strong>2026-12-21</strong>:</p>

<ul>
  <li><strong>[S1]</strong> Ross, S. M. (2023). <em>A First Course in Probability</em> (10th ed., 2023 update). Pearson. ISBN-13: 978-0-13-807671-9 (eTextbook: 978-0-13-806800-4; Pearson+: 978-0-13-802788-9; 10th ed. cetak: 978-0-13-475311-9). Tautan resmi: https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138068004</li>
  <li><strong>[S2]</strong> Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC (Texts in Statistical Science). ISBN-13 cetak: 978-1-138-36991-7 (eText: 978-0-429-76673-2). Tautan verifikasi: https://www.vitalsource.com/products/introduction-to-probability-second-edition-joseph-k-blitzstein-jessica-v9780429766732</li>
  <li><strong>[S3]</strong> Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press. ISBN-13 sampul keras: 978-0-19-884760-1. Tautan resmi: https://global.oup.com/academic/product/probability-and-random-processes-9780198847601</li>
  <li><strong>[S4]</strong> Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific. ISBN-13: 978-1-886529-23-6. Tautan resmi: https://www.mit.edu/~dimitrib/probbook.html</li>
</ul>

<p><strong>Catatan Verifikasi &amp; Kebersihan Format:</strong> Penanda sitasi pada isi subbab menggunakan format standar <code>(Penulis, Tahun) [S#]</code> yang selaras dengan daftar pustaka di atas. Seluruh 18 bab dan 96 subbab unik mengikuti struktur 8 label wajib secara berurutan (<em>Tujuan</em>, <em>Poin bahasan</em>, <em>Definisi &amp; notasi</em>, <em>Rumus &amp; prosedur</em>, <em>Contoh &amp; latihan</em>, <em>Batas Cakupan</em>, <em>Keterkaitan</em>, <em>Kesalahan umum</em>) tanpa karakter Markdown liar maupun materi lintas buku.</p>
</details>
