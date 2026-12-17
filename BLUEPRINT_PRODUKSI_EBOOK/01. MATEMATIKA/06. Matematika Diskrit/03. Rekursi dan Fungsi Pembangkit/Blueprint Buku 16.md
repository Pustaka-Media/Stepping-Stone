<h1>Fungsi Pembangkit untuk Penghitungan</h1>

<p><strong>Bidang:</strong> 01. Matematika<br>
<strong>Cabang:</strong> 06. Matematika Diskrit<br>
<strong>Rumpun:</strong> 03. Rekursi dan Fungsi Pembangkit<br>
<strong>Buku:</strong> Blueprint Buku 16</p>

<p><strong>Batas Cakupan:</strong> fungsi pembangkit biasa — koefisien, operasi dasar, dan penerapan pada perhitungan serta rekursi; fungsi pembangkit momen variabel acak menjadi milik cabang Probabilitas Buku 16, deret tak hingga beserta konvergensinya menjadi milik cabang Calculus Buku 30.</p>

<h2>Daftar Bab Buku 16</h2>

<details>
<summary><h2>Bab 1: Gagasan Fungsi Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan fungsi pembangkit biasa sebagai deret pangkat formal yang menyandikan barisan bilangan untuk kebutuhan penghitungan diskrit.</p>
  <details>
  <summary><h3>A. Deret mewakili barisan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan analogi Wilf tentang fungsi pembangkit sebagai tempat menggantung barisan bilangan pada pangkat $x^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengubah barisan bilangan berhingga maupun tak berhingga menjadi deret pangkat formal $A(x)$.</p>
  <h4>Poin bahasan</h4><p>Pengkodean elemen $a_n$ ke pangkat $x^n$; perbedaan antara barisan dan fungsi pembangkitnya; perlakuan aljabar formal tanpa menuntut uji konvergensi kalkulus.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk barisan $(a_0, a_1, a_2, \dots)$, fungsi pembangkit biasa (OGF) didefinisikan sebagai deret pangkat formal $A(x) = \sum_{n=0}^{\infty} a_n x^n$, dengan $x$ sebagai variabel penanda (<em>placeholder</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan indeks suku pertama dimulai dari $n=0$. 2) Pasangkan setiap $a_n$ dengan $x^n$. 3) Untuk barisan berhingga $(a_0, \dots, a_k)$, anggap $a_n = 0$ bagi semua $n \gt k$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(2, 5, 0, 3, 0, 0, \dots)$ direpresentasikan oleh polinom $A(x) = 2 + 5x + 3x^3$. <strong>Latihan:</strong> Tuliskan fungsi pembangkit biasa untuk barisan $(1, 0, 4, 0, 9, 0, 0, \dots)$. <strong>Kunci:</strong> $A(x) = 1 + 4x^2 + 9x^4$ karena suku $n=1$ dan $n=3$ bernilai $0$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pengkodean barisan bilangan ke deret pangkat formal; konvergensi analitik dibahas di cabang Calculus Buku 30. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Pembuka seluruh Blueprint Buku 16 dan fondasi bagi Bab 2 (Barisan satu).</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi pembangkit harus dievaluasi pada angka $x$ tertentu seperti fungsi kalkulus biasa.</p>
  </details>
  <details>
  <summary><h3>B. Contoh sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh konkret pengkodean barisan diskrit seperti koefisien binomial dan barisan geometri pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali bentuk tertutup fungsi pembangkit dari beberapa barisan berhingga sederhana.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $(1+x)^m$ untuk koefisien binomial; barisan berpola nol-satu; pencocokan suku demi suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema binomial menyatakan $(1+x)^m = \sum_{k=0}^{m} \binom{m}{k} x^k$, sehingga $(1+x)^m$ adalah fungsi pembangkit barisan $\left(\binom{m}{0}, \binom{m}{1}, \dots, \binom{m}{m}, 0, \dots\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi panjang barisan. 2) Tulis deret lengkap dari $x^0$ hingga pangkat tertinggi. 3) Bila memungkinkan, faktorkan atau cocokkan dengan identitas aljabar seperti $(1+x)^m$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(1, 3, 3, 1, 0, \dots)$ memiliki fungsi pembangkit $1 + 3x + 3x^2 + x^3 = (1+x)^3$. <strong>Latihan:</strong> Tentukan barisan $(a_0, a_1, a_2, a_3, a_4)$ yang dibangkitkan oleh $(1+x)^4$. <strong>Kunci:</strong> $(1, 4, 6, 4, 1)$ karena $\binom{4}{0}=1, \binom{4}{1}=4, \binom{4}{2}=6, \binom{4}{3}=4, \binom{4}{4}=1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas contoh barisan berhingga sederhana; deret tak berhingga dimulai pada Bab 2 dan Bab 3. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A dengan Bab 1C (Membaca koefisien).</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan nol di posisi pangkat yang sukunya hilang sehingga indeks bergeser.</p>
  </details>
  <details>
  <summary><h3>C. Membaca koefisien</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan operator ekstraksi koefisien $[x^n]A(x)$ untuk membaca kembali suku ke-$n$ dari suatu deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membaca nilai $a_n$ dengan tepat memakai notasi $[x^n]A(x)$ termasuk saat ada suku bernilai nol atau negatif.</p>
  <h4>Poin bahasan</h4><p>Notasi $[x^n]$; perbedaan koefisien dan seluruh suku; membaca koefisien pada bentuk aljabar sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $[x^n]A(x)$ menyatakan koefisien di depan $x^n$ dalam ekspansi deret pangkat $A(x) = \sum_{k=0}^{\infty} a_k x^k$, sehingga $[x^n]A(x) = a_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ekspansi $A(x)$ ke bentuk deret pangkat $x^0, x^1, x^2, \dots$. 2) Cari suku dengan eksponen tepat $n$. 3) Ambil bilangan pengalinya (tanpa menyertakan $x^n$); jika suku tidak ada, hasilnya $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A(x) = 4 - 2x + 7x^3$, diperoleh $[x^0]A(x)=4$, $[x^1]A(x)=-2$, $[x^2]A(x)=0$, dan $[x^3]A(x)=7$. <strong>Latihan:</strong> Hitung $[x^2]A(x)$ dan $[x^4]A(x)$ jika $A(x) = (1 + 2x)^3$. <strong>Kunci:</strong> Ekspansi $1 + 6x + 12x^2 + 8x^3$, sehingga $[x^2]A(x) = 12$ dan $[x^4]A(x) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pembacaan langsung koefisien polinom dan deret awal; teknik ekstraksi lanjut dibahas pada Bab 10. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 1A–B dan menjadi prasyarat bagi seluruh bab ekstraksi koefisien (Bab 5–10).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $12x^2$ sebagai jawaban $[x^2]A(x)$, padahal operator hanya meminta koefisien $12$.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesesuaian antara suatu deret pangkat dan barisan awal yang ingin direpresentasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memvalidasi bahwa deret pembangkit yang disusun menghasilkan suku awal $(a_0, a_1, a_2, a_3)$ sesuai target.</p>
  <h4>Poin bahasan</h4><p>Uji balik substitusi indeks; pemeriksaan tanda positif/negatif; pengecekan derajat polinom pada barisan berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua ekspresi $A(x)$ dan $B(x)$ mewakili barisan yang sama jika dan hanya jika $[x^n]A(x) = [x^n]B(x)$ untuk setiap bilangan bulat $n \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar 4 suku pertama barisan target ($a_0$ sampai $a_3$). 2) Ekspansi bentuk pembangkit hingga suku $x^3$. 3) Cocokkan setiap koefisien satu per satu termasuk tanda plus/minus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Klaim bahwa $A(x) = (1-x)^2$ membangkitkan $(1, 2, 1)$ ditolak karena $[x^1](1-x)^2 = -2 \ne 2$. <strong>Latihan:</strong> Periksa apakah $A(x) = 1 + x + x^3$ tepat untuk barisan $(1, 1, 0, 1, 0, \dots)$ dan sebutkan nilai $[x^2]A(x)$. <strong>Kunci:</strong> Tepat; $[x^0]=1, [x^1]=1, [x^2]=0, [x^3]=1$, dan seluruh pangkat $n \ge 4$ berkoefisien $0$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada audit suku awal barisan; bukti kesamaan bentuk tertutup penuh dibahas pada Bab 2–3 dan Bab 9. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1A–C sebelum latihan Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek jumlah suku tanpa memeriksa apakah pangkat $x$ pada tiap suku sudah cocok dengan indeksnya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Latihan terarah menerjemahkan deskripsi verbal maupun daftar angka menjadi fungsi pembangkit biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun deret pembangkit biasa untuk tiga tipe barisan berhingga dan satu barisan berpola.</p>
  <h4>Poin bahasan</h4><p>Barisan dari daftar eksplisit; barisan dari rumus suku ke-$n$; barisan pemilihan sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika barisan ditentukan oleh aturan $a_n$ untuk $n = 0, 1, \dots, k$, maka fungsi pembangkitnya adalah $A(x) = \sum_{n=0}^{k} a_n x^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung nilai $a_0, a_1, \dots, a_k$. 2) Susun suku $a_n x^n$ secara berurutan dari pangkat terendah. 3) Hapus suku berkoefisien nol dari tampilan akhir namun catat indeks yang melompat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $a_n = 2n + 1$ untuk $n=0,1,2,3$ menghasilkan $(1, 3, 5, 7)$ dan deret $1 + 3x + 5x^2 + 7x^3$. <strong>Latihan:</strong> Susun fungsi pembangkit biasa untuk barisan $a_n = n^2$ dengan $n = 0, 1, 2, 3, 4$. <strong>Kunci:</strong> Suku $(0, 1, 4, 9, 16)$ menghasilkan $A(x) = x + 4x^2 + 9x^3 + 16x^4$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk barisan berhingga sederhana; deret tak berhingga satu dan konstan diulas di Bab 2–3. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Penguatan praktis Bab 1A–D dan persiapan menuju Bab 13 (Latihan menyusun deret).</p>
  <h4>Kesalahan umum</h4><p>Memulai substitusi rumus $a_n$ dari $n=1$ padahal suku pertama harus menempati $x^0$.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat untuk memastikan koefisien fungsi pembangkit tidak tertukar tanda, indeks, atau kelipatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi satu kesalahan koefisien pada ekspansi fungsi pembangkit berhingga.</p>
  <h4>Poin bahasan</h4><p>Pencocokan pangkat dan nilai $a_n$; uji jumlah koefisien $A(1)$; pemeriksaan koefisien konstanta $A(0) = a_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk polinom pembangkit $A(x) = \sum_{n=0}^{k} a_n x^n$, berlaku dua identitas pemeriksaan cepat: $A(0) = a_0$ dan $A(1) = \sum_{n=0}^{k} a_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji $A(0)$ dan bandingkan dengan $a_0$. 2) Uji $A(1)$ dan bandingkan dengan jumlah seluruh suku barisan. 3) Jika berbeda, periksa koefisien satu per satu untuk menemukan selisihnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $(1+x)^3 = 1 + 3x + 3x^2 + x^3$: $A(0)=1=a_0$ dan $A(1)=2^3=8=1+3+3+1$. <strong>Latihan:</strong> Seseorang menuliskan $(1+2x)^2 = 1 + 2x + 4x^2$. Gunakan uji $A(1)$ untuk menemukan kesalahan. <strong>Kunci:</strong> Nilai seharusnya $A(1)=(1+2)^2=9$, tetapi hasil ekspansi memberi $1+2+4=7$ (selisih $2$). Koefisien $x$ seharusnya $4$, bukan $2$.</p>
  <h4>Batas Cakupan</h4><p>Uji $A(1)$ hanya berlaku untuk fungsi pembangkit berhingga (polinom) dan bukan untuk deret tak berhingga tanpa syarat konvergensi. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan dipakai ulang pada bab pemeriksaan koefisien selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Memakai $A(1)$ pada deret geometri tak berhingga $\frac{1}{1-x}$ yang menghasilkan pembagian dengan nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi Pembangkit Barisan Satu</h2></summary>
<p><strong>Catatan:</strong> Membahas deret geometri dasar $\sum_{n=0}^{\infty} x^n = \frac{1}{1-x}$ sebagai fondasi bagi seluruh fungsi pembangkit tak berhingga.</p>
  <details>
  <summary><h3>A. Deret semua koefisien satu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk tertutup deret $1 + x + x^2 + x^3 + \dots$ secara aljabar formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan identitas formal $\sum_{n=0}^{\infty} x^n = \frac{1}{1-x}$ dengan perkalian $(1-x)$.</p>
  <h4>Poin bahasan</h4><p>Definisi barisan $(1,1,1,\dots)$; trik teleskopik $(1-x)A(x)=1$; makna invers perkalian dalam gelanggang deret pangkat formal.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan konstan $(1, 1, 1, \dots)$ memiliki fungsi pembangkit $A(x) = \sum_{n=0}^{\infty} x^n = \frac{1}{1-x}$ sebagai identitas formal karena $(1-x)(1+x+x^2+\dots) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $A(x) = 1 + x + x^2 + \dots$. 2) Kalikan kedua ruas dengan $x$: $xA(x) = x + x^2 + x^3 + \dots$. 3) Kurangkan kedua persamaan: $(1-x)A(x) = 1$. 4) Bagi kedua ruas dengan $(1-x)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada ekspansi $(1-x)(1+x+x^2+x^3+\dots) = 1 + (x-x) + (x^2-x^2) + \dots = 1$, semua pangkat $x^n$ ($n \ge 1$) saling meniadakan. <strong>Latihan:</strong> Tunjukkan koefisien $x^3$ dalam hasil kali $(1-x)(1+x+x^2+x^3+\dots)$. <strong>Kunci:</strong> Koefisien $x^3$ berasal dari $1 \cdot x^3 + (-x) \cdot x^2 = 1 - 1 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Bukti dilakukan secara aljabar formal (gelanggang deret pangkat); syarat $|x| \lt 1$ dibahas di Calculus Buku 30. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Membangun di atas Bab 1A dan menjadi dasar langsung bagi Bab 3 (Barisan konstan) dan Bab 7 (Pemilihan berulang).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\frac{1}{1-x}$ tidak sah ditulis tanpa selalu mengevaluasi limit konvergensi dalam konteks penghitungan formal.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan bentuk $\frac{1}{1-x}$ pada varian sederhana seperti pergeseran pangkat dan deret berganti tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memperoleh fungsi pembangkit barisan $(0,0,1,1,1,\dots)$ dan $(1,-1,1,-1,\dots)$ dari $\frac{1}{1-x}$.</p>
  <h4>Poin bahasan</h4><p>Perkalian $x^k$ sebagai penggeser kanan; substitusi $x \to -x$ untuk tanda berganti; substitusi $x \to x^2$ untuk barisan selang-seling nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi formal pada $\frac{1}{1-x}$ menghasilkan: $\frac{x^k}{1-x} = \sum_{n=k}^{\infty} x^n$, $\frac{1}{1+x} = \sum_{n=0}^{\infty} (-1)^n x^n$, dan $\frac{1}{1-x^2} = \sum_{m=0}^{\infty} x^{2m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari $\frac{1}{1-x} = \sum x^n$. 2) Jika suku awal bernilai nol sebanyak $k$ kali, kalikan dengan $x^k$. 3) Jika tanda berganti, ganti $x$ dengan $-x$. 4) Jika hanya pangkat genap muncul, ganti $x$ dengan $x^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(1, 0, 1, 0, 1, \dots)$ dibangkitkan oleh $\frac{1}{1-x^2} = 1 + x^2 + x^4 + \dots$. <strong>Latihan:</strong> Tentukan barisan 5 suku pertama untuk $A(x) = \frac{x^2}{1+x}$. <strong>Kunci:</strong> $x^2(1 - x + x^2 - \dots) = x^2 - x^3 + x^4 - \dots$, sehingga barisannya $(0, 0, 1, -1, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Membahas transformasi dasar satu langkah dari $\frac{1}{1-x}$; deret dengan koefisien $c r^n$ umum dibahas pada Bab 3. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A dengan Bab 2C (Pemeriksaan) dan Bab 11 (Tabel dasar).</p>
  <h4>Kesalahan umum</h4><p>Menggeser barisan $(1,1,1,\dots)$ ke kanan dengan membagi $x$ alih-alih mengalikan $x^k$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bentuk tertutup pecahan rasional melalui pembagian panjang polinom maupun perkalian silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa apakah bentuk $\frac{P(x)}{1-x}$ atau $\frac{1}{1-x^m}$ benar-benar menghasilkan barisan target.</p>
  <h4>Poin bahasan</h4><p>Uji perkalian $(1-x^m)A(x) = P(x)$; pengecekan 5 suku pertama; deteksi pergeseran indeks.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk rasional $\frac{P(x)}{Q(x)}$ sah sebagai fungsi pembangkit bagi $A(x)$ jika dan hanya jika $Q(x)A(x) = P(x)$ pada koefisien pangkat awal yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kalikan bentuk deret target dengan penyebut $Q(x)$. 2) Sederhanakan suku sejenis hingga $x^4$. 3) Pastikan hasilnya sama persis dengan pembilang $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk menguji $(1, 0, 0, 1, 0, 0, \dots) \leftrightarrow \frac{1}{1-x^3}$, kalikan $(1-x^3)(1+x^3+x^6+\dots) = 1$. <strong>Latihan:</strong> Uji apakah $\frac{1+x}{1-x}$ membangkitkan barisan $(1, 2, 2, 2, \dots)$. <strong>Kunci:</strong> $(1-x)(1+2x+2x^2+2x^3+\dots) = 1 + (2-1)x + (2-2)x^2 + (2-2)x^3 + \dots = 1 + x$. Sesuai.</p>
  <h4>Batas Cakupan</h4><p>Pengujian difokuskan pada identitas aljabar formal untuk penyebut sederhana $1 - x^m$ dan $1 + x$. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 2B sebelum merangkum pola pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan suku ke-0 dan ke-1 lalu menganggap seluruh sisa barisan sudah benar.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan perubahan pola barisan nol-satu terhadap manipulasi sederhana pada $\frac{1}{1-x}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih secara cepat bentuk tertutup yang tepat bagi barisan periodik berpola satu dan nol.</p>
  <h4>Poin bahasan</h4><p>Ringkasan 4 aturan: dasar, geser kanan ($x^k$), tanda berganti ($-x$), dan loncatan ($x^d$).</p>
  <h4>Definisi &amp; notasi</h4><p>Deret $\frac{x^r}{1 - x^d} = \sum_{m=0}^{\infty} x^{r + md}$ membangkitkan indikator posisi $n \equiv r \pmod{d}$ bagi semua $n \ge r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan posisi suku $1$ pertama ($r$). 2) Tentukan jarak antar suku $1$ ($d$). 3) Tuliskan $\frac{x^r}{1-x^d}$ dan cek kembali tiga suku pertamanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(0, 1, 0, 0, 1, 0, 0, 1, \dots)$ memiliki $r=1$ dan $d=3$, sehingga fungsi pembangkitnya $\frac{x}{1-x^3}$. <strong>Latihan:</strong> Tentukan fungsi pembangkit biasa untuk barisan indikator bilangan genap positif $(0, 0, 1, 0, 1, 0, 1, \dots)$. <strong>Kunci:</strong> Suku $1$ pertama di $n=2$ ($r=2$) dengan langkah $d=2$, maka $A(x) = \frac{x^2}{1-x^2}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk barisan indikator periodik; barisan dengan koefisien lebih dari satu jenis bilangan masuk Bab 3–4. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Jembatan dari Bab 2 ke Bab 3 (Barisan konstan dan geometri umum).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{1}{1-x^2}$ untuk bilangan genap positif sehingga $a_0 = 1$ (nol ikut terhitung).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Latihan audit koefisien $[x^n]$ pada bentuk $\frac{x^r}{1-x^d}$ dan $\frac{1}{1+x}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan nilai $[x^n]$ secara tepat tanpa menuliskan ekspansi panjang.</p>
  <h4>Poin bahasan</h4><p>Uji sisa bagi $n - r$ terhadap $d$; paritas $n$ untuk $\frac{1}{1+x}$; nilai $0$ saat $n \lt r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A(x) = \frac{x^r}{1-x^d}$ ($d \ge 1$), berlaku $[x^n]A(x) = 1$ jika $n \ge r$ dan $d \mid (n-r)$, serta $[x^n]A(x) = 0$ selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah $n \lt r$; jika ya, hasil $0$. 2) Hitung $n - r$ dan uji apakah habis dibagi $d$. 3) Jika tanda berganti ($\frac{1}{1+x^d}$), kalikan hasil dengan $(-1)^{(n-r)/d}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\frac{x^2}{1-x^3}$, $[x^8] = 1$ (karena $8-2=6$ habis dibagi $3$), sedangkan $[x^7] = 0$. <strong>Latihan:</strong> Hitung $[x^{11}]$ untuk $A(x) = \frac{x^2}{1+x^3}$. <strong>Kunci:</strong> $11 - 2 = 9$ habis dibagi $3$ dengan hasil bagi $m = 3$. Karena tanda berganti $(-1)^3 = -1$, maka $[x^{11}]A(x) = -1$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk penyebut binomial bentuk $1 \pm x^d$; kasus penyebut berpangkat tinggi dibahas di Bab 7. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menyiapkan pembaca untuk Bab 3E serta Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai paritas $n$ (ganjil/genap) untuk menentukan tanda pada $\frac{x^2}{1+x^3}$, padahal yang menentukan tanda adalah $(n-2)/3$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Fungsi Pembangkit Barisan Konstan</h2></summary>
