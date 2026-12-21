<h1>Dua Variabel Acak Kontinu: Bersama, Bersyarat, dan Multivariat</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas teori dan penerapan dua variabel acak kontinu serta pengantar vektor normal multivariat: densitas bersama, densitas marjinal, kebebasan, densitas dan harapan bersyarat, kovariansi dan korelasi, daerah integrasi bidang, normal bivariat dan matriks kovariansi, penaksiran peluang bersama, tabel diskretisasi marjinal-bersyarat, kajian kasus keandalan dua komponen Marshall-Olkin, serta transformasi dua peubah dengan determinan Jacobian. Buku ini tidak membahas pembuktian formal Hukum Bilangan Besar dan Teorema Limit Pusat (Buku 14), inferensi parametrik multivariat lanjutan, simulasi Monte Carlo, maupun teori ukuran Lebesgue.</p>

<h2>Daftar Bab Buku 13</h2>
<ol>
<li>Bab 1: Gagasan dua peubah kontinu</li>
<li>Bab 2: Densitas bersama</li>
<li>Bab 3: Densitas marjinal</li>
<li>Bab 4: Peubah saling bebas</li>
<li>Bab 5: Densitas bersyarat</li>
<li>Bab 6: Harapan bersyarat kontinu</li>
<li>Bab 7: Harapan dan varian bersama</li>
<li>Bab 8: Kovariansi dan korelasi teori</li>
<li>Bab 9: Daerah integrasi bersama</li>
<li>Bab 10: Pengantar normal bivariat</li>
<li>Bab 11: Normal multivariat dan matriks kovariansi</li>
<li>Bab 12: Kesalahan umum dua peubah kontinu</li>
<li>Bab 13: Latihan densitas bersama</li>
<li>Bab 14: Latihan bersyarat kontinu</li>
<li>Bab 15: Soal cerita dua komponen seri</li>
<li>Bab 16: Menaksir peluang bersama</li>
<li>Bab 17: Tabel marjinal dan bersyarat</li>
<li>Bab 18: Kajian kasus ketahanan dua bagian alat</li>
<li>Bab 19: Transformasi dua peubah dan Jacobian</li>
<li>Bab 20: Daftar periksa induk dan jembatan ke Buku 14</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan dua peubah kontinu</h2></summary>
<p><strong>Catatan:</strong> Memperluas ruang sampel satu dimensi ke pasangan terurut (X, Y) pada bidang R^2 beserta konsep volume peluang.</p>
  <details>
  <summary><h3>A. Dari garis bilangan real ke bidang dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa dua pengukuran serentak membutuhkan model vektor acak (X, Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kejadian satu variabel dari kejadian gabungan dua variabel kontinu pada bidang $\mathbb{R}^2$.</p>
  <h4>Poin bahasan</h4><p>Pasangan terurut $(X, Y): \Omega \to \mathbb{R}^2$; contoh tinggi dan berat badan, suhu dan kelembapan, serta masa pakai dua komponen; daerah kejadian $R \subseteq \mathbb{R}^2$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor acak kontinu dua dimensi $(X, Y)$ yang mengambil nilai pada bidang real.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kejadian gabungan ditulis $\{(X, Y) \in R\}$ untuk suatu daerah terukur $R \subseteq \mathbb{R}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian dua komponen mesin dengan umur $X$ dan $Y$ (jam), kejadian sistem seri bertahan lebih dari 100 jam adalah daerah kuadran kanan atas $\{(x, y) : x > 100 \text{ dan } y > 100\}$. Latihan: sketsakan daerah kejadian $\{X + Y \le 10\}$ untuk $X, Y \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori ukuran Borel pada $\mathbb{R}^2$ cukup disebut sebagai prasyarat latar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung jembatan Bab 19 dari Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memodelkan dua besaran yang saling berkaitan hanya dengan menyimpan $f_X(x)$ dan $f_Y(y)$ secara terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Peluang sebagai volume di bawah permukaan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analogi luas (1D) menjadi volume (2D) untuk menghitung P((X, Y) in R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti geometris $P((X, Y) \in R)$ sebagai volume di bawah permukaan $z = f_{X,Y}(x, y)$ di atas alas $R$.</p>
  <h4>Poin bahasan</h4><p>Ketinggian permukaan menyatakan kerapatan bersama per satuan luas; peluang sebuah titik atau garis berketebalan nol bernilai nol [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan densitas bersama $z = f_{X,Y}(x, y)$ bersatuan $(\text{satuan } X \cdot \text{satuan } Y)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P((X, Y) \in R) = \iint_R f_{X,Y}(x, y)\,dx\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan kontinu $(X, Y)$, garis lurus $Y = X$ memiliki luas dua dimensi nol sehingga $P(Y = X) = 0$. Namun kejadian $P(Y > X)$ mencakup setengah bidang dan dapat memiliki peluang positif besar. Latihan: sebutkan satuan $f_{X,Y}(x, y)$ jika $X$ dalam meter dan $Y$ dalam detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila pasangan mengandung komponen diskrit atau massa terkonsentrasi pada satu kurva.</p>
  <h4>Keterkaitan</h4><p>Merupakan perluasan alami Bab 3 (Peluang sebagai luas) pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang $P(X = 1, Y = 2) = f_{X,Y}(1, 2)$.</p>
  </details>
  <details>
  <summary><h3>C. Dukungan persegi panjang versus dukungan tidak persegi panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bentuk alas dukungan R tempat f_{X,Y}(x,y) > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dukungan produk (persegi panjang) dari dukungan terikat seperti segitiga, lingkaran, atau trapesium.</p>
  <h4>Poin bahasan</h4><p>Dukungan persegi panjang $[a, b] \times [c, d]$ memungkinkan batas integral konstan; dukungan terikat (misal $0 \le x \le y \le 1$) memicu ketergantungan otomatis antara $X$ dan $Y$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dukungan bersama $\mathcal{S}_{X,Y} = \{(x, y) \in \mathbb{R}^2 : f_{X,Y}(x, y) > 0\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri cepat ketidakbebasan: jika $\mathcal{S}_{X,Y}$ bukan persegi panjang (atau hasil kali Cartesian), maka $X$ dan $Y$ pasti tidak saling bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan $(X, Y)$ seragam pada segitiga $0 \le x \le y \le 1$ tidak mungkin independen karena mengetahui $X = 0,8$ langsung membatasi $Y$ harus berada di $[0,8; 1]$. Latihan: apakah dukungan cakram $x^2 + y^2 \le 1$ merupakan persegi panjang?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan kurva batas umum di luar poligon dan lingkaran sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan identifikasi batas integral pada Bab 3 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dukungan persegi panjang otomatis menjamin independensi (masih harus dicek faktorisasi rumusnya!).</p>
  </details>
  <details>
  <summary><h3>D. Fungsi sebaran kumulatif bersama F(x, y)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan CDF dua dimensi sebagai peluang sudut kiri-bawah {X <= x, Y <= y}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang persegi panjang $[a, b] \times [c, d]$ dari $F_{X,Y}$ memakai prinsip inklusi-eksklusi empat sudut.</p>
  <h4>Poin bahasan</h4><p>Definisi $F(x, y) = P(X \le x, Y \le y)$; batas $F(-\infty, y) = F(x, -\infty) = 0$ dan $F(\infty, \infty) = 1$; hubungan turunan campuran $f(x, y) = \frac{\partial^2 F}{\partial x\,\partial y}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF bersama (joint CDF) $F_{X,Y}(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \lt X \le b, c \lt Y \le d) = F(b, d) - F(a, d) - F(b, c) + F(a, c)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $F(x, y) = (1 - e^{-x})(1 - e^{-y})$ untuk $x, y \ge 0$, maka turunan campuran memberi $f(x, y) = e^{-x}e^{-y} = e^{-(x+y)}$. Untuk $a=0, b=1, c=0, d=1$: $P(0 \le X \le 1, 0 \le Y \le 1) = (1 - e^{-1})^2 \approx 0,3996$. Latihan: buktikan mengapa suku $+F(a, c)$ harus ditambahkan kembali.</p>
  <h4>Batas Cakupan</h4><p>Tidak semua fungsi $F(x, y)$ yang tak turun terhadap tiap variabel secara terpisah merupakan CDF sah; harus memenuhi syarat non-negatif empat sudut!</p>
  <h4>Keterkaitan</h4><p>Memperluas CDF satu dimensi dari Buku 12 Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(a \le X \le b, c \le Y \le d) = F(b, d) - F(a, c)$ yang mengabaikan dua sudut lainnya.</p>
  </details>
  <details>
  <summary><h3>E. Peta konsep hubungan bersama, marjinal, dan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga pandangan utama atas pasangan (X, Y) yang dipelajari pada Bab 2 sampai Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur konversi dari PDF bersama ke PDF marjinal, PDF bersyarat, dan kembali lagi ke PDF bersama.</p>
  <h4>Poin bahasan</h4><p>Bersama $f_{X,Y}$ memuat seluruh informasi; marjinal $f_X, f_Y$ diperoleh lewat integrasi; bersyarat $f_{Y \mid X}$ diperoleh lewat pembagian; rekonstruksi $f_{X,Y} = f_X f_{Y \mid X}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga informasi distribusi dua variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)} \iff f_{X,Y}(x, y) = f_X(x) f_{Y \mid X}(y \mid x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pemodelan cuaca, kita bisa mengukur suhu $X$ dan memperkirakan curah hujan $Y$ lewat $f_{Y \mid X}(y \mid x)$, lalu menggabungkannya dengan sebaran suhu $f_X(x)$ untuk membangun model bersama $f_{X,Y}(x, y)$. Latihan: tuliskan aturan Bayes versi kontinu untuk $f_{X \mid Y}(x \mid y)$.</p>
  <h4>Batas Cakupan</h4><p>Menjadi peta jalan konseptual sebelum penurunan teknis di Bab 2 hingga Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh bagian pertama Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira informasi tentang kedua marjinal saja sudah cukup untuk memulihkan densitas bersama tanpa informasi ketergantungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Densitas bersama</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan aksioma validitas PDF bersama f_{X,Y}(x,y), cara mencari konstanta normalisasi dengan integral ganda, dan kasus seragam 2D.</p>
  <details>
  <summary><h3>A. Aksioma validitas PDF bersama dan normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa f(x,y) >= 0 dan integral ganda seluruh bidang sama dengan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan konstanta normalisasi $c$ agar fungsi kernel $g(x, y)$ menjadi PDF bersama yang sah.</p>
  <h4>Poin bahasan</h4><p>Syarat $f(x, y) \ge 0$; syarat $\iint_{\mathbb{R}^2} f(x, y)\,dx\,dy = 1$; penentuan urutan integral termudah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF bersama (joint PDF) $f_{X,Y}(x, y)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$c = \left(\iint_{\mathcal{S}_{X,Y}} g(x, y)\,dx\,dy\right)^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $g(x, y) = x + y$ pada $[0, 1] \times [0, 1]$: $\int_0^1 \int_0^1 (x+y)\,dx\,dy = \int_0^1 (0,5 + y)\,dy = 0,5 + 0,5 = 1$, sehingga $c = 1$ dan $f(x,y) = x + y$ sudah sah! Latihan: cari konstanta $c$ untuk $g(x, y) = xy$ pada segitiga $0 \le x \le y \le 1$.</p>
  <h4>Batas Cakupan</h4><p>Teorema Fubini/Tonelli menjamin urutan integrasi boleh ditukar karena $f(x, y) \ge 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung normalisasi satu dimensi pada Buku 12 Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa $g(x, y) \ge 0$ di seluruh daerah dukungan sebelum mencari $c$.</p>
  </details>
  <details>
  <summary><h3>B. Sebaran seragam dua dimensi pada daerah R</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan titik acak yang mendarat merata pada persegi, segitiga, atau lingkaran berluas positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan PDF seragam 2D $f(x,y) = 1/\mathrm{Luas}(R)$ dan menghitung peluang sebagai rasio luas.</p>
  <h4>Poin bahasan</h4><p>Rumus konstanta $1/\mathrm{Luas}(R)$; peluang subdaerah $A \subseteq R$ adalah $\mathrm{Luas}(A)/\mathrm{Luas}(R)$; aplikasi masalah pertemuan dua orang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran Uniform 2D pada daerah terbatas $R$ dengan $0 \lt \mathrm{Luas}(R) \lt \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{X,Y}(x, y) = \frac{1}{\mathrm{Luas}(R)}$ untuk $(x, y) \in R$, dan $P((X, Y) \in A) = \frac{\mathrm{Luas}(A \cap R)}{\mathrm{Luas}(R)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua teman berjanji bertemu antara pukul 12.00 dan 13.00 secara acak bebas ($[0, 60] \times [0, 60]$ menit, luas 3600). Jika masing-masing hanya menunggu 15 menit, daerah bertemu $|X - Y| \le 15$ memiliki dua segitiga sudut tak bertemu masing-masing beralas dan bertinggi 45, sehingga $P(|X - Y| \le 15) = 1 - \frac{45^2}{3600} = 1 - \frac{2025}{3600} = 0,4375$. Latihan: hitung ulang jika batas tunggu diperpanjang ke 20 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada distribusi seragam sah pada seluruh bidang $\mathbb{R}^2$ karena luasnya tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menyambung Uniform 1D dari Buku 12 Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang $|X - Y| \le 15$ adalah $15/60 = 0,25$ (mengabaikan dua dimensi bidang pertemuan).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung peluang daerah irisan dengan integral lipat dua</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan PDF bersama di atas subdaerah seperti {X + Y <= 1} atau {X < Y}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun batas integral dalam dan luar yang tepat untuk menghitung $P((X, Y) \in A)$.</p>
  <h4>Poin bahasan</h4><p>Langkah wajib: gambar sketsa $A \cap \mathcal{S}_{X,Y}$; tentukan garis batas bawah dan atas; evaluasi integral dalam dahulu baru luar [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Integral berulang (iterated integral) untuk peluang bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A) = \int_a^b \left(\int_{g_1(x)}^{g_2(x)} f_{X,Y}(x, y)\,dy\right) dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x, y) = x + y$ pada $[0,1]^2$, peluang $P(X \lt Y) = \int_0^1 \int_x^1 (x+y)\,dy\,dx = \int_0^1 (x - x^2 + \frac{1 - x^2}{2})\,dx = \frac{1}{2} - \frac{1}{3} + \frac{1}{2} - \frac{1}{6} = 0,5$. Hasil 0,5 langsung masuk akal karena $f(x, y) = x + y$ simetris terhadap $x$ dan $y$! Latihan: hitung $P(X + Y \le 1)$ untuk PDF yang sama.</p>
  <h4>Batas Cakupan</h4><p>Bila daerah tidak sederhana secara vertikal maupun horizontal, daerah harus dipecah menjadi beberapa bagian.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik utama bagi Bab 9 (Daerah integrasi bersama).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan variabel batas (seperti $x$) di integral paling luar.</p>
  </details>
  <details>
  <summary><h3>D. Eksponensial ganda dan model bersama positif</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan bentuk PDF bersama pada kuadran pertama [0, inf) x [0, inf).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi integral tak wajar PDF bersama pada kuadran pertama seperti $f(x,y) = e^{-x-y}$ atau $f(x,y) = 2e^{-x-2y}$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan faktor saat integral pada $[0, \infty)^2$; peluang perbandingan $P(X \lt Y) = \frac{\lambda_1}{\lambda_1 + \lambda_2}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas bersama dua peubah Eksponensial bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x, y) = \lambda_1 \lambda_2 e^{-\lambda_1 x - \lambda_2 y}$ ($x, y \ge 0$): $P(X \lt Y) = \frac{\lambda_1}{\lambda_1 + \lambda_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $X \sim \mathrm{Exp}(1)$ dan $Y \sim \mathrm{Exp}(3)$ bebas, maka $P(X \lt Y) = \int_0^{\infty} \int_x^{\infty} 3e^{-x-3y}\,dy\,dx = \int_0^{\infty} e^{-4x}\,dx = \frac{1}{4}$. Latihan: hitung $P(X + Y \le 1)$ untuk $f(x, y) = e^{-x-y}$ ($x, y \ge 0$).</p>
  <h4>Batas Cakupan</h4><p>Untuk model ketergantungan dua komponen Eksponensial (seperti Marshall-Olkin), perlu tambahan komponen massa di diagonal.</p>
  <h4>Keterkaitan</h4><p>Membuktikan secara langsung rumus $P(T_1 \lt T_2)$ dari Buku 12 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $P(X \lt Y) = 0,5$ walau laju $\lambda_1 \ne \lambda_2$.</p>
  </details>
  <details>
  <summary><h3>E. Menemukan PDF bersama dari CDF bersama lewat turunan parsial</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan turunan parsial campuran terhadap x lalu y pada CDF bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $f_{X,Y}(x, y) = \frac{\partial^2 F}{\partial x\,\partial y}$ dan memeriksa konsistensi batas dukungannya.</p>
  <h4>Poin bahasan</h4><p>Komutativitas turunan parsial Clairaut; contoh $F(x,y) = (1 - e^{-x})(1 - e^{-y})$ dan kopula sederhana $F(x,y) = xy(1 + \alpha(1-x)(1-y))$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Operator turunan parsial campuran orde kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{X,Y}(x, y) = \frac{\partial^2}{\partial x\,\partial y} F_{X,Y}(x, y)$ pada daerah interior dukungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(x, y) = xy(1 + 0,5(1-x)(1-y))$ pada $[0,1]^2$ (kopula FGM): $\frac{\partial F}{\partial x} = y + 0,5y(1-y)(1-2x)$, lalu $\frac{\partial^2 F}{\partial y\,\partial x} = 1 + 0,5(1-2x)(1-2y)$. Perhatikan nilainya selalu di $[0,5; 1,5] \ge 0$ dan marjinalnya tetap Uniform(0,1)! Latihan: cek integral ganda $f(x, y)$ ini di $[0,1]^2$.</p>
  <h4>Batas Cakupan</h4><p>Teori kopula umum (teorema Sklar) dibahas pada buku lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1 Subbab D dan akan digunakan pada Bab 4 untuk membuktikan contoh tak bebas bermarjinal seragam.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan hanya terhadap $x$ saja lalu melupakan turunan terhadap $y$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Densitas marjinal</h2></summary>
<p><strong>Catatan:</strong> Menurunkan distribusi satu peubah acak f_X(x) dan f_Y(y) dari PDF bersama dengan meminggirkan (mengintegralkan keluar) variabel lain.</p>
  <details>
  <summary><h3>A. Prinsip marginalisasi: mengintegralkan keluar variabel lain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti f_X(x) = integral f_{X,Y}(x,y) dy sebagai proyeksi massa ke sumbu x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung PDF marjinal $f_X(x)$ dan $f_Y(y)$ dari PDF bersama pada dukungan persegi panjang.</p>
  <h4>Poin bahasan</h4><p>Proyeksi volume ke satu sumbu; verifikasi bahwa hasil marjinal selalu memenuhi aksioma PDF 1D (non-negatif, integral 1) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF marjinal $f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy$ dan $f_Y(y) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_X(x) = \int_{y_{\min}(x)}^{y_{\max}(x)} f_{X,Y}(x, y)\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x, y) = x + y$ di $[0,1]^2$: $f_X(x) = \int_0^1 (x+y)\,dy = x + 0,5$ untuk $0 \le x \le 1$ (cek: $\int_0^1 (x+0,5)\,dx = 1$). Dengan simetri, $f_Y(y) = y + 0,5$ untuk $0 \le y \le 1$. Latihan: cari kedua marjinal untuk $f(x, y) = 4xy$ di $[0,1]^2$.</p>
  <h4>Batas Cakupan</h4><p>Marjinal tidak boleh menyisakan variabel yang telah diintegralkan keluar ($f_X(x)$ hanya bergantung pada $x$).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 dan menjadi prasyarat uji independensi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan huruf $y$ tetap tertulis di dalam rumus akhir $f_X(x)$.</p>
  </details>
  <details>
  <summary><h3>B. Marginalisasi pada dukungan segitiga dan terikat</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa batas integral marjinal bergantung pada nilai x atau y yang sedang ditahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas integral yang tepat saat meminggirkan PDF bersama pada dukungan segitiga $0 \le x \le y \le 1$.</p>
  <h4>Poin bahasan</h4><p>Tahan $x$ tetap, tarik garis vertikal memotong dukungan untuk membaca batas $y$; tahan $y$ tetap, tarik garis horizontal untuk membaca batas $x$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan garis penampang vertikal dan horizontal pada $\mathcal{S}_{X,Y}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dukungan $0 \le x \le y \le 1$: $f_X(x) = \int_x^1 f(x, y)\,dy$ dan $f_Y(y) = \int_0^y f(x, y)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Uniform 2D pada segitiga $0 \le x \le y \le 1$ (luas $1/2$, jadi $f(x, y) = 2$): $f_X(x) = \int_x^1 2\,dy = 2(1-x)$ ($0 \le x \le 1$) dan $f_Y(y) = \int_0^y 2\,dx = 2y$ ($0 \le y \le 1$). Perhatikan keduanya bukan Uniform lagi! Latihan: cari kedua marjinal untuk Uniform pada $x + y \le 1, x,y \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Jika dukungan berbentuk cakram $x^2 + y^2 \le 1$, batasnya memuat akar $\pm\sqrt{1-x^2}$.</p>
  <h4>Keterkaitan</h4><p>Akan langsung dipakai untuk menghitung PDF bersyarat di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas $[0, 1]$ untuk $y$ pada segitiga $0 \le x \le y \le 1$ padahal $y$ harus $\ge x$.</p>
  </details>
  <details>
  <summary><h3>C. Marjinal dari CDF bersama lewat limit tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menemukan F_X(x) dengan mendorong variabel lain ke +inf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung CDF marjinal $F_X(x) = \lim_{y \to \infty} F_{X,Y}(x, y)$ dan memverifikasi turunannya cocok dengan $f_X(x)$.</p>
  <h4>Poin bahasan</h4><p>Karena $\{X \le x, Y \lt \infty\} = \{X \le x\}$, substitusi batas atas dukungan $y$ langsung memulihkan $F_X(x)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF marjinal dari CDF bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F_X(x) = \lim_{y \to \infty} F_{X,Y}(x, y)$ dan $F_Y(y) = \lim_{x \to \infty} F_{X,Y}(x, y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $F(x, y) = (1 - e^{-x})(1 - e^{-y})$ ($x, y \ge 0$), saat $y \to \infty$ diperoleh $F_X(x) = 1 - e^{-x}$ (yaitu $\mathrm{Exp}(1)$). Pada kopula FGM $F(x, y) = xy(1 + 0,5(1-x)(1-y))$ di $[0,1]^2$, saat $y = 1$ diperoleh $F_X(x) = x$. Latihan: cari $F_Y(y)$ untuk keduanya.</p>
  <h4>Batas Cakupan</h4><p>Hanya substitusi $y = y_{\max}$ (bukan $y = 0$!).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $F_X(x) = F_{X,Y}(x, 0)$ yang justru selalu bernilai 0.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa marjinal sama tidak berarti distribusi bersama sama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh dua pasangan (X, Y) dengan marjinal identik Uniform(0,1) tetapi struktur ketergantungan bertolak belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa mengetahui $f_X$ dan $f_Y$ saja tidak cukup untuk mengetahui peluang gabungan seperti $P(X + Y \le 1)$.</p>
  <h4>Poin bahasan</h4><p>Pasangan 1 (independen): $f(x, y) = 1$; Pasangan 2 (kopula FGM): $f(x, y) = 1 + 0,5(1-2x)(1-2y)$; keduanya bermarjinal Uniform(0,1) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketunggalan parsial marjinal versus struktur dependensi bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Marjinal sama ($f_X, f_Y$) namun $f_{X,Y}^{(1)} \ne f_{X,Y}^{(2)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan kasus ekstrem $Y = X$ dan $Y = 1 - X$ untuk $X \sim \mathrm{Uniform}(0,1)$ keduanya mempunyai marjinal Uniform(0,1), tetapi yang pertama berkorelasi $+1$ dan yang kedua $-1$! Latihan: bandingkan $P(X + Y \le 1)$ untuk kasus $Y = X$ (hasil $0,5$) dan kasus $Y = 1 - X$ (hasil $1,0$).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi keluarga kopula umum untuk menggabungkan marjinal berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan motivasi kuat untuk mempelajari kovariansi dan korelasi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dua perusahaan berdistribusi return sama pasti memiliki risiko portofolio gabungan yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan dukungan dan konsistensi hasil marjinal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan cek cepat setelah menghitung marjinal agar bebas galat batas integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi setiap hasil PDF marjinal lewat dukungan, tanda non-negatif, dan luas total 1.</p>
  <h4>Poin bahasan</h4><p>Tiga cek wajib: (1) variabel lain hilang total, (2) $f_X(x) \ge 0$ pada seluruh dukungan marjinal, (3) $\int f_X(x)\,dx = 1$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi dukungan: himpunan semua nilai $x$ yang memiliki sedikitnya satu $y$ dengan $(x, y) \in \mathcal{S}_{X,Y}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_{x_{\min}}^{x_{\max}} f_X(x)\,dx = 1$ dan $\int_{y_{\min}}^{y_{\max}} f_Y(y)\,dy = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $0 \le x \le y \le 1$, diperoleh $f_X(x) = 2(1-x)$ dan $f_Y(y) = 2y$. Cek: $\int_0^1 2(1-x)\,dx = 1$ dan $\int_0^1 2y\,dy = 1$, keduanya non-negatif dan terbebas dari variabel lawan. Latihan: periksa apakah $f_X(x) = 2x$ pada $[0, 1]$ bisa berasal dari segitiga $0 \le x \le y \le 1$ dengan $f(x, y) = 2$ (tidak!).</p>
  <h4>Batas Cakupan</h4><p>Cek ini perlu namun tidak selalu cukup; selalu cocokkan juga dengan sketsa dukungan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pagar mutu sebelum beralih ke Bab 4 (Independensi).</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan batas dukungan marjinal (misal $0 \le x \le 1$) bersama rumus $f_X(x)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Peubah saling bebas</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan independensi dua peubah kontinu lewat faktorisasi PDF/CDF, mengenali faktorisasi cepat tanpa integral, dan menelaah konsekuensinya.</p>
  <details>
  <summary><h3>A. Definisi independensi kontinu lewat CDF dan PDF</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan X dan Y bebas jika dan hanya jika f_{X,Y}(x,y) = f_X(x) f_Y(y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji independensi dua peubah acak kontinu baik dari PDF bersama maupun dari CDF bersama.</p>
  <h4>Poin bahasan</h4><p>Syarat CDF: $F_{X,Y}(x,y) = F_X(x)F_Y(y)$ untuk semua $x, y \in \mathbb{R}$; syarat PDF: $f_{X,Y}(x,y) = f_X(x)f_Y(y)$ (hampir di mana-mana) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi stokastik dua peubah acak kontinu $X \perp Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X \perp Y \iff f_{X,Y}(x, y) = f_X(x) f_Y(y) \iff F_{X,Y}(x, y) = F_X(x) F_Y(y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x, y) = 4xy$ di $[0,1]^2$, marjinalnya $f_X(x) = 2x$ dan $f_Y(y) = 2y$, serta hasil kalinya $(2x)(2y) = 4xy = f(x, y)$, sehingga $X$ dan $Y$ saling bebas. Latihan: uji independensi $f(x, y) = x + y$ di $[0,1]^2$.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan PDF boleh gagal pada himpunan berluas dua dimensi nol tanpa merusak independensi.</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil Bab 3 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $X$ dan $Y$ bebas hanya karena dukungan mereka berbentuk persegi panjang.</p>
  </details>
  <details>
  <summary><h3>B. Uji faktorisasi cepat tanpa menghitung marjinal</h3></summary>
  <p><strong>Catatan:</strong> Memakai kriteria f(x,y) = g(x)h(y) pada dukungan persegi panjang untuk menguji independensi dalam sekejap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi independensi langsung dari bentuk aljabar rumus dan dukungan tanpa perlu mencari konstanta masing-masing marjinal.</p>
  <h4>Poin bahasan</h4><p>Dua syarat cukup dan perlu: (1) dukungan berbentuk hasil kali Cartesian $A \times B$, (2) rumus $f(x,y)$ dapat difaktorkan menjadi $g(x)h(y)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema faktorisasi independensi kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X \perp Y \iff \mathcal{S}_{X,Y} = \mathcal{S}_X \times \mathcal{S}_Y \text{ dan } f_{X,Y}(x, y) = g(x)h(y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa menghitung satu pun integral, $f(x, y) = c e^{-2x - 5y}$ untuk $x \ge 0, y \ge 0$ langsung terbukti independen karena dukungannya $[0,\infty)\times[0,\infty)$ dan rumusnya terpecah menjadi $(e^{-2x})(e^{-5y})$. Sebaliknya $f(x, y) = c e^{-(x-y)^2}$ memuat suku silang $2xy$ sehingga pasti tak bebas! Latihan: periksa apakah $f(x, y) = c x^2 y^3$ pada $0 \le x \le y \le 1$ bebas.</p>
  <h4>Batas Cakupan</h4><p>Konstanta normalisasi $c$ boleh ditempelkan ke $g(x)$ atau $h(y)$ sesuka hati.</p>
  <h4>Keterkaitan</h4><p>Mempercepat analisis Bab 13 dan Bab 14 secara drastis.</p>
  <h4>Kesalahan umum</h4><p>Mengira $f(x, y) = c x^2 y^3$ pada segitiga $0 \le x \le y \le 1$ bebas karena rumusnya tampak terfaktor (gagal di syarat dukungan!).</p>
  </details>
  <details>
  <summary><h3>C. Konsekuensi independensi pada peluang, harapan, dan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika X dan Y bebas, maka g(X) dan h(Y) juga bebas serta E[g(X)h(Y)] = E[g(X)]E[h(Y)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai independensi untuk memfaktorkan peluang persegi panjang, harapan hasil kali, dan MGF penjumlahan.</p>
  <h4>Poin bahasan</h4><p>$P(X \in A, Y \in B) = P(X \in A)P(Y \in B)$; $E[XY] = E[X]E[Y]$; $M_{X+Y}(t) = M_X(t)M_Y(t)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktorisasi harapan dan fungsi pembangkit momen di bawah independensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $X \perp Y$: $E[g(X)h(Y)] = E[g(X)]\,E[h(Y)]$ dan $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X, Y$ i.i.d. $\mathrm{Uniform}(0,1)$, maka $E[e^X Y^2] = E[e^X]E[Y^2] = (e - 1)(1/3) \approx 0,5728$ tanpa menghitung integral ganda! Latihan: hitung $E[XY]$ untuk $f(x, y) = 4xy$ di $[0,1]^2$.</p>
  <h4>Batas Cakupan</h4><p>Kebalikan pernyataan $E[XY] = E[X]E[Y]$ tidak selalu berarti $X$ dan $Y$ saling bebas (lihat Bab 8!).</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan dengan kasus tak berkorelasi pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira $E[XY] = E[X]E[Y]$ menjamin independensi penuh.</p>
  </details>
  <details>
  <summary><h3>D. Kasus terpenting: X, Y bebas dan i.i.d. (contoh klasik)</h3></summary>
  <p><strong>Catatan:</strong> Membentuk densitas bersama dua sampel acak dari Uniform, Eksponensial, dan Normal baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan PDF bersama dari pasangan i.i.d. $\mathrm{Uniform}(0,1)$, $\mathrm{Exp}(\lambda)$, dan $\mathcal{N}(0, 1)$ serta melihat sifat geometrisnya.</p>
  <h4>Poin bahasan</h4><p>Simetri rotasi pada Normal baku bersama $f(x,y) = \frac{1}{2\pi} e^{-(x^2+y^2)/2}$; kegunaan koordinat polar untuk membuktikan $\sqrt{2\pi}$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas bersama normal baku independen (circularly symmetric Gaussian).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{X,Y}(x, y) = \frac{1}{2\pi} \exp\left(-\frac{x^2 + y^2}{2}\right)$ pada $\mathbb{R}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $f(x, y)$ hanya bergantung pada jarak $r = \sqrt{x^2+y^2}$ dari titik asal, peluang jatuh di dalam lingkaran berjari-jari $R$ adalah $\int_0^{2\pi}\int_0^R \frac{1}{2\pi}e^{-r^2/2}r\,dr\,d\theta = 1 - e^{-R^2/2}$. Latihan: hitung jari-jari $R$ agar 50 persen titik $(X, Y)$ jatuh di dalam lingkaran.</p>
  <h4>Batas Cakupan</h4><p>Kasus berkorelasi dibahas lengkap pada Bab 10 (Normal bivariat).</p>
  <h4>Keterkaitan</h4><p>Menjawab janji pembuktian konstanta $\sqrt{2\pi}$ dari Buku 12 Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor Jacobian polar $r$ saat mengintegralkan $e^{-r^2/2}$.</p>
  </details>
  <details>
  <summary><h3>E. Menunjukkan ketidakbebasan dengan satu contoh tandingan</h3></summary>
  <p><strong>Catatan:</strong> Memakai satu daerah persegi panjang atau satu titik ketidaksamaan untuk membantah independensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dua variabel tidak saling bebas secara singkat tanpa menghitung seluruh tabel peluang.</p>
  <h4>Poin bahasan</h4><p>Tiga senjata cepat: (1) dukungan bukan persegi panjang, (2) ada titik dengan $f(x,y) \ne f_X(x)f_Y(y)$, (3) ada daerah $A\times B$ dengan $P(A\cap B) \ne P(A)P(B)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti penyangkalan independensi (counterexample).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup satu titik $(x_0, y_0)$ berdensitas positif di sekitar mana $f_{X,Y}(x_0, y_0) \ne f_X(x_0)f_Y(y_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x, y) = x + y$ di $[0,1]^2$, kita tahu $f_X(x) = x + 0,5$ dan $f_Y(y) = y + 0,5$. Cek satu titik $(0, 0)$: $f(0, 0) = 0$ sedangkan $f_X(0)f_Y(0) = 0,25 \ne 0$. Terbukti langsung tidak bebas! Latihan: buktikan $f(x, y) = 2$ pada $0 \le x \le y \le 1$ tidak bebas lewat cara dukungan.</p>
  <h4>Batas Cakupan</h4><p>Cek satu titik yang kebetulan cocok (seperti $(0,5; 0,5)$ di atas di mana $f=1$ dan $f_X f_Y = 1$) tidak pernah membuktikan independensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji positif Bab 4 Subbab A dan B.</p>
  <h4>Kesalahan umum</h4><p>Menguji independensi hanya di satu titik $(0,5; 0,5)$ lalu menyimpulkan $X$ dan $Y$ bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Densitas bersyarat</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan irisan penampang f_{Y|X}(y|x) = f_{X,Y}(x,y)/f_X(x), aturan perkalian, hukum peluang total kontinu, dan teorema Bayes kontinu.</p>
  <details>
  <summary><h3>A. Definisi PDF bersyarat sebagai irisan ternormalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana memotong permukaan 3D pada x tetap lalu menormalisasi luas irisan menjadi 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $f_{Y \mid X}(y \mid x)$ dari PDF bersama dan PDF marjinal serta memverifikasi luasnya terhadap $y$ tepat sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Syarat $f_X(x) > 0$; makna $f_X(x)$ sebagai konstanta normalisasi terhadap $y$; saat $X \perp Y$, $f_{Y \mid X}(y \mid x) = f_Y(y)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF bersyarat $Y$ diberikan $X = x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{Y \mid X}(y \mid x) = \frac{f_{X,Y}(x, y)}{f_X(x)}$ untuk $f_X(x) > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Uniform 2D di segitiga $0 \le x \le y \le 1$ ($f(x,y)=2$, $f_X(x) = 2(1-x)$): untuk $0 \le x \lt 1$, diperoleh $f_{Y \mid X}(y \mid x) = \frac{2}{2(1-x)} = \frac{1}{1-x}$ untuk $x \le y \le 1$, yaitu $\mathrm{Uniform}(x, 1)$! Latihan: cari $f_{X \mid Y}(x \mid y)$ untuk segitiga yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak terdefinisi pada nilai $x$ di luar dukungan di mana $f_X(x) = 0$.</p>
  <h4>Keterkaitan</h4><p>Menjawab paradoks pengkondisian pada peristiwa berpeluang nol $\{X = x\}$.</p>
  <h4>Kesalahan umum</h4><p>Membagi $f_{X,Y}(x, y)$ dengan $f_Y(y)$ ketika mencari $f_{Y \mid X}(y \mid x)$.</p>
  </details>
  <details>
  <summary><h3>B. Aturan perkalian untuk membangun model bersama</h3></summary>
  <p><strong>Catatan:</strong> Memakai f_{X,Y}(x,y) = f_X(x) f_{Y|X}(y|x) untuk merakit sebaran dua tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun PDF bersama dan marjinal $Y$ saat hanya diketahui distribusi $X$ dan distribusi bersyarat $Y \mid X = x$.</p>
  <h4>Poin bahasan</h4><p>Model hierarkis dua tahap: bangkitkan $X \sim f_X$, lalu bangkitkan $Y \sim f_{Y \mid X}(\cdot \mid X)$; contoh $X \sim \mathrm{Exp}(1)$ dan $Y \mid X=x \sim \mathrm{Uniform}(0, x)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan rantai (perkalian) densitas kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{X,Y}(x, y) = f_X(x)\,f_{Y \mid X}(y \mid x)$ dan $f_Y(y) = \int_{-\infty}^{\infty} f_X(x)\,f_{Y \mid X}(y \mid x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $X \sim \mathrm{Exp}(1)$ dan $Y \mid X=x \sim \mathrm{Uniform}(0, x)$, maka $f_{X,Y}(x, y) = e^{-x} \cdot \frac{1}{x}$ pada $0 \lt y \lt x$. Cek dukungan wajib menulis $0 \lt y \lt x \lt \infty$! Latihan: tuliskan integral untuk $f_Y(y)$ (perhatikan batas bawah $x$ adalah $y$, bukan $0$).</p>
  <h4>Batas Cakupan</h4><p>Perhatian tinggi diperlukan untuk menjaga dukungan bersama saat mengalikan dua densitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi konstruksi dasar pemodelan hierarkis dan statistika Bayes.</p>
  <h4>Kesalahan umum</h4><p>Lupa membawa syarat batas dukungan bersyarat (misal $y \lt x$) ke dalam rumus PDF bersama.</p>
  </details>
  <details>
  <summary><h3>C. Hukum peluang total versi kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang tak bersyarat P(A) dengan merata-ratakan P(A | X = x) terhadap densitas f_X(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(Y \le y)$ atau $P(A)$ dengan mengintegralkan peluang bersyarat terhadap distribusi variabel penentu.</p>
  <h4>Poin bahasan</h4><p>Bentuk kontinu $P(A) = \int P(A \mid X = x) f_X(x)\,dx$; contoh campuran kontinu Beta-Binomial atau Gamma-Poisson sebagai wawasan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum peluang total (law of total probability) kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A) = \int_{-\infty}^{\infty} P(A \mid X = x) f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah koin memiliki peluang Angka acak $P \sim \mathrm{Uniform}(0, 1)$. Jika dilempar satu kali, peluang muncul Angka adalah $\int_0^1 p(1)\,dp = 0,5$. Peluang muncul 2 Angka berturut-turut adalah $\int_0^1 p^2(1)\,dp = 1/3$ (lebih besar dari $0,5^2 = 0,25$!). Latihan: hitung peluang muncul tepat 1 Angka dari 2 lemparan koin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan integrasi fungsi Beta umum dibahas di buku lanjutan rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menyambung hukum peluang total diskrit dari rumpun 01.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua lemparan koin yang sama dengan $P$ acak tetap saling independen secara tak bersyarat.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Bayes versi kontinu dan campuran</h3></summary>
  <p><strong>Catatan:</strong> Membalik urutan kondisioning dari f_{Y|X} menjadi f_{X|Y} untuk memperbarui keyakinan tentang parameter tak teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Bayes kontinu $f_{X \mid Y}(x \mid y) = \frac{f_X(x) f_{Y \mid X}(y \mid x)}{f_Y(y)}$ secara akurat.</p>
  <h4>Poin bahasan</h4><p>Identifikasi prior $f_X(x)$, likelihood $f_{Y \mid X}(y \mid x)$, bukti $f_Y(y)$, dan posterior $f_{X \mid Y}(x \mid y)$; penggunaan kernel untuk menghemat waktu normalisasi [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan Bayes (Bayesian updating) untuk variabel kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{X \mid Y}(x \mid y) \propto f_X(x)\,f_{Y \mid X}(y \mid x)$ (sebagai fungsi dari $x$).</p>
  <h4>Contoh &amp; latihan</h4><p>Prior $P \sim \mathrm{Uniform}(0, 1)$ dan diamati $k = 1$ sukses dari $n = 2$ lemparan (likelihood $2p(1-p)$). Posteriornya sebanding $p(1-p)$ di $[0,1]$, yang langsung dikenali sebagai $f(p) = 6p(1-p)$ yaitu $\mathrm{Beta}(2, 2)$ dengan rata-rata $0,5$! Latihan: cari posterior bila diamati $k = 2$ sukses dari $n = 2$ lemparan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode komputasi MCMC untuk posterior berdimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penuh segitiga informasi dari Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menormalisasi posterior terhadap variabel data $y$ alih-alih terhadap variabel parameter $x$.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung peluang bersyarat P(a <= Y <= b | X = x)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan PDF bersyarat pada selang [a, b] sembari menjaga x tetap sebagai konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bersyarat suatu rentang nilai $Y$ ketika nilai $X = x$ diketahui tetap.</p>
  <h4>Poin bahasan</h4><p>Pemotongan batas integral terhadap dukungan irisan bersyarat; contoh praktis prediksi rentang $Y$ dari pembacaan sensor $X$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF bersyarat $F_{Y \mid X}(y \mid x) = \int_{-\infty}^y f_{Y \mid X}(t \mid x)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le Y \le b \mid X = x) = \int_a^b f_{Y \mid X}(y \mid x)\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $Y \mid (X = x) \sim \mathrm{Uniform}(x, 1)$, jika diketahui $X = 0,2$, maka $P(Y > 0,6 \mid X = 0,2) = \frac{1 - 0,6}{1 - 0,2} = 0,50$. Latihan: hitung $P(Y > 0,6 \mid X = 0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Bila $a$ atau $b$ melewati dukungan bersyarat, batas wajib dipotong terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jalan langsung menuju harapan bersyarat Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas dukungan marjinal $Y$ ($[0, 1]$) alih-alih dukungan bersyarat ($[x, 1]$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Harapan bersyarat kontinu</h2></summary>
<p><strong>Catatan:</strong> Membedah E[Y | X = x] sebagai kurva regresi optimal, peubah acak E[Y | X], hukum harapan total (menara), dan hukum varian total (Eve's law).</p>
  <details>
  <summary><h3>A. Definisi E[Y | X = x] dan makna kurva regresi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata penampang bersyarat sebagai fungsi dari x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $E[Y \mid X = x] = \int y f_{Y \mid X}(y \mid x)\,dy$ dan menafsirkannya sebagai prediksi rata-rata terbaik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan bilangan tetap $E[Y \mid X = x]$ vs peubah acak $E[Y \mid X]$; contoh kurva linear $(1+x)/2$ pada segitiga [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi harapan bersyarat $g(x) = E[Y \mid X = x]$ untuk $f_X(x) > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[Y \mid X = x] = \int_{-\infty}^{\infty} y\,f_{Y \mid X}(y \mid x)\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $Y \mid (X = x) \sim \mathrm{Uniform}(x, 1)$, rata-rata bersyaratnya langsung $E[Y \mid X = x] = \frac{x + 1}{2}$, sehingga $E[Y \mid X] = \frac{X + 1}{2}$. Latihan: hitung $E[X \mid Y = y]$ untuk segitiga yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan optimalitas kuadrat terkecil (MMSE) dijelaskan konseptual tanpa ruang Hilbert $L^2$.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung densitas bersyarat dari Bab 5 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menulis $E[Y \mid X = x]$ sebagai konstanta tunggal padahal ia fungsi yang berubah bersama $x$.</p>
  </details>
  <details>
  <summary><h3>B. Hukum harapan total (tower property)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan E[Y] = E[E[Y | X]] sebagai cara paling singkat menghitung rata-rata model bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai harapan tak bersyarat $E[Y]$ melalui dua tahap: rata-rata bersyarat lalu ekspektasi terhadap $X$.</p>
  <h4>Poin bahasan</h4><p>Bukti lewat Fubini: $\int (\int y f_{Y|X}(y|x)\,dy) f_X(x)\,dx = \iint y f_{X,Y}(x,y)\,dy\,dx = E[Y]$; efisiensi pada model hierarkis [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum iterasi harapan (law of iterated expectations / Adam's law).</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[Y] = E[E[Y \mid X]] = \int_{-\infty}^{\infty} E[Y \mid X = x] f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $X \sim \mathrm{Exp}(1)$ dan $Y \mid X = x \sim \mathrm{Uniform}(0, x)$, maka $E[Y \mid X] = X/2$, sehingga langsung diperoleh $E[Y] = E[X]/2 = 1/2$ tanpa mencari PDF marjinal $Y$! Latihan: verifikasi $E[Y] = 2/3$ pada segitiga $0 \le x \le y \le 1$ memakai $E[(X+1)/2]$ dengan $E[X] = 1/3$.</p>
  <h4>Batas Cakupan</h4><p>Syarat konvergensi mutlak $E[|Y|] \lt \infty$ diperlukan agar urutan integrasi sah ditukar.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat linearitas harapan dari Buku 12 Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan $E[E[Y \mid X]]$ menjadi $E[E[X \mid Y]]$ lalu mengira hasilnya harus sama (tidak, yang pertama $E[Y]$, yang kedua $E[X]$).</p>
  </details>
  <details>
  <summary><h3>C. Sifat mengambil keluar apa yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan E[h(X)Y | X] = h(X) E[Y | X] karena X diperlakukan konstan saat bersyarat X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan perhitungan $E[h(X)Y]$ menjadi $E[h(X)\,E[Y \mid X]]$ tanpa integral ganda.</p>
  <h4>Poin bahasan</h4><p>Sifat linearitas bersyarat; faktorisasi $h(X)$ keluar dari harapan bersyarat; penggunaan langsung untuk mencari $E[XY]$ dan kovariansi [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat *taking out what is known*.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[h(X) Y \mid X] = h(X)\,E[Y \mid X]$ sehingga $E[h(X) Y] = E[h(X)\,E[Y \mid X]]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga $0 \le x \le y \le 1$ ($f_X(x) = 2(1-x)$, $E[Y \mid X] = (X+1)/2$), kita hitung $E[XY] = E[X \cdot \frac{X+1}{2}] = \frac{1}{2}(E[X^2] + E[X])$. Karena $E[X] = 1/3$ dan $E[X^2] = 1/6$, diperoleh $E[XY] = \frac{1}{2}(1/6 + 1/3) = 1/4 = 0,25$! Latihan: hitung $E[XY]$ bila $X \sim \mathrm{Exp}(1)$ dan $Y \mid X=x \sim \mathrm{Uniform}(0, x)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya faktor yang murni fungsi dari variabel syarat ($X$) yang boleh ditarik keluar.</p>
  <h4>Keterkaitan</h4><p>Menjadi jalan pintas luar biasa untuk menghitung kovariansi pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menarik keluar $Y$ dari $E[XY \mid X]$ (yang diketahui adalah $X$, bukan $Y$).</p>
  </details>
  <details>
  <summary><h3>D. Varian bersyarat dan hukum varian total (Eve's law)</h3></summary>
  <p><strong>Catatan:</strong> Memecah varian total Var(Y) menjadi rata-rata varian dalam-kelompok plus varian antar-kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\mathrm{Var}(Y)$ dengan dekomposisi $\mathrm{Var}(Y) = E[\mathrm{Var}(Y \mid X)] + \mathrm{Var}(E[Y \mid X])$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathrm{Var}(Y \mid X) = E[Y^2 \mid X] - (E[Y \mid X])^2$; dua sumber ketidakpastian (acak internal vs variasi $X$); bukti singkat memakai tower property [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum varian total (law of total variance / Eve's law).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(Y) = E[\mathrm{Var}(Y \mid X)] + \mathrm{Var}(E[Y \mid X])$. </p>
  <h4>Contoh &amp; latihan</h4><p>Pada $X \sim \mathrm{Exp}(1)$ dan $Y \mid X=x \sim \mathrm{Uniform}(0, x)$: $E[Y \mid X] = X/2$ dan $\mathrm{Var}(Y \mid X) = X^2/12$. Karena $E[X]=1, \mathrm{Var}(X)=1, E[X^2]=2$, maka $\mathrm{Var}(Y) = E[X^2]/12 + \mathrm{Var}(X)/4 = 2/12 + 1/4 = 5/12 \approx 0,4167$. Latihan: hitung $\mathrm{Var}(Y)$ untuk segitiga $0 \le x \le y \le 1$ memakai cara yang sama dan cek terhadap $f_Y(y) = 2y$ ($\mathrm{Var} = 1/18$).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan $E[Y^2] \lt \infty$ agar kedua suku bernilai hingga.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat varian 1D (Buku 12 Bab 7) dengan model bertingkat.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku kedua $\mathrm{Var}(E[Y \mid X])$ sehingga selalu menaksir terlalu rendah varian total.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir prediksi terbaik dan galat kuadrat rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa g*(x) = E[Y | X = x] meminimalkan E[(Y - g(X))^2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara singkat bahwa prediktor kuadrat terkecil terbaik $Y$ dari $X$ adalah harapan bersyarat $E[Y \mid X]$.</p>
  <h4>Poin bahasan</h4><p>Penjabaran $E[(Y - g(X))^2 \mid X] = \mathrm{Var}(Y \mid X) + (E[Y \mid X] - g(X))^2$; batas minimum dicapai tepat saat $g(X) = E[Y \mid X]$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Prediktor optimal MMSE (minimum mean squared error).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\arg\min_{g} E[(Y - g(X))^2] = E[Y \mid X]$, dengan MSE minimum $= E[\mathrm{Var}(Y \mid X)]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $0 \le x \le y \le 1$, jika Anda diminta menebak $Y$ setelah melihat $X = 0,4$ dengan penalti kuadrat $(Y - \hat{y})^2$, tebakan terbaik adalah $\hat{y} = (0,4 + 1)/2 = 0,7$. Bila $X$ tidak diketahui sama sekali, tebakan terbaik adalah $E[Y] = 2/3$. Latihan: hitung besarnya pengurangan MSE dari mengetahui $X$ pada segitiga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Jika penalti berupa nilai mutlak $|Y - \hat{y}|$, prediktor optimalnya berganti menjadi median bersyarat bukan mean.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan interpretasi regresi linear pada Bab 10 (Normal bivariat).</p>
  <h4>Kesalahan umum</h4><p>Menganggap prediktor linear terbaik selalu sama dengan $E[Y \mid X]$ (hanya sama bila fungsi regresinya memang linear, misalnya pada Normal bivariat!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Harapan dan varian bersama</h2></summary>
<p><strong>Catatan:</strong> Menghitung harapan fungsi dua variabel E[g(X, Y)] memakai LOTUS 2D, linearitas harapan penjumlahan, dan varian kombinasi linear.</p>
  <details>
  <summary><h3>A. LOTUS dua dimensi untuk E[g(X, Y)]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata fungsi dua variabel langsung dengan integral ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $E[g(X, Y)] = \iint g(x, y) f_{X,Y}(x, y)\,dx\,dy$ untuk fungsi seperti $XY$, $X + Y$, dan $|X - Y|$.</p>
  <h4>Poin bahasan</h4><p>Tidak perlu mencari distribusi $Z = g(X, Y)$; pengecekan konvergensi mutlak $\iint |g| f \lt \infty$; contoh jarak rata-rata dua titik acak [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTUS bivariat (2D Law of the Unconscious Statistician).</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[g(X, Y)] = \iint_{\mathcal{S}_{X,Y}} g(x, y) f_{X,Y}(x, y)\,dx\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X, Y$ i.i.d. $\mathrm{Uniform}(0, 1)$, jarak rata-rata $|X - Y|$ adalah $2\int_0^1 \int_x^1 (y - x)\,dy\,dx = 2\int_0^1 \frac{(1-x)^2}{2}\,dx = 1/3$. Latihan: hitung $E[\max(X, Y)]$ untuk $X, Y$ i.i.d. $\mathrm{Uniform}(0, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk jarak dua titik di dalam persegi 2D, diperlukan integral empat lipat yang berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas LOTUS 1D (Buku 12 Bab 6) ke bidang $\mathbb{R}^2$.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung $E[|X - Y|]$ sebagai $|E[X] - E[Y]| = 0$ (salah besar!).</p>
  </details>
  <details>
  <summary><h3>B. Linearitas harapan dua variabel tanpa syarat bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan E[aX + bY + c] = aE[X] + bE[Y] + c selalu berlaku walau X dan Y sangat bergantung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung harapan kombinasi linear $aX + bY + c$ secara langsung dari masing-masing mean marjinal.</p>
  <h4>Poin bahasan</h4><p>Bukti dari linearitas integral ganda; kebebasan dari struktur dependensi; perluasan ke $n$ variabel $\sum a_i X_i$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditivitas universal nilai harapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[aX + bY + c] = aE[X] + bE[Y] + c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $0 \le x \le y \le 1$, walau $X$ dan $Y$ sangat bergantung, tetap berlaku $E[X + Y] = E[X] + E[Y] = 1/3 + 2/3 = 1$, dan $E[Y - X] = 2/3 - 1/3 = 1/3$. Latihan: hitung $E[3X - 2Y + 5]$ untuk pasangan segitiga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan kedua mean marjinal $E[X]$ dan $E[Y]$ ada secara hingga.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat linearitas indikator dari rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Ragu memakai $E[X + Y] = E[X] + E[Y]$ hanya karena $X$ dan $Y$ berkorelasi kuat.</p>
  </details>
  <details>
  <summary><h3>C. Varian jumlah dan selisih dua peubah acak</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suku silang +2Cov(X, Y) dan -2Cov(X, Y) pada varian kombinasi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\mathrm{Var}(X + Y)$, $\mathrm{Var}(X - Y)$, dan $\mathrm{Var}(aX + bY)$ dengan menyertakan suku kovariansi.</p>
  <h4>Poin bahasan</h4><p>Penjabaran kuadrat $[(aX+bY) - (a\mu_X+b\mu_Y)]^2$; kasus khusus bebas ($\mathrm{Cov} = 0$); kasus korelasi negatif mengurangi risiko gabungan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kovariansi $\mathrm{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$ (dibahas tuntas pada Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(aX + bY) = a^2\mathrm{Var}(X) + b^2\mathrm{Var}(Y) + 2ab\,\mathrm{Cov}(X, Y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan $\mathrm{Var}(X - Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) - 2\mathrm{Cov}(X, Y)$. Bila $X$ dan $Y$ independen, $\mathrm{Var}(X - Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ (dijumlah, bukan dikurang!). Jika keduanya berkorelasi positif kuat, selisihnya justru jauh lebih kecil. Latihan: hitung $\mathrm{Var}(2X - Y)$ bila $\mathrm{Var}(X)=4, \mathrm{Var}(Y)=9, \mathrm{Cov}(X,Y)=3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas notasi kuadratik matriks $\mathbf{a}^T \Sigma \mathbf{a}$ hingga Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi langsung ke Bab 8 (Kovariansi dan korelasi).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathrm{Var}(X - Y) = \mathrm{Var}(X) - \mathrm{Var}(Y)$ yang bahkan bisa menghasilkan varian negatif!</p>
  </details>
  <details>
  <summary><h3>D. Menghitung E[XY] untuk pasangan bebas vs bergantung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalan pintas E[XY] = E[X]E[Y] saat bebas dari integral penuh saat bergantung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode tercepat menghitung $E[XY]$: faktorisasi (bila bebas), sifat mengambil keluar (Bab 6), atau LOTUS 2D.</p>
  <h4>Poin bahasan</h4><p>Tiga jalur evaluasi $E[XY]$; contoh pada $f(x,y) = x + y$ di $[0,1]^2$ di mana $E[X] = E[Y] = 7/12$ namun $E[XY] = 1/3$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen produk pertama $E[XY]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x,y) = x+y$ di $[0,1]^2$: $E[XY] = \int_0^1\int_0^1 (x^2y + xy^2)\,dx\,dy = 1/6 + 1/6 = 1/3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan $E[XY] = 1/3 = 48/144$ terhadap $E[X]E[Y] = (7/12)^2 = 49/144$ pada $f(x,y) = x+y$. Selisih negatif $-1/144$ ini langsung menunjukkan bahwa $X$ dan $Y$ sedikit berkorelasi negatif! Latihan: hitung $E[XY]$ untuk $f(x,y) = 4xy$ di $[0,1]^2$ lewat faktorisasi.</p>
  <h4>Batas Cakupan</h4><p>Jika momen kuadrat tidak hingga, $E[XY]$ dapat tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Memberikan angka kunci langsung bagi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengasumsikan $E[XY] = E[X]E[Y]$ tanpa menguji independensi lebih dulu.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi pembangkit momen bersama M(s, t)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan MGF bivariat untuk menurunkan momen silang dan menguji independensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $M_{X,Y}(s, t) = E[e^{sX + tY}]$ dan mengekstrak $E[XY]$ lewat turunan campuran di $(0, 0)$.</p>
  <h4>Poin bahasan</h4><p>Definisi $M_{X,Y}(s, t)$; hubungan $X \perp Y \iff M_{X,Y}(s, t) = M_X(s) M_Y(t)$; turunan campuran $\frac{\partial^2 M}{\partial s\,\partial t}(0,0) = E[XY]$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>MGF bersama dua variabel $M_{X,Y}(s, t) = E[e^{sX + tY}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$M_{X+Y}(t) = M_{X,Y}(t, t)$; $E[XY] = \left.\frac{\partial^2 M_{X,Y}(s, t)}{\partial s\,\partial t}\right|_{s=0,t=0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan independen $X \sim \mathrm{Exp}(1)$ dan $Y \sim \mathrm{Exp}(2)$, $M_{X,Y}(s, t) = \frac{1}{1-s}\cdot\frac{2}{2-t}$ ($s \lt 1, t \lt 2$). Turunan campurannya di $(0,0)$ memberi $1 \cdot 1/2 = 0,5 = E[X]E[Y]$. Latihan: substitusi $s = t$ untuk mendapatkan MGF dari jumlah $X + Y$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi karakteristik bivariat kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyambung MGF 1D (Buku 12 Bab 7) ke bentuk matriks Normal multivariat (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi turunan MGF bersama di $(1, 1)$ alih-alih di titik asal $(0, 0)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kovariansi dan korelasi teori</h2></summary>
<p><strong>Catatan:</strong> Mengukur kekuatan dan arah hubungan linear antara dua variabel kontinu, membuktikan batas Cauchy-Schwarz -1 <= rho <= 1, dan membedakan tak berkorelasi dari bebas.</p>
  <details>
  <summary><h3>A. Definisi kovariansi, rumus pintas, dan sifat bilinear</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Cov(X, Y) = E[XY] - E[X]E[Y] beserta sifat aljabar simetris dan bilinearnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kovariansi dua variabel kontinu serta memanipulasi $\mathrm{Cov}(aX+b, cY+d) = ac\,\mathrm{Cov}(X, Y)$.</p>
  <h4>Poin bahasan</h4><p>Rumus pintas $\mathrm{Cov}(X,Y) = E[XY] - \mu_X\mu_Y$; sifat $\mathrm{Cov}(X,X) = \mathrm{Var}(X)$; sifat simetris dan bilinear; efek satuan pengukuran [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kovariansi mengukur arah kecenderungan linear bersama antara $X$ dan $Y$ (bersatuan $\text{satuan}(X) \cdot \text{satuan}(Y)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y]$; $\mathrm{Cov}(aX+b, cY+d) = ac\,\mathrm{Cov}(X, Y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $0 \le x \le y \le 1$, kita peroleh $E[X] = 1/3$, $E[Y] = 2/3$, dan $E[XY] = 1/4$, sehingga $\mathrm{Cov}(X, Y) = 1/4 - (1/3)(2/3) = 1/4 - 2/9 = 1/36 > 0$. Latihan: hitung $\mathrm{Cov}(X, Y)$ untuk $f(x, y) = x + y$ di $[0,1]^2$ (hasil $-1/144$).</p>
  <h4>Batas Cakupan</h4><p>Nilai kovariansi sangat dipengaruhi satuan sehingga tidak dapat langsung dipakai menilai kuat/lemahnya hubungan.</p>
  <h4>Keterkaitan</h4><p>Menyambung perhitungan $E[XY]$ dari Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathrm{Cov}(X, Y) = 100$ selalu berarti hubungan lebih kuat daripada $\mathrm{Cov}(X, Y) = 0,5$ tanpa memeriksa skala satuannya.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien korelasi Pearson dan ketaksamaan Cauchy-Schwarz</h3></summary>
  <p><strong>Catatan:</strong> Membakukan kovariansi agar tak bersatuan dan membuktikan nilainya selalu berada di [-1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\rho_{X,Y}$ dan membuktikan $|\rho_{X,Y}| \le 1$ lewat ketaksamaan Cauchy-Schwarz.</p>
  <h4>Poin bahasan</h4><p>Definisi $\rho = \frac{\mathrm{Cov}(X,Y)}{\sigma_X \sigma_Y}$; bukti $\mathrm{Var}(Z_X \pm Z_Y) = 2(1 \pm \rho) \ge 0$; arti $\rho = \pm 1$ (hubungan linear pasti) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien korelasi Pearson $\rho_{X,Y} = \mathrm{Cov}(Z_X, Z_Y)$ (tak bersatuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_{X,Y} = \frac{\mathrm{Cov}(X, Y)}{\sigma_X \sigma_Y}$, dengan $-1 \le \rho_{X,Y} \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga $0 \le x \le y \le 1$: $\mathrm{Cov}(X, Y) = 1/36$ dan $\mathrm{Var}(X) = \mathrm{Var}(Y) = 1/18$ ($\sigma_X \sigma_Y = 1/18$), sehingga $\rho_{X,Y} = (1/36)/(1/18) = +0,5$ tepat! Latihan: hitung $\rho_{X,Y}$ untuk $f(x, y) = x + y$ di $[0,1]^2$ (petunjuk: $\mathrm{Var}(X) = 11/144$).</p>
  <h4>Batas Cakupan</h4><p>Tidak terdefinisi bila salah satu variabel memiliki varian nol (konstan) atau varian tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter utama pada Normal bivariat (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira $\rho$ berubah ketika $X$ diubah dari meter ke sentimeter (padahal $\rho$ invariansi skala positif!).</p>
  </details>
  <details>
  <summary><h3>C. Tak berkorelasi tidak berarti saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Membedah contoh klasik Y = X^2 untuk X simetris di mana rho = 0 meski ketergantungan bersifat deterministik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan contoh tandingan bahwa $\mathrm{Cov}(X, Y) = 0$ tidak menjamin independensi, sementara bebas selalu menjamin $\mathrm{Cov}(X, Y) = 0$.</p>
  <h4>Poin bahasan</h4><p>Implikasi satu arah: bebas $\implies$ tak berkorelasi; contoh tandingan $X \sim \mathrm{Uniform}(-1, 1)$ dan $Y = X^2$; contoh lingkaran $x^2 + y^2 \le 1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketakberkorelasian linear ($\rho = 0$) versus independensi penuh ($f_{X,Y} = f_X f_Y$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X \sim \mathrm{Uniform}(-1, 1), Y = X^2$: $E[X] = 0$, $E[XY] = E[X^3] = 0 \implies \mathrm{Cov}(X, Y) = 0$, namun $Y$ ditentukan sempurna oleh $X$!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cakram seragam $x^2 + y^2 \le 1$, karena simetris terhadap sumbu-$y$, diperoleh $\mathrm{Cov}(X, Y) = 0$ (tak berkorelasi). Namun $X$ dan $Y$ jelas tidak bebas karena saat $X = 0,99$, nilai $Y$ terpaksa sangat dekat nol ($|Y| \le 0,14$). Latihan: sebutkan satu kasus khusus ketika $\rho = 0$ BENAR-BENAR menjamin independensi (petunjuk: Normal bivariat!).</p>
  <h4>Batas Cakupan</h4><p>Ukuran dependensi non-linear seperti informasi timbal balik (mutual information) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab C dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tidak ada hubungan apa pun antara dua variabel begitu melihat hasil $\rho = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Invariansi transformasi linear korelasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana tanda koefisien a dan c menentukan apakah rho berubah tanda atau tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\rho_{aX+b, cY+d}$ secara instan tanpa mengulang perhitungan kovariansi.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $ac / (|a||c|) = \mathrm{sign}(ac)$; geseran $b, d$ hilang total; contoh konversi unit mata uang atau skala nilai [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat invariansi afin (affine invariance) korelasi Pearson.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho_{aX+b,\, cY+d} = \mathrm{sign}(ac)\,\rho_{X,Y}$ untuk $a, c \ne 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika korelasi antara suhu Celsius $C$ dan kelembapan $H$ adalah $\rho = -0,6$, maka korelasi antara suhu Fahrenheit $F = 1,8C + 32$ dan kekeringan $D = 100 - H$ adalah $\mathrm{sign}(1,8 \cdot (-1))(-0,6) = +0,6$. Latihan: apa korelasi antara $X$ dan $-5X + 10$?</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk transformasi non-linear seperti $\ln(X)$ atau $X^2$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\rho$ ikut berubah tanda saat dikalikan dua bilangan negatif ($a \lt 0, c \lt 0$).</p>
  </details>
  <details>
  <summary><h3>E. Korelasi sebagai batas geometri dan sudut antar-vektor</h3></summary>
  <p><strong>Catatan:</strong> Memberikan intuisi aljabar linear bahwa rho adalah kosinus sudut antara dua peubah terpusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan nilai $\rho = 1, 0, -1$ melalui analogi proyeksi ortogonal dan sudut $\theta$ di ruang variabel.</p>
  <h4>Poin bahasan</h4><p>Kosinus sudut $\cos\theta = \rho$; kasus ortogonal ($\theta = 90^\circ \iff \rho = 0$); kaitan ke teorema Pythagoras $\mathrm{Var}(X+Y) = \mathrm{Var}(X)+\mathrm{Var}(Y)$ saat $\rho=0$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri korelasi sebagai kosinus sudut $\theta \in [0, \pi]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\rho = \cos\theta$, dengan $\theta = 0$ ($\rho=1$), $\theta = 90^\circ$ ($\rho=0$), $\theta = 180^\circ$ ($\rho=-1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh segitiga dengan $\rho = +0,5$, sudut geometris antara $X - \mu_X$ dan $Y - \mu_Y$ adalah $\arccos(0,5) = 60^\circ$. Latihan: berapakah nilai $\rho$ jika sudut antara dua peubah terpusat tepat $120^\circ$?</p>
  <h4>Batas Cakupan</h4><p>Konstruksi formal ruang Hilbert $L^2(\Omega)$ dipelajari di teori peluang tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan hubungan geometris dan peluangnya geometris untuk matriks kovariansi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arti $\rho$ sebagai kemiringan garis regresi (kemiringan adalah $\rho \sigma_Y / \sigma_X$, bukan $\rho$!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Daerah integrasi bersama</h2></summary>
<p><strong>Catatan:</strong> Menguasai teknik menentukan batas integral ganda pada berbagai daerah miring, terpotong, melingkar, serta menukar urutan integrasi.</p>
  <details>
  <summary><h3>A. Menggambar sketsa dukungan dan daerah kejadian</h3></summary>
  <p><strong>Catatan:</strong> Prosedur visual wajib sebelum menulis satu pun tanda batas integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar irisan $R = \mathcal{S}_{X,Y} \cap A$ secara tepat dan menemukan seluruh koordinat titik pojoknya.</p>
  <h4>Poin bahasan</h4><p>Menandai garis batas vertikal/horizontal/miring; menghitung titik potong perpasangan garis; mengarsir daerah irisan sah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah integrasi efektif $R = \mathcal{S}_{X,Y} \cap A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk garis $x + y = c$: potong sumbu di $(c, 0)$ dan $(0, c)$. Untuk $y = kx$: melalui $(0, 0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung $P(X + Y \le 1,5)$ pada dukungan $[0, 1]^2$, irisan bukan lagi segitiga sederhana melainkan persegi dikurangi segitiga pojok kanan atas dengan titik potong $(0,5; 1)$ dan $(1; 0,5)$. Luas pojok $= 0,5^2/2 = 0,125$. Latihan: tentukan semua titik pojok irisan $[0, 2] \times [0, 1]$ dengan $y \ge x$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada daerah dua dimensi poligonal dan bundar sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab C secara operasional.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis batas integral tanpa menggambar sketsa sehingga melewatkan titik belok batas.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan batas tipe I (dy dx) versus tipe II (dx dy)</h3></summary>
  <p><strong>Catatan:</strong> Memilih urutan integrasi yang tidak memerlukan pemecahan daerah menjadi dua bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan batas integral yang tepat dalam urutan $dy\,dx$ maupun $dx\,dy$ untuk daerah yang sama.</p>
  <h4>Poin bahasan</h4><p>Tipe I: panah vertikal dari $y_{\text{bawah}}(x)$ ke $y_{\text{atas}}(x)$; Tipe II: panah horizontal dari $x_{\text{kiri}}(y)$ ke $x_{\text{kanan}}(y)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah sederhana vertikal (tipe I) dan sederhana horizontal (tipe II).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tipe I: $\int_a^b \int_{g_1(x)}^{g_2(x)} f\,dy\,dx$; Tipe II: $\int_c^d \int_{h_1(y)}^{h_2(y)} f\,dx\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk daerah antara $y = x$, $y = 2$, dan $x = 0$: Tipe I adalah $\int_0^2 \int_x^2 f\,dy\,dx$, sedangkan Tipe II adalah $\int_0^2 \int_0^y f\,dx\,dy$. Keduanya sah dan sama-sama hanya satu integral! Latihan: tulis batas Tipe I dan II untuk daerah di bawah $y = x^2$ di dalam $[0, 1]^2$.</p>
  <h4>Batas Cakupan</h4><p>Bila integran tidak punya antiturunan dalam $y$ (seperti $e^{y^2}$), wajib menukar urutan ke Tipe II!</p>
  <h4>Keterkaitan</h4><p>Akan dipakai langsung pada Subbab C dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira menukar urutan integrasi cukup dengan menukar posisi dua tanda integral tanpa mengubah fungsi batasnya.</p>
  </details>
  <details>
  <summary><h3>C. Memecah daerah integrasi menjadi beberapa subdaerah</h3></summary>
  <p><strong>Catatan:</strong> Menangani daerah berbentuk segi lima, pita diagonal, atau daerah yang berganti kurva batas di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi daerah kompleks menjadi 2 atau 3 subdaerah sederhana saling lepas agar integral dapat dihitung bersih.</p>
  <h4>Poin bahasan</h4><p>Kasus klasik $P(|X - Y| \le c)$ pada $[0, 1]^2$; memakai komplemen dua segitiga sudut agar cukup 2 integral kecil atau 1 dengan simetri [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi aditif daerah: $R = R_1 \cup R_2$ dengan $\mathrm{Luas}(R_1 \cap R_2) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\iint_R f = \iint_{R_1} f + \iint_{R_2} f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung $P(X + Y \le 1,5)$ untuk $f(x,y) = x+y$ di $[0,1]^2$: jauh lebih mudah lewat komplemen $1 - \int_{0,5}^1 \int_{1,5-x}^1 (x+y)\,dy\,dx$ (hanya 1 integral segitiga sudut) dibanding memecah daerah menjadi dua bagian! Latihan: tulis dua integral yang diperlukan bila tetap menghitung $P(X+Y \le 1,5)$ secara langsung.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pemecahan hingga yang sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyambung aturan komplemen 1D dari Buku 12 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung dua integral daerah yang bertumpang tindih sehingga bagian tengah dihitung dua kali.</p>
  </details>
  <details>
  <summary><h3>D. Daerah lingkaran dan integrasi koordinat polar</h3></summary>
  <p><strong>Catatan:</strong> Mengubah integral ganda pada cakram atau cincin menjadi integral (r, theta) yang mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi $\iint_R f(x, y)\,dx\,dy$ menjadi $\iint f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta$ untuk daerah melingkar.</p>
  <h4>Poin bahasan</h4><p>Transformasi $x = r\cos\theta, y = r\sin\theta, x^2+y^2=r^2$; elemen luas $r\,dr\,d\theta$; contoh jarak acak ke pusat lingkaran [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat polar bidang dengan Jacobian $|J| = r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\iint_{x^2+y^2 \le R^2} f(x,y)\,dx\,dy = \int_0^{2\pi} \int_0^R f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk titik $(X, Y)$ seragam di dalam cakram satuan $x^2 + y^2 \le 1$ ($f = 1/\pi$), jarak rata-rata ke pusat $R = \sqrt{X^2 + Y^2}$ adalah $\int_0^{2\pi}\int_0^1 r \cdot \frac{1}{\pi}\,r\,dr\,d\theta = 2\int_0^1 r^2\,dr = 2/3$! (Bukan $1/2$ karena luas luar lebih lebar daripada pusat.) Latihan: hitung $P(\sqrt{X^2 + Y^2} \le 0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Jika daerah hanya kuadran pertama lingkaran, batas $\theta$ menjadi $[0, \pi/2]$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab D (Normal baku bivariat).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan integran dengan faktor $r$ sehingga jarak rata-rata pada cakram satuan keliru menjadi $1/2$.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung peluang jumlah X + Y <= z (konvolusi grafis)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan CDF dari jumlah Z = X + Y lewat penyapuan garis diagonal x + y = z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $F_Z(z) = P(X + Y \le z)$ dan menurunkannya menjadi PDF $f_Z(z)$ untuk dua peubah seragam bebas.</p>
  <h4>Poin bahasan</h4><p>Penyapuan garis untuk $0 \le z \le 1$ (segitiga naik) dan $1 \lt z \le 2$ (komplemen segitiga turun); turunan menghasilkan densitas segitiga [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi dua peubah acak kontinu bebas $f_{X+Y}(z) = \int f_X(x) f_Y(z - x)\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X, Y$ i.i.d. $\mathrm{Uniform}(0,1)$: $F_Z(z) = z^2/2$ ($0\le z\le 1$) dan $1 - (2-z)^2/2$ ($1\lt z\le 2$), sehingga $f_Z(z) = 1 - |z - 1|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari densitas segitiga ini, peluang $P(0,5 \le X + Y \le 1,5) = 1 - 2(0,5^2/2) = 0,75$. Latihan: turunkan PDF $Z = X + Y$ bila $X, Y$ i.i.d. $\mathrm{Exp}(1)$ (hasil $f_Z(z) = ze^{-z}$ untuk $z \ge 0$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konvolusi umum untuk 3+ peubah diteruskan pada buku-buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal densitas segitiga pada Buku 12 Bab 2 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah dua peubah Uniform(0,1) tetap bersebaran Uniform(0,2).</p>
  </details>
  <details>
  <summary><h3>F. Daftar cek kesalahan batas integral ganda</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi dimensi, tanda, dan titik potong setelah selesai menghitung peluang daerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi salah batas integral dengan cepat memakai empat uji kewajaran.</p>
  <h4>Poin bahasan</h4><p>Uji 1: hasil wajib di $[0,1]$; Uji 2: variabel batas luar tidak ada di dalam hasil; Uji 3: kasus $A = \mathcal{S}_{X,Y}$ memberi tepat 1; Uji 4: simetri bila $f(x,y) = f(y,x)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Audit cepat integrasi dua dimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $f(x, y) = f(y, x)$ pada daerah simetris, maka $P(X \lt Y) = P(X > Y) = 0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah perhitungan memberi $P(X + Y \le 1) = 0,6$ untuk $f(x, y) = x + y$ di $[0,1]^2$, cek simetri terhadap pusat massa $(7/12, 7/12)$ yang berada di ATAS garis $x + y = 1$; maka peluang di bawah garis wajib jauh di bawah 0,5 (nilai eksak $1/3 \approx 0,333$). Latihan: cek batas integral Tipe I untuk $y \ge x^2$ dan $y \le x$.</p>
  <h4>Batas Cakupan</h4><p>Cek cepat ini tidak menggantikan evaluasi aljabar yang cermat.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian integral ganda sebelum memasuki Normal bivariat.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jawaban peluang bernilai negatif karena batas bawah lebih besar daripada batas atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar normal bivariat</h2></summary>
<p><strong>Catatan:</strong> Mempelajari distribusi dua peubah Gaussian bersama dengan korelasi rho, kurva kontur elips, distribusi bersyarat linear, dan mengapa tak berkorelasi berarti bebas di sini.</p>
  <details>
  <summary><h3>A. Bentuk PDF normal bivariat baku dengan korelasi rho</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan rumus densitas pasangan Normal baku (X, Y) dengan parameter korelasi rho in (-1, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan PDF Normal bivariat baku dan memeriksa kasus khususnya saat $\rho = 0$.</p>
  <h4>Poin bahasan</h4><p>Faktor normalisasi $\frac{1}{2\pi\sqrt{1-\rho^2}}$; bentuk kuadrat $Q(x,y) = \frac{x^2 - 2\rho xy + y^2}{1 - \rho^2}$; saat $\rho = 0$, suku silang lenyap menjadi hasil kali dua Normal baku [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Normal bivariat baku dengan korelasi $\rho \in (-1, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{X,Y}(x, y) = \frac{1}{2\pi\sqrt{1-\rho^2}} \exp\left(-\frac{x^2 - 2\rho xy + y^2}{2(1 - \rho^2)}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $\rho = 0,6$: $\sqrt{1 - 0,36} = 0,8$, sehingga tinggi puncak di $(0, 0)$ naik dari $1/(2\pi) \approx 0,1592$ menjadi $1/(1,6\pi) \approx 0,1989$. Semakin tinggi $|\rho|$, semakin tinggi dan ramping bukit densitasnya! Latihan: periksa apakah $f_{X,Y}(0, 0)$ membesar saat $\rho \to 1$.</p>
  <h4>Batas Cakupan</h4><p>Pada kasus degeneratif $|\rho| = 1$, seluruh massa jatuh pada satu garis lurus sehingga tidak memiliki PDF 2D.</p>
  <h4>Keterkaitan</h4><p>Memperluas pasangan Normal baku independen dari Bab 4 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung normalisasi memakai $\sqrt{1 - \rho}$ alih-alih $\sqrt{1 - \rho^2}$.</p>
  </details>
  <details>
  <summary><h3>B. Kurva kontur elips dan arah kemiringan sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan irisan mendatar z = konstanta dari permukaan Normal bivariat berbentuk elips.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar secara kualitatif bentuk dan orientasi kontur elips untuk $\rho > 0$, $\rho = 0$, dan $\rho \lt 0$.</p>
  <h4>Poin bahasan</h4><p>Persamaan elips $x^2 - 2\rho xy + y^2 = c$; lingkaran saat $\rho = 0$; elips miring naik ($45^\circ$) saat $\rho > 0$; elips miring turun ($-45^\circ$) saat $\rho \lt 0$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kontur isodensitas (level curve): himpunan titik dengan nilai $f_{X,Y}(x, y)$ sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sumbu utama elips baku mengarah sepanjang garis $y = x$ (jika $\rho > 0$) dan $y = -x$ (jika $\rho \lt 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\rho = 0,8$, sumbu panjang elips membentang sepanjang $y = x$ dengan rasio sumbu $\sqrt{(1+0,8)/(1-0,8)} = \sqrt{9} = 3$ (tiga kali lebih panjang dari sumbu pendeknya!). Latihan: hitung rasio sumbu panjang terhadap sumbu pendek saat $\rho = -0,6$.</p>
  <h4>Batas Cakupan</h4><p>Analisis nilai eigen matriks kovariansi umum dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyambung intuisi geometri Bab 8 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $\rho$ memengaruhi titik pusat elips (pusat tetap di $(\mu_X, \mu_Y)$).</p>
  </details>
  <details>
  <summary><h3>C. Distribusi marjinal dan bersyarat Normal bivariat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa irisan Normal bivariat tetap Normal 1D dengan mean linear dan varian konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean dan varian bersyarat $Y \mid (X = x)$ untuk pasangan Normal bivariat umum $(\mu_X, \mu_Y, \sigma_X, \sigma_Y, \rho)$.</p>
  <h4>Poin bahasan</h4><p>Marjinal tetap Normal; bersyarat $Y \mid (X=x) \sim \mathcal{N}\left(\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x - \mu_X),\; \sigma_Y^2(1 - \rho^2)\right)$; fenomena regresi ke arah mean [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat ketertutupan keluarga Normal terhadap marginalisasi dan pengkondisian.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[Y \mid X = x] = \mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x - \mu_X)$, $\mathrm{Var}(Y \mid X = x) = \sigma_Y^2(1 - \rho^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan tinggi ayah $X$ dan tinggi anak $Y$ sama-sama $\mathcal{N}(170, 7^2)$ cm dengan $\rho = 0,5$. Jika seorang ayah bertinggi $x = 184$ cm ($+2\sigma$), rata-rata tinggi anaknya adalah $170 + 0,5(14) = 177$ cm (hanya $+1\sigma$, mundur menuju rata-rata!), dengan $\mathrm{SD}(Y \mid X=184) = 7\sqrt{1 - 0,25} \approx 6,06$ cm. Latihan: hitung $P(Y > 180 \mid X = 184)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada pasangan yang tidak Normal bersama meski marjinalnya masing-masing Normal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fenomena *regression toward the mean* dari Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\sigma_Y^2(1 - \rho)$ sebagai varian bersyarat (seharusnya dikuadratkan: $1 - \rho^2$).</p>
  </details>
  <details>
  <summary><h3>D. Mengapa pada Normal bivariat rho = 0 berarti saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keistimewaan besar Gaussian bersama dibanding contoh tandingan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa untuk pasangan Normal bersama, ketakberkorelasian $\rho = 0$ setara penuh dengan independensi $X \perp Y$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $\rho = 0$ langsung memfaktorkan $f_{X,Y}(x,y) = f_X(x) f_Y(y)$; peringatan bahwa sifat ini khusus untuk Normal *bersama* [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ekuivalensi independensi dan $\rho = 0$ di dalam keluarga Normal bivariat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $(X, Y)$ Normal bivariat, maka $\rho = 0 \iff X \perp Y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh jebakan klasik: ambil $X \sim \mathcal{N}(0, 1)$ dan definisikan $Y = S \cdot X$ dengan $S \in \{-1, +1\}$ acak adil. Keduanya bermarjinal $\mathcal{N}(0, 1)$ dan $\rho = 0$, tetapi jelas tidak bebas karena $|Y| = |X|$ (pasangan $(X, Y)$ ini bukan Normal bersama!). Latihan: buktikan $E[XY] = 0$ pada contoh jebakan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat diperluas ke sembarang pasangan variabel yang hanya bermarjinal Normal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peringatan Bab 8 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengetahui $X$ Normal dan $Y$ Normal secara terpisah otomatis membuat $(X, Y)$ Normal bivariat.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi linear dua peubah Normal bivariat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan aX + bY tetap Normal bila (X, Y) Normal bivariat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan distribusi pasti dari $W = aX + bY$ dan menghitung peluang seperti $P(X > Y)$.</p>
  <h4>Poin bahasan</h4><p>Sifat stabil Normal bersama: $W = aX + bY \sim \mathcal{N}(a\mu_X + b\mu_Y, a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\rho\sigma_X\sigma_Y)$; aplikasi perbandingan dua skor [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Karakterisasi Normal multivariat: setiap kombinasi linear bernilai Normal univariat.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X - Y \sim \mathcal{N}(\mu_X - \mu_Y,\; \sigma_X^2 + \sigma_Y^2 - 2\rho\sigma_X\sigma_Y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua aset memiliki return $X \sim \mathcal{N}(8, 10^2)$ dan $Y \sim \mathcal{N}(6, 10^2)$ dengan $\rho = -0,5$. Portofolio seimbang $W = 0,5X + 0,5Y$ bersebaran Normal dengan mean $7$ dan varian $0,25(100) + 0,25(100) + 2(0,25)(-50) = 25$, sehingga $\mathrm{SD}(W) = 5$ (separuh dari risiko masing-masing aset!). Latihan: hitung $P(X > Y)$ untuk kedua aset tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi portofolio Markowitz banyak aset.</p>
  <h4>Keterkaitan</h4><p>Menyambung varian kombinasi linear Bab 7 Subbab C dan membuka Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung varian $0,5X + 0,5Y$ tanpa mengalikan kovariansi dengan $2(0,5)(0,5)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Normal multivariat dan matriks kovariansi</h2></summary>
<p><strong>Catatan:</strong> Memperluas pasangan bivariat menjadi vektor acak d dimensi X ~ N(mu, Sigma) memakai aljabar matriks kovariansi.</p>
  <details>
  <summary><h3>A. Vektor mean dan matriks kovariansi Sigma</h3></summary>
  <p><strong>Catatan:</strong> Menyusun seluruh varian di diagonal utama dan kovariansi berpasangan di luar diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk vektor $\boldsymbol{\mu}$ dan matriks $\boldsymbol{\Sigma}$ untuk vektor acak $d$ dimensi serta memeriksa sifat simetrisnya.</p>
  <h4>Poin bahasan</h4><p>Diagonal $\Sigma_{ii} = \mathrm{Var}(X_i) \ge 0$; luar diagonal $\Sigma_{ij} = \mathrm{Cov}(X_i, X_j) = \Sigma_{ji}$; hubungan matriks korelasi $\mathbf{R}$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kovariansi $\boldsymbol{\Sigma} = E[(\mathbf{X} - \boldsymbol{\mu})(\mathbf{X} - \boldsymbol{\mu})^T]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $d = 2$: $\boldsymbol{\Sigma} = \begin{pmatrix} \sigma_X^2 & \rho\sigma_X\sigma_Y \\ \rho\sigma_X\sigma_Y & \sigma_Y^2 \end{pmatrix}$, dengan $\det(\boldsymbol{\Sigma}) = \sigma_X^2\sigma_Y^2(1 - \rho^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\sigma_X = 2, \sigma_Y = 3$, dan $\rho = 0,5$, maka $\mathrm{Cov}(X, Y) = 0,5(2)(3) = 3$, sehingga $\boldsymbol{\Sigma} = \begin{pmatrix} 4 & 3 \\ 3 & 9 \end{pmatrix}$ dengan $\det(\boldsymbol{\Sigma}) = 36 - 9 = 27 > 0$. Latihan: susun matriks $\boldsymbol{\Sigma}$ bila $\rho = -0,4$ untuk $\sigma_X, \sigma_Y$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas penduga matriks kovariansi sampel pada data berdimensi sangat tinggi ($d > n$).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 7 dan Bab 8 dalam satu objek aljabar linear.</p>
  <h4>Kesalahan umum</h4><p>Menaruh simpangan baku $\sigma_i$ di diagonal utama alih-alih varian $\sigma_i^2$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat semidefinit positif dan definit positif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tidak sembarang matriks simetris bisa menjadi matriks kovariansi yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu matriks simetris $2 \times 2$ atau $3 \times 3$ sah sebagai matriks kovariansi.</p>
  <h4>Poin bahasan</h4><p>Untuk sembarang vektor $\mathbf{a} \in \mathbb{R}^d$, $\mathrm{Var}(\mathbf{a}^T \mathbf{X}) = \mathbf{a}^T \boldsymbol{\Sigma} \mathbf{a} \ge 0$; uji minor utama (Sylvester) untuk $2 \times 2$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks semidefinit positif (PSD): semua nilai eigen $\ge 0$; definit positif (PD): semua nilai eigen $> 0$ sehingga $\boldsymbol{\Sigma}^{-1}$ ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $2 \times 2$ simetris: PD $\iff \Sigma_{11} > 0$ dan $\Sigma_{11}\Sigma_{22} - \Sigma_{12}^2 > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks $\begin{pmatrix} 4 & 5 \\ 5 & 4 \end{pmatrix}$ tidak sah sebagai matriks kovariansi karena determinannya $16 - 25 = -9 \lt 0$ (menyiratkan $|\rho| = 5/4 > 1$ yang mustahil!). Latihan: periksa apakah $\begin{pmatrix} 1 & 0,8 & 0,8 \\ 0,8 & 1 & -0,8 \\ 0,8 & -0,8 & 1 \end{pmatrix}$ sah (petunjuk: hitung $\mathbf{a}^T\Sigma\mathbf{a}$ untuk $\mathbf{a} = (1, -1, -1)^T$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian dekomposisi spektral matriks simetris diacu dari aljabar linear.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas invers $\boldsymbol{\Sigma}^{-1}$ pada PDF Normal multivariat.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek bahwa semua angka di diagonal positif tanpa mengecek determinan dan minor utamanya.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk PDF normal multivariat dan jarak Mahalanobis</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan PDF d-dimensi dalam bentuk matriks yang ringkas dan bebas indeks rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan mengevaluasi rumus PDF $\mathcal{N}_d(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ serta menafsirkan jarak kuadrat Mahalanobis.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum $f(\mathbf{x}) = (2\pi)^{-d/2}|\boldsymbol{\Sigma}|^{-1/2}\exp(-\frac{1}{2}(\mathbf{x}-\boldsymbol{\mu})^T\boldsymbol{\Sigma}^{-1}(\mathbf{x}-\boldsymbol{\mu}))$; kontur elipsoid konstan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak Mahalanobis: $D_M(\mathbf{x}) = \sqrt{(\mathbf{x} - \boldsymbol{\mu})^T \boldsymbol{\Sigma}^{-1} (\mathbf{x} - \boldsymbol{\mu})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $d = 2$ dengan korelasi $\rho$, $D_M^2$ kembali menjadi bentuk $\frac{z_1^2 - 2\rho z_1 z_2 + z_2^2}{1 - \rho^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\boldsymbol{\Sigma} = \begin{pmatrix} 4 & 0 \\ 0 & 9 \end{pmatrix}$ dengan $\boldsymbol{\mu} = \mathbf{0}$, titik $(2, 3)$ memiliki $D_M^2 = 4/4 + 9/9 = 2$ sehingga jarak Mahalanobisnya $\sqrt{2}$ (memperhitungkan perbedaan skala tiap sumbu). Latihan: hitung $D_M^2$ untuk titik $(4, 0)$ pada distribusi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku ketika $\boldsymbol{\Sigma}$ definit positif (tak singular).</p>
  <h4>Keterkaitan</h4><p>Menyatukan rumus Bab 10 Subbab A menjadi kasus khusus $d = 2$.</p>
  <h4>Kesalahan umum</h4><p>Mengganti jarak Mahalanobis dengan jarak Euclidean biasa saat antar-variabel memiliki skala berbeda atau berkorelasi.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi afin A X + b pada Normal multivariat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kestabilan distribusi Gaussian di bawah pemetaan matriks linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung vektor mean dan matriks kovariansi dari $\mathbf{Y} = \mathbf{A}\mathbf{X} + \mathbf{b}$.</p>
  <h4>Poin bahasan</h4><p>Mean $\mathbf{A}\boldsymbol{\mu} + \mathbf{b}$; kovariansi $\mathbf{A}\boldsymbol{\Sigma}\mathbf{A}^T$; aplikasi membangun Normal berkorelasi dari vektor Normal baku independen (Cholesky) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi afin vektor acak Normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{X} \sim \mathcal{N}_d(\boldsymbol{\mu}, \boldsymbol{\Sigma}) \implies \mathbf{A}\mathbf{X} + \mathbf{b} \sim \mathcal{N}_m(\mathbf{A}\boldsymbol{\mu} + \mathbf{b},\; \mathbf{A}\boldsymbol{\Sigma}\mathbf{A}^T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membangkitkan $(X, Y)$ Normal bivariat baku berkorelasi $\rho$ dari $Z_1, Z_2$ i.i.d. $\mathcal{N}(0,1)$, gunakan $X = Z_1$ dan $Y = \rho Z_1 + \sqrt{1 - \rho^2}\,Z_2$. Cek: $\mathrm{Var}(Y) = \rho^2 + (1-\rho^2) = 1$ dan $\mathrm{Cov}(X, Y) = \rho$! Latihan: bangkitkan pasangan dengan $\rho = -0,6$ dari $(Z_1, Z_2)$.</p>
  <h4>Batas Cakupan</h4><p>Jika baris matriks $\mathbf{A}$ tidak bebas linear, $\mathbf{A}\boldsymbol{\Sigma}\mathbf{A}^T$ menjadi singular (Normal degeneratif).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10 Subbab E ke dimensi sebarang.</p>
  <h4>Kesalahan umum</h4><p>Menulis kovariansi $\mathbf{A}\mathbf{X}$ sebagai $\mathbf{A}\boldsymbol{\Sigma}$ (lupa mengalikan $\mathbf{A}^T$ di sebelah kanan!).</p>
  </details>
  <details>
  <summary><h3>E. Marjinal dan independensi blok pada Normal multivariat</h3></summary>
  <p><strong>Catatan:</strong> Membaca distribusi himpunan bagian vektor hanya dengan mengambil blok matriks yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan distribusi subvektor $\mathbf{X}_1$ dan menguji independensi dua blok $\mathbf{X}_1 \perp \mathbf{X}_2$ dari matriks $\boldsymbol{\Sigma}$.</p>
  <h4>Poin bahasan</h4><p>Pemotongan blok $\boldsymbol{\Sigma} = \begin{pmatrix} \boldsymbol{\Sigma}_{11} & \boldsymbol{\Sigma}_{12} \\ \boldsymbol{\Sigma}_{21} & \boldsymbol{\Sigma}_{22} \end{pmatrix}$; blok $\boldsymbol{\Sigma}_{12} = \mathbf{0} \iff \mathbf{X}_1 \perp \mathbf{X}_2$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi blok dalam vektor Normal bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{X}_1 \sim \mathcal{N}(\boldsymbol{\mu}_1, \boldsymbol{\Sigma}_{11})$; $\mathbf{X}_1 \perp \mathbf{X}_2 \iff \boldsymbol{\Sigma}_{12} = \mathbf{0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathbf{X} = (X_1, X_2, X_3)$ dengan $\boldsymbol{\Sigma} = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 5 \end{pmatrix}$, komponen $X_3$ langsung terbukti bebas dari pasangan $(X_1, X_2)$, sedangkan $X_1$ dan $X_2$ berkorelasi $\rho = 1/\sqrt{6} \approx 0,408$. Latihan: tentukan distribusi marjinal dari $(X_1, X_3)$.</p>
  <h4>Batas Cakupan</h4><p>Rumus pengkondisian blok penuh $\boldsymbol{\mu}_{1|2}$ dan $\boldsymbol{\Sigma}_{1|2}$ (komplemen Schur) cukup disebut sebagai pengayaan statistika multivariat.</p>
  <h4>Keterkaitan</h4><p>Menutup teori utama Bab 1 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira nol pada satu entri $\Sigma_{13} = 0$ sudah membuat seluruh tiga variabel saling bebas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum dua peubah kontinu</h2></summary>
<p><strong>Catatan:</strong> Menghimpun kekeliruan paling sering muncul pada soal integral ganda, dukungan miring, independensi, bersyarat, dan korelasi.</p>
  <details>
  <summary><h3>A. Melupakan ketergantungan batas integral pada dukungan non-persegi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan mengambil integral persegi panjang pada daerah segitiga atau lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan batas variabel dalam selalu memuat fungsi dari variabel luar apabila dukungan berbentuk miring.</p>
  <h4>Poin bahasan</h4><p>Kesalahan menulis $\int_0^1 \int_0^1 2\,dx\,dy = 2$ pada segitiga $0 \le x \le y \le 1$; kewajiban selalu menggambar sketsa sebelum integrasi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan perluasan dukungan (support leakage).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib dukungan: $\iint_{\mathcal{S}} f(x,y)\,dx\,dy = 1$ (tidak boleh lebih atau kurang dari 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x, y) = 2$ pada segitiga $0 \le x \le y \le 1$, memakai batas $[0,1]\times[0,1]$ langsung memberi luas $2$ yang jelas ilegal. Dengan batas benar $\int_0^1\int_x^1 2\,dy\,dx$, hasil tepat $1$. Latihan: perbaiki kesalahan batas pada $f(x, y) = c e^{-x-y}$ untuk $0 \le y \le x$.</p>
  <h4>Batas Cakupan</h4><p>Terutama kritis pada integral marginalisasi dan CDF bersama.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 3 Subbab B dan Bab 9 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan variabel batas saat menukar urutan integrasi dari $dy\,dx$ ke $dx\,dy$.</p>
  </details>
  <details>
  <summary><h3>B. Menyimpulkan independensi hanya dari rumus yang terfaktor</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan bahwa dukungan bukan persegi panjang langsung menggagalkan independensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu memeriksa kedua syarat independensi sekaligus: dukungan produk DAN faktorisasi rumus.</p>
  <h4>Poin bahasan</h4><p>Contoh jebakan $f(x, y) = 8xy$ pada segitiga $0 \le x \le y \le 1$; cek $f_X(x) = 4x(1-x^2)$ dan $f_Y(y) = 4y^3$ sehingga $f_X(x)f_Y(y) \ne 8xy$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi memerlukan faktorisasi indikator dukungan $\mathbf{1}_{\mathcal{S}}(x, y) = \mathbf{1}_A(x)\mathbf{1}_B(y)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorisasi sah penuh: $f_{X,Y}(x, y) = g(x)\mathbf{1}_A(x)\cdot h(y)\mathbf{1}_B(y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x, y) = 8xy$ untuk $0 \le x \le y \le 1$, rumus $8xy$ memang terfaktor, namun indikator $\mathbf{1}_{\{x \le y\}}$ tidak dapat dipisah! Jadi $X$ dan $Y$ tetap bergantung erat. Latihan: uji apakah $f(x, y) = \frac{1}{\pi}$ pada lingkaran $x^2 + y^2 \le 1$ bebas.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila celah dari persegi panjang hanya memiliki luas dua dimensi nol (misal garis $x = y$).</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menutup mata terhadap syarat $0 \le x \le y \le 1$ ketika membaca soal uji independensi.</p>
  </details>
  <details>
  <summary><h3>C. Salah menafsirkan rho = 0 sebagai tidak ada hubungan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah klaim keliru bahwa korelasi nol membuktikan tidak adanya hubungan fungsi apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu menyebutkan batas interpretasi bahwa $\rho$ hanya mengukur hubungan *linear*, kecuali pada Normal bivariat bersama.</p>
  <h4>Poin bahasan</h4><p>Kasus hubungan kuadratik $Y = X^2$, nilai mutlak $Y = |X|$, atau lingkaran; cek grafik sebar (scatter plot) sebelum menyimpulkan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan linearitas koefisien Pearson.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X \perp Y \implies \rho = 0$, namun $\rho = 0 \not\implies X \perp Y$ (secara umum).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data kecepatan kendaraan $X$ dan efisiensi bahan bakar $Y$ yang membentuk huruf U terbalik (efisien di tengah, boros di sangat lambat maupun sangat cepat), nilai $\rho$ bisa mendekati 0 padahal keduanya sangat berkaitan erat. Latihan: berikan satu contoh pasangan variabel yang memiliki $E[Y \mid X] = 0$ namun $X$ dan $Y$ tidak bebas.</p>
  <h4>Batas Cakupan</h4><p>Pada Normal bivariat, $\rho = 0$ memang benar-benar setara independensi.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 8 Subbab C dan Bab 10 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menolak menggunakan suatu fitur $X$ untuk memprediksi $Y$ hanya karena korelasi linearnya nol.</p>
  </details>
  <details>
  <summary><h3>D. Lupa konstanta atau salah penyebut saat menghitung PDF bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembagian dengan marjinal yang salah atau melupakan batas dukungan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu mengecek ulang $\int f_{Y \mid X}(y \mid x)\,dy = 1$ untuk sembarang $x$ di dalam dukungan.</p>
  <h4>Poin bahasan</h4><p>Pembagi $f_{Y \mid X}$ harus $f_X(x)$, bukan $f_Y(y)$; hasil tidak boleh mengandung variabel lain yang tidak sah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi bersyarat terhadap variabel target ($y$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_{-\infty}^{\infty} f_{Y \mid X}(y \mid x)\,dy = 1$ untuk setiap $x$ tetap dengan $f_X(x) > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diperoleh kandidat $f_{Y \mid X}(y \mid x) = \frac{x+y}{x+0,5}$ pada $0 \le y \le 1$, cek cepat integral terhadap $y$: $\frac{x + 0,5}{x + 0,5} = 1$, sah! Jika ternyata terbagi dengan $y + 0,5$, integralnya terhadap $y$ tidak lagi bernilai 1. Latihan: lakukan cek normalisasi pada $f_{X \mid Y}(x \mid y) = x/y^2$ untuk $0 \le x \le y$ (petunjuk: cek faktor 2!).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada titik $x$ dengan $f_X(x) = 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $f_{Y \mid X}(y \mid x) = f_{X \mid Y}(x \mid y)$ (padahal dua hal yang sangat berbeda!).</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Var(X + Y) tanpa memeriksa suku kovariansi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah anggapan otomatis bahwa varian penjumlahan selalu sama dengan jumlah varian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu menuliskan suku lengkap $+2\mathrm{Cov}(X, Y)$ (atau $-2\mathrm{Cov}$ untuk selisih) sebelum membuangnya dengan alasan independensi.</p>
  <h4>Poin bahasan</h4><p>Risiko meremehkan varian portofolio saat dua aset berkorelasi positif; risiko melebih-lebihkan varian lindung nilai saat berkorelasi negatif [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan pengabaian suku silang kovariansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(X \pm Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) \pm 2\,\mathrm{Cov}(X, Y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua komponen saling berkorelasi $\rho = 0,8$ dengan $\sigma_X = \sigma_Y = 10$. Mengira $\mathrm{SD}(X+Y) = \sqrt{100+100} = 14,14$ meleset besar! Nilai sebenarnya $\sqrt{100+100+2(80)} = \sqrt{360} \approx 18,97$. Latihan: hitung $\mathrm{SD}(X - Y)$ untuk korelasi $\rho = 0,8$ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pada sampel independen ($\rho = 0$), suku silang benar-benar nol.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 7 Subbab C dan Bab 8 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathrm{Var}(X - Y) = \mathrm{Var}(X) - \mathrm{Var}(Y)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan densitas bersama</h2></summary>
<p><strong>Catatan:</strong> Latihan lengkap normalisasi, peluang daerah irisan, marginalisasi, dan perhitungan kovariansi/korelasi pada tiga tipe dukungan berbeda.</p>
  <details>
  <summary><h3>A. Latihan normalisasi dan marjinal pada dukungan persegi panjang</h3></summary>
  <p><strong>Catatan:</strong> Studi penuh pada keluarga f(x, y) = c(x^2 + y) di [0, 1] x [0, 2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta $c$, kedua marjinal $f_X, f_Y$, dan menguji independensi secara utuh.</p>
  <h4>Poin bahasan</h4><p>Integral ganda $\int_0^1\int_0^2 (x^2+y)\,dy\,dx = \int_0^1 (2x^2 + 2)\,dx = 2/3 + 2 = 8/3$; sehingga $c = 3/8$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan alur penuh dari kernel ke marjinal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_X(x) = \frac{3}{8}(2x^2 + 2) = \frac{3}{4}(x^2 + 1)$ ($0\le x\le 1$); $f_Y(y) = \frac{3}{8}(\frac{1}{3} + y)$ ($0\le y\le 2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek luas kedua marjinal: $\int_0^1 \frac{3}{4}(x^2+1)\,dx = \frac{3}{4}(4/3) = 1$, dan $\int_0^2 \frac{3}{8}(1/3+y)\,dy = \frac{3}{8}(2/3 + 2) = 1$. Karena $x^2 + y$ tidak dapat difaktorkan menjadi $g(x)h(y)$, maka $X$ dan $Y$ tidak saling bebas. Latihan: hitung $P(X \le 0,5, Y \le 1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan pemecahan subdaerah karena batas konstan.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali Bab 2, Bab 3, dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi $f_X(x)$ dengan $c$ dua kali saat menormalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Latihan dukungan segitiga dan tukar urutan integrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan integral ganda pada dukungan 0 <= y <= x <= 2 untuk f(x, y) = c x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan $c$, kedua marjinal, dan peluang daerah $P(X + Y \le 2)$ dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $c$: $\int_0^2\int_0^x x\,dy\,dx = \int_0^2 x^2\,dx = 8/3 \implies c = 3/8$; marjinal $f_X(x) = \frac{3}{8}x^2$ ($0\le x\le 2$) dan $f_Y(y) = \int_y^2 \frac{3}{8}x\,dx = \frac{3}{16}(4 - y^2)$ ($0\le y\le 2$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan batas bergantung variabel pada segitiga bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $P(X + Y \le 2)$: potongan $y=x$ dan $x+y=2$ berada di $(1, 1)$. Untuk menghitung $P(X + Y \le 2)$ pada $0 \le y \le x \le 2$, titik potong garis $y = x$ dan $x + y = 2$ berada di $(1, 1)$. Dengan urutan $dx\,dy$, rentang $y$ adalah $[0, 1]$ dan untuk tiap $y$ tetap, $x$ bergerak dari $y$ sampai $2 - y$: $P(X + Y \le 2) = \int_0^1 \int_y^{2-y} \frac{3}{8}x\,dx\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi dengan urutan $dx\,dy$ jauh lebih ringkas: $P(X + Y \le 2) = \int_0^1 \int_y^{2-y} \frac{3}{8}x\,dx\,dy = \frac{3}{16}\int_0^1 [(2-y)^2 - y^2]\,dy = \frac{3}{16}\int_0^1 (4 - 4y)\,dy = \frac{3}{16}(2) = 3/8 = 0,375$. Latihan: verifikasi hasil ini dengan menghitung ulang menggunakan urutan $dy\,dx$ (pecah di $x=1$).</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menegaskan manfaat menggambar sketsa sebelum memilih urutan $dx\,dy$ vs $dy\,dx$.</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 9 Subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas $x$ dari $0$ sampai $2-y$ sehingga melewati batas bawah segitiga $y \le x$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan kovariansi dan korelasi pada pasangan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Cov(X, Y) dan rho untuk f(x, y) = 3x/8 pada 0 <= y <= x <= 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lengkap $E[X]$, $E[Y]$, $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$, $E[XY]$, $\mathrm{Cov}(X, Y)$, dan $\rho_{X,Y}$.</p>
  <h4>Poin bahasan</h4><p>Memakai $f_X(x) = \frac{3}{8}x^2$ dan $f_Y(y) = \frac{3}{16}(4-y^2)$; pengecekan $|\rho| \le 1$ dan tanda positif (karena $Y \le X$ membuat $Y$ cenderung besar saat $X$ besar) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan penuh parameter dependensi linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = 3/2$, $E[X^2] = 12/5$, $\mathrm{Var}(X) = 3/20 = 0,15$. $E[Y] = 3/4$, $E[Y^2] = 4/5$, $\mathrm{Var}(Y) = 19/80 = 0,2375$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $Y \mid (X=x) \sim \mathrm{Uniform}(0, x)$, diperoleh $E[Y \mid X] = X/2$ sehingga $E[XY] = E[X^2]/2 = 6/5 = 1,2$. Maka $\mathrm{Cov}(X, Y) = 1,2 - (1,5)(0,75) = 1,2 - 1,125 = 0,075 > 0$, dan $\rho = \frac{0,075}{\sqrt{0,15 \cdot 0,2375}} \approx 0,3974$. Latihan: cek bahwa $E[Y] = E[X/2] = 0,75$ cocok!</p>
  <h4>Batas Cakupan</h4><p>Gunakan pecahan eksak selama perhitungan perantara agar bebas galat pembulatan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan sifat *taking out what is known* (Bab 6) dengan korelasi (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $E[XY]$ lewat perkalian $E[X]E[Y]$ sehingga salah mendapat $\mathrm{Cov} = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan eksponensial independen dan peluang rasio/jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang $P(X > 2Y)$ dan $P(X + Y \le 1)$ pada dua peubah Eksponensial bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi integral ganda tak wajar pada kuadran pertama menggunakan faktorisasi eksponensial.</p>
  <h4>Poin bahasan</h4><p>Pasangan $X \sim \mathrm{Exp}(1), Y \sim \mathrm{Exp}(2)$ bebas ($f = 2e^{-x-2y}$); evaluasi langsung batas $0 \le y \le x/2$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Integral daerah bersudut pada kuadran pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X > 2Y) = \int_0^{\infty} \int_0^{x/2} 2e^{-x-2y}\,dy\,dx = \int_0^{\infty} e^{-x}(1 - e^{-x})\,dx = 1 - 1/2 = 0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil $P(X > 2Y) = 0,5$ sangat elegan karena $2Y \sim \mathrm{Exp}(1)$, sehingga membandingkan $X$ dan $2Y$ sama persis dengan membandingkan dua peubah $\mathrm{Exp}(1)$ identik bebas! Latihan: hitung $P(X + Y \le 1)$ untuk pasangan $X \sim \mathrm{Exp}(1), Y \sim \mathrm{Exp}(2)$ ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi rasio $X/Y$ penuh (dibahas pada Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab D dan Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira $P(X > 2Y) = 0,5$ berarti $P(X > Y) = 0,5$ (sebenarnya $P(X > Y) = 2/3$).</p>
  </details>
  <details>
  <summary><h3>E. Latihan koordinat polar pada cakram dan cincin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang dan jarak kuadrat rata-rata pada distribusi non-seragam berdasar jari-jari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menormalisasi dan mengevaluasi densitas berbentuk $f(x, y) = c(x^2 + y^2)$ pada cakram satuan $x^2 + y^2 \le 1$.</p>
  <h4>Poin bahasan</h4><p>Konversi ke polar memberi $f(r,\theta)r\,dr\,d\theta = c r^3\,dr\,d\theta$; evaluasi $\int_0^{2\pi}\int_0^1 c r^3\,dr\,d\theta = \frac{\pi c}{2} = 1 \implies c = 2/\pi$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas radial pada bidang lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X^2 + Y^2] = \int_0^{2\pi}\int_0^1 r^2 \cdot \frac{2}{\pi}r^3\,dr\,d\theta = 4\int_0^1 r^5\,dr = 2/3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada densitas $f(x, y) = \frac{2}{\pi}(x^2+y^2)$ yang makin padat di tepi cakram, peluang jatuh di separuh luar $r > 0,5$ adalah $1 - \int_0^{2\pi}\int_0^{0,5}\frac{2}{\pi}r^3\,dr\,d\theta = 1 - (0,5)^4 = 15/16 = 0,9375$. Latihan: hitung $E[X^2]$ memakai simetri $E[X^2] = E[Y^2] = \frac{1}{2}E[X^2+Y^2]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinat bola tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali Bab 9 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $r$ sehingga menulis $r^2\,dr\,d\theta$ alih-alih $r^3\,dr\,d\theta$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan bersyarat kontinu</h2></summary>
<p><strong>Catatan:</strong> Melatih konstruksi model dua tahap, hukum harapan/varian total, pembaruan Bayes kontinu, dan prediksi Normal bivariat.</p>
  <details>
  <summary><h3>A. Latihan PDF bersyarat dan peluang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi f_{Y|X}(y|x) dan F_{Y|X}(y|x) pada fungsi non-seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $f_{Y \mid X}(y \mid x)$ dari $f(x, y) = x + y$ di $[0,1]^2$ dan menghitung peluang bersyaratnya.</p>
  <h4>Poin bahasan</h4><p>Pembagian dengan $f_X(x) = x + 0,5$; evaluasi $P(Y > 0,5 \mid X = 0)$ vs $P(Y > 0,5 \mid X = 1)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF bersyarat $f_{Y \mid X}(y \mid x) = \frac{x + y}{x + 0,5}$ ($0 \le y \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(Y > 0,5 \mid X = x) = \int_{0,5}^1 \frac{x+y}{x+0,5}\,dy = \frac{0,5x + 0,375}{x + 0,5}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $x = 0$, $P(Y > 0,5 \mid X=0) = 0,375/0,5 = 0,75$. Saat $x = 1$, $P(Y > 0,5 \mid X=1) = 0,875/1,5 \approx 0,5833$. Terlihat makin besar $x$, makin kecil peluang $Y > 0,5$ (konsisten dengan korelasi negatif pada Bab 8!). Latihan: hitung $E[Y \mid X = x]$ untuk distribusi ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk $0 \le x \le 1$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 Subbab A dan E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika $f(x,y)$ simetris, maka $Y \mid (X=x)$ juga konstan tidak berubah terhadap $x$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan model hierarkis dua tahap (Eksponensial + Uniform)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung marjinal, harapan total, dan varian total ketika X ~ Uniform(1, 2) dan Y | X=x ~ Exp(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tower property dan Eve's law untuk menemukan $E[Y]$ dan $\mathrm{Var}(Y)$ tanpa mencari PDF marjinal $Y$.</p>
  <h4>Poin bahasan</h4><p>Diketahui $E[Y \mid X] = 1/X$ dan $\mathrm{Var}(Y \mid X) = 1/X^2$; evaluasi $\int_1^2 \frac{1}{x}\,dx = \ln 2$ dan $\int_1^2 \frac{1}{x^2}\,dx = 1/2$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Model skala acak hierarkis.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[Y] = E[1/X] = \ln 2 \approx 0,6931$; $\mathrm{Var}(Y) = E[1/X^2] + \mathrm{Var}(1/X) = 2E[1/X^2] - (E[1/X])^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi nilai memberi $\mathrm{Var}(Y) = 2(0,5) - (\ln 2)^2 = 1 - 0,4805 = 0,5195$, sehingga $\mathrm{SD}(Y) \approx 0,7208$ (sedikit lebih besar dari mean $0,6931$ karena variasi laju $X$!). Latihan: hitung PDF bersama $f_{X,Y}(x, y) = x e^{-xy}$ dan cek dukungan.</p>
  <h4>Batas Cakupan</h4><p>Integrasi marjinal penuh $f_Y(y) = \int_1^2 xe^{-xy}\,dx$ cukup rumit sehingga tidak diperlukan bila hanya mencari momen.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan penuh Bab 6 Subbab B dan D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $E[1/X] = 1/E[X] = 1/1,5 = 0,6667$ (melanggar ketaksamaan Jensen).</p>
  </details>
  <details>
  <summary><h3>C. Latihan pembaruan Bayes kontinu (Beta-Binomial)</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui prior Beta(2, 2) setelah mengamati data baru k sukses dari n percobaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter posterior dan mean posterior tanpa menghitung integral penyebut.</p>
  <h4>Poin bahasan</h4><p>Prior $\propto p(1-p)$; likelihood $\propto p^k(1-p)^{n-k}$; posterior $\propto p^{k+1}(1-p)^{n-k+1}$ yaitu $\mathrm{Beta}(k+2, n-k+2)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga prior konjugat Beta terhadap likelihood Binomial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mean posterior untuk $\mathrm{Beta}(\alpha', \beta')$ adalah $\frac{\alpha'}{\alpha' + \beta'}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari prior $\mathrm{Beta}(2, 2)$ (mean $0,5$), bila diamati 7 sukses dari 10 percobaan, posterior menjadi $\mathrm{Beta}(9, 5)$ dengan mean posterior $9/14 \approx 0,6429$ (berada di antara prior $0,5$ dan frekuensi sampel $0,7$!). Latihan: hitung mean posterior jika sampel diperbesar menjadi 70 sukses dari 100 percobaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian konstanta fungsi Beta $\frac{\Gamma(\alpha+\beta)}{\Gamma(\alpha)\Gamma(\beta)}$.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali Bab 5 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mean posterior tidak bergeser kembali ke arah data sampel saat ukuran sampel $n$ membesar.</p>
  </details>
  <details>
  <summary><h3>D. Latihan prediksi dan peluang bersyarat Normal bivariat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi bersyarat nilai ujian akhir given nilai ujian tengah semester.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan prediksi terbaik $E[Y \mid X = x]$, ketidakpastian $\mathrm{SD}(Y \mid X = x)$, dan peluang lulus bersyarat.</p>
  <h4>Poin bahasan</h4><p>Diberikan $X \sim \mathcal{N}(70, 10^2)$, $Y \sim \mathcal{N}(75, 12^2)$, $\rho = 0,75$; prediksi untuk mahasiswa yang memperoleh $x = 82$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prediksi Gaussian bersyarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[Y \mid X = 82] = 75 + 0,75\frac{12}{10}(82 - 70) = 75 + 10,8 = 85,8$; $\mathrm{SD}(Y \mid X=82) = 12\sqrt{1 - 0,75^2} = 12\sqrt{0,4375} \approx 7,94$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang mahasiswa tersebut meraih nilai akhir $Y \ge 90$ adalah $P(Z \ge (90 - 85,8)/7,94) = P(Z \ge 0,53) \approx 0,298$. Bandingkan dengan peluang tanpa tahu $X$: $P(Z \ge 15/12) = P(Z \ge 1,25) \approx 0,106$! Latihan: hitung peluang $Y \lt 75$ bersyarat $X = 60$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pasangan skor benar-benar Normal bivariat tanpa efek batas atas nilai 100.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Bab 10 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan rasio $\sigma_Y/\sigma_X = 12/10$ pada rumus kemiringan prediksi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan E[Y|X] linear vs non-linear</h3></summary>
  <p><strong>Catatan:</strong> Menghitung E[Y|X] pada pasangan yang tidak Normal agar pembaca sadar regresi tidak selalu garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bentuk kurva $E[Y \mid X = x]$ linear (Normal, segitiga seragam) dari non-linear ($x^2$, $1/x$).</p>
  <h4>Poin bahasan</h4><p>Contoh $f(x, y) = 1$ pada daerah di bawah parabola $0 \le y \le x^2$ ($0 \le x \le 1$) dinormalisasi ($c = 3$); $Y \mid X=x \sim \mathrm{Uniform}(0, x^2)$ memberi $E[Y \mid X = x] = x^2/2$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi regresi non-linear $E[Y \mid X = x]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x, y) = 3$ pada $0 \le y \le x^2 \le 1$: $E[Y \mid X = x] = \frac{x^2}{2}$ dan $E[Y] = \int_0^1 \frac{x^2}{2}(3x^2)\,dx = \frac{3}{10} = 0,3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik $x = 0,5$, rata-rata bersyarat $Y$ adalah $0,125$, sedangkan pada $x = 1$, melonjak ke $0,5$. Jelas hubungan ini melengkung kuadratik, bukan garis lurus! Latihan: hitung $\mathrm{Var}(Y \mid X = x)$ untuk model di atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi non-parametrik kernel dari data.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali Bab 6 Subbab A dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksa rumus regresi linear $\mu_Y + \rho\frac{\sigma_Y}{\sigma_X}(x - \mu_X)$ sebagai jawaban eksak $E[Y \mid X = x]$ untuk distribusi non-Normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita dua komponen seri</h2></summary>
<p><strong>Catatan:</strong> Menerapkan sebaran bersama dua peubah kontinu pada sistem teknik dua komponen seri dan paralel, baik independen maupun berkorelasi.</p>
  <details>
  <summary><h3>A. Memodelkan sistem seri dan paralel sebagai min(X, Y) dan max(X, Y)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan diagram blok keandalan menjadi operasi dua variabel acak kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kejadian keandalan sistem seri dan paralel sebagai daerah di bidang $(X, Y)$.</p>
  <h4>Poin bahasan</h4><p>Seri: hidup $> t \iff (X > t \text{ dan } Y > t)$ (kuadran kanan atas); paralel: hidup $> t \iff (X > t \text{ atau } Y > t)$ (komplemen persegi kiri bawah) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Umur sistem seri $S = \min(X, Y)$ dan umur sistem paralel $P = \max(X, Y)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\text{seri}}(t) = P(X > t, Y > t)$ dan $R_{\text{par}}(t) = 1 - P(X \le t, Y \le t) = 1 - F_{X,Y}(t, t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan betapa eratnya hubungan dengan Bab 1 Subbab D: keandalan paralel langsung dibaca dari $1 - F_{X,Y}(t, t)$! Bila komponen bebas, $R_{\text{seri}}(t) = R_X(t)R_Y(t)$ dan $R_{\text{par}}(t) = 1 - F_X(t)F_Y(t)$. Latihan: sketsakan daerah gagal sebelum waktu $t$ untuk sistem seri.</p>
  <h4>Batas Cakupan</h4><p>Sistem $k$-dari-$n$ untuk $n \ge 3$ dibahas dalam teori statistik urutan (order statistics).</p>
  <h4>Keterkaitan</h4><p>Menyatukan CDF bersama (Bab 1) dengan keandalan (Buku 12 Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Tertukar rumus sehingga memakai $R_X(t)R_Y(t)$ untuk sistem paralel.</p>
  </details>
  <details>
  <summary><h3>B. Sistem seri dua komponen Eksponensial independen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keandalan, MTTF, dan peluang komponen mana yang memicu kegagalan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $R_{\text{seri}}(t)$, $\mathrm{MTTF}$, dan $P(X \lt Y)$ untuk komponen $X \sim \mathrm{Exp}(\lambda_1)$ dan $Y \sim \mathrm{Exp}(\lambda_2)$ bebas.</p>
  <h4>Poin bahasan</h4><p>$S = \min(X, Y) \sim \mathrm{Exp}(\lambda_1 + \lambda_2)$; probabilitas penyebab gagal $P(X \lt Y) = \lambda_1/(\lambda_1+\lambda_2)$; independensi antara waktu gagal $S$ dan identitas komponen gagal! [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Model risiko bersaing (competing risks) dua komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\text{seri}}(t) = e^{-(\lambda_1 + \lambda_2)t}$, $\mathrm{MTTF} = \frac{1}{\lambda_1 + \lambda_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa ($\lambda_1 = 0,02$/bln) dan motor ($\lambda_2 = 0,03$/bln) dirangkai seri bebas. Waktu hidup sistem $\mathrm{Exp}(0,05)$ dengan MTTF $= 20$ bulan. Bila sistem rusak, peluang pompa penyebabnya adalah $0,02/0,05 = 40$ persen dan motor $60$ persen. Latihan: hitung peluang sistem bertahan lebih dari 12 bulan.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bebas gugur bila keduanya berbagi sumber listrik yang dapat melonjak serentak.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab D dan Buku 12 Bab 9 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika sistem rusak lebih cepat, peluang motor yang rusak meningkat (pada Eksponensial, identitas komponen rusak bebas dari waktu rusaknya!).</p>
  </details>
  <details>
  <summary><h3>C. Efek korelasi positif pada sistem seri dan paralel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mengasumsikan independensi bisa sangat keliru bila dua komponen berbagi beban atau lingkungan sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keandalan sistem seri/paralel di bawah independensi versus korelasi positif kuat.</p>
  <h4>Poin bahasan</h4><p>Secara umum pada korelasi positif kuat: sistem seri cenderung lebih *tahan* dari taksiran bebas (keduanya tahan/rusak bareng), sedangkan sistem paralel justru jauh lebih *rapuh* dari taksiran bebas! [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko sebab bersama (common-cause failure) akibat ketergantungan positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas Fréchet untuk paralel: $F_{X,Y}(t, t) \le \min(F_X(t), F_Y(t))$. Pada korelasi sempurna $X = Y$: $R_{\text{par}}(t) = R_{\text{seri}}(t) = R_X(t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua kabel paralel sama-sama berpeluang gagal 1 persen secara bebas, peluang sistem paralel gagal adalah $0,01^2 = 0,0001$ (0,01 persen). Namun bila keduanya diletakkan di pipa sama yang bisa terputus sekaligus (korelasi mendekati 1), peluang gagal kembali mendekati $1$ persen (100 kali lebih buruk!). Latihan: bandingkan $R_{\text{seri}}(t)$ pada $X=Y$ vs $X \perp Y$ ketika $R_X(t)=0,9$.</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi penuh memakai kopula Clayton atau Gumbel berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3 Subbab D (marjinal sama, bersama beda).</p>
  <h4>Kesalahan umum</h4><p>Menganggap redundansi paralel selalu memangkas risiko gagal menjadi kuadrat $p^2$ walau keduanya rentan gangguan yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Selisih umur pakai dan peluang satu komponen bertahan jauh lebih lama</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu tambahan hidup komponen cadangan setelah komponen pertama gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung distribusi dan rata-rata waktu sisa $D = |X - Y|$ untuk dua komponen Eksponensial identik bebas.</p>
  <h4>Poin bahasan</h4><p>Karena sifat tanpa ingatan, begitu satu komponen gagal, komponen yang tersisa memiliki sisa umur $\mathrm{Exp}(\lambda)$! Sehingga $E[|X - Y|] = 1/\lambda$ dan $E[\max(X, Y)] = E[\min] + E[|X-Y|] = \frac{1}{2\lambda} + \frac{1}{\lambda} = \frac{3}{2\lambda}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih absolut umur pakai $D = \max(X, Y) - \min(X, Y)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X, Y$ i.i.d. $\mathrm{Exp}(\lambda)$: $E[\min] = \frac{1}{2\lambda}$, $E[|X-Y|] = \frac{1}{\lambda}$, $E[\max] = \frac{3}{2\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua unit server identik dengan rata-rata umur masing-masing 1000 jam, server pertama rata-rata rusak di jam ke-500, lalu server kedua rata-rata bertahan 1000 jam *tambahan*, sehingga total sistem mati di rata-rata jam ke-1500. Latihan: hitung $E[\max(X, Y)]$ jika dua komponen tidak identik ($\lambda_1, \lambda_2$ berbeda).</p>
  <h4>Batas Cakupan</h4><p>Bukti ini berlaku khusus bagi komponen Eksponensial bebas tanpa pembagian beban.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara elegan asal angka $3/(2\lambda)$ pada Buku 12 Bab 18 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $E[|X - Y|] = |E[X] - E[Y]| = 0$.</p>
  </details>
  <details>
  <summary><h3>E. Sistem siaga dingin (cold standby) dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan total waktu hidup T = X + Y ketika komponen kedua baru dinyalakan saat pertama mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MTTF, varian, dan keandalan sistem siaga dingin $T = X + Y$ untuk dua komponen $\mathrm{Exp}(\lambda)$ bebas.</p>
  <h4>Poin bahasan</h4><p>Konvolusi menghasilkan distribusi Erlang(2, $\lambda$): $f_T(t) = \lambda^2 t e^{-\lambda t}$; keandalan $R(t) = e^{-\lambda t}(1 + \lambda t)$; MTTF $= 2/\lambda$ (dua kali lipat!) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem siaga dingin (cold standby): komponen cadangan tidak mengalami keausan selama menunggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\text{standby}}(t) = e^{-\lambda t}(1 + \lambda t)$, $\mathrm{MTTF} = \frac{2}{\lambda}$, $\mathrm{Var}(T) = \frac{2}{\lambda^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\lambda = 0,001$/jam, sistem siaga dingin mencapai MTTF $= 2000$ jam (mengungguli paralel aktif 1500 jam dan seri 500 jam). Peluang bertahan melewati 1000 jam adalah $e^{-1}(1 + 1) = 2e^{-1} \approx 0,7358$ (73,6 persen). Latihan: bandingkan $R(1000)$ untuk seri, paralel aktif, dan siaga dingin.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sakelar pengalih otomatis bekerja sempurna tanpa peluang gagal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konvolusi dari Bab 9 Subbab E ke aplikasi rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem paralel aktif dan siaga dingin mempunyai MTTF yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang bersama</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan teori densitas bersama dengan penaksiran numerik dan empiris peluang pada daerah bidang R^2 menggunakan partisi kisi, batas Fréchet-Hoeffding, dan metode kuadratur sederhana.</p>
  <details>
  <summary><h3>A. Pendekatan kisi persegi untuk integral lipat dua</h3></summary>
  <p><strong>Catatan:</strong> Menaksir P((X, Y) in R) dengan jumlah Riemann dua dimensi pada kisi seragam saat integral tertutup tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung aproksimasi peluang bersama pada daerah bidang memakai titik tengah kisi persegi dan menilai arah galatnya.</p>
  <h4>Poin bahasan</h4><p>Partisi persegi panjang pembungkus $[a, b] \times [c, d]$ menjadi $m \times n$ sel; evaluasi $f_{X,Y}(x_i^*, y_j^*)$ di titik tengah; bobot indikator daerah $R$; perbandingan cepat terhadap solusi eksak pada densitas polinomial [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah kisi $\Delta x = (b-a)/m$, $\Delta y = (d-c)/n$, luas sel $\Delta A = \Delta x \Delta y$, titik tengah sel $(x_i^*, y_j^*)$, dan taksiran Riemann $\hat{p} = \sum_{(x_i^*,y_j^*)\in R} f_{X,Y}(x_i^*, y_j^*)\Delta A$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan kotak pembungkus $[a,b]\times[c,d]$; (2) bagi menjadi $m \times n$ sel; (3) uji apakah titik tengah masuk daerah $R$; (4) jumlahkan $f_{X,Y}\cdot \Delta A$; (5) gandakan $m,n$ untuk memeriksa kestabilan dua desimal [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: taksir $\iint_{[0,1]^2} (x+y)\,dx\,dy$ dengan kisi $2\times 2$ titik tengah: $(0{,}25;0{,}25)\mapsto 0{,}5$, $(0{,}25;0{,}75)\mapsto 1{,}0$, $(0{,}75;0{,}25)\mapsto 1{,}0$, $(0{,}75;0{,}75)\mapsto 1{,}5$; jumlah kali $0{,}25$ menghasilkan $1{,}0$ (eksak). Latihan: taksir $P(X+Y \le 1)$ pada $f_{X,Y}(x,y)=x+y$ di $[0,1]^2$ dengan kisi $4\times 4$ dan bandingkan dengan nilai eksak $1/3$.</p>
  <h4>Batas Cakupan</h4><p>Metode kisi hanya untuk aproksimasi numerik awal; konvergensi lambat pada daerah segitiga atau kurva miring, dan analisis komputasi Monte Carlo lanjutan dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi perhitungan analitik Bab 9 dengan cek numerik sebelum memakai batas peluang di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai sudut kiri-bawah sel pada fungsi naik atau mengabaikan sel yang terpotong batas miring daerah $R$.</p>
  </details>
  <details>
  <summary><h3>B. Batas peluang Fréchet-Hoeffding tanpa asumsi kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Membatasi nilai P(X <= x, Y <= y) hanya dari dua distribusi marjinal saat struktur ketergantungan belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas bawah dan batas atas peluang bersama dari dua peluang marjinal memakai ketaksamaan Fréchet-Hoeffding.</p>
  <h4>Poin bahasan</h4><p>Derivasi batas bawah $\max(0, F_X(x) + F_Y(y) - 1)$ dan batas atas $\min(F_X(x), F_Y(y))$; makna komonoton dan antimonoton; pemakaian batas untuk uji kelayakan model bivariat [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi sebaran bersama $F_{X,Y}(x,y) = P(X \le x, Y \le y)$, marjinal $F_X(x)$ dan $F_Y(y)$, serta interval batas $[L, U]$ dengan $L = \max(0, F_X(x)+F_Y(y)-1)$ dan $U = \min(F_X(x), F_Y(y))$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua kejadian $A=\{X\le x\}$ dan $B=\{Y\le y\}$: karena $P(A\cup B) \le 1$, diperoleh $P(A\cap B) = P(A)+P(B)-P(A\cup B) \ge P(A)+P(B)-1$; karena $A\cap B \subseteq A, B$, diperoleh $P(A\cap B) \le \min(P(A), P(B))$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P(X\le 5)=0{,}7$ dan $P(Y\le 8)=0{,}6$, maka tanpa asumsi kebebasan $0{,}3 \le P(X\le 5, Y\le 8) \le 0{,}6$ (nilai bebas adalah $0{,}42$). Latihan: cari batas $P(X>10, Y>10)$ bila $P(X\le 10)=0{,}85$ dan $P(Y\le 10)=0{,}80$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kopula kontinu (copula) seperti Gaussian atau Clayton secara formal; hanya menetapkan interval kelayakan bebas-model.</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep ketergantungan Bab 4 dan melengkapi batas korelasi pada Bab 8 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengalikan $F_X(x)F_Y(y)$ saat soal hanya menyebutkan dua distribusi marjinal tanpa menyatakan kebebasan.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir peluang ekor bersama dari dua variabel kontinu</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan penaksiran pada kejadian langka kuadran kanan-atas {X > a, Y > b} yang menentukan risiko gagal gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peluang ekor bersama $P(X > a, Y > b)$ dari $1 - F_{X,Y}(a, b)$ serta menaksirnya melalui dekomposisi inklusi-eksklusi.</p>
  <h4>Poin bahasan</h4><p>Identitas survival bivariat $S_{X,Y}(a,b) = 1 - F_X(a) - F_Y(b) + F_{X,Y}(a,b)$; perbandingan kasus bebas vs berkorelasi positif; dampak salah kaprah komplemen [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi survival bersama $S_{X,Y}(a,b) = P(X > a, Y > b)$ dan fungsi survival marjinal $S_X(a) = 1 - F_X(a)$, $S_Y(b) = 1 - F_Y(b)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $S_X(a)$ dan $S_Y(b)$; (2) gunakan $S_{X,Y}(a,b) = 1 - F_X(a) - F_Y(b) + F_{X,Y}(a,b)$; (3) pada kasus bebas, cukup $S_X(a)S_Y(b)$; (4) pada kasus ketergantungan tak diketahui, terapkan batas Fréchet-Hoeffding pada $S_X(a)$ dan $S_Y(b)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $F_X(a)=0{,}9$, $F_Y(b)=0{,}9$, dan $F_{X,Y}(a,b)=0{,}85$, maka $P(X>a, Y>b) = 1 - 0{,}9 - 0{,}9 + 0{,}85 = 0{,}05$ (lima kali lipat nilai bebas $0{,}01$). Latihan: hitung $P(X>2, Y>3)$ untuk $X\sim\mathrm{Eks}(1), Y\sim\mathrm{Eks}(0{,}5)$ bebas dan bandingkan dengan batas maksimum yang mungkin.</p>
  <h4>Batas Cakupan</h4><p>Teori nilai ekstrem multivariat (multivariate extreme value theory) berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kalkulasi daerah ekor Bab 9 dengan analisis keandalan komponen pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(X>a, Y>b) = 1 - F_{X,Y}(a,b)$, padahal ekspresi kanan berarti $P(X>a \text{ atau } Y>b)$.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir densitas bersama dengan histogram dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Membaca data pasangan (x_i, y_i) ke dalam kelas persegi (bin) dua dimensi untuk menaksir permukaan densitas empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun taksiran densitas bersama dari tabel frekuensi dua arah dengan normalisasi luas sel yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pemilihan lebar bin $h_x, h_y$; normalisasi $\hat{f}_{j,k} = n_{j,k} / (N h_x h_y)$; pemeriksaan total volume sama dengan 1; trade-off halus vs bising saat ukuran bin diubah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah pengamatan total $N$, cacah pengamatan pada sel $(j, k)$ sebesar $n_{j,k}$, luas sel $A_{j,k} = h_x h_y$, dan tinggi histogram densitas $\hat{f}_{j,k}$ dalam satuan per kuadrat unit [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus utama: $\hat{f}_{j,k} = \frac{n_{j,k}}{N \cdot h_x \cdot h_y}$. Validasi wajib: $\sum_j \sum_k \hat{f}_{j,k} \cdot h_x h_y = \frac{\sum_{j,k} n_{j,k}}{N} = 1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $N = 200$ pasang data dengan bin $h_x = 2$, $h_y = 5$ (luas $10$), sel dengan $n_{1,2} = 40$ memiliki $\hat{f}_{1,2} = 40 / (200 \cdot 10) = 0{,}02$ (peluang sel tetap $0{,}20$). Latihan: jika lebar bin digandakan sementara cacah sel naik menjadi $90$, hitung perubahan tinggi densitasnya.</p>
  <h4>Batas Cakupan</h4><p>Estimasi densitas kernel (KDE) kontinu dua dimensi dan pemilihan bandwidth optimal tidak diturunkan di sini; cukup histogram bin tetap sebagai jembatan intuisi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi langsung menuju tabel marjinal dan bersyarat diskretisasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan proporsi sel $n_{j,k}/N$ sebagai nilai densitas tanpa membaginya dengan luas sel $h_x h_y$.</p>
  </details>
  <details>
  <summary><h3>E. Validasi hasil taksiran dengan batas teoretis dan pemeriksaan volume</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar uji kewajaran untuk memastikan setiap taksiran numerik maupun empiris mematuhi aksioma peluang bivariat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit keluaran taksiran peluang bersama memakai empat uji kewajaran: tak-negatif, normalisasi, konsistensi marjinal, dan batas Fréchet-Hoeffding.</p>
  <h4>Poin bahasan</h4><p>Empat syarat aksiomatik numerik; toleransi pembulatan kisi; cara mendeteksi kebocoran dukungan pada batas non-persegi; ringkasan alur perbaikan cepat [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat normalisasi $\varepsilon_N = \left|\sum \hat{f}\Delta A - 1\right|$ dan galat marjinal $\varepsilon_M = \max_j \left|\sum_k \hat{p}_{j,k} - \hat{p}_{X,j}\right|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek berurutan: (1) $\hat{f}_{j,k} \ge 0$; (2) $\sum_{j,k} \hat{f}_{j,k}\Delta A = 1 \pm 0{,}01$; (3) marginalisasi baris dan kolom sesuai data 1D; (4) setiap CDF empiris berada di dalam batas Fréchet-Hoeffding [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: taksiran kisi pada $f_{X,Y}(x,y)=2$ di segitiga $0\le x\le y\le 1$ menghasilkan total volume $1{,}12$; galat $0{,}12$ menandakan sel diagonal yang terpotong ikut dihitung penuh. Latihan: periksa apakah matriks peluang $2\times 2$ dengan entri $0{,}3; 0{,}2; 0{,}1; 0{,}45$ lulus empat uji kewajaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kecocokan statistik formal (chi-square goodness-of-fit atau Kolmogorov-Smirnov 2D); topik pengujian hipotesis berada di Buku inferensi statistik.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penaksiran Bab 16 sebelum menyusun tabel ringkas Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memotong nilai taksiran yang melebihi $1$ menjadi $1{,}00$ tanpa melacak bug normalisasi atau batas dukungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel marjinal dan bersyarat</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan permukaan densitas kontinu ke dalam tabel peluang terdiskretisasi agar pola ketergantungan, peluang bersyarat, dan rataan bersyarat mudah dibaca dan diaudit.</p>
  <details>
  <summary><h3>A. Diskretisasi dukungan kontinu ke kisi tabel dua arah</h3></summary>
  <p><strong>Catatan:</strong> Membagi sumbu X dan Y menjadi kelas interval tidak tumpang tindih untuk meringkas distribusi kontinu dalam tabel kontingensi peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun selang kelas $I_j \times J_k$ dan menghitung peluang eksak sel $p_{j,k} = \iint_{I_j \times J_k} f_{X,Y}(x,y)\,dx\,dy$.</p>
  <h4>Poin bahasan</h4><p>Aturan partisi saling lepas dan lengkap; batas setengah terbuka $[a_j, a_{j+1})$; perhitungan massa peluang tiap sel dari densitas kontinu; pencatatan sel struktural nol di luar dukungan segitiga [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas $X$ adalah $I_j = [a_j, a_{j+1})$, kelas $Y$ adalah $J_k = [b_k, b_{k+1})$, dan entri tabel $p_{j,k} = P(X\in I_j, Y\in J_k)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sel di dalam dukungan: $p_{j,k} = \int_{a_j}^{a_{j+1}} \int_{b_k}^{b_{k+1}} f_{X,Y}(x,y)\,dy\,dx$. Untuk sel yang memotong batas miring, gunakan batas integrasi irisan $D \cap (I_j \times J_k)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $f_{X,Y}(x,y)=x+y$ di $[0,1]^2$ dengan kelas $[0;0{,}5)$ dan $[0{,}5;1]$, empat sel memiliki peluang $0{,}125$; $0{,}250$; $0{,}250$; dan $0{,}375$ (jumlah $1{,}000$). Latihan: susun tabel $2\times 2$ untuk $f_{X,Y}(x,y)=2$ di segitiga $0\le x\le y\le 1$ dengan batas potong $0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode optimalisasi bin otomatis (Sturges atau Freedman-Diaconis); fokus pada ketepatan integrasi sel dari densitas diketahui.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil integrasi daerah Bab 9 dan histogram Bab 16 Subbab D dalam format tabel ringkas.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sel segitiga yang hanya terisi separuh dukungan dengan sel persegi penuh di dalam tabel.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun jumlah baris dan kolom sebagai marjinal</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh distribusi marjinal terdiskretisasi langsung dari penjumlahan baris dan kolom tabel bersama serta memeriksa kesesuaiannya dengan f_X dan f_Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung vektor marjinal baris $p_{j\cdot}$ dan kolom $p_{\cdot k}$ lalu mencocokkannya dengan integral marjinal analitik.</p>
  <h4>Poin bahasan</h4><p>Identitas penjumlahan baris $p_{j\cdot} = \sum_k p_{j,k}$ dan kolom $p_{\cdot k} = \sum_j p_{j,k}$; cek ganda total sudut kanan bawah $\sum_j p_{j\cdot} = \sum_k p_{\cdot k} = 1$; pembandingan dengan $F_X(a_{j+1}) - F_X(a_j)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Marjinal baris $p_{j\cdot} = P(X \in I_j)$ dan marjinal kolom $p_{\cdot k} = P(Y \in J_k)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang: pastikan $\sum_k \iint_{I_j\times J_k} f_{X,Y}(x,y)\,dy\,dx = \int_{I_j} f_X(x)\,dx = F_X(a_{j+1}) - F_X(a_j)$ untuk setiap indeks $j$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari tabel $f_{X,Y}=x+y$ ($0{,}125; 0{,}250; 0{,}250; 0{,}375$), marjinal baris adalah $p_{1\cdot}=0{,}375$ dan $p_{2\cdot}=0{,}625$; cek analitik $\int_0^{0{,}5}(x+0{,}5)\,dx = 0{,}125 + 0{,}250 = 0{,}375$. Latihan: hitung kedua marjinal untuk tabel segitiga Bab 17 Subbab A dan verifikasi terhadap $f_X(x)=2(1-x)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas tabel tiga arah atau marginalisasi kubus kontingensi multivariat.</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep densitas marjinal Bab 3 dalam representasi tabel diskret yang siap dibagi untuk peluang bersyarat.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan entri sel menjadi dua desimal lalu membiarkan jumlah baris berbeda dari $1{,}00$ tanpa catatan pembulatan.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi baris untuk membentuk tabel bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membagi setiap entri baris dengan marjinal barisnya agar diperoleh distribusi bersyarat Y | X dalam kelas I_j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel distribusi bersyarat baris $p_{k|j} = p_{j,k}/p_{j\cdot}$ dan kolom $p_{j|k} = p_{j,k}/p_{\cdot k}$ tanpa tertukar pembaginya.</p>
  <h4>Poin bahasan</h4><p>Peluang bersyarat baris $P(Y\in J_k \mid X\in I_j) = p_{j,k}/p_{j\cdot}$; peluang bersyarat kolom $P(X\in I_j \mid Y\in J_k) = p_{j,k}/p_{\cdot k}$; keharusan jumlah tiap baris bersyarat bernilai $1$; syarat penyebut positif $p_{j\cdot} > 0$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks bersyarat baris $P_{Y|X}$ dengan baris berjumlah $1$ dan matriks bersyarat kolom $P_{X|Y}$ dengan kolom berjumlah $1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $p_{j\cdot} > 0$; (2) bagi tiap sel baris $j$ dengan $p_{j\cdot}$; (3) periksa $\sum_k p_{k|j} = 1$; (4) bandingkan dua baris berbeda untuk mendeteksi adanya ketergantungan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tabel $f_{X,Y}=x+y$, baris pertama ($p_{1\cdot}=0{,}375$) menjadi $P(Y\lt 0{,}5\mid X\lt 0{,}5)=0{,}125/0{,}375=1/3$ dan $P(Y\ge 0{,}5\mid X\lt 0{,}5)=2/3$; baris kedua ($p_{2\cdot}=0{,}625$) menjadi $0{,}4$ dan $0{,}6$. Latihan: hitung matriks $P_{X|Y}$ untuk tabel segitiga Bab 17 Subbab A.</p>
  <h4>Batas Cakupan</h4><p>Distribusi bersyarat pada kelas interval tidak sama persis dengan $f_{Y|X}(y|x)$ di titik tengah interval; perbedaan ini akibat perataan di dalam sel.</p>
  <h4>Keterkaitan</h4><p>Menyambung definisi densitas bersyarat Bab 5 dan menyiapkan deteksi visual ketergantungan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membagi entri sel dengan total keseluruhan $1$ atau dengan marjinal kolom saat soal meminta syarat pada $X$.</p>
  </details>
  <details>
  <summary><h3>D. Mendeteksi ketergantungan dari profil baris yang berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perbedaan antarbaris pada tabel bersyarat untuk membedakan kebebasan dari ketergantungan positif atau negatif secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyimpulkan apakah $X$ dan $Y$ tampak bebas, berkorelasi positif, atau berkorelasi negatif dari pola profil baris tabel bersyarat.</p>
  <h4>Poin bahasan</h4><p>Uji kesamaan produk $p_{j,k} = p_{j\cdot} p_{\cdot k}$ pada setiap sel; perbandingan pergeseran massa baris saat $j$ meningkat; selisih rasio peluang bersyarat; catatan bahwa nol korelasi linear masih bisa menyembunyikan profil berbentuk U [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih ketergantungan sel $d_{j,k} = p_{j,k} - p_{j\cdot} p_{\cdot k}$ dan profil baris $\mathbf{r}_j = (p_{1|j}, p_{2|j}, \text{hingga } p_{K|j})$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: jika seluruh baris $\mathbf{r}_j$ identik (setara $d_{j,k} = 0$ untuk semua $j,k$), kedua peubah diskretisasi bebas; jika massa bergeser ke kanan saat $j$ naik, asosiasi positif [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $f_{X,Y}=x+y$, saat $X$ naik dari $[0;0{,}5)$ ke $[0{,}5;1]$, $P(Y\ge 0{,}5\mid X)$ justru turun dari $0{,}667$ ke $0{,}600$, sesuai korelasi negatif $\rho = -1/11$! Latihan: periksa $d_{1,1}$ pada tabel segitiga $0\le x\le y\le 1$ dan tafsirkan arah asosiasinya.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan kebebasan pada tabel $2\times 2$ kasar tidak menjamin kebebasan densitas kontinu asli; perlu pemeriksaan analitik Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda kovariansi Bab 8 dengan tampilan visual tabel bersyarat sebelum menghitung rataan bersyarat di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan fungsi densitas $f_{X,Y}(x,y)=x+y$ berkorelasi positif hanya karena dua peubahnya sama-sama muncul positif di rumus.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung rataan bersyarat aproksimasi dari tabel</h3></summary>
  <p><strong>Catatan:</strong> Menaksir kurva regresi E[Y | X] menggunakan titik tengah kelas interval Y yang diboboti peluang bersyarat baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran $E[Y \mid X\in I_j]$ dari tabel bersyarat serta memeriksa hukum harapan total pada tingkat tabel.</p>
  <h4>Poin bahasan</h4><p>Pembobotan titik tengah kelas $m_k$ oleh $p_{k|j}$; verifikasi $\sum_j p_{j\cdot}\,\hat{E}[Y\mid X\in I_j] = \hat{E}[Y]$; perbandingan terhadap kurva eksak $E[Y\mid X=x]$ di titik tengah $I_j$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik tengah kelas $Y$ yaitu $m_k = (b_k + b_{k+1})/2$ dan taksiran rataan bersyarat $\hat{E}[Y\mid X\in I_j] = \sum_k m_k p_{k|j}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan $m_k$ tiap kolom; (2) kalikan baris matriks $P_{Y|X}$ dengan vektor $m_k$; (3) jumlahkan untuk mendapat $\hat{E}[Y\mid X\in I_j]$; (4) cek ulang dengan rata-rata berbobot $p_{j\cdot}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tabel $f_{X,Y}=x+y$ dengan $m_1=0{,}25$ dan $m_2=0{,}75$, diperoleh $\hat{E}[Y\mid X\lt 0{,}5] = 0{,}25(1/3)+0{,}75(2/3) = 0{,}583$ dan $\hat{E}[Y\mid X\ge 0{,}5] = 0{,}25(0{,}4)+0{,}75(0{,}6) = 0{,}550$; total berbobot $= 0{,}375(0{,}583)+0{,}625(0{,}550)=0{,}5625$ (mendekati eksak $7/12 \approx 0{,}583$). Latihan: hitung $\hat{E}[Y\mid X\in I_j]$ untuk tabel segitiga Bab 17 Subbab A.</p>
  <h4>Batas Cakupan</h4><p>Pada kelas ekor terbuka (misalnya $Y \ge 10$), titik tengah tidak terdefinisi sehingga wajib memakai rataan ekor teoretis atau batas terpangkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan harapan bersyarat kontinu Bab 6 dengan komputasi tabel praktis untuk kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai peluang bersama $p_{j,k}$ alih-alih peluang bersyarat $p_{k|j}$ saat menghitung rataan bersyarat per baris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus ketahanan dua bagian alat</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh perangkat densitas bersama, marjinal, bersyarat, kovariansi, dan peluang ekor pada kajian kasus utuh keandalan dua subsistem alat yang saling berinteraksi.</p>
  <details>
  <summary><h3>A. Merumuskan model umur dua komponen berinteraksi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan asumsi fisik, ruang dukungan waktu positif, dan model kejut bersama (common shock) atau beban berbagi untuk dua komponen kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan pasangan umur $(T_1, T_2)$ dengan parameter laju kegagalan individual dan parameter interaksi yang jelas satuannya.</p>
  <h4>Poin bahasan</h4><p>Identifikasi konfigurasi seri vs paralel; dukungan $t_1 > 0, t_2 > 0$; pengenalan model Marshall-Olkin sederhana melalui tiga waktu eksponensial bebas $(Z_1, Z_2, Z_{12})$ dengan $T_1 = \min(Z_1, Z_{12})$, $T_2 = \min(Z_2, Z_{12})$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kegagalan sendiri $\lambda_1, \lambda_2$ (per 1.000 jam), laju kejut bersama $\lambda_{12}$ (per 1.000 jam), dan fungsi survival bersama $S(t_1, t_2) = P(T_1 > t_1, T_2 > t_2)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model kejut bersama: $S(t_1, t_2) = \exp(-\lambda_1 t_1 - \lambda_2 t_2 - \lambda_{12}\max(t_1, t_2))$. Perhatikan bahwa komponen tunggal memiliki marjinal eksponensial dengan laju $\lambda_i + \lambda_{12}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dan segel memiliki $\lambda_1=0{,}2$, $\lambda_2=0{,}3$, dan kejut lonjakan tekanan $\lambda_{12}=0{,}1$ per 1.000 jam. Peluang keduanya hidup melewati $1.000$ jam adalah $S(1,1) = e^{-(0{,}2+0{,}3+0{,}1)} = e^{-0{,}6} \approx 0{,}5488$. Latihan: hitung nilai yang sama jika kejut bersama diabaikan ($\lambda_{12}=0$, laju marjinal tetap $0{,}3$ dan $0{,}4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas komponen dengan penuaan Weibull terkopel atau perbaikan berulang (renewal process); fokus pada model waktu gagal pertama.</p>
  <h4>Keterkaitan</h4><p>Menerapkan fungsi survival bersama Bab 16 Subbab C dan memperluas soal cerita seri Bab 15 ke kasus dua komponen tak bebas.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $S(t_1, t_2) = S_1(t_1)S_2(t_2)$ saat ada sumber gangguan bersama seperti lonjakan tegangan atau suhu.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan peluang hidup sistem seri dan paralel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan sistem $T_{\text{seri}} = \min(T_1, T_2)$ dan $T_{\text{par}} = \max(T_1, T_2)$ ketika kedua bagian mengalami kejut bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fungsi survival, CDF, dan waktu rata-rata gagal (MTTF) sistem seri maupun paralel pada model bivariat tak bebas.</p>
  <h4>Poin bahasan</h4><p>Identitas $P(\min(T_1,T_2) > t) = S(t,t)$; identitas $P(\max(T_1,T_2) > t) = S_1(t) + S_2(t) - S(t,t)$; integrasi $\mathrm{MTTF} = \int_0^\infty S_{\text{sis}}(t)\,dt$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan sistem $R_{\text{sis}}(t) = P(T_{\text{sis}} > t)$ dan Mean Time To Failure $\mathrm{MTTF} = E[T_{\text{sis}}]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Seri: $R_{\text{seri}}(t) = e^{-(\lambda_1+\lambda_2+\lambda_{12})t}$, sehingga $\mathrm{MTTF}_{\text{seri}} = \frac{1}{\lambda_1+\lambda_2+\lambda_{12}}$. Paralel: $R_{\text{par}}(t) = e^{-(\lambda_1+\lambda_{12})t} + e^{-(\lambda_2+\lambda_{12})t} - e^{-(\lambda_1+\lambda_2+\lambda_{12})t}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\lambda_1=0{,}2, \lambda_2=0{,}3, \lambda_{12}=0{,}1$ per 1.000 jam: $\mathrm{MTTF}_{\text{seri}} = 1/0{,}6 \approx 1.667$ jam; $\mathrm{MTTF}_{\text{par}} = 1/0{,}3 + 1/0{,}4 - 1/0{,}6 \approx 4.167$ jam. Latihan: bandingkan dengan $\mathrm{MTTF}_{\text{par}}$ kasus bebas ($\lambda_1'=0{,}3, \lambda_2'=0{,}4, \lambda_{12}'=0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem $k$-out-of-$n$ dengan lebih dari dua subsistem.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan paralel aktif vs siaga pada Bab 15 dan menyiapkan analisis bersyarat di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus paralel bebas $1 - (1-R_1)(1-R_2)$ ketika kedua komponen terhubung pada satu sumber kejut bersama.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung peluang kegagalan bersama dan komponen singular</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena unik model Marshall-Olkin bahwa sebagian massa peluang terkonsentrasi tepat di garis diagonal t_1 = t_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang kedua komponen gagal serentak $P(T_1 = T_2)$ dan memahami mengapa model ini bukan murni kontinu absolut.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi kejadian $T_1 = T_2 \iff Z_{12} \lt  \min(Z_1, Z_2)$; perbandingan kompetisi tiga jam eksponensial; bagian kontinu absolut di luar diagonal vs bagian singular di garis $t_1 = t_2$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Massa singular $p_{\text{diag}} = P(T_1 = T_2)$ yang hidup pada garis berdimensi satu di bidang $\mathbb{R}^2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat kompetisi eksponensial bebas: $P(T_1 = T_2) = P(Z_{12} \lt  \min(Z_1, Z_2)) = \frac{\lambda_{12}}{\lambda_1 + \lambda_2 + \lambda_{12}}$. Untuk $T_1 \lt  T_2$, lajunya adalah $\frac{\lambda_1}{\lambda_1+\lambda_2+\lambda_{12}}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda_1=0{,}2, \lambda_2=0{,}3, \lambda_{12}=0{,}1$, tepat $0{,}1/0{,}6 = 1/6 \approx 16{,}7\%$ kejadian menghasilkan kegagalan serentak ($T_1 = T_2$). Latihan: hitung $P(T_1 \lt  T_2)$ dan $P(T_2 \lt  T_1)$ lalu pastikan jumlah ketiganya sama dengan $1$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori ukuran Lebesgue untuk dekomposisi singular tidak diturunkan secara formal; cukup interpretasi fisis dan nilai eksaknya.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali syarat kontinuitas absolut yang dibahas di Bab 2 Subbab A dengan contoh tandingan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $P(T_1 = T_2) = 0$ secara otomatis untuk setiap pasangan peubah yang masing-masing marjinalnya kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung umur sisa bersyarat komponen kedua</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui taksiran keandalan komponen kedua saat komponen pertama diketahui telah gagal pada waktu t_1 = s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan penurunan peluang hidup komponen kedua ketika informasi kegagalan komponen pertama diamati.</p>
  <h4>Poin bahasan</h4><p>Peluang bertahan $P(T_2 > s + h \mid T_1 = s)$ pada kondisi gagal sendiri vs gagal serentak; perbandingan dengan nilai tanpa informasi $P(T_2 > s + h)$; implikasi terhadap jadwal inspeksi pemeliharaan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas kegagalan seketika bersamaan $\alpha_1 = \frac{\lambda_{12}}{\lambda_1 + \lambda_{12}}$ saat komponen 1 gagal, dan peluang komponen 2 tetap hidup sesaat setelah $s$ sebesar $1 - \alpha_1$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $h > 0$: $P(T_2 > s + h \mid T_1 = s) = \frac{\lambda_1}{\lambda_1 + \lambda_{12}} \exp(-(\lambda_2 + \lambda_{12})h)$ bila $T_2$ belum ikut gagal saat kejut bersama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\lambda_1=0{,}2, \lambda_2=0{,}3, \lambda_{12}=0{,}1$, begitu komponen 1 gagal di $s=1.000$ jam, ada peluang $0{,}1/0{,}3 = 1/3$ bahwa komponen 2 langsung gagal saat itu juga; jika selamat, peluang hidup tambahan $h=1.000$ jam adalah $e^{-0{,}4} \approx 0{,}6703$. Latihan: hitung $P(T_2 > 2 \mid T_1 = 1)$ secara menyeluruh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembaruan parameter laju kegagalan secara Bayesian dari data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan intuisi pengirisan bersyarat Bab 5 dan Bab 6 ke keputusan pemeliharaan prediktif.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lompatan probabilitas kegagalan serentak $\alpha_1$ saat mengevaluasi peluang bertahan sesudah $s$.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur kovariansi dan korelasi antar umur komponen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa erat umur dua subsistem bergerak bersama akibat intensitas kejut bersama relatif terhadap laju kegagalan sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung korelasi Pearson antara $T_1$ dan $T_2$ dalam model kejut bersama dan menilai sensitivitasnya terhadap $\lambda_{12}$.</p>
  <h4>Poin bahasan</h4><p>Identitas korelasi Marshall-Olkin $\rho(T_1, T_2) = \frac{\lambda_{12}}{\lambda_1 + \lambda_2 + \lambda_{12}}$; kasus ekstrem $\lambda_{12}=0$ (bebas, $\rho=0$) dan $\lambda_1=\lambda_2=0$ (identik, $\rho=1$); hubungan dengan proporsi gagal serentak [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kovariansi $\mathrm{Cov}(T_1, T_2)$ dalam satuan $(1.000\text{ jam})^2$ dan korelasi tak berdimensi $\rho \in [0, 1]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Melalui integrasi identitas Hoeffding $\mathrm{Cov}(T_1, T_2) = \iint [S(t_1,t_2) - S_1(t_1)S_2(t_2)]\,dt_1\,dt_2$, diperoleh hasil rapi $\rho(T_1, T_2) = \frac{\lambda_{12}}{\lambda_1 + \lambda_2 + \lambda_{12}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda_1=0{,}2, \lambda_2=0{,}3, \lambda_{12}=0{,}1$, korelasinya $\rho = 0{,}1/0{,}6 = 1/6 \approx 0{,}167$. Jika proteksi lonjakan tekanan memotong $\lambda_{12}$ menjadi $0{,}02$, korelasi turun menjadi $0{,}02/0{,}52 \approx 0{,}038$. Latihan: hitung $\mathrm{Cov}(T_1, T_2)$ dari $\rho \sigma_1 \sigma_2$ dengan $\sigma_1=1/0{,}3$ dan $\sigma_2=1/0{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi peringkat Spearman atau Kendall tau untuk model Marshall-Olkin non-eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan identitas kovariansi Bab 8 langsung dengan keandalan fisik dua subsistem.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai $\rho = 0{,}167$ dengan kekuatan kausal tunggal tanpa meninjau besarnya laju kegagalan independen $\lambda_1, \lambda_2$.</p>
  </details>
  <details>
  <summary><h3>F. Menyusun ringkasan desain dan rekomendasi mitigasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan seluruh angka kajian kasus menjadi perbandingan kuantitatif antara tiga opsi desain: redundansi biasa, komponen lebih kuat, dan isolasi kejut bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dampak tiga intervensi rekayasa terhadap $\mathrm{MTTF}_{\text{par}}$ dan risiko gagal serentak dalam satu tabel keputusan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tiga skenario parameter; trade-off antara memperkecil $\lambda_1/\lambda_2$ vs memperkecil $\lambda_{12}$; batasan asumsi stasioner; catatan kebutuhan uji lapangan untuk mengkalibrasi parameter [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pengurangan risiko $\Delta P = 1 - P_{\text{baru}}/P_{\text{awal}}$ untuk peluang gagal serentak dalam jendela operasi $T_0 = 1.000$ jam [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit desain: (1) tetapkan baseline $(\lambda_1, \lambda_2, \lambda_{12})$; (2) hitung $\mathrm{MTTF}_{\text{par}}$, $R_{\text{par}}(T_0)$, dan $P(T_1=T_2)$ untuk tiap opsi; (3) urutkan berdasarkan peningkatan keandalan per unit usaha [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan $\lambda_{12}$ dari $0{,}1$ ke $0$ sambil menjaga laju marjinal komponen tetap ($\lambda_1'=0{,}3, \lambda_2'=0{,}4$) tidak mengubah umur komponen tunggal tetapi menghapus peluang gagal serentak $16{,}7\%$ dan menaikkan $\mathrm{MTTF}_{\text{par}}$ dari $4.167$ jam menjadi $1/0{,}3 + 1/0{,}4 - 1/0{,}7 \approx 4.405$ jam. Latihan: bandingkan kenaikan $\mathrm{MTTF}_{\text{par}}$ bila $\lambda_1$ diturunkan dari $0{,}2$ ke $0{,}1$ saat $\lambda_{12}=0{,}1$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan optimasi biaya siklus hidup (life-cycle cost optimization); berfokus pada perbandingan metrik probabilitas keandalan.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian terapan sebelum masuk ke transformasi analitik dua peubah pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih opsi penggandaan komponen identik sambil membiarkan sumber kejut bersama tak terisolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Transformasi dua peubah dan Jacobian</h2></summary>
<p><strong>Catatan:</strong> Membangun metode perubahan variabel dua dimensi menggunakan determinan matriks Jacobian untuk menurunkan densitas pasangan peubah baru (U, V) = g(X, Y).</p>
  <details>
  <summary><h3>A. Makna geometris determinan Jacobian sebagai faktor luas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa perkalian dengan |det(J)| diperlukan untuk menjaga volume peluang saat memetakan elemen luas dx dy ke du dv.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan $|\det(\partial(x,y)/\partial(u,v))|$ sebagai rasio pembesaran luas lokal antara bidang $(X, Y)$ dan bidang $(U, V)$.</p>
  <h4>Poin bahasan</h4><p>Analogi perubahan variabel 1D $|dx/du|$; jajar genjang lokal yang dibentuk vektor turunan parsial; syarat nilai mutlak agar densitas baru tetap tak-negatif; pemetaan polar $(r,\theta)\mapsto (r\cos\theta, r\sin\theta)$ menghasilkan faktor $r$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks Jacobian invers $\mathbf{J} = \begin{pmatrix} \partial x/\partial u & \partial x/\partial v \\ \partial y/\partial u & \partial y/\partial v \end{pmatrix}$ dan determinannya $\frac{\partial(x,y)}{\partial(u,v)} = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konservasi volume peluang: $f_{X,Y}(x,y)\,dx\,dy = f_{U,V}(u,v)\,du\,dv$, sehingga $f_{U,V}(u,v) = f_{X,Y}(x(u,v), y(u,v)) \left|\frac{\partial(x,y)}{\partial(u,v)}\right|$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk koordinat polar $x = r\cos\theta, y = r\sin\theta$, $\det(\mathbf{J}) = r(\cos^2\theta + \sin^2\theta) = r$, sehingga elemen luas berubah menjadi $r\,dr\,d\theta$. Latihan: hitung $|\det(\mathbf{J})|$ untuk transformasi linear $x = 2u + v, y = u - 3v$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pemetaan terdiferensialkan kontinu ($C^1$) satu-ke-satu atau potongan satu-ke-satu pada dimensi dua; dimensi $d > 2$ hanya disinggung singkat di subbab E.</p>
  <h4>Keterkaitan</h4><p>Menyambung perubahan skala satu dimensi di Buku 12 dengan pemetaan bidang dua dimensi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang tanda nilai mutlak pada determinan Jacobian sehingga densitas hasil bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Rumus perubahan variabel satu-ke-satu dan pelacakan dukungan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah baku lima tahap untuk menurunkan f_{U,V}(u,v) lengkap dengan batas dukungan baru yang sering berubah bentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur transformasi bivariat satu-ke-satu termasuk mengubah pertidaksamaan dukungan $(x,y)$ menjadi pertidaksamaan $(u,v)$.</p>
  <h4>Poin bahasan</h4><p>Lima langkah: definisi $(u,v)$, inversi ke $(x(u,v), y(u,v))$, hitung $|\det(\partial(x,y)/\partial(u,v))|$, substitusi ke $f_{X,Y}$, petakan seluruh batas dukungan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi bijektif $T: D_{X,Y} \to D_{U,V}$ dengan peta balik $T^{-1}(u,v) = (x(u,v), y(u,v))$ dan dukungan baru $D_{U,V} = T(D_{X,Y})$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat hubungan kebalikan Jacobian: $\left|\frac{\partial(x,y)}{\partial(u,v)}\right| = \left|\frac{\partial(u,v)}{\partial(x,y)}\right|^{-1}$, berguna bila lebih mudah menurunkan $(u,v)$ terhadap $(x,y)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $X,Y \overset{\text{iid}}{\sim} U(0,1)$ dan $U = X+Y, V = X-Y$, maka $x=(u+v)/2, y=(u-v)/2$, $|\det(\mathbf{J})| = 1/2$, dan dukungan berubah menjadi belah ketupat $0 \lt  u+v \lt  2$ dan $0 \lt  u-v \lt  2$. Latihan: turunkan $f_{U,V}(u,v)$ untuk $U = X, V = X+Y$ pada $X,Y \overset{\text{iid}}{\sim} \mathrm{Eks}(1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan singular dengan determinan Jacobian nol (misalnya $U = X+Y, V = 2X+2Y$).</p>
  <h4>Keterkaitan</h4><p>Menyediakan pembuktian alternatif yang lebih umum daripada metode CDF khusus untuk jumlah dan selisih pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan batas dukungan $u$ dan $v$ sebagai kotak bebas padahal pertidaksamaan asli $x > 0, y > 0$ mengaitkan keduanya.</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan densitas rasio dan hasil kali lewat peubah bantu</h3></summary>
  <p><strong>Catatan:</strong> Memakai peubah bantu sederhana V = X untuk mengubah transformasi satu keluaran U = Y/X atau U = XY menjadi masalah bivariat lalu memarginalisasi V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan densitas rasio $U = Y/X$ dan hasil kali $U = XY$ dari sepasang peubah kontinu menggunakan metode peubah bantu.</p>
  <h4>Poin bahasan</h4><p>Pilihan peubah bantu $V = X$; inversi $x = v, y = uv$ (rasio) atau $y = u/v$ (hasil kali); Jacobian $|v|$ dan $1/|v|$; integrasi marjinal terhadap $v$ pada dukungan yang valid [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah bantu (auxiliary variable) $V$ yang dipilih agar $(U, V)$ bersifat satu-ke-satu dan mudah diintegralkan terhadap $v$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rasio $U = Y/X$: $f_U(u) = \int_{-\infty}^{\infty} |v|\,f_{X,Y}(v, uv)\,dv$. Untuk hasil kali $U = XY$: $f_U(u) = \int_{-\infty}^{\infty} \frac{1}{|v|}\,f_{X,Y}\left(v, \frac{u}{v}\right)\,dv$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $X, Y \overset{\text{iid}}{\sim} \mathrm{Eks}(\lambda)$, ambil $U = Y/X$ dan $V = X$ ($u>0, v>0$); $f_{U,V}(u,v) = v \lambda^2 e^{-\lambda v(1+u)}$; integrasi $v$ dari $0$ ke $\infty$ menghasilkan $f_U(u) = \frac{1}{(1+u)^2}$ untuk $u > 0$. Latihan: turunkan densitas $U = X/(X+Y)$ untuk $X,Y \overset{\text{iid}}{\sim} \mathrm{Eks}(1)$ dan kenali distribusinya ($U(0,1)$).</p>
  <h4>Batas Cakupan</h4><p>Untuk rasio dua normal standar $Z_1/Z_2$ (Cauchy), nilai harapan tidak ada; fokus pada penurunan densitas tanpa membahas teori ekor berat lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik marginalisasi Bab 3 dan membuka jalan menuju distribusi $t$, $F$, dan Beta di Buku inferensi statistik.</p>
  <h4>Kesalahan umum</h4><p>Menghapus faktor $|v|$ saat menghitung rasio atau melupakan batas bawah $v > \max(0, u)$ ketika dukungan awal terbatas di $[0,1]^2$.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi jumlah dan pembuktian Beta-Gamma</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat kebebasan indah antara jumlah T = X + Y dan proporsi W = X / (X + Y) untuk dua peubah Gamma bebas berlaju sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan transformasi $(T, W) = (X+Y, X/(X+Y))$ pada pasangan Gamma bebas dan membuktikan kebebasan keduanya.</p>
  <h4>Poin bahasan</h4><p>Inversi $x = tw, y = t(1-w)$; Jacobian $\det(\mathbf{J}) = t$; faktorisasi $f_{T,W}(t,w) = f_T(t)\cdot f_W(w)$; identifikasi $T \sim \mathrm{Gamma}(a+b, \lambda)$ dan $W \sim \mathrm{Beta}(a, b)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Gamma $\Gamma(a) = \int_0^\infty z^{a-1}e^{-z}\,dz$ dan fungsi Beta $B(a,b) = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $x = tw, y = t(1-w)$ ($t>0, 0\lt w\lt 1$): $f_{T,W}(t,w) = \left[\frac{\lambda^{a+b}}{\Gamma(a+b)}t^{a+b-1}e^{-\lambda t}\right] \cdot \left[\frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}w^{a-1}(1-w)^{b-1}\right]$ [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $a=b=1$ (dua eksponensial $\lambda$), $T = X+Y \sim \mathrm{Gamma}(2, \lambda)$ dan $W = X/(X+Y) \sim \mathrm{Beta}(1,1) = U(0,1)$, dan keduanya saling bebas. Latihan: hitung $E[TW]$ memakai kebebasan dan cocokkan dengan $E[X] = a/\lambda$.</p>
  <h4>Batas Cakupan</h4><p>Jika laju $\lambda_1 \neq \lambda_2$, jumlah dan proporsi tidak lagi saling bebas; kasus itu tidak dibahas lebih jauh di sini.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat kebebasan Bab 4 dan menjadi salah satu hasil paling terkenal dalam [S1] (bank-post office story).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor $t$ dari Jacobian sehingga pangkat $t$ pada distribusi Gamma kurang satu.</p>
  </details>
  <details>
  <summary><h3>E. Kasus banyak-ke-satu dan pengantar Box-Muller</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menjumlahkan kontribusi beberapa akar prapeta pada transformasi tidak satu-ke-satu serta contoh terkenal Box-Muller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung densitas baru dari transformasi banyak-ke-satu melalui penjumlahan atas cabang inversi dan menuliskan transformasi Box-Muller.</p>
  <h4>Poin bahasan</h4><p>Rumus penjumlahan cabang $f_{U,V}(u,v) = \sum_{k} f_{X,Y}(x_k, y_k) |\det(\mathbf{J}_k)|$; ilustrasi transformasi Box-Muller dari $(U_1, U_2) \overset{\text{iid}}{\sim} U(0,1)$ ke pasangan normal standar bebas $(Z_1, Z_2)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prapeta cabang ke-$k$, yaitu titik $(x_k, y_k)$ berbeda yang dipetakan ke $(u, v)$ yang sama dengan matriks Jacobian invers $\mathbf{J}_k$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Box-Muller: $Z_1 = \sqrt{-2\ln U_1}\cos(2\pi U_2)$ dan $Z_2 = \sqrt{-2\ln U_1}\sin(2\pi U_2)$; Jacobian polar membuktikan $f_{Z_1,Z_2}(z_1,z_2) = \frac{1}{2\pi}e^{-(z_1^2+z_2^2)/2}$ [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $U_1 = e^{-2} \approx 0{,}1353$ dan $U_2 = 0{,}25$, maka $\sqrt{-2\ln U_1} = 2$, $2\pi U_2 = \pi/2$, menghasilkan $(Z_1, Z_2) = (0, 2)$. Latihan: verifikasi bahwa pasangan $(U_1, U_2) = (e^{-0{,}5}, 0)$ menghasilkan $(Z_1, Z_2) = (1, 0)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkit bilangan acak komputer (PRNG) maupun algoritma Ziggurat modern; hanya pembuktian matematis Box-Muller.</p>
  <h4>Keterkaitan</h4><p>Menyambung normal bivariat Bab 10 dengan teknik transformasi Bab 19 sebelum merangkum seluruh buku di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil akar positif pada transformasi kuadrat atau melupakan faktor $2\pi$ di sudut Box-Muller.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar periksa induk dan jembatan ke Buku 14</h2></summary>
<p><strong>Catatan:</strong> Menyediakan daftar audit mandiri atas seluruh kompetensi dua peubah kontinu serta memetakan bagaimana konsep ini diteruskan ke hukum bilangan besar dan teorema limit pusat di Buku 14.</p>
  <details>
  <summary><h3>A. Daftar periksa aksioma dan integrasi dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Meringkas lima pemeriksaan wajib sebelum mempercayai hasil integral lipat dua pada densitas bersama atau bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau solusi soal dua peubah kontinu secara sistematis memakai daftar periksa lima poin dari dukungan hingga normalisasi.</p>
  <h4>Poin bahasan</h4><p>Pengecekan tak-negatif $f_{X,Y} \ge 0$; volume total $= 1$; sketsa daerah $R \cap D$; konsistensi batas urutan $dy\,dx$ vs $dx\,dy$; pengecekan satuan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dukungan efektif $D = \{(x,y) : f_{X,Y}(x,y) > 0\}$ dan daerah kejadian $R \subseteq \mathbb{R}^2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan verifikasi: (1) gambar $D$; (2) tulis fungsi indikator; (3) uji normalisasi $c$; (4) gambar $R \cap D$; (5) hitung ulang dengan menukar urutan integrasi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada daerah segitiga $0 \lt  x \lt  y \lt  1$, tukar $\int_0^1 \int_x^1 dy\,dx$ menjadi $\int_0^1 \int_0^y dx\,dy$; keduanya wajib bernilai $1/2$. Latihan: audit tiga soal dari Bab 13 dan catat apakah langkah penukaran urutan integrasi memberi hasil identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah rumus baru; berfokus pada protokol verifikasi lintas Bab 1-19.</p>
  <h4>Keterkaitan</h4><p>Menyintesis daftar periksa kesalahan umum Bab 12 dan validasi numerik Bab 16 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke integrasi aljabar tanpa menggambar batas dukungan $D$ di bidang koordinat.</p>
  </details>
  <details>
  <summary><h3>B. Peta hubungan marjinal, bersyarat, dan kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun diagram alur keputusan untuk berpindah antar representasi f_{X,Y}, f_X, f_Y, f_{Y|X}, E[Y|X], dan matriks kovariansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih lintasan tercepat dari informasi yang diberikan soal menuju besaran peluang atau momen yang ditanyakan.</p>
  <h4>Poin bahasan</h4><p>Pohon keputusan: bersama ke marjinal (integrasi), bersama ke bersyarat (pembagian), marjinal + bersyarat ke bersama (perkalian), uji dukungan persegi untuk kebebasan, pemakaian sifat menara dan Eve untuk momen total [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas inti segitiga bivariat: $f_{X,Y}(x,y) = f_X(x)f_{Y|X}(y|x) = f_Y(y)f_{X|Y}(x|y)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan cepat: (1) kenali peubah diketahui; (2) cek apakah dukungan terfaktorisasi; (3) gunakan $E[Y] = E[E[Y|X]]$ jika $f_{Y|X}$ mudah; (4) gunakan $\mathrm{Cov}(X,Y) = E[XY] - E[X]E[Y]$ atau sifat bilinear [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila diketahui $X\sim U(0,1)$ dan $Y\mid X=x \sim \mathrm{Eks}(1/x)$, maka langsung $E[Y] = E[E[Y|X]] = E[X] = 0{,}5$ tanpa perlu mencari $f_Y(y)$. Latihan: petakan lintasan terpendek untuk menghitung $\mathrm{Var}(Y)$ pada model hierarkis yang sama memakai hukum varian total.</p>
  <h4>Batas Cakupan</h4><p>Peta keputusan dibatasi pada pasangan dua peubah dan vektor normal multivariat; model rantai Markov dibahas pada buku terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3, Bab 4, Bab 5, Bab 6, Bab 7, dan Bab 8 dalam satu kerangka operasional tunggal.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penghitungan integral marjinal $f_Y(y)$ yang rumit saat soal hanya meminta $E[Y]$ atau $\mathrm{Var}(Y)$.</p>
  </details>
  <details>
  <summary><h3>C. Meninjau ulang matriks kovariansi dan korelasi nol</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat pembedaan antara korelasi nol, ketakberkaitan linear, normal multivariat, dan kebebasan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan secara tepat kapan $\rho = 0$ menjamin kebebasan dan kapan tidak, lengkap dengan contoh tandingan baku.</p>
  <h4>Poin bahasan</h4><p>Implikasi satu arah: bebas $\Rightarrow \mathrm{Cov}=0$; kasus khusus normal bivariat: $\rho=0 \Leftrightarrow$ bebas; contoh tandingan non-normal $(X, X^2)$ dengan $X\sim N(0,1)$ dan $(X, Y)$ seragam pada lingkaran satuan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kovariansi simetris semidefinit positif $\mathbf{\Sigma}$ dan sifat determinan $\det(\mathbf{\Sigma}) = \sigma_X^2 \sigma_Y^2 (1 - \rho^2) \ge 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan matriks $2\times 2$: (1) diagonal tak-negatif; (2) simetris $\Sigma_{12}=\Sigma_{21}$; (3) $|\rho| \le 1$ setara $\det(\mathbf{\Sigma}) \ge 0$; (4) jika vektor diketahui normal multivariat, $\Sigma_{ij}=0$ langsung berarti bebas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $(X, Y)$ seragam di lingkaran $x^2+y^2 \le 1$, simetri memberi $\mathrm{Cov}(X,Y)=0$, tetapi dukungan bukan persegi sehingga $X$ dan $Y$ jelas tak bebas. Latihan: periksa apakah matriks $\begin{pmatrix}4 & 5\\ 5 & 6\end{pmatrix}$ merupakan matriks kovariansi yang sah.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum dekomposisi spektral matriks $d\times d$ diserahkan pada buku aljabar linear.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 8, Bab 10, dan Bab 11 sebelum melangkah ke jumlah banyak peubah acak.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa setiap matriks simetris dengan diagonal positif otomatis sah sebagai matriks kovariansi tanpa mengecek determinan.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan transisi ke penjumlahan banyak peubah acak</h3></summary>
  <p><strong>Catatan:</strong> Memperluas gagasan pasangan $(X_1, X_2)$ menjadi barisan $(X_1, X_2, \text{hingga } X_n)$ untuk mempelajari rataan sampel $\bar{X}_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mean dan varian jumlah $S_n = \sum_{i=1}^n X_i$ serta rataan sampel $\bar{X}_n = S_n/n$ dengan dan tanpa asumsi kebebasan.</p>
  <h4>Poin bahasan</h4><p>Linearitas harapan tanpa syarat kebebasan; varian jumlah umum $\sum \mathrm{Var}(X_i) + 2\sum_{i\lt j}\mathrm{Cov}(X_i, X_j)$; penyusutan simpangan baku $\sigma/\sqrt{n}$ pada kasus i.i.d.; prasyarat konvergensi peluang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parsial $S_n = \sum_{i=1}^n X_i$ dan rataan sampel $\bar{X}_n = \frac{1}{n}S_n$ untuk barisan peubah acak kontinu [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X_1 \text{ sampai } X_n$ i.i.d. bermean $\mu$ dan varian $\sigma^2$: $E[\bar{X}_n] = \mu$ dan $\mathrm{Var}(\bar{X}_n) = \frac{\sigma^2}{n}$. Bila semua pasangan memiliki korelasi $\rho > 0$, muncul suku lantai $\frac{\rho\sigma^2(n-1)}{n}$ yang tidak menuju nol [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rataan $n=100$ pengukuran i.i.d. dengan $\sigma=10$ memiliki simpangan baku $10/\sqrt{100} = 1$. Jika setiap pasang pengukuran justru berkorelasi $\rho=0{,}25$, variannya adalah $100[1 + 99(0{,}25)]/100 = 25{,}75$ (simpangan baku $\approx 5{,}07$). Latihan: hitung batas bawah $\mathrm{Var}(\bar{X}_n)$ saat $n\to\infty$ pada korelasi pasangan konstan $\rho=0{,}1$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Hukum Bilangan Besar dan Teorema Limit Pusat tidak dilakukan di buku ini; menjadi fokus utama Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menyambung linearitas dan kovariansi Bab 7-8 ke inti materi limit di Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simpangan baku rataan selalu turun sebesar $1/\sqrt{n}$ padahal data memiliki korelasi positif antarpengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Peta jembatan ke Buku 14: ketaksamaan dan teorema limit</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana setiap fondasi bivariat dan multivariat pada buku ini terpakai langsung pada ketaksamaan Markov-Chebyshev, LLN, dan CLT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami prasyarat konkret apa saja dari Buku 13 yang akan dipakai ulang pada Buku 14 dan urutan belajar optimal menuju inferensi statistik.</p>
  <h4>Poin bahasan</h4><p>Pemetaan prasyarat: momen dan varian (Buku 13) menuju batas Chebyshev (Buku 14); penyusutan $\mathrm{Var}(\bar{X}_n)$ menuju WLLN; normal multivariat dan transformasi linear menuju CLT; daftar latihan diagnostik kesiapan Buku 14 [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi dalam peluang $\bar{X}_n \xrightarrow{P} \mu$ dan konvergensi dalam distribusi $\frac{\sqrt{n}(\bar{X}_n - \mu)}{\sigma} \xrightarrow{d} N(0,1)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga bekal siap pakai menuju Buku 14: (1) pastikan mampu menghitung $E[X], \mathrm{Var}(X)$ tanpa ragu; (2) pahami pembakuan $Z = (X-\mu)/\sigma$; (3) kuasai sifat kestabilan kombinasi linear peubah normal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari kasus $n=100, \sigma=10$ bebas di subbab D, ketaksamaan Chebyshev memberi batas awal $P(|\bar{X}_{100}-\mu| \ge 2) \le 1/4 = 0{,}25$ sebelum CLT menajamkannya ke $\approx 0{,}0455$. Latihan: susun tiga soal diagnostik pribadi masing-masing dari topik normal bivariat, ekspektasi bersyarat, dan transformasi Jacobian sebelum membuka Buku 14.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi karakteristik maupun fungsi pembangkit momen untuk bukti CLT; hanya menyediakan jembatan konseptual ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 13 dan membuka gerbang langsung menuju Buku 14 (Ketaksamaan dan Teorema Limit).</p>
  <h4>Kesalahan umum</h4><p>Melompat ke Teorema Limit Pusat tanpa memahami mengapa korelasi positif antarpengamatan dapat mematahkan asumsi i.i.d.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Sumber primer dan buku teks baku teori peluang yang digunakan pada buku ini.</p>
<ol>
<li><strong>[S1]</strong> Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (ed. ke-2). Chapman &amp; Hall/CRC Press. ISBN 978-1-138-36991-7. <a href="https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ">https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ</a></li>
<li><strong>[S2]</strong> Ross, S. M. (2018). <em>A First Course in Probability</em> (ed. ke-10). Pearson. ISBN 978-0-13-475311-9. <a href="https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889">https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889</a></li>
<li><strong>[S3]</strong> Grimmett, G., &amp; Stirzaker, D. (2020). <em>Probability and Random Processes</em> (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1. <a href="https://global.oup.com/academic/product/probability-and-random-processes-9780198847601">https://global.oup.com/academic/product/probability-and-random-processes-9780198847601</a></li>
</ol>
</details>
