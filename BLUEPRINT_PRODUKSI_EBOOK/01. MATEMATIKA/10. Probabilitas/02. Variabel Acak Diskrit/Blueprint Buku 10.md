<h1>Sebaran Diskrit Klasik: Bernoulli, Binomial, Poisson, dan Geometrik</h1>

<p><strong>Batas Cakupan:</strong> Buku 10 membahas secara terpadu empat keluarga sebaran diskrit klasik: Bernoulli, Binomial, Poisson, dan Geometrik (Konvensi 1 sebagai standar dengan catatan konversi Konvensi 0), meliputi definisi PMF, CDF, mean, varian, MGF, indeks dispersi, sifat tanpa ingatan, perbandingan dan hampiran Binomial ke Poisson, taksiran peluang langka, transformasi dan penjumlahan dasar, serta dua kajian kasus (cacat produk harian dan panggilan layanan per jam). Sebaran Hipergeometrik, Binomial Negatif umum, dan Multinomial dibahas pada Buku 11, sedangkan sebaran kontinu dan teorema batas dibahas pada rumpun 03 dan rumpun 04.</p>

<h2>Daftar Bab Buku 10</h2>
<ol>
<li>Bab 1: Gagasan keluarga sebaran klasik</li>
<li>Bab 2: Sebaran Bernoulli</li>
<li>Bab 3: Harapan dan varian Bernoulli</li>
<li>Bab 4: Sebaran binomial</li>
<li>Bab 5: Harapan dan varian binomial</li>
<li>Bab 6: Menghitung peluang binomial</li>
<li>Bab 7: Sebaran Poisson</li>
<li>Bab 8: Harapan dan varian Poisson</li>
<li>Bab 9: Sebaran geometrik</li>
<li>Bab 10: Sifat tanpa ingatan geometrik</li>
<li>Bab 11: Membandingkan binomial dan Poisson</li>
<li>Bab 12: Kesalahan umum sebaran klasik</li>
<li>Bab 13: Latihan Bernoulli dan binomial</li>
<li>Bab 14: Latihan Poisson dan geometrik</li>
<li>Bab 15: Soal cerita cacat produk per hari</li>
<li>Bab 16: Menaksir peluang langka</li>
<li>Bab 17: Tabel perbandingan empat sebaran</li>
<li>Bab 18: Kajian kasus panggilan layanan per jam</li>
<li>Bab 19: Transformasi dan penjumlahan keluarga klasik</li>
<li>Bab 20: Daftar periksa pemilihan model dan jembatan ke Buku 11</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan keluarga sebaran klasik</h2></summary>
<p><strong>Catatan:</strong> Memetakan alasan empat keluarga sebaran diskrit klasik (Bernoulli, Binomial, Poisson, Geometrik) muncul dari struktur eksperimen berulang, pencacahan, dan waktu tunggu.</p>
  <details>
  <summary><h3>A. Dari ruang sampel spesifik ke keluarga berparameter</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan masalah peluang yang berbeda cerita namun memiliki rumus PMF identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi struktur matematis bersama di balik beragam fenomena acak diskrit melalui keluarga sebaran berparameter.</p>
  <h4>Poin bahasan</h4><p>Konsep keluarga sebaran $\{p_\theta : \theta \in \Theta\}$; perbedaan peubah acak tunggal dan keluarga distribusi; peran parameter lokasi, skala, atau laju [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter $\theta$ adalah besaran tetap yang menentukan bentuk PMF; ruang parameter $\Theta$ adalah himpunan nilai sah bagi $\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan cerita ke model: $\text{Eksperimen} \mapsto (\mathcal{S}_X, p_\theta(k))$ dengan $\sum_{k \in \mathcal{S}_X} p_\theta(k) = 1$ untuk setiap $\theta \in \Theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melempar koin adil, menguji apakah satu bohlam menyala, dan memeriksa apakah surel tergolong spam semuanya dimodelkan oleh keluarga Bernoulli($p$) meski objek fisiknya berbeda. Latihan: tuliskan ruang parameter $\Theta$ untuk banyaknya bola merah dalam 10 kali pengambilan tanpa pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendugaan parameter berbasis inferensi Bayes atau kemungkinan maksimum (MLE) secara formal.</p>
  <h4>Keterkaitan</h4><p>Menyambung kerangka umum PMF pada Buku 07 dan menjadi pintu masuk bagi seluruh Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua masalah dengan cerita industri berbeda pasti membutuhkan rumus peluang yang berbeda pula.</p>
  </details>
  <details>
  <summary><h3>B. Empat arketipe eksperimen diskrit klasik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan empat pola percobaan ke Bernoulli, Binomial, Poisson, dan Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan suatu narasi eksperimen acak ke tepat satu dari empat keluarga sebaran klasik.</p>
  <h4>Poin bahasan</h4><p>Arketipe 1: satu percobaan biner (Bernoulli); Arketipe 2: jumlah sukses dari $n$ percobaan tetap (Binomial); Arketipe 3: jumlah kejadian langka per satuan ruang/waktu (Poisson); Arketipe 4: waktu tunggu sampai sukses pertama (Geometrik) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Percobaan Bernoulli (sukses/gagal), ukuran percobaan $n$, laju rata-rata $\lambda$, dan jumlah ulangan tunggu $T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilahan cepat: satu kali uji $\to \mathrm{Bern}(p)$; $n$ uji bebas $\to \mathrm{Bin}(n,p)$; cacah dalam selang kontinu $\to \mathrm{Pois}(\lambda)$; berhenti saat sukses pertama $\to \mathrm{Geom}(p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyaknya pelanggan yang mengklik iklan dari 500 tayangan independen cocok ke Binomial(500, $p$), sedangkan lamanya antrean percobaan telepon sampai tersambung pertama kali cocok ke Geometrik($p$). Latihan: klasifikasikan banyaknya petir per jam di suatu stasiun cuaca.</p>
  <h4>Batas Cakupan</h4><p>Sebaran Multinomial dan Binomial Negatif umum tidak dimasukkan dalam empat arketipe dasar Bab 1 ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan peta besar sebelum masing-masing sebaran diuraikan rinci pada Bab 2 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih Binomial untuk masalah waktu tunggu hanya karena setiap percobaan bersifat biner.</p>
  </details>
  <details>
  <summary><h3>C. Peran independensi dan identitas sebaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna asumsi i.i.d. yang menopang Binomial dan Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah asumsi percobaan independen dan berpeluang konstan terpenuhi dalam kasus nyata.</p>
  <h4>Poin bahasan</h4><p>Arti independen ($P(A \cap B) = P(A)P(B)$) dan berdistribusi identik ($p_i = p$ sama untuk semua $i$); dampak kelelahan alat atau pengambilan tanpa pengembalian [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan i.i.d. (independent and identically distributed): peubah acak bebas stokastik yang memiliki PMF sama persis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pelanggaran independensi: $P(X_2 = 1 \mid X_1 = 1) \ne P(X_2 = 1)$. Pelanggaran identitas: $p_i \ne p_j$ untuk $i \ne j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengambil 3 kartu dari dek 52 kartu tanpa pengembalian melanggar independensi karena peluang kartu as kedua berubah dari $4/52$ menjadi $3/51$ atau $4/51$. Latihan: sebutkan satu contoh pelanggaran identitas sebaran pada tes pilihan ganda.</p>
  <h4>Batas Cakupan</h4><p>Model ketergantungan seperti rantai Markov dipelajari di rumpun 05, bukan di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar verifikasi asumsi untuk Bab 4 (Binomial) dan Bab 9 (Geometrik).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dua kejadian berpeluang sama otomatis saling independen.</p>
  </details>
  <details>
  <summary><h3>D. Dukungan terhingga versus dukungan tak terhingga terhitung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan himpunan nilai Bernoulli/Binomial dari Poisson/Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dukungan yang sah bagi tiap keluarga sebaran klasik beserta implikasinya pada penjumlahan PMF.</p>
  <h4>Poin bahasan</h4><p>Dukungan hingga: $\{0,1\}$ dan $\{0,1,\text{hingga }n\}$; dukungan tak hingga terhitung: $\{0,1,2,\text{dst.}\}$ atau $\{1,2,3,\text{dst.}\}$; syarat deret konvergen ke 1 [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Dukungan (support) $\mathcal{S}_X = \{k : P(X = k) > 0\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek total peluang: untuk dukungan hingga memakai jumlah aljabar $\sum_{k=0}^n p(k) = 1$; untuk tak hingga memakai deret geometri atau deret eksponensial $\sum_{k=0}^\infty e^{-\lambda}\lambda^k/k! = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suatu pagi di gerai kopi, jumlah transaksi gagal bisa melampaui jumlah kursi yang tersedia sehingga secara model lebih wajar memakai dukungan $\{0, 1, 2, \text{dst.}\}$ pada Poisson daripada Binomial berbatas sempit. Latihan: tentukan apakah dukungan jumlah kartu yang ditarik hingga muncul kartu sekop pertama bersifat hingga tanpa pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Peubah acak kontinu berdukungan selang bilangan riil dibahas pada rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan struktur dukungan sebelum menghitung momen pada Bab 3, Bab 5, dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang Poisson hanya sampai $k = 10$ dan mengira sisa ekor pasti bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi notasi dan strategi pembacaan buku</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol parameter dan tanda konvensi agar tidak terjadi kerancuan lintas bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca notasi standar $X \sim \mathrm{Bern}(p)$, $\mathrm{Bin}(n,p)$, $\mathrm{Pois}(\lambda)$, dan $\mathrm{Geom}(p)$ secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Simbol tanda tilde (~) artinya bersebaran; konvensi Geometrik 1 (jumlah percobaan hingga sukses pertama, mulai dari 1) sebagai standar utama buku ini; penyertaan catatan konversi ke konvensi 0 [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $q = 1 - p$ untuk peluang gagal; $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ koefisien binomial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi konvensi Geometrik: jika $X \sim \mathrm{Geom}_1(p)$ dan $Y \sim \mathrm{Geom}_0(p)$, maka $Y = X - 1$ dan $E[Y] = E[X] - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada buku teks berbeda, $X \sim \mathrm{Geom}(0,2)$ dapat berarti $E[X] = 5$ (menghitung percobaan sukses) atau $E[X] = 4$ (hanya gagal). Buku 10 selalu menulis dukungan secara eksplisit agar pembaca tidak salah memilih rumus. Latihan: ubah pernyataan $P(X = 3)$ konvensi 1 menjadi peluang sepadan pada konvensi 0.</p>
  <h4>Batas Cakupan</h4><p>Notasi teori ukuran seperti $(\Omega, \mathcal{F}, P)$ hanya digunakan seperlunya di bagian catatan pembuka.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan notasi baku bagi Bab 2 hingga Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus varians dari satu referensi dan PMF dari referensi lain tanpa memeriksa konvensi dukungannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sebaran Bernoulli</h2></summary>
<p><strong>Catatan:</strong> Membedah atom dasar seluruh teori peubah acak diskrit: satu percobaan biner dengan keluaran sukses atau gagal.</p>
  <details>
  <summary><h3>A. Definisi percobaan Bernoulli dan parameter p</h3></summary>
  <p><strong>Catatan:</strong> Mengodekan dua keluaran saling lepas menjadi bilangan 1 dan 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan PMF dan CDF sebaran Bernoulli($p$) beserta syarat validitas $0 \le p \le 1$.</p>
  <h4>Poin bahasan</h4><p>Ruang sampel dua elemen; pengodean sukses = 1 dan gagal = 0; bentuk ringkas PMF $p^k(1-p)^{1-k}$ untuk $k \in \{0, 1\}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X \sim \mathrm{Bern}(p)$ berarti $P(X=1) = p$ dan $P(X=0) = q = 1 - p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>PMF: $p_X(k) = p^k (1-p)^{1-k}$ untuk $k \in \{0,1\}$. CDF: $F_X(x) = 0$ ($x \lt 0$), $1-p$ ($0 \le x \lt 1$), dan $1$ ($x \ge 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lemparan mata uang berat sebelah dengan peluang Angka $p = 0,65$ menghasilkan $p_X(1) = 0,65$, $p_X(0) = 0,35$, dan $F_X(0,5) = 0,35$. Latihan: tuliskan PMF untuk kasus degeneratif $p = 0$ dan $p = 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas percobaan dengan tiga atau lebih kategori (sebaran Kategorik dibahas di Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi blok pembangun bagi indikator (Subbab C) dan Binomial (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sukses selalu berarti peristiwa yang diinginkan secara moral; dalam peluang, sukses sekadar kejadian yang diberi kode 1.</p>
  </details>
  <details>
  <summary><h3>B. Kasus degeneratif dan simetri p terhadap 1-p</h3></summary>
  <p><strong>Catatan:</strong> Menelaah sifat komplementer $Y = 1 - X$ ketika sukses dan gagal ditukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perubahan sebaran Bernoulli saat pelabelan sukses dan gagal dibalik.</p>
  <h4>Poin bahasan</h4><p>Transformasi komplemen $Y = 1 - X \sim \mathrm{Bern}(1 - p)$; sifat simetri saat $p = 0,5$; kasus deterministik $p = 0$ dan $p = 1$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah komplemen $Y = 1 - X$; peluang kegagalan $q = 1 - p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(Y = 1) = P(X = 0) = 1 - p$, sehingga $1 - \mathrm{Bern}(p) \sim \mathrm{Bern}(1-p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $X = 1$ menyatakan lampu lulus uji dengan $p = 0,92$, maka $Y = 1 - X$ menyatakan lampu rusak dengan sebaran $\mathrm{Bern}(0,08)$. Latihan: buktikan bahwa $p_Y(k) = p_X(1-k)$ untuk $k \in \{0, 1\}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi fungsi logit atau fungsi tautan dalam regresi logistik.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali saat menghitung peluang setidaknya satu kegagalan pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(1 - X = 1) = 1 - p$ padahal untuk $X$ umum berbeda; kesamaan ini berlaku khusus karena $X \in \{0,1\}$.</p>
  </details>
  <details>
  <summary><h3>C. Peubah acak indikator sebagai representasi peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani himpunan peristiwa $A \subseteq \Omega$ dengan aljabar peubah acak $\mathbf{1}_A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi operasi himpunan (irisan, gabungan, komplemen) menjadi operasi aljabar pada peubah indikator.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathbf{1}_A(\omega) = 1$ bila $\omega \in A$ dan 0 bila sebaliknya; hubungan $\mathbf{1}_A \sim \mathrm{Bern}(P(A))$; aturan aljabar indikator [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah indikator (indicator random variable) $\mathbf{1}_A$ atau $I_A$ dari peristiwa $A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_{A^c} = 1 - I_A$, $I_{A \cap B} = I_A I_B$, $I_{A \cup B} = I_A + I_B - I_A I_B$, dan sifat idempoten $I_A^2 = I_A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $A$ kejadian angka genap pada dadu dan $B$ kejadian angka lebih dari 3, maka $I_{A \cap B} = I_A I_B$ hanya bernilai 1 untuk hasil $\{4, 6\}$ dengan peluang $2/6 = 1/3$. Latihan: buktikan $I_{A \cup B} = 1 - (1 - I_A)(1 - I_B)$ secara aljabar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi indikator pada himpunan tak terukur.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat dasar pembuktian harapan Binomial di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $I_{A \cup B} = I_A + I_B$ ketika $A$ dan $B$ mungkin terjadi bersamaan.</p>
  </details>
  <details>
  <summary><h3>D. Rasio odds dan informasi kejadian biner</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cara lain menyajikan parameter $p$ lewat odds $p/(1-p)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi antara peluang $p$ dan rasio odds $o = p/(1-p)$ secara akurat.</p>
  <h4>Poin bahasan</h4><p>Definisi odds sukses; sifat monoton odds terhadap $p$; contoh penggunaan odds pada pengujian diagnostik dan taruhan adil [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Odds dari kejadian $A$ adalah rasio $o = \frac{p}{1-p}$ untuk $p \in [0, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi balik: $p = \frac{o}{1 + o}$. Odds logaritmik (log-odds): $\ln\left(\frac{p}{1-p}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang hujan $p = 0,25$ setara dengan odds $0,25/0,75 = 1/3$ (1 banding 3). Sebaliknya, odds $4$ (4 banding 1) setara dengan peluang $p = 4/(1+4) = 0,8$. Latihan: hitung log-odds untuk $p = 0,5$ dan $p = 0,9$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rasio odds bersyarat dalam studi kasus-kontrol epidemiologi secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memberikan intuisi tambahan tentang parameter $p$ sebelum analisis momen di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan odds 1 banding 4 dengan peluang $1/4 = 0,25$ (seharusnya $1/(1+4) = 0,20$).</p>
  </details>
  <details>
  <summary><h3>E. Pembangkitan data Bernoulli dengan bilangan acak seragam</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menyimulasikan satu percobaan Bernoulli di komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang algoritma sederhana untuk membangkitkan realisasi $\mathrm{Bern}(p)$ dari $U \sim \mathrm{Uniform}(0,1)$.</p>
  <h4>Poin bahasan</h4><p>Metode transformasi invers biner: $X = \mathbf{1}_{\{U \le p\}}$; pengecekan $P(X = 1) = P(U \le p) = p$; pengaruh bias generator angka acak [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$U$ peubah acak seragam kontinu pada selang $(0,1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan simulasi: jika $U \le p$ tetapkan $X = 1$, selain itu tetapkan $X = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyimulasikan $\mathrm{Bern}(0,3)$ dari lima nilai $U = (0,12; 0,48; 0,29; 0,91; 0,05)$, diperoleh realisasi $X = (1, 0, 1, 0, 1)$. Latihan: bagaimana membangkitkan $X$ dengan $p = 0,7$ memakai $U$ yang sama?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teknis algoritma PRNG (seperti Mersenne Twister) berada di luar cakupan buku teori peluang ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan simulasi berulang untuk Binomial pada Bab 6 dan Geometrik pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $U \lt 1 - p$ lalu tetap menetapkan $X = 1$, sehingga membangkitkan $\mathrm{Bern}(1-p)$ alih-alih $\mathrm{Bern}(p)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Harapan dan varian Bernoulli</h2></summary>
<p><strong>Catatan:</strong> Menurunkan momen pertama, momen kedua, varian, simpangan baku, dan MGF sebaran Bernoulli serta sifat ekstremumnya.</p>
  <details>
  <summary><h3>A. Jembatan mendasar: E[I_A] = P(A)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas nilai harapan peubah indikator dan aplikasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai harapan peubah acak Bernoulli dan menggunakannya untuk menghitung peluang kejadian.</p>
  <h4>Poin bahasan</h4><p>Bukti langsung $E[X] = 0(1-p) + 1(p) = p$; sifat momen ke-$r$: $E[X^r] = p$ untuk setiap bilangan bulat $r \ge 1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen asal ke-$r$ dari $X$: $m_r = E[X^r]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = p$, dan karena $X^r = X$ untuk $r \ge 1$ pada $\{0,1\}$, berlaku $E[X^r] = p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X \sim \mathrm{Bern}(0,4)$, diperoleh $E[X] = 0,4$, $E[X^2] = 0,4$, dan $E[X^5] = 0,4$. Latihan: hitung $E[3X - 1]$ dan $E[(3X - 1)^2]$ menggunakan sifat $X^2 = X$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen bernilai negatif atau fraksional karena $P(X = 0) > 0$ saat $p \lt 1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi linearitas harapan indikator di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $E[X^2] = (E[X])^2 = p^2$ (seharusnya $p$).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan varian dan simpangan baku Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dua jalur pembuktian Var(X) = p(1-p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan rumus varian $\mathrm{Var}(X) = p(1-p)$ melalui definisi pusat maupun rumus pintas $E[X^2] - (E[X])^2$.</p>
  <h4>Poin bahasan</h4><p>Jalur 1: $(0-p)^2(1-p) + (1-p)^2 p = p(1-p)$; Jalur 2: $E[X^2] - (E[X])^2 = p - p^2 = p(1-p)$; simpangan baku $\sqrt{p(1-p)}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{Var}(X) = E[(X - \mu)^2]$ dengan $\mu = p$; $\mathrm{SD}(X) = \sqrt{p(1-p)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(X) = p(1-p) = pq$; $\mathrm{SD}(X) = \sqrt{pq}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p = 0,2$, varian adalah $0,2(0,8) = 0,16$ dan simpangan baku adalah $0,4$. Pada $p = 0,8$, varian tetap $0,16$ dan simpangan baku tetap $0,4$. Latihan: hitung varian untuk $p = 0,01$ dan $p = 0,99$, lalu bandingkan simpangan bakunya dengan $p$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan varian gabungan banyak indikator tidak bebas dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk membuktikan varian Binomial pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil akar kuadrat saat melaporkan simpangan baku percobaan Bernoulli.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian maksimum pada p = 0,5</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku kurva parabola p(1-p) pada selang [0,1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa varian Bernoulli mencapai maksimum mutlak sebesar $1/4$ tepat di $p = 1/2$.</p>
  <h4>Poin bahasan</h4><p>Bentuk kuadrat $p(1-p) = \frac{1}{4} - (p - \frac{1}{2})^2$; makna intuitif ketidakpastian terbesar saat peluang seimbang; batas atas konservatif untuk desain survei [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas atas varian universal $\max_{p \in [0,1]} p(1-p) = 0,25$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$0 \le \mathrm{Var}(X) \le \frac{1}{4}$, dengan kesamaan kiri di $p \in \{0,1\}$ dan kesamaan kanan di $p = \frac{1}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat merancang sampel awal tanpa informasi nilai $p$, memakai $p = 0,5$ memastikan taksiran simpangan baku $\mathrm{SD}(X) \le 0,5$ tidak pernah terlalu kecil. Latihan: buktikan $p(1-p) \le 1/4$ memakai ketaksamaan AM-GM.</p>
  <h4>Batas Cakupan</h4><p>Entropi Shannon $-p\log_2 p - (1-p)\log_2(1-p)$ cukup disebut sebagai analog teori informasi tanpa penurunan.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali untuk batas galat baku proporsi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira varian membesar terus mendekati 1 saat $p$ mendekati 1.</p>
  </details>
  <details>
  <summary><h3>D. Kemencengan dan kurtosis sebaran Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan momen baku ketiga dan keempat untuk memahami asimetri saat p mendekati 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemencengan (skewness) Bernoulli dan menafsirkan tandanya berdasarkan posisi $p$ terhadap $0,5$.</p>
  <h4>Poin bahasan</h4><p>Rumus kemencengan $\gamma_1 = \frac{1 - 2p}{\sqrt{p(1-p)}}$; simetris saat $p = 0,5$, menceng kanan saat $p \lt 0,5$, menceng kiri saat $p > 0,5$; kurtosis berlebih $\gamma_2 = \frac{1 - 6p(1-p)}{p(1-p)}$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kemencengan $\gamma_1 = E[((X-\mu)/\sigma)^3]$; kurtosis berlebih $\gamma_2 = E[((X-\mu)/\sigma)^4] - 3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $p \in (0,1)$: $\gamma_1 = \frac{q - p}{\sqrt{pq}}$ dan $\gamma_2 = \frac{1 - 6pq}{pq}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p = 0,1$, maka $\gamma_1 = 0,8 / \sqrt{0,09} = 0,8 / 0,3 \approx 2,67$ (sangat menceng kanan). Jika $p = 0,5$, maka $\gamma_1 = 0$ dan $\gamma_2 = (1 - 1,5)/0,25 = -2$. Latihan: hitung $\gamma_1$ dan $\gamma_2$ untuk $p = 0,9$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hampiran Edgeworth dari momen tingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa hampiran normal untuk Binomial lambat konvergen ketika $p$ sangat kecil.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kemencengan ketika $p = 0$ atau $p = 1$, padahal $\sigma = 0$ membuat penyebut bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi pembangkit momen dan PGF Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF dan PGF sederhana yang kelak memudahkan penurunan sifat Binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan PGF dan MGF sebaran Bernoulli serta memulihkan mean dan variannya melalui turunan.</p>
  <h4>Poin bahasan</h4><p>PGF $G_X(s) = q + ps$; MGF $M_X(t) = q + pe^t$ untuk semua $t \in \mathbb{R}$; turunan pertama dan kedua di $t = 0$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>PGF $G_X(s) = E[s^X]$; MGF $M_X(t) = E[e^{tX}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$M_X'(t) = pe^t \implies M_X'(0) = p$; $M_X''(t) = pe^t \implies M_X''(0) = p$; $\mathrm{Var}(X) = M_X''(0) - (M_X'(0))^2 = p - p^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diketahui $M_X(t) = 0,6 + 0,4e^t$, maka langsung dikenali $X \sim \mathrm{Bern}(0,4)$ dengan $E[X] = 0,4$ dan $\mathrm{Var}(X) = 0,24$. Latihan: pulihkan $E[X]$ dan $\mathrm{Var}(X)$ dari PGF $G_X(s) = 0,7 + 0,3s$ melalui turunan di $s = 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi karakteristik kompleks $E[e^{itX}]$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Akan dipangkatkan $n$ pada Bab 5 untuk menghasilkan MGF Binomial secara instan.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi turunan PGF di $s = 0$ alih-alih $s = 1$ saat mencari mean.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sebaran binomial</h2></summary>
<p><strong>Catatan:</strong> Membangun sebaran jumlah sukses dalam n percobaan Bernoulli yang saling independen dan berpeluang sukses konstan p.</p>
  <details>
  <summary><h3>A. Empat syarat percobaan Binomial (BINS)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi syarat Biner, Independen, jumlah percobaan tetap N, dan peluang Sukses konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah situasi nyata memenuhi keempat syarat sah model Binomial.</p>
  <h4>Poin bahasan</h4><p>B (Binary: dua hasil), I (Independent: antar-percobaan bebas), N (Number: $n$ tetap sebelum uji), S (Same probability: $p$ konstan) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Percobaan binomial adalah barisan $n$ percobaan Bernoulli i.i.d. dengan parameter $p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $X_1, X_2$ hingga $X_n$ i.i.d. $\mathrm{Bern}(p)$, maka $X = \sum_{i=1}^n X_i \sim \mathrm{Bin}(n, p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melempar 10 koin seimbang dan mencacah banyak Angka memenuhi keempat syarat BINS sehingga $X \sim \mathrm{Bin}(10, 0,5)$. Sebaliknya, melempar koin sampai muncul 3 Angka gagal pada syarat N karena jumlah lemparan acak. Latihan: uji syarat BINS pada penarikan 5 bola dari kotak berisi 100 bola tanpa pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Model Binomial dengan ketergantungan lemah (misal rantai Markov dua keadaan) tidak termasuk di bab ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas percobaan tunggal Bab 2 menjadi jumlah $n$ percobaan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Binomial ketika pengambilan dilakukan dari populasi kecil tanpa pengembalian (seharusnya Hipergeometrik).</p>
  </details>
  <details>
  <summary><h3>B. Derivasi kombinatorial PMF Binomial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal faktor koefisien binomial C(n,k) dan faktor peluang p^k (1-p)^(n-k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan memverifikasi PMF Binomial beserta bukti bahwa jumlah seluruh peluangnya sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Satu urutan dengan $k$ sukses dan $n-k$ gagal berpeluang $p^k(1-p)^{n-k}$; banyaknya urutan adalah $\binom{n}{k}$; verifikasi total memakai teorema binomial Newton [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\binom{n}{k} = \frac{n!}{k!(n-k)!}$ untuk $k \in \{0, 1, \text{hingga } n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$, dan $\sum_{k=0}^n \binom{n}{k} p^k (1-p)^{n-k} = (p + 1 - p)^n = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 4, p = 0,3$, peluang tepat $k = 2$ sukses adalah $\binom{4}{2}(0,3)^2(0,7)^2 = 6(0,09)(0,49) = 0,2646$. Latihan: hitung $P(X = 0)$ dan $P(X = 4)$ untuk parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan ke fungsi Gamma untuk $n$ bukan bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama bagi perhitungan langsung di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $\binom{n}{k}$ sehingga hanya menghitung peluang satu urutan tertentu saja.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk, modus, dan simetri sebaran Binomial</h3></summary>
  <p><strong>Catatan:</strong> Menelaah posisi puncak (modus) dan pengaruh nilai p terhadap kemencengan grafik PMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan modus sebaran $\mathrm{Bin}(n, p)$ serta mengenali apakah grafiknya simetris, menceng kanan, atau menceng kiri.</p>
  <h4>Poin bahasan</h4><p>Simetri sempurna bila $p = 0,5$; pencerminan $P(n - X = k) = P(X = k)$ untuk $\mathrm{Bin}(n, 1-p)$; rumus modus $\lfloor (n+1)p \rfloor$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Modus adalah nilai $k$ dengan $P(X = k)$ terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modus ganda terjadi bila $(n+1)p$ bilangan bulat: yaitu $m - 1$ dan $m$. Bila bukan bulat, modus tunggal adalah $\lfloor (n+1)p \rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Bin}(7, 0,5)$, diperoleh $(n+1)p = 4$ (bilangan bulat) sehingga terdapat dua modus: $k = 3$ dan $k = 4$. Pada $\mathrm{Bin}(10, 0,2)$, $(11)(0,2) = 2,2$ sehingga modus tunggal adalah $k = 2$. Latihan: cari modus $\mathrm{Bin}(9, 0,7)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan pendekatan Stirling terhadap puncak Binomial di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat kemencengan Bernoulli (Bab 3) pada skala $n$ percobaan.</p>
  <h4>Kesalahan umum</h4><p>Mengira modus Binomial selalu sama persis dengan nilai harapan $np$ (contohnya $n=5, p=0,45$: $np = 2,25$ tetapi modus $2$ atau saat $n=3, p=0,7$: $np = 2,1$ tetapi modus $\lfloor 2,8 \rfloor = 2$).</p>
  </details>
  <details>
  <summary><h3>D. Sifat reproduktif penjumlahan Binomial berpeluang sama</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan jumlah dua peubah Binomial bebas dengan p yang sama tetap Binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sebaran jumlah $X + Y$ jika $X \sim \mathrm{Bin}(n, p)$ dan $Y \sim \mathrm{Bin}(m, p)$ saling bebas.</p>
  <h4>Poin bahasan</h4><p>Bukti cerita (menggabungkan dua kelompok percobaan); bukti memakai MGF; peringatan keras saat $p_1 \ne p_2$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat penutupan (reproduktif) terhadap penjumlahan peubah bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $X \perp Y$, $X \sim \mathrm{Bin}(n,p)$, dan $Y \sim \mathrm{Bin}(m,p)$, maka $X + Y \sim \mathrm{Bin}(n+m, p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim A menguji 12 unit dan Tim B menguji 8 unit dari proses identik dengan peluang lolos $p = 0,9$. Total unit lolos bersebaran $\mathrm{Bin}(20, 0,9)$. Latihan: jelaskan mengapa jika Tim B memiliki $p = 0,7$, jumlahnya tidak lagi bersebaran Binomial.</p>
  <h4>Batas Cakupan</h4><p>Sebaran Poisson Binomial (jumlah Bernoulli dengan $p_i$ berbeda) hanya disinggung sebagai batas luar bab.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali untuk menyederhanakan penjumlahan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $X \sim \mathrm{Bin}(5, 0,2)$ dan $Y \sim \mathrm{Bin}(5, 0,4)$ menjadi $\mathrm{Bin}(10, 0,3)$.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Binomial dengan refleksi kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa cacah kegagalan Y = n - X bersebaran Bin(n, 1-p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan perhitungan peluang ketika $p > 0,5$ dengan menukar fokus ke jumlah kegagalan.</p>
  <h4>Poin bahasan</h4><p>Transformasi $Y = n - X$; kesetaraan $P(X \ge k) = P(Y \le n - k)$; kemudahan memakai tabel kumulatif untuk $p \le 0,5$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$Y = n - X$ adalah banyaknya kegagalan dari $n$ percobaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X \sim \mathrm{Bin}(n, p) \iff n - X \sim \mathrm{Bin}(n, 1-p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X \sim \mathrm{Bin}(10, 0,8)$, mencari $P(X \ge 9)$ lebih ringkas dengan menulis $Y = 10 - X \sim \mathrm{Bin}(10, 0,2)$ lalu menghitung $P(Y \le 1) = (0,8)^{10} + 10(0,2)(0,8)^9 \approx 0,3758$. Latihan: ubah $P(X \le 7)$ menjadi peluang atas $Y$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah parameter $n$; refleksi hanya menukar $p$ dengan $1 - p$.</p>
  <h4>Keterkaitan</h4><p>Memperluas simetri Bernoulli dari Bab 2 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Salah membalik tanda ketaksamaan sehingga menulis $P(X \ge 9) = P(Y \ge 1)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Harapan dan varian binomial</h2></summary>
<p><strong>Catatan:</strong> Menghitung mean, varian, simpangan baku, dan MGF Binomial melalui dekomposisi indikator yang jauh lebih bersih dibanding penjumlahan deret kombinatorial.</p>
  <details>
  <summary><h3>A. Penurunan E[X] = np dengan linearitas harapan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mean Binomial hanya dalam dua baris memakai peubah indikator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $E[X] = np$ tanpa harus memanipulasi faktorial di dalam sigma.</p>
  <h4>Poin bahasan</h4><p>Representasi $X = \sum_{i=1}^n I_i$ dengan $I_i \sim \mathrm{Bern}(p)$; pemakaian linearitas harapan $E[\sum I_i] = \sum E[I_i] = np$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_i$ peubah indikator bahwa percobaan ke-$i$ sukses.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = E\left[\sum_{i=1}^n I_i\right] = \sum_{i=1}^n E[I_i] = \sum_{i=1}^n p = np$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n = 120$ soal pilihan ganda 4 opsi yang ditebak acak ($p = 0,25$), rata-rata jawaban benar adalah $E[X] = 120(0,25) = 30$. Latihan: tunjukkan bahwa $E[X] = np$ tetap berlaku meski percobaan sedikit saling bergantung (misal Hipergeometrik).</p>
  <h4>Batas Cakupan</h4><p>Penurunan kombinatorial langsung melalui identitas $k\binom{n}{k} = n\binom{n-1}{k-1}$ cukup disajikan sebagai pembanding singkat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung identitas $E[I_A] = P(A)$ dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira linearitas harapan memerlukan syarat independensi antar-$I_i$ (syarat bebas hanya diperlukan untuk varian).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Var(X) = np(1-p) melalui independensi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aditivitas varian bagi peubah acak yang saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $\mathrm{Var}(X) = np(1-p)$ dan menghitung simpangan baku $\sqrt{np(1-p)}$.</p>
  <h4>Poin bahasan</h4><p>Suku kovarians nol karena independensi; penjumlahan $\mathrm{Var}(I_i) = p(1-p)$ sebanyak $n$ kali; perbandingan terhadap varian maksimum $n/4$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma = \sqrt{np(1-p)}$ simpangan baku jumlah sukses.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(X) = \sum_{i=1}^n \mathrm{Var}(I_i) = np(1-p) \le \frac{n}{4}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 100$ dan $p = 0,36$, diperoleh $E[X] = 36$, $\mathrm{Var}(X) = 100(0,36)(0,64) = 23,04$, dan $\mathrm{SD}(X) = \sqrt{23,04} = 4,8$. Latihan: hitung $n$ berapa yang membuat simpangan baku $\mathrm{Bin}(n, 0,5)$ tepat sama dengan 10.</p>
  <h4>Batas Cakupan</h4><p>Jika percobaan tidak bebas (seperti pengambilan tanpa pengembalian), rumus wajib dikalikan faktor koreksi populasi hingga.</p>
  <h4>Keterkaitan</h4><p>Menggunakan varian Bernoulli Bab 3 sebagai suku penjumlahan.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $p(1-p)$ dengan $n$, atau malah mengalikannya dengan $n^2$.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi pembangkit momen dan PGF Binomial</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan MGF dari n peubah Bernoulli bebas untuk mendapatkan MGF Binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan PGF dan MGF Binomial serta menggunakannya untuk memverifikasi momen dan sifat penjumlahan.</p>
  <h4>Poin bahasan</h4><p>PGF $G_X(s) = (q + ps)^n$; MGF $M_X(t) = (q + pe^t)^n$; pembuktian ulang reproduktivitas $M_{X+Y}(t) = M_X(t)M_Y(t)$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembangkit momen $M_X(t) = E[e^{tX}]$ untuk $t \in \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$M_X(t) = (1 - p + pe^t)^n$, $M_X'(0) = np$, $M_X''(0) = n(n-1)p^2 + np$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $M_X(t) = (0,4 + 0,6e^t)^{15}$ dan $M_Y(t) = (0,4 + 0,6e^t)^{10}$ saling bebas, maka $M_{X+Y}(t) = (0,4 + 0,6e^t)^{25}$ sehingga $X + Y \sim \mathrm{Bin}(25, 0,6)$. Latihan: hitung $E[X^2]$ langsung dari $M_X''(0)$ untuk $n=5, p=0,2$.</p>
  <h4>Batas Cakupan</h4><p>Teorema ketunggalan MGF digunakan sebagai fakta tanpa bukti analisis kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3 Subbab E dan akan dibandingkan dengan MGF Poisson pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis MGF Binomial sebagai $n(q + pe^t)$ alih-alih $(q + pe^t)^n$.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku rasio varians-ke-mean (indeks dispersi)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa varian Binomial selalu lebih kecil daripada meannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan indeks dispersi $D = \mathrm{Var}(X)/E[X] = 1 - p$ sebagai ciri diagnostik awal data Binomial.</p>
  <h4>Poin bahasan</h4><p>Bukti $D = 1 - p \lt 1$ untuk setiap $p > 0$; makna underdispersi; perbandingan cepat terhadap Poisson ($D = 1$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks dispersi (Fano factor) $D = \mathrm{Var}(X)/E[X]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X \sim \mathrm{Bin}(n, p)$ dengan $p > 0$: $D = \frac{np(1-p)}{np} = 1 - p \lt 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dataset jumlah sukses memiliki rata-rata $\bar{x} = 8$ dan varian $s^2 = 3,2$, maka $\hat{D} = 0,4$ sehingga memberi petunjuk awal $\hat{p} = 1 - 0,4 = 0,6$ dan $\hat{n} \approx 8/0,6 \approx 13$. Latihan: mengapa dataset dengan $\bar{x} = 4$ dan $s^2 = 9$ tidak cocok dimodelkan Binomial murni?</p>
  <h4>Batas Cakupan</h4><p>Penduga momen ini peka terhadap fluktuasi sampel kecil dan bukan uji hipotesis formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan diagnostik penting menuju Bab 11 (Binomial vs Poisson) dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio $D \lt 1$ berarti ukuran sampel $n$ terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Momen proporsi sampel dan efek ukuran n</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jumlah sukses X dengan proporsi sukses p-hat = X/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean dan simpangan baku proporsi sukses serta menganalisis seberapa cepat ia memusat di sekitar $p$.</p>
  <h4>Poin bahasan</h4><p>Transformasi linear $\hat{p} = X/n$; $E[\hat{p}] = p$; $\mathrm{Var}(\hat{p}) = p(1-p)/n$; hukum akar kuadrat $n$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi sukses sampel $\hat{p} = X/n$ dengan dukungan $\{0, 1/n, 2/n, \text{hingga } 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[\hat{p}] = p$, $\mathrm{SD}(\hat{p}) = \sqrt{\frac{p(1-p)}{n}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p = 0,5$, memperkecil $\mathrm{SD}(\hat{p})$ dari $0,05$ menjadi $0,01$ membutuhkan peningkatan $n$ dari $100$ menjadi $2500$ (25 kali lipat). Latihan: hitung $\mathrm{SD}(\hat{p})$ untuk $n = 1600$ dan $p = 0,2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembentukan selang kepercayaan Wald atau Wilson secara formal.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis momen Binomial sebelum beralih ke teknik perhitungan praktis di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan $n$ akan memangkas simpangan baku proporsi menjadi setengahnya (seharusnya dibagi $\sqrt{2}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menghitung peluang binomial</h2></summary>
<p><strong>Catatan:</strong> Menguasai teknik perhitungan manual dan numerik untuk peluang tepat, peluang kumulatif, komplemen, dan rekurensi Binomial.</p>
  <details>
  <summary><h3>A. Menghitung peluang tepat P(X = k) secara efisien</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pembatalan faktorial agar perhitungan tangan tidak meluap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(X = k)$ pada Binomial dengan pembatalan faktorial dan pengurutan perkalian yang stabil.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!}$; menjaga bilangan perantara tetap kecil; pemakaian simetri $\binom{n}{k} = \binom{n}{n-k}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien binomial yang disederhanakan tanpa menghitung $n!$ penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$; untuk $n$ besar, hitung dalam domain logaritma $\ln P(X = k) = \ln \binom{n}{k} + k\ln p + (n-k)\ln(1-p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 20, k = 3, p = 0,1$: $\binom{20}{3} = (20\cdot 19\cdot 18)/6 = 1140$, sehingga $P(X=3) = 1140(0,001)(0,9)^{17} \approx 1140(0,001)(0,16677) \approx 0,1901$. Latihan: hitung $P(X=2)$ untuk parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma fungsi gamma tak lengkap untuk komputasi pustaka ilmiah.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan PMF Binomial yang diturunkan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $20!$ lalu membaginya dengan $17!$ secara manual padahal cukup mengalikan tiga faktor $20 \times 19 \times 18$.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan rekurensi antar-nilai PMF Binomial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan P(X = k+1) langsung dari P(X = k) tanpa menghitung ulang faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel lengkap PMF Binomial menggunakan rasio rekurensi yang hemat langkah.</p>
  <h4>Poin bahasan</h4><p>Rasio $p(k+1)/p(k) = \frac{n-k}{k+1}\cdot\frac{p}{1-p}$; mendeteksi titik naik dan turun grafik PMF; pengisian tabel berurutan mulai dari $p(0) = (1-p)^n$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan rekurensi maju $p(k+1) = r_k p(k)$ dengan $r_k = \frac{n-k}{k+1}\frac{p}{1-p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p(0) = (1-p)^n$, lalu $p(k+1) = \frac{n-k}{k+1}\frac{p}{1-p} p(k)$ untuk $k = 0, 1, \text{hingga } n-1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathrm{Bin}(5, 0,2)$, diperoleh $p(0) = (0,8)^5 = 0,32768$. Dengan rasio $p/(1-p) = 1/4$: $p(1) = (5/1)(1/4)p(0) = 0,40960$, $p(2) = (4/2)(1/4)p(1) = 0,20480$. Latihan: lanjutkan hingga $p(5)$ dan pastikan jumlahnya tepat 1.</p>
  <h4>Batas Cakupan</h4><p>Untuk $n$ sangat besar dan $p$ dekat 1, mulai dari $p(0)$ dapat mengalami underflow; mulai dari modus jika memakai komputer.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan langsung rumus modus Binomial pada Bab 4 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio $(k+1)/(n-k)$ yang terbalik sehingga peluang membesar di ekor kanan.</p>
  </details>
  <details>
  <summary><h3>C. Peluang kumulatif dan penggunaan aturan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Memangkas jumlah suku pada perhitungan paling sedikit atau paling banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah pernyataan bahasa sehari-hari seperti minimal, maksimal, lebih dari, dan kurang dari menjadi jumlah peluang paling pendek.</p>
  <h4>Poin bahasan</h4><p>Penerjemahan ketat: minimal $k$ ($X \ge k$), lebih dari $k$ ($X > k$), maksimal $k$ ($X \le k$), kurang dari $k$ ($X \lt k$); komplemen $P(X \ge 1) = 1 - (1-p)^n$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF Binomial $F(k) = P(X \le k) = \sum_{j=0}^k \binom{n}{j}p^j(1-p)^{n-j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X \ge k) = 1 - F(k-1)$; $P(a \le X \le b) = F(b) - F(a-1)$; $P(X \ge 1) = 1 - (1-p)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 8 sensor independen dengan peluang gagal $p = 0,05$, peluang setidaknya satu sensor gagal adalah $1 - (0,95)^8 \approx 1 - 0,6634 = 0,3366$. Jauh lebih ringkas daripada menjumlahkan 8 suku. Latihan: tuliskan ekspresi terpendek untuk peluang maksimal 7 sensor gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas tabel distribusi tercetak secara detail karena kalkulator dan perangkat lunak modern lebih presisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan cepat soal cerita pada Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(X \ge 3) = 1 - P(X \le 3)$, yang tanpa sengaja ikut membuang peluang $P(X = 3)$.</p>
  </details>
  <details>
  <summary><h3>D. Peluang interval diskrit dan kehati-hatian titik ujung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan selang terbuka, tertutup, dan setengah terbuka pada peubah acak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(a \lt X \lt b)$, $P(a \le X \lt b)$, dan $P(a \lt X \le b)$ tanpa meleset satu nilai bulat.</p>
  <h4>Poin bahasan</h4><p>Daftar nilai bulat yang termuat pada masing-masing selang; penulisan ulang seluruh selang ke bentuk $F(u) - F(l)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik ujung inklusif ($\le, \ge$) versus eksklusif ($\lt, >$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a, b$ bulat dengan $a \le b$: $P(a \lt X \le b) = F(b) - F(a)$ dan $P(a \le X \le b) = F(b) - F(a-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X \sim \mathrm{Bin}(6, 0,5)$, peluang antara 2 dan 4 secara eksklusif $P(2 \lt X \lt 4)$ hanya memuat satu nilai yaitu $X = 3$: $\binom{6}{3}/64 = 20/64 = 0,3125$. Sebaliknya $P(2 \le X \le 4) = (15+20+15)/64 = 50/64 = 0,78125$. Latihan: hitung $P(2 \le X \lt 4)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi kekontinuan hampiran normal yang baru dipelajari di rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat CDF tangga dari Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $P(2 \lt X \lt 4) = P(2 \le X \le 4)$ seperti pada peubah acak kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan ukuran sampel n minimum</h3></summary>
  <p><strong>Catatan:</strong> Membalik masalah peluang: mencari berapa banyak percobaan n agar peluang sukses minimal 1 mencapai target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ketaksamaan $1 - (1-p)^n \ge \alpha$ memakai logaritma untuk menemukan bilangan bulat $n$ terkecil.</p>
  <h4>Poin bahasan</h4><p>Substitusi komplemen $(1-p)^n \le 1 - \alpha$; pengambilan logaritma alami; pembalikan arah ketaksamaan karena $\ln(1-p) \lt 0$; pembulatan ke atas (ceiling) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi langit-langit $\lceil x \rceil$: bilangan bulat terkecil yang lebih besar atau sama dengan $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$n \ge \frac{\ln(1 - \alpha)}{\ln(1 - p)}$, sehingga $n_{\min} = \left\lceil \frac{\ln(1 - \alpha)}{\ln(1 - p)} \right\rceil$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang menemukan cacat pada satu pemeriksaan acak adalah $p = 0,1$, berapa unit minimum $n$ agar peluang mendeteksi minimal satu cacat paling sedikit $\alpha = 0,95$? Hitung $\ln(0,05)/\ln(0,9) \approx (-2,9957)/(-0,10536) \approx 28,43$, jadi wajib $n_{\min} = 29$ unit. Latihan: hitung $n_{\min}$ jika target dinaikkan ke $\alpha = 0,99$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan ukuran sampel untuk uji dua arah atau daya statistik formal.</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan dengan rumus peluang langka Poisson $1 - e^{-np} \ge \alpha$ pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $28,43$ ke bawah menjadi $28$ sehingga peluang deteksi masih sedikit di bawah target 95 persen.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi numerik dan pencegahan kesalahan pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kebiasaan pengecekan kewajaran (sanity check) saat menghitung Binomial multi-langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil perhitungan peluang Binomial melalui rentang nilai, posisi terhadap mean, dan total peluang parsial.</p>
  <h4>Poin bahasan</h4><p>Tiga cek cepat: (1) setiap hasil dalam $[0,1]$, (2) massa terbesar dekat $np$, (3) simpan minimal 6 angka penting pada nilai perantara $(1-p)^n$ sebelum dibulatkan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan pembulatan berantai (cumulative rounding error).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas bawah total: $\sum_{k \in A} p(k) \le 1$; cek rasio monotonik sekitar modus $\lfloor(n+1)p\rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p = 0,98$ dan $n = 30$, membulatkan $0,98$ terlalu dini atau memakai $0,98^{30} \approx 0,55$ alih-alih $0,545484$ menimbulkan selisih lebih dari 0,8 persen saat dikalikan ulang pada $k=1,2,3$. Latihan: periksa apakah klaim $P(X = 12) = 0,25$ masuk akal untuk $\mathrm{Bin}(20, 0,2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis galat floating-point IEEE 754 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Binomial (Bab 4 sampai Bab 6) sebelum masuk ke Poisson.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $(1-p)$ menjadi 2 angka desimal sebelum memangkatkannya dengan $n$ besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sebaran Poisson</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan model pencacahan kejadian langka dalam selang waktu, luas, atau volume tetap dengan laju rata-rata konstan lambda.</p>
  <details>
  <summary><h3>A. Asumsi proses Poisson dan makna parameter lambda</h3></summary>
  <p><strong>Catatan:</strong> Merinci kondisi kapan cacah kejadian dalam suatu selang pantas dimodelkan Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah suatu fenomena pencacahan memenuhi asumsi independensi selang, homogenitas laju, dan tanpa kejadian serentak.</p>
  <h4>Poin bahasan</h4><p>Laju kejadian $\lambda = r \cdot t > 0$; tiga asumsi dasar (selang saling lepas bebas, laju konstan, peluang dua kejadian tepat bersamaan diabaikan) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X \sim \mathrm{Pois}(\lambda)$ menyatakan banyaknya kejadian dalam satu selang pengamatan dengan rata-rata $\lambda > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala laju linear: bila laju per satuan waktu adalah $r$, maka dalam selang sepanjang $t$ berlaku $\lambda = rt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika panggilan masuk rata-rata 4 per jam, maka dalam selang 15 menit ($t = 0,25$ jam) parameternya $\lambda = 4(0,25) = 1$, dan dalam 3 jam parameternya $\lambda = 12$. Latihan: tentukan $\lambda$ untuk 45 menit jika laju 6 pelanggan per jam.</p>
  <h4>Batas Cakupan</h4><p>Proses Poisson non-homogen dengan laju berubah terhadap waktu $\lambda(t)$ dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks fisik sebelum menurunkan PMF dari deret eksponensial dan limit Binomial.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter $\lambda = 4$ per jam secara langsung untuk menghitung peluang pada selang 15 menit.</p>
  </details>
  <details>
  <summary><h3>B. PMF Poisson dan pembuktian total peluang sama dengan satu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan validitas PMF Poisson langsung dari deret Taylor fungsi eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan PMF Poisson dan membuktikan bahwa jumlahnya atas seluruh bilangan bulat tak negatif bernilai tepat 1.</p>
  <h4>Poin bahasan</h4><p>Rumus $p(k) = e^{-\lambda}\lambda^k/k!$ untuk $k = 0, 1, 2, \text{dst.}$; bukti non-negatif; bukti jumlah memakai $e^\lambda = \sum_{k=0}^\infty \lambda^k/k!$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Euler $e \approx 2,71828$; dukungan $\mathcal{S}_X = \{0, 1, 2, \text{dst.}\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = \frac{e^{-\lambda} \lambda^k}{k!}$, $\sum_{k=0}^\infty \frac{e^{-\lambda}\lambda^k}{k!} = e^{-\lambda} e^{\lambda} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\lambda = 2$, $P(X = 0) = e^{-2} \approx 0,1353$, $P(X = 1) = 2e^{-2} \approx 0,2707$, dan $P(X = 2) = 2e^{-2} \approx 0,2707$. Latihan: hitung $P(X \ge 3)$ untuk $\lambda = 2$ memakai komplemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas definisi formal fungsi faktorial non-bulat.</p>
  <h4>Keterkaitan</h4><p>Akan digunakan untuk membuktikan nilai harapan dan varian di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membatasi dukungan Poisson hanya sampai $k = \lambda$ atau $k = 2\lambda$.</p>
  </details>
  <details>
  <summary><h3>C. Derivasi Poisson sebagai limit Binomial (paradigma kejadian langka)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konvergensi Bin(n, lambda/n) ke Pois(lambda) saat n menuju tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan langkah aljabar di balik konvergensi Binomial menuju Poisson ketika $n$ besar dan $p$ kecil dengan $np = \lambda$ tetap.</p>
  <h4>Poin bahasan</h4><p>Substitusi $p = \lambda/n$; pemecahan faktor $(1 - \lambda/n)^n \to e^{-\lambda}$; limit rasio $\frac{n(n-1)\cdots(n-k+1)}{n^k} \to 1$ [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Limit hukum bilangan kecil (law of rare events): $n \to \infty$, $p_n \to 0$, $np_n \to \lambda \in (0, \infty)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lim_{n \to \infty} \binom{n}{k} \left(\frac{\lambda}{n}\right)^k \left(1 - \frac{\lambda}{n}\right)^{n-k} = \frac{e^{-\lambda}\lambda^k}{k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $k = 0$: $\binom{n}{0}(1 - \lambda/n)^n = (1 - \lambda/n)^n \to e^{-\lambda}$. Pada $n = 1000, p = 0,002$ ($\lambda = 2$), nilai eksak $(0,998)^{1000} \approx 0,1351$ sangat dekat dengan $e^{-2} \approx 0,1353$. Latihan: periksa langkah limit untuk $k = 1$.</p>
  <h4>Batas Cakupan</h4><p>Batas galat formal menggunakan jarak variasi total (Le Cam) hanya diulas secara konseptual di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teori perbandingan Binomial vs Poisson pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hampiran Poisson ketika $n$ kecil atau $p$ dekat 0,5 hanya karena $np$ bernilai sedang.</p>
  </details>
  <details>
  <summary><h3>D. Sifat aditif (superposisi) peubah Poisson bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan jumlah dua pencacahan Poisson independen tetap bersebaran Poisson dengan laju dijumlahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sebaran jumlah kejadian dari dua atau lebih sumber Poisson yang saling bebas.</p>
  <h4>Poin bahasan</h4><p>Bukti lewat konvolusi binomial Newton dan bukti cepat lewat MGF; makna praktis penggabungan dua lini produksi atau dua saluran panggilan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi aliran kejadian independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $X \sim \mathrm{Pois}(\lambda_1)$ dan $Y \sim \mathrm{Pois}(\lambda_2)$ bebas, maka $X + Y \sim \mathrm{Pois}(\lambda_1 + \lambda_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran bantuan menerima panggilan teknis dengan laju $\lambda_1 = 3$/jam dan panggilan tagihan dengan laju $\lambda_2 = 5$/jam secara independen. Total panggilan bersebaran $\mathrm{Pois}(8)$/jam, sehingga peluang nol panggilan dalam satu jam adalah $e^{-8} \approx 0,000335$. Latihan: tentukan sebaran total panggilan dari 3 jam berturut-turut.</p>
  <h4>Batas Cakupan</h4><p>Sebaran selisih $X - Y$ (sebaran Skellam) tidak bersebaran Poisson dan berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan sifat penjumlahan Binomial di Bab 4 dan penggabungan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira laju dijumlahkan dengan kuadrat atau perkalian, bukan penjumlahan biasa $\lambda_1 + \lambda_2$.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan rekurensi dan modus sebaran Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai PMF Poisson berurutan dan mencari puncak grafiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan nilai modus $\mathrm{Pois}(\lambda)$ dan menghitung tabel PMF secara rekursif.</p>
  <h4>Poin bahasan</h4><p>Rasio $p(k+1)/p(k) = \lambda/(k+1)$; modus ganda pada $\lambda - 1$ dan $\lambda$ bila $\lambda$ bilangan bulat; modus tunggal $\lfloor \lambda \rfloor$ bila bukan bulat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rekurensi Poisson $p(k) = \frac{\lambda}{k} p(k-1)$ dengan basis $p(0) = e^{-\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p(k) \ge p(k-1) \iff k \le \lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\lambda = 3$ (bilangan bulat), diperoleh $p(2) = p(3) = 4,5 e^{-3} \approx 0,2240$ sebagai dua modus kembar. Pada $\lambda = 2,7$, modus tunggal berada di $k = \lfloor 2,7 \rfloor = 2$. Latihan: cari modus $\mathrm{Pois}(0,6)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma pembangkitan angka acak Poisson (Knuth/Ahrens-Dieter).</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan teknik rekurensi Binomial pada Bab 6 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap untuk $\lambda = 0,6$ modus tetap di $k = 1$; padahal $p(0) = e^{-0,6} \approx 0,5488$ jauh lebih besar daripada $p(1) \approx 0,3293$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Harapan dan varian Poisson</h2></summary>
<p><strong>Catatan:</strong> Membuktikan sifat ikonik equidispersi Poisson (mean sama dengan varian sama dengan lambda) beserta MGF, kemencengan, dan interpretasi praktisnya.</p>
  <details>
  <summary><h3>A. Pembuktian E[X] = lambda lewat pergeseran indeks deret</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan faktor k pada pembilang dengan k! pada penyebut lalu menggeser indeks m = k - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $E[X] = \lambda$ secara tepat dari definisi nilai harapan diskrit.</p>
  <h4>Poin bahasan</h4><p>Suku $k = 0$ hilang; pemfaktoran $k/k! = 1/(k-1)!$; pemfaktoran keluar $\lambda e^{-\lambda}$; pengenalan deret $e^\lambda$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran indeks penjumlahan $m = k - 1$ mulai dari $m = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = \sum_{k=1}^\infty k \frac{e^{-\lambda}\lambda^k}{k!} = \lambda e^{-\lambda} \sum_{m=0}^\infty \frac{\lambda^m}{m!} = \lambda e^{-\lambda} e^\lambda = \lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jumlah cacat per meter kabel mengikuti $\mathrm{Pois}(1,5)$, rata-rata cacat pada 10 meter kabel adalah $E[X_{10}] = 15$. Latihan: ulangi bukti pergeseran indeks untuk menunjukkan $E[X(X-1)] = \lambda^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen faktorial orde umum $E[X(X-1)\cdots(X-r+1)] = \lambda^r$ di luar orde kedua.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jalan langsung menuju penurunan varian di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memulai indeks pergeseran $m = k - 1$ dari $m = -1$ alih-alih membuang suku $k = 0$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Var(X) = lambda dan sifat equidispersi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan momen faktorial kedua E[X(X-1)] = lambda^2 untuk menurunkan Var(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $\mathrm{Var}(X) = \lambda$ dan menggunakan rasio $D = \mathrm{Var}(X)/E[X] = 1$ untuk diagnostik model.</p>
  <h4>Poin bahasan</h4><p>Trik $E[X^2] = E[X(X-1)] + E[X] = \lambda^2 + \lambda$; pengurangan $(E[X])^2 = \lambda^2$; simpangan baku $\sqrt{\lambda}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Equidispersi: kondisi teoretis ketika varian sama persis dengan nilai harapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(X) = (\lambda^2 + \lambda) - \lambda^2 = \lambda$, sehingga $\mathrm{SD}(X) = \sqrt{\lambda}$ dan $D = \frac{\lambda}{\lambda} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada panggilan layanan dengan rata-rata $\lambda = 9$ per jam, simpangan bakunya adalah $\sqrt{9} = 3$ per jam. Pada rata-rata $\lambda = 100$ per hari, simpangan bakunya $10$ (hanya 10 persen dari rata-rata). Latihan: bandingkan rasio $\mathrm{SD}(X)/E[X]$ saat $\lambda = 4$ versus $\lambda = 64$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji dispersi Cameron-Trivedi untuk data regresi hitung.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda tegas dari Binomial ($D \lt 1$, Bab 5) dan Geometrik ($D > 1$, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata dan varian punya satuan yang sama sehingga menyamakan $\lambda$ dengan simpangan bakunya.</p>
  </details>
  <details>
  <summary><h3>C. MGF dan PGF sebaran Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MGF eksponensial ganda exp(lambda(e^t - 1)) dan membuktikan ulang momen serta superposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan MGF Poisson dan memakainya untuk mengenali sebaran jumlah peubah Poisson bebas.</p>
  <h4>Poin bahasan</h4><p>PGF $G_X(s) = e^{\lambda(s-1)}$; MGF $M_X(t) = e^{\lambda(e^t - 1)}$; turunan berantai $M_X'(0) = \lambda$ dan $M_X''(0) = \lambda^2 + \lambda$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembangkit momen berlaku untuk seluruh $t \in \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$M_X(t) = \sum_{k=0}^\infty e^{tk} e^{-\lambda}\frac{\lambda^k}{k!} = e^{-\lambda} \sum_{k=0}^\infty \frac{(\lambda e^t)^k}{k!} = \exp(\lambda(e^t - 1))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $M_X(t) = e^{2(e^t - 1)}$ dan $M_Y(t) = e^{5(e^t - 1)}$ dengan $X \perp Y$, maka $M_{X+Y}(t) = e^{7(e^t - 1)}$ sehingga $X + Y \sim \mathrm{Pois}(7)$. Latihan: turunkan $G_X(s) = e^{\lambda(s-1)}$ dan periksa $G_X'(1) = \lambda$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi pembangkit kumulan $K_X(t) = \lambda(e^t - 1)$ secara penuh.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan MGF Binomial pada Bab 5 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menulis $M_X(t) = e^{\lambda e^t}$ dengan melupakan suku $-1$ di eksponen.</p>
  </details>
  <details>
  <summary><h3>D. Kemencengan, kurtosis, dan bentuk saat lambda membesar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa grafik Poisson berubah dari sangat menceng kanan menjadi hampir simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kemencengan $\gamma_1 = \lambda^{-1/2}$ dan menafsirkan konvergensi bentuk saat $\lambda$ meningkat.</p>
  <h4>Poin bahasan</h4><p>Kemencengan $\gamma_1 = 1/\sqrt{\lambda} > 0$ (selalu menceng kanan); kurtosis berlebih $\gamma_2 = 1/\lambda$; peluruhan menuju 0 seperti lonceng normal [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kemencengan positif menunjukkan ekor kanan lebih panjang daripada ekor kiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\gamma_1 = \frac{1}{\sqrt{\lambda}}$ dan $\gamma_2 = \frac{1}{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\lambda = 1$, $\gamma_1 = 1$ dan $\gamma_2 = 1$ (jelas menceng). Untuk $\lambda = 25$, $\gamma_1 = 0,2$ dan $\gamma_2 = 0,04$ (tampak cukup simetris). Latihan: tentukan nilai $\lambda$ minimum agar $\gamma_1 \le 0,1$.</p>
  <h4>Batas Cakupan</h4><p>Teorema batas pusat untuk Poisson dibuktikan secara formal di rumpun 04, bukan di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat kemencengan Bernoulli (Bab 3) dan mempersiapkan intuisi simetri untuk Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathrm{Pois}(\lambda)$ bisa menceng kiri saat $\lambda$ sangat besar.</p>
  </details>
  <details>
  <summary><h3>E. Batas penyebaran dan aturan praktis 3 simpangan baku</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan rentang nilai wajar cacah Poisson dengan pusat lambda dan sebaran akar lambda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat kisaran nilai tipikal $\lambda \pm 2\sqrt{\lambda}$ atau $\lambda \pm 3\sqrt{\lambda}$ untuk mendeteksi lonjakan tak wajar.</p>
  <h4>Poin bahasan</h4><p>Perbandingan fluktuasi normal vs anomali operasional; pemotongan batas bawah di 0 karena cacah tak negatif [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kendali kasar $\lambda \pm 3\sqrt{\lambda}$ (setara prinsip c-chart dasar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kisaran wajar kasar: $[\max(0, \lambda - 3\sqrt{\lambda}), \lambda + 3\sqrt{\lambda}]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rata-rata gangguan server adalah $\lambda = 16$ per minggu, maka $\sqrt{\lambda} = 4$ sehingga rentang kasar 3 simpangan baku adalah $[4, 28]$. Lonjakan 32 gangguan menandakan laju kemungkinan sudah bergeser. Latihan: hitung rentang 3 simpangan baku untuk $\lambda = 4$.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini hanya aproksimasi pemantauan awal; batas pasti memakai kuantil PMF Poisson atau uji hipotesis.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali dalam kajian kasus panggilan layanan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan batas bawah negatif (misal $4 - 6 = -2$) untuk banyaknya kejadian cacah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sebaran geometrik</h2></summary>
<p><strong>Catatan:</strong> Memodelkan jumlah percobaan Bernoulli independen hingga sukses pertama kali terjadi, termasuk PMF, CDF, mean, dan varian.</p>
  <details>
  <summary><h3>A. Definisi dan konvensi dukungan sebaran Geometrik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan penggunaan Konvensi 1 (k = 1, 2, 3, dst.) dan cara berpindah ke Konvensi 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis PMF dan CDF sebaran Geometrik pada kedua konvensi tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Konvensi 1 ($X \in \{1, 2, 3, \text{dst.}\}$): jumlah percobaan termasuk sukses; Konvensi 0 ($Y = X-1 \in \{0, 1, 2, \text{dst.}\}$): jumlah kegagalan sebelum sukses [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X \sim \mathrm{Geom}_1(p)$ dengan $0 \lt p \le 1$ dan $q = 1 - p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvensi 1: $P(X = k) = (1-p)^{k-1} p$ ($k \ge 1$) dan $P(X \le k) = 1 - (1-p)^k$. Konvensi 0: $P(Y = j) = (1-p)^j p$ ($j \ge 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lemparan dadu adil ($p = 1/6$), peluang angka 6 pertama kali muncul tepat di lemparan ke-4 adalah $(5/6)^3(1/6) = 125/1296 \approx 0,0965$. Latihan: hitung peluang angka 6 pertama muncul paling lambat di lemparan ke-4.</p>
  <h4>Batas Cakupan</h4><p>Jika $p = 0$, sukses tidak pernah terjadi sehingga peubah tak terhingga tidak membentuk PMF sah.</p>
  <h4>Keterkaitan</h4><p>Menyambung kesepakatan notasi di Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai pangkat $k$ alih-alih $k-1$ untuk Konvensi 1 sehingga total peluang hanya $1 - p$ bukan $1$.</p>
  </details>
  <details>
  <summary><h3>B. Bukti total peluang dan rumus ekor kanan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan deret geometri tak hingga untuk memverifikasi PMF dan mencari peluang tunggu panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan jumlah PMF Geometrik sama dengan 1 dan menghitung peluang ekor $P(X > k) = (1-p)^k$.</p>
  <h4>Poin bahasan</h4><p>Deret geometri $\sum_{k=1}^\infty q^{k-1} = 1/(1-q) = 1/p$; interpretasi cerita $P(X > k)$: $k$ percobaan pertama semuanya gagal [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi sintasan (survival function) $S(k) = P(X > k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sum_{k=1}^\infty q^{k-1}p = p \cdot \frac{1}{1-q} = 1$; $P(X > k) = (1-p)^k$ dan $P(X \ge k) = (1-p)^{k-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang harus menunggu lebih dari 5 panggilan telepon sebelum terhubung (bila peluang terhubung $p = 0,25$) adalah $(0,75)^5 \approx 0,2373$. Latihan: hitung $P(X \ge 5)$ untuk $p = 0,25$ dan bandingkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi kontinu (sebaran Eksponensial) kecuali sebagai analog perbandingan singkat di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Rumus sintasan $P(X > k) = q^k$ menjadi kunci langsung pembuktian sifat tanpa ingatan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(X > k)$ dengan menjumlahkan deret dari $k+1$ sampai tak hingga ketika rumus satu baris $q^k$ langsung tersedia.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan nilai harapan E[X] = 1/p</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mean Geometrik lewat langkah pertama (first-step analysis) dan deret turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $E[X] = 1/p$ pada Konvensi 1 dan $E[Y] = (1-p)/p$ pada Konvensi 0.</p>
  <h4>Poin bahasan</h4><p>Metode kondisioning langkah pertama: $E[X] = 1 + (1-p)E[X]$; metode turunan deret geometri $\sum k q^{k-1} = 1/(1-q)^2$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis langkah pertama (first-step conditioning) pada percobaan awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvensi 1: $E[X] = \frac{1}{p}$. Konvensi 0: $E[Y] = E[X] - 1 = \frac{1-p}{p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lemparan dadu adil ($p = 1/6$), rata-rata banyaknya lemparan hingga muncul angka 6 pertama adalah $1/(1/6) = 6$ lemparan, sementara rata-rata banyaknya kegagalan sebelum angka 6 adalah $5$. Latihan: hitung $E[X]$ dan $E[Y]$ bila $p = 0,04$.</p>
  <h4>Batas Cakupan</h4><p>Pernyataan formal tentang kekonvergenan $E[X]$ memakai ekspektasi bersyarat diulas penuh pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Membandingkan perilaku waktu tunggu dengan rata-rata cacah Binomial $np$.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan $E[X] = 1/p$ saat soal secara tegas menanyakan jumlah kegagalan sebelum sukses pertama.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan varian dan rasio dispersi Geometrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung varian (1-p)/p^2 yang sama persis pada kedua konvensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $\mathrm{Var}(X) = (1-p)/p^2$ dan menafsirkan sifat overdispersinya ketika $p$ kecil.</p>
  <h4>Poin bahasan</h4><p>Invariansi varian terhadap geseran konstanta $\mathrm{Var}(X - 1) = \mathrm{Var}(X)$; penurunan melalui MGF atau turunan kedua deret geometri; indeks dispersi $D = (1-p)/p$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks dispersi Geometrik Konvensi 1: $D = \frac{\mathrm{Var}(X)}{E[X]} = \frac{1-p}{p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(X) = \mathrm{Var}(Y) = \frac{1-p}{p^2}$, $\mathrm{SD}(X) = \frac{\sqrt{1-p}}{p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p = 0,1$, diperoleh $E[X] = 10$, $\mathrm{Var}(X) = 0,9/0,01 = 90$, dan $\mathrm{SD}(X) = \sqrt{90} \approx 9,49$ (hampir sebesar meannya). Ini menunjukkan sebaran sangat menyebar ke kanan dengan $D = 9$. Latihan: hitung $\mathrm{Var}(X)$ dan $D$ saat $p = 0,5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjumlahan $r$ peubah Geometrik (Binomial Negatif) di luar rujukan singkat Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kontras tajam dispersi: Binomial ($D \lt 1$), Poisson ($D = 1$), dan Geometrik ($D > 1$ bila $p \lt 0,5$).</p>
  <h4>Kesalahan umum</h4><p>Mengira varian ikut berkurang 1 saat berpindah dari Konvensi 1 ke Konvensi 0.</p>
  </details>
  <details>
  <summary><h3>E. Modus, median, dan MGF sebaran Geometrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa modus Geometrik selalu 1 sementara median mendekati ln(2)/p saat p kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung modus, median, dan MGF Geometrik beserta syarat domain konvergensinya.</p>
  <h4>Poin bahasan</h4><p>PMF selalu menurun sehingga modus $k = 1$; penyelesaian $(1-p)^m \le 0,5$ untuk median; MGF $M_X(t) = \frac{pe^t}{1 - qe^t}$ untuk $t \lt -\ln q$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Median diskrit: nilai $m$ terkecil dengan $F(m) \ge 0,5$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Modus $= 1$; median $m = \left\lceil \frac{\ln(0,5)}{\ln(1-p)} \right\rceil$; $M_X(t) = \frac{pe^t}{1 - (1-p)e^t}$ bila $(1-p)e^t \lt 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p = 0,1$, mean adalah $10$, modus adalah $1$, dan median adalah $\lceil \ln(0,5)/\ln(0,9) \rceil = \lceil 6,579 \rceil = 7$. Jadi lebih dari separuh percobaan selesai sebelum rata-ratanya. Latihan: cari median untuk $p = 0,25$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hampiran eksponensial kontinu untuk median di luar pengamatan perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan modus-mean pada Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi MGF Geometrik di $t = 1$ tanpa memeriksa apakah $(1-p)e^1 \lt 1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sifat tanpa ingatan geometrik</h2></summary>
<p><strong>Catatan:</strong> Menguraikan sifat khas memoryless pada sebaran Geometrik, pembuktian ketunggalannya di dunia diskrit, dan kekeliruan psikologis yang sering muncul.</p>
  <details>
  <summary><h3>A. Pernyataan formal dan pembuktian sifat tanpa ingatan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setelah k kegagalan awal, sisa waktu tunggu tetap bersebaran Geom(p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $P(X > m + k \mid X > m) = P(X > k)$ untuk semua bilangan bulat tak negatif $m, k$.</p>
  <h4>Poin bahasan</h4><p>Penerapan definisi peluang bersyarat; pembatalan faktor $q^m$ antara pembilang dan penyebut; makna praktis proses seolah mulai dari nol [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat tanpa ingatan (memorylessness): sebaran sisa waktu tunggu $X - m$ bersyarat $X > m$ sama persis dengan sebaran awal $X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X > m + k \mid X > m) = \frac{P(X > m + k)}{P(X > m)} = \frac{q^{m+k}}{q^m} = q^k = P(X > k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila seseorang sudah gagal melempar angka 6 selama 10 kali berturut-turut, peluang ia masih gagal 4 kali berikutnya adalah $P(X > 14 \mid X > 10) = P(X > 4) = (5/6)^4 \approx 0,4823$, sama persis seperti di awal permainan. Latihan: hitung $E[X \mid X > 10]$ untuk dadu adil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi kontinu sifat tanpa ingatan (sebaran Eksponensial) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung fungsi sintasan $P(X > k) = q^k$ dari Bab 9 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(X \ge m + k \mid X \ge m) = P(X > k)$ dengan mencampur tanda ketat dan tak ketat.</p>
  </details>
  <details>
  <summary><h3>B. Ketunggalan Geometrik sebagai satu-satunya sebaran diskrit tanpa ingatan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap sebaran diskrit positif yang tanpa ingatan wajib berbentuk Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alur pembuktian induksi bahwa fungsi sintasan $S(k) = P(X > k)$ harus memenuhi $S(k) = S(1)^k$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $m = 1$ memberi $S(k+1) = S(1)S(k)$; induksi menghasilkan $S(k) = (1-p)^k$ dengan $p = 1 - S(1) = P(X = 1)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Karakterisasi distribusi: sifat tunggal yang secara unik menentukan seluruh keluarga PMF.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S(m+k) = S(m)S(k) \implies S(k) = [S(1)]^k = (1-p)^k$, sehingga $P(X=k) = S(k-1) - S(k) = (1-p)^{k-1}p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah permainan kartu menjanjikan bahwa peluang gagal satu ronde lagi tidak bergantung pada berapa ronde telah berlalu; menurut teorema ketunggalan, distribusi jumlah ronde hingga menang pasti Geometrik. Latihan: tunjukkan mengapa sebaran Uniform Diskrit $\{1, 2, 3, 4\}$ tidak tanpa ingatan.</p>
  <h4>Batas Cakupan</h4><p>Kasus degeneratif $p = 1$ ($S(1) = 0$) juga memenuhi persamaan secara trivial dan biasanya dipisahkan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan keistimewaan Geometrik dibandingkan tiga keluarga klasik lain di Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebaran Poisson atau Binomial juga memiliki sifat tanpa ingatan.</p>
  </details>
  <details>
  <summary><h3>C. Sisa harapan bersyarat dan interpretasi praktis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung E[X | X > m] = m + 1/p dan membedakannya dari harapan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata total percobaan bersyarat telah mengalami $m$ kegagalan awal.</p>
  <h4>Poin bahasan</h4><p>Pemecahan $X = m + R$ di mana $R = X - m \sim \mathrm{Geom}_1(p)$ bersyarat $X > m$; total rata-rata $m + 1/p$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Harapan sisa umur (mean residual life): $E[X - m \mid X > m] = 1/p$ konstan untuk semua $m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X \mid X > m] = m + E[X] = m + \frac{1}{p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila peluang sukses sebuah percobaan lab adalah $p = 0,2$ ($E[X] = 5$), dan 8 percobaan pertama sudah gagal, maka rata-rata total percobaan yang diperlukan hingga sukses pertama menjadi $8 + 5 = 13$ (bukan tetap 5!). Latihan: berapa tambahan percobaan rata-rata setelah 20 kegagalan berturut-turut?</p>
  <h4>Batas Cakupan</h4><p>Pada keandalan mesin nyata yang mengalami keausan fisik, mean residual life biasanya menurun, sehingga model Geometrik tidak lagi tepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi harapan bersyarat yang akan dipelajari sistematis pada Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setelah 8 kegagalan, sisa percobaan rata-rata pasti berkurang karena sudah dekat target.</p>
  </details>
  <details>
  <summary><h3>D. Kekeliruan penjudi (gambler fallacy) dan ilusi jatuh tempo</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa otak manusia sering menolak sifat tanpa ingatan pada percobaan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hukum bilangan besar jangka panjang dari keyakinan keliru bahwa peluang sukses naik setelah deretan kegagalan.</p>
  <h4>Poin bahasan</h4><p>Contoh koin 10 kali Gambar berturut-turut; arti pengenceran deviasi oleh sampel baru bukan kompensasi balik; pembeda dengan pengambilan kartu tanpa pengembalian [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kekeliruan penjudi (gambler fallacy): keyakinan salah bahwa kejadian bebas yang lama tidak muncul menjadi lebih mungkin muncul pada percobaan berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk percobaan bebas: $P(X_{11} = A \mid X_1 = G, \text{sampai } X_{10} = G) = P(X_{11} = A) = 0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam penarikan tanpa pengembalian 52 kartu, jika 10 kartu bukan As sudah keluar, peluang As memang naik dari $4/52$ ke $4/42$. Namun pada dadu adil atau rolet independen, peluang tidak berubah sedikit pun. Latihan: beri satu contoh kasus nyata di mana asumsi tanpa ingatan memang salah karena faktor fisik.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan psikologi kognitif bias representativeness berada di luar cakupan bidang Matematika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1 Subbab C tentang pentingnya memeriksa independensi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan koreksi proporsi jangka panjang (pengenceran) dengan pembalikan peluang di percobaan berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi geometrik pada desain uji coba dan laju kegagalan konstan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model Geometrik pada percobaan ulang jaringan (retransmission) dan usia komponen diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan jumlah pengiriman ulang paket data dan menilai batas kevalidan asumsi laju kegagalan konstan (hazard rate konstan).</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi hazard diskrit $h(k) = P(X = k \mid X \ge k)$; pada Geometrik $h(k) = p$ konstan; perbandingan dengan komponen yang menua ($h(k)$ naik) atau komponen bayi ($h(k)$ turun) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju hazard diskrit $h(k) = \frac{P(X = k)}{P(X \ge k)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\mathrm{Geom}_1(p)$: $h(k) = \frac{(1-p)^{k-1}p}{(1-p)^{k-1}} = p$ untuk seluruh $k \ge 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah protokol jaringan mengirim ulang paket data yang gagal dengan peluang sukses $p = 0,85$ per usaha independen. Rata-rata pengiriman adalah $1/0,85 \approx 1,18$ kali, dan peluang butuh lebih dari 3 kali kirim adalah $(0,15)^3 = 0,003375$. Latihan: hitung peluang paket terkirim dalam maksimal 2 kali usaha.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model Weibull diskrit atau laju kegagalan kurva bak mandi (bathtub curve) secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan empat keluarga klasik sebelum perbandingan silang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai model Geometrik untuk usia baterai ponsel yang jelas mengalami penurunan kapasitas seiring siklus pengisian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Membandingkan binomial dan Poisson</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kapan Poisson akurat menghampiri Binomial, seberapa besar galatnya, dan kapan perbedaan dukungan serta varian menjadi penentu.</p>
  <details>
  <summary><h3>A. Aturan jempol hampiran Poisson untuk Binomial</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat praktis n besar dan p kecil agar Pois(np) dekat dengan Bin(n,p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan hampiran $\mathrm{Bin}(n,p) \approx \mathrm{Pois}(np)$ berdasarkan ukuran $n$, $p$, dan $np$.</p>
  <h4>Poin bahasan</h4><p>Syarat klasik buku teks: $n \ge 20$ dan $p \le 0,05$, atau $n \ge 100$ dan $np \le 10$; perbandingan nilai mean sama ($np = \lambda$) dan varian ($np(1-p)$ vs $np$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif varian: $\frac{\lambda - np(1-p)}{\lambda} = p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $p$ kecil, $\mathrm{Var}(\mathrm{Bin}) = np(1-p) \approx np = \mathrm{Var}(\mathrm{Pois})$. Makin kecil $p$, makin dekat kedua distribusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n = 200, p = 0,01$ ($\lambda = 2$), galat relatif varian hanya $1$ persen ($1,98$ vs $2,00$), sehingga hampiran sangat tajam. Sebaliknya pada $n = 20, p = 0,4$ ($\lambda = 8$), varian berbeda drastis ($4,8$ vs $8,0$), sehingga hampiran buruk. Latihan: periksa apakah $\mathrm{Bin}(50, 0,02)$ cocok dihampiri Poisson.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hampiran normal de Moivre-Laplace yang menjadi bahasan rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menggunakan limit Binomial-ke-Poisson dari Bab 7 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa besarnya $n$ tanpa memastikan $p$ cukup kecil.</p>
  </details>
  <details>
  <summary><h3>B. Batas galat variasi total Le Cam secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan batas atas eksplisit pada selisih peluang antara Binomial dan Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai batas galat sederhana untuk menjamin seberapa jauh peluang hampiran Poisson dapat melenceng dari Binomial eksak.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan Le Cam untuk jumlah Bernoulli bebas: $d_{\mathrm{TV}}(\mathrm{Bin}(n,p), \mathrm{Pois}(np)) \le np^2$; ketajaman batas ketika $p$ sangat kecil [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak variasi total $d_{\mathrm{TV}}(P, Q) = \max_A |P(A) - Q(A)|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap kejadian $A \subseteq \{0, 1, 2, \text{dst.}\}$: $|P_{\mathrm{Bin}}(A) - P_{\mathrm{Pois}}(A)| \le np^2$ (bahkan $\min(1, 1/\lambda)np^2$ versi lebih ketat).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $n = 1000$ dan $p = 0,001$ ($\lambda = 1$), maka galat maksimum untuk kejadian apa pun dijamin tidak melebihi $1000(10^{-6}) = 0,001$. Latihan: hitung batas atas galat Le Cam untuk $n = 500, p = 0,004$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kopling (coupling) untuk ketaksamaan Le Cam dipelajari pada mata kuliah peluang lanjut.</p>
  <h4>Keterkaitan</h4><p>Memberikan kepastian kuantitatif di atas aturan jempol Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat bergantung pada $np$ saja padahal faktor $np^2 = \lambda p$ memperlihatkan pentingnya $p$ kecil.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan nilai numerik eksak vs hampiran di pusat dan ekor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan angka peluang titik per titik untuk k = 0, 1, 2, 3 dan ekor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati perbedaan perilaku hampiran di dekat mean versus di bagian ekor ekstrem.</p>
  <h4>Poin bahasan</h4><p>Perhitungan berdampingan $P(X=k)$ untuk $n=50, p=0,04$ ($\lambda=2$); pengamatan bahwa Poisson selalu memberi massa positif di $k > n$ sedangkan Binomial nol [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak $|p_{\mathrm{Bin}}(k) - p_{\mathrm{Pois}}(k)|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di $k = 0$: perbandingan $(1-p)^n$ terhadap $e^{-np}$. Untuk $n=50, p=0,04$: $(0,96)^{50} \approx 0,12989$ vs $e^{-2} \approx 0,13534$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=50, p=0,04$: di $k=1$, Binomial memberi $0,2706$ dan Poisson $0,2707$ (nyaris identik); di $k=2$, Binomial $0,2762$ vs Poisson $0,2707$; di $k=51$, Binomial $0$ sedangkan Poisson kecil namun positif. Latihan: hitung selisih di $k=0$ untuk $n=20, p=0,1$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi numerik di sini berfokus pada contoh tangan dan bukan analisis asimtotik orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teknik evaluasi eksak Bab 6 dan rekurensi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hampiran Poisson untuk menghitung peluang $k = n$ pada $n$ kecil, di mana ekor Binomial terpotong tajam.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi fungsi pembangkit momen Binomial ke Poisson</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan limit Bin(n, lambda/n) ke Pois(lambda) melalui MGF dalam tiga baris aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan limit MGF $(1 + \frac{\lambda(e^t-1)}{n})^n \to \exp(\lambda(e^t-1))$.</p>
  <h4>Poin bahasan</h4><p>Pemakaian limit standar $(1 + x/n)^n \to e^x$; substitusi $x = \lambda(e^t - 1)$; kesimpulan konvergensi distribusi melalui teorema kontinuitas [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergensi dalam distribusi (sebaran) melalui limit MGF untuk semua $t \in \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lim_{n \to \infty} \left(1 - \frac{\lambda}{n} + \frac{\lambda}{n}e^t\right)^n = \lim_{n \to \infty} \left(1 + \frac{\lambda(e^t - 1)}{n}\right)^n = e^{\lambda(e^t - 1)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti ini langsung menjelaskan mengapa bahkan ketika $p_i$ sedikit berbeda antar-percobaan namun semuanya kecil, jumlahnya masih mendekati $\mathrm{Pois}(\sum p_i)$. Latihan: ulangi argumen serupa memakai PGF $G_X(s)$.</p>
  <h4>Batas Cakupan</h4><p>Teorema kontinuitas Levy-Cramer dipakai sebagai fakta tanpa pembuktian analisis fungsional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan MGF Binomial (Bab 5) dan MGF Poisson (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $t$ harus ditahan tetap saat mengambil limit $n \to \infty$.</p>
  </details>
  <details>
  <summary><h3>E. Membedakan kejadian Poisson dan Binomial pada data nyata</h3></summary>
  <p><strong>Catatan:</strong> Memakai batas atas cacah dan indeks dispersi untuk memilih model yang benar secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah dataset empiris lebih sesuai dimodelkan sebagai Binomial atau Poisson berdasarkan mekanisme dan dispersi.</p>
  <h4>Poin bahasan</h4><p>Apakah ada batas atas alami $n$ yang terukur? Apakah percobaan dapat dibagi menjadi unit biner terpisah? Uji cepat $\hat{D} = s^2/\bar{x}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Underdispersi ($D \lt 1$) mengarah ke Binomial; equidispersi ($D \approx 1$) mengarah ke Poisson; overdispersi ($D > 1$) menuntut model lebih luas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila $n$ diketahui jelas dan $p > 0,1$, gunakan Binomial. Bila $n$ sangat besar atau tak tercatat (misal jumlah molekul, pelanggan potensial kota), gunakan Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah kesalahan ketik per halaman buku lebih pas dimodelkan Poisson karena jumlah karakter potensial sangat besar dan peluang salah per huruf amat kecil; sebaliknya jumlah mahasiswa lulus dari kelas berisi 30 orang wajib memakai Binomial. Latihan: pilih model untuk jumlah bola masuk dari 10 tembakan bebas basket.</p>
  <h4>Batas Cakupan</h4><p>Keputusan akhir pada data industri tetap perlu pemeriksaan grafik residu dan uji kecocokan statistik.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan langsung bagi Bab 15, Bab 17, dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan jumlah mahasiswa lulus dari kelas 30 orang dengan Poisson($\lambda$) lalu mengizinkan kemungkinan 35 orang lulus.</p>
  </details>
  <details>
  <summary><h3>F. Kaitan kondisional: Binomial dari dua Poisson bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jembatan dua arah yang indah: jika X ~ Pois(a) dan Y ~ Pois(b) bebas, maka X | (X+Y=n) ~ Bin(n, a/(a+b)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sebaran bersyarat $X$ given $X + Y = n$ untuk dua peubah Poisson bebas.</p>
  <h4>Poin bahasan</h4><p>Perhitungan rasio $\frac{P(X=k)P(Y=n-k)}{P(X+Y=n)}$; munculnya koefisien binomial dan peluang $p = \lambda_1/(\lambda_1+\lambda_2)$; aplikasi penipisan (thinning) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi bersyarat penjumlahan dua aliran Poisson independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X \mid (X + Y = n) \sim \mathrm{Bin}\left(n, \frac{\lambda_1}{\lambda_1 + \lambda_2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Panggilan masuk dari wilayah Barat ($\lambda_1 = 3$/jam) dan Timur ($\lambda_2 = 7$/jam). Jika total panggilan dalam satu jam tercatat tepat $n = 8$, maka banyaknya panggilan dari Barat bersebaran $\mathrm{Bin}(8, 0,3)$, sehingga rata-ratanya $2,4$ panggilan. Latihan: hitung peluang tepat 3 dari 8 panggilan tersebut berasal dari Barat.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke tiga aliran atau lebih (sebaran Multinomial) dipelajari di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali superposisi Bab 7 Subbab D dengan Binomial Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang bersyarat masih bergantung pada faktor $e^{-\lambda}$ padahal semua suku eksponensial saling meniadakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sebaran klasik</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan miskonsepsi paling sering terjadi pada Bernoulli, Binomial, Poisson, dan Geometrik beserta prosedur pencegahannya.</p>
  <details>
  <summary><h3>A. Salah memilih antara Binomial dan Geometrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertanyaan jumlah sukses dari n tetap versus waktu tunggu hingga sukses pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dengan cepat apakah sebuah soal mengunci jumlah percobaan ($n$) atau mengunci jumlah sukses (1).</p>
  <h4>Poin bahasan</h4><p>Cek kata kunci: dalam $n$ kali percobaan (Binomial) versus sampai pertama kali sukses atau pada percobaan ke-$k$ baru sukses (Geometrik) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras variabel acak: $X$ = banyak sukses (tetap $n$) vs $T$ = nomor percobaan sukses pertama (tetap 1 sukses).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kesetaraan khusus: $P(T > n) = P(X = 0) = (1-p)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung peluang tepat 1 angka 6 muncul dalam 5 lemparan dadu adalah $\mathrm{Bin}(5, 1/6)$ bernilai $5(1/6)(5/6)^4 \approx 0,4019$. Sebaliknya peluang angka 6 pertama kali muncul tepat di lemparan ke-5 adalah $\mathrm{Geom}(1/6)$ bernilai $(5/6)^4(1/6) \approx 0,0804$. Latihan: jelaskan mengapa kedua jawaban berbeda faktor 5.</p>
  <h4>Batas Cakupan</h4><p>Kasus sukses ke-$r$ ($r \ge 2$, Binomial Negatif) dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Membandingkan Bab 4 dan Bab 9 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan peluang Geometrik dengan $\binom{5}{1}$ karena terbiasa dengan rumus Binomial.</p>
  </details>
  <details>
  <summary><h3>B. Salah satuan waktu atau luas pada parameter Poisson</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan klasik lupa menskalakan lambda saat selang pengamatan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu menyamakan satuan selang laju $\lambda$ dengan satuan waktu/luas yang ditanyakan pada soal.</p>
  <h4>Poin bahasan</h4><p>Aturan konversi proporsional $\lambda_{\text{baru}} = r \cdot t_{\text{baru}}$; bahaya mengabaikan satuan pada soal dua tahap (misal laju per menit lalu ditanya per jam) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju intensitas $r$ (kejadian per satuan dasar) versus parameter selang $\lambda$ (rata-rata kejadian pada selang target).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $X_1 \sim \mathrm{Pois}(r)$ per satuan waktu, maka dalam selang sepanjang $t$ berlaku $X_t \sim \mathrm{Pois}(rt)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika server mati rata-rata 0,5 kali per bulan, maka dalam 1 tahun ($t = 12$ bulan) parameternya $\lambda = 6$, bukan $0,5$. Peluang tahun tanpa mati adalah $e^{-6} \approx 0,00248$, bukan $e^{-0,5}$. Latihan: hitung $\lambda$ untuk 20 menit jika laju 12 kendaraan per jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila laju berubah terhadap waktu (misal jam sibuk vs tengah malam).</p>
  <h4>Keterkaitan</h4><p>Mempertegas asumsi dasar Bab 7 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan peluang $P(X_1 = 0)$ dengan 12 alih-alih memangkatkannya dengan 12 (yang setara mengganti $\lambda$ menjadi $12\lambda$).</p>
  </details>
  <details>
  <summary><h3>C. Tertukar konvensi dukungan Geometrik 0 dan 1</h3></summary>
  <p><strong>Catatan:</strong> Mencegah meleset 1 satuan pada PMF, CDF, dan nilai harapan Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu memeriksa apakah peubah mencacah jumlah percobaan total atau hanya jumlah kegagalan sebelum menulis rumus.</p>
  <h4>Poin bahasan</h4><p>Tabel pengingat dukungan ($\ge 1$ vs $\ge 0$), pangkat $q$ ($k-1$ vs $j$), dan mean ($1/p$ vs $(1-p)/p$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks percobaan $X$ (mulai 1) dan indeks kegagalan $Y = X - 1$ (mulai 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = P(Y = k - 1)$ dan $E[X] = E[Y] + 1$; hanya varian yang sama: $\mathrm{Var}(X) = \mathrm{Var}(Y) = (1-p)/p^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang lulus ujian $p = 0,4$, rata-rata banyak kali ikut ujian sampai lulus adalah $1/0,4 = 2,5$ kali, sedangkan rata-rata banyak kali gagal sebelum akhirnya lulus adalah $0,6/0,4 = 1,5$ kali. Latihan: tuliskan $P(\text{gagal 3 kali sebelum sukses})$ dalam kedua notasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk buku yang mendefinisikan ulang Geometrik untuk percobaan hingga $r > 1$ sukses.</p>
  <h4>Keterkaitan</h4><p>Menyambung peringatan notasi Bab 1 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung mean memakai $1/p$ namun menghitung $P(X = 0) = p$.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan pelanggaran independensi dan populasi terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kapan pengambilan tanpa pengembalian merusak kevalidan Binomial dan Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai batas praktis $n \le 0,05 N$ untuk memutuskan apakah pengambilan tanpa pengembalian masih aman dihampiri Binomial.</p>
  <h4>Poin bahasan</h4><p>Perbandingan varians Hipergeometrik vs Binomial lewat faktor koreksi $(N-n)/(N-1)$; efek penyusutan ruang sampel pada Geometrik tanpa pengembalian [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi populasi hingga (FPC) = $\frac{N-n}{N-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman 5 persen: jika $n \le 0,05 N$, maka $\mathrm{FPC} \ge 0,95$ sehingga hampiran Binomial cukup dekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengambil $n = 6$ komponen dari kotak kecil berisi $N = 12$ komponen tanpa pengembalian memberi FPC $= 6/11 \approx 0,545$, memangkas varian hampir separuh dari taksiran Binomial. Latihan: hitung FPC untuk $n = 5$ dari $N = 200$.</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap PMF Hipergeometrik dipelajari di Buku 07 dan Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menekankan ulang syarat I (Independen) dari BINS di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai $\mathrm{Var}(X) = np(1-p)$ saat menyampel separuh isi populasi kecil tanpa pengembalian.</p>
  </details>
  <details>
  <summary><h3>E. Salah menafsirkan komplemen dan ketaksamaan ketat</h3></summary>
  <p><strong>Catatan:</strong> Merapikan kesalahan selisih satu (off-by-one) pada soal peluang diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa selalu himpunan nilai bulat tepat di batas kiri dan kanan sebelum memakai aturan komplemen $1 - P(A^c)$.</p>
  <h4>Poin bahasan</h4><p>Daftar pasangan komplemen diskrit: $(X \ge k)^c = (X \le k-1)$, $(X > k)^c = (X \le k)$, $(X \lt k)^c = (X \ge k)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan off-by-one: meleset satu nilai bilangan bulat pada titik batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k$ bilangan bulat: $P(X \ge k) = 1 - P(X \le k-1)$ dan $P(X > k) = 1 - P(X \le k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang menerima paling sedikit 3 panggilan Poisson($\lambda$) adalah $1 - [p(0) + p(1) + p(2)]$, bukan $1 - [p(0) + p(1) + p(2) + p(3)]$. Latihan: tuliskan komplemen yang benar untuk kejadian paling banyak 4 sukses pada $\mathrm{Bin}(10, 0,3)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada peubah kontinu di mana $P(X = k) = 0$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 Subbab C dan D untuk konteks keempat sebaran.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komplemen dari $X \ge 3$ adalah $X \le 3$ karena kebiasaan peubah kontinu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Bernoulli dan binomial</h2></summary>
<p><strong>Catatan:</strong> Serangkaian latihan bertingkat untuk mengokohkan penguasaan pengodean indikator, momen, PMF, dan rekurensi Binomial.</p>
  <details>
  <summary><h3>A. Latihan pengodean indikator dan nilai harapan dasar</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan linearitas indikator pada soal yang tidak langsung berbentuk Binomial baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari mean jumlah kejadian indikator meskipun antar-indikator mungkin saling bergantung.</p>
  <h4>Poin bahasan</h4><p>Tiga skenario indikator: lemparan koin, kartu berpasangan, dan soal pilihan ganda; pemisahan jelas mana yang bebas (bisa pakai varian $npq$) dan mana yang bergantung [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi $X = I_1 + I_2 + \text{hingga } I_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = \sum_{i=1}^n P(A_i)$ berlaku selalu tanpa perlu independensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tas berisi 5 bola merah dan 5 bola biru; 4 bola ditarik tanpa pengembalian. Misalkan $I_i = 1$ jika bola ke-$i$ merah. Karena $P(I_i = 1) = 5/10 = 0,5$ untuk tiap $i$, maka $E[X] = 4(0,5) = 2$. Latihan: hitung harapan banyaknya kartu As yang keluar pada penarikan 5 kartu tanpa pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta perhitungan varian untuk kasus tanpa pengembalian di subbab ini.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali keterampilan Bab 2 Subbab C dan Bab 5 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menghitung seluruh PMF hanya demi menemukan nilai harapan.</p>
  </details>
  <details>
  <summary><h3>B. Latihan peluang tepat dan kumulatif Binomial</h3></summary>
  <p><strong>Catatan:</strong> Soal komputasi berurutan dari peluang satu titik hingga interval inklusif/eksklusif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang Binomial tepat, komplemen, dan interval dengan ketelitian minimal 4 desimal.</p>
  <h4>Poin bahasan</h4><p>Studi uji kualitas batch $n = 10$ dengan $p = 0,2$; perhitungan $p(0), p(1), p(2)$, peluang minimal 1 cacat, dan peluang antara 1 hingga 3 cacat [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batch uji $X \sim \mathrm{Bin}(10, 0,2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p(0) = (0,8)^{10} \approx 0,1074$; $p(1) = 10(0,2)(0,8)^9 \approx 0,2684$; $p(2) = 45(0,04)(0,8)^8 \approx 0,3020$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang setidaknya 1 cacat adalah $1 - 0,1074 = 0,8926$. Peluang paling banyak 2 cacat adalah $0,1074 + 0,2684 + 0,3020 = 0,6778$. Peluang lebih dari 2 cacat adalah $1 - 0,6778 = 0,3222$. Latihan: hitung $p(3)$ menggunakan rasio rekurensi dari $p(2)$.</p>
  <h4>Batas Cakupan</h4><p>Latihan difokuskan pada $n$ kecil-menengah agar mudah diperiksa manual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik Bab 6 Subbab A, B, dan C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $p(0), p(1), p(2)$ menjadi dua angka desimal saat menjumlahkannya sehingga galat menumpuk.</p>
  </details>
  <details>
  <summary><h3>C. Latihan desain sampel minimum dan aturan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Latihan terbalik: menentukan berapa banyak percobaan n agar peluang keberhasilan mencapai target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal penentuan $n_{\min}$ pada keandalan sistem paralel dan uji inspeksi acak.</p>
  <h4>Poin bahasan</h4><p>Sistem redundansi paralel ($n$ komponen, gagal hanya jika semua gagal); logaritma natural dan pembulatan ke atas [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan sistem paralel: $R(n) = 1 - q^n$ dengan $q = 1 - p$ peluang satu komponen gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$1 - q^n \ge R_{\text{target}} \implies n \ge \frac{\ln(1 - R_{\text{target}})}{\ln(q)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit daya cadangan memiliki peluang gagal $q = 0,15$. Berapa unit paralel minimum agar keandalan sistem mencapai $0,999$? Hitung $\ln(0,001)/\ln(0,15) \approx (-6,9078)/(-1,8971) \approx 3,64$, sehingga dibutuhkan $n = 4$ unit paralel. Latihan: hitung ulang jika peluang gagal tiap unit $q = 0,25$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh unit cadangan memiliki kegagalan saling bebas tanpa kegagalan sebab bersama (common-cause failure).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai peluang berhasil $p$ sebagai basis logaritma alih-alih peluang gagal $q = 1 - p$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan analisis parameter dan pencocokan momen Binomial</h3></summary>
  <p><strong>Catatan:</strong> Memulihkan nilai n dan p apabila hanya mean dan varian yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan sistem dua persamaan $np = \mu$ dan $np(1-p) = \sigma^2$ untuk menemukan parameter Binomial.</p>
  <h4>Poin bahasan</h4><p>Pembagian $\sigma^2/\mu = 1 - p$; substitusi balik ke $n = \mu/p$; pemeriksaan kelayakan bahwa $n$ harus bilangan bulat positif dan $p \in [0,1]$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi momen: $(\mu, \sigma^2) \mapsto (n, p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p = 1 - \frac{\sigma^2}{\mu}$, $n = \frac{\mu}{p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui suatu peubah Binomial memiliki $E[X] = 6$ dan $\mathrm{Var}(X) = 3,6$. Maka $1 - p = 3,6/6 = 0,6 \implies p = 0,4$ dan $n = 6/0,4 = 15$. Latihan: apakah mungkin sebuah peubah Binomial memiliki $E[X] = 5$ dan $\mathrm{Var}(X) = 6$? Jelaskan.</p>
  <h4>Batas Cakupan</h4><p>Pada data sampel nyata, hasil $\hat{n}$ sering tidak bulat dan harus dibulatkan hati-hati.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan indeks dispersi dari Bab 5 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa syarat $\sigma^2 \lt \mu$ wajib dipenuhi agar solusi $p \in (0,1)$ ada.</p>
  </details>
  <details>
  <summary><h3>E. Latihan transformasi linear dan penjumlahan dua Binomial</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan mean, varian, dan sebaran dari fungsi linear maupun jumlah peubah Binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung momen $Y = aX + b$ serta mengenali kapan jumlah $X_1 + X_2$ tetap bersebaran Binomial.</p>
  <h4>Poin bahasan</h4><p>Transformasi skor ujian $Y = 4X - 10$; penjumlahan $X_1 \sim \mathrm{Bin}(n_1, p)$ dan $X_2 \sim \mathrm{Bin}(n_2, p)$ bebas [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skala dan geseran peubah acak: $E[aX+b] = aE[X]+b$, $\mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X \sim \mathrm{Bin}(n,p)$: $E[aX+b] = anp + b$ dan $\mathrm{Var}(aX+b) = a^2 np(1-p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ujian berisi 25 soal benar-salah yang ditebak acak ($X \sim \mathrm{Bin}(25, 0,5)$). Bila skor adalah $Y = 4X - 2(25 - X) = 6X - 50$, maka $E[Y] = 6(12,5) - 50 = 25$ dan $\mathrm{SD}(Y) = 6\sqrt{25(0,25)} = 6(2,5) = 15$. Latihan: hitung $E[Y]$ dan $\mathrm{SD}(Y)$ jika tiap jawaban benar bernilai +4 dan salah bernilai -1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi hasil kali atau kuadrat peubah Binomial.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab D dan Bab 5 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan konstanta 50 dari varians atau tidak menguadratkan faktor skala 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Poisson dan geometrik</h2></summary>
<p><strong>Catatan:</strong> Latihan praktis perhitungan laju berskala, superposisi Poisson, waktu tunggu Geometrik, dan sifat tanpa ingatan.</p>
  <details>
  <summary><h3>A. Latihan konversi skala laju Poisson lintas selang</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketelitian adaptasi lambda terhadap perubahan durasi waktu atau ukuran area.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang Poisson secara benar pada selang yang berbeda dari selang laju yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Laju per jam ke per 10 menit; laju per meter persegi ke per $5\times 5$ meter persegi; kombinasi kejadian pada dua selang tak bertumpang tindih [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju dasar $r$ dan faktor pengali ukuran selang $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lambda = rt$, lalu $P(X_t = k) = e^{-rt}(rt)^k/k!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cacat permukaan muncul dengan laju rata-rata 0,4 per $m^2$. Pada pelat logam berukuran $2,5 \times 2$ m ($5\,m^2$), parameternya $\lambda = 0,4(5) = 2$. Peluang pelat bersih tanpa cacat adalah $e^{-2} \approx 0,1353$. Latihan: hitung peluang tepat 1 cacat pada pelat seluas $10\,m^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup daerah bersyarat dengan laju bervariasi secara spasial.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali Bab 7 Subbab A dan Bab 12 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan luas dengan panjang sisi $2,5$ saja alih-alih luas total $5\,m^2$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan superposisi dan kondisioning dua Poisson bebas</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggabungan dua sumber kejadian independen dan pencarian peluang asal sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang total dari dua sumber Poisson bebas serta peluang bersyarat asal kejadian.</p>
  <h4>Poin bahasan</h4><p>Jumlah $X + Y \sim \mathrm{Pois}(\lambda_1 + \lambda_2)$; sebaran bersyarat $X \mid (X+Y=n) \sim \mathrm{Bin}(n, \lambda_1/(\lambda_1+\lambda_2))$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Total kejadian $N = X + Y$ dan proporsi laju $p = \lambda_1/(\lambda_1+\lambda_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X + Y = 0) = e^{-(\lambda_1+\lambda_2)}$; $P(X = k \mid N = n) = \binom{n}{k} p^k (1-p)^{n-k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Surel kerja datang dengan laju 6/jam dan surel pribadi 2/jam secara bebas. Peluang total tepat 5 surel dalam sejam adalah $e^{-8} 8^5/120 \approx 0,0916$. Bila diketahui tepat 5 surel datang dalam sejam, peluang semuanya surel kerja adalah $(6/8)^5 = (0,75)^5 \approx 0,2373$. Latihan: hitung peluang tepat 3 surel kerja given 5 total surel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aliran dengan ketergantungan seperti surel balasan berantai.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7 Subbab D dan Bab 11 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Membagi peluang dengan $e^{-6}$ saat menghitung peluang bersyarat $X \mid (X+Y=5)$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan waktu tunggu Geometrik pada dua konvensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih fleksibilitas berpindah antara pertanyaan percobaan ke-k dan gagal sebanyak j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang, mean, dan simpangan baku pada soal Geometrik dengan konvensi jelas.</p>
  <h4>Poin bahasan</h4><p>Soal pemindaian kode batang ($p = 0,8$), uji penetrasi keamanan ($p = 0,15$), dan lemparan dadu ganda [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X$ nomor percobaan sukses pertama; $Y = X - 1$ banyaknya percobaan gagal sebelum sukses.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = q^{k-1}p$ dan $P(Y = j) = q^j p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin pemindai berhasil membaca kode pada sekali lewat dengan peluang $p = 0,8$. Peluang pemindai baru berhasil di percobaan ke-3 adalah $(0,2)^2(0,8) = 0,032$. Peluang gagal tepat 2 kali sebelum berhasil juga bernilai sama persis $0,032$. Latihan: hitung rata-rata dan simpangan baku banyaknya pemindaian gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup batas maksimum percobaan (Geometrik terpotong).</p>
  <h4>Keterkaitan</h4><p>Mengokohkan keterampilan Bab 9 Subbab A hingga D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur definisi $X$ dan $Y$ dalam satu jawaban sehingga mean meleset 1.</p>
  </details>
  <details>
  <summary><h3>D. Latihan penerapan sifat tanpa ingatan dan peluang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian cepat soal waktu tunggu bersyarat setelah serangkaian kegagalan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan peluang bersyarat $P(X > m + k \mid X > m)$ dan harapan bersyarat $E[X \mid X > m]$.</p>
  <h4>Poin bahasan</h4><p>Pengujian ulang bernomor; penghitungan sisa waktu tunggu setelah $m$ kegagalan; kontras terhadap kejadian tak bebas [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah sisa tunggu $R = X - m$ bersyarat $X > m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = m + k \mid X > m) = P(X = k) = q^{k-1}p$; $E[X \mid X > m] = m + 1/p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim mencari berkas dengan peluang ketemu $p = 0,2$ tiap menit secara bebas. Bila 6 menit sudah berlalu tanpa hasil, peluang berkas baru ditemukan tepat pada menit ke-9 adalah $P(X = 9 \mid X > 6) = P(X = 3) = (0,8)^2(0,2) = 0,128$. Latihan: hitung total rata-rata waktu pencarian bersyarat 6 menit gagal awal.</p>
  <h4>Batas Cakupan</h4><p>Pada pencarian nyata di ruang fisik terbatas tanpa mengulang tempat lama, sifat tanpa ingatan tidak berlaku.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 10 Subbab A dan C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(X = 9 \mid X > 6)$ sebagai $P(X = 9) = (0,8)^8(0,2)$ tanpa membagi dengan $P(X > 6)$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan komparasi cepat hampiran Poisson vs Binomial eksak</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan bersebelahan dan keputusan kapan hampiran dapat diterima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat relatif antara Binomial eksak dan Poisson hampiran pada beberapa kombinasi $(n, p)$.</p>
  <h4>Poin bahasan</h4><p>Kasus A ($n=100, p=0,01$); Kasus B ($n=10, p=0,1$); evaluasi pada $k=0$ dan $k=1$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif $= \frac{|p_{\mathrm{Pois}} - p_{\mathrm{Bin}}|}{p_{\mathrm{Bin}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k=0$: $\lambda = np = 1$, $p_{\mathrm{Pois}}(0) = e^{-1} \approx 0,3679$.</p>
  <h4>Contoh &amp; latihan</h4><p>Di Kasus A ($n=100, p=0,01$): $p_{\mathrm{Bin}}(0) = (0,99)^{100} \approx 0,3660$, galat relatif hanya $0,51$ persen. Di Kasus B ($n=10, p=0,1$): $p_{\mathrm{Bin}}(0) = (0,9)^{10} \approx 0,3487$, galat relatif naik menjadi $5,51$ persen. Latihan: ulangi perbandingan pada $k = 1$ untuk kedua kasus.</p>
  <h4>Batas Cakupan</h4><p>Hanya menilai ketepatan numerik titik demi titik, bukan jarak variasi total penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis Bab 11 Subbab A sampai C.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $\lambda = 1$ yang sama otomatis menjamin galat yang sama tanpa melihat ukuran $n$ dan $p$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita cacat produk per hari</h2></summary>
<p><strong>Catatan:</strong> Memodelkan sistem kendali mutu harian dari hulu ke hilir menggunakan kombinasi Bernoulli, Binomial, Poisson, dan Geometrik secara terpadu.</p>
  <details>
  <summary><h3>A. Memetakan pertanyaan mutu ke empat sebaran klasik</h3></summary>
  <p><strong>Catatan:</strong> Membaca satu skenario pabrik dan memilah empat jenis pertanyaan berbeda ke model yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model yang akurat bagi masing-masing sub-pertanyaan dalam satu skenario inspeksi harian.</p>
  <h4>Poin bahasan</h4><p>Status 1 unit (Bernoulli); cacah unit cacat dari batch $n$ (Binomial); cacah goresan mikro per hari (Poisson); jumlah unit diperiksa sampai cacat pertama ditemukan (Geometrik) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel cacat tingkat unit ($I$), batch ($B$), aliran harian ($C$), dan jarak inspeksi ($T$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan: $I \sim \mathrm{Bern}(p)$, $B \sim \mathrm{Bin}(n,p)$, $C \sim \mathrm{Pois}(\lambda)$, $T \sim \mathrm{Geom}_1(p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu lini mengemas 200 botol/hari dengan peluang segel rusak $p = 0,02$. Pertanyaan apakah botol ke-1 rusak adalah $\mathrm{Bern}(0,02)$; banyak botol rusak sehari adalah $\mathrm{Bin}(200, 0,02)$ (atau hampiran $\mathrm{Pois}(4)$); banyak botol diperiksa hingga rusak pertama adalah $\mathrm{Geom}_1(0,02)$. Latihan: tentukan model untuk total goresan pada seluruh 200 botol jika rata-rata 0,03 goresan per botol.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan korelasi cacat berurutan akibat mesin aus bertahap.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keempat sebaran klasik dalam satu studi produksi.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu model tunggal (misal Poisson) untuk menjawab semua pertanyaan termasuk waktu tunggu unit pertama.</p>
  </details>
  <details>
  <summary><h3>B. Peluang melewati ambang cacat harian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung risiko hari buruk ketika cacah cacat melampaui batas toleransi kualitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang $P(X > k_0)$ memakai hampiran Poisson dan membandingkannya dengan nilai Binomial.</p>
  <h4>Poin bahasan</h4><p>Batas toleransi $k_0 = 6$ untuk $\lambda = 4$; evaluasi jumlah kumulatif $F(6)$; interpretasi risiko bulanan (dalam 25 hari kerja) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hari peringatan mutu: hari ketika cacat $X > 6$ (minimal 7 cacat).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X \ge 7) = 1 - \sum_{k=0}^6 e^{-4}\frac{4^k}{k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\lambda = 4$: $e^{-4} \approx 0,01832$. Nilai kumulatif $p(0)=0,0183, p(1)=0,0733, p(2)=0,1465, p(3)=0,1954, p(4)=0,1954, p(5)=0,1563, p(6)=0,1042$; jumlah $F(6) \approx 0,8893$, sehingga $P(X \ge 7) \approx 0,1107$. Dalam 25 hari kerja, harapan hari peringatan adalah $25(0,1107) \approx 2,77$ hari. Latihan: hitung $P(X \ge 8)$.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan jumlah cacat antar-hari saling independen.</p>
  <h4>Keterkaitan</h4><p>Menggunakan rekurensi Poisson Bab 7 dan konsep harapan indikator Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hari dengan 7 cacat aman hanya karena rata-ratanya 4 (padahal terjadi sekitar 11 persen hari).</p>
  </details>
  <details>
  <summary><h3>C. Distribusi banyak hari peringatan dalam sebulan</h3></summary>
  <p><strong>Catatan:</strong> Model bertingkat sederhana: setiap hari adalah percobaan Bernoulli apakah melewati ambang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model Binomial tingkat kedua dari hasil ambang Poisson tingkat pertama.</p>
  <h4>Poin bahasan</h4><p>Definisikan indikator $J_d = \mathbf{1}_{\{X_d \ge 7\}}$ dengan $p_H = 0,1107$; total hari peringatan sebulan $M \sim \mathrm{Bin}(25, 0,1107)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator pelanggaran ambang harian $J_d$ dan jumlah pelanggaran bulanan $M$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[M] = 25 p_H$, $\mathrm{Var}(M) = 25 p_H (1 - p_H)$, dan $P(M = 0) = (1 - p_H)^{25}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $p_H = 0,1107$, peluang sebulan penuh (25 hari) tanpa satu pun hari peringatan hanyalah $(0,8893)^{25} \approx 0,0531$ (5,3 persen). Sebaliknya peluang terjadi tepat 3 hari peringatan adalah $\binom{25}{3}(0,1107)^3(0,8893)^{22} \approx 0,2356$. Latihan: hitung peluang minimal 1 hari peringatan dalam satu minggu kerja (5 hari).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila ambang mutu tidak diubah dan kondisi mesin stabil selama 25 hari.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan komposisi alami antara Poisson (harian) dan Binomial (bulanan).</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata total cacat bulanan $25 \times 4 = 100$ lalu memakainya untuk menjawab banyaknya hari peringatan.</p>
  </details>
  <details>
  <summary><h3>D. Waktu tunggu sampai inspektur menemukan cacat pertama</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Geometrik pada inspeksi berurutan di jalur konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung distribusi, median, dan harapan nomor botol pertama yang ditemukan rusak.</p>
  <h4>Poin bahasan</h4><p>Dengan $p = 0,02$, waktu tunggu $T \sim \mathrm{Geom}_1(0,02)$; $E[T] = 50$ botol; median $m = \lceil \ln(0,5)/\ln(0,98) \rceil$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$T$ nomor urut botol pertama yang gagal uji segel.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(T > 100) = (0,98)^{100} \approx 0,1326$; median $= \lceil (-0,6931)/(-0,0202) \rceil = 35$.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun rata-rata baru bertemu cacat di botol ke-50, separuh waktu inspektur sudah menemukan cacat pada botol ke-35 atau sebelumnya. Dan peluang inspektur sudah memeriksa 100 botol beruntun tanpa satu pun cacat adalah $13,26$ persen. Latihan: hitung peluang menemukan cacat pertama antara botol ke-40 hingga ke-60.</p>
  <h4>Batas Cakupan</h4><p>Bila inspeksi hanya memeriksa satu shift tetap 200 botol, ada peluang $(0,98)^{200} \approx 0,0176$ cacat tidak muncul sama sekali.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung Bab 9 dan Bab 10 ke lantai produksi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mesin sudah bebas cacat hanya karena 50 botol pertama lolos semua (masih berpeluang $0,98^{50} \approx 36,4$ persen meski $p = 0,02$).</p>
  </details>
  <details>
  <summary><h3>E. Dampak penurunan laju cacat terhadap biaya mutu</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi nilai ekonomis investasi perbaikan proses dari $p = 0,02$ menjadi $p = 0,01$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ekspektasi biaya cacat harian dan peluang hari peringatan sebelum dan sesudah perbaikan proses.</p>
  <h4>Poin bahasan</h4><p>Laju $\lambda$ turun dari 4 ke 2 cacat/hari; $P(X \ge 7)$ turun drastis dari $0,1107$ menjadi $0,0045$ (turun 24 kali lipat!); perhitungan penghematan biaya harian [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas ekor: perubahan besar pada peluang kejadian ekstrem akibat perubahan kecil pada laju rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\lambda = 2$: $P(X \ge 7) = 1 - e^{-2}\sum_{k=0}^6 2^k/k! \approx 0,00453$.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas laju cacat setengahnya menurunkan biaya cacat rata-rata 50 persen, tetapi memangkas risiko hari buruk ($X \ge 7$) lebih dari 95 persen (dari 11,1 persen menjadi 0,45 persen)! Latihan: hitung berapa hari peringatan diharapkan dalam 250 hari kerja setahun sebelum dan sesudah perbaikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya modal investasi mesin maupun depresiasi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus harian sebelum beralih ke teori peluang langka pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan memangkas rata-rata cacat sebesar 50 persen juga hanya memangkas peluang melewati ambang ekstrem sebesar 50 persen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang langka</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan pendekatan eksponensial dan Poisson untuk menaksir peluang kejadian sangat jarang seperti 1 dari 1.000 atau 1 dari 1.000.000.</p>
  <details>
  <summary><h3>A. Hampiran 1 - e^(-np) untuk peluang minimal satu sukses</h3></summary>
  <p><strong>Catatan:</strong> Menaksir peluang munculnya minimal satu kejadian langka dari n percobaan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang minimal satu kejadian langka menggunakan $1 - e^{-np}$ dan menentukan kapan ia bisa disederhanakan lagi menjadi $np$.</p>
  <h4>Poin bahasan</h4><p>Bila $p$ sangat kecil, $(1-p)^n \approx e^{-np}$; bila $np$ juga kecil ($np \lt 0,1$), $1 - e^{-np} \approx np$; aturan batas atas $1 - (1-p)^n \le np$ (union bound) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketaksamaan Boole (union bound): $P(\bigcup_{i=1}^n A_i) \le \sum_{i=1}^n P(A_i) = np$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$1 - (1-p)^n \approx 1 - e^{-np}$, dan untuk $np \ll 1$ berlaku $1 - e^{-np} \approx np - \frac{(np)^2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang gagal satu komponen per jam adalah $p = 0,0002$ dan sistem memiliki $n = 1000$ komponen bebas, maka $np = 0,2$, sehingga hampiran Poisson memberi $1 - e^{-0,2} \approx 0,1813$ (sangat dekat dengan eksak $1 - 0,9998^{1000} \approx 0,1813$). Latihan: bandingkan dengan batas union bound $np = 0,2000$.</p>
  <h4>Batas Cakupan</h4><p>Aturan $1 - e^{-np}$ menjadi tidak akurat ketika $p$ cukup besar (misal $p > 0,1$).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 Subbab E dan Bab 11 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $n$ dengan $p$ lalu menyimpulkan peluang pasti 1 ketika $np = 1$ (sebenarnya hanya $1 - e^{-1} \approx 0,6321$).</p>
  </details>
  <details>
  <summary><h3>B. Aturan tiga (Rule of Three) saat nol kejadian teramati</h3></summary>
  <p><strong>Catatan:</strong> Menaksir batas atas konservatif untuk peluang kejadian langka ketika tidak ada satu pun sukses dalam n pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan $p_{\text{atas}} \approx 3/n$ untuk menjelaskan arti statistik dari nol temuan dalam sampel besar.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian $e^{-np} = 0,05 \implies np = -\ln(0,05) \approx 2,9957 \approx 3$; makna praktis dalam keamanan obat dan uji keandalan awal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas atas 95 persen kasar ketika $X = 0$ teramati pada $n$ percobaan independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p \le \frac{-\ln(0,05)}{n} \approx \frac{3}{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu vaksin diuji pada $n = 3000$ relawan dan ditemukan 0 efek samping berat, tidak berarti peluangnya tepat nol; aturan tiga memberi batas atas 95 persen sekitar $3/3000 = 0,001$ (1 per 1000). Latihan: hitung batas atas kasar jika $n = 600$ unit lolos tanpa cacat.</p>
  <h4>Batas Cakupan</h4><p>Bila terdapat $k \ge 1$ kejadian, aturan tiga tidak berlaku dan perlu tabel eksak Clopper-Pearson atau Poisson.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung Bab 7 dan Bab 16 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan peluang efek samping sama dengan nol mutlak hanya karena 0 kejadian muncul di sampel.</p>
  </details>
  <details>
  <summary><h3>C. Aturan n = 1/p dan peluang tepat 63,2 persen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena klasik bila Anda mencoba n = 1/p kali pada peluang 1/n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa saat $n$ percobaan dilakukan dengan peluang sukses $p = 1/n$, peluang minimal satu sukses mendekati $1 - 1/e \approx 0,6321$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $(1 - 1/n)^n \to e^{-1} \approx 0,3679$; komplemen $1 - e^{-1} \approx 0,6321$; aplikasi pada tiket undian dan tabrakan hash [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta batas Euler terbalik $e^{-1} \approx 0,36788$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lim_{n \to \infty} \left[1 - \left(1 - \frac{1}{n}\right)^n\right] = 1 - \frac{1}{e} \approx 0,6321$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seseorang membeli 1000 tiket lotre yang masing-masing berpeluang menang $1/1000$ secara independen, ia tidak dijamin menang; peluang menang minimal sekali hanyalah sekitar $63,2$ persen, sementara peluang kalah semua tetap $36,8$ persen. Latihan: berapa kali lipat dari $1/p$ percobaan diperlukan agar peluang minimal satu sukses mencapai $95$ persen?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk percobaan independen (tanpa pengembalian dengan lotre satu pemenang berbeda).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mean Geometrik $E[T] = 1/p$ (Bab 9) dengan nilai $P(T \le 1/p) \approx 0,6321$.</p>
  <h4>Kesalahan umum</h4><p>Mengira mencoba sebanyak $1/p$ kali pasti memberi peluang menang 100 persen (atau 50 persen).</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan sampel besar untuk kejadian sangat jarang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa akurasi hampiran tidak hanya butuh n besar tetapi juga pemantauan galat di ekor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perbedaan antara peluang satu kejadian langka vs peluang kejadian langka berulang kali ($X \ge 2$).</p>
  <h4>Poin bahasan</h4><p>Perbandingan $P(X = 1) \approx \lambda e^{-\lambda}$ dan $P(X \ge 2) \approx \lambda^2/2$ saat $\lambda \ll 1$; efek korelasi yang bisa membuat $P(X \ge 2)$ jauh lebih besar dari $\lambda^2/2$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kejadian berganda (coincidence) pada laju sangat kecil $\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\lambda \ll 1$: $P(X = 0) \approx 1 - \lambda$, $P(X = 1) \approx \lambda$, $P(X \ge 2) \approx \frac{\lambda^2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju kegagalan satu server per minggu adalah $\lambda = 0,02$, maka peluang tepat 2 kali gagal dalam seminggu di bawah asumsi independen hanya $(0,02)^2/2 = 0,0002$. Jika kenyataannya terjadi 2 kali berturut-turut, patut dicurigai adanya penyebab bersama. Latihan: hitung $P(X \ge 2)$ eksak Poisson untuk $\lambda = 0,02$ dan bandingkan dengan $\lambda^2/2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori nilai ekstrem (extreme value theory) untuk variabel kontinu.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali kehati-hatian independensi dari Bab 1 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan peluang dua kegagalan tanpa memeriksa apakah keduanya disebabkan gangguan listrik yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Masalah periode ulang (return period) diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan peluang kejadian ekstrem tahunan p menjadi periode ulang T = 1/p tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang terjadinya bencana banjir atau kegagalan besar minimal sekali dalam rentang $L$ tahun untuk periode ulang $T = 1/p$.</p>
  <h4>Poin bahasan</h4><p>Definisi periode ulang $T = 1/p$ sebagai rata-rata Geometrik; peluang terjadi dalam $L$ tahun: $1 - (1 - 1/T)^L$; salah kaprah banjir 100-tahunan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Periode ulang (return period) $T = E[W] = 1/p$ dengan $W \sim \mathrm{Geom}_1(p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{minimal 1 kejadian dalam } L \text{ tahun}) = 1 - \left(1 - \frac{1}{T}\right)^L \approx 1 - e^{-L/T}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk banjir 100-tahunan ($p = 0,01$, $T = 100$), peluang terjadi minimal satu kali selama masa guna bangunan $L = 30$ tahun adalah $1 - (0,99)^{30} \approx 0,2603$ (lebih dari 26 persen!), dan dalam 100 tahun adalah $63,4$ persen. Latihan: hitung peluang banjir 50-tahunan terjadi minimal sekali dalam 20 tahun.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan iklim stasioner (peluang $p$ tidak berubah dari tahun ke tahun).</p>
  <h4>Keterkaitan</h4><p>Menyatukan Geometrik (Bab 9), sifat tanpa ingatan (Bab 10), dan aturan peluang langka (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira setelah banjir 100-tahunan terjadi tahun ini, kota aman selama 99 tahun berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel perbandingan empat sebaran</h2></summary>
<p><strong>Catatan:</strong> Lembar rujukan terpadu yang menyandingkan parameter, dukungan, PMF, mean, varian, MGF, indeks dispersi, dan ciri cerita untuk Bernoulli, Binomial, Poisson, dan Geometrik.</p>
  <details>
  <summary><h3>A. Perbandingan dukungan, parameter, dan rumus PMF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan struktur dasar dan syarat parameter keempat keluarga klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat dan memeriksa dengan tepat ruang parameter, dukungan, dan bentuk PMF setiap keluarga tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Bernoulli($p$): $p \in [0,1]$, $\{0,1\}$; Binomial($n,p$): $n \in \mathbb{N}, p \in [0,1]$, $\{0, \text{hingga } n\}$; Poisson($\lambda$): $\lambda > 0$, $\{0,1,2,\text{dst.}\}$; Geometrik($p$): $p \in (0,1]$, $\{1,2,3,\text{dst.}\}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan struktur definisi formal empat sebaran klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>PMF: Bern $p^k q^{1-k}$; Bin $\binom{n}{k}p^k q^{n-k}$; Pois $e^{-\lambda}\lambda^k/k!$; Geom$_1$ $q^{k-1}p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji cepat mengenali rumus: jika Anda melihat $\binom{12}{k}(0,3)^k(0,7)^{12-k}$, itu pasti Binomial; jika melihat $e^{-3}3^k/k!$, itu Poisson; jika melihat $(0,7)^{k-1}(0,3)$, itu Geometrik. Latihan: tuliskan domain parameter sah untuk masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Geometrik pada tabel ini memakai Konvensi 1; konversi ke Konvensi 0 selalu menggeser dukungan turun 1.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2, Bab 4, Bab 7, dan Bab 9 dalam satu tampilan perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Menulis dukungan Poisson mulai dari $k = 1$ atau menulis dukungan Geometrik Konvensi 1 mulai dari $k = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan mean, varian, dan indeks dispersi</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan momen pertama, momen kedua pusat, dan rasio varian terhadap mean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pola $D = \mathrm{Var}(X)/E[X]$ untuk membedakan secara cepat keempat sebaran klasik.</p>
  <h4>Poin bahasan</h4><p>Bernoulli: $\mu=p, \sigma^2=pq, D=q$; Binomial: $\mu=np, \sigma^2=npq, D=q$; Poisson: $\mu=\lambda, \sigma^2=\lambda, D=1$; Geometrik$_1$: $\mu=1/p, \sigma^2=q/p^2, D=q/p$ [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dispersi $D = \sigma^2/\mu$ sebagai sidik jari numerik sebaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan dispersi: $D_{\mathrm{Bin}} = 1-p \lt 1 = D_{\mathrm{Pois}}$; sedangkan $D_{\mathrm{Geom}} = (1-p)/p > 1$ bila $p \lt 0,5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah data sampel cacah memiliki mean $10$ dan varian $9,8$ ($D = 0,98$): cocok Poisson(10) atau Binomial dengan $p$ sangat kecil. Data lain memiliki mean $10$ dan varian $90$ ($D = 9$): sangat mengarah ke Geometrik($0,1$) atau campuran heterogen. Latihan: cari nilai $p$ agar $D_{\mathrm{Geom}} = D_{\mathrm{Pois}} = 1$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dispersi bukan uji formal dan tidak menggantikan inspeksi bentuk histogram atau mekanisme pengumpulan data.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3, Bab 5, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira Geometrik selalu memiliki $D > 1$ padahal saat $p > 0,5$, $D = (1-p)/p \lt 1$.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan PGF, MGF, dan sifat aditif</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fungsi pembangkit serta perilaku penjumlahan dua peubah acak bebas dari keluarga sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dengan tepat kapan jumlah dua peubah bebas tetap berada dalam keluarga yang sama.</p>
  <h4>Poin bahasan</h4><p>PGF dan MGF keempat sebaran; penutupan: jumlah $n$ Bern($p$) = Bin($n,p$); jumlah Bin($n,p$) + Bin($m,p$) = Bin($n+m,p$); jumlah Pois($\lambda_1$) + Pois($\lambda_2$) = Pois($\lambda_1+\lambda_2$); jumlah Geom($p$) bukan Geom melainkan Binomial Negatif [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas keluarga terhadap penjumlahan peubah acak bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>MGF: Bern $(q+pe^t)$; Bin $(q+pe^t)^n$; Pois $e^{\lambda(e^t-1)}$; Geom$_1$ $\frac{pe^t}{1-qe^t}$ ($t \lt -\ln q$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X_1, X_2$ bebas bersebaran $\mathrm{Geom}_1(0,3)$, maka $X_1 + X_2$ tidak bersebaran $\mathrm{Geom}_1(0,3)$ maupun $\mathrm{Geom}_1(0,6)$, melainkan Binomial Negatif dengan $r=2, p=0,3$. Latihan: buktikan pernyataan tersebut dengan mengalikan $M_{X_1}(t) M_{X_2}(t)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci Binomial Negatif dilakukan pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh hasil MGF dan membuka jalur ke Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah dua peubah Geometrik dengan satu peubah Geometrik berparameter $2p$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kemencengan, modus, dan perilaku limit</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan ciri visual grafik PMF serta hubungan konvergensi antar-keluarga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan bentuk visual PMF keempat sebaran langsung dari nilai parameternya.</p>
  <h4>Poin bahasan</h4><p>Bernoulli (dua batang); Binomial (modus $\lfloor(n+1)p\rfloor$, mendekati simetris saat $np$ dan $nq$ besar); Poisson (modus $\lfloor\lambda\rfloor$, mendekati simetris saat $\lambda$ besar); Geometrik (selalu menurun tajam, modus selalu 1) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri kualitatif bentuk distribusi berdasarkan lokasi modus dan arah kemencengan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kemencengan $\gamma_1$: Bin $\frac{1-2p}{\sqrt{npq}}$; Pois $\frac{1}{\sqrt{\lambda}}$; Geom $\frac{2-p}{\sqrt{1-p}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $p = 0,05$, kemencengan Geometrik adalah $1,95/\sqrt{0,95} \approx 2,00$ (tidak pernah simetris berapa pun $p$ kecil). Sebaliknya kemencengan Poisson $\lambda = 100$ turun ke $0,10$ (hampir simetris). Latihan: hitung kemencengan $\mathrm{Bin}(100, 0,5)$ dan $\mathrm{Bin}(100, 0,1)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian konvergensi ke sebaran normal berada pada rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3, Bab 4, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua sebaran diskrit menjadi berbentuk lonceng simetris bila parameternya diperbesar.</p>
  </details>
  <details>
  <summary><h3>E. Panduan cepat memilih sebaran dari kata kunci cerita</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel saring empat langkah untuk mengidentifikasi model paling tepat pada soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan empat pertanyaan saring secara berurutan guna memilih Bernoulli, Binomial, Poisson, atau Geometrik.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan 1: apakah hanya 1 uji biner? Pertanyaan 2: apakah mencacah jumlah sukses dari $n$ uji tetap? Pertanyaan 3: apakah menunggu sukses pertama? Pertanyaan 4: apakah mencacah kejadian dalam rentang waktu/ruang kontinu? [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pemilihan berbasis mekanisme pembangkit data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur: (1 uji) $\to$ Bern; ($n$ tetap, sukses bebas) $\to$ Bin; (berhenti di sukses 1) $\to$ Geom; (laju per satuan selang) $\to$ Pois.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: sebuah gerai mencatat rata-rata 12 pelanggan masuk per jam; berapa peluang paling banyak 8 pelanggan masuk dalam 30 menit? Kata kunci laju per satuan waktu tanpa $n$ tetap langsung mengarah ke $\mathrm{Pois}(6)$. Latihan: petakan 3 soal berbeda dari bab latihan Anda menggunakan empat pertanyaan saring ini.</p>
  <h4>Batas Cakupan</h4><p>Jika data berasal dari pengambilan tanpa pengembalian dari populasi kecil atau menunggu sukses ke-$r \ge 2$, diperlukan model luar Buku 10 (Hipergeometrik / Binomial Negatif).</p>
  <h4>Keterkaitan</h4><p>Menjadi instrumen kerja langsung bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Terburu-buru memilih Poisson hanya karena kata rata-rata muncul di dalam soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus panggilan layanan per jam</h2></summary>
<p><strong>Catatan:</strong> Studi kasus menyeluruh pusat layanan pelanggan yang menggabungkan pemodelan Poisson, Binomial, Geometrik, evaluasi kecocokan data, dan kapasitas antrean awal.</p>
  <details>
  <summary><h3>A. Eksplorasi data empiris panggilan masuk per jam</h3></summary>
  <p><strong>Catatan:</strong> Meringkas data 120 jam kerja pusat layanan dan menghitung mean, varian, serta indeks dispersi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung statistik ringkasan sampel dari tabel frekuensi panggilan per jam untuk menilai kelayakan awal model Poisson.</p>
  <h4>Poin bahasan</h4><p>Frekuensi $n = 120$ jam pada kategori 0 sampai 8 panggilan; perhitungan $\bar{x}$, $s^2$, dan $\hat{D} = s^2/\bar{x}$; pemeriksaan tren jam sibuk [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$n_k$ banyaknya jam yang menerima tepat $k$ panggilan; $\hat{D} = s^2/\bar{x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\bar{x} = \frac{1}{120}\sum k n_k$, $s^2 = \frac{1}{119}\sum n_k(k - \bar{x})^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan data $n = 120$ jam memberi: $n_0=6, n_1=18, n_2=27, n_3=27, n_4=20, n_5=12, n_6=6, n_7=3, n_8=1$. Total panggilan $= 18+54+81+80+60+36+21+8 = 358$, sehingga $\bar{x} \approx 2,983$. Jumlah $k^2 n_k = 18+108+243+320+300+216+147+64 = 1416$, sehingga $s^2 = (1416 - 120(2,9833)^2)/119 \approx 348,0/119 \approx 2,924$ dan $\hat{D} \approx 0,980$ (sangat dekat 1!). Latihan: cek apakah $\hat{D}$ mendukung Poisson dibanding Geometrik.</p>
  <h4>Batas Cakupan</h4><p>Data merupakan studi ilustratif yang menggabungkan jam normal homogen; pemisahan jam puncak memerlukan model non-homogen di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menjalankan langsung diagnostik dispersi Bab 8 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data jam 03.00 dini hari dan jam 10.00 pagi ke dalam satu laju $\lambda$ tunggal tanpa mengecek overdispersi yang timbul.</p>
  </details>
  <details>
  <summary><h3>B. Pemasangan model Poisson dan perbandingan frekuensi harapan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan parameter lambda = 3,0 panggilan/jam untuk mengevaluasi seberapa rapat teori mengikuti data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi harapan $F_k = 120 e^{-3} 3^k/k!$ dan menafsirkan residu $n_k - F_k$.</p>
  <h4>Poin bahasan</h4><p>Perhitungan rekursif mulai dari $F_0 = 120 e^{-3} \approx 5,97$; membandingkan seluruh kategori 0 sampai 8+; pengecekan residu ekor [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Residu frekuensi $r_k = n_k - F_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F_0 = 120(0,04979) \approx 5,97$, $F_1 = 3 F_0 \approx 17,92$, $F_2 = 1,5 F_1 \approx 26,88$, $F_3 = F_2 \approx 26,88$, $F_4 = 0,75 F_3 \approx 20,16$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kecocokan pusat sangat rapat: $k=0$ (6 vs 5,97), $k=1$ (18 vs 17,92), $k=2$ (27 vs 26,88), $k=3$ (27 vs 26,88), $k=4$ (20 vs 20,16)! Sisa kategori $k \ge 5$ teramati $12+6+3+1 = 22$ jam dibanding harapan $120 - 97,81 = 22,19$ jam. Latihan: hitung $F_5$ dan $F_6$ secara rekursif.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi di sini memakai residu mentah; uji statistik chi-kuadrat formal dipelajari di statistika inferensial.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik rekurensi Poisson Bab 7 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memaksa nilai harapan dibulatkan ke bilangan bulat sebelum dijumlahkan sehingga total bergeser dari 120.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan peluang panggilan tak terjawab (Binomial bersyarat)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan berapa banyak dari panggilan masuk yang tidak terjawab bila agen sibuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang dan rata-rata panggilan gagal terjawab menggunakan model Bernoulli/Binomial atas panggilan masuk.</p>
  <h4>Poin bahasan</h4><p>Misalkan setiap panggilan memiliki peluang $p = 0,15$ gagal terhubung karena antrean penuh; jika dalam satu jam ada $n = 6$ panggilan masuk, jumlah gagal bersebaran $\mathrm{Bin}(6, 0,15)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$L$ jumlah panggilan tak terjawab dari $n$ panggilan masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(L = 0 \mid N = 6) = (0,85)^6 \approx 0,3771$; $E[L \mid N = 6] = 6(0,15) = 0,90$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang minimal 1 panggilan tak terjawab ketika 6 panggilan masuk adalah $1 - 0,3771 = 0,6229$. Bila digabung dengan laju Poisson $\lambda = 3$, proses penipisan (thinning) membuat panggilan tak terjawab secara tak bersyarat mengikuti $\mathrm{Pois}(3 \times 0,15) = \mathrm{Pois}(0,45)$. Latihan: hitung peluang nol panggilan tak terjawab dalam 1 jam secara tak bersyarat.</p>
  <h4>Batas Cakupan</h4><p>Teori antrean penuh (formula Erlang-C) berada pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Poisson (Bab 7) dan Binomial (Bab 4) via penipisan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(L \ge 1 \mid N = 6)$ dengan mengalikan $6 \times 0,15 = 0,90$ (yang sebenarnya nilai harapan, bukan peluang).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung jam siaga dan peluang lonjakan beban</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model Poisson(3,0) untuk menentukan ambang panggilan yang memicu penambahan agen cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas ambang $k^*$ sehingga peluang beban melebihi $k^*$ paling besar 5 persen per jam.</p>
  <h4>Poin bahasan</h4><p>Mencari $k^*$ terkecil dengan $P(N > k^*) \le 0,05$ (artinya $F(k^*) \ge 0,95$); perhitungan kumulatif $F(5)$ dan $F(6)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kapasitas kuantil ke-95 dari distribusi $\mathrm{Pois}(3,0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F(5) = (5,97+17,92+26,88+26,88+20,16+12,10)/120 \approx 0,9159$; $F(6) = F(5) + 6,05/120 \approx 0,9663$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $F(5) = 0,9159 \lt 0,95$ dan $F(6) = 0,9663 \ge 0,95$, kapasitas agen harus cukup untuk menangani minimal $k^* = 6$ panggilan/jam agar risiko kelebihan beban berada di bawah 5 persen (tepatnya 3,37 persen). Latihan: tentukan $k^*$ apabila manajemen memperketat batas risiko menjadi 1 persen.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan lama durasi pelayanan setiap panggilan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 dan Bab 15 Subbab B pada konteks layanan.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kapasitas tepat sama dengan rata-rata $\lambda = 3$ panggilan/jam (akibatnya beban terlampaui pada lebih dari 35 persen jam kerja!).</p>
  </details>
  <details>
  <summary><h3>E. Waktu tunggu jam sampai lonjakan pertama terjadi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan berapa jam kerja berlalu sampai muncul jam lonjakan ($N \ge 7$) pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai sebaran Geometrik untuk memprediksi interval antar-lonjakan beban dari peluang lonjakan per jam $p_L = 0,0335$.</p>
  <h4>Poin bahasan</h4><p>Setiap jam saling bebas dengan indikator lonjakan $\mathrm{Bern}(0,0335)$; waktu tunggu jam lonjakan pertama $T \sim \mathrm{Geom}_1(0,0335)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$T$ nomor jam kerja pertama dengan beban $N \ge 7$ panggilan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[T] = \frac{1}{0,0335} \approx 29,85$ jam kerja; $\mathrm{SD}(T) = \frac{\sqrt{1 - 0,0335}}{0,0335} \approx 29,34$ jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Rata-rata ada 1 jam lonjakan setiap sekitar 30 jam kerja (hampir sekali per 4 hari kerja 8 jam). Peluang tidak terjadi lonjakan sama sekali dalam satu shift 8 jam adalah $(1 - 0,0335)^8 \approx 0,7616$ (76,2 persen). Latihan: hitung median banyaknya jam hingga lonjakan pertama.</p>
  <h4>Batas Cakupan</h4><p>Bila lonjakan dipicu gangguan sistem yang berlangsung beberapa jam beruntun, independensi antar-jam tidak berlaku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh keempat keluarga: Bernoulli (status jam), Poisson (cacah/jam), Binomial (banyak lonjakan dalam shift), dan Geometrik (jarak ke lonjakan pertama).</p>
  <h4>Kesalahan umum</h4><p>Menganggap karena $E[T] \approx 30$ jam, lonjakan pasti datang teratur tepat tiap 30 jam sekali.</p>
  </details>
  <details>
  <summary><h3>F. Keputusan manajerial dan pemicu kalibrasi ulang model</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rekomendasi kapasitas, metrik pemantauan mingguan, dan batas validitas model stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kebijakan operasional berbasis bukti probabilitas beserta syarat kapan parameter $\lambda$ wajib diperbarui.</p>
  <h4>Poin bahasan</h4><p>Penggunaan batas 3 simpangan baku untuk pemantauan harian (8 jam: $\lambda_8 = 24$, $\mathrm{SD} \approx 4,9$); deteksi tren kampanye pemasaran; audit dispersi ulang bila $\hat{D} > 1,3$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan kalibrasi ulang model (model recalibration trigger).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk shift 8 jam: batas peringatan atas kasar $24 + 3\sqrt{24} \approx 38,7$ panggilan per shift (ambang 39 panggilan).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila selama dua shift berturut-turut tercatat 42 dan 45 panggilan (melampaui batas 39), laju $\lambda = 3$/jam tidak lagi valid dan perlu ditaksir ulang menggunakan data terbaru, sekaligus meninjau ulang kuantil kapasitas $k^*$. Latihan: hitung batas peringatan atas kasar untuk total panggilan dalam 40 jam kerja seminggu.</p>
  <h4>Batas Cakupan</h4><p>Keputusan anggaran tetap perlu memperhitungkan biaya upah lembur agen vs nilai kehilangan pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus dan menghubungkan ke penggabungan model pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai laju $\lambda = 3$/jam secara permanen tanpa memantau perubahan volume pelanggan dari waktu ke waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Transformasi dan penjumlahan keluarga klasik</h2></summary>
<p><strong>Catatan:</strong> Membahas operasi aljabar sederhana yang sering muncul pada soal lanjutan: penskalaan, pembalikan, penipisan, dan kombinasi independen.</p>
  <details>
  <summary><h3>A. Transformasi geseran dan skala pada empat sebaran</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah $Y = aX + b$ tetap bersebaran dalam keluarga yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa geseran dan skala mengubah dukungan sehingga biasanya keluar dari keluarga standar, meski mean dan variannya mudah dihitung.</p>
  <h4>Poin bahasan</h4><p>Contoh $Y = 2X$ untuk $X \sim \mathrm{Bin}(n,p)$ hanya memiliki nilai genap sehingga bukan Binomial; $Y = 1 - X$ tetap Bernoulli; $Y = n - X$ tetap Binomial [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi keluarga terhadap transformasi linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[aX+b] = aE[X]+b$ dan $\mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$ berlaku selalu meski jenis sebarannya berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X \sim \mathrm{Pois}(4)$, maka pendapatan $Y = 50X$ (dalam ribu rupiah) memiliki $E[Y] = 200$ dan $\mathrm{Var}(Y) = 2500(4) = 10000$, tetapi $Y$ bukan bersebaran Poisson karena hanya mengambil kelipatan 50 dan $\mathrm{Var}(Y) \ne E[Y]$. Latihan: cek apakah $Z = X + 1$ untuk $X \sim \mathrm{Geom}_0(p)$ tetap berada di keluarga Geometrik (konvensi 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi non-linear seperti $\ln(X+1)$ atau $\sqrt{X}$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat transformasi linear di Bab 13 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menulis $50 \cdot \mathrm{Pois}(4) = \mathrm{Pois}(200)$.</p>
  </details>
  <details>
  <summary><h3>B. Penipisan (thinning) peubah Poisson oleh Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan jika setiap kejadian Poisson disaring bebas dengan peluang p, hasilnya tetap Poisson(p lambda).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teorema penipisan Poisson pada masalah pemilahan cacat kritis vs ringan atau panggilan terjawab vs terputus.</p>
  <h4>Poin bahasan</h4><p>Model dua lapis: $N \sim \mathrm{Pois}(\lambda)$ lalu $X \mid N = n \sim \mathrm{Bin}(n, p)$; hasil akhir $X \sim \mathrm{Pois}(\lambda p)$ dan sisa $Y = N - X \sim \mathrm{Pois}(\lambda(1-p))$ bahkan saling bebas! [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Penipisan independen (independent thinning) aliran Poisson.</p>
  <h4>Rumus &amp; prosedur</h4><p>$X \sim \mathrm{Pois}(\lambda p)$, $Y \sim \mathrm{Pois}(\lambda(1-p))$, dan $X \perp Y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Toko online menerima kunjungan $\mathrm{Pois}(20)$/jam, dan 10 persen pengunjung bebas melakukan pembelian. Banyaknya transaksi pembelian mengikuti $\mathrm{Pois}(2)$/jam dan independen dari banyaknya pengunjung yang hanya melihat-lihat $\mathrm{Pois}(18)$/jam. Latihan: hitung peluang tepat 0 transaksi dan tepat 15 pengunjung hanya melihat-lihat dalam satu jam.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap independensi $X$ dan $Y$ dipermudah dengan hukum peluang total yang dibahas penuh di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan alami dari superposisi Poisson pada Bab 7 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyaknya pengunjung yang membeli dan yang tidak membeli saling berkorelasi negatif pada model Poisson.</p>
  </details>
  <details>
  <summary><h3>C. Jumlah peubah Geometrik bebas menuju Binomial Negatif</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana penjumlahan r peubah Geometrik bebas membentuk waktu tunggu hingga sukses ke-r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean, varian, dan intuisi jumlah $r$ peubah Geometrik independen berparameter sama.</p>
  <h4>Poin bahasan</h4><p>Definisi $W = T_1 + T_2 + \text{hingga } T_r$ dengan $T_i \sim \mathrm{Geom}_1(p)$ bebas; linearitas memberi $E[W] = r/p$ dan $\mathrm{Var}(W) = r(1-p)/p^2$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tunggu sukses ke-$r$: peubah acak Binomial Negatif (Pascal) $\mathrm{NB}_1(r, p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(W = k) = \binom{k-1}{r-1} p^r (1-p)^{k-r}$ untuk $k \ge r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang satu panggilan berhasil menghasilkan penjualan adalah $p = 0,2$, rata-rata panggilan yang dibutuhkan untuk mencapai $r = 3$ penjualan adalah $3/0,2 = 15$ panggilan dengan simpangan baku $\sqrt{3(0,8)/0,04} = \sqrt{60} \approx 7,75$. Latihan: hitung peluang penjualan ke-3 tercapai tepat pada panggilan ke-5.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam seluruh sifat Binomial Negatif dilanjutkan pada Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjawab pertanyaan penutupan dari Bab 17 Subbab C dan menjembatani ke Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor kombinatorial adalah $\binom{k}{r}$ padahal percobaan ke-$k$ wajib sukses sehingga tersisa $r-1$ sukses di $k-1$ posisi awal.</p>
  </details>
  <details>
  <summary><h3>D. Minimum dua peubah Geometrik bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa minimum dua waktu tunggu Geometrik bebas tetap bersebaran Geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan parameter sebaran $M = \min(T_1, T_2)$ untuk $T_1 \sim \mathrm{Geom}_1(p_1)$ dan $T_2 \sim \mathrm{Geom}_1(p_2)$ bebas.</p>
  <h4>Poin bahasan</h4><p>Fungsi sintasan $P(M > k) = P(T_1 > k)P(T_2 > k) = [(1-p_1)(1-p_2)]^k$; identifikasi peluang sukses gabungan $p^* = 1 - (1-p_1)(1-p_2) = p_1 + p_2 - p_1p_2$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah waktu tunggu kejadian pertama di antara dua proses independen paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\min(T_1, T_2) \sim \mathrm{Geom}_1(p_1 + p_2 - p_1 p_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kurir mencoba mengantar paket secara paralel dengan peluang berhasil per hari $p_1 = 0,4$ dan $p_2 = 0,5$. Peluang minimal satu berhasil dalam sehari adalah $0,4 + 0,5 - 0,2 = 0,7$, sehingga waktu tunggu keberhasilan pertama bersebaran $\mathrm{Geom}_1(0,7)$ dengan rata-rata $1/0,7 \approx 1,43$ hari. Latihan: cek bahwa $E[M]$ lebih kecil daripada $\min(E[T_1], E[T_2])$.</p>
  <h4>Batas Cakupan</h4><p>Maksimum $\max(T_1, T_2)$ tidak bersebaran Geometrik.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat sintasan $P(T > k) = q^k$ dari Bab 9 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan parameter $p_1 + p_2$ begitu saja sehingga saat $p_1 = 0,6, p_2 = 0,7$ menghasilkan peluang ilegal $1,3$.</p>
  </details>
  <details>
  <summary><h3>E. Menjumlahkan dua sebaran berbeda: Binomial plus Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa jumlah dua sebaran berbeda tetap mudah dicari mean dan variannya meski bentuk PMF harus dihitung via konvolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean, varian, dan peluang titik awal $P(X+Y = 0)$ serta $P(X+Y = 1)$ untuk $X \sim \mathrm{Bin}(n,p)$ dan $Y \sim \mathrm{Pois}(\lambda)$ bebas.</p>
  <h4>Poin bahasan</h4><p>Mean dan varian langsung dijumlahkan; konvolusi $P(X+Y=k) = \sum_{j=0}^k P(X=j)P(Y=k-j)$; tidak ada nama keluarga tunggal tertutup [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi diskrit dari dua PMF independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X+Y] = np + \lambda$, $\mathrm{Var}(X+Y) = np(1-p) + \lambda$, dan $P(X+Y=0) = (1-p)^n e^{-\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cacat di gudang berasal dari 10 produk baru ($\mathrm{Bin}(10, 0,05)$) dan cacat lama acak ($\mathrm{Pois}(0,4)$) secara bebas. Rata-rata total cacat $= 0,5 + 0,4 = 0,9$; varian $= 0,475 + 0,4 = 0,875$; peluang total nol cacat $= (0,95)^{10} e^{-0,4} \approx 0,5987(0,6703) \approx 0,4013$. Latihan: hitung $P(X+Y = 1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas FFT untuk komputasi konvolusi berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan operasi lanjutan pada empat keluarga klasik sebelum daftar periksa induk Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jumlah Binomial dan Poisson otomatis bersebaran Poisson dengan parameter $np + \lambda$ (hanya akurat bila $p$ sangat kecil).</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar periksa pemilihan model dan jembatan ke Buku 11</h2></summary>
<p><strong>Catatan:</strong> Audit kesiapan penguasaan Bernoulli, Binomial, Poisson, dan Geometrik sekaligus pengantar ke sebaran diskrit lanjutan pada Buku 11.</p>
  <details>
  <summary><h3>A. Daftar periksa verifikasi asumsi empat keluarga klasik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap asumsi kritis diperiksa sebelum memakai rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi syarat BINS (Binomial), homogenitas laju dan independensi selang (Poisson), serta konvensi dukungan (Geometrik).</p>
  <h4>Poin bahasan</h4><p>Empat cek wajib: dukungan sesuai, parameter dalam domain sah, asumsi independensi terpenuhi, dan satuan waktu/ruang konsisten [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa validasi model sebelum perhitungan numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat total: $\mathrm{Var}/E = 1-p$ (Bin), $1$ (Pois), $(1-p)/p$ (Geom$_1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum menghitung peluang 3 produk rusak dalam 10 sampel dari kotak berisi 15 produk tanpa pengembalian, cek independensi langsung gagal karena $n/N = 10/15 = 66,7$ persen jauh di atas 5 persen; pembaca segera beralih ke Hipergeometrik. Latihan: audit satu soal latihan Anda memakai keempat cek wajib ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup validasi model kontinu maupun model deret waktu.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1 hingga Bab 19 sebagai tolok ukur kelulusan Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghafal dan memasukkan angka ke rumus PMF tanpa mengecek apakah asumsi independensi berlaku.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa keterampilan derivasi dan bukti cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjamin pembaca menguasai bukti inti tanpa sekadar menghafal tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca dapat menurunkan sendiri mean dan varian keempat keluarga serta limit Binomial-ke-Poisson.</p>
  <h4>Poin bahasan</h4><p>Tiga bukti utama: (1) linearitas indikator untuk $\mathrm{Bin}(n,p)$, (2) pergeseran indeks deret untuk $\mathrm{Pois}(\lambda)$, (3) sifat tanpa ingatan dan analisis langkah pertama untuk $\mathrm{Geom}_1(p)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga teknik inti bukti diskrit: indikator, pergeseran indeks, dan kondisioning langkah pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ulang: $E[I_A] = P(A)$; $k/k! = 1/(k-1)!$; $E[X] = 1 + qE[X]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat lupa rumus $E[X]$ untuk $\mathrm{Pois}(\lambda)$, menuliskan satu baris $k/k! = 1/(k-1)!$ segera memulihkan $\lambda$ tanpa membuka catatan. Latihan: buktikan ulang $\mathrm{Var}(\mathrm{Geom}_1(p)) = (1-p)/p^2$ memakai MGF.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian aksiomatik konvergensi deret tak negatif (monotone convergence) disimpan untuk analisis lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh bab penurunan teori (Bab 3, 5, 8, 9, 10).</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus akhir namun melupakan syarat batas $0 \lt p \le 1$ atau $\lambda > 0$.</p>
  </details>
  <details>
  <summary><h3>C. Batas cakupan Buku 10 dan kapan model klasik gagal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal bahaya dari data nyata yang menuntut keluar dari empat keluarga klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga situasi nyata ketika Bernoulli, Binomial, Poisson, dan Geometrik tidak memadai.</p>
  <h4>Poin bahasan</h4><p>Situasi 1: pengambilan tanpa pengembalian dari populasi kecil (butuh Hipergeometrik); Situasi 2: menunggu sukses ke-$r \ge 2$ atau overdispersi cacah (butuh Binomial Negatif); Situasi 3: lebih dari dua kategori keluaran (butuh Multinomial) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kegagalan model: overdispersi ekstrem ($\hat{D} \gg 1$), kategori $k \ge 3$, atau ketergantungan kuat antar-percobaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\hat{D} > 1,3$ pada sampel cacah besar, periksa apakah campuran Poisson atau Binomial Negatif jauh lebih cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah toko mencatat jumlah pelanggan yang membeli merah, biru, atau hijau dari 50 pembeli, dua hasil biner tidak cukup sehingga wajib memakai Multinomial. Latihan: sebutkan satu contoh data harian yang selalu mengalami overdispersi ekstrem dibanding Poisson.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas model nol-berlebih (zero-inflated Poisson) secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan logis transisi menuju Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksakan Poisson ketika varians sampel empat kali lebih besar daripada rata-ratanya.</p>
  </details>
  <details>
  <summary><h3>D. Pratinjau keluarga diskrit lanjutan di Buku 11</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan tiga keluarga berikutnya: Hipergeometrik, Binomial Negatif, dan Multinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara konseptual ketiga sebaran di Buku 11 dari empat sebaran klasik di Buku 10.</p>
  <h4>Poin bahasan</h4><p>Hipergeometrik (tanpa pengembalian, FPC); Binomial Negatif (waktu tunggu $r$ sukses & overdispersi); Multinomial (vektor cacah $m$ kategori) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan alami dari struktur dasar Buku 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hipergeometrik $\to$ Binomial saat $N \to \infty$; Binomial Negatif($r=1$) = Geometrik; Multinomial($m=2$) = Binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat sebaran Buku 10 sebenarnya adalah kasus khusus atau kasus batas dari keluarga lebih luas yang akan dikupas tuntas pada Buku 11. Latihan: identifikasi parameter mana yang ditetapkan sama dengan 1 atau 2 untuk kembali ke Buku 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan PMF Multinomial ataupun kovarians negatif antar-kategorinya di subbab pratinjau ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 1 Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira keluarga di Buku 11 sepenuhnya terpisah tanpa kaitan dengan Binomial atau Geometrik.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan menuju rumpun 03 (variabel acak kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran jangka menengah bagaimana padanan kontinu dari keluarga klasik akan muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan analog kontinu dari Geometrik, Poisson, dan Binomial Negatif saat waktu diukur secara kontinu.</p>
  <h4>Poin bahasan</h4><p>Analogi: Geometrik (diskrit, tanpa ingatan) $\leftrightarrow$ Eksponensial (kontinu, tanpa ingatan); Binomial Negatif $\leftrightarrow$ Gamma/Erlang; Uniform Diskrit $\leftrightarrow$ Uniform Kontinu [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan diskrit-ke-kontinu melalui batas selang waktu menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $T_n \sim \mathrm{Geom}_1(\lambda/n)$, maka $T_n/n \to \mathrm{Exp}(\lambda)$ saat $n \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pusat layanan Bab 18 ($\lambda = 3$/jam), bila jumlah panggilan per jam adalah $\mathrm{Pois}(3)$, maka selang waktu kontinu antara dua panggilan berturut-turut akan bersebaran $\mathrm{Exp}(3)$ dengan rata-rata $1/3$ jam (20 menit). Latihan: berapa rata-rata selang waktu antar-panggilan bila laju naik menjadi 6 per jam?</p>
  <h4>Batas Cakupan</h4><p>Pembuktian limit Geometrik ke Eksponensial dan sifat densitas kontinu dipelajari lengkap pada rumpun 03 (Buku 12 hingga Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 20 bab Blueprint Buku 10 secara utuh dan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu tunggu kontinu tetap bisa dihitung memakai PMF Geometrik dengan mengganti $k$ menjadi bilangan pecahan.</p>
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