<p><strong>Catatan:</strong> Memperluas barisan semua satu menjadi barisan konstan $a_n = c$ dan barisan geometri umum $a_n = c r^n$.</p>
  <details>
  <summary><h3>A. Deret geometri</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan fungsi pembangkit untuk barisan konstan $a_n = c$ dan barisan geometri $a_n = c r^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun bentuk tertutup $\frac{c}{1-x}$ dan $\frac{c}{1-rx}$ serta mengekstrak koefisiennya.</p>
  <h4>Poin bahasan</h4><p>Faktor skala konstan $c$; substitusi $x \to rx$ pada $\frac{1}{1-x}$; perluasan ke bilangan bulat negatif dan rasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk konstanta $c$ dan rasio $r$, barisan $a_n = c r^n$ ($n \ge 0$) memiliki fungsi pembangkit $A(x) = \sum_{n=0}^{\infty} c r^n x^n = \frac{c}{1 - rx}$. Jika $r=1$, diperoleh $A(x) = \frac{c}{1-x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan suku pertama $c = a_0$. 2) Tentukan rasio $r = a_{n+1}/a_n$. 3) Substitusikan $c$ dan $r$ ke $\frac{c}{1-rx}$. 4) Uji pada $n=0,1,2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(5, 5, 5, \dots)$ dibangkitkan oleh $\frac{5}{1-x}$, sedangkan $(3, 6, 12, 24, \dots)$ memiliki $c=3, r=2$ sehingga $A(x) = \frac{3}{1-2x}$. <strong>Latihan:</strong> Tentukan fungsi pembangkit biasa untuk barisan $(2, -6, 18, -54, \dots)$. <strong>Kunci:</strong> $a_0 = 2$ dan $r = -3$, sehingga $A(x) = \frac{2}{1 - (-3)x} = \frac{2}{1 + 3x}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas deret geometri formal tunggal; penjumlahan beberapa deret geometri diulas di Bab 4. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung Bab 2A dan menjadi dasar penyelesaian pecahan parsial pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menaruh rasio $r$ di pembilang atau lupa mengubah tanda negatif saat $r \lt 0$ pada $1 - rx$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Penerapan deret geometri pada barisan berpangkat, barisan dengan jeda awal nol, dan koefisien konstanta tidak mulai dari $n=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun fungsi pembangkit bagi barisan geometri yang dimulai pada indeks $n = k$.</p>
  <h4>Poin bahasan</h4><p>Faktor $c r^k x^k$ di pembilang; pemisahan suku awal yang menyimpang dari pola geometri.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan $a_n = 0$ untuk $n \lt k$ dan $a_n = c r^{n-k}$ untuk $n \ge k$ memiliki fungsi pembangkit $A(x) = \frac{c x^k}{1 - rx}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan indeks awal $k$ dan nilai $a_k$. 2) Tentukan rasio tetap $r$ bagi $n \ge k$. 3) Tulis $\frac{a_k x^k}{1-rx}$ dan cek tiga suku pertama mulai dari $n=k$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(0, 0, 4, 12, 36, \dots)$ memiliki $k=2, a_2=4, r=3$, maka $A(x) = \frac{4x^2}{1-3x}$. <strong>Latihan:</strong> Tentukan barisan 4 suku pertama dari $A(x) = 1 + \frac{2x}{1-5x}$. <strong>Kunci:</strong> Suku $n=0$ adalah $1$; untuk $n \ge 1$, $a_n = 2 \cdot 5^{n-1}$. Maka barisannya $(1, 2, 10, 50)$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada deret geometri bergeser; jumlah tak hingga dua deret penuh diulas di Bab 4. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A dengan Bab 11 (Tabel fungsi pembangkit dasar).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $\frac{a_k x^k}{1-rx}$ dengan $r^k$ lagi sehingga suku $a_k$ menjadi terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi silang koefisien $a_n = c r^n$ terhadap bentuk tertutup pecahan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan kebenaran bentuk $\frac{c}{1-rx}$ melalui perkalian $(1-rx)$ atau uji rasio.</p>
  <h4>Poin bahasan</h4><p>Perkalian $(1-rx)A(x) = c$; uji rasio $a_{n+1}/a_n = r$; deteksi salah tanda pada penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas $A(x) = \frac{c}{1-rx}$ benar jika dan hanya jika $(1-rx)A(x) = c$, yakni $a_0 = c$ dan $a_n - r a_{n-1} = 0$ untuk semua $n \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil 3–4 suku awal barisan. 2) Cek $a_0 = c$. 3) Cek apakah setiap suku berikutnya tepat $r$ kali suku sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A(x) = \frac{3}{1+2x}$ dan dugaan barisan $(3, -6, 12, -24, \dots)$: $(1+2x)(3-6x+12x^2-\dots) = 3$. <strong>Latihan:</strong> Periksa apakah $\frac{4}{2-x}$ membangkitkan $(2, 1, 1/2, 1/4, \dots)$. <strong>Kunci:</strong> Bagi pembilang dan penyebut dengan $2$: $\frac{2}{1 - x/2}$, memberi $c=2, r=1/2$, sehingga barisannya $(2, 1, 1/2, 1/4, \dots)$. Benar.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk menormalisasi penyebut linear $p - qx$ menjadi bentuk baku $1 - (q/p)x$. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik normalisasi pecahan sebelum Bab 9 (Fungsi pembangkit untuk rekursi).</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca $c=4$ dan $r=1$ dari $\frac{4}{2-x}$ tanpa menormalisasi konstanta penyebut menjadi $1$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis pola penulisan fungsi pembangkit barisan konstan dan geometri ke dalam bentuk baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menormalisasi bentuk $\frac{a}{b - dx}$ dan membaca langsung rumus eksplisit $a_n$.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku $\frac{a/b}{1 - (d/b)x}$; hubungan langsung ke suku ke-$n$ $a_n = (a/b)(d/b)^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $b \ne 0$, berlaku $\frac{a}{b - dx} = \frac{a/b}{1 - (d/b)x} = \sum_{n=0}^{\infty} \frac{a}{b}\left(\frac{d}{b}\right)^n x^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Faktorkan $b$ dari penyebut $b - dx$. 2) Bagi pembilang $a$ dengan $b$ untuk memperoleh $c = a/b$. 3) Baca rasio $r = d/b$ dan tulis rumus eksplisit $a_n = c r^n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bentuk $\frac{6}{3 - 9x} = \frac{2}{1 - 3x}$ langsung memberi $a_n = 2 \cdot 3^n$. <strong>Latihan:</strong> Tentukan rumus eksplisit $a_n$ untuk $A(x) = \frac{10}{5 + 10x}$. <strong>Kunci:</strong> $\frac{10}{5(1+2x)} = \frac{2}{1-(-2)x}$, sehingga $a_n = 2(-2)^n$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk faktor linear berderajat satu; faktor berulang $(1-rx)^k$ dibahas di Bab 7. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Rujukan penting untuk Bab 9 (Rekursi linear) dan Bab 10 (Ekstraksi koefisien).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembagian pembilang dengan $b$ saat memfaktorkan $b$ dari penyebut.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mencatat pasangan baku barisan geometri dan fungsi pembangkitnya ke dalam tabel ringkas yang mudah dirujuk ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendokumentasikan minimal tiga entri pasangan barisan–deret–rumus tertutup secara rapi.</p>
  <h4>Poin bahasan</h4><p>Kolom standar: barisan, bentuk deret $\sum$, bentuk tertutup baku, dan rumus $[x^n]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencatatan lengkap deret geometri memuat empat unsur: $(a_0, a_1, a_2, \dots)$, $\sum_{n=0}^{\infty} c r^n x^n$, $\frac{c}{1-rx}$, dan $[x^n]A(x) = c r^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis tiga suku awal barisan. 2) Catat bentuk tertutup sudah ternormalisasi ($1 - rx$ di penyebut). 3) Tulis rumus $[x^n]$ dan satu uji nilai $n=2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Entri contoh: $(4, 4, 4, \dots) \mid \sum 4x^n \mid \frac{4}{1-x} \mid [x^n] = 4$ (uji $n=2$: $4$). <strong>Latihan:</strong> Susun satu entri catatan lengkap untuk $A(x) = \frac{1}{1-4x}$. <strong>Kunci:</strong> Barisan: $(1, 4, 16, 64, \dots)$ | Deret: $\sum_{n=0}^{\infty} 4^n x^n$ | Bentuk tertutup: $\frac{1}{1-4x}$ | $[x^n] = 4^n$ (uji $n=2$: $16$).</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi dasar yang kemudian diperluas menjadi tabel penuh pada Bab 11. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menyambung ke Bab 4 (Penjumlahan deret).</p>
  <h4>Kesalahan umum</h4><p>Mencatat bentuk pecahan yang belum disederhanakan sehingga keliru saat mencocokkan rasio $r$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Operasi Penjumlahan Deret</h2></summary>
<p><strong>Catatan:</strong> Membahas penjumlahan, pengurangan, dan kombinasi linear dua atau lebih fungsi pembangkit biasa.</p>
  <details>
  <summary><h3>A. Menjumlah dua deret</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan operasi penjumlahan suku demi suku dan sifat linearitas operator ekstraksi koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjumlahkan dua fungsi pembangkit biasa baik dalam bentuk deret maupun bentuk tertutup.</p>
  <h4>Poin bahasan</h4><p>Definisi $A(x) + B(x) = \sum (a_n + b_n)x^n$; kombinasi linear $\alpha A(x) + \beta B(x)$; linearitas $[x^n]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A(x) = \sum_{n=0}^{\infty} a_n x^n$ dan $B(x) = \sum_{n=0}^{\infty} b_n x^n$, maka untuk skalar $\alpha, \beta$ berlaku $\alpha A(x) + \beta B(x) = \sum_{n=0}^{\infty} (\alpha a_n + \beta b_n)x^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan kedua deret diindeks pada pangkat $x^n$ yang sama. 2) Jumlahkan koefisien pangkat sejenis. 3) Untuk bentuk tertutup, samakan penyebut hanya bila diperlukan penyederhanaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A(x) = \frac{1}{1-x}$ dan $B(x) = \frac{1}{1+x}$: $A(x)+B(x) = \frac{2}{1-x^2}$ membangkitkan $(2, 0, 2, 0, \dots)$. <strong>Latihan:</strong> Tentukan $[x^n]$ dari $C(x) = \frac{3}{1-2x} - \frac{1}{1-x}$. <strong>Kunci:</strong> Dengan linearitas, $[x^n]C(x) = 3 \cdot 2^n - 1$ (suku awal: $2, 5, 11, 23$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada operasi penjumlahan/linearitas; perkalian konvolusi dibahas pada Bab 5. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Membangun di atas Bab 2–3 dan merupakan kunci pembacaan hasil dekomposisi pecahan parsial di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan pembilang dan penyebut pecahan secara langsung seperti $\frac{1}{1-x} + \frac{1}{1+x} = \frac{2}{2}$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan barisan gabungan seperti $a_n = 2^n + 3^n$ dan barisan periodik berpola ganjil-genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun bentuk tertutup bagi barisan yang merupakan jumlah dua barisan dasar.</p>
  <h4>Poin bahasan</h4><p>Pemisahan suku barisan menjadi komponen geometri; penyatuan pecahan dengan penyebut sekutu; verifikasi suku awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan $a_n = c_1 r_1^n + c_2 r_2^n$ memiliki fungsi pembangkit $A(x) = \frac{c_1}{1 - r_1 x} + \frac{c_2}{1 - r_2 x} = \frac{(c_1+c_2) - (c_1 r_2 + c_2 r_1)x}{(1-r_1 x)(1-r_2 x)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pecah rumus $a_n$ menjadi komponen dasar. 2) Cari fungsi pembangkit tiap komponen. 3) Jumlahkan keduanya dan samakan penyebut bila diminta satu pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $a_n = 1 + 2^n$ memberi $\frac{1}{1-x} + \frac{1}{1-2x} = \frac{2 - 3x}{(1-x)(1-2x)}$. <strong>Latihan:</strong> Tentukan satu pecahan tunggal untuk fungsi pembangkit barisan $a_n = 3^n - 2^n$. <strong>Kunci:</strong> $\frac{1}{1-3x} - \frac{1}{1-2x} = \frac{(1-2x)-(1-3x)}{(1-3x)(1-2x)} = \frac{x}{(1-3x)(1-2x)}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada dua komponen geometri; kasus tiga komponen atau penyebut kuadrat tak terfaktor di luar bahasan bab ini. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A dengan Bab 4C (Memeriksa hasil).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengurangkan pecahan sehingga suku $-(-3x)$ ditulis $-3x$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil penjumlahan dua fungsi pembangkit lewat pencocokan koefisien suku awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi kesalahan aljabar pada penyatuan pecahan lewat evaluasi $a_0, a_1, a_2$.</p>
  <h4>Poin bahasan</h4><p>Pencocokan langsung $[x^n](A+B) = a_n + b_n$; uji nilai $x=0$; pengecekan suku pertama negatif/nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $C(x) = A(x) + B(x)$, maka harus berlaku $c_0 = a_0 + b_0$, $c_1 = a_1 + b_1$, dan seterusnya untuk setiap $n \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $a_n + b_n$ secara terpisah untuk $n=0,1,2$. 2) Ekspansi $C(x)$ hasil penyatuan hingga $x^2$. 3) Jika ada selisih, periksa kembali tanda pada pembilang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $\frac{x}{(1-3x)(1-2x)} = \frac{x}{1-5x+6x^2}$: $c_0=0 = 3^0-2^0$, $c_1=1 = 3^1-2^1$, $c_2=5 = 3^2-2^2$. <strong>Latihan:</strong> Uji apakah $C(x) = \frac{1}{1-2x} + \frac{1}{1+2x}$ benar menghasilkan barisan $(2, 0, 8, 0, \dots)$. <strong>Kunci:</strong> Penyatuan memberi $\frac{2}{1-4x^2} = 2 + 8x^2 + 32x^4 + \dots$, sehingga $c_0=2, c_1=0, c_2=8, c_3=0$. Benar.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan difokuskan pada 3–4 suku awal secara manual; uji rekursi penuh dilakukan pada Bab 9. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda sebelum memasuki Bab 4D–E.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa suku ganjil bisa saling meniadakan menjadi nol saat menjumlahkan $r^n$ dan $(-r)^n$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan keuntungan mempertahankan bentuk jumlah pecahan parsial dibandingkan satu pecahan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan kapan bentuk terurai lebih berguna daripada bentuk pecahan gabungan.</p>
  <h4>Poin bahasan</h4><p>Bentuk terurai untuk membaca $[x^n]$; bentuk tunggal untuk menyederhanakan persamaan rekursi; prinsip dua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk jumlah $\sum_i \frac{c_i}{1 - r_i x}$ langsung mengungkap rumus eksplisit $a_n = \sum_i c_i r_i^n$, sedangkan bentuk tunggal $\frac{P(x)}{Q(x)}$ lebih ringkas untuk manipulasi persamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika tujuan akhirnya membaca $[x^n]$, biarkan atau pecah menjadi jumlah pecahan sederhana. 2) Jika tujuan akhirnya substitusi/perkalian lanjutan, satukan menjadi satu pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\frac{2-3x}{(1-x)(1-2x)}$ sulit dibaca langsung koefisiennya, tetapi bentuk $\frac{1}{1-x} + \frac{1}{1-2x}$ langsung memberi $a_n = 1 + 2^n$. <strong>Latihan:</strong> Mana yang lebih cepat memberi nilai $[x^5]$: $\frac{1}{1-x} + \frac{2}{1-3x}$ atau $\frac{3-5x}{(1-x)(1-3x)}$? Hitung nilainya. <strong>Kunci:</strong> Bentuk terurai jauh lebih cepat: $[x^5] = 1 + 2 \cdot 3^5 = 1 + 486 = 487$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kombinasi linear pecahan berfaktor linear berbeda. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi dekomposisi pecahan parsial pada Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan pecahan secara tergesa-gesa padahal soal langsung menanyakan $[x^n]$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Latihan gabungan menyusun deret pembangkit dari kombinasi linear barisan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan fungsi pembangkit bagi barisan yang memadukan konstanta, pangkat, dan tanda berganti.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi barisan; penyusunan suku per suku; pemeriksaan 3 nilai awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan kombinasi linear $a_n = \alpha u_n + \beta v_n$ selalu memiliki fungsi pembangkit $A(x) = \alpha U(x) + \beta V(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi komponen $u_n$ dan $v_n$ beserta pengalinya $\alpha, \beta$. 2) Substitusikan $U(x)$ dan $V(x)$. 3) Verifikasi dengan $n=0,1,2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $a_n = 4 \cdot (-1)^n + 2$ memberi $A(x) = \frac{4}{1+x} + \frac{2}{1-x}$. <strong>Latihan:</strong> Susun fungsi pembangkit biasa (bentuk terurai) untuk barisan $a_n = 5 + 3 \cdot 2^n - (-1)^n$. <strong>Kunci:</strong> $A(x) = \frac{5}{1-x} + \frac{3}{1-2x} - \frac{1}{1+x}$ (uji $n=0$: $5+3-1=7$).</p>
  <h4>Batas Cakupan</h4><p>Khusus kombinasi linear tanpa perkalian antar-barisan. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 4A–D sebelum Bab 5 (Perkalian deret).</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda pengali konstanta negatif hanya pada suku $n=0$ saja.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit koefisien hasil penjumlahan dua barisan dengan penekanan pada suku yang saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung $[x^n]$ secara akurat dari ekspresi kombinasi linear tiga suku.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $[x^n]$ terpisah tiap suku; penjumlahan bertanda; pemeriksaan kasus $n=0$ (suku batas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kombinasi linear $C(x) = \sum_{j=1}^{k} \alpha_j A_j(x)$, berlaku $[x^n]C(x) = \sum_{j=1}^{k} \alpha_j [x^n]A_j(x)$ untuk setiap $n \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung koefisien $x^n$ dari setiap suku secara mandiri. 2) Kalikan dengan skalar masing-masing. 3) Jumlahkan seluruh hasil dengan cermat memperhatikan tanda minus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $C(x) = \frac{2}{1-x} - \frac{3}{1-2x} + \frac{1}{1+x}$ pada $n=2$: $2(1) - 3(4) + 1(1) = -9$. <strong>Latihan:</strong> Hitung $[x^3]$ dari $C(x) = \frac{2}{1-x} - \frac{3}{1-2x} + \frac{1}{1+x}$. <strong>Kunci:</strong> $2(1) - 3(2^3) + 1(-1)^3 = 2 - 24 - 1 = -23$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk kombinasi linear tanpa suku pergeseran kompleks. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan melangkah ke Bab 5 (Operasi perkalian deret).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $(-3 \cdot 2)^3 = -216$ alih-alih $-3 \cdot (2^3) = -24$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Operasi Perkalian Deret</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan perkalian Cauchy (konvolusi) dua deret pangkat formal sebagai alat hitung kombinasi dua komponen.</p>
  <details>
  <summary><h3>A. Hasil kali dua deret</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus koefisien konvolusi dari perkalian dua deret pangkat $A(x)$ dan $B(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan rumus konvolusi $c_n = \sum_{k=0}^{n} a_k b_{n-k}$ untuk menghitung suku hasil kali.</p>
  <h4>Poin bahasan</h4><p>Definisi konvolusi diskrit; pasangan indeks $(k, n-k)$ berjumlah $n$; sifat komutatif dan asosiatif perkalian deret.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A(x) = \sum_{n=0}^{\infty} a_n x^n$ dan $B(x) = \sum_{n=0}^{\infty} b_n x^n$, maka hasil kalinya $C(x) = A(x)B(x) = \sum_{n=0}^{\infty} c_n x^n$ dengan $c_n = \sum_{k=0}^{n} a_k b_{n-k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan derajat target $n$. 2) Daftarkan semua pasangan bilangan bulat non-negatif $(k, j)$ dengan $k + j = n$. 3) Kalikan $a_k \cdot b_j$ untuk tiap pasangan. 4) Jumlahkan seluruh hasil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=2$, $c_2 = a_0 b_2 + a_1 b_1 + a_2 b_0$. <strong>Latihan:</strong> Tulis rumus $c_3$ dan hitung nilainya bila $A(x) = 1 + 2x + 3x^2$ dan $B(x) = 2 + x + x^3$. <strong>Kunci:</strong> $c_3 = a_0 b_3 + a_1 b_2 + a_2 b_1 + a_3 b_0 = 1(1) + 2(0) + 3(1) + 0(2) = 4$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konvolusi biasa dua deret; tafsir kombinatorik pemilihan dibahas khusus pada Bab 6. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Dasar utama Bab 6 (Perkalian sebagai pemilihan), Bab 7, dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koefisien secara suku demi suku ($c_n = a_n b_n$) seperti pada penjumlahan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan perkalian eksplisit dua polinom pendek dan satu kasus deret $\left(\frac{1}{1-x}\right)^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung seluruh koefisien hasil kali dua polinom berderajat kecil dan pola penjumlahan parsial.</p>
  <h4>Poin bahasan</h4><p>Perkalian $(1+x+x^2)(1+2x)$; identitas $(1-x)^{-2} = \sum_{n=0}^{\infty} (n+1)x^n$; hubungan konvolusi dengan jumlah parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengalikan $A(x)$ dengan $\frac{1}{1-x}$ menghasilkan barisan jumlah parsial: $[x^n]\left(\frac{A(x)}{1-x}\right) = \sum_{k=0}^{n} a_k$. Khususnya, $\frac{1}{(1-x)^2} = \sum_{n=0}^{\infty} (n+1)x^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun tabel perkalian baris-kolom untuk polinom pendek. 2) Kelompokkan suku berpangkat $x^n$ sama. 3) Untuk $\frac{A(x)}{1-x}$, jumlahkan secara kumulatif dari $a_0$ hingga $a_n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $(1 + 2x + 3x^2) \cdot (1 + x) = 1 + 3x + 5x^2 + 3x^3$. <strong>Latihan:</strong> Tentukan $[x^4]$ dari $\frac{1}{(1-x)^2}$ dan $[x^3]$ dari $\frac{1+2x+x^2}{1-x}$. <strong>Kunci:</strong> $[x^4](1-x)^{-2} = 4 + 1 = 5$. Untuk $\frac{1+2x+x^2}{1-x}$, $[x^3] = a_0 + a_1 + a_2 + a_3 = 1 + 2 + 1 + 0 = 4$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada perkalian dua faktor; perkalian banyak faktor dibahas pada Bab 7 dan Bab 14. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Contoh konkret Bab 5A dan penghubung ke rumus $\binom{n+k-1}{k-1}$ pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira $[x^n](1-x)^{-2} = n$ sehingga meleset satu indeks (seharusnya $n+1$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil perkalian dua polinom pembangkit dengan uji substitusi $x=1$ dan pemeriksaan derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengaudit keakuratan perkalian polinom pembangkit secara cepat.</p>
  <h4>Poin bahasan</h4><p>Uji $C(1) = A(1) \cdot B(1)$; uji $C(0) = a_0 b_0$; uji derajat $\deg(C) = \deg(A) + \deg(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk polinom $C(x) = A(x)B(x)$, berlaku tiga invarian: $C(0) = A(0)B(0)$, $C(1) = A(1)B(1)$, dan $\deg(C) = \deg(A) + \deg(B)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $A(1)$ dan $B(1)$, lalu kalikan. 2) Jumlahkan semua koefisien hasil $C(x)$ dan cocokkan. 3) Pastikan suku konstanta dan derajat tertinggi sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $(1+2x)(1+x+x^2) = 1 + 3x + 3x^2 + 2x^3$: $A(1)=3, B(1)=3 \Rightarrow C(1)=9 = 1+3+3+2$. <strong>Latihan:</strong> Seseorang mengalikan $(1+x)^2(1+2x) = 1 + 4x + 4x^2 + 2x^3$. Gunakan uji $x=1$ untuk mendeteksi kesalahannya. <strong>Kunci:</strong> Seharusnya $C(1) = 4 \cdot 3 = 12$, sedangkan hasil ekspansi memberi $1+4+4+2 = 11$. Koefisien $x^2$ seharusnya $5$, bukan $4$.</p>
  <h4>Batas Cakupan</h4><p>Uji $x=1$ hanya berlaku untuk polinom berhingga dan tidak mendeteksi kesalahan pertukaran posisi koefisien yang jumlahnya tetap. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 5A–B sebelum Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan uji $x=1$ saja tanpa mengecek koefisien $x^0$ atau derajat tertinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis peran perkalian deret sebagai mesin penjumlahan parsial dan konvolusi indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan secara ringkas arti kombinatorik dan aljabar dari $C(x) = A(x)B(x)$.</p>
  <h4>Poin bahasan</h4><p>Aturan jumlah eksponen $k + j = n$; konvolusi vs perkalian skalar; peran identitas $1/(1-x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian deret pangkat menerjemahkan aturan penjumlahan eksponen $x^k \cdot x^j = x^{k+j}$ sehingga semua cara memecah total $n$ menjadi $k + j$ otomatis terjumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Saat melihat rumus $c_n = \sum_{k=0}^{n} a_k b_{n-k}$, kenali sebagai produk $A(x)B(x)$. 2) Bila salah satu faktornya $(1,1,1,\dots)$, kenali sebagai jumlah parsial.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Deret segitiga $1, 3, 6, 10, \dots$ merupakan jumlah parsial dari $(1, 2, 3, 4, \dots)$, maka fungsi pembangkitnya $\frac{1}{1-x} \cdot \frac{1}{(1-x)^2} = \frac{1}{(1-x)^3}$. <strong>Latihan:</strong> Jika $A(x)$ membangkitkan $(a_0, a_1, \dots)$, fungsi pembangkit mana yang membangkitkan barisan jumlah parsial $S_n = \sum_{k=0}^{n} a_k$? <strong>Kunci:</strong> $S(x) = \frac{A(x)}{1 - x}$.</p>
  <h4>Batas Cakupan</h4><p>Belum memodelkan objek nyata (kotak/keping), yang mulai dibahas penuh di Bab 6. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung menuju Bab 6 (Perkalian sebagai pemilihan).</p>
  <h4>Kesalahan umum</h4><p>Membingungkan $A(x) \cdot \frac{1}{1-x}$ (jumlah parsial) dengan $\frac{A(x)}{x}$ (geser kiri).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Latihan memverifikasi koefisien $[x^n](A(x)B(x))$ dengan mencocokkan semua pasangan indeks $(k, n-k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendaftar seluruh pasangan indeks yang menyumbang pada $x^n$ dan menghindari suku terlewat.</p>
  <h4>Poin bahasan</h4><p>Daftar pasangan sistematis $k = 0, 1, \dots, n$; penyaringan suku bernilai nol; verifikasi hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $[x^n](A(x)B(x))$ sama dengan jumlah seluruh $a_k b_{n-k}$ untuk $k \in \{0, 1, \dots, n\}$ dengan $a_k \ne 0$ dan $b_{n-k} \ne 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Batasi $k$ hanya pada pangkat yang muncul di $A(x)$ dan $\le n$. 2) Hitung $j = n - k$ dan cek koefisien $b_j$. 3) Kalikan dan jumlahkan seluruh pasangan yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $(1 + x^2 + x^4)(1 + x + x^3)$ untuk $n=4$: satu-satunya pasangan sah $(k,j)$ yang muncul di kedua faktor adalah $(4,0)$ sehingga $[x^4] = 1 \cdot 1 = 1$. <strong>Latihan:</strong> Tentukan $[x^5]$ dari $(1 + x^2 + x^3)(1 + 2x^2 + 3x^3)$. <strong>Kunci:</strong> Pasangan $(k,j)$ dengan $k+j=5$: $(2,3) \to 1 \cdot 3 = 3$ dan $(3,2) \to 1 \cdot 2 = 2$. Total $[x^5] = 3 + 2 = 5$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perkalian dua faktor polinom eksplisit. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan teknik daftar pasangan untuk Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa $k=0$ dan $k=n$ termasuk indeks yang sah bila suku konstanta ada.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perkalian sebagai Pemilihan</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan aturan perkalian pada penghitungan objek dari beberapa kelompok ke dalam perkalian faktor fungsi pembangkit.</p>
  <details>
  <summary><h3>A. Memilih dari dua jenis objek</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pemilihan $n$ objek total dari dua kelompok berbeda sebagai perkalian dua polinom pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonversi aturan banyak objek tiap jenis menjadi faktor polinom masing-masing.</p>
  <h4>Poin bahasan</h4><p>Eksponen = jumlah objek terpilih; koefisien = banyak cara memilih jumlah tersebut; perkalian = memilih sekaligus dari dua jenis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika jenis 1 memiliki himpunan jumlah sah $S_1$ dan jenis 2 memiliki $S_2$, maka banyak cara memilih tepat $n$ objek (identik dalam tiap jenis) adalah $[x^n]\left(\sum_{i \in S_1} x^i\right)\left(\sum_{j \in S_2} x^j\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan semua jumlah pilihan sah untuk jenis 1 sebagai eksponen $x^i$. 2) Lakukan hal yang sama untuk jenis 2 sebagai $x^j$. 3) Kalikan kedua faktor dan baca $[x^n]$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Memilih $0$–$2$ apel dan $0$–$1$ jeruk dimodelkan oleh $(1 + x + x^2)(1 + x) = 1 + 2x + 2x^2 + x^3$. Ada $2$ cara memilih tepat $2$ buah. <strong>Latihan:</strong> Tuliskan fungsi pembangkit untuk memilih $1$–$3$ buku merah dan $0$–$2$ buku biru. <strong>Kunci:</strong> $(x + x^2 + x^3)(1 + x + x^2)$.</p>
  <h4>Batas Cakupan</h4><p>Objek dalam satu jenis dianggap tidak terbedakan (kombinasi tanpa memperhatikan urutan). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Mengubah konvolusi Bab 5 menjadi pemodelan kombinatorik nyata untuk Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $1$ pada faktor jenis pertama padahal soal mewajibkan memilih minimal $1$ objek.</p>
  </details>
  <details>
  <summary><h3>B. Contoh dua kotak</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus lengkap memilih kelereng dari dua kotak dengan batasan jumlah berbeda dan membaca seluruh koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mencocokkan hasil fungsi pembangkit dengan pencacahan manual semua kemungkinan pasangan $(i, j)$.</p>
  <h4>Poin bahasan</h4><p>Pendaftaran kombinasi $(i,j)$; pencocokan terhadap koefisien polinom; interpretasi tiap suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua kotak dengan pilihan sah $S_1$ dan $S_2$, koefisien $[x^n]$ tepat sama dengan kardinalitas $\{(i,j) \in S_1 \times S_2 \mid i + j = n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun faktor kotak 1 dan kotak 2. 2) Ekspansi seluruh hasil kali. 3) Daftarkan secara manual semua pasangan $(i,j)$ untuk salah satu nilai $n$ guna memverifikasi koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kotak 1: $0$ atau $2$ kelereng ($1+x^2$). Kotak 2: $1, 2,$ atau $3$ kelereng ($x+x^2+x^3$). Hasil: $x + x^2 + 2x^3 + x^4 + x^5$. <strong>Latihan:</strong> Pada contoh dua kotak di atas, sebutkan dua pasangan $(i,j)$ yang menghasilkan $[x^3] = 2$. <strong>Kunci:</strong> $(i,j) = (0, 3)$ dan $(2, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua kotak berbatas kecil agar mudah diverifikasi secara manual. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6A dan mengantar ke Bab 6C (Pemeriksaan).</p>
  <h4>Kesalahan umum</h4><p>Membedakan dua kelereng di kotak yang sama seolah-olah urutan memengaruhi jumlah cara.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Validasi model pemilihan dua jenis objek melalui jumlah total semua cara dan nilai ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan jumlah seluruh koefisien sama dengan hasil kali banyak opsi tiap jenis.</p>
  <h4>Poin bahasan</h4><p>Uji $A(1) = |S_1| \cdot |S_2|$; uji jumlah minimum $\min(S_1)+\min(S_2)$; uji jumlah maksimum $\max(S_1)+\max(S_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $G(x) = F_1(x)F_2(x)$ dengan koefisien indikator $0/1$, berlaku $G(1) = |S_1| \cdot |S_2|$, pangkat terendah $= \min S_1 + \min S_2$, dan pangkat tertinggi $= \max S_1 + \max S_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung banyak opsi di tiap kotak dan kalikan. 2) Bandingkan dengan jumlah seluruh koefisien hasil ekspansi. 3) Cek eksponen terkecil dan terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $(1+x^2)(x+x^2+x^3)$: $|S_1|\cdot|S_2| = 2\cdot 3 = 6 = 1+1+2+1+1$. Min $= 0+1=1$, maks $= 2+3=5$. <strong>Latihan:</strong> Periksa apakah $G(x) = (x+x^3)(1+x+x^2)$ mungkin menghasilkan tepat $6$ objek. Jelaskan lewat pangkat maksimum. <strong>Kunci:</strong> Tidak mungkin; pangkat maksimum adalah $3 + 2 = 5$, sehingga $[x^6]G(x) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk model polinom berhingga tanpa pengulangan tak terbatas. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A–B sebelum Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa opsi '0 objek' tetap dihitung sebagai 1 pilihan saat menghitung $|S_i|$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tata cara menerjemahkan syarat bahasa alami ('minimal', 'maksimal', 'genap') menjadi faktor eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun kamus mini penerjemahan syarat soal ke dalam faktor fungsi pembangkit.</p>
  <h4>Poin bahasan</h4><p>Minimal $a$ ($x^a + \dots$); maksimal $b$ ($1 + \dots + x^b$); genap ($1 + x^2 + x^4 + \dots$); ganjil ($x + x^3 + x^5 + \dots$).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap batasan pada satu jenis objek menjadi satu faktor independen dalam produk $G(x) = \prod_{j=1}^{m} F_j(x)$, dengan eksponen tiap suku merepresentasikan banyaknya objek jenis ke-$j$ yang diambil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan kalimat syarat per jenis objek. 2) Terjemahkan tiap syarat menjadi himpunan eksponen yang boleh muncul. 3) Kalikan seluruh faktor tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 'Maksimal 3 buah dan harus genap' menghasilkan faktor $1 + x^2$ (karena $0$ dan $2$ genap dan $\le 3$). <strong>Latihan:</strong> Tuliskan faktor polinom untuk syarat: 'minimal $2$, maksimal $5$, dan harus bilangan ganjil'. <strong>Kunci:</strong> Bilangan ganjil pada rentang $[2,5]$ adalah $3$ dan $5$, sehingga faktornya $x^3 + x^5$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pilihan antarjenis saling bebas sebelum syarat total $n$ diterapkan. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan peralihan ke Bab 7 (Pemilihan berulang) dan Bab 8 (Pembatasan).</p>
  <h4>Kesalahan umum</h4><p>Menulis $x^2 + x^4$ untuk 'genap $\le 5$' dan melupakan $0$ ($x^0 = 1$) bila 'minimal' tidak disebutkan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun dokumentasi model pemilihan yang memuat faktor tiap jenis, ekspansi, dan hasil pembacaan $[x^n]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan pemodelan fungsi pembangkit dari soal pemilihan secara runtut dan dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Struktur catatan: definisi tiap faktor, bentuk produk, uji total opsi $G(1)$, dan nilai $[x^n]$ yang diminta.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan model pemilihan dinyatakan lengkap bila setiap jenis objek dihubungkan eksplisit dengan satu faktor $F_j(x)$ dan diikuti pemeriksaan $[x^n]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri label tiap jenis objek. 2) Tulis faktor $F_j(x)$ masing-masing. 3) Tulis produk $G(x)$ dan nilai $[x^n]$ target beserta daftar pasangan pendukungnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Model dua kotak: Jenis A $(1+x^2)$, Jenis B $(x+x^2+x^3)$, $G(1)=6$, $[x^3]=2$ yaitu $(0,3)$ dan $(2,1)$. <strong>Latihan:</strong> Catat satu model pemilihan untuk memilih total $3$ buah dari apel ($0$–$2$) dan mangga ($0$–$2$). <strong>Kunci:</strong> Apel: $1+x+x^2$, Mangga: $1+x+x^2$. Produk: $(1+x+x^2)^2$, $G(1)=9$. $[x^3] = 2$, yaitu $(1,2)$ dan $(2,1)$.</p>
  <h4>Batas Cakupan</h4><p>Menutup bab pemilihan dua jenis objek berhingga. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 ke Bab 7 (Pemilihan berulang tanpa batas atas).</p>
  <h4>Kesalahan umum</h4><p>Langsung menuliskan hasil akhir tanpa mencatat faktor tiap jenis sehingga sulit diperiksa ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fungsi Pembangkit Pemilihan Berulang</h2></summary>
