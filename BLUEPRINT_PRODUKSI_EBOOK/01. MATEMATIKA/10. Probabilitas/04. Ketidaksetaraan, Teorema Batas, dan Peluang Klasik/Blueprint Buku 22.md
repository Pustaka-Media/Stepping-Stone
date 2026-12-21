<h1>Peluang Geometris dan Eksperimen Tak Hingga</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> peluang pada ruang tak hingga kontinu (panjang, luas, dan volume), eksperimen berulang tak hingga (deret geometri), ketergantungan parameterisasi, serta paradoks geometris klasik seperti Bertrand. Penghitungan kombinatorial menjadi milik Buku 02–03, teorema batas menjadi milik Buku 18–21, transformasi peubah umum dan Jacobian menjadi milik Buku 15, sedangkan paradoks penalaran diskret menjadi milik Buku 06.</p>


<details>
<summary><h2>Bab 1: Gagasan peluang geometris</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan perluasan konsep peluang klasik dari pencacahan titik diskret menuju nisbah ukuran kontinu (panjang, luas, dan volume) pada ruang sampel tak hingga.</p>

  <details>
  <summary><h3>A. Perluasan ruang sampel ke titik kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rumus klasik pencacahan gagal pada ruang tak terhingga dan bagaimana titik di daerah menggantikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi dari rasio banyaknya hasil menuju rasio ukuran daerah.</li>
    <li>Interpretasi titik acak sebagai hasil satu eksperimen kontinu.</li>
    <li>Syarat ruang sampel berhingga ukurannya agar peluang terdefinisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\Omega \subset \mathbb{R}^d$ memiliki ukuran Lebesgue $\mu(\Omega) \in (0,\infty)$ dan titik dipilih seragam, maka peluang kejadian terukur $A \subseteq \Omega$ adalah $P(A) = \mu(A)/\mu(\Omega)$ (Ross, 2019; Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur umum: (1) tetapkan ruang $\Omega$ berhingga ukurannya; (2) nyatakan kejadian $A$ sebagai himpunan bagian $\Omega$; (3) hitung $\mu(A)$ dan $\mu(\Omega)$; (4) ambil nisbah $P(A)=\mu(A)/\mu(\Omega)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah titik jatuh seragam di selang $[0,10]$ dan kejadian $A=[2,5]$. Diperoleh $P(A) = (5-2)/(10-0) = 3/10 = 0{,}3000$. Latihan: hitung peluang titik berada di luar $[4,9]$ pada selang $[0,12]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas ruang sampel $\mathbb{R}^d$ berhingga ukuran; tidak mencakup teori ukuran abstrak Lebesgue atau integral Radon-Nikodym.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh Bab 2–19 serta menggeneralisasi peluang klasik pada Buku 02.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membagi banyaknya titik rasional atau bilangan cacah di dalam selang alih-alih mengukur panjangnya.</p>

  <p><strong>Catatan:</strong> Ukuran $\mu$ dapat berupa panjang ($d=1$), luas ($d=2$), atau volume ($d=3$).</p>
  </details>

  <details>
  <summary><h3>B. Interpretasi keseragaman dan kepadatan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi makna fisik asumsi pemilihan titik seragam pada sebuah daerah uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan antara peluang seragam dan fungsi kepadatan peluang (PDF) konstan.</li>
    <li>Makna kesetaraan peluang bagi dua subdaerah kongruen.</li>
    <li>Peran koordinat Kartesius dalam menjaga sifat keseragaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak seragam kontinu pada $\Omega$ memiliki kepadatan konstan $f(\mathbf{x}) = 1/\mu(\Omega)$ untuk $\mathbf{x} \in \Omega$ dan $0$ di luarnya (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap subdaerah terukur $A \subseteq \Omega$, integrasi kepadatan memberi $P(A) = \int_A \frac{1}{\mu(\Omega)}\, d\mathbf{x} = \mu(A)/\mu(\Omega)$. Dua daerah kongruen wajib memiliki peluang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan sasaran berbentuk persegi $[0,4]\times[0,4]$ memiliki $f(x,y)=1/16$. Peluang mengenai kuadran pertama $[0,2]\times[0,2]$ adalah $4/16 = 0{,}2500$. Latihan: tentukan $f(x,y)$ untuk cakram berjari-jari $R=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada distribusi seragam kontinu; kepadatan tak seragam dibahas pada Buku 12–13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri bidang dengan konsep PDF bersama pada Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pemilihan sudut seragam dan jari-jari seragam otomatis menghasilkan titik seragam pada cakram.</p>

  <p><strong>Catatan:</strong> Keseragaman sangat bergantung pada sistem parameterisasi yang dipilih.</p>
  </details>

  <details>
  <summary><h3>C. Aksioma Kolmogorov pada ruang kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa definisi peluang geometris memenuhi ketiga aksioma dasar Kolmogorov.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat tak negatif peluang bagi setiap subdaerah.</li>
    <li>Normalisasi peluang ruang sampel penuh menjadi satu.</li>
    <li>Aditivitas terhitung bagi barisan subdaerah saling lepas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ukuran $\mu$ yang tak negatif dan aditif terhitung, $P(A)=\mu(A)/\mu(\Omega)$ memenuhi $P(A)\ge 0$, $P(\Omega)=1$, dan $P(\bigcup_{i=1}^{\infty} A_i)=\sum_{i=1}^{\infty} P(A_i)$ untuk $A_i$ saling lepas (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan aksioma: (1) pastikan $\mu(A)\ge 0$; (2) periksa $\mu(\Omega)/\mu(\Omega)=1$; (3) uji irisan $A_i \cap A_j = \emptyset$ sebelum menjumlahkan peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partisi cakram berjari-jari $10$ menjadi tiga cincin $[0,2]$, $(2,5]$, dan $(5,10]$. Peluang masing-masing $4/100=0{,}0400$, $21/100=0{,}2100$, dan $75/100=0{,}7500$; jumlahnya tepat $1{,}0000$. Latihan: cek partisi persegi satuan menjadi empat segitiga diagonal.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada himpunan terukur; himpunan tak terukur seperti himpunan Vitali berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan aksioma dasar Buku 01 ke ruang sampel kontinu dan eksperimen tak hingga Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan luas dua daerah yang saling tumpang tindih tanpa mengurangkan ukuran irisannya.</p>

  <p><strong>Catatan:</strong> Aturan inklusi-eksklusi tetap berlaku persis untuk ukuran luas maupun volume.</p>
  </details>

  <details>
  <summary><h3>D. Membedakan kejadian mustahil dan berukuran nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan konseptual antara kejadian kosong dan kejadian tak kosong yang peluangnya nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kejadian mustahil sebagai himpunan kosong.</li>
    <li>Contoh titik tunggal atau garis tipis di dalam bidang.</li>
    <li>Mengapa peluang nol tidak selalu berarti tidak mungkin terjadi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang kontinu, $P(A)=0$ tidak mengimplikasikan $A=\emptyset$. Setiap titik tunggal $\{x_0\} \subset [0,1]$ memiliki panjang nol sehingga $P(\{x_0\})=0$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan uji: bila $\dim(A) \lt \dim(\Omega)$ (misal garis di dalam bidang), maka $\mu_d(A)=0$ dan $P(A)=0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang jarum jatuh tepat di titik $x=0{,}5$ pada $[0,1]$ adalah $0$, walau titik $0{,}5$ termasuk anggota $\Omega$. Latihan: tentukan peluang dua bilangan acak di $[0,1]$ tepat bernilai sama ($X=Y$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman teorema ukuran nol serta himpunan Cantor disajikan khusus pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi yang diperlukan untuk memahami garis diagonal pada masalah pertemuan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu kejadian mustahil terjadi semata-mata karena peluang geometrisnya nol.</p>

  <p><strong>Catatan:</strong> Dalam eksperimen kontinu, titik mana pun yang benar-benar teramati memiliki peluang teoretis nol.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pemodelan koordinat dan nisbah dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan deskripsi peristiwa sehari-hari menjadi daerah di garis atau bidang lalu menghitung nisbah ukurannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan sumbu koordinat dan batas interval.</li>
    <li>Penulisan syarat pertidaksamaan kejadian.</li>
    <li>Perhitungan nisbah panjang atau luas secara eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemodelan geometris memetakan setiap hasil fisik ke vektor $(x,y)\in\Omega$ sehingga syarat kejadian menjadi sistem pertidaksamaan aljabar (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) definisikan peubah dan satuannya; (2) gambar atau tulis batas $\Omega$; (3) arsir $A$; (4) hitung $\mu(A)/\mu(\Omega)$ dalam pecahan sederhana dan desimal 4 angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: angka acak $X \in [0,8]$ memenuhi $X^2 \le 16$ hanya untuk $X \in [0,4]$, sehingga $P(A)=4/8=0{,}5000$. Latihan: pada persegi $[-2,2]^2$, hitung peluang $x+y \ge 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pertidaksamaan linear dan kuadrat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan dasar sebelum masuk ke soal cerita pertemuan Bab 8 dan bus Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan batas non-negatif fisik seperti waktu $t \ge 0$ ke dalam ruang sampel $\Omega$.</p>

  <p><strong>Catatan:</strong> Satu sketsa sederhana mencegah sebagian besar kesalahan penentuan batas integral.</p>
  </details>

  <details>
  <summary><h3>F. Audit kewajaran ruang sampel dan satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan batas, kesamaan dimensi satuan, dan rentang nilai peluang sebelum menyimpulkan jawaban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan bahwa $A \subseteq \Omega$ secara tegas.</li>
    <li>Verifikasi dimensi satuan pembilang dan penyebut identik.</li>
    <li>Uji nilai batas $0 \le P(A) \le 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nisbah geometris sah hanya bila pembilang dan penyebut memakai satuan dimensi $d$ yang sama dan ukuran $0 \le \mu(A) \le \mu(\Omega)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa: (1) cek $A \subseteq \Omega$; (2) cek satuan cm vs cm$^2$ atau menit vs menit$^2$; (3) cek $P(A) \in [0,1]$; (4) cek komplemen $P(A)+P(A^c)=1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan luas lingkaran $\pi r^2$ dengan keliling persegi $4s$ tidak sah karena satuannya berbeda ($\text{cm}^2$ terhadap $\text{cm}$). Pada persegi bersisi $2r$, nisbah luas yang sah adalah $\pi r^2/(4r^2)=\pi/4 \approx 0{,}7854$. Latihan: periksa nisbah segitiga alas $4$ tinggi $3$ di dalam persegi panjang $5 \times 4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi dimensional dan batas daerah tanpa menurunkan ulang rumus integral.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan ulang pada setiap bab audit akhir termasuk Bab 11 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur batas koordinat dalam meter dengan ukuran target dalam sentimeter.</p>

  <p><strong>Catatan:</strong> Peluang selalu merupakan bilangan tak berdimensi (dimensionless).</p>
  </details>

<p><strong>Catatan:</strong> Asumsi seragam pada peluang geometris bersifat mutlak; tanpa keseragaman ukuran, nisbah luas tidak lagi sama dengan peluang.</p>
</details>

<details>
<summary><h2>Bab 2: Peluang sebagai nisbah luas</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerapkan nisbah luas pada bangun datar baku seperti persegi, persegi panjang, segitiga, dan lingkaran beserta metode komplemen.</p>

  <details>
  <summary><h3>A. Lingkaran dalam persegi dan persegi dalam lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang geometris dari bangun bersinggungan klasik menggunakan nisbah luas eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan jari-jari dan panjang sisi yang saling terkait.</li>
    <li>Perhitungan nisbah $\pi/4$ dan $2/\pi$.</li>
    <li>Interpretasi nilai desimal sebagai proporsi cakupan bidang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk lingkaran berjari-jari $R$ yang menyinggung sisi persegi bersisi $2R$, luas lingkaran $\pi R^2$ dan luas persegi $4R^2$ memberi nisbah $\pi/4$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) nyatakan semua ukuran dalam satu parameter $R$; (2) bagi luas sasaran dengan luas total sehingga $R^2$ saling meniadakan; (3) sederhanakan bentuk eksak $\pi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran dalam persegi memberi $P=\pi/4 \approx 0{,}7854$. Sebaliknya, persegi bersisi $R\sqrt{2}$ di dalam lingkaran berjari-jari $R$ memberi $P=2R^2/(\pi R^2)=2/\pi \approx 0{,}6366$. Latihan: hitung peluang titik di persegi mengenai segitiga sama sisi dalam persegi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas bangun datar Euclidean dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar estimasi konstanta $\pi$ secara simulasi Monte Carlo pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus keliling $2\pi R$ dengan rumus luas $\pi R^2$.</p>

  <p><strong>Catatan:</strong> Parameter skala $R$ selalu saling meniadakan pada nisbah bangun sebangun.</p>
  </details>

  <details>
  <summary><h3>B. Metode komplemen dan pemotongan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang daerah kompleks dengan mengurangkan luas sudut atau celah yang lebih mudah diukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi bagian komplemen yang berbentuk segitiga atau persegi kecil.</li>
    <li>Penerapan rumus $P(A)=1-\text{Luas}(A^c)/\text{Luas}(\Omega)$.</li>
    <li>Cek silang dengan integrasi langsung bila perlu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila daerah $A^c = \Omega \setminus A$ merupakan gabungan hingga bangun datar sederhana saling lepas, maka $P(A) = 1 - \sum \text{Luas}(B_i)/\text{Luas}(\Omega)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis pertidaksamaan komplemen; (2) kenali bentuk segitiga sudut atau pita luar; (3) kurangkan total luas komplemen dari $\text{Luas}(\Omega)$ lalu bagi $\text{Luas}(\Omega)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi satuan $[0,1]^2$, peluang $|x-y| \le 0{,}25$ lebih mudah dihitung dari dua segitiga sudut berukuran alas dan tinggi $0{,}75$: $P = 1 - 2 \times \frac{1}{2}(0{,}75)^2 = 1 - 0{,}5625 = 0{,}4375$. Latihan: hitung $P(|x-y| \le 0{,}4)$ pada $[0,1]^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada daerah poligonal atau potongan melengkung sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik hitung utama pada masalah pertemuan dua orang Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor $2$ untuk kedua segitiga simetris di atas dan di bawah diagonal.</p>

  <p><strong>Catatan:</strong> Pada daerah simetris terhadap garis $y=x$, cukup hitung satu sisi lalu gandakan.</p>
  </details>

  <details>
  <summary><h3>C. Daerah berbentuk kurva dan integrasi luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan integral tentu satu peubah untuk menghitung luas daerah kejadian yang dibatasi kurva parabola atau hiperbola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik potong kurva dengan batas persegi.</li>
    <li>Penyusunan batas integral yang akurat.</li>
    <li>Evaluasi integral eksak dan interpretasi peluang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A = \{(x,y) \in [a,b]\times[c,d] : y \le g(x)\}$, maka luas $A$ diberikan oleh $\int_a^b \max(0, \min(d, g(x)) - c)\,dx$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari absis potong $g(x)=d$ dan $g(x)=c$; (2) pecah integral di titik potong; (3) integralkan fungsi yang sesuai lalu bagi $(b-a)(d-c)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $[0,1]^2$, peluang $xy \le 0{,}5$ adalah $\int_0^{0{,}5} 1\,dx + \int_{0{,}5}^1 \frac{0{,}5}{x}\,dx = 0{,}5 + 0{,}5\ln 2 \approx 0{,}8466$. Latihan: hitung peluang $b^2 \ge 4c$ untuk $(b,c)\in[0,1]^2$ (akar real persamaan $x^2+bx+c=0$, hasil eksak $1/12 \approx 0{,}0833$).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi aljabar dan rasional elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas alat hitung geometris ke kasus akar persamaan kuadrat acak dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan $0{,}5/x$ mulai dari $x=0$ sehingga muncul integral divergen $\ln 0$.</p>

  <p><strong>Catatan:</strong> Selalu potong batas atas kurva pada langit-langit persegi $y=d$.</p>
  </details>

  <details>
  <summary><h3>D. Tabulasi perbandingan luas bangun sasaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan berbagai daerah sasaran di dalam satu ruang sampel persegi agar mudah diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan daerah lingkaran, segitiga, dan pita diagonal.</li>
    <li>Pencatatan rumus eksak, nilai desimal, dan komplemennya.</li>
    <li>Pemeriksaan ketaksamaan monotonik bila satu daerah termuat di dalam daerah lain.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat monotonik menyatakan bila $A \subseteq B \subseteq \Omega$, maka $P(A) \le P(B)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kolom: (1) Nama daerah; (2) Pertidaksamaan; (3) Luas eksak; (4) $P(A)$ desimal 4 angka; (5) $P(A^c)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cakram $R=10$, cincin dalam $r\le 2$ ($0{,}0400$), cincin tengah $2\lt r\le 5$ ($0{,}2100$), dan cincin luar $5\lt r\le 10$ ($0{,}7500$) berjumlah tepat $1{,}0000$. Latihan: lengkapi tabel empat cincin berlebar sama $2{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keteraturan pencatatan dan uji inklusi antar bangun.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kerangka tabel komprehensif pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua luas dari ruang sampel berukuran berbeda tanpa menormalisasi.</p>

  <p><strong>Catatan:</strong> Urutan peluang wajib selalu selaras dengan urutan inklusi himpunan.</p>
  </details>

  <details>
  <summary><h3>E. Validasi batas dan uji titik ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji rumus nisbah luas melalui evaluasi parameter khusus dan pengecekan titik sampel acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji saat parameter ambang bernilai nol dan maksimum.</li>
    <li>Pengujian satu titik di dalam dan satu titik di luar daerah arsir.</li>
    <li>Verifikasi kekekalan jumlah seluruh partisi bidang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi parametrik menguji fungsi peluang $p(t) = \text{Luas}(A_t)/\text{Luas}(\Omega)$ pada $t=0$ dan $t=t_{\max}$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) substitusi $t=0$ harus memberi $0$ atau nilai dasar sah; (2) substitusi $t=t_{\max}$ harus memberi $1$; (3) uji titik sudut ruang sampel terhadap pertidaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $P(|x-y|\le w/T) = 1 - (1-w/T)^2$, saat $w=0$ diperoleh $0$ dan saat $w=T$ diperoleh $1$; saat $w=T/2$ diperoleh $0{,}7500$. Latihan: lakukan uji batas pada $P(xy \le c)$ di $[0,1]^2$ untuk $c=0$ dan $c=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur verifikasi analitik sederhana tanpa simulasi komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan wajib sebelum menginterpretasikan soal cerita Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu hasil desimal tanpa memeriksa nilai ujung parameter.</p>

  <p><strong>Catatan:</strong> Uji batas ekstrem langsung mengungkap kesalahan faktor $1/2$ atau pangkat yang keliru.</p>
  </details>

<p><strong>Catatan:</strong> Gunakan pemotongan daerah atau komplemen ketika bentuk daerah kejadian lebih rumit daripada daerah sisanya.</p>
</details>

<details>
<summary><h2>Bab 3: Peluang pada ruas garis</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas pemilihan satu, dua, atau tiga titik acak pada ruas garis berhingga, termasuk masalah jarak dan patahan tongkat membentuk segitiga.</p>

  <details>
  <summary><h3>A. Jarak antara dua titik acak pada ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bahwa dua titik yang dipilih seragam dan saling bebas di $[0,L]$ terpaut lebih dari jarak $d$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan pasangan titik $(X,Y)$ di dalam persegi $[0,L]^2$.</li>
    <li>Identifikasi dua segitiga sudut yang memenuhi $|X-Y| \gt d$.</li>
    <li>Penurunan rumus $(1 - d/L)^2$ dan nilai harapan jarak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X,Y \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,L)$ dan $0 \le d \le L$, berlaku $P(|X-Y| \gt d) = (1 - d/L)^2$ dengan rata-rata jarak $E[|X-Y|] = L/3$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) gambar garis $y=x+d$ dan $y=x-d$ pada $[0,L]^2$; (2) tiap segitiga memiliki alas dan tinggi $L-d$; (3) jumlah luas $(L-d)^2$ dibagi $L^2$ memberi $(1-d/L)^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruas $[0,10]$ dengan ambang $d=3$, $P(|X-Y|\gt 3) = (1-0{,}3)^2 = 0{,}4900$ dan $E[|X-Y|] = 10/3 \approx 3{,}3333$. Latihan: hitung $P(|X-Y|\le 2)$ pada ruas $[0,8]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua titik i.i.d. seragam; kasus titik non-seragam dibahas pada Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung dengan analisis jarak dua titik pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya $1 - d/L$ karena menganggap satu titik selalu tetap di ujung $0$.</p>

  <p><strong>Catatan:</strong> Varian jarak $|X-Y|$ pada $[0,1]$ adalah $1/18 \approx 0{,}0556$.</p>
  </details>

  <details>
  <summary><h3>B. Masalah klasik patahan tongkat menjadi segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang bahwa tiga potongan dari satu tongkat yang dipatahkan di dua titik acak mampu membentuk segitiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ketaksamaan segitiga bagi ketiga panjang potongan.</li>
    <li>Kasus $x \lt y$ dan simetri kasus $y \lt x$.</li>
    <li>Perhitungan luas daerah segitiga tengah bernilai $1/4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua titik patahan $X,Y \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$ membagi tongkat menjadi tiga ruas; ketiganya membentuk segitiga jika dan hanya jika setiap ruas kurang dari $1/2$, dengan peluang tepat $1/4$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $x \lt y$, syarat segitiga adalah $x \lt 1/2$, $y \gt 1/2$, dan $y - x \lt 1/2$, membentuk segitiga seluas $1/8$. Dengan simetri $y \lt x$, total peluang menjadi $2 \times (1/8) = 1/4 = 0{,}2500$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tongkat sepanjang $100$ cm dipatahkan acak di $X=30$ dan $Y=70$, ruasnya $(30,40,30)$ sehingga memenuhi syarat segitiga; jika di $X=20$ dan $Y=40$, ruasnya $(20,20,60)$ sehingga gagal. Latihan: uji pasangan $(X,Y)=(0{,}15; 0{,}60)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedua patahan dipilih seragam dan independen pada tongkat awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman ketergantungan pada cara memilih titik patahan pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kasus $y \lt x$ sehingga memperoleh jawaban $1/8$ alih-alih $1/4$.</p>

  <p><strong>Catatan:</strong> Varian dua tahap (patahkan sekali lalu patahkan bagian terpanjang) menghasilkan peluang berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Pengecekan batas dan simetri dua cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi hasil pada masalah ruas dengan memecah bidang menjadi dua segitiga simetris terhadap $y=x$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan batas $0 \le x \lt y \le L$ dan $0 \le y \lt x \le L$.</li>
    <li>Uji titik wakil di masing-masing cabang.</li>
    <li>Konfirmasi bahwa gabungan kedua cabang tepat menutup persegi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan pertukaran $(x,y)\mapsto(y,x)$ mempertahankan ukuran luas, sehingga peluang kejadian simetris cukup dihitung dua kali pada salah satu setengah persegi (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan kejadian simetris terhadap $x$ dan $y$; (2) batasi pada $x \lt y$ dengan luas ruang $L^2/2$; (3) hitung luas memenuhi syarat lalu bagi $L^2/2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: syarat segitiga pada setengah persegi $x \lt y$ memberi luas $1/8$ dibagi luas setengah persegi $1/2$, yaitu $1/4 = 0{,}2500$. Latihan: ulangi perhitungan $P(|X-Y|\gt d)$ hanya pada segitiga $x \lt y$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pasangan peubah i.i.d. yang identik secara distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan analisis segitiga dukungan statistik urutan pada Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi luas satu cabang dengan luas persegi penuh $L^2$ tanpa menggandakan hasil.</p>

  <p><strong>Catatan:</strong> Simetri selalu memangkas separuh pekerjaan aljabar.</p>
  </details>

  <details>
  <summary><h3>D. Pencatatan perbandingan variasi aturan patahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan hasil numerik beberapa aturan patahan tongkat dalam satu tabel pembanding ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan patahan simultan bebas vs patahan berurutan.</li>
    <li>Pencatatan syarat ketaksamaan dan luas daerah yang sah.</li>
    <li>Penekanan bahwa perubahan aturan mengubah ruang sampel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap variasi prosedur fisis mendefinisikan ukuran peluang berbeda pada ruang parameter potongan tongkat (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel memuat kolom: (1) Aturan patahan; (2) Ruang sampel; (3) Rumus peluang segitiga; (4) Nilai desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (a) dua titik i.i.d. pada $[0,1]$ memberi $P=1/4=0{,}2500$; (b) patahan pertama acak lalu patahkan bagian terpanjang memberi $P=2\ln 2 - 1 \approx 0{,}3863$. Latihan: bandingkan keduanya bila patahan pertama selalu jatuh tepat di $0{,}2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan hasil aturan kedua sebagai pembanding tanpa menurunkan integral logaritmik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca secara halus menuju Paradoks Bertrand pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kalimat 'patahkan tongkat menjadi tiga' hanya memiliki satu tafsir peluang.</p>

  <p><strong>Catatan:</strong> Kalimat verbal sering kali menyembunyikan asumsi distribusi yang berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Latihan ruas bertingkat dan potongan minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bahwa potongan terpendek dari patahan acak melampaui suatu fraksi panjang tongkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat simultan bagi kedua potongan terhadap ambang batas.</li>
    <li>Visualisasi daerah persegi dalam pada bidang $(x,y)$.</li>
    <li>Verifikasi nilai harapan panjang potongan terpendek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan dua patahan $X,Y$ di $[0,1]$, potongan terpendek melampaui $a$ ($0 \le a \le 1/3$) bila $a \lt x$, $y \lt 1-a$, dan $y - x \gt a$ untuk cabang $x \lt y$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada cabang $x \lt y$, segitiga yang tersisa memiliki panjang sisi alas dan tinggi $(1 - 3a)$, sehingga luas total dua cabang adalah $(1-3a)^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang potongan terpendek melebihi $a=1/6$ adalah $(1 - 3/6)^2 = (0{,}5)^2 = 0{,}2500$. Saat $a=1/3$, peluang turun menjadi $0$. Latihan: hitung peluang potongan terpendek kurang dari $1/10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $0 \le a \le 1/3$ pada satu tongkat satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan statistik urutan minimum pada Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mensubstitusi nilai $a \gt 1/3$ ke rumus $(1-3a)^2$ sehingga menghasilkan peluang positif palsu.</p>

  <p><strong>Catatan:</strong> Rata-rata potongan terpendek dari dua patahan adalah $1/9 \approx 0{,}1111$ (nilai eksak).</p>
  </details>

<p><strong>Catatan:</strong> Masalah patahan tongkat adalah jembatan utama dari peluang satu dimensi menuju nisbah luas dua dimensi.</p>
</details>

<details>
<summary><h2>Bab 4: Paradoks Bertrand</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah Paradoks Bertrand secara geometris dan analitik untuk memperlihatkan bahwa tiga cara memilih tali busur acak menghasilkan tiga peluang berbeda.</p>

  <details>
  <summary><h3>A. Tiga definisi pemilihan tali busur acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara tepat ketiga prosedur standar memilih tali busur acak pada lingkaran dan mengapa ketiganya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode ujung acak pada keliling lingkaran ($1/3$).</li>
    <li>Metode jari-jari acak tegak lurus tali busur ($1/2$).</li>
    <li>Metode titik tengah acak di dalam cakram ($1/4$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan segitiga sama sisi dalam lingkaran berjari-jari $R$ memiliki panjang sisi $s = R\sqrt{3}$. Ketiga definisi tali busur acak menghasilkan peluang $P(L \gt R\sqrt{3})$ berturut-turut $1/3$, $1/2$, dan $1/4$ (Ross, 2019; Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan syarat $L \gt R\sqrt{3}$: (1) sudut busur $\theta \in (2\pi/3, 4\pi/3) \Rightarrow 1/3$; (2) jarak ke pusat $d \lt R/2 \Rightarrow 1/2$; (3) titik tengah di cakram $r \lt R/2 \Rightarrow (R/2)^2/R^2 = 1/4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran $R=2$, panjang sisi segitiga adalah $2\sqrt{3} \approx 3{,}4641$. Jika tali busur berjarak $d=0{,}8 \lt 1$ dari pusat, panjangnya $2\sqrt{4-0{,}64} \approx 3{,}6661 \gt 3{,}4641$. Latihan: tentukan ambang jarak $d$ untuk $R=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri lingkaran satuan dan perbandingan ketiga metode klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun fondasi kritis sebelum menganalisis masalah parameterisasi pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan teori peluang rusak atau salah satu jawaban pasti keliru secara aljabar.</p>

  <p><strong>Catatan:</strong> Ketiga jawaban benar menurut mekanisme eksperimen fisiknya masing-masing.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan metode sudut keliling (1/3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang $1/3$ melalui penetapan satu ujung tali busur lalu memilih ujung kedua secara seragam pada keliling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fiksasi satu titik sudut segitiga sama sisi sebagai ujung pertama.</li>
    <li>Pembagian keliling menjadi tiga busur sama panjang.</li>
    <li>Perhitungan nisbah panjang busur yang memenuhi syarat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena simetri rotasi lingkaran, ujung pertama dapat diletakkan di titik $A$. Tali busur lebih panjang dari sisi segitiga jika ujung kedua jatuh pada sepertiga busur yang berseberangan (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ukur posisi ujung kedua sebagai sudut $\theta \in [0, 2\pi]$ dari titik $A$; (2) syarat panjang memberi $2\pi/3 \lt \theta \lt 4\pi/3$; (3) $P = (2\pi/3)/(2\pi) = 1/3 \approx 0{,}3333$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut $\theta = \pi$ menghasilkan diameter sepanjang $2R$, jelas melebihi $R\sqrt{3}$. Sudut $\theta = \pi/2$ menghasilkan panjang $R\sqrt{2} \approx 1{,}4142R \lt 1{,}7321R$. Latihan: hitung peluang panjang tali busur melebihi $R\sqrt{2}$ dengan metode sudut.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan panjang busur sebagai ukuran keseragaman.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali dengan peluang satu dimensi pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap distribusi titik tengah yang dihasilkan metode ini seragam di seluruh cakram.</p>

  <p><strong>Catatan:</strong> Metode ujung acak justru menumpuk titik tengah lebih padat di dekat keliling lingkaran.</p>
  </details>

  <details>
  <summary><h3>C. Penurunan metode jari-jari tegak lurus (1/2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang $1/2$ dengan memilih jari-jari acak dan titik potong seragam di sepanjang jari-jari tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat bahwa jarak dari pusat menentukan panjang tali busur secara tunggal.</li>
    <li>Batas jarak kritis $d = R/2$ dari rumus Pythagoras.</li>
    <li>Evaluasi nisbah panjang segmen jari-jari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang tali busur pada jarak $d \in [0,R]$ dari pusat lingkaran adalah $L(d) = 2\sqrt{R^2 - d^2}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan pertidaksamaan $2\sqrt{R^2-d^2} \gt R\sqrt{3}$; (2) kuadratkan menjadi $4(R^2-d^2) \gt 3R^2$; (3) selesaikan menjadi $d \lt R/2$; (4) $P = (R/2)/R = 1/2 = 0{,}5000$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $R=6$, tali busur tepat sebanding sisi segitiga saat $d=3$. Setiap posisi $d \in [0,3)$ memenuhi syarat, sehingga peluangnya $3/6=0{,}5000$. Latihan: cari peluang $L \gt R$ menggunakan metode jari-jari.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan jarak $d$ terdistribusi seragam pada $[0,R]$.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan prinsip invariansi translasi (Jaynes) yang disinggung singkat pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio $(R/2)^2/R^2 = 1/4$ padahal yang dipilih seragam adalah jarak satu dimensi $d$, bukan titik bidang.</p>

  <p><strong>Catatan:</strong> Metode inilah yang umumnya dianggap invariansi alami saat melempar batang lurus panjang ke lingkaran.</p>
  </details>

  <details>
  <summary><h3>D. Penurunan metode titik tengah cakram (1/4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang $1/4$ saat titik tengah tali busur dipilih seragam di seluruh luas cakram lingkaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan satu-satu antara titik tengah dan tali busur (kecuali pusat).</li>
    <li>Daerah sasaran berupa cakram konsentris berjari-jari $R/2$.</li>
    <li>Nisbah luas cakram dalam terhadap cakram penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik $(x,y) \ne (0,0)$ di dalam cakram menentukan secara unik satu tali busur yang tegak lurus terhadap vektor posisi $(x,y)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) syarat $L \gt R\sqrt{3}$ ekuivalen dengan $r = \sqrt{x^2+y^2} \lt R/2$; (2) hitung luas cakram dalam $\pi(R/2)^2$; (3) bagi dengan $\pi R^2$ menghasilkan $1/4 = 0{,}2500$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran $R=8$, cakram dalam berjari-jari $4$ memiliki luas $16\pi$ dari total $64\pi$, memberi peluang $16/64 = 0{,}2500$. Latihan: hitung peluang $L \gt R$ bila titik tengah dipilih seragam di cakram.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk keseragaman luas dua dimensi di seluruh interior cakram.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga sudut pandang perbandingan pada tabel Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan jari-jari $1/2$ alih-alih perbandingan luas $(1/2)^2 = 1/4$.</p>

  <p><strong>Catatan:</strong> Pada bidang dua dimensi, peluang sebanding dengan kuadrat perbandingan jari-jari.</p>
  </details>

  <details>
  <summary><h3>E. Latihan perbandingan tiga metode pada ambang baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang peluang untuk ambang panjang tali busur baru $L \gt R\sqrt{2}$ di bawah ketiga metode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan sudut kritis, jarak kritis, dan jari-jari cakram dalam.</li>
    <li>Tabulasi berdampingan ketiga hasil eksak dan desimal.</li>
    <li>Analisis perubahan urutan besarnya peluang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ambang panjang $L \gt cR$ dengan $0 \lt c \lt 2$, ketiga metode memberi peluang yang berbeda secara sistematis (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan: sudut $\theta_{\text{ok}} = 2\arccos(c/2)$ dibagi $\pi$; jarak $d \lt R\sqrt{1 - c^2/4}$; luas cakram $1 - c^2/4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $c=\sqrt{2}$: metode jari-jari memberi $\sqrt{1-0{,}5} = \sqrt{2}/2 \approx 0{,}7071$; metode titik tengah memberi $1-0{,}5 = 0{,}5000$; metode sudut memberi $(2\cdot \pi/4)/\pi = 0{,}5000$. Latihan: uji untuk $c=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan geometri lingkaran datar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa urutan peluang ($1/2 \gt 1/3 \gt 1/4$) tidak selalu sama untuk ambang lain.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil metode sudut dan metode titik tengah selalu berbeda untuk setiap nilai ambang $c$.</p>

  <p><strong>Catatan:</strong> Pada ambang $L \gt R\sqrt{2}$, metode sudut dan metode titik tengah kebetulan sama-sama bernilai $0{,}5000$.</p>
  </details>

  <details>
  <summary><h3>F. Audit asumsi mekanisme eksperimen fisik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi deskripsi eksperimen nyata guna menentukan metode Bertrand mana yang paling sesuai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan cara melempar benda ke definisi ruang sampel.</li>
    <li>Identifikasi apakah yang seragam adalah sudut, jarak, atau luas.</li>
    <li>Penulisan syarat asumsi secara eksplisit pada setiap laporan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemodelan peluang geometris yang sah wajib menyebutkan mekanisme pemilihan acak (sampling mechanism) secara operasional sebelum menghitung (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar audit: (1) objek apa yang dipilih seragam; (2) di ruang mana objek itu hidup; (3) apakah transformasi parameter mengubah kepadatan titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar jarum dari titik tetap di tepi lingkaran meniru metode sudut ($1/3$), sedangkan melempar keping kecil ke sasaran lalu menggambar tali busur lewat pusat keping meniru metode titik tengah ($1/4$). Latihan: klasifikasikan prosedur melempar lidi sejajar dari jauh ke sebuah lingkaran ($1/2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan konseptual tanpa memihak satu dogma filosofis tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori probabilitas abstrak dengan desain eksperimen Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab soal 'tali busur acak' tanpa mencantumkan mekanisme mana yang dipakai.</p>

  <p><strong>Catatan:</strong> Definisi 'acak' selalu membutuhkan spesifikasi distribusi, bukan sekadar niat netral.</p>
  </details>

<p><strong>Catatan:</strong> Paradoks Bertrand bukan kontradiksi logika matematika, melainkan bukti bahwa istilah 'tali busur acak' belum terdefinisi tunggal.</p>
</details>

<details>
<summary><h2>Bab 5: Ketergantungan pada cara memilih</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperluas pelajaran Bertrand ke kasus umum: bagaimana perubahan parameterisasi, transformasi tak linear, dan prinsip invariansi mengubah nilai peluang.</p>

  <details>
  <summary><h3>A. Contoh pembanding persegi acak berdasarkan sisi vs luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan peluang ukuran persegi apabila yang dipilih seragam adalah panjang sisi dibandingkan luas permukaannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan peubah sisi $S \sim U(0,10)$ dan luas $A = S^2$.</li>
    <li>Pembalikan skenario saat $A \sim U(0,100)$.</li>
    <li>Kontras numerik peluang $A \lt 50$ pada kedua cara memilih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S \sim \mathrm{Uniform}(0,10)$, maka $P(S^2 \lt 50) = \sqrt{50}/10 \approx 0{,}7071$. Sebaliknya, jika $A \sim \mathrm{Uniform}(0,100)$, maka $P(A \lt 50) = 0{,}5000$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) nyatakan peubah mana yang diasumsikan seragam; (2) ubah kejadian target ke dalam peubah dasar tersebut; (3) hitung rasio panjang interval.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $S \sim U(0,10)$, median luas persegi terjadi di $S=5$ yaitu $A=25$, bukan $A=50$. Latihan: ulangi perbandingan untuk kubus dengan rusuk $S \sim U(0,10)$ terhadap volume $V \sim U(0,1000)$ pada ambang $V \lt 500$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi monotonik satu peubah sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju transformasi peubah umum pada Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai tengah rentang sisi otomatis memetakan ke nilai tengah rentang luas.</p>

  <p><strong>Catatan:</strong> Fungsi kuadrat memadatkan sebaran di dekat nol dan merenggangkannya di ujung atas.</p>
  </details>

  <details>
  <summary><h3>B. Uji pergeseran distribusi akibat transformasi tak linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa secara sistematis mengapa kebalikan ($1/X$) atau kuadrat ($X^2$) merusak keseragaman awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi panjang bayangan dua selang berlebar sama di bawah fungsi tak linear.</li>
    <li>Pengenalan peran kemiringan turunan dalam meregangkan peluang.</li>
    <li>Deteksi cepat bias arah pergeseran median.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi $Y = g(X)$ melestarikan keseragaman hanya jika $g$ adalah fungsi linear ($g(x)=ax+b$ dengan $a \ne 0$) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) ambil dua selang sama lebar di domain $X$; (2) hitung lebar bayangan masing-masing di domain $Y$; (3) bila berbeda lebar, $Y$ tidak lagi seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $X \in [1,2]$, setengah bawah $[1; 1{,}5]$ di bawah $Y=1/X$ memetakan ke $[0{,}6667; 1]$ (lebar $0{,}3333$), sedangkan setengah atas $[1{,}5; 2]$ memetakan ke $[0{,}5; 0{,}6667]$ (lebar $0{,}1667$). Latihan: uji $Y=\sqrt{X}$ pada $[0,1]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kualitatif dan numerik sederhana tanpa menurunkan rumus Jacobian umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman mengapa metode sudut dan jari-jari Bertrand berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan rata-rata dari kebalikan sama dengan kebalikan dari rata-rata.</p>

  <p><strong>Catatan:</strong> Hanya transformasi linear yang menjaga keseragaman distribusi.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip invariansi sebagai pemilih distribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan gagasan memilih mekanisme acak yang tidak berubah di bawah pergeseran, rotasi, atau penskalaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna fisik invariansi translasi dan rotasi pada lingkaran.</li>
    <li>Mengapa metode jarak jari-jari ($1/2$) bersifat invarian terhadap skala.</li>
    <li>Keterbatasan prinsip invariansi bila simetri fisik tidak tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah distribusi geometris dikatakan invarian terhadap grup transformasi $G$ jika $P(g(A)) = P(A)$ untuk setiap transformasi $g \in G$ yang relevan secara fisik (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap penerapan: (1) identifikasi simetri eksperimen (rotasi, geser, skala); (2) uji apakah calon aturan peluang mempertahankan nilai di bawah simetri tersebut; (3) pilih aturan yang konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sasaran lingkaran digeser atau diperkecil di lantai, peluang jarum lurus yang jatuh acak mengenai bagian dalam tetap bernilai $1/2$ pada metode jarak. Latihan: periksa apakah metode titik tengah tetap invarian bila lingkaran hanya digeser.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan intuitif tanpa teori grup Haar atau geometri integral formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan rekayasa di balik pemilihan metode Bertrand dalam praktik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap masalah probabilitas selalu memiliki satu aturan invariansi tunggal.</p>

  <p><strong>Catatan:</strong> Invariansi adalah panduan pemodelan, bukan pengganti deskripsi eksperimen.</p>
  </details>

  <details>
  <summary><h3>D. Dokumentasi asumsi pemilihan pada tabel komparasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun format catatan yang memisahkan fakta soal dari asumsi parameterisasi yang dipilih analis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan eksplisit peubah bebas yang diberi distribusi seragam.</li>
    <li>Perbandingan sensitivitas hasil terhadap dua alternatif asumsi.</li>
    <li>Transparansi batas keberlakuan kesimpulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kuantitatif yang dapat diaudit harus mencantumkan pasangan $(\Omega, \text{parameterisasi}, P(A))$ secara lengkap (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur baris tabel: Asumsi | Peubah Seragam | Rumus | Nilai $P(A)$ | Catatan Bias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kasus panjang sisi vs luas persegi pada ambang $50$ menghasilkan selisih $0{,}2071$ ($20{,}71$ poin persentase) semata-mata karena perbedaan asumsi parameterisasi. Latihan: susun baris serupa untuk bola (jari-jari vs volume).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar dokumentasi hasil tanpa analisis inferensi statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang dalam penyusunan laporan akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu angka peluang akhir tanpa menyebutkan asumsi keseragamannya.</p>

  <p><strong>Catatan:</strong> Perbedaan asumsi sering menghasilkan selisih jauh lebih besar daripada galat pembulatan.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan ketidaksesuaian parameterisasi di soal cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi petunjuk bahasa di dalam soal cerita yang mengarah pada ruang sampel tak terdefinisi atau ambigu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci pemicu ambiguitas seperti 'pilih sembarang'.</li>
    <li>Langkah memperjelas kalimat soal sebelum memulai perhitungan.</li>
    <li>Contoh perbaikan redaksi soal agar tunggal tafsir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frasa 'dipilih secara acak' tanpa menyebutkan distribusi atau ruang parameterisasi berpotensi menimbulkan paradoks pemodelan (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: (1) apakah peubah acak jelas? (2) apakah batas domain eksplisit? (3) apakah independensi antar peubah dinyatakan? (4) apakah seragam pada panjang, sudut, atau luas?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kalimat 'pilih sudut pandang acak ke jalan' berbeda makna dengan 'pilih posisi mobil acak di jalan'. Latihan: perbaiki kalimat 'pilih titik acak di atas segitiga' agar spesifikasi keseragaman luas menjadi tegas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada literasi pemodelan soal.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan Bab 12 saat mengerjakan soal campuran Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung dengan tebakan pertama tanpa memeriksa ambiguitas redaksi soal.</p>

  <p><strong>Catatan:</strong> Menjelaskan asumsi secara tegas di baris pertama solusi selalu melindungi validitas jawaban.</p>
  </details>

<p><strong>Catatan:</strong> Seragam pada satu peubah tidak pernah menjamin seragam pada fungsi tak linear dari peubah tersebut.</p>
</details>

<details>
<summary><h2>Bab 6: Eksperimen berulang tak berhingga</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas eksperimen acak berulang tanpa batas seperti lemparan koin hingga muncul angka pertama, konvergensi deret geometri, dan paradoks kepingan bertahap.</p>

  <details>
  <summary><h3>A. Lemparan koin hingga sukses pertama dan deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang sukses pada lemparan ke-$k$ maupun pada nomor lemparan ganjil/genap menggunakan deret geometri tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi kejadian berdasarkan nomor lemparan pertama kali sukses.</li>
    <li>Rumus jumlah deret geometri konvergen $a/(1-r)$.</li>
    <li>Konfirmasi bahwa total seluruh peluang tepat sama dengan satu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap percobaan bebas berhasil dengan peluang $p \in (0,1)$, maka peluang sukses pertama terjadi tepat pada percobaan ke-$k$ adalah $P(N=k)=(1-p)^{k-1}p$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah seluruh peluang: $\sum_{k=1}^{\infty} (1-p)^{k-1}p = \frac{p}{1-(1-p)} = 1$. Untuk lemparan ganjil ($k=1,3,5,\dots$): $P(\text{ganjil}) = \frac{p}{1-(1-p)^2} = \frac{1}{2-p}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada koin adil ($p=1/2$), peluang angka pertama muncul di lemparan ganjil adalah $\frac{1/2}{1-1/4} = 2/3 \approx 0{,}6667$, dan di lemparan genap adalah $1/3 \approx 0{,}3333$. Latihan: hitung peluang dadu memunculkan angka $6$ pertama kali pada lemparan genap ($p=1/6$, hasil $5/11$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada percobaan Bernoulli bebas identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sebaran geometrik diskret (Buku 09) dengan aditivitas tak hingga.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koin adil membuat peluang pemain pertama dan kedua menang sama-sama $1/2$.</p>

  <p><strong>Catatan:</strong> Pemain pertama selalu memiliki keunggulan awal dalam permainan bergantian.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan syarat konvergensi deret peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rasio $|r| \lt 1$ dan kekekalan total peluang sebelum menarik kesimpulan dari eksperimen berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rasio absolut kurang dari satu untuk menjamin deret konvergen.</li>
    <li>Pengecekan bahwa peluang tidak pernah gagal selamanya bernilai nol.</li>
    <li>Evaluasi jumlah parsial untuk melihat kecepatan konvergensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deret $\sum_{k=0}^{\infty} ar^k$ konvergen ke $a/(1-r)$ hanya bila $|r| \lt 1$. Pada eksperimen Bernoulli dengan $p \gt 0$, peluang gagal tak berhingga kali adalah $\lim_{n\to\infty}(1-p)^n = 0$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) pastikan $0 \lt p \le 1$; (2) hitung rasio $r = (1-p)^m$ untuk langkah lompatan $m$; (3) cek jumlah seluruh suku partisi sama dengan $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=0{,}2$, peluang gagal selama $10$ lemparan pertama adalah $(0{,}8)^{10} \approx 0{,}1074$, selama $20$ lemparan adalah $0{,}0115$, dan limitnya $0$. Latihan: tentukan $n$ terkecil agar peluang gagal $n$ kali berturut-turut di bawah $0{,}01$ untuk $p=0{,}3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rantai Markov atau proses pembaruan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi awal untuk fenomena ekor probabilitas pada Buku 18–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $a/(1-r)$ pada kasus $p=0$ di mana rasio $r=1$.</p>

  <p><strong>Catatan:</strong> Bila peluang sukses nol, percobaan akan gagal selamanya dengan peluang satu.</p>
  </details>

  <details>
  <summary><h3>C. Permainan dua atau tiga pemain bergiliran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan peluang menang setiap pemain dalam permainan bergantian tak hingga dengan metode persamaan rekursif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan putaran ulang identik menggunakan sifat tanpa memori.</li>
    <li>Penyusunan persamaan linear sederhana bagi peluang menang.</li>
    <li>Verifikasi jumlah peluang menang seluruh pemain tepat satu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam permainan bergiliran siklik dengan peluang sukses $p$ per giliran, jika tidak ada yang menang pada satu putaran penuh, permainan kembali ke kondisi awal secara identik (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua pemain A dan B: $P(A) = p + (1-p)^2 P(A) \Rightarrow P(A) = 1/(2-p)$ dan $P(B) = (1-p)/(2-p)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pemain melempar dadu bergantian mencari angka $6$ ($p=1/6$). Peluang pemain A menang adalah $6/11 \approx 0{,}5455$ dan B menang $5/11 \approx 0{,}4545$. Latihan: hitung peluang menang masing-masing untuk tiga pemain dengan koin adil ($4/7$, $2/7$, $1/7$).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada giliran siklik stasioner dengan parameter konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencontohkan cara elegan menghindari penjumlahan deret panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa peluang giliran kembali ke pemain pertama adalah $(1-p)^2$, bukan $(1-p)$.</p>

  <p><strong>Catatan:</strong> Metode persamaan diri (first-step analysis) sangat efisien untuk eksperimen berulang.</p>
  </details>

  <details>
  <summary><h3>D. Tabulasi peluang parsial dan sisa ekor tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel kumulatif jumlah parsial eksperimen berulang agar kecepatan pendekatan limit terbaca jelas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan peluang tiap percobaan $k$ dan jumlah kumulatifnya.</li>
    <li>Perhitungan sisa peluang ekor $P(N \gt n) = (1-p)^n$.</li>
    <li>Penentuan titik potong saat cakupan melampaui $95\%$ atau $99\%$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa ekor setelah $n$ percobaan adalah $1 - \sum_{k=1}^n p(1-p)^{k-1} = (1-p)^n$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom: $k$ | $P(N=k)$ | Kumulatif $P(N\le k)$ | Sisa $P(N\gt k)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koin adil ($p=1/2$) memberi sisa $0{,}5000$ ($n=1$), $0{,}2500$ ($n=2$), $0{,}1250$ ($n=3$), dan $0{,}0010$ ($n=10$). Latihan: susun tabel serupa untuk $n=1$ sampai $5$ dengan $p=1/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabulasi manual untuk nilai $n$ kecil hingga menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung simulasi berulang dengan pemotongan iterasi pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hanya $5$ suku pertama lalu memperlakukannya sebagai nilai eksak deret tak hingga.</p>

  <p><strong>Catatan:</strong> Selalu tampilkan sisa ekor agar pembaca tahu seberapa akurat pemotongan deret.</p>
  </details>

  <details>
  <summary><h3>E. Representasi luas persegi bertingkat untuk deret tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan eksperimen berulang tak hingga kembali ke gambaran geometris pemotongan luas persegi satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian persegi satuan secara berulang dengan rasio konstan.</li>
    <li>Padanan visual antara luas potongan dan peluang percobaan ke-$k$.</li>
    <li>Bukti geometris sederhana bahwa jumlah seluruh potongan memenuhi persegi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membagi persegi satuan menjadi separuh, seperempat, seperdelapan, dan seterusnya memvisualisasikan identitas $\sum_{k=1}^{\infty} 2^{-k} = 1$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bagi luas tersisa menjadi proporsi $p$ (berhenti) dan $1-p$ (lanjut); (2) ulangi pada sisa luas; (3) total seluruh potongan $p$ mengisi tepat $1$ satuan luas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: potongan $1/2 + 1/4 + 1/8 + 1/16 = 15/16 = 0{,}9375$, menyisakan persegi kecil $1/16 = 0{,}0625$. Latihan: sketsakan partisi serupa untuk $p=1/3$ pada tiga langkah pertama ($1/3, 2/9, 4/27$).</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi konseptual dan visual dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan tema peluang geometris dan eksperimen tak hingga dalam judul buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sisa tak terbagi setelah langkah berhingga bernilai nol.</p>

  <p><strong>Catatan:</strong> Nilai limit sisa menuju nol baru tercapai saat jumlah langkah menuju tak hingga.</p>
  </details>

<p><strong>Catatan:</strong> Aditivitas terhitung Kolmogorov memungkinkan kita menjumlahkan peluang dari barisan kejadian saling lepas yang tak berhingga banyaknya.</p>
</details>

<details>
<summary><h2>Bab 7: Peluang menunggu dalam selang</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerapkan peluang geometris satu dimensi pada masalah waktu tunggu penumpang terhadap jadwal transportasi yang teratur maupun bertahap.</p>

  <details>
  <summary><h3>A. Model waktu tunggu dengan selang jadwal tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan peluang menunggu lebih lama atau kurang dari ambang tertentu untuk jadwal keberangkatan berjarak tetap $H$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan waktu kedatangan acak seragam di antara dua keberangkatan.</li>
    <li>Fungsi waktu tunggu $W = H - T$.</li>
    <li>Perhitungan peluang menunggu dan rata-rata waktu tunggu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kendaraan berangkat tiap $H$ menit dan penumpang tiba seragam pada $[0,H]$, maka waktu tunggu $W \sim \mathrm{Uniform}(0,H)$ dengan $E[W] = H/2$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus dasar untuk $0 \le a \le H$: $P(W \le a) = a/H$ dan $P(W \gt a) = (H-a)/H$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bus berangkat tiap $H=15$ menit. Peluang menunggu lebih dari $10$ menit adalah $5/15 = 1/3 \approx 0{,}3333$; peluang menunggu maksimal $3$ menit adalah $3/15 = 0{,}2000$; rata-rata tunggu $7{,}5$ menit. Latihan: hitung untuk jadwal kereta tiap $12$ menit dengan ambang $4$ menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi jadwal tepat waktu dan kedatangan penumpang seragam tanpa melihat jadwal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi soal cerita waktu tunggu bus Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu tunggu rata-rata kurang dari setengah jarak keberangkatan.</p>

  <p><strong>Catatan:</strong> Jadwal teratur $H=15$ memberi waktu tunggu rata-rata $7{,}5$ menit, bukan $5$ menit.</p>
  </details>

  <details>
  <summary><h3>B. Audit batas kedatangan tepat dan dua keberangkatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi model ketika penumpang tiba tepat saat kendaraan berangkat atau di antara dua jalur berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan pengaruh titik batas $T=0$ dan $T=H$ pada peluang kontinu.</li>
    <li>Analisis jadwal gabungan dua rute berbeda dalam satu siklus.</li>
    <li>Uji normalisasi jumlah peluang tiap subselang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua rute terpisah berangkat pada selang tidak merata (misal menit ke-0 dan menit ke-5 dalam siklus 15 menit), maka waktu tunggu mengikuti gabungan segitiga luas pada $[0,5]$ dan $[5,15]$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bagi siklus menjadi subselang antar keberangkatan; (2) pada tiap subselang panjang $d_i$, tunggu maksimal $d_i$; (3) bobot masing-masing subselang adalah $d_i / H$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada siklus $15$ menit dengan keberangkatan di menit $0$ dan $5$, subselang $[0,5]$ (bobot $1/3$, rata-rata $2{,}5$) dan $[5,15]$ (bobot $2/3$, rata-rata $5$) memberi $E[W] = \frac{1}{3}(2{,}5) + \frac{2}{3}(5) = 25/6 \approx 4{,}1667$ menit. Latihan: bandingkan dengan jadwal merata tiap $7{,}5$ menit ($E[W]=3{,}75$ menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas jadwal periodik deterministik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa jadwal tidak merata selalu memperpanjang waktu tunggu rata-rata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dari $(2{,}5 + 5)/2 = 3{,}75$ tanpa membobot berdasarkan panjang subselang.</p>

  <p><strong>Catatan:</strong> Ini dikenal sebagai cikal bakal paradoks inspeksi (inspection paradox).</p>
  </details>

  <details>
  <summary><h3>C. Dampak ketidakteraturan jadwal terhadap rata-rata tunggu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara geometris menggunakan luas segitiga mengapa jarak keberangkatan timpang selalu merugikan penumpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Visualisasi grafik waktu tunggu berbentuk gigi gergaji.</li>
    <li>Perhitungan luas total di bawah grafik untuk mencari $E[W]$.</li>
    <li>Perbandingan rasio rata-rata tunggu terhadap jadwal merata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata waktu tunggu pada siklus $H = \sum d_i$ adalah $E[W] = \frac{\sum d_i^2}{2H}$, yang selalu lebih besar atau sama dengan $H/(2n)$ berdasarkan ketaksamaan Cauchy-Schwarz (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Luas satu gigi gergaji berlebar $d_i$ dan tinggi $d_i$ adalah $\frac{1}{2} d_i^2$. Bagi jumlah luas seluruh gigi dengan total siklus $H$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua bus dalam $60$ menit bila merata $(30,30)$ memberi $E[W]=(900+900)/120 = 15$ menit; bila timpang $(10,50)$ memberi $E[W]=(100+2500)/120 = 21{,}6667$ menit. Latihan: hitung untuk pasangan $(20,40)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi deterministik berbasis luas poligon segitiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri luas langsung ke ketaksamaan Cauchy-Schwarz pada Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Beranggapan selama total jumlah bus per jam tetap sama, rata-rata tunggu tidak berubah.</p>

  <p><strong>Catatan:</strong> Ketimpangan jarak memperbesar probabilitas penumpang tiba di celah yang panjang.</p>
  </details>

  <details>
  <summary><h3>D. Pencatatan skenario tunggu untuk dua ambang berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan komparatif peluang menunggu singkat, sedang, dan lama pada berbagai jadwal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian kategori waktu tunggu berdasarkan ambang batas operasional.</li>
    <li>Cek jumlah peluang seluruh kategori tepat bernilai satu.</li>
    <li>Interpretasi praktis bagi penjadwalan layanan publik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk distribusi waktu tunggu seragam di $[0,H]$, partisi $[0,a]$, $(a,b]$, dan $(b,H]$ selalu memenuhi $\frac{a}{H} + \frac{b-a}{H} + \frac{H-b}{H} = 1$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat: Skenario | $H$ | $P(W\le 3)$ | $P(3\lt W\le 10)$ | $P(W\gt 10)$ | $E[W]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $H=15$, ketiga kategori berturut-turut bernilai $0{,}2000$, $0{,}4667$, dan $0{,}3333$ (jumlah $1{,}0000$). Latihan: susun baris serupa untuk $H=20$.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi numerik sederhana berbasis interval waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan sebagai templat analisis sebelum mengerjakan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis tanda batas selang sehingga nilai $P(W\gt 10)$ tertukar dengan $P(W\le 10)$.</p>

  <p><strong>Catatan:</strong> Panjang selang lebih pendek selalu menghasilkan peluang lebih kecil pada model seragam.</p>
  </details>

  <details>
  <summary><h3>E. Latihan selang jendela transfer antarmoda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang seorang penumpang berhasil mengejar jadwal lanjutan dengan waktu transit minimum tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan dua jadwal dalam satu persegi waktu dua dimensi.</li>
    <li>Penentuan batas selisih kedatangan dan keberangkatan.</li>
    <li>Evaluasi luas daerah keberhasilan transfer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika waktu tiba kereta pertama $T_1$ dan kereta kedua $T_2$ bebas pada $[0,H]$, transfer dengan durasi minimum $c$ berhasil bila $T_2 - T_1 \ge c$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di persegi $[0,H]^2$, segitiga keberhasilan memiliki alas dan tinggi $(H-c)$, sehingga $P(\text{berhasil}) = \frac{(H-c)^2}{2H^2}$ (bila tidak memutar ke siklus berikutnya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $H=30$ menit dan transit minimal $c=6$ menit (dalam satu siklus), $P = (24)^2/(2\cdot 900) = 576/1800 = 0{,}3200$. Latihan: hitung untuk $H=20$ dan $c=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model sederhana satu siklus tanpa menunggu siklus berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke geometri segitiga pada masalah pertemuan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor pembagi $2$ karena kejadian $T_2 \ge T_1+c$ hanya berada di satu sisi diagonal.</p>

  <p><strong>Catatan:</strong> Berbeda dari masalah pertemuan simetris, di sini urutan waktu bersifat satu arah.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi ruang sampel waktu dan satuan konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh satuan waktu dalam menit atau jam telah seragam sebelum menghitung luas daerah tunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi satuan jam dan detik ke satu satuan baku.</li>
    <li>Pemeriksaan domain $0 \le t \le H$ pada kedua sumbu.</li>
    <li>Cek silang peluang terhadap batas fisik 0 dan 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan konversi satuan waktu sering menimbulkan rasio luas yang keluar dari rentang $[0,1]$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji wajib: konversi semua angka ke menit; cek syarat batas $0 \le c \le H$; pastikan $P(A) \in [0,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H=1$ jam harus ditulis $60$ menit bila ambang transfer $c=15$ menit; memakai $H=1$ dan $c=15$ langsung gagal. Latihan: konversi dan hitung ulang $H=0{,}5$ jam dengan ambang tunggu $450$ detik ($7{,}5$ menit, $P(W\le 7{,}5)=0{,}2500$).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit pra-perhitungan pada semua soal berbasis waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan pada Bab 8, Bab 15, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka dalam detik langsung terhadap panjang siklus dalam menit.</p>

  <p><strong>Catatan:</strong> Menyeragamkan satuan di baris pertama selalu menghemat waktu koreksi.</p>
  </details>

<p><strong>Catatan:</strong> Pada jadwal berkala konstan tanpa gangguan, waktu tunggu kedatangan acak selalu terdistribusi seragam di $[0,H]$.</p>
</details>

<details>
<summary><h2>Bab 8: Pertemuan dua orang acak</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengupas masalah klasik dua orang yang tiba secara acak dalam jendela waktu $T$ dan saling menunggu paling lama $w$ menit.</p>

  <details>
  <summary><h3>A. Model persegi dan pita pertemuan simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang bertemu bagi dua orang yang tiba bebas seragam dalam $[0,T]$ dan saling menunggu selama $w$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan waktu kedatangan $(X,Y)$ di dalam persegi $[0,T]^2$.</li>
    <li>Penulisan syarat pertemuan $|X-Y| \le w$.</li>
    <li>Perhitungan luas pita diagonal lewat komplemen dua segitiga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $X,Y \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,T)$ dan waktu tunggu $0 \le w \le T$, dua orang bertemu jika $|X-Y| \le w$, dengan peluang $P(\text{bertemu}) = 1 - (1 - w/T)^2$ (Grinstead &amp; Snell, 2012; Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komplemen tidak bertemu terdiri dari dua segitiga sudut $(X - Y \gt w$ dan $Y - X \gt w)$, masing-masing seluas $\frac{1}{2}(T-w)^2$. Total luas tidak bertemu $(T-w)^2$, sehingga $P = 1 - (T-w)^2/T^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam $T=60$ menit dan waktu tunggu $w=15$ menit, $P = 1 - (45/60)^2 = 1 - 9/16 = 7/16 = 0{,}4375$. Latihan: hitung untuk $w=10$ ($11/36 \approx 0{,}3056$) dan $w=20$ ($5/9 \approx 0{,}5556$).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedatangan saling bebas, seragam, dan batas waktu tunggu simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas dengan perbandingan cepat dan estimasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab $15/60 = 0{,}2500$ karena menganggap satu orang selalu datang di menit ke-0.</p>

  <p><strong>Catatan:</strong> Pada $w = 30$ menit ($T/2$), peluang bertemu sudah mencapai $3/4 = 0{,}7500$, bukan $0{,}5000$.</p>
  </details>

  <details>
  <summary><h3>B. Uji batas ekstrem dan cek silang nilai tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rumus pertemuan pada nilai $w=0$, $w=T/2$, dan $w=T$ serta menguji titik sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan $w=0$ menghasilkan peluang nol (garis diagonal berukuran nol).</li>
    <li>Pemeriksaan $w=T$ menghasilkan peluang satu.</li>
    <li>Cek silang dengan metode langsung dua trapesium.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis diagonal $y=x$ pada $[0,T]^2$ memiliki luas nol sehingga peluang dua orang tiba persis bersamaan ($w=0$) bernilai nol (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji substitusi: masukkan $w/T \in \{0; 0{,}5; 1\}$ ke $1 - (1-w/T)^2$, lalu cek urutan naik monotonik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $w/T = 0{,}5$, fungsi memberi $0{,}7500$. Uji dua titik: $(10,35)$ memenuhi $|10-35|=25\le 30$ (bertemu), sedangkan $(10,50)$ memberi $|10-50|=40\gt 30$ (gagal). Latihan: uji dengan batas $w=25$ pada $T=60$.</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi aljabar fungsi kuadrat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep himpunan berukuran nol dari Bab 1 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluang bertemu meningkat secara linear ketika waktu tunggu dilipatgandakan.</p>

  <p><strong>Catatan:</strong> Kenaikan waktu tunggu dari $0$ ke $30$ memberi $+0{,}7500$, sedangkan dari $30$ ke $60$ hanya memberi $+0{,}2500$.</p>
  </details>

  <details>
  <summary><h3>C. Kasus waktu tunggu tidak simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bertemu ketika orang pertama menunggu $w_1$ menit sedangkan orang kedua menunggu $w_2$ menit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan syarat untuk kondisi $X \le Y$ dan $Y \le X$.</li>
    <li>Perhitungan dua segitiga tidak bertemu dengan ukuran berbeda.</li>
    <li>Penurunan rumus gabungan eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A$ tiba di $X$ dan menunggu $w_1$, sedangkan $B$ tiba di $Y$ dan menunggu $w_2$ ($0 \le w_1, w_2 \le T$), maka mereka bertemu bila $X - w_2 \le Y \le X + w_1$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Total luas tidak bertemu: $\frac{1}{2}(T-w_1)^2 + \frac{1}{2}(T-w_2)^2$. Maka $P(\text{bertemu}) = 1 - \frac{(1-w_1/T)^2 + (1-w_2/T)^2}{2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $T=60$, $w_1=10$, dan $w_2=20$: $P = 1 - \frac{(5/6)^2 + (4/6)^2}{2} = 1 - \frac{41}{72} = 31/72 \approx 0{,}4306$. Latihan: bandingkan dengan kasus simetris $(15,15)$ ($0{,}4375$).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedua waktu tunggu tidak melebihi panjang jendela $T$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa dua jadwal menunggu yang timpang sedikit menurunkan peluang bertemu dibandingkan jadwal seimbang dengan jumlah menit sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rata-rata $(10+20)/2=15$ langsung memberi hasil identik $0{,}4375$.</p>

  <p><strong>Catatan:</strong> Fungsi kuadrat yang cembung menyebabkan $(w_1,w_2)$ timpang selalu sedikit lebih buruk daripada $(w,w)$ seimbang.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan waktu tunggu minimum untuk target peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik rumus pertemuan untuk mencari durasi tunggu $w$ minimum agar peluang bertemu mencapai target $p$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi suku $(1 - w/T)^2 = 1 - p$.</li>
    <li>Pengambilan akar kuadrat positif yang sah secara fisik.</li>
    <li>Pembulatan ke atas agar target tercapai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mencapai peluang bertemu minimal $p \in [0,1]$ dalam jendela $T$, waktu tunggu simetris wajib memenuhi $w \ge T(1 - \sqrt{1-p})$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $1-p$; (2) tarik akar kuadrat; (3) kurangkan dari $1$; (4) kalikan $T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: agar peluang bertemu mencapai $p=0{,}50$ dalam $T=60$ menit, diperlukan $w = 60(1-\sqrt{0{,}5}) \approx 17{,}57$ menit. Untuk target $p=0{,}75$, cukup $w=30$ menit. Latihan: hitung $w$ untuk target $p=0{,}64$ pada $T=60$.</p>

  <h4>Batas Cakupan</h4>
  <p>Inversi aljabar untuk kasus simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan perancangan aturan janji temu yang realistis pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil akar negatif sehingga menghasilkan $w \gt T$ yang tidak bermakna.</p>

  <p><strong>Catatan:</strong> Target peluang $50\%$ membutuhkan sekitar $29{,}3\%$ dari total jendela waktu.</p>
  </details>

  <details>
  <summary><h3>E. Audit ruang sampel pertemuan tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa cara memperluas masalah pertemuan untuk tiga orang dengan menyusun batas daerah ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi pertidaksamaan pasangan $(X,Y)$, $(Y,Z)$, dan $(X,Z)$.</li>
    <li>Kesetaraan syarat bertemu dengan rentang sampel $\max - \min \le w$.</li>
    <li>Tinjauan batas bahwa peluang tiga orang lebih kecil daripada dua orang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga orang yang tiba seragam di $[0,T]$ bertemu semua sekaligus bila $\max(X,Y,Z) - \min(X,Y,Z) \le w$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan kualitatif: peluang tiga orang bertemu pasti memenuhi $0 \le P_3 \le P_2 \le 1$ pada nilai $w/T$ yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus umum untuk $n$ orang adalah $P_n = n(w/T)^{n-1} - (n-1)(w/T)^n$. Untuk $n=3$ dan $w/T=0{,}25$, $P_3 = 3(0{,}0625) - 2(0{,}015625) = 0{,}1563$ (lebih kecil dari $P_2 = 0{,}4375$). Latihan: uji $n=3, w/T=0{,}5$ ($0{,}5000$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ringkas perluasan dimensi tinggi tanpa menurunkan integral tiga lipat penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan rentang sampel pada Buku 14 dan ruang 3D Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan peluang dua pasangan $(0{,}4375)^2$ seakan keduanya saling bebas.</p>

  <p><strong>Catatan:</strong> Kejadian bertemu antar pasangan memiliki ketergantungan kuat karena berbagi peubah waktu.</p>
  </details>

<p><strong>Catatan:</strong> Formula $1 - (1 - w/T)^2$ adalah salah satu hasil peluang geometris paling populer dan serbaguna.</p>
</details>

<details>
<summary><h2>Bab 9: Peluang pada daerah berbentuk khusus</h2></summary>

<p><em>Konteks bab:</em> Bab ini melatih perhitungan peluang pada daerah non-persegi standar seperti segitiga sama sisi, cincin konsentris, sektor lingkaran, dan irisan kurva.</p>

  <details>
  <summary><h3>A. Sektor lingkaran dan tembereng sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang titik acak mengenai juring atau tembereng di dalam cakram menggunakan sudut pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus luas juring $(\theta / 2\pi)\pi R^2$.</li>
    <li>Pengurangan segitiga sama kaki untuk memperoleh luas tembereng.</li>
    <li>Pemeriksaan bahwa nisbah sudut sama dengan nisbah luas juring.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada cakram berjari-jari $R$, juring bersudut pusat $\theta \in [0,2\pi]$ memiliki peluang $\theta/(2\pi)$, sedangkan temberengnya memiliki luas $\frac{1}{2}R^2(\theta - \sin\theta)$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan $\theta$ dalam radian; (2) bagi luas juring atau tembereng dengan $\pi R^2$; (3) sederhanakan faktor $R^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tembereng bersudut $\theta = \pi/2$ (seperempat lingkaran dikurangi segitiga siku-siku) memberi peluang $\frac{(\pi/2 - 1)}{2\pi} = \frac{1}{4} - \frac{1}{2\pi} \approx 0{,}0908$. Latihan: hitung untuk $\theta = \pi$ (setengah lingkaran, $0{,}5000$).</p>

  <h4>Batas Cakupan</h4>
  <p>Bangun lingkaran datar dengan sudut pusat dalam radian.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali dengan metode sudut dan tali busur Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai sudut dalam derajat ke rumus $\theta - \sin\theta$.</p>

  <p><strong>Catatan:</strong> Selalu konversi sudut ke radian sebelum mengurangkan $\sin\theta$.</p>
  </details>

  <details>
  <summary><h3>B. Cincin konsentris dan zona skor sasaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan peluang setiap zona pada sasaran cincin konsentris serta membandingkan kepadatan luas antar pita.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan luas pita $\pi(r_2^2 - r_1^2)$.</li>
    <li>Penjelasan mengapa pita luar jauh lebih luas daripada lingkaran tengah.</li>
    <li>Pengecekan jumlah seluruh zona tepat satu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada cakram $R$, peluang jatuh pada cincin $r_1 \le r \le r_2$ adalah $(r_2^2 - r_1^2)/R^2$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kuadratkan semua batas jari-jari; (2) ambil selisih berurutan; (3) bagi masing-masing dengan $R^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan dart berjari-jari $R=10$ dibagi dua pita sama lebar $5$ cm. Lingkaran tengah $[0,5]$ berpeluang $25/100=0{,}2500$, sedangkan pita luar $[5,10]$ berpeluang $75/100=0{,}7500$ (tiga kali lipat lebih besar). Latihan: hitung untuk tiga pita sama lebar pada $R=9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi distribusi seragam luas di seluruh papan sasaran.</p>

  <h4>Keterkaitan</h4>
  <p>Berpadanan langsung dengan konsep kulit bola 3D pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita luar berlebar sama dengan lingkaran tengah memiliki peluang sama besar.</p>

  <p><strong>Catatan:</strong> Luas pita tumbuh secara linear terhadap jari-jari tengahnya.</p>
  </details>

  <details>
  <summary><h3>C. Segitiga dalam persegi dan daerah trapesium</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang daerah poligonal yang terbentuk dari garis diagonal atau irisan garis miring.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan koordinat titik sudut daerah hasil irisan.</li>
    <li>Penggunaan rumus luas trapesium atau rumus tali sepatu (shoelace).</li>
    <li>Cek silang dengan mengurangkan segitiga luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap poligon berbatas garis lurus memiliki luas eksak yang dapat dipecah menjadi gabungan segitiga dan trapesium saling lepas (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari seluruh titik potong garis dengan tepi $\Omega$; (2) hitung luas masing-masing potongan poligon; (3) jumlahkan lalu bagi $\text{Luas}(\Omega)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $[0,1]^2$, garis $y = 2x$ membagi persegi menjadi segitiga kiri ($x \in [0; 0{,}5]$) dan trapesium kanan. Daerah $y \ge 2x$ memiliki luas $\frac{1}{2}(0{,}5)(1) = 0{,}2500$. Latihan: hitung peluang $x + 2y \le 1$ pada $[0,1]^2$ ($0{,}2500$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas batas linear sepotong-sepotong.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kecepatan perhitungan daerah pada latihan bidang Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik potong garis $y=2x$ dengan batas atas $y=1$ berada di $x=1$ alih-alih $x=0{,}5$.</p>

  <p><strong>Catatan:</strong> Periksa setiap titik potong dengan mensubstitusikan balik ke kedua persamaan garis.</p>
  </details>

  <details>
  <summary><h3>D. Irisan dua cakram atau bangun simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur perhitungan peluang pada daerah irisan dua bangun lingkaran sama besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan irisan menjadi dua tembereng identik.</li>
    <li>Pemanfaatan simetri sumbu penghubung dua pusat.</li>
    <li>Pemeriksaan batas saat jarak kedua pusat bernilai nol atau $2R$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan dua cakram berjari-jari $R$ yang pusatnya berjarak $d \in [0,2R]$ terdiri dari dua tembereng identik bersudut $\theta = 2\arccos(d/(2R))$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Luas irisan: $L_{\text{iris}} = 2R^2\arccos\!\left(\frac{d}{2R}\right) - \frac{d}{2}\sqrt{4R^2 - d^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika $d=R$ (pusat satu lingkaran berada di keliling lingkaran lain), $\theta = 2\pi/3$, sehingga luas irisan adalah $R^2(2\pi/3 - \sqrt{3}/2) \approx 1{,}2284 R^2$. Nisbah terhadap satu cakram $\pi R^2$ adalah $0{,}3910$. Latihan: cek rumus saat $d=0$ ($\pi R^2$) dan $d=2R$ ($0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus dua cakram berjari-jari sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan tumpang tindih jangkauan sensor pada pemodelan rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor $2$ untuk kedua tembereng yang membentuk lensa irisan.</p>

  <p><strong>Catatan:</strong> Uji batas $d=0$ selalu memastikan apakah faktor pengali $2$ sudah terpasang benar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan daerah parabola dan fungsi non-linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang titik di dalam persegi berada di antara dua kurva polinomial sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan kurva atas dan kurva bawah pada selang integral.</li>
    <li>Evaluasi integral tentu dari selisih kedua kurva.</li>
    <li>Pencocokan hasil terhadap batas kasar persegi luar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang titik di antara dua kurva $g_1(x) \le y \le g_2(x)$ pada $[0,1]^2$ adalah $\int_0^1 (g_2(x)-g_1(x))\,dx$ asalkan $0 \le g_1(x) \le g_2(x) \le 1$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan tidak ada titik potong silang di interior selang; (2) integralkan kurva atas dikurangi kurva bawah; (3) periksa $0 \le P \le 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di antara $y=x^2$ dan $y=\sqrt{x}$ pada $[0,1]^2$ memiliki peluang $\int_0^1 (\sqrt{x}-x^2)\,dx = \frac{2}{3} - \frac{1}{3} = 1/3 \approx 0{,}3333$. Latihan: hitung luas antara $y=x^3$ dan $y=x$ pada $[0,1]^2$ ($0{,}2500$).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pasangan fungsi pangkat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan keterampilan integrasi daerah sebelum Bab 10 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan kurva atas dan kurva bawah sehingga menghasilkan peluang negatif.</p>

  <p><strong>Catatan:</strong> Uji satu titik tengah seperti $x=0{,}5$ langsung menentukan kurva mana yang lebih tinggi.</p>
  </details>

<p><strong>Catatan:</strong> Pola utama pada daerah khusus adalah mencari substitusi geometris atau koordinat yang membuat perhitungan luas paling ringkas.</p>
</details>

<details>
<summary><h2>Bab 10: Himpunan berukuran nol</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperdalam sifat himpunan berpeluang nol pada ruang kontinu: titik tunggal, garis dalam bidang, bilangan rasional terhitung, dan contoh himpunan Cantor.</p>

  <details>
  <summary><h3>A. Bilangan rasional di selang satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa himpunan bilangan rasional yang rapat (dense) di $[0,1]$ tetap memiliki ukuran panjang nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat terhitungnya himpunan bilangan rasional $\mathbb{Q} \cap [0,1]$.</li>
    <li>Teknik penutup selang kecil berlebar $\epsilon / 2^k$.</li>
    <li>Kesimpulan bahwa peluang memilih bilangan irasional tepat satu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\mathbb{Q} \cap [0,1]$ dapat didaftar sebagai $\{q_1, q_2, \dots\}$, tiap titik $q_k$ dapat ditutup selang berlebar $\epsilon/2^k$ sehingga total panjang penutup kurang dari $\epsilon$ untuk setiap $\epsilon \gt 0$, akibatnya $\mu(\mathbb{Q}\cap[0,1])=0$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) urutkan $q_k$; (2) tutup $q_k$ dengan $(q_k - \epsilon/2^{k+1}, q_k + \epsilon/2^{k+1})$; (3) jumlah panjang $\sum \epsilon/2^k = \epsilon \to 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang satu titik seragam di $[0,1]$ berupa bilangan rasional adalah $0$, sehingga peluang berupa bilangan irasional adalah $1$. Latihan: jelaskan mengapa himpunan semua bilangan aljabar di $[0,1]$ juga berukuran nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan intuitif penutup deret geometri tanpa teori ukuran $\sigma$-aljabar formal.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep peluang titik nol pada Bab 1 ke himpunan tak hingga terhitung.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan yang rapat (ada di mana-mana) pasti memiliki peluang positif.</p>

  <p><strong>Catatan:</strong> Kepadatan topologis dan ukuran panjang adalah dua gagasan matematika yang berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Subhimpunan berdimensi lebih rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi berbagai kejadian berpeluang nol berupa titik, garis, atau kurva di dalam bidang dan ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaidah umum $\dim(A) \lt \dim(\Omega) \Rightarrow \mu(A)=0$.</li>
    <li>Contoh garis diagonal $X=Y$ dan lingkaran tepi.</li>
    <li>Implikasi praktis pada kesetaraan peluang ketat dan tak ketat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kurva halus satu dimensi di dalam persegi $\mathbb{R}^2$ memiliki luas dua dimensi nol, demikian pula setiap bidang datar di dalam ruang tiga dimensi memiliki volume nol (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dimensi: bandingkan dimensi objek $A$ dengan dimensi ruang $\Omega$; jika lebih kecil, tetapkan $P(A)=0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $[0,1]^2$, peluang dua angka acak tepat sama ($X=Y$) atau berjumlah tepat $1$ ($X+Y=1$) keduanya bernilai $0$. Latihan: tentukan peluang titik dalam bola jatuh tepat di bidang ekuator $z=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi objek mulus berdimensi lebih rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa $P(X \le a) = P(X \lt a)$ pada semua peubah kontinu Buku 12–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan panjang garis $\sqrt{2}$ sebagai pengganti luas pada pembilang nisbah dua dimensi.</p>

  <p><strong>Catatan:</strong> Dalam eksperimen kontinu, selalu periksa apakah kejadian benar-benar memiliki ketebalan dimensi penuh.</p>
  </details>

  <details>
  <summary><h3>C. Makna istilah hampir pasti (almost surely)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arti teknis pernyataan 'terjadi hampir pasti' dan membedakannya dari 'pasti mutlak'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $P(A)=1$ untuk kejadian hampir pasti.</li>
    <li>Mengapa komplemen berukuran nol tetap boleh berisi hasil sah.</li>
    <li>Penerapan pada konvergensi deret dan pemilihan bilangan acak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kejadian $A$ dikatakan berlaku hampir pasti (*almost surely*, disingkat a.s.) apabila $P(A)=1$, ekuivalen dengan $P(A^c)=0$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bahasa tepat: tulis 'peluang $1$' atau 'hampir pasti' alih-alih 'mustahil gagal' bila masih terdapat anggota himpunan pada $A^c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih titik acak di $[0,1]$ hampir pasti menghasilkan bilangan irasional, walaupun $0{,}5 \in [0,1]$ jelas mungkin tertulis. Latihan: klasifikasikan kejadian 'jumlah lemparan koin hingga muncul angka pertama berhingga' (hampir pasti).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghindari perdebatan filosofis mendalam mengenai eksistensi titik fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi istilah konvergensi hampir pasti pada Buku 18–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $P(A)=1$ dengan ketiadaan mutlak anggota di dalam komplemen $A^c$.</p>

  <p><strong>Catatan:</strong> Membedakan hampir pasti dari pasti mutlak adalah ciri ketelitian probabilitas modern.</p>
  </details>

  <details>
  <summary><h3>D. Gabungan terhitung himpunan berukuran nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat sub-aditivitas terhitung untuk membuktikan bahwa gabungan banyak himpunan nol tetap berukuran nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan pertidaksamaan $\mu(\bigcup A_k) \le \sum \mu(A_k)$.</li>
    <li>Contoh kisi-kisi garis horizontal dan vertikal terhitung di bidang.</li>
    <li>Batasan bahwa sifat ini tidak otomatis berlaku untuk gabungan tak terhitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan terhitung himpunan berukuran nol selalu berukuran nol karena $\sum_{k=1}^{\infty} 0 = 0$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa indeks gabungan: bila terhitung ($\mathbb{N}$ atau $\mathbb{Q}$), ukuran tetap $0$; bila tak terhitung ($\mathbb{R}$), ukuran dapat positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh garis $x = q$ untuk semua $q \in \mathbb{Q} \cap [0,1]$ membentuk jaringan rapat namun luas gabungannya tetap $0$. Sebaliknya, gabungan semua garis $x = r$ untuk $r \in [0,1]$ (tak terhitung) membentuk persegi penuh seluas $1$. Latihan: analisis gabungan titik $(m/2^k, n/2^k)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan analitik sederhana tanpa konstruksi ruang Borel penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan eksperimen tak terhitung pada Bab 6 dengan ukuran nol.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan gabungan tak terhitung dari titik-titik berpeluang nol juga harus berpeluang nol.</p>

  <p><strong>Catatan:</strong> Selang $[0,1]$ sendiri adalah gabungan tak terhitung dari titik-titik tunggal berukuran nol.</p>
  </details>

  <details>
  <summary><h3>E. Konstruksi himpunan Cantor sebagai contoh mengejutkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total panjang bagian yang dibuang dalam konstruksi himpunan Cantor untuk menunjukkan sisa tak terhitung berukuran nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuangan sepertiga tengah pada setiap tahap iterasi.</li>
    <li>Penjumlahan deret geometri panjang bagian yang terbuang.</li>
    <li>Pelajaran bahwa himpunan tak terhitung pun dapat berukuran nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Cantor $C \subset [0,1]$ dibangun dengan membuang sepertiga tengah secara berulang. Total panjang yang dibuang adalah $\sum_{k=1}^{\infty} \frac{2^{k-1}}{3^k} = \frac{1/3}{1-2/3} = 1$, sehingga $\mu(C)=0$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap ke-$k$: ada $2^{k-1}$ segmen yang dibuang, masing-masing berpanjang $3^{-k}$. Jumlah seluruhnya tepat $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah 3 tahap, bagian terbuang adalah $1/3 + 2/9 + 4/27 = 19/27 \approx 0{,}7037$, menyisakan $8/27 \approx 0{,}2963$. Limit saat $k\to\infty$ memberi sisa ukuran $0$. Latihan: hitung sisa setelah 4 tahap ($16/81 \approx 0{,}1975$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung ukuran panjang tanpa membahas dimensi fraktal Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh puncak perpaduan geometri dan deret geometri tak hingga Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena himpunan Cantor tidak kosong dan tak terhitung, panjangnya pasti positif.</p>

  <p><strong>Catatan:</strong> Terhitung bukan syarat mutlak bagi sebuah himpunan untuk berukuran nol.</p>
  </details>

  <details>
  <summary><h3>F. Audit batas daerah terhadap kebocoran titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kekeliruan saat menggabungkan atau mengurangkan batas himpunan dalam soal peluang geometris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengabaian aman atas batas garis dan titik sudut.</li>
    <li>Fokus audit hanya pada ukuran dimensi penuh.</li>
    <li>Pengingat kapan titik batas mulai berpengaruh (distribusi diskret/campuran).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada peubah acak kontinu murni, mengganti tanda $\le$ menjadi $\lt$ atau membuang satu titik sudut tidak pernah mengubah nilai peluang (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jenis peubah: bila kontinu murni, abaikan batas tipis; bila ada komponen diskret (atom massa), hitung terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang titik di $[0,1]^2$ memenuhi $x \lt 0{,}5$ dan $x \le 0{,}5$ sama persis yaitu $0{,}5000$. Latihan: periksa apakah peluang sebuah titik jatuh di dalam persegi terbuka $(0,1)^2$ sama dengan di persegi tertutup $[0,1]^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada distribusi kontinu seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teori ukuran nol sebelum masuk ke tabel referensi Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu memisahkan kasus tepi pada distribusi kontinu tanpa atom massa.</p>

  <p><strong>Catatan:</strong> Hanya distribusi diskret dan campuran yang peka terhadap inklusi titik batas.</p>
  </details>

<p><strong>Catatan:</strong> Dalam peluang kontinu, istilah 'hampir pasti' (almost surely) berarti kejadian berlaku kecuali pada suatu himpunan berukuran nol.</p>
</details>

<details>
<summary><h2>Bab 11: Tabel daerah dan peluang</h2></summary>

<p><em>Konteks bab:</em> Bab ini merangkum seluruh kasus utama peluang geometris ke dalam tabel referensi yang terstruktur agar mudah dicek silang dan dipakai ulang.</p>

  <details>
  <summary><h3>A. Perancangan kolom peristiwa dan asumsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kolom identitas wajib bagi setiap baris tabel referensi peluang geometris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencantuman nama peristiwa dan dimensi ruang sampel.</li>
    <li>Penjelasan eksplisit mekanisme keseragaman.</li>
    <li>Pencatatan syarat parameter agar rumus berlaku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas lengkap setiap kasus meliputi pasangan dimensi $d$, definisi ruang $\Omega$, dan syarat parameter yang membuat $A \subseteq \Omega$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format kepala tabel: Kasus | Dimensi | $\Omega$ | Asumsi Pemilihan | Rumus $P(A)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris 'Pertemuan dua orang' memuat $d=2$, $\Omega=[0,T]^2$, asumsi i.i.d. seragam simetris, syarat $0 \le w \le T$. Latihan: susun kepala kolom untuk kasus Bertrand tiga metode.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar perancangan tabel tanpa pengisian angka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan penyusunan tabel referensi sebaran urutan pada Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis rumus tanpa menyertakan domain validitas parameter seperti $0 \le w \le T$.</p>

  <p><strong>Catatan:</strong> Tanpa syarat domain, rumus mudah disalahgunakan di luar batas berlakunya.</p>
  </details>

  <details>
  <summary><h3>B. Perancangan kolom ukuran daerah dan komplemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi tabel dengan ekspresi ukuran sasaran, ukuran total, serta rumus komplemennya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kolom $\mu(A)$ dan $\mu(\Omega)$ untuk transparansi.</li>
    <li>Pencantuman rumus $P(A^c)$ sebagai cek silang cepat.</li>
    <li>Penyeragaman notasi eksak dan desimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan pembilang $\mu(A)$ dan penyebut $\mu(\Omega)$ memudahkan pemeriksaan konsistensi dimensi satuan sebelum dibagi (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom: $\mu(A)$ | $\mu(\Omega)$ | $P(A)$ Eksak | $P(A)$ Desimal | $P(A^c)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran dalam persegi memiliki $\mu(A)=\pi R^2$, $\mu(\Omega)=4R^2$, $P(A)=\pi/4 \approx 0{,}7854$, dan $P(A^c)=1-\pi/4 \approx 0{,}2146$. Latihan: tambahkan baris bola dalam kubus ($\pi/6 \approx 0{,}5236$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterbacaan struktur tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah audit silang seluruh rumus Bab 1–10 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan pembilang dan penyebut hingga faktor pembatalan satuan tidak terlihat.</p>

  <p><strong>Catatan:</strong> Kolom komplemen wajib selalu menjumlah tepat $1{,}0000$ dengan kolom peluang.</p>
  </details>

  <details>
  <summary><h3>C. Pengisian penuh tabel acuan sepuluh kasus klasik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi secara lengkap sepuluh kasus klasik peluang geometris dengan nilai eksak dan desimal terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kumpulan kasus 1D, 2D, Bertrand, pertemuan, dan 3D.</li>
    <li>Pencocokan silang seluruh angka desimal empat angka.</li>
    <li>Penandaan kasus yang peka terhadap parameterisasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel referensi terpadu menyatukan seluruh rumus inti dari ruang satu hingga tiga dimensi dalam satu halaman rujukan (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan: Bus ($H=15, W\gt 10$: $1/3$), Jarak ruas ($d=0{,}3L$: $0{,}4900$), Tongkat ($1/4$), Bertrand ($1/3, 1/2, 1/4$), Pertemuan ($w=T/4$: $7/16$), Lingkaran-persegi ($\pi/4$), Persegi-lingkaran ($2/\pi$), Buffon ($\ell=d/2$: $1/\pi$), Bola-kubus ($\pi/6$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pengecekan: Buffon dengan $\ell=2, d=4$ memberi $P=2(2)/(\pi\cdot 4)=1/\pi \approx 0{,}3183$; pertemuan $w=15, T=60$ memberi $0{,}4375$. Latihan: isi baris $P(XY \le 0{,}5)$ pada $[0,1]^2$ ($0{,}8466$).</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman rumus inti; penurunan tiap rumus berada pada bab asalnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan cepat selama mengerjakan Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan salin angka desimal antar baris tanpa verifikasi ulang.</p>

  <p><strong>Catatan:</strong> Simpan selalu bentuk pecahan atau $\pi$ di samping bentuk desimalnya.</p>
  </details>

  <details>
  <summary><h3>D. Uji konsistensi antar baris dan antar dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kesesuaian nilai peluang kasus yang berpasangan atau berurutan dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan lingkaran dalam persegi ($0{,}7854$) vs bola dalam kubus ($0{,}5236$).</li>
    <li>Pengecekan kecenderungan peluang pertemuan saat $w/T$ naik.</li>
    <li>Konfirmasi seluruh entri berada di dalam $[0,1]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio volume bola dalam kubus berdimensi $d$ semakin mengecil seiring naiknya dimensi $d$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek perbandingan: $d=2 \Rightarrow \pi/4 \approx 0{,}7854$; $d=3 \Rightarrow \pi/6 \approx 0{,}5236$. Pastikan nilai turun secara monotonik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi dalam lingkaran ($2/\pi \approx 0{,}6366$) lebih besar daripada kubus dalam bola ($2/(\pi\sqrt{3}) \approx 0{,}3676$). Latihan: cek bahwa setiap rasio $0 \lt P \lt 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi struktural lintas baris.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun intuisi efek kutukan dimensi (curse of dimensionality) menuju Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio bangun dalam dan luar tidak berubah saat pindah dari 2D ke 3D.</p>

  <p><strong>Catatan:</strong> Dalam dimensi tinggi, hampir seluruh volume kubus terkonsentrasi di sudut-sudutnya.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi tabel pada titik uji ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji setiap rumus berparameter di dalam tabel dengan nilai ujung parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi di batas bawah parameter (misal $d=0$ atau $w=0$).</li>
    <li>Evaluasi di batas atas parameter (misal $d=L$ atau $w=T$).</li>
    <li>Pencatatan bila ada syarat khusus agar tidak terjadi pembagian nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rumus berparameter wajib lolos uji limit kedua ujung domain agar aman dipakai dalam produksi naskah (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) masukkan batas bawah; (2) masukkan batas atas; (3) periksa tidak ada nilai negatif atau melebihi $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rumus $P(|X-Y|\gt d)=(1-d/L)^2$, saat $d=0$ diperoleh $1$ dan saat $d=L$ diperoleh $0$. Pada Buffon $2\ell/(\pi d)$, rumus hanya sah untuk $\ell \le d$. Latihan: cek batas $\ell=d$ pada Buffon ($2/\pi \approx 0{,}6366$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada rentang parameter dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan protokol pencegahan kesalahan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus jarum pendek Buffon pada jarum panjang ($\ell \gt d$) sehingga bisa menghasilkan peluang di atas $1$.</p>

  <p><strong>Catatan:</strong> Selalu cantumkan syarat $\ell \le d$ di samping rumus Buffon sederhana.</p>
  </details>

<p><strong>Catatan:</strong> Tabel referensi yang rapi mencegah kesalahan tanda dan membantu membandingkan nisbah lintas dimensi.</p>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum peluang geometris</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengatalogkan kekeliruan yang paling sering muncul pada soal peluang geometris sekaligus menyediakan protokol perbaikan sistematis.</p>

  <details>
  <summary><h3>A. Salah menetapkan batas ruang sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kekeliruan umum saat menyusun domain $\Omega$ yang terlalu sempit atau terlalu luas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus mengabaikan kemungkinan kedua peubah bertukar urutan.</li>
    <li>Kasus melupakan kendala non-negatif fisik.</li>
    <li>Dampak langsung terhadap angka peluang akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan penetapan $\Omega$ membuat pembilang dan penyebut kehilangan korespondensi ruang sehingga menghasilkan rasio yang bias secara sistematis (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: (1) tuliskan setiap peubah beserta batas bawah dan atasnya; (2) cek apakah kedua urutan $(x\lt y$ dan $y\lt x)$ tercover; (3) verifikasi $A \subseteq \Omega$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masalah patahan tongkat, membatasi hanya pada $x\lt y$ namun tetap membagi dengan luas persegi penuh $1$ menghasilkan $1/8$ alih-alih $1/4$. Latihan: periksa kesalahan batas bila $w \gt T$ dimasukkan ke rumus pertemuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan perumusan domain.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan latihan validasi Bab 1 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai batas integral tanpa menggambar atau mendaftarkan pertidaksamaan batas $\Omega$.</p>

  <p><strong>Catatan:</strong> Pastikan setiap sisi ruang sampel memiliki alasan fisik yang jelas.</p>
  </details>

  <details>
  <summary><h3>B. Mengabaikan dimensi dan ukuran daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kekeliruan membandingkan panjang terhadap luas atau mengira jari-jari separuh berarti luas separuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek kuadrat pada bidang dan efek pangkat tiga pada ruang.</li>
    <li>Peringatan saat mencampur satuan berbeda.</li>
    <li>Cara koreksi cepat dengan uji penskalaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah bangun diperbesar dengan faktor skala $k$, maka panjang dikalikan $k$, luas dikalikan $k^2$, dan volume dikalikan $k^3$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji skala: identifikasi dimensi $d$ dari kata kunci (ruas=1, daerah/papan=2, bola/kotak=3), lalu pangkatkan rasio linear dengan $d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran konsentris berjari-jari $R/2$ di dalam papan $R$ memiliki peluang $(1/2)^2 = 1/4 = 0{,}2500$, bukan $0{,}5000$. Pada bola 3D, peluangnya turun menjadi $(1/2)^3 = 1/8 = 0{,}1250$. Latihan: hitung rasio untuk $R/3$ di 2D dan 3D.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip kesebangunan Euclidean standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan klasik metode titik tengah Bertrand dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua bagian berlebar sama pada sasaran lingkaran memiliki peluang sama.</p>

  <p><strong>Catatan:</strong> Pangkat dimensi $d$ harus selalu cocok dengan satuan ukuran peluang.</p>
  </details>

  <details>
  <summary><h3>C. Salah menafsirkan paradoks geometris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan salah kaprah terhadap Paradoks Bertrand dan masalah patahan tongkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paradoks muncul akibat spesifikasi 'acak' yang belum lengkap.</li>
    <li>Mengapa beberapa jawaban berbeda bisa sama-sama benar secara matematika.</li>
    <li>Cara merespons soal ambigu secara profesional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah masalah peluang tidak memiliki jawaban tunggal sebelum ruang sampel dan ukuran peluang $(\Omega, P)$ didefinisikan secara tegas (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol respons: (1) sebutkan bahwa ada lebih dari satu parameterisasi; (2) nyatakan asumsi yang dipilih; (3) selesaikan secara konsisten sesuai asumsi tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila soal hanya menyebut 'tali busur acak', tulis apakah yang seragam adalah sudut keliling ($1/3$), jarak jari-jari ($1/2$), atau titik tengah ($1/4$). Latihan: terapkan klarifikasi serupa pada kalimat 'segitiga dari tiga patahan tongkat'.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan metodologis dan komunikasi ilmiah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penegas pelajaran utama dari Bab 4 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan satu metode Bertrand sebagai salah hitung aljabar.</p>

  <p><strong>Catatan:</strong> Kejelasan asumsi lebih penting daripada menghafal satu angka favorit.</p>
  </details>

  <details>
  <summary><h3>D. Protokol perbaikan tiga langkah sebelum mengumpulkan jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pemeriksaan terstruktur tiga tahap untuk mendeteksi kekeliruan peluang geometris sebelum jawaban akhir ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap uji dimensi dan satuan ukuran.</li>
    <li>Tahap uji batas ekstrem parameter ($0$ dan maksimum).</li>
    <li>Tahap uji komplemen dan logika fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol perbaikan sistematis membantu menyaring kekeliruan pemodelan dan perhitungan pada peluang geometris sebelum hasil digunakan dalam pengambilan keputusan (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga langkah: (1) cek satuan dan dimensi $d$; (2) evaluasi batas ekstrem parameter agar tetap di $[0,1]$; (3) cek jumlah peluang dengan komplemennya sama dengan $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika muncul jawaban $P = 1{,}25$ pada masalah Buffon, tahap (2) langsung mendeteksi bahwa asumsi $\ell \le d$ terlanggar atau faktor $\pi$ tertinggal. Latihan: jalankan tiga langkah pada jawaban $P(W\gt 10)=10/15$ untuk bus $H=15$ (ditemukan arah pertidaksamaan terbalik).</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa praktis untuk penggunaan mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus audit sebelum mengerjakan soal latihan Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin hasil kalkulator tanpa memeriksa tanda dan rentang nilai.</p>

  <p><strong>Catatan:</strong> Kebiasaan tiga langkah membutuhkan kurang dari satu menit namun sangat efektif.</p>
  </details>

  <details>
  <summary><h3>E. Katalog kesalahan pribadi dan pemicu bahasanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun catatan pribadi mengenai jenis kekeliruan paling sering beserta aturan koreksi ringkasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan galat menjadi salah domain, salah pangkat, dan salah asumsi.</li>
    <li>Pencatatan frasa pemicu pada soal cerita.</li>
    <li>Pemanfaatan catatan sebagai panduan tinjau ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi sistematis terhadap pola kekeliruan mempercepat identifikasi asumsi tersembunyi pada masalah peluang baru (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format baris catatan: Kode | Pola Salah | Pemicu Soal | Koreksi Cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: frasa 'seimbang/sama rata' pada jari-jari sering memicu salah pangkat $1/2$ padahal sasaran berupa luas bidang ($1/4$). Latihan: tambahkan dua baris baru berdasarkan kesalahan yang paling sering ditemui di Bab 3 dan Bab 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat evaluasi mandiri pembaca.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan menghadapi latihan campuran Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ulang solusi lengkap alih-alih mencatat akar kekeliruannya saja.</p>

  <p><strong>Catatan:</strong> Catatan singkat satu baris per pola jauh lebih mudah diingat saat ujian.</p>
  </details>

<p><strong>Catatan:</strong> Mengenali pola jebakan ruang sampel dan dimensi mencegah kesalahan fatal yang tak terlihat dari aljabar semata.</p>
</details>

<details>
<summary><h2>Bab 13: Latihan peluang pada ruas</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan kumpulan latihan terstruktur mengenai titik acak, jarak, patahan, dan pengecekan konsistensi pada ruang satu dimensi beserta pemetaannya ke bidang.</p>

  <details>
  <summary><h3>A. Soal terukur dua titik pada ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal variasi jarak dan urutan dua titik acak seragam pada ruas berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi panjang ruas dan ambang jarak.</li>
    <li>Perhitungan peluang lebih jauh dan lebih dekat.</li>
    <li>Evaluasi nilai harapan jarak antar titik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X,Y \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,L)$, peluang jarak $|X-Y|\le d$ adalah $1 - (1-d/L)^2$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode komplemen dua segitiga sudut lalu cek $P(|X-Y|\le d) + P(|X-Y|\gt d) = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: dua sensor diletakkan acak pada kabel sepanjang $20$ m. Peluang jaraknya tidak lebih dari $5$ m adalah $1 - (15/20)^2 = 1 - 9/16 = 7/16 = 0{,}4375$. Peluang jaraknya melebihi $10$ m adalah $(10/20)^2 = 0{,}2500$. Latihan: hitung peluang jarak antara $5$ m dan $10$ m ($0{,}3125$).</p>

  <h4>Batas Cakupan</h4>
  <p>Dua titik bebas seragam pada satu ruas lurus.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rumus Bab 3 pada konteks rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa kabel $20$ m memberi rentang total pembagi luas $400\text{ m}^2$, bukan $20\text{ m}$.</p>

  <p><strong>Catatan:</strong> Pastikan penyebut selalu kuadrat panjang ruas ketika melibatkan dua titik.</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga titik dan syarat patahan lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal peluang posisi relatif tiga titik acak pada sebuah ruas garis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan tiga koordinat atau dua patahan.</li>
    <li>Penerapan syarat segitiga dan posisi titik tengah.</li>
    <li>Cek silang dengan metode simetri permutasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga titik $X,Y,Z$ i.i.d. seragam pada $[0,1]$, peluang titik $Y$ berada tepat di antara $X$ dan $Z$ adalah $1/3$ karena ketiga titik berpeluang sama menjadi nilai tengah (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan simetri $3!=6$ permutasi urutan; dari $6$ urutan, $2$ menempatkan $Y$ di tengah, sehingga $P=2/6=1/3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: tiga patok dipasang acak di jalan sepanjang $100$ m. Peluang patok B berada di antara A dan C adalah $1/3 \approx 0{,}3333$. Peluang ketiganya berada dalam segmen sepanjang $50$ m adalah $3(0{,}5)^2 - 2(0{,}5)^3 = 0{,}75 - 0{,}25 = 0{,}5000$. Latihan: hitung peluang ketiganya berada di dalam segmen $40$ m ($0{,}3520$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tiga titik i.i.d. seragam pada satu ruas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri permutasi dengan rentang sampel Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluang tiga titik berada di dalam segmen $50$ m sama dengan $(0{,}5)^3 = 0{,}1250$.</p>

  <p><strong>Catatan:</strong> Segmen $50$ m tidak harus dimulai dari ujung $0$; posisinya bebas di mana saja dalam ruas.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran ruas dan kondisi bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang geometris bersyarat pada ruas garis setelah informasi urutan diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan ruang sampel ke daerah syarat.</li>
    <li>Perhitungan luas irisan terhadap luas syarat.</li>
    <li>Interpretasi dampak informasi tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang bersyarat geometris memenuhi $P(A\mid B) = \mu(A \cap B)/\mu(B)$ asalkan $\mu(B) \gt 0$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) perbarui daerah ruang menjadi $B$; (2) cari irisan $A \cap B$; (3) ambil nisbah luasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: dua titik $X,Y$ di $[0,1]$. Diketahui $X \lt 0{,}5$; peluang $Y \gt X$ adalah luas daerah $\{X\lt 0{,}5, Y\gt X\}$ ($1/2 - 1/8 = 3/8$) dibagi $1/2$, menghasilkan $3/4 = 0{,}7500$. Latihan: hitung $P(Y \gt 0{,}5 \mid Y \gt X)$ ($3/4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat $B$ wajib memiliki ukuran positif.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan konsep peluang bersyarat Buku 04 dengan ruang kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap membagi dengan luas ruang asal $1$ padahal syarat $B$ sudah memangkas ruang menjadi $1/2$.</p>

  <p><strong>Catatan:</strong> Menggambar ulang ruang bersyarat $B$ mencegah salah penyebut.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek silang independen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pembahasan langkah demi langkah yang mudah diikuti lengkap dengan verifikasi numerik mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan definisi variabel, sketsa daerah, dan rumus.</li>
    <li>Penggunaan komplemen atau simetri sebagai cek silang.</li>
    <li>Pembulatan akhir konsisten empat angka desimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan lengkap selalu memungkinkan penelaah memeriksa kebenaran tiap transisi dari deskripsi verbal ke ekspresi aljabar (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Template pembahasan: (a) Definisi &amp; $\Omega$; (b) Syarat $A$; (c) Perhitungan; (d) Cek silang komplemen/batas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada soal $P(|X-Y|\le 5)$ di $[0,20]$, cek silang langsung lewat luas dua trapesium atau komplemen dua segitiga sama-sama menghasilkan $175/400 = 7/16 = 0{,}4375$. Latihan: tulis ulang pembahasan soal bersyarat di atas menggunakan metode komplemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Pedoman penulisan solusi latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan standar kualitas naskah buku siap terbit.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka akhir tanpa menunjukkan bentuk pecahan eksaknya.</p>

  <p><strong>Catatan:</strong> Menyertakan pecahan eksak dan desimal memudahkan pembaca melakukan audit silang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan perhitungan luas pendukung daerah ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkuat kemampuan menghitung luas daerah irisan garis miring yang kerap muncul pada soal dua titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan daerah menjadi segitiga dan persegi panjang.</li>
    <li>Evaluasi cepat luas trapesium.</li>
    <li>Pengecekan total luas partisi sama dengan $L^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap soal dua titik pada $[0,L]$ tereduksi menjadi perhitungan luas poligon pada persegi $[0,L]^2$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek luas: hitung $L_1 + L_2$ dari dua daerah komplemen lalu cocokkan dengan $L^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $[0,10]^2$, garis $x+y=12$ membagi persegi menjadi segitiga atas kanan (alas dan tinggi $8$, luas $32$) dan poligon bawah (luas $68$). Total $32+68=100$, memberi $P(X+Y\gt 12)=0{,}3200$. Latihan: hitung $P(X+Y\le 6)$ pada $[0,10]^2$ ($0{,}1800$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi koordinat dua dimensi untuk soal ruas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan transisi menuju Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menentukan panjang alas segitiga pojok akibat mengira $10 - 12$ alih-alih $10 - 2$.</p>

  <p><strong>Catatan:</strong> Cari selalu titik potong garis dengan tepi $x=L$ dan $y=L$.</p>
  </details>

  <details>
  <summary><h3>F. Audit akhir ruang sampel seluruh latihan Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan tinjauan menyeluruh atas seluruh hasil latihan ruas untuk memastikan tidak ada kesalahan dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan seluruh peluang berada di dalam $[0,1]$.</li>
    <li>Verifikasi konsistensi urutan hasil saat ambang diperbesar.</li>
    <li>Konfirmasi seluruh satuan panjang dan luas cocok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit kumulatif menutup satu blok latihan dengan memastikan koherensi matematis antar seluruh subbab (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek daftar: (1) rentang peluang sah; (2) komplemen genap $1$; (3) syarat parameter terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruas $[0,20]$, urutan $P(|X-Y|\le 5)=0{,}4375 \lt P(|X-Y|\le 10)=0{,}7500 \lt P(|X-Y|\le 20)=1{,}0000$ konsisten naik. Latihan: periksa urutan serupa untuk $P(X+Y \le c)$ saat $c=6, 10, 12, 20$.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit ringkas penutup bab latihan 1D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keseragaman kualitas sebelum masuk ke latihan bidang 2D Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan audit akhir karena menganggap tiap soal berdiri sendiri.</p>

  <p><strong>Catatan:</strong> Perbandingan antar soal sering langsung membongkar satu angka yang meleset.</p>
  </details>

<p><strong>Catatan:</strong> Setiap latihan disarankan diselesaikan secara aljabar terlebih dahulu, lalu diuji menggunakan dua titik sampel.</p>
</details>

<details>
<summary><h2>Bab 14: Latihan peluang pada bidang</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan kumpulan latihan terapan pada daerah dua dimensi: persegi, lingkaran, dan kurva gabungan beserta pembahasan terverifikasi.</p>

  <details>
  <summary><h3>A. Soal daerah bagian dalam persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal pemilihan titik acak di dalam persegi dengan beberapa syarat jarak dan posisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang titik lebih dekat ke pusat daripada ke tepi.</li>
    <li>Peluang titik lebih dekat ke diagonal daripada ke sisi.</li>
    <li>Evaluasi luas eksak dan desimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam persegi $[-1,1]^2$, titik $(x,y)$ berada lebih dekat ke pusat $(0,0)$ daripada ke sisi persegi jika $\sqrt{x^2+y^2} \lt \min(1-|x|, 1-|y|)$, membentuk empat busur parabola simetris (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simetri 8 oktan: pada oktan $0 \le y \le x \le 1$, syaratnya $x^2+y^2 \lt (1-x)^2 \Rightarrow y^2 \lt 1 - 2x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang titik lebih dekat ke pusat persegi adalah $8 \int_0^{1/2} \sqrt{1-2x}\,dx$ dibagi luas $4$. Nilai integral $\int_0^{1/2} \sqrt{1-2x}\,dx = 1/3$, dengan batas potong garis diagonal $y=x$ terhadap kurva $y^2=1-2x$ di $x=\sqrt{2}-1$, sehingga hasil eksaknya adalah $\frac{4\sqrt{2}-5}{3} \approx 0{,}2190$. Latihan: hitung soal lebih sederhana yaitu peluang titik di $[0,1]^2$ memenuhi $\max(x,y) \le 0{,}6$ ($0{,}3600$).</p>

  <h4>Batas Cakupan</h4>
  <p>Soal geometris klasik dengan pemanfaatan simetri oktan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kejelian batas potongan kurva dibandingkan Bab 2 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan hingga $x=0{,}5$ tanpa memeriksa apakah kurva masih di bawah garis diagonal $y=x$.</p>

  <p><strong>Catatan:</strong> Selalu periksa titik potong kurva dengan batas garis oktan $y=x$.</p>
  </details>

  <details>
  <summary><h3>B. Soal sasaran lingkaran dan juring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal pelemparan titik pada lingkaran dengan gabungan syarat sudut dan jarak radial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi syarat jari-jari $r \in [a,b]$ dan sudut $\theta \in [\alpha,\beta]$.</li>
    <li>Pemfaktoran peluang radial dan sudut karena independensi.</li>
    <li>Cek hasil lewat nisbah luas juring cincin.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat polar seragam luas di cakram $R$, kejadian berbentuk juring cincin $a \le r \le b$ dan $\alpha \le \theta \le \beta$ memiliki peluang $\frac{b^2-a^2}{R^2}\cdot \frac{\beta-\alpha}{2\pi}$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan rasio luas cincin dengan rasio sudut pusat dalam radian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: pada papan $R=10$, zona skor tertentu mencakup $4 \le r \le 8$ dan sudut $90^\circ$ ($\pi/2$). Peluangnya adalah $\frac{64-16}{100}\cdot \frac{1}{4} = 0{,}48 \times 0{,}25 = 0{,}1200$. Latihan: hitung untuk $0 \le r \le 5$ dan sudut $60^\circ$ ($0{,}25/6 \approx 0{,}0417$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk kejadian yang dapat dipisahkan dalam $r$ dan $\theta$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas rumus cincin dan juring dari Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor linear $(8-4)/10 = 0{,}40$ alih-alih faktor luas $(64-16)/100 = 0{,}48$.</p>

  <p><strong>Catatan:</strong> Faktor kuadrat pada jari-jari wajib selalu hadir pada keseragaman luas cakram.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran kurva dan persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang titik acak jatuh di bawah grafik fungsi eksponensial atau trigonometri sederhana di dalam persegi panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan luas daerah sebagai integral tentu.</li>
    <li>Pembagian terhadap luas persegi panjang pembungkus.</li>
    <li>Evaluasi batas atas agar kurva tidak keluar dari kotak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk titik seragam di $[a,b]\times[0,M]$, peluang berada di bawah kurva $0 \le g(x) \le M$ adalah $\frac{1}{M(b-a)}\int_a^b g(x)\,dx$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan nilai maksimum $g(x) \le M$; (2) integralkan $g(x)$ pada $[a,b]$; (3) bagi hasil integral dengan $M(b-a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: pada kotak $[0,\pi]\times[0,1]$, peluang titik berada di bawah kurva $y=\sin x$ adalah $\frac{1}{\pi}\int_0^\pi \sin x\,dx = 2/\pi \approx 0{,}6366$. Latihan: hitung pada $[0,1]\times[0,e]$ untuk $y=e^x$ ($(e-1)/e \approx 0{,}6321$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi kontinu tak negatif elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kaitan langsung peluang geometris dengan metode Monte Carlo integral Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil integral dengan tinggi kotak $M$.</p>

  <p><strong>Catatan:</strong> Jika $M \ne 1$, luas kotak pembungkus bukan $b-a$ melainkan $M(b-a)$.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan verifikasi angka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pembahasan terverifikasi yang menguji setiap hasil integral menggunakan aproksimasi luas poligon sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan batas bawah dan atas dengan persegi dalam atau segitiga.</li>
    <li>Cek silang nilai desimal 4 angka.</li>
    <li>Catatan batas daerah yang bebas kesalahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kasar luas poligon membantu menangkap kesalahan tanda atau pembagi pada integral tentu dengan cepat (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai peluang dengan luas segitiga alas $b-a$ tinggi $M$ ($0{,}5000$) sebagai jangkar intuisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva $\sin x$ pada $[0,\pi]\times[0,1]$ melengkung di atas segitiga sama kaki (luas $\pi/2$), sehingga peluangnya wajib lebih besar dari $0{,}5000$ dan memang benar $2/\pi \approx 0{,}6366$. Latihan: lakukan uji jangkar serupa pada kurva $y=e^x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kewajaran kualitatif dan kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip pemeriksaan angka pada seluruh bab latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil integral $0{,}3183$ pada lengkungan cembung $\sin x$ tanpa membandingkannya terhadap segitiga $0{,}5000$.</p>

  <p><strong>Catatan:</strong> Visualisasi kurva cembung vs cekung langsung memberi pagar kewajaran hasil.</p>
  </details>

  <details>
  <summary><h3>E. Audit ruang sampel dan simetri bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali bahwa seluruh faktor simetri yang digunakan pada latihan bidang benar-benar kongruen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kongruensi antara oktan atau kuadran.</li>
    <li>Pemeriksaan bahwa sumbu lipat membagi daerah sasaran secara tepat.</li>
    <li>Verifikasi jumlah seluruh pecahan partisi bidang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemanfaatan simetri sah hanya jika kedua ruang sampel $\Omega$ dan kejadian $A$ invarian terhadap refleksi atau rotasi yang dipakai (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) uji refleksi pada batas $\Omega$; (2) uji refleksi pada rumus $A$; (3) pastikan garis lipat tidak dihitung dua kali (luas garis nol).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi $[0,1]^2$, syarat $x + y \le 1$ simetris terhadap $y=x$, namun syarat $x + 2y \le 1$ tidak simetris sehingga tidak boleh dilipat terhadap $y=x$. Latihan: tentukan sumbu simetri dari persegi panjang $[0,4]\times[0,2]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit geometris bidang datar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok latihan bidang sebelum masuk ke soal cerita terpadu Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melipat persegi panjang bukan persegi terhadap garis $y=x$ dan menganggap kedua sisinya kongruen.</p>

  <p><strong>Catatan:</strong> Simetri diagonal $y=x$ hanya berlaku bila panjang kedua sisi persegi sama.</p>
  </details>

<p><strong>Catatan:</strong> Fokus utama bab ini adalah memilih strategi termudah antara pemotongan bangun datar dan integrasi tentu.</p>
</details>

<details>
<summary><h2>Bab 15: Soal cerita waktu tunggu bus</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan studi soal cerita lengkap mengenai jadwal bus perkotaan, aturan kedatangan penumpang, perhitungan waktu tunggu, dan rekomendasi praktis.</p>

  <details>
  <summary><h3>A. Membaca aturan jadwal dan asumsi penumpang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak seluruh parameter kuantitatif dari narasi soal cerita jadwal bus secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi jarak antar bus $H$ dan durasi jendela pengamatan.</li>
    <li>Pemeriksaan apakah penumpang datang acak tanpa melihat jadwal.</li>
    <li>Penetapan target waktu tunggu maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam skenario bus datang teratur tiap $H=15$ menit, waktu kedatangan penumpang dimodelkan $T \sim \mathrm{Uniform}(0,15)$ dengan waktu tunggu $W = 15 - T$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ekstraksi: catat (1) siklus $H$; (2) asumsi kedatangan; (3) ambang batas pertanyaan; (4) satuan waktu seragam dalam menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh narasi: bus rute utama berangkat pukul 07.00, 07.15, 07.30, dan seterusnya. Penumpang tiba acak antara pukul 07.00–07.30 dengan ambang keluhan $10$ menit. Semua parameter dalam menit. Latihan: identifikasi parameter untuk skenario dua rute berbeda yang berjarak $6$ dan $14$ menit dalam siklus $20$ menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Model jadwal deterministik bebas kemacetan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kerangka teoritis Bab 7 pada kasus layanan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penumpang selalu datang merata di menit awal jam saja.</p>

  <p><strong>Catatan:</strong> Periodisitas jadwal membuat analisis satu siklus mewakili seluruh jendela layanan.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun daerah tunggu pada garis dan bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan selang keberhasilan serta memodelkan kasus dua penumpang berbeda yang menunggu bus yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan selang waktu tunggu singkat, sedang, dan lama.</li>
    <li>Model persegi $[0,H]^2$ untuk peluang dua penumpang naik bus yang sama.</li>
    <li>Penentuan batas garis pemisah antar bus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua penumpang tiba bebas pada jendela dua bus $[0, 2H]$, mereka naik bus yang sama jika keduanya jatuh pada $[0,H]$ atau keduanya pada $(H,2H]$, dengan peluang tepat $1/2$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tandai subselang keberangkatan pada sumbu; (2) arsir zona sesuai target waktu tunggu; (3) hitung panjang atau luas zona.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam satu siklus $15$ menit, waktu tunggu $\le 5$ menit berpadanan dengan kedatangan di $[10,15]$ (panjang $5$). Untuk dua penumpang pada $[0,30]$, kotak bersama $[0,15]^2$ dan $[15,30]^2$ masing-masing seluas $225$ dari total $900$, memberi $450/900 = 0{,}5000$. Latihan: hitung peluang kedua penumpang menunggu masing-masing lebih dari $10$ menit ($1/9 \approx 0{,}1111$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan keterlambatan acak atau kapasitas bus penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan model satu dimensi Bab 7 dengan persegi dua dimensi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu tunggu singkat berada di selang $[0,5]$ alih-alih di ujung akhir $[10,15]$ sebelum bus berangkat.</p>

  <p><strong>Catatan:</strong> Selalu periksa arah waktu: semakin dekat ke keberangkatan, semakin singkat waktu tunggunya.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung peluang tunggu dan skenario jadwal timpang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seluruh metrik kuantitatif waktu tunggu serta membandingkannya terhadap jadwal yang tidak merata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang tunggu $\le 3$ menit, $3\lt W\le 10$ menit, dan $\gt 10$ menit.</li>
    <li>Rata-rata dan simpangan baku waktu tunggu.</li>
    <li>Perbandingan langsung terhadap skenario celah timpang $(5,25)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $W \sim \mathrm{Uniform}(0,15)$, nilai harapan $E[W]=7{,}5$ menit dan varian $\mathrm{Var}(W) = 15^2/12 = 18{,}75\text{ menit}^2$ (simpangan baku $\approx 4{,}3301$ menit) (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus gigi gergaji $E[W] = \sum d_i^2 / (2H)$ untuk jadwal tidak merata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jadwal merata $(15,15)$ dalam $30$ menit memberi $E[W]=7{,}5$ menit dan $P(W\gt 10)=1/3 \approx 0{,}3333$. Jadwal timpang $(5,25)$ memberi $E[W]=(25+625)/60 = 10{,}8333$ menit dan $P(W\gt 10)=15/30=0{,}5000$. Latihan: hitung untuk jadwal $(10,20)$ ($E[W]=8{,}3333$ menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi analitik eksak berbasis panjang interval.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bukti angka bagi keunggulan jadwal merata dibandingkan jadwal menumpuk.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jadwal $(5,25)$ masih memiliki rata-rata tunggu $7{,}5$ menit karena jumlah bus tetap 2 per setengah jam.</p>

  <p><strong>Catatan:</strong> Penumpukan bus (bus bunching) secara drastis menaikkan keluhan waktu tunggu penumpang.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan rekomendasi operasional layanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan angka peluang dan rata-rata waktu tunggu menjadi rekomendasi kebijakan penjadwalan yang terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi prioritas menjaga keseragaman jarak antar bus.</li>
    <li>Penentuan target frekuensi agar peluang menunggu $\gt 10$ menit di bawah batas tertentu.</li>
    <li>Penulisan kesimpulan singkat berbasis angka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan peluang $P(W \gt 10)$ dari $0{,}3333$ menjadi di bawah $0{,}2000$ menuntut penurunan jarak antar bus $H$ dari $15$ menit menjadi maksimal $12{,}5$ menit (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan $(H-10)/H \le 0{,}20 \Rightarrow 0{,}80 H \le 10 \Rightarrow H \le 12{,}5$ menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rekomendasi pertama adalah mencegah penumpukan bus $(5,25)$ karena mengembalikan ke $(15,15)$ saja sudah memangkas rata-rata tunggu sebesar $3{,}33$ menit tanpa menambah armada. Latihan: tentukan $H$ maksimum agar $P(W \gt 10) \le 0{,}10$ ($H \le 11{,}11$ menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kuantitatif murni tanpa memodelkan biaya bahan bakar atau gaji pengemudi.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kemampuan pengambilan keputusan teknis berbasis bukti.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyarankan penambahan armada tanpa terlebih dulu memperbaiki ketimpangan jadwal.</p>

  <p><strong>Catatan:</strong> Perbaikan keteraturan jadwal sering kali memberikan penghematan waktu paling hemat biaya.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat ringkasan angka dan asumsi pemodelan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh metrik hasil studi kasus bus bersama daftar asumsi dan batasan model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabulasi perbandingan skenario merata dan timpang.</li>
    <li>Pencatatan asumsi ketepatan waktu dan kapasitas tak terbatas.</li>
    <li>Pengingat kondisi lapangan yang dapat mengubah hasil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi akhir memisahkan hasil hitung pasti dari ketidakpastian operasional seperti kemacetan lalu lintas (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel ringkas berisi kolom: Skenario | $E[W]$ | $P(W\gt 10)$ | Catatan Asumsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ringkasan mencatat $(15,15)$: $E[W]=7{,}50$ menit, $P(W\gt 10)=0{,}3333$; $(10,20)$: $E[W]=8{,}33$ menit dan $P(W\gt 10)=10/30=0{,}3333$ (seluruh kejadian tunggu di atas $10$ menit berasal dari subselang $20$ menit). Latihan: periksa $P(W\gt 15)$ untuk $(10,20)$ ($5/30=0{,}1667$).</p>

  <h4>Batas Cakupan</h4>
  <p>Rekapitulasi akhir studi kasus waktu tunggu.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi templat ringkas bagi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencatat asumsi bahwa penumpang tidak melihat aplikasi jadwal sebelum tiba.</p>

  <p><strong>Catatan:</strong> Bila penumpang mengecek jadwal waktu nyata, model seragam $[0,H]$ tidak lagi berlaku.</p>
  </details>

<p><strong>Catatan:</strong> Soal cerita menuntut ketelitian memisahkan informasi jadwal yang relevan dari rincian latar belakang.</p>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang bertemu</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan teknik taksiran cepat, perbandingan rasio, dan uji kewajaran untuk masalah pertemuan dua orang pada berbagai jendela waktu.</p>

  <details>
  <summary><h3>A. Pembanding cepat beberapa rasio waktu tunggu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara langsung kenaikan peluang bertemu ketika rasio $w/T$ naik dari $1/12$ hingga $1/2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabulasi nilai eksak $P = 1-(1-w/T)^2$.</li>
    <li>Analisis laju pertumbuhan peluang yang semakin melambat.</li>
    <li>Pemanfaatan nilai jangkar $w/T=1/4$ ($0{,}4375$) dan $1/2$ ($0{,}7500$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang bertemu pada rasio $u = w/T \in [0,1]$ adalah $P(u) = 2u - u^2$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi cepat: untuk $u=1/12, 1/6, 1/4, 1/3, 1/2$, gunakan $2u - u^2$ tanpa perlu membuka kalkulator rumit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam $T=60$ menit: $w=5$ ($0{,}1597$), $w=10$ ($0{,}3056$), $w=15$ ($0{,}4375$), $w=20$ ($0{,}5556$), dan $w=30$ ($0{,}7500$). Latihan: hitung untuk $w=45$ ($u=0{,}75$, hasil $0{,}9375$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kasus simetris i.i.d. seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya intuisi numerik rumus Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan waktu tunggu dari $15$ ke $30$ menit otomatis menggandakan peluang dari $0{,}4375$ ke $0{,}8750$.</p>

  <p><strong>Catatan:</strong> Suku negatif $-u^2$ mencerminkan tumpang tindih daerah yang mencegah kenaikan linear.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan kewajaran dengan batas atas linear 2w/T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan $P(u) = 2u - u^2 \le 2u$ sebagai batas atas taksiran cepat untuk memeriksa jawaban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi orde pertama saat $u = w/T$ kecil.</li>
    <li>Evaluasi besarnya galat lebih $u^2$ antara taksiran linear dan eksak.</li>
    <li>Penggunaan batas atas untuk menangkap salah hitung faktor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $u \in [0,1]$, berlaku $u \le 2u - u^2 \le 2u$, dengan galat mutlak taksiran linear tepat sebesar $u^2$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: kalikan $2$ rasio $w/T$ sebagai batas atas dan pastikan jawaban eksak tepat berada di antara $w/T$ dan $2w/T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $w=6$ menit dan $T=60$ menit ($u=0{,}10$), taksiran linear memberi $2(0{,}10)=0{,}2000$ sedangkan nilai eksak $0{,}1900$ (galat hanya $0{,}0100$). Latihan: hitung galat taksiran linear saat $u=0{,}05$ ($0{,}0025$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi aljabar sederhana tanpa deret Taylor tingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin batas kewajaran serupa Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai taksiran linear $2w/T$ pada $w/T = 0{,}6$ sehingga memperoleh peluang palsu $1{,}20$.</p>

  <p><strong>Catatan:</strong> Aproksimasi $2u$ hanya akurat saat $u \le 0{,}15$.</p>
  </details>

  <details>
  <summary><h3>C. Dampak kedatangan berkorelasi dan tidak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arah perubahan peluang bertemu bila kedua orang cenderung datang di pertengahan jendela waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan distribusi terpusat (segitiga/normal) vs seragam.</li>
    <li>Alasan intuitif mengapa peluang bertemu meningkat saat kedatangan terkonsentrasi.</li>
    <li>Peringatan batas penggunaan rumus persegi seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kedua orang lebih sering tiba di dekat titik tengah jendela dibandingkan di ujung awal/akhir, peluang bertemu pada nilai $w$ yang sama akan lebih besar daripada $1-(1-w/T)^2$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kualitatif: konsentrasi kepadatan di pusat meningkatkan peluang selisih $|X-Y|$ bernilai kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam praktiknya, orang yang berjanji antara pukul 19.00–20.00 sering cenderung berkumpul sekitar pukul 19.20–19.40 sehingga peluang bertemu bisa melebihi $0{,}4375$ meski sama-sama menunggu $15$ menit. Latihan: jelaskan efek sebaliknya bila satu orang cenderung datang sangat awal dan satu orang sangat terlambat.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis arah kualitatif tanpa menurunkan konvolusi segitiga eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri bidang dengan keterbatasan asumsi keseragaman Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus seragam $1-(1-w/T)^2$ pada data kedatangan yang jelas memuncak di satu jam sibuk.</p>

  <p><strong>Catatan:</strong> Rumus seragam berperan sebagai tolok ukur dasar (baseline), bukan hukum mutlak perilaku manusia.</p>
  </details>

  <details>
  <summary><h3>D. Pencatatan panduan cepat aturan janji temu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel panduan praktis hubungan antara rasio waktu tunggu dan jaminan peluang bertemu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan aturan 20%, 30%, dan 50% dari jendela waktu.</li>
    <li>Pencatatan nilai peluang eksak dan taksiran linear.</li>
    <li>Kemudahan dipakai sebagai rujukan cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel referensi aturan janji temu membantu pembaca mengonversi target peluang menjadi durasi tunggu tanpa mengulang perhitungan akar kuadrat (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris: $w/T$ | $w$ (jika $T=60$) | $P$ eksak | Taksiran $2w/T$ | Galat $u^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T=60$, menunggu $12$ menit ($20\%$) memberi $P=0{,}3600$; menunggu $18$ menit ($30\%$) memberi $P=0{,}5100$; menunggu $30$ menit ($50\%$) memberi $P=0{,}7500$. Latihan: tambahkan baris untuk $w=24$ menit ($40\%$, $P=0{,}6400$).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan numerik praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan inversi target Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis tanda galat sehingga mengurangi alih-alih melihat selisih terhadap batas atas.</p>

  <p><strong>Catatan:</strong> Untuk setiap target $p$, waktu tunggu $w$ dapat diperiksa balik lewat $2u-u^2=p$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan perbandingan dua jendela pertemuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bertemu ketika jendela waktu diperpanjang dua kali lipat dengan durasi tunggu tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak memperlebar $T$ sementara $w$ konstan.</li>
    <li>Perbandingan rasio penurunan peluang.</li>
    <li>Interpretasi praktis bagi penjadwalan fleksibel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $T$ digandakan menjadi $2T$ sementara $w$ tetap, rasio $u$ turun menjadi $u/2$ sehingga peluang bertemu turun dari $2u-u^2$ menjadi $u - u^2/4$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih dan rasio kedua peluang untuk melihat penurunan efektivitas waktu tunggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menunggu $w=15$ menit dalam $T=60$ menit memberi $P=0{,}4375$, sedangkan dalam $T=120$ menit peluangnya anjlok menjadi $1-(105/120)^2 = 1-49/64 = 15/64 = 0{,}2344$ (hampir separuh). Latihan: hitung untuk $w=15$ dalam $T=90$ menit ($11/36 \approx 0{,}3056$).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas parameter tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan konsep skala panjang jendela dengan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menurunkan rasio $w/T$ separuhnya selalu memotong peluang persis separuhnya.</p>

  <p><strong>Catatan:</strong> Semakin kecil $u$, semakin dekat rasio penurunan peluang ke angka $1/2$.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi kumulatif tabel taksiran bertemu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan dan konsistensi seluruh angka pada tabel taksiran pertemuan Bab 16.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek monotonik naik terhadap $w/T$.</li>
    <li>Cek batas bawah $u \le P(u) \le 2u$.</li>
    <li>Konfirmasi penjumlahan galat terhadap nilai eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris taksiran sah wajib memenuhi $P_{\text{eksak}}(u) + u^2 = 2u$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi identitas di setiap baris tabel sebelum digunakan sebagai acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $u=0{,}40$: $P_{\text{eksak}}=0{,}6400$, $u^2=0{,}1600$, jumlahnya $0{,}8000 = 2(0{,}40)$. Latihan: uji identitas yang sama pada $u=0{,}25$ ($0{,}4375 + 0{,}0625 = 0{,}5000$).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit aritmetika tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok penaksiran sebelum masuk ke pendekatan simulasi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan cek identitas karena sudah percaya pada hasil kalkulator.</p>

  <p><strong>Catatan:</strong> Identitas $P(u)+u^2=2u$ memeriksa sekaligus dua kolom dalam satu langkah.</p>
  </details>

<p><strong>Catatan:</strong> Taksiran cepat $2w/T$ saat $w$ kecil sangat berguna untuk memeriksa kewajaran sebelum menghitung rumus kuadrat eksak.</p>
</details>

<details>
<summary><h2>Bab 17: Geometris dan simulasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini menghubungkan peluang geometris dengan simulasi Monte Carlo: menaksir $\pi$, eksperimen jarum Buffon, galat baku sampel, dan evaluasi efisiensi simulasi.</p>

  <details>
  <summary><h3>A. Estimasi konstanta pi melalui pelemparan titik acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan estimator $\hat{\pi} = 4\hat{p}$ dari percobaan titik seragam di persegi satuan yang jatuh di dalam seperempat lingkaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan pasangan angka acak $(U_i, V_i)$ bebas di $[0,1]^2$.</li>
    <li>Penghitungan proporsi titik memenuhi $U_i^2+V_i^2 \le 1$.</li>
    <li>Interpretasi konvergensi menuju $\pi/4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $N$ titik i.i.d. di $[0,1]^2$ dan indikator $I_i = \mathbf{1}(U_i^2+V_i^2\le 1)$, diperoleh $E[I_i] = \pi/4 \approx 0{,}7854$ sehingga $\hat{\pi} = 4\bar{I}$ tak bias bagi $\pi$ (Grinstead &amp; Snell, 2012; Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bangkitkan $N$ titik; (2) hitung $M = \sum I_i$; (3) laporkan $\hat{\pi} = 4M/N$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $N=1000$ titik acak, jika $M=782$ berada di dalam seperempat lingkaran, maka $\hat{p}=0{,}7820$ dan $\hat{\pi} = 4(0{,}7820) = 3{,}1280$. Latihan: hitung taksiran jika $M=7860$ dari $N=10000$ titik ($3{,}1440$).</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar konseptual Monte Carlo tanpa pembahasan algoritma pembangkit bilangan acak semu.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil nisbah $\pi/4$ Bab 2 dalam konteks komputasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $N=100$ titik sudah cukup untuk menaksir $\pi$ akurat hingga tiga desimal.</p>

  <p><strong>Catatan:</strong> Akurasi Monte Carlo tumbuh lambat sebanding dengan $1/\sqrt{N}$.</p>
  </details>

  <details>
  <summary><h3>B. Galat baku dan laju konvergensi simulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besarnya galat baku (standard error) taksiran $\hat{p}$ dan $\hat{\pi}$ pada berbagai ukuran simulasi $N$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\mathrm{SE}(\hat{p}) = \sqrt{p(1-p)/N}$.</li>
    <li>Perkalian faktor $4$ untuk $\mathrm{SE}(\hat{\pi})$.</li>
    <li>Makna bahwa menambah satu angka desimal akurat menuntut $100\times$ lebih banyak titik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku estimator proporsi adalah $\mathrm{SE}(\hat{p}) = \sqrt{\frac{p(1-p)}{N}}$, sehingga untuk $p=\pi/4$, $\mathrm{SE}(\hat{\pi}) = 4\sqrt{\frac{(\pi/4)(1-\pi/4)}{N}} \approx \frac{1{,}642}{\sqrt{N}}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $\mathrm{SE}(\hat{p})$; (2) kalikan $4$ untuk skala $\pi$; (3) bandingkan penurunan galat saat $N$ naik $100$ kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $N=100$: $\mathrm{SE}(\hat{p})=0{,}0411$, $\mathrm{SE}(\hat{\pi})=0{,}1642$. Untuk $N=1000$: $0{,}0130$ dan $0{,}0519$. Untuk $N=10000$: $0{,}0041$ dan $0{,}0164$. Untuk $N=100000$: $0{,}0013$ dan $0{,}0052$. Latihan: berapa $N$ untuk $\mathrm{SE}(\hat{\pi}) \approx 0{,}0016$ ($N \approx 10^6$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis galat statistik orde pertama berdasarkan varian Binomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simulasi dengan hukum bilangan besar dan teorema batas pusat Buku 18–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan $N$ dari $1000$ ke $2000$ memangkas galat baku separuhnya.</p>

  <p><strong>Catatan:</strong> Untuk memangkas galat baku separuhnya, ukuran simulasi wajib dilipatgandakan empat kali.</p>
  </details>

  <details>
  <summary><h3>C. Eksperimen jarum Buffon dan penaksiran pi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan peluang jarum pendek menyilang garis sejajar serta menjelaskan cara memakainya untuk menaksir $\pi$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan posisi pusat $y \in [0, d/2]$ dan sudut $\theta \in [0, \pi/2]$.</li>
    <li>Syarat persilangan $y \le (\ell/2)\sin\theta$.</li>
    <li>Evaluasi integral luas untuk memperoleh $P = 2\ell/(\pi d)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebatang jarum sepanjang $\ell$ dijatuhkan acak pada bidang bergaris sejajar berjarak $d \ge \ell$. Peluang jarum memotong garis adalah $P = \frac{2\ell}{\pi d}$ (Feller, 1968; Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Integral: $\frac{1}{(\pi/2)(d/2)}\int_0^{\pi/2} \frac{\ell}{2}\sin\theta\,d\theta = \frac{2\ell}{\pi d}$. Estimator tak langsung bagi $\pi$ adalah $\hat{\pi} = \frac{2\ell}{d\hat{p}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\ell=2$ dan $d=4$, peluang teoritisnya $1/\pi \approx 0{,}3183$. Untuk $\ell=3$ dan $d=5$, peluangnya $6/(5\pi) \approx 0{,}3820$. Untuk $\ell=d=1$, peluangnya $2/\pi \approx 0{,}6366$. Latihan: jika dari $500$ lemparan ($\ell=2, d=4$) terjadi $159$ potongan, hitung $\hat{\pi}$ ($3{,}1447$).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada kasus jarum pendek ($\ell \le d$).</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu contoh tertua penggabungan geometri, integral, dan simulasi acak.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $2\ell/(\pi d)$ saat jarum lebih panjang daripada jarak antar garis.</p>

  <p><strong>Catatan:</strong> Sifat linearitas harapan memungkinkan penentuan rata-rata jumlah potongan jarum meski melengkung (mie Buffon).</p>
  </details>

  <details>
  <summary><h3>D. Tabulasi hasil simulasi bertingkat dan cek konvergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan hasil simulasi terhadap nilai analitik pada empat skala ukuran sampel berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan $N$, taksiran $\hat{p}$, $\mathrm{SE}$, dan galat mutlak.</li>
    <li>Pemantauan kestabilan angka seiring membesarnya $N$.</li>
    <li>Penetapan batas kapan simulasi cukup layak digunakan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan galat empiris $|\hat{p}-p|$ terhadap $\mathrm{SE}(\hat{p})$ membantu mendeteksi adanya bias pada kode pembangkit titik acak (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom: $N$ | $\hat{p}$ | $\hat{\pi}$ | $\mathrm{SE}(\hat{\pi})$ | $|\hat{\pi}-\pi|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada $N=10000$ diperoleh $|\hat{\pi}-\pi| = 0{,}0120$, nilai tersebut masih di dalam satu $\mathrm{SE}$ ($0{,}0164$) sehingga wajar. Jika menyimpang $0{,}2000$ (lebih dari $12\,\mathrm{SE}$), ada cacat logika pada simulasi. Latihan: audit simulasi yang memberi $\hat{\pi}=3{,}80$ pada $N=10000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi statistik output simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi mandiri eksperimen numerik pada seluruh bab.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu percobaan acak yang meleset $1\,\mathrm{SE}$ pasti salah pemrograman.</p>

  <p><strong>Catatan:</strong> Fluktuasi acak dalam rentang $\pm 2\,\mathrm{SE}$ adalah perilaku normal sampel bebas.</p>
  </details>

  <details>
  <summary><h3>E. Kapan memilih solusi analitik dibanding simulasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kriteria praktis kapan menggunakan integrasi eksak dan kapan beralih ke simulasi Monte Carlo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan eksak untuk bangun datar dan integral sederhana.</li>
    <li>Keunggulan simulasi untuk daerah rumit berdimensi tinggi.</li>
    <li>Perpaduan keduanya sebagai cek silang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dimensi rendah dengan batas aljabar sederhana, metode analitik bebas dari galat sampling; pada daerah tak beraturan atau berdimensi tinggi, simulasi sering menjadi satu-satunya alat praktis (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan analitik bila integrasi dapat diselesaikan bersih; gunakan simulasi bila batas daerah terlalu kompleks atau untuk verifikasi cepat rumus panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang pertemuan dua orang ($7/16$) wajib dihitung analitik, sedangkan peluang dua poligon tidak beraturan bertabrakan setelah rotasi acak lebih praktis lewat simulasi $N=100000$. Latihan: pilih metode paling tepat untuk menghitung jarak rata-rata di dalam persegi satuan (Bab 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan metode kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simulasi hanya karena malas melakukan substitusi polinomial sederhana.</p>

  <p><strong>Catatan:</strong> Cara terbaik adalah menyelesaikan kasus dasar secara eksak lalu memvalidasi kode simulasi pada kasus tersebut.</p>
  </details>

<p><strong>Catatan:</strong> Metode Monte Carlo membalik logika peluang geometris: alih-alih menghitung luas untuk mencari peluang, kita mensimulasikan peluang untuk menaksir luas.</p>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jarak dua titik acak</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan kajian kasus lengkap tentang distribusi jarak Euclidean antara dua titik acak bebas di dalam persegi satuan $[0,1]^2$.</p>

  <details>
  <summary><h3>A. Membaca data masalah dan batasan ruang empat dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan sebaran jarak $D = \sqrt{(X_1-X_2)^2 + (Y_1-Y_2)^2}$ dari empat koordinat bebas seragam di $[0,1]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi empat peubah acak i.i.d. pada $[0,1]^4$.</li>
    <li>Penulisan rentang nilai jarak yang mungkin $[0, \sqrt{2}]$.</li>
    <li>Perumusan pertanyaan bisnis atau rekayasa mengenai jarak rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan dua titik $(X_1,Y_1)$ dan $(X_2,Y_2)$ i.i.d. seragam di $[0,1]^2$, jarak Euclidean $D = \sqrt{\Delta X^2 + \Delta Y^2}$ memiliki daerah dukung $[0, \sqrt{2}]$ (Ross, 2019; Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) definisikan $\Delta X = |X_1-X_2|$ dan $\Delta Y = |Y_1-Y_2|$; (2) catat keduanya bebas dengan PDF segitiga $f(u)=2(1-u)$ pada $[0,1]$; (3) nyatakan $D^2 = \Delta X^2 + \Delta Y^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh konteks: dua kurir atau dua sensor ditempatkan acak di lapangan bujur sangkar bersisi $1$ km. Jarak minimum $0$ km dan jarak maksimum $\sqrt{2} \approx 1{,}4142$ km. Latihan: nyatakan rentang dan skala bila sisi lapangan $5$ km ($[0; 7{,}0711]$ km).</p>

  <h4>Batas Cakupan</h4>
  <p>Model dasar tanpa halangan atau jalur Manhattan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas jarak satu dimensi pada Bab 3 ke bidang dua dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak rata-rata cukup dihitung dari $\sqrt{(1/3)^2 + (1/3)^2} \approx 0{,}4714$.</p>

  <p><strong>Catatan:</strong> Karena fungsi akar bersifat cekung, $E[\sqrt{D^2}] \ne \sqrt{E[D^2]}$ (ketaksamaan Jensen).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung jarak rata-rata eksak dan kuadrat jarak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai eksak $E[D^2]$ secara mudah serta merujuk hasil eksak $E[D]$ melalui integrasi persegi satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan cepat $E[D^2] = E[\Delta X^2] + E[\Delta Y^2] = 1/3$.</li>
    <li>Penyajian konstanta klasik $E[D] \approx 0{,}5214$.</li>
    <li>Perbandingan terhadap $\sqrt{E[D^2]} \approx 0{,}5774$ dan tebakan naif $0{,}4714$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua titik seragam di $[0,1]^2$, nilai harapan kuadrat jarak adalah $E[D^2] = 1/6 + 1/6 = 1/3 \approx 0{,}3333$, sedangkan nilai harapan jarak eksaknya adalah $E[D] = \frac{2 + \sqrt{2} + 5\ln(1+\sqrt{2})}{15} \approx 0{,}5214$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $E[\Delta X^2] = \int_0^1 2u^2(1-u)\,du = 2(1/3 - 1/4) = 1/6$. Lalu gunakan kelinearan harapan untuk memperoleh $E[D^2] = 2(1/6) = 1/3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: $\sqrt{E[D^2]} = 1/\sqrt{3} \approx 0{,}5774$, sedangkan $E[D] \approx 0{,}5214$ sehingga varian $\mathrm{Var}(D) = E[D^2] - (E[D])^2 \approx 0{,}3333 - 0{,}2719 = 0{,}0615$ (simpangan baku $\approx 0{,}2479$). Latihan: skalakan $E[D]$ dan $\mathrm{SD}(D)$ untuk persegi bersisi $10$ km ($5{,}214$ km dan $2{,}479$ km).</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil integral eksak empat lipat dikutip bersih tanpa menurunkan setiap substitusi trigonometri.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan dengan tegas ketaksamaan Jensen $E[D] \lt \sqrt{E[D^2]}$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $E[D]$ dengan akar dari $E[D^2]$ ($0{,}5774$).</p>

  <p><strong>Catatan:</strong> Jarak rata-rata Manhattan $E[\Delta X + \Delta Y] = 2/3 \approx 0{,}6667$ selalu lebih besar dari Euclidean $0{,}5214$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan perbandingan metrik jarak dan peluang ambang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan distribusi jarak Euclidean terhadap jarak Manhattan dan mengevaluasi peluang jarak kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $0{,}5214$ (Euclidean) vs $0{,}6667$ (Manhattan) vs $0{,}3333$ (ruas 1D).</li>
    <li>Evaluasi aproksimasi peluang jarak sangat dekat ($D \le r$).</li>
    <li>Implikasi bagi perencanaan jangkauan jaringan dan logistik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sisi lapangan $1$, untuk ambang radius sangat kecil $r \ll 1$, efek tepi dapat diabaikan sehingga $P(D \le r) \approx \pi r^2$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan: bila metrik jalan berbentuk kisi kota, kalikan perkiraan jarak lurus dengan faktor rata-rata $0{,}6667/0{,}5214 \approx 1{,}2786$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk radius komunikasi $r=0{,}1$ km pada lapangan $1\times 1$ km, taksiran kasar peluang dua sensor langsung terhubung adalah $\pi(0{,}1)^2 \approx 0{,}0314$ (nilai eksak sedikit lebih kecil akibat efek tepi persegi). Latihan: bandingkan jarak Manhattan $2/3$ dengan jarak Euclidean $0{,}5214$ pada lapangan $3\times 3$ km ($2{,}000$ km vs $1{,}564$ km).</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi interior untuk radius kecil dan perbandingan nilai rata-rata.</p>

  <h4>Keterkaitan</h4>
  <p>Menyintesis hasil Bab 2, Bab 3, dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor jarak Manhattan $\sqrt{2} \approx 1{,}4142$ untuk semua pasangan titik tanpa menyadari itu hanya batas terburuk.</p>

  <p><strong>Catatan:</strong> Rata-rata rasio jarak kisi terhadap garis lurus lebih dekat ke $1{,}28$, bukan $1{,}41$.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas berbasis angka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis ringkasan eksekutif satu paragraf yang menyajikan temuan jarak rata-rata, sebaran, dan rekomendasi radius jangkauan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan: metrik utama, sebaran, perbandingan, dan batasan.</li>
    <li>Penyajian angka konsisten dengan satuan lapangan.</li>
    <li>Kejelasan asumsi sebaran seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kajian kasus yang baik memadukan konstanta teoritis eksak dengan interpretasi operasional yang dapat langsung dipakai pengambil keputusan (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan: $E[D]$, $\mathrm{SD}(D)$, rentang $[0, L\sqrt{2}]$, serta perbandingan metrik lurus vs kisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh laporan: pada area layanan $10\times 10$ km, rata-rata jarak lurus dua titik acak adalah $5{,}21$ km (simpangan baku $2{,}48$ km), sehingga rata-rata jarak tempuh jalan kisi sekitar $6{,}67$ km. Untuk jangkauan sensor $1$ km, peluang koneksi langsung antar dua titik acak hanya sekitar $3\%$. Latihan: susun laporan serupa untuk area $2\times 2$ km.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan teknis tanpa pembahasan biaya infrastruktur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model pelaporan untuk studi kasus kuantitatif di bidang lain.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyampaikan rata-rata tanpa menyebutkan simpangan baku atau batas maksimum.</p>

  <p><strong>Catatan:</strong> Rentang maksimum $L\sqrt{2}$ penting agar perencana siap menghadapi skenario jarak terjauh.</p>
  </details>

  <details>
  <summary><h3>E. Audit akhir seluruh metrik kajian kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan cek silang aritmetika antara $E[D]$, $E[D^2]$, $\mathrm{Var}(D)$, dan batas ketaksamaan jarak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konfirmasi $E[D] \le \sqrt{E[D^2]}$.</li>
    <li>Verifikasi $E[D_{\text{Manhattan}}] \ge E[D_{\text{Euclidean}}]$.</li>
    <li>Uji skala dimensi saat sisi lapangan diganti $L$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara deterministik untuk setiap pasangan titik berlaku $D \le \Delta X + \Delta Y \le \sqrt{2}\,D$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga ketaksamaan wajib: $0{,}3333 \lt 0{,}5214 \lt 0{,}5774 \lt 0{,}6667 \lt 1{,}4142$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa $\sqrt{2}\times 0{,}5214 \approx 0{,}7374 \ge 0{,}6667$ (terpenuhi). Cek varian: $0{,}3333 - 0{,}5214^2 = 0{,}0615 \gt 0$. Latihan: periksa apakah semua ketaksamaan tetap terjaga bila $L=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit konsistensi akhir sebelum beralih ke dimensi tiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan dua dimensi sebelum masuk ke Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengkuadratkan $E[D]$ ketika menghitung varian jarak.</p>

  <p><strong>Catatan:</strong> Penskalaan persegi ke sisi $L$ mengalikan $E[D]$ dengan $L$ dan varian dengan $L^2$.</p>
  </details>

<p><strong>Catatan:</strong> Jarak rata-rata dua titik acak di dalam persegi satuan kira-kira $0{,}5214$, lebih besar daripada jarak rata-rata pada ruas satuan ($0{,}3333$).</p>
</details>

<details>
<summary><h2>Bab 19: Peluang geometris pada ruang tiga dimensi</h2></summary>

<p><em>Konteks bab:</em> Bab penutup ini memperluas peluang geometris dari panjang dan luas menuju nisbah volume pada bangun ruang tiga dimensi seperti bola, kubus, dan kulit bola.</p>

  <details>
  <summary><h3>A. Volume sebagai nisbah peluang ruang tiga dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus peluang geometris untuk titik acak seragam di dalam bangun ruang berhingga volumenya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ukuran panjang/luas menjadi volume $\mathrm{Vol}(A)/\mathrm{Vol}(\Omega)$.</li>
    <li>Perbandingan rasio bola dalam kubus ($\pi/6$) terhadap lingkaran dalam persegi ($\pi/4$).</li>
    <li>Perbandingan kubus dalam bola ($2/(\pi\sqrt{3})$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang sampel tiga dimensi $\Omega \subset \mathbb{R}^3$ dengan volume $0 \lt \mathrm{Vol}(\Omega) \lt \infty$ dan pemilihan seragam volume, $P(A) = \mathrm{Vol}(A)/\mathrm{Vol}(\Omega)$ (Ross, 2019; Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) nyatakan kedua volume dalam satu parameter skala $R$ atau $s$; (2) sederhanakan hingga $R^3$ atau $s^3$ hilang; (3) periksa $0 \le P \le 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berjari-jari $R$ di dalam kubus bersisi $2R$ memberi $P = \frac{\frac{4}{3}\pi R^3}{8R^3} = \pi/6 \approx 0{,}5236$. Sebaliknya, kubus bersisi $2R/\sqrt{3}$ di dalam bola memberi $P = \frac{8/(3\sqrt{3})}{4\pi/3} = \frac{2}{\pi\sqrt{3}} \approx 0{,}3676$. Latihan: hitung peluang titik di dalam silinder berjari-jari $R$ tinggi $2R$ jatuh di dalam bola berjari-jari $R$ ($2/3 \approx 0{,}6667$).</p>

  <h4>Batas Cakupan</h4>
  <p>Bangun ruang Euclidean tiga dimensi sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi seluruh konsep Bab 1–2 dan Bab 11 ke dimensi $d=3$.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rasio luas $\pi/4 \approx 0{,}7854$ untuk masalah bola di dalam kubus.</p>

  <p><strong>Catatan:</strong> Seiring bertambahnya dimensi, ruang sudut di luar bola semakin mendominasi kubus.</p>
  </details>

  <details>
  <summary><h3>B. Titik acak di dalam bola dan distribusi jarak radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan fungsi distribusi kumulatif (CDF) dan nilai harapan jarak titik ke pusat di dalam sebuah bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $F_r(x) = (x/R)^3$ dari rasio volume bola dalam.</li>
    <li>Penurunan PDF $f_r(x) = 3x^2/R^3$.</li>
    <li>Perhitungan jarak rata-rata $E[r] = 3R/4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk titik acak seragam di dalam bola berjari-jari $R$, jarak radial ke pusat $r$ memenuhi $P(r \le x) = (x/R)^3$ untuk $0 \le x \le R$ dengan kepadatan $f_r(x) = 3x^2/R^3$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai harapan: $E[r] = \int_0^R x \cdot \frac{3x^2}{R^3}\,dx = \frac{3}{4}R = 0{,}7500\,R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bola berjari-jari $R=10$ cm, peluang jatuh di dalam separuh jari-jari ($r\le 5$) hanya $(5/10)^3 = 1/8 = 0{,}1250$, sedangkan peluang jatuh di kulit terluar ($r\ge 8$) mencapai $1 - (8/10)^3 = 0{,}4880$. Jarak rata-rata ke pusat adalah $7{,}5$ cm. Latihan: cari jari-jari median bola $R=10$ ($10 \cdot 0{,}5^{1/3} \approx 7{,}9370$ cm).</p>

  <h4>Batas Cakupan</h4>
  <p>Keseragaman volume penuh di dalam bola padat.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan efek pangkat tiga dibandingkan cakram 2D ($E[r]=2R/3$).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak rata-rata titik di dalam bola ke pusat adalah $R/2 = 0{,}50\,R$.</p>

  <p><strong>Catatan:</strong> Hampir separuh volume bola $R=10$ berada hanya pada lapisan luar setebal $2$ cm ($8 \le r \le 10$).</p>
  </details>

  <details>
  <summary><h3>C. Audit nisbah volume dan pemeriksaan kulit bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi normalisasi PDF radial serta kekekalan jumlah seluruh lapisan kulit bola konsentris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji integral $\int_0^R f_r(x)\,dx = 1$.</li>
    <li>Pemeriksaan jumlah peluang tiga kulit bola saling lepas.</li>
    <li>Cek batas $x=0$ dan $x=R$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan kulit bola di antara jari-jari $r_1$ dan $r_2$ ($0 \le r_1 \le r_2 \le R$) memiliki peluang $(r_2^3 - r_1^3)/R^3$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) pastikan jumlah seluruh selisih pangkat tiga sama dengan $R^3$; (2) periksa $F_r(0)=0$ dan $F_r(R)=1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: partisi bola $R=10$ menjadi $[0,5]$, $(5,8]$, dan $(8,10]$ memberi peluang $0{,}1250$, $0{,}3870$, dan $0{,}4880$; jumlahnya tepat $1{,}0000$. Latihan: audit partisi menjadi dua selang sama tebal $[0,5]$ dan $(5,10]$ ($0{,}1250$ dan $0{,}8750$).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi lapisan konsentris tiga dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas audit cincin 2D pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memangkat-tigakan batas jari-jari dalam sebelum mengurangkannya.</p>

  <p><strong>Catatan:</strong> Lapisan paling luar selalu memuat porsi volume terbesar.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan lintas dimensi 1D, 2D, dan 3D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun sintesis perilaku jarak radial dan rasio bola-kubus dari dimensi satu hingga tiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabulasi $E[r]/R$ untuk $d=1, 2, 3$.</li>
    <li>Tabulasi rasio bola terhadap kubus pembungkus.</li>
    <li>Penjelasan intuitif konsentrasi volume di dekat permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bola satuan berdimensi $d$, jarak rata-rata titik ke pusat memenuhi rumus umum $E[r] = \frac{d}{d+1}R$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi untuk $d=1$ ($1/2=0{,}5000$), $d=2$ ($2/3\approx 0{,}6667$), dan $d=3$ ($3/4=0{,}7500$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang titik jatuh di dalam separuh jari-jari ($r \le 0{,}5R$) turun drastis dari $0{,}5000$ ($d=1$), menjadi $0{,}2500$ ($d=2$), lalu $0{,}1250$ ($d=3$). Latihan: hitung rasio volume tersebut pada hipersfera dimensi $d=4$ ($0{,}0625$).</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi pola aljabar sederhana tanpa menurunkan fungsi Gamma penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup buku dengan pandangan luas menuju probabilitas berdimensi tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap intuisi satu dimensi tentang bagian 'tengah' tetap berlaku pada ruang tiga dimensi.</p>

  <p><strong>Catatan:</strong> Dalam ruang 3D, hampir semua bagian 'tengah' jauh lebih kecil dari lapisan tepi.</p>
  </details>

  <details>
  <summary><h3>E. Pencatatan batas daerah pada benda ruang kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum batasan koordinat standar untuk kerucut, silinder, dan setengah bola sebagai referensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan rumus volume pokok kerucut, silinder, dan bola.</li>
    <li>Pengecekan keselarasan tinggi dan jari-jari.</li>
    <li>Syarat agar daerah sasaran tidak menembus batas ruang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan antara kerucut ($1/3 \pi R^2 h$), bola ($4/3 \pi R^3$), dan silinder ($\pi R^2 h$) dengan $h=2R$ menghasilkan rasio volume yang rapi $1 : 2 : 3$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio Archimedes: bila tinggi $h=2R$, maka $\mathrm{Vol}(\text{kerucut}) = \frac{1}{3}\mathrm{Vol}(\text{silinder})$ dan $\mathrm{Vol}(\text{bola}) = \frac{2}{3}\mathrm{Vol}(\text{silinder})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang titik acak di dalam silinder ($h=2R$) jatuh di dalam kerucut yang bertumpu pada alasnya adalah $1/3 \approx 0{,}3333$, sedangkan jatuh di dalam bola dalam silinder adalah $2/3 \approx 0{,}6667$. Latihan: hitung peluang titik di dalam kubus jatuh di luar bola dalam kubus ($1-\pi/6 \approx 0{,}4764$).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan rumus volume baku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel referensi Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar rumus volume kerucut dengan setengah volume silinder.</p>

  <p><strong>Catatan:</strong> Rasio $1:2:3$ Archimedes adalah alat cek ingatan yang sangat kuat.</p>
  </details>

  <details>
  <summary><h3>F. Audit ruang sampel penutup seri peluang geometris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan tinjauan penutup terhadap seluruh keterampilan mulai dari ruang 1D, 2D, Bertrand, eksperimen tak hingga, hingga 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist penguasaan konsep utama di ke-19 bab.</li>
    <li>Verifikasi keterkaitan menuju cabang Proses Stokastik Diskret.</li>
    <li>Ringkasan aturan emas pemodelan ruang kontinu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit akhir memastikan seluruh prinsip dasar peluang geometris—domain $\Omega$, keseragaman parameter, ketepatan dimensi $d$, dan verifikasi batas—telah terkuasai secara utuh (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa akhir: (1) definisikan mekanisme acak; (2) cocokkan dimensi satuan; (3) uji batas ekstrem; (4) verifikasi dengan komplemen atau simulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum berpindah ke Buku 23 (Rantai Markov), pembaca mampu membedakan kapan masalah membutuhkan nisbah panjang, luas, volume, atau deret geometri tak hingga. Latihan: pilih metode yang tepat untuk soal 'titik di dalam kubus berjarak kurang dari $R$ dari titik sudut'.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup komprehensif Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani selesainya Rumpun 04 menuju Rumpun 05 (Proses Stokastik Diskret).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peluang geometris berhenti di bidang datar tanpa menyadari keterkaitannya dengan dimensi tinggi.</p>

  <p><strong>Catatan:</strong> Kedisiplinan memeriksa dimensi dan asumsi keseragaman adalah bekal terpenting dari buku ini.</p>
  </details>

<p><strong>Catatan:</strong> Pada ruang tiga dimensi, faktor penskalaan berpangkat tiga membuat sebagian besar volume terkonsentrasi di dekat permukaan luar.</p>
</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific.</li>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC.</li>
  <li>Feller, W. (1968). <em>An Introduction to Probability Theory and Its Applications</em> (Vol. 1, 3rd ed.). Wiley.</li>
  <li>Grinstead, C. M., &amp; Snell, J. L. (2012). <em>Introduction to Probability</em> (2nd rev. ed.). American Mathematical Society.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (10th ed.). Pearson.</li>
</ul>
