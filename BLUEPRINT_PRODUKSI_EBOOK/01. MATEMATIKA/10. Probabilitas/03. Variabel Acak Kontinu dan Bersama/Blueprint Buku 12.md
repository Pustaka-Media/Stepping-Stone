<h1>Variabel Acak Kontinu: Densitas, Sebaran, dan Sifatnya</h1>

<p><strong>Batas Cakupan:</strong> Buku 12 membahas variabel acak kontinu univariat, fungsi densitas peluang (PDF), peluang sebagai luas, fungsi sebaran kumulatif kontinu (CDF), hubungan diferensial-integral PDF dan CDF, nilai harapan kontinu, LOTUS, rumus ekor, varian, pembakuan, MGF kontinu, serta tiga keluarga kontinu dasar (Uniform, Eksponensial beserta sifat tanpa ingatan dan fungsi hazard, dan pengantar Normal) ditambah latihan terstruktur, soal cerita lama layanan, taksiran peluang di selang, tabel densitas/momen, dan kajian kasus masa pakai komponen. Sebaran gabungan multi-variabel, integral ganda, kovarians kontinu, dan Jacobian dibahas pada Buku 13.</p>

<h2>Daftar Bab Buku 12</h2>
<ol>
<li>Bab 1: Gagasan variabel acak kontinu</li>
<li>Bab 2: Fungsi densitas peluang</li>
<li>Bab 3: Peluang sebagai luas</li>
<li>Bab 4: Fungsi sebaran kumulatif kontinu</li>
<li>Bab 5: Hubungan densitas dan kumulatif</li>
<li>Bab 6: Nilai harapan kontinu</li>
<li>Bab 7: Varian kontinu</li>
<li>Bab 8: Sebaran seragam kontinu</li>
<li>Bab 9: Sebaran eksponensial</li>
<li>Bab 10: Sifat tanpa ingatan eksponensial</li>
<li>Bab 11: Sebaran normal sebagai pengantar</li>
<li>Bab 12: Kesalahan umum variabel kontinu</li>
<li>Bab 13: Latihan densitas sederhana</li>
<li>Bab 14: Latihan harapan dan varian</li>
<li>Bab 15: Soal cerita lama layanan</li>
<li>Bab 16: Menaksir peluang di selang</li>
<li>Bab 17: Tabel densitas dan momen</li>
<li>Bab 18: Kajian kasus masa pakai komponen</li>
<li>Bab 19: Daftar periksa induk dan jembatan ke Buku 13</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan variabel acak kontinu</h2></summary>
<p><strong>Catatan:</strong> Membedakan peubah acak kontinu dari diskrit, menjelaskan mengapa peluang satu titik bernilai nol, dan mengenalkan dukungan selang bilangan real.</p>
  <details>
  <summary><h3>A. Dari pencacahan bulat ke pengukuran selang real</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fenomena waktu, panjang, suhu, dan massa ke variabel acak kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan situasi yang pantas dimodelkan sebagai variabel acak diskrit versus kontinu.</p>
  <h4>Poin bahasan</h4><p>Variabel diskrit (hasil menghitung, dukungan terhitung) versus variabel kontinu (hasil mengukur, dukungan selang tak terhitung); contoh durasi layanan dan tegangan listrik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah acak kontinu: peubah acak yang fungsi sebaran kumulatifnya $F_X(x)$ kontinu di seluruh $\mathbb{R}$ dan dapat dinyatakan sebagai integral dari fungsi densitas $f_X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dukungan tipikal: $(a, b)$, $[0, \infty)$, atau $(-\infty, \infty)$, bukan himpunan terpisah seperti $\{0, 1, 2, \text{dst.}\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyaknya pengunjung toko per jam bersifat diskrit, tetapi selang waktu tunggu antar-pengunjung (dalam detik) bersifat kontinu. Latihan: klasifikasikan usia baterai ponsel, jumlah panggilan gagal, dan suhu ruang kelas.</p>
  <h4>Batas Cakupan</h4><p>Variabel acak campuran (diskrit-kontinu, misalnya waktu tunggu dengan batas klaim di nol) hanya disinggung singkat di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh rumpun 02 (Variabel Acak Diskrit) dan membuka rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uang atau berat badan selalu diskrit hanya karena alat ukur membulatkan angka ke 2 desimal.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa peluang tepat satu titik bernilai nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks bahwa suatu nilai x bisa terjadi walau P(X = x) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa $P(X = x) = 0$ tidak berarti kejadian $\{X = x\}$ mustahil terjadi pada ruang sampel kontinu.</p>
  <h4>Poin bahasan</h4><p>Limit peluang selang $[x - \varepsilon, x + \varepsilon]$ saat $\varepsilon \to 0$; analogi titik tanpa panjang di dalam segmen garis $[0, 1]$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kejadian berpeluang nol (null event) berbeda dari kejadian mustahil ($\emptyset$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = x) = \lim_{\varepsilon \to 0^+} P(x - \varepsilon \le X \le x + \varepsilon) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarum pemintal ideal pada lingkaran $[0, 360)$ derajat, jarum pasti berhenti di suatu sudut tertentu, namun peluang berhenti tepat di $90,000000\ldots$ derajat bernilai nol. Latihan: jelaskan perbedaan antara $P(X = 1,5) = 0$ dan $P(1,49 \le X \le 1,51) > 0$.</p>
  <h4>Batas Cakupan</h4><p>Aspek teori ukuran Lebesgue cukup diacu secara intuitif tanpa konstruksi formal himpunan Vitali.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar mengapa $P(a \lt X \lt b) = P(a \le X \le b)$ pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $P(X = 5) = 0$ berarti angka 5 tidak pernah mungkin muncul dalam pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Makna praktis presisi pengukuran dan pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil pengukuran nyata (yang selalu dibulatkan) dengan model kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi hasil pengukuran berpresisi $\delta$ menjadi peluang selang kontinu $[x - \delta/2, x + \delta/2]$.</p>
  <h4>Poin bahasan</h4><p>Alat ukur memetakan bilangan real ke selang pembulatan; peluang mengamati tinggi 170 cm sebenarnya adalah $P(169,5 \le X \lt 170,5)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar selang pembulatan $\delta$ dan titik tengah pengamatan $x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{terbaca } x_0) = P\left(x_0 - \frac{\delta}{2} \le X \lt x_0 + \frac{\delta}{2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika timbangan membulatkan berat paket ke $0,1$ kg terdekat, hasil bacaan $2,4$ kg menyatakan kejadian $2,35 \le X \lt 2,45$. Latihan: tuliskan selang kejadian bila sebuah stopwatch memiliki resolusi $0,01$ detik dan menampilkan $12,34$ detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rambat ketidakpastian instrumen laboratorium secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori densitas Bab 2 dengan data empiris di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengisi angka $x_0 = 2,4$ langsung ke fungsi densitas $f(2,4)$ dan mengklaimnya sebagai peluang terbaca $2,4$ kg.</p>
  </details>
  <details>
  <summary><h3>D. Kesetaraan titik ujung pada selang kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penyederhanaan aturan ketaksamaan dibandingkan peubah diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan bahwa keempat peluang $P(a \lt X \lt b)$, $P(a \le X \lt b)$, $P(a \lt X \le b)$, dan $P(a \le X \le b)$ bernilai identik.</p>
  <h4>Poin bahasan</h4><p>Penambahan atau pengurangan dua titik tunggal yang masing-masing berpeluang nol tidak mengubah total peluang selang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi peluang terhadap inklusi batas selang kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \lt X \lt b) = P(a \le X \lt b) = P(a \lt X \le b) = P(a \le X \le b)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peubah kontinu, $P(X \le 3) = P(X \lt 3)$ dan komplemen $P(X \ge 3) = 1 - P(X \le 3)$ tanpa perlu menggeser ke $2$ seperti pada bilangan bulat. Latihan: bandingkan sifat ini dengan $X \sim \mathrm{Bin}(10, 0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Sifat ini gugur jika distribusi mempunyai atom/massa diskrit di titik $a$ atau $b$.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda tegas dari disiplin titik ujung pada Buku 07 dan Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksa rumus diskrit $P(X \ge 3) = 1 - P(X \le 2)$ pada variabel kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi notasi dan jembatan menuju densitas</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan huruf kecil $f_X(x)$ untuk PDF dan huruf kapital $F_X(x)$ untuk CDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca notasi $f_X$, $F_X$, dukungan $\mathcal{S}_X$, dan satuan fisik $f_X$ secara konsisten di seluruh Buku 12.</p>
  <h4>Poin bahasan</h4><p>Perbedaan PMF $p_X(k)$ (tanpa satuan, nilai $\le 1$) dan PDF $f_X(x)$ (bersatuan kebalikan dari $x$, bisa melebihi 1); notasi integral tentu [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan PDF $f_X(x)$ adalah $\text{satuan}(X)^{-1}$ sehingga hasil kali $f_X(x)\,dx$ tak bersatuan (peluang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi selang sempit: $P(x \le X \le x + dx) \approx f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X$ adalah panjang dalam meter, maka $f_X(x)$ bersatuan $\text{m}^{-1}$; untuk $X \sim \mathrm{Uniform}(0; 0,5)$ meter, $f_X(x) = 2\,\text{m}^{-1}$ (lebih besar dari 1 dan tetap sah!). Latihan: sebutkan satuan $f_T(t)$ apabila $T$ adalah lama layanan dalam menit.</p>
  <h4>Batas Cakupan</h4><p>Derivasi turunan Radon-Nikodym berada di luar cakupan buku fondasi S1 awal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan seluruh Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menolak fungsi densitas valid hanya karena nilainya melampaui 1 pada suatu selang sempit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi densitas peluang</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan fungsi densitas peluang (PDF), syarat validitasnya, normalisasi konstanta, serta cara menafsirkan tinggi kurva secara tepat.</p>
  <details>
  <summary><h3>A. Dua aksioma validitas fungsi densitas (PDF)</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa syarat non-negatif dan total luas di bawah kurva sama dengan satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu fungsi $f(x)$ merupakan fungsi densitas peluang yang sah.</p>
  <h4>Poin bahasan</h4><p>Syarat 1: $f(x) \ge 0$ untuk semua $x \in \mathbb{R}$; Syarat 2: $\int_{-\infty}^{\infty} f(x)\,dx = 1$; penulisan fungsi sepotong-sepotong dengan indikator [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF (probability density function) $f_X(x)$ dari peubah acak kontinu $X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_X(x) \ge 0 \quad \forall x \in \mathbb{R}$, dan $\int_{-\infty}^{\infty} f_X(x)\,dx = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi $f(x) = 2x$ untuk $0 \le x \le 1$ (dan 0 selainnya) sah karena $2x \ge 0$ pada $[0,1]$ dan $\int_0^1 2x\,dx = [x^2]_0^1 = 1$. Latihan: periksa apakah $f(x) = 1 - x$ pada $[0, 2]$ merupakan PDF sah.</p>
  <h4>Batas Cakupan</h4><p>Nilai $f(x)$ boleh tak hingga di suatu titik terisolasi (misal $\mathrm{Beta}(0,5; 1)$ di $x=0$) selama integralnya tetap konvergen ke 1.</p>
  <h4>Keterkaitan</h4><p>Merupakan padanan kontinu dari dua syarat PMF pada Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa syarat $f(x) \le 1$ (tidak diwajibkan untuk PDF).</p>
  </details>
  <details>
  <summary><h3>B. Menentukan konstanta normalisasi c</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor pengali c agar fungsi non-negatif g(x) memiliki total luas 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan $c \int g(x)\,dx = 1$ untuk memperoleh PDF sah dari kernel fungsi.</p>
  <h4>Poin bahasan</h4><p>Konsep kernel densitas; integrasi fungsi polinom, eksponensial, dan trigonometri sederhana; pengecekan ulang non-negativitas [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta normalisasi $c = \left(\int_{-\infty}^{\infty} g(x)\,dx\right)^{-1}$ dengan syarat integral bernilai positif dan hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(x) = c\,g(x)$ dengan $c = \frac{1}{\int g(x)\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $g(x) = x(1-x)$ pada $[0,1]$, diperoleh $\int_0^1 (x - x^2)\,dx = 1/2 - 1/3 = 1/6$, sehingga $c = 6$ dan $f(x) = 6x(1-x)$. Latihan: cari konstanta normalisasi untuk $g(x) = e^{-3x}$ pada $[0, \infty)$.</p>
  <h4>Batas Cakupan</h4><p>Fungsi yang integralnya divergen (misal $g(x) = 1/x$ pada $[1, \infty)$) tidak dapat dinormalisasi.</p>
  <h4>Keterkaitan</h4><p>Keterampilan dasar yang dipakai terus pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan $c$ bernilai negatif agar integral sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>C. Menafsirkan f(x) sebagai kerapatan relatif, bukan peluang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan arti rasio f(x1)/f(x2) dalam membandingkan seberapa sering nilai muncul di sekitar x1 vs x2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan tinggi kurva PDF melalui perbandingan kerapatan pada dua selang sempit sama lebar.</p>
  <h4>Poin bahasan</h4><p>Rasio $P(X \approx x_1)/P(X \approx x_2) \approx f(x_1)/f(x_2)$; alasan PDF bisa melebihi 1 bila dukungan lebih sempit dari 1 satuan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan peluang (probability density) di titik $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{P(x_1 \le X \le x_1 + \varepsilon)}{P(x_2 \le X \le x_2 + \varepsilon)} \approx \frac{f(x_1)}{f(x_2)}$ untuk $\varepsilon$ sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0,1]$, nilai $f(0,8) = 1,6$ adalah dua kali $f(0,4) = 0,8$. Artinya pengukuran cenderung dua kali lebih sering jatuh di dekat $0,8$ dibanding di dekat $0,4$. Latihan: tafsirkan makna $f(0,5) = 1,5$ pada $f(x) = 6x(1-x)$ dibandingkan $f(0,1) = 0,54$.</p>
  <h4>Batas Cakupan</h4><p>Bila $f(x_2) = 0$, rasio tidak terdefinisi dan hanya menunjukkan selang di sekitar $x_2$ berpeluang jauh lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Menyambung peringatan satuan PDF pada Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut $f(0,8) = 1,6$ sebagai peluang sebesar 160 persen.</p>
  </details>
  <details>
  <summary><h3>D. PDF sepotong-sepotong dan fungsi densitas segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menangani densitas yang rumusnya berubah di beberapa selang (piecewise).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah integral normalisasi dan mengecek kontinuitas sambungan pada PDF sepotong-sepotong.</p>
  <h4>Poin bahasan</h4><p>Bentuk segitiga simetris dan tak simetris; pemecahan domain integral; verifikasi geometri luas segitiga $= \frac{1}{2}\times \text{alas} \times \text{tinggi}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF sepotong-sepotong (piecewise PDF) didefinisikan terpisah pada beberapa subselang saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_{-\infty}^{\infty} f(x)\,dx = \int_{a}^{c} f_1(x)\,dx + \int_{c}^{b} f_2(x)\,dx = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Densitas segitiga pada $[0, 2]$ dengan puncak di $x = 1$ memiliki $f(x) = x$ untuk $0 \le x \le 1$ dan $f(x) = 2 - x$ untuk $1 \lt x \le 2$. Cek luas: $\frac{1}{2}(2)(1) = 1$. Latihan: hitung $P(0,5 \le X \le 1,5)$ memakai pengurangan luas dua segitiga kecil.</p>
  <h4>Batas Cakupan</h4><p>Densitas boleh memiliki lompatan (tak kontinu) di titik batas seperti pada Uniform Kontinu; yang wajib kontinu hanyalah CDF.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perhitungan luas geometris dan integral sepotong pada Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan satu rumus $f_1(x)$ untuk seluruh selang $[0, 2]$ sehingga luasnya tidak lagi 1.</p>
  </details>
  <details>
  <summary><h3>E. Modus dan simetri kurva densitas</h3></summary>
  <p><strong>Catatan:</strong> Menemukan lokasi puncak densitas dan mengenali sumbu simetri f(c - u) = f(c + u).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan modus dari PDF yang terdiferensialkan dan menggunakan simetri untuk mempercepat perhitungan.</p>
  <h4>Poin bahasan</h4><p>Uji turunan $f'(x) = 0$ di interior dukungan dan cek batas ujung; syarat simetri di sekitar $c$: $f(c - u) = f(c + u)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Modus kontinu adalah titik $x$ yang memaksimumkan nilai $f_X(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $f$ simetris terhadap $c$, maka $P(X \le c) = P(X \ge c) = 0,5$ dan (bila mean ada) $E[X] = c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 6x(1-x)$ pada $[0,1]$, $f'(x) = 6 - 12x = 0 \implies x = 0,5$ sebagai modus sekaligus sumbu simetri karena $f(0,5 - u) = 6(0,25 - u^2) = f(0,5 + u)$. Latihan: cari modus $f(x) = 2x$ pada $[0,1]$ (perhatikan berada di titik ujung!).</p>
  <h4>Batas Cakupan</h4><p>Distribusi seperti Uniform memiliki modus tak tunggal (seluruh selang dukungan).</p>
  <h4>Keterkaitan</h4><p>Akan dibandingkan dengan mean dan median pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencari titik $f'(x) = 0$ lalu lupa memeriksa titik ujung dukungan untuk fungsi monoton seperti $f(x) = 2x$ atau $e^{-x}$.</p>
  </details>
  <details>
  <summary><h3>F. Efek perubahan satuan terhadap bentuk dan tinggi PDF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana mengganti meter ke sentimeter memampatkan tinggi PDF 100 kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus penskalaan $f_Y(y) = \frac{1}{|a|} f_X(y/a)$ ketika $Y = aX$ dengan $a \ne 0$.</p>
  <h4>Poin bahasan</h4><p>Konservasi luas probabilitas: saat sumbu mendatar melebar $a$ kali, sumbu tegak menyusut $a$ kali; contoh konversi menit ke detik [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi peluang terhadap pilihan satuan pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $Y = aX$ ($a > 0$): $f_Y(y) = \frac{1}{a} f_X\left(\frac{y}{a}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu tunggu $X$ (menit) bersebaran $\mathrm{Uniform}(0, 10)$ dengan $f_X(x) = 0,1\,\text{menit}^{-1}$, maka dalam detik $Y = 60X$ bersebaran $\mathrm{Uniform}(0, 600)$ dengan $f_Y(y) = \frac{1}{600}\,\text{detik}^{-1}$. Luas tetap $600 \times (1/600) = 1$. Latihan: ubah PDF $f_X(x) = e^{-x}$ (jam) menjadi PDF dalam menit.</p>
  <h4>Batas Cakupan</h4><p>Rumus transformasi non-linear umum (metode Jacobian) dipelajari lebih lanjut pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman satuan fisik densitas dari Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $f_X$ dengan 60 alih-alih membaginya dengan 60 saat mengubah menit ke detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Peluang sebagai luas</h2></summary>
<p><strong>Catatan:</strong> Menghitung peluang peristiwa selang melalui luas geometris di bawah kurva PDF serta integral tentu pada satu atau beberapa bagian dukungan.</p>
  <details>
  <summary><h3>A. Integral tentu densitas di atas selang [a, b]</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan peluang P(a <= X <= b) dengan integral Riemann dari f(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang suatu selang dengan memotong batas integral terhadap dukungan PDF.</p>
  <h4>Poin bahasan</h4><p>Batas efektif adalah $[a, b] \cap \mathcal{S}_X$; sifat aditivitas luas pada dua selang saling lepas; pemakaian komplemen [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang selang kontinu: luas daerah antara kurva $y = f_X(x)$ dan sumbu-$x$ di atas $[a, b]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le X \le b) = \int_a^b f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0,1]$, peluang $P(0,5 \le X \le 2)$ harus memotong batas atas di $1$: $\int_{0,5}^1 2x\,dx = 1 - 0,25 = 0,75$. Latihan: hitung $P(-1 \le X \le 0,3)$ untuk PDF yang sama.</p>
  <h4>Batas Cakupan</h4><p>Integral tak wajar untuk dukungan tak hingga (misal $[0, \infty)$) dievaluasi melalui limit.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai untuk mendefinisikan CDF di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan $2x$ dari $0,5$ sampai $2$ dan memperoleh angka $3,75$ (lebih dari 1!).</p>
  </details>
  <details>
  <summary><h3>B. Metode geometri cepat: persegi panjang, segitiga, dan trapesium</h3></summary>
  <p><strong>Catatan:</strong> Menghindari integral panjang bila kurva PDF tersusun dari garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang selang secara cepat memakai rumus luas bangun datar dasar.</p>
  <h4>Poin bahasan</h4><p>Luas persegi panjang (Uniform), segitiga, dan trapesium (densitas linear); pengecekan ulang memakai integral sebagai verifikasi ganda [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi geometris luas di bawah kurva linear sepotong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Luas trapesium pada $[a, b]$: $\frac{f(a) + f(b)}{2}(b - a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = 2x$ di $[0, 1]$, peluang $P(0,2 \le X \le 0,6)$ adalah trapesium dengan sisi sejajar $0,4$ dan $1,2$ serta lebar $0,4$: $\frac{0,4 + 1,2}{2}(0,4) = 0,32$. Latihan: verifikasi hasil ini memakai integral tentu.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk fungsi linear; untuk kurva lengkung seperti $x^2$ atau $e^{-x}$ wajib memakai integral.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu komputasi pada Bab 8 (Uniform) dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus trapesium pada fungsi kuadrat $6x(1-x)$ dan menganggap hasilnya eksak.</p>
  </details>
  <details>
  <summary><h3>C. Peluang gabungan selang dan aturan komplemen kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menangani kejadian berbentuk {X < a atau X > b} tanpa menghitung dua integral ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang kejadian di luar suatu selang menggunakan $1 - P(a \le X \le b)$.</p>
  <h4>Poin bahasan</h4><p>Aditivitas $P(A \cup B) = P(A) + P(B)$ untuk selang saling lepas; efisiensi komplemen saat dukungan tak terbatas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Komplemen selang tertutup $[a, b]$ adalah $(-\infty, a) \cup (b, \infty)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X \lt a \text{ atau } X > b) = 1 - \int_a^b f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $f(x) = e^{-x}$ pada $[0, \infty)$, peluang $P(X \lt 1 \text{ atau } X > 3) = 1 - \int_1^3 e^{-x}\,dx = 1 - (e^{-1} - e^{-3}) \approx 1 - (0,3679 - 0,0498) = 0,6819$. Latihan: hitung $P(X > 2)$ langsung dan lewat komplemen.</p>
  <h4>Batas Cakupan</h4><p>Bila dua selang bertumpang tindih, wajib mengurangkan luas irisan agar tidak dihitung ganda.</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang pada analisis toleransi kualitas dan batas masa pakai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua peluang selang bertumpang tindih $[0, 3]$ dan $[2, 5]$ tanpa mengurangi $[2, 3]$.</p>
  </details>
  <details>
  <summary><h3>D. Peluang bersyarat sederhana pada selang kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung P(A | B) sebagai rasio luas irisan terhadap luas kejadian syarat B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bersyarat $P(a \le X \le b \mid X \ge c)$ menggunakan rasio integral.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio luas $P(A \cap B)/P(B)$ dengan syarat $P(B) > 0$; makna normalisasi ulang kurva PDF pada daerah $B$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas bersyarat pada kejadian $B$: $f_{X \mid B}(x) = f_X(x)/P(B)$ untuk $x \in B$, dan 0 selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le X \le b \mid X \ge c) = \frac{\int_{\max(a,c)}^b f_X(x)\,dx}{\int_c^{\infty} f_X(x)\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0,1]$, peluang $P(X > 0,8 \mid X > 0,5) = \frac{1 - 0,64}{1 - 0,25} = \frac{0,36}{0,75} = 0,48$. Latihan: hitung $P(0,2 \le X \le 0,6 \mid X \le 0,8)$ untuk densitas yang sama.</p>
  <h4>Batas Cakupan</h4><p>Peluang bersyarat terhadap atom bernilai nol $P(A \mid Y = y)$ membutuhkan definisi densitas gabungan pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci langsung pembuktian sifat tanpa ingatan eksponensial di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $f(c)$ alih-alih $P(X \ge c)$ saat menghitung peluang bersyarat selang.</p>
  </details>
  <details>
  <summary><h3>E. Hampiran jumlah Riemann untuk PDF tanpa antiturunan elementer</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cara menaksir luas ketika integral tidak dapat ditulis dalam bentuk tertutup (seperti kurva normal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir peluang $\int_a^b f(x)\,dx$ memakai aturan titik tengah atau trapesium numerik.</p>
  <h4>Poin bahasan</h4><p>Pembagian $[a,b]$ menjadi $m$ pias selebar $h = (b-a)/m$; penaksiran luas $h \sum f(x_i)$; motivasi penggunaan tabel/perangkat lunak untuk sebaran normal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah Riemann tengah (midpoint rule) untuk aproksimasi integral tentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_a^b f(x)\,dx \approx h \sum_{i=1}^m f\left(a + (i - 0,5)h\right)$ dengan $h = \frac{b-a}{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaksir $P(0 \le Z \le 1) = \int_0^1 \frac{1}{\sqrt{2\pi}}e^{-z^2/2}\,dz$ dengan $m = 2$ pias ($h = 0,5$): titik tengah $0,25$ ($\phi \approx 0,3867$) dan $0,75$ ($\phi \approx 0,3011$), memberi taksiran $0,5(0,6878) = 0,3439$ (nilai eksak $0,3413$, galat kecil 0,0026!). Latihan: taksir $P(0 \le Z \le 1)$ dengan $m = 1$ pias di $z = 0,5$.</p>
  <h4>Batas Cakupan</h4><p>Metode numerik presisi tinggi seperti kuadratur Gauss berada di ranah analisis numerik.</p>
  <h4>Keterkaitan</h4><p>Menjembatani keterbatasan integrasi simbolik ke Bab 11 (Normal).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketiadaan antiturunan elementer berarti integral peluangnya tidak ada atau tidak bisa dihitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fungsi sebaran kumulatif kontinu</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan CDF F(x) = P(X <= x), sifat monoton dan limitnya, serta pencarian kuantil dan median melalui invers CDF.</p>
  <details>
  <summary><h3>A. Definisi dan empat sifat wajib CDF kontinu</h3></summary>
  <p><strong>Catatan:</strong> Merinci syarat agar suatu fungsi F(x) sah menjadi CDF dari peubah acak kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keempat sifat CDF kontinu: tak turun, kontinu, limit $-\infty$ bernilai 0, dan limit $+\infty$ bernilai 1.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dengan CDF diskrit (kontinu vs tangga); batas $0 \le F(x) \le 1$; ketiadaan lompatan (jump) di seluruh garis bilangan real [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi sebaran kumulatif (CDF) $F_X(x) = P(X \le x)$ untuk semua $x \in \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lim_{x \to -\infty} F(x) = 0$, $\lim_{x \to +\infty} F(x) = 1$, $x_1 \le x_2 \implies F(x_1) \le F(x_2)$, dan $F$ kontinu di setiap $x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0,1]$, diperoleh $F(x) = 0$ ($x \lt 0$), $F(x) = x^2$ ($0 \le x \le 1$), dan $F(x) = 1$ ($x > 1$). Cek sambungan: $F(0) = 0$ dan $F(1) = 1$, mulus tanpa loncatan. Latihan: periksa apakah $F(x) = 1 - e^{-2x}$ untuk $x \ge 0$ (dan 0 selainnya) adalah CDF kontinu sah.</p>
  <h4>Batas Cakupan</h4><p>CDF kontinu yang tidak terdiferensialkan (seperti sebaran Cantor) berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung CDF tangga dari Buku 07 dan menjadi masukan utama bagi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis CDF hanya di selang dukungan $[0,1]$ dan lupa mendefinisikannya sebagai $0$ di kiri serta $1$ di kanan.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang selang dari selisih CDF</h3></summary>
  <p><strong>Catatan:</strong> Memakai F(b) - F(a) untuk menghitung peluang tanpa perlu mengintegralkan ulang setiap saat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi setiap bentuk peluang selang menjadi selisih nilai fungsi $F(x)$.</p>
  <h4>Poin bahasan</h4><p>Aturan $P(a \le X \le b) = F(b) - F(a)$; peluang ekor kanan $P(X > a) = 1 - F(a)$; kemudahan mengevaluasi banyak pertanyaan sekaligus [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi sintasan (survival function) $S_X(x) = P(X > x) = 1 - F_X(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le X \le b) = F_X(b) - F_X(a)$ dan $P(X > a) = 1 - F_X(a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $F(x) = x^2$ pada $[0,1]$: $P(0,3 \le X \le 0,7) = 0,49 - 0,09 = 0,40$, dan $P(X > 0,8) = 1 - 0,64 = 0,36$. Latihan: hitung $P(0,5 \le X \le 2)$ memakai definisi penuh $F(x)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tanpa koreksi titik ujung karena $F$ kontinu di $a$ dan $b$.</p>
  <h4>Keterkaitan</h4><p>Menggantikan integrasi berulang dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(X > 0,8)$ sebagai $F(0,8) = 0,64$ alih-alih $1 - F(0,8) = 0,36$.</p>
  </details>
  <details>
  <summary><h3>C. Mencari kuantil, persentil, dan median lewat invers CDF</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan F(q) = p untuk menemukan ambang nilai q pada persentil ke-100p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung median ($p=0,5$), kuartil ($p=0,25$ dan $0,75$), dan kuantil umum $q_p$ dari CDF kontinu.</p>
  <h4>Poin bahasan</h4><p>Definisi $q_p = F^{-1}(p)$ bila $F$ naik tegas pada dukungan; makna rentang antar-kuartil (IQR $= Q_3 - Q_1$); perbandingan median terhadap mean pada distribusi menceng [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantil ke-$p$ (untuk $0 \lt p \lt 1$) adalah bilangan $q_p$ yang memenuhi $F_X(q_p) = p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Median $m$ memenuhi $F(m) = 0,5$; $Q_1$ memenuhi $F(Q_1) = 0,25$; $Q_3$ memenuhi $F(Q_3) = 0,75$; $\mathrm{IQR} = Q_3 - Q_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(x) = x^2$ pada $[0,1]$, median memenuhi $m^2 = 0,5 \implies m = \sqrt{0,5} \approx 0,7071$. Kuartil bawah $Q_1 = 0,5$ dan kuartil atas $Q_3 = \sqrt{0,75} \approx 0,8660$, sehingga $\mathrm{IQR} \approx 0,3660$. Latihan: cari median untuk $F(x) = 1 - e^{-\lambda x}$ ($x \ge 0$).</p>
  <h4>Batas Cakupan</h4><p>Jika CDF mendatar di suatu selang pada level $p$, kuantil diambil sebagai infimum $\inf\{x : F(x) \ge p\}$.</p>
  <h4>Keterkaitan</h4><p>Akan dipakai langsung pada perencanaan ambang layanan di Bab 15 dan garansi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung median dengan mengevaluasi $F(0,5)$ alih-alih menyelesaikan $F(m) = 0,5$.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun CDF sepotong-sepotong dari PDF sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan luas kumulatif dari potongan sebelumnya agar CDF tetap tersambung kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegralkan PDF sepotong-sepotong menjadi CDF lengkap dengan batas sambungan yang cocok.</p>
  <h4>Poin bahasan</h4><p>Akumulasi batas bawah: pada potongan kedua $[c, b]$, wajib menulis $F(x) = F(c) + \int_c^x f_2(t)\,dt$; verifikasi sambungan di $x = c$ dan $x = b$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta sambungan kumulatif $F(c)$ dari subselang terdahulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $x \in [c, b]$: $F(x) = \int_a^c f_1(t)\,dt + \int_c^x f_2(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada densitas segitiga $[0, 2]$ ($f(x)=x$ di $[0,1]$, $f(x)=2-x$ di $[1,2]$): untuk $0 \le x \le 1$, $F(x) = x^2/2$. Di $x = 1$, $F(1) = 0,5$. Maka untuk $1 \lt x \le 2$, $F(x) = 0,5 + \int_1^x (2 - t)\,dt = 2x - x^2/2 - 1$. Cek: $F(2) = 4 - 2 - 1 = 1$. Latihan: cari nilai $F(1,5)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sambungan turunan kedua (kelengkungan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan PDF sepotong-sepotong pada Bab 2 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan $F(1) = 0,5$ pada potongan kedua sehingga CDF melompat mundur ke 0 di $x = 1$.</p>
  </details>
  <details>
  <summary><h3>E. Fungsi kuantil dan simulasi transformasi invers</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membangkitkan data acak dari distribusi kontinu mana pun menggunakan U ~ Uniform(0,1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode transformasi invers $X = F^{-1}(U)$ untuk menyimulasikan realisasi variabel kontinu.</p>
  <h4>Poin bahasan</h4><p>Bukti satu baris: $P(F^{-1}(U) \le x) = P(U \le F(x)) = F(x)$; penerapan langsung pada $\mathrm{Exp}(\lambda)$ dan $F(x)=x^2$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma pembangkitan sampel transformasi invers (universality of the Uniform).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $U \sim \mathrm{Uniform}(0,1)$, lalu hitung $X = F^{-1}(U)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $F(x) = 1 - e^{-\lambda x}$, inversnya $F^{-1}(u) = -\frac{1}{\lambda}\ln(1 - u)$. Karena $1 - U$ juga $\mathrm{Uniform}(0,1)$, cukup memakai $X = -\frac{1}{\lambda}\ln(U)$. Untuk $u = 0,25$ dan $\lambda = 2$, didapat $x = -0,5\ln(0,25) \approx 0,6931$. Latihan: tuliskan rumus simulasi untuk $F(x) = x^3$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sebaran tanpa invers tertutup seperti Normal, diperlukan algoritma lain seperti Box-Muller.</p>
  <h4>Keterkaitan</h4><p>Memperluas ide simulasi Bernoulli dari Buku 10 ke domain kontinu.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\ln(u)$ tanpa tanda minus sehingga menghasilkan waktu tunggu negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hubungan densitas dan kumulatif</h2></summary>
<p><strong>Catatan:</strong> Menyatukan PDF dan CDF melalui Teorema Dasar Kalkulus sebagai dua sisi mata uang yang saling memulihkan lewat integrasi dan diferensiasi.</p>
  <details>
  <summary><h3>A. Teorema Dasar Kalkulus sebagai jembatan PDF dan CDF</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan f(x) = F'(x) di setiap titik tempat f kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memulihkan PDF dari CDF melalui diferensiasi serta memulihkan CDF dari PDF melalui integrasi.</p>
  <h4>Poin bahasan</h4><p>Arah maju: $F(x) = \int_{-\infty}^x f(t)\,dt$; arah balik: $f(x) = \frac{d}{dx}F(x)$ di setiap titik kontinuitas; kewajiban memakai variabel boneka $t$ di dalam integral [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan diferensial-integral timbal balik antara PDF dan CDF.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F_X(x) = \int_{-\infty}^x f_X(t)\,dt \iff f_X(x) = F_X'(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diketahui $F(x) = 1 - e^{-3x}$ untuk $x \ge 0$ (dan 0 untuk $x \lt 0$), maka turunannya memberi $f(x) = 3e^{-3x}$ untuk $x \ge 0$ dan 0 untuk $x \lt 0$. Latihan: turunkan $F(x) = \frac{x^3}{8}$ pada $[0, 2]$ untuk memperoleh PDF dan periksa total luasnya.</p>
  <h4>Batas Cakupan</h4><p>Di titik sudut seperti $x = 0$ pada Eksponensial, turunan dua sisi tidak ada sehingga nilai $f(0)$ boleh ditetapkan sesuai konvensi tanpa mengubah peluang.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 dan Bab 4 menjadi satu kesatuan analitis.</p>
  <h4>Kesalahan umum</h4><p>Menulis $F(x) = \int_{-\infty}^x f(x)\,dx$ (mencampur batas atas $x$ dengan variabel integrasi $x$).</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi sifat CDF dari tanda dan kelengkungan PDF</h3></summary>
  <p><strong>Catatan:</strong> Membaca bentuk grafik CDF (kemiringan, titik belok) langsung dari grafik PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana puncak PDF menjadi titik belok paling curam pada grafik CDF.</p>
  <h4>Poin bahasan</h4><p>Karena $F' = f \ge 0$, CDF selalu tak turun; karena $F'' = f'$, CDF cekung ke atas saat PDF naik dan cekung ke bawah saat PDF turun; titik belok CDF tepat di modus PDF [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik belok (inflection point) kurva CDF terjadi saat $f'(x)$ berubah tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(x)$ naik $\implies F''(x) > 0$; $f(x)$ turun $\implies F''(x) \lt 0$; modus PDF $\implies$ kemiringan maksimum CDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sebaran Normal, PDF memuncak di $\mu$, maka CDF berbentuk kurva-S yang paling curam di $x = \mu$, cekung ke atas untuk $x \lt \mu$, dan cekung ke bawah untuk $x > \mu$. Latihan: gambarkan secara kualitatif bentuk CDF dari PDF berbentuk huruf U.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan visual ini mengasumsikan PDF kontinu dan terdiferensialkan pada interior dukungan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Bab 2 Subbab E dengan bentuk kurva-S Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai CDF ikut turun pada bagian ketika kurva PDF mulai menurun.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan dukungan dari daerah tempat F'(x) > 0</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batas bawah dan atas dukungan ketika yang diketahui hanya rumus CDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dukungan $\mathcal{S}_X$ dari potongan CDF tempat fungsi benar-benar naik.</p>
  <h4>Poin bahasan</h4><p>Selang tempat $F(x) = 0$ (kiri dukungan) dan $F(x) = 1$ (kanan dukungan) memiliki turunan 0 sehingga tidak termasuk dukungan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dukungan PDF dari CDF: penutupan himpunan $\{x : F'(x) > 0\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas: $a = \sup\{x : F(x) = 0\}$ dan $b = \inf\{x : F(x) = 1\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $F(x) = 0$ ($x \lt 2$), $F(x) = (x-2)/5$ ($2 \le x \le 7$), dan $F(x) = 1$ ($x > 7$), maka dukungannya tepat $[2, 7]$ dengan $f(x) = 1/5$ pada $[2, 7]$. Latihan: tentukan dukungan dari $F(x) = 1 - 1/x^2$ untuk $x \ge 1$ (dan 0 selainnya).</p>
  <h4>Batas Cakupan</h4><p>Pada sebaran bimodal dengan celah kosong di tengah, CDF konstan datar di celah tersebut.</p>
  <h4>Keterkaitan</h4><p>Akan dipakai dalam latihan identifikasi distribusi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rumus turunan $f(x) = 2/x^3$ tetap berlaku di $x \lt 1$ padahal di sana $F(x) = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi CDF menuju PDF: metode langsung sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan teknik mencari PDF dari Y = g(X) dengan menurunkan CDF F_Y(y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan PDF dari $Y = aX + b$, $Y = X^2$ ($X \ge 0$), atau $Y = e^X$ melalui dua langkah: cari $F_Y(y)$ lalu turunkan.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tulis $F_Y(y) = P(g(X) \le y)$ lalu ubah ke $F_X$; Langkah 2: turunkan terhadap $y$ memakai aturan rantai [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode CDF untuk transformasi satu peubah acak kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $g$ naik tegas: $F_Y(y) = F_X(g^{-1}(y))$ sehingga $f_Y(y) = f_X(g^{-1}(y)) \frac{d}{dy} g^{-1}(y)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan $X \sim \mathrm{Uniform}(0, 1)$ dan $Y = X^2$. Untuk $0 \le y \le 1$, $F_Y(y) = P(X^2 \le y) = P(X \le \sqrt{y}) = \sqrt{y}$. Turunkan: $f_Y(y) = \frac{1}{2\sqrt{y}}$ untuk $0 \lt y \le 1$. Latihan: cari PDF $Y = 2X + 3$ untuk $X \sim \mathrm{Exp}(1)$.</p>
  <h4>Batas Cakupan</h4><p>Transformasi banyak-ke-satu kompleks (seperti $Y = X^2$ pada $\mathbb{R}$) dan Jacobian multivariat dibahas mendalam di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Memperluas penskalaan linear Bab 2 Subbab F ke transformasi monoton umum.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $F_Y(y) = F_X(\sqrt{y})$ tanpa mengalikan turunan dalam $\frac{1}{2\sqrt{y}}$.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan diskrit vs kontinu untuk PDF/CDF</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan operator jumlah dan selisih (diskrit) dengan operator integral dan turunan (kontinu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan rumus peluang diskrit secara tepat ke padanan kalkulus kontinu.</p>
  <h4>Poin bahasan</h4><p>Padanan: PMF $p(k)$ vs PDF $f(x)$; sigma $\sum$ vs integral $\int$; lompatan $F(k)-F(k^-)$ vs turunan $F'(x)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kamus korespondensi diskrit-kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total: $\sum p(k)=1 \leftrightarrow \int f(x)\,dx=1$; Harapan: $\sum k p(k) \leftrightarrow \int x f(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam analisis buku ini, setiap formula yang dahulu memakai sigma dan selisih kini berganti menjadi integral dan turunan; tidak ada konsep dasar yang berubah, hanya alat hitungnya. Latihan: tuliskan padanan kontinu dari $p_X(k) = F_X(k) - F_X(k-1)$.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi formal antara jumlah Riemann dan integral tidak dibuktikan di bab pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi mulus ke nilai harapan dan varian kontinu pada Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur simbol sigma diskrit untuk menjumlahkan densitas kontinu $f(x)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Nilai harapan kontinu</h2></summary>
<p><strong>Catatan:</strong> Memperluas konsep pusat massa dan rata-rata tertimbang ke integral kontinu, lengkap dengan LOTUS, simetri, dan syarat konvergensi mutlak.</p>
  <details>
  <summary><h3>A. Definisi E[X] sebagai integral pusat massa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik keseimbangan kurva PDF menggunakan integral x f(x) dx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai harapan $E[X] = \int_{-\infty}^{\infty} x f_X(x)\,dx$ untuk PDF berdukungan hingga maupun tak hingga.</p>
  <h4>Poin bahasan</h4><p>Analogi fisika titik berat pelat datar homogen; syarat keberadaan konvergensi mutlak $\int |x| f(x)\,dx \lt \infty$; contoh batas tak ada (sebaran Cauchy) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan kontinu $E[X] = \int_{-\infty}^{\infty} x f_X(x)\,dx$ bila $\int_{-\infty}^{\infty} |x| f_X(x)\,dx \lt \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mu = E[X] = \int_{-\infty}^{\infty} x f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0, 1]$: $E[X] = \int_0^1 x(2x)\,dx = \int_0^1 2x^2\,dx = 2/3 \approx 0,6667$. Latihan: hitung $E[X]$ untuk $f(x) = 3x^2$ pada $[0, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Jika $\int |x| f(x)\,dx = \infty$ seperti pada Cauchy $f(x) = \frac{1}{\pi(1+x^2)}$, nilai harapan dinyatakan tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Menyambung definisi harapan diskrit dari Buku 07 ke bentuk integral.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap distribusi simetris (termasuk Cauchy) otomatis mempunyai $E[X] = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Hukum statistikwan bawah sadar (LOTUS) kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung E[g(X)] langsung tanpa perlu mencari PDF dari Y = g(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai harapan fungsi $g(X)$ menggunakan $\int_{-\infty}^{\infty} g(x) f_X(x)\,dx$.</p>
  <h4>Poin bahasan</h4><p>Rumus LOTUS kontinu; contoh momen ke-$k$ ($g(x)=x^k$) dan harapan fungsi biaya; penghematan langkah dibanding transformasi PDF [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTUS (Law of the Unconscious Statistician) versi kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[g(X)] = \int_{-\infty}^{\infty} g(x) f_X(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X \sim \mathrm{Uniform}(0, 1)$, $E[X^2] = \int_0^1 x^2(1)\,dx = 1/3$ dan $E[e^X] = \int_0^1 e^x\,dx = e - 1 \approx 1,7183$. Latihan: hitung $E[\sqrt{X}]$ untuk $f(x) = 2x$ pada $[0, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Fungsi $g$ diasumsikan terukur Borel dan integral mutlaknya konvergen.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat langsung untuk menghitung $E[X^2]$ pada Bab 7 dan MGF pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $E[g(X)]$ dengan $g(E[X])$ saat $g$ tidak linear (misal mengira $E[X^2] = (E[X])^2$).</p>
  </details>
  <details>
  <summary><h3>C. Linearitas harapan dan penggunaan simetri</h3></summary>
  <p><strong>Catatan:</strong> Memakai sifat E[aX+b] = aE[X]+b dan sumbu simetri untuk menemukan mean tanpa integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan $E[X]$ seketika dari simetri PDF serta menghitung harapan transformasi linear $aX + b$.</p>
  <h4>Poin bahasan</h4><p>Bukti linearitas dari linearitas integral Riemann; bila $f(c-u) = f(c+u)$ dan mean ada, maka $E[X] = c$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Titik pusat simetri $c$ dari fungsi densitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[aX + b] = aE[X] + b$; simetri terhadap $c \implies E[X] = c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada densitas segitiga simetris pada $[2, 8]$, pusat simetri langsung berada di $c = 5$ sehingga $E[X] = 5$ tanpa menghitung satu pun integral. Bila $Y = 3X - 4$, maka $E[Y] = 3(5) - 4 = 11$. Latihan: hitung $E[X]$ untuk $f(x) = \frac{3}{4}(1 - x^2)$ pada $[-1, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Syarat keberadaan mean tetap harus dipenuhi sebelum memakai argumen simetri.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat simetri Bab 2 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simetri selalu menghasilkan $E[X] = 0$ (hanya benar bila sumbu simetri tepat di $c = 0$).</p>
  </details>
  <details>
  <summary><h3>D. Rumus ekor (tail integral) untuk peubah tak negatif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung E[X] dengan mengintegralkan fungsi sintasan P(X > x) dari 0 sampai tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menerapkan rumus $E[X] = \int_0^{\infty} P(X > x)\,dx$ untuk peubah kontinu tak negatif.</p>
  <h4>Poin bahasan</h4><p>Bukti lewat integral parsial $\int_0^\infty x f(x)\,dx = \int_0^\infty S(x)\,dx$; efisiensi tinggi saat CDF berbentuk sederhana seperti $1 - e^{-\lambda x}$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi sintasan $S_X(x) = P(X > x) = 1 - F_X(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $X \ge 0$: $E[X] = \int_0^{\infty} P(X > x)\,dx = \int_0^{\infty} (1 - F_X(x))\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X \sim \mathrm{Exp}(\lambda)$ dengan $P(X > x) = e^{-\lambda x}$, langsung diperoleh $E[X] = \int_0^{\infty} e^{-\lambda x}\,dx = \frac{1}{\lambda}$ tanpa integral parsial! Latihan: hitung $E[X]$ untuk $F(x) = x^2$ pada $[0, 1]$ menggunakan rumus ekor $\int_0^1 (1 - x^2)\,dx$.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya berlaku bila $P(X \ge 0) = 1$; bila ada bagian negatif, perlu suku $-\int_{-\infty}^0 F(x)\,dx$.</p>
  <h4>Keterkaitan</h4><p>Padanan kontinu dari rumus ekor diskrit $\sum_{k=0}^\infty P(X > k)$ pada Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan $F_X(x)$ alih-alih $1 - F_X(x)$ pada selang $[0, \infty)$.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan mean, median, dan modus pada kurva menceng</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arah pergeseran ketiga ukuran pemusatan akibat ekor panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi urutan relatif modus, median, dan mean pada distribusi simetris, menceng kanan, dan menceng kiri.</p>
  <h4>Poin bahasan</h4><p>Menceng kanan (misal pendapatan, waktu layanan): modus $\lt$ median $\lt$ mean; menceng kiri: mean $\lt$ median $\lt$ modus; simetris unimodal: ketiganya sama [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas mean terhadap nilai ekstrem (ekor panjang) versus ketahanan (robustness) median.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek pada $f(x) = 2x$ di $[0,1]$ (menceng kiri): mean $2/3 \approx 0,667$, median $\sqrt{0,5} \approx 0,707$, modus $1,000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $X \sim \mathrm{Exp}(1)$ (menceng kanan): modus $= 0$, median $= \ln 2 \approx 0,693$, dan mean $= 1,000$. Pola $0 \lt 0,693 \lt 1$ memperlihatkan tarikan ekor kanan. Latihan: urutkan ketiga ukuran ini untuk $f(x) = 3x^2$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Untuk distribusi bimodal atau sangat ganjil, urutan heuristik modus-median-mean dapat menyimpang.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab E (modus) dan Bab 4 Subbab C (median).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa 50 persen data pasti berada di bawah nilai mean.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Varian kontinu</h2></summary>
<p><strong>Catatan:</strong> Mengukur penyebaran di sekitar mean memakai integral kuadrat simpangan, sifat skala, dan fungsi pembangkit momen kontinu.</p>
  <details>
  <summary><h3>A. Definisi varian dan rumus pintas E[X^2] - (E[X])^2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua rumus setara untuk menghitung varian kontinu secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\mathrm{Var}(X)$ dan $\mathrm{SD}(X)$ memakai rumus pintas $E[X^2] - \mu^2$.</p>
  <h4>Poin bahasan</h4><p>Definisi pusat $\mathrm{Var}(X) = \int (x - \mu)^2 f(x)\,dx$; penjabaran kuadrat menghasilkan $E[X^2] - (E[X])^2$; sifat non-negatif $\mathrm{Var}(X) \ge 0$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Varian $\sigma^2 = \mathrm{Var}(X)$ (satuan kuadrat dari $X$) dan simpangan baku $\sigma = \sqrt{\mathrm{Var}(X)}$ (satuan sama dengan $X$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(X) = \int_{-\infty}^{\infty} x^2 f_X(x)\,dx - \left(\int_{-\infty}^{\infty} x f_X(x)\,dx\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0, 1]$: $E[X] = 2/3$ dan $E[X^2] = \int_0^1 2x^3\,dx = 1/2$. Maka $\mathrm{Var}(X) = 1/2 - 4/9 = 1/18 \approx 0,0556$ dan $\mathrm{SD}(X) = 1/\sqrt{18} \approx 0,2357$. Latihan: hitung varian $f(x) = 3x^2$ pada $[0, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Bila $E[X^2] = \infty$, varian bernilai tak hingga meski $E[X]$ tetap ada.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung LOTUS dari Bab 6 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mendapatkan varian negatif akibat lupa menguadratkan $\mu$ atau salah tanda pada batas integral.</p>
  </details>
  <details>
  <summary><h3>B. Sifat geseran dan skala varian kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Var(aX + b) = a^2 Var(X) dan SD(aX + b) = |a| SD(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak transformasi satuan (seperti Celsius ke Fahrenheit atau jam ke menit) terhadap varian dan simpangan baku.</p>
  <h4>Poin bahasan</h4><p>Konstanta geseran $b$ tidak mengubah penyebaran; faktor skala $a$ dikuadratkan pada varian dan dimutlakkan pada simpangan baku [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi penyebaran terhadap translasi (pergeseran sumbu).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$ dan $\mathrm{SD}(aX + b) = |a|\,\mathrm{SD}(X)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu harian memiliki $\mathrm{SD}(C) = 2\,^\circ\text{C}$, maka dalam Fahrenheit $F = 1,8C + 32$, simpangan bakunya adalah $1,8(2) = 3,6\,^\circ\text{F}$ (penambahan 32 tidak berpengaruh). Latihan: hitung $\mathrm{Var}(10 - 3X)$ bila $\mathrm{Var}(X) = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk transformasi non-linear seperti $X^2$ atau $e^X$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus pembakuan $Z = (X - \mu)/\sigma$ di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\mathrm{SD}(-3X) = -3\,\mathrm{SD}(X)$ (simpangan baku tidak boleh negatif).</p>
  </details>
  <details>
  <summary><h3>C. Pembakuan (standardisasi) peubah acak kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menggeser mean menjadi 0 dan menskalakan simpangan baku menjadi 1 lewat skor-Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membakukan sembarang peubah kontinu bermomen dua hingga menjadi $Z = (X - \mu)/\sigma$ dan membuktikan $E[Z] = 0$, $\mathrm{Var}(Z) = 1$.</p>
  <h4>Poin bahasan</h4><p>Transformasi $Z = (X - \mu)/\sigma$; sifat tak bersatuan dari $Z$; kemudahan membandingkan posisi relatif antar-skala [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skor baku (z-score) $Z = \frac{X - \mu}{\sigma}$ dengan $\sigma > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[Z] = 0$ dan $\mathrm{Var}(Z) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 2x$ pada $[0,1]$ ($\mu = 2/3, \sigma = 1/\sqrt{18}$), nilai $x = 1$ memiliki skor baku $z = (1/3)\sqrt{18} = \sqrt{2} \approx 1,414$ (1,41 simpangan baku di atas rata-rata). Latihan: hitung skor baku untuk median $x = \sqrt{0,5}$.</p>
  <h4>Batas Cakupan</h4><p>Pembakuan selalu menghasilkan mean 0 dan varian 1, tetapi tidak mengubah bentuk dasar distribusi (sebaran menceng tetap menceng!).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan utama menuju sebaran Normal Baku pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira pembakuan otomatis mengubah distribusi apa pun menjadi distribusi Normal.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi pembangkit momen (MGF) kontinu</h3></summary>
  <p><strong>Catatan:</strong> Memperluas definisi MGF ke integral eksponensial untuk menghitung momen tingkat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $M_X(t) = \int e^{tx} f_X(x)\,dx$ dan mengekstrak $E[X]$ serta $E[X^2]$ lewat turunan di $t = 0$.</p>
  <h4>Poin bahasan</h4><p>Domain konvergensi terbuka di sekitar $t = 0$; hubungan $M_X^{(k)}(0) = E[X^k]$; sifat transformasi $M_{aX+b}(t) = e^{bt} M_X(at)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>MGF kontinu $M_X(t) = E[e^{tX}]$ bila bernilai hingga pada suatu selang $(-h, h)$ dengan $h > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$M_X(t) = \int_{-\infty}^{\infty} e^{tx} f_X(x)\,dx$, $M_X'(0) = E[X]$, $M_X''(0) = E[X^2]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $M_X(t) = \frac{2}{2 - t}$ untuk $t \lt 2$, maka $M_X'(t) = \frac{2}{(2-t)^2} \implies E[X] = 1/2$, dan $M_X''(t) = \frac{4}{(2-t)^3} \implies E[X^2] = 1/2$, sehingga $\mathrm{Var}(X) = 1/2 - 1/4 = 1/4$. Latihan: cek bentuk $M_X(t)$ ini dengan MGF $\mathrm{Exp}(2)$ pada Bab 9.</p>
  <h4>Batas Cakupan</h4><p>Sebaran berekor sangat berat seperti Lognormal tidak memiliki MGF hingga untuk $t > 0$.</p>
  <h4>Keterkaitan</h4><p>Padanan kontinu dari MGF diskrit pada Buku 07 dan Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi $M_X(t)$ di titik luar domain konvergensinya seperti $t = 2$ pada $2/(2-t)$.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari jebakan varian nol dan perbandingan IQR vs SD</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kapan penyebaran sebaiknya diringkas dengan simpangan baku versus rentang antar-kuartil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara $\mathrm{SD}$ dan $\mathrm{IQR}$ untuk merangkum sebaran kontinu simetris maupun menceng.</p>
  <h4>Poin bahasan</h4><p>Pada distribusi menceng kuat atau berekor berat, $\mathrm{SD}$ tertarik jauh oleh ekor sedangkan $\mathrm{IQR} = Q_3 - Q_1$ tetap stabil; rasio $\mathrm{IQR}/\mathrm{SD} \approx 1,35$ pada Normal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran penyebaran tahan pencilan (robust spread) IQR.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{IQR} = F^{-1}(0,75) - F^{-1}(0,25)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Exp}(1)$, $\mathrm{SD} = 1$, sedangkan $Q_1 = \ln(4/3) \approx 0,2877$ dan $Q_3 = \ln(4) \approx 1,3863$, memberi $\mathrm{IQR} \approx 1,0986$. Pada sebaran Pareto berekor berat, $\mathrm{SD}$ bahkan bisa tak hingga sementara $\mathrm{IQR}$ tetap bilangan kecil. Latihan: hitung rasio $\mathrm{IQR}/\mathrm{SD}$ untuk $\mathrm{Uniform}(0, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran penyebaran MAD (median absolute deviation).</p>
  <h4>Keterkaitan</h4><p>Menutup teori umum peubah kontinu sebelum memasuki tiga keluarga utama: Uniform, Eksponensial, dan Normal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathrm{Var}(X) = 0$ bisa terjadi pada peubah acak kontinu berdensitas (semua PDF sejati punya $\mathrm{Var}(X) > 0$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sebaran seragam kontinu</h2></summary>
<p><strong>Catatan:</strong> Membedah keluarga kontinu paling sederhana Uniform(a, b) di mana setiap subselang sama panjang memiliki peluang persis sama.</p>
  <details>
  <summary><h3>A. Definisi PDF, CDF, dan syarat parameter Uniform(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan densitas datar 1/(b-a) dan CDF linear naik dari 0 ke 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan PDF dan CDF sebaran $\mathrm{Uniform}(a, b)$ dengan $-\infty \lt a \lt b \lt \infty$ serta menghitung peluang subselang.</p>
  <h4>Poin bahasan</h4><p>Dukungan $[a, b]$; tinggi PDF konstan $1/(b-a)$; CDF berbentuk garis miring $(x-a)/(b-a)$ pada $[a, b]$; peluang hanya bergantung pada panjang subselang [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X \sim \mathrm{Uniform}(a, b)$ berarti $f_X(x) = \frac{1}{b-a}$ untuk $a \le x \le b$ dan 0 selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F_X(x) = \frac{x-a}{b-a}$ ($a \le x \le b$); untuk $[c, d] \subseteq [a, b]$ berlaku $P(c \le X \le d) = \frac{d-c}{b-a}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bus datang teratur setiap 15 menit dan penumpang tiba secara acak: waktu tunggu $T \sim \mathrm{Uniform}(0, 15)$ menit. Peluang menunggu kurang dari 4 menit adalah $4/15 \approx 0,2667$, dan peluang menunggu antara 5 hingga 10 menit adalah $5/15 = 1/3$. Latihan: hitung $F_T(12)$ dan $P(T > 12)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada distribusi Uniform Kontinu sah pada selang tak terbatas seperti $[0, \infty)$ atau $\mathbb{R}$ karena luas tidak bisa bernilai 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi padanan kontinu dari Uniform Diskrit pada Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang selang selalu $d - c$ tanpa membaginya dengan panjang total $b - a$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan mean, varian, dan simpangan baku Uniform</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan E[X] = (a+b)/2 dan Var(X) = (b-a)^2/12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean, varian, dan simpangan baku $\mathrm{Uniform}(a, b)$ serta menjelaskan faktor pembagi 12.</p>
  <h4>Poin bahasan</h4><p>Mean langsung dari simetri titik tengah $(a+b)/2$; varian dihitung lewat $\mathrm{Uniform}(0,1)$ ($E[U^2]-E[U]^2 = 1/3 - 1/4 = 1/12$) lalu diskalakan dengan $(b-a)^2$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku $U \sim \mathrm{Uniform}(0, 1)$ dengan $X = a + (b-a)U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = \frac{a+b}{2}$, $\mathrm{Var}(X) = \frac{(b-a)^2}{12}$, dan $\mathrm{SD}(X) = \frac{b-a}{\sqrt{12}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk waktu tunggu bus $T \sim \mathrm{Uniform}(0, 15)$ menit, rata-rata waktu tunggu adalah $7,5$ menit, varian adalah $225/12 = 18,75$, dan simpangan baku adalah $15/\sqrt{12} \approx 4,33$ menit. Latihan: hitung mean dan simpangan baku galat pembulatan $E \sim \mathrm{Uniform}(-0,5; 0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari Uniform Diskrit $\{a, \text{hingga } b\}$ yang variannya $((b-a+1)^2 - 1)/12$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat skala varian Bab 7 Subbab B secara elegan.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor pembagi varian Uniform Kontinu adalah 4 atau 6 alih-alih 12.</p>
  </details>
  <details>
  <summary><h3>C. Invariansi pergeseran dan universalitas Uniform(0,1)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa U ~ Uniform(0,1) adalah fondasi simulasi hampir seluruh sebaran lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi $\mathrm{Uniform}(a, b)$ ke $\mathrm{Uniform}(0, 1)$ dan menerapkan sifat $F_X(X) \sim \mathrm{Uniform}(0, 1)$.</p>
  <h4>Poin bahasan</h4><p>Standarisasi linier $U = (X-a)/(b-a)$; transformasi integral peluang (probability integral transform): untuk sembarang kontinu $X$, peubah $Y = F_X(X)$ selalu bersebaran $\mathrm{Uniform}(0,1)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi integral peluang $Y = F_X(X)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $X$ kontinu dengan CDF naik tegas, maka $P(F_X(X) \le u) = P(X \le F_X^{-1}(u)) = F_X(F_X^{-1}(u)) = u$.</p>
  <h4>Contoh &amp; latihan</h4><p>Prinsip ini adalah kebalikan tepat dari simulasi transformasi invers $X = F^{-1}(U)$ pada Bab 4 Subbab E, dan menjadi dasar perhitungan nilai-$p$ dalam uji hipotesis. Latihan: tunjukkan bahwa $1 - U$ juga bersebaran $\mathrm{Uniform}(0, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk peubah acak diskrit, $F_X(X)$ tidak bersebaran seragam kontinu melainkan mengambil beberapa nilai lompatan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab E dan Bab 5 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira $X^2$ bersebaran $\mathrm{Uniform}(0,1)$ saat $X \sim \mathrm{Uniform}(0,1)$ (sebenarnya $f(y) = 1/(2\sqrt{y})$).</p>
  </details>
  <details>
  <summary><h3>D. MGF, kuantil, dan kemencengan Uniform(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sifat distribusi lengkap Uniform termasuk batas tak terdefinisi MGF di t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kuantil ke-$p$, kemencengan, kurtosis berlebih, dan bentuk MGF dari $\mathrm{Uniform}(a, b)$.</p>
  <h4>Poin bahasan</h4><p>Kuantil linier $q_p = a + p(b-a)$; kemencengan $0$ (simetris); kurtosis berlebih $-6/5 = -1,2$ (platykurtik, lebih rata dari Normal); MGF $\frac{e^{tb}-e^{ta}}{t(b-a)}$ untuk $t \ne 0$ dan $1$ untuk $t = 0$ [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kurtosis negatif menunjukkan ekor lebih tipis/terpotong dibandingkan distribusi Normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q_p = a + p(b-a)$; $M_X(t) = \frac{e^{tb} - e^{ta}}{t(b-a)}$ ($t \ne 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Uniform}(10, 30)$, persentil ke-80 adalah $10 + 0,8(20) = 26$. Rentang antar-kuartil adalah $q_{0,75} - q_{0,25} = 25 - 15 = 10$ (tepat setengah lebar dukungan). Latihan: hitung $M_U(t)$ untuk $U \sim \mathrm{Uniform}(0, 1)$ dan cek limit saat $t \to 0$ memakai aturan L'Hopital.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan sebaran seragam pada daerah dua dimensi (sebaran bersama di Buku 13).</p>
  <h4>Keterkaitan</h4><p>Membandingkan kurtosis terhadap Bernoulli ($-2$ saat $p=0,5$) dan Normal ($0$).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $t = 0$ langsung ke $\frac{e^{tb}-e^{ta}}{t(b-a)}$ dan menyatakan MGF tak terdefinisi di 0.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi galat pembulatan dan penjadwalan kedatangan</h3></summary>
  <p><strong>Catatan:</strong> Memakai model Uniform untuk menganalisis kesalahan kuantisasi digital dan waktu tiba acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung varian galat pembulatan serta peluang tepat waktu pada jadwal berkala tetap.</p>
  <h4>Poin bahasan</h4><p>Kuantisasi ke satuan bulat terdekat menghasilkan galat $E \sim \mathrm{Uniform}(-0,5; 0,5)$ dengan $\mathrm{SD} = 1/\sqrt{12} \approx 0,2887$; model penumpang acak vs jadwal bus [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat kuantisasi (round-off error) akibat pemotongan atau pembulatan desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembulatan ke kelipatan $\Delta$ terdekat: $E \sim \mathrm{Uniform}(-\Delta/2, \Delta/2)$, $\mathrm{Var}(E) = \frac{\Delta^2}{12}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sensor suhu membulatkan pembacaan ke kelipatan $0,2\,^\circ\text{C}$ terdekat. Galat pembulatan bersebaran $\mathrm{Uniform}(-0,1; 0,1)$ dengan rata-rata $0$ dan simpangan baku $0,2/\sqrt{12} \approx 0,0577\,^\circ\text{C}$. Latihan: hitung peluang galat mutlak $|E|$ lebih dari $0,06\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Jika sensor selalu memotong ke bawah (floor), galat bergeser menjadi $\mathrm{Uniform}(-\Delta, 0)$ dengan mean bias $-\Delta/2$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1 Subbab C tentang presisi alat ukur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat pemotongan (truncation) tidak memiliki bias rata-rata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sebaran eksponensial</h2></summary>
<p><strong>Catatan:</strong> Memodelkan waktu tunggu kontinu hingga kejadian pertama pada proses Poisson ber-laju konstan lambda, termasuk PDF, CDF, mean, varian, MGF, dan fungsi hazard.</p>
  <details>
  <summary><h3>A. Definisi PDF, CDF, dan konvensi parameter laju vs skala</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penulisan parameter laju lambda (E = 1/lambda) dari parameter skala beta (E = beta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan PDF, CDF, dan fungsi sintasan $\mathrm{Exp}(\lambda)$ serta mengonversi mulus antara parameter laju $\lambda$ dan skala $\beta = 1/\lambda$.</p>
  <h4>Poin bahasan</h4><p>Dukungan $[0, \infty)$; PDF $f(x) = \lambda e^{-\lambda x}$; CDF $F(x) = 1 - e^{-\lambda x}$; sintasan $S(x) = e^{-\lambda x}$; peringatan beda notasi antar-buku teks [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X \sim \mathrm{Exp}(\lambda)$ (parameter laju $\lambda > 0$) memiliki satuan $\lambda = \text{satuan}(X)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_X(x) = \lambda e^{-\lambda x}$, $F_X(x) = 1 - e^{-\lambda x}$, $P(X > x) = e^{-\lambda x}$ untuk $x \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Panggilan masuk dengan laju $\lambda = 4$ panggilan/jam (rata-rata skala $\beta = 1/4$ jam = 15 menit). Peluang menunggu lebih dari 30 menit ($0,5$ jam) sampai panggilan berikutnya adalah $e^{-4(0,5)} = e^{-2} \approx 0,1353$. Latihan: ulangi hitungan dengan satuan menit ($\lambda = 1/15$ per menit, $x = 30$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sebaran Eksponensial tergeser $X - x_0$ di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan waktu kontinu dari proses Poisson pada Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rata-rata $\beta = 15$ menit ke tempat $\lambda$ sehingga menghitung $e^{-15(30)}$ yang melenceng jauh.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan langsung antara Poisson dan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kejadian {waktu tunggu > t} identik dengan {0 kejadian Poisson dalam selang [0, t]}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan CDF $\mathrm{Exp}(\lambda)$ langsung dari peluang nol kejadian $\mathrm{Pois}(\lambda t)$.</p>
  <h4>Poin bahasan</h4><p>Kejadian $\{T_1 > t\} \equiv \{N(t) = 0\}$; substitusi $P(N(t)=0) = e^{-\lambda t}$; turunan CDF menghasilkan PDF $\lambda e^{-\lambda t}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Proses kedatangan Poisson $N(t)$ dan waktu antar-kedatangan pertama $T_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(T_1 > t) = P(N(t) = 0) = e^{-\lambda t} \implies F_{T_1}(t) = 1 - e^{-\lambda t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kerusakan mesin mengikuti $\mathrm{Pois}(0,5)$/bulan, maka peluang tidak ada kerusakan dalam 4 bulan pertama adalah $e^{-2} \approx 0,1353$, persis sama dengan peluang waktu hingga kerusakan pertama $T_1 > 4$ bulan. Latihan: cari peluang kerusakan pertama terjadi antara bulan ke-2 dan bulan ke-5.</p>
  <h4>Batas Cakupan</h4><p>Kejadian untuk waktu tunggu ke-$r$ ($r \ge 2$) menghasilkan sebaran Gamma/Erlang, bukan Eksponensial.</p>
  <h4>Keterkaitan</h4><p>Mengikat kuat rumpun 02 (Buku 10) dengan rumpun 03 (Buku 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika rata-rata 4 kejadian per jam, maka waktu tunggu rata-rata pasti 4 jam (seharusnya $1/4$ jam).</p>
  </details>
  <details>
  <summary><h3>C. Penurunan mean, varian, dan MGF Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menghitung E[X] = 1/lambda, Var(X) = 1/lambda^2, dan MGF lambda/(lambda - t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mean, varian, simpangan baku, dan MGF sebaran $\mathrm{Exp}(\lambda)$ serta mencatat bahwa $\mathrm{SD} = \text{mean}$.</p>
  <h4>Poin bahasan</h4><p>Bukti $E[X] = 1/\lambda$ lewat rumus ekor atau integral parsial; $E[X^2] = 2/\lambda^2$; $\mathrm{Var}(X) = 1/\lambda^2$; MGF $M_X(t) = \frac{\lambda}{\lambda - t}$ untuk $t \lt \lambda$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien variasi $CV = \mathrm{SD}/E[X] = 1$ sebagai ciri khas Eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = \frac{1}{\lambda}$, $\mathrm{Var}(X) = \frac{1}{\lambda^2}$, $\mathrm{SD}(X) = \frac{1}{\lambda}$, dan $M_X(t) = \frac{\lambda}{\lambda - t}$ ($t \lt \lambda$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lampu LED dimodelkan $\mathrm{Exp}(\lambda = 0,0002)$ per jam. Rata-rata masa pakai adalah $5000$ jam, dan simpangan bakunya juga $5000$ jam! Ini menandakan penyebaran waktu pakai sangat lebar. Latihan: turunkan $M_X(t)$ untuk $X \sim \mathrm{Exp}(2)$ dan cek $M_X'(0) = 0,5$ serta $M_X''(0) = 0,5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi Gamma umum $\Gamma(\alpha)$ untuk momen ke-$r$ non-bulat.</p>
  <h4>Keterkaitan</h4><p>Menyambung contoh MGF yang diperkenalkan pada Bab 7 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata dan simpangan baku Eksponensial selalu sama bernilai $\lambda$ alih-alih $1/\lambda$.</p>
  </details>
  <details>
  <summary><h3>D. Median, kuantil, dan kemencengan Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa median ln(2)/lambda selalu sekitar 69,3 persen dari rata-ratanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung median dan sembarang persentil $q_p = -\frac{1}{\lambda}\ln(1-p)$ dari $\mathrm{Exp}(\lambda)$.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian $1 - e^{-\lambda q_p} = p$; median $\ln(2)/\lambda \approx 0,693/\lambda$; modus selalu $0$; kemencengan konstan $2$ dan kurtosis berlebih $6$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu paruh (half-life): nilai median $t_{1/2} = \ln(2)/\lambda$ saat separuh populasi telah gagal/meluruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q_p = -\frac{\ln(1 - p)}{\lambda}$, $t_{1/2} = \frac{\ln 2}{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lampu dengan rata-rata $5000$ jam ($\lambda = 0,0002$), separuh lampu sudah padam pada usia $5000 \ln 2 \approx 3466$ jam (jauh sebelum rata-rata 5000 jam). Persentil ke-90 adalah $5000 \ln(10) \approx 11513$ jam. Latihan: hitung usia ketika hanya 10 persen lampu yang masih menyala.</p>
  <h4>Batas Cakupan</h4><p>Bentuk kurva selalu monoton menurun dari $x=0$ sehingga tidak cocok memodelkan waktu pakai dengan puncak kegagalan di tengah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan contoh urutan modus-median-mean pada Bab 6 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persentil ke-90 sebagai $-\ln(0,9)/\lambda$ (yang sebenarnya adalah persentil ke-10!).</p>
  </details>
  <details>
  <summary><h3>E. Fungsi laju kegagalan (hazard rate) konstan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan fungsi hazard kontinu h(t) = f(t)/S(t) dan menunjukkan kekonstanannya pada Eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fungsi hazard dari PDF dan CDF serta menafsirkan arti fisis $h(t) = \lambda$ konstan.</p>
  <h4>Poin bahasan</h4><p>Definisi $h(t) = f(t)/S(t)$; substitusi untuk Eksponensial memberi $h(t) = \lambda e^{-\lambda t}/e^{-\lambda t} = \lambda$; arti tidak menua [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju hazard (failure rate) sesaat: $h(t)\,dt \approx P(t \le X \le t + dt \mid X \ge t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$h(t) = \frac{f_X(t)}{1 - F_X(t)} = -\frac{d}{dt}\ln S_X(t)$; untuk $\mathrm{Exp}(\lambda)$ berlaku $h(t) = \lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen elektronik tanpa keausan mekanis memiliki laju hazard konstan $\lambda = 0,001$/jam, artinya risiko gagal pada jam ke-5000 (bila masih hidup) sama persis dengan risiko gagal pada jam ke-1. Latihan: hitung $h(t)$ untuk $F(t) = 1 - e^{-t^2}$ ($t \ge 0$, sebaran Rayleigh) dan periksa apakah ia meningkat.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan keausan penuh dengan distribusi Weibull ($h(t) = \frac{k}{\beta}(t/\beta)^{k-1}$) diulas hanya sebagai pembanding di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyambung hazard diskrit Geometrik pada Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan fungsi hazard $h(t)$ dengan PDF $f(t)$ (padahal $h(t)$ membagi dengan peluang bertahan $S(t)$).</p>
  </details>
  <details>
  <summary><h3>F. Minimum beberapa peubah Eksponensial bebas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sistem seri n komponen Eksponensial bebas tetap bersebaran Eksponensial dengan laju dijumlahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan distribusi, mean, dan keandalan $M = \min(X_1, \text{hingga } X_n)$ untuk $X_i \sim \mathrm{Exp}(\lambda_i)$ bebas.</p>
  <h4>Poin bahasan</h4><p>Fungsi sintasan $P(M > t) = \prod P(X_i > t) = \exp(-t\sum \lambda_i)$; laju gabungan $\Lambda = \sum \lambda_i$; peluang $X_1$ gagal pertama $\lambda_1/\Lambda$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem seri: sistem gagal begitu salah satu komponen pertama kali gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\min(X_1, \text{hingga } X_n) \sim \mathrm{Exp}\left(\sum_{i=1}^n \lambda_i\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah perangkat memakai 3 komponen seri independen dengan laju gagal masing-masing $0,01$; $0,02$; dan $0,03$ per tahun. Waktu hingga sistem gagal bersebaran $\mathrm{Exp}(0,06)$ dengan rata-rata umur hanya $1/0,06 \approx 16,67$ tahun (lebih pendek daripada komponen terlemah $1/0,03 = 33,3$ tahun!). Latihan: hitung peluang komponen pertama yang lebih dahulu gagal.</p>
  <h4>Batas Cakupan</h4><p>Maksimum $\max(X_1, X_2)$ (sistem paralel) tidak lagi bersebaran Eksponensial.</p>
  <h4>Keterkaitan</h4><p>Padanan kontinu dari minimum dua peubah Geometrik pada Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata laju atau minimum laju saat memodelkan sistem seri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sifat tanpa ingatan eksponensial</h2></summary>
<p><strong>Catatan:</strong> Membuktikan sifat memorylessness kontinu, ketunggalannya di antara semua sebaran kontinu positif, dan kehati-hatian memakainya untuk usia pakai nyata.</p>
  <details>
  <summary><h3>A. Pembuktian P(X > s + t | X > s) = P(X > t)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara aljabar bahwa sejarah bertahan selama s satuan waktu tidak mengubah sisa umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat tanpa ingatan sebaran Eksponensial untuk seluruh $s, t \ge 0$ serta menghitung peluang sisa umur.</p>
  <h4>Poin bahasan</h4><p>Penerapan definisi peluang bersyarat; sifat pangkat $e^{-\lambda(s+t)}/e^{-\lambda s} = e^{-\lambda t}$; penafsiran mesin seperti baru [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat tanpa ingatan kontinu: distribusi bersyarat $(X - s) \mid (X > s)$ sama persis dengan distribusi awal $X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X > s + t \mid X > s) = \frac{P(X > s + t)}{P(X > s)} = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(X > t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika masa pakai lampu $\mathrm{Exp}(1/1000)$ jam dan lampu sudah menyala 2000 jam, peluang ia tetap menyala 1000 jam lagi adalah $e^{-1} \approx 0,3679$, persis sama dengan peluang lampu baru menyala 1000 jam pertama. Latihan: hitung $P(X \le 1500 \mid X > 1000)$ untuk parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada komponen mekanis (bantalan, ban, baterai) yang mengalami kelelahan material.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat sintasan $e^{-\lambda x}$ dari Bab 9 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(X > 3000 \mid X > 2000)$ sebagai $e^{-3}$ alih-alih $e^{-1}$.</p>
  </details>
  <details>
  <summary><h3>B. Ketunggalan Eksponensial sebagai distribusi kontinu tanpa ingatan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan persamaan fungsional Cauchy S(s+t) = S(s)S(t) memaksa bentuk eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa satu-satunya sebaran kontinu pada $[0, \infty)$ yang memiliki sifat tanpa ingatan adalah $\mathrm{Exp}(\lambda)$.</p>
  <h4>Poin bahasan</h4><p>Persamaan fungsional $S(s+t) = S(s)S(t)$; penurunan $S(t) = S(1)^t = e^{-\lambda t}$ untuk bilangan rasional lalu diperluas oleh kontinuitas [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Karakterisasi fungsional tunggal dari sebaran Eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>$S(s+t) = S(s)S(t) \text{ (kontinu, tak naik)} \implies S(t) = e^{-\lambda t}$ untuk suatu $\lambda > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seorang insinyur mensyaratkan bahwa peluang gagal suatu unit dalam 1 jam ke depan tidak pernah bergantung pada usianya, maka model waktu pakai kontinu yang matematis konsisten hanyalah Eksponensial. Latihan: tunjukkan dengan contoh angka bahwa $\mathrm{Uniform}(0, 10)$ melanggar sifat tanpa ingatan di $s = 5, t = 2$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap ketunggalan untuk fungsi terukur umum menggunakan lemma persamaan Cauchy.</p>
  <h4>Keterkaitan</h4><p>Padanan kontinu dari ketunggalan Geometrik pada Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebaran Normal terpotong atau Weibull juga bisa bersifat tanpa ingatan pada $k \ne 1$.</p>
  </details>
  <details>
  <summary><h3>C. Harapan sisa waktu hidup E[X | X > s] = s + 1/lambda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata total masa pakai bersyarat telah bertahan s satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sisa harapan $E[X - s \mid X > s] = 1/\lambda$ dari total harapan $E[X \mid X > s] = s + 1/\lambda$.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $X = s + (X - s)$; arti praktis bagi penentuan waktu penggantian preventif (tidak berguna pada model tanpa ingatan!) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Mean residual life (MRL): $m(s) = E[X - s \mid X > s]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X - s \mid X > s] = \frac{1}{\lambda}$ dan $E[X \mid X > s] = s + \frac{1}{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu layanan loket mengikuti $\mathrm{Exp}(1/6)$ menit ($E[X] = 6$). Bila pelanggan di depan sudah dilayani selama 10 menit, rata-rata sisa waktu ia masih di loket tetap 6 menit sehingga total waktu layanan diharapkan $16$ menit. Latihan: berapa total rata-rata waktu bila ia sudah menunggu 20 menit?</p>
  <h4>Batas Cakupan</h4><p>Pada dunia nyata, layanan sangat lama kadang berarti kasus rumit (laju justru turun), bukan tetap tanpa ingatan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada analisis loket layanan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira setelah dilayani 10 menit, sisa waktu tunggu menjadi $6 - 10 = -4$ menit.</p>
  </details>
  <details>
  <summary><h3>D. Paradoks inspeksi (waktu tunggu bus acak)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penumpang yang datang acak rata-rata menunggu lebih lama dari separuh jarak rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan waktu tunggu bus berjadwal tetap ($\mathrm{Uniform}(0, 10)$, mean 5 menit) versus bus kedatangan Poisson ($\mathrm{Exp}(1/10)$, mean 10 menit).</p>
  <h4>Poin bahasan</h4><p>Kedatangan acak lebih mungkin mendarat pada celah antar-bus yang panjang (length-biased sampling); akibat sifat tanpa ingatan, sisa waktu tunggu rata-rata tetap 10 menit penuh bukan 5 menit! [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Paradoks inspeksi (renewal/inspection paradox).</p>
  <h4>Rumus &amp; prosedur</h4><p>Celah tetap $T$: $E[W] = T/2$. Celah Poisson rata-rata $T$: $E[W] = T$ (dua kali lebih lama!).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua jalur bus sama-sama punya rata-rata jarak antar-bus 10 menit, jalur A tepat waktu memberi tunggu rata-rata $5$ menit, sedangkan jalur B acak Poisson memberi tunggu rata-rata $10$ menit. Latihan: hitung peluang penumpang menunggu lebih dari 10 menit di kedua jalur tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bukti umum teori pembaruan (renewal theory) berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan langsung Bab 8 (Uniform) dan Bab 9-10 (Eksponensial).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kedatangan rata-rata tiap 10 menit selalu menghasilkan waktu tunggu rata-rata 5 menit.</p>
  </details>
  <details>
  <summary><h3>E. Kapan asumsi tanpa ingatan tepat dan kapan menyesatkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa realitas fisik sebelum memakai model Eksponensial pada data keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara kritis apakah sebuah komponen elektronik, sistem jaringan, atau produk mekanis layak memakai Eksponensial.</p>
  <h4>Poin bahasan</h4><p>Tepat untuk kegagalan acak murni (kejadian eksternal, lonjakan tegangan, antrean acak); salah untuk keausan mekanis, korosi, penuaan biologis, dan proses batch bertahap [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga fase kurva bak mandi (bathtub curve): mortalitas dini (hazard turun), umur berguna (hazard konstan), dan keausan (hazard naik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji diagnostik sederhana: hitung koefisien variasi sampel $\widehat{CV} = s/\bar{x}$. Bila $\widehat{CV} \approx 1$, Eksponensial layak dicoba; bila $\widehat{CV} \ll 1$, data cenderung teratur/menua.</p>
  <h4>Contoh &amp; latihan</h4><p>Data masa pakai 50 bohlam memberi rata-rata 1000 jam dan $\mathrm{SD} = 180$ jam ($\widehat{CV} = 0,18$). Karena jauh di bawah 1, model Eksponensial pasti menyesatkan; bohlam jelas menua dan lebih pas dimodelkan Normal atau Weibull. Latihan: sebutkan satu fenomena teknologi yang memiliki $\widehat{CV} \approx 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas estimasi parameter Weibull atau lognormal secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi kritis pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai model Eksponensial hanya karena rumusnya paling mudah tanpa memeriksa apakah $s \approx \bar{x}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sebaran normal sebagai pengantar</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan kurva lonceng Normal N(mu, sigma^2), pembakuan ke Z ~ N(0, 1), aturan empiris 68-95-99,7, dan pembacaan tabel Phi(z).</p>
  <details>
  <summary><h3>A. Rumus PDF Normal dan makna geometris mu serta sigma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran parameter pusat mu dan parameter sebaran sigma pada kurva lonceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk PDF $\mathcal{N}(\mu, \sigma^2)$ serta menjelaskan bagaimana perubahan $\mu$ dan $\sigma$ menggeser dan melebarkan kurva.</p>
  <h4>Poin bahasan</h4><p>Dukungan seluruh garis bilangan real $\mathbb{R}$; simetri terhadap $\mu$; titik belok tepat di $\mu \pm \sigma$; tinggi puncak $1/(\sigma\sqrt{2\pi})$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$X \sim \mathcal{N}(\mu, \sigma^2)$ dengan $\mu \in \mathbb{R}$ dan $\sigma > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_X(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$, $x \in (-\infty, \infty)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathcal{N}(100, 15^2)$, pusat puncak berada di $100$, titik belok di $85$ dan $115$, serta tinggi puncak $1/(15\sqrt{2\pi}) \approx 0,0266$. Jika $\sigma$ menyusut menjadi $7,5$, puncak naik dua kali lipat menjadi $0,0532$. Latihan: cek bahwa saat $x = \mu$, eksponen bernilai 0.</p>
  <h4>Batas Cakupan</h4><p>Bukti integral Gaussian $\int_{-\infty}^{\infty} e^{-z^2/2}\,dz = \sqrt{2\pi}$ memakai koordinat polar disimpan untuk Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat pembakuan Bab 7 Subbab C dan sifat simetri Bab 2 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara parameter varian $\sigma^2$ dan simpangan baku $\sigma$ saat membaca notasi $\mathcal{N}(100, 225)$.</p>
  </details>
  <details>
  <summary><h3>B. Normal baku Z ~ N(0, 1) dan fungsi kumulatif Phi(z)</h3></summary>
  <p><strong>Catatan:</strong> Membakukan semua masalah Normal ke satu fungsi tunggal Phi(z) karena antiturunannya tidak elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi peluang $P(a \le X \le b)$ pada sembarang $\mathcal{N}(\mu, \sigma^2)$ menjadi $\Phi\left(\frac{b-\mu}{\sigma}\right) - \Phi\left(\frac{a-\mu}{\sigma}\right)$.</p>
  <h4>Poin bahasan</h4><p>PDF baku $\phi(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}$; CDF baku $\Phi(z) = \int_{-\infty}^z \phi(t)\,dt$; sifat simetri $\Phi(-z) = 1 - \Phi(z)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi pembakuan $Z = (X - \mu)/\sigma \sim \mathcal{N}(0, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le X \le b) = \Phi\left(\frac{b - \mu}{\sigma}\right) - \Phi\left(\frac{a - \mu}{\sigma}\right)$; $\Phi(-z) = 1 - \Phi(z)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $X \sim \mathcal{N}(50, 10^2)$, maka $P(X \le 65) = \Phi(1,5) \approx 0,9332$. Untuk ekor kiri: $P(X \le 35) = \Phi(-1,5) = 1 - 0,9332 = 0,0668$. Latihan: hitung $P(35 \le X \le 65)$ dari dua nilai di atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema batas pusat yang menjelaskan mengapa Normal sering muncul (rumpun 04).</p>
  <h4>Keterkaitan</h4><p>Menyambung hampiran Riemann pada Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan varian $\sigma^2$ alih-alih simpangan baku $\sigma$ saat menghitung skor baku $z$.</p>
  </details>
  <details>
  <summary><h3>C. Aturan empiris 68 - 95 - 99,7</h3></summary>
  <p><strong>Catatan:</strong> Menghafal patokan cepat luas di dalam 1, 2, dan 3 simpangan baku dari rata-rata Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan peluang selang simetris di sekitar $\mu$ dan peluang ekor secara mental tanpa tabel.</p>
  <h4>Poin bahasan</h4><p>$P(|Z| \le 1) \approx 0,6827$; $P(|Z| \le 2) \approx 0,9545$; $P(|Z| \le 3) \approx 0,9973$; pembagian dua ekor simetris [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan empiris (68-95-99,7 rule) khusus untuk distribusi Normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\mu - k\sigma \le X \le \mu + k\sigma) \approx 0,6827\,(k=1),\; 0,9545\,(k=2),\; 0,9973\,(k=3)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk panjang batang logam $X \sim \mathcal{N}(20, 0,5^2)$ cm, sekitar 95 persen batang berada di rentang $[19, 21]$ cm, dan hanya sekitar 2,5 persen batang yang lebih panjang dari 21 cm (setengah dari sisa 5 persen). Latihan: berapa kira-kira peluang batang lebih pendek dari $18,5$ cm?</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada distribusi sangat menceng seperti Eksponensial atau data berekor berat.</p>
  <h4>Keterkaitan</h4><p>Mempertegas batas kendali 3 simpangan baku yang mulai dikenal di Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira sisa 5 persen di luar $\mu \pm 2\sigma$ seluruhnya berada di ekor kanan.</p>
  </details>
  <details>
  <summary><h3>D. Mencari kuantil Normal secara terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menemukan nilai batas x yang memenuhi P(X <= x) = p memakai z_p dan transformasi x = mu + z_p sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentil dan batas spesifikasi pada distribusi Normal dari skor kritis $z_p = \Phi^{-1}(p)$.</p>
  <h4>Poin bahasan</h4><p>Nilai kritis penting: $z_{0,90} \approx 1,282$, $z_{0,95} \approx 1,645$, $z_{0,975} \approx 1,960$, $z_{0,99} \approx 2,326$; invers pembakuan $x = \mu + z_p \sigma$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantil Normal baku $z_p$ yang memenuhi $\Phi(z_p) = p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$q_p = \mu + z_p \sigma$.</p>
  <h4>Contoh &amp; latihan</h4><p>Skor tes mengikuti $\mathcal{N}(70, 8^2)$. Agar seseorang masuk 5 persen teratas ($p = 0,95$), skor minimumnya adalah $70 + 1,645(8) = 83,16$. Latihan: hitung skor batas untuk 10 persen terbawah ($z_{0,10} = -1,282$).</p>
  <h4>Batas Cakupan</h4><p>Nilai $z_p$ diperoleh dari tabel/perangkat lunak; tidak diturunkan secara manual.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan invers CDF pada Bab 4 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai $z_{0,975} = 1,96$ untuk mencari batas 5 persen satu ekor atas (seharusnya $1,645$).</p>
  </details>
  <details>
  <summary><h3>E. Kapan model Normal tepat dan kapan tidak masuk akal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa dukungan negatif, simetri, dan ketebalan ekor sebelum menerapkan kurva lonceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi ketika $\mathcal{N}(\mu, \sigma^2)$ memberikan peluang negatif yang tidak masuk akal atau meremehkan ekor ekstrem.</p>
  <h4>Poin bahasan</h4><p>Uji cepat $\mu - 3\sigma$: bila negatif pada variabel yang wajib positif (seperti waktu/berat), model Normal perlu diwaspadai; batas pemakaian pada data menceng [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Validitas fisik dukungan distribusi Normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kewaspadaan: pada besaran positif, pastikan $\mu / \sigma \ge 3$ agar massa di daerah negatif $P(X \lt 0) \le 0,00135$ dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu tunggu layanan memiliki rata-rata $5$ menit dan $\mathrm{SD} = 4$ menit. Jika dipaksakan memakai $\mathcal{N}(5, 16)$, diperoleh $P(X \lt 0) = \Phi(-1,25) \approx 10,6$ persen waktu negatif (jelas salah!). Model Eksponensial atau Lognormal jauh lebih masuk akal. Latihan: periksa apakah berat paket $\mathcal{N}(2000, 100^2)$ gram aman dari masalah nilai negatif.</p>
  <h4>Batas Cakupan</h4><p>Model Normal terpotong dan Lognormal dibahas pada buku lanjut di rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menyambung peringatan pemilihan model Bab 10 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua pengukuran alam selalu berdistribusi Normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum variabel kontinu</h2></summary>
<p><strong>Catatan:</strong> Daftar kesalahan paling sering muncul pada soal PDF, CDF, nilai harapan, varian, Eksponensial, dan Normal.</p>
  <details>
  <summary><h3>A. Menyamakan nilai densitas f(x) dengan peluang</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah terbesar pada transisi dari PMF diskrit ke PDF kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas nilai $f(x)$ (kerapatan/tinggi kurva) dari peluang $P(a \le X \le b) = \int_a^b f(x)\,dx$.</p>
  <h4>Poin bahasan</h4><p>Nilai $f(x)$ bisa melebihi 1; peluang satu titik selalu 0; peluang hanya muncul setelah integrasi atas selang [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan versus probabilitas terintegrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Salah: $P(X = x) = f(x)$. Benar: $P(X = x) = 0$ dan $P(x \le X \le x+h) \approx f(x)h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $X \sim \mathrm{Uniform}(0; 0,25)$, tinggi densitas $f(0,1) = 4$ bukan berarti peluang 400 persen! Peluang jatuh pada selang $[0,10; 0,15]$ barulah $4 \times 0,05 = 0,20$. Latihan: jelaskan mengapa integral pada $[0,1; 0,1]$ selalu bernilai 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada atom diskrit di variabel acak campuran.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1 Subbab B dan Bab 2 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Membuang jawaban konstanta normalisasi $c$ yang menghasilkan $f(x) > 1$ di sebagian dukungan.</p>
  </details>
  <details>
  <summary><h3>B. Lupa memotong batas integral terhadap dukungan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah integral melewati daerah tempat PDF bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu mengiriskan selang pertanyaan $[a, b]$ dengan dukungan $\mathcal{S}_X$ sebelum mengintegralkan rumus.</p>
  <h4>Poin bahasan</h4><p>Contoh $f(x) = 2x$ pada $[0, 1]$ saat ditanya $P(X \le 1,5)$ atau $P(X \ge -0,5)$; kesalahan menghasilkan peluang negatif atau lebih dari 1 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan domain integral $[a_{\text{eff}}, b_{\text{eff}}] = [a, b] \cap \mathcal{S}_X$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le X \le b) = \int_{\max(a, x_{\min})}^{\min(b, x_{\max})} f(x)\,dx$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $f(x) = 3x^2$ pada $[0, 1]$, menghitung $P(X \le 2)$ dengan $\int_0^2 3x^2\,dx = 8$ jelas salah; batas atas wajib dipotong di $1$ sehingga hasilnya $1$. Latihan: hitung $P(-2 \le X \le 0,5)$ dengan pemotongan batas yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika dukungan sudah seluruh $(-\infty, \infty)$ seperti pada Normal.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali Bab 3 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Melakukan substitusi batas mentah tanpa mengecek domain definisi sepotong-sepotong.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan parameter laju vs rata-rata pada Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tertukarnya lambda (laju) dan beta = 1/lambda (mean) serta ketidaksesuaian satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu memastikan satuan $\lambda$ merupakan kebalikan dari satuan $x$ sehingga hasil kali $\lambda x$ tak bersatuan.</p>
  <h4>Poin bahasan</h4><p>Cek dimensional $[\lambda x] = \text{waktu}^{-1} \times \text{waktu} = 1$; konversi menit vs jam; cek $P(X > \text{mean}) = e^{-1} \approx 0,3679$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Cek dimensi eksponen pada $e^{-\lambda x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika rata-rata $\mu$ diketahui, selalu tulis $\lambda = 1/\mu$ terlebih dahulu, lalu $P(X > x) = e^{-x/\mu}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rata-rata waktu antar-kedatangan 12 menit, maka $\lambda = 1/12$ per menit. Peluang menunggu lebih dari 6 menit adalah $e^{-6/12} = e^{-0,5} \approx 0,6065$, bukan $e^{-72}$. Latihan: hitung peluang menunggu kurang dari 24 menit.</p>
  <h4>Batas Cakupan</h4><p>Aturan ini juga berlaku untuk selang spasial atau panjang (misal meter).</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 9 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memakai laju dalam satuan per jam sementara waktu $x$ dimasukkan dalam satuan menit.</p>
  </details>
  <details>
  <summary><h3>D. Lupa faktor konstanta saat menurunkan CDF atau menghitung varian</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan aljabar berulang pada integrasi polinom dan pengurangan mu^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa selalu bahwa $F(x)$ kontinu di titik sambungan dan $E[X^2] \ge (E[X])^2$ sehingga varian tak negatif.</p>
  <h4>Poin bahasan</h4><p>Cek sambungan kiri-kanan CDF; cek batas $E[X]$ harus jatuh di dalam dukungan $[x_{\min}, x_{\max}]$; cek $\mathrm{Var}(X) > 0$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pagar verifikasi cepat kalkulus peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib: (1) $x_{\min} \le E[X] \le x_{\max}$; (2) $E[X^2] > (E[X])^2$; (3) $F(x_{\min}) = 0, F(x_{\max}) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu perhitungan memberi $E[X] = 1,2$ untuk PDF berdukungan $[0, 1]$, dipastikan ada kesalahan integral atau lupa konstanta normalisasi $c$. Latihan: mengapa varian sebesar $0,4$ tidak mungkin terjadi pada PDF apa pun yang berdukungan $[0, 1]$? (Petunjuk: batas maksimum varian pada $[0,1]$ adalah $0,25$.)</p>
  <h4>Batas Cakupan</h4><p>Batas Popoviciu $\mathrm{Var}(X) \le (b-a)^2/4$ disebut sebagai alat cek praktis.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4, Bab 6, dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan satu kali perhitungan tanpa mengecek apakah mean berada di dalam dukungan.</p>
  </details>
  <details>
  <summary><h3>E. Salah menafsirkan ekor Normal dan tertukar sigma vs sigma^2</h3></summary>
  <p><strong>Catatan:</strong> Mencegah dua jebakan klasik pada soal Normal baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Selalu memeriksa apakah angka kedua dalam $\mathcal{N}(a, b)$ merupakan varian atau simpangan baku dan menggambar sketsa arsiran daerah.</p>
  <h4>Poin bahasan</h4><p>Sketsa daerah kiri ($P(X \le x)$), kanan ($P(X \ge x)$), dan tengah ($P(a \le X \le b)$); cek apakah $x > \mu$ harus menghasilkan peluang kiri $> 0,5$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi baku buku ini: $\mathcal{N}(\mu, \sigma^2)$ selalu memuat varian di posisi kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tertulis $\mathcal{N}(50, 25)$, maka $\mu = 50$ dan $\sigma = \sqrt{25} = 5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $X \sim \mathcal{N}(50, 25)$, mencari $P(X > 60)$: hitung $z = (60 - 50)/5 = 2,0$ (bukan $10/25 = 0,4$), lalu gambar sketsa ekor kanan sehingga jelas hasilnya kecil ($\approx 0,0228$, bukan $0,9772$). Latihan: cari $P(X \lt 45)$ untuk distribusi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pada beberapa perangkat lunak (seperti Python scipy.stats.norm), parameter kedua adalah scale = sigma bukan varian; selalu cek dokumentasi alat.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan miskonsepsi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Phi(2,0) = 0,9772$ lalu langsung menuliskannya sebagai jawaban $P(X > 60)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan densitas sederhana</h2></summary>
<p><strong>Catatan:</strong> Latihan terstruktur membangun PDF dari kernel, menyusun CDF, menghitung peluang selang, peluang bersyarat, dan mencari kuantil.</p>
  <details>
  <summary><h3>A. Latihan mencari konstanta normalisasi polinom dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Melatih tiga pola integral normalisasi yang paling sering keluar di ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $c$ yang sah dan memastikan syarat $f(x) \ge 0$ terpenuhi pada seluruh dukungan.</p>
  <h4>Poin bahasan</h4><p>Kasus A: $f(x) = cx^2$ pada $[0, 3]$; Kasus B: $f(x) = c(4 - x^2)$ pada $[-2, 2]$; Kasus C: $f(x) = c e^{-x/4}$ pada $[0, \infty)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta normalisasi $c = 1/\int g(x)\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus A: $c \cdot 9 = 1 \implies c = 1/9$. Kasus B: $c \cdot (32/3) = 1 \implies c = 3/32$. Kasus C: $c \cdot 4 = 1 \implies c = 1/4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Kasus B, karena $4 - x^2 \ge 0$ di $[-2, 2]$ dan simetris, $\int_{-2}^2 (4-x^2)\,dx = 2[4x - x^3/3]_0^2 = 2(8 - 8/3) = 32/3$, sehingga $f(x) = \frac{3}{32}(4 - x^2)$. Latihan: cari $c$ untuk $f(x) = c/x^3$ pada $[1, \infty)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integral pecahan parsial atau trigonometri kompleks.</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 2 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 2 saat memakai simetri integral $[-2, 2] = 2[0, 2]$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan membangun CDF dari PDF sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian konstanta sambungan di antara dua atau tiga potongan dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus lengkap $F(x)$ pada seluruh $\mathbb{R}$ dan memverifikasi kontinuitasnya di setiap titik batas.</p>
  <h4>Poin bahasan</h4><p>PDF segitiga tak simetris: $f(x) = x/2$ di $[0, 1]$ (luas $1/4$) dan $f(x) = 3(3-x)/8$ di $[1, 3]$ (luas $3/4$; total luas tepat $1$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>CDF kontinu sepotong-sepotong lengkap dengan batas $x \lt 0$ dan $x > 3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $0 \le x \le 1$: $F(x) = x^2/4$. Untuk $1 \lt x \le 3$: $F(x) = \frac{1}{4} + \int_1^x \frac{3(3-t)}{8}\,dt = 1 - \frac{3(3-x)^2}{16}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa titik sambung $x = 1$: dari kiri $1/4 = 0,25$; dari kanan $(6-1-3)/8 = 2/8 = 0,25$. Periksa ujung kanan $x = 3$: $(18-9-3)/8 = 6/8$? Tunggu, cek kembali! $\int_1^x (3-t)/4\,dt = [-(3-t)^2/8]_1^x = (4 - (3-x)^2)/8$; jadi $F(x) = 1/4 + (4-(3-x)^2)/8 = (6 - (3-x)^2)/8$. Di $x=1$ nilai $2/8=0,25$; di $x=3$ nilai $6/8=0,75$ (luas $[1,3]$ sebenarnya $\frac{1}{2}(2)(0,5) = 0,5$, sehingga total $0,25 + 0,5 = 0,75$! Jadi $f(x)$ di $[1,3]$ harusnya $(3-x)/2$? Tidak, untuk luas $0,75$ dengan alas $2$, tinggi di $1$ harus $0,75$, yaitu $f(x) = 3(3-x)/8$). Latihan: susun ulang $F(x)$ memakai $f(x) = 3(3-x)/8$ di $[1,3]$ dan cek $F(3)=1$.</p>
  <h4>Batas Cakupan</h4><p>Contoh verifikasi ini sengaja memperlihatkan manfaat cek ulang $F(b) = 1$!</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 4 Subbab D dan pagar verifikasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa nilai akhir $F(b) = 1$ setelah selesai mengintegralkan.</p>
  </details>
  <details>
  <summary><h3>C. Latihan mencari PDF dari CDF dan mengidentifikasi dukungan</h3></summary>
  <p><strong>Catatan:</strong> Membalik proses: diberikan F(x), temukan dukungan sah dan rumus f(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $F(x)$ secara tepat pada tiap selang dan membuang daerah bernilai turunan nol.</p>
  <h4>Poin bahasan</h4><p>Diberikan $F(x) = 0$ ($x \lt 1$), $F(x) = 1 - 1/x^2$ ($x \ge 1$); turunan $f(x) = 2/x^3$ untuk $x \ge 1$ (distribusi Pareto) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pemulihan densitas $f_X(x) = F_X'(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek validitas: $f(x) = 2/x^3 \ge 0$ untuk $x \ge 1$ dan $\int_1^{\infty} 2x^{-3}\,dx = [-x^{-2}]_1^{\infty} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari CDF Pareto tersebut, peluang $P(X > 2) = 1 - F(2) = 1/4 = 0,25$, dan peluang $P(1 \le X \le 3) = F(3) - F(1) = 8/9$. Latihan: hitung PDF dan $P(X > 1)$ dari CDF logistik $F(x) = 1/(1 + e^{-x})$ pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Turunan tidak dievaluasi di titik sambung sudut $x = 1$.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali Bab 5 Subbab A dan C.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda minus tertinggal sehingga $f(x) = -2/x^3$ (negatif!).</p>
  </details>
  <details>
  <summary><h3>D. Latihan mencari kuantil, median, dan IQR</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan kuadrat, kubik, dan logaritma sederhana untuk F(q) = p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung median, $Q_1$, $Q_3$, dan $\mathrm{IQR}$ untuk distribusi Pareto, Eksponensial, dan daya ($x^k$).</p>
  <h4>Poin bahasan</h4><p>Menghitung invers CDF; mengecek hasil selalu memenuhi $Q_1 \lt m \lt Q_3$ dan berada di dalam dukungan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penyelesaian $F(q_p) = p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $F(x) = 1 - 1/x^2$ ($x \ge 1$): $1 - 1/q_p^2 = p \implies q_p = \frac{1}{\sqrt{1 - p}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Pareto di atas: $Q_1 = 1/\sqrt{0,75} \approx 1,1547$, median $m = 1/\sqrt{0,5} = \sqrt{2} \approx 1,4142$, dan $Q_3 = 1/\sqrt{0,25} = 2,0000$, sehingga $\mathrm{IQR} \approx 0,8453$. Latihan: cari persentil ke-90 untuk sebaran Pareto tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk CDF polinomial derajat tinggi tanpa invers aljabar, solusi dicari secara numerik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4 Subbab C dan Bab 7 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuang akar negatif saat menyelesaikan $x^2 = 2$ pada dukungan $[1, \infty)$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan peluang bersyarat pada selang kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang bersyarat P(X > b | X > a) pada densitas daya, segitiga, dan Eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rasio integral bersyarat dengan irisan batas yang tepat dan membandingkannya dengan sifat tanpa ingatan.</p>
  <h4>Poin bahasan</h4><p>Rasio $P(X > b)/P(X > a)$ untuk $b > a$; kontras antara distribusi tanpa ingatan (Eksponensial) dan bermemori (Pareto, Beta) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang bertahan bersyarat $P(X > b \mid X > a) = S(b)/S(a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Pareto $S(x) = 1/x^2$: $P(X > 4 \mid X > 2) = (1/16)/(1/4) = 1/4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan dengan $P(X > 2) = 1/4$ pada Pareto: tampak sama pada kasus kelipatan skala ($4 = 2\cdot 2$), tetapi tidak sama pada geseran ($P(X > 4 \mid X > 2) = 1/4$ berbeda dari $P(X > 3 \mid X > 1) = 1/9$). Jadi Pareto tidak tanpa ingatan terhadap penjumlahan! Latihan: hitung $P(X > 0,8 \mid X > 0,4)$ untuk $f(x) = 2x$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Peluang bersyarat terhadap variabel kontinu kedua dibahas di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3 Subbab D dan Bab 10 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Membagi $S(b)$ dengan $S(b-a)$ alih-alih $S(a)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan harapan dan varian</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan momen pertama, kedua, varian, transformasi linear, dan pembuktian tak terhingganya varian pada ekor berat.</p>
  <details>
  <summary><h3>A. Latihan mean dan varian dari PDF polinom</h3></summary>
  <p><strong>Catatan:</strong> Menghitung integral daya untuk Beta(2,2) dan f(x) = 3x^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $E[X]$, $E[X^2]$, $\mathrm{Var}(X)$, dan $\mathrm{SD}(X)$ dengan ketelitian pecahan eksak.</p>
  <h4>Poin bahasan</h4><p>Kasus $f(x) = 6x(1-x)$ pada $[0, 1]$ (simetris di $0,5$); kasus $f(x) = 3x^2$ pada $[0, 1]$ (menceng kiri) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan momen eksak dalam bentuk pecahan sebelum diubah ke desimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f(x) = 6x(1-x)$: $E[X] = 1/2$, $E[X^2] = \int_0^1 (6x^3 - 6x^4)\,dx = 3/2 - 6/5 = 3/10$, $\mathrm{Var}(X) = 3/10 - 1/4 = 1/20 = 0,05$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(x) = 6x(1-x)$, diperoleh $\mathrm{SD}(X) = 1/\sqrt{20} \approx 0,2236$. Untuk $f(x) = 3x^2$ pada $[0, 1]$, $E[X] = 3/4 = 0,75$, $E[X^2] = 3/5 = 0,60$, sehingga $\mathrm{Var}(X) = 0,60 - 0,5625 = 0,0375$. Latihan: cek bahwa kedua varian jauh di bawah batas Popoviciu $0,25$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rumus umum momen sebaran Beta $(\alpha, \beta)$ berada pada buku lanjutan rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Melatih kembali Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $E[X]$ terlalu awal sebelum menguadratkannya untuk dikurangkan dari $E[X^2]$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan rumus ekor dan LOTUS fungsi tak linear</h3></summary>
  <p><strong>Catatan:</strong> Memakai integral sintasan untuk mean serta LOTUS untuk menghitung E[1/X] dan E[ln X].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jalan integral terpendek antara definisi langsung, LOTUS, dan rumus ekor $\int_0^\infty S(x)\,dx$.</p>
  <h4>Poin bahasan</h4><p>Pareto $S(x) = 1/x^2$ ($x \ge 1$): mean langsung $\int_0^1 1\,dx + \int_1^\infty x^{-2}\,dx = 1 + 1 = 2$; LOTUS untuk $E[\ln X]$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus ekor pada dukungan $[1, \infty)$: $S(x) = 1$ untuk $0 \le x \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[X] = \int_0^1 1\,dx + \int_1^{\infty} x^{-2}\,dx = 1 + 1 = 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa juga $E[X^2]$ untuk Pareto $f(x) = 2/x^3$ ($x \ge 1$): $\int_1^{\infty} 2x^{-1}\,dx = \infty$! Ini contoh nyata distribusi yang meannya ada ($E[X]=2$) namun variannya tak hingga! Latihan: hitung $E[1/X]$ untuk Pareto tersebut memakai LOTUS.</p>
  <h4>Batas Cakupan</h4><p>Perhatian khusus wajib diberikan pada syarat konvergensi integral tak wajar.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 Subbab B dan Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bagian $\int_0^1 1\,dx = 1$ saat memakai rumus ekor pada peubah yang mulai dari $x = 1$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan mean dan varian transformasi linear serta konversi satuan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penskalaan ulang tanpa mengulang integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mean, varian, dan simpangan baku dari $Y = aX + b$ secara instan.</p>
  <h4>Poin bahasan</h4><p>Konversi panjang meter ke cm, suhu Celsius ke Fahrenheit, dan harga biaya total $C = 500 + 20X$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Linearitas mean dan kuadrat skala varian.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[aX+b] = aE[X]+b$, $\mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$, $\mathrm{SD}(aX+b) = |a|\mathrm{SD}(X)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu pengerjaan $X$ (jam) memiliki $E[X] = 2,5$ dan $\mathrm{SD}(X) = 0,4$, maka biaya total $C = 50000 + 100000X$ (rupiah) memiliki $E[C] = 300000$ rupiah dan $\mathrm{SD}(C) = 40000$ rupiah. Latihan: hitung $\mathrm{SD}(10 - 2X)$ bila $\mathrm{SD}(X) = 0,4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada biaya kuadrat $C = X^2$ yang membutuhkan $E[X^2]$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan biaya tetap 50000 ke nilai simpangan baku.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membaca dan memakai MGF kontinu</h3></summary>
  <p><strong>Catatan:</strong> Mengenali distribusi dari MGF dan memulihkan momen tingkat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan mean, varian, dan momen ketiga dari bentuk tertutup MGF $\mathrm{Exp}(\lambda)$ dan $\mathcal{N}(\mu, \sigma^2)$.</p>
  <h4>Poin bahasan</h4><p>MGF Normal $M_X(t) = \exp(\mu t + \frac{1}{2}\sigma^2 t^2)$; MGF Eksponensial $\frac{\lambda}{\lambda - t}$; pengenalan pola [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketunggalan MGF untuk identifikasi distribusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $M_X(t) = e^{3t + 8t^2}$: langsung dibaca $\mu = 3$ dan $\frac{1}{2}\sigma^2 = 8 \implies \sigma^2 = 16 \implies \sigma = 4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $M_Y(t) = \frac{5}{5 - t}$ ($t \lt 5$), langsung dikenali $Y \sim \mathrm{Exp}(5)$ sehingga $E[Y] = 0,2$ dan $\mathrm{Var}(Y) = 0,04$. Latihan: hitung $E[Y^3]$ dari turunan ketiga $\frac{d^3}{dt^3}\left(\frac{5}{5-t}\right)$ di $t = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian MGF Normal di sini (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 Subbab D dan Bab 9 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Membaca koefisien $8$ pada $e^{3t + 8t^2}$ sebagai varian alih-alih mengalikannya dengan $2$ menjadi $16$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan mean, median, dan simpangan baku pada tiga keluarga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $\mathrm{Uniform}(0, 2)$, $\mathrm{Exp}(1)$, dan $\mathcal{N}(1, 1/3)$ yang seluruhnya memiliki mean tepat 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan profil risiko dan penyebaran tiga distribusi berbeda yang memiliki mean sama.</p>
  <h4>Poin bahasan</h4><p>Ketiganya punya $\mu = 1$, tetapi median, modus, dukungan, dan $\mathrm{SD}$ sangat berbeda; pelajaran bahwa mean saja tidak pernah cukup menggambarkan distribusi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan lintas keluarga dengan mean yang disamakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uniform$(0,2)$: median $1$, $\mathrm{SD} = 1/\sqrt{3} \approx 0,577$. Exp$(1)$: median $\ln 2 \approx 0,693$, $\mathrm{SD} = 1$. Normal$(1, 1/3)$: median $1$, $\mathrm{SD} \approx 0,577$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $P(X > 2)$ untuk ketiganya: Uniform$(0,2)$ memberi $0$ (mustahil!), Normal$(1, 1/3)$ memberi $1 - \Phi(\sqrt{3}) \approx 0,0416$, sedangkan Exp$(1)$ memberi $e^{-2} \approx 0,1353$ (lebih dari tiga kali lipat Normal!). Latihan: bandingkan $P(X \lt 0)$ untuk ketiga distribusi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan univariat analitis tanpa data sampel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel perbandingan induk pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua proses dengan mean dan simpangan baku sama (Uniform dan Normal di atas) mempunyai peluang ekor yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita lama layanan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan sebaran Eksponensial, Uniform, dan Normal untuk memodelkan durasi layanan loket, antrean tunggal sederhana, serta target waktu tunggu pelanggan.</p>
  <details>
  <summary><h3>A. Memilih model durasi layanan berdasarkan ciri proses</h3></summary>
  <p><strong>Catatan:</strong> Membedakan waktu layanan acak murni, berjadwal ketat, dan bervariasi sempit di sekitar standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model yang paling tepat antara $\mathrm{Uniform}$, $\mathrm{Exp}$, dan $\mathcal{N}$ untuk suatu deskripsi layanan.</p>
  <h4>Poin bahasan</h4><p>Loket bank dengan tugas beragam (banyak cepat, sesekali sangat lama: cocok $\mathrm{Exp}$); mesin ATM otomatis dengan durasi teratur (cocok $\mathcal{N}$ sempit); rentang tetap tanpa preferensi (cocok $\mathrm{Uniform}$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan mekanisme layanan ke bentuk kurva densitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat $\widehat{CV} = s/\bar{x}$: dekat 1 $\to$ Exp; kecil ($\lt 0,3$) dan simetris $\to$ Normal; datar di $[a,b]$ $\to$ Uniform.</p>
  <h4>Contoh &amp; latihan</h4><p>Panggilan bantuan teknis tingkat lanjut memiliki rata-rata 8 menit dan $\mathrm{SD} = 7,8$ menit ($\widehat{CV} = 0,975$), sehingga model $\mathrm{Exp}(1/8)$ per menit sangat wajar. Sebaliknya, proses pemindaian tiket memiliki rata-rata 12 detik dan $\mathrm{SD} = 1,5$ detik ($\widehat{CV} = 0,125$), lebih sesuai $\mathcal{N}(12, 1,5^2)$. Latihan: pilih model untuk waktu tunggu lift yang bergerak konstan.</p>
  <h4>Batas Cakupan</h4><p>Campuran dua jenis layanan (misal transaksi cepat dan transaksi rumit) memerlukan model campuran densitas di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh materi Bab 8 hingga Bab 11 ke skenario operasional nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai model Normal untuk waktu panggilan dukungan yang memiliki $s \approx \bar{x}$ sehingga menghasilkan waktu negatif.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang memenuhi janji layanan (SLA)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang layanan selesai di bawah ambang janji T_maks (Service Level Agreement).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kepatuhan SLA $P(T \le T_{\text{maks}})$ pada ketiga model dan mencari parameter agar target tercapai.</p>
  <h4>Poin bahasan</h4><p>SLA 10 menit pada $\mathrm{Exp}(1/6)$; SLA 15 menit pada $\mathcal{N}(11, 2^2)$; dampak penambahan kecepatan layanan terhadap kepatuhan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan SLA $= P(T \le T_{\text{maks}}) = F_T(T_{\text{maks}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Exp($\lambda$): $F(T_{\text{maks}}) = 1 - e^{-\lambda T_{\text{maks}}}$. Target $p_0$ tercapai bila $\lambda \ge -\frac{\ln(1 - p_0)}{T_{\text{maks}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika durasi layanan $\mathrm{Exp}(1/6)$ menit dan SLA adalah 10 menit, tingkat kepatuhan adalah $1 - e^{-10/6} \approx 0,8111$ (81,1 persen). Agar kepatuhan naik menjadi 95 persen pada SLA 10 menit, laju harus dinaikkan menjadi $\lambda \ge -\ln(0,05)/10 \approx 0,2996$/menit (rata-rata layanan turun ke $3,34$ menit). Latihan: hitung kepatuhan SLA 15 menit untuk $\mathrm{Exp}(1/6)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan waktu antre sebelum pelanggan mulai dilayani.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung CDF Eksponensial (Bab 9) dan invers kuantil (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata 6 menit dengan SLA 10 menit otomatis memberi kepatuhan di atas 95 persen.</p>
  </details>
  <details>
  <summary><h3>C. Sisa waktu layanan saat pelanggan sudah menunggu</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat tanpa ingatan pada kasus pelanggan yang melihat meja loket sedang terisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang menunggu tambahan lebih dari $t$ menit bersyarat pelanggan sebelumnya sudah dilayani $s$ menit.</p>
  <h4>Poin bahasan</h4><p>Pada $\mathrm{Exp}(\lambda)$: tambahan waktu tidak berkurang walau $s$ besar; kontras tajam bila layanan bersifat $\mathrm{Uniform}(2, 10)$ di mana sisa waktu menyusut! [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi bersyarat sisa waktu $(T - s) \mid (T > s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\mathrm{Exp}(1/6)$: $P(T > s + 5 \mid T > s) = e^{-5/6} \approx 0,4346$. Untuk $\mathrm{Uniform}(2, 10)$ dan $s = 5$: $P(T > 8 \mid T > 5) = 2/5 = 0,40$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada loket $\mathrm{Uniform}(2, 10)$ menit, jika pelanggan sudah dilayani 8 menit, sisa waktu paling lama pasti 2 menit lagi! Berbeda sekali dengan loket $\mathrm{Exp}(1/6)$ di mana setelah 8 menit pelanggan masih rata-rata butuh 6 menit lagi. Latihan: hitung sisa waktu rata-rata pada $\mathrm{Uniform}(2, 10)$ bila sudah berjalan 7 menit.</p>
  <h4>Batas Cakupan</h4><p>Perilaku antrean multi-pelayan (M/M/c) dibahas pada rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 10 Subbab A dan C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sifat tanpa ingatan pada proses layanan yang memiliki batas atas durasi ketat.</p>
  </details>
  <details>
  <summary><h3>D. Dua loket independen berjalan bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapan salah satu dari dua loket pertama kali kosong memakai minimum Eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan distribusi dan rata-rata waktu tunggu sampai salah satu dari dua loket yang sedang sibuk selesai melayani.</p>
  <h4>Poin bahasan</h4><p>Minimum $M = \min(T_1, T_2)$ dengan $T_1 \sim \mathrm{Exp}(\lambda_1), T_2 \sim \mathrm{Exp}(\lambda_2)$ bebas; hasil $M \sim \mathrm{Exp}(\lambda_1 + \lambda_2)$; peluang loket 1 selesai lebih dulu $\lambda_1/(\lambda_1+\lambda_2)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu selesai pertama dari dua proses layanan paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E[\min(T_1, T_2)] = \frac{1}{\lambda_1 + \lambda_2}$ dan $P(T_1 \lt T_2) = \frac{\lambda_1}{\lambda_1 + \lambda_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kasir masing-masing melayani rata-rata 6 menit ($\lambda_1 = 1/6$) dan 4 menit ($\lambda_2 = 1/4$). Bila keduanya sedang sibuk, waktu tunggu hingga salah satu kasir kosong bersebaran $\mathrm{Exp}(1/6 + 1/4) = \mathrm{Exp}(5/12)$ dengan rata-rata $12/5 = 2,4$ menit! Peluang kasir kedua selesai lebih dulu adalah $(1/4)/(5/12) = 0,60$. Latihan: hitung peluang Anda menunggu lebih dari 3 menit.</p>
  <h4>Batas Cakupan</h4><p>Waktu sampai KEDUANYA selesai ($\max(T_1, T_2)$) tidak bersebaran Eksponensial.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung Bab 9 Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata waktu tunggu $(6+4)/2 = 5$ menit alih-alih kebalikan jumlah laju $2,4$ menit.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir beban total dari biaya denda keterlambatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ekspektasi penalti finansial bila layanan melampaui SLA T_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai harapan denda linear per menit keterlambatan menggunakan LOTUS kontinu.</p>
  <h4>Poin bahasan</h4><p>Fungsi denda $D(T) = c \cdot \max(0, T - T_0)$; integral $\int_{T_0}^{\infty} c(t - T_0) f_T(t)\,dt$; kemudahan pada $\mathrm{Exp}(\lambda)$ karena sifat tanpa ingatan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlambatan berlebih (excess delay) $E[\max(0, T - T_0)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $T \sim \mathrm{Exp}(\lambda)$: $E[\max(0, T - T_0)] = P(T > T_0) \cdot E[T - T_0 \mid T > T_0] = \frac{e^{-\lambda T_0}}{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $T \sim \mathrm{Exp}(1/6)$ menit, ambang SLA $T_0 = 10$ menit, dan denda Rp2.000 per menit keterlambatan, ekspektasi denda per pelanggan adalah $2000 \cdot 6 e^{-10/6} \approx 12000(0,1889) \approx 2266$ rupiah. Latihan: hitung ulang ekspektasi denda bila ambang dilonggarkan ke $T_0 = 12$ menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya tetap kehilangan loyalitas pelanggan jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menyatukan LOTUS (Bab 6), SLA (Bab 15), dan sifat tanpa ingatan (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengalikan $P(T > 10)$ dengan $2000$ tanpa memperhitungkan rata-rata durasi kelebihan sebesar 6 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang di selang</h2></summary>
<p><strong>Catatan:</strong> Menghimpun metode praktis untuk menaksir peluang selang dari data empiris (ECDF), aturan empiris, pertidaksamaan dasar, dan integrasi numerik.</p>
  <details>
  <summary><h3>A. Fungsi sebaran kumulatif empiris (ECDF) dari sampel</h3></summary>
  <p><strong>Catatan:</strong> Menaksir F(x) langsung dari data tanpa memaksakan asumsi bentuk kurva parametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\hat{F}_n(x)$ dan menaksir peluang selang $P(a \lt X \le b)$ dari daftar pengamatan kontinu.</p>
  <h4>Poin bahasan</h4><p>Definisi $\hat{F}_n(x) = \frac{1}{n}\sum_{i=1}^n \mathbf{1}_{\{X_i \le x\}}$; sifat tak bias dan galat baku $\sqrt{F(x)(1-F(x))/n}$; bentuk grafik tangga halus saat $n$ membesar [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>ECDF (empirical cumulative distribution function) $\hat{F}_n(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\hat{P}(a \lt X \le b) = \hat{F}_n(b) - \hat{F}_n(a)$, dengan galat baku konservatif paling besar $\frac{1}{2\sqrt{n}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $n = 250$ pengukuran waktu respon server, 45 pengukuran jatuh pada selang $(100, 150]$ ms. Maka taksiran empirisnya adalah $\hat{p} = 45/250 = 0,18$, dengan galat baku $\sqrt{0,18(0,82)/250} \approx 0,0243$. Latihan: berapa ukuran sampel minimum agar galat baku konservatif taksiran peluang selang $\le 0,02$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pita kepercayaan serentak Dvoretzky-Kiefer-Wolfowitz (DKW).</p>
  <h4>Keterkaitan</h4><p>Menjembatani indikator Bernoulli dari Buku 10 ke estimasi CDF Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $n - 1$ alih-alih $n$ saat menghitung ECDF.</p>
  </details>
  <details>
  <summary><h3>B. Histogram berdensitas versus histogram frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan luas total batang histogram sama dengan 1 agar bisa disandingkan langsung dengan kurva PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi frekuensi kelas ke tinggi densitas $h_j = \frac{n_j}{n \cdot w_j}$ untuk memeriksa kecocokan model secara visual.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tinggi frekuensi ($n_j$) vs densitas ($n_j/(n w_j)$); efek lebar kelas $w_j$; perbandingan visual kurva PDF di atas histogram [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Histogram ternormalisasi luas (density histogram).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinggi batang kelas ke-$j$: $\hat{f}_j = \frac{n_j}{n \cdot w_j}$ sehingga $\sum_j \hat{f}_j w_j = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $n = 100$ data, kelas $[10, 12)$ (lebar $w = 2$) berisi $n_j = 24$ data. Tinggi histogram frekuensi adalah $24$, tetapi tinggi histogram densitas adalah $24/(100 \cdot 2) = 0,12$. Latihan: hitung tinggi densitas untuk kelas $[12, 16)$ (lebar $4$) yang berisi 28 data.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode kernel density estimation (KDE) atau aturan pemilihan lebar kelas Freedman-Diaconis.</p>
  <h4>Keterkaitan</h4><p>Menyambung pengertian satuan PDF pada Bab 1 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva PDF Normal langsung di atas histogram berfrekuensi mentah sehingga skalanya tidak cocok.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir peluang selang memakai batas Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Memakai batas bebas-distribusi ketika hanya mean dan simpangan baku yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas bawah konservatif $P(|X - \mu| \lt k\sigma) \ge 1 - 1/k^2$ tanpa mengasumsikan bentuk Normal.</p>
  <h4>Poin bahasan</h4><p>Batas Chebyshev untuk $k = 2$ (minimal 75 persen) dan $k = 3$ (minimal 88,9 persen); perbandingan dengan aturan empiris Normal (95 persen dan 99,7 persen) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pertidaksamaan Chebyshev sebagai jaring pengaman bebas-asumsi distribusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k > 1$: $P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$ dan $P(|X - \mu| \lt k\sigma) \ge 1 - \frac{1}{k^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu proses memiliki $\mu = 50$ dan $\sigma = 4$ tanpa diketahui bentuk kurvanya, peluang jatuh di $[42, 58]$ ($k = 2$) dijamin minimal $1 - 1/4 = 0,75$ (75 persen), jauh lebih hati-hati dibanding klaim Normal 95,4 persen. Latihan: cari batas atas $P(|X - 50| \ge 16)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap Chebyshev serta pertidaksamaan Markov dan Chernoff dibahas tuntas pada rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif aman ketika uji Normalitas Bab 11 Subbab E gagal.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan 68-95-99,7 pada distribusi tak diketahui yang ternyata sangat menceng.</p>
  </details>
  <details>
  <summary><h3>D. Aturan titik tengah dan trapesium untuk PDF tanpa rumus tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan peluang selang menggunakan jumlah Riemann dengan evaluasi kesalahan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir $P(a \le X \le b)$ pada fungsi densitas rumit menggunakan aturan trapesium atau Simpson 1/3 sederhana.</p>
  <h4>Poin bahasan</h4><p>Aturan trapesium $h[\frac{1}{2}f(x_0) + f(x_1) + \text{sampai } \frac{1}{2}f(x_m)]$; pengecekan arah galat berdasarkan kecekungan $f''(x)$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi numerik selang sempit untuk peluang kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan trapesium 2 pias ($h = (b-a)/2$): $\int_a^b f(x)\,dx \approx \frac{h}{2}[f(a) + 2f(a+h) + f(b)]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Taksir $P(0 \le X \le 1)$ untuk $f(x) = \frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ memakai $h = 0,5$: $f(0) \approx 0,3989$, $f(0,5) \approx 0,3521$, $f(1) \approx 0,2420$. Hasil $= 0,25[0,3989 + 2(0,3521) + 0,2420] = 0,3363$ (selisih sekitar 0,005 dari nilai eksak $0,3413$). Latihan: coba ulang dengan 4 pias atau aturan Simpson 1/3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis galat kuadratur orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Memperluas aturan Riemann tengah dari Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan titik dalam $f(a+h)$ dengan 2 pada rumus trapesium komposit.</p>
  </details>
  <details>
  <summary><h3>E. Simulasi Monte Carlo sederhana untuk peluang selang</h3></summary>
  <p><strong>Catatan:</strong> Menaksir peluang selang dengan membangkitkan n sampel acak dan menghitung proporsi yang masuk ke selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema taksiran Monte Carlo dan menghitung jumlah iterasi $n$ untuk mencapai ketelitian yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Pembangkitan $X_1, X_2$ hingga $X_n$ (misal lewat transformasi invers); penghitungan $\hat{p}_n = \frac{1}{n}\sum \mathbf{1}_{\{a \le X_i \le b\}}$; laju galat $1/\sqrt{n}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator peluang Monte Carlo $\hat{p}_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{SE}(\hat{p}_n) = \sqrt{\frac{p(1-p)}{n}} \le \frac{1}{2\sqrt{n}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memperkecil galat baku simulasi Monte Carlo menjadi sekitar $0,005$ (0,5 persen), diperlukan $n \approx \frac{1}{4(0,005)^2} = 10000$ sampel simulasi. Untuk ketelitian $0,001$, diperlukan $250000$ sampel. Latihan: hitung galat baku bila $n = 1600$ dan proporsi teramati $\hat{p} = 0,25$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik reduksi varian seperti antithetic variates atau importance sampling.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab E (transformasi invers) dengan Bab 16 Subbab A (ECDF).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hanya 50 iterasi simulasi lalu melaporkan peluang hingga 4 angka desimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel densitas dan momen</h2></summary>
<p><strong>Catatan:</strong> Menghimpun lembar rujukan ringkas seluruh parameter, dukungan, PDF, CDF, mean, varian, MGF, dan sifat khas sebaran kontinu utama pada Buku 12.</p>
  <details>
  <summary><h3>A. Ringkasan Uniform(a, b) dan densitas daya sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan Uniform Kontinu dan keluarga densitas daya f(x) = kx^(k-1) pada [0,1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dukungan, PDF, CDF, mean, dan varian keluarga berdukungan terbatas sederhana.</p>
  <h4>Poin bahasan</h4><p>Uniform$(a,b)$: $f=1/(b-a)$, $E=(a+b)/2$, $\mathrm{Var}=(b-a)^2/12$; Daya$(k)$ pada $[0,1]$: $f=kx^{k-1}$, $F=x^k$, $E=k/(k+1)$, $\mathrm{Var}=k/[(k+1)^2(k+2)]$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga Beta khusus $\mathrm{Beta}(k, 1)$ dengan PDF $kx^{k-1}$ pada $[0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek di $k = 1$ (Uniform(0,1)): $E = 1/2$, $\mathrm{Var} = 1/(4\cdot 3) = 1/12$. Di $k = 2$ ($f(x)=2x$): $E = 2/3$, $\mathrm{Var} = 2/(9\cdot 4) = 1/18$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel ringkas ini langsung memverifikasi contoh $f(x)=2x$ (Bab 2-7) dan $f(x)=3x^2$ (Bab 14) dalam satu baris rumus! Latihan: substitusikan $k = 4$ dan hitung mean serta varian $f(x) = 4x^3$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Keluarga $\mathrm{Beta}(\alpha, \beta)$ umum dibahas di buku lanjutan rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menyajikan ulang hasil Bab 2, 4, 6, 7, dan 8 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $E = (a+b)/2$ untuk densitas daya tidak simetris pada $[0,1]$.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan Eksponensial(lambda) dan Pareto(x_m, alpha)</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan dua distribusi positif berdukungan tak hingga: ekor ringan-sedang (Exp) vs ekor berat (Pareto).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku ekor, keberadaan momen, dan fungsi hazard antara Eksponensial dan Pareto.</p>
  <h4>Poin bahasan</h4><p>Eksponensial($\lambda$): $S(x) = e^{-\lambda x}$, semua momen ada, $h(x)=\lambda$ konstan; Pareto($x_m, \alpha$): $S(x) = (x_m/x)^\alpha$, momen ke-$r$ ada hanya jika $r \lt \alpha$, $h(x) = \alpha/x$ menurun [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ekor eksponensial (meluruh cepat) versus ekor hukum pangkat (power-law tail, meluruh lambat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pareto: $f(x) = \frac{\alpha x_m^\alpha}{x^{\alpha+1}}$ ($x \ge x_m$); $E[X] = \frac{\alpha x_m}{\alpha - 1}$ untuk $\alpha > 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x_m = 1, \alpha = 2$, $E[X] = 2$ namun $E[X^2] = \infty$ (varian tak hingga!). Sebaliknya $\mathrm{Exp}(0,5)$ juga punya $E[X] = 2$ namun $E[X^2] = 8$ (varian $4$). Latihan: cek untuk $\alpha = 3$, apakah varian Pareto ada?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teori proses titik ekstrem untuk data berekor Pareto.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan Bab 9 dengan contoh Pareto pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua distribusi positif tak terbatas mempunyai varian hingga seperti Eksponensial.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Normal(mu, sigma^2) dan Normal Baku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh konstanta kunci, momen, MGF, dan kuantil kritis distribusi Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat dengan tepat PDF, sifat simetri, MGF, kemencengan (0), kurtosis berlebih (0), dan kuantil kritis Normal baku.</p>
  <h4>Poin bahasan</h4><p>Dukungan $\mathbb{R}$; mean = median = modus = $\mu$; MGF $\exp(\mu t + \frac{1}{2}\sigma^2 t^2)$; nilai kritis $z_{0,95}=1,645$, $z_{0,975}=1,960$, $z_{0,995}=2,576$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter acuan distribusi Normal baku $Z \sim \mathcal{N}(0, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Phi(1) \approx 0,8413$; $\Phi(1,645) \approx 0,95$; $\Phi(1,96) \approx 0,975$; $\Phi(2) \approx 0,9772$; $\Phi(3) \approx 0,9987$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathcal{N}(20, 4)$, batas 95 persen dua sisi adalah $20 \pm 1,96(2) = [16,08; 23,92]$. Latihan: hitung batas 99 persen dua sisi menggunakan $z_{0,995} = 2,576$.</p>
  <h4>Batas Cakupan</h4><p>Bukti kestabilan penjumlahan dua peubah Normal bebas disajikan di Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 11 sebagai lembar rujukan cepat.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara nilai kritis dua ekor $1,96$ dan nilai kritis satu ekor $1,645$.</p>
  </details>
  <details>
  <summary><h3>D. Tabel MGF, fungsi sintasan, dan laju hazard</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan ketiga fungsi karakterisasi utama untuk Uniform, Eksponensial, dan Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih representasi terbaik (PDF, CDF, sintasan, hazard, atau MGF) untuk menyelesaikan soal kontinu secara tercepat.</p>
  <h4>Poin bahasan</h4><p>PDF untuk kerapatan/modus; CDF untuk peluang selang/kuantil; sintasan untuk analisis keandalan & rumus ekor; hazard untuk pola penuaan; MGF untuk momen & penjumlahan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan informasi: mengetahui salah satu dari PDF, CDF, sintasan, hazard, atau MGF (di sekitar 0) menentukan distribusi secara unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek domain MGF: Uniform (semua $t \in \mathbb{R}$), Normal (semua $t \in \mathbb{R}$), Eksponensial ($t \lt \lambda$), Pareto (hanya $t \le 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika diminta membuktikan sifat tanpa ingatan atau mencari minimum komponen seri, memakai fungsi sintasan $S(x)$ memotong perhitungan menjadi satu baris alih-alih menulis integral ganda. Latihan: pilih fungsi paling ringkas untuk membuktikan $\min(X_1, X_2) \sim \mathrm{Exp}(\lambda_1 + \lambda_2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi karakteristik kompleks $E[e^{itX}]$.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 4, 5, 7, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Berusaha selalu memulai setiap soal dari rumus PDF padahal bentuk sintasan atau MGF jauh lebih sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Pohon keputusan pemilihan model kontinu dasar</h3></summary>
  <p><strong>Catatan:</strong> Alur cepat memilih Uniform, Eksponensial, Normal, atau Pareto dari dukungan dan mekanisme data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih model kontinu yang paling proporsional berdasarkan dukungan fisik, simetri, dan pola keausan/risiko.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan 1: apakah terbatas di $[a,b]$ tanpa kecenderungan pusat? (Uniform); Pertanyaan 2: apakah waktu tunggu acak tanpa penuaan ($\widehat{CV}\approx 1$)? (Exp); Pertanyaan 3: apakah simetris di sekitar pusat dengan $\mu \gg 3\sigma$? (Normal); Pertanyaan 4: apakah berekor sangat panjang? (Pareto/Lognormal) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Heuristik pemodelan awal sebelum uji kecocokan statistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring cepat: terbatas datar $\to$ Uniform; positif tanpa ingatan $\to$ Exp; lonceng simetris $\to$ Normal; ekor berat ekstrem $\to$ Pareto.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat pembulatan mesin CNC cocok Uniform; jarak waktu antar-kegagalan paket internet cocok Eksponensial; diameter baut produksi massal cocok Normal; besar klaim bencana besar lebih dekat Pareto. Latihan: sarankan model awal untuk berat isi bersih kemasan kopi 500 gram.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup distribusi Gamma, Weibull penuh, atau Beta yang menjadi topik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada kajian kasus masa pakai komponen di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih model tanpa memeriksa apakah dukungannya mengizinkan nilai fisik yang mustahil (seperti usia negatif).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus masa pakai komponen</h2></summary>
<p><strong>Catatan:</strong> Studi kasus teknik keandalan yang membandingkan model Eksponensial versus Weibull/Normal pada data umur pakai komponen, menghitung masa garansi, dan merancang redundansi.</p>
  <details>
  <summary><h3>A. Eksplorasi data masa pakai dan indeks koefisien variasi</h3></summary>
  <p><strong>Catatan:</strong> Meringkas statistik sampel umur pakai 100 unit komponen elektronik dalam jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\bar{x}$, $s$, dan $\widehat{CV} = s/\bar{x}$ untuk menguji kelayakan awal asumsi tanpa ingatan Eksponensial.</p>
  <h4>Poin bahasan</h4><p>Data sampel $n = 100$ komponen: misal $\bar{x} = 1020$ jam dan $s = 980$ jam ($\widehat{CV} \approx 0,961$); pengecekan apakah ada tanda keausan dini atau akhir [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Mean time to failure (MTTF) sampel $\bar{x}$ dan koefisien variasi $\widehat{CV} = s/\bar{x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penduga laju gagal metode momen: $\hat{\lambda} = \frac{1}{\bar{x}} = \frac{1}{1020} \approx 0,0009804$ kegagalan/jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $\widehat{CV} = 0,961$ sangat dekat dengan 1 (ciri khas Eksponensial), model $\mathrm{Exp}(\lambda = 0,001)$ per jam menjadi kandidat awal yang kuat untuk menggambarkan fase umur berguna komponen tersebut. Latihan: jika lini lain memberi $\bar{x} = 1020$ jam namun $s = 150$ jam, apa kesimpulan tentang pola kegagalannya?</p>
  <h4>Batas Cakupan</h4><p>Data diperlakukan lengkap tanpa penyensoran kanan (right-censoring); analisis survival tersensor berada di luar cakupan Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjalankan diagnostik Bab 10 Subbab E pada skenario industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai simpangan baku sampel $s$ dan langsung memasang model Eksponensial hanya karena rata-ratanya diketahui.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung fungsi keandalan R(t) dan peluang klaim garansi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan model Exp(0,001) menjadi persentase unit yang bertahan hingga t jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keandalan $R(t) = e^{-\lambda t}$ serta ekspektasi proporsi klaim garansi pada periode $t_G$.</p>
  <h4>Poin bahasan</h4><p>Fungsi keandalan $R(t) = P(T > t)$; peluang klaim garansi $F(t_G) = 1 - R(t_G)$; perbandingan masa garansi 100, 200, dan 500 jam [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Periode garansi $t_G$ dan tingkat kegagalan kumulatif dalam masa garansi $F(t_G)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\lambda = 0,001$/jam: $R(t) = e^{-0,001 t}$ dan $F(t_G) = 1 - e^{-0,001 t_G}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garansi $t_G = 100$ jam, peluang unit rusak dalam masa garansi adalah $1 - e^{-0,1} \approx 0,0952$ (9,5 persen). Jika dinaikkan ke $t_G = 200$ jam, peluang klaim naik ke $1 - e^{-0,2} \approx 0,1813$ (18,1 persen). Latihan: hitung peluang klaim garansi untuk $t_G = 500$ jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan variasi suhu atau beban listrik antar-pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung fungsi sintasan Bab 9 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan masa garansi dari 100 ke 200 jam hanya menggandakan klaim menjadi persis $2 \times 9,52$ (sebenarnya melandai sedikit menjadi 18,13 persen karena faktor eksponensial).</p>
  </details>
  <details>
  <summary><h3>C. Menetapkan batas masa garansi berdasarkan risiko klaim</h3></summary>
  <p><strong>Catatan:</strong> Membalik masalah: menentukan t_G maksimum agar klaim garansi tidak melampaui target 5 persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kuantil bawah $q_{0,05}$ sebagai rekomendasi durasi garansi maksimum.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian $1 - e^{-\lambda t_G} \le 0,05$; perbandingan sensitivitas terhadap perubahan $\lambda$ sebesar $\pm 10$ persen [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas garansi aman $t_G$ untuk batas klaim maksimum $\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$t_G = -\frac{\ln(1 - \alpha)}{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target klaim maksimum $\alpha = 0,05$ dengan $\lambda = 0,001$/jam, diperoleh $t_G = -\ln(0,95)/0,001 \approx 51,29$ jam (dibulatkan ke bawah menjadi 50 jam aman!). Latihan: hitung batas garansi aman bila manajemen bersedia menanggung risiko klaim 10 persen.</p>
  <h4>Batas Cakupan</h4><p>Pada praktiknya pabrikan juga membandingkan batas 50 jam tersebut terhadap biaya penggantian dan ekspektasi pasar.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung invers kuantil Eksponensial dari Bab 9 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $51,29$ jam ke atas menjadi $60$ jam sehingga risiko klaim melampaui target 5 persen.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan konfigurasi seri dan paralel dua komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi peningkatan keandalan dan MTTF bila dua komponen identik dipasang paralel vs seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fungsi keandalan dan MTTF untuk sistem seri $M = \min(T_1, T_2)$ dan sistem paralel $L = \max(T_1, T_2)$.</p>
  <h4>Poin bahasan</h4><p>Seri: $R_{\text{seri}}(t) = e^{-2\lambda t}$, MTTF $= 1/(2\lambda)$; Paralel: $R_{\text{par}}(t) = 1 - (1 - e^{-\lambda t})^2 = 2e^{-\lambda t} - e^{-2\lambda t}$, MTTF $= \frac{3}{2\lambda}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Redundansi paralel aktif dua komponen identik independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathrm{MTTF}_{\text{seri}} = \frac{1}{2\lambda}$, $\mathrm{MTTF}_{\text{tunggal}} = \frac{1}{\lambda}$, $\mathrm{MTTF}_{\text{par}} = \frac{3}{2\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\lambda = 0,001$/jam ($\mathrm{MTTF} = 1000$ jam): sistem seri memangkas umur rata-rata menjadi hanya $500$ jam; sistem paralel menaikkan umur rata-rata menjadi $1500$ jam (hanya naik 50 persen, bukan dua kali lipat!), tetapi memangkas peluang gagal dalam 100 jam dari $9,52$ persen menjadi $(0,0952)^2 \approx 0,91$ persen! Latihan: hitung peluang gagal sistem paralel pada $t = 200$ jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup redundansi siaga dingin (cold standby) yang menghasilkan distribusi Erlang(2, $\lambda$).</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 9 Subbab F ke perbandingan sistem paralel.</p>
  <h4>Kesalahan umum</h4><p>Mengira memasang dua komponen identik paralel aktif menggandakan MTTF menjadi $2000$ jam (sebenarnya $1500$ jam).</p>
  </details>
  <details>
  <summary><h3>E. Pembanding alternatif: kapan beralih ke Weibull atau Normal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola keausan mekanis dengan contoh fungsi hazard naik h(t) = 2at (Rayleigh/Weibull k=2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keandalan Eksponensial (hazard konstan) dengan model keausan Rayleigh ($k=2$, hazard naik linear) pada mean sama.</p>
  <h4>Poin bahasan</h4><p>Fungsi sintasan Rayleigh $R(t) = e^{-t^2/\beta^2}$; perbandingan klaim garansi awal $t = 100$ jam antara model Eksponensial dan Rayleigh yang punya MTTF sama 1000 jam [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Efek salah spesifikasi distribusi (model misspecification) terhadap prediksi risiko jangka pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Rayleigh $k=2$: $\mathrm{MTTF} = \beta\frac{\sqrt{\pi}}{2} \approx 0,8862\beta$. Agar MTTF $= 1000$, pilih $\beta \approx 1128,4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Di usia awal $t = 100$ jam, model Eksponensial memprediksi klaim $9,52$ persen, sedangkan model Rayleigh ($k=2$, baru mulai aus) hanya memprediksi $1 - e^{-(100/1128,4)^2} \approx 0,0078$ (0,78 persen ,  selisih lebih dari 12 kali lipat!). Latihan: bandingkan kedua model di usia lanjut $t = 2000$ jam.</p>
  <h4>Batas Cakupan</h4><p>Estimasi parameter Weibull penuh dari data uji memerlukan perangkat lunak statistik dan tidak dihitung manual di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan hazard di Bab 9 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selama MTTF sama, dua model keandalan berbeda pasti memberi taksiran klaim garansi yang mirip.</p>
  </details>
  <details>
  <summary><h3>F. Rekomendasi garansi, pemantauan lapangan, dan audit ulang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan teknis dan ekonomi dari hasil kajian kasus komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rekomendasi garansi yang dilengkapi cadangan biaya klaim dan prosedur verifikasi ulang dari data pengembalian nyata.</p>
  <h4>Poin bahasan</h4><p>Analisis biaya penggantian per klaim; perbandingan dua kebijakan (tanpa redundansi + garansi 50 jam vs paralel + garansi 200 jam); pemicu kalibrasi ulang bila tingkat klaim lapangan menyimpang [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya harapan garansi per unit terjual $= c_{\text{ganti}} \cdot F(t_G)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan audit ulang: jika proporsi klaim teramati dari $n = 100$ unit pada $t_G = 100$ jam melebihi batas atas kasar $0,0952 + 2\sqrt{0,0952(0,9048)/100} \approx 0,154$, laju $\lambda$ harus ditaksir ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika biaya ganti satu komponen Rp150.000 dan garansi ditetapkan 100 jam ($F(100) = 0,0952$), perusahaan wajib menyisihkan cadangan Rp14.280 per unit terjual. Memakai desain paralel memangkas cadangan klaim 100 jam menjadi hanya Rp1.365 per unit! Latihan: hitung penghematan cadangan per 10.000 unit terjual.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan biaya tambahan pembelian komponen kedua untuk konfigurasi paralel.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh kajian kasus dan mengantarkan ke daftar periksa Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghitung cadangan biaya garansi hanya dari rata-rata MTTF tanpa melihat peluang ekor kiri $F(t_G)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Daftar periksa induk dan jembatan ke Buku 13</h2></summary>
<p><strong>Catatan:</strong> Audit penguasaan seluruh fondasi variabel acak kontinu tunggal sebelum memasuki sebaran gabungan dua variabel, marginal, bersyarat, dan Jacobian di Buku 13.</p>
  <details>
  <summary><h3>A. Daftar periksa validitas PDF, CDF, dan integral peluang</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa pembaca bebas dari kesalahan dasar transisi diskrit ke kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca selalu memeriksa $f \ge 0$, luas total 1, pemotongan batas dukungan, serta kontinuitas CDF di titik sambung.</p>
  <h4>Poin bahasan</h4><p>Empat cek cepat: (1) $f(x) \ge 0$ (boleh $> 1$), (2) $\int f = 1$, (3) $P(X=x)=0$ dan tanda $\lt/\le$ setara, (4) $F' = f$ dengan $F(-\infty)=0, F(\infty)=1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kecakapan inti Bab 1 sampai Bab 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(a \le X \le b) = \int_a^b f(x)\,dx = F(b) - F(a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum melangkah ke Buku 13, uji diri: jika $F(x) = 1 - e^{-x^2}$ ($x \ge 0$), Anda harus dapat langsung menyebut $f(x) = 2xe^{-x^2}$, $P(X > 1) = e^{-1}$, dan median $= \sqrt{\ln 2}$. Latihan: cek apakah Anda bisa menemukan $E[X]$ dengan rumus ekor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang seluruh penurunan definisi Bab 1 hingga Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib sebelum integral ganda pada Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Memulai Buku 13 ketika masih sering lupa memotong batas integral terhadap dukungan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa momen, LOTUS, dan pembakuan</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi penguasaan mean, varian, MGF, dan transformasi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca mahir memakai LOTUS, rumus pintas $E[X^2] - \mu^2$, rumus ekor, serta pembakuan skor-$Z$.</p>
  <h4>Poin bahasan</h4><p>Cek cepat: $\mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$, $\mu$ wajib berada dalam dukungan, $\mathrm{Var} > 0$ untuk PDF sejati, dan cek eksistensi momen (ingat contoh Pareto/Cauchy) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Standar kecakapan inti Bab 6 dan Bab 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Z = \frac{X - \mu}{\sigma} \implies E[Z] = 0, \mathrm{Var}(Z) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji cepat: jika $X \sim \mathrm{Uniform}(2, 8)$, langsung terhitung $\mu = 5, \sigma^2 = 3, \sigma = \sqrt{3}$. Bila $Y = 10 - 2X$, maka $E[Y] = 0$ dan $\mathrm{Var}(Y) = 12$. Latihan: ulangi untuk $X \sim \mathrm{Exp}(2)$.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup kovarians $\mathrm{Cov}(X, Y)$ yang menjadi inti Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira varian ikut bergeser oleh konstanta $+b$.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa tiga keluarga kontinu dasar</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hafalan bermakna atas parameter, sifat khas, dan batas asumsi Uniform, Eksponensial, dan Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara instan kapan memakai Uniform, Eksponensial, atau Normal beserta nilai mean, varian, dan kuantil utamanya.</p>
  <h4>Poin bahasan</h4><p>Uniform (datar, $(b-a)^2/12$); Eksponensial (tanpa ingatan, $1/\lambda$, $CV=1$, hazard konstan); Normal (simetris lonceng, $\mu \pm \sigma$, 68-95-99,7) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kumpulan rujukan inti Bab 8 sampai Bab 11.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek tanda tangan: $\mathrm{SD}/\text{mean} = 1$ (Exp); $F(x)$ linear (Uniform); $f(\mu-u) = f(\mu+u)$ dan $\gamma_2 = 0$ (Normal).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila ditanya peluang sistem seri dua komponen identik $\mathrm{Exp}(\lambda)$, pembaca langsung tahu lajunya $2\lambda$ tanpa menurunkan dari nol. Latihan: sebutkan dua sifat berbeda antara Uniform(0,1) dan Exp(1).</p>
  <h4>Batas Cakupan</h4><p>Distribusi Gamma, Beta, Chi-kuadrat, $t$, dan $F$ dipelajari di buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 8 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tertukar konvensi parameter $\lambda$ (laju) dan $\beta = 1/\lambda$ (rata-rata) pada Eksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Pratinjau densitas gabungan dan integral ganda di Buku 13</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan mengapa kita membutuhkan f_{X,Y}(x, y) untuk memodelkan dua besaran kontinu sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dua syarat validitas PDF gabungan dan cara memperoleh PDF marginal lewat integrasi parsial.</p>
  <h4>Poin bahasan</h4><p>Analogi volume di bawah permukaan $z = f_{X,Y}(x, y)$; syarat $\iint f(x,y)\,dx\,dy = 1$; marginalisasi $f_X(x) = \int f_{X,Y}(x,y)\,dy$; independensi $f_{X,Y}(x,y) = f_X(x)f_Y(y)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>PDF gabungan (joint PDF) untuk pasangan $(X, Y)$ pada bidang $\mathbb{R}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P((X, Y) \in R) = \iint_R f_{X,Y}(x, y)\,dx\,dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tinggi badan $X$ dan berat badan $Y$ diukur bersamaan pada seseorang, keduanya jelas saling bergantung sehingga Buku 12 tidak cukup. Buku 13 memperluas kurva satu dimensi $f_X(x)$ menjadi permukaan dua dimensi $f_{X,Y}(x,y)$. Latihan: sebutkan satu pasangan peubah kontinu yang saling independen dan satu yang bergantung kuat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan integral ganda ataupun daerah segitiga di Buku 12 ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk langsung ke Bab 1 Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengetahui $f_X(x)$ dan $f_Y(y)$ secara terpisah selalu cukup untuk membangun $f_{X,Y}(x, y)$ (hanya cukup bila bebas!).</p>
  </details>
  <details>
  <summary><h3>E. Keterampilan kalkulus peubah banyak yang perlu disegarkan</h3></summary>
  <p><strong>Catatan:</strong> Daftar bekal prasyarat ringan sebelum memulai Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga keterampilan kalkulus dua peubah yang paling sering digunakan di Buku 13.</p>
  <h4>Poin bahasan</h4><p>Bekal 1: menentukan batas integral ganda pada daerah segitiga atau trapesium; Bekal 2: mengubah urutan integrasi $dx\,dy$ ke $dy\,dx$; Bekal 3: koordinat polar $dx\,dy = r\,dr\,d\theta$ (kunci pembuktian integral Gaussian $\sqrt{2\pi}$!) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat kalkulus multivariat untuk sebaran bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinat polar: $x = r\cos\theta$, $y = r\sin\theta$, $x^2 + y^2 = r^2$, elemen luas $r\,dr\,d\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh paling terkenal di teori peluang, $\left(\int_{-\infty}^{\infty} e^{-x^2/2}\,dx\right)^2 = \int_0^{2\pi}\int_0^{\infty} e^{-r^2/2} r\,dr\,d\theta = 2\pi$, yang akhirnya membuktikan faktor normalisasi $\frac{1}{\sqrt{2\pi}}$ pada Bab 11! Latihan: sketsakan daerah integrasi $0 \le x \le y \le 1$ di bidang $xy$.</p>
  <h4>Batas Cakupan</h4><p>Teori Jacobian umum dimensi $n$ dibahas bertahap di Buku 13 dan 14.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Blueprint Buku 12 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor pengali $r$ saat berpindah ke koordinat polar.</p>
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