<p><strong>Catatan:</strong> Menggunakan deret binomial negatif $\frac{1}{(1-x)^k}$ untuk menghitung kombinasi dengan pengulangan tanpa batas atas.</p>
  <details>
  <summary><h3>A. Faktor satu per satu kurang x</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tiap jenis objek tanpa batas atas diwakili oleh faktor $\frac{1}{1-x}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\frac{1}{(1-x)^k} = \sum_{n=0}^{\infty} \binom{n+k-1}{k-1} x^n$ sebagai model pemilihan berulang.</p>
  <h4>Poin bahasan</h4><p>Kaitan dengan kombinasi berulang (<em>stars and bars</em>); rumus binomial negatif; makna $k$ jenis objek.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $k$ jenis objek tanpa batas atas, fungsi pembangkitnya adalah $\frac{1}{(1-x)^k} = \sum_{n=0}^{\infty} \binom{n+k-1}{n} x^n = \sum_{n=0}^{\infty} \binom{n+k-1}{k-1} x^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung banyak jenis objek berbeda ($k$). 2) Kalikan faktor $\frac{1}{1-x}$ sebanyak $k$ kali menjadi $\frac{1}{(1-x)^k}$. 3) Baca $[x^n] = \binom{n+k-1}{k-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $k=3$ jenis buah tanpa batas, banyak cara memilih $n=4$ buah adalah $[x^4]\frac{1}{(1-x)^3} = \binom{4+3-1}{3-1} = \binom{6}{2} = 15$. <strong>Latihan:</strong> Hitung $[x^5]$ dari $\frac{1}{(1-x)^4}$ menggunakan rumus binomial negatif. <strong>Kunci:</strong> $\binom{5+4-1}{4-1} = \binom{8}{3} = \frac{8 \cdot 7 \cdot 6}{6} = 56$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila setiap jenis boleh dipilih $0, 1, 2, \dots$ tanpa batas atas; batas atas diulas pada Bab 8. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung Bab 2A dan Bab 6 ke deret tak berhingga.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menggunakan $\binom{n+k-1}{k}$ alih-alih $\binom{n+k-1}{k-1}$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan $\frac{1}{(1-x)^k}$ pada masalah distribusi barang identik ke kotak berbeda dengan syarat batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggeser batas bawah tiap kotak (misal minimal $a_i$) menjadi faktor $x^{a_i}$ di pembilang.</p>
  <h4>Poin bahasan</h4><p>Syarat $e_i \ge a_i$; penggabungan $x^{a_1 + \dots + a_k}$; substitusi $m = n - \sum a_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Memilih $n$ objek dari $k$ jenis dengan minimal $a_i$ pada jenis ke-$i$ memberi $\frac{x^{a_1+\dots+a_k}}{(1-x)^k}$, sehingga koefisien $x^n$ adalah $\binom{n - S + k - 1}{k - 1}$ dengan $S = \sum_{i=1}^{k} a_i$ (untuk $n \ge S$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan semua batas bawah $S = \sum a_i$. 2) Jika $n \lt S$, hasilnya $0$. 3) Jika $n \ge S$, cari $[x^{n-S}]\frac{1}{(1-x)^k} = \binom{n-S+k-1}{k-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membagikan $10$ permen identik ke $3$ anak dengan minimal $1$ permen per anak: $S=3$, maka $[x^{10}]\frac{x^3}{(1-x)^3} = [x^7]\frac{1}{(1-x)^3} = \binom{9}{2} = 36$. <strong>Latihan:</strong> Hitung banyak solusi bulat non-negatif dari $e_1 + e_2 + e_3 + e_4 = 12$ dengan syarat $e_1 \ge 2$ dan $e_2 \ge 1$. <strong>Kunci:</strong> $S = 2 + 1 + 0 + 0 = 3$, $k=4$, sisa $12 - 3 = 9$. Banyak solusi $= \binom{9+4-1}{4-1} = \binom{12}{3} = 220$.</p>
  <h4>Batas Cakupan</h4><p>Membahas batas bawah saja; kombinasi batas bawah dan batas atas dibahas di Bab 8. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A dengan Bab 15 (Soal cerita pembagian objek).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi $n$ dengan jumlah batas bawah $S$ sebelum memasukkan ke rumus $\binom{n+k-1}{k-1}$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil rumus $\binom{n+k-1}{k-1}$ menggunakan kasus kecil dan ekspansi berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguji keakuratan nilai $[x^n]\frac{1}{(1-x)^k}$ lewat pencacahan manual untuk $n$ kecil.</p>
  <h4>Poin bahasan</h4><p>Uji $n=0$ selalu $1$; uji $n=1$ selalu $k$; uji segitiga Pascal (identitas jumlah).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua $k \ge 1$, berlaku $[x^0](1-x)^{-k} = 1$, $[x^1](1-x)^{-k} = k$, dan $[x^2](1-x)^{-k} = \frac{k(k+1)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan nilai formula untuk $n=0, 1, 2$ dengan pencacahan langsung. 2) Untuk $k=2$, pastikan selalu muncul $n+1$. 3) Untuk $k=3$, pastikan selalu muncul bilangan segitiga $\frac{(n+1)(n+2)}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $k=3, n=2$: rumus memberi $\binom{4}{2} = 6$, cocok dengan $(2,0,0), (0,2,0), (0,0,2), (1,1,0), (1,0,1), (0,1,1)$. <strong>Latihan:</strong> Cek apakah klaim $[x^3]\frac{1}{(1-x)^3} = 9$ benar atau salah, lalu tunjukkan nilai yang tepat. <strong>Kunci:</strong> Salah; $\binom{3+3-1}{3-1} = \binom{5}{2} = 10$, bukan $9$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian cepat untuk verifikasi aljabar sebelum melangkah ke kasus berkelipatan. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi sebelum Bab 7D (Pemilihan berkelipatan).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\binom{5}{2}$ secara keliru karena lupa membagi dengan $2!$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus umum $\frac{1}{(1-x^d)^k}$ dan $\frac{x^S}{(1-x)^k}$ untuk pemodelan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih bentuk $\frac{1}{(1-x^d)^k}$ ketika setiap objek diambil dalam kelipatan tetap $d$.</p>
  <h4>Poin bahasan</h4><p>Pemodelan paket isi $d$ sebagai $\frac{1}{1-x^d}$; substitusi $m = n/d$; pembacaan nol bila $d \nmid n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $k$ jenis objek masing-masing diambil dalam kelipatan $d$, maka $[x^n]\frac{1}{(1-x^d)^k} = \binom{n/d + k - 1}{k - 1}$ bila $d \mid n$, dan $0$ bila $d \nmid n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah $n$ habis dibagi $d$; jika tidak, jawab $0$. 2) Jika ya, hitung $m = n/d$. 3) Evaluasi $\binom{m+k-1}{k-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Memilih $6$ kelereng dari $3$ warna masing-masing dalam jumlah genap ($d=2$): $m=3$, $[x^6]\frac{1}{(1-x^2)^3} = \binom{5}{2} = 10$. <strong>Latihan:</strong> Hitung $[x^7]\frac{1}{(1-x^2)^3}$ dan $[x^8]\frac{1}{(1-x^2)^3}$. <strong>Kunci:</strong> $[x^7] = 0$ (ganjil tidak habis dibagi $2$). Untuk $n=8$, $m=4$, sehingga $[x^8] = \binom{4+3-1}{2} = \binom{6}{2} = 15$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh faktor memiliki langkah $d$ yang sama; langkah berbeda dibahas di Bab 18 (Penukaran uang). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju Bab 8 dan Bab 18 (Kajian kasus penukaran uang).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $n=6$ langsung ke $\binom{n+k-1}{k-1}$ tanpa membaginya dengan $d=2$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Latihan memodelkan soal pemilihan berulang tanpa batas atas menjadi bentuk tertutup fungsi pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun fungsi pembangkit gabungan antara faktor tanpa batas dan faktor batas bawah.</p>
  <h4>Poin bahasan</h4><p>Identifikasi $k$; penggabungan faktor $x^a$ dan $\frac{1}{1-x}$; pembacaan koefisien akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap variabel bebas $e_i \ge a_i$ menyumbangkan faktor $\frac{x^{a_i}}{1-x}$ pada fungsi pembangkit gabungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis faktor untuk tiap variabel sesuai batas bawahnya. 2) Gabungkan pangkat $x$ di pembilang dan $(1-x)$ di penyebut. 3) Gunakan $[x^{n-S}]\frac{1}{(1-x)^k}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $e_1 \ge 0, e_2 \ge 2, e_3 \ge 3$ memberi $G(x) = \frac{1}{1-x}\cdot\frac{x^2}{1-x}\cdot\frac{x^3}{1-x} = \frac{x^5}{(1-x)^3}$. <strong>Latihan:</strong> Susun fungsi pembangkit untuk $e_1 + e_2 + e_3 = n$ dengan $e_1 \ge 1, e_2 \ge 1, e_3 \ge 0$, lalu hitung untuk $n=5$. <strong>Kunci:</strong> $G(x) = \frac{x^2}{(1-x)^3}$. Untuk $n=5$, $[x^3](1-x)^{-3} = \binom{5}{2} = 10$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk batasan bawah tanpa batasan atas. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung untuk Bab 8 (Batas atas).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{1}{1-x^2}$ untuk syarat $e_2 \ge 2$, padahal yang benar adalah $\frac{x^2}{1-x}$.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat nilai $[x^n]\frac{x^S}{(1-x)^k}$ termasuk pemeriksaan syarat batas $n \lt S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan hasil perhitungan binomial negatif bebas dari kesalahan batas bawah atau salah $k$.</p>
  <h4>Poin bahasan</h4><p>Cek $n \ge S$; cek dimensi $k$ (banyak jenis objek); hitung ulang kombinasi $\binom{m+k-1}{k-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\frac{x^S}{(1-x)^k}$, nilai koefisien selalu $0$ jika $n \lt S$, bernilai $1$ jika $n = S$, dan bernilai $k$ jika $n = S + 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $n \ge S$. 2) Uji kasus batas $n=S$ dan $n=S+1$. 3) Hitung $\binom{n-S+k-1}{k-1}$ menggunakan perkalian faktorial yang disederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\frac{x^4}{(1-x)^3}$: $[x^3]=0$, $[x^4]=1$, $[x^5]=3$, $[x^6]=\binom{4}{2}=6$. <strong>Latihan:</strong> Tentukan $[x^2]$ dan $[x^6]$ dari $G(x) = \frac{x^3}{(1-x)^4}$. <strong>Kunci:</strong> $[x^2] = 0$ (karena $2 \lt 3$). $[x^6] = [x^3](1-x)^{-4} = \binom{3+4-1}{3} = \binom{6}{3} = 20$.</p>
  <h4>Batas Cakupan</h4><p>Khusus bentuk $\frac{x^S}{(1-x)^k}$ tunggal. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan masuk ke Bab 8 (Fungsi pembangkit dengan pembatasan).</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan $n - S = -1$ ke rumus kombinasi alih-alih langsung menyimpulkan $0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fungsi Pembangkit dengan Pembatasan</h2></summary>
