<h1>Reduksi Orde dan Metode Koefisien Variasi Parametrik</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas secara operasional metode reduksi orde (d'Alembert) dan metode variasi parameter (Lagrange) untuk membangun solusi kedua, melengkapi himpunan dasar solusi, serta mencari solusi khusus persamaan diferensial biasa linier tak homogen orde dua hingga orde tinggi pada interval terbuka $I$. Termasuk di dalamnya penurunan rumus Wronski, aturan Cramer, fungsi Green kausal untuk pemilihan batas integrasi, pemaksa tak standar yang di luar jangkauan koefisien tak tentu, serta strategi gabungan reduksi orde dan variasi parameter. Teori dasar ruang solusi dan Wronskian telah dibahas pada Buku 04; persamaan Cauchy-Euler penuh dan koefisien variabel khusus menjadi milik Buku 06; fenomena resonansi dan pembebanan frekuensi kritis menjadi milik Buku 07.</p>

<p><strong>Rujukan Utama:</strong> [S1] Boyce, DiPrima, &amp; Meade (2021); [S2] Zill (2018); [S3] Coddington &amp; Levinson (1984). Daftar pustaka lengkap disajikan pada bagian akhir berkas.</p>

<details>
<summary><h2>Bab 1: Motivasi dan Kerangka Metode Reduksi Orde</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menjelaskan kapan metode reduksi orde dibutuhkan, bagaimana satu solusi diketahui membuka struktur persamaan tereduksi, serta syarat domain tempat metode ini sah bekerja.</p>
  <details>
  <summary><h3>A. Posisi Reduksi Orde di Antara Metode Solusi Linier</h3></summary>
  <p><strong>Catatan:</strong> Memetakan peran reduksi orde ketika akar karakteristik berulang atau koefisien variabel menghalangi tebakan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan dan keterbatasan metode reduksi orde dibanding metode koefisien konstan dan metode deret [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Masalah mencari solusi kedua $y_2$ bila satu solusi $y_1$ sudah diketahui; aplikasi pada koefisien variabel (Legendre, Bessel, Hermite); aplikasi pada akar kembar koefisien konstan; pembedaan terhadap metode variasi parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi orde (metode d'Alembert) adalah teknik substitusi $y(x) = u(x) y_1(x)$ yang menurunkan persamaan diferensial linier orde $n$ menjadi persamaan orde $n-1$ dalam variabel $v = u'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan dalam bentuk baku $y^{(n)} + \sum_{k=0}^{n-1} p_k(x) y^{(k)} = f(x)$. 2. Pastikan satu solusi homogen tak nol $y_1(x)$ telah diketahui. 3. Pilih subinterval $J \subseteq I$ tempat $y_1(x) \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan Legendre orde satu $(1-x^2)y'' - 2xy' + 2y = 0$, solusi polinomial $y_1 = x$ mudah ditebak, sedangkan solusi kedua yang memuat logaritma ditemukan lewat reduksi orde. Latihan: identifikasi tiga persamaan koefisien variabel orde dua di buku teks yang salah satu solusinya berupa polinomial sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu menemukan solusi pertama $y_1$ dari nol; minimal satu solusi homogen wajib diketahui atau dapat ditebak.</p>
  <h4>Keterkaitan</h4><p>Berangkat langsung dari teori HDS di Buku 04 dan menjadi pengantar bagi teknik operasional Bab 2 dan 3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan reduksi orde dengan memakai solusi khusus tak homogen $y_p$ sebagai pengganti $y_1$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Awal bagi Solusi Pertama y_1</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat ketaknolan dan verifikasi substitusi yang wajib dilakukan sebelum memulai reduksi orde.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit kelayakan kandidat fungsi $y_1(x)$ sebagai benih reduksi orde pada subinterval $J$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Uji substitusi $L[y_1]=0$; syarat $y_1 \in C^n(I)$ dan $y_1 \not\equiv 0$; identifikasi titik nol $y_1(x_z)=0$ yang memotong interval $I$ menjadi subinterval aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat $y_1$ layak untuk reduksi orde pada $J \subseteq I$ apabila $L[y_1](x) = 0$ dan $y_1(x) \neq 0$ untuk seluruh $x \in J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $y_1', \dots, y_1^{(n)}$. 2. Substitusi ke $L[y_1]$ dan pastikan hasilnya identik nol pada $I$. 3. Cari semua akar real $y_1(x)=0$ serta titik singular $p_k(x)$. 4. Pilih satu komponen interval terbuka $J$ tanpa keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + 4y = 0$ dengan $y_1 = \sin(2x)$, akar $y_1$ berada di $x = k\pi/2$. Pada $J = (0, \pi/2)$, $y_1$ selalu positif dan aman dipakai reduksi orde. Latihan: uji kelayakan $y_1 = e^{-x^2}$ untuk $y'' + 2xy' + 2y = 0$ pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perluasan solusi melintasi titik nol $y_1(x_z)=0$ dirinci pada Bab 16 dan 17.</p>
  <h4>Keterkaitan</h4><p>Menyambung syarat regularitas domain dari Buku 04 Bab 1 dan 2.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengerjakan substitusi tanpa memeriksa apakah $y_1$ benar solusi homogen sehingga suku $u$ tidak mau lenyap.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Substitusi u(x) y_1(x) Meluruhkan Suku Orde Nol</h3></summary>
  <p><strong>Catatan:</strong> Membedah mekanisme aljabar yang membuat koefisien $u(x)$ otomatis sama dengan $L[y_1]=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara struktural bahwa substitusi $y = u y_1$ selalu menghilangkan variabel $u$ tanpa turunannya pada persamaan homogen [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Penguraian turunan menggunakan aturan Leibniz; isolasi suku yang tidak memuat turunan $u$ (yakni $u \cdot L[y_1]$); konsekuensi penurunan orde efektif menjadi $n-1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y = u y_1$, berlaku identitas operator $L[u y_1] = u L[y_1] + \sum_{j=1}^n Q_j(x) u^{(j)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan $y^{(k)} = \sum_{j=0}^k \binom{k}{j} u^{(j)} y_1^{(k-j)}$. 2. Kumpulkan seluruh suku dengan $j=0$: hasilnya tepat $u \cdot L[y_1]$. 3. Karena $L[y_1]=0$, sisa ekspresi hanya memuat $u', u'', \dots, u^{(n)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + p y' + q y = 0$, suku $j=0$ adalah $u(y_1'' + py_1' + qy_1) = 0$. Tersisa $y_1 u'' + (2y_1' + py_1)u' = 0$. Latihan: hitung koefisien $Q_1(x)$ dan $Q_2(x)$ untuk persamaan orde dua umum tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pada persamaan nonlinier (misalnya $y'' + y^2 = 0$), substitusi $y = u y_1$ tidak lagi menghilangkan suku $u$ karena kemunculan $u^2 y_1^2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti inti yang mendasari seluruh perhitungan Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira reduksi orde juga otomatis berlaku untuk persamaan diferensial nonlinier.</p>
  </details>
  <details>
  <summary><h3>D. Menangkap Kesalahan Dini Lewat Uji Pembatalan Suku u</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan hilangnya suku $u$ sebagai mekanisme verifikasi otomatis selama pengerjaan manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pembatalan koefisien $u$ untuk mendeteksi kesalahan aljabar atau turunan sebelum melangkah ke integrasi [S2].</p>
  <h4>Poin bahasan</h4><p>Penyebab umum suku $u$ gagal hilang: (a) salah turunan $y_1$, (b) salah tanda pada $p_k(x)$, (c) $y_1$ bukan solusi homogen; protokol pemeriksaan ulang cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pembatalan adalah verifikasi bahwa koefisien total $u(x)$ identik nol pada $J$ setelah substitusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setelah menyusun ekspresi dalam $u, u', \dots, u^{(n)}$, pisahkan semua suku yang mengandung $u$ murni. 2. Sederhanakan jumlahnya. 3. Jika tidak nol, periksa kembali turunan Leibniz dari atas sebelum mengintegrasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = 0$ dengan $y_1 = x$, substitusi $y=ux$ memberi $x^2(u''x + 2u') - 2x(u'x + u) + 2(ux) = x^3 u'' + (2x^2-2x^2)u' + (-2x+2x)u = x^3 u''$. Koefisien $u$ nol sempurna! Latihan: diagnosis kesalahan jika substitusi pada $y''-y=0$ dengan $y_1=e^x$ menyisakan suku $2ue^x$.</p>
  <h4>Batas Cakupan</h4><p>Pada persamaan tak homogen, suku bebas $f(x)$ memang tetap tersisa; yang wajib batal hanya koefisien dari $u(x)$.</p>
  <h4>Keterkaitan</h4><p>Membekali pembaca kebiasaan verifikasi mandiri untuk latihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan menghapus suku $u$ yang tersisa tanpa mencari sumber kesalahan hitung di baris sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Awal Menuju Variasi Parameter</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan benang merah filosofis antara mengganti konstanta $c$ pada $c y_1$ menjadi fungsi $u(x)$ dengan mengganti $(c_1, \dots, c_n)$ menjadi $(u_1(x), \dots, u_n(x))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan asumsi ansatz reduksi orde dan variasi parameter secara konseptual [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ansatz $y = u(x) y_1(x)$ (1 fungsi bebas, untuk melengkapi HDS atau sekaligus mencari $y_p$); ansatz $y = \sum u_j(x) y_j(x)$ ($n$ fungsi bebas dengan $n-1$ syarat tambahan); perbandingan jumlah integrasi yang dibutuhkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua metode termasuk keluarga 'pengubahan konstanta menjadi fungsi': reduksi orde memvariasikan satu konstanta, variasi parameter memvariasikan seluruh $n$ konstanta HDS.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan reduksi orde bila hanya diketahui $1$ solusi homogen $y_1$. 2. Gunakan variasi parameter bila seluruh HDS $\{y_1, \dots, y_n\}$ sudah tersedia dan persamaan tak homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \sec x$, karena HDS $\{\cos x, \sin x\}$ langsung diketahui, variasi parameter langsung menghasilkan $y_p$ dalam dua integral sederhana tanpa melalui orde satu tereduksi. Latihan: tentukan metode mana yang paling ringkas untuk (a) $xy'' - (x+1)y' + y = 0$ ($y_1=e^x$), dan (b) $y'' + 4y = \tan(2x)$.</p>
  <h4>Batas Cakupan</h4><p>Rincian penurunan rumus Lagrange dibahas penuh mulai Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Paruh Pertama buku (Bab 1 sampai 3) dengan Paruh Kedua (Bab 4 sampai 11).</p>
  <h4>Kesalahan umum</h4><p>Memakai reduksi orde berulang pada persamaan koefisien konstan tak homogen padahal HDS sudah tersedia lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Substitusi Menurunkan Orde untuk Persamaan Orde Dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tuntas prosedur praktis reduksi orde untuk persamaan linier orde dua homogen dan tak homogen, baik lewat integrasi langsung $v=u'$ maupun rumus tertutup Abel.</p>
  <details>
  <summary><h3>A. Algoritma Lengkap Reduksi Orde Homogen Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan langkah demi langkah tanpa lompatan dari substitusi hingga penulisan HDS baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi reduksi orde pada persamaan linier homogen orde dua dan mendapatkan solusi kedua bebas linier $y_2$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $y = u y_1$; penetapan $v = u'$; penyelesaian persamaan terpisah $v' + (2y_1'/y_1 + p)v = 0$; pembuangan konstanta integrasi kedua $c_2$ yang hanya menduplikasi $y_1$; penetapan $c_1=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi kedua baku hasil reduksi orde dua: $y_2(x) = y_1(x) \int \frac{e^{-\int p(t)\,dt}}{[y_1(x)]^2}\,dx$ pada $J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Normalkan ke $y'' + p(x)y' + q(x)y = 0$. 2. Substitusi $y=uy_1$ atau gunakan rumus langsung untuk $v = e^{-\int p\,dx}/y_1^2$. 3. Integrasikan $u = \int v\,dx$ (pilih konstanta integrasi nol). 4. Bentuk $y_2 = u y_1$ dan cek kebebasan linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 3xy' + 4y = 0$ ($x \gt 0$) dengan $y_1 = x^2$, normalisasi memberi $p(x) = -3/x$. Maka $e^{-\int p\,dx} = e^{3\ln x} = x^3$, sehingga $v = x^3 / x^4 = 1/x$. Integrasi memberi $u = \ln x$, jadi $y_2 = x^2 \ln x$. Latihan: cari $y_2$ untuk $y'' - 6y' + 9y = 0$ dari $y_1 = e^{3x}$.</p>
  <h4>Batas Cakupan</h4><p>Pada $y_2 = u y_1$, konstanta aditif dalam $u$ hanya menghasilkan $K y_1$ dan dapat dibuang untuk memperoleh elemen HDS yang ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyambung mekanisme Bab 1C ke bentuk rumus operasional Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalkan koefisien $a_2(x)$ menjadi $1$ sebelum memasukkan $p(x)$ ke dalam faktor $e^{-\int p\,dx}$.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Faktor Integrasi dan Penyederhanaan Logaritma</h3></summary>
  <p><strong>Catatan:</strong> Merapikan tanda nilai mutlak dan konstanta dalam eksponen logaritma agar bentuk $v(x)$ bebas galat tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi $\exp(-\int p(x)\,dx)$ dan faktor $y_1^2$ tanpa kesalahan tanda atau domain [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $e^{k\ln|g(x)|} = |g(x)|^k$; penghapusan nilai mutlak pada subinterval $J$ dengan tanda tetap; penyederhanaan pecahan rasional sebelum mengintegrasikan $v$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada subinterval terhubung $J$ tempat $g(x) \neq 0$, $|g(x)|^k = (\pm 1)^k [g(x)]^k$ yang konstanta tandanya dapat diserap ke $c_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $\int p(x)\,dx$ tanpa menambahkan konstanta. 2. Gunakan sifat $e^{a+b} = e^a e^b$ dan $e^{k\ln|x|} = |x|^k$. 3. Pada $J$ bertanda tetap, buang tanda mutlak (serap tanda minus bila perlu ke konstanta bebas). 4. Sederhanakan $v = e^{-\int p}/y_1^2$ semaksimal mungkin sebelum diintegrasikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $(1-x^2)y'' - 2xy' + 2y = 0$ ($|x| \lt 1$) dengan $y_1=x$, $p(x) = \frac{-2x}{1-x^2}$, sehingga $-\int p\,dx = -\ln(1-x^2)$ dan $e^{-\int p} = \frac{1}{1-x^2}$. Maka $v = \frac{1}{x^2(1-x^2)} = \frac{1}{x^2} + \frac{1}{1-x^2}$. Integrasi memberi $u = -\frac{1}{x} + \frac{1}{2}\ln\frac{1+x}{1-x}$ sehingga $y_2 = \frac{x}{2}\ln\frac{1+x}{1-x} - 1$. Latihan: sederhanakan $e^{-\int p}/y_1^2$ untuk $x y'' + (1-x)y' - y = 0$ ($x \gt 0$) dengan $y_1 = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Jika integral $u = \int v\,dx$ tidak elementer (seperti $\int \frac{e^{-x^2}}{x^2}\,dx$), nyatakan $y_2$ dalam bentuk integral tentu dari $x_0$ ke $x$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi kasus integral tak elementer di Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada $p(x) = -2x/(1-x^2)$ sehingga mendapat $(1-x^2)$ alih-alih $1/(1-x^2)$.</p>
  </details>
  <details>
  <summary><h3>C. Representasi Integral Tentu saat Antiturunan Tak Elementer</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan solusi kedua sah secara analitik menggunakan Teorema Dasar Kalkulus bila antiturunan $v$ tidak berbentuk fungsi elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan $y_2(x)$ dalam bentuk integral tentu $\int_{x_0}^x v(t)\,dt$ dan memverifikasi turunannya [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pemilihan batas bawah $x_0 \in J$ tempat $y_1(x_0) \neq 0$; pembedaan variabel integrasi semu $t$ dari batas atas $x$; aplikasi Teorema Dasar Kalkulus untuk menghitung $y_2'$ dan $y_2''$; jaminan $y_2(x_0)=0$ dan $y_2'(x_0) \neq 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk integral tentu solusi kedua: $y_2(x) = y_1(x) \int_{x_0}^{x} \frac{\exp\bigl(-\int_{x_0}^t p(s)\,ds\bigr)}{[y_1(t)]^2}\,dt$ dengan $x_0 \in J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $x_0 \in J$ bukan akar $y_1$ dan bukan titik singular $p$. 2. Tulis integral dengan variabel semu $t$ (dan $s$ untuk integral dalam). 3. Periksa langsung $y_2(x_0) = 0$ dan $y_2'(x_0) = 1/y_1(x_0) \neq 0$, sehingga $W(y_1, y_2)(x_0) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + 2xy' + 2y = 0$ dengan $y_1 = e^{-x^2}$, $p(x)=2x$, maka $e^{-\int_0^t 2s\,ds} = e^{-t^2}$. Didapat $v(t) = e^{-t^2}/e^{-2t^2} = e^{t^2}$, yang tak elementer. Solusi kedua eksak: $y_2(x) = e^{-x^2}\int_0^x e^{t^2}\,dt$ (fungsi Dawson hingga pengali!). Latihan: tulis solusi kedua eksak dalam bentuk integral tentu untuk $x^2 y'' + x(x-1)y' - (x-1)y = 0$ ($x \gt 0$) dari $y_1 = x$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi numerik integral tak elementer seperti fungsi error atau Dawson berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung gagasan batas integrasi yang akan digunakan kembali pada Bab 8 (fungsi Green kausal).</p>
  <h4>Kesalahan umum</h4><p>Menukar variabel batas atas dan variabel integrasi semu, misalnya menulis $\int_0^x e^{x^2}\,dx$.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi Orde Tak Homogen Orde Dua Sekaligus Mencari y_p</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan substitusi $y = u y_1$ pada $y'' + py' + qy = f(x)$ untuk mendapatkan solusi umum penuh dalam satu alur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan linier tak homogen orde dua secara utuh bila satu solusi homogen $y_1$ diketahui [S2].</p>
  <h4>Poin bahasan</h4><p>Bentuk tereduksi $y_1 v' + (2y_1' + py_1)v = f(x)$; normalisasi ke $v' + (2y_1'/y_1 + p)v = f/y_1$; faktor pengintegralan $\mu(x) = y_1^2 e^{\int p\,dx}$; integrasi dua tahap untuk memperoleh $u$ lalu $y = u y_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y'' + py' + qy = f(x)$ dengan $y_1$ solusi homogen tak nol, berlaku $(\mu v)' = \mu \frac{f}{y_1} = y_1 e^{\int p\,dx} f(x)$, dengan $\mu = y_1^2 e^{\int p\,dx}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan sudah bentuk baku. 2. Hitung $I_p(x) = e^{\int p(x)\,dx}$. 3. Tulis $(y_1^2 I_p v)' = y_1 I_p f$. 4. Integrasikan: $v = \frac{1}{y_1^2 I_p}\bigl(\int y_1 I_p f\,dx + c_1\bigr)$. 5. Integrasikan lagi $u = \int v\,dx + c_2$ dan kalikan $y_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y' - 2y = 6e^{2x}$ dengan $y_1 = e^{2x}$ ($p=-1$), $I_p = e^{-x}$. Didapat $(e^{3x} v)' = e^{2x} e^{-x} (6e^{2x}) = 6e^{3x} \implies e^{3x} v = 2e^{3x} + c_1 \implies v = 2 + c_1 e^{-3x}$. Integrasi: $u = 2x - \frac{c_1}{3}e^{-3x} + c_2$, sehingga $y = 2x e^{2x} + \tilde{c}_1 e^{-x} + c_2 e^{2x}$. Latihan: selesaikan $x^2 y'' - 2xy' + 2y = x^4$ ($x \gt 0$) memakai $y_1 = x$.</p>
  <h4>Batas Cakupan</h4><p>Pada soal dengan dua konstanta integrasi ($c_1, c_2$), keduanya wajib dipertahankan agar memperoleh solusi umum lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 17 (gabungan reduksi orde dan variasi parameter).</p>
  <h4>Kesalahan umum</h4><p>Membuang konstanta integrasi $c_1$ atau $c_2$ saat mengerjakan persamaan tak homogen sehingga solusi homogen hilang.</p>
  </details>
  <details>
  <summary><h3>E. Kasus Khusus Persamaan Tanpa Suku y atau Tanpa Variabel x</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua bentuk klasik reduksi orde tanpa perlu mengetahui $y_1$ terlebih dulu (sebagai jembatan sejarah menuju reduksi linier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan reduksi orde linier ($y = u y_1$) dari reduksi orde otonom ($p = y'$) dan tanpa-$y$ ($v = y'$) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bentuk tanpa $y$: $F(x, y', y'') = 0$ disubstitusi $v = y', v' = y''$; bentuk otonom tanpa $x$: $F(y, y', y'') = 0$ disubstitusi $v = y', y'' = v\frac{dv}{dy}$; perbandingan domain keberlakuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk persamaan linier tanpa suku $y$, yakni $y'' + p(x)y' = f(x)$, $y_1 = 1$ selalu merupakan solusi homogen sehingga $v = y'$ langsung merupakan kasus khusus reduksi orde.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika suku $y$ tidak ada, set $v = y', v' = y''$ dan selesaikan linier orde satu untuk $v$, lalu integrasikan $y = \int v\,dx$. 2. Jika variabel $x$ tidak ada (otonom), gunakan $y'' = v\,dv/dy$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x y'' + 2y' = 4x^2$ ($x \gt 0$), tetapkan $v = y'$ sehingga $v' + \frac{2}{x}v = 4x$. Dengan faktor $\mu = x^2$, $(x^2 v)' = 4x^3 \implies v = x^2 + c_1 x^{-2} \implies y = \frac{1}{3}x^3 - c_1 x^{-1} + c_2$. Latihan: selesaikan $y'' - \tanh(x)y' = 0$ dengan $v = y'$.</p>
  <h4>Batas Cakupan</h4><p>Reduksi otonom $v\,dv/dy$ pada persamaan nonlinier dibahas mendalam di rumpun 01 dan sistem otonom bidang fase (rumpun 06).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan pandangan utuh reduksi orde dua sebelum naik ke orde tinggi di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan substitusi $v\,dv/dy$ pada persamaan yang masih memuat variabel bebas $x$ secara eksplisit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Reduksi Orde untuk Persamaan Linier Orde Tiga dan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas reduksi orde ke persamaan orde tiga dan empat, baik ketika hanya satu solusi diketahui maupun saat dua solusi diketahui (reduksi bertahap).</p>
  <details>
  <summary><h3>A. Substitusi Leibniz untuk Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan linier orde dua dalam $v = u'$ dari persamaan linier orde tiga dengan satu solusi $y_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi persamaan linier orde tiga menjadi persamaan orde dua menggunakan $y = u y_1$ dan aturan Leibniz [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Turunan $y' = u'y_1 + u y_1'$, $y'' = u''y_1 + 2u'y_1' + u y_1''$, $y''' = u'''y_1 + 3u''y_1' + 3u'y_1'' + u y_1'''$; pengelompokan koefisien $u''', u'', u', u$; penggantian $v = u'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi $y = u y_1$ pada $y''' + p_2 y'' + p_1 y' + p_0 y = f(x)$ menghasilkan $y_1 v'' + (3y_1' + p_2 y_1)v' + (3y_1'' + 2p_2 y_1' + p_1 y_1)v = f(x)$ dengan $v = u'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $y_1', y_1'', y_1'''$. 2. Pastikan koefisien $u$ nol. 3. Susun koefisien $v'' = u'''$, $v' = u''$, dan $v = u'$. 4. Bagi dengan $y_1(x)$ untuk mendapatkan persamaan baku orde dua bagi $v$. 5. Selesaikan $v$, lalu integrasikan $u = \int v\,dx$ dan kalikan $y_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y''' - 4y'' + 5y' - 2y = 0$ dengan $y_1 = e^x$, didapat $e^x v'' + (3-4)e^x v' + (3-8+5)e^x v = 0$, yaitu $v'' - v' = 0$. Solusi: $v = c_1 + c_2 e^x \implies u = c_0 + c_1 x + c_2 e^x$. Maka $y = c_0 e^x + c_1 x e^x + c_2 e^{2x}$! Latihan: reduksi $y''' - 2y'' - y' + 2y = 0$ menjadi orde dua dengan $y_1 = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berguna bila persamaan orde dua hasil reduksi dapat diselesaikan (misalnya berkoefisien konstan atau Cauchy-Euler).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1C dan mempersiapkan studi kasus orde tiga di Bab 18 dan 20.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $3$ pada suku $3u''y_1'$ dan $3u'y_1''$ atau faktor $2$ pada $2p_2 y_1'$.</p>
  </details>
  <details>
  <summary><h3>B. Reduksi Orde Dua Tahap Bila Dua Solusi Diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan orde tiga langsung menjadi orde satu ketika dua solusi bebas linier $y_1, y_2$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan reduksi orde bertahap dua kali berturut-turut untuk menyelesaikan persamaan orde tiga hingga memperoleh $y_3$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Tahap 1: gunakan $y_1$ untuk menurunkan orde 3 ke orde 2 dalam $v = (y/y_1)'$; Tahap 2: transformasikan $y_2$ menjadi solusi $v_1 = (y_2/y_1)'$ bagi persamaan orde dua; lakukan reduksi orde dua memakai $v_1$ untuk menemukan $v_2$, lalu integrasikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\{y_1, y_2\}$ dua solusi bebas linier $L_3[y]=0$, maka $v_1 = (y_2/y_1)'$ tidak identik nol dan memenuhi persamaan orde dua tereduksi $\widetilde{L}_2[v] = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Reduksi $L_3[y]=0$ memakai $y_1$ menjadi $\widetilde{L}_2[v]=0$. 2. Hitung $v_1(x) = \frac{d}{dx}(y_2/y_1)$ (dijamin solusi $\widetilde{L}_2$). 3. Terapkan rumus Abel orde dua pada $\widetilde{L}_2[v]=0$ dengan $v_1$ untuk memperoleh $v_2$. 4. Integrasikan $u_2 = \int v_2\,dx$ dan bentuk $y_3 = y_1 u_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^3 y''' - 3x^2 y'' + 6xy' - 6y = 0$ ($x \gt 0$) diketahui $y_1 = x, y_2 = x^2$. Tahap 1 ($y=ux$): $x^4 u''' + 0 u'' + 0 u' = 0$? Cek: $y'=u'x+u$, $y''=u''x+2u'$, $y'''=u'''x+3u''$. Substitusi: $x^3(u'''x+3u'') - 3x^2(u''x+2u') + 6x(u'x+u) - 6ux = x^4 u''' = 0$! Jadi $v'' = 0$ langsung memberi $v_1 = (x^2/x)' = 1$ dan $v_2 = x \implies u_2 = x^2/2 \implies y_3 = x^3$. Latihan: ulangi proses dua tahap pada $y''' - 6y'' + 11y' - 6y = 0$ dengan $y_1=e^x, y_2=e^{2x}$.</p>
  <h4>Batas Cakupan</h4><p>Reduksi dua tahap mengharuskan $y_1 \neq 0$ dan $v_1 = (y_2/y_1)' \neq 0$ pada subinterval kerja $J$.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke penggunaan identitas Wronski pada reduksi orde tinggi (Subbab 3C).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $y_2$ mentah ke persamaan tereduksi $\widetilde{L}_2[v]=0$ tanpa menghitung $v_1 = (y_2/y_1)'$.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan Solusi Ketiga Langsung dari Wronskian (Abel Orde Tiga)</h3></summary>
  <p><strong>Catatan:</strong> Memakai $W(y_1, y_2, y) = C e^{-\int p_2\,dx}$ sebagai persamaan linier orde dua atau langsung dikombinasikan dengan sifat determinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Identitas Abel orde tiga untuk membangun hubungan langsung antara $(y_1, y_2)$ dan solusi ketiga $y_3$ [S3].</p>
  <h4>Poin bahasan</h4><p>Ekspresi $W(y_1, y_2, y_3) = e^{-\int p_2(x)\,dx}$; penyederhanaan dengan $y_3 = y_1 u$ sehingga $y_1^3 W(1, u_2, u) = y_1^3 (u_2' u'' - u_2'' u') = e^{-\int p_2}$; integrasi satu kali untuk $u' / u_2'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari identitas reduksi Wronski, $\left(\frac{u'}{u_2'}\right)' = \frac{e^{-\int p_2(x)\,dx}}{y_1^3 (u_2')^2} = \frac{e^{-\int p_2(x)\,dx}}{y_1 [W(y_1, y_2)]^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $W_{12}(x) = W(y_1, y_2)(x)$. 2. Hitung $W_3(x) = e^{-\int p_2(x)\,dx}$. 3. Selesaikan $\left(\frac{u'}{u_2'}\right)' = \frac{y_1 W_3}{W_{12}^2}$? (Verifikasi: $y_1 u_2' = W_{12}/y_1$, jadi $y_1^3 (u_2')^2 = y_1 (y_1 u_2')^2 = y_1 (W_{12}/y_1)^2 = W_{12}^2 / y_1$, maka $1/(y_1^3(u_2')^2) = y_1 / W_{12}^2$.) 4. Integrasikan dua kali untuk memperoleh $u$ lalu $y_3 = y_1 u$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y''' - 6y'' + 11y' - 6y = 0$ ($p_2=-6$), $y_1=e^x, y_2=e^{2x}$, maka $W_{12}=e^{3x}$ dan $W_3=e^{6x}$. Rumus memberi $(u'/e^x)' = \frac{e^x e^{6x}}{e^{6x}} = e^x \implies u'/e^x = e^x \implies u' = e^{2x} \implies u = \frac{1}{2}e^{2x} \implies y_3 = \frac{1}{2}e^{3x}$. Cocok sempurna! Latihan: verifikasi rumus ini untuk $y'''=0$ dengan $y_1=1, y_2=x$.</p>
  <h4>Batas Cakupan</h4><p>Rumus cepat ini membutuhkan kedua fungsi $y_1$ dan $W_{12}$ tidak bernilai nol di subinterval $J$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10C Buku 04 dengan reduksi dua tahap Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $y_1$ pada pembilang $\frac{y_1 W_3}{W_{12}^2}$ akibat keliru menyederhanakan $y_1^3 (u_2')^2$.</p>
  </details>
  <details>
  <summary><h3>D. Reduksi Orde untuk Persamaan Koefisien Konstan Orde Empat</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana satu solusi berakar real atau kembar menurunkan persamaan orde empat ke orde tiga yang mudah difaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan substitusi $y = u e^{rx}$ pada persamaan orde empat berkoefisien konstan untuk menguji akar kembar dan membangun blok HDS [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas operator pergeseran $(D - r)^k (e^{rx} u) = e^{rx} D^k u$; penyederhanaan cepat $P(D)[e^{rx} u] = e^{rx} P(D+r)[u]$; pembuktian mengapa multiplisitas $m$ menghasilkan $u^{(m)}$ sebagai turunan terendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Pergeseran Eksponensial: Untuk polinomial operator konstan $P(D)$, berlaku $P(D)[e^{rx} u(x)] = e^{rx} P(D + r)[u(x)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $y = u e^{rx}$. 2. Ganti setiap $D$ dalam polinomial $P(D)$ dengan $(D + r)$. 3. Pastikan suku konstan $P(r) = 0$. 4. Turunkan orde dengan $v = u'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $(D^4 - 4D^3 + 6D^2 - 4D + 1)y = 0$, yaitu $(D-1)^4 y = 0$, substitusi $y = u e^x$ langsung memberi $e^x D^4 u = 0 \implies u = c_0 + c_1 x + c_2 x^2 + c_3 x^3$. HDS: $\{e^x, xe^x, x^2 e^x, x^3 e^x\}$. Latihan: terapkan pergeseran $y = u e^{-2x}$ pada $(D^4 + 4D^3 + 4D^2)y = 0$ untuk memperoleh seluruh HDS.</p>
  <h4>Batas Cakupan</h4><p>Teorema pergeseran eksponensial $P(D+r)$ hanya berlaku untuk operator berkoefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menyambung reduksi orde dengan teori operator di Buku 04 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $D$ dengan $(D-r)$ alih-alih $(D+r)$ saat mengeluarkan $e^{rx}$ dari $P(D)[e^{rx}u]$.</p>
  </details>
  <details>
  <summary><h3>E. Menilai Efisiensi: Reduksi Orde versus Metode Lain pada Orde Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memilih apakah reduksi orde merupakan jalan terpendek pada persoalan orde $n \ge 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan biaya aljabar reduksi orde terhadap metode akar karakteristik dan variasi parameter [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Keunggulan mutlak reduksi orde pada persamaan koefisien variabel dengan satu solusi diketahui; kelemahan pada persamaan tak homogen yang sudah memiliki HDS lengkap; daftar periksa pemilihan metode.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi orde efisien pada orde $n \ge 3$ bila persamaan berkoefisien variabel dan tersedia minimal satu solusi homogen eksplisit yang menyederhanakan koefisien.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Apakah persamaan berkoefisien konstan? Jika ya, gunakan akar karakteristik. 2. Jika koefisien variabel dan hanya ada $1$ sampai $n-1$ solusi homogen, gunakan reduksi orde. 3. Jika seluruh HDS sudah lengkap dan persamaan tak homogen, gunakan variasi parameter (Bab 6).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^3 y''' - x^2 y'' + 2xy' - 2y = x^4$ ($x \gt 0$), bila sudah diketahui HDS $\{x, x\cos(\ln x), x\sin(\ln x)\}$, variasi parameter langsung lebih cepat daripada mereduksi tiga tahap. Sebaliknya bila baru diketahui $y_1 = x$, reduksi orde langsung menurunkan masalah ke orde dua Cauchy-Euler. Latihan: pilih metode paling efisien untuk tiga contoh persamaan orde tiga buatan sendiri.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini bersifat operasional dan tidak mengubah kesetaraan matematis hasil akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan reduksi orde (Bab 1 sampai 3) dan membuka variasi parameter (Bab 4 sampai 11).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan reduksi orde manual tiga tahap pada persamaan orde empat berkoefisien konstan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gagasan dan Penurunan Variasi Parameter (Lagrange)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara utuh metode variasi parameter dari gagasan Lagrange, memperlihatkan mengapa syarat kendala tambahan $u_1' y_1 + u_2' y_2 = 0$ tidak membatasi keumuman solusi.</p>
  <details>
  <summary><h3>A. Motivasi: Mengatasi Kegagalan Koefisien Tak Tentu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas metode koefisien tak tentu (hanya fungsi pemaksa berpenghapus berhingga) dan mengapa variasi parameter bersifat umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi fungsi pemaksa yang wajib diselesaikan dengan variasi parameter dan membandingkannya dengan koefisien tak tentu [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kelas fungsi koefisien tak tentu (polinomial, $e^{ax}, \sin bx, \cos bx$, dan hasil kalinya); fungsi di luar kelas ($\sec x, \tan x, \ln x, 1/x, e^x/x$); kemampuan variasi parameter menangani koefisien variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi parameter adalah metode umum penentuan solusi khusus $y_p$ dari $L[y] = f(x)$ dengan syarat hanya: (1) HDS $\{y_1, \dots, y_n\}$ diketahui pada $I$, dan (2) $f \in C(I)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah koefisien persamaan konstan. 2. Periksa apakah $f(x)$ hanya kombinasi polinomial, eksponensial, sinus, dan kosinus. 3. Jika salah satu dijawab 'tidak', beralih ke variasi parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y'' + y = \sec x$ dan $y'' - 2y' + y = e^x / x$ tidak memiliki turunan yang menutup dalam ruang berdimensi berhingga, sehingga koefisien tak tentu gagal. Variasi parameter menyelesaikannya secara eksak. Latihan: klasifikasikan lima fungsi pemaksa: $x^2 e^{-x}$, $\csc x$, $x\ln x$, $\sinh(2x)$, dan $\arctan x$.</p>
  <h4>Batas Cakupan</h4><p>Variasi parameter tidak menghilangkan kemungkinan bahwa integral akhirnya bersifat tak elementer.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan awal Bab 1E dan membuka penurunan formal Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menebak $y_p = A\tan x + B\sec x$ untuk $y'' + y = \sec x$ memakai koefisien tak tentu.</p>
  </details>
  <details>
  <summary><h3>B. Ansatz Variasi Parameter Orde Dua dan Turunan Pertamanya</h3></summary>
  <p><strong>Catatan:</strong> Memulai penurunan dari $y_p(x) = u_1(x) y_1(x) + u_2(x) y_2(x)$ dan menyingkirkan turunan kedua $u_1'', u_2''$ lewat satu syarat kendala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sistem $2 \times 2$ bagi $(u_1', u_2')$ dari ansatz Lagrange tanpa menghafal rumus [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ansatz $y_p = u_1 y_1 + u_2 y_2$; turunan pertama $y_p' = u_1 y_1' + u_2 y_2' + (u_1' y_1 + u_2' y_2)$; pengenalan syarat kendala $u_1' y_1 + u_2' y_2 = 0$; alasan kebebasan memilih $1$ syarat karena ada $2$ fungsi tak diketahui untuk $1$ persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kendala Lagrange orde dua: $u_1'(x) y_1(x) + u_2'(x) y_2(x) = 0$ untuk semua $x \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $y_p = u_1 y_1 + u_2 y_2$. 2. Hitung $y_p'$ dan kelompokkan suku dengan $u_j'$. 3. Tetapkan $u_1' y_1 + u_2' y_2 = 0$ sehingga tersisa $y_p' = u_1 y_1' + u_2 y_2'$. 4. Turunkan sekali lagi: $y_p'' = u_1 y_1'' + u_2 y_2'' + u_1' y_1' + u_2' y_2'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $y_1 = \cos x$ dan $y_2 = \sin x$, syarat kendala menjadi $u_1' \cos x + u_2' \sin x = 0$. Maka turunan kedua hanya mengandung turunan pertama $u_1', u_2'$: $y_p'' = -u_1\cos x - u_2\sin x - u_1'\sin x + u_2'\cos x$. Latihan: tuliskan $y_p', y_p''$, dan syarat kendala untuk HDS $\{e^x, xe^x\}$.</p>
  <h4>Batas Cakupan</h4><p>Syarat kendala Lagrange bukanlah hukum fisika; ia adalah pilihan cerdas yang menyederhanakan aljabar tanpa kehilangan solusi.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke penyelesaian sistem $2 \times 2$ di Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $y_p' = u_1 y_1' + u_2 y_2'$ tanpa menuliskan syarat kendala yang memungkinkan suku $u_1' y_1 + u_2' y_2$ bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Substitusi ke Bentuk Baku dan Eliminasi Suku u_1, u_2</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana suku-suku $u_1$ dan $u_2$ hilang sempurna berkat $L[y_1] = L[y_2] = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem aljabar linier $u_1' y_1 + u_2' y_2 = 0$ dan $u_1' y_1' + u_2' y_2' = f(x)$ dari substitusi langsung [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Substitusi $y_p, y_p', y_p''$ ke $y'' + py' + qy = f(x)$; pengelompokan $u_1 L[y_1] + u_2 L[y_2] = 0$; tersisanya persamaan kedua $u_1' y_1' + u_2' y_2' = f(x)$; pentingnya bentuk baku koefisien utama $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem Lagrange orde dua: $\begin{bmatrix} y_1 & y_2 \\ y_1' & y_2' \end{bmatrix} \begin{bmatrix} u_1' \\ u_2' \end{bmatrix} = \begin{bmatrix} 0 \\ f(x) \end{bmatrix}$, dengan $f(x) = g(x)/a_2(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan sudah dalam bentuk baku (koefisien $y''$ sama dengan $1$). 2. Substitusi $y_p, y_p', y_p''$. 3. Hapus $u_1 L[y_1]$ dan $u_2 L[y_2]$ karena bernilai nol. 4. Pasangkan persamaan sisa dengan syarat kendala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \sec x$ dengan $y_1=\cos x, y_2=\sin x$, sistemnya adalah $u_1'\cos x + u_2'\sin x = 0$ dan $-u_1'\sin x + u_2'\cos x = \sec x$. Perhatikan determinan sistemnya tepat $W(\cos x, \sin x) = 1$. Latihan: susun sistem matriks Lagrange untuk $x^2 y'' - 2xy' + 2y = x^4$ ($x \gt 0$) dengan HDS $\{x, x^2\}$ (ingat bagi dulu dengan $x^2$!).</p>
  <h4>Batas Cakupan</h4><p>Tidak sah memasukkan $g(x)$ sebelum membagi dengan $a_2(x)$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan peran determinan Wronski (Bab 5 dan Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Memakai ruas kanan $g(x)$ asli tanpa membaginya dengan $a_2(x)$ (misalnya pada $x^2 y'' - 2xy' + 2y = x^4$, memakai $x^4$ alih-alih $x^2$).</p>
  </details>
  <details>
  <summary><h3>D. Menjustifikasi Keberadaan dan Ketunggalan Solusi (u_1', u_2')</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keterbalikan sistem Lagrange secara langsung dengan Teorema Wronskian HDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa sistem Lagrange selalu memiliki solusi unik $(u_1'(x), u_2'(x))$ di seluruh interval $I$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Matriks koefisien tepat adalah matriks Wronski $W_{\text{mat}}(x)$; karena $\{y_1, y_2\}$ HDS, maka $W(x) \neq 0$ untuk semua $x \in I$; kekontinuan $u_1', u_2'$ menjamin eksistensi antiturunan $u_1, u_2 \in C^1(I)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $W(y_1, y_2)(x) \neq 0$ di setiap $x \in I$ dan $f \in C(I)$, maka $u_1', u_2' \in C(I)$ terdefinisi tunggal di seluruh $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $\{y_1, y_2\}$ adalah HDS (sehingga $W(x) \neq 0$ di seluruh $I$). 2. Pastikan $f \in C(I)$. 3. Simpulkan $u_1', u_2'$ kontinu pada $I$ dan dapat diintegrasikan pada $I$ tanpa singularitas baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = \frac{1}{1+e^x}$, HDS $\{e^x, e^{-x}\}$ memiliki $W(x) = -2 \neq 0$ di $\mathbb{R}$, dan $f(x)$ kontinu di $\mathbb{R}$, sehingga $u_1', u_2'$ terjamin kontinu dan dapat diintegrasikan di seluruh $\mathbb{R}$. Latihan: jelaskan mengapa variasi parameter aman dipakai untuk $y'' + 9y = \frac{1}{x^2+1}$ pada seluruh $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Pada titik singular $p_k$ atau $f$, $u_j'$ bisa meledak sehingga domain harus dibatasi sebelum titik tersebut.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 7 (peran Wronskian) dan Bab 5 (rumus eksplisit orde dua).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan variasi parameter dengan dua solusi yang bergantung linier ($W \equiv 0$) sehingga pembagian dengan nol tak terhindarkan.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Variasi Parameter Tidak Kehilangan Solusi Umum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa menyertakan konstanta integrasi $c_1, c_2$ dalam $u_1, u_2$ langsung memulihkan solusi umum penuh $y_h + y_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa solusi hasil variasi parameter dengan konstanta integrasi menghasilkan tepat keluarga solusi umum lengkap $L[y]=f$ [S3].</p>
  <h4>Poin bahasan</h4><p>Penambahan konstanta $c_1$ pada $u_1$ dan $c_2$ pada $u_2$; pemisahan $(u_{1,0}+c_1)y_1 + (u_{2,0}+c_2)y_2 = y_p + c_1 y_1 + c_2 y_2$; ekuivalensi penuh dengan Teorema Struktur Tak Homogen Buku 04.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum variasi parameter: $y(x) = y_1(x)\left(\int u_1'(x)\,dx + c_1\right) + y_2(x)\left(\int u_2'(x)\,dx + c_2\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan $u_1', u_2'$. 2. Integrasikan dengan menyertakan $+c_1$ dan $+c_2$. 3. Distribusikan $y_1, y_2$ untuk memisahkan $y_p$ dan $y_h = c_1 y_1 + c_2 y_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \sec x$, didapat $u_1 = \ln|\cos x| + c_1$ dan $u_2 = x + c_2$. Hasilnya $y = \cos x\ln|\cos x| + x\sin x + c_1\cos x + c_2\sin x$, tepat seluruh solusi umum pada $(-\pi/2, \pi/2)$! Latihan: periksa apakah syarat $u_1' y_1 + u_2' y_2 = 0$ ikut terpenuhi bila $c_1, c_2$ ditambahkan.</p>
  <h4>Batas Cakupan</h4><p>Jika hanya diminta satu solusi khusus $y_p$, konstanta $c_1, c_2$ boleh dipilih nol.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar penerapan cepat rumus orde dua di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan konstanta pada $u_1, u_2$ merusak syarat kendala Lagrange (turunan konstanta adalah nol!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rumus Variasi Parameter Orde Dua dan Latihan Fungsi Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan rumus integral tertutup orde dua melalui aturan Cramer dan melatih penguasaan tanda negatif-positif serta penyederhanaan integral untuk pemaksa standar.</p>
  <details>
  <summary><h3>A. Penurunan Rumus Integral Tertutup Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem Lagrange $2 \times 2$ secara eksplisit dengan aturan Cramer untuk menghasilkan rumus $u_1', u_2'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai rumus $y_p(x) = -y_1\int \frac{y_2 f}{W}\,dx + y_2\int \frac{y_1 f}{W}\,dx$ secara akurat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Determinan pembilang untuk $u_1'$ yaitu $\det\begin{bmatrix}0&y_2\\f&y_2'\end{bmatrix} = -y_2 f$; determinan pembilang untuk $u_2'$ yaitu $\det\begin{bmatrix}y_1&0\\y_1'&f\end{bmatrix} = y_1 f$; penggabungan menjadi rumus integral $y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Lagrange orde dua: $u_1'(x) = -\frac{y_2(x) f(x)}{W(y_1, y_2)(x)}$ dan $u_2'(x) = \frac{y_1(x) f(x)}{W(y_1, y_2)(x)}$, sehingga $y_p(x) = -y_1(x)\int \frac{y_2(x) f(x)}{W(x)}\,dx + y_2(x)\int \frac{y_1(x) f(x)}{W(x)}\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan dalam bentuk baku untuk mendapat $f(x)$. 2. Hitung $W = y_1 y_2' - y_1' y_2$ (hati-hati urutan $y_1, y_2$). 3. Hitung $u_1 = -\int \frac{y_2 f}{W}\,dx$ dan $u_2 = \int \frac{y_1 f}{W}\,dx$. 4. Bentuk $y_p = u_1 y_1 + u_2 y_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \sec x$, $y_1=\cos x, y_2=\sin x, W=1$. Didapat $u_1' = -\sin x \sec x = -\tan x \implies u_1 = \ln|\cos x|$, dan $u_2' = \cos x \sec x = 1 \implies u_2 = x$. Maka $y_p = \cos x \ln|\cos x| + x\sin x$. Latihan: buktikan bahwa menukar label $y_1$ dan $y_2$ akan membalik tanda $W$ namun tetap menghasilkan $y_p$ yang persis sama.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya untuk persamaan orde dua; untuk $n \ge 3$ gunakan formulasi Cramer umum Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari Bab 4C-D menuju latihan jenis pemaksa di Subbab 5B sampai 5E.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda negatif ke suku $u_2'$ atau memasangkan $y_1$ dengan $u_1'$ di pembilang.</p>
  </details>
  <details>
  <summary><h3>B. Pemaksa Trigonometri Tak Standar: sec, csc, tan, cot</h3></summary>
  <p><strong>Catatan:</strong> Melatih integral trigonometri khas yang sering muncul pada osilator harmonik terpaksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan $y'' + \omega^2 y = f(x)$ untuk $f(x) \in \{\sec(\omega x), \csc(\omega x), \tan(\omega x), \cot(\omega x)\}$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $\frac{\sin^2 u}{\cos u} = \sec u - \cos u$; antiturunan baku $\int \sec u\,du = \ln|\sec u + \tan u|$; penyerapan suku homogen seperti $-\frac{1}{\omega^2}\cos(\omega x)$ ke $y_h$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y'' + \omega^2 y = f(x)$, HDS $\{\cos(\omega x), \sin(\omega x)\}$ memiliki Wronskian konstan $W = \omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusi $W = \omega$ ke rumus Lagrange. 2. Sederhanakan integran trigonometri menggunakan identitas Pythagoras $\sin^2 + \cos^2 = 1$. 3. Integrasikan dan serap setiap suku yang merupakan kelipatan $\cos(\omega x)$ atau $\sin(\omega x)$ ke $y_h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \tan x$ ($W=1$), $u_1' = -\frac{\sin^2 x}{\cos x} = \cos x - \sec x \implies u_1 = \sin x - \ln|\sec x + \tan x|$, dan $u_2' = \sin x \implies u_2 = -\cos x$. Maka $y_p = \cos x(\sin x - \ln|\sec x + \tan x|) - \sin x \cos x = -\cos x \ln|\sec x + \tan x|$! Latihan: cari $y_p$ untuk $y'' + 4y = \csc(2x)$ pada $(0, \pi/2)$.</p>
  <h4>Batas Cakupan</h4><p>Solusi hanya berlaku pada satu interval terbuka di antara dua asimtot vertikal pemaksa (misalnya $(-\pi/2, \pi/2)$ untuk $\tan x$ dan $\sec x$).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pembatalan indah suku silang $\sin x\cos x - \sin x\cos x = 0$.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $W = \omega$ saat frekuensi $\omega \neq 1$.</p>
  </details>
  <details>
  <summary><h3>C. Pemaksa Eksponensial Campuran dan Bentuk e^{rx}/x</h3></summary>
  <p><strong>Catatan:</strong> Menangani persamaan berakar kembar atau berbeda dengan pemaksa berupa rasio eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan variasi parameter pada $y'' + ay' + by = \frac{e^{rx}}{x^k}$ atau $\frac{e^{rx}}{1+e^x}$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pembatalan faktor eksponensial $e^{rx}$ terhadap Wronskian $e^{2rx}$ (untuk akar kembar); penggunaan integral parsial atau pecahan parsial; contoh klasik $\ln x$ dan $x\ln x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk akar kembar $r$, HDS $\{e^{rx}, x e^{rx}\}$ memiliki $W = e^{2rx}$, sehingga faktor $e^{rx}$ dalam $f$ saling meniadakan rapi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $y_1 = e^{rx}, y_2 = x e^{rx}, W = e^{2rx}$. 2. Substitusi ke $u_1' = -x e^{-rx} f(x)$ dan $u_2' = e^{-rx} f(x)$. 3. Integrasikan dan gabungkan $y_p = e^{rx}(u_1 + x u_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - 2y' + y = \frac{e^x}{x^2}$ ($x \gt 0$), $u_1' = -\frac{1}{x} \implies u_1 = -\ln x$ dan $u_2' = \frac{1}{x^2} \implies u_2 = -\frac{1}{x}$. Maka $y_p = e^x(-\ln x - 1)$, dan suku $-e^x$ diserap ke $y_h$ sehingga cukup $y_p = -e^x \ln x$! Latihan: cari $y_p$ untuk $y'' + 4y' + 4y = \frac{e^{-2x}}{x^3}$ pada $(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Jangan lupa syarat domain $x \gt 0$ atau $x \lt 0$ pada $\ln|x|$.</p>
  <h4>Keterkaitan</h4><p>Menyambung contoh reduksi orde tak homogen (Subbab 2D) untuk pembandingan kecepatan.</p>
  <h4>Kesalahan umum</h4><p>Gagal mencoret faktor $e^{2rx}$ di pembilang dan penyebut sebelum mengintegrasikan.</p>
  </details>
  <details>
  <summary><h3>D. Variasi Parameter pada Persamaan Koefisien Variabel Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kekuatan penuh variasi parameter ketika koefisien $p(x)$ dan $q(x)$ bergantung pada $x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus Lagrange orde dua pada persamaan koefisien variabel (termasuk Cauchy-Euler) tanpa salah normalisasi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Langkah wajib pembagian ruas kanan oleh $a_2(x)$; penghitungan $W(x)$ sebagai fungsi $x$; pencegahan salah pakai $g(x)$ mentah; uji substitusi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a_2(x)y'' + a_1(x)y' + a_0(x)y = g(x)$, fungsi pemaksa yang masuk ke rumus Lagrange adalah $f(x) = g(x)/a_2(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagi seluruh persamaan dengan $a_2(x)$ dan catat $f(x) = g(x)/a_2(x)$. 2. Hitung $W(y_1, y_2)(x)$ sebagai fungsi $x$ (uji silang dengan Identitas Abel). 3. Hitung $u_1, u_2$ lalu $y_p = u_1 y_1 + u_2 y_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = x^4 e^x$ ($x \gt 0$), bentuk baku memberi $f(x) = x^2 e^x$. HDS $\{x, x^2\}$ memiliki $W = x^2$. Maka $u_1' = -\frac{x^2(x^2 e^x)}{x^2} = -x^2 e^x$ dan $u_2' = \frac{x(x^2 e^x)}{x^2} = x e^x$. Integrasi parsial memberi $u_1 = -(x^2-2x+2)e^x$ dan $u_2 = (x-1)e^x$. Maka $y_p = x u_1 + x^2 u_2 = (x^2 - 2x)e^x$. Cek: $x^2(y_p'' ) - 2xy_p' + 2y_p$: lebih ringkas $u_1+xu_2 = (x-2)e^x$ sehingga $y_p = x(x-2)e^x$! Latihan: verifikasi langsung $y_p = (x^2-2x)e^x$ ke ODE awal.</p>
  <h4>Batas Cakupan</h4><p>Teori khusus struktur HDS persamaan Cauchy-Euler dibahas mendalam pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4C dan mempersiapkan latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai $g(x) = x^4 e^x$ langsung tanpa membaginya dengan $a_2(x) = x^2$.</p>
  </details>
  <details>
  <summary><h3>E. Penyederhanaan dan Penyerapan Suku Homogen dalam y_p</h3></summary>
  <p><strong>Catatan:</strong> Merapikan hasil akhir $y_p = u_1 y_1 + u_2 y_2$ dengan membuang setiap suku yang termasuk ruang solusi homogen $S_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi $y_p$ hasil variasi parameter sehingga bebas dari suku homogen redundan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi suku-suku konstanta kali $y_1$ atau $y_2$ yang muncul dari integral; pembatalan silang antara $u_1 y_1$ dan $u_2 y_2$; substitusi balik untuk memastikan keakuratan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua ekspresi $y_p$ dan $\tilde{y}_p$ setara apabila $y_p - \tilde{y}_p \in \operatorname{span}\{y_1, y_2\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jabarkan $u_1(x)y_1(x) + u_2(x)y_2(x)$ selengkapnya. 2. Saling coret suku berlawanan tanda. 3. Pindahkan setiap kelipatan konstan $y_1$ atau $y_2$ ke dalam $y_h = c_1 y_1 + c_2 y_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = e^x$, variasi parameter memberi $u_1 = \frac{1}{2}x$ dan $u_2 = \frac{1}{4}e^{2x}$ (cek $W=-2$: $u_1'=-\frac{e^{-x}e^x}{-2}=\frac{1}{2}$, $u_2'=\frac{e^x e^x}{-2}=-\frac{1}{2}e^{2x} \implies u_2=-\frac{1}{4}e^{2x}$). Maka $y_p = \frac{1}{2}x e^x - \frac{1}{4}e^x$. Suku $-\frac{1}{4}e^x$ diserap ke $c_1 e^x$, menyisakan $y_p = \frac{1}{2}x e^x$! Latihan: sederhanakan hasil variasi parameter $y'' + 4y = \cos(2x)$ dengan membuang suku homogennya.</p>
  <h4>Batas Cakupan</h4><p>Pada MNA (Bab 8), penyerapan ini boleh dilakukan asalkan konstanta $c_1, c_2$ diselesaikan setelah penyederhanaan.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat ketidakunikan $y_p$ dari Buku 04 Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengira kunci jawaban berbeda salah karena masih menyertakan $-\frac{1}{4}e^x$ sementara versi ringkas sudah menyerapnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perluasan Variasi Parameter ke Orde Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi sistem Lagrange ke persamaan linier orde $n \ge 3$ beserta aturan Cramer dan rumus ringkas untuk orde tiga.</p>
  <details>
  <summary><h3>A. Ansatz dan n-1 Syarat Kendala Lagrange untuk Orde n</h3></summary>
  <p><strong>Catatan:</strong> Menyusun $n-1$ syarat kendala yang menghapus semua turunan tinggi $u_j'', \dots, u_j^{(n)}$ hingga tersisa sistem linier orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan sistem matriks Wronski $n \times n$ bagi vektor $(u_1', \dots, u_n')^T$ untuk persamaan linier orde $n$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ansatz $y_p = \sum_{j=1}^n u_j(x) y_j(x)$; kendala berturut-turut $\sum_{j=1}^n u_j' y_j^{(k)} = 0$ untuk $k=0, 1, \dots, n-2$; persamaan terakhir $\sum_{j=1}^n u_j' y_j^{(n-1)} = f(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem Lagrange orde $n$: $W_{\text{mat}}(x) \mathbf{u}'(x) = [0, 0, \dots, 0, f(x)]^T$, dengan $\mathbf{u}' = [u_1', \dots, u_n']^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan persamaan dalam bentuk baku untuk mendapat $f(x)$. 2. Susun matriks Wronski $n \times n$ dari HDS $\{y_1, \dots, y_n\}$. 3. Tetapkan vektor ruas kanan dengan $n-1$ entri nol dan entri terakhir $f(x)$. 4. Selesaikan untuk $u_1', \dots, u_n'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk orde tiga ($n=3$), sistemnya adalah $u_1' y_1 + u_2' y_2 + u_3' y_3 = 0$, $u_1' y_1' + u_2' y_2' + u_3' y_3' = 0$, dan $u_1' y_1'' + u_2' y_2'' + u_3' y_3'' = f(x)$. Latihan: tuliskan sistem matriks $4 \times 4$ untuk $y^{(4)} - y = \tan x$ dengan HDS $\{\cosh x, \sinh x, \cos x, \sin x\}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku setelah persamaan dinormalisasi sehingga koefisien $y^{(n)}$ tepat $1$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 langsung ke metode penyelesaian Cramer (Subbab 6B).</p>
  <h4>Kesalahan umum</h4><p>Memasang $f(x)$ di baris pertama sistem atau menyisakan hanya $n-2$ kendala nol.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Cramer Umum dan Tanda Kofaktor Baris Terakhir</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penyelesaian sistem Lagrange orde $n$ dengan ekspansi kofaktor sepanjang kolom ke-$j$ yang hanya memuat satu entri tak nol $f(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus Cramer $u_j' = \frac{W_j(x)}{W(x)}$ dan menentukan tanda kofaktor $(-1)^{n+j}$ dengan benar [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Penggantian kolom ke-$j$ oleh $[0, \dots, 0, f(x)]^T$; ekspansi kofaktor menjadi $(-1)^{n+j} f(x) M_{nj}(x)$; penulisan $y_p = \sum_{j=1}^n y_j \int \frac{W_j(x)}{W(x)}\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $j=1,\dots,n$, $u_j'(x) = \frac{W_j(x)}{W(x)} = \frac{(-1)^{n+j} f(x) M_{nj}(x)}{W(x)}$, di mana $M_{nj}(x)$ adalah minor yang diperoleh dengan menghapus baris ke-$n$ dan kolom ke-$j$ matriks Wronski.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $W(x) = \det W_{\text{mat}}(x)$. 2. Untuk tiap $j$, hapus baris terakhir (baris $n$) dan kolom ke-$j$ untuk menghitung minor $M_{nj}(x)$. 3. Beri tanda $(-1)^{n+j}$ dan kalikan $f(x)/W(x)$. 4. Integrasikan tiap $u_j'$ lalu jumlahkan $\sum u_j y_j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n=3$, tanda kofaktor $(-1)^{3+j}$ untuk $j=1, 2, 3$ berturut-turut adalah $+1, -1, +1$! Jadi $u_1' = +\frac{f W(y_2, y_3)}{W}$, $u_2' = -\frac{f W(y_1, y_3)}{W}$, dan $u_3' = +\frac{f W(y_1, y_2)}{W}$. Latihan: periksa bahwa untuk $n=2$, tanda $(-1)^{2+j}$ tepat memberi $-1$ untuk $u_1'$ dan $+1$ untuk $u_2'$.</p>
  <h4>Batas Cakupan</h4><p>Tanda selalu selang-seling berakhir di $+1$ untuk $j=n$ (karena $(-1)^{2n} = +1$).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5A dan mempermudah latihan orde tiga di Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $u_1'$ selalu bertanda negatif; pada $n$ ganjil (seperti $n=3$), $u_1'$ bertanda positif dan $u_2'$ bertanda negatif!</p>
  </details>
  <details>
  <summary><h3>C. Penerapan Lengkap pada Persamaan Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan contoh penuh orde tiga dengan pemaksa tak standar memakai minor $2 \times 2$ dan verifikasi balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan seluruh langkah variasi parameter orde tiga dari HDS hingga $y_p$ tersederhana [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penerapan pada $y''' + y' = \tan x$ dengan HDS $\{1, \cos x, \sin x\}$; penghitungan $W=1$ dan ketiga minor $2 \times 2$; integrasi dan penyerapan suku homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y''' + y' = \tan x$, $W(1, \cos x, \sin x) = 1$, $M_{31} = W(\cos x, \sin x) = 1$, $M_{32} = W(1, \sin x) = \cos x$, dan $M_{33} = W(1, \cos x) = -\sin x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $u_1' = +\frac{(1)\tan x}{1} = \tan x \implies u_1 = -\ln|\cos x|$. 2. $u_2' = -\frac{\cos x \tan x}{1} = -\sin x \implies u_2 = \cos x$. 3. $u_3' = +\frac{(-\sin x)\tan x}{1} = \cos x - \sec x \implies u_3 = \sin x - \ln|\sec x + \tan x|$. 4. Gabungkan $y_p = u_1(1) + u_2\cos x + u_3\sin x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan hitungan di atas, $y_p = -\ln|\cos x| + \cos^2 x + \sin^2 x - \sin x\ln|\sec x + \tan x| = -\ln|\cos x| + 1 - \sin x\ln|\sec x + \tan x|$. Angka $1$ diserap ke $c_1$ pada $y_h$, tersisa $y_p = -\ln|\cos x| - \sin x\ln|\sec x + \tan x|$! Latihan: terapkan variasi parameter orde tiga pada $y''' - y' = \frac{1}{e^x + 1}$ dengan HDS $\{1, e^x, e^{-x}\}$.</p>
  <h4>Batas Cakupan</h4><p>Solusi $y''' + y' = \tan x$ sah pada $(-\pi/2, \pi/2)$.</p>
  <h4>Keterkaitan</h4><p>Menyambung contoh orde tiga yang akan diperluas dengan fungsi Green di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif bawaan dari minor $M_{33} = W(1, \cos x) = -\sin x$.</p>
  </details>
  <details>
  <summary><h3>D. Eliminasi Gauss versus Cramer untuk n = 4 ke Atas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi komputasi ketika sistem Lagrange berukuran $4 \times 4$ atau lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan eliminasi Gauss untuk menyelesaikan sistem Lagrange $4 \times 4$ dan mengecek hasilnya [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Biaya faktorial $n!$ pada ekspansi determinan Cramer versus $O(n^3)$ pada eliminasi Gauss; penggunaan operasi baris elementer pada matriks diperbesar $[W_{\text{mat}} \mid \mathbf{b}]$; contoh praktis $y^{(4)} - y = f(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks diperbesar Lagrange berukuran $n \times (n+1)$: $[W_{\text{mat}}(x) \mid 0, \dots, 0, f(x)]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun matriks diperbesar $[W_{\text{mat}}(x) \mid \mathbf{b}]$. 2. Gunakan sifat simetri basis (seperti $\cosh, \sinh, \cos, \sin$) untuk mereduksi ke dua blok $2 \times 2$. 3. Selesaikan substitusi balik untuk $u_1', \dots, u_n'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y^{(4)} - y = f(x)$ dengan HDS $\{\cosh x, \sinh x, \cos x, \sin x\}$, tambahkan baris 1 ke baris 3 ($2\cosh x, 2\sinh x, 0, 0$) dan baris 2 ke baris 4 ($0, 0, 2\cosh x, 2\sinh x$? Cek: baris 2+4 memberi $[2\sinh x, 2\cosh x, 0, 0]$!). Langsung terbentuk sistem $2 \times 2$ untuk $(u_1', u_2')$ dengan hasil $u_1' = -\frac{1}{2}f\sinh x, u_2' = \frac{1}{2}f\cosh x$! Latihan: selesaikan blok kedua untuk $(u_3', u_4')$ pada $y^{(4)} - y = f(x)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem umum $n \ge 5$ berkoefisien variabel, penyelesaian numerik di komputer menjadi praktik standar.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 19E Buku 04 mengenai sifat blok matriks Wronski $y^{(4)}-y=0$.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengekspansi lima determinan $4 \times 4$ secara manual tanpa memeriksa operasi baris sederhana.</p>
  </details>
  <details>
  <summary><h3>E. Menyatukan Variasi Parameter dengan Sifat Faktor Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan identitas $W(e^{ax}g_1, \dots, e^{ax}g_n) = e^{nax} W(g_1, \dots, g_n)$ untuk mencoret faktor eksponensial dari sistem Lagrange.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempercepat perhitungan minor dan Wronskian dalam variasi parameter bila HDS memiliki faktor bersama $u(x)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pembagian seluruh persamaan oleh faktor bersama; pemakaian sifat faktor bersama Buku 04 Bab 7C pada pembilang $W_j(x)$ dan penyebut $W(x)$; penyederhanaan drastis $e^{ax}$ pada akar kembar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $y_j = \phi(x) g_j(x)$ untuk semua $j=1,\dots,n$, maka $\frac{W_j(x)}{W(x)} = \frac{(-1)^{n+j} f(x) \phi^{n-1} M_{nj}(g)}{\phi^n W(g)} = \frac{(-1)^{n+j} [f(x)/\phi(x)] M_{nj}(g)}{W(g)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Faktorkan fungsi bersama $\phi(x)$ dari seluruh HDS. 2. Ganti pemaksa $f(x)$ dengan $\tilde{f}(x) = f(x)/\phi(x)$. 3. Hitung minor dan Wronskian memakai fungsi sederhana $g_j(x)$ saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y''' - 3y'' + 3y' - y = e^x \ln x$, HDS $e^x\{1, x, x^2\}$ memiliki $\phi=e^x$. Maka $\tilde{f} = \ln x$, $W(1, x, x^2)=2$, $u_1' = \frac{x^2\ln x}{2}$ (cek: $W(x, x^2)=x^2$), $u_2' = -x\ln x$, $u_3' = \frac{\ln x}{2}$. Semua eksponensial lenyap seketika! Latihan: gunakan trik ini pada $y''' + 6y'' + 12y' + 8y = \frac{e^{-2x}}{x^3}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila faktor $\phi(x)$ sama di setiap anggota HDS.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan langsung menyambung analisis struktur Wronski di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membagi $f$ dengan $\phi^n$ alih-alih $\phi$ karena lupa pembilang juga memuat faktor $\phi^{n-1}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peran Wronskian dan Faktorisasi dalam Variasi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus bagaimana sifat Wronskian, Identitas Abel, dan perubahan basis memengaruhi ketepatan, kestabilan, dan bentuk akhir fungsi $y_p$.</p>
  <details>
  <summary><h3>A. Invariansi Solusi Khusus y_p terhadap Perubahan Basis HDS</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa mengganti HDS dengan matriks konstan $P$ tetap menghasilkan fungsi $y_p(x)$ yang sama (hingga suku homogen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa variasi parameter independen terhadap pilihan HDS yang dipakai [S3].</p>
  <h4>Poin bahasan</h4><p>Penggantian $W_{\text{mat}}$ dengan $W_{\text{mat}} P$; transformasi $\tilde{\mathbf{u}}' = P^{-1} \mathbf{u}'$; pengawetan hasil $\tilde{y}_p' = \sum \tilde{u}_j' \tilde{y}_j = \sum u_j' y_j$ dan hasil integral (hingga konstanta).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk perubahan basis $\widetilde{W}_{\text{mat}}(x) = W_{\text{mat}}(x) P$ ($P$ konstan tak singular), berlaku $\tilde{\mathbf{u}}'(x) = P^{-1} \mathbf{u}'(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $\widetilde{W}_{\text{mat}} \tilde{\mathbf{u}}' = \mathbf{b}$. 2. Substitusi $\widetilde{W}_{\text{mat}} = W_{\text{mat}} P$. 3. Didapat $P \tilde{\mathbf{u}}' = W_{\text{mat}}^{-1}\mathbf{b} = \mathbf{u}'$, sehingga $\tilde{\mathbf{u}}' = P^{-1}\mathbf{u}'$. 4. Karena $P^{-1}$ konstan, integrasi menjaga identitas $\tilde{\mathbf{y}}^T \tilde{\mathbf{u}} = \mathbf{y}^T \mathbf{u} + y_h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = f(x)$, memakai HDS $\{\cosh x, \sinh x\}$ memberi integral dengan $\sinh x, \cosh x$, sedangkan $\{e^x, e^{-x}\}$ memberi integral eksponensial; setelah dijabarkan, keduanya menghasilkan $y_p$ identik (maksimal berbeda suku $c_1 e^x + c_2 e^{-x}$). Latihan: buktikan kesetaraan $y_p$ untuk $y'' - y = \frac{1}{\cosh x}$ menggunakan kedua basis tersebut.</p>
  <h4>Batas Cakupan</h4><p>Meski setara secara matematis, satu basis bisa membuat integral jauh lebih mudah dikerjakan daripada basis lain.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 16 Buku 04 mengenai perubahan basis HDS.</p>
  <h4>Kesalahan umum</h4><p>Mengira pilihan basis $\{\cosh x, \sinh x\}$ menghasilkan nilai $y_p$ yang berbeda fundamental dari $\{e^x, e^{-x}\}$.</p>
  </details>
  <details>
  <summary><h3>B. Menggunakan Identitas Abel untuk Menghemat Perhitungan W(x)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penyebut $W(x)$ dari $p_{n-1}(x)$ dalam satu baris sebagai pemeriksaan silang cepat terhadap determinan Wronski.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan memverifikasi penyebut $W(x)$ pada rumus variasi parameter memakai Identitas Abel [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $W(x) = W(x_0) e^{-\int_{x_0}^x p_{n-1}(t)\,dt}$; deteksi dini salah tanda atau salah eksponen pada perhitungan $W(x)$; pemakaian $W(x_0)$ di titik paling sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk HDS persamaan baku, penyebut rumus Cramer selalu berbanding lurus dengan $e^{-\int p_{n-1}(x)\,dx}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $W(x_0)$ di satu titik mudah (misalnya $x_0=0$ atau $x_0=1$). 2. Integrasikan $-p_{n-1}(x)$ dari $x_0$ ke $x$. 3. Tulis $W(x) = W(x_0) e^{-\int_{x_0}^x p_{n-1}(t)\,dt}$ dan cocokkan dengan determinan langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y''' - 6y'' + 11y' - 6y = f(x)$, HDS $\{e^x, e^{2x}, e^{3x}\}$ di $x_0=0$ memberi $W(0)=2$, dan $p_2=-6$, sehingga $W(x) = 2e^{6x}$ tanpa menghitung determinan $3 \times 3$ yang memuat fungsi $x$. Latihan: tentukan $W(x)$ untuk $x^2 y'' + 5xy' + 3y = f(x)$ ($x \gt 0$) dari $y_1 = x^{-1}, y_2 = x^{-3}$ memakai Identitas Abel.</p>
  <h4>Batas Cakupan</h4><p>Abel hanya memberi penyebut $W(x)$; minor pembilang $M_{nj}(x)$ tetap wajib dihitung.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 10C Buku 04 langsung ke alur kerja variasi parameter.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengevaluasi konstanta $W(x_0)$ sehingga memakai $e^{-\int p_{n-1}}$ saja dan hasil $y_p$ meleset sebesar faktor konstanta.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Kesalahan Tanda Wronskian dalam Integrasi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana satu kesalahan tanda pada $W(x)$ langsung membalik seluruh $y_p(x)$ menjadi $-y_p(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji tanda dan skala $y_p$ secara cepat melalui substitusi nilai atau uji batas [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Dampak salah urut kolom $W(y_2, y_1) = -W(y_1, y_2)$; pemeriksaan tanda di satu titik uji $x_0$; pemeriksaan ulang apakah $L[y_p](x_0) = f(x_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi tanda adalah evaluasi numerik $L[y_p](x_0)$ dibandingkan dengan $f(x_0)$ pada minimal satu titik aman $x_0 \in I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Setelah memperoleh $y_p$, pilih satu titik sederhana $x_0 \in I$ (bukan akar $f$). 2. Hitung $y_p(x_0), y_p'(x_0), \dots, y_p^{(n)}(x_0)$. 3. Pastikan $L[y_p](x_0) = f(x_0)$ baik nilai maupun tandanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = e^{2x}$, jika $y_p = \frac{1}{3}e^{2x}$ diuji di $x=0$, didapat $L[y_p](0) = \frac{4}{3} - \frac{1}{3} = 1 = e^0$ (benar). Jika tanda $W$ terbalik sehingga mendapat $-\frac{1}{3}e^{2x}$, uji memberi $-1 \neq 1$ dan galat langsung tertangkap! Latihan: audit tanda $y_p = \cos x \ln|\cos x| - x\sin x$ pada $y'' + y = \sec x$ di $x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Uji satu titik sangat efektif menangkap kesalahan tanda atau faktor konstanta, tetapi tidak menggantikan uji simbolik penuh bila ada fungsi tak konstan.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi operasional pada latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan tanda karena terlalu percaya pada hasil ekspansi determinan.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Pembagian Nol saat W(x) Mendekati Titik Singular</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana faktor $1/W(x)$ di dalam integran $u_j'(x)$ bereaksi di dekat batas singular domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas konvergensi integral $u_j = \int \frac{W_j}{W}\,dx$ saat $x$ mendekati titik singular $x_s$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pola singularitas $W(x) = C(x - x_s)^\gamma$; apakah integran $f W_j / W$ tetap terintegralkan di $x_s$; konsekuensi pemilihan domain terbuka $(x_s, b)$ atau $(a, x_s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Integran variasi parameter $u_j'$ berpotensi singular di setiap titik $x_s$ tempat $W(x_s) = 0$ atau $f(x)$ meledak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan seluruh titik singular persamaan baku dan fungsi $f(x)$. 2. Periksa pangkat $(x - x_s)$ pada $f W_j / W$. 3. Jika pangkatnya $\le -1$, integral divergen di $x_s$ sehingga domain solusi wajib terbuka di $x_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $x^2 y'' - 2xy' + 2y = x^2$ ($x \gt 0$), $f = 1$, $W = x^2$. Integran $u_1' = -1$ (aman) dan $u_2' = 1/x$ menghasilkan $\ln x$ yang meledak di $x=0$! Karena itu domain wajib $(0,\infty)$ atau $(-\infty,0)$, tidak mencakup $0$. Latihan: periksa perilaku integran $u_1', u_2'$ dekat $x=0$ pada $x^2 y'' + xy' - y = x$ ($x \gt 0$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perilaku Frobenius penuh di titik singular reguler menjadi bagian dari rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 18 Buku 04 mengenai perilaku Wronskian dekat titik singular.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas bawah integrasi $x_0 = 0$ pada persamaan Cauchy-Euler ketika $u_2' = 1/x$ divergen di $0$.</p>
  </details>
  <details>
  <summary><h3>E. Menyatukan Struktur Wronskian Menuju Kernel Fungsi Green</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan transisi aljabar dari dua integral terpisah $y_1 \int \frac{-y_2 f}{W} + y_2 \int \frac{y_1 f}{W}$ menjadi satu integral tunggal berkernel $G(x, t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ulang rumus variasi parameter sebagai integral konvolusi/superposisi impuls $\int_{x_0}^x G(x, t) f(t)\,dt$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Memasukkan $y_1(x)$ dan $y_2(x)$ ke dalam integral variabel semu $t$; penggabungan menjadi $\frac{y_1(t) y_2(x) - y_2(t) y_1(x)}{W(t)}$; penamaan fungsi Green kausal $G(x, t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Green kausal (fungsi respons impuls) orde dua: $G(x, t) = \frac{y_1(t) y_2(x) - y_2(t) y_1(x)}{W(y_1, y_2)(t)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan batas bawah sama $x_0$ pada kedua integral $u_1, u_2$. 2. Karena $x$ konstan terhadap variabel integrasi $t$, masukkan $y_1(x)$ dan $y_2(x)$ ke dalam integral. 3. Gabungkan kedua pecahan berpenyebut $W(t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + y = f(x)$, $G(x, t) = \cos t \sin x - \sin t \cos x = \sin(x - t)$. Jadi solusi khusus dengan $y_p(x_0) = y_p'(x_0) = 0$ langsung berbentuk $y_p(x) = \int_{x_0}^x \sin(x-t) f(t)\,dt$! Latihan: hitung fungsi Green kausal $G(x, t)$ untuk $y'' - k^2 y = f(x)$.</p>
  <h4>Batas Cakupan</h4><p>Fungsi Green kausal untuk MNA di sini berbeda dari fungsi Green dua titik untuk masalah nilai batas (MNB) pada rumpun 07.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 8 (memilih batas integrasi).</p>
  <h4>Kesalahan umum</h4><p>Membalik tanda menjadi $y_1(x)y_2(t) - y_2(x)y_1(t)$ sehingga menghasilkan $-G(x, t)$ dan melanggar syarat $y_p'(x_0)=0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Memilih Batas Integrasi dan Fungsi Green Kausal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara cerdas memilih batas bawah integrasi $x_0$ agar $y_p$ otomatis memenuhi syarat awal nol, memperlihatkan sifat kausal $G(x, t)$, dan mengatasi integral tak elementer.</p>
  <details>
  <summary><h3>A. Dampak Pemilihan Batas Bawah Integrasi x_0</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa mengganti batas bawah integral $a$ ke $b$ hanya menggeser $y_p$ sebesar suatu solusi homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi akibat perubahan batas bawah integrasi pada $y_p(x)$ dan memilih $x_0$ yang menyederhanakan MNA [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Identitas $\int_a^x - \int_b^x = \int_a^b$ (konstanta!); penyerapan $\sum c_j y_j(x)$ ke $y_h$; syarat awal istimewa $y_p(x_0) = y_p'(x_0) = \dots = y_p^{(n-1)}(x_0) = 0$ saat memakai batas bawah $x_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memilih seluruh batas bawah integral di $x_0 \in I$, solusi khusus $y_p(x) = \sum_{j=1}^n y_j(x) \int_{x_0}^x \frac{W_j(t)}{W(t)}\,dt$ otomatis memenuhi $y_p^{(k)}(x_0) = 0$ untuk $k=0, \dots, n-1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk MNA di titik $x_0$, tetapkan semua batas bawah integral $u_j$ tepat pada $x_0$. 2. Verifikasi bahwa $y_p^{(k)}(x_0) = 0$. 3. Dengan demikian, konstanta $c_j$ dari $y_h$ dapat dipasang seolah persamaan homogen!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = f(x)$ dengan $y(0)=3, y'(0)=-2$, tulis $y(x) = 3\cos x - 2\sin x + \int_0^x \sin(x-t) f(t)\,dt$. Tidak perlu lagi menghitung $y_p(0)$ maupun $y_p'(0)$ karena keduanya otomatis $0$! Latihan: tulis solusi MNA $y'' - 4y = e^{t^2}$ dengan $y(1)=2, y'(1)=0$ dalam bentuk integral tentu.</p>
  <h4>Batas Cakupan</h4><p>Jangan memilih $x_0$ di luar domain kekontinuan $f(x)$ atau pada titik singular persamaan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7E dengan penyelesaian MNA pemaksa berubah di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas bawah berbeda untuk $u_1$ dan $u_2$ lalu mengira $y_p(x_0) = y_p'(x_0) = 0$ masih berlaku.</p>
  </details>
  <details>
  <summary><h3>B. Sifat-Sifat Fundamental Fungsi Green Kausal G(x, t)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keempat sifat karakterisasi $G(x, t)$ sebagai respons impuls satuan di titik $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu fungsi dua peubah $G(x, t)$ adalah fungsi Green kausal yang sah untuk persamaan orde dua [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Sifat 1: $L_x[G(x, t)] = 0$ untuk $x \neq t$; Sifat 2: $G(t, t) = 0$; Sifat 3: $\left.\frac{\partial G}{\partial x}\right|_{x=t} = 1$; Sifat 4: invariansi terhadap pilihan HDS.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk orde $n$, $G(x, t)$ memenuhi $L_x[G]=0$, $\partial_x^k G(t, t) = 0$ untuk $k=0,\dots,n-2$, dan $\partial_x^{n-1} G(t, t) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Substitusikan $x=t$ ke $G(x, t)$ dan pastikan nol. 2. Turunkan terhadap $x$ (anggap $t$ konstan) hingga orde $n-1$ lalu substitusi $x=t$: pastikan $0$ sampai orde $n-2$, dan tepat $1$ pada orde $n-1$. 3. Pastikan $L_x[G]=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y'' + 2y' + 5y = f(x)$, $G(x, t) = \frac{1}{2}e^{-(x-t)}\sin(2(x-t))$. Cek: $G(t, t)=0$, dan $\partial_x G|_{x=t} = \frac{1}{2}[ -e^0 \sin 0 + 2e^0\cos 0] = 1$! Latihan: verifikasi ketiga sifat $G(x, t)$ untuk $y''' - y' = f(x)$ yaitu $G(x, t) = \cosh(x-t) - 1$.</p>
  <h4>Batas Cakupan</h4><p>Jika persamaan tidak dalam bentuk baku ($a_n(x) \neq 1$), kondisi lompatan adalah $\partial_x^{n-1} G(t, t) = 1/a_n(t)$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7E dengan transformasi Laplace (rumpun 04).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $G(x, t)$ terhadap $t$ alih-alih $x$ saat mengecek syarat lompatan di $x=t$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Fungsi Green Orde Tiga dan Empat</h3></summary>
  <p><strong>Catatan:</strong> Memperluas konstruksi fungsi Green kausal $G(x, t)$ untuk persamaan linier orde tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun $G(x, t)$ untuk persamaan orde tiga menggunakan determinan Wronski diperluas [S3].</p>
  <h4>Poin bahasan</h4><p>Rumus determinan $G(x, t) = \frac{1}{W(t)} \det\begin{bmatrix}y_1(t)&y_2(t)&y_3(t)\\y_1'(t)&y_2'(t)&y_3'(t)\\y_1(x)&y_2(x)&y_3(x)\end{bmatrix}$; penyederhanaan menjadi $g(x-t)$ bila berkoefisien konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk orde $n$, $G(x, t)$ adalah fungsi satu-satunya di ruang solusi $S_H$ (dalam variabel $x$) yang memenuhi syarat awal $[0, \dots, 0, 1]^T$ di $x=t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Selesaikan MNA homogen $L[g]=0$ dengan $g(t)=\dots=g^{(n-2)}(t)=0$ dan $g^{(n-1)}(t)=1$. 2. Untuk koefisien konstan, cukup selesaikan di $t=0$ lalu ganti $x$ dengan $(x-t)$. 3. Tulis $y_p(x) = \int_{x_0}^x G(x, t) f(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y''' = f(x)$, selesaikan $g'''=0$ dengan $g(0)=g'(0)=0, g''(0)=1 \implies g(x) = \frac{1}{2}x^2$. Maka $G(x, t) = \frac{1}{2}(x-t)^2$, dan $y_p(x) = \frac{1}{2}\int_0^x (x-t)^2 f(t)\,dt$ (rumus integrasi berulang Cauchy!). Latihan: cari $G(x, t)$ untuk $y''' - y'' = f(x)$.</p>
  <h4>Batas Cakupan</h4><p>Trik $g(x-t)$ hanya sah untuk persamaan berkoefisien konstan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 dengan aplikasi konvolusi di rumpun 04.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor $1/W(t)$ atau memakai $g(x-t)$ untuk persamaan Cauchy-Euler.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah Integrasi Tak Wajar menjadi Bentuk Konvergen</h3></summary>
  <p><strong>Catatan:</strong> Memilih batas bawah $+\infty$ atau $-\infty$ untuk membangun solusi khusus yang terbatas pada seluruh garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan batas integrasi tak hingga untuk memperoleh solusi khusus yang meluruh saat $x \to \infty$ [S3].</p>
  <h4>Poin bahasan</h4><p>Penggunaan batas $\int_x^\infty$ atau $\int_{-\infty}^x$ ketika $f(t)$ meluruh cepat; pemisahan akar positif ($\int_x^\infty$) dan negatif ($\int_{-\infty}^x$) untuk menjaga konvergensi; aplikasi pada persamaan Schrodinger dan difusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y'' - k^2 y = f(x)$ ($k \gt 0$) dengan $f$ terbatas di $\mathbb{R}$, solusi khusus terbatas unik diberikan oleh $y_p(x) = -\frac{1}{2k}\int_{-\infty}^\infty e^{-k|x-t|} f(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pecah $y_p = u_1 e^{kx} + u_2 e^{-kx}$. 2. Untuk suku $e^{kx}$, integrasikan dari $x$ ke $+\infty$ agar $e^{-kt}$ meluruh. 3. Untuk suku $e^{-kx}$, integrasikan dari $-\infty$ ke $x$ agar $e^{kt}$ meluruh. 4. Gabungkan kedua integral menjadi $-\frac{1}{2k}\int_{-\infty}^\infty e^{-k|x-t|} f(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' - y = e^{-|x|}$ ($k=1$), memakai batas $0$ bisa menghasilkan suku tumbuh $e^{|x|}$ bila tidak hati-hati, sedangkan integral terbatas memberi solusi genap yang meluruh di $\pm\infty$. Latihan: buktikan bahwa $y_p(x) = -\frac{1}{2}\int_{-\infty}^\infty e^{-|x-t|} f(t)\,dt$ memenuhi $y_p'' - y_p = f(x)$ untuk $f(t)=1$ (harus menghasilkan $y_p = -1$!).</p>
  <h4>Batas Cakupan</h4><p>Hanya konvergen bila pertumbuhan $f(t)$ di $\pm\infty$ lebih lambat daripada peluruhan eksponensial $e^{-k|t|}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 8 dengan analisis asimtotik dan batas tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas integrasi dari $-\infty$ ke $x$ pada suku $e^{-kt}$ sehingga integral meledak.</p>
  </details>
  <details>
  <summary><h3>E. Menurunkan y_p'(x) Lewat Aturan Leibniz untuk Integral</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi solusi berbentuk integral $\int_{x_0}^x G(x, t) f(t)\,dt$ secara langsung tanpa harus mengekspansi integralnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan diferensiasi integral Leibniz untuk membuktikan bahwa $y_p(x) = \int_{x_0}^x G(x, t) f(t)\,dt$ memenuhi $L[y_p] = f(x)$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Aturan Leibniz $\frac{d}{dx}\int_{x_0}^x H(x, t)\,dt = H(x, x) + \int_{x_0}^x H_x(x, t)\,dt$; lenyapnya suku batas $G(x, x)f(x)=0$; munculnya $f(x)$ pada turunan ke-$n$ berkat $\partial_x^{n-1} G(x, x) = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan diferensiasi batas atas: $\frac{d}{dx}\int_{x_0}^x G(x, t) f(t)\,dt = G(x, x)f(x) + \int_{x_0}^x G_x(x, t) f(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan $y_p$ sekali: suku batas nol karena $G(x,x)=0$. 2. Turunkan kedua kalinya: muncul suku batas $G_x(x,x)f(x) = 1\cdot f(x)$ ditambah integral $G_{xx}(x,t)f(t)$. 3. Masukkan ke $L[y_p]$; seluruh integral bergabung menjadi $\int_{x_0}^x L_x[G] f\,dt = 0$, tersisa tepat $f(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y_p(x) = \int_0^x \sin(x-t) f(t)\,dt$, $y_p' = \sin(0)f(x) + \int_0^x \cos(x-t)f(t)\,dt$, dan $y_p'' = \cos(0)f(x) - \int_0^x \sin(x-t)f(t)\,dt = f(x) - y_p(x)$. Jadi $y_p'' + y_p = f(x)$ terbukti dalam dua baris! Latihan: verifikasi $y_p''' - y_p' = f(x)$ untuk $y_p = \int_0^x [\cosh(x-t) - 1] f(t)\,dt$.</p>
  <h4>Batas Cakupan</h4><p>Menuntut $f \in C(I)$ dan $G$ cukup halus pada $I \times I$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan bukti rigor penuh sebelum masuk ke pemaksa berubah (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan suku batas $H(x, x)$ saat menurunkan integral yang juga memuat $x$ di dalam integran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Variasi Parameter dengan Suku Pemaksa Berubah dan Piecewise</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan bentuk integral variasi parameter pada suku pemaksa yang menyala-mati, terpotong (piecewise), atau berbentuk pulsa berhingga.</p>
  <details>
  <summary><h3>A. Suku Pemaksa Bertingkat (Fungsi Tangga Heaviside)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi $\int_0^x G(x, t) f(t)\,dt$ saat $f(t)$ aktif baru setelah waktu $t = a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan linier berpemaksa tangga $f(x) = u_a(x) h(x)$ memakai batas integrasi adaptif [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pemecahan integral menjadi $0$ untuk $x \lt a$ dan $\int_a^x G(x, t) h(t)\,dt$ untuk $x \ge a$; kekontinuan otomatis $y_p, \dots, y_p^{(n-1)}$ di $x=a$; perbandingan dengan transformasi Laplace.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pemaksa tangga $f(x) = 0$ ($x \lt a$) dan $f(x) = h(x)$ ($x \ge a$), solusi khusus kausalnya adalah $y_p(x) = 0$ untuk $x \lt a$ dan $\int_a^x G(x, t) h(t)\,dt$ untuk $x \ge a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan $G(x, t)$ pada domain kerja. 2. Untuk $x \lt a$, set $y_p(x) = 0$. 3. Untuk $x \ge a$, hitung $\int_a^x G(x, t) h(t)\,dt$. 4. Cek kecocokan $y_p(a^-) = y_p(a^+) = 0$ dan $y_p'(a^-) = y_p'(a^+) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = f(x)$ dengan $y(0)=y'(0)=0$, $f(x)=0$ untuk $x \lt \pi$ dan $f(x)=1$ untuk $x \ge \pi$. Untuk $x \ge \pi$, $y_p(x) = \int_\pi^x \sin(x-t)\,dt = [\cos(x-t)]_\pi^x = 1 - \cos(x-\pi) = 1 + \cos x$. Cek di $x=\pi$: $1+(-1)=0$, $y_p'(\pi)=-\sin\pi=0$! Latihan: selesaikan untuk $f(x)=2$ pada $[0, 1)$ dan $f(x)=0$ pada $[1, \infty)$.</p>
  <h4>Batas Cakupan</h4><p>Turunan ke-$n$ mengalami lompatan tepat sebesar besarnya lompatan $f(x)$ di $x=a$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 8 dan menyediakan landasan perbandingan untuk transformasi Laplace (rumpun 04).</p>
  <h4>Kesalahan umum</h4><p>Tetap memulai integral dari $0$ hingga $x$ padahal pemaksa baru bernilai tak nol sejak $t=a$.</p>
  </details>
  <details>
  <summary><h3>B. Suku Pemaksa Pulsa Berhingga (Jendela Waktu)</h3></summary>
  <p><strong>Catatan:</strong> Memecah integral konvolusi pada tiga selang: sebelum pulsa, selama pulsa, dan setelah pulsa berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung respons sistem linier terhadap gaya pulsa berdurasi terbatas $[a, b]$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tiga selang evaluasi: $x \lt a$ (nol), $a \le x \le b$ ($\int_a^x$), dan $x \gt b$ ($\int_a^b$); respons bebas sisa (residual free vibration) setelah pulsa berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pulsa $f(x) = h(x)$ pada $[a, b]$ dan $0$ di luar itu, respons kausalnya untuk $x \gt b$ adalah $y_p(x) = \int_a^b G(x, t) h(t)\,dt$ (yang merupakan solusi homogen murni!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $G(x, t)$. 2. Pada $x \lt a$: $y_p=0$. 3. Pada $a \le x \le b$: $y_p = \int_a^x G(x, t) h(t)\,dt$. 4. Pada $x \gt b$: $y_p = \int_a^b G(x, t) h(t)\,dt$ (batas atas berhenti di $b$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = 1$ untuk $0 \le x \le \pi$ dan $0$ untuk $x \gt \pi$ ($y(0)=y'(0)=0$). Selama $0 \le x \le \pi$: $y = 1 - \cos x$. Setelah $x \gt \pi$: $y = \int_0^\pi \sin(x-t)\,dt = \cos(x-\pi) - \cos x = -2\cos x$! Cek di $x=\pi$: $1-(-1)=2$ dan $-2(-1)=2$ (cocok!). Latihan: ubah durasi pulsa menjadi $0 \le x \le 2\pi$ dan jelaskan mengapa getaran berhenti total untuk $x \gt 2\pi$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pulsa Dirac delta secara formal (dirujuk ke rumpun 04).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9A dengan soal cerita pembebanan berubah (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Lupa membekukan batas atas integral di $b$ saat mengevaluasi $x \gt b$.</p>
  </details>
  <details>
  <summary><h3>C. Suku Pemaksa Nilai Mutlak dan Fungsi Linear Sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Menangani pemaksa kontinu tak halus seperti $|x|$ atau fungsi segitiga tanpa merusak kehalusan $y_p \in C^n$ di titik patah? ($C^{n-1}$ dengan $y^{(n)}$ kontinu!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan linier dengan pemaksa kontinu sepotong-sepotong seperti $|x|$ pada $(-a, a)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pemecahan domain di titik patah $x=0$; penyambungan integral dari $x_0 = 0$ ke kanan dan ke kiri; verifikasi bahwa karena $f$ kontinu, maka $y_p$ bahkan tetap di $C^n$ di titik patah $f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $f(x) = |x|$ pada $\mathbb{R}$, $y_p(x) = \int_0^x G(x, t)|t|\,dt$ menghasilkan cabang $t$ untuk $x \ge 0$ dan $-t$ untuk $x \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang batas bawah tepat di titik patah $x_0 = 0$. 2. Untuk $x \ge 0$, ganti $|t|$ dengan $t$ dan integrasikan. 3. Untuk $x \lt 0$, ganti $|t|$ dengan $-t$ dan integrasikan. 4. Cek kesamaan nilai hingga turunan ke-$n$ di $x=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = |x|$, untuk $x \ge 0$: $y_p = \int_0^x \sin(x-t) t\,dt = x - \sin x$. Untuk $x \lt 0$: $y_p = \int_0^x \sin(x-t)(-t)\,dt = -x + \sin x$. Jadi secara ringkas $y_p(x) = |x| - \sin|x|$! Latihan: cari $y_p$ untuk $y'' - y = |x|$ pada $\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pemaksa sepotong-sepotong berhingga segmen; deret Fourier untuk pemaksa periodik dibahas di rumpun 08.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9A dengan verifikasi kehalusan solusi.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan konstanta integrasi $c_1, c_2$ di $x \gt 0$ boleh berbeda dari $x \lt 0$ pada fungsi pemaksa kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Menghadapi Integral Berparameter yang Berubah terhadap x</h3></summary>
  <p><strong>Catatan:</strong> Membedakan koefisien variabel $p_k(x)$ yang berubah dari pemaksa $f(x)$ yang berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi apakah perubahan berada di operator $L$ atau di pemaksa $f(x)$ dan memilih strategi integrasi yang tepat [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Perubahan di $f(x)$ hanya mengganti integran tanpa mengubah $G(x, t)$; perubahan di $p_k(x)$ mengharuskan pembaruan HDS dan $W(x)$ (misalnya pada interval sambung); pendekatan analitik sepotong-sepotong.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem linier berubah parameter (seperti massa atau kekakuan bertangga), HDS dan $G(x, t)$ harus dibangun ulang per segmen, lalu disambung dengan kontinuitas $y, y', \dots, y^{(n-1)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika $p_k$ tetap dan hanya $f$ berubah, pakai satu $G(x, t)$ untuk semua segmen. 2. Jika $p_k$ berubah di $x=a$, selesaikan segmen 1, hitung data awal $(y(a), \dots, y^{(n-1)}(a))$, lalu pakai sebagai syarat awal segmen 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah osilator mengalami peningkatan kekakuan pegas dari $k=1$ ($x \lt \pi$) menjadi $k=4$ ($x \ge \pi$). Solusi $y_1$ disambung di $x=\pi$ dengan $y_2(\pi)=y_1(\pi)$ dan $y_2'(\pi)=y_1'(\pi)$, bukan memakai satu $G(x,t)$ global. Latihan: jelaskan perbedaan strategi untuk (a) $y'' + y = f(x)$ berubah di $x=2$ vs (b) $y'' + q(x)y = 0$ dengan $q$ bertangga di $x=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem linier periodik (teori Floquet / persamaan Mathieu).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9 dengan masalah pemodelan nyata di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi Green $\sin(x-t)$ pada segmen yang koefisien kekakuannya sudah berubah dari $1$ ke $4$.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Cepat dan Pemeriksaan Kewajaran Solusi Berpemaksa Berubah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji limit dan kekontinuan untuk mengecek hasil variasi parameter piecewise sebelum dipakai lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit solusi $y_p$ piecewise memakai tiga uji kewajaran cepat (nilai di titik sambung, tanda respons, dan limit asimtotik) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Uji kontinuitas $y$ sampai turunan ke-$n-1$ di titik sambung; uji kausalitas ($y_p=0$ sebelum gaya bekerja); uji skala (gaya beramplitudo $2f$ menghasilkan $2y_p$).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar audit tiga lapis untuk solusi kausal piecewise: kausalitas, kontinuitas $C^{n-1}$, dan linearitas skala.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan $y_p(x)=0$ untuk semua $x \lt a$ (jika gaya mulai di $a$). 2. Substitusikan titik sambung $x=a$ dan $x=b$ ke kedua cabang bersebelahan hingga turunan ke-$n-1$. 3. Cek tanda awal respons searah dengan tanda awal gaya $f(a^+)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika gaya positif $f(x)=1$ mulai bekerja pada $x=\pi$ untuk $y'' + y = f(x)$, maka segera sesudah $\pi$, $y_p''(\pi^+) = 1 \gt 0$ sehingga grafik harus cekung ke atas ($y_p = 1 + \cos x$ memberi $y_p''(\pi) = -\cos\pi = +1 \gt 0$, benar!). Latihan: audit respons $y_p(x) = -2\cos x$ setelah pulsa berhenti di $x=\pi$ dari Subbab 9B terhadap nilai $y_p(\pi)$ dan $y_p'(\pi)$.</p>
  <h4>Batas Cakupan</h4><p>Uji ini tidak menjamin kebenaran detail aljabar di tengah segmen bila titik sambung kebetulan cocok.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar ringkasan operasional Tabel Langkah di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda cekung $y_p''(a^+)$ yang langsung mengungkapkan kesalahan tanda negatif pada $y_p$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Langkah Operasional Variasi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh prosedur variasi parameter orde dua dan tinggi ke dalam satu lembar kerja terstruktur yang bebas kesalahan aljabar.</p>
  <details>
  <summary><h3>A. Alur Kerja Tujuh Langkah untuk Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta kerja standar dari persamaan mentah hingga solusi umum lengkap terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan alur tujuh langkah variasi parameter orde dua secara konsisten pada soal apa pun [S1][S2].</p>
  <h4>Poin bahasan</h4><p>1. Normalisasi baku; 2. Tentukan HDS $\{y_1, y_2\}$; 3. Hitung $W(x)$ dan cek via Abel; 4. Susun $u_1', u_2'$; 5. Integrasikan $u_1, u_2$; 6. Bentuk dan sederhanakan $y_p$; 7. Gabungkan $y = y_h + y_p$ dan verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuh langkah baku menjamin pemisahan rapi antara fase aljabar (langkah 1-4), fase kalkulus (langkah 5), dan fase verifikasi (langkah 6-7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat secara eksplisit di baris atas: $p(x) = \dots$, $f(x) = \dots$, $I = \dots$, $y_1 = \dots$, $y_2 = \dots$, dan $W(x) = \dots$ sebelum memulai satu pun integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terapkan lembar kerja pada $2y'' + 2y = 4\sec x$. Langkah 1: $y'' + y = 2\sec x$ ($f=2\sec x$). Langkah 2: $y_1=\cos x, y_2=\sin x$. Langkah 3: $W=1$. Langkah 4: $u_1'=-2\tan x, u_2'=2$. Langkah 5: $u_1=2\ln|\cos x|, u_2=2x$. Langkah 6-7: $y = c_1\cos x + c_2\sin x + 2\cos x\ln|\cos x| + 2x\sin x$. Latihan: isi lembar kerja tujuh langkah untuk $3y'' - 3y = 6e^x$.</p>
  <h4>Batas Cakupan</h4><p>Pada soal MNA, tambahkan langkah ke-8 yakni pemasangan syarat awal di $x_0$ (atau gunakan batas bawah $x_0$ pada langkah 5).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 sampai 9 ke dalam satu format referensi cepat.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan eksplisit $f(x)$ dan domain $I$ di langkah 1.</p>
  </details>
  <details>
  <summary><h3>B. Alur Kerja Matriks untuk Orde Tiga dan Empat</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan templat baku untuk menghitung minor dan tanda kofaktor tanpa tertukar pada $n=3$ dan $n=4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata tabel perhitungan minor $M_{nj}$ dan tanda $(-1)^{n+j}$ untuk variasi parameter orde tinggi [S2].</p>
  <h4>Poin bahasan</h4><p>Pembuatan tabel kolom: $j$, $y_j$, tanda $(-1)^{n+j}$, minor $M_{nj}$, $u_j'$, dan $u_j$; verifikasi jumlah kendala nol $u_1' y_1 + \dots + u_n' y_n = 0$ sebelum mengintegrasikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kendala nol adalah uji simbolik cepat bahwa $\sum u_j' y_j = 0$ dan $\sum u_j' y_j^{(n-1)} = f(x)$ sebelum satu pun integral dikerjakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi tabel kolom $j=1,\dots,n$. 2. Verifikasi baris kendala pertama $\sum u_j' y_j = 0$. 3. Verifikasi baris terakhir $\sum u_j' y_j^{(n-1)} = f$. 4. Baru jalankan integrasi tiap kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n=3$, bila diperoleh $u_1'=\tan x, u_2'=-\sin x, u_3'=\cos x - \sec x$ dengan HDS $\{1, \cos x, \sin x\}$, cek kendala 1: $\tan x - \sin x\cos x + \sin x\cos x - \sin x\sec x = \tan x - \tan x = 0$! Lolos sebelum integrasi! Latihan: buat tabel kolom $j=1,2,3$ untuk $y''' - 6y'' + 11y' - 6y = e^{4x}$.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan kendala hanya membutuhkan substitusi aljabar singkat tanpa menurunkan ulang $u_j$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 dengan daftar kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengintegrasikan $u_1', u_2', u_3'$ yang rumit tanpa mengecek dulu apakah $\sum u_j' y_j = 0$.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Keputusan: Memilih Antara Tiga Metode Solusi Khusus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan koefisien tak tentu, variasi parameter, dan reduksi orde tak homogen secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode penentuan $y_p$ paling cepat dan sah untuk setiap kombinasi koefisien dan fungsi pemaksa [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kriteria 1: kekonstanan koefisien; Kriteria 2: jenis fungsi pemaksa $f(x)$; Kriteria 3: kelengkapan HDS; aturan campuran dengan prinsip superposisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi hibrida adalah memecah $f = f_1 + f_2$, lalu memakai koefisien tak tentu untuk $f_1$ dan variasi parameter untuk $f_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika $p_k$ konstan dan $f$ standar $\to$ koefisien tak tentu. 2. Jika $p_k$ konstan dan $f$ non-standar $\to$ variasi parameter. 3. Jika $p_k$ variabel dan HDS lengkap $\to$ variasi parameter. 4. Jika hanya ada $y_1$ $\to$ reduksi orde.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = 3x^2 + \sec x$, pecah $f_1 = 3x^2$ (koefisien tak tentu $\implies y_{p1} = 3x^2 - 6$) dan $f_2 = \sec x$ (variasi parameter $\implies y_{p2} = \cos x\ln|\cos x| + x\sin x$). Jauh lebih cepat! Latihan: tentukan pembagian metode optimal untuk $y'' - 4y = 8e^x + \frac{e^{2x}}{x} - 12$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Laplace (yang sangat kuat untuk pemaksa diskontinu/impuls, dibahas di rumpun 04).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1E dan Bab 4A dengan pandangan sintesis operasional.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh $f = 3x^2 + \sec x$ ke integral variasi parameter sehingga harus melakukan integrasi parsial berulang yang tak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Menata Daftar Integral Penting untuk Variasi Parameter</h3></summary>
  <p><strong>Catatan:</strong> Merangkum antiturunan yang paling sering muncul dalam variasi parameter agar pengerjaan lancar dan minim galat tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengakses dan menerapkan antiturunan baku untuk $\tan, \cot, \sec, \csc$, dan rasio eksponensial [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Antiturunan $\int \tan u = -\ln|\cos u| = \ln|\sec u|$; $\int \sec u = \ln|\sec u + \tan u|$; $\int \csc u = -\ln|\csc u + \cot u|$; $\int \frac{dt}{e^t + 1} = t - \ln(e^t + 1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk ekuivalen logaritma dibenarkan asalkan domain nilai mutlak tetap konsisten pada interval $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan substitusi $w = e^t$ untuk pemaksa $\frac{1}{e^t + 1}$. 2. Gunakan identitas $\sin^2 u = 1 - \cos^2 u$ sebelum mengintegrasikan $\frac{\sin^2 u}{\cos u}$. 3. Selalu periksa hasil antiturunan dengan menurunkan kembali satu kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\int \frac{e^x}{e^x+1}\,dx = \ln(e^x+1)$, sedangkan $\int \frac{1}{e^x+1}\,dx = \int \frac{e^{-x}}{1+e^{-x}}\,dx = -\ln(1+e^{-x}) = x - \ln(e^x+1)$. Latihan: buktikan dengan diferensiasi bahwa kedua bentuk $\int \frac{1}{e^x+1}\,dx$ bernilai identik.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat integral elementer tersering; tabel integral lengkap dirujuk ke cabang Kalkulus.</p>
  <h4>Keterkaitan</h4><p>Menyokong kelancaran pengerjaan latihan di Bab 13 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\int \sec x\,dx = \ln|\cos x|$ atau lupa tanda negatif pada $\int \tan x\,dx = -\ln|\cos x|$.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Verifikasi Akhir Sebelum Menyerahkan Solusi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga lapis pengecekan cepat untuk memastikan akurasi simbolik dan domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi solusi umum atau MNA hasil variasi parameter secara tuntas dalam waktu singkat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Lapis 1: Domain interval $I$ bebas titik singular $p_k, f$ dan asimtot $u_j$; Lapis 2: Uji $L[y_p] = f$ secara simbolik atau numerik di dua titik; Lapis 3: Kecocokan seluruh syarat awal (jika MNA).</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol verifikasi tiga lapis wajib dipenuhi sebelum sebuah solusi dinyatakan final.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan domain $I$ secara eksplisit. 2. Sederhanakan $y_p$ dan substitusi balik ke persamaan asal. 3. Pastikan $y_h$ memuat tepat $n$ konstanta bebas dengan $W(x_0) \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y'' + y = \sec x$, cek $y_p = \cos x\ln|\cos x| + x\sin x$: $y_p' = -\sin x\ln|\cos x| + x\cos x$ (suku $-\sin x + \sin x = 0$!), $y_p'' = -\cos x\ln|\cos x| + \frac{\sin^2 x}{\cos x} + \cos x - x\sin x = \sec x - y_p$. Terbukti tepat! Latihan: verifikasi bahwa $y_p = -\cos x\ln|\sec x + \tan x|$ memenuhi $y'' + y = \tan x$.</p>
  <h4>Batas Cakupan</h4><p>Pada solusi berbentuk integral tentu tak elementer, verifikasi memakai aturan Leibniz (Subbab 8E).</p>
  <h4>Keterkaitan</h4><p>Menutup Paruh Ketiga dan langsung menuju daftar kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi benar hanya karena langkah integralnya tampak panjang dan rapi tanpa substitusi balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum dalam Metode Variasi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan teknis paling sering terjadi saat menerapkan variasi parameter pada PDB linier orde dua dan tinggi, mulai dari normalisasi koefisien utama hingga tanda integral dan domain kontinuitas.</p>
  <details>
  <summary><h3>A. Lupa Membagi Persamaan dengan Koefisien Utama</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti galat fatal ketika $g(x)$ dimasukkan ke rumus variasi parameter sebelum bentuk baku $y'' + p(x)y' + q(x)y = g(x)$ tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dan mengoreksi kesalahan tidak menormalisasi persamaan linier tak homogen dengan koefisien $a_2(x)$ sebelum menghitung $u_1'$ dan $u_2'$.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum $a_2(x)y'' + a_1(x)y' + a_0(x)y = f(x)$ versus bentuk baku $g(x) = f(x)/a_2(x)$; contoh pergeseran faktor skala pada persamaan Cauchy-Euler $x^2 y'' - 2x y' + 2y = x^3$; pemeriksaan substitusi balik untuk mendeteksi galat faktor $a_2(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku (monik) adalah persamaan dengan koefisien turunan tertinggi bernilai $1$. Fungsi pemaksa baku adalah $g(x) = f(x)/a_2(x)$ pada subinterval tempat $a_2(x) \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a_2(x)y'' + a_1(x)y' + a_0(x)y = f(x)$, wajib bagi seluruh suku dengan $a_2(x)$ sehingga $u_1' = -y_2 g(x)/W$ dan $u_2' = y_1 g(x)/W$, bukan memakai $f(x)$ mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x^2 y'' - 2x y' + 2y = x^3$ ($x > 0$) dengan $y_1 = x, y_2 = x^2$, diperoleh $W = x^2$. Memakai $f(x) = x^3$ memberi hasil salah $y_p = \frac{1}{6}x^5$; memakai $g(x) = x^3/x^2 = x$ memberi $u_1' = -x, u_2' = 1$, sehingga $y_p = -\frac{1}{2}x^3 + x^3 = \frac{1}{2}x^3$. Latihan: selesaikan $2y'' + 2y = \sec x$ setelah menormalisasi $g(x) = \frac{1}{2}\sec x$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada normalisasi koefisien utama sebelum integrasi; analisis titik singular tempat $a_2(x)=0$ ditangani di luar bab ini (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Merujuk pada rumus baku Bab 5 dan menjadi daftar periksa wajib pada latihan Bab 13 dan Bab 20 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien konstan kecil seperti $2$ atau $3$ dapat dikeluarkan sesudah integrasi, padahal jika tidak dibagi sejak awal, hasil akhir akan meleset sebesar faktor $a_2$.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Tanda pada Rumus $u_1'$ dan $u_2'$</h3></summary>
  <p><strong>Catatan:</strong> Membedah sumber kekeliruan tanda negatif dan urutan solusi $y_1, y_2$ dalam determinan Wronskian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketepatan tanda aljabar saat menurunkan $u_1'$ dan $u_2'$ baik dari aturan Cramer maupun substitusi eliminasi langsung.</p>
  <h4>Poin bahasan</h4><p>Asal tanda minus pada $u_1' = -y_2 g(x)/W$; konsekuensi menukar peran $y_1$ dan $y_2$ terhadap tanda $W(y_1, y_2) = -W(y_2, y_1)$; strategi verifikasi cepat melalui syarat kendala $u_1' y_1 + u_2' y_2 = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Wronskian terurut didefinisikan sebagai $W(y_1, y_2) = y_1 y_2' - y_2 y_1'$. Pertukaran kolom membalik tanda determinan tanpa mengubah himpunan solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat identitas kendala: $u_1' y_1 + u_2' y_2 = (-y_2 g/W)y_1 + (y_1 g/W)y_2 = 0$. Jika jumlah keduanya tidak nol (misalnya bernilai $2y_1 y_2 g/W$), tanda salah satu suku pasti keliru.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + y = \csc x$ ($0 \lt x \lt \pi$) dengan $y_1 = \cos x, y_2 = \sin x, W = 1$, diperoleh $u_1' = -\sin x \csc x = -1$ dan $u_2' = \cos x \csc x = \cot x$. Hasil benar $y_p = -x\cos x + \sin x \ln|\sin x|$. Latihan: periksa apakah $y_p = +x\cos x + \sin x \ln|\sin x|$ memenuhi $y_p'' + y_p = \csc x$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi tanda difokuskan pada sistem orde dua; untuk orde tiga dan empat digunakan perluasan kofaktor Cramer seperti pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan penurunan Lagrange Bab 4 dan tabel langkah Bab 10 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa mengurutkan $y_1$ dan $y_2$ secara konsisten ketika menghitung $W = y_1 y_2' - y_2 y_1'$, sehingga membalik tanda seluruh $y_p$.</p>
  </details>
  <details>
  <summary><h3>C. Menghilangkan Syarat Kendala atau Salah Turunan Kedua</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak jika kendala tambahan $u_1' y_1 + u_2' y_2 = 0$ tidak diterapkan atau disalahartikan saat membentuk $y_p''$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tegas antara sistem dua persamaan Lagrange dan penurunan ulang $y_p = u_1 y_1 + u_2 y_2$ untuk pemeriksaan.</p>
  <h4>Poin bahasan</h4><p>Mengapa $y_p' = u_1 y_1' + u_2 y_2'$ hanya sah bila kendala dipenuhi; akibat melompatkan syarat kendala ke persamaan orde dua; uji substitusi balik pada $y_p$ akhir tanpa menyisakan suku $u_1'', u_2''$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kendala Lagrange adalah persamaan bantu $u_1' y_1 + u_2' y_2 = 0$ yang dipilih agar turunan kedua $u_1''$ dan $u_2''$ tidak muncul dalam ekspresi $y_p''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspresi lengkap $y_p'' = (u_1 y_1'' + u_2 y_2'') + (u_1' y_1' + u_2' y_2') + (u_1' y_1 + u_2' y_2)'$. Dengan kendala, suku ketiga lenyap dan menyisakan sistem linier bagi $(u_1', u_2')$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' - y = e^x$ dengan $y_1 = e^x, y_2 = e^{-x}, W = -2$, solusi yang memenuhi kendala memberi $u_1' = -e^{-x} e^x/(-2) = \frac{1}{2}$ dan $u_2' = e^x e^x/(-2) = -\frac{1}{2}e^{2x}$, sehingga $y_p = \frac{1}{2}x e^x - \frac{1}{4}e^x$ (bagian $-\frac{1}{4}e^x$ terserap ke $y_h$). Latihan: uji substitusi $y_p = \frac{1}{2}x e^x$ ke $y'' - y = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan kendala non-standar di luar sistem Lagrange klasik.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan Bab 4 dan metode verifikasi Bab 10 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konstanta integrasi $C_1, C_2$ di dalam $u_1, u_2$ lalu tetap menambahkannya lagi di $y_h = c_1 y_1 + c_2 y_2$, sehingga muncul parameter ganda.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan Interval Validitas dan Singularitas Pemaksa</h3></summary>
  <p><strong>Catatan:</strong> Menekankan perlunya membatasi solusi $y_p(x)$ pada subinterval terbuka yang bebas dari asimtot vertikal $g(x)$ dan nol $W(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan domain terbuka maksimum $I$ tempat rumus integral variasi parameter terdefinisi secara sah dan kontinu.</p>
  <h4>Poin bahasan</h4><p>Singularitas fungsi trigonometri ($\sec x, \tan x, \csc x$) dan logaritma ($\ln x$); pemecahan domain di sekitar titik diskontinuitas $x = x_s$; bahaya mengintegralkan melintasi asimtot vertikal dalam bentuk integral tentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval validitas maksimum $I = (a, b)$ adalah interval terbuka terbesar yang memuat titik awal $x_0$ tempat $p(x), q(x), g(x)$ semuanya kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y'' + y = \tan x$, titik singular adalah $x = (2k+1)\frac{\pi}{2}$. Solusi $y_p(x) = -\cos x \ln|\sec x + \tan x|$ hanya berlaku pada satu komponen kontinu, misalnya $(-\pi/2, \pi/2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diberikan syarat awal $y(0) = 1, y'(0) = 0$ untuk $y'' + y = \sec x$, batas integrasi harus berada di $(-\pi/2, \pi/2)$, bukan mencakup $x = \pi$. Latihan: tentukan domain maksimum bagi $y'' - 4y = \frac{1}{x-2}$ dengan syarat awal di $x_0 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi distribusi (fungsi delta Dirac) atau nilai utama Cauchy untuk integral melintasi singularitas.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemilihan batas integrasi kausal pada Bab 8 dan pemaksa piecewise pada Bab 9 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda nilai mutlak pada $\ln|\sec x + \tan x|$ atau mengevaluasi integral tentu dari $0$ hingga $\pi$ untuk $g(x) = \sec x$.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Penyerapan Suku Homogen dan Nilai Konstanta</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas cara menyederhanakan $y_p(x)$ dengan membuang suku yang merupakan kelipatan $y_1, y_2$ tanpa mengubah syarat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan suku homogen yang aman diserap saat mencari solusi umum dari suku yang tidak boleh dibuang sebelum menerapkan syarat awal.</p>
  <h4>Poin bahasan</h4><p>Penyerapan suku $k y_1$ ke dalam $c_1 y_1$ untuk solusi umum; alasan membiarkan konstanta $c_1, c_2$ diselesaikan di tahap paling akhir setelah $y = y_h + y_p$ terbentuk; pengecekan ulang terhadap syarat awal $(y(x_0), y'(x_0))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua solusi partikular $y_{p1}$ dan $y_{p2}$ dikatakan ekuivalen modulo ruang solusi homogen $\mathcal{S}_h$ jika selisih $y_{p1} - y_{p2} \in \mathrm{span}\{y_1, \dots, y_n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $y_p = \tilde{y}_p + \alpha y_1 + \beta y_2$, maka $y = c_1 y_1 + c_2 y_2 + y_p = \tilde{c}_1 y_1 + \tilde{c}_2 y_2 + \tilde{y}_p$ dengan $\tilde{c}_1 = c_1 + \alpha$ dan $\tilde{c}_2 = c_2 + \beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - y = e^x$, hasil integrasi langsung memberi $y_p = \frac{1}{2}x e^x - \frac{1}{4}e^x$. Suku $-\frac{1}{4}e^x$ dapat diserap ke $c_1 e^x$ sebelum menentukan $c_1, c_2$, atau dipertahankan lalu dihitung konsisten; keduanya menghasilkan solusi syarat awal identik. Latihan: buktikan kesamaan solusi syarat awal $y(0)=0, y'(0)=1$ pada kedua bentuk tersebut.</p>
  <h4>Batas Cakupan</h4><p>Aturan penyerapan berlaku bagi persamaan linier; tidak berlaku untuk persamaan diferensial tak linier.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus verifikasi sebelum masuk ke bab latihan intensif Bab 12 dan Bab 13 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung $c_1, c_2$ hanya dari $y_h(x_0) = y_0$ tanpa menambahkan $y_p(x_0)$ dan $y_p'(x_0)$ ke persamaan syarat awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Metode Reduksi Orde</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan bertingkat metode reduksi orde (d'Alembert), mulai dari koefisien konstan berakar kembar hingga persamaan berkoefisien variabel dan pembuktian prosedural.</p>
  <details>
  <summary><h3>A. Latihan Dasar: Akar Kembar Koefisien Konstan</h3></summary>
  <p><strong>Catatan:</strong> Latihan pemanasan menurunkan faktor pengali $x$ menggunakan rumus reduksi orde pada persamaan berkoefisien konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan lima soal dasar reduksi orde pada PDB linier homogen koefisien konstan untuk memantapkan langkah integrasi.</p>
  <h4>Poin bahasan</h4><p>Penerapan rumus $y_2 = y_1 \int \frac{e^{-\int p\,dx}}{y_1^2}\,dx$ pada $y'' - 6y' + 9y = 0$, $4y'' + 4y' + y = 0$, dan $y'' + 2y' + y = 0$; pembuktian bahwa konstanta integrasi dapat diambil nol dan pengali luar diambil $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk persamaan berakar karakteristik kembar $r$, solusi pertama adalah $y_1 = e^{rx}$ dan bentuk baku memiliki $p(x) = -2r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_2(x) = e^{rx} \int \frac{e^{-\int (-2r)\,dx}}{(e^{rx})^2}\,dx = e^{rx} \int 1\,dx = x e^{rx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal utama: diberikan $y_1 = e^{3x}$ untuk $y'' - 6y' + 9y = 0$, tunjukkan langkah lengkap hingga memperoleh $y_2 = x e^{3x}$ dan verifikasi $W(y_1, y_2) = e^{6x} \neq 0$. Latihan lanjutan: selesaikan $9y'' - 12y' + 4y = 0$ dari $y_1 = e^{2x/3}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup persamaan homogen koefisien konstan orde dua berakar kembar real.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung penurunan Bab 2 pada kasus koefisien konstan [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan eksponensial $e^{-\int p(x)\,dx}$ karena terbiasa menganggap $p(x)$ bernilai nol.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Menengah: Persamaan Koefisien Variabel Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan soal dengan koefisien polinomial seperti tipe Cauchy-Euler dan persamaan Legendre sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kemampuan menormalisasi $p(x)$ dan menangani fungsi rasional serta logaritma pada hasil integrasi reduksi orde.</p>
  <h4>Poin bahasan</h4><p>Kasus $x^2 y'' - 3x y' + 4y = 0$ ($x > 0$) dari $y_1 = x^2$; kasus $(1-x^2)y'' - 2x y' + 2y = 0$ ($|x| \lt 1$) dari $y_1 = x$; kasus $x^2 y'' + x y' + (x^2 - \frac{1}{4})y = 0$ dari $y_1 = x^{-1/2}\sin x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi faktor integral $F(x) = \exp(-\int p(x)\,dx)$ pada persamaan bentuk baku dengan $p(x) = a_1(x)/a_2(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $x^2 y'' - 3x y' + 4y = 0$, $p(x) = -3/x$, sehingga $e^{-\int (-3/x)\,dx} = x^3$ dan $y_2 = x^2 \int \frac{x^3}{x^4}\,dx = x^2 \ln x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan $(1-x^2)y'' - 2x y' + 2y = 0$ pada $(-1,1)$ dari $y_1 = x$: $p(x) = \frac{-2x}{1-x^2}$, $F(x) = \frac{1}{1-x^2}$, $y_2 = x \int \frac{dx}{x^2(1-x^2)} = -1 + \frac{x}{2}\ln\frac{1+x}{1-x}$. Latihan: selesaikan $x y'' + (1-x)y' - y = 0$ dari $y_1 = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori deret pangkat untuk mencari $y_1$ pertama (ditunda ke rumpun deret).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2 ke penerapan koefisien variabel Bab 16 dan Buku 06 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembatasan $x \neq 0$ atau $|x| \lt 1$ saat menyederhanakan integral fungsi rasional.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Reduksi Orde untuk Persamaan Tak Homogen</h3></summary>
  <p><strong>Catatan:</strong> Memakai substitusi $y = v(x) y_1(x)$ untuk langsung menurunkan orde PDB tak homogen menjadi PDB linier orde satu dalam $w = v'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan tak homogen orde dua sekaligus memperoleh solusi umum penuh hanya dari satu solusi homogen $y_1$ yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Langkah substitusi $y = v y_1, y' = v' y_1 + v y_1', y'' = v'' y_1 + 2v' y_1' + v y_1''$; penyederhanaan menjadi $y_1 w' + (2y_1' + p y_1)w = g(x)$; pemakaian faktor integrasi orde satu untuk memperoleh $w(x)$, lalu integrasi sekali lagi untuk $v(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi reduksi tak homogen mengubah $y(x)$ menjadi $v(x)y_1(x)$ dengan variabel bantu $w(x) = v'(x)$, menghilangkan suku $v$ karena $y_1$ memenuhi persamaan homogen.</p>
  <h4>Rumus &amp; prosedur</h4><p>$w' + \left(2\frac{y_1'}{y_1} + p(x)\right)w = \frac{g(x)}{y_1(x)}$, dengan faktor integrasi $\mu(x) = y_1^2 e^{\int p(x)\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan $y_1 = x$ solusi homogen dari $x^2 y'' - 2x y' + 2y = x^4 e^x$ ($x > 0$). Normalisasi memberi $g(x) = x^2 e^x$. Substitusi $y = vx, w = v'$ menghasilkan $w' = x e^x$, sehingga $w = (x-1)e^x + c_1$, $v = (x-2)e^x + c_1 x + c_2$, dan $y = (x^2 - 2x)e^x + c_1 x^2 + c_2 x$. Latihan: selesaikan $y'' - y' = e^x$ dari $y_1 = 1$.</p>
  <h4>Batas Cakupan</h4><p>Metode ini membutuhkan satu solusi homogen tak nol $y_1$; bila $y_1$ tidak diketahui, metode reduksi orde tidak dapat dimulai.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alternatif langsung terhadap variasi parameter Bab 5 bila hanya satu solusi homogen tersedia [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa menyimpan konstanta integrasi $c_1$ pada saat mengintegralkan $w(x)$, sehingga kehilangan komponen solusi homogen kedua $y_2$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Reduksi Orde Persamaan Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan homogen orde tiga menjadi persamaan orde dua dalam $w = v'$ ketika satu solusi $y_1$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penurunan sistematis koefisien persamaan orde dua hasil reduksi orde tiga dan penyelesaian hingga himpunan dasar tiga solusi.</p>
  <h4>Poin bahasan</h4><p>Substitusi $y = v y_1$ pada $y''' + p_2 y'' + p_1 y' + p_0 y = 0$; pembatalan koefisien $v$; pembentukan PDB orde dua dalam $w = v'$; penentuan $w_1, w_2$ lalu integrasi $y_2 = y_1 \int w_1\,dx$ dan $y_3 = y_1 \int w_2\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk PDB orde tiga dengan satu solusi $y_1$, variabel $w = v'$ memenuhi $y_1 w'' + (3y_1' + p_2 y_1)w' + (3y_1'' + 2p_2 y_1' + p_1 y_1)w = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib: koefisien $v$ harus sama dengan $y_1''' + p_2 y_1'' + p_1 y_1' + p_0 y_1 = 0$. Jika tidak nol, ekspansi turunan ketiga mengandung kesalahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y''' - 3y'' + 3y' - y = 0$ dengan $y_1 = e^x$, substitusi $y = v e^x$ menghasilkan $e^x v''' = 0$, sehingga $w'' = 0$, memberi $w_1 = 1, w_2 = x$, lalu $y_2 = x e^x, y_3 = \frac{1}{2}x^2 e^x$ (atau $x^2 e^x$). Latihan: reduksi $x^3 y''' - 3x^2 y'' + 6x y' - 6y = 0$ dari $y_1 = x$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup reduksi satu tahap dari orde tiga ke orde dua.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori Bab 3 sebagai prasyarat studi kasus orde tiga Bab 18 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung koefisien binomial pada aturan Leibniz $(v y_1)''' = v''' y_1 + 3v'' y_1' + 3v' y_1'' + v y_1'''$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Reflektif dan Pemeriksaan Kemandirian Linier</h3></summary>
  <p><strong>Catatan:</strong> Soal pembuktian singkat dan pemeriksaan Wronskian untuk memastikan solusi hasil reduksi orde bebas linier terhadap $y_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa setiap pasangan solusi hasil latihan membentuk himpunan dasar solusi pada interval $I$ melalui teorema Abel dan Wronskian.</p>
  <h4>Poin bahasan</h4><p>Pembuktian $W(y_1, y_2) = e^{-\int p(x)\,dx} \neq 0$ untuk $y_2 = y_1 \int \frac{e^{-\int p\,dx}}{y_1^2}\,dx$; evaluasi hubungan $y_2/y_1$ tidak konstan; penyusunan kunci verifikasi mandiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Abel menyatakan $W(x) = W(x_0)\exp(-\int_{x_0}^x p(t)\,dt)$ sehingga Wronskian tidak pernah berubah tanda atau menjadi nol di dalam $I$ jika $W(x_0) \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(y_1, y_2) = y_1(y_1' v + y_1 v') - (y_1 v)y_1' = y_1^2 v' = e^{-\int p(x)\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan bahwa pada soal $x^2 y'' + x y' - y = 0$ ($x > 0$) dengan $y_1 = x$, diperoleh $y_2 = x^{-1}$ dan $W(x, x^{-1}) = -2/x \neq 0$ yang sebanding dengan $e^{-\int (1/x)\,dx} = 1/x$. Latihan: verifikasi identitas Abel pada dua soal dari subbab B.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada verifikasi Wronskian pada interval terbuka bebas titik singular.</p>
  <h4>Keterkaitan</h4><p>Menautkan kembali ke teori Wronskian Buku 04 dan persiapan latihan variasi parameter Bab 13 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menghitung $W(y_1, y_2)$ di satu titik lalu menganggapnya cukup tanpa memastikan kontinuitas $p(x), q(x)$ pada seluruh interval.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Variasi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi bank latihan berjenjang untuk metode variasi parameter pada pemaksa trigonometri non-standar, logaritma, rasional, dan orde tiga.</p>
  <details>
  <summary><h3>A. Latihan Pemaksa Sekan, Kosekan, dan Tangen</h3></summary>
  <p><strong>Catatan:</strong> Latihan klasik variasi parameter yang mustahil diselesaikan oleh metode koefisien tak tentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan PDB orde dua berkoefisien konstan dengan suku pemaksa $\sec ax, \csc ax, \tan ax$ secara akurat lengkap dengan interval validitasnya.</p>
  <h4>Poin bahasan</h4><p>Soal $y'' + y = \sec x$, $y'' + 4y = \csc 2x$, $y'' + y = \tan^2 x$, dan $y'' + 9y = 3\sec 3x$; penyederhanaan identitas trigonometri sebelum integrasi; penulisan domain terbuka kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi trigonometri sekant/kosekan/tangen memiliki kutub sederhana berkala yang memecah garis real menjadi subinterval terbuka berpanjang $\pi/a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y'' + a^2 y = g(x)$, $y_1 = \cos ax, y_2 = \sin ax, W = a$, sehingga $u_1' = -\frac{1}{a}\sin ax\,g(x)$ dan $u_2' = \frac{1}{a}\cos ax\,g(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + 4y = \csc 2x$ ($0 \lt x \lt \pi/2$), $W = 2$, $u_1' = -\frac{1}{2}$, $u_2' = \frac{1}{2}\cot 2x$. Diperoleh $y_p = -\frac{1}{2}x\cos 2x + \frac{1}{4}\sin 2x \ln|\sin 2x|$. Latihan: selesaikan $y'' + y = \sec^3 x$ pada $(-\pi/2, \pi/2)$.</p>
  <h4>Batas Cakupan</h4><p>Solusi berlaku hanya pada satu cabang kontinu yang memuat titik referensi $x_0$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 5 sekaligus menghindari galat domain Bab 11 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan faktor frekuensi sudut $a$ dari $W = a$ saat $a \neq 1$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Pemaksa Eksponensial Terbagi dan Logaritma</h3></summary>
  <p><strong>Catatan:</strong> Menangani bentuk $e^{ax}/x$, $e^{ax}\ln x$, dan $e^{ax}/(1+e^x)$ yang sering muncul pada ujian analisis dan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan pemfaktoran eksponensial dengan integral parsial dan substitusi dalam variasi parameter.</p>
  <h4>Poin bahasan</h4><p>Soal $y'' - 2y' + y = \frac{e^x}{x}$ ($x > 0$), $y'' - 2y' + y = e^x \ln x$ ($x > 0$), dan $y'' - 3y' + 2y = \frac{1}{1+e^{-x}}$; trik faktorisasi $e^{rx}$ keluar dari integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk persamaan berakar kembar $r$, $y_1 = e^{rx}, y_2 = x e^{rx}$ memiliki Wronskian $W = e^{2rx}$, yang membatalkan faktor eksponensial pada $g(x) = e^{rx}h(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_1' = -x h(x)$ dan $u_2' = h(x)$, sehingga $y_p = e^{rx}\left(-\int x h(x)\,dx + x\int h(x)\,dx\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - 2y' + y = e^x \ln x$ ($x > 0$), $h(x) = \ln x$. Integrasi memberi $u_1' = -x\ln x \Rightarrow u_1 = -\frac{x^2}{2}\ln x + \frac{x^2}{4}$, dan $u_2' = \ln x \Rightarrow u_2 = x\ln x - x$. Jadi $y_p = e^x(\frac{x^2}{2}\ln x - \frac{3}{4}x^2)$. Latihan: selesaikan $y'' - 4y' + 4y = \frac{e^{2x}}{1+x^2}$.</p>
  <h4>Batas Cakupan</h4><p>Jika integral $\int h(x)\,dx$ tidak elementer (seperti $e^{-x^2}$), solusi dibiarkan dalam bentuk integral tentu kausal.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke integrasi kausal Bab 8 dan penaksiran bentuk $y_p$ Bab 15 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Gagal memanfaatkan pembatalan $e^{2rx}$ sehingga berhadapan dengan integrasi parsial berlapis yang tidak perlu.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Pemaksa Fungsi Rasional dan Persamaan Cauchy-Euler</h3></summary>
  <p><strong>Catatan:</strong> Memperluas latihan variasi parameter ke persamaan berkoefisien variabel setelah normalisasi baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketelitian membagi $f(x)$ dengan $x^2$ sebelum menggunakan variasi parameter pada persamaan Cauchy-Euler tak homogen.</p>
  <h4>Poin bahasan</h4><p>Soal $x^2 y'' - 2x y' + 2y = x^3 \ln x$ ($x > 0$), $x^2 y'' + x y' - y = x$ ($x > 0$), dan $x^2 y'' - x y' + y = 2x$ ($x > 0$); penggunaan integral $\ln x$ dan $x^k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku persamaan Cauchy-Euler adalah $y'' + \frac{b}{x}y' + \frac{c}{x^2}y = \frac{f(x)}{x^2}$ untuk $x > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $y_1 = x^{r_1}, y_2 = x^{r_2}$ ($r_1 \neq r_2$), Wronskian bernilai $W = (r_2 - r_1)x^{r_1 + r_2 - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x^2 y'' - 2x y' + 2y = x^3 \ln x$ ($x > 0$), $y_1 = x, y_2 = x^2, W = x^2$, dan $g(x) = x\ln x$. Diperoleh $u_1' = -x\ln x$ dan $u_2' = \ln x$, sehingga $y_p = x^3(\frac{1}{2}\ln x - \frac{3}{4})$. Latihan: selesaikan $x^2 y'' + x y' - y = \frac{1}{x+1}$ untuk $x > 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan Cauchy-Euler menyeluruh (termasuk kasus akar kompleks dan $x \lt 0$) berada pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan koreksi normalisasi Bab 11 dengan latihan lanjutan Bab 16 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memakai $f(x) = x^3 \ln x$ alih-alih $g(x) = x\ln x$ dalam rumus $u_1'$ dan $u_2'$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Pemaksa Tak Elementer dalam Bentuk Integral</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan soal yang hasilnya harus ditulis menggunakan integral tentu dengan variabel boneka $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun solusi partikular dan solusi masalah nilai awal yang rapi dalam bentuk integral tentu kausal saat antiturunan tertutup tidak ada.</p>
  <h4>Poin bahasan</h4><p>Soal $y'' + y = e^{-x^2}$ dengan $y(0)=0, y'(0)=0$; soal $y'' - y = \frac{1}{1+x^2}$; soal $y'' + 4y = \sin(x^2)$; penggunaan identitas selisih sinus $\sin(x-t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel integrasi boneka (dummy variable) $t$ dipakai untuk memisahkan batas atas evaluasi $x$ dari peubah integrasi di dalam tanda integral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y'' + y = g(x)$ dengan $y(x_0)=y'(x_0)=0$, solusi eksak adalah $y_p(x) = \int_{x_0}^x \sin(x-t) g(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + y = e^{-x^2}$ dengan $y(0)=1, y'(0)=-1$, solusi lengkapnya adalah $y(x) = \cos x - \sin x + \int_0^x \sin(x-t)e^{-t^2}\,dt$. Latihan: tulis solusi masalah nilai awal untuk $y'' - y = e^{x^2}$ dengan $y(0)=0, y'(0)=2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kuadratur numerik (Simpson/Gauss) untuk mengevaluasi integral tak elementer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung konsep fungsi Green kausal dari Bab 8 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis $\int_0^x \sin(x-x)g(x)\,dx$ atau membiarkan $x$ bertabrakan sebagai batas atas sekaligus variabel integrasi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Variasi Parameter Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Latihan sistem linier $3 \times 3$ menggunakan determinan Wronskian $W_1, W_2, W_3$ dan aturan Cramer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan secara utuh variasi parameter orde tiga pada persamaan berkoefisien konstan maupun variabel sederhana.</p>
  <h4>Poin bahasan</h4><p>Soal $y''' - y' = \tan x$ ($-\pi/2 \lt x \lt \pi/2$); soal $y''' + y' = \sec x$; penyusunan matriks Wronskian $3 \times 3$ dan evaluasi determinan kofaktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk orde tiga, $W_k(x)$ diperoleh dengan mengganti kolom ke-$k$ dari matriks Wronskian $W(x)$ oleh vektor kolom $[0, 0, g(x)]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_k'(x) = \frac{W_k(x)}{W(x)}$ untuk $k=1,2,3$, dan $y_p = u_1 y_1 + u_2 y_2 + u_3 y_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y''' - y' = e^{2x}$ (untuk verifikasi cepat sebelum pemaksa non-standar), $y_1 = 1, y_2 = e^x, y_3 = e^{-x}$ memberi $W = -2$, $W_1 = 2e^{2x}$, $W_2 = -e^x$, $W_3 = -e^{3x}$, sehingga $y_p = \frac{1}{6}e^{2x}$ (uji: $8/6 - 2/6 = 1$). Latihan: selesaikan $y''' + y' = \sec x$ menggunakan $y_1=1, y_2=\cos x, y_3=\sin x$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada orde tiga; sistem orde empat dikaji pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori perluasan Cramer Bab 6 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa meletakkan entri nol pada dua baris pertama kolom pengganti $[0, 0, g(x)]^T$ saat menghitung $W_k$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal Cerita dan Pemodelan Pembebanan Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan variasi parameter pada persoalan fisika dan rekayasa nyata dengan gaya luar berubah terhadap waktu, termasuk pulsa sesaat, pembebanan terputus, dan hambatan berubah.</p>
  <details>
  <summary><h3>A. Osilator Pegas-Massa dengan Gaya Luar Sekan atau Hiperbolik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis respon getaran mekanik akibat gaya paksa non-sinusoidal murni yang tak tertangani oleh koefisien tak tentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan persamaan gerak $m x'' + k x = F(t)$ dan menafsirkan solusi variasi parameter secara fisis dalam domain waktu aman.</p>
  <h4>Poin bahasan</h4><p>Identifikasi satuan SI ($m$ dalam kg, $k$ dalam N/m, $F(t)$ dalam N); normalisasi $g(t) = F(t)/m$; contoh gaya dorong peluncuran $F(t) = F_0\,\mathrm{sech}(t)$ atau gaya pulsa rasional $F(t) = \frac{F_0}{1+t^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami sistem adalah $\omega_0 = \sqrt{k/m}$ (rad/s), dan simpangan terbagi menjadi respon bebas $x_h(t)$ serta respon paksa $x_p(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$x_p(t) = \frac{1}{m\omega_0}\int_0^t \sin(\omega_0(t-\tau)) F(\tau)\,d\tau$ untuk kondisi awal diam $x(0)=0, x'(0)=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah massa $m = 2\,\text{kg}$ dengan pegas $k = 8\,\text{N/m}$ ($\omega_0 = 2\,\text{rad/s}$) diberi gaya $F(t) = 4\sec 2t\,\text{N}$ untuk $0 \le t \lt \pi/4$. Diperoleh $g(t) = 2\sec 2t$ dan $x_p(t) = \frac{1}{2}\cos 2t \ln|\cos 2t| + t\sin 2t$. Latihan: tafsirkan mengapa model pegas linier rusak saat $t \to \pi/4^-$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan redaman viskos untuk fokus pada respon murni; sistem teredam ditangani di subbab berikutnya dan resonansi penuh di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menyambung integrasi kausal Bab 8 dengan interpretasi fisis praktis [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi gaya luar $F(t)$ dengan massa $m$ sebelum menghitung integral variasi parameter.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian RLC Seri dengan Sumber Tegangan Pulsa Berubah</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan variasi parameter untuk menghitung muatan $q(t)$ dan arus $i(t)$ pada rangkaian RLC yang diberi tegangan peluruhan eksponensial terbagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dan menyelesaikan model muatan $L q'' + R q' + \frac{1}{C}q = E(t)$ dengan variasi parameter untuk sumber tegangan tak standar.</p>
  <h4>Poin bahasan</h4><p>Analogi mekanik-listrik ($L\leftrightarrow m, R\leftrightarrow c, 1/C\leftrightarrow k$); normalisasi $E(t)/L$; kasus tegangan transien $E(t) = E_0 e^{-\alpha t}/(1+t)$ pada $t \ge 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan kapasitor $q(t)$ (Coulomb) memenuhi PDB linier orde dua; arus listrik adalah $i(t) = q'(t)$ (Ampere).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rangkaian kritis ($R^2 = 4L/C$, $\lambda = R/(2L)$), $q_p(t) = \frac{1}{L}\int_0^t (t-\tau)e^{-\lambda(t-\tau)}E(\tau)\,d\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkaian RLC memiliki $L=1\,\text{H}, R=2\,\Omega, C=1\,\text{F}$ ($\lambda = 1$) dengan $q(0)=0, i(0)=0$ dan tegangan $E(t) = e^{-t}\ln(1+t)\,\text{V}$. Diperoleh $q_p(t) = e^{-t}\int_0^t (t-\tau)\ln(1+\tau)\,d\tau$. Latihan: hitung $q_p(1)$ dan $i_p(1)$ secara analitis.</p>
  <h4>Batas Cakupan</h4><p>Komponen $R, L, C$ diasumsikan linier dan invarian waktu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pola akar kembar Bab 13.B dalam konteks teknik elektro [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan persamaan muatan $q(t)$ dengan persamaan arus $i(t)$ yang membutuhkan turunan $E'(t)$ di ruas kanan.</p>
  </details>
  <details>
  <summary><h3>C. Balok Elastis Sederhana dengan Beban Terdistribusi Berubah</h3></summary>
  <p><strong>Catatan:</strong> Contoh statika struktur orde empat atau reduksi orde dua momen lentur untuk lendutan balok dengan beban non-seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan persamaan momen lentur $EI y'' = M(x)$ atau $EI y^{(4)} = q(x)$ dengan variasi parameter untuk beban terdistribusi sepotong demi sepotong.</p>
  <h4>Poin bahasan</h4><p>Beban merata sebagian pada bentang $[0, L]$; kontinuitas lendutan $y$, kemiringan $y'$, momen $M$, dan gaya geser $V$ di titik peralihan beban; penyederhanaan dengan fungsi tangga satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan lentur balok adalah $EI$ ($\text{N}\cdot\text{m}^2$), dan beban terdistribusi dinyatakan sebagai $q(x)$ ($\text{N/m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi lenturan dapat ditulis via fungsi Green atau integrasi kausal bertahap dari $x = 0$ ke $x$ tanpa melanggar syarat batas tumpuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah balok kantilever panjang $L$ dengan kekakuan konstan $EI$ menerima beban $q(x) = q_0$ pada $0 \le x \le L/2$ dan $0$ pada $L/2 \lt x \le L$. Bentuk solusi momen dan gaya geser disusun berkesinambungan di $x = L/2$. Latihan: tuliskan syarat pencocokan di titik $x = L/2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk teori balok Euler-Bernoulli lendutan kecil; efek geser Timoshenko di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemaksa piecewise Bab 9 ke masalah struktur orde empat menuju Bab 19 [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan momen atau kemiringan balok melompat tak kontinu di titik perubahan beban $x = L/2$.</p>
  </details>
  <details>
  <summary><h3>D. Pembebanan Kejut Berdurasi Singkat dan Model Impuls Halus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gaya kejut berdurasi $\varepsilon$ dengan respon fungsi Green kausal variasi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung respon sistem orde dua terhadap pulsa segi empat dan pulsa halus berluas satuan $I_0$, lalu mengamati limit saat $\varepsilon \to 0^+$.</p>
  <h4>Poin bahasan</h4><p>Definisi pulsa segi empat $F_\varepsilon(t) = I_0/\varepsilon$ pada $[t_0, t_0+\varepsilon]$; evaluasi integral konvolusi variasi parameter; kemunculan sifat loncat kecepatan sebesar $I_0/m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Impuls total suatu gaya pulsa adalah $I_0 = \int_{t_0}^{t_0+\varepsilon} F(t)\,dt$ ($\text{N}\cdot\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk osilator tak teredam mula-mula diam, saat $t > t_0 + \varepsilon$: $x(t) = \frac{I_0}{m\omega_0\varepsilon}\int_{t_0}^{t_0+\varepsilon}\sin(\omega_0(t-\tau))\,d\tau \to \frac{I_0}{m\omega_0}\sin(\omega_0(t-t_0))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah massa $m = 1\,\text{kg}, k = 1\,\text{N/m}$ dikenai pulsa $F(t) = 10\,\text{N}$ selama $t \in [0, 0{,}1]\,\text{s}$ ($I_0 = 1\,\text{N}\cdot\text{s}$). Bandingkan $x(1)$ eksak dari pulsa dengan aproksimasi impuls $\sin(1)$. Latihan: hitung selisih relatifnya.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan distribusi delta Dirac formal dibahas pada rumpun transformasi Laplace.</p>
  <h4>Keterkaitan</h4><p>Menjembatani fungsi Green kausal Bab 8 dengan analisis pulsa mekanik [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan simpangan $x(t)$ ikut melompat saat pulsa sangat singkat, padahal hanya kecepatan $x'(t)$ yang mengalami lonjakan di limit impuls.</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan Sistem dengan Parameter Redaman Berubah</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana variasi parameter dan reduksi orde tetap bekerja ketika koefisien redaman berubah terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan persamaan osilator teredam berkoefisien berubah ketika satu solusi homogen diketahui dari analisis fisik.</p>
  <h4>Poin bahasan</h4><p>Persamaan $y'' + p(t)y' + q(t)y = g(t)$ dengan redaman meluruh atau membesar; reduksi orde untuk menemukan solusi kedua; variasi parameter untuk mencari respon terhadap gaya luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien redaman efektif waktu $p(t) = c(t)/m$ menentukan laju peluruhan Wronskian melalui identitas Abel $W(t) = W(0)\exp(-\int_0^t p(\tau)\,d\tau)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungan langkah: cari $y_2$ lewat reduksi orde, lalu substitusi $(y_1, y_2)$ dan $W(t)$ ke integral variasi parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem dengan persamaan $t^2 y'' + t y' - y = t^2$ ($t > 0$) memiliki solusi homogen $y_1 = t$. Reduksi orde memberi $y_2 = t^{-1}$ ($W = -2/t$), dan variasi parameter dengan $g(t) = 1$ memberi $y_p = \frac{1}{3}t^2$. Latihan: verifikasi solusi dengan kondisi awal $y(1)=1, y'(1)=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem redaman tak linier (misalnya gesekan kering Coulomb atau Rayleigh).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 16 dan Bab 17 (gabungan reduksi dan variasi) [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap Wronskian konstan hanya karena persamaannya mirip osilator teredam klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Strategi Menaksir dan Memilih Bentuk Solusi Partikular</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan keputusan strategis sebelum berhitung: kapan memakai koefisien tak tentu, kapan langsung memakai variasi parameter, dan bagaimana menaksir perilaku asimtotik solusi partikular.</p>
  <details>
  <summary><h3>A. Pohon Keputusan Pemilihan Metode</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria praktis memilih antara koefisien tak tentu, reduksi orde, variasi parameter, atau metode hybrid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode penyelesaian paling ringkas dan aman dalam waktu singkat dengan memeriksa koefisien dan jenis fungsi pemaksa.</p>
  <h4>Poin bahasan</h4><p>Uji 1: apakah koefisien konstan? Uji 2: apakah $g(x)$ anggota keluarga UC (polinomial, eksponensial, sinus/kosinus)? Uji 3: apakah seluruh himpunan dasar homogen diketahui? Penggabungan linearitas (superposisi) untuk memecah $g(x) = g_1(x) + g_2(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi pemaksa menyatakan bahwa jika $L[y_{p1}] = g_1$ dan $L[y_{p2}] = g_2$, maka $y_p = y_{p1} + y_{p2}$ memenuhi $L[y_p] = g_1 + g_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan efisien: selesaikan $g_1$ (keluarga UC) dengan koefisien tak tentu dan $g_2$ (di luar UC) dengan variasi parameter, lalu jumlahkan $y_p = y_{p1} + y_{p2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' + y = 3x^2 - 1 + \sec x$, gunakan koefisien tak tentu untuk $3x^2 - 1$ (didapat $y_{p1} = 3x^2 - 7$) dan variasi parameter untuk $\sec x$ (didapat $y_{p2} = x\sin x + \cos x\ln|\cos x|$). Latihan: klasifikasikan metode optimal untuk empat persamaan campuran.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi Laplace atau metode deret pangkat.</p>
  <h4>Keterkaitan</h4><p>Menyintesis alur kerja Bab 5, Bab 10, dan Bab 13 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Memaksakan variasi parameter pada seluruh suku $3x^2 - 1 + \sec x$ sehingga melakukan banyak integrasi parsial polinomial yang rawan salah hitung.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir Orde Besar dan Perilaku Asimtotik $y_p(x)$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan struktur rumus variasi parameter untuk memperkirakan laju tumbuh atau meluruhnya $y_p$ saat $x \to \infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi secara kualitatif apakah solusi partikular akan meluruh, berosilasi terbatas, atau meledak tanpa menyelesaikan integral rumit.</p>
  <h4>Poin bahasan</h4><p>Analisis batas $|y_p(x)| \le \int_{x_0}^x |G(x,t)|\,|g(t)|\,dt$; perbandingan laju tumbuh $g(t)$ terhadap redaman $e^{-\alpha(x-t)}$ pada kernel Green; uji kewajaran jawaban numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel Green kausal $G(x,t)$ mengukur pengaruh satuan pemaksa pada posisi $t$ terhadap respon pada posisi $x \ge t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $|G(x,t)| \le M e^{-\alpha(x-t)}$ dengan $\alpha > 0$ dan $|g(t)| \le K$, maka $|y_p(x)| \le \frac{MK}{\alpha}(1 - e^{-\alpha(x-x_0)}) \le \frac{MK}{\alpha}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + 3y' + 2y = \frac{1}{1+x^2}$ ($x \ge 0$), $G(x,t) = e^{-(x-t)} - e^{-2(x-t)} > 0$. Karena $g(t) \to 0$ dan $\alpha = 1 > 0$, solusi $y_p(x)$ pasti terbatas dan menuju $0$ saat $x \to \infty$. Latihan: buktikan keterbatasan $y_p(x)$ untuk $y'' + 2y' + 2y = \tanh x$.</p>
  <h4>Batas Cakupan</h4><p>Taksiran kualitatif ini bukan pengganti nilai eksak bila ketelitian numerik tinggi diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat kernel Green Bab 8 sebagai alat verifikasi hasil [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa $y_p(x)$ selalu menuju $0$ ketika $g(x) \to 0$ tanpa mengecek apakah sistem memiliki mode tak teredam ($\alpha = 0$) atau tak stabil ($\alpha \lt 0$).</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Penyederhanaan Aljabar dan Identitas Integrasi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan identitas eksponensial, hiperbolik, dan trigonometri untuk meringkas hasil integral variasi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan bentuk mentah $y_p = u_1 y_1 + u_2 y_2$ menjadi ekspresi paling ringkas dan mudah diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan bentuk $\sinh, \cosh$ versus $e^x, e^{-x}$; pembatalan otomatis suku silang pada $\sin x\cos x$; deteksi suku homogen tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik $y_p(x)$ adalah representasi paling singkat tanpa suku yang berada di dalam ruang solusi homogen $\mathcal{S}_h$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh identitas berguna: $y_p(x) = \cosh x \int g(t)\sinh t\,dt - \sinh x \int g(t)\cosh t\,dt = \int g(t)\sinh(x-t)\,dt$ untuk $y'' - y = g(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - y = \frac{1}{\cosh x}$, memakai basis hiperbolik menghasilkan $y_p(x) = x\sinh x - \cosh x \ln(\cosh x)$, jauh lebih ringkas daripada bentuk eksponensial mentah. Latihan: ubah $y_p(x)$ dari basis $(e^x, e^{-x})$ ke basis $(\cosh x, \sinh x)$ dan periksa ekuivalensinya modulo $y_h$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penyederhanaan simbolik; konversi basis tidak mengubah nilai unik masalah syarat awal.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketelitian teknis pada latihan Bab 13 dan Bab 14 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua bentuk $y_p$ salah satu pasti keliru padahal selisihnya hanya merupakan kombinasi linier $y_1, y_2$.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Silang dengan Metode Diferensiasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Strategi memeriksa $y_p$ yang sudah didapat dengan menghitung $y_p'$ dan $y_p''$ secara terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji substitusi balik yang efisien untuk memastikan $y_p$ memenuhi PDB asli 100 persen tanpa kesalahan koefisien.</p>
  <h4>Poin bahasan</h4><p>Penerapan langsung sifat kendala Lagrange saat menurunkan $y_p$ hasil variasi parameter; pengecekan pada dua titik uji numerik (misalnya $x=0$ dan $x=\pi/4$); deteksi salah tanda sebelum menulis jawaban akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji residu didefinisikan sebagai $R(x) = L[y_p](x) - g(x)$, yang harus identik bernilai $0$ pada seluruh interval validitas $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: bila $y_p = u_1 y_1 + u_2 y_2$ dari variasi parameter, cek terlebih dahulu $u_1' y_1 + u_2' y_2 = 0$, lalu $u_1' y_1' + u_2' y_2' = g(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kandidat $y_p = -\cos x \ln|\sec x + \tan x|$ pada $y'' + y = \sec x$, turunan pertama memberi $y_p' = \sin x \ln|\sec x + \tan x| - 1$, dan turunan kedua $y_p'' = \cos x\ln|\sec x + \tan x| + \tan x\sin x = -y_p + \sec x - \cos x$ (deteksi langsung adanya kesalahan!). Latihan: perbaiki kandidat agar residu $R(x) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Uji pada titik numerik saja tidak membuktikan identitas untuk semua $x$, tetapi sangat efektif menangkap salah tanda atau salah faktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol wajib penutup di setiap latihan Bab 12, Bab 13, dan daftar periksa Bab 20 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung menguji $y_p$ dengan mensubstitusikan satu nilai $x$ tertentu yang kebetulan membuat suku salah bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Perangkap Solusi Palsu pada Soal Tak Linier</h3></summary>
  <p><strong>Catatan:</strong> Penegasan batas teoritis mengapa superposisi dan variasi parameter tidak dapat dipinjam begitu saja ke PDB tak linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk PDB yang tampak mirip linier namun melanggar prinsip superposisi sehingga tidak boleh dikerjakan dengan variasi parameter.</p>
  <h4>Poin bahasan</h4><p>Uji linearitas operator $L[c_1 y_1 + c_2 y_2] = c_1 L[y_1] + c_2 L[y_2]$; contoh kegagalan pada $y'' + y^2 = \sec x$ dan $y y'' + y = \tan x$; konsekuensi tidak adanya Wronskian global.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan diferensial orde dua disebut linier hanya jika berbentuk $a_2(x)y'' + a_1(x)y' + a_0(x)y = f(x)$, linear terhadap $y, y', y''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suku seperti $y^2$, $\sin y$, atau $y y'$ membuat $L[y_h + y_p] \neq L[y_h] + L[y_p]$, sehingga menghentikan seluruh kerangka variasi parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' + y^2 = 0$, dua solusi $y_1 = 0$ dan $y_2(x) = -6/x^2$ ada, tetapi jumlah atau kelipatan konstanta $2y_2 = -12/x^2$ menghasilkan $2y_2'' + (2y_2)^2 = -72/x^4 + 144/x^4 \neq 0$. Latihan: identifikasi mana di antara lima persamaan diberikan yang memenuhi syarat variasi parameter.</p>
  <h4>Batas Cakupan</h4><p>Metode gangguan atau linearisasi di sekitar titik kesetimbangan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penalaran strategis sebelum masuk ke penerapan berkoefisien variabel Bab 16 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien berupa fungsi $x$ (seperti $x^2 y''$) sebagai ketaklinieran, padahal tetap linier selama linear dalam $y$ dan turunannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Reduksi Orde dan Model Berkoefisien Variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan reduksi orde pada persamaan diferensial linier klasik berkoefisien variabel seperti Legendre, Chebyshev, Hermite, dan Bessel orde setengah bulat sebagai landasan metode terapan.</p>
  <details>
  <summary><h3>A. Persamaan Legendre dan Solusi Kedua $Q_n(x)$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan reduksi orde untuk membangun solusi kedua Legendre $Q_0(x)$ dan $Q_1(x)$ pada interval $(-1, 1)$ dari polinomial Legendre.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan solusi bebas linier kedua dari persamaan Legendre $(1-x^2)y'' - 2x y' + n(n+1)y = 0$ pada $(-1, 1)$ menggunakan rumus reduksi orde.</p>
  <h4>Poin bahasan</h4><p>Normalisasi $p(x) = -2x/(1-x^2)$; perhitungan faktor Abel $e^{-\int p(x)\,dx} = 1/(1-x^2)$; kasus $n=0$ ($P_0(x) = 1$) dan $n=1$ ($P_1(x) = x$); sifat singularitas logaritmik di $x = \pm 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Legendre jenis kedua $Q_n(x)$ adalah solusi bebas linier terhadap polinomial $P_n(x)$ pada $(-1, 1)$ yang tidak terbatas saat $x \to \pm 1^-$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=0$, $y_2 = \int \frac{dx}{1-x^2} = \frac{1}{2}\ln\frac{1+x}{1-x} = Q_0(x)$. Untuk $n=1$, $y_2 = x\int \frac{dx}{x^2(1-x^2)} = -1 + \frac{x}{2}\ln\frac{1+x}{1-x} = Q_1(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi bahwa $Q_0(x) = \mathrm{artanh}(x)$ memenuhi $(1-x^2)Q_0'' - 2x Q_0' = 0$ pada $(-1, 1)$. Latihan: buktikan bahwa $Q_1(x)$ memenuhi persamaan Legendre orde $n=1$ dan tidak terbatas saat $x \to 1^-$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan deret hipergeometrik atau teori ortogonalitas Sturm-Liouville polinomial Legendre.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dan Bab 12.B dengan aplikasi fisika matematis [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan konstanta $-1$ dalam $Q_1(x)$ dengan mengira itu kelipatan $P_1(x) = x$, padahal $-1$ bukan kelipatan $x$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Hermite Orde Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan reduksi orde pada persamaan osilator harmonik kuantum tereduksi $y'' - 2x y' + 2ny = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari solusi kedua persamaan Hermite untuk $n=0$ dan $n=1$ dalam bentuk integral fungsi galat atau deret tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Identifikasi $p(x) = -2x$; faktor Abel $e^{-\int (-2x)\,dx} = e^{x^2}$; kasus $n=0$ ($H_0 = 1$) yang menghasilkan integral tak elementer $\int_0^x e^{t^2}\,dt$; kasus $n=1$ ($H_1 = 2x$).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Hermite orde $n$ adalah $y'' - 2x y' + 2n y = 0$ pada $\mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=0$: $y_2(x) = \int_0^x e^{t^2}\,dt$. Untuk $n=1$: $y_2(x) = x\int \frac{e^{x^2}}{x^2}\,dx = -e^{x^2} + 2x\int_0^x e^{t^2}\,dt$ (integrasi parsial).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=1$ dengan $y_1 = x$, integrasi parsial $\int x^{-2} e^{x^2}\,dx = -x^{-1}e^{x^2} + 2\int e^{x^2}\,dx$ memberi $y_2 = -e^{x^2} + 2x\int_0^x e^{t^2}\,dt$. Latihan: cek bahwa $y_2(0) = -1, y_2'(0) = 0$ dan $W(x, y_2)(0) = 1$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat polinomial Hermite penuh untuk $n$ umum ditunda ke bab fungsi khusus.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan kasus integral tak elementer Bab 13.D [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Tanda salah saat menghitung $e^{-\int (-2x)\,dx}$ menjadi $e^{-x^2}$ alih-alih $e^{+x^2}$.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Bessel Orde Setengah Bulat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi bebas linier kedua untuk persamaan Bessel orde $\nu = \frac{1}{2}$ dari solusi elementer $x^{-1/2}\sin x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan reduksi orde bahwa pasangan $x^{-1/2}\sin x$ dan $x^{-1/2}\cos x$ membentuk himpunan dasar solusi persamaan Bessel orde $1/2$ pada $x > 0$.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku $y'' + \frac{1}{x}y' + (1 - \frac{1}{4x^2})y = 0$; faktor Abel $e^{-\int (1/x)\,dx} = 1/x$; pembatalan faktor $1/x$ terhadap $y_1^2 = x^{-1}\sin^2 x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Bessel orde $\nu$ adalah $x^2 y'' + x y' + (x^2 - \nu^2)y = 0$ untuk $x > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_2(x) = \frac{\sin x}{\sqrt{x}} \int \frac{1/x}{(\sin^2 x)/x}\,dx = \frac{\sin x}{\sqrt{x}}\int \csc^2 x\,dx = -\frac{\cos x}{\sqrt{x}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung Wronskian $W(x^{-1/2}\sin x, x^{-1/2}\cos x) = -1/x$, cocok persis dengan rumus Abel $c/x$. Latihan: ulangi proses reduksi orde untuk $\nu = \frac{3}{2}$ mulai dari $y_1 = x^{-1/2}(\frac{\sin x}{x} - \cos x)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi Bessel orde bilangan bulat $J_n, Y_n$ yang memerlukan metode Frobenius.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju persamaan fungsi khusus dan Buku 06 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $x^2 y'' + x y' + (x^2 - \frac{1}{4})y = 0$ dengan $x^2$ sebelum membaca $p(x) = 1/x$.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Chebyshev Orde Satu dan Dua</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan reduksi orde pada $(1-x^2)y'' - x y' + n^2 y = 0$ untuk menemukan solusi bebas linier berupa sinus atau kosinus dari $\arccos x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan Chebyshev untuk $n=1$ dan $n=2$ pada $(-1, 1)$ menggunakan reduksi orde dan substitusi trigonometri.</p>
  <h4>Poin bahasan</h4><p>Normalisasi $p(x) = -x/(1-x^2)$; faktor Abel $e^{-\int p\,dx} = (1-x^2)^{-1/2}$; penggunaan $T_1(x) = x$ dan $T_2(x) = 2x^2 - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial Chebyshev jenis pertama $T_n(x) = \cos(n\arccos x)$ memenuhi $(1-x^2)y'' - x y' + n^2 y = 0$ pada $(-1, 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=1, y_1 = x$: $y_2(x) = x\int \frac{dx}{x^2\sqrt{1-x^2}} = -\sqrt{1-x^2}$ (solusi $\sin(\arccos x)$).</p>
  <h4>Contoh &amp; latihan</h4><p>Subtitusi $x = \cos\theta$ ($dx = -\sin\theta\,d\theta$) mengubah $\int \frac{dx}{x^2\sqrt{1-x^2}} = -\int \sec^2\theta\,d\theta = -\tan\theta = -\frac{\sqrt{1-x^2}}{x}$, sehingga $y_2 = -\sqrt{1-x^2}$. Latihan: terapkan reduksi orde pada $n=0$ untuk memperoleh $y_2 = \arccos x$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada interval terbuka $(-1, 1)$ karena titik ujung $x = \pm 1$ merupakan titik singular reguler.</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan teknik reduksi persamaan Legendre pada subbab A [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengambil akar positif $\sqrt{1-x^2}$ di luar domain $(-1, 1)$ sehingga memunculkan bilangan kompleks yang tak diminta.</p>
  </details>
  <details>
  <summary><h3>E. Mengenali Struktur Self-Adjoint dalam Reduksi Orde</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana penulisan persamaan dalam bentuk Sturm-Liouville $(r(x)y')' + s(x)y = 0$ menyederhanakan faktor Abel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan orde dua menjadi bentuk self-adjoint agar rumus reduksi orde terbaca langsung sebagai $y_2 = y_1 \int \frac{dx}{r(x) y_1^2}$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi fungsi bobot $r(x) = e^{\int p(x)\,dx}$; sifat $W(y_1, y_2) = C/r(x)$; aplikasi cepat pada persamaan Legendre ($r(x) = 1-x^2$), Bessel ($r(x) = x$), dan Laguerre ($r(x) = x e^{-x}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk self-adjoint adalah $(r(x)y')' + s(x)y = 0$ dengan $r(x) > 0$ pada $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_2(x) = y_1(x) \int \frac{dx}{r(x) y_1(x)^2}$, sebab faktor Abel bernilai $e^{-\int (r'/r)\,dx} = 1/r(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan Laguerre $x y'' + (1-x)y' + n y = 0$, kalikan dengan $e^{-x}$ untuk memperoleh $(x e^{-x} y')' + n e^{-x} y = 0$ sehingga $r(x) = x e^{-x}$. Untuk $n=0$ ($y_1=1$), langsung didapat $y_2 = \int \frac{e^x}{x}\,dx$. Latihan: ubah persamaan Hermite ke bentuk self-adjoint dan tuliskan $r(x)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori nilai eigen Sturm-Liouville berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh pola Bab 16 menjadi satu rumus tunggal yang ringkas [S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan suku $s(x)$ dengan faktor pengintegralan $e^{\int p(x)\,dx}$ saat memeriksa ulang bentuk self-adjoint.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Strategi Gabungan Reduksi Orde dan Variasi Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan dua metode inti buku ini untuk menyelesaikan PDB linier tak homogen berkoefisien variabel ketika hanya satu solusi homogen yang diketahui di awal.</p>
  <details>
  <summary><h3>A. Alur Dua Tahap: Cari $y_2$, Lalu Cari $y_p$</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan kerja terstruktur saat menghadapi soal $a_2 y'' + a_1 y' + a_0 y = f(x)$ dengan satu petunjuk $y_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur dua tahap secara rapi: menemukan $y_2$ lewat reduksi orde, lalu membangun $y_p$ lewat variasi parameter.</p>
  <h4>Poin bahasan</h4><p>Tahap 0: normalisasi ke bentuk baku $g(x) = f(x)/a_2(x)$; Tahap 1: hitung $y_2 = y_1 \int \frac{e^{-\int p\,dx}}{y_1^2}\,dx$ dan pastikan $W(y_1, y_2) = e^{-\int p\,dx}$; Tahap 2: hitung $u_1, u_2$ lalu $y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur hibrida adalah rangkaian penyelesaian PDB tak homogen yang memanfaatkan satu solusi homogen awal $y_1$ untuk menurunkan baik $y_2$ maupun $y_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Percepatan penting: jangan hitung ulang $W$ dari determinan setelah reduksi orde selesai; gunakan langsung $W(x) = e^{-\int p(x)\,dx}$ (jika pengali luar $y_2$ dipilih $1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x^2 y'' - 2x y' + 2y = x^4 \sec x$ (atau $x^4/\ln x$ pada $x > 1$) dengan $y_1 = x$: normalisasi $g(x) = x^2/\ln x$, reduksi memberi $y_2 = x^2$ dengan $W = x^2$, lalu variasi parameter memberi $u_1' = -x^2/\ln x$ dan $u_2' = x/\ln x$ dalam bentuk integral tentu. Latihan: selesaikan $x^2 y'' - 3x y' + 4y = x^4$ ($x > 0$) dari $y_1 = x^2$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku efektif untuk orde dua; pada orde tinggi, alur reduksi berulang sering lebih panjang daripada metode Cramer langsung bila semua $y_k$ tersedia.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 2, Bab 5, dan Bab 12.C dalam satu protokol terpadu [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengubah faktor konstanta pada $y_2$ tanpa menyesuaikan kembali nilai $W(x)$ di tahap variasi parameter.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Efisiensi: Hibrida versus Reduksi Tak Homogen Langsung</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua jalan sah untuk menyelesaikan PDB tak homogen dari satu solusi homogen $y_1$: alur dua tahap versus substitusi $y = v y_1$ sekali jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jalur perhitungan yang lebih ringkas sesuai bentuk fungsi $g(x)$ dan kesederhanaan faktor Abel.</p>
  <h4>Poin bahasan</h4><p>Jumlah integral yang dibutuhkan pada masing-masing metode; kemudahan memanfaatkan tabel fungsi Green kausal pada metode dua tahap; risiko salah hitung aljabar pada substitusi $y = v y_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode reduksi tak homogen langsung memecahkan satu PDB orde satu untuk $w = v'$ lalu mengintegralkan $v = \int w\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua metode selalu menghasilkan himpunan solusi umum identik: $y = y_1\int\left(\frac{1}{\mu}\int \mu\frac{g}{y_1}\,dx\right)dx$, di mana $\mu = y_1^2 e^{\int p\,dx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y'' - 2y' + y = \frac{e^x}{x}$ ($x > 0$) dengan $y_1 = e^x$: reduksi langsung memberi $v'' = 1/x \Rightarrow v' = \ln x + c_1 \Rightarrow v = x\ln x - x + c_1 x + c_2$, jauh lebih singkat daripada menghitung $y_2$, $W$, $u_1$, dan $u_2$. Latihan: bandingkan jumlah langkah keduanya pada $(1-x)y'' + x y' - y = (1-x)^2$ dari $y_1 = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Pada soal yang meminta fungsi Green $G(x,t)$ secara eksplisit, alur dua tahap tetap lebih unggul.</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode Bab 12.C dengan pohon keputusan Bab 15.A [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap salah satu metode menghasilkan solusi yang berbeda padahal keduanya hanya berbeda urutan pengintegralan (integral berulang versus integral parsial).</p>
  </details>
  <details>
  <summary><h3>C. Menyederhanakan Soal dengan Menebak Solusi Homogen Pertama</h3></summary>
  <p><strong>Catatan:</strong> Kiat mengenali solusi homogen sederhana $y_1$ seperti $1, x, e^x, e^{-x}$ dari jumlah koefisien persamaan sebelum menjalankan alur hibrida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan solusi homogen pertama $y_1$ secara cepat melalui uji koefisien lalu menyelesaikan persamaan penuh dengan alur hibrida.</p>
  <h4>Poin bahasan</h4><p>Uji $y_1 = 1 \iff a_0(x) = 0$; uji $y_1 = x \iff a_1(x) + x a_0(x) = 0$; uji $y_1 = e^x \iff a_2(x) + a_1(x) + a_0(x) = 0$; uji $y_1 = e^{-x} \iff a_2(x) - a_1(x) + a_0(x) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji jumlah koefisien adalah pengecekan aljabar cepat terhadap kandidat solusi sederhana pada operator $L[y] = a_2 y'' + a_1 y' + a_0 y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y_1 = e^{mx}$, syarat menjadi solusi homogen adalah $a_2(x)m^2 + a_1(x)m + a_0(x) \equiv 0$ untuk semua $x \in I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x-1)y'' - x y' + y = (x-1)^2$ ($x > 1$), jumlah koefisien $(x-1) + (-x) + 1 = 0$, sehingga $y_1 = e^x$ langsung ditemukan. Reduksi memberi $y_2 = x$, lalu variasi parameter memberi $y_p = -x^2 - 1$. Latihan: cari $y_1$ untuk $(x^2 - 1)y'' - 2x y' + 2y = 0$ menggunakan uji koefisien.</p>
  <h4>Batas Cakupan</h4><p>Uji ini hanya mendeteksi kandidat sederhana; tidak menggantikan metode deret untuk solusi non-elementer.</p>
  <h4>Keterkaitan</h4><p>Menyediakan langkah pra-pengerjaan yang sering muncul pada soal ujian Buku 05 dan Buku 06 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa setelah koefisien tidak sama di satu titik numerik tanpa mengecek kesamaan identik sebagai fungsi $x$.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Masalah Nilai Awal dalam Alur Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan syarat awal $y(x_0) = y_0, y'(x_0) = v_0$ secara langsung di batas bawah integral tentu agar lebih tahan galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun solusi masalah nilai awal lengkap untuk PDB berkoefisien variabel dari satu solusi $y_1$ tanpa kehilangan konstanta integrasi.</p>
  <h4>Poin bahasan</h4><p>Penetapan titik acuan $x_0$ pada domain $I$; pemakaian batas bawah $x_0$ pada integral reduksi orde $y_2(x) = y_1(x)\int_{x_0}^x \frac{e^{-\int_{x_0}^t p(s)\,ds}}{y_1(t)^2}\,dt$; sifat $y_2(x_0) = 0, y_2'(x_0) = 1/y_1(x_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis ternormalisasi di $x_0$ memudahkan penentuan konstanta syarat awal karena sebagian nilai di $x_0$ otomatis nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $y_2(x_0) = 0$ dan $y_p(x_0) = y_p'(x_0) = 0$, maka $c_1 = y_0/y_1(x_0)$ dan $c_2 = y_1(x_0)(v_0 - c_1 y_1'(x_0))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(x-1)y'' - x y' + y = 0$ dengan $y(0) = 2, y'(0) = 1$ dan $y_1 = e^x$, pilih $y_2(x) = x - 1 + e^x$ atau langsung $y_2(x) = x$ (lebih sederhana). Solusi umum $y = c_1 e^x + c_2 x$ memberi $c_1 = 2, c_2 = -1$, jadi $y = 2e^x - x$. Latihan: selesaikan dengan syarat $y(2)=0, y'(2)=1$ dan $g(x) = 1$ pada $(1, \infty)$.</p>
  <h4>Batas Cakupan</h4><p>Titik awal $x_0$ tidak boleh berupa titik singular tempat $a_2(x_0) = 0$ atau $y_1(x_0) = 0$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik batas bawah kausal Bab 8 pada kasus berkoefisien variabel [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Memilih $x_0$ tempat $y_1(x_0) = 0$ sebagai batas bawah integral reduksi orde sehingga integralnya divergen.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Menyeluruh Hasil Hibrida dengan Uji Abel dan Residu</h3></summary>
  <p><strong>Catatan:</strong> Dua lapis pemeriksaan akhir untuk menjamin tidak ada cacat pada tahap reduksi maupun tahap variasi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran $y_2$ dengan identitas Abel dan kebenaran $y_p$ dengan uji residu operator $L[y_p] - g(x) = 0$.</p>
  <h4>Poin bahasan</h4><p>Pengecekan $W(y_1, y_2)$ terhadap $C e^{-\int p(x)\,dx}$; uji substitusi $y_p$ ke bentuk awal $a_2 y_p'' + a_1 y_p' + a_0 y_p = f(x)$; pengecekan syarat awal akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji residu ganda adalah pemeriksaan terpisah atas bagian homogen ($L[y_h] = 0$) dan bagian khusus ($L[y_p] = g$) sebelum penggabungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi akhir sah bila dan hanya bila $L[y_h] = 0$, $W(y_1, y_2) \neq 0$ di seluruh $I$, $L[y_p] = g$, dan $(y(x_0), y'(x_0)) = (y_0, v_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh subbab C, $y_h = c_1 e^x + c_2 x$ memiliki $W = e^x(1 - x)$, cocok dengan faktor Abel $\exp(\int \frac{x}{x-1}\,dx) = (x-1)e^x$ (tanda minus diserap konstanta). Untuk $y_p = -x^2 - 1$, substitusi langsung memberi $(x-1)(-2) - x(-2x) + (-x^2 - 1) = x^2 - 2x + 1 = (x-1)^2$, sehingga residu $R(x) = 0$ identik pada $(1, \infty)$. Latihan: lakukan uji Abel dan residu untuk $(x-1)y'' - x y' + y = 2(x-1)^2 e^x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian stabilitas numerik untuk perhitungan titik mengambang (floating point).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus kerja metode gabungan sebelum kajian kasus orde tinggi Bab 18 dan Bab 19 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji residu ke persamaan awal yang belum dinormalisasi, sehingga salah membagi $a_2(x)$ tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Persamaan Orde Tiga dengan Satu Solusi Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh satu masalah menyeluruh PDB linier tak homogen orde tiga berkoefisien variabel dari hanya satu solusi homogen awal hingga solusi lengkap.</p>
  <details>
  <summary><h3>A. Perumusan Masalah dan Normalisasi Domain</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan persamaan studi kasus $x^3 y''' - 3x^2 y'' + 6x y' - 6y = x^4 \ln x$ ($x > 0$) dengan satu solusi homogen $y_1 = x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi $y_1 = x$ sebagai solusi homogen, menentukan domain kontinu, dan menormalisasi suku pemaksa menjadi bentuk baku.</p>
  <h4>Poin bahasan</h4><p>Uji $L[x] = 0$; pembagian dengan $x^3$ menghasilkan $y''' - \frac{3}{x}y'' + \frac{6}{x^2}y' - \frac{6}{x^3}y = x\ln x$; identifikasi domain $I = (0, \infty)$ karena titik singular $x=0$ dan fungsi $\ln x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku orde tiga adalah $y''' + p_2(x)y'' + p_1(x)y' + p_0(x)y = g(x)$ dengan $p_2 = -3/x, p_1 = 6/x^2, p_0 = -6/x^3, g(x) = x\ln x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek $y_1 = x$: $y_1' = 1, y_1'' = 0, y_1''' = 0$, sehingga $0 - 0 + 6(1)/x^2 - 6(x)/x^3 = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pastikan pada $x = 1$, seluruh koefisien hingga dan kontinu: $p_2(1) = -3, p_1(1) = 6, p_0(1) = -6, g(1) = 0$. Latihan: ulangi pemeriksaan normalisasi jika ruas kanan diganti menjadi $x^3 \sec(\ln x)$ pada domain aman.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada $x > 0$ karena kehadiran $\ln x$ dan kutub di $x = 0$.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan teori Bab 3 dan Bab 12.D pada kasus tak homogen lengkap [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi ruas kanan dengan $x^3$ sehingga memakai $x^4 \ln x$ pada tahap variasi parameter.</p>
  </details>
  <details>
  <summary><h3>B. Reduksi dari Orde Tiga ke Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Substitusi $y = v(x) x$ dan $w = v'$ untuk mereduksi persamaan homogen orde tiga menjadi persamaan orde dua dalam $w$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan PDB linier orde dua bagi $w(x) = v'(x)$ tanpa salah menghitung koefisien turunan ketiga.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $(vx)' = v'x + v$, $(vx)'' = v''x + 2v'$, $(vx)''' = v'''x + 3v''$; substitusi ke bentuk homogen baku; penyederhanaan koefisien menjadi $w'' - 0\cdot w' + 0$ atau bentuk Euler orde dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y_1 = x$, turunan kedua dan ketiga $y_1$ bernilai nol sehingga substitusi sangat ringkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>$x w'' + (3 - 3)w' + (-\frac{6}{x} + \frac{6}{x})w = 0 \Rightarrow x w'' = 0$ (cek ulang koefisien $w$: $3y_1'' + 2p_2 y_1' + p_1 y_1 = 0 + 2(-3/x)(1) + (6/x^2)(x) = 0$, sehingga $w'' = 0$!).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $w'' = 0$ diperoleh dua solusi bebas linier $w_1(x) = 1$ dan $w_2(x) = x$. Latihan: verifikasi bahwa $y_2 = x\int 1\,dx = x^2$ dan $y_3 = x\int x\,dx = \frac{1}{2}x^3$ (skalakan menjadi $x^3$) memenuhi persamaan awal.</p>
  <h4>Batas Cakupan</h4><p>Penyederhanaan drastis $w'' = 0$ terjadi khusus karena persamaan berpola Cauchy-Euler; bentuk umum menyisakan suku $w'$ dan $w$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur umum Bab 3 dan latihan Bab 12.D [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan suku $3v'' y_1'$ dalam turunan ketiga $(v y_1)'''$.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Himpunan Dasar dan Wronskian $3 \times 3$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun basis $(x, x^2, x^3)$, menghitung Wronskian $W(x)$, dan mencocokkannya dengan identitas Abel orde tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan $(x, x^2, x^3)$ bebas linier pada $(0, \infty)$ dengan determinan Wronskian dan memvalidasi faktor Abel.</p>
  <h4>Poin bahasan</h4><p>Penyusunan matriks Wronskian $3 \times 3$; perhitungan determinan $W(x) = 2x^3$; verifikasi $W(x) = C \exp(-\int p_2(x)\,dx) = C x^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Abel untuk orde tiga menyatakan $W(x) = W(x_0)\exp(-\int_{x_0}^x p_2(t)\,dt)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$W(x, x^2, x^3) = \det\begin{pmatrix} x & x^2 & x^3 \\ 1 & 2x & 3x^2 \\ 0 & 2 & 6x \end{pmatrix} = x(12x^2 - 6x^2) - 1(6x^3 - 2x^3) = 6x^3 - 4x^3 = 2x^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $p_2(x) = -3/x$, $\exp(-\int (-3/x)\,dx) = x^3$, tepat sebanding dengan $W(x) = 2x^3 > 0$ untuk $x > 0$. Latihan: hitung ulang determinan memakai ekspansi kolom ketiga.</p>
  <h4>Batas Cakupan</h4><p>Pada $x = 0$, $W(0) = 0$ karena $x = 0$ merupakan titik singular koefisien.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teori Wronskian Buku 04 dan Bab 7 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Salah tanda kofaktor pada ekspansi baris/kolom kedua matriks $3 \times 3$.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan Variasi Parameter Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung determinan Cramer $W_1, W_2, W_3$ lalu mengintegralkan $u_1', u_2', u_3'$ untuk $g(x) = x\ln x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan solusi partikular $y_p(x)$ untuk $x^3 y''' - 3x^2 y'' + 6x y' - 6y = x^4 \ln x$ ($x > 0$) secara eksak.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $W_1 = g(x)(x^4) = x^5\ln x$, $W_2 = -g(x)(2x^3) = -2x^4\ln x$, $W_3 = g(x)(x^2) = x^3\ln x$; pembagian dengan $W = 2x^3$; integrasi parsial untuk $u_1, u_2, u_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan minor bawah $2 \times 2$ pada baris 1 dan 2 dari kolom $(j, k)$ memudahkan perhitungan $W_i(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_1' = \frac{1}{2}x^2\ln x$, $u_2' = -x\ln x$, $u_3' = \frac{1}{2}\ln x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Integrasi parsial menghasilkan $u_1 = \frac{x^3}{6}\ln x - \frac{x^3}{18}$, $u_2 = -\frac{x^2}{2}\ln x + \frac{x^2}{4}$, $u_3 = \frac{x}{2}\ln x - \frac{x}{2}$. Maka $y_p = u_1 x + u_2 x^2 + u_3 x^3 = \frac{1}{6}x^4\ln x - \frac{11}{36}x^4$. Latihan: verifikasi $y_p$ dengan mensubstitusikan ke bentuk baku.</p>
  <h4>Batas Cakupan</h4><p>Konstanta integrasi diambil nol karena bagian homogen sudah termuat pada $y_h = c_1 x + c_2 x^2 + c_3 x^3$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur Cramer Bab 6 dan latihan Bab 13.E [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan tanda kofaktor $(-1)^{3+k}$ ketika mengekspansi sepanjang kolom yang berisi $[0, 0, g(x)]^T$.</p>
  </details>
  <details>
  <summary><h3>E. Substitusi Balik dan Ringkasan Solusi Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa $y_p = \frac{1}{6}x^4\ln x - \frac{11}{36}x^4$ langsung ke persamaan awal dan merangkum pelajaran studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi analitis penuh terhadap solusi umum $y(x) = c_1 x + c_2 x^2 + c_3 x^3 + \frac{1}{6}x^4\ln x - \frac{11}{36}x^4$.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $y_p', y_p'', y_p'''$; substitusi ke $x^3 y_p''' - 3x^2 y_p'' + 6x y_p' - 6y_p$; pengecekan hilangnya suku $x^4$ murni dan ketepatan koefisien $x^4 \ln x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk operator Cauchy-Euler $L[x^r] = P(r)x^r$ dengan $P(r) = (r-1)(r-2)(r-3)$, nilai $P(4) = 6$ dan $P'(4) = 11$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat operator memberi $L[x^4\ln x] = P(4)x^4\ln x + P'(4)x^4 = 6x^4\ln x + 11x^4$, dan $L[x^4] = 6x^4$. Maka $L[\frac{1}{6}x^4\ln x - \frac{11}{36}x^4] = x^4\ln x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek koefisien $x^4$: $\frac{1}{6}(11) - \frac{11}{36}(6) = \frac{11}{6} - \frac{11}{6} = 0$, tepat! Latihan: selesaikan masalah nilai awal dengan $y(1)=0, y'(1)=0, y''(1)=0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum trik operator $P(r)$ pada persamaan Cauchy-Euler berada pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus orde tiga sebagai persiapan sistem orde empat Bab 19 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan suku $-\frac{11}{36}x^4$ dapat dibuang ke $y_h$, padahal $x^4$ bukan anggota ruang solusi homogen $\mathrm{span}\{x, x^2, x^3\}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Variasi Parameter pada Sistem dan Persamaan Orde Empat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kerangka variasi parameter ke PDB linier orde empat (seperti persamaan balok elastis) serta menunjukkan ekuivalensinya dengan variasi parameter sistem matriks $Y'(x) = A(x)Y(x) + F(x)$.</p>
  <details>
  <summary><h3>A. Formulasi Matriks Orde Empat $W(x) U'(x) = b(x)$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sistem empat persamaan linier untuk turunan parameter $(u_1', u_2', u_3', u_4')$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan syarat kendala tiga tingkat dan sistem Wronskian $4 \times 4$ untuk PDB linier tak homogen orde empat bentuk baku.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku $y^{(4)} + p_3 y''' + p_2 y'' + p_1 y' + p_0 y = g(x)$; tiga kendala Lagrange $\sum u_k' y_k^{(m)} = 0$ ($m=0,1,2$); persamaan keempat $\sum u_k' y_k''' = g(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor pemaksa sistem orde empat adalah $b(x) = [0, 0, 0, g(x)]^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_k'(x) = \frac{W_k(x)}{W(x)}$ untuk $k=1,2,3,4$, dengan $W_k(x)$ diperoleh dari mengganti kolom ke-$k$ oleh $b(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $y^{(4)} = g(x)$ dengan basis $(1, x, x^2, x^3)$, diperoleh $W = 12$ dan vektor $u' = [-x^3 g/6, x^2 g/2, -x g/2, g/6]^T$. Latihan: buktikan bahwa $\sum u_k' y_k = 0$ identik untuk setiap $g(x)$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada persamaan bentuk baku dengan koefisien utama bernilai $1$.</p>
  <h4>Keterkaitan</h4><p>Memperluas teori orde tiga Bab 6 dan Bab 18 ke orde empat [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Menyisakan hanya dua syarat kendala alih-alih tiga sehingga memunculkan turunan kedua $u_k''$ dalam $y_p^{(4)}$.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Fungsi Green Orde Empat untuk Balok Euler-Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk integral tunggal kausal $y_p(x) = \frac{1}{6}\int_{x_0}^x (x-t)^3 g(t)\,dt$ dari variasi parameter orde empat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah empat integral $u_1, \dots, u_4$ pada $y^{(4)} = g(x)$ menjadi satu formula Cauchy berulang.</p>
  <h4>Poin bahasan</h4><p>Penggabungan $\sum_{k=1}^4 y_k(x)\int_{x_0}^x u_k'(t)\,dt$ menjadi ekspansi binomial $(x-t)^3/6$; sifat $G(x,t) = G_x = G_{xx} = 0$ dan $G_{xxx} = 1$ di $x = t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel Cauchy orde empat untuk $y^{(4)} = g(x)$ adalah $G(x,t) = \frac{(x-t)^3}{3!}$ untuk $x \ge t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_p(x) = \frac{1}{6}\int_{x_0}^x (x-t)^3 g(t)\,dt$, memenuhi $y_p(x_0) = y_p'(x_0) = y_p''(x_0) = y_p'''(x_0) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban seragam $g(x) = q_0/(EI)$ pada balok kantilever dengan $x_0 = 0$, diperoleh $y_p(x) = \frac{q_0 x^4}{24 EI}$. Latihan: evaluasi $y_p(x)$ untuk beban segitiga $g(x) = \frac{q_0}{EI}(1 - x/L)$.</p>
  <h4>Batas Cakupan</h4><p>Syarat batas jepit-sendi atau sendi-sendi memerlukan tambahan kombinasi solusi homogen $y_h = c_1 + c_2 x + c_3 x^2 + c_4 x^3$.</p>
  <h4>Keterkaitan</h4><p>Menautkan model balok Bab 14.C dengan fungsi Green kausal Bab 8 [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi $4! = 24$ bukan $3! = 6$ di dalam kernel $(x-t)^3/3!$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Persamaan Orde Empat $y^{(4)} - k^4 y = g(x)$</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan persamaan getaran balok atau pelat tipe hiperbolik-trigonometrik menggunakan basis $(\cosh kx, \sinh kx, \cos kx, \sin kx)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat ortogonalitas turunan basis hiperbolik-trigonometrik untuk menyederhanakan determinan Wronskian $4 \times 4$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi empat akar karakteristik $\pm k, \pm ik$; evaluasi $W(x)$ konstan; penulisan kernel kausal $G(x,t) = \frac{1}{2k^3}(\sinh(k(x-t)) - \sin(k(x-t)))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator $D^4 - k^4 = (D^2 - k^2)(D^2 + k^2)$ memisahkan mode eksponensial/hiperbolik dari mode osilasi harmonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>$y_p(x) = \frac{1}{2k^3}\int_{x_0}^x \big[\sinh(k(x-t)) - \sin(k(x-t))\big] g(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek syarat awal kernel pada $x = t$: $G = 0, G_x = 0, G_{xx} = \frac{1}{2k}(\sinh 0 + \sin 0) = 0, G_{xxx} = \frac{1}{2}(\cosh 0 + \cos 0) = 1$. Latihan: tulis solusi $y_p(x)$ untuk $y^{(4)} - y = \sec x$ pada $(-\pi/2, \pi/2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan frekuensi alami mode getar dari syarat batas (nilai eigen).</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan pemanfaatan basis hiperbolik Bab 15.C [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Tanda tambah alih-alih kurang di antara $\sinh$ dan $\sin$, yang merusak syarat $G_{xx}(t,t) = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan ke Variasi Parameter Sistem Matriks Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana skema skalar orde $n$ identik dengan rumus Duhamel sistem vektor $Y' = A(x)Y + F(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi PDB skalar orde empat menjadi sistem matriks $4 \times 4$ dan menuliskan solusi variasi parameter vektorialnya.</p>
  <h4>Poin bahasan</h4><p>Vektor keadaan $Y = [y, y', y'', y''']^T$; matriks fundamental $\Phi(x)$ yang tepat merupakan matriks Wronskian; rumus Duhamel $Y_p(x) = \Phi(x)\int_{x_0}^x \Phi(t)^{-1} F(t)\,dt$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks fundamental $\Phi(x)$ adalah matriks $n \times n$ yang kolom-kolomnya merupakan $n$ solusi bebas linier sistem homogen $Y' = A(x)Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Y_p(x) = \Phi(x)\int_{x_0}^x \Phi(t)^{-1} [0, 0, 0, g(t)]^T\,dt$. Baris pertama $Y_p(x)$ persis sama dengan $y_p(x)$ variasi parameter skalar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa komponen ke-$k$ dari $\Phi(t)^{-1} [0,0,0,g(t)]^T$ sama dengan rasio kofaktor $W_k(t)/W(t)$ dalam aturan Cramer. Latihan: tuliskan matriks pendamping (companion matrix) $A$ untuk $y^{(4)} + 2y'' + y = g(x)$.</p>
  <h4>Batas Cakupan</h4><p>Teori eksponensial matriks penuh $e^{Ax}$ dan diagonalisasi dibahas pada buku sistem PDB linier.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke cabang sistem persamaan diferensial [S1, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan $\Phi(t)^{-1}$ ke luar tanda integral seolah-olah konstan terhadap variabel $t$.</p>
  </details>
  <details>
  <summary><h3>E. Pemfaktoran Operator untuk Memecah Sistem Orde Empat</h3></summary>
  <p><strong>Catatan:</strong> Alternatif efisien bila operator orde empat dapat difaktorkan menjadi dua operator orde dua $L = L_2 L_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan PDB orde empat tak homogen secara bertahap lewat dua kali variasi parameter orde dua ketika pemfaktoran tersedia.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran $L_2[L_1[y]] = g(x)$; penetapan $z = L_1[y]$; penyelesaian $L_2[z] = g(x)$ lalu $L_1[y] = z(x)$; perbandingan beban hitung terhadap determinan $4 \times 4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator berkoefisien konstan selalu dapat difaktorkan secara komutatif menjadi faktor orde satu dan dua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: $y^{(4)} - y = (D^2 - 1)(D^2 + 1)y = g(x)$ dipecah menjadi $z'' - z = g(x)$ dan $y'' + y = z(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y^{(4)} - y = e^{2x}$, tahap 1 memberi $z_p = \frac{1}{3}e^{2x}$, tahap 2 memberi $y_p = \frac{1}{15}e^{2x}$. Untuk pemaksa non-standar $g(x) = \sec x$, dua kali variasi parameter orde dua menghindari determinan $4 \times 4$. Latihan: uraikan tahapan pemfaktoran untuk $(D^2 + 1)^2 y = \sec x$.</p>
  <h4>Batas Cakupan</h4><p>Untuk operator berkoefisien variabel, pemfaktoran umumnya tidak komutatif ($L_1 L_2 \neq L_2 L_1$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan strategi pemecahan masalah Bab 15 dengan sistem orde empat [S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Membuang solusi homogen $z_h$ pada tahap pertama terlalu dini bila seluruh solusi umum orde empat yang dicari (untuk $y_p$ tunggal, $z_h$ boleh diabaikan).</p>
  </details>
  <details>
  <summary><h3>F. Pengecekan Numerik Terbantu Perangkat Lunak untuk Orde Empat</h3></summary>
  <p><strong>Catatan:</strong> Panduan verifikasi praktis determinan $4 \times 4$ dan residu simbolik agar bebas salah hitung aritmatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pengecekan titik uji dan struktur matriks untuk mengaudit solusi variasi parameter orde empat sebelum penarikan kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Uji tiga syarat kendala pada satu titik numerik $x^*$; uji residu simbolik pada ekspresi akhir; kewaspadaan terhadap singularitas numerik saat $W(x)$ mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kondisi (condition number) matriks Wronskian mengukur sensitivitas invers $\Phi(x)^{-1}$ terhadap pembulatan numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi numerik: pilih $x^* \in I$, hitung $\sum u_k'(x^*) y_k^{(m)}(x^*)$ dan pastikan mendekati $0$ untuk $m=0,1,2$ serta mendekati $g(x^*)$ untuk $m=3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada basis $(1, x, x^2, x^3)$, di titik $x^* = 1$ dengan $g(1)=6$, vektor $u'(1) = [-1, 3, -3, 1]^T$. Cek kendala $m=0$: $-1(1) + 3(1) - 3(1) + 1(1) = 0$; $m=3$: $1(6) = 6$. Latihan: lakukan cek serupa untuk $x^* = 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks bahasa pemrograman spesifik; fokus pada protokol verifikasi matematis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi silang Bab 15.D untuk dimensi yang lebih tinggi [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan perangkat lunak sepenuhnya tanpa memahami makna syarat kendala dan interval validitas $I$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar Periksa Induk dan Jembatan ke Buku 06</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh protokol audit mandiri reduksi orde serta variasi parameter, dan memetakan transisi langsung menuju persamaan Cauchy-Euler dan koefisien variabel khusus pada Buku 06.</p>
  <details>
  <summary><h3>A. Daftar Periksa Pra-Pengerjaan (Identifikasi dan Domain)</h3></summary>
  <p><strong>Catatan:</strong> Enam poin wajib sebelum menuliskan satu pun integral reduksi orde atau variasi parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin setiap soal dimulai dengan bentuk baku, domain kontinu, dan pilihan metode yang tepat.</p>
  <h4>Poin bahasan</h4><p>1. Pastikan persamaan linier; 2. Bagi koefisien utama $a_n(x)$; 3. Catat seluruh titik singular $a_n(x)=0$ dan asimtot $g(x)$; 4. Tentukan interval terbuka $I$ yang memuat $x_0$; 5. Cek apakah cukup koefisien tak tentu atau butuh variasi parameter; 6. Verifikasi semua $y_k$ yang diketahui memenuhi homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan pra-pengerjaan adalah filter pencegahan galat struktural sebelum fase komputasi aljabar dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: jika langkah 2 dilewati, seluruh $y_p$ salah sebesar faktor $a_n(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan enam poin pada $(x-2)y'' + y' - y = \tan x$ dengan $y(0)=1, y'(0)=0$: domain aman maksimum $I = (-\pi/2, \pi/2)$ (tidak memuat $x = 2$ maupun $x = \pm\pi/2$). Latihan: audit tiga soal dari Bab 13 memakai enam poin ini.</p>
  <h4>Batas Cakupan</h4><p>Merangkum disiplin kerja Buku 05; tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1, Bab 11, dan Bab 15 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke rumus $u_1', u_2'$ tanpa menuliskan interval validitas $I$.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Pasca-Pengerjaan (Tanda, Kendala, dan Residu)</h3></summary>
  <p><strong>Catatan:</strong> Lima uji cepat setelah solusi $y_2$ atau $y_p$ selesai dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap galat tanda, konstanta ganda, atau kesalahan integrasi sebelum menyatakan jawaban final.</p>
  <h4>Poin bahasan</h4><p>1. Uji $W(y_1, \dots, y_n)$ terhadap identitas Abel; 2. Uji syarat kendala $\sum u_k' y_k^{(m)} = 0$; 3. Serap kelipatan homogen ke $y_h$ bila mencari solusi umum; 4. Uji residu $L[y_p] = g$; 5. Substitusi syarat awal ke solusi lengkap $y = y_h + y_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit pasca-pengerjaan memverifikasi integritas aljabar tanpa perlu mengulang seluruh proses dari nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: $R(x) = a_n(x)y_p^{(n)}(x) + \dots + a_0(x)y_p(x) - f(x) \equiv 0$ pada $I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh $y'' + y = \sec x$, cek $u_1'\cos x + u_2'\sin x = (-\tan x)\cos x + (1)\sin x = 0$ dan $u_1'(-\sin x) + u_2'(\cos x) = \tan x\sin x + \cos x = \sec x$. Latihan: susun lembar cek pasca-pengerjaan untuk salah satu latihan orde tiga Bab 13.E.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada verifikasi analitis; kesalahan pembulatan komputasi tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Merangkum teknik audit dari Bab 10, Bab 11, dan Bab 17.E [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap jawaban benar semata karena bentuknya mirip contoh di buku tanpa uji kendala dan residu.</p>
  </details>
  <details>
  <summary><h3>C. Peta Perbandingan Komprehensif Tiga Metode Buku 04 dan 05</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan Koefisien Tak Tentu, Reduksi Orde, dan Variasi Parameter dari segi prasyarat, kekuatan, dan batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara tajam ruang lingkup dan prasyarat masing-masing metode pada seluruh persamaan linier.</p>
  <h4>Poin bahasan</h4><p>Koefisien Tak Tentu: koefisien konstan dan pemaksa polinomial/eksponensial/sinus/kosinus; Reduksi Orde: satu solusi homogen diketahui (bekerja pada koefisien variabel); Variasi Parameter: basis homogen penuh diketahui (bekerja pada koefisien variabel dan pemaksa sembarang kontinu).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks perbandingan metode adalah panduan keputusan tingkat cabang untuk menyelesaikan PDB linier orde tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan universal: variasi parameter dan reduksi orde selalu bekerja pada syarat kontinuitas yang tepat, sementara koefisien tak tentu adalah pintasan khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $y'' + y = \sec x$, hanya variasi parameter yang berlaku. Untuk $x^2 y'' + x y' - y = 0$ dengan $y_1 = x$, reduksi orde tepat digunakan. Untuk $y'' + y = e^{2x}$, koefisien tak tentu paling cepat. Latihan: lengkapi tabel perbandingan untuk lima kasus campuran.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup transformasi Laplace atau metode Frobenius (cabang berikutnya).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan materi Buku 04 dengan seluruh isi Buku 05 [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien tak tentu untuk $g(x) = \ln x$ atau persamaan berkoefisien variabel.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Notasi dan Rumus Inti Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Lembar referensi satu halaman berisi rumus paling sering dipakai dari reduksi orde hingga fungsi Green kausal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan ringkasan notasi yang konsisten untuk dirujuk saat mengerjakan latihan maupun saat melangkah ke buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Rumus reduksi orde d'Alembert orde dua; identitas Abel $W(x) = W(x_0)e^{-\int p\,dx}$; rumus variasi parameter orde dua dan Cramer orde $n$; formula integral kausal Green.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh rumus memakai persamaan bentuk baku (koefisien turunan tertinggi bernilai $1$) pada interval terbuka $I$ tempat koefisien kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi: $y_2 = y_1 \int \frac{e^{-\int p\,dx}}{y_1^2}\,dx$. Variasi orde dua: $y_p = -y_1\int \frac{y_2 g}{W}\,dx + y_2\int \frac{y_1 g}{W}\,dx$. Green kausal: $y_p(x) = \int_{x_0}^x \frac{y_1(t)y_2(x) - y_2(t)y_1(x)}{W(t)}g(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan lembar referensi untuk menulis solusi syarat awal nol bagi $y'' - 4y = g(x)$ dengan $y_1 = e^{2x}, y_2 = e^{-2x}$ ($W = -4$): $y_p(x) = \frac{1}{2}\int_0^x \sinh(2(x-t))g(t)\,dt$. Latihan: turunkan formula serupa untuk $y'' + 9y = g(x)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan teoritis panjang yang telah dibahas pada Bab 2, 4, 6, dan 8.</p>
  <h4>Keterkaitan</h4><p>Menyatukan semua notasi buku sebelum berpindah ke Buku 06 [S1, S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Mengambil rumus dari lembar referensi tanpa memverifikasi asumsi bentuk baku dan interval $I$.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 06: Persamaan Cauchy-Euler Penuh</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana reduksi orde dan variasi parameter dalam buku ini menjadi alat kerja langsung pada Buku 06.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kasus-kasus persamaan koefisien variabel di Buku 05 yang akan diperdalam secara sistematis di Buku 06.</p>
  <h4>Poin bahasan</h4><p>Munculnya pola $x^2 y'' + ax y' + by = 0$ pada Bab 11, 12.B, 13.C, dan 18; perlunya teori akar karakteristik Cauchy-Euler (nyata berbeda, kembar, kompleks); transformasi $x = e^t$ untuk mereduksi ke koefisien konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Cauchy-Euler adalah kelas khusus PDB linier berkoefisien variabel berbentuk $\sum_{k=0}^n c_k x^k y^{(k)} = f(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk akar kembar $r$, reduksi orde membuktikan munculnya faktor $\ln|x|$ sehingga $y_2(x) = x^r \ln|x|$ (melengkapi contoh Bab 12.B).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x^2 y'' - x y' + y = 0$ ($x > 0$), substitusi $x = e^t$ mengubahnya menjadi $y''_t - 2y'_t + y = 0$ dengan akar kembar $r = 1$, menghasilkan basis $(x, x\ln x)$. Latihan: gunakan variasi parameter dengan basis tersebut untuk menyelesaikan $x^2 y'' - x y' + y = x$ ($x > 0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi pratinjau transisi; pembahasan lengkap Cauchy-Euler (termasuk $x \lt 0$ dan akar kompleks) menjadi cakupan penuh Buku 06.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca langsung ke Buku 06 pada cabang Persamaan Linier Orde Tinggi [S1, S2].</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda nilai mutlak pada $\ln|x|$ ketika memperluas solusi Cauchy-Euler ke domain $x \lt 0$.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Akhir Mandiri dan Rencana Pendalaman Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu set soal evaluasi akhir lintas bab yang memadukan reduksi orde, variasi parameter, model terapan, dan audit solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penguasaan menyeluruh materi Buku 05 sebelum melangkah ke persamaan koefisien variabel penuh dan fenomena resonansi.</p>
  <h4>Poin bahasan</h4><p>Lima soal evaluasi terpadu: (1) reduksi orde koefisien variabel, (2) variasi parameter pemaksa $\csc ax$, (3) alur hibrida dari satu solusi awal, (4) bentuk integral kausal tak elementer, (5) audit galat dari solusi kandidat yang salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria tuntas Buku 05 adalah ketepatan penulisan domain $I$, validasi Abel/Wronskian, uji kendala, dan residu nol pada semua soal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh jawaban akhir wajib lolos protokol pra-pengerjaan (subbab A) dan pasca-pengerjaan (subbab B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal evaluasi (5): seorang mahasiswa mengklaim $y_p = -\cos x\ln|\sin x|$ adalah solusi $y'' + y = \csc x$ pada $(0, \pi)$. Gunakan uji kendala dan residu untuk menemukan kesalahannya (seharusnya $y_p = -x\cos x + \sin x\ln|\sin x|$). Latihan: kerjakan empat soal evaluasi mandiri lainnya secara lengkap.</p>
  <h4>Batas Cakupan</h4><p>Kunci evaluasi mandiri bersifat analitis tanpa rubrik penilaian formal institusi.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 05 dan membuka jalan menuju Buku 06 (Cauchy-Euler) serta Buku 07 (Resonansi dan Getaran Paksa) [S1, S2, S3].</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke topik resonansi atau transformasi Laplace sebelum mahir menormalisasi koefisien utama dan menentukan domain validitas variasi parameter.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>[S1] Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-12). Wiley. ISBN 978-1-119-77767-0. <a href="https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150">https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150</a></li>
<li>[S2] Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. ISBN 978-1-337-63251-5. <a href="https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061">https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061</a></li>
<li>[S3] Coddington, E. A., &amp; Levinson, N. (1984). <em>Theory of Ordinary Differential Equations</em> (cetak ulang; asli 1955, McGraw-Hill). R. E. Krieger. ISBN 0-89874-755-4. <a href="https://catalog.princeton.edu/catalog/993494213506421">https://catalog.princeton.edu/catalog/993494213506421</a></li>
</ul>