<p><strong>Catatan:</strong> Membahas pemodelan pemilihan objek dengan batas atas menggunakan identitas $\frac{1 - x^{m+1}}{1 - x}$ dan pengurangan inklusi-eksklusi otomatis.</p>
  <details>
  <summary><h3>A. Batas atas tiap jenis</h3></summary>
  <p><strong>Catatan:</strong> Mengubah faktor deret geometri berhingga $1 + x + \dots + x^m$ menjadi bentuk tertutup rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun faktor $\frac{1 - x^{m+1}}{1-x}$ bagi setiap jenis objek berbatas maksimum $m$.</p>
  <h4>Poin bahasan</h4><p>Identitas deret geometri berhingga; penggabungan faktor berbatas dengan $\frac{1}{(1-x)^k}$; ekspansi pembilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan antara $0$ sampai $m$ objek identik memiliki fungsi pembangkit $1 + x + x^2 + \dots + x^m = \frac{1 - x^{m+1}}{1 - x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk tiap jenis dengan batas $0 \le e_i \le m_i$, tulis $\frac{1 - x^{m_i+1}}{1-x}$. 2) Kalikan seluruh faktor: $G(x) = \frac{\prod (1 - x^{m_i+1})}{(1-x)^k}$. 3) Ekspansi pembilang menjadi polinom, lalu baca $[x^n]$ memakai linearitas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga variabel dengan $0 \le e_i \le 3$ menghasilkan $G(x) = \left(\frac{1-x^4}{1-x}\right)^3 = (1 - 3x^4 + 3x^8 - x^{12})\frac{1}{(1-x)^3}$. <strong>Latihan:</strong> Hitung $[x^5]$ pada contoh $G(x) = \left(\frac{1-x^4}{1-x}\right)^3$ di atas. <strong>Kunci:</strong> $[x^5] = [x^5](1-x)^{-3} - 3[x^1](1-x)^{-3} = \binom{7}{2} - 3\binom{3}{2} = 21 - 9 = 12$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kombinasi batas atas berhingga; kasus dengan pembatasan berpola kelipatan diulas pada Bab 18. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Pengembangan langsung dari Bab 7 ke kasus berbatas nyata.</p>
  <h4>Kesalahan umum</h4><p>Menulis eksponen pembilang sebagai $m$ alih-alih $m+1$ (misal $1-x^3$ untuk $0 \le e_i \le 3$).</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus lengkap menggabungkan batas bawah dan batas atas sekaligus pada 3 jenis objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyelesaikan masalah $e_1 + e_2 + e_3 = n$ dengan interval $[a_i, b_i]$ berbeda.</p>
  <h4>Poin bahasan</h4><p>Substitusi $y_i = e_i - a_i$ agar batas bawah menjadi nol; faktor panjang $m_i = b_i - a_i$; pembacaan $[x^n]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel $a_i \le e_i \le b_i$ memiliki faktor $x^{a_i} + \dots + x^{b_i} = x^{a_i}\frac{1 - x^{b_i - a_i + 1}}{1 - x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah setiap batas $[a_i, b_i]$ menjadi $x^{a_i}\frac{1-x^{b_i-a_i+1}}{1-x}$. 2) Gabungkan seluruh $x^{a_i}$ di pembilang sebagai $x^S$. 3) Ekspansi faktor $(1-x^{m_i+1})$ lalu terapkan rumus binomial negatif pada sisa $n - S$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $e_1 + e_2 + e_3 = 8$ dengan $1 \le e_i \le 4$: $S=3$, panjang $m_i=3$, maka $[x^8]x^3\left(\frac{1-x^4}{1-x}\right)^3 = [x^5]\frac{1-3x^4+\dots}{(1-x)^3} = 21 - 9 = 12$. <strong>Latihan:</strong> Hitung banyak solusi bulat dari $e_1 + e_2 + e_3 = 7$ dengan $0 \le e_1 \le 2$, $0 \le e_2 \le 3$, dan $e_3 \ge 0$. <strong>Kunci:</strong> $G(x) = \frac{(1-x^3)(1-x^4)}{(1-x)^3} = \frac{1 - x^3 - x^4 + x^7}{(1-x)^3}$. Maka $[x^7] = \binom{9}{2} - \binom{6}{2} - \binom{5}{2} + \binom{2}{2} = 36 - 15 - 10 + 1 = 12$.</p>
  <h4>Batas Cakupan</h4><p>Kasus dengan hingga 3–4 faktor berbatas agar ekspansi pembilang tetap ringkas. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7B dan Bab 8A sebelum Bab 8C (Pemeriksaan).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $b_i + 1$ alih-alih $b_i - a_i + 1$ saat $a_i \gt 0$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi jawaban batas atas melalui sifat simetri komplemen atau pencacahan manual kasus kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa bahwa $[x^n]G(x)$ simetris terhadap titik tengah pada faktor berbatas identik.</p>
  <h4>Poin bahasan</h4><p>Simetri palindrom $c_n = c_{M-n}$ (dengan $M = \sum m_i$); uji $[x^M] = 1$; uji $[x^n] = 0$ untuk $n \gt M$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $G(x) = \prod_{i=1}^{k}(1 + x + \dots + x^{m_i})$ dan $M = \sum m_i$, maka koefisiennya bersifat palindrom: $[x^n]G(x) = [x^{M-n}]G(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah maksimum $M = \sum m_i$. 2) Cek apakah $[x^n]$ berada dalam $[0, M]$. 3) Bandingkan $[x^n]$ dengan $[x^{M-n}]$ yang sering kali lebih pendek perhitungannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $0 \le e_i \le 3$ ($k=3$), $M = 9$. Nilai $[x^5] = 12$ harus sama dengan $[x^4] = \binom{6}{2} - 3\binom{2}{2} = 15 - 3 = 12$. <strong>Latihan:</strong> Gunakan simetri untuk menghitung $[x^7]$ pada $G(x) = (1 + x + x^2 + x^3)^3$. <strong>Kunci:</strong> $M=9$, maka $[x^7] = [x^{9-7}] = [x^2] = \binom{2+3-1}{2} = \binom{4}{2} = 6$.</p>
  <h4>Batas Cakupan</h4><p>Sifat simetri palindrom hanya berlaku bila semua faktor berbentuk rentang penuh berurutan tanpa celah atau faktor tak hingga. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Alat validasi cepat sebelum Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Memakai simetri pada soal yang salah satu variabelnya tidak memiliki batas atas.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis hubungan erat antara metode pembilang $(1-x^{m+1})$ dan prinsip inklusi-eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan secara intuitif arti setiap tanda tambah dan kurang pada ekspansi pembilang.</p>
  <h4>Poin bahasan</h4><p>Suku $+1$ (tanpa batas); suku $-x^{m_i+1}$ (kurangi pelanggaran 1 batas); suku $+x^{m_i+m_j+2}$ (kembalikan irisan 2 pelanggaran).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap suku $-x^{m_i+1}$ mengurangkan solusi yang melanggar batas atas $e_i \ge m_i + 1$, sedangkan suku $+x^{m_i+m_j+2}$ mengembalikan solusi yang terkurang dua kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ekspansi pembilang $\prod(1-x^{m_i+1})$ dan urutkan pangkatnya. 2) Buang suku yang pangkatnya melebihi $n$. 3) Terapkan $[x^{n-p}](1-x)^{-k}$ pada tiap suku yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $[x^7]\frac{1 - x^3 - x^4 + x^7}{(1-x)^3}$, suku $+x^7$ mengembalikan kasus tunggal $e_1 = 3, e_2 = 4, e_3 = 0$ yang terkurang dua kali. <strong>Latihan:</strong> Pada $e_1+e_2+e_3=5$ dengan $0 \le e_1, e_2 \le 2$ dan $e_3 \ge 0$, suku mana saja dari $(1-x^3)^2$ yang perlu dihitung? <strong>Kunci:</strong> $(1-x^3)^2 = 1 - 2x^3 + x^6$. Karena $6 \gt 5$, hanya $1 - 2x^3$ yang relevan: $[x^5] = \binom{7}{2} - 2\binom{4}{2} = 21 - 12 = 9$.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan keterkaitan konseptual saja; pembahasan formal inklusi-eksklusi berada di rumpun sebelumnya. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis pembatasan dan menyiapkan pemodelan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan suku dengan eksponen $p \gt n$ ke rumus kombinasi sehingga muncul nilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit koefisien pada ekspansi bertanda untuk memastikan tidak ada tanda plus/minus atau faktor pengali yang tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa ulang hasil $[x^n]\frac{P(x)}{(1-x)^k}$ secara akurat untuk kasus berbatas.</p>
  <h4>Poin bahasan</h4><p>Verifikasi koefisien pembilang $P(x)$; cek semua tanda berganti; cek ulang tiap binomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $P(x) = \sum c_p x^p$, maka $[x^n]\frac{P(x)}{(1-x)^k} = \sum_{p \le n} c_p \binom{n - p + k - 1}{k - 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $P(x)$ diekspansi benar (uji $P(1) = 0$ bila ada faktor $1-x^d$). 2) Tandai $p \le n$. 3) Hitung dan jumlahkan tiap suku $c_p \binom{n-p+k-1}{k-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $e_1+e_2+e_3=6$ dengan $0 \le e_i \le 3$, $P(x) = 1-3x^4+3x^8-x^{12}$; $[x^6] = \binom{8}{2} - 3\binom{4}{2} = 28 - 18 = 10$. <strong>Latihan:</strong> Temukan kesalahan pada hitungan $[x^6]\frac{1 - 2x^3 + x^6}{(1-x)^3} = \binom{8}{2} - 2\binom{5}{2} = 28 - 20 = 8$. <strong>Kunci:</strong> Suku $+x^6$ memiliki $p = 6 \le 6$ sehingga wajib dihitung: $+1 \cdot \binom{6-6+3-1}{2} = +\binom{2}{2} = 1$. Hasil benar adalah $28 - 20 + 1 = 9$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $P(x)$ polinom berhingga; deret pembilang tak hingga bukan cakupan bab ini. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar pembaca ke Bab 9 (Fungsi pembangkit untuk rekursi).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $p = n$ karena mengira hanya $p \lt n$ yang berkontribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Fungsi Pembangkit untuk Rekursi</h2></summary>
<p><strong>Catatan:</strong> Mengubah relasi rekurensi linear berkoefisien tetap beserta kondisi awalnya menjadi persamaan aljabar dalam $A(x)$.</p>
  <details>
  <summary><h3>A. Mengubah rekursi menjadi persamaan deret</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan baku mengonversi $a_n, a_{n-1}, a_{n-2}$ menjadi ekspresi $A(x)$ dan kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengalikan relasi rekurensi dengan $x^n$ dan menjumlahkannya untuk memperoleh persamaan tertutup $A(x)$.</p>
  <h4>Poin bahasan</h4><p>Identitas $\sum_{n=1}^{\infty} a_{n-1} x^n = x A(x)$; identitas $\sum_{n=2}^{\infty} a_{n-2} x^n = x^2 A(x)$; penanganan kondisi awal $a_0, a_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A(x) = \sum_{n=0}^{\infty} a_n x^n$, berlaku $\sum_{n=1}^{\infty} a_n x^n = A(x) - a_0$ dan $\sum_{n=2}^{\infty} a_n x^n = A(x) - a_0 - a_1 x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan indeks mulai $m$ tempat rekursi berlaku ($n \ge m$). 2) Kalikan kedua ruas dengan $x^n$ dan jumlahkan dari $n=m$ hingga $\infty$. 3) Nyatakan tiap jumlah dalam $A(x)$ dan kondisi awal. 4) Pecahkan secara aljabar untuk $A(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $a_n = 2a_{n-1} + 1$ ($n \ge 1, a_0 = 0$): $A(x) - 0 = 2xA(x) + \frac{x}{1-x}$, maka $A(x) = \frac{x}{(1-x)(1-2x)}$. <strong>Latihan:</strong> Ubah rekursi $a_n = 3a_{n-1}$ ($n \ge 1, a_0 = 2$) menjadi bentuk tertutup $A(x)$. <strong>Kunci:</strong> $A(x) - 2 = 3xA(x) \Rightarrow (1-3x)A(x) = 2 \Rightarrow A(x) = \frac{2}{1-3x}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada relasi rekurensi linear berkoefisien tetap orde 1–2; kasus akar kompleks/orde lanjut dibahas di luar buku ini. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 14–15 (Solusi rekursi) dengan metode fungsi pembangkit (Wilf Bab 1).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $a_0$ (dan $a_1 x$ untuk orde 2) dari $\sum_{n=m}^{\infty} a_n x^n$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rekursi Fibonacci dan rekursi non-homogen orde satu hingga diperoleh rumus eksplisit $a_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun $A(x)$, memecah menjadi pecahan parsial, dan membaca rumus eksplisit $a_n$.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi pecahan parsial; fungsi pembangkit Fibonacci $F(x) = \frac{x}{1-x-x^2}$; verifikasi suku awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk barisan Fibonacci $F_0 = 0, F_1 = 1, F_n = F_{n-1} + F_{n-2}$ ($n \ge 2$), diperoleh $F(x) - 0 - x = x(F(x) - 0) + x^2 F(x)$, sehingga $F(x) = \frac{x}{1 - x - x^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun $A(x)$ dari rekursi dan kondisi awal. 2) Faktorkan penyebut menjadi $(1-r_1 x)(1-r_2 x)$. 3) Cari konstanta $c_1, c_2$ lewat pecahan parsial. 4) Baca $a_n = c_1 r_1^n + c_2 r_2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari $A(x) = \frac{x}{(1-x)(1-2x)} = \frac{1}{1-2x} - \frac{1}{1-x}$, langsung diperoleh $a_n = 2^n - 1$. <strong>Latihan:</strong> Selesaikan $a_n = 3a_{n-1} + 2$ ($n \ge 1, a_0 = 1$) menggunakan fungsi pembangkit dan pecahan parsial. <strong>Kunci:</strong> $A(x) - 1 = 3xA(x) + \frac{2x}{1-x} \Rightarrow A(x) = \frac{1+x}{(1-x)(1-3x)} = \frac{2}{1-3x} - \frac{1}{1-x}$, sehingga $a_n = 2 \cdot 3^n - 1$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk penyebut yang dapat difaktorkan menjadi faktor linear nyata sederhana. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 9A dan Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sum_{n=1}^{\infty} 1 \cdot x^n = \frac{1}{1-x}$ alih-alih $\frac{x}{1-x}$ sehingga suku $n=0$ terhitung dua kali.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi rumus eksplisit hasil fungsi pembangkit dengan memasukkan kembali ke kondisi awal dan rekursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonfirmasi kebenaran $a_n$ baik lewat ekspansi deret maupun substitusi ke persamaan asal.</p>
  <h4>Poin bahasan</h4><p>Uji kondisi awal $a_0, a_1$; uji rekursi untuk $n=2,3$; cek kesesuaian koefisien $[x^n]$ pecahan parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus $a_n$ hasil fungsi pembangkit terverifikasi jika memenuhi seluruh kondisi awal dan memuaskan relasi rekurensi untuk semua $n$ yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $a_0, a_1, a_2, a_3$ dari rumus eksplisit. 2) Cek kecocokan dengan kondisi awal. 3) Substitusikan ke ruas kanan rekursi dan bandingkan dengan ruas kiri.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $a_n = 2\cdot 3^n - 1$: $a_0 = 1$, $a_1 = 5 = 3(1)+2$, $a_2 = 17 = 3(5)+2$, $a_3 = 53 = 3(17)+2$. <strong>Latihan:</strong> Periksa apakah $A(x) = \frac{1}{(1-x)(1-2x)}$ menghasilkan $a_n = 2^{n+1} - 1$. <strong>Kunci:</strong> $\frac{2}{1-2x} - \frac{1}{1-x} = \sum (2 \cdot 2^n - 1)x^n = \sum (2^{n+1} - 1)x^n$ (uji $n=0,1,2$: $1, 3, 7$). Benar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji aljabar langsung dan suku awal; pembuktian induksi lengkap dibahas di Logika Matematika. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9A–B sebelum Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Tidak menguji $n=0$ pada rumus pecahan parsial sehingga selisih konstanta tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keunggulan metode fungsi pembangkit terhadap metode persamaan karakteristik pada rekursi non-homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu merangkum alur 4 langkah penyelesaian rekursi memakai fungsi pembangkit.</p>
  <h4>Poin bahasan</h4><p>Empat langkah baku: konversi ke $A(x)$, isolasi $A(x)$, dekomposisi pecahan parsial, baca $[x^n]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari metode karakteristik yang memisahkan solusi homogen dan khusus, metode fungsi pembangkit otomatis menyatukan kondisi awal dan suku non-homogen ke dalam satu persamaan $A(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih metode fungsi pembangkit saat suku non-homogen berbentuk deret standar atau kondisi awal sudah tersedia. 2) Ikuti urutan 4 langkah hingga diperoleh $[x^n]$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $a_n = 2a_{n-1} + 1$, kondisi awal $a_0 = 0$ langsung masuk pada langkah pertama tanpa perlu mencari konstanta homogen di akhir. <strong>Latihan:</strong> Sebutkan empat langkah berurutan untuk menyelesaikan relasi rekurensi dengan fungsi pembangkit biasa. <strong>Kunci:</strong> (1) Kalikan rekursi dengan $x^n$ dan jumlahkan, (2) nyatakan dan isolasi $A(x)$, (3) uraikan ke bentuk pecahan parsial/deret baku, (4) baca $[x^n]$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan metodologis yang dipraktikkan lebih dalam pada Bab 17 (Gabungan rekursi dan fungsi pembangkit). <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dengan Bab 10 (Mengekstrak koefisien) dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi pembangkit selalu lebih singkat dari metode karakteristik untuk rekursi homogen orde 2 sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsip penyelesaian rekursi berbasis fungsi pembangkit yang memuat persamaan awal, $A(x)$, dan rumus eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendokumentasikan satu proses penyelesaian rekursi lengkap secara terstruktur dan mudah diaudit.</p>
  <h4>Poin bahasan</h4><p>Format catatan: relasi & kondisi awal, bentuk $A(x)$, dekomposisi parsial, rumus $a_n$, dan uji 3 suku awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan penyelesaian rekursi harus mencantumkan domain berlaku (misal $n \ge 0$) dan verifikasi nilai $a_0, a_1, a_2$ terhadap rekursi asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis kembali rekursi beserta $a_0$. 2) Tulis hasil isolasi $A(x)$. 3) Tulis bentuk pecahan parsial dan $a_n$. 4) Tambahkan satu baris verifikasi suku awal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh: '$a_n=2a_{n-1}+1, a_0=0 \Rightarrow A(x)=\frac{x}{(1-x)(1-2x)} = \frac{1}{1-2x}-\frac{1}{1-x} \Rightarrow a_n=2^n-1$ (cek: $0,1,3,7$).' <strong>Latihan:</strong> Buat catatan ringkas penyelesaian untuk $a_n = 4a_{n-1}$ ($n \ge 1, a_0 = 3$). <strong>Kunci:</strong> $a_n=4a_{n-1}, a_0=3 \Rightarrow A(x)-3=4xA(x) \Rightarrow A(x)=\frac{3}{1-4x} \Rightarrow a_n=3\cdot 4^n$ (cek: $3, 12, 48$).</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi standar untuk latihan rekursi Bab 9 dan Bab 17. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan menjadi pengantar menuju Bab 10 (Mengekstrak koefisien).</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan nilai batas indeks $n$ pada catatan rekursi sehingga $\sum$ dimulai dari indeks keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mengekstrak Koefisien</h2></summary>
<p><strong>Catatan:</strong> Menghimpun teknik sistematis untuk membaca koefisien $[x^n]A(x)$ dari bentuk rasional, pecahan parsial, dan deret produk.</p>
  <details>
  <summary><h3>A. Membaca koefisien deret</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan $[x^n](x^k A(x)) = [x^{n-k}]A(x)$ dan sifat linearitas pada ekspresi gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyederhanakan ekstraksi koefisien yang melibatkan faktor penggeser $x^k$ dan konstanta pengali.</p>
  <h4>Poin bahasan</h4><p>Aturan pergeseran indeks; aturan penskalaan $A(rx)$; aturan substitusi $A(x^d)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A(x) = \sum_{n=0}^{\infty} a_n x^n$ berlaku: $[x^n](x^k A(x)) = a_{n-k}$ (dan $0$ jika $n \lt k$), $[x^n]A(rx) = r^n a_n$, serta $[x^n]A(x^d) = a_{n/d}$ jika $d \mid n$ ($0$ selainnya).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik keluar faktor konstanta dan pangkat $x^k$. 2) Kurangi indeks target menjadi $m = n - k$. 3) Bila $m \lt 0$, jawab $0$. 4) Terapkan aturan skala atau loncatan bila ada $rx$ atau $x^d$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk mencari $[x^7]\frac{3x^2}{1 - 2x}$: tarik $3x^2$ sehingga menjadi $3[x^5]\frac{1}{1-2x} = 3 \cdot 2^5 = 96$. <strong>Latihan:</strong> Hitung $[x^8]$ dari $A(x) = \frac{5x^2}{1 - 3x^2}$. <strong>Kunci:</strong> Tarik $5x^2$: $5[x^6]\frac{1}{1-3x^2}$. Karena $6/2 = 3$, hasilnya $5 \cdot 3^3 = 5 \cdot 27 = 135$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk aturan aljabar ekstraksi koefisien dasar; ekspansi Taylor/Maclaurin berbasis turunan dibahas di Calculus Buku 30. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1C dan Bab 9 ke ekstraksi bentuk tertutup yang lebih kompleks.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $r$ dengan pangkat $n$ awal bukan pangkat $m = n - k$ setelah menarik $x^k$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak koefisien $[x^n]$ dari pecahan rasional dengan dua faktor linear berbeda maupun satu faktor berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggunakan dekomposisi pecahan parsial untuk membaca $[x^n]$ secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\frac{P(x)}{(1-r_1 x)(1-r_2 x)}$; faktor kuadrat $(1-rx)^2$; kombinasi dengan rumus binomial negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A(x) = \frac{c_1}{1-r_1 x} + \frac{c_2}{(1-r_2 x)^2}$, maka $[x^n]A(x) = c_1 r_1^n + c_2 (n+1) r_2^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Faktorkan penyebut ke bentuk $(1 - r_i x)^{m_i}$. 2) Susun persamaan pecahan parsial dengan konstanta tak diketahui. 3) Cari konstanta dengan substitusi nilai $x$ yang meniadakan penyebut lain. 4) Ekstrak $[x^n]$ tiap suku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $\frac{1}{(1-x)(1-2x)} = \frac{2}{1-2x} - \frac{1}{1-x}$: $[x^n] = 2^{n+1} - 1$. <strong>Latihan:</strong> Tentukan $[x^n]$ dari $A(x) = \frac{1}{(1-x)^2(1-2x)}$ dengan dekomposisi $\frac{A}{1-x} + \frac{B}{(1-x)^2} + \frac{C}{1-2x}$. <strong>Kunci:</strong> Nilai $C=4$ (uji $x=1/2$), $B=-1$ (uji $x=1$), dan $A=-2$ (uji $x=0$: $-2-1+4=1$). Jadi $[x^n] = 4 \cdot 2^n - (n+1) - 2 = 2^{n+2} - n - 3$ (cek $n=0$: $4-3=1$, $n=1$: $8-4=4$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada penyebut rasional yang terfaktor linear di atas bilangan real. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4A dan Bab 7A pada perhitungan koefisien pecahan parsial.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{B}{1-x}$ saja untuk faktor berulang $(1-x)^2$ tanpa menyertakan suku $\frac{B}{(1-x)^2}$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rumus $[x^n]$ hasil ekstraksi menggunakan minimal tiga nilai kecil ($n=0, 1, 2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonfirmasi kebenaran koefisien pecahan parsial sebelum mengklaim rumus eksplisit selesai.</p>
  <h4>Poin bahasan</h4><p>Uji $x=0$ pada identitas pecahan parsial; perbandingan nilai $n=0, 1, 2$ terhadap pembagian panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil ekstraksi $[x^n] = f(n)$ konsisten jika nilai $f(0), f(1), f(2)$ sama persis dengan koefisien $x^0, x^1, x^2$ dari pembagian panjang $P(x) / Q(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $f(0), f(1), f(2)$ dari rumus eksplisit. 2) Cari 3 suku awal dari $\frac{P(x)}{Q(x)}$ secara langsung (misal perkalian deret). 3) Pastikan ketiga nilai cocok seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh Bab 10B, $\frac{1}{(1-x)^2(1-2x)} = (1+2x+3x^2+\dots)(1+2x+4x^2+\dots) = 1 + 4x + 11x^2 + \dots$. Rumus $2^{n+2}-n-3$ memberi $n=0:1, n=1:4, n=2:11$. Cocok. <strong>Latihan:</strong> Uji kebenaran klaim $[x^n]\frac{1+x}{(1-x)^2} = 2n + 1$ pada $n=0, 1, 2, 3$. <strong>Kunci:</strong> Ekspansi $(1+x)(1+2x+3x^2+4x^3+\dots) = 1 + 3x + 5x^2 + 7x^3 + \dots$. Rumus $2n+1$ memberi $1, 3, 5, 7$. Benar.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi berbasis koefisien awal untuk deteksi cepat kesalahan konstanta pecahan parsial. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10B sebelum merangkum strategi di Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek $n=0$ sehingga salah hitung pada koefisien pangkat $(1-rx)^2$ lolos tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pohon keputusan pemilihan teknik ekstraksi koefisien berdasarkan bentuk $A(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih teknik tercepat: rumus langsung, binomial negatif, geser indeks, atau pecahan parsial.</p>
  <h4>Poin bahasan</h4><p>Pemetaan bentuk ke metode: $\frac{c}{1-rx}$ (langsung), $\frac{x^S}{(1-x)^k}$ (binomial negatif), $\frac{P(x)}{(1-r_1 x)(1-r_2 x)}$ (pecahan parsial).</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi ekstraksi optimal menyederhanakan ekspresi terlebih dahulu (normalisasi dan tarik keluar $x^k$) sebelum menerapkan identitas tabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah bentuknya sudah ada di tabel dasar. 2) Jika berupa produk polinom dengan $(1-x)^{-k}$, ekspansi polinom pembilang lalu jumlahkan. 3) Jika berupa rasio faktor linear berbeda/berulang, pakai pecahan parsial.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $[x^5]\frac{1+x^2}{(1-x)^3}$, jauh lebih cepat menulis $\binom{7}{2}+\binom{5}{2}=21+10=31$ daripada melakukan pecahan parsial. <strong>Latihan:</strong> Pilih metode paling efisien untuk menghitung $[x^6]\frac{1-x^4}{(1-x)^3}$ lalu tentukan nilainya. <strong>Kunci:</strong> Gunakan linearitas langsung: $[x^6](1-x)^{-3} - [x^2](1-x)^{-3} = \binom{8}{2} - \binom{4}{2} = 28 - 6 = 22$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan strategi ekstraksi untuk fungsi rasional dasar dan produk polinom sederhana. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk merangkum Tabel Dasar pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pecahan parsial pada bentuk $\frac{P(x)}{(1-x)^k}$ padahal ekspansi pembilang jauh lebih sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Latihan dua arah: menyusun fungsi pembangkit dari rumus $[x^n]$ yang diberikan dan mengekstraknya kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu berpindah lancar antara rumus eksplisit barisan dan bentuk tertutup pecahan rasional.</p>
  <h4>Poin bahasan</h4><p>Sintesis $a_n = c_1 r_1^n + c_2 (n+1)$; penggabungan suku pergeseran; audit nilai awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembangkit dari $a_n = c_1 r_1^n + c_2 (n+1) r_2^n$ adalah $A(x) = \frac{c_1}{1-r_1 x} + \frac{c_2}{(1-r_2 x)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan suku-suku $a_n$ ke bentuk baku ($r^n$, $n+1$, dll.). 2) Ganti tiap komponen dengan fungsi pembangkitnya. 3) Verifikasi 2 suku awal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $a_n = 3(n+1) + 2^n$ memiliki fungsi pembangkit $A(x) = \frac{3}{(1-x)^2} + \frac{1}{1-2x}$. <strong>Latihan:</strong> Susun fungsi pembangkit biasa untuk barisan $a_n = n + 2 \cdot 3^n$ ($n \ge 0$). <strong>Kunci:</strong> Karena $n$ memiliki fungsi pembangkit $\frac{x}{(1-x)^2}$, maka $A(x) = \frac{x}{(1-x)^2} + \frac{2}{1-3x}$ (cek $n=0$: $2$, $n=1$: $7$).</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk kombinasi suku polinom berderajat rendah dan geometri. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 10A–D menuju Bab 11 (Tabel fungsi pembangkit dasar).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{1}{(1-x)^2}$ untuk $a_n = n$, padahal $\frac{1}{(1-x)^2}$ membangkitkan $n+1$ (geser satu indeks).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit ketepatan perhitungan $[x^n]$ pada ekspresi gabungan yang memuat penggeser $x^k$ dan skala $rx$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengidentifikasi kesalahan pergeseran indeks atau skala pada hasil ekstraksi.</p>
  <h4>Poin bahasan</h4><p>Cek urutan operasi (tarik $x^k$ sebelum skala); cek indeks negatif bernilai $0$; verifikasi contoh kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\frac{c x^k}{(1 - rx)^m}$, koefisien $[x^n]$ adalah $0$ jika $n \lt k$, dan bernilai $c r^{n-k} \binom{n-k+m-1}{m-1}$ jika $n \ge k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $n \ge k$. 2) Hitung $j = n - k$. 3) Evaluasi $c \cdot r^j \cdot \binom{j+m-1}{m-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\frac{2x}{(1-3x)^2}$ untuk $n=3$: $j = 3-1 = 2$, maka $[x^3] = 2 \cdot 3^2 \cdot \binom{3}{1} = 2 \cdot 9 \cdot 3 = 54$. <strong>Latihan:</strong> Hitung $[x^4]$ dari $A(x) = \frac{x^2}{(1-2x)^3}$. <strong>Kunci:</strong> $j = 4 - 2 = 2, m = 3, r = 2$: $[x^4] = 2^2 \cdot \binom{2+3-1}{2} = 4 \cdot \binom{4}{2} = 4 \cdot 6 = 24$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit bentuk tunggal $\frac{c x^k}{(1-rx)^m}$. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan dipakai ulang pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Memakai $r^n$ alih-alih $r^{n-k}$ setelah menarik faktor $x^k$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel Fungsi Pembangkit Dasar</h2></summary>
<p><strong>Catatan:</strong> Menyusun referensi ringkas pasangan barisan, fungsi pembangkit tertutup, dan rumus koefisien $[x^n]$ yang paling sering dipakai.</p>
  <details>
  <summary><h3>A. Kolom barisan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan daftar barisan kanonik yang wajib masuk dalam tabel rujukan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengklasifikasikan barisan diskrit standar menurut pola pertumbuhannya (konstan, geometri, binomial, segitiga).</p>
  <h4>Poin bahasan</h4><p>Pengelompokan barisan: indikator/konstan, geometri, polinom kecil ($n, n+1, \binom{n}{k}$), dan binomial berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar barisan inti untuk penghitungan diskrit mencakup: $(1,1,1,\dots)$, $(r^n)$, $(n+1)$, $(n)$, $\binom{n+k-1}{k-1}$, dan $\binom{m}{n}$ ($0 \le n \le m$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan barisan dari yang paling dasar (konstan) hingga binomial negatif. 2) Tuliskan minimal 4 suku awal dan rumus eksplisit $a_n$ dengan syarat indeks $n \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan segitiga $(1, 3, 6, 10, \dots)$ ditulis sebagai $a_n = \binom{n+2}{2}$ untuk $n \ge 0$. <strong>Latihan:</strong> Tuliskan rumus eksplisit $a_n$ ($n \ge 0$) untuk barisan $(0, 1, 2, 3, 4, \dots)$ dan $(1, 2, 4, 8, \dots)$. <strong>Kunci:</strong> $(0, 1, 2, 3, 4, \dots) \to a_n = n$; $(1, 2, 4, 8, \dots) \to a_n = 2^n$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan fungsi pembangkit eksponensial (EGF) maupun fungsi pembangkit momen (Probabilitas Buku 16). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh barisan dari Bab 1–8 menjadi satu referensi terstruktur.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus $a_n$ mulai dari $n=1$ di dalam tabel yang standarnya mulai dari $n=0$.</p>
  </details>
  <details>
  <summary><h3>B. Kolom deret</h3></summary>
  <p><strong>Catatan:</strong> Memasangkan setiap barisan kanonik dengan deret pangkat formal dan bentuk tertutup bakunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu melengkapi kolom bentuk tertutup dari tabel fungsi pembangkit dasar dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Bentuk $(1+x)^m$, $\frac{1}{1-x}$, $\frac{1}{1-rx}$, $\frac{1}{(1-x)^k}$, $\frac{x}{(1-x)^2}$, dan $\frac{1}{1-x^d}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuh identitas inti: $(1+x)^m \leftrightarrow \binom{m}{n}$; $\frac{1}{1-rx} \leftrightarrow r^n$; $\frac{1}{(1-x)^k} \leftrightarrow \binom{n+k-1}{k-1}$; $\frac{1}{(1-rx)^k} \leftrightarrow r^n \binom{n+k-1}{k-1}$; $\frac{x}{(1-x)^2} \leftrightarrow n$; $\frac{1}{1-x^d} \leftrightarrow [d \mid n]$; $\frac{1-x^{m+1}}{1-x} \leftrightarrow [0 \le n \le m]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cantumkan bentuk deret $\sum a_n x^n$ di kolom tengah. 2) Cantumkan bentuk tertutup ternormalisasi di kolom kanan. 3) Tambahkan keterangan indeks mulai jika tidak dari $n=0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Entri binomial berhingga: $(1+x)^m = \sum_{n=0}^{m} \binom{m}{n} x^n$ dengan $[x^n] = 0$ untuk $n \gt m$. <strong>Latihan:</strong> Pasangkan bentuk tertutup untuk barisan $a_n = (n+1) 2^n$ dan barisan $a_n = 1$ bagi $n$ kelipatan $3$ ($0$ selainnya). <strong>Kunci:</strong> $a_n = (n+1)2^n \leftrightarrow \frac{1}{(1-2x)^2}$; indikator kelipatan $3 \leftrightarrow \frac{1}{1-x^3}$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk fungsi pembangkit biasa dasar; bentuk lanjut seperti bilangan Catalan/logaritma di luar cakupan tabel pemula ini. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung bagi Bab 11A dan rujukan utama Bab 12–18.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara $\frac{1}{(1-x)^2}$ (untuk $n+1$) dan $\frac{x}{(1-x)^2}$ (untuk $n$).</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan pengisian satu baris tabel secara lengkap mulai dari barisan hingga verifikasi koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengisi minimal dua baris tabel baru dengan menurunkan bentuk tertutupnya terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Pengisian lengkap: barisan, deret, bentuk tertutup, syarat indeks, dan satu uji nilai $n=3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris baru yang ditambahkan ke tabel dasar wajib menyertakan pembuktian singkat atau substitusi dari baris sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari entri dasar (misal $\frac{1}{1-x}$). 2) Terapkan substitusi atau pergeseran untuk mendapat entri baru. 3) Verifikasi dengan menghitung $[x^3]$ dari kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mengisi baris $a_n = (-1)^n (n+1)$: substitusi $x \to -x$ pada $\frac{1}{(1-x)^2}$ menghasilkan $\frac{1}{(1+x)^2}$ (uji $n=3$: $-4$). <strong>Latihan:</strong> Lengkapi baris tabel untuk $a_n = 2^n$ bagi $n \ge 1$ (dan $a_0 = 0$) beserta uji pada $n=3$. <strong>Kunci:</strong> Barisan: $(0, 2, 4, 8, \dots)$ | Bentuk tertutup: $\frac{2x}{1-2x}$ | Uji $n=3$: $[x^3] = 2 \cdot 2^{3-1} = 8$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pengisian baris turunan sederhana (1 langkah dari tabel dasar). <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemakaian tabel sebagai alat kerja aktif pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan bentuk tertutup hasil hafalan tanpa melakukan satu uji substitusi $n$ kecil.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit konsistensi seluruh entri tabel rujukan dasar agar bebas dari salah tanda atau salah indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguji baris mana pun di dalam tabel dengan mencocokkan nilai $a_0, a_1, a_2$ dan rasio suku.</p>
  <h4>Poin bahasan</h4><p>Uji $n=0$ (suku konstanta); uji tanda berganti; uji $x=0$ pada pecahan rasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap baris $a_n \leftrightarrow A(x)$ dalam tabel, wajib berlaku $A(0) = a_0$ serta $[x^1]A(x) = a_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan $x=0$ ke bentuk tertutup dan pastikan sama dengan $a_0$. 2) Hitung suku $x^1$ dan $x^2$ secara aljabar. 3) Koreksi segera bila ada perbedaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Cek baris $a_n = n \leftrightarrow \frac{x}{(1-x)^2}$: $A(0) = 0 = a_0$, dan $x(1+2x+3x^2+\dots) = x + 2x^2 + 3x^3 + \dots$. <strong>Latihan:</strong> Temukan kesalahan pada entri tabel berikut: $a_n = 3^n \leftrightarrow \frac{3}{1-3x}$. <strong>Kunci:</strong> Saat $x=0$, $\frac{3}{1-3x}$ bernilai $3$, padahal $a_0 = 3^0 = 1$. Bentuk yang benar adalah $\frac{1}{1-3x}$.</p>
  <h4>Batas Cakupan</h4><p>Audit terfokus pada tabel dasar fungsi pembangkit biasa. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan rujukan sebelum melangkah ke Bab 12 (Kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan faktor pengali tambahan di pembilang yang sebenarnya sudah terserap oleh $r^0 = 1$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Latihan cepat memilih baris tabel yang tepat dan membaca koefisien $[x^n]$ secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjawab soal pembacaan koefisien memakai tabel dasar tanpa mengulang derivasi dari awal.</p>
  <h4>Poin bahasan</h4><p>Pencocokan pola $A(x)$ ke tabel; evaluasi $[x^n]$ dengan substitusi nilai $n, r, k, m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan tabel dasar, evaluasi $[x^n]$ menjadi operasi substitusi parameter langsung: misalnya $[x^n]\frac{1}{(1-rx)^k} = r^n \binom{n+k-1}{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kenali bentuk struktur $A(x)$. 2) Baca parameter ($r, k, m, d$). 3) Substitusikan ke rumus koefisien pada tabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari $\frac{1}{(1-2x)^3}$ ($r=2, k=3$): $[x^2] = 2^2 \binom{2+3-1}{2} = 4 \cdot 6 = 24$. <strong>Latihan:</strong> Gunakan tabel dasar untuk menghitung $[x^3]$ dari $A(x) = \frac{1}{(1+x)^3}$. <strong>Kunci:</strong> Parameter $r=-1, k=3$: $[x^3] = (-1)^3 \binom{3+3-1}{2} = -1 \cdot \binom{5}{2} = -10$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan entri yang tercantum dalam tabel dasar Bab 11. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mempersiapkan identifikasi jebakan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan tanda $(-1)^n$ ketika menggunakan rumus $\frac{1}{(1+x)^k}$ (yakni $r=-1$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Fungsi Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Membedah kesalahan yang paling sering terjadi saat menyusun, mengalikan, dan membatasi fungsi pembangkit biasa.</p>
  <details>
  <summary><h3>A. Salah indeks awal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesalahan pergeseran indeks akibat mengira barisan selalu dimulai dari $a_1$ alih-alih $a_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali dan memperbaiki selisih satu indeks antara barisan dan deret pangkat $x^n$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan $\sum_{n=0}^{\infty}$ vs $\sum_{n=1}^{\infty}$; kesalahan pada $a_0$ saat mengonversi rekursi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada deret biasa $A(x) = \sum_{n=0}^{\infty} a_n x^n$, suku konstanta selalu $a_0$, sedangkan jumlah mulai $n=1$ adalah $A(x) - a_0$, bukan $A(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selalu tulis eksplisit $n=0$ pada baris pertama. 2) Bila soal mulai dari $n=1$, tetapkan $a_0 = 0$ secara eksplisit. 3) Cek $[x^0]A(x)$ dan $[x^1]A(x)$ di setiap langkah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $a_n = 1$ untuk $n \ge 1$ (dan $a_0=0$), maka $A(x) = \frac{x}{1-x}$, bukan $\frac{1}{1-x}$. <strong>Latihan:</strong> Seorang siswa menulis $\sum_{n=1}^{\infty} 2^n x^n = \frac{1}{1-2x}$. Jelaskan kesalahannya dan tulis bentuk yang benar. <strong>Kunci:</strong> Ruas kiri tidak memuat suku $n=0$ yaitu $2^0 x^0 = 1$. Bentuk benar adalah $\frac{1}{1-2x} - 1 = \frac{2x}{1-2x}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesalahan indeks awal $n=0$ vs $n=1$ dalam deret biasa. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Mengulas kembali kewaspadaan dari Bab 1A, Bab 2D, dan Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sum_{n=1}^{\infty} a_n x^n = A(x)$ saat mengonversi relasi rekurensi sehingga kondisi awal hilang.</p>
  </details>
  <details>
  <summary><h3>B. Salah mengalikan deret</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kekeliruan perkalian suku demi suku ($a_n b_n$) dan kehilangan suku silang saat mengalikan dua deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menemukan suku silang yang hilang ketika mengalikan dua fungsi pembangkit.</p>
  <h4>Poin bahasan</h4><p>Kesalahan $c_n = a_n b_n$; melupakan pasangan $(k, n-k)$; salah tanda pada ekspansi $(1-x^m)(1-x^p)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum, $[x^n](A(x)B(x)) = \sum_{k=0}^{n} a_k b_{n-k} \ne a_n b_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan tabel perkalian atau daftar pasangan $(k, j)$ dengan $k+j=n$. 2) Uji hasil kali polinom dengan $x=1$ ($C(1)=A(1)B(1)$). 3) Pastikan semua tanda positif/negatif ikut dikalikan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $(1 + x)(1 + x) = 1 + 2x + x^2$, bukan $1 + x^2$ (suku silang $x\cdot 1 + 1\cdot x = 2x$ wajib ada). <strong>Latihan:</strong> Temukan kesalahan pada perkalian $(1 - x^2)(1 - x^3) = 1 - x^2 - x^3 - x^5$ dan perbaiki. <strong>Kunci:</strong> Hasil $(-x^2)(-x^3)$ bernilai $+x^5$, bukan $-x^5$. Bentuk benar adalah $1 - x^2 - x^3 + x^5$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk kesalahan aljabar perkalian dua deret pangkat biasa. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 5A–C dan Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien $x^5$ hanya muncul dari $x^2 \cdot x^3$ tanpa memperhatikan tanda negatif keduanya.</p>
  </details>
  <details>
  <summary><h3>C. Lupa pembatasan</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan ketika batas atas maksimum atau syarat kelipatan diabaikan dalam penyusunan faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa apakah setiap syarat verbal pada soal sudah terwakili sebagai eksponen atau pembilang faktor.</p>
  <h4>Poin bahasan</h4><p>Lupa batas atas ($1 - x^{m+1}$); lupa batas bawah ($x^a$); lupa syarat genap/ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengganti faktor berbatas $\frac{1-x^{m+1}}{1-x}$ dengan $\frac{1}{1-x}$ akan melebih-hitung semua konfigurasi yang memakai lebih dari $m$ objek.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca ulang soal dan tandai semua kata kunci pembatas ('maksimal', 'minimal', 'genap', 'ganjil', 'kelipatan'). 2) Cocokkan satu per satu ke faktor fungsi pembangkit. 3) Cek apakah eksponen terkecil dan terbesar tiap faktor masuk akal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Soal memilih $0$–$2$ apel dan $0$–$5$ jeruk tidak boleh memakai $\frac{1}{(1-x)^2}$; wajib memakai $(1+x+x^2)(1+x+\dots+x^5)$. <strong>Latihan:</strong> Dalam soal membagikan $5$ buku ke $2$ anak dengan maksimal $3$ buku per anak, berapa kelebihan hitungan jika memakai $\frac{1}{(1-x)^2}$? <strong>Kunci:</strong> Tanpa batas: $[x^5](1-x)^{-2} = 6$. Dengan batas: $(1-x^4)^2/(1-x)^2 \Rightarrow [x^5] = 6 - 2(2) = 2$. Kelebihan hitungan adalah $4$ cara (yang melanggar $e_1 \ge 4$ atau $e_2 \ge 4$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit syarat pembatasan model pemilihan. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 6–8 sebelum memasuki latihan Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Menulis batas atas $m$ menjadi $(1-x^m)$ alih-alih $(1-x^{m+1})$ sehingga nilai tepat $m$ ikut terbuang.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa perbaikan 4 tahap ketika jawaban fungsi pembangkit terasa tidak masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendiagnosis sumber kesalahan (indeks, faktor, ekspansi, atau ekstraksi) secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa: (1) definisi $a_0$, (2) eksponen tiap faktor, (3) tanda ekspansi, (4) uji kasus kecil manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan model dapat dipisahkan dari kesalahan hitung dengan mencocokkan hasil fungsi pembangkit terhadap pencacahan manual untuk $n$ paling kecil yang tidak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa kembali arti variabel $n$ dan indeks awal $n=0$. 2) Uji eksponen terkecil dan terbesar tiap faktor. 3) Periksa tanda saat mengekspansi pembilang atau memecah pecahan parsial. 4) Bandingkan 2–3 nilai kecil dengan pencacahan langsung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila hasil hitungan soal pemilihan bernilai negatif atau pecahan, pasti ada kesalahan tanda ekspansi atau suku batas $p \le n$ yang terlewat. <strong>Latihan:</strong> Seseorang mendapat jawaban $-2$ untuk banyak cara membagikan $4$ kue ke $2$ anak (maksimal $2$ kue per anak). Langkah perbaikan mana yang langsung menemukan bugnya? <strong>Kunci:</strong> Uji kasus kecil dan periksa faktor pembatas: $[x^4](1+x+x^2)^2 = 1$ (yaitu $(2,2)$). Hasil $-2$ menunjukkan tanda suku $+x^6$ atau salah koefisien pada $(1-x^3)^2 = 1 - 2x^3 + x^6$ (seharusnya $5 - 2\cdot 2 = 1$).</p>
  <h4>Batas Cakupan</h4><p>Prosedur debugging manual untuk soal fungsi pembangkit tingkat dasar hingga menengah. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori Bab 1–11 menuju rangkaian latihan Bab 13–18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengulang seluruh hitungan dari awal tanpa menguji dulu di tahap mana nilai mulai menyimpang.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pencatatan kesalahan yang pernah ditemukan beserta perbaikannya sebagai bahan evaluasi mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuat entri log kesalahan yang berisi kekeliruan awal, penyebab, dan bentuk yang benar.</p>
  <h4>Poin bahasan</h4><p>Format catatan: jenis kesalahan (indeks/perkalian/batas), contoh salah, koreksi, dan cara mencegah ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan evaluasi kesalahan yang baik mendokumentasikan satu pemicu uji cepat (misalnya $A(0)=a_0$ atau $G(1)$) agar kesalahan serupa tidak terulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis kembali kesalahan yang terjadi. 2) Identifikasi kategorinya (Bab 12A–C). 3) Tulis versi yang benar dan satu uji verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Entri log: 'Kategori: Lupa pembatas. Salah: pakai $(1-x)^{-2}$ untuk $0 \le e_i \le 3$. Benar: $(1-x^4)^2(1-x)^{-2}$. Uji: cek $[x^7]=0$.' <strong>Latihan:</strong> Tulis satu entri log perbaikan untuk kesalahan mengekstrak $[x^3](1-x)^{-2} = 3$. <strong>Kunci:</strong> Kategori: Salah indeks. Salah: mengira $[x^n](1-x)^{-2}=n$. Benar: $[x^n](1-x)^{-2}=n+1 \Rightarrow [x^3]=4$. Uji: $n=0$ memberi $1$.</p>
  <h4>Batas Cakupan</h4><p>Menutup bab kesalahan umum sebelum memasuki blok latihan penuh. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12 ke Bab 13 (Latihan menyusun deret) dan Bab 14 (Latihan perkalian deret).</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat jawaban akhir yang benar tanpa menyebut akar kesalahan sebelumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Menyusun Deret</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertingkat menyusun fungsi pembangkit dari barisan angka, syarat pembatasan, dan kasus campuran.</p>
  <details>
  <summary><h3>A. Soal barisan</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengonversi barisan eksplisit dan rumus suku ke-$n$ menjadi fungsi pembangkit bentuk tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun fungsi pembangkit biasa dari lima jenis barisan standar secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4><p>Barisan konstan; geometri; berganti tanda; loncatan genap/ganjil; kombinasi linear dua barisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi barisan ke $A(x)$ memetakan langsung aturan $a_n$ ke deret baku $\frac{c}{1-rx}$, $\frac{x^k}{1-x^d}$, dan kombinasinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa suku awal $a_0$ dan pola suku berikutnya. 2) Pecah menjadi komponen dasar bila campuran. 3) Tulis $A(x)$ dan cek ulang untuk $n=0, 1, 2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $(3, 3, 3, 3, \dots) \to \frac{3}{1-x}$; barisan $(1, 0, 2, 0, 4, 0, \dots) \to \frac{1}{1-2x^2}$. <strong>Latihan:</strong> Susun fungsi pembangkit biasa untuk barisan $(0, 1, 3, 9, 27, \dots)$. <strong>Kunci:</strong> $a_0 = 0$ dan untuk $n \ge 1$, $a_n = 3^{n-1}$. Maka $A(x) = \frac{x}{1-3x}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada soal barisan eksplisit tanpa narasi objek nyata. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Latihan terapan dari Bab 1–4 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan faktor $x$ di pembilang ketika suku ke-0 bernilai $0$ dan pola mulai di $n=1$.</p>
  </details>
  <details>
  <summary><h3>B. Soal pembatasan</h3></summary>
  <p><strong>Catatan:</strong> Latihan menerjemahkan berbagai syarat batas bawah, batas atas, dan paritas menjadi faktor fungsi pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membentuk produk $G(x)$ yang tepat untuk soal pemilihan berbatas multi-variabel.</p>
  <h4>Poin bahasan</h4><p>Rentang $[a_i, b_i]$; bilangan genap/ganjil; kelipatan $d$; kombinasi batas bawah dan atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap variabel dengan kendala domain $D_i \subseteq \mathbb{Z}_{\ge 0}$ menyumbang faktor $F_i(x) = \sum_{e \in D_i} x^e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan himpunan nilai sah $D_i$ tiap variabel. 2) Nyatakan $F_i(x)$ dalam bentuk ringkas (polinom atau $\frac{x^a}{1-x^d}$). 3) Kalikan seluruh $F_i(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $e_1$ genap ($\ge 0$), $e_2$ ganjil ($\ge 1$), dan $e_3 \in \{0, 1, 2\}$ memberi $G(x) = \frac{1}{1-x^2} \cdot \frac{x}{1-x^2} \cdot (1+x+x^2)$. <strong>Latihan:</strong> Susun fungsi pembangkit untuk $e_1 + e_2 + e_3 = n$ dengan $e_1 \in \{1,2,3\}$, $e_2$ kelipatan $3$ ($\ge 0$), dan $e_3 \ge 2$. <strong>Kunci:</strong> $G(x) = (x + x^2 + x^3) \cdot \frac{1}{1-x^3} \cdot \frac{x^2}{1-x} = \frac{x^3(1-x^3)}{(1-x)(1-x^3)(1-x)} = \frac{x^3}{(1-x)^2}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tahap penyusunan $G(x)$ dan penyederhanaan pembilang-penyebut. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6–8 secara terpadu sebelum Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Tidak memperhatikan bahwa faktor $(1-x^3)$ pada pembilang dan penyebut dapat saling mencoret secara aljabar.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan gabungan yang memadukan penyusunan deret, penyederhanaan pecahan, dan pembacaan koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyelesaikan satu soal lengkap dari deskripsi kendala hingga nilai angka $[x^n]$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi faktor; penyederhanaan aljabar; ekstraksi $[x^n]$; verifikasi kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyederhanaan aljabar seperti $\frac{1-x^3}{1-x^3} = 1$ sah dilakukan pada deret pangkat formal asalkan faktor yang dicoret memiliki suku konstanta tak nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun seluruh faktor $G(x)$. 2) Sederhanakan faktor persekutuan yang mungkin. 3) Ekstrak $[x^n]$ memakai metode tercepat (Bab 10D).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal Bab 13B di atas, penyederhanaan langsung memberi $G(x) = \frac{x^3}{(1-x)^2}$, sehingga $[x^n] = n - 2$ untuk $n \ge 3$ ($0$ untuk $n \lt 3$). <strong>Latihan:</strong> Tentukan $[x^6]$ dari fungsi pembangkit soal Bab 13B tersebut dan cocokkan dengan satu daftar solusi manual. <strong>Kunci:</strong> $[x^6] = 6 - 2 = 4$. Empat solusi $(e_1,e_2,e_3)$: $(1,0,5), (2,0,4), (3,0,3), (1,3,2)$.</p>
  <h4>Batas Cakupan</h4><p>Soal campuran berdimensi 2–3 variabel agar tetap dapat diverifikasi manual. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13A–B menuju Bab 13D (Pembahasan).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan penyederhanaan faktor sehingga harus menghitung ekspansi yang jauh lebih panjang.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan langkah demi langkah bagi soal barisan, pembatasan, dan campuran lengkap dengan alasan tiap identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengevaluasi jawaban sendiri dengan mencocokkan struktur faktor dan penyederhanaannya.</p>
  <h4>Poin bahasan</h4><p>Alur pembahasan: daftar syarat $\to$ faktor $\to$ bentuk tertutup $\to$ verifikasi suku awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembahasan lengkap selalu menunjukkan alasan setiap penyederhanaan dan menyertakan minimal satu pencocokan numerik (kasus kecil atau substitusi $n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah tiap faktor awal sudah sesuai syarat. 2) Cek langkah aljabar penyederhanaan. 3) Bandingkan jawaban akhir $[x^n]$ dengan pencacahan langsung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pencoretan $(1-x^3)$ di Bab 13B, dijelaskan bahwa $(1+x+x^2)(1+x^3+x^6+\dots) = 1+x+x^2+x^3+\dots = \frac{1}{1-x}$ karena setiap bilangan bulat non-negatif unik ditulis $q \cdot 3 + r$ dengan $r \in \{0,1,2\}$. <strong>Latihan:</strong> Jelaskan secara singkat mengapa $(1 + x)(1 + x^2 + x^4 + \dots) = \frac{1}{1-x}$. <strong>Kunci:</strong> Karena setiap bilangan bulat non-negatif dapat ditulis secara unik sebagai jumlah satu bilangan genap ($0,2,4,\dots$) dan satu bilangan dari $\{0,1\}$. Secara aljabar, $(1+x)\frac{1}{1-x^2} = \frac{1+x}{(1-x)(1+x)} = \frac{1}{1-x}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada justifikasi kombinatorik dan aljabar sederhana dari penyederhanaan deret. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menambah pemahaman konseptual atas Bab 13A–C.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil pencoretan faktor secara mekanis tanpa memahami maknanya dalam representasi bilangan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Latihan tambahan menyusun deret pembangkit dengan variasi syarat kelipatan dan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyelesaikan dua variasi tambahan penyusunan deret tanpa bantuan tabel.</p>
  <h4>Poin bahasan</h4><p>Barisan bernilai nol pada indeks tertentu; kendala jumlah minimum yang berbeda tiap variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola kelipatan $d$ yang dimulai dari $a$ memiliki faktor $x^a + x^{a+d} + x^{a+2d} + \dots = \frac{x^a}{1-x^d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan nilai terkecil yang memenuhi ($a$). 2) Tentukan langkah kenaikan ($d$). 3) Tulis $\frac{x^a}{1-x^d}$ dan uji tiga nilai pertama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bilangan ganjil $\ge 3$ memiliki faktor $x^3 + x^5 + x^7 + \dots = \frac{x^3}{1-x^2}$. <strong>Latihan:</strong> Susun fungsi pembangkit untuk bilangan bulat positif yang bersisa $1$ saat dibagi $4$ ($1, 5, 9, 13, \dots$). <strong>Kunci:</strong> $a = 1, d = 4 \Rightarrow F(x) = \frac{x}{1 - x^4}$.</p>
  <h4>Batas Cakupan</h4><p>Latihan variasi mandiri untuk memantapkan konversi syarat ke deret. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Penguatan sebelum memasuki Bab 14 (Latihan perkalian deret).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{1}{1-x^4}$ sehingga ikut memuat $0$, padahal $0$ bersisa $0$ dibagi $4$.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit koefisien dari seluruh soal latihan Bab 13 untuk memastikan bebas kesalahan indeks maupun tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguji dua nilai indeks berbeda ($n$ kecil dan $n$ sedang) pada setiap deret hasil latihan.</p>
  <h4>Poin bahasan</h4><p>Substitusi nilai uji; pencocokan sisa bagi; verifikasi nilai $0$ di bawah batas bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\frac{x^a}{1-x^d}$, $[x^n] = 0$ apabila $n \lt a$ atau $d \nmid (n-a)$, dan bernilai $1$ selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu nilai $n \lt a$ (harus $0$). 2) Pilih satu nilai $n = a + md$ (harus $1$). 3) Pilih satu nilai di antara kelipatan (harus $0$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\frac{x}{1-x^4}$: $[x^0]=0, [x^1]=1, [x^3]=0, [x^5]=1, [x^9]=1$. <strong>Latihan:</strong> Uji koefisien $[x^4]$, $[x^7]$, dan $[x^{10}]$ pada $F(x) = \frac{x^3}{1-x^2}$. <strong>Kunci:</strong> $[x^4] = 0$ (genap), $[x^7] = 1$ (ganjil $\ge 3$), $[x^{10}] = 0$ (genap).</p>
  <h4>Batas Cakupan</h4><p>Audit cepat berbasis definisi indikator deret kelipatan. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka Bab 14 (Latihan perkalian deret).</p>
  <h4>Kesalahan umum</h4><p>Mengecek hanya $n=1$ atau $n=2$ padahal pola mulai di $n=3$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Perkalian Deret</h2></summary>
<p><strong>Catatan:</strong> Latihan berjenjang menghitung hasil kali dan koefisien $[x^n]$ dari dua, tiga, atau lebih faktor fungsi pembangkit.</p>
  <details>
  <summary><h3>A. Soal dua faktor</h3></summary>
  <p><strong>Catatan:</strong> Latihan perkalian dua polinom pendek dan satu faktor polinom dengan $(1-x)^{-k}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung seluruh suku maupun satu koefisien $[x^n]$ spesifik pada produk dua faktor.</p>
  <h4>Poin bahasan</h4><p>Konvolusi dua polinom; produk $P(x) \cdot \frac{1}{1-rx}$; pencocokan derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada produk dua faktor $P(x)Q(x)$, koefisien $[x^n]$ adalah jumlah $p_k q_{n-k}$ untuk semua pasangan eksponen $(k, n-k)$ yang muncul di kedua faktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan seluruh pangkat $x$ di $P(x)$ yang $\le n$. 2) Hitung pasangan $j = n - k$. 3) Ambil $q_j$, kalikan dengan $p_k$, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $[x^4](1+2x+x^3)(1+x+x^2+x^4)$: pasangan sah yang muncul di kedua faktor adalah $(0,4) \to 1\cdot 1$ dan $(3,1) \to 1\cdot 1$. Total $[x^4] = 1 + 1 = 2$. <strong>Latihan:</strong> Hitung $[x^4]$ dari produk $(1 + 3x + 2x^2)(2 + x + 4x^3)$. <strong>Kunci:</strong> Pasangan $(k, j)$ dengan $k+j=4$: $(1,3) \to 3\cdot 4 = 12$. (Karena $k=0 \to j=4$ tak ada di faktor kedua, $k=2 \to j=2$ tak ada.) Jadi $[x^4] = 12$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk produk dua faktor polinom berhingga. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung dari Bab 5 (Operasi perkalian deret).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $[x^4]$ pasti memuat pasangan $(0,4)$ atau $(2,2)$ tanpa memeriksa keberadaan suku di tiap faktor.</p>
  </details>
  <details>
  <summary><h3>B. Soal tiga faktor</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengalikan tiga faktor sekaligus baik berupa polinom maupun pecahan $\frac{1-x^m}{1-x}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengelompokkan tiga faktor secara efisien dan mengekstrak koefisien $[x^n]$.</p>
  <h4>Poin bahasan</h4><p>Sifat asosiatif $(F_1 F_2) F_3$; penyederhanaan faktor geometri berhingga; seleksi suku relevan $\le n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada produk tiga faktor $\frac{(1-x^a)(1-x^b)(1-x^c)}{(1-x)^3}$, ekspansi pembilang hanya perlu menyimpan suku berderajat $\le n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kalikan dua faktor pertama terlebih dahulu sambil membuang suku berderajat $\gt n$. 2) Kalikan hasilnya dengan faktor ketiga (buang lagi suku $\gt n$). 3) Terapkan $[x^{n-p}](1-x)^{-3}$ pada tiap suku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $[x^5]\frac{(1-x^2)(1-x^3)(1-x^4)}{(1-x)^3}$: pembilang $\le x^5$ adalah $1 - x^2 - x^3 - x^4 + x^5$. Maka $[x^5] = \binom{7}{2}-\binom{5}{2}-\binom{4}{2}-\binom{3}{2}+\binom{2}{2} = 21-10-6-3+1 = 3$. <strong>Latihan:</strong> Hitung $[x^4]$ dari $(1 + x + x^2)^3$. <strong>Kunci:</strong> Tulis sebagai $\frac{(1-x^3)^3}{(1-x)^3} = \frac{1 - 3x^3 + \dots}{(1-x)^3}$. Maka $[x^4] = \binom{6}{2} - 3\binom{3}{2} = 15 - 9 = 6$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada tiga faktor dengan pemangkasan pangkat $\gt n$. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan Bab 14A ke kasus multi-faktor Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mengekspansi seluruh suku berderajat tinggi yang lebih besar dari $n$ yang diminta.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan perkalian campuran antara polinom berhingga, $\frac{1}{1-x}$, dan $\frac{1}{1-x^2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyelesaikan ekstraksi $[x^n]$ dari produk yang memuat faktor loncatan berbeda.</p>
  <h4>Poin bahasan</h4><p>Perkalian $(1+x+x^2)\frac{1}{(1-x)(1-x^2)}$; konvolusi berurutan; pencocokan paritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat mengalikan $P(x)$ dengan $Q(x) = \sum q_j x^j$ (deret tak berhingga), $[x^n](P(x)Q(x)) = \sum_{k=0}^{\deg P} p_k q_{n-k}$ dengan $q_{n-k} = 0$ jika $n-k \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ekspansi suku-suku polinom pendek $P(x)$ terlebih dahulu. 2) Cari rumus koefisien $q_m$ untuk faktor tak berhingga $Q(x)$. 3) Jumlahkan $p_k q_{n-k}$ untuk tiap suku di $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $[x^5]\frac{1+x^2}{(1-x)(1-x^2)}$: di sini $q_m = \lfloor m/2 \rfloor + 1$ ($q_5=3, q_3=2$). Maka $[x^5] = q_5 + q_3 = 3 + 2 = 5$. <strong>Latihan:</strong> Hitung $[x^6]$ dari $\frac{1 + 2x^2}{(1 - x^2)^2}$. <strong>Kunci:</strong> Karena $\frac{1}{(1-x^2)^2} = \sum_{m=0}^{\infty} (m+1) x^{2m}$: untuk $x^6$ ($m=3$) koefisien $4$, untuk $x^4$ ($m=2$) koefisien $3$. Maka $[x^6] = 4 + 2(3) = 10$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk produk satu polinom pendek dengan satu deret berpola eksplisit. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 10A dan persiapan Bab 18 (Penukaran uang).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk $\frac{1}{(1-x^2)^2}$, koefisien $x^6$ adalah $3+1=4$, bukan $6+1=7$.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan terperinci soal perkalian dua faktor, tiga faktor, dan campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu meninjau keakuratan setiap langkah pemangkasan derajat dan perhitungan binomial.</p>
  <h4>Poin bahasan</h4><p>Pembandingan dua cara: ekspansi langsung vs bentuk rasional $(1-x^{m+1})/(1-x)$; verifikasi daftar kombinasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua metode berbeda (ekspansi polinom langsung dan bentuk rasional berpembilang $(1-x^{m+1})$) wajib menghasilkan nilai $[x^n]$ yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $[x^n]$ dengan metode utama. 2) Lakukan pemeriksaan silang memakai pencacahan manual untuk $n$ kecil. 3) Verifikasi seluruh tanda koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal Bab 14B $(1+x+x^2)^3$ untuk $n=4$: tripel $(e_1,e_2,e_3) \in \{0,1,2\}^3$ berjumlah $4$ adalah permutasi $(2,2,0)$ (3 cara) dan $(2,1,1)$ (3 cara). Total $6$ cara, cocok dengan $15-9=6$. <strong>Latihan:</strong> Buktikan bahwa $[x^5](1+x+x^2)^3 = 3$ dengan mendaftar seluruh tripel $(e_1,e_2,e_3) \in \{0,1,2\}^3$ yang berjumlah $5$. <strong>Kunci:</strong> Maksimum per elemen adalah $2$, sehingga hanya permutasi dari $(2,2,1)$ yang berjumlah $5$: $(2,2,1), (2,1,2), (1,2,2)$ (tepat $3$ cara).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada verifikasi silang aljabar dan kombinatorik. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 14A–C sebelum masuk ke soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan salah satu permutasi posisi saat melakukan verifikasi manual tripel $(e_1,e_2,e_3)$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat hasil perkalian deret melalui uji derajat maksimum, $C(1)$, dan satu nilai koefisien pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan tidak ada faktor pengali atau pangkat yang hilang pada hasil perkalian deret.</p>
  <h4>Poin bahasan</h4><p>Uji $C(1) = \prod F_i(1)$; uji $C(0) = \prod F_i(0)$; cek koefisien pangkat tertinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $C(x) = F_1(x) F_2(x) F_3(x)$ berupa polinom, maka $C(1) = F_1(1) F_2(1) F_3(1)$ dan $\deg(C) = \deg(F_1)+\deg(F_2)+\deg(F_3)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung hasil kali $F_i(1)$ untuk menguji jumlah koefisien. 2) Pastikan $[x^0]$ sama dengan hasil kali suku konstanta. 3) Cek kesesuaian satu nilai tengah lewat daftar pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $(1+x+x^2)^3$: $C(1) = 3^3 = 27$, $C(0) = 1$, derajat maksimum $6$ dengan $[x^6]=1$. <strong>Latihan:</strong> Periksa apakah klaim $(1+x)^2(1+x^2) = 1 + 2x + 2x^2 + 3x^3 + x^4$ lolos uji $C(1)$. Tentukan koefisien yang salah. <strong>Kunci:</strong> Seharusnya $C(1) = 2^2 \cdot 2 = 8$, tetapi jumlah koefisien ekspansi adalah $1+2+2+3+1 = 9$ (lebih $1$). Koefisien $x^3$ seharusnya $2$, bukan $3$.</p>
  <h4>Batas Cakupan</h4><p>Audit khusus polinom hasil perkalian beberapa faktor. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka Bab 15 (Soal cerita pembagian objek).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan $F_1(1)$ saat menghitung $C(1)$ untuk faktor yang berpangkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal Cerita Pembagian Objek</h2></summary>
<p><strong>Catatan:</strong> Menerapkan fungsi pembangkit biasa untuk menyelesaikan soal cerita distribusi objek identik dengan berbagai syarat penerima.</p>
  <details>
  <summary><h3>A. Membaca aturan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jumlah objek total $n$, jumlah penerima berbeda $k$, dan batas tiap penerima dari naskah soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengekstrak seluruh variabel, domain, dan kendala pembatasan dari teks soal cerita secara tepat.</p>
  <h4>Poin bahasan</h4><p>Identik vs berbeda; kendala 'paling sedikit', 'paling banyak', 'genap/ganjil'; penentuan $n$ dan $k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah distribusi $n$ objek identik ke $k$ wadah berbeda setara dengan mencari banyak solusi bulat $e_1 + e_2 + \dots + e_k = n$ dengan $e_i \in D_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan objek yang dibagikan (total $= n$). 2) Tentukan wadah/penerima (banyak $= k$). 3) Catat syarat $D_i$ untuk masing-masing wadah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> 'Membagikan $8$ bolpoin identik ke $3$ siswa dengan tiap siswa mendapat $1$–$4$ bolpoin' memberi $n=8, k=3$, dan $D_i = \{1,2,3,4\}$. <strong>Latihan:</strong> Ekstrak $n, k,$ dan $D_i$ dari soal: 'Memilih $10$ roti dari toko yang menyediakan roti keju (minimal $2$), cokelat (maksimal $3$), dan pandan (bebas).' <strong>Kunci:</strong> $n=10, k=3$; $D_1 = \{2,3,4,\dots\}$, $D_2 = \{0,1,2,3\}$, dan $D_3 = \{0,1,2,\dots\}$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk objek identik ke wadah berbeda; objek berbeda memerlukan fungsi pembangkit eksponensial (di luar cakupan buku ini). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan pemodelan Bab 6–8 pada narasi kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai $n$ (jumlah objek) dengan $k$ (jumlah wadah/jenis).</p>
  </details>
  <details>
  <summary><h3>B. Menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan setiap himpunan syarat penerima $D_i$ menjadi faktor fungsi pembangkit dan menggabungkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun fungsi pembangkit gabungan $G(x)$ yang sudah rapi dari hasil pembacaan soal.</p>
  <h4>Poin bahasan</h4><p>Konversi $D_i \to F_i(x)$; penggabungan $x^S$ di pembilang; pengelompokan $(1-x)^k$ di penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembangkit dari soal distribusi $k$ wadah adalah $G(x) = \prod_{i=1}^{k} F_i(x)$ dengan $F_i(x) = \sum_{e \in D_i} x^e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $F_i(x)$ masing-masing wadah. 2) Gunakan bentuk $\frac{1-x^{m+1}}{1-x}$ untuk rentang penuh berbatas. 3) Gabungkan semua faktor ke satu pecahan rasional.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal toko roti Bab 15A: keju $\frac{x^2}{1-x}$, cokelat $\frac{1-x^4}{1-x}$, pandan $\frac{1}{1-x}$. Produk: $G(x) = \frac{x^2(1-x^4)}{(1-x)^3}$. <strong>Latihan:</strong> Susun fungsi pembangkit $G(x)$ untuk membagikan $n$ apel identik ke $4$ anak: anak pertama mendapat minimal $1$, anak lain masing-masing $0$–$2$ apel. <strong>Kunci:</strong> $G(x) = \frac{x}{1-x} \cdot \left(\frac{1-x^3}{1-x}\right)^3 = \frac{x(1-x^3)^3}{(1-x)^4}$.</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan model $G(x)$ siap diekstrak pada Bab 15C. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 15A ke Bab 15C (Mengambil koefisien).</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat 'minimal $2$' hanya menambahkan $-2$ pada pembilang bukan faktor $x^2$.</p>
  </details>
  <details>
  <summary><h3>C. Mengambil koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $[x^n]G(x)$ dari model soal cerita secara akurat menggunakan ekspansi pembilang dan binomial negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menemukan jawaban numerik akhir dari soal cerita distribusi objek.</p>
  <h4>Poin bahasan</h4><p>Tarik faktor $x^S$; pangkas suku pembilang berderajat $\gt n-S$; evaluasi binomial negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $G(x) = \frac{x^S P(x)}{(1-x)^k}$ dengan $P(x) = \sum c_p x^p$, banyak cara distribusi adalah $\sum_{p \le n-S} c_p \binom{n - S - p + k - 1}{k - 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Geser target dari $n$ menjadi $m = n - S$. 2) Ekspansi $P(x)$ hingga pangkat $m$. 3) Terapkan $[x^{m-p}](1-x)^{-k}$ pada tiap suku dan jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal toko roti Bab 15A–B ($n=10, S=2, k=3$): $m=8$, $P(x)=1-x^4$. Maka $[x^{10}]G(x) = \binom{10}{2} - \binom{6}{2} = 45 - 15 = 30$. <strong>Latihan:</strong> Hitung banyak cara pada soal Bab 15B ($G(x) = \frac{x(1-x^3)^3}{(1-x)^4}$) untuk $n = 6$. <strong>Kunci:</strong> $S=1 \Rightarrow m = 5$. $(1-x^3)^3 = 1 - 3x^3 + \dots$ (suku $x^6$ diabaikan). $[x^5] = \binom{5+4-1}{3} - 3\binom{2+4-1}{3} = \binom{8}{3} - 3\binom{5}{3} = 56 - 30 = 26$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk ekstraksi nilai numerik $n$ tertentu dari soal cerita. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 8 dan Bab 10 pada soal cerita.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser $n$ menjadi $n - S$ saat memeriksa apakah eksponen pembilang $p \le m$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kembali angka $[x^n]G(x)$ ke dalam kalimat kesimpulan yang menjawab tepat pertanyaan soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyampaikan hasil hitungan dalam bahasa Indonesia baku lengkap dengan satuannya ('cara'/'kombinasi').</p>
  <h4>Poin bahasan</h4><p>Menjawab konteks asli; menyebut kembali kendala utama; mencatat kasus khusus bila hasilnya $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan soal cerita menyatakan: banyaknya cara memenuhi seluruh syarat untuk total $n$ objek adalah tepat $[x^n]G(x)$ cara.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis kembali inti pertanyaan soal. 2) Cantumkan nilai numerik $[x^n]G(x)$. 3) Bila hasil $0$, jelaskan apakah $n$ kurang dari jumlah batas bawah atau melebihi jumlah batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kesimpulan soal toko roti: 'Terdapat tepat $30$ cara memilih $10$ roti yang memenuhi syarat minimal $2$ keju dan maksimal $3$ cokelat.' <strong>Latihan:</strong> Tulis kesimpulan untuk soal membagikan $12$ permen ke $3$ anak jika tiap anak maksimal mendapat $3$ permen. <strong>Kunci:</strong> Batas maksimum total adalah $3 \times 3 = 9 \lt 12$, sehingga $[x^{12}]G(x) = 0$. Kesimpulan: tidak ada cara ($0$ cara) untuk membagikan $12$ permen dengan syarat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menghindari jawaban matematis telanjang tanpa konteks soal cerita. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur penyelesaian Bab 15A–C sebelum Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyadari bahwa hasil $0$ menandakan syarat soal mustahil dipenuhi, bukan berarti salah hitung.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan pemodelan soal cerita lengkap dalam format tabel ringkas agar mudah diverifikasi kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuat catatan satu halaman ringkas berisi variabel, faktor, ekstraksi, dan kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Format catatan: identitas $n, k$, faktor tiap wadah, ekspresi $G(x)$, hitungan $[x^n]$, dan kalimat kesimpulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip soal cerita distribusi yang lengkap memungkinkan pembaca mengaudit tiap kendala tanpa membaca ulang seluruh paragraf soal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat $(n, k)$ dan semua syarat $D_i$. 2) Tulis faktor $F_i(x)$ dan $G(x)$. 3) Catat langkah ekstraksi beserta satu cek cepat (misal nilai $n$ minimum). 4) Tulis kesimpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh: '$n=10, k=3$ (keju $\ge 2$, cokelat $\le 3$, pandan $\ge 0$) $\Rightarrow G(x)=\frac{x^2(1-x^4)}{(1-x)^3} \Rightarrow [x^{10}]=45-15=30$ cara.' <strong>Latihan:</strong> Buat satu catatan ringkas serupa untuk memilih $4$ buah dari $2$ jenis (apel $\ge 1$, jeruk $\ge 1$). <strong>Kunci:</strong> $n=4, k=2$ (apel $\ge 1$, jeruk $\ge 1$) $\Rightarrow G(x)=\frac{x^2}{(1-x)^2} \Rightarrow [x^4]=[x^2](1-x)^{-2}=3$ cara: $(1,3),(2,2),(3,1)$.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan menyiapkan transisi ke Bab 16 (Menaksir koefisien besar). <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 15 ke Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan satuan konteks atau lupa menuliskan kendala yang dipakai saat mencatat $G(x)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir Koefisien Besar</h2></summary>
<p><strong>Catatan:</strong> Mengenali pola pertumbuhan koefisien $a_n$ saat $n$ membesar dari faktor penyebut fungsi pembangkit rasional (suku dominan).</p>
  <details>
  <summary><h3>A. Pola deret</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi suku dominan dari kombinasi linear $a_n = c_1 r_1^n + c_2 r_2^n$ ketika $|r_1| \gt |r_2|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan suku mana yang mendominasi laju pertumbuhan $a_n$ untuk nilai $n$ besar.</p>
  <h4>Poin bahasan</h4><p>Bandingan rasio $|r_1|$ vs $|r_2|$; laju eksponensial vs polinom; makna 'mendekati $c_1 r_1^n$'.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $a_n = c_1 r_1^n + c_2 r_2^n$ dengan $c_1 \ne 0$ dan $|r_1| \gt |r_2|$, maka rasio $\frac{a_n}{c_1 r_1^n} \to 1$ saat $n$ membesar sehingga $c_1 r_1^n$ disebut suku dominan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uraikan $A(x)$ ke pecahan parsial untuk mendapatkan semua rasio $r_i$. 2) Pilih $r_i$ dengan nilai mutlak $|r_i|$ terbesar. 3) Gunakan sukunya sebagai taksiran utama untuk $n$ besar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $a_n = 2 \cdot 3^n - 1$, suku $2 \cdot 3^n$ mendominasi karena $|3| \gt |1|$. Untuk $n=5$, $a_5 = 485$ sedangkan $2\cdot 3^5 = 486$ (galat hanya $0{,}2\%$). <strong>Latihan:</strong> Tentukan suku dominan dari $a_n = 5 \cdot 2^n + 100 \cdot (1)^n$ dan bandingkan nilai keduanya pada $n=10$. <strong>Kunci:</strong> Suku dominan adalah $5 \cdot 2^n$ karena $|2| \gt |1|$. Pada $n=10$: $5 \cdot 1024 = 5120$ vs $100$ (suku pertama sudah $\approx 98\%$ dari total).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan intuitif suku dominan pada kombinasi linear sederhana; analisis singularitas/asimtotik kompleks dibahas di luar buku ini (lihat Wilf Bab 5). <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dekomposisi Bab 10 dengan estimasi perilaku jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien pengali besar ($100$) selalu mengalahkan rasio eksponensial lebih besar ($2^n$) untuk $n$ besar.</p>
  </details>
  <details>
  <summary><h3>B. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju pertumbuhan dua barisan berbeda: geometri ($2^n$) versus polinom ($n+1$ atau $\binom{n+2}{2}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan secara numerik kapan barisan geometri melampaui barisan kuadratik atau linear.</p>
  <h4>Poin bahasan</h4><p>Uji nilai $n=1, 5, 10$; perbandingan $\frac{1}{(1-x)^3}$ (kuadratik) vs $\frac{1}{1-2x}$ (eksponensial).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap konstanta $k \ge 1$ dan basis $r \gt 1$, suku eksponensial $r^n$ pada akhirnya selalu melampaui suku polinom $\binom{n+k-1}{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kedua rumus untuk beberapa nilai $n$ meningkat. 2) Cari titik silang saat eksponensial mulai lebih besar. 3) Catat selisih pertumbuhannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bandingkan $u_n = \binom{n+2}{2}$ (dari $(1-x)^{-3}$) dan $v_n = 2^n$ (dari $(1-2x)^{-1}$): pada $n=5$, $u_5=21 \lt v_5=32$; pada $n=10$, $u_{10}=66 \ll v_{10}=1024$. <strong>Latihan:</strong> Bandingkan nilai $a_n = (n+1)^2$ dan $b_n = 2^n$ untuk $n=4, 6,$ dan $8$. <strong>Kunci:</strong> $n=4$: $25$ vs $16$; $n=6$: $49$ vs $64$; $n=8$: $81$ vs $256$. Eksponensial $2^n$ melampaui $(n+1)^2$ mulai $n=6$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan numerik konkret barisan yang dibangkitkan oleh $(1-x)^{-k}$ dan $(1-rx)^{-1}$. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 16A sebelum pemeriksaan ketepatan taksiran pada Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $a_n \gt b_n$ selamanya hanya karena pada $n=2$ atau $n=4$ nilai $a_n$ lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Mengukur galat relatif taksiran suku dominan dibandingkan nilai eksak $a_n$ pada beberapa nilai $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung selisih mutlak dan persentase galat antara nilai eksak dan taksiran dominannya.</p>
  <h4>Poin bahasan</h4><p>Galat mutlak $|a_n - \hat{a}_n|$; galat relatif $\frac{|a_n - \hat{a}_n|}{|a_n|} \times 100\%$; tren penyusutan galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika taksiran $\hat{a}_n = c_1 r_1^n$ digunakan untuk $a_n = c_1 r_1^n + c_2 r_2^n$, maka galat mutlaknya adalah $|c_2 r_2^n|$ dan rasio galatnya sebanding dengan $|r_2/r_1|^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung nilai eksak $a_n$ dan taksiran $\hat{a}_n$. 2) Hitung selisih $|a_n - \hat{a}_n|$. 3) Bagi dengan $|a_n|$ untuk melihat persentase galat relatif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $a_n = 2^n + 1$ dengan $\hat{a}_n = 2^n$: pada $n=4$, $a_4=17$, galat $1$, galat relatif $1/17 \approx 5{,}9\%$; pada $n=6$, $a_6=65$, galat relatif $1/65 \approx 1{,}5\%$. <strong>Latihan:</strong> Hitung galat mutlak dan galat relatif saat menaksir $a_n = 3^n - 2^n$ dengan $\hat{a}_n = 3^n$ pada $n=4$. <strong>Kunci:</strong> $a_4 = 81 - 16 = 65$, $\hat{a}_4 = 81$. Galat mutlak $= 16$, galat relatif $= 16/65 \approx 24{,}6\%$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian numerik dasar pada nilai $n$ kecil hingga sedang tanpa kalkulus limit formal. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Membangun kesadaran atas batas ketelitian taksiran Bab 16A–B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat relatif sudah nol pada $n=4$ padahal rasio $(2/3)^4 \approx 0{,}198$ masih cukup besar.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan cara cepat memperkirakan pertumbuhan koefisien dari bentuk faktor penyebut tanpa mencari seluruh pecahan parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membaca akar terkecil penyebut (atau rasio $|r_i|$ terbesar) sebagai penentu laju tumbuh $a_n$.</p>
  <h4>Poin bahasan</h4><p>Hubungan penyebut $(1-r_1 x)$ dengan rasio $r_1$; penanda akar terkecil $x_0 = 1/r_1$; perkiraan orde pertumbuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada fungsi rasional $A(x) = \frac{P(x)}{Q(x)}$ tanpa pembatalan faktor, faktor $(1 - r x)$ dengan $|r|$ terbesar (ekuivalen dengan akar $x = 1/r$ terdekat ke $0$) menentukan basis eksponensial pertumbuhan $a_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Faktorkan penyebut $Q(x)$ menjadi bentuk $(1 - r_i x)^{m_i}$. 2) Tentukan nilai $|r_i|$ terbesar. 3) Simpulkan laju pertumbuhan eksponensialnya kira-kira sebanding dengan $r_{\max}^n$ (dikali $n^{m-1}$ jika berulang).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk Fibonacci $F(x) = \frac{x}{1-x-x^2}$, faktor terbesar bernilai $r_1 = \frac{1+\sqrt{5}}{2} \approx 1{,}618$, sehingga $F_n$ tumbuh secepat $\approx \frac{1}{\sqrt{5}}(1{,}618)^n$. <strong>Latihan:</strong> Manakah yang koefisien $[x^n]$-nya tumbuh lebih cepat untuk $n$ besar: $\frac{1}{(1-x)^5}$ atau $\frac{1}{1-1{,}5x}$? Jelaskan. <strong>Kunci:</strong> $\frac{1}{1-1{,}5x}$ tumbuh lebih cepat karena koefisiennya eksponensial $(1{,}5)^n$, sedangkan $\frac{1}{(1-x)^5}$ hanya polinom berderajat $4$ ($\binom{n+4}{4}$).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan kualitatif dan estimasi orde; bukti asimtotik lengkap menggunakan analisis kompleks di luar cakupan buku. <strong>Sumber:</strong> Bender &amp; Williamson (2010), <em>Ordinary Generating Functions</em>, Bab 10 §10.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi performa/skala bagi pembaca yang melanjutkan ke algoritma dan rekursi.</p>
  <h4>Kesalahan umum</h4><p>Memilih akar penyebut paling besar padahal laju pertumbuhan ditentukan oleh akar terkecil (yang memberi $|r|$ terbesar).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Latihan membandingkan dua fungsi pembangkit berdasarkan pola koefisien besar dan menyusun contoh pembandingnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun satu fungsi pembangkit dengan laju pertumbuhan lebih cepat dari target yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Menentukan basis rasio lebih besar; menulis bentuk pecahan rasional; menguji pada $n=10$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menghasilkan pertumbuhan lebih cepat daripada $a_n \approx c r_1^n$, cukup memilih faktor $(1 - r_2 x)^{-1}$ dengan $|r_2| \gt |r_1|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi basis pertumbuhan maksimum pada $A(x)$. 2) Pilih basis baru $r_2 \gt r_1$. 3) Susun $B(x) = \frac{1}{1-r_2 x}$ dan verifikasi pada $n=5$ atau $10$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $A(x) = \frac{1}{1-2x}$, maka $B(x) = \frac{1}{1-3x}$ jelas tumbuh lebih cepat ($3^5=243 \gt 2^5=32$). <strong>Latihan:</strong> Susun satu fungsi pembangkit yang koefisien $[x^n]$-nya tumbuh eksponensial lebih cepat dari $2^n$, namun tetap lebih lambat dari $4^n$. <strong>Kunci:</strong> $B(x) = \frac{1}{1-3x}$ (koefisien $3^n$, memenuhi $2^n \lt 3^n \lt 4^n$ untuk semua $n \ge 1$).</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk laju pertumbuhan rasio bulat/rasional sederhana. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 16A–D sebelum Bab 16F.</p>
  <h4>Kesalahan umum</h4><p>Mengubah pembilang menjadi konstanta lebih besar (misal $\frac{5}{1-2x}$) dan mengira laju pertumbuhan eksponensialnya ikut naik.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Audit nilai taksiran koefisien besar dan perbandingan laju pertumbuhan pada titik uji $n$ konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memverifikasi bahwa klaim pertumbuhan relatif benar untuk nilai $n$ besar yang diuji.</p>
  <h4>Poin bahasan</h4><p>Pengecekan rasio $a_{n+1}/a_n$; uji silang koefisien besar vs taksiran dominan; deteksi salah tanda dominan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk barisan yang didominasi oleh $c_1 r_1^n$, rasio suku berurutan $\frac{a_{n+1}}{a_n}$ mendekati nilai $r_1$ saat $n$ membesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $a_n$ dan $a_{n+1}$ untuk $n$ cukup besar. 2) Hitung rasio $a_{n+1}/a_n$. 3) Bandingkan dengan basis $|r_{\max}|$ yang diduga.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $a_n = 2^n + 1$: $a_5=33, a_6=65 \Rightarrow 65/33 \approx 1{,}97$, sudah sangat dekat dengan $r_{\max} = 2$. <strong>Latihan:</strong> Hitung rasio $a_5 / a_4$ untuk barisan $a_n = 3^n - 2^n$ dan bandingkan dengan basis dominan $3$. <strong>Kunci:</strong> $a_4 = 65$, $a_5 = 243 - 32 = 211$. Rasio $211 / 65 \approx 3{,}25$, mulai mendekati $3$ dari atas.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi numerik berbasis rasio dua suku berurutan. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka Bab 17 (Gabungan rekursi dan fungsi pembangkit).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai rasio pada $n=1$ atau $n=2$ untuk menyimpulkan nilai basis dominan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan Rekursi dan Fungsi Pembangkit</h2></summary>
<p><strong>Catatan:</strong> Sintesis lengkap pemodelan masalah rekursif, penyusunan persamaan $A(x)$, penyelesaian bentuk tertutup, dan pemeriksaan hasil.</p>
  <details>
  <summary><h3>A. Membaca soal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali struktur rekursif dari soal cerita berindeks $n$ dan menuliskan kondisi awal beserta relasi rekurensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengekstrak relasi rekurensi dan kondisi awal yang sah dari deskripsi masalah berurutan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kasus dasar ($a_0, a_1$); hubungan suku ke-$n$ dengan suku sebelumnya; batas indeks berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah pencacahan rekursif dinyatakan lengkap oleh tiga komponen: (1) definisi $a_n$, (2) kondisi awal yang cukup, dan (3) persamaan $a_n = f(a_{n-1}, a_{n-2}, \dots, n)$ beserta batas $n \ge m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Definisikan arti $a_n$ dengan jelas. 2) Hitung manual $a_0$ dan $a_1$. 3) Turunkan aturan bagaimana konfigurasi ukuran $n$ dibentuk dari ukuran lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menutupi papan $2 \times n$ dengan ubin $1 \times 2$ memiliki $a_0=1, a_1=1,$ dan $a_n = a_{n-1} + a_{n-2}$ ($n \ge 2$). <strong>Latihan:</strong> Tuliskan kondisi awal dan relasi rekurensi untuk banyak string biner panjang $n$ tanpa dua angka $1$ berurutan ($a_0=1, a_1=2$). <strong>Kunci:</strong> Jika berakhir $0$, sisanya bebas ($a_{n-1}$); jika berakhir $1$, sebelumnya wajib $0$ ($a_{n-2}$). Jadi $a_n = a_{n-1} + a_{n-2}$ ($n \ge 2$) dengan $a_0=1, a_1=2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rekursi linear berkoefisien tetap orde 1–2 yang umum muncul di Matematika Diskrit. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 14–15 dengan Bab 9 (Fungsi pembangkit untuk rekursi).</p>
  <h4>Kesalahan umum</h4><p>Salah menetapkan $a_0$ atau lupa mencatat syarat indeks $n \ge 2$ pada relasi orde 2.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun persamaan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah relasi rekurensi dan kondisi awal menjadi persamaan aljabar dalam fungsi pembangkit $A(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun persamaan $A(x)$ yang tepat untuk rekursi orde 1 maupun orde 2 dengan suku non-homogen.</p>
  <h4>Poin bahasan</h4><p>Perkalian $x^n$; penjumlahan dari $n=m$ sampai $\infty$; substitusi kondisi awal ke dalam $\sum a_n x^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rekursi orde 2 $a_n = p a_{n-1} + q a_{n-2} + g(n)$ ($n \ge 2$), persamaan fungsi pembangkitnya adalah $A(x) - a_0 - a_1 x = p x(A(x) - a_0) + q x^2 A(x) + \sum_{n=2}^{\infty} g(n) x^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kalikan seluruh suku rekursi dengan $x^n$. 2) Jumlahkan mulai $n=m$. 3) Nyatakan tiap $\sum$ dalam $A(x)$ dan kondisi awal. 4) Pindahkan seluruh suku $A(x)$ ke ruas kiri.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk string biner Bab 17A ($a_n = a_{n-1} + a_{n-2}$, $a_0=1, a_1=2$): $A(x) - 1 - 2x = x(A(x)-1) + x^2 A(x) \Rightarrow A(x) = \frac{1+x}{1 - x - x^2}$. <strong>Latihan:</strong> Susun dan isolasi $A(x)$ untuk $a_n = 5a_{n-1} - 6a_{n-2}$ ($n \ge 2$) dengan $a_0 = 1, a_1 = 4$. <strong>Kunci:</strong> $A(x) - 1 - 4x = 5x(A(x)-1) - 6x^2 A(x) \Rightarrow (1 - 5x + 6x^2)A(x) = 1 - x \Rightarrow A(x) = \frac{1-x}{(1-2x)(1-3x)}$.</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan bentuk tertutup $A(x)$ sebelum tahap pemecahan pecahan parsial. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9A pada kasus orde 2 yang lebih kaya.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $a_0$ di dalam $x(A(x) - a_0)$ sehingga pembilang meleset satu suku $x$.</p>
  </details>
  <details>
  <summary><h3>C. Menyelesaikan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bentuk tertutup $A(x)$ menjadi pecahan parsial dan membaca rumus eksplisit $a_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengekstrak rumus eksplisit $a_n$ secara lengkap dari persamaan $A(x)$ hasil Bab 17B.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi pecahan parsial; penyelesaian sistem konstanta $A, B$; konversi ke $a_n = c_1 r_1^n + c_2 r_2^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A(x) = \frac{p + qx}{(1 - r_1 x)(1 - r_2 x)}$ dengan $r_1 \ne r_2$, terdapat konstanta unik $c_1, c_2$ sehingga $A(x) = \frac{c_1}{1-r_1 x} + \frac{c_2}{1-r_2 x}$ dan $a_n = c_1 r_1^n + c_2 r_2^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $p + qx = c_1(1 - r_2 x) + c_2(1 - r_1 x)$. 2) Substitusikan $x = 1/r_1$ untuk $c_1$ dan $x = 1/r_2$ untuk $c_2$. 3) Gabungkan hasilnya ke rumus eksplisit $a_n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal Bab 17B, $A(x) = \frac{1-x}{(1-2x)(1-3x)}$: tulis $1-x = c_1(1-3x)+c_2(1-2x)$. Uji $x=1/2$: $1/2 = c_1(-1/2) \Rightarrow c_1=-1$. Uji $x=1/3$: $2/3 = c_2(1/3) \Rightarrow c_2=2$. Jadi $a_n = 2 \cdot 3^n - 2^n$. <strong>Latihan:</strong> Selesaikan $A(x) = \frac{2 - 5x}{(1 - 2x)(1 - 3x)}$ menjadi rumus eksplisit $a_n$. <strong>Kunci:</strong> $2 - 5x = c_1(1-3x) + c_2(1-2x)$. Uji $x=1/2$: $-1/2 = c_1(-1/2) \Rightarrow c_1 = 1$. Uji $x=1/3$: $1/3 = c_2(1/3) \Rightarrow c_2 = 1$. Jadi $a_n = 2^n + 3^n$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk faktor linear berbeda berderajat 2; akar ganda diulas singkat di Bab 10B. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 9B dan Bab 10B menjadi satu solusi penuh.</p>
  <h4>Kesalahan umum</h4><p>Salah mensubstitusikan $x = r_1$ alih-alih $x = 1/r_1$ saat mencari konstanta pecahan parsial.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rumus eksplisit $a_n$ terhadap kondisi awal dan tiga nilai rekursi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan rumus $a_n$ memenuhi seluruh persamaan rekurensi asal.</p>
  <h4>Poin bahasan</h4><p>Uji $n=0, 1, 2, 3$; perbandingan ruas kiri dan kanan rekursi; konfirmasi tidak ada salah tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi solusi rekursi memeriksa: (1) nilai $a_0, a_1$ cocok kondisi awal, dan (2) untuk $n=2, 3$, nilai rumus memenuhi $a_n = p a_{n-1} + q a_{n-2} + g(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $a_0, a_1, a_2, a_3$ dari rumus eksplisit. 2) Cocokkan $a_0, a_1$ dengan soal. 3) Masukkan ke relasi rekurensi untuk $n=2$ dan $n=3$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $a_n = 2\cdot 3^n - 2^n$ (Bab 17C): $a_0=1, a_1=4, a_2=14, a_3=46$. Cek: $5(4)-6(1)=14$ dan $5(14)-6(4)=70-24=46$. Benar. <strong>Latihan:</strong> Uji apakah rumus $a_n = 2^n + 3^n$ memenuhi $a_0=2, a_1=5,$ dan $a_n = 5a_{n-1} - 6a_{n-2}$ pada $n=2, 3$. <strong>Kunci:</strong> $a_0=2, a_1=5, a_2=13, a_3=35$. Cek: $5(5)-6(2)=13$ dan $5(13)-6(5)=65-30=35$. Terbukti cocok.</p>
  <h4>Batas Cakupan</h4><p>Pengujian numerik 4 suku awal; bukti induksi matematis lengkap berada di cabang Logika Matematika. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan akhir sebelum rangkuman Bab 17E.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa setelah $a_0$ dan $a_1$ cocok padahal kesalahan faktor penyebut baru tampak pada $a_2$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa koefisien</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi silang koefisien $A(x)$ lewat pembagian panjang/ekspansi awal untuk mendeteksi salah susun persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguji bahwa $A(x)$ yang disusun di Bab 17B benar-benar membangkitkan barisan soal.</p>
  <h4>Poin bahasan</h4><p>Perkalian $(Q(x) \cdot A_{\text{deret}}(x)) = P(x)$; audit 3 suku pertama; cek tanda penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A(x) = \frac{P(x)}{Q(x)}$ dan barisan soal berawal $(a_0, a_1, a_2, a_3)$, maka tiga suku pertama hasil kali $Q(x)(a_0 + a_1 x + a_2 x^2 + \dots)$ harus persis sama dengan $P(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil 4 suku awal barisan dari rekursi asal. 2) Kalikan dengan penyebut $Q(x)$ hingga derajat $x^3$. 3) Pastikan koefisien $x^0, x^1, x^2, x^3$ cocok dengan pembilang $P(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk string biner Bab 17B: $(1 - x - x^2)(1 + 2x + 3x^2 + 5x^3 + \dots) = 1 + (2-1)x + (3-2-1)x^2 + (5-3-2)x^3 + \dots = 1 + x$. Cocok dengan $P(x)=1+x$. <strong>Latihan:</strong> Cek kecocokan $A(x) = \frac{1-x}{1-5x+6x^2}$ terhadap 3 suku awal barisan $(1, 4, 14, \dots)$. <strong>Kunci:</strong> $(1 - 5x + 6x^2)(1 + 4x + 14x^2 + \dots) = 1 + (4-5)x + (14-20+6)x^2 + \dots = 1 - x$. Cocok.</p>
  <h4>Batas Cakupan</h4><p>Audit cepat sebelum masuk kajian kasus penutup Bab 18. <strong>Sumber:</strong> Wilf (1994), <em>generatingfunctionology</em>, Bab 1 §1.1–§1.2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka Bab 18 (Kajian kasus penukaran uang).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek $[x^0]$ pada $Q(x)A(x)$ sehingga kesalahan pada koefisien $a_1$ tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Penukaran Uang</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus klasik dari Concrete Mathematics (Graham–Knuth–Patashnik §7.1) yang menghitung banyak cara menukar sejumlah uang menggunakan koin berbeda pecahan.</p>
  <details>
  <summary><h3>A. Membaca aturan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan masalah penukaran uang $n$ menjadi persamaan Diophantine linear non-negatif berdasarkan pecahan koin tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali himpunan pecahan koin dan batas jumlah koin tiap pecahan dari narasi kajian kasus.</p>
  <h4>Poin bahasan</h4><p>Pecahan koin $(d_1, d_2, \dots, d_k)$; syarat urutan tidak diperhatikan; ada tidaknya batas stok koin.</p>
  <h4>Definisi &amp; notasi</h4><p>Menukar nominal $n$ memakai koin bernilai $d_1, d_2, \dots, d_k$ tanpa batas stok setara dengan mencari banyak solusi bulat non-negatif $d_1 e_1 + d_2 e_2 + \dots + d_k e_k = n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan semua nilai pecahan koin (satuan sama, misal ribu rupiah atau sen). 2) Pastikan apakah stok koin tak terbatas atau terbatas. 3) Tetapkan nominal target $n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menukar nominal $10$ (dalam ribuan) memakai koin pecahan $1, 2,$ dan $5$ tanpa batas stok memberi $e_1 + 2e_2 + 5e_3 = 10$. <strong>Latihan:</strong> Tuliskan persamaan nominal untuk menukar uang $8$ satuan menggunakan pecahan $1, 2,$ dan $5$ jika tersedia maksimal $1$ koin pecahan $5$. <strong>Kunci:</strong> $e_1 + 2e_2 + 5e_3 = 8$ dengan $e_1, e_2 \ge 0$ dan $e_3 \in \{0, 1\}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penukaran uang dengan kombinasi tanpa memperhatikan urutan koin (bukan permutasi urutan koin). <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan gabungan Bab 6–8, Bab 14, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $(2, 5)$ dan $(5, 2)$ sebagai dua cara berbeda padahal keduanya memakai himpunan koin yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun deret</h3></summary>
  <p><strong>Catatan:</strong> Membangun faktor $\frac{1}{1 - x^{d_i}}$ untuk tiap pecahan koin tak terbatas atau polinom berhingga untuk stok terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan fungsi pembangkit lengkap bagi masalah penukaran uang dengan berbagai jenis pecahan.</p>
  <h4>Poin bahasan</h4><p>Koin pecahan $d$ tak terbatas ($\frac{1}{1-x^d}$); stok maksimum $m$ ($\sum_{j=0}^{m} x^{jd}$); perkalian seluruh jenis pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pecahan $d_1, \dots, d_k$ tanpa batas stok, fungsi pembangkit banyak cara menukar nominal $n$ adalah $C(x) = \prod_{i=1}^{k} \frac{1}{1 - x^{d_i}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk tiap pecahan $d_i$ tak terbatas, tulis faktor $1 + x^{d_i} + x^{2d_i} + \dots = \frac{1}{1-x^{d_i}}$. 2) Jika stok dibatasi maksimal $m_i$ keping, tulis polinom $1 + x^{d_i} + \dots + x^{m_i d_i}$. 3) Kalikan seluruh faktor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk pecahan $1, 2,$ dan $5$ tanpa batas stok: $C(x) = \frac{1}{(1-x)(1-x^2)(1-x^5)}$. <strong>Latihan:</strong> Susun fungsi pembangkit $C(x)$ untuk soal Bab 18A (pecahan $1, 2,$ dan $5$ dengan maksimal $1$ koin pecahan $5$). <strong>Kunci:</strong> $C(x) = \frac{1 + x^5}{(1-x)(1-x^2)}$.</p>
  <h4>Batas Cakupan</h4><p>Model penukaran uang memakai nilai pecahan bulat positif; analisis asimtotik pecahan banyak di luar cakupan buku. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 7D dan Bab 8A pada konteks ekonomi sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{1}{(1-x)^5}$ untuk pecahan koin bernilai $5$, padahal yang benar adalah $\frac{1}{1-x^5}$.</p>
  </details>
  <details>
  <summary><h3>C. Mengambil koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $[x^n]C(x)$ secara bertahap satu jenis pecahan demi satu jenis pecahan (metode tabel konvolusi bertingkat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengekstrak koefisien $[x^n]$ untuk produk pecahan berbeda seperti $\frac{1}{(1-x)(1-x^2)(1-x^5)}$.</p>
  <h4>Poin bahasan</h4><p>Perkalian bertahap (rekursi konvolusi); rumus $c_k[n] = c_{k-1}[n] + c_k[n - d_k]$; pencacahan terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $C_k(x) = \frac{C_{k-1}(x)}{1 - x^{d_k}}$, maka koefisiennya memenuhi rekursi sederhana $c_k[n] = c_{k-1}[n] + c_k[n - d_k]$ (dengan $c_k[m] = 0$ untuk $m \lt 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari baris pertama $c_1[n]$ untuk pecahan terkecil ($1$ selalu bernilai $1$). 2) Untuk pecahan $d_2$, isi baris kedua memakai $c_2[n] = c_1[n] + c_2[n - d_2]$. 3) Lanjutkan hingga pecahan terakhir $d_k$ dan baca $c_k[n]$ target.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk pecahan $1, 2,$ dan $5$: $c_2[n] = \lfloor n/2 \rfloor + 1$ ($c_2[0..10] = 1,1,2,2,3,3,4,4,5,5,6$). Lalu $c_3[10] = c_2[10] + c_2[5] + c_2[0] = 6 + 3 + 1 = 10$ cara. <strong>Latihan:</strong> Hitung banyak cara menukar nominal $n = 8$ pada soal Bab 18B ($C(x) = \frac{1 + x^5}{(1-x)(1-x^2)}$). <strong>Kunci:</strong> Di sini $c_2[n] = \lfloor n/2 \rfloor + 1$, maka $[x^8]C(x) = c_2[8] + c_2[3] = (\lfloor 8/2 \rfloor + 1) + (\lfloor 3/2 \rfloor + 1) = 5 + 2 = 7$ cara.</p>
  <h4>Batas Cakupan</h4><p>Metode tabel konvolusi bertingkat yang sangat akurat dan bebas galat pecahan parsial berderajat tinggi. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14C dan Bab 17 dengan komputasi tabel diskrit.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa koin pecahan $5$ dapat dipakai lebih dari satu kali pada $n=10$ (sehingga melewatkan $c_2[0]=1$ untuk dua koin $5$).</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan simpulan kajian kasus lengkap beserta verifikasi daftar kombinasi koin dan catatan pengaruh stok koin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyajikan hasil kajian kasus penukaran uang secara utuh, terverifikasi, dan bermakna.</p>
  <h4>Poin bahasan</h4><p>Pernyataan jumlah cara; perbandingan dengan dan tanpa batas stok; contoh daftar kombinasi kunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan batas stok pada satu pecahan mengurangi banyak cara tepat sebesar kontribusi suku yang memakai koin melebihi batas stok tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan nilai $[x^n]C(x)$ dalam kalimat lengkap. 2) Bandingkan bila ada kendala stok terbatas. 3) Daftarkan sebagian atau seluruh kombinasi koin untuk kasus kecil sebagai bukti.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=10$ dengan pecahan $(1,2,5)$ tanpa batas, ada $10$ cara ($6$ cara tanpa koin $5$, $3$ cara dengan tepat satu koin $5$, dan $1$ cara dengan dua koin $5$). <strong>Latihan:</strong> Tulis daftar lengkap $7$ cara untuk menukar $n = 8$ dengan pecahan $(1, 2, 5)$ dan maksimal $1$ koin pecahan $5$ (soal Bab 18C). <strong>Kunci:</strong> Tanpa koin $5$ ($5$ cara): $(8\cdot 1)$, $(6\cdot 1+2)$, $(4\cdot 1+2\cdot 2)$, $(2\cdot 1+3\cdot 2)$, $(4\cdot 2)$. Dengan $1$ koin $5$ ($2$ cara): $(3\cdot 1+5)$, $(1+2+5)$. Total $7$ cara.</p>
  <h4>Batas Cakupan</h4><p>Menutup kajian kasus dengan verifikasi kombinatorik penuh. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 8 §8.4.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan keseluruhan alur Buku 16 (Fungsi Pembangkit untuk Penghitungan).</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis angka akhir tanpa memisahkan kasus berdasarkan banyak koin terbesar sehingga sulit diperiksa ulang.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan tabel konvolusi bertingkat dan kesimpulan kajian kasus penukaran uang sebagai penutup buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendokumentasikan seluruh proses pemodelan, tabel koefisien, dan referensi kajian kasus dengan rapi.</p>
  <h4>Poin bahasan</h4><p>Struktur arsip akhir: aturan pecahan, fungsi pembangkit $C(x)$, tabel $c_k[n]$, uji silang daftar koin, dan simpulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan kajian kasus akhir memuat identitas pecahan, batas stok, ekspresi $C(x)$, nilai $[x^n]$ yang terverifikasi, serta rujukan sumber primer.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat himpunan pecahan dan target $n$. 2) Tulis $C(x)$ dan baris ringkas koefisien bertingkat. 3) Verifikasi minimal satu total baris dengan daftar kombinasi manual. 4) Simpan rujukan pustaka.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arsip contoh: 'Kasus Penukaran Uang $(1,2,5)$, target $n=10$: $C(x)=\frac{1}{(1-x)(1-x^2)(1-x^5)}$, $c_3[10]=c_2[10]+c_2[5]+c_2[0]=6+3+1=10$ cara (terverifikasi).' <strong>Latihan:</strong> Sebutkan tiga elemen wajib dalam catatan akhir agar rekan lain dapat memverifikasi hitungan $c_3[10]=10$ tanpa mengulang dari awal. <strong>Kunci:</strong> (1) Daftar pecahan koin dan status batas stoknya, (2) ekspresi $C(x)$ atau rekursi $c_k[n]=c_{k-1}[n]+c_k[n-d_k]$, dan (3) nilai antara yang dijumlahkan ($c_2[10]=6, c_2[5]=3, c_2[0]=1$).</p>
  <h4>Batas Cakupan</h4><p>Penutup dokumentatif seluruh Blueprint Buku 16. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 16 dalam rumpun 03. Rekursi dan Fungsi Pembangkit cabang Matematika Diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris nilai antara $c_2[n]$ dari catatan sehingga penjumlahan akhir tidak dapat ditelusuri.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Bender, E. A., &amp; Williamson, S. G. (2010). <em>Foundations of Combinatorics with Applications</em>. University of California, San Diego. <a href="https://mathweb.ucsd.edu/~ebender/CombText/ch-10.pdf">https://mathweb.ucsd.edu/~ebender/CombText/ch-10.pdf</a> (Bab 10: Ordinary Generating Functions, §10.1–§10.2)</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (ed. ke-2). Addison-Wesley. (Bab 7: Generating Functions, §7.1–§7.5)</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill. <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a> (Bab 8 §8.4: Generating Functions)</li>
  <li>Wilf, H. S. (1994). <em>generatingfunctionology</em> (ed. ke-2). Academic Press / University of Pennsylvania. <a href="https://www2.math.upenn.edu/~wilf/gfology2.pdf">https://www2.math.upenn.edu/~wilf/gfology2.pdf</a> (Bab 1 §1.1–§1.2)</li>
</ul>
